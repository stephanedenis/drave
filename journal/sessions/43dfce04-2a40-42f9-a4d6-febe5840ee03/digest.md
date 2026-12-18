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

  ```
tenus = g.mots_uniques(DATA_VAL)
    mots = selectionner_mots(corpus_texte, vus, tenus, N_MOTS)
    verif = verifier_selection(mots, corpus_texte, vus, tenus, N_MOTS)
    if not verif["conforme"]:
        raise AssertionError(f"sélection non conforme : {verif}")
    comptes = compter_mots_corpus(corpus_texte)
    return {
        "regle": ("mots alphabétiques uniques (len >= 3) contenant au moins un accent "
                  "(àâäçéèêëîïôöùûüÿœæ), hors 49 mots vus et hors 10 mots tenus ni leurs "
                  "sous-chaînes (dans les deux sens), triés par fréquence décroissante dans "
                  "data/corpus_fr_train.txt puis ordre lexicographique ; 30 premiers"),
        "corpus_source": "data/corpus_fr_train.txt",
        "corpus_source_sha256": sha256(CORPUS_FR),
        "mots_vus": len(vus),
        "mots_tenus": len(tenus),
        "liste_mots_tenus": tenus,
        "mots_selectionnes": [
            {"mot": m, "frequence": comptes[m],
             "accents": sorted({c for c in m.casefold() if c in ACCENTUES})}
            for m in mots
        ],
        "verification": verif,
    }


def rediger_preregistrement(sel: dict, gen: dict, chemin_corpus: pathlib.Path,
 
… [3132 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '450,618p' tools/n4_diacritiques.py", "description": "Read evaluation/report/main lines 450-618"}`

  ```
libelle = (f"NEGATIF_N4_13 : exact(E80) = {exact_n}/{n} ({e80['exact_pct']:.2f} %) "
                   f"<= {REF_EXACT_N}/{REF_N} ({ref_pct:.2f} %) — pas d'amélioration stricte")
    return {
        "code": code, "positif": positif, "negatif_nomme": None if positif else code,
        "libelle": libelle,
        "critere": "exact(E80) > 73/80 strictement, avec base q28 0/80 et fuite 0",
        "exact_n": exact_n, "n": n, "reference_exact_n": REF_EXACT_N, "reference_n": REF_N,
        "base_exact_n": base_exact_n, "base_n": base_n, "fuite_occurrences": fuite_occ,
    }


def evaluer(sortie_dir: pathlib.Path) -> dict:
    prereg = sortie_dir / "preregistrement.md"
    modele = sortie_dir / "q28-diacritiques.pt"
    if not prereg.exists() or not modele.exists():
        raise SystemExit("pré-enregistrement ou modèle absent : lancer preparer puis entrainer")
    manifeste = json.loads((sortie_dir / "manifeste.json").read_text(encoding="utf-8"))
    base_res = lancer_eval(
        INIT_Q28, [("tenus_canonique", EVAL_E80)],
        sortie_dir / "eval_base_q28_e80.json", sortie_dir / "eval_base_q28_e80.log",
    )
    train_res = lancer_eval(
        modele, [("tenus_canonique", EVAL_E8
… [6873 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'seed\\|manual_seed\\|Random\\|def ' tools/n4_multiseed.py | head -60; echo ---; grep -n 'seed\\|manual_seed\\|add_argument' tools/sft_natif.py | head -40", "description": "Inspect seed handling in multiseed and sft_natif"}`

  ```
2:"""n4_multiseed.py — N4.15 : stabilité multi-seed (seeds 1..5) de N4.13/N4.14.
4:Généralise tools/n4_seed2.py avec un seed paramétrable (sans modifier
5:tools/sft_natif.py ni tools/n4_seed2.py). Réutilise les évaluations déjà
6:mesurées des seeds 1 (N4.13) et 2 (N4.14), entraîne et évalue les seeds 3, 4, 5
35:SEED2_REF = RACINE / "tools" / "n4_seed2.py"
36:SORTIE_DEFAUT = RACINE / "work" / "n4-multiseed"
37:RAPPORT_JSON = RACINE / "reports" / "resultats-n4-15-multiseed.json"
38:RAPPORT_MD = RACINE / "reports" / "rapport-n4-15-multiseed.md"
40:# Évaluations existantes réutilisées (seeds 1 et 2, et base q28).
43:        "torch_manual_seed": 1, "random_seed": 0,
45:    2: {"chemin": RACINE / "work" / "n4-seed2" / "eval_seed2.json",
46:        "torch_manual_seed": 2, "random_seed": 2,
47:        "source": "N4.14 (tools/n4_seed2.py, évaluation existante)"},
49:EVAL_BASE = RACINE / "work" / "n4-seed2" / "eval_base.json"
65:def sha256(chemin: pathlib.Path) -> str:
69:def utc() -> str:
73:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
77:def _refuser_constante(x: str):
81:def verifier_fini(obj) -> None:
93:def lire_json_strict(chemin: pathlib.Path):
100:def ecrire_json_strict(obj, c
… [3374 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration des mots candidats accentués et des jeux E80/E160

- **bash** `{"command": "sed -n '1,80p' tools/tests/test_n4_diacritiques.py; echo '---REGLES---'; grep -n 'REGLES\\|LIBELLES' tools/generer_consignes_couverture.py | head; sed -n '1,60p' tools/generer_consignes_couverture.py", "description": "Inspect N4.13 tests and rule definitions"}`

  ```
