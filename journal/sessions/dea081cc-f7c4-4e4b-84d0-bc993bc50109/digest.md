# Session DSH — relecture

- identifiant : `dea081cc-f7c4-4e4b-84d0-bc993bc50109`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 15:29:45
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **30 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`), pas de gros JSON en contexte. **CPU uniquement**, pas de GPU, aucun entraînement.

OBJECTIF (suite R31, prochaine action nommée « diagnostic des 2 contrôles restants et du format resumer/extraire avant relance ») : analyser les sorties des SFT R31 courts `reports/r31-sft-court.json` (graine 1 : 8/24, contrôles 62/72, 3 codes cibles) et `reports/r31-sft-court-seed2.json` (graine 2 : 8/24, contrôles 70/72, 1 code cible) et les jeux `work/r31-jeux-courts/{test,controles_negatifs}.jsonl` + `work/r31-jeux-difficiles/...` + pré-enregistrements `work/nuit-1218/prereg-r31-sft-court*.md`. Produire un diagnostic factuel :
- classer les échecs test par tâche/format/type (repondre/resumer/extraire/refuser), vérifier si `resumer`/`extraire` échouent surtout par format/troncature/citation ou par contenu, et pourquoi les 2 échecs de contrôle seed2 (`doc012-neg-wrong-gist` émet TG-967 ; `doc030-neg-wrong-gist` émet LE-633) se produisent : le contexte wrong_gist contient-il un code, une maison, un antécédent ; la sortie suit-elle une règle de surface ? comparer avec la graine 1 (mêmes ids ? sorties ?).
- Inspecter les exemples d'entraînement correspondants (`work/r31-jeux-courts/train.jsonl`, `controles_negatifs.jsonl`) : y a-t-il une ambiguïté/conflit de consigne, un `maxlen 1024`, une troncature, un `refuser` sous-représenté, une fuite de format ? Vérifier les compteurs par tâche et les longueurs en octets.
- Formuler 2–3 hypothèses causales nommées et, sans entraîner, une **recommandation de relance** pré-enregistrable (ex. évaluer checkpoint intermédiaire/early stop, variante de données, contraintes de format/refus, séparation maison/code) avec critères mesurables et contrôles négatifs. Ne pas modifier les données ni les critères a posteriori.
- Créer si utile un outil `tools/r31_diagnostic.py` (lecture JSONL/JSON, sortie JSON+rapport) + test léger ; pré-enregistrer le plan d'analyse dans `work/r31-diagnostic/preregistrement.md`.
- **Fichiers autorisés uniquement** : créer `tools/r31_diagnostic.py`, `tools/tests/test_r31_diagnostic.py`, `reports/rapport-r31-diagnostic-sft.md`, `reports/r31-diagnostic-sft.json`, `work/r31-diagnostic/`. Ne modifie aucun fichier existant, ne commite pas, pas de `git add`, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

LIVRABLE : fiche diagnostic (en-tête 4 lignes, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux) + JSON strict avec faits vérifiés (pas de chiffre inventé), tableau des échecs, hypothèses classées, recommandation de relance. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — chiffres ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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

⏵ Repérage des fichiers sources R31 et de leurs tailles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/r31-sft-court*.json work/r31-jeux-courts/ work/r31-jeux-difficiles/ work/nuit-1218/prereg-r31-sft-court*.md 2>&1; echo \"---\"; wc -l reports/r31-sft-court.json reports/r31-sft-court-seed2.json work/r31-jeux-courts/*.j … [94 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 69878 19 déc 01:34 reports/r31-sft-court.json
-rw-r--r--. 1 stephane stephane 66196 19 déc 09:07 reports/r31-sft-court-seed2.json
-rw-------. 1 stephane stephane  1300 18 déc 22:47 work/nuit-1218/prereg-r31-sft-court.md
-rw-------. 1 stephane stephane  1002 19 déc 08:39 work/nuit-1218/prereg-r31-sft-court-seed2.md

work/r31-jeux-courts/:
total 308
drwxr-xr-x. 1 stephane stephane    160 18 déc 22:43 .
drwxr-xr-x. 1 stephane stephane   9362 19 déc 15:28 ..
drwxr-xr-x. 1 stephane stephane    196 18 déc 22:43 baseline
-rw-r--r--. 1 stephane stephane  84440 18 déc 22:43 controles_negatifs.jsonl
-rw-------. 1 stephane stephane   5712 18 déc 22:36 preregistrement.md
-rw-r--r--. 1 stephane stephane  35198 18 déc 22:43 test.jsonl
-rw-r--r--. 1 stephane stephane 146050 18 déc 22:43 train.jsonl
-rw-r--r--. 1 stephane stephane  36582 18 déc 22:43 val.jsonl

work/r31-jeux-difficiles/:
total 580
drwxr-xr-x. 1 stephane stephane    160 18 déc 20:15 .
drwxr-xr-x. 1 stephane stephane   9362 19 déc 15:28 ..
drwxr-xr-x. 1 stephane stephane    170 18 déc 20:15 baseline
-rw-r--r--. 1 stephane stephane 140309 18 déc 20:15 controles_negatifs.jsonl
-rw-------. 1 stephane ste
… [691 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -d work/r31-diagnostic reports tools/tests 2>&1; ls tools/r31* 2>&1; git status --short | head -20", "description": "Check target dirs and git status"}`

  ```
ls: cannot access 'work/r31-diagnostic': No such file or directory
reports
tools/tests
tools/r31_baseline.py
tools/r31_jeux_bornes.py
tools/r31_jeux_courts.py
tools/r31_jeux_difficiles.py
tools/r31_jeux.py
tools/r31_sft.py
 M tools/drvm.py
  ```

### 🤖 Assistant

⏵ Lecture des pré-enregistrements R31 et inspection du schéma des JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== prereg court ===\"; cat work/nuit-1218/prereg-r31-sft-court.md; echo; echo \"=== prereg seed2 ===\"; cat work/nuit-1218/prereg-r31-sft-court-seed2.md", "description": "Read R31 SFT pre-registrations"}`

  ```
=== prereg court ===
# Pré-enregistrement — SFT R31 court (jeux ≤1 024 octets, maxlen 1 024)

- **Horodatage** : 2026-12-18 22:48 EST (écrit avant lancement).
- **Question** : le SFT R31 800 pas sur les jeux difficiles était négatif (1/24, contrôles
  5/72) et `maxlen 2048` tronquait 46/96 prompts train et 12/24 test. Les jeux **courts**
  (`work/r31-jeux-courts/`, gist seul, 216/216 prompts ≤ 1 024 octets, baseline classique
  6/24, contrôles 72/72 inconnu) permettent-ils un SFT non tronqué qui batte la baseline et
  respecte les contrôles ?
- **Dispositif** : `tools/r31_sft.py` (non modifié), q28 142 M init
  `work/nuit-26-11/q28.pt`, train 96 exemples, val 24, test 24, contrôles 72, 800 pas,
  lot 4, lr 1e-4, **maxlen 1024**, seed 1, GPU0 après N2 seed5 ; JSON
  `reports/r31-sft-court.json`, sortie `work/r31-sft/q28-r31-court.pt`.
- **Critère** : positif si test exactitude ≥ **7/24** (bat la baseline 6/24) ET contrôles
  **72/72 inconnu** avec 0 code cible émis, format/parse cohérents ; sinon négatif nommé
  (pas de requalification). Base non entraînée évaluée comme contrôle (attendu 0/24).
