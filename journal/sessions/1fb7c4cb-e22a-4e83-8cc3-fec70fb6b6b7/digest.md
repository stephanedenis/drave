# Session DSH — relecture

- identifiant : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-23 13:17:30
- agent : standard


## Tour 1

### 👤 Utilisateur

révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; le registre est dans `$JOURNAUX/registre.txt` et le verdict se lit par `awk '$2 != 0'` — **jamais** par les marqueurs ni à travers un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
    → [`docs/methode/continuite.md`](docs/methode/continuite.md)

11. **GPU : Drave d'abord, l'agent local en priorité basse.** Un `llama.cpp` **désigné** peut
    servir l'**agent** ; un run lourd de Drave le **préempte** (`serve.sh stop`). Les
    **professeurs** restent à l'API. Garde-fous : `hauru-gpu-guard` (allowlist),
    `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Deux usages de DeepSeek, deux coûts** : **DSH (l'agent)** est un client API, **au plein
    tarif la nuit** ; le **professeur** (`tools/llm/`) l'autre. **Remisée 11:30 → 19:30** :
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

> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le fichier de tâche suffit. Charger « pour être
> complet » coûte et périme.

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

⏵ Reading the roadmap and current state in the Drave repo

I'll start by reading the roadmap and current state documents, then look at the latest experiments.

- **bash** `{"command": "ls -la && echo \"---\" && wc -l docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md 2>/dev/null", "description": "List root and check doc sizes"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane   774 16 nov 03:32 .
drwxr-xr-x. 1 stephane stephane  2574 16 nov 10:32 ..
-rw-r--r--. 1 stephane stephane  9973 23 nov 13:15 AGENTS.md
drwxr-xr-x. 1 stephane stephane   226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane    42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane    56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane  2750 20 nov 23:16 data
drwxr-xr-x. 1 stephane stephane    56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane   138 16 nov 04:02 docs
drwxr-xr-x. 1 stephane stephane    92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane   136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane   220 23 nov 13:17 .git
drwxr-xr-x. 1 stephane stephane    22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane   653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane   225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane  1152 23 nov 07:26 journal
drwxr-xr-x. 1 stephane stephane   100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane   114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane  1272 16 nov 01:44 pyproject.toml
drwxr-xr-x. 1 stephane stephane    64  6 nov 09:52 .pytest_cache
-rw-
… [1322 caractères tronqués]
  ```

- **bash** `{"command": "git log --oneline -25 && echo \"--- STATUS ---\" && git status --short | head -50", "description": "Show recent commits and status"}`

  ```
8c137d90 THÉORIE — LES DEUX ENTROPIES : L'ENTROPIE ALIGNÉE (SUPPORT, BLOCS, ADRESSES) EST UN ARTEFACT DE LA SYMÉTRIE DE PERMUTATION, DE L'INIT ET DE LA BASE ; L'ENTROPIE SPECTRALE EST LA FONCTION, FORCÉE PAR LA DONNÉE — LES QUATRE PROGRAMMES SONT RÉAJUSTÉS
b404eeaf AGENT LOCAL — QWEN3-30B-A3B PILOTE DSH : 5/5 OUTILS COMME LA FRONTIÈRE, 0,42 S CONTRE 1,34 S (3,2×), 52-60 T/S, 32 K SANS TRONCATURE ; LE SOUS-AGENT EST APPELÉ
643f479c A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS PRIVÉ
625c7b89 A6 — LA FRONTIÈRE DE PARETO DÉPARTAGE LES FAMILLES : AUX BUDGETS SERRÉS LES HUBS COÛTENT 3 972 BITS LÀ OÙ LA MAGNITUDE EN DEMANDE ≈ 5 700 (ERREUR 0,72) ; AUX BUDGETS LARGES LA MAGNITUDE EST SEULE ; LE CONSCIENT-DU-COÛT DOMINE LE STRUCTURÉ NAÏF PARTOUT
43316839 A6 — LA MODULARITÉ EST STATISTIQUEMENT CERTAINE ET PRATIQUEMENT FAIBLE (Q DE +0,0046 À +0,0387, z DE +58 À +410, FFN À 0,005) ; L'ÉLAGAGE PAR COMMUNAUTÉS DEVRA ÊTRE COMPARÉ À BITS ÉGAUX
00b8aa14 A6 — LA TOPOLOGIE DES 64 COUCHES SE CONCENTRE À LA FIN (λ₁ PROJETÉ r = +0,52 ; COUCHE 63 À 272,7 CONTRE 125,5) ; LES 
… [4487 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-23, 13 h 35 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: 
7: ## Sessions en cours
8: 
9: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
10: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
11: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
12: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
13: >
14: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
15: 
16: ### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*
17: 
18: - **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
19: - **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le 
… [10403 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, quatre chantiers
2: 
3: > **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N) et le **lecteur** (R).
4: > L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
5: > contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
6: >
7: > **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
8: > [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
9: > [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
10: > dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
11: > [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).
12: 
13: ## Comment lire cette roadmap
14: 
15: - **Les états** : ✅ m
… [50637 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "offset": 410}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
410: **position apprise** verrouille jusqu'à 256 octets (la randomiser fait tomber la PPL de 256 de
411: **14,11** à **3,25**), et au-delà c'est l'**entraînement** qui verrouille, pas le masque (élargir
412: la fenêtre à l'inférence ne récupère rien : 6,13 → 6,37 à 512). R1.1 doit être tenté **avant**
413: R1.2, sur un jeu **décontaminé** (N2.h1).
414: 
415: ### R2 — la mémoire
416: 
417: | # | fonctionnalité | état | porte |
418: |---|---|---|---|
419: | **R2.1** | **mémoire de travail / gist** : état de résumé par section, table d'entités et de faits, tampon en entrée | ⏳ | réponse dont l'indice est en section 2 après lecture de la section 5, **avec citation** ; closed-book échoue |
420: | **R2.2** | **mémoire épisodique / relecture** : store de régions (offsets), KV avec éviction, déclencheur de relecture | ⏳ | la relecture récupère une information que le gist a perdue ; contrôle : sans le store, échec |
421: 
422: **Ce qui bloque** : le négatif de mémoire est établi — le réseau ne retient pas le signal à 8 pas. R2.1 doit donc commencer par
423: le **tampon en entrée
… [10349 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril \"huffman\" --include=\"*.md\" --include=\"*.json\" --include=\"*.py\" --include=\"*.rs\" . | head -40", "description": "Find Huffman references across repo"}`

  ```
./reports/rapport-8bits.md
./run_8bit_perfection.py
./journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md
./journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md
./journal/sessions/42059fde-f06f-4e2c-9a23-8292d887fb6e/digest.md
./journal/sessions/3d5618a0-4e3a-45bb-943d-a72c753fb7da/digest.md
./journal/sessions/f2de810a-b765-444d-b3cc-d8fce1ba2105/digest.md
./journal/sessions/fba448b3-e237-4eb3-b77d-fcbf7da1c93d/rapport.md
./journal/sessions/fba448b3-e237-4eb3-b77d-fcbf7da1c93d/digest.md
./journal/sessions/fe3c05f0-834b-44f2-8739-501865d652c1/digest.md
./journal/sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/digest.md
./journal/sessions/be8f61ed-3c24-4e20-9373-1cb30f8605f6/rapport.md
./docs/theorie/glossaire/03-formats-quantification-encodage.md
./docs/theorie/glossaire/README.md
./docs/theorie/glossaire/entrees/entropie-huffman-inegalite-de-kraft.md
./docs/theorie/glossaire/index.json
./work/rapidocr/venv/lib/python3.13/site-packages/PIL/Image.py
./work/rapidocr/venv/lib/python3.13/site-packages/PIL/JpegImagePlugin.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la journal/2026-11-2*/ 2>/dev/null | tail -20 && echo \"=== recent reports ===\" && ls -lt reports/*.md | head -30", "description": "List recent journal dirs and reports"}`

  ```
drwxr-xr-x. 1 stephane stephane  1152 23 nov 07:26 ..
-rw-r--r--. 1 stephane stephane  1887 22 nov 18:07 attention.md
-rw-r--r--. 1 stephane stephane  1835 22 nov 18:07 distribue.md
-rw-r--r--. 1 stephane stephane  2145 22 nov 18:07 docs.md
-rw-r--r--. 1 stephane stephane  3669 22 nov 18:07 memoire.md
-rw-r--r--. 1 stephane stephane  6783 22 nov 18:07 mesures.md
-rw-r--r--. 1 stephane stephane  3496 22 nov 18:07 modele.md
-rw-r--r--. 1 stephane stephane 11652 23 nov 13:09 moteur.md
-rw-r--r--. 1 stephane stephane 13219 23 nov 07:23 README.md

journal/2026-11-23/:
total 28
drwxr-xr-x. 1 stephane stephane  114 23 nov 13:20 .
drwxr-xr-x. 1 stephane stephane 1152 23 nov 07:26 ..
-rw-r--r--. 1 stephane stephane 2693 23 nov 13:20 distribue.md
-rw-r--r--. 1 stephane stephane 1849 23 nov 13:20 docs.md
-rw-r--r--. 1 stephane stephane 1784 23 nov 13:20 memoire.md
-rw-r--r--. 1 stephane stephane 2530 23 nov 13:20 mesures.md
-rw-r--r--. 1 stephane stephane 2321 23 nov 13:20 outils.md
-rw-r--r--. 1 stephane stephane 5161 23 nov 13:20 README.md
=== recent reports ===
-rw-------. 1 stephane stephane   5743 23 nov 13:17 reports/rapport-agent-local-qwen3.md
-rw-r--r--. 1 stephane stephane 117435 23
… [2506 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -ril \"adress\" --include=\"*.md\" reports/ journal/ | head -30", "description": "Find address-related reports"}`

  ```
reports/rapport-valeur-unaire.md
reports/rapport-8bits.md
reports/bilan-multi-materiel.md
reports/rapport-passage-a-l-echelle.md
reports/rapport-empreinte-memoire.md
reports/rapport-architecture-memoire.md
reports/rapport-engram-etat.md
reports/rapport-v41-mhc.md
reports/rapport-execution-v41.md
reports/rapport-portes-p0-p9.md
reports/rapport-prefill-par-experts.md
reports/archive/rapport-campagne-benefices.md
reports/campagne-benefices/038-35-decouverte-le-registre-des-regions-c11.md
reports/rapport-gpu-topk-selection.md
reports/rapport-granularite-flux.md
reports/rapport-s4-prechargement-moteur.md
reports/rapport-native-service.md
reports/rapport-pannes-nommees.md
reports/rapport-frontieres-phrase.md
reports/rapport-coordination-a.md
reports/rapport-protocole-date.md
reports/rapport-faq-sommaire.md
reports/INDEX.md
reports/rapport-donnees-inventaire.md
reports/rapport-dedup-lignes.md
reports/rapport-indices-semantiques-27b.md
reports/rapport-final-bonsai-ternaire.md
reports/rapport-topologie-64-couches.md
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls src/ && echo \"=== src tree depth2 ===\" && find src -maxdepth 2 -type d | head -40 && echo \"=== drave-core ===\" && ls drave-core/", "description": "Inspect source tree"}`

  ```
bpe_np.py
encoding.py
gguf_min.py
__pycache__
roofline.py
sparsity.py
ternary.py
tiny_model.py
transformer_np.py
=== src tree depth2 ===
src
src/__pycache__
=== drave-core ===
Cargo.lock
Cargo.toml
gpu
README.md
src
target
tests
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-indices-semantiques-27b.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-indices-semantiques-27b.md</path>
<type>file</type>
<content>
1: # Indices sémantiques — la liste afférente est une empreinte de sens, mais elle ne compacte rien
2: 
3: > **En une ligne** : la liste des connexions afférentes d'un neurone de sortie, triée par poids, porte une
4: > **empreinte sémantique faible mais réelle** — 12 % des concepts ont une traduction dans leur top-10 (0 % au
5: > hasard) et 4,9 % de rappel morphologique (0 % au hasard) ; le recouvrement des listes est **5 à 7×** le hasard
6: > pour les paires apparentées. Mais cette
7: > structure est **locale par paire, pas communautaire** (pas de groupes, pas de fenêtre partagée), et elle ne donne
8: > **aucun espace d'indices global** : les couches 15-47 partagent leur profil de colonnes (r ≥ 0,90), la tête de
9: > sortie est **non corrélée** avec elles (r ≈ 0,00).
10: 
11: Ligne de roadmap : **A5** (formats, matériels) ; intersecte **A1** (observer) et **A7** (format sparse).
12: 
13: ## 1. La question
14: 
15: Les indices d'un modèle sont **ensemencés aléatoirement** : la dimension 3994 n'a aucun lien nécessaire avec les
16: données qu'elle porte,
… [14213 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l src/*.py && echo \"=== tools natif ===\" && ls tools/ | grep -i -E \"natif|native|drvm|n0|palier\" | head -40", "description": "List source files and native tools"}`

  ```
85 src/bpe_np.py
  147 src/encoding.py
  157 src/gguf_min.py
   89 src/roofline.py
  138 src/sparsity.py
  189 src/ternary.py
  115 src/tiny_model.py
  142 src/transformer_np.py
 1062 total
=== tools natif ===
corpus_natif.py
distiller_natif.py
drvm_infere.py
drvm.py
drvm_trace.py
entrainer_native.py
entrainer_native_tokens.py
generer_natif.py
gguf_drvm.py
native_cache.py
native_model.py
serveur_natif.py
sft_natif.py
verifier_parite_native.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/deux-entropies.md</path>
<type>file</type>
<content>
1: # Les deux entropies — pourquoi l'ordre des neurones n'a jamais été appris
2: 
3: > **En une ligne** : dans un modèle entraîné, l'entropie mesurée sur les **axes** (le support, les blocs, les
4: > adresses, les listes) est un **artefact** — de la symétrie de permutation, de l'initialisation, et de la base choisie
5: > par l'encodeur. L'entropie **sans coordonnées** (le spectre, le rang) est, elle, une **propriété de la fonction**,
6: > forcée par la donnée. Drave doit donc cesser de *chercher* la première, l'**imposer** quand elle en a besoin, et
7: > s'appuyer sur la seconde.
8: 
9: Ce document est la **théorie** : les chiffres qui la portent vivent dans les fiches, liées au § 9.
10: 
11: ## 1. La question
12: 
13: Sept mesures indépendantes ont trouvé la même chose sur un modèle entraîné : support quasi i.i.d., lignes gaussiennes,
14: aucune localité d'ordre, modularité faible, pas de groupes partagés, adresses presque équiprobables, ordonnancement
15: sans gain. Faut-il en conclure que la donnée est ainsi — ou que le **mode d'apprentissage** ne peut pas prod
… [8811 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/src/tiny_model.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/src/sparsity.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/src/tiny_model.py</path>
<type>file</type>
<content>
1: """
2: Drave — modèle minimal entraînable en numpy pur (aucune dépendance ML).
3: 
4: But : disposer d'un modèle *réellement appris* (pas aléatoire) pour tester si la
5: quantification ternaire / multi-bits préserve sa fonction.
6: 
7: Tâche synthétique : un « professeur » (MLP aléatoire figé) étiquette des vecteurs
8: gaussiens en 10 classes ; l'« élève » (MLP 32→64→10) apprend à reproduire ces
9: étiquettes. On mesure ensuite la dégradation due à la quantification des poids.
10: """
11: 
12: from __future__ import annotations
13: 
14: import numpy as np
15: 
16: 
17: # --------------------------------------------------------------------------- #
18: # Données
19: # --------------------------------------------------------------------------- #
20: 
21: 
22: def make_dataset(n: int, d_in: int = 32, n_class: int = 10, seed: int = 0,
23:                  teacher_seed: int = 1234):
24:     """Étiquettes produites par un professeur **non linéaire figé**.
25: 
26:     ⚠️ Le professeur dépend de `teacher_seed` (constant), PAS de `seed` : sans cela
27:     les jeux d'entraînement e
… [4183 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/src/sparsity.py</path>
<type>file</type>
<content>
1: """
2: Drave — élagage, densité et coût des encodages « par événement ».
3: 
4: Question posée : un modèle quantifié peut-il être élagué assez pour qu'une
5: approche par événement (on ne traite que les non-nuls) soit rentable ?
6: 
7: Tout se ramène à une seule grandeur : le **coût en bits par poids**, sachant
8: qu'un poids ternaire non nul ne porte qu'un **signe** (1 bit) — l'information
9: est dans le fait qu'il soit non nul, pas dans sa valeur.
10: 
11: Encodages comparés, d = densité (fraction de poids non nuls) :
12: 
13:   dense 2 bits        2 b/poids          (codes 00=0, 01=+1, 10=-1)
14:   bitmap + signe      1 + d b/poids      (1 b/poids pour le bitmap, + 1 b par non-nul)
15:   CSR plat            34·d b/poids       (indice 32 b + signe 1 b, arrondi)
16:   CSR bloc 16 bits    17·d b/poids
17:   N:M structuré       (m + n)/m b/poids  (masque + signes, positions implicites)
18: 
19: Le « bitmap + signe » est le seul encodage événementiel qui **domine** le dense :
20: il est égal à 2 b/poids en densité 100 % et strictement meilleur en dessous.
21: """
22: 
23: from 
… [4822 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/entrainer_native.py tools/drvm.py tools/native_model.py tools/generer_natif.py tools/distiller_natif.py tools/corpus_natif.py 2>/dev/null && echo \"=== portes ===\" && ls tools/porte-*.sh | head -50", "description": "Chec … [31 caractères tronqués]`

  ```
181 tools/entrainer_native.py
  396 tools/drvm.py
  220 tools/native_model.py
   78 tools/generer_natif.py
  121 tools/distiller_natif.py
   90 tools/corpus_natif.py
 1086 total
=== portes ===
tools/porte-a2.6-experts.sh
tools/porte-adaptateur-sortie.sh
tools/porte-audit-drapeaux.sh
tools/porte-b1110-hybride.sh
tools/porte-balayage.sh
tools/porte-banc-performance.sh
tools/porte-bloc-code.sh
tools/porte-bloc-linguistique.sh
tools/porte-bloc-maths.sh
tools/porte-bloc-tableaux.sh
tools/porte-budget.sh
tools/porte-bus.sh
tools/porte-bus-socket.sh
tools/porte-c4-retard.sh
tools/porte-cerveau.sh
tools/porte-cic.sh
tools/porte-consolidation.sh
tools/porte-coupe.sh
tools/porte-cycle-c2.sh
tools/porte-deepseek.sh
tools/porte-delais.sh
tools/porte-diff-couche.sh
tools/porte-document.sh
tools/porte-echange-experts.sh
tools/porte-episodique.sh
tools/porte-etat.sh
tools/porte-flux.sh
tools/porte-fusion.sh
tools/porte-gain.sh
tools/porte-greffe.sh
tools/porte-harnais-invariants.sh
tools/porte-homeostasie.sh
tools/porte-horloge.sh
tools/porte-indice.sh
tools/porte-jeux.sh
tools/porte-jumeaux.sh
tools/porte-lecteur.sh
tools/porte-lecture.sh
tools/porte-m5-brouillon.sh
tools/porte-melange.sh
tools/
… [267 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,80p tools/drvm.py", "description": "Read DRVM format head"}`

  ```
#!/usr/bin/env python3
"""drvm.py — DRVM v0, le conteneur natif du modèle Drave.

DRVM n'est pas un GGUF amélioré : c'est un conteneur de **graphe** et de **blocs**.
Le manifeste porte les blocs, les ports, les routes, les têtes, le pont et la
cellule de pensée ; le payload porte les tenseurs alignés, lisibles par bloc et
mmap-ables. Le lecteur refuse une version ou un type de bloc qu'il ne connaît pas.

Structure :
  en-tête 92 o (magie, version, tailles, offsets, deux SHA-256)
  manifeste JSON canonique, aligné sur 64 o
  payload de tenseurs, chaque tenseur aligné sur 64 o

CLI :
  python3 tools/drvm.py inspect MODELE.drvm
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mmap
import os
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MAGIC = b"DRVM"
VERSION = 0
ALIGNEMENT = 64
HEADER = struct.Struct("<4sHH I Q Q 32s 32s")  # 92 octets
BLOCS_CONNUS = {
    "input", "local_mixer", "sparse_ffn", "state", "early_head",
    "thought", "bridge", "output",
}
SECTIONS = ("model", "graph", "tensors", "execution")

# Les clés sont des listes FERMÉES : une clé inconnue est refusée, jamais ignorée
… [1983 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/entrainer_native.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/entrainer_native.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """entrainer_native.py — entraînement de base de `drave-n0`.
3: 
4: Ce n'est que le **prochain octet** : les pertes locales, les têtes précoces, la
5: pensée et le pont viendront après. Le but est de mesurer la PPL du modèle natif
6: et de produire un DRVM lisible par le moteur.
7: """
8: from __future__ import annotations
9: 
10: import argparse
11: import json
12: import math
13: import pathlib
14: import random
15: import time
16: 
17: import torch
18: import torch.nn.functional as F
19: 
20: from tools.native_model import NativeConfig, NativeModel, exporter_drvm
21: from tools.vdc import departs_vdc
22: 
23: 
24: def charger(chemin: str) -> torch.Tensor:
25:     b = pathlib.Path(chemin).read_bytes()
26:     if len(b) < 100_000:
27:         raise SystemExit(f"{chemin} : corpus trop court")
28:     # Octets -> tenseur uint8 SANS liste Python : `torch.tensor(list(b))` coûte ~8 octets
29:     # par octet de corpus (~55 Go pour 6,9 Go). frombuffer partage la mémoire ; le .long()
30:     # se fait dans `lot`, par lot, jamais sur le corpus ent
… [9045 caractères tronqués]
  ```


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
… [10322 caractères tronqués]
  ```

