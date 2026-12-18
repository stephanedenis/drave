# Session DSH — relecture

- identifiant : `a1627dff-05ac-4792-9bb8-06ede2e6c098`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:11:01
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).

OBJECTIF (suite N4.14) : mesurer la stabilité multi-seed de N4.13/N4.14. Réutilise le corpus `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires), q28 `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur ; évalue sur E80 (`work/n4-couverture/eval_tenus_canonique.jsonl`) et E160 (`work/n4-couverture/eval_tenus_deux_casses.jsonl`) avec `work/n4-sft-142m/eval_split.py`. Inspecte `tools/n4_seed2.py` (`grep -n 'add_argument\\|def '`, ≤ 80 lignes) pour voir s'il accepte déjà `--seed` ; exécute **3 seeds supplémentaires (3, 4, 5)** — si le script ne prend que seed=2 fixe, crée un petit orchestrateur `tools/n4_multiseed.py` qui généralise proprement (seed paramétrable, sans modifier `sft_natif.py` ni `n4_seed2.py`). Agrège avec les seeds 1 (N4.13, 78/80) et 2 (N4.14, 73/80) : moyenne, écart-type, min/max de l'exact E80 et E160, résultats par règle, pré-enregistrement (critère : rapporter la moyenne/écart-type ; pas de nouveau seuil caché ; si un seed tombe sous 64/80, négatif nommé). Contrôles : base q28 0/80 (déjà mesurée, peux réutiliser), fuite 0, déterminisme/JSON strict. Ne modifie aucun fichier existant, ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_multiseed.py`, `tools/tests/test_n4_multiseed.py`, `reports/rapport-n4-15-multiseed.md`, `reports/resultats-n4-15-multiseed.json`, `work/n4-multiseed/` (checkpoints/logs/évals). Durée : 1 entraînement ≈ 1 min, éval ≈ 30 s ; 3 seeds ≈ 5-8 min.

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + tests rapides ; moyenne/écart-type E80/E160 sur 5 seeds ; limites (5 seeds, un corpus/hyperparamètres, E80 80 paires).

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

⏵ Inspection du script seed2 et des ressources existantes

- **bash** `{"command": "grep -n 'add_argument\\|def ' tools/n4_seed2.py; echo ---; ls tools/n4* tools/tests/test_n4* 2>/dev/null; echo ---; ls work/n4-diacritiques/corpus_train_augmente.jsonl work/nuit-26-11/q28.pt work/n4-couverture/eval_tenus_canonique.jsonl work/n4-couverture/eval_tenus_deux_casses.jsonl wo … [131 caractères tronqués]`

  ```
52:def sha256(chemin: pathlib.Path) -> str:
56:def utc() -> str:
60:def lire_jsonl(chemin: pathlib.Path) -> list[dict]:
64:def ecrire_json_strict(obj: dict, chemin: pathlib.Path) -> None:
71:def python_gpu() -> str:
76:def preregistrer(sortie_dir: pathlib.Path) -> dict:
111:def exemple(p: dict, maxlen: int = 128, terminateur: bool = True):
120:def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
186:def lancer_eval(modele: pathlib.Path, jeux: list[tuple[str, pathlib.Path]],
206:def evaluer(sortie_dir: pathlib.Path) -> dict:
219:def verifier_fuite_corpus() -> dict:
234:def reference_seed1() -> dict:
236:    def resume(j: dict) -> dict:
251:def resumer_eval(resultat: dict, jeu: str) -> dict:
283:def decider_verdict(e80: dict, base: dict, fuite_occ: int) -> dict:
316:def construire_synthese(ev_seed2: dict, ev_base: dict,
364:def ligne_en_cours(synthese: dict) -> str:
376:def ecrire_rapports(sortie_dir: pathlib.Path, synthese: dict) -> dict:
475:def rapport(sortie_dir: pathlib.Path) -> dict:
490:def main() -> None:
492:    ap.add_argument("--etape", choices=["prereg", "entrainer", "evaluer", "rapport",
494:    ap.add_argument("--sortie-dir", default=str(SORTIE_DEFAUT))
49
… [1139 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture par blocs du script seed2 et de ses constantes

- **bash** `{"command": "sed -n '1,80p' tools/n4_seed2.py", "description": "Read seed2 script lines 1-80"}`

  ```
#!/usr/bin/env python3
"""n4_seed2.py — N4.14 : stabilité à un second seed (seed=2) du train N4.13.

Pré-enregistre le critère avant toute mesure : POSITIF si exact(E80) seed=2
>= 64/80 (porte N4 >= 80 %), avec base q28 0/80 et fuite 0 ; sinon NÉGATIF
NOMMÉ (NEGATIF_N4_14_SEED2_STABILITE). Le train copie la boucle de
tools/sft_natif.py (800 pas, lot 4, lr 1e-4, terminateur) avec seed=2
(torch.manual_seed(2), random.Random(2)), sans modifier sft_natif.py.
Évaluation par work/n4-sft-142m/eval_split.py sur E80 et E160.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import random
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

CORPUS = RACINE / "work" / "n4-diacritiques" / "corpus_train_augmente.jsonl"
MANIFESTE = RACINE / "work" / "n4-diacritiques" / "manifeste.json"
EVAL_SEED1 = RACINE / "work" / "n4-diacritiques" / "eval_q28-diacritiques.json"
INIT_Q28 = RACINE / "work" / "nuit-26-11" / "q28.pt"
EVAL_E80 = RACINE / "work" / "n4-couverture" / "eval_tenus_canonique.jsonl"
EVAL_E160 = RACIN
… [1566 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '81,160p' tools/n4_seed2.py", "description": "Read seed2 script lines 81-160"}`

  ```
texte = (
            "# N4.14 — Pré-enregistrement : stabilité au seed 2 du train N4.13\n\n"
            f"**Horodatage d'écriture (UTC)** : {utc()} — rédigé avant tout entraînement seed=2.\n\n"
            "## Question\n"
            "Le run N4.13 (seed interne 1/0) donne 78/80 exact sur E80. Un second seed (2/2) "
            "tient-il le seuil de la porte N4 (>= 80 % exact sur E80) ?\n\n"
            "## Dispositif gelé\n"
            f"- Corpus : `{CORPUS.relative_to(RACINE)}` ({N_ATTENDU} paires), sha256 `{sha256(CORPUS)}`.\n"
            f"- Initialisation : `{INIT_Q28.relative_to(RACINE)}`, sha256 `{sha256(INIT_Q28)}`.\n"
            f"- Boucle : copie de `{SFT_REF.relative_to(RACINE)}` (sha256 `{sha256(SFT_REF)}`), "
            f"seed=2 (`torch.manual_seed(2)`, `random.Random(2)`), {N_PAS} pas, lot {LOT}, "
            f"lr {LR}, terminateur `\\n`, device cuda (GPU 1 : `CUDA_VISIBLE_DEVICES=1`).\n"
            f"- Évaluation : `{EVAL_SPLIT.relative_to(RACINE)}`, greedy 32 octets, arrêt `\\n`.\n"
            f"- E80 : `{EVAL_E80.relative_to(RACINE)}`, sha256 `{sha256(EVAL_E80)}`.\n"
            f"- E160 (indicatif) : `{EVAL_E160.relative_to(RACINE)}`, sha256 `{sha256(EVAL_
… [3418 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '161,240p' tools/n4_seed2.py", "description": "Read seed2 script lines 161-240"}`

  ```
torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
            if p % 100 == 0:
                ligne = f"pas {p} · perte {perte.item():.4f}"
                print(ligne, flush=True)
                f.write(ligne + "\n"); f.flush()
        m.eval()
        torch.save({"config": cfg.__dict__, "state": m.state_dict()}, sortie)
        f.write(f"end {utc()}\n")
    info = {
        "debut_utc": debut, "fin_utc": utc(), "seed": SEED,
        "torch_manual_seed": SEED, "random_seed": SEED,
        "pas": pas, "lot": LOT, "lr": LR, "terminateur": True,
        "cuda_visible_devices": "1",
        "corpus": str(CORPUS.relative_to(RACINE)), "corpus_sha256": sha256(CORPUS),
        "init_q28": str(INIT_Q28.relative_to(RACINE)), "init_q28_sha256": sha256(INIT_Q28),
        "sft_reference": str(SFT_REF.relative_to(RACINE)),
        "sft_reference_sha256": sha256(SFT_REF),
        "prereg_sha256": sha256(prereg),
        "sortie": str(sortie.relative_to(RACINE)), "sortie_sha256": sha256(sortie),
        "log": str(chemin_log.relative_to(RACINE)),
    }
    ecrire_json_strict(info, sortie_dir / "train_meta.json")
    return info


def lancer_eval(modele: pathlib.Path, jeux: list[tu
… [2502 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la suite du script seed2 (agrégation et CLI)

- **bash** `{"command": "sed -n '241,330p' tools/n4_seed2.py", "description": "Read seed2 script lines 241-330"}`

  ```
return {
        "source": str(EVAL_SEED1.relative_to(RACINE)),
        "source_sha256": sha256(EVAL_SEED1),
        "modele": d["modele"],
        "seed_interne_torch": 1, "seed_interne_random": 0,
        "e80": resume(d["jeux"]["tenus_canonique"]),
        "e160": resume(d["jeux"]["tenus_deux_casses"]),
    }


def resumer_eval(resultat: dict, jeu: str) -> dict:
    from tools import generer_consignes_couverture as g
    libelle_vers_regle = {r[1]: r[0] for r in g.REGLES}
    j = resultat["jeux"][jeu]
    det = j["details"]
    par_regle: dict[str, dict] = {}
    for d in det:
        regle = libelle_vers_regle.get(d["q"].split(" : ", 1)[0], "inconnue")
        e = par_regle.setdefault(regle, {"n": 0, "exact_n": 0, "prefixe_n": 0})
        e["n"] += 1; e["exact_n"] += int(bool(d["exact"]))
        e["prefixe_n"] += int(bool(d["prefixe"]))
    for e in par_regle.values():
        e["exact"] = f"{e['exact_n']}/{e['n']}"
        e["prefixe"] = f"{e['prefixe_n']}/{e['n']}"
        e["exact_pct"] = round(100.0 * e["exact_n"] / e["n"], 2)
        e["prefixe_pct"] = round(100.0 * e["prefixe_n"] / e["n"], 2)
    echecs = [
        {"q": d["q"], "attendu": d["attendu"], "obtenu": d["obte
… [2917 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '331,420p' tools/n4_seed2.py", "description": "Read seed2 script lines 331-420"}`

  ```
"hyperparametres": {"pas": N_PAS, "lot": LOT, "lr": LR, "terminateur": True,
                            "device": "cuda", "cuda_visible_devices": "1"},
        "corpus": {"chemin": str(CORPUS.relative_to(RACINE)),
                   "n": len(lire_jsonl(CORPUS)), "sha256": sha256(CORPUS)},
        "init_q28": {"chemin": str(INIT_Q28.relative_to(RACINE)),
                     "sha256": sha256(INIT_Q28)},
        "preregistrement": {"chemin": "work/n4-seed2/preregistrement.md",
                            "sha256": prereg_sha256},
        "seed2": {"e80": e80, "e160": e160},
        "base_q28": {"e80": base_e80, "e160": base_e160},
        "controles": {
            "base_q28_e80": f"{base_e80['exact_n']}/{base_e80['n']}",
            "base_q28_ok": base_e80["n"] == N_E80 and base_e80["exact_n"] == 0,
            "fuite": fuite, "fuite_ok": fuite["occurrences_train"] == 0,
        },
        "comparaison_seed1": {
            "reference": ref1,
            "seed1_e80_exact_n": ref1["e80"]["exact_n"],
            "seed2_e80_exact_n": e80["exact_n"],
            "delta_seed2_moins_seed1": delta,
            "seed1_e160_exact_n": ref1["e160"]["exact_n"],
            "seed2_e160_exact_n"
… [3137 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '421,530p' tools/n4_seed2.py", "description": "Read seed2 script lines 421-530"}`

  ```
`work/n4-seed2/eval_seed2.json`, `work/n4-seed2/eval_base.json`,
  `reports/rapport-n4-14-seed2.md`, `reports/resultats-n4-14-seed2.json`.
- Modifiés : aucun. Commit : aucun.

## 3. Mesure
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_seed2.py --etape tout
```
- E80 : seed=2 {e80['exact']} ({e80['exact_pct']:.2f} %) vs seed=1 {s1['seed1_e80_exact_n']}/80
  ({s1['reference']['e80']['exact_pct']:.2f} %) ; delta {s1['delta_seed2_moins_seed1']:+d}.
- E160 (indicatif) : seed=2 {e160['exact']} ({e160['exact_pct']:.2f} %) vs seed=1
  {s1['seed1_e160_exact_n']}/{s1['reference']['e160']['n']}.
- Préfixe E80 seed=2 : {e80['prefixe']} ({e80['prefixe_pct']:.2f} %).

| Règle | Exact E80 seed=2 | % |
|---|---|---|
{par_regle}

Échecs E80 seed=2 :
{echecs}

## 4. Contrôles négatifs
- Base q28 non entraînée sur E80 : **{c['base_q28_e80']}** (attendu 0/80) — ok={c['base_q28_ok']}.
- Fuite mots tenus dans le train : **{c['fuite']['occurrences_train']}** occurrence(s)
  (sous-chaîne insensible à la casse, {c['fuite']['n_paires']} paires) — ok={c['fuite_ok']}.
- Comparaison seed=1 : 78/80 (97,50 %), positif N4.13 ; seed=2 ci-dessus.

## 5. Ce qui pourrait rendre faux
- Instabilité d'optimis
… [2674 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des fichiers existants seed1/seed2 et du GPU

- **bash** `{"command": "ls -la work/n4-seed2/ 2>/dev/null; echo ---; ls reports/*n4-13* reports/*n4-14* reports/*n4-15* 2>/dev/null; echo ---; grep -n 'add_argument\\|def ' work/n4-sft-142m/eval_split.py; echo ---; CUDA_VISIBLE_DEVICES=1 nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --f … [136 caractères tronqués]`

  ```
total 554580
drwxr-xr-x. 1 stephane stephane       220 18 déc 11:57 .
drwxr-xr-x. 1 stephane stephane      8354 18 déc 11:55 ..
-rw-r--r--. 1 stephane stephane     42106 18 déc 11:57 eval_base.json
-rw-r--r--. 1 stephane stephane       597 18 déc 11:57 eval_base.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 11:56 eval_seed2.json
-rw-r--r--. 1 stephane stephane       608 18 déc 11:56 eval_seed2.log
-rw-r--r--. 1 stephane stephane      1818 18 déc 11:55 preregistrement.md
-rw-r--r--. 1 stephane stephane 567784779 18 déc 11:56 q28-seed2.pt
-rw-r--r--. 1 stephane stephane       298 18 déc 11:56 train.log
-rw-r--r--. 1 stephane stephane       887 18 déc 11:56 train_meta.json
---
reports/rapport-n4-13-diacritiques.md
reports/rapport-n4-14-seed2.md
reports/resultats-n4-13-diacritiques.json
reports/resultats-n4-14-seed2.json
---
13:def generer(m, prompt, n=32):
22:def main():
24:    ap.add_argument("--modele", required=True)
25:    ap.add_argument("--device", default="cuda")
26:    ap.add_argument("--jeu", action="append", required=True)
27:    ap.add_argument("--sortie", required=True)
---
index, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, 1058 MiB, 16384 MiB, 2 %
… [2924 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des évaluations seed1/seed2 existantes et de la boucle SFT

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor p in [\"work/n4-diacritiques/eval_q28-diacritiques.json\",\"work/n4-seed2/eval_seed2.json\",\"work/n4-seed2/eval_base.json\",\"reports/resultats-n4-13-diacritiques.json\",\"reports/resultats-n4-14-seed2.json\"]:\n    d=json.load(open(p))\n    print(\"= … [396 caractères tronqués]`

  ```
== work/n4-diacritiques/eval_q28-diacritiques.json
keys: ['modele', 'parametres', 'jeux']
 jeu tenus_canonique keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 80 exact_n 78 False
 jeu tenus_deux_casses keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 160 exact_n 153 False
== work/n4-seed2/eval_seed2.json
keys: ['modele', 'parametres', 'jeux']
 jeu tenus_canonique keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 80 exact_n 73 False
 jeu tenus_deux_casses keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 160 exact_n 146 False
== work/n4-seed2/eval_base.json
keys: ['modele', 'parametres', 'jeux']
 jeu tenus_canonique keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 80 exact_n 0 False
 jeu tenus_deux_casses keys ['n', 'prefixe', 'exact', 'prefixe_n', 'exact_n', 'details'] n 160 exact_n 0 False
== reports/resultats-n4-13-diacritiques.json
keys: ['tache', 'ligne_roadmap', 'date_utc', 'pre_enregistrement', 'selection', 'corpus', 'dispositif', 'resultats', 'controles_negatifs', 'verdict', 'limites', 'tests', 'fichiers', 'sha256_fichiers']
{"tache": "N4.13 — mots accentués supplémentaires dans le 
… [1139 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/sft_natif.py | grep -n 'manual_seed\\|Random\\|range(1\\|exemple\\|q28\\|lr\\|LOT\\|N_PAS' ; echo ---; df -h . | tail -1; echo ---; sed -n '80,200p' tools/tests/test_n4_seed2.py", "description": "Check SFT loop seeds, disk, rest of tests"}`

  ```
23:def exemple(p, maxlen=128, terminateur=False):
38:    ap.add_argument("--lr", type=float, default=1e-4)
44:    torch.manual_seed(1)
48:    opt = torch.optim.AdamW(m.parameters(), lr=a.lr, weight_decay=0.0)
49:    data = paires(a.data); rng = random.Random(0)
50:    for pas in range(1, a.pas + 1):
51:        m.train(); ex = [exemple(rng.choice(data), terminateur=a.terminateur) for _ in range(a.lot)]
---
/dev/mapper/system-root   11T  9,2T  1,7T  85% /home/stephane/Data13TB
---
    elif isinstance(x, dict):
        for v in x.values():
            _fini(v)
    elif isinstance(x, list):
        for v in x:
            _fini(v)


def test_rapport_json_strict_si_present():
    if not RAPPORT_JSON.exists():
        pytest.skip("rapport N4.14 pas encore produit")
    d = json.loads(RAPPORT_JSON.read_text(encoding="utf-8"))
    _fini(d)
    assert d["tache"] == "N4.14" and d["seed"]["torch_manual_seed"] == 2
    assert d["controles"]["base_q28_ok"] is True and d["controles"]["fuite_ok"] is True
    assert d["verdict"]["critere"].startswith("exact(E80) seed=2 >= 64/80")
    assert d["comparaison_seed1"]["seed1_e80_exact_n"] == 78
    assert "limites" in d and d["commit"] == "aucun"
    a
… [44 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du dispositif N4.13 et des helpers d'évaluation

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/resultats-n4-13-diacritiques.json'))\nprint(json.dumps(d['dispositif'], ensure_ascii=False, indent=1)[:1200])\nprint('verdict:', json.dumps(d['verdict'], ensure_ascii=False)[:400])\nPY\necho ---\nls work/n4-diacritiques/manifeste. … [281 caractères tronqués]`

  ```
{
 "init": {
  "chemin": "work/nuit-26-11/q28.pt",
  "sha256": "eb9606b1e51b8446f5bd24498437ae9c0d17595182d0c34883a1b720ec5ec52e"
 },
 "hyperparametres": {
  "pas": 800,
  "lot": 4,
  "lr": 0.0001,
  "terminateur": true,
  "device": "cuda",
  "cuda_visible_devices": "1"
 },
 "commande_entrainement": [
  "/home/stephane/gpu-env/bin/python",
  "tools/sft_natif.py",
  "--init",
  "work/nuit-26-11/q28.pt",
  "--data",
  "work/n4-diacritiques/corpus_train_augmente.jsonl",
  "--pas",
  "800",
  "--lot",
  "4",
  "--lr",
  "0.0001",
  "--device",
  "cuda",
  "--terminateur",
  "--sortie",
  "work/n4-diacritiques/q28-diacritiques.pt"
 ],
 "cuda_visible_devices": "1",
 "evaluation": "work/n4-sft-142m/eval_split.py, greedy 32 octets, arrêt sur \\n, device cuda",
 "eval_e80": {
  "chemin": "work/n4-couverture/eval_tenus_canonique.jsonl",
  "sha256": "854e7b4bfcb7205c9a77d9b8b668319124c3bc5ea3d9f98df6d9427c12a126cb",
  "n": 80
 },
 "eval_e160": {
  "chemin": "work/n4-couverture/eval_tenus_deux_casses.jsonl",
  "sha256": "06ed30c09eda3f2717b7e4d9b60c5328dc898b9259841ef9b124ea1e8f889d1f",
  "n": 160
 },
 "reference_n4_11": {
  "exact_n": 73,
  "n": 80,
  "exact_pct": 91.25
 }
}
verdict: {"code":
… [3251 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création de l'orchestrateur multi-seed par blocs

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "content": "#!/usr/bin/env python3\n\"\"\"n4_multiseed.py — N4.15 : stabilité multi-seed (seeds 1..5) de N4.13/N4.14.\n\nGénéralise tools/n4_seed2.py avec un seed paramétrable (sans modifier\ntools/sft_natif.py ni … [3844 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "def python_gpu() -> str:\n    candidat = pathlib.Path.home() / \"gpu-env\" / \"bin\" / \"python\"\n    return str(candidat) if candidat.exists() else sys.executable", "new_string": "def python_gpu() … [4429 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "        \"min\": min(valeurs),\n        \"max\": max(valeurs),\n    }", "new_string": "        \"min\": min(valeurs),\n        \"max\": max(valeurs),\n    }\n\n\ndef rel(chemin: pathlib.Path) -> str … [3979 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    ecrire_json_strict(info, seed_dir / \"train_meta.json\")\n    return info", "new_string": "    ecrire_json_strict(info, seed_dir / \"train_meta.json\")\n    return info\n\n\nJEUX = [(\"tenus_can … [3588 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "        \"par_regle\": {r: par_regle[r] for r in g.LIBELLES if r in par_regle},\n        \"echecs\": echecs,\n    }", "new_string": "        \"par_regle\": {r: par_regle[r] for r in g.LIBELLES if r  … [6564 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "def controle_bool(x) -> bool:\n    return bool(x)", "new_string": "def controle_bool(x) -> bool:\n    return bool(x)\n\n\ndef comparer_modeles(chemin_a: pathlib.Path, chemin_b: pathlib.Path) -> dict … [2791 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    ecrire_json_strict(info, sortie_dir / \"determinisme\" / \"rejeu.json\")\n    return info", "new_string": "    ecrire_json_strict(info, sortie_dir / \"determinisme\" / \"rejeu.json\")\n    retur … [4002 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de l'agrégation, de la fiche verdict et du rapport

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    synthese[\"ligne_en_cours\"] = ligne_en_cours(synthese)\n    synthese[\"commit\"] = \"aucun\"\n    synthese[\"blocage\"] = \"aucun\"\n    return synthese", "new_string": "    synthese[\"ligne_en … [3272 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    return {\n        \"seeds\": \"\\n\".join(lignes_seeds),\n        \"agregat\": \"\\n\".join(lignes_agregat),\n        \"regles\": \"\\n\".join(lignes_regles),\n        \"echecs\": \"\\n\".join(e … [5487 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    base160 = c[\"base_q28_e160\"]\n    fuite = c[\"fuite\"]\n    return f\"\"\"# N4.15", "new_string": "    base160 = c[\"base_q28_e160\"]\n    fuite = c[\"fuite\"]\n    fait = (\n        f\"Verdic … [410 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "## 1. Fait\n{N}", "new_string": "## 1. Fait\n{fait}"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "## 10. Blocage\nAucun.\n\"\"\".replace(\"{N}\", f\"Verdict `{v['code']}` — {v['libelle']}. Moyenne E80 = {e80n['moyenne']:.2f}/80, écart-type = {e80n['ecart_type_echantillon']:.2f}, min {e80n['min'] … [224 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "## 10. Blocage\nAucun.\n\"\"\"", "new_string": "## 10. Blocage\nAucun.\n\"\"\"\n\n\ndef ecrire_rapports(sortie_dir: pathlib.Path, synthese: dict) -> dict:\n    ecrire_json_strict(synthese, RAPPORT_J … [3487 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification syntaxe et logique sans GPU, puis pré-enregistrement

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "    env = os.environ.copy()\n    env[\"CUDA_VISIBLE_DEVICES\"] = \"1\"\n    env[\"PYTHONPATH\"] = str(RACINE) + (", "new_string": "    env = os.environ.copy()\n    env[\"CUDA_VISIBLE_DEVICES\"] = \" … [94 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 ~/gpu-env/bin/python - <<'PY'\nimport pathlib, tempfile, json, math, sys\nsys.path.insert(0, '.')\nfrom tools import n4_multiseed as m\nfrom tools import n4_seed2 as s2\n# encoding identical\np={\"q\":\"Répète : désert\",\"r\":\"désert\"}\nassert m.exemple(p)== … [2073 caractères tronqués]`

  ```
---
814 tools/n4_multiseed.py
---
{"chemin": "work/n4-multiseed/preregistrement.md", "sha256": "2f718c958c78686b9b0e0772fa0ac52100f8b3b08720eb7cc75166921b9d8f69", "ecrit_utc": "2026-12-18 17:16:17 UTC"}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 20, in <module>
AssertionError
  ```

### 🤖 Assistant

⏵ Validation unitaire corrigée puis lancement des entraînements seeds 3–5

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 ~/gpu-env/bin/python - <<'PY'\nimport pathlib, tempfile, sys\nsys.path.insert(0, '.')\nfrom tools import n4_multiseed as m\nfrom tools import n4_seed2 as s2\np={\"q\":\"Répète : désert\",\"r\":\"désert\"}\nassert m.exemple(p)==s2.exemple(p, terminateur=True)\ns … [1472 caractères tronqués]`

  ```
OK tests unitaires de base
# N4.15 — Pré-enregistrement : stabilité multi-seed (5 seeds) de N4.13/N4.14

**Horodatage d'écriture (UTC)** : 2026-12-18 17:16:15 UTC — rédigé avant l'entraînement des seeds 3, 4, 5.

## Question et dispositif gelé
- Seeds 1..5 : seeds 1 (N4.13) et 2 (N4.14) réutilisés depuis leurs évaluations existantes ; seeds 3, 4, 5 entraînés ici par `tools/n4_multiseed.py`, boucle copiée de `tools/sft_natif.py` (sha256 `7ca167dd90fc3f93d6f185c248b0b07a7ca662ab08d8ce673f4837becc647473`) et `tools/n4_seed2.py` (sha256 `1687b19d99b87f19c9fdd91c3a5d8d375beb03783ab4e0af62b8bc46a24c5b83`).
- Corpus : `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires), sha256 `77c9a94dfd82ad4b751ed4e093d9e28c1ac49cdf0d8e304a7872c713b451ecea`.
- Initialisation : `work/nuit-26-11/q28.pt`, sha256 `eb9606b1e51b8446f5bd24498437ae9c0d17595182d0c34883a1b720ec5ec52e`.
- Hyperparamètres : 800 pas, lot 4, lr 0.0001, terminateur `\n`, device cuda (GPU 1 : `CUDA_VISIBLE_DEVICES=1`).
- Aléa : seed=3,4,5 via `torch.manual_seed(s)` et `random.Random(s)` (seed 1 = torch 1 / random 0, seed 2 = 2 / 2, réutilisés tels quels).
- Évaluation : `work/n4-sft-142m/eval_split.py`, greedy 32 octets, a
… [1544 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de l'entraînement, l'évaluation et du rejeu déterministe en arrière-plan

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log", "description": "Run full N4.15 multi-seed pipeline on GPU 1", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet", "run_in_backgr … [12 caractères tronqués]`

  ```
started background job bash-2817
  ```

### 🤖 Assistant

⏵ Écriture des tests légers Pytest pendant l'exécution GPU

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests légers de N4.15 : `tools/n4_multiseed.py` (sans GPU ni entraînement).\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport math\nimport pathli … [4727 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py", "old_string": "    r = agg[\"par_regle\"][\"tenus_canonique\"][\"regle_a\"]\n    assert r[\"exact_n_par_seed\"] == [78, 73, 70, 68, 75]\n    assert r[\"exact_n\"][\"moyenne\"] == pytest.approx(72.8)", " … [3807 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Suivi de l'exécution GPU en arrière-plan

- **job_output** `{"job_id": "bash-2817", "wait": false}`

  ```
{"chemin": "work/n4-multiseed/preregistrement.md", "sha256": "2f718c958c78686b9b0e0772fa0ac52100f8b3b08720eb7cc75166921b9d8f69", "ecrit_utc": "2026-12-18 17:16:37 UTC"}
[seed 3] pas 100 · perte 0.0268
[seed 3] pas 200 · perte 0.0268
[seed 3] pas 300 · perte 0.0091
[seed 3] pas 400 · perte 0.0077
[status: running]
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 ~/gpu-env/bin/python -m pytest -q tools/tests/test_n4_multiseed.py 2>&1 | tail -20; echo ---; ls -la work/n4-multiseed/ work/n4-multiseed/seed3 2>/dev/null | head -30", "description": "Run lightweight tests and check work directory", "workdir": "/home/stephane/ … [34 caractères tronqués]`

  ```
/home/stephane/gpu-env/bin/python: No module named pytest
---
work/n4-multiseed/:
total 8
drwxr-xr-x. 1 stephane stephane   70 18 déc 12:16 .
drwxr-xr-x. 1 stephane stephane 8404 18 déc 12:16 ..
-rw-r--r--. 1 stephane stephane 2780 18 déc 12:16 preregistrement.md
-rw-r--r--. 1 stephane stephane  301 18 déc 12:17 run-tout.log
drwxr-xr-x. 1 stephane stephane   18 18 déc 12:16 seed3

work/n4-multiseed/seed3:
total 4
drwxr-xr-x. 1 stephane stephane  18 18 déc 12:16 .
drwxr-xr-x. 1 stephane stephane  70 18 déc 12:16 ..
-rw-r--r--. 1 stephane stephane 174 18 déc 12:17 train.log
  ```

### 🤖 Assistant

⏵ Tests locaux avec pytest système et contrôle du pré-enregistrement

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tools/tests/test_n4_multiseed.py 2>&1 | tail -20; echo ---; which python3; python3 -m pytest --version 2>&1 | head -2", "description": "Run tests with system Python pytest", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
"n": seeds_data[clefs[0]][jeu]["n"],
                "exact_n": statistiques(exact_n),
                "exact_pct": statistiques(pct),
            }
        par_regle: dict[str, dict] = {"tenus_canonique": {}, "tenus_deux_casses": {}}
        for jeu_long, jeu_court in [("tenus_canonique", "e80"), ("tenus_deux_casses", "e160")]:
            regles = list(seeds_data[clefs[0]][jeu_court]["par_regle"].keys())
            for regle in regles:
                ns = [seeds_data[c][jeu_court]["par_regle"].get(regle, {"exact_n": 0})["exact_n"]
                      for c in clefs]
>               pcts = [seeds_data[c][jeu_court]["par_regle"].get(regle, {"exact_pct": 0.0})["exact_pct"]
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                        for c in clefs]
E               KeyError: 'exact_pct'

tools/n4_multiseed.py:386: KeyError
=========================== short test summary info ============================
FAILED tools/tests/test_n4_multiseed.py::test_preregistre_une_fois_et_contient_critere
FAILED tools/tests/test_n4_multiseed.py::test_agregation_par_seed_et_par_regle
2 failed, 5 passed, 2 skipped in 1.86s
---
/usr
… [25 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'agrégateur et d'un test, puis relance des tests

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "            ns = [seeds_data[c][jeu_court][\"par_regle\"].get(regle, {\"exact_n\": 0})[\"exact_n\"]\n                  for c in clefs]\n            pcts = [seeds_data[c][jeu_court][\"par_regle\"].ge … [468 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py", "old_string": "    for attendu in [\"64/80\", \"NEGATIF_N4_15_SEED_SOUS_64\", \"moyenne\",\n                    \"écart-type\", \"pas de nouveau seuil\", \"0/80\", \"fuite\",\n                    \"Déte … [389 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance des tests et suivi de l'entraînement

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tools/tests/test_n4_multiseed.py 2>&1 | tail -10", "description": "Rerun lightweight tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
>           assert attendu in texte.lower(), attendu
E           AssertionError: NEGATIF_N4_15_SEED_SOUS_64
E           assert 'NEGATIF_N4_15_SEED_SOUS_64' in "# n4.15 — pré-enregistrement : stabilité multi-seed (5 seeds) de n4.13/n4.14\n\n**horodatage d'écriture (utc)** : 202...±1,25 point) ; e160 indicatif.\n- seeds 1 et 2 réutilisés depuis des évaluations antérieures (non ré-exécutées ici).\n"
E            +  where "# n4.15 — pré-enregistrement : stabilité multi-seed (5 seeds) de n4.13/n4.14\n\n**horodatage d'écriture (utc)** : 202...±1,25 point) ; e160 indicatif.\n- seeds 1 et 2 réutilisés depuis des évaluations antérieures (non ré-exécutées ici).\n" = <built-in method lower of str object at 0x55afb737f770>()
E            +    where <built-in method lower of str object at 0x55afb737f770> = "# N4.15 — Pré-enregistrement : stabilité multi-seed (5 seeds) de N4.13/N4.14\n\n**Horodatage d'écriture (UTC)** : 202...±1,25 point) ; E160 indicatif.\n- Seeds 1 et 2 réutilisés depuis des évaluations antérieures (non ré-exécutées ici).\n".lower

tools/tests/test_n4_multiseed.py:47: AssertionError
=========================== short test summary info ============================
FAILED tools/t
… [111 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-2817", "wait": false}`

  ```
[seed 3] pas 500 · perte 0.0021
[seed 3] pas 600 · perte 0.0080
[seed 3] pas 700 · perte 0.0098
[seed 3] pas 800 · perte 0.0011
{"seed": 3, "sortie": "work/n4-multiseed/seed3/q28-seed3.pt", "sha256": "f8794bc288cf4c48cd4a8379fd237e1268509e1358a51d5f34c6ba1de51a4b02"}
[status: running]
  ```

### 🤖 Assistant

⏵ Correction du test de pré-enregistrement et vérification

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py", "old_string": "        assert attendu in texte.lower(), attendu", "new_string": "        assert attendu.lower() in texte.lower(), attendu"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_multiseed.py has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tools/tests/test_n4_multiseed.py 2>&1 | tail -6", "description": "Rerun lightweight tests after fix", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
.......ss                                                                [100%]
7 passed, 2 skipped in 1.80s
  ```

### 🤖 Assistant

⏵ Attente de la fin des entraînements et évaluations des seeds 3–5

- **job_output** `{"job_id": "bash-2817", "wait": true, "timeout_ms": 180000}`

  ```
[seed 4] pas 100 · perte 0.0368
[seed 4] pas 200 · perte 0.0466
[seed 4] pas 300 · perte 0.0388
[seed 4] pas 400 · perte 0.0093
[seed 4] pas 500 · perte 0.0040
[seed 4] pas 600 · perte 0.0011
[seed 4] pas 700 · perte 0.0098
[seed 4] pas 800 · perte 0.0010
{"seed": 4, "sortie": "work/n4-multiseed/seed4/q28-seed4.pt", "sha256": "7b561cb7f094a56e27eebe92e2d46f726cbed9da63a765f3f78ab2688285f71a"}
[seed 5] pas 100 · perte 0.0118
[seed 5] pas 200 · perte 0.0541
[seed 5] pas 300 · perte 0.0174
[seed 5] pas 400 · perte 0.0054
[seed 5] pas 500 · perte 0.2859
[seed 5] pas 600 · perte 0.0147
[seed 5] pas 700 · perte 0.0391
[seed 5] pas 800 · perte 0.0189
{"seed": 5, "sortie": "work/n4-multiseed/seed5/q28-seed5.pt", "sha256": "a4186a8f051874d42286fab847422abab0af0db07b93e684ec9d291191e972a8"}
{"seed": 3, "e80": "72/80", "e160": "144/160"}
{"seed": 4, "e80": "77/80", "e160": "148/160"}
{"seed": 5, "e80": "75/80", "e160": "142/160"}
[seed 3] pas 100 · perte 0.0268
[seed 3] pas 200 · perte 0.0268
[status: running]
  ```

### 🤖 Assistant

⏵ Attente du rejeu déterministe et de la génération du rapport

- **job_output** `{"job_id": "bash-2817", "wait": true, "timeout_ms": 180000}`

  ```
[seed 3] pas 300 · perte 0.0091
[seed 3] pas 400 · perte 0.0077
[seed 3] pas 500 · perte 0.0021
[seed 3] pas 600 · perte 0.0080
[seed 3] pas 700 · perte 0.0098
[seed 3] pas 800 · perte 0.0011
{"determinisme_ok": true, "etats_identiques": true, "eval_identique": true}
{"verdict": {"code": "POSITIF_N4_15_MULTISEED_5SEEDS", "positif": true, "negatif_nomme": null, "libelle": "POSITIF_N4_15_MULTISEED_5SEEDS : 5 seeds >= 64/80, moyenne E80 75.00/80 (ecart-type 2.55)", "critere": "rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_15_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict", "exact_n_e80_par_seed": {"1": 78, "2": 73, "3": 72, "4": 77, "5": 75}, "moyenne_e80": 75.0, "ecart_type_e80": 2.54951, "seuil_exact_n": 64, "n_e80": 80, "seeds_sous_seuil": [], "base_exact_n": 0, "base_n": 80, "fuite_occurrences": 0, "determinisme_ok": true, "json_strict_ok": true}, "ligne_en_cours": "N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; l
… [95 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation finale des rapports, tests et absence de modifications existantes

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py 2>&1 | tail -8; echo ---; head -12 reports/rapport-n4-15-multiseed.md; echo ---; git status --short; echo ---; ls -la .pytest_cache 2>/dev/null | head -3", "description": "Run tests, insp … [96 caractères tronqués]`

  ```
assert attendu in entete, attendu
>       assert "moyenne" in entete and "écart-type" in entete
E       assert ('moyenne' in "# n4.15 — stabilité multi-seed (5 seeds) de n4.13/n4.14\n\n**fiche verdict**\n- **chiffre** : exact(e80) = **75.00/80...timisation, e80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres.\n\n## 1. fait")

tools/tests/test_n4_multiseed.py:177: AssertionError
=========================== short test summary info ============================
FAILED tools/tests/test_n4_multiseed.py::test_rapport_md_fiche_verdict_si_present
1 failed, 8 passed in 1.72s
---
# N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14

**Fiche verdict**
- **Chiffre** : exact(E80) = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160 ; verdict `POSITIF_N4_15_MULTISEED_5SEEDS`.
- **Mesure** : seeds 1 (N4.13) et 2 (N4.14) réutilisés ; seeds 3, 4, 5 entraînés et évalués ici ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires), init `w
… [2037 caractères tronqués]
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nimport json, pathlib, statistics\np=pathlib.Path('reports/resultats-n4-15-multiseed.json')\nraw=p.read_text(encoding='utf-8')\nd=json.loads(raw, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))\nprint('tache',d['tache'],'verdict' … [1393 caractères tronqués]`

  ```
tache N4.15 verdict POSITIF_N4_15_MULTISEED_5SEEDS
seed 1 e80 78/80 97.5 e160 153/160 95.62 rng 1 0
seed 2 e80 73/80 91.25 e160 146/160 91.25 rng 2 2
seed 3 e80 72/80 90.0 e160 144/160 90.0 rng 3 3
seed 4 e80 77/80 96.25 e160 148/160 92.5 rng 4 4
seed 5 e80 75/80 93.75 e160 142/160 88.75 rng 5 5
e80 mean 75.0 std_s 2.54951 std_p 2.280351 minmax 72 78 pctmean 93.75
e160 mean 146.6 std_s 4.219005 std_p 3.773592 minmax 142 153 pctmean 91.624
controles base 0/80 0/160 ok True
fuite 0 ok True
determinisme True {'sha256_identiques': True, 'memes_cles': True, 'cles_differentes': [], 'n_cles_differentes': 0, 'etats_identiques': True} {'tenus_canonique': {'exact_n_principal': 72, 'exact_n_rejeu': 72, 'prefixe_n_principal': 73, 'prefixe_n_rejeu': 73, 'details_identiques': True}, 'tenus_deux_casses': {'exact_n_principal': 144, 'exact_n_rejeu': 144, 'prefixe_n_principal': 145, 'prefixe_n_rejeu': 145, 'details_identiques': True}}
json strict ok True commit aucun blocage aucun
ligne words 38
par regle e80:
  repete 9.8 9 10 [10, 9, 10, 10, 10]
  maj 9.0 9 9 [9, 9, 9, 9, 9]
  min 8.6 8 9 [9, 9, 8, 9, 8]
  deux 9.4 9 10 [10, 9, 9, 10, 9]
  parentheses 9.8 9 10 [10, 10, 9, 10, 10]
  guillemets 9.6 
… [101 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement de la fiche (mot « moyenne ») et régénération du rapport

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py", "old_string": "- **Chiffre** : exact(E80) = **{e80n['moyenne']:.2f}/80** ({e80p['moyenne']:.2f} %), écart-type (échantillon) {e80n['ecart_type_echantillon']:.2f}, min {e80n['min']}/80, max {e80n['max']}/80 ; exact … [604 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_multiseed.py has been updated successfully.
  ```

- **bash** `{"command": "PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape rapport 2>&1 | tail -3; echo ---; PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py 2>&1 | tail -5; echo ---; sed -n '1,10p' reports/rapp … [381 caractères tronqués]`

  ```
{"verdict": {"code": "POSITIF_N4_15_MULTISEED_5SEEDS", "positif": true, "negatif_nomme": null, "libelle": "POSITIF_N4_15_MULTISEED_5SEEDS : 5 seeds >= 64/80, moyenne E80 75.00/80 (ecart-type 2.55)", "critere": "rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_15_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict", "exact_n_e80_par_seed": {"1": 78, "2": 73, "3": 72, "4": 77, "5": 75}, "moyenne_e80": 75.0, "ecart_type_e80": 2.54951, "seuil_exact_n": 64, "n_e80": 80, "seeds_sous_seuil": [], "base_exact_n": 0, "base_n": 80, "fuite_occurrences": 0, "determinisme_ok": true, "json_strict_ok": true}, "ligne_en_cours": "N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires."}
---
.........                                                                [100%]
9 passed in 1.70s
---
# N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14

**Fiche verdict**
- **Chiffre** : exact(E80
… [3438 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final du tableau par règle et de la cohérence du rapport

- **bash** `{"command": "sed -n '11,70p' reports/rapport-n4-15-multiseed.md; echo ---; PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nimport json\nd=json.load(open('reports/resultats-n4-15-multiseed.json'))\nfor r,x in d['agregat']['par_regle']['tenus_deux_casses'].items():\n    print(r, x['exact_n']['moyenne'], x … [178 caractères tronqués]`

  ```
Verdict `POSITIF_N4_15_MULTISEED_5SEEDS` — POSITIF_N4_15_MULTISEED_5SEEDS : 5 seeds >= 64/80, moyenne E80 75.00/80 (ecart-type 2.55). Moyenne E80 = 75.00/80, écart-type = 2.55, min 72/80, max 78/80 ; E160 moyenne = 146.60/160, écart-type = 4.22, min 142/160, max 153/160.

## 2. Fichiers
- Créés : `tools/n4_multiseed.py`, `tools/tests/test_n4_multiseed.py`, `work/n4-multiseed/` (pré-enregistrement, checkpoints seeds 3-5, logs, évaluations, rejeu déterministe), `reports/rapport-n4-15-multiseed.md`, `reports/resultats-n4-15-multiseed.json`.
- Modifiés : aucun. Commit : aucun (pas de `git add`).

## 3. Mesure
Commande :
```
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout
```
| Seed | RNG torch/random | E80 exact | E160 exact | Source |
|---|---|---|---|---|
| 1 | 1/0 | 78/80 (97.50 %) | 153/160 (95.62 %) | N4.13 (tools/sft_natif.py, évaluation existante) |
| 2 | 2/2 | 73/80 (91.25 %) | 146/160 (91.25 %) | N4.14 (tools/n4_seed2.py, évaluation existante) |
| 3 | 3/3 | 72/80 (90.00 %) | 144/160 (90.00 %) | N4.15 (tools/n4_multiseed.py, entraînement + évaluation) |
| 4 | 4/4 | 77/80 (96.25 %) | 148/160 (92.50 %) | N4.15 (tools/n4_multiseed.py, entraînement + 
… [4669 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N4.15 multi-seed terminé (GPU 1, aucun fichier existant modifié, aucun commit/git add).\n\nRÉSULTAT — 5 seeds (1/2 réutilisés N4.13/N4.14 ; 3/4/5 entraînés+évalués par tools/n4_multiseed.py) :\n- E80 exact par seed : 1=78/80, 2=73/80,  … [1900 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — 5 seeds E80 exact 78,73,72,77,75/80 → moyenne 75,00/80 (93,75 %), écart-type 2,55, min 72, max 78 ; E160 153,146,144,148,142/160 → moyenne 146,60/160 (91,62 %), écart-type 4,22, min 142, max 153 ; par règle E80 8,60/10 (min) à 9,80/10 (repete, parentheses) ; verdict POSITIF_N4_15_MULTISEED_5SEEDS, aucun seed < 64/80.
2. fichiers — tools/n4_multiseed.py, tools/tests/test_n4_multiseed.py, reports/rapport-n4-15-multiseed.md, reports/resultats-n4-15-multiseed.json, work/n4-multiseed/ (prereg, checkpoints/logs/evals seeds 3-5, determinisme/rejeu.json).
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; seeds 3-5 entraînés/évalués, rejeu seed 3 identique ; tests `python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py` → 9 passed.
4. contrôle négatif — base q28 0/80 (0/160), fuite 0 occurrence / 1264 paires, déterminisme seed 3 poids+sha256+sorties identiques, JSON strict ok ; échouent : aucun contrôle (tous valides, aucun seuil caché).
5. ce qui pourrait le rendre faux — 5 seeds seulement, seeds 1 (torch 1/random 0) et 2 (2/2) réutilisés d'évaluations antérieures, variance résiduelle d'optimisation, E80 80 paires (±1 exemple = ±1,25 pt), un seul corpus/hyperparamètres.
6. limites — non testé : autres seeds, autres couples pas/lot/lr, autres corpus, E80/E160 élargis, généralisation zéro-shot, oubli catastrophique, calibration, latence.
7. prochaine action — étendre la mesure à d'autres couples d'hyperparamètres et corpus élargi, consigner la variance inter-seed comme borne empirique (5 seeds, un corpus, E80 80 paires), sans nouveau seuil.
8. diff d'état — N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.
9. commit — aucun (pas de git add).
10. blocage — aucun.

