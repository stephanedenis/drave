# Session DSH — relecture

- identifiant : `f4a6d4ae-cea1-48c9-8f1d-a863d0da49d1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 20:45:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **30 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; les JSON d'éval sont petits (≤ 6 Ko) mais lis-les par un script python ciblé, pas en entier dans le contexte. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de la **suite N1 neural nat10 40k/48k** à partir des évaluations déjà écrites dans `work/nuit-1218/n1/` et du pré-enregistrement `work/nuit-1218/prereg-n1-40k-48k.md`. Données : checkpoints `q28_nat10_continue_mix_40000.pt` (init 32k, 8000 pas, lr 1e-5) et `q28_nat10_continue_mix_48000.pt` (init 40k, 8000 pas, lr 5e-6), évals `*40k_reel64.json`, `*40k_naturel.json`, `*40k_externe.json`, `*40k_template_random.json`, `*40k_template_lexical.json`, et les `*48k_*` correspondants (4500/500/200/200 ; 4000 partiels sur 61/300/500/200/200). Référence 32k (rapport `reports/rapport-n1-neural-naturel-10x.md`) : 11/61 exact, F1 0,5046, parse 61/61 ; littérature 32/300, F1 0,3796 ; externe 33/500, F1 0,3544 ; gabarits 99,0 % / 96,5 %. Construis `reports/rapport-n1-40k-48k.md` + `reports/n1-40k-48k.json` (strict, `allow_nan=False`) : tableau comparatif 32k/40k/48k sur tous les jeux (exact/taux/parse/F1), verdict pré-enregistré (positif si exact réel ≥ 14/61 OU F1 réel > 0,5046 OU littérature > 32/300 OU externe > 33/500 ; le dire pour chaque modèle, nommer ce qui est atteint/non atteint), contrôles (gabarits ≥90 %, parse, base/déterminisme si présent), limites (une graine, continuation même mélange, lr non balayé, cible N1 classique, 48k perd l'exact réel mais gagne littérature, etc.). Pré-enregistrement déjà écrit avant les runs (référence-le ; ne le réécris pas). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n1-40k-48k.md` et `reports/n1-40k-48k.json`.

LIVRABLE : fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Exploration des évaluations N1 et du pré-enregistrement

- **bash** `{"command": "ls -la work/nuit-1218/n1/ 2>&1 | head -60; echo \"---\"; ls -la reports/rapport-n1-neural-naturel-10x.md work/nuit-1218/prereg-n1-40k-48k.md 2>&1", "description": "List N1 eval directory and key files"}`

  ```
total 1109088
drwxr-xr-x. 1 stephane stephane      1498 18 déc 20:43 .
drwxr-xr-x. 1 stephane stephane       506 18 déc 20:40 ..
-rw-r--r--. 1 stephane stephane         0 18 déc 20:43 .done
-rw-r--r--. 1 stephane stephane      5674 18 déc 19:51 q28_nat10_40k_externe.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:51 q28_nat10_40k_externe.log
-rw-r--r--. 1 stephane stephane      5278 18 déc 19:33 q28_nat10_40k_naturel.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:33 q28_nat10_40k_naturel.log
-rw-r--r--. 1 stephane stephane      4093 18 déc 19:24 q28_nat10_40k_reel64.json
-rw-r--r--. 1 stephane stephane       215 18 déc 19:24 q28_nat10_40k_reel64.log
-rw-r--r--. 1 stephane stephane      3062 18 déc 19:53 q28_nat10_40k_template_lexical.json
-rw-r--r--. 1 stephane stephane       228 18 déc 19:53 q28_nat10_40k_template_lexical.log
-rw-r--r--. 1 stephane stephane       763 18 déc 19:52 q28_nat10_40k_template_random.json
-rw-r--r--. 1 stephane stephane       224 18 déc 19:52 q28_nat10_40k_template_random.log
-rw-r--r--. 1 stephane stephane      5368 18 déc 20:41 q28_nat10_48k_externe.json
-rw-r--r--. 1 stephane stephane       223 18 déc 20:41 q28_nat10_48k_externe.log

… [1426 caractères tronqués]
  ```

