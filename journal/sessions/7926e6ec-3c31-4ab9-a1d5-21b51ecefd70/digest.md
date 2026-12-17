# Session DSH — relecture

- identifiant : `7926e6ec-3c31-4ab9-a1d5-21b51ecefd70`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:27:20
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : première mesure bornée d'un « plongement neuronal N2 » — représenter des faits/requêtes RSN dans l'espace du natif q28 et mesurer une tâche de retrieval, avec contrôles négatifs, pour ouvrir (ou réfuter) la piste N2 neuronale.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py, tools/porte-n2*, tools/rsn_blocs.py, tools/drvm*.py, tools/n1_surface*.py, tools/modele_natif_3niveaux.py, reports/README.md, reports/INDEX.md. Tu peux créer tools/n2_plongement.py, tools/tests/test_n2_plongement.py, work/n2-plongement/, et NOUVEAUX reports/rapport-n2-plongement.md + reports/n2-plongement.json. Ne tue aucun processus ; utilise ~/gpu-env/bin/python pour torch/GPU (un seul GPU à la fois ; les GPU peuvent être occupés par un entraînement en cours, reste léger : inférence seule, pas d'entraînement lourd ; si OOM, attends/essaie l'autre GPU ou réduis le lot). Pas de full pass.

CONTEXTE : le modèle natif à trois niveaux est symbolique en N2 (Noyau/RSNFormel/RSNNatif dans tools/rsn_interface.py) ; le N1 neural q28 est entraîné surface→RSN1 (tools/n1_neural_rsn.py, checkpoints work/n1-neural/ckpt/*.pt, dont q28_nat_grand_continue_mix_16000.pt ; base q28 work/nuit-26-11/q28.pt). Le « plongement en N2 » était la prochaine étape citée : donner une représentation vectorielle aux faits/affirmations pour similarité/retrieval, sans remplacer le noyau. Outils : tools/native_model.py (NativeModel), tools/generer_natif.py (charger), tools/rsn_interface.py, corpus RSN gold/holdout/reel (tools/tests/trois_niveaux/{gold,holdout}.json, work/n1-neural/test_reel_64.jsonl, work/n1-neural/corpus_naturel/test.jsonl).

À FAIRE :
1. Inspecter tools/native_model.py pour connaître la sortie de forward (logits, états cachés ?), la dimension, la fenêtre, le nombre de paramètres, et charger un checkpoint (commencer par q28_nat_grand_continue_mix_16000.pt ou work/nuit-26-11/q28.pt ; GPU si libre, sinon réduire).
2. Définir une tâche de retrieval simple et déterministe sur un jeu de faits/requêtes RSN existant (p.ex. les 36 faits du gold + 29 requêtes, ou les phrases réelles : embed une phrase/forme de fait vs une requête en langage naturel/role+filtres ; mesurer top-1/top-5/MRR sur paires texte→corps ou fait→requête). Construire les embeddings par pooling des états cachés (moyenne des derniers états, ou dernier token ; comparer 2 méthodes simples) ; baseline obligatoire : similarité lexicale/TF-IDF ou sac-de-mots, et contrôle négatif : paires permutées/aléatoires doivent s'effondrer. Ne pas entraîner de gros modèle ; un ridge/probe léger si pertinent, sinon inférence seule.
3. Mesurer sur au moins deux checkpoints ou deux tâches (p.ex. retrieval de faits gold et retrieval texte naturel→RSN) ; rapporter n, top-1, top-5, MRR, hasard, contrôle permuté, et le contraste avec le noyau symbolique / baseline. Si les embeddings q28 ne portent pas le signal, le dire honnêtement (négatif nommé) et proposer la suite (checkpoint/probe, données, entraînement dédié) — pas de conclusion triomphale.
4. Tests purement CPU si possible (test des fonctions de pooling/retrieval sur faux vecteurs) dans tools/tests/test_n2_plongement.py ; vérifier qu'ils passent. Écrire reports/rapport-n2-plongement.md (verdict, dispositif, tableau, contrôles, limites, ce qui pourrait le rendre faux, fichiers/commandes) + reports/n2-plongement.json. Ne touche pas en-cours/roadmap/journal/backlog/README/INDEX.

Livrable final : fichiers créés, tableau chiffré (modèle/méthode/tâche/n/top-1/top-5/MRR/hasard/permuté), tests, limites, recommandation. Sois concis et factuel.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Inspection du modèle natif et des corpus pour cadrer la mesure N2

- **bash** `{"command": "ls tools/ | head -50; echo ---; ls work/n1-neural/ckpt/ 2>/dev/null; echo ---; ls work/nuit-26-11/ 2>/dev/null; echo ---; ls tools/tests/trois_niveaux/ 2>/dev/null; echo ---; ls work/n1-neural/test_reel_64.jsonl work/n1-neural/corpus_naturel/test.jsonl 2>/dev/null", "description": "List … [35 caractères tronqués]`

  ```
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_modele.py
banc_palier1_critere.py
banc_palier1_critere_v3.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
banc_rag_contenu.py
banc_rag.py
banc_semantique.py
banc_trois_mondes.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_preuve.py
bloc_tableaux.py
boucle-cerveau.sh
---
34m_extra_l1_4000.pt
34m_extra_l1_4000.pt.json
34m_grand_l1_4000.pt
34m_grand_l1_4000.pt.json
34m_l1_4000.pt
34m_l1_4000.pt.json
34m_qa_grand_l1_4000.pt
34m_qa_grand_l1_4000.pt.json
34m_riche_l1_4000.pt
34m_riche_l1_4000.pt.j
… [2271 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,200p tools/native_model.py", "description": "Read native_model.py part 1"}`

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
… [7792 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p tools/n1_neural_rsn.py; echo =====; sed -n 1,80p tools/generer_natif.py", "description": "Read n1_neural_rsn and generer_natif headers"}`

  ```
#!/usr/bin/env python3
"""n1_neural_rsn.py — N1 neural : le natif q28 apprend surface → RSN (format compact).

LE BUT. Le modèle natif à trois niveaux utilise le bloc de langue classique en N1. Ici on
prépare le **remplacement neural** : un corpus synthétique de phrases simples, leur RSN
neutre (prédications `role/forme/cible`), et un SFT de `drave-n0` (q28 142 M / 34 M) sur
`Q: phrase\\nR: RSN1|role=forme>cible;...` avec terminateur `\\n`.

CE QUI EST MESURÉ. Le corpus (par gabarit), l'apprentissage (perte), et sur des jeux tenus à
l'écart — aléatoire, lexical (mots jamais vus), gabarit tenu (sans `est_lieu`) — le taux de
sorties parsables, l'exactitude structurelle et le F1 des faits (role, forme, cible), avec la
référence classique et le contrôle q28 de base (sans SFT).

USAGE.
  python3 tools/n1_neural_rsn.py corpus --sortie work/n1-neural/corpus
  python3 tools/n1_neural_rsn.py sft --init work/nuit-26-11/q28.pt --train ... --sortie ...
  python3 tools/n1_neural_rsn.py eval --modele ... --data ... --json ...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import re
import sys
import time

RACINE = pathlib.Path(__fi
… [9474 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des corpus RSN et des checkpoints disponibles

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor p in [\"tools/tests/trois_niveaux/gold.json\",\"tools/tests/trois_niveaux/holdout.json\"]:\n    d=json.load(open(p))\n    print(p, type(d), list(d)[:5] if isinstance(d,dict) else len(d))\n    if isinstance(d,dict):\n        for k,v in list(d.items())[ … [421 caractères tronqués]`

  ```
tools/tests/trois_niveaux/gold.json <class 'dict'> ['schema', 'version', 'date', 'note', 'statements']
  schema <class 'str'> 24
  version <class 'int'> 1
  date <class 'str'> 10
  note <class 'str'> 342
tools/tests/trois_niveaux/holdout.json <class 'dict'> ['schema', 'version', 'date', 'note', 'phrases']
  schema <class 'str'> 27
  version <class 'int'> 1
  date <class 'str'> 10
  note <class 'str'> 138
  ```

- **bash** `{"command": "for f in work/n1-neural/test_reel_64.jsonl work/n1-neural/corpus_naturel/test.jsonl; do echo \"== $f\"; wc -l $f; head -c 1200 $f; echo; done", "description": "Inspect jsonl test corpora"}`

  ```
== work/n1-neural/test_reel_64.jsonl
61 work/n1-neural/test_reel_64.jsonl
{"id": "reel-00", "texte": "Le chat de la voisine qui dort sur le toit se réveille.", "corps": [{"type": "predication", "role": "agent", "forme": "le chat", "cible": "réveille"}, {"type": "predication", "role": "possession", "forme": "de la voisine", "cible": "réveille"}, {"type": "predication", "role": "predicat", "forme": "se réveille", "cible": "voisine"}, {"type": "predication", "role": "qualite", "forme": "qui dort sur le toit", "cible": "voisine"}, {"type": "predication", "role": "qualité", "forme": "qui dort sur le toit se réveille", "cible": "réveille"}], "compact": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille", "template": "reel"}
{"id": "reel-01", "texte": "J'ai vu l'homme avec le télescope.", "corps": [{"type": "predication", "role": "agent", "forme": "j'ai", "cible": "vu"}, {"type": "predication", "role": "attribut", "forme": "avec le télescope", "cible": "vu"}, {"type": "predication", "role": "patient", "forme": "l'homme", "cible": "vu"}], "compact": "RSN1|agent=j'
… [1345 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv 2>/dev/null || echo \"no nvidia-smi\"; echo ---; for f in work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt work/nuit-26-11/q28.pt; do echo \"== $f\"; ls -lh $f; cat ${f}.json 2>/dev/null | hea … [81 caractères tronqués]`

  ```
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 5386 MiB, 16384 MiB, 99 %
1, Quadro RTX 5000, 4309 MiB, 16384 MiB, 99 %
---
== work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
-rw-r--r--. 1 stephane stephane 542M 16 déc 14:08 work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
{
 "sortie": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt",
 "init": "work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt",
 "train": "work/n1-neural/corpus_naturel_grand/train_mix.jsonl",
 "pas": 16000,
 "lot": 4,
 "lr": 5e-05,
 "maxlen": 272,
 "seed": 1,
 "paires": 16000,
 "duree_s": 2255.5,
 "pertes": [
  {
   "pas": 100,
   "perte": 0.2623,
   "s": 14.0
  },
  {
   "pas": 200,
   "perte": 0.3121,
   "s": 28.1
  },
  {
   "pas": 300,
   "perte": 0.1971,
   "s": 41.7
  },
  {
   "pas": 400,
   "perte": 0.3149,
   "s": 55.8
  },
  {
   "pas": 500,
   "perte": 0.0773,
   "s": 69.9
  },
  {
   "pas": 600,
   "perte": 0.1774,
   "s": 83.9
  },
  {
   "pas": 700,
   "perte": 0.257,
   "s": 97.8
  },
  {
   "pas": 800,
   "perte": 0.1964,
   "s": 111.6
  },
  {
   "pas": 900,
   "perte": 
== work/nuit-26-11/q28.pt
-rw-r--r--. 1 stephane stephane 542M 27 
… [788 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"plongement\\|retrieval\\|N2 neuron\" reports/ 2>/dev/null | head -20; echo ---; grep -rn \"n2\" reports/rapport-n1*.md 2>/dev/null | head; echo ---; ls reports/ | grep -i \"n2\\|plong\\|n1\" | head -30", "description": "Search existing reports for N2 embedding references"}`

  ```
reports/archive/rapport-toutes-langues.md
reports/archive/rapport-campagne-benefices.md
reports/toutes-langues/017-17-le-plateau-du-professeur-est-a-la-couche.md
reports/toutes-langues/070-70-ou-entre-la-langue-dans-lentree-du-profe.md
reports/campagne-benefices/032-29-la-memoire-qui-sert-retrieval-injection.md
reports/pensee-multilingue.json
reports/alignement-3b.json
reports/alignement-7b.json
reports/composition-multilingue.json
reports/composition-verne.json
reports/composition-verne-7b.json
reports/pas-de-pensee.json
reports/pas-de-pensee-7b.json
reports/pas-de-pensee-contracte-3b.json
reports/pas-de-pensee-contracte-7b.json
reports/pas-de-pensee-mlp-18.json
reports/pas-de-pensee-mlp-6.json
reports/composition-verne-14b.json
reports/pas-de-pensee-14b.json
reports/pas-de-pensee-recurrent.json
---
reports/rapport-n1-neural.md:26:  `work/n2ac/mix1024-60k.pt`), lot 4, maxlen 224, AdamW, 0,4–0,9 h par run sur 2× RTX 5000.
---
banc-modele-dur-Qwen2.5-0.5B-Q8_0.json
banc-modele-dur-qwen2.5-3b-instruct-q4_k_m.json
banc-modele-dur-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json
banc-modele-Qwen2.5-0.5B-Q8_0.json
banc-modele-qwen2.5-3b-instruct-q4_k_m.json
banc-modele-qwen2.5-7b-instruct
… [521 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration des faits gold et requêtes ; vérification des interfaces RSN

- **bash** `{"command": "python3 - <<'EOF'\nimport json\ng=json.load(open(\"tools/tests/trois_niveaux/gold.json\"))\nprint(\"note:\", g[\"note\"]); print(\"n statements:\", len(g[\"statements\"]))\nfor s in g[\"statements\"][:5]: print(json.dumps(s,ensure_ascii=False))\nh=json.load(open(\"tools/tests/trois_nive … [253 caractères tronqués]`

  ```
note: Gold du modèle natif à trois niveaux : 10 phrases (30 faits), 24 requêtes RSN, 24 questions naturelles (surface→requête RSN). Aucune requête ne lit la surface. Construit le 15/12 ; étendu une fois (10 phrases / 24 requêtes / 24 questions). 2 phrases chaînées (toit→maison→colline) et 5 requêtes dont 4 multi-sauts (profondeur 2/3, degré min).
n statements: 12
{"id": "s0", "texte": "Le chat dort.", "variantes": ["le chat dort", "Le chat dort !", "Le  chat  dort."], "predications": [["agent", "le chat", "dort"], ["predicat", "dort", "chat"]]}
{"id": "s1", "texte": "Le chat dort sur le toit.", "variantes": ["le chat dort sur le toit", "Le chat dort sur le toit !"], "predications": [["agent", "le chat", "dort"], ["predicat", "dort", "chat"], ["lieu", "sur le toit", "dort"]]}
{"id": "s2", "texte": "Le chien mange la souris.", "variantes": ["le chien mange la souris", "Le chien mange la souris !"], "predications": [["agent", "le chien", "mange"], ["predicat", "mange", "chien"], ["patient", "la souris", "chien"]]}
{"id": "s3", "texte": "La fille mange une pomme.", "variantes": ["la fille mange une pomme", "La fille mange une pomme !"], "predications": [["agent", "la fille", "mange"], 
… [578 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"class \\|def \" tools/rsn_interface.py | head -80; echo ---; sed -n 1,80p reports/rapport-n1-neural.md", "description": "Inspect rsn_interface and n1-neural report"}`

  ```
28:def _canon(objet: Any) -> str:
32:def _id_de(corps: Any) -> str:
37:def _valide_corps(corps: Any) -> None:
56:def _valide_contexte(contexte: Any) -> dict:
90:class RSN(Protocol):
93:    def assert_(self, affirmation: dict) -> str: ...
94:    def query(self, terme: dict | str) -> dict: ...
95:    def promote(self, id_: str, preuve: dict | None = None) -> str: ...
96:    def explain(self, id_: str) -> dict: ...
97:    def context(self, id_: str) -> dict: ...
100:class RSNBase:
103:    def __init__(self) -> None:
107:    def assert_(self, affirmation: dict) -> str:
129:    def query(self, terme: dict | str) -> dict:
141:    def promote(self, id_: str, preuve: dict | None = None) -> str:
152:    def explain(self, id_: str) -> dict:
159:    def context(self, id_: str) -> dict:
164:    def _statut(self, a: dict) -> str:
168:    def occurrences(self, id_: str) -> list[dict]:
178:class RSNFlou(RSNBase):
185:    def compose(self, regles: list[dict], faits: list[str]) -> list[dict]:
207:class RSNProvenance(RSNBase):
213:    def explain(self, id_: str) -> dict:
228:class Noyau:
239:    def __init__(self) -> None:
243:    def asserer(self, corps: dict) -> str:
250:    def ajouter_axiome(sel
… [7349 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"req\\|requete\\|requête\\|gold\\|holdout\\|def charger\\|eval\" tools/n1_neural_rsn.py | head -60; echo ---; grep -rn \"requete\\|requête\\|gold\" tools/tests/test_trois_niveaux*.py tools/*.py 2>/dev/null | grep -i \"gold\\|holdout\" | head -20", "description": "Find how gold/ … [26 caractères tronqués]`

  ```
17:  python3 tools/n1_neural_rsn.py eval --modele ... --data ... --json ...
39:          "le directeur", "la vache", "la souris", "la chèvre", "le fermier", "le cheval",
45:          "le pirate", "la sorcière", "le dragon", "le chevalier", "la princesse", "le prince",
101:              "Le petit oiseau", "Le bon boulanger", "La jeune fille", "Le grand cheval",
385:    """Les 61 phrases réelles (gold-analyseur + 5 EN) : jamais dans l'entraînement."""
387:    g = RACINE / "tools/structures/donnees/gold-analyseur.json"
388:    v2 = RACINE / "tools/tests/linguistique/gold_restitution_v2.json"
470:            "exclusion": "les 61 phrases réelles (gold-analyseur + 5 EN) sont exclues du train",
477:    """Corpus réel : phrases des golds réels (gold_reel, gold_gele, gold_json), hors les
484:        RACINE / "tools/tests/linguistique/gold_reel.json",
485:        RACINE / "tools/tests/linguistique/gold_gele.json",
486:        RACINE / "tools/tests/linguistique/gold.json",
510:                           "template": "reel_gold", "split": "train", "longueur": L,
527:# --------------------------------------------------------------------------- SFT / eval
540:        eval_tous: int = 0, val: str 
… [4775 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Détail complet du gold RSN (phrases, requêtes, questions)

- **bash** `{"command": "python3 - <<'EOF'\nimport json\ng=json.load(open(\"tools/tests/trois_niveaux/gold.json\"))\nprint(\"KEYS:\", list(g.keys()))\nfor k,v in g.items():\n    if k==\"statements\": continue\n    print(\"\\n==\",k, type(v), len(v) if hasattr(v,'__len__') else v)\n    print(json.dumps(v,ensure_ … [176 caractères tronqués]`

  ```
KEYS: ['schema', 'version', 'date', 'note', 'statements', 'queries', 'controles', 'questions']

== schema <class 'str'> 24
"drave.trois-niveaux.gold"

== version <class 'int'> 1
1

== date <class 'str'> 10
"2026-12-15"

== note <class 'str'> 342
"Gold du modèle natif à trois niveaux : 10 phrases (30 faits), 24 requêtes RSN, 24 questions naturelles (surface→requête RSN). Aucune requête ne lit la surface. Construit le 15/12 ; étendu une fois (10 phrases / 24 requêtes / 24 questions). 2 phrases chaînées (toit→maison→colline) et 5 requêtes dont 4 multi-sauts (profondeur 2/3, degré min)."

== queries <class 'list'> 29
[{"id": "q01", "requete": {"demande": "agent", "filtres": {"predicat": "dort"}}, "attendu": "le chat"}, {"id": "q02", "requete": {"demande": "lieu", "filtres": {"predicat": "dort", "agent": "le chat"}}, "attendu": "sur le toit"}, {"id": "q03", "requete": {"demande": "predicat", "filtres": {"agent": "le chat"}}, "attendu": "dort"}, {"id": "q04", "requete": {"demande": "patient", "filtres": {"agent": "le chien"}}, "attendu": "la souris"}, {"id": "q05", "requete": {"demande": "patient", "filtres": {"agent": "la fille"}}, "attendu": "une pomme"}, {"id": "q06", "requete": {"dem
… [8864 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nh=json.load(open(\"tools/tests/trois_niveaux/holdout.json\"))\nprint(\"KEYS:\", list(h.keys()))\nfor k,v in h.items():\n    if k==\"phrases\": continue\n    print(\"\\n==\",k, type(v), len(v) if hasattr(v,'__len__') else v)\n    print(json.dumps(v,ensure_ … [179 caractères tronqués]`

  ```
KEYS: ['schema', 'version', 'date', 'note', 'phrases', 'questions', 'notes', 'chaines']

== schema <class 'str'> 27
"drave.trois-niveaux.holdout"

== version <class 'int'> 1
1

== date <class 'str'> 10
"2026-12-15"

== note <class 'str'> 138
"Validation hors gold, écrite après le banc : 5 phrases et 10 questions nouvelles (aucune phrase du gold). Même API N1/N2/N3, sans réglage."

== questions <class 'list'> 20
[{"texte": "Qui regarde le chien ?", "attendu": "le fermier"}, {"texte": "Que regarde le fermier ?", "attendu": "le chien"}, {"texte": "Que mange la souris ?", "attendu": "le fromage"}, {"texte": "Qui mange le fromage ?", "attendu": "la souris"}, {"texte": "Qui joue un morceau ?", "attendu": "le musicien"}, {"texte": "Que lit le directeur ?", "attendu": "la lettre"}, {"texte": "Qui lit la lettre ?", "attendu": "le directeur"}, {"texte": "Que mange la chèvre ?", "attendu": "l'herbe"}, {"texte": "Que mange la vache ?", "attendu": "l'herbe"}, {"texte": "Qui dort ?", "attendu": null}, {"texte": "Que mange la vache ?", "attendu": "l'herbe"}, {"texte": "Que fait la vache ?", "attendu": "mange"}, {"texte": "Qui regarde la mer ?", "attendu": "le pêcheur"}, {"texte": "Que regarde le 
… [1350 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 560,720p tools/n1_neural_rsn.py", "description": "Read loading and eval code in n1_neural_rsn"}`

  ```
logits = m(x)["logits"]
        perte = F.cross_entropy(logits.reshape(-1, 256), y.reshape(-1), ignore_index=-100)
        opt.zero_grad(); perte.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        if pas_ % 100 == 0:
            pertes.append({"pas": pas_, "perte": round(float(perte), 4),
                           "s": round(time.time() - t0, 1)})
            print(f"pas {pas_} · perte {float(perte):.4f} · {time.time()-t0:.0f}s", flush=True)
        if eval_tous and val and pas_ % eval_tous == 0:
            m.eval(); res = evaluer_modele(m, val, device=device, limite=100)
            print(f"  eval val pas {pas_}: exact {res['exact']}/{res['n']} parse {res['parse']}/{res['n']}", flush=True)
    m.eval()
    torch.save({"config": cfg.__dict__, "state": m.state_dict()}, sortie)
    meta = {"sortie": sortie, "init": init, "train": train, "pas": pas, "lot": lot,
            "lr": lr, "maxlen": maxlen, "seed": seed, "paires": len(data),
            "duree_s": round(time.time() - t0, 1), "pertes": pertes}
    pathlib.Path(str(sortie) + ".json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


d
… [6455 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la configuration q28, des paramètres et de la mémoire GPU

- **bash** `{"command": "~/gpu-env/bin/python - <<'EOF'\nimport torch, json\nfor p in [\"work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt\",\"work/nuit-26-11/q28.pt\"]:\n    ck=torch.load(p, map_location=\"cpu\", weights_only=False)\n    print(\"==\",p)\n    print(\"keys:\", list(ck.keys()))\n    print(\ … [357 caractères tronqués]`

  ```
== work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
keys: ['config', 'state']
config: {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 896, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
n tensors: 127 nb params: 141935400
  head_rsn.weight (120, 896)
  head_byte.weight (256, 896)
  embed.weight (256, 896)
  thought.weight (896, 896)
== work/nuit-26-11/q28.pt
keys: ['config', 'state', 'pas_cumules']
config: {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'n_heads': 4, 'expert_hidden': 896, 'n_experts': 8, 'top_k': 2, 'kwta': 0.25, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'early_blocks': (1, 3, 5), 'rsn_dim': 120}
n tensors: 127 nb params: 141935400
  head_rsn.weight (120, 896)
  head_byte.weight (256, 896)
  embed.weight (256, 896)
  thought.weight (896, 896)
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nh=json.load(open(\"tools/tests/trois_niveaux/holdout.json\"))\nprint(json.dumps(h[\"chaines\"],ensure_ascii=False,indent=1))\ng=json.load(open(\"tools/tests/trois_niveaux/gold.json\"))\nfor q in g[\"queries\"][23:]: print(q)\nEOF\necho ---\npython3 - <<'E … [744 caractères tronqués]`

  ```
{
 "phrases": [
  "La souris est sur la table.",
  "La table est sur le tapis."
 ],
 "requetes": [
  {
   "requete": {
    "demande": "lieu",
    "filtres": {
     "agent": "la table"
    }
   },
   "attendu": "sur le tapis"
  },
  {
   "requete": {
    "demande": "lieu",
    "filtres": {
     "agent": "la souris"
    },
    "profondeur": 2
   },
   "attendu": "sur le tapis"
  },
  {
   "requete": {
    "demande": "lieu",
    "filtres": {
     "agent": "la souris"
    },
    "profondeur": 3
   },
   "attendu": null
  }
 ]
}
{'id': 'q24', 'requete': {'demande': 'agent', 'filtres': {'predicat': 'danse'}}, 'attendu': None}
{'id': 'q25', 'requete': {'demande': 'lieu', 'filtres': {'agent': 'le toit'}}, 'attendu': 'sur la maison'}
{'id': 'q26', 'requete': {'demande': 'lieu', 'filtres': {'agent': 'le toit'}, 'profondeur': 2}, 'attendu': 'sur la colline'}
{'id': 'q27', 'requete': {'demande': 'lieu', 'filtres': {'agent': 'le chat'}, 'profondeur': 2}, 'attendu': 'sur la maison'}
{'id': 'q28', 'requete': {'demande': 'lieu', 'filtres': {'agent': 'le chat'}, 'profondeur': 3}, 'attendu': 'sur la colline'}
{'id': 'q29', 'requete': {'demande': 'lieu', 'filtres': {'agent': 'le chat'}, 'profondeur':
… [285 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"N2.*plong\\|plongement\" docs/theorie/*.md docs/pilotage/en-cours.md 2>/dev/null | head -20", "description": "Find N2 embedding references in docs"}`

  ```
docs/theorie/rsn-3-niveaux.md:104:composition plus riches que min/max ; un plongement neural en N2 ; un gold plus large que
docs/theorie/rsn-interface.md:112:le noyau, et un plongement neural en N2.
  ```

### 🤖 Assistant

⏵ Recherche du code d'évaluation gold et des corpus pour définir la tâche

- **bash** `{"command": "ls tools/tests/ | grep -i \"trois\\|n2\\|n1\" | head -20; echo ---; grep -rln \"trois_niveaux/gold.json\" tools/ | head", "description": "Locate gold evaluation test scripts"}`

  ```
test_n1_neural_adapter.py
test_n1_neural_decode.py
test_n1_neural_naturel.py
test_n1_neural_rsn.py
test_n1_surface_neutre.py
test_n1_surface.py
test_porte_n2.py
trois_niveaux
---
tools/__pycache__/modele_natif_3niveaux.cpython-313.pyc
tools/tests/test_modele_natif_3_niveaux_holdout.py
tools/modele_natif_3niveaux.py
  ```

- **bash** `{"command": "grep -rn \"gold.json\" tools/*.py tools/tests/*.py 2>/dev/null | head -20", "description": "Find scripts reading gold.json"}`

  ```
tools/banc_perplexite_gold.py:16:      --sortie reports/banc-perplexite-gold.json
tools/banc_perplexite_gold.py:62:    ap.add_argument("--sortie", default="reports/banc-perplexite-gold.json")
tools/drave.py:747:GOLD_VIVANT = ("gold.json", "gold_reel.json", "gold_synthetique.json")
tools/modele_natif_3niveaux.py:45:GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
tools/modele_natif_3niveaux.py:848:            "gold": "tools/tests/trois_niveaux/gold.json",
tools/n1_neural_rsn.py:477:    """Corpus réel : phrases des golds réels (gold_reel, gold_gele, gold_json), hors les
tools/n1_neural_rsn.py:486:        RACINE / "tools/tests/linguistique/gold.json",
tools/verifier_faq.py:243:    gold = _lire("tools/tests/linguistique/gold.json")["phrases"]
tools/verifier_faq.py:395:    golds = ["gold.json", "gold_gele.json", "gold_reel.json", "gold_synthetique.json"]
tools/tests/test_empaquetage.py:90:        for nom in ("gold.json", "gold_gele.json", "gold_reel.json",
tools/tests/test_modele_natif_3_niveaux_holdout.py:20:    gold = json.loads((RACINE / "tools/tests/trois_niveaux/gold.json").read_text(encoding="utf-8"))
  ```

- **bash** `{"command": "grep -n \"def \\|GOLD\\|requete\\|gold\" tools/modele_natif_3niveaux.py | head -120", "description": "Inspect modele_natif_3niveaux functions"}`

  ```
16:contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
45:GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
51:def normaliser(texte: str) -> str:
58:def empreinte(obj) -> str:
71:    def __init__(self) -> None:
74:    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
104:    def decoder(self, corps_list: list[dict]) -> str:
116:    def lire_canonique(self, surface: str) -> list[dict]:
133:    def empreinte(self, preds: list[dict]) -> str:
137:    def requete_texte(self, texte: str) -> dict:
202:    def __init__(self, rsn) -> None:
205:    def _sans_surface(self, ctx: dict | None) -> dict:
208:    def assert_(self, affirmation):
213:    def query(self, terme):
217:    def context(self, id_):
220:    def explain(self, id_):
226:    def promote(self, id_, preuve=None):
233:    def __init__(self) -> None:
238:    def asserer_predications(self, preds: list[dict]) -> list[str]:
256:    def vue_sans_surface(self) -> VueSansSurface:
259:    def corps_par_source(self, source_id: str) -> list[dict]:
262:    def verifier_noyau(self) -> dict:
372:    def composer_flou(self, mode: str = "et") -> float:
388:    def __init__(se
… [5873 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,80p tools/tests/test_modele_natif_3_niveaux_holdout.py; echo =====; grep -n \"class N2RSN\\|class N3Pensee\" -A 60 tools/modele_natif_3niveaux.py | head -120", "description": "Read holdout test and N2/N3 classes"}`

  ```
#!/usr/bin/env python3
"""test_modele_natif_3_niveaux_holdout.py — validation hors gold du modèle à trois niveaux.

10 phrases, 20 questions et une chaîne de 2 pas écrites APRÈS le banc, sans réglage : la
surface passe par N1 (`requete_texte`), les phrases par N1/N2, la réponse par N3 seule ; une
question sans réponse doit rendre `inconnu`.
"""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import ModeleNatif3Niveaux  # noqa: E402


def main():
    hold = json.loads((RACINE / "tools/tests/trois_niveaux/holdout.json").read_text(encoding="utf-8"))
    gold = json.loads((RACINE / "tools/tests/trois_niveaux/gold.json").read_text(encoding="utf-8"))
    textes_gold = {s["texte"] for s in gold["statements"]}
    toutes = list(hold["phrases"]) + list(hold.get("chaines", {}).get("phrases", []))
    assert not (set(toutes) & textes_gold), "la validation hors gold recoupe le gold"
    m = ModeleNatif3Niveaux()
    for i, p in enumerate(hold["phrases"]):
        m.ingerer(p, f"h{i}")
    ok = 0
    for q in hold["questions"]:
        r = m.repondre(m.n1.requete_texte(q["texte"]))
    
… [7224 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des doublons et benchmark léger d'inférence GPU

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nfor path in [\"work/n1-neural/test_reel_64.jsonl\",\"work/n1-neural/corpus_naturel/test.jsonl\"]:\n    rows=[json.loads(l) for l in open(path)]\n    print(path, len(rows), \"unique textes\", len(set(r[\"texte\"] for r in rows)), \"unique comp … [2104 caractères tronqués]`

  ```
work/n1-neural/test_reel_64.jsonl 61 unique textes 61 unique compact 61
 dups compact: 0
work/n1-neural/corpus_naturel/test.jsonl 300 unique textes 300 unique compact 300
 dups compact: 0
gold unique faits: 34 total: 36
non-null queries: 25
questions non-null: 21 of 24
cuda available True n 2
0 Quadro RTX 5000 free/total MB 10421 15925
1 Quadro RTX 5000 free/total MB 11501 15927
load s 1.58
forward batch8x180 s 0.32
2nd s 0.01
thought shape (8, 180, 896) rsn (8, 180, 120)
  ```

### 🤖 Assistant

⏵ Vérification de l'environnement Python et de la pertinence des questions gold

- **bash** `{"command": "python3 -c \"import sys; print(sys.version); \ntry:\n import numpy; print('numpy', numpy.__version__)\nexcept Exception as e: print('no numpy', e)\ntry:\n import torch; print('torch', torch.__version__)\nexcept Exception as e: print('no torch', e)\ntry:\n import sklearn; print('sklearn' … [383 caractères tronqués]`

  ```
3.13.18 (main, Nov 23 2026, 21:57:18) [GCC]
numpy 2.5.3
no torch No module named 'torch'
no sklearn No module named 'sklearn'
---
3.13.18 (main, Nov 23 2026, 21:57:18) [GCC]
torch 2.11.0+cu130 numpy 2.4.4
no sklearn No module named 'sklearn'
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, unicodedata\ng=json.load(open(\"tools/tests/trois_niveaux/gold.json\"))\nfaits=sorted({tuple(p) for s in g[\"statements\"] for p in s[\"predications\"]})\ndef norm(x): return \" \".join(unicodedata.normalize(\"NFKD\",x).encode(\"ascii\",\"ignore\").decode … [683 caractères tronqués]`

  ```
qn01 Qui dort ? dem agent ans le chat rel 1 
qn02 Qui dort sur le toit ? dem agent ans le chat rel 1 
qn03 Qui mange la souris ? dem agent ans le chien rel 1 
qn04 Qui mange une pomme ? dem agent ans la fille rel 1 
qn05 Où dort le chat ? dem lieu ans sur le toit rel 1 
qn06 Où part le train ? dem lieu ans à 14 h rel 1 
qn07 Où le chat dort ? dem lieu ans sur le toit rel 1 
qn08 Que fait le chat ? dem predicat ans dort rel 1 
qn09 Que mange le chien ? dem patient ans la souris rel 1 
qn10 Que mange la fille ? dem patient ans une pomme rel 1 
qn13 Qui lit un livre ? dem agent ans le garçon rel 1 
qn14 Qui lit le livre ? dem agent ans le professeur rel 1 
qn15 Que fait le boulanger ? dem predicat ans vend rel 1 
qn16 Que vend le boulanger ? dem patient ans le pain rel 1 
qn17 Qui vend le pain ? dem agent ans le boulanger rel 1 
qn18 Que mange le renard ? dem patient ans la poule rel 1 
qn19 Qui mange la poule ? dem agent ans le renard rel 1 
qn20 Que fait la femme ? dem predicat ans regarde rel 1 
qn21 Qui regarde le chat ? dem agent ans la femme rel 1 
qn22 Que regarde la femme ? dem patient ans le chat rel 1 
qn23 Que fait le garçon ? dem predicat ans lit rel 2 [('predicat', 'lit',
… [269 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du style des tests et du format de fiche résultats

- **bash** `{"command": "sed -n 1,100p tools/tests/test_n1_neural_rsn.py; echo =====; sed -n 1,80p tools/tests/test_n1_neural_decode.py", "description": "Read existing n1 neural tests"}`

  ```
#!/usr/bin/env python3
"""test_n1_neural_rsn.py — le format compact RSN1, le corpus et ses contrôles (sans torch)."""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser  # noqa: E402
from tools.n1_neural_rsn import (construire_corpus, construire_qa, lire_compact,  # noqa: E402
                                 rendre_compact, question_depuis_corps, _split_vocab,
                                 ROLES_ATTENDUS)


def test_compact():
    n1 = N1Surface()
    for s in ("Le chat dort sur le toit.", "Le chien mange la souris.", "Le toit est sur la maison."):
        corps = [o["corps"] for o in n1.encoder_texte(s, "t")]
        compact = rendre_compact(corps)
        assert compact.startswith("RSN1|")
        relu = lire_compact(compact)
        assert relu == sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"]))
    for mauvais in ("", "RSN1|", "RSN1|agent=chat", "agent=chat>dort", "RSN1|agent=>dort"):
        try:
            lire_compact(mauvais)
        except RefusSurface:
            pass
        else:
            raise Ass
… [5898 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p docs/methode/resultats.md", "description": "Read results documentation format"}`

  ```
# Ce qu'un résultat doit porter

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
> résultats, ou un message de commit.

## Les cinq pièces d'un résultat

1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
   [porte](../theorie/glossaire/entrees/porte.md)) ;
2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
   mesure pas ;
3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
   quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
   grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire comme **technique**), quels réglages (prompt, gabarit, longueur de
   sortie, graine) ;
4. **Le [contrôle négatif](../theorie/glossaire/entrees/controle-negatif.md)
… [2500 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/ | head -30; ls reports/rapport-n1-neural*; head -c 1200 reports/n1-neural.json", "description": "Inspect work dirs and n1 JSON format"}`

  ```
total 7104
drwxr-xr-x. 1 stephane stephane    7762 17 déc 09:22 .
drwxr-xr-x. 1 stephane stephane     786 17 déc 08:50 ..
drwxr-xr-x. 1 stephane stephane     242 23 nov 11:35 agent-local
-rw-r--r--. 1 stephane stephane    1040 15 nov 03:23 atomes_cohortes.py
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_portes.sh
-rw-r--r--. 1 stephane stephane    2748  1 déc 15:31 banc-contenu-run1.log
-rw-r--r--. 1 stephane stephane    2736  1 déc 15:35 banc-contenu-run3b.log
-rw-r--r--. 1 stephane stephane    2815  1 déc 15:41 banc-contenu-run3c.log
-rw-r--r--. 1 stephane stephane    2797  1 déc 15:33 banc-contenu-run3.log
-rw-r--r--. 1 stephane stephane   46857  1 déc 15:25 banc-contenu-verif.json
drwxr-xr-x. 1 stephane stephane     562 16 déc 00:36 banc-performance
-rw-r--r--. 1 stephane stephane 1949730 30 nov 12:54 bge-m3-build.log
-rw-r--r--. 1 stephane stephane  132235 30 nov 12:52 bge-m3.log
-rw-r--r--. 1 stephane stephane    1399 30 nov 12:56 bge-test.log
-rw-------. 1 stephane stephane    4179 14 déc 03:03 bilan-nuit-1213.md
drwxr-xr-x. 1 stephane stephane     362 16 nov 03:27 chantier
drwxr-xr-x. 1 stephane stephane    1198 14 déc 04:50 chrono-couches
drwxr-xr-x. 1 steph
… [2151 caractères tronqués]
  ```

- **bash** `{"command": "tail -40 tools/tests/test_n1_neural_rsn.py; echo ---; tail -30 tools/tests/test_n1_neural_naturel.py; echo ---; grep -rn \"test_n1_neural_rsn\" tools/ docs/ 2>/dev/null | head", "description": "Check test entrypoint conventions"}`

  ```
root = pathlib.Path(d)
        for nom in ("train", "val", "test", "test_udhr"):
            lignes = [json.loads(l) for l in (root / f"{nom}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            assert lignes, nom
            for r in lignes:
                assert lire_compact(r["compact"]) == r["corps"], r["id"]
                assert r["longueur"] <= 256, r["longueur"]
                assert r["texte"].strip().lower() not in exclus
        assert meta["stats"]["train"]["n"] == 3
    print("OK naturel : exclusion 61 phrases, 4 jeux, format et longueur")


def test_reel():
    import tempfile
    from tools.n1_neural_rsn import construire_corpus_reel, _jeu_reel_exclu
    exclus = _jeu_reel_exclu()
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus_reel(d)
        assert meta["n"] >= 100, meta["n"]
        lignes = [json.loads(l) for l in (pathlib.Path(d) / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        assert len(lignes) == meta["n"]
        for r in lignes:
            assert lire_compact(r["compact"]) == r["corps"], r["id"]
            assert r["longueur"] <= 256
            assert r["texte"].strip()
… [2102 caractères tronqués]
  ```

- **bash** `{"command": "head -c 2000 reports/n1-neural-naturel.json; echo; ls -lh reports/rapport-n1-neural-naturel.md; sed -n 1,50p reports/rapport-n1-neural-naturel.md", "description": "Inspect natural corpus report and JSON"}`

  ```
{
 "schema": "drave.n1-neural-naturel",
 "version": 1,
 "date": "2026-12-16",
 "ligne": "N — N1 neural sur texte naturel (corpus littéraire + golds réels)",
 "corpus": {
  "corpus_naturel": {
   "schema": "drave.n1-neural.corpus-naturel",
   "version": 1,
   "date": "2026-12-16",
   "seed": 7,
   "quotas": {
    "train": 4000,
    "val": 300,
    "test": 300,
    "test_udhr": 80
   },
   "stats": {
    "train": {
     "n": 4000,
     "essais": 7589,
     "refus": 128,
     "trop_long": 3461,
     "interdits": 0,
     "exclus_reel": 0,
     "source": "data/corpus_litt_propre/train.txt"
    },
    "val": {
     "n": 300,
     "essais": 570,
     "refus": 9,
     "trop_long": 261,
     "interdits": 0,
     "exclus_reel": 0,
     "source": "data/corpus_litt_propre/val.txt"
    },
    "test": {
     "n": 300,
     "essais": 616,
     "refus": 10,
     "trop_long": 306,
     "interdits": 0,
     "exclus_reel": 0,
     "source": "data/corpus_litt_propre/test.txt"
    },
    "test_udhr": {
     "n": 7,
     "essais": 60,
     "refus": 0,
     "trop_long": 53,
     "interdits": 0,
     "exclus_reel": 0,
     "source": "data/udhr/_fra.txt"
    }
   },
   "format": "Q: phrase\nR: RSN1|role=fo
… [5039 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du troisième checkpoint et du corpus q28_grand_lr5e5

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor f in [\"work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt.json\",\"work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json\"]:\n    d=json.load(open(f))\n    print(\"==\",f)\n    for k in [\"sortie\",\"init\",\"train\",\"pas\",\"lr\",\"duree_s\"]: pri … [161 caractères tronqués]`

  ```
== work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt.json
  sortie work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt
  init work/nuit-26-11/q28.pt
  train work/n1-neural/corpus_grand/train.jsonl
  pas 16000
  lr 5e-05
  duree_s 1871.4
== work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json
  sortie work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
  init work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt
  train work/n1-neural/corpus_naturel_grand/train_mix.jsonl
  pas 16000
  lr 5e-05
  duree_s 2255.5
work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt
work/nuit-26-11/q28.pt
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de plongement N2 (pooling, TF-IDF, métriques, CLI)

- **bash** `{"command": "mkdir -p work/n2-plongement && ls -d work/n2-plongement tools/n2_plongement.py 2>/dev/null; echo ok", "description": "Create work output directory"}`

  ```
work/n2-plongement
ok
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py", "content": "#!/usr/bin/env python3\n\"\"\"n2_plongement.py — première mesure bornée d'un plongement neuronal N2.\n\nLE BUT. Donner une représentation vectorielle aux faits/requêtes RSN dans l'espace du modèle\nna … [26322 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Écriture des tests CPU (pooling, retrieval, contrôles, corpus)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n2_plongement.py — fonctions pures du plongement N2 (sans torch, CPU uniquement).\"\"\"\nimport itertools\nimport math\nimport pathlib\nimport sys\n\nRACI … [7609 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests CPU du plongement N2

- **bash** `{"command": "python3 tools/tests/test_n2_plongement.py", "description": "Run N2 embedding CPU tests"}`

  ```
OK sérialisation : faits, faits triés, requête canonique, normalisation
OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2
OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5
OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe
OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation
OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets
N2 plongement : 6/6 tests (sans torch, CPU)
  ```

### 🤖 Assistant

⏵ Nettoyage mineur puis lancement de la mesure GPU sur 3 checkpoints

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py", "old_string": "import hashlib\nimport itertools\nimport json", "new_string": "import hashlib\nimport json"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py", "old_string": "    for mauvais in ({\"methode\": \"max\"}, {\"methode\": \"dernier\"}, {\"methode\": \"moyenne\"}):\n        try:\n            if mauvais[\"methode\"] == \"max\":\n                poole … [756 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n2_plongement.py && ~/gpu-env/bin/python tools/n2_plongement.py eval --device cuda:1 --json reports/n2-plongement.json 2>&1 | tee work/n2-plongement/eval.log", "description": "Run tests then N2 retrieval evaluation on GPU", "timeoutMs": 600000}`

  ```
OK sérialisation : faits, faits triés, requête canonique, normalisation
OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2
OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5
OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe
OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation
OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets
N2 plongement : 6/6 tests (sans torch, CPU)
écrit /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-plongement.json en 50.6 s
  TF-IDF  gold_requete_rsn_fait    n= 25 top1=0.080 top5=0.600 MRR=0.346
  TF-IDF  gold_question_fait       n= 21 top1=0.000 top5=0.857 MRR=0.309
  TF-IDF  reel61_texte_rsn         n= 61 top1=0.984 top5=1.000 MRR=0.992
  TF-IDF  naturel300_texte_rsn     n=300 top1=1.000 top5=1.000 MRR=1.000
  q28_base         gold_requete_rsn_fait    dernier top1=0.280 top5=0.800 MRR=0.506
  q28_base         gold_requete_rsn_fait    moyenne top1=0.080 top5=0.320 MRR=0.214
  q28_base         gold_question_fait       dernier top1=0.048 top5=0.143 MRR=0.134
  q28_base         gold_question_fait       moyenne top1=0.095 top5=0.286 MRR=0.206
  q28_base         ree
… [1657 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des résultats : hasard, contrôle permuté et détail des tâches

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/n2-plongement.json\"))\nprint(\"symbolique:\", json.dumps(d[\"symbolique\"],ensure_ascii=False))\nprint(\"\\nTACHES:\")\nfor k,v in d[\"taches\"].items(): print(\" \",k,v)\nprint(\"\\nBASELINE:\")\nfor k,v in d[\"baseline_tfidf\ … [1050 caractères tronqués]`

  ```
symbolique: {"gold_requetes": {"exact": 29, "n": 29, "taux": 1.0}, "holdout_questions": {"exact": 20, "n": 20, "taux": 1.0}, "holdout_chaines": {"exact": 3, "n": 3, "taux": 1.0}}

TACHES:
  gold_requete_rsn_fait {'description': 'requête RSN canonique (RSNQ|demande|filtres) → fait RSN unique (RSN1|role=forme>cible)', 'n_requetes': 25, 'n_docs': 34, 'n_multi_cibles': 2, 'cles_pertinentes': [1, 2, 3]}
  gold_question_fait {'description': 'question naturelle du gold → fait RSN unique (RSN1|role=forme>cible)', 'n_requetes': 21, 'n_docs': 34, 'n_multi_cibles': 1, 'cles_pertinentes': [1, 2]}
  reel61_texte_rsn {'description': 'phrase réelle (test_reel_64) → son compact RSN1 (61 candidats)', 'n_requetes': 61, 'n_docs': 61, 'n_multi_cibles': 0, 'cles_pertinentes': [1]}
  naturel300_texte_rsn {'description': 'phrase littéraire tenue (corpus_naturel/test) → son compact RSN1 (300 candidats)', 'n_requetes': 300, 'n_docs': 300, 'n_multi_cibles': 0, 'cles_pertinentes': [1]}

BASELINE:
 gold_requete_rsn_fait    top1=0.0800 top5=0.6000 mrr=0.3462 | hasard top1=0.0329 top5=0.1619 mrr=0.1288 | permute top1=0.0400 top5=0.1740 mrr=0.1364
 gold_question_fait       top1=0.0000 top5=0.8571 mrr=0.3088 | ha
… [3821 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du tableau récapitulatif et vérification de l'état git

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/n2-plongement.json\"))\nordre_t=[\"gold_requete_rsn_fait\",\"gold_question_fait\",\"reel61_texte_rsn\",\"naturel300_texte_rsn\"]\nordre_c=[\"q28_base\",\"q28_gabarits_16k\",\"q28_nat_mix_16k\"]\nrows={}\nfor nom,c in d[\"checkpo … [1121 caractères tronqués]`

  ```
| tâche | modèle | pooling | n | top-1 | top-5 | MRR | hasard top-1 / MRR | permuté top-1 / MRR |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `gold_requete_rsn_fait` | **TF-IDF mots** | lexical | 25 | 0.080 | 0.600 | 0.346 | 0.033 / 0.129 | 0.040 / 0.136 |
| `gold_requete_rsn_fait` | q28 base (sans SFT) | dernier | 25 | 0.280 | 0.800 | 0.506 | 0.033 / 0.129 | 0.042 / 0.132 |
| `gold_requete_rsn_fait` | q28 base (sans SFT) | moyenne | 25 | 0.080 | 0.320 | 0.214 | 0.033 / 0.129 | 0.038 / 0.134 |
| `gold_requete_rsn_fait` | q28 gabarits 16k | dernier | 25 | 0.440 | 0.680 | 0.574 | 0.033 / 0.129 | 0.028 / 0.128 |
| `gold_requete_rsn_fait` | q28 gabarits 16k | moyenne | 25 | 0.120 | 0.200 | 0.224 | 0.033 / 0.129 | 0.028 / 0.132 |
| `gold_requete_rsn_fait` | q28 nat mix 16k | dernier | 25 | 0.320 | 0.600 | 0.468 | 0.033 / 0.129 | 0.046 / 0.141 |
| `gold_requete_rsn_fait` | q28 nat mix 16k | moyenne | 25 | 0.120 | 0.360 | 0.235 | 0.033 / 0.129 | 0.028 / 0.127 |
| `gold_question_fait` | **TF-IDF mots** | lexical | 21 | 0.000 | 0.857 | 0.309 | 0.031 / 0.124 | 0.038 / 0.133 |
| `gold_question_fait` | q28 base (sans SFT) | dernier | 21 | 0.048 | 0.143 | 0.134 | 0.031 / 0.124 | 0.029 / 0.121
… [5601 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du verdict et de la synthèse au JSON de résultats

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib\np = pathlib.Path(\"reports/n2-plongement.json\")\nd = json.loads(p.read_text(encoding=\"utf-8\"))\n\n# synthèse : meilleur modèle neuronal par tâche (max MRR)\nmeilleur = {}\nfor tache in d[\"taches\"]:\n    candidats = []\n    for nom, c in d[\" … [5301 caractères tronqués]`

  ```
JSON mis à jour ; clés: ['schema', 'version', 'date', 'ligne', 'dispositif', 'taches', 'symbolique', 'baseline_tfidf', 'checkpoints', 'duree_totale_s', 'meilleur_neuronal', 'verdict', 'limites', 'recommandation']
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de résultats reports/rapport-n2-plongement.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement.md", "content": "# N2 plongement neuronal — première mesure bornée (retrieval RSN ↔ espace q28)\n\n**Ligne N** · **Verdict** : ⚠️ signal neuronal **faible mais réel, non exploitable en l'état**. Le\nplongeme … [12123 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation finale : tests, JSON, cohérence et fichiers livrés

- **bash** `{"command": "date +%F; python3 tools/tests/test_n2_plongement.py; python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/n2-plongement.json\"))\nprint(\"JSON valide, clés:\", len(d), \"| verdict len\", len(d[\"verdict\"]), \"| resultats\", sum(len(c[\"resultats\"]) for c in d[\"checkpoints\"].va … [356 caractères tronqués]`

  ```
2026-12-17
OK sérialisation : faits, faits triés, requête canonique, normalisation
OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2
OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5
OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe
OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation
OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets
N2 plongement : 6/6 tests (sans torch, CPU)
JSON valide, clés: 14 | verdict len 1108 | resultats 24
meilleur: {"gold_requete_rsn_fait": {"checkpoint": "q28_gabarits_16k", "methode": "dernier", "top1": 0.44, "top5": 0.68, "mrr": 0.5737, "hasard_top1": 0.0329, "hasard_mrr": 0.1288, "permute_top1": 0.028, "permute_mrr": 0.128, "baseline_tfidf_top1": 0.08, "baseline_tfidf_top5": 0.6, "baseline_tfidf_mrr": 0.3462}, "gold_question_fait": {"checkpoint": "q28_base", "methode": "moyenne", "top1": 0.0952, "top5": 0.2857, "mrr": 0.2065, "hasard_top1": 0.0308, "hasard_mrr": 0.1244, "permute_top1": 0.0357, "permute_mrr": 0.1305, "baseline_tfidf_top1": 0.0, "baseline_tfidf_top5": 0.8571, "baseline_tfidf_mrr": 0.3088}, "reel61_texte_rsn": {"checkpoint": "q28_gabarits_16k", "meth
… [668 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement des permissions et envoi du résultat à l'agent parent

- **bash** `{"command": "chmod 644 tools/n2_plongement.py tools/tests/test_n2_plongement.py reports/rapport-n2-plongement.md && ls -l tools/n2_plongement.py tools/tests/test_n2_plongement.py reports/rapport-n2-plongement.md reports/n2-plongement.json", "description": "Set standard permissions on created files"}`

  ```
-rw-r--r--. 1 stephane stephane 23220 17 déc 09:38 reports/n2-plongement.json
-rw-r--r--. 1 stephane stephane 12445 17 déc 09:39 reports/rapport-n2-plongement.md
-rw-r--r--. 1 stephane stephane 25399 17 déc 09:35 tools/n2_plongement.py
-rw-r--r--. 1 stephane stephane  7272 17 déc 09:35 tools/tests/test_n2_plongement.py
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "N2 plongement neuronal — première mesure bornée terminée (~25 min, inférence seule sur cuda:1 partagé, aucun entraînement, aucun fichier interdit touché, aucun git add/commit/push).\n\nVERDICT : ⚠️ signal neuronal faible mais réel, non … [4058 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Résumé final de la mesure N2 et des livrables

Mission terminée en ~25 min, inférence seule sur `cuda:1` partagé, sans entraînement ni git. Aucun fichier interdit modifié.

**Verdict** : ⚠️ signal neuronal **faible mais réel, non exploitable en l'état** ; la piste N2 neuronale n'est ni validée ni réfutée. Le noyau symbolique reste à 100 % (gold 29/29, holdout 20/20, chaînes 3/3).

**Fichiers créés**
- `tools/n2_plongement.py` — sérialisation RSN, pooling dernier/moyenne de `forward()["thought"]` (B,S,896), TF-IDF baseline, top-1/top-5/MRR, hasard analytique, contrôle permuté, CLI `eval`.
- `tools/tests/test_n2_plongement.py` — **6/6 tests CPU sans torch** passent.
- `reports/rapport-n2-plongement.md` — fiche complète (dispositif, tableau 28 lignes, contrôles, limites, recommandation).
- `reports/n2-plongement.json` — résultats bruts + verdict/limites/recommandation, sha256.
- `work/n2-plongement/eval.log`.

**Chiffres clés** (`top-1 / MRR` ; q28 base → SFT gabarits/nat mix ; TF-IDF ; hasard ; permuté)

| tâche | n | meilleur neuronal | TF-IDF | hasard | permuté |
|---|---:|---|---|---|---|
| `gold_requete_rsn_fait` | 25 | **0,440 / 0,574** (gabarits, dernier) | 0,080 / 0,346 | 0,033 / 0,129 | ~0,028–0,046 / 0,127–0,141 |
| `gold_question_fait` | 21 | 0,095 / 0,206 (base, moyenne) | 0,000 / 0,309 | 0,031 / 0,124 | ~0,019–0,050 / 0,110–0,142 |
| `reel61_texte_rsn` | 61 | 0,377 / 0,494 (gabarits, moyenne) | **0,984 / 0,992** | 0,016 / 0,077 | ~0,009–0,020 / 0,073–0,081 |
| `naturel300_texte_rsn` | 300 | 0,180 / 0,274 (nat mix, moyenne) | **1,000 / 1,000** | 0,003 / 0,021 | ~0,002–0,004 / 0,020–0,022 |

- Le SFT améliore nettement le retrieval texte→RSN en pooling moyenne (`reel61` top-1 0,164→0,377 ; `naturel300` 0,080→0,180), mais reste très loin de la baseline lexicale.
- Seul `gold_requete_rsn_fait` dépasse TF-IDF, possiblement via un appariement lexical/positionnel de la sérialisation (`RSNQ|…` vs `RSN1|…`), pas nécessairement sémantique.
- Contrôles négatifs : hasard et 20 permutations restent dans le bruit (écarts ≤ 0,02).

**Limites principales** : petits effectifs (n=25/21/61), sérialisation non vue à l'entraînement, un seul pooling cosinus de `thought` (pas de probe ni `head_rsn`), checkpoints SFT chaînés, absence de détection du « pas de réponse ».

**Recommandation** : ne pas intégrer ; tester d'abord une probe ridge/MLP légère sur les états poolés (splits train existants, évaluation identique sur `reel61`/`naturel300`/gold/holdout), puis objectif contrastif dédié si le signal se confirme.

