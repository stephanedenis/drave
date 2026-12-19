# Session DSH — relecture

- identifiant : `c0ced085-db23-4b22-882b-07eb761af2e5`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 21:52:35
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **35 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (`~/gpu-env/bin/python`, torch CPU).

OBJECTIF (suite A6.2 calibration : `reports/rapport-a6.2-int4-calibration.md` a montré clipping_mse gagne EN 31,8228 mais dégrade FR 4,0371 ; asymétrique gagne FR 3,9698 mais perd EN 32,6215 ; naïf EN 32,4768 / FR 3,9899 ; flux constant 727 920). Tester un **compromis simple par alpha fixe de clipping** : pour α ∈ {0.80, 0.85, 0.90, 0.95, 1.00}, quantifier int4 G=32 avec `scale = α * max_abs / 7` (ou clipping à α × max_abs puis quantification int4 symétrique — définis précisément et garde la même convention de quantification que l'outil existant) et mesure la PPL test EN (`data/corpus_en_val.txt`, splits 0/2048, 10000/512, 20000/1024, seq 128, politique apprise top-1 k=1) et FR (`data/corpus_fr_val.txt`) ; réutilise par import `tools/a62_int4_calibration.py`/`tools/a62_flux_int6.py` (inspecte `grep -n 'def '` et extraits ciblés ; ne les modifie pas) dans un nouveau script `tools/a62_int4_alpha.py`. Contrôle : α=1.00 doit reproduire le naïf (32,4768 / 3,9899, écart ≤1e-4) ; poids aléatoires chute ; déterminisme 2 passes ; flux 727 920 constant ; JSON strict + test léger. Pré-enregistre dans `work/a62-alpha/preregistrement.md` : critère positif = un α qui améliore **les deux** PPL vs naïf (EN ≤ 32,4768 et FR ≤ 3,9899, borne naïve), sinon négatif nommé (trade-off) et tableau complet ; pas de seuil caché. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_int4_alpha.py`, `tools/tests/test_a62_int4_alpha.py`, `reports/rapport-a6.2-int4-alpha.md`, `reports/a6.2-int4-alpha.json`, `work/a62-alpha/`.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection des outils A6.2 existants et du rapport de calibration.

- **bash** `{"command": "ls tools/a62_int4_calibration.py tools/a62_flux_int6.py reports/rapport-a6.2-int4-calibration.md 2>&1; wc -l tools/a62_int4_calibration.py tools/a62_flux_int6.py reports/rapport-a6.2-int4-calibration.md; ls work/ 2>&1 | head -20; ls data/corpus_en_val.txt data/corpus_fr_val.txt 2>&1", " … [47 caractères tronqués]`

  ```
reports/rapport-a6.2-int4-calibration.md
tools/a62_flux_int6.py
tools/a62_int4_calibration.py
   957 tools/a62_int4_calibration.py
  1010 tools/a62_flux_int6.py
    68 reports/rapport-a6.2-int4-calibration.md
  2035 total
a62-calibration
a62-flux-int6
a62-flux-quant
a62-graine-reelle
a6.2-int4-robustesse
a6.2-int4-robustesse-en2
a62-latence
adaptateur-v14
agent-local
atomes_cohortes.py
attente_portes.sh
banc-contenu-run1.log
banc-contenu-run3b.log
banc-contenu-run3c.log
banc-contenu-run3.log
banc-contenu-verif.json
banc-performance
bge-m3-build.log
bge-m3.log
bge-test.log
data/corpus_en_val.txt
data/corpus_fr_val.txt
  ```

- **bash** `{"command": "grep -n 'def \\|^class \\|^import\\|^from\\|__main__' tools/a62_int4_calibration.py tools/a62_flux_int6.py | head -80", "description": "Show function definitions in A6.2 tools"}`

  ```
tools/a62_int4_calibration.py:29:from __future__ import annotations
tools/a62_int4_calibration.py:31:import argparse
tools/a62_int4_calibration.py:32:import datetime
tools/a62_int4_calibration.py:33:import hashlib
tools/a62_int4_calibration.py:34:import math
tools/a62_int4_calibration.py:35:import pathlib
tools/a62_int4_calibration.py:36:import sys
tools/a62_int4_calibration.py:37:import time
tools/a62_int4_calibration.py:38:from typing import Any, Callable
tools/a62_int4_calibration.py:40:import numpy as np
tools/a62_int4_calibration.py:41:import torch
tools/a62_int4_calibration.py:48:import tools.a62_routage_appris as a62  # noqa: E402
tools/a62_int4_calibration.py:49:import tools.a62_flux_quant as q  # noqa: E402
tools/a62_int4_calibration.py:50:import tools.a62_flux_int6 as f6  # noqa: E402
tools/a62_int4_calibration.py:80:def _sha256(chemin: pathlib.Path) -> str:
tools/a62_int4_calibration.py:84:def valider_methode(methode: Any) -> str:
tools/a62_int4_calibration.py:90:def valider_alphas(alphas: Any) -> tuple[float, ...]:
tools/a62_int4_calibration.py:111:def _quantifier_groupes_1d(x: torch.Tensor, bits: int, G: int, methode: str,
tools/a62_int4_calibration.py:187:def quantifi
… [3417 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-calibration.md", "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-calibration.md</path>
<type>file</type>
<content>
1: # A6.2 — Calibration des échelles int4 groupé G=32 : gain EN, perte FR (croisement de corpus)
2: - **Chiffre** : `clipping_mse` (grille alpha, MSE par groupe) PPL test **EN 31,8228** (réf f32 **32,2952**, naïf **32,4768** → gain **2,0137 %** vs naïf, **−1,46 %** vs f32, ≥0,1 % pré-enregistré) mais PPL **FR 4,0371** (naïf **3,9899**, f32 **3,9254** → **dégradée +1,183 %** vs naïf, IC95 ΔNLL vs f32 [0,01344 ; 0,04327]) ; flux **727 920 o/jeton** constant.
3: - **Chiffre (seconde calibration)** : `asymetrique_sans_zero` (min/max, niveaux −8..7, sans zéro-point) PPL **FR 3,9698** (gain **0,5038 %** vs naïf) mais PPL **EN 32,6215** (dégradée **+0,4455 %** vs naïf) → **aucun format ne gagne sur les deux corpus** ; verdict JSON `POSITIF_EN_GAIN_0_1_PCT_NEGATIF_FR` (positif branche gain EN, négatif robustesse FR nommé `NEGATIF_ROBUSTESSE_FR`, `positif_complet_sans_degrader_fr=false`).
4: - **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_calibration.py --mesure --json reports/a6.2-int4-calibration.json`, **29,61 s** CPU (1 thread), JSON strict 31 Ko
… [5955 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/ | grep -i 'a6.2' | head -20; ls work/a62-calibration work/a62-flux-int6 2>&1 | head -30; ls tools/tests/ | grep -i 'a62' | head -20", "description": "List a6.2 reports, work dirs, tests"}`

  ```
a6.2-flux-int6.json
a6.2-flux-quant.json
a6.2-hc.json
a6.2-int4-calibration.json
a6.2-int4-graine-reelle.json
a6.2-int4-robustesse-en2.json
a6.2-int4-robustesse.json
a6.2-residence.json
a6.2-routage-appris.json
flux-a6.2.json
rapport-a6.2-flux-int6.md
rapport-a6.2-flux-quant.md
rapport-a6.2-hc.md
rapport-a6.2-int4-calibration.md
rapport-a6.2-int4-graine-reelle.md
rapport-a6.2-int4-robustesse-en2.md
rapport-a6.2-int4-robustesse.md
rapport-a6.2-latence.md
rapport-a6.2-residence.md
rapport-a6.2-routage-appris.md
work/a62-calibration:
mesure.log
preregistrement.md
resume.txt
test.log

work/a62-flux-int6:
resume.txt
sortie_mesure.log
test_a62_flux_int6_graine.py
test_a62_flux_int6.py
test_a62_flux_quant.py
test_a62_int4_calibration.py
test_a62_latence.py
test_a62_routage_appris.py
  ```

- **bash** `{"command": "sed -n '1,125p' tools/a62_int4_calibration.py", "description": "Read constants and validators of calibration tool"}`

  ```
#!/usr/bin/env python3
"""a62_int4_calibration.py — A6.2 : calibration des échelles int4 groupé G=32.

Suite A6.2 : la quantification int4 groupée G=32 naïve (échelle f32 = max(|groupe|)/7)
atteint la porte ÷10 sur le corpus anglais de référence (PPL 32,4768 vs f32 32,2952)
mais la robustesse FR est négative (3,9899 > 3,9647). On teste ici des calibrations
DÉTERMINISTES des échelles par groupe, sans réentraînement des poids :

  * naif : échelle = max_abs / 7 (identique à tools/a62_flux_int6.py) ;
  * clipping_mse : grille alpha ∈ {0.70..1.00}, échelle = alpha*max_abs/7, choix par
    groupe du alpha minimisant la MSE de reconstruction des poids (égalités : plus
    petit alpha) ;
  * asymetrique_sans_zero : niveaux signés [-8..7], échelle = max(max/7, -min/8)
    (min/max du groupe, sans zéro-point), arrondi borné [-8, 7].

Tous gardent une seule échelle f32 par groupe de 32 poids (pas de zéro-point) : flux
constant attendu 727 920 o/jeton (k=1, 6 blocs, 8 experts), mesuré par
a62_flux_int6.flux_groupe. La PPL test utilise le même mètre que a62_flux_int6.py
(politique apprise top-1 k=1, tranches 0/2048, 10000/512, 20000/1024, seq 128,
a62.eval_perplexite en boucle fermée).

Pré-en
… [3560 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '125,285p' tools/a62_int4_calibration.py", "description": "Read quantization functions of calibration tool"}`

  ```
raise RefusQuant("VALEUR_NON_FINIE", nom)
    if m == "naif":
        deq, ech = f6.quantifier_groupes_1d(v, b, g, nom=nom)
        return deq, ech, {"methode": m, "n_groupes": len(ech),
                          "alpha_counts": None, "niveaux": None}
    qmax = float(f6.qmax_pour_bits(b))
    n = int(v.numel())
    reste = n % g
    pad = (g - reste) if reste else 0
    vp = torch.cat([v, torch.zeros(pad, dtype=torch.float32, device=v.device)]) if pad else v
    groupes = vp.reshape(-1, g)
    ng = int(groupes.shape[0])
    masque = None
    if pad:
        masque = torch.ones_like(vp, dtype=torch.bool)
        masque[n:] = False
        masque = masque.reshape(-1, g)
    if m == "clipping_mse":
        max_abs = groupes.abs().amax(dim=1)
        best_err = torch.full((ng,), float("inf"), dtype=torch.float32)
        best_deq = torch.zeros_like(groupes)
        best_scale = torch.zeros((ng,), dtype=torch.float32)
        best_idx = torch.zeros((ng,), dtype=torch.long)
        for ia, alpha in enumerate(vals):
            scale = max_abs * (float(alpha) / qmax)
            denom = torch.where(scale > 0, scale, torch.ones_like(scale))
            qv = torch.round(groupes / denom[:, 
… [6595 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '340,460p' tools/a62_int4_calibration.py", "description": "Read corpus measurement function"}`

  ```
inf_rejete = True
    return {
        "refus": refus,
        "refus_tous_nommes": bool(all(v["statut"] not in ("ACCEPTE", "EXCEPTION")
                                      for v in refus.values())),
        "json_strict": {"nan_rejete": nan_rejete, "inf_rejete": inf_rejete,
                        "serialisation_stricte": True},
    }


def _mesurer_corpus(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,
                    n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
                    seq: int = 128, epochs: int = 250, lr: float = 0.05,
                    l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000),
                    device: str = "cpu", seed: int = 20261218, n_boot: int = 1000,
                    methodes: tuple[str, ...] = METHODES,
                    ppl_f32_attendue: float | None = None,
                    ppl_naif_attendue: float | None = None) -> dict[str, Any]:
    """Mesure un corpus : politique apprise top-1 k=1, PPL test des formats int4."""
    t0 = time.perf_counter()
    methodes = tuple(valider_methode(m) for m in methodes)
    if len(set(methodes)) != len(methode
… [5416 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '600,790p' tools/a62_int4_calibration.py", "description": "Read main measurement orchestration"}`

  ```
"stats_quantification": stats_modeles,
        "controles": controles,
        "duree_mesure_s": round(float(time.perf_counter() - t0), 3),
    }


def _specs_corpus(corpus_chemins: tuple[pathlib.Path, ...]
                  ) -> list[tuple[str, pathlib.Path, float | None, float | None]]:
    connus = {
        CORPUS_EN.resolve(): ("en", PPL_F32_EN_ATTENDUE, PPL_NAIF_EN_ATTENDUE),
        CORPUS_FR.resolve(): ("fr", PPL_F32_FR_ATTENDUE, PPL_NAIF_FR_ATTENDUE),
    }
    specs: list[tuple[str, pathlib.Path, float | None, float | None]] = []
    for idx, chemin in enumerate(corpus_chemins):
        p = pathlib.Path(chemin)
        if p.resolve() in connus:
            nom, att_f32, att_naif = connus[p.resolve()]
        else:
            nom, att_f32, att_naif = f"corpus{idx}", None, None
        specs.append((nom, p, att_f32, att_naif))
    return specs


def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemins: tuple[pathlib.Path, ...] = (CORPUS_EN, CORPUS_FR),
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
 
… [8012 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '100,180p' tools/a62_flux_int6.py; echo ====; sed -n '210,340p' tools/a62_flux_int6.py", "description": "Read flux int6 quantization and flux functions"}`

  ```
def qmax_pour_bits(bits: Any) -> int:
    """Niveau maximal symétrique : int6 -> 31, int4 -> 7, int2 -> 1."""
    b = valider_bits(bits)
    return (1 << (b - 1)) - 1


# ------------------------------------------------------- quantification groupée

def quantifier_groupes_1d(x: torch.Tensor, bits: int, G: int,
                          nom: str = "") -> tuple[torch.Tensor, list[float]]:
    """Quantifie un vecteur f32 par groupes contigus de G poids (échelle f32/groupe).

    Symétrique signé : q ∈ [-(2^(b-1)-1), +(2^(b-1)-1)], échelle = max(|groupe|)/qmax,
    déquantifié = q × échelle. Le dernier groupe peut être partiel (ceil(n/G)).
    Retourne (vecteur f32 déquantifié, liste des échelles f32 dans l'ordre des groupes).
    """
    b = valider_bits(bits)
    g = valider_groupe(G)
    if not isinstance(x, torch.Tensor):
        raise RefusQuant("TYPE_INVALIDE", f"{nom}: {type(x).__name__}")
    if x.numel() == 0:
        raise RefusQuant("TENSEUR_VIDE", nom)
    v = x.detach().to(dtype=torch.float32).reshape(-1).contiguous()
    if not torch.isfinite(v).all():
        raise RefusQuant("VALEUR_NON_FINIE", nom)
    qmax = float(qmax_pour_bits(b))
    n = int(v.numel())
    reste =
… [8945 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '460,600p' tools/a62_int4_calibration.py", "description": "Read remaining corpus measurement controls"}`

  ```
"asymetrique_sans_zero": ("int4 G=32 asymétrique min/max sans zéro-point "
                                  "(niveaux -8..7), politique apprise top-1"),
        "poids_aleatoires": ("contrôle négatif : poids d'experts aléatoires, "
                             "politique apprise top-1"),
    }
    resultats: dict[str, Any] = {}
    for cle in cles:
        r = ppls[cle]
        ppl_val = r["perplexite"]
        if cle in methodes:
            schema = f"int{BITS}_g{GROUPE}_{cle}"
            flux_reg = int(flux)
            bits_reg = BITS
            g_reg: int | None = GROUPE
        else:
            schema = "f32"
            flux_reg = int(flux_top1_f32)
            bits_reg = 32
            g_reg = None
        delta = (None if cle == "f32" else
                 f6._ic_delta(r["nll"], ppls["f32"]["nll"], cle + "_ref", n_boot, seed))
        ecart_rel = (round((float(ppl_val) - ref_ppl) / ref_ppl, 6)
                     if ppl_val is not None and ref_ppl > 0 else None)
        resultats[cle] = {
            "description": descriptions.get(cle, cle),
            "schema_quantification": schema,
            "methode_calibration": cle if cle in methodes else None,
            "
… [5069 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def ' tools/a62_flux_quant.py | head -60; echo ====; grep -n 'def ' tools/a62_routage_appris.py | head -60", "description": "List helper functions in flux_quant and routage_appris"}`

  ```
99:    def __init__(self, code: str, message: str = "") -> None:
107:def tenseurs_experts_par_bloc(modele: a62.ModeleDRVM) -> list[list[str]]:
111:def parametres_experts_par_bloc(modele: a62.ModeleDRVM) -> list[int]:
125:def octets_bruts_par_parametre(schema: str) -> int:
131:def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
145:def _spec_schema(schema: str) -> dict[str, Any]:
151:def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
228:def _verifier_tenseur(t: torch.Tensor, nom: str = "") -> None:
237:def _quantifier_int8_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
247:def _quantifier_int2_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
257:def _axe_expert(nom: str) -> int:
268:def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
303:def copier_modele(modele: a62.ModeleDRVM) -> a62.ModeleDRVM:
320:def quantifier_modele(modele: a62.ModeleDRVM, schema: str) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
355:def degrader_poids_aleatoires(modele: a62.ModeleDRVM, seed: int = 424242,
379:def _ic_delta(nll_a: np.ndarray, nll_ref: np.ndarray, nom: str, n_boot: int,
388:def _fidelite_apprise_test(modele: a62.ModeleDRVM, d
… [3551 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/tests/test_a62_int4_calibration.py", "description": "Read calibration test style"}`

  ```
"""Tests rapides de A6.2 — calibration déterministe des échelles int4 G=32.

Couvre :
  * naïf identique bit-à-bit à a62_flux_int6.quantifier_groupes_1d ;
  * clipping MSE par groupe (échelles = alpha*max_abs/7, MSE <= naïf) ;
  * asymétrique min/max sans zéro-point (niveaux -8..7, une échelle/groupe) ;
  * déterminisme (2 passes) et groupes partiels/zeros ;
  * refus nommés et JSON strict ;
  * original intact bit-à-bit et flux constant 727 920 o/jeton ;
  * CLI borné réduit sur le petit modèle local (tmpdir, aucun fichier reports/).
"""
from __future__ import annotations

import json
import math
import pathlib
import subprocess
import sys
import tempfile
import unittest

import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import tools.a62_int4_calibration as cal  # noqa: E402
import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestQuantificationCalibree(unittest.TestCase):
    def setUp(self) -> None:
        g = torch.Generator().manual_seed(1234)
       
… [4469 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '120,320p' tools/tests/test_a62_int4_calibration.py", "description": "Read rest of calibration test file"}`

  ```
nom = "blocks.0.ffn.gate.weight"
        avant = modele.t[nom].detach().clone()
        flux = f6.flux_groupe(modele, 4, 32, 1)["octets_experts_par_jeton"]
        self.assertEqual(flux, 727_920)
        for meth in cal.METHODES:
            m, stats = cal.quantifier_modele_calibre(modele, meth, 4, 32)
            self.assertEqual(stats["n_tenseurs_experts"], 30)
            self.assertTrue(all(bool(torch.isfinite(t).all()) for t in m.t.values()))
            self.assertTrue(torch.equal(modele.t[nom], avant))
            if meth == "naif":
                m_f6, st_f6 = f6.quantifier_modele_groupes(modele, 4, 32)
                ecart = max(float((m.t[n] - m_f6.t[n]).abs().max().item())
                            for n in m.t if n.endswith("weight")
                            and any(s in n for s in ("gate", "up", "down")))
                self.assertEqual(ecart, 0.0)
                self.assertEqual(stats["n_echelles"], st_f6["n_echelles"])
            if meth == "clipping_mse":
                self.assertEqual(sum(stats["alpha_counts"].values()),
                                 stats["n_echelles"])
            # déterminisme 2 passes sur un tenseur
            t = modele.t[nom]
… [3135 caractères tronqués]
  ```

- **bash** `{"command": "cat work/a62-calibration/preregistrement.md; echo ====; cat work/a62-calibration/resume.txt | head -40; echo ====; sed -n '789,910p' tools/a62_int4_calibration.py", "description": "Read preregistration, resume, verdict builder"}`

  ```
# A6.2 — pré-enregistrement : calibration simple des échelles int4 groupé G=32

Écrit AVANT l'exécution du script de mesure `tools/a62_int4_calibration.py`.

## Question
La quantification int4 groupée G=32 naïve (échelle f32 = max(|groupe|)/7) atteint la porte
÷10 sur l'anglais de référence : PPL test 32,4768 (f32 32,2952), robustesse FR négative
(3,9899 > 3,9647). Une calibration déterministe des échelles par groupe, sans réentraînement
des poids, améliore-t-elle la PPL test ?

## Dispositif fixé
- Modèle `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), CPU,
  `torch.set_num_threads(1)`, graine 20261218.
- Corpus principal `data/corpus_en_val.txt` ; secondaire `data/corpus_fr_val.txt` si le temps.
- Tranches 0..2048 (train), 10000..10512 (dev), 20000..21024 (test), seq 128, fuite vérifiée 0.
- Politique linéaire apprise top-1 k=1, entraînée sur les états oracle du modèle f32
  (mêmes fonctions `a62_routage_appris` que `tools/a62_flux_int6.py`), PPL en boucle fermée
  par `a62.eval_perplexite` (même mètre que `a62_flux_int6.py`).
- Formats testés (tous à flux constant attendu 727 920 o/jeton, une échelle f32 par groupe,
  pas de zéro-point) :
  - `naif` : échelle = 
… [9902 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '155,190p' tools/a62_routage_appris.py; echo ====; sed -n '565,625p' tools/a62_routage_appris.py; echo ====; sed -n '621,670p' tools/a62_routage_appris.py", "description": "Read JSON strict, perplexity, training helpers"}`

  ```
# --------------------------------------------------------------------------- JSON strict

def _verifie_fini(v: Any, chemin: str = "racine") -> None:
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ValueError(f"valeur non finie interdite dans le JSON strict : {chemin}={v!r}")
    elif isinstance(v, dict):
        for k, x in v.items():
            _verifie_fini(x, f"{chemin}.{k}")
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v):
            _verifie_fini(x, f"{chemin}[{i}]")


def json_strict(donnees: dict[str, Any]) -> str:
    """Sérialise en JSON strict : aucun NaN/Inf, erreur explicite sinon."""
    _verifie_fini(donnees)
    return json.dumps(donnees, ensure_ascii=False, indent=1, allow_nan=False)


def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json_strict(donnees) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- modèle DRVM

class ModeleDRVM:
    """Petit DRVM `drave-n0` en torch f32, avec manifeste conservé pour le flux."""

    def __init__(self, manifest: 
… [5012 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '912,960p' tools/a62_int4_calibration.py; echo ====; ~/gpu-env/bin/python -c \"import torch, numpy; print(torch.__version__, numpy.__version__)\"", "description": "Read CLI main and check python env"}`

  ```
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — calibration des échelles int4 groupé G=32")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-int4-calibration.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", choices=("en", "fr", "both"), default="both",
                    help="corpus à mesurer (défaut : en + fr)")
    ap.add_argument("--n-train", type=int, default=2048)
    ap.add_argument("--n-dev", type=int, default=512)
    ap.add_argument("--n-test", type=int, default=1024)
    ap.add_argument("--seq", type=int, default=128)
    ap.add_argument("--epochs", type=int, default=250)
    ap.add_argument("--lr", type=float, default=0.05)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--seed", type=int, default=20261218)
    ap.add_argument("--boot", type=int, default=1000)
    args = ap.parse_args(argv)
    if not args.mesure and args.json is None:
        ap.print_help()
   
… [1048 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement puis du nouvel outil `tools/a62_int4_alpha.py`.

- **bash** `{"command": "mkdir -p work/a62-alpha && ls -la work/a62-alpha", "description": "Create work directory for alpha experiment"}`

  ```
total 0
drwxr-xr-x. 1 stephane stephane    0 18 déc 21:55 .
drwxr-xr-x. 1 stephane stephane 9072 18 déc 21:55 ..
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/a62-alpha/preregistrement.md", "content": "# A6.2 — pré-enregistrement : compromis par alpha fixe de clipping int4 G=32\n\nÉcrit AVANT l'exécution du script `tools/a62_int4_alpha.py`.\n\n## Question\nLa calibration `clipping_mse` pa … [4636 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/a62-alpha/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "sed -n '255,310p' tools/a62_flux_quant.py; sed -n '350,380p' tools/a62_flux_quant.py", "description": "Read expert axis and random degradation helper"}`

  ```
def _axe_expert(nom: str) -> int:
    suffixe = nom.split(".", 2)[-1] if nom.startswith("blocks.") else nom
    if suffixe.endswith("ffn.down.weight"):
        return 1
    if suffixe.endswith("ffn.gate.weight") or suffixe.endswith("ffn.up.weight"):
        return 0
    if suffixe.endswith("ffn.gate.bias") or suffixe.endswith("ffn.up.bias"):
        return 0
    raise RefusQuant("AXE_EXPERT_INCONNU", nom)


def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
                       ne: int | None = None) -> tuple[torch.Tensor, list[float]]:
    """Retourne (tenseur déquantifié en f32 sur le même device, liste d'échelles)."""
    spec = _spec_schema(schema)
    _verifier_tenseur(t, nom)
    t32 = t.detach().to(dtype=torch.float32)
    if schema == "f32":
        return t32.clone(), []
    if schema == "f16":
        q = t32.to(torch.float16)
        if not torch.isfinite(q).all():
            raise RefusQuant("DEBORDEMENT_F16", nom)
        return q.to(dtype=torch.float32), []
    if schema == "int8_par_tenseur":
        deq, echelle = _quantifier_int8_sym(t32)
        return deq, [echelle]
    if schema == "int2_par_tenseur":
        deq, echelle = _quantifier_int2_s
… [2672 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py", "content": "#!/usr/bin/env python3\n\"\"\"a62_int4_alpha.py — A6.2 : compromis par alpha fixe de clipping int4 groupé G=32.\n\nSuite de `tools/a62_int4_calibration.py` : `clipping_mse` (alpha choisi par groupe\n … [46626 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_int4_alpha.py", "content": "\"\"\"Tests légers de A6.2 — compromis par alpha fixe de clipping int4 G=32.\n\nCouvre :\n  * échelle exacte alpha*max_abs/7 par groupe et convention de quantification ;\n  * alpha=1.00 id … [9321 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_int4_alpha.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement des tests légers et vérification du déterminisme/α=1.00.

- **bash** `{"command": "timeout 180 ~/gpu-env/bin/python -m unittest tools.tests.test_a62_int4_alpha -v > work/a62-alpha/test.log 2>&1; echo EXIT:$?; tail -40 work/a62-alpha/test.log", "description": "Run new alpha test suite", "timeoutMs": 190000}`

  ```
EXIT:1

======================================================================
FAIL: test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_int4_alpha.TestCliAlpha.test_cli_mesure_bornee_tmpdir)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_int4_alpha.py", line 143, in test_cli_mesure_bornee_tmpdir
    self.assertEqual(r.returncode, 0, r.stderr[-2000:])
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 1 != 0 : Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py", line 952, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py", line 932, in main
    r = mesurer(modele_chemin=args.modele, corpus_chemins=chemins,
                n_train=args.n_train, n_dev=args.n_dev, n_test=args.n_test,
                seq=args.seq, epochs=args.epochs, lr=args.lr,
                device=args.device, seed=args.seed)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py", line 726, 
… [1149 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py", "old_string": "    donnees = {\n        \"Htr\": tr[\"H\"], \"Ltr\": tr[\"L\"], \"Otr\": tr[\"O\"], \"Ptr\": tr[\"P\"],\n        \"Hdv\": dv[\"H\"], \"Ldv\": dv[\"L\"], \"Odv\": dv[\"O\"], \"Pdv\": dv[\"P\"],\n  … [462 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_alpha.py has been updated successfully.
  ```

- **bash** `{"command": "timeout 180 ~/gpu-env/bin/python -m unittest tools.tests.test_a62_int4_alpha -v > work/a62-alpha/test.log 2>&1; echo EXIT:$?; tail -30 work/a62-alpha/test.log", "description": "Re-run alpha test suite", "timeoutMs": 190000}`

  ```
EXIT:0
test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_int4_alpha.TestCliAlpha.test_cli_mesure_bornee_tmpdir) ... ok
test_alpha_1_identique_modele_naif_et_original_intact (tools.tests.test_a62_int4_alpha.TestModeleAlpha.test_alpha_1_identique_modele_naif_et_original_intact) ... ok
test_determinisme_deux_passes (tools.tests.test_a62_int4_alpha.TestModeleAlpha.test_determinisme_deux_passes) ... ok
test_alpha_1_identique_naif_vecteur (tools.tests.test_a62_int4_alpha.TestQuantificationAlpha.test_alpha_1_identique_naif_vecteur) ... ok
test_alpha_inferieur_reduit_echelles (tools.tests.test_a62_int4_alpha.TestQuantificationAlpha.test_alpha_inferieur_reduit_echelles) ... ok
test_echelle_alpha_et_niveaux (tools.tests.test_a62_int4_alpha.TestQuantificationAlpha.test_echelle_alpha_et_niveaux) ... ok
test_refus_nommes_et_json_strict (tools.tests.test_a62_int4_alpha.TestQuantificationAlpha.test_refus_nommes_et_json_strict) ... ok

----------------------------------------------------------------------
Ran 7 tests in 10.286s

OK
  ```

### 🤖 Assistant

⏵ Exécution de la mesure complète EN+FR (5 α + contrôles) en CPU.

- **bash** `{"command": "timeout 300 ~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json > work/a62-alpha/mesure.log 2>&1; echo EXIT:$?; cat work/a62-alpha/resume.txt 2>&1 | head -60; echo ====; tail -5 work/a62-alpha/mesure.log", "description": "Run full alpha measurement  … [36 caractères tronqués]`

  ```
EXIT:0
=== A6.2 — COMPROMIS PAR ALPHA FIXE DE CLIPPING int4 G=32 ===
  date : 2026-12-19T02:59:54+00:00 · durée : 37.085 s
  verdict : NEGATIF_TRADE_OFF_ALPHA · positif=False · alphas_positifs=[]
  --- corpus en : data/corpus_en_val.txt (1024 jetons test, seq=128) ---
    f32                  PPL=32.2952 flux=4658688 ΔPPL_vs_f32= +0.00% ΔPPL_vs_naif= -0.56%
    naif                 PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56% ΔPPL_vs_naif= +0.00%
    alpha_0.80           PPL=31.3174 flux=727920 ΔPPL_vs_f32= -3.03% ΔPPL_vs_naif= -3.57%
    alpha_0.85           PPL=31.5781 flux=727920 ΔPPL_vs_f32= -2.22% ΔPPL_vs_naif= -2.77%
    alpha_0.90           PPL=31.8625 flux=727920 ΔPPL_vs_f32= -1.34% ΔPPL_vs_naif= -1.89%
    alpha_0.95           PPL=32.05 flux=727920 ΔPPL_vs_f32= -0.76% ΔPPL_vs_naif= -1.31%
    alpha_1.00           PPL=32.4768 flux=727920 ΔPPL_vs_f32= +0.56% ΔPPL_vs_naif= +0.00%
    poids_aleatoires     PPL=62.6681 flux=4658688 ΔPPL_vs_f32=+94.05% ΔPPL_vs_naif=+92.96%
    contrôles : fuite=0 déterministe=True aléatoire_chute=True (PPL 62.6681) alpha1_reproduit_naif=True
  --- corpus fr : data/corpus_fr_val.txt (1024 jetons test, seq=128) ---
    f32                  PPL=3.925
… [1428 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du JSON strict et des contrôles, puis rédaction de la fiche verdict.

- **bash** `{"command": "ls -l reports/a6.2-int4-alpha.json; ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, math\np=pathlib.Path('reports/a6.2-int4-alpha.json')\nraw=p.read_text()\nassert 'NaN' not in raw and 'Infinity' not in raw\nd=json.loads(raw)\nprint('schema', d['schema'], d['version'], d['ligne'],  … [1016 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 44825 18 déc 21:59 reports/a6.2-int4-alpha.json
schema drave.a6.2-int4-alpha 1 A6.2 durée 37.085
verdict NEGATIF_TRADE_OFF_ALPHA False NEGATIF_TRADE_OFF_ALPHA []
alpha_1_00_tous_reproduisent_naif True
deterministe True
poids_aleatoires_chute_confirmee True
refus_tous_nommes True
preregistrement_intact True
script_a62_flux_int6_intact True
script_a62_int4_calibration_intact True
flux {'attendu': 727920, 'mesures': {'en': 727920, 'fr': 727920}, 'ok': True}
en f32 32.2952 naif 32.4768
en a1 {'cle': 'alpha_1.00', 'perplexite_test': 32.4768, 'ppl_naif_mesuree': 32.4768, 'ppl_naif_attendue': 32.4768, 'ecart_ppl_vs_naif_mesure': 0.0, 'ecart_vs_attendue': 0.0, 'reproduit_naif_1e_4': True, 'identique_bit_a_bit_a62_flux_int6': True}
en det True rand 62.6681 True fid {'exactitude_top1': 0.993, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None}
en split 0 {'train': '9082ddb265ced407a3e45b5b70fb6620c8b094357b3b5849c60523831ce4907c', 'dev': 'd6c0fd38f2c60e7af44fe1927bad0f33c09d826a472cb1e2bdcf5a21b8c1e8ed', 'test': '469d8a37b37614428c67bf5418ac4ead7bc7a82400dceae813efcde6937456dc'}
fr f32 3.9254 naif 3.9899
fr a1 {'cle': 'alpha_1.00', 'perplexite_test'
… [562 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nd=json.load(open('reports/a6.2-int4-alpha.json'))\nfor nom in ['en','fr']:\n    print('==',nom)\n    for cle in ['naif','alpha_0.80','alpha_0.85','alpha_0.90','alpha_0.95','alpha_1.00']:\n        r=d['resultats_corpus'][nom]['resultats'][cle]\ … [299 caractères tronqués]`

  ```
== en
naif ppl 32.4768 nll 3.48053 erreur_rel_moy 0.0693692 erreur_rel_max 0.07119207
alpha_0.80 ppl 31.3174 nll 3.44417 erreur_rel_moy 0.20000001 erreur_rel_max 0.20000006
alpha_0.85 ppl 31.5781 nll 3.45247 erreur_rel_moy 0.14999999 erreur_rel_max 0.15000006
alpha_0.90 ppl 31.8625 nll 3.46143 erreur_rel_moy 0.09999996 erreur_rel_max 0.10000002
alpha_0.95 ppl 32.05 nll 3.4673 erreur_rel_moy 0.06628844 erreur_rel_max 0.06770746
alpha_1.00 ppl 32.4768 nll 3.48053 erreur_rel_moy 0.0693692 erreur_rel_max 0.07119207
== fr
naif ppl 3.9899 nll 1.38378 erreur_rel_moy 0.0693692 erreur_rel_max 0.07119207
alpha_0.80 ppl 4.2039 nll 1.43601 erreur_rel_moy 0.20000001 erreur_rel_max 0.20000006
alpha_0.85 ppl 4.1296 nll 1.41817 erreur_rel_moy 0.14999999 erreur_rel_max 0.15000006
alpha_0.90 ppl 4.0341 nll 1.39479 erreur_rel_moy 0.09999996 erreur_rel_max 0.10000002
alpha_0.95 ppl 4.0151 nll 1.39006 erreur_rel_moy 0.06628844 erreur_rel_max 0.06770746
alpha_1.00 ppl 3.9899 nll 1.38378 erreur_rel_moy 0.0693692 erreur_rel_max 0.07119207
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-alpha.md", "content": "# A6.2 — Compromis par alpha fixe de clipping int4 groupé G=32 : négatif (trade-off EN/FR)\n- **Chiffre** : **aucun α fixe ne tient les deux bornes naïves** ; le meilleur compromis α=0,95  … [7031 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-alpha.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "nl -ba reports/rapport-a6.2-int4-alpha.md | sed -n '1,14p'; echo ====; git status --short -- tools/a62_int4_alpha.py tools/tests/test_a62_int4_alpha.py reports/rapport-a6.2-int4-alpha.md reports/a6.2-int4-alpha.json work/a62-alpha; echo ====; git status --short | head -20", "description … [44 caractères tronqués]`

  ```
1	# A6.2 — Compromis par alpha fixe de clipping int4 groupé G=32 : négatif (trade-off EN/FR)
     2	- **Chiffre** : **aucun α fixe ne tient les deux bornes naïves** ; le meilleur compromis α=0,95 donne PPL test EN **32,0500** (gain **1,3137 %** vs naïf 32,4768, f32 32,2952) mais FR **4,0151** (dégradée **+0,6317 %** vs naïf 3,9899, f32 3,9254).
     3	- **Chiffre (tableau)** : EN décroît linéairement avec α (0,80 : **31,3174** · 0,85 : 31,5781 · 0,90 : 31,8625 · 0,95 : 32,0500 · 1,00 : 32,4768) tandis que FR se dégrade d'autant plus que α baisse (0,80 : **4,2039** · 0,85 : 4,1296 · 0,90 : 4,0341 · 0,95 : 4,0151 · 1,00 : 3,9899) ; flux **727 920 o/jeton** constant pour tous les α.
     4	- **Verdict** : **`NEGATIF_TRADE_OFF_ALPHA`** (`positif=false`, `alphas_positifs=[]`) — aucun candidat α ∈ {0,80, 0,85, 0,90, 0,95} n'a EN ≤ 32,4768 ET FR ≤ 3,9899 ; tous gagnent en EN et perdent en FR, de façon monotone ; aucun seuil caché.
     5	- **Mesure** : commande `~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json`, **37,085 s** CPU (1 thread), JSON strict **44,8 Ko** ; références reproduites (EN f32 32,2952 / naïf 32,4768 ; FR f32 3,9254 / naïf 3,9899
… [2527 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/a62-alpha; echo ====; ~/gpu-env/bin/python - <<'PY'\nimport json\nd=json.load(open('reports/a6.2-int4-alpha.json'))\nprint('prereg sha', d['dispositif']['preregistrement']['sha256'])\nprint('refus count', len(d['controles']['refus']), 'codes', sorted({v['code'] for v in d['c … [368 caractères tronqués]`

  ```
total 20
drwxr-xr-x. 1 stephane stephane   92 18 déc 21:59 .
drwxr-xr-x. 1 stephane stephane 9072 18 déc 21:55 ..
-rw-r--r--. 1 stephane stephane 2318 18 déc 21:59 mesure.log
-rw-------. 1 stephane stephane 4922 18 déc 21:55 preregistrement.md
-rw-r--r--. 1 stephane stephane 2273 18 déc 21:59 resume.txt
-rw-r--r--. 1 stephane stephane 1027 18 déc 21:59 test.log
====
prereg sha ad005f68a6074af3878fd09d8db36b770dc70b43b4fb2d489893cce708c2345a
refus count 15 codes ['ALPHA_INVALIDE', 'AXE_EXPERT_INCONNU', 'BITS_INVALIDE', 'DIVISIBILITE_EXPERT', 'GROUPE_INVALIDE', 'NE_INVALIDE', 'TENSEUR_VIDE', 'TYPE_INVALIDE', 'VALEUR_NON_FINIE']
json strict {'nan_rejete': True, 'inf_rejete': True, 'serialisation_stricte': True}
diff alpha1 0.0 0.0
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent.

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "A6.2 alpha fixe de clipping int4 G=32 — TERMINÉ, verdict négatif nommé NEGATIF_TRADE_OFF_ALPHA.\n\nRésultats (PPL test, politique apprise top-1 k=1, 1024 jetons/corpus, CPU 1 thread, 37,085 s) :\n- EN : f32 32,2952 ; naïf 32,4768 ; α=0 … [3362 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Résultat A6.2 alpha fixe : négatif trade-off EN/FR

1. fait — aucun α ne gagne EN et FR ; meilleur compromis α=0,95 : EN 32,0500 (−1,31 % vs naïf), FR 4,0151 (+0,63 % dégradé) ; α=0,80 EN 31,3174 mais FR 4,2039 ; verdict NEGATIF_TRADE_OFF_ALPHA.
2. fichiers — `tools/a62_int4_alpha.py` ; `tools/tests/test_a62_int4_alpha.py` ; `reports/rapport-a6.2-int4-alpha.md` ; `reports/a6.2-int4-alpha.json` ; `work/a62-alpha/{preregistrement.md,mesure.log,resume.txt,test.log}`.
3. mesure — `~/gpu-env/bin/python tools/a62_int4_alpha.py --mesure --json reports/a6.2-int4-alpha.json` → 37,085 s, JSON strict 44,8 Ko ; test `python -m unittest tools.tests.test_a62_int4_alpha -v` → 7 tests OK (10,286 s).
4. contrôle négatif — poids aléatoires : EN 62,6681 / FR 26,0807 (chute confirmée) ; α=1,00 = naïf bit-à-bit 32,4768/3,9899 (écart 0) ; déterminisme 2 passes, flux 727 920, fuite 0, SHA intact.
5. ce qui pourrait le rendre faux — 1 024 jetons/corpus, petit modèle 11,8 M, une graine, politique apprise sur f32 non réentraînée, α global unique, saturation (1−α)·max_abs.
6. limites — non testé : 30B, QAT, réentraînement politique quantifiée, IC bootstrap, autres corpus/graines, latence matérielle.
7. prochaine action — tester une calibration conjointe EN+FR par groupe/tenseur ou une politique réentraînée sur modèle quantifié.
8. diff d'état — ligne en-cours (≤ 60 mots) : « A6.2 : alpha fixe de clipping int4 G=32 testé (0,80–1,00) ; aucun α n'améliore EN et FR à la fois (α=0,95 : EN 32,0500, FR 4,0151 vs naïf 32,4768/3,9899) ; verdict négatif nommé NEGATIF_TRADE_OFF_ALPHA, flux 727 920 constant. Prochaine action : calibration conjointe EN+FR. »
9. commit — aucun.
10. blocage — aucun.