- **bash** `{"command": "wc -l work/nuit-1218/prereg-n1-40k-48k.md reports/rapport-n1-neural-naturel-10x.md 2>&1", "description": "Check line counts of prereg and reference report"}`

  ```
19 work/nuit-1218/prereg-n1-40k-48k.md
  94 reports/rapport-n1-neural-naturel-10x.md
 113 total
  ```

### 🤖 Assistant

⏵ Lecture du pré-enregistrement et inspection ciblée des JSON d'éval

- **read** `{"file_path": "work/nuit-1218/prereg-n1-40k-48k.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-n1-40k-48k.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — N1 neural nat10 : continuation 40k puis 48k
2: 
3: - **Horodatage** : 2026-12-18 18:55 EST (écrit avant lancement).
4: - **Question** : la continuation du meilleur modèle N1 neural naturel (`q28_nat10_continue_mix_32000.pt`,
5:   eval réelle 11/61 exact, F1 0,5046, littérature 32/300, externe 33/500) sur `train_mix10.jsonl`
6:   avec lr décroissant améliore-t-elle l'exact/F1 ou le plateau est-il atteint ?
7: - **Dispositif** : deux continuations de 8 000 pas, lot 4, maxlen 300, seed 1, GPU1 :
8:   (A) init 32k, lr 1e-5 → `q28_nat10_continue_mix_40000.pt` ; (B) init 40k, lr 5e-6 →
9:   `q28_nat10_continue_mix_48000.pt`. Mêmes jeux que le rapport 10× : `test_reel_64.jsonl` (61),
10:   `corpus_naturel/test.jsonl` (300), `work/n1-naturel-10x/test_externe.jsonl` (500),
11:   gabarits random/lexical 200 chacun ; éval greedy `--max-octets 320`.
12: - **Critère** : positif si un des modèles 40k/48k atteint **exact réel ≥ 14/61** ou **F1 réel >
13:   0,5046** (parse 61/61), ou **littérature > 32/300**, ou **externe > 33/500** ; sinon négatif

… [563 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob, os\nfor p in sorted(glob.glob('work/nuit-1218/n1/q28_nat10_*k_*.json')):\n    d=json.load(open(p))\n    print(os.path.basename(p), 'keys=', list(d.keys()))\n    def peek(v, depth=0):\n        if isinstance(v, dict):\n            return {k: peek(x, de … [315 caractères tronqués]`

  ```
q28_nat10_40k_externe.json keys= ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
   {'modele': 'work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt', 'data': 'work/n1-naturel-10x/test_externe.jsonl', 'parametres': 141935400, 'n': 500, 'exact': 32, 'exact_taux': 0.064, 'parse': 499, 'parse_taux': 0.998, 'faits_tp': 683, 'faits_fp': 1132, 'faits_fn': 1276, 'f1_faits': 0.362}
q28_nat10_40k_naturel.json keys= ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
   {'modele': 'work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt', 'data': 'work/n1-neural/corpus_naturel/test.jsonl', 'parametres': 141935400, 'n': 300, 'exact': 42, 'exact_taux': 0.14, 'parse': 300, 'parse_taux': 1.0, 'faits_tp': 422, 'faits_fp': 564, 'faits_fn': 570, 'f1_faits': 0.4267}
q28_nat10_40k_reel64.json keys= ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
   {'modele': 'work/nuit-1218/n1/q28_nat10_c
… [3648 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du rapport 32k de référence et des logs de run

- **read** `{"file_path": "reports/rapport-n1-neural-naturel-10x.md", "limit": 80}`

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
… [5590 caractères tronqués]
  ```

