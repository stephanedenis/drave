# Session DSH — relecture

- identifiant : `43dfce04-2a40-42f9-a4d6-febe5840ee03`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 13:01:21
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).

OBJECTIF (suite N4.13/N4.15) : N4.13 a ajouté 30 mots accentués ×3 au corpus N4.11 et obtenu **78/80 exact** (E160 153/160), les 2 échecs restants portant sur `île` (`î` absent des 30 mots). Tester une **nouvelle sélection pré-enregistrée de 30 mots accentués** qui **inclut des mots avec `î`** (et couvre accents variés : é/è/ê/à/â/ç/ù/ô/î, au moins 3 mots avec `î`) pris dans le corpus d'entraînement (`data/corpus_fr_train.txt` ou `corpus_fr.txt`), **hors vus/tenus** de N4.11/N4.13 (fuite 0, vérifie sur les 80 E80 et 160 E160 et le corpus de base), + leurs 3 formes par mot comme N4.13, pour atteindre ~1 264 paires (ou même volume + 90 paires = 1 354, documente). Réutilise par import ou adapte un nouveau script `tools/n4_diacritiques2.py` à partir de `tools/n4_diacritiques.py` (inspecte `grep -n 'def '\\|add_argument` et extraits ciblés ; ne modifie aucun fichier existant) ; entraîne q28 `work/nuit-26-11/q28.pt` avec le même protocole que N4.13 (800 pas, lot 4, lr 1e-4, terminateur, seed 1/0 identique ; sinon documente), évalue E80/E160 via `work/n4-sft-142m/eval_split.py` ; compare à 78/80. Pré-enregistre critère : même porte ≥80 % exact E80 ; contrôle négatif base q28 0/80 ; contrôle de fuite ; si la sélection n'est pas trouvable ou si le résultat baisse, négatif nommé honnête. Ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_diacritiques2.py`, `tools/tests/test_n4_diacritiques2.py`, `reports/rapport-n4-16-diacritiques-ile.md`, `reports/resultats-n4-16-diacritiques-ile.json`, `work/n4-diacritiques2/`.

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + tests verts ; limites (benchmark E80 80 paires, un seed, sélection orientée île = risque de sur-ajustement à nommer).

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

⏵ Inspection du dépôt et des scripts N4.13 existants

- **bash** `{"command": "ls; ls tools/n4_diacritiques.py tools/n4_diacritiques* 2>/dev/null; ls reports/ | grep -i n4-1 ; ls work/ | head -30; ls work/n4-sft-142m/ 2>/dev/null | head; ls data/ | grep -i corpus", "description": "List repo, N4 scripts, reports, work dirs"}`

  ```
