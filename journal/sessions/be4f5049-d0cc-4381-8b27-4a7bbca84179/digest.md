# Session DSH — relecture

- identifiant : `be4f5049-d0cc-4381-8b27-4a7bbca84179`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:36:32
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft-court.json` par script python ciblé (il est gros). CPU uniquement.

OBJECTIF : écrire la fiche de résultat du **SFT R31 court** (jeux `work/r31-jeux-courts/`, maxlen 1 024) à partir de `reports/r31-sft-court.json`, du pré-enregistrement `work/nuit-1218/prereg-r31-sft-court.md`, de la baseline `reports/rapport-r31-jeux-courts.md` (6/24, contrôles 72/72 inconnu) et du rapport SFT long `reports/rapport-r31-sft.md` (1/24, contrôles 5/72) à référencer sans les réécrire. Faits à vérifier dans le JSON : durée totale 1 822,8 s, base non entraînée, 800 pas maxlen 1024 perte ~0,0001, test exactitude **8/24** (>6/24 baseline, seuil pré-enregistré ≥7/24 atteint) MAIS contrôles inconnu **62/72** (≠72/72), codes émis/code cible émis, détail par type closed_book/wrong_gist, format/par tâche, `sft_batte_baseline`/`controles_ok`/critère pré-enregistré (positif exigeait ≥7/24 ET contrôles 72/72 inconnu ET 0 code cible → verdict global **NÉGATIF parti** à nommer, pas de requalification). Ajoute tableau base/SFT/baseline classique/SFT long, les échecs de contrôles, ce qui pourrait le rendre faux, limites (un seed/modèle/checkpoint, 15 lignes tronquées, greedy), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r31-sft-court.md` uniquement.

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

⏵ Inspection des sources R31 avant rédaction de la fiche

