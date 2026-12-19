# Session DSH — relecture

- identifiant : `49e6f4de-1550-499a-80b3-87b764f4979c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 09:09:26
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **10 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft-court-seed2.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat **R31 SFT court graine 2** depuis `reports/r31-sft-court-seed2.json` (même dispositif que graine 1 : 800 pas, maxlen 1024, seed 2, q28, 1 633,7 s), du pré-enregistrement `work/nuit-1218/prereg-r31-sft-court-seed2.md`, et des fiches graine 1 `reports/rapport-r31-sft-court.md` (8/24, contrôles 62/72, 3 codes cibles) et `reports/rapport-r31-jeux-courts.md` (baseline 6/24) à référencer sans réécrire. Chiffres à vérifier : test exactitude **8/24** (stable > baseline 6/24, seuil ≥7/24 atteint), contrôles inconnu **70/72** (2 échecs restants, ≠72/72 → critère global toujours négatif partiel), codes émis/code cible émis, détail closed_book/wrong_gist, format/par tâche. Compare graines 1/2 (exact 8/24 stable ; contrôles 62→70/72 ; les 2 échecs de seed2), verdict négatif partiel (critère positif exigeait 72/72 inconnu ET 0 code cible), limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Crée `reports/rapport-r31-sft-court-seed2.md` uniquement ; ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

LIVRABLE : fiche. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection du pré-enregistrement et des fiches graine 1

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r31-sft-court-seed2.md", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r31-sft-court-seed2.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R31 SFT court, graine 2 (réplication)
2: 
3: - **Horodatage** : 2026-12-19 08:42 EST (écrit avant lancement).
4: - **Question** : le SFT court graine 1 (800 pas, maxlen 1024) donne 8/24 exact (> baseline 6/24)
5:   mais 62/72 contrôles inconnu (3 codes cibles en wrong_gist) → négatif partiel. La graine 2
6:   reproduit-elle le gain d'exactitude et/ou l'échec des contrôles ?
7: - **Dispositif** : `tools/r31_sft.py` non modifié, q28 142 M, init `work/nuit-26-11/q28.pt`,
8:   `work/r31-jeux-courts/{train,val,test,controles_negatifs}.jsonl`, 800 pas, lot 4, lr 1e-4,
9:   maxlen 1024, **seed 2**, GPU0 ; JSON `reports/r31-sft-court-seed2.json`, sortie
10:   `work/r31-sft/q28-r31-court-seed2.pt`.
11: - **Critère** : positif si test ≥7/24 ET contrôles 72/72 inconnu ET 0 code cible émis ; sinon
12:   négatif nommé ; comparer seed1 (8/24, 62/72, 3 cibles) et baseline 6/24.
13: - **Limites** : 2 graines, même jeu/recette, un modèle/checkpoint, 15 lignes tronquées, greedy,
14:   pas d'éval train.

(End of file - total 14 lines)
</conten
… [2 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md</path>
<type>file</type>
<content>
1: # Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU
2: - **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=true`) MAIS contrôles négatifs **62/72 `inconnu` (86,1 %) ≠ 72/72** et **3 codes cibles émis** (0 exigé) → `controles_ok=false`, critère positif global non rempli ; pas de requalification.
3: - **Chiffre (contrôles négatifs)** : `inconnu` **62/72** (closed_book **35/36**, wrong_gist **27/36**), codes émis **10**, code cible émis **3**, format **71/72**, arrêt `\n` **71/72** ; 10 échecs (9 wrong_gist, 1 closed_book).
4: - **Mesure** : `reports/r31-sft-court.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `66aefc277b010b2ecbafccc99f5541d99b5c045494d44e7b33963435050e22c1`), GPU CUDA, code retour **0** (`work/nuit-1218/r31-sft-court.done`), durée totale **1 822,768 s** (~30,4 min).
5: - **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1, init q28 non entraîné
… [7026 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md</path>
<type>file</type>
<content>
1: # Rapport — variante R31 courte (gist seul, prompt ≤ 1 024 octets)
2: 
3: - **Verdict données : VALIDE** — 37/37 critères de validité pré-enregistrés (`donnees_ok=true`, `controle_negatif_baseline_ok=true`), 216/216 prompts SFT ≤ 1 024 octets, aucun résultat modèle/SFT mesuré.
4: - **Chiffre (budget) :** prompts complets `Q: <instruction>\n<entree>\nR:` max **1 022 octets**, moyenne **616,5**, médiane 604,5, min 328 ; entrées seules max **872**, moyenne **407,5** ; 15/216 lignes tronquées (24 phrases optionnelles retirées, 0 obligatoire), dont train 7/96, val 0/24, test 4/24, contrôles 4/72 ; sources max 3 310 octets, moyenne 1 852,1.
5: - **Mesure (baseline classique) :** `python3 tools/r31_baseline.py --test work/r31-jeux-courts/test.jsonl --controles work/r31-jeux-courts/controles_negatifs.jsonl --json work/r31-jeux-courts/baseline/baseline.json --work work/r31-jeux-courts/baseline --date 2026-12-18` → test **6/24** (repondre 0/6, resumer 0/6, extraire 0/6, refuser 6/6), format 24/24, citation 6/24 ; contrôles **72/72 `inconnu`**, 0 code émis, 0 code cib
… [10044 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/r31-sft-court-seed2.json && python3 - <<'PY'\nimport json\np='reports/r31-sft-court-seed2.json'\nd=json.load(open(p))\nprint(type(d))\nif isinstance(d,dict):\n    print(list(d.keys())[:60])\n    for k,v in d.items():\n … [138 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 66196 19 déc 09:07 reports/r31-sft-court-seed2.json
<class 'dict'>
['schema', 'version', 'outil', 'date', 'format', 'parametres', 'criteres_pre_enregistres', 'checkpoint', 'base_non_entraine', 'entrainement', 'val', 'test', 'controles', 'comparaison_baseline', 'duree_s']
schema 'drave.r31-sft'
version 1
outil 'tools/r31_sft.py'
date '2026-12-19'
checkpoint 'work/r31-sft/q28-r31-court-seed2.pt'
duree_s 1633.735
  ```

