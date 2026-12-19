# Session DSH — relecture

- identifiant : `29e7ccdd-8f25-4ccd-8dde-663579064504`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 18:57:48
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. GPU 1 (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`) ; le GPU1 tourne aussi un job N1 de fond : si OOM, réessaie sur `CUDA_VISIBLE_DEVICES=0` (N2 en fond) ou sérialise.

OBJECTIF (suite N4.16) : N4.16 a donné **76/80 exact** (E160 154/160) sur E80 avec une seule graine (seed 1/0) sur le corpus `work/n4-diacritiques2/corpus_train_augmente.jsonl` (1264 paires, 30 mots accentués incluant `î`). Mesurer la **stabilité multi-seed de N4.16** : réentraîner 4 graines supplémentaires (seeds 2, 3, 4, 5) avec le même protocole (init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur, torch.manual_seed(seed) et random.Random(seed)), évaluer E80 `work/n4-couverture/eval_tenus_canonique.jsonl` et E160 `work/n4-couverture/eval_tenus_deux_casses.jsonl` via `work/n4-sft-142m/eval_split.py` ; agrège avec seed 1 (N4.16, 76/80, E160 154/160) : moyenne, écart-type échantillon, min/max E80/E160 ; contrôle base q28 0/80 (déjà mesuré, peux réutiliser), fuite 0 sur le corpus, déterminisme d'une graine rejouée si simple. Pré-enregistre avant les runs (fichier `work/n4-16-multiseed/preregistrement.md`) : descriptif, aucun seuil caché ; négatif nommé si un seed < 64/80 (porte N4 ≥80 %). Inspecte `tools/n4_diacritiques2.py` et `tools/n4_multiseed.py` (`grep -n 'def \\|add_argument'`, extraits ciblés) pour copier la boucle proprement dans un nouveau script ; ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_16_multiseed.py`, `tools/tests/test_n4_16_multiseed.py`, `reports/rapport-n4-17-multiseed.md`, `reports/resultats-n4-17-multiseed.json`, `work/n4-16-multiseed/`. Durée attendue : 4 runs courts (~10–15 min).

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

⏵ Inspection des outils N4 et préparation du pré-enregistrement multi-seed

- **bash** `{"command": "grep -n 'def \\|add_argument' tools/n4_diacritiques2.py tools/n4_multiseed.py; ls work/n4-16-multiseed 2>/dev/null; ls work/nuit-26-11/q28.pt work/n4-diacritiques2/corpus_train_augmente.jsonl work/n4-couverture/eval_tenus_canonique.jsonl work/n4-couverture/eval_tenus_deux_casses.jsonl w … [167 caractères tronqués]`

  ```
tools/n4_diacritiques2.py:65:def sha256(chemin: pathlib.Path) -> str:
tools/n4_diacritiques2.py:69:def utc() -> str:
tools/n4_diacritiques2.py:73:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
tools/n4_diacritiques2.py:77:def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
tools/n4_diacritiques2.py:81:def compter_mots_corpus(texte: str):
tools/n4_diacritiques2.py:85:def est_accentue(mot: str) -> bool:
tools/n4_diacritiques2.py:89:def mots_tenus() -> list[str]:
tools/n4_diacritiques2.py:93:def mots_vus() -> list[str]:
tools/n4_diacritiques2.py:97:def mot_exclu(mot: str, vus: set[str], tenus: set[str],
tools/n4_diacritiques2.py:109:def est_candidat(mot: str, vus: set[str], tenus: set[str],
tools/n4_diacritiques2.py:121:def selectionner_mots(corpus_texte: str, mots_vus_liste: list[str],
tools/n4_diacritiques2.py:153:def verifier_selection(mots: list[str], corpus_texte: str,
tools/n4_diacritiques2.py:195:def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
tools/n4_diacritiques2.py:199:def _occurrences_mots(exemples: list[dict], mots: list[str]) -> dict:
tools/n4_diacritiques2.py:208:def controles_fuite(mots: list[str], tenus: list[str], ba
… [4631 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/n4_diacritiques2.py tools/n4_multiseed.py work/n4-sft-142m/eval_split.py; ls reports/ | grep -i 'n4-16\\|n4-15' | head", "description": "Check file sizes and existing reports"}`

  ```
741 tools/n4_diacritiques2.py
  813 tools/n4_multiseed.py
   48 work/n4-sft-142m/eval_split.py
 1602 total
rapport-n4-15-multiseed.md
rapport-n4-16-diacritiques-ile.md
resultats-n4-15-multiseed.json
resultats-n4-16-diacritiques-ile.json
  ```

### 🤖 Assistant

⏵ Lecture ciblée des boucles d'entraînement N4.16 et N4 multi-seed

- **bash** `{"command": "sed -n '430,510p' tools/n4_diacritiques2.py; echo ====; sed -n '1,64p' tools/n4_diacritiques2.py", "description": "Read training loop and constants in n4_diacritiques2"}`

  ```
json.dumps(manifeste, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return manifeste


def python_gpu() -> str:
    return n.python_gpu()


def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
    sortie_dir = sortie_dir.resolve()
    prereg = sortie_dir / "preregistrement.md"
    if not prereg.exists():
        raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
    corpus = sortie_dir / "corpus_train_augmente.jsonl"
    sortie = sortie_dir / "q28-diacritiques-ile.pt"
    log = sortie_dir / "train.log"
    meta = sortie_dir / "train_meta.json"
    debut = utc()
    cmd = [
        python_gpu(), str(SFT), "--init", str(INIT_Q28), "--data", str(corpus),
        "--pas", str(pas), "--lot", str(LOT), "--lr", str(LR), "--device", "cuda",
        "--terminateur", "--sortie", str(sortie),
    ]
    env = os.environ.copy()
    env["CUDA_VISIBLE_DEVICES"] = "1"
    env["PYTHONPATH"] = str(RACINE) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    with log.open("w", encoding="utf-8") as f:
        f.write(f"start {debut}\ncommande: {' '.join(cmd)}\n")
        f.flush()
   
… [3938 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,110p' tools/n4_multiseed.py; echo ====; sed -n '178,335p' tools/n4_multiseed.py", "description": "Read multiseed helpers and training loop"}`

  ```
#!/usr/bin/env python3
"""n4_multiseed.py — N4.15 : stabilité multi-seed (seeds 1..5) de N4.13/N4.14.

Généralise tools/n4_seed2.py avec un seed paramétrable (sans modifier
tools/sft_natif.py ni tools/n4_seed2.py). Réutilise les évaluations déjà
mesurées des seeds 1 (N4.13) et 2 (N4.14), entraîne et évalue les seeds 3, 4, 5
avec la même boucle (800 pas, lot 4, lr 1e-4, terminateur, GPU 1), puis agrège
moyenne / écart-type / min / max de l'exact E80 et E160 et par règle.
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

CORPUS = RACINE / "work" / "n4-diacritiques" / "corpus_train_augmente.jsonl"
MANIFESTE = RACINE / "work" / "n4-diacritiques" / "manifeste.json"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
EVAL_E160 = RACINE / "work" / "n4-couverture" / "eval_tenus_deux_casses.jsonl"
EVAL_SPLIT = RACINE / "work" / "n4-sft-142m" / 
… [9757 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des graines dans sft_natif et des résultats N4.16

- **bash** `{"command": "grep -n 'seed\\|random\\|def \\|add_argument' tools/sft_natif.py | head -40; echo ====; cat work/n4-diacritiques2/train_meta.json 2>/dev/null; ls work/n4-diacritiques2/; echo ====; sed -n '1,60p' reports/rapport-n4-16-diacritiques-ile.md", "description": "Check seeding in sft_natif and  … [15 caractères tronqués]`

  ```
14:import argparse, json, pathlib, random, torch
19:def paires(chemin):
23:def exemple(p, maxlen=128, terminateur=False):
32:def main():
34:    ap.add_argument("--init", default="/tmp/drave-n0-prof20k-5.pt")
35:    ap.add_argument("--data", default="data/instructions_fr.jsonl")
36:    ap.add_argument("--pas", type=int, default=500)
37:    ap.add_argument("--lot", type=int, default=4)
38:    ap.add_argument("--lr", type=float, default=1e-4)
39:    ap.add_argument("--device", default="cuda")
40:    ap.add_argument("--sortie", default="/tmp/drave-n0-sft.pt")
41:    ap.add_argument("--terminateur", action="store_true",
44:    torch.manual_seed(1)
49:    data = paires(a.data); rng = random.Random(0)
====
{
 "debut_utc": "2026-12-18 18:06:52 UTC",
 "fin_utc": "2026-12-18 18:07:50 UTC",
 "prereg_sha256": "2f411cdc8ccbab1c6a9833d50a400ac2614d268e68831b18a0167788070cbbbf",
 "commande": [
  "/home/stephane/gpu-env/bin/python",
  "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py",
  "--init",
  "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt",
  "--data",
  "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/corpus_train_augmente.js
… [7234 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n4-sft-142m/eval_split.py; echo ====; grep -n 'eval' work/n4-diacritiques2/*.json 2>/dev/null | head; ls -la work/n4-diacritiques2/ reports/resultats-n4-16-diacritiques-ile.json; sed -n '1,50p' reports/resultats-n4-16-diacritiques-ile.json", "description": "Read eval_split and  … [19 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""eval_split.py — évalue un modèle sur des jeux JSONL nommés (préfixe + exact).
usage: eval_split.py --modele M.pt --device cuda --jeu nom=chemin.jsonl [...] --sortie out.json
"""
from __future__ import annotations
import argparse, json, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import torch
from tools.generer_natif import charger

@torch.no_grad()
def generer(m, prompt, n=32):
    ids = list(prompt.encode("utf-8")) or [32]; debut = len(ids)
    dev = next(m.parameters()).device
    for _ in range(n):
        x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
        s = int(m(x)["logits"][0, -1].argmax()); ids.append(s)
        if s == 10: break
    return bytes(ids[debut:]).decode("utf-8", "replace")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modele", required=True)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--jeu", action="append", required=True)
    ap.add_argument("--sortie", required=True)
    a = ap.parse_args()
    m, cfg = charger(a.modele, a.device)
    res = {"modele": a.modele, "parametres": m.nb_parametres(), "jeux": 
… [4952 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '110,178p' tools/n4_multiseed.py; echo ====; sed -n '335,455p' tools/n4_multiseed.py", "description": "Read prereg, stats, aggregation and verdict logic"}`

  ```
return str(candidat) if candidat.exists() else sys.executable


def preregistrer(sortie_dir: pathlib.Path, seeds: list[int] | None = None) -> dict:
    """Écrit le pré-enregistrement N4.15 une seule fois (avant les seeds 3-5)."""
    if seeds is None:
        seeds = list(SEEDS_TOUS)
    chemin = sortie_dir / "preregistrement.md"
    sortie_dir.mkdir(parents=True, exist_ok=True)
    if not chemin.exists():
        texte = (
            "# N4.15 — Pré-enregistrement : stabilité multi-seed (5 seeds) de N4.13/N4.14\n\n"
            f"**Horodatage d'écriture (UTC)** : {utc()} — rédigé avant l'entraînement des seeds 3, 4, 5.\n\n"
            "## Question et dispositif gelé\n"
            f"- Seeds 1..5 : seeds 1 (N4.13) et 2 (N4.14) réutilisés depuis leurs évaluations existantes ; "
            "seeds 3, 4, 5 entraînés ici par `tools/n4_multiseed.py`, boucle copiée de "
            f"`{SFT_REF.relative_to(RACINE)}` (sha256 `{sha256(SFT_REF)}`) et "
            f"`{SEED2_REF.relative_to(RACINE)}` (sha256 `{sha256(SEED2_REF)}`).\n"
            f"- Corpus : `{CORPUS.relative_to(RACINE)}` ({N_ATTENDU} paires), "
            f"sha256 `{sha256(CORPUS)}`.\n"
            f"- Initialisation : `{
… [9242 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '650,813p' tools/n4_multiseed.py; echo ====; ls tools/tests/ | grep -i 'n4'; wc -l tools/tests/test_n4_multiseed.py 2>/dev/null; sed -n '1,60p' tools/tests/test_n4_multiseed.py 2>/dev/null", "description": "Read report generation and existing multiseed tests"}`

  ```
}


def texte_rapport(s: dict) -> str:
    v = s["verdict"]
    c = s["controles"]
    a = s["agregat"]
    e80n, e160n = a["e80"]["exact_n"], a["e160"]["exact_n"]
    e80p, e160p = a["e80"]["exact_pct"], a["e160"]["exact_pct"]
    t = _tableaux(s)
    det = c["determinisme"]
    etats = det.get("modeles", {}).get("etats_identiques")
    eval_id = det.get("eval_identique")
    base = c["base_q28_e80"]
    base160 = c["base_q28_e160"]
    fuite = c["fuite"]
    fait = (
        f"Verdict `{v['code']}` — {v['libelle']}. Moyenne E80 = {e80n['moyenne']:.2f}/80, "
        f"écart-type = {e80n['ecart_type_echantillon']:.2f}, min {e80n['min']}/80, "
        f"max {e80n['max']}/80 ; E160 moyenne = {e160n['moyenne']:.2f}/160, "
        f"écart-type = {e160n['ecart_type_echantillon']:.2f}, min {e160n['min']}/160, "
        f"max {e160n['max']}/160."
    )
    return f"""# N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14

**Fiche verdict**
- **Chiffre** : exact(E80) moyenne = **{e80n['moyenne']:.2f}/80** ({e80p['moyenne']:.2f} %), écart-type (échantillon) {e80n['ecart_type_echantillon']:.2f}, min {e80n['min']}/80, max {e80n['max']}/80 ; exact(E160) moyenne = {e160n['moyenne']:.2f}/160 ({
… [9822 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture complète de sft_natif.py pour copier exactement la boucle

- **bash** `{"command": "sed -n '1,120p' tools/sft_natif.py; echo ====; ls work/n4-seed2/eval_base.json 2>&1; python3 -c \"\nimport json\nfor f in ['work/n4-seed2/eval_base.json','work/n4-diacritiques2/eval_base_q28_e80.json']:\n    try:\n        d=json.load(open(f)); print(f, {k:(v['exact'],v['n']) for k,v in  … [126 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""sft_natif.py — SFT minimal de `drave-n0` sur des paires instruction/réponse.

Les réponses sont apprises par cœur ; l'évaluation mesure l'exactitude sur les
paires vues et sur quatre paires tenues à l'écart. Ce n'est pas un alignement
général : c'est un test de format.

N4.9 : `--terminateur` ajoute un `\n` à la fin de la cible (apprendre l'arrêt ;
l'évaluation coupe déjà sur l'octet 10). Sans lui, le modèle écrit la bonne
réponse puis continue à répéter (exact 0/40).
"""
from __future__ import annotations

import argparse, json, pathlib, random, torch
import torch.nn.functional as F
from tools.native_model import NativeConfig, NativeModel


def paires(chemin):
    return [json.loads(l) for l in pathlib.Path(chemin).read_text().splitlines() if l.strip()]


def exemple(p, maxlen=128, terminateur=False):
    q = ("Q: " + p["q"] + "\nR:").encode()
    r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
    ids = (q + r)[:maxlen]
    # On ne calcule la perte que sur la réponse.
    n_q = min(len(q), len(ids))
    return list(ids), n_q


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", default="/tmp/drave-n0-prof20k-5.pt")
  
… [2241 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '60,179p' tools/tests/test_n4_multiseed.py; echo ====; sed -n '1,90p' tools/tests/test_n4_diacritiques2.py", "description": "Read remaining multiseed tests and N4.16 tests"}`

  ```
def _seeds_data(valeurs):
    return {
        str(i + 1): {
            "e80": {"n": 80, "exact_n": v, "exact_pct": round(100.0 * v / 80, 2),
                    "par_regle": {"regle_a": {"n": 80, "exact_n": v}}, "echecs": []},
            "e160": {"n": 160, "exact_n": 2 * v, "exact_pct": round(100.0 * 2 * v / 160, 2),
                     "par_regle": {"regle_a": {"n": 160, "exact_n": 2 * v}}, "echecs": []},
        }
        for i, v in enumerate(valeurs)
    }


def test_verdict_positif_negatif_et_invalides():
    base = {"n": 80, "exact_n": 0}
    bon = _seeds_data([78, 73, 70, 68, 75])
    v = m.decider_verdict(bon, base, 0, True, True)
    assert v["positif"] is True and v["code"] == m.NOM_POSITIF
    assert v["negatif_nomme"] is None
    assert v["seeds_sous_seuil"] == []
    assert v["moyenne_e80"] == pytest.approx(72.8)
    mauvais = _seeds_data([78, 73, 63, 68, 75])
    v = m.decider_verdict(mauvais, base, 0, True, True)
    assert v["positif"] is False and v["code"] == m.NOM_NEGATIF
    assert v["negatif_nomme"] == m.NOM_NEGATIF
    assert v["seeds_sous_seuil"] == [3]
    assert m.decider_verdict(bon, base, 1, True, True)["code"] == "INVALIDE_FUITE"
    assert m.decider
… [8365 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fonctions déterminisme et synthèse de n4_multiseed

- **bash** `{"command": "sed -n '452,650p' tools/n4_multiseed.py", "description": "Read determinism, synthesis and report helpers"}`

  ```
def controle_bool(x) -> bool:
    return bool(x)


def comparer_modeles(chemin_a: pathlib.Path, chemin_b: pathlib.Path) -> dict:
    import torch
    a = torch.load(chemin_a, map_location="cpu", weights_only=False)
    b = torch.load(chemin_b, map_location="cpu", weights_only=False)
    sa, sb = a["state"], b["state"]
    memes_cles = list(sa.keys()) == list(sb.keys())
    differentes = []
    if memes_cles:
        for k in sa:
            if not torch.equal(sa[k], sb[k]):
                differentes.append(k)
    return {
        "sha256_identiques": sha256(chemin_a) == sha256(chemin_b),
        "memes_cles": memes_cles,
        "cles_differentes": differentes[:20],
        "n_cles_differentes": len(differentes),
        "etats_identiques": memes_cles and not differentes,
    }


def verifier_determinisme(sortie_dir: pathlib.Path, seed: int = SEED_DETERMINISME,
                          pas: int = N_PAS) -> dict:
    """Rejeu complet du seed choisi : compare poids et sorties d'évaluation."""
    modele = sortie_dir / f"seed{seed}" / f"q28-seed{seed}.pt"
    eval_principal = sortie_dir / f"seed{seed}" / f"eval_seed{seed}.json"
    if not modele.exists() or not eval_principal.exist
… [8220 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfrom tools import generer_consignes_couverture as g\nev=json.load(open('work/n4-diacritiques2/eval_q28-diacritiques-ile.json'))\nprint('seed1 jeux:', {k:(v['exact'],v['n']) for k,v in ev['jeux'].items()})\nm=json.load(open('work/n4-diacritiques2/manifeste. … [528 caractères tronqués]`

  ```
seed1 jeux: {'tenus_canonique': ('76/80', 80), 'tenus_deux_casses': ('154/160', 160)}
tenus: ['désert', 'forêt', 'neige', 'nuage', 'orage', 'plage', 'pont', 'tour', 'vent', 'île']
n_paires: 1264
fuite: False 0
work/n4-diacritiques2/eval_base_q28_e80.json /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt
work/n4-seed2/eval_base.json /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt
  ```

### 🤖 Assistant

⏵ Création du script n4_16_multiseed.py par blocs (constants et utilitaires)

- **bash** `{"command": "mkdir -p work/n4-16-multiseed\ncat > tools/n4_16_multiseed.py <<'PYEOF'\n#!/usr/bin/env python3\n\"\"\"n4_16_multiseed.py — N4.17 : stabilité multi-seed (seeds 1..5) de N4.16.\n\nSeed 1 (N4.16, 76/80, E160 154/160) réutilisé depuis son évaluation existante ;\nseeds 2, 3, 4, 5 entraînés  … [2415 caractères tronqués]`

  ```
61 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout des utilitaires JSON stricts et du pré-enregistrement

- **bash** `{"command": "python3 - <<'PY'\np='tools/n4_16_multiseed.py'\ns=open(p).read().replace('q28.28.pt','q28.pt')\nopen(p,'w').write(s)\nPY\ncat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef sha256(chemin: pathlib.Path) -> str:\n    return hashlib.sha256(chemin.read_bytes()).hexdigest()\n\n\ndef utc() -> … [5677 caractères tronqués]`

  ```
170 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout de la boucle d'entraînement multi-seed et de l'évaluation

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef statistiques(valeurs: list[float]) -> dict:\n    \"\"\"Moyenne, écart-types (échantillon n-1 et population n), min et max.\"\"\"\n    return {\n        \"n\": len(valeurs),\n        \"valeurs\": list(valeurs),\n        \"moyenne\": roun … [3897 caractères tronqués]`

  ```
251 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout de l'évaluation, du contrôle de fuite et du résumé par règle

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\nJEUX = [(\"tenus_canonique\", EVAL_E80), (\"tenus_deux_casses\", EVAL_E160)]\n\n\ndef lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],\n                sortie: pathlib.Path, log: pathlib.Path) -> dict:\n    specs = [f … [3510 caractères tronqués]`

  ```
331 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout de la collecte, agrégation et décision de verdict

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef chemin_eval_seed(sortie_dir: pathlib.Path, seed: int) -> pathlib.Path:\n    if seed in EVAL_EXISTANTES:\n        return EVAL_EXISTANTES[seed][\"chemin\"]\n    return sortie_dir / f\"seed{seed}\" / f\"eval_seed{seed}.json\"\n\n\ndef coll … [3047 caractères tronqués]`

  ```
397 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout du verdict pré-enregistré et du contrôle de déterminisme

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef decider_verdict(seeds_data: dict, base_e80: dict, fuite_occ: int,\n                    determinisme_ok: bool = True, json_strict_ok: bool = True) -> dict:\n    clefs = list(seeds_data.keys())\n    vals_e80 = [seeds_data[c][\"e80\"][\"ex … [3086 caractères tronqués]`

  ```
452 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout du rejeu déterministe et de la synthèse

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef comparer_modeles(chemin_a: pathlib.Path, chemin_b: pathlib.Path) -> dict:\n    import torch\n    a = torch.load(chemin_a, map_location=\"cpu\", weights_only=False)\n    b = torch.load(chemin_b, map_location=\"cpu\", weights_only=False)\ … [2731 caractères tronqués]`

  ```
508 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout de la construction de synthèse JSON

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef construire_synthese(sortie_dir: pathlib.Path, seeds: list[int],\n                        determinisme: dict, prereg_sha: str | None = None) -> dict:\n    ev_base_e80 = lire_json_strict(EVAL_BASE_E80)\n    ev_base_e160 = lire_json_strict … [4896 caractères tronqués]`

  ```
597 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout des tableaux et du texte de rapport

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef _tableaux(s: dict) -> dict:\n    seeds = list(s[\"seeds\"].keys())\n    lignes_seeds = []\n    for cle in seeds:\n        d = s[\"seeds\"][cle]\n        e80, e160 = d[\"e80\"], d[\"e160\"]\n        lignes_seeds.append(\n            f\"| … [2132 caractères tronqués]`

  ```
648 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout du générateur de rapport et de l'interface CLI

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef texte_rapport(s: dict) -> str:\n    v, c, a = s[\"verdict\"], s[\"controles\"], s[\"agregat\"]\n    e80n, e160n = a[\"e80\"][\"exact_n\"], a[\"e160\"][\"exact_n\"]\n    e80p, e160p = a[\"e80\"][\"exact_pct\"], a[\"e160\"][\"exact_pct\"] … [6222 caractères tronqués]`

  ```
741 tools/n4_16_multiseed.py
  ```

### 🤖 Assistant

⏵ Ajout de l'écriture des rapports et du point d'entrée CLI

- **bash** `{"command": "cat >> tools/n4_16_multiseed.py <<'PYEOF'\n\n\ndef ecrire_rapports(sortie_dir: pathlib.Path, synthese: dict) -> dict:\n    ecrire_json_strict(synthese, RAPPORT_JSON)\n    texte = texte_rapport(synthese)\n    RAPPORT_MD.parent.mkdir(parents=True, exist_ok=True)\n    RAPPORT_MD.write_text … [3597 caractères tronqués]`

  ```
816 tools/n4_16_multiseed.py
compile-ok
64:def sha256(chemin: pathlib.Path) -> str:
68:def utc() -> str:
72:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
76:def _refuser_constante(x: str):
80:def verifier_fini(obj) -> None:
92:def lire_json_strict(chemin: pathlib.Path):
99:def ecrire_json_strict(obj, chemin: pathlib.Path) -> None:
107:def python_gpu() -> str:
112:def rel(chemin: pathlib.Path) -> str:
116:def exemple(p: dict, maxlen: int = 128, terminateur: bool = True):
125:def preregistrer(sortie_dir: pathlib.Path, seeds: list[int] | None = None) -> dict:
173:def statistiques(valeurs: list[float]) -> dict:
186:def entrainer_seed(seed: int, seed_dir: pathlib.Path, pas: int = N_PAS,
257:def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
279:def evaluer_seed(seed: int, seed_dir: pathlib.Path) -> dict:
287:def verifier_fuite_corpus() -> dict:
302:def resumer_eval(resultat: dict, jeu: str) -> dict:
334:def chemin_eval_seed(sortie_dir: pathlib.Path, seed: int) -> pathlib.Path:
340:def collecter_seeds(sortie_dir: pathlib.Path, seeds: list[int]) -> dict:
368:def agreger(seeds_data: dict, seeds: list[int]) -> dict:
396:def controle_bool(x) -> bool:
400:def de
… [992 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Pré-enregistrement avant tout entraînement, puis vérification des contrôles

- **bash** `{"command": "date -u +%FT%TZ; CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape prereg; ls -l work/n4-16-multiseed/preregistrement.md; sha256sum work/n4-16-multiseed/preregistrement.md; python3 - <<'PY'\nfrom tools import n4_16_multiseed as m\nf=m.verifier_fuite_corpus();  … [292 caractères tronqués]`

  ```
2026-12-19T00:01:38Z
{"chemin": "work/n4-16-multiseed/preregistrement.md", "sha256": "466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3", "ecrit_utc": "2026-12-19 00:01:39 UTC"}
-rw-r--r--. 1 stephane stephane 2751 18 déc 19:01 work/n4-16-multiseed/preregistrement.md
466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3  work/n4-16-multiseed/preregistrement.md
fuite 0 1264
seed1 76/80 154/160
  ```

### 🤖 Assistant

⏵ Lancement des 4 entraînements, évaluations et rejeu déterministe sur GPU 1

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout > work/n4-16-multiseed/tout.log 2>&1", "description": "Run all 4 seeds and determinism on GPU 1", "run_in_background": true}`

  ```
started background job bash-3376
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires pendant l'entraînement

- **bash** `{"command": "cat > tools/tests/test_n4_16_multiseed.py <<'PYEOF'\n#!/usr/bin/env python3\n\"\"\"Tests légers de N4.17 : `tools/n4_16_multiseed.py` (sans GPU ni entraînement).\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport math\nimport pathlib\nimport sys\n\nimport pytest\n\nRACINE  … [3358 caractères tronqués]`

  ```
79 tools/tests/test_n4_16_multiseed.py
{"chemin": "work/n4-16-multiseed/preregistrement.md", "sha256": "466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3", "ecrit_utc": "2026-12-19 00:01:46 UTC"}
[seed 2] pas 100 · perte 0.0495
  ```

### 🤖 Assistant

⏵ Ajout de la seconde moitié des tests (verdict, JSON strict, rapports)

- **bash** `{"command": "cat >> tools/tests/test_n4_16_multiseed.py <<'PYEOF'\n\n\ndef test_verdict_positif_negatif_et_invalides():\n    base = {\"n\": 80, \"exact_n\": 0}\n    bon = _seeds_data([76, 75, 80, 70, 72])\n    v = m.decider_verdict(bon, base, 0, True, True)\n    assert v[\"positif\"] is True and v[\ … [4918 caractères tronqués]`

  ```
174 tools/tests/test_n4_16_multiseed.py
{"chemin": "work/n4-16-multiseed/preregistrement.md", "sha256": "466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3", "ecrit_utc": "2026-12-19 00:01:46 UTC"}
[seed 2] pas 100 · perte 0.0495
[seed 2] pas 200 · perte 0.1472
  ```

### 🤖 Assistant

⏵ Ajout du test du rapport Markdown, vérification avancement

- **bash** `{"command": "cat >> tools/tests/test_n4_16_multiseed.py <<'PYEOF'\n\n\ndef test_rapport_md_fiche_verdict_si_present():\n    if not RAPPORT_MD.exists():\n        pytest.skip(\"rapport N4.17 pas encore produit\")\n    lignes = RAPPORT_MD.read_text(encoding=\"utf-8\").splitlines()\n    entete = \"\\n\" … [635 caractères tronqués]`

  ```
187 tools/tests/test_n4_16_multiseed.py
00:02:31
{"chemin": "work/n4-16-multiseed/preregistrement.md", "sha256": "466cdc483d948af10026d4f264c29b71715c714b98a8ad3ecb74fefcd0d9dfa3", "ecrit_utc": "2026-12-19 00:01:46 UTC"}
[seed 2] pas 100 · perte 0.0495
[seed 2] pas 200 · perte 0.1472
0, 7775 MiB, 100 %
1, 7463 MiB, 100 %
  ```

### 🤖 Assistant

⏵ Vérification des tests légers et de l'état git pendant l'entraînement

- **bash** `{"command": "git status --short | head -20; echo ====; python3 -m pytest -q tools/tests/test_n4_16_multiseed.py -k \"not si_present\" 2>&1 | tail -15", "description": "Run non-report tests and check git status"}`

  ```
?? reports/rapport-a6.2-latence.md
?? tools/n4_16_multiseed.py
?? tools/tests/test_n4_16_multiseed.py
====
=================================== FAILURES ===================================
________________ test_statistiques_moyenne_ecarts_types_min_max ________________

    def test_statistiques_moyenne_ecarts_types_min_max():
        st = m.statistiques([76, 78, 80, 75, 70])
        assert st["n"] == 5 and st["valeurs"] == [76, 78, 80, 75, 70]
        assert st["moyenne"] == 75.8
>       assert abs(st["ecart_type_echantillon"] - 3.701351) < 1e-4
E       assert 0.06693800000000039 < 0.0001
E        +  where 0.06693800000000039 = abs((3.768289 - 3.701351))

tools/tests/test_n4_16_multiseed.py:65: AssertionError
=========================== short test summary info ============================
FAILED tools/tests/test_n4_16_multiseed.py::test_statistiques_moyenne_ecarts_types_min_max
1 failed, 6 passed, 2 deselected in 1.83s
  ```

### 🤖 Assistant

⏵ Correction des valeurs attendues du test statistique

- **bash** `{"command": "python3 - <<'PY'\nimport statistics\nv=[76,78,80,75,70]\nprint(round(statistics.stdev(v),6), round(statistics.pstdev(v),6))\nPY", "description": "Compute exact standard deviations for test"}`

  ```
3.768289 3.37046
  ```

- **bash** `{"command": "python3 - <<'PY'\np='tools/tests/test_n4_16_multiseed.py'\ns=open(p).read()\ns=s.replace('assert abs(st[\"ecart_type_echantillon\"] - 3.701351) < 1e-4','assert abs(st[\"ecart_type_echantillon\"] - 3.768289) < 1e-4')\ns=s.replace('assert abs(st[\"ecart_type_population\"] - 3.310589) < 1e … [302 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed, 2 deselected in 1.79s
00:02:56
[seed 2] pas 300 · perte 0.0127
[seed 2] pas 400 · perte 0.0019
  ```

### 🤖 Assistant

⏵ Ajustement de la synthèse pour horodater le pré-enregistrement

- **bash** `{"command": "python3 - <<'PY'\np='tools/n4_16_multiseed.py'\ns=open(p).read()\nold='''    prereg_chemin = sortie_dir / \"preregistrement.md\"\n    synthese = {'''\nnew='''    prereg_chemin = sortie_dir / \"preregistrement.md\"\n    prereg_ecrit = dt.datetime.fromtimestamp(\n        prereg_chemin.sta … [749 caractères tronqués]`

  ```
compile-ok
00:03:18
[seed 2] pas 300 · perte 0.0127
[seed 2] pas 400 · perte 0.0019
[seed 2] pas 500 · perte 0.0012
  ```

### 🤖 Assistant

⏵ Attente de la fin des entraînements et évaluations

- **job_output** `{"job_id": "bash-3376", "wait": true, "timeout_ms": 300000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement des seeds

- **bash** `{"command": "date -u +%T; tail -8 work/n4-16-multiseed/tout.log; ls work/n4-16-multiseed/", "description": "Check training progress"}`

  ```
00:08:25
[seed 4] pas 300 · perte 0.0099
[seed 4] pas 400 · perte 0.0740
[seed 4] pas 500 · perte 0.0283
[seed 4] pas 600 · perte 0.0011
[seed 4] pas 700 · perte 0.0011
[seed 4] pas 800 · perte 0.0012
{"seed": 4, "sortie": "work/n4-16-multiseed/seed4/q28-seed4.pt", "sha256": "34ec9214acafd05fafd094f6c702adff242e41158a9970811e0aaa1deb17e7f4"}
[seed 5] pas 100 · perte 0.0238
preregistrement.md
seed2
seed3
seed4
seed5
tout.log
  ```

### 🤖 Assistant

⏵ Attente de la fin de seed 5, des évaluations et du rejeu déterministe

- **job_output** `{"job_id": "bash-3376", "wait": true, "timeout_ms": 300000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement des évaluations et du rejeu

- **bash** `{"command": "date -u +%T; tail -12 work/n4-16-multiseed/tout.log; ls work/n4-16-multiseed/ work/n4-16-multiseed/seed5", "description": "Check eval and determinism progress"}`

  ```
00:13:33
[seed 5] pas 400 · perte 0.0596
[seed 5] pas 500 · perte 0.0914
[seed 5] pas 600 · perte 0.0234
[seed 5] pas 700 · perte 0.0237
[seed 5] pas 800 · perte 0.1250
{"seed": 5, "sortie": "work/n4-16-multiseed/seed5/q28-seed5.pt", "sha256": "31ca10152835ba1e48cba1a8b26397ecd5ab6131a66659bb6f0059e32dbd50a7"}
{"seed": 2, "e80": "60/80", "e160": "127/160"}
{"seed": 3, "e80": "73/80", "e160": "150/160"}
{"seed": 4, "e80": "75/80", "e160": "153/160"}
{"seed": 5, "e80": "77/80", "e160": "156/160"}
[seed 2] pas 100 · perte 0.0495
[seed 2] pas 200 · perte 0.1472
work/n4-16-multiseed/:
determinisme
preregistrement.md
seed2
seed3
seed4
seed5
tout.log

work/n4-16-multiseed/seed5:
eval_seed5.json
eval_seed5.log
q28-seed5.pt
train.log
train_meta.json
  ```

### 🤖 Assistant

⏵ Attente de la fin du rejeu déterministe du seed 2

- **job_output** `{"job_id": "bash-3376", "wait": true, "timeout_ms": 240000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Régénération du rapport avec horodatage et inspection du verdict

- **bash** `{"command": "tail -5 work/n4-16-multiseed/tout.log; CUDA_VISIBLE_DEVICES=1 python3 tools/n4_16_multiseed.py --etape rapport; python3 - <<'PY'\nimport json\nd=json.load(open('reports/resultats-n4-17-multiseed.json'))\nprint('verdict', d['verdict']['code'])\nprint('E80', d['agregat']['e80']['exact_n'] … [885 caractères tronqués]`

  ```
[seed 2] pas 600 · perte 0.0445
[seed 2] pas 700 · perte 0.0033
[seed 2] pas 800 · perte 0.0010
{"determinisme_ok": true, "etats_identiques": true, "eval_identique": true}
{"verdict": {"code": "NEGATIF_N4_17_SEED_SOUS_64", "positif": false, "negatif_nomme": "NEGATIF_N4_17_SEED_SOUS_64", "libelle": "NEGATIF_N4_17_SEED_SOUS_64 : seed(s) [2] sous 64/80 (moyenne E80 72.20/80, ecart-type 6.98)", "critere": "rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_17_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict", "exact_n_e80_par_seed": {"1": 76, "2": 60, "3": 73, "4": 75, "5": 77}, "moyenne_e80": 72.2, "ecart_type_e80": 6.978539, "seuil_exact_n": 64, "n_e80": 80, "seeds_sous_seuil": [2], "base_exact_n": 0, "base_n": 80, "fuite_occurrences": 0, "determinisme_ok": true, "json_strict_ok": true}, "ligne_en_cours": "N4.17 multi-seed N4.16 (5 seeds) : NEGATIF_N4_17_SEED_SOUS_64 — E80 moyenne 72.20/80 (ecart-type 6.98, min 60, max 77), E160 moyenne 148.00/160 (ecart-type 11.94) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires."}
{"verd
… [1650 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation des tests complets et inspection de la fiche verdict

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_n4_16_multiseed.py 2>&1 | tail -5; echo ====; head -12 reports/rapport-n4-17-multiseed.md; echo ====; git status --short | head -20; echo ====; ls work/n4-16-multiseed work/n4-16-multiseed/seed2 work/n4-16-multiseed/determinisme", "description": "Ru … [39 caractères tronqués]`

  ```
.........                                                                [100%]
9 passed in 1.71s
====
# N4.17 — Stabilité multi-seed (5 seeds) de N4.16 : NEGATIF_N4_17_SEED_SOUS_64
- **Chiffre** : exact(E80) moyenne **72.20/80** (90.25 %), écart-type (échantillon) 6.98, min 60/80, max 77/80 ; exact(E160) moyenne 148.00/160, écart-type 11.94, min 127/160, max 156/160 ; verdict `NEGATIF_N4_17_SEED_SOUS_64`.
- **Mesure** : seeds 2, 3, 4, 5 entraînés et évalués ici, seed 1 (N4.16, 76/80, E160 154/160) réutilisé ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques2/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = 0/80 sur E80 (0/160 sur E160) ; fuite mots tenus = 0 ; rejeu déterministe seed 2 : poids identiques=True, sorties identiques=True ; JSON strict ok=True.
- **Ce qui pourrait le rendre faux** : 5 seeds seulement, seed 1 réutilisé avec couple RNG 1/0 alors que 2-5 suivent (s/s), variance résiduelle d'optimis
… [1577 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Journalisation des tests et extraction des échecs du seed 2

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_n4_16_multiseed.py > work/n4-16-multiseed/tests.log 2>&1; cat work/n4-16-multiseed/tests.log; python3 - <<'PY'\nimport json\nd=json.load(open('reports/resultats-n4-17-multiseed.json'))\nprint('echecs seed2 E80:', [(e['q'], e['attendu'], e['obtenu']) … [301 caractères tronqués]`

  ```
.........                                                                [100%]
9 passed in 1.69s
echecs seed2 E80: [('Répète : pont', 'pont', 'ponte'), ('Répète : vent', 'vent', 'ventententententententententent'), ('Répète : île', 'île', 'Île'), ('Mets en minuscules : PONT', 'pont', 'ponte'), ('Mets en minuscules : VENT', 'vent', 'ventrus'), ('Mets en minuscules : ÎLE', 'île', 'Île'), ('Écris deux fois : pont', 'pont pont', 'ponte ponte ponte'), ('Écris deux fois : vent', 'vent vent', 'ventre ventre'), ('Écris deux fois : île', 'île île', 'Île Île'), ('Mets entre parenthèses : vent', '(vent)', '(ventre)'), ('Mets entre parenthèses : île', '(île)', '(Île)'), ('Mets entre guillemets : pont', '« pont »', '« pontre »'), ('Mets entre guillemets : vent', '« vent »', '« ventre »'), ('Mets entre guillemets : île', '« île »', '« Île »'), ('Mets entre crochets : pont', '[pont]', '[pontre]'), ('Mets entre crochets : vent', '[vent]', '[ventre]'), ('Mets entre crochets : île', '[île]', '[Île]'), ('Écris trois fois : pont', 'pont pont pont', 'ponte ponte'), ('Écris trois fois : vent', 'vent vent vent', 'ventententententententententent'), ('Écris trois fois : île', 'île île île', 'Île Île Île')]
… [225 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N4.17 multi-seed de N4.16 terminé. Verdict pré-enregistré : NEGATIF_N4_17_SEED_SOUS_64 (seed 2 = 60/80 < 64/80, porte N4 ≥80 %). Résultats E80 exact par seed : 1=76 (N4.16 réutilisé), 2=60, 3=73, 4=75, 5=77 ; moyenne 72,20/80 (écart-ty … [1157 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final N4.17 multi-seed
1. fait — N4.17 multi-seed N4.16 : verdict pré-enregistré NEGATIF_N4_17_SEED_SOUS_64 ; E80 exact par seed 76, 60, 73, 75, 77 → moyenne 72,20/80 (écart-type échantillon 6,98), min 60, max 77 ; E160 154, 127, 150, 153, 156 → moyenne 148,00/160 (écart-type 11,94), min 127, max 156 ; seed 2 sous 64/80.
2. fichiers — tools/n4_16_multiseed.py ; tools/tests/test_n4_16_multiseed.py ; work/n4-16-multiseed/ (preregistrement.md sha256 466cdc48…, seeds 2-5, determinisme, tests.log) ; reports/rapport-n4-17-multiseed.md ; reports/resultats-n4-17-multiseed.json.
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_16_multiseed.py --etape tout : 4 seeds entraînés (800 pas, lot 4, lr 1e-4, terminateur, q28.pt, corpus 1264 paires) et évalués E80/E160 via eval_split.py ; python3 -m pytest -q tools/tests/test_n4_16_multiseed.py → 9 passed.
4. contrôle négatif — base q28 0/80 E80 et 0/160 E160 ; fuite 0 occurrence sur 1264 paires ; rejeu déterministe seed 2 : poids et sorties d'évaluation identiques (sha256 identiques) ; échec nommé : seed 2 = 60/80 (< 64/80, porte N4 ≥80 %) avec échecs notamment sur pont/vent/île (répétition, casses, parenthèses, guillemets, crochets).
5. ce qui pourrait le rendre faux — 5 seeds seulement, seed 1 réutilisé (RNG torch 1/random 0) alors que 2-5 suivent (s/s), variance d'optimisation/CUDA résiduelle, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres, seed 2 sensible aux frontières greedy.
6. limites — non testé : autres corpus, couples lot/lr/pas, autres jeux E80/E160, généralisation zéro-shot, oubli catastrophique, calibration, latence ; E160 indicatif ; seed 1 non ré-entraîné.
7. prochaine action — traiter le négatif nommé (seed 2 sous porte) en étendant la mesure à d'autres hyperparamètres/corpus ou consigner la variance inter-seed comme borne empirique de N4.16 sans nouveau seuil.
8. diff d'état — N4.17 multi-seed N4.16 (5 seeds) : NEGATIF_N4_17_SEED_SOUS_64 — E80 moyenne 72.20/80 (ecart-type 6.98, min 60, max 77), E160 moyenne 148.00/160 (ecart-type 11.94) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.
9. commit — aucun (pas de git add, aucun fichier existant modifié).
10. blocage — aucun.

