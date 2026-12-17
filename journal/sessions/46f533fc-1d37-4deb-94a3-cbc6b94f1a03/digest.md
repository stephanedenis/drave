# Session DSH — relecture

- identifiant : `46f533fc-1d37-4deb-94a3-cbc6b94f1a03`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:46:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : prototyper et mesurer un DÉCODAGE STRUCTURÉ/CONTRAINT pour le N1 neural q28 (format compact RSN1|role=forme>cible;...).

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_rsn.py ni tools/n1_neural_naturel.py (d'autres y travaillent) ; crée tools/n1_neural_decode.py et tools/tests/test_n1_neural_decode.py ; tes sorties/JSON dans work/n1-decode/ uniquement. Ne tue aucun processus. Utilise ~/gpu-env/bin/python pour torch (GPU disponibles ; ne monopolise pas plus d'un GPU à la fois).

OBJECTIF :
1. Lire tools/n1_neural_rsn.py (format RSN1, generer_greedy_lot, evaluer_modele, lire_compact, rendre_compact, _charger) et tools/native_model.py.
2. Implémenter dans tools/n1_neural_decode.py :
   - un vérificateur/décodeur d'état de grammaire RSN1 (préfixe valide `RSN1|`, items `role=forme>cible` séparés par `;`, fin de ligne `\n`, caractères interdits exclus) ;
   - une génération **greedy contrainte** (masque des octets autorisés à chaque pas selon l'état de grammaire) et une **recherche par faisceau** (beam search, ex. largeur 2–4) avec score log-probabilité du modèle, qui produisent toujours/plus souvent une sortie parsable et canonique (rôles triés) ; prévoir un repli greedy standard si nécessaire ;
   - une fonction d'évaluation qui compare greedy standard vs greedy contraint vs beam sur un jeu JSONL (exact, parse, F1 faits), en réutilisant les définitions de tools/n1_neural_rsn.py, et une CLI simple `--modele ... --data ... --mode greedy|contraint|beam --limite N --json ...`.
3. Écrire un test pur (sans GPU si possible) de la grammaire/masque/parse sur des chaînes valides/invalides et un mini test de beam sur un modèle factice ou mock.
4. Mesurer avec un checkpoint existant (ne pas entraîner) sur GPU :
   - work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt (meilleur compromis naturel) sur work/n1-neural/test_reel_64.jsonl (61) et sur work/n1-neural/corpus_naturel/test.jsonl limité à 100 ou 200 ;
   - compare greedy standard vs contraint vs beam (si beam trop lent, limite 61/100), enregistre work/n1-decode/decode_results.json avec n/exact/parse/F1/temps par mode.
   - Vérifie aussi que le décodage contraint ne dégrade pas le parse et rapporte les gains/pertes.
5. Si le temps le permet, teste un 2e checkpoint (work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt sur test_reel_64), sans dépasser ~60 min au total.

Livrable final : fichiers créés, résultats chiffrés exact/parse/F1 par mode/jeu, durée, test, limites (le décodage contraint ne change pas le contenu sémantique si le modèle est déjà valide). Signale les blocages.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Inspection des fichiers N1 et des données avant implémentation

- **bash** `{"command": "ls -la tools/ | head -50; echo \"---\"; ls -la work/n1-neural/ckpt/ 2>/dev/null | head -30; echo \"---\"; ls -la work/n1-neural/ 2>/dev/null | head -40; echo \"---\"; ls -la work/n1-neural/test_reel_64.jsonl work/n1-neural/corpus_naturel/test.jsonl 2>/dev/null; wc -l work/n1-neural/test … [125 caractères tronqués]`

  ```
total 7480
drwxr-xr-x. 1 stephane stephane  23406 16 déc 12:22 .
drwxr-xr-x. 1 stephane stephane    786 11 déc 09:52 ..
-rw-------. 1 stephane stephane   8428 24 oct 21:16 adaptateur_langue.py
drwxr-xr-x. 1 stephane stephane    134 23 nov 13:15 agent-local
-rwx--x--x. 1 stephane stephane  11640  1 oct 04:21 aiguille.py
-rw-r--r--. 1 stephane stephane  80950 19 oct 14:33 aligneur_litteraire.py
-rw-------. 1 stephane stephane   7797  6 oct 22:04 amplification.py
-rw-------. 1 stephane stephane   3848 21 oct 00:56 analyse_alignement.py
-rwx--x--x. 1 stephane stephane   8850  1 oct 17:40 analyse_empreinte.py
-rw-------. 1 stephane stephane   4614  2 oct 17:28 analyse_engram.py
-rwx--x--x. 1 stephane stephane  11086  1 oct 20:13 analyse_experts_statique.py
-rwxr-xr-x. 1 stephane stephane   5449  3 oct 04:19 analyse_flux.py
-rwx--x--x. 1 stephane stephane   6767  3 oct 09:42 analyse_hc.py
-rw-------. 1 stephane stephane   6681 20 oct 08:52 analyse_litteraire.py
-rwx--x--x. 1 stephane stephane   6364  3 oct 08:11 analyse_octets_par_jeton.py
-rwx--x--x. 1 stephane stephane   6029  3 oct 11:51 analyse_reutilisation_experts.py
-rw-------. 1 stephane stephane   5049  3 oct 13:04 analyse_union
… [7383 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv 2>/dev/null; echo \"---\"; ls -la ~/gpu-env/bin/python 2>/dev/null; ~/gpu-env/bin/python -c \"import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count())\" 2>&1 | tai … [69 caractères tronqués]`

  ```
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 1155 MiB, 16384 MiB, 9 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %
---
lrwxrwxrwx. 1 stephane stephane 7 31 jui 08:53 /home/stephane/gpu-env/bin/python -> python3
2.11.0+cu130 True 2
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_neural_rsn.py — N1 neural : le natif q28 apprend surface → RSN (format compact).
3: 
4: LE BUT. Le modèle natif à trois niveaux utilise le bloc de langue classique en N1. Ici on
5: prépare le **remplacement neural** : un corpus synthétique de phrases simples, leur RSN
6: neutre (prédications `role/forme/cible`), et un SFT de `drave-n0` (q28 142 M / 34 M) sur
7: `Q: phrase\\nR: RSN1|role=forme>cible;...` avec terminateur `\\n`.
8: 
9: CE QUI EST MESURÉ. Le corpus (par gabarit), l'apprentissage (perte), et sur des jeux tenus à
10: l'écart — aléatoire, lexical (mots jamais vus), gabarit tenu (sans `est_lieu`) — le taux de
11: sorties parsables, l'exactitude structurelle et le F1 des faits (role, forme, cible), avec la
12: référence classique et le contrôle q28 de base (sans SFT).
13: 
14: USAGE.
15:   python3 tools/n1_neural_rsn.py corpus --sortie work/n1-neural/corpus
16:   python3 tools/n1_neural_rsn.py sft --init work/nuit-26-11/q28.pt --train ... --sortie ...
17:   python3 tools/n1_neural_rsn.py eval --modele ... --data ... --json ...
1
… [50428 caractères tronqués]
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

### 🤖 Assistant

⏵ Lecture des données, du normaliseur et des checkpoints

- **bash** `{"command": "head -c 1500 work/n1-neural/test_reel_64.jsonl; echo; echo \"===\"; head -c 1200 work/n1-neural/corpus_naturel/test.jsonl; echo; echo \"===\"; cat work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json 2>/dev/null | head -80; echo \"===\"; ls work/n1-neural/ckpt/ | grep -E \"nat|g … [74 caractères tronqués]`

  ```
{"id": "reel-00", "texte": "Le chat de la voisine qui dort sur le toit se réveille.", "corps": [{"type": "predication", "role": "agent", "forme": "le chat", "cible": "réveille"}, {"type": "predication", "role": "possession", "forme": "de la voisine", "cible": "réveille"}, {"type": "predication", "role": "predicat", "forme": "se réveille", "cible": "voisine"}, {"type": "predication", "role": "qualite", "forme": "qui dort sur le toit", "cible": "voisine"}, {"type": "predication", "role": "qualité", "forme": "qui dort sur le toit se réveille", "cible": "réveille"}], "compact": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille", "template": "reel"}
{"id": "reel-01", "texte": "J'ai vu l'homme avec le télescope.", "corps": [{"type": "predication", "role": "agent", "forme": "j'ai", "cible": "vu"}, {"type": "predication", "role": "attribut", "forme": "avec le télescope", "cible": "vu"}, {"type": "predication", "role": "patient", "forme": "l'homme", "cible": "vu"}], "compact": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu", "template": "reel
… [3117 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def normaliser\\|class RefusSurface\" -A 25 tools/modele_natif_3niveaux.py | head -70; echo \"===\"; sed -n '1,120p' tools/n1_neural_naturel.py", "description": "Read normaliser definition and natural module header"}`

  ```
51:def normaliser(texte: str) -> str:
52-    s = unicodedata.normalize("NFC", str(texte)).strip().lower()
53-    s = re.sub(r"[.,!?;:]+$", "", s)
54-    s = re.sub(r"\s+", " ", s)
55-    return s
56-
57-
58-def empreinte(obj) -> str:
59-    c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
60-    return hashlib.sha256(c.encode("utf-8")).hexdigest()
61-
62-
63:class RefusSurface(ValueError):
64-    pass
65-
66-
67-class N1Surface:
68-    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
69-    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""
70-
71-    def __init__(self) -> None:
72-        self._analyseur = bl.Heuristique()
73-
74-    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
75-        if not isinstance(texte, str) or not texte.strip():
76-            raise RefusSurface("surface vide")
77-        a = self._analyseur.analyser(texte)
78-        vus, preds = set(), []
79-        for e in a.etiquettes:
80-            if e.niveau != "syntagme":
81-                continue
82-            meta = e.meta or {}
83-            att = meta.get("attachement") or {}
… [327 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/n1_neural* 2>/dev/null; echo \"===\"; ls work/n1-neural/evals/ | tail -40; echo \"===\"; grep -rl \"test_reel_64\" work/n1-neural/evals/ 2>/dev/null | head -10", "description": "Find N1 files and existing eval results"}`

  ```
tools/n1_neural_rsn.py
===
q28_nat_grand_continue_mix_reel64.json
q28_nat_grand_continue_mix_template_lexical.json
q28_nat_grand_continue_mix_template_random.json
q28_nat_grand_continue_naturel.json
q28_nat_grand_continue_reel64.json
q28_nat_grand_continue_template_lexical.json
q28_nat_grand_continue_template_random.json
q28_nat_grand_mix_lr1e4_naturel.json
q28_nat_grand_mix_lr1e4_reel64.json
q28_nat_grand_mix_lr1e4_template_lexical.json
q28_nat_grand_mix_lr1e4_template_random.json
q28_nat_grand_mix_naturel.json
q28_nat_grand_mix_reel64.json
q28_nat_grand_mix_template_lexical.json
q28_nat_grand_mix_template_random.json
q28_nat_mix_naturel.json
q28_nat_mix_reel64.json
q28_nat_mix_template_lexical.json
q28_nat_mix_template_random.json
q28_qa_4000_test_lexical.json
q28_qa_4000_test_random.json
q28_qa_4000_val.json
q28_qa_grand_8000_test_lexical.json
q28_qa_grand_8000_test_random.json
q28_qa_grand_8000_val.json
q28_reel_mix_naturel.json
q28_reel_mix_reel64.json
q28_reel_mix_template_lexical.json
q28_reel_mix_template_random.json
q28_reel_only_naturel.json
q28_reel_only_reel64.json
q28_reel_only_template_lexical.json
q28_reel_only_template_random.json
q28_riche_l1_8000_random.json
q28_r
… [686 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, collections, pathlib\nfor path in [\"work/n1-neural/test_reel_64.jsonl\", \"work/n1-neural/corpus_naturel/test.jsonl\"]:\n    rows=[json.loads(l) for l in pathlib.Path(path).read_text(encoding=\"utf-8\").splitlines() if l.strip()]\n    chars=c … [1229 caractères tronqués]`

  ```
work/n1-neural/test_reel_64.jsonl n= 61 len max/mean= 183 77.6 canon= 61 roles= 21 chars= 43 nonascii= 7 ctrl= []
  role sample: [('agent', 62), ('predicat', 25), ('groupe nominal', 14), ('temps', 10), ('qualite', 7), ('qualité', 7), ('complément', 7), ('destinataire', 6), ('patient', 5), ('contenu', 5)]
  ascii special: [';', '=', '>', '|']
  top nonascii: ['à', 'â', 'è', 'é', 'ê', 'ù', 'œ'] upper? ['R', 'S', 'N']
work/n1-neural/corpus_naturel/test.jsonl n= 300 len max/mean= 182 103.7 canon= 300 roles= 22 chars= 54 nonascii= 17 ctrl= []
  role sample: [('agent', 205), ('patient', 150), ('predicat', 143), ('theme', 83), ('destinataire', 56), ('qualite', 56), ('complément', 43), ('groupe nominal', 41), ('possession', 40), ('lieu', 35)]
  ascii special: ['-', ';', '=', '>', '|']
  top nonascii: ['à', 'á', 'â', 'ç', 'è', 'é', 'ê', 'ë', 'í', 'î'] upper? ['R', 'S', 'N']
  ```

- **bash** `{"command": "ls work/n1-neural/evals/ | grep -E \"nat_grand_continue_mix|grand_lr5e5_16000\"; echo \"===\"; for f in work/n1-neural/evals/q28_nat_grand_continue_mix_reel64.json work/n1-neural/evals/q28_nat_grand_continue_mix_naturel.json work/n1-neural/evals/q28_grand_lr5e5_16000_reel64.json; do [ - … [335 caractères tronqués]`

  ```
q28_grand_lr5e5_16000_bebe_full.json
q28_grand_lr5e5_16000_full_lexical.json
q28_grand_lr5e5_16000_full_random.json
q28_grand_lr5e5_16000_lexical.json
q28_grand_lr5e5_16000_random.json
q28_grand_lr5e5_16000_reel64.json
q28_grand_lr5e5_16000_s2_lexical.json
q28_grand_lr5e5_16000_s2_random.json
q28_nat_grand_continue_mix_naturel.json
q28_nat_grand_continue_mix_reel64.json
q28_nat_grand_continue_mix_template_lexical.json
q28_nat_grand_continue_mix_template_random.json
===
--work/n1-neural/evals/q28_nat_grand_continue_mix_reel64.json
{'n': 61, 'exact': 9, 'parse': 61, 'f1_faits': 0.4308, 'parametres': 141935400}
--work/n1-neural/evals/q28_nat_grand_continue_mix_naturel.json
{'n': 500, 'exact': 22, 'parse': 496, 'f1_faits': 0.2469, 'parametres': 141935400}
--work/n1-neural/evals/q28_grand_lr5e5_16000_reel64.json
{'n': 61, 'exact': 2, 'parse': 52, 'f1_faits': 0.075, 'parametres': 141935400}
===
-rw-r--r--. 1 stephane stephane 5142 16 déc 14:23 q28_nat_grand_continue_mix_naturel.json
-rw-r--r--. 1 stephane stephane 4102 16 déc 14:24 q28_nat_grand_continue_mix_reel64.json
-rw-r--r--. 1 stephane stephane 2237 16 déc 14:26 q28_nat_grand_continue_mix_template_lexical.json
-rw-r--r--. 1 stepha
… [77 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport torch\nfor p in [\"work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt\",\"work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt\"]:\n    ck=torch.load(p,map_location=\"cpu\",weights_only=False)\n    print(p, {k:ck[\"config\"][k] for k in (\"vocab\",\"d_ … [122 caractères tronqués]`

  ```
work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'max_pos': 2048, 'window': 256, 'thought_steps': 2}
work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt {'vocab': 256, 'd_model': 896, 'n_blocks': 6, 'max_pos': 2048, 'window': 256, 'thought_steps': 2}
  ```

### 🤖 Assistant

⏵ Analyse du comportement greedy standard (parse, canonicité, durée)

- **bash** `{"command": "mkdir -p work/n1-decode && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, time, sys\nsys.path.insert(0, \".\")\nfrom tools.n1_neural_rsn import _charger, generer_greedy_lot, lire_compact\nfrom tools.modele_natif_3niveaux import RefusSurface, normaliser\nck=\ … [1825 caractères tronqués]`

  ```
maxb=160 time=37.6s parse=61/61 canon=60/61 exact=9 unfinished=0
 bad: []
 noncanon: [('reel-63', " RSN1|predicat=can't believe it's already>it's;predicat=believe it's already 2026 — time flies>believe\n", 'RSN1|agent=i>already')]
maxb=224 time=38.0s parse=61/61 canon=60/61 exact=9 unfinished=0
 bad: []
 noncanon: [('reel-63', " RSN1|predicat=can't believe it's already>it's;predicat=believe it's already 2026 — time flies>believe\n", 'RSN1|agent=i>already')]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python - <<'PY'\nimport torch, time, sys\nsys.path.insert(0,\".\")\nfrom tools.n1_neural_rsn import _charger\nm,cfg=_charger(\"work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt\",\"cuda\")\nfor B in (4,16,32,64):\n    x=torch.randint(0,256,(B,1 … [346 caractères tronqués]`

  ```
4 0.047 s/forward
16 0.175 s/forward
32 0.244 s/forward
64 0.356 s/forward
  ```

- **bash** `{"command": "python3 -c \"import torch; print('system torch', torch.__version__)\" 2>&1 | tail -1; echo \"===\"; ls tools/tests/ | head -30; echo \"===\"; sed -n '1,40p' tools/modele_natif_3niveaux.py; echo \"===\"; find tools/tests -maxdepth 2 -name \"*n1*\" -o -name \"*neural*\" | head -20", "desc … [47 caractères tronqués]`

  ```
ModuleNotFoundError: No module named 'torch'
===
cic
code
documents
interactions
linguistique
maths
__pycache__
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
qualifier_porte_sto_graines.py
tableaux
test_banc_performance.py
test_empaquetage.py
test_evaluer_strict.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_neural_rsn.py
test_n1_surface.py
test_panini_334.py
test_pensee_politique.py
test_pensee_store.py
test_produit_libre.py
test_produit.py
test_profils.py
===
#!/usr/bin/env python3
"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).

LE CONTRAT (docs/theorie/modele-natif.md § 2) :
  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
  - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
    degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
    
… [1310 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/tests/test_n1_neural_rsn.py 2>/dev/null || ls tools/tests | grep -i rsn", "description": "Look for existing N1 RSN tests"}`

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
… [2995 caractères tronqués]
  ```

- **bash** `{"command": "tail -60 tools/tests/test_n1_neural_rsn.py; echo \"===\"; grep -R \"test_n1_neural_rsn\" -n tools/*.sh tools/tests 2>/dev/null | head; echo \"===\"; ls tools/tests/__init__.py 2>/dev/null; head -30 tools/tests/test_n1_surface.py", "description": "Inspect test script conventions"}`

  ```
def test_riche():
    from tools.n1_neural_rsn import _candidat_riche, _split_vocab, ROLES_ATTENDUS
    import random
    voc = {k: (v[0], []) for k, v in _split_vocab(7).items()}
    rng = random.Random(0)
    for g in ("adj_trans", "adj_intr", "adj_lieu", "passe_trans", "rel_lieu",
              "plural_intr", "neg_intr", "adv_intr"):
        assert g in ROLES_ATTENDUS
        s = _candidat_riche(g, rng, voc)
        assert isinstance(s, str) and s.endswith(".") and len(s.split()) >= 3, (g, s)
    print("OK riche : 8 gabarits génèrent une phrase")


def test_naturel():
    import tempfile
    from tools.n1_neural_rsn import construire_corpus_naturel, _jeu_reel_exclu
    exclus = _jeu_reel_exclu()
    assert len(exclus) >= 61, len(exclus)
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus_naturel(d, seed=7, quotas={"train": 3, "val": 2, "test": 2, "test_udhr": 2})
        root = pathlib.Path(d)
        for nom in ("train", "val", "test", "test_udhr"):
            lignes = [json.loads(l) for l in (root / f"{nom}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            assert lignes, nom
            for r in lignes:
                assert
… [2790 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module de décodage contraint (grammaire, greedy, beam, évaluation)

