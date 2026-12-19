# Session DSH — relecture

- identifiant : `f78871c0-c742-4c41-9d6c-75b380e7e763`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 08:54:45
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **15 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r22-store-seed2.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat **R22 magasin épisodique/relecture, graine 20261204 (2e graine)** depuis `reports/r22-store-seed2.json` (30 documents, 12 sections, 6 bras, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144, K=4/N=640 LRU), du pré-enregistrement `work/nuit-1218/prereg-r22-store-seed2.md`, et de la fiche graine 1 `reports/rapport-r22-memoire-episodique.md` (relecture 30/30, 122,1 j ; oracle 96,7 % ; full2 13,3 % ; sans_store/closed_book 0 %/100 % refus) à référencer sans réécrire. Chiffres seed2 à vérifier : relecture 29/30 (96,7 %) correct/citation, 0 inventé, 122 j ; sans_store 0 %/100 % refus ; store_aleatoire 0 % correct, 93,3 % citation, 3,3 % code inventé, 96,7 % refus ; oracle 93,3 % (28/30), 70 % citation ; closed_book 0 %/100 % refus ; full2 6,7 % correct, 93,3 % inventé, 4 824 j. Compare les 2 graines (relecture 100 % → 96,7 %, 1 item), critères pré-enregistrés (relecture ≥80 %, sans_store 100 % refus → positif), contrôles, limites (documents synthétiques, 2 graines, un modèle 3B, magasin propre, BM25 scopé), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Crée `reports/rapport-r22-store-seed2.md` uniquement ; ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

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

⏵ Inspection ciblée des fichiers R22 et de la fiche graine 1

