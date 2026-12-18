# Session DSH — relecture

- identifiant : `28a700c4-7d6d-447d-8127-67fa45404823`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:19:13
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome très bornée, échéance 45 min, contexte léger (ne lis PAS de gros rapports en entier : 60 premières lignes maximum par fichier).

OBJECTIF : sur N1 neural, tester si restreindre le décodage aux **rôles connus** (vocabulaire neutre des rôles de N1 surface, ex. sujet/objet/agent/… — découvre-le dans `tools/modele_natif_3niveaux.py` ou les données) améliore l'exact/F1 sur les **61 phrases réelles**, sans réentraînement. Le rapport `reports/rapport-n1-neural-decode.md` a montré que la grammaire RSN1 générique ne gagne pas (greedy standard 9/61 exact, F1 0,4308 ; contraint 8/61, F1 0,3730) et propose « explorer un décodage par rôles (slots) ». Lis seulement : `reports/rapport-n1-neural-decode.md` (60 premières lignes), `tools/n1_neural_decode.py` (les fonctions utiles), `reports/rapport-n1-neural-naturel-10x.md` (30 premières lignes), et inspecte `work/n1-neural/ckpt/` + les jeux de test réels (`work/n1-neural/ckpt` ou `work/n1-naturel-10x/test_reel_64_norm.jsonl`).

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n1_decodage_roles.py`, `tools/tests/test_n1_decodage_roles.py`, `reports/rapport-n1-decodage-roles.md`, `reports/n1-decodage-roles.json`, `work/n1-roles/`. Ne modifie aucun fichier existant, ne commite pas, ne fais pas `git add`. Utilise `~/gpu-env/bin/python` avec `CUDA_VISIBLE_DEVICES=1` (GPU 1) ou CPU si GPU occupé ; jamais GPU 0.

LIVRABLE : (1) outil qui charge le meilleur checkpoint naturel publié (24k ou celui du rapport de décodage, documente son nom/sha256) et compare sur les 61 réelles : greedy standard (doit retrouver ~9/61 exact, F1 ~0,431 ; sinon signale l'écart) vs greedy contraint avec masque de rôles autorisés (et, si simple, variante où `forme`/`cible` sont aussi contraintes à des sous-chaînes/octets de l'entrée) ; métriques exact, parse, F1, durée ; (2) contrôles négatifs : rôles hors vocabulaire refusés, chaîne malformée refusée, JSON strict sans NaN ; (3) test(s) unitaires rapides du masque/automate ; (4) fiche verdict honnête (positif ou négatif nommé) + JSON ; (5) ne prétends pas d'amélioration si le chiffre n'est pas là.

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

⏵ Exploration du dépôt et lecture ciblée des rapports et outils.

- **bash** `{"command": "ls -la work/n1-neural/ckpt/ 2>/dev/null | head -40; echo \"---\"; ls -la work/n1-naturel-10x/ 2>/dev/null | head -30; echo \"---\"; ls -la tools/n1_neural_decode.py tools/modele_natif_3niveaux.py 2>/dev/null", "description": "List checkpoints and test data files"}`

  ```
