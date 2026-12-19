# Session DSH — relecture

- identifiant : `d330a428-21cc-4b69-90f9-c4c9ee34e9fd`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 18:57:48
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`) ; pas de gros JSON. **CPU uniquement** (pas de GPU : les deux cartes tournent des jobs de fond).

OBJECTIF (suite A6.2) : la prochaine action nommée après int4 G=32 est de mesurer la **latence/le coût réel**, pas seulement le compte d'octets. Sur `work/n2h/base-propre.drvm` (11,8 M, politique apprise top-1, k=1, corpus `data/corpus_en_val.txt`, split test 20000..21024, seq 128), mesure le **temps de passage** réel de la politique f32 de référence, top-2 f32, dense f32 et int4 groupé G=32 (et int8 si disponible) avec le code existant `tools/a62_flux_int6.py` / `tools/a62_flux_quant.py` (inspecte `grep -n 'def '` et extraits ciblés ; ne les modifie pas). Écris un petit banc `tools/a62_latence.py` qui réutilise leurs fonctions par import, fait des répétitions (ex. 5 passes après 2 chaudes), mesure durée murale, ms/jeton, jetons/s, écart-type/étendue, et vérifie que la PPL de chaque passe est identique (déterminisme) ; contrôle négatif : un régime dont les poids sont aléatoires/permutés doit changer la PPL (pas la latence seulement) ou un témoin vide/mesure de bruit ; JSON strict (`allow_nan=False`). Pré-enregistre la question/attendu dans le rapport avant exécution (pas de seuil caché ; descriptif : le flux d'octets est-il corrélé au temps réel ici ?). Limites à nommer : petit modèle, CPU, overhead Python/torch, non transposable au 30B, pas de kernel matériel. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_latence.py`, `tools/tests/test_a62_latence.py`, `reports/rapport-a6.2-latence.md`, `reports/a62-latence.json`, `work/a62-latence/`.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspection des outils a62 existants et des fichiers de travail

- **bash** `{"command": "ls -lh work/n2h/base-propre.drvm data/corpus_en_val.txt tools/a62_flux_int6.py tools/a62_flux_quant.py 2>&1; ls work/a62-latence 2>&1 || true; nproc; python3 -c \"import torch; print(torch.__version__, torch.cuda.is_available())\" 2>&1 | head -5", "description": "Check target files and  … [13 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 2,0M  8 oct 09:42 data/corpus_en_val.txt
-rw-r--r--. 1 stephane stephane  49K 18 déc 12:12 tools/a62_flux_int6.py
-rw-------. 1 stephane stephane  44K 18 déc 11:24 tools/a62_flux_quant.py
-rw-r--r--. 1 stephane stephane  46M 31 oct 22:35 work/n2h/base-propre.drvm
ls: cannot access 'work/a62-latence': No such file or directory
40
2.16.0+cu132 True
  ```

- **grep** `{"pattern": "^(def |class |[A-Za-z_][A-Za-z0-9_]*\\s*=)", "path": "tools/a62_flux_int6.py"}`

  ```
Found 32 matches

tools/a62_flux_int6.py
Line 42: RACINE = pathlib.Path(__file__).resolve().parent.parent
Line 50: SCHEMA = "drave.a6.2-flux-int6"
Line 51: VERSION = 1
Line 52: MODELE_DEFAUT = a62.MODELE_DEFAUT
Line 53: CORPUS_DEFAUT = a62.CORPUS_DEFAUT
Line 54: JSON_DEFAUT = RACINE / "reports/a6.2-flux-int6.json"
Line 55: DOSSIER_TRAVAIL = RACINE / "work/a62-flux-int6"
Line 57: OCTETS_ECHELLE = q.OCTETS_ECHELLE
Line 58: BITS_VALIDES = (2, 4, 6)
Line 59: GROUPES_VALIDES = (16, 32, 64)
Line 66: REGIME_NEGATIF_INT2 = ("int2_g32", 2, 32, "contrôle négatif : int2 groupé G=32, 3 niveaux -1/0/+1")
Line 68: PPL_REF_ATTENDUE = 32.2952
Line 69: SEUIL_QUALITE_REL = 0.01
Line 70: SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
Line 71: FLUX_TOP2_F32_ATTENDU = 9_317_376
Line 72: FLUX_DENSE_F32_ATTENDU = 37_269_504
Line 73: FLUX_SEUIL_DIV10_TOP2 = FLUX_TOP2_F32_ATTENDU / 10.0
Line 75: RefusQuant = q.RefusQuant
Line 80: def valider_bits(bits: Any) -> int:
Line 90: def valider_groupe(G: Any) -> int:
Line 100: def qmax_pour_bits(bits: Any) -> int:
Line 108: def quantifier_groupes_1d(x: torch.Tensor, bits: int, G: int,
Line 143: def quantifier_tenseur_groupes(t: torch.Tensor, bit
… [778 caractères tronqués]
  ```

- **grep** `{"pattern": "^(def |class |[A-Za-z_][A-Za-z0-9_]*\\s*=)", "path": "tools/a62_flux_quant.py"}`

  ```
Found 29 matches

tools/a62_flux_quant.py
Line 47: RACINE = pathlib.Path(__file__).resolve().parent.parent
Line 55: SCHEMA = "drave.a6.2-flux-quant"
Line 56: VERSION = 1
Line 57: MODELE_DEFAUT = a62.MODELE_DEFAUT
Line 58: CORPUS_DEFAUT = a62.CORPUS_DEFAUT
Line 59: JSON_DEFAUT = RACINE / "reports/a6.2-flux-quant.json"
Line 60: DOSSIER_TRAVAIL = RACINE / "work/a62-flux-quant"
Line 62: SUFFIXES_EXPERTS = (
Line 70: OCTETS_ECHELLE = 4  # échelle f32 par tenseur ou par expert
Line 96: class RefusQuant(Exception):
Line 107: def tenseurs_experts_par_bloc(modele: a62.ModeleDRVM) -> list[list[str]]:
Line 111: def parametres_experts_par_bloc(modele: a62.ModeleDRVM) -> list[int]:
Line 125: def octets_bruts_par_parametre(schema: str) -> int:
Line 131: def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
Line 145: def _spec_schema(schema: str) -> dict[str, Any]:
Line 151: def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
Line 228: def _verifier_tenseur(t: torch.Tensor, nom: str = "") -> None:
Line 237: def _quantifier_int8_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
Line 247: def _quantifier_int2_sym(t: torch.Tensor) -> tuple[torch.Tensor, 
… [760 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des imports et fonctions de chargement/PPL

- **bash** `{"command": "sed -n '1,105p' tools/a62_flux_quant.py", "description": "Read header and imports of a62_flux_quant.py"}`

  ```