AGENTS.md
bench
build
colab
data
dist
docs
drave-core
drave.egg-info
journal
lig-fr
models
__pycache__
pyproject.toml
Qtrinet-bootstrap.md
README.md
reports
REPRISE.md
run_8bit_perfection.py
run_clusters.py
run_cpu.py
run_encoding.py
run_harness.py
run_list_mode.py
run_precision.py
run_quantify.py
run_real_clusters.py
run_sparsity.py
run_value_encoding.py
sprints
src
tools
work
tools/n4_diacritiques.py
tools/n4_diacritiques.py
n4-10-split-regles.json
rapport-n4-10-split-regles.md
rapport-n4-11-couverture-regles.md
rapport-n4-12-robustesse.md
rapport-n4-13-diacritiques.md
rapport-n4-14-seed2.md
rapport-n4-15-multiseed.md
resultats-n4-11-couverture.json
resultats-n4-12-robustesse.json
resultats-n4-13-diacritiques.json
resultats-n4-14-seed2.json
resultats-n4-15-multiseed.json
a62-flux-int6
a62-flux-quant
a62-graine-reelle
a6.2-int4-robustesse
a6.2-int4-robustesse-en2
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
bilan-nuit-1213.md
calibration-v14
chantier
chef-v14
chrono-couches
clean
coalescence
c
… [1181 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/n4_diacritiques.py data/corpus_fr_train.txt data/corpus_fr.txt 2>/dev/null; grep -n 'def \\|add_argument' tools/n4_diacritiques.py | head -80", "description": "Inspect n4_diacritiques.py functions and args"}`

  ```
618 tools/n4_diacritiques.py
  46784 data/corpus_fr_train.txt
  48330 data/corpus_fr.txt
  95732 total
62:def sha256(chemin: pathlib.Path) -> str:
66:def utc() -> str:
70:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
74:def ecrire_jsonl(exemples: list[dict], chemin: pathlib.Path) -> None:
80:def compter_mots_corpus(texte: str) -> collections.Counter:
84:def est_accentue(mot: str) -> bool:
88:def mot_exclu(mot: str, mots_vus: set[str], mots_tenus: set[str]) -> bool:
99:def selectionner_mots(corpus_texte: str, mots_vus: list[str], mots_tenus: list[str],
112:def verifier_selection(mots: list[str], corpus_texte: str, mots_vus: list[str],
136:def paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:
153:def verifier_fuite_detaillee(exemples: list[dict], mots_tenus: list[str]) -> dict:
165:def generer_corpus_augmente(base: list[dict], mots: list[str], mots_tenus: list[str],
192:def selection_et_verification() -> dict:
220:def rediger_preregistrement(sel: dict, gen: dict, chemin_corpus: pathlib.Path,
276:def preparer(sortie_dir: pathlib.Path) -> dict:
336:def python_gpu() -> str:
341:def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
377:def lancer_
… [617 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du script N4.13 et de ses résultats

- **bash** `{"command": "sed -n '1,80p' tools/n4_diacritiques.py", "description": "Read n4_diacritiques.py header lines 1-80"}`

  ```
#!/usr/bin/env python3
"""n4_diacritiques.py — N4.13 : 30 mots accentués supplémentaires dans le train N4.11.

Sélection déterministe dans data/corpus_fr_train.txt : mots alphabétiques uniques
(>= 3 lettres) contenant au moins un accent, hors 49 mots vus et hors 10 mots tenus
(et hors toute sous-chaîne des mots tenus, dans les deux sens), classés par
fréquence décroissante puis lexicographiquement ; les 30 premiers.

Corpus augmenté = 784 paires N4.11 conservées + 8 règles × 30 mots × 2 casses
= 480 paires (mêmes transformations que tools/generer_consignes_couverture.py),
mélangées avec Random(0) puis ajoutées. Fuite des 10 mots tenus vérifiée à 0
(sous-chaîne insensible à la casse).

Critère pré-enregistré : POSITIF si exact(E80) > 73/80 strictement, avec base
q28 0/80 et fuite 0 ; sinon NÉGATIF NOMMÉ.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import pathlib
import random
import re
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools import generer_consignes_couverture as g  # noqa: 
… [1589 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' reports/rapport-n4-13-diacritiques.md; echo ---; sed -n '1,40p' reports/rapport-n4-15-multiseed.md; echo ---; ls work/n4-13* work/n4-diacritiques* work/n4-diacritiques2 2>/dev/null; python3 -c \"import json;d=json.load(open('reports/resultats-n4-13-diacritiques.json'));pr … [93 caractères tronqués]`

  ```
# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80
> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques/q28-diacritiques.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160 ; base q28 0/80.
> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déterministe par fréquence décroissante puis ordre lexicographique dans `data/corpus_fr_train.txt`, hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (vérifié) ; pré-enregistrement horodaté avant entraînement (`work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f...`, écrit 16:45:21 UTC ; entraînement 1
… [7196 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fonctions de sélection et génération N4.13

- **bash** `{"command": "sed -n '80,195p' tools/n4_diacritiques.py", "description": "Read selection/generation functions lines 80-195"}`

  ```
def compter_mots_corpus(texte: str) -> collections.Counter:
    return collections.Counter(m.casefold() for m in REGEX_MOT.findall(texte))


def est_accentue(mot: str) -> bool:
    return any(c in ACCENTUES for c in mot.casefold())


def mot_exclu(mot: str, mots_vus: set[str], mots_tenus: set[str]) -> bool:
    """Exclut vu/tenu et tout mot contenant un mot tenu ou contenu dans un mot tenu."""
    if mot in mots_vus or mot in mots_tenus:
        return True
    if any(t in mot for t in mots_tenus):
        return True
    if any(mot in t for t in mots_tenus):
        return True
    return False


def selectionner_mots(corpus_texte: str, mots_vus: list[str], mots_tenus: list[str],
                      n: int = N_MOTS) -> list[str]:
    """Sélection déterministe : fréquence décroissante puis lexicographique."""
    vus, tenus = set(mots_vus), set(mots_tenus)
    comptes = compter_mots_corpus(corpus_texte)
    candidats = [
        m for m in comptes
        if len(m) >= 3 and m.isalpha() and est_accentue(m) and not mot_exclu(m, vus, tenus)
    ]
    candidats.sort(key=lambda m: (-comptes[m], m))
    return candidats[:n]


def verifier_selection(mots: list[str], corpus_texte: str, m
… [3547 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '276,450p' tools/n4_diacritiques.py", "description": "Read preparation/training/eval functions"}`

  ```
def preparer(sortie_dir: pathlib.Path) -> dict:
    sortie_dir.mkdir(parents=True, exist_ok=True)
    prereg = sortie_dir / "preregistrement.md"
    if prereg.exists():
        raise SystemExit(f"pré-enregistrement déjà présent ({prereg}) : refus de réécrire")
    timestamp = utc()
    sel = selection_et_verification()
    mots = [m["mot"] for m in sel["mots_selectionnes"]]
    base = lire_jsonl(CORPUS_N411)
    gen = generer_corpus_augmente(base, mots, sel["liste_mots_tenus"], GRAINE)
    chemin_corpus = sortie_dir / "corpus_train_augmente.jsonl"
    chemin_ajoute = sortie_dir / "corpus_train_accentue_ajoute.jsonl"
    ecrire_jsonl(gen["augmente"], chemin_corpus)
    ecrire_jsonl(gen["ajoute"], chemin_ajoute)
    prereg.write_text(
        rediger_preregistrement(sel, gen, chemin_corpus, chemin_ajoute, timestamp),
        encoding="utf-8",
    )
    manifeste = {
        "tache": "N4.13 — mots accentués supplémentaires dans le train N4.11",
        "prepare_utc": timestamp,
        "pre_enregistrement": {
            "fichier": str(prereg.relative_to(RACINE)),
            "sha256": sha256(prereg),
            "gele_avant_entrainement": True,
        },
        "selection": sel,
  
… [6706 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture pré-enregistrement, verdict et rapport N4.13

- **bash** `{"command": "sed -n '195,275p' tools/n4_diacritiques.py", "description": "Read selection/preregistration lines 195-275"}`
