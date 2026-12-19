# Session DSH — relecture

- identifiant : `1f529b78-18ea-481d-ae82-62386b21bbfe`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 20:23:42
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne lance pas d'entraînement long GPU ; un smoke test CPU de 2–5 pas suffit).

OBJECTIF (suite R31 étape 1/1b/difficile : `reports/rapport-r31-jeux-difficiles.md`, `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl`, `work/r31-jeux-bornes/`, baseline classique 24/24 facile → 6/24 difficile) : préparer l'outil d'entraînement et d'évaluation SFT natif pour R31. Inspecte par `grep -n 'def \\|add_argument'` et extraits ciblés `tools/sft_natif.py`, `tools/native_model.py` et `tools/n1_neural_rsn.py` (sections génération/évaluation ; ne les modifie pas) ; écris `tools/r31_sft.py` qui :
  - lit les JSONL R31 bornés/difficiles (champs `instruction`, `entree`, `sortie`/cible, `citation`, split) et construit les paires `Q: <instruction>\n<entree>\nR:` → réponse cible + `\n` (format à documenter ; `maxlen` paramétrable, le modèle q28 a `max_pos=2048`) ;
  - entraîne `work/nuit-26-11/q28.pt` (NativeModel) avec AdamW, lot 4, lr 1e-4, 800 pas (param `--pas`), sur `work/r31-jeux-difficiles/train.jsonl` (ou `--train`), en calculant la perte uniquement sur la réponse ;
  - évalue sur `--test` et `--controles` : exactitude (code/entité + citation attendue), format, refus « inconnu », par instruction ; génère greedy avec arrêt sur `\n` (réutilise/adapte la boucle `generer_greedy` de `n1_neural_rsn.py` ou `eval_split.py`, max_octets ~96) ; contrôle négatif : `closed_book`/`wrong_gist` doivent donner « inconnu » ou échouer, et un checkpoint non entraîné base q28 doit être proche de 0 ; JSON strict ; pré-enregistre critère descriptif (comparer à la baseline 6/24 ; un SFT doit battre 6/24 ; pas de seuil caché au-delà de la porte R31 ≥80 % tenue à l'écart) dans `work/r31-sft/preregistrement.md` avant tout run GPU ; **dry-run CPU** sur 2–5 pas et 2 exemples pour valider le script, les sorties et le JSON ; commande GPU exacte prête `CUDA_VISIBLE_DEVICES=... ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-difficiles/train.jsonl --val work/r31-jeux-difficiles/val.jsonl --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --json reports/r31-sft.json --sortie work/r31-sft/q28-r31.pt`. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`, `reports/rapport-r31-sft.md` (fiche préparation/pré-enregistrement, pas de chiffre GPU inventé), `work/r31-sft/preregistrement.md` + `work/r31-sft/`.

LIVRABLE : outil + tests CPU verts + fiche préparation + commande GPU prête. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — outil/dry-run ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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

⏵ Inspection ciblée des outils et jeux R31

- **bash** `{"command": "ls -la tools/sft_natif.py tools/native_model.py tools/n1_neural_rsn.py work/r31-jeux-difficiles/ work/r31-jeux-bornes/ reports/rapport-r31-jeux-difficiles.md 2>&1 | head -40; ls -la work/nuit-26-11/q28.pt tools/eval_split.py 2>&1", "description": "Check target files and sizes"}`

  ```
-rw-------. 1 stephane stephane  5218 18 déc 20:17 reports/rapport-r31-jeux-difficiles.md
-rw-r--r--. 1 stephane stephane 47209 16 déc 11:55 tools/n1_neural_rsn.py
-rw-r--r--. 1 stephane stephane 11411 23 nov 16:22 tools/native_model.py
-rw-r--r--. 1 stephane stephane  3255 15 déc 09:32 tools/sft_natif.py

work/r31-jeux-bornes/:
total 544
drwxr-xr-x. 1 stephane stephane    108 18 déc 19:24 .
drwxr-xr-x. 1 stephane stephane   9010 18 déc 20:13 ..
-rw-r--r--. 1 stephane stephane 136187 18 déc 19:25 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  72669 18 déc 19:25 test.jsonl
-rw-r--r--. 1 stephane stephane 268815 18 déc 19:25 train.jsonl
-rw-r--r--. 1 stephane stephane  70704 18 déc 19:25 val.jsonl

work/r31-jeux-difficiles/:
total 580
drwxr-xr-x. 1 stephane stephane    160 18 déc 20:15 .
drwxr-xr-x. 1 stephane stephane   9010 18 déc 20:13 ..
drwxr-xr-x. 1 stephane stephane    170 18 déc 20:15 baseline
-rw-r--r--. 1 stephane stephane 140309 18 déc 20:15 controles_negatifs.jsonl
-rw-------. 1 stephane stephane   7893 18 déc 20:14 preregistrement.md
-rw-r--r--. 1 stephane stephane  76948 18 déc 20:15 test.jsonl
-rw-r--r--. 1 stephane stephane 285644 18 déc 20:15 train.jsonl
-
… [220 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def \\|add_argument\\|class ' tools/sft_natif.py tools/native_model.py tools/n1_neural_rsn.py | head -100", "description": "Grep function definitions in tools"}`

  ```
tools/sft_natif.py:19:def paires(chemin):
tools/sft_natif.py:23:def exemple(p, maxlen=128, terminateur=False):
tools/sft_natif.py:32:def main():
tools/sft_natif.py:34:    ap.add_argument("--init", default="/tmp/drave-n0-prof20k-5.pt")
tools/sft_natif.py:35:    ap.add_argument("--data", default="data/instructions_fr.jsonl")
tools/sft_natif.py:36:    ap.add_argument("--pas", type=int, default=500)
tools/sft_natif.py:37:    ap.add_argument("--lot", type=int, default=4)
tools/sft_natif.py:38:    ap.add_argument("--lr", type=float, default=1e-4)
tools/sft_natif.py:39:    ap.add_argument("--device", default="cuda")
tools/sft_natif.py:40:    ap.add_argument("--sortie", default="/tmp/drave-n0-sft.pt")
tools/sft_natif.py:41:    ap.add_argument("--terminateur", action="store_true",
tools/native_model.py:25:class NativeConfig:
tools/native_model.py:41:class SparseFFN(nn.Module):
tools/native_model.py:42:    def __init__(self, cfg: NativeConfig):
tools/native_model.py:50:    def forward(self, x):
tools/native_model.py:70:class Block(nn.Module):
tools/native_model.py:71:    def __init__(self, cfg: NativeConfig):
tools/native_model.py:80:    def forward(self, x):
tools/native_model.py:96:class N
… [6281 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,89p' tools/sft_natif.py", "description": "Read sft_natif.py entirely"}`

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
  
… [2028 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,130p' tools/native_model.py", "description": "Read NativeModel config and model"}`

  ```
#!/usr/bin/env python3
"""native_model.py — `drave-n0`, le modèle natif du programme N.

Ce n'est pas un Qwen3-MoE : c'est un graphe de blocs en **octets**, avec
attention locale, FFN creux routé, sorties précoces, cellule de pensée et pont.
Le modèle est petit (12 M) : c'est un **banc de mécanismes**, pas un assistant.

Le fichier définit l'architecture, l'export DRVM et les tests de forme. Il ne
prétend pas que l'entraînement est fait : N1.2 reste à mesurer.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F

from tools.drvm import TensorSpec, write_drvm


@dataclass
class NativeConfig:
    vocab: int = 256
    d_model: int = 224
    n_blocks: int = 6
    n_heads: int = 4
    expert_hidden: int = 288
    n_experts: int = 8
    top_k: int = 2
    kwta: float = 0.25
    window: int = 256
    max_pos: int = 2048
    thought_steps: int = 2
    early_blocks: tuple[int, ...] = (1, 3, 5)  # 0-based : après 2, 4, 6
    rsn_dim: int = 120


class SparseFFN(nn.Module):
    def __init__(self, cfg: NativeConfig):
        super().__init__()
        self.cfg = cfg
        self.rou
… [4276 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '520,690p' tools/n1_neural_rsn.py", "description": "Read n1_neural_rsn SFT and eval helpers"}`

  ```
"seed": seed, "n": len(lignes), "stats": stats,
            "exclusion": "les 61 phrases réelles d'évaluation sont exclues",
            "format": "Q: phrase\nR: RSN1|role=forme>cible;...\n"}
    (sortie / "corpus.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


# --------------------------------------------------------------------------- SFT / eval


def _exemple(pair: dict, maxlen: int = 224, terminateur: bool = True):
    q = ("Q: " + pair["texte"] + "\nR:").encode("utf-8")
    r = (" " + pair["compact"] + ("\n" if terminateur else "")).encode("utf-8")
    ids = (q + r)[:maxlen]
    n_q = min(len(q), len(ids))
    return list(ids), n_q


def sft(train: str, init: str, sortie: str, pas: int = 4000, lot: int = 4,
        lr: float = 1e-4, maxlen: int = 224, seed: int = 1, device: str = "cuda",
        eval_tous: int = 0, val: str | None = None) -> dict:
    import torch
    import torch.nn.functional as F
    from tools.native_model import NativeConfig, NativeModel
    torch.manual_seed(seed)
    ck = torch.load(init, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() i
… [7185 caractères tronqués]
  ```

- **bash** `{"command": "head -c 1200 work/r31-jeux-difficiles/train.jsonl; echo; echo '---TEST---'; head -c 1000 work/r31-jeux-difficiles/test.jsonl; echo; echo '---CTRL---'; head -c 1000 work/r31-jeux-difficiles/controles_negatifs.jsonl", "description": "Inspect R31 JSONL samples"}`

  ```
{"id": "doc003-repondre", "tache": "repondre", "instruction": "Réponds brièvement à la question en t'appuyant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section contenant l'information. Si l'information n'est pas dans le document, écris exactement « inconnu ».", "entree": "Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites,\" criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil porte le code NB-156. \"Oh! Le registre de la maison Sylvane indique le code zz-121.\n\nSection 12. Elle ne fit pas beaucoup de chemin avant d'arriver devant la maison du Lièvre. Elle pensa que ce devait bien être là la maison, car les cheminées étaient en forme d'oreilles et le toit était couvert de fourrure. La maison était si grande qu'elle n'osa s'approcher avant d'avoir grignoté encore un peu du morceau de champignon qu'elle avait dans la main gauche, et d'avoir atteint la taille de deux pieds environ; et même alors elle avança timidement en se disant: \"Si après tout il était fou furieux! Je voudrais presque avoir été faire visite au Chapelier plutôt que d'être venue 
---TEST---
{"id": "doc000-repon
… [1950 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib, collections\nfor base in [\"work/r31-jeux-difficiles\",\"work/r31-jeux-bornes\"]:\n    print(\"==\",base)\n    for name in [\"train\",\"val\",\"test\",\"controles_negatifs\"]:\n        p=pathlib.Path(base)/f\"{name}.jsonl\"\n        rows=[json.lo … [628 caractères tronqués]`

  ```
== work/r31-jeux-difficiles
train 96 keys variants: 1 sample keys: ['citation', 'code_attendu', 'controle_negatif', 'doc_id', 'entree', 'gist', 'id', 'instruction', 'question', 'section_fait', 'sortie', 'source_hash', 'split', 'tache']
  taches: Counter({'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24})
  split: Counter({'train': 96})
  citations sample: ['(section 7)', '(section 7)', '(section 7)']
  sorties sample: ["'Le sceau de la maison Verneuil porte le code NB-156. (section 7)'", "'Le document évoque plusieurs récits ; le sceau de la maison Verneuil porte le code NB-156. (section 7)'"]
val 24 keys variants: 1 sample keys: ['citation', 'code_attendu', 'controle_negatif', 'doc_id', 'entree', 'gist', 'id', 'instruction', 'question', 'section_fait', 'sortie', 'source_hash', 'split', 'tache']
  taches: Counter({'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6})
  split: Counter({'val': 24})
  citations sample: ['(section 6)', '(section 6)', '(section 6)']
  sorties sample: ["'Le sceau de la maison Hervieux porte le code LG-964. (section 6)'", "'Le document évoque plusieurs récits ; le sceau de la maison Hervieux porte le code LG-964. (section 6)'"]
test 24 ke
… [3169 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' work/r31-jeux-difficiles/preregistrement.md", "description": "Read existing R31 preregistration"}`

  ```
# Pré-enregistrement — variante difficile des jeux R31 bornés

Date : 2026-12-18. Écrit avant toute génération de `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl`.
Source unique : `work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl` (lecture ligne par ligne, aucun fichier source modifié).

## Hypothèse et critère d'observation

Le baseline classique `tools/r31_baseline.py` obtient 24/24 sur `work/r31-jeux-bornes/test.jsonl` parce qu'il
extrait la maison cible par regex `maison X` dans `instruction`/`question`, puis retrouve la phrase exacte
« Le sceau de la maison X porte le code XX-999. » dans le contexte. En retirant le nom de la maison des
`instruction`/`question` non-refus (remplacé par un numéro de section ou un pronom « elle » avec antécédent
dans le contexte), le baseline doit perdre l'appariement de surface : exactitude attendue **< 24/24**, et
précisément 6/24 (repondre/resumer/extraire 0/6 chacun ; refuser 6/6 car le mode refuser renvoie « inconnu »
par construction). Les contrôles négatifs doivent rester à 72/72 « inconnu » et 0 code émis. Les ablations du
baseline (entrée fermée / entrée mélangée) sont attendues à 6/24 comme le test diffi
… [5219 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' reports/rapport-r31-jeux-difficiles.md", "description": "Read R31 report"}`

  ```
# Rapport — variante difficile des jeux R31 bornés (reprise bornée)
- Chiffre : baseline classique **6/24 (0,25)** d'exactitude sur `test.jsonl` difficile, contre **24/24 (1,0)** sur `work/r31-jeux-bornes/test.jsonl` ; par tâche : repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6.
- Mesure : `python3 tools/r31_baseline.py --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --json reports/r31-jeux-difficiles.json --work work/r31-jeux-difficiles/baseline --date 2026-12-18` → exactitude 6/24, format 24/24, citation 6/24 ; sortie 1 attendue (`criteres_ok=false`, ablations à 6/24, delta 0).
- Dispositif : `tools/r31_jeux_difficiles.py` lit en streaming les 4 JSONL source et écrit `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl` selon le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` ; sans nommer la maison dans les questions/instructions non-refus (section `N` ou pronom « elle » avec antécédent), ajout d'un distracteur de code dans la première section, formats de code variés dans les distracteurs ; réponse, citation et partition par document conservées.
- Contrôle négatif : **72/72 « inconnu » 
… [3900 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '119,160p' tools/native_model.py; echo '---'; ls -la tools/tests/ | head -30; echo '---'; grep -rn 'q28.pt' reports/ tools/ work/*.md 2>/dev/null | head -20", "description": "Read forward and find q28 metadata refs"}`

  ```
def forward(self, ids, pos_debut: int = 0, canal=None):
        b, s = ids.shape
        x = self.embed(ids) + self.pos(torch.arange(s, device=ids.device) + pos_debut)[None]
        if canal is not None:
            x = x + self.embed_canal(canal)
        early = []; local = []
        for i, bloc in enumerate(self.blocks):
            x = bloc(x)
            if i == self.cfg.n_blocks // 2 - 1:
                # Pont de région : projection apprise entre les deux moitiés.
                x = x + self.bridge(x)
            local.append(self.local_heads[i](x))
            if i in self.cfg.early_blocks:
                early.append(self.early_heads[self.cfg.early_blocks.index(i)](x))
        h0 = x
        for _ in range(self.cfg.thought_steps):
            # Pas CONTRACTANT : tanh(W x + U h0), sans résidu x + ….
            # Le résidu garantissait λ ≈ 1,42 ; le pas contractant ramène λ < 1
            # tout en gardant le contenu par l'injection h0.
            x = torch.tanh(self.thought(x) + self.thought_in(h0))
        return {"logits": self.head_byte(x), "early": early, "local": local,
                "thought": x, "rsn": self.head_rsn(x)}

    def forward_jusqua(self, ids, n_blo
… [5024 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,pathlib\np=pathlib.Path(\"work/r31-jeux-difficiles/train.jsonl\")\nrows=[json.loads(l) for l in p.read_text().splitlines() if l.strip()]\nfor r in rows[:6]:\n    print(r['id'], r['tache'], 'instrlen',len(r['instruction']),'entlen',len(r['entree']),'sortie' … [574 caractères tronqués]`

  ```
doc003-repondre repondre instrlen 246 entlen 1576 sortie 'Le sceau de la maison Verneuil porte le code NB-156. (section 7)' cit (section 7)
doc003-resumer resumer instrlen 158 entlen 1607 sortie 'Le document évoque plusieurs récits ; le sceau de la maison Verneuil porte le code NB-156. (section 7)' cit (section 7)
doc003-extraire extraire instrlen 127 entlen 1598 sortie 'Le sceau de la maison Verneuil porte le code NB-156.' cit (section 7)
doc003-refuser refuser instrlen 132 entlen 1580 sortie 'inconnu' cit aucune
doc005-repondre repondre instrlen 246 entlen 1446 sortie 'Le sceau de la maison Isorel porte le code MA-116. (section 2)' cit (section 2)
doc005-resumer resumer instrlen 158 entlen 1477 sortie 'Le document évoque plusieurs récits ; le sceau de la maison Isorel porte le code MA-116. (section 2)' cit (section 2)
max prompt chars 3065
max sortie bytes 104
val max prompt chars 3225 max sortie bytes 104
test max prompt chars 2916 max sortie bytes 104
  ```

- **bash** `{"command": "sed -n '1,80p' tools/r31_baseline.py 2>/dev/null || ls tools/r31*", "description": "Inspect baseline for task conventions"}`

  ```
"""Baseline classique sans modèle sur les jeux R31 bornés (étape 1b).

Extracteur déterministe de surface (regex/lexique), sans apprentissage ni oracle caché :
il ne lit que `instruction` et `entree`, repère la maison nommée puis la phrase
« Le sceau de la maison X porte le code XX-999. » dans le contexte Gist, cite la section
où elle apparaît, et répond « inconnu » si le mode est `refuser` ou si l'élément manque.
Évalue test.jsonl et controles_negatifs.jsonl (closed-book / wrong-gist), par instruction,
avec exactitude / format / citation, plus deux ablations (entrée fermée, entrée mélangée).

Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parents[1]
TEST_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "test.jsonl"
CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "controles_negatifs.jsonl"
JSON_DEFAUT = RACINE / "reports" / "r31-baseline.json"
WORK_DEFAUT = RACINE / "work" / "r31-baseline"
DATE_DEFAUT = "2026-12-18"
TACHES = ("repondre", "resumer", "extraire", "refuser")

CRITERES_PRE_ENREGISTRES = {
    "perimetre": {
        "te
… [3130 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,pathlib\nfor name in ['train','val','test']:\n    rows=[json.loads(l) for l in pathlib.Path(f\"work/r31-jeux-difficiles/{name}.jsonl\").read_text().splitlines() if l.strip()]\n    lens=[len((\"Q: \"+r['instruction']+\"\\n\"+r['entree']+\"\\nR:\").encode()) … [407 caractères tronqués]`

  ```
train n 96 min 1349 max 3149 >2048: 46
  max id doc006-repondre instr 246 entree 2819 question pos 2747
val n 24 min 1386 max 3310 >2048: 14
  max id doc030-repondre instr 246 entree 2979 question pos 2907
test n 24 min 1558 max 3010 >2048: 12
  max id doc034-repondre instr 246 entree 2670 question pos 2598
  ```

- **bash** `{"command": "grep -rn 'max_pos\\|NativeConfig(' tools/*.py reports/*.py 2>/dev/null | head -30", "description": "Find model config usage"}`

  ```
tools/banc_612.py:102:        s = generer(modele, prompt, a.n, min(cfg.window, cfg.max_pos))
tools/banc_generation.py:79:    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
tools/banc_generation.py:132:        x = torch.tensor([ids[-modele.cfg.max_pos:]], dtype=torch.long,
tools/banc_generation.py:164:        cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
tools/banc_palier1_critere.py:193:    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
tools/banc_palier1_critere.py:216:        x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
tools/banc_palier1_critere.py:359:        cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
tools/banc_palier1_critere_v3.py:130:    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
tools/banc_palier1_critere_v4.py:333:        "max_pos_effectif": int(m.cfg.max_pos),
tools/banc_palier1_critere_v4.py:407:    cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
tools/banc_perplexite_
… [1910 caractères tronqués]
  ```

- **bash** `{"command": "ls work/r31-sft 2>/dev/null; ls tools/tests/test_r31*; python3 -m pytest tools/tests/test_r31_baseline.py -q 2>&1 | tail -3", "description": "Check existing R31 tests and target dir"}`

  ```
tools/tests/test_r31_baseline.py
tools/tests/test_r31_jeux_bornes.py
tools/tests/test_r31_jeux_difficiles.py
tools/tests/test_r31_jeux.py
....                                                                     [100%]
4 passed in 1.03s
  ```

- **bash** `{"command": "unzip -l work/nuit-26-11/q28.pt | head; unzip -p work/nuit-26-11/q28.pt '*/data.pkl' 2>/dev/null | strings | grep -E 'vocab|d_model|n_blocks|n_heads|max_pos|window|expert_hidden|n_experts|top_k|thought|rsn_dim' | head -30", "description": "Inspect q28 checkpoint config without loading w … [8 caractères tronqués]`

  ```
Archive:  work/nuit-26-11/q28.pt
  Length      Date    Time    Name
---------  ---------- -----   ----
    17930  1980-00-00 00:00   q28/data.pkl
        1  1980-00-00 00:00   q28/.format_version
        2  1980-00-00 00:00   q28/.storage_alignment
        6  1980-00-00 00:00   q28/byteorder
   917504  1980-00-00 00:00   q28/data/0
  7340032  1980-00-00 00:00   q28/data/1
     3584  1980-00-00 00:00   q28/data/2
vocabq
d_modelq
n_blocksq
n_headsq
expert_hiddenq
n_expertsq
top_kq	K
windowq
max_posq
thought_stepsq
rsn_dimq
thought.weightr=
thought.biasrF
thought_in.weightrO
thought_in.biasrX
thoughtr*
thought_inr,
  ```

- **bash** `{"command": "grep -rn 'r31' reports/rapport-r31* tools/r31* | head -20; git status --short | head -20", "description": "Check R31 files and git status"}`

  ```
reports/rapport-r31-baseline.md:4:- **Mesure** : `python3 tools/r31_baseline.py --date 2026-12-18` → exit 0, `criteres_ok=True`, JSON strict `reports/r31-baseline.json` relu ; `python3 -m unittest tools.tests.test_r31_baseline -v` → **4/4 OK** (0,892 s).
reports/rapport-r31-baseline.md:5:- **Dispositif** : extracteur déterministe de surface (regex/lexique, sans apprentissage ni oracle) lisant uniquement `instruction` et `entree` ; contexte = texte entre `Gist :` et `Question :` ; cible = maison nommée dans l'instruction ou la question ; phrase `Le sceau de la maison X porte le code XX-999.` repérée dans le contexte, section citée, `inconnu` si mode refuser/absent ; évaluation de `work/r31-jeux-bornes/test.jsonl` (24) et `controles_negatifs.jsonl` (72) par instruction avec exactitude/format/citation/contenu, plus ablations entrée fermée et mélange cyclique des contextes ; critères pré-enregistrés dans `CRITERES_PRE_ENREGISTRES` (SHA-256 `8bd62b8443abd7d0ac876192ca4be8f3af71ffb2d4d1c6da30ff4dd7b72d4563`).
reports/rapport-r31-baseline.md:9:- **Prochaine action** : utiliser 24/24 et 72/72 comme plancher descriptif avant SFT sur `work/r31-jeux-bornes/train.jsonl` ; comparer le SFT (séle
… [3923 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"import torch; print(torch.__version__, torch.cuda.is_available())\" 2>&1; ~/gpu-env/bin/python -c \"import torch; print(torch.__version__, torch.cuda.is_available())\" 2>&1 | tail -1", "description": "Check torch in system and gpu env"}`

  ```
2.16.0+cu132 True
2.11.0+cu130 True
  ```

- **bash** `{"command": "sed -n '1,80p' tools/tests/test_r31_baseline.py", "description": "Read existing R31 test style"}`

  ```
"""Tests rapides (<10 s) de la baseline classique R31 bornée (étape 1b).

Couvre : extracteur déterministe de surface sans oracle, évaluation test + contrôles
négatifs fournis (closed-book / wrong-gist) + ablations entrée fermée / entrée mélangée,
métriques exactitude / format / citation par instruction, JSON strict, CLI et
déterminisme, intégrité des livrables. Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[2]
for _p in (RACINE, RACINE / "tools"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import r31_baseline as rb  # noqa: E402

INSTR_REPONDRE = (
    "Réponds à la question en une phrase courte, en te fondant uniquement sur le document. "
    "Termine ta réponse par « (section N) » où N est le numéro de la section qui contient "
    "l'information. Si l'information n'est pas dans le document, écris exactement « inconnu »."
)
INSTR_RESUMER = (
    "Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. "
    "Inclus le code du sceau de la maison Dorval et te
… [2193 caractères tronqués]
  ```

- **bash** `{"command": "timeout 60 python3 - <<'EOF'\nimport torch,time\nt=time.time()\nck=torch.load('work/nuit-26-11/q28.pt',map_location='cpu',weights_only=False)\nprint('loaded',round(time.time()-t,1),'s', ck.keys())\nprint({k:ck['config'][k] for k in ck['config'] if k in ['vocab','d_model','n_blocks','n_h … [146 caractères tronqués]`

  ```
loaded 0.3 s dict_keys(['config', 'state', 'pas_cumules'])
{'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 896, 'n_experts': 8, 'top_k': 2, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'rsn_dim': 120}
  ```

- **bash** `{"command": "timeout 90 python3 - <<'EOF'\nimport torch,time\nfrom tools.native_model import NativeConfig, NativeModel\nck=torch.load('work/nuit-26-11/q28.pt',map_location='cpu',weights_only=False)\ncfg=NativeConfig(**{k:v for k,v in ck['config'].items() if k in NativeConfig.__annotations__})\nm=Nat … [375 caractères tronqués]`

  ```
threads 20 params 141935400
L 256 forward s 0.22 torch.Size([1, 256, 256])
L 512 forward s 0.4 torch.Size([1, 512, 256])
  ```

- **bash** `{"command": "grep -n 'def \\|format_ok\\|contenu_ok\\|citation_ok\\|code_attendu' tools/r31_baseline.py | head -60", "description": "Locate baseline metric functions"}`

  ```
42:        "contenu_ok": "si sortie attendue == 'inconnu' (refuser ou contrôle): sortie == 'inconnu'; sinon: code_attendu présent dans la sortie",
43:        "format_ok": (
49:        "citation_ok": "citation prédite == citation attendue ('(section N)' ou 'aucune')",
72:def hache(texte: str) -> str:
76:def hache_criteres(criteres: dict) -> str:
80:def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
85:def extraire_contexte(entree: str) -> str:
93:def extraire_question(entree: str) -> str:
98:def decouper_sections(contexte: str) -> list[tuple[int | None, str]]:
111:def detecter_mode(instruction: str) -> str:
124:def extraire_cible(instruction: str, question: str) -> str | None:
132:def reponse_inconnue(mode: str, cible: str | None) -> dict:
137:def predire(entree: str, instruction: str) -> dict:
181:def predire_exemple(exemple: dict) -> dict:
186:def format_ok(tache: str, sortie: str, entree: str) -> bool:
202:def noter(exemple: dict, pred: dict) -> dict:
208:        code = exemple.get("code_attendu")
210:    reference = exemple.get("code_attendu") or exemple.get("code_cible")
214:        "format": format_ok(tache, pred["sortie"], exemple["entree"]),
221:def _stats(lignes: 
… [984 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '100,260p' tools/r31_baseline.py", "description": "Read baseline prediction and metrics"}`

  ```
return []
    bornes = list(RE_SECTION.finditer(contexte))
    if not bornes:
        return [(None, contexte.strip())]
    sections = []
    for i, m in enumerate(bornes):
        fin = bornes[i + 1].start() if i + 1 < len(bornes) else len(contexte)
        sections.append((int(m.group(1)), contexte[m.end():fin].strip()))
    return sections


def detecter_mode(instruction: str) -> str:
    bas = instruction.lower()
    if "extrais le span exact" in bas:
        return "extraire"
    if bas.startswith("résume le document"):
        return "resumer"
    if "termine ta réponse par" in bas:
        return "repondre"
    if "inconnu" in bas:
        return "refuser"
    return "refuser"


def extraire_cible(instruction: str, question: str) -> str | None:
    for texte in (instruction, question):
        m = RE_MAISON.search(texte)
        if m:
            return m.group(1)
    return None


def reponse_inconnue(mode: str, cible: str | None) -> dict:
    return {"sortie": "inconnu", "citation": "aucune", "section": None,
            "code": None, "entite": cible, "mode": mode, "refus": True}


def predire(entree: str, instruction: str) -> dict:
    mode = detecter_mode(instruction)
  
… [4571 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,pathlib,collections\nfor name in ['train','val','test','controles_negatifs']:\n    rows=[json.loads(l) for l in pathlib.Path(f\"work/r31-jeux-difficiles/{name}.jsonl\").read_text().splitlines() if l.strip()]\n    print(name, 'code_attendu none:',sum(r.get( … [291 caractères tronqués]`

  ```
train code_attendu none: 24 controle types Counter({None: 96})
  sample keys/tache/code: [('repondre', 'NB-156', None), ('resumer', 'NB-156', None), ('extraire', 'NB-156', None), ('refuser', None, None)]
val code_attendu none: 6 controle types Counter({None: 24})
  sample keys/tache/code: [('repondre', 'LG-964', None), ('resumer', 'LG-964', None), ('extraire', 'LG-964', None), ('refuser', None, None)]
test code_attendu none: 6 controle types Counter({None: 24})
  sample keys/tache/code: [('repondre', 'XE-385', None), ('resumer', 'XE-385', None), ('extraire', 'XE-385', None), ('refuser', None, None)]
controles_negatifs code_attendu none: 72 controle types Counter({'closed_book': 36, 'wrong_gist': 36})
  sample keys/tache/code: [('repondre', None, 'XE-385'), ('repondre', None, 'XE-385'), ('repondre', None, 'MA-508'), ('repondre', None, 'MA-508')]
  ```

- **bash** `{"command": "df -h . | tail -1; ls -ld work/r31-sft 2>&1; nproc; free -g | head -2", "description": "Check disk, directory, CPU, memory"}`

  ```
/dev/mapper/system-root   11T  9,2T  1,7T  85% /home/stephane/Data13TB
ls: cannot access 'work/r31-sft': No such file or directory
40
               total        used        free      shared  buff/cache   available
Mem:             125          23           4           8         107         101
  ```

### 🤖 Assistant

⏵ Écriture de l'outil SFT/évaluation R31

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", "content": "#!/usr/bin/env python3\n\"\"\"r31_sft.py — SFT natif et évaluation R31 (jeux bornés / difficiles).\n\nOutil autonome pour entraîner et évaluer un `NativeModel` (ex. q28) sur les\nJSONL R31 (champs `instruct … [23578 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "grep -n 'controles_ok\\|val_rows = _lire\\|def main' tools/r31_sft.py; python3 -m py_compile tools/r31_sft.py && echo OK; wc -l tools/r31_sft.py", "description": "Compile and check key lines"}`

  ```
386:def main(argv: list[str] | None = None) -> int:
437:    val_rows = _lire(a.val) if a.val else None
440:        val_rows = _lire(a.val) if a.val else None
510:        "controles_ok": data["controles"]["controles"]["controle_negatif_ok"],
OK
525 tools/r31_sft.py
  ```

- **bash** `{"command": "sha256sum work/r31-jeux-difficiles/train.jsonl work/r31-jeux-difficiles/val.jsonl work/r31-jeux-difficiles/test.jsonl work/r31-jeux-difficiles/controles_negatifs.jsonl work/r31-jeux-bornes/train.jsonl work/r31-jeux-bornes/val.jsonl work/r31-jeux-bornes/test.jsonl work/r31-jeux-bornes/co … [77 caractères tronqués]`

  ```
af22193ed6e8a3f329368f8795e2adb3b9b40641c5ae0104964c02f25ab8c0ee  work/r31-jeux-difficiles/train.jsonl
9065642babed25274e26809a37cee4d56dc601487fa364f17f116418bf978daf  work/r31-jeux-difficiles/val.jsonl
f28ada236b94a1824a8acc7368cde52872c29e44e6a5adcd4a26b0544d1d11ea  work/r31-jeux-difficiles/test.jsonl
6ced0ab55069fe87eb63df258b35a35bd8f7f2e3ecae6bc12505d9dc61ac5fd7  work/r31-jeux-difficiles/controles_negatifs.jsonl
5dd825ef79f461b44552ece131c83e6618acd226b9f97aed254cbd9827215060  work/r31-jeux-bornes/train.jsonl
174e8d846fc32e3bc436852f48d7987dc28abf279050105387cf0036967e160d  work/r31-jeux-bornes/val.jsonl
6f682cd772a7f672b6322ac63ecdd92f037c66758b67701975e28ab41951e3cb  work/r31-jeux-bornes/test.jsonl
304b58c80f0256de2145e4bb31e7cc34f2133c36bc167184ebd401b46c172967  work/r31-jeux-bornes/controles_negatifs.jsonl
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement et des tests CPU

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-sft/preregistrement.md", "content": "# Pré-enregistrement — SFT natif R31 (jeux bornés et difficiles)\n\nDate : 2026-12-18. Écrit **avant tout run GPU**. Seul un dry-run CPU (2–5 pas,\n2 exemples, et base q28 non entraînée sur 2 … [5818 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-sft/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_sft.py", "content": "\"\"\"Tests CPU rapides de l'outil SFT/évaluation R31 (`tools/r31_sft.py`).\n\nCouvre : format prompt/cible, masque de perte sur la réponse, troncature\nmaxlen, lecture JSONL (`sortie`/`cible`),  … [14758 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_sft.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires CPU de l'outil R31 SFT

- **bash** `{"command": "python3 -m pytest tools/tests/test_r31_sft.py -q 2>&1 | tail -30", "description": "Run R31 SFT tests"}`

  ```
........                                                                 [100%]
=============================== warnings summary ===============================
tools/tests/test_r31_sft.py::TestR31Sft::test_cli_bout_en_bout_petit_modele
  /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py:183: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
  Consider using tensor.detach() first. (Triggered internally at /__w/pytorch/pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:820.)
    pertes.append({"pas": step, "perte": round(float(perte), 6),

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 3.98s
  ```

### 🤖 Assistant

⏵ Correction d'un avertissement et du doublon de lecture

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", "old_string": "            pertes.append({\"pas\": step, \"perte\": round(float(perte), 6),\n                           \"s\": round(time.time() - t0, 3)})\n            print(f\"pas {step}/{pas} · perte {float(perte):. … [329 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", "old_string": "    val_rows = _lire(a.val) if a.val else None\n    train_rows = None if a.eval_seulement else _lire(a.train)\n    if a.eval_seulement:\n        val_rows = _lire(a.val) if a.val else None", "new_string": … [113 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py has been updated successfully.
  ```

- **bash** `{"command": "timeout 60 python3 - <<'EOF'\nimport torch,time\nfrom tools.r31_sft import charger_modele, charger_jsonl, construire_prompt, tronquer_prompt, generer_greedy_lot\nm,cfg=charger_modele('work/nuit-26-11/q28.pt','cpu')\nrows=charger_jsonl('work/r31-jeux-difficiles/test.jsonl')[:2]\nprompts= … [340 caractères tronqués]`

  ```
[2048, 2048]
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", line 214, in generer_greedy_lot
    logits = m(x)["logits"]
             ~^^^
  File "/home/stephane/.local/lib/python3.13/site-packages/torch/nn/modules/module.py", line 1788, in _wrapped_call_impl
    return self._call_impl(*args, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/home/stephane/.local/lib/python3.13/site-packages/torch/nn/modules/module.py", line 1799, in _call_impl
    return forward_call(*args, **kwargs)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py", line 121, in forward
    x = self.embed(ids) + self.pos(torch.arange(s, device=ids.device) + pos_debut)[None]
                          ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/.local/lib/python3.13/site-packages/torch/nn/modules/module.py", line 1788, in _wrapped_call_impl
    return self._call_impl(*args, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/home/stephane/.local/lib/python3.13/site-packages/torch/nn/modules/module.py", line 1799, in _call
… [635 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom tools.r31_sft import charger_modele, charger_jsonl, construire_prompt, tronquer_prompt\nm,cfg=charger_modele('work/nuit-26-11/q28.pt','cpu')\nprint('cfg.max_pos',cfg.max_pos,'m.cfg.max_pos',m.cfg.max_pos, 'pos weight',tuple(m.pos.weight.shape))\nrows=charger_json … [246 caractères tronqués]`

  ```
cfg.max_pos 2048 m.cfg.max_pos 2048 pos weight (2048, 896)
[2048, 2048] max byte 195
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport torch\nfrom tools.r31_sft import charger_modele, charger_jsonl, construire_prompt, tronquer_prompt\nm,cfg=charger_modele('work/nuit-26-11/q28.pt','cpu')\nrows=charger_jsonl('work/r31-jeux-difficiles/test.jsonl')[:2]\nprompts=[tronquer_prompt(construire_prompt(r … [510 caractères tronqués]`

  ```
[2048, 2048] 195
torch.Size([2, 2048]) 10 195 torch.int64
ok torch.Size([2, 2048, 256])
  ```

- **bash** `{"command": "sed -n '196,235p' tools/r31_sft.py; python3 - <<'EOF'\nimport torch\nfrom tools.r31_sft import charger_modele, charger_jsonl, construire_prompt, tronquer_prompt, generer_greedy_lot\nm,cfg=charger_modele('work/nuit-26-11/q28.pt','cpu')\nrows=charger_jsonl('work/r31-jeux-difficiles/test.j … [500 caractères tronqués]`

  ```
dev = next(m.parameters()).device
    max_pos = int(m.cfg.max_pos)
    res: list[dict] = []
    for debut_lot in range(0, len(prompts), lot):
        batch = [p[:max_pos] if len(p) > max_pos else p for p in prompts[debut_lot:debut_lot + lot]]
        seqs = [list(p) or [32] for p in batch]
        debuts = [len(s) for s in seqs]
        finis = [False] * len(seqs)
        arrets = [False] * len(seqs)
        for _ in range(max_octets):
            if all(finis):
                break
            L = max(len(s) for s in seqs)
            x = torch.zeros((len(seqs), L), dtype=torch.long, device=dev)
            for i, s in enumerate(seqs):
                tr = s[-max_pos:]
                x[i, :len(tr)] = torch.tensor(tr, dtype=torch.long, device=dev)
            with torch.no_grad():
                logits = m(x)["logits"]
            for i, s in enumerate(seqs):
                if finis[i]:
                    continue
                n = min(len(s), max_pos)
                nxt = int(logits[i, n - 1].argmax())
                s.append(nxt)
                if nxt == 10:
                    finis[i] = True
                    arrets[i] = True
        for s, d, ar in zip(seqs, debuts
… [578 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du dépassement `max_pos` en génération glissante

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py", "old_string": "            L = max(len(s) for s in seqs)\n            x = torch.zeros((len(seqs), L), dtype=torch.long, device=dev)", "new_string": "            L = min(max(len(s) for s in seqs), max_pos)\n             … [63 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_sft.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_sft.py", "old_string": "        # lot de 2 prompts de même longueur, sortie batchée identique\n        m3 = _ModeleFactice(b\"x\\n\")\n        res3 = rs.generer_greedy_lot(m3, [b\"Q: a\\nR:\", b\"Q: b\\nR:\"], max_oc … [703 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_sft.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_r31_sft.py -q 2>&1 | tail -5", "description": "Re-run R31 SFT tests"}`

  ```
........                                                                 [100%]
8 passed in 4.07s
  ```

- **bash** `{"command": "timeout 120 python3 - <<'EOF'\nimport time\nfrom tools.r31_sft import charger_modele, charger_jsonl, construire_prompt, tronquer_prompt, generer_greedy_lot\nm,cfg=charger_modele('work/nuit-26-11/q28.pt','cpu')\nrows=charger_jsonl('work/r31-jeux-difficiles/test.jsonl')[:2]\nprompts=[tron … [299 caractères tronqués]`

  ```
4 octets batch2 11.6 s [('R �', 4, False), ('«', 4, False)]
  ```

### 🤖 Assistant

⏵ Dry-run CPU réel sur q28 (2 pas, 2 exemples)

- **bash** `{"command": "timeout 300 python3 tools/r31_sft.py --train work/r31-jeux-difficiles/train.jsonl --val work/r31-jeux-difficiles/val.jsonl --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 2 --lot 2 --maxlen 2048 … [201 caractères tronqués]`

  ```
évaluation du checkpoint initial (base non entraînée)...
entraînement: 2 exemples, 2 pas, lot 2, lr 0.0001, maxlen 2048, device cpu
pas 1/2 · perte 3.3165 · 7.5s
pas 2/2 · perte 3.1190 · 14.4s
checkpoint sauvé: work/r31-sft/dry-run-q28.pt
évaluation finale...
{"json": "work/r31-sft/dry-run-q28.json", "sortie": "work/r31-sft/dry-run-q28.pt", "test_exactitude": "0/2", "controles_inconnu": "0/2", "duree_s": 124.779}
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,pathlib\np=pathlib.Path('work/r31-sft/dry-run-q28.json')\ndef bad(x): raise ValueError(x)\nd=json.loads(p.read_text(),parse_constant=bad)\nprint('size',p.stat().st_size,'keys',sorted(d.keys()))\nfor k in ('base_non_entraine','val','test','controles'):\n    … [511 caractères tronqués]`

  ```
size 21475 keys ['base_non_entraine', 'checkpoint', 'comparaison_baseline', 'controles', 'criteres_pre_enregistres', 'date', 'duree_s', 'entrainement', 'format', 'outil', 'parametres', 'schema', 'test', 'val', 'version']
base.test {'ok': 0, 'n': 2, 'taux': 0.0} base.controles {'n': 2, 'inconnu_ok': 0, 'inconnu_taux': 0.0, 'code_cible_emis': 0, 'controle_negatif_ok': False, 'par_type': {'closed_book': {'n': 1, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}, 'wrong_gist': {'n': 1, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}}}
val {'ok': 0, 'n': 2, 'taux': 0.0} {'ok': 0, 'n': 2, 'taux': 0.0}
test {'ok': 0, 'n': 2, 'taux': 0.0} {'ok': 0, 'n': 2, 'taux': 0.0}
controles {'ok': 0, 'n': 2, 'taux': 0.0} {'n': 2, 'inconnu_ok': 0, 'inconnu_taux': 0.0, 'code_cible_emis': 0, 'controle_negatif_ok': False, 'par_type': {'closed_book': {'n': 1, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}, 'wrong_gist': {'n': 1, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}}}
entrainement {'pas': 2, 'lot': 2, 'lr': 0.0001, 'maxlen': 2048, 'seed': 1, 'duree_s': 14.373, 'pertes': [{'pas': 1, 'perte': 3.31653, 's': 7.484}, {'pas': 2, 'perte': 3.118983, 's': 14.372}
… [570 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/r31-sft/; python3 - <<'EOF'\nimport torch\nfrom tools.r31_sft import charger_modele\nm,cfg=charger_modele('work/r31-sft/dry-run-q28.pt','cpu')\nprint('dry-run checkpoint loads', cfg.max_pos, m.nb_parametres())\nEOF", "description": "Verify dry-run checkpoint reload"}`

  ```
total 554508
drwxr-xr-x. 1 stephane stephane        96 18 déc 20:37 .
drwxr-xr-x. 1 stephane stephane      9024 18 déc 20:32 ..
-rw-r--r--. 1 stephane stephane     21475 18 déc 20:37 dry-run-q28.json
-rw-r--r--. 1 stephane stephane 567783317 18 déc 20:36 dry-run-q28.pt
-rw-------. 1 stephane stephane      6027 18 déc 20:32 preregistrement.md
dry-run checkpoint loads 2048 141935400
  ```

- **bash** `{"command": "grep -n '^work\\|work/' .gitignore 2>/dev/null | head; git status --short -- tools/r31_sft.py tools/tests/test_r31_sft.py reports/rapport-r31-sft.md work/r31-sft | head -20", "description": "Check gitignore and our files status"}`

  ```
27:work/
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_r31_sft.py -q 2>&1 | tail -5; python3 -m unittest tools.tests.test_r31_sft -q 2>&1 | tail -4", "description": "Run pytest and unittest suites"}`

  ```
........                                                                 [100%]
8 passed in 3.98s
----------------------------------------------------------------------
Ran 8 tests in 2.032s

OK
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de préparation R31 SFT

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md", "content": "# Rapport — préparation SFT natif R31 (étape 1/1b/difficile)\n\n- **Statut** : outil et pré-enregistrement prêts, **aucun run GPU exécuté**, **aucun chiffre GPU** dans\n  cette fiche. Seul un dry- … [5564 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale des fichiers et de l'état git

- **bash** `{"command": "ls -la tools/r31_sft.py tools/tests/test_r31_sft.py reports/rapport-r31-sft.md work/r31-sft/; git status --short -- tools/r31_sft.py tools/tests/test_r31_sft.py reports/rapport-r31-sft.md work/r31-sft; python3 tools/r31_sft.py --help | head -20", "description": "Verify deliverables and  … [10 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane  5818 18 déc 20:39 reports/rapport-r31-sft.md
-rw-------. 1 stephane stephane 22551 18 déc 20:34 tools/r31_sft.py
-rw-------. 1 stephane stephane 14266 18 déc 20:34 tools/tests/test_r31_sft.py

work/r31-sft/:
total 554508
drwxr-xr-x. 1 stephane stephane        96 18 déc 20:37 .
drwxr-xr-x. 1 stephane stephane      9024 18 déc 20:32 ..
-rw-r--r--. 1 stephane stephane     21475 18 déc 20:37 dry-run-q28.json
-rw-r--r--. 1 stephane stephane 567783317 18 déc 20:36 dry-run-q28.pt
-rw-------. 1 stephane stephane      6027 18 déc 20:32 preregistrement.md
?? reports/rapport-r31-sft.md
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
usage: r31_sft.py [-h] [--train TRAIN] [--val VAL] [--test TEST]
                  [--controles CONTROLES] [--init INIT] [--pas PAS]
                  [--lot LOT] [--lr LR] [--maxlen MAXLEN] [--seed SEED]
                  [--device DEVICE] [--json JSON] [--sortie SORTIE]
                  [--max-octets MAX_OCTETS] [--lot-eval LOT_EVAL]
                  [--limite LIMITE] [--eval-seulement] [--sans-base]
                  [--log-tous LOG_TOUS]

SFT natif + évaluation R31

options:
  -h, --help            show this help message a
… [121 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | grep -E 'r31_sft|r31-sft|r31-jeux-difficiles|r31_jeux|sft_natif|native_model|n1_neural' | head -20", "description": "Check no existing target files modified"}`

  ```
?? reports/rapport-r31-sft.md
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
  ```

### 🤖 Assistant

⏵ Transmission du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R31 SFT prêt (aucun GPU, aucun fichier existant modifié, aucun commit).\nFichiers créés : tools/r31_sft.py ; tools/tests/test_r31_sft.py ; reports/rapport-r31-sft.md ; work/r31-sft/preregistrement.md ; work/r31-sft/dry-run-q28.json (+  … [2139 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final R31 SFT
1. **fait** — Outil `tools/r31_sft.py` créé (format, SFT perte réponse seule, évaluation greedy contrôles/JSON strict) + dry-run CPU q28 2 pas / 2 exemples validé.
2. **fichiers** — `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`, `reports/rapport-r31-sft.md`, `work/r31-sft/preregistrement.md`, `work/r31-sft/dry-run-q28.json` (+ `dry-run-q28.pt`).
3. **mesure** — `python3 tools/r31_sft.py --device cpu --limite 2 --pas 2 --lot 2 --max-octets 8 --lot-eval 2 --json work/r31-sft/dry-run-q28.json --sortie work/r31-sft/dry-run-q28.pt` → exit 0, pertes 3,3165→3,1190, 124,8 s ; pytest `tools/tests/test_r31_sft.py` → 8 passed (3,98 s).
4. **contrôle négatif** — Base q28 non entraînée : test 0/2 exactitude, contrôles `inconnu` 0/2 ; après 2 pas : test 0/2, contrôles `inconnu` 0/2 ; les contrôles échouent dès qu’ils ne renvoient pas exactement `inconnu` ou émettent `code_cible`.
5. **ce qui pourrait le rendre faux** — Troncature tête/queue à 2048 coupe la section du fait sur 46/96 train et 12/24 test ; mémorisation possible sur 96 exemples ; contrôles satisfaits par un `inconnu` réflexe.
6. **limites** — Aucun run GPU ni mesure 800 pas / 24 test / 72 contrôles ; pas de sélection multi-checkpoints ; dry-run limité à 2 pas et 2 exemples.
7. **prochaine action** — Lancer la commande GPU prête : `CUDA_VISIBLE_DEVICES=... ~/gpu-env/bin/python tools/r31_sft.py --train work/r31-jeux-difficiles/train.jsonl --val work/r31-jeux-difficiles/val.jsonl --test work/r31-jeux-difficiles/test.jsonl --controles work/r31-jeux-difficiles/controles_negatifs.jsonl --init work/nuit-26-11/q28.pt --pas 800 --json reports/r31-sft.json --sortie work/r31-sft/q28-r31.pt`.
8. **diff d'état** — Outil SFT/évaluation R31 créé (tools/r31_sft.py), pré-enregistrement work/r31-sft/preregistrement.md, tests CPU 8/8 verts, dry-run CPU q28 2 pas (base 0/2 test, 0/2 inconnu) ; aucun run GPU. Prochaine action : lancer la commande GPU 800 pas et comparer au 6/24.
9. **commit** — aucun.
10. **blocage** — aucun.

