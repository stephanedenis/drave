# Session DSH — relecture

- identifiant : `4b4881ed-d8b8-49cb-8ef2-2c793b054f41`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 18:04:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4c — enrichir la baseline modèle natif Interlingua** (≤15 min, écris directement). Tu peux modifier UNIQUEMENT : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingua-modele-natif.md`, `reports/interlingua-modele-natif.json`. Ne touche AUCUN autre fichier ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1. Conserve les fonctions/cles existantes et les 8 tests existants verts.
Contexte : C3c vient d'enrichir `tools/interactions/corpus_interlingua.py` : `exemples_actions_stratifies()` (84 exemples 28/28/28, 12 actions dans train/dev/test, variantes base/surface/params, labels action/capacite/params, fuite=0), `corpus_semantique_bruite(n=60,seed)`, `corpus_actions_bruitees()`, `traces_interaction(n=60)` (12/famille, 96 événements, 6 actes). Lis signatures/docstrings par grep + extraits ciblés.
Ajoute / améliore :
1. **Interpréteur d'action** : évalue sur `exemples_actions_stratifies()` (split fourni train/dev/test disjoint, toutes actions vues) : prédire l'action (12 classes) et/ou la capacité (3 classes) depuis features neutres/surface ; A/B vs classique `actions.interpreter`/règle (le classique reste probablement 1,0 → négatif ou égalité honnête écrit) ; 2-3 seeds, exactitude test, contrôles (permutées, fuite=0, abstention `HORS_DOMAINE`, action inconnue), comparaison au split par action précédent (documenter l'écart structurel).
2. **Encodeur robuste au bruit** : évalue sur `corpus_semantique_bruite` (variantes bruitées, gold conservé) vs corpus propre ; mesure la chute/robustesse, A/B vs Naïve Bayes/classique ; 3 seeds ; contrôles permutées.
3. **Politique d'interaction** : `traces_interaction(n=60)`, split temporel/disjoint, prédire l'acte/famille (6 actes, équilibré par famille) ; baseline majoritaire/NB vs numpy ; rejeu ; A/B honnête ; abstention/refus.
4. **Contrôles transverses** : aucune feature ne contient label/classe/type/gold (conserver les filtres A1), fuite=0, JSON strict, `PORT_NON_ENTRAINE`/`HORS_DOMAINE`, aucun accès labels ; `mesurer(seeds=...)` enrichi, CLI `--mesure`, tests <15 s (conserver 8 existants + nouveaux).
Rapport/JSON : chiffres A/B encodeur propre/bruité, interpréteur stratifié vs classique et vs split par action, politique sur 60 traces, contrôles, limites (`torch` absent, corpus synthétique, décodeur symbolique, pas de B13/T15/DRVM), ce qui pourrait être faux. Lance `python3 -m unittest tools.tests.interactions.test_modele_interlingua -v` + `bash tools/porte-interlingua.sh`. Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤8 lignes : API, chiffres A/B, contrôles, tests/porte/temps, limites, fichiers. Ne commit pas.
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

⏵ Inspection du dépôt et des fichiers cibles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && git status --short && ls tools/interactions/ tools/tests/interactions/ reports/ | head -80", "description": "Vérifier branche et fichiers cibles"}`

  ```
s/v7
M  docs/pilotage/en-cours.md
M  docs/pilotage/interlingua-6-chantiers.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
M  reports/interlingua-corpus.json
M  reports/interlingua-panini-hub.json
M  reports/interlingua-porte.json
M  reports/interlingua-synthese.json
M  reports/interlingua-verification.json
M  reports/rapport-interlingua-corpus.md
M  reports/rapport-interlingua-panini-hub.md
M  reports/rapport-interlingua-porte.md
M  reports/rapport-interlingua-synthese.md
M  reports/rapport-interlingua-verification.md
M  tools/interactions/boucle_verification.py
M  tools/interactions/corpus_interlingua.py
M  tools/interactions/panini_hub.py
M  tools/tests/interactions/test_boucle_verification.py
M  tools/tests/interactions/test_corpus_interlingua.py
M  tools/tests/interactions/test_panini_hub.py
reports/:
07
07-mesures-couche-commune.md
0x2840-global.json
0x2840-introuvable.json
0x2840.json
100g.json
732147.json
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-hc.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-adaptateur.json
a80-porte-budget.js
… [1247 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py</path>
<type>file</type>
<content>
1: """modele_interlingua.py — C4 : baseline modèle natif sur l'interlingua (numpy).
2: 
3: Quatre blocs mesurés, tous sur des features **neutres** (jamais de méta-format, jamais de label) :
4: 
5: 1. **Encodeur** surface/format -> classe sémantique : `formats.lire` (corps neutre) ->
6:    sac de mots `sondes.features_texte(aplatir(corps))` -> régression softmax numpy.
7:    Split 5 folds C3 disjoints (train/dev/test), 3 seeds, A/B honnête contre Naïve Bayes.
8: 2. **Décodeur** objet neutre -> surface : baseline **symbolique** déterministe
9:    `formats.rendre` sur le corps neutre de l'objet. Aucune prétention neuronale.
10: 3. **Interpréteur d'action** requête -> capacité : features neutres = sac de mots de la
11:    surface (sans le format), classifieur numpy, split C3 disjoint par action. A/B contre
12:    `actions.interpreter` (le classique gagne : négatif structurel écrit).
13: 4. **Politique d'interaction** premier événement -> acte de dialogue : features neutres du
14:    premier événement, split temporel 20/10, baseline majoritaire + Naïve Bayes 
… [39228 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py</path>
<type>file</type>
<content>
1: """Tests C4 — baseline modèle natif sur l'interlingua (rapides, sans réseau)."""
2: from __future__ import annotations
3: 
4: import json
5: import unittest
6: 
7: from tools.interactions import actions as A
8: from tools.interactions import corpus_interlingua as C
9: from tools.interactions import formats as F
10: from tools.interactions import interlingua as I
11: from tools.interactions import modele_interlingua as M
12: from tools.interactions.commun import Refus
13: from tools.interactions.sondes import aplatir, features_texte
14: 
15: 
16: class TestModeleInterlingua(unittest.TestCase):
17:     @classmethod
18:     def setUpClass(cls) -> None:
19:         cls.cs = C.corpus_semantique(60, 0)
20:         docs = cls.cs["documents"]
21:         cls.formats = list(F.formats_ids())
22:         cls.train = [d for d in docs if d["fold"] in (2, 3, 4)]
23:         cls.dev = [d for d in docs if d["fold"] == 1]
24:         cls.test = [d for d in docs if d["fold"] == 0]
25:         cls.doc = docs[0]
26: 
27:         def ex(sel, fid):
28:          
… [7613 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des nouvelles API C3c et du rapport courant

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def \\(exemples_actions_stratifies\\|corpus_semantique_bruite\\|corpus_actions_bruitees\\|traces_interaction\\|corpus_actions\\|corpus_semantique\\)\" tools/interactions/corpus_interlingua.py && sed -n '1,120p' tools/porte- … [69 caractères tronqués]`

  ```
113:def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
268:def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> dict:
362:def corpus_actions() -> dict:
484:def exemples_actions_stratifies() -> dict:
612:def corpus_actions_bruitees() -> dict:
754:def traces_interaction(n: int = 60) -> dict:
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
  tools.test
… [3895 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-interlingua-modele-natif.md reports/interlingua-modele-natif.json && sed -n '1,220p' reports/rapport-interlingua-modele-natif.md", "description": "Lire rapport courant"}`

  ```
68 reports/rapport-interlingua-modele-natif.md
  338 reports/interlingua-modele-natif.json
  406 total
# C4 — baseline modèle natif sur l'interlingua

**Verdict court** : encodeur 1,0 (égalité avec Naïve Bayes, plafond du corpus jouet) ; décodeur
symbolique 360/360 fidèle ; interpréteur d'action **négatif structurel** (0,0 vs 1,0 classique) ;
politique **négatif face à Naïve Bayes** (0,5 vs 0,6, majoritaire 0,2). Tous les contrôles
négatifs passent. JSON : `reports/interlingua-modele-natif.json`.

## Dispositif

- Module : `tools/interactions/modele_interlingua.py` (numpy, régression softmax linéaire,
  Adam pleine batch, L2, arrêt anticipé dev, déterministe).
- Features **neutres** : sac de mots `sondes.features_texte(aplatir(corps))` ; jamais de
  méta-format, jamais de label. Pour l'encodeur : `formats.lire(surface, format)` → corps →
  features. Pour les actions : tokens bruts de la surface. Pour la politique : tokens du
  premier événement (surface ou candidats).
- CLI : `python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json`
  (`mesurer(seeds=(0,1,2))` par défaut ; mesure en 2,32 s).

## Chiffres A/B

| Bloc | Mesure | Classique | Num
… [3433 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"exemples_actions_stratifies\\|corpus_semantique_bruite\\|corpus_actions_bruitees\\|traces_interaction\" -r tools/interactions/corpus_interlingua.py tools/tests/interactions/test_corpus_interlingua.py | head -60", "descripti … [37 caractères tronqués]`

  ```
tools/interactions/corpus_interlingua.py:13:3. `traces_interaction(n=60)` : traces déterministes via `interaction.Session`
tools/interactions/corpus_interlingua.py:18:4. `exemples_actions_stratifies()` : depuis `corpus_actions()` (12 actions × 3 surfaces),
tools/interactions/corpus_interlingua.py:22:5. `corpus_semantique_bruite()` / `corpus_actions_bruitees()` : bruit réaliste contrôlé
tools/interactions/corpus_interlingua.py:268:def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> dict:
tools/interactions/corpus_interlingua.py:484:def exemples_actions_stratifies() -> dict:
tools/interactions/corpus_interlingua.py:612:def corpus_actions_bruitees() -> dict:
tools/interactions/corpus_interlingua.py:754:def traces_interaction(n: int = 60) -> dict:
tools/interactions/corpus_interlingua.py:827:    ti = traces_interaction(n_traces)
tools/interactions/corpus_interlingua.py:828:    eas = exemples_actions_stratifies()
tools/interactions/corpus_interlingua.py:829:    amb_sem_seeds = [corpus_semantique_bruite(n, s) for s in seeds]
tools/interactions/corpus_interlingua.py:830:    amb_act = corpus_actions_bruitees()
tools/tests/interactions/test_corpus_interlingua.py:31:        t1 = CI.t
… [1125 caractères tronqués]
  ```