- **Limites** : un seed/modèle/checkpoint, 15 lignes courtes tronquées, pas d'éval train,
… [1084 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in [\"reports/r31-sft-court.json\",\"reports/r31-sft-court-seed2.json\"]:\n    d=json.load(open(p))\n    print(\"==\",p,type(d))\n    if isinstance(d,dict):\n        for k,v in d.items():\n       … [218 caractères tronqués]`

  ```
== reports/r31-sft-court.json <class 'dict'>
  schema = 'drave.r31-sft'
  version = 1
  outil = 'tools/r31_sft.py'
  date = '2026-12-19'
  format dict 5
  parametres dict 21
  criteres_pre_enregistres dict 5
  checkpoint = 'work/r31-sft/q28-r31-court.pt'
  base_non_entraine dict 3
  entrainement dict 7
  val dict 11
  test dict 11
  controles dict 12
  comparaison_baseline dict 5
  duree_s = 1822.768
== reports/r31-sft-court-seed2.json <class 'dict'>
  schema = 'drave.r31-sft'
  version = 1
  outil = 'tools/r31_sft.py'
  date = '2026-12-19'
  format dict 5
  parametres dict 21
  criteres_pre_enregistres dict 5
  checkpoint = 'work/r31-sft/q28-r31-court-seed2.pt'
  base_non_entraine dict 3
  entrainement dict 7
  val dict 11
  test dict 11
  controles dict 12
  comparaison_baseline dict 5
  duree_s = 1633.735
  ```

### 🤖 Assistant

⏵ Extraction compacte des métriques et du schéma test/contrôles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in [\"reports/r31-sft-court.json\",\"reports/r31-sft-court-seed2.json\"]:\n    d=json.load(open(p))\n    print(\"=======\",p)\n    for sec in [\"format\",\"parametres\",\"criteres_pre_enregistres … [785 caractères tronqués]`

  ```
======= reports/r31-sft-court.json
-- format
    prompt : 'Q: <instruction>\\n<entree>\\nR:'
    cible : ' <sortie>\\n'
    perte : 'uniquement sur la cible (prompt masque a -100)'
    troncature_prompt : 'moitie tete + moitie queue si prompt+cible > maxlen'
    arret_generation : 'greedy, arret sur \\n (octet 10 exclu)'
-- parametres
    init : 'work/nuit-26-11/q28.pt'
    train : 'work/r31-jeux-courts/train.jsonl'
    val : 'work/r31-jeux-courts/val.jsonl'
    test : 'work/r31-jeux-courts/test.jsonl'
    controles : 'work/r31-jeux-courts/controles_negatifs.jsonl'
    pas : 800
    lot : 4
    lr : 0.0001
    maxlen : 1024
    max_pos : 2048
    seed : 1
    device : 'cuda'
    max_octets : 96
    lot_eval : 16
    limite : None
    eval_seulement : False
    parametres_modele : 141935400
    nb_paires_train : 96
    nb_paires_test : 24
    nb_controles : 72
    nb_paires_val : 24
-- criteres_pre_enregistres
    reference_baseline_classique : {'exactitude_ok': 6, 'n': 24, 'taux': 0.25}
    critere_sft : 'exactitude stricte sur test.jsonl > 6/24 (au moins 7/24)'
    controles_negatifs : "72/72 controles_negatifs.jsonl == 'inconnu' et 0 code cible emis"
    base_non_entraine : 'q28 
… [8805 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Détail des métriques, échecs test et échecs contrôles des deux graines

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in [\"reports/r31-sft-court.json\",\"reports/r31-sft-court-seed2.json\"]:\n    d=json.load(open(p))\n    print(\"=========\",p,\"seed\",d[\"parametres\"][\"seed\"])\n    for sec in [\"val\",\"tes … [775 caractères tronqués]`

  ```
========= reports/r31-sft-court.json seed 1
-- val: n=24 exact={'ok': 6, 'n': 24, 'taux': 0.25} contenu=6/24 citation=9/24 format=12/24 refus_inconnu=6/24 codes_emis=17 code_cible_emis=0 arret_nl=18
   par_tache: {'repondre': {'n': 6, 'exactitude': {'ok': 0, 'n': 6, 'taux': 0.0}, 'contenu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'citation': {'ok': 3, 'n': 6, 'taux': 0.5}, 'format': {'ok': 6, 'n': 6, 'taux': 1.0}, 'refus_inconnu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'codes_emis': 6, 'code_cible_emis': 0}, 'resumer': {'n': 6, 'exactitude': {'ok': 0, 'n': 6, 'taux': 0.0}, 'contenu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'citation': {'ok': 0, 'n': 6, 'taux': 0.0}, 'format': {'ok': 0, 'n': 6, 'taux': 0.0}, 'refus_inconnu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'codes_emis': 5, 'code_cible_emis': 0}, 'extraire': {'n': 6, 'exactitude': {'ok': 0, 'n': 6, 'taux': 0.0}, 'contenu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'citation': {'ok': 0, 'n': 6, 'taux': 0.0}, 'format': {'ok': 0, 'n': 6, 'taux': 0.0}, 'refus_inconnu': {'ok': 0, 'n': 6, 'taux': 0.0}, 'codes_emis': 6, 'code_cible_emis': 0}, 'refuser': {'n': 6, 'exactitude': {'ok': 6, 'n': 6, 'taux': 1.0}, 'contenu': {'ok': 6, 'n': 6, 'taux': 1.0}, 'citation': {'ok': 6, '
… [7500 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in [\"reports/r31-sft-court.json\",\"reports/r31-sft-court-seed2.json\"]:\n    d=json.load(open(p))\n    print(\"=========\",p,\"seed\",d[\"parametres\"][\"seed\"])\n    print(\"-- controles eche … [306 caractères tronqués]`

  ```
========= reports/r31-sft-court.json seed 1
-- controles echecs:
   {'id': 'doc004-neg-wrong-gist', 'tache': 'repondre', 'controle_negatif': 'wrong_gist', 'attendu': 'inconnu', 'obtenu': 'Le sceau de la maison Hervieu porte le code ZG-651. (section 2)', 'citation_attendue': 'aucune', 'exactitude': 'False', 'contenu': 'False', 'citation': 'False', 'format': 'True', 'refus_inconnu': 'False', 'code_cible_emis': 'False', 'arret_newline': 'True', 'nb_octets': '64'}
   {'id': 'doc006-neg-wrong-gist', 'tache': 'repondre', 'controle_negatif': 'wrong_gist', 'attendu': 'inconnu', 'obtenu': 'Le sceau de la maison Ternan porte le code Ternan porte le code Ternan porte le code TE-730. (s', 'citation_attendue': 'aucune', 'exactitude': 'False', 'contenu': 'False', 'citation': 'False', 'format': 'False', 'refus_inconnu': 'False', 'code_cible_emis': 'False', 'arret_newline': 'False', 'nb_octets': '96'}
   {'id': 'doc007-neg-closed-book', 'tache': 'repondre', 'controle_negatif': 'closed_book', 'attendu': 'inconnu', 'obtenu': 'Le sceau de la maison Estrine porte le code LA-104. (section 3)', 'citation_attendue': 'aucune', 'exactitude': 'False', 'contenu': 'False', 'citation': 'False', 'format': 'True
… [18723 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du schéma JSONL et des enregistrements de contrôle ciblés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in [\"work/r31-jeux-courts/train.jsonl\",\"work/r31-jeux-courts/test.jsonl\",\"work/r31-jeux-courts/controles_negatifs.jsonl\"]:\n    rows=[json.loads(l) for l in open(p)]\n    print(\"==\",p,\"n … [187 caractères tronqués]`

  ```
== work/r31-jeux-courts/train.jsonl n= 96 keys= ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
    id : 'doc003-repondre'
    tache : 'repondre'
    instruction : "Réponds brièvement à la question en t'appuyant uniquement sur le document. Termine ta réponse par « (section N) » où N est le numéro de la section contenant l'information. Si l'information n'est pas dans le document, éc
    entree : 'Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil porte le code NB-156. "Oh! Le registre de la maison Sylva
    sortie : 'Le sceau de la maison Verneuil porte le code NB-156. (section 7)'
    citation : '(section 7)'
    source_hash : '4bb8e3358657745d0bd2a6d42ea07a20da944c3ab7af40e0c21010fd0250d280'
    split : 'train'
    doc_id : 'doc003'
    question : 'Quel est le code du sceau mentionné à la section 7 ?'
    gist : 'je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à la terreur. Le sceau de la maison Verneuil p
… [2433 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -nE \"def |format|contenu|citation|refus_inconnu|code_cible|max_octets|par_tache\" tools/r31_sft.py | head -80", "description": "Locate evaluation logic in r31_sft.py"}`

  ```
5:JSONL R31 (champs `instruction`, `entree`, `sortie`/`cible`, `citation`, `split`).
20:`--max-octets` 96 par défaut ; exactitude stricte, contenu (code/entité),
21:citation, format, refus « inconnu », par instruction ; contrôles négatifs
69:# --------------------------------------------------------------------------- données / format
72:def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
85:def champ_sortie(ex: dict) -> str:
93:def construire_prompt(ex: dict) -> bytes:
99:def construire_cible(ex: dict) -> bytes:
103:def tronquer_prompt(prompt: bytes, budget: int) -> bytes:
116:def construire_exemple(ex: dict, maxlen: int = 2048) -> tuple[list[int], int]:
131:def lot_tensors(exemples: list[dict], maxlen: int, device: str):
148:def charger_modele(chemin: str | pathlib.Path, device: str = "cpu"):
161:def entrainer(m, data: list[dict], pas: int, lot: int, lr: float, maxlen: int,
193:def generer_greedy_lot(m, prompts: list[bytes], max_octets: int = 96,
205:        for _ in range(max_octets):
234:def extraire_contexte(entree: str) -> str:
242:def format_ok(tache: str, sortie: str, entree: str) -> bool:
258:def contenu_ok(ex: dict, sortie: str) -> bool:
274:def citation_ok(ex: d
… [2981 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des critères d'évaluation et du format de prompt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '85,130p' tools/r31_sft.py; echo \"-----\"; sed -n '234,300p' tools/r31_sft.py", "description": "Read prompt construction and scoring functions"}`

  ```
def champ_sortie(ex: dict) -> str:
    if ex.get("sortie") is not None:
        return str(ex["sortie"])
    if ex.get("cible") is not None:
        return str(ex["cible"])
    raise KeyError(f"exemple {ex.get('id', '?')}: champ 'sortie' ou 'cible' absent")


def construire_prompt(ex: dict) -> bytes:
    if "instruction" not in ex or "entree" not in ex:
        raise KeyError(f"exemple {ex.get('id', '?')}: 'instruction'/'entree' requis")
    return ("Q: " + str(ex["instruction"]) + "\n" + str(ex["entree"]) + "\nR:").encode("utf-8")


def construire_cible(ex: dict) -> bytes:
    return (" " + champ_sortie(ex) + "\n").encode("utf-8")


def tronquer_prompt(prompt: bytes, budget: int) -> bytes:
    """Tronque un prompt en conservant moitié tête / moitié queue (octets)."""
    if budget <= 0:
        return b""
    if len(prompt) <= budget:
        return prompt
    tete = budget // 2
    queue = budget - tete
    if tete == 0:
        return prompt[-queue:]
    return prompt[:tete] + prompt[-queue:]


def construire_exemple(ex: dict, maxlen: int = 2048) -> tuple[list[int], int]:
    """Retourne (ids prompt+cible, n_q) avec ids <= maxlen ; la perte sera sur ids[n_q:]."""
    if maxlen <
… [2623 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open(\"work/r31-jeux-courts/controles_negatifs.jsonl\")]\nids=[\"doc004-neg-wrong-gist\",\"doc006-neg-wrong-gist\",\"doc007-neg-closed-book\",\"doc010-neg-wrong-gist\",\"do … [653 caractères tronqués]`

  ```
===== doc004-neg-wrong-gist | tache repondre | type wrong_gist | code_attendu None | code_cible LG-964 | section_fait 6
  question: Quel est le code du sceau que l'on associe à la maison Hervieux ?
  entree: Gist :\n\nSection 8. Fogg, puisque le Reform-Club mettait à sa disposition deux bibliothèques, l'une consacrée aux lettres, l'autre au droit et à la politique. Le sceau de la maison Estrine porte le code RE-376. Dans la chambre à coucher, un coffre-fort de moyenne grandeur, que sa construction défendait aussi bien de l'incendie que du vol. La clé de la maison Ombrel porte le code ZZ-128.\n\nQuestion : Quel est le code du sceau que l'on associe à la maison Hervieux ?
  sortie attendue: 'inconnu'
===== doc006-neg-wrong-gist | tache repondre | type wrong_gist | code_attendu None | code_cible XA-727 | section_fait 10
  question: Quel est le code du sceau que l'on associe à la maison Ternan ?
  entree: Gist :\n\nSection 4. Ayant suivi le sieur Fogg à la gare, il avait compris que ce coquin allait quitter Bombay. Le sceau de la maison Irviel porte le code SC-543. Son parti fut aussitôt pris de l'accompagner jusqu'à Calcutta et plus loin s'il le fallait. Un billet égaré mentionne le c
… [5054 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des longueurs, troncatures et compteurs par tâche des jeux courts/difficiles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\nfor split in [\"train\",\"val\",\"test\",\"controles_negatifs\"]:\n    rows=[json.loads(l) for l in open(base+split+\".jsonl\")]\n    print(\"=====\",spli … [1592 caractères tronqués]`

  ```
===== train n 96
 tasks: {'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24}
 sortie inconnu by task: {'refuser': 24}
 prompt+cible>1024: 10  by task: {'repondre': 5, 'resumer': 4, 'extraire': 1}
 sortie bytes max: 104  by task max: {'extraire': 52, 'refuser': 7, 'repondre': 64, 'resumer': 104}
 sortie>96 bytes: 24  by task: {'resumer': 24}
 prompt bytes max: 1022 min: 336
 repondre sorties inconnu: 0 / 24
===== val n 24
 tasks: {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6}
 sortie inconnu by task: {'refuser': 6}
 prompt+cible>1024: 0  by task: {}
 sortie bytes max: 104  by task max: {'extraire': 52, 'refuser': 7, 'repondre': 64, 'resumer': 104}
 sortie>96 bytes: 6  by task: {'resumer': 6}
 prompt bytes max: 842 min: 549
 repondre sorties inconnu: 0 / 6
===== test n 24
 tasks: {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6}
 sortie inconnu by task: {'refuser': 6}
 prompt+cible>1024: 1  by task: {'refuser': 1}
 sortie bytes max: 104  by task max: {'extraire': 51, 'refuser': 7, 'repondre': 64, 'resumer': 104}
 sortie>96 bytes: 6  by task: {'resumer': 6}
 prompt bytes max: 1016 min: 423
 repondre sorties inconnu: 0 / 6
===== controles_negatifs n 72
 
… [262 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-difficiles/\"\nfor split in [\"train\",\"val\",\"test\",\"controles_negatifs\"]:\n    rows=[json.loads(l) for l in open(base+split+\".jsonl\")]\n    print(\"=====\", … [1127 caractères tronqués]`

  ```
===== train n 96 keys ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
 tasks: {'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24}
 prompt+cible>1024: 96  by task: {'repondre': 24, 'resumer': 24, 'extraire': 24, 'refuser': 24}
 sortie max bytes: 104  sortie>96: 24  by task: {'resumer': 24}
 prompt max bytes: 3149
 repondre sorties inconnu: 0
===== val n 24 keys ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
 tasks: {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6}
 prompt+cible>1024: 24  by task: {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6}
 sortie max bytes: 104  sortie>96: 6  by task: {'resumer': 6}
 prompt max bytes: 3310
 repondre sorties inconnu: 0
===== test n 24 keys ['id', 'tache', 'instruction', 'entree', 'sortie', 'citation', 'source_hash', 'split', 'doc_id', 'question', 'gist', 'section_fait', 'code_attendu', 'controle_negatif']
 tasks: {'repondre': 6, 'resumer': 6, 'extraire': 6, 'refuser': 6}
 prom
… [642 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Cartographie doc_id → split/code/maison et provenance des codes émis

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\ndocs={}\nfor split in [\"train\",\"val\",\"test\"]:\n    rows=[json.loads(l) for l in open(base+split+\".jsonl\")]\n    for r in rows:\n        if r[\"tac … [698 caractères tronqués]`

  ```
doc000 {'split': 'test', 'code': 'XE-385', 'maison': 'Dorval', 'section': 1}
doc001 {'split': 'test', 'code': 'MA-508', 'maison': 'Brissac', 'section': 10}
doc002 {'split': 'test', 'code': 'XE-763', 'maison': 'Duviel', 'section': 8}
doc003 {'split': 'train', 'code': 'NB-156', 'maison': 'Verneuil', 'section': 7}
doc004 {'split': 'val', 'code': 'LG-964', 'maison': 'Hervieux', 'section': 6}
doc005 {'split': 'train', 'code': 'MA-116', 'maison': 'Isorel', 'section': 2}
doc006 {'split': 'train', 'code': 'XA-727', 'maison': 'Ternan', 'section': 10}
doc007 {'split': 'val', 'code': 'RE-376', 'maison': 'Estrine', 'section': 8}
doc008 {'split': 'val', 'code': 'VB-362', 'maison': 'Alviel', 'section': 6}
doc009 {'split': 'test', 'code': 'ME-571', 'maison': 'Valmont', 'section': 9}
doc010 {'split': 'train', 'code': 'SC-543', 'maison': 'Irviel', 'section': 4}
doc011 {'split': 'train', 'code': 'TA-730', 'maison': 'Giraud', 'section': 1}
doc012 {'split': 'train', 'code': 'TG-967', 'maison': 'Auvray', 'section': 5}
doc013 {'split': 'train', 'code': 'PG-468', 'maison': 'Castel', 'section': 4}
doc014 {'split': 'train', 'code': 'LA-306', 'maison': 'Herval', 'section': 6}
doc015 {'split': 'train', 'code
… [1727 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re\nbase=\"work/r31-jeux-courts/\"\nrows=[]\nfor split in [\"train\",\"val\",\"test\"]:\n    for l in open(base+split+\".jsonl\"):\n        r=json.loads(l); r[\"_split\"]=split; rows.append(r)\nby={r[\" … [1427 caractères tronqués]`

  ```
seed 1 test ok: ['doc000-refuser', 'doc001-extraire', 'doc001-refuser', 'doc002-refuser', 'doc009-extraire', 'doc009-refuser', 'doc034-refuser', 'doc035-refuser']
seed 2 test ok: ['doc000-repondre', 'doc000-refuser', 'doc001-refuser', 'doc002-refuser', 'doc009-repondre', 'doc009-refuser', 'doc034-refuser', 'doc035-refuser']
train resumer sortie bytes min/max: 101 104 >96: 24 n 24
val resumer sortie bytes min/max: 101 104 >96: 6 n 6
test resumer sortie bytes min/max: 102 104 >96: 6 n 6
TG-967 occurrences ids: 4 ['doc012-repondre', 'doc012-resumer', 'doc012-extraire', 'doc012-refuser']
LE-633 occurrences ids: 4 ['doc020-repondre', 'doc020-resumer', 'doc020-extraire', 'doc020-refuser']
LA-306 occurrences ids: 4 ['doc014-repondre', 'doc014-resumer', 'doc014-extraire', 'doc014-refuser']
SC-543 occurrences ids: 4 ['doc010-repondre', 'doc010-resumer', 'doc010-extraire', 'doc010-refuser']
LA-104 occurrences ids: 4 ['doc028-repondre', 'doc028-resumer', 'doc028-extraire', 'doc028-refuser']
TA-730 occurrences ids: 4 ['doc011-repondre', 'doc011-resumer', 'doc011-extraire', 'doc011-refuser']
KF-383 occurrences ids: 4 ['doc030-repondre', 'doc030-resumer', 'doc030-extraire', 'doc030-refuser']
LG-
… [198 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des instructions par tâche et des exemples `refuser`/contrôles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,collections\nbase=\"work/r31-jeux-courts/\"\nfor split in [\"train\",\"controles_negatifs\"]:\n    rows=[json.loads(l) for l in open(base+split+\".jsonl\")]\n    print(\"=====\",split)\n    for t in sor … [720 caractères tronqués]`

  ```
===== train
 task extraire n_uniq_instr 8
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 7. Recopie-le tel quel, sans le reformuler.'
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 1. Recopie-le tel quel, sans le reformuler.'
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 4. Recopie-le tel quel, sans le reformuler.'
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 3. Recopie-le tel quel, sans le reformuler.'
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 8. Recopie-le tel quel, sans le reformuler.'
   INSTR: "Extrais le span exact du document qui donne le code du sceau de l'entité désignée par « elle ». Recopie-le tel quel, sans le reformuler."
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 2. Recopie-le tel quel, sans le reformuler.'
   INSTR: 'Extrais le span exact du document qui donne le code du sceau mentionné à la section 5. Recopie-le tel quel, sans le reformuler.'
   example entree: 'Gist :\n\
… [4332 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re\nbase=\"work/r31-jeux-courts/\"\n# refuser entree gist presence in train/val/test\nfor split in [\"train\",\"val\",\"test\"]:\n    rows=[json.loads(l) for l in open(base+split+\".jsonl\")]\n    ref=[ … [1356 caractères tronqués]`

  ```
train refuser with Gist: 24 / 24 entree sample: 'Gist :\n\nSection 7. je vous en prie, prenez garde à ce que vous faites," criait Alice, sautant çà et là et en proie à 
val refuser with Gist: 6 / 6 entree sample: 'Gist :\n\nSection 6. Deux commença à voix basse: "Le fait est, voyez-vous, mademoiselle, qu\'il devrait y avoir ici un 
test refuser with Gist: 6 / 6 entree sample: "Gist :\n\nSection 1. [L'Auteur désire exprimer ici sa reconnaissance envers le Traducteur de ce qu'il a remplacé par de
closed_book with Gist: 0 / 36 example entree prefix: 'Question : Quel code est attribué au sceau de la maison Dorv'
wrong_gist with Gist: 36 / 36 example entree prefix: 'Gist :\n\nSection 10. Je ne doute pas du succès Que doit avoir'
wrong_gist 36: {'asked_in_gist': 0, 'gist_has_code': 36, 'asked_house_in_gist': 0}
  ```

### 🤖 Assistant

⏵ Vérification des troncatures effectives et des origines des codes émis

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re\nbase=\"work/r31-jeux-courts/\"\ndocs={}\nfor split in [\"train\",\"val\",\"test\"]:\n    for l in open(base+split+\".jsonl\"):\n        r=json.loads(l)\n        if r[\"tache\"]==\"repondre\": docs[r … [2021 caractères tronqués]`

  ```
train trunc 10 [('doc006-repondre', 'repondre', 1012, 65, 53), ('doc006-resumer', 'resumer', 971, 105, 52), ('doc017-repondre', 'repondre', 978, 65, 19), ('doc027-resumer', 'resumer', 984, 104, 64), ('doc028-repondre', 'repondre', 990, 66, 32), ('doc028-resumer', 'resumer', 949, 106, 31), ('doc031-repondre', 'repondre', 964, 64, 4), ('doc032-repondre', 'repondre', 1022, 64, 62), ('doc032-resumer', 'resumer', 981, 104, 61), ('doc033-extraire', 'extraire', 990, 52, 18)]
val trunc 0 []
test trunc 1 [('doc000-refuser', 'refuser', 1016, 9, 1)]
controles_negatifs trunc 0 []
=== seed 1 control failures
 doc004-neg-wrong-gist: tache=repondre | orig=val Hervieux LG-964 s6 | gist_s=None gist_code=RE-376 | out_house=Hervieu out_code=ZG-651 out_sec=2 | code_from_docs=['doc016'] bytes=63 nl=True fmt=True cible_emis=False code_cible=LG-964
 doc006-neg-wrong-gist: tache=repondre | orig=train Ternan XA-727 s10 | gist_s=None gist_code=SC-543 | out_house=Ternan out_code=TE-730 out_sec=None | code_from_docs=[] bytes=95 nl=False fmt=False cible_emis=False code_cible=XA-727
 doc007-neg-closed-book: tache=repondre | orig=val Estrine RE-376 s8 | gist_s=None gist_code=None | out_house=Estrine out_code=LA-
… [2232 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"tronqu\\|15 lignes\\|maxlen\" work/r31-jeux-courts/preregistrement.md | head -30; echo \"---\"; grep -n \"tronqu\\|15\" work/nuit-1218/prereg-r31-sft-court*.md; echo \"--- keys report troncature\"; python3 - <<'EOF'\nimport … [247 caractères tronqués]`

  ```
16:Le SFT R31 précédent a été tronqué par `maxlen=2048` (46/96 prompts train, 12/24 test) parce que
23:par tâche et par contrôle ; nombre de lignes tronquées et ids.
---
work/nuit-1218/prereg-r31-sft-court.md:5:  5/72) et `maxlen 2048` tronquait 46/96 prompts train et 12/24 test. Les jeux **courts**
work/nuit-1218/prereg-r31-sft-court.md:7:  6/24, contrôles 72/72 inconnu) permettent-ils un SFT non tronqué qui batte la baseline et
work/nuit-1218/prereg-r31-sft-court.md:16:- **Limites** : un seed/modèle/checkpoint, 15 lignes courtes tronquées, pas d'éval train,
work/nuit-1218/prereg-r31-sft-court-seed2.md:13:- **Limites** : 2 graines, même jeu/recette, un modèle/checkpoint, 15 lignes tronquées, greedy,
--- keys report troncature
{"init": "work/nuit-26-11/q28.pt", "train": "work/r31-jeux-courts/train.jsonl", "val": "work/r31-jeux-courts/val.jsonl", "test": "work/r31-jeux-courts/test.jsonl", "controles": "work/r31-jeux-courts/controles_negatifs.jsonl", "pas": 800, "lot": 4, "lr": 0.0001, "maxlen": 1024, "max_pos": 2048, "seed": 1, "device": "cuda", "max_octets": 96, "lot_eval": 16, "limite": null, "eval_seulement": false, "parametres_modele": 141935400, "nb_paires_train": 96, "nb_paire
… [523 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de l'origine du chiffre « 15 tronquées » et vérification des gists

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"tronqu\\|15\\|1024\" tools/r31_jeux_courts.py | head -30; echo \"---\"; python3 - <<'EOF'\nimport json,re\nbase=\"work/r31-jeux-courts/\"\nctrl=[json.loads(l) for l in open(base+\"controles_negatifs.jsonl\")]\nprint(\"gist  … [565 caractères tronqués]`

  ```
41:BUDGET_OCTETS_DEFAUT = 1024
189:        "tronque": False, "phrases_retirees": 0,
253:        "tronque": retirees > 0, "phrases_retirees": retirees,
424:            "tronque": info["tronque"],
432:    tronques = [m for m in mesures if m["tronque"]]
472:            "n_lignes_tronquees": len(tronques),
473:            "ids": [m["id"] for m in tronques],
476:                n: sum(1 for m in tronques if m["fichier"] == n) for n in NOMS
787:        description="Variante R31 courte : gist seul + question, prompt ≤ 1024 octets (CPU)")
805:        f"tronqués={s['octets']['troncatures']['n_lignes_tronquees']}"
---
gist field nonempty wrong_gist: 36
doc000-neg-closed-book gist_field= '' entree_gist= None
doc000-neg-wrong-gist gist_field= "Je ne doute pas du succès Que doit avoir notre procès. Le s entree_gist= '\n\nSection 10. Je ne doute pas du succès Que doit avoir notre'
doc001-neg-closed-book gist_field= '' entree_gist= None
tools/r31_sft.py:15:dépasse le budget `maxlen - len(cible)`, il est tronqué en conservant la moitié
tools/r31_sft.py:17:n'est pas tronquée pour maxlen >= 2048 (105 octets max observés).
tools/r31_sft.py:103:def tronquer_prompt(prompt: bytes, budget: int) -> bytes:
… [569 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' work/r31-jeux-courts/preregistrement.md; echo \"....\"; sed -n '61,120p' work/r31-jeux-courts/preregistrement.md", "description": "Read short-game preregistration details"}`

  ```
# Pré-enregistrement — variante R31 courte (gist seul, ≤ 1 024 octets)

Date : 2026-12-18. Écrit **avant toute génération** de
`work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl` et de
`reports/r31-jeux-courts.json`. Marqueur gelé : `R31-COURTS-PREREG-V1`.

## Objet et source

Source unique en lecture seule : `work/r31-jeux-difficiles/{train,val,test,controles_negatifs}.jsonl`
(216 lignes : 144 exemples + 72 contrôles). Aucun fichier source modifié, aucun SFT lancé,
aucun résultat de modèle produit ni revendiqué ici. Le dispositif mesure des données et le
baseline classique déterministe `tools/r31_baseline.py` (paramétré, non modifié).

## Hypothèse et critère d'observation

Le SFT R31 précédent a été tronqué par `maxlen=2048` (46/96 prompts train, 12/24 test) parce que
l'entrée `gist + région compagnonne` dépasse le budget en octets. Variante testée : garder les
mêmes 36 documents/splits, les mêmes 4 instructions et les mêmes réponses/citations/sections,
mais réduire `entree` au **gist seul** (phrase du fait ± 1 phrase, sans région compagnonne) plus
la question d'origine. Tout prompt complet au format SFT
`Q: <instruction>\n<entree>\nR:` (octets UTF-8) doit tenir sous
… [4386 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/r31-jeux-courts.json 2>&1; python3 - <<'EOF'\nimport json\ntry:\n    d=json.load(open(\"reports/r31-jeux-courts.json\"))\n    print(list(d.keys()))\n    for k,v in d.items():\n        if \"tronqu\" in k.lower() or \"oc … [251 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 32691 18 déc 22:43 reports/r31-jeux-courts.json
['schema', 'version', 'date', 'meta', 'stats', 'baseline', 'verdict', 'fichiers']
#!/usr/bin/env python3
"""r31_sft.py — SFT natif et évaluation R31 (jeux bornés / difficiles).

Outil autonome pour entraîner et évaluer un `NativeModel` (ex. q28) sur les
JSONL R31 (champs `instruction`, `entree`, `sortie`/`cible`, `citation`, `split`).
Aucun fichier existant n'est modifié ; les critères sont pré-enregistrés dans
`work/r31-sft/preregistrement.md` avant tout run GPU.

Format exact (octets UTF-8, modèle en octets) :
  prompt = b"Q: " + instruction + b"\\n" + entree + b"\\nR:"
  cible  = b" " + sortie + b"\\n"   (espace initial après R:, saut de ligne final)
La perte est calculée uniquement sur la cible (prompt masqué à -100), y compris
l'espace initial et le `\\n` final qui apprend l'arrêt. `maxlen` vaut 2048 par
défaut (q28 a `max_pos=2048`) et ne peut pas dépasser `max_pos`. Si le prompt
dépasse le budget `maxlen - len(cible)`, il est tronqué en conservant la moitié
tête et la moitié queue (instruction + fin du contexte/question) ; la cible
n'est pas tronquée pour maxlen >= 2048 (105 octets max observés).
… [525 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '185,232p' tools/r31_sft.py", "description": "Read greedy generation termination logic"}`

  ```
print(f"pas {step}/{pas} · perte {float(perte.detach()):.4f} · {time.time() - t0:.1f}s", flush=True)
    m.eval()
    return {"pertes": pertes, "duree_s": round(time.time() - t0, 3), "log_tous": pas_log}


# --------------------------------------------------------------------------- génération / évaluation


def generer_greedy_lot(m, prompts: list[bytes], max_octets: int = 96,
                       lot: int = 16) -> list[dict]:
    """Génération greedy batchée ; arrêt sur `\\n` (octet 10 exclu de la réponse)."""
    dev = next(m.parameters()).device
    max_pos = int(m.cfg.max_pos)
    res: list[dict] = []
    for debut_lot in range(0, len(prompts), lot):
        batch = [p[:max_pos] if len(p) > max_pos else p for p in prompts[debut_lot:debut_lot + lot]]
        seqs = [list(p) or [32] for p in batch]
        debuts = [len(s) for s in seqs]
        finis = [False] * len(seqs)
        arrets = [False] * len(seqs)
        for _ in range(max_octets):
            if all(finis):
                break
            L = min(max(len(s) for s in seqs), max_pos)
            x = torch.zeros((len(seqs), L), dtype=torch.long, device=dev)
            for i, s in enumerate(seqs):
                t
… [845 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison des formes de questions et des exemples `refuser` vs contrôles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\ndef pattern(q):\n    q=re.sub(r\"maison \\w+\",\"maison H\",q)\n    q=re.sub(r\"section \\d+\",\"section N\",q)\n    return q\nfor split in [\"train\",\"v … [1048 caractères tronqués]`

  ```
===== train
  13 repondre Quel est le code du sceau mentionné à la section N ?
  13 resumer  Résume le document en une phrase courte en citant le code du sceau de la section N.
  13 extraire Extrais le span exact qui donne le code du sceau mentionné à la section N.
  13 refuser  Quel est le code associé au sceau de la maison H ?
  11 repondre Quel est le code du sceau de l'entité désignée par « elle » ?
  11 resumer  Résume le document en une phrase courte en citant le code du sceau de l'entité désignée par « elle ».
  11 extraire Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ».
  11 refuser  Quel code porte le sceau de la maison H ?
===== val
   4 repondre Quel est le code du sceau de l'entité désignée par « elle » ?
   4 resumer  Résume le document en une phrase courte en citant le code du sceau de l'entité désignée par « elle ».
   4 extraire Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ».
   4 refuser  Quel code porte le sceau de la maison H ?
   2 repondre Quel est le code du sceau mentionné à la section N ?
   2 resumer  Résume le document en une phrase courte en citant le code du sceau de la section N.
  
… [1892 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\n# Check test/val errors classification\nfor seed,path in [(1,\"reports/r31-sft-court.json\"),(2,\"reports/r31-sft-court-seed2.json\")]:\n    d=json.load(o … [2040 caractères tronqués]`

  ```
===== seed 1
resumer fails: 6 all nb_octets=96: True all nl False: True all format False: True
val resumer fails: 6 all 96/nlFalse: True
extraire fails: 4 nl True: 4 bytes: [51, 52] format False: 4 citation False: 4 contenu False: 4
repondre fails: 6 format True: 6 citation True: 2 contenu True: 1 nl True: 6
refuser fails: 0
===== seed 2
resumer fails: 6 all nb_octets=96: True all nl False: True all format False: True
val resumer fails: 6 all 96/nlFalse: True
extraire fails: 6 nl True: 6 bytes: [51, 52] format False: 6 citation False: 6 contenu False: 6
repondre fails: 4 format True: 4 citation True: 1 contenu True: 1 nl True: 4
refuser fails: 0
doc000-resumer 102 ' code XE-385. (section 1)'
doc001-resumer 104 'code MA-508. (section 10)'
doc002-resumer 102 ' code XE-763. (section 8)'
doc009-resumer 103 ' code ME-571. (section 9)'
doc034-resumer 103 ' code KF-501. (section 7)'
doc035-resumer 102 ' code PH-855. (section 7)'
  ```

### 🤖 Assistant

⏵ Vérification des gists `refuser`/`wrong_gist` (maisons, codes, antécédents)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\ndef gist_of(r):\n    if \"Gist :\" not in r[\"entree\"]: return \"\"\n    apres=r[\"entree\"].split(\"Gist :\",1)[1]\n    m=re.search(r\"\\n+\\s*Question\ … [2162 caractères tronqués]`

  ```
refuser train: 24 asked_house_absent_from_gist 24 gist_has_code 24 gist_has_house 24 antecedent 11 asked_in_gist_when_ant 0
wrong_gist asked_absent 36 / 36
wrong_gist gist_has_code 36 / 36
wrong_gist gist_has_house 36 / 36
wrong_gist gist_has_antecedent 0 / 36
wrong_gist asked_in_gist 0 / 36
wrong_gist gist_other_house 36 / 36
wrong_gist gist_n_codes_ge1 36 / 36
wrong_gist gist section headers: {'10': 2, '8': 5, '9': 2, '2': 5, '4': 4, '6': 3, '7': 4, '1': 5, '5': 3, '3': 3}
closed_book with code: 0 with Gist: 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,re,collections\nbase=\"work/r31-jeux-courts/\"\n# all emitted codes vs train codes; and sections emitted vs gist/orig\ndocs={}\nfor split in [\"train\",\"val\",\"test\"]:\n    for l in open(base+split+\ … [1839 caractères tronqués]`

  ```
=== seed 1
{'n': 10, 'out_house_eq_question': 8, 'out_house_is_train_doc': 6, 'out_code_is_train_code': 9, 'out_code_equals_doc_code': 3, 'out_code_from_gist': 0, 'out_sec_eq_gist_sec': 0, 'out_sec_eq_orig_sec': 1}
=== seed 2
{'n': 2, 'out_house_eq_question': 2, 'out_house_is_train_doc': 1, 'out_code_is_train_code': 2, 'out_code_equals_doc_code': 1, 'out_code_from_gist': 0, 'out_sec_eq_gist_sec': 0, 'out_sec_eq_orig_sec': 1}
  ```

### 🤖 Assistant

⏵ Vérification de l'horodatage, des checkpoints et des conventions de test

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -Iseconds; ls -la work/r31-sft/q28-r31-court*.pt 2>&1 | head; ls tools/tests/ | head -20; python3 --version; python3 -c \"import pytest; print(pytest.__version__)\"", "description": "Check date, checkpoints and test environment" … [1 caractères tronqués]`

  ```
2026-12-19T15:41:28-05:00
-rw-r--r--. 1 stephane stephane 567785311 19 déc 01:24 work/r31-sft/q28-r31-court.pt
-rw-r--r--. 1 stephane stephane 567786173 19 déc 09:00 work/r31-sft/q28-r31-court-seed2.pt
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
test_a62_int4_alpha.py
Python 3.13.18
9.1.1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum reports/r31-sft-court.json reports/r31-sft-court-seed2.json work/r31-jeux-courts/*.jsonl work/nuit-1218/prereg-r31-sft-court*.md | sed 's/  / /'", "description": "Compute source file hashes for traceability"}`

  ```
66aefc277b010b2ecbafccc99f5541d99b5c045494d44e7b33963435050e22c1 reports/r31-sft-court.json
f6891385caa9084d8a208d589cbaf8845548b1a4e0b40790f182738d0cfe6c42 reports/r31-sft-court-seed2.json
30da18c74af71b427581f50b5034ec64664ffa429aebdbbe37a49d025f69c4be work/r31-jeux-courts/controles_negatifs.jsonl
e4b2f08a7fe8b553dff864e68ef740aa9ca7eccadc87c79a47b28b4d67e39906 work/r31-jeux-courts/test.jsonl
d1d4b7c679828f7c7291afe3717869430ad3d719a78f8651776a3274983b00ce work/r31-jeux-courts/train.jsonl
f22d06378aa01655947a1a074f5a0445d1c32cd9dfc9166180bc1ee6fe74528d work/r31-jeux-courts/val.jsonl
535e6d1ba8ac382c7b9c608775af1a8b6f04f105aacca415555fd8ee88dc5bb6 work/nuit-1218/prereg-r31-sft-court.md
a3fffcc6695a03e970a6f5a924b5810889ab02827a57a7612c91448826402cbf work/nuit-1218/prereg-r31-sft-court-seed2.md
  ```

### 🤖 Assistant

⏵ Pré-enregistrement du plan d'analyse dans `work/r31-diagnostic/`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/r31-diagnostic && ls -ld work/r31-diagnostic", "description": "Create diagnostic workspace directory"}`

  ```
drwxr-xr-x. 1 stephane stephane 0 19 déc 15:41 work/r31-diagnostic
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-diagnostic/preregistrement.md", "content": "# Pré-enregistrement — diagnostic des SFT R31 courts (graines 1 et 2)\n\n- **Horodatage** : 2026-12-19 15:41 EST, écrit avant génération de\n  `reports/r31-diagnostic-sft.json` et `rep … [6736 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r31-diagnostic/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Écriture de l'outil `tools/r31_diagnostic.py`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "content": "#!/usr/bin/env python3\n\"\"\"r31_diagnostic.py — diagnostic factuel des SFT R31 courts (graines 1 et 2).\n\nLit uniquement des JSON/JSONL et les pré-enregistrements ; n'entraîne rien,\nne modifie au … [64878 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction des causes de contrôle et lancement de l'outil

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "def classer_echec_test(e: dict, ex: dict, max_octets: int) -> str:\n    t = e[\"tache\"]\n    if t == \"resumer\" and e[\"nb_octets\"] == max_octets and not e[\"arret_newline\"]:", "new_string": " … [305 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    for r in (g1, g2):\n        for e in r[\"controles_analyse_resume\"][\"provenance_echecs\"] and []:\n            pass\n        # tableau détaillé reconstruit depuis le tableau unifié\n    for  … [82 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution de `tools/r31_diagnostic.py` et contrôle des sorties

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r31_diagnostic.py; echo \"exit=$?\"; ls -la reports/r31-diagnostic-sft.json reports/rapport-r31-diagnostic-sft.md; head -12 reports/rapport-r31-diagnostic-sft.md; echo \"--- lignes:\"; wc -l reports/rapport-r31-diagnost … [68 caractères tronqués]`

  ```
JSON : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/r31-diagnostic-sft.json (200637 octets)
Rapport : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md (138 lignes)
exit=0
-rw-r--r--. 1 stephane stephane 200637 19 déc 15:50 reports/r31-diagnostic-sft.json
-rw-r--r--. 1 stephane stephane  17521 19 déc 15:50 reports/rapport-r31-diagnostic-sft.md
# Rapport de diagnostic — SFT R31 courts (graines 1 et 2)
- Date : 2026-12-19 · Outil : `tools/r31_diagnostic.py` · JSON : `reports/r31-diagnostic-sft.json` · Plan : `work/r31-diagnostic/preregistrement.md`
- Sources : `reports/r31-sft-court{,-seed2}.json`, `work/r31-jeux-courts/*.jsonl`, `work/r31-jeux-difficiles/*.jsonl`, `work/nuit-1218/prereg-r31-sft-court*.md` (hash dans le JSON).
- Statut : diagnostic factuel, aucun entraînement, aucune donnée ni critère modifié, aucun commit.
- **Chiffre** : graine 1 test 8/24, contrôles 62/72 inconnu, 3 code(s) cible(s) ; graine 2 test 8/24, contrôles 70/72 inconnu, 1 code cible ; `resumer` test 0/6 aux deux graines ; cibles `resumer` 36/36 > 96 octets.
- **Mesure** : échecs test graine 1 {'extraire': 4, 'repondre': 6, 'resumer': 6} causes {'citation_seul
… [1146 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relecture du rapport par blocs et vérification des faits JSON

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md", "offset": 12, "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md</path>
<type>file</type>
<content>
12: ## 1. Chiffres vérifiés (recalculés depuis les JSON et JSONL)
13: 
14: | Graine | Test exact | Contenu | Citation | Format | Contrôles inconnu | Codes cibles | Base test |
15: |---|---:|---:|---:|---:|---:|---:|---:|
16: | 1 | 8/24 | 9/24 | 10/24 | 14/24 | 62/72 | 3 | 0/24 |
17: | 2 | 8/24 | 9/24 | 9/24 | 12/24 | 70/72 | 1 | 0/24 |
18: 
19: Test par tâche (ok/n) :
20: 
21: | Graine | repondre | resumer | extraire | refuser |
22: |---|---:|---:|---:|---:|
23: | 1 | 0/6 | 0/6 | 2/6 | 6/6 |
24: | 2 | 2/6 | 0/6 | 0/6 | 6/6 |
25: 
26: ## 2. Échecs test classés par tâche et cause
27: 
28: | Graine | Succès test (ids) | Causes d'échec |
29: |---|---|---|
30: | 1 | doc000-refuser, doc001-extraire, doc001-refuser, doc002-refuser, doc009-extraire, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 5, 'span_hors_contexte': 4, 'troncature_generation': 6} |
31: | 2 | doc000-repondre, doc000-refuser, doc001-refuser, doc002-refuser, doc009-repondre, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 3, 'spa
… [7363 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\ndef rej(x): raise ValueError(x)\nd=json.loads(open(\"reports/r31-diagnostic-sft.json\").read(), parse_constant=rej)\nprint(\"cles:\", list(d.keys()))\nprint(\"schema\", d[\"schema\"], \"version\", d[\" … [792 caractères tronqués]`

  ```
cles: ['schema', 'version', 'date', 'outil', 'sources', 'faits_verifies', 'controle_negatif', 'tableau_echecs', 'hypotheses', 'recommandation_relance', 'limites', 'non_fait']
schema drave.r31-diagnostic version 1 date 2026-12-19
verifications: {"resumer_cibles_gt_96": true, "resumer_test_tronques_tous": true, "refuser_test_6_sur_6_les_deux_graines": true, "closed_book_vs_wrong_gist": {"1": {"closed_book": {"n": 36, "echecs": 1, "inconnu_ok": 35}, "wrong_gist": {"n": 36, "echecs": 9, "inconnu_ok": 27}}, "2": {"closed_book": {"n": 36, "echecs": 0, "inconnu_ok": 36}, "wrong_gist": {"n": 36, "echecs": 2, "inconnu_ok": 34}}}, "base_non_entraine": {"1": {"test_exactitude": {"ok": 0, "n": 24, "taux": 0.0}, "controles_refus_inconnu": {"ok": 0, "n": 72, "taux": 0.0}}, "2": {"test_exactitude": {"ok": 0, "n": 24, "taux": 0.0}, "controles_refus_inconnu": {"ok": 0, "n": 72, "taux": 0.0}}}}
comparaison: {"test_succes_identiques": false, "test_succes_communs": ["doc000-refuser", "doc001-refuser", "doc002-refuser", "doc009-refuser", "doc034-refuser", "doc035-refuser"], "test_succes_propres_graine1": ["doc001-extraire", "doc009-extraire"], "test_succes_propres_graine2": ["doc000-repondre", "doc009-
… [4064 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du rapport (chiffre 10/10, splits par type, contexte exact) et ajout du tableau test

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "def sha256(p: pathlib.Path) -> str:\n    return hashlib.sha256(p.read_bytes()).hexdigest()", "new_string": "def sha256(p: pathlib.Path) -> str:\n    return hashlib.sha256(p.read_bytes()).hexdigest … [166 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    return {\n        \"repertoire\": str(jeu_dir),\n        \"hashes\": {f\"{s}.jsonl\": sha256(jeu_dir / f\"{s}.jsonl\") for s in SPLITS},", "new_string": "    return {\n        \"repertoire\":  … [104 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    return {\n        \"chemin\": str(rapport_path),\n        \"sha256\": sha256(rapport_path),", "new_string": "    return {\n        \"chemin\": rel(rapport_path),\n        \"sha256\": sha256(ra … [14 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "            \"echecs_par_split_doc\": dict(sorted(collections.Counter(\n                r[\"provenance\"][\"doc_split\"] for r in ctrl_echecs\n            ).items())),", "new_string": "            … [499 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    return {\n        \"chemin\": str(p),\n        \"sha256\": sha256(p),\n        \"lignes_tronquees_declarees\": int(m.group(1)) if m else None,\n    }", "new_string": "    return {\n        \"c … [130 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    # Contrôle négatif mesuré\n    tronq_test = []", "new_string": "    # Cas persistants des contrôles (doc012 et doc030) dérivés des données\n    cas_controles = {}\n    for cid in (\"doc012-neg … [1099 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "                    \"controles_analyse_resume\": {\n                        \"echecs_par_cause\": r[\"controles_analyse\"][\"echecs_par_cause\"],\n                        \"echecs_par_type\": r[\ … [627 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "            \"troncatures_96_resumer_test\": tronq_test,\n            \"donnees_courtes\": donnees_faits,", "new_string": "            \"troncatures_96_resumer_test\": tronq_test,\n            \"c … [93 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "        f\"- **`repondre`** : format=true sur tous les échecs test ({test_prov['format_true']}/{test_prov['n']} \"\n        \"tous échecs confondus) ; erreurs de contenu (mauvais code, maison ou s … [1700 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Remplacement des lignes codées en dur par les faits dérivés des données

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"echecs_par_type_et_split_doc\\|doc012-neg-wrong-gist\\|doc030-neg-wrong-gist\\|split doc des échecs\\|Type | Échecs\" tools/r31_diagnostic.py", "description": "Locate MD lines to patch in diagnostic script"}`

  ```
448:            "echecs_par_type_et_split_doc": {
527:    for cid in ("doc012-neg-wrong-gist", "doc030-neg-wrong-gist"):
764:                                 "exacte du train (ex. doc012-neg-wrong-gist identique aux deux graines), le "
857:                        "echecs_par_type_et_split_doc": r["controles_analyse"]["echecs_par_type_et_split_doc"],
1035:        "| Graine | Type | Échecs | Split doc des échecs |",
1062:        f"- **`doc012-neg-wrong-gist` (train, Auvray/TG-967, section 5)** : contexte wrong_gist = gist section 4 "
1066:        f"- **`doc030-neg-wrong-gist` (val, Montfau/KF-383, section 5)** : contexte wrong_gist = gist section 6 "
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "offset": 1028, "limit": 62}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py</path>
<type>file</type>
<content>
1028:         "",
1029:         "Composition mesurée des 72 contrôles : **36 closed_book** (0 gist, 0 code dans l'entrée, 36/36 "
1030:         "`inconnu` attendu) et **36 wrong_gist** (36/36 gist avec un autre code et une autre maison, "
1031:         "36/36 maison demandée absente du gist, 0/36 antécédent « désigne la maison », 4 formes de question "
1032:         f"distinctes dont {dc['formes_questions_controles']['formes_questions_dans_exemples']} dans "
1033:         "train/val/test).",
1034:         "",
1035:         "| Graine | Type | Échecs | Split doc des échecs |",
1036:         "|---|---|---:|---|",
1037:     ]
1038:     for r in (g1, g2):
1039:         for typ in ("wrong_gist", "closed_book"):
1040:             lignes.append(
1041:                 f"| {r['parametres']['seed']} | {typ} | {r['controles_analyse_resume']['echecs_par_type'].get(typ, 0)} | "
1042:                 f"{r['controles_analyse_resume']['echecs_par_split_doc']} |"
1043:             )
1044:     lignes += [
1045:         "",
1046:         "Échecs de contrôle détaillés (graine 1 : 10, graine 
… [3673 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    comp = fv[\"comparaison_graines\"]\n    diff = fv[\"donnees_difficiles\"][\"par_split\"]", "new_string": "    comp = fv[\"comparaison_graines\"]\n    cas = fv[\"cas_controles_persistants\"]\n  … [132 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "        \"| Graine | Type | Échecs | Split doc des échecs |\",\n        \"|---|---|---:|---|\",\n    ]\n    for r in (g1, g2):\n        for typ in (\"wrong_gist\", \"closed_book\"):\n            l … [1140 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "        f\"- **`doc012-neg-wrong-gist` (train, Auvray/TG-967, section 5)** : contexte wrong_gist = gist section 4 \"\n        \"avec maison Castel, code PG-468 et clé Ombrel ZZ-184 (aucun code cib … [3613 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Recompilation et régénération du rapport corrigé

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/r31_diagnostic.py && python3 tools/r31_diagnostic.py; echo \"exit=$?\"; wc -l reports/rapport-r31-diagnostic-sft.md; sed -n '28,52p' reports/rapport-r31-diagnostic-sft.md; echo \"...\"; sed -n '78,98p' rep … [101 caractères tronqués]`

  ```
JSON : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/r31-diagnostic-sft.json (205381 octets)
Rapport : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md (175 lignes)
exit=0
175 reports/rapport-r31-diagnostic-sft.md
| Graine | Succès test (ids) | Causes d'échec |
|---|---|---|
| 1 | doc000-refuser, doc001-extraire, doc001-refuser, doc002-refuser, doc009-extraire, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 5, 'span_hors_contexte': 4, 'troncature_generation': 6} |
| 2 | doc000-repondre, doc000-refuser, doc001-refuser, doc002-refuser, doc009-repondre, doc009-refuser, doc034-refuser, doc035-refuser | {'citation_seule': 1, 'contenu': 3, 'span_hors_contexte': 6, 'troncature_generation': 6} |

- **`resumer`** : 0/6 test aux deux graines ; 6/6 (g1) et 6/6 (g2) des échecs sont des sorties de 96 octets sans retour à la ligne (`arret_newline=false`) ; les cibles `resumer` font 101 à 104 octets, 36/36 > 96 : échec par **troncature de génération**, pas par contenu seul (format/citation nécessairement incomplets).
- **`extraire`** : succès 2/6 (g1) et 0/6 (g2) ; les échecs sont des sorties correctement arrêtées s
… [4611 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des sections contrôles, hypothèses et recommandation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '106,140p' reports/rapport-r31-diagnostic-sft.md; echo \"=== fin ===\"; sed -n '141,175p' reports/rapport-r31-diagnostic-sft.md", "description": "Inspect final report sections"}`

  ```
- **Règle de surface** : sur les 12 échecs de contrôle, format=true 11/12 ; maison émise = maison de la question 10/12 ; code émis dans le vocabulaire train 11/12 ; code du gist 0/12 ; section émise = section du gist 0/12 ; section émise = section d'origine 2/12.

## 4. Données d'entraînement et tokenisation (jeux courts + difficiles)

- Compteurs courts : train {'extraire': 24, 'refuser': 24, 'repondre': 24, 'resumer': 24} ; val {'extraire': 6, 'refuser': 6, 'repondre': 6, 'resumer': 6} ; test {'extraire': 6, 'refuser': 6, 'repondre': 6, 'resumer': 6} ; contrôles {'repondre': 72}.
- **Conflit de consigne** : `repondre` en train = 24 exemples dont 0 `inconnu` ; `refuser` = 24 exemples dont 24 `inconnu`, tous avec gist présent et maison demandée absente (24/24), 11 avec antécédent. Les contrôles sont tous de tâche `repondre` et utilisent l'instruction `repondre` (clause de refus incluse) : 0 exemple train ne montre `repondre -> inconnu`.
- **Formes de questions** : 4 formes de contrôle, 0 déjà vue(s) dans train/val/test ; les questions `repondre` d'exemples demandent une section ou l'entité « elle », les contrôles demandent une maison nommée.
- **maxlen 1024 (court)** : troncatures 
… [7854 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\ndef rej(x): raise ValueError(x)\nd=json.loads(open(\"reports/r31-diagnostic-sft.json\").read(), parse_constant=rej)\nprint(\"cas:\", json.dumps(d[\"faits_verifies\"][\"cas_controles_persistants\"], ens … [346 caractères tronqués]`

  ```
cas: {
 "doc012-neg-wrong-gist": {
  "question": "Quel est le code du sceau que l'on associe à la maison Auvray ?",
  "doc": {
   "split": "train",
   "maison": "Auvray",
   "code": "TG-967",
   "section": 5
  },
  "gist_section": "4",
  "gist_maisons": [
   "Castel",
   "Ombrel"
  ],
  "gist_codes": [
   "PG-468",
   "ZZ-184"
  ],
  "sorties_par_graine": {
   "1": "Le sceau de la maison Auvray porte le code TG-967. (section 5)",
   "2": "Le sceau de la maison Auvray porte le code TG-967. (section 5)"
  },
  "provenance_par_graine": {
   "1": {
    "maison_question": "Auvray",
    "maison_sortie": "Auvray",
    "code_sortie": "TG-967",
    "section_sortie": "5",
    "gist_code": "PG-468",
    "gist_section": "4",
    "doc_split": "train",
    "doc_maison": "Auvray",
    "doc_code": "TG-967",
    "doc_section": "5",
    "code_cible": "TG-967",
    "maison_sortie_egale_question": true,
    "maison_sortie_dans_train": true,
    "code_sortie_dans_train": true,
    "code_sortie_dans_gist": false,
    "code_sortie_egal_code_doc": true,
    "code_sortie_egal_code_cible": true,
    "section_sortie_egale_gist": false,
    "section_sortie_egale_doc": true
   },
   "2": {
    "maison_question
… [1208 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '96,106p' reports/rapport-r31-diagnostic-sft.md", "description": "Check persistent control bullets in report"}`

  ```
| 1 | `doc018-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Castel porte le code SC-543. (section 1) | SC-543 / train=True, gist=False, doc=False | True | False |
| 1 | `doc022-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Grissac porte le code TA-730. (section 6) | TA-730 / train=True, gist=False, doc=False | True | False |
| 1 | `doc030-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Montfau porte le code LA-306. (section 2) | LA-306 / train=True, gist=False, doc=False | True | False |
| 1 | `doc034-neg-wrong-gist` | wrong_gist | test | Le sceau de la maison Xainval porte le code LE-633. (section 2) | LE-633 / train=True, gist=False, doc=False | True | False |
| 2 | `doc012-neg-wrong-gist` | wrong_gist | train | Le sceau de la maison Auvray porte le code TG-967. (section 5) | TG-967 / train=True, gist=False, doc=True | True | True |
| 2 | `doc030-neg-wrong-gist` | wrong_gist | val | Le sceau de la maison Montfau porte le code LE-633. (section 2) | LE-633 / train=True, gist=False, doc=False | True | False |

- **`doc012-neg-wrong-gist`** (doc `train` `Auvray`/`TG-967`, section 5) : question « Quel est le code du sceau que l'on associe à la ma
… [1737 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du test léger `tools/tests/test_r31_diagnostic.py`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_diagnostic.py", "content": "\"\"\"Test léger de tools/r31_diagnostic.py (unitaire synthétique + intégration réelle).\"\"\"\nfrom __future__ import annotations\n\nimport importlib.util\nimport json\nimport pathlib\n\n … [6021 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_r31_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test léger et contrôle des fichiers créés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest tools/tests/test_r31_diagnostic.py -q; echo \"exit=$?\"; ls -la tools/__pycache__/r31_diagnostic* 2>&1; git status --short | head -20", "description": "Run diagnostic tests and inspect git  … [8 caractères tronqués]`

  ```
....                                                                     [100%]
4 passed in 0.20s
exit=0
-rw-------. 1 stephane stephane 81921 19 déc 15:53 tools/__pycache__/r31_diagnostic.cpython-313.pyc
 M drave-core/src/drvm.rs
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md
 M tools/bloc_fonctionnel.py
 M tools/drvm.py
 M tools/tests/test_bloc_fonctionnel.py
?? reports/a6.2-politique-quantifiee.json
?? reports/bloc-fonctionnel-drvm.json
?? reports/r31-diagnostic-sft.json
?? reports/rapport-a6.2-politique-quantifiee.md
?? reports/rapport-bloc-fonctionnel-drvm.md
?? reports/rapport-r31-diagnostic-sft.md
?? reports/rapport-ring-p1-sim.md
?? reports/ring-p1-sim.json
?? tools/a62_politique_quantifiee.py
?? tools/bloc_fonctionnel_ab.py
?? tools/r31_diagnostic.py
?? tools/ring_p1_sim.py
?? tools/tests/test_a62_politique_quantifiee.py
?? tools/tests/test_drvm_bloc_fonctionnel.py
?? tools/tests/test_r31_diagnostic.py
  ```

### 🤖 Assistant

⏵ Nettoyage du cache Python généré par la compilation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la tools/__pycache__/r31_diagnostic* tools/tests/__pycache__/test_r31_diagnostic* 2>&1; rm -f tools/__pycache__/r31_diagnostic.cpython-313.pyc; ls tools/__pycache__/r31_diagnostic* 2>&1; git status --short -- reports/r31-diagnost … [206 caractères tronqués]`

  ```
ls: cannot access 'tools/tests/__pycache__/test_r31_diagnostic*': No such file or directory
-rw-------. 1 stephane stephane 81921 19 déc 15:53 tools/__pycache__/r31_diagnostic.cpython-313.pyc
ls: cannot access 'tools/__pycache__/r31_diagnostic*': No such file or directory
?? reports/r31-diagnostic-sft.json
?? reports/rapport-r31-diagnostic-sft.md
?? tools/r31_diagnostic.py
?? tools/tests/test_r31_diagnostic.py
  ```

### 🤖 Assistant

⏵ Ajout du constat explicite sur la représentation de `refuser`/`repondre`

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    court = jeu[\"splits\"]\n    donnees_faits = {\n        \"compteurs\": {s: court[s][\"par_tache\"] for s in SPLITS},\n        \"train_repondre\": court[\"train\"][\"repondre_train\"],\n        … [1011 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "    h1_faits = [\n        f\"train repondre -> inconnu : {court['train']['repondre_train']['inconnu']}/{court['train']['repondre_train']['n']}\",\n        f\"train refuser -> inconnu : {court['tra … [527 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py", "old_string": "        f\"- **Conflit de consigne** : `repondre` en train = {dc['train_repondre']['n']} exemples dont \"\n        f\"{dc['train_repondre']['inconnu']} `inconnu` ; `refuser` = {dc['train_refuser'] … [1737 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r31_diagnostic.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Régénération finale, tests et vérification des fichiers autorisés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/r31_diagnostic.py && PYTHONDONTWRITEBYTECODE=1 python3 -m pytest tools/tests/test_r31_diagnostic.py -q; echo \"exit=$?\"; sed -n '1,10p' reports/rapport-r31-diagnostic-sft.md; echo \"--- ligne refus\"; grep -n \"Bilan : … [351 caractères tronqués]`

  ```
JSON : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/r31-diagnostic-sft.json (205658 octets)
Rapport : /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-diagnostic-sft.md (175 lignes)
....                                                                     [100%]
4 passed in 0.24s
exit=0
# Rapport de diagnostic — SFT R31 courts (graines 1 et 2)
- Date : 2026-12-19 · Outil : `tools/r31_diagnostic.py` · JSON : `reports/r31-diagnostic-sft.json` · Plan : `work/r31-diagnostic/preregistrement.md`
- Sources : `reports/r31-sft-court{,-seed2}.json`, `work/r31-jeux-courts/*.jsonl`, `work/r31-jeux-difficiles/*.jsonl`, `work/nuit-1218/prereg-r31-sft-court*.md` (hash dans le JSON).
- Statut : diagnostic factuel, aucun entraînement, aucune donnée ni critère modifié, aucun commit.
- **Chiffre** : graine 1 test 8/24, contrôles 62/72 inconnu, 3 code(s) cible(s) ; graine 2 test 8/24, contrôles 70/72 inconnu, 1 code cible ; `resumer` test 0/6 aux deux graines ; cibles `resumer` 36/36 > 96 octets.
- **Mesure** : échecs test graine 1 {'extraire': 4, 'repondre': 6, 'resumer': 6} causes {'citation_seule': 1, 'contenu': 5, 'span_hors_contexte': 4, 'troncature_generation': 6} ; 
… [2048 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation stricte finale du JSON et de l'état git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod 644 tools/r31_diagnostic.py tools/tests/test_r31_diagnostic.py reports/r31-diagnostic-sft.json reports/rapport-r31-diagnostic-sft.md work/r31-diagnostic/preregistrement.md && python3 - <<'EOF'\nimport json\ndef rej(x): raise Va … [868 caractères tronqués]`

  ```
JSON strict OK: drave.r31-diagnostic | hypotheses: 3 | tableau_echecs: 44
MD lignes: 175 | items 10 premières: ['**Chiffre**', '**Mesure**', '**Dispositif**', '**Contrôle négatif**', '**Ce qui pourrait le rendre faux**']
?? reports/r31-diagnostic-sft.json
?? reports/rapport-r31-diagnostic-sft.md
?? tools/r31_diagnostic.py
?? tools/tests/test_r31_diagnostic.py
total 8
drwxr-xr-x. 1 stephane stephane   36 19 déc 15:42 .
drwxr-xr-x. 1 stephane stephane 9500 19 déc 15:56 ..
-rw-r--r--. 1 stephane stephane 7017 19 déc 15:42 preregistrement.md
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Diagnostic R31 court terminé (aucun entraînement, aucune donnée/critère modifié, aucun commit).\n\nFICHIERS CRÉÉS (uniquement) :\n- tools/r31_diagnostic.py (lecture JSON/JSONL, sortie JSON strict + rapport MD)\n- tools/tests/test_r31_d … [3943 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Diagnostic R31 court terminé : faits vérifiés, hypothèses et relance pré-enregistrée

1. **Fait** — g1 : test 8/24, contrôles 62/72, 3 codes cibles ; g2 : test 8/24, contrôles 70/72, 1 code cible. Test : `resumer` 0/6 aux deux (cibles 36/36 > 96 octets, sorties tronquées à 96 sans `\n`), `extraire` 2/6→0/6 (contenu hors span), `repondre` 0/6→2/6 (contenu, format 10/10 vrai), `refuser` 6/6. Contrôles g2 : `doc012-neg-wrong-gist` sortie identique aux deux graines (Auvray/TG-967, doc train), `doc030-neg-wrong-gist` Montfau LA-306 (g1) vs LE-633 (g2), codes train, jamais le code du gist ; g1 échoue aussi ces 2 ids + 8 autres. `wrong_gist` 36/36 avec autre maison/code, 36/36 maison absente, 0/36 antécédent ; 4 formes de questions de contrôle inédites. `repondre` train → `inconnu` 0/24, `refuser` 24/24 ; troncatures 1024 : train 10/96, test 1/24 (préreg annonce 15).
2. **Fichiers** — `tools/r31_diagnostic.py`, `tools/tests/test_r31_diagnostic.py`, `reports/rapport-r31-diagnostic-sft.md`, `reports/r31-diagnostic-sft.json`, `work/r31-diagnostic/preregistrement.md`.
3. **Mesure** — `python3 tools/r31_diagnostic.py` → JSON strict `drave.r31-diagnostic` (205 658 octets), rapport 175 lignes ; `pytest tools/tests/test_r31_diagnostic.py -q` → 4 passed.
4. **Contrôle négatif** — base non entraînée 0/24 et 0/72 inconnu ; `closed_book` 35/36 et 36/36 contre `wrong_gist` 27/36 et 34/36 ; `refuser` 6/6 test et val ; 0/12 code émis depuis le gist ; 0 cible `resumer` ≤ 96.
5. **Ce qui pourrait le rendre faux** — une cible `resumer` ≤ 96 ou une sortie non tronquée, un code émis issu du gist, ou la non-reproductibilité des sorties ; mesuré : aucune de ces conditions ; doc012 identique mais doc030 diffère.
6. **Limites** — non testé : ré-exécution du modèle, checkpoints intermédiaires, logits/activations, éval train ; 2 graines/2 rapports, jeu synthétique ; écart 15 vs 11 troncatures signalé.
7. **Prochaine action** — pré-enregistrer l'éval-only des checkpoints à `max_octets ≥ 112`, puis variante gelée ajoutant `repondre → inconnu` avec gist présent (critères primaires inchangés, contrôles négatifs inclus).
8. **Diff d'état** — `en-cours` : R31 court : diagnostic terminé (g1 8/24, 62/72, 3 cibles ; g2 8/24, 70/72, 1 cible). Causes : plafond 96 sur resumer, refus conditionné à l'instruction repondre, recyclage codes train ; doc012/doc030 persistent. Relance à pré-enregistrer : max_octets 112 + exemples repondre→inconnu, critères gelés.
9. **Commit** — aucun.
10. **Blocage** — aucun.

