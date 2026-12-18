# Session DSH — relecture

- identifiant : `412fbc00-0c63-45a4-80a8-224bc199174a`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:13:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.

OBJECTIF : avancer N6.6f « v14 audit seulement » en réalisant la **pièce manquante n°1** du rapport `reports/rapport-rsn-preuve.md` § 5 : **sérialiser le chef v14** (MLP torch 384→64→14, dropout + arrêt précoce, features `Z_mots`) avec ses scalers/hyperparamètres éventuels, son empreinte sha256 et les métriques par fold, puis vérifier qu'un rechargement reproduit exactement les prédictions/métriques du banc publié (`reports/chef-v14-mlp-torch.json` : MLP torch MRR 0,0209 / corr +0,088 ; lexique 0,0262 / +0,162 ; nul 0,0168). Lis d'abord : `reports/rapport-rsn-preuve.md` § 5, `reports/rapport-chef-v14-mlp-torch.md` (ou `reports/chef-v14-mlp-torch.json`), `tools/chef_v14_mlp_torch.py`, `tools/chef_v14.py`, `tools/v14_francais.py`, `work/nuit-27-11/etats-2k.npz` (clés à inspecter), `work/nuit-27-11/paires-30k.json`. Ne lis pas le reste du dépôt.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/chef_v14_serialiser.py`, `tools/tests/test_chef_v14_serialiser.py`, `reports/chef-v14-mlp-torch.npz`, `reports/chef-v14-mlp-torch.meta.json`, `reports/rapport-chef-v14-checkpoint.md`, `reports/chef-v14-checkpoint.json`, `work/chef-v14/`. Ne modifie aucun fichier existant (surtout pas en-cours, roadmap, AGENTS, journal, tools/reports existants). Ne commite pas, ne fais pas `git add`. Utilise `work/venv-torch/bin/python` ou `~/gpu-env/bin/python` (CPU suffit ; pas de GPU lourd).

LIVRABLE : (1) outil qui entraîne les 5 folds (même recette/graine que `chef_v14_mlp_torch.py` ou recette documentée) et écrit un `.npz` compact (poids + architecture + moyennes/écarts si utilisés + éventuel vocabulaire) + `.meta.json` avec sha256, provenance, description des tenseurs, métriques par fold ; (2) vérification de rechargement : le chargement du `.npz` + inférence refait les prédictions au bit/à la tolérance près et retrouve les métriques publiées (ou signale tout écart de recette) ; (3) contrôles négatifs : sha256 altéré → refus nommé, tenseur manquant/mauvaise forme → refus nommé, comparaison au hasard/lexique conservée ; (4) test(s) verts ; (5) fiche verdict honnête : le checkpoint est sérialisé et rejouable, mais le chef reste **sous le lexique** et **non intégré** (pièces suivantes : adaptateur fins-de-mots, calibration, rôles). Ne prétends pas battre le lexique.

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

⏵ Lecture des documents et scripts de référence du chef v14

- **bash** `{"command": "ls -la reports/rapport-rsn-preuve.md reports/chef-v14-mlp-torch.md reports/chef-v14-mlp-torch.json tools/chef_v14_mlp_torch.py tools/chef_v14.py tools/v14_francais.py work/nuit-27-11/etats-2k.npz work/nuit-27-11/paires-30k.json 2>&1; echo \"---\"; ls -la work/venv-torch/bin/python ~/gpu … [96 caractères tronqués]`

  ```
ls: cannot access 'reports/chef-v14-mlp-torch.md': No such file or directory
-rw-r--r--. 1 stephane stephane     1070 28 nov 11:25 reports/chef-v14-mlp-torch.json
-rw-r--r--. 1 stephane stephane    18852 17 déc 09:25 reports/rapport-rsn-preuve.md
-rw-r--r--. 1 stephane stephane     7317 28 nov 11:25 tools/chef_v14_mlp_torch.py
-rw-------. 1 stephane stephane     8385 27 nov 16:42 tools/chef_v14.py
-rw-------. 1 stephane stephane    11522 27 nov 19:20 tools/v14_francais.py
-rw-r--r--. 1 stephane stephane 24801244 27 nov 22:15 work/nuit-27-11/etats-2k.npz
-rw-r--r--. 1 stephane stephane  4146202 27 nov 16:38 work/nuit-27-11/paires-30k.json
---
lrwxrwxrwx. 1 stephane stephane 7 31 jui 08:53 /home/stephane/gpu-env/bin/python -> python3
lrwxrwxrwx. 1 stephane stephane 7 28 nov 11:22 work/venv-torch/bin/python -> python3
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-preuve.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14_mlp_torch.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/chef-v14-mlp-torch.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-preuve.md</path>
<type>file</type>
<content>
1: # N6.6f — le bloc `preuve` dans le moteur Python, la parité 42/42 avec le bloc séparé, et le chef v14 audité
2: 
3: > **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
4: > **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Python** —
5: > `tools/rsn_blocs.py` (`--preuve`, `executer_preuve`) et `tools/drvm_infere.py`
6: > (`--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs identite,flou,preuve`) — avec **42/42**
7: > accords (verdict **et** code) avec `tools/bloc_preuve.py`, **36/36** preuves altérées
8: > rejetées, **42/42** rejeux identiques, les **6** codes de refus du contrat à parité, une clé
9: > inconnue refusée **`PREUVE_CLE`** (code 3), et la composition **`identite,flou,preuve`** qui
10: > laisse le document RSN **inchangé** (`4cfe5c19…`, `47651c6e…`, `c3b41454…`) tout en liant le
11: > verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.
12: > **Ce qui n'est pas livré** : le noyau CIC n'est **pas porté en Rust** — le kind `preuve` est
13: > déclarable par le manifeste
… [18450 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14_mlp_torch.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """chef_v14_mlp_torch.py — N6.3b3bis : le MLP en torch, avec arrêt précoce et dropout.
3: 
4: POURQUOI. N6.3b3 a conclu que le MLP numpy (384→64→14) ne bat pas le ridge et que sa corrélation
5: est nulle ; la fiche nomme la limite : « le MLP est en numpy (torch absent) ; une implémentation
6: torch pourrait faire mieux ». Torch est installé (2.15 CPU, venv `work/venv-torch`). Ce banc refait
7: le MLP **en torch**, sur les mêmes features (`Z_mots`), les mêmes 5 folds, avec **arrêt précoce**
8: (10 % du train en validation) et **dropout** — et compare au numpy, au ridge et au lexique.
9: 
10: SORTIE. `reports/chef-v14-mlp-torch.json` et un tableau.
11: 
12: USAGE.
13:   work/venv-torch/bin/python tools/chef_v14_mlp_torch.py --folds 5
14: """
15: from __future__ import annotations
16: 
17: import argparse, json, pathlib, random, sys
18: import numpy as np
19: 
20: RACINE = pathlib.Path(__file__).resolve().parent.parent
21: sys.path.insert(0, str(RACINE))
22: from tools.chef_v14 import chef_ridge, corr_centree, mrr
23: from tools.v14_francais
… [6815 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/chef-v14-mlp-torch.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.chef-v14-mlp-torch",
3:  "version": 1,
4:  "date": "2026-11-28",
5:  "dispositif": {
6:   "paires": 2000,
7:   "folds": 5,
8:   "torch": "2.15.0+cpu",
9:   "mlp": "384→64→14, ReLU, dropout 0.2, Adam, arrêt précoce (patience 20)",
10:   "features": "Z_mots",
11:   "graine": 0
12:  },
13:  "agregat": {
14:   "lexique": {
15:    "mrr_moyen": 0.0262,
16:    "mrr_ecart": 0.0027,
17:    "mrr_par_fold": [
18:     0.0219,
19:     0.0275,
20:     0.0301,
21:     0.0262,
22:     0.0251
23:    ],
24:    "corr_moyenne": 0.1617
25:   },
26:   "ridge": {
27:    "mrr_moyen": 0.0183,
28:    "mrr_ecart": 0.0009,
29:    "mrr_par_fold": [
30:     0.019,
31:     0.0178,
32:     0.0169,
33:     0.0195,
34:     0.0181
35:    ],
36:    "corr_moyenne": 0.1046
37:   },
38:   "mlp_torch": {
39:    "mrr_moyen": 0.0209,
40:    "mrr_ecart": 0.0029,
41:    "mrr_par_fold": [
42:     0.0203,
43:     0.0248,
44:     0.0203,
45:     0.0228,
46:     0.0163
47:    ],
48:    "corr_moyenne": 0.0878
49:   },
50:   "mlp_torch_nul": {
51:    "mrr_moyen": 0.0168,
52:    "mrr_eca
… [283 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de chef_v14.py, v14_francais.py et inspection des données

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/v14_francais.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/chef_v14.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """chef_v14.py — le chef `v14` du natif : un ridge `z(FR) → v14(EN)` sur le corpus parallèle.
3: 
4: POURQUOI. La cible française existe (N6.3a, [`rapport-v14-francais.md`]) ; la sonde linéaire sur
5: 30 articles de la DUDH était négative. La question de N6.3b est plus juste : **sur 800 paires
6: parallèles**, l'état du natif (`z`, la moyenne des états cachés) apprend-il la signature V14 de la
7: phrase anglaise appariée ? Et fait-il **mieux que le lexique** (l'instrument) sur les mêmes paires ?
8: 
9: LE DISPOSITIF.
10:   - corpus : les paires FR/EN d'OpenSubtitles (défaut 1 000) ;
11:   - cible : la signature V14 **anglaise** de la paire (décomposeur à graphe) ;
12:   - traits : `z` du texte **français** (le natif, fenêtre 192 octets) ;
13:   - découpage **par paire** (800/200, graine 0) — le même pour le chef et le lexique ;
14:   - chef : ACP (k=20) + ridge (λ=10), ajusté sur 800, évalué sur 200 ;
15:   - **la référence** : le lexique de `v14_francais.py` sur les **mêmes** 200 paires.
16: 
17: CE QUI EST MESURÉ. Corrélation **centrée**, **MRR**
… [8029 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/v14_francais.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """v14_francais.py — une signature V14 française par projection parallèle.
3: 
4: POURQUOI. Le chef `v14` du natif a besoin d'une cible **dans la langue du modèle**. Les trois
5: voies essayées jusqu'ici sont mortes : le pipeline de signature français de Panini est dominé
6: par le template (tous les mots rendent la même signature), le lexique français de base fait
7: 391 mots, et la projection sur 30 articles de la DUDH est au hasard (un mot qui n'apparaît que
8: dans l'article tenu à l'écart n'a pas de centroïde). Il reste la voie qui marche pour un
9: lexique : un **corpus parallèle** de phrases.
10: 
11: LE DISPOSITIF. Sur des paires FR/EN alignées :
12:   - la **cible** est la signature V14 du texte anglais (décomposeur à graphe, 7 542 mots) ;
13:   - les **traits** sont les mots de contenu français de la paire ;
14:   - le **lexique** est le centroïde **centré** des signatures des paires où le mot apparaît :
15:     `L[w] = moyenne(Y_a - Ybar)` sur les paires a qui contiennent w ;
16:   - la **prédiction** d'une paire est `Ybar + moyenne(
… [11479 caractères tronqués]
  ```

- **bash** `{"command": "work/venv-torch/bin/python - <<'EOF'\nimport numpy as np, json\nd=np.load('work/nuit-27-11/etats-2k.npz')\nprint('keys:', d.files)\nfor k in d.files:\n    a=d[k]\n    print(k, a.shape, a.dtype, (a.ravel()[:4] if a.size else None))\nraw=json.load(open('work/nuit-27-11/paires-30k.json',en … [325 caractères tronqués]`

  ```
keys: ['Y', 'Z_moyenne', 'Z_derniere', 'Z_mots', 'Z_max']
Y (2000, 14) float64 [0.4156  0.      0.07845 0.     ]
Z_moyenne (2000, 384) float64 [ 0.00712296  0.02041509  0.29069292 -0.08228305]
Z_derniere (2000, 384) float64 [-0.64831823 -0.99987078 -0.97021163 -0.80605018]
Z_mots (2000, 384) float64 [ 0.49635993 -0.17997405 -0.11159187  0.29725404]
Z_max (2000, 384) float64 [0.99996477 0.99999988 0.99999994 0.9991172 ]
paires-30k len: 30000 ex: dict_keys(['en', 'fr'])
{'en': "But it's better to learn the scale early.", 'fr': 'Mais pourtant, il faudrait que tu retiennes les gammes au plus vite.'}
2.15.0+cpu 2.5.5
  ```

### 🤖 Assistant

⏵ Vérification des splits, des données et de l'environnement pytest

- **bash** `{"command": "work/venv-torch/bin/python - <<'EOF'\nimport json, random, pathlib, numpy as np, sys, time\nsys.path.insert(0,'.')\nfrom tools.v14_francais import mots_fr\nd=np.load('work/nuit-27-11/etats-2k.npz')\nY=d['Y']; Z=d['Z_mots']\nraw=json.load(open('work/nuit-27-11/paires-30k.json',encoding=' … [781 caractères tronqués]`

  ```
docs 2000 Y (2000, 14) rowsum [1. 1. 1. 1. 1.] minmax 0.0 0.8485
taille 400 [1600, 1600, 1600, 1600, 1600] [400, 400, 400, 400, 400] overlap 0
vocab sizes [3977, 3976, 3990, 3973, 3962]
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pytest; print('pytest', pytest.__version__)
    ^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pytest'
[exit code: 1]
  ```

- **bash** `{"command": "~/gpu-env/bin/python -c \"import torch, numpy, pytest; print('gpu-env', torch.__version__, numpy.__version__, pytest.__version__)\" 2>&1; python3 -c \"import numpy, pytest; print('sys', numpy.__version__, pytest.__version__)\" 2>&1", "description": "Check torch and pytest in alternate P … [12 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import torch, numpy, pytest; print('gpu-env', torch.__version__, numpy.__version__, pytest.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pytest'
sys 2.5.3 9.1.1
  ```

- **bash** `{"command": "~/gpu-env/bin/python -c \"import torch, numpy; print('gpu-env', torch.__version__, numpy.__version__)\" 2>&1; work/venv-torch/bin/python -c \"import torch, numpy; print('venv-torch', torch.__version__, numpy.__version__)\" 2>&1; which python3; python3 -c \"import torch\" 2>&1 | tail -1" … [71 caractères tronqués]`

  ```
gpu-env 2.11.0+cu130 2.4.4
venv-torch 2.15.0+cpu 2.5.5
/usr/bin/python3
  ```

- **bash** `{"command": "python3 -c \"import torch, numpy, pytest; print('sys', torch.__version__, numpy.__version__, pytest.__version__)\" 2>&1", "description": "Check system Python torch, numpy, pytest versions"}`

  ```
sys 2.16.0+cu132 2.5.3 9.1.1
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de sérialisation et de vérification du chef v14