#!/usr/bin/env python3
"""a62_flux_quant.py — A6.2 : payload d'experts quantifié (f16 / int8 / int2).

Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
6 blocs, 8 experts, top-2), la quantification du payload d'experts (gate/up/down
par bloc, f16 ou int8 symétrique par tenseur/expert, éventuellement int2 comme
contrôle négatif) permet-elle d'atteindre la porte « qualité égale, coût ÷10 » ?
Référence : A6.2 (`reports/rapport-a6.2-routage-appris.md`) définit ÷10 contre
le routeur existant top-2 f32 ; on rapporte aussi ÷10 contre le dense f32.

Dispositif identique à A6.2 :
  * modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;
  * corpus `data/corpus_en_val.txt`, fenêtres de 128 octets, tranches disjointes
    train 0..2048, dev 10000..10512, test 20000..21024 (fuite = 0) ;
  * politique linéaire apprise `etat` (état d'entrée routeur + position), entraînée
    par `a62_routage_appris.entrainer_jeu` (mêmes graines/hyperparamètres) ;
  * perplexité test en boucle fermée (`a62_routage_appris.eval_perplexite`) avec
    routage appris top-1 sur une COPIE du modèle aux tenseurs d'experts quantifiés ;
    le routeur et `down.bias` (partagés, hors 
… [2692 caractères tronqués]
  ```

- **grep** `{"pattern": "(import |from |charger|donnees|ppl|PPL|eval\\(|perplex|logits|split|seq)", "path": "tools/a62_flux_int6.py"}`

  ```
Found 104 matches

tools/a62_flux_int6.py
Line 12:   * modèle `work/n2h/base-propre.drvm`, corpus `data/corpus_en_val.txt`, seq 128,
Line 15:   * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
Line 29: from __future__ import annotations
Line 31: import argparse
Line 32: import datetime
Line 33: import math
Line 34: import pathlib
Line 35: import sys
Line 36: import time
Line 37: from typing import Any, Callable
Line 39: import numpy as np
Line 40: import torch
Line 47: import tools.a62_routage_appris as a62  # noqa: E402
Line 48: import tools.a62_flux_quant as q  # noqa: E402
Line 68: PPL_REF_ATTENDUE = 32.2952
Line 70: SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
Line 198:     donnees = ceil(n_params * bits / 8) ; echelles = ceil(n_params / G) * 4.
Line 206:     donnees = (n * b + 7) // 8
Line 211:         "donnees": int(donnees), "n_echelles": int(n_echelles),
Line 212:         "echelles": int(echelles), "total": int(donnees + echelles),
Line 234:     donnees_bloc: list[int] = []
Line 237:     donnees_agregees_bloc: list[int] = []
Line 251:             d += info["donnees"]
Line 255:         donnees_bloc.append(d)
Line 258:         
… [5944 caractères tronqués]
  ```

- **grep** `{"pattern": "(import |from |charger|donnees|ppl|PPL|eval\\(|perplex|logits|split|seq)", "path": "tools/a62_flux_quant.py"}`

  ```
Found 83 matches

tools/a62_flux_quant.py
Line 17:   * perplexité test en boucle fermée (`a62_routage_appris.eval_perplexite`) avec
Line 33: from __future__ import annotations
Line 35: import argparse
Line 36: import copy
Line 37: import datetime
Line 38: import math
Line 39: import pathlib
Line 40: import sys
Line 41: import time
Line 42: from typing import Any, Callable
Line 44: import numpy as np
Line 45: import torch
Line 53: import a62_routage_appris as a62  # noqa: E402
Line 140:     donnees = (n_params * bits + 7) // 8
Line 142:     return int(donnees + echelles)
Line 169:     donnees_expert_bloc: list[int] = []
Line 188:         donnees_expert_bloc.append(octets_exp)
Line 193:     octets_donnees = int(k * sum(donnees_expert_bloc))
Line 194:     flux = int(octets_donnees + octets_echelles_partagees + octets_echelles_experts)
Line 206:         "octets_donnees_par_expert_par_bloc": donnees_expert_bloc,
Line 207:         "octets_donnees_par_jeton": octets_donnees,
Line 219:             "flux = k * somme_blocs(octets_donnees_expert) "
Line 258:     suffixe = nom.split(".", 2)[-1] if nom.startswith("blocks.") else nom
Line 388: def _fidelite_apprise_test(modele: a62.ModeleDRVM, d
… [4412 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des API du routeur appris et du format des régimes

- **grep** `{"pattern": "^(def |class |[A-Za-z_][A-Za-z0-9_]*\\s*=)", "path": "tools/a62_routage_appris.py"}`

  ```
Found 39 matches

tools/a62_routage_appris.py
Line 58: RACINE = pathlib.Path(__file__).resolve().parent.parent
Line 72: MODELE_DEFAUT = RACINE / "work/n2h/base-propre.drvm"
Line 73: CORPUS_DEFAUT = RACINE / "data/corpus_en_val.txt"
Line 74: CORPUS_FR_DEFAUT = RACINE / "data/corpus_fr_val.txt"
Line 75: TRACE_30B_DEFAUT = RACINE / "work/flux-a6.2/routage30.txt"
Line 76: SCHEMA = "drave.a6.2-routage-appris"
Line 77: VERSION = 1
Line 80: class RefusRouteur(Exception):
Line 91: def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
Line 126: def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
Line 141: def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
Line 148: def verifier_budget(k: int, budget: int) -> dict[str, Any]:
Line 159: def _verifie_fini(v: Any, chemin: str = "racine") -> None:
Line 171: def json_strict(donnees: dict[str, Any]) -> str:
Line 177: def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
Line 184: class ModeleDRVM:
Line 333: def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
Line 356: def decouper_slices(corpus: bytes, n_train: 
… [1544 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/a62_flux_int6.py; echo '---'; sed -n '210,305p' tools/a62_flux_int6.py", "description": "Read int6 header and flux_groupe function"}`

  ```
#!/usr/bin/env python3
"""a62_flux_int6.py — A6.2 : quantification par groupes int6/int4 des experts.

Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
6 blocs, 8 experts, top-2), la quantification **par groupes** (int6 : 6 bits/paramètre,
échelle f32 par groupe de G poids, G ∈ {16, 32, 64} ; int4 : 4 bits, G=32) des
tenseurs d'experts (gate.weight/bias, up.weight/bias, down.weight par bloc) permet-elle
d'atteindre la porte « qualité égale, coût ÷10 » vs le routeur top-2 f32 (9 317 376 o/jeton,
seuil 931 737,6) ?

