# Session DSH — relecture

- identifiant : `341a4f95-b88c-4a2a-9913-cca324a3d27b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:01:59
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; CPU uniquement (les GPU tournent des jobs de fond).

OBJECTIF (R31, étape 1 de la fiche `docs/pilotage/backlog/R31-restitution-sft.md`) : **construire les jeux de restitution SFT** (répondre, résumer, extraire, refuser) avec **partage par document** et contrôle négatif, prêts pour l'entraînement N4/natif et l'évaluation tenue à l'écart. Réutilise par import la génération de documents synthétiques français de `tools/r21_gist.py` (inspecte `grep -n 'def '` et extraits ciblés ; ne le modifie pas) ou adapte une génération propre dans `tools/r31_jeux.py` : documents de plusieurs sections (~8–12) à partir de paragraphes réels de `data/corpus_fr_litterature.txt`, un fait planté (code unique) et des distracteurs ; instructions : `repondre` (réponse courte + citation « (section N) »), `resumer` (résumé court avec le code), `extraire` (span/entité), `refuser` (information absente → « inconnu ») ; **splits par document** train/val/test sans fuite (0 doc partagé, 0 code de test dans train, clés/vérifié) ; sorties JSONL (`instruction`, `entree`/document ou gist, `sortie` attendue, `citation`, `source_hash`, `split`) ; contrôle négatif : closed-book/wrong-gist doivent échouer par construction ou être marqués ; mesure les statistiques (nb docs, exemples par instruction et split, doublons, fuite) et écris un JSON strict + un petit test. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r31_jeux.py`, `tools/tests/test_r31_jeux.py`, `reports/rapport-r31-jeux.md`, `reports/r31-jeux.json`, `work/r31-jeux/`.