total 17859384
drwxr-xr-x. 1 stephane stephane      3728 17 déc 14:55 .
drwxr-xr-x. 1 stephane stephane      1866 17 déc 15:34 ..
-rw-r--r--. 1 stephane stephane 137249203 15 déc 21:46 34m_extra_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2594 15 déc 21:46 34m_extra_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 137249203 15 déc 19:31 34m_grand_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2590 15 déc 19:31 34m_grand_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 137248341 15 déc 18:41 34m_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2581 15 déc 18:41 34m_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 137249602 15 déc 20:06 34m_qa_grand_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2600 15 déc 20:06 34m_qa_grand_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 137249203 15 déc 23:01 34m_riche_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2591 15 déc 23:01 34m_riche_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 567785907 15 déc 21:33 q28_extra_l1_4000.pt
-rw-r--r--. 1 stephane stephane      2605 15 déc 21:33 q28_extra_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 567785907 15 déc 21:42 q28_extra_l1_8000.pt
-rw-r--r--. 1 stephane stephane      4946 15 déc 21:42 q28
… [3215 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-neural-decode.md", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-neural-naturel-10x.md", "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-neural-decode.md</path>
<type>file</type>
<content>
1: # N1 neural — décodage structuré RSN1 : la grammaire sécurise, ne gagne pas
2: 
3: **Ligne N** · **Verdict** : ⚠️ **négatif nommé** — le décodage contraint par la grammaire RSN1
4: (greedy masqué) et le beam largeur 2 gardent un **parse 100 %** mais **ne battent pas** le greedy
5: standard : **8/61 exact** (13,1 %) contre **9/61** (14,75 %), F1 **0,373 / 0,378** contre **0,431**,
6: pour un coût ~1,0× / ~1,9×. La grammaire empêche les sorties malformées (déjà 0/61 ici) ; elle ne
7: change pas le contenu sémantique choisi par le modèle.
8: 
9: ## Dispositif
10: 
11: - **Automate** [`../tools/n1_neural_decode.py`](../tools/n1_neural_decode.py) : préfixe `RSN1|`
12:   forcé, champs `role=forme>cible`, séparateur `;`, fin `\n` ; masque des octets autorisés à chaque
13:   pas (champs non vides, séparateurs interdits dans les champs, newline seulement en fin) ;
14:   `greedy_contraint`, `beam` (largeur 2 ici), et `evaluer` (exact, parse, F1 des faits).
15: - **Modèle** : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (142 M q28, N1 gabarits +
16:   na
… [1769 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-neural-naturel-10x.md</path>
<type>file</type>
<content>
1: # N1 neural sur texte naturel 10× — corpus multi-sources, mélange synthétique et 13/61 réelles
2: 
3: **Ligne N** · **Verdict** : ⚠️ **critère 50 % exact / F1 0,5 toujours non atteint** — mais le
4: 32 000 pas (`lr 2e-5`) **franchit le seuil F1 sur les 61 réelles (0,5046)** et porte la littérature
5: à **32/300 (10,67 %, F1 0,380)** et l'externe à **33/500 (6,6 %, F1 0,354)**, au prix de
6: l'exact réel (11/61 = 18,03 % contre 13/61 = 21,31 % à 24k). Les gabarits restent à **96–99 %**.
7: Le seuil 50 % exact est loin ; le N1 classique reste le défaut. **Décision : pas d'intégration
8: par défaut**, garder les checkpoints comme candidats et adapter le repli.
9: 
10: ## Dispositif
11: 
12: - **Corpus** [`../tools/n1_neural_naturel.py`](../tools/n1_neural_naturel.py) (`corpus-naturel`) :
13:   **45 000 train** (littérature propre 41 736 + littérature 246 + Wikipédia FR 3 018), **1 000 val**,
14:   **1 000 test** (littérature), **500 test_externe** (presse 47, ONU 5, UDHR 10, `corpus_fr_val` 60,
15:   Wikipédia **378** de 135 documents tenus à l'écart par
… [1488 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_decode.py"}`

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
… [10081 caractères tronqués]
  ```

- **bash** `{"command": "head -c 1200 work/n1-naturel-10x/test_reel_64_norm.jsonl; echo; echo \"--- lines:\"; wc -l work/n1-naturel-10x/test_reel_64_norm.jsonl; echo \"--- ckpt list nat:\"; ls -la work/n1-neural/ckpt/ | grep -E 'nat|reel|decode' ", "description": "Inspect real test set and checkpoints"}`

  ```
{"id": "reel-00", "texte": "Le chat de la voisine qui dort sur le toit se réveille.", "corps": [{"type": "predication", "role": "agent", "forme": "le chat", "cible": "réveille"}, {"type": "predication", "role": "possession", "forme": "de la voisine", "cible": "réveille"}, {"type": "predication", "role": "predicat", "forme": "se réveille", "cible": "voisine"}, {"type": "predication", "role": "qualite", "forme": "qui dort sur le toit", "cible": "voisine"}, {"type": "predication", "role": "qualite", "forme": "qui dort sur le toit se réveille", "cible": "réveille"}], "compact": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualite=qui dort sur le toit se réveille>réveille", "template": "reel"}
{"id": "reel-01", "texte": "J'ai vu l'homme avec le télescope.", "corps": [{"type": "predication", "role": "agent", "forme": "j'ai", "cible": "vu"}, {"type": "predication", "role": "attribut", "forme": "avec le télescope", "cible": "vu"}, {"type": "predication", "role": "patient", "forme": "l'homme", "cible": "vu"}], "compact": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu", "te
--- lines:
61
… [2336 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"role|ROLE|roles|RSN1|RefusSurface|lire_compact\" tools/modele_natif_3niveaux.py | head -60; echo \"---\"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>/dev/null", "description": "Find role vocabulary and check GPU status"}`

  ```
47:ROLES_CONNUES = ("agent", "patient", "lieu", "predicat", "destinataire", "temps",
63:class RefusSurface(ValueError):
76:            raise RefusSurface("surface vide")
87:                     "role": normaliser(meta.get("role") or e.type),
90:            if not corps["role"] or not corps["forme"]:
101:            raise RefusSurface("aucune prédication")
102:        return sorted(preds, key=lambda x: (x["corps"]["role"], x["corps"]["forme"], x["corps"]["cible"]))
106:            raise RefusSurface("aucune prédication à rendre")
108:        for b in sorted(corps_list, key=lambda x: (x["role"], x["forme"], x["cible"])):
109:            for k in ("role", "forme", "cible"):
112:                    raise RefusSurface(f"champ interdit ({k})")
113:            lignes.append(f"{b['role']}\t{b['forme']}\t{b['cible']}")
119:            raise RefusSurface("en-tête canonique absent")
126:                raise RefusSurface(f"ligne {i} mal formée")
127:            out.append({"type": "predication", "role": normaliser(ch[0]),
130:            raise RefusSurface("aucune prédication dans la surface canonique")
131:        return sorted(out, key=lambda x: (x["role"], x["forme"], x["cible"]))
135:    
… [2774 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nroles=collections.Counter(); cibles=collections.Counter()\nfor line in open('work/n1-naturel-10x/test_reel_64_norm.jsonl', encoding='utf-8'):\n    r=json.loads(line)\n    for x in r['corps']:\n        roles[x['role']]+=1; cibles[x['cible']]+= … [200 caractères tronqués]`

  ```
ROLES 20 [('agent', 62), ('predicat', 25), ('qualite', 14), ('groupe_nominal', 14), ('temps', 10), ('complement', 7), ('destinataire', 6), ('patient', 5), ('contenu', 5), ('lieu', 4), ('theme', 4), ('cause', 4), ('but', 3), ('possession', 2), ('hypothese', 2), ('attribut', 1), ('concession', 1), ('maniere', 1), ('moyen', 1), ('consequence', 1)]
CIBLES 63 [('fait', 10), ('parlé', 8), ('travaille', 6), ('crois', 6), ('ferme', 6), ('vu', 5), ('livre', 5), ('reste', 5), ('partirons', 5), ('porte', 5), ('lit', 5), ('dit', 4), ('part', 4), ('sais', 4), ('parti', 4)]
  ```

- **bash** `{"command": "sha256sum work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt; echo \"---\"; ls tools/tests/ | head -30; echo \"---\"; python3 -c \"import json; d=json.load(open('work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json')); pri … [77 caractères tronqués]`

  ```
6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252  work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt
ce70c67323a72b67d429bac1cae924a1ccb232b7a07fec9c3a4d1fd0518df095  work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt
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
test_a62_routage_appris.py
test_banc_palier1_v4.py
test_banc_performance.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_neural_adapter.py
test_n1_neural_decode.py
---
['sortie', 'init', 'train', 'pas', 'lot', 'lr', 'maxlen', 'seed', 'paires', 'duree_s', 'pertes']
  ```

- **bash** `{"command": "sed -n '35,70p' tools/modele_natif_3niveaux.py; echo \"--- compact:\"; grep -n \"def lire_compact\" -A 30 tools/n1_neural_rsn.py | head -50; echo \"--- roles data:\"; python3 - <<'EOF'\nimport json, collections, pathlib\nfor f in ['work/n1-naturel-10x/test_reel_64_norm.jsonl','work/n1-n … [711 caractères tronqués]`

  ```
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import tools.bloc_linguistique as bl  # noqa: E402
from tools.moteur_pensee import MoteurRSN  # noqa: E402
from tools.rsn import canonicaliser  # noqa: E402
from tools.rsn_interface import (  # noqa: E402
    RSNBase, RSNFlou, RSNFormel, RSNNatif, RSNProvenance, conformite,
)

GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
HEADER = "RSN-PREDICATIONS v1"
ROLES_CONNUES = ("agent", "patient", "lieu", "predicat", "destinataire", "temps",
                 "possession", "theme", "but", "moyen", "groupe nominal")


def normaliser(texte: str) -> str:
    s = unicodedata.normalize("NFC", str(texte)).strip().lower()
    s = re.sub(r"[.,!?;:]+$", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def empreinte(obj) -> str:
    c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(c.encode("utf-8")).hexdigest()


class RefusSurface(ValueError):
    pass


class N1Surface:
    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""

--- compact:
133:de
… [2017 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/tests/test_n1_neural_decode.py; echo \"--- ckpt path decode data:\"; ls -la work/n1-neural/ckpt/test_reel* 2>/dev/null; ls -la work/n1-naturel-10x/test_reel_64_norm.jsonl", "description": "Read existing decode tests and data paths"}`

  ```
#!/usr/bin/env python3
"""test_n1_neural_decode.py — automate de grammaire RSN1 et masque d'octets (sans torch)."""
import pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
from tools.n1_neural_decode import depart, transition, alimenter, valide, masque

def main():
    bons = [b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
            b"RSN1|agent=la fille>mange;patient=une pomme>fille\n",
            b"RSN1|qualite=que la porte soit ouverte>est\n"]
    mauvais = [b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
               b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
               b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n"]
    for s in bons:
        assert valide(s), s
        etat = depart()
        for b in s:
            assert b in masque(etat), (s, b, etat)
            etat = transition(etat, b)
            assert etat is not None
    for s in mauvais:
        assert not valide(s), s
    # masque : le préfixe est forcé
    m = masque(depart())
    assert m == [ord("R")]
    e = alimenter(depart(), b"RSN1|")
    assert e == ("role", 0)
    assert ord(
… [612 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor f in ['work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json','work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt.json']:\n    d=json.load(open(f))\n    print(f)\n    for k in ('init','train','pas','lr','maxlen','paires','duree_s'):\n        i … [357 caractères tronqués]`

  ```
work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json
  init : work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt
  train : work/n1-neural/corpus_naturel_grand/train_mix.jsonl
  pas : 16000
  lr : 5e-05
  maxlen : 272
  paires : 16000
  duree_s : 2255.5
  pertes last: [{'pas': 15900, 'perte': 0.1078, 's': 2241.3}, {'pas': 16000, 'perte': 0.0662, 's': 2255.1}]
work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt.json
  init : work/n1-neural/ckpt/q28_grand_lr5e5_16000.pt
  train : work/n1-naturel-10x/train_mix10.jsonl
  pas : 24000
  lr : 5e-05
  maxlen : 300
  paires : 44000
  duree_s : 4542.5
  pertes last: [{'pas': 23900, 'perte': 0.0547, 's': 4526.9}, {'pas': 24000, 'perte': 0.0542, 's': 4542.1}]
--- GPU free check
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\n# scan all 45k roles frequency in norm train? quick\nroles=collections.Counter()\nwith open('work/n1-naturel-10x/train_norm_mix.jsonl', encoding='utf-8') as f:\n    for l in f:\n        r=json.loads(l)\n        for x in r.get('corps',[]): rol … [411 caractères tronqués]`

  ```
22 ['agent', 'attribut', 'but', 'cause', 'complement', 'concession', 'consequence', 'contenu', 'destinataire', 'groupe_nominal', 'hypothese', 'instrument', 'lieu', 'maniere', 'moyen', 'patient', 'possession', 'predicat', 'qualite', 'source', 'temps', 'theme']
dict_keys(['id', 'texte', 'corps', 'compact', 'template'])
RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=q
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections, pathlib\nfor f in ['work/n1-neural/corpus_naturel_grand/train_mix.jsonl','work/n1-neural/corpus_naturel_grand/test_reel_64.jsonl','work/n1-naturel-10x/train_mix10.jsonl']:\n    p=pathlib.Path(f)\n    print('==',f, p.exists(), p.stat().st_size … [536 caractères tronqués]`

  ```
== work/n1-neural/corpus_naturel_grand/train_mix.jsonl True 10384659
24 [('agent', 3254), ('predicat', 2489), ('patient', 2174), ('theme', 1496), ('qualite', 830), ('destinataire', 749), ('groupe nominal', 745), ('complément', 718), ('possession', 661), ('lieu', 623), ('qualité', 529), ('contenu', 391), ('temps', 389), ('but', 382), ('cause', 180), ('complement', 174), ('hypothese', 166), ('moyen', 155), ('instrument', 58), ('maniere', 51), ('attribut', 29), ('concession', 17), ('source', 5), ('consequence', 1)]
== work/n1-neural/corpus_naturel_grand/test_reel_64.jsonl False 
== work/n1-naturel-10x/train_mix10.jsonl True 32282623
24 [('agent', 3582), ('predicat', 2851), ('patient', 2237), ('theme', 1622), ('destinataire', 835), ('lieu', 812), ('qualite', 801), ('groupe nominal', 748), ('complément', 719), ('possession', 660), ('qualité', 467), ('temps', 385), ('contenu', 377), ('but', 350), ('complement', 188), ('moyen', 178), ('hypothese', 140), ('cause', 138), ('instrument', 74), ('maniere', 64), ('concession', 18), ('attribut', 14), ('source', 4), ('consequence', 3)]
--- test_reel raw keys
work/n1-neural/ckpt/q28_reel_only_lr5e5_8000.pt
work/n1-neural/ckpt/q28_reel_only_lr5e5_80
… [911 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n1-neural/corpus_naturel_grand/ 2>/dev/null | head -20; echo \"---\"; python3 - <<'EOF'\nimport json\nfor line in open('work/n1-neural/corpus_naturel_grand/test_reel_64.jsonl' if __import__('pathlib').Path('work/n1-neural/corpus_naturel_grand/test_reel_64.jsonl').exists() el … [202 caractères tronqués]`

  ```
total 21216
drwxr-xr-x. 1 stephane stephane      142 16 déc 11:15 .
drwxr-xr-x. 1 stephane stephane     1866 17 déc 15:34 ..
-rw-r--r--. 1 stephane stephane     1039 16 déc 11:15 corpus.json
-rw-r--r--. 1 stephane stephane   331161 16 déc 11:15 test.jsonl
-rw-r--r--. 1 stephane stephane     3974 16 déc 11:15 test_udhr.jsonl
-rw-r--r--. 1 stephane stephane 10663172 16 déc 11:15 train.jsonl
-rw-r--r--. 1 stephane stephane 10384659 16 déc 11:15 train_mix.jsonl
-rw-r--r--. 1 stephane stephane   331000 16 déc 11:15 val.jsonl
---
Le chat de la voisine qui dort sur le toit se réveille. | RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=q
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib\nfor f in ['work/n1-neural/evals/q28_nat_grand_continue_reel64.json','reports/n1-neural-decode.json']:\n    p=pathlib.Path(f); print('==',f,p.exists())\n    if p.exists():\n        d=json.load(open(f))\n        print(str(d)[:1500])\nEOF", "descrip … [54 caractères tronqués]`

  ```
== work/n1-neural/evals/q28_nat_grand_continue_reel64.json True
{'modele': 'work/n1-neural/ckpt/q28_nat_grand_continue_24000.pt', 'data': 'work/n1-neural/test_reel_64.jsonl', 'parametres': 141935400, 'n': 61, 'exact': 4, 'exact_taux': 0.0656, 'parse': 61, 'parse_taux': 1.0, 'faits_tp': 67, 'faits_fp': 100, 'faits_fn': 105, 'f1_faits': 0.3953, 'par_template': {'reel': {'n': 61, 'exact': 4, 'parse': 61, 'exact_taux': 0.0656, 'parse_taux': 1.0}}, 'echecs': [{'id': 'reel-00', 'texte': 'Le chat de la voisine qui dort sur le toit se réveille.', 'attendu': 'RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille', 'obtenu': 'RSN1|agent=le chat>réveille;qualite=qui dort sur le toit se réveille>voisine;qualité=qui dort sur le toit se>réveille', 'parse': True}, {'id': 'reel-01', 'texte': "J'ai vu l'homme avec le télescope.", 'attendu': "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu", 'obtenu': "RSN1|attribut=avec le télescope>vu;moyen=avec le télescope>vu;patient=l'homme>vu;predicat=avec le télescope>vu", 'parse': True}, {'id': 'reel-02', 'texte': "L
… [1902 caractères tronqués]
  ```

- **bash** `{"command": "find work -maxdepth 3 -name 'test_reel_64*' -o -maxdepth 3 -name '*reel64*' 2>/dev/null | head -30; echo \"---\"; grep -rn \"test_reel_64\" tools/n1_neural*.py | head -20", "description": "Locate real test files and usage"}`

  ```
work/n1-neural/evals/q28_grand_lr5e5_16000_reel64.json
work/n1-neural/evals/q28_riche_l1_8000_reel64.json
work/n1-neural/evals/34m_riche_l1_4000_reel64.json
work/n1-neural/evals/q28_riche_lr5e5_16000_reel64.json
work/n1-neural/evals/base_q28_reel64_g1.json
work/n1-neural/evals/base_q28_reel64.json
work/n1-neural/evals/q28_nat_mix_reel64.json
work/n1-neural/evals/q28_nat_continue_reel64.json
work/n1-neural/evals/q28_nat_grand_continue_reel64.json
work/n1-neural/evals/q28_nat_grand_mix_reel64.json
work/n1-neural/evals/q28_reel_only_reel64.json
work/n1-neural/evals/q28_reel_mix_reel64.json
work/n1-neural/evals/q28_nat_grand_continue_mix_reel64.json
work/n1-neural/evals/q28_nat_grand_mix_lr1e4_reel64.json
work/n1-neural/evals/q28_nat10_base_mix_reel64_quick.json
work/n1-neural/evals/q28_nat10_base_mix_reel64.json
work/n1-neural/evals/q28_nat10_continue_mix_reel64.json
work/n1-neural/evals/q28_nat10_norm_reel64.json
work/n1-neural/evals/q28_nat10_norm16_reel64.json
work/n1-neural/evals/q28_nat10_32k_reel64.json
work/n1-neural/logs/q28_grand_lr5e5_16000_reel64.log
work/n1-neural/logs/q28_riche_l1_8000_reel64.log
work/n1-neural/logs/34m_riche_l1_4000_reel64.log
work/n1-neural/logs/q28_ric
… [429 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/n1-neural/ | head -30; echo \"---\"; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n1-neural-decode.json'))\nprint(d.keys())\nprint(d['resultats']['standard'].keys())\nfor k,v in d['resultats'].items():\n    print(k, {kk:v[kk] for kk in ('data','n','exact','exact … [398 caractères tronqués]`

  ```
total 236
drwxr-xr-x. 1 stephane stephane  1866 17 déc 15:34 .
drwxr-xr-x. 1 stephane stephane  8010 18 déc 11:14 ..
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
-rwxr-xr-x. 1 stephane stephane  2510 15 déc 19:38 chaine-qa.sh
-rwxr-xr-x. 1 stephane stephane  2296 16 déc 12:32
… [1735 caractères tronqués]
  ```

- **bash** `{"command": "ls work/n1-neural/ | grep -i reel; find work -name 'test_reel*' 2>/dev/null; echo \"---\"; find . -path ./node_modules -prune -o -name '*reel_64*' -print 2>/dev/null | head -30; echo \"--- reports json full\"; python3 -c \"import json; d=json.load(open('reports/n1-neural-decode.json')); … [116 caractères tronqués]`

  ```
chaine-reel.sh
corpus_reel
reel0.done
reel1.done
reel.pid
test_reel_64.jsonl
work/n1-neural/test_reel_64.jsonl
work/n1-naturel-10x/test_reel_64_norm.jsonl
---
./work/n1-neural/test_reel_64.jsonl
./work/n1-naturel-10x/test_reel_64_norm.jsonl
--- reports json full
['grammaire refuse 9 chaînes malformées (préfixe, champs vides, double ;, newline avant fin, texte après fin)', 'greedy standard a déjà parse 61/61 et exact 9/61 ; la contrainte ne peut pas améliorer le contenu sémantique']
NÉGATIF : le décodage contraint garde parse 100 % mais perd 1 exact (8/61 vs 9/61) et baisse le F1 (0,373 vs 0,431) ; le beam largeur 2 reste à 8/61 (F1 0,378) et coûte ~2× plus longtemps. La grammaire sécurise la syntaxe (déjà acquise par le modèle) sans améliorer le sens.
  ```

- **bash** `{"command": "grep -n \"ROLES\\|roles\" tools/n1_neural_rsn.py | head -40; echo \"---\"; sed -n '1,80p' tools/n1_neural_rsn.py", "description": "Inspect n1_neural_rsn role normalization"}`

  ```
81:ROLES_ATTENDUS = {
218:    roles = {c["role"] for c in corps}
219:    attendus = ROLES_ATTENDUS[template]
220:    if roles != attendus:
222:    if len(corps) != len(roles):  # doublon de rôle : on écarte
226:            "roles": sorted(roles), "template": template}
455:                           "corps": corps, "roles": sorted({c["role"] for c in corps}),
509:                           "corps": corps, "roles": sorted({c["role"] for c in corps}),
---
#!/usr/bin/env python3
"""n1_neural_rsn.py — N1 neural : le natif q28 apprend surface → RSN (format compact).

LE BUT. Le modèle natif à trois niveaux utilise le bloc de langue classique en N1. Ici on
prépare le **remplacement neural** : un corpus synthétique de phrases simples, leur RSN
neutre (prédications `role/forme/cible`), et un SFT de `drave-n0` (q28 142 M / 34 M) sur
`Q: phrase\\nR: RSN1|role=forme>cible;...` avec terminateur `\\n`.

CE QUI EST MESURÉ. Le corpus (par gabarit), l'apprentissage (perte), et sur des jeux tenus à
l'écart — aléatoire, lexical (mots jamais vus), gabarit tenu (sans `est_lieu`) — le taux de
sorties parsables, l'exactitude structurelle et le F1 des faits (role, forme, cible), avec la
référence classiqu
… [4467 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nfor f in ['work/n1-neural/test_reel_64.jsonl','work/n1-naturel-10x/test_reel_64_norm.jsonl']:\n    roles=collections.Counter(); texts=[]\n    for line in open(f, encoding='utf-8'):\n        r=json.loads(line); texts.append(r['texte'])\n       … [537 caractères tronqués]`

  ```
== work/n1-neural/test_reel_64.jsonl lignes 61 roles 21
[('agent', 62), ('predicat', 25), ('groupe nominal', 14), ('temps', 10), ('qualite', 7), ('qualité', 7), ('complément', 7), ('destinataire', 6), ('patient', 5), ('contenu', 5), ('lieu', 4), ('theme', 4), ('cause', 4), ('but', 3), ('possession', 2), ('hypothese', 2), ('attribut', 1), ('concession', 1), ('maniere', 1), ('moyen', 1), ('consequence', 1)]
sample compact RSN1|agent=i>already
== work/n1-naturel-10x/test_reel_64_norm.jsonl lignes 61 roles 20
[('agent', 62), ('predicat', 25), ('qualite', 14), ('groupe_nominal', 14), ('temps', 10), ('complement', 7), ('destinataire', 6), ('patient', 5), ('contenu', 5), ('lieu', 4), ('theme', 4), ('cause', 4), ('but', 3), ('possession', 2), ('hypothese', 2), ('attribut', 1), ('concession', 1), ('maniere', 1), ('moyen', 1), ('consequence', 1)]
sample compact RSN1|agent=i>already
same texts: True 61 61
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, collections\nroles=collections.Counter()\nfor l in open('work/n1-neural/corpus_naturel_grand/train_mix.jsonl', encoding='utf-8'):\n    r=json.loads(l)\n    for x in r.get('corps',[]): roles[x['role']]+=1\nprint(len(roles), sorted(roles))\nEOF\necho \"---  … [216 caractères tronqués]`

  ```
24 ['agent', 'attribut', 'but', 'cause', 'complement', 'complément', 'concession', 'consequence', 'contenu', 'destinataire', 'groupe nominal', 'hypothese', 'instrument', 'lieu', 'maniere', 'moyen', 'patient', 'possession', 'predicat', 'qualite', 'qualité', 'source', 'temps', 'theme']
--- test_n1_neural_decode run?
2.11.0+cu130 True 2
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nraw=set(); normf=set()\nfor l in open('work/n1-neural/corpus_naturel_grand/train_mix.jsonl', encoding='utf-8'):\n    r=json.loads(l)\n    for x in r.get('corps',[]): raw.add(x['role'])\nfor l in open('work/n1-naturel-10x/train_norm_mix.jsonl', encoding='u … [360 caractères tronqués]`

  ```
25
['agent', 'attribut', 'but', 'cause', 'complement', 'complément', 'concession', 'consequence', 'contenu', 'destinataire', 'groupe nominal', 'groupe_nominal', 'hypothese', 'instrument', 'lieu', 'maniere', 'moyen', 'patient', 'possession', 'predicat', 'qualite', 'qualité', 'source', 'temps', 'theme']
missing raw test? set()
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de décodage avec masque de rôles et contrôles négatifs.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_decodage_roles.py — décodage N1 neural contraint par un vocabulaire de rôles.\n\nTeste, sans réentraînement, si restreindre le décodage aux **rôles connus** de N1\ … [15664 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Création des tests unitaires du masque de rôles et de l'automate.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_decodage_roles.py — masque de rôles connus, automate et JSON strict (sans torch).\"\"\"\nimport pathlib\nimport sys\n\nRACINE = pathlib.Path(__file … [4999 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", "old_string": "    bons = [\n        b\"RSN1|agent=le chat>dort;predicat=dort>chat\\n\",\n        b\"RSN1|qualité=qui dort sur le toit>réveille\\n\",\n        b\"RSN1|groupe nominal=le chat>dort\\n … [757 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", "old_string": "    print(\"décodage par rôles : 5 valides, 4 rôles inconnus + 12 malformées refusés, \"\n          \"masque/octets/JSON strict OK\")", "new_string": "    print(\"décodage par rôles  … [104 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Test unitaire puis lancement de la mesure complète sur GPU 1.

- **bash** `{"command": "python3 tools/tests/test_n1_decodage_roles.py", "description": "Run fast unit tests for role automaton"}`

  ```
[stderr]
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", line 27
    b"RSN1|qualité=qui dort sur le toit>réveille\n",
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: bytes can only contain ASCII literal characters
[exit code: 1]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py", "old_string": "    valides = [\n        b\"RSN1|agent=le chat>dort;predicat=dort>chat\\n\",\n        b\"RSN1|qualité=qui dort>réveille\\n\",\n        b\"RSN1|groupe nominal=le chat>dort\\n\",\n    ]", "new_st … [210 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_decodage_roles.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py", "old_string": "    bons = [\n        b\"RSN1|agent=le chat>dort;predicat=dort>chat\\n\",\n        b\"RSN1|qualité=qui dort sur le toit>réveille\\n\",\n        b\"RSN1|groupe nominal=le chat>dort\\n … [355 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_decodage_roles.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_decodage_roles.py", "description": "Run fast unit tests for role automaton"}`

  ```
décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, masque/octets/JSON strict OK
  ```

- **bash** `{"command": "mkdir -p work/n1-roles && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --modes standard,roles,roles_octets --limite 61 --max-octets 320 --device cuda --jso … [190 caractères tronqués]`

  ```
started background job bash-2107
  ```

- **bash** `{"command": "git status --short | head -20", "description": "Check working tree status"}`

  ```
M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
  ```

- **job_output** `{"job_id": "bash-2107", "wait": true, "timeout_ms": 120000}`

  ```
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
{"mode": "roles", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.373, "duree_s": 34.2}
{"mode": "roles_octets", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.373, "duree_s": 34.3}
{"modele_sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "controles_tout_ok": true}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Analyse des sorties comparées et vérification des contrôles négatifs.

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n1-decodage-roles.json'))\nprint('keys',list(d.keys()))\nprint('controles', d['controles_negatifs'])\nfor mode in ('standard','roles','roles_octets'):\n    r=d['resultats'][mode]\n    print(mode, {k:r[k] for k in ('n','exact','pa … [1473 caractères tronqués]`

  ```
keys ['schema', 'version', 'ligne', 'modele', 'modele_sha256', 'data', 'roles_vocabulaire', 'roles_n', 'max_octets', 'controles_negatifs', 'resultats']
controles {'roles_inconnus_refuses': True, 'malformees_refusees': True, 'valides_acceptees': True, 'prefixe_force': True, 'role_hors_vocab_refuse_au_masque': True, 'json_nan_refuse': True, 'json_infinity_refuse': True, 'json_strict_ok': True, 'exemples_inconnus': ['RSN1|sujet=le chat>dort', 'RSN1|objet=le chat>dort', 'RSN1|role_inconnu=le chat>dort', 'RSN1|agentx=le chat>dort'], 'masque_role_vide_taille': 13, 'tout_ok': True}
standard {'n': 61, 'exact': 9, 'parse': 61, 'f1_faits': 0.4308, 'tp': 70, 'fp': 83, 'fn': 102, 'duree_s': 39.3}
roles {'n': 61, 'exact': 8, 'parse': 61, 'f1_faits': 0.373, 'tp': 58, 'fp': 81, 'fn': 114, 'duree_s': 34.2}
roles_octets {'n': 61, 'exact': 8, 'parse': 61, 'f1_faits': 0.373, 'tp': 58, 'fp': 81, 'fn': 114, 'duree_s': 34.3}
echecs standard ids ['reel-00', 'reel-01', 'reel-03', 'reel-04', 'reel-05', 'reel-06', 'reel-07', 'reel-08']
echecs roles ids ['reel-00', 'reel-01', 'reel-02', 'reel-04', 'reel-05', 'reel-06', 'reel-07', 'reel-08']
n preds 61 61 61
std vs roles different outputs: 39 ['reel-00', 'ree
… [1884 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche verdict négatif et vérification finale.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-roles.md", "content": "# N1 neural — restreindre le décodage aux rôles connus ne gagne pas\n\n**Ligne N** · **Verdict** : ⚠️ **négatif nommé** — sur les 61 phrases réelles, le greedy\nstandard retrouve **9/61  … [4131 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-decodage-roles.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python - <<'EOF'\nimport json\nfrom tools.n1_decodage_roles import charger_json_strict\nd=charger_json_strict(open('reports/n1-decodage-roles.json', encoding='utf-8' … [857 caractères tronqués]`

  ```
décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, masque/octets/JSON strict OK
JSON strict OK, sha256 6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252
--- git status nouveaux fichiers
?? reports/n1-decodage-roles.json
?? reports/rapport-n1-decodage-roles.md
?? tools/n1_decodage_roles.py
?? tools/tests/test_n1_decodage_roles.py
--- verif fichiers existants non touches
docs/pilotage/en-cours.md
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Tâche terminée — verdict NÉGATIF NOMMÉ : restreindre le décodage N1 neural aux rôles connus n'améliore pas l'exact/F1 sur les 61 phrases réelles.\n\nFichiers créés (aucun fichier existant modifié, aucun commit/git add) :\n- tools/n1_de … [2588 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — négatif nommé : greedy standard 9/61 exact, F1 0,4308 ; rôles connus 8/61, F1 0,3730 ; rôles+octets entrée 8/61, F1 0,3730 ; masque modifie 39/61 sorties sans gagner.
⏵ 2. fichiers — `tools/n1_decodage_roles.py`, `tools/tests/test_n1_decodage_roles.py`, `reports/rapport-n1-decodage-roles.md`, `reports/n1-decodage-roles.json`, `work/n1-roles/`.
⏵ 3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --modes standard,roles,roles_octets --limite 61 --json reports/n1-decodage-roles.json --sorties-dir work/n1-roles` → standard 9/61, F1 0,4308 (39,3 s) ; roles 8/61, F1 0,3730 (34,2 s) ; roles_octets 8/61, F1 0,3730 (34,3 s) ; sha256 modèle `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`.
⏵ 4. contrôle négatif — rôles `sujet`, `objet`, `role_inconnu`, `agentx` refusés ; 12 chaînes malformées refusées ; JSON strict refuse `NaN`/`Infinity`/`-Infinity` ; test `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py` OK.
⏵ 5. ce qui pourrait le rendre faux — vocabulaire large de 25 rôles (variantes accentuées et normalisées) ; le greedy standard parse déjà 61/61, donc le masque ne répare rien et dévie le choix ; vocabulaire normalisé 22 ou autre checkpoint non testé.
⏵ 6. limites — un seul checkpoint, 61 phrases réelles brutes (`work/n1-naturel-10x/test_reel_64_norm.jsonl` non rejoué), pas de beam/reranking/réentraînement, contrainte forme/cible limitée à l'alphabet d'octets, pas de sous-chaînes exactes.
⏵ 7. prochaine action — ne pas imposer le masque de rôles par défaut ; tester reclassement par score/perte structurée ou contrainte de sous-chaînes exactes sur checkpoint normalisé.
⏵ 8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N1 décodage par rôles : négatif nommé — masque de rôles connus 8/61 exact F1 0,3730 vs greedy standard 9/61 F1 0,4308 (61 réelles, q28_nat_grand_continue_mix_16000.pt, sans réentraînement) ; contrainte d'octets entrée sans effet ; ne pas imposer le masque. »
⏵ 9. commit — aucun.
⏵ 10. blocage — aucun.