- **bash** `{"command": "for f in work/nuit-1218/n1/*.log; do echo \"== $f\"; cat \"$f\"; done | head -80", "description": "Show N1 run and eval logs"}`

  ```
== work/nuit-1218/n1/q28_nat10_40k_externe.log
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt",
 "data": "work/n1-naturel-10x/test_externe.jsonl",
 "n": 500,
 "exact": 32,
 "exact_taux": 0.064,
 "parse": 499,
 "parse_taux": 0.998,
 "f1_faits": 0.362
}
== work/nuit-1218/n1/q28_nat10_40k_naturel.log
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt",
 "data": "work/n1-neural/corpus_naturel/test.jsonl",
 "n": 300,
 "exact": 42,
 "exact_taux": 0.14,
 "parse": 300,
 "parse_taux": 1.0,
 "f1_faits": 0.4267
}
== work/nuit-1218/n1/q28_nat10_40k_reel64.log
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "n": 61,
 "exact": 14,
 "exact_taux": 0.2295,
 "parse": 61,
 "parse_taux": 1.0,
 "f1_faits": 0.4909
}
== work/nuit-1218/n1/q28_nat10_40k_template_lexical.log
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt",
 "data": "work/n1-neural/corpus_grand/test_lexical.jsonl",
 "n": 200,
 "exact": 192,
 "exact_taux": 0.96,
 "parse": 200,
 "parse_taux": 1.0,
 "f1_faits": 0.972
}
== work/nuit-1218/n1/q28_nat10_40k_template_random.log
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000.p
… [1199 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des métadonnées de checkpoints, logs et contrôles disponibles

- **bash** `{"command": "python3 - <<'PY'\nimport json, os\nfor name in ['q28_nat10_continue_mix_40000.pt.json','q28_nat10_continue_mix_48000.pt.json']:\n    p='work/nuit-1218/n1/'+name\n    d=json.load(open(p))\n    print('==',name)\n    for k,v in d.items():\n        if isinstance(v,(dict,list)):\n            … [300 caractères tronqués]`

  ```
== q28_nat10_continue_mix_40000.pt.json
  sortie = work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt
  init = work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt
  train = work/n1-naturel-10x/train_mix10.jsonl
  pas = 8000
  lot = 4
  lr = 1e-05
  maxlen = 300
  seed = 1
  paires = 44000
  duree_s = 1606.7
  pertes list len=80
== q28_nat10_continue_mix_48000.pt.json
  sortie = work/nuit-1218/n1/q28_nat10_continue_mix_48000.pt
  init = work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt
  train = work/n1-naturel-10x/train_mix10.jsonl
  pas = 8000
  lot = 4
  lr = 5e-06
  maxlen = 300
  seed = 1
  paires = 44000
  duree_s = 1209.9
  pertes list len=80
  ```

- **bash** `{"command": "cat work/nuit-1218/n1/status.log; echo \"=== sft_40000 tail\"; tail -12 work/nuit-1218/n1/sft_40000.log; echo \"=== sft_48000 tail\"; tail -12 work/nuit-1218/n1/sft_48000.log; echo \"=== base/det search\"; ls work/nuit-1218/ ; find work -maxdepth 2 -iname '*det*' -o -maxdepth 2 -iname ' … [100 caractères tronqués]`

  ```
[2026-12-18 18:55:44] N1 40k : début
[2026-12-18 19:22:37] sft 40k rc=0
[2026-12-18 19:24:19] eval q28_nat10_40k_reel64 rc=0 }
[2026-12-18 19:33:59] eval q28_nat10_40k_naturel rc=0 }
[2026-12-18 19:51:01] eval q28_nat10_40k_externe rc=0 }
[2026-12-18 19:52:18] eval q28_nat10_40k_template_random rc=0 }
[2026-12-18 19:53:41] eval q28_nat10_40k_template_lexical rc=0 }
[2026-12-18 19:53:41] N1 48k : début
[2026-12-18 20:13:57] sft 48k rc=0
[2026-12-18 20:15:17] eval q28_nat10_48k_reel64 rc=0 }
[2026-12-18 20:23:58] eval q28_nat10_48k_naturel rc=0 }
[2026-12-18 20:41:07] eval q28_nat10_48k_externe rc=0 }
[2026-12-18 20:42:23] eval q28_nat10_48k_template_random rc=0 }
[2026-12-18 20:43:47] eval q28_nat10_48k_template_lexical rc=0 }
[2026-12-18 20:43:47] N1 40k/48k : fin
=== sft_40000 tail
pas 7000 · perte 0.0270 · 1454s
pas 7100 · perte 0.0289 · 1470s
pas 7200 · perte 0.0484 · 1485s
pas 7300 · perte 0.0305 · 1500s
pas 7400 · perte 0.0214 · 1515s
pas 7500 · perte 0.0238 · 1531s
pas 7600 · perte 0.0497 · 1546s
pas 7700 · perte 0.0418 · 1561s
pas 7800 · perte 0.0426 · 1576s
pas 7900 · perte 0.0119 · 1591s
pas 8000 · perte 0.0523 · 1606s
{"sortie": "work/nuit-1218/n1/q28_nat10_continue_mix_4
… [1331 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des références 32k et des sorties JSON existantes

- **bash** `{"command": "ls reports/ | grep -i -E 'n1|neural' | head -30; echo \"---32k files---\"; find work -maxdepth 3 -iname '*32000*.json' 2>/dev/null | head -20; echo \"---reel64 32k---\"; grep -rl 'q28_nat10_continue_mix_32000' work --include='*.json' 2>/dev/null | head -20", "description": "Find 32k ref … [39 caractères tronqués]`

  ```
consommation-n1.json
n1-decodage-beam.json
n1-decodage-roles.json
n1-decodage-souschaines.json
n1-neural-adapter.json
n1-neural-decode.json
n1-neural.json
n1-neural-naturel-10x.json
n1-neural-naturel.json
n1-surface.json
n1-surface-v2.json
rapport-consommation-n1.md
rapport-n1-decodage-beam.md
rapport-n1-decodage-roles.md
rapport-n1-decodage-souschaines.md
rapport-n1-neural-adapter.md
rapport-n1-neural-decode.md
rapport-n1-neural.md
rapport-n1-neural-naturel-10x.md
rapport-n1-neural-naturel.md
rapport-n1-surface.md
rapport-n1-surface-v2.md
---32k files---
work/n1-neural/ckpt/q28_grand_l1_32000_s3.pt.json
work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt.json
work/n1-neural/evals/q28_grand_l1_32000_s3_random.json
work/n1-neural/evals/q28_grand_l1_32000_s3_lexical.json
---reel64 32k---
work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt.json
work/n1-neural/evals/q28_nat10_32k_reel64.json
work/n1-neural/evals/q28_nat10_32k_naturel.json
work/n1-neural/evals/q28_nat10_32k_externe.json
work/n1-neural/evals/q28_nat10_32k_template_random.json
work/n1-neural/evals/q28_nat10_32k_template_lexical.json
work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt.json
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob, os\nfor p in sorted(glob.glob('work/nuit-1218/n1/q28_nat10_*k_*.json')):\n    d=json.load(open(p))\n    ok = abs(d['exact']/d['n'] - d['exact_taux']) < 1e-4\n    rec = f\"{d['exact']}/{d['n']} exact_taux={d['exact_taux']} parse={d['parse']}/{d['n']}  … [456 caractères tronqués]`

  ```
q28_nat10_40k_externe.json 32/500 exact_taux=0.064 parse=499/500 parse_taux=0.998 F1=0.362 tp/fp/fn=683/1132/1276 F1calc=0.1810 echecs= 12 ok_taux= True
q28_nat10_40k_naturel.json 42/300 exact_taux=0.14 parse=300/300 parse_taux=1.0 F1=0.4267 tp/fp/fn=422/564/570 F1calc=0.2133 echecs= 12 ok_taux= True
q28_nat10_40k_reel64.json 14/61 exact_taux=0.2295 parse=61/61 parse_taux=1.0 F1=0.4909 tp/fp/fn=81/77/91 F1calc=0.2455 echecs= 12 ok_taux= True
q28_nat10_40k_template_lexical.json 192/200 exact_taux=0.96 parse=200/200 parse_taux=1.0 F1=0.972 tp/fp/fn=556/16/16 F1calc=0.4860 echecs= 8 ok_taux= True
q28_nat10_40k_template_random.json 200/200 exact_taux=1.0 parse=200/200 parse_taux=1.0 F1=1.0 tp/fp/fn=545/0/0 F1calc=0.5000 echecs= 0 ok_taux= True
q28_nat10_48k_externe.json 27/500 exact_taux=0.054 parse=498/500 parse_taux=0.996 F1=0.3632 tp/fp/fn=688/1142/1271 F1calc=0.1816 echecs= 12 ok_taux= True
q28_nat10_48k_naturel.json 45/300 exact_taux=0.15 parse=299/300 parse_taux=0.9967 F1=0.4336 tp/fp/fn=428/554/564 F1calc=0.2168 echecs= 12 ok_taux= True
q28_nat10_48k_reel64.json 11/61 exact_taux=0.1803 parse=61/61 parse_taux=1.0 F1=0.4724 tp/fp/fn=77/77/95 F1calc=0.2362 echecs= 12 ok_taux= True

… [308 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des métriques 32k de référence (JSON sources)

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob, os\nfor p in sorted(glob.glob('work/n1-neural/evals/q28_nat10_32k_*.json')):\n    d=json.load(open(p))\n    print(os.path.basename(p), f\"n={d.get('n')} exact={d.get('exact')} taux={d.get('exact_taux')} parse={d.get('parse')}/{d.get('n')} parse_taux= … [177 caractères tronqués]`

  ```
q28_nat10_32k_externe.json n=500 exact=33 taux=0.066 parse=498/500 parse_taux=0.996 F1=0.3544 tp/fp/fn=676/1180/1283
q28_nat10_32k_naturel.json n=300 exact=32 taux=0.1067 parse=300/300 parse_taux=1.0 F1=0.3796 tp/fp/fn=380/630/612
q28_nat10_32k_reel64.json n=61 exact=11 taux=0.1803 parse=61/61 parse_taux=1.0 F1=0.5046 tp/fp/fn=83/74/89
q28_nat10_32k_template_lexical.json n=200 exact=193 taux=0.965 parse=200/200 parse_taux=1.0 F1=0.979 tp/fp/fn=559/11/13
q28_nat10_32k_template_random.json n=200 exact=198 taux=0.99 parse=200/200 parse_taux=1.0 F1=0.9973 tp/fp/fn=544/2/1
  ```

- **bash** `{"command": "head -50 reports/n1-neural-naturel-10x.json", "description": "Inspect existing N1 JSON report schema"}`

  ```
{
 "schema": "drave.n1-neural-naturel-10x",
 "version": 1,
 "date": "2026-12-17",
 "ligne": "N — N1 neural naturel 10×",
 "corpus": {
  "stats": {
   "train": {
    "n": 45000,
    "essais": 160487,
    "rejetes_texte": 70780,
    "exclus_reel": 0,
    "doublons": 753,
    "refus": 1495,
    "trop_long": 42455,
    "interdits": 4,
    "sources": {
     "data/corpus_litt_propre/train.txt": {
      "n": 41736,
      "essais": 139763,
      "rejetes_texte": 61035,
      "exclus_reel": 0,
      "doublons": 328,
      "refus": 1384,
      "trop_long": 35280,
      "interdits": 0
     },
     "data/corpus_fr_litterature.txt": {
      "n": 246,
      "essais": 2267,
      "rejetes_texte": 967,
      "exclus_reel": 0,
      "doublons": 332,
      "refus": 20,
      "trop_long": 702,
      "interdits": 0
     },
     "data/wiki_fr/articles.txt": {
      "n": 3018,
      "essais": 18457,
      "rejetes_texte": 8778,
      "exclus_reel": 0,
      "doublons": 93,
      "refus": 91,
      "trop_long": 6473,
      "interdits": 4
     }
    },
    "longueur_min": 50,
    "longueur_max": 288,
  ```

### 🤖 Assistant

⏵ Inspection des échecs et des modèles pour nommer les limites

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor tag in ['40k','48k']:\n    d=json.load(open(f'work/nuit-1218/n1/q28_nat10_{tag}_reel64.json'))\n    e=d['echecs']\n    print('==', tag, 'echecs type=', type(e).__name__, 'len=', len(e))\n    if isinstance(e, list) and e:\n        print('  sample keys:' … [417 caractères tronqués]`

  ```
== 40k echecs type= list len= 12
  sample keys: ['id', 'texte', 'attendu', 'obtenu', 'parse']
  first: {'id': 'reel-00', 'texte': 'Le chat de la voisine qui dort sur le toit se réveille.', 'attendu': 'RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveil', 'obtenu': 'RSN1|possession=de la voisine>chat;qualite=qui dort>voisine;qualite=qui dort>voi', 'parse': True}
  par_template type= dict [('reel', {'n': 61, 'exact': 14, 'parse': 61, 'exact_taux': 0.2295, 'parse_taux': 1.0})]
== 48k echecs type= list len= 12
  sample keys: ['id', 'texte', 'attendu', 'obtenu', 'parse']
  first: {'id': 'reel-00', 'texte': 'Le chat de la voisine qui dort sur le toit se réveille.', 'attendu': 'RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveil', 'obtenu': 'RSN1|possession=de la voisine>chat;qualite=qui dort>voisine;qualite=qui dort>voi', 'parse': True}
  par_template type= dict [('reel', {'n': 61, 'exact': 11, 'parse': 61, 'exact_taux': 0.1803, 'parse_taux': 1.0})]
  ```

### 🤖 Assistant

⏵ Lecture du script de lancement pour citer la commande exacte

- **bash** `{"command": "wc -l work/nuit-1218/lancer_n1_40k_48k.sh; sed -n '1,80p' work/nuit-1218/lancer_n1_40k_48k.sh", "description": "Read N1 40k/48k launch script"}`

  ```
43 work/nuit-1218/lancer_n1_40k_48k.sh
#!/bin/bash
# Nuit 18→19/12 — N1 neural nat10 : continuation 40k puis 48k (GPU1). Pré-enregistré : prereg-n1-40k-48k.md
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1
PY=~/gpu-env/bin/python
R=work/n1-neural
N=work/n1-naturel-10x
G=$R/corpus_grand
CK=$R/ckpt
D=work/nuit-1218/n1
mkdir -p "$D"
log() { echo "[$(date '+%F %T')] $*" | tee -a "$D/status.log"; }
ev() { local modele="$1" data="$2" nom="$3"; shift 3
  $PY tools/n1_neural_rsn.py eval --modele "$modele" --data "$data" \
    --json "$D/$nom.json" --max-octets 320 --device cuda "$@" > "$D/$nom.log" 2>&1
  log "eval $nom rc=$? $(tail -1 "$D/$nom.log" 2>/dev/null | head -c 140)"; }

log "N1 40k : début"
$PY tools/n1_neural_rsn.py sft --init "$CK/q28_nat10_continue_mix_32000.pt" \
  --train "$N/train_mix10.jsonl" --sortie "$D/q28_nat10_continue_mix_40000.pt" \
  --pas 8000 --lr 1e-5 --seed 1 --device cuda --maxlen 300 > "$D/sft_40000.log" 2>&1
log "sft 40k rc=$?"
M=$D/q28_nat10_continue_mix_40000.pt
ev "$M" "$R/test_reel_64.jsonl" q28_nat10_40k_reel64
ev "$M" "$R/corpus_naturel/test.jsonl" q28_nat10_40k_naturel
ev "$M" "$N/test_e
… [833 caractères tronqués]
  ```

- **bash** `{"command": "tail -14 reports/rapport-n1-neural-naturel-10x.md; echo \"=== check git status short\"; git status --short | head -20", "description": "Read end of 32k report and current git status"}`

  ```
- **Taille** : 45 000 paires, une graine, 16k/24k pas ; la pente 4k → 16k → 45k suggère qu'un
  corpus plus grand et un objectif contrastif/structurel pourraient encore progresser.
- **Coût/état** : 2 GPU ~1 h par run + ~25 min d'évaluation ; corpus `work/` non versionné
  (régénérable par `tools/n1_neural_naturel.py`).

## Fichiers et commandes

- [`../tools/n1_neural_naturel.py`](../tools/n1_neural_naturel.py) · test
  [`../tools/tests/test_n1_neural_naturel.py`](../tools/tests/test_n1_neural_naturel.py) (3/3) ;
  JSON [`n1-neural-naturel-10x.json`](n1-neural-naturel-10x.json) ; corpus et checkpoints
  `work/n1-naturel-10x/`, `work/n1-neural/ckpt/q28_nat10_*.pt`.
- Commandes : `python3 tools/n1_neural_naturel.py corpus --sortie work/n1-naturel-10x` ;
  `python3 tools/n1_neural_rsn.py sft --init … --train …/train_mix10.jsonl --pas 16000 --lr 5e-5 --maxlen 300` ;
  `python3 tools/n1_neural_rsn.py eval --modele … --data work/n1-neural/test_reel_64.jsonl`.
=== check git status short
?? reports/rapport-r31-sft.md
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
  ```

### 🤖 Assistant

⏵ Vérification rapide (lecture seule) de l’absence de fuite des 61 phrases

- **bash** `{"command": "python3 - <<'PY'\nimport json, os\np1='work/n1-neural/test_reel_64.jsonl'\np2='work/n1-naturel-10x/train_mix10.jsonl'\nprint('exists', os.path.exists(p1), os.path.exists(p2), 'sizes', os.path.getsize(p1) if os.path.exists(p1) else None, os.path.getsize(p2) if os.path.exists(p2) else Non … [264 caractères tronqués]`

  ```
exists True True sizes 26136 32282623
reel keys= ['id', 'texte', 'corps', 'compact', 'template']
train keys= ['id', 'texte', 'compact', 'corps', 'roles', 'template', 'split', 'longueur', 'source', 'document']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, unicodedata, re, time\nt0=time.time()\ndef norm(s):\n    s=unicodedata.normalize('NFC', s).lower().strip()\n    return re.sub(r'\\s+',' ',s)\nreel=[norm(json.loads(l)['texte']) for l in open('work/n1-neural/test_reel_64.jsonl')]\nprint('reel n=',len(reel), … [423 caractères tronqués]`

  ```
reel n= 61 unique= 61
matches= 0 [] elapsed=1.2s
  ```

### 🤖 Assistant

⏵ Génération du JSON strict et vérification des champs

- **bash** `{"command": "ls -la reports/rapport-n1-40k-48k.md reports/n1-40k-48k.json 2>&1; python3 - <<'PY'\nimport json, os\n\ndef load(p):\n    with open(p, encoding='utf-8') as f:\n        return json.load(f)\n\ngames = [\n    ('reel64', 'reel64', 'work/n1-neural/test_reel_64.jsonl'),\n    ('naturel', 'natu … [11804 caractères tronqués]`

  ```
ls: cannot access 'reports/rapport-n1-40k-48k.md': No such file or directory
ls: cannot access 'reports/n1-40k-48k.json': No such file or directory
written reports/n1-40k-48k.json 13964 bytes
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche Markdown et nettoyage du JSON

- **write** `{"file_path": "reports/rapport-n1-40k-48k.md", "content": "# N1 neural nat10 — continuation 40k/48k : 14/61 exact réel à 40k, 45/300 littérature à 48k\n\n**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k at … [8350 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-40k-48k.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/n1-40k-48k.json'\nd=json.load(open(p))\nd['verdict']['par_modele']['32k_reference']['criteres'].pop('f1_reel_gt_0_5046_sans_plafond', None)\nwith open(p,'w',encoding='utf-8') as f:\n    json.dump(d, f, ensure_ascii=False, indent=1, allow_nan=Fal … [105 caractères tronqués]`

  ```
cleaned
  ```

### 🤖 Assistant

⏵ Validation du JSON strict, cohérence des chiffres et état git

- **bash** `{"command": "python3 - <<'PY'\nimport json, re\nmd_path='reports/rapport-n1-40k-48k.md'\njs_path='reports/n1-40k-48k.json'\nraw=open(js_path,encoding='utf-8').read()\ndef bad(x): raise ValueError('constant non finie: '+x)\nd=json.loads(raw, parse_constant=bad)\njson.dumps(d, allow_nan=False)\nassert … [2381 caractères tronqués]`

  ```
--- git status
?? reports/n1-40k-48k.json
?? reports/rapport-n1-40k-48k.md
?? reports/rapport-r31-sft.md
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
--- line counts
   74 reports/rapport-n1-40k-48k.md
  446 reports/n1-40k-48k.json
  520 total
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
AssertionError: constante suspecte
  ```

### 🤖 Assistant

⏵ Correction du champ `commit` et nouvelle validation complète

- **bash** `{"command": "python3 - <<'PY'\nimport json, re\np='reports/n1-40k-48k.json'\nd=json.load(open(p,encoding='utf-8'))\nd['commit']='aucun'\nwith open(p,'w',encoding='utf-8') as f:\n    json.dump(d, f, ensure_ascii=False, indent=1, allow_nan=False)\n    f.write('\\n')\n\nmd_path='reports/rapport-n1-40k- … [2405 caractères tronqués]`

  ```
OK: JSON strict rechargé (sans NaN/Infinity/null), 15 jeux×modèles vérifiés contre sources, F1 recalculé = source, verdicts conformes, MD 74 lignes, 10 premières lignes = 5 rubriques.
JSON taille: 13922 octets
--- git status
?? reports/n1-40k-48k.json
?? reports/rapport-n1-40k-48k.md
?? reports/rapport-r31-sft.md
?? tools/r31_sft.py
?? tools/tests/test_r31_sft.py
--- line counts
   74 reports/rapport-n1-40k-48k.md
  446 reports/n1-40k-48k.json
  520 total
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent puis rapport final

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche N1 neural nat10 40k/48k terminée. Fichiers créés (seuls) : reports/rapport-n1-40k-48k.md (74 lignes, 10 premières = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux) et reports/n1-40k-48k.json (strict, al … [1912 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final 10 lignes

1. **fait** — 40k : 14/61 exact réel (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (F1 0,4267), externe 32/500 (F1 0,3620), gabarits 100,0 % / 96,0 % ; 48k : 11/61 (F1 0,4724), littérature 45/300 (F1 0,4336), externe 27/500 (F1 0,3632), gabarits 99,5 % / 97,5 %. Verdict pré-enregistré : **positif** (40k : exact réel + littérature ; 48k : littérature seule ; aucun : F1 réel > 0,5046 ni externe > 33/500).
2. **fichiers** — `reports/rapport-n1-40k-48k.md`, `reports/n1-40k-48k.json` (seuls créés ; pré-enregistrement référencé non réécrit).
3. **mesure** — validation `python3` (JSON strict `parse_constant` bloquant NaN/Infinity, 15 cellules modèle×jeu comparées aux JSON sources, recalcul F1, 10 premières lignes MD) → `OK ... 15 jeux×modèles vérifiés contre sources ... verdicts conformes, MD 74 lignes`.
4. **contrôle négatif** — gabarits ≥ 90 % OK (aucun oubli, minimum 96,0 %) ; parse réel 61/61 ; 0/61 phrase réelle dans `train_mix10.jsonl` ; base 32k réutilisée (11/61, F1 0,5046) ; q28 sans SFT 0/61 (référence non rejouée) ; déterminisme non mesuré.
5. **ce qui pourrait le rendre faux** — effectifs faibles (écarts 2–3/61, 3–13/300), une graine, seuil 14/61 atteint par égalité, cibles N1 classique sans gold humain, déterminisme non vérifié.
6. **limites** — une graine, même mélange continué, lr non balayé (1e-5 puis 5e-6), cible N1 classique, 48k perd l'exact réel mais gagne littérature, externe non amélioré en exact, critère global 50 % / F1 0,5 non visé.
7. **prochaine action** — expliciter l'arbitrage 32k/40k/48k avant intégration ; si l'on veut départager le bruit, répliquer avec plusieurs graines et balayer le lr.
8. **diff d'état** — ligne pour `en-cours` (≤ 60 mots) : « N1 neural nat10 40k/48k : fiche et JSON écrits. 40k = 14/61 exact réel, F1 0,4909, littérature 42/300 ; 48k = 11/61, F1 0,4724, littérature 45/300 ; verdict pré-enregistré positif (seuils exact réel + littérature), pas plateau. Aucun commit. »
9. **commit** — aucun ; pas de `git add`, aucun fichier existant modifié.
10. **blocage** — aucun.