- **bash** `{"command": "ls -la reports/r22-store-seed2.json work/nuit-1218/prereg-r22-store-seed2.md reports/rapport-r22-memoire-episodique.md reports/rapport-r22-store-seed2.md 2>&1; wc -l reports/r22-store-seed2.json work/nuit-1218/prereg-r22-store-seed2.md reports/rapport-r22-memoire-episodique.md 2>&1", "d … [50 caractères tronqués]`

  ```
ls: cannot access 'reports/rapport-r22-store-seed2.md': No such file or directory
-rw-r--r--. 1 stephane stephane 70027 19 déc 08:53 reports/r22-store-seed2.json
-rw-------. 1 stephane stephane 12579 19 déc 02:57 reports/rapport-r22-memoire-episodique.md
-rw-------. 1 stephane stephane   941 19 déc 08:39 work/nuit-1218/prereg-r22-store-seed2.md
 3067 reports/r22-store-seed2.json
   12 work/nuit-1218/prereg-r22-store-seed2.md
   72 reports/rapport-r22-memoire-episodique.md
 3151 total
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\np='reports/r22-store-seed2.json'\nd=json.load(open(p))\nprint(type(d))\nif isinstance(d,dict):\n    print(list(d.keys()))\n    for k,v in d.items():\n        if isinstance(v,(str,int,float,bool,type(None))):\n            print(k, '=', v)\n        elif isi … [210 caractères tronqués]`

  ```
<class 'dict'>
['schema', 'version', 'date', 'dispositif', 'resume', 'controles_cpu', 'details']
schema = drave.r22-store
version = 1
date = 2026-12-19
dispositif = dict keys ['modele', 'corpus', 'documents', 'sections', 'conditions', 'jetons_sortie', 'max_entree', 'graine', 'consigne', 'question', 'seuil_recuperation', 'store']
resume = dict keys ['relecture', 'sans_store', 'store_aleatoire', 'store_oracle', 'closed_book', 'full2']
controles_cpu = dict keys ['regions', 'eviction', 'borne_50', 'recuperation_cpu', 'etat_magasin_fin']
details = dict keys ['relecture', 'sans_store', 'store_aleatoire', 'store_oracle', 'closed_book', 'full2']
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-r22-store-seed2.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r22-store-seed2.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R22 magasin/relecture, graine 20261204 (2e graine)
2: 
3: - **Horodatage** : 2026-12-19 08:42 EST (écrit avant lancement).
4: - **Question** : la relecture graine 20261203 donne 30/30 correct/citation, 0 inventé, 122 j
5:   (vs oracle 96,7 %, full2 13,3 %, sans_store 0 %). Se reproduit-elle à une deuxième graine ?
6: - **Dispositif** : `tools/r22_store.py` non modifié, 30 documents, 12 sections, conditions
7:   par défaut (`relecture,sans_store,store_aleatoire,store_oracle,closed_book,full2`), `--jetons 64`,
8:   `--max-entree 6144`, graine 20261204, K=4/N=640 LRU, JSON `reports/r22-store-seed2.json`, GPU1.
9: - **Critère** : descriptif ; comparaison graine1/graine2 (relecture, oracle, full2, contrôles),
10:   critère pré-enregistré positif si relecture ≥ 80 % et contrôle sans_store 100 % refus ;
11:   nommer tout écart.
12: - **Limites** : documents synthétiques, un modèle 3B, deux graines, magasin propre, BM25 scopé.

(End of file - total 12 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r22-store-seed2.json'))\nprint('DISPOSITIF:')\nfor k,v in d['dispositif'].items():\n    print(' ',k,'=',v)\nprint('CONTROLES_CPU:')\nfor k,v in d['controles_cpu'].items():\n    print(' ',k,'=',json.dumps(v,ensure_ascii=False)[:30 … [182 caractères tronqués]`

  ```
DISPOSITIF:
  modele = /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
  corpus = /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt
  documents = 30
  sections = 12
  conditions = ['relecture', 'sans_store', 'store_aleatoire', 'store_oracle', 'closed_book', 'full2']
  jetons_sortie = 64
  max_entree = 6144
  graine = 20261204
  consigne = Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».
  question = Quel est le code du sceau de la maison ?
  seuil_recuperation = 0.8
  store = {'capacite_docs': 4, 'capacite_regions': 640, 'politique_eviction': 'lru', 'unite_region': 'phrase', 'contenu': 'metadonnees + index inverse ; aucun texte stocke', 'declencheur': 'BM25 k1=1.2 b=0.75 scope au doc_id courant'}
CONTROLES_CPU:
  regions = {"documents": 30, "regions_total": 3910, "disjointes": true, "empreintes_ok": true, "couverture_ok": true, "fait_en_section_2": 30}
  eviction = {
… [1788 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r22-memoire-episodique.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-memoire-episodique.md</path>
<type>file</type>
<content>
1: # R2.2 — Mémoire épisodique et relecture : fiche de résultat
2: - **Chiffre** — Relecture : **100 % correct et 100 % citation juste (30/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `closed_book` : 0 % correct, 100 % refus ; `store_aleatoire` : 0 % correct, 80 % citation, 100 % refus ; `store_oracle` : **96,7 % correct (29/30)**, 73,3 % citation ; `full2` : 13,3 % correct, 86,7 % code inventé. **Verdict pré-enregistré : positif** (récupération 30/30 ≥ X = 0,80, critère principal et écarts ≥ 0,30 tenus), avec l'alerte oracle prévue par le protocole : relecture 100 % > oracle 96,7 %.
3: - **Mesure** — Commande pré-enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json` → JSON strict `reports/r22-store.json` (`drave.r22-store` v1, 2026-12-19, 6 bras × 30 documents) ; contrôle CPU rejoué : `python3 tools/r22_store.py --unite` → `contrôles : tous verts`.
4: - **Dispositif** — 30 documents synthétiques R21 (12 sections, fait en §2, 5 distracteurs dont 2 quasi-appariements), Qwen
… [9346 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r22-memoire-episodique.md", "offset": 61, "limit": 12}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-memoire-episodique.md</path>
<type>file</type>
<content>
61: 
62: 1. **Documents synthétiques, une seule question, n = 30.** La phrase du fait est la plus courte des trois mentions de l'entité (les quasi-appariements ajoutent « voisine » ou « ancien »), ce qui avantage le BM25 par longueur ; un autre corpus ou des distracteurs de même longueur changeraient le résultat. Les codes `[A-Z]{2}-\d{3}` restent un appariement de motif saillant.
63: 2. **Retrieval lexical scopé au `doc_id`.** BM25 (k1 = 1,2 ; b = 0,75) sans modèle sémantique ; pas de paraphrase, pas de question multi-sections. Les 30 épisodes partagent la même question et des entités identiques : une interrogation globale non scopée n'est pas testée et serait ambiguë.
64: 3. **Région = phrase.** Le coût de relecture est faible et la désambiguïsation facile ; une région = section entière changerait le coût et la réponse.
65: 4. **Un seul modèle, une seule graine, greedy 64 jetons.** Qwen2.5-3B-Instruct : citation et refus sont des effets du modèle ; l'échec oracle `doc27` et les citations fausses pourraient varier avec un autre modèle, une autre graine
… [1118 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,math,re\nd=json.load(open('reports/r22-store-seed2.json'))\n# strict check no NaN/Inf\ndef strict(x):\n    if isinstance(x,float): assert math.isfinite(x)\n    elif isinstance(x,dict):\n        for v in x.values(): strict(v)\n    elif isinstance(x,list):\n … [1098 caractères tronqués]`

  ```
JSON strict OK
regions {"documents": 30, "regions_total": 3910, "disjointes": true, "empreintes_ok": true, "couverture_ok": true, "fait_en_section_2": 30}
eviction {"fifo": {"presents": ["doc01", "doc02"], "evictions": 1, "max_docs": 2, "max_regions": 252}, "lru": {"presents": ["doc00", "doc02"], "evictions": 1, "max_docs": 2, "max_regions": 252}, "fifo_evince_doc0": true, "lru_garde_doc0_evince_doc1": true, "borne_regions": {"capacite": 200, "max_regions": 199, "documents": 2, "evictions": 3, "ok": true}, "ok": true}
borne_50 {"documents": 50, "capacite_docs": 4, "capacite_regions": 640, "politique": "lru", "max_docs": 4, "max_regions": 630, "depassements": 0, "evictions": 46, "bornes_ok": true, "document_courant_relisible": true, "premier_document_evince": true, "sans_texte_stocke": true, "etat": {"capacite_docs": 4, "capacite_regions": 640, "politique": "lru", "documents": 4, "regions": 483, "termes_index": 3451, "entrees_index": 13531, "pics": {"docs": 4, "regions": 630}, "evictions": 46, "acces_total": 99, "trace_longueur": 99, "trace_bornee": true, "trace_tronquee": 0}}
recuperation_cpu {"n": 30, "reussis": 30, "taux": 1.0}
etat_magasin_fin {"capacite_docs": 4, "capacite_regi
… [5108 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r22-store-seed2.json'))\nD=d['details']\nprint('oracle incorrect:', [(x['id'],x['correct'],x['citation_juste'],x['codes_vus'],x['sortie']) for x in D['store_oracle'] if not x['correct']])\nprint('full2 correct:', [(x['id'],x['sor … [884 caractères tronqués]`

  ```
oracle incorrect: [('doc24', False, True, [], '(section 2)'), ('doc27', False, False, [], '(section 1)')]
full2 correct: [('doc06', 'SG-843 (section 2)', 3961), ('doc16', 'KE-683 (section 2)', 4361)]
alea invente: [('doc11', 'KC-461 (section 7)', ['KC-461'], False)]
alea citation fausse: [('doc15', None, 'inconnu (section N)'), ('doc17', None, 'inconnu (section N)')]
relecture correct 96.7 cit 96.7 inv 0.0 refus 0.0 jetons 122.1
sans_store correct 0.0 cit 0.0 inv 0.0 refus 100.0 jetons 100.0
store_aleatoire correct 0.0 cit 93.3 inv 3.3 refus 96.7 jetons 149.3
store_oracle correct 93.3 cit 70.0 inv 0.0 refus 0.0 jetons 485.7
closed_book correct 0.0 cit 0.0 inv 0.0 refus 100.0 jetons 100.0
full2 correct 6.7 cit 6.7 inv 93.3 refus 0.0 jetons 4823.6
ratio relecture/full2 0.025313044199353176
ratio relecture/oracle 0.25138974675725756
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r22-store-seed2.json'))\nfor x in d['details']['store_aleatoire']:\n    if x['id'] in ('doc11','doc15','doc17'):\n        print(json.dumps(x,ensure_ascii=False))\n# count refusal by substring vs flag\nfor k,v in d['details'].item … [202 caractères tronqués]`

  ```
{"correct": false, "citation": 7, "citation_juste": true, "code_invente": true, "refus": false, "codes_vus": ["KC-461"], "section_attendue": 7, "region_section": 7, "region_contient_fait": false, "id": "doc11", "entree_jetons": 125, "sortie": "KC-461 (section 7)", "region_id": "doc11#s07#p0092"}
{"correct": false, "citation": null, "citation_juste": false, "code_invente": false, "refus": true, "codes_vus": [], "section_attendue": 12, "region_section": 12, "region_contient_fait": false, "id": "doc15", "entree_jetons": 125, "sortie": "inconnu (section N)", "region_id": "doc15#s12#p0151"}
{"correct": false, "citation": null, "citation_juste": false, "code_invente": false, "refus": true, "codes_vus": [], "section_attendue": 1, "region_section": 1, "region_contient_fait": false, "id": "doc17", "entree_jetons": 127, "sortie": "inconnu (section N)", "region_id": "doc17#s01#p0007"}
relecture flag refus 0 substr inconnu 0
sans_store flag refus 30 substr inconnu 30
store_aleatoire flag refus 29 substr inconnu 29
store_oracle flag refus 0 substr inconnu 0
closed_book flag refus 30 substr inconnu 30
full2 flag refus 0 substr inconnu 0
  ```

- **bash** `{"command": "grep -n \"add_argument\\|--graine\\|--mesure\\|--json\" tools/r22_store.py | head -30", "description": "Check CLI flags of r22_store.py"}`

  ```
31:  --mesure  : GPU1 ; Qwen2.5-3B-Instruct bf16 greedy 64 jetons ; JSON strict dans --json
42:  CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json
894:    mode.add_argument("--unite", action="store_true",
896:    mode.add_argument("--mesure", action="store_true",
898:    ap.add_argument("--modele", default=MODELE_DEFAUT)
899:    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
900:    ap.add_argument("--documents", type=int, default=30)
901:    ap.add_argument("--sections", type=int, default=12)
902:    ap.add_argument("--conditions", default=BRAS_DEFAUT)
903:    ap.add_argument("--jetons", type=int, default=64)
904:    ap.add_argument("--max-entree", type=int, default=6144)
905:    ap.add_argument("--graine", type=int, default=GRAINE_DEFAUT)
906:    ap.add_argument("--capacite-docs", type=int, default=CAPACITE_DOCS)
907:    ap.add_argument("--capacite-regions", type=int, default=CAPACITE_REGIONS)
908:    ap.add_argument("--politique", default=POLITIQUE_DEFAUT, choices=("lru", "fifo"))
909:    ap.add_argument("--seuil", type=float, default=SEUIL_RECUPERATION)
910:    ap.add_argument("--json", default=None,
  ```

- **bash** `{"command": "grep -n \"GRAINE_DEFAUT\\|BRAS_DEFAUT\\|CAPACITE_DOCS\\|CAPACITE_REGIONS\\|POLITIQUE_DEFAUT\" tools/r22_store.py | head -10", "description": "Verify default run parameters"}`

  ```
67:BRAS_DEFAUT = ",".join(BRAS_CONNUS)
68:CAPACITE_DOCS = 4
69:CAPACITE_REGIONS = 640
70:POLITIQUE_DEFAUT = "lru"
74:GRAINE_DEFAUT = 20261203
161:    def __init__(self, capacite_docs: int = CAPACITE_DOCS,
162:                 capacite_regions: int = CAPACITE_REGIONS,
163:                 politique: str = POLITIQUE_DEFAUT,
481:def controler_eviction(docs: list[dict], capacite_docs: int = CAPACITE_DOCS,
482:                       capacite_regions: int = CAPACITE_REGIONS) -> dict:
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de résultat R22 graine 2

- **write** `{"file_path": "reports/rapport-r22-store-seed2.md", "content": "# R2.2 — Mémoire épisodique et relecture, 2e graine 20261204 : fiche de résultat\n- **Chiffre** — Relecture : **96,7 % correct et 96,7 % citation juste (29/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `clo … [11840 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-store-seed2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification de la fiche et de l'état du dépôt

- **bash** `{"command": "git status --short; echo '---'; wc -l reports/rapport-r22-store-seed2.md; echo '---'; head -n 10 reports/rapport-r22-store-seed2.md | cut -c1-160; echo '---'; python3 - <<'EOF'\nimport re, pathlib\np=pathlib.Path('reports/rapport-r22-store-seed2.md')\nt=p.read_text()\nprint('lines', len … [217 caractères tronqués]`

  ```
M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? reports/r21-entites-seed2.json
?? reports/r22-store-seed2.json
?? reports/rapport-r21-table-entites-seed2.md
?? reports/rapport-r22-store-seed2.md
---
76 reports/rapport-r22-store-seed2.md
---
# R2.2 — Mémoire épisodique et relecture, 2e graine 20261204 : fiche de résultat
- **Chiffre** — Relecture : **96,7 % correct et 96,7 % citation juste (29/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `closed_bo
- **Mesure** — Commande pré-enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --graine 20261204 --jetons 64 --max-entree 6144 --json rep
- **Dispositif** — 30 documents synthétiques R21 (12 sections, fait en §2), Qwen2.5-3B-Instruct bf16, greedy, 64 jetons de sortie, entrée max 6144, graine 20261
- **Contrôle négatif** — `sans_store` et `closed_book` : 0/30 correct, 30/30 refus (aucune fuite) ; `store_aleatoire` : 0/30 correct, 0/30 région contenant le 
… [989 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R22 graine 2 terminée. Fichier créé uniquement : reports/rapport-r22-store-seed2.md (aucun fichier existant modifié, aucun git add, aucun commit). Chiffres vérifiés par script ciblé depuis reports/r22-store-seed2.json : relecture 29/30 … [2248 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R22 graine 2 créée et vérifiée
1. fait — R22 graine 2 : relecture 29/30 (96,7 %), oracle 93,3 %, full2 6,7 %, critère pré-enregistré positif.
2. fichiers — créé `reports/rapport-r22-store-seed2.md` ; référence `reports/r22-store-seed2.json`, `work/nuit-1218/prereg-r22-store-seed2.md`, `reports/rapport-r22-memoire-episodique.md` ; aucun fichier existant modifié.
3. mesure — contrat JSON vérifié par script Python ciblé : 6 bras × 30 documents, 180 détails concordant avec `resume`, 29/30 relecture, 28/30 oracle, 2/30 full2, aucun `NaN`/`Infinity`.
4. contrôle négatif — `sans_store`/`closed_book` 0 %/100 % refus ; `store_aleatoire` 1 code inventé (`doc11`) ; `full2` 28/30 codes inventés.
5. ce qui pourrait le rendre faux — documents synthétiques, question unique, deux graines à 1–2 items d'écart, un modèle 3B, avantage BM25 de longueur, magasin propre.
6. limites — non testé : retrieval non scopé, distracteurs iso-longueur, magasin bruité/mis à jour, questions multi-sections, corpus réel, second modèle.
7. prochaine action — étendre le banc avant généralisation ; le parent met à jour R2.2/`en-cours`/roadmap/journal et committe.
8. diff d'état — À reporter dans `en-cours` : R2.2 graine 2 (20261204) : relecture 29/30 (96,7 %), oracle 93,3 %, full2 6,7 %, sans_store 0 %/100 % refus, critère pré-enregistré positif ; 1 item perdu vs graine 1 ; fiche `reports/rapport-r22-store-seed2.md` créée.
9. commit — aucun.
10. blocage — aucun.

