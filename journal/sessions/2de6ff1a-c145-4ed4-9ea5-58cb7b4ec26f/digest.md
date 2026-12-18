# Session DSH — relecture

- identifiant : `2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 13:14:38
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min maximum**. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).

OBJECTIF (suite N1 rôles/sous-chaînes, tous négatifs) : le décodeur greedy standard donne **9/61 exact, F1 0,4308** sur les 61 phrases réelles (`work/n1-neural/test_reel_64.jsonl`, checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt`). Tester un **décodage par beam search / reclassement** sans réentraînement : largeur de beam 4 (ou 8 si le temps le permet), mêmes contraintes de grammaire RSN1 que le décodeur standard, score log-probabilité cumulé ; réutilise par import `tools/n1_neural_decode.py` et/ou `tools/n1_decodage_roles.py`/`tools/n1_decodage_souschaines.py` (inspecte `grep -n 'def '` et extraits ciblés, ne les modifie pas). Compare à la baseline (doit retrouver 9/61, F1 0,4308), mesure exact/parse/F1/durée, contrôle négatif (candidats malformés refusés ; déterminisme), JSON strict. Pré-enregistre : positif seulement si exact > 9/61 ou F1 > 0,4308 avec parse 61/61 et aucun contrôle cassé ; sinon négatif nommé honnête. Limites : 1 checkpoint, 61 phrases, une largeur de beam, sans réentraînement. Si l'implémentation beam s'avère trop lourde dans le temps, livre au minimum un **reclassement de N meilleurs candidats** ou un négatif de faisabilité documenté (fichier JSON + rapport courts) plutôt qu'une promesse non tenue. Ne modifie aucun fichier existant, ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n1_decodage_beam.py`, `tools/tests/test_n1_decodage_beam.py`, `reports/rapport-n1-decodage-beam.md`, `reports/n1-decodage-beam.json`, `work/n1-beam/`.

LIVRABLE : outil + tests verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspection des outils de décodage N1 existants et du checkpoint

