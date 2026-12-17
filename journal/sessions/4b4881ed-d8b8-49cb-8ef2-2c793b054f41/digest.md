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

### 🤖 Assistant

⏵ Extraction des docstrings C3c pertinentes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '260,360p' tools/interactions/corpus_interlingua.py && echo ==== && sed -n '480,640p' tools/interactions/corpus_interlingua.py", "description": "Lire bruit sémantique et actions stratifiées"}`

  ```
"""Bruit réaliste contrôlé : synonymes + casse/espaces/ponctuation."""
    t = _synonymes_texte(texte, classe, rng)
    t = _bruiter_texte(t, rng)
    if rng.random() < 0.5:
        t = t + rng.choice([" ;", " .", " !"])
    return t


def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> dict:
    """Variantes bruitées supplémentaires du corpus sémantique, gold conservé, 5 folds."""
    cs = corpus_semantique(n, seed)
    formats = cs["formats"]
    docs_base = cs["documents"]
    rng = random.Random(seed * 104729 + 37)
    variantes = []
    for i, dbase in enumerate(docs_base):
        classe = dbase["classe"]
        corps = dbase["corps"]
        bruite = {
            "type": "document",
            "titre": _bruiter_texte_ambigu(corps["titre"], classe, rng),
            "paragraphes": [_bruiter_texte_ambigu(p, classe, rng)
                            for p in corps["paragraphes"]],
            "liste": [_bruiter_texte_ambigu(x, classe, rng) for x in corps["liste"]],
        }
        surfaces = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu ambigu impossible {fid} 
… [12260 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '640,850p' tools/interactions/corpus_interlingua.py", "description": "Lire actions bruitées et traces"}`

  ```
"base_id": e["id"], "type": genre, "surface": surface,
                "format": e["format"], "gold_conserve": conserve,
                "action": gold_v[0] if ok else None,
                "capacite": gold_v[1] if ok else None,
                "params": gold_v[2] if ok else None,
            })
    negatifs = dict(ca["negatifs"])
    r_inconnue = A.interpreter("voler case:0", "commande-console")
    negatifs["synonyme_inconnu"] = bool(
        not r_inconnue["ok"]
        and r_inconnue.get("refus", {}).get("code") == "ACTION_INCONNUE")
    r_casse = A.interpreter("j0uer case:0", "commande-console")
    negatifs["surface_cassee"] = bool(
        not r_casse["ok"]
        and r_casse.get("refus", {}).get("code") == "ACTION_INCONNUE")
    gold_conserve = all(v["gold_conserve"] for v in variantes)
    par_type = {t: sum(1 for v in variantes if v["type"] == t)
                for t in ("synonyme", "surface")}
    return {
        "schema": "drave.corpus.interlingua.ambiguite.actions", "version": 1,
        "n_base": len(ca["exemples"]), "n_variantes": len(variantes),
        "tailles": {"variantes": len(variantes), "par_type": par_type,
                    "par_format": {f: sum(1 for 
… [8529 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '100,210p' tools/tests/interactions/test_corpus_interlingua.py", "description": "Lire tests C3c pour formats attendus"}`

  ```
self.assertTrue(all(m["controles"].values()), m["controles"])
        self.assertEqual(m["semantique"]["n_surfaces_total"], 1080)
        self.assertEqual(m["actions"]["n_surfaces"], 36)
        self.assertEqual(m["traces"]["n"], 60)
        self.assertGreater(m["temps_s"], 0.0)

    def test_actions_stratifiees_disjointes_toutes_actions(self):
        e1 = CI.exemples_actions_stratifies()
        e2 = CI.exemples_actions_stratifies()
        self.assertEqual(e1, e2)
        self.assertEqual(e1["n_actions"], 12)
        self.assertEqual(e1["n_exemples"], 84)
        for split in ("train", "dev", "test"):
            self.assertEqual(e1["splits"][split], list(range(12)))
            self.assertEqual(e1["tailles"]["par_split"][split], 28)
        self.assertEqual(e1["fuite"], 0)
        self.assertEqual(e1["fuite_ids"], 0)
        self.assertEqual(e1["doublons"], 0)
        self.assertTrue(e1["disjoints"])
        cles = {s: {(e["surface"], e["format"]) for e in e1["exemples"]
                    if e["split"] == s} for s in ("train", "dev", "test")}
        self.assertFalse(cles["train"] & cles["dev"])
        self.assertFalse(cles["train"] & cles["test"])
        self.assertFalse(c
… [4499 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des constantes, API actions et sondes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,115p' tools/interactions/corpus_interlingua.py && grep -n \"ACTES_TRACE\\|def _label_action\\|def _variante_surface\\|SPLITS_ACTIONS\" tools/interactions/corpus_interlingua.py | head -20", "description": "Lire constantes et … [17 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces).

Trois corpus synthétiques déterministes construits par le code, sans réseau ni dépendance :

1. `corpus_semantique(n=60, seed=0)` : documents neutres à 3 classes lexicales, rendus
   dans les 6 formats (`formats.rendre`), variantes bruitées contrôlées (casse, espaces,
   ponctuation, seed), labels `{type, classe}`, 5 folds disjoints par document.
2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples
   `{capacite, action, surface, format, params, neutre}`, split déterministe par action
   (8/2/2), contrôles négatifs (action inconnue, paramètres invalides, surface corrompue).
   Gold minimal : `{capacite, params}` ; **T15/B13 absents** (limite déclarée).
3. `traces_interaction(n=60)` : traces déterministes via `interaction.Session`
   (demande → clarification/confirmation → exécution/refus/annulation) ; événements
   rejouables par `interaction.rejouer`, rejeu identique et rejeu altéré différent ;
   couverture des 6 actes (demande, clarification, confirmation, exécution, refus,
   annulation), familles équilibrées.
4. `exemples_actions
… [4657 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def interpreter\\|def sonde\\|def _surfaces\\|FORMATS_ACTION\\|def _actions_mesure\\|def charger_capacites\" tools/interactions/actions.py tools/interactions/sondes.py && sed -n '1,90p' tools/interactions/sondes.py", "descr … [38 caractères tronqués]`

  ```
tools/interactions/actions.py:36:FORMATS_ACTION = ("commande-console", "requete-http", "evenement-ui")
tools/interactions/actions.py:53:def charger_capacites() -> list[dict]:
tools/interactions/actions.py:261:def interpreter(surface: str, format_id: str, domaine: str | None = None) -> dict:
tools/interactions/actions.py:335:def _actions_mesure() -> list[dict]:
tools/interactions/actions.py:357:def _surfaces(action: dict) -> dict[str, str]:
tools/interactions/actions.py:414:        "formats": list(FORMATS_ACTION),
tools/interactions/actions.py:463:          f"{len(FORMATS_ACTION)} surfaces, parité et refus nommés")
tools/interactions/sondes.py:84:def sonde(exemples_train: Iterable[tuple[object, str]],
"""sondes.py — les sondes déterministes du programme I (neutralité et informativité).

Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :

- **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
  **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
- **sonde de classe** : le corps permet-il de prédire la classe du sens
… [3191 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C\nfrom tools.interactions import actions as A\neas=C.exemples_actions_stratifies()\nprint(eas['tailles'], eas['splits'])\nprint(eas['exemples'][0].keys())\nprint … [741 caractères tronqués]`

  ```
{'exemples': 84, 'par_split': {'train': 28, 'dev': 28, 'test': 28}, 'par_action': {'0': 6, '1': 6, '2': 6, '3': 6, '4': 6, '5': 6, '6': 6, '7': 6, '8': 9, '9': 9, '10': 9, '11': 9}, 'par_format': {'commande-console': 28, 'requete-http': 28, 'evenement-ui': 28}, 'par_variante': {'base': 36, 'surface': 36, 'params': 12}} {'train': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 'dev': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 'test': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]}
dict_keys(['id', 'index_action', 'split', 'variante', 'surface', 'format', 'capacite', 'action', 'params', 'neutre', 'confirmation'])
{'domaine': 'morpion', 'verbe': 'jouer', 'cible': 'case:0'} morpion.jouer
train base commande-console 'jouer case:0' {'domaine': 'morpion', 'verbe': 'jouer', 'cible': 'case:0'} morpion.jouer
train surface commande-console 'JOUER  case:0' {'domaine': 'morpion', 'verbe': 'jouer', 'cible': 'case:0'} morpion.jouer
dev base requete-http '{"cible": "case:0", "domaine": "morpion", "parametres": {}, "verbe":  {'domaine': 'morpion', 'verbe': 'jouer', 'cible': 'case:0'} morpion.jouer
dev surface requete-http '{"verbe":"jouer","parametres":{},"domaine":"morpion","cible":"case:0" {'domaine': 'morpion', 'v
… [1737 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Prototype chiffres A/B bruit, stratifié et politique 60

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import corpus_interlingua as C\nfrom tools.interactions import actions as A\nfrom tools.interactions import modele_interlingua as M\nfrom tools.interactions import formats as F\n … [3419 caractères tronqués]`

  ```
fold 0 clean 1.0 bruite 1.0 NB clean 1.0 NB bruite 1.0
fold 1 clean 1.0 bruite 1.0 NB clean 1.0 NB bruite 1.0
fold 2 clean 1.0 bruite 1.0 NB clean 1.0 NB bruite 1.0
fold 3 clean 1.0 bruite 1.0 NB clean 1.0 NB bruite 1.0
fold 4 clean 1.0 bruite 1.0 NB clean 1.0 NB bruite 1.0
time noise seed0 0.713
actions uniques 9
capacite acc [1.0, 1.0, 1.0] n_classes 3
action acc [0.7857, 0.7857, 0.7857] n_classes 9
time strat 0.12
policy NB 0.7
Counter({'execution': 8, 'confirmation': 8, 'clarification': 8, 'refus': 8, 'annulation': 8}) Counter({'execution': 4, 'confirmation': 4, 'clarification': 4, 'refus': 4, 'annulation': 4})
numpy 0.7
numpy 0.7
numpy 0.7
time pol 0.124
  ```

### 🤖 Assistant

⏵ Inspection des 12 actions et de l'écart 9/12 labels

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '440,480p' tools/interactions/corpus_interlingua.py && python3 - <<'PY'\nfrom tools.interactions import actions as A, corpus_interlingua as C\nacts=A._actions_mesure()\nfor i,a in enumerate(acts):\n    print(i,a)\neas=C.exempl … [293 caractères tronqués]`

  ```
f: sum(1 for e in exemples if e["format"] == f) for f in A.FORMATS_ACTION},
            "par_split": {s: sum(1 for e in exemples if e["split"] == s)
                          for s in ("train", "dev", "test")}},
    }


