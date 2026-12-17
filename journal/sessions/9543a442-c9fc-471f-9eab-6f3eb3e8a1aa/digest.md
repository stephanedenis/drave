# Session DSH — relecture

- identifiant : `9543a442-c9fc-471f-9eab-6f3eb3e8a1aa`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:47:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~45 min : suite bornée du plongement N2 — entraîner une probe légère (ridge/MLP) sur les états poolés du natif q28 (et tester `head_rsn`/états) pour voir si le signal de retrieval RSN devient exploitable, avec évaluation identique et contrôles négatifs.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n2_plongement.py existant (sauf import ; crée tools/n2_plongement_probe.py), ni tools/n1_neural_*.py, tools/porte-n2*, tools/rsn_blocs.py, tools/drvm*.py, tools/n1_surface*.py, reports/README.md, reports/INDEX.md, reports/rapport-n2-plongement.*. Tu peux créer tools/n2_plongement_probe.py, tools/tests/test_n2_plongement_probe.py, work/n2-plongement-probe/, reports/rapport-n2-plongement-probe.md, reports/n2-plongement-probe.json. Ne tue aucun processus. Utilise PYTHONPATH=. et ~/gpu-env/bin/python pour torch/GPU (inférence légère, GPU partagé avec entraînements en cours ; si OOM, utilise l'autre GPU ou réduis le lot ; ne bloque pas). Pas de full pass.

CONTEXTE : `tools/n2_plongement.py` et `reports/rapport-n2-plongement.md` ont mesuré une similarité cosinus native : signal faible mais réel (SFT améliore texte→RSN pooling moyenne reel61 top-1 0,164→0,377, naturel300 0,080→0,180 ; TF-IDF 0,984/1,000 ; requête RSN→fait meilleur en dernier 0,440 vs TF-IDF 0,080 mais possible artefact de sérialisation) ; hasard/permuté au bruit. Recommandation : probe ridge/MLP légère sur les états poolés (ou head_rsn), splits train existants, évaluation pareille sur reel61/naturel300/gold/holdout ; si négatif, nommer le négatif et proposer un objectif contrastif dédié. Le modèle : tools/native_model.py, forward() rend `thought` (B,S,896) et `rsn` (B,S,120) ; checkpoints work/nuit-26-11/q28.pt, work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt, work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt ; corpus : work/n1-neural/test_reel_64.jsonl, work/n1-neural/corpus_naturel/test.jsonl (300), tools/tests/trois_niveaux/{gold,holdout}.json, work/n1-naturel-10x/{train,val,test}.jsonl (pour construire des paires d'entraînement texte→RSN1 ou requête→fait sans fuite du test).

À FAIRE :
1. Lire tools/n2_plongement.py, reports/rapport-n2-plongement.md/json, tools/native_model.py (API forward/pooling). Réutiliser les tâches/métriques exactes de n2_plongement pour comparabilité (gold_requete_rsn_fait, gold_question_fait, reel61_texte_rsn, naturel300_texte_rsn ; top-1/top-5/MRR/hasard/permuté).
2. Extraire les embeddings poolés (moyenne et/ou dernier de `thought`, éventuellement `rsn`) pour les textes des splits train (work/n1-naturel-10x/train.jsonl par ex. 2000–5000 échantillons texte→RSN1, ou paires requête→fait construites depuis train/triplets gold sans inclure les 61 réelles/300 naturelles test) et des tests. Entraîner une **probe légère** (ridge closed-form sur 896 dims, et/ou MLP 1 couche torch petite) pour la tâche de retrieval (classification sur les faits/cibles, ou projection contrastive simple) ; évaluer sur les mêmes tests ; comparer à la cosinus native, à TF-IDF, au hasard, et au contrôle permuté. Attention à ne pas mettre les textes de test dans l'entraînement (fuite) ; séparer par id/document ; exemples : pour reel61/naturel300, entraîner la probe sur train naturel uniquement ; pour gold requête→fait, séparer les faits (held-out) ou faire LOO documenté.
3. Mesurer et rapporter honnêtement : n train/test, top-1/top-5/MRR, hasard, permuté, comparaison TF-IDF/native, et 1–2 baselines (probe sur features lexicales/TF-IDF ou labels permutés). Si la probe reste sous TF-IDF ou ne généralise pas, le dire clairement (négatif nommé) et lister ce qu'il faudrait (objectif contrastif dédié, plus de données, head_rsn, etc.).
4. Tests CPU de la probe (sur petites matrices synthétiques : ridge/MLP/metrics/permuté) dans tools/tests/test_n2_plongement_probe.py ; vérifier qu'ils passent et que `tools/tests/test_n2_plongement.py` reste 6/6. Rédiger reports/rapport-n2-plongement-probe.md + JSON (verdict, dispositif, tableau, contrôles, limites, suite). Ne touche pas en-cours/roadmap/journal/backlog/README/INDEX.

Livrable final : fichiers créés, tableau comparatif, tests, limites, recommandation. Sois concis.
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

⏵ Lecture du dispositif N2 existant et de l'API du modèle natif

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n2_plongement.py — première mesure bornée d'un plongement neuronal N2.
3: 
4: LE BUT. Donner une représentation vectorielle aux faits/requêtes RSN dans l'espace du modèle
5: natif q28 (`drave-n0`, 142 M, d_model=896), sans toucher au noyau symbolique, et mesurer si
6: cette similarité suffit à une tâche de **retrieval** :
7:   - `gold_requete_rsn_fait` : 25 requêtes RSN non nulles (rôle+filtres sérialisés `RSNQ|…`)
8:     → 34 faits RSN uniques du gold (`RSN1|role=forme>cible`) ;
9:   - `gold_question_fait` : 21 questions naturelles du gold → les mêmes 34 faits ;
10:   - `reel61_texte_rsn` : 61 phrases réelles (`test_reel_64.jsonl`) → leurs 61 compacts RSN1 ;
11:   - `naturel300_texte_rsn` : 300 phrases littéraires tenues (`corpus_naturel/test.jsonl`)
12:     → leurs 300 compacts RSN1.
13: 
14: CE QUI EST MESURÉ. Similarité cosinus entre plongements poolés (`dernier` jeton réel ou
15: `moyenne` des états réels) de la sortie `thought` de `NativeModel.forward` ; top-1, top-5, MRR.
16: Baseline obligatoire : TF-IDF mots (pur Python/numpy, IDF 
… [26883 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement.md</path>
<type>file</type>
<content>
1: # N2 plongement neuronal — première mesure bornée (retrieval RSN ↔ espace q28)
2: 
3: **Ligne N** · **Verdict** : ⚠️ signal neuronal **faible mais réel, non exploitable en l'état**. Le
4: plongement cosinus brut des états cachés q28 (sortie `thought`, pooling dernier jeton ou moyenne)
5: dépasse le hasard et le contrôle permuté sur les 4 tâches, et le SFT améliore le retrieval
6: texte→RSN (moyenne : `reel61` top-1 0,164→0,377, MRR 0,283→0,494 ; `naturel300` top-1
7: 0,080→0,180, MRR 0,130→0,274). Mais il reste **très loin de la baseline TF-IDF** sur texte→RSN
8: (`reel61` 0,984/0,992 ; `naturel300` 1,000/1,000) et **proche du hasard** sur question
9: naturelle→fait (top-1 max 0,095 vs hasard 0,031 ; MRR 0,206 vs 0,124 ; TF-IDF MRR 0,309). Seule
10: exception favorable : requête RSN→fait avec pooling **dernier jeton** et SFT gabarits (top-1
11: 0,440, MRR 0,574 contre TF-IDF 0,080/0,346 et hasard 0,033/0,129), qui peut refléter un
12: appariement lexical/positionnel de la sérialisation plutôt qu'une sémantique N2. Le noyau
13: symbolique reste exact à 100 % (
… [11773 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """native_model.py — `drave-n0`, le modèle natif du programme N.
3: 
4: Ce n'est pas un Qwen3-MoE : c'est un graphe de blocs en **octets**, avec
5: attention locale, FFN creux routé, sorties précoces, cellule de pensée et pont.
6: Le modèle est petit (12 M) : c'est un **banc de mécanismes**, pas un assistant.
7: 
8: Le fichier définit l'architecture, l'export DRVM et les tests de forme. Il ne
9: prétend pas que l'entraînement est fait : N1.2 reste à mesurer.
10: """
11: from __future__ import annotations
12: 
13: import json
14: import math
15: from dataclasses import dataclass
16: 
17: import torch
18: import torch.nn as nn
19: import torch.nn.functional as F
20: 
21: from tools.drvm import TensorSpec, write_drvm
22: 
23: 
24: @dataclass
25: class NativeConfig:
26:     vocab: int = 256
27:     d_model: int = 224
28:     n_blocks: int = 6
29:     n_heads: int = 4
30:     expert_hidden: int = 288
31:     n_experts: int = 8
32:     top_k: int = 2
33:     kwta: float = 0.25
34:     window: int = 256
35:     max_pos: int = 2048
36:     thought_step
… [11390 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_n2_plongement.py — fonctions pures du plongement N2 (sans torch, CPU uniquement)."""
3: import itertools
4: import math
5: import pathlib
6: import sys
7: 
8: RACINE = pathlib.Path(__file__).resolve().parents[2]
9: sys.path.insert(0, str(RACINE))
10: 
11: import numpy as np  # noqa: E402
12: 
13: from tools.n2_plongement import (charger_taches, controle_permute, cosinus,  # noqa: E402
14:                                  hasard_attendu, metriques, normaliser, normaliser_lignes,
15:                                  pooler_masque, serialiser_fait, serialiser_faits,
16:                                  serialiser_requete, tfidf_cosinus, tokeniser)
17: 
18: 
19: def test_serialisation():
20:     assert serialiser_fait("agent", "le chat", "dort") == "RSN1|agent=le chat>dort"
21:     assert serialiser_faits([["predicat", "dort", "chat"], ["agent", "le chat", "dort"]]) == (
22:         "RSN1|agent=le chat>dort;predicat=dort>chat")
23:     q = {"demande": "lieu", "filtres": {"predicat": "dort", "agent": "le chat"},
24:          "pro
… [6890 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/n1-naturel-10x/ | head && wc -l work/n1-naturel-10x/*.jsonl work/n1-neural/test_reel_64.jsonl work/n1-neural/corpus_naturel/test.jsonl && head -c 1200 work/n1-naturel-10x/train.jsonl && echo && echo --- && head -c 800 work/n1 … [266 caractères tronqués]`

  ```
corpus.json
empreintes.json
template_lexical_norm.jsonl
template_random_norm.jsonl
test_externe.jsonl
test_externe_norm.jsonl
test.jsonl
test_norm.jsonl
test_reel_64_norm.jsonl
train.jsonl
      200 work/n1-naturel-10x/template_lexical_norm.jsonl
      200 work/n1-naturel-10x/template_random_norm.jsonl
      500 work/n1-naturel-10x/test_externe.jsonl
      500 work/n1-naturel-10x/test_externe_norm.jsonl
     1000 work/n1-naturel-10x/test.jsonl
     1000 work/n1-naturel-10x/test_norm.jsonl
       61 work/n1-naturel-10x/test_reel_64_norm.jsonl
    45000 work/n1-naturel-10x/train.jsonl
    44000 work/n1-naturel-10x/train_mix10.jsonl
    45000 work/n1-naturel-10x/train_norm.jsonl
    44000 work/n1-naturel-10x/train_norm_mix.jsonl
     1000 work/n1-naturel-10x/val.jsonl
     1000 work/n1-naturel-10x/val_norm.jsonl
       61 work/n1-neural/test_reel_64.jsonl
      300 work/n1-neural/corpus_naturel/test.jsonl
   183822 total
{"id": "nat10-train-00000", "texte": "C'était quelqu'un qui s'était élancé, le jeune ouvrier au pantalon de velours.", "compact": "RSN1|destinataire=au pantalon>élancé;patient=le jeune ouvrier>quelqu'un;possession=de velours>au;qualite=qui s'était élancé>quelqu'un;qua
… [4015 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv && ls work/n2-plongement* reports/n2-plongement* 2>/dev/null; ls tools/tests/test_n2_plongement.py", "description": "Check GPU status and existin … [9 caractères tronqués]`

  ```
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 5387 MiB, 16384 MiB, 99 %
1, Quadro RTX 5000, 5103 MiB, 16384 MiB, 100 %
reports/n2-plongement.json

work/n2-plongement:
eval.log
tools/tests/test_n2_plongement.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -lh work/n1-neural/corpus_naturel/ && wc -l work/n1-neural/corpus_naturel/*.jsonl 2>/dev/null && python3 - <<'PY'\nimport json, collections\nfor p in [\"work/n1-naturel-10x/train.jsonl\",\"work/n1-naturel-10x/val.jsonl\",\"work/n1 … [1025 caractères tronqués]`

  ```
total 5,4M
-rw-r--r--. 1 stephane stephane 1,1K 16 déc 10:18 corpus.json
-rw-r--r--. 1 stephane stephane 196K 16 déc 10:18 test.jsonl
-rw-r--r--. 1 stephane stephane 3,9K 16 déc 10:18 test_udhr.jsonl
-rw-r--r--. 1 stephane stephane 2,6M 16 déc 10:18 train.jsonl
-rw-r--r--. 1 stephane stephane 2,5M 16 déc 10:18 train_mix.jsonl
-rw-r--r--. 1 stephane stephane 192K 16 déc 10:18 val.jsonl
    300 work/n1-neural/corpus_naturel/test.jsonl
      7 work/n1-neural/corpus_naturel/test_udhr.jsonl
   4000 work/n1-neural/corpus_naturel/train.jsonl
   4000 work/n1-neural/corpus_naturel/train_mix.jsonl
    300 work/n1-neural/corpus_naturel/val.jsonl
   8607 total
work/n1-naturel-10x/train.jsonl 45000 ['compact', 'corps', 'document', 'id', 'longueur', 'roles', 'source', 'split', 'template', 'texte']
  docs uniques: 27421 ex data/corpus_litt_propre/train.txt#p027142 len texte max 191 compact max 224
work/n1-naturel-10x/val.jsonl 1000 ['compact', 'corps', 'document', 'id', 'longueur', 'roles', 'source', 'split', 'template', 'texte']
  docs uniques: 615 ex data/corpus_litt_propre/val.txt#p001844 len texte max 184 compact max 220
work/n1-naturel-10x/test.jsonl 1000 ['compact', 'corps', 'document', 'id
… [1193 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement.json\"))\nprint(r.keys())\nprint(json.dumps(r[\"dispositif\"], ensure_ascii=False, indent=1))\nprint(json.dumps(r[\"taches\"], ensure_ascii=False, indent=1))\nfo … [341 caractères tronqués]`

  ```
dict_keys(['schema', 'version', 'date', 'ligne', 'dispositif', 'taches', 'symbolique', 'baseline_tfidf', 'checkpoints', 'duree_totale_s', 'meilleur_neuronal', 'verdict', 'limites', 'recommandation'])
{
 "modele": "drave-n0 q28 (NativeModel, octets, 142 M, d_model=896, 6 blocs, fenêtre locale 256, 2 pas de pensée contractante)",
 "sortie_pooled": "forward()['thought'] (B, S, 896) ; comparaison dernier jeton réel vs moyenne des états réels ; similarité cosinus",
 "serialisation": "fait = RSN1|role=forme>cible ; requête = RSNQ|demande|role=valeur|profondeur=N ; phrase/compact = corpus brut",
 "baseline": "TF-IDF mots (IDF documents, tf brut, cosinus), réimplémenté sans sklearn",
 "controles": "hasard analytique (classement uniforme), 20 permutations des étiquettes de documents (graine 0), noyau symbolique",
 "entrainement": "aucun (inférence seule, sans gradient)",
 "graine": 0
}
{
 "gold_requete_rsn_fait": {
  "description": "requête RSN canonique (RSNQ|demande|filtres) → fait RSN unique (RSN1|role=forme>cible)",
  "n_requetes": 25,
  "n_docs": 34,
  "n_multi_cibles": 2,
  "cles_pertinentes": [
   1,
   2,
   3
  ]
 },
 "gold_question_fait": {
  "description": "question naturelle du 
… [1085 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\ng=json.load(open(\"tools/tests/trois_niveaux/gold.json\"))\nprint(\"STATEMENTS:\")\nfor s in g[\"statements\"]: print(s[\"id\"], s[\"texte\"], s[\"predications\"])\nprint(\"\\nQUERIES:\")\nfor q in g[\" … [508 caractères tronqués]`

  ```
STATEMENTS:
s0 Le chat dort. [['agent', 'le chat', 'dort'], ['predicat', 'dort', 'chat']]
s1 Le chat dort sur le toit. [['agent', 'le chat', 'dort'], ['predicat', 'dort', 'chat'], ['lieu', 'sur le toit', 'dort']]
s2 Le chien mange la souris. [['agent', 'le chien', 'mange'], ['predicat', 'mange', 'chien'], ['patient', 'la souris', 'chien']]
s3 La fille mange une pomme. [['agent', 'la fille', 'mange'], ['predicat', 'mange', 'fille'], ['patient', 'une pomme', 'fille']]
s4 Le train part à 14 h. [['agent', 'le train', 'part'], ['predicat', 'part', 'train'], ['lieu', 'à 14 h', 'part'], ['destinataire', 'à', 'part']]
s5 Le garçon lit un livre. [['agent', 'le garçon', 'lit'], ['predicat', 'lit', 'garçon'], ['patient', 'un livre', 'garçon']]
s6 La femme regarde le chat. [['agent', 'la femme', 'regarde'], ['predicat', 'regarde', 'femme'], ['patient', 'le chat', 'femme']]
s7 Le boulanger vend le pain. [['agent', 'le boulanger', 'vend'], ['predicat', 'vend', 'boulanger'], ['patient', 'le pain', 'boulanger']]
s8 Le professeur lit le livre. [['agent', 'le professeur', 'lit'], ['predicat', 'lit', 'professeur'], ['patient', 'le livre', 'professeur']]
s9 Le renard mange la poule. [['agent', 'le ren
… [7137 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, collections\nfor p in [\"work/n1-neural/corpus_naturel/train.jsonl\",\"work/n1-neural/corpus_naturel/val.jsonl\",\"work/n1-neural/corpus_naturel/test.jsonl\",\"work/n1-naturel-10x/train.jsonl\",\"work/n … [655 caractères tronqués]`

  ```
work/n1-neural/corpus_naturel/train.jsonl 4000
  source 1 [('data/corpus_litt_propre/train.txt', 4000)]
  document 1 [(None, 4000)]
  template 1 [('naturel', 4000)]
  split 1 [('train', 4000)]
  byte max texte/compact 149 193
  ids ex nat-train-01457 nat-train-01726
work/n1-neural/corpus_naturel/val.jsonl 300
  source 1 [('data/corpus_litt_propre/val.txt', 300)]
  document 1 [(None, 300)]
  template 1 [('naturel', 300)]
  split 1 [('val', 300)]
  byte max texte/compact 129 182
  ids ex nat-val-00064 nat-val-00217
work/n1-neural/corpus_naturel/test.jsonl 300
  source 1 [('data/corpus_litt_propre/test.txt', 300)]
  document 1 [(None, 300)]
  template 1 [('naturel', 300)]
  split 1 [('test', 300)]
  byte max texte/compact 142 182
  ids ex nat-test-00019 nat-test-00026
work/n1-naturel-10x/train.jsonl 45000
  source 3 [('data/corpus_litt_propre/train.txt', 41736), ('data/wiki_fr/articles.txt', 3018), ('data/corpus_fr_litterature.txt', 246)]
  document 27421 [('data/corpus_litt_propre/train.txt#p027142', 4), ('data/corpus_litt_propre/train.txt#p044544', 1), ('data/corpus_litt_propre/train.txt#p022495', 4), ('data/corpus_litt_propre/train.txt#p059046', 2), ('data/corpus_litt_propre/train.
… [1927 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/n1-neural/corpus_naturel_grand work/n1-neural/corpus_grand work/n1-neural/corpus_riche work/n1-neural/corpus_extra 2>/dev/null | head -60; grep -rl \"RSNQ\" work/n1-neural/corpus_naturel work/n1-neural/corpus_grand work/n1-ne … [209 caractères tronqués]`

  ```
work/n1-neural/corpus_extra:
corpus.json
test_lexical.jsonl
test_random.jsonl
test_template_est.jsonl
train.jsonl
train_sans_est.jsonl
val.jsonl

work/n1-neural/corpus_grand:
corpus.json
test_lexical.jsonl
test_random.jsonl
test_template_est.jsonl
train.jsonl
train_sans_est.jsonl
val.jsonl

work/n1-neural/corpus_naturel_grand:
corpus.json
test.jsonl
test_udhr.jsonl
train.jsonl
train_mix.jsonl
val.jsonl

work/n1-neural/corpus_riche:
corpus.json
test_random.jsonl
train.jsonl
val.jsonl
tools/n1_neural_adapter.py:481:        """Les questions naturelles restent au classique (4 gabarits N1Surface)."""
tools/n1_neural_naturel.py:37:  train.jsonl, val.jsonl, test.jsonl, test_externe.jsonl,
tools/n1_neural_rsn.py:516:    with (sortie / "train.jsonl").open("w", encoding="utf-8") as f:
tools/n1_neural_rsn.py:687:def question_depuis_corps(corps: list[dict], graine: int = 0) -> tuple[str, str]:
tools/n1_neural_rsn.py:688:    """Construit une question naturelle RSN (gabarit N1) et sa réponse depuis un corps gold."""
tools/n1_neural_rsn.py:708:    raise ValueError(f"question impossible pour {sorted(par_role)}")
tools/n1_neural_rsn.py:711:def _repondre_depuis_corps(corps: list[dict], question: str
… [851 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -c 600 work/n1-neural/corpus_naturel/train.jsonl && echo && head -c 600 work/n1-neural/corpus_naturel/train_mix.jsonl && echo && ls work/n1-neural/ckpt/ | head -40 && ls work/n1-neural/evals/ | head -30", "description": "Inspect … [39 caractères tronqués]`

  ```
{"id": "nat-train-01457", "texte": "Non, j'y renonce,\" répondit Alice; \"quelle est la réponse?", "compact": "RSN1|groupe nominal=la réponse>réponse;patient=quelle>alice;predicat=est la réponse>quelle;predicat=j'y renonce>non;predicat=répondit alice>renonce", "corps": [{"type": "predication", "role": "groupe nominal", "forme": "la réponse", "cible": "réponse"}, {"type": "predication", "role": "patient", "forme": "quelle", "cible": "alice"}, {"type": "predication", "role": "predicat", "forme": "est la réponse", "cible": "quelle"}, {"type": "predication", "role": "predicat", "forme": "
{"id": "nat-train-02537", "texte": "Albani priores ingenti exercitu in agrum romanum impetum fecere.", "compact": "RSN1|agent=albani>priores;lieu=in agrum romanum impetum fecere>priores", "corps": [{"type": "predication", "role": "agent", "forme": "albani", "cible": "priores"}, {"type": "predication", "role": "lieu", "forme": "in agrum romanum impetum fecere", "cible": "priores"}], "roles": ["agent", "lieu"], "template": "naturel", "split": "train", "longueur": 142, "source": "data/corpus_litt_propre/train.txt"}
{"id": "nat-train-03546", "texte": "Ils consultent en me regardant.", "compact": "
34m_ext
… [1909 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '660,840p' tools/n1_neural_rsn.py && grep -rn \"Q:\\|prompt\\|RSN1\" tools/n1_neural_naturel.py | head -30 && ls work/n1-neural/corpus_grand work/n1-neural/corpus_naturel_grand && head -c 500 work/n1-neural/corpus_grand/test_l … [281 caractères tronqués]`

  ```
parse += ok_parse; exact += ok_exact
        tp += len(set_p & set_a); fp += len(set_p - set_a); fn += len(set_a - set_p)
        t = r.get("template", "?")
        d = par_template.setdefault(t, {"n": 0, "exact": 0, "parse": 0})
        d["n"] += 1; d["exact"] += ok_exact; d["parse"] += ok_parse
        if len(details) < 12 and not ok_exact:
            details.append({"id": r.get("id"), "texte": r["texte"], "attendu": r["compact"],
                            "obtenu": sortie[:160], "parse": ok_parse})
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    return {"n": len(rows), "exact": exact, "exact_taux": round(exact / max(1, len(rows)), 4),
            "parse": parse, "parse_taux": round(parse / max(1, len(rows)), 4),
            "faits_tp": tp, "faits_fp": fp, "faits_fn": fn, "f1_faits": round(f1, 4),
            "par_template": {k: {**v, "exact_taux": round(v["exact"] / v["n"], 4),
                                 "parse_taux": round(v["parse"] / v["n"], 4)} for k, v in par_template.items()},
            "echecs": details}


def evaluer(chemin: str, data: str, sortie: str | None = None, device: str = "cuda",
            limite: int | None = None, max_oct
… [10817 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Q:\\|R:\\|prompt\\|format\" tools/n1_neural_adapter.py | head -40; grep -rn \"def charger\" tools/generer_natif.py | head; sed -n '1,90p' tools/generer_natif.py", "description": "Inspect native model loader and prompt forma … [3 caractères tronqués]`

  ```
102:    """RSN1 compact → occurrences au format de `N1Surface.encoder_texte` (pour N2RSN).
264:        prompts = ["Q: " + t + "\nR:" for t in textes]
265:        sorties = generer_greedy_lot(self._modele, prompts, max_octets=self.max_octets,
20:def charger(chemin: str, device: str = "cpu"):
#!/usr/bin/env python3
"""generer_natif.py — N4.1 : génération contrôlée avec `drave-n0`.

Le modèle est byte-level : le prompt est encodé en UTF-8, la sortie est décodée
en UTF-8 avec remplacement. La génération par défaut est **greedy** et
déterministe ; `--top-k` restreint le choix sans tirage aléatoire.
"""
from __future__ import annotations

import argparse
import json
import pathlib

import torch
import torch.nn.functional as F

from tools.native_model import NativeConfig, NativeModel


def charger(chemin: str, device: str = "cpu"):
    ck = torch.load(chemin, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = NativeModel(cfg); m.load_state_dict(ck["state"]); m.to(device).eval()
    return m, cfg


@torch.no_grad()
def generer(modele, prompt: str, n: int = 128, top_k: int = 0, temperature: f
… [2151 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for d in work/n1-neural/corpus_grand work/n1-neural/corpus_naturel_grand work/n1-neural/qa_grand work/n1-neural/qa_small; do echo \"== $d\"; cat $d/*.json 2>/dev/null | head -c 600; echo; wc -l $d/*.jsonl 2>/dev/null; done; python3 - … [809 caractères tronqués]`

  ```
== work/n1-neural/corpus_grand
{
 "schema": "drave.n1-neural.corpus",
 "version": 1,
 "date": "2026-12-15",
 "seed": 7,
 "quotas": {
  "train": {
   "intr": 2560,
   "intr_lieu": 3200,
   "trans": 3840,
   "est_lieu": 3200
  },
  "val": {
   "intr": 250,
   "intr_lieu": 250,
   "trans": 250,
   "est_lieu": 250
  },
  "test_random": {
   "intr": 250,
   "intr_lieu": 250,
   "trans": 250,
   "est_lieu": 250
  },
  "test_lexical": {
   "intr": 400,
   "intr_lieu": 400,
   "trans": 400,
   "est_lieu": 400
  },
  "train_sans_est": {
   "intr": 2560,
   "intr_lieu": 3200,
   "trans": 3840
  },
  "test_template_est": {
   "est_lie
    1392 work/n1-neural/corpus_grand/test_lexical.jsonl
    1000 work/n1-neural/corpus_grand/test_random.jsonl
     400 work/n1-neural/corpus_grand/test_template_est.jsonl
    9639 work/n1-neural/corpus_grand/train.jsonl
    7868 work/n1-neural/corpus_grand/train_sans_est.jsonl
    1000 work/n1-neural/corpus_grand/val.jsonl
   21299 total
== work/n1-neural/corpus_naturel_grand
{
 "schema": "drave.n1-neural.corpus-naturel",
 "version": 1,
 "date": "2026-12-16",
 "seed": 7,
 "quotas": {
  "train": 16000,
  "val": 500,
  "test": 500,
  "test_udhr": 7
 },
 "stats": 
… [5986 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.n2_plongement import normaliser, serialiser_fait, serialiser_requete\nfrom tools.tests.test_n2_plongement import *\nfrom tools.n2_plongement import charger_taches … [2132 caractères tronqués]`

  ```
gold faits 34 textes 65
test txt/compact 722
corpus_naturel/train: n=4000 overlap test texte=0 compact=0 | overlap gold texte=0 compact=0 faits=0
   overlap reel texte/compact: 0
corpus_grand/train: n=9639 overlap test texte=1 compact=1 | overlap gold texte=0 compact=0 faits=14
   overlap reel texte/compact: 2
corpus_naturel_grand/train: n=16000 overlap test texte=2 compact=4 | overlap gold texte=0 compact=0 faits=0
   overlap reel texte/compact: 0
n1-naturel-10x/train: n=45000 overlap test texte=29 compact=33 | overlap gold texte=0 compact=0 faits=1
   overlap reel texte/compact: 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys, collections\nsys.path.insert(0,'.')\nfrom tools.n2_plongement import normaliser, serialiser_fait, serialiser_requete\nfrom tools.n1_neural_rsn import question_depuis_corps\ng=json.load(open(\"tools … [2014 caractères tronqués]`

  ```
corpus_grand/train total 9639 exclus txt/test 1 exclus faits gold 103 restants 9535
  sur 2000: questions gen ok 2000 overlap gold questions 8
corpus_naturel/train total 4000 exclus txt/test 0 exclus faits gold 0 restants 4000
  sur 2000: questions gen ok 479 overlap gold questions 0
overlap row: train-00230 La voisine arrive. RSN1|agent=la voisine>arrive;predicat=arrive>voisine
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import sys; print(sys.version); import numpy; print('numpy', numpy.__version__); \ntry:\n import torch; print('torch', torch.__version__)\nexcept Exception as e: print('no torch:', e)\ntry:\n import scipy; print('scipy', … [315 caractères tronqués]`

  ```
3.13.18 (main, Nov 23 2026, 21:57:18) [GCC]
numpy 2.5.3
no torch: No module named 'torch'
scipy 1.18.1
3.13.18 2.11.0+cu130 True 2 2.4.4
40
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement/eval.log | tail -30 && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement.json\"))\nprint(\"best:\", json.dumps(r.get(\"meilleur_neuronal\"), ensure_ascii=False, indent=1)[:1200])\nprint(\" … [92 caractères tronqués]`

  ```
écrit /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-plongement.json en 50.6 s
  TF-IDF  gold_requete_rsn_fait    n= 25 top1=0.080 top5=0.600 MRR=0.346
  TF-IDF  gold_question_fait       n= 21 top1=0.000 top5=0.857 MRR=0.309
  TF-IDF  reel61_texte_rsn         n= 61 top1=0.984 top5=1.000 MRR=0.992
  TF-IDF  naturel300_texte_rsn     n=300 top1=1.000 top5=1.000 MRR=1.000
  q28_base         gold_requete_rsn_fait    dernier top1=0.280 top5=0.800 MRR=0.506
  q28_base         gold_requete_rsn_fait    moyenne top1=0.080 top5=0.320 MRR=0.214
  q28_base         gold_question_fait       dernier top1=0.048 top5=0.143 MRR=0.134
  q28_base         gold_question_fait       moyenne top1=0.095 top5=0.286 MRR=0.206
  q28_base         reel61_texte_rsn         dernier top1=0.033 top5=0.131 MRR=0.109
  q28_base         reel61_texte_rsn         moyenne top1=0.164 top5=0.410 MRR=0.283
  q28_base         naturel300_texte_rsn     dernier top1=0.010 top5=0.027 MRR=0.031
  q28_base         naturel300_texte_rsn     moyenne top1=0.080 top5=0.160 MRR=0.130
  q28_gabarits_16k gold_requete_rsn_fait    dernier top1=0.440 top5=0.680 MRR=0.574
  q28_gabarits_16k gold_requete_rsn_fait    moyenne top1=0.12
… [3523 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"class N1Surface\\|def ingerer\\|def requete_texte\\|def encoder_texte\\|def repondre\" tools/n1_surface*.py tools/modele_natif_3niveaux.py tools/n1_classique.py 2>/dev/null | head -40; ls tools | grep -E \"n1_surface|modele … [81 caractères tronqués]`

  ```
tools/modele_natif_3niveaux.py:67:class N1Surface:
tools/modele_natif_3niveaux.py:74:    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
tools/modele_natif_3niveaux.py:137:    def requete_texte(self, texte: str) -> dict:
tools/modele_natif_3niveaux.py:471:    def repondre(self, requete: dict) -> dict:
tools/modele_natif_3niveaux.py:512:    def ingerer(self, texte: str, source_id: str) -> list[dict]:
tools/modele_natif_3niveaux.py:517:    def repondre(self, requete: dict) -> dict:
modele_natif_3niveaux.py
n1_surface_neutre.py
n1_surface.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/modele_natif_3niveaux.py && grep -n \"def ingerer\\|def requete_texte\" -A25 tools/n1_surface.py 2>/dev/null | head -80", "description": "Read holdout ingestion and N1Surface API"}`

  ```
#!/usr/bin/env python3
"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).

LE CONTRAT (docs/theorie/modele-natif.md § 2) :
  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
  - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
    degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
    (contexte source structuré et validé, provenance) ;
  - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
    requête RSN + faits RSN → décision tracée, refus `inconnu` sinon.

CE QUI EST MESURÉ (banc `--bench`) : N1 (prédications exactes, miroir canonique, invariance
aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
tri-état, degré None dans le noyau, composition floue min/max non promue, falsificateur,
contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
sous permutation/altération, boucle qui termine) ; contrôles négatifs compris.

USAGE.
… [1929 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module de probe (jeux, ridge, MLP, extraction, évaluation)

- **bash** `{"command": "mkdir -p /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-plongement-probe && ls -la /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-plongement-probe", "description": "Create probe work directory"}`

  ```
total 0
drwxr-xr-x. 1 stephane stephane    0 17 déc 09:56 .
drwxr-xr-x. 1 stephane stephane 7902 17 déc 09:56 ..
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json, time\nsys.path.insert(0,'.')\nt0=time.time()\nfrom tools.modele_natif_3niveaux import N1Surface\nfrom tools.n2_plongement import normaliser, serialiser_fait\nh=json.load(open(\"tools/tests/trois_ni … [464 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
KeyError: 'role'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '67,175p' tools/modele_natif_3niveaux.py && sed -n '500,540p' tools/modele_natif_3niveaux.py", "description": "Inspect N1Surface encoder output format"}`

  ```
class N1Surface:
    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""

    def __init__(self) -> None:
        self._analyseur = bl.Heuristique()

    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
        if not isinstance(texte, str) or not texte.strip():
            raise RefusSurface("surface vide")
        a = self._analyseur.analyser(texte)
        vus, preds = set(), []
        for e in a.etiquettes:
            if e.niveau != "syntagme":
                continue
            meta = e.meta or {}
            att = meta.get("attachement") or {}
            if not att:
                continue
            corps = {"type": "predication",
                     "role": normaliser(meta.get("role") or e.type),
                     "forme": normaliser(e.valeur),
                     "cible": normaliser(att.get("cible", ""))}
            if not corps["role"] or not corps["forme"]:
                continue
            cle = canonicaliser(corps)
            if cle in vus:
                continue
            vus.add(cle)
            ctx = 
… [5855 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, json\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface\nfrom tools.n2_plongement import normaliser, serialiser_fait\nh=json.load(open(\"tools/tests/trois_niveaux/holdout.json\")) … [718 caractères tronqués]`

  ```
faits holdout 30
('agent', 'la chèvre', 'mange')
('agent', 'la fille', 'écoute')
('agent', 'la souris', 'mange')
('agent', 'la vache', 'mange')
('agent', 'le directeur', 'lit')
('agent', 'le fermier', 'regarde')
('agent', 'le garçon', 'regarde')
('agent', 'le musicien', 'joue')
('agent', 'le pêcheur', 'regarde')
('agent', 'le pêcheur', 'vend')
('patient', "l'herbe", 'chèvre')
('patient', "l'herbe", 'vache')
('patient', 'la lettre', 'directeur')
('patient', 'la mer', 'pêcheur')
('patient', 'la musique', 'fille')
('patient', 'la télévision', 'garçon')
('patient', 'le chien', 'fermier')
('patient', 'le fromage', 'souris')
('patient', 'le poisson', 'pêcheur')
('patient', 'un morceau', 'musicien')
('predicat', 'joue', 'musicien')
('predicat', 'lit', 'directeur')
('predicat', 'mange', 'chèvre')
('predicat', 'mange', 'souris')
('predicat', 'mange', 'vache')
('predicat', 'regarde', 'fermier')
('predicat', 'regarde', 'garçon')
('predicat', 'regarde', 'pêcheur')
('predicat', 'vend', 'pêcheur')
('predicat', 'écoute', 'fille')
- Qui regarde le chien ? -> le fermier {'demande': 'agent', 'filtres': {'predicat': 'regarde', 'patient': 'le chien'}} rel 1
- Que regarde le fermier ? -> le chien {'dem
… [2042 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", "content": "#!/usr/bin/env python3\n\"\"\"n2_plongement_probe.py — probe légère (ridge/MLP) sur les états poolés du natif q28.\n\nSuite bornée de `tools/n2_plongement.py` (qui mesure le cosinus natif). Ici  … [48947 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, time, json\nsys.path.insert(0,'.')\nimport tools.n2_plongement_probe as P\nt0=time.time()\njeux=P.construire_jeux(n_naturel_train=2000, n_naturel_val=300, n_synth_train=1500, n_synth_val=300, graine=0)\n … [604 caractères tronqués]`

  ```
build time 0.38
{
 "naturel_train": {
  "lignes_vues": 2000,
  "exclues": 0,
  "n": 2000
 },
 "naturel_val": {
  "lignes_vues": 300,
  "exclues": 0,
  "n": 300
 },
 "synthetique_train": {
  "lignes_vues": 1557,
  "lignes_exclues_texte": 0,
  "lignes_exclues_fait": 23,
  "requetes_exclues_fuite": 19,
  "questions_exclues_fuite": 34,
  "n_requete": 1500,
  "n_question": 1500
 },
 "synthetique_val": {
  "lignes_vues": 318,
  "lignes_exclues_texte": 0,
  "lignes_exclues_fait": 4,
  "requetes_exclues_fuite": 3,
  "questions_exclues_fuite": 14,
  "n_requete": 300,
  "n_question": 300
 },
 "faits_interdits_gold": 34,
 "faits_interdits_holdout": 30,
 "textes_interdits": 878
}
paires {'naturel_train': 2000, 'naturel_val': 300, 'synthetique_requete_train': 1500, 'synthetique_requete_val': 300, 'synthetique_question_train': 1500, 'synthetique_question_val': 300}
taches {'gold_requete_rsn_fait': (25, 34), 'gold_question_fait': (21, 34), 'reel61_texte_rsn': (61, 61), 'naturel300_texte_rsn': (300, 300), 'holdout_question_fait': (18, 30)}
textes uniques 9103
naturel_train {'id': 'nat-train-03418', 'source': "Mais cet amour me choque, et n'est pas nécessaire.", 'target': "RSN1|agent=cet amour me c
… [2245 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de l'extraction des embeddings q28 (9 103 textes × 3 checkpoints)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py extraire --device cuda:1 > work/n2-plongement-probe/extraction.log 2>&1", "description": "Extract pooled embeddings for all texts and checkpoints", "run_in_background": t … [4 caractères tronqués]`

  ```
started background job bash-1547
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n2_plongement_probe.py — fonctions pures de la probe N2 (CPU, sans données).\"\"\"\nimport math\nimport pathlib\nimport sys\n\nRACINE = pathlib.Path … [6845 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/tests/test_n2_plongement_probe.py && echo --- && ~/gpu-env/bin/python tools/tests/test_n2_plongement_probe.py && echo --- && python3 tools/tests/test_n2_plongement.py", "description": "Run probe tests and existing N2 te … [5 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 155, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 146, in main
    test_ridge_ferme()
    ~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 46, in test_ridge_ferme
    assert not np.allclose(predire(Y, Wp, bp), predire(Y, Wg, bg))
                           ~~~~~~~^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", line 447, in predire
    return (np.asarray(X, dtype=np.float32) @ W + b).astype(np.float32)
            ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^~~
ValueError: matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 8 is different from 4)
[exit code: 1]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", "old_string": "    assert not np.allclose(predire(Y, Wp, bp), predire(Y, Wg, bg))", "new_string": "    assert not np.allclose(predire(X, Wp, bp), predire(X, Wg, bg))"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/tests/test_n2_plongement_probe.py && echo --- && ~/gpu-env/bin/python tools/tests/test_n2_plongement_probe.py && echo --- && python3 tools/tests/test_n2_plongement.py", "description": "Re-run probe tests and existing N2 … [8 caractères tronqués]`

  ```
OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée
OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté
OK contrôle permuté déterministe sur petite matrice
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 155, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 149, in main
    test_mlp_apprend_et_retrouve()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", line 97, in test_mlp_apprend_et_retrouve
    m.entrainer(Xtr, Ytr, Xv, Yv, epochs=120, batch=16, lr=0.02, wd=1e-4,
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                patience=30, backend="numpy")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", line 606, in entrainer
    self._entrainer_numpy(X, Y, Xv, Yv, epochs, batch, lr, wd, patience)
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
… [278 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py", "old_string": "    n, d, k = 72, 6, 3", "new_string": "    n, d, k = 72, 6, 6"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_plongement_probe.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/tests/test_n2_plongement_probe.py && echo --- && ~/gpu-env/bin/python tools/tests/test_n2_plongement_probe.py && echo --- && python3 tools/tests/test_n2_plongement.py", "description": "Re-run probe tests and existing N2 … [8 caractères tronqués]`

  ```
OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée
OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté
OK contrôle permuté déterministe sur petite matrice
OK MLP 1 couche (numpy, torch absent) : cos=0.986
OK probe retrieval : top1=1.00 MRR=1.00 ; cibles permutées top1=0.12 MRR=0.29
N2 plongement probe : 5/5 tests (CPU)
---
OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée
OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté
OK contrôle permuté déterministe sur petite matrice
OK MLP 1 couche : numpy cos=0.986, torch cos=0.984
OK probe retrieval : top1=1.00 MRR=1.00 ; cibles permutées top1=0.12 MRR=0.29
N2 plongement probe : 5/5 tests (CPU)
---
OK sérialisation : faits, faits triés, requête canonique, normalisation
OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2
OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5
OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe
OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation
OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets
N2 plongement : 6/6 tests (sans torch, CPU)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement-probe/extraction.log && ls -lh work/n2-plongement-probe/", "description": "Check extraction progress"}`

  ```
total 2,2M
-rw-r--r--. 1 stephane stephane    0 17 déc 09:59 extraction.log
-rw-r--r--. 1 stephane stephane 1,6M 17 déc 09:59 jeux.json
-rw-r--r--. 1 stephane stephane 559K 17 déc 09:59 textes.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python - <<'PY'\nimport time, numpy as np, sys\nsys.path.insert(0,'.')\nfrom tools.n2_plongement_probe import MLP1\nrng=np.random.default_rng(0)\nX=rng.normal(size=(1500,896)).astype(np.float32)\nY=rng.norm … [396 caractères tronqués]`

  ```
20 epochs torch CPU 3.08 best 2 val 1.0254342555999756
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement-probe/extraction.log; ls -lh work/n2-plongement-probe/", "description": "Check extraction progress"}`

  ```
total 2,2M
-rw-r--r--. 1 stephane stephane    0 17 déc 09:59 extraction.log
-rw-r--r--. 1 stephane stephane 1,6M 17 déc 09:59 jeux.json
-rw-r--r--. 1 stephane stephane 559K 17 déc 09:59 textes.json
  ```

- **bash** `{"command": "date && ps -o pid,etime,pcpu,pmem,cmd -C python | head -20 && nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv", "description": "Check time and extraction process status"}`

  ```
jeu 17 déc 2026 10:00:36 EST
    PID     ELAPSED %CPU %MEM CMD
 619170       54:01  100  1.4 /home/stephane/gpu-env/bin/python tools/n1_neural_rsn.py sft --init work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt --train work/n1-naturel-10x/train_mix10.jsonl --sortie work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt --pas 24000 --lr 5e-5 --seed 1 --device cuda --maxlen 300
 677430       01:28  106  1.3 /home/stephane/gpu-env/bin/python tools/n2_plongement_probe.py extraire --device cuda:1
 678997       00:29  114  0.7 /home/stephane/gpu-env/bin/python tools/n1_neural_rsn.py eval --modele work/n1-neural/ckpt/q28_nat10_base_mix_16000.pt --data work/n1-naturel-10x/test_externe.jsonl --json work/n1-neural/evals/q28_nat10_base_mix_externe.json --max-octets 320 --device cuda
index, memory.used [MiB], utilization.gpu [%]
0, 13923 MiB, 100 %
1, 5155 MiB, 100 %
  ```

### 🤖 Assistant

⏵ Vérification de l'extraction en cours et préparation de l'évaluation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sleep 45 && cat work/n2-plongement-probe/extraction.log && ls -lh work/n2-plongement-probe/", "description": "Wait briefly and check extraction progress"}`

  ```
q28_base: 9103 textes, 81.6 s
total 73M
-rw-r--r--. 1 stephane stephane  71M 17 déc 10:00 emb_q28_base.npz
-rw-r--r--. 1 stephane stephane   32 17 déc 10:00 extraction.log
-rw-r--r--. 1 stephane stephane 1,6M 17 déc 09:59 jeux.json
-rw-r--r--. 1 stephane stephane 559K 17 déc 09:59 textes.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. python3 - <<'PY'\nimport json, sys, numpy as np\nsys.path.insert(0,'.')\nfrom tools.n2_plongement_probe import EspaceTextes, _construire_tache_test, evaluer_scores_tache\njeux=json.load(open(\"work/n2-plongement-probe/je … [617 caractères tronqués]`

  ```
{'thought_dernier': (9103, 896), 'thought_moyenne': (9103, 896), 'rsn_dernier': (9103, 120), 'rsn_moyenne': (9103, 120)}
thought_dernier
  gold_requete_rsn_fait    top1=0.2800 top5=0.8000 mrr=0.5063
  gold_question_fait       top1=0.0476 top5=0.1429 mrr=0.1339
  reel61_texte_rsn         top1=0.0328 top5=0.1311 mrr=0.1088
  naturel300_texte_rsn     top1=0.0100 top5=0.0267 mrr=0.0307
  holdout_question_fait    top1=0.1667 top5=0.2778 mrr=0.2351
thought_moyenne
  gold_requete_rsn_fait    top1=0.0800 top5=0.3200 mrr=0.2141
  gold_question_fait       top1=0.0952 top5=0.2857 mrr=0.2065
  reel61_texte_rsn         top1=0.1639 top5=0.4098 mrr=0.2827
  naturel300_texte_rsn     top1=0.0800 top5=0.1600 mrr=0.1298
  holdout_question_fait    top1=0.0556 top5=0.2778 mrr=0.2163
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path(\"tools/n2_plongement_probe.py\")\ns=p.read_text(encoding=\"utf-8\")\ns=s.replace('''                    mlp_out, mlp_obj = entrainer_et_evaluer_mlp(\n                        Xtr, Ytr, … [2067 caractères tronqués]`

  ```
ok True True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sleep 90 && cat work/n2-plongement-probe/extraction.log && ls -lh work/n2-plongement-probe/*.npz", "description": "Wait for extraction to finish next checkpoints"}`

  ```
[still running after 60000ms; moved to background job bash-1589]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && cat work/n2-plongement-probe/extraction.log && ls -lh work/n2-plongement-probe/*.npz", "description": "Check extraction log and cached embeddings"}`

  ```
jeu 17 déc 2026 10:03:08 EST
  q28_base: 9103 textes, 81.6 s
  q28_gabarits_16k: 9103 textes, 79.1 s
-rw-r--r--. 1 stephane stephane 71M 17 déc 10:00 work/n2-plongement-probe/emb_q28_base.npz
-rw-r--r--. 1 stephane stephane 71M 17 déc 10:01 work/n2-plongement-probe/emb_q28_gabarits_16k.npz
  ```

- **job_output** `{"job_id": "bash-1547", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-1547 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py extraire --device cuda:1 > work/n2-plongement-probe/extraction.log 2>&1) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Extraction terminée ; évaluation des probes ridge (aperçu sans MLP)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement-probe/extraction.log && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --sans-mlp --json work/n2-plongement-probe/ridge-preview.json > work/n2-plongement-probe/eval_ridge.log 2>&1", "descri … [72 caractères tronqués]`

  ```
started background job bash-1597
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sleep 20; date; cat work/n2-plongement-probe/extraction.log; tail -20 work/n2-plongement-probe/eval_ridge.log; ls -lh work/n2-plongement-probe/ridge-preview.json 2>/dev/null", "description": "Monitor ridge eval progress"}`

  ```
jeu 17 déc 2026 10:03:40 EST
  q28_base: 9103 textes, 81.6 s
  q28_gabarits_16k: 9103 textes, 79.1 s
  q28_nat_mix_16k: 9103 textes, 79.1 s
{
 "textes": 9103,
 "decontamination": {
  "naturel_train": {
   "lignes_vues": 2000,
   "exclues": 0,
   "n": 2000
  },
  "naturel_val": {
   "lignes_vues": 300,
   "exclues": 0,
   "n": 300
  },
  "synthetique_train": {
   "lignes_vues": 1557,
   "lignes_exclues_texte": 0,
   "lignes_exclues_fait": 23,
   "requetes_exclues_fuite": 19,
   "questions_exclues_fuite": 34,
   "n_requete": 1500,
   "n_question": 1500
  },
  "synthetique_val": {
   "lignes_vues": 318,
   "lignes_exclues_texte": 0,
   "lignes_exclues_fait": 4,
   "requetes_exclues_fuite": 3,
   "questions_exclues_fuite": 14,
   "n_requete": 300,
   "n_question": 300
  },
  "faits_interdits_gold": 34,
  "faits_interdits_holdout": 30,
  "textes_interdits": 878
 }
}
[exit code: 2]
  ```

### 👤 Utilisateur

background job bash-1589 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sleep 90 && cat work/n2-plongement-probe/extraction.log && ls -lh work/n2-plongement-probe/*.npz) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sleep 30; date; tail -20 work/n2-plongement-probe/eval_ridge.log; ls -lh work/n2-plongement-probe/ridge-preview.json 2>/dev/null; ps -o pid,etime,pcpu,cmd -C python | grep n2_plongement_probe", "description": "Wait and check ridge ev … [13 caractères tronqués]`

  ```
jeu 17 déc 2026 10:04:17 EST
 681135       00:59 2666 /home/stephane/gpu-env/bin/python tools/n2_plongement_probe.py eval --sans-mlp --json work/n2-plongement-probe/ridge-preview.json
  ```

- **job_output** `{"job_id": "bash-1597", "wait": true, "timeout_ms": 120000}`

  ```
q28_base: 9103 textes, 81.6 s
  q28_gabarits_16k: 9103 textes, 79.1 s
  q28_nat_mix_16k: 9103 textes, 79.1 s
{
 "textes": 9103,
 "decontamination": {
  "naturel_train": {
   "lignes_vues": 2000,
   "exclues": 0,
   "n": 2000
  },
  "naturel_val": {
   "lignes_vues": 300,
   "exclues": 0,
   "n": 300
  },
  "synthetique_train": {
   "lignes_vues": 1557,
   "lignes_exclues_texte": 0,
   "lignes_exclues_fait": 23,
   "requetes_exclues_fuite": 19,
   "questions_exclues_fuite": 34,
   "n_requete": 1500,
   "n_question": 1500
  },
  "synthetique_val": {
   "lignes_vues": 318,
   "lignes_exclues_texte": 0,
   "lignes_exclues_fait": 4,
   "requetes_exclues_fuite": 3,
   "questions_exclues_fuite": 14,
   "n_requete": 300,
   "n_question": 300
  },
  "faits_interdits_gold": 34,
  "faits_interdits_holdout": 30,
  "textes_interdits": 878
 }
}
[status: running]
  ```

- **job_output** `{"job_id": "bash-1597", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement-probe/eval_ridge.log", "description": "Print ridge evaluation results"}`

  ```
évalué q28_base
évalué q28_gabarits_16k
évalué q28_nat_mix_16k
écrit /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-plongement-probe/ridge-preview.json en 201.0 s
  TF-IDF gold_requete_rsn_fait    top1=0.080 MRR=0.346
  TF-IDF gold_question_fait       top1=0.000 MRR=0.309
  TF-IDF reel61_texte_rsn         top1=0.984 MRR=0.992
  TF-IDF naturel300_texte_rsn     top1=1.000 MRR=1.000
  TF-IDF holdout_question_fait    top1=0.000 MRR=0.279
  q28_base         thought_dernier  reel61_texte_rsn         ridge λ=1000    top1=0.066 MRR=0.137
  q28_base         thought_dernier  naturel300_texte_rsn     ridge λ=1000    top1=0.003 MRR=0.025
  q28_base         thought_dernier  gold_requete_rsn_fait    ridge λ=100     top1=0.240 MRR=0.463
  q28_base         thought_dernier  gold_question_fait       ridge λ=1       top1=0.286 MRR=0.456
  q28_base         thought_dernier  holdout_question_fait    ridge λ=1       top1=0.333 MRR=0.479
  q28_base         thought_moyenne  reel61_texte_rsn         ridge λ=1       top1=0.738 MRR=0.825
  q28_base         thought_moyenne  naturel300_texte_rsn     ridge λ=1       top1=0.590 MRR=0.659
  q28_base         thought_moyenne  gold_requete_rsn_fait    ridge 
… [5126 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"work/n2-plongement-probe/ridge-preview.json\"))\nprint(\"verification_natif\", r[\"verification_natif\"])\nprint(\"donnees\", json.dumps(r[\"donnees\"], ensure_ascii=False, indent=1)) … [951 caractères tronqués]`

  ```
verification_natif {'verifie': True, 'n_compare': 24, 'ecart_max': 0.0}
donnees {
 "n_textes_uniques": 9103,
 "paires_train": {
  "naturel": 2000,
  "synthetique_requete": 1500,
  "synthetique_question": 1500
 },
 "paires_val": {
  "naturel": 3,
  "synthetique_requete": 3,
  "synthetique_question": 3
 },
 "taches": {
  "gold_requete_rsn_fait": {
   "n_requetes": 25,
   "n_docs": 34
  },
  "gold_question_fait": {
   "n_requetes": 21,
   "n_docs": 34
  },
  "reel61_texte_rsn": {
   "n_requetes": 61,
   "n_docs": 61
  },
  "naturel300_texte_rsn": {
   "n_requetes": 300,
   "n_docs": 300
  },
  "holdout_question_fait": {
   "n_requetes": 18,
   "n_docs": 30
  }
 }
}
q28_base         thought_moyenne  reel61_texte_rsn       top1=0.738 mrr=0.825 top5=0.934 | hasard=0.016/0.077 permTest=0.016/0.075 | permTrain=0.026/0.087 | eu=0.721/0.807
q28_base         thought_moyenne  naturel300_texte_rsn   top1=0.590 mrr=0.659 top5=0.730 | hasard=0.003/0.021 permTest=0.004/0.021 | permTrain=0.006/0.022 | eu=0.583/0.657
q28_base         thought_moyenne  gold_question_fait     top1=0.286 mrr=0.452 top5=0.667 | hasard=0.031/0.124 permTest=0.029/0.123 | permTrain=0.019/0.126 | eu=0.286/0.474
q28_base     
… [7210 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python - <<'PY'\nimport json, time, numpy as np, sys\nsys.path.insert(0,'.')\nfrom tools.n2_plongement_probe import EspaceTextes, _tache_depuis_paires, _construire_tache_test, MLP1, predire, scores_cosinus, … [1166 caractères tronqués]`

  ```
time 4.89 backend torch best epoch 50 val 0.014847750775516033
reel61_texte_rsn 0.5081967213114754 0.633607279494451
naturel300_texte_rsn 0.4533333333333333 0.5523505444321887
  ```

### 🤖 Assistant

Next I’ll fix the validation-pair count reporting in `tools/n2_plongement_probe.py` so it uses the actual pair counts, then verify the mapping.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path(\"tools/n2_plongement_probe.py\")\ns=p.read_text(encoding=\"utf-8\")\ns=s.replace('''            \"paires_train\": {k: len(v) for k, v in trains.items()},\n            \"paires_val\":  … [423 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path(\"tools/n2_plongement_probe.py\")\ns=p.read_text(encoding=\"utf-8\")\ns=s.replace('paires[k.replace(\"_train\", \"_val\")] for k in trains', 'paires[f\"{k}_val\"] for k in trains')\np. … [293 caractères tronqués]`

  ```
started background job bash-1629
  ```

### 🤖 Assistant

⏵ Évaluation complète en cours (ridge + MLP) ; préparation du rapport comparatif

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && tail -5 work/n2-plongement-probe/eval.log && ps -o pid,etime,pcpu,cmd -C python | grep n2_plongement_probe", "description": "Check full evaluation progress"}`

  ```
jeu 17 déc 2026 10:08:04 EST
                        graine=a.graine, checkpoints=ckpts, taches_noms=a.tache)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", line 852, in executer_eval
    "paires_val": {k: len(paires[k.replace("_train", "_val")]) for k in trains},
                          ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'naturel'
[exit code: 1]
  ```

### 👤 Utilisateur

background job bash-1629 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'
import pathlib
p=pathlib.Path("tools/n2_plongement_probe.py")
s=p.read_text(encoding="utf-8")
s=s.replace('paires[k.replace("_train", "_val")] for k in trains', 'paires[f"{k}_val"] for k in trains')
p.write_text(s,encoding="utf-8")
print("ok")
PY
PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json > work/n2-plongement-probe/eval.log 2>&1) finished [status: completed, exit code: 1]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"paires_val\" tools/n2_plongement_probe.py", "description": "Locate paires_val line"}`

  ```
852:            "paires_val": {k: len(paires[k.replace("_train", "_val")]) for k in trains},
  ```

### 🤖 Assistant

Next I'll fix the `paires_val` lookup to key directly on `{k}_val`, then restart the full ridge and MLP evaluation in the background.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", "old_string": "            \"paires_val\": {k: len(paires[k.replace(\"_train\", \"_val\")]) for k in trains},", "new_string": "            \"paires_val\": {k: len(paires[f\"{k}_val\"]) for k in trains},"}`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py": file changed since it was read — re-read the file, then retry
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json > work/n2-plongement-probe/eval.log 2>&1", "description": "Run full probe evaluation with ridge and MLP", "run_in_background" … [7 caractères tronqués]`

  ```
started background job bash-1632
  ```

- **job_kill** `{"job_id": "bash-1632", "reason": "Restart after metadata fix"}`

  ```
job bash-1632 had already finished [status: completed, exit code: 1]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", "offset": 845, "limit": 15}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py</path>
<type>file</type>
<content>
845:             "tirages_perm": tirages_perm,
846:             "graine": graine,
847:         },
848:         "decontamination": jeux.get("decontamination", {}),
849:         "donnees": {
850:             "n_textes_uniques": len(textes),
851:             "paires_train": {k: len(v) for k, v in trains.items()},
852:             "paires_val": {k: len(paires[k.replace("_train", "_val")]) for k in trains},
853:             "taches": {t["nom"]: {"n_requetes": len(t["requetes"]),
854:                                   "n_docs": len(t["docs"])} for t in taches},
855:         },
856:         "baseline_tfidf": baseline,
857:         "resultats": {},
858:     }
859:     res_natif_global = {}

(Showing lines 845-859 of 999. Use offset=860 to continue.)
</content>
  ```

### 👤 Utilisateur

background job bash-1632 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json > work/n2-plongement-probe/eval.log 2>&1) finished [status: completed, exit code: 1]. Read its output with job_output.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py", "old_string": "            \"paires_val\": {k: len(paires[k.replace(\"_train\", \"_val\")]) for k in trains},", "new_string": "            \"paires_val\": {k: len(paires[f\"{k}_val\"]) for k in trains},"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_plongement_probe.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. ~/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json > work/n2-plongement-probe/eval.log 2>&1", "description": "Run full probe evaluation with ridge and MLP", "run_in_background" … [7 caractères tronqués]`

  ```
started background job bash-1636
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && tail -5 work/n2-plongement-probe/eval.log && ps -o pid,etime,pcpu,cmd -C python | grep n2_plongement_probe", "description": "Check full eval progress"}`

  ```
jeu 17 déc 2026 10:08:55 EST
 683652       00:26 2012 /home/stephane/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement.json\"))\nfor n,c in r[\"checkpoints\"].items():\n    print(n, c[\"chemin\"], c[\"sha256\"], c[\"taille_octets\"], c[\"parametres\"], c[\"config\"])\nPY\ndate; t … [102 caractères tronqués]`

  ```
q28_base work/nuit-26-11/q28.pt eb9606b1e51b8446f5bd24498437ae9c0d17595182d0c34883a1b720ec5ec52e 567776365 141935400 {'d_model': 896, 'n_blocks': 6, 'n_heads': 4, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'rsn_dim': 120}
q28_gabarits_16k work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt 05674880f16cad0e49726ee2a116ce021192a1346a97569bd882f193ff02b57c 567786439 141935400 {'d_model': 896, 'n_blocks': 6, 'n_heads': 4, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'rsn_dim': 120}
q28_nat_mix_16k work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt 6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252 567787966 141935400 {'d_model': 896, 'n_blocks': 6, 'n_heads': 4, 'window': 256, 'max_pos': 2048, 'thought_steps': 2, 'rsn_dim': 120}
jeu 17 déc 2026 10:09:21 EST
  ```

- **job_output** `{"job_id": "bash-1636", "wait": true, "timeout_ms": 180000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && tail -5 work/n2-plongement-probe/eval.log && ps -o pid,etime,pcpu,cmd -C python | grep n2_plongement_probe", "description": "Check eval progress after wait"}`

  ```
jeu 17 déc 2026 10:12:47 EST
évalué q28_base
évalué q28_gabarits_16k
 683652       04:18 2317 /home/stephane/gpu-env/bin/python tools/n2_plongement_probe.py eval --json reports/n2-plongement-probe.json
  ```

- **job_output** `{"job_id": "bash-1636", "wait": true, "timeout_ms": 150000}`

  ```
(no new output)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2-plongement-probe/eval.log | head -80 && echo \"--- tail\" && tail -20 work/n2-plongement-probe/eval.log && ls -lh reports/n2-plongement-probe.json", "description": "Inspect full eval log and results"}`

  ```
évalué q28_base
évalué q28_gabarits_16k
évalué q28_nat_mix_16k
écrit /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-plongement-probe.json en 290.6 s
  TF-IDF gold_requete_rsn_fait    top1=0.080 MRR=0.346
  TF-IDF gold_question_fait       top1=0.000 MRR=0.309
  TF-IDF reel61_texte_rsn         top1=0.984 MRR=0.992
  TF-IDF naturel300_texte_rsn     top1=1.000 MRR=1.000
  TF-IDF holdout_question_fait    top1=0.000 MRR=0.279
  q28_base         thought_dernier  reel61_texte_rsn         ridge λ=1000    top1=0.066 MRR=0.137
  q28_base         thought_dernier  naturel300_texte_rsn     ridge λ=1000    top1=0.003 MRR=0.025
  q28_base         thought_dernier  gold_requete_rsn_fait    ridge λ=100     top1=0.240 MRR=0.463
  q28_base         thought_dernier  gold_question_fait       ridge λ=1       top1=0.286 MRR=0.456
  q28_base         thought_dernier  holdout_question_fait    ridge λ=1       top1=0.333 MRR=0.479
  q28_base         thought_dernier  reel61_texte_rsn         MLP          top1=0.016 MRR=0.085
  q28_base         thought_dernier  naturel300_texte_rsn     MLP          top1=0.003 MRR=0.022
  q28_base         thought_dernier  gold_requete_rsn_fait    MLP          top1=0.280
… [8110 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement-probe.json\"))\nprint(\"verif\", r[\"verification_natif\"])\nprint(\"donnees\", json.dumps(r[\"donnees\"], ensure_ascii=False))\nprint(\"baseline\", json.dumps(r … [2542 caractères tronqués]`

  ```
verif {'verifie': True, 'n_compare': 24, 'ecart_max': 0.0}
donnees {"n_textes_uniques": 9103, "paires_train": {"naturel": 2000, "synthetique_requete": 1500, "synthetique_question": 1500}, "paires_val": {"naturel": 300, "synthetique_requete": 300, "synthetique_question": 300}, "taches": {"gold_requete_rsn_fait": {"n_requetes": 25, "n_docs": 34}, "gold_question_fait": {"n_requetes": 21, "n_docs": 34}, "reel61_texte_rsn": {"n_requetes": 61, "n_docs": 61}, "naturel300_texte_rsn": {"n_requetes": 300, "n_docs": 300}, "holdout_question_fait": {"n_requetes": 18, "n_docs": 30}}}
baseline {"gold_requete_rsn_fait": {"methode": "tfidf_mots", "n": 25, "m": 34, "top1": 0.08, "top5": 0.6, "mrr": 0.3462, "hasard": {"n": 25, "m": 34, "top1": 0.0329, "top5": 0.1619, "mrr": 0.1288}, "permute": {"tirages": 20, "graine": 0, "top1": 0.04, "top1_ecart_type": 0.0335, "top5": 0.174, "top5_ecart_type": 0.0623, "mrr": 0.1364, "mrr_ecart_type": 0.037}}, "gold_question_fait": {"methode": "tfidf_mots", "n": 21, "m": 34, "top1": 0.0, "top5": 0.8571, "mrr": 0.3088, "hasard": {"n": 21, "m": 34, "top1": 0.0308, "top5": 0.1532, "mrr": 0.1244}, "permute": {"tirages": 20, "graine": 0, "top1": 0.0381, "top1_ecart_type"
… [9811 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement-probe.json\"))\ntaches=[\"gold_requete_rsn_fait\",\"gold_question_fait\",\"reel61_texte_rsn\",\"naturel300_texte_rsn\",\"holdout_question_fait\"]\ndef rows_for(m … [1891 caractères tronqués]`

  ```
### natif
gold_requete_rsn_fait    q28_gabarits_16k thought_dernier extra=None top1=0.4400 top5=0.6800 mrr=0.5737 hasard=0.033/0.129 permT=0.028/0.128
gold_question_fait       q28_nat_mix_16k  rsn_moyenne     extra=None top1=0.1429 top5=0.2857 mrr=0.2312 hasard=0.031/0.124 permT=0.045/0.139
reel61_texte_rsn         q28_gabarits_16k thought_moyenne extra=None top1=0.3770 top5=0.6066 mrr=0.4938 hasard=0.016/0.077 permT=0.020/0.079
naturel300_texte_rsn     q28_nat_mix_16k  thought_moyenne extra=None top1=0.1800 top5=0.3800 mrr=0.2741 hasard=0.003/0.021 permT=0.002/0.020
holdout_question_fait    q28_gabarits_16k rsn_moyenne     extra=None top1=0.1667 top5=0.5000 mrr=0.3163 hasard=0.046/0.161 permT=0.036/0.152

### ridge
gold_requete_rsn_fait    q28_gabarits_16k thought_moyenne extra=0.1 top1=0.4000 top5=0.7600 mrr=0.5708 hasard=0.033/0.129 permT=0.026/0.124 permTr=0.024/0.111
gold_question_fait       q28_nat_mix_16k  thought_dernier extra=100.0 top1=0.5714 top5=0.9524 mrr=0.7243 hasard=0.031/0.124 permT=0.041/0.137 permTr=0.019/0.097
reel61_texte_rsn         q28_base         thought_moyenne extra=1.0 top1=0.7377 top5=0.9344 mrr=0.8253 hasard=0.016/0.077 permT=0.016/0.075 permTr=0.026/0
… [2841 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement-probe.json\"))\nmaxd=0; detail=None; n=0\nfor ck,par in r[\"resultats\"].items():\n    for cle,bloc in par.items():\n        for meth in [\"natif\",\"ridge\",\"m … [987 caractères tronqués]`

  ```
max |permute test - hasard| 0.0714 ('q28_nat_mix_16k', 'rsn_moyenne', 'ridge', 'holdout_question_fait', 'top5', 0.15, 0.2214) comparisons 540
max top1 diff (0.0213, 'q28_nat_mix_16k', 'thought_dernier', 'ridge', 'holdout_question_fait', 0.025, 0.0463)
  ```

### 🤖 Assistant

⏵ Finalisation des résultats et rédaction du rapport/JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\np=\"reports/n2-plongement-probe.json\"\nr=json.load(open(p))\ntaches=[\"gold_requete_rsn_fait\",\"gold_question_fait\",\"reel61_texte_rsn\",\"naturel300_texte_rsn\",\"holdout_question_fait\"]\nbest={}   … [9339 caractères tronqués]`

  ```
JSON finalisé: reports/n2-plongement-probe.json

 gold_requete_rsn_fait 25 34 TFIDF 0.08 0.6 0.3462 hasard 0.0329 0.1288
  natif q28_gabarits_16k thought_dernier None top1/top5/mrr 0.44 0.68 0.5737 permT 0.028 0.128 permTr None None
  ridge q28_gabarits_16k thought_moyenne 0.1 top1/top5/mrr 0.4 0.76 0.5708 permT 0.026 0.1241 permTr 0.024 0.1111
  mlp q28_nat_mix_16k thought_moyenne 27 top1/top5/mrr 0.4 0.88 0.607 permT 0.034 0.1255 permTr 0.04 0.1132

 gold_question_fait 21 34 TFIDF 0.0 0.8571 0.3088 hasard 0.0308 0.1244
  natif q28_nat_mix_16k rsn_moyenne None top1/top5/mrr 0.1429 0.2857 0.2312 permT 0.0452 0.1388 permTr None None
  ridge q28_nat_mix_16k thought_dernier 100.0 top1/top5/mrr 0.5714 0.9524 0.7243 permT 0.0405 0.1371 permTr 0.019 0.0972
  mlp q28_gabarits_16k thought_dernier 29 top1/top5/mrr 0.381 0.9048 0.607 permT 0.0405 0.1293 permTr 0.0476 0.1332

 reel61_texte_rsn 61 61 TFIDF 0.9836 1.0 0.9918 hasard 0.0164 0.077
  natif q28_gabarits_16k thought_moyenne None top1/top5/mrr 0.377 0.6066 0.4938 permT 0.0197 0.0789 permTr None None
  ridge q28_base thought_moyenne 1.0 top1/top5/mrr 0.7377 0.9344 0.8253 permT 0.0156 0.0755 permTr 0.0262 0.0873
  mlp q28_base thought_m
… [895 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement-probe.json\"))\nfor t in [\"gold_question_fait\",\"holdout_question_fait\"]:\n    print(\"==\",t)\n    for ck,par in r[\"resultats\"].items():\n        for cle,b … [234 caractères tronqués]`

  ```
== gold_question_fait
q28_base thought_dernier 0.0476 0.1339
q28_base thought_moyenne 0.0952 0.2065
q28_gabarits_16k thought_dernier 0.0 0.1319
q28_gabarits_16k thought_moyenne 0.0952 0.1825
q28_nat_mix_16k thought_dernier 0.0476 0.1271
q28_nat_mix_16k thought_moyenne 0.0952 0.2044
== holdout_question_fait
q28_base thought_dernier 0.1667 0.2351
q28_base thought_moyenne 0.0556 0.2163
q28_gabarits_16k thought_dernier 0.1111 0.1936
q28_gabarits_16k thought_moyenne 0.0556 0.2803
q28_nat_mix_16k thought_dernier 0.0556 0.1558
q28_nat_mix_16k thought_moyenne 0.0556 0.2421
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement-probe.md", "content": "# N2 plongement — probe légère sur les états poolés q28\n\n**Ligne N** · **Verdict** : ⚠️ **signal N2 linéairement accessible mais non compétitif avec la\nsurface pour texte→RSN ; posi … [11014 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-plongement-probe.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale (tests, JSON, fichiers modifiés)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/tests/test_n2_plongement_probe.py && ~/gpu-env/bin/python tools/tests/test_n2_plongement_probe.py && python3 tools/tests/test_n2_plongement.py && python3 - <<'PY'\nimport json\nr=json.load(open(\"reports/n2-plongement-p … [977 caractères tronqués]`

  ```
OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée
OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté
OK contrôle permuté déterministe sur petite matrice
OK MLP 1 couche (numpy, torch absent) : cos=0.986
OK probe retrieval : top1=1.00 MRR=1.00 ; cibles permutées top1=0.12 MRR=0.29
N2 plongement probe : 5/5 tests (CPU)
OK ridge fermé : exactitude, intercept, λ fort, grille, cible permutée
OK scores/métriques : cosinus/euclidien, top-1/top-5/MRR, hasard, permuté
OK contrôle permuté déterministe sur petite matrice
OK MLP 1 couche : numpy cos=0.986, torch cos=0.984
OK probe retrieval : top1=1.00 MRR=1.00 ; cibles permutées top1=0.12 MRR=0.29
N2 plongement probe : 5/5 tests (CPU)
OK sérialisation : faits, faits triés, requête canonique, normalisation
OK pooling : dernier vs moyenne, padding ignoré, erreurs, normalisation L2
OK cosinus + métriques : top-1/top-5/MRR, multi-cibles, hors top-5
OK hasard analytique (exhaustif m=4) + contrôle permuté déterministe
OK baseline TF-IDF : rangs corrects, OOV nul, tokenisation
OK 4 tâches : 25/34, 21/34, 61/61, 300/300, cibles valides, <=256 octets
N2 plongement : 6/6 tests (sans torch, CPU)
schema OK
verd
… [717 caractères tronqués]
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Mission N2 probe terminée (~35 min). Aucun fichier interdit touché, aucun git add/commit/push.\n\nFICHIERS CRÉÉS\n- tools/n2_plongement_probe.py\n- tools/tests/test_n2_plongement_probe.py\n- reports/rapport-n2-plongement-probe.md\n- re … [4956 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Mission terminée — livrables écrits et transmis au parent

**Fichiers créés**
- `tools/n2_plongement_probe.py`
- `tools/tests/test_n2_plongement_probe.py`
- `reports/rapport-n2-plongement-probe.md`
- `reports/n2-plongement-probe.json`
- `work/n2-plongement-probe/` (jeux, embeddings en cache, logs)

**Tableau comparatif** (meilleure config ; top-1 / top-5 / MRR ; contrôles top-1/MRR)

| tâche | TF-IDF | natif | **ridge** | **MLP** | permuté test | cibles permutées |
|---|---|---|---|---|---|---|
| `gold_requete_rsn_fait` | 0,080/0,600/0,346 | 0,440/0,680/0,574 | 0,400/0,760/0,571 | 0,400/0,880/0,607 | 0,034/0,126 | 0,040/0,113 |
| `gold_question_fait` | 0,000/0,857/0,309 | 0,143/0,286/0,231 | **0,571/0,952/0,724** | 0,381/0,905/0,607 | 0,041/0,137 | 0,019/0,097 |
| `holdout_question_fait` | 0,000/0,833/0,279 | 0,167/0,500/0,316 | **0,500/0,778/0,632** | 0,444/0,722/0,599 | 0,033/0,154 | 0,067/0,170 |
| `reel61_texte_rsn` | 0,984/1,000/0,992 | 0,377/0,607/0,494 | 0,738/0,934/0,825 | 0,508/0,803/0,634 | 0,016/0,075 | 0,026/0,087 |
| `naturel300_texte_rsn` | 1,000/1,000/1,000 | 0,180/0,380/0,274 | 0,590/0,730/0,659 | 0,493/0,663/0,577 | 0,004/0,021 | 0,006/0,022 |

**Verdict** : signal N2 linéairement accessible mais **non compétitif avec TF-IDF** sur texte→RSN ; **positif borné** sur question→fait en domaine synthétique ; pas de gain net top-1 sur requête RSN→fait vs natif dernier. `head_rsn` (120 d) est sous `thought` (896 d). Contrôles au bruit ; cosinus natif recalculé exact (24/24, écart 0,0).

**Tests** : `test_n2_plongement_probe.py` 5/5 (python3 et gpu-env torch), `test_n2_plongement.py` 6/6. Aucun fichier interdit modifié, aucun git add/commit/push.

