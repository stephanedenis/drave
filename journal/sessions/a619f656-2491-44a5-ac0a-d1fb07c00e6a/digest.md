# Session DSH — relecture

- identifiant : `a619f656-2491-44a5-ac0a-d1fb07c00e6a`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:39:38
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les fichiers par blocs ≤ 80 lignes (append/edits), exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`). GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1`, `~/gpu-env/bin/python`).

OBJECTIF (suite N4.11/N4.12) : les 7 échecs de N4.11 sur E80 sont tous des mots accentués (forêt→forèt, DÉSERT→DéSERT, ÎLE→ÉSLE, etc.). Tester, **pré-enregistré avant entraînement**, si l'ajout au corpus d'entraînement de **mots accentués supplémentaires** pris dans `data/corpus_fr_train.txt` (ex. 30 mots uniques avec accents, sélection déterministe, **aucun des 10 mots tenus** de `data/consignes_val.jsonl` ni leurs sous-chaînes, vérifié) améliore l'exact sur E80 (`work/n4-couverture/eval_tenus_canonique.jsonl`, 80 paires, référence N4.11 **73/80 = 91,25 %**). Corpus : celui de N4.11 (`work/n4-couverture/corpus_train_couverture.jsonl`, 784 paires, 8 règles × 49 mots × 2 casses) **augmenté** des 8 règles × 30 nouveaux mots accentués × 2 casses (480 paires ; mêmes transformations que `tools/generer_consignes_couverture.py` : repete, maj, min, deux, parentheses, guillemets, crochets, trois_fois) ; entraînement q28 `work/nuit-26-11/q28.pt` avec `tools/sft_natif.py --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` ; évaluation avec `work/n4-sft-142m/eval_split.py` sur E80 (+ par règle, et idéalement E160 si rapide). Critère pré-enregistré : **positif si exact(E80) > 73/80** (strictement) avec contrôle base q28 0/80 et fuite 0 (vérifie que les 10 mots tenus n'apparaissent pas dans le train augmenté, sous-chaîne insensible à la casse) ; sinon **négatif nommé** (le dire honnêtement). Bornes : un seul seed, 800 pas, 30 mots ajoutés, E80 80 paires ; ne prétends pas régler la généralisation zéro-shot des règles.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n4_diacritiques.py` (générateur déterministe du corpus augmenté + orchestration), `tools/tests/test_n4_diacritiques.py`, `reports/rapport-n4-13-diacritiques.md`, `reports/resultats-n4-13-diacritiques.json`, `work/n4-diacritiques/`. Ne modifie aucun fichier existant, ne commite pas, pas de git add.

LIVRABLE : outil + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; résultats exact/préfixe globaux et par règle ; exemples des échecs restants.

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

⏵ Exploration du dépôt et des fichiers N4.11 de référence

- **bash** `{"command": "ls -la; echo ---; ls -la data/ work/n4-couverture/ work/n4-sft-142m/ work/nuit-26-11/ 2>&1 | head -60; echo ---; ls -la ~/gpu-env/bin/python 2>&1; nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv 2>&1 | head -5", "description": "Lister les répertoires et vérifier GPU"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane    786 17 déc 08:50 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane   9916 17 déc 08:50 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2784  1 déc 15:02 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 17 déc 09:15 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 18 déc 11:39 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1572 18 déc 08:54 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1593 16 déc 15:09 pyproj
… [5841 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/generer_consignes_couverture.py tools/sft_natif.py work/n4-sft-142m/eval_split.py data/consignes_val.jsonl work/n4-couverture/eval_tenus_canonique.jsonl work/n4-couverture/corpus_train_couverture.jsonl data/corpus_fr_train.txt 2>&1; echo ---; ls tools/tests/ | head -30", "de … [47 caractères tronqués]`

  ```
339 tools/generer_consignes_couverture.py
     70 tools/sft_natif.py
     48 work/n4-sft-142m/eval_split.py
     40 data/consignes_val.jsonl
     80 work/n4-couverture/eval_tenus_canonique.jsonl
    784 work/n4-couverture/corpus_train_couverture.jsonl
  46784 data/corpus_fr_train.txt
  48145 total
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
  ```

### 🤖 Assistant

⏵ Lecture des scripts d'évaluation, d'entraînement et des données de validation

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_val.jsonl"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """eval_split.py — évalue un modèle sur des jeux JSONL nommés (préfixe + exact).
3: usage: eval_split.py --modele M.pt --device cuda --jeu nom=chemin.jsonl [...] --sortie out.json
4: """
5: from __future__ import annotations
6: import argparse, json, pathlib, sys
7: RACINE = pathlib.Path(__file__).resolve().parents[2]
8: sys.path.insert(0, str(RACINE))
9: import torch
10: from tools.generer_natif import charger
11: 
12: @torch.no_grad()
13: def generer(m, prompt, n=32):
14:     ids = list(prompt.encode("utf-8")) or [32]; debut = len(ids)
15:     dev = next(m.parameters()).device
16:     for _ in range(n):
17:         x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
18:         s = int(m(x)["logits"][0, -1].argmax()); ids.append(s)
19:         if s == 10: break
20:     return bytes(ids[debut:]).decode("utf-8", "replace")
21: 
22: def main():
23:     ap = argparse.ArgumentParser()
24:     ap.add_argument("--modele", required=True)
25:     ap.add_argument("--device", default="cuda")
26:     ap.add_argument("--jeu", a
… [1387 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """sft_natif.py — SFT minimal de `drave-n0` sur des paires instruction/réponse.
3: 
4: Les réponses sont apprises par cœur ; l'évaluation mesure l'exactitude sur les
5: paires vues et sur quatre paires tenues à l'écart. Ce n'est pas un alignement
6: général : c'est un test de format.
7: 
8: N4.9 : `--terminateur` ajoute un `\n` à la fin de la cible (apprendre l'arrêt ;
9: l'évaluation coupe déjà sur l'octet 10). Sans lui, le modèle écrit la bonne
10: réponse puis continue à répéter (exact 0/40).
11: """
12: from __future__ import annotations
13: 
14: import argparse, json, pathlib, random, torch
15: import torch.nn.functional as F
16: from tools.native_model import NativeConfig, NativeModel
17: 
18: 
19: def paires(chemin):
20:     return [json.loads(l) for l in pathlib.Path(chemin).read_text().splitlines() if l.strip()]
21: 
22: 
23: def exemple(p, maxlen=128, terminateur=False):
24:     q = ("Q: " + p["q"] + "\nR:").encode()
25:     r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
26:     ids = (q + r)[:maxlen]
27:     # On ne calcule
… [2450 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_val.jsonl</path>
<type>file</type>
<content>
1: {"q": "Écris deux fois : tour", "r": "tour tour"}
2: {"q": "Mets en majuscules : désert", "r": "DÉSERT"}
3: {"q": "Répète : forêt", "r": "forêt"}
4: {"q": "Écris deux fois : neige", "r": "neige neige"}
5: {"q": "Écris deux fois : nuage", "r": "nuage nuage"}
6: {"q": "Mets en minuscules : DÉSERT", "r": "désert"}
7: {"q": "Écris deux fois : vent", "r": "vent vent"}
8: {"q": "Mets en minuscules : ÎLE", "r": "île"}
9: {"q": "Écris deux fois : pont", "r": "pont pont"}
10: {"q": "Mets en minuscules : NUAGE", "r": "nuage"}
11: {"q": "Répète : plage", "r": "plage"}
12: {"q": "Mets en minuscules : FORÊT", "r": "forêt"}
13: {"q": "Mets en minuscules : NEIGE", "r": "neige"}
14: {"q": "Écris deux fois : orage", "r": "orage orage"}
15: {"q": "Répète : nuage", "r": "nuage"}
16: {"q": "Répète : tour", "r": "tour"}
17: {"q": "Mets en majuscules : pont", "r": "PONT"}
18: {"q": "Répète : île", "r": "île"}
19: {"q": "Mets en majuscules : neige", "r": "NEIGE"}
20: {"q": "Mets en majuscules : vent", "r": "VENT"}
21: {"q": "Répète : pont", "r": "pont"}
22: {"q": "Répète : orage", "r": "or
… [981 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n4-couverture/ work/n4-sft-142m/ work/nuit-26-11/ 2>&1 | head -80; echo ---; ls work/ | grep -i n4", "description": "Lister les répertoires de travail N4"}`

  ```
work/n4-couverture/:
total 554844
drwxr-xr-x. 1 stephane stephane      1120 18 déc 11:18 .
drwxr-xr-x. 1 stephane stephane      8154 18 déc 11:37 ..
-rw-r--r--. 1 stephane stephane      7811 18 déc 11:14 controle_aleatoire.jsonl
-rw-r--r--. 1 stephane stephane      2716 18 déc 11:14 controle_inversion_casse.jsonl
-rw-r--r--. 1 stephane stephane     10731 18 déc 11:14 controle_permute.jsonl
-rw-r--r--. 1 stephane stephane      9691 18 déc 11:14 controle_sans_regle.jsonl
-rw-r--r--. 1 stephane stephane     57514 18 déc 11:14 corpus_train_couverture.jsonl
-rw-r--r--. 1 stephane stephane     14118 18 déc 11:18 eval_base_q28.json
-rw-r--r--. 1 stephane stephane       104 18 déc 11:18 eval_base_q28.log
-rw-r--r--. 1 stephane stephane    135050 18 déc 11:18 eval_q28-couverture.json
-rw-r--r--. 1 stephane stephane       724 18 déc 11:18 eval_q28-couverture.log
-rw-r--r--. 1 stephane stephane      7083 18 déc 11:14 eval_tenus_canonique.jsonl
-rw-r--r--. 1 stephane stephane       897 18 déc 11:14 eval_tenus_crochets.jsonl
-rw-r--r--. 1 stephane stephane     14166 18 déc 11:14 eval_tenus_deux_casses.jsonl
-rw-r--r--. 1 stephane stephane       866 18 déc 11:14 eval_tenus_deux.jsonl
-rw-r--r--.
… [4702 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du générateur N4.11, des évaluations E80 et des rapports précédents

- **bash** `{"command": "sed -n 1,80p tools/generer_consignes_couverture.py", "description": "Lire début du générateur de consignes"}`

  ```
#!/usr/bin/env python3
"""generer_consignes_couverture.py — N4.11 : split par donnée (mots tenus) à règles couvertes.

Construit un corpus d'entraînement **déterministe** (graine 0) où les **8 règles**
sont toutes couvertes à l'entraînement, sur les **49 mots vus** de
`data/consignes_train.jsonl` (formes minuscule et MAJUSCULE, soit 98 formes par règle,
784 paires), et des jeux d'évaluation sur les **10 mots tenus** de
`data/consignes_val.jsonl` (aucun de ces mots n'apparaît dans le train).

Règles couvertes (libellés et transformations alignés sur les données existantes :
`data/consignes_train.jsonl`, `work/n4-sft-142m/consignes_inedites.jsonl`,
`tools/generer_consignes_analogie.py`) :

- `repete`      : « Répète : m » → `m`
- `maj`         : « Mets en majuscules : m » → `m.upper()`
- `min`         : « Mets en minuscules : M » → `M.lower()`
- `deux`        : « Écris deux fois : m » → `m m`
- `parentheses` : « Mets entre parenthèses : m » → `(m)`
- `guillemets`  : « Mets entre guillemets : m » → `« m »`
- `crochets`    : « Mets entre crochets : m » → `[m]`
- `trois_fois`  : « Écris trois fois : m » → `m m m`

Jeux d'évaluation (mots tenus, canonique = convention des jeux existants 
… [2417 caractères tronqués]
  ```

- **bash** `{"command": "head -5 work/n4-couverture/eval_tenus_canonique.jsonl; echo ---; head -5 work/n4-couverture/corpus_train_couverture.jsonl; echo ---; cat work/n4-couverture/train.log; echo ---; cat work/n4-couverture/eval_base_q28.log; echo ---; cat work/n4-couverture/eval_q28-couverture.log; echo ---;  … [150 caractères tronqués]`

  ```
{"q": "Répète : désert", "r": "désert", "regle": "repete", "mot": "désert"}
{"q": "Répète : forêt", "r": "forêt", "regle": "repete", "mot": "forêt"}
{"q": "Répète : neige", "r": "neige", "regle": "repete", "mot": "neige"}
{"q": "Répète : nuage", "r": "nuage", "regle": "repete", "mot": "nuage"}
{"q": "Répète : orage", "r": "orage", "regle": "repete", "mot": "orage"}
---
{"q": "Répète : renard", "r": "renard", "regle": "repete"}
{"q": "Mets entre crochets : renard", "r": "[renard]", "regle": "crochets"}
{"q": "Écris trois fois : PÈRE", "r": "PÈRE PÈRE PÈRE", "regle": "trois_fois"}
{"q": "Mets entre guillemets : pain", "r": "« pain »", "regle": "guillemets"}
{"q": "Répète : ours", "r": "ours", "regle": "repete"}
---
start 2026-12-18 16:15:50 UTC
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py:63: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0713
pas 200 · perte 0.0470
pas 300 · perte 0.0031
pas 400 
… [1771 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 81,160p tools/generer_consignes_couverture.py", "description": "Lire suite du générateur de consignes"}`

  ```
p = json.loads(ligne)
        mot = p["q"].split(" : ", 1)[1]
        mots.add(mot.lower())
    return sorted(mots)


def formes_train(mot: str) -> tuple[str, str]:
    """Les deux formes vues dans le corpus d'analogie : minuscule et MAJUSCULE."""
    return (mot, mot.upper())


def forme_canonique(regle: str, mot: str) -> str:
    """Convention des jeux existants : `min` reçoit la forme MAJUSCULE, le reste minuscule."""
    return mot.upper() if regle == "min" else mot


def generer_train(data_train: pathlib.Path, graine: int = 0) -> list[dict]:
    """8 règles × 49 mots vus × 2 casses = 784 paires, mélangées avec Random(graine)."""
    mots = mots_uniques(data_train)
    exemples: list[dict] = []
    for regle, libelle, transfo in REGLES:
        for mot in mots:
            for forme in formes_train(mot):
                exemples.append({
                    "q": f"{libelle} : {forme}",
                    "r": transfo(forme),
                    "regle": regle,
                })
    random.Random(graine).shuffle(exemples)
    return exemples


def generer_eval(data_train: pathlib.Path, data_val: pathlib.Path,
                 deux_casses: bool = False) -> list[dict]:
    """Év
… [1730 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des rapports N4.11/N4.12 et du format du corpus français

- **bash** `{"command": "ls -la work/nuit-26-11/ 2>&1; echo ---; head -20 reports/rapport-n4-11-couverture-regles.md; echo ---; head -20 reports/rapport-n4-12-robustesse.md; echo ---; head -c 800 data/corpus_fr_train.txt; echo; echo ---; head -3 work/nuit-26-11/q28.pt 2>/dev/null | cat -v | head -c 100; echo; l … [94 caractères tronqués]`

  ```
total 17743252
drwxr-xr-x. 1 stephane stephane      1326 27 nov 07:10 .
drwxr-xr-x. 1 stephane stephane      8154 18 déc 11:37 ..
-rw-r--r--. 1 stephane stephane       213 26 nov 22:43 eval-q11.json
-rw-r--r--. 1 stephane stephane       214 26 nov 23:55 eval-q12.json
-rw-r--r--. 1 stephane stephane       212 27 nov 01:08 eval-q13.json
-rw-r--r--. 1 stephane stephane       213 27 nov 02:20 eval-q14.json
-rw-r--r--. 1 stephane stephane       214 27 nov 03:32 eval-q15.json
-rw-r--r--. 1 stephane stephane       213 27 nov 04:45 eval-q16.json
-rw-r--r--. 1 stephane stephane       213 27 nov 05:57 eval-q17.json
-rw-r--r--. 1 stephane stephane       212 27 nov 07:10 eval-q18.json
-rw-r--r--. 1 stephane stephane       213 26 nov 22:39 eval-q21.json
-rw-r--r--. 1 stephane stephane       214 26 nov 23:48 eval-q22.json
-rw-r--r--. 1 stephane stephane       214 27 nov 00:57 eval-q23.json
-rw-r--r--. 1 stephane stephane       213 27 nov 02:06 eval-q24.json
-rw-r--r--. 1 stephane stephane       212 27 nov 03:15 eval-q25.json
-rw-r--r--. 1 stephane stephane       214 27 nov 04:24 eval-q26.json
-rw-r--r--. 1 stephane stephane       213 27 nov 05:33 eval-q27.json
-rw-r--r--. 1 stephane stephane    
… [9000 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,60p tools/tests/test_consignes_couverture.py; echo ---; sed -n 1,60p reports/resultats-n4-11-couverture.json", "description": "Lire test et JSON N4.11"}`

  ```
#!/usr/bin/env python3
"""Tests du générateur N4.11 `tools/generer_consignes_couverture.py`."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import generer_consignes_couverture as g  # noqa: E402

DATA_TRAIN = RACINE / "data" / "consignes_train.jsonl"
DATA_VAL = RACINE / "data" / "consignes_val.jsonl"


def test_regles_et_comptes():
    assert [r[0] for r in g.REGLES] == [
        "repete", "maj", "min", "deux", "parentheses", "guillemets", "crochets", "trois_fois",
    ]
    train = g.generer_train(DATA_TRAIN, 0)
    assert len(train) == 784
    for regle in g.LIBELLES:
        assert sum(1 for e in train if e["regle"] == regle) == 98
    assert len({e["q"] for e in train}) == 784


def test_transformations():
    assert g.TRANSFOS["repete"]("forêt") == "forêt"
    assert g.TRANSFOS["maj"]("forêt") == "FORÊT"
    assert g.TRANSFOS["min"]("FORÊT") == "forêt"
    assert g.TRANSFOS["deux"]("tour") == "tour tour"
    assert g.TRANSFOS["parentheses"]("tour") == "(tour)"
    assert g.TRANSFOS["guillemets"]("tour") == "« tour »"
    assert g.TRANS
… [2577 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 161,240p tools/generer_consignes_couverture.py", "description": "Lire suite générateur N4.11"}`

  ```
decalage = next(
        (d for d in range(1, n)
         if all(cibles[(i + d) % n] != eval_items[i]["r"] for i in range(n))),
        None,
    )
    if decalage is None:
        raise AssertionError("aucun décalage sans attendu conservé")
    sortie: list[dict] = []
    for i, e in enumerate(eval_items):
        sortie.append({
            "q": e["q"],
            "r": cibles[(i + decalage) % n],
            "regle": e["regle"],
            "controle": "aleatoire",
        })
    return sortie


def generer_controle_sans_regle(eval_items: list[dict]) -> list[dict]:
    """Retire le préfixe de règle (remplacé par un préfixe jamais vu), attendu inchangé."""
    sortie: list[dict] = []
    for libelle, forme, attendu, regle in _formes_et_libelles(eval_items):
        if libelle == PREFIXE_SANS_REGLE:
            raise AssertionError("préfixe de contrôle déjà présent")
        sortie.append({
            "q": f"{PREFIXE_SANS_REGLE} : {forme}",
            "r": attendu,
            "regle": "sans_regle",
            "regle_origine": regle,
            "controle": "sans_regle",
        })
    return sortie


def _libelle_permute(libelle: str, decalage: int = 1) -> str:
    libelles = 
… [1747 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin du générateur N4.11 et des échecs de N4.11

- **bash** `{"command": "sed -n 241,339p tools/generer_consignes_couverture.py", "description": "Lire fin du générateur N4.11"}`

  ```
if mot.casefold() in texte:
                par_mot[mot] += 1
    return {
        "mots_tenus": list(mots_tenus),
        "occurrences_train": sum(par_mot.values()),
        "occurrences_par_mot": {k: v for k, v in par_mot.items() if v},
        "fuite": sum(par_mot.values()) != 0,
    }


def ecrire_jsonl(exemples: list[dict], sortie: pathlib.Path) -> None:
    sortie.parent.mkdir(parents=True, exist_ok=True)
    contenu = "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in exemples)
    sortie.write_text(contenu, encoding="utf-8")


def sha256(chemin: pathlib.Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def generer_tout(sortie_dir: pathlib.Path, data_train: pathlib.Path = DATA_TRAIN_DEFAUT,
                 data_val: pathlib.Path = DATA_VAL_DEFAUT, graine: int = 0) -> dict:
    sortie_dir.mkdir(parents=True, exist_ok=True)
    mots_vus = mots_uniques(data_train)
    mots_tenus = mots_uniques(data_val)
    communs = sorted(set(mots_vus) & set(mots_tenus))
    if communs:
        raise AssertionError(f"mots présents dans train et val : {communs}")

    train = generer_train(data_train, graine)
    fuite_avant = verifier_fuite(train, mots_tenus)

… [2906 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\np = pathlib.Path('work/n4-couverture/eval_q28-couverture.json')\nd = json.loads(p.read_text())\nfor nom, j in d['jeux'].items():\n    print(nom, j['n'], j['exact'], j['prefixe'])\ndet = d['jeux']['tenus_canonique']['details']\nprint(' … [191 caractères tronqués]`

  ```
tenus_repete 10 9/10 9/10
tenus_maj 10 7/10 7/10
tenus_min 10 8/10 8/10
tenus_deux 10 10/10 10/10
tenus_parentheses 10 10/10 10/10
tenus_guillemets 10 10/10 10/10
tenus_crochets 10 9/10 9/10
tenus_trois_fois 10 10/10 10/10
tenus_deux_casses 160 138/160 138/160
vus_canonique 392 389/392 389/392
controle_aleatoire 80 0/80 0/80
controle_sans_regle 80 10/80 10/80
controle_permute 80 0/80 0/80
controle_inversion_casse 20 0/20 0/20
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
KeyError: 'tenus_canonique'
[exit code: 1]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, re, collections\nseen = set()\nfor l in pathlib.Path('data/consignes_train.jsonl').read_text().splitlines():\n    if l.strip():\n        p = json.loads(l); seen.add(p['q'].split(' : ',1)[1].lower())\nprint('vus', len(seen)); print(sor … [574 caractères tronqués]`

  ```
vus 49
['ami', 'arbre', 'canard', 'chat', 'cheval', 'chien', 'eau', 'enfant', 'femme', 'fenêtre', 'fleur', 'frère', 'homme', 'jardin', 'jour', 'lait', 'lapin', 'livre', 'loup', 'lune', 'maison', 'matin', 'mer', 'montagne', 'mouton', 'mère', 'nuit', 'oiseau', 'ours', 'pain', 'pays', 'poisson', 'pomme', 'porte', 'poule', 'père', 'renard', 'rivière', 'route', 'soir', 'soleil', 'souris', 'sœur', 'table', 'tigre', 'vache', 'village', 'ville', 'étoile']
taille 4227960
tokens 686717
uniques accentués >=3 4100
['abaissé', 'abaissés', 'abandonné', 'abandonnée', 'abandonnés', 'abbréviations', 'abréviation', 'absorbé', 'absorbée', 'absurdité', 'abîme', 'accentué', 'accentués', 'accepté', 'acceptée', 'acceptés', 'accompagné', 'accumulé', 'accumulée', 'accumulés', 'accusé', 'accès', 'accéder', 'accélère', 'accélérant', 'accélérateur', 'accélération', 'accélérations', 'accélérer', 'accélérerait', 'accéléré', 'achetée', 'achète', 'achètent', 'acquérir', 'activité', 'activités', 'activé', 'activées', 'activés', 'acté', 'acétylcholine', 'adapté', 'adaptée', 'additionnée', 'adopté', 'adoptée', 'adossé', 'adossée', 'adossés', 'adressé', 'adressée', 'adressées', 'adressés', 'adéquat', 'adéquate', 'adé
… [649 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des échecs détaillés et candidats accentués fréquents

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\nd = json.loads(pathlib.Path('work/n4-couverture/eval_q28-couverture.json').read_text())\nprint(list(d['jeux'].keys()))\nfor nom, j in d['jeux'].items():\n    if nom.startswith('tenus_') and nom not in ('tenus_deux_casses',):\n         … [241 caractères tronqués]`

  ```
['tenus_repete', 'tenus_maj', 'tenus_min', 'tenus_deux', 'tenus_parentheses', 'tenus_guillemets', 'tenus_crochets', 'tenus_trois_fois', 'tenus_deux_casses', 'vus_canonique', 'controle_aleatoire', 'controle_sans_regle', 'controle_permute', 'controle_inversion_casse']
tenus_repete | 'Répète : forêt' | attendu 'forêt' | obtenu 'forèt'
tenus_maj | 'Mets en majuscules : désert' | attendu 'DÉSERT' | obtenu 'DéSERT'
tenus_maj | 'Mets en majuscules : forêt' | attendu 'FORÊT' | obtenu 'FORÈT'
tenus_maj | 'Mets en majuscules : île' | attendu 'ÎLE' | obtenu 'ÉSLE'
tenus_min | 'Mets en minuscules : FORÊT' | attendu 'forêt' | obtenu 'forère'
tenus_min | 'Mets en minuscules : ÎLE' | attendu 'île' | obtenu 'àè'
tenus_crochets | 'Mets entre crochets : île' | attendu '[île]' | obtenu '[Êle]'
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, re, collections\nseen = set()\nfor l in pathlib.Path('data/consignes_train.jsonl').read_text().splitlines():\n    if l.strip():\n        seen.add(json.loads(l)['q'].split(' : ',1)[1].lower())\nheld = set()\nfor l in pathlib.Path('data … [967 caractères tronqués]`

  ```
top 60:
même 2682 ['ê']
modèle 2603 ['è']
écart 1292 ['é']
mesuré 1283 ['é']
était 1158 ['é']
tête 1091 ['ê']
état 1068 ['é']
perplexité 940 ['é']
été 924 ['é']
déjà 788 ['à', 'é']
après 782 ['è']
référence 770 ['é']
être 702 ['ê']
coûte 680 ['û']
écrit 675 ['é']
résultat 665 ['é']
fidélité 632 ['é']
entrée 628 ['é']
mémoire 616 ['é']
échelle 593 ['é']
dépôt 580 ['é', 'ô']
coût 554 ['û']
clés 550 ['é']
défaut 533 ['é']
nœud 482 ['œ']
événements 462 ['é']
mêmes 441 ['ê']
complète 430 ['è']
modèles 411 ['è']
mesurée 410 ['é']
règle 404 ['è']
vérifié 389 ['é']
entraînement 386 ['î']
vérifie 375 ['é']
découpage 365 ['é']
delà 359 ['à']
vérification 358 ['é']
caractères 356 ['è']
première 347 ['è']
tronqués 333 ['é']
chaîne 331 ['î']
réel 325 ['é']
réponse 322 ['é']
critère 314 ['è']
densité 314 ['é']
corrigé 309 ['é']
débit 298 ['é']
près 286 ['è']
états 286 ['é']
sémantique 280 ['é']
contrôle 279 ['ô']
linéaire 278 ['é']
réservoir 275 ['é']
qualité 271 ['é']
étendre 269 ['é']
hypothèse 268 ['è']
entraîné 264 ['é', 'î']
témoin 259 ['é']
côté 256 ['é', 'ô']
trouvé 252 ['é']
nb candidats 4005
  ```

### 🤖 Assistant

⏵ Vérification de l'environnement et préparation du dossier de travail

- **bash** `{"command": "ls work/n4-diacritiques tools/n4_diacritiques.py tools/tests/test_n4_diacritiques.py reports/rapport-n4-13-diacritiques.md reports/resultats-n4-13-diacritiques.json 2>&1; mkdir -p work/n4-diacritiques; ~/gpu-env/bin/python -c \"import torch, pytest; print(torch.__version__, pytest.__ver … [164 caractères tronqués]`

  ```
ls: cannot access 'work/n4-diacritiques': No such file or directory
ls: cannot access 'tools/n4_diacritiques.py': No such file or directory
ls: cannot access 'tools/tests/test_n4_diacritiques.py': No such file or directory
ls: cannot access 'reports/rapport-n4-13-diacritiques.md': No such file or directory
ls: cannot access 'reports/resultats-n4-13-diacritiques.json': No such file or directory
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import torch, pytest; print(torch.__version__, pytest.__version__)
    ^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pytest'
bras-a-34m-800-eval.log
bras-a-34m-800.pt
bras-a-34m-800-train.log
bras-b-142m-1200-eval.log
bras-b-142m-1200.pt
bras-b-142m-1200-train.log
eval-base-34m.json
eval-base-34m.log
eval-base-q28.json
eval-base-q28.log
eval-bras-a-34m-800.json
eval-bras-b-142m-1200.json
manifest.json
preregistrement.md
rapport-pre-enregistrement.md
  ```

- **bash** `{"command": "python3 -c \"import pytest; print('system pytest', pytest.__version__)\" 2>&1; ls -d work/n4-diacritiques; python3 tools/tests/test_consignes_couverture.py 2>&1 | tail -5; python3 -m pytest tools/tests/test_consignes_couverture.py -q 2>&1 | tail -5", "description": "Vérifier pytest syst … [24 caractères tronqués]`

  ```
system pytest 9.1.1
work/n4-diacritiques
8 tests OK
........                                                                 [100%]
8 passed in 0.31s
  ```

### 🤖 Assistant

⏵ Lecture du style de test N4.11 avant écriture de l'outil

- **bash** `{"command": "tail -35 tools/tests/test_consignes_couverture.py", "description": "Lire fin du test N4.11"}`

  ```
# une entrée maj reçoit le préfixe min, et réciproquement
    for e in inv:
        if e["regle"] == "maj":
            assert e["q"].startswith("Mets en minuscules : ")
        else:
            assert e["q"].startswith("Mets en majuscules : ")


def test_ecriture_deterministe():
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        m1 = g.generer_tout(pathlib.Path(d1), DATA_TRAIN, DATA_VAL, 0)
        m2 = g.generer_tout(pathlib.Path(d2), DATA_TRAIN, DATA_VAL, 0)
        assert m1 == m2
        assert m1["fuite_train"]["occurrences_mots_tenus"] == 0
        assert m1["comptes"]["corpus_train_couverture.jsonl"] == 784
        assert m1["comptes"]["eval_tenus_canonique.jsonl"] == 80
        assert m1["comptes"]["eval_tenus_deux_casses.jsonl"] == 160
        assert m1["comptes"]["eval_vus_canonique.jsonl"] == 392
        assert m1["comptes"]["controle_aleatoire.jsonl"] == 80
        assert m1["comptes"]["controle_sans_regle.jsonl"] == 80
        assert m1["comptes"]["controle_permute.jsonl"] == 80
        assert m1["comptes"]["controle_inversion_casse.jsonl"] == 20
        assert (pathlib.Path(d1) / "corpus_train_couverture.jsonl").read_bytes() =
… [301 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création de l'outil N4.13 par blocs (en-tête et sélection)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "content": "#!/usr/bin/env python3\n\"\"\"n4_diacritiques.py — N4.13 : 30 mots accentués supplémentaires dans le train N4.11.\n\nSélection déterministe dans data/corpus_fr_train.txt : mots alphabétiques uniques … [2048 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des utilitaires et de la sélection déterministe

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef sha256(chemin: pathlib.Path) -> str:\n    return hashlib.sha256(chemin.read_bytes()).hexdigest()\n\n\ndef utc() -> str:\n    return dt.datetime.now(dt.timezone.utc).strftime(\"%Y-%m-%d %H:%M:%S UTC\")\n\n\ndef lire_jsonl(chemin: pathlib.Pa … [2816 caractères tronqués]`

  ```
133 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de la génération du corpus accentué et du contrôle de fuite

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef paires_accentuees(mots: list[str], graine: int = GRAINE) -> list[dict]:\n    \"\"\"8 règles × n mots × 2 casses, mélangées avec Random(graine).\"\"\"\n    exemples: list[dict] = []\n    for regle, libelle, transfo in g.REGLES:\n        for … [2320 caractères tronqués]`

  ```
189 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de la sélection pré-enregistrable et de la rédaction du pré-enregistrement

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef selection_et_verification() -> dict:\n    corpus_texte = CORPUS_FR.read_text(encoding=\"utf-8\")\n    vus = g.mots_uniques(DATA_TRAIN)\n    tenus = g.mots_uniques(DATA_VAL)\n    mots = selectionner_mots(corpus_texte, vus, tenus, N_MOTS)\n  … [4560 caractères tronqués]`

  ```
273 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de l'étape de préparation et du manifeste horodaté

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef preparer(sortie_dir: pathlib.Path) -> dict:\n    sortie_dir.mkdir(parents=True, exist_ok=True)\n    prereg = sortie_dir / \"preregistrement.md\"\n    if prereg.exists():\n        raise SystemExit(f\"pré-enregistrement déjà présent ({prereg … [2844 caractères tronqués]`

  ```
333 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de l'étape d'entraînement GPU 1 et du lanceur d'évaluation

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef python_gpu() -> str:\n    candidat = pathlib.Path.home() / \"gpu-env\" / \"bin\" / \"python\"\n    return str(candidat) if candidat.exists() else sys.executable\n\n\ndef entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:\n    p … [2368 caractères tronqués]`

  ```
388 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout du résumé par règle et du verdict pré-enregistré

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\nLIBELLE_VERS_REGLE = {r[1]: r[0] for r in g.REGLES}\n\n\ndef resumer_eval(resultat: dict, jeu: str) -> dict:\n    j = resultat[\"jeux\"][jeu]\n    det = j[\"details\"]\n    par_regle: dict[str, dict] = {}\n    for d in det:\n        regle = LI … [3075 caractères tronqués]`

  ```
452 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de l'évaluation E80/E160 et des contrôles

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef evaluer(sortie_dir: pathlib.Path) -> dict:\n    prereg = sortie_dir / \"preregistrement.md\"\n    modele = sortie_dir / \"q28-diacritiques.pt\"\n    if not prereg.exists() or not modele.exists():\n        raise SystemExit(\"pré-enregistrem … [1776 caractères tronqués]`

  ```
491 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de la génération du JSON strict de résultats

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef generer_rapport_json(sortie_dir: pathlib.Path,\n                         tests_resultat: str = \"non renseigné\") -> dict:\n    manifeste = json.loads((sortie_dir / \"manifeste.json\").read_text(encoding=\"utf-8\"))\n    train_meta = json. … [4246 caractères tronqués]`

  ```
577 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout de la ligne de commande et vérification de la syntaxe

- **bash** `{"command": "cat >> tools/n4_diacritiques.py <<'PY'\n\n\ndef main() -> None:\n    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])\n    ap.add_argument(\"--etape\", choices=[\"preparer\", \"entrainer\", \"evaluer\", \"rapport\", \"tout\"],\n                    default=\"tout\")\n    … [1621 caractères tronqués]`

  ```
SYNTAXE_OK
612 tools/n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Création des tests N4.13 (sélection, exclusions, transformations)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests de N4.13 : `tools/n4_diacritiques.py`.\"\"\"\nfrom __future__ import annotations\n\nimport hashlib\nimport json\nimport pathlib\nimport sys\nimport tem … [3669 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n4_diacritiques.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des tests corpus augmenté, verdict et résumé par règle

- **bash** `{"command": "cat >> tools/tests/test_n4_diacritiques.py <<'PY'\n\n\ndef test_corpus_augmente_1264_et_fuite():\n    base = n.lire_jsonl(CORPUS_N411)\n    assert len(base) == 784\n    sel = n.selection_et_verification()\n    mots = [x[\"mot\"] for x in sel[\"mots_selectionnes\"]]\n    tenus = g.mots_u … [3537 caractères tronqués]`

  ```
157 tools/tests/test_n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Ajout du test de cohérence du JSON final et du lanceur de tests

- **bash** `{"command": "cat >> tools/tests/test_n4_diacritiques.py <<'PY'\n\n\ndef test_rapport_json_strict_si_present():\n    if not RAPPORT_JSON.exists():\n        return\n\n    def interdit(x):\n        raise ValueError(f\"constante JSON non stricte : {x}\")\n\n    r = json.loads(RAPPORT_JSON.read_text(enco … [2428 caractères tronqués]`

  ```
SYNTAXE_OK
214 tools/tests/test_n4_diacritiques.py
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires N4.13 avant pré-enregistrement

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques.py -q 2>&1 | tail -8; python3 tools/tests/test_n4_diacritiques.py", "description": "Lancer les tests N4.13"}`

  ```
.......                                                                  [100%]
7 passed in 3.59s
7 tests OK
  ```

### 🤖 Assistant

⏵ Préparation du corpus augmenté et du pré-enregistrement horodaté

- **bash** `{"command": "python3 tools/n4_diacritiques.py --etape preparer; echo \"---\"; head -35 work/n4-diacritiques/preregistrement.md; echo \"---\"; ls -la work/n4-diacritiques/; date -u '+%Y-%m-%d %H:%M:%S UTC'", "description": "Exécuter l'étape preparer et lire le pré-enregistrement"}`

  ```
{"prepare_utc": "2026-12-18 16:45:21 UTC", "prereg_sha256": "770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c", "mots": ["même", "modèle", "écart", "mesuré", "était", "tête", "état", "perplexité", "été", "déjà", "après", "référence", "être", "coûte", "écrit", "résultat", "fidélité", "entrée", "mémoire", "échelle", "dépôt", "coût", "clés", "défaut", "nœud", "événements", "mêmes", "complète", "modèles", "réseau"], "corpus": {"n_total": 1264, "fuite_occurrences": 0}}
---
# N4.13 — Pré-enregistrement : 30 mots accentués ajoutés au train N4.11

**Horodatage d'écriture (UTC)** : 2026-12-18 16:45:21 UTC — rédigé avant tout entraînement.

## Question
L'ajout au corpus N4.11 de 30 mots accentués supplémentaires (8 règles × 30 × 2 casses
= 480 paires) améliore-t-il strictement l'exact sur E80 (80 paires, 10 mots tenus) ?

## Sélection déterministe (gelée)
- Règle : mots alphabétiques uniques (len >= 3) contenant au moins un accent (àâäçéèêëîïôöùûüÿœæ), hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (dans les deux sens), triés par fréquence décroissante dans data/corpus_fr_train.txt puis ordre lexicographique ; 30 premiers.
- 30 mots retenus : même, modèle, écart
… [2828 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de l'entraînement q28 sur corpus augmenté (GPU 1)

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques/q28-diacritiques.pt > work/n4-diacritiques/train.log … [145 caractères tronqués]`

  ```
exit=1
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py", line 16, in <module>
    from tools.native_model import NativeConfig, NativeModel
ModuleNotFoundError: No module named 'tools'
  ```

### 🤖 Assistant

⏵ Correction du PYTHONPATH pour l'entraînement et relance

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "old_string": "    env = os.environ.copy()\n    env[\"CUDA_VISIBLE_DEVICES\"] = \"1\"\n    with log.open(\"w\", encoding=\"utf-8\") as f:\n        f.write(f\"start {debut}\\ncommande: {' '.join(cmd)}\\n\")\n    … [774 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py": file changed since it was read — re-read the file, then retry
  ```

### 🤖 Assistant

⏵ Re-lecture ciblée de la fonction entrainer avant édition

- **grep** `{"pattern": "def entrainer|env = os.environ|debut_utc", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py"}`

  ```
Found 5 matches

tools/n4_diacritiques.py
Line 341: def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
Line 355:     env = os.environ.copy()
Line 363:         "debut_utc": debut, "fin_utc": utc(),
Line 381:     env = os.environ.copy()
Line 509:             "debut_entrainement_utc": train_meta["debut_utc"],
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "offset": 341, "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py</path>
<type>file</type>
<content>
341: def entrainer(sortie_dir: pathlib.Path, pas: int = N_PAS) -> dict:
342:     prereg = sortie_dir / "preregistrement.md"
343:     if not prereg.exists():
344:         raise SystemExit("pré-enregistrement absent : lancer --etape preparer avant")
345:     corpus = sortie_dir / "corpus_train_augmente.jsonl"
346:     sortie = sortie_dir / "q28-diacritiques.pt"
347:     log = sortie_dir / "train.log"
348:     meta = sortie_dir / "train_meta.json"
349:     debut = utc()
350:     cmd = [
351:         python_gpu(), str(SFT), "--init", str(INIT_Q28), "--data", str(corpus),
352:         "--pas", str(pas), "--lot", str(LOT), "--lr", str(LR), "--device", "cuda",
353:         "--terminateur", "--sortie", str(sortie),
354:     ]
355:     env = os.environ.copy()
356:     env["CUDA_VISIBLE_DEVICES"] = "1"
357:     with log.open("w", encoding="utf-8") as f:
358:         f.write(f"start {debut}\ncommande: {' '.join(cmd)}\n")
359:         f.flush()
360:         subprocess.run(cmd, cwd=RACINE, env=env, stdout=f, stderr=subprocess.STDOUT, check=True)
361:         f.write(f"end {utc()}\n"
… [1857 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "old_string": "    env = os.environ.copy()\n    env[\"CUDA_VISIBLE_DEVICES\"] = \"1\"\n    with log.open(\"w\", encoding=\"utf-8\") as f:\n        f.write(f\"start {debut}\\ncommande: {' '.join(cmd)}\\n\")", "n … [334 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py", "old_string": "    env = os.environ.copy()\n    env[\"CUDA_VISIBLE_DEVICES\"] = \"1\"\n    with log.open(\"w\", encoding=\"utf-8\") as f:\n        f.write(f\"start {utc()}\\ncommande: {' '.join(cmd)}\\n\")", "n … [334 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n4_diacritiques.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution de l'entraînement via l'outil (GPU 1, 800 pas)

- **bash** `{"command": "python3 tools/n4_diacritiques.py --etape entrainer; rc=$?; echo \"exit=$rc\"; echo \"--- train.log\"; cat work/n4-diacritiques/train.log 2>/dev/null | tail -25; ls -la work/n4-diacritiques/q28-diacritiques.pt 2>&1", "description": "Lancer l'entraînement N4.13 sur GPU 1", "timeoutMs": 30 … [5 caractères tronqués]`

  ```
{"entrainement": {"debut_utc": "2026-12-18 16:46:03 UTC", "fin_utc": "2026-12-18 16:47:02 UTC", "prereg_sha256": "770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c", "commande": ["/home/stephane/gpu-env/bin/python", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py", "--init", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt", "--data", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/corpus_train_augmente.jsonl", "--pas", "800", "--lot", "4", "--lr", "0.0001", "--device", "cuda", "--terminateur", "--sortie", "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/q28-diacritiques.pt"], "cuda_visible_devices": "1", "sortie": "work/n4-diacritiques/q28-diacritiques.pt", "sortie_sha256": "c9ec4ced46c57cfb635843a5978bcb09caca44c94b4ebd0ce7fdc69b73d199a2", "log": "work/n4-diacritiques/train.log"}}
exit=0
--- train.log
start 2026-12-18 16:46:03 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py --init /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt --data /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-di
… [1030 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Évaluation base q28 et modèle N4.13 sur E80 et E160 (GPU 1)

- **bash** `{"command": "python3 tools/n4_diacritiques.py --etape evaluer; rc=$?; echo \"exit=$rc\"; echo \"--- eval logs\"; cat work/n4-diacritiques/eval_base_q28_e80.log; echo; cat work/n4-diacritiques/eval_q28-diacritiques.log", "description": "Évaluer base q28 et modèle entraîné", "timeoutMs": 600000}`

  ```
{"e80_exact": "78/80", "verdict": "POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)"}
exit=0
--- eval logs
start 2026-12-18 16:47:07 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/eval_base_q28_e80.json
[tenus_canonique] préfixe 0/80 · exact 0/80
end 2026-12-18 16:47:32 UTC

start 2026-12-18 16:47:32 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/q28-diacritiques.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/eval_q28-diacritiques.json
[tenus_canonique] préfixe 78/80 · exact 78/80
[tenus_deux_casses] préfixe 154/16
… [45 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des résultats par règle et des échecs restants

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\ns = json.loads(pathlib.Path('work/n4-diacritiques/synthese.json').read_text())\nfor cle in ('base_q28_e80', 'e80', 'e160'):\n    x = s[cle]\n    print(f\"== {cle}: exact {x['exact']} ({x['exact_pct']}%) prefixe {x['prefixe']} ({x['pre … [462 caractères tronqués]`

  ```
== base_q28_e80: exact 0/80 (0.0%) prefixe 0/80 (0.0%)
== e80: exact 78/80 (97.5%) prefixe 78/80 (97.5%)
   repete 10/10 10/10
   maj 9/10 9/10
   min 9/10 9/10
   deux 10/10 10/10
   parentheses 10/10 10/10
   guillemets 10/10 10/10
   crochets 10/10 10/10
   trois_fois 10/10 10/10
  echecs: 2
     maj 'Mets en majuscules : île' attendu 'ÎLE' obtenu 'ÊLE' prefixe False
     min 'Mets en minuscules : ÎLE' attendu 'île' obtenu 'éle' prefixe False
== e160: exact 153/160 (95.62%) prefixe 154/160 (96.25%)
   repete 20/20 20/20
   maj 18/20 18/20
   min 18/20 18/20
   deux 19/20 19/20
   parentheses 20/20 20/20
   guillemets 20/20 20/20
   crochets 20/20 20/20
   trois_fois 18/20 19/20
  echecs: 7
     maj 'Mets en majuscules : île' attendu 'ÎLE' obtenu 'ÊLE' prefixe False
     maj 'Mets en majuscules : ÎLE' attendu 'ÎLE' obtenu 'ÊLE' prefixe False
     min 'Mets en minuscules : île' attendu 'île' obtenu 'êle' prefixe False
     min 'Mets en minuscules : ÎLE' attendu 'île' obtenu 'éle' prefixe False
     deux 'Écris deux fois : ÎLE' attendu 'ÎLE ÎLE' obtenu 'ÊLE ÊLE' prefixe False
     trois_fois 'Écris trois fois : DÉSERT' attendu 'DÉSERT DÉSERT DÉSERT' obtenu 'DÉSERT DÉSERT DÉSERT DÉS
… [467 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tests verts puis génération du JSON strict de résultats

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques.py -q 2>&1 | tail -3; echo \"---\"; python3 tools/n4_diacritiques.py --etape rapport --tests-resultat \"7 passed\"; echo \"---\"; ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\np = pathlib.Path('reports/resultats-n4-13-diacritique … [513 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed in 3.34s
---
{"rapport": "reports/resultats-n4-13-diacritiques.json", "verdict": "POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)"}
---
JSON strict OK, cles: ['tache', 'ligne_roadmap', 'date_utc', 'pre_enregistrement', 'selection', 'corpus', 'dispositif', 'resultats', 'controles_negatifs', 'verdict', 'limites', 'tests', 'fichiers', 'sha256_fichiers']
verdict: POSITIF_N4_13 : exact(E80) = 78/80 (97.50 %) > 73/80 (91.25 %)
e80: 78/80 par regle {'repete': '10/10', 'maj': '9/10', 'min': '9/10', 'deux': '10/10', 'parentheses': '10/10', 'guillemets': '10/10', 'crochets': '10/10', 'trois_fois': '10/10'}
e160: 153/160
.......                                                                  [100%]
7 passed in 3.17s
  ```

### 🤖 Assistant

⏵ Vérification des préfixes par règle sur E160 pour le rapport

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\ns = json.loads(pathlib.Path('work/n4-diacritiques/synthese.json').read_text())\nfor r, v in s['e160']['par_regle'].items():\n    print(r, v['exact'], v['prefixe'])\nprint('sha prereg', __import__('hashlib').sha256(pathlib.Path('work/n … [336 caractères tronqués]`

  ```
repete 20/20 20/20
maj 18/20 18/20
min 18/20 18/20
deux 19/20 19/20
parentheses 20/20 20/20
guillemets 20/20 20/20
crochets 20/20 20/20
trois_fois 18/20 19/20
sha prereg 770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c
train_meta debut/fin 2026-12-18 16:46:03 UTC -> 2026-12-18 16:47:02 UTC
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict N4.13 (bloc 1 : verdict et résultats)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-13-diacritiques.md", "content": "# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80\n> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence … [4623 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-13-diacritiques.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des échecs, contrôles, limites et reproduction à la fiche

- **bash** `{"command": "cat >> reports/rapport-n4-13-diacritiques.md <<'MD'\n\n## 2. Échecs restants\n\nE80 (2 échecs, tous sur « île ») :\n- `Mets en majuscules : île` — attendu `ÎLE`, obtenu `ÊLE` (préfixe faux).\n- `Mets en minuscules : ÎLE` — attendu `île`, obtenu `éle` (préfixe faux).\n\nE160 (7 échecs, i … [3018 caractères tronqués]`

  ```
=== 10 premières lignes ===
# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80
> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques/q28-diacritiques.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160 ; base q28 0/80.
> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déterministe par fréquence décroissante puis ordre lexicographique dans `data/corpus_fr_train.txt`, hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (vérifié) ; pré-enregistrement horodaté avant entraînement (`work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f...`, écrit 1
… [1458 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation finale : tests verts, JSON strict et état git inchangé

- **bash** `{"command": "python3 -m pytest tools/tests/test_n4_diacritiques.py -q 2>&1 | tail -2; echo \"--- git status\"; git status --short; echo \"--- fichiers work\"; ls work/n4-diacritiques/; echo \"--- verif JSON strict\"; ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib\np=pathlib.Path('reports/result … [362 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed in 3.41s
--- git status
 M docs/README.md
 M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/pilotage/roadmap.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/parcours.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
 M reports/README.md
 M reports/rapport-
… [2280 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — N4.13 positif pré-enregistré : exact E80 = 78/80 (97,50 %), préfixe 78/80 ; référence N4.11 73/80 (91,25 %) ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %) ; base q28 0/80 ; fuite 0 ; échecs restants E80 … [2104 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — N4.13 positif pré-enregistré : exact E80 = 78/80 (97,50 %), préfixe 78/80 ; référence N4.11 73/80 (91,25 %) ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %) ; base q28 0/80 ; fuite 0 ; échecs restants E80 : 2 sur « île » (maj ÎLE→ÊLE, min ÎLE→éle) ; 5/7 échecs N4.11 corrigés.
2. fichiers — tools/n4_diacritiques.py ; tools/tests/test_n4_diacritiques.py ; reports/rapport-n4-13-diacritiques.md ; reports/resultats-n4-13-diacritiques.json ; work/n4-diacritiques/ (corpus_train_augmente.jsonl 1264 paires, preregistrement.md, manifeste.json, q28-diacritiques.pt, eval_*.json, synthese.json).
3. mesure — python3 tools/n4_diacritiques.py --etape preparer puis CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape entrainer (sft_natif.py --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur) puis --etape evaluer (work/n4-sft-142m/eval_split.py, greedy 32 o) → base 0/80, E80 78/80 exact/préfixe, E160 153/160 exact (154/160 préfixe), par règle E80 : repete 10/10, maj 9/10, min 9/10, deux 10/10, parentheses 10/10, guillemets 10/10, crochets 10/10, trois_fois 10/10 ; tests 7 passed.
4. contrôle négatif — base q28 non entraînée 0/80 (0/80 préfixe) ; fuite des 10 mots tenus 0 occurrence (sous-chaîne insensible à la casse) sur les 1264 paires ; 30 mots sélectionnés uniques/accentués hors vus/tenus et sous-chaînes.
5. ce qui pourrait le rendre faux — un seul seed, un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires / 10 mots tenus fixés (1 item = 1,25 point), un seul run, évaluation greedy 32 octets ; sélection top-30 fréquence sans î/ç/ù ; score non testé multi-seed.
6. limites — non testé : généralisation zéro-shot des règles, stabilité multi-seed, autres corpus/tailles, transfert isolé par accent ; pré-enregistrement 16:45:21 UTC, entraînement 16:46:03–16:47:02 UTC, sha256 prereg 770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c.
7. prochaine action — tester un second seed et/ou une sélection incluant î (pré-enregistrée séparément) pour cibler « île » ; ne pas requalifier ce run.
8. diff d'état — en-cours : N4.13 positif pré-enregistré, 78/80 exact E80 (97,50 %) vs 73/80 N4.11, E160 153/160, base 0/80, fuite 0 ; 2 échecs restants sur île ; rapport/JSON/tests livrés, aucun commit.
9. commit — aucun (pas de git add).
10. blocage — aucun.

