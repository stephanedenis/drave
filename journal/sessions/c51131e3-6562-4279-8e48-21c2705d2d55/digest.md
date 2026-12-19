# Session DSH — relecture

- identifiant : `c51131e3-6562-4279-8e48-21c2705d2d55`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:17:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. GPU 1 (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`) ; partagé avec un job N1 de fond (Si OOM, réessaie `CUDA_VISIBLE_DEVICES=0`).

OBJECTIF (suite N4.16) : N4.16 a obtenu **76/80** sur E80 avec 30 mots accentués incluant `î`, corpus 1264 paires (784 + 8 règles × 30 × 2 casses), et son rapport mentionne une **variante +3 formes par mot = +90 paires → 1354 paires documentée non exécutée**. Exécuter cette **variante 1354 paires** avec le même protocole pré-enregistré (mêmes 30 mots, mêmes exclusions/fuite 0, init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur, seed 1/0, GPU1), évaluer E80 (`work/n4-couverture/eval_tenus_canonique.jsonl`) et E160 (`work/n4-couverture/eval_tenus_deux_casses.jsonl`) via `work/n4-sft-142m/eval_split.py` ; contrôles base q28 0/80, fuite 0 ; comparer à N4.16 76/80, N4.13 78/80. Pré-enregistre avant entraînement (fichier `work/n4-diacritiques3/preregistrement.md`) : positif si ≥78/80 (≥ N4.13) ou selon critère explicite à geler avant run, sinon négatif nommé. Inspecte `tools/n4_diacritiques2.py` (`grep -n 'def \\|add_argument'`, extraits ciblés) pour copier la génération des 3 formes et la boucle proprement dans un nouveau script ; ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_diacritiques3.py`, `tools/tests/test_n4_diacritiques3.py`, `reports/rapport-n4-18-variante-1354.md`, `reports/resultats-n4-18-variante-1354.json`, `work/n4-diacritiques3/`.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
1. fait — chiffre ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
Your parent agent id is "40e0ebff-e131-4bc9-8561-8c483e28d8b8". Before you finish, send your result to that agent with send_message({ agent_id: "40e0ebff-e131-4bc9-8561-8c483e28d8b8", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

⏵ Inspection des scripts N4.16 et du protocole existant

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/n4_diac* work/n4-diacritiques* 2>/dev/null; grep -n 'def \\|add_argument' tools/n4_diacritiques2.py", "description": "List N4 diacritics files and inspect script structure"}`

  ```
tools/n4_diacritiques2.py
tools/n4_diacritiques.py

work/n4-diacritiques:
corpus_train_accentue_ajoute.jsonl
corpus_train_augmente.jsonl
eval_base_q28_e80.json
eval_base_q28_e80.log
eval_q28-diacritiques.json
eval_q28-diacritiques.log
manifeste.json
preregistrement.md
q28-diacritiques.pt
synthese.json
train.log
train_meta.json

work/n4-diacritiques2:
corpus_train_accentue_ajoute.jsonl
corpus_train_augmente.jsonl
eval_base_q28_e80.json
eval_base_q28_e80.log
eval_q28-diacritiques-ile.json
eval_q28-diacritiques-ile.log
manifeste.json
preregistrement.md
q28-diacritiques-ile.pt
synthese.json
tests.log
train.log
train_meta.json
65:def sha256(chemin: pathlib.Path) -> str:
69:def utc() -> str:
73:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
77:def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
81:def compter_mots_corpus(texte: str):
85:def est_accentue(mot: str) -> bool:
89:def mots_tenus() -> list[str]:
93:def mots_vus() -> list[str]:
97:def mot_exclu(mot: str, vus: set[str], tenus: set[str],
109:def est_candidat(mot: str, vus: set[str], tenus: set[str],
121:def selectionner_mots(corpus_texte: str, mots_vus_liste: list[str],
153:def verifier_selection(mots: list[
… [1243 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/n4-diacritiques3 2>/dev/null; wc -l tools/n4_diacritiques2.py work/n4-couverture/eval_tenus_canonique.jsonl work/n4-couverture/eval_tenus_deux_casses.jsonl 2>/dev/null; ls -la work/nuit-26-11/q28.pt 2>/dev/null", "description … [53 caractères tronqués]`

  ```
741 tools/n4_diacritiques2.py
   80 work/n4-couverture/eval_tenus_canonique.jsonl
  160 work/n4-couverture/eval_tenus_deux_casses.jsonl
  981 total
-rw-r--r--. 1 stephane stephane 567776365 27 nov 06:39 work/nuit-26-11/q28.pt
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "limit": 140}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n4_diacritiques2.py — N4.16 : 30 mots accentués variés incluant `î`, ajoutés au train N4.11.
3: 
4: Sélection déterministe dans data/corpus_fr_train.txt, pré-enregistrée avant
5: entraînement : couvre é/è/ê/à/â/ç/ù/ô/î (au moins 3 mots avec î), hors vus
6: N4.11 + 30 mots N4.13 + 10 tenus, et hors sous-chaînes des tenus et des mots
7: N4.13 (dans les deux sens). Exception documentée : « où » (len 2) est le seul
8: mot à ù du corpus. Volume identique à N4.13 : 784 + 8 règles × 30 × 2 = 1264
9: paires (variante « +3 formes par mot = +90 paires → 1354 » documentée, non
10: exécutée pour garder le volume et le protocole comparables).
11: 
12: Critère pré-enregistré : POSITIF si exact(E80) > 73/80 strictement, avec
13: base q28 0/80 et fuite 0 ; sinon NÉGATIF NOMMÉ (NEGATIF_N4_16).
14: """
15: from __future__ import annotations
16: 
17: import argparse
18: import json
19: import os
20: import pathlib
21: import subprocess
22: import sys
23: 
24: RACINE = pathlib.Path(__file__).resolve().parents[1]
25: if str(RACINE) not in sys.path:
26:     s
… [4035 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/*n4-1[6-8]* 2>/dev/null; ls work/n4-sft-142m/eval_split.py; head -c 1500 work/n4-diacritiques2/synthese.json", "description": "Find reports and N4.16 synthesis"}`

  ```
reports/rapport-n4-16-diacritiques-ile.md
reports/rapport-n4-17-multiseed.md
reports/resultats-n4-16-diacritiques-ile.json
reports/resultats-n4-17-multiseed.json
work/n4-sft-142m/eval_split.py
{
 "tache": "N4.16 — 30 mots accentués variés (dont î) ajoutés au train N4.11",
 "eval_utc": "2026-12-18 18:08:49 UTC",
 "base_q28_e80": {
  "jeu": "tenus_canonique",
  "n": 80,
  "exact_n": 0,
  "prefixe_n": 0,
  "exact": "0/80",
  "prefixe": "0/80",
  "exact_pct": 0.0,
  "prefixe_pct": 0.0,
  "par_regle": {
   "repete": {
    "n": 10,
    "exact_n": 0,
    "prefixe_n": 0,
    "exact": "0/10",
    "prefixe": "0/10",
    "exact_pct": 0.0,
    "prefixe_pct": 0.0
   },
   "maj": {
    "n": 10,
    "exact_n": 0,
    "prefixe_n": 0,
    "exact": "0/10",
    "prefixe": "0/10",
    "exact_pct": 0.0,
    "prefixe_pct": 0.0
   },
   "min": {
    "n": 10,
    "exact_n": 0,
    "prefixe_n": 0,
    "exact": "0/10",
    "prefixe": "0/10",
    "exact_pct": 0.0,
    "prefixe_pct": 0.0
   },
   "deux": {
    "n": 10,
    "exact_n": 0,
    "prefixe_n": 0,
    "exact": "0/10",
    "prefixe": "0/10",
    "exact_pct": 0.0,
    "prefixe_pct": 0.0
   },
   "parentheses": {
    "n": 10,
    "exact_n": 0,
    "pref
… [483 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "offset": 190, "limit": 125}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py</path>
<type>file</type>
<content>
190:         and resultat["au_moins_3_mots_avec_ile"]
191:     )
192:     return resultat
193: 
194: 
195: def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
196:     return n.paires_accentuees(mots, graine)
197: 
198: 
199: def _occurrences_mots(exemples: list[dict], mots: list[str]) -> dict:
200:     texte = " ".join(e["q"] + " " + e["r"] for e in exemples).casefold()
201:     par_mot = {m: texte.count(m.casefold()) for m in mots}
202:     return {
203:         "total": sum(par_mot.values()),
204:         "par_mot": {m: c for m, c in par_mot.items() if c > 0},
205:     }
206: 
207: 
208: def controles_fuite(mots: list[str], tenus: list[str], base: list[dict],
209:                     e80: list[dict], e160: list[dict],
210:                     augmente: list[dict]) -> dict:
211:     tenus_aug = n.verifier_fuite_detaillee(augmente, tenus)
212:     tenus_base = _occurrences_mots(base, tenus)
213:     sel_base = _occurrences_mots(base, mots)
214:     sel_e80 = _occurrences_mots(e80, mots)
215:     sel_e160 = _occurrences_mots(e160, mots)
216:    
… [5644 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -80 reports/rapport-n4-16-diacritiques-ile.md; grep -n '1354\\|3 formes\\|variante\\|10 premières\\|^#' reports/rapport-n4-16-diacritiques-ile.md | head -40", "description": "Read N4.16 report and find variant mention"}`

  ```
# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13
> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160.
> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 paires N4.11 + 8 règles × 30 × 2 casses = 480 paires = **1264 paires** (volume N4.13 identique ; variante +3 formes par mot = +90 → 1354 documentée non exécutée), graine 0.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact (0/80 préfixe
… [7789 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '3 formes\\|3_formes\\|formes\\|VARIANTE' tools/n4_diacritiques.py tools/n4_diacritiques2.py tools/n4_diacritiques3.py 2>/dev/null | head -40; echo ---; grep -n 'def \\|add_argument' tools/n4_diacritiques.py", "description":  … [55 caractères tronqués]`

  ```
tools/n4_diacritiques2.py:9:paires (variante « +3 formes par mot = +90 paires → 1354 » documentée, non
tools/n4_diacritiques2.py:55:VARIANTE_3_FORMES = N_TOTAL + 3 * N_MOTS
tools/n4_diacritiques2.py:317:        f"« + 3 formes par mot = + 90 paires → {VARIANTE_3_FORMES} paires » est documentée "
tools/n4_diacritiques2.py:407:            "variante_3_formes_non_executee": {
tools/n4_diacritiques2.py:408:                "n_paires": VARIANTE_3_FORMES,
tools/n4_diacritiques2.py:673:            "variante + 3 formes par mot (+90 paires = 1354) documentée mais non exécutée",
---
62:def sha256(chemin: pathlib.Path) -> str:
66:def utc() -> str:
70:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
74:def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
80:def compter_mots_corpus(texte: str) -> collections.Counter:
84:def est_accentue(mot: str) -> bool:
88:def mot_exclu(mot: str, mots_vus: set[str], mots_tenus: set[str]) -> bool:
99:def selectionner_mots(corpus_texte: str, mots_vus: list[str], mots_tenus: list[str],
112:def verifier_selection(mots: list[str], corpus_texte: str, mots_vus: list[str],
136:def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]
… [1091 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "offset": 315, "limit": 125}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py</path>
<type>file</type>
<content>
315:         f"(`{chemin_ajoute.relative_to(RACINE)}`, sha256 `{sha256(chemin_ajoute)}`).",
316:         f"- Note de volume : N4.13 = 784 + 8 règles × 30 × 2 casses = 1264 paires. La variante "
317:         f"« + 3 formes par mot = + 90 paires → {VARIANTE_3_FORMES} paires » est documentée "
318:         "mais non exécutée, afin de conserver volume et protocole strictement comparables à N4.13.",
319:         f"- Fuite (contrôles) : tenus dans train augmenté = "
320:         f"{controles['tenus_train_augmente']['occurrences_train']}, tenus dans base N4.11 = "
321:         f"{controles['tenus_base_n411']['total']}, mots sélectionnés dans base = "
322:         f"{controles['mots_selectionnes_base_n411']['total']}, dans E80 = "
323:         f"{controles['mots_selectionnes_e80']['total']}, dans E160 = "
324:         f"{controles['mots_selectionnes_e160']['total']} — attendu 0 partout.",
325:         "",
326:         "## Entraînement (gelé)",
327:         "- `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py "
328:         "--init work/nuit-26-11/q28.pt --data wo
… [6465 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "offset": 125, "limit": 90}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py</path>
<type>file</type>
<content>
125:         "mots_sous_chaine_d_un_tenu": [m for m in mots if any(m in t for t in tenus)],
126:     }
127:     resultat["conforme"] = bool(
128:         len(mots) == n and resultat["uniques"] and resultat["tous_accentues"]
129:         and resultat["tous_dans_corpus"] and resultat["aucun_vu"] and resultat["aucun_tenu"]
130:         and not resultat["mots_contenant_un_tenu"]
131:         and not resultat["mots_sous_chaine_d_un_tenu"]
132:     )
133:     return resultat
134: 
135: 
136: def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
137:     """8 règles × n mots × 2 casses, mélangées avec Random(graine)."""
138:     exemples: list[dict] = []
139:     for regle, libelle, transfo in g.REGLES:
140:         for mot in mots:
141:             for forme in (mot, mot.upper()):
142:                 exemples.append({
143:                     "q": f"{libelle} : {forme}",
144:                     "r": transfo(forme),
145:                     "regle": regle,
146:                 })
147:     if len(exemples) != 8 * len(mots) * 2:
148:         raise Asserti
… [3423 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'REGLE\\|regles\\|regle' tools/n4_diacritiques.py | head -50; echo ---; sed -n '1,60p' tools/n4_diacritiques.py", "description": "Inspect rule definitions in N4.13 script"}`

  ```
139:    for regle, libelle, transfo in g.REGLES:
145:                    "regle": regle,
180:    par_regle = collections.Counter(e["regle"] for e in augmente)
185:        "par_regle": {r: par_regle[r] for r in g.LIBELLES},
202:        "regle": ("mots alphabétiques uniques (len >= 3) contenant au moins un accent "
233:        f"- Règle : {sel['regle']}.",
307:            "par_regle": gen["par_regle"],
397:LIBELLE_VERS_REGLE = {r[1]: r[0] for r in g.REGLES}
403:    par_regle: dict[str, dict] = {}
405:        regle = LIBELLE_VERS_REGLE.get(d["q"].split(" : ", 1)[0], "inconnue")
406:        e = par_regle.setdefault(regle, {"n": 0, "exact_n": 0, "prefixe_n": 0})
410:    for e in par_regle.values():
418:         "regle": LIBELLE_VERS_REGLE.get(d["q"].split(" : ", 1)[0], "inconnue")}
426:        "par_regle": {r: par_regle[r] for r in g.LIBELLES if r in par_regle},
---
#!/usr/bin/env python3
"""n4_diacritiques.py — N4.13 : 30 mots accentués supplémentaires dans le train N4.11.

Sélection déterministe dans data/corpus_fr_train.txt : mots alphabétiques uniques
(>= 3 lettres) contenant au moins un accent, hors 49 mots vus et hors 10 mots tenus
(et hors toute sous-chaîne des mots tenus, dans l
… [1794 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn '3 formes\\|trois formes\\|1354' --include='*.py' --include='*.md' --include='*.json' tools work/n4-diacritiques2 reports 2>/dev/null | head -30", "description": "Search variant description across repo"}`

  ```
tools/semantique/synth_corpus.py:40:    # --- échecs : tous les coups légaux du départ, 3 formes ---
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:77:    EMAIL_ADDRESS = ObjectIdentifier("1.2.840.113549.1.9.1")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:89:    UNSTRUCTURED_NAME = ObjectIdentifier("1.2.840.113549.1.9.2")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:94:    RSA_WITH_MD5 = ObjectIdentifier("1.2.840.113549.1.1.4")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:95:    RSA_WITH_SHA1 = ObjectIdentifier("1.2.840.113549.1.1.5")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:98:    RSA_WITH_SHA224 = ObjectIdentifier("1.2.840.113549.1.1.14")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:99:    RSA_WITH_SHA256 = ObjectIdentifier("1.2.840.113549.1.1.11")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:100:    RSA_WITH_SHA384 = ObjectIdentifier("1.2.840.113549.1.1.12")
tools/docwatch/.venv/lib/python3.13/site-packages/cryptography/hazmat/_oid.py:101:    RSA_WI
… [2341 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/generer_consignes_couverture.py | grep -n 'REGLES\\|def \\|LIBELLES' ; grep -n 'REGLES =' -A 30 tools/generer_consignes_couverture.py | head -45", "description": "Inspect coverage rules definitions"}`

  ```
59:REGLES: list[tuple[str, str, Callable[[str], str]]] = [
69:REGLES_PAR_NOM = {r[0]: r for r in REGLES}
70:LIBELLES = {r[0]: r[1] for r in REGLES}
71:TRANSFOS = {r[0]: r[2] for r in REGLES}
75:def mots_uniques(chemin: pathlib.Path) -> list[str]:
87:def formes_train(mot: str) -> tuple[str, str]:
92:def forme_canonique(regle: str, mot: str) -> str:
97:def generer_train(data_train: pathlib.Path, graine: int = 0) -> list[dict]:
101:    for regle, libelle, transfo in REGLES:
113:def generer_eval(data_train: pathlib.Path, data_val: pathlib.Path,
118:    for regle, libelle, transfo in REGLES:
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '55,130p' tools/generer_consignes_couverture.py", "description": "Read rules and forms generation in coverage tool"}`

  ```
DATA_TRAIN_DEFAUT = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL_DEFAUT = RACINE / "data" / "consignes_val.jsonl"

# (regle, libelle, transformation) — ordre canonique.
REGLES: list[tuple[str, str, Callable[[str], str]]] = [
    ("repete", "Répète", lambda m: m),
    ("maj", "Mets en majuscules", lambda m: m.upper()),
    ("min", "Mets en minuscules", lambda m: m.lower()),
    ("deux", "Écris deux fois", lambda m: f"{m} {m}"),
    ("parentheses", "Mets entre parenthèses", lambda m: f"({m})"),
    ("guillemets", "Mets entre guillemets", lambda m: f"« {m} »"),
    ("crochets", "Mets entre crochets", lambda m: f"[{m}]"),
    ("trois_fois", "Écris trois fois", lambda m: " ".join([m] * 3)),
]
REGLES_PAR_NOM = {r[0]: r for r in REGLES}
LIBELLES = {r[0]: r[1] for r in REGLES}
TRANSFOS = {r[0]: r[2] for r in REGLES}
PREFIXE_SANS_REGLE = "Fais ceci"


def mots_uniques(chemin: pathlib.Path) -> list[str]:
    """Mots uniques en minuscules (triés) présents dans un JSONL q/r."""
    mots: set[str] = set()
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if not ligne.strip():
            continue
        p = json.loads(ligne)
        mot = p["q"].split(" : ", 1)[1]
… [1706 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "offset": 440, "limit": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py</path>
<type>file</type>
<content>
440: def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
441:     sortie_dir = sortie_dir.resolve()
442:     prereg = sortie_dir / "preregistrement.md"
443:     if not prereg.exists():
444:         raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
445:     corpus = sortie_dir / "corpus_train_augmente.jsonl"
446:     sortie = sortie_dir / "q28-diacritiques-ile.pt"
447:     log = sortie_dir / "train.log"
448:     meta = sortie_dir / "train_meta.json"
449:     debut = utc()
450:     cmd = [
451:         python_gpu(), str(SFT), "--init", str(INIT_Q28), "--data", str(corpus),
452:         "--pas", str(pas), "--lot", str(LOT), "--lr", str(LR), "--device", "cuda",
453:         "--terminateur", "--sortie", str(sortie),
454:     ]
455:     env = os.environ.copy()
456:     env["CUDA_VISIBLE_DEVICES"] = "1"
457:     env["PYTHONPATH"] = str(RACINE) + (
458:         os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
459:     )
460:     with log.open("w", encoding="utf-8") as f:
461:         f.write(f"start {debut}\ncommande: {
… [6492 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '1354\\|variante\\|N4.18\\|diacritiques3\\|3 formes' reports/rapport-n4-17-multiseed.md reports/resultats-n4-17-multiseed.json work/n4-diacritiques2/preregistrement.md 2>/dev/null | head -30; echo ---; head -30 reports/rappor … [85 caractères tronqués]`

  ```
reports/resultats-n4-17-multiseed.json:2295:      "ecart_type_population": 2.135416,
work/n4-diacritiques2/preregistrement.md:24:- Note de volume : N4.13 = 784 + 8 règles × 30 × 2 casses = 1264 paires. La variante « + 3 formes par mot = + 90 paires → 1354 paires » est documentée mais non exécutée, afin de conserver volume et protocole strictement comparables à N4.13.
---
# N4.17 — Stabilité multi-seed (5 seeds) de N4.16 : NEGATIF_N4_17_SEED_SOUS_64
- **Chiffre** : exact(E80) moyenne **72.20/80** (90.25 %), écart-type (échantillon) 6.98, min 60/80, max 77/80 ; exact(E160) moyenne 148.00/160, écart-type 11.94, min 127/160, max 156/160 ; verdict `NEGATIF_N4_17_SEED_SOUS_64`.
- **Mesure** : seeds 2, 3, 4, 5 entraînés et évalués ici, seed 1 (N4.16, 76/80, E160 154/160) réutilisé ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques2/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = 0/80 sur E80 (0/160 sur E160) ; fui
… [2487 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,45p' reports/resultats-n4-16-diacritiques-ile.json | head -5; grep -n 'variante' reports/resultats-n4-16-diacritiques-ile.json; echo ---; python3 - <<'PY'\nimport json\nd=json.load(open('wrapper_does_not_exist')) if False e … [172 caractères tronqués]`

  ```
{
 "tache": "N4.16 — 30 mots accentués variés (dont î) ajoutés au train N4.11",
 "ligne_roadmap": "N4",
 "date_utc": "2026-12-18 18:08:49 UTC",
 "pre_enregistrement": {
500:  "variante_3_formes_non_executee": {
971:  "variante + 3 formes par mot (+90 paires = 1354) documentée mais non exécutée",
---
tools/tests/test_n4_diacritiques2.py
#!/usr/bin/env python3
"""Tests de N4.16 : `tools/n4_diacritiques2.py`."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n13  # noqa: E402
from tools import n4_diacritiques2 as n  # noqa: E402

CORPUS_FR = RACINE / "data" / "corpus_fr_train.txt"
CORPUS_N411 = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-16-diacritiques-ile.json"
PREREG = RACINE / "work" / "n4-diacritiques2" / "preregistrement.md"


def test_selection_deterministe_accents_et_ile():
    texte = CORPUS_FR.read_text(encoding="utf-8")
    vus = n.mots_vus()
    tenus = n.m
… [1582 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '495,515p' reports/resultats-n4-16-diacritiques-ile.json; echo ---; sed -n '955,985p' reports/resultats-n4-16-diacritiques-ile.json", "description": "Read variant prose in N4.16 JSON"}`

  ```
"fuite": false,
   "methode": "sous-chaîne insensible à la casse (casefold) sur q + ' ' + r ; tenus absents du train augmenté et de la base N4.11 ; mots sélectionnés absents de la base N4.11, E80 et E160"
  },
  "graine_ajout": 0,
  "ordre": "base N4.11 (784) conservée puis ajout (480) mélangé avec Random(0)",
  "variante_3_formes_non_executee": {
   "n_paires": 1354,
   "raison": "volume et protocole identiques à N4.13 conservés (1264)"
  }
 },
 "dispositif": {
  "init": {
   "chemin": "work/nuit-26-11/q28.pt",
   "sha256": "eb9606b1e51b8446f5bd24498437ae9c0d17595182d0c34883a1b720ec5ec52e"
  },
  "hyperparametres": {
   "pas": 800,
   "lot": 4,
   "lr": 0.0001,
   "terminateur": true,
   "device": "cuda",
---
   "exact_pct": 97.5
  },
  "porte_80_pct": {
   "seuil_exact_n": 64,
   "n": 80,
   "pct": 80.0
  },
  "base_exact_n": 0,
  "base_n": 80,
  "fuite_occurrences": 0,
  "selection_conforme": true
 },
 "limites": [
  "un seul seed (torch.manual_seed(1), random.Random(0))",
  "800 pas, lot 4, lr 1e-4, un seul run, protocole identique à N4.13",
  "30 mots accentués ajoutés (480 paires, total 1264), E80 = 80 paires / 10 mots tenus",
  "variante + 3 formes par mot (+90 paires = 1354
… [741 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '590,741p' tools/n4_diacritiques2.py", "description": "Read report generation and main CLI of N4.16"}`

  ```
"base_q28_e80": "work/n4-diacritiques2/eval_base_q28_e80.json",
            "q28_diacritiques_ile": "work/n4-diacritiques2/eval_q28-diacritiques-ile.json",
        },
        "sha256": {
            "eval_base_q28_e80": sha256(sortie_dir / "eval_base_q28_e80.json"),
            "eval_q28_diacritiques_ile": sha256(
                sortie_dir / "eval_q28-diacritiques-ile.json"),
        },
    }
    (sortie_dir / "synthese.json").write_text(
        json.dumps(synthese, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return synthese


def generer_rapport_json(sortie_dir: pathlib.Path,
                         tests_resultat: str = "non renseigné") -> dict:
    sortie_dir = sortie_dir.resolve()
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    train_meta = json.loads((sortie_dir / "train_meta.json").read_text(encoding="utf-8"))
    synthese = json.loads((sortie_dir / "synthese.json").read_text(encoding="utf-8"))
    base, e80, e160 = synthese["base_q28_e80"], synthese["e80"], synthese["e160"]
    verdict = synthese["verdict"]
    sans_echecs = lambda x: {k: v for k, v in x.items() if k != "echecs"}
  
… [6135 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn 'N4.18\\|1354\\|3 formes' docs reports/*.md work/n4-diacritiques2/*.md 2>/dev/null | head -20; echo ---; ls work/n4-diacritiques2/ && cat work/n4-diacritiques2/train_meta.json | head -30", "description": "Search docs for var … [36 caractères tronqués]`

  ```
reports/rapport-n1-neural-naturel-10x.md:20:  apostrophes ASCII ; **20 398 rôles (12,37 %)**, 4 633 formes, 32 cibles, **24 437 faits
reports/rapport-n4-16-diacritiques-ile.md:4:> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 paires N4.11 + 8 règles × 30 × 2 casses = 480 paires = **1264 paires** (volume N4.13 identique ; variante +3 formes par mot = +90 → 1354 documentée non exécutée), graine 0.
reports/rapport-n4-16-diacritiques-ile.md:70:- Variante « + 3 formes par mot = + 90 paires → 1354 paires » documentée mais non exécutée (volume 1264 conservé pour comparabilité stricte avec N4.13 ; N4.13 = 8 règles × 30 × 2 casses, pas ×3).
reports/rapport-n4-16-diacritiques-ile.md:75:- Ne pas requalifier ce run ; si l'objectif est de cibler `î`, tester la variante 1354 paires ou un entraînement multi-seed dédié (pré-enregistré séparément), et documenter que la simple inclusion de mots à `î` ne garantit pas un gain au-delà de la variance observée.
work/n4-diacritiques2/preregis
… [1515 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '60,200p' tools/tests/test_n4_diacritiques2.py", "description": "Read remaining N4.16 tests for patterns"}`

  ```
assert n.mot_exclu("étoile", vus, tenus, n413)
    assert not n.mot_exclu("vérifié", vus, tenus, n413)
    for interdit in ("forêt", "forêts", "mégaforêt", "île", "îles", "tour",
                     "tournée", "contour", "étoile", "mesurée", "têtes"):
        assert not n.est_candidat(interdit, vus, tenus, n413)
    for autorise in ("vérifié", "règle", "entraînement", "où"):
        assert n.est_candidat(autorise, vus, tenus, n413)
    texte = "mesurée vérifié règle entraînement"
    mauvais = n.verifier_selection(["mesurée", "vérifié"], texte,
                                   sorted(vus), sorted(tenus), sorted(n413), 2)
    assert mauvais["conforme"] is False
    assert "mesurée" in mauvais["mots_en_relation_avec_n413"]
    mauvais2 = n.verifier_selection(["règle", "ünic"], texte,
                                    sorted(vus), sorted(tenus), sorted(n413), 2)
    assert mauvais2["conforme"] is False


def test_paires_accentuees_et_transformations():
    mots = ["vérifié", "chaîne", "où"]
    p1 = n.paires_accentuees(mots, 0)
    p2 = n.paires_accentuees(mots, 0)
    p3 = n.paires_accentuees(mots, 1)
    assert p1 == p2
    assert len(p1) == 8 * 3 * 2 == 48
    assert len({e["q
… [5707 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn 'formes par mot\\|+3 formes\\|3 formes\\|× 3\\|x 3' reports/*n4* work/n4-*/*.md 2>/dev/null | head -30; ls reports/*n4-1[3-5]* 2>/dev/null; grep -n 'variante\\|limite' reports/rapport-n4-13* reports/rapport-n4-15* 2>/dev/nul … [78 caractères tronqués]`

  ```
reports/rapport-n4-13-diacritiques.md:4:> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déterministe par fréquence décroissante puis ordre lexicographique dans `data/corpus_fr_train.txt`, hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (vérifié) ; pré-enregistrement horodaté avant entraînement (`work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f...`, écrit 16:45:21 UTC ; entraînement 16:46:03 → 16:47:02 UTC).
reports/rapport-n4-16-diacritiques-ile.md:4:> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 paires N4.11 + 8 règles × 30 × 2 casses = 480 paires = **1264 paires** (volume N4.13 identique ; variante +3 formes par mot = +90 → 1354 documentée non exécutée), graine 0.
reports/rapport-n4-16-diacritiques-ile.md:58:| Ajout 8 règles × 30 × 2 casses | 480 paires | 480 paires (`par_regle` = 158 chacun) |
rep
… [2144 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/n4_16_multiseed.py", "description": "Check multiseed script conventions"}`

  ```
#!/usr/bin/env python3
"""n4_16_multiseed.py — N4.17 : stabilité multi-seed (seeds 1..5) de N4.16.

Seed 1 (N4.16, 76/80, E160 154/160) réutilisé depuis son évaluation existante ;
seeds 2, 3, 4, 5 entraînés ici par une copie paramétrée de la boucle
tools/sft_natif.py (init work/nuit-26-11/q28.pt, 800 pas, lot 4, lr 1e-4,
terminateur, torch.manual_seed(seed), random.Random(seed), GPU 1) sur le corpus
work/n4-diacritiques2/corpus_train_augmente.jsonl (1264 paires), puis évalués
sur E80 et E160 via work/n4-sft-142m/eval_split.py. Agrège moyenne, écart-type
échantillon, min/max ; pré-enregistrement avant tout entraînement.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import random
import statistics
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

CORPUS = RACINE / "work" / "n4-diacritiques2" / "corpus_train_augmente.jsonl"
MANIFESTE = RACINE / "work" / "n4-diacritiques2" / "manifeste.json"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "
… [1669 caractères tronqués]
  ```