Dispositif identique à A6.2 / A6.2-flux-quant :
  * modèle `work/n2h/base-propre.drvm`, corpus `data/corpus_en_val.txt`, seq 128,
    tranches disjointes train 0..2048, dev 10000..10512, test 20000..21024 ;
  * politique linéaire apprise `etat` top-1 k=1, mêmes graines/hyperparamètres ;
  * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
    tenseurs d'experts quantifiés (routeur et `down.bias` restent f32) ;
  * coût : par tenseur et par expert, données = ceil(n_params × bits / 8),
    échelles f32 = ceil(n_params / G) × 4 o, ×k=1, ×6 blocs ; comparaison aux
    références top-2 f32 (9 317 376) et dense f32 (37 2
… [6733 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '150,225p' tools/a62_flux_quant.py; echo '---'; sed -n '405,510p' tools/a62_flux_quant.py", "description": "Read quant flux and measurement setup"}`

  ```
def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
                   octets_top2_f32: int | None = None,
                   octets_dense_f32: int | None = None) -> dict[str, Any]:
    """Flux d'experts routés par jeton pour un schéma quantifié.

    Formule : k × Σ_blocs(données d'un expert) + échelles lues au jeton.
      - échelles par tenseur (partagées entre experts du bloc) : lues une fois
        par bloc et par jeton (indépendantes de k) ;
      - échelles par expert : lues pour chaque expert routé (× k) ;
      - f16/f32 : aucune échelle.
    """
    spec = _spec_schema(schema)
    k = int(k)
    if k < 1:
        raise RefusQuant("K_INVALIDE", str(k))
    ne = int(modele.ne)
    bits = int(spec["bits"])
    noms_par_bloc = tenseurs_experts_par_bloc(modele)
    donnees_expert_bloc: list[int] = []
    echelles_partagees_bloc: list[int] = []
    echelles_expert_bloc: list[int] = []
    for b, noms in enumerate(noms_par_bloc):
        octets_exp = 0
        n_ech_part = 0
        n_ech_exp = 0
        for nom in noms:
            t = modele.t.get(nom)
            if t is None:
                raise RefusQuant("TENSEUR_ABSENT", nom)
            n = int(t.numel())

… [8453 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du forward et de l’évaluation de perplexité

- **bash** `{"command": "sed -n '184,270p' tools/a62_routage_appris.py", "description": "Read ModeleDRVM class first part"}`

  ```
class ModeleDRVM:
    """Petit DRVM `drave-n0` en torch f32, avec manifeste conservé pour le flux."""

    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
                 device: str = "cpu") -> None:
        self.manifest = manifest
        self.cfg = dict(manifest["model"]["architecture"])
        self.device = torch.device(device)
        self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
                      device=self.device, dtype=torch.float32)
                  for k, v in tenseurs.items()}
        self.octets_experts_bloc = octets_experts_par_bloc(manifest, self.cfg)
        self.octets_partages_bloc = octets_partages_par_bloc(manifest, self.cfg)
        self.ne = int(self.cfg["n_experts"])
        self.nb = int(self.cfg["n_blocks"])
        self.k_oracle = int(self.cfg["top_k"])
        self.d_model = int(self.cfg["d_model"])
        self.expert_hidden = int(self.cfg["expert_hidden"])
        if int(self.t["blocks.0.ffn.router.weight"].shape[0]) != self.ne:
            raise RefusRouteur("CONFIG_INCOHERENTE", "router.weight ne correspond pas à n_experts")

    @classmethod
    def charger(cls, chemin: str | pathlib.Path = MODELE_DE
… [3134 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '271,335p' tools/a62_routage_appris.py; echo '---'; sed -n '422,500p' tools/a62_routage_appris.py", "description": "Read model forward and PolitiqueApprise"}`

  ```
u = self._linear(x, t[p + ".ffn.up.weight"], t[p + ".ffn.up.bias"])
        h = self._silu(g) * u
        h = h.reshape(n, ne, eh)
        kk = int(choix.shape[-1])
        kw = max(1, int(eh * float(cfg["kwta"])))
        seuil = torch.kthvalue(h, eh - kw + 1, dim=-1).values.unsqueeze(-1)
        h = torch.where(h >= seuil, h, torch.zeros_like(h))
        if kk >= ne:
            masque = torch.ones((n, ne), dtype=torch.bool, device=x.device)
        else:
            masque = torch.zeros((n, ne), dtype=torch.bool, device=x.device)
            masque.scatter_(1, choix.long(), True)
        h = h * masque[:, :, None].to(h.dtype)
        return self._linear(h.reshape(n, ne * eh),
                            t[p + ".ffn.down.weight"], t[p + ".ffn.down.bias"])

    def forward(self, ids: list[int],
                politique: Callable[[int, torch.Tensor, torch.Tensor, torch.Tensor],
                                    torch.Tensor] | None = None,
                collecter: bool = False):
        """Passe avant ; `politique(bloc, h_ln2, ids_tensor, logits_routeur)`.

        Retourne les logits ; si `collecter`, retourne aussi les états d'entrée
        du routeur (np), ses logits (np) 
… [5958 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '500,606p' tools/a62_routage_appris.py", "description": "Read policies and eval_perplexite"}`

  ```
def politique_apprise(pol: PolitiqueApprise, k: int):
    def f(bloc, h, ids, router):
        return pol.choisir(bloc, h, ids, router, k)
    return f


def politique_random(k: int, seed: int, ne: int):
    def f(bloc, h, ids, router):
        del router
        n = int(h.shape[0])
        g = torch.Generator(device="cpu").manual_seed(int(seed) + 1000 * int(bloc))
        scores = torch.rand((n, int(ne)), generator=g).to(h.device)
        return torch.topk(scores, int(k), dim=-1).indices
    return f


def politique_constante(indices_par_bloc: list[list[int]], k: int):
    def f(bloc, h, ids, router):
        del ids, router
        n = int(h.shape[0])
        arr = list(indices_par_bloc[int(bloc)])[:int(k)]
        if len(arr) < int(k):
            arr = arr + [j for j in range(256) if j not in arr][:int(k) - len(arr)]
        return torch.tensor(arr, dtype=torch.long, device=h.device).unsqueeze(0).repeat(n, 1)
    return f


def politique_dense(ne: int):
    def f(bloc, h, ids, router):
        del bloc, ids, router
        n = int(h.shape[0])
        return torch.arange(int(ne), device=h.device).unsqueeze(0).repeat(n, 1)
    return f


# ----------------------------------------
… [3194 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '306,380p' tools/a62_flux_int6.py; echo '---'; sed -n '302,380p' tools/a62_flux_quant.py", "description": "Read quantization model builders"}`

  ```
def quantifier_modele_groupes(modele: a62.ModeleDRVM, bits: int, G: int) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses 30 tenseurs d'experts par groupes de G poids."""
    b = valider_bits(bits)
    g = valider_groupe(G)
    m = q.copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    n_tenseurs = 0
    for noms in q.tenseurs_experts_par_bloc(modele):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles = quantifier_tenseur_groupes(orig, b, g, nom=nom, ne=modele.ne)
            m.t[nom] = deq.to(device=m.device)
            diff = (deq.detach().cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            n_tenseurs += 1
    stats = {
        "schema": f"int{b}_g{g}",
        "bits_par_parametre": b,
        "G": g,
        "n_tenseurs_experts": n_tenseurs,
   
… [6474 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des entrées de données, de l’entraînement et des tests existants

- **bash** `{"command": "sed -n '333,420p' tools/a62_routage_appris.py; echo '---'; sed -n '621,667p' tools/a62_routage_appris.py", "description": "Read collecter, slices, features, training"}`

  ```
def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
    """Collecte états/logits/oracle pour des fenêtres contiguës disjointes."""
    if len(region) < seq or len(region) % seq != 0:
        raise ValueError(f"région de {len(region)} octets non multiple de seq={seq}")
    Hs, Ls, Os, Bs, Ps = [], [], [], [], []
    pos = np.arange(seq, dtype=np.float32) / max(1, seq - 1)
    for s in range(0, len(region), seq):
        ids = list(region[s:s + seq])
        _, H, L, O = modele.forward(ids, politique=None, collecter=True)
        Hs.append(H)
        Ls.append(L)
        Os.append(O)
        Bs.append(np.asarray(ids, dtype=np.int64))
        Ps.append(pos)
    return {
        "H": np.concatenate(Hs, axis=0).astype(np.float32),
        "L": np.concatenate(Ls, axis=0).astype(np.float32),
        "O": np.concatenate(Os, axis=0).astype(np.int64),
        "B": np.concatenate(Bs, axis=0).astype(np.int64),
        "P": np.concatenate(Ps, axis=0).astype(np.float32),
    }


def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000)) -> dict[str, Any]:
    """Découpe trois 
… [4756 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/ | head -40; ls reports/ | grep -E 'a6\\.2|latence' | head -30; ls -lh reports/a6.2-flux-int6.json reports/a6.2-flux-quant.json 2>&1", "description": "List tests and existing a6.2 reports"}`

  ```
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
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_decodage_beam.py
test_n1_decodage_roles.py
test_n1_decodage_souschaines.py
test_n1_neural_adapter.py
test_n1_neural_decode.py
test_n1_neural_naturel.py
a6.2-flux-int6.json
a6.2-flux-quant.json
a6.2-hc.json
a6.2-int4-graine-reelle.json
a6.2-int4-robustesse-en2.json
a6.2-int4-robustesse.json
a6.2-residence.json
a6.2-routage-appris.json
flux-a6.2.json
rapport-a6.2-flux-int6.md
rapport-a6.2-flux-quant.md
rapport-a6
… [344 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\nfor name in [\"reports/a6.2-flux-int6.json\",\"reports/a6.2-flux-quant.json\"]:\n    p=pathlib.Path(name)\n    if p.exists():\n        d=json.loads(p.read_text())\n        print(name, list(d.keys())[:20])\n        print(\"dispositif:\", str(d.get( … [307 caractères tronqués]`

  ```
reports/a6.2-flux-int6.json ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'resultats', 'verdict', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers']
dispositif: {'modele': {'chemin': 'work/n2h/base-propre.drvm', 'octets_fichier': 47278428, 'sha256': '4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880', 'n_blocks': 6, 'n_experts': 8, 'top_k_oracle': 2, 'd_model': 224, 'expert_hidden': 288, 'n_heads': 4, 'kwta': 0.25, 'fenetre': 256, 'parametres_experts_par_expert_et_par_bloc': [194112, 194112, 194112, 194112, 194112, 194112], 'parametres_par_
  controle_f32_appris_top1 {'perplexite_test': 32.2952, 'octets_experts_par_jeton': 4658688}
  controle_f32_oracle_top2 {'perplexite_test': 35.987, 'octets_experts_par_jeton': 9317376}
  int6_g16_appris_top1 {'perplexite_test': 32.2614, 'octets_experts_par_jeton': 1164672}
  int6_g32_appris_top1 {'perplexite_test': 32.1865, 'octets_experts_par_jeton': 1019088}
  int6_g64_appris_top1 {'perplexite_test': 32.4714, 'octets_experts_par_jeton': 946320}
  int4_g32_appris_top1 {'perplexite_test': 32.4768, 'octets_experts_par_jeton': 727920}
  int2_g32_appris_top1 {'perplexite_test': 35.4535, 'octets_
… [1462 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du style des tests a62 existants

- **bash** `{"command": "sed -n '1,120p' tools/tests/test_a62_flux_int6.py", "description": "Read existing int6 test file"}`

  ```
"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié par groupes int6/int4.

Couvre :
  * formule d'octets groupée (données + échelles f32 par groupe) sur modèle
    synthétique et sur le petit modèle local ;
  * quantification/déquantification déterministe par groupes (int6 G=16/32/64,
    int4 G=32, int2 G=32), groupes partiels, zéros, erreur bornée ;
  * copie de modèle : original intact bit-à-bit, nombre d'échelles cohérent ;
  * refus nommés (bits/G invalides, NaN/Inf, vide, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (taille réduite, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import tools.a62_flux_int6 as f6  # noqa: E402
import tools.a62_routage_appris as a62  # noqa: E402


def _modele_synthetique(ne: int = 4, eh: int = 3, d: int = 5, nb: int = 2,
… [4280 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' tools/tests/test_a62_flux_quant.py", "description": "Read existing quant test file"}`

  ```
"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).

Couvre :
  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),
    sur un modèle synthétique paramétré et sur le petit modèle local ;
  * cast f16 et quantification int8/int2 : échelles, erreurs, déterminisme ;
  * copie de modèle : l'original n'est jamais modifié ;
  * refus nommés (schéma, NaN/Inf, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (échantillon réduit, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_flux_quant as fq  # noqa: E402
import a62_routage_appris as a62  # noqa: E402


def _manifest_et_tenseurs(ne: int, eh: int, d: int, nb: int,
                          graine: int = 0) -> tuple[dict, dict[str, torch.Tensor], dict]:
    """Petit manifeste complet (architecture + nbytes) et tenseurs FFN synthétiques.