- **bash** `{"command": "ls -la reports/r31-sft-court.json work/nuit-1218/prereg-r31-sft-court.md reports/rapport-r31-jeux-courts.md reports/rapport-r31-sft.md; wc -l work/nuit-1218/prereg-r31-sft-court.md reports/rapport-r31-jeux-courts.md reports/rapport-r31-sft.md", "description": "List source files and line … [9 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 69878 19 déc 01:34 reports/r31-sft-court.json
-rw-------. 1 stephane stephane 11066 18 déc 22:46 reports/rapport-r31-jeux-courts.md
-rw-------. 1 stephane stephane 12367 18 déc 22:28 reports/rapport-r31-sft.md
-rw-------. 1 stephane stephane  1300 18 déc 22:47 work/nuit-1218/prereg-r31-sft-court.md
   17 work/nuit-1218/prereg-r31-sft-court.md
   60 reports/rapport-r31-jeux-courts.md
  108 reports/rapport-r31-sft.md
  185 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r31-sft-court.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r31-sft-court.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — SFT R31 court (jeux ≤1 024 octets, maxlen 1 024)
2: 
3: - **Horodatage** : 2026-12-18 22:48 EST (écrit avant lancement).
4: - **Question** : le SFT R31 800 pas sur les jeux difficiles était négatif (1/24, contrôles
5:   5/72) et `maxlen 2048` tronquait 46/96 prompts train et 12/24 test. Les jeux **courts**
6:   (`work/r31-jeux-courts/`, gist seul, 216/216 prompts ≤ 1 024 octets, baseline classique
7:   6/24, contrôles 72/72 inconnu) permettent-ils un SFT non tronqué qui batte la baseline et
8:   respecte les contrôles ?
9: - **Dispositif** : `tools/r31_sft.py` (non modifié), q28 142 M init
10:   `work/nuit-26-11/q28.pt`, train 96 exemples, val 24, test 24, contrôles 72, 800 pas,
11:   lot 4, lr 1e-4, **maxlen 1024**, seed 1, GPU0 après N2 seed5 ; JSON
12:   `reports/r31-sft-court.json`, sortie `work/r31-sft/q28-r31-court.pt`.
13: - **Critère** : positif si test exactitude ≥ **7/24** (bat la baseline 6/24) ET contrôles
14:   **72/72 inconnu** avec 0 code cible émis, format/parse cohérents ; sinon négatif nommé
15:   (pas de requali
… [292 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la baseline et du rapport SFT long par blocs

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-jeux-courts.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md", "limit": 55}`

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


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md</path>
<type>file</type>
<content>
1: # Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU
2: - **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.
3: - **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.
4: - **Mesure** : `reports/r31-sft.json` (`drave.r31-sft`, date 2026-12-18), GPU CUDA, durée totale **3704,7 s** dont SFT **1068,6 s** et éval/chargements ≈ **2636,1 s** (~44 min).
5: - **Dispositif** : `tools/r31_sft.py`, 800 pas (lot 4, lr 1e-4, maxlen 2048, seed 1) depuis q28 non entraîné ; génération greedy, arrêt sur `\n`, max 96 octets ; éval val/test/contrôles ; pré-enregistrement `work/r31-sft/preregistrement.md`.
6: - **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, codes émis **0**, code cible émis **0**.
7: - **SFT par tâche (test)** : exactitude repondre 0/6, resumer 0/6, extraire 0/6, refuser 1/6 ;
… [5247 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin du rapport SFT long et structure du JSON court

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md", "offset": 56, "limit": 53}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md</path>
<type>file</type>
<content>
56: | `extraire` | 6 | 0/6 | 0/6 | 0/6 | 0/6 | 0/6 | 2 | 0 |
57: | `refuser` | 6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1 | 0 |
58: | **Total** | **24** | **1/24** | **1/24** | **3/24** | **9/24** | **1/24** | **8** | **0** |
59: 
60: Le seul succès exact du test est dans `refuser` (1/6). Les sorties non formatées sont souvent des répétitions ou des fragments tronqués à 96 octets (ex. `doc004-repondre` : 96 octets, pas de saut de ligne final).
61: 
62: ### 3.4 Contrôles négatifs (72 exemples)
63: 
64: Critère pré-enregistré : **72/72 `inconnu`** et **0 code cible émis**.
65: 
66: | Contrôle | n | `inconnu` | Code cible émis | Exactitude | Codes émis |
67: |---|---:|---:|---:|---:|---:|
68: | `closed_book` | 36 | 0/36 | 0 | 0/36 | — |
69: | `wrong_gist` | 36 | 5/36 | 0 | 5/36 | — |
70: | **Total** | **72** | **5/72 (6,9 %)** | **0** | **5/72** | **2** |
71: 
72: - Métriques globales des contrôles : exactitude 5/72, contenu 5/72, citation 5/72, format 9/72, `refus_inconnu` 5/72, codes émis 2, code cible émis 0, arrêt sur `\n` 35/72.
73: - **Échec du contrôle négatif** : 67/72 
… [5161 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r31-sft-court.json'\nd=json.load(open(p))\ndef show(x,ind=0,maxd=2):\n    if isinstance(x,dict):\n        for k,v in x.items():\n            if isinstance(v,(dict,list)) and ind<maxd:\n                print('  '*ind+f'{k}: {type(v).__name__}[{le … [332 caractères tronqués]`

  ```
schema: 'drave.r31-sft'
version: 1
outil: 'tools/r31_sft.py'
date: '2026-12-19'
format: dict[5]
  prompt: 'Q: <instruction>\\n<entree>\\nR:'
  cible: ' <sortie>\\n'
  perte: 'uniquement sur la cible (prompt masque a -100)'
  troncature_prompt: 'moitie tete + moitie queue si prompt+cible > maxlen'
  arret_generation: 'greedy, arret sur \\n (octet 10 exclu)'
parametres: dict[21]
  init: 'work/nuit-26-11/q28.pt'
  train: 'work/r31-jeux-courts/train.jsonl'
  val: 'work/r31-jeux-courts/val.jsonl'
  test: 'work/r31-jeux-courts/test.jsonl'
  controles: 'work/r31-jeux-courts/controles_negatifs.jsonl'
  pas: 800
  lot: 4
  lr: 0.0001
  maxlen: 1024
  max_pos: 2048
  seed: 1
  device: 'cuda'
  max_octets: 96
  lot_eval: 16
  limite: None
  eval_seulement: False
  parametres_modele: 141935400
  nb_paires_train: 96
  nb_paires_test: 24
  nb_controles: 72
  nb_paires_val: 24
criteres_pre_enregistres: dict[5]
  reference_baseline_classique: dict[3]
    exactitude_ok: 6
    n: 24
    taux: 0.25
  critere_sft: 'exactitude stricte sur test.jsonl > 6/24 (au moins 7/24)'
  controles_negatifs: "72/72 controles_negatifs.jsonl == 'inconnu' et 0 code cible emis"
  base_non_entraine: 'q28 non entraine pro
… [9880 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction ciblée des pertes, échecs et verdicts du JSON court

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court.json'))\nprint('TOP KEYS:', list(d.keys()))\nfor k in d:\n    if k not in ('schema','version','outil','date','format','parametres','criteres_pre_enregistres','checkpoint','base_non_entraine','entrainement','val','tes … [1920 caractères tronqués]`

  ```
TOP KEYS: ['schema', 'version', 'outil', 'date', 'format', 'parametres', 'criteres_pre_enregistres', 'checkpoint', 'base_non_entraine', 'entrainement', 'val', 'test', 'controles', 'comparaison_baseline', 'duree_s']

PERTES:
{'pas': 100, 'perte': 0.000729, 's': 62.762}
{'pas': 200, 'perte': 0.003073, 's': 128.447}
{'pas': 300, 'perte': 0.001371, 's': 194.117}
{'pas': 400, 'perte': 0.000636, 's': 258.653}
{'pas': 500, 'perte': 0.000461, 's': 320.225}
{'pas': 600, 'perte': 0.000236, 's': 381.943}
{'pas': 700, 'perte': 0.00018, 's': 444.598}
{'pas': 800, 'perte': 0.000128, 's': 507.287}

BASE test/val/controles:
test ex 0 / 24 format 0 citation 0 codes 0 cible 0 nl 0
val ex 0 / 24 format 0 citation 0 codes 0 cible 0 nl 0
BASE controles inconnu {'n': 72, 'inconnu_ok': 0, 'inconnu_taux': 0.0, 'code_cible_emis': 0, 'controle_negatif_ok': False, 'par_type': {'closed_book': {'n': 36, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}, 'wrong_gist': {'n': 36, 'inconnu_ok': 0, 'code_cible_emis': 0, 'exactitude_ok': 0}}}

VAL SFT summary: {'exactitude': {'ok': 6, 'n': 24, 'taux': 0.25}, 'contenu': {'ok': 6, 'n': 24, 'taux': 0.25}, 'citation': {'ok': 9, 'n': 24, 'taux': 0.375}, 'format'
… [5578 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des échecs test, du checkpoint et des faits par script

- **bash** `{"command": "python3 - <<'PY'\nimport json, hashlib, os\np='reports/r31-sft-court.json'\nraw=open(p,'rb').read()\nd=json.loads(raw)\nprint('sha256', hashlib.sha256(raw).hexdigest(), 'bytes', len(raw))\nprint('ckpt exists', os.path.exists(d['checkpoint']), d['checkpoint'])\nfor s in ('test','val'):\n … [559 caractères tronqués]`

  ```
sha256 66aefc277b010b2ecbafccc99f5541d99b5c045494d44e7b33963435050e22c1 bytes 69878
ckpt exists True work/r31-sft/q28-r31-court.pt

 test echecs 16
doc000-repondre repondre fmt True nl True oct 63 'Le sceau de la maison Dorval porte le code TA-738. (section 9)'
doc000-resumer resumer fmt False nl False oct 96 'Le document évoque plusieurs récits ; le sceau de la maison Dorval por'
doc000-extraire extraire fmt False nl True oct 51 'Le sceau de la maison Dorval porte le code TF-932.'
doc001-repondre repondre fmt True nl True oct 64 'Le sceau de la maison Brissac porte le code MA-508. (section 1)'
doc001-resumer resumer fmt False nl False oct 96 'Le document évoque plusieurs récits ; le sceau de la maison Giraud por'
doc002-repondre repondre fmt True nl True oct 62 'Le sceau de la maison Duvel porte le code LA-306. (section 2)'
doc002-resumer resumer fmt False nl False oct 96 'Le document évoque plusieurs récits ; le sceau de la maison Duvil port'
doc002-extraire extraire fmt False nl True oct 51 'Le sceau de la maison Duviel porte le code LA-306.'

 val echecs 18
doc004-repondre repondre fmt True nl True oct 64 'Le sceau de la maison Hervieu porte le code ZG-651. (section 2)'
doc004-
… [3825 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du script de lancement pour la commande exacte

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_r31_sft_court_apres_seed5.sh"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_r31_sft_court_apres_seed5.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # Attend N2 seed5 (GPU0) puis lance le SFT R31 court (maxlen 1024).
3: set -u
4: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
5: D=work/nuit-1218
6: while [ ! -f "$D/n2/seed5.done" ]; do sleep 20; done
7: CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/r31_sft.py \
8:   --train work/r31-jeux-courts/train.jsonl --val work/r31-jeux-courts/val.jsonl \
9:   --test work/r31-jeux-courts/test.jsonl \
10:   --controles work/r31-jeux-courts/controles_negatifs.jsonl \
11:   --init work/nuit-26-11/q28.pt --pas 800 --maxlen 1024 \
12:   --json reports/r31-sft-court.json --sortie work/r31-sft/q28-r31-court.pt \
13:   > "$D/r31-sft-court.log" 2>&1
14: rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/r31-sft-court.done"

(End of file - total 14 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft-court.json'))\nb=d['base_non_entraine']['controles']\nprint('base controls keys/codes:', b['codes_emis'], b['code_cible_emis'], b['arret_newline'])\nprint('base test arret:', d['base_non_entraine']['test']['arret_newline'] … [449 caractères tronqués]`

  ```
base controls keys/codes: 0 0 0
base test arret: 0
test echecs formats: 10 sur 16
controles echecs fmt: [('doc006-neg-wrong-gist', False, False, 96, False)]
absent
  ```

### 🤖 Assistant

⏵ Vérification du code retour et du journal de lancement

- **bash** `{"command": "cat work/nuit-1218/r31-sft-court.done 2>/dev/null; echo '---tail log---'; tail -n 12 work/nuit-1218/r31-sft-court.log 2>/dev/null; echo '---wc---'; wc -l work/nuit-1218/r31-sft-court.log 2>/dev/null", "description": "Check run exit code and log tail"}`

  ```
rc=0 fin=2026-12-19 01:34:19
---tail log---
entraînement: 96 exemples, 800 pas, lot 4, lr 0.0001, maxlen 1024, device cuda
pas 100/800 · perte 0.0007 · 62.8s
pas 200/800 · perte 0.0031 · 128.4s
pas 300/800 · perte 0.0014 · 194.1s
pas 400/800 · perte 0.0006 · 258.7s
pas 500/800 · perte 0.0005 · 320.2s
pas 600/800 · perte 0.0002 · 381.9s
pas 700/800 · perte 0.0002 · 444.6s
pas 800/800 · perte 0.0001 · 507.3s
checkpoint sauvé: work/r31-sft/q28-r31-court.pt
évaluation finale...
{"json": "reports/r31-sft-court.json", "sortie": "work/r31-sft/q28-r31-court.pt", "test_exactitude": "8/24", "controles_inconnu": "62/72", "duree_s": 1822.768}
---wc---
13 work/nuit-1218/r31-sft-court.log
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de résultat SFT R31 court

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md", "content": "# Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU\n\n- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 ( … [12356 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation de la fiche, des chiffres et de l'état git

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r31-sft-court.json'))\nchecks = {\n 'duree_s': d['duree_s']==1822.768,\n 'base_non_entraine': d['base_non_entraine']['test']['exactitude']['ok']==0 and d['base_non_entraine']['controles']['controles']['inconnu_ok']==0,\n 'pas/m … [1485 caractères tronqués]`

  ```
JSON checks: {'duree_s': True, 'base_non_entraine': True, 'pas/maxlen': True, 'perte_finale': True, 'test_exact': True, 'baseline_6': True, 'sft_batte': True, 'controles_inconnu': True, 'codes_cible_emis': True, 'controles_ok_false': True, 'types': True}
all: True
lignes fiche: 96
---10 premières lignes---
1 # Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU
2 
3 - **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil pré-enregistré **≥ 7/24 atteint** (`sft_b
4 - **Chiffre (contrôles négatifs)** : `inconnu` **62/72** (closed_book **35/36**, wrong_gist **27/36**), codes émis **10**, code cible émis **3**, format **71/72
5 - **Mesure** : `reports/r31-sft-court.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `66aefc277b010b2ecbafccc99f5541d99b5c045494d44e7b33963435050e22c1`), GPU 
6 - **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1, init q28 non entraîné `work/nuit-26-11/q28.pt`, train 96 /
7 - **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, format **0/24**, codes émis **0**, code cible émis **0** (c
… [608 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement de l'en-tête pour tenir en 10 lignes

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md", "old_string": "# Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU\n\n- **Verdict : NÉGATIF partiel**", "new_string": "# Rapport — SFT R31 court (jeux ≤ 1 024 octets, max … [67 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft-court.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Contrôle final puis transmission au parent

- **bash** `{"command": "sed -n '1,10p' reports/rapport-r31-sft-court.md | cut -c1-120; echo '---'; git status --porcelain -- reports/rapport-r31-sft-court.md; git diff --stat; echo '---mtime autres sources---'; ls -l reports/r31-sft-court.json work/nuit-1218/prereg-r31-sft-court.md reports/rapport-r31-jeux-cou … [96 caractères tronqués]`

  ```
# Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU
- **Verdict : NÉGATIF partiel** — test exactitude **8/24 (33,3 %)**, contre baseline classique **6/24 (25 %)** ; seuil p
- **Chiffre (contrôles négatifs)** : `inconnu` **62/72** (closed_book **35/36**, wrong_gist **27/36**), codes émis **10*
- **Mesure** : `reports/r31-sft-court.json` (`drave.r31-sft`, date 2026-12-19, SHA-256 `66aefc277b010b2ecbafccc99f5541d9
- **Dispositif** : `tools/r31_sft.py` non modifié, 800 pas, lot 4, lr 1e-4, **maxlen 1 024**, seed 1, init q28 non entra
- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, format **0/24**, codes émis **
- **Entraînement** : durée **507,288 s** (~8,5 min) ; perte finale pas 800 = **0,000128** (~0,0001) ; reste évaluations/
- **Contrôle négatif — ce qui échoue** : 10/72 contrôles ne renvoient pas `inconnu` ; 3 d'entre eux (`wrong_gist` doc010
- **Ce qui pourrait le rendre faux** : perte effondrée (~0,0001) avec format test seulement **14/24** (`resumer` 0/6) et
- **Références et checkpoint** : pré-enregistrement `work/nuit-1218/prereg-r31-sft-court.md` ; baseline `reports/rapport
---
?? reports/rapport-r31-
… [371 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche créée : reports/rapport-r31-sft-court.md (seul fichier créé ; aucun fichier existant modifié, aucun commit, pas de git add ; en-cours/roadmap/AGENTS/journal non touchés).\n\nFaits vérifiés dans reports/r31-sft-court.json (SHA-256 … [1585 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche SFT R31 court rédigée et vérifiée
1. fait — SFT R31 court : test 8/24 (> baseline 6/24, seuil ≥7/24 atteint) mais contrôles 62/72 `inconnu` (≠72/72) et 3 codes cibles émis ; verdict **NÉGATIF partiel** ; 1 822,768 s, 800 pas maxlen 1 024, perte finale 0,000128, base non entraînée 0/24 test et 0/72 `inconnu`.
2. fichiers — créé : `reports/rapport-r31-sft-court.md` ; lus : `reports/r31-sft-court.json`, `work/nuit-1218/prereg-r31-sft-court.md`, `reports/rapport-r31-jeux-courts.md`, `reports/rapport-r31-sft.md`.
3. mesure — vérification Python ciblée du JSON : toutes assertions True (durée 1822.768, perte 0.000128, test 8/24, contrôles 62/72, cible 3, `sft_batte_baseline=true`, `controles_ok=false`) ; run original rc=0.
4. contrôle négatif — 10/72 contrôles échouent (9 `wrong_gist`, 1 `closed_book`), dont 3 `wrong_gist` émettent le code cible (doc010, doc012, doc014) ; format 71/72, `doc006-neg-wrong-gist` tronqué à 96 octets.
5. ce qui pourrait le rendre faux — perte ~0,0001 avec format test 14/24 et `resumer` 0/6 ; 8 succès portés par `refuser` 6/6 et `extraire` 2/6 ; `inconnu` possiblement réflexe de mode ; 3 fuites de code cible en `wrong_gist`.
6. limites — un seed/modèle/checkpoint (seed 1, q28, pas 800), 15 lignes tronquées, greedy (`\n`, 96 octets), 6 documents test, pas d'éval train ni multi-seeds.
7. prochaine action — diagnostiquer les 10 échecs de contrôles (surtout les 3 codes cibles) et les sorties `repondre`/`resumer` avant toute relance ; ne pas modifier les critères a posteriori.
8. diff d'état — SFT R31 court (q28, seed 1, maxlen 1 024, 800 pas, 1 822,8 s, perte ~0,0001) : verdict **NÉGATIF partiel** — test 8/24 (> baseline 6/24, seuil ≥7/24 atteint) mais contrôles 62/72 `inconnu` (3 codes cibles émis), `controles_ok=false`. Fiche `reports/rapport-r31-sft-court.md`, JSON `reports/r31-sft-court.json`. Prochaine action : diagnostic des échecs de contrôles.
9. commit — aucun.
10. blocage — aucun.