def _variante_surface(surface: str, fid: str) -> str:
    """Variante de surface sémantiquement équivalente (casse/espaces/ordre JSON)."""
    if fid == "commande-console":
        jetons = shlex.split(surface)
        if jetons:
            jetons[0] = jetons[0].upper()
        variante = "  ".join(shlex.quote(j) for j in jetons)
        if variante == surface:
            variante = " " + surface + " "
        return variante
    obj = json.loads(surface)
    inverse = {k: obj[k] for k in reversed(list(obj))}
    variante = json.dumps(inverse, ensure_ascii=False, separators=(",", ":"))
    if variante == surface:
        variante = json.dumps(inverse, ensure_ascii=False, indent=1)
    return variante


def _label_action(r: dict) -> dict:
    return {"domaine": r["corps"]["domaine"], "verbe": r["corps"]["verbe"],
            "cible": r["corps"]["cible"]}


def _params_variante(act: dict, params: dict, k: int) -> dict | None:
    """Variante valide de paramètres (te
… [3498 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\neas=C.exemples_actions_stratifies(); ex=eas['exemples']\ntr=[e for e in ex if e['split']=='train']; dev=[e for e in ex if e['split']== … [1091 caractères tronqués]`

  ```
action_dict9 classes 9 acc 0.7857
 confusion [('morpion:jouer:case:0', 'morpion:jouer:case:8'), ('morpion:jouer:case:0', 'morpion:jouer:case:8'), ('morpion:jouer:case:2', 'morpion:jouer:case:8'), ('morpion:jouer:case:2', 'morpion:jouer:case:8'), ('maths:calculer:formule:2^2+3*2', 'maths:calculer:formule:2^3'), ('maths:calculer:formule:2^2+3*2', 'maths:calculer:formule:2^3')]
index_action12 classes 12 acc 0.6071
 confusion [('0', '2'), ('0', '2'), ('1', '0'), ('1', '0'), ('3', '2'), ('3', '2'), ('6', '5'), ('6', '5'), ('9', '11'), ('9', '11')]
--- features size 3 [('jouer', 1), ('case', 1), ('0', 1)]
  ```

### 🤖 Assistant

⏵ Inspection des surfaces d'actions et features

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\neas=C.exemples_actions_stratifies()\nseen=set()\nfor e in eas['exemples']:\n    if e['index_action'] in (0,8) and e['variante']=='base … [394 caractères tronqués]`

  ```
train commande-console jouer case:0
 tokens {'jouer': 1, 'case': 1, '0': 1}
dev requete-http {"cible": "case:0", "domaine": "morpion", "parametres": {}, "verbe": "jouer"}
 tokens {'cible': 1, 'case': 1, '0': 1, 'domaine': 1, 'morpion': 1, 'parametres': 1, 'verbe': 1, 'jouer': 1}
test evenement-ui {"cible": "case:0", "domaine": "morpion", "evenement": "action", "parametres": {}, "verbe": "jouer"}
 tokens {'cible': 1, 'case': 1, '0': 1, 'domaine': 1, 'morpion': 1, 'evenement': 1, 'action': 1, 'parametres': 1, 'verbe': 1, 'jouer': 1}
dev commande-console traduire texte texte='Le chat dort.' de=fr vers=en
 tokens {'traduire': 1, 'texte': 2, 'le': 1, 'chat': 1, 'dort': 1, 'de': 1, 'fr': 1, 'vers': 1, 'en': 1}
test requete-http {"cible": "texte", "domaine": "traduction", "parametres": {"de": "fr", "texte": "Le chat dort.", "vers": "en"}, "verbe": "traduire"}
 tokens {'cible': 1, 'texte': 2, 'domaine': 1, 'traduction': 1, 'parametres': 1, 'de': 1, 'fr': 1, 'le': 1, 'chat': 1, 'dort': 1, 'vers': 1, 'en': 1, 'verbe': 1, 'traduire': 1}
train evenement-ui {"cible": "texte", "domaine": "traduction", "evenement": "action", "parametres": {"de": "fr", "texte": "Le chat dort.", "vers": "en"}, "ver
… [324 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tester features neutres filtrées pour actions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\neas=C.exemples_actions_stratifies(); ex=eas['exemples']\ntr=[e for e in ex if e['split']=='train']; dev=[e for e in ex if … [1448 caractères tronqués]`

  ```
filt action9 [0.7857, 0.7857, 0.7857] nfeat 3
filt index12 [0.6071, 0.6071, 0.6071] nfeat 3
filt capacite [1.0, 1.0, 1.0] nfeat 3
sample {'case': 1, '0': 1, 'domaine': 1, 'morpion': 1, 'evenement': 1, 'action': 1, 'parametres': 1, 'verbe': 1, 'jouer': 1}
vals action9 [0.5714, 0.5, 0.5714] nfeat 3
vals index12 [0.5714, 0.5, 0.5714] nfeat 3
vals capacite [1.0, 1.0, 1.0] nfeat 3
sample {'morpion': 1, 'action': 1, 'jouer': 1}
  ```

### 🤖 Assistant

⏵ Prototype acte final et contrôles politique 60

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nfrom tools.interactions.sondes import sonde\nti=C.traces_interaction(60); traces=ti['traces']; coup=int(len(traces)*2/3)\ntr=traces[:c … [886 caractères tronqués]`

  ```
famille Counter({'execution': 8, 'confirmation': 8, 'clarification': 8, 'refus': 8, 'annulation': 8}) Counter({'execution': 4, 'confirmation': 4, 'clarification': 4, 'refus': 4, 'annulation': 4})
 NB 0.7
 numpy 0.7
 numpy 0.7
 numpy 0.7
 maj execution 0.2
acte_final Counter({'execution': 24, 'refus': 8, 'annulation': 8}) Counter({'execution': 12, 'refus': 4, 'annulation': 4})
 NB 0.55
 numpy 0.7
 numpy 0.7
 numpy 0.7
 maj execution 0.6
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite : applique C4c directement dans modele_interlingua.py + test + rapport/JSON (interpréteur sur exemples_actions_stratifies, encodeur sur corpus_semantique_bruite, politique sur traces n=60, contrôles/A/B), lance le test + porte, puis rends compte ≤7 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Application des enrichissements C4c au module principal

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def features_action(surface: str) -> dict[str, int]:\n    \"\"\"Sac de mots de la surface d'action : jamais le format, jamais la capacité gold.\"\"\"\n    return features_texte(su … [3607 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "    def predire_acte(self, evenement: dict) -> dict:\n        self.modele._exige()\n        features = features_evenement(evenement)\n        res = _predire_abstention(self.modele … [1003 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout encodeur bruité, interpréteur stratifié et politique 60

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def evaluer_decodeur(n: int = 60, seed: int = 0) -> dict:", "new_string": "def _evaluer_encodeur_bruite_seed(seed: int, n: int = 60) -> dict:\n    \"\"\"Encodeur C4 : entraîné sur … [6368 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def evaluer_politique(seeds: tuple[int, ...] = (0, 1), n_traces: int = 30) -> dict:", "new_string": "def _label_action_semantique(action: dict) -> str:\n    return f\"{action.get( … [10677 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lecture de la politique pour enrichissement ciblé

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def evaluer_politique\\|def mesurer\" tools/interactions/modele_interlingua.py && sed -n '1010,1185p' tools/interactions/modele_interlingua.py", "description": "Afficher politique courante"}`

  ```
981:def evaluer_politique(seeds: tuple[int, ...] = (0, 1, 2), n_traces: int = 60) -> dict:
1062:def mesurer(seeds: tuple[int, ...] = (0, 1, 2), n: int = 60,
            except Refus as exc:
                if exc.code != "HORS_DOMAINE":
                    raise
                refuses += 1
                preds.append("__refus__")
        refus = {}
        try:
            pol.predire_acte({"type": "demande", "surface": "xyzzy plugh quux"})
            refus["hors_domaine"] = False
        except Refus as exc:
            refus["hors_domaine"] = exc.code == "HORS_DOMAINE"
        try:
            PolitiqueInteraction().predire_acte(test[0]["evenements"][0])
            refus["non_entraine"] = False
        except Refus as exc:
            refus["non_entraine"] = exc.code == "PORT_NON_ENTRAINE"
        # contrôle : étiquettes permutées cycliquement
        classes = sorted(set(y_tr))
        tourne = {classes[i]: classes[(i + 1) % len(classes)] for i in range(len(classes))}
        pol_perm = PolitiqueInteraction(seed=seed)
        pol_perm.fit(f_tr, [tourne[y] for y in y_tr])
        perm_acc = _exactitude(y_te, [pol_perm.classes[i]
                                      for i in 
… [6111 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '981,1015p' tools/interactions/modele_interlingua.py", "description": "Voir début evaluer_politique"}`

  ```
def evaluer_politique(seeds: tuple[int, ...] = (0, 1, 2), n_traces: int = 60) -> dict:
    ti = C.traces_interaction(n_traces)
    traces = ti["traces"]
    coupure = int(len(traces) * 2 / 3)  # split temporel 20/10 pour n=30
    train = traces[:coupure]
    test = traces[coupure:]
    f_tr = [features_evenement(t["evenements"][0]) for t in train]
    y_tr = [t["famille"] for t in train]
    f_te = [features_evenement(t["evenements"][0]) for t in test]
    y_te = [t["famille"] for t in test]
    ids_tr = {t["id"] for t in train}
    ids_te = {t["id"] for t in test}
    # majorité
    compte: dict[str, int] = {}
    for y in y_tr:
        compte[y] = compte.get(y, 0) + 1
    majorite = sorted(compte.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
    maj_acc = _exactitude(y_te, [majorite] * len(y_te))
    nb = sonde(list(zip(f_tr, y_tr)), list(zip(f_te, y_te)), lambda x: x)
    par_seed = []
    for seed in seeds:
        pol = PolitiqueInteraction(seed=seed)
        pol.fit(f_tr, y_tr)
        preds, refuses, confs = [], 0, []
        for t in test:
            try:
                r = pol.predire_acte(t["evenements"][0])
                preds.append(r["acte"])
                confs
… [219 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def evaluer_politique(seeds: tuple[int, ...] = (0, 1, 2), n_traces: int = 60) -> dict:\n    ti = C.traces_interaction(n_traces)\n    traces = ti[\"traces\"]\n    coupure = int(len … [20503 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "        e, d, i, po = m[\"encodeur\"], m[\"decodeur\"], m[\"interpreteur\"], m[\"politique\"]\n        print(f\"  encodeur : test {e['test']} vs NB {e['classique_test']}\"\n       … [2249 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Test initial du module enrichi et vérification des chiffres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -i 's/maischange/mais change/' tools/interactions/modele_interlingua.py && python3 - <<'PY'\nimport time, json\nfrom tools.interactions import modele_interlingua as M\nt0=time.perf_counter(); m=M.mesurer(seeds=(0,1)); print('temp … [1070 caractères tronqués]`

  ```
temps 3.803
controles {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': False}
neg {"fuite_train_test": 0, "etiquettes_permutees": 0.0, "chute_etiquettes_permutees": 1.0, "corpus_permute": 0.325, "chute_corpus_permute": 0.675, "invariance_format": 1.0, "modele_non_entraine_refuse": true, "surface_corrompue_hors_domaine_refuse": true, "aucun_acces_labels_features": false, "determinisme_encodeur": true, "determinisme_decodeur": true, "bruite_gold_conserve": true, "bruite_fuite_zero": true, "bruite_etiquettes_permutees_chutent": true, "stratifie_fuite_zero": true, "stratifie_etiquettes_permutees_chutent": true, "politique_temporel_disjoint": true}
bruite {'seeds': [0, 1], 'n_docs': 60, 'n_formats': 6, 'n_exemples_par_seed': 360, 'source': 'C3c corpus_semantique_bruite (variantes bruitées, gold conservé)', 'propre_test': 1.0, 'bruite_test': 1.0, 'chute_bruite': 0.0, 'robustesse': 1.0, 'nb_propre_test': 1.0, 'nb_bruite_test': 1.0, 'delta_numpy_moins_nb_bruite': 0.0, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 1.0, 'fuite': 0, 'gold_conserve': True, 'controles': {'fuite_zero': True, 'gold_conser
… [2278 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostiquer le contrôle labels absents

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import modele_interlingua as M, corpus_interlingua as C\nenc=M.evaluer_encodeur((0,),60)\nprint('enc', all(p['refus']['labels_absents_features'] for p in enc['par_seed']))\neb=M.evaluer_encod … [770 caractères tronqués]`

  ```
enc True
eb True
act True [True]
as True
pol False
intersection trace-01 confirmation {'type': 'demande', 'surface': '{"cible": "texte", "domaine": "traduction", "parametres": {"de": "fr", "texte": "Le chat dort.", "vers": "en"}, "verbe": "traduire"}', 'format': 'requete-http'} {'cible'}
  ```

### 🤖 Assistant

⏵ Filtrage A1 des features d'événement de politique

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def features_evenement(evenement: dict) -> dict[str, int]:\n    \"\"\"Features neutres du premier événement (surface ou candidats), sans type/label.\"\"\"\n    if \"surface\" in e … [646 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py": file changed since it was read — re-read the file, then retry
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def features_evenement\" -A 8 tools/interactions/modele_interlingua.py", "description": "Relire features_evenement"}`

  ```
340:def features_evenement(evenement: dict) -> dict[str, int]:
341-    """Features neutres du premier événement (surface ou candidats), sans type/label."""
342-    if "surface" in evenement:
343-        return features_texte(evenement["surface"])
344-    if "candidats" in evenement:
345-        return _features_sans_metadonnees(evenement["candidats"])
346-    return _features_sans_metadonnees(evenement)
347-
348-
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "offset": 338, "limit": 12}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py</path>
<type>file</type>
<content>
338: # --------------------------------------------------------------------------- 4. politique
339: 
340: def features_evenement(evenement: dict) -> dict[str, int]:
341:     """Features neutres du premier événement (surface ou candidats), sans type/label."""
342:     if "surface" in evenement:
343:         return features_texte(evenement["surface"])
344:     if "candidats" in evenement:
345:         return _features_sans_metadonnees(evenement["candidats"])
346:     return _features_sans_metadonnees(evenement)
347: 
348: 
349: class PolitiqueInteraction:

(Showing lines 338-349 of 1266. Use offset=350 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "def features_evenement(evenement: dict) -> dict[str, int]:\n    \"\"\"Features neutres du premier événement (surface ou candidats), sans type/label.\"\"\"\n    if \"surface\" in e … [646 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification rapide après filtre A1

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import modele_interlingua as M\nt0=time.perf_counter(); m=M.mesurer(seeds=(0,1,2)); print('temps', m['temps_s'], round(time.perf_counter()-t0,3))\nprint('controles', m['controles … [1061 caractères tronqués]`

  ```
temps 5.2622 5.262
controles {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True}
neg all bool True
pol {'n_traces': 60, 'n_train': 40, 'n_test': 20, 'majoritaire_test': 0.2, 'classique_test': 0.7, 'numpy_test': 0.65, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 0.65, 'tailles_par_famille': {'execution': 12, 'confirmation': 12, 'clarification': 12, 'refus': 12, 'annulation': 12}, 'tailles_par_famille_test': {'execution': 4, 'confirmation': 4, 'clarification': 4, 'refus': 4, 'annulation': 4}, 'controles': {'temporel_disjoint': True, 'familles_equilibrees': True, 'actes_6_couverts': True, 'rejeu_identique': True, 'rejeu_altere_different': True, 'etiquettes_permutees_chutent': True, 'refus': True, 'labels_absents_features': True}}
acte_final {'n_classes': 3, 'majoritaire_test': 0.6, 'classique_test': 0.55, 'numpy_test': 0.7, 'delta_numpy_moins_classique': 0.15, 'delta_numpy_moins_majoritaire': 0.1, 'etiquettes_permutees': 0.15, 'seeds': [0, 1, 2]}
enc_b {'propre_test': 1.0, 'bruite_test': 1.0, 'chute_bruite': 0.0, 'robustesse': 1.0, 'nb_propre_test': 1.0, 'nb_bruite_test': 1.0, 'delta_numpy
… [607 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout des nouveaux tests C4c

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py", "old_string": "    def test_mesure_structure_controles_json_strict(self) -> None:\n        m = M.mesurer(seeds=(0,))\n        self.assertEqual(m[\"schema\"], \"drave.mesure.interlingu … [9299 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Optimiser le test CLI avec mock de mesure

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py", "old_string": "    def test_controles_transverses_cli_mesure_json_strict(self) -> None:\n        import pathlib\n        import tempfile\n        m = M.mesurer(seeds=(0,))\n        fo … [3019 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lancement des tests unitaires du module

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_modele_interlingua -v", "description": "Exécuter les tests du modèle Interlingua"}`

  ```
encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  encodeur bruité : propre 1.0 → bruité 1.0 (chute 0.0) · NB bruité 1.0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  interpréteur stratifié : capacité 1.0 vs classique 1.0 · action_sem 0.7857 vs 1.0 · action_12 0.6071
  politique : numpy 0.65 vs NB 0.7 · majoritaire 0.2 · acte_final 0.7 (NB 0.55, maj 0.6)
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True} · temps 2.0052s
[stderr]
test_aucun_acces_labels_par_feature (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_aucun_acces_labels_par_feature) ... ok
test_controles_transverses_cli_mesure_json_strict (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_controles_transverses_cli_mesure_json_strict) ... ok
test_decodeur_fidelite_determinisme (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_decodeur_fidelite_determinisme) ... ok
test_encodeur_bruite_robustesse_et_controles (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.
… [1457 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du JSON de mesure et rédaction du rapport

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json && python3 - <<'PY'\nimport json\nm=json.load(open('reports/interlingua-modele-natif.json'))\nprint('temps', m['temps_s'])\nprint('contro … [1285 caractères tronqués]`

  ```
encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  encodeur bruité : propre 1.0 → bruité 1.0 (chute 0.0) · NB bruité 1.0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  interpréteur stratifié : capacité 1.0 vs classique 1.0 · action_sem 0.7857 vs 1.0 · action_12 0.6071
  politique : numpy 0.65 vs NB 0.7 · majoritaire 0.2 · acte_final 0.7 (NB 0.55, maj 0.6)
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True} · temps 5.194s
temps 5.194
controls {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True}
eb {'propre_test': 1.0, 'bruite_test': 1.0, 'chute_bruite': 0.0, 'robustesse': 1.0, 'nb_propre_test': 1.0, 'nb_bruite_test': 1.0, 'delta_numpy_moins_nb_bruite': 0.0, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 1.0, 'fuite': 0, 'gold_conserve': True}
st capacite {'n_classes': 3, 'numpy_test': 1.0, 'classique_test': 1.0, 'delta_numpy_moins_classique': 0.0, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 1.0, 'refus_test_moyen':
… [3375 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport C4c

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md", "content": "# C4c — baseline modèle natif Interlingua enrichie\n\n**Verdict court** : encodeur robuste au bruit (propre 1,0 → bruité 1,0, chute 0,0, égalité NB) ;\ninterpréteur stratifié : ca … [7401 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md": file has not been read — read the file, then retry
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md", "limit": 5}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md</path>
<type>file</type>
<content>
1: # C4 — baseline modèle natif sur l'interlingua
2: 
3: **Verdict court** : encodeur 1,0 (égalité avec Naïve Bayes, plafond du corpus jouet) ; décodeur
4: symbolique 360/360 fidèle ; interpréteur d'action **négatif structurel** (0,0 vs 1,0 classique) ;
5: politique **négatif face à Naïve Bayes** (0,5 vs 0,6, majoritaire 0,2). Tous les contrôles

(Showing lines 1-5 of 68. Use offset=6 to continue.)
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md", "content": "# C4c — baseline modèle natif Interlingua enrichie\n\n**Verdict court** : encodeur robuste au bruit (propre 1,0 → bruité 1,0, chute 0,0, égalité NB) ;\ninterpréteur stratifié : ca … [7413 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time bash tools/porte-interlingua.sh", "description": "Lancer la porte Interlingua"}`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 79 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 10 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 79 tests, 9.47 s)
[stderr]

real	0m9,482s
user	0m9,338s
sys	0m0,217s
  ```

### 🤖 Assistant

⏵ Vérification des features, JSON et fichiers modifiés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo '--- diff stat cibles' && git diff --stat -- tools/interactions/modele_interlingua.py tools/tests/interactions/test_modele_interlingua.py reports/rapport-interlingua-modele-natif.md reports/interlingua-mode … [1007 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/4b4881ed-d8b8-49cb-8ef2-2c793b054f41/digest.md
 M journal/sessions/4b4881ed-d8b8-49cb-8ef2-2c793b054f41/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/interlingua-modele-natif.json
 M reports/rapport-interlingua-modele-natif.md
 M tools/interactions/modele_interlingua.py
 M tools/tests/interactions/test_modele_interlingua.py
--- diff stat cibles
 reports/interlingua-modele-natif.json              | 802 ++++++++++++++++++++-
 reports/rapport-interlingua-modele-natif.md        | 140 ++--
 tools/interactions/modele_interlingua.py           | 519 ++++++++++++-
 .../tests/interactions/test_modele_interlingua.py  | 117 +++
 4 files changed, 1469 insertions(+), 109 deletions(-)
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 115, in corpus_semantique
    docs = CI.documents_formats_robustes(n)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_
… [219 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Re-vérifier les tokens interdits avec un corpus valide

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\ncs=C.corpus_semantique(60,0)\nf=M.features_surface(cs['documents'][0]['surfaces']['markdown'],'markdown')\nprint('doc tok … [821 caractères tronqués]`

  ```
doc tokens interdits {'type'}
keys sample ['0', 'alpha', 'beta', 'delta', 'document', 'epsilon', 'gamma', 'liste', 'paragraphes', 'titre', 'type', 'zeta']
action tokens interdits set()
event tokens interdits {'capacite'}
json strict relu ok, temps 5.194 controles True
  ```

### 🤖 Assistant

⏵ Localiser le token capacité dans les features d'événement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nti=C.traces_interaction(60)\nfor t in ti['traces']:\n    ev=t['evenements'][0]\n    f=M.features_evenement(ev)\n    if 'capacite' in f … [153 caractères tronqués]`

  ```
trace-02 clarification dict_keys(['type', 'candidats'])
{'type': 'demande', 'candidats': [{'schema': 'drave.action', 'version': 1, 'operation': 'interpreter', 'ok': True, 'format': 'commande-console', 'surface': 'jouer case:0', 'corps': {'domaine': 'morpion', 'nature': 'action', 'verbe': 'jouer', 'cible': 'case:0', 'parametres': {}}, 'annotation': {'format': 'commande-console', 'source': 'codec-action', 'confiance': 1.0, 'langue': 'und', 'surface_sha256': '8256beaf393d8e83d0b0224f047b76ce81b1b1b92e3120d9288b6cca8b2d4802'}, 'empreinte': 'c68c8a442af002ef4fb5d7d379418567dde2e4260c79cfe26224b11a79106e6d', 'candidats': [], 'refus': None, 'trace': [{'et
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as C\nti=C.traces_interaction(60)\nev=ti['traces'][2]['evenements'][0]\ndef find(x, path=''):\n    if isinstance(x,dict):\n        for k,v in x.items():\n            … [349 caractères tronqués]`

  ```
VAL .candidats[0].trace[1].etape 'capacite'
KEY .candidats[0].capacite 'morpion.jouer'
VAL .candidats[1].trace[1].etape 'capacite'
KEY .candidats[1].capacite 'maths.calculer'
  ```

### 🤖 Assistant

⏵ Nettoyage métadonnées sur features d'événement candidats

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np=Path('tools/interactions/modele_interlingua.py')\ns=p.read_text()\nold='''def features_evenement(evenement: dict) -> dict[str, int]:\n    \"\"\"Features neutres du premier événement (surf … [1607 caractères tronqués]`

  ```
event tokens interdits set()
pol 0.65 0.2 0.7 0.0 0.7 0.55 0.6 True {'temporel_disjoint': True, 'familles_equilibrees': True, 'actes_6_couverts': True, 'rejeu_identique': True, 'rejeu_altere_different': True, 'etiquettes_permutees_chutent': True, 'refus': True, 'labels_absents_features': True}
  ```

### 🤖 Assistant

⏵ Corriger la nuance A1 du rapport et régénérer JSON/tests/porte

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md", "old_string": "- Features **neutres** : sac de mots `sondes.features_texte/aplatir` ; filtres A1 conservés\n  (`_CLES_METADONNEES_INTERDITES`, `_CLES_FEATURES_INTERDITES`, exception `type=doc … [505 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json >/tmp/c4c_cli.txt && cat /tmp/c4c_cli.txt && time python3 -m unittest tools.tests.interactions.test_modele_interlingua -v >/tmp/c4c_tests … [158 caractères tronqués]`

  ```
encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  encodeur bruité : propre 1.0 → bruité 1.0 (chute 0.0) · NB bruité 1.0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  interpréteur stratifié : capacité 1.0 vs classique 1.0 · action_sem 0.7857 vs 1.0 · action_12 0.6071
  politique : numpy 0.65 vs NB 0.7 · majoritaire 0.2 · acte_final 0.7 (NB 0.55, maj 0.6)
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True} · temps 5.7142s
OK
  encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  encodeur bruité : propre 1.0 → bruité 1.0 (chute 0.0) · NB bruité 1.0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  interpréteur stratifié : capacité 1.0 vs classique 1.0 · action_sem 0.7857 vs 1.0 · action_12 0.6071
  politique : numpy 0.65 vs NB 0.7 · majoritaire 0.2 · acte_final 0.7 (NB 0.55, maj 0.6)
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'decodeur': True, 'interpreteur': True, 'interpreteur_stratifie': True, 'politique': True} · temps 1.9693s
=== PORTE INTER
… [1357 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du compte rendu au parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "C4c terminé, sans commit, 4 fichiers seuls touchés : tools/interactions/modele_interlingua.py, tools/tests/interactions/test_modele_interlingua.py, reports/rapport-interlingua-modele-natif.md, reports/interlingua-modele-natif.json.\nAP … [1500 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu C4c final
- Sans commit ; 4 fichiers modifiés : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingua-modele-natif.md`, `reports/interlingua-modele-natif.json`.
- API : existant conservé + `features_action_neutres`, `InterpreteurAction(cible="action")`, `predire_famille`, `evaluer_encodeur_bruite`, `evaluer_interpreteur_stratifie`, `acte_final`, `mesurer`/CLI `--mesure` enrichis (version 1).
- A/B : encodeur propre 1,0 → bruité 1,0 (chute 0,0, NB 1,0) ; stratifié capacité 1,0 vs classique 1,0, action sémantique 0,7857 vs 1,0, action 12 classes 0,6071 (ancien split 0,0) ; politique 60 traces famille 0,65 vs NB 0,7 vs majoritaire 0,2, acte final 0,7 vs 0,55/0,6 ; décodeur 360/360.
- Contrôles : fuite=0, gold bruité conservé, permutées chutent, labels absents des features (A1), `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/abstention/action inconnue, JSON strict sans NaN.
- Tests/porte/temps : 12 tests (8 existants + 4 nouveaux) en 5,25 s ; porte verte 79 tests en 9,78 s ; mesure 3 seeds 5,7 s.
- Limites : `torch` absent (softmax linéaire), corpus synthétique, décodeur symbolique, 12 actions=9 labels sémantiques, 5 familles≠6 actes, pas de B13/T15/DRVM ni gold humain.