LIVRABLE : outil + test(s) verts + fiche courte (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; les jeux générés dans `work/r31-jeux/` sont le livrable pour la suite (entraînement SFT).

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

⏵ Inspecting R31 fiche, existing generators, and corpus

- **bash** `{"command": "sed -n '1,80p' docs/pilotage/backlog/R31-restitution-sft.md 2>/dev/null; echo \"---\"; ls tools/r21_gist.py data/corpus_fr_litterature.txt reports/ work/ 2>/dev/null | head -40; echo \"---\"; wc -l data/corpus_fr_litterature.txt tools/r21_gist.py 2>/dev/null", "description": "Read R31 f … [22 caractères tronqués]`

  ```
# R31 — Restitution : SFT de lecture (réponse, résumé, extraction)

> **Statut** : spécifiée · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R03, R21 · **Plafonné par** : N4
> **Ligne de roadmap** : R3.1 · **Fiche de résultat attendue** : rapport-r31-restitution-sft.md (à créer dans `reports/`)
> **Résumé** : Apprendre au modèle à répondre, résumer et extraire depuis ce qu'il a lu, sur des jeux tenus à l'écart.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [tenu à l’écart](../../theorie/glossaire/entrees/tenu-a-l-ecart.md) · [span](../../theorie/glossaire/entrees/span.md).

## Le besoin

La PPL ne prouve pas la lecture. Le SFT actuel mémorise (24/24 vus, 0/4 tenus). Il faut une tâche de restitution avec un partage par document, pas par exemple.

**Périmètre arrêté le 2026-10-29** : la **lecture multi-sections** (gist et régions, citations, refus). La consigne courte sans document reste à **N4** ; les deux partagent le protocole de partage par document, écrit une fois.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | un document lu (gist et régions) et une instruction (répondre, résumer, extraire, refuser) |
| **sortie** | une réponse
… [2181 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def ' tools/r21_gist.py | head -40; echo \"---\"; ls tools/tests/ | head -30; echo \"---\"; head -c 600 data/corpus_fr_litterature.txt", "description": "List generator functions and tests"}`

  ```
59:def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
79:def code(rng: random.Random) -> str:
83:def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
91:def construire_document(paras: list[str], i: int, rng: random.Random,
118:def deplacer(doc: dict, cible: int) -> list[str]:
127:def gist(doc: dict) -> str:
137:def prompt_document(sections: list[str]) -> str:
142:def phrase_voisine(doc: dict, mot: str) -> str:
151:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
178:def section_du_fait(nom: str, n: int) -> int:
183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
199:def main() -> int:
---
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
test_a62_flux_int6_graine.py
test_a62_flux_int6.py
test_a62_flux_quant.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance.py
test_calibration_v14.py
test_chef_v14_serialiser.py
test_
… [708 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading r21_gist key functions and test conventions

- **bash** `{"command": "sed -n '1,145p' tools/r21_gist.py", "description": "Read first half of r21_gist.py"}`

  ```
#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist` 
… [5668 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/tests/test_r21_gist.py 2>/dev/null || ls tools/tests | grep -i r2; echo \"---\"; ls work | tail -20; echo \"---\"; grep -n \"R21\\|r21\" docs/pilotage/en-cours.md | head -5", "description": "Check existing test style and work dir"}`

  ```
---
tableaux_atomes.py
table-references.md
table_references.py
tagger-lot
textes-contenu
tmp-100_schémas.txt
tmp-Bien_programmer_en_Java_7.txt
tmp-MEHARI.txt
tmp-Oeuvres_de_Champlain.txt
tmp-Programmation_en_Python_pour_l.txt
tmp-Scrum_Guide_FR.txt
vals
veille
veille-nuit.log
veille_nuit.sh
veille_tableaux.sh
venv-torch
verification-19-27.log
verification-croisee
verifier_questions_contenu.py
---
15:- **Plan** : exécuter la file locale du roadmap (N1/N2/R21/N4/A6.2/R31/L/S) en mode nuit et carpe-diem jusqu'à 08:00.
  ```

### 🤖 Assistant

⏵ Checking existing R21 test and test runner

- **bash** `{"command": "ls tools/tests | grep -iE 'r21|r2|gist|r31'; echo \"---\"; ls tools/tests/test_*.py | head -5; echo \"---\"; sed -n '1,50p' $(ls tools/tests/test_*.py | head -1)", "description": "Inspect test naming and structure"}`

  ```
---
tools/tests/test_a62_flux_int6_graine.py
tools/tests/test_a62_flux_int6.py
tools/tests/test_a62_flux_quant.py
tools/tests/test_a62_routage_appris.py
tools/tests/test_adaptateur_v14_mots.py
---
"""Tests rapides (<30 s) de A6.2 — int4 G=32 à la graine réelle.

Couvre :
  * initialisation aléatoire de la politique linéaire : déterminisme par graine,
    variabilité entre graines, différence avec l'init zéro de a62, refus nommés ;
  * flux int4 G=32 du modèle local (727 920 o/jeton) ;
  * contrôles refus/JSON strict ;
  * CLI borné sur le petit modèle local (taille réduite, tmpdir, 3 graines).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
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

import tools.a62_flux_int6_graine as g  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


class TestEntrainementGraine(unittest.TestCase):
    def test_init_aleatoire_det
… [999 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '145,285p' tools/r21_gist.py", "description": "Read remainder of r21_gist.py"}`

  ```
for phrase in re.split(r"(?<=[.!?])\s+", section):
            if mot in phrase:
                return phrase.strip()
    return ""


def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
    n = len(doc["sections"])
    plein = prompt_document(doc["sections"])
    s2 = doc["sections"][1]
    voisin = phrase_voisine(doc, "voisine")
    ancien = phrase_voisine(doc, "ancien sceau")
    bras = {
        "full2": plein,
        # ISOLER LA PROXIMITÉ DES DISTRACTEURS (ajouté le 04/12) : le fait est dans la section 2
        # seule (proche, sans distracteurs), avec les quasi-appariements (proche, avec), ou avec la
        # dernière section seule (loin d'environ une section, sans distracteurs).
        "court": f"Texte :\n\nSection 2. {s2}\n\nQuestion : {QUESTION}",
        "court_distract": (f"Texte :\n\nSection 2. {s2}\n\nSection 5. {voisin}\n\n"
                           f"Section 7. {ancien}\n\nQuestion : {QUESTION}"),
        "loin_sans": (f"Texte :\n\nSection 2. {s2}\n\nSection {n}. " + doc["sections"][-1]
                      + f"\n\nQuestion : {QUESTION}"),
        "full6": prompt_document(deplacer(doc, min(5, n - 1))),
        "full_last": prompt_document(dep
… [5674 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Measuring corpus paragraph count and code patterns

- **bash** `{"command": "python3 - <<'PY'\nimport sys, pathlib, re\nsys.path.insert(0,'tools')\nimport r21_gist as r\np = pathlib.Path('data/corpus_fr_litterature.txt')\nparas = r.paragraphes(p)\nprint('paras', len(paras), 'avg_len', sum(map(len,paras))/max(1,len(paras)))\nprint('sample', paras[10][:120])\ncode … [218 caractères tronqués]`

  ```
paras 20293 avg_len 611.8054994333021
sample Il n'y avait rien là de bien étonnant, et Alice ne trouva même pas très-extraordinaire d'entendre parler le Lapin qui se
codes_corpus 0 []
  ```

### 🤖 Assistant

⏵ Writing tools/r31_jeux.py in bounded blocks

- **bash** `{"command": "date -I; cat > tools/r31_jeux.py <<'PY'\n#!/usr/bin/env python3\n\"\"\"r31_jeux.py — R3.1 étape 1 : jeux de restitution SFT (répondre, résumer, extraire, refuser).\n\nConstruit des documents synthétiques français multi-sections à partir de paragraphes réels\ndu corpus, avec un fait plan … [3092 caractères tronqués]`

  ```
2026-12-18
OK1
  ```

### 🤖 Assistant

⏵ Adding document generation helpers to r31_jeux.py

- **bash** `{"command": "cat >> tools/r31_jeux.py <<'PY'\n\n\ndef hache(texte: str) -> str:\n    return hashlib.sha256(texte.encode(\"utf-8\")).hexdigest()\n\n\ndef texte_document(sections: list[str]) -> str:\n    return \"Document :\\n\\n\" + \"\\n\\n\".join(\n        f\"Section {k + 1}. {s}\" for k, s in enum … [3497 caractères tronqués]`

  ```
OK2
  ```

### 🤖 Assistant

⏵ Adding example and negative-control construction

- **bash** `{"command": "cat >> tools/r31_jeux.py <<'PY'\n\n\ndef instruction_pour(tache: str, nom: str) -> str:\n    return INSTRUCTIONS[tache].replace(\"la maison demandée\", f\"la maison {nom}\")\n\n\ndef question_doc(doc: dict) -> str:\n    return f\"Quel est le code du sceau de la maison {doc['nom']} ?\"\n … [4365 caractères tronqués]`

  ```
OK3
  ```

### 🤖 Assistant

⏵ Adding generator entry point

- **bash** `{"command": "cat >> tools/r31_jeux.py <<'PY'\n\n\ndef generer(corpus: str | pathlib.Path = CORPUS_DEFAUT, documents: int = 36,\n            val: int = 6, test: int = 6, sec_min: int = 8, sec_max: int = 12,\n            pps: int = 3, graine: int = 20261218) -> dict:\n    \"\"\"Génère documents, exemp … [2055 caractères tronqués]`

  ```
OK4
  ```

### 🤖 Assistant

⏵ Adding statistics and leakage measurement

- **bash** `{"command": "cat >> tools/r31_jeux.py <<'PY'\n\n\ndef mesurer(docs: list[dict], exemples: list[dict], negatifs: list[dict]) -> dict:\n    par_split = {s: [d for d in docs if d[\"split\"] == s] for s in SPLITS}\n    ex_par_split = {s: sum(1 for e in exemples if e[\"split\"] == s) for s in SPLITS}\n   … [3083 caractères tronqués]`

  ```
chunk5a_appended
  ```

### 🤖 Assistant

⏵ Completing stats function and verification flags

- **bash** `{"command": "cat >> tools/r31_jeux.py <<'PY'\n    cles_exemples = sorted({k for e in exemples for k in e})\n    cles_conformes = (\n        all(set(CHAMPS_EXEMPLE) <= set(e) for e in exemples)\n        and all(k in CHAMPS_EXEMPLE for k in cles_exemples)\n    )\n    fuite = {\n        \"documents_par … [2860 caractères tronqués]`

  ```
OK5
  ```

### 🤖 Assistant

⏵ Adding output writer and CLI entry point

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/r31_jeux.py')\ns = p.read_text(encoding='utf-8')\nold = '''    return {\n        \"documents\": docs, \"exemples\": exemples, \"negatifs\": negatifs,\n        \"stats\": mesurer(docs, exemples, negatifs),\n    }\n'''\nnew = ''' … [4200 caractères tronqués]`

  ```
519 tools/r31_jeux.py
  ```

### 🤖 Assistant

⏵ Running r31_jeux.py on the corpus

- **bash** `{"command": "python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18; echo EXIT:$?; ls -la work/r31-jeux reports/r31-jeux.json", "description": "Generate SFT games and strict JSON"}`

  ```
R31 jeux : 36 documents {'train': 24, 'val': 6, 'test': 6} ; 144 exemples {'train': 96, 'val': 24, 'test': 24} ; 72 contrôles négatifs
doublons={'lignes_identiques': 0, 'couples_doc_tache': 0, 'codes_fait': 0} fuite={'documents_partages': 0, 'source_hash_partages': 0, 'paragraphes_sources_partages': 0, 'gists_partages': 0, 'codes_test_dans_train': 0, 'codes_val_dans_train': 0, 'codes_test_dans_val': 0, 'codes_fait_test_dans_train': 0, 'codes_fait_test_dans_train_fichier': 0}
contrôles_ok={'partage_par_document': True, 'zero_code_test_dans_train': True, 'zero_doublon': True, 'negatifs_marques_et_impossibles': True, 'refus_explicite': True, 'cles_conformes': True}
EXIT:0
-rw-r--r--. 1 stephane stephane 4765 18 déc 19:08 reports/r31-jeux.json

work/r31-jeux:
total 2352
drwxr-xr-x. 1 stephane stephane     108 18 déc 19:08 .
drwxr-xr-x. 1 stephane stephane    8766 18 déc 19:08 ..
-rw-r--r--. 1 stephane stephane   84958 18 déc 19:08 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  412525 18 déc 19:08 test.jsonl
-rw-r--r--. 1 stephane stephane 1505607 18 déc 19:08 train.jsonl
-rw-r--r--. 1 stephane stephane  400484 18 déc 19:08 val.jsonl
  ```

### 🤖 Assistant

⏵ Checking output samples and statistics JSON

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in ['work/r31-jeux/train.jsonl','work/r31-jeux/test.jsonl','work/r31-jeux/controles_negatifs.jsonl']:\n    with open(f, encoding='utf-8') as fh:\n        first = json.loads(fh.readline())\n    print('---', f)\n    print({k: (v[:100]+'...' if isinstan … [425 caractères tronqués]`

  ```
--- work/r31-jeux/train.jsonl
{'id': 'doc003-repondre', 'tache': 'repondre', 'instruction': 'Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta rép...', 'entree': 'Document :\n\nSection 1. "Maintenant, lequel des deux?" se dit-elle, et elle grignota un peu du morcea...', 'sortie': 'Le sceau de la maison Verneuil porte le code NB-156. (section 7)', 'citation': '(section 7)', 'source_hash': '4bb8e3358657745d0bd2a6d42ea07a20da944c3ab7af40e0c21010fd0250d280', 'split': 'train', 'doc_id': 'doc003', 'question': 'Quel est le code du sceau de la maison Verneuil ?', 'gist': 'je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la...', 'section_fait': 7, 'code_attendu': 'NB-156', 'controle_negatif': None}
--- work/r31-jeux/test.jsonl
{'id': 'doc000-repondre', 'tache': 'repondre', 'instruction': 'Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta rép...', 'entree': "Document :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu...", 'sortie': 'Le sceau de la maison Dorval porte le code XE-385. (section 1)', 'citation': 
… [2321 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nlignes = []\nfor f in ['train','val','test']:\n    with open(f'work/r31-jeux/{f}.jsonl', encoding='utf-8') as fh:\n        lignes += [json.loads(l) for l in fh]\nfor t in ['repondre','resumer','extraire','refuser']:\n    e = next(x for x in lignes if x['ta … [199 caractères tronqués]`

  ```
repondre | citation: (section 7) | sortie: Le sceau de la maison Verneuil porte le code NB-156. (section 7)
  instruction: Réponds à la question en une phrase courte, en te fondant uniquement sur le document. Termine ta réponse par «
resumer | citation: (section 7) | sortie: Le document évoque plusieurs récits ; le sceau de la maison Verneuil porte le code NB-156. (section 7)
  instruction: Résume le document en une phrase courte (30 mots maximum) et sans rien inventer. Inclus le code du sceau de la
extraire | citation: (section 7) | sortie: Le sceau de la maison Verneuil porte le code NB-156.
  instruction: Extrais le span exact du document qui donne le code du sceau de la maison Verneuil. Recopie-le tel quel, sans 
refuser | citation: aucune | sortie: inconnu
  instruction: Réponds à la question en te fondant uniquement sur le document. Si l'information n'est pas dans le document, é
  ```

### 🤖 Assistant

⏵ Writing the R31 unit test file

- **bash** `{"command": "cat > tools/tests/test_r31_jeux.py <<'PY'\n\"\"\"Tests rapides (<10 s) de R31 étape 1 — jeux de restitution SFT.\n\nCouvre le partage par document, l'absence de fuite et de doublon, les clés JSONL,\nles quatre instructions, les contrôles négatifs marqués (closed_book, wrong_gist),\nla d … [4047 caractères tronqués]`

  ```
TEST1_OK
  ```

### 🤖 Assistant

⏵ Finishing R31 tests and running validation

- **bash** `{"command": "cat >> tools/tests/test_r31_jeux.py <<'PY'\n\n    def test_determinisme(self) -> None:\n        res2 = r31.generer(\n            corpus=self.corpus, documents=9, val=2, test=2,\n            sec_min=5, sec_max=6, pps=2, graine=7,\n        )\n        self.assertEqual(res2[\"stats\"], self … [5499 caractères tronqués]`

  ```
TEST2_OK
  ```

- **bash** `{"command": "tail -8 tools/tests/test_r31_jeux.py; echo \"---\"; python3 -m unittest tools.tests.test_r31_jeux -v 2>&1 | tail -30", "description": "Run R31 unit tests"}`

  ```
self.assertTrue(all(st["controles_ok"].values()), st["controles_ok"])
        self.assertEqual(st["documents"]["total"], 36)
        self.assertEqual(st["exemples"]["total"], 144)
        self.assertEqual(st["fuite"]["codes_fait_test_dans_train"], 0)


def doc_code(doc: dict) -> str:
    return doc["fait"]
---
test_controles_negatifs (tools.tests.test_r31_jeux.TestR31Jeux.test_controles_negatifs) ... ok
test_determinisme (tools.tests.test_r31_jeux.TestR31Jeux.test_determinisme) ... ok
test_ecriture_json_strict_et_cli (tools.tests.test_r31_jeux.TestR31Jeux.test_ecriture_json_strict_et_cli) ... ok
test_livrables_si_presents (tools.tests.test_r31_jeux.TestR31Jeux.test_livrables_si_presents) ... ok
test_structure_partage_cles_et_sorties (tools.tests.test_r31_jeux.TestR31Jeux.test_structure_partage_cles_et_sorties) ... FAIL

======================================================================
FAIL: test_structure_partage_cles_et_sorties (tools.tests.test_r31_jeux.TestR31Jeux.test_structure_partage_cles_et_sorties)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests
… [335 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Fixing citation assertion for the refuser task

- **edit** `{"file_path": "tools/tests/test_r31_jeux.py", "old_string": "            cite = f\"(section {doc['section_fait']})\"\n            self.assertEqual(e[\"citation\"], cite)\n            if e[\"tache\"] == \"repondre\":", "new_string": "            cite = f\"(section {doc['section_fait']})\"\n           … [220 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux.py": file has not been read — read the file, then retry
  ```

### 🤖 Assistant

⏵ Reading the test section before fixing assertion

- **read** `{"file_path": "tools/tests/test_r31_jeux.py", "offset": 68, "limit": 28}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux.py</path>
<type>file</type>
<content>
68: 
69:         doc_par_id = {d["id"]: d for d in docs}
70:         vus_ids = set()
71:         for e in ex:
72:             self.assertTrue(set(r31.CHAMPS_EXEMPLE) <= set(e), e.keys())
73:             self.assertNotIn(e["id"], vus_ids)
74:             vus_ids.add(e["id"])
75:             doc = doc_par_id[e["doc_id"]]
76:             self.assertEqual(e["split"], doc["split"])
77:             self.assertEqual(e["source_hash"], doc["source_hash"])
78:             self.assertIsNone(e["controle_negatif"])
79:             cite = f"(section {doc['section_fait']})"
80:             self.assertEqual(e["citation"], cite)
81:             if e["tache"] == "repondre":
82:                 self.assertIn(doc["fait"], e["sortie"])
83:                 self.assertIn(cite, e["sortie"])
84:             elif e["tache"] == "resumer":
85:                 self.assertIn(doc["fait"], e["sortie"])
86:                 self.assertIn(cite, e["sortie"])
87:                 self.assertLessEqual(len(e["sortie"].split()), 30)
88:             elif e["tache"] == "extraire":
89:                 self.as
… [462 caractères tronqués]
  ```

- **edit** `{"file_path": "tools/tests/test_r31_jeux.py", "old_string": "            cite = f\"(section {doc['section_fait']})\"\n            self.assertEqual(e[\"citation\"], cite)\n            if e[\"tache\"] == \"repondre\":", "new_string": "            cite = f\"(section {doc['section_fait']})\"\n           … [220 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_jeux.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r31_jeux -v 2>&1 | tail -12; echo \"---\"; python3 - <<'PY'\nimport json, pathlib\nres = json.loads(pathlib.Path('reports/r31-jeux.json').read_text(encoding='utf-8'))\nst = res['stats']\nprint('docs', st['documents']['par_split'], 'ex', st['exemples' … [234 caractères tronqués]`

  ```
test_controles_negatifs (tools.tests.test_r31_jeux.TestR31Jeux.test_controles_negatifs) ... ok
test_determinisme (tools.tests.test_r31_jeux.TestR31Jeux.test_determinisme) ... ok
test_ecriture_json_strict_et_cli (tools.tests.test_r31_jeux.TestR31Jeux.test_ecriture_json_strict_et_cli) ... ok
test_livrables_si_presents (tools.tests.test_r31_jeux.TestR31Jeux.test_livrables_si_presents) ... ok
test_structure_partage_cles_et_sorties (tools.tests.test_r31_jeux.TestR31Jeux.test_structure_partage_cles_et_sorties) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.117s

OK
---
docs {'train': 24, 'val': 6, 'test': 6} ex 144 {'train': 96, 'val': 24, 'test': 24}
fuite {'documents_partages': 0, 'source_hash_partages': 0, 'paragraphes_sources_partages': 0, 'gists_partages': 0, 'codes_test_dans_train': 0, 'codes_val_dans_train': 0, 'codes_test_dans_val': 0, 'codes_fait_test_dans_train': 0, 'codes_fait_test_dans_train_fichier': 0}
neg {'closed_book': {'n': 36, 'par_split': {'train': 24, 'val': 6, 'test': 6}, 'sortie_inconnu': 36, 'code_cible_dans_entree': 0, 'codes_entree': 0}, 'wrong_gist': {'n': 36, 'par_split': {'train': 24, 'val': 6, 'test': 6}, 'sor
… [200 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the short R31 report and final checks

- **write** `{"file_path": "reports/rapport-r31-jeux.md", "content": "# R31 — Jeux de restitution SFT (étape 1)\n\n- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples (4 tâches × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon.\n- **Mesure** : `python3 tools/r31 … [3072 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running final strict JSON check and file audit

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, math\np = pathlib.Path('reports/r31-jeux.json')\ndef hook(pairs):\n    d = {}\n    for k, v in pairs:\n        if k in d:\n            raise ValueError(f'doublon JSON: {k}')\n        d[k] = v\n    return d\nobj = json.loads(p.read_text(encoding='u … [943 caractères tronqués]`

  ```
JSON_STRICT_OK 4765 octets
JSONL_CROISE_OK
--- rapport 10 premières lignes
# R31 — Jeux de restitution SFT (étape 1)

- **Chiffre** : 36 documents (24 train / 6 val / 6 test), 144 exemples (4 tâches × 36), 72 contrôles
- **Mesure** : `python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 
- **Dispositif** : 36 documents français synthétiques de 8–12 sections (3 paragraphes réels de `data
- **Contrôle négatif** : closed-book (question seule, aucun code dans l'entrée → « inconnu », 36/36)
- **Ce qui pourrait le rendre faux** : documents synthétiques et gist extractif construit (pas appri
- **Limites** : aucun entraînement ni évaluation de modèle (étape 1 seulement) ; pas de contrôle lin
- **Prochaine action** : entraîner le SFT (N4/natif) sur `work/r31-jeux/train.jsonl`, sélectionner s

--- git status
?? reports/r31-jeux.json
?? reports/rapport-r31-jeux.md
?? tools/r31_jeux.py
?? tools/tests/test_r31_jeux.py
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r31_jeux -v 2>&1 | tail -10; echo \"---\"; ls -la work/r31-jeux reports/r31-jeux.json reports/rapport-r31-jeux.md tools/r31_jeux.py tools/tests/test_r31_jeux.py", "description": "Final test run and deliverable listing"}`

  ```
test_controles_negatifs (tools.tests.test_r31_jeux.TestR31Jeux.test_controles_negatifs) ... ok
test_determinisme (tools.tests.test_r31_jeux.TestR31Jeux.test_determinisme) ... ok
test_ecriture_json_strict_et_cli (tools.tests.test_r31_jeux.TestR31Jeux.test_ecriture_json_strict_et_cli) ... ok
test_livrables_si_presents (tools.tests.test_r31_jeux.TestR31Jeux.test_livrables_si_presents) ... ok
test_structure_partage_cles_et_sorties (tools.tests.test_r31_jeux.TestR31Jeux.test_structure_partage_cles_et_sorties) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.115s

OK
---
-rw-r--r--. 1 stephane stephane  4765 18 déc 19:08 reports/r31-jeux.json
-rw-------. 1 stephane stephane  3364 18 déc 19:10 reports/rapport-r31-jeux.md
-rw-r--r--. 1 stephane stephane 22262 18 déc 19:08 tools/r31_jeux.py
-rw-r--r--. 1 stephane stephane  9025 18 déc 19:09 tools/tests/test_r31_jeux.py

work/r31-jeux:
total 2352
drwxr-xr-x. 1 stephane stephane     108 18 déc 19:08 .
drwxr-xr-x. 1 stephane stephane    8766 18 déc 19:08 ..
-rw-r--r--. 1 stephane stephane   84958 18 déc 19:08 controles_negatifs.jsonl
-rw-r--r--. 1 stephane stephane  412525 18 déc 19:08 test.jsonl

… [127 caractères tronqués]
  ```

- **bash** `{"command": "chmod 644 reports/rapport-r31-jeux.md && echo OK", "description": "Normalize report file permissions"}`

  ```
OK
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R31 étape 1 terminée (aucun commit, aucun fichier existant modifié).\n⏵ 1. fait — 36 documents (24 train / 6 val / 6 test), 144 exemples SFT (repondre/resumer/extraire/refuser × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gis … [1847 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 36 documents (24 train / 6 val / 6 test), 144 exemples SFT (repondre/resumer/extraire/refuser × 36), 72 contrôles négatifs (36 closed-book + 36 wrong-gist), 0 fuite, 0 doublon.
2. fichiers — `tools/r31_jeux.py` ; `tools/tests/test_r31_jeux.py` ; `reports/rapport-r31-jeux.md` ; `reports/r31-jeux.json` (JSON strict, schéma `drave.r31-jeux`) ; `work/r31-jeux/{train,val,test,controles_negatifs}.jsonl`.
3. mesure — `python3 tools/r31_jeux.py --documents 36 --val 6 --test 6 --date 2026-12-18` → exit 0, `contrôles_ok` tous vrais ; `python3 -m unittest tools.tests.test_r31_jeux -v` → 5/5 OK (0,115 s) ; JSON strict relu sans doublon/NaN.
4. contrôle négatif — closed-book : 0/36 code cible dans l'entrée, sortie attendue « inconnu » ; wrong-gist (autre doc même split) : 0/36 code cible dans l'entrée, 36/36 autre code présent, sortie « inconnu » ; refuser : 0/36 entité absente présente dans le document, sortie « inconnu » ; fuite : 0 doc/source_hash/paragraphe/gist partagé, 0 code de test dans train.
5. ce qui pourrait le rendre faux — documents synthétiques et gist extractif construit (pas appris) ; codes saillants, motifs répétés (appariement de surface possible) ; petit N tenu à l'écart (6 docs) ; entrée = document entier (~5 500 jetons) ; styles/références communs au corpus malgré paragraphes disjoints.
6. limites — non testé : entraînement/évaluation modèle (étape 1 seulement), qualité linguistique des juxtapositions, format chat templatisé, GPU.
7. prochaine action — entraîner SFT (N4/natif) sur `work/r31-jeux/train.jsonl`, sélectionner sur `val.jsonl`, évaluer sur `test.jsonl` + `controles_negatifs.jsonl`, écrire la fiche de résultat.
8. diff d'état — R31 étape 1 : jeux SFT construits (tools/r31_jeux.py, test 5/5 vert) — 36 docs (24/6/6), 144 exemples (repondre/resumer/extraire/refuser), 72 contrôles négatifs marqués, 0 fuite, 0 doublon ; JSON strict reports/r31-jeux.json ; livrable work/r31-jeux/ ; prochaine : entraîner N4/natif et évaluer test.
9. commit — aucun.
10. blocage — aucun.