#!/usr/bin/env python3
"""Tests de N4.13 : `tools/n4_diacritiques.py`."""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402
from tools import n4_diacritiques as n  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"
CORPUS_FR = RACINE / "data" / "corpus_fr_train.txt"
CORPUS_N411 = RACINE / "work" / "n4-couverture" / "corpus_train_couverture.jsonl"
RAPPORT_JSON = RACINE / "reports" / "resultats-n4-13-diacritiques.json"
PREREG = RACINE / "work" / "n4-diacritiques" / "preregistrement.md"


def test_selection_deterministe_et_conforme():
    texte = CORPUS_FR.read_text(encoding="utf-8")
    vus = g.mots_uniques(DATA_TRAIN)
    tenus = g.mots_uniques(DATA_VAL)
    m1 = n.selectionner_mots(texte, vus, tenus, n.N_MOTS)
    m2 = n.selectionner_mots(texte, vus, tenus, n.N_MOTS)
    assert m1 == m2
    assert len(m1) == 30
    assert len(set(m1)) == 30
    assert all(n.est_accentue(m) for m in m1)
    assert m1[0] == "mêm
… [5344 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, collections, json, pathlib, re\nsys.path.insert(0,'.')\nfrom tools import generer_consignes_couverture as g\nfrom tools import n4_diacritiques as n\nR=pathlib.Path('.')\ntxt=(R/'data/corpus_fr_train.txt').read_text(encoding='utf-8')\ncomp=n.com … [1006 caractères tronqués]`

  ```
vus 49 tenus 10 {'plage', 'vent', 'nuage', 'orage', 'neige', 'tour', 'forêt', 'pont', 'île', 'désert'}
cand 4065
é 3625 [('mesurée', 410), ('vérifié', 389), ('vérifie', 375), ('découpage', 365), ('vérification', 358), ('tronqués', 333), ('réel', 325), ('réponse', 322)]
è 216 [('règle', 404), ('caractères', 356), ('première', 347), ('critère', 314), ('près', 286), ('hypothèse', 268), ('dernière', 200), ('parallèles', 179)]
ê 74 [('têtes', 153), ('fenêtres', 112), ('arrête', 98), ('requête', 90), ('honnête', 87), ('arrêt', 63), ('arrêter', 44), ('prêt', 38)]
à 3 [('delà', 359), ('voilà', 7), ('deçà', 5)]
â 31 [('tâche', 196), ('tâches', 85), ('câblage', 49), ('grâce', 34), ('câble', 32), ('câblé', 24), ('câblés', 9), ('bâti', 6)]
ç 62 [('leçon', 172), ('traçage', 157), ('façon', 123), ('français', 107), ('annonçait', 88), ('reçoit', 47), ('reçue', 27), ('reçu', 22)]
ù 0 []
ô 35 [('contrôle', 279), ('côté', 256), ('plutôt', 200), ('côtés', 133), ('tôt', 72), ('clôture', 46), ('rôle', 43), ('côte', 38)]
î 76 [('entraînement', 386), ('chaîne', 331), ('entraîné', 264), ('croît', 120), ('boîte', 106), ('entraînée', 92), ('entraîner', 69), ('décroît', 49)]
base 784 tenus occ {}
E80 80 tenu
… [278 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des mots en « ù » et des contraintes de couverture

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys,pathlib,re,collections\nsys.path.insert(0,'.')\nfrom tools import generer_consignes_couverture as g\nfrom tools import n4_diacritiques as n\nimport json\nR=pathlib.Path('.')\nvus=set(g.mots_uniques(n.DATA_TRAIN)); tenus=set(g.mots_uniques(n.DATA … [964 caractères tronqués]`

  ```
data/corpus_fr_train.txt ù 1 [('où', 1003)]
data/corpus_fr_train.txt à 6 [('à', 10974), ('déjà', 788), ('là', 592), ('delà', 359), ('voilà', 7), ('deçà', 5)]
data/corpus_fr_train.txt â 31 [('tâche', 196), ('tâches', 85), ('câblage', 49), ('grâce', 34), ('câble', 32), ('câblé', 24)]
data/corpus_fr_train.txt ç 63 [('ça', 363), ('leçon', 172), ('traçage', 157), ('façon', 123), ('français', 107), ('annonçait', 88)]
data/corpus_fr_train.txt î 76 [('entraînement', 386), ('chaîne', 331), ('entraîné', 264), ('croît', 120), ('boîte', 106), ('entraînée', 92)]
data/corpus_fr_train.txt ô 38 [('dépôt', 580), ('contrôle', 279), ('côté', 256), ('plutôt', 200), ('côtés', 133), ('tôt', 72)]
data/corpus_fr_train.txt où freq 1003
data/corpus_fr_train.txt len2 [('où', 1003), ('là', 592), ('ça', 363), ('dû', 31), ('év', 29), ('dé', 23), ('ré', 15), ('né', 13), ('mê', 2), ('tê', 2), ('cô', 1), ('fé', 1), ('hô', 1), ('sé', 1), ('sê', 1), ('té', 1), ('vé', 1)]
data/corpus_fr.txt ù 1 [('où', 1044)]
data/corpus_fr.txt à 6 [('à', 11457), ('déjà', 825), ('là', 614), ('delà', 365), ('voilà', 7), ('deçà', 5)]
data/corpus_fr.txt â 31 [('tâche', 215), ('tâches', 102), ('câblage', 54), ('grâce', 34), ('câble', 32)
… [720 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Simulation de la sélection stratifiée par accents requis

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys,pathlib,json\nsys.path.insert(0,'.')\nfrom tools import generer_consignes_couverture as g\nfrom tools import n4_diacritiques as n\nR=pathlib.Path('.')\ntxt=(R/'data/corpus_fr_train.txt').read_text(encoding='utf-8')\ncomp=n.compter_mots_corpus(tx … [1389 caractères tronqués]`

  ```
30
1 mesurée 410 ['é'] sel13sub
2 règle 404 ['è'] 
3 têtes 153 ['ê'] sel13sub
4 delà 359 ['à'] 
5 tâche 196 ['â'] 
6 leçon 172 ['ç'] 
7 où 1003 ['ù'] 
8 contrôle 279 ['ô'] 
9 entraînement 386 ['î'] 
10 chaîne 331 ['î'] 
11 entraîné 264 ['é', 'î'] 
12 vérifié 389 ['é'] 
13 vérifie 375 ['é'] 
14 découpage 365 ['é'] 
15 vérification 358 ['é'] 
16 caractères 356 ['è'] 
17 première 347 ['è'] 
18 tronqués 333 ['é'] 
19 réel 325 ['é'] 
20 réponse 322 ['é'] 
21 critère 314 ['è'] 
22 densité 314 ['é'] 
23 corrigé 309 ['é'] 
24 débit 298 ['é'] 
25 près 286 ['è'] sel13sub
26 états 286 ['é'] sel13sub
27 sémantique 280 ['é'] 
28 linéaire 278 ['é'] 
29 réservoir 275 ['é'] 
30 qualité 271 ['é'] 
accents {'é': 17, 'è': 5, 'ê': 1, 'à': 1, 'â': 1, 'ç': 1, 'ù': 1, 'ô': 1, 'î': 3}
sel13 overlaps set()
  ```

### 🤖 Assistant

⏵ Simulation avec exclusion des sous-chaînes des mots N4.13

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys,pathlib,json\nsys.path.insert(0,'.')\nfrom tools import generer_consignes_couverture as g\nfrom tools import n4_diacritiques as n\nR=pathlib.Path('.')\ntxt=(R/'data/corpus_fr_train.txt').read_text(encoding='utf-8')\ncomp=n.compter_mots_corpus(tx … [1179 caractères tronqués]`

  ```
1 vérifié 389 ['é']
2 règle 404 ['è']
3 arrête 98 ['ê']
4 delà 359 ['à']
5 tâche 196 ['â']
6 leçon 172 ['ç']
7 où 1003 ['ù']
8 contrôle 279 ['ô']
9 entraînement 386 ['î']
10 chaîne 331 ['î']
11 entraîné 264 ['é', 'î']
12 vérifie 375 ['é']
13 découpage 365 ['é']
14 vérification 358 ['é']
15 caractères 356 ['è']
16 première 347 ['è']
17 tronqués 333 ['é']
18 réel 325 ['é']
19 réponse 322 ['é']
20 critère 314 ['è']
21 densité 314 ['é']
22 corrigé 309 ['é']
23 débit 298 ['é']
24 sémantique 280 ['é']
25 linéaire 278 ['é']
26 réservoir 275 ['é']
27 qualité 271 ['é']
28 étendre 269 ['é']
29 hypothèse 268 ['è']
30 témoin 259 ['é']
accents {'é': 17, 'è': 5, 'ê': 1, 'à': 1, 'â': 1, 'ç': 1, 'ù': 1, 'ô': 1, 'î': 3}
all unique True
  ```

### 🤖 Assistant

⏵ Recherche de la notion « 3 formes par mot » et du protocole exact

- **bash** `{"command": "grep -rn '3 formes\\|trois formes\\|×3\\||x3\\|3 formes par mot' reports/rapport-n4-13-diacritiques.md tools/n4_diacritiques.py docs/pilotage/en-cours.md 2>/dev/null | head -20; echo ---; grep -n 'N4.13\\|N4.15\\|N4.16\\|île' docs/pilotage/en-cours.md | head -30", "description": "Search … [40 caractères tronqués]`

  ```
---
3:**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence, robustesse négative FR/EN2 ; **N4.13–15** 78/80, 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 163 f. / 1 641 JSON**)**
47:- **N4.11–N4.15 — consignes courtes (18/12).** 8 règles couvertes, mots tenus exclus : **N4.11 73/80 (91,25 %)** ; **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80) ; **N4.13 diacritiques 78/80 (97,5 %)** ; **N4.14 seed 2 73/80** ; **N4.15 5 seeds : 75,00/80 ± 2,55** (E160 146,60 ± 4,22) ; contrôles 0/80, fuite 0 ; limite : règle inédite zéro-shot **0/98** ([N4.11](../../reports/rapport-n4-11-couverture-regles.md) · [N4.12](../../reports/rapport-n4-12-robustesse.md) · [N4.13](../../reports/rapport-n4-13-diacritiques.md) · [N4.14](../../reports/rapport-n4-14-seed2.md) · [N4.15](../../reports/rapport-n4-15-multiseed.md)).
79:**N** : N1 neural corpus/contrastif (seuil 50 %/F1 0,5 non atteint) ; N2 porte propre 2,6835 et palier 1 v4 (34 M RoPE évalué, refusé R2) ; **N4.11 73/80**, **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80), **N4.13 78/80**, **N4.14 seed2 73/80**, **N4.15 5 seeds 75,00 ± 2,55** ; zéro-shot règle 0/
… [214 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/tests/test_n4_diacritiques.py | tail -40; echo ---; wc -l tools/tests/test_n4_diacritiques.py; echo ---; sed -n '1,80p' work/n4-diacritiques/synthese.json", "description": "Read rest of N4.13 tests and synthesis"}`

  ```
par_q = {e["q"]: e["r"] for e in p1}
    assert par_q["Mets en majuscules : même"] == "MÊME"
    assert par_q["Mets en minuscules : MÊME"] == "même"
    assert par_q["Écris trois fois : nœud"] == "nœud nœud nœud"
    assert par_q["Mets entre guillemets : modèle"] == "« modèle »"
    assert par_q["Mets entre parenthèses : MODÈLE"] == "(MODÈLE)"


def test_corpus_augmente_1264_et_fuite():
    base = n.lire_jsonl(CORPUS_N411)
    assert len(base) == 784
    sel = n.selection_et_verification()
    mots = [x["mot"] for x in sel["mots_selectionnes"]]
    tenus = g.mots_uniques(DATA_VAL)
    gen = n.generer_corpus_augmente(base, mots, tenus, 0)
    assert gen["n_base"] == 784
    assert gen["n_ajoute"] == 480
    assert gen["n_total"] == 1264
    assert gen["augmente"][:784] == base
    assert all(v == 158 for v in gen["par_regle"].values())
    assert sum(gen["par_regle"].values()) == 1264
    assert len({e["q"] for e in gen["augmente"]}) == 1264
    assert gen["fuite"]["fuite"] is False
    assert gen["fuite"]["occurrences_train"] == 0
    texte = " ".join(e["q"] + " " + e["r"] for e in gen["augmente"]).casefold()
    for t in tenus:
        assert t.casefold() not in texte
    gen2 = n
… [2234 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification GPU et lecture des tests de verdict

- **bash** `{"command": "sed -n '120,214p' tools/tests/test_n4_diacritiques.py", "description": "Read remaining N4.13 tests"}`

  ```
def test_verdict_pre_enregistre_strict():
    base = {"exact_n": 0, "n": 80}

    def e80(k):
        return {"exact_n": k, "n": 80, "exact_pct": round(100.0 * k / 80, 2)}

    pos = n.decider_verdict(e80(74), base, 0)
    assert pos["code"] == "POSITIF_N4_13" and pos["positif"] is True
    assert pos["negatif_nomme"] is None
    neg73 = n.decider_verdict(e80(73), base, 0)
    assert neg73["code"] == "NEGATIF_N4_13" and neg73["positif"] is False
    assert neg73["negatif_nomme"] == "NEGATIF_N4_13"
    neg72 = n.decider_verdict(e80(72), base, 0)
    assert neg72["code"] == "NEGATIF_N4_13" and neg72["positif"] is False
    inv_base = n.decider_verdict(e80(80), {"exact_n": 1, "n": 80}, 0)
    assert inv_base["code"] == "INVALIDE_CONTROLE_BASE" and inv_base["positif"] is False
    inv_fuite = n.decider_verdict(e80(80), base, 1)
    assert inv_fuite["code"] == "INVALIDE_FUITE" and inv_fuite["positif"] is False
    assert n.decider_verdict(e80(74), base, 1)["positif"] is False


def test_resumer_eval_par_regle():
    res = {"jeux": {"j": {"n": 3, "exact_n": 1, "prefixe_n": 2, "exact": "1/3",
                            "prefixe": "2/3", "details": [
        {"q": "Répète : forêt", "atten
… [2987 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader; ls -l work/nuit-26-11/q28.pt work/n4-sft-142m/eval_split.py tools/sft_natif.py; ~/gpu-env/bin/python -c \"import torch;print(torch.__version__,torch.cuda.is_available(),torch.cuda.device_co … [64 caractères tronqués]`

  ```
0, Quadro RTX 5000, 1115 MiB, 16384 MiB, 3 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %
-rw-r--r--. 1 stephane stephane      3255 15 déc 09:32 tools/sft_natif.py
-rw-r--r--. 1 stephane stephane      2250 15 déc 11:11 work/n4-sft-142m/eval_split.py
-rw-r--r--. 1 stephane stephane 567776365 27 nov 06:39 work/nuit-26-11/q28.pt
2.11.0+cu130 True 2
  ```

### 🤖 Assistant

⏵ Lecture de sft_natif.py pour confirmer les graines internes

- **bash** `{"command": "sed -n '1,90p' tools/sft_natif.py", "description": "Read training script seed and loop details"}`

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

- **bash** `{"command": "sed -n '1,100p' work/n4-sft-142m/eval_split.py", "description": "Read evaluation script"}`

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
… [1041 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification anticipée des occurrences des mots sélectionnés hors train

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys,pathlib,json\nsys.path.insert(0,'.')\nfrom tools import generer_consignes_couverture as g\nfrom tools import n4_diacritiques as n\nR=pathlib.Path('.')\ntxt=(R/'data/corpus_fr_train.txt').read_text(encoding='utf-8')\ncomp=n.compter_mots_corpus(tx … [1252 caractères tronqués]`

  ```
base {}
E80 {}
E160 {}
nb 30 ['où', 'règle', 'vérifié', 'entraînement', 'vérifie', 'découpage', 'delà', 'vérification', 'caractères', 'première', 'tronqués', 'chaîne', 'réel', 'réponse', 'critère', 'densité', 'corrigé', 'débit', 'sémantique', 'contrôle', 'linéaire', 'réservoir', 'qualité', 'étendre', 'hypothèse', 'entraîné', 'témoin', 'tâche', 'leçon', 'arrête']
  ```

### 🤖 Assistant

⏵ Création de tools/n4_diacritiques2.py (bloc 1/5)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "content": "#!/usr/bin/env python3\n\"\"\"n4_diacritiques2.py — N4.16 : 30 mots accentués variés incluant `î`, ajoutés au train N4.11.\n\nSélection déterministe dans data/corpus_fr_train.txt, pré-enregistrée a … [3101 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout de la sélection et vérification (bloc 2/5)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "    if any(x in mot or mot in x for x in n413):\n        return True\n    return False\n", "new_string": "    if any(x in mot or mot in x for x in n413):\n        return True\n    return False\n … [4093 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout génération corpus, contrôles de fuite et pré-enregistrement (bloc 3/5)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "        and resultat[\"au_moins_3_mots_avec_ile\"]\n    )\n    return resultat\n", "new_string": "        and resultat[\"au_moins_3_mots_avec_ile\"]\n    )\n    return resultat\n\n\ndef paires_a … [9434 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification de la porte pré-enregistrée dans N4.11/N4.13

- **bash** `{"command": "grep -n '80 %\\|80%\\|critère\\|seuil\\|64/80\\|73/80\\|74/80' reports/rapport-n4-11-couverture-regles.md reports/rapport-n4-13-diacritiques.md reports/rapport-n4-15-multiseed.md | head -40", "description": "Check preregistered criteria wording in reports"}`

  ```
reports/rapport-n4-11-couverture-regles.md:1:# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
reports/rapport-n4-11-couverture-regles.md:2:> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
reports/rapport-n4-11-couverture-regles.md:3:> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
reports/rapport-n4-11-couverture-regles.md:7:> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822`).
reports/rapport-n4-11-couverture-regles.md:19:## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)
reports/rapport-n4-11-couverture-regles.md:56:1. **Porte principale** : **exact ≥ 80 % sur `E80`** (soit ≥ 64/80), évaluation greedy 32 octets,
reports/rapport-n4-11-couverture-regles.md:62:4. **Contrôles négatifs devant
… [2854 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout préparation et entraînement (bloc 4/5)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "    return \"\\n\".join(lignes) + \"\\n\"\n", "new_string": "    return \"\\n\".join(lignes) + \"\\n\"\n\n\ndef preparer(sortie_dir: pathlib.Path) -> dict:\n    sortie_dir.mkdir(parents=True, ex … [5669 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout évaluation, verdict, rapport et CLI (bloc 5/5)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "        \"## Critère pré-enregistré\",\n        f\"- **Positif** si et seulement si `exact(E80) > {REF_EXACT_N}/{REF_N}` strictement \"\n        f\"(référence N4.11 = 73/80 = 91,25 % ; N4.13 = 7 … [1243 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Finalisation de n4_diacritiques2.py : évaluation, verdict, JSON, CLI

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "    meta.write_text(json.dumps(info, ensure_ascii=False, indent=1, allow_nan=False) + \"\\n\",\n                    encoding=\"utf-8\")\n    return info\n", "new_string": "    meta.write_text(js … [13391 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Nettoyage d'un commentaire et vérification syntaxique

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "    texte_prereg = rediger_preregistrement(sel, gen, controles, chemin_corpus,\n                                            chemin_ajoute, timestamp)\n    # Remplacer le paragraphe de critère pa … [316 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

- **bash** `{"command": "~/gpu-env/bin/python -m py_compile tools/n4_diacritiques2.py && echo COMPILE_OK", "description": "Compile new script to check syntax"}`

  ```
COMPILE_OK
  ```

### 🤖 Assistant

⏵ Exécution du pré-enregistrement N4.16 et contrôle du corpus

- **bash** `{"command": "~/gpu-env/bin/python tools/n4_diacritiques2.py --etape preparer --sortie-dir work/n4-diacritiques2", "description": "Run N4.16 preparation and preregistration"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 736, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 713, in main
    m = preparer(sortie_dir)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 381, in preparer
    texte_prereg = rediger_preregistrement(sel, gen, controles, chemin_corpus,
                                            chemin_ajoute, timestamp)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 301, in rediger_preregistrement
    f"(minimum {sel['verification']['nb_mots_ile_min']}) ; "
                ~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
KeyError: 'nb_mots_ile_min'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Correction de la clé manquante et relance du pré-enregistrement

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "        \"nb_mots_avec_ile\": couverture[ACCENT_ILE],\n        \"au_moins_3_mots_avec_ile\": couverture[ACCENT_ILE] >= MIN_MOTS_ILE,", "new_string": "        \"nb_mots_avec_ile\": couverture[ACC … [134 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

- **bash** `{"command": "~/gpu-env/bin/python tools/n4_diacritiques2.py --etape preparer --sortie-dir work/n4-diacritiques2", "description": "Rerun N4.16 preparation after fix"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 737, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 714, in main
    m = preparer(sortie_dir)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 382, in preparer
    texte_prereg = rediger_preregistrement(sel, gen, controles, chemin_corpus,
                                            chemin_ajoute, timestamp)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", line 313, in rediger_preregistrement
    f"- Total : {gen['n_total']} paires (`{chemin_corpus.relative_to(RACINE)}`, "
                                           ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/usr/lib64/python3.13/pathlib/_local.py", line 385, in relative_to
    raise ValueError(f"{str(self)!r} is not in the subpath of {str(other)!r}")
ValueError: 'work/n4-diacritiques2/corpus_train_augmente.jsonl' is not in the subpath of '/home/stephane/Data13TB/stephane/GitHub/Qtrinet'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Résolution des chemins de sortie et relance

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "def preparer(sortie_dir: pathlib.Path) -> dict:\n    sortie_dir.mkdir(parents=True, exist_ok=True)", "new_string": "def preparer(sortie_dir: pathlib.Path) -> dict:\n    sortie_dir = sortie_dir.r … [61 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:\n    prereg = sortie_dir / \"preregistrement.md\"", "new_string": "def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> … [97 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "def evaluer(sortie_dir: pathlib.Path) -> dict:\n    prereg = sortie_dir / \"preregistrement.md\"", "new_string": "def evaluer(sortie_dir: pathlib.Path) -> dict:\n    sortie_dir = sortie_dir.reso … [57 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py", "old_string": "def generer_rapport_json(sortie_dir: pathlib.Path,\n                         tests_resultat: str = \"non renseigné\") -> dict:\n    manifeste = json.loads((sortie_dir / \"manifeste.json\").read_ … [303 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance du pré-enregistrement N4.16

- **bash** `{"command": "~/gpu-env/bin/python tools/n4_diacritiques2.py --etape preparer --sortie-dir work/n4-diacritiques2", "description": "Run N4.16 preparation after path fix"}`

  ```
{"prepare_utc": "2026-12-18 18:06:43 UTC", "prereg_sha256": "2f411cdc8ccbab1c6a9833d50a400ac2614d268e68831b18a0167788070cbbbf", "mots": ["où", "règle", "vérifié", "entraînement", "vérifie", "découpage", "delà", "vérification", "caractères", "première", "tronqués", "chaîne", "réel", "réponse", "critère", "densité", "corrigé", "débit", "sémantique", "contrôle", "linéaire", "réservoir", "qualité", "étendre", "hypothèse", "entraîné", "témoin", "tâche", "leçon", "arrête"], "accents": {"é": 17, "è": 5, "ê": 1, "à": 1, "â": 1, "ç": 1, "ù": 1, "ô": 1, "î": 3}, "corpus": {"n_total": 1264, "fuite": false}}
  ```

### 🤖 Assistant

⏵ Lancement de l'entraînement N4.16 sur GPU 1 (tâche de fond)

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_diacritiques2.py --etape entrainer --sortie-dir work/n4-diacritiques2", "description": "Train N4.16 model on GPU 1", "run_in_background": true}`

  ```
started background job bash-3139
  ```

- **bash** `{"command": "sed -n '1,80p' work/n4-diacritiques2/preregistrement.md", "description": "Inspect N4.16 preregistration file"}`

  ```
# N4.16 — Pré-enregistrement : 30 mots accentués variés (dont î) ajoutés au train N4.11

**Horodatage d'écriture (UTC)** : 2026-12-18 18:06:43 UTC — rédigé avant tout entraînement.

## Question
L'ajout au corpus N4.11 de 30 mots accentués variés incluant au moins 3 mots avec `î`
(8 règles × 30 × 2 casses = 480 paires ; volume total identique à N4.13 = 1264 paires)
améliore-t-il strictement l'exact sur E80 (80 paires, 10 mots tenus) par rapport à N4.13
(78/80) et à N4.11 (73/80) ?

## Sélection déterministe (gelée)
- Règle : mots alphabétiques uniques du corpus data/corpus_fr_train.txt, accentués, hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus, hors sous-chaînes des tenus et des mots N4.13 (dans les deux sens) ; quotas déterministes : un mot le plus fréquent par accent requis (é/è/ê/à/â/ç/ù/ô), puis les 3 mots les plus fréquents contenant î, puis complément par fréquence décroissante puis lexicographique jusqu'à 30 mots ; ordre final fréquence décroissante puis lexicographique ; exception unique documentée : « où » (len 2), seul mot à ù.
- 30 mots retenus : où, règle, vérifié, entraînement, vérifie, découpage, delà, vérification, caractères, première, tronqués, chaîne, réel, réponse, 
… [4178 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création des tests N4.16 (bloc 1/2) pendant l'entraînement

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests de N4.16 : `tools/n4_diacritiques2.py`.\"\"\"\nfrom __future__ import annotations\n\nimport hashlib\nimport json\nimport pathlib\nimport sys\nimport t … [3488 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction du test d'exclusion (pas de sélection sur mini-corpus incomplet)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py", "old_string": "    texte = (\"forêt forêts mégaforêt île îles tour tournée contour étoile \"\n             \"mesurée têtes même vérifié règle entraînement\")\n    mots = n.selectionner_mots(texte, s … [1727 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des tests paires/corpus/verdict (bloc 2/3)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py", "old_string": "    mauvais2 = n.verifier_selection([\"règle\", \"ünic\"], texte,\n                                    sorted(vus), sorted(tenus), sorted(n413), 2)\n    assert mauvais2[\"conforme\"]  … [3082 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des tests verdict, rapport JSON strict et main (bloc 3/3)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py", "old_string": "        assert len((pathlib.Path(d1) / \"c.jsonl\").read_text().splitlines()) == 1264\n        assert len((pathlib.Path(d1) / \"a.jsonl\").read_text().splitlines()) == 480\n", "new_st … [5806 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques2.py has been updated successfully.
  ```

### 👤 Utilisateur

background job bash-3139 (bash: CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_diacritiques2.py --etape entrainer --sortie-dir work/n4-diacritiques2) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Entraînement terminé ; lecture du résultat et évaluation E80/E160

- **job_output** `{"job_id": "bash-3139"}`

  ```
{"entrainement": {"debut_utc": "2026-12-18 18:06:52 UTC", "fin_utc": "2026-12-18 18:07:50 UTC", "prereg_sha256": "2f411cdc8ccbab1c6a9833d50a400ac2614d268e68831b18a0167788070cbbbf", "commande": ["/home/stephane/gpu-env/bin/python", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py", "--init", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt", "--data", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/corpus_train_augmente.jsonl", "--pas", "800", "--lot", "4", "--lr", "0.0001", "--device", "cuda", "--terminateur", "--sortie", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/q28-diacritiques-ile.pt"], "cuda_visible_devices": "1", "torch_manual_seed": 1, "random_seed": 0, "sortie": "work/n4-diacritiques2/q28-diacritiques-ile.pt", "sortie_sha256": "91b1a7308350ea61293506902b56201ec9cac8a690dd275090e20be798cbc81f", "log": "work/n4-diacritiques2/train.log"}}
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_diacritiques2.py --etape evaluer --sortie-dir work/n4-diacritiques2", "description": "Evaluate N4.16 model on E80 and E160", "timeoutMs": 300000}`

  ```
{"e80_exact": "76/80", "verdict": "NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à N4.13 malgré porte ≥ 80 %"}
  ```

### 🤖 Assistant

⏵ Analyse des échecs E80/E160 et résultats N4.16

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\ns=json.load(open('work/n4-diacritiques2/synthese.json'))\nfor k in ['base_q28_e80','e80','e160']:\n    r=s[k]; print(k,r['exact'],r['prefixe'],r['exact_pct'])\n    print(' par_regle', {a:(b['exact'],b['prefixe']) for a,b in r['par_regle'].item … [161 caractères tronqués]`

  ```
base_q28_e80 0/80 0/80 0.0
 par_regle {'repete': ('0/10', '0/10'), 'maj': ('0/10', '0/10'), 'min': ('0/10', '0/10'), 'deux': ('0/10', '0/10'), 'parentheses': ('0/10', '0/10'), 'guillemets': ('0/10', '0/10'), 'crochets': ('0/10', '0/10'), 'trois_fois': ('0/10', '0/10')}
 echecs [('Répète : désert', 'désert', 'The Stars of the Stars est un f', 'repete'), ('Répète : forêt', 'forêt', 'Robert Bourgeois (né le à Sai', 'repete'), ('Répète : neige', 'neige', "The Beach (en ) est un film d'a", 'repete'), ('Répète : nuage', 'nuage', 'Review (Review of the Stars) es', 'repete'), ('Répète : orage', 'orage', 'Review of the Stars (Review of', 'repete'), ('Répète : plage', 'plage', 'Review of the Stars : Review of', 'repete'), ('Répète : pont', 'pont', 'Review of the Star Wars, né le', 'repete'), ('Répète : tour', 'tour', 'The Story of the Story of the S', 'repete'), ('Répète : vent', 'vent', 'Review of the Station of the St', 'repete'), ('Répète : île', 'île', 'Retour de la marine : Retour de', 'repete'), ('Mets en majuscules : désert', 'DÉSERT', "De l'argent de l'argent de l'ar", 'maj'), ('Mets en majuscules : forêt', 'FORÊT', 'Mets en majuscules : March 2009', 'maj'), ('Mets en majuscules : ne
… [7200 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques2.py -q", "description": "Run N4.16 unit tests before JSON report"}`

  ```
.......                                                                  [100%]
7 passed in 3.38s
  ```

### 🤖 Assistant

⏵ Génération du JSON N4.16 avec résultats des tests

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques2.py -q | tee work/n4-diacritiques2/tests.log; ~/gpu-env/bin/python tools/n4_diacritiques2.py --etape rapport --sortie-dir work/n4-diacritiques2 --tests-resultat \"7 passed (pytest, work/n4-diacritiques2/tests.log)\"", "description": "Sa … [46 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed in 3.48s
{"rapport": "reports/resultats-n4-16-diacritiques-ile.json", "verdict": "NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à N4.13 malgré porte ≥ 80 %"}
  ```

### 🤖 Assistant

⏵ Extraction des métadonnées finales pour la fiche verdict

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nm=json.load(open('work/n4-diacritiques2/manifeste.json'))\nt=json.load(open('work/n4-diacritiques2/train_meta.json'))\ns=json.load(open('work/n4-diacritiques2/synthese.json'))\nr=json.load(open('reports/resultats-n4-16-diacritiques-ile.json')) … [919 caractères tronqués]`

  ```
prereg 2026-12-18 18:06:43 UTC 2f411cdc8ccbab1c6a9833d50a400ac2614d268e68831b18a0167788070cbbbf
train 2026-12-18 18:06:52 UTC 2026-12-18 18:07:50 UTC True
corpus sha 47b22ca73146fd17c318a80e8375d0020f3efdc9537984b20fb9541ec408e451 6b2b2a3d7223ced1bf678add77ecfade58b4e45fa43ed2bc31ea7d57ed06a6aa
n 784 480 1264
mots ['où', 'règle', 'vérifié', 'entraînement', 'vérifie', 'découpage', 'delà', 'vérification', 'caractères', 'première', 'tronqués', 'chaîne', 'réel', 'réponse', 'critère', 'densité', 'corrigé', 'débit', 'sémantique', 'contrôle', 'linéaire', 'réservoir', 'qualité', 'étendre', 'hypothèse', 'entraîné', 'témoin', 'tâche', 'leçon', 'arrête']
verif {'é': 17, 'è': 5, 'ê': 1, 'à': 1, 'â': 1, 'ç': 1, 'ù': 1, 'ô': 1, 'î': 3} 3 ['où']
e80 76/80 76/80 95.0
e160 154/160 154/160 96.25
base 0/80
verdict {'code': 'NEGATIF_N4_16_BAISSE', 'positif': False, 'negatif_nomme': 'NEGATIF_N4_16_BAISSE', 'libelle': 'NEGATIF_N4_16_BAISSE : exact(E80) = 76/80 (95.00 %) < N4.13 78/80 — baisse par rapport à N4.13 malgré porte ≥ 80 %', 'critere': 'porte >= 80 % exact E80 (>= 64/80) ET pas de baisse vs N4.13 (exact(E80) >= 78/80), base q28 0/80, fuite 0, selection conforme', 'exact_n': 76, 'n': 80, 'refere
… [470 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict N4.16

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-16-diacritiques-ile.md", "content": "# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13\n> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ;  … [7564 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-16-diacritiques-ile.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation finale : tests, JSON strict, fichiers et état git

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques2.py -q; ~/gpu-env/bin/python - <<'PY'\nimport json\nfrom pathlib import Path\np=Path('reports/resultats-n4-16-diacritiques-ile.json')\ndef interdit(x): raise ValueError(x)\nr=json.loads(p.read_text(encoding='utf-8'), parse_constant=inte … [699 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed in 3.54s
JSON strict OK, verdict= NEGATIF_N4_16_BAISSE E80= 76/80 E160= 154/160 tests= 7 passed (pytest, work/n4-diacritiques2/tests.log)
rapport lignes 75
# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13
> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160.
> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 
… [1901 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N4.16 terminé (sous-agent, aucun commit, aucun fichier existant modifié). Verdict pré-enregistré : NEGATIF_N4_16_BAISSE — E80 76/80 exact (95,00 %), porte ≥80 % atteinte mais baisse de 2 items vs N4.13 78/80 ; E160 154/160 (96,25 %) vs … [1338 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — N4.16 76/80 exact E80 (95,00 %), E160 154/160 (96,25 %), base 0/80, fuite 0 ; verdict pré-enregistré NEGATIF_N4_16_BAISSE (porte ≥80 % atteinte mais baisse de 2 items vs N4.13 78/80).
2. fichiers — tools/n4_diacritiques2.py, tools/tests/test_n4_diacritiques2.py, reports/rapport-n4-16-diacritiques-ile.md, reports/resultats-n4-16-diacritiques-ile.json, work/n4-diacritiques2/ (aucun existant modifié).
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt puis work/n4-sft-142m/eval_split.py --device cuda → E80 76/80, E160 154/160, 7 tests pytest verts, JSON strict OK.
4. contrôle négatif — base q28 non entraînée 0/80 exact ; fuite 0 : tenus absents train augmenté/base N4.11, 30 mots sélectionnés absents base/E80/E160.
5. ce qui pourrait le rendre faux — un seul seed (torch 1/random 0), un seul couple lot/lr, un seul run, E80 = 80 paires (1 item = 1,25 point), sélection orientée î et accents requis = risque de sur-ajustement ; 4 échecs E80 dont maj/min/crochets île et min FORÊT.
6. limites — non testé : multi-seed, autres hyperparamètres, variante +90 paires = 1354 documentée non exécutée, généralisation zéro-shot, autres jeux.
7. prochaine action — ne pas requalifier ; tester séparément la variante 1354 paires ou un multi-seed dédié pré-enregistré.
8. diff d'état — en-cours (suggéré, non édité) : « N4.16 diacritiques île : NEGATIF_N4_16_BAISSE, E80 76/80 (95 %) vs N4.13 78/80, E160 154/160, base 0/80, fuite 0 ; 3 mots î, 1264 paires, 1 seed ; prochaine : variante 1354 ou multi-seed dédiée. »
9. commit — aucun.
10. blocage — aucun.