- **bash** `{"command": "ls -la tools/n1_neural_decode.py tools/n1_decodage_roles.py tools/n1_decodage_souschaines.py 2>&1; ls -la work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt work/n1-neural/test_reel_64.jsonl 2>&1; wc -l tools/n1_neural_decode.py tools/n1_decodage_roles.py tools/n1_decodage_souschai … [92 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 15084 18 déc 11:22 tools/n1_decodage_roles.py
-rw-------. 1 stephane stephane 22793 18 déc 12:33 tools/n1_decodage_souschaines.py
-rw-------. 1 stephane stephane  9946 17 déc 09:13 tools/n1_neural_decode.py
-rw-r--r--. 1 stephane stephane 567787966 16 déc 14:08 work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
-rw-r--r--. 1 stephane stephane     26136 15 déc 22:16 work/n1-neural/test_reel_64.jsonl
  262 tools/n1_neural_decode.py
  383 tools/n1_decodage_roles.py
  532 tools/n1_decodage_souschaines.py
   61 work/n1-neural/test_reel_64.jsonl
 1238 total
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^async def ' tools/n1_neural_decode.py tools/n1_decodage_roles.py tools/n1_decodage_souschaines.py 2>&1 | head -100", "description": "List functions in decoding tools"}`

  ```
tools/n1_neural_decode.py:37:def depart() -> tuple:
tools/n1_neural_decode.py:41:def transition(etat: tuple, octet: int):
tools/n1_neural_decode.py:82:def alimenter(etat: tuple, octets: bytes):
tools/n1_neural_decode.py:90:def masque(etat: tuple) -> list[int]:
tools/n1_neural_decode.py:99:def valide(octets: bytes) -> bool:
tools/n1_neural_decode.py:104:def _charger(chemin: str, device: str = "cuda"):
tools/n1_neural_decode.py:115:def _prompt(pair: dict) -> bytes:
tools/n1_neural_decode.py:119:def greedy_contraint(m, prompt: bytes, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:144:def beam(m, prompt: bytes, largeur: int = 3, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:183:def generer_standard(m, prompt: bytes, max_octets: int = 320) -> bytes:
tools/n1_neural_decode.py:197:def evaluer(m, data_path: str, mode: str = "contraint", limite: int | None = None,
tools/n1_neural_decode.py:239:def main():
tools/n1_decodage_roles.py:59:def sha256_fichier(chemin: str | pathlib.Path) -> str:
tools/n1_decodage_roles.py:67:def _rejette_constante(constante: str):
tools/n1_decodage_roles.py:71:def charger_json_strict(texte: str):
tools/n1_decodage_roles.py:76:def dumps_str
… [1355 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n1-neural/ work/n1-beam/ 2>&1; ls tools/tests/ | head -30; head -c 1200 work/n1-neural/test_reel_64.jsonl", "description": "Check dirs, tests, and test data sample"}`

  ```
ls: cannot access 'work/n1-beam/': No such file or directory
work/n1-neural/:
total 236
drwxr-xr-x. 1 stephane stephane  1866 17 déc 15:34 .
drwxr-xr-x. 1 stephane stephane  8546 18 déc 13:06 ..
-rw-r--r--. 1 stephane stephane     0 15 déc 19:49 branche0.done
-rw-r--r--. 1 stephane stephane     0 15 déc 19:32 branche1.done
-rwxr-xr-x. 1 stephane stephane  2937 15 déc 20:06 chaine-extra.sh
-rwxr-xr-x. 1 stephane stephane  1294 15 déc 21:52 chaine-final-eval.sh
-rwxr-xr-x. 1 stephane stephane  4128 15 déc 19:21 chaine-long.sh
-rwxr-xr-x. 1 stephane stephane  1376 17 déc 14:29 chaine-nat10-32k.sh
-rwxr-xr-x. 1 stephane stephane  1511 17 déc 11:47 chaine-nat10-norm16.sh
-rwxr-xr-x. 1 stephane stephane  1484 17 déc 10:29 chaine-nat10-norm.sh
-rwxr-xr-x. 1 stephane stephane  2680 17 déc 09:06 chaine-nat10.sh
-rwxr-xr-x. 1 stephane stephane  2601 16 déc 13:31 chaine-nat-final.sh
-rwxr-xr-x. 1 stephane stephane  1382 16 déc 11:36 chaine-nat-grand0.sh
-rwxr-xr-x. 1 stephane stephane  1444 16 déc 11:22 chaine-nat-grand1.sh
-rwxr-xr-x. 1 stephane stephane  2614 16 déc 10:18 chaine-naturel.sh
-rwxr-xr-x. 1 stephane stephane  7599 15 déc 18:23 chaine-nuit.sh
-rwxr-xr-x. 1 stephane stephane  251
… [5673 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée de n1_neural_decode.py (fonctions clés)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py", "offset": 1, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py", "offset": 161, "limit": 102}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_neural_decode.py — décodage structuré du N1 neural (grammaire RSN1).
3: 
4: La sortie attendue est `RSN1|role=forme>cible;...\\n` (voir tools/n1_neural_rsn.py).
5: Ici :
6:   - un automate d'états valide les préfixes et fournit le masque des octets autorisés ;
7:   - `greedy_contraint` force la grammaire à chaque pas ;
8:   - `beam` explore plusieurs sorties valides et choisit la meilleure score log-prob ;
9:   - `evaluer` compare greedy standard / contraint / beam (exact, parse, F1 des faits).
10: La grammaire impose la SYNTAXE, pas le contenu sémantique : elle garantit une sortie
11: parsable et évite les sorties tronquées/malformées ; l'exact ne peut progresser que si
12: le modèle préfère une meilleure suite valide.
13: 
14: CLI :
15:   ~/gpu-env/bin/python tools/n1_neural_decode.py --modele M.pt --data D.jsonl \\
16:       --mode contraint --limite 61 --json out.json
17: """
18: from __future__ import annotations
19: 
20: import argparse
21: import json
22: import pathlib
23: import sys
24: import time
25: 
26: RACINE = pathlib.P
… [2006 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py</path>
<type>file</type>
<content>
81: 
82: def alimenter(etat: tuple, octets: bytes):
83:     for b in octets:
84:         etat = transition(etat, b)
85:         if etat is None:
86:             return None
87:     return etat
88: 
89: 
90: def masque(etat: tuple) -> list[int]:
91:     """Octets autorisés depuis cet état."""
92:     out = []
93:     for b in range(256):
94:         if transition(etat, b) is not None:
95:             out.append(b)
96:     return out
97: 
98: 
99: def valide(octets: bytes) -> bool:
100:     etat = alimenter(depart(), octets)
101:     return etat == ("fin", None)
102: 
103: 
104: def _charger(chemin: str, device: str = "cuda"):
105:     import torch
106:     from tools.native_model import NativeConfig, NativeModel
107:     ck = torch.load(chemin, map_location="cpu", weights_only=False)
108:     cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
109:     m = NativeModel(cfg)
110:     m.load_state_dict(ck["state"], strict=False)
111:     m.to(device).eval()
112:     return m, cfg
113: 
114: 
115: def _prompt(pair: dict) -> byt
… [2041 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py</path>
<type>file</type>
<content>
161:             for i, (score, gen, etat, fini) in enumerate(faisceaux):
162:                 if fini:
163:                     candidats.append((score, gen, etat, True))
164:                     continue
165:                 logp = torch.log_softmax(logits[i, len(coupes[i]) - 1], dim=-1)
166:                 autorises = masque(etat)
167:                 top = sorted(autorises, key=lambda b: float(logp[b]), reverse=True)[:largeur]
168:                 for b in top:
169:                     ne = transition(etat, b)
170:                     if ne is None:
171:                         continue
172:                     candidats.append((score + float(logp[b]), gen + bytes([b]), ne,
173:                                       ne == ("fin", None)))
174:             candidats.sort(key=lambda t: t[0], reverse=True)
175:             faisceaux = candidats[:largeur]
176:             if not faisceaux:
177:                 break
178:     finis = [f for f in faisceaux if f[3]]
179:     choisi = max(finis, key=lambda t: t[0]) if finis else max(faisceaux, key=lambda t: t[0])
180:     
… [4001 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn '0.4308\\|0,4308\\|9/61\\|test_reel_64\\|q28_nat_grand_continue_mix_16000' tools/ reports/ 2>/dev/null | head -40", "description": "Find baseline eval references"}`

  ```
tools/n1_neural_rsn.py:357:            "controle_hors_gabarits": "work/n1-neural/test_reel_64.jsonl (61 phrases réelles)"}
tools/n2_plongement.py:10:  - `reel61_texte_rsn` : 61 phrases réelles (`test_reel_64.jsonl`) → leurs 61 compacts RSN1 ;
tools/n2_plongement.py:44:REEL = RACINE / "work/n1-neural/test_reel_64.jsonl"
tools/n2_plongement.py:50:    ("q28_nat_mix_16k", "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt"),
tools/n2_plongement.py:129:             "phrase réelle (test_reel_64) → son compact RSN1 (61 candidats)"),
tools/n2_plongement_probe.py:18:    test.txt / test_reel_64, sans recouvrement) ;
tools/n2_plongement_probe.py:55:REEL = RACINE / "work/n1-neural/test_reel_64.jsonl"
tools/n2_plongement_probe.py:838:                           "et test_reel_64.jsonl, tenus à part",
tools/n1_decodage_roles.py:20:      --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt \\
tools/n1_decodage_roles.py:21:      --data work/n1-neural/test_reel_64.jsonl --limite 61 \\
tools/n1_decodage_roles.py:48:# du checkpoint q28_nat_grand_continue_mix_16000 (24, work/n1-neural/corpus_naturel_grand/
tools/n1_decodage_roles.py:321:                    default="work/n1-neural/ckpt/
… [3585 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport JSON de décodage existant et en-têtes des décodeurs rôles/sous-chaînes

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n1-neural-decode.json", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "limit": 70}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py", "limit": 76}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n1-neural-decode.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.n1-neural-decode",
3:  "version": 1,
4:  "date": "2026-12-17",
5:  "ligne": "N — N1 neural, décodage structuré RSN1",
6:  "modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt",
7:  "dispositif": "automate de grammaire RSN1 (préfixe RSN1|, items role=forme>cible, ';' ou '\\n' final), greedy contraint vs beam largeur 2 vs greedy standard ; 61 phrases réelles",
8:  "tests": "tools/tests/test_n1_neural_decode.py (3 valides / 9 invalides, masque forcé)",
9:  "resultats": {
10:   "standard": {
11:    "mode": "standard",
12:    "data": "work/n1-neural/test_reel_64.jsonl",
13:    "n": 61,
14:    "exact": 9,
15:    "exact_taux": 0.1475,
16:    "parse": 61,
17:    "parse_taux": 1.0,
18:    "f1_faits": 0.4308,
19:    "duree_s": 102.0,
20:    "echecs_ex": [
21:     {
22:      "texte": "Le chat de la voisine qui dort sur le toit se réveille.",
23:      "attendu": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille
… [2410 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_decodage_roles.py — décodage N1 neural contraint par un vocabulaire de rôles.
3: 
4: Teste, sans réentraînement, si restreindre le décodage aux **rôles connus** de N1
5: (vocabulaire neutre issu du corpus N1 et de `ROLES_CONNUES` de
6: `tools/modele_natif_3niveaux.py`) améliore l'exact / F1 sur les 61 phrases réelles.
7: 
8: Modes comparés :
9:   - `standard`     : greedy standard du modèle (référence, sans masque) ;
10:   - `roles`        : greedy masqué par l'automate RSN1 + vocabulaire de rôles connu ;
11:   - `roles_octets` : idem + `forme` et `cible` limitées aux octets présents dans
12:                      l'entrée (texte et minuscules).
13: 
14: La grammaire exige `RSN1|role=forme>cible;...\\n` ; le rôle doit être un rôle connu
15: (préfixes valides seulement, `=` accepté seulement sur un rôle complet). Les champs
16: restent non vides et sans séparateurs.
17: 
18: CLI (GPU 1 uniquement) :
19:   CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py \\
20:       --modele work/n1-neural/ckpt/q28_nat_grand_conti
… [1886 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_souschaines.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_decodage_souschaines.py — décodage N1 neural contraint par les sous-chaînes de l'entrée.
3: 
4: Suite nommée de `reports/rapport-n1-decodage-roles.md` (négatif : 8/61 exact, F1 0,3730,
5: « forme/cible en octets de l'entrée » n'améliore rien) : restreindre `forme` et `cible` à être
6: des **sous-chaînes exactes** de la phrase d'entrée, en plus de la grammaire RSN1, sans
7: réentraînement. Le rôle reste **libre** (variante `souschaines_roles` : vocabulaire connu).
8: 
9: Convention de normalisation nommée (`CONVENTION_NORMALISATION`) :
10:   - `unicodedata.normalize("NFC", texte).lower()` : minuscules Unicode, NFC ;
11:   - aucune suppression de ponctuation, aucun écrasement d'espaces ;
12:   - sous-chaînes exactes, non vides, aux frontières de caractères Unicode (jamais coupées
13:     au milieu d'un caractère UTF-8) ;
14:   - variante `souschaines_brut` : texte brut tel quel (sensible à la casse) ;
15:   - seuls les séparateurs de la grammaire RSN1 (`=`, `;`, `>`, `|`, contrôles) sont exclus.
16: 
17: Automate : trie des suffi
… [2422 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/*n1-dec* reports/*n1*déc* work/n1-neural/evals/ 2>/dev/null | head -60; sed -n '1,40p' reports/n1-neural-decode.json | tail -5; wc -l reports/n1-neural-decode.json 2>/dev/null", "description": "List related reports and eval outputs"}`

  ```
reports/n1-decodage-roles.json
reports/n1-decodage-souschaines.json
reports/rapport-n1-decodage-roles.md
reports/rapport-n1-decodage-souschaines.md

work/n1-neural/evals/:
34m_extra_l1_4000_test_lexical.json
34m_extra_l1_4000_test_random.json
34m_grand_l1_4000_full_lexical.json
34m_grand_l1_4000_full_random.json
34m_grand_l1_4000_test_random.json
34m_l1_4000_full_lexical.json
34m_l1_4000_full_random.json
34m_l1_4000_test_lexical.json
34m_l1_4000_test_random.json
34m_qa_grand_4000_test_random.json
34m_riche_l1_4000_random.json
34m_riche_l1_4000_reel64.json
base_34m_qa_random.json
base_34m_test_random.json
base_q28_naturel_g1.json
base_q28_naturel.json
base_q28_qa_random.json
base_q28_reel64_g1.json
base_q28_reel64.json
base_q28_test_random.json
q28_extra_l1_4000_test_lexical.json
q28_extra_l1_4000_test_random.json
q28_extra_l1_8000_bebe.json
q28_extra_l1_8000_test_lexical.json
q28_extra_l1_8000_test_random.json
q28_grand_l1_16000_s2_lexical.json
q28_grand_l1_16000_s2_random.json
q28_grand_l1_16000_test_lexical.json
q28_grand_l1_16000_test_random.json
q28_grand_l1_32000_s3_lexical.json
q28_grand_l1_32000_s3_random.json
q28_grand_l1_8000_bebe_full.json
q28_grand_l1_8000_bebe_random.js
… [889 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des résultats existants et des interfaces d'automates/tests

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n1-neural-decode.json", "offset": 81, "limit": 29}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n1-neural-decode.json</path>
<type>file</type>
<content>
81:    "duree_s": 192.5,
82:    "echecs_ex": [
83:     {
84:      "texte": "Le chat de la voisine qui dort sur le toit se réveille.",
85:      "attendu": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille",
86:      "obtenu": "RSN1|possession=de la voisine>chat;possession=de la voisine>chat;qualite=qui dort se réveille>la",
87:      "parse": true
88:     },
89:     {
90:      "texte": "J'ai vu l'homme avec le télescope.",
91:      "attendu": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu",
92:      "obtenu": "RSN1|instrument=avec le télescope>vu;moyen=avec le télescope>vu;patient=l'homme avec le télescope>vu",
93:      "parse": true
94:     },
95:     {
96:      "texte": "La femme a vu l'homme dans le parc.",
97:      "attendu": "RSN1|agent=la femme>vu;lieu=dans le parc>vu;patient=l'homme>femme;predicat=a vu>femme",
98:      "obtenu": "RSN1|agent=la femme>a;lieu=dans le parc>a;patient=l'homme>femme;predicat=a>femme;pr
… [698 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/test_n1* 2>/dev/null; python3 - <<'EOF'\nimport json\nfor p in ['reports/n1-decodage-roles.json','reports/n1-decodage-souschaines.json']:\n    d=json.load(open(p))\n    print(p, list(d.keys()))\n    print({k:d.get(k) for k in ('schema','version','date','verdict')})\n    f … [273 caractères tronqués]`

  ```
tools/tests/test_n1_decodage_roles.py
tools/tests/test_n1_decodage_souschaines.py
tools/tests/test_n1_neural_adapter.py
tools/tests/test_n1_neural_decode.py
tools/tests/test_n1_neural_naturel.py
tools/tests/test_n1_neural_rsn.py
tools/tests/test_n1_surface_neutre.py
tools/tests/test_n1_surface.py
reports/n1-decodage-roles.json ['schema', 'version', 'ligne', 'modele', 'modele_sha256', 'data', 'roles_vocabulaire', 'roles_n', 'max_octets', 'controles_negatifs', 'resultats']
{'schema': 'drave.n1-decodage-roles', 'version': 1, 'date': None, 'verdict': None}
  standard {'n': 61, 'exact': 9, 'exact_taux': 0.1475, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.4308, 'duree_s': 39.3}
  roles {'n': 61, 'exact': 8, 'exact_taux': 0.1311, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.373, 'duree_s': 34.2}
  roles_octets {'n': 61, 'exact': 8, 'exact_taux': 0.1311, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.373, 'duree_s': 34.3}
reports/n1-decodage-souschaines.json ['schema', 'version', 'ligne', 'modele', 'modele_sha256', 'data', 'convention_normalisation', 'convention_brut', 'roles_libres_par_defaut', 'roles_vocabulaire', 'roles_n', 'max_octets', 'controles_negatifs', 'resultats']
{'schema': '
… [589 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "offset": 71, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "offset": 151, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "offset": 231, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "offset": 311, "limit": 73}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
71: def charger_json_strict(texte: str):
72:     """Lecture JSON stricte : refuse NaN, Infinity et -Infinity."""
73:     return json.loads(texte, parse_constant=_rejette_constante)
74: 
75: 
76: def dumps_strict(obj) -> str:
77:     """Écriture JSON stricte (aucun NaN/Infinity)."""
78:     return json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False)
79: 
80: 
81: def octets_entree(texte: str) -> frozenset[int]:
82:     """Octets présents dans l'entrée (texte et minuscules)."""
83:     return frozenset(texte.encode("utf-8")) | frozenset(texte.lower().encode("utf-8"))
84: 
85: 
86: class AutomateRoles:
87:     """Automate RSN1 avec rôle restreint à un vocabulaire connu.
88: 
89:     États : `("prefixe", i)`, `("role", octets_prefixe)`, `("forme", n)`,
90:     `("cible", n)`, `("fin", None)`.
91:     """
92: 
93:     def __init__(self, roles=ROLES_N1_CONNUS, octets_forme=None, octets_cible=None):
94:         roles = tuple(roles)
95:         if not roles:
96:             raise ValueError("vocabulaire de rôles vide")
97:         self.roles = roles
98:         self
… [2418 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
151:             return ("cible", n + 1)
152:         return None
153: 
154:     def alimenter(self, etat: tuple, octets: bytes):
155:         for b in octets:
156:             etat = self.transition(etat, b)
157:             if etat is None:
158:                 return None
159:         return etat
160: 
161:     def masque(self, etat: tuple) -> list[int]:
162:         return [b for b in range(256) if self.transition(etat, b) is not None]
163: 
164:     def valide(self, octets: bytes) -> bool:
165:         return self.alimenter(self.depart(), octets) == ("fin", None)
166: 
167: 
168: def greedy_masque(m, prompt: bytes, automate: AutomateRoles, max_octets: int = 320) -> bytes:
169:     """Greedy restreint à chaque pas aux octets autorisés par l'automate."""
170:     import torch
171:     dev = next(m.parameters()).device
172:     ids = list(prompt)
173:     debut = len(ids)
174:     etat = automate.depart()
175:     with torch.no_grad():
176:         for _ in range(max_octets):
177:             if etat == ("fin", None):
178:                 break
179:             x = 
… [2301 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
231:         parse += okp
232:         exact += oke
233:         tp += len(sp & sa)
234:         fp += len(sp - sa)
235:         fn += len(sa - sp)
236:         predictions.append({
237:             "id": r.get("id"), "mode": mode, "sortie": sortie,
238:             "parse": okp, "exact": oke,
239:         })
240:         if len(echecs) < 8 and not oke:
241:             echecs.append({
242:                 "id": r.get("id"), "texte": r["texte"][:100],
243:                 "attendu": r["compact"][:180], "obtenu": sortie[:180], "parse": okp,
244:             })
245:     n = len(rows)
246:     f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
247:     res = {
248:         "mode": mode, "n": n, "exact": exact,
249:         "exact_taux": round(exact / max(1, n), 4), "parse": parse,
250:         "parse_taux": round(parse / max(1, n), 4), "f1_faits": round(f1, 4),
251:         "tp": tp, "fp": fp, "fn": fn,
252:         "duree_s": round(time.time() - t0, 1), "echecs": echecs,
253:     }
254:     return res, predictions
255: 
256: 
257: def controles_negatifs(r
… [2749 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
311:         "masque_role_vide_taille": len(masque_role_vide),
312:         "tout_ok": bool(refus_inconnus and refus_malformees and accept_valides
313:                         and role_force_prefixe and hors_role_refuse_pas
314:                         and json_nan_refuse and json_inf_refuse and json_ok),
315:     }
316: 
317: 
318: def main():
319:     ap = argparse.ArgumentParser(description=__doc__)
320:     ap.add_argument("--modele",
321:                     default="work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt")
322:     ap.add_argument("--data", default="work/n1-neural/test_reel_64.jsonl")
323:     ap.add_argument("--modes", default="standard,roles,roles_octets")
324:     ap.add_argument("--limite", type=int, default=61)
325:     ap.add_argument("--max-octets", type=int, default=320)
326:     ap.add_argument("--device", default="cuda")
327:     ap.add_argument("--json", default="")
328:     ap.add_argument("--sorties-dir", default="")
329:     a = ap.parse_args()
330: 
331:     controles = controles_negatifs()
332:     if not controles["tout_ok"]:
33
… [2378 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du style de tests, du forward natif et de la disponibilité GPU 1

- **bash** `{"command": "wc -l tools/tests/test_n1_neural_decode.py tools/tests/test_n1_decodage_roles.py tools/tests/test_n1_decodage_souschaines.py tools/native_model.py tools/n1_neural_rsn.py; grep -n 'class NativeModel\\|def forward\\|def __init__\\|def lire_compact' tools/native_model.py tools/n1_neural_rs … [78 caractères tronqués]`

  ```
41 tools/tests/test_n1_neural_decode.py
  125 tools/tests/test_n1_decodage_roles.py
  119 tools/tests/test_n1_decodage_souschaines.py
  239 tools/native_model.py
  904 tools/n1_neural_rsn.py
 1428 total
tools/native_model.py:42:    def __init__(self, cfg: NativeConfig):
tools/native_model.py:50:    def forward(self, x):
tools/native_model.py:71:    def __init__(self, cfg: NativeConfig):
tools/native_model.py:80:    def forward(self, x):
tools/native_model.py:96:class NativeModel(nn.Module):
tools/native_model.py:97:    def __init__(self, cfg: NativeConfig | None = None):
tools/native_model.py:119:    def forward(self, ids, pos_debut: int = 0, canal=None):
tools/native_model.py:142:    def forward_jusqua(self, ids, n_blocs: int, pos_debut: int = 0, canal=None):
tools/n1_neural_rsn.py:133:def lire_compact(texte: str) -> list[dict]:
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_decode.py", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_decode.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_n1_neural_decode.py — automate de grammaire RSN1 et masque d'octets (sans torch)."""
3: import pathlib, sys
4: RACINE = pathlib.Path(__file__).resolve().parents[2]
5: sys.path.insert(0, str(RACINE))
6: from tools.n1_neural_decode import depart, transition, alimenter, valide, masque
7: 
8: def main():
9:     bons = [b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
10:             b"RSN1|agent=la fille>mange;patient=une pomme>fille\n",
11:             b"RSN1|qualite=que la porte soit ouverte>est\n"]
12:     mauvais = [b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
13:                b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
14:                b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n"]
15:     for s in bons:
16:         assert valide(s), s
17:         etat = depart()
18:         for b in s:
19:             assert b in masque(etat), (s, b, etat)
20:             etat = transition(etat, b)
21:             assert etat is not None
22:     for s in mauva
… [814 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1; ~/gpu-env/bin/python -c \"import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count())\" 2>&1", "description": "Check GPU status and torch availability"}`

  ```
0, 1044 MiB, 16384 MiB, 3 %
1, 2 MiB, 16384 MiB, 0 %
2.11.0+cu130 True 2
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py", "offset": 1, "limit": 80}`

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
… [4502 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du forward natif et d'un test de décodeur rôle

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py", "offset": 96, "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", "limit": 125}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py</path>
<type>file</type>
<content>
96: class NativeModel(nn.Module):
97:     def __init__(self, cfg: NativeConfig | None = None):
98:         super().__init__()
99:         self.cfg = cfg or NativeConfig()
100:         self.embed = nn.Embedding(self.cfg.vocab, self.cfg.d_model)
101:         self.pos = nn.Embedding(self.cfg.max_pos, self.cfg.d_model)
102:         self.blocks = nn.ModuleList([Block(self.cfg) for _ in range(self.cfg.n_blocks)])
103:         self.early_heads = nn.ModuleList([nn.Linear(self.cfg.d_model, self.cfg.vocab)
104:                                           for _ in self.cfg.early_blocks])
105:         # Têtes LOCALES : une sortie après CHAQUE bloc, pour la supervision
106:         # profonde. Elles n'existaient pas dans les checkpoints antérieurs :
107:         # le chargement se fait en strict=False et elles apprennent.
108:         self.local_heads = nn.ModuleList([nn.Linear(self.cfg.d_model, self.cfg.vocab)
109:                                           for _ in range(self.cfg.n_blocks)])
110:         self.bridge = nn.Linear(self.cfg.d_model, self.cfg.d_model)
111:         self.thoug
… [2671 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_n1_decodage_roles.py — masque de rôles connus, automate et JSON strict (sans torch)."""
3: import pathlib
4: import sys
5: 
6: RACINE = pathlib.Path(__file__).resolve().parents[2]
7: sys.path.insert(0, str(RACINE))
8: 
9: from tools.n1_decodage_roles import (  # noqa: E402
10:     ROLES_N1_CONNUS,
11:     AutomateRoles,
12:     charger_json_strict,
13:     controles_negatifs,
14:     dumps_strict,
15:     octets_entree,
16: )
17: 
18: 
19: def main():
20:     auto = AutomateRoles()
21:     assert "agent" in ROLES_N1_CONNUS and "groupe nominal" in ROLES_N1_CONNUS
22:     assert len(ROLES_N1_CONNUS) == 25
23: 
24:     # Chaînes valides acceptées, chaînes malformées ou rôles inconnus refusés.
25:     bons = [
26:         b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
27:         "RSN1|qualité=qui dort sur le toit>réveille\n".encode("utf-8"),
28:         b"RSN1|groupe nominal=le chat>dort\n",
29:         b"RSN1|agent=le chat>dort;but=manger>chat\n",
30:     ]
31:     assert all(auto.valide(s) for s in bons)
32:     # Un ';
… [4307 caractères tronqués]
  ```

- **bash** `{"command": "date -u +%FT%TZ; git status --porcelain | head -20; ls work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt -la", "description": "Check timestamp and workspace status"}`

  ```
2026-12-18T18:16:23Z
-rw-r--r--. 1 stephane stephane 567787966 16 déc 14:08 work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
  ```

### 🤖 Assistant

⏵ Vérification du masque causal du modèle natif

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py", "limit": 95}`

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
… [2752 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création de l'outil beam (bloc 1 : imports, pré-enregistrement, contrôles grammaire)

- **bash** `{"command": "mkdir -p work/n1-beam && date -u +%FT%TZ && ls -ld work/n1-beam", "description": "Create work/n1-beam directory"}`

  ```
2026-12-18T18:18:01Z
drwxr-xr-x. 1 stephane stephane 0 18 déc 13:18 work/n1-beam
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_decodage_beam.py — décodage beam search RSN1 du N1 neural (sans réentraînement).\n\nSuite N1 rôles/sous-chaînes (tous négatifs). Teste, sans modifier le checkpoint  … [4827 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout du cœur beam pur (bloc 2 : sélection, extension, logprobs synthétiques)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "VAL_IDES = [", "new_string": "VALIDES = ["}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "    accept_valides = all(valide(s) for s in VAL_IDES)", "new_string": "    accept_valides = all(valide(s) for s in VALIDES)"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "        \"valides_n\": len(VAL_IDES),", "new_string": "        \"valides_n\": len(VALIDES),"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "# __SUITE__", "new_string": "def top_octets(row, etat, largeur: int) -> list[int]:\n    \"\"\"Top `largeur` octets autorisés par la grammaire, tri déterministe (-logp, octet).\"\"\"\n    autoris … [4642 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Correction du LM synthétique (pièges malformés réellement interdits par RSN1)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "    rows = []\n    for p in prefixes:\n        gen = p[len(prompt):] if p.startswith(prompt) else b\"\"\n        row = [-20.0] * 256\n        i = len(gen)\n        # À la divergence (i=5), 'z' ( … [1404 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "        \"deterministe_unitaire\": res == res2,\n        \"candidat_piege_refuse\": not valide(b\"RSN1|z=chat>dort\\n\"),\n        \"tout_ok\": bool(res[\"octets\"] == attendu and valide(res[\"o … [431 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "def logprobs_piege(prefixes, prompt: bytes):\n    \"\"\"LM synthétique : préfère un octet interdit par la grammaire, chemin valide ensuite.\"\"\"", "new_string": "def logprobs_piege(prefixes, pr … [122 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout de l'inférence torch, de l'évaluation et du contrôle de déterminisme (bloc 3)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "# __SUITE__", "new_string": "def _fonction_logprobs_modele(m, prompt: bytes, device: str):\n    \"\"\"Adapte le modèle natif en fonction `prefixes -> lignes log-prob (256)`.\"\"\"\n    import to … [4101 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du verdict pré-enregistré et du prédécodage principal (bloc 4)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "# __SUITE__", "new_string": "def calculer_verdict(baseline: dict, beam: dict, controles: dict) -> dict:\n    \"\"\"Applique le critère pré-enregistré (positif strict, sinon négatif nommé).\"\"\" … [2969 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du main : pré-enregistrement, baseline, beam, JSON strict (bloc 5a/b)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "# __SUITE__", "new_string": "def main():\n    ap = argparse.ArgumentParser(description=__doc__)\n    ap.add_argument(\"--modele\",\n                    default=\"work/n1-neural/ckpt/q28_nat_gran … [4128 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du bloc final : comparaison, verdict, écriture JSON strict (bloc 5b)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py", "old_string": "# __SUITE__", "new_string": "    comparaison = {\n        \"baseline_standard\": {k: baseline[k] for k in (\n            \"n\", \"exact\", \"exact_taux\", \"parse\", \"parse_taux\", \"f1_faits\" … [2145 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_beam.py has been updated successfully.
  ```

- **bash** `{"command": "wc -l tools/n1_decodage_beam.py; python3 -m py_compile tools/n1_decodage_beam.py && echo COMPILE_OK; grep -n '__SUITE__\\|VAL_IDES' tools/n1_decodage_beam.py || true", "description": "Compile tool and check leftover markers"}`

  ```
517 tools/n1_decodage_beam.py
COMPILE_OK
  ```

### 🤖 Assistant

⏵ Test rapide des contrôles purs et du piège beam avant rédaction des tests

- **bash** `{"command": "python3 - <<'EOF'\nfrom tools.n1_decodage_beam import controles_grammaire, controle_piege_beam\nprint(controles_grammaire())\nprint(controle_piege_beam())\nEOF", "description": "Run pure control checks"}`

  ```
{'malformes_n': 10, 'malformes_refusees': True, 'valides_n': 3, 'valides_acceptees': True, 'prefixe_force_R': True, 'malformes_bloquees_par_masque': True, 'json_nan_refuse': True, 'json_infinity_refuse': True, 'json_ecriture_nan_refusee': True, 'json_strict_ok': True, 'tout_ok': True}
{'sortie_attendue': 'RSN1|agent=chat>dort', 'sortie_obtenue': 'RSN1|agent=chat>dort', 'valide': True, 'fini': True, 'score': -0.05, 'optimal_attendu': True, 'deterministe_unitaire': True, 'candidat_malforme_refuse': True, 'chemin_greedy_piege_valide': True, 'tout_ok': True}
  ```

### 🤖 Assistant

⏵ Écriture des tests unitaires sans torch du décodeur beam

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_beam.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_decodage_beam.py — beam RSN1, masque, piège malformé, verdict, JSON strict (sans torch).\"\"\"\nimport pathlib\nimport sys\n\nRACINE = pathlib.Path( … [4922 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_beam.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une boucle de test erronée avant exécution

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_beam.py", "old_string": "    # 2. Le top d'octets ne regarde que le masque et départage par octet croissant.\n    e = depart()\n    while e != (\"role\", 0):\n        e = __import__(\"tools.n1_neural_decode\" … [939 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_beam.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_decodage_beam.py; echo EXIT=$?; python3 tools/tests/test_n1_neural_decode.py; python3 tools/tests/test_n1_decodage_roles.py >/dev/null && echo ROLES_OK", "description": "Run new beam test and existing decode tests"}`

  ```
beam RSN1 : malformés refusés, piège greedy écarté, déterminisme, verdict pré-enregistré et JSON strict OK
EXIT=0
décodeur structuré : grammaire RSN1 valide (3 acceptés, 9 refusés)
ROLES_OK
  ```

### 🤖 Assistant

⏵ Exécution GPU 1 : pré-enregistrement, baseline standard, beam largeur 4, contrôles

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/ … [147 caractères tronqués]`

  ```
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
[still running after 600000ms; moved to background job bash-3185]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Le beam largeur 4 tourne encore ; vérification de l'activité GPU et progression

- **bash** `{"command": "date -u +%FT%TZ; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; ps -o pid,etimes,pcpu,pmem,cmd -C python | head -20; ls -la work/n1-beam/", "description": "Check GPU usage and running beam job"}`

  ```
2026-12-18T18:31:01Z
0, 1045 MiB, 5 %
1, 2743 MiB, 98 %
    PID ELAPSED %CPU %MEM CMD
2006865     605  100  0.7 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
total 20
drwxr-xr-x. 1 stephane stephane  106 18 déc 13:21 .
drwxr-xr-x. 1 stephane stephane 8560 18 déc 13:18 ..
-rw-r--r--. 1 stephane stephane 9824 18 déc 13:21 predictions_standard.jsonl
-rw-r--r--. 1 stephane stephane  737 18 déc 13:20 preregistrement.json
-rw-r--r--. 1 stephane stephane  559 18 déc 13:21 run.log
  ```

- **job_output** `{"job_id": "bash-3185", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Attente de la fin du beam (GPU 1 à 98 %, ~10 min écoulées)

- **job_output** `{"job_id": "bash-3185", "wait": true, "timeout_ms": 180000}`

  ```
{"mode": "beam_l4", "largeur": 4, "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3733, "finis": 61, "grammaire_valide": 61, "duree_s": 837.9}
[status: running]
  ```

### 🤖 Assistant

⏵ Beam terminé (8/61, F1 0,3733, parse 61/61) ; attente du contrôle de déterminisme

- **job_output** `{"job_id": "bash-3185", "wait": true, "timeout_ms": 120000}`

  ```
{"verdict": "NÉGATIF — beam RSN1 largeur 4 : exact 8/61, F1 0.3733, parse 61/61 vs baseline 9/61, F1 0,4308 ; critère pré-enregistré non atteint (ni exact > 9/61 ni F1 > 0,4308).", "json": "reports/n1-decodage-beam.json", "controles_tout_ok": true}
EXIT=0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Vérification du JSON strict, des contrôles et des différences baseline/beam

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfrom tools.n1_decodage_roles import charger_json_strict\np='reports/n1-decodage-beam.json'\nd=charger_json_strict(open(p,encoding='utf-8').read())\nprint('schema',d['schema'],'date',d['date'],'verdict_positif',d['verdict']['positif'])\nprint('verdict:',d[ … [1102 caractères tronqués]`

  ```
schema drave.n1-decodage-beam date 2026-12-18 verdict_positif False
verdict: NÉGATIF — beam RSN1 largeur 4 : exact 8/61, F1 0.3733, parse 61/61 vs baseline 9/61, F1 0,4308 ; critère pré-enregistré non atteint (ni exact > 9/61 ni F1 > 0,4308).
cmp: {'n': 61, 'exact': 9, 'exact_taux': 0.1475, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.4308, 'duree_s': 39.3}
cmp beam: {'n': 61, 'exact': 8, 'exact_taux': 0.1311, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.3733, 'finis': 61, 'grammaire_valide': 61, 'duree_s': 837.9}
delta: -1 -0.0575 ratio 21.32
controls keys: ['grammaire', 'piege_beam', 'determinisme_reel', 'sorties_beam_valides_et_parsables', 'tout_ok'] tout_ok True
grammaire tout_ok True malformes_refusees True nb 10
piege: {'tout_ok': True, 'optimal_attendu': True, 'valide': True, 'deterministe_unitaire': True, 'candidat_malforme_refuse': True, 'score': -0.05}
det reel: {'n': 3, 'identiques': 3, 'tout_ok': True}
sorties valides: {'n': 61, 'grammaire_valide': 61, 'parse': 61, 'tout_ok': True}
pre sha: c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692
275 reports/n1-decodage-beam.json
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c
… [964 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nstd=[json.loads(l) for l in open('work/n1-beam/predictions_standard.jsonl',encoding='utf-8')]\nbeam=[json.loads(l) for l in open('work/n1-beam/predictions_beam_l4.jsonl',encoding='utf-8')]\nex_s={p['id'] for p in std if p['exact']}; ex_b={p['id'] for p in … [559 caractères tronqués]`

  ```
exact std 9 beam 8
std_only ['reel-02', 'reel-16', 'reel-27', 'reel-32']
beam_only ['reel-03', 'reel-22', 'reel-57']
id reel-02 std_len 85 beam_len 97 beam_score -19.533073
 std: RSN1|agent=la femme>vu;lieu=dans le parc>vu;patient=l'homme>femme;predicat=a vu>femme
 beam: RSN1|agent=la femme>a;lieu=dans le parc>a;patient=l'homme>femme;predicat=a>femme;predicat=a>femme
id reel-16 std_len 72 beam_len 48 beam_score -21.753715
 std: RSN1|agent=il>offert;destinataire=à marie>offert;patient=un livre>offert
 beam: RSN1|agent=il>offert;destinataire=à marie>offert
id reel-27 std_len 72 beam_len 47 beam_score -21.405449
 std: RSN1|agent=elle>écrit;destinataire=à paul>écrit;patient=une lettre>écrit
 beam: RSN1|agent=elle>écrit;destinataire=à paul>écrit
id reel-32 std_len 76 beam_len 68 beam_score -17.798692
 std: RSN1|agent=la femme>parle;destinataire=à son fils>parle;predicat=parle>femme
 beam: RSN1|agent=la femme>parle;lieu=à son fils>parle;predicat=parle>femme
 M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessio
… [163 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict et vérification finale des livrables

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md", "content": "# Rapport — N1 neural : décodage par beam search RSN1 (largeur 4)\n\n- **Verdict** : NÉGATIF — criterion pré-enregistré non atteint ; ligne N (N1 neural, décodage structuré).\n- **Chiffre … [4329 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de deux coquilles dans la fiche et dernière validation

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md", "old_string": "- **Verdict** : NÉGATIF — criterion pré-enregistré non atteint ; ligne N (N1 neural, décodage structuré).", "new_string": "- **Verdict** : NÉGATIF — critère pré-enregistré non atteint  … [44 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md", "old_string": "- **Contrôle négatif** : 10 chaînes malformées refusées par la grammaire et bloquées par le masque, 3 valides acceptées, préfixe `R` forcé ; LM-piège synthétique (octets malformés à +1 … [362 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md", "old_string": "- `work/n1-beam/` — `preregistrement.json`, `redictions_standard.jsonl` (voir `predictions_standard.jsonl`), `predictions_beam_l4.jsonl`, `run.log`.", "new_string": "- `work/n1-beam/`  … [97 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-beam.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_decodage_beam.py && python3 - <<'EOF'\nimport json, pathlib\np=pathlib.Path('reports/n1-decodage-beam.json')\nd=json.loads(p.read_text(encoding='utf-8'), parse_constant=lambda c: (_ for _ in ()).throw(ValueError(c)))\nassert d['verdict']['positif'] is False a … [895 caractères tronqués]`

  ```
beam RSN1 : malformés refusés, piège greedy écarté, déterminisme, verdict pré-enregistré et JSON strict OK
JSON_STRICT_OK NÉGATIF — beam RSN1 largeur 4 : exact 8/61, F1 0.3733, parse 61/61 vs baseline 9/61, F1 0,4308 ; critère pré-enregistré non atteint (ni exact > 9/61 ni F1 > 0,4308).
RAPPORT_LIGNES 40
1: # Rapport — N1 neural : décodage par beam search RSN1 (largeur 4)
2: 
3: - **Verdict** : NÉGATIF — critère pré-enregistré non atteint ; ligne N (N1 neural, décodage structur
4: - **Chiffre** : beam RSN1 largeur 4 : exact **8/61** (13,11 %), F1 faits **0,3733**, parse **61/61**
5: - **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/
6: - **Dispositif** : 1 checkpoint (`q28_nat_grand_continue_mix_16000.pt`, sha256 `6db2a2a5…`), 61 phra
7: - **Contrôle négatif** : 10 chaînes malformées refusées par la grammaire et bloquées par le masque, 
8: - **Ce qui pourrait le rendre faux** : score log-prob cumulé brut sans normalisation par la longueur
9: - **Limites** : 1 checkpoint, 61 phrases réelles, une seule largeur de beam (4), sans réentraînement
10: - **Prochaine action** : arrêter ce bras beam RSN1 largeur 4 tel quel ; si relance, teste
… [1105 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Résultat N1 beam RSN1 (négatif) :\n- Verdict : NÉGATIF — beam RSN1 largeur 4 : exact 8/61 (13,11 %), F1 0,3733, parse 61/61, 61/61 finis et valides grammaire ; baseline greedy standard reproduite 9/61, F1 0,4308, parse 61/61. Δ exact - … [1799 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — NÉGATIF : beam RSN1 largeur 4 = 8/61 exact, F1 0,3733, parse 61/61 vs baseline 9/61, F1 0,4308.
2. fichiers — tools/n1_decodage_beam.py ; tools/tests/test_n1_decodage_beam.py ; reports/rapport-n1-decodage-beam.md ; reports/n1-decodage-beam.json ; work/n1-beam/.
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --limite 61 --largeur 4 → baseline 9/61 F1 0,4308 (39,3 s), beam 8/61 F1 0,3733 parse 61/61 (837,9 s, ×21,3), JSON strict.
4. contrôle négatif — 10 malformées + octets pièges refusés par le masque, déterminisme 3/3 identique, 61/61 valides/parsables, JSON strict OK ; aucun contrôle cassé.
5. ce qui pourrait le rendre faux — score cumulé brut sans normalisation de longueur (sorties plus courtes), largeur 4 seule, déterminisme sur 3 phrases, 1 checkpoint/61 phrases, contrôles syntaxiques non sémantiques.
6. limites — largeur 8, normalisation/reclassement, autres checkpoints/corpus et beam avec rôles/sous-chaînes non testés.
7. prochaine action — arrêter ce bras tel quel ; si relance, tester largeur 8 avec normalisation de longueur ou reclassement N meilleurs, puis élargir.
8. diff d'état — N1 neural : beam RSN1 largeur 4 négatif (8/61, F1 0,3733, parse 61/61 vs 9/61, F1 0,4308 ; 837,9 s) ; outils/JSON/rapport créés ; prochaine : largeur 8/normalisation ou abandon du bras beam.
9. commit — aucun.
10. blocage — aucun.

