# Session DSH — relecture

- identifiant : `0eeb6148-b5c7-4dcb-b086-9a823a153109`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:12:10
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mesuré ou blocage nommé.

OBJECTIF : sur A6.2 (routage MoE local), tester si le coût de flux peut atteindre la porte « qualité égale, coût ÷10 » en réduisant les octets du payload d'experts (ex. f32 → f16 ou int8 symétrique par tenseur) tout en gardant le routage appris top-1 et la qualité (PPL test) égale, ou écrire le négatif mesuré. Lis d'abord : `reports/rapport-a6.2-routage-appris.md` (porte, coût, dispositif), `tools/a62_routage_appris.py` (modèle DRVM `work/n2h/base-propre.drvm`, features état+position, politique linéaire, éval PPL sur split test 20 000..21 024), `docs/pilotage/backlog/A6.2-moe-local.md`. Ne lis pas le reste du dépôt.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_flux_quant.py`, `tools/tests/test_a62_flux_quant.py`, `reports/rapport-a6.2-flux-quant.md`, `reports/a6.2-flux-quant.json`, `work/a62-flux-quant/`. Ne modifie aucun fichier existant (surtout pas en-cours, roadmap, AGENTS, journal, reports existants, tools existants). Ne commite pas, ne fais pas `git add`. Utilise `~/gpu-env/bin/python` pour torch/CUDA ; GPU 0 uniquement (`CUDA_VISIBLE_DEVICES=0`), CPU si possible.

LIVRABLE : outil reproductible + test(s) verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Mesure : (1) reproduire la référence sans quantification (doit retrouver PPL test 32,30 et coût k=1 4 658 688 o/jeton, ou signaler tout écart) ; (2) simuler la quantification du payload d'experts (f16 puis int8 si faisable) sans changer le routage top-1 appris ni la qualité cible ; (3) mesurer le coût en octets/jeton et la PPL test, comparer à dense/top-2 et à la porte ÷10 telle que définie dans la fiche/rapport ; (4) contrôles négatifs : routage aléatoire/permuté, quantification dégradée volontaire, refus nommé hors domaine, déterminisme/JSON sans NaN ; (5) si la porte est atteinte, dire exactement contre quelle baseline et avec quelles limites (petit modèle 11,8 M, pas de run 30B) ; sinon écrire le négatif nommé et le levier restant.

CONTRÔLE NÉGATIF OBLIGATOIRE : la quantification doit faire échouer un contrôle (ex. poids permutés/aléatoires ou troncature grossière) et la référence non quantifiée doit rester au chiffre publié. Aucune constante en dur pour les octets : dérive du manifeste DRVM. Format du JSON : lisible et strict (pas de NaN/Inf).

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

⏵ Lecture des trois documents de référence A6.2

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-routage-appris.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-routage-appris.md</path>
<type>file</type>
<content>
1: # A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B
2: 
3: > **En une ligne** : sur `work/n2h/base-propre.drvm` (6 blocs, 8 experts, top-2,
4: > 47,28 Mo), une politique linéaire apprise par bloc à partir de l'**état d'entrée
5: > du routeur + position** retrouve le routage oracle à **99,3 % (top-1)** et
6: > **99,6 % (recouvrement top-2)** ; au budget **k = 1 expert/jeton/bloc**, elle
7: > divise le flux d'experts routés par **2** face au top-2 existant et par **8**
8: > face au dense (**4 658 688 o/jeton** contre **9 317 376** et **37 269 504**),
9: > avec une perplexité de test **32,30** contre **32,39** pour l'oracle top-1 et
10: > **35,99** pour l'oracle top-2. **La porte « qualité égale, coût ÷10 » n'est pas
11: > atteinte** (÷2 vs le routeur existant), et **aucun run 30B n'a été relancé** :
12: > le 30B reste dérivé des fiches A6.2.
13: >
14: > **Ligne de roadmap** : A6.2 · **Date** : 2026-12-18 · **JSON** :
15: > [`a6.2-routage-appris.json`](a6.2-routage-appris.json) · **Outil** :
16
… [11867 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """a62_routage_appris.py — A6.2 : mesurer un routage appris AVEC le coût de flux.
3: 
4: POURQUOI CE FICHIER. Le flux d'experts est le joint dominant d'un MoE (A6.2 :
5: 1,097 Go/jeton sur le 30B, dérivé puis compté ; 210,6 Go par passe de 192 jetons).
6: La question de ce chantier n'est pas « le routeur existant est-il bon ? » mais
7: « une politique de routage APPRISE, à partir de features d'entrée, réduit-elle
8: le flux (experts routés par jeton) tout en gardant la qualité ? ».
9: 
10: DISPOSITIF LOCAL RÉALISTE (aucun 137 Go lu) :
11:   * modèle `work/n2h/base-propre.drvm` (DRVM v0 `drave-n0`, 11,8 M paramètres,
12:     47,28 Mo, 6 blocs, d_model 224, 8 experts, top-2, fenêtre 256, bytes) ;
13:   * corpus réel `data/corpus_en_val.txt` (2 032 162 o), fenêtres de 128 octets,
14:     trois tranches DISJOINTES train / dev / test (offsets 0 / 10 000 / 20 000) ;
15:   * pour chaque jeton et chaque bloc, on collecte l'état d'entrée du routeur
16:     (sortie de LayerNorm avant FFN, 224 dims), les logits du routeur existant,
17:     son top-2
… [55285 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md</path>
<type>file</type>
<content>
1: # A6.2 — Routage MoE appris (MoE local)
2: 
3: > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4: > **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md) (mesurés)
5: > **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
6: > **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
7: 
8: ## Le besoin
9: 
10: Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux**, pas avec le chargement.
11: 
12: ## L'état
13: 
14: **A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de 
… [2141 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin de l'outil a62_routage_appris.py

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", "offset": 1075}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py</path>
<type>file</type>
<content>
1075:                 "statut": "OK",
1076:                 "fidelite_test": fideles["appris_etat_permute_top2"],
1077:                 "reference_appris_etat_top2": fideles["appris_etat_top2"],
1078:                 "perplexite_test": ppls["appris_etat_permute_top2"]["perplexite"],
1079:             },
1080:             "budgets": {
1081:                 "budget_1": {nom: verifier_budget(k, 1)["statut"]
1082:                              for nom, _p, k, _d in regimes_spec},
1083:                 "budget_2": {nom: verifier_budget(k, 2)["statut"]
1084:                              for nom, _p, k, _d in regimes_spec},
1085:                 "budget_dense": {nom: verifier_budget(k, modele.ne)["statut"]
1086:                                  for nom, _p, k, _d in regimes_spec},
1087:             },
1088:             "refus": refus,
1089:             "hors_domaine_fr": ood,
1090:             "trace_30b": trace30,
1091:             "determinisme": {
1092:                 "ecart_max_reentrainement_bloc0": ecart_det,
1093:                 "deterministe": bool(ecart_det == 0.0
… [7542 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'environnement et du modèle DRVM

- **bash** `{"command": "ls -l work/n2h/base-propre.drvm data/corpus_en_val.txt data/corpus_fr_val.txt 2>&1; ~/gpu-env/bin/python -c \"import torch, numpy; print('torch', torch.__version__, 'cuda', torch.cuda.is_available(), 'np', numpy.__version__)\"; echo \"CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}\ … [71 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  2032162  8 oct 09:42 data/corpus_en_val.txt
-rw-r--r--. 1 stephane stephane   231694 28 oct 12:45 data/corpus_fr_val.txt
-rw-r--r--. 1 stephane stephane 47278428 31 oct 22:35 work/n2h/base-propre.drvm
torch 2.11.0+cu130 cuda True np 2.4.4
CUDA_VISIBLE_DEVICES=unset
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, pathlib\nRACINE = pathlib.Path('.').resolve()\nsys.path.insert(0, str(RACINE))\nsys.path.insert(0, str(RACINE/'tools'))\nimport drvm\nd = drvm.read_drvm(RACINE/'work/n2h/base-propre.drvm', verifier=False)\nm = d.manifest\nprint('model keys:', l … [309 caractères tronqués]`

  ```
model keys: ['execution', 'format', 'graph', 'model', 'tensors', 'version']
arch: {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256}
blocks.0.ffn.down.bias [224] f32 None 896
blocks.0.ffn.down.weight [224, 2304] f32 None 2064384
blocks.0.ffn.gate.bias [2304] f32 None 9216
blocks.0.ffn.gate.weight [2304, 224] f32 None 2064384
blocks.0.ffn.router.bias [8] f32 None 32
blocks.0.ffn.router.weight [8, 224] f32 None 7168
blocks.0.ffn.up.bias [2304] f32 None 9216
blocks.0.ffn.up.weight [2304, 224] f32 None 2064384
  ```

### 🤖 Assistant

⏵ Prototype de mesure : référence PPL 32,30 et quantification f16/int8

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python - <<'PY'\nimport sys, pathlib, time, math\nimport numpy as np\nRACINE = pathlib.Path('.').resolve()\nsys.path.insert(0, str(RACINE)); sys.path.insert(0, str(RACINE/'tools'))\nimport torch\nimport a62_routage_appris as base\n\nt0=time.perf_coun … [3903 caractères tronqués]`

  ```
collect 3.17
train 7.61 l2 0.0001 dev 0.9954
eval 0.66
eval 0.62
eval 0.63
eval 0.62
eval 0.62
eval 0.62
PPL ref appris_top1 32.2952 oracle_top2 35.987 oracle_top1 32.3924 dense 51.0936 random 38.234 shift 35.7746
f16 build 0.1
eval 0.63
f16 PPL 32.2533
int8 build 0.07
eval 0.62
int8 PPL 32.3426
int2 build 0.05
eval 0.64
int2 PPL 56.0296
int4 build 0.07
eval 0.63
int4 PPL 31.7278
perm build 0.02
eval 0.63
perm PPL 35.6688
total 14.85
  ```

### 🤖 Assistant

⏵ Création de l'outil tools/a62_flux_quant.py