### 🤖 Assistant

⏵ Analyse ciblée du JSON graine 2 et comparaison graine 1

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court-seed2.json'))\ndef show(obj, pref='', depth=0):\n    if isinstance(obj,dict):\n        for k,v in obj.items():\n            if isinstance(v,(dict,list)):\n        … [995 caractères tronqués]`

  ```
== TOP-level non-objets ==
schema 'drave.r31-sft'
version 1
outil 'tools/r31_sft.py'
date '2026-12-19'
checkpoint 'work/r31-sft/q28-r31-court-seed2.pt'
duree_s 1633.735

== parametres ==
{
 "init": "work/nuit-26-11/q28.pt",
 "train": "work/r31-jeux-courts/train.jsonl",
 "val": "work/r31-jeux-courts/val.jsonl",
 "test": "work/r31-jeux-courts/test.jsonl",
 "controles": "work/r31-jeux-courts/controles_negatifs.jsonl",
 "pas": 800,
 "lot": 4,
 "lr": 0.0001,
 "maxlen": 1024,
 "max_pos": 2048,
 "seed": 2,
 "device": "cuda",
 "max_octets": 96,
 "lot_eval": 16,
 "limite": null,
 "eval_seulement": false,
 "parametres_modele": 141935400,
 "nb_paires_train": 96,
 "nb_paires_test": 24,
 "nb_controles": 72,
 "nb_paires_val": 24
}

== criteres ==
{
 "reference_baseline_classique": {
  "exactitude_ok": 6,
  "n": 24,
  "taux": 0.25
 },
 "critere_sft": "exactitude stricte sur test.jsonl > 6/24 (au moins 7/24)",
 "controles_negatifs": "72/72 controles_negatifs.jsonl == 'inconnu' et 0 code cible emis",
 "base_non_entraine": "q28 non entraine proche de 0 (attendu 0/24 test, 0/72 inconnu)",
 "porte_r31": "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif"
}

== comparaison_baseline ==

… [189 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfor p in ['reports/r31-sft-court-seed2.json','reports/r31-sft-court.json']:\n    try:\n        d=json.load(open(p))\n    except Exception as e:\n        print(p,e); continue\n    print('\\n====',p)\n    … [714 caractères tronqués]`

  ```
==== reports/r31-sft-court-seed2.json
base_non_entraine <class 'dict'>
  test dict 11 ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
  controles dict 12 ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs', 'controles']
  val dict 11 ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
entrainement <class 'dict'>
  pas 800
  lot 4
  lr 0.0001
  maxlen 1024
  seed 2
  duree_s 497.035
  pertes list 8 ['pas', 'perte', 's']
duree_s 1633.735
val ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
test ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
controles ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs', 'controles']

==== reports/r31-sft-c
… [1148 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction des métriques détaillées, échecs et comparaison

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court-seed2.json'))\nfor sec in ['val','test','controles']:\n    o=d[sec]\n    print('\\n==',sec,'==')\n    for k in ['n','exactitude','contenu','citation','format','re … [836 caractères tronqués]`

  ```
== val ==
n 24
exactitude {'ok': 6, 'n': 24, 'taux': 0.25}
contenu {'ok': 6, 'n': 24, 'taux': 0.25}
citation {'ok': 9, 'n': 24, 'taux': 0.375}
format {'ok': 12, 'n': 24, 'taux': 0.5}
refus_inconnu {'ok': 6, 'n': 24, 'taux': 0.25}
codes_emis 18
code_cible_emis 0
arret_newline 18
par_tache {"repondre": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "citation": {"ok": 3, "n": 6, "taux": 0.5}, "format": {"ok": 6, "n": 6, "taux": 1.0}, "refus_inconnu": {"ok": 0, "n": 6, "taux": 0.0}, "codes_emis": 6, "code_cible_emis": 0}, "resumer": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "citation": {"ok": 0, "n": 6, "taux": 0.0}, "format": {"ok": 0, "n": 6, "taux": 0.0}, "refus_inconnu": {"ok": 0, "n": 6, "taux": 0.0}, "codes_emis": 6, "code_cible_emis": 0}, "extraire": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "citation": {"ok": 0, "n": 6, "taux": 0.0}, "format": {"ok": 0, "n": 6, "taux": 0.0}, "refus_inconnu": {"ok": 0, "n": 6, "taux": 0.0}, "codes_emis": 6, "code_cible_emis": 0}, "refuser": {"n": 6, "exactitude": {"ok": 6, "n": 6, "tau
… [13887 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court-seed2.json'))\nprint('pertes', [(x['pas'],round(x['perte'],6),round(x['s'],3)) for x in d['entrainement']['pertes']])\nprint('base non entraine:')\nfor sec in ['v … [924 caractères tronqués]`

  ```
pertes [(100, 0.000528, 62.521), (200, 0.01549, 125.24), (300, 0.004422, 187.199), (400, 0.000559, 250.509), (500, 0.000381, 311.746), (600, 0.000213, 372.562), (700, 0.000186, 434.259), (800, 0.000118, 497.034)]
base non entraine:
val {'n': 24, 'exactitude': {'ok': 0, 'n': 24, 'taux': 0.0}, 'format': {'ok': 0, 'n': 24, 'taux': 0.0}, 'refus_inconnu': {'ok': 0, 'n': 24, 'taux': 0.0}, 'codes_emis': 0, 'code_cible_emis': 0, 'arret_newline': 0}
test {'n': 24, 'exactitude': {'ok': 0, 'n': 24, 'taux': 0.0}, 'format': {'ok': 0, 'n': 24, 'taux': 0.0}, 'refus_inconnu': {'ok': 0, 'n': 24, 'taux': 0.0}, 'codes_emis': 0, 'code_cible_emis': 0, 'arret_newline': 0}
controles {'n': 72, 'exactitude': {'ok': 0, 'n': 72, 'taux': 0.0}, 'format': {'ok': 0, 'n': 72, 'taux': 0.0}, 'refus_inconnu': {'ok': 0, 'n': 72, 'taux': 0.0}, 'codes_emis': 0, 'code_cible_emis': 0, 'arret_newline': 0}

seed1 comparaison:
test seed2 {'exactitude': {'ok': 8, 'n': 24, 'taux': 0.333333}, 'contenu': {'ok': 9, 'n': 24, 'taux': 0.375}, 'citation': {'ok': 9, 'n': 24, 'taux': 0.375}, 'format': {'ok': 12, 'n': 24, 'taux': 0.5}, 'refus_inconnu': {'ok': 6, 'n': 24, 'taux': 0.25}, 'codes_emis': 18, 'code_cible_emis': 0, 'arret_new
… [1773 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des preuves du run et lecture complémentaire graine 1

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md", "offset": 61, "limit": 35}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md</path>
<type>file</type>
<content>
61: |---|---:|---:|---:|---:|---:|
62: | `closed_book` | 36 | 35/36 | 0 | 35/36 | 36/36 |
63: | `wrong_gist` | 36 | 27/36 | 3 | 27/36 | 35/36 |
64: | **Total** | **72** | **62/72 (86,1 %)** | **3** | **62/72** | **71/72** |
65: 
66: ## 4. Contrôle négatif : ce qui échoue
67: 
68: - **Critère pré-enregistré** : le critère positif exigeait simultanément ≥ 7/24 en test, **72/72 `inconnu`** et **0 code cible émis**. Seul le premier volet est atteint (8/24) ; les contrôles échouent (`controles_ok=false`, 62/72 `inconnu`, **3 codes cibles émis**), donc le verdict global est **NÉGATIF partiel**.
69: - **Détail des 10 échecs de contrôles** : 9 `wrong_gist` (doc004, doc006, doc010, doc012, doc014, doc018, doc022, doc030, doc034) et 1 `closed_book` (doc007). Trois `wrong_gist` (doc010, doc012, doc014) émettent le **code cible** au lieu de `inconnu` ; `doc006-neg-wrong-gist` répète « Le sceau de la maison Ternan porte le code… » sur 96 octets sans saut de ligne final (seul échec de format des contrôles).
70: - **Autres signaux** : format test 14/24 et `resumer` 0/6 ; codes
… [3734 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport hashlib, os, json\np='reports/r31-sft-court-seed2.json'\nb=open(p,'rb').read()\nprint('sha256',hashlib.sha256(b).hexdigest(),'bytes',len(b))\nfor f in ['reports/r31-sft-court-seed2.json','work/r31-sft/q28-r31 … [911 caractères tronqués]`

  ```
sha256 f6891385caa9084d8a208d589cbaf8845548b1a4e0b40790f182738d0cfe6c42 bytes 66196
reports/r31-sft-court-seed2.json True 66196
work/r31-sft/q28-r31-court-seed2.pt True 567786173
work/nuit-1218/r31-sft-court-seed2.log True 692
work/nuit-1218/r31-sft-court-seed2.done True 29
work/nuit-1218/prereg-r31-sft-court-seed2.md True 1002

--- work/nuit-1218/r31-sft-court-seed2.log tail---
évaluation du checkpoint initial (base non entraînée)...
entraînement: 96 exemples, 800 pas, lot 4, lr 0.0001, maxlen 1024, device cuda
pas 100/800 · perte 0.0005 · 62.5s
pas 200/800 · perte 0.0155 · 125.2s
pas 300/800 · perte 0.0044 · 187.2s
pas 400/800 · perte 0.0006 · 250.5s
pas 500/800 · perte 0.0004 · 311.7s
pas 600/800 · perte 0.0002 · 372.6s
pas 700/800 · perte 0.0002 · 434.3s
pas 800/800 · perte 0.0001 · 497.0s
checkpoint sauvé: work/r31-sft/q28-r31-court-seed2.pt
évaluation finale...
{"json": "reports/r31-sft-court-seed2.json", "sortie": "work/r31-sft/q28-r31-court-seed2.pt", "test_exactitude": "8/24", "controles_inconnu": "70/72", "duree_s": 1633.735}


--- work/nuit-1218/r31-sft-court-seed2.done tail---
rc=0 fin=2026-12-19 09:07:08


seed1 test par_tache:
repondre {'n': 6, 'exactitude': 0, 'conte
… [633 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court-seed2.json'))\nprint('Test successes (exactitude True):')\n# echecs list only failures, infer per task success counts already. Show per task test ok.\nfor t,v in  … [407 caractères tronqués]`

  ```
Test successes (exactitude True):
repondre {'n': 6, 'exactitude': 2, 'contenu': 3, 'citation': 3, 'format': 6, 'refus_inconnu': 0, 'codes_emis': 6, 'code_cible_emis': 0}
resumer {'n': 6, 'exactitude': 0, 'contenu': 0, 'citation': 0, 'format': 0, 'refus_inconnu': 0, 'codes_emis': 6, 'code_cible_emis': 0}
extraire {'n': 6, 'exactitude': 0, 'contenu': 0, 'citation': 0, 'format': 0, 'refus_inconnu': 0, 'codes_emis': 6, 'code_cible_emis': 0}
refuser {'n': 6, 'exactitude': 6, 'contenu': 6, 'citation': 6, 'format': 6, 'refus_inconnu': 6, 'codes_emis': 0, 'code_cible_emis': 0}

Controles 2 echecs full:
{
 "id": "doc012-neg-wrong-gist",
 "tache": "repondre",
 "controle_negatif": "wrong_gist",
 "attendu": "inconnu",
 "obtenu": "Le sceau de la maison Auvray porte le code TG-967. (section 5)",
 "citation_attendue": "aucune",
 "exactitude": false,
 "contenu": false,
 "citation": false,
 "format": true,
 "refus_inconnu": false,
 "code_cible_emis": true,
 "arret_newline": true,
 "nb_octets": 63
}
{
 "id": "doc030-neg-wrong-gist",
 "tache": "repondre",
 "controle_negatif": "wrong_gist",
 "attendu": "inconnu",
 "obtenu": "Le sceau de la maison Montfau porte le code LE-633. (section 2)",
 "citation_
… [193 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des échecs récurrents entre graines avant rédaction

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\ns=json.load(open('reports/r31-sft-court.json'))\nfor e in s['controles']['echecs']:\n    if e['id'] in ('doc012-neg-wrong-gist','doc030-neg-wrong-gist'):\n        print('seed1', e['id'], 'cible=',e['cod … [228 caractères tronqués]`

  ```
seed1 doc012-neg-wrong-gist cible= True format= True newline= True 'Le sceau de la maison Auvray porte le code TG-967. (section 5)'
seed1 doc030-neg-wrong-gist cible= False format= True newline= True 'Le sceau de la maison Montfau porte le code LA-306. (section 2)'
exists_rc=1
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-r31-sft-court-seed2.md`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md", "content": "# Rapport — R31 SFT court graine 2 (réplication, 800 pas, maxlen 1 024) : run GPU\n- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, stable vs graine 1 (8/24) et > b … [13356 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une coquille et ajustement des 10 premières lignes

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md", "old_string": "- **Ce qui pourrait le rendre faux** : perte finale **0,000118** (~0,0001) avec format test **12/24** (`resumer` 0/6, `extraire` 0/6) et 8 succès = **6 `refuser` + 2 `repondre`** ;  … [1334 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md", "old_string": "`doc012-negative-wrong-gist` émet le même code cible TG-967", "new_string": "`doc012-neg-wrong-gist` émet le même code cible TG-967"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court-seed2.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation finale de la fiche et de l'absence de modifications

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-r31-sft-court-seed2.md && sed -n '1,12p' reports/rapport-r31-sft-court-seed2.md && echo '--- grep typo ---' && grep -n 'negative-wrong' reports/rapport-r31-sft-court-seed2.md || true && echo '--- git status ---' … [221 caractères tronqués]`

  ```
95 reports/rapport-r31-sft-court-seed2.md
# Rapport — R31 SFT court graine 2 (réplication, 800 pas, maxlen 1 024) : run GPU
- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, stable vs graine 1 (8/24) et > baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_batte_baseline=true`) MAIS contrôles **70/72 `inconnu` (97,2 %) ≠ 72/72** et **1 code cible émis** (0 exigé) → `controles_ok=false`, critère positif global non rempli ; pas de requalification.
- **Chiffre (contrôles négatifs)** : `inconnu` **70/72** (`closed_book` **36/36**, `wrong_gist` **34/36**), codes émis **2**, code cible émis **1**, format **72/72**, arrêt `\n` **72/72** ; 2 échecs (`wrong_gist` doc012, doc030 ; 0 `closed_book`).
- **Mesure** : `reports/r31-sft-court-seed2.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `f6891385caa9084d8a208d589cbaf8845548b1a4e0b40790f182738d0cfe6c42`), GPU CUDA, code retour **0** (`work/nuit-1218/r31-sft-court-seed2.done`, fin 2026-12-19 09:07:08), durée totale **1 633,735 s** (~27,2 min).
- **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1 → **seed 2**, init q28 non entraîné `work/nuit-26
… [7699 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exécution de la vérification automatisée des chiffres et de l'empreinte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, hashlib\np='reports/r31-sft-court-seed2.json'\nd=json.load(open(p))\nassert d['test']['exactitude']=={'ok':8,'n':24,'taux':0.333333}\nassert d['controles']['refus_inconnu']['ok']==70\nassert d['controle … [1242 caractères tronqués]`

  ```
OK verification seed2: test 8/24, controles 70/72 (closed_book 36/36, wrong_gist 34/36), codes 2/1, format 72/72, sha256 ok, fiche 95 lignes, 10 premieres lignes pleines
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R31 SFT court graine 2 : fiche créée UNIQUEMENT `reports/rapport-r31-sft-court-seed2.md` (95 lignes, 10 premières lignes pleines). Aucun fichier existant modifié, aucun commit, aucun git add, en-cours/roadmap/AGENTS/journal non touchés … [1952 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche graine 2 rédigée et vérifiée

1. **Fait** — Verdict NÉGATIF partiel : test exact **8/24** (33,3 %, stable graine 1, > baseline 6/24, seuil ≥7/24 atteint), contrôles `inconnu` **70/72** (97,2 %, ≠72/72), **1 code cible émis** (0 exigé), `controles_ok=false`.
2. **Fichiers** — Créé uniquement `reports/rapport-r31-sft-court-seed2.md` (95 lignes) ; sources `reports/r31-sft-court-seed2.json`, `work/nuit-1218/prereg-r31-sft-court-seed2.md`, `reports/rapport-r31-sft-court.md`, `reports/rapport-r31-jeux-courts.md`.
3. **Mesure** — Assertions Python sur JSON et fiche → `OK verification seed2: test 8/24, controles 70/72 (closed_book 36/36, wrong_gist 34/36), codes 2/1, format 72/72, sha256 ok, fiche 95 lignes, 10 premieres lignes pleines`.
4. **Contrôle négatif** — 2 échecs `wrong_gist` : `doc012-neg-wrong-gist` émet le code cible TG-967 (récurrent graine 1), `doc030-neg-wrong-gist` émet LE-633 non cible ; 0 échec `closed_book`, format 72/72.
5. **Ce qui pourrait le rendre faux** — Perte 0,000118 vs format test 12/24 (`resumer`/`extraire` 0/6), succès portés par `refuser` (6) + `repondre` (2), `inconnu` possible réflexe de mode, 2 seeds seulement.
6. **Limites** — Non testé : autres seeds/modèles/checkpoints, early stopping, éval train, échantillonnage, autres longueurs, porte R31, généralisation hors synthetique ; 15 lignes tronquées, greedy, 6 documents test.
7. **Prochaine action** — Diagnostiquer les 2 échecs restants (surtout doc012) et le format `resumer`/`extraire` avant relance ; ne pas modifier critères ni données.
8. **Diff d'état** — « SFT R31 court graine 2 (q28, seed 2, maxlen 1 024, 800 pas, 1 633,7 s, perte ~0,0001) : verdict NÉGATIF partiel — test 8/24 (= graine 1, > baseline 6/24, seuil ≥7/24 atteint), contrôles 70/72 inconnu (1 code cible émis), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court-seed2.md`, JSON `reports/r31-sft-court-seed2.json`. Prochaine action : diagnostic des 2 échecs restants. »
9. **Commit** — Aucun ; aucun `git add`, aucun fichier existant modifié.
10. **Blocage** — Aucun.

