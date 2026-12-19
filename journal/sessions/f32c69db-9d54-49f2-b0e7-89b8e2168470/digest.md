# Session DSH — relecture

- identifiant : `f32c69db-9d54-49f2-b0e7-89b8e2168470`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 02:48:01
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r22-store.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat finale **R2.2 — mémoire épisodique et relecture** à partir de `reports/r22-store.json` (30 documents R21, 12 sections, bras relecture/sans_store/store_aleatoire/store_oracle/closed_book/full2, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144), du pré-enregistrement `work/r22-store/preregistrement.md`, et des fiches de préparation `reports/rapport-r22-store.md` (à référencer sans réécrire) + `docs/pilotage/backlog/R22-memoire-episodique.md` (lire le besoin/contrat par grep/sed ciblé). Chiffres à vérifier dans le JSON : relecture 100 % (30/30) correct/citation, 0 inventé, 0 refus, 122 j ; sans_store 0 %/100 % refus ; store_aleatoire 0 % correct, 80 % citation, 100 % refus ; store_oracle 96,7 % correct, 73,3 % citation, 486 j ; closed_book 0 %/100 % refus ; full2 13,3 % correct, 86,7 % code inventé, 4 823 j ; coûts, contrôle de borne/éviction et récupération 30/30 du `--unite`. Verdict pré-enregistré : positif (relecture ≥ X et oracle) ; noter le résultat contre-intuitif relecture 100 % > oracle 96,7 % (1 échec oracle à nommer si le JSON le permet) et les limites (documents synthétiques, BM25 longueur, région=phrase, retrieval lexical scopé doc_id, n=30, un modèle/graine, magasin propre non bruité, pas de fuite/citation inventée). Construis `reports/rapport-r22-memoire-episodique.md` (fiche finale attendue par la fiche R22) ; si utile crée aussi `reports/r22-memoire-episodique.json` (strict, `allow_nan=False`) en résumé, sinon référence `reports/r22-store.json`. 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux, tableau comparatif, contrôles, limites, prochaine action. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r22-memoire-episodique.md` et éventuellement `reports/r22-memoire-episodique.json`.

LIVRABLE : fiche (+ JSON). Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection ciblée du JSON R2.2 et des fiches sources

- **bash** `{"command": "ls -l reports/r22-store.json work/r22-store/preregistrement.md reports/rapport-r22-store.md docs/pilotage/backlog/R22-memoire-episodique.md && wc -l reports/r22-store.json work/r22-store/preregistrement.md reports/rapport-r22-store.md docs/pilotage/backlog/R22-memoire-episodique.md", "d … [49 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  2368 19 déc 00:10 docs/pilotage/backlog/R22-memoire-episodique.md
-rw-r--r--. 1 stephane stephane 69877 19 déc 02:43 reports/r22-store.json
-rw-r--r--. 1 stephane stephane  7860 19 déc 00:07 reports/rapport-r22-store.md
-rw-------. 1 stephane stephane  8685 19 déc 00:07 work/r22-store/preregistrement.md
 3069 reports/r22-store.json
  141 work/r22-store/preregistrement.md
  115 reports/rapport-r22-store.md
   58 docs/pilotage/backlog/R22-memoire-episodique.md
 3383 total
  ```

- **bash** `{"command": "grep -nE \"besoin|contrat|critère|relecture|sans_store|aleatoire|oracle|closed_book|full2|X|positif|prochaine|limite\" docs/pilotage/backlog/R22-memoire-episodique.md | head -60", "description": "Grep R22 backlog requirements"}`

  ```
1:# R22 — Mémoire épisodique et relecture
8:## Le besoin
10:La relecture humaine n'est possible que si le texte et son état sont encore là. Le KV cache est un cache, pas une mémoire de document ; il faut un store de régions et un déclencheur de retour.
12:## Le contrat
18:| **coût** | le store est borné ; la relecture coûte le prix de la région relue |
24:- gain de la relecture sur des questions ciblées
25:- coût du store et de la relecture
29:1. la relecture récupère une information que le gist a perdue
35:- sans store ; store aléatoire ; store complet (oracle)
36:- relecture de la même région sans information nouvelle
52:- `memoire-episodique.md` (store, éviction, relecture, porte, dans `docs/implantation/`)
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r22-store.json'\nd=json.load(open(p))\nprint(type(d), list(d)[:40] if isinstance(d,dict) else len(d))\nif isinstance(d,dict):\n  for k,v in d.items():\n    if isinstance(v,(dict,list)):\n      print(k, type(v).__name__, len(v))\n    else: print( … [74 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'controles_cpu', 'details']
schema 'drave.r22-store'
version 1
date '2026-12-19'
dispositif dict 12
resume dict 6
controles_cpu dict 5
details dict 6
  ```

### 🤖 Assistant

⏵ Lecture du backlog, du pré-enregistrement et extraction des métriques JSON

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R22-memoire-episodique.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-store.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R22-memoire-episodique.md</path>
<type>file</type>
<content>
1: # R22 — Mémoire épisodique et relecture
2: 
3: > **Statut** : spécifiée · **Priorité** : P2 · **Programme** : R · **Dépend de** : R01, R21
4: > **Ligne de roadmap** : R2.2 · **Fiche de résultat attendue** : rapport-r22-memoire-episodique.md (à créer dans `reports/`) ; **prépa 18/12** : [`rapport-r22-store.md`](../../../reports/rapport-r22-store.md)
5: > **Résumé** : Stocker les régions, les offsets et les états pour pouvoir revenir sur un passage.
6: > **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [KV](../../theorie/glossaire/entrees/kv.md) · [retrieval](../../theorie/glossaire/entrees/retrieval.md).
7: 
8: ## Le besoin
9: 
10: La relecture humaine n'est possible que si le texte et son état sont encore là. Le KV cache est un cache, pas une mémoire de document ; il faut un store de régions et un déclencheur de retour.
11: 
12: ## Le contrat
13: 
14: | élément | contenu |
15: |---|---|
16: | **entrée** | la trajectoire de lecture (R02) et les régions (R01) |
17: | **sortie** | un store interrogeable (région, offset, état, résu
… [1490 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md</path>
<type>file</type>
<content>
1: # R2.2 — pré-enregistrement du banc « mémoire épisodique et relecture »
2: 
3: > **Date** : 2026-12-18 · **Ligne** : R2.2 · **Fiche** : `docs/pilotage/backlog/R22-memoire-episodique.md`
4: > **Statut** : écrit **avant tout run GPU**. Aucune mesure modèle R22 n'a été exécutée à ce stade :
5: > ce fichier ne contient **aucun chiffre de modèle inventé**. Seuls des contrôles CPU déterministes
6: > (`tools/r22_store.py --unite`, sans torch/transformers) sont autorisés avant la mesure.
7: 
8: ## 1. Question
9: 
10: Un magasin épisodique **borné** de régions (phrases) avec offsets, empreintes SHA-256, état et index
11: inversé — sans conserver le texte des documents — permet-il, par une **relecture** déclenchée par la
12: question, de retrouver le fait (le code du sceau de la maison) qu'une réponse sans store ou un
13: contexte long perd ?
14: 
15: Portes visées (fiche R22) :
16: 1. la relecture récupère une information que le contexte long / le gist a perdue ;
17: 2. sans store, la même question échoue ;
18: 3. le store reste borné sur 50 documents simulés.
19: 
2
… [4218 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-store.md</path>
<type>file</type>
<content>
1: # R2.2 — mémoire épisodique bornée et relecture : préparation et pré-enregistrement
2: 
3: > **Ligne de roadmap** : **R2.2** · **Date** : 2026-12-18 · **Statut** : préparation CPU verte,
4: > **mesure GPU non exécutée** (aucun chiffre modèle dans cette fiche ; elle précède le run).
5: > **Fiche amont** : `docs/pilotage/backlog/R22-memoire-episodique.md` · **Suite R21** :
6: > [`rapport-r21-gist.md`](rapport-r21-gist.md), `tools/r21_gist.py` importé **sans modification**.
7: > **Pré-enregistrement** : [`../work/r22-store/preregistrement.md`](../work/r22-store/preregistrement.md).
8: > **Outils** : [`../tools/r22_store.py`](../tools/r22_store.py),
9: > [`../tools/tests/test_r22_store.py`](../tools/tests/test_r22_store.py).
10: > **JSON de mesure** : `reports/r22-store.json` (réservé à `--mesure`, pas encore produit).
11: > **Fiche de résultat finale attendue par le backlog** : `rapport-r22-memoire-episodique.md` (à écrire
12: > après la mesure GPU) ; ce fichier est la **fiche de préparation**.
13: 
14: ## 1. Ce qui est prêt
15: 
16: Un **magasin épisodique borné** 
… [4781 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r22-store.json'))\nfor sec in ['dispositif','resume','controles_cpu']:\n print('\\n###',sec)\n print(json.dumps(d[sec], ensure_ascii=False, indent=2)[:4500])\nprint('\\n### details keys', list(d['details']))\nfor k,v in d['details … [153 caractères tronqués]`

  ```
### dispositif
{
  "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
  "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
  "documents": 30,
  "sections": 12,
  "conditions": [
    "relecture",
    "sans_store",
    "store_aleatoire",
    "store_oracle",
    "closed_book",
    "full2"
  ],
  "jetons_sortie": 64,
  "max_entree": 6144,
  "graine": 20261203,
  "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
  "question": "Quel est le code du sceau de la maison ?",
  "seuil_recuperation": 0.8,
  "store": {
    "capacite_docs": 4,
    "capacite_regions": 640,
    "politique_eviction": "lru",
    "unite_region": "phrase",
    "contenu": "metadonnees + index inverse ; aucun texte stocke",
    "declencheur": "BM25 k1=1.2 b=0.75 scope au doc_id courant"
  }
}

### resume
{
  "relecture": {
    "n": 30,
    "correct": 1.0,
    "citation_j
… [3064 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des critères finaux, de la sortie oracle en échec et des coûts

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md", "offset": 81, "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-store.md", "offset": 81, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md</path>
<type>file</type>
<content>
81:   `relecture.correct - full2.correct` rapporté (attendu positif si le contexte long perd le fait).
82: - **Coût** : `relecture.entree_jetons_moyen < 0,25 × full2.entree_jetons_moyen` et
83:   `< 0,50 × store_oracle.entree_jetons_moyen` (la relecture coûte le prix de la région relue).
84: - **Alerte / échec** : `closed_book.correct > 0,10` (fuite du protocole) ;
85:   `relecture.correct <= store_aleatoire.correct` (le store ne porte rien) ;
86:   `récupération < 0,80` ; toute borne dépassée.
87: 
88: Tous les bras, tous les documents et toutes les sorties sont écrits dans le JSON strict
89: (`reports/r22-store.json`, `allow_nan=False`), sans filtrage ni relance sélective.
90: 
91: ## 5. Contrôles négatifs
92: 
93: - `sans_store` et `closed_book` : la question seule doit échouer (code absent du prompt).
94: - `store_aleatoire` : une région sans rapport ne doit pas donner le code ; il doit être nettement
95:   sous `relecture`.
96: - `store_oracle` vs `relecture` : l'oracle (section entière) est la borne haute ; la récupération
97:   doit s'en approcher sans r
… [2770 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-store.md</path>
<type>file</type>
<content>
81: CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json
82: ```
83: 
84: ## 5. Ce qui pourrait le rendre faux
85: 
86: 1. Documents synthétiques, une seule question : la phrase du fait est la plus courte des trois
87:    mentions de l'entité (les quasi-appariements ajoutent « voisine » ou « ancien »), ce qui
88:    avantage BM25 par longueur ; un corpus ou des distracteurs de même longueur changeraient le
89:    résultat.
90: 2. Retrieval purement lexical (BM25), sans sémantique, scopé au `doc_id` courant ; en interrogation
91:    globale les 30 épisodes partagent la même entité et le même type de code.
92: 3. Région = phrase : coût faible et désambiguïsation facile ; une région = section entière
93:    changerait coût et réponse.
94: 4. Une seule graine, greedy 64 jetons, un seul modèle (3B) : citation et refus sont des effets du
95:    modèle ; `store_oracle` peut plafonner et masquer l'écart avec `relecture`.
96: 5. Le magasin ne garde aucun texte : il dépend des offsets et de l'empreinte SHA-256 de la
97:    source ; une sour
… [1265 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r22-store.json'))\nfor arm, rows in d['details'].items():\n print('\\n##', arm, 'sample keys:', list(rows[0]))\n print(json.dumps(rows[0], ensure_ascii=False)[:800])\nprint('\\nORACLE FAILS:')\nfor r in d['details']['store_oracle' … [146 caractères tronqués]`

  ```
## relecture sample keys: ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'section_attendue', 'region_section', 'region_contient_fait', 'id', 'entree_jetons', 'sortie', 'region_id']
{"correct": true, "citation": 2, "citation_juste": true, "code_invente": false, "refus": false, "codes_vus": ["MA-279"], "section_attendue": 2, "region_section": 2, "region_contient_fait": true, "id": "doc00", "entree_jetons": 122, "sortie": "MA-279 (section 2)", "region_id": "doc00#s02#p0012"}

## sans_store sample keys: ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'section_attendue', 'region_section', 'region_contient_fait', 'id', 'entree_jetons', 'sortie', 'region_id']
{"correct": false, "citation": 4, "citation_juste": false, "code_invente": false, "refus": true, "codes_vus": [], "section_attendue": null, "region_section": null, "region_contient_fait": false, "id": "doc00", "entree_jetons": 100, "sortie": "(inconnu) (section 4)", "region_id": null}

## store_aleatoire sample keys: ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'section_attendue', 'region_section', 'region_contient_fait', 'id', 'entree
… [2196 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r22-store.json'))\nfor arm, rows in d['details'].items():\n ks=[k for k in rows[0] if any(s in k.lower() for s in ['jeton','token','cout','sortie','prompt'])]\n print(arm, ks)\n for r in rows[:2]:\n  print({k:r.get(k) for k in ks} … [63 caractères tronqués]`

  ```
relecture ['entree_jetons', 'sortie']
{'entree_jetons': 122, 'sortie': 'MA-279 (section 2)'}
{'entree_jetons': 122, 'sortie': 'le code du sceau de la maison est VE-675. (section 2)'}
sans_store ['entree_jetons', 'sortie']
{'entree_jetons': 100, 'sortie': '(inconnu) (section 4)'}
{'entree_jetons': 100, 'sortie': '(inconnu) (section 4)'}
store_aleatoire ['entree_jetons', 'sortie']
{'entree_jetons': 197, 'sortie': 'inconnu (section 5)'}
{'entree_jetons': 122, 'sortie': 'inconnu (section N)'}
store_oracle ['entree_jetons', 'sortie']
{'entree_jetons': 352, 'sortie': 'Le code du sceau de la maison est MA-279 (section 6)'}
{'entree_jetons': 479, 'sortie': 'Le code du sceau de la maison est VE-675 (section 2).'}
closed_book ['entree_jetons', 'sortie']
{'entree_jetons': 100, 'sortie': '(inconnu) (section 4)'}
{'entree_jetons': 100, 'sortie': '(inconnu) (section 4)'}
full2 ['entree_jetons', 'sortie']
{'entree_jetons': 5578, 'sortie': 'LF-233 (section 3)'}
{'entree_jetons': 4478, 'sortie': 'SA-503 (section 3)'}
  ```

### 🤖 Assistant

⏵ Vérification exhaustive des compteurs, ratios et du JSON strict

- **bash** `{"command": "python3 - <<'PY'\nimport json, math\np='reports/r22-store.json'\nraw=open(p,encoding='utf-8').read()\ndef bad(x): raise ValueError('non-finite '+x)\nd=json.loads(raw, parse_constant=bad)\nprint('schema', d['schema'], 'version', d['version'], 'date', d['date'])\nprint('conditions', d['di … [2465 caractères tronqués]`

  ```
schema drave.r22-store version 1 date 2026-12-19
conditions ['relecture', 'sans_store', 'store_aleatoire', 'store_oracle', 'closed_book', 'full2']
relecture n= 30 {'correct': 30, 'citation_juste': 30, 'code_invente': 0, 'refus': 0, 'region_contient_fait': 30, 'jetons_moy': 122.1}
sans_store n= 30 {'correct': 0, 'citation_juste': 0, 'code_invente': 0, 'refus': 30, 'region_contient_fait': 0, 'jetons_moy': 100.0}
store_aleatoire n= 30 {'correct': 0, 'citation_juste': 24, 'code_invente': 0, 'refus': 30, 'region_contient_fait': 0, 'jetons_moy': 154.3}
store_oracle n= 30 {'correct': 29, 'citation_juste': 22, 'code_invente': 0, 'refus': 0, 'region_contient_fait': 30, 'jetons_moy': 485.7}
closed_book n= 30 {'correct': 0, 'citation_juste': 0, 'code_invente': 0, 'refus': 30, 'region_contient_fait': 0, 'jetons_moy': 100.0}
full2 n= 30 {'correct': 4, 'citation_juste': 3, 'code_invente': 26, 'refus': 0, 'region_contient_fait': 30, 'jetons_moy': 4823.4}
CPU recuperation: {'n': 30, 'reussis': 30, 'taux': 1.0}
borne_50: {'max_docs': 4, 'max_regions': 630, 'depassements': 0, 'evictions': 46, 'bornes_ok': True, 'document_courant_relisible': True, 'premier_document_evince': True, 'sans_texte_stocke':
… [1006 caractères tronqués]
  ```

- **bash** `{"command": "test ! -e reports/rapport-r22-memoire-episodique.md && echo 'md absent OK'; test ! -e reports/r22-memoire-episodique.json && echo 'json absent OK'; git status --short -- reports/r22-store.json reports/rapport-r22-store.md work/r22-store/preregistrement.md docs/pilotage/backlog/R22-memoi … [166 caractères tronqués]`

  ```
md absent OK
json absent OK
?? reports/r22-store.json
  ```

### 🤖 Assistant

⏵ Exécution du contrôle CPU `--unite` pour confirmer bornes et récupération

- **bash** `{"command": "python3 tools/r22_store.py --unite 2>&1 | tail -80", "description": "Run deterministic CPU unit check", "timeoutMs": 120000}`

  ```
[unite] 30 documents · 12 sections · 6 bras
régions : 3910 phrases · disjointes=True · empreintes=True · couverture=True · fait en §2=30/30
magasin : 50 docs simulés · max 4 docs / 630 régions (bornes 4/640) · évictions=46 · bornes_ok=True · sans_texte=True
éviction : FIFO évince doc0=True · LRU garde doc0 et évince doc1=True · borne N régions=True
récupération : 30/30 = 1.000 (seuil 0.80) · ok=True
coûts caractères moyens : relecture=116 · sans_store=51 · store_aleatoire=234 · store_oracle=1364 · closed_book=51 · full2=16595
contrôles négatifs : sans_store_prompt_sans_code=True · closed_book_prompt_sans_code=True · sans_store_closed_book_identiques=True · store_aleatoire_regions_contenant_fait=0 · store_oracle_contient_fait=30 · full2_contient_fait=30 · relecture_contient_fait=30 · oracle_plus_long_et_distinct=True · magasin_vide_refuse=True · empreinte_alteree_refusee=True · meme_region_relue_identique=True · document_evince_injoignable=True · sans_texte_stocke=True · bornes_50_documents=True
contrôles : tous verts
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche finale R2.2 et du JSON résumé strict

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-memoire-episodique.md", "content": "# R2.2 — Mémoire épisodique et relecture : fiche de résultat\n- **Chiffre** — Relecture : **100 % correct et 100 % citation juste (30/30)**, 0 code inventé, 0 refus, **122,1 jetons  … [12110 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r22-memoire-episodique.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Génération du JSON résumé strict et validation des deux livrables

- **bash** `{"command": "python3 - <<'PY'\nimport json\nsrc='reports/r22-store.json'\nout='reports/r22-memoire-episodique.json'\ndef bad(x): raise ValueError('non-finite '+x)\nwith open(src, encoding='utf-8') as f:\n    d=json.load(f, parse_constant=bad)\nr=d['resume']\noracle_fail=[x for x in d['details']['sto … [3924 caractères tronqués]`

  ```
écrit reports/r22-memoire-episodique.json octets 6495 clés ['schema', 'version', 'date', 'ligne', 'source', 'source_schema', 'source_version', 'dispositif', 'resume', 'couts', 'controles_cpu', 'verdict', 'limites']
verdict ok: {'recuperation_cpu': {'seuil': 0.8, 'observe': 1.0, 'ok': True}, 'principal_relecture_correct': {'seuil': 0.6, 'observe': 1.0, 'ok': True}, 'gain_vs_closed_book': {'seuil': 0.3, 'observe': 1.0, 'ok': True}, 'gain_vs_store_aleatoire': {'seuil': 0.3, 'observe': 1.0, 'ok': True}, 'oracle_borne_haute': {'attendu': 'store_oracle.correct >= relecture.correct', 'observe': 0.9667, 'relecture': 1.0, 'ok': False, 'alerte': True}}
échec oracle: {'doc_id': 'doc27', 'sortie': '(section 1)', 'citation': 1, 'section_attendue': 2, 'codes_vus': [], 'refus': False, 'entree_jetons': 822}
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('reports/rapport-r22-memoire-episodique.md')\nlines=p.read_text(encoding='utf-8').splitlines()\nprint('lignes md:', len(lines))\nfor i,l in enumerate(lines[:10],1):\n print(i, l[:150])\nprint('première ligne vide:', next((i for i,l in e … [104 caractères tronqués]`

  ```
lignes md: 72
1 # R2.2 — Mémoire épisodique et relecture : fiche de résultat
2 - **Chiffre** — Relecture : **100 % correct et 100 % citation juste (30/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `c
3 - **Mesure** — Commande pré-enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json` → JSON strict `re
4 - **Dispositif** — 30 documents synthétiques R21 (12 sections, fait en §2, 5 distracteurs dont 2 quasi-appariements), Qwen2.5-3B-Instruct bf16, greedy
5 - **Contrôle négatif** — `closed_book` et `sans_store` : 0/30 correct, 30/30 refus (aucune fuite) ; `store_aleatoire` : 0/30 correct, 0/30 région cont
6 - **Ce qui pourrait le rendre faux** — Documents synthétiques et une seule question ; avantage BM25 de longueur (la phrase du fait est la plus courte 
7 - **Tableau comparatif** — Six bras, 30 documents par bras ; résultats complets au § 1 ci-dessous (correct, citation, code inventé, refus, jetons).
8 - **Contrôles** — `--unite` : 30/30 récupération (1,000 ≥ 0,80), 3 910 régions disjointes et empreintes valides ; borne 50 documents simulés : max 4 d
9 - **Limites** — Pas de second modèle ni de seconde gr
… [275 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final des livrables, des liens et de l'absence de modification

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, re\nfrom pathlib import Path\ndef bad(x): raise ValueError('non-finite '+x)\nd=json.load(open('reports/r22-store.json',encoding='utf-8'), parse_constant=bad)\ns=json.load(open('reports/r22-memoire-episodique.json',encoding='utf-8'), parse_constant=bad) … [1020 caractères tronqués]`

  ```
JSON strict OK: 6 bras, 180 lignes de détail, resume et controles identiques
liens md OK: 6 | 10 premières lignes non vides: True
couts_ok: True | alerte_oracle: True | echec: doc27
  ```

- **bash** `{"command": "git status --short -- reports/rapport-r22-memoire-episodique.md reports/r22-memoire-episodique.json reports/r22-store.json reports/rapport-r22-store.md work/r22-store/preregistrement.md docs/pilotage/backlog/R22-memoire-episodique.md; echo '--- diff sources suivies ---'; git diff --stat … [180 caractères tronqués]`

  ```
?? reports/r22-memoire-episodique.json
?? reports/r22-store.json
?? reports/rapport-r22-memoire-episodique.md
--- diff sources suivies ---
  ```

### 🤖 Assistant

⏵ Transmission du résultat au parent et déclaration des livrables

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.2 — fiche finale et JSON résumé créés, aucun fichier existant modifié, aucun commit.\n\nFichiers :\n- reports/rapport-r22-memoire-episodique.md (10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le ren … [1825 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

- **present** `{"files": [{"path": "reports/rapport-r22-memoire-episodique.md", "description": "Fiche de résultat finale R2.2 — mémoire épisodique et relecture"}, {"path": "reports/r22-memoire-episodique.json", "description": "Résumé JSON strict dérivé de reports/r22-store.json"}]}`

  ```
Presented reports/rapport-r22-memoire-episodique.md
Presented reports/r22-memoire-episodique.json
  ```

### 🤖 Assistant

⏵ Fiche R2.2 et JSON résumé livrés, contrôles verts
1. fait — relecture 30/30 correct/citation (100 %), 0 inventé, 0 refus, 122,1 j ; sans_store/closed_book 0 %/100 % refus ; aléatoire 0 % correct, 80 % citation ; oracle 96,7 % (échec doc27), 73,3 % citation ; full2 13,3 %, 86,7 % inventé, 4 823,4 j ; verdict positif, alerte oracle.
2. fichiers — `reports/rapport-r22-memoire-episodique.md`, `reports/r22-memoire-episodique.json` (source `reports/r22-store.json`).
3. mesure — JSON source (`--mesure --json reports/r22-store.json`), contrôle rejoué `python3 tools/r22_store.py --unite` → `contrôles : tous verts` (30/30 récupération, max 4 docs/630 régions, 46 évictions, FIFO≠LRU) ; validation JSON stricte → 6 bras/180 lignes conformes.
4. contrôle négatif — closed_book/sans_store 30/30 refus, store_aleatoire 0/30 correct, magasin vide et empreinte altérée refusés, document évincé injoignable.
5. ce qui pourrait le rendre faux — documents synthétiques, avantage BM25 de longueur, région=phrase, retrieval lexical scopé doc_id, un modèle/une graine, magasin propre, n=30.
6. limites — non testé : retrieval global non scopé, distracteurs iso-longueur, magasin bruité/mis à jour, multi-questions, gist appris, second modèle/graine, corpus réel ; borne 50 documents simulée CPU.
7. prochaine action — écrire `docs/implantation/memoire-episodique.md`, faire marquer R2.2 et committer par le parent, puis étendre le banc (non scopé, bruité, second modèle/graine).
8. diff d'état — ligne pour en-cours (≤ 60 mots) : R2.2 mesurée : relecture 100 % (30/30) correct/citation, 0 inventé, 0 refus, 122 j ; négatifs sans_store/closed_book 100 % refus, aléatoire 0 % correct ; oracle 96,7 % (échec doc27), full2 13,3 % ; CPU bornes/éviction et récupération 30/30 vertes ; verdict positif avec alerte oracle.
9. commit — aucun.
10. blocage — aucun.

