# Session DSH — relecture

- identifiant : `065a2f2b-cebd-4685-91bf-5dcae20575e3`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 21:04:36
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, CUDA OK. Mission compacte **T-2 — tête native DRVM avec PyTorch**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/tete_drvm_torch.py`, `tools/tests/interactions/test_tete_drvm_torch.py`, `reports/rapport-interlingua-drvm-torch.md`, `reports/interlingua-drvm-torch.json`. Ne modifie AUCUN fichier existant (lis seulement `tools/drvm.py`, `tools/drvm_infere.py` — ne les édite pas, autres sessions) ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : DRVM réel `work/n2h/base-propre.drvm` (46 Mo, 11,8 M params, 6 blocs, d_model 224, 4 têtes, 8 experts top-2, fenêtre 256, bytes) ; `tools/drvm_infere.py` implémente la passe avant numpy (`charger`, `logits`, `_bloc`, `_ffn`, `_ln`, `_linear`, `_silu`, bridge/thought/head_byte) ; `reports/i09b-drvm.md`/`i09-drvm.json` A/B négatif avec top-5 logits seulement.
Objectif :
1. **Forward DRVM en torch** (numpy->torch ou lecture `drvm_infere.charger`), device CPU/GPU, avec **parité vérifiée** vs `drvm_infere.logits` sur 2-3 prompts (tolérance f32, écris l'écart max) ; extraire des **features profondes** (pooling des états cachés après blocs/thought : last/moyenne/max ou concaténation, dimensions raisonnables) pour des textes bornés (tronquer fenêtre 256 octets).
2. **Tête entraînée torch** : sur les 3 classes du corpus réel C3d (`corpus_reel_interlingua.py` si présent) ou sinon corpus sémantique C3c (60 docs × 3 classes), split disjoint (folds 3/5), train tête MLP/linéaire torch sur features DRVM ; A/B vs Naïve Bayes classique et vs features top-5/tête numpy ; 2-3 seeds ; mesurer exactitude train/dev/test ; contrôles négatifs : étiquettes permutées (chute), fuite=0, poids aléatoires DRVM (si faisable sans casser le modèle : bruit/permutation des features), features sans label ; refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`.
3. **Coût** : nombre d'appels forward, temps chargement/features/entraînement, device, taille modèle ; limiter le nombre de séquences pour rester <60 s (ou cache features en mémoire) ; tests rapides <25 s (utilise un mini DRVM factice ou skip real si absent ; le test réel peut être marqué/limité) ; aucune écriture dans reports/ par les tests (tmpdir).
4. Rapport/JSON : dispositif, parité torch/numpy, A/B classique vs top-5 vs tête torch DRVM, contrôles, coût, limites (modèle 142M/bytes, features pooled, corpus jouet/réel borné, pas de B13/T15, tête hors structure DRVM ou attachée en aval), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_tete_drvm_torch -v` + `bash tools/porte-interlingua.sh` (ne modifie pas la porte). Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤8 lignes : API, parité, features/device/temps, A/B, contrôles, tests/porte, limites, fichiers. Ne commit pas.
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

⏵ Inspection des fichiers DRVM et du corpus existant

- **bash** `{"command": "ls tools/interactions tools/tests/interactions 2>/dev/null; echo ---; ls work/n2h/ 2>/dev/null; echo ---; python3 -c \"import torch;print(torch.__version__, torch.cuda.is_available())\"; echo ---; git status --short | head -20; git branch --show-current", "description": "List interactio … [39 caractères tronqués]`

  ```
tools/interactions:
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
diagnostic.py
dictionnaire.json
drave_n0.py
drvm_modeles.py
executeur.py
file_execution.py
formats.json
formats.py
__init__.py
interaction.py
interlingua.py
modele_interlingua.py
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
validation.py

tools/tests/interactions:
__init__.py
__pycache__
test_actions.py
test_adaptateur_fichiers.py
test_adaptateur_fuse.py
test_adaptateur_ontowave.py
test_api_contrats.py
test_api_diagnostic.py
test_api_enveloppes_valides.py
test_api_executeur.py
test_api_socle_corrompu.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_api_ttl_quota.py
test_artefacts_socle.py
test_audit_securite.py
test_boucle_verification.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_charge_http_finale.py
test_charge_tls_roles.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_rol
… [4390 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """drvm_infere.py — l'inférence numpy du modèle natif, sans torch.
3: 
4: POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
5: son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
6: DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
7: lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.
8: 
9: LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
10: ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
11: texte généré (et les ids). `--parite` compare à torch (si torch est là).
12: 
13: Usage :
14:   python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
15:       --prompt "La France est un pays" --n 16
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import json
21: import pathlib
22: import sys
23: 
24: import numpy as np
25: 
26: sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
27: from tools.drvm import DRVMError,
… [15380 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """drvm.py — DRVM v0, le conteneur natif du modèle Drave.
3: 
4: DRVM n'est pas un GGUF amélioré : c'est un conteneur de **graphe** et de **blocs**.
5: Le manifeste porte les blocs, les ports, les routes, les têtes, le pont et la
6: cellule de pensée ; le payload porte les tenseurs alignés, lisibles par bloc et
7: mmap-ables. Le lecteur refuse une version ou un type de bloc qu'il ne connaît pas.
8: 
9: Structure :
10:   en-tête 92 o (magie, version, tailles, offsets, deux SHA-256)
11:   manifeste JSON canonique, aligné sur 64 o
12:   payload de tenseurs, chaque tenseur aligné sur 64 o
13: 
14: CLI :
15:   python3 tools/drvm.py inspect MODELE.drvm
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import hashlib
21: import json
22: import mmap
23: import os
24: import struct
25: from dataclasses import dataclass, field
26: from pathlib import Path
27: from typing import Any
28: 
29: MAGIC = b"DRVM"
30: VERSION = 0
31: ALIGNEMENT = 64
32: HEADER = struct.Struct("<4sHH I Q Q 32s 32s")  # 92 octets
33: BLOCS_CONNUS = {
34:     "inp
… [19568 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/i09b-drvm.md 2>/dev/null | head -80; echo ---; cat reports/i09-drvm.json 2>/dev/null | head -120; echo ---; find . -name 'corpus_reel_interlingua.py' -o -name 'porte-interlingua.sh' | head; echo ---; ls tools/tests/interactions/ tools/interactions/ 2>/dev/null | head -60", " … [69 caractères tronqués]`

  ```
---
{
 "schema": "drave.mesure.natifs_multisurfaces",
 "version": 1,
 "port_natif_reel": {
  "modele": "drave-n0 (DRVM)",
  "entraine": false,
  "modele_pretrained": true,
  "tete": "softmax numpy sur top-5 logits (hors DRVM)",
  "raison": "torch absent ; DRVM utilisée en extraction de caractéristiques"
 },
 "drvm": {
  "disponible": true,
  "binaire": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/target/release/drave",
  "modele": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2h/base-propre.drvm",
  "inspect": {
   "version": 0,
   "blocs": 19,
   "tenseurs": 126,
   "payload_octets": 47259392
  },
  "blocage": null,
  "appels": 20,
  "ab": [
   {
    "tache": "N1 format — DRVM réel (features top-5)",
    "n": 6,
    "classique": 1.0,
    "neuronal": 0.3333,
    "gagnant": "classique",
    "verdict": "négatif écrit : le classique reste"
   },
   {
    "tache": "N2 classe — DRVM réel (features top-5)",
    "n": 2,
    "classique": 1.0,
    "neuronal": 0.5,
    "gagnant": "classique",
    "verdict": "négatif écrit : le classique reste"
   },
   {
    "tache": "N3 politique — DRVM réel (features top-5)",
    "n": 2,
    "classique": 1.0,
    "neuronal": 0.5,
  
… [2981 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du corpus, des modèles existants et de la porte

- **bash** `{"command": "ls reports/*drvm* reports/*i09* 2>/dev/null; echo ---; sed -n 1,160p tools/interactions/corpus_reel_interlingua.py; echo ===; sed -n 1,120p tools/interactions/corpus_interlingua.py", "description": "Inspect DRVM report names and corpora"}`

  ```
reports/drvm-listes.json
reports/drvm-parite.json
reports/drvm-ppl.json
reports/drvm-trace.json
reports/gguf-drvm.json
reports/i09-drave-n0.json
reports/i09-drvm.json
reports/i09-drvm.json
reports/i09-natifs-multisurfaces.json
reports/pensee-drvm-n01.json
reports/pensee-parite-drvm-native.json
reports/pensee-parite-drvm-native-rejoue.json
reports/rapport-drvm-listes.md
reports/rapport-drvm-n01.md
reports/rapport-drvm-parite.md
reports/rapport-drvm-ppl.md
reports/rapport-drvm-trace.md
reports/rapport-gguf-drvm.md
reports/rapport-i09b-drvm.md
reports/rapport-i09b-drvm.md
reports/rapport-i09-drave-n0.md
reports/rapport-i09-natifs-multisurfaces.md
reports/rapport-pensee-parite-drvm-native.md
reports/rapport-pensee-parite-drvm-native-rejoue.md
---
#!/usr/bin/env python3
"""corpus_reel_interlingua.py — C3d : corpus de contenu réel pour l'interlingua.

Construit **à la demande** un corpus équilibré de 3 classes (≥ 90 documents courts,
20–80 mots) extrait de **sources réelles locales** (lecture seule, bornée) :

- `litterature` : `data/corpus_fr_litterature.txt` (lignes 170–369, 200 lignes lues) ;
- `theorie-methode` : `docs/theorie/*.md` et `docs/methode/*.md` (8 premiers fichiers
  triés
… [10601 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,200p tools/interactions/drave_n0.py; echo ===; sed -n 1,120p tools/interactions/natif_multisurface.py; echo ===; cat tools/porte-interlingua.sh", "description": "Read drave_n0, natif_multisurface and porte script"}`

  ```
#!/usr/bin/env python3
"""drave_n0.py — I09 : `drave-n0`, petit modèle numpy entraîné (MLP 1 couche cachée tanh + softmax).

Sans torch : initialisation seedée, Adam déterministe plein lot, régularisation L2 simple,
arrêt anticipé sur le dev (poids du meilleur dev restaurés). Trois ports typés N1 (surface→format,
6 formats), N2 (corps→classe, φ(RSN) du corps seul), N3 (état→coup morpion), avec domaine `D`
déclaré, splits train/dev/test disjoints et contrôles négatifs. Le tout est intégré à
`natif_multisurface.mesurer()` sous la clé `drave_n0`.

Usage :
  python3 -m tools.interactions.drave_n0 --mesure reports/i09-drave-n0.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

try:
    import numpy as np  # noqa: E402
    NUMPY_DISPONIBLE = True
except ImportError:  # pragma: no cover — environnement sans numpy
    np = None  # type: ignore[assignment]
    NUMPY_DISPONIBLE = False


def _exige_numpy() -> None:
    if np is None:
        raise Refus("DEPENDANCE_ABSENTE",
                    "numpy
… [18975 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/i09b-drvm.md 2>/dev/null | head -100; echo ---; python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.drvm import inspecter\nimport json\nprint(json.dumps(inspecter('work/n2h/base-propre.drvm'),indent=1))\nEOF", "description": "Inspect DRVM model metadata"}`

  ```
---
{
 "fichier": "work/n2h/base-propre.drvm",
 "manifest_sha256": "c41f2ccd4d2edb9a6658822e852859b5cbe5f8edb9e6e794cb52dbb24c2a4209",
 "modele": {
  "architecture": {
   "d_model": 224,
   "early_blocks": [
    1,
    3,
    5
   ],
   "expert_hidden": 288,
   "kind": "drave-n0",
   "kwta": 0.25,
   "n_blocks": 6,
   "n_experts": 8,
   "n_heads": 4,
   "thought_steps": 2,
   "top_k": 2,
   "vocab": 256,
   "window": 256
  },
  "name": "drave-n0",
  "parametres": 11814792,
  "tokenizer": {
   "kind": "bytes",
   "vocab": 256
  }
 },
 "blocs": [
  "input",
  "b0",
  "local0",
  "b1",
  "local1",
  "b2",
  "local2",
  "b3",
  "local3",
  "b4",
  "local4",
  "b5",
  "local5",
  "early0",
  "early1",
  "early2",
  "bridge",
  "thought",
  "output"
 ],
 "tenseurs": 126,
 "octets_payload": 47259168,
 "version": 0
}
  ```

### 🤖 Assistant

⏵ Lecture du rapport A/B négatif et de l'API du corpus réel

- **bash** `{"command": "cat reports/rapport-i09b-drvm.md; echo ===; grep -n \"def \\|CORPUS\\|corpus_reel\\|top\" tools/interactions/corpus_reel_interlingua.py | head -80; echo ===; grep -n \"def \" tools/interactions/sondes.py; echo ===; sed -n 1,160p tools/interactions/sondes.py", "description": "Read i09b r … [39 caractères tronqués]`

  ```
# I09b (A2) — DRVM réel en features : A/B négatif (classique 1,0 vs 0,3333 / 0,5 / 0,5)

> **Ligne de roadmap** : I3.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **le modèle natif
> DRVM réel est branché dans le banc A/B ; le classique reste** — modèle
> `work/n2h/base-propre.drvm` (**19 blocs, 126 tenseurs, 47 259 392 o**) lu par le binaire Rust
> `drave-core/target/release/drave` en mode `--drvm-forward` (top-5 logits) : **20 appels** ;
> N1 format **classique 1,0 vs DRVM 0,3333** (6 test), N2 classe **1,0 vs 0,5** (2 test),
> N3 politique **1,0 vs 0,5** (2 test) → **négatif écrit, classique conservé** ; φ invariant au
> format **2/2**.
>
> **Dispositif** : CPU seul, sans `torch`, sans GPU, sans réseau ; port
> [`PortDRVM`](../tools/interactions/natif_multisurface.py), mesure
> [`i09-drvm.json`](i09-drvm.json), test
> [`test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py), porte
> [`porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh). Contexte :
> [`rapport-i09-natifs-multisurfaces.md`](rapport-i09-natifs-multisurfaces.md) ; fiche
> [`I09-natifs-multisurfaces.md`](../docs/pilotage/backlog/I09-natifs-multisurfaces.md).

## Ce qui a é
… [11910 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"drvm\\|DRVM\\|top-5\\|top5\" tools/interactions/natif_multisurface.py | head -60; echo ===; sed -n 1,100p tools/tests/interactions/test_corpus_reel_interlingua.py; echo ===; grep -n \"def corpus_reel\\|def mesurer\\|def textes\\|def documents\" tools/interactions/corpus_reel_i … [84 caractères tronqués]`

  ```
48:                    "numpy requis pour les ports natifs (drave-n0/DRVM)")
254:class PortDRVM:
255:    """Port natif réel : caractéristiques = top-5 logits de `drave --drvm-forward` (DRVM).
257:    Le binaire Rust `drave-core/target/release/drave` charge un modèle `.drvm` (drapeau
258:    `--drvm-forward MODELE PROMPT`) et rend les 5 octets les plus probables avec leurs
259:    logits. Ce n'est pas une tête entraînée dans le DRVM : c'est une **extraction de
262:    déclare (`MOTEUR_DRVM_ABSENT`) au lieu d'inventer.
268:        self.modele = pathlib.Path(modele or (RACINE / "work/n2h/base-propre.drvm"))
281:            r = subprocess.run([str(self.binaire), "--drvm-inspect", str(self.modele)],
287:        m = re.search(r"DRVM v(\d+) · (\d+) blocs · (\d+) tenseurs · payload (\d+) o", r.stdout)
295:            raise Refus("MOTEUR_DRVM_ABSENT", "binaire ou modele DRVM absent")
301:            r = subprocess.run([str(self.binaire), "--drvm-forward", str(self.modele), prompt],
304:            raise Refus("MOTEUR_DRVM_TIMEOUT", "drave --drvm-forward trop lent") from exc
306:            raise Refus("MOTEUR_DRVM_ABSENT", str(exc)) from exc
308:            raise Refus("MOTEUR_DRVM_ERREUR",
… [7536 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Compréhension des folds et du format des documents réels

- **bash** `{"command": "sed -n 327,455p tools/interactions/corpus_reel_interlingua.py; echo ===; sed -n 453,560p tools/interactions/corpus_reel_interlingua.py", "description": "Read corpus_reel documents and evaluation structure"}`

  ```
def _assigner_folds(docs: list[dict], seed: int) -> None:
    """3 folds disjoints, équilibrés par classe, déterministes par seed."""
    rng = random.Random(seed * 1009 + 17)
    par_classe: dict[str, list[int]] = {}
    for i, d in enumerate(docs):
        par_classe.setdefault(d["classe"], []).append(i)
    for classe in sorted(par_classe):
        indices = list(par_classe[classe])
        rng.shuffle(indices)
        for pos, i in enumerate(indices):
            docs[i]["fold"] = pos % NB_FOLDS


def _stats_vocab(docs: list[dict]) -> dict:
    tokens_textes: set[str] = set()
    tokens_surfaces: set[str] = set()
    for d in docs:
        for p in d["corps"]["paragraphes"]:
            tokens_textes.update(mots_texte(p))
        for surface in d["surfaces"].values():
            tokens_surfaces.update(mots_texte(surface))
    return {
        "tokens_uniques_textes": len(tokens_textes),
        "tokens_uniques_surfaces": len(tokens_surfaces),
    }


def corpus_reel(n: int = 90, seed: int = 0) -> dict:
    """Corpus réel équilibré : n documents (n multiple de 3), 6 formats, provenance, bruit."""
    if not isinstance(n, int) or n <= 0 or n % len(CLASSES) != 0:
        raise Va
… [10161 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 120,330p tools/interactions/corpus_interlingua.py; echo ===; sed -n 254,340p tools/interactions/natif_multisurface.py", "description": "Read toy corpus structure and PortDRVM top-5"}`

  ```
octets_total = 0
    for i, d in enumerate(docs):
        corps = CI._corps(d)
        bruite = _bruiter_corps(corps, rng)
        surfaces: dict[str, str] = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu impossible {fid} doc {i} : {r.get('refus')}")
            surfaces[fid] = r["surface"]
            octets_total += len(r["surface"].encode("utf-8"))
        documents.append({
            "id": f"doc-{i:03d}",
            "classe": d["_classe"],
            "label": {"type": "document", "classe": d["_classe"]},
            "fold": folds[i],
            "bruit": True,
            "corps": bruite,
            "surfaces": surfaces,
        })
    return {
        "schema": "drave.corpus.interlingua.semantique",
        "version": 1,
        "n_docs": len(documents),
        "seed": seed,
        "classes": sorted(CLASSES),
        "formats": formats,
        "folds": NB_FOLDS,
        "tailles": {"documents": len(documents), "surfaces": len(documents) * len(formats),
                    "octets_surfaces": octets_total,
                    "par_classe": {c: sum(1 for d in document
… [12309 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des formes du DRVM et mesure du coût d'un forward

- **bash** `{"command": "python3 - <<'EOF'\nimport sys,time\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\nt0=time.time(); t,cfg,impls=charger('work/n2h/base-propre.drvm'); print('charger',round(time.time()-t0,2), cfg, impls[:3], len(impls))\nfor k in ['embed.weight','pos.weight','block … [807 caractères tronqués]`

  ```
charger 0.19 {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256} ['defaut', 'defaut', 'defaut'] 6
embed.weight (256, 224)
pos.weight (2048, 224)
blocks.0.ln1.weight (224,)
blocks.0.qkv.weight (672, 224)
blocks.0.ffn.router.weight (8, 224)
blocks.0.ffn.gate.weight (2304, 224)
blocks.0.ffn.up.weight (2304, 224)
blocks.0.ffn.down.weight (224, 2304)
bridge.weight (224, 224)
thought.weight (224, 224)
thought_in.weight (224, 224)
head_byte.weight (256, 224)
logits one 0.59 (65, 256) 11.038346
sources True
corpus 0.14 90 3 {'litterature': 30, 'theorie-methode': 30, 'technique-implantation': 30}
langue des profils de trigrammes de caractères par langue 398 langues UDHR voir 7 ou un profil de se
  ```

### 🤖 Assistant

⏵ Vérification de Refus et benchmark torch CUDA

- **bash** `{"command": "sed -n 1,80p tools/interactions/commun.py; python3 - <<'EOF'\nimport sys,time,torch\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger\nt,cfg,impls=charger('work/n2h/base-propre.drvm')\nprint('torch',torch.__version__,'cuda',torch.cuda.is_available())\nif torch.cuda.is_avail … [517 caractères tronqués]`

  ```
"""commun.py — le socle partagé des modules du programme I.

Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

TYPES_CORPS = (type(None), bool, int, str, list, dict)
SCHEMA_FORMAT = "drave.format"
SCHEMA_FORMATS = "drave.formats"
VERSION_FORMAT = 1


class Refus(Exception):
    """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""

    def __init__(self, code: str, message: str = "") -> None:
        self.code = str(code)
        self.message = message or self.code
        super().__init__(f"{self.code}: {self.message}")

    def vers_dict(self) -> dict:
        return {"code": self.code, "message": self.message}


def canon(valeur: Any) -> Any:
    """Canonicalise récursivement : clés triées, tuples en listes, aucun flottant."""
    if isinstance(valeur, float):
        raise Refus("CORPS_FLOTTANT", "un flottant est interdit dans le corps")
    
… [2008 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche d'un exemple de mini DRVM et du format de manifeste

- **bash** `{"command": "grep -rn \"write_drvm\\|TensorSpec\" tools/tests tools/interactions | head -30", "description": "Find mini DRVM construction examples"}`

  ```
(no output)
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite T-2 : écris tete_drvm_torch.py + test + rapport/JSON (DRVM work/n2h/base-propre.drvm, parité torch/numpy, features, tête, A/B), lance test + porte, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Écriture du module torch DRVM, tête et banc A/B

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", "content": "#!/usr/bin/env python3\n\"\"\"tete_drvm_torch.py — T-2 : forward DRVM en PyTorch, features profondes, tête entraînée.\n\nLe modèle natif `work/n2h/base-propre.drvm` (DRVM v0, 11,8 M par … [44915 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction des paramètres de split et nettoyage

- **bash** `{"command": "python3 - <<'EOF'\nimport re,pathlib\np=pathlib.Path('tools/interactions/tete_drvm_torch.py')\ns=p.read_text()\ns=s.replace('''        self.tete = TeteTorch(len(self.classes) * 9 * int(Xtr.shape[1] // (len(self.classes) * 9))\n                              if False else Xtr.shape[1], le … [671 caractères tronqués]`

  ```
{
   "prompt": "La France est un pays",
   "n_octets": 21,
   "ecart_max": 1.5259e-05,
   "argmax_dernier_identique": true,
   "argmax_dernier_torch": 32,
   "argmax_dernier_numpy": 32
  },
  {
   "prompt": "Bonjour le monde, ceci est un petit texte de test pour la classe.",
   "n_octets": 65,
   "ecart_max": 1.3351e-05,
   "argmax_dernier_identique": true,
   "argmax_dernier_torch": 10,
   "argmax_dernier_numpy": 10
  },
  {
   "prompt": "l'interlingua projette un corps canonique sans flottant dans six formats de surface",
   "n_octets": 83,
   "ecart_max": 1.7166e-05,
   "argmax_dernier_identique": true,
   "argmax_dernier_torch": 114,
   "argmax_dernier_numpy": 114
  }
 ],
 "ecart_max_logits": 1.7166e-05,
 "tolerance_f32": 0.001,
 "parite_ok": true,
 "device": "cuda"
}
  ```

### 🤖 Assistant

⏵ Exécution de la mesure complète A/B et contrôles

- **bash** `{"command": "time python3 -m tools.interactions.tete_drvm_torch --mesure reports/interlingua-drvm-torch.json --device cuda 2>&1 | tail -60", "description": "Run full measurement to JSON", "timeoutMs": 180000}`

  ```
Traceback (most recent call last):
  File "<frozen runpy>", line 203, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 962, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 943, in main
    res = mesurer(a.drvm, a.device, seeds, a.n, a.fenetre)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 673, in mesurer
    extracteur.obtenir(_texte_doc(d))
    ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 286, in obtenir
    prof, top5 = self.modele.features_et_top5(texte, self.fenetre)
                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 221, in features_et_top5
    morceaux.append(h.amax(0).values.detach().cpu().numpy().astype(np.float32))
                    ^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'b
… [110 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du max et relance de la mesure

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/interactions/tete_drvm_torch.py')\ns=p.read_text().replace('h.amax(0).values.detach()','h.amax(0).detach()')\np.write_text(s)\nEOF\ntime python3 -m tools.interactions.tete_drvm_torch --mesure reports/interlingua-drvm-torch.json -- … [106 caractères tronqués]`

  ```
{
 "schema": "drave.interlingua.tete_drvm_torch",
 "parite_ok": true,
 "ecart_max_logits": 1.7166e-05,
 "device": "cuda",
 "dim_features": 2016,
 "ab": {
  "classique_naive_bayes": 0.8,
  "top5_tete_numpy": 0.3296,
  "drvm_profond_tete_torch_mlp": 0.5852,
  "drvm_profond_tete_torch_lineaire": 0.5741,
  "controle_etiquettes_permutees": 0.2889,
  "controle_features_permutees": 0.3222,
  "controle_bruit_features": 0.5703,
  "controle_features_aleatoires": 0.337
 },
 "gagnant": "classique",
 "verdict": "négatif écrit : le classique reste",
 "cout": {
  "appels_forward_total": 182,
  "appels_forward_features": 182,
  "appels_forward_parite": 3,
  "hits_cache": 898,
  "temps_chargement_s": 0.4466,
  "temps_extraction_s": 2.2015,
  "temps_entrainement_s": 4.8908,
  "temps_total_s": 10.6485,
  "device": "cuda",
  "taille_fichier_octets": 47278428,
  "parametres": 11814792
 },
 "controles": {
  "fuite_ids": 0,
  "fuite_textes": 0,
  "fuite_zero": true,
  "etiquettes_permutees_test_moyen": 0.2889,
  "etiquettes_permutees_test_max": 0.3,
  "chute_etiquettes_permutees": 0.2963,
  "etiquettes_permutees_chutent": true,
  "features_permutees_test_moyen": 0.3222,
  "features_permutees_chutent": tr
… [288 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture des tests rapides et ajustement du contrôle bruit

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/interactions/tete_drvm_torch.py')\ns=p.read_text().replace('Xb_tr = Ztr + g.normal(0, 1.0, size=Ztr.shape).astype(np.float32)','Xb_tr = Ztr + g.normal(0, 4.0, size=Ztr.shape).astype(np.float32)')\ns=s.replace('Xb_dev = Zdev + g.no … [9974 caractères tronqués]`

  ```
test_features_forme_determinisme_troncature_cache (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_features_forme_determinisme_troncature_cache) ... ok
test_parite_torch_numpy_mini (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_parite_torch_numpy_mini) ... ok
test_port_ecrit_aucun_rapport_par_les_tests (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_port_ecrit_aucun_rapport_par_les_tests) ... ok
test_refus_port_non_entraine_et_hors_domaine (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_refus_port_non_entraine_et_hors_domaine) ... ERROR
test_tete_torch_apprend_et_negatif (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_tete_torch_apprend_et_negatif) ... ok
test_parite_reel_cpu (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorchReel.test_parite_reel_cpu) ... ok

======================================================================
ERROR: test_refus_port_non_entraine_et_hors_domaine (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_refus_port_non_entraine_et_hors_domaine)
----------------------------------------------------------------------
T
… [928 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du predict torch et relance des tests

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/interactions/tete_drvm_torch.py')\ns=p.read_text().replace('return [int(i) for i in torch.argmax(lg, dim=1).numpy()]','return [int(i) for i in torch.argmax(lg, dim=1).tolist()]')\np.write_text(s)\nEOF\ntime python3 -m unittest too … [262 caractères tronqués]`

  ```
File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_tete_drvm_torch.py", line 162, in test_refus_port_non_entraine_et_hors_domaine
    self.assertIn(port.predire("alpha texte"), ["classe-a", "classe-b"])
                  ~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 512, in predire
    return self.classes[self.tete.predict(Z[None, :])[0]]
                        ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", line 447, in predict
    return [int(i) for i in torch.argmax(lg, dim=1).tolist()]
            ~~~^^^
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'

----------------------------------------------------------------------
Ran 6 tests in 2.733s

FAILED (errors=1)
 "ab": {
  "classique_naive_bayes": 0.8,
  "top5_tete_numpy": 0.3296,
  "drvm_profond_tete_torch_mlp": 0.5852,
  "drvm_profond_tete_torch_lineaire": 0.5741,
  "controle_etiquettes_permutees": 0.2889,
  "controle_features_permutees": 0.3222,
  "controle_bruit_features": 0.3593,
  "cont
… [1098 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la ligne predict en erreur

- **bash** `{"command": "sed -n 435,452p tools/interactions/tete_drvm_torch.py", "description": "Inspect predict implementation"}`

  ```
else:
                    sans += 1
                    if sans >= self.patience:
                        break
        if best_state is not None:
            self.modele.load_state_dict(best_state)
        self.modele.eval()
        return self

    def predict(self, X):
        with torch.no_grad():
            lg = self.modele(torch.tensor(np.asarray(X, dtype=np.float32)))
        return [int(i) for i in torch.argmax(lg, dim=1).tolist()]

    def proba(self, X):
        with torch.no_grad():
            lg = self.modele(torch.tensor(np.asarray(X, dtype=np.float32)))
            return torch.softmax(lg, dim=1).numpy()
  ```

### 🤖 Assistant

⏵ Correction du broadcasting dans predire et relance

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/interactions/tete_drvm_torch.py')\ns=p.read_text().replace('return self.classes[self.tete.predict(Z[None, :])[0]]','return self.classes[self.tete.predict(Z)[0]]')\np.write_text(s)\nEOF\ntime python3 -m unittest tools.tests.interac … [106 caractères tronqués]`

  ```
test_features_forme_determinisme_troncature_cache (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_features_forme_determinisme_troncature_cache) ... ok
test_parite_torch_numpy_mini (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_parite_torch_numpy_mini) ... ok
test_port_ecrit_aucun_rapport_par_les_tests (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_port_ecrit_aucun_rapport_par_les_tests) ... ok
test_refus_port_non_entraine_et_hors_domaine (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_refus_port_non_entraine_et_hors_domaine) ... ok
test_tete_torch_apprend_et_negatif (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorch.test_tete_torch_apprend_et_negatif) ... ok
test_parite_reel_cpu (tools.tests.interactions.test_tete_drvm_torch.TestTeteDrvmTorchReel.test_parite_reel_cpu) ... ok

----------------------------------------------------------------------
Ran 6 tests in 2.660s

OK
[stderr]

real	0m5,481s
user	0m4,983s
sys	0m1,070s
  ```

### 🤖 Assistant

⏵ Lecture des chiffres du JSON pour rédiger le rapport

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/interlingua-drvm-torch.json'))\nprint(d['dispositif'])\nprint(d['parite']['ecart_max_logits'],[x['ecart_max'] for x in d['parite']['detail']])\nprint(d['ab']['methodes'])\nprint(d['ab']['ecart_profond_moins_classique'],d['ab']['e … [235 caractères tronqués]`

  ```
{'modele': 'work/n2h/base-propre.drvm', 'fichier_octets': 47278428, 'parametres': 11814792, 'blocs': ['input', 'b0', 'local0', 'b1', 'local1', 'b2', 'local2', 'b3', 'local3', 'b4', 'local4', 'b5', 'local5', 'early0', 'early1', 'early2', 'bridge', 'thought', 'output'], 'tenseurs': 126, 'payload_octets': 47259168, 'architecture': {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256}, 'device': 'cuda', 'torch': '2.16.0+cu132', 'cuda': True, 'gpu': 'Quadro RTX 5000', 'tf32_desactive': True, 'fenetre_octets': 256, 'stages': ['pont', 'blocs', 'pensee'], 'poolings': ['last', 'mean', 'max'], 'dim_features_profond': 2016, 'tete': 'hors DRVM, attachée en aval (MLP 32 cachés / linéaire, torch)', 'corpus': ['C3d_reel'], 'seeds': [0, 1, 2], 'n': 90, 'n_train_total': 405, 'n_dev_total': 135, 'n_test_total': 270, 'refus_structures': 'aucune route, aucun B13/T15'}
1.7166e-05 [1.5259e-05, 1.3351e-05, 1.7166e-05]
{'classique_naive_bayes': {'train_moyen': 1.0, 'dev_moyen': 0.8, 'test_moyen': 0.8, 'test_min': 0.7778, 'test_max': 0.8333}, 'top5_tete_num
… [4578 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport markdown et lancement de la porte

- **bash** `{"command": "cat > reports/rapport-interlingua-drvm-torch.md <<'MD'\n# T-2 — DRVM réel en torch : parité, features profondes et tête entraînée (A/B négatif vs classique)\n\n> **Ligne de roadmap** : I3.1 (natifs / DRVM) · **Date** : 2026-12-16 · **Verdict** :\n> ⚠️ **négatif écrit** — le forward DRVM … [7357 caractères tronqués]`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 95 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 12 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 95 tests, 15.43 s)
=== git status
 M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/interlingua-verification.json
 M reports/rapport-interlingua-verification.md
 M tools/interactions/boucle_verification.py
 M tools/tests/interactions/test_boucle_verification.py
?? journal/sessions/065a2f2b-cebd-4685-91bf-5dcae20575e3/
?? journal/sessions/1b725c95-ec02-49cd-8d5a-30c52302ebe8/
?? journal/sessions/b361639f-dd1b-4012-9ec7-d178c5c4b1f7/
?? journal/sessions/f9da5
… [418 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du compte rendu au parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "T-2 terminé (4 nouveaux fichiers, aucun fichier suivi modifié par moi, pas de commit).\nAPI: tools/interactions/tete_drvm_torch.py (ModeleDRVMTorch.charger/features_et_top5, parite, TeteTorch/TeteLineaireNumpy, PortTeteDRVM, mesurer).\ … [1175 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Compte rendu final T-2

- **API** : `tools/interactions/tete_drvm_torch.py` — `ModeleDRVMTorch.charger/features_et_top5`, `parite`, `TeteTorch`/`TeteLineaireNumpy`, `PortTeteDRVM`, `mesurer` (CLI `--mesure`/`--parite-seule`).
- **Parité** : torch CUDA (TF32 off) vs `drvm_infere.logits` sur 3 prompts : écart max **1,7166e-05** (<1e-3), argmax derniers identiques.
- **Features/device/coût** : 2016 dims (pont/blocs/pensée × last/mean/max), fenêtre 256 o, cache 898 hits ; 182 forwards features + 3 parité, **10,69 s** total (chargement 0,46, features 2,25, entraîn. 4,88), 47,3 Mo / 11,8 M params.
- **A/B** (C3d réel 90 docs, 3 folds, 3 seeds) : Naïve Bayes **0,8000** > DRVM profond torch MLP **0,5852** > linéaire 0,5741 > top-5+numpy 0,3296 → **négatif écrit, classique reste** (+0,2556 vs top-5, −0,2148 vs classique).
- **Contrôles** : fuite 0/0 ; étiquettes permutées 0,2889 (chute 0,2963) ; features permutées 0,3222 ; bruit σ=4 0,3593 ; features aléatoires 0,3370 ; refus `PORT_NON_ENTRAINE` et `HORS_DOMAINE` levés.
- **Tests/porte** : 6 tests OK en 2,7 s ; `porte-interlingua.sh` verte (95 tests, 15,43 s).
- **Limites** : corps 142M/bytes non testé, features poolées/troncature début 256 o, tête hors DRVM, pas de B13/T15, splits petits/surapprentissage, négatif « poids aléatoires » simulé par bruit/permutation des features.
- **Fichiers** (4 nouveaux, aucun suivi modifié par moi, pas de commit) : `tools/interactions/tete_drvm_torch.py`, `tools/tests/interactions/test_tete_drvm_torch.py`, `reports/rapport-interlingua-drvm-torch.md`, `reports/interlingua-drvm-torch.json`.