… [3289 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '155,183p' tools/a62_routage_appris.py; echo '---'; sed -n '1,80p' reports/rapport-a6.2-flux-int6.md", "description": "Read JSON helper and existing report style"}`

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

---
# A6.2 — flux d'experts quantifié par groupes (int6/int4) : porte ÷10 vs top-2 **ATTEINTE** par int4 G=32
- **Chiffre** : quantifica
… [7291 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l’interpréteur et de la charge CPU avant pré-enregistrement

- **bash** `{"command": "which python3; ls -l ~/gpu-env/bin/python 2>&1; uptime; free -g | head -3; ps -eo pcpu,comm --sort=-pcpu | head -8", "description": "Check python environment, load, and memory"}`

  ```
/usr/bin/python3
lrwxrwxrwx. 1 stephane stephane 7 31 jui 08:53 /home/stephane/gpu-env/bin/python -> python3
 19:00:37  up 8 days 19:49,  2 users,  load average: 6,05, 4,71, 3,10
               total        used        free      shared  buff/cache   available
Mem:             125          24          11           8          99         100
Swap:             62           2          60
%CPU COMMAND
 101 python
 101 python
85.7 bash
48.3 contcal
27.4 node-MainThread
 6.2 chrome
 5.9 konsole
  ```

### 🤖 Assistant

⏵ Pré-enregistrement de la question et de l’attendu dans le rapport avant toute mesure

- **write** `{"file_path": "reports/rapport-a6.2-latence.md", "content": "# A6.2 — latence réelle des régimes de flux (pré-enregistrement)\n\n> État : **PRÉ-ENREGISTRÉ avant exécution** (2026-12-18, avant tout passage du banc `tools/a62_latence.py`).\n> Cette section fixe la question, l'attendu et le protocole ; … [4202 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-latence.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "mkdir -p work/a62-latence && date -Is | tee work/a62-latence/preregistrement-date.txt && cp reports/rapport-a6.2-latence.md work/a62-latence/preregistrement.md && sha256sum reports/rapport-a6.2-latence.md work/n2h/base-propre.drvm data/corpus_en_val.txt > work/a62-latence/preregistremen … [129 caractères tronqués]`

  ```
2026-12-18T19:01:15-05:00
3c93bcf4c3f9da519ff7a7e5a786006377948d65896eace1bebc7379efe58f6d  reports/rapport-a6.2-latence.md
4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880  work/n2h/base-propre.drvm
958eb2e119c354de9109df2c3fa6385fd1d212c7a62d6c5679e556f0de96a0d5  data/corpus_en_val.txt
  ```

### 🤖 Assistant

⏵ Création de l’outil `tools/a62_latence.py` par blocs de moins de 80 lignes

- **write** `{"file_path": "tools/a62_latence.py", "content": "#!/usr/bin/env python3\n\"\"\"a62_latence.py — A6.2 : latence réelle des régimes de flux (petit MoE, CPU).\n\nQuestion descriptive (pré-enregistrée dans reports/rapport-a6.2-latence.md avant\nexécution) : sur `work/n2h/base-propre.drvm`, corpus `data … [2927 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_latence.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "wc -l tools/a62_latence.py; cat >> tools/a62_latence.py <<'PY'\n\n\ndef _relatif(chemin: str | pathlib.Path) -> str:\n    p = pathlib.Path(chemin).resolve()\n    try:\n        return str(p.relative_to(RACINE))\n    except ValueError:\n        return str(chemin)\n\n\ndef json_strict(donn … [2505 caractères tronqués]`

  ```
88 tools/a62_latence.py
152 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef _rangs_moyens(a: list[float]) -> np.ndarray:\n    arr = np.asarray(a, dtype=np.float64)\n    order = np.argsort(arr, kind=\"mergesort\")\n    sa = arr[order]\n    n = int(arr.size)\n    rangs = np.empty(n, dtype=np.float64)\n    i = 0\n    whi … [2151 caractères tronqués]`

  ```
210 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef preparer_politique(modele: a62.ModeleDRVM, corpus_chemin: pathlib.Path,\n                       n_train: int, n_dev: int, n_test: int,\n                       offsets: tuple[int, int, int], seq: int, epochs: int,\n                       lr: fl … [2319 caractères tronqués]`

  ```
254 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef construire_regimes(modele: a62.ModeleDRVM,\n                       pol_etat: a62.PolitiqueApprise) -> list[dict[str, Any]]:\n    def _regime(nom: str, description: str, m: a62.ModeleDRVM,\n                politique: Any, k: int, fx: dict[str,  … [2372 caractères tronqués]`

  ```
301 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef mesurer_regime(regime: dict[str, Any], region_test: bytes, seq: int,\n                   chaudes: int = CHAUDES_DEFAUT,\n                   repetitions: int = REPETITIONS_DEFAUT) -> dict[str, Any]:\n    if int(chaudes) < 0 or int(repetitions)  … [2965 caractères tronqués]`

  ```
369 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef modele_intact(modele: a62.ModeleDRVM, modele_chemin: pathlib.Path,\n                  device: str = \"cpu\") -> bool:\n    recharge = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)\n    if set(recharge.t) != set(modele.t) … [2648 caractères tronqués]`

  ```
425 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n    ref_ppl = float(resultats[\"f32_appris_top1\"][\"perplexite_test\"])\n    if abs(ref_ppl - PPL_REF_ATTENDUE) >= 1e-4:\n        raise RefusLatence(\"PPL_REFERENCE_INATTENDUE\",\n                           f\"{ref_ppl} != {PPL_REF_ATTENDUE}\")\n     … [2423 caractères tronqués]`

  ```
468 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n    date_iso = datetime.datetime.now().astimezone().isoformat(timespec=\"seconds\")\n    ppl_refs = {}\n    for nom, res in resultats.items():\n        att = res.get(\"ppl_attendue\")\n        if att is not None:\n            ppl_refs[nom] = {\n       … [3783 caractères tronqués]`

  ```
535 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n        \"limites\": [\n            \"petit modèle 11,8 M, 6 blocs, 8 experts, 1 corpus, 1 split, 1 graine, 1 024 jetons de test\",\n            \"CPU uniquement (1 thread torch), overhead Python/torch dans la passe\",\n            \"le chronomètre en … [2509 caractères tronqués]`

  ```
582 tools/a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/a62_latence.py <<'PY'\n\n\ndef main(argv: list[str] | None = None) -> int:\n    ap = argparse.ArgumentParser(\n        description=\"A6.2 — banc de latence réelle (CPU) des régimes de flux\")\n    ap.add_argument(\"--mesure\", action=\"store_true\", help=\"exécute le banc e … [1427 caractères tronqués]`

  ```
616 tools/a62_latence.py
COMPILE_OK
  ```

### 🤖 Assistant

⏵ Vérification rapide de l’import, des refus et des valeurs de flux

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, pathlib, json\nsys.path.insert(0, str(pathlib.Path('.').resolve()))\nimport tools.a62_latence as lat\nprint(\"import ok\", lat.PPL_REF_ATTENDUE, lat.SCHEMA)\nprint(lat.statistiques([1.0, 1.2, 0.9], 1024)[\"ms_par_jeton_median\"])\nprint(lat.cor … [424 caractères tronqués]`

  ```
import ok 32.2952 drave.a6.2-latence
0.9766
{'n': 3, 'pearson': None, 'spearman': None, 'descriptif': True, 'avertissement': 'n=5 : corrélation descriptive, sans seuil ni causalité'}
strict ok: valeur non finie interdite dans le JSON strict : r
refus device ok: DEVICE_NON_SUPPORTE
usage: a62_latence.py [-h] [--mesure] [--json JSON] [--modele MODELE]
                      [--corpus CORPUS] [--seq SEQ] [--n-test N_TEST]
                      [--chaudes CHAUDES] [--repetitions REPETITIONS]
                      [--device DEVICE]

A6.2 — banc de latence réelle (CPU) des régimes de flux

options:
  -h, --help            show this help message and exit
  --mesure              exécute le banc et écrit le JSON
  --json JSON
  --modele MODELE
  ```

### 🤖 Assistant

⏵ Correction de l’ordre de validation de `seq` dans l’outil

- **edit** `{"file_path": "tools/a62_latence.py", "old_string": "    if int(n_train) % seq or int(n_dev) % seq or int(n_test) % seq:\n        raise RefusLatence(\"TAILLE_NON_MULTIPLE_SEQ\",\n                           f\"{n_train}/{n_dev}/{n_test} seq={seq}\")\n    if min(int(n_train), int(n_dev), int(n_test))  … [536 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_latence.py": file changed since it was read — re-read the file, then retry
  ```

- **read** `{"file_path": "tools/a62_latence.py", "offset": 395, "limit": 35}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_latence.py</path>
<type>file</type>
<content>
395:     try:
396:         torch.set_num_threads(1)
397:     except Exception:
398:         pass
399:     modele_chemin = pathlib.Path(modele_chemin)
400:     corpus_chemin = pathlib.Path(corpus_chemin)
401:     for chemin, code in ((modele_chemin, "MODELE_ABSENT"),
402:                          (corpus_chemin, "CORPUS_ABSENT")):
403:         if not chemin.exists():
404:             raise RefusLatence(code, str(chemin))
405:     if int(n_train) % seq or int(n_dev) % seq or int(n_test) % seq:
406:         raise RefusLatence("TAILLE_NON_MULTIPLE_SEQ",
407:                            f"{n_train}/{n_dev}/{n_test} seq={seq}")
408:     if min(int(n_train), int(n_dev), int(n_test)) <= 0 or seq < 2:
409:         raise RefusLatence("TAILLE_INVALIDE",
410:                            f"{n_train}/{n_dev}/{n_test}/{seq}")
411:     sha_avant = sha256_fichier(modele_chemin)
412:     modele = a62.ModeleDRVM.charger(modele_chemin, device=str(device), verifier=False)
413:     pol_etat, region_test, info_corpus, info_pol = preparer_politique(
414:         modele, corpus_chemin, n_train, n_dev
… [950 caractères tronqués]
  ```

- **edit** `{"file_path": "tools/a62_latence.py", "old_string": "    if int(n_train) % seq or int(n_dev) % seq or int(n_test) % seq:\n        raise RefusLatence(\"TAILLE_NON_MULTIPLE_SEQ\",\n                           f\"{n_train}/{n_dev}/{n_test} seq={seq}\")\n    if min(int(n_train), int(n_dev), int(n_test))  … [536 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_latence.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Création des tests `tools/tests/test_a62_latence.py` par blocs

- **write** `{"file_path": "tools/tests/test_a62_latence.py", "content": "\"\"\"Tests rapides (<20 s) de A6.2 — banc de latence réelle des régimes de flux.\n\nCouvre :\n  * statistiques de durée (moyenne, médiane, écart-type, étendue, ms/jeton,\n    jetons/s) et corrélations descriptives (Pearson/Spearman, cas c … [3891 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_latence.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cat >> tools/tests/test_a62_latence.py <<'PY'\n\n\nclass TestFluxEtRegimes(unittest.TestCase):\n    def test_resume_flux_filtre_les_cles(self) -> None:\n        fx = {\"schema\": \"int4_g32\", \"octets_experts_par_jeton\": 727920,\n              \"champ_hors_resume\": 123}\n        r =  … [3641 caractères tronqués]`

  ```
164 tools/tests/test_a62_latence.py
  ```

- **bash** `{"command": "cat >> tools/tests/test_a62_latence.py <<'PY'\n\n    def test_refus_protocole_et_region(self) -> None:\n        reg = {\"nom\": \"x\", \"modele\": object(), \"politique\": object()}\n        with self.assertRaises(lat.RefusLatence) as ctx:\n            lat.mesurer_regime(reg, b\"x\" * 1 … [1396 caractères tronqués]`

  ```
TESTS_COMPILE_OK
198 tools/tests/test_a62_latence.py
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires du banc de latence

- **bash** `{"command": "~/gpu-env/bin/python -m unittest tools.tests.test_a62_latence -v 2>&1 | tee work/a62-latence/tests.log", "description": "Run latency test suite", "timeoutMs": 180000}`

  ```
test_flux_et_regimes_sur_modele_reel (tools.tests.test_a62_latence.TestFluxEtRegimes.test_flux_et_regimes_sur_modele_reel) ... ok
test_resume_flux_filtre_les_cles (tools.tests.test_a62_latence.TestFluxEtRegimes.test_resume_flux_filtre_les_cles) ... ok
test_refus_protocole_et_region (tools.tests.test_a62_latence.TestMesureReelleCourte.test_refus_protocole_et_region) ... ok
test_regime_deterministe_et_controle_negatif (tools.tests.test_a62_latence.TestMesureReelleCourte.test_regime_deterministe_et_controle_negatif) ... ok
test_device_non_cpu_refuse (tools.tests.test_a62_latence.TestRefusCLI.test_device_non_cpu_refuse) ... ok
test_seq_invalide_refusee (tools.tests.test_a62_latence.TestRefusCLI.test_seq_invalide_refusee) ... ok
test_taille_non_multiple_seq_refusee (tools.tests.test_a62_latence.TestRefusCLI.test_taille_non_multiple_seq_refusee) ... ok
test_correlation_descriptive (tools.tests.test_a62_latence.TestStatistiquesEtCorrelation.test_correlation_descriptive) ... ok
test_json_strict_et_ecriture (tools.tests.test_a62_latence.TestStatistiquesEtCorrelation.test_json_strict_et_ecriture) ... ok
test_statistiques_attendues (tools.tests.test_a62_latence.TestStatistiquesEtCorrelation.t
… [133 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exécution du banc complet de latence (2 chaudes + 5 passes, CPU)

- **bash** `{"command": "~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json 2>&1 | tee work/a62-latence/run.log; echo \"RC=${PIPESTATUS[0]}\"", "description": "Run full latency benchmark and write JSON", "timeoutMs": 300000}`

  ```
A6.2 latence — work/n2h/base-propre.drvm · test [20000, 21024] · seq 128 · 2 chaudes + 5 passes
régime                       flux o/j   durée méd s  ms/jeton  jetons/s  écart-type s  étendue s  PPL
f32_appris_top1                4658688       0.7072    0.6906    1455.8        0.0138     0.0354  32.2952
f32_oracle_top2                9317376       0.6899    0.6738    1492.7        0.0198     0.0494  35.9870
dense_f32                     37269504       0.6910    0.6748    1480.2        0.0176     0.0450  51.0936
int4_g32_appris_top1            727920       0.6999    0.6835    1445.3        0.0242     0.0599  32.4768
int8_par_tenseur_appris_top1   1164792       0.6765    0.6606    1509.8        0.0062     0.0142  32.0441
poids_aleatoires_appris_top1   4658688       0.6953    0.6790    1465.1        0.0312     0.0768  62.6681
corrélation descriptive n=5 : Pearson=-0.06462 · Spearman=-0.1 · flux ×51.2 · temps médian ×1.0454
contrôle négatif : poids_aleatoires_appris_top1 PPL 62.6681 vs 32.2952 (changée=True) · déterminisme tous régimes=True
JSON strict écrit : reports/a62-latence.json (21689 o)
RC=0
  ```

### 🤖 Assistant

⏵ Validation du JSON strict et extraction des chiffres détaillés pour la fiche

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, math, pathlib\np=pathlib.Path(\"reports/a62-latence.json\")\nraw=p.read_text(encoding=\"utf-8\")\nd=json.loads(raw, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))\ndef fini(v):\n    if isinstance(v,float): return math.isfinite( … [1855 caractères tronqués]`

  ```
JSON strict OK, fini= True octets= 21779 schema= drave.a6.2-latence
sha identique: True 4577eb03fd3b8db7
politique: {'type_features': 'etat', 'k': 1, 'epochs': 250, 'lr': 0.05, 'l2_candidats': [0.0001, 0.01], 'l2_choisie': 0.0001, 'score_dev': 0.9954, 'graine': 20261218, 'entraine_sur': 'train 0..2048 (dev pour L2), test jamais lu'}
protocole: 2 5 1 8 1016
duree_mesure_s: 37.634 date: 2026-12-18T19:08:33-05:00
f32_appris_top1: flux=4658688 durees=[0.684682, 0.707207, 0.720109, 0.695284, 0.710898] moy=0.703636 med=0.707207 std=0.013837 etendue=0.035427 msj_med=0.6906 tps_moy=1455.75 ppl=32.2952 ppl_brute=32.295241 det=True/True ecartNLL=0.0 chauffe=True
f32_oracle_top2: flux=9317376 durees=[0.670031, 0.691173, 0.665863, 0.715303, 0.689946] moy=0.686463 med=0.689946 std=0.019751 etendue=0.04944 msj_med=0.6738 tps_moy=1492.683 ppl=35.987 ppl_brute=35.987024 det=True/True ecartNLL=0.0 chauffe=True
dense_f32: flux=37269504 durees=[0.671767, 0.700861, 0.71672, 0.680455, 0.691019] moy=0.692165 med=0.691019 std=0.017558 etendue=0.044953 msj_med=0.6748 tps_moy=1480.174 ppl=51.0936 ppl_brute=51.093573 det=True/True ecartNLL=0.0 chauffe=True
int4_g32_appris_top1: flux=727920 durees=[0.750536,
… [2397 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict et des résultats mesurés dans le rapport

- **bash** `{"command": "set -e\nR=\"$(realpath reports/rapport-a6.2-latence.md)\"\ntest \"$R\" = \"/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-latence.md\"\ncat > reports/rapport-a6.2-latence.md <<'MD'\n# A6.2 — latence réelle des régimes de flux (petit MoE, CPU) : le flux d'octets n'e … [6648 caractères tronqués]`

  ```
67 reports/rapport-a6.2-latence.md
  ```

- **bash** `{"command": "cat >> reports/rapport-a6.2-latence.md <<'MD'\n\n## 4. Résultats mesurés (test, 1 024 positions/passe, seq 128, CPU 1 thread)\n\nCommande : `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json`\n→ durée totale **37,634 s** (hors chronomètre : chargement, c … [4734 caractères tronqués]`

  ```
135 reports/rapport-a6.2-latence.md
     1	# A6.2 — latence réelle des régimes de flux (petit MoE, CPU) : le flux d'octets n'est pas corrélé au temps ici
     2	- **Chiffre** : flux d'octets d'experts ×**51,2** (727 920 o/jeton int4 G=32 → 37 269 504 o dense f32), mais duré
     3	- **Mesure** : `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json` → **37,634 s*
     4	- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), `data/corpus_en_va
     5	- **Contrôle négatif** : poids d'experts aléatoires (`degrader_poids_aleatoires`) → PPL **62,6681** vs **32,2952*
     6	- **Ce qui pourrait le rendre faux** : machine CPU partagée (charge ~6), bruit de mesure (écart-type 0,006–0,031 
     7	- **Limites** : petit modèle 11,8 M, CPU uniquement, overhead Python/torch et calcul NLL inclus, aucun kernel mat
     8	- **Prochaine action** : mesurer un chemin d'exécution réellement sparse/quantifié (accès aux seuls experts routé
     9	- **JSON / outil / tests** : `reports/a62-latence.json` · `tools/a62_latence.py` · `tools/tests/test_a62_latence.
    10	- **Statut** : question et attendu pré-enregistrés avant exécution dans
… [42 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale : tests, JSON strict, fichiers autorisés et état git

- **bash** `{"command": "set -e\n~/gpu-env/bin/python -m unittest tools.tests.test_a62_latence 2>&1 | tail -4 | tee work/a62-latence/tests-final.log\n~/gpu-env/bin/python - <<'PY' | tee work/a62-latence/verif-json.txt\nimport json, math, pathlib\np=pathlib.Path(\"reports/a62-latence.json\")\nraw=p.read_text(enc … [1330 caractères tronqués]`

  ```
----------------------------------------------------------------------
Ran 10 tests in 0.701s

OK
JSON strict OK 21779 octets schema drave.a6.2-latence resultats 6
-rw-r--r--. 1 stephane stephane  22K 18 déc 19:08 reports/a62-latence.json
-rw-------. 1 stephane stephane  12K 18 déc 19:10 reports/rapport-a6.2-latence.md
-rw-------. 1 stephane stephane  28K 18 déc 19:06 tools/a62_latence.py
-rw-------. 1 stephane stephane 8,8K 18 déc 19:07 tools/tests/test_a62_latence.py

work/a62-latence/:
total 32K
-rw-r--r--. 1 stephane stephane   26 18 déc 19:01 preregistrement-date.txt
-rw-------. 1 stephane stephane 4,5K 18 déc 19:01 preregistrement.md
-rw-r--r--. 1 stephane stephane  279 18 déc 19:01 preregistrement-sha256.txt
-rw-r--r--. 1 stephane stephane 1,2K 18 déc 19:08 run.log
-rw-r--r--. 1 stephane stephane   98 18 déc 19:10 tests-final.log
-rw-r--r--. 1 stephane stephane 1,4K 18 déc 19:07 tests.log
-rw-r--r--. 1 stephane stephane   66 18 déc 19:10 verif-json.txt
--- git status (périmètre) ---
?? reports/a62-latence.json
?? reports/rapport-a6.2-latence.md
?? tools/a62_latence.py
?? tools/tests/test_a62_latence.py
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoportant à l’agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "A6.2 latence — résultat mesuré, fichiers créés uniquement, aucun fichier existant modifié, aucun git add/commit.\n\nFichiers : tools/a62_latence.py ; tools/tests/test_a62_latence.py ; reports/rapport-a6.2-latence.md ; reports/a62-laten … [2796 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — flux d'octets ×51,2 (727 920 o/j int4 G=32 → 37 269 504 dense f32) pour un temps médian ×1,0454 seulement (0,6765 s int8 → 0,7072 s f32 top-1), Pearson −0,06462 / Spearman −0,1 (n=5) : aucune corrélation flux↔temps ici.
2. fichiers — `tools/a62_latence.py`, `tools/tests/test_a62_latence.py`, `reports/rapport-a6.2-latence.md`, `reports/a62-latence.json`, `work/a62-latence/`.
3. mesure — `~/gpu-env/bin/python tools/a62_latence.py --mesure --json reports/a62-latence.json` → 37,634 s, JSON strict 21 779 o ; tests `~/gpu-env/bin/python -m unittest tools.tests.test_a62_latence -v` → 10 verts en 0,70 s.
4. contrôle négatif — poids aléatoires : PPL 62,6681 vs 32,2952 (+94,05 %), latence médiane 0,6953 vs 0,7072 s ; déterminisme PPL/NLL bit-à-bit sur les 6 régimes ; SHA-256 modèle inchangé.
5. ce qui pourrait le rendre faux — CPU partagé (charge ~6), bruit 0,006–0,031 s (étendue 0,014–0,077 s), corrélation n=5 fragile, classement fin dans le bruit, NLL inclus dans le chrono, autre ordonnancement/threads/batch/kernel.
6. limites — petit modèle 11,8 M, CPU seul, overhead Python/torch + NLL, aucun kernel matériel sparse/int4/int8 ni accès aux échelles, 1 corpus/split/graine, non transposable au 30B.
7. prochaine action — mesurer un chemin d'exécution réellement sparse/quantifié (experts routés + échelles, kernel éventuel) avant toute extrapolation au 30B.
8. diff d'état — A6.2 latence : flux ×51,2 (int4 G=32 → dense f32) mais temps médian ×1,0454 (0,6765–0,7072 s/passe ; Pearson −0,065, Spearman −0,1, n=5) ; contrôle poids aléatoires PPL 62,6681 vs 32,2952 ; 10 tests verts ; JSON strict ; prochaine action : mesurer un vrai chemin sparse/quantifié.
9. commit — aucun.
10. blocage — aucun.

