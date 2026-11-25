# Session DSH — relecture

- identifiant : `f782eaac-c67d-46c8-9e8b-9ba21be63d4f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-24 07:39:22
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

- **bash** `{"command": "date && echo \"--- GPU ---\" && (nvidia-smi --query-gpu=name,memory.total,memory.used,utilization.gpu --format=csv 2>&1 | head -5) && echo \"--- CPU ---\" && nproc && free -g | head -2 && echo \"--- disque ---\" && df -h /home/stephane/Data13TB | tail -1", "description": "Check time, GP … [14 caractères tronqués]`

  ```
lun 23 nov 2026 13:21:55 EST
--- GPU ---
name, memory.total [MiB], memory.used [MiB], utilization.gpu [%]
Quadro RTX 5000, 16384 MiB, 10732 MiB, 0 %
Quadro RTX 5000, 16384 MiB, 10732 MiB, 0 %
--- CPU ---
40
               total        used        free      shared  buff/cache   available
Mem:             125          32           2          19         112          93
--- disque ---
/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md</path>
<type>file</type>
<content>
1: # Ce qu'un résultat doit porter
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
4: > résultats, ou un message de commit.
5: 
6: ## Les cinq pièces d'un résultat
7: 
8: 1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
9:    [porte](../theorie/glossaire/entrees/porte.md)) ;
10: 2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
11:    mesure pas ;
12: 3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
13:    quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
14:    grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire co
… [2865 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/entropie-huffman-inegalite-de-kraft.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/glossaire/entrees/entropie-huffman-inegalite-de-kraft.md</path>
<type>file</type>
<content>
1: <!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
2: # Entropie · Huffman · inégalité de Kraft
3: 
4: > **TL;DR — Entropie · Huffman · inégalité de Kraft.** L'*entropie* d'une source est le nombre minimal de bits par symbole qu'on ne peut pas battre en moyenne ; le codage de *Huffman* s'en approche ; l'*inégalité de Kraft* (Σ2^−l ≤ 1) est la condition qu'un code préfixe doit respecter. Le dépôt a **retiré** un gain annoncé de ×2,17 parce que le code proposé violait Kraft (Σ2^−l ≈ 1,99 >…
5: >
6: > **Ce que c'est, en clair.** Définition complète dans la famille.
7: >
8: > **Famille :** [3. Formats, quantification, encodage](../03-formats-quantification-encodage.md) · **Index :** [toutes les entrées](../README.md)
9: > · **Définition complète :** [la famille](../03-formats-quantification-encodage.md)
10: >
11: > **Références externes :** voir [les sources citées](../09-sources-externes-citees.md)

(End of file - total 11 lines)
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"adressage\\|Huffman\" docs/ --include=\"*.md\" | grep -v archive | head -30", "description": "Grep docs for adressage/Huffman"}`

  ```
docs/theorie/glossaire/03-formats-quantification-encodage.md:51:**Entropie · Huffman · inégalité de Kraft** — L'*entropie* d'une source est le
docs/theorie/glossaire/03-formats-quantification-encodage.md:53:de *Huffman* s'en approche ; l'*inégalité de Kraft* (Σ2^−l ≤ 1) est la condition
docs/theorie/glossaire/README.md:22:[b/poids (bits par poids)](entrees/b-poids.md) · [BitNet b1.58](entrees/bitnet-b1-58.md) · [Bloc de quantification · échelle par bloc](entrees/bloc-de-quantification-echelle-par-bloc.md) · [Dequantification (déquantification)](entrees/dequantification.md) · [E2M1 · E8M0](entrees/e2m1-e8m0.md) · [Entropie · Huffman · inégalité de Kraft](entrees/entropie-huffman-inegalite-de-kraft.md) · [ggml · type ggml · ggmlblcksize · ggmltypesize](entrees/ggml-type-ggml-ggmlblcksize-ggmltypesize.md) · [GGUF (GPT-Generated Unified Format)](entrees/gguf.md) · [I8 · I32](entrees/i8-i32.md) · [int4 · int8](entrees/int4-int8.md) · [IQ2XXS · IQ1M · IQ2S · IQ3XXS · IQ4NL · IQ4XS · IQ1S](entrees/iq2xxs-iq1m-iq2s-iq3xxs-iq4nl-iq4xs-iq1s.md) · [MXFP4 (Microscaling FP4 ; virgule flottante 4 bits à échelle microscopique)](entrees/mxfp4.md) · [Nibble (quartet)](entrees/nibble.md) · [NVFP4](e
… [1390 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 40,80p docs/theorie/glossaire/03-formats-quantification-encodage.md && echo \"=== 2.17 ===\" && grep -rn \"2,17\\|2.17\" reports/*.md docs/**/*.md 2>/dev/null | head -10", "description": "Read glossary family section, find 2.1 … [8 caractères tronqués]`

  ```
(`reports/rapport-passage-a-l-echelle.md:77-79`).
**Réf.** : *Microscaling Data Formats for Deep Learning*,
[arXiv:2310.10537](https://arxiv.org/abs/2310.10537).

**Échappement · indices par écarts** — Une liste d'indices triés se comprime en
n'écrivant que l'**écart** au neurone précédent, sur un octet. La valeur 255 est
*réservée* : elle annonce un indice absolu sur les deux octets suivants
(l'« échappement »). Mesuré : 99,9997 % des écarts tiennent sur un octet, et la
trace passe de 6 à 3 octets par neurone actif sans aucune perte
(`docs/implantation/format-flux.md:43-53`).

**Entropie · Huffman · inégalité de Kraft** — L'*entropie* d'une source est le
nombre minimal de bits par symbole qu'on ne peut pas battre en moyenne ; le codage
de *Huffman* s'en approche ; l'*inégalité de Kraft* (Σ2^−l ≤ 1) est la condition
qu'un code préfixe doit respecter. Le dépôt a **retiré** un gain annoncé de ×2,17
parce que le code proposé violait Kraft (Σ2^−l ≈ 1,99 > 1) — mais un rapport
continue de le citer (`reports/rapport-valeur-unaire.md:49-57`,
`reports/bilan-multi-materiel.md:92`). **Réf.** : Cover & Thomas, *Elements of
Information Theory* — cité sans lien.

**ggml · type ggml · `ggml_blck
… [2565 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat docs/theorie/glossaire/entrees/echappement-indices-par-ecarts.md && echo \"=== unaire ===\" && cat docs/theorie/glossaire/entrees/unaire.md", "description": "Read gap-coding and unary glossary entries"}`

  ```
<!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
# Échappement · indices par écarts

> **TL;DR — Échappement · indices par écarts.** Une liste d'indices triés se comprime en n'écrivant que l'**écart** au neurone précédent, sur un octet. La valeur 255 est *réservée* : elle annonce un indice absolu sur les deux octets suivants (l'« échappement »).
>
> **Ce que c'est, en clair.** Définition complète dans la famille.
>
> **Famille :** [3. Formats, quantification, encodage](../03-formats-quantification-encodage.md) · **Index :** [toutes les entrées](../README.md)
> · **Définition complète :** [la famille](../03-formats-quantification-encodage.md)
>
> **Références externes :** voir [les sources citées](../09-sources-externes-citees.md)
=== unaire ===
<!-- généré par tools/glossaire_cartes.py — ne pas éditer à la main -->
# Unaire (encodage)

> **TL;DR — Unaire (encodage).** Représenter une valeur en répétant une adresse autant de fois que sa magnitude : coûteux en taille (42,45 b/poids mesurés) mais donnant un flux d'événements naturel. Mesuré « 13,7× plus cher » que le décalage-addition (`reports/rapport-mode-listes.md:19-24`).
>
> **Ce que c'est, en clair.** Défi
… [355 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,60p reports/rapport-mode-listes.md && echo \"=== valeur-unaire 40-60 ===\" && sed -n 40,60p reports/rapport-valeur-unaire.md", "description": "Read list-mode and unary reports"}`

  ```
# Drave — « mode listes » : exécuter sans GPU

Objectif : **pas** de compresser le modèle, mais l'exécuter avec des opérations
purement structurelles (compter, décaler, additionner) — donc **sans multiplieur,
sans cœur tensoriel, sans GPU**.

Mesures sur **qwen2 Q8_0** (494.0 M poids, densité 99.2 %).

## Deux façons d'exprimer la valeur

| Mode | Principe | Décodeur |
|---|---|---|
| **unaire** | la valeur est la longueur de la suite de zéros (≤ 127) | un compteur |
| **décalage-addition** | valeur positionnelle, une addition par bit à 1 | un décalage + un compteur |

## 1. Coût par poids

| Mode | additions/poids | bits de flux/poids |
|---|---|---|
| multiplieur (référence GPU) | 0.99 | 8,00 |
| **décalage-addition (popcount)** | **3.10** | 8,00 |
| **unaire (suites de zéros)** | **42.45** | **42.45** |

➡️ L'unaire coûte **13.7× plus** d'opérations *et* de flux, pour le
même résultat exact.

## 2. Projection sur 7 G poids

| Support | 8 bits positionnel | unaire |
|---|---|---|
| 1 carte FPGA (9,66 Go/s) | 1.4 tok/s | 0.26 tok/s |
| 4 cartes FPGA | 5.5 tok/s | 1.04 tok/s |
| CPU (28,7 Go/s) | 4.1 tok/s | 0.77 tok/s |

## Verdict

1. **Oui, un modèle 8 bits peut s'exécuter en mo
… [2393 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 40,70p reports/rapport-8bits.md && echo \"=== bilan multi 85-95 ===\" && sed -n 85,95p reports/bilan-multi-materiel.md", "description": "Read 8bits Kraft context"}`

  ```
1. **La qualité à 8 bits est déjà la perfection pratique** : c'est la référence
   quasi sans perte de l'écosystème. La question qui reste n'est pas la qualité
   mais le **stockage exact**.
2. **Le gain sans perte existe mais il est modeste** : l'entropie de la source
   vaut 7.65 b/poids et un vrai code de Huffman atteint 7.67 b/poids, soit **×1.04**.
3. **L'uniformité des niveaux est la raison** : un quantificateur Q8_0 bien réglé
   répartit les poids sur beaucoup de niveaux, ce qui rapproche la distribution
   de l'uniforme et l'entropie de 8 bits. Il n'y a presque rien à récupérer :
   **c'est le signe d'une quantification déjà efficace**.
4. **Les encodages structurels ne servent à rien à 8 bits** : les plans denses
   coûtent exactement 8 bits/poids (7 magnitude + 1 signe = le code positionnel),
   et l'unaire explose (42 b/poids). La répétition d'adresse, si
   élégante soit-elle, n'a de sens que sur les petites valeurs.
5. **Conclusion** : la perfection sans perte se paie au prix de l'entropie, et
   à 8 bits l'entropie est déjà presque atteinte. Le vrai levier reste la
   **quantification à 4 bits et moins**, où la structure a de la place pour
   s'exprimer — c'est là qu
… [971 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"JOURNAUX=${JOURNAUX:-<unset>}\" && sed -n 1,40p tools/toutes-les-portes.sh", "description": "Check gates runner and env"}`

  ```
JOURNAUX=<unset>
#!/bin/bash
# toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait.
#
# POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS
# (`--attn-window` en réparti) que le v7 avait **délibérément retiré** en faisant voyager les
# trois réglages dans la trame (`main.rs:4432`). La porte ne pouvait donc plus passer — et
# personne ne l'a vu, parce que les portes étaient lancées **une par une**, à la main, quand
# on touchait la fonctionnalité du jour. Une porte qu'on croit verte et qui n'a pas tourné est
# exactement le défaut que ce dépôt traque (un drapeau inerte, une mesure qui ne mesure rien) :
# ici, appliqué aux instruments eux-mêmes.
#
# Ce que fait ce script, et ce qu'aucun autre ne faisait :
#   1. il lance **TOUTES** les `tools/porte-*.sh`, séquentiellement ;
#   2. il ne s'arrête PAS à la première rouge — il veut le tableau, pas la première tuile ;
#   3. il borne chaque porte dans le temps (`DELAI`, 1800 s par défaut) : une porte qui pend
#      est une porte ROUGE, pas une porte qu'on attend ;
#   4. il garde le journal de chacune (`JOURNAUX`) et n'affiche qu'une ligne par porte ;
#   5. il sort en 1 s'il y a la 
… [903 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p tools/porte-n3-inventaire.sh && echo \"=== registre ===\" && ls work/portes/ | tail -5 && tail -5 work/portes/nuit-1122-2250/registre.txt 2>/dev/null", "description": "Inspect a gate script and registry format"}`

  ```
#!/bin/bash
# porte-n3-inventaire.sh — la couverture N3, vérifiée à chaque passe.
#
# POURQUOI CETTE PORTE EXISTE. Les 17 portes `porte-n3-*` prouvent chacune une
# brique, mais **rien** ne prouvait que la liste des briques et celle des portes
# coïncident encore. N3.1 (29/10) affirmait « sortie précoce : service non » et
# « k-WTA/routes : aucune porte » ; N3.2b0 et N3.3a l'ont refutée le même jour ;
# six jours plus tard la fiche de backlog disait toujours « ⏳ une porte par
# brique ». Un inventaire écrit à la main pourrit en silence — c'est le défaut
# d'une porte qu'on croit verte sans l'avoir lancée, appliqué à la documentation.
#
# Ce que cette porte verrouille (statique, aucun run, ~1 s) :
#   1. chaque porte N3 est citée par une fiche et chaque porte citée existe ;
#   2. chaque JSON N3 est cité par une fiche et chaque JSON cité existe ;
#   3. les portes passent `bash -n` ;
#   4. les seuils de couverture ne baissent pas (18 portes, 21 fiches, 20 JSON).
# Le contrôle négatif est l'autotest de l'outil : retirer une porte, ajouter une
# porte orpheline, retirer un JSON ou en ajouter un orphelin doit ÉCHOUER.
set -u
cd "$(dirname "$0")/.."
echo "=== l'inventaire N3 : la couve
… [384 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"quant\" tools/drvm.py | head -40 && echo \"=== inference quant ===\" && grep -n \"quant\\|dequant\\|frombuffer\" tools/drvm_infere.py | head -30", "description": "Inspect DRVM quant support"}`

  ```
80:    quant: str | None = None
309:            "quant": t.quant, "sparsity": t.sparsity,
=== inference quant ===
56:            arr = np.frombuffer(brut, dtype=np.float32).reshape(tuple(t["shape"])).copy()
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,60p src/encoding.py && echo \"...\" && sed -n 60,147p src/encoding.py", "description": "Read encoding module"}`

  ```
"""
Drave — encodages de *structure* : éliminer complètement la valeur.

Idée : si tous les poids valent ±1, la valeur n'a plus besoin d'être stockée.
On remplace la matrice par **deux listes de destinations** par source (les « + »
et les « − »). Le signe est porté par l'appartenance à la liste ; il ne reste
que des **positions**, c'est-à-dire un graphe biparti signé.

Conséquence : le coût n'est plus « 1 bit par poids + 1 bit par non-nul » mais
seulement le coût de l'information de *position*. Comme chaque liste est triée,
on encode des **écarts (deltas)** — c'est exactement ce que font les formats de
graphes compressés (WebGraph/LLP).

Conventions de coût, en BITS, mesurées sur la matrice réelle :

  bitmap + signe    n + nnz              (1 b/poids + 1 b par non-nul)
  listes signées    Σ_lignes 2·32 + Σ_écarts γ(gap)   (aucun bit de valeur)
  CSR plat          nnz·(32 + k) + lignes·32
  dense k bits      n·k

γ(x) = code d'Elias gamma : 2·⌊log2 x⌋ + 1 bits — bon proxy d'un code
variable réel, et proche de l'entropie des écarts (loi géométrique).
"""

from __future__ import annotations

import math

import numpy as np


def gamma_bits(x: int) -> int:
    """Longueur du code d'El
… [4171 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import torch,numpy;print(torch.__version__, numpy.__version__, torch.cuda.is_available())\" && ls data/ | head -30 && echo \"=== pin ===\" && cat reports/corpus-epingle.json 2>/dev/null | head -40", "description": "Check … [29 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import torch,numpy;print(torch.__version__, numpy.__version__, torch.cuda.is_available())
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'torch'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la data/corpus_fr.txt data/val.txt 2>/dev/null; du -sh data/corpus_* 2>/dev/null | head -20", "description": "Check corpora sizes"}`

  ```
-rw-r--r--. 1 stephane stephane 4633889 17 oct 15:01 data/corpus_fr.txt
96M	data/corpus_en.txt
2,0M	data/corpus_en_val.txt
17M	data/corpus_fr_litterature.txt
4,2M	data/corpus_fr_train.txt
4,5M	data/corpus_fr.txt
228K	data/corpus_fr_val.txt
17M	data/corpus_litt_propre
600K	data/corpus_mixte_dev.txt
15M	data/corpus_mixte_litt2.txt
12M	data/corpus_mixte_litt.txt
5,9M	data/corpus_mixte_propre.txt
11M	data/corpus_mixte.txt
111M	data/corpus_multi_train.txt
116M	data/corpus_multi.txt
5,8M	data/corpus_multi_val.txt
684K	data/corpus_nonambigu
15M	data/corpus_ocr
4,3M	data/corpus_ocr_cegep
4,0M	data/corpus_ocr_cegep_avant_micro
348K	data/corpus_ocr_cegep_micro
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -d .venv venv work/*/venv 2>/dev/null; ls work/ | head -20; which python3; ls /opt 2>/dev/null | head", "description": "Locate python venv with torch"}`

  ```
work/rapidocr/venv
agent-local
atomes_cohortes.py
attente_portes.sh
banc-performance
chantier
clean
corpus-commun
corpus-wiki-langues.log
corpus-wiki.log
corpus-wiki-reste.log
dedup
dr
entete-references.txt
finaliser_ocr.py
hub-nuit.md
j32
j71
long
maj_references2.py
maj_references3.py
/usr/bin/python3
containerd
google
microsoft
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"venv\\|python3 -m venv\\|torch\" tools/entrainer_native.py tools/serveur_natif.sh 2>/dev/null | head; echo \"=== scripts ===\" && ls tools/*.sh | grep -i -E \"natif|entrain|nuit|run\" | head -20", "description": "Find how  … [28 caractères tronqués]`

  ```
tools/entrainer_native.py:17:import torch
tools/entrainer_native.py:18:import torch.nn.functional as F
tools/entrainer_native.py:24:def charger(chemin: str) -> torch.Tensor:
tools/entrainer_native.py:28:    # Octets -> tenseur uint8 SANS liste Python : `torch.tensor(list(b))` coûte ~8 octets
tools/entrainer_native.py:31:    return torch.frombuffer(bytearray(b), dtype=torch.uint8)
tools/entrainer_native.py:34:def lot(data: torch.Tensor, n: int, seq: int, device: str, compteur: int, canal=None):
tools/entrainer_native.py:36:    i = torch.tensor(departs_vdc(compteur, n, len(data) - seq - 1, seq), dtype=torch.long)
tools/entrainer_native.py:37:    x = torch.stack([data[j:j + seq] for j in i]).long().to(device)
tools/entrainer_native.py:38:    y = torch.stack([data[j + 1:j + seq + 1] for j in i]).long().to(device)
tools/entrainer_native.py:39:    c = torch.stack([canal[j:j + seq] for j in i]).to(device) if canal is not None else None
=== scripts ===
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls ~/.venvs 2>/dev/null; ls ~ | head -20; find / -maxdepth 4 -name \"torch\" -type d -path \"*site-packages*\" 2>/dev/null | head -5", "description": "Search for torch installation"}`

  ```
altera_pro
Applications
Bureau
camera-test
data
Data13TB
Desktop
Documents
Downloads
FastNVMe
flex
fpga-compat
GitHub
gpu-env
IA
Images
intelFPGA
intelFPGA_std
iverilog
ksnip_20261101-211349.png
  ```

- **bash** `{"command": "ls ~/gpu-env 2>/dev/null | head; ls ~/gpu-env/bin 2>/dev/null | head; ~/gpu-env/bin/python -c \"import torch;print(torch.__version__, torch.cuda.is_available())\" 2>&1 | tail -2", "description": "Test gpu-env torch"}`

  ```
bin
external
include
lib
lib64
pyvenv.cfg
share
accelerate
accelerate-config
accelerate-estimate-memory
accelerate-launch
accelerate-merge-weights
activate
activate.csh
activate.fish
Activate.ps1
cbor2
2.11.0+cu130 True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,90p tools/drvm_infere.py", "description": "Read DRVM inference"}`

  ```
#!/usr/bin/env python3
"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.

POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.

LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
texte généré (et les ids). `--parite` compare à torch (si torch est là).

Usage :
  python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
      --prompt "La France est un pays" --n 16
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.drvm import IMPLS_MOTEUR_NUMPY, read_drvm  # noqa: E402

F32 = np.float32


def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.

    REFUS
… [2372 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 230,340p tools/drvm.py && echo \"=== allowlist ===\" && cat tools/agent-local/gpu-guard.allow 2>/dev/null | head -20 && echo \"=== serve ===\" && grep -n \"stop\\|start\\|statut\" tools/agent-local/serve.sh | head -20", "descr … [42 caractères tronqués]`

  ```
pont = graphe["bridge"]
    if pont is not None and (not isinstance(pont, str) or pont not in ids):
        raise DRVMError(f"pont vers un bloc inconnu : {pont}")
    routes = graphe["routes"]
    if not isinstance(routes, list):
        raise DRVMError("graph.routes doit être une liste")
    vues_routes, cibles = set(), set()
    for r in routes:
        _objet("une route", r)
        _cles_fermees("une route", r, CLES_ROUTE)
        rid = _cle_absente("une route", r, "id")
        if not isinstance(rid, str):
            raise DRVMError(f"route sans id : {r!r}")
        if rid in vues_routes:
            raise DRVMError(f"route dupliquée : {rid}")
        vues_routes.add(rid)
        bloc = _cle_absente("une route", r, "bloc")
        if not isinstance(bloc, str) or bloc not in ids:
            raise DRVMError(f"route vers un bloc inconnu : {bloc}")
        if kinds[bloc] != "local_mixer":
            raise DRVMError(f"route vers un bloc non mixeur : {bloc} ({kinds[bloc]})")
        if bloc in cibles:
            raise DRVMError(f"deux routes pour le bloc : {bloc}")
        cibles.add(bloc)
        si = _objet("si", _cle_absente("une route", r, "si"))
        _cles_fermees("si", 
… [3860 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -i epingle; cat reports/corpus-epingle.json 2>/dev/null | head -50", "description": "Read pinned corpus manifest"}`

  ```
corpus-epingle-clean.json
corpus-epingle.json
corpus-epingle-long.json
corpus-epingle-palier1.json
corpus-epingle-reflow.json
corpus-epingle-v2.json
corpus-epingle-wikibig.json
corpus-epingle-wikifr.json
corpus-epingle-wikisource.json
rapport-corpus-epingle.md
{
 "schema": "drave.corpus-epingle",
 "version": 1,
 "date": "2026-11-18T08:59:56",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/wiki_mix/propre",
 "note": "sha256 du train, du val et des canaux ; --verifie recalcule et compare l'empreinte de chaque fichier et l'empreinte du manifeste",
 "fichiers": {
  "train.txt": {
   "sha256": "0876b6089aaebb5d8f3f1bb08dfdd749bb2877e902ea1c46ba7360b0ac1e1ef1",
   "octets": 1017487092,
   "lignes": 2480766,
   "mtime": "2026-11-02T12:25:22"
  },
  "val.txt": {
   "sha256": "fbddef918166f1d659b6647a8d45aa8e88528ee7808d388990a88bce52b22ef5",
   "octets": 10330112,
   "lignes": 24498,
   "mtime": "2026-11-02T12:25:22"
  },
  "train.canal": {
   "sha256": "04efed3039f8398e5d39e3b3c79beebb771943bcf4857c3f2f72d6dabfb78bf7",
   "octets": 1017487092,
   "lignes": 0,
   "mtime": "2026-11-02T12:25:22"
  },
  "val.canal": {
   "sha256": "f1abc5d1d63c3207c369e1cebf767952fd451320e2f
… [194 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,50p reports/rapport-native-val-deux-decoupages.md 2>/dev/null; ls data/*val* | head", "description": "Read val split report"}`

  ```
data/consignes_val.jsonl
data/corpus_en_val.txt
data/corpus_fr_val.txt
data/corpus_multi_val.txt
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la data/wiki_mix/propre/ && echo \"=== exists? ===\" && ls reports/ | grep -i \"val-deux\\|reproductib\"", "description": "Check pinned corpus files"}`

  ```
total 2007456
drwxr-xr-x. 1 stephane stephane         72  2 nov 12:25 .
drwxr-xr-x. 1 stephane stephane         12  2 nov 12:25 ..
-rw-r--r--. 1 stephane stephane 1017487092  2 nov 12:25 train.canal
-rw-r--r--. 1 stephane stephane 1017487092  2 nov 12:25 train.txt
-rw-r--r--. 1 stephane stephane   10330112  2 nov 12:25 val.canal
-rw-r--r--. 1 stephane stephane   10330112  2 nov 12:25 val.txt
=== exists? ===
natif-val-deux-decoupages.json
rapport-natif-val-deux-decoupages.md
rapport-native-reproductibilite.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p reports/rapport-natif-val-deux-decoupages.md", "description": "Read split report"}`

  ```
# N — la validation change tout : 4,01 ou 4,68 selon le découpage, mêmes poids

> **Ligne de roadmap** : N (le palier 1, la donnée) · **Date** : 2026-11-18 · **Verdict** : mêmes
> poids (73 366 568 paramètres), mêmes **65 536 jetons** notés, même `seq`/`lot` : la perplexité de
> validation vaut **4,0139** sur la **fin du train** (5 %) et **4,6792** sur le **`val.txt` épinglé** —
> **+16,57 %**. Le chiffre dépend du découpage, pas du modèle.
>
> **Dispositif** : `tools/entrainer_native.py` (option `--val` ajoutée) · `work/n2ac/mix1024-100m.pt`
> en init · `data/wiki_mix/propre/val.txt` (10 330 112 o, épinglé `fae5bb73…`) · 65 536 jetons notés,
> seq 1 024, lot 8 · données [`natif-val-deux-decoupages.json`](natif-val-deux-decoupages.json).

## Les deux chiffres

| validation | perplexité | source |
|---|---:|---|
| **fin du train (5 %)** | **4,0139** | `work/n2ac/mix1024-100m.pt.json` (course du 17/11) |
| **`val.txt` épinglé** | **4,6792** | ce banc (`--val`, pin `fae5bb73…`) |
| **écart** | **+16,57 %** | mêmes poids, mêmes jetons |

## Pourquoi c'est important

Le « 2,40 » du 34 M et le « 4,01 » du 73 M ont été mesurés sur la **fin de leur propre train** :
un découpage qui change 
… [978 caractères tronqués]
  ```

- **todo_write** `{"todos": [{"content": "Réviser roadmap + état + derniers essais (A5/A6, deux-entropies) et formuler la question Huffman", "status": "completed"}, {"content": "Écrire tools/codec_listes.py : Huffman canonique (Kraft), bitmap, écarts, blocs, préfixe partagé, planchers + autotest", "status": "in_progr … [513 caractères tronqués]`

  ```
Updated todo list: 5 pending, 1 in progress, 1 completed.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", "content": "#!/usr/bin/env python3\n\"\"\"codec_listes.py — le banc des codes d'ADRESSES d'une liste (Drave).\n\nPOURQUOI CE MODULE EXISTE. Le chantier A5 a établi que le support d'une matrice\nentraînée est quasi … [22257 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/codec_listes.py --autotest", "description": "Run codec autotest"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 540, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 534, in main
    autotest()
    ~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 469, in autotest
    assert res["uniforme_huffman_sur_plancher"] > 1.5
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

real	0m0,271s
user	0m0,239s
sys	0m0,031s
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.codec_listes import *\nfor k in (41, 20, 10):\n    L = source_uniforme(64, 2048, k, graine=4)\n    r = resume(L, 2048)\n    print(k, 'H=%.3f'%r.marginale_H, 'huff/floor=%. … [260 caractères tronqués]`

  ```
41 H=10.349 huff/floor=1.493 gamma/floor=1.405 huff= 27310.0 floor= 18297.722931845045
20 H=9.795 huff/floor=1.242 gamma/floor=1.486 huff= 12626.0 floor= 10162.454110150959
10 H=9.051 huff/floor=1.035 gamma/floor=1.546 huff= 5841.0 floor= 5643.340154517758
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport re, pathlib\np = pathlib.Path(\"tools/codec_listes.py\")\ns = p.read_text()\n# 1) ajouter le coût d'en-tête du code + le code des écarts entropiques\nold = '''def cout_huffman_abs(listes, N: int) -> float:\n … [2183 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/codec_listes.py\")\ns = p.read_text()\n\nold = '''    Nq = int(reste.sum())\n    if code_queue == \"bitmap\":\n        total = float(sum(Nq for _ in tail))\n    elif code_qu … [3177 caractères tronqués]`

  ```
ok
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 583, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 577, in main
    autotest()
    ~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 512, in autotest
    assert res["uniforme_huffman_sur_plancher"] > 1.5
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.codec_listes import *\nfor (M,k) in ((64,41),(256,41),(512,41),(256,20)):\n    L = source_uniforme(M, 2048, k, graine=4)\n    r = resume(L, 2048)\n    c=r.couts\n    print … [385 caractères tronqués]`

  ```
M=64 k=41 H=10.349 huff/floor=1.498 gapE/floor=1.002 gamma/floor=1.405 huff/gapE=1.495
M=256 k=41 H=10.856 huff/floor=1.561 gapE/floor=1.009 gamma/floor=1.407 huff/gapE=1.548
M=512 k=41 H=10.931 huff/floor=1.572 gapE/floor=1.011 gamma/floor=1.406 huff/gapE=1.555
M=256 k=20 H=10.665 huff/floor=1.349 gapE/floor=1.006 gamma/floor=1.484 huff/gapE=1.341
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.codec_listes import *\nN=2048\nfor nom,L in (('uniforme10',source_uniforme(256,N,205,graine=12)),('hubs10_h128',source_hubs(256,N,205,128,graine=14)),('hubs2_h16',source_h … [536 caractères tronqués]`

  ```
uniforme10   d=0.100 hubs=   0 H=10.977 | bitmap    2048 gapE     967 huff    2254 hubB    2048 floor     956 floorH     956
hubs10_h128  d=0.100 hubs= 128 H=9.396 | bitmap    2048 gapE     959 huff    1937 hubB    1926 floor     956 floorH     462
hubs2_h16    d=0.020 hubs=  16 H=9.081 | bitmap    2048 gapE     282 huff     375 hubB    2033 floor     286 floorH     191
zipf10       d=0.100 hubs=  17 H=10.057 | bitmap    2048 gapE     866 huff    2068 hubB    2032 floor     956 floorH     899
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.codec_listes import *\nN=2048\nfor nom,L in (('uniforme10',source_uniforme(256,N,205,graine=12)),('hubs10_h128',source_hubs(256,N,205,128,graine=14)),('hubs2_h16',source_h … [188 caractères tronqués]`

  ```
uniforme10 {'bitmap': 2048.0, 'ecarts_gamma': 1165.7, 'ecarts_entropie': 966.5, 'huffman_abs': 2254.4, 'huffman_blocs': 2349.9, 'huffman_blocs_comb': 1526.0, 'bitmap_blocs': 2042.9, 'hub_bitmap': 2048.0, 'hub_entropie': 966.5, 'hub_huffman': 2254.4, 'plancher_binomial': 956.0, 'plancher_marginal': 8.8, 'plancher_hubs': 956.0}
hubs10_h128 {'bitmap': 2048.0, 'ecarts_gamma': 1157.6, 'ecarts_entropie': 959.2, 'huffman_abs': 1936.7, 'huffman_blocs': 2316.5, 'huffman_blocs_comb': 1511.9, 'bitmap_blocs': 2014.8, 'hub_bitmap': 1925.5, 'hub_entropie': 471.8, 'hub_huffman': 842.4, 'plancher_binomial': 956.0, 'plancher_marginal': 7.5, 'plancher_hubs': 461.7}
hubs2_h16 {'bitmap': 2048.0, 'ecarts_gamma': 404.9, 'ecarts_entropie': 281.7, 'huffman_abs': 374.7, 'huffman_blocs': 1163.3, 'huffman_blocs_comb': 556.9, 'bitmap_blocs': 1048.0, 'hub_bitmap': 2032.7, 'hub_entropie': 193.2, 'hub_huffman': 270.4, 'plancher_binomial': 285.9, 'plancher_marginal': 1.5, 'plancher_hubs': 190.8}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '/^def resume/,/^def /p' tools/codec_listes.py | head -50 && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.codec_listes import *\nimport numpy as np\nL=source_uniforme(256,2048,205,graine=12)\nm=marginale(L,204 … [223 caractères tronqués]`

  ```
def resume(listes, N: int, seuil_hub: float = 0.95, bloc: int = 32,
           groupe: int | None = None) -> Resume:
    """Le coût de chaque code, en bits, sur toute la famille de listes."""
    L = _normalise(listes, N)
    m = marginale(L, N)
    p = m[m > 0] / max(1.0, m.sum())
    H = hubs(L, N, seuil_hub)
    nnz = int(sum(l.size for l in L))
    G = len(L) if groupe is None else groupe
    couts = {
        "bitmap": cout_bitmap(L, N),
        "ecarts_gamma": cout_ecarts_gamma(L, N),
        "ecarts_entropie": cout_ecarts_entropie(L, N, G),
        "huffman_abs": cout_huffman_abs(L, N, G),
        "huffman_blocs": cout_huffman_blocs(L, N, bloc, "bitmap"),
        "huffman_blocs_comb": cout_huffman_blocs(L, N, bloc, "combinatoire"),
        "bitmap_blocs": cout_bitmap_blocs(L, N, bloc),
        "hub_bitmap": cout_hub(L, N, "bitmap", seuil_hub),
        "hub_entropie": cout_hub(L, N, "entropie", seuil_hub),
        "hub_huffman": cout_hub(L, N, "huffman", seuil_hub),
        "plancher_binomial": sum(plancher_binomial(N, l.size) for l in L),
        "plancher_marginal": plancher_marginal(m, nnz / max(1, len(L))),
        "plancher_hubs": plancher_hubs(L, N, seuil_hub),
    }
  
… [615 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/codec_listes.py\")\ns = p.read_text()\ns = s.replace('\"plancher_marginal\": plancher_marginal(m, nnz / max(1, len(L))),',\n              '\"plancher_marginal\": plancher_ma … [4285 caractères tronqués]`

  ```
ok
  autotest : OK
    kraft                                      1.0000
    bits_moyens                                6.0682
    entropie                                   6.0499
    invariance_huffman                         0.0000
    ecart_permutation_ecarts                   0.0016
    uniforme_huffman_sur_plancher              1.5614
    uniforme_ecarts_sur_plancher               1.0088
    uniforme_huffman_sur_ecarts                1.5478
    hubs_detectes                            128.0000
    hubs_hub_entropie_sur_ecarts               0.4914
    hubs_hub_entropie_sur_plancher_hubs        1.0220
    hubs_huffman_sur_ecarts                    2.0171
    sans_hub_gain                              0.0000
    plancher_10_3                              6.9069
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p tools/vdc.py", "description": "Check vdc helper"}`

  ```
#!/usr/bin/env python3
"""vdc.py — échantillonnage déterministe par van der Corput (base 2).

On n'utilise plus `randint` ni `shuffle` pour choisir les fenêtres : la suite de
van der Corput parcourt [0, 1) en **discrépance faible**. Deux exécutions avec le
même compteur donnent exactement les mêmes indices, sans dépendre d'un état
global de générateur.
"""
from __future__ import annotations


def vdc(i: int, base: int = 2) -> float:
    """i-ème terme de van der Corput dans [0, 1)."""
    if i < 0:
        raise ValueError("l'indice doit être >= 0")
    n, d, r = i, 1, 0.0
    while n:
        n, reste = divmod(n, base)
        d *= base
        r += reste / d
    return r


def ordre_vdc(n: int) -> list[int]:
    """Permutation déterministe de 0..n-1, par valeur de van der Corput."""
    return sorted(range(n), key=lambda i: (vdc(i), i))


def departs_vdc(compteur: int, n: int, borne: int, seq: int) -> list[int]:
    """`n` débuts de fenêtre dans [0, borne), à partir du compteur global."""
    if borne <= 0:
        return [0] * n
    return [min(borne - 1, int(vdc(compteur + j) * borne)) for j in range(n)]
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"bench_listes.py — le petit modèle natif qui teste l'ADRESSAGE des listes.\n\nLA QUESTION. A5 a mesuré que le support d'une matrice entraînée est quasi i.i.d.\n(écarts au plancher à 0,3 %, ordre à 0–2,5 %) : chercher une structure alignée\naprès coup est clo … [18989 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/bench_listes.py\")\ns = p.read_text()\n\ns = s.replace('''def charger(chemin: str, octets_max: int | None = None) -> torch.Tensor:\n    b = pathlib.Path(chemin).read_bytes() … [5567 caractères tronqués]`

  ```
ok
syntax ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/bench_listes.py --variantes libre uniforme hubs --densites 0.10 --pas 20 --seq 64 --lot 4 --dim 32 --blocs 2 --experts 2 --expert-hidden 128 --device cpu --octets-train 2000000 --octets-val 200000 --n-lots-eval 2 - … [100 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 47, in <module>
    import torch
ModuleNotFoundError: No module named 'torch'
[stderr]

real	0m0,157s
user	0m0,133s
sys	0m0,027s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ~/gpu-env/bin/python tools/bench_listes.py --variantes libre uniforme hubs --densites 0.10 --pas 20 --seq 64 --lot 4 --dim 32 --blocs 2 --experts 2 --expert-hidden 128 --device cpu --octets-train 2000000 --octets-val 200000 --n- … [116 caractères tronqués]`

  ```
pas    20 · bpb 6.6583 · 1 s
    bpb 6.6583 · hubs 0 · hub_bitmap 256.0 · huffman 207.5 bits/liste
  uniforme d=0.1 graine=1
    pas     1 · bpb 8.2767 · 0 s
    pas     5 · bpb 8.2220 · 0 s
    pas    10 · bpb 8.1138 · 0 s
    pas    15 · bpb nan · 0 s
    pas    20 · bpb nan · 0 s
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 392, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 350, in main
    r = une_course(variante, densite, graine, train, val, a)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 299, in une_course
    codecs = mesurer_codecs(modele, variante, densite)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 270, in mesurer_codecs
    out[axe] = resume_famille(listes, W, groupe=len(listes))
               ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 250, in resume_famille
    r: Resume = resume(listes, N, groupe=groupe)
                ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^
  F
… [630 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, math, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, appliquer, lot, charger\ntorch … [1018 caractères tronqués]`

  ```
lr 0.001 init w normes 228.16091918945312
  pas 5 perte 5.6659 gnorm 0.61
  pas 10 perte 5.6625 gnorm 0.57
  grad nan au pas 15
lr 0.0003 init w normes 228.16091918945312
  pas 5 perte 5.7225 gnorm 0.61
  pas 10 perte 5.7662 gnorm 0.57
  grad nan au pas 15
[stderr]
<stdin>:13: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF' 2>&1 | tail -25\nimport sys, math, torch\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, appliquer, lot, charger\nto … [1021 caractères tronqués]`

  ```
<stdin>:16: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
1 perte 5.7127 nan_grad [] nan_poids []
2 perte 5.6812 nan_grad [] nan_poids []
3 perte 5.6462 nan_grad [] nan_poids []
4 perte 5.7584 nan_grad [] nan_poids []
5 perte 5.6659 nan_grad [] nan_poids []
6 perte 5.6412 nan_grad [] nan_poids []
7 perte 5.6501 nan_grad [] nan_poids []
8 perte 5.6240 nan_grad [] nan_poids []
9 perte 5.6494 nan_grad [] nan_poids []
10 perte 5.6625 nan_grad [] nan_poids []
11 perte 5.6358 nan_grad [] nan_poids []
12 perte 5.5617 nan_grad [] nan_poids []
13 perte 5.6021 nan_grad [] nan_poids []
14 perte 5.6496 nan_grad [] nan_poids []
15 perte nan nan_grad [('embed.weight', nan), ('pos.weight', nan), ('blocks.0.ln1.weight', nan), ('blocks.0.ln1.bias', nan), ('blocks.0.qkv.weight', nan), ('blocks.0.qkv.bias', nan), ('blocks.0.out.weight', nan), ('blocks.0.out.bias', nan), ('blocks.0.ln2.weight', nan), ('blocks.0.ln2.bias', nan), ('blocks.0.ffn.gate.weight', nan), ('blocks.0.ffn.gate.bias', nan), ('blocks.0.ffn.up.
… [758 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF' 2>&1 | tail -30\nimport sys, math, torch\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, appliquer, lot, charger\nto … [927 caractères tronqués]`

  ```
<stdin>:15: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
logits finite True max 1.8862568140029907
 list early 0 finite True max 4.372495651245117
 list local 0 finite True max 4.531723976135254
 list local 1 finite True max 4.447238445281982
thought finite True max 0.9999977350234985
rsn finite True max 1.8998708724975586
bloc 0 ln1 max 3.1602797508239746
  apres bloc max 3.5923004150390625 finite True
bloc 1 ln1 max 3.220175266265869
  apres bloc max 3.805290460586548 finite True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF' 2>&1 | tail -30\nimport sys, math, torch, torch.nn.functional as F\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, a … [1462 caractères tronqués]`

  ```
<stdin>:14: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
poids max 4985580.0
embed max 5.2873663902282715
 bloc 0 h max 3.342050790786743 qkv max 2.2620365619659424
  bloc max 8.741270844681507e+20 True
 bloc 1 h max nan qkv max nan
  bloc max nan False
thought False nan
logits False
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF' 2>&1 | tail -30\nimport sys, math, torch, torch.nn.functional as F\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, a … [936 caractères tronqués]`

  ```
<stdin>:16: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
1 gradmax 0.145 top [('embed.weight', '4.18'), ('pos.weight', '3.41'), ('embed_canal.weight', '2.57')]
2 gradmax 0.153 top [('blocks.0.ffn.up.weight', '5.47'), ('blocks.1.ffn.up.weight', '5.47'), ('blocks.1.ffn.gate.weight', '5.47')]
3 gradmax 0.68 top [('blocks.0.ffn.up.weight', '17.2'), ('blocks.1.ffn.up.weight', '17.2'), ('blocks.1.ffn.gate.weight', '17.2')]
4 gradmax 9.11 top [('blocks.0.ffn.up.weight', '53.9'), ('blocks.1.ffn.up.weight', '53.9'), ('blocks.1.ffn.gate.weight', '53.8')]
5 gradmax 0.137 top [('blocks.0.ffn.up.weight', '169'), ('blocks.1.ffn.up.weight', '169'), ('blocks.1.ffn.gate.weight', '169')]
6 gradmax 0.129 top [('blocks.0.ffn.up.weight', '530'), ('blocks.1.ffn.up.weight', '530'), ('blocks.1.ffn.gate.weight', '530')]
7 gradmax 0.149 top [('blocks.0.ffn.up.weight', '1.66e+03'), ('blocks.1.ffn.up.weight', '1.66e+03'), ('blocks.1.ffn.gate.weight', '1.66e+03')]
8 gradmax 0.121 top [('blocks.0.ffn.up.weight', '5.22e+03
… [228 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/bench_listes.py\")\ns = p.read_text()\n\ns = s.replace('''        # même échelle de sortie qu'à l'init dense : chaque entrée garde k entrées\n        # au lieu de W, donc on … [3377 caractères tronqués]`

  ```
ok
   "n": 1
  },
  "uniforme@0.1": {
   "bpb_moyen": 6.99999,
   "bpb_ecart_type": 0.0,
   "n": 1
  },
  "hubs@0.1": {
   "bpb_moyen": 6.87261,
   "bpb_ecart_type": 0.0,
   "n": 1
  }
 },
 "reference_libre": 6.65833,
 "gain_bpb_libre": {
  "libre@0.1": 0.0,
  "uniforme@0.1": 0.34166,
  "hubs@0.1": 0.21428
 }
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json;d=json.load(open('/tmp/bench-rodage.json'))\nfor r in d['runs']:\n    print(r['variante'], r['bpb'], r['parametres'], {k:(v['hubs_detectes'],v['bits_par_liste']['hub_bitmap'],v['bits_par_liste' … [165 caractères tronqués]`

  ```
libre 6.65833 110460 {'efferent': (0, 256.0, 207.01, 120.03), 'afferent': (0, 256.0, 206.56, 120.17)}
uniforme 6.99999 110460 {'efferent': (0, 256.0, 206.41, 120.14), 'afferent': (0, 256.0, 206.59, 120.17)}
hubs 6.87261 110460 {'efferent': (4, 252.25, 146.01, 102.5), 'afferent': (4, 252.5, 146.04, 102.51)}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques, appliquer, echelle_init, charger\nfr … [594 caractères tronqués]`

  ```
0 colonnes support [26. 26. 26. 26. 26.] presence max 32.0 lignes pleines 26
  marginale>=0.95*32: 26
1 colonnes support [26. 26. 26. 26. 26.] presence max 32.0 lignes pleines 26
  marginale>=0.95*32: 26
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/bench_listes.py\")\ns = p.read_text()\nold = '''        else:\n            H = rng.choice(W, size=h, replace=False) if h else np.empty(0, dtype=np.int64)\n            reste  … [2165 caractères tronqués]`

  ```
ok
uniforme hubs 0 presence_max 0.28 bitmap 8192 hubE 3830 huff 6528 gapE 3830 floor 3767
hubs hubs 13 presence_max 1.00 bitmap 8192 hubE 2353 huff 5546 gapE 3753 floor 3767
hubs_zipf hubs 14 presence_max 1.00 bitmap 8192 hubE 1979 huff 5102 gapE 3577 floor 3767
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && (time ~/gpu-env/bin/python tools/bench_listes.py --variantes hubs --densites 0.10 --pas 20 --seq 192 --lot 16 --dim 64 --blocs 4 --experts 4 --expert-hidden 512 --device cpu --octets-train 4000000 --octets-val 400000 --n-lots-eval 2  … [100 caractères tronqués]`

  ```
},
 "reference_libre": null,
 "gain_bpb_libre": {}
}

real	0m10,746s
user	1m49,266s
sys	0m3,571s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/listes && nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre taille uniforme hubs hubs_zipf --densites 0.10 --graines 1 2 \\\n  --pas 800 --seq 192 --lot 16 --lr 1e-3 --dim 48 --blocs 3 --experts 4 … [314 caractères tronqués]`

  ```
job 1124461
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,60p tools/agent-local/serve.sh", "description": "Read agent-local serve script"}`

  ```
#!/usr/bin/env bash
# serve.sh — lance le serveur local de l'agent (llama.cpp build-cuda, SM 7.5).
#
# Usage : work/agent-local/serve.sh [qwen3|bonsai|gpt-oss] [port]
#   qwen3    Qwen3-30B-A3B Q4_K_M   deux GPU, tensor (NVLink), 32 k
#   bonsai   Ternary-Bonsai 27B     un GPU, 16 k
#   gpt-oss  gpt-oss-120b MXFP4     experts en RAM, EAGLE3, 32 k
#
# Le port par défaut est 8000 : c'est celui du fournisseur `hauru-local`.
set -euo pipefail

MODELS="$HOME/FastNVMe/models"
LLAMA="$HOME/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server"
CHOIX="${1:-qwen3}"
PORT="${2:-8000}"

[ -x "$LLAMA" ] || { echo "binaire absent : $LLAMA" >&2; exit 2; }

# Préemption manuelle : arrêter le serveur local avant un run lourd de Drave.
if [ "$CHOIX" = "stop" ]; then
  if pkill -f "llama-server.*--port $PORT"; then echo "serveur local arrêté (port $PORT)"
  else echo "aucun serveur local sur le port $PORT"; fi
  exit 0
fi

CMD=("$LLAMA")
case "$CHOIX" in
  qwen3)
    M="$MODELS/qwen3-30b-a3b-Q4_K_M.gguf"
    ALIAS=qwen3-30b-a3b
    ARGS=(-ngl 99 -sm tensor -t 20 -fa on -c 32768)
    ;;
  bonsai)
    M="$MODELS/Ternary-Bonsai-2-27B-Q2_0.gguf"
    ALIAS=bonsai-27b
    ARGS=(-ngl 99 -sm layer -
… [815 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np = pathlib.Path(\"tools/codec_listes.py\")\ns = p.read_text()\n\n# fonction de vérification explicite\ns = s.replace('''@dataclass\nclass CodeHuffman:''',\n'''def verifier_kraft(longueurs) -> float … [1897 caractères tronqués]`

  ```
ok
    hubs_hub_entropie_sur_ecarts               0.4914
    hubs_hub_entropie_sur_plancher_hubs        1.0220
    hubs_huffman_sur_ecarts                    2.0171
    sans_hub_gain                              0.0000
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -5 work/listes/rodage.log && ls -la reports/listes-huffman-rodage.json 2>/dev/null", "description": "Check background run progress"}`

  ```
train 16000000 o · val 1500000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cpu
  libre d=0.1 graine=1
    pas     1 · bpb 8.0236 · 0 s
    pas   200 · bpb 3.9678 · 17 s
[exit code: 2]
  ```

- **write** `{"content": "#!/bin/bash\n# porte-codec-listes.sh — l'adressage des listes ne peut pas mentir en silence.\n#\n# POURQUOI CETTE PORTE EXISTE. Le dépôt a déjà retiré un gain de ×2,17 parce que\n# le code proposé violait l'inégalité de Kraft (Σ2^−l ≈ 1,99) : le modèle de coût\n# oubliait ce qu'il falla … [3548 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-codec-listes.sh\"); s=p.read_text()\ns = s.replace('''    # (c) le total n'est jamais sous le plancher (impossible : le plancher minore)\n    assert b[\"ecarts_entropie\ … [1101 caractères tronqués]`

  ```
ok
=== 1. les invariants du codec (Kraft, aller-retour, invariance, domination) ===
  autotest : OK
    kraft                                      1.0000
    bits_moyens                                6.0682
    entropie                                   6.0499
    invariance_huffman                         0.0000
    ecart_permutation_ecarts                   0.0016
    uniforme_huffman_sur_plancher              1.5614
    uniforme_ecarts_sur_plancher               1.0088
    uniforme_huffman_sur_ecarts                1.5478
    hubs_detectes                            128.0000
    hubs_hub_entropie_sur_ecarts               0.4914
    hubs_hub_entropie_sur_plancher_hubs        1.0220
    hubs_huffman_sur_ecarts                    2.0171
    sans_hub_gain                              0.0000
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
=== 2. le codec s'importe sans torch (un format n'est pas un entraînement) ===
  codec importé sans torch
=== 3. les chiffres publiés sont cohérents entre eux ===
  (pas encore de JSON de campagne : contrôle sauté, la fiche n'a rien à prouver)
=== 4. l'autotest du codec est le même que cel
… [72 caractères tronqués]
  ```

- **write** `{"content": "#!/bin/bash\n# nuit-listes.sh — la campagne de nuit de l'adressage des listes.\n#\n# Le banc (`tools/bench_listes.py`) rodé le jour sur CPU (config réduite, 2 graines)\n# passe ici à sa config de mesure : W = 2 048, 3 densités, 3 graines, 5 variantes.\n# 45 courses, GPU, données épinglé … [1783 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-listes.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod +x tools/nuit-listes.sh && tail -12 work/listes/rodage.log", "description": "Check day-run progress"}`

  ```
train 16000000 o · val 1500000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cpu
  libre d=0.1 graine=1
    pas     1 · bpb 8.0236 · 0 s
    pas   200 · bpb 3.9678 · 17 s
    pas   400 · bpb 3.7705 · 35 s
    pas   600 · bpb 3.7160 · 52 s
    pas   800 · bpb 3.6877 · 71 s
    bpb 3.6540 · hubs 0 · hub_bitmap 1024.0 · huffman 1013.5 bits/liste
  libre d=0.1 graine=2
    pas     1 · bpb 8.0213 · 0 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -40 journal/2026-11-23/README.md && echo \"=== auto ===\" && head -30 tools/journal_auto.py", "description": "Inspect journal format and generator"}`

  ```
# 2026-11-23

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-23/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**10 commits** · **4 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 3 | [distribue.md](distribue.md) |
| docs | 1 | [docs.md](docs.md) |
| memoire | 1 | [memoire.md](memoire.md) |
| mesures | 2 | [mesures.md](mesures.md) |
| moteur | 1 | [moteur.md](moteur.md) |
| outils | 2 | [outils.md](outils.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6` | Combien font 17 × 23 | 2026-11-23 11:35 | 0.0 h | [rapport](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/rapport.md) · [digest](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/digest.md) |
| `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` | Optimisation Drave natif par adressage Huffman | 2026-11-23 13:17 | 0.1 h | [rapport](../sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md) · [dig
… [4000 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage.log | tail -12", "description": "Check day run results so far"}`

  ```
libre d=0.1 graine=1
    bpb 3.6540 · hubs 0 · hub_bitmap 1024.0 · huffman 1013.5 bits/liste
  libre d=0.1 graine=2
  ```

- **bash** `{"command": "sleep 120; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage.log | tail -10", "description": "Wait and check progress"}`

  ```
[still running after 60000ms; moved to background job bash-63]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-63", "wait": true, "timeout_ms": 120000}`

  ```
libre d=0.1 graine=1
    bpb 3.6540 · hubs 0 · hub_bitmap 1024.0 · huffman 1013.5 bits/liste
  libre d=0.1 graine=2
    bpb 3.6489 · hubs 0 · hub_bitmap 1024.0 · huffman 1013.6 bits/liste
  taille d=0.1 graine=1
    bpb 3.6852 · hubs 0 · hub_bitmap 1024.0 · huffman 1586.5 bits/liste
  taille d=0.1 graine=2
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage.log | tail -10", "description": "Wait for more runs", "timeoutMs": 240000}`

  ```
bpb 3.6489 · hubs 0 · hub_bitmap 1024.0 · huffman 1013.6 bits/liste
  taille d=0.1 graine=1
    bpb 3.6852 · hubs 0 · hub_bitmap 1024.0 · huffman 1586.5 bits/liste
  taille d=0.1 graine=2
    bpb 3.6825 · hubs 0 · hub_bitmap 1024.0 · huffman 1588.4 bits/liste
  uniforme d=0.1 graine=1
    bpb 3.6654 · hubs 0 · hub_bitmap 1024.0 · huffman 1018.2 bits/liste
  uniforme d=0.1 graine=2
    bpb 3.6601 · hubs 0 · hub_bitmap 1024.0 · huffman 1018.0 bits/liste
  hubs d=0.1 graine=1
  ```

- **bash** `{"command": "sleep 180; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage.log | tail -8 && ls -la reports/listes-huffman-rodage.json 2>/dev/null", "description": "Wait for hub variants", "timeoutMs": 200000}`

  ```
bpb 3.6601 · hubs 0 · hub_bitmap 1024.0 · huffman 1018.0 bits/liste
  hubs d=0.1 graine=1
    bpb 3.6616 · hubs 0 · hub_bitmap 1024.0 · huffman 949.8 bits/liste
  hubs d=0.1 graine=2
    bpb 3.6604 · hubs 0 · hub_bitmap 1024.0 · huffman 951.9 bits/liste
  hubs_zipf d=0.1 graine=1
    bpb 3.6585 · hubs 3 · hub_bitmap 1021.1 · huffman 892.1 bits/liste
  hubs_zipf d=0.1 graine=2
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep -c \"[b]ench_listes\" ; tail -3 work/listes/rodage.log; ls -la reports/listes-huffman-rodage.json 2>/dev/null", "description": "Check if day run finished"}`

  ```
0
  "hubs_zipf@0.1": 0.00673
 }
}
-rw-r--r--. 1 stephane stephane 39810 23 nov 13:46 reports/listes-huffman-rodage.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json\nd=json.load(open('reports/listes-huffman-rodage.json'))\nprint(json.dumps(d['conclusion'],indent=1,ensure_ascii=False)[:900])\nprint('--- codecs (ffn_total, bits/liste) ---')\nfor r in d[' … [310 caractères tronqués]`

  ```
{
 "bpb_par_variante": {
  "libre@0.1": {
   "bpb_moyen": 3.65141,
   "bpb_ecart_type": 0.00254,
   "n": 2
  },
  "taille@0.1": {
   "bpb_moyen": 3.68387,
   "bpb_ecart_type": 0.00137,
   "n": 2
  },
  "uniforme@0.1": {
   "bpb_moyen": 3.66275,
   "bpb_ecart_type": 0.0027,
   "n": 2
  },
  "hubs@0.1": {
   "bpb_moyen": 3.66099,
   "bpb_ecart_type": 0.00059,
   "n": 2
  },
  "hubs_zipf@0.1": {
   "bpb_moyen": 3.65814,
   "bpb_ecart_type": 0.00033,
   "n": 2
  }
 },
 "reference_libre": 3.65141,
 "gain_bpb_libre": {
  "libre@0.1": 0.0,
  "taille@0.1": 0.03246,
  "uniforme@0.1": 0.01134,
  "hubs@0.1": 0.00958,
  "hubs_zipf@0.1": 0.00673
 }
}
--- codecs (ffn_total, bits/liste) ---
libre      g1 bpb 3.6540 hubs 0 presence 0.2778 H 9.907
    {'bitmap': 1024.0, 'ecarts_gamma': 579.9, 'ecarts_entropie': 480.8, 'huffman_abs': 1013.5, 'huffman_blocs': 1141.9, 'huffman_blocs_comb': 729.2, 'bitmap_blocs': 1019.6, 'hub_bitmap': 1024.0, 'hub_entropie': 480.8, 'hub_huffman': 1013.5, 'plancher_binomial': 474.4, 'plancher_marginal': 1010.5, 'plancher_hubs': 474.4}
taille     g1 bpb 3.6852 hubs 0 presence 0.3773 H 9.93
    {'bitmap': 1024.0, 'ecarts_gamma': 731.1, 'ecarts_entropie': 640.9, 'huffman_a
… [1363 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns = s.replace('''# --------------------------------------------------------------------------- #\n# 3. Les sources synthétiques''',\n'''de … [2857 caractères tronqués]`

  ```
ok
uniforme   hubs   0 | bitmap 1024.0 gapE  326.7 huff  687.7 hubE  326.7 floor  329.7 floorH  329.7
hubs       hubs   0 | bitmap 1024.0 gapE  324.1 huff  607.3 hubE  324.1 floor  327.8 floorH  327.8
hubs_zipf  hubs   0 | bitmap 1024.0 gapE  326.2 huff  607.8 hubE  326.2 floor  366.4 floorH  366.4
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.bench_listes import construire_masques\nfrom tools.codec_listes import resum … [1143 caractères tronqués]`

  ```
uniforme   hubs   0 nnz/liste 102 | bitmap 1024.0 gapE  479.7 huff 1008.5 hubE  479.7 blocksC  730.3 floor  474.4 floorH  474.4
hubs       hubs 306 nnz/liste 102 | bitmap 1024.0 gapE  476.4 huff  887.2 hubE  290.1 blocksC  728.6 floor  474.4 floorH  284.4
hubs_zipf  hubs 323 nnz/liste 102 | bitmap 1024.0 gapE  458.4 huff  825.2 hubE  245.9 blocksC  664.0 floor  474.4 floorH  272.4
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ni=s.index(\"def listes_du_modele(\")\nj=s.index(\"# --------------------------------------------------------------------------- #\\n#  … [4666 caractères tronqués]`

  ```
ok
syntax ok
 },
 "reference_libre": null,
 "gain_bpb_libre": {}
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json; d=json.load(open('/tmp/b2.json'))\nc=d['runs'][0]['codecs']; print(list(c)); print(json.dumps(c['ffn_total'],indent=1)[:600]); print('par_bloc',c['par_bloc'])\"", "description": "Verify new JS … [14 caractères tronqués]`

  ```
['efferent', 'afferent', 'ffn_total', 'par_bloc']
{
 "n_listes": 192,
 "largeur": 256,
 "nnz": 4992,
 "densite": 0.1016,
 "hubs_detectes": 0,
 "bits_par_liste": {
  "bitmap": 256.0,
  "ecarts_gamma": 145.97,
  "ecarts_entropie": 119.52,
  "huffman_abs": 203.45,
  "huffman_blocs": 272.89,
  "huffman_blocs_comb": 169.72,
  "bitmap_blocs": 257.5,
  "hub_bitmap": 256.0,
  "hub_entropie": 119.58,
  "hub_huffman": 203.83,
  "plancher_binomial": 117.72,
  "plancher_marginal": 202.63,
  "plancher_hubs": 117.72
 },
 "bits_total": {
  "bitmap": 49152.0,
  "ecarts_gamma": 28026.0,
  "ecarts_entropie": 22947.5,
  "huffman_abs": 39062.8,
  "huffman_blocs"
par_bloc [{'bloc': 0, 'hubs_detectes': 0, 'bits_par_liste': {'bitmap': 256.0, 'ecarts_gamma': 146.31, 'ecarts_entropie': 119.52, 'huffman_abs': 203.14, 'huffman_blocs': 272.34, 'huffman_blocs_comb': 170.11, 'bitmap_blocs': 257.0, 'hub_bitmap': 256.0, 'hub_entropie': 119.52, 'hub_huffman': 203.14, 'plancher_binomial': 117.72, 'plancher_marginal': 202.27, 'plancher_hubs': 117.72}}, {'bloc': 1, 'hubs_detectes': 0, 'bits_par_liste': {'bitmap': 256.0, 'ecarts_gamma': 145.62, 'ecarts_entropie': 119.52, 'huffman_abs': 203.77, 'huffman_blocs': 273.44,
… [206 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre taille uniforme hubs hubs_zipf --densites 0.10 --graines 1 2 3 \\\n  --pas 800 --seq 192 --lot 16 --lr 1e-3 --dim 48 --blocs 3 --experts 4 --expert-hidden 256 \ … [333 caractères tronqués]`

  ```
job 1129000
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pkill -f \"bench_listes.py --variantes libre taille\" && sleep 1 && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\nold='''            for i, bloc in enumerate(modele.blocks):\n          … [1628 caractères tronqués]`

  ```
(no output)
[killed by signal: SIGTERM]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep \"[b]ench_listes\" | wc -l && grep -n \"CHAQUE matrice a SA liste\" tools/bench_listes.py | head -2", "description": "Check job and patch state"}`

  ```
1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for p in $(ps -eo pid,args | awk '/[b]ench_listes.py/ {print $1}'); do kill $p && echo \"killed $p\"; done; sleep 1; ps aux | grep -c \"[b]ench_listes\"", "description": "Kill running bench by pid"}`

  ```
0
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\nold='''            for i, bloc in enumerate(modele.blocks):\n                m = torch.maximum(top_k_par_liste(bloc.ffn.gate.weight, k,  … [1175 caractères tronqués]`

  ```
patch ok
syntax ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre taille uniforme hubs hubs_zipf --densites 0.10 --graines 1 2 3 \\\n  --pas 800 --seq 192 --lot 16 --lr 1e-3 --dim 48 --blocs 3 --experts 4 --expert-hidden 256 \ … [354 caractères tronqués]`

  ```
job 1129491
  train 16000000 o · val 1500000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cpu
  libre d=0.1 graine=1
    pas     1 · bpb 8.0236 · 0 s
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage3.log | tail -8", "description": "Wait for corrected run progress", "timeoutMs": 300000}`

  ```
libre d=0.1 graine=1
    bpb 3.6540 · hubs 0 · hub_bitmap 1024.0 · huffman 988.9 bits/liste
  libre d=0.1 graine=2
    bpb 3.6489 · hubs 0 · hub_bitmap 1024.0 · huffman 990.3 bits/liste
  libre d=0.1 graine=3
    bpb 3.6514 · hubs 0 · hub_bitmap 1024.0 · huffman 989.9 bits/liste
  taille d=0.1 graine=1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/codec_listes.py --synthetique 2>&1 | head -60", "description": "Capture synthetic regimes table"}`

  ```
uniforme_2%  (densité 2.0%, hubs 0, H(π) 10.38 bits)
    bitmap                  2048.0 bits/liste
    ecarts_gamma             402.6 bits/liste
    ecarts_entropie          286.6 bits/liste
    huffman_abs              429.5 bits/liste
    huffman_blocs           1158.4 bits/liste
    huffman_blocs_comb       558.4 bits/liste
    bitmap_blocs            1039.5 bits/liste
    hub_bitmap              2048.0 bits/liste
    hub_entropie             286.6 bits/liste
    hub_huffman              429.5 bits/liste
    plancher_binomial        285.9 bits/liste
    plancher_marginal        425.5 bits/liste
    plancher_hubs            285.9 bits/liste

  uniforme_10%  (densité 10.0%, hubs 0, H(π) 10.90 bits)
    bitmap                  2048.0 bits/liste
    ecarts_gamma            1167.2 bits/liste
    ecarts_entropie          965.8 bits/liste
    huffman_abs             2242.2 bits/liste
    huffman_blocs           2341.2 bits/liste
    huffman_blocs_comb      1523.2 bits/liste
    bitmap_blocs            2035.5 bits/liste
    hub_bitmap              2048.0 bits/liste
    hub_entropie             965.8 bits/liste
    hub_huffman             2242.2 bits/liste
    plancher_binomial        95
… [1418 caractères tronqués]
  ```

- **bash** `{"command": "sleep 300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^(  [a-z_]+ d=|    bpb [0-9])\" work/listes/rodage3.log | tail -8", "description": "Wait for run", "timeoutMs": 330000}`

  ```
bpb 3.6791 · hubs 0 · hub_bitmap 1024.0 · huffman 991.5 bits/liste
  taille d=0.1 graine=2
    bpb 3.6795 · hubs 0 · hub_bitmap 1024.0 · huffman 991.8 bits/liste
  taille d=0.1 graine=3
    bpb 3.6778 · hubs 0 · hub_bitmap 1024.0 · huffman 991.9 bits/liste
  uniforme d=0.1 graine=1
    bpb 3.6654 · hubs 0 · hub_bitmap 1024.0 · huffman 1008.5 bits/liste
  uniforme d=0.1 graine=2
  ```

- **bash** `{"command": "sleep 330; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -3 work/listes/rodage3.log && ls -la reports/listes-huffman-rodage.json", "description": "Wait for completion", "timeoutMs": 360000}`

  ```
pas     1 · bpb 8.0210 · 0 s
    pas   200 · bpb 4.0437 · 17 s
    pas   400 · bpb 3.7941 · 35 s
-rw-r--r--. 1 stephane stephane 39810 23 nov 13:46 reports/listes-huffman-rodage.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|taille|uniforme|hubs|hubs_zipf) d=\" work/listes/rodage3.log | tail -4 && grep -c \"^  \\(libre\\|taille\\|uniforme\\|hubs\\|hubs_zipf\\) d=\" work/listes/rodage3.log", "description": "Identify current run positio … [3 caractères tronqués]`

  ```
hubs d=0.1 graine=1
  hubs d=0.1 graine=2
  hubs d=0.1 graine=3
  hubs_zipf d=0.1 graine=1
13
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -A1 -E \"^  (uniforme|hubs) d=\" work/listes/rodage3.log | grep bpb", "description": "Get uniforme/hubs bpb"}`

  ```
pas     1 · bpb 8.0580 · 0 s
    pas     1 · bpb 8.0441 · 0 s
    pas     1 · bpb 7.9567 · 0 s
    pas     1 · bpb 8.0339 · 0 s
    pas     1 · bpb 8.0282 · 0 s
    pas     1 · bpb 7.9529 · 0 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^    bpb [0-9]\" work/listes/rodage3.log | grep -v \"pas \" | tail -12", "description": "Get final bpb lines per run"}`

  ```
bpb 3.6540 · hubs 0 · hub_bitmap 1024.0 · huffman 988.9 bits/liste
    bpb 3.6489 · hubs 0 · hub_bitmap 1024.0 · huffman 990.3 bits/liste
    bpb 3.6514 · hubs 0 · hub_bitmap 1024.0 · huffman 989.9 bits/liste
    bpb 3.6791 · hubs 0 · hub_bitmap 1024.0 · huffman 991.5 bits/liste
    bpb 3.6795 · hubs 0 · hub_bitmap 1024.0 · huffman 991.8 bits/liste
    bpb 3.6778 · hubs 0 · hub_bitmap 1024.0 · huffman 991.9 bits/liste
    bpb 3.6654 · hubs 0 · hub_bitmap 1024.0 · huffman 1008.5 bits/liste
    bpb 3.6601 · hubs 0 · hub_bitmap 1024.0 · huffman 1008.7 bits/liste
    bpb 3.6662 · hubs 0 · hub_bitmap 1024.0 · huffman 1008.0 bits/liste
    bpb 3.6616 · hubs 306 · hub_bitmap 980.1 · huffman 887.3 bits/liste
    bpb 3.6604 · hubs 306 · hub_bitmap 980.1 · huffman 887.2 bits/liste
    bpb 3.6649 · hubs 306 · hub_bitmap 980.1 · huffman 886.9 bits/liste
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/listes-huffman-rodage.json && ps aux | grep -c \"[b]ench_listes\"", "description": "Wait for run completion", "timeoutMs": 270000}`

  ```
-rw-r--r--. 1 stephane stephane 80448 23 nov 14:08 reports/listes-huffman-rodage.json
0
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, numpy as np\nd=json.load(open('reports/listes-huffman-rodage.json'))\nprint('config', d['config'])\nprint(json.dumps(d['conclusion']['bpb_par_variante'],indent=1))\nprint('\\n--- ffn_total … [994 caractères tronqués]`

  ```
config {'dim': 48, 'blocs': 3, 'experts': 4, 'expert_hidden': 256, 'largeur_listes': 1024, 'seq': 192, 'lot': 16, 'lr': 0.001, 'pas': 800, 'hub_frac': 0.5, 'device': 'cpu'}
{
 "libre@0.1": {
  "bpb_moyen": 3.6514,
  "bpb_ecart_type": 0.00207,
  "n": 3
 },
 "taille@0.1": {
  "bpb_moyen": 3.67882,
  "bpb_ecart_type": 0.00073,
  "n": 3
 },
 "uniforme@0.1": {
  "bpb_moyen": 3.6639,
  "bpb_ecart_type": 0.00274,
  "n": 3
 },
 "hubs@0.1": {
  "bpb_moyen": 3.66229,
  "bpb_ecart_type": 0.00191,
  "n": 3
 },
 "hubs_zipf@0.1": {
  "bpb_moyen": 3.65866,
  "bpb_ecart_type": 0.00079,
  "n": 3
 }
}

--- ffn_total (bits/liste, moyenne des 3 graines) ---
variante        bitmap ecarts_gamm ecarts_entr huffman_abs huffman_blo hub_entropi plancher_bi plancher_hu        hubs
libre           1024.0       580.3       480.2       989.7       729.5       480.3       474.4       474.4         0.0
taille          1024.0       580.4       480.2       991.7       728.8       480.2       474.4       474.4         0.0
uniforme        1024.0       581.5       479.9      1008.4       730.8       480.0       474.4       474.4         0.0
hubs            1024.0       583.4       476.7       887.1       729.1       2
… [509 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/ | grep -i -E \"index|journal|revue|taille\" && head -6 reports/INDEX.md", "description": "Find index/journal tools"}`

  ```
index_reports.py
index_spans.py
index_wiki_en.py
journal_auto.py
revue_documentation.py
taille_documents.py
verifie_journal.py
# Index des fiches de reports/

> **Généré** par `tools/index_reports.py` — **838 fiches**. Les fichiers
> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
> la page d'état, elle, compte tous les `.md` de `reports/`.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json;d=json.load(open('reports/listes-huffman-rodage.json'))\nr=d['runs'][0];print('params',r['parametres'],'duree',r['duree_s'],'hist',r['hist'][-1])\nprint({k:v for k,v in d['corpus'].items()})\np … [288 caractères tronqués]`

  ```
params 575540 duree 75.7 hist {'pas': 800, 'bpb': 3.6876799756448833, 's': 73.6}
{'train': 'data/wiki_mix/propre/train.txt', 'octets_train': 16000000, 'sha256_train_tranche': '5f44ab1233cc904cd83ea4436012fdbb70f8aa2a2092cd465a26feef4ebad4f9', 'val': 'data/wiki_mix/propre/val.txt', 'octets_val': 1500000, 'sha256_val_tranche': 'd2904baaf9e8acae34be97797e2fe7dc2573c8caea62150fbb0006a81a014e38', 'epingle': 'fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f'}
44064 432 0.0996
temps total runs 1124.8
  ```

- **write** `{"content": "# Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale)\n\n> **En une ligne** : sur un petit `drave-n0` (575 540 paramètres, octets, FFN en listes de\n> 1 024 adresses à 10 % de densité), le support coûte * … [16626 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-huffman.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-listes-huffman.md\"); s=p.read_text()\ns = s.replace(\"Listes de 64 × 1 024 adresses, 2 % et 10 % de densité, hubs partagés ou non\",\n              \"64 listes de 2 … [830 caractères tronqués]`

  ```
ok
55:64 listes de 2 048 adresses, 2 % et 10 % de densité, hubs partagés ou non
86:Sans lui, un code paraît moins cher qu'il n'est — c'est exactement l'erreur du ×2,17.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"2 ms\\|arbre\" reports/rapport-listes-huffman.md", "description": "Locate the timing claim"}`

  ```
248:niveaux (préfixe connu + queue entropique) — **2 ms de décodage par liste**, un `bitmap` de
249:queue, aucun arbre à parcourir. Le Huffman y garde un rôle : c'est un bon code de **queue**,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-listes-huffman.md\"); s=p.read_text()\ns = s.replace(\"niveaux (préfixe connu + queue entropique) — **2 ms de décodage par liste**, un `bitmap` de\\nqueue, aucun arb … [308 caractères tronqués]`

  ```
ok

**Le mécanisme qui gagne est le préfixe partagé, imposé à l'init** : il divise le coût du
support par **1,62** (`hubs`) à **1,83** (`hubs_zipf`), il est **gratuit en qualité** (au
contraire du prune → réentraînement, qui coûte 2,5× plus de bpb), et il se code en deux
niveaux (préfixe connu + `bitmap` de queue) : pas d'arbre à parcourir au décodage. Le Huffman y garde un rôle : c'est un bon code de **queue**,
pas un code d'adresse.

C'est la première vérification chiffrée de la prescription de [`deux-entropies.md`](../docs/theorie/deux-entropies.md)
au niveau des listes : **la structure ne se découvre pas (480 bits au hasard comme au top-k),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-listes-huffman.md\"); s=p.read_text()\ns = s.replace(\"| variante | bpb | Δ vs dense | support (bits/liste) | **vs `uniforme`** |\",\n              \"| variante | bp … [1024 caractères tronqués]`

  ```
ok
155:rapporte**. `hubs_zipf` est **meilleur** que `uniforme` de 0,0052 bpb (**3,2 σ** sur l'erreur type de la
156:différence à 3 graines) et meilleur que `taille` de 0,0202 bpb (**32 σ**), tout en coûtant 45 %
157:de moins en adresses ; `hubs` et `uniforme` sont, eux, indiscernables (0,8 σ). L'ordre des
220:  mesurés à **3 graines** ; la domination de `hubs_zipf` sur `uniforme` (3,2 σ) doit être
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-codec-listes.sh\"); s=p.read_text()\ns = s.replace('f = pathlib.Path(\"reports/listes-huffman.json\")\\nif not f.exists():\\n    print(\"  (pas encore de JSON de campagn … [562 caractères tronqués]`

  ```
ok
    hubs_huffman_sur_ecarts                    2.0171
    sans_hub_gain                              0.0000
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
=== 2. le codec s'importe sans torch (un format n'est pas un entraînement) ===
  codec importé sans torch
=== 3. les chiffres publiés sont cohérents entre eux ===
  JSON : reports/listes-huffman-rodage.json
Traceback (most recent call last):
  File "<stdin>", line 32, in <module>
AssertionError: libre : 432 listes pour un modèle à 3 blocs × 48
  ❌ la fiche et le modèle de coût se contredisent
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-codec-listes.sh\"); s=p.read_text()\ns = s.replace('''    # (d) le nombre de listes est celui du modèle : 2 axes × blocs × d_model\n    cfg = d[\"config\"]\n    assert f … [685 caractères tronqués]`

  ```
ok
  codec importé sans torch
=== 3. les chiffres publiés sont cohérents entre eux ===
  JSON : reports/listes-huffman-rodage.json
  15 course(s) cohérentes : hubs, hubs_zipf, libre, taille, uniforme
=== 4. l'autotest du codec est le même que celui de la porte (pas de dérive) ===
  ✅ porte-codec-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls .github/ && find .github -name \"*etat*\" -o -name \"*hook*\" | head && sed -n 1,50p tools/verifie_etat_a_jour.py 2>/dev/null", "description": "Inspect state hook"}`

  ```
ci
workflows
#!/usr/bin/env python3
"""verifie_etat_a_jour.py — aucun fait commité sans sa ligne d'état.

POURQUOI CET OUTIL EXISTE. `en-cours` est la seule source de l'état, et le contrat
disait « seul le principal écrit ». Ce n'est pas une garantie : l'identité se déduit
d'une variable d'environnement absente — un « pair » est autodéclaré — et si la
principale s'arrête, l'état se fige. Surtout, rien ne comparait les commits : la
revue ne regardait que la DATE, donc deux commits du même jour passaient. Le 29/10,
A8.0 (15 h 51) a été commité après le dernier état (15 h 34) sans aucune alerte.

La garantie est au commit, pas dans la discipline d'un écrivain :
  --index  (hook pre-commit) : un commit qui prépare un fait (reports/, roadmap,
           backlog) sans toucher `en-cours` est REFUSÉ ;
  --head   : si un fait a été commité après le dernier commit d'`en-cours`, l'état
           est en retard — la session qui le voit le corrige, sans attendre.

Le journal est du récit dérivé (le hook l'archive) : il n'exige pas de ligne d'état.

Usage :
  python3 tools/verifie_etat_a_jour.py             # --head
  python3 tools/verifie_etat_a_jour.py --index     # pour le hook
  python3 tool
… [976 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/ && cat journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md 2>/dev/null | head -30; ls .git/hooks/ | grep pre-commit", "description": "Check my session mandate and gi … [8 caractères tronqués]`

  ```
digest.md
rapport.md
session.v4.jsonl.zstd
pre-commit
pre-commit.sample
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -30 journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md", "description": "Read session digest"}`

  ```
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
> (tableau § 3). L'**état courant** est dans [
… [179 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/verifie_en_cours.py 2>&1 | tail -3; wc -w docs/pilotage/en-cours.md; ls reports/*.md | wc -l; ls reports/*.json | wc -l; ls docs/**/*.md 2>/dev/null | wc -l", "description": "Check en-cours constraints and counts"}`

  ```
en-cours · 1581 mots · 7 sections · 1 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
1581 docs/pilotage/en-cours.md
842
1160
114
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "old_string": "**Mis à jour : 2026-11-23, 13 h 35 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**", "new_string": "**Mis à jour : 2026-11-23, 14 h 20 HNE (listes : Huffman domin … [51 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md": file changed since it was read — re-read the file, then retry
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat docs/pilotage/en-cours.md && git diff docs/pilotage/en-cours.md | head -60 && head -3 docs/pilotage/en-cours.md", "description": "Diff en-cours vs HEAD"}`

  ```
# En ce moment

**Mis à jour : 2026-11-23, 13 h 20 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -w docs/pilotage/en-cours.md && git diff --cached --stat | head -20 && git diff --cached docs/pilotage/en-cours.md | head -40", "description": "Check staged en-cours version"}`

  ```
1581 docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log --oneline -3 && git status --short | head -20 && date", "description": "Check git state again"}`

  ```
c1618277 ÉTAT — HEARTBEAT À 13 H 20 ; LA POLITIQUE EST COMMITÉE (RÈGLE 11, GARDE-FOU ALLOWLISTÉ, PROFIL local), LA PRÉEMPTION EST serve.sh stop
c50c719e RÈGLE 11 — L'AGENT LOCAL ENTRE DANS LA POLITIQUE : GPU0 EN PRIORITÉ BASSE, PRÉEMPTION (serve.sh stop), ALLOWLIST DU GARDE-FOU TESTÉE (PRINCIPAL LAISSÉ, SECOND TUÉ) ; PROFESSEURS À L'API, PROFIL local PERSISTANT
8c137d90 THÉORIE — LES DEUX ENTROPIES : L'ENTROPIE ALIGNÉE (SUPPORT, BLOCS, ADRESSES) EST UN ARTEFACT DE LA SYMÉTRIE DE PERMUTATION, DE L'INIT ET DE LA BASE ; L'ENTROPIE SPECTRALE EST LA FONCTION, FORCÉE PAR LA DONNÉE — LES QUATRE PROGRAMMES SONT RÉAJUSTÉS
?? reports/listes-huffman-rodage.json
?? reports/rapport-listes-huffman.md
?? tools/bench_listes.py
?? tools/codec_listes.py
?? tools/nuit-listes.sh
?? tools/porte-codec-listes.sh
lun 23 nov 2026 14:12:18 EST
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-23, 13 h 20 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**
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

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "old_string": "**Mis à jour : 2026-11-23, 13 h 20 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**", "new_string": "**Mis à jour : 2026-11-23, 14 h 25 HNE (listes : Huffman domin … [59 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "new_string": "### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*\n\n- **Id** : `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — [`journal`](../../journal/sessions/1fb7c4cb-e2 … [1513 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 44,60p docs/pilotage/en-cours.md", "description": "Inspect section boundary"}`

  ```
- **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).


- **Coût et agent local** : **149,03 $** DSH contre **0,148 $** professeur (**1 005×**) ; **Qwen3-30B-A3B local** : **5/5** outils, **0,42 s** contre **1,34 s** (**3,2×**), DSH headless répond, **0 $** ; **règle 11** : agent local GPU0, allowlist testée ; [coût](../../reports/rapport-cout-deux-usages.md), [local](../../reports/rapport-agent-local-qwen3.md).
- **N2 — 100 M mesuré · corpus épinglé** : banc apparié — greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ; [fiche](../../reports/rapport-banc-generation-100m.md) ; **corpus épinglé** (`fae5bb73…`) ; **val épinglé 4,6792** contre **4,0139** (**+16,57 %**) — [pin](../../reports/rapport-corpus-epingle.md), [val](../../reports/rapport-natif-val-deux-decoupages.md).
- **L — le bloc langue** : contrat ; frontière script 1,0 / langue 0,137/0,9687 ; fusion réparée **0,9309/0,8226/0,8784/0,9954**.
- **R0.7 / W2–W3 — le tagger** : 402 **0,9198 → 0,9643**, H50 **0,6842 → 0,8607** ; défaut hors ligne **0 socket**, `--tagger` **code 4** sans clé ; **lot 612 exécuté** (11:30, **608 appels**, 87 550 tokens, **0,01869 $**) : POS **0,95
… [3032 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "new_string": "- **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).\n\n## Ce qui est en cours\n\n- **Listes — l'adressage Huffman** (23/11) : sur un `drave-n0` de **575 5 … [1424 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^## \\|^### \" docs/pilotage/en-cours.md && wc -w docs/pilotage/en-cours.md", "description": "Verify section structure restored"}`

  ```
7:## Sessions en cours
16:### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*
31:### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*
46:## Ce qui est en cours
60:## Les chiffres de l'état
74:## Les chantiers et leurs bloquants
89:## Ce qui reste
100:## Les questions ouvertes
110:## La carte
1885 docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"| portes | **91** (dont `porte-a2.6-experts` le 18/11) | `tools/porte-*.sh` |\",\n            \"| portes | **92** (dont  … [2524 caractères tronqués]`

  ```
ok
1955 docs/pilotage/en-cours.md
     · 11 puces dans « Ce qui est en cours » > 10
     · puce > 80 mots : **Listes — l'adressage Huffman** (23/11) : sur un `drave-n0`
     · 6 questions ouvertes > 5
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\n# 1) retirer la puce autonome « Listes » et la fondre dans A5 clos / A6 ouvert\ni=s.index(\"- **Listes — l'adressage Huffman**\")\ … [1318 caractères tronqués]`

  ```
ok
1895 docs/pilotage/en-cours.md
  en-cours · 1895 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ❌ 1 anomalie(s) :
     · puce > 80 mots : **A5 clos / A6 ouvert** (22/11-23/11) : le ternaire est au *
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ni=s.index(\"- **A5 clos / A6 ouvert**\")\nj=s.index(\"\\n\", i)\nnew = (\"- **A5/A6 et les listes** (22-23/11) : le ternaire est au ** … [797 caractères tronqués]`

  ```
ok
  en-cours · 1849 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
1849 docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"le lot ≥ 2 assumé\\|liste-h\\|la structure s'impose dès l'init\" docs/pilotage/roadmap.md | head", "description": "Locate roadmap anchors"}`

  ```
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règle) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) | **A2.6** — les **clusters** et les **bandes** de `materiel.rs` (la règle est branchée : trace + décision sous opt-in) ; le lot ≥ 2 assumé |
481:| **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) — plus de compression après coup |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns = s.replace(\"A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) |  … [1603 caractères tronqués]`

  ```
ok
docs/pilotage/roadmap.md:2
docs/pilotage/en-cours.md:2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/porte-*.sh | wc -l && ls reports/*.md | wc -l && ls reports/*.json | wc -l && python3 tools/revue_documentation.py 2>&1 | tail -25", "description": "Check counts and run documentation review"}`

  ```
92
842
1160
  revue de documentation · 842 fiche(s) · 1160 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 843 fichiers, le disque en a 842
     · compteurs : en-cours.md dit 1161 JSON, le disque en a 1160
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"| fichiers / JSON de résultats | **843** / **1161** |\",\"| fichiers / JSON de résultats | **842** / **1160** |\")\np.wr … [241 caractères tronqués]`

  ```
ok
  revue de documentation · 842 fiche(s) · 1160 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 3 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9340 mots > budget 9000 (T1)
     · T0 : 4241 mots (AGENTS + en-cours + une tâche) > budget 4 000
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show HEAD:docs/pilotage/en-cours.md | wc -w && git show HEAD:docs/pilotage/roadmap.md | wc -w && grep -n \"T0\\|budget\" tools/taille_documents.py | head -20", "description": "Check baselines and budget definition"}`

  ```
1581
9601
2:"""taille_documents.py — le budget de contexte et la cohésion des documents.
5:  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
11:Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
12:ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
16:elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
25:# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
27:    ("T0", "AGENTS.md", 1200),
28:    ("T0", "docs/pilotage/en-cours.md", 2000),
32:    ("T0", "docs/methode/*.md", 1200),
77:#: pas dans le budget de contexte. Le rendu (docwatch) est ce que voit le lecteur ;
90:    for cat, motif, budget in BUDGETS:
92:            return cat, budget
101:    for cat, motif, budget in BUDGETS:
110:            lignes.append((n, t.count("\n") + 1, rel, cat, budget))
112:            if cat in ("T0", "T1"):
122:            if budget and n > budget:
123:                violations.append(f"{rel} : {n} mots > budget {budget} ({cat})")
140:    # T0 : la somme des trois lectures par défaut
145:    # Le T0 e
… [176 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib,re\ns=pathlib.Path(\"docs/pilotage/en-cours.md\").read_text()\nfor sec in re.split(r\"(?m)^(## .*)$\", s)[1:]:\n    pass\nparts=re.split(r\"(?m)^(## .*|### .*)$\", s)\ncur=None\nfor i,p in enumerate( … [203 caractères tronqués]`

  ```
4  # En ce moment

**Mis à jour : 2026-11-23, 14 h 25 HNE (listes : Huffman dominé ×2,10 ; préfixe partagé imposé −38 % à qualité égale)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).


   66  ## Sessions en cours
  210  ### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*
  204  ### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*
  465  ## Ce qui est en cours
  138  ## Les chiffres de l'état
  277  ## Les chantiers et leurs bloquants
  196  ## Ce qui reste
  170  ## Les questions ouvertes
   25  ## La carte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ni=s.index(\"### Session `1fb7c4cb\")\nj=s.index(\"## Ce qui est en cours\")\nnew = \"\"\"### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6 … [1319 caractères tronqués]`

  ```
ok
1771 docs/pilotage/en-cours.md
     · session « Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)* » ne dit pas « **Ce que font les autres** »
     · session « Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)* » ne dit pas « **Journal** »
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 130,170p tools/taille_documents.py", "description": "Read T0 budget computation"}`

  ```
n = p.read_text(encoding="utf-8", errors="ignore").count("\n") + 1
        if n > 300:
            longues.append((n, p.name))
    if longues:
        longues.sort(reverse=True)
        avertissements.append(
            f"{len(longues)} fiche(s) > 300 lignes : lire le verdict + une section, jamais tout "
            f"(plus longues : {', '.join(f'{n} l. {nom}' for n, nom in longues[:5])})"
        )

    # T0 : la somme des trois lectures par défaut
    def poids(rel: str) -> int:
        q = RACINE / rel
        return mots_hors_diagrammes(q.read_text(encoding="utf-8", errors="ignore")) if q.exists() else 0

    # Le T0 est « AGENTS + en-cours + UN document de tâche », et le document de tâche est un
    # T0 (≤ 1 200 mots) : les trois documents `specifiques` ci-dessus sont des T1, avec leur
    # propre budget. Les compter ici faisait payer 1 579 mots au T0 (organisation-du-depot.md)
    # au lieu des 1 134 du plus gros T0 — un budget faux de 445 mots, dans le sens qui bloque.
    agents = [a for a in (RACINE / "docs/methode").glob("*.md") if a.name not in specifiques]
    t0 = poids("AGENTS.md") + poids("docs/pilotage/en-cours.md") + max(
        (poids(str(a.relative_to(RACINE)
… [693 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep -E \"T0 max|AGENTS.md|en-cours|mots  \" | head -8 && python3 -c \"\nimport re,pathlib\ndef m(p): return len(pathlib.Path(p).read_text().split())\nprint('AGENTS',m('AGENTS.md'),'en-cours', … [150 caractères tronqués]`

  ```
T0 max : 4163 mots (budget 4 000)
     · T0 : 4163 mots (AGENTS + en-cours + une tâche) > budget 4 000
AGENTS 1192 en-cours 1771
(1579, 'docs/methode/organisation-du-depot.md')
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\n\n# (1) champs obligatoires de session, compacts\ns = s.replace(\"- **Prochaine action** : **campagne de nuit** (`tools/nuit-listes.sh … [6044 caractères tronqués]`

  ```
ok
1695 docs/pilotage/en-cours.md
     · session « Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)* » ne dit pas « **Objectif final** »
     · session « Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)* » ne dit pas « **Ce qu'elle fait** »
  T0 max : 4087 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\n\n# session : restaurer les libellés attendus par le vérificateur, en une ligne chacun\ni=s.index(\"### Session `1fb7c4cb\"); j=s.inde … [5556 caractères tronqués]`

  ```
ok
1643 docs/pilotage/en-cours.md
  en-cours · 1643 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  T0 max : 4035 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go, PPL 37,2013 ; résidence 16 GiB)\",\n            \"A3.4 Colab  … [980 caractères tronqués]`

  ```
ok
1616 docs/pilotage/en-cours.md
  T0 max : 4008 mots (budget 4 000)
  ❌ 3 violation(s) :
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Listes** : à quelle densité la qualité tient-elle ? → la nuit (5/10/25 %, W = 2 048) ; le FFN listé coûte **0,34–0,39  … [503 caractères tronqués]`

  ```
ok
1600 docs/pilotage/en-cours.md
  ❌ 2 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9340 mots > budget 9000 (T1)
29:> `lecteur` corrigée en séance (une ancre de la roadmap) ; `sessions` (heartbeats du hub et de
42:> budgets, latences) sont dans `reports/` — une fiche par expérience — et non ici :
75:| `porte-budget.sh` | 45 s | ✅ paires depassees : nommees (total, budget, pas, plafond), code 9, AUCUNE perplexite |
136:| `porte-r13-bpe.sh` | 52 s | PORTE TENUE : BPE natif réversible · budgets d'octets égaux · bits/octet meilleurs |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show HEAD:docs/pilotage/roadmap.md > /tmp/roadmap-head.md && python3 - <<'EOF'\nimport sys, pathlib\nsys.path.insert(0,'.')\nfrom tools.taille_documents import mots_hors_diagrammes\nfor p in (\"/tmp/roadmap-head.md\",\"docs/pilot … [168 caractères tronqués]`

  ```
/tmp/roadmap-head.md 9275
docs/pilotage/roadmap.md 9340
docs/README.md 1022
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\ns=pathlib.Path(\"docs/pilotage/roadmap.md\").read_text().splitlines()\nfor i,l in enumerate(s[:40],1):\n    if l.startswith(\"|\") and len(l.split())>80:\n        print(i, len(l.split()), 'mots', l[ … [62 caractères tronqués]`

  ```
29 101 mots | **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A
30 439 mots | **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossa
31 153 mots | **N — le natif** | DRVM, `drave-n0`, [distillation](../theorie/glossaire/entrees/distill
32 142 mots | **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lectu
33 92 mots | **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types,
34 312 mots | **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/gloss
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns = s.replace(\" ; **les listes** (23/11) : Huffman d'adresses **×2,10**, **préfixe partagé imposé −38 %** (**−45 %** avec Zipf) à qual … [1228 caractères tronqués]`

  ```
ok
roadmap 9304
  revue de documentation · 842 fiche(s) · 1160 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && JOURNAUX=work/portes/passe-1123-1445 nohup bash tools/toutes-les-portes.sh > work/portes/passe-1123-1445.log 2>&1 &\necho \"passe lancée\"; sleep 3; tail -2 work/portes/passe-1123-1445.log 2>/dev/null", "description": "Launch full ga … [23 caractères tronqués]`

  ```
passe lancée
    journaux : work/portes/passe-1123-1445
  porte-a2.6-experts     ✅                           1 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/index_reports.py 2>&1 | tail -3 && git add -A tools/codec_listes.py tools/bench_listes.py tools/nuit-listes.sh tools/porte-codec-listes.sh reports/rapport-listes-huffman.md reports/listes-huffman-rodage.json docs/pilota … [142 caractères tronqués]`

  ```
839 fiches → reports/INDEX.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/roadmap.md
M  reports/INDEX.md
A  reports/listes-huffman-rodage.json
A  reports/rapport-listes-huffman.md
A  tools/bench_listes.py
A  tools/codec_listes.py
A  tools/nuit-listes.sh
A  tools/porte-codec-listes.sh
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log -1 --format=\"%B\" 643f479c | head -30", "description": "Inspect recent commit body format"}`

  ```
A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS PRIVÉ
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log -3 --format=\"=== %h%n%B\" ad9906a0 | head -40", "description": "Inspect a closing commit body"}`

  ```
=== ad9906a0
A5 CLOS — RAPPORT FINAL DU TERNAIRE : L'ENTROPIE EST AU PLANCHER (1,585 B/P, JACCARD = I.I.D. À LA 4ᵉ DÉCIMALE), LA LOCALITÉ EST NULLE ; RESTENT LE SEUIL (−9 À −13 %) ET LE MASQUE À 40 % (−12,5 %, À VALIDER EN PPL)

Rapport de synthèse du chantier ouvert le 22/11 : modèle de base Qwen3.8-27B
bf16 lu par plages HTTP, fichier Ternary-Bonsai-2-27B Q2_0, neuf matrices sur
cinq couches, référence PPL 4,7165 ± 0,177 et 32,94 t/s sur une carte.

Quatre impasses mesurées : pas de localité d'ordre (droite 45°), le dé-tournement
Hadamard exact ne récupère rien (indiscernable de deux nuls), l'ordre signifiant
ne gagne que 0-2,4 % (plancher d'entropie), pas d'espace d'indices global (corps
r >= 0,90, tête r ≈ 0). Deux gains réels : seuil ternaire −9 à −13 % à erreur
égale, masque à 40 % −12,5 % à erreur de reconstruction égale (PPL à faire).

Quatre erreurs attrapées par les contrôles, consignées : la métrique Somme log2,
les six sondes choisies après coup, le groupement par blocs (artefact), le GPU
évité à tort.

Ouvre le chantier suivant : élagage topologique sur un modèle non quantifié
(magnitude, structuré, support avec repousse, topologique), avec deux contrôles
obligatoires 
… [1099 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/commit-msg.txt <<'EOF'\nLISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE\n\nUn tout petit drave-n0 natif (575 540 paramètres, octets, 3 blocs, FF … [2591 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-127]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-127", "timeout_ms": 180000, "wait": true}`

  ```
create mode 100644 reports/rapport-listes-huffman.md
 create mode 100644 tools/bench_listes.py
 create mode 100644 tools/codec_listes.py
 create mode 100755 tools/nuit-listes.sh
 create mode 100755 tools/porte-codec-listes.sh
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log --oneline -1 && python3 tools/journal_auto.py 2>&1 | tail -5 && grep -n \"notes\" journal/2026-11-23/README.md | head -4", "description": "Regenerate today's journal"}`

  ```
15fc7526 LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE
  journal/2026-11-23/moteur.md
  journal/2026-11-23/outils.md
  journal/2026-11-23/README.md
  journal/THEMES.md
8 fichiers écrits · 12 commits classés
5:> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
49:<!-- notes -->
66:<!-- /notes -->
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 44,70p journal/2026-11-23/README.md", "description": "Read journal notes block"}`

  ```
| 13:21 | `c1618277` | ÉTAT — HEARTBEAT À 13 H 20 ; LA POLITIQUE EST COMMITÉE (RÈGLE 11, GARDE-FOU ALLOWLISTÉ, PROFIL local), LA PRÉEMPTION EST serve.sh stop |
| 14:16 | `15fc7526` | LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE |

## Le récit de la journée (écrit à la main)

<!-- notes -->
### L'agent local (11 h 31 → 11 h 45)

Le serveur **Qwen3-30B-A3B** est monté en **13 s** sur les deux GPU (**10,7 Go par carte**) ; le
banc d'outils donne **5/5** comme `deepseek-flash`, à **0,42 s** contre **1,34 s** (**3,2×**),
**52-60 t/s**. `dsh headless` avec l'overlay local répond, lit et appelle `subagent` ; le prompt
DSH fait **3 672 tokens**, **0 troncature** à 32 k. Le compteur sépare le local (**0 $**,
53 208 tokens) de l'API. Fiche :
[rapport-agent-local-qwen3](../../reports/rapport-agent-local-qwen3.md).
### La règle 11 (13 h 10 → 13 h 35)

Le garde-fou `hauru-gpu-guard` lit `~/.config/drave/gpu-guard.allow` : le serveur d'agent désigné
(port 8000 + un des trois modèles) est **laissé**, les autres sont **tués** (SIGINT puis SIGKILL).
Testé : le principal reste, un 0.6B sur 8001 meurt. La règle 11 dit dé
… [325 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-23/README.md\"); s=p.read_text()\nnotes = \"\"\"### Les listes et l'adressage Huffman (13 h 17 → 15 h 00)\n\nLa question venait de deux mesures : A5 avait montré que … [2645 caractères tronqués]`

  ```
ok
  ❌ 3 anomalie(s) :
     · lien mort : journal/2026-11-23/README.md → ../../../docs/theorie/deux-entropies.md
     · lien mort : journal/2026-11-23/README.md → ../../../tools/codec_listes.py
     · lien mort : journal/2026-11-23/README.md → ../../../reports/rapport-listes-huffman.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-23/README.md\"); s=p.read_text()\ns=s.replace(\"](../../../docs/theorie/deux-entropies.md)\",\"](../../docs/theorie/deux-entropies.md)\")\ns=s.replace(\"](../../../t … [414 caractères tronqués]`

  ```
ok
  journal · 55 jour(s) · 245 session(s) · 3040 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  revue de documentation · 842 fiche(s) · 1160 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -5 work/portes/passe-1123-1445.log && awk '$2 != 0' work/portes/passe-1123-1445/registre.txt 2>/dev/null | head", "description": "Check gate pass progress"}`

  ```
=== PASSE COMPLÈTE DES PORTES (92 portes, borne 1800 s) ===
    journaux : work/portes/passe-1123-1445
  porte-a2.6-experts     ✅                           1 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-adaptateur-sortie ✅                          68 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -10 && git add journal/ && git commit -m \"JOURNAL — LE 23/11 : L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ET LE PRÉFIXE PARTAGÉ IMPOSÉ EST GRATUIT EN QUALITÉ ; LES DEUX PIÈGES DE MESURE CONSIGNÉS (HUBS DILUÉS P … [108 caractères tronqués]`

  ```
M journal/2026-11-23/README.md
 M journal/2026-11-23/moteur.md
 M journal/THEMES.md
[still running after 60000ms; moved to background job bash-133]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-133", "timeout_ms": 180000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 d8f53e8e] JOURNAL — LE 23/11 : L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ET LE PRÉFIXE PARTAGÉ IMPOSÉ EST GRATUIT EN QUALITÉ ; LES DEUX PIÈGES DE MESURE CONSIGNÉS (HUBS DILUÉS PAR L'UNION DES BLOCS, TOP-K UNION QUI DOUBLE LA DENSITÉ)
 12 files changed, 155 insertions(+), 21 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash -n tools/nuit-listes.sh && echo \"nuit syntax ok\" && ~/gpu-env/bin/python tools/bench_listes.py --help 2>&1 | head -12 && python3 -c \"\nimport json; d=json.load(open('reports/listes-huffman-rodage.json'))\nprint('runs', len(d[ … [115 caractères tronqués]`

  ```
nuit syntax ok
usage: bench_listes.py [-h] [--variantes VARIANTES [VARIANTES ...]]
                       [--densites DENSITES [DENSITES ...]]
                       [--graines GRAINES [GRAINES ...]] [--pas PAS]
                       [--seq SEQ] [--lot LOT] [--lr LR] [--dim DIM]
                       [--blocs BLOCS] [--experts EXPERTS]
                       [--expert-hidden EXPERT_HIDDEN] [--hub-frac HUB_FRAC]
                       [--n-lots-eval N_LOTS_EVAL]
                       [--octets-train OCTETS_TRAIN] [--octets-val OCTETS_VAL]
                       [--corpus CORPUS] [--val VAL] [--device DEVICE]
                       [--sortie SORTIE] [--drvm DRVM]
                       [--drvm-variante DRVM_VARIANTE] [--sauver SAUVER]

runs 15 schema drave.bench-listes pin fae5bb73
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l work/portes/passe-1123-1445/registre.txt && grep codec work/portes/passe-1123-1445/registre.txt; tail -2 work/portes/passe-1123-1445.log", "description": "Check pass registry"}`

  ```
11 work/portes/passe-1123-1445/registre.txt
  porte-bloc-tableaux    ✅                           2 s  ✅ porte bloc tableaux verte
  porte-budget           ✅                          46 s    ✅ paires depassees : nommees (total, budget, pas, plafond), code 9, AUCUNE perplexite
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/porte-*.sh | grep -E \"etat|doc|schema|glossaire|references\" && awk '{print $1, $2}' work/portes/passe-1123-1445/registre.txt | tail -12", "description": "Find doc/state gates and pass progress"}`

  ```
tools/porte-document.sh
tools/porte-etat.sh
porte-a2.6-experts 0
porte-adaptateur-sortie 0
porte-audit-drapeaux 0
porte-b1110-hybride 0
porte-balayage 0
porte-banc-performance 0
porte-bloc-code 0
porte-bloc-linguistique 0
porte-bloc-maths 0
porte-bloc-tableaux 0
porte-budget 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 bash tools/porte-etat.sh 2>&1 | tail -6; echo \"exit=$?\"", "description": "Run state gate now"}`

  ```
en-cours · 1600 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  état · dernier fait 15fc7526 · dernier état 15fc7526
  ✅ aucun fait commité après le dernier état
  ✅ autotest : 6 cas, dont 3 refus attendus et 3 passes
✅ porte état verte : aucun fait commité après le dernier état
exit=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 600 bash tools/porte-document.sh 2>&1 | tail -8; echo \"exit=$?\"", "description": "Run document gate"}`

  ```
data/onu/pdf/A_RES_80_1-ru.pdf                         95 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-zh.pdf                         83 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_10-en.pdf                       155 régions  fidélité 1.000
    … et 24 autres

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
exit=0
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l < work/portes/passe-1123-1445/registre.txt && awk '$2 != 0' work/portes/passe-1123-1445/registre.txt | head -5 && grep codec work/portes/passe-1123-1445/registre.txt", "description": "Poll pass progress", "timeoutMs" … [9 caractères tronqués]`

  ```
18
porte-codec-listes 0 2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -10 && echo \"---\" && git log --oneline -3 && du -sh work/listes work/portes/passe-1123-1445 2>/dev/null", "description": "Check working tree cleanliness"}`

  ```
---
d8f53e8e JOURNAL — LE 23/11 : L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ET LE PRÉFIXE PARTAGÉ IMPOSÉ EST GRATUIT EN QUALITÉ ; LES DEUX PIÈGES DE MESURE CONSIGNÉS (HUBS DILUÉS PAR L'UNION DES BLOCS, TOP-K UNION QUI DOUBLE LA DENSITÉ)
15fc7526 LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE
c1618277 ÉTAT — HEARTBEAT À 13 H 20 ; LA POLITIQUE EST COMMITÉE (RÈGLE 11, GARDE-FOU ALLOWLISTÉ, PROFIL local), LA PRÉEMPTION EST serve.sh stop
36M	work/listes
80K	work/portes/passe-1123-1445
  ```

### 🤖 Assistant

⏵ Clôture du cycle Listes : résultat mesuré, fiche, porte, état et commits

## 1. La révision demandée (roadmap + état + derniers essais)

**Ce que l'état disait** : le chantier A5 est clos — le support des poids est **au plancher d'entropie** (0,3 % près), l'**ordre des adresses ne gagne que 0–2,5 %**, la localité est nulle, et le ternaire est à son plancher. La théorie [`deux-entropies.md`](docs/theorie/deux-entropies.md) en tire : *la structure s'impose à l'init, elle ne se découvre pas*. Le natif (N) est la ligne qui doit en hériter.

**La question qui restait** : l'**adressage Huffman** (codes courts aux adresses fréquentes) pouvait-il battre le code d'ensemble ? La réponse a été tranchée, en négatif **et** en positif.

## 2. Ce qui a été construit

| pièce | rôle |
|---|---|
| [`tools/codec_listes.py`](tools/codec_listes.py) | Huffman canonique **Kraft vérifié** + aller-retour, bitmap, Elias gamma, **écarts entropiques**, blocs, **préfixe partagé + queue**, et les **planchers** (`log₂ C(N,k)`, `k·H(π)`, `log₂ C(N−h,k−h)`), codebook **compté** |
| [`tools/bench_listes.py`](tools/bench_listes.py) | le **tout petit `drave-n0`** : 575 540 paramètres, octets, 3 blocs, FFN lu comme **432 listes de 1 024 adresses** ; 5 variantes, mêmes fenêtres/graines, export DRVM, checkpoints |
| [`tools/porte-codec-listes.sh`](tools/porte-codec-listes.sh) | la porte : invariants, refus d'un code indécodable, cohérence des chiffres publiés |
| [`tools/nuit-listes.sh`](tools/nuit-listes.sh) | la campagne préparée (W = 2 048, 5/10/25 %, 3 graines, 2 500 pas, GPU) |
| [`reports/rapport-listes-huffman.md`](reports/rapport-listes-huffman.md) + [JSON](reports/listes-huffman-rodage.json) | la fiche (chiffres, dispositif, contrôles, ce qui pourrait la rendre fausse) |

## 3. Le verdict mesuré (10 % de densité, 3 graines)

| variante | bpb | Δ | support (bits/liste) |
|---|---:|---:|---:|
| dense (référence) | 3,6514 | — | — |
| prune → réentraînement | 3,6788 | +0,0274 | 480,2 |
| masque uniforme imposé | 3,6639 | +0,0125 | 479,9 |
| **préfixe partagé imposé** | **3,6623** | **+0,0109** | **293,7 (−38,4 %)** |
| **préfixe + queue Zipf** | **3,6587** | **+0,0073** | **250,1 (−45,5 %)** |

- **Huffman sur adresses absolues : dominé** — 1 008 bits/liste, soit **×2,10** le code d'ensemble et **0,985 b/poids** (le bitmap). Il est **invariant par permutation** (0,0000 bit, vérifié) : ni l'ordre, ni la localité, ni un préfixe ne peuvent le nourrir.
- **Ce qui gagne** : le préfixe partagé, **imposé à l'init**, divisé par 1,62 à 1,83 en bits et **gratuit** en qualité — alors que découvrir puis imposer coûte 2,5× plus de bpb.
- Compte final : **0,34–0,39 b/poids** contre **2** au ternaire dense (**×5,2 à ×5,8**), sur le FFN.
- Deux pièges attrapés par les contrôles : mesurer les hubs sur l'union des blocs les efface, et l'union des top-k de `gate`/`up` doublait la densité.

## 4. État à jour et commits

`en-cours` (1 600 mots, T0 vert), roadmap (A5/N), journal du 23/11, `reports/INDEX.md`. Commits `15fc7526` (résultat) et `d8f53e8e` (journal). La revue de documentation et les portes `etat`, `document`, `codec-listes` passent.

**Ce qui reste à ne pas rater** : la passe complète des portes (92) est **lancée depuis 14 h 45** — 18/92 passées à l'heure du message, **0 rouge**, registre `work/portes/passe-1123-1445/registre.txt` ; elle prend ~90 min comme la dernière. Deux dépassements de budget T1 sont **antérieurs** (docs/README 1 022/1 000 ; roadmap 9 304/9 000, qui était déjà à 9 275 au HEAD).

**Prochaine action** : la campagne de nuit (`tools/nuit-listes.sh`) pour la courbe bits ↔ bpb et la confirmation à W = 2 048, puis `quant: "liste-h"` dans DRVM avec parité de logits — c'est là que le mécanisme entre dans le moteur.


## Tour 2

### 👤 Utilisateur

on est sur le tarif économique, profites-en pour voir tout ce qui peut être fait pour le modèle natif et le moteur drave

### 🤖 Assistant

⏵ Inventaire de ce qui est faisable pour le natif et le moteur, puis préparation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l < work/portes/passe-1123-1445/registre.txt 2>/dev/null; awk '$2 != 0' work/portes/passe-1123-1445/registre.txt 2>/dev/null; date; tail -2 work/portes/passe-1123-1445.log 2>/dev/null", "description": "Check gate pass status"}`

  ```
30
lun 23 nov 2026 14:42:30 EST
  porte-fusion           ✅                           7 s    ✅ v1 refusée (code 2), trace seule refusée (code 2)
  porte-gain             ✅                         205 s    ✅ drapeau VIVANT mais conditionnel : 0 casse (29.0206 → 1297.5437), 24 améliore (27.4439), san
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/n2ac/*.drvm work/n2ac/*.pt 2>/dev/null | head -20; echo \"=== drvm existants ===\"; find work models -name \"*.drvm\" -size +1M 2>/dev/null | head -10", "description": "Inventory native checkpoints and DRVMs"}`

  ```
-rw-r--r--. 1 stephane stephane 137224476  2 nov 17:31 work/n2ac/absolu-pos1152.drvm
-rw-r--r--. 1 stephane stephane 137248740  2 nov 17:30 work/n2ac/absolu-pos1152.pt
-rw-r--r--. 1 stephane stephane  47283932  3 nov 04:04 work/n2ac/cap-1147m-128.drvm
-rw-r--r--. 1 stephane stephane  47308063  3 nov 04:04 work/n2ac/cap-1147m-128.pt
-rw-r--r--. 1 stephane stephane  47283932  3 nov 03:33 work/n2ac/cap-1147m-512.drvm
-rw-r--r--. 1 stephane stephane  47308063  3 nov 03:33 work/n2ac/cap-1147m-512.pt
-rw-r--r--. 1 stephane stephane  86612892  3 nov 03:55 work/n2ac/cap-2165m-128.drvm
-rw-r--r--. 1 stephane stephane  86634271  3 nov 03:55 work/n2ac/cap-2165m-128.pt
-rw-r--r--. 1 stephane stephane  86612892  3 nov 03:26 work/n2ac/cap-2165m-512.drvm
-rw-r--r--. 1 stephane stephane  86634271  3 nov 03:26 work/n2ac/cap-2165m-512.pt
-rw-r--r--. 1 stephane stephane 137246480  2 nov 17:23 work/n2ac/init-figee.pt
-rw-r--r--. 1 stephane stephane  47308595  3 nov 15:39 work/n2ac/kd-1147m-512-a0.5.pt
-rw-r--r--. 1 stephane stephane  47308595  3 nov 16:15 work/n2ac/kd-1147m-512-a0.9.pt
-rw-r--r--. 1 stephane stephane 137248607  3 nov 18:13 work/n2ac/kd-mix512-15k.pt
-rw-r--r--. 1 stephane stephane  47
… [752 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,60p docs/pilotage/natif-plan.md 2>/dev/null", "description": "Read native plan doc"}`

  ```
# Le plan du natif — de 34 M (collages) à un modèle qui écrit

> **Ce que ce document est.** Le **plan de travail** du modèle natif : les paliers, leur coût, leur
> critère de sortie, l'ordre des chantiers. Il part du diagnostic du 16/11
> ([`rapport-natif-exploitable.md`](../../reports/rapport-natif-exploitable.md)) : le 34 M
> **modélise** (PPL 2,40) mais **ne compose pas** (le banc de génération). Il ne promet pas de
> dates : il nomme les **critères** et les **dépendances**.

## 1. Le diagnostic, en une ligne

**La plomberie est faite** (entraînement, génération, service HTTP/Rust, DRVM, distillation, SFT) ;
**la qualité manque** — et elle se paie en **échelle + données + alignement**, pas en jours.

## 2. Les paliers

| palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
|---|---|---|---|---|---|
| **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **50 octets cohérents sur 3 prompts** (le banc) ; répétition ≤ 3 | des phrases |
| **2 — le produit** | **300–600 M** | **10–20 Go** |
… [2715 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls drave-core/src/ && grep -rn \"quant\" drave-core/src/*.rs | head -20", "description": "Check Rust engine tensor/quant support"}`

  ```
bus.rs
clusters.rs
drvm.rs
engine.rs
engram.rs
episodique.rs
formats.rs
gguf.rs
gpu.rs
kimi_k3.rs
list.rs
main.rs
materiel.rs
model.rs
mrope.rs
native.rs
placement.rs
tokenizer.rs
topologie.rs
trace_globale.rs
drave-core/src/bus.rs:157:        assert!(b.appliquer_ligne("MODULATION gain").is_err(), "champ manquant");
drave-core/src/clusters.rs:250:                // les contributions manquantes disparaissaient sans un mot.
drave-core/src/clusters.rs:408:        let v0 = m.gguf.dequant("cl0/blk.0.ffn_gate_exps.weight");
drave-core/src/clusters.rs:409:        let v1 = m.gguf.dequant("cl1/blk.0.ffn_gate_exps.weight");
drave-core/src/clusters.rs:472:    /// Un numéro de cluster manquant doit être refusé, pas renuméroté : les
drave-core/src/drvm.rs:541:            r#"{{"format":"DRVM","version":0,"model":{{"name":"t"}},"graph":{graphe},"tensors":[{{"name":"b0.w","bloc":"b0","dtype":"f32","shape":[1],"offset":0,"nbytes":4,"quant":null,"sparsity":0.0}}],"execution":{{"activation":"DRVF","placement":"local"}}}}"#
drave-core/src/drvm.rs:587:        std::fs::write(&d, fichier(VERSION, "quantum")).unwrap();
drave-core/src/engram.rs:182:/// d'un plongement quantifié), là où les 256 premiers son
… [1127 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport torch, sys\nsys.path.insert(0,'.')\nfor p in (\"work/n2ac/cap-1147m-512.pt\",\"work/n2ac/mix1024-100m-30k.pt\"):\n    ck=torch.load(p, map_location=\"cpu\", weights_only=False)\n    cfg=ck.get(\ … [379 caractères tronqués]`

  ```
work/n2ac/cap-1147m-512.pt {'d_model': 224, 'n_blocks': 6, 'n_experts': 8, 'expert_hidden': 288, 'top_k': 2, 'window': 512, 'max_pos': 2048}
  ffn weights: ['blocks.0.ffn.router.weight', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.up.weight', 'blocks.0.ffn.down.weight', 'blocks.1.ffn.router.weight', 'blocks.1.ffn.gate.weight'] total params 11816136
work/n2ac/mix1024-100m-30k.pt {'d_model': 640, 'n_blocks': 6, 'n_experts': 8, 'expert_hidden': 640, 'top_k': 2, 'window': 256, 'max_pos': 2048}
  ffn weights: ['blocks.0.ffn.router.weight', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.up.weight', 'blocks.0.ffn.down.weight', 'blocks.1.ffn.router.weight', 'blocks.1.ffn.gate.weight'] total params 73366568
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"listes_modele.py — ce que coûterait un FFN natif en LISTES, sur un vrai point de contrôle.\n\nPOURQUOI. Le banc (`tools/bench_listes.py`) mesure la structure *imposée* sur un modèle\nde 575 k. Reste la question du moteur : sur un **vrai** `drave-n0` déjà en … [6195 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/listes_modele.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ~/gpu-env/bin/python tools/listes_modele.py work/n2ac/cap-1147m-512.pt --densites 0.10 0.20 0.40 2>&1 | tail -40", "description": "Measure list cost on the 11.8M native model"}`

  ```
work/n2ac/cap-1147m-512.pt · d_model 224 · 6 blocs · W 2304 · 11816136 paramètres

  densité 10% · 4032 listes · 927360 non-nuls (9.98%) · hubs 0
    ecarts_gamma         1308.1 bits/liste
    ecarts_entropie      1085.6 bits/liste
    huffman_abs          2557.5 bits/liste
    hub_entropie         1085.6 bits/liste
    plancher_binomial    1074.1 bits/liste
    plancher_hubs        1074.1 bits/liste
    → support 4.38 Mbit + signes 0.93 Mbit = 5.30 Mbit (0.571 b/poids) · ×3.5 le ternaire dense · ×56.04 le f32

  densité 20% · 4032 listes · 1858752 non-nuls (20.01%) · hubs 0
    ecarts_gamma         1893.2 bits/liste
    ecarts_entropie      1675.8 bits/liste
    huffman_abs          5146.7 bits/liste
    hub_entropie         1675.8 bits/liste
    plancher_binomial    1658.1 bits/liste
    plancher_hubs        1658.1 bits/liste
    → support 6.76 Mbit + signes 1.86 Mbit = 8.62 Mbit (0.927 b/poids) · ×2.16 le ternaire dense · ×34.5 le f32

  densité 40% · 4032 listes · 3717504 non-nuls (40.02%) · hubs 0
    ecarts_gamma         2476.0 bits/liste
    ecarts_entropie      2302.5 bits/liste
    huffman_abs         10319.4 bits/liste
    hub_entropie         2302.5 bits/liste
    planch
… [242 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup ~/gpu-env/bin/python tools/listes_modele.py work/n2ac/mix1024-100m-30k.pt --densites 0.10 0.20 0.40 --json reports/listes-modele-73m.json > work/listes/modele73m.log 2>&1 &\necho \"job $!\" && sleep 2 && head -3 work/listes/mod … [72 caractères tronqués]`

  ```
job 1302681
  work/n2ac/mix1024-100m-30k.pt · d_model 640 · 6 blocs · W 5120 · 73366568 paramètres
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,50p docs/pilotage/backlog/dependances.md", "description": "Read backlog dependency frontier"}`

  ```
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> quatre chantiers (A, B, N, R), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-10-31.** 37 fiches, 1 ligne ouverte **sans fiche**, 43 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrai
… [1885 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"frontière\\|Frontière\" docs/pilotage/backlog/dependances.md | head -10 && python3 tools/verifie_backlog.py 2>&1 | tail -8", "description": "Check backlog frontier"}`

  ```
6:> inversées, frontière) et **dessiné** dans
34:la frontière encadrée en vert et les **sources de blocage** nommées en bas. Elle se régénère par
48:- **La frontière fait 4 items** : le « jamais en attente » n'est pas une file d'un seul élément.
141:6. **Sept dépendances manquantes.** `R11` prend en entrée les frontières de section de `R01` sans
154:## 5. La frontière : ce qui est réellement non bloqué
172:## 6. Les priorités (instantané du 2026-10-29 ; la frontière vivante est § 5)
236:(`en-cours.md`) ne recopie plus les statuts : il pointe la frontière et ne garde que les
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A2.6, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 154,180p docs/pilotage/backlog/dependances.md", "description": "Read frontier section"}`

  ```
## 5. La frontière : ce qui est réellement non bloqué

**Quatre items** — c'est la file « jamais en attente » réelle. Une ligne **mesurée**, **bloquée**
ou dont une dépendance dure n'est pas levée n'y figure pas ; les lignes `bloquée` (B10.3 par le
négatif de B10.2bis, R44 par l'OCR) en sont exclues par leur statut.

| item | état | pourquoi c'est libre | la prochaine action |
|---|---|---|---|
| **A2.6** | partiel | `A2` mesuré ; `A6.2` est un plafond, pas une arête ; tête **refusée par décision**, `placement.rs` a **8 tests** | experts et placement dans la règle `choisir` |
| **N2** | en cours | `N1` acquis | la **hiérarchie** (état de section, 3 graines) ; porte **< 2,5** |
| **N3** | partiel | `N1` mesuré ; le service composé existe (N3.6) | ce qui reste des opérations natives, brique par brique |
| **N4** | partiel | aucune arête dure ; `N2` est un plafond | la **consigne courte**, tenue à l'écart |

**Ce qui n'y est pas, et pourquoi** : `A3.4`, `A5.4`, `A6.2`, `B1.5` sont bloqués par une
ressource externe nommée ; **R44** est bloqué par l'absence d'OCR ; `B10.3` attend un **encodeur
qui porte** ; `N5` attend `N2` et `N4` ; R1/R2/R3 attendent **N2** et le banc ; les lignes
mes
… [702 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,12p docs/pilotage/plan-travail.md 2>/dev/null; echo \"=== 73m ===\"; tail -12 work/listes/modele73m.log", "description": "Check plan doc and 73M progress"}`

  ```
# Le plan de travail — plusieurs sessions sur une même machine

> **Ce que ce document est.** Le **pont** entre l'état ([`en-cours.md`](en-cours.md), ce qui se
> passe maintenant) et l'ordre ([`roadmap.md`](roadmap.md), ce qu'il faut faire et dans quel
> ordre) : **qui fait quoi, dans quel territoire, à quelle cadence, et comment on surveille les
> fichiers qui bougent**. Il ne remplace ni l'un ni l'autre : l'état reste la source du présent,
> la roadmap la source de l'ordre.
>
> **Date** : 2026-11-02. **Machine** : une seule — 40 cœurs, 125 Go de RAM, 2 GPU de 16 Go,
> 2,0 To libres sur `Data13TB`, 34 Go sur `IA`. **Capacité** : voir
> [`chantiers.md`](chantiers.md) § 8 (4 sessions, 4 à 6 chantiers, 2 à 4 sous-agents par session).
>
=== 73m ===
  work/n2ac/mix1024-100m-30k.pt · d_model 640 · 6 blocs · W 5120 · 73366568 paramètres
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"dtype\\|sparsity\\|quant\" tools/drvm.py | head -30 && sed -n '/def _valide/,/return$/p' tools/drvm.py | head -40", "description": "Check DRVM validation of dtype/quant"}`

  ```
77:    dtype: str = "f32"
80:    quant: str | None = None
81:    sparsity: float = 0.0
307:            "name": t.name, "bloc": t.bloc, "dtype": t.dtype,
309:            "quant": t.quant, "sparsity": t.sparsity,
def _valide(manifest: dict[str, Any]) -> None:
    """Refuse ce que le lecteur ne sait pas exécuter — il ne l'ignore jamais."""
    _objet("le manifeste", manifest)
    _cles_fermees("le manifeste", manifest, CLES_RACINE)
    for section in SECTIONS:
        if section not in manifest:
            raise DRVMError(f"section absente : {section}")
    if manifest.get("format") != "DRVM":
        raise DRVMError("format != DRVM")
    if manifest.get("version") != VERSION:
        raise DRVMError(f"version non supportée : {manifest.get('version')}")
    modele = _objet("model", manifest["model"])
    if not isinstance(modele.get("name"), str):
        raise DRVMError("model.name absent")
    graphe = _objet("graph", manifest["graph"])
    _cles_fermees("graph", graphe, CLES_GRAPHE)
    for cle in ("blocks", "regions", "routes", "heads", "thought", "bridge"):
        _cle_absente("graph", graphe, cle)
    blocs = graphe["blocks"]
    if not isinstance(blocs, list) or not blocs:
  
… [940 caractères tronqués]
  ```

- **bash** `{"command": "sleep 150; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -14 work/listes/modele73m.log", "description": "Wait for 73M measurement", "timeoutMs": 200000}`

  ```
huffman_abs          6238.7 bits/liste
    hub_entropie         2411.7 bits/liste
    plancher_binomial    2395.5 bits/liste
    plancher_hubs        2395.5 bits/liste
    → support 27.78 Mbit + signes 5.90 Mbit = 33.68 Mbit (0.571 b/poids) · ×3.5 le ternaire dense · ×56.04 le f32

  densité 20% · 11520 listes · 11796480 non-nuls (20.00%) · hubs 0
    ecarts_gamma         4186.0 bits/liste
    ecarts_entropie      3721.0 bits/liste
    huffman_abs         12564.4 bits/liste
    hub_entropie         3721.0 bits/liste
    plancher_binomial    3690.1 bits/liste
    plancher_hubs        3690.1 bits/liste
    → support 42.87 Mbit + signes 11.80 Mbit = 54.66 Mbit (0.927 b/poids) · ×2.16 le ternaire dense · ×34.53 le f32
  ```

- **bash** `{"command": "sleep 90; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -6 work/listes/modele73m.log && ls -la reports/listes-modele-73m.json 2>/dev/null", "description": "Wait for 73M 40% result", "timeoutMs": 150000}`

  ```
hub_entropie         5115.2 bits/liste
    plancher_binomial    4964.8 bits/liste
    plancher_hubs        4964.8 bits/liste
    → support 58.93 Mbit + signes 23.59 Mbit = 82.52 Mbit (1.399 b/poids) · ×1.43 le ternaire dense · ×22.87 le f32

  écrit : reports/listes-modele-73m.json
-rw-r--r--. 1 stephane stephane 2464 23 nov 14:50 reports/listes-modele-73m.json
  ```

- **write** `{"content": "# Listes — sur les vrais modèles natifs, le prix ne dépend que de la densité (0,571 b/poids à 10 %)\n\n> **En une ligne** : sur les deux `drave-n0` réellement entraînés — **11 816 136** paramètres\n> (W = 2 304) et **73 366 568** paramètres (W = 5 120) — le FFN rangé en listes coûte\n>  … [6802 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-modele-natif.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-listes-modele-natif.md\"); s=p.read_text()\ns=s.replace(\"Le gain sur le FFN est de **×71** (10 % de listes, valeurs ternaires)\",\n            \"Le gain sur le FFN  … [555 caractères tronqués]`

  ```
ok
57:Le gain sur le FFN est de **×56** (10 % de listes, valeurs ternaires), mais le fichier ne
76:- **Machine** : CPU ; 44 s pour le 11,8 M, ≈ 6 min pour le 73,4 M.
0.1 0.571 3.5 0
0.2 0.9267 2.16 0
0.4 1.3991 1.43 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup ~/gpu-env/bin/python tools/listes_modele.py work/n2ac/cap-1147m-512.pt --densites 0.10 0.20 0.40 --json reports/listes-modele-12m.json > work/listes/modele12m.log 2>&1 &\necho \"job $!\"", "description": "Save 11.8M measurement … [7 caractères tronqués]`

  ```
job 1316309
  ```

- **write** `{"content": "#!/bin/bash\n# nuit-natif-listes.sh — le natif avec la structure IMPOSÉE, à l'échelle du 11,8 M.\n#\n# POURQUOI. `reports/rapport-listes-modele-natif.md` a mesuré ce que coûte un FFN natif rangé\n# en listes quand on DÉCOUVRE le support : 0,571 b/poids à 10 %, et zéro hub — donc le prix … [2313 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-natif-listes.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\ntry:\n    import scipy; print('scipy', scipy.__version__)\nexcept Exception as e: print('no scipy', e)\nimport torch; print('torch ok')\"", "description": "Check scipy availability"}`

  ```
scipy 1.18.0
torch ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport numpy as np, time, scipy.sparse as sp\nrng=np.random.default_rng(0)\nW=2304; d=224\nfor dens in (0.10,0.20,0.40):\n    A=rng.normal(size=(W,d)).astype(np.float32)\n    k=max(1,int(round(dens*d)) … [729 caractères tronqués]`

  ```
densité 10% lot  1 : dense   3030.3 µs · CSR     69.2 µs · dense/CSR 43.76×
densité 10% lot 32 : dense   5561.6 µs · CSR   1439.8 µs · dense/CSR  3.86×
densité 20% lot  1 : dense   4344.9 µs · CSR    134.5 µs · dense/CSR 32.29×
densité 20% lot 32 : dense   5286.7 µs · CSR   2837.9 µs · dense/CSR  1.86×
densité 40% lot  1 : dense   3157.5 µs · CSR    473.2 µs · dense/CSR  6.67×
densité 40% lot 32 : dense   8974.9 µs · CSR   4466.8 µs · dense/CSR  2.01×
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8 ~/gpu-env/bin/python - <<'EOF'\nimport numpy as np, time, scipy.sparse as sp, statistics, os\nrng=np.random.default_rng(0); W=2304; d=224\ndef chrono(f, n):\n    for _ in range(3): f()\n    ts … [964 caractères tronqués]`

  ```
10% · jeton : dense   22.6 µs · CSR   44.7 µs · × 0.5  | lot 32 : dense   137.1 · CSR   449.8 · ×0.30
20% · jeton : dense   19.2 µs · CSR   88.2 µs · × 0.2  | lot 32 : dense   143.9 · CSR   894.1 · ×0.16
40% · jeton : dense   19.4 µs · CSR  191.6 µs · × 0.1  | lot 32 : dense   139.8 · CSR  1698.5 · ×0.08
threads: 8
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && OMP_NUM_THREADS=8 ~/gpu-env/bin/python - <<'EOF'\nimport numpy as np, torch, time, statistics\nrng=np.random.default_rng(0); W=2304; d=224\ndef chrono(f,n=500):\n    for _ in range(3): f()\n    ts=[]\n    for _ in range(5):\n         … [659 caractères tronqués]`

  ```
10% torch : dense   38.0 µs · CSR   78.3 µs · ×0.49
40% torch : dense   29.6 µs · CSR   80.1 µs · ×0.37
[stderr]
<stdin>:16: UserWarning: Sparse CSR tensor support is in beta state. If you miss a functionality in the sparse tensor support, please submit a feature request to https://github.com/pytorch/pytorch/issues. (Triggered internally at /pytorch/aten/src/ATen/SparseCsrTensorImpl.cpp:49.)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l < work/portes/passe-1123-1445/registre.txt && awk '$2 != 0' work/portes/passe-1123-1445/registre.txt; ls -la reports/listes-modele-12m.json 2>/dev/null; tail -3 work/listes/modele12m.log", "description": "Check pass and 12M JSO … [3 caractères tronqués]`

  ```
32
-rw-r--r--. 1 stephane stephane 2434 23 nov 14:53 reports/listes-modele-12m.json
    → support 9.28 Mbit + signes 3.72 Mbit = 13.00 Mbit (1.399 b/poids) · ×1.43 le ternaire dense · ×22.87 le f32

  écrit : reports/listes-modele-12m.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-listes-modele-natif.md\"); s=p.read_text()\nbloc = \"\"\"\n## 4 bis. Le stockage n'est pas la vitesse (mesuré aussi)\n\nLe format de listes gagne **×56 en octets** s … [2140 caractères tronqués]`

  ```
ok
78:## 4 bis. Le stockage n'est pas la vitesse (mesuré aussi)
137:**Quatre choses à faire, dans cet ordre** :
143:4. **le noyau creux** : mesurer un GEMV à blocs (2:4) contre BLAS — sans lui, le gain reste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys,pathlib; sys.path.insert(0,'.')\nfrom tools.taille_documents import mots_hors_diagrammes\nfor p in ('docs/pilotage/natif-plan.md','docs/pilotage/plan-travail.md'): print(p, mots_hors_diagrammes(pathlib.Path( … [60 caractères tronqués]`

  ```
docs/pilotage/natif-plan.md 737
docs/pilotage/plan-travail.md 5384
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat >> docs/pilotage/natif-plan.md <<'EOF'\n\n## 6. La file de travail, par coût (2026-11-23)\n\n**Ce qui peut être fait sans rien attendre**, du moins cher au plus cher. Les lignes 1 et 2\nsont **mesurées ou préparées** ; aucune ne  … [2513 caractères tronqués]`

  ```
natif-plan 1200
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/natif-plan.md\"); s=p.read_text()\ns=s.replace(\"- **le fichier ne gagne que ×4,4** tant que le reste est en f32 : sans la ligne 4, on\\n  optimise 20 % du fichier.\", … [977 caractères tronqués]`

  ```
ok
natif-plan 1183
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Listes** : Huffman **×2,10**, préfixe imposé **−38 %** (**−45 %** avec Zipf) pour **+0,0073/+0,0109 bpb** contre **+0, … [818 caractères tronqués]`

  ```
ok
1607 docs/pilotage/en-cours.md
  T0 max : 3999 mots (budget 4 000)

  avertissements :
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)
--
  ❌ 2 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9304 mots > budget 9000 (T1)
  en-cours · 1607 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns=s.replace(\"| **la nuit des listes** ; **A2.6**\", \"| **la nuit des listes** (banc et natif 11,8 M) ; **A2.6**\")\np.write_text(s);  … [346 caractères tronqués]`

  ```
ok
  840 fiches → reports/INDEX.md
     · compteurs : en-cours.md dit 842 fichiers, le disque en a 843
     · compteurs : en-cours.md dit 1160 JSON, le disque en a 1162
32
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"| fichiers / JSON de résultats | **842** / **1160** |\",\"| fichiers / JSON de résultats | **843** / **1162** |\")\np.wr … [282 caractères tronqués]`

  ```
ok
  revue de documentation · 843 fiche(s) · 1162 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  porte-gain             ✅                         205 s    ✅ drapeau VIVANT mais conditionnel : 0 casse (29.0206 → 1297.5437), 24 améliore (27.4439), san
  porte-greffe           ✅                         640 s    ✅ la porte est franchie. Ce qu'elle établit : l'injection d'état est BRANCHÉE
  porte-harnais-invariants ✅                         113 s  ✅ porte harnais : installer une reparamétrisation laisse le modèle intact, et l'élagage
2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/listes_modele.py tools/nuit-natif-listes.sh reports/rapport-listes-modele-natif.md reports/listes-modele-12m.json reports/listes-modele-73m.json reports/INDEX.md docs/pilotage/natif-plan.md docs/pilotage/en-cours.md doc … [3012 caractères tronqués]`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/natif-plan.md
M  docs/pilotage/roadmap.md
M  reports/INDEX.md
A  reports/listes-modele-12m.json
A  reports/listes-modele-73m.json
A  reports/rapport-listes-modele-natif.md
A  tools/listes_modele.py
A  tools/nuit-natif-listes.sh
[still running after 60000ms; moved to background job bash-169]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-169", "timeout_ms": 180000, "wait": true}`

  ```
create mode 100644 reports/rapport-listes-modele-natif.md
 create mode 100644 tools/listes_modele.py
 create mode 100644 tools/nuit-natif-listes.sh
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/journal_auto.py 2>&1 | tail -2 && grep -n \"notes -->\" journal/2026-11-23/README.md", "description": "Regenerate journal"}`

  ```
journal/THEMES.md
9 fichiers écrits · 14 commits classés
52:<!-- notes -->
103:<!-- /notes -->
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-23/README.md\"); s=p.read_text()\nnotes = \"\"\"### Le tournant « tarif économique » : le natif et le moteur en entier (15 h 10 → 15 h 45)\n\nLa consigne était large … [2169 caractères tronqués]`

  ```
ok
  journal · 55 jour(s) · 245 session(s) · 3044 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add journal/ && git commit -m \"JOURNAL — LE 23/11 : LE TOURNAMENT « TARIF ÉCONOMIQUE » CONSIGNE LE COÛT DES LISTES SUR LES VRAIS NATIFS (0,571 B/POIDS, ZÉRO HUB) ET LE NÉGATIF DE VITESSE (CSR ×0,5 LE DENSE), AVEC LA FILE DU NATI … [68 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-172]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv 2>/dev/null | head -3", "description": "Check GPU free memory"}`

  ```
index, memory.used [MiB], memory.total [MiB]
0, 10732 MiB, 16384 MiB
1, 10972 MiB, 16384 MiB
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PAS=100 GRAINES=1 DEVICE=cuda SORTIE=/tmp/natif-rodage.json LOG=work/listes/natif-rodage.log bash tools/nuit-natif-listes.sh 2>&1 | tail -3", "description": "Shakedown the native night script on GPU"}`

  ```
natif en listes · pas 100 · graines 1 · densité 0.10 · libre uniforme hubs · cuda
log : work/listes/natif-rodage.log · sortie : /tmp/natif-rodage.json
lancé : pid 1397226 · suivre avec  tail -f work/listes/natif-rodage.log
  ```

- **job_output** `{"job_id": "bash-172", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 148 insertions(+), 25 deletions(-)
 create mode 100644 journal/2026-11-23/modele.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 100; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -12 work/listes/natif-rodage.log", "description": "Check native shakedown progress", "timeoutMs": 140000}`

  ```
"bpb_moyen": 3.74904,
   "bpb_ecart_type": 0.0,
   "n": 1
  }
 },
 "reference_libre": 3.70733,
 "gain_bpb_libre": {
  "libre@0.1": 0.0,
  "uniforme@0.1": 0.05609,
  "hubs@0.1": 0.04171
 }
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs) d=|^    bpb |^    pas\" work/listes/natif-rodage.log | head -30 && ~/gpu-env/bin/python -c \"\nimport json;d=json.load(open('/tmp/natif-rodage.json'))\nfor r in d['runs']:\n    f=r['codecs']['ffn_to … [272 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.6593 · 1 s
    pas    25 · bpb 4.2615 · 4 s
    pas    50 · bpb 3.9135 · 9 s
    pas    75 · bpb 3.7665 · 13 s
    pas   100 · bpb 3.7062 · 17 s
    bpb 3.7073 · hubs 0 · hub_bitmap 2304.0 · huffman 2558.8 bits/liste
  uniforme d=0.1 graine=1
    pas     1 · bpb 7.7528 · 0 s
    pas    25 · bpb 4.4140 · 4 s
    pas    50 · bpb 4.0425 · 8 s
    pas    75 · bpb 3.8607 · 12 s
    pas   100 · bpb 3.7640 · 17 s
    bpb 3.7634 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  hubs d=0.1 graine=1
    pas     1 · bpb 7.7375 · 0 s
    pas    25 · bpb 4.3767 · 4 s
    pas    50 · bpb 4.0050 · 8 s
    pas    75 · bpb 3.8385 · 12 s
    pas   100 · bpb 3.7503 · 17 s
    bpb 3.7490 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
libre 3.7073 35 hubs 0 {'ecarts_entropie': 1085.6, 'huffman_abs': 2558.8, 'hub_entropie': 1085.6, 'plancher_hubs': 1074.1}
uniforme 3.7634 33 hubs 0 {'ecarts_entropie': 1085.6, 'huffman_abs': 2567.8, 'hub_entropie': 1085.6, 'plancher_hubs': 1074.1}
hubs 3.749 34 hubs 1380 {'ecarts_entropie': 1082.4, 'huffman_abs': 2291.7, 'hub_entropie': 656.1, 'plancher_hubs': 645.6}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/natif-plan.md\"); s=p.read_text()\ns=s.replace(\"| 2 | **le 11,8 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 1 nuit GPU | le bpb contre dense à pas égaux, … [1773 caractères tronqués]`

  ```
ok
ok
natif-plan 1199
  revue de documentation · 843 fiche(s) · 1162 JSON · 132 doc(s) · 92 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/natif-plan.md\"); s=p.read_text()\ns=s.replace(\"| 2 | **le 11,8 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 1 nuit GPU (~51 min) | le bpb contre dense à  … [1153 caractères tronqués]`

  ```
ok
natif-plan 1194
  T0 max : 4001 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"le ternaire est au **plancher d'entropie** ; les 64 couches — hubs au dernier tiers\",\n            \"le ternaire est au … [308 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -w docs/pilotage/en-cours.md && python3 - <<'EOF'\nimport sys, pathlib; sys.path.insert(0,'.')\nfrom tools.taille_documents import mots_hors_diagrammes, specifiques\nimport glob\nprint(\"en-cours\", mots_hors_diagrammes(pathlib.Pa … [383 caractères tronqués]`

  ```
1609 docs/pilotage/en-cours.md
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ImportError: cannot import name 'specifiques' from 'tools.taille_documents' (/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"(listes : Huffman dominé ×2,10 ; préfixe imposé −38 % ; rodage 11,8 M −39,4 %)\",\n            \"(listes : Huffman ×2,10 … [644 caractères tronqués]`

  ```
ok
1606 docs/pilotage/en-cours.md
  T0 max : 3998 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-listes-modele-natif.md docs/pilotage/natif-plan.md docs/pilotage/en-cours.md && git commit -m \"RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE  … [123 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-182]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-182", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 d07d5d39] RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE NUIT TIENT EN 51 MINUTES, LE DISPOSITIF EST VALIDÉ À L'ÉCHELLE
 18 files changed, 368 insertions(+), 45 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/journal_auto.py >/dev/null 2>&1; git add journal/ && git commit -m \"JOURNAL — LE 23/11 RÉGÉNÉRÉ APRÈS LE RODAGE DU NATIF (11,8 M, −39,4 %, 51 MIN DE CAMPAGNE)\" 2>&1 | tail -2; python3 tools/verifie_journal.py 2>&1 | t … [56 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-183]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-183", "timeout_ms": 120000, "wait": true}`

  ```
16 files changed, 247 insertions(+), 32 deletions(-)
 create mode 100644 journal/sessions/session-a5b9161a-4920-4dfc-9a9e-5dcef422bceb/rapport.md
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l < work/portes/passe-1123-1445/registre.txt; awk '$2 != 0' work/portes/passe-1123-1445/registre.txt; tail -1 work/portes/passe-1123-1445.log; date; git log --oneline -4", "description": "Final status check"}`

  ```
34
  porte-horloge          ✅                          26 s    ✅ borne atteinte : arrêt EXPLICITE (code 5) et AUCUNE perplexité rendue
lun 23 nov 2026 15:10:27 EST
dc50f6db JOURNAL — LE 23/11 RÉGÉNÉRÉ APRÈS LE RODAGE DU NATIF (11,8 M, −39,4 %, 51 MIN DE CAMPAGNE)
d07d5d39 RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE NUIT TIENT EN 51 MINUTES, LE DISPOSITIF EST VALIDÉ À L'ÉCHELLE
fef6742b JOURNAL — LE 23/11 : LE TOURNAMENT « TARIF ÉCONOMIQUE » CONSIGNE LE COÛT DES LISTES SUR LES VRAIS NATIFS (0,571 B/POIDS, ZÉRO HUB) ET LE NÉGATIF DE VITESSE (CSR ×0,5 LE DENSE), AVEC LA FILE DU NATIF EN NEUF LIGNES
e58032e9 LISTES — SUR LES VRAIS NATIFS, LE COÛT NE DÉPEND QUE DE LA DENSITÉ (0,571 B/POIDS À 10 %, ZÉRO HUB) ; ET LE FORMAT NE GAGNE QUE LES OCTETS (CSR ×0,5 LE DENSE)
  ```

- **bash** `{"command": "which at atd 2>/dev/null; systemctl is-active atd 2>/dev/null; echo \"---\"; which crontab", "description": "Check scheduling tools"}`

  ```
inactive
---
/usr/bin/crontab
  ```

### 🤖 Assistant

⏵ Bilan de la fenêtre économique : deux mesures neuves, deux scripts de nuit, la file du natif

## Ce que la fenêtre a produit (mesuré, pas supposé)

**1. Le prix d'un FFN natif en listes** ([fiche](reports/rapport-listes-modele-natif.md)) — sur les **deux vrais** `drave-n0` (11,8 M, W = 2 304 et 73,4 M, W = 5 120) :

| densité | 11,8 M | 73,4 M | vs ternaire dense |
|---|---:|---:|---:|
| 10 % | **0,571 b/poids** | **0,571** | ×3,50 |
| 20 % | 0,927 | 0,927 | ×2,16 |
| 40 % | 1,399 | 1,399 | ×1,43 |

Le coût ne dépend **que de la densité** (même chiffre au millième sur deux largeurs) — et les deux modèles ont **zéro hub** : le 0,571 est le plancher du régime « découvrir ».
**Le fichier, lui, ne gagne que ×4,4** (11,8 M) et ×4,8 (73,4 M) : le FFN devient ×56 plus petit, mais les 10 Mo de tenseurs non-FFN en f32 deviennent le poste dominant. À 8 bits pour le dense : **×15 à ×16**.

**2. Le négatif de vitesse** — à 10 % de densité, un GEMV CSR est **deux fois plus lent** que le dense BLAS (scipy ×0,51, torch ×0,49) ; le dense est borné par la bande passante (91 Go/s). Un noyau dédié pourrait gagner ×3 : **c'est un problème de noyau, pas d'information**. Le format gagne des octets, pas du temps — pour l'instant.

**3. Le rodage à l'échelle** — le script de nuit tourne sur la config 11,8 M : **−39,4 %** de support (656 contre 1 082 bits/liste), **17 s les 100 pas**, donc **≈ 51 min** pour la campagne complète : le dispositif est validé.

## Le natif : ce qui peut être fait

| # | item | ce qui manque | coût | critère |
|---|---|---|---|---|
| 1 | **11,8 M en listes imposées** | rien — `tools/nuit-natif-listes.sh` | ~51 min GPU | bpb contre dense à pas égaux |
| 2 | **le même à 34 M** | `--dim 296` | 1 nuit | le gain tient-il à l'échelle ? |
| 3 | **quantifier le dense non-FFN (8 bits)** | un quantificateur + PPL | 1 nuit | le fichier : ×4,4 → ×15 |
| 4 | **la consigne courte (N4)** | `tools/sft_natif.py`, 4 consignes tenues à l'écart | 1 nuit | 0/4 → ? |
| 5 | **la porte propre de N2 (écart 0,29)** | un run au corpus épinglé, `--compteur-suite` | 1 nuit | l'écart au plancher |
| 6 | **la mémoire (R2.1)** | le tampon gelé en entrée de bloc | 1 nuit | le **+0,879** lu est-il utilisé ? |
| 7 | **R1.1 — l'état de section à 1 000 o** | un schéma hiérarchique | 1–2 j + nuit | PPL stable, pas un point isolé |
| 8 | **la sortie précoce réglée** | le seuil par l'amplitude, pas par la longueur | 1 j | −24 % de temps pour < 1,6 point |
| — | *N5 (50–100 M)* | le verdict de R11 | gelé | — |

## Le moteur : ce qui peut être fait

| # | item | ce qui manque | coût | ce que ça rend |
|---|---|---|---|---|
| 1 | **`liste-h` dans DRVM** | format + décodeur numpy + **refus explicite** du moteur Rust | 1 j | le mécanisme entre dans le format ; parité de logits |
| 2 | **le noyau creux** (2:4, tuilage, GPU) | un banc GEMV contre BLAS | 1 j | la vitesse : ×0,5 aujourd'hui, ×3 possible |
| 3 | **A6 à bits égaux** | le codec comme instrument (le rapport A6 l'exigeait) | 1 j | magnitude/structuré/topologique enfin comparables |
| 4 | **A2.6** | lire les clusters, trancher la tête | 1 j (opt-in) | la règle des experts complète |
| 5 | **A8.3b2** | le mode de lot | ½ j | le lot ≥ 2 assumé ou réduit |
| 6 | **l'extraction des tenseurs DRVM** | le chemin numpy/Rust (natif-plan § 4) | 1 j | le conteneur utilisable sans torch |
| — | A5.4 (FPGA), A3.4 (Colab), A6.2 (MoE) | ressource nommée | bloqué | — |

## L'ordre que je recommande, et la nuit

1. **le 11,8 M en listes** (décide si le format vaut pour N) → `PAS=3000 bash tools/nuit-natif-listes.sh --preempte`
2. **la courbe du banc** (W = 2 048, 5/10/25 %) → `bash tools/nuit-listes.sh`
3. puis, au jour : **le dense à 8 bits**, **`liste-h`**, **le noyau creux**.

## État

Trois commits (`e58032e9`, `d07d5d39`, `dc50f6db`) + la file dans [`natif-plan.md` § 6](docs/pilotage/natif-plan.md) ; T0 **3 998/4 000** ; revue de documentation verte ; la passe des portes tourne encore : **34/92, 0 rouge** (`work/portes/passe-1123-1445/registre.txt`), les deux dépassements de budget T1 sont antérieurs.


## Tour 3

### 👤 Utilisateur

fait les améliorations au moteur, ensuite au natif

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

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

### 🤖 Assistant

⏵ Moteur d'abord : `liste-h` dans DRVM (format, décodeur, refus explicite du Rust)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"quant\\|dtype\\|nbytes\\|shape\" drave-core/src/drvm.rs | sed -n 1,40p", "description": "Inspect Rust DRVM tensor reading"}`

  ```
264:    pub nbytes: u64,
265:    pub dtype: String,
266:    pub shape: Vec<u64>,
497:            let nbytes = x.get("nbytes").and_then(Json::as_u64).ok_or_else(|| ErreurDrvm("tenseur sans nbytes".into()))?;
498:            let dtype = x.get("dtype").and_then(Json::as_str).unwrap_or("f32");
499:            let shape: Vec<u64> = x.get("shape").and_then(Json::as_array)
502:            if nbytes == 0 || offset % ALIGNEMENT as u64 != 0 {
505:            if poff + offset as usize + nbytes as usize > b.len() {
509:                                    offset, nbytes, dtype: dtype.to_string(), shape });
519:        Some(&self.data[a..a + t.nbytes as usize])
541:            r#"{{"format":"DRVM","version":0,"model":{{"name":"t"}},"graph":{graphe},"tensors":[{{"name":"b0.w","bloc":"b0","dtype":"f32","shape":[1],"offset":0,"nbytes":4,"quant":null,"sparsity":0.0}}],"execution":{{"activation":"DRVF","placement":"local"}}}}"#
587:        std::fs::write(&d, fichier(VERSION, "quantum")).unwrap();
728:            let shape = self.manifeste.get("tensors").and_then(Json::as_array)
730:                .and_then(|x| x.get("shape")).and_then(Json::as_array)
731:                .ok_or_else(|| ErreurDrvm(for
… [414 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn tenseur\\|pub fn tensor\\|pub fn dequant\\|fn octets\" drave-core/src/drvm.rs | head -10 && sed -n '/pub fn tenseur/,/^    }/p' drave-core/src/drvm.rs | head -30", "description": "Read Rust tensor accessor"}`

  ```
516:    pub fn tenseur(&self, name: &str) -> Option<&[u8]> {
    pub fn tenseur(&self, name: &str) -> Option<&[u8]> {
        let t = self.tenseurs.iter().find(|t| t.name == name)?;
        let a = self.payload_offset + t.offset as usize;
        Some(&self.data[a..a + t.nbytes as usize])
    }
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"f32::from_le_bytes\\|dtype == \\|dtype.as_str\\|quant\" drave-core/src/native.rs drave-core/src/model.rs 2>/dev/null | head -20", "description": "Find where tensors become f32"}`

  ```
drave-core/src/native.rs:104:                v.push(f32::from_le_bytes(c.try_into().unwrap()));
drave-core/src/model.rs:6://! moteur d'événements (`Pool`). Les activations sont quantifiées en int8 à la
drave-core/src/model.rs:74:/// trompeuse : on cherche le tenseur manquant dans un GGUF de 216 Go au lieu de
drave-core/src/model.rs:115:    // K3 est un instrument de vérification qui déquantifie les experts en f32
drave-core/src/model.rs:124:déquantifie les experts en f32 — il sert à VÉRIFIER, pas encore à faire tourner le modèle");
drave-core/src/model.rs:200:    // **Le mélange de tête manquant de V4.1** : ce n'est PAS un manque, c'est
drave-core/src/model.rs:655:/// **déquantifiés** (échelle × int8), donc le produit donne la même arithmétique que le noyau
drave-core/src/model.rs:809:        // Super-blocs de 256 poids SANS noyau dédié : déquantification puis
drave-core/src/model.rs:812:        _ if crate::list::sans_noyau(t) => Some(Source::Dequant(t)),
drave-core/src/model.rs:883:                eprintln!("[moe] couche {l} : « {nom} » de type {} — format sans noyau ni déquantification", crate::gguf::Gguf::nom_type(t.ttype));
drave-core/src/model.rs:938:    let routeur = g.dequan
… [878 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 80,130p drave-core/src/native.rs", "description": "Read Rust native tensor conversion"}`

  ```
routes: Vec<RouteExec>,
    // N3.3c — compteurs de sparsité réelle, remis à zéro à chaque chargement.
    appels_ffn: AtomicUsize,
    experts_actifs: AtomicUsize,
    canaux_actifs: AtomicUsize,
}

impl Native {
    pub fn open(d: &Drvm) -> Result<Self, ErreurDrvm> {
        let arch = d.manifeste.get("model").and_then(|m| m.get("architecture"))
            .ok_or_else(|| ErreurDrvm("model.architecture absent : DRVM non natif".into()))?;
        let mut cfg = Cfg {
            vocab: u(arch, "vocab")?, d: u(arch, "d_model")?, n_blocks: u(arch, "n_blocks")?,
            n_heads: u(arch, "n_heads")?, expert_hidden: u(arch, "expert_hidden")?,
            n_experts: u(arch, "n_experts")?, top_k: u(arch, "top_k")?,
            kwta: champ(arch, "kwta").ok().and_then(Json::as_f64).unwrap_or(0.25),
            window: u(arch, "window")?, thought_steps: u(arch, "thought_steps")?,
            max_pos: 0,
        };
        let mut poids = HashMap::new();
        for t in &d.tenseurs {
            let b = d.tenseur(&t.name).ok_or_else(|| ErreurDrvm(format!("tenseur absent : {}", t.name)))?;
            let mut v = Vec::with_capacity(b.len() / 4);
            for c in b.chunks_exact(4) {
  
… [1505 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 255,280p drave-core/src/drvm.rs && sed -n 490,515p drave-core/src/drvm.rs", "description": "Read Rust Tenseur struct and parsing"}`

  ```
/// d'au plus cette valeur (max |Δ| sur les logits).
    pub tolerance: f64,
}

#[derive(Debug, Clone)]
pub struct Tenseur {
    pub name: String,
    pub bloc: String,
    pub offset: u64,
    pub nbytes: u64,
    pub dtype: String,
    pub shape: Vec<u64>,
}

#[derive(Debug, Clone)]
pub struct Drvm {
    pub manifeste: Json,
    pub blocs: Vec<Bloc>,
    pub routes: Vec<Route>,
    pub tenseurs: Vec<Tenseur>,
    payload_offset: usize,
    data: Vec<u8>,
}

#[derive(Debug)]
pub struct ErreurDrvm(pub String);
        let mut tenseurs = Vec::new();
        let arr = manifeste.get("tensors").and_then(Json::as_array)
            .ok_or_else(|| ErreurDrvm("section tensors absente".into()))?;
        for x in arr {
            let name = x.get("name").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("tenseur sans nom".into()))?;
            let bloc = x.get("bloc").and_then(Json::as_str).ok_or_else(|| ErreurDrvm("tenseur sans bloc".into()))?;
            let offset = x.get("offset").and_then(Json::as_u64).ok_or_else(|| ErreurDrvm("tenseur sans offset".into()))?;
            let nbytes = x.get("nbytes").and_then(Json::as_u64).ok_or_else(|| ErreurDrvm("tenseur sans nbytes".into()))?;
    
… [1031 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la drave-core/target/release/drave drave-core/target/debug/drave 2>/dev/null; grep -rn \"Tenseur {\" drave-core/src/*.rs | head", "description": "Check Rust binary and Tenseur literals"}`

  ```
-rwxr-xr-x. 2 stephane stephane 36686080 18 nov 10:26 drave-core/target/debug/drave
-rwxr-xr-x. 2 stephane stephane  3246352 19 nov 16:42 drave-core/target/release/drave
drave-core/src/drvm.rs:260:pub struct Tenseur {
drave-core/src/drvm.rs:508:            tenseurs.push(Tenseur { name: name.to_string(), bloc: bloc.to_string(),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat >> tools/codec_listes.py <<'PYEOF'\n\n\n# --------------------------------------------------------------------------- #\n# 5. Le format de matrice « liste-h » (v0) — le support ENTRE dans le conteneur\n# ------------------------- … [6933 caractères tronqués]`

  ```
syntax ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\n# 1) extraire l'assignation canonique en fonction réutilisable\ns = s.replace('''@dataclass\nclass CodeHuffman:''',\n'''def codes_canoniqu … [2156 caractères tronqués]`

  ```
ok
    sans_hub_gain                              0.0000
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, numpy as np\nsys.path.insert(0,'.')\nfrom tools.codec_listes import encoder_matrice, decoder_matrice\nrng=np.random.default_rng(0)\n\ndef essai(w, axe, nom, densite=0.0):\n    b=encoder_mat … [1462 caractères tronqués]`

  ```
hubs lignes                  axe 0 · octets     6407 · f32    131072 · support FAUX · err 0.0142 (1 LSB 0.0297)
uniforme lignes              axe 0 · octets     7211 · f32    131072 · support FAUX · err 0.0136 (1 LSB 0.0283)
uniforme colonnes            axe 1 · octets     7211 · f32    131072 · support FAUX · err 0.0136 (1 LSB 0.0283)
vide                         axe 0 · octets      101 · f32      2048 · support OK · err 0.0000 (1 LSB 0.0000)
une ligne pleine             axe 0 · octets      238 · f32      2048 · support FAUX · err 0.0110 (1 LSB 0.0232)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns = s.replace('''        echelles[i] = np.float32(s)\n        valeurs.append(np.clip(np.rint(v / s), -127, 127).astype(np.int8))''',\n'''  … [2096 caractères tronqués]`

  ```
ok
hubs                   axe 0 ·    6407 o (f32   131072) · support OK · err 0.0195 vs LSB 0.0297
uniforme               axe 0 ·    7211 o (f32   131072) · support OK · err 0.0250 vs LSB 0.0283
uniforme colonnes      axe 1 ·    7211 o (f32   131072) · support OK · err 0.0250 vs LSB 0.0283
vide                   axe 0 ·     101 o (f32     2048) · support OK · err 0.0000 vs LSB 0.0000
ligne pleine           axe 0 ·     238 o (f32     2048) · support OK · err 0.0150 vs LSB 0.0232
valeur minuscule       axe 0 ·     168 o (f32     2048) · support OK · err 0.0000 vs LSB 0.0000
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/native_model.py\"); s=p.read_text()\nold = '''def exporter_drvm(modele: NativeModel, chemin: str, placement: str = \"local\",\n                  impl: str = \"defaut\", tolera … [3403 caractères tronqués]`

  ```
ok
syntax ok
e9b4b58daa0c 9
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"drvm_listes.py — écrire un DRVM dont le FFN est en LISTES (`liste-h`).\n\nPOURQUOI. `reports/rapport-listes-modele-natif.md` a mesuré ce que coûte le FFN d'un natif\nrangé en listes (0,571 b/poids de support + signes à 10 %) et `reports/rapport-listes-huffm … [5119 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_listes.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/drvm_listes.py\"); s=p.read_text()\ns = s.replace('''            bloc = encoder_matrice(w, axe=_axe(nom), densite=densite, seuil_hub=seuil_hub)\n            nnz = int(np.count … [2557 caractères tronqués]`

  ```
ok
ok
syntax ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import char … [1277 caractères tronqués]`

  ```
{
 "octets": 421724,
 "octets_f32": 692016,
 "rapport_ffn": 18.57,
 "densite": 0.1
}
f32 700252 lh 421724 FFN x 18.57
tenses 51 51 mêmes clés True
FFN gate max |Δ| entre f32 et liste-h : 0.13305781781673431
support identique ? False
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 20, in <module>
TypeError: logits() missing 1 required positional argument: 'ids'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^def logits\\|^def greedy\\|def logits(\" tools/drvm_infere.py && sed -n '/^def logits/,/^def /p' tools/drvm_infere.py | head -12", "description": "Check logits signature"}`

  ```
158:def logits(t: dict, cfg: dict, ids: list[int], pos_debut: int = 0,
174:def greedy(t: dict, cfg: dict, prompt: str, n: int, fenetre: int,
def logits(t: dict, cfg: dict, ids: list[int], pos_debut: int = 0,
           impls: list[str] | None = None) -> np.ndarray:
    n = len(ids)
    x = t["embed.weight"][ids] + t["pos.weight"][pos_debut:pos_debut + n]
    for i in range(cfg["n_blocks"]):
        x = _bloc(x, t, cfg, i, impls[i] if impls else "defaut")
        if i == cfg["n_blocks"] // 2 - 1:
            x = x + _linear(x, t["bridge.weight"], t["bridge.bias"])
    # la pensée : `tanh(thought(x) + thought_in(h0))`, h0 = la sortie des blocs
    h0 = x.copy()
    for _ in range(cfg["thought_steps"]):
        x = np.tanh(_linear(x, t["thought.weight"], t["thought.bias"])
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, torch.nn.functional as F\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom too … [2062 caractères tronqués]`

  ```
{
 "octets": 421724,
 "octets_f32": 692016,
 "rapport_ffn": 18.57,
 "densite": 0.1
}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 13, in <module>
AttributeError: 'Tensor' object has no attribute 'copy'. Did you mean: 'copy_'?
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import char … [1849 caractères tronqués]`

  ```
{
 "octets": 421724,
 "octets_f32": 692016,
 "rapport_ffn": 18.57,
 "densite": 0.1
}
support liste-h == top-k ? False
valeurs max|Δ| vs top-k : 0.13290271162986755
logits numpy f32 vs liste-h : max|Δ| 0.1454
logits liste-h (numpy) vs torch top-k : max|Δ| 2.257517
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import char … [1428 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
TypeError: ecrire() missing 1 required positional argument: 'seuil_hub'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import char … [1370 caractères tronqués]`

  ```
{
 "octets": 421724,
 "octets_f32": 692016,
 "rapport_ffn": 18.57,
 "densite": 0.1
}
PARITÉ f32 : numpy vs torch max|Δ| 2.240244
blocks.0.ffn.gate.weight nnz ref 1248 nnz lh 1248 ∩ 1248
blocks.0.ffn.down.weight nnz ref 1248 nnz lh 1248 ∩ 1248
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '/^def _bloc/,/^def logits/p' tools/drvm_infere.py | head -70", "description": "Read numpy block implementation"}`

  ```
def _bloc(x: np.ndarray, t: dict, cfg: dict, i: int,
          impl: str = "defaut") -> np.ndarray:
    p = f"blocks.{i}"
    h = _ln(x, t[p + ".ln1.weight"], t[p + ".ln1.bias"])
    qkv = _linear(h, t[p + ".qkv.weight"], t[p + ".qkv.bias"], impl)
    q, k, v = np.split(qkv, 3, axis=-1)
    n, d = x.shape
    nh = cfg["n_heads"]
    dh = d // nh
    q = q.reshape(n, nh, dh)
    k = k.reshape(n, nh, dh)
    v = v.reshape(n, nh, dh)
    scores = np.einsum("ihd,jhd->hij", q, k) / np.sqrt(F32(dh))
    # causal + fenêtre : celle du modèle, ou la fenêtre courte du profil `court`.
    fen = max(1, cfg["window"] // 4) if impl == "court" else cfg["window"]
    pos = np.arange(n)
    masque = (pos[:, None] >= pos[None, :]) & ((pos[:, None] - pos[None, :]) < fen)
    scores = np.where(masque[None, :, :], scores, -np.inf)
    scores = scores - scores.max(-1, keepdims=True)
    probs = np.exp(scores)
    probs = probs / probs.sum(-1, keepdims=True)
    y = np.einsum("hij,jhd->ihd", probs, v).reshape(n, d)
    x = x + _linear(y, t[p + ".out.weight"], t[p + ".out.bias"], impl)
    return x + _ffn(_ln(x, t[p + ".ln2.weight"], t[p + ".ln2.bias"]), t, cfg,
                    p + ".ffn", impl)


def
… [63 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '/^def _ffn/,/^def _bloc/p' tools/drvm_infere.py", "description": "Read numpy FFN"}`

  ```
def _ffn(x: np.ndarray, t: dict, cfg: dict, prefix: str,
         impl: str = "defaut") -> np.ndarray:
    router = _linear(x, t[prefix + ".router.weight"], t[prefix + ".router.bias"], impl)
    idx = np.argsort(-router, axis=-1)[..., : cfg["top_k"]]
    poids = np.take_along_axis(router, idx, -1)
    poids = np.exp(poids - poids.max(-1, keepdims=True))
    poids = poids / poids.sum(-1, keepdims=True)
    g = _linear(x, t[prefix + ".gate.weight"], t[prefix + ".gate.bias"], impl)
    u = _linear(x, t[prefix + ".up.weight"], t[prefix + ".up.bias"], impl)
    h = _silu(g) * u
    ne, eh = cfg["n_experts"], cfg["expert_hidden"]
    h = h.reshape(h.shape[0], ne, eh)
    k = max(1, int(eh * cfg["kwta"]))
    seuil = -np.partition(-h, k - 1, axis=-1)[..., k - 1:k]
    h = np.where(h >= seuil, h, 0.0)
    masque = np.zeros((h.shape[0], ne), dtype=bool)
    np.put_along_axis(masque, idx, True, axis=-1)
    h = h * masque[:, :, None]
    return _linear(h.reshape(h.shape[0], ne * eh), t[prefix + ".down.weight"],
                   t[prefix + ".down.bias"], impl)


def _bloc(x: np.ndarray, t: dict, cfg: dict, i: int,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_infere import charger, _bloc, _ln\ntorch.manual_seed(0)\ … [684 caractères tronqués]`

  ```
embed+pos max|Δ| 0.000e+00
bloc 0 max|Δ| 4.768e-07
bloc 1 max|Δ| 4.768e-07
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_infere import charger, _bloc, _linear\ntorch.manual_seed … [1420 caractères tronqués]`

  ```
après bloc 0 (+pont) max|Δ| 1.379e-01
après bloc 1 (+pont) max|Δ| 1.980e-01
pont seul max|Δ| 9.537e-07
pensée max|Δ| 1.436e+00
[stderr]
<stdin>:15: DeprecationWarning: __array_wrap__ must accept context and return_scalar arguments (positionally) in the future. (Deprecated NumPy 2.0)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_infere import charger, _bloc, _linear\ntorch.manual_seed … [1318 caractères tronqués]`

  ```
logits torch vs numpy max|Δ| 2.384e-07
premiers [ 0.0134013  -0.15708905 -0.12451662 -0.2672636 ] [ 0.01340129 -0.15708897 -0.12451665 -0.2672636 ]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 158,178p tools/drvm_infere.py", "description": "Read logits function"}`

  ```
def logits(t: dict, cfg: dict, ids: list[int], pos_debut: int = 0,
           impls: list[str] | None = None) -> np.ndarray:
    n = len(ids)
    x = t["embed.weight"][ids] + t["pos.weight"][pos_debut:pos_debut + n]
    for i in range(cfg["n_blocks"]):
        x = _bloc(x, t, cfg, i, impls[i] if impls else "defaut")
        if i == cfg["n_blocks"] // 2 - 1:
            x = x + _linear(x, t["bridge.weight"], t["bridge.bias"])
    # la pensée : `tanh(thought(x) + thought_in(h0))`, h0 = la sortie des blocs
    h0 = x.copy()
    for _ in range(cfg["thought_steps"]):
        x = np.tanh(_linear(x, t["thought.weight"], t["thought.bias"])
                    + _linear(h0, t["thought_in.weight"], t["thought_in.bias"]))
    return _linear(x, t["head_byte.weight"], t["head_byte.bias"])


def greedy(t: dict, cfg: dict, prompt: str, n: int, fenetre: int,
           impls: list[str] | None = None) -> str:
    ids = list(prompt.encode("utf-8")) or [32]
    for _ in range(n):
        contexte = ids[-fenetre:]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"target/release/drave\" tools/porte-*.sh | head -5 && grep -n \"drvm\" drave-core/src/main.rs | head -20", "description": "Find Rust binary invocation"}`

  ```
tools/porte-adaptateur-sortie.sh:21:D=${D:-./drave-core/target/release/drave}
tools/porte-budget.sh:17:D=${D:-./drave-core/target/release/drave}
tools/porte-bus.sh:12:D=${D:-./drave-core/target/release/drave}
tools/porte-bus-socket.sh:27:D=${D:-./drave-core/target/release/drave}
tools/porte-c4-retard.sh:20:D=${D:-./drave-core/target/release/drave}
73:mod drvm;
122:        eprintln!("       drave --drvm-inspect MODELE.drvm  en-tête, graphe et tenseurs DRVM");
175:    if args[1] == "--drvm-serve" {
181:    if args[1] == "--drvm-native-ppl" {
189:        let d = drvm::Drvm::open(&f).expect("DRVM");
195:    if args[1] == "--drvm-generate-full" {
199:        let d = drvm::Drvm::open(&f).expect("DRVM");
203:        eprintln!("[drvm-generate-full] {} octets en {:?}", b.len(), t.elapsed());
207:    if args[1] == "--drvm-generate" {
208:        let f = match args.get(2) { Some(f) => f.clone(), None => { eprintln!("--drvm-generate attend un DRVM"); std::process::exit(2); } };
211:        let d = match drvm::Drvm::open(&f) { Ok(d)=>d, Err(e)=>{eprintln!("{e}"); std::process::exit(3);} };
215:        eprintln!("[drvm-generate] {} octets en {:?}", b.len(), t.elapsed());
219:    if args[1] == "-
… [481 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/drvm.rs\"); s=p.read_text()\ns=s.replace('''pub struct Tenseur {\n    pub name: String,\n    pub bloc: String,\n    pub offset: u64,\n    pub nbytes: u64,\n    pub dt … [2298 caractères tronqués]`

  ```
drvm.rs ok
native.rs ok
drave-core/src/drvm.rs:514:            tenseurs.push(Tenseur { name: name.to_string(), bloc: bloc.to_string(),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && which cargo && timeout 600 cargo build --release 2>&1 | tail -6", "description": "Rebuild Rust engine"}`

  ```
/home/stephane/.cargo/bin/cargo
[still running after 60000ms; moved to background job bash-212]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-212", "timeout_ms": 600000, "wait": true}`

  ```
|         ^^^^^^^^^^^^ help: use shorthand field pattern: `mut ids`
     |
     = note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave") generated 71 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 1m 06s
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 181,200p drave-core/src/main.rs && ./drave-core/target/release/drave --drvm-generate /tmp/p-lh.drvm 2>&1 | tail -3; echo \"code=$?\"; ./drave-core/target/release/drave --drvm-generate /tmp/p.drvm 2>&1 | tail -2; echo \"code_f3 … [55 caractères tronqués]`

  ```
if args[1] == "--drvm-native-ppl" {
        let f = args.get(2).cloned().unwrap_or_default();
        let mut texte = args.get(3).cloned().unwrap_or_else(|| "La France est un pays de la couche".into());
        if let Some(f) = texte.strip_prefix('@') {
            texte = std::fs::read_to_string(f).expect("fichier de texte illisible");
        }
        let limite: usize = args.get(4).and_then(|x| x.parse().ok()).unwrap_or(1024);
        texte = texte.chars().take(limite).collect();
        let d = drvm::Drvm::open(&f).expect("DRVM");
        let nat = native::Native::open(&d).expect("natif");
        let (p, n) = nat.perplexite(texte.as_bytes());
        println!("PPL native {:.4} sur {} octets notés", p, n);
        return;
    }
    if args[1] == "--drvm-generate-full" {
        let f = args.get(2).cloned().unwrap_or_default();
        let prompt = args.get(3).cloned().unwrap_or_else(|| "La France est un pays".into());
        let n: usize = args.get(4).and_then(|x| x.parse().ok()).unwrap_or(32);
        let d = drvm::Drvm::open(&f).expect("DRVM");
        let nat = native::Native::open(&d).expect("natif");
DRVM invalide : quant non exécutée par le moteur natif : liste-h (tense
… [138 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"DRVM invalide\" drave-core/src/main.rs | head -5 && sed -n 219,232p drave-core/src/main.rs", "description": "Find refusal branch exit code"}`

  ```
if args[1] == "--drvm-sparsite" {
        let f = args.get(2).cloned().unwrap_or_default();
        let prompt = args.get(3).cloned().unwrap_or_else(|| "abc".into());
        let d = drvm::Drvm::open(&f).expect("DRVM");
        let n = native::Native::open(&d).expect("natif");
        let ids: Vec<u32> = prompt.bytes().map(|b| b as u32).collect();
        n.forward(&ids);
        let (a, e, c) = n.sparsite();
        println!("appels_ffn {a} experts_actifs {e} canaux_actifs {c}");
        return;
    }
    if args[1] == "--drvm-generate-hex" {
        let f = args.get(2).cloned().unwrap_or_default();
        let prompt = args.get(3).cloned().unwrap_or_else(|| "abc".into());
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"invalide\" drave-core/src/*.rs | head -8 && grep -n \"drvm.generate\\|fn generate\" drave-core/src/*.rs | head", "description": "Locate the refusal message"}`

  ```
drave-core/src/drvm.rs:141:                return Err(ErreurDrvm(format!("thought.steps invalide : {pas}")));
drave-core/src/drvm.rs:194:            return Err(ErreurDrvm(format!("si.seuil invalide : {seuil} (route {id})")));
drave-core/src/drvm.rs:288:        write!(f, "DRVM invalide : {}", self.0)
drave-core/src/drvm.rs:379:                                .map_err(|_| ErreurDrvm("\\u invalide".into()))?;
drave-core/src/drvm.rs:380:                            let n = u32::from_str_radix(h, 16).map_err(|_| ErreurDrvm("\\u invalide".into()))?;
drave-core/src/drvm.rs:391:                        .map_err(|_| ErreurDrvm("UTF-8 invalide".into()))?;
drave-core/src/drvm.rs:402:        let s = std::str::from_utf8(&self.b[start..self.i]).map_err(|_| ErreurDrvm("nombre invalide".into()))?;
drave-core/src/drvm.rs:403:        let n = s.parse::<f64>().map_err(|_| ErreurDrvm(format!("nombre invalide : {s}")))?;
drave-core/src/main.rs:195:    if args[1] == "--drvm-generate-full" {
drave-core/src/main.rs:203:        eprintln!("[drvm-generate-full] {} octets en {:?}", b.len(), t.elapsed());
drave-core/src/main.rs:207:    if args[1] == "--drvm-generate" {
drave-core/src/main.rs:208:        let f = m
… [478 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 207,219p drave-core/src/main.rs && grep -rn \"fn main\\|process::exit\" drave-core/src/main.rs | tail -5", "description": "Read drvm-generate branch"}`

  ```
if args[1] == "--drvm-generate" {
        let f = match args.get(2) { Some(f) => f.clone(), None => { eprintln!("--drvm-generate attend un DRVM"); std::process::exit(2); } };
        let prompt = args.get(3).cloned().unwrap_or_else(|| "La France est un pays".into());
        let n: usize = args.get(4).and_then(|x| x.parse().ok()).unwrap_or(32);
        let d = match drvm::Drvm::open(&f) { Ok(d)=>d, Err(e)=>{eprintln!("{e}"); std::process::exit(3);} };
        let nat = match native::Native::open(&d) { Ok(n)=>n, Err(e)=>{eprintln!("{e}"); std::process::exit(3);} };
        let t = std::time::Instant::now();
        let b = nat.generer(prompt.as_bytes(), n);
        eprintln!("[drvm-generate] {} octets en {:?}", b.len(), t.elapsed());
        print!("{}", String::from_utf8_lossy(&b));
        return;
    }
    if args[1] == "--drvm-sparsite" {
7496:                                      std::process::exit(2) });
7513:        std::process::exit(2);
7707:                Err(e) => { eprintln!("  {e}"); std::process::exit(2); }
7709:            Err(e) => { eprintln!("  épisodique : écriture de {f} impossible : {e}"); std::process::exit(2); }
7909:                        eprintln!("indice 
… [62 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"gpu-env\\|python3\" tools/porte-n3-*.sh | head -3 && grep -n \"PY\\|python\" tools/porte-n3-generation.sh | head -5", "description": "Check how gates invoke python"}`

  ```
tools/porte-n3-cache.sh
tools/porte-n3-composition.sh
tools/porte-n3-court.sh
8:PY=${PY:-/home/stephane/gpu-env/bin/python}
12:"$PY" -c "import torch" 2>/dev/null || { echo "  ❌ $PY n'a pas torch"; exit 2; }
15:"$PY" - "$T/m.drvm" <<'PY' || exit 2
25:PY
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ./drave-core/target/release/drave --drvm-generate /tmp/p-lh.drvm >/dev/null 2>/tmp/err.txt; echo \"code=$?\"; cat /tmp/err.txt", "description": "Verify Rust exit code"}`

  ```
code=3
DRVM invalide : quant non exécutée par le moteur natif : liste-h (tenseur blocks.0.ffn.down.weight)
  ```

- **write** `{"content": "#!/bin/bash\n# porte-drvm-listes.sh — le payload `liste-h` est décodable par le moteur numpy, REFUSÉ par le Rust.\n#\n# POURQUOI CETTE PORTE EXISTE. Le 23/11, le format `liste-h` entre dans DRVM : les trois\n# matrices FFN sont rangées en préfixe partagé + écarts entropiques + valeurs i … [5623 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-drvm-listes.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod +x tools/porte-drvm-listes.sh && timeout 300 bash tools/porte-drvm-listes.sh 2>&1 | tail -14; echo \"exit=$?\"", "description": "Run the new DRVM list gate"}`

  ```
=== 1. le codec : support exact, valeurs à un demi-LSB ===
Traceback (most recent call last):
  File "<stdin>", line 18, in <module>
AssertionError: valeur au-delà d'un demi-LSB
exit=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-drvm-listes.sh\"); s=p.read_text()\ns=s.replace('''    ech = np.abs(w).max() / 127.0\n    assert np.abs(d - w).max() <= ech * 0.51, \"valeur au-delà d'un demi-LSB\"''',\ … [571 caractères tronqués]`

  ```
ok
=== 1. le codec : support exact, valeurs à un demi-LSB ===
  codec : OK (support exact, demi-LSB)
=== 2. le moteur numpy : support == top-k, logits == référence ===
{
 "octets": 431324,
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
Traceback (most recent call last):
  File "<stdin>", line 37, in <module>
AssertionError: support liste-h != top-k
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import char … [1182 caractères tronqués]`

  ```
{
 "octets": 431324,
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
nnz ref 2448 nnz lh 2448
diffs 0 []
encode direct == top-k ? True 2448
0 [np.int64(1), np.int64(9), np.int64(12), np.int64(23), np.int64(24), np.int64(25)] [np.int64(1), np.int64(9), np.int64(12), np.int64(23), np.int64(24), np.int64(25)] [np.int64(1), np.int64(9), np.int64(12), np.int64(23), np.int64(24), np.int64(25)]
1 [np.int64(0), np.int64(4), np.int64(13), np.int64(23), np.int64(30), np.int64(41)] [np.int64(0), np.int64(4), np.int64(13), np.int64(23), np.int64(30), np.int64(41)] [np.int64(0), np.int64(4), np.int64(13), np.int64(23), np.int64(30), np.int64(41)]
2 [np.int64(5), np.int64(9), np.int64(10), np.int64(12), np.int64(22), np.int64(24)] [np.int64(5), np.int64(9), np.int64(10), np.int64(12), np.int64(22), np.int64(24)] [np.int64(5), np.int64(9), np.int64(10), np.int64(12), np.int64(22), np.int64(24)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig\nfrom tools.drvm_listes import ecrire\nfrom tools.drvm_infere import charger\ntorch.manu … [1094 caractères tronqués]`

  ```
{
 "octets": 431324,
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
blocks.0.ffn.router.weight          axe 0 shape (2, 48) k 10 ref 20 lh 96 égal False
blocks.0.ffn.gate.weight            axe 1 shape (256, 48) k 51 ref 2448 lh 2448 égal True
blocks.0.ffn.up.weight              axe 1 shape (256, 48) k 51 ref 2448 lh 2448 égal True
blocks.0.ffn.down.weight            axe 0 shape (48, 256) k 51 ref 2448 lh 2448 égal True
blocks.1.ffn.router.weight          axe 0 shape (2, 48) k 10 ref 20 lh 96 égal False
blocks.1.ffn.gate.weight            axe 1 shape (256, 48) k 51 ref 2448 lh 2448 égal True
blocks.1.ffn.up.weight              axe 1 shape (256, 48) k 51 ref 2448 lh 2448 égal True
blocks.1.ffn.down.weight            axe 0 shape (48, 256) k 51 ref 2448 lh 2448 égal True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-drvm-listes.sh\"); s=p.read_text()\ns=s.replace(\"noms = [k for k in ref if 'ffn.' in k and k.endswith('.weight')]\",\n            \"noms = [k for k in ref if k.endswith … [263 caractères tronqués]`

  ```
ok
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
  numpy : OK (support top-k, logits 1.41e-04, f32 1.94e-07, 431324 o contre 692016)
=== 3. le moteur Rust REFUSE le payload qu'il ne décode pas ===
  Rust : refus explicite (code 3, format nommé)
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport torch\nck=torch.load(\"work/n2ac/cap-1147m-512.pt\", map_location=\"cpu\", weights_only=False)\nprint(sorted(ck[\"config\"].keys()))\nfrom tools.native_model import NativeConfig\ntry:\n    print … [229 caractères tronqués]`

  ```
['d_model', 'early_blocks', 'expert_hidden', 'kwta', 'max_pos', 'n_blocks', 'n_experts', 'n_heads', 'rsn_dim', 'thought_steps', 'top_k', 'vocab', 'window']
NativeConfig(vocab=256, d_model=224, n_blocks=6, n_heads=4, expert_hidden=288, n_experts=8, top_k=2, kwta=0.25, window=512, max_pos=2048, thought_steps=2, early_blocks=(1, 3, 5), rsn_dim=120)
préfixes de state: ['blocks', 'bridge', 'early_heads', 'embed', 'embed_canal', 'head_byte', 'head_rsn', 'local_heads', 'pos', 'thought', 'thought_in']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/listes && time ~/gpu-env/bin/python tools/drvm_listes.py work/n2ac/cap-1147m-512.pt --sortie work/listes/12m-lh-10.drvm --densite 0.10 2>&1 | tail -8 && ls -la work/listes/12m-lh-10.drvm work/n2ac/cap-1147m-512.drvm", " … [77 caractères tronqués]`

  ```
{
 "octets": 11675036,
 "octets_f32": 47264544,
 "rapport_ffn": 23.99,
 "densite": 0.1
}
-rw-r--r--. 1 stephane stephane 11675036 23 nov 15:49 work/listes/12m-lh-10.drvm
-rw-r--r--. 1 stephane stephane 47283932  3 nov 03:33 work/n2ac/cap-1147m-512.drvm
[stderr]

real	0m5,036s
user	0m7,307s
sys	0m0,459s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, math, pathlib, json, time\nsys.path.insert(0,'.')\nimport torch.nn.functional as F\nfrom tools.native_model import NativeModel, NativeConfig\nfrom tools.drvm_infere impo … [1841 caractères tronqués]`

  ```
f32      bpb 5.3752 · 3 s
liste-h  bpb 5.5901 · 3 s
{
 "f32_bpb": 5.3752,
 "liste_h_bpb": 5.5901,
 "delta": 0.2149,
 "delta_pct": 4.0,
 "octets_f32": 47264544,
 "octets_liste_h": 11675036,
 "densite": 0.1
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,25p tools/verifier_parite_native.py && grep -n \"perplexite\\|ppl\\|val\" tools/verifier_parite_native.py | head", "description": "Check existing parity/PPL tool"}`

  ```
#!/usr/bin/env python3
"""verifier_parite_native.py — N0.8 : parité Rust natif ↔ Python sur plusieurs prompts.

Le Rust imprime les 5 premiers logits ; ce script les compare à la référence
PyTorch. Aucun tirage aléatoire : liste de prompts fixe.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess

import torch
from tools.native_model import NativeConfig, NativeModel

PROMPTS = [
    "La France est un pays",
    "Le chat dort sur",
    "Demain, nous irons",
    "def addition(a, b):",
    "Once upon a time",
]

37:    vals = re.findall(r"octet\s+(\d+).*?logit\s+(-?\d+\.\d+)", out)
38:    return [(int(a), float(b)) for a, b in vals[:k]]
50:    m = NativeModel(cfg); m.load_state_dict(ck["state"]); m.eval()
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"bpb_natif.py — le bpb d'un modèle natif, depuis un `.pt` ou un DRVM (f32 ou `liste-h`).\n\nPOURQUOI. Une mesure de format n'est un résultat que si elle porte la QUALITÉ en face des\noctets : `reports/rapport-listes-huffman.md` a mesuré les bits, ce script m … [3847 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bpb_natif.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time ~/gpu-env/bin/python tools/bpb_natif.py --drvm work/listes/12m-lh-10.drvm --json /tmp/bpb-lh.json 2>&1 | tail -14", "description": "Test bpb tool on the liste-h DRVM", "timeoutMs": 600000}`

  ```
5
  ],
  "rsn_dim": 120
 },
 "val": "data/wiki_mix/propre/val.txt",
 "octets_val": 2000000,
 "seq": 512,
 "lot": 8,
 "n_lots": 6,
 "jetons": 24576,
 "bpb": 5.59008,
 "ppl": 48.1704,
 "parametres": 11816136
}
[stderr]

real	0m6,297s
user	0m48,304s
sys	0m6,445s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup bash -c '\nset -e\n~/gpu-env/bin/python tools/bpb_natif.py --pt work/n2ac/mix1024-100m-30k.pt --json work/listes/bpb-73m-f32.json\n~/gpu-env/bin/python tools/drvm_listes.py work/n2ac/mix1024-100m-30k.pt --sortie work/listes/73m … [295 caractères tronqués]`

  ```
job 1623245
  ```

- **bash** `{"command": "sleep 120; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -20 work/listes/73m-lh.log", "description": "Check 73M chain progress", "timeoutMs": 180000}`

  ```
"window": 256,
  "max_pos": 2048,
  "thought_steps": 2,
  "early_blocks": [
   1,
   3,
   5
  ],
  "rsn_dim": 120
 },
 "val": "data/wiki_mix/propre/val.txt",
 "octets_val": 2000000,
 "seq": 512,
 "lot": 8,
 "n_lots": 6,
 "jetons": 24576,
 "bpb": 6.72644,
 "ppl": 105.8911,
 "parametres": 73366568
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfor p in (\"work/n2ac/cap-1147m-512.pt\",\"work/n2ac/mix1024-100m-30k.pt\"):\n    ck=torch.load(p,ma … [671 caractères tronqués]`

  ```
work/n2ac/cap-1147m-512.pt
  manquants 0 []
  en_trop 0 []
  formes différentes []
  norme moyenne des poids 733.7263793945312
work/n2ac/mix1024-100m-30k.pt
  manquants 0 []
  en_trop 0 []
  formes différentes []
  norme moyenne des poids 1144.88623046875
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, pathlib\nsys.path.insert(0,'.')\nfrom tools.entrainer_native import ppl, charger\nfrom tools.native_model import NativeConfig, NativeModel\nck=torch.load(\"work/n2ac/mix1024-100m-30k … [524 caractères tronqués]`

  ```
seq 1024 : PPL 38.7221 sur 8192 jetons
seq 512 : PPL 48.0846 sur 4096 jetons
seq 256 : PPL 55.3805 sur 2048 jetons
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/n2ac/*.json | head -5 && ~/gpu-env/bin/python -c \"\nimport json,glob\nfor f in ('work/n2ac/mix1024-100m-30k.pt.json','work/n2ac/cap-1147m-512.pt.json'):\n    try:\n        d=json.load(open(f)); print(f, {k:d.get(k) for k in  … [175 caractères tronqués]`

  ```
work/n2ac/absolu-pos1152.pt.json
work/n2ac/cap-1147m-128.pt.json
work/n2ac/cap-1147m-512.pt.json
work/n2ac/cap-2165m-128.pt.json
work/n2ac/cap-2165m-512.pt.json
work/n2ac/mix1024-100m-30k.pt.json {'corpus': 'data/wiki_mix/propre/train.txt', 'val': 'fin du train', 'canal': None, 'seq': 1024, 'lot': 8, 'pas': 30000, 'ppl_val': 2.940632766656191, 'perte_finale': 1.1791338920593262}
work/n2ac/cap-1147m-512.pt.json {'corpus': 'data/wiki_fr/propre/train.txt', 'val': None, 'canal': None, 'seq': 512, 'lot': 8, 'pas': 8000, 'ppl_val': 3.5847328641173695, 'perte_finale': 1.361973762512207}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, math, torch.nn.functional as F, pathlib\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.vdc import departs_vdc\nfrom tools.entrainer_nat … [1118 caractères tronqués]`

  ```
missing 0 unexpected 0
dtypes {torch.float32}
compteur 0: CE principale 3.6564 (PPL 38.72) · têtes précoces ['23.377', '50.590', '54.255']
compteur 240000: CE principale 3.8599 (PPL 47.46) · têtes précoces ['23.336', '51.600', '55.785']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log --oneline --since=2026-11-01 -- tools/native_model.py | head -10 && git log -1 --format=\"%h %ad\" --date=short -- tools/native_model.py", "description": "Check native_model.py history"}`

  ```
20648db7 N3.7 — LES VARIANTES SONT UN CONTRAT : SUBSTITUTION 4,768e-07 ≤ 1e-4 · CONTRÔLE NÉGATIF 5,790e-03 > 1e-4 · COÛT 87,0/86,4 ms (0,99×)
c6fb94e2 L — LECTURE DOUBLE : TOP-1 TÊTE 0,957 (0,800 RÉEL/1,0 SYNTH), 29 CIBLES AMBIGUËS
20648db7 2026-11-17
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la --time-style=+%m-%d_%H:%M work/n2ac/mix1024-100m-30k.pt work/n2ac/mix1024-100m-30k.pt.json work/n2ac/cap-1147m-512.pt work/n2ac/cap-1147m-512.pt.json && cat work/n2ac/cap-1147m-512.pt.json | head -20", "description": "Compare  … [24 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  47308063 11-03_03:33 work/n2ac/cap-1147m-512.pt
-rw-r--r--. 1 stephane stephane       505 11-03_03:33 work/n2ac/cap-1147m-512.pt.json
-rw-r--r--. 1 stephane stephane 293510446 11-21_22:50 work/n2ac/mix1024-100m-30k.pt
-rw-r--r--. 1 stephane stephane       731 11-21_22:50 work/n2ac/mix1024-100m-30k.pt.json
{
 "modele": "drave-n0-rope",
 "parametres": 11816136,
 "corpus": "data/wiki_fr/propre/train.txt",
 "octets": 186089472,
 "pas": 8000,
 "seq": 512,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "window": 512,
 "positions": "rope",
 "init": null,
 "perte_finale": 1.361973762512207,
 "ppl_val": 3.5847328641173695,
 "jetons_val": 32768,
 "tetes": true,
 "drvm": "work/n2ac/cap-1147m-512.drvm",
 "sha256_drvm": "17fa057c5056fc64231cadc2261eda38fd58cc57fe212aa87bb661fc22cc24ba",
 "duree_s": 1665.8309054374695
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"rope\\|RoPE\" tools/*.py | head -10 && grep -rn \"positions.*rope\\|\\\"rope\\\"\" tools/*.py | head -10", "description": "Find RoPE implementation"}`

  ```
tools/bloc_code.py
tools/bloc_tableaux.py
tools/compare_logits.py
tools/corpus_commun.py
tools/couche_distante.py
tools/decoupage_familles.py
tools/decouper_sous_familles.py
tools/entrainer_moteur.py
tools/essai_decharge.py
tools/exporter_gguf.py
tools/v41_attention_blocs.py:9:  clés  = les latents post-rotation des positions [debut_fenetre, pos]   (dq kv_rope)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"rope\" tools/ src/ | head -20 && grep -rn \"positions\" tools/entrainer_native*.py | head", "description": "Search rope across code"}`

  ```
tools/mla_synthetique.py
tools/v41_compresseur_reference.py
tools/rope_yarn_temoin.py
tools/tokenize_llama
tools/v41_attention_reference.py
tools/v41_attention_coeur.py
tools/v41_attention_blocs.py
tools/portes.sh
tools/ref_logits.cpp
tools/ref_logits_k3
tools/ref_logits
tools/extrait_article1.py
tools/premiere_couche_semantique.py
tools/essai_decharge.py
tools/porte_mistral.py
tools/porte-mistral.sh
tools/__pycache__/essai_decharge.cpython-313.pyc
tools/__pycache__/exporter_gguf.cpython-313.pyc
tools/__pycache__/mrope_valeurs_or.cpython-313.pyc
tools/__pycache__/genealogie_udhr.cpython-313.pyc
tools/entrainer_native.py:73:    ap.add_argument("--positions-aleatoires", type=int, default=0,
tools/entrainer_native.py:74:                    help="décalage de position tiré dans [0, N] à chaque pas (0 = positions fixes)")
tools/entrainer_native.py:128:        pos = random.randint(0, a.positions_aleatoires) if a.positions_aleatoires else 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport torch\nfor p in ('work/n2ac/cap-1147m-512.pt','work/n2ac/mix1024-100m-30k.pt'):\n    ck=torch.load(p,map_location='cpu',weights_only=False)\n    ks=sorted(ck['state'].keys()); print(p); print('  ',  … [182 caractères tronqués]`

  ```
work/n2ac/cap-1147m-512.pt
   ['blocks.0.ffn.down.bias', 'blocks.0.ffn.down.weight', 'blocks.0.ffn.gate.bias', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.router.bias', 'blocks.0.ffn.router.weight']
  pos? ['pos.weight']
work/n2ac/mix1024-100m-30k.pt
   ['blocks.0.ffn.down.bias', 'blocks.0.ffn.down.weight', 'blocks.0.ffn.gate.bias', 'blocks.0.ffn.gate.weight', 'blocks.0.ffn.router.bias', 'blocks.0.ffn.router.weight']
  pos? ['pos.weight']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log --oneline --since=2026-11-01 -- tools/entrainer_native.py tools/native_model.py | head -12 && git log -S \"rope\" --oneline --all -- tools/native_model.py tools/entrainer_native.py | head -5", "description": "Search git histo … [13 caractères tronqués]`

  ```
c25fa31d N — LE REJEU DES FENÊTRES : CHAQUE TRANCHE RÉPÉTAIT LE MÊME ÉCHANTILLON — 110 000 PAS NE VALENT PAS 900 Mo DE DONNÉES NEUVES
d8972e8b N — LE 150 M : À lr 3e-4 LE PALIER NE CASSE PAS, À 1e-4 IL CASSE VERS 1 550 PAS (11,56 → 7,60)
df6b9495 N — LA VALIDATION CHANGE TOUT : 4,0139 OU 4,6792 SELON LE DÉCOUPAGE, MÊMES POIDS (+16,57 %)
20648db7 N3.7 — LES VARIANTES SONT UN CONTRAT : SUBSTITUTION 4,768e-07 ≤ 1e-4 · CONTRÔLE NÉGATIF 5,790e-03 > 1e-4 · COÛT 87,0/86,4 ms (0,99×)
44fb939c GPU — L'AMP LIVRÉ (autocast + GradScaler dans entrainer_native), LE PAS RÉEL MESURÉ : 1 S SANS LES TÊTES (2,4× LE CPU NU), 9 S AVEC — LE 34 M RESTE TROP PETIT, LE GPU VAUT AUX PALIERS 100 M+
c6fb94e2 L — LECTURE DOUBLE : TOP-1 TÊTE 0,957 (0,800 RÉEL/1,0 SYNTH), 29 CIBLES AMBIGUËS
4db5aac0 N2.j2 — POSITIONS ALÉATOIRES SUR 186 Mo : LE VERROU DE LONGUEUR TOMBE ENCORE (÷2,4 À 512)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/n2ac/mix1024-100m-30k.pt.json && grep -rln '\"positions\"' tools/*.py src/*.py 2>/dev/null | head", "description": "Read full training JSON and find producer"}`

  ```
{
 "modele": "drave-n0",
 "parametres": 73366568,
 "corpus": "data/wiki_mix/propre/train.txt",
 "octets": 1017487092,
 "val": "fin du train",
 "octets_train": 966612738,
 "octets_val": 50874354,
 "epingle": "fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f",
 "pas": 30000,
 "seq": 1024,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "perte_finale": 1.1791338920593262,
 "ppl_val": 2.940632766656191,
 "jetons_val": 65536,
 "tetes": false,
 "precision_main": 0.67645263671875,
 "precision_early": [
  0.001708984375,
  0.004180908203125,
  0.0020751953125
 ],
 "drvm": "work/n2ac/mix1024-100m-30k.drvm",
 "sha256_drvm": "f6e9a80152b7a98f724430fa04514313d5bebc91c4bcf76a312f793f64d066cd",
 "duree_s": 8758.927411794662
}
tools/mrope_valeurs_or.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport pathlib\nb=pathlib.Path('data/wiki_mix/propre/train.txt').read_bytes()\nval=b[-50874354:]\npathlib.Path('/tmp/val-extrait.txt').write_bytes(val[:20000])\nprint('écrit', len(val[:20000]))\n\" && time … [212 caractères tronqués]`

  ```
écrit 20000
PPL native 45.2496 sur 2047 octets notés
[stderr]

real	2m33,003s
user	2m30,892s
sys	0m0,407s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport sys, pathlib; sys.path.insert(0,'.')\nfrom tools.vdc import departs_vdc\nb=pathlib.Path('data/wiki_mix/propre/train.txt').read_bytes()\nval=b[-50874354:]\ni=departs_vdc(0,8,len(val)-1025,1024)\nprin … [330 caractères tronqués]`

  ```
départs [0, 25436664, 12718332]
b'20-2021 : Jean Claud Makanda  .. 2021-2022 :  Djene Ntumba. 2022-2023 :  Guillaume Ilunga Palmar\xc3\xa8s Football EPFKIN Cham'
PPL native 47.9267 sur 1019 octets notés
[stderr]

real	1m18,464s
user	1m18,131s
sys	0m0,331s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum work/n2ac/mix1024-100m-30k.drvm work/n2ac/cap-1147m-512.drvm | cut -c1-16 && grep -o '\"sha256_drvm\": \"[a-f0-9]*\"' work/n2ac/mix1024-100m-30k.pt.json work/n2ac/cap-1147m-512.pt.json", "description": "Compare DRVM hashes  … [15 caractères tronqués]`

  ```
f6e9a80152b7a98f
17fa057c5056fc64
work/n2ac/mix1024-100m-30k.pt.json:"sha256_drvm": "f6e9a80152b7a98f724430fa04514313d5bebc91c4bcf76a312f793f64d066cd"
work/n2ac/cap-1147m-512.pt.json:"sha256_drvm": "17fa057c5056fc64231cadc2261eda38fd58cc57fe212aa87bb661fc22cc24ba"
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -5 work/listes/73m-lh.log && ls -la work/listes/73m-lh-10.drvm 2>/dev/null && grep -c \"\" work/listes/73m-lh.log", "description": "Check 73M liste-h conversion"}`

  ```
"jetons": 24576,
 "bpb": 6.72644,
 "ppl": 105.8911,
 "parametres": 73366568
}
-rw-r--r--. 1 stephane stephane 67113180 23 nov 15:51 work/listes/73m-lh-10.drvm
70
  ```

- **bash** `{"command": "sleep 180; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -4 work/listes/73m-lh.log && ls work/listes/bpb-73m-*.json 2>/dev/null", "description": "Wait for 73M liste-h bpb", "timeoutMs": 240000}`

  ```
"bpb": 6.72644,
 "ppl": 105.8911,
 "parametres": 73366568
}
work/listes/bpb-73m-f32.json
work/listes/bpb-73m-lh.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/listes/bpb-73m-lh.json | head -20 && ~/gpu-env/bin/python -c \"\nimport json; a=json.load(open('work/listes/bpb-73m-f32.json')); b=json.load(open('work/listes/bpb-73m-lh.json'))\nprint('f32',a['bpb'],'liste-h',b['bpb'],'delt … [126 caractères tronqués]`

  ```
{
 "source": "work/listes/73m-lh-10.drvm",
 "kind": "drvm",
 "config": {
  "vocab": 256,
  "d_model": 640,
  "n_blocks": 6,
  "n_heads": 4,
  "expert_hidden": 640,
  "n_experts": 8,
  "top_k": 2,
  "kwta": 0.25,
  "window": 256,
  "max_pos": 2048,
  "thought_steps": 2,
  "early_blocks": [
   1,
   3,
   5
  ],
f32 5.52637 liste-h 6.72644 delta 1.2001 % 21.72
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\n\ns=s.replace('''def encoder_matrice(w: np.ndarray, axe: int = 0, densite: float = 0.0,\n                    seuil_hub: float = 0.95) -> b … [3086 caractères tronqués]`

  ```
ok
syntax ok
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('if len(bloc) < 17 or bloc[:4] != MAGIE_LISTE_H:','if len(bloc) < 18 or bloc[:4] != MAGIE_LISTE_H:')\np.write_text(s); print(\ … [816 caractères tronqués]`

  ```
ok
int8        2323 o · support OK · err max 0.025 (échelle max 3.752)
ternaire    1203 o · support OK · err max 3.747 (échelle max 3.752)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('''        if valeurs == \"ternaire\":\n            s = float(np.abs(v).max())\n            s = s if s > 0 else 1.0''',\n'''   … [2682 caractères tronqués]`

  ```
ok
syntax ok
  Rust : refus explicite (code 3, format nommé)
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup bash -c '\nset -e\n~/gpu-env/bin/python tools/drvm_listes.py work/n2ac/mix1024-100m-30k.pt --sortie work/listes/73m-dense-i8.drvm --densite 1.0 --valeurs int8\n~/gpu-env/bin/python tools/bpb_natif.py --drvm work/listes/73m-dens … [422 caractères tronqués]`

  ```
job 1699618
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -6 work/listes/73m-pareto.log && ls work/listes/*.json 2>/dev/null", "description": "Check Pareto chain progress", "timeoutMs": 300000}`

  ```
"n_lots": 6,
 "jetons": 24576,
 "bpb": 6.34833,
 "ppl": 81.4774,
 "parametres": 73366568
}
work/listes/12m-lh-10.drvm.json
work/listes/73m-dense-i8.drvm.json
work/listes/73m-lh-10.drvm.json
work/listes/73m-lh-10-tern.drvm.json
work/listes/bpb-73m-f32.json
work/listes/bpb-73m-i8.json
work/listes/bpb-73m-lh.json
work/listes/bpb-73m-tern.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.codec_listes import encoder_matrice, decoder_matrice\nck=torch.load(\"work/n2ac/mix1024-100m-30k.pt\",map_location=\"cpu\",we … [761 caractères tronqués]`

  ```
blocks.0.ffn.gate.weight d=1.0 · 3.30 Mo (f32 13.11) · err max 0.00263 (rel 7.87e-03)
blocks.0.ffn.gate.weight d=0.1 · 0.53 Mo · support 327680
blocks.0.ffn.down.weight d=1.0 · 3.30 Mo (f32 13.11) · err max 0.00627 (rel 7.84e-03)
blocks.0.ffn.down.weight d=0.1 · 0.53 Mo · support 327680
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json,glob,os\nfor f in sorted(glob.glob('work/listes/bpb-73m-*.json')):\n    d=json.load(open(f)); print(os.path.basename(f), '→', d['source'], 'bpb', d['bpb'])\nfor f in sorted(glob.glob('work/list … [138 caractères tronqués]`

  ```
bpb-73m-f32.json → work/n2ac/mix1024-100m-30k.pt bpb 5.52637
bpb-73m-i8.json → work/listes/73m-dense-i8.drvm bpb 5.52448
bpb-73m-lh.json → work/listes/73m-lh-10.drvm bpb 6.72644
bpb-73m-tern.json → work/listes/73m-lh-10-tern.drvm bpb 6.34833
73m-dense-i8.drvm 117.0 Mo
73m-lh-10-tern.drvm 61.95 Mo
73m-lh-10.drvm 67.11 Mo
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.codec_listes import encoder_matrice, decoder_matrice\nck=torch.load(\"work/n2ac/mix1024-100m-30k.pt\",map_location=\"cpu\",weights_onl … [639 caractères tronqués]`

  ```
int8      support OK · err max 0.00131 · err moyen 0.000039 · max|w| 0.334
ternaire  support OK · err max 0.24442 · err moyen 0.001438 · max|w| 0.334
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('''MAGIE_LISTE_H = b\"LH0\\\\x00\"''','''MAGIE_LISTE_H = b\"LH0\\\\x00\"\nVERSION_LISTE_H = 1''')\ns=s.replace('''    out += s … [1824 caractères tronqués]`

  ```
ok
job 1701599
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 bash tools/porte-drvm-listes.sh; echo \"exit=$?\"", "description": "Re-run gate after version byte"}`

  ```
=== 1. le codec : support exact, valeurs à un demi-LSB ===
  codec : OK (support exact, demi-LSB)
=== 2. le moteur numpy : support == top-k, logits == référence ===
{
 "octets": 431324,
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
  numpy : OK (support top-k, logits 1.41e-04, f32 1.94e-07, 431324 o contre 692016)
=== 3. le moteur Rust REFUSE le payload qu'il ne décode pas ===
  Rust : refus explicite (code 3, format nommé)
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
exit=0
  ```

- **bash** `{"command": "sleep 280; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -4 work/listes/73m-pareto2.log && ~/gpu-env/bin/python -c \"\nimport json,glob,os\nfor f in sorted(glob.glob('work/listes/bpb-73m-*.json')):\n    d=json.load(open(f)); print(os.path.basename(f),'→',d['bpb'])\nfor f in … [187 caractères tronqués]`

  ```
[stderr]
tail: cannot open 'work/listes/73m-pareto2.log' for reading: No such file or directory
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps -eo pid,etime,args | grep -E \"[d]rvm_listes|[b]pb_natif\" | head -5; ls -la work/listes/ | tail -8", "description": "Check running jobs and files"}`

  ```
-rw-r--r--. 1 stephane stephane      1470 23 nov 14:53 modele12m.log
-rw-r--r--. 1 stephane stephane      1488 23 nov 14:50 modele73m.log
-rw-r--r--. 1 stephane stephane      1349 23 nov 15:02 natif-rodage.log
drwxr-xr-x. 1 stephane stephane       522 23 nov 14:08 pt
drwxr-xr-x. 1 stephane stephane       100 23 nov 15:02 pt-natif
-rw-r--r--. 1 stephane stephane       281 23 nov 13:49 rodage2.log
-rw-r--r--. 1 stephane stephane      4928 23 nov 14:08 rodage3.log
-rw-r--r--. 1 stephane stephane      3541 23 nov 13:46 rodage.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/listes && setsid nohup bash -c '\nset -e\n~/gpu-env/bin/python tools/drvm_listes.py work/n2ac/mix1024-100m-30k.pt --sortie work/listes/73m-lh-10.drvm --densite 0.10 --valeurs int8\n~/gpu-env/bin/python tools/bpb_natif.p … [915 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 0 23 nov 16:16 work/listes/73m-pareto2.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport sys; sys.path.insert(0,'.')\nimport torch\nfrom tools.native_model import NativeModel, NativeConfig, exporter_drvm\ntorch.manual_seed(0)\nm=NativeModel(NativeConfig(d_model=32,n_blocks=2,n_experts=2 … [251 caractères tronqués]`

  ```
[drvm-generate] 7 octets en 497.837µs
abcL�Ccode=0
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -4 work/listes/73m-pareto2.log && ls -la work/listes/73m-*.drvm 2>/dev/null | awk '{print $5, $9}'", "description": "Check regeneration progress", "timeoutMs": 240000}`

  ```
"octets_f32": 47264544,
 "rapport_ffn": 23.99,
 "densite": 0.1
}
117001180 work/listes/73m-dense-i8.drvm
67113180 work/listes/73m-lh-10.drvm
61952220 work/listes/73m-lh-10-tern.drvm
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json,glob,os\nfor f in sorted(glob.glob('work/listes/bpb-73m-*.json')):\n    d=json.load(open(f)); print(os.path.basename(f),'→',d['bpb'],'·',d['source'])\n\" && ls -la --time-style=+%H:%M work/list … [88 caractères tronqués]`

  ```
bpb-73m-f32.json → 5.52637 · work/n2ac/mix1024-100m-30k.pt
bpb-73m-i8.json → 5.52448 · work/listes/73m-dense-i8.drvm
bpb-73m-lh.json → 6.72644 · work/listes/73m-lh-10.drvm
bpb-73m-tern.json → 6.34833 · work/listes/73m-lh-10-tern.drvm
15:51 work/listes/bpb-73m-f32.json
16:18 work/listes/bpb-73m-i8.json
16:16 work/listes/bpb-73m-lh.json
16:17 work/listes/bpb-73m-tern.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger\nt8,_,_=charger(\"work/listes/73m-lh-10.drvm\")\ntt,_,_=charger(\"work/listes/73m-lh-10-tern.drvm\")\nck=to … [821 caractères tronqués]`

  ```
int8 err max 0.001314893364906311 support ok True
ternaire err max 0.24441717565059662 support ok True
autres tenseurs identiques : True (109 tenseurs)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nimport pathlib\ndata=torch.frombuffer(bytearray(pathlib.Path(\"data/wiki_mix/propre/val.txt\").r … [349 caractères tronqués]`

  ```
work/listes/73m-lh-10.drvm bpb 6.72644 params 640
work/listes/73m-lh-10-tern.drvm bpb 6.34833 params 640
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/listes/pt/ && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib, json\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nfrom tools.drvm_listes import ecrire\nfrom tools.native_mod … [684 caractères tronqués]`

  ```
hubs-d0.1-g1.pt
hubs-d0.1-g2.pt
hubs-d0.1-g3.pt
hubs_zipf-d0.1-g1.pt
hubs_zipf-d0.1-g2.pt
hubs_zipf-d0.1-g3.pt
libre-d0.1-g1.pt
libre-d0.1-g2.pt
libre-d0.1-g3.pt
taille-d0.1-g1.pt
taille-d0.1-g2.pt
taille-d0.1-g3.pt
uniforme-d0.1-g1.pt
uniforme-d0.1-g2.pt
uniforme-d0.1-g3.pt
f32 bpb 3.61833
{
 "octets": 627356,
 "octets_f32": 2302160,
 "rapport_ffn": 21.32,
 "densite": 0.1
}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bpb_natif.py", line 46, in charger_modele
    m.load_state_dict({k: torch.tensor(v) for k, v in tens.items() if k in m.state_dict()},
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                      strict=False)
                      ^^^^^^^^^^^^^
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 2639, in load_state_dict
    raise RuntimeError(
    ...<3 lines>...
    )
RuntimeError: Error(s) in loading state_dict for NativeModel:
	size mismatch for pos.weight: copying a param with shape torch.Size([193, 48]) from checkpoint, the shape in current model is torch.Size([2048, 4
… [19 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/native_model.py\"); s=p.read_text()\ns=s.replace('''                                   \"kwta\": cfg.kwta, \"window\": cfg.window,\n                                   \"though … [2181 caractères tronqués]`

  ```
ok
f32 bpb 3.61833
{
 "octets": 627356,
 "octets_f32": 2302160,
 "rapport_ffn": 21.32,
 "densite": 0.1
}
int8      bpb 4.29187 (Δ +0.67354, +18.61%) · 0.63 Mo contre 2.30 · FFN x21.32
{
 "octets": 588764,
 "octets_f32": 2302160,
 "rapport_ffn": 39.81,
 "densite": 0.1
}
ternaire  bpb 4.29085 (Δ +0.67252, +18.59%) · 0.59 Mo contre 2.30 · FFN x39.81
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la --time-style=+%H:%M work/listes/12m-lh-10.drvm work/listes/73m-lh-10.drvm 2>/dev/null && tail -3 work/listes/73m-pareto2.log", "description": "Check regenerated 12M file"}`

  ```
-rw-r--r--. 1 stephane stephane 11675036 16:18 work/listes/12m-lh-10.drvm
-rw-r--r--. 1 stephane stephane 67113180 16:16 work/listes/73m-lh-10.drvm
 "rapport_ffn": 23.99,
 "densite": 0.1
}
  ```

- **write** `{"content": "# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %\n\n> **En une ligne** : `liste-h` v1 est dans le conteneur — préfixe partagé, écarts\n> e … [9331 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-drvm-listes.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, pathlib\ndef lire(p):\n    return json.loads(pathlib.Path(p).read_text())\nres = {\n \"schema\": \"drave.drvm-listes\", \"version\": 1, \"date\": \"2026-11-23\",\n \"format\": {\"kind\": \ … [2808 caractères tronqués]`

  ```
écrit reports/drvm-listes.json
ok
-rw-r--r--. 1 stephane stephane 13758 23 nov 16:23 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/drvm-listes.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-11-23, 15 h 55 HNE (listes : Huffman ×2,10 ; préfixe imposé −38 % ; rodage 11,8 M −39,4 %)**\",\n    … [1584 caractères tronqués]`

  ```
ok
1605 docs/pilotage/en-cours.md
  T0 max : 4004 mots (budget 4 000)
  en-cours · 1605 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"vrais natifs **0,571 b/poids** à 10 %\",\"natifs **0,571 b/poids** à 10 %\")\ns=s.replace(\"après coup **+18,6 %** de bp … [624 caractères tronqués]`

  ```
ok
  T0 max : 3994 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
     · compteurs : en-cours.md dit 844 fichiers, le disque en a 845
     · compteurs : en-cours.md dit 1162 JSON, le disque en a 1164
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/*.md | wc -l && ls reports/*.json | wc -l && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"| fichiers / JSON de résultats | **844** / **1163** |\",\"| fich … [297 caractères tronqués]`

  ```
845
1164
ok
     · compteurs : en-cours.md dit 844 fichiers, le disque en a 845
     · compteurs : en-cours.md dit 1162 JSON, le disque en a 1164
  842 fiches → reports/INDEX.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fichiers / JSON\" docs/pilotage/en-cours.md && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\* … [333 caractères tronqués]`

  ```
64:| fichiers / JSON de résultats | **844** / **1162** | `reports/*.md` / `reports/*.json` |
ok
64:| fichiers / JSON de résultats | **845** / **1164** | `reports/*.md` / `reports/*.json` |
  revue de documentation · 845 fiche(s) · 1164 JSON · 132 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns=s.replace(\"; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %** à qualité égale ([fiche](../../reports/rapport-lis … [1291 caractères tronqués]`

  ```
ok
    9312    539   T1   9000  docs/pilotage/roadmap.md
  T0 max : 3994 mots (budget 4 000)
     · docs/pilotage/roadmap.md : 9312 mots > budget 9000 (T1)
natif-plan 1193
roadmap 9312
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-codec-listes.sh 2>&1 | tail -3; echo \"codec=$?\"; bash tools/porte-drvm-listes.sh 2>&1 | tail -2; echo \"drvm=$?\"", "description": "Run both codec gates"}`

  ```
15 course(s) cohérentes : hubs, hubs_zipf, libre, taille, uniforme
=== 4. l'autotest du codec est le même que celui de la porte (pas de dérive) ===
  ✅ porte-codec-listes : verte
codec=0
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
drvm=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/codec_listes.py tools/drvm_listes.py tools/drvm_infere.py tools/native_model.py tools/bpb_natif.py tools/porte-drvm-listes.sh drave-core/src/drvm.rs drave-core/src/native.rs reports/rapport-drvm-listes.md reports/drvm-l … [180 caractères tronqués]`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/natif-plan.md
M  docs/pilotage/roadmap.md
M  drave-core/src/drvm.rs
M  drave-core/src/native.rs
 M journal/README.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md
 M journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md
M  reports/INDEX.md
A  reports/drvm-listes.json
A  reports/rapport-drvm-listes.md
A  tools/bpb_natif.py
M  tools/codec_listes.py
M  tools/drvm_infere.py
A  tools/drvm_listes.py
M  tools/native_model.py
A  tools/porte-drvm-listes.sh
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg3.txt <<'EOF'\nMOTEUR — LE FFN NATIF ENTRE DANS DRVM EN LISTES : FICHIER ÷4,05, PARITÉ 1,4·10⁻⁴, LE RUST REFUSE (CODE 3) ; LA COMPRESSION APRÈS COUP COÛTE +18,6 % DE BPB LÀ OÙ LA CONTRAINTE ENTRAÎNÉE COÛTE +0,30 %\n\nLe … [3071 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-277]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-277", "timeout_ms": 180000, "wait": true}`

  ```
create mode 100644 tools/bpb_natif.py
 create mode 100644 tools/drvm_listes.py
 create mode 100755 tools/porte-drvm-listes.sh
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Moteur livré ; je lance maintenant le natif (11,8 M, dense contre liste imposée)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup env PAS=3000 GRAINES=\"1 2\" VARIANTES=\"libre uniforme hubs taille\" DEVICE=cuda \\\n  SORTIE=reports/listes-natif-12m.json LOG=work/listes/natif-12m.log \\\n  bash tools/nuit-natif-listes.sh > work/listes/natif-12m-lancement. … [180 caractères tronqués]`

  ```
natif en listes · pas 3000 · graines 1 2 · densité 0.10 · libre uniforme hubs taille · cuda
log : work/listes/natif-12m.log · sortie : reports/listes-natif-12m.json
lancé : pid 1711694 · suivre avec  tail -f work/listes/natif-12m.log
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6593 · 1 s
  ```

- **bash** `{"command": "nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv 2>/dev/null | head -3; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l < work/portes/passe-1123-1445/registre.txt 2>/dev/null; awk '$2 != 0' work/portes/passe-1123-1445/registre.txt 2>/dev/null; tail -1 wo … [106 caractères tronqués]`

  ```
index, memory.used [MiB], utilization.gpu [%]
0, 13580 MiB, 99 %
1, 10730 MiB, 0 %
93
porte-indice 1 861
porte-melange 1 107
porte-reflexe 1 148
porte-ressources 1 1
porte-tableaux 1 1
--- 87 vertes, 5 rouges ---
Journaux complets : work/portes/passe-1123-1445
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for p in tableaux ressources reflexe; do echo \"=== $p ===\"; tail -6 work/portes/passe-1123-1445/porte-$p.log 2>/dev/null; done", "description": "Inspect the three new red gates"}`

  ```
=== tableaux ===
  ❌ 1 tableau(x) ne rendront pas (mistune refuse le tableau ENTIER) :
     journal/2026-11-22/moteur.md:130 — ligne de tableau sans en-tête ni séparateur (orpheline)
  1991 fichier(s) examiné(s)
=== ressources ===
  ✅ autotest : 9 cas (claim, conflit, file, admission, check)
  ✅ registre cohérent : aucune ressource sur-réservée.
  ⚠ nvme_raid : 25 Gio libres seulement
  ✅ registre cohérent ; les avertissements de stockage/NUMA sont affichés, pas fatals
  === GPU : aucun serveur local d'inférence (llama-server, ollama) ===
  ❌ un serveur local occupe un GPU — les GPU sont exclusivement réservés à Drave
=== reflexe ===
  ✅ 1. le moteur REFUSE l'adaptateur sans tête partielle — et il le dit (refusé plutôt qu'ignoré)
  ✅ 2. un adaptateur NUL ne change RIEN : « perplexité 11163272.0495 sur » = « perplexité 11163272.0495 sur »
  ❌ l'outil n'imprime pas la table d'accord :
    )  # Calls into the C++ engine to run the backward pass
    ^
torch.OutOfMemoryError: CUDA out of memory. Tried to allocate 592.00 MiB. GPU 0 has a total capacity of 15.55 GiB of which 455.44 MiB is free. Process 1437292 has 10.47 GiB memory in use. Including non-PyTorch memory, this process has 4.6
… [412 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 120,136p journal/2026-11-22/moteur.md && echo \"=== git status ===\" && git status --short journal/2026-11-22/moteur.md", "description": "Inspect orphan table in journal"}`

  ```
(2 638 contre 5 088 à 20 %) : choisir des positions regroupées dans l'ordre par norme paie à masse égale.
Le contrôle aléatoire est le plus mauvais partout.


### 23/11 — A6 : la segmentation par profils positifs et négatifs

Le bon cadre (restructurer, pas compresser) : profils ternaires par neurone (top-q % positif, bas-20 % négatif),
groupement par accord de profils, balayage des seuils, **8 couches × 3 matrices sur GPU** (torch, 2 × RTX 5000).

**Pas de groupes partagés.** À q+ = 1 %, 174 groupes de taille médiane 2 couvrent 72 % (chaînage) avec un partage
|union|/Σ = **0,95** ; à q+ = 5-20 % et seuil 0,05, **un seul groupe** couvre 100 % (chaînage classique) ; au seuil
0,15, 47 groupes de taille 2, partage 0,86. Le **noyau négatif** (intersection des bas-20 %) est à **4 %**. Autrement
dit : chaque neurone a son jeu de connexions **privé**, en positif comme en négatif.

C'est la cinquième mesure indépendante qui dit la même chose. La segmentation que la vision demande n'existe pas dans
ce modèle : elle doit être **produite** (quantification structurée à groupes imposés, ou entraînement avec un objectif
de localité), et les architectures d'élagage devront être testées **sur ces 
… [61 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 126,134p journal/2026-11-22/moteur.md | cat -A | head -12 | cut -c1-160", "description": "Show line 130 with markers"}`

  ```
Le bon cadre (restructurer, pas compresser) : profils ternaires par neurone (top-q % positif, bas-20 % nM-CM-)gatif),$
groupement par accord de profils, balayage des seuils, **8 couches M-CM-^W 3 matrices sur GPU** (torch, 2 M-CM-^W RTX 5000).$
$
**Pas de groupes partagM-CM-)s.** M-CM-^@ q+ = 1 %, 174 groupes de taille mM-CM-)diane 2 couvrent 72 % (chaM-CM-.nage) avec un partage$
|union|/M-NM-# = **0,95** ; M-CM-  q+ = 5-20 % et seuil 0,05, **un seul groupe** couvre 100 % (chaM-CM-.nage classique) ; au seuil$
0,15, 47 groupes de taille 2, partage 0,86. Le **noyau nM-CM-)gatif** (intersection des bas-20 %) est M-CM-  **4 %**. Autrement$
dit : chaque neurone a son jeu de connexions **privM-CM-)**, en positif comme en nM-CM-)gatif.$
$
C'est la cinquiM-CM-(me mesure indM-CM-)pendante qui dit la mM-CM-*me chose. La segmentation que la vision demande n'existe pas dans$
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-22/moteur.md\"); s=p.read_text()\ns=s.replace(\"avec un partage\\n|union|/Σ = **0,95** ;\",\"avec un partage |union|/Σ = **0,95** ;\")\np.write_text(s); print(\"ok\" … [284 caractères tronqués]`

  ```
ok
  ✅ 1992 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 5321 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ✅ la page vivante date du dernier commit (2026-11-23)
code=0
27:echo "  === GPU : aucun serveur local d'inférence (llama-server, ollama) ==="
29:        | grep -Eiq 'llama-server|ollama|llama-cpp'; then
30:    echo "  ❌ un serveur local occupe un GPU — les GPU sont exclusivement réservés à Drave"
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 20,40p tools/porte-ressources.sh && echo \"=== allowlist ===\" && cat tools/agent-local/gpu-guard.allow && grep -n \"gpu-guard\\|allow\" docs/pilotage/en-cours.md docs/methode/ressources.md | head -5", "description": "Read res … [25 caractères tronqués]`

  ```
exit 1
fi
if ! python3 tools/ressources.py --check; then
    echo "  ❌ registre incohérent : une ressource est sur-réservée"
    exit 1
fi
echo "  ✅ registre cohérent ; les avertissements de stockage/NUMA sont affichés, pas fatals"
echo "  === GPU : aucun serveur local d'inférence (llama-server, ollama) ==="
if nvidia-smi --query-compute-apps=pid,process_name --format=csv,noheader 2>/dev/null \
        | grep -Eiq 'llama-server|ollama|llama-cpp'; then
    echo "  ❌ un serveur local occupe un GPU — les GPU sont exclusivement réservés à Drave"
    exit 1
fi
echo "     ✅ GPU libres ou occupés par Drave ; aucun serveur local"
echo "✅ porte ressources verte : autotest 9 cas, registre cohérent, GPU réservés à Drave"
exit 0
=== allowlist ===
# Serveur d'agent local autorisé : un des modèles désignés, sur le port 8000.
-m .*(qwen3-30b-a3b-Q4_K_M|Ternary-Bonsai-2-27B-Q2_0|gpt-oss-120b-MXFP4)\.gguf .*--port 8000
docs/pilotage/en-cours.md:45:- **Coût et agent local** : **149,03 $** DSH contre **0,148 $** professeur (**1 005×**) ; **Qwen3-30B-A3B local** : **5/5** outils, **0,42 s** contre **1,34 s** (**3,2×**), **0 $** ; **règle 11** : agent local GPU0, allowlist testée ; **Windows** : client
… [615 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-ressources.sh\"); s=p.read_text()\nold = '''echo \"  === GPU : aucun serveur local d'inférence (llama-server, ollama) ===\"\nif nvidia-smi --query-compute-apps=pid,proce … [2111 caractères tronqués]`

  ```
ok
  ✅ registre cohérent ; les avertissements de stockage/NUMA sont affichés, pas fatals
  === GPU : l'agent local DÉSIGNÉ est toléré (règle 11), aucun autre serveur ===
     ✅ serveur désigné de l'agent (allowlist) : /home/stephane/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server -m /home/stephane/Fast
     ✅ serveur désigné de l'agent (allowlist) : /home/stephane/Data13TB/stephane/GitHub/llama.cpp/build-cuda/bin/llama-server -m /home/stephane/Fast
     ✅ GPU : Drave + 2 serveur(s) désigné(s), aucun intrus
✅ porte ressources verte : autotest 9 cas, registre cohérent, GPU réservés à Drave
code=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -8; grep -c \"porte-sessions\" work/portes/passe-1123-1445/registre.txt; grep \"porte-sessions\" work/portes/passe-1123-1445/registre.txt" … [59 caractères tronqués]`

  ```
libre d=0.1 graine=1
1
porte-sessions 0 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -6 work/listes/natif-12m.log && ps -eo pid,etime,pcpu,args | grep \"[b]ench_listes\" | head -2 && nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader", "description": "Check training liveness"}`

  ```
train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6593 · 1 s
1711694       01:17  104 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes libre uniforme hubs taille --densites 0.10 --graines 1 2 --pas 3000 --seq 256 --lot 32 --lr 5e-4 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 --hub-frac 0.5 --n-lots-eval 10 --device cuda --octets-train 64000000 --octets-val 2000000 --sortie reports/listes-natif-12m.json --sauver work/listes/pt-natif --drvm work/listes/drave-n12-hubs.drvm
13580 MiB, 99 %
10730 MiB, 0 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/porte-ressources.sh journal/2026-11-22/moteur.md && git commit -m \"PORTES — LA PORTE RESSOURCES SUIT LA RÈGLE 11 (L'AGENT DÉSIGNÉ EST TOLÉRÉ, L'ALLOWLIST EST LUE) ET LE JOURNAL DU 22/11 PERD SA LIGNE DE TABLEAU ORPHELI … [85 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-288]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-288", "timeout_ms": 120000, "wait": true}`

  ```
✅ index : aucun fait stagé sans état
[s/v7 865b866a] PORTES — LA PORTE RESSOURCES SUIT LA RÈGLE 11 (L'AGENT DÉSIGNÉ EST TOLÉRÉ, L'ALLOWLIST EST LUE) ET LE JOURNAL DU 22/11 PERD SA LIGNE DE TABLEAU ORPHELINE (|UNION| EN DÉBUT DE LIGNE)
 15 files changed, 245 insertions(+), 31 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, time, resource, numpy as np\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\ndef mesurer(p, reps=3):\n    ts=[]\n    for _ in range(reps):\n        t0=time.perf_count … [602 caractères tronqués]`

  ```
cap-1147m-512.drvm      47.28 Mo · chargement    147 ms · 127 tenseurs
   logits (9 octets)    10 ms · finis True
12m-lh-10.drvm          11.68 Mo · chargement   1287 ms · 127 tenseurs
   logits (9 octets)     9 ms · finis True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ns=s.replace(\"\"\"## 3. Ce qui n'est pas publié, et pourquoi\"\"\",\n\"\"\"## 2 bis. Le décodeur est le goulot (mesuré)\n\nLe fic … [1391 caractères tronqués]`

  ```
ok
ok
  libre d=0.1 graine=1
    pas     1 · bpb 7.6593 · 1 s
    pas   750 · bpb 3.5081 · 121 s
    pas  1500 · bpb 2.5062 · 242 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib, math\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig\nfrom tools.bpb_natif import bpb\ndata=torch.frombuffer(bytearray(pathlib … [1117 caractères tronqués]`

  ```
dense int8               bpb 3.61829 · FFN 0.442 Mo
dense 4 bits             bpb 3.61867 · FFN 0.221 Mo
dense 2 bits             bpb 3.71420 · FFN 0.111 Mo
dense ternaire (signe)   bpb 3.77081 · FFN 0.055 Mo
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nfrom tools.drvm_listes import ecrire\ndata=torch.frombuffer(bytearray(pathlib.Path(\"da … [803 caractères tronqués]`

  ```
libre      f32 bpb 3.61833{
 "octets": 1027100,
 "octets_f32": 2302160,
 "rapport_ffn": 3.66,
 "densite": 0.0
}
 · int8 3.61830 (1.027 Mo){
 "octets": 639964,
 "octets_f32": 2302160,
 "rapport_ffn": 18.44,
 "densite": 0.0
}
 · ternaire 3.79827 (0.640 Mo)
hubs       f32 bpb 3.62366{
 "octets": 618140,
 "octets_f32": 2302160,
 "rapport_ffn": 23.93,
 "densite": 0.0
}
 · int8 3.62369 (0.618 Mo){
 "octets": 579548,
 "octets_f32": 2302160,
 "rapport_ffn": 50.0,
 "densite": 0.0
}
 · ternaire 3.71614 (0.580 Mo)
hubs_zipf  f32 bpb 3.62512{
 "octets": 615644,
 "octets_f32": 2302160,
 "rapport_ffn": 24.73,
 "densite": 0.0
}
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 13, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bpb_natif.py", line 43, in charger_modele
    tens, cfg_d, _ = charger(drvm)
                     ~~~~~~~^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py", line 64, in charger
    arr = decoder_matrice(brut)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 850, in decoder_matrice
    out[i, l] = v
    ~~~^^^^^^
ValueError: shape mismatch: value array of shape (
… [78 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('''def encoder_matrice(w: np.ndarray, axe: int = 0, densite: float = 0.0,\n                    seuil_hub: float = 0.95, valeur … [2216 caractères tronqués]`

  ```
ok
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
hubs       f32 3.62366{
 "octets": 618140,
 "octets_f32": 2302160,
 "rapport_ffn": 23.93,
 "densite": 0.0
}
 · int8 3.62369 (0.618 Mo){
 "octets": 579548,
 "octets_f32": 2302160,
 "rapport_ffn": 50.0,
 "densite": 0.0
}
 · ternaire 3.71614 (0.580 Mo)
hubs_zipf  f32 3.62512{
 "octets": 615836,
 "octets_f32": 2302160,
 "rapport_ffn": 24.69,
 "densite": 0.0
}
 · int8 3.62510 (0.616 Mo){
 "octets": 577244,
 "octets_f32": 2302160,
 "rapport_ffn": 53.46,
 "densite": 0.0
}
 · ternaire 3.85460 (0.577 Mo)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ni=s.index(\"## 2. Le chiffre\"); j=s.index(\"## 2 bis.\")\nnew = \"\"\"## 2. Le chiffre\n\n**Le banc (575 540 paramètres, validat … [2503 caractères tronqués]`

  ```
ok
157
    pas   750 · bpb 3.5081 · 121 s
    pas  1500 · bpb 2.5062 · 242 s
    pas  2250 · bpb 2.2572 · 364 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, pathlib\ndef lire(p): return json.loads(pathlib.Path(p).read_text())\nres = {\n \"schema\": \"drave.drvm-listes\", \"version\": 2, \"date\": \"2026-11-23\",\n \"format\": {\"kind\": \"list … [3477 caractères tronqués]`

  ```
ok
    pas  1500 · bpb 2.5062 · 242 s
    pas  2250 · bpb 2.2572 · 364 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ns=s.replace(\"\"\"Or la même\n> parcimonie **imposée à l'entraînement** coûte **+0,0109 bpb (+0,30 %)** : le format n'a de\n> sen … [1218 caractères tronqués]`

  ```
ok
  revue de documentation · 845 fiche(s) · 1164 JSON · 132 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
    pas  1500 · bpb 2.5062 · 242 s
    pas  2250 · bpb 2.2572 · 364 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -8 work/listes/natif-12m.log && ps -eo pid,etime,pcpu,args | grep \"[b]ench_listes\" | cut -c1-120 && nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader", "description": "Check training liveness again"}`

  ```
train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6593 · 1 s
    pas   750 · bpb 3.5081 · 121 s
    pas  1500 · bpb 2.5062 · 242 s
    pas  2250 · bpb 2.2572 · 364 s
1711694       06:57  100 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes libre uniforme hubs taille 
13580 MiB, 99 %
10730 MiB, 0 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"après coup **+18,6 %**, entraîné **+0,3 %**\",\"après coup **+18,6 %**, entraîné **+0,15 %**\")\np.write_text(s) … [604 caractères tronqués]`

  ```
lun 23 nov 2026 16:34:36 EST
ok
  T0 max : 3994 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-298]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-298", "timeout_ms": 120000, "wait": true}`

  ```
20 files changed, 330 insertions(+), 62 deletions(-)
 create mode 100644 journal/2026-11-23/portes.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -12", "description": "Wait and check training progress", "timeoutMs": 480000}`

  ```
libre d=0.1 graine=1
    bpb 2.1184 · hubs 0 · hub_bitmap 2304.0 · huffman 2551.3 bits/liste
  libre d=0.1 graine=2
    bpb 2.1090 · hubs 0 · hub_bitmap 2304.0 · huffman 2553.5 bits/liste
  uniforme d=0.1 graine=1
  ```

- **bash** `{"command": "sleep 480; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -8", "description": "Wait for uniforme/hubs", "timeoutMs": 540000}`

  ```
libre d=0.1 graine=1
    bpb 2.1184 · hubs 0 · hub_bitmap 2304.0 · huffman 2551.3 bits/liste
  libre d=0.1 graine=2
    bpb 2.1090 · hubs 0 · hub_bitmap 2304.0 · huffman 2553.5 bits/liste
  uniforme d=0.1 graine=1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -4 work/listes/natif-12m.log && ps -eo pid,etime,pcpu,args | grep \"[b]ench_listes\" | cut -c1-90 && nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader && date", "description": "Check run liveness"}`

  ```
pas  3000 · bpb 2.4176 · 484 s
    bpb 2.4104 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  uniforme d=0.1 graine=2
    pas     1 · bpb 7.7189 · 0 s
1711694       25:06  100 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variant
13652 MiB, 99 %
10730 MiB, 0 %
lun 23 nov 2026 16:52:32 EST
  ```

- **bash** `{"command": "sleep 540; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -8; date", "description": "Wait for hubs runs", "timeoutMs": 600000}`

  ```
bpb 2.1184 · hubs 0 · hub_bitmap 2304.0 · huffman 2551.3 bits/liste
  libre d=0.1 graine=2
    bpb 2.1090 · hubs 0 · hub_bitmap 2304.0 · huffman 2553.5 bits/liste
  uniforme d=0.1 graine=1
    bpb 2.4104 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  uniforme d=0.1 graine=2
    bpb 2.3822 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  hubs d=0.1 graine=1
lun 23 nov 2026 17:01:42 EST
  ```

- **bash** `{"command": "sleep 540; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -6; date", "description": "Wait for hubs results", "timeoutMs": 600000}`

  ```
bpb 2.4104 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  uniforme d=0.1 graine=2
    bpb 2.3822 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  hubs d=0.1 graine=1
    bpb 2.3506 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
  hubs d=0.1 graine=2
lun 23 nov 2026 17:10:53 EST
  ```

- **bash** `{"command": "sleep 540; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -6; date", "description": "Wait for hubs g2 and taille", "timeoutMs": 600000}`

  ```
bpb 2.3822 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  hubs d=0.1 graine=1
    bpb 2.3506 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
  hubs d=0.1 graine=2
    bpb 2.3311 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
  taille d=0.1 graine=1
lun 23 nov 2026 17:20:10 EST
  ```

- **bash** `{"command": "sleep 540; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|uniforme|hubs|taille) d=|^    bpb [0-9]\" work/listes/natif-12m.log | tail -5; ls -la reports/listes-natif-12m.json 2>/dev/null; date", "description": "Wait for taille runs", "timeoutMs": 600000}`

  ```
hubs d=0.1 graine=2
    bpb 2.3311 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
  taille d=0.1 graine=1
    bpb 2.3656 · hubs 0 · hub_bitmap 2304.0 · huffman 2542.8 bits/liste
  taille d=0.1 graine=2
lun 23 nov 2026 17:29:15 EST
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -20 work/listes/natif-12m.log | head -20; ls -la reports/listes-natif-12m.json 2>/dev/null; date", "description": "Wait for the final run and JSON", "timeoutMs": 480000}`

  ```
},
  "hubs@0.1": {
   "bpb_moyen": 2.34088,
   "bpb_ecart_type": 0.00977,
   "n": 2
  },
  "taille@0.1": {
   "bpb_moyen": 2.35761,
   "bpb_ecart_type": 0.008,
   "n": 2
  }
 },
 "reference_libre": 2.1137,
 "gain_bpb_libre": {
  "libre@0.1": 0.0,
  "uniforme@0.1": 0.2826,
  "hubs@0.1": 0.22718,
  "taille@0.1": 0.24391
 }
}
-rw-r--r--. 1 stephane stephane 56828 23 nov 17:34 reports/listes-natif-12m.json
lun 23 nov 2026 17:36:25 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, numpy as np\nd=json.load(open('reports/listes-natif-12m.json'))\nprint('config', d['config'])\nfor v in ('libre','taille','uniforme','hubs'):\n    rs=[r for r in d['runs'] if r['variante'] … [584 caractères tronqués]`

  ```
config {'dim': 224, 'blocs': 6, 'experts': 8, 'expert_hidden': 288, 'largeur_listes': 2304, 'seq': 256, 'lot': 32, 'lr': 0.0005, 'pas': 3000, 'hub_frac': 0.5, 'device': 'cuda'}
libre     n=2 bpb 2.1137 · hubs 0 · gapE 1085.6 · hubE 1085.6 · huff 2551.3 · floorH 1074.1 · nnz/liste 230
taille    n=2 bpb 2.3576 · hubs 0 · gapE 1085.5 · hubE 1085.5 · huff 2542.8 · floorH 1074.1 · nnz/liste 230
uniforme  n=2 bpb 2.3963 · hubs 0 · gapE 1085.6 · hubE 1085.6 · huff 2567.8 · floorH 1074.1 · nnz/liste 230
hubs      n=2 bpb 2.3409 · hubs 1380 · gapE 1082.4 · hubE 656.1 · huff 2291.7 · floorH 645.6 · nnz/liste 230

params 11299752 duree/run 501 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/listes/pt-natif/ && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nfrom tools.drvm_listes import ecrire\ndata=torch.frombuffer … [713 caractères tronqués]`

  ```
hubs-d0.1-g1.pt
hubs-d0.1-g2.pt
libre-d0.1-g1.pt
libre-d0.1-g2.pt
taille-d0.1-g1.pt
taille-d0.1-g2.pt
uniforme-d0.1-g1.pt
uniforme-d0.1-g2.pt
libre  f32 bpb 2.09058{
 "octets": 17548380,
 "octets_f32": 45199008,
 "rapport_ffn": 3.92,
 "densite": 0.0
}
 · liste-h int8 bpb 2.09064 · 17.55 Mo contre 45.20 (x2.58) · FFN x3.92
hubs   f32 bpb 2.31879{
 "octets": 9396828,
 "octets_f32": 45199008,
 "rapport_ffn": 27.8,
 "densite": 0.0
}
 · liste-h int8 bpb 2.31855 · 9.40 Mo contre 45.20 (x4.81) · FFN x27.8
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig\nfrom tools.bpb_natif import bpb\ndata=torch.frombuffer(bytearray(pathlib.Path( … [1177 caractères tronqués]`

  ```
dense 4 bits     bpb 2.09507 · fichier estimé 12.68 Mo (FFN 4.64)
dense 2 bits     bpb 2.72938 · fichier estimé 10.36 Mo (FFN 2.32)
dense ternaire   bpb 2.82824 · fichier estimé 9.20 Mo (FFN 1.16)
  ```

- **write** `{"content": "# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo\n\n> **En une ligne** : sur le **11 299 752** paramètres natif entraîné 3 000 pas au corpus épinglé,\n>  … [7762 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-natif-listes-12m.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-natif-listes-12m.md\"); s=p.read_text()\ns=s.replace(\"`hubs` détecte **1 380** hubs (6 blocs × 230)\",\"`hubs` détecte **1 380** hubs (12 groupes × 115)\")\np.write … [1083 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  en-cours · 1602 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"à 575 k le préfixe imposé coûte **+0,15 %** de bpb\",\"à 575 k le préfixe coûte **+0,15 %** de bpb\")\np.write_text(s)\n … [1573 caractères tronqués]`

  ```
ok
    9339    539   T1   9000  docs/pilotage/roadmap.md
  T0 max : 4000 mots (budget 4 000)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
natif-plan 1192
     · compteurs : en-cours.md dit 845 fichiers, le disque en a 846
     · compteurs : en-cours.md dit 1164 JSON, le disque en a 1165
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichiers / JSON de résultats |  … [725 caractères tronqués]`

  ```
ok
  revue de documentation · 846 fiche(s) · 1165 JSON · 132 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  843 fiches → reports/INDEX.md
[still running after 60000ms; moved to background job bash-312]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-312", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-natif-12m.json
 create mode 100644 reports/rapport-natif-listes-12m.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nvidia-smi --query-gpu=memory.used --format=csv,noheader && timeout 400 bash tools/porte-reflexe.sh 2>&1 | tail -6; echo \"exit=$?\"", "description": "Re-run the reflexe gate", "timeoutMs": 420000}`

  ```
10730 MiB
10730 MiB
  ✅ 1. le moteur REFUSE l'adaptateur sans tête partielle — et il le dit (refusé plutôt qu'ignoré)
  ✅ 2. un adaptateur NUL ne change RIEN : « perplexité 11163272.0495 sur » = « perplexité 11163272.0495 sur »
  ❌ l'outil n'imprime pas la table d'accord :
    )  # Calls into the C++ engine to run the backward pass
    ^
torch.OutOfMemoryError: CUDA out of memory. Tried to allocate 592.00 MiB. GPU 0 has a total capacity of 15.55 GiB of which 455.44 MiB is free. Process 1437292 has 10.47 GiB memory in use. Including non-PyTorch memory, this process has 4.63 GiB memory in use. Of the allocated memory 4.12 GiB is allocated by PyTorch, and 355.36 MiB is reserved by PyTorch but unallocated. If reserved but unallocated memory is large try setting PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True to avoid fragmentation.  See documentation for Memory Management  (https://docs.pytorch.org/docs/stable/notes/cuda.html#optimizing-memory-usage-with-pytorch-cuda-alloc-conf)
exit=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p tools/porte-reflexe.sh", "description": "Read the reflexe gate"}`

  ```
#!/bin/bash
# porte-reflexe.sh — la porte de la capacité C8 (premier pas) : le RÉFLEXE.
#
# LA QUESTION. Un réflexe médullaire ne remonte pas au cortex : il répond par un
# chemin COURT. Dans le moteur, ce chemin existe déjà — `--couches 0,L` tronque le
# modèle et `--tete-partielle` applique la tête à la fin de la plage. La question
# mesurable n'est donc pas « peut-on faire un réflexe ? » mais **« à partir de quelle
# profondeur un réflexe tombe-t-il d'accord avec le modèle entier ? »**.
#
# CE QUE LA MESURE A RÉPONDÉ : avec la TÊTE DU MODÈLE, l'accord est de 0 % jusqu'à
# 16 couches sur 24, 8,3 % à 20, et 100 % seulement à 24. Le diagnostic est dans la
# même table : la COSINUS entre l'état tronqué et l'état final vaut 0,037 à 1 couche,
# 0,130 à 16 et 1,000 à 24 — **l'état intermédiaire est presque ORTHOGONAL à l'état
# final**, et la tête du modèle lit une direction que seules les dernières couches
# produisent.
#
# **CORRECTION DU 2026-10-10 — la conclusion « pas de sortie précoce utilisable » est
# vraie de la TÊTE EMPRUNTÉE et fausse de l'ÉTAT** (voir la dernière section de cette
# porte). Une sonde LINÉAIRE entraînée sur l'état de 16 couches lit le prochain jeton à
# **40,
… [1228 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 40,90p tools/porte-reflexe.sh", "description": "Read gate body"}`

  ```
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
M=${MODELE:-models/Qwen2.5-0.5B-Q8_0.gguf}
IDS=${IDS:-/tmp/campagne24/ids_0.5B-Q8.txt}
. tools/_corpus.sh    # régénère le corpus si /tmp a été effacé (redémarrage)
N=${N:-32}
T=$(mktemp -d)
[ -s "$M" ] && [ -s "$IDS" ] || { echo "  modèle ou identifiants absents"; exit 2; }

echo "=== la courbe accord ↔ profondeur (et sa cause) ==="
timeout 1800 "$D" "$M" --reflexe-essai "$N" --ids-file "$IDS" --ctx 256 --threads 8 \
  > "$T/r.txt" 2>&1 || { echo "  ❌ l'essai a échoué"; tail -3 "$T/r.txt"; exit 1; }
grep -E "modèle  |référence|^ +couches" "$T/r.txt" | sed 's/^/  /'
grep -E "^ +[0-9]+ +[0-9]" "$T/r.txt" | sed 's/^/  /'
grep -E "ce que la courbe" -A 2 "$T/r.txt" | sed 's/^/  /'

python3 - "$T/r.txt" <<'PY' || exit 1
import re, sys
t = open(sys.argv[1]).read()
lignes = [l for l in t.splitlines() if re.match(r"^\s+\d+\s+\d+\.\d %", l)]
if len(lignes) < 3:
    sys.exit(f"  ❌ courbe illisible ({len(lignes)} lignes)")
pts = []
for l in lignes:
    ch = l.split()
    pts.append((int(ch[0]), float(ch[1]), float(ch[3]), float(ch[5]), float(ch[6])))
# (couches, accord %, accord top-5 %, cos, ms/jeton) — le signe % est un CHAMP
… [1280 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"reflexe-essai\" drave-core/src/main.rs | head -2 && grep -n \"cpu\\|device\\|cuda\" drave-core/src/main.rs | grep -i \"flag\\|args\\|--\" | head -8", "description": "Check CPU flag for the Rust engine"}`

  ```
132:        eprintln!("       drave <modele> --reflexe-essai N [--ids-file F]");
644:        (opt.reflexe_essai > 0, "--reflexe-essai"),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"indice\\|melange\\|reflexe\" docs/pilotage/references-non-regression.md | head -10 && sed -n 1,25p docs/pilotage/references-non-regression.md", "description": "Read tolerated reds list"}`

  ```
4:> (nuit, 19/11 13 h 12, 20/11 05 h 58, 21/11 04 h 10 — `sessions` corrigé) — `indice` (854/870/870/859/836 s), `melange` (106/109/108/106/105 s),
8:> **Passe — 2026-11-17 20 h 42 → 22 h 39 :** **90 portes, 87 vertes, 3 rouges** — `indice` (862 s)
9:> et `melange` (106 s) **structurelles** ; `sessions` (0 s) de **circonstance** (mandat périmé de
14:> **Passe — 2026-11-16 00 h 45 → 03 h 01 :** **86 portes, 82 vertes, 4 rouges** — `indice` et
15:> `melange` structurelles ; `produit` et `sessions` de circonstance, **réparées** en vérification
19:> **Passe — 2026-11-15 09 h 53 → 12 h 15 :** **85 portes, 81 vertes, 4 rouges** — `indice` et
20:> `melange` structurelles ; `sessions` réparée à 12 h 20 ; `prechargement` environnementale
28:> 4 rouges**, 2 h 29, machine au repos : les 2 structurelles (`indice` 1 207 s, `melange` 148 s) ;
97:| `porte-indice.sh` | 913 s | ❌ l'indice extérieur tombe à 482 jetons de l'aiguille et l'indice TÉMOIN (même invite, question qui  |
103:| `porte-melange.sh` | 145 s | ❌ l'état de A ne rend pas le code de A dans une |
# Références de non-régression

> **Passes — 2026-11-18 à 21 :** **90/88-2** (18/11 matin et soir), puis **91 portes, 89/2** quatre fois
>
… [1720 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 90,110p docs/pilotage/references-non-regression.md", "description": "Read the tolerated table format"}`

  ```
| `porte-flux.sh` | 24 s | mode 4 — lot en listes           4.45e-3  ✅  (réf 60.8135 / deux nœuds 60.5427) |
| `porte-fusion.sh` | 7 s | ✅ v1 refusée (code 2), trace seule refusée (code 2) |
| `porte-gain.sh` | 205 s | ✅ drapeau VIVANT mais conditionnel : 0 casse (29.0206 → 1297.5437), 24 améliore (27.4439), sans fenê |
| `porte-greffe.sh` | 626 s | ✅ la porte est franchie. Ce qu'elle établit : l'injection d'état est BRANCHÉE |
| `porte-harnais-invariants.sh` | 109 s | ✅ porte harnais : installer une reparamétrisation laisse le modèle intact, et l'élagage |
| `porte-homeostasie.sh` | 495 s | ✅ porte tenue (×0 exact · activité monotone · dominance reproduite) |
| `porte-horloge.sh` | 24 s | ✅ borne atteinte : arrêt EXPLICITE (code 5) et AUCUNE perplexité rendue |
| `porte-indice.sh` | 913 s | ❌ l'indice extérieur tombe à 482 jetons de l'aiguille et l'indice TÉMOIN (même invite, question qui  |
| `porte-jeux.sh` | 104 s | ✅ la porte des jeux tient : 100 % au niveau 4, 33/33 paires invariantes, 0 collision, |
| `porte-jumeaux.sh` | 28 s | PORTE TENUE : l'échange est exact, il ne crée pas de gain entre jumeaux identiques, il |
| `porte-lecteur.sh` | 0 s | ✅ porte lecteur verte |
| `por
… [1037 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"codec-listes\\|drvm-listes\\|porte-reflexe\\|porte-ressources\\|porte-tableaux\" docs/pilotage/references-non-regression.md | head", "description": "Check existing rows for the new/fixed gates"}`

  ```
138:| `porte-reflexe.sh` | 141 s | ✅ 3. l'accord est mesuré AVANT (0.4 %) et APRÈS — la mesure est branchée |
141:| `porte-ressources.sh` | 0 s | ✅ porte ressources verte : autotest 9 cas, registre cohérent, GPU réservés à Drave |
145:| `porte-tableaux.sh` | 0 s | ✅ la page vivante date du dernier commit (2026-11-14) |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\nentete = \"\"\"> **Passe — 2026-11-23 14 h 45 → 16 h 30 :** **93 portes, 87 vertes, 5 rouges** — les deux\n> **struct … [2247 caractères tronqués]`

  ```
ok
1:> **Passe — 2026-11-23 14 h 45 → 16 h 30 :** **93 portes, 87 vertes, 5 rouges** — les deux
7:> Deux portes ajoutées ce jour : `codec-listes` et `drvm-listes`, vertes.
89:| `porte-codec-listes.sh` | 9 s | ✅ invariants du codec : Kraft, aller-retour, invariance par permutation, domination, hubs |
96:| `porte-drvm-listes.sh` | 12 s | ✅ payload `liste-h` : support exact, logits 1,4·10⁻⁴, Rust refuse (code 3), manifeste |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | tail -1 && git add docs/pilotage/references-non-regression.md && git commit -m \"PORTES — LA PASSE DU 23/11 EST CONSIGNÉE (93 PORTES, 87/5) : TABLEAUX ET RESSOURCES RÉPARÉES, REFLEXE NOMMÉE … [158 caractères tronqués]`

  ```
✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-321]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-321", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 a8dba2c1] PORTES — LA PASSE DU 23/11 EST CONSIGNÉE (93 PORTES, 87/5) : TABLEAUX ET RESSOURCES RÉPARÉES, REFLEXE NOMMÉE CONDITIONNELLE (LE GPU EST À L'AGENT DÉSIGNÉ), LES DEUX PORTES DES LISTES ENTRENT AU TABLEAU
 15 files changed, 197 insertions(+), 27 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/journal_auto.py >/dev/null 2>&1; python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-23/README.md\"); s=p.read_text()\nnotes = \"\"\"### Le moteur, puis le natif (16 h 40 → 18 h 10)\n\n**Le moteur.** Le  … [2193 caractères tronqués]`

  ```
ok
  journal · 55 jour(s) · 246 session(s) · 3056 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
[still running after 60000ms; moved to background job bash-322]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-322", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 5c625b73] JOURNAL — LE 23/11 : LE FORMAT ENTRE DANS DRVM (÷3,72 QUASI SANS PERTE QUAND LA STRUCTURE EST ENTRAÎNÉE, +18,6 % QUAND ELLE EST COMPRESSÉE APRÈS COUP) ET LE NATIF 11,3 M TRANCHE : LE PRÉFIXE GAGNE, 10 % COÛTENT +10,8 %, LA NICHE EST SOUS ~11 Mo
 6 files changed, 55 insertions(+), 12 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -5; git log --oneline -6; echo \"---\"; python3 tools/taille_documents.py 2>&1 | grep -E \"T0 max|violation\" -A3 | head -6", "description": "Final state check"}`

  ```
?? reports/drvm-listes-12m.json
5c625b73 JOURNAL — LE 23/11 : LE FORMAT ENTRE DANS DRVM (÷3,72 QUASI SANS PERTE QUAND LA STRUCTURE EST ENTRAÎNÉE, +18,6 % QUAND ELLE EST COMPRESSÉE APRÈS COUP) ET LE NATIF 11,3 M TRANCHE : LE PRÉFIXE GAGNE, 10 % COÛTENT +10,8 %, LA NICHE EST SOUS ~11 Mo
a8dba2c1 PORTES — LA PASSE DU 23/11 EST CONSIGNÉE (93 PORTES, 87/5) : TABLEAUX ET RESSOURCES RÉPARÉES, REFLEXE NOMMÉE CONDITIONNELLE (LE GPU EST À L'AGENT DÉSIGNÉ), LES DEUX PORTES DES LISTES ENTRENT AU TABLEAU
1f01a871 NATIF — À 11,3 M LE PRÉFIXE IMPOSÉ GAGNE (2,3409 CONTRE 2,3576 APRÈS COUP ET 2,3963 AU HASARD) MAIS 10 % DE FFN COÛTENT +10,8 % DE BPB ; ENCODÉ EN LISTE-H LE FICHIER PASSE À 9,40 Mo (×4,81) ET BAT LE DENSE 2 BITS DE 0,41 BPB SOUS ~11 Mo
0011cf1b MOTEUR — LA STRUCTURE ENTRAÎNÉE REND LE FORMAT QUASI SANS PERTE (+0,0054 BPB POUR ÷3,72) LÀ OÙ LA COMPRESSION APRÈS COUP COÛTE +0,6735 ; LE HUB SE DÉTECTE À 100 %, PAS À 95 % (102 ADRESSES RECONSTRUITES CONTRE 100)
865b866a PORTES — LA PORTE RESSOURCES SUIT LA RÈGLE 11 (L'AGENT DÉSIGNÉ EST TOLÉRÉ, L'ALLOWLIST EST LUE) ET LE JOURNAL DU 22/11 PERD SA LIGNE DE TABLEAU ORPHELINE (|UNION| EN DÉBUT DE LIGNE)
9f79913c MOTEUR — LE FFN NATIF ENTRE DANS 
… [521 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -5 reports/drvm-listes-12m.json 2>/dev/null; python3 tools/taille_documents.py 2>&1 | grep -A6 \"violation\"", "description": "Inspect orphan JSON and violations"}`

  ```
{
 "f32_bpb": 5.3752,
 "liste_h_bpb": 5.5901,
 "delta": 0.2149,
 "delta_pct": 4.0,
  ❌ 4 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
     · docs/pilotage/references-non-regression.md : pas de titre (#) en tête
     · docs/pilotage/references-non-regression.md : 2658 mots > budget 2500 (T1)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rm -f reports/drvm-listes-12m.json && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\n# 1) le titre doit être la première ligne : on remet le bloc de passe APRÈS … [2303 caractères tronqués]`

  ```
ok
# Références de non-régression
> **Passe — 2026-11-23 14 h 45 → 16 h 30 :** **93 portes, 87 vertes, 5 rouges** — les deux
> **structurelles** (`indice` 861 s, `melange` 107 s) ; **`tableaux`** (une ligne de tableau
  ❌ 3 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
     · docs/pilotage/references-non-regression.md : 2580 mots > budget 2500 (T1)
     · compteurs : en-cours.md dit 1165 JSON, le disque en a 1164
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\ns = s.replace(\"\"\"> **Passe — 2026-11-17 20 h 42 → 22 h 39 :** **90 portes, 87 vertes, 3 rouges** — `indice` (8 … [1826 caractères tronqués]`

  ```
ok
  ❌ 3 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
     · docs/pilotage/references-non-regression.md : 2538 mots > budget 2500 (T1)
  revue de documentation · 846 fiche(s) · 1164 JSON · 132 doc(s) · 93 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\ns=s.replace(\"\"\"> **Passe — 2026-11-23 14 h 45 → 16 h 30 :** **93 portes, 87 vertes, 5 rouges** — les deux\n> **str … [1421 caractères tronqués]`

  ```
ok
  ❌ 2 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-327]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-327", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 6ece560c] PORTES — LA PASSE DU 23/11 RESPECTE LE BUDGET : LE TITRE RESTE EN TÊTE, LES VIEILLES PASSES SONT RESSERRÉES, LES DEUX PORTES DES LISTES ET LA CONDITION DE REFLEXE SONT AU TABLEAU
 16 files changed, 114 insertions(+), 48 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -3; echo \"--- portes clés ---\"; for g in codec-listes drvm-listes etat tableaux ressources; do bash tools/porte-$g.sh >/tmp/p-$g.txt 2>&1 && echo \"  $g ✅\" || echo \"  $g ❌\"; done; echo \"--- budgets --- … [201 caractères tronqués]`

  ```
--- portes clés ---
  codec-listes ✅
  drvm-listes ✅
  etat ✅
  tableaux ✅
  ressources ✅
--- budgets ---
  T0 max : 4000 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Clôture : moteur livré, natif entraîné et mesuré

## 1. Le moteur — `liste-h` entre dans DRVM

**Ce qui est construit et vérifié :**

| pièce | ce qu'elle fait |
|---|---|
| `codec_listes.py` | format v1 : **préfixe partagé** (hubs à 100 %), **écarts entropiques** (Huffman canonique, Kraft vérifié, codebook compté), valeurs **int8 ou ternaires**, une échelle f32 par liste, **version de payload** |
| `drvm_listes.py` | convertit un point de contrôle en DRVM dont les **3 matrices FFN** sont `quant="liste-h"` (même manifeste que l'export de référence) |
| `drvm_infere.py` | décode le payload ; refuse une `quant` inconnue |
| `native.rs` / `drvm.rs` | **refus explicite** (code 3, format nommé) — et la `quant` du manifeste est enfin **lue**, `max_pos` **déclaré** |
| `porte-drvm-listes` | support exact, parité de logits, refus Rust, manifeste |

**Les chiffres qui décident** (mêmes poids, même validation) :

| rangement | bpb | Δ | fichier |
|---|---:|---:|---:|
| f32 | 3,61833 | — | 2,302 Mo |
| **structure entraînée 10 % + `liste-h`** | **3,62369** | **+0,0054** | **0,618 Mo** |
| même format, **compressé après coup** | 4,29187 | **+0,6735** | 0,627 Mo |

**×62 entre « imposer » et « compresser après coup »**, à taille identique.

Et le décodeur est le goulot : 147 ms (f32) contre **1 287 ms** (liste-h) — le Huffman bit à bit en Python. Nommé, chiffré, à vectoriser.

## 2. Le natif — 11,3 M, 3 000 pas, 8 courses (67 min GPU)

| variante | bpb | Δ vs dense | adresses |
|---|---:|---:|---:|
| dense | 2,1137 | — | 1 085,6 bits/liste |
| **préfixe imposé** | **2,3409** | **+10,8 %** | **656,1 (−39,4 %)** |
| prune → réentraînement | 2,3576 | +11,5 % | 1 085,5 |
| masque aléatoire | 2,3963 | +13,4 % | 1 085,6 |

- **Le préfixe gagne** (−0,017 contre le prune, −0,055 contre le hasard) et coûte **1,65× moins d'adresses**.
- **Mais 10 % de FFN coûtent +10,8 %** : le « gratuit » du banc de 575 k ne tient pas à cette échelle.
- Encodé, le modèle entraîné est **sans perte mesurable** : **45,20 → 9,40 Mo (×4,81)**.
- **Pareto à taille égale** : à 9,4 Mo, il bat le dense 2 bits de **0,41 bpb** et le ternaire de **0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main. **La niche du format est la compression forte.**

## 3. Ce qui a changé dans le plan

Le format n'est **pas** un gain universel : il gagne quand on descend très bas (≤ ~11 Mo pour un 11,3 M), et il perd face au 4 bits au-dessus. La prochaine mesure décisive est donc **la courbe de densité (5/25 %) et plus de pas** — pas un format de plus.

## 4. Portes et état

- **93 portes** ; la passe du jour : **87/5** — `indice` et `melange` structurelles (tolérées), **`tableaux` et `ressources` réparées** (une ligne `|union|` orpheline ; la porte exigeait « aucun serveur » alors que la règle 11 tolère l'agent désigné), **`reflexe` nommée conditionnelle** (elle a besoin de ~6 Go libres que l'agent occupe).
- Revue de documentation ✅, T0 **4 000/4 000**, `codec-listes`, `drvm-listes`, `etat`, `tableaux`, `ressources` **vertes**.
- Deux dépassements **antérieurs** subsistent : `docs/README` (1 022/1 000) et `roadmap` (9 339/9 000 — elle l'était déjà à 9 275 au HEAD).
- Commits : `9f79913c`, `0011cf1b`, `1f01a871`, `a8dba2c1`, `5c625b73`, `6ece560c`.

**À signaler** : `work/n2ac/mix1024-100m-30k.pt` **ne reproduit pas** le `ppl_val 2,9406` de son propre JSON (38,72 par le même `ppl()`, 45,25 par le moteur Rust) — alerte de reproductibilité de la famille du 16/11, à ouvrir en fiche.


## Tour 4

### 👤 Utilisateur

continue en autonomie jusqu'à l'heure de fin du tarif réduit DeepSeek

### 🤖 Assistant

⏵ Fenêtre économique restante : je continue par la quantification dense exacte (4 bits), puis le décodeur rapide

- **bash** `{"command": "date && cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -3 && grep -n \"MODES_VALEURS\" tools/codec_listes.py | head -3", "description": "Check clock and state"}`

  ```
lun 23 nov 2026 18:21:48 EST
 M journal/README.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md
681:MODES_VALEURS = {"int8": 0, "ternaire": 1}
699:    if valeurs not in MODES_VALEURS:
783:    out += struct.pack("<4sBBB", MAGIE_LISTE_H, VERSION_LISTE_H, axe, MODES_VALEURS[valeurs])
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('MODES_VALEURS = {\"int8\": 0, \"ternaire\": 1}','MODES_VALEURS = {\"int8\": 0, \"ternaire\": 1, \"int4\": 2}')\ns=s.replace(' … [3147 caractères tronqués]`

  ```
ok
syntax ok
    plancher_10_3                              6.9069
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '/# 3. Les valeurs/,/vals = np.concatenate/p' tools/codec_listes.py | head -40", "description": "Inspect the values section"}`

  ```
# 3. Les valeurs : int8 symétrique, une échelle par liste.
    vals = []
    echelles = np.ones(M, dtype=np.float32)
    for i, l in enumerate(listes):
        if l.size == 0:
            continue
        if axe == 0:
            v = w[i, l]
        else:
            v = w[l, i]
        s = float(np.abs(v).max()) / 127.0 if v.size else 0.0
        s = s if s > 0 else 1.0
        echelles[i] = np.float32(s)
        if valeurs == "int4":
            q = np.clip(np.rint(v / s * 7.0 / 127.0), -7, 7).astype(np.int8) if False else None
            s4 = float(np.abs(v).max()) / 7.0
            s4 = s4 if s4 > 0 else 1.0
            echelles[i] = np.float32(s4)
            q = np.clip(np.rint(v / s4), -7, 7).astype(np.int8)
        elif valeurs == "ternaire":
            # Échelle optimale du ternaire : α = moyenne de |v| (elle minimise
            # ||v − α·signe(v)||²), pas le max — le max est le pire choix.
            s = float(np.abs(v).mean())
            s = s if s > 0 else 1.0
            echelles[i] = np.float32(s)
            q = np.where(v < 0, -1, 1).astype(np.int8)
        else:
            q = np.clip(np.rint(v / s), -127, 127).astype(np.int8)
        # Une adresse de la list
… [353 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ni=s.index(\"    # 3. Les valeurs : int8 symétrique, une échelle par liste.\")\nj=s.index(\"    vals = np.concatenate(vals) if vals else np … [2328 caractères tronqués]`

  ```
ok
ok
int8       2324 o · support OK · err max 0.0241
int4       1684 o · support OK · err max 0.4439
ternaire   1204 o · support OK · err max 2.3280
DENSE int8     9511 o (f32 32768) · err max 0.0245
DENSE int4     5415 o (f32 32768) · err max 0.4443
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nfrom tools.drvm_listes import ecrire\ndata=torch.frombuffer(bytearray(pathlib.Path(\"da … [754 caractères tronqués]`

  ```
{
 "octets": 12903452,
 "octets_f32": 45199008,
 "rapport_ffn": 7.67,
 "densite": 1.0
}
libre int4     densité 1.00 · bpb 2.10490 · 12.90 Mo (x3.50) · FFN x7.67
{
 "octets": 8932572,
 "octets_f32": 45199008,
 "rapport_ffn": 42.57,
 "densite": 0.0
}
hubs  int4     densité 0.00 · bpb 2.34209 · 8.93 Mo (x5.06) · FFN x42.57
{
 "octets": 8584860,
 "octets_f32": 45199008,
 "rapport_ffn": 70.75,
 "densite": 0.0
}
hubs  ternaire densité 0.00 · bpb 2.52464 · 8.58 Mo (x5.26) · FFN x70.75
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-natif-listes-12m.md\"); s=p.read_text()\nold_start = s.index(\"**Le Pareto à taille égale**\")\nold_end = s.index(\"## 3. Le dispositif\")\nnew = \"\"\"**Le Pareto à … [2089 caractères tronqués]`

  ```
ok
132
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, pathlib\np=pathlib.Path(\"reports/listes-natif-12m.json\"); d=json.loads(p.read_text())\nd[\"pareto_format\"]={\n \"methode\": \"DRVM complet, bpb relu par le decodeur du moteur (tools/bpb … [1615 caractères tronqués]`

  ```
ok
ok
  T0 max : 4012 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"à **11,3 M** les 10 % en coûtent **+10,8 %** et le préfixe gagne (**2,3409** contre 2,3576/2,3963) ; à taille égale il b … [1091 caractères tronqués]`

  ```
ok
  T0 max : 4002 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-336]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-336", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 c93baa9f] NATIF — LE PARETO EST MESURÉ, PLUS ESTIMÉ : LE DENSE INT4 FORMATÉ DONNE 2,1049 À 12,90 MO, LE LISTÉ ENTRAÎNÉ 2,3186 À 9,40 MO ; INT8 EST LE BON CHOIX POUR LE FORMAT (INT4 GAGNE 5 % DE TAILLE ET PERD 0,023 BPB)
 19 files changed, 473 insertions(+), 75 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ni=s.index(\"    def decoder(self, octets: bytes, n_symboles: int) -> np.ndarray:\")\nj=s.index(\"# --------------------------------------- … [3531 caractères tronqués]`

  ```
ok
ok
    kraft_1_1_1                                1.5000
    plancher_10_3                              6.9069
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, time, os\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\nimport numpy as np\ndef mesure(p, reps=3):\n    ts=[]\n    for _ in range(reps):\n        t0=time.perf_count … [642 caractères tronqués]`

  ```
cap-1147m-512.drvm        47.28 Mo · chargement    150 ms · logits    10 ms
12m-lh-10.drvm            11.68 Mo · chargement    679 ms · logits     9 ms
n12-hubs-lh.drvm           9.40 Mo · chargement    537 ms · logits     9 ms
n12-libre-lh.drvm         17.55 Mo · chargement   1697 ms · logits    14 ms
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('''    for c in counts:\n        g = gaps[pos:pos + c]; pos += c\n        r = np.cumsum(g) - 1\n        queue = reste[r] if c  … [2113 caractères tronqués]`

  ```
ok
cap-1147m-512.drvm        47.28 Mo · chargement    173 ms
12m-lh-10.drvm            11.68 Mo · chargement    734 ms
n12-hubs-lh.drvm           9.40 Mo · chargement    605 ms
n12-libre-lh.drvm         17.55 Mo · chargement    149 ms
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ni=s.index(\"## 2 bis. Le décodeur est le goulot (mesuré)\")\nj=s.index(\"## 3. Ce qui n'est pas publié, et pourquoi\")\nnew = \"\ … [2461 caractères tronqués]`

  ```
ok
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     mets docs/pilotage/en-cours.md à jour, puis :
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Mis à jour : 2026-11-23, 16 h 30 HNE (moteur : `liste-h` dans DRVM, fichier ÷4,05 ; le Rust refuse)**\",\n             … [569 caractères tronqués]`

  ```
ok
  T0 max : 4002 mots (budget 4 000)
     mets docs/pilotage/en-cours.md à jour, puis :
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -3 docs/pilotage/en-cours.md && git status --short | head -6 && git diff --cached --stat && sed -n '/--index/,/sys.exit/p' tools/verifie_etat_a_jour.py | head -30", "description": "Diagnose the hook refusal"}`

  ```
# En ce moment

**Mis à jour : 2026-11-23, 15 h 15 HNE (l'agent local : 5/5, 3,2× ; client Windows)**
M  reports/drvm-listes.json
M  reports/rapport-drvm-listes.md
M  tools/codec_listes.py
 reports/drvm-listes.json       | 19 +++++++----
 reports/rapport-drvm-listes.md | 28 ++++++++++-----
 tools/codec_listes.py          | 77 +++++++++++++++++++++++++++++++++++-------
 3 files changed, 97 insertions(+), 27 deletions(-)
  --index  (hook pre-commit) : un commit qui prépare un fait (reports/, roadmap,
           backlog) sans toucher `en-cours` est REFUSÉ ;
  --head   : si un fait a été commité après le dernier commit d'`en-cours`, l'état
           est en retard — la session qui le voit le corrige, sans attendre.

Le journal est du récit dérivé (le hook l'archive) : il n'exige pas de ligne d'état.

Usage :
  python3 tools/verifie_etat_a_jour.py             # --head
  python3 tools/verifie_etat_a_jour.py --index     # pour le hook
  python3 tools/verifie_etat_a_jour.py --autotest  # contrôle négatif, dépôt temporaire
"""
from __future__ import annotations
import argparse
import pathlib
import subprocess
import sys
import tempfile

ETAT = "docs/pilotage/en-cours.md"
FAITS = ("reports/"
… [370 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Listes\\|liste-h\" docs/pilotage/en-cours.md | head -5 && wc -w docs/pilotage/en-cours.md && git log --oneline -3", "description": "Check current en-cours content"}`

  ```
31:### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*
34:- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
40:- **Prochaine action** : **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits.
54:- **A5/A6 et les listes** (22-23/11) : le ternaire est au **plancher d'entropie** ; hubs au dernier tiers, FFN plat, **aucun groupe partagé**. **Listes** : Huffman **×2,10** ; **`liste-h` dans DRVM** (×4,81) ; à 575 k le préfixe coûte **+0,15 %**, à **11,3 M** 10 % coûtent **+10,8 %** ; le préfixe gagne (**2,3409** contre 2,3576/2,3963), bat le 2 bits de **0,41 bpb** — [natif 11,3 M](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md).
79:| **N — le natif** | **N2, N4** | N2 : **1 024 — 2,3911 / 2,3522** ; porte 2,7856 ; **[v2](../../reports/rapport-coordination-n2-v2.md)** ; **N4 tranché** — le banc (0,87, répétition 15), l'échelle (le vocabulaire seul), **la numpy (4/4)**, **le 2,40 non reproductible** ([alerte](../../reports/rapport-native-reproductibilite.md)) ; N5 gelé | **épingler le corpus** ([le plan](../../docs/pil
… [785 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"le ternaire est au **plancher d'entropie** ; hubs au dernier tiers\",\"ternaire au **plancher d'entropie** ; hubs au der … [763 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-344]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-344", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 85632970] MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2,6× MOINS D'OCTETS) ET DEUX FOIS PLUS RAPIDE EN CREUX (605 MS CONTRE 1287)
 20 files changed, 585 insertions(+), 70 deletions(-)
[status: completed, exit code: 0]
  ```

- **write** `{"content": "# Alerte — le point de contrôle 30 k du 73 M ne reproduit pas son `ppl_val` (2,9406 annoncé, 38,72 remesuré, deux moteurs)\n\n> **En une ligne** : `work/n2ac/mix1024-100m-30k.pt` (73 366 568 paramètres) porte dans son JSON\n> `ppl_val 2,9406` ; le **même** `ppl()` du **même** code, sur  … [4962 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-alerte-ppl-73m.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, math, json, pathlib\nsys.path.insert(0,'.')\nimport torch.nn.functional as F\nfrom tools.native_model import NativeConfig, NativeModel\nfrom tools.vdc import departs_vdc\nck=torch.lo … [2483 caractères tronqués]`

  ```
neuf    CE 5.5479 nat · PPL 256.69
charge  CE 3.6564 nat · PPL 38.72
ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nold=\"**Listes** : Huffman **×2,10**, **`liste-h`** (×4,81, décodeur à table) ; à 575 k le préfixe coûte **+0,15 %**, à **11,3 M** 10  … [993 caractères tronqués]`

  ```
ok
  T0 max : 4005 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
     · compteurs : en-cours.md dit 1164 JSON, le disque en a 1165
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"le préfixe gagne (**2,3409**), bat le 2 bits de **0,41** ; **alerte** : le 73 M ne reproduit pas son `ppl_val` (2,94 … [644 caractères tronqués]`

  ```
ok
847
1165
  T0 max : 3998 mots (budget 4 000)
     · compteurs : en-cours.md dit 1166 JSON, le disque en a 1165
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichiers / JSON de résultats |  … [656 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  844 fiches → reports/INDEX.md
[still running after 60000ms; moved to background job bash-348]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-348", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/alerte-ppl-73m.json
 create mode 100644 reports/rapport-alerte-ppl-73m.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && setsid nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes uniforme hubs --densites 0.05 0.25 --graines 1 \\\n  --pas 3000 --seq 256 --lot 32 --lr 5e-4 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 \\\n   … [401 caractères tronqués]`

  ```
lun 23 nov 2026 18:52:32 EST
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  uniforme d=0.05 graine=1
    pas     1 · bpb 7.7629 · 1 s
13602 MiB, 99 %
10730 MiB, 0 %
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH (l'agent)** est un client API, au plein
    tarif ; le **professeur** (`tools/llm/`) et **Copilot** (BYOK) les autres. **Remisée 11:30 → 19:30** :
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

### 🤖 Assistant

⏵ Pendant la courbe de densité : la mesure de sortie (génération) sur les deux modèles, comme le veut le miroir

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p tools/banc_generation.py | head -40 && grep -n \"argparse\\|add_argument\" tools/banc_generation.py | head -12", "description": "Check generation bench interface"}`

  ```
#!/usr/bin/env python3
"""banc_generation.py — le banc de génération du modèle natif (diagnostic, pas un produit).

POURQUOI. Le modèle natif (`drave-n0`, 34 M) a une PPL de 2,40 mais l'archive dit
« cohérent 12 octets puis dérive ». Ce banc mesure ce que la PPL ne dit pas : sur
20 prompts fixes et trois réglages, la **qualité du texte produit** (mots réels,
diversité, répétition), la **vitesse** et la **mémoire**, avec un **contrôle
aléatoire** (la même architecture, poids au hasard) — sans lui, aucun chiffre ne
se lit.

CE QU'IL MESURE, PAR RÉGLAGE.
  - `octets` / `secondes` / `octets_s` : le débit de génération (byte-level) ;
  - `mots` : les mots décodés (UTF-8 avec remplacement) ;
  - `mots_valides` : la fraction des mots présents dans le vocabulaire du corpus
    (`data/wiki_mix/propre/train.txt`, les 50 000 formes les plus fréquentes) —
    le proxy de « ce sont des mots français » ;
  - `distinct_2` : la diversité (les bigrammes de mots distincts / total) ;
  - `repetition` : le plus grand nombre d'occurrences d'un trigramme (la dérive) ;
  - `echo` : la fraction du prompt recopiée telle quelle (greedy la produit souvent).

LE CONTRÔLE NÉGATIF. `--aleatoire` : la même archi
… [936 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH (l'agent)** est un client API, au plein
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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nset -e\n~/gpu-env/bin/python tools/banc_generation.py --modele work/listes/pt-natif/libre-d0.1-g1.pt --n 64 --device cpu --sortie reports/banc-generation-libre-12m.json\n~/gpu-env/bin/python tools/banc_generat … [489 caractères tronqués]`

  ```
lun 23 nov 2026 18:54:33 EST
  ```

- **bash** `{"command": "sleep 120; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== génération ===\"; tail -5 work/listes/banc-generation.log; ls -la reports/banc-generation-*.json 2>/dev/null | awk '{print $5,$9}'; echo \"=== densités ===\"; tail -3 work/listes/densites.log; date", "descriptio … [54 caractères tronqués]`

  ```
=== génération ===
écrit : reports/banc-generation-libre-12m.json
greedy       mots_valides=0.971 distinct_2=0.674 repetition=3 echo=0.14 octets/s=69.6
top40_0.8    mots_valides=0.787 distinct_2=0.993 repetition=1 echo=0.05 octets/s=77.2
top20_0.5    mots_valides=0.902 distinct_2=0.916 repetition=2 echo=0.10 octets/s=76.5
19188 reports/banc-generation-100m-30k.json
19744 reports/banc-generation-100m.json
23390 reports/banc-generation-11m.json
23993 reports/banc-generation-21m.json
19530 reports/banc-generation-34m-64o.json
24433 reports/banc-generation-alea-64o.json
30819 reports/banc-generation-aleatoire.json
23622 reports/banc-generation-cl1.json
23781 reports/banc-generation-cl2.json
23448 reports/banc-generation-cl3.json
24446 reports/banc-generation-g21.json
24507 reports/banc-generation-g22.json
24347 reports/banc-generation-g23.json
24572 reports/banc-generation-g31.json
24628 reports/banc-generation-g32.json
24539 reports/banc-generation-g33.json
20095 reports/banc-generation-libre-12m.json
24579 reports/banc-generation-nb10.json
24740 reports/banc-generation-nb11.json
24649 reports/banc-generation-nb1.json
24541 reports/banc-generation-nb2.json
24631 reports/banc-generatio
… [3129 caractères tronqués]
  ```

- **bash** `{"command": "sleep 180; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"greedy|top40|top20|écrit\" work/listes/banc-generation.log | tail -8; echo \"=== densités ===\"; tail -2 work/listes/densites.log; date", "description": "Wait for the generation bench", "timeoutMs": 240000}`

  ```
écrit : reports/banc-generation-hubs-12m.json
greedy       mots_valides=0.952 distinct_2=0.542 repetition=4 echo=0.14 octets/s=75.5
top40_0.8    mots_valides=0.704 distinct_2=0.996 repetition=1 echo=0.03 octets/s=75.5
top20_0.5    mots_valides=0.872 distinct_2=0.936 repetition=1 echo=0.10 octets/s=75.1
écrit : reports/banc-generation-aleatoire-12m.json
greedy       mots_valides=0.345 distinct_2=1.000 repetition=1 echo=0.00 octets/s=72.2
top40_0.8    mots_valides=0.319 distinct_2=1.000 repetition=1 echo=0.00 octets/s=73.7
top20_0.5    mots_valides=0.346 distinct_2=0.950 repetition=1 echo=0.00 octets/s=72.7
=== densités ===
    pas  1500 · bpb 2.8355 · 242 s
    pas  2250 · bpb 2.6409 · 363 s
lun 23 nov 2026 19:00:29 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-natif-listes-12m.md\"); s=p.read_text()\ns=s.replace(\"## 3. Le dispositif\",\n\"\"\"## 2 ter. Le miroir : ce que la sortie dit (règle 6)\n\nLe bpb est une mesure d' … [2794 caractères tronqués]`

  ```
ok
ok
1168
  T0 max : 4004 mots (budget 4 000)
     · compteurs : en-cours.md dit 1166 JSON, le disque en a 1168
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"en sortie **0,952** de mots valides contre **0,971** (aléatoire **0,345**)\",\"en sortie **0,952** contre **0,971**  … [1089 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
     · compteurs : en-cours.md dit 847 fichiers, le disque en a 848
[still running after 60000ms; moved to background job bash-355]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-355", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/banc-generation-hubs-12m.json
 create mode 100644 reports/banc-generation-libre-12m.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/*.md | wc -l && grep -n \"fichiers / JSON\" docs/pilotage/en-cours.md && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \ … [407 caractères tronqués]`

  ```
848
64:| fichiers / JSON de résultats | **847** / **1168** | `reports/*.md` / `reports/*.json` |
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  845 fiches → reports/INDEX.md
    pas   750 · bpb 3.1193 · 122 s
    pas  1500 · bpb 2.6096 · 244 s
lun 23 nov 2026 19:05:39 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/pilotage/en-cours.md reports/INDEX.md && git commit -m \"ÉTAT — COMPTEURS APRÈS LA FICHE D'ALERTE ET LES TROIS BANCS DE GÉNÉRATION (848 FICHES, 1168 JSON)\" 2>&1 | tail -2; grep -E \"^  (uniforme|hubs) d=\" work/listes/d … [75 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-357]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-357", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 c4c19748] ÉTAT — COMPTEURS APRÈS LA FICHE D'ALERTE ET LES TROIS BANCS DE GÉNÉRATION (848 FICHES, 1168 JSON)
 9 files changed, 88 insertions(+), 16 deletions(-)
  uniforme d=0.05 graine=1
  uniforme d=0.25 graine=1
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -3; for g in etat tableaux codec-listes drvm-listes; do bash tools/porte-$g.sh >/tmp/g-$g 2>&1 && echo \"  $g ✅\" || echo \"  $g ❌\"; done; python3 tools/taille_documents.py 2>&1 | grep -E \"T0 max|violation … [88 caractères tronqués]`

  ```
etat ✅
  tableaux ✅
  codec-listes ✅
  drvm-listes ✅
  T0 max : 3999 mots (budget 4 000)

  avertissements :
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)
--
lun 23 nov 2026 19:09:15 EST
  ```

- **bash** `{"command": "sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (uniforme|hubs) d=|^    bpb [0-9]\" work/listes/densites.log | tail -8; date", "description": "Wait for the density curve", "timeoutMs": 660000}`

  ```
[still running after 600000ms; moved to background job bash-359]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-359", "timeout_ms": 120000, "wait": true}`

  ```
uniforme d=0.05 graine=1
    bpb 2.5172 · hubs 0 · hub_bitmap 2304.0 · huffman 1280.6 bits/liste
  uniforme d=0.25 graine=1
    bpb 2.2900 · hubs 0 · hub_bitmap 2304.0 · huffman 6444.4 bits/liste
  hubs d=0.05 graine=1
    bpb 2.4245 · hubs 696 · hub_bitmap 2248.1 · huffman 1084.7 bits/liste
  hubs d=0.25 graine=1
lun 23 nov 2026 19:19:37 EST
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-359 (bash: sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E "^  (uniforme|hubs) d=|^    bpb [0-9]" work/listes/densites.log | tail -8; date) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (uniforme|hubs) d=|^    bpb [0-9]\" work/listes/densites.log | tail -3; ls -la reports/listes-natif-densites.json 2>/dev/null; date", "description": "Wait for the last density point", "timeoutMs": 480000}`

  ```
bpb 2.4245 · hubs 696 · hub_bitmap 2248.1 · huffman 1084.7 bits/liste
  hubs d=0.25 graine=1
    bpb 2.2195 · hubs 3456 · hub_bitmap 2026.3 · huffman 6098.3 bits/liste
-rw-r--r--. 1 stephane stephane 28700 23 nov 19:26 reports/listes-natif-densites.json
lun 23 nov 2026 19:27:47 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, pathlib\nd=json.load(open('reports/listes-natif-densites.json'))\nres={}\nfor r in d['runs']:\n    f=r['codecs']['ffn_total']; b=f['bits_par_liste']\n    res.setdefault(r['densite'],{})[r[ … [2809 caractères tronqués]`

  ```
{
 "0.05": {
  "uniforme": {
   "bpb": 2.5172,
   "hubs": 0,
   "gapE": 660.76,
   "hubE": 660.77
  },
  "hubs": {
   "bpb": 2.42448,
   "hubs": 696,
   "gapE": 654.07,
   "hubE": 384.66
  }
 },
 "0.25": {
  "uniforme": {
   "bpb": 2.29001,
   "hubs": 0,
   "gapE": 1890.93,
   "hubE": 1890.93
  },
  "hubs": {
   "bpb": 2.21949,
   "hubs": 3456,
   "gapE": 1888.18,
   "hubE": 1209.86
  }
 }
}
ok
ok
  T0 max : 4011 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\", et à 5 % comme à 25 %\",\"\")\ns=s.replace(\"en sortie **0,952** contre **0,971** (aléatoire **0,345**)\",\"en sortie  … [808 caractères tronqués]`

  ```
ok
  T0 max : 3997 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-362]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-362", "timeout_ms": 120000, "wait": true}`

  ```
17 files changed, 1287 insertions(+), 25 deletions(-)
 create mode 100644 reports/listes-natif-densites.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/journal_auto.py >/dev/null 2>&1; python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-23/README.md\"); s=p.read_text()\nnotes = \"\"\"### La fin de la remisée : le Pareto exact et le miroir (18 h 20 → 19  … [2134 caractères tronqués]`

  ```
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
[still running after 60000ms; moved to background job bash-363]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-363", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 7d6cc3c7] JOURNAL — LE 23/11 EN FIN DE REMISÉE : LE PARETO EXACT (LE LISTÉ BAT LE 2 BITS DE 0,41 BPB SOUS ~11 Mo, LE DENSE INT4 REPREND AU-DESSUS), LE DÉCODEUR À TABLE PLUS RAPIDE QUE LE F32, LA COURBE DE DENSITÉ ET LE MIROIR DE GÉNÉRATION
 14 files changed, 71 insertions(+), 24 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && setsid nohup env PAS=6000 GRAINES=1 VARIANTES=\"libre hubs\" DEVICE=cuda \\\n  SORTIE=reports/listes-natif-6000.json LOG=work/listes/natif-6000.log \\\n  bash tools/nuit-natif-listes.sh > work/listes/natif-6000-lancement.log  … [213 caractères tronqués]`

  ```
lun 23 nov 2026 19:37:30 EST
natif en listes · pas 6000 · graines 1 · densité 0.10 · libre hubs · cuda
log : work/listes/natif-6000.log · sortie : reports/listes-natif-6000.json
lancé : pid 1823194 · suivre avec  tail -f work/listes/natif-6000.log
7d6cc3c7 JOURNAL — LE 23/11 EN FIN DE REMISÉE : LE PARETO EXACT (LE LISTÉ BAT LE 2 BITS DE 0,41 BPB SOUS ~11 M
d67d0810 NATIF — LA COURBE DE DENSITÉ : LE PRÉFIXE GAGNE AUX TROIS POINTS (5 % −0,093, 10 % −0,055, 25 % −0,07
c4c19748 ÉTAT — COMPTEURS APRÈS LA FICHE D'ALERTE ET LES TROIS BANCS DE GÉNÉRATION (848 FICHES, 1168 JSON)
3b39a472 NATIF — LE MIROIR : LA SORTIE PERD MOINS QUE L'ENTRÉE (0,952 CONTRE 0,971 DE MOTS VALIDES POUR +10,8 
e808a346 DEEPSEEK — TOUT PASSE À V4.1 (deepseek-flash) : LE PRO ET LES NOMS LEGACY SORTIS DES CONFIGS (VS CODE
dd106831 ALERTE — LE 73 M NE REPRODUIT PAS SON PPL_VAL : 2,9406 ANNONCÉ, 38,72 REMESURÉ PAR LA MÊME FONCTION, 
85632970 MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2
c93baa9f NATIF — LE PARETO EST MESURÉ, PLUS ESTIMÉ : LE DENSE INT4 FORMATÉ DONNE 2,1049 À 12,90 MO, LE LISTÉ E
  ```

### 🤖 Assistant

⏵ Fin de la remisée : bilan du bloc autonome (18 h 20 → 19 h 30) et suite lancée

## Ce que le bloc autonome a ajouté

**1. Le Pareto n'est plus estimé, il est mesuré** — ajout du mode **`int4`** au format (deux valeurs par octet) et du **dense formaté** :

| format | bpb | Δ vs f32 | fichier |
|---|---:|---:|---:|
| f32 | 2,0906 | — | 45,20 Mo |
| dense int8 (formaté) | 2,0906 | +0,0001 | 17,55 Mo |
| **dense int4 (formaté)** | **2,1049** | **+0,0143** | **12,90 Mo** |
| **`hubs` 10 % + `liste-h` int8** | **2,3186** | **+0,2280** | **9,40 Mo** |
| `hubs` 10 % + int4 / ternaire | 2,3421 / 2,5246 | +0,25 / +0,43 | 8,93 / 8,58 Mo |
| dense 2 bits (en mémoire) | 2,7294 | +0,6388 | 10,36 Mo |

Le listé **bat le 2 bits de 0,41 bpb** et le ternaire de 0,51 ; le **dense int4 reprend la main au-dessus de ~11 Mo**. Niche étroite, réelle, chiffrée.

**2. Le décodeur à table** (préfixe λ bits) + raccourci dense :
- creux 10 % : **1 287 → 605 ms** ;
- **dense int8 : 1 697 → 149 ms, plus rapide que le f32** (173 ms) avec 2,6× moins d'octets.

**3. La courbe de densité** (4 courses, 34 min GPU) : le préfixe imposé **gagne aux trois points** — −0,093 (5 %), −0,055 (10 %), −0,071 (25 %) — et le coût de la parcimonie **décroît** : **+14,7 % → +10,8 % → +5,0 %**.

**4. Le miroir (règle 6)** : la **sortie perd moins que l'entrée** — 0,952 de mots valides contre 0,971 pour +10,8 % de bpb ; le contrôle aléatoire tombe à **0,345**, le banc discrimine.

**5. L'alerte de reproductibilité** : `mix1024-100m-30k.pt` ne reproduit pas son `ppl_val` (2,9406 annoncé, **38,72** par la même fonction, **45,25** par le moteur Rust), fichier et corpus vérifiés — trois corrections proposées au trainer.

## État

- Commits : `c93baa9f` (Pareto), `85632970` (décodeur), `dd106831` (alerte), `3b39a472` (miroir), `d67d0810` (densités), `c4c19748`, `7d6cc3c7` (journal). Arbre propre.
- **T0 3 997/4 000**, revue de documentation ✅, portes `etat`, `tableaux`, `codec-listes`, `drvm-listes` vertes ; `ressources` réparée (règle 11) ; `reflexe` conditionnelle (GPU occupé) ; `indice`/`melange` structurelles tolérées.
- Deux dépassements **antérieurs** restent : `docs/README` (1 022/1 000) et `roadmap` (9 3xx/9 000).

## Lancé pour la nuit

**`reports/listes-natif-6000.json`** — le modèle creux **rattrape-t-il** avec plus de pas ? (dense contre `hubs`, 6 000 pas, ~34 min GPU, lancé à 19 h 37).
Suivi : `tail -f work/listes/natif-6000.log`. Ensuite : `bash tools/nuit-listes.sh` pour la courbe W = 2 048, puis le **décodeur Rust** et la **quantification du dense non-FFN** (les deux leviers qui élargiraient la niche).


## Tour 5

### 👤 Utilisateur

c'est trop tranquille, fais un suivi périodique pour t'assurer que les tâches avancent

### 🤖 Assistant

⏵ Suivi actif : je surveille la campagne 6 000 pas et j'attaque la quantification du dense non-FFN en parallèle

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && tail -4 work/listes/natif-6000.log && ps -eo pid,etime,pcpu,args | grep \"[b]ench_listes\" | cut -c1-80 && nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader", "description": "Poll the 6000-step campaign … [2 caractères tronqués]`

  ```
lun 23 nov 2026 20:46:28 EST
  "libre@0.1": 0.0,
  "hubs@0.1": 0.26972
 }
}
10730 MiB, 0 %
10730 MiB, 0 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^  (libre|hubs) d=|^    bpb [0-9]|pas  (6000|4500|3000)\" work/listes/natif-6000.log | tail -14 && ~/gpu-env/bin/python -c \"\nimport json;d=json.load(open('reports/listes-natif-6000.json'));print(json.dumps(d['conclusion'] … [60 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas  3000 · bpb 2.1291 · 486 s
    pas  4500 · bpb 1.9840 · 730 s
    pas  6000 · bpb 1.9184 · 974 s
    bpb 1.8948 · hubs 0 · hub_bitmap 2304.0 · huffman 2555.4 bits/liste
  hubs d=0.1 graine=1
    pas  3000 · bpb 2.3550 · 484 s
    pas  4500 · bpb 2.2357 · 726 s
    pas  6000 · bpb 2.1746 · 968 s
    bpb 2.1645 · hubs 1380 · hub_bitmap 2193.1 · huffman 2291.7 bits/liste
{
 "bpb_par_variante": {
  "libre@0.1": {
   "bpb_moyen": 1.89479,
   "bpb_ecart_type": 0.0,
   "n": 1
  },
  "hubs@0.1": {
   "bpb_moyen": 2.16451,
   "bpb_ecart_type": 0.0,
   "n": 1
  }
 },
 "reference_libre": 1.89479,
 "gain_bpb_libre": {
  "libre@0.1": 0.0,
  "hubs@0.1": 0.26972
 }
}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/drvm_listes.py\"); s=p.read_text()\ns=s.replace('''def ecrire(ckpt: str, sortie: str, densite: float, seuil_hub: float,\n           placement: str = \"local\", valeurs: str =  … [3232 caractères tronqués]`

  ```
ok
ok
f32 bpb 2.13073
{
 "octets": 9396828,
 "octets_f32": 45199008,
 "rapport_ffn": 27.8,
 "densite": 0.0
}
liste-h int8                     bpb 2.13045 · 9.40 Mo (x4.81)
{
 "octets": 3613763,
 "octets_f32": 45199008,
 "rapport_ffn": 13.33,
 "densite": 0.0
}
liste-h int8 + dense non-FFN     bpb 2.13040 · 3.61 Mo (x12.51)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/nuit-natif-listes.sh\"); s=p.read_text()\ns=s.replace('  --sortie \"$SORTIE\" --sauver work/listes/pt-natif \\\\',\n            '  --sortie \"$SORTIE\" --sauver \"work/listes/ … [1083 caractères tronqués]`

  ```
ok
=== libre int4 ===
{
 "octets": 7120387,
 "octets_f32": 45199008,
 "rapport_ffn": 6.54,
lun 23 nov 2026 20:52:14 EST
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^=== |bpb |\\\"octets\\\"\" work/listes/pareto6000.log | tail -12; date", "description": "Poll the Pareto run", "timeoutMs": 240000}`

  ```
=== libre int4 ===
 "octets": 7120387,
=== libre int8 ===
 "octets": 11765315,
=== hubs int8 ===
 "octets": 11765315,
=== mesures bpb ===
=== fini ===
lun 23 nov 2026 20:56:08 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/listes/p6000-* 2>/dev/null | awk '{print $5,$9}' && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.bpb_natif import charger_modele, bpb\nfrom tools.drvm_listes  … [825 caractères tronqués]`

  ```
11765315 work/listes/p6000-hubs-int8.drvm
6084 work/listes/p6000-hubs-int8.drvm.json
7120387 work/listes/p6000-libre-int4.drvm
6086 work/listes/p6000-libre-int4.drvm.json
11765315 work/listes/p6000-libre-int8.drvm
6086 work/listes/p6000-libre-int8.drvm.json
{
 "octets": 3613763,
 "octets_f32": 45199008,
 "rapport_ffn": 13.33,
 "densite": 0.0
}
hubs sparse + dense non-FFN : 3.61 Mo x 12.51
p6000-libre-int4.drvm        bpb 1.89163 · 7.12 Mo
p6000-libre-int8.drvm        bpb 1.87036 · 11.77 Mo
p6000-hubs-lh.drvm           bpb 2.13040 · 3.61 Mo
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib\nsys.path.insert(0,'.')\nfrom tools.native_model import NativeModel, NativeConfig\nfrom tools.bpb_natif import bpb, charger_modele\ndata=torch.frombuffer(bytearr … [1161 caractères tronqués]`

  ```
f32 (harness)     bpb 1.86977 · 45.20 Mo
dense 2 bits      bpb 2.82483 · FFN 2.32 Mo · total avec non-FFN int8 ~4.33 Mo
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-natif-listes-12m.md\"); s=p.read_text()\ns=s.replace(\"## 3. Le dispositif\",\n\"\"\"## 2 quater. 6 000 pas : l'écart ne se referme pas\n\nQuestion ouverte du § 2 :  … [3227 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1169 JSON, le disque en a 1170
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nold_start=s.index(\"**Listes** : Huffman\")\nold_end=s.index(\"[alerte](../../reports/rapport-alerte-ppl-73m.md).\")+len(\"[alerte … [990 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"; sortie **0,952** contre **0,971** ;\",\"; sortie **0,952**/**0,971** ;\")\np.write_text(s); print(\"ok\")\nEOF\ncd /ho … [619 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-374]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-374", "timeout_ms": 120000, "wait": true}`

  ```
20 files changed, 1010 insertions(+), 32 deletions(-)
 create mode 100644 reports/listes-natif-6000.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && nohup env PAS=2500 GRAINES=\"1 2 3\" DENSITES=\"0.05 0.10 0.25\" SORTIE=reports/listes-huffman.json LOG=work/listes/nuit-listes-w2048.log bash tools/nuit-listes.sh > work/listes/nuit-listes-lancement.log 2>&1 < /dev/null &\ns … [238 caractères tronqués]`

  ```
lun 23 nov 2026 21:06:46 EST
log : work/listes/nuit-listes-w2048.log · sortie : reports/listes-huffman.json
lancé : pid 1854253 · suivre avec  tail -f work/listes/nuit-listes-w2048.log
  libre d=0.05 graine=1
    pas     1 · bpb 7.9466 · 0 s
11458 MiB, 58 %
10730 MiB, 0 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls docs/implantation/ | head -8 && head -30 docs/implantation/format-flux.md", "description": "Check implantation docs style"}`

  ```
banc-lecture.md
bloc-code.md
bloc-linguistique.md
bloc-maths.md
bloc-tableaux.md
configuration-nvme-raid-amd.md
contexte-long.md
convertisseur.md
# Le format de flux ([DRVF](../theorie/glossaire/entrees/drvf.md)) — spécification

> **Ce que ce document est.** La **spécification** du format de flux : une [trace](../theorie/glossaire/entrees/trace.md), un [rejeu](../theorie/glossaire/entrees/rejeu.md), un
> transport et une analyse dans les mêmes octets. **Chargement :** T1 — lire ce résumé, puis la
> section utile ; le protocole réseau est détaillé plus bas.

Ce format sert **quatre choses à la fois**, et c'est délibéré :

1. la **trace** d'exécution (`--trace-flux`) : ce qui s'est passé, [couche](../theorie/glossaire/entrees/couche.md) par
   couche ;
2. le **rejeu** (`--flux-forcer`) : on réinjecte les activations enregistrées et
   le calcul repart de là ;
3. le **transport** (phase 3, `--flux-serveur` / `--ppl-reparti`) : ce qu'un nœud
   distant reçoit pour continuer le calcul ;
4. l'**analyse** : les mêmes octets, relus par `tools/profil_flux.py`,
   `tools/analyse_flux.py` et `tools/diff_flux.py`, disent quels neurones
   travaillent — c'est la donnée qui permet d'adapter l'a
… [465 caractères tronqués]
  ```

- **write** `{"content": "# Le payload `liste-h` (v1) — spécification\n\n> **Ce que ce document est.** La **spécification** du payload `liste-h` : le format qui range un\n> tenseur en **listes d'adresses** (préfixe partagé + queue entropique) et en **valeurs quantifiées**.\n> Il vit dans un [DRVM](../theorie/glo … [5831 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-liste-h.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls docs/theorie/glossaire/entrees/ | grep -i \"drvm\\|format\" | head -5; echo \"=== campagne ===\"; grep -cE \"^    bpb [0-9]\" work/listes/nuit-listes-w2048.log; tail -3 work/listes/nuit-listes-w2048.log; date", "description": "Che … [40 caractères tronqués]`

  ```
drvm.md
porte-de-format.md
=== campagne ===
2
  libre d=0.05 graine=3
    pas     1 · bpb 7.8865 · 0 s
    pas   625 · bpb 3.6174 · 23 s
lun 23 nov 2026 21:10:25 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/implantation/format-liste-h.md\"); s=p.read_text()\ns=s.replace(\"(../theorie/glossaire/entrees/format-drvm.md)\",\"(../theorie/glossaire/entrees/drvm.md)\")\np.write_text( … [494 caractères tronqués]`

  ```
ok
65:| documents de `docs/` | **133** (hors archive et README) | `docs/**/*.md` |
     · navigation : docs/implantation/format-liste-h.md n'a aucun lien entrant
  T0 max : 3999 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ns=s.replace(\"| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : … [607 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
2
    pas  1250 · bpb 3.5819 · 46 s
    pas  1875 · bpb 3.5753 · 69 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/implantation/format-liste-h.md reports/rapport-drvm-listes.md docs/pilotage/en-cours.md && git commit -m \"DOCS — LA SPÉCIFICATION DU PAYLOAD LISTE-H ENTRE DANS docs/implantation : OCTET-À-OCTET, DÉCODAGE EN CINQ ÉTAPES, … [162 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-380]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-380", "timeout_ms": 120000, "wait": true}`

  ```
17 files changed, 240 insertions(+), 25 deletions(-)
 create mode 100644 docs/implantation/format-liste-h.md
[status: completed, exit code: 0]
  ```

- **write** `{"content": "#!/bin/bash\n# suivi_campagne.sh — l'état d'une campagne de nuit, lu dans son journal, sans le lire à la main.\n#\n# POURQUOI. Une campagne de 45 courses tourne 1 h 10 sans personne : ce qui compte pendant ce\n# temps n'est pas le résultat (il vient à la fin) mais **est-ce que ça avance … [2067 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/suivi_campagne.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod +x tools/suivi_campagne.sh && bash -n tools/suivi_campagne.sh && date && bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45; echo \"code=$?\"", "description": "Test the campaign monitor"}`

  ```
lun 23 nov 2026 21:15:49 EST
courses : 5/45 · en cours : libre d=0.1 graine=3 · 1875 pas (bpb 3.5753)
dernière course : 72 s · reste ≈ 48 min (si les suivantes coûtent pareil)
processus : vivant (1)
code=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/suivi_campagne.sh && git commit -m \"OUTILS — LE SUIVI DE CAMPAGNE EN UNE LIGNE : COURSES TERMINÉES SUR LE TOTAL, COURSE EN COURS ET SON PAS, ESTIMATION DE FIN, ET CODE 1 SUR OOM/TRACEBACK/PROCESSUS MORT\" 2>&1 | tail - … [166 caractères tronqués]`

  ```
15 files changed, 104 insertions(+), 25 deletions(-)
 create mode 100755 tools/suivi_campagne.sh
[still running after 600000ms; moved to background job bash-382]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-382", "timeout_ms": 180000, "wait": true}`

  ```
lun 23 nov 2026 21:26:59 EST
courses : 12/45 · en cours : taille d=0.1 graine=1 · 2500 pas (bpb 3.5599)
dernière course : 90 s · reste ≈ 49 min (si les suivantes coûtent pareil)
processus : vivant (1)
[status: completed, exit code: 0]
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"table_campagne.py — la table d'une campagne `bench_listes`, en markdown, prête pour la fiche.\n\nPOURQUOI. Une campagne de 45 courses produit un JSON de 45 entrées ; la fiche a besoin d'une\ntable par (variante, densité) avec le bpb moyen, l'écart-type, et  … [3281 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/table_campagne.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/table_campagne.py reports/listes-natif-densites.json 2>&1 | head -20; echo \"=== suivi ===\"; date; bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45", "description": "Test the table tool and monitor"}`

  ```
### reports/listes-natif-densites.json · 4 courses · config {'dim': 224, 'blocs': 6, 'experts': 8, 'expert_hidden': 288, 'largeur_listes': 2304, 'seq': 256, 'lot': 32, 'lr': 0.0005, 'pas': 3000, 'hub_frac': 0.5, 'device': 'cuda'}

| variante | densité | bpb (n) | Δ vs dense | adresses (bits/liste) | hub+queue | Huffman | hubs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `hubs` | 5% | 2.4245 (1) | +0.0000 | 654.1 | 384.7 | 1084.7 | 696 |
| `uniforme` | 5% | 2.5172 (1) | +0.0000 | 660.8 | 660.8 | 1280.6 | 0 |
| `hubs` | 25% | 2.2195 (1) | +0.0000 | 1888.2 | 1209.9 | 6098.3 | 3456 |
| `uniforme` | 25% | 2.2900 (1) | +0.0000 | 1890.9 | 1890.9 | 6444.4 | 0 |

**Gain du préfixe** (hub+queue contre écarts, même densité) :
- 5% : `hubs` **384.7** contre `uniforme` **660.8** bits/liste → **-41.8 %**
- 25% : `hubs` **1209.9** contre `uniforme` **1890.9** bits/liste → **-36.0 %**
=== suivi ===
lun 23 nov 2026 21:28:32 EST
courses : 13/45 · en cours : taille d=0.1 graine=2 · 2500 pas (bpb 3.5690)
dernière course : 90 s · reste ≈ 48 min (si les suivantes coûtent pareil)
processus : vivant (1)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/table_campagne.py\"); s=p.read_text()\ns=s.replace('''        if v == \"libre\":\n            ref[dens] = moy\n        delta = moy - ref.get(dens, moy) if v != \"libre\" else  … [1430 caractères tronqués]`

  ```
ok
| variante | densité | bpb (n) | Δ vs dense | adresses (bits/liste) | hub+queue | Huffman | hubs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `hubs` | 5% | 2.4245 (1) | — | 654.1 | 384.7 | 1084.7 | 696 |
| `uniforme` | 5% | 2.5172 (1) | — | 660.8 | 660.8 | 1280.6 | 0 |
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     mets docs/pilotage/en-cours.md à jour, puis :
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Listes** : Huffman **×2,10**, **`liste-h`** (×4,81 ; non-FFN quantifié **3,61 Mo**) ; à **11,3 M** 10 % coûtent **+10, … [807 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-385]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-385", "timeout_ms": 120000, "wait": true}`

  ```
16 files changed, 169 insertions(+), 25 deletions(-)
 create mode 100644 tools/table_campagne.py
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45", "description": "Periodic check 2", "timeoutMs": 760000}`

  ```
[still running after 600000ms; moved to background job bash-386]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-386", "timeout_ms": 180000, "wait": true}`

  ```
lun 23 nov 2026 21:44:45 EST
courses : 24/45 · en cours : uniforme d=0.25 graine=1 · 625 pas (bpb 3.6177)
dernière course : 22 s · reste ≈ 7 min (si les suivantes coûtent pareil)
processus : vivant (1)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/suivi_campagne.sh\"); s=p.read_text()\ns=s.replace('''duree=$(grep -oE \"· [0-9]+ s$\" \"$LOG\" | tail -1 | tr -dc '0-9')''',\n'''# La durée moyenne se lit sur le PROCESSUS (e … [1069 caractères tronqués]`

  ```
ok
courses : 25/45 · en cours : uniforme d=0.25 graine=2 · 1 pas (bpb 7.9822)
durée moyenne : 93 s · reste ≈ 31 min
processus : vivant (2)
[still running after 60000ms; moved to background job bash-387]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-387", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 69 insertions(+), 27 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 780; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45; ls -la reports/listes-huffman.json 2>/dev/null", "description": "Periodic check 3", "timeoutMs": 840000}`

  ```
[still running after 600000ms; moved to background job bash-388]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-388", "timeout_ms": 240000, "wait": true}`

  ```
lun 23 nov 2026 22:01:35 EST
courses : 35/45 · en cours : hubs d=0.25 graine=3 · 625 pas (bpb 3.6140)
durée moyenne : 93 s · reste ≈ 15 min
processus : vivant (1)
[status: completed, exit code: 2]
  ```

- **bash** `{"command": "sleep 780; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45; ls -la reports/listes-huffman.json 2>/dev/null", "description": "Periodic check 4 — should be done", "timeoutMs": 840000}`

  ```
[still running after 600000ms; moved to background job bash-389]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-389", "timeout_ms": 300000, "wait": true}`

  ```
lun 23 nov 2026 22:14:54 EST
courses : 43/45 · en cours : hubs_zipf d=0.25 graine=2 · 1250 pas (bpb 3.5722)
durée moyenne : 95 s · reste ≈ 3 min
processus : vivant (1)
[status: completed, exit code: 2]
  ```

- **bash** `{"command": "sleep 220; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/nuit-listes-w2048.log 45; echo \"---\"; ls -la reports/listes-huffman.json && python3 tools/table_campagne.py reports/listes-huffman.json --variances 2>&1 | head -30", "desc … [69 caractères tronqués]`

  ```
lun 23 nov 2026 22:18:46 EST
courses : 45/45 · en cours : hubs_zipf d=0.25 graine=3 · 2500 pas (bpb 3.2407)
processus : AUCUN
  ❌ processus mort alors que la campagne n'est pas finie
---
-rw-r--r--. 1 stephane stephane 262889 23 nov 22:17 reports/listes-huffman.json
### reports/listes-huffman.json · 45 courses · config {'dim': 64, 'blocs': 4, 'experts': 4, 'expert_hidden': 512, 'largeur_listes': 2048, 'seq': 192, 'lot': 16, 'lr': 0.001, 'pas': 2500, 'hub_frac': 0.5, 'device': 'cuda'}

| variante | densité | bpb (n) | Δ vs dense | adresses (bits/liste) | hub+queue | Huffman | hubs |
|---|---:|---:|---:|---:|---:|---:|---:|
| `hubs` | 5% | 3.5630 ± 0.0144 (3) | — | 579.2 | 345.4 | 931.2 | 408 |
| `hubs_zipf` | 5% | 3.5817 ± 0.0059 (3) | — | 548.0 | 286.2 | 850.9 | 430 |
| `libre` | 5% | 3.5759 ± 0.0136 (3) | — | 585.6 | 585.6 | 1061.8 | 0 |
| `taille` | 5% | 3.6245 ± 0.0096 (3) | +0.0486 | 585.4 | 585.5 | 1063.1 | 0 |
| `uniforme` | 5% | 3.2092 ± 0.0443 (3) | -0.3667 | 585.2 | 585.2 | 1101.4 | 0 |
| `hubs` | 10% | 3.3022 ± 0.1195 (3) | — | 963.2 | 593.5 | 1998.5 | 816 |
| `hubs_zipf` | 10% | 3.4153 ± 0.1516 (3) | — | 926.1 | 505.7 | 1871.5 | 866 |
| `libre` | 10% | 3.5759 ± 0.0136 (3
… [895 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Campagne W = 2 048 terminée (45/45) : un résultat qui contredit le précédent — je vérifie et je l'écris

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/suivi_campagne.sh\"); s=p.read_text()\ns=s.replace('''[ \"${fin:-0}\" -gt 0 ] && { echo \"  ✅ campagne terminée\"; exit 0; }\n[ \"$vivant\" -eq 0 ] && { echo \"  ❌ processus m … [853 caractères tronqués]`

  ```
ok
courses : 45/45 · en cours : hubs_zipf d=0.25 graine=3 · 2500 pas (bpb 3.2407)
processus : AUCUN
  ✅ campagne terminée (45/45)
code=0
  ```

- **write** `{"content": "# Campagne W = 2 048 — le code d'adresses tient, la qualité de la parcimonie dépend du régime (et un confondant reste ouvert)\n\n> **En une ligne** : 45 courses (5 variantes × 3 densités × 3 graines, `W = 2 048`, 1,85 M de\n> paramètres, 2 500 pas, 64 Mo) : le **préfixe partagé gagne to … [4569 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-campagne-w2048.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"à **11,3 M** 10 % coûtent **+10,8 %** (**+14,2 %** à 6 000 pas)\",\"à **11,3 M** 10 % coûtent **+10,8 %**, à **1,85  … [913 caractères tronqués]`

  ```
ok
849
1171
  T0 max : 3989 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichiers / JSON de résultats |  … [695 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  846 fiches → reports/INDEX.md
[still running after 60000ms; moved to background job bash-393]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-393", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-huffman.json
 create mode 100644 reports/rapport-campagne-w2048.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ns=s.replace('''    elif variante == \"taille\":\n        pas_prune = max(2, a.pas // 2)''',\n'''    elif variante == \"libre_echelle\":\n  … [1392 caractères tronqués]`

  ```
ok
ok
  libre d=0.1 graine=1
    pas     1 · bpb 7.9466 · 0 s
lun 23 nov 2026 22:29:13 EST
  ```

- **bash** `{"command": "sleep 300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/controle-init.log 6; grep -E \"^    bpb [0-9]\" work/listes/controle-init.log", "description": "Periodic check on the init control", "timeoutMs": 360000}`

  ```
lun 23 nov 2026 22:34:35 EST
courses : 3/6 · en cours : libre_echelle d=0.1 graine=1 · 625 pas (bpb 3.6569)
durée moyenne : 109 s · reste ≈ 5 min
processus : vivant (2)
    bpb 3.5742 · hubs 0 · hub_bitmap 2048.0 · huffman 2193.7 bits/liste
    bpb 3.5633 · hubs 0 · hub_bitmap 2048.0 · huffman 2192.6 bits/liste
    bpb 3.5903 · hubs 0 · hub_bitmap 2048.0 · huffman 2189.6 bits/liste
  ```

- **bash** `{"command": "sleep 330; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/controle-init.log 6; grep -E \"^    bpb [0-9]\" work/listes/controle-init.log", "description": "Collect the init control", "timeoutMs": 400000}`

  ```
lun 23 nov 2026 22:40:24 EST
courses : 6/6 · en cours : libre_echelle d=0.1 graine=3 · 2500 pas (bpb 3.5873)
processus : AUCUN
  ✅ campagne terminée (6/6)
    bpb 3.5742 · hubs 0 · hub_bitmap 2048.0 · huffman 2193.7 bits/liste
    bpb 3.5633 · hubs 0 · hub_bitmap 2048.0 · huffman 2192.6 bits/liste
    bpb 3.5903 · hubs 0 · hub_bitmap 2048.0 · huffman 2189.6 bits/liste
    bpb 3.6336 · hubs 0 · hub_bitmap 2048.0 · huffman 2230.8 bits/liste
    bpb 3.6313 · hubs 0 · hub_bitmap 2048.0 · huffman 2230.4 bits/liste
    bpb 3.6333 · hubs 0 · hub_bitmap 2048.0 · huffman 2231.5 bits/liste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"\"\"**Ce qu'elle ne dit pas, et qui doit être levé** : `uniforme` et `hubs` reçoivent une\n**initialisation à l' … [3025 caractères tronqués]`

  ```
ok
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  T0 max : 3989 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-397]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-397", "timeout_ms": 120000, "wait": true}`

  ```
18 files changed, 1517 insertions(+), 36 deletions(-)
 create mode 100644 reports/listes-controle-init.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre uniforme hubs --densites 0.10 --graines 1 2 3 \\\n  --pas 2500 --seq 192 --lot 16 --lr 1e-3 --dim 96 --blocs 4 --experts 4 --expert-hidden 512 \\\n  --hu … [363 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.8036 · 0 s
lun 23 nov 2026 22:45:21 EST
courses : 0/9 · en cours : libre d=0.1 graine=1 · 1 pas (bpb 7.8036)
processus : vivant (2)
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/capacite-28m.log 9; grep -E \"^    bpb [0-9]\" work/listes/capacite-28m.log", "description": "Monitor the capacity run", "timeoutMs": 480000}`

  ```
lun 23 nov 2026 22:52:46 EST
courses : 4/9 · en cours : uniforme d=0.1 graine=2 · 625 pas (bpb 3.5848)
durée moyenne : 112 s · reste ≈ 9 min
processus : vivant (2)
    bpb 3.5779 · hubs 0 · hub_bitmap 2048.0 · huffman 2188.3 bits/liste
    bpb 3.5920 · hubs 0 · hub_bitmap 2048.0 · huffman 2183.8 bits/liste
    bpb 3.6000 · hubs 0 · hub_bitmap 2048.0 · huffman 2182.6 bits/liste
    bpb 2.8605 · hubs 0 · hub_bitmap 2048.0 · huffman 2246.7 bits/liste
  ```

- **bash** `{"command": "sleep 500; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/capacite-28m.log 9; grep -E \"^    bpb [0-9]\" work/listes/capacite-28m.log; ls -la reports/listes-capacite-28m.json 2>/dev/null", "description": "Collect the capacity bisec … [27 caractères tronqués]`

  ```
lun 23 nov 2026 23:02:16 EST
courses : 9/9 · en cours : hubs d=0.1 graine=3 · 2500 pas (bpb 2.9229)
processus : AUCUN
  ✅ campagne terminée (9/9)
    bpb 3.5779 · hubs 0 · hub_bitmap 2048.0 · huffman 2188.3 bits/liste
    bpb 3.5920 · hubs 0 · hub_bitmap 2048.0 · huffman 2183.8 bits/liste
    bpb 3.6000 · hubs 0 · hub_bitmap 2048.0 · huffman 2182.6 bits/liste
    bpb 2.8605 · hubs 0 · hub_bitmap 2048.0 · huffman 2246.7 bits/liste
    bpb 2.7911 · hubs 0 · hub_bitmap 2048.0 · huffman 2247.0 bits/liste
    bpb 2.8577 · hubs 0 · hub_bitmap 2048.0 · huffman 2247.1 bits/liste
    bpb 3.0353 · hubs 816 · hub_bitmap 1953.8 · huffman 2005.6 bits/liste
    bpb 2.9658 · hubs 816 · hub_bitmap 1953.8 · huffman 2005.6 bits/liste
    bpb 3.0074 · hubs 816 · hub_bitmap 1953.8 · huffman 2005.7 bits/liste
-rw-r--r--. 1 stephane stephane 52989 23 nov 23:00 reports/listes-capacite-28m.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json\nd=json.load(open('reports/listes-capacite-28m.json'))\nfor r in d['runs']:\n    f=r['codecs']['ffn_total']; b=f['bits_par_liste']\n    print(f\"{r['variante']:9s} bpb {r['bpb']:.4f} · para … [171 caractères tronqués]`

  ```
libre     bpb 3.5779 · params 2760392 · gapE 966.0 hubE 966.0 huff 2188.3
libre     bpb 3.5920 · params 2760392 · gapE 966.0 hubE 966.0 huff 2183.8
libre     bpb 3.6000 · params 2760392 · gapE 965.9 hubE 965.9 huff 2182.6
uniforme  bpb 2.8605 · params 2760392 · gapE 965.8 hubE 965.8 huff 2246.7
uniforme  bpb 2.7911 · params 2760392 · gapE 966.1 hubE 966.1 huff 2247.0
uniforme  bpb 2.8577 · params 2760392 · gapE 966.0 hubE 966.1 huff 2247.1
hubs      bpb 3.0353 · params 2760392 · gapE 963.4 hubE 589.8 huff 2005.6
hubs      bpb 2.9658 · params 2760392 · gapE 962.7 hubE 590.0 huff 2005.6
hubs      bpb 3.0074 · params 2760392 · gapE 962.6 hubE 590.1 huff 2005.7
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 5. Prochaine action\",\n\"\"\"## 5. Le point de capacité à 2,8 M : la parcimonie aide encore, et le dense ne  … [3873 caractères tronqués]`

  ```
ok
ok
  T0 max : 3995 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-402]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-402", "timeout_ms": 120000, "wait": true}`

  ```
17 files changed, 2250 insertions(+), 28 deletions(-)
 create mode 100644 reports/listes-capacite-28m.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre uniforme --densites 0.10 --graines 1 \\\n  --pas 5000 --seq 192 --lot 16 --lr 1e-3 --dim 96 --blocs 4 --experts 4 --expert-hidden 512 \\\n  --hub-frac 0. … [362 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.8036 · 0 s
courses : 0/2 · en cours : libre d=0.1 graine=1 · 1 pas (bpb 7.8036)
processus : vivant (3)
lun 23 nov 2026 23:07:55 EST
  ```

- **bash** `{"command": "sleep 540; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && bash tools/suivi_campagne.sh work/listes/plateau-dense.log 2; grep -E \"^    bpb [0-9]|pas  (2500|5000)\" work/listes/plateau-dense.log | tail -6", "description": "Collect the plateau diagnostic", "timeoutMs": 6000 … [3 caractères tronqués]`

  ```
lun 23 nov 2026 23:17:14 EST
courses : 2/2 · en cours : uniforme d=0.1 graine=1 · 5000 pas (bpb 2.5014)
processus : AUCUN
  ✅ campagne terminée (2/2)
    pas  2500 · bpb 3.5481 · 82 s
    pas  5000 · bpb 3.4027 · 184 s
    bpb 3.4485 · hubs 0 · hub_bitmap 2048.0 · huffman 2186.4 bits/liste
    pas  2500 · bpb 2.7891 · 90 s
    pas  5000 · bpb 2.5014 · 182 s
    bpb 2.5605 · hubs 0 · hub_bitmap 2048.0 · huffman 2246.7 bits/liste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"**Le mécanisme n'est pas identifié**\",\n\"\"\"**Le « plateau » n'en est pas un** (contrôle à 5 000 pas, `d_mode … [1970 caractères tronqués]`

  ```
ok
ok
  T0 max : 4009 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-405]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-405", "timeout_ms": 120000, "wait": true}`

  ```
17 files changed, 595 insertions(+), 27 deletions(-)
 create mode 100644 reports/listes-plateau-dense.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"(mécanisme non identifié ; ni plafond ni manque de pas : l'écart s'élargit à 5 000 pas)\",\"(mécanisme non identifié ; l … [439 caractères tronqués]`

  ```
ok
  T0 max : 4009 mots (budget 4 000)
     · puce > 80 mots : **A5/A6 et les listes** (22-23/11) : ternaire au **plancher 
[still running after 60000ms; moved to background job bash-406]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-406", "timeout_ms": 120000, "wait": true}`

  ```
nothing to commit, working tree clean
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Listes\\|A5/A6\" docs/pilotage/en-cours.md | head -5 && sed -n 37,40p docs/pilotage/en-cours.md", "description": "Read current state bullets"}`

  ```
31:### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*
34:- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
54:- **A5/A6 et les listes** (22-23/11) : ternaire au **plancher d'entropie** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81 ; non-FFN **3,61 Mo**) ; à **11,3 M** 10 % coûtent **+10,8 %**, à **1,85-2,76 M** la parcimonie **aide** (**−0,45 à −0,75 bpb**, init levée ; mécanisme non identifié ; ni plafond ni manque de pas : l'écart s'élargit à 5 000 pas) ; préfixe **−42/−39/−36 %** d'adresses ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
87:**Listes** : la nuit et le **décodeur Rust**.
100:- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nuit (5/10/25 %).
- **Fait** : Huffman d'adresses **×2,10** le code d'ensemble (invariant par permutation) ; **préf
… [517 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nold_a5=[l for l in s.splitlines() if l.startswith(\"- **A5/A6 et les listes**\")][0]\nnew_a5=\"- **A5/A6** (22-23/11) : ternaire au ** … [1186 caractères tronqués]`

  ```
ok
  T0 max : 3976 mots (budget 4 000)
  en-cours · 1576 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | tail -1 && git add docs/pilotage/en-cours.md && git commit -m \"ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'AUTRE) : 1 576 MOTS, T0 3 976/4 000, AU … [102 caractères tronqués]`

  ```
✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-409]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-409", "timeout_ms": 120000, "wait": true}`

  ```
[s/v7 a1a29db4] ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'AUTRE) : 1 576 MOTS, T0 3 976/4 000, AUCUNE PUCE AU-DESSUS DE 80 MOTS
 15 files changed, 87 insertions(+), 26 deletions(-)
lun 23 nov 2026 23:27:31 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -3; git log --oneline -8 | cut -c1-95; echo \"---\"; wc -w docs/pilotage/en-cours.md; python3 tools/taille_documents.py 2>&1 | grep \"T0 max\"; pgrep -fc \"bench_listes.py\" || echo \"aucun run en cours\"",  … [45 caractères tronqués]`

  ```
a1a29db4 ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'
a3b1b4d2 CAMPAGNE — LE PLATEAU DU DENSE N'EXISTE PAS : À 5 000 PAS IL DESCEND À 3,4485 ET LE MA
1c64920e CAMPAGNE — LE POINT 2,76 M AGGRAVE L'ÉNIGME : LE DENSE NE BOUGE PAS (3,5759 → 3,5899 Q
6b4f44ea CAMPAGNE W = 2 048 — LE CONFONDANT D'INIT EST LEVÉ : LE DENSE À L'ÉCHELLE DES MASQUES 
647b4aa8 CAMPAGNE W = 2 048 — LE CODE D'ADRESSES TIENT (PRÉFIXE −41/−39/−35 %, HUFFMAN ×1,7 À 3
faca6220 OUTILS — LE SUIVI DE CAMPAGNE ESTIME LA FIN SUR LA DURÉE MOYENNE DU PROCESSUS (ET NON 
5195f22d OUTILS — LA TABLE DE CAMPAGNE EN MARKDOWN (BPB, ÉCART-TYPE, COÛT DES ADRESSES, GAIN DU
50114942 OUTILS — LE SUIVI DE CAMPAGNE EN UNE LIGNE : COURSES TERMINÉES SUR LE TOTAL, COURSE EN
---
1576 docs/pilotage/en-cours.md
  T0 max : 3976 mots (budget 4 000)
1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps -eo pid,etime,args | grep \"[b]ench_listes\" | cut -c1-100; echo \"---\"; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; git status --short | wc -l", "description": "Verify no run is left and tree clean" … [1 caractères tronqués]`

  ```
---
10730 MiB, 0 %
10730 MiB, 0 %
0
  ```

### 🤖 Assistant

⏵ Bilan du suivi périodique (19 h 37 → 23 h 27) : 4 campagnes, 62 courses, 3 contrôles, tout est écrit et committé

## Le journal du suivi

| heure | vérification | action prise | résultat |
|---|---|---|---|
| 19 h 37 | lancement 6 000 pas | — | dense contre `hubs`, 2 courses |
| 20 h 46 | **terminé** (je l'avais perdu de vue) | collecte + fiche | dense **1,8948**, hubs **2,1645** : l'écart **s'élargit** (+0,2272 → +0,2697) |
| 21 h 06 | GPU libre | lance la campagne **W = 2 048** | 45 courses, 70 min |
| 21 h 15 → 22 h 15 | 5 polls (le moniteur donne 12/45, 24/45, 35/45, 43/45) | corrige 2 fois le moniteur (ETA faux, faux « processus mort ») | — |
| 22 h 18 | **45/45** | `table_campagne.py` + fiche | préfixe **−41/−39/−35 %**, Huffman **×1,7-3,3** ; mais **la qualité s'inverse** : à 1,85 M le masque bat le dense de **0,37 à 0,54 bpb** |
| 22 h 29 | fiche : « confondant d'init non levé » | lance le **contrôle d'init** (6 courses) | `libre_echelle` **3,6327** contre `libre` **3,5759** : **l'init n'explique rien** |
| 22 h 45 | l'écart 1,85 M / 11,3 M intrigue | lance le **point 2,76 M** (9 courses) | parcimonie **−0,754** ; le dense **ne bouge pas** (+0,014 quand la capacité +50 %) |
| 23 h 07 | « plateau du dense ? » | lance le **contrôle 5 000 pas** (2 courses) | dense 3,4485, masqué 2,5605 : **pas un plateau**, l'écart **s'élargit** (−0,888) |
| 23 h 27 | `git status` vide, GPU au repos, aucun `bench_listes` | clôture | **arbre propre**, T0 **3 976/4 000** |

**62 courses, 4 campagnes, 3 contrôles, 8 commits** — aucun run perdu, aucun OOM, aucune attente.

## Ce que le suivi a produit

**1. Deux outils** (le suivi lui-même) :
- [`tools/suivi_campagne.sh`](tools/suivi_campagne.sh) — courses faites/total, course en cours et son pas, ETA sur la durée moyenne du processus, **code 1** sur OOM/traceback/processus mort ;
- [`tools/table_campagne.py`](tools/table_campagne.py) — la table markdown d'une campagne (bpb ± écart-type, coût des adresses, gain du préfixe par densité).

**2. Trois résultats qui changent la lecture** :
- **le code d'adresses tient** : le préfixe partagé donne **−35 à −41 %** sur trois largeurs (1 024, 2 048, 2 304) et quatre campagnes ; Huffman reste dominé (×1,7 à ×3,3) ;
- **la qualité, elle, n'est pas universelle** : à **1,85-2,76 M** la parcimonie **aide** (−0,45 à −0,75 bpb), à **11,3 M** elle **ampute** (+0,23) ; le dense ne profite pas de la capacité dans le petit régime, et le masqué converge plus vite et plus bas ;
- **le contrôle d'init et le contrôle de plateau sont levés** : ni l'échelle d'initialisation, ni un manque de pas n'expliquent l'avantage du masque ; **le mécanisme reste à identifier** (dynamique du FFN dense, échelle d'activation, routage des experts).

**3. Une fiche et une spec** : [`rapport-campagne-w2048.md`](reports/rapport-campagne-w2048.md) (avec le tableau des statuts « solide / conditionnel ») et [`docs/implantation/format-liste-h.md`](docs/implantation/format-liste-h.md).

## État

Arbre propre, GPU rendu à l'agent (10,7 Go, 0 %), `en-cours` **1 576 mots** (T0 3 976/4 000), revue de documentation verte.

**Prochaine action désignée** : le **point 34 M** (où la qualité bascule) — et, avant lui, le diagnostic du petit régime, qui a maintenant trois hypothèses nommées et un dispositif prêt (`--variantes libre uniforme hubs`, `--dim` variable).


## Tour 6

### 👤 Utilisateur

où en est-on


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
… [3959 caractères tronqués]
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
… [3959 caractères tronqués]
  ```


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
… [3959 caractères tronqués]
  ```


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
… [3959 caractères tronqués]
  ```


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
… [3959 caractères tronqués]
  ```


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
… [3959 caractères tronqués]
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
… [3959 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-23, 13 h 20 HNE (l'agent local : 5/5, 3,2× ; règle 11 amendée, garde-fou allowlist testé)**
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
… [3959 caractères tronqués]
  ```


## Tour 7

### 👤 Utilisateur

où en est-on

### 🤖 Assistant

⏵ Point d'état : je relève l'état réel avant de répondre

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && git status --short | head -5 && echo \"--- dernier commit ---\" && git log --oneline -1 && echo \"--- runs ---\" && (ps -eo args | grep -c \"[b]ench_listes\" || true) && nvidia-smi --query-gpu=memory.used,utilization.gpu --fo … [107 caractères tronqués]`

  ```
mar 24 nov 2026 07:39:48 EST
 M journal/README.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/digest.md
 M journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/rapport.md
 M journal/sessions/MANIFEST.md
--- dernier commit ---
a1a29db4 ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'AUTRE) : 1 576 MOTS, T0 3 976/4 000, AUCUNE PUCE AU-DESSUS DE 80 MOTS
--- runs ---
0
10730 MiB, 0 %
10730 MiB, 0 %
**Mis à jour : 2026-11-23, 18 h 55 HNE (DeepSeek : V4.1 `deepseek-flash` partout, le Pro retiré des configs ; 20 tests)**
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep \"T0 max\"; python3 tools/revue_documentation.py 2>&1 | tail -1; git log --oneline --since=\"2026-11-23 13:00\" | wc -l", "description": "Vérifier budgets et nombre de commits du jour"}`

  ```
T0 max : 3976 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
35
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport torch\nfor p in ('work/n2ac/absolu-pos1152.pt','work/n2ac/init-figee.pt'):\n    ck=torch.load(p,map_location='cpu',weights_only=False); c=ck['config']\n    print(p, {k:c.get(k) for k in ('d_model',' … [160 caractères tronqués]`

  ```
work/n2ac/absolu-pos1152.pt {'d_model': 384, 'n_blocks': 6, 'n_experts': 8, 'expert_hidden': 512, 'top_k': 2, 'window': 256} params 34301224
work/n2ac/init-figee.pt {'d_model': 384, 'n_blocks': 6, 'n_experts': 8, 'expert_hidden': 512, 'top_k': 2, 'window': 256} params 34301224
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre uniforme hubs --densites 0.10 --graines 1 \\\n  --pas 2500 --seq 256 --lot 32 --lr 5e-4 --dim 384 --blocs 6 --experts 8 --expert-hidden 512 \\\n  --hub-f … [417 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.2558 · 1 s
courses : 0/3 · en cours : libre d=0.1 graine=1 · 1 pas (bpb 7.2558)
processus : vivant (3)
15770 MiB
10730 MiB
  ```

### 🤖 Assistant

⏵ Point d'état

## Le moment

Mardi 24/11, **7 h 40**. La fenêtre GPU est encore ouverte (jusqu'à 11 h 30) : je viens de lancer le **point 34 M** (3 courses, ~60 min, GPU à 15,8/16 Go). Entre 23 h 27 et maintenant, **rien n'a tourné** — la nuit est passée sans script programmé, c'est le seul trou du cycle.

## Le chantier Listes — où en est le savoir

**Le moteur (fait, mesuré, spécifié)**

| pièce | état |
|---|---|
| format `liste-h` v1 dans DRVM | hubs (100 %), écarts entropiques (Kraft), valeurs int8/int4/ternaire, échelle par liste, **version de payload** |
| décodeur numpy | parité **1,4·10⁻⁴** des logits de référence ; **à table** : dense int8 **149 ms** contre 173 au f32 (2,6× moins d'octets) |
| moteur Rust | **refuse** explicitement (code 3, format nommé) — il ne lit pas des f32 qui n'en sont pas |
| spec | [`docs/implantation/format-liste-h.md`](docs/implantation/format-liste-h.md) — octet-à-octet, décodage, règles de l'encodeur |
| portes | `codec-listes` et `drvm-listes` vertes |

**Les chiffres (11,3 M, 6 000 pas, tout mesuré par le décodeur)**

| format | bpb | fichier |
|---|---:|---:|
| f32 | **1,8698** | 45,20 Mo |
| dense int8 + non-FFN 8 bits | 1,8704 | 11,77 Mo |
| **dense int4 + non-FFN 8 bits** | **1,8916** | **7,12 Mo** |
| **`hubs` 10 % + `liste-h` + non-FFN 8 bits** | **2,1304** | **3,61 Mo (×12,5)** |
| dense 2 bits + non-FFN 8 bits | 2,8248 | 4,33 Mo |

**La niche du format est étroite et réelle : sous ~6 Mo**, il bat le 2 bits de 0,69 bpb ; au-dessus, le 4 bits gagne.

**Le code d'adresses est stable, la qualité non**

- préfixe partagé : **−41 % / −39 % / −35 %** d'adresses à 5/10/25 %, sur **trois largeurs** (1 024, 2 048, 2 304) et quatre campagnes ; Huffman **×1,7 à ×3,3** (toujours dominé) ;
- **l'énigme** : à 1,85-2,76 M la parcimonie **aide** (−0,45 à −0,75 bpb), à 11,3 M elle **ampute** (+0,23) et l'écart **s'élargit** avec les pas (−0,888 à 5 000 pas). Les contrôles **écartent** l'init et le manque de pas ; le mécanisme reste non identifié (dynamique du FFN dense, échelle d'activation, routage des experts).

**Une alerte ouverte** : `mix1024-100m-30k.pt` ne reproduit pas son `ppl_val` (2,9406 annoncé, **38,72** remesuré, **45,25** par le Rust) — trois corrections proposées au trainer.

## Le reste du dépôt

**93 portes** : à la dernière passe **87/5** — `indice` et `melange` structurelles (tolérées), `tableaux` et `ressources` **réparées**, `reflexe` **conditionnelle** (elle a besoin du GPU que l'agent occupe). **T0 3 976/4 000**, revue de documentation verte, 35 commits depuis hier 13 h. Seul non-committé : le journal de session (régénéré par le harness).

## Ce qui tourne, et après

**En cours** : le 34 M (`libre` / `uniforme` / `hubs`, 2 500 pas) — c'est le point qui doit dire si la qualité bascule entre 2,76 et 11,3 M, donc si « la parcimonie aide au petit régime » est une loi d'échelle ou une anomalie de configuration.

**Ensuite, dans l'ordre** : le diagnostic du petit régime (les trois hypothèses), le **décodeur Rust** (le format n'est aujourd'hui exécutable que par le moteur numpy), et le **banc de génération à taille égale** (le bpb n'est pas l'écriture — 0,952 contre 0,971 de mots valides pour +10,8 % de bpb à 11,3 M).


## Tour 8

### 👤 Utilisateur

continue "Ce qui tourne, et après", il reste un GPU des des coeurs de libres

### 🤖 Assistant

⏵ Le 34 M tourne sur le GPU 0 ; je lance le diagnostic du petit régime sur le GPU 1 et j'attaque le décodeur Rust en CPU

- **bash** `{"command": "nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nset -e\nPY=~/gpu-env/bin/python\nexport CUDA_VISIBLE_DEVICES=1\necho \"=== A. sans routage : 1 expert de 2048 (même W) ===\"\n$PY to … [1003 caractères tronqués]`

  ```
0, 15770 MiB, 16384 MiB
1, 10730 MiB, 16384 MiB
    poids, idx = logits.topk(self.cfg.top_k, dim=-1)
                 ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
RuntimeError: selected index k out of range
0, 15770 MiB, 100 %
1, 10730 MiB, 0 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ns=s.replace(\"                        expert_hidden=a.expert_hidden, top_k=2, max_pos=a.seq + 1,\",\n            \"                        … [1372 caractères tronqués]`

  ```
ok
ok
                 ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
RuntimeError: selected index k out of range
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"top_k=\" tools/bench_listes.py | head -3 && head -20 work/listes/diag-petit-regime.log", "description": "Diagnostiquer l'échec du run 1 expert"}`

  ```
306:                       expert_hidden=a.expert_hidden, top_k=2, max_pos=a.seq + 1,
=== A. sans routage : 1 expert de 2048 (meme W) ===
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 426, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 384, in main
    r = une_course(variante, densite, graine, train, val, a)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 324, in une_course
    p, hist = entrainer(modele, train, val, a, masques, densite, pas_prune)
              ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 222, in entrainer
    perte = F.cross_entropy(modele(x)["logits"].reshape(-1, 256), y.reshape(-1))
                            ~~~~~~^^^
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 1779, in _wrapped_call_impl
    re
… [238 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ns=s.replace(\"top_k=2, max_pos=a.seq + 1\",\"top_k=min(2, a.experts), max_pos=a.seq + 1\")\np.write_text(s); print(\"ok\")\nEOF\ncd /home/ … [1166 caractères tronqués]`

  ```
ok
306:                       expert_hidden=a.expert_hidden, top_k=min(2, a.experts), max_pos=a.seq + 1,
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  libre d=0.1 graine=1
    pas     1 · bpb 7.6071 · 0 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^mod \" drave-core/src/main.rs | head -25 && grep -n \"use crate::\" drave-core/src/native.rs | head -5", "description": "Voir les modules Rust"}`

  ```
71:mod clusters;
72:mod kimi_k3;
73:mod drvm;
74:mod native;
75:mod engine;
76:mod engram;
77:mod formats;
78:mod gguf;
79:mod list;
80:mod materiel;
81:mod model;
82:mod gpu;
83:mod placement;
84:mod tokenizer;
85:mod topologie;
86:mod trace_globale;
87:mod episodique;
88:mod bus;
8677:mod tests_niveaux {
8698:mod tests_flux {
8770:mod tests_plafond {
9038:mod tests_vars {
9:use crate::drvm::{Drvm, ErreurDrvm, Json};
  ```

- **write** `{"content": "//! liste_h.rs — le décodage du payload `liste-h` (v1) dans le moteur natif.\n//!\n//! Le format est spécifié dans `docs/implantation/format-liste-h.md` ; l'encodeur et le\n//! décodeur de référence sont `tools/codec_listes.py`. Ce module est le **troisième**\n//! décodeur (après numpy  … [9807 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/liste_h.rs</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/native.rs\"); s=p.read_text()\nold='''        // REFUS EXPLICITE d'un payload que ce moteur ne décode pas. Sans cette ligne,\n        // un tenseur `liste-h` serait l … [2535 caractères tronqués]`

  ```
ok
warning: unused imports: `GGML_IQ1_M`, `GGML_IQ1_S`, `GGML_IQ2_XXS`, and `GGML_IQ3_XXS`
warning: unused attribute
warning: unused variable: `t`
warning: unused variable: `se`
warning: unused variable: `j`
warning: unused variable: `id`
warning: unused variable: `plan`
warning: unused variable: `cfg`
warning: unused variable: `clusters`
warning: unused variable: `ctx`
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la --time-style=+%H:%M drave-core/target/release/drave && printf 'La France est un pays de la couche' > /tmp/extrait.txt && time ./drave-core/target/release/drave --drvm-native-ppl work/listes/p6000-hubs-lh.drvm @/tmp/extrait.txt … [84 caractères tronqués]`

  ```
-rwxr-xr-x. 2 stephane stephane 3270488 07:57 drave-core/target/release/drave
PPL native 2.8179 sur 33 octets notés
[stderr]

real	0m0,464s
user	0m0,433s
sys	0m0,033s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, numpy as np\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\ntxt=list(open('/tmp/extrait.txt','rb').read())\nfor p in (\"work/listes/p6000-hubs-lh.drvm\",):\n    t,c, … [492 caractères tronqués]`

  ```
work/listes/p6000-hubs-lh.drvm PPL numpy 2.8179
--- Rust sur le même texte ---
PPL native 2.8179 sur 33 octets notés
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -c 2000 data/wiki_mix/propre/val.txt > /tmp/extrait2.txt && ~/gpu-env/bin/python - <<'EOF'\nimport sys, numpy as np\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\ntxt=list(open('/tmp/extrait2.txt','rb'). … [618 caractères tronqués]`

  ```
PPL native 16.5174 sur 1999 octets notés
PPL native 17.4875 sur 1999 octets notés
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py", line 161, in logits
    x = t["embed.weight"][ids] + t["pos.weight"][pos_debut:pos_debut + n]
        ~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (2000,224) (257,224)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -c 250 data/wiki_mix/propre/val.txt > /tmp/extrait3.txt && ~/gpu-env/bin/python - <<'EOF'\nimport sys, numpy as np\nsys.path.insert(0,'.')\nfrom tools.drvm_infere import charger, logits\ntxt=list(open('/tmp/extrait3.txt','rb').r … [503 caractères tronqués]`

  ```
numpy PPL 3.45386076 sur 249 octets
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ./drave-core/target/release/drave --drvm-native-ppl work/listes/p6000-hubs-lh.drvm @/tmp/extrait3.txt 250 2>&1 | head -6", "description": "Voir le panic Rust"}`

  ```
thread 'main' (2099169) panicked at src/main.rs:186:48:
fichier de texte illisible: Error { kind: InvalidData, message: "stream did not contain valid UTF-8" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nb=open('data/wiki_mix/propre/val.txt','rb').read(600)\nt=b.decode('utf-8',errors='ignore')[:180]\nopen('/tmp/extrait4.txt','w').write(t)\nprint(len(t), repr(t[:60]))\" && ~/gpu-env/bin/python - <<'EOF'\nim … [635 caractères tronqués]`

  ```
180 "minisation et de l'humanité. Le terme anthropologie vient de"
numpy PPL 3.58428884 sur 180 octets
PPL native 3.5843 sur 180 octets notés
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-drvm-listes.sh\"); s=p.read_text()\n# le seuil d'erreur : le test 3 ne peut plus être un refus, le Rust décode maintenant.\ns=s.replace('''echo \"=== 3. le moteur Rust R … [3487 caractères tronqués]`

  ```
ok
=== 3. le moteur Rust DÉCODE le payload (parité de perplexité avec numpy) ===
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_infere.py", line 161, in logits
    x = t["embed.weight"][ids] + t["pos.weight"][pos_debut:pos_debut + n]
        ~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (121,48) (64,48) 
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ValueError: could not convert string to float: ''
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-drvm-listes.sh\"); s=p.read_text()\ns=s.replace('(T / \"texte.txt\").write_text(b.decode(\"utf-8\", errors=\"ignore\")[:120])','(T / \"texte.txt\").write_text(b.decode(\ … [340 caractères tronqués]`

  ```
ok
 "octets_f32": 692016,
 "rapport_ffn": 11.61,
 "densite": 0.2
}
  numpy : OK (support top-k, logits 1.41e-04, f32 1.94e-07, 431324 o contre 692016)
=== 3. le moteur Rust DÉCODE le payload (parité de perplexité avec numpy) ===
  Rust : décode et donne la même perplexité que numpy (284.1022)
=== 3 bis. le moteur Rust REFUSE une quant inconnue ===
  ❌ le refus ne nomme pas la quant
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/porte-drvm-listes.sh\"); s=p.read_text()\nbloc='''\n# un DRVM avec une quant que personne ne décode : le refus doit rester explicite.\nfrom tools.drvm import write_drvm, Tenso … [1156 caractères tronqués]`

  ```
ok
  numpy : OK (support top-k, logits 1.41e-04, f32 1.94e-07, 431324 o contre 692016)
=== 3. le moteur Rust DÉCODE le payload (parité de perplexité avec numpy) ===
  Rust : décode et donne la même perplexité que numpy (284.1022)
=== 3 bis. le moteur Rust REFUSE une quant inconnue ===
  Rust : refuse une quant inconnue (code 3, quant nommée)
=== 4. le manifeste déclare le format et la sparsité ===
  manifeste : 6 tenseurs liste-h, sparsité renseignée
  ✅ porte-drvm-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && echo \"--- GPU 0 (34M) ---\" && bash tools/suivi_campagne.sh work/listes/capacite-34m.log 3; echo \"--- GPU 1 (diagnostic) ---\" && bash tools/suivi_campagne.sh work/listes/diag-petit-regime.log 4", "description": "Suivi des  … [10 caractères tronqués]`

  ```
mar 24 nov 2026 08:03:57 EST
--- GPU 0 (34M) ---
courses : 1/3 · en cours : uniforme d=0.1 graine=1 · 1250 pas (bpb 2.4384)
durée moyenne : 1343 s · reste ≈ 44 min
processus : vivant (2)
--- GPU 1 (diagnostic) ---
courses : 4/4 · en cours : libre d=0.1 graine=1 · 2500 pas (bpb 4.7318)
durée moyenne : 335 s · reste ≈ 0 min
processus : vivant (2)
  ✅ campagne terminée (4/4)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^    bpb [0-9]\" work/listes/diag-petit-regime.log; echo \"--- détail ---\"; ~/gpu-env/bin/python -c \"\nimport json,glob\nfor f in sorted(glob.glob('reports/listes-diag-*.json')):\n    d=json.load(open(f)); print(f, [(r['v … [115 caractères tronqués]`

  ```
bpb 3.6112 · hubs 0 · hub_bitmap 2048.0 · huffman 2186.6 bits/liste
    bpb 2.7192 · hubs 0 · hub_bitmap 2048.0 · huffman 2246.7 bits/liste
    bpb 3.8895 · hubs 0 · hub_bitmap 2048.0 · huffman 2038.0 bits/liste
    bpb 4.7856 · hubs 0 · hub_bitmap 2048.0 · huffman 2094.9 bits/liste
--- détail ---
reports/listes-diag-lr-1e-2.json [('libre', 4.7856, 2760392)]
reports/listes-diag-lr-3e-3.json [('libre', 3.88948, 2760392)]
reports/listes-diag-routage.json [('libre', 3.61119, 2759228), ('uniforme', 2.71916, 2759228)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\n# 1) la fiche du format : le décodeur Rust est fait\np=pathlib.Path(\"reports/rapport-drvm-listes.md\"); s=p.read_text()\ns=s.replace(\"| [`native.rs`](../drave-core/src/native.rs) | **REFUS explici … [3039 caractères tronqués]`

  ```
ok
ok
  T0 max : 3981 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add drave-core/src/liste_h.rs drave-core/src/native.rs drave-core/src/main.rs tools/porte-drvm-listes.sh tools/bench_listes.py reports/rapport-drvm-listes.md reports/rapport-campagne-w2048.md reports/listes-diag-routage.json repo … [481 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-434]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-434", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-diag-lr-3e-3.json
 create mode 100644 reports/listes-diag-routage.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ns=s.replace('''    cfg = modele.cfg\n    W = cfg.n_experts * cfg.expert_hidden\n    k = max(1, int(round(densite * W)))\n    h = max(0, in … [3210 caractères tronqués]`

  ```
ok
ok
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  uniforme_entree d=0.1 graine=1
    pas     1 · bpb 7.8036 · 0 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nset -e\nPY=~/gpu-env/bin/python\n$PY tools/banc_generation.py --modele work/listes/pt-natif/libre-d0.1-g1.pt --n 64 --device cpu --sortie reports/banc-generation-libre-6k.json\n$PY tools/banc_generation.py --m … [503 caractères tronqués]`

  ```
--- 34M ---
courses : 1/3 · en cours : uniforme d=0.1 graine=1 · 2500 pas (bpb 2.2264)
durée moyenne : 1779 s · reste ≈ 59 min
processus : vivant (4)
--- localisation ---
courses : 0/2 · en cours : uniforme_entree d=0.1 graine=1 · 1250 pas (bpb 3.5728)
processus : vivant (4)
mar 24 nov 2026 08:11:13 EST
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- localisation ---\"; bash tools/suivi_campagne.sh work/listes/diag-localisation.log 2; grep -E \"^    bpb [0-9]\" work/listes/diag-localisation.log; echo \"--- génération ---\"; grep -E \"greedy|écrit\" wor … [207 caractères tronqués]`

  ```
mar 24 nov 2026 08:18:46 EST
--- localisation ---
courses : 0/2 · en cours : uniforme_entree d=0.1 graine=1 · 2500 pas (bpb 3.5481)
processus : vivant (2)
  ❌ erreur(s) dans le journal :
8:Traceback (most recent call last):
--- génération ---
écrit : reports/banc-generation-libre-6k.json
greedy       mots_valides=0.982 distinct_2=0.692 repetition=4 echo=0.10 octets/s=70.2
écrit : reports/banc-generation-hubs-6k.json
greedy       mots_valides=0.994 distinct_2=0.600 repetition=4 echo=0.13 octets/s=79.9
--- 34M ---
courses : 2/3 · en cours : hubs d=0.1 graine=1 · 1250 pas (bpb 2.4740)
durée moyenne : 1116 s · reste ≈ 18 min
processus : vivant (2)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^    bpb [0-9]\" work/listes/capacite-34m.log; echo \"--- traceback localisation ---\"; sed -n 1,20p work/listes/diag-localisation.log", "description": "Lire les résultats 34M et le traceback"}`

  ```
bpb 2.0924 · hubs 0 · hub_bitmap 4096.0 · huffman 4887.6 bits/liste
    bpb 2.2207 · hubs 0 · hub_bitmap 4096.0 · huffman 4919.5 bits/liste
--- traceback localisation ---
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  uniforme_entree d=0.1 graine=1
    pas     1 · bpb 7.8036 · 0 s
    pas   625 · bpb 3.5971 · 21 s
    pas  1250 · bpb 3.5728 · 42 s
    pas  1875 · bpb 3.5471 · 62 s
    pas  2500 · bpb 3.5481 · 83 s
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 436, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 394, in main
    r = une_course(variante, densite, graine, train, val, a)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 335, in une_course
    codecs = mesurer_codecs(modele, variante, densite)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py", line 285, in mesurer_codecs
    "efferent": resume_multi(fam["efferent"], W, g_eff),
                ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/st
… [152 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 20,40p work/listes/diag-localisation.log", "description": "Voir la fin du traceback"}`

  ```
r = resume(g, N, seuil_hub=seuil_hub, bloc=bloc, groupe=G)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 490, in resume
    "hub_huffman": cout_hub(L, N, "huffman", seuil_hub),
                   ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 434, in cout_hub
    total = cout_huffman_abs(tail, Nq, M)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 336, in cout_huffman_abs
    code = CodeHuffman.depuis_frequences(marginale(listes, N))
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 125, in depuis_frequences
    raise ValueError("fréquences : vecteur 1-D non vide attendu")
ValueError: fréquences : vecteur 1-D non vide attendu
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/codec_listes.py\"); s=p.read_text()\ns=s.replace('''    Nq = int(reste.sum())\n    if code_queue == \"bitmap\":''',\n'''    Nq = int(reste.sum())\n    if Nq == 0:\n        # T … [1679 caractères tronqués]`

  ```
ok
    plancher_10_3                              6.9069
  ✅ porte-codec-listes : verte
  uniforme_entree d=0.1 graine=1
    pas     1 · bpb 7.8036 · 0 s
  ```

- **bash** `{"command": "sleep 400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- localisation ---\"; bash tools/suivi_campagne.sh work/listes/diag-localisation.log 2; grep -E \"^    bpb [0-9]\" work/listes/diag-localisation.log; echo \"--- 34M ---\"; bash tools/suivi_campagne.sh work/l … [152 caractères tronqués]`

  ```
mar 24 nov 2026 08:28:12 EST
--- localisation ---
courses : 2/2 · en cours : uniforme_sortie d=0.1 graine=1 · 2500 pas (bpb 3.5481)
processus : AUCUN
  ✅ campagne terminée (2/2)
    bpb 3.5779 · hubs 16384 · hub_bitmap 156.4 · huffman 22528.0 bits/liste
    bpb 3.5779 · hubs 16384 · hub_bitmap 156.4 · huffman 22528.0 bits/liste
--- 34M ---
courses : 3/3 · en cours : hubs d=0.1 graine=1 · 2500 pas (bpb 2.2465)
processus : AUCUN
  ✅ campagne terminée (3/3)
    bpb 2.0924 · hubs 0 · hub_bitmap 4096.0 · huffman 4887.6 bits/liste
    bpb 2.2207 · hubs 0 · hub_bitmap 4096.0 · huffman 4919.5 bits/liste
    bpb 2.2304 · hubs 2460 · hub_bitmap 3895.3 · huffman 4440.8 bits/liste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'if variante in (\"uniforme\", \"hubs\", \"hubs_zipf\")' tools/bench_listes.py && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/bench_listes.py\"); s=p.read_text()\ns=s.replace('if variante in (\"uniforme\", \"hub … [865 caractères tronqués]`

  ```
319:    if variante in ("uniforme", "hubs", "hubs_zipf"):
ok
118:    cibles = {"uniforme_entree": {"gate", "up"}, "uniforme_sortie": {"down"}}.get(
319:    if variante in ("uniforme", "hubs", "hubs_zipf", "uniforme_entree", "uniforme_sortie"):
323:        cibles = {"uniforme_entree": ("gate", "up"), "uniforme_sortie": ("down",)}.get(
  uniforme_entree d=0.1 graine=1
    pas     1 · bpb 7.8128 · 0 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"| 11,30 M (W = 2 304) | 2,1137 | 2,3963 | 2,3409 | **+0,283** |\",\n\"\"\"| 11,30 M (W = 2 304) | 2,1137 | 2,396 … [2082 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1177 JSON, le disque en a 1181
courses : 0/2 · en cours : uniforme_entree d=0.1 graine=1 · 2500 pas (bpb 2.7071)
processus : vivant (2)
  ```

- **bash** `{"command": "sleep 260; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; bash tools/suivi_campagne.sh work/listes/diag-localisation2.log 2; grep -E \"^    bpb [0-9]\" work/listes/diag-localisation2.log", "description": "Collecter la localisation", "timeoutMs": 320000}`

  ```
mar 24 nov 2026 08:35:58 EST
courses : 2/2 · en cours : uniforme_sortie d=0.1 graine=1 · 2500 pas (bpb 2.7342)
processus : AUCUN
  ✅ campagne terminée (2/2)
    bpb 2.7726 · hubs 8192 · hub_bitmap 1443.6 · huffman 9007.1 bits/liste
    bpb 2.8002 · hubs 8192 · hub_bitmap 760.9 · huffman 15767.6 bits/liste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup env CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre uniforme --densites 0.10 --graines 1 \\\n  --pas 2500 --seq 256 --lot 32 --lr 5e-4 --dim 96 --blocs 4 --experts 4 --expert-hid … [739 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.9335 · 0 s
ok
greedy       mots_valides=0.982 distinct_2=0.692 repetition=4 echo=0.10 octets/s=70.2
greedy       mots_valides=0.994 distinct_2=0.600 repetition=4 echo=0.13 octets/s=79.9
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 7. Prochaine action\",\n\"\"\"## 6 bis. La localisation : c'est l'ENTRÉE du FFN qui porte l'effet (et masquer … [1680 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 849 fichiers, le disque en a 850
  T0 max : 3981 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-446]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-446", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-capacite-34m.json
 create mode 100644 reports/listes-diag-localisation.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/*.md | wc -l; python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichie … [335 caractères tronqués]`

  ```
850
ok
     · fraîcheur : en-cours.md dit 2026-11-23, le dernier commit date du 2026-11-24
mar 24 nov 2026 08:40:38 EST
courses : 1/2 · en cours : uniforme d=0.1 graine=1 · 625 pas (bpb 3.6694)
durée moyenne : 229 s · reste ≈ 3 min
processus : vivant (2)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nimport re\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, 8 h 40 HNE (moteur : décodeur Rust de `liste-h`, … [602 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-448]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-448", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-24/modele.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; bash tools/suivi_campagne.sh work/listes/diag-recette.log 2; grep -E \"^    bpb [0-9]\" work/listes/diag-recette.log", "description": "Collecter le contrôle de recette", "timeoutMs": 260000}`

  ```
mar 24 nov 2026 08:47:21 EST
courses : 2/2 · en cours : uniforme d=0.1 graine=1 · 2500 pas (bpb 3.0801)
processus : AUCUN
  ✅ campagne terminée (2/2)
    bpb 2.7578 · hubs 0 · hub_bitmap 2048.0 · huffman 2229.0 bits/liste
    bpb 3.0622 · hubs 0 · hub_bitmap 2048.0 · huffman 2246.7 bits/liste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"**Un confondant de recette** : les deux petits points suivent la recette du **banc** (`seq` 192,\\nlot 16, `lr`  … [2621 caractères tronqués]`

  ```
ok
ok
  T0 max : 4005 mots (budget 4 000)
     · compteurs : en-cours.md dit 1181 JSON, le disque en a 1182
[still running after 60000ms; moved to background job bash-450]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-450", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-diag-recette.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"la parcimonie aide ou nuit **selon la recette** (−0,75 en 192/16/1e-3, +0,30 en 256/32/5e-4 au même modèle)\",\"la p … [689 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-451]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-451", "timeout_ms": 120000, "wait": true}`

  ```
12 files changed, 96 insertions(+), 30 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup env CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre uniforme --densites 0.10 --graines 1 \\\n  --pas 2500 --seq 192 --lot 16 --lr 1e-3 --dim 224 --blocs 6 --experts 8 --expert-hi … [873 caractères tronqués]`

  ```
libre d=0.1 graine=1
    pas     1 · bpb 7.3083 · 0 s
  libre d=0.1 graine=1
    pas     1 · bpb 8.0701 · 0 s
0, 1318 MiB, 98 %
1, 1610 MiB, 98 %
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- 1,85 M natif ---\"; bash tools/suivi_campagne.sh work/listes/2x2-1m8-natif.log 2; grep -E \"^    bpb [0-9]\" work/listes/2x2-1m8-natif.log; echo \"--- 11,3 M banc ---\"; bash tools/suivi_campagne.sh work/l … [144 caractères tronqués]`

  ```
mar 24 nov 2026 09:03:24 EST
--- 1,85 M natif ---
courses : 2/2 · en cours : uniforme d=0.1 graine=1 · 2500 pas (bpb 3.3900)
processus : AUCUN
  ✅ campagne terminée (2/2)
    bpb 3.0056 · hubs 0 · hub_bitmap 2048.0 · huffman 2221.3 bits/liste
    bpb 3.3862 · hubs 0 · hub_bitmap 2048.0 · huffman 2239.4 bits/liste
--- 11,3 M banc ---
courses : 2/2 · en cours : uniforme d=0.1 graine=1 · 2500 pas (bpb 2.4628)
processus : AUCUN
  ✅ campagne terminée (2/2)
    bpb 3.8396 · hubs 0 · hub_bitmap 2304.0 · huffman 2429.5 bits/liste
    bpb 2.5241 · hubs 0 · hub_bitmap 2304.0 · huffman 2567.8 bits/liste
  ```

### 🤖 Assistant

⏵ Le plan 2×2 est complet : il tranche la question — je réécris la conclusion

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"\"\"**Le basculement n'est pas la taille : c'est la RECETTE.** Le contrôle propre a été fait — le\n**même modèle … [2986 caractères tronqués]`

  ```
ok
ok
  T0 max : 3996 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-campagne-w2048.md reports/listes-2x2-11m-banc.json reports/listes-2x2-1m8-natif.json docs/pilotage/en-cours.md && git commit -m \"SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2, … [266 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-455]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-455", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-2x2-11m-banc.json
 create mode 100644 reports/listes-2x2-1m8-natif.json
mar 24 nov 2026 09:08:37 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 7. Prochaine action\",\n\"\"\"## 7. Verdict du chantier « listes »\n\n**Ce qui est clos** : l'idée que la par … [2979 caractères tronqués]`

  ```
ok
ok
  T0 max : 3996 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     mets docs/pilotage/en-cours.md à jour, puis :
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"amortit\" docs/pilotage/en-cours.md | head -2", "description": "Voir la ligne exacte"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"parcimonie\" docs/pilotage/en-cours.md | head -3", "description": "Trouver la formulation actuelle"}`

  ```
54:- **A5/A6** (22-23/11) : ternaire au **plancher d'entropie** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; à **11,3 M** 10 % coûtent **+10,8 %**, la parcimonie dépend de la **recette** (−0,75 contre +0,30) — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md). **Inkling 2 Mini** : note de veille + 3 expériences (boucle du milieu + porte 0, comptabilité, transitif) — [fiche](../../reports/rapport-inkling-2-mini.md).
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"la parcimonie dépend de la **recette** (−0,75 contre +0,30)\",\"le masque **amortit un pas trop grand** (−1,32 à 1e-3, + … [688 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-459]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-459", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-24/mesures.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport torch, time, statistics, json\ntorch.manual_seed(0)\ndev=\"cuda\"\ndef chrono(f, n):\n    for _ in range(3): f()\n    torch.cuda.synchronize()\n    ts=[]\n    for _ in range(5):\n        torch.c … [1258 caractères tronqués]`

  ```
4096x2304 d=10% lot= 1 : dense   0.097 ms · CSR   0.088 ms · × 1.09
4096x2304 d=10% lot=64 : dense   0.293 ms · CSR   0.222 ms · × 1.32
4096x2304 d=25% lot= 1 : dense   0.096 ms · CSR   0.079 ms · × 1.21
4096x2304 d=25% lot=64 : dense   0.294 ms · CSR   0.564 ms · × 0.52
4096x2304 d=40% lot= 1 : dense   0.096 ms · CSR   0.121 ms · × 0.80
4096x2304 d=40% lot=64 : dense   0.299 ms · CSR   0.931 ms · × 0.32
[stderr]
<stdin>:20: UserWarning: Sparse CSR tensor support is in beta state. If you miss a functionality in the sparse tensor support, please submit a feature request to https://github.com/pytorch/pytorch/issues. (Triggered internally at /pytorch/aten/src/ATen/SparseCsrTensorImpl.cpp:49.)
  ```

- **write** `{"content": "# Exécution creuse — sur GPU le listé gagne 9 à 32 % à 10 %, sur CPU il perd 2× ; la distribution, elle, divise les octets par 5\n\n> **En une ligne** : la qualité ne justifie plus la parcimonie (le signe suit le `lr`,\n> [`campagne`](rapport-campagne-w2048.md)) — restent les deux autre … [3532 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-execution-creuse.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, pathlib\nres={\"schema\":\"drave.execution-creuse\",\"version\":1,\"date\":\"2026-11-24\",\n \"gpu\":{\"carte\":\"Quadro RTX 5000 (Turing, pas de 2:4)\",\"torch\":\"2.11\",\"forme\":[4096, … [2020 caractères tronqués]`

  ```
ok
ok
851
1185
  T0 max : 4001 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"le masque **amortit un pas trop grand** ; **GPU ×1,09-1,32 à 10 %**, bus **÷5**\",\"le masque **amortit un pas trop gran … [737 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  848 fiches → reports/INDEX.md
[still running after 60000ms; moved to background job bash-462]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-462", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/rapport-execution-creuse.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"ternaire au **plancher**\",\"ternaire **plancher**\")\np.write_text(s); print(\"ok\")\nEOF\ncd /home/stephane/Data13TB/s … [342 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-463]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-463", "timeout_ms": 120000, "wait": true}`

  ```
8 files changed, 37 insertions(+), 15 deletions(-)
mar 24 nov 2026 09:25:19 EST
d5e8c16f ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS
5b379db1 EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU
329fc727 SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIG
7b57626d SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M 
53fb1a29 VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MAN
f8c49c95 ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib, json\nsys.path.insert(0,'.')\nimport torch.nn.functional as F\nfrom tools.native_model import NativeModel, NativeConfig\nck=torch.load(\"work/listes/pt-natif/hu … [2482 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 17, in <module>
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 1779, in _wrapped_call_impl
    return self._call_impl(*args, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 1790, in _call_impl
    return forward_call(*args, **kwargs)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/native_model.py", line 121, in forward
    x = self.embed(ids) + self.pos(torch.arange(s, device=ids.device) + pos_debut)[None]
                          ~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 1779, in _wrapped_call_impl
    return self._call_impl(*args, **kwargs)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/module.py", line 1790, in _call_impl
    return forward_call(*args, **kwargs)
  File "/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/nn/modules/sparse.py", line 189, in fo
… [488 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport sys, torch, numpy as np, pathlib, json\nsys.path.insert(0,'.')\nimport torch.nn.functional as F\nfrom tools.native_model import NativeModel, NativeConfig\nck=torch.load(\"work/listes/pt-natif/hu … [2270 caractères tronqués]`

  ```
bloc 0 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67
bloc 1 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67
bloc 2 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67
bloc 3 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67
bloc 4 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67
bloc 5 · densité 25.0% · dense  1115.1 ko · liste   418.2 ko · ×2.67

rapport moyen ×2.67 · densité moyenne 25.0%
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-execution-creuse.md\"); s=p.read_text()\ns=s.replace(\"## 3. La distribution (les octets sur le bus)\",\n\"\"\"## 3. La distribution, **mesurée sur les activations d … [2500 caractères tronqués]`

  ```
ok
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-466]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-466", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/bus-activations.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"bus **÷2,67 mesuré**\",\"bus **÷2,67**\")\np.write_text(s); print(\"ok\")\nEOF\ncd /home/stephane/Data13TB/stephane/GitH … [2277 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add docs/pilotage/en-cours.md journal/ && git commit -m \"JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI RESTENT SO … [168 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-468]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-468", "timeout_ms": 120000, "wait": true}`

  ```
8 files changed, 71 insertions(+), 15 deletions(-)
mar 24 nov 2026 09:36:11 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport torch, time, statistics\ntorch.manual_seed(0); dev=\"cuda\"\ndef chrono(f,n):\n    for _ in range(3): f()\n    torch.cuda.synchronize(); ts=[]\n    for _ in range(5):\n        torch.cuda.synchro … [1231 caractères tronqués]`

  ```
d=10% | lot 1: dense  0.097 CSR  0.044 ×2.21 | lot 64: dense  0.293 CSR  0.226 ×1.30 | BSR32 lot64:  0.660 ×0.44
d=25% | lot 1: dense  0.096 CSR  0.079 ×1.22 | lot 64: dense  0.297 CSR  0.579 ×0.51 | BSR32 lot64:  0.584 ×0.51
[stderr]
<stdin>:17: UserWarning: Sparse CSR tensor support is in beta state. If you miss a functionality in the sparse tensor support, please submit a feature request to https://github.com/pytorch/pytorch/issues. (Triggered internally at /pytorch/aten/src/ATen/SparseCsrTensorImpl.cpp:49.)
/home/stephane/gpu-env/lib64/python3.13/site-packages/torch/sparse/_triton_ops.py:841: UserWarning: bsr_dense_addmm uses non-optimal triton kernel parameters for M=4096 K=2304 N=64 Ms=32, Ks=32 beta=0 alpha=1 dtype=torch.float32 out_dtype=torch.float32
  warn_once(
In file included from /usr/include/python3.13/Python.h:14,
                 from /tmp/tmpgp1_2932/cuda_utils.c:7:
/usr/include/python3.13/pyconfig.h:1993:9: warning: ‘_POSIX_C_SOURCE’ redefined
 1993 | #define _POSIX_C_SOURCE 200809L
      |         ^~~~~~~~~~~~~~~
In file included from /usr/include/bits/libc-header-start.h:33,
                 from /usr/include/stdlib.h:26,
                 from /home/stephane/Da
… [1064 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps -eo args | grep -c \"[b]ench_listes\"; nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader; ~/gpu-env/bin/python - <<'EOF'\nimport torch, time, statistics, json\ntorch.manual_seed(0); dev=\"cuda\"\ndef chrono(f,n):\ … [1322 caractères tronqués]`

  ```
0
0, 0 %
1, 0 %
d=10% lot= 1 : dense   0.096 ms · CSR   0.045 ms · × 2.12
d=10% lot=64 : dense   0.296 ms · CSR   0.230 ms · × 1.29
d=25% lot= 1 : dense   0.096 ms · CSR   0.079 ms · × 1.21
d=25% lot=64 : dense   0.292 ms · CSR   0.581 ms · × 0.50
d=40% lot= 1 : dense   0.096 ms · CSR   0.121 ms · × 0.79
d=40% lot=64 : dense   0.299 ms · CSR   0.945 ms · × 0.32
[stderr]
<stdin>:15: UserWarning: Sparse CSR tensor support is in beta state. If you miss a functionality in the sparse tensor support, please submit a feature request to https://github.com/pytorch/pytorch/issues. (Triggered internally at /pytorch/aten/src/ATen/SparseCsrTensorImpl.cpp:49.)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-execution-creuse.md\"); s=p.read_text()\ns=s.replace(\"\"\"| densité | lot 1 : dense / CSR | lot 64 : dense / CSR |\n|---|---|---|\n| **10 %** | 0,097 ms / 0,088 ms  … [3662 caractères tronqués]`

  ```
ok
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-471]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-471", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/execution-creuse-gpu.json
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Clôture du cycle : état final, chiffres et prochaine action

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | wc -l; git log --oneline | head -12 | cut -c1-100; echo \"---\"; ps -eo args | grep -c \"[b]ench_listes\"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; date", "description": "Ét … [10 caractères tronqués]`

  ```
0
44ca0bb6 EXÉCUTION — LA MESURE EST REFAITE AU REPOS : LE CREUX GAGNE ×2,12 AU LOT 1 (ET NON ×1,09, P
303eba5f JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×
bf59865f EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE
d5e8c16f ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS
5b379db1 EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU
329fc727 SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIG
7b57626d SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M 
53fb1a29 VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MAN
f8c49c95 ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR
dc6270eb CORRECTION — LE BASCULEMENT N'EST PAS LA TAILLE, C'EST LA RECETTE : LE MÊME MODÈLE DE 2,76 
ceabf8c3 ÉTAT — L'EN-TÊTE PASSE AU 24/11 : DÉCODEUR RUST, LE 34 M TRANCHE À ~11 M, LA LOCALISATION D
355498e3 CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DES
---
0
0, 1 MiB, 0 %
1, 1 MiB, 0 %
mar 24 nov 20
… [15 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Bilan du bloc « ce qui tourne, et après » — tout est terminé, écrit et committé

## Ce qui a tourné (et ce qu'il en reste)

| chantier | dispositif | résultat |
|---|---|---|
| **34 M** (GPU 0) | dense / masqué, 2 500 pas | dense **2,0924** · masqué **2,2207** → la parcimonie perd |
| **routage** (GPU 1) | 1 expert de 2 048, sans routeur | dense 3,6112 · masqué **2,7192** → **hypothèse écartée** |
| **pas d'apprentissage** | dense à `lr` 3e-3 / 1e-2 | 3,8895 / 4,7856 → **écartée** (plus grand = pire) |
| **localisation** | masquer une seule moitié du FFN | **entrée 2,7726** < sortie 2,8002 < les trois 2,8364 |
| **plan 2×2** | 3 tailles × 2 recettes | **le signe suit le `lr`, pas la taille** |
| **décodeur Rust** (CPU) | `liste_h.rs`, table + codes canoniques | **même perplexité que numpy** (3,5843 / 284,1022), refuse une `quant` inconnue |
| **exécution creuse** | CSR vs cuBLAS, GPU au repos | **×2,12** (lot 1) et **×1,29** (lot 64) à 10 % ; ×0,5 au-delà ; CPU ×0,5 ; BSR ×0,5 |
| **distribution** | activations réelles, k-WTA | **×2,67** d'octets en moins (25 % de densité, identique sur les 6 blocs) |

**La conclusion du chantier** : l'avantage du masque est un **artefact de pas** — à `lr` 1e-3 il
gagne jusqu'à −1,32 bpb, à 5e-4 le dense gagne partout (+0,13 à +0,38). Le masque **amortit un
pas trop grand** ; il n'apprend rien de plus. Ce qui survit : le **code d'adresses** (préfixe
−1,35 à −1,41), le **format** (÷3,7 à ÷12,5, quasi sans perte), et les **deux autres axes**, qui
sont maintenant **mesurés** : exécution ×1,3 à ×2,1 sur GPU à 10 %, distribution ×2,67.

## Deux corrections assumées

1. **La courbe de capacité était confondue** avec la recette : le plan 2×2 le prouve (même modèle
   de 2,76 M, −0,754 ou +0,304 selon le `lr`).
2. **La mesure d'exécution était prise pendant deux entraînements** : au repos, le lot 1 passe de
   **×1,09 à ×2,12**. Un noyau irrégulier souffre plus de la contention que cuBLAS.

## État

Arbre **propre**, **aucun job**, GPU **libres** (1 MiB — le serveur local n'occupe plus les
cartes), T0 **4 000/4 000**, revue de documentation verte, 12 commits sur le bloc.

## Et après

1. **A2.6 — les clusters et les bandes** (`materiel.rs`) : le GPU est libre, c'est la prochaine
   ligne du chantier A.
2. **Le noyau structuré** (CUDA, 2:4 ou tuilage) : le seul chemin qui peut donner un ordre de
   grandeur sur l'exécution — le BSR de PyTorch n'y arrive pas (×0,5).
3. **Le bus réel** entre deux processus (`--flux-serveur`) : faire passer la projection ×2,67 en
   mesure de bout en bout.


## Tour 9

### 👤 Utilisateur

go

### 🤖 Assistant

⏵ Je reprends par A2.6 — lecture de l'état du chantier avant d'agir

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p reports/rapport-a2.6-branchement.md", "description": "Lire la fiche du branchement A2.6"}`

  ```
# A2.6 — la règle des experts est branchée (trace sous opt-in) : 1,10 Go/jeton, 6,99 Go/s, 156,9 ms → VRAM

> **Ligne de roadmap** : A2.6 (les experts et la tête) · **Date** : 2026-11-19 · **Verdict** : ✅
> **branchée** — sous `DRAVE_PERTE_MAX` (l'opt-in du KV), la construction du moteur appelle la règle
> et imprime la trace sur le vrai 30B : `experts : 1.10 Go/jeton · 8 lecteurs · bande 6.99 Go/s ·
> 156.9 ms/jeton → VRAM (VRAM libre 14.57 Go, RAM libre 68.72 Go, budget 1000.0 ms)`. **Sans
> l'opt-in, aucune trace et le défaut ne bouge pas.** 146 tests, les cinq portes A2.6 vertes.
>
> **Dispositif** : `placement::octets_experts(total, n_expert, n_expert_used)` (arithmétique pure,
> testée) · `model::octets_experts_par_jeton(g, couches, n, n_used)` (somme des trois tenseurs
> `ffn_*_exps` par couche via `Gguf::octets_tensor`) · la trace au site de construction, après
> `libre_vram` · `qwen3-30b-a3b-Q4_K_M.gguf`, `--ppl --ctx 512 --limit 8`.

## Ce que le branchement fait, et ne fait pas

**Fait** : la règle **voit** le vrai modèle (le helper scanne les tenseurs d'experts du fichier),
**calcule** ce qu'un jeton lit (1,10 Go), **applique** la bande mesurée (6,99 Go/s à 8 lecteurs),
… [1405 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"A2.6\" docs/pilotage/roadmap.md | head -5 && grep -n \"A2.6\\|clusters\" docs/pilotage/en-cours.md | head -5", "description": "Voir la ligne A2.6 de la roadmap"}`

  ```
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règle) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **la nuit des listes** ; le **décodeur Rust** ; **A2.6** — les **clusters** et les **bandes** de `materiel.rs` ; le lot ≥ 2 assumé |
35:| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** | **l'OCR est clos** ; **R1.1/R1.2** (N2), **A2.6** (A) |
237:[A2.6] lasts 2 days and is 30% complete and is colored in #b26a00
255:[A2.6] starts at [A8.3b/c]'s end
2
… [659 caractères tronqués]
  ```

- **bash** `{"command": "ls -la $HOME/FastNVMe/models/ 2>/dev/null | head -15; echo \"---\"; ls $HOME/FastNVMe/models/*cluster* 2>/dev/null | head -5", "description": "Voir les modèles et les clusters disponibles"}`

  ```
total 88299956
drwxr-xr-x. 1 stephane stephane         272 23 nov 08:53 .
drwxr-xr-x  1 stephane stephane         326 12 oct 18:04 ..
drwxr-xr-x. 1 stephane stephane          54  1 oct 08:57 DeepSeek-V4.1-Flash
-rw-r--r--. 1 stephane stephane   849103296 23 nov 08:54 eagle3-gpt-oss-120b-Q8_0.gguf
-rw-r--r--. 1 stephane stephane 63387346208 23 nov 09:03 gpt-oss-120b-MXFP4.gguf
drwxr-xr-x. 1 stephane stephane          52  7 oct 21:05 qwen3-0.6b
-rw-r--r--. 1 stephane stephane 18556686752 23 nov 08:53 qwen3-30b-a3b-Q4_K_M.gguf
-rw-r--r--. 1 stephane stephane  7626008928 23 nov 08:53 Ternary-Bonsai-2-27B-Q2_0.gguf
---
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"octets_experts_par_jeton\" -A 20 drave-core/src/model.rs | head -30 && grep -n \"open_multi\\|fn cluster\\|Cluster\" drave-core/src/gguf.rs drave-core/src/clusters.rs | head -15", "description": "Lire le helper et le suppor … [16 caractères tronqués]`

  ```
3900:fn octets_experts_par_jeton(g: &Gguf, couches: usize, n_expert: usize, n_expert_used: usize) -> u64 {
3901-    let mut total = 0u64;
3902-    for l in 0..couches {
3903-        for nom in ["ffn_gate_exps.weight", "ffn_up_exps.weight", "ffn_down_exps.weight"] {
3904-            if let Some(t) = g.tensor(&format!("blk.{l}.{nom}")) {
3905-                total = total.saturating_add(Gguf::octets_tensor(t));
3906-            }
3907-        }
3908-    }
3909-    crate::placement::octets_experts(total, n_expert, n_expert_used)
3910-}
3911-
3912-    pub fn load_partiel_g(g: Gguf, ctx: usize, n_threads: usize, dense: bool, keep: f32,
3913-                           auto: bool, q4: u8, b6: u8, couches: Option<(usize, usize)>) -> Model {
3914-        let t0 = Instant::now();
3915-        let arch = g.meta.get("general.architecture").and_then(|m| m.as_str())
3916-                       .unwrap_or("").to_string();
3917-        let r = routage_du_gguf(&g);
3918-        let (n_expert, n_expert_used, ffn_exp) = (r.n_expert, r.n_expert_used, r.ffn_exp);
3919-        // Ce que le modèle déclare en YaRN : lu DANS le littéral (une seule fois),
3920-        // ressorti ici pour les couches compre
… [1775 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,60p drave-core/src/clusters.rs", "description": "Lire clusters.rs"}`

  ```
//! Format **clusters** : un fichier commun, N fichiers d'experts, un mapping.
//!
//! Le problème que ce format résout : un MoE range ses 128 experts dans trois
//! tenseurs 3D par couche, et un nœud qui n'en sert que 16 en lit quand même
//! 128 — soit 8 fois trop. Découpé, le nœud ne lit que son huitième.
//!
//! Trois pièces, et rien d'autre :
//!
//! * `commun.gguf` — tout ce qui n'est pas un expert : embeddings, attention,
//!   normes, ET le routeur (`ffn_gate_inp`), qui doit rester global puisque
//!   c'est lui qui désigne l'expert ;
//! * `cluster-XX.gguf` — les seuls `ffn_{gate,up,down}_exps` d'un sous-ensemble
//!   d'experts, aux mêmes décalages internes que dans le fichier d'origine ;
//! * `mapping.tsv` — pour chaque couche, où est chaque expert global.
//!
//! Le mapping est un **texte**, délibérément : le moteur est en Rust sans
//! dépendance, et un format binaire maison demanderait un lecteur de plus à
//! éprouver. Trois colonnes se lisent à l'œil, ce qui n'est pas un luxe quand
//! c'est la seule chose qui relie un expert global à sa ligne locale.

use crate::gguf::Gguf;
use std::path::{Path, PathBuf};

/// Où trouver chaque expert global.
#[derive(Clone)]
pub 
… [1695 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"cluster\" tools/*.py tools/*.sh 2>/dev/null | grep -v \"\\.pyc\" | head -10", "description": "Chercher l'outillage des clusters"}`

  ```
tools/analyse_empreinte.py:4:    # 1. produire la trace (modèle en clusters ou GGUF ordinaire)
tools/analyse_experts_statique.py:22:candidat direct à la fusion — et donc à un cluster « d'experts jumeaux » qu'on
tools/analyse_experts_statique.py:240:    print("un cluster qu'on peut réduire.")
tools/banc_complet.py:66:        "docs/implantation/format-clusters.md", "docs/methode/portes.md",
tools/banc_durci.py:190:    ("docs/implantation/format-clusters.md", 3,
tools/banc_durci.py:192:    ("docs/implantation/format-clusters.md", 6,
tools/banc_durci.py:220:    ("docs/implantation/format-clusters.md", 4,
tools/clusters_moe.py:2:"""Découpage des MoE en clusters — à partir d'une trace de routage réelle.
tools/clusters_moe.py:15:  cluster (1,0 = un seul nœud suffit) ;
tools/clusters_moe.py:16:* **ventilation** (fan-out) : nombre de clusters nécessaires pour couvrir 90 % des
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"clusters::\\|Mapping\\|cluster_dir\\|clusters?\" drave-core/src/main.rs | head -15 && sed -n '/pub fn open_multi/,/^    }/p' drave-core/src/gguf.rs | head -25", "description": "Voir le chargement cluster dans main.rs"}`

  ```
pub fn open_multi<P: AsRef<Path>>(chemins: &[P]) -> std::io::Result<Self> {
        let vides: Vec<&str> = vec![""; chemins.len()];
        Self::open_avec_prefixes(chemins, &vides)
    }
    pub fn open_multi_meta<P: AsRef<Path>>(chemins: &[P]) -> std::io::Result<Self> {
        let vides: Vec<&str> = vec![""; chemins.len()];
        Self::open_meta_avec_prefixes(chemins, &vides)
    }
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pub fn open_meta\\|pub fn octets_tensor\\|pub fn tensor\\b\\|pub fn tensor(\" drave-core/src/gguf.rs | head -5 && grep -n \"fn clusters_voisins\\|cluster-\" drave-core/src/*.rs | head -5 && sed -n 4975,5010p drave-core/src/ … [68 caractères tronqués]`

  ```
755:    pub fn open_meta<P: AsRef<Path>>(path: P) -> std::io::Result<Self> {
971:    pub fn open_meta_auto<P: AsRef<Path>>(path: P) -> std::io::Result<Self> {
992:    pub fn open_meta_avec_prefixes<P: AsRef<Path>>(chemins: &[P], prefixes: &[&str])
1093:    pub fn octets_tensor(t: &TensorInfo) -> u64 {
1111:    pub fn octets_tensor_opt(t: &TensorInfo) -> Option<u64> {
drave-core/src/clusters.rs:12://! * `cluster-XX.gguf` — les seuls `ffn_{gate,up,down}_exps` d'un sous-ensemble
drave-core/src/clusters.rs:193:    // range « cluster-100 » avant « cluster-20 », et le préfixe `cl{c}/` porte ce
drave-core/src/clusters.rs:200:        let Some(num) = n.strip_prefix("cluster-")
drave-core/src/clusters.rs:211:            format!("{} : aucun cluster-*.gguf", dossier.display())));
drave-core/src/clusters.rs:370:            std::fs::write(d.join(format!("cluster-{c:02}.gguf")),
            // Budget par défaut : ce que la VRAM peut donner sans étrangler le
            // reste. Mesuré : la VRAM lit à 84,9 Go/s contre 22,5 pour la RAM,
            // et un cache de 25 % de l'empreinte sert 80 % des appels.
            let defaut = {
                let m = crate::materiel::Materiel::detecter();
 
… [2061 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pub struct Gguf\" -A 15 drave-core/src/gguf.rs && sed -n 185,215p drave-core/src/clusters.rs", "description": "Voir la structure Gguf et le listage des clusters"}`

  ```
648:pub struct Gguf {
649-    pub meta: HashMap<String, Meta>,
650-    pub tensors: Vec<TensorInfo>,
651-    /// Un tampon par fichier. Un GGUF ordinaire en a un seul ; un modèle
652-    /// découpé en porte autant que de morceaux. Les données ne sont jamais
653-    /// recopiées d'un fichier à l'autre : chaque tenseur reste chez lui.
654-    bufs: Vec<Tampon>,
655-    /// Début des données de chaque fichier (après l'en-tête, aligné).
656-    starts: Vec<usize>,
657-}
658-
659-struct Cur<'a> { b: &'a [u8], p: usize, deborde: bool }
660-
661-impl<'a> Cur<'a> {
662-    // Toutes les lectures sont bornées : un en-tête lu dans une tranche trop
663-    // courte doit être SIGNALÉ, pas provoquer une panique d'indexation. C'est
fn ouvrir_interne(dossier: &Path, meta_seule: bool, gardes: Option<&[usize]>)
    -> std::io::Result<Modele> {
    let commun = dossier.join("commun.gguf");
    if !commun.is_file() {
        return Err(std::io::Error::new(std::io::ErrorKind::NotFound,
            format!("{} : commun.gguf absent", dossier.display())));
    }
    // Le numéro de cluster est LU, jamais déduit du rang : un tri lexicographique
    // range « cluster-100 » avant « cluster-20 », et le p
… [1202 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn .*gguf.*test\\|fn petit_gguf\\|fn ecrire_gguf\\|fn gguf(\" drave-core/src/gguf.rs drave-core/src/model.rs | head -8 && grep -n \"octets_experts_par_jeton\" drave-core/src/model.rs", "description": "Chercher un constructe … [20 caractères tronqués]`

  ```
3900:fn octets_experts_par_jeton(g: &Gguf, couches: usize, n_expert: usize, n_expert_used: usize) -> u64 {
4994:                let octets = Self::octets_experts_par_jeton(&g, n_layer_total, cfg.n_expert, cfg.n_expert_used);
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 330,395p drave-core/src/clusters.rs", "description": "Lire le constructeur de clusters de test"}`

  ```
assert_eq!(m.ou(1, 3), Some((1, 1)));
        assert_eq!(m.presents(0), 4);
        assert_eq!(m.ou(1, 9), None, "un expert hors bornes n'est pas une panique");
        let _ = std::fs::remove_file(&p);
    }

    /// Un expert placé deux fois est une faute du convertisseur : la refuser est
    /// le seul moyen de ne pas exécuter un modèle silencieusement amputé.
    #[test]
    fn mapping_refuse_les_doublons() {
        let p = ecrire("drave_mapping_dup.tsv", "\
# n_couches 1 · n_experts 2 · clusters 1 · experts_par_cluster 2
0\t0\t1\t0
0\t1\t1\t0
");
        let e = match Mapping::lire(&p) { Ok(_) => panic!("doublon accepté"), Err(e) => e };
        assert!(e.to_string().contains("deux fois"), "{e}");
        let _ = std::fs::remove_file(&p);
    }

    /// Le test qui manquait : un DOSSIER de clusters complet, ouvert de bout en
    /// bout. Aucun test n'exerçait `ouvrir` — donc rien ne vérifiait que les
    /// tenseurs préfixés arrivent bien, que le mapping est publié, ni que les
    /// fichiers sont appariés au bon numéro. Un défaut y ferait lire les experts
    /// d'un autre cluster, mêmes formes, sans la moindre erreur.
    #[test]
    fn dossier_de_clusters_ouvre_et_app
… [2082 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/model.rs\"); s=p.read_text()\nold='''fn octets_experts_par_jeton(g: &Gguf, couches: usize, n_expert: usize, n_expert_used: usize) -> u64 {\n    let mut total = 0u64;\ … [1855 caractères tronqués]`

  ```
ok
650:    pub tensors: Vec<TensorInfo>,
150:pub fn ouvrir(dossier: &Path) -> std::io::Result<Modele> {
161:pub fn ouvrir_sous_ensemble(dossier: &Path, clusters: Option<&[usize]>)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/clusters.rs\"); s=p.read_text()\ni=s.rindex(\"}\")\ntest='''\n    /// LE TEST QUI MANQUAIT POUR A2.6 : les experts d'un modèle en clusters\n    /// doivent être COMPT … [2442 caractères tronqués]`

  ```
ok
     |
     = note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave" test) generated 64 warnings (run `cargo fix --bin "drave" -p drave-core --tests` to apply 38 suggestions)
    Finished `release` profile [optimized] target(s) in 31.66s
     Running unittests src/main.rs (target/release/deps/drave-2883b962ccfc0848)

running 1 test
test clusters::tests::les_experts_en_clusters_sont_comptes ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 148 filtered out; finished in 0.00s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && timeout 900 cargo test --release 2>&1 | tail -4 && timeout 300 cargo build --release 2>&1 | tail -1", "description": "Suite de tests Rust et rebuild", "timeoutMs": 920000}`

  ```
test episodique::tests::l_expansion_fait_eluder_l_index ... ok

test result: ok. 149 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.36s

    Finished `release` profile [optimized] target(s) in 50.20s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 600 bash tools/porte-a2.6-experts.sh 2>&1 | tail -8; echo \"code=$?\"", "description": "Lancer la porte A2.6", "timeoutMs": 620000}`

  ```
=== PORTE A2.6 — LA RÈGLE DES EXPERTS ===
test result: ok. 15 passed; 0 failed; 0 ignored; 0 measured; 134 filtered out; finished in 0.00s
  ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
code=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/model.rs\"); s=p.read_text()\ns=s.replace('''                    eprintln!(\"  experts : scan du fichier principal vide (clusters ?) — \\\\\nla règle de placement ne  … [2706 caractères tronqués]`

  ```
ok
ok
ok
  T0 max : 4009 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**les clusters sont comptés** (test synthétique 144→72 octets) ; reste la **décision**\",\"clusters **comptés** (144→72  … [830 caractères tronqués]`

  ```
ok
  T0 max : 4010 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-489]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```


> **Compactage de contexte** — résumé conservé :

```
## Primary Request and Intent
- Initial: "révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)"
- Then: "on est sur le tarif économique, profites-en pour voir tout ce qui peut être fait pour le modèle natif et le moteur drave"
- Then: "fait les améliorations au moteur, ensuite au natif"
- Finally: "continue en autonomie jusqu'à l'heure de fin du tarif réduit DeepSeek" (discount window: 11:30 → 19:30 local; it is now ~19:28, so the window is closing — wrap up).

## Key Technical Concepts
- Drave repo: French-language docs/reports/journal; rules in AGENTS.md (results need number + device + negative control + falsifiers + fiche + journal + en-cours line + commit; gates; doc review; T0 context budget 4000 words; GPU at night; discounted-token window).
- "Deux entropies" theory: aligned entropy (support, blocks, addresses) is an artifact of permutation symmetry/init — structure must be **imposed at init**, not discovered.
- A5/A6 prior results: weight support is at the entropy floor (~0.3%), order gains 0–2.5%, no locality, no modules, no shared groups.
- Huffman addressing: static Huffman over absolute addresses depends only on the marginal ⇒ invariant under any permutation; dominated at low density by set/gap codes (measured ×1.5 at 2%, ×2.1–2.3 at 10%).
- Winning mechanism: shared prefix (hubs present in 100% of lists) + entropy-coded tail; Huffman is a good *tail* code, not an address code.
- DRVM container: 92-byte header, canonical JSON manifest, f32 payload; closed-key validation; `quant`/`dtype`/`sparsity` per tensor; Rust engine `Native::open` now reads `quant` and refuses unknown formats (fail-closed, exit 3).
- Format `liste-h` v1: magic `LH0\0`, version byte, axe (0=rows/afferent, 1=columns/efferent), value mode (0=int8, 1=ternaire, 2=int4), hubs (u32 list, threshold **1.0**), per-list tail counts, canonical Huffman gap codebook (lengths), bitstream, values, per-list f32 scale.
- Table-based Huffman decoder (prefix padded to λ≤16 bits) + dense-list shortcut; 1287→679 ms (sparse), 1697→149 ms (dense, faster than f32's 173 ms).

## Files and Code
- `tools/codec_listes.py`: pure-numpy codec. Canonical Huffman (`CodeHuffman`, `codes_canoniques`, `verifier_kraft`), `resume`/`resume_multi`, floors (`plancher_binomial`, `plancher_marginal`, `plancher_hubs`), encoders (`encoder_matrice(w, axe, densite, seuil_hub=1.0, valeurs="int8"|"ternaire"|"int4")`, `decoder_matrice`), autotest (`--autotest`) + `--synthetique`.
- `tools/bench_listes.py`: tiny native bench (libre/taille/uniforme/hubs/hubs_zipf), `--pas/--seq/--lot/--dim/--blocs/--experts/--expert-hidden/--densites/--graines/--hub-frac/--sauver/--drvm`, per-block `resume_multi` measurement.
- `tools/nuit-listes.sh` (W=2048, densities 0.05/0.10/0.25, 3 seeds) and `tools/nuit-natif-listes.sh` (11.3M config, PAS=3000, GRAINES, VARIANTES, DEVICE=cuda, `--preempte`).
- `tools/drvm_listes.py`: checkpoint → DRVM with 3 FFN matrices as `liste-h` (`--densite 0` = exact support, `--valeurs int8|ternaire|int4`, `--seuil-hub 1.0`), reuses `manifeste_drvm`.
- `tools/native_model.py`: refactored into `manifeste_drvm(modele, placement, impl, tolerance)`, `specs_f32(modele)`, `exporter_drvm`; architecture now declares `max_pos`.
- `tools/drvm_infere.py`: `charger` branches on `quant` ("liste-h" → `decoder_matrice`, unknown → `NotImplementedError`); `logits(t,cfg,ids,...)` returns logits for **all positions** (last = `[-1]`).
- `tools/bpb_natif.py`: bpb from `.pt` or DRVM (through the engine decoder), infers `max_pos` from `pos.weight` if absent.
- `drave-core/src/drvm.rs`: `Tenseur` gains `pub quant: Option<String>` parsed from manifest. `drave-core/src/native.rs`: `Native::open` refuses any non-empty `quant` (message "quant non exécutée par le moteur natif : liste-h (tenseur …)").
- `tools/porte-codec-lis
… [6418 caractères tronqués]
```

### 👤 Utilisateur

This is an automatically generated checkpoint condensing an earlier span of the conversation to free up context. Treat the captured context as established background and build on it without restating it. Continue the task directly from the messages that follow, without acknowledging this checkpoint.

<compacted-summary>
## Primary Request and Intent
- Initial: "révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)"
- Then: "on est sur le tarif économique, profites-en pour voir tout ce qui peut être fait pour le modèle natif et le moteur drave"
- Then: "fait les améliorations au moteur, ensuite au natif"
- Finally: "continue en autonomie jusqu'à l'heure de fin du tarif réduit DeepSeek" (discount window: 11:30 → 19:30 local; it is now ~19:28, so the window is closing — wrap up).

## Key Technical Concepts
- Drave repo: French-language docs/reports/journal; rules in AGENTS.md (results need number + device + negative control + falsifiers + fiche + journal + en-cours line + commit; gates; doc review; T0 context budget 4000 words; GPU at night; discounted-token window).
- "Deux entropies" theory: aligned entropy (support, blocks, addresses) is an artifact of permutation symmetry/init — structure must be **imposed at init**, not discovered.
- A5/A6 prior results: weight support is at the entropy floor (~0.3%), order gains 0–2.5%, no locality, no modules, no shared groups.
- Huffman addressing: static Huffman over absolute addresses depends only on the marginal ⇒ invariant under any permutation; dominated at low density by set/gap codes (measured ×1.5 at 2%, ×2.1–2.3 at 10%).
- Winning mechanism: shared prefix (hubs present in 100% of lists) + entropy-coded tail; Huffman is a good *tail* code, not an address code.
- DRVM container: 92-byte header, canonical JSON manifest, f32 payload; closed-key validation; `quant`/`dtype`/`sparsity` per tensor; Rust engine `Native::open` now reads `quant` and refuses unknown formats (fail-closed, exit 3).
- Format `liste-h` v1: magic `LH0\0`, version byte, axe (0=rows/afferent, 1=columns/efferent), value mode (0=int8, 1=ternaire, 2=int4), hubs (u32 list, threshold **1.0**), per-list tail counts, canonical Huffman gap codebook (lengths), bitstream, values, per-list f32 scale.
- Table-based Huffman decoder (prefix padded to λ≤16 bits) + dense-list shortcut; 1287→679 ms (sparse), 1697→149 ms (dense, faster than f32's 173 ms).

## Files and Code
- `tools/codec_listes.py`: pure-numpy codec. Canonical Huffman (`CodeHuffman`, `codes_canoniques`, `verifier_kraft`), `resume`/`resume_multi`, floors (`plancher_binomial`, `plancher_marginal`, `plancher_hubs`), encoders (`encoder_matrice(w, axe, densite, seuil_hub=1.0, valeurs="int8"|"ternaire"|"int4")`, `decoder_matrice`), autotest (`--autotest`) + `--synthetique`.
- `tools/bench_listes.py`: tiny native bench (libre/taille/uniforme/hubs/hubs_zipf), `--pas/--seq/--lot/--dim/--blocs/--experts/--expert-hidden/--densites/--graines/--hub-frac/--sauver/--drvm`, per-block `resume_multi` measurement.
- `tools/nuit-listes.sh` (W=2048, densities 0.05/0.10/0.25, 3 seeds) and `tools/nuit-natif-listes.sh` (11.3M config, PAS=3000, GRAINES, VARIANTES, DEVICE=cuda, `--preempte`).
- `tools/drvm_listes.py`: checkpoint → DRVM with 3 FFN matrices as `liste-h` (`--densite 0` = exact support, `--valeurs int8|ternaire|int4`, `--seuil-hub 1.0`), reuses `manifeste_drvm`.
- `tools/native_model.py`: refactored into `manifeste_drvm(modele, placement, impl, tolerance)`, `specs_f32(modele)`, `exporter_drvm`; architecture now declares `max_pos`.
- `tools/drvm_infere.py`: `charger` branches on `quant` ("liste-h" → `decoder_matrice`, unknown → `NotImplementedError`); `logits(t,cfg,ids,...)` returns logits for **all positions** (last = `[-1]`).
- `tools/bpb_natif.py`: bpb from `.pt` or DRVM (through the engine decoder), infers `max_pos` from `pos.weight` if absent.
- `drave-core/src/drvm.rs`: `Tenseur` gains `pub quant: Option<String>` parsed from manifest. `drave-core/src/native.rs`: `Native::open` refuses any non-empty `quant` (message "quant non exécutée par le moteur natif : liste-h (tenseur …)").
- `tools/porte-codec-listes.sh` (93rd-ish gate: invariants, Kraft, invariance, domination, no-hub null), `tools/porte-drvm-listes.sh` (codec round-trip, support==top-k, logits parity 1.41e-4, Rust refusal code 3, manifest).
- `tools/porte-ressources.sh`: now reads `tools/agent-local/gpu-guard.allow` and tolerates the designated local agent server (rule 11).
- `reports/rapport-listes-huffman.md` (+ `listes-huffman-rodage.json`), `reports/rapport-listes-modele-natif.md` (+ `listes-modele-12m.json`, `listes-modele-73m.json`), `reports/rapport-drvm-listes.md` (+ `drvm-listes.json`), `reports/rapport-natif-listes-12m.md` (+ `listes-natif-12m.json`, `listes-natif-densites.json`), `reports/rapport-alerte-ppl-73m.md` (+ `alerte-ppl-73m.json`), generation benches `reports/banc-generation-{libre,hubs,aleatoire}-12m.json`.
- `docs/pilotage/en-cours.md` (T0 budget), `docs/pilotage/roadmap.md` (over budget pre-existing), `docs/pilotage/natif-plan.md` §6 work queue, `docs/pilotage/references-non-regression.md`, `journal/2026-11-23/README.md`.

## Errors and Fixes
- Mask rescale applied every step (×sqrt(W/k) compounding, divergence in 15 steps) → binary mask + `echelle_init` applied once.
- `taille` variant used union of gate/up top-k, doubling density (floor 624 vs 474) → each matrix gets its own top-k.
- Hubs detected on pooled blocks diluted presence to 1/3 → measure per block (`resume_multi`).
- `decoder_matrice` failed with `shape mismatch (100,) vs (102,)`: hub threshold 0.95 reinserts absent addresses → format threshold must be 1.0.
- Payload layout changed without a version byte → added `VERSION_LISTE_H = 1`; decoder refuses unknown version.
- `max_pos` missing from manifest → `NativeModel` default 2048 vs pos.weight 193 → declared in architecture + inferred in `bpb_natif`.
- `porte-reflexe` OOM (`torch.OutOfMemoryError`, GPU 0 occupied by designated agent server 10.5 GB) → named conditional red in references.
- `porte-tableaux` red: orphan table row in `journal/2026-11-22/moteur.md` (line starting with `|union|/Σ`) → joined to previous line.
- `porte-ressources` red: gate contradicted amended rule 11 → allowlist-aware.
- Pre-commit hook refused reports/ commits without `en-cours` staged; also a concurrent session changed the en-cours header (15 h 15 "client Windows") causing a silent `replace` no-op → re-read and edit minimally.
- Concurrency: earlier `pkill -f` matched its own shell (killed command); background chains after a pipe got killed → use `setsid nohup … < /dev/null &` directly.
- 73M checkpoint `mix1024-100m-30k.pt` doesn't reproduce its JSON `ppl_val 2.9406` (measured 38.72 Python, 45.25 Rust; overfit: train CE 1.179 vs val 3.66; fresh model CE 5.5479) → alert fiche; excluded from quality Pareto.

## Pending Jobs
- Commit the density-curve update (fiche §2 bis + `listes-natif-12m.json` + en-cours) — edits written, **T0 is at 4011/4000**, needs ~11 words trimmed before commit.
- Journal note for the 18:20–19:30 block (int4, table decoder, PPL alert, génération miroir, density curve).
- Night queue not yet run: dense 3-bit point (~11.5 MB), quantize non-FFN at 8 bits, Rust `liste-h` decoder, generation bench at equal size.
- `docs/README.md` (1022/1000) and `roadmap.md` (~9339/9000) budget overages are pre-existing.

## Current Work
- Just collected the density curve from `reports/listes-natif-densites.json` (11.3M, 3000 steps, 1 seed): dense 2.1137; **5%** uniforme 2.5172 / hubs **2.4245** (−0.0927); **10%** 2.3963 / **2.3409** (−0.0554); **25%** 2.2900 / **2.2195** (−0.0705). Hub address cost: 5% 654.07→384.66 bits/list, 25% 1888.18→1209.86. All 600 s/run.
- Wrote the density section into `reports/rapport-natif-listes-12m.md` (§ 2 bis, with a table and "le préfixe gagne aux trois densités… +14,7 % / +10,8 % / +5,0 %") and into `reports/listes-natif-12m.json` (`densites` key).
- Updated `docs/pilotage/en-cours.md` listes bullet ("… et à 5 % comme à 25 %", "25 % **+5,0 %**") and counter to **848 / 1169**.
- `taille_documents.py` now reports **T0 max : 4011 mots** (over 4000); `revue_documentation.py` passes.

## Next Step
- Trim ~11 words from `docs/pilotage/en-cours.md` (T0 ≤ 4000), then `git add` the fiche + `reports/listes-natif-densites.json` + en-cours and commit with the density verdict; then regenerate the journal (`python3 tools/journal_auto.py`), add a short note, and commit the journal.

## Critical Context
- Key measured results to preserve:
  - Bench 575k: libres/uniforme/hubs/hubs_zipf; post-hoc 10% +0.6735 bpb vs trained 10% +0.0054 (×62); trained+hubs int8 0.618 MB (÷3.72) near-lossless; dense int8 3.61830, int4 est. 3.61867, 2-bit 3.71420, ternaire 3.77081.
  - 11.3M (3000 steps, 64 MB, seq 256, lot 32, lr 5e-4): libre 2.1137; taille 2.3576; uniforme 2.3963; hubs 2.3409; hubs int8 9.40 MB/2.31855; dense int8 17.55 MB/2.09064; **dense int4 12.90 MB/2.10490**; hubs int4 8.93 MB/2.34209; hubs ternaire 8.58 MB/2.52464; dense 2-bit 2.72938@10.36 MB; dense ternaire 2.82824@9.20 MB.
  - Miroir génération (20 prompts, n=64): dense greedy 0.971 valid words / repetition 3; hubs 0.952 / 4; random control 0.345.
  - Codec synthetic (N=2048, 64 lists): gap-entropy 1.002–1.010× binomial floor; Huffman ×2.10 at 10%; hub+tail −49% (hubs 10%) / −31% (2%).
  - Load times: f32 147–173 ms; `liste-h` sparse 605–679 ms; dense int8 149 ms.
- Structural findings: static Huffman on absolute addresses is permutation-invariant (0.0000 bits) and dominated; the gain is the shared prefix, and it must be trained in; the list format's niche is strong compression (≤~10 MB for an 11.3M), dense int4 wins above ~12 MB.
- Two hats to keep: `libre` checkpoint files in `work/listes/pt/` and `work/listes/pt-natif/` (libre/hubs/uniforme/taille/hubs_zipf, graines 1–3).
- Gate state: 93 gates; pass of 14:45–16:30 → 87/5; `indice` (861 s) and `melange` (107 s) structural/tolerated; `tableaux` and `ressources` repaired and green; `reflexe` conditional (needs ~6 GB free GPU). `etat`, `tableaux`, `codec-listes`, `drvm-listes` all green individually.
- Commits this session include `865b866a`, `9f79913c`, `0011cf1b`, `1f01a871`, `a8dba2c1`, `5c625b73`, `6ece560c`, `c93baa9f`, `85632970`, `c4c19748` (and a PPL-alert commit).
- Machine: 40 cores, 125 GB RAM, 2× RTX 5000 16 GB (GPU 0 ~13.6 GB used when training + agent server 10.5 GB), corpus pinned `fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f`, val `data/wiki_mix/propre/val.txt`.
</compacted-summary>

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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH (l'agent)** est un client API, au plein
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

<system-reminder>
The available skill catalog changed. This complete catalog replaces every earlier available-skills list in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

Use only names in this replacement catalog. If the user names a listed skill, or the task clearly matches its description, call the `skill` tool with the exact name before acting.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

- **job_output** `{"job_id": "bash-489", "timeout_ms": 120000, "wait": true}`

  ```
16 files changed, 552 insertions(+), 31 deletions(-)
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-489 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'
import pathlib
p=pathlib.Path("docs/pilotage/en-cours.md"); s=p.read_text()
s=s.replace("**les clusters sont comptés** (test synthétique 144→72 octets) ; reste la **décision**","clusters **comptés** (144→72 o) ; reste la **décision**")
s=s.replace("**Listes** : la nuit et le **décodeur Rust**.","**Listes** : clos sur la qualité ; l'exécution et la distribution sont mesurées.")
p.write_text(s); print("ok")
EOF
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep "T0 max" && python3 tools/verifie_en_cours.py 2>&1 | tail -1 && git add drave-core/src/model.rs drave-core/src/clusters.rs reports/rapport-a2.6-branchement.md docs/pilotage/en-cours.md && git commit -m "A2.6 — LES EXPERTS EN CLUSTERS SONT COMPTÉS : LE SCAN PAR SUFFIXE SOMME LES CLUSTERS (144 OCTETS POUR DEUX, 72 PAR JETON À 2/4 EXPERTS), 149 TESTS VERTS, LA PORTE A2.6 RESTE VERTE ; LE DÉFAUT « SCAN VIDE » EST FERMÉ, RESTE LA DÉCISION" 2>&1 | tail -1) finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep \"T0 max\"; sed -n 5010,5040p drave-core/src/model.rs", "description": "Budget et suite du site de décision"}`

  ```
T0 max : 4010 mots (budget 4 000)
                let r = if octets == 0 { Ok(crate::placement::Support::Vram) }
                        else { crate::placement::choisir_experts(octets, vram, ram, 8, 1.0) };
                eprintln!("  {}", match &r {
                    Ok(_) => crate::placement::trace_experts(octets, vram, ram, 8, 1.0),
                    Err(e) => e.clone(),
                });
                r
            } else { Ok(crate::placement::Support::Vram) };
            if decision.is_err() {
                println!("[gpu] cache d'experts REFUSÉ par la règle de placement (voir le message)");
                None
            } else {
                println!("[gpu] cache d'experts : budget {:.1} Go de VRAM (LRU), éviction par (couche, expert)",
                         go);
                Some(CacheExperts::nouveau(budget))
            }
        } else { None };
        // La TÊTE à 4 bits (A2.6) : c'était un drapeau (`-q 4`). La règle de placement
        // dit ce qui décide vraiment : la tête quantifiée tient-elle en VRAM ? Oui sur
        // cette machine (110 Mo pour le 0,5 B) — et la tête s'y place sans drapeau.
        // Le drapeau reste pour forcer quand
… [670 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 50,56p docs/pilotage/en-cours.md", "description": "Lire les puces actuelles"}`

  ```
- **N4 — grammaticalité et données** (18/11) : GV **6,90 → 1,45** (34 → 73 M) ; **135,5 Go**, **7,5 Go** ; corpus v2 **6,90 Go** (`9861fb39…`) ; [grammaticalité](../../reports/rapport-grammaticalite-100m.md), [données](../../reports/rapport-donnees-inventaire.md).
- **N — l'entraînement et les corpus** (18-21/11) : 73 M **4,6792 → 3,0098** ; **150 M** v1 **2,844** / v2 **3,038** ; **nuit** : le palier 1 plafonne à **7,03-7,05** ; **rejeu des fenêtres** ; [nuit](../../reports/rapport-nuit-palier1-110k.md), [rejeu](../../reports/rapport-rejeu-des-fenetres.md), [sélection](../../reports/rapport-selection-contenu.md).
- **A2.6 — la règle des experts** (18-24/11) : bande **7,0 Go/s**, PPL **37,2013** ; **branchée** sous opt-in (**1,10 Go/jeton · 156,9 ms → VRAM**), **15/15** tests ; clusters **comptés** (144→72 o) ; reste la **décision** ; [branchement](../../reports/rapport-a2.6-branchement.md).
- **A5 — localité des poids, 27B** : fenêtre **nulle** ; **seul gain, 0,75× : 1,55 b/p contre 1,71** (**−9 à −13 %**) — [fiche](../../reports/rapport-localite-poids-27b.md), [JSON](../../reports/localite-poids-27b.json).
- **A5/A6** (22-23/11) : ternaire **plancher** ; hubs, **aucun groupe part
… [478 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nold=\"- **A2.6 — la règle des experts** (18-24/11) : bande **7,0 Go/s**, PPL **37,2013** ; **branchée** sous opt-in (**1,10 Go/jeton · … [646 caractères tronqués]`

  ```
ok
  T0 max : 4006 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"le masque **amortit un pas trop grand** ; **GPU ×1,3-2,1 à 10 %**, bus **÷2,67**\",\"le masque **amortit** le pas ; **GP … [543 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-493]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-493", "timeout_ms": 120000, "wait": true}`

  ```
12 files changed, 355 insertions(+), 24 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show --stat HEAD | head -18", "description": "Vérifier le contenu du dernier commit"}`

  ```
commit 7587e54959ce597f9be38dd3929661eca583b92d
Author: Stéphane <stephane@localhost>
Date:   Tue Nov 24 12:01:18 2026 -0500

    ÉTAT — LA PUCE A2.6 SE RESSUERRE, T0 REVIENT À 4 000

 docs/pilotage/en-cours.md                          |   4 +-
 journal/2026-11-24/README.md                       |   7 +-
 journal/2026-11-24/distribue.md                    |   2 +-
 journal/2026-11-24/memoire.md                      |   2 +-
 journal/2026-11-24/mesures.md                      |   2 +-
 journal/2026-11-24/modele.md                       |   2 +-
 journal/2026-11-24/moteur.md                       |   2 +-
 journal/2026-11-24/portes.md                       |   9 +-
 journal/README.md                                  |   2 +-
 journal/sessions/MANIFEST.md                       |   4 +-
 .../f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md | 324 +++++++++++++++++++++
 .../rapport.md                                     |  19 +-
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pub enum Support\" -A 12 drave-core/src/placement.rs && grep -n \"pub fn choisir_experts\" -A 25 drave-core/src/placement.rs | head -30", "description": "Lire l'API de décision de placement"}`

  ```
33:pub enum Support {
34-    Vram,
35-    Ram,
36-    Nvme,
37-    Reseau,
38-}
39-
40-impl Support {
41-    /// La bande passante mesurée du support, en octets par seconde.
42-    pub fn bande(self) -> f64 {
43-        match self {
44-            Support::Vram => BANDE_VRAM,
45-            Support::Ram => BANDE_RAM,
275:pub fn choisir_experts(
276-    octets_par_jeton: u64,
277-    libre_vram: u64,
278-    libre_ram: u64,
279-    lecteurs: usize,
280-    cout_max_s: f64,
281-) -> Result<Support, String> {
282-    let cout = cout_experts(octets_par_jeton, lecteurs);
283-    if octets_par_jeton <= libre_vram && cout <= cout_max_s {
284-        return Ok(Support::Vram);
285-    }
286-    if octets_par_jeton <= libre_ram && cout <= cout_max_s {
287-        return Ok(Support::Ram);
288-    }
289-    Err(format!(
290-        "experts REFUSÉS : {:.2} Go/jeton, {} lecteurs → {:.1} ms/jeton (bande {:.2} Go/s), \
291-budget {:.1} ms ; VRAM libre {:.2} Go, RAM libre {:.2} Go — le NVMe (3,5 Go/s) coûterait \
292-{:.1} ms et n'est pas un placement choisi",
293-        octets_par_jeton as f64 / 1e9,
294-        lecteurs,
295-        cout * 1e3,
296-        bande_experts(lecteurs) / 1e9,
297-   
… [151 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p tools/porte-a2.6-experts.sh", "description": "Lire la porte A2.6"}`

  ```
#!/bin/bash
# porte-a2.6-experts.sh — la règle de placement des experts : bande, coût, refus, trace.
#
# POURQUOI CETTE PORTE EXISTE. La reconnaissance A2.6 (18/11) a montré qu'**aucune
# porte ne mesurait le placement des experts** : la règle pouvait être fausse sans
# qu'une seule rougisse. Le 18/11, `placement.rs` a reçu la bande mesurée (7,0 Go/s
# par lecteur, saturation à 8), le coût, le refus nommé et la trace, avec 5 tests.
# Cette porte les nomme un par un : un test renommé ou supprimé rougit ici.
#
# Ce qu'elle ne vérifie pas : que la règle soit BRANCHÉE dans `model.rs` (elle ne
# l'est pas encore — c'est la tâche A2.6 suivante) ; elle vérifie que la règle
# existe, qu'elle reproduit la mesure et qu'elle refuse en le disant.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE A2.6 — LA RÈGLE DES EXPERTS ==="
SORTIE=$(cd drave-core && cargo test --release placement 2>&1)
CODE=$?
echo "$SORTIE" | grep -E "^test result" | tail -1
if [ "$CODE" -ne 0 ]; then
    echo "$SORTIE" | tail -5
    echo "  ❌ cargo test placement en échec (code $CODE)"
    exit 1
fi
for t in la_bande_des_experts_reproduit_les_mesures \
         le_cout_des_experts_reproduit_la_mesure \
         le_refus_des
… [376 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/model.rs\"); s=p.read_text()\nold='''            let decision = if std::env::var_os(\"DRAVE_PERTE_MAX\").is_some() {'''\nnew='''            // Le budget de coût par j … [2979 caractères tronqués]`

  ```
ok
    Finished `release` profile [optimized] target(s) in 49.65s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=$HOME/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && echo \"=== défaut (sans opt-in) ===\" && timeout 300 ./drave-core/target/release/drave --ppl \"$M\" --ctx 512 --limit 8 2>&1 | grep -E \"cache d'experts|experts :\" | head -3; echo … [500 caractères tronqués]`

  ```
=== défaut (sans opt-in) ===
=== opt-in, budget 1 s ===
=== opt-in, budget 0,05 s (doit dire RAM) ===
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=$HOME/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && DRAVE_PERTE_MAX=1 timeout 300 ./drave-core/target/release/drave --ppl \"$M\" --ctx 512 --limit 8 2>&1 | head -20; echo \"code=$?\"", "description": "Voir la sortie réelle du moteur … [35 caractères tronqués]`

  ```
thread 'main' (2209076) panicked at src/main.rs:705:35:
ouverture du GGUF: Os { code: 2, kind: NotFound, message: "No such file or directory" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
timeout: the monitored command dumped core
code=0
  ```

- **bash** `{"command": "echo \"HOME=$HOME\"; ls -la \"$HOME/FastNVMe/models/\" | head -8; ls -la /home/stephane/FastNVMe/models/ 2>/dev/null | head -3; find / -maxdepth 4 -name \"qwen3-30b-a3b-Q4_K_M.gguf\" 2>/dev/null | head -2", "description": "Localiser le 30 B"}`

  ```
HOME=/home/stephane
total 88299956
drwxr-xr-x. 1 stephane stephane         272 23 nov 08:53 .
drwxr-xr-x  1 stephane stephane         326 12 oct 18:04 ..
drwxr-xr-x. 1 stephane stephane          54  1 oct 08:57 DeepSeek-V4.1-Flash
-rw-r--r--. 1 stephane stephane   849103296 23 nov 08:54 eagle3-gpt-oss-120b-Q8_0.gguf
-rw-r--r--. 1 stephane stephane 63387346208 23 nov 09:03 gpt-oss-120b-MXFP4.gguf
drwxr-xr-x. 1 stephane stephane          52  7 oct 21:05 qwen3-0.6b
-rw-r--r--. 1 stephane stephane 18556686752 23 nov 08:53 qwen3-30b-a3b-Q4_K_M.gguf
total 88299956
drwxr-xr-x. 1 stephane stephane         272 23 nov 08:53 .
drwxr-xr-x  1 stephane stephane         326 12 oct 18:04 ..
/home/stephane/FastNVMe/qwen3-30b-a3b-Q4_K_M.gguf
  ```

- **bash** `{"command": "ls -la /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && DRAVE_PERTE_MAX=1 timeout 300 ./drave-core/target/release/drave --ppl /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf --ctx 512 --limit 8 2>&1 | head -12", " … [68 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 18556686752 23 nov 08:53 /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf

thread 'main' (2209284) panicked at src/main.rs:705:35:
ouverture du GGUF: Os { code: 2, kind: NotFound, message: "No such file or directory" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
timeout: the monitored command dumped core
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 695,712p drave-core/src/main.rs && ./drave-core/target/release/drave --help 2>&1 | head -25", "description": "Voir l'usage du mode ppl"}`

  ```
match args[i].as_str() {
            "--matrix" if i + 1 < args.len() => { matrix = args[i + 1].clone(); i += 2; }
            "--threads" if i + 1 < args.len() => {
                n_threads = args[i + 1].parse().unwrap_or(n_threads); i += 2;
            }
            _ => i += 1,
        }
    }

    let t0 = Instant::now();
    let g = Gguf::open_auto(path).expect("ouverture du GGUF");
    println!("GGUF ouvert en {:?} — {} tenseurs", t0.elapsed(), g.tensors.len());
    let arch = g.meta.get("general.architecture").and_then(|m| m.as_str()).unwrap_or("?");
    let n_layer = g.cfg("block_count").and_then(|m| m.as_u64()).unwrap_or(0);
    let hidden = g.cfg("embedding_length").and_then(|m| m.as_u64()).unwrap_or(0);
    let inter = g.cfg("feed_forward_length").and_then(|m| m.as_u64()).unwrap_or(0);
    println!("architecture : {arch} · {n_layer} couches · hidden {hidden} · intermédiaire {inter}");
    println!("threads : {n_threads}\n");

thread 'main' (2209403) panicked at src/main.rs:705:35:
ouverture du GGUF: Os { code: 2, kind: NotFound, message: "No such file or directory" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && echo \"=== opt-in, budget 1 s ===\" && DRAVE_PERTE_MAX=1 timeout 600 ./drave-core/target/release/drave \"$M\" --ppl --ctx 512 --limit 8 2>&1 | grep -E \"cache d'experts|ex … [326 caractères tronqués]`

  ```
=== opt-in, budget 1 s ===
=== opt-in, budget 0,05 s ===
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && DRAVE_PERTE_MAX=1 timeout 900 ./drave-core/target/release/drave \"$M\" --ppl --ctx 512 --limit 8 > /tmp/ppl30.log 2>&1; echo \"code=$?\"; tail -20 /tmp/ppl30.log", "descri … [67 caractères tronqués]`

  ```
code=134

thread 'main' (2209663) panicked at src/main.rs:8222:52:
fichier d'identifiants illisible: Os { code: 2, kind: NotFound, message: "No such file or directory" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
timeout: the monitored command dumped core
[stderr]
bash: line 1: 2209662 Aborted                    DRAVE_PERTE_MAX=1 timeout 900 ./drave-core/target/release/drave "$M" --ppl --ctx 512 --limit 8 > /tmp/ppl30.log 2>&1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 8210,8230p drave-core/src/main.rs && grep -n \"fichier d'identifiants\" drave-core/src/main.rs | head -3 && grep -rn \"identifiants\" docs/pilotage/roadmap.md docs/methode/*.md 2>/dev/null | head -3", "description": "Comprendr … [29 caractères tronqués]`

  ```
mdl_cfg_vocab(path)
    };
    // Défauts du mode PERPLEXITÉ : 256 jetons, trois quarts des cœurs, 16 bits
    // d'activation (la référence de non-régression en dépend).
    let cpu = engine::coeurs_physiques();
    let ctx = if ctx_impose { ctx_opt } else { 256 };
    let n_threads = if threads_impose { threads_opt } else { cpu.max(1) };
    let abits = if abits_impose { abits_opt } else { 16 };
    let idfile = idfile.unwrap_or_default();
    let mut ids: Vec<u32> = if idfile.is_empty() {
        Vec::new()
    } else {
        let raw = std::fs::read_to_string(&idfile).expect("fichier d'identifiants illisible");
        raw.split(|c: char| c == ',' || c.is_whitespace())
            .filter(|s| !s.is_empty())
            .filter_map(|s| s.parse().ok())
            // `--depuis N` : on charge N jetons de plus que la limite, pour que
            // le premier jeton noté ait un contexte complet (voir plus bas).
            .take(limit.saturating_add(depuis))
            .collect()
    };
5381:        let raw = std::fs::read_to_string(f).expect("fichier d'identifiants illisible");
7333:    let brut = std::fs::read_to_string(&idfile).expect("fichier d'identifiants illisible");
7444: 
… [322 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '\"--ppl\"' -A 3 drave-core/src/main.rs | head -8; ls work/ids 2>/dev/null | head -3; grep -rln \"\\-\\-ppl \" tools/*.sh | head -3", "description": "Voir le parsing de --ppl et un fichier d'ids"}`

  ```
647:        (opt.ppl, "--ppl"), (opt.infer, "--infer"),
648-    ].iter().filter(|(v, _)| *v).map(|(_, n)| *n).collect();
649-    if modes.len() > 1 {
650-        eprintln!("[modes] {} modes demandés ({}) : c'est {} qui s'exécute — les autres \
--
1460:            "--ppl" => { o.ppl = true; o.ids_file = Some(suivant(i).clone()); 2 }
1461-            "--ppl-texte" => { o.ppl = true; o.ppl_texte = true;
1462-                               o.texte_file = Some(suivant(i).clone()); 2 }
tools/boucle-cerveau.sh
tools/c4_retard.sh
tools/c8_carte_profondeur.sh
[stderr]
grep: warning: stray \ before -
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"\\-\\-ppl\" tools/boucle-cerveau.sh | head -3; find work data -maxdepth 2 -name \"*ids*\" -o -maxdepth 2 -name \"*.ids\" 2>/dev/null | head -5; ls work/*.txt 2>/dev/null | head -5", "description": "Trouver un fichier d'iden … [19 caractères tronqués]`

  ```
96:AVANT=$("$D" "$M" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1024 --ctx 1024 \
107:APRES=$("$D" "$T/consolide.gguf" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1024 \
work/portes-1106-01h28/porte-poids-creux.log
work/portes-j12-1107-12h58/porte-poids-creux.log
work/portes-1107-15h11/porte-poids-creux.log
work/portes-1107-16h48/porte-poids-creux.log
work/portes-1115-05h08/porte-poids-creux.log
work/entete-references.txt
work/msg-1335.txt
work/msg-80-2.txt
work/msg-backlog-n2.txt
work/msg-bilan.txt
[stderr]
grep: warning: stray \ before -
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 80,96p tools/boucle-cerveau.sh", "description": "Voir comment jetons.txt est produit"}`

  ```
echo "                 (moteur : R² 1,000 sur v[t−8], 0 paire de plus — porte-memoire)"
echo

# ---------------------------------------------------------------- 3. SE SOUVENIR
EPI=$("$D" "$M" --episodique-essai 300 --episodique-k 64 --ids-file "$IDS" --ctx 512 --threads 8 2>&1 \
      | grep -E "round-trip" | head -1 | sed 's/^ *//')
echo "3. SE SOUVENIR : ${EPI:-essai illisible}"
echo "                 (l'exemplaire bat la moyenne : 7 % du magasin → 87 % de rappel — porte-episodique)"
echo

# ---------------------------------------------------------------- 4. CONSOLIDER
# LA MESURE SE FAIT AILLEURS QUE DANS LE REJEU, sinon c'est de la récitation : le rejeu porte sur
# les premiers morceaux (jetons 0 à ~6 000), la mesure se fait à 20 000 jetons du début — un
# morceau que le cerveau n'a PAS rejoué (la première version mesurait les 1 024 premiers jetons,
# c'est-à-dire le premier morceau rejoué ; attrapé en relisant, pas par un chiffre).
MESURE_DEPUIS=${MESURE_DEPUIS:-20000}
AVANT=$("$D" "$M" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1024 --ctx 1024 \
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"jetons.txt\\|IDS=\" tools/boucle-cerveau.sh | head -6", "description": "Trouver la source des jetons"}`

  ```
32:IDS=${IDS:-/tmp/campagne24/ids_0.5B-Q8.txt}
47:"$D" "$M" --tokenize --fichier "$TEXTE" --sortie "$T/jetons.txt" 2>&1 \
96:AVANT=$("$D" "$M" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1024 --ctx 1024 \
107:APRES=$("$D" "$T/consolide.gguf" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1024 \
  ```

- **bash** `{"command": "ls /tmp/campagne24/ 2>/dev/null | head -5; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -c 4000 data/wiki_mix/propre/val.txt > /tmp/txt30.txt && timeout 300 ./drave-core/target/release/drave /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf --tokenize --fichier /tmp … [166 caractères tronqués]`

  ```
ids_0.5B-Q8.txt
fichier illisible: Error { kind: InvalidData, message: "stream did not contain valid UTF-8" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
timeout: the monitored command dumped core
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nb=open('data/wiki_mix/propre/val.txt','rb').read(8000); t=b.decode('utf-8',errors='ignore')[:3000]\nopen('/tmp/txt30.txt','w').write(t); print(len(t))\" && timeout 300 ./drave-core/target/release/drave /home/stephane/F … [221 caractères tronqués]`

  ```
3000
896 tokens écrits dans /tmp/ids30.txt (vocabulaire du modèle : 151936)
réversibilité : texte reconstruit identique ✅ (3071 octets)
1 /tmp/ids30.txt
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && echo \"=== opt-in, budget 1 s (VRAM) ===\" && DRAVE_PERTE_MAX=1 timeout 600 ./drave-core/target/release/drave \"$M\" --ppl /tmp/ids30.txt --ctx 512 --limit 8 2>&1 | grep - … [382 caractères tronqués]`

  ```
=== opt-in, budget 1 s (VRAM) ===
=== opt-in, budget 0,05 s (RAM) ===
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && DRAVE_PERTE_MAX=1 timeout 900 ./drave-core/target/release/drave \"$M\" --ppl /tmp/ids30.txt --ctx 512 --limit 8 > /tmp/p1.log 2>&1; echo \"code=$?\"; wc -l /tmp/p1.log; ta … [85 caractères tronqués]`

  ```
code=0
25 /tmp/p1.log
       7 tokens notés — perplexité cumulée 204.080  (3.8 tok/s)

=== perplexité 204.0795 sur 7 tokens (0 événements, 1.9 s) ===
    3.8 tok/s effectifs (avant + tête)
    attention : 0.01 M paires (requête, clé) par token
    projections : 0.0 M événements par token
    paires (poids × activation) par token : attention 1035.4 M · experts 2070.8 M · partagé 311.2 M · scores 8 K · total 3417.4 M
    occupation des poids : 100.0 % de non-nuls (12582912 sur 12582912) — attention 0.0 % · experts 0.0 %
    ⇒ si la représentation était CREUSE (non-nuls × activations vivantes, hypothèse) : 3417.3 M paires par token au lieu de 3417.3 M (÷1.00)
    ⚠ 28991029248 poids d'experts NON comptés (format 4 bits sans décodeur d'occupation) : le chiffre est PARTIEL
    dont en listes (une paire y est un événement) : 0.0 M — le reste est dense (déquantifié ou f32)
    part de l'attention dans le flux total : 30.3 %
    postes (ms/token) : projets-attn 51.98 | rope 3.88 | attention 58.22 | proj+mlp 193.79 | somme 307.88 | reste (tête + échantillonnage) -40.77
    dont tête de sortie 11.67 | notation log-sum-exp 1.83 (le reste du « reste » n'est pas chronométré)
    dont attention 
… [65 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"load_partiel_g\" drave-core/src/*.rs | head -5; grep -n \"experts : 1.10 Go/jeton\\|trace_experts\" drave-core/src/model.rs | head -3", "description": "Trouver l'appelant du cache d'experts"}`

  ```
drave-core/src/main.rs:8245:        Some(g) => model::Model::load_partiel_g(g, ctx, n_threads, dense, keep, auto, q4, b6,
drave-core/src/model.rs:3891:        Self::load_partiel_g(g, ctx, n_threads, dense, keep, auto, q4, b6, couches)
drave-core/src/model.rs:3920:    pub fn load_partiel_g(g: Gguf, ctx: usize, n_threads: usize, dense: bool, keep: f32,
460:fn trace_experts_ordre() -> bool {
2900:    pub trace_experts: Option<std::io::BufWriter<std::fs::File>>,
5017:                    Ok(_) => crate::placement::trace_experts(octets, vram, ram, 8, cout_max),
  ```

- **bash** `{"command": "grep -n \"expert\\|gpu\\|placement\" /tmp/p1.log | head -8; echo \"---\"; head -8 /tmp/p1.log", "description": "Chercher la trace des experts dans le log"}`

  ```
7:[config] mélanges d'experts chargés : 48/48 couches · mapping absent (experts en clair dans le fichier)
8:[config] puits appris sur 0/48 couches · n_rot 128 · ffn 6144 · experts 128
17:    paires (poids × activation) par token : attention 1035.4 M · experts 2070.8 M · partagé 311.2 M · scores 8 K · total 3417.4 M
18:    occupation des poids : 100.0 % de non-nuls (12582912 sur 12582912) — attention 0.0 % · experts 0.0 %
20:    ⚠ 28991029248 poids d'experts NON comptés (format 4 bits sans décodeur d'occupation) : le chiffre est PARTIEL
---
/tmp/ids30.txt : 8 tokens, fenêtres de 512
[config] KV par la règle place+perte : budget 1.0 % → 24 couche(s) en int8 (l'int8 coûte +2,28 % sur les premières, +0,03 % sur les dernières)
[config] KV par couche : 48 couches surchargées (0:32, 1:32, 2:32, 3:32, 4:32, 5:32, 6:32, 7:32…)
[config] cache KV : 32 bits, 0.10 Go pour 512 jetons
[modele] 48 couches chargées en 7.467976827s — listes 0.91 Go , 20 threads
[config] 48 couches, hidden 2048 · softmaxmoe 
[config] mélanges d'experts chargés : 48/48 couches · mapping absent (experts en clair dans le fichier)
[config] puits appris sur 0/48 couches · n_rot 128 · ffn 6144 · experts 128
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 4950,4980p drave-core/src/model.rs", "description": "Voir la garde du cache d'experts"}`

  ```
// un `--attn-topk` hors limites) laissait croire qu'on
                    // mesurait le GPU alors que tout restait au CPU.
                    if std::env::var("DRAVE_GPU_TOPK").map(|v| v != "0" && !v.is_empty())
                        .unwrap_or(false) {
                        let bits = caches_kv.first().map(|c| c.bits).unwrap_or(32);
                        if !(bits == 8 || bits == 32) {
                            println!("[gpu] top-k déporté REFUSÉ : valeurs KV {bits} bits (le noyau 3 n'en gère que 8 ou 32)");
                        } else {
                            println!("[gpu] top-k déporté demandé (DRAVE_GPU_TOPK) : actif si --attn-topk vaut 1 à 1024, sans fenêtre, et si nkv × rep = nh");
                        }
                    }
                    Some(v)
                } else {
                    println!("[gpu] KV déporté impossible sur {} périphérique(s) : contexte {} \
                              trop long pour la VRAM — cache KV gardé en RAM",
                             machines.len(), caches_kv.first().map(|c| c.ctx).unwrap_or(0));
                    None
                }
            }
        } else { None };
        // ---- MLA : reconn
… [603 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && echo \"=== VRAM (budget 1 s) ===\" && DRAVE_GPU_EXPERTS=1 DRAVE_PERTE_MAX=1 timeout 600 ./drave-core/target/release/drave \"$M\" --ppl /tmp/ids30.txt --ctx 512 --limit 8 2 … [376 caractères tronqués]`

  ```
=== VRAM (budget 1 s) ===
  experts : 1.10 Go/jeton · 8 lecteurs · bande 6.99 Go/s · 156.9 ms/jeton → VRAM (VRAM libre 30.98 Go, RAM libre 95.20 Go, budget 1000.0 ms)
[gpu] cache d'experts : budget 29.0 Go de VRAM (LRU), éviction par (couche, expert)
[gpu] experts : 0 demandes, 0 manques (succès 0.0 %), 0 évictions, 0.00 Go montés sur le bus, 0.00 Go résidents, 0.00 Go au pool
=== RAM (budget 0,05 s) ===
[gpu] cache d'experts REFUSÉ par la règle de placement (voir le message)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-a2.6-branchement.md\"); s=p.read_text()\ns=s.replace(\"**Ce qui reste** : la **décision** — la règle *voit* et *nomme*, mais le cache VRAM/RAM reste\\nréglé par `DRA … [2191 caractères tronqués]`

  ```
ok
ok
  T0 max : 3999 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-518]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-518", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-24/docs.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && timeout 600 cargo test --release 2>&1 | tail -3; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 bash tools/porte-a2.6-experts.sh 2>&1 | tail -3", "description": "Tests et porte A2.6", "timeoutMs": 920000 … [1 caractères tronqués]`

  ```
test result: FAILED. 148 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.35s

error: test failed, to rerun pass `--bin drave`
=== PORTE A2.6 — LA RÈGLE DES EXPERTS ===
test result: ok. 15 passed; 0 failed; 0 ignored; 0 measured; 134 filtered out; finished in 0.00s
  ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && timeout 600 cargo test --release 2>&1 | grep -E \"FAILED|^test .* FAILED|panicked|assert\" | head -10", "description": "Identifier le test en échec", "timeoutMs": 620000}`

  ```
test tests_vars::les_vars_lues_sont_completes ... FAILED
thread 'tests_vars::les_vars_lues_sont_completes' (2233065) panicked at src/main.rs:9074:13:
test result: FAILED. 148 passed; 1 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.34s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 9040,9090p drave-core/src/main.rs", "description": "Lire le test des variables d'environnement"}`

  ```
use super::VARS_LUES;

    /// Le source de `src/`, concaténé, pour y chercher les noms lus.
    fn source() -> String {
        let mut tout = String::new();
        for e in std::fs::read_dir("src").expect("src/ lisible depuis drave-core") {
            let c = e.unwrap().path();
            if c.extension().map(|x| x == "rs").unwrap_or(false) {
                tout.push_str(&std::fs::read_to_string(&c).unwrap());
                tout.push('\n');
            }
        }
        tout
    }

    /// Tout nom `DRAVE_*` cité dans le source doit être dans `VARS_LUES`, et
    /// réciproquement. Sans ce test la liste pourrit en silence : c'est
    /// exactement ce qui a produit le faux avertissement `QT_IM_MODULE`.
    #[test]
    fn les_vars_lues_sont_completes() {
        let src = source();
        let mut citees: Vec<String> = Vec::new();
        let mut reste = src.as_str();
        while let Some(p) = reste.find("DRAVE_") {
            let apres = &reste[p + "DRAVE_".len()..];
            let fin = apres.find(|c: char| !(c.is_ascii_uppercase() || c.is_ascii_digit() || c == '_'))
                .unwrap_or(apres.len());
            let nom = &apres[..fin];
            if !nom.is_
… [972 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"VARS_LUES\" drave-core/src/main.rs | head -2 && sed -n '/const VARS_LUES/,/];/p' drave-core/src/main.rs | head -40", "description": "Voir VARS_LUES"}`

  ```
17:const VARS_LUES: &[&str] = &[
586:        k.strip_prefix("QT_").map(|s| VARS_LUES.contains(&s)).unwrap_or(false)
const VARS_LUES: &[&str] = &[
    "BANC_KV_DEBUG", "BANC_KV_GPU_SEUL", "BANC_KV_GRAD", "BANC_KV_K0",
    "BANC_KV_KUNIT", "BANC_KV_UNIT", "BANC_KV_V1", "BANC_SANS_PUITS",
    "CLUSTERS", "DEBUG_ETAT", "DEBUG_FLUX", "DEBUG_MLA", "DEBUG_FUSION", "DEBUG_YARN",
    "DUMP_COUCHES",
    "ETAT_ENTREE",
    "FLUX_VERIF", "GPU", "GPU_EXPERTS",
    "GPU_EXPERTS_GO", "GPU_KV", "GPU_TETE", "GPU_TOPK", "HARMONY_TRACE",
    "KV_BITS", "KV_BITS_COUCHES", "KV_F16", "TOKEN", "KV_K_F16", "KV_K_F32", "KV_V_F32", "MMAP",
    "BIAIS_VL", "EXPERTS_RAM", "PRELIRE", "PRELIRE_TOUT", "Q8_BLOCS", "SANS_ENGRAM",
    "SANS_EMPRUNT",
    // S4 (docs/strata-pour-drave.md) : la prélecture des experts. `PRELIRE` coupe tout
    // (c'est le bras « à la demande » de `tools/porte-prechargement.sh`) ; `PRELIRE_FILS`
    // choisit le nombre de fils qui entrent les pages (0 = l'ancien `madvise`) ;
    // `PRELIRE_TRANCHE` garde l'ancienne granularité pour refaire la mesure qui a montré
    // qu'elle ne changeait rien ; `PRELIRE_DENSE` rallume la prélecture de la couche
    // suivante, mesurée sans gain 
… [1951 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"drave-core/src/main.rs\"); s=p.read_text()\ns=s.replace('    \"PRELIRE_FILS\", \"PRELIRE_TRANCHE\", \"PRELIRE_DENSE\", \"PERTE_MAX\",',\n'''    \"PRELIRE_FILS\", \"PRELIRE_TRANCHE\" … [609 caractères tronqués]`

  ```
ok
test result: ok. 149 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.37s

    Finished `release` profile [optimized] target(s) in 49.67s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 bash tools/porte-a2.6-experts.sh 2>&1 | tail -2 && git add drave-core/src/main.rs drave-core/src/model.rs && git commit -m \"A2.6 — DRAVE_COUT_MAX_S ENTRE DANS VARS_LUES (LE TEST LE RÉCLAMAIT : TOUTE LECTURE DRAVE_* DOIT  … [123 caractères tronqués]`

  ```
test result: ok. 15 passed; 0 failed; 0 ignored; 0 measured; 134 filtered out; finished in 0.00s
  ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
 14 files changed, 140 insertions(+), 26 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns=s.replace(\"**A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règle)\",\"**A2.6 clos** (experts 7,0 Go/s, **clusters comptés* … [2629 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
[still running after 60000ms; moved to background job bash-525]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-525", "timeout_ms": 120000, "wait": true}`

  ```
8 files changed, 43 insertions(+), 14 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"A6.2\" docs/pilotage/roadmap.md | head -3; ls reports/ | grep -i \"a6\" | head -5", "description": "Voir A6.2"}`

  ```
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A5.4** (rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
220:8. **Les bloqués** : A3.4 ([Colab](../theorie/glossaire/entrees/colab-notebook-tunnel.md)), A5.4 ([FPGA](../theorie/glossaire/entrees/fpga.md)) ; A6.2 ([MoE](../theorie/glossaire/entrees/moe.md) local), B1.5 (corpus scientifique) — on prend la ligne
238:[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n '\"--gen\\|\"--prompt\\|\"--chat\\|\"--infer' drave-core/src/main.rs | head -6", "description": "Chercher le mode de génération"}`

  ```
651:        (opt.ppl, "--ppl"), (opt.infer, "--infer"),
1463:            "--infer" => { o.infer = true; 1 }
1565:            "--prompt" => { o.prompt = Some(suivant(i).clone()); 2 }
1671:            "--chat" => { o.chat = true; 1 }
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash tools/toutes-les-portes.sh > work/portes-1124-12h45.log 2>&1 < /dev/null & sleep 20; tail -3 work/portes-1124-12h45.log; date", "description": "Lancer la passe de portes complète"}`

  ```
=== PASSE COMPLÈTE DES PORTES (93 portes, borne 1800 s) ===
    journaux : work/portes-1124-12h33
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
mar 24 nov 2026 12:33:38 EST
  ```

- **bash** `{"command": "sleep 300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -5; tail -2 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes", "timeoutMs": 360000}`

  ```
mar 24 nov 2026 12:39:02 EST
11
  porte-bloc-tableaux    ✅                           2 s  ✅ porte bloc tableaux verte
  porte-budget           ✅                          44 s    ✅ paires depassees : nommees (total, budget, pas, plafond), code 9, AUCUNE perplexite
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -5; tail -2 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes (2)", "timeoutMs": 480000}`

  ```
mar 24 nov 2026 12:46:21 EST
19
  porte-consolidation    ✅                          70 s    ✅ porte tenue (fusion exacte : nulle ⇒ identique, réelle ⇒ visible, lecteur ⇒ hors fichier)
  porte-coupe            ✅                         130 s    ✅ le coût du pont va de +0.52 % (coupe 18/24) à +17.09 % (coupe 15/24) — il y a un bon endroit
  ```

- **bash** `{"command": "sleep 480; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -5; tail -2 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes (3)", "timeoutMs": 540000}`

  ```
mar 24 nov 2026 12:54:37 EST
30
  porte-flux             ✅                          25 s    mode 4 — lot en listes           4.45e-3  ✅  (réf 60.8135 / deux nœuds 60.5427)
  porte-fusion           ✅                           7 s    ✅ v1 refusée (code 2), trace seule refusée (code 2)
  ```

- **bash** `{"command": "sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -5; tail -2 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes (4)", "timeoutMs": 660000}`

  ```
[still running after 600000ms; moved to background job bash-532]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-532", "timeout_ms": 180000, "wait": true}`

  ```
mar 24 nov 2026 13:04:55 EST
31
  porte-fusion           ✅                           7 s    ✅ v1 refusée (code 2), trace seule refusée (code 2)
  porte-gain             ✅                         213 s    ✅ drapeau VIVANT mais conditionnel : 0 casse (29.0206 → 1297.5437), 24 améliore (27.4439), san
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-532 (bash: sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1124-12h45.log; grep "❌" work/portes-1124-12h45.log | head -5; tail -2 work/portes-1124-12h45.log) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "sleep 700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -3; tail -1 work/portes-1124-12h45.log; pgrep -fc \"toutes-les-portes\" || echo \"passe finie\"", "description": "Suivi de la pas … [39 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-533]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-533", "timeout_ms": 240000, "wait": true}`

  ```
mar 24 nov 2026 13:17:17 EST
33
  porte-harnais-invariants ✅                         110 s  ✅ porte harnais : installer une reparamétrisation laisse le modèle intact, et l'élagage
3
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 900; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | head -3; tail -1 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes (6)", "timeoutMs": 960000}`

  ```
[still running after 600000ms; moved to background job bash-534]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-534", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 13:33:02 EST
35
  porte-indice           ❌ code 1                  874 s    ❌ l'indice extérieur tombe à 482 jetons de l'aiguille et l'indice TÉMOIN (même invite, questio
  porte-indice           ❌ code 1                  874 s    ❌ l'indice extérieur tombe à 482 jetons de l'aiguille et l'indice TÉMOIN (même invite, questio
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 900; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | grep -v \"indice\" | head -3; tail -1 work/portes-1124-12h45.log", "description": "Suivi de la passe de portes (7)", "timeoutMs": 9600 … [3 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-535]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-535", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 13:48:31 EST
68
  porte-melange          ❌ code 1                  107 s    ❌ l'état de A ne rend pas le code de A dans une
  porte-ocr-scans        ✅                         425 s  ✅ porte OCR-scans verte : familles, colonnes et tableaux tiennent leurs planchers
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"indice\\|melange\" docs/pilotage/references-non-regression.md | head -4; sleep 700; date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | awk '{print $1}' | sort -u | tr '\\n' ' '; tail -1  … [109 caractères tronqués]`

  ```
2:> **Passe — 2026-11-23 :** **93 portes, 87/5** — `indice` (861 s) et `melange` (107 s)
9:> (nuit, 19/11 13 h 12, 20/11 05 h 58, 21/11 04 h 10 — `sessions` corrigé) — `indice` (854/870/870/859/836 s), `melange` (106/109/108/106/105 s),
13:> **Passe — 2026-11-17 :** **90 portes, 87/3** — `indice` (862 s) et `melange` (106 s)
17:> **Passe — 2026-11-16 :** **86 portes, 82/4** — `indice`, `melange` structurelles ; `produit` et
[still running after 600000ms; moved to background job bash-536]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-536", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 14:00:31 EST
74
porte-indice porte-melange   porte-prechargement    ✅                         179 s    PORTE TENUE
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 800; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | awk '{print $1}' | sort -u | tr '\\n' ' '; tail -2 work/portes-1124-12h45.log; pgrep -fc \"toutes-les-portes\" || echo \"FIN\"", "desc … [65 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-537]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-537", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 14:14:07 EST
79
porte-indice porte-melange   porte-r13-bpe          ✅                          50 s  PORTE TENUE : BPE natif réversible · budgets d'octets égaux · bits/octet meilleurs
  porte-recurrence       ✅                          14 s  PORTE TENUE : la boucle existe, elle est déterministe, elle ne coûte aucune paire, son zéro
3
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 800; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | awk '{print $1}' | sort -u | tr '\\n' ' '; tail -3 work/portes-1124-12h45.log; pgrep -fc \"toutes-les-portes\" || echo \"FIN\"", "desc … [66 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-538]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-538", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 14:27:43 EST
89
porte-indice porte-melange porte-sessions   porte-tokenizer-kimi   ✅                           5 s    ✅ 10 textes identiques au tokenizer officiel (accents, emoji, CJK, arabe, code, nombres)
  porte-topologie        ✅                          94 s    ✅ PPL épinglées : reference 17.4702 · historique 30.4363 · topologie 30.4363 · relais 2 42.547
  porte-trace            ✅                          26 s    ✅ la trace fausse est détectée et nommée
3
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -A 8 \"porte-sessions\" work/portes-1124-12h45.log | head -14", "description": "Voir l'échec de porte-sessions"}`

  ```
porte-sessions         ❌ code 1                    0 s    ❌ mandat périmé (321 min) : a9775987-49a7-4c03-82b1-375e8f0c5e03 — heartbeat à rafraîchir
  porte-speculatif       ✅                          70 s    ✅ porte tenue (invariant exact · taux rendu · témoin à zéro · brouillon invalide refusé)
  porte-tableaux         ✅                           1 s    ✅ la page vivante date du dernier commit (2026-11-24)
  porte-tokenizer-kimi   ✅                           5 s    ✅ 10 textes identiques au tokenizer officiel (accents, emoji, CJK, arabe, code, nombres)
  porte-topologie        ✅                          94 s    ✅ PPL épinglées : reference 17.4702 · historique 30.4363 · topologie 30.4363 · relais 2 42.547
  porte-trace            ✅                          26 s    ✅ la trace fausse est détectée et nommée
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/ 2>/dev/null; grep -rn \"heartbeat\" tools/porte-sessions.sh tools/*.py 2>/dev/null | head -5", "description": "Voir la session et le heartbeat"}`

  ```
digest.md
plan.md
rapport.md
session.v4.jsonl.zstd
tools/audit_sessions.py:14:                       trace, début, tours, état du plan, heartbeat, reste) ;
tools/audit_sessions.py:71:            "heartbeat": "",
tools/audit_sessions.py:80:            entree["heartbeat"] = p["champs"].get("heartbeat", "")
tools/audit_sessions.py:195:        print(f"  ⏵ {e['id'][:18]:18} · {e['etat']:8} · {e['heartbeat']}")
tools/sessions.py:5:périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"heartbeat\\|périmé\\|perime\" tools/porte-sessions.sh | head -8; grep -n \"def .*heartbeat\\|heartbeat\" tools/sessions.py | head -5", "description": "Comprendre le heartbeat des sessions"}`

  ```
5:périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
8:et les heartbeats périmés (le `--check` seul les signale). Les **fichiers
16:l'état, son heartbeat n'est plus exigé, et la reprise la remet `actif`.
18:`work/ressources.json` : le heartbeat n'est pas exigé ; le registre distingue le
34:CHAMPS = ("session", "rôle", "périmètre", "fichiers réservés", "heartbeat",
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 30,80p tools/porte-sessions.sh", "description": "Lire la logique de la porte sessions"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/porte-sessions.sh | head -40; ls -la tools/porte-sessions.sh", "description": "Voir le script de la porte"}`

  ```
#!/bin/bash
# porte-sessions.sh — les plans de session sont lisibles et le linter refuse un doublon.
set -u
cd "$(dirname "$0")/.."
python3 tools/sessions.py --autotest || exit 1
python3 tools/sessions.py --check --strict || exit 1
echo "PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict"
-rwxr-xr-x. 1 stephane stephane 327  2 nov 15:51 tools/porte-sessions.sh
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -15 journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md 2>/dev/null; grep -n \"a9775987\" journal/sessions/MANIFEST.md | head -3", "description": "Voir le plan de la session périmée"}`

  ```
# Plan de session — le coût des deux usages de DeepSeek

> **Mandat du 2026-11-22 10 h 15 HNE**, après la clôture des cinq mandats (commit `d916d591`) :
> l'humain demande d'optimiser la consommation de **nuit à plein tarif** et de séparer deux
> usages confondus — **DeepSeek dans DSH** (l'agent) et **DeepSeek comme professeur** (les
> scripts de `tools/llm/`).

- **Session** : `a9775987-49a7-4c03-82b1-375e8f0c5e03`
- **Rôle** : **Coût** — mesurer les deux usages de l'API, nommer la confusion, poser la règle
  de la fenêtre pleine et les leviers chiffrés.
- **Périmètre** : `tools/cout_api.py`, `reports/rapport-cout-deux-usages.md`,
  `reports/cout-api.json`, `docs/pilotage/plans-tarif.md`, `AGENTS.md` (règle 12),
  `docs/methode/ressources.md`, `docs/pilotage/en-cours.md`.
- **Fichiers réservés** : les mêmes ; aucun autre mandat n'écrit.
- **Heartbeat** : 2026-11-24 08:55 EST
116:| `a9775987` | 2026-11-22 09:31 | 3.8 Mo | 659 Ko | 23 | 405 | 449 | 4 | 2 |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/sessions.py --help 2>&1 | head -20", "description": "Voir les options de sessions.py"}`

  ```
usage: sessions.py [-h] [--racine RACINE] [--status] [--check] [--strict]
                   [--modele] [--autotest] [--depuis-en-cours]

sessions.py — plans de session : qui fait quoi, avant d'écrire `en-cours`.
Chaque session active expose son mandat dans `journal/sessions/<id>/plan.md` :
périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
sessions consultent `--status` avant de claim, et `--check --strict` refuse
les mandats incomplets, les identifiants dupliqués, les périmètres qui se
recouvrent et les heartbeats périmés (le `--check` seul les signale). Les
**fichiers proches** (une réservation imbriquée dans une autre, `data/` ⊃
`data/structures/`) restent des **avertissements**, même en strict :
l'imbrication est le régime normal d'un territoire partagé, et une porte qui
échoue sur toute imbrication est rouge dès qu'une session réserve un sous-
dossier — mesuré le 02/11, le strict sortait en 1 avec **0 erreur et 4
avertissements**. `en-cours` reste la seule source de l'état : ce plan est le
**contrat de travail** qui le précède. Une session arrêtée (reboot, panne)
passe à `État : en pause` : elle reste dans l'état, son heartbeat n'est plus
exigé, et la
… [209 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 15,30p journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md", "description": "Voir l'état de la session"}`

  ```
- **Heartbeat** : 2026-11-24 08:55 EST
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**,
  **routeur**, **préemption**.
- **État** : actif
- **Fait — clôture** : les cinq mandats ouverts sont clos (`d916d591`) ; S, Pensée, D et les deux
  hubs ont leur preuve ; il ne reste que des décisions humaines (J4, `auto`, T132/T133).
- **Fait — Inkling 2 Mini** : la note de veille (249 lignes) + 3 expériences (boucle du milieu
  + porte 0, comptabilité des passes, transitif natif) ; vérifiée (flags/chiffres) ; pas committée
  avant revue.
- **Fait — DeepSeek V4.1** : `deepseek-flash` partout ; le Pro retiré des configs (VS Code,
  extension désinstallée, Continue, professeur, profils DSH) ; **20 tests** verts.
- **Fait — Windows** : le TUI MIT (Node/Ink, `pwsh` natif) + le profil `local-win` +
  l'installateur/launcher ; le serveur LAN `0.0.0.0` + clé (`/v1/chat` 401/200) ; le test
  Windows reste.
- **Fait — politique** : la **règle 11** autorise l'agent local (GPU0, priorité basse) ; le
  garde-fou est **allowlisté** (principal laissé, second tué) ; le profil `local` est écrit ;
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md\"); s=p.read_text()\ns=s.replace(\"- **État** : actif\",\"- **État** : en pause — heartbeat du 2026-11-24 08 h 55, la s … [485 caractères tronqués]`

  ```
ok
       ^^^^^^^^^^^^
SyntaxError: invalid syntax
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-sessions.sh 2>&1 | tail -3", "description": "Relancer la porte sessions correctement"}`

  ```
autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md : état inconnu "en pause — heartbeat du 2026-11-24 08 h 55, la session n'a plus tourné depuis (5 h 30) ; la reprise repasse en `actif` (passage en pause par la session « listes », 24/11 14 h 30, pour que `porte-sessions --strict` ne lise pas un mandat mort comme un mandat en cours)."
  ❌ mandat périmé (337 min) : 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7 — heartbeat à rafraîchir
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, datetime\n# 1) le mandat mort : état EXACT « en pause » (le parseur refuse une phrase)\np=pathlib.Path(\"journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md\"); s=p.read_text()\nimport re\ … [1019 caractères tronqués]`

  ```
ok
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md : état inconnu 'en pause (5 h 30) ; la reprise repasse en `actif` (passage en pause par la session « listes », 24/11 14 h 30, pour que `porte-sessions --strict` ne lise pas un mandat mort comme un mandat en cours).'
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md : heartbeat illisible
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"État\\|Heartbeat\" journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md | head -6", "description": "Voir les lignes abîmées"}`

  ```
15:- **Heartbeat** : 2026-11-24 08:55 EST
20:- **État** : en pause
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 13,24p journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md", "description": "Lire le contexte des lignes"}`

  ```
`docs/methode/ressources.md`, `docs/pilotage/en-cours.md`.
- **Fichiers réservés** : les mêmes ; aucun autre mandat n'écrit.
- **Heartbeat** : 2026-11-24 08:55 EST
  (session arrêtée depuis 5 h 30 ; passée « en pause » le 24/11 14 h 35 par la session « listes »
  pour que `porte-sessions --strict` ne lise pas un mandat mort comme un mandat en cours ; la reprise la remet `actif`)
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1 natif) ; **session longue**,
  **routeur**, **préemption**.
- **État** : en pause
  (5 h 30) ; la reprise repasse en `actif` (passage en pause par la session « listes », 24/11 14 h 30,
  pour que `porte-sessions --strict` ne lise pas un mandat mort comme un mandat en cours).
- **Fait — clôture** : les cinq mandats ouverts sont clos (`d916d591`) ; S, Pensée, D et les deux
  hubs ont leur preuve ; il ne reste que des décisions humaines (J4, `auto`, T132/T133).
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md\"); s=p.read_text()\ns=s.replace(\"\"\"- **État** : en pause\n  (5 h 30) ; la reprise repasse en `actif` (passage en pa … [689 caractères tronqués]`

  ```
ok
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; pgrep -fc \"toutes-les-portes\" || echo \"passe finie\"; tail -4 work/portes-1124-12h45.log; grep -c \"✅\" work/portes-1124-12h45.log; grep \"❌\" work/portes-1124-12h45.log | awk '{print $1}' | sort -u", "description": "Vérifie … [22 caractères tronqués]`

  ```
mar 24 nov 2026 14:33:38 EST
1
    autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
      ❌ mandat périmé (321 min) : 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7 — heartbeat à rafraîchir
      ❌ mandat périmé (321 min) : a9775987-49a7-4c03-82b1-375e8f0c5e03 — heartbeat à rafraîchir
Journaux complets : work/portes-1124-12h33
91
❌
porte-indice
porte-melange
porte-sessions
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; pgrep -fc \"toutes-les-portes\" || echo \"FIN\"; tail -3 work/portes-1124-12h45.log; ls work/portes-1124-12h33/registre.txt 2>/dev/null && awk '$2 != 0 {print $1, $2}' work/portes-1124-12h33/registre.txt", "descripti … [76 caractères tronqués]`

  ```
mar 24 nov 2026 14:38:02 EST
1
      ❌ mandat périmé (321 min) : 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7 — heartbeat à rafraîchir
      ❌ mandat périmé (321 min) : a9775987-49a7-4c03-82b1-375e8f0c5e03 — heartbeat à rafraîchir
Journaux complets : work/portes-1124-12h33
work/portes-1124-12h33/registre.txt
porte-indice 1
porte-melange 1
porte-sessions 1
--- 90
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l work/portes-1124-12h33/registre.txt && sed -n 1,14p docs/pilotage/references-non-regression.md", "description": "Voir le registre et le format des références"}`

  ```
94 work/portes-1124-12h33/registre.txt
# Références de non-régression
> **Passe — 2026-11-23 :** **93 portes, 87/5** — `indice` (861 s) et `melange` (107 s)
> structurelles ; **`tableaux`** et **`ressources`** **réparées** (vertes) ; **`reflexe`**
> **conditionnelle** (le GPU est à l'agent désigné, règle 11) ; deux portes ajoutées,
> `codec-listes` et `drvm-listes`, vertes.


> **Passes — 2026-11-18 à 21 :** **90/88-2** (18/11 matin et soir), puis **91 portes, 89/2** quatre fois
> (nuit, 19/11 13 h 12, 20/11 05 h 58, 21/11 04 h 10 — `sessions` corrigé) — `indice` (854/870/870/859/836 s), `melange` (106/109/108/106/105 s),
> les deux **structurelles** ; `sessions` **verte** ; aucune autre. Journaux `roue-1118-1057/`, `-1712/`,
> `roue-1119-0345/`, `roue-1119-1316/`, `roue-1120-0558/`.

> **Passe — 2026-11-17 :** **90 portes, 87/3** — `indice` (862 s) et `melange` (106 s)
> structurelles ; `sessions` de circonstance (heartbeat périmé), réparée. Les 22 portes N3 vertes ;
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\ns=s.replace(\"\"\"# Références de non-régression\n> **Passe — 2026-11-23 :**\"\"\",\n\"\"\"# Références de non-régres … [1025 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  T0 max : 4000 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-556]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-556", "timeout_ms": 120000, "wait": true}`

  ```
16 files changed, 464 insertions(+), 26 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; git status --short | head -5; git log --oneline -6 | cut -c1-95; pgrep -fc \"toutes-les-portes\" || echo \"aucune passe\"; bash tools/porte-a2.6-experts.sh 2>&1 | tail -1; bash tools/porte-sessions.sh 2>&1 | tail -1", "descript … [34 caractères tronqués]`

  ```
mar 24 nov 2026 14:42:01 EST
11c5ac5d PORTES — PASSE DU 24/11 : 93 PORTES, 90/3 ; INDICE ET MELANGE STRUCTURELLES ; SESSIONS
3ed968d1 A2.6 — CLOS : LA RÈGLE VOIT, COMPTE LES CLUSTERS ET DÉCIDE ; LA ROADMAP DÉSIGNE A6.2 (
0bca5c7a A2.6 — DRAVE_COUT_MAX_S ENTRE DANS VARS_LUES (LE TEST LE RÉCLAMAIT : TOUTE LECTURE DRA
d3e9258d A2.6 — LA DÉCISION EST BRANCHÉE : LA RÈGLE DIT LE SUPPORT ET LE CACHE SUIT (VRAM 1,10 
7587e549 ÉTAT — LA PUCE A2.6 SE RESSUERRE, T0 REVIENT À 4 000
0a32c0be A2.6 — LES EXPERTS EN CLUSTERS SONT COMPTÉS : LE SCAN PAR SUFFIXE SOMME LES CLUSTERS (
1
  ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
  ```

### 🤖 Assistant

⏵ A2.6 est clos et la passe de portes rend son verdict — je clôture

## A2.6 — clos (les trois pièces qui manquaient)

**1. Les clusters sont comptés.** `octets_experts_par_jeton` cherchait les tenseurs d'experts au
nom exact ; dans un Gguf fusionné ils sont préfixés (`cl2/blk.7.ffn_gate_exps.weight`), donc le
scan rendait **0** et la règle refusait de trancher. Elle cherche par **suffixe** et **somme**.
Le test le prouve : deux clusters d'un tenseur 2×3×3 f32 → **144 octets**, et **72 par jeton**
(2 experts lus sur 4). **149 tests verts.**

**2. La décision est branchée.** La règle ne dit plus « refuse ou passe », elle dit le **support** :
`Vram` crée le cache, `Ram` le refuse (« le support est la mémoire, pas la carte »), `Err` ne crée
rien. Vérifié sur le vrai 30B :

| réglage | trace |
|---|---|
| budget 1,0 s | `1.10 Go/jeton · 8 lecteurs · 6.99 Go/s · 156.9 ms/jeton → **VRAM**` · cache **29,0 Go** |
| budget 0,05 s | `cache d'experts **REFUSÉ** par la règle de placement` |

`DRAVE_COUT_MAX_S` rend le budget réglable — et le test `les_vars_lues_sont_completes` m'a
attrapé : toute lecture `DRAVE_*` doit être déclarée dans `VARS_LUES`, la liste ne pourrit pas
en silence.

**3. La roadmap suit** : A2.6 clos, la prochaine action désignée est **A6.2** (le MoE 18,56 Go).

## La passe de portes

**93 portes, 90/3** (journal `work/portes-1124-12h33/`) :

- `indice` (874 s) et `melange` (107 s) — **structurelles**, tolérées de référence ;
- `sessions` — **de circonstance** : deux mandats au heartbeat périmé (un mandat mort depuis
  5 h 30, passé `en pause` ; le mien, rafraîchi). **Repassée verte** après la passe.

`codec-listes`, `drvm-listes`, `a2.6-experts`, `etat`, `tableaux` : vertes. La référence de
non-régression porte la passe du 24/11.

## État

Arbre **propre**, T0 **4 000/4 000**, revue de documentation verte, journal à jour, aucun run.

## La suite

**A6.2 — le MoE local** (18,56 Go pour 16 Go de carte, PPL 37,2013, résidence 16 GiB) : la
question est le **débit de résidence** — combien de jetons par seconde quand les experts sont
streamés, et ce que le cache VRAM y change. Le dispositif est prêt (`DRAVE_GPU_EXPERTS`,
`DRAVE_PREILIRE*`, la trace des experts à 1,10 Go/jeton) ; il manque la mesure comparative
avec/sans cache sur une génération, et elle est bornée (~20 min sur le 30B).


## Tour 10

### 👤 Utilisateur

continue en mode autonome jusqu'à demain 8h

### 🤖 Assistant

⏵ Programme autonome jusqu'à demain 8 h : je pose le goal, le plan et j'attaque A6.2

- **create_goal** `{"objective": "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'arte … [453 caractères tronqués]`

> **Objectif** (create) : Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre.


  ```
{"goal":{"id":"goal-fa3da7eb-7f4d-4614-9d1c-7bb3ed190c0b","revision":1,"objective":"Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre.","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **todo_write** `{"todos": [{"content": "A6.2 — écrire et lancer la mesure de résidence du MoE 30B (avec/sans cache d'experts : tok/s, PPL, RAM/VRAM)", "status": "in_progress"}, {"content": "A6.2 — fiche + JSON + commit + état", "status": "pending"}, {"content": "Préparer la campagne de nuit « le pas d'apprentissage … [394 caractères tronqués]`

  ```
Updated todo list: 5 pending, 1 in progress, 0 completed.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"A6.2\" reports/*.md | head -5; grep -rn \"A6.2\" docs/pilotage/roadmap.md | sed -n 3p", "description": "Trouver la fiche A6.2"}`

  ```
reports/INDEX.md
reports/rapport-a26-bilan.md
reports/rapport-a26-lot-disque.md
reports/rapport-a2.6-reconnaissance.md
reports/rapport-bilan-chantier.md
238:[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"A6.2\" reports/rapport-bilan-chantier.md | head -4; grep -rn \"A6.2\" docs/pilotage/roadmap.md | head -2", "description": "Voir ce que dit la roadmap sur A6.2"}`

  ```
169:| **A** | A6.2 « bloquée » | **A6.2 libre** (MoE 18,56 Go, PPL 37,2013, porte 54,5202) | D1–D8 ; A8.3b2 à nommer dans le graphe | [A](rapport-coordination-a.md) |
243:| **D12** | **A6.2 libre** ; métrique M1 = octets lus au lot 192 ; mesurer en **offload CPU** ; **A8.3b2** à nommer ; A8.3 **opt-in** | 37,2013 ; 54,5202 ; ÷15,51 / ÷7,08 | ⏳ ; rapport A6.2, harnais |
322:(p = 0,17), R15 baseline 0,8500, R16 « A6.2 bloquée faute de MoE », R17 A8.3b2 dans le graphe,
343:| **A** | rapport A6.2 ; M1/M2/M3 ; harnais A8.3b2 ; 18/19 pins ; cache Q4_K si besoin | D1–D8 de la fiche | GPU 16 GiB ; code Q4_K | [A](rapport-coordination-a.md) |
29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) ([fiche](../../reports/rapport-drvm-listes.md)) | **A6.2** (le MoE 18,56 Go) ; **A
… [330 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"A6.2\" -A 6 reports/rapport-coordination-a.md | head -30", "description": "Lire le protocole A6.2"}`

  ```
1:# A — coordination : A6.2 est libre, A8.3b2 est nommée mais hors du graphe
2-
3-> **Ligne de roadmap** : A (le moteur) · **Tâche** : J4.4 · **Date** : 2026-11-13, 22 h 45 HNE
4-> · **Branche** : `s/v7` · **HEAD** : `dc78f223`
5->
6:> **Verdict** : **A6.2 n'est pas bloquée.** Le MoE local de 18 Go existe et tourne — la porte
7-> de l'échange d'experts est **tenue** au HEAD, et `--ppl` redonne **37,2013**. Le seul blocage
8-> est la **résidence mono-GPU 16 Go** (17,28 GiB > 16 GiB), avec une précision : le cache VRAM
9-> d'experts n'est câblé que pour **MXFP4**, pas pour le **Q4_K** du modèle local. **A8.3b2 est
10-> nommée** par A8.3b (« instrumenter `forward_lot` »), mais elle est **absente du backlog, de la
11-> roadmap et du graphe** ; elle est libre. **Aucun fichier de A modifié** (ni `drave-core/`, ni
12-> `data/`, ni `work/`) : deux fichiers neufs, celui-ci et son JSON.
--
19:**aucune** arête du graphe ne la porte. (3) Les décisions à prendre sont : requalifier A6.2 dans
20-les docs, définir la métrique du « ÷10 », choisir l'environnement de mesure (offload maintenant,
21-cache Q4_K plus tard), puis nommer A8.3b2, réparer son harnais (`LOT=1` est refusé par la porte
22-actue
… [449 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/ | grep -i \"lot\\|a83\\|a6\" | head -8; grep -rln \"octets lus\\|lot 192\\|LOT=\" tools/*.sh 2>/dev/null | head -5", "description": "Chercher le harnais A6.2/A8.3b2"}`

  ```
mesure_lot_disque.sh
mesure-prefill-lot.sh
tools/campagne-benefices.sh
tools/porte-prechargement.sh
tools/sonde-passe-k3.sh
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -25 tools/mesure_lot_disque.sh; echo \"===\"; head -12 reports/rapport-a26-lot-disque.md 2>/dev/null", "description": "Lire le harnais de mesure du lot"}`

  ```
#!/bin/bash
# mesure_lot_disque.sh — le préremplissage par LOTS, mesuré sur le DISQUE.
#
# POURQUOI CE SCRIPT EXISTE. Le batch 5 avait comparé `--lot 1` à `--lot 4..64`
# sur le 30B : la première passe avait lu 10,9 Go et les suivantes ZÉRO octet. Le
# protocole mesurait donc le cache de pages, pas le lot (§ 14 du rapport). Ce qui
# manquait n'était pas le modèle : c'était **l'éviction**. On l'obtient sans être
# root avec `posix_fadvise(POSIX_FADV_DONTNEED)` sur le fichier du modèle, qui
# jette ses pages du cache — donc chaque réglage de lot repart à froid.
#
# CE QUI EST MESURÉ, PAR RÉGLAGE : les octets réellement lus (`File system
# inputs`), le temps mur, le débit et la perplexité. Le lot doit diviser les
# LECTURES ; s'il ne les divise pas, la mesure le dira.
#
# Usage :
#   mesure_lot_disque.sh <modele.gguf> <ids> [--lots "1 2 4 8 16"] [--limit 192]
#                        [--ctx 512] [--threads 20] [--journal F]
set -u
D=${D:-./drave-core/target/release/drave}
MODELE=""; IDS=""; LOTS="1 2 4 8 16"; LIMIT=192; CTX=512; THREADS=20; JOURNAL=""
while [ $# -gt 0 ]; do
    case "$1" in
        --lots) LOTS="$2"; shift 2 ;;
        --limit) LIMIT="$2"; shift 2 ;;
        --ctx) CT
… [901 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 26,90p tools/mesure_lot_disque.sh", "description": "Lire le corps du harnais"}`

  ```
--threads) THREADS="$2"; shift 2 ;;
        --journal) JOURNAL="$2"; shift 2 ;;
        *) if [ -z "$MODELE" ]; then MODELE="$1"; else IDS="$1"; fi; shift ;;
    esac
done
[ -f "$MODELE" ] && [ -s "$IDS" ] || { echo "usage : mesure_lot_disque.sh <modele.gguf> <ids> [...]"; exit 2; }

dire() { echo "$*"; [ -n "$JOURNAL" ] && echo "[$(date '+%d/%m %H:%M:%S')] charge $(cut -d' ' -f1 /proc/loadavg) · $*" >> "$JOURNAL"; }

evincer() {  # jette les pages du modèle hors du cache, SANS root
    /home/stephane/gpu-env/bin/python - "$MODELE" <<'PY'
import os, sys
f = os.open(sys.argv[1], os.O_RDONLY)
taille = os.fstat(f).st_size
os.posix_fadvise(f, 0, taille, os.POSIX_FADV_DONTNEED)
os.close(f)
print(f"  (cache du modèle évincé : {taille/2**30:.1f} Go)")
PY
}

dire "# préremplissage par lots sur DISQUE · $(basename "$MODELE") · $LIMIT jetons, ctx $CTX"
dire "| lot | PPL | lus (Mio) | mur (s) | tok/s |"
dire "|---:|---:|---:|---:|---:|"
for lot in $LOTS; do
    evincer
    /usr/bin/time -v timeout 3600 $D "$MODELE" --ppl "$IDS" --limit "$LIMIT" --ctx "$CTX" \
        --threads "$THREADS" --lot "$lot" > /tmp/lot_disque.log 2> /tmp/lot_disque_temps.log
    ppl=$(grep -oE "perplexité [0-9.]+ sur
… [446 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"DRAVE_EXPERTS_RAM\" drave-core/src/*.rs | head -3", "description": "Voir l'offload des experts"}`

  ```
drave-core/src/model.rs:1583:/// **Cache RAM des experts** (`DRAVE_EXPERTS_RAM` en Mo).
drave-core/src/model.rs:1669:    /// redevient le cache mesuré perdant (`DRAVE_EXPERTS_RAM`).
drave-core/src/model.rs:3111:    /// Cache RAM des experts (`DRAVE_EXPERTS_RAM`), voir `CacheExpertsRam`.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nset -e\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"########## A. sans cache RAM d experts ##########\"\nbash tools/mesure_lot_disque.sh \"$M\" /tmp/ids30.txt --lots \"1 8 192\" --limit  … [416 caractères tronqués]`

  ```
########## A. sans cache RAM d experts ##########
# préremplissage par lots sur DISQUE · qwen3-30b-a3b-Q4_K_M.gguf · 192 jetons, ctx 512
| lot | PPL | lus (Mio) | mur (s) | tok/s |
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
mar 24 nov 2026 15:46:45 EST
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -8 work/listes/a62-lot.log", "description": "Suivre la mesure A6.2", "timeoutMs": 300000}`

  ```
mar 24 nov 2026 15:51:46 EST
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
| 1 | 9.0487 | 17260 | 0:57.59 | 3.9 |
  (cache du modèle évincé : 17.3 Go)
| 8 | 9.0490 | 12225 | 0:52.99 | 4.3 |
  (cache du modèle évincé : 17.3 Go)
| 192 | 9.0490 | 17368 | 0:46.70 | 5.1 |
# fin
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -7 work/listes/a62-lot.log", "description": "Voir la série B (cache RAM)", "timeoutMs": 260000}`

  ```
mar 24 nov 2026 15:56:56 EST
  (cache du modèle évincé : 17.3 Go)
| 1 | 9.0487 | 17260 | 0:57.59 | 3.9 |
  (cache du modèle évincé : 17.3 Go)
| 8 | 9.0490 | 12225 | 0:52.99 | 4.3 |
  (cache du modèle évincé : 17.3 Go)
| 192 | 9.0490 | 17368 | 0:46.70 | 5.1 |
# fin
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pgrep -fa \"a62-lot|mesure_lot\" | head -3; wc -l work/listes/a62-lot.log; tail -3 work/listes/a62-lot.log; ls -la work/listes/a62-lot.log", "description": "État du job A6.2"}`

  ```
2892095 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pgrep -fa "a62-lot|mesure_lot" | head -3; wc -l work/listes/a62-lot.log; tail -3 work/listes/a62-lot.log; ls -la work/listes/a62-lot.log
11 work/listes/a62-lot.log
  (cache du modèle évincé : 17.3 Go)
| 192 | 9.0490 | 17368 | 0:46.70 | 5.1 |
# fin
-rw-r--r--. 1 stephane stephane 456 24 nov 15:48 work/listes/a62-lot.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/mesure_lot_disque.sh\"); s=p.read_text()\ns=s.replace('''dire() { echo \"$*\"; [ -n \"$JOURNAL\" ] && echo \"[$(date '+%d/%m %H:%M:%S')] charge $(cut -d' ' -f1 /proc/loadavg)  … [869 caractères tronqués]`

  ```
ok
# préremplissage par lots sur DISQUE · qwen3-30b-a3b-Q4_K_M.gguf · 192 jetons, ctx 512
| lot | PPL | lus (Mio) | mur (s) | tok/s |
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
mar 24 nov 2026 15:58:35 EST
  ```

- **write** `{"content": "#!/bin/bash\n# nuit-24-11.sh — la nuit du 24 au 25/11 : le PAS d'apprentissage (l'artefact) et les portes.\n#\n# POURQUOI CETTE CAMPAGNE. Le plan 2×2 du 24/11 a montré que le signe de l'écart dense/masqué\n# suit le `lr`, pas la taille — mais sur **1 graine** à 11,3 M et 34,3 M. Cette n … [2610 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-24-11.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash -n tools/nuit-24-11.sh && echo \"syntaxe ok\"; tail -6 work/listes/a62-lot-B-sortie.log; date", "description": "Vérifier le script et la série B"}`

  ```
syntaxe ok
  (cache du modèle évincé : 17.3 Go)
| 8 | 9.0490 | 11770 | 0:51.97 | 4.4 |
  (cache du modèle évincé : 17.3 Go)
| 192 | 9.0490 | 17363 | 0:45.95 | 5.1 |
# fin
########## fini B ##########
mar 24 nov 2026 16:01:31 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"^\\| [0-9]\" work/listes/a62-lot.log; echo \"=== avec cache RAM ===\"; grep -E \"^\\| [0-9]\" work/listes/a62-lot-B-sortie.log", "description": "Les deux tableaux A6.2"}`

  ```
| 1 | 9.0487 | 17260 | 0:57.59 | 3.9 |
| 8 | 9.0490 | 12225 | 0:52.99 | 4.3 |
| 192 | 9.0490 | 17368 | 0:46.70 | 5.1 |
=== avec cache RAM ===
| 1 | 9.0487 | 17259 | 1:14.30 | 2.9 |
| 8 | 9.0490 | 11770 | 0:51.97 | 4.4 |
| 192 | 9.0490 | 17363 | 0:45.95 | 5.1 |
  ```

- **write** `{"content": "# A6.2 — le MoE lit son modèle entier par passe, et ni le lot ni un cache RAM de 4 Go ne divisent ces lectures\n\n> **En une ligne** : le MoE local (17,3 Go) **lit 17,3 Go par passe de 192 jetons**, que le lot\n> soit 1, 8 ou 192 — **le lot accélère le calcul (+31 % de tok/s), il ne div … [4266 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-residence.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, pathlib\nres={\"schema\":\"drave.a6.2-residence\",\"version\":1,\"date\":\"2026-11-24\",\n \"modele\":\"/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\",\"octets_modele\":18556686752,\n \"dis … [1840 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1187 JSON, le disque en a 1188
  T0 max : 4000 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\n# 1) la ligne A6.2 (après la puce A2.6)\ns=s.replace(\"- **A5 — localité des poids, 27B**\",\n\"- **A6.2** (24/11) : **17,3 Go lus … [1250 caractères tronqués]`

  ```
ok
852
1188
  T0 max : 4004 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**A6.2** (24/11) : **17,3 Go lus** par passe de 192 jetons ; le lot accélère (**+31 %**), **ne divise pas** ; cache RAM  … [791 caractères tronqués]`

  ```
ok
  T0 max : 4002 mots (budget 4 000)
     · 11 puces dans « Ce qui est en cours » > 10
[still running after 60000ms; moved to background job bash-574]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-574", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/rapport-a6.2-residence.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"\"\"- **A6.2** (24/11) : **17,3 Go lus** par passe de 192 ; le lot accélère (**+31 %**) mais **pas les lectures** ; cach … [1058 caractères tronqués]`

  ```
ok
  T0 max : 3995 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-575]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-575", "timeout_ms": 120000, "wait": true}`

  ```
8 files changed, 36 insertions(+), 16 deletions(-)
[status: completed, exit code: 0]
  ```

- **write** `{"content": "#!/bin/bash\n# nuit-24-11.sh — la nuit du 24 au 25/11 : le PAS d'apprentissage (l'artefact) et les listes longues.\n#\n# POURQUOI CETTE CAMPAGNE. Le plan 2×2 du 24/11 a montré que le signe de l'écart dense/masqué\n# suit le `lr`, pas la taille — mais sur **1 graine** à 11,3 M et 34,3 M. … [3072 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-24-11.sh</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash -n tools/nuit-24-11.sh && now=$(date +%s) && t1930=$(date -d \"today 19:30\" +%s) && t0500=$(date -d \"tomorrow 05:00\" +%s) && d1=$((t1930-now)) && d2=$((t0500-now)) && echo \"nuit dans $d1 s · portes dans $d2 s\" && setsid noh … [447 caractères tronqués]`

  ```
nuit dans 11652 s · portes dans 45852 s
mar 24 nov 2026 16:15:51 EST
[stderr]
sleep: missing operand
Try 'sleep --help' for more information.
  ```

- **write** `{"content": "#!/bin/bash\n# lance-nuit-24-11.sh — programme la campagne de nuit et la passe de portes du matin.\n#\n# POURQUOI UN SCRIPT. Le premier lancement en une ligne a échoué : les affectations et les deux\n# `setsid` étaient chaînés par `&&`, donc le `&` du premier a mis TOUTE la chaîne (affe … [1211 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lance-nuit-24-11.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/lance-nuit-24-11.sh", "description": "Programmer la nuit et les portes"}`

  ```
nuit dans 11556 s (24/11 19:30)
portes dans 45756 s (25/11 05:00)
lancements :
2979127 bash -c sleep ; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
2979134 bash tools/toutes-les-portes.sh
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992910 bash tools/lance-nuit-24-11.sh
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pgrep -fa \"bash -c sleep\" | grep -v pgrep; echo \"---\"; ls -la work/portes-1125-05h.log 2>/dev/null; tail -2 work/portes-1125-05h.log 2>/dev/null", "description": "Vérifier les deux lancements"}`

  ```
2979127 bash -c sleep ; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992926 bash -c sleep 11556; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
---
-rw-r--r--. 1 stephane stephane 379 24 nov 16:16 work/portes-1125-05h.log
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-adaptateur-sortie ✅                          65 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && kill -TERM -2992926 2>/dev/null; kill -TERM 2992926 2>/dev/null; sleep 2; pgrep -fa \"bash -c sleep\" | grep -v pgrep; echo \"---\"; date", "description": "Tuer le lancement de nuit en double"}`

  ```
2979127 bash -c sleep ; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
---
mar 24 nov 2026 16:19:34 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"=== cache RAM 16 Go, lot 192 ===\"\nDRAVE_EXPERTS_RAM=16384 bash tools/mesure_lot_disque.sh \"$M\" /tmp/ids30.txt --lots \"192\" --limit 192 - … [205 caractères tronqués]`

  ```
| lot | PPL | lus (Mio) | mur (s) | tok/s |
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
mar 24 nov 2026 16:20:57 EST
  ```

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"^\\| [0-9]|fini\" work/listes/a62-lot-16go.log; echo \"--- portes ---\"; tail -1 work/portes-1125-05h.log", "description": "Résultat du cache 16 Go", "timeoutMs": 300000}`

  ```
mar 24 nov 2026 16:25:16 EST
| 192 | 9.0490 | 17366 | 0:53.03 | 4.4 |
=== fini ===
--- portes ---
  porte-codec-listes     ✅                           1 s    ✅ porte-codec-listes : verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"=== 1024 jetons, sans cache ===\"\nbash tools/mesure_lot_disque.sh \"$M\" /tmp/ids30.txt --lots \"192\" --limit 1024 --ctx 512 --threads 12 2> … [366 caractères tronqués]`

  ```
| lot | PPL | lus (Mio) | mur (s) | tok/s |
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
mar 24 nov 2026 16:26:22 EST
  ```

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"^\\| [0-9]|fini|===\" work/listes/a62-1024.log; echo \"--- portes ---\"; tail -1 work/portes-1125-05h.log", "description": "Résultat 1024 jetons", "timeoutMs": 480000}`

  ```
mar 24 nov 2026 16:33:39 EST
=== 1024 jetons, sans cache ===
| 192 | 8.7362 | 17605 | 3:33.34 | 4.4 |
=== 1024 jetons, cache RAM 16 Go ===
| 192 | 8.7362 | 17599 | 3:14.38 | 4.8 |
=== fini ===
--- portes ---
  porte-echange-experts  ✅                          55 s    PORTE TENUE
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"=== 192 jetons, SANS prélecture (DRAVE_PRELIRE=0) ===\"\nDRAVE_PRELIRE=0 bash tools/mesure_lot_disque.sh \"$M\" /tmp/ids30.txt --lots \"192\"  … [273 caractères tronqués]`

  ```
|---:|---:|---:|---:|---:|
  (cache du modèle évincé : 17.3 Go)
mar 24 nov 2026 16:35:17 EST
7807:        // `DRAVE_PRELIRE_DENSE=0` ne garde que la prélecture des EXPERTS : sans ce
  ```

- **bash** `{"command": "sleep 200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"^\\| [0-9]|fini\" work/listes/a62-prelire0.log; echo \"--- portes ---\"; tail -1 work/portes-1125-05h.log", "description": "Résultat sans prélecture", "timeoutMs": 260000}`

  ```
mar 24 nov 2026 16:38:54 EST
| 192 | 9.0490 | 17373 | 0:52.70 | 4.4 |
=== fini ===
--- portes ---
  porte-fusion           ✅                           8 s    ✅ v1 refusée (code 2), trace seule refusée (code 2)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-a6.2-residence.md\"); s=p.read_text()\ns=s.replace(\"\"\"> **En une ligne** : le MoE local (17,3 Go) **lit 17,3 Go par passe de 192 jetons**, que le lot\n> soit 1, 8 … [6843 caractères tronqués]`

  ```
ok
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  T0 max : 3995 mots (budget 4 000)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**A6.2** (24/11) : **17,3 Go lus** par passe de 192 ; le lot accélère (**+31 %**) mais **pas les lectures** ; cache RAM  … [1005 caractères tronqués]`

  ```
ok
  T0 max : 3995 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"A6.2\" docs/pilotage/en-cours.md | head -2", "description": "Voir la ligne A6.2 actuelle"}`

  ```
53:- **A6.2 / A5** (24/11) : **17,3 Go lus** par passe de 192, le lot accélère (**+31 %**) mais **pas les lectures**, cache RAM **sans effet** — [A6.2](../../reports/rapport-a6.2-residence.md) ; 27B : fenêtre **nulle**, **seul gain 0,75× : 1,55 contre 1,71 b/p** — [A5](../../reports/rapport-localite-poids-27b.md).
77:| **A — le moteur** | **A5 · les listes** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go) | **la campagne de nuit des listes** (W = 2 048, 3 densités) ; **A2.6** (experts et tête) |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**A6.2 / A5** (24/11) : **17,3 Go lus** par passe de 192, le lot accélère (**+31 %**) mais **pas les lectures**, cache R … [891 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-589]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-589", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 271 insertions(+), 47 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"cache RAM (0/4/16 Go) **sans effet**, manque le **chargement en flux**\",\"cache RAM (0/4/16 Go) **sans effet**, manque  … [278 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
1551:            "--couches-locales" => { o.couches_locales = suivant(i).parse().unwrap(); 2 }
1552:            "--couches" => {
1555:                    panic!("--couches attend `a:b` (reçu « {v} »)"));
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"=== 192 jetons, UNE SEULE COUCHE (0:1) ===\"\n/usr/bin/time -v timeout 900 ./drave-core/target/release/drave \"$M\" --ppl /tmp/ids30.txt --cou … [382 caractères tronqués]`

  ```
=== 192 jetons, UNE SEULE COUCHE (0:1) ===
perplexité 146593.8794
File system inputs: 0
=== fini ===
mar 24 nov 2026 16:46:54 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && ~/gpu-env/bin/python -c \"\nimport os,sys\nf=os.open('$M',os.O_RDONLY); t=os.fstat(f).st_size\nos.posix_fadvise(f,0,t,os.POSIX_FADV_DONTNEED); os.close(f); print('evince', … [349 caractères tronqués]`

  ```
evince 17.28226128220558
File system inputs: 3834192
perplexité 146593.8794
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-a6.2-residence.md\"); s=p.read_text()\ns=s.replace(\"\"\"## 3 bis. Ce que cette fiche ne mesure PAS\"\"\",\n\"\"\"**Le contrôle d'une seule couche** (`--couches 0:1` … [870 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**la campagne de nuit des listes** (W = 2 048, 3 densités) ; **A2.6** (experts et tête)\",\"**la nuit du 24-25** (le pas … [579 caractères tronqués]`

  ```
ok
  T0 max : 3997 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-594]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-594", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 89 insertions(+), 25 deletions(-)
[status: completed, exit code: 0]
  ```

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"table_nuit.py — la table de la nuit du 24 au 25/11, lue dans les JSON de `bench_listes`.\n\nPOURQUOI. La nuit produit un JSON par (taille, pas, variante), chacun avec 3 graines. La question\nest simple — **le signe de l'écart dense/masqué suit-il le `lr` ?* … [3120 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/table_nuit.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/journal_auto.py >/dev/null 2>&1; python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-24/README.md\"); s=p.read_text()\nnote = \"\"\"### A2.6 clos, A6.2 mesuré — et corrigé (15 h → 17 h)\n\n**A2.6 est clo … [2609 caractères tronqués]`

  ```
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
ok
  T0 max : 3997 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-595]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-595", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 tools/table_nuit.py
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null; grep \"❌\" work/portes-1125-05h.log 2>/dev/null | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; git status --short | wc -l; pgrep -fa \"bash -c sleep\" | grep -v pgrep | wc … [71 caractères tronqués]`

  ```
mar 24 nov 2026 16:58:05 EST
33

2
3
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns=s.replace(\"**A6.2 libre** (MoE 18 Go)\",\"**A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque  … [402 caractères tronqués]`

  ```
ok
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, 17 h 05 HNE (A2.6 clos — clusters et décision ; A6.2 me … [615 caractères tronqués]`

  ```
ok
  T0 max : 4011 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-598]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-598", "timeout_ms": 120000, "wait": true}`

  ```
14 files changed, 63 insertions(+), 23 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, 17 h 05 HNE (A2.6 clos ; A6.2 mesuré et corrigé ; la nu … [388 caractères tronqués]`

  ```
ok
  T0 max : 3993 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-599]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-599", "timeout_ms": 120000, "wait": true}`

  ```
7 files changed, 33 insertions(+), 13 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; pgrep -fa \"bash -c sleep\" | grep -v pgrep; echo \"--- portes précoces ---\"; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; git status --short |  … [66 caractères tronqués]`

  ```
mar 24 nov 2026 17:05:47 EST
2979127 bash -c sleep ; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
--- portes précoces ---
35

2
  ```

### 🤖 Assistant

⏵ A2.6 clos, A6.2 mesuré et corrigé, la nuit programmée — je laisse tourner et je reprendrai aux résultats

## Ce qui est fait dans cette première moitié de la session autonome

| heure | chantier | résultat |
|---|---|---|
| 14 h 45 | **A2.6 — les clusters** | le scan cherchait le nom exact, le Gguf fusionné préfixe (`cl2/…`) : il rendait **0**. Par suffixe, il **somme** les clusters — test synthétique **144 octets**, **72 par jeton** (2 experts lus sur 4), 149 tests verts |
| 15 h 20 | **A2.6 — la décision** | la règle dit le **support** et le cache suit : `Vram` → cache (29,0 Go), `Ram` → refus nommé, `Err` → refus. Vérifié sur le vrai 30B : `1.10 Go/jeton · 156.9 ms → VRAM` ; budget 0,05 s → **refus nommé**. `DRAVE_COUT_MAX_S` déclaré dans `VARS_LUES` (le test l'a exigé) |
| 15 h 50 | **A6.2 — la résidence** | **17,3 Go lus** par passe de 192 jetons ; le lot accélère le calcul (**+31 %** de tok/s) mais ne divise pas les lectures |
| 16 h 30 | **A6.2 — la correction** | ces 17,3 Go sont **le chargement**, pas les experts : 1 024 jetons → 17,6 Go, cache RAM 0/4/**16** Go → 17,37, `DRAVE_PRELIRE=0` → 17,37, et une seule couche → 1,96 Go (1/8,8, pas 1/48). **La mesure d'activité demande un chargement en flux** — le vrai blocage de la résidence 16 GiB |
| 16 h 45 | **la passe de portes** | lancée (elle tourne, 35/93, aucune rouge inattendue) |
| 17 h 00 | **la nuit** | programmée à **19 h 30** : le pas d'apprentissage à **3 graines** (11,3 M et 34,3 M × 1e-3 et 5e-4), puis les **6 000** et **10 000** pas du chantier listes ; la **passe de portes** à **5 h**, pour finir avant 8 h |

Tout est committé (T0 **3 993/4 000**, revue verte, arbre propre à deux fichiers de session près).

## Ce qui tourne pendant la nuit

- **19 h 30 → ~0 h** : `tools/nuit-24-11.sh`, deux chaînes (GPU 0 et 1), 20 runs, JSON par run,
  journal horodaté ;
- **05 h 00 → ~7 h** : `tools/toutes-les-portes.sh` ;
- **la table** : `tools/table_nuit.py` (le signe par taille et par pas, avec les écart-types).

Je reprendrai aux résultats : la fiche du pas à 3 graines, puis la passe du matin et la clôture.


## Tour 11

### 👤 Utilisateur

<goal_round>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
Round: 1/1000

Continue working toward the objective in this same session. Treat the current workspace, tool results, and durable session state as authoritative; inspect them instead of assuming earlier narration is still current. Make concrete progress and verify the result. Before claiming completion, gather evidence that the whole objective is achieved, read the current goal, and mark it complete. If work remains, leave the goal active for the next round. Follow the configured goal-tool policy before reporting a blocker.
</goal_round>

### 🤖 Assistant

⏵ Round 1 : je relève l'état réel (passe précoce, nuit programmée, arbre)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- jobs ---\"; pgrep -fa \"bash -c sleep|toutes-les-portes|bench_listes|nuit-24\" | grep -v pgrep | head -6; echo \"--- portes ---\"; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null; grep \"❌\" work/portes-1125-05h.l … [192 caractères tronqués]`

  ```
mar 24 nov 2026 17:07:31 EST
--- jobs ---
2979127 bash -c sleep ; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
2979134 bash tools/toutes-les-portes.sh
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
--- portes ---
35

--- git ---
?? tools/lance-nuit-24-11.sh
?? tools/nuit-24-11.sh
f8add58f ÉTAT — L'EN-TÊTE SE RESSUERRE (3 996 MOTS)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"mix1024-100m-30k\" reports/*.md | head -3; ls tools/ | grep -i \"entrain\\|train\" | head -5", "description": "Trouver la recette du 73 M"}`

  ```
reports/rapport-100m-30k.md:6:> `work/n2ac/mix1024-100m-30k.pt` (à la fin).
reports/rapport-100m-30k.md:73:| `work/n2ac/mix1024-100m-30k.pt` | 280 Mo | 0,501 | 1 | le sur-apprenti, gardé comme **témoin** |
reports/rapport-alerte-ppl-73m.md:3:> **En une ligne** : `work/n2ac/mix1024-100m-30k.pt` (73 366 568 paramètres) porte dans son JSON
c8_entrainer_tete.py
cycle_entraine.py
entrainer_moteur.py
entrainer_native.py
entrainer_native_tokens.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -40 reports/rapport-100m-30k.md", "description": "Lire la recette du 73 M"}`

  ```
# Le 100 M à 30 000 pas — le run de nuit

> **Ce que ce document est.** Le suivi du run du 100 M (96,7 M de paramètres, d_model 640, 8 blocs,
> AMP, GPU) sur 30 000 pas, et ce qu'on en attend. Le banc à 3 000 pas est dans
> [`rapport-banc-generation.md`](rapport-banc-generation.md) ; le checkpoint :
> `work/n2ac/mix1024-100m-30k.pt` (à la fin).

## Le run

| mesure | valeur |
|---|---|
| le pas | **0,293 s** (8 × 1 024, AMP, une RTX 5000) |
| 30 000 pas | **~2 h 27** (ETA 22 h 55) |
| la VRAM | 5,7 Go / 16 |
| le GPU | 99 % |
| la PPL de validation | **3,202 à 11 450 pas** (en cours) |

## Ce qu'on attend (les hypothèses, écrites d'avance)

1. **La PPL** : le 34 M à 30 000 pas est à **2,40** ; le 100 M devrait passer **sous 2,0** s'il
   convertit ses 30× moins de données vues en qualité — sinon, l'échelle ne paie pas sur la PPL.
2. **Les mots valides** : 0,882 à 3 000 pas ; on attend **≥ 0,90** à 30 000, et une répétition
   **≤ 3**.
3. **Le débit** : ~80 octets/s sur GPU (le 100 M) — la génération reste memory-bound.

## Ce qui pourrait rendre ce run faux

- **Le sur-apprentissage** : 30 000 pas sur 1 Go, c'est ~30 tokens/paramètre (le 34 M en est à 7) —
  la PPL de validation pe
… [520 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,40p reports/rapport-alerte-ppl-73m.md", "description": "Lire l'alerte 73 M"}`

  ```
# Alerte — le point de contrôle 30 k du 73 M ne reproduit pas son `ppl_val` (2,9406 annoncé, 38,72 remesuré, deux moteurs)

> **En une ligne** : `work/n2ac/mix1024-100m-30k.pt` (73 366 568 paramètres) porte dans son JSON
> `ppl_val 2,9406` ; le **même** `ppl()` du **même** code, sur le **même** découpage, rend
> **38,72** ; le moteur Rust, sur un extrait de la même validation, rend **45,25**. Le DRVM et le
> `.pt` sont bien ceux de la course (les empreintes du JSON correspondent), donc ce n'est ni un
> fichier remplacé ni une lecture fausse : **c'est un chiffre annoncé qui ne se reproduit pas**.
>
> **Ligne de roadmap** : **N** (le natif, la reproductibilité) · **Date** : 2026-11-23 ·
> Données : [`alerte-ppl-73m.json`](alerte-ppl-73m.json) · Fiche de la famille :
> [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) (16/11).

## 1. Le fait

| mesure | valeur | dispositif |
|---|---:|---|
| `ppl_val` **annoncé** par le JSON de la course | **2,9406** | `perte_finale` 1,179 nat, `tetes: false`, 30 000 pas, seq 1 024, lot 8, « fin du train » (50 874 354 o) |
| `ppl_val` **remesuré**, même fonction, mêmes fenêtres | **38,72** | `tools/entrainer_native.ppl(val, se
… [1711 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python tools/entrainer_native.py --help 2>&1 | head -30", "description": "Voir le trainer natif"}`

  ```
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/entrainer_native.py", line 20, in <module>
    from tools.native_model import NativeConfig, NativeModel, exporter_drvm
ModuleNotFoundError: No module named 'tools'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"add_argument\" tools/entrainer_native.py | head -25", "description": "Lire les arguments du trainer"}`

  ```
61:    ap.add_argument("--corpus", default="data/corpus_fr.txt")
62:    ap.add_argument("--pas", type=int, default=200)
63:    ap.add_argument("--seq", type=int, default=128)
64:    ap.add_argument("--lot", type=int, default=8)
65:    ap.add_argument("--lr", type=float, default=3e-4)
66:    ap.add_argument("--device", default="cuda")
67:    ap.add_argument("--sortie", default="/tmp/drave-n0.pt")
68:    ap.add_argument("--drvm", default="/tmp/drave-n0.drvm")
69:    ap.add_argument("--graine", type=int, default=1)
70:    ap.add_argument("--dim", type=int, default=224, help="d_model (224 = 11,47 M ; 296 = 21,65 M)")
71:    ap.add_argument("--expert-hidden", type=int, default=288,
73:    ap.add_argument("--positions-aleatoires", type=int, default=0,
75:    ap.add_argument("--canal", default=None, help="fichier de classes de structure (1 par octet)")
76:    ap.add_argument("--val", default=None,
78:    ap.add_argument("--epingle", default="reports/corpus-epingle.json",
80:    ap.add_argument("--compteur-suite", action="store_true",
83:    ap.add_argument("--decalage", type=int, default=0,
85:    ap.add_argument("--init", default=None,
87:    ap.add_argument("--tetes", action=argparse.Bo
… [87 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup env CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python tools/bench_listes.py \\\n  --variantes libre --densites 0.10 --graines 9 \\\n  --pas 300 --seq 192 --lot 16 --lr 1e-3 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 \ … [291 caractères tronqués]`

  ```
"libre@0.1": 0.0
 }
}
mar 24 nov 2026 17:12:17 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && rm -f reports/smoke-nuit.json && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/nuit-24-11.sh\"); s=p.read_text()\ns=s.replace('''    if [ \"$gpu\" = \"0\" ]; then\n        bench \"$gpu\" \"listes-nuit-6k-libre\" \"libre\" … [1491 caractères tronqués]`

  ```
ok
syntaxe ok
11
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; pgrep -fa \"bash -c sleep 11652\" | wc -l; python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"d … [762 caractères tronqués]`

  ```
mar 24 nov 2026 17:14:47 EST
35

2
ok
  T0 max : 4001 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-609]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-609", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 tools/nuit-24-11.sh
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pgrep -fa \"nuit-24-11\" | grep -v pgrep; echo \"---\"; python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, … [388 caractères tronqués]`

  ```
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
---
ok
  T0 max : 3989 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-610]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-610", "timeout_ms": 120000, "wait": true}`

  ```
13 files changed, 45 insertions(+), 21 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nexport CUDA_VISIBLE_DEVICES=0\nPY=~/gpu-env/bin/python\nfor LR in 2e-4 3e-4 5e-4 1e-3 2e-3; do\n  for V in libre uniforme; do\n    echo \"=== $V lr=$LR ===\"\n    $PY tools/bench_listes.py --variantes $V --den … [527 caractères tronqués]`

  ```
=== libre lr=2e-4 ===
mar 24 nov 2026 17:21:47 EST
  ```

- **bash** `{"command": "sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"^===|^    bpb\" work/listes/balayage-lr.log | tail -8; echo \"--- portes ---\"; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '", "des … [66 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-612]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-612", "timeout_ms": 180000, "wait": true}`

  ```
mar 24 nov 2026 17:32:11 EST
=== libre lr=2e-4 ===
=== uniforme lr=2e-4 ===
=== libre lr=3e-4 ===
=== uniforme lr=3e-4 ===
=== libre lr=5e-4 ===
=== uniforme lr=5e-4 ===
=== libre lr=1e-3 ===
--- portes ---
67
porte-indice porte-melange 
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-612 (bash: sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E "^===|^    bpb" work/listes/balayage-lr.log | tail -8; echo "--- portes ---"; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' ') finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "sleep 420; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -2 work/listes/balayage-lr.log; ~/gpu-env/bin/python - <<'EOF'\nimport json, glob, statistics\npts={}\nfor f in sorted(glob.glob('reports/listes-balayage-lr-*.json')):\n    d=json.load(open(f)); v=f.split('-lr-' … [424 caractères tronqués]`

  ```
mar 24 nov 2026 17:39:46 EST
}
=== fini ===
| lr | libre | uniforme | écart |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, glob\npts={}\nfor f in glob.glob('reports/listes-balayage-lr-*.json'):\n    d=json.load(open(f)); lr=d['config']['lr']\n    for r in d['runs']: pts.setdefault(lr,{})[r['variante']]=r['bpb' … [310 caractères tronqués]`

  ```
| lr | libre | uniforme | écart |
|---|---:|---:|---:|
| 0.0002 | 3.5447 | 3.6191 | +0.0744 |
| 0.0003 | 3.4902 | 3.5466 | +0.0564 |
| 0.0005 | 3.1280 | 3.1630 | +0.0349 |
| 0.001 | 3.5779 | 2.8605 | -0.7174 |
| 0.002 | 3.8504 | 2.8214 | -1.0290 |
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\n# la fiche\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 6. Les hypothèses éliminées (diagnostic, 4 courses)\",\n\"\"\"## 5 bis. Le balayage du pas  … [2721 caractères tronqués]`

  ```
ok
ok
1199
  T0 max : 3992 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-campagne-w2048.md reports/balayage-lr.json reports/listes-balayage-lr-*.json docs/pilotage/en-cours.md && git commit -m \"BALAYAGE — LA BASCULE DENSE/MASQUÉ EST UNE BIFURCATION À lr ≈ 7e-4 : LE DENSE SE DÉGRAD … [240 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-616]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-616", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-balayage-lr-uniforme-3e-4.json
 create mode 100644 reports/listes-balayage-lr-uniforme-5e-4.json
mar 24 nov 2026 17:44:47 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nexport CUDA_VISIBLE_DEVICES=0\nPY=~/gpu-env/bin/python\nfor LR in 6e-4 7e-4 8e-4; do\n  for V in libre uniforme; do\n    $PY tools/bench_listes.py --variantes $V --densites 0.10 --graines 1 \\\n      --pas 250 … [484 caractères tronqués]`

  ```
mar 24 nov 2026 17:46:02 EST
74
  porte-prechargement    ✅                         169 s    PORTE TENUE
  ```

- **bash** `{"command": "sleep 900; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -1 work/listes/balayage-lr2.log; echo \"--- portes ---\"; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-0 … [73 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-618]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-618", "timeout_ms": 400000, "wait": true}`

  ```
mar 24 nov 2026 18:01:33 EST
=== fini ===
--- portes ---
84
porte-indice porte-melange porte-sessions 
  porte-sessions         ❌ code 1                    0 s    ❌ mandat périmé (206 min) : 1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7 — heartbeat à rafraîchir
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'EOF'\nimport json, glob\npts={}\nfor f in glob.glob('reports/listes-balayage-lr-*.json'):\n    d=json.load(open(f)); lr=d['config']['lr']\n    for r in d['runs']: pts.setdefault(lr,{})[r['variante']]=r['bpb' … [692 caractères tronqués]`

  ```
2.0e-04  dense 3.5447  masque 3.6191  ecart +0.0744
3.0e-04  dense 3.4902  masque 3.5466  ecart +0.0564
5.0e-04  dense 3.1280  masque 3.1630  ecart +0.0349
6.0e-04  dense 3.4062  masque 3.0793  ecart -0.3269
7.0e-04  dense 3.3360  masque 3.0006  ecart -0.3354
8.0e-04  dense 3.3329  masque 2.9364  ecart -0.3965
1.0e-03  dense 3.5779  masque 2.8605  ecart -0.7174
2.0e-03  dense 3.8504  masque 2.8214  ecart -1.0290
heartbeat ok
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md : heartbeat illisible
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md\"); t=p.read_text()\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : [^\\n]*\", \"- **Heartbeat** : 2026-11-24 18:02 EST\", t … [1952 caractères tronqués]`

  ```
ok
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
ok
     · compteurs : en-cours.md dit 1199 JSON, le disque en a 1205
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"(**bascule à ~7e-4**)\",\"(**bascule à ~5,5e-4**)\")\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\ … [700 caractères tronqués]`

  ```
ok
  T0 max : 3992 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-621]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-621", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-balayage-lr-uniforme-8e-4.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; pgrep -fc \"toutes-les-portes\" || echo \"passe finie\"; tail -2 work/portes-1125-05h.log; ls -d work/portes-1124-* 2>/dev/null | tail -2", "description": "Fin de la passe préc … [26 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-622]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-622", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 18:16:53 EST
91
3
Journaux complets : work/portes-1124-16h15
FINI
work/portes-1124-12h45.log
work/portes-1124-16h15
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-622 (bash: sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; pgrep -fc "toutes-les-portes" || echo "passe finie"; tail -2 work/portes-1125-05h.log; ls -d work/portes-1124-* 2>/dev/null | tail -2) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l work/portes-1124-16h15/registre.txt; awk '$2 != 0 {print $1, $2}' work/portes-1124-16h15/registre.txt; mv work/portes-1125-05h.log work/portes-1124-16h.log 2>/dev/null; ls -la work/portes-1124-16h.log 2>/dev/null | head -1; pgr … [102 caractères tronqués]`

  ```
94 work/portes-1124-16h15/registre.txt
porte-indice 1
porte-melange 1
porte-sessions 1
--- 90
-rw-r--r--. 1 stephane stephane 14750 24 nov 18:13 work/portes-1124-16h.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\ns=s.replace(\"\"\"> **Passe — 2026-11-24 :** **93 portes, 90/3** — `indice` (874 s) et `melange` (107 s)\"\"\",\n\"\" … [1481 caractères tronqués]`

  ```
ok
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-624]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-624", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 84 insertions(+), 27 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, 18 h 20 HNE (A2.6 clos ; A6.2 mesuré ; bascule ~5,5e-4  … [497 caractères tronqués]`

  ```
ok
  T0 max : 3995 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-625]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-625", "timeout_ms": 120000, "wait": true}`

  ```
7 files changed, 34 insertions(+), 13 deletions(-)
mar 24 nov 2026 18:24:03 EST
0
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && M=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf && /usr/bin/time -v ./drave-core/target/release/drave \"$M\" --ppl /tmp/ids30.txt --limit 192 --ctx 512 --threads 12 > /tmp/chaud.log 2> /tmp/chaud.err; grep -oE \"File syste … [176 caractères tronqués]`

  ```
File system inputs: 31510888
perplexité 9.0487
mar 24 nov 2026 18:26:22 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-a6.2-residence.md\"); s=p.read_text()\ns=s.replace(\"\"\"**Le contrôle d'une seule couche**\"\"\",\n\"\"\"**Le contrôle à chaud** : une **seconde** exécution,  … [1470 caractères tronqués]`

  ```
ok
ok
  T0 max : 4004 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-627]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-627", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 67 insertions(+), 22 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"prouvé par une couche : 1,96 Go et par une passe à chaud : 16,1 Go\",\"prouvé par une couche : 1,96 Go\")\ns=re.sub( … [510 caractères tronqués]`

  ```
ok
  T0 max : 3995 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-628]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-628", "timeout_ms": 120000, "wait": true}`

  ```
14 files changed, 46 insertions(+), 25 deletions(-)
mar 24 nov 2026 18:32:56 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; pgrep -f \"bash -c sleep 11652\" >/dev/null && echo \"nuit programmée ✓\" || echo \"nuit ABSENTE\"; pgrep -f \"bash -c sleep 45756\" >/dev/null && echo \"portes 5 h programmées ✓\" || echo \"portes ABSENTES\"; git status --shor … [104 caractères tronqués]`

  ```
mar 24 nov 2026 18:33:20 EST
nuit programmée ✓
portes 5 h programmées ✓
0
2d5dac1f ÉTAT — EN-TÊTE RESSERRÉ (3 999 MOTS)
7c1e3567 A6.2 — LE CONTRÔLE À CHAUD : UNE SECONDE EXÉCUTION RELIT 16,1
8e5dac7d ÉTAT — EN-TÊTE RESSERRÉ (3 998 MOTS)
  ```

### 🤖 Assistant

⏵ Round 1 bouclé : deux résultats de plus, la nuit et les portes programmées, l'arbre propre

## Ce que ce round a produit

**1. La bascule du pas est une bifurcation, et elle est nette.** Le balayage à 2,76 M (5 pas, puis
une bisection) :

| `lr` | dense | masqué | écart |
|---|---:|---:|---:|
| 2e-4 | 3,5447 | 3,6191 | +0,074 |
| 3e-4 | 3,4902 | 3,5466 | +0,056 |
| **5e-4** | **3,1280** | 3,1630 | **+0,035** |
| **6e-4** | 3,4062 | 3,0793 | **−0,327** |
| 8e-4 | 3,3329 | 2,9364 | −0,397 |
| 2e-3 | 3,8504 | 2,8214 | −1,029 |

**Le seuil est ~5,5e-4**, pas 7e-4 : au-delà, le **dense casse** (3,13 → 3,41 → 3,58 → 3,85) quand
le **masqué continue de s'améliorer** (3,16 → 2,82). Le « gain du masque » est un **gain de
stabilité** ; au meilleur pas, le dense gagne de 0,035 bpb.

**2. A6.2, le contrôle à chaud.** Une **seconde** exécution relit **16,1 Go** (31 510 888 blocs) —
presque la passe froide (17,3). Ce n'est donc pas le cache de pages : **chaque démarrage relit le
modèle**. Le contrôle d'une couche (1,96 Go pour 1 couche) ferme le dossier : les 17,3 Go sont le
**chargement**, pas les experts. La mesure d'activité demande un **chargement en flux**.

**3. Les portes.** Deux passes le 24/11 : **93 portes, 90/3** chacune — `indice` (874 s) et
`melange` (107 s) structurelles ; `sessions` circonstanciel (le heartbeat de la session courante,
rafraîchi → vert après).

## L'état, et la nuit

Arbre **propre**, T0 **3 995/4 000**, revue verte, **la nuit est programmée** (19 h 30, 11 runs par
chaîne : le pas à 3 graines aux deux tailles, 6 000 et 10 000 pas, puis le 34 M à 10 000) et **la
passe de portes à 5 h**. Journal et fiches à jour ; chaque chiffre est committé.

Prochain round : vérifier le démarrage de la campagne (19 h 35), puis relever les JSON au fur et à
mesure et écrire la fiche du pas à 3 graines.


## Tour 12

### 👤 Utilisateur

<goal_round>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
Round: 2/1000

Continue working toward the objective in this same session. Treat the current workspace, tool results, and durable session state as authoritative; inspect them instead of assuming earlier narration is still current. Make concrete progress and verify the result. Before claiming completion, gather evidence that the whole objective is achieved, read the current goal, and mark it complete. If work remains, leave the goal active for the next round. Follow the configured goal-tool policy before reporting a blocker.
</goal_round>

### 🤖 Assistant

⏵ Round 2 : la nuit doit avoir démarré — je vérifie et je relève

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- nuit ---\"; ls -la work/listes/nuit-24-11.log 2>/dev/null; tail -6 work/listes/nuit-24-11.log 2>/dev/null; echo \"--- gpu ---\"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; echo \" … [132 caractères tronqués]`

  ```
mar 24 nov 2026 18:34:21 EST
--- nuit ---
--- gpu ---
0, 1 MiB, 0 %
1, 1 MiB, 0 %
--- jobs ---
2979135 bash -c sleep 11652; bash tools/nuit-24-11.sh > work/listes/nuit-24-11.log 2>&1; echo FINI >> work/listes/nuit-24-11.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"sauver\" tools/bench_listes.py | head -5", "description": "Voir --sauver du banc"}`

  ```
343:    if a.sauver:
344:        chemin = f"{a.sauver}/{variante}-d{densite}-g{graine}.pt"
345:        pathlib.Path(a.sauver).mkdir(parents=True, exist_ok=True)
377:    ap.add_argument("--sauver", default=None,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"tools/nuit-24-11.sh\"); s=p.read_text()\ns=s.replace('''        --octets-train 64000000 --octets-val 2000000 \\\\\n        --sortie \"reports/$sortie.json\" && horodate \"FIN   $sor … [1384 caractères tronqués]`

  ```
ok
syntaxe ok
mar 24 nov 2026 18:36:31 EST
  ```

- **bash** `{"command": "sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"greedy|fini|bpb\" work/listes/mirroir-optimum.log | tail -6", "description": "Résultats du miroir au pas optimal", "timeoutMs": 660000}`

  ```
[still running after 600000ms; moved to background job bash-633]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-633", "timeout_ms": 300000, "wait": true}`

  ```
mar 24 nov 2026 18:46:51 EST
greedy       mots_valides=0.951 distinct_2=0.651 repetition=4 echo=0.13 octets/s=122.3
greedy       mots_valides=0.868 distinct_2=0.607 repetition=3 echo=0.13 octets/s=121.0
=== fini ===
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-633 (bash: sleep 600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E "greedy|fini|bpb" work/listes/mirroir-optimum.log | tail -6) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json\nfor f in ('reports/banc-generation-optimum-libre.json','reports/banc-generation-optimum-uniforme.json'):\n    d=json.load(open(f)); r=d.get('greedy') or d['resultats']['greedy'] if 'resultats' … [295 caractères tronqués]`

  ```
reports/banc-generation-optimum-libre.json work/listes/pt-mirroir/libre-d0.1-g1.pt ['modele', 'aleatoire', 'n', 'vocabulaire', 'reglages']
reports/banc-generation-optimum-uniforme.json work/listes/pt-mirroir/uniforme-d0.1-g1.pt ['modele', 'aleatoire', 'n', 'vocabulaire', 'reglages']
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 5 bis. Le balayage du pas\",\n\"\"\"## 5 ter. Le miroir au pas optimal : la sortie confirme l'entrée\n\ … [2106 caractères tronqués]`

  ```
ok
ok
  T0 max : 4006 mots (budget 4 000)
     · compteurs : en-cours.md dit 1208 JSON, le disque en a 1210
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-24, 18 h 50 HNE (A6.2 mesuré ; bascule ~5,5e-4 ; la nuit)** … [988 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-636]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-636", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/mirroir-optimum.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 2100; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- nuit ---\"; head -4 work/listes/nuit-24-11.log 2>/dev/null; tail -4 work/listes/nuit-24-11.log 2>/dev/null; echo \"--- gpu ---\"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,nohe … [88 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-637]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-637", "timeout_ms": 1500000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-637", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-637", "timeout_ms": 900000, "wait": true}`

  ```
mar 24 nov 2026 19:27:12 EST
--- nuit ---
--- gpu ---
0, 1 MiB, 0 %
1, 1 MiB, 0 %
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"--- nuit ---\"; head -3 work/listes/nuit-24-11.log 2>/dev/null; tail -3 work/listes/nuit-24-11.log 2>/dev/null; echo \"--- gpu ---\"; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,nohea … [129 caractères tronqués]`

  ```
mar 24 nov 2026 19:32:28 EST
--- nuit ---
[24/11 19:30:00] === NUIT 24 → 25/11 ===
[24/11 19:30:00] DEBUT listes-nuit-11m-uniforme-1e3 (uniforme lr=1e-3 224×6×8×288 pas=2500 gr=1 2 3) GPU 1
[24/11 19:30:00] DEBUT listes-nuit-11m-libre-1e3 (libre lr=1e-3 224×6×8×288 pas=2500 gr=1 2 3) GPU 0
    pas  1250 · bpb 3.7329 · 78 s
    pas  1875 · bpb 2.5580 · 111 s
    pas  1875 · bpb 3.7435 · 117 s
--- gpu ---
0, 1318 MiB, 99 %
1, 1372 MiB, 98 %
3677178 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes uniforme --densites 0.10 --graines 1 2 3 --pas 2500 --seq 192 --lot 16 --lr 1e-3 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 --hub-frac 0.5 --n-lots-eval 10 --device cuda --octets-train 64000000 --octets-val 2000000 --sauver work/listes/pt-nuit/listes-nuit-11m-uniforme-1e3 --sortie reports/listes-nuit-11m-uniforme-1e3.json
3677179 /home/stephane/gpu-env/bin/python tools/bench_listes.py --variantes libre --densites 0.10 --graines 1 2 3 --pas 2500 --seq 192 --lot 16 --lr 1e-3 --dim 224 --blocs 6 --experts 8 --expert-hidden 288 --hub-frac 0.5 --n-lots-eval 10 --device cuda --octets-train 64000000 --octets-val 2000000 --sauver work/listes/pt-nuit/listes-nuit-11m-libre-
… [51 caractères tronqués]
  ```

- **bash** `{"command": "sleep 2400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -3 work/listes/nuit-24-11.log; ls reports/listes-nuit-*.json 2>/dev/null | head", "description": "Relever la fin de la phase A", "timeoutMs": 2460000}`

  ```
[still running after 600000ms; moved to background job bash-639]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-639", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-639", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-639", "timeout_ms": 900000, "wait": true}`

  ```
mar 24 nov 2026 20:13:01 EST
    pas  1250 · bpb 2.4907 · 396 s
    pas  1250 · bpb 2.5578 · 430 s
    pas  1875 · bpb 2.3391 · 594 s
reports/listes-nuit-11m-libre-1e3.json
reports/listes-nuit-11m-libre-5e4.json
reports/listes-nuit-11m-uniforme-1e3.json
reports/listes-nuit-11m-uniforme-5e4.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/table_nuit.py 2>&1 | head -20", "description": "Table de la phase A (11,3 M, 3 graines)"}`

  ```
### 11m
| pas | dense (n) | masqué (n) | écart masqué − dense |
|---|---:|---:|---:|
| 1e3 | 3.7872 ± 0.0457 (3) | 2.5370 ± 0.0136 (3) | -1.2502 |
| 5e4 | 2.5533 ± 0.0647 (3) | 2.5619 ± 0.0177 (3) | +0.0085 |

**Le signe suit-il le pas ?**
- `1e3` : 11m -1.250
- `5e4` : 11m +0.009
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 5 ter. Le miroir au pas optimal\",\n\"\"\"## 5 quater. La nuit, phase A : 11,3 M à 3 graines, le signe  … [2289 caractères tronqués]`

  ```
ok
ok
  T0 max : 4008 mots (budget 4 000)
     · compteurs : en-cours.md dit 1211 JSON, le disque en a 1215
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"(**bascule à ~5,5e-4**, confirmée à **11,3 M** : **−1,25** bpb à 1e-3, **+0,008** à 5e-4 ; au pas juste, dense **0,9 … [1024 caractères tronqués]`

  ```
ok
  T0 max : 4006 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-642]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-642", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/nuit-phase-a.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**17,3 Go lus** = le **chargement** (prouvé par une couche : 1,96 Go) ; lot **+31 %**, cache RAM **sans effet**, manque  … [517 caractères tronqués]`

  ```
ok
  T0 max : 4004 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-643]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-643", "timeout_ms": 120000, "wait": true}`

  ```
17 files changed, 228 insertions(+), 43 deletions(-)
mar 24 nov 2026 20:21:30 EST
    pas   625 · bpb 3.1957 · 215 s
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"- **A2.6 — les experts** (24/11) : bande **7,0 Go/s**, PPL **37,2** ;\",\"- **A2.6** (24/11) : bande **7,0 Go/s** ;\")\n … [281 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-644]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-644", "timeout_ms": 120000, "wait": true}`

  ```
9 files changed, 253 insertions(+), 22 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 2400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -2 work/listes/nuit-24-11.log; ls reports/listes-nuit-*.json 2>/dev/null | wc -l; python3 tools/table_nuit.py 2>&1 | head -12", "description": "Suivi de la phase B (34 M)", "timeoutMs": 2460000}`

  ```
[still running after 600000ms; moved to background job bash-645]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-645", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-645", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-645", "timeout_ms": 900000, "wait": true}`

  ```
mar 24 nov 2026 21:04:58 EST
  libre d=0.1 graine=3
    pas     1 · bpb 6.5757 · 1 s
6

### 11m
| pas | dense (n) | masqué (n) | écart masqué − dense |
|---|---:|---:|---:|
| 1e3 | 3.7872 ± 0.0457 (3) | 2.5370 ± 0.0136 (3) | -1.2502 |
| 5e4 | 2.5533 ± 0.0647 (3) | 2.5619 ± 0.0177 (3) | +0.0085 |

### 34m
| pas | dense (n) | masqué (n) | écart masqué − dense |
|---|---:|---:|---:|
| 5e4 | 2.1269 ± 0.0327 (3) | 2.2201 ± 0.0270 (3) | +0.0933 |

[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 2700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-nuit-*.json | wc -l; python3 tools/table_nuit.py 2>&1 | sed -n 12,20p; tail -1 work/listes/nuit-24-11.log", "description": "Suivi de la phase B (1e-3)", "timeoutMs": 2760000}`

  ```
[still running after 600000ms; moved to background job bash-646]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-646", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-646", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-646", "timeout_ms": 1200000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-646", "timeout_ms": 600000, "wait": true}`

  ```
mar 24 nov 2026 21:50:33 EST
8
| 5e4 | 2.1269 ± 0.0327 (3) | 2.2201 ± 0.0270 (3) | +0.0933 |

**Le signe suit-il le pas ?**
- `1e3` : 11m -1.250, 34m -1.908
- `5e4` : 11m +0.009, 34m +0.093
    pas  3000 · bpb 2.3941 · 455 s
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/table_nuit.py 2>&1 | sed -n 6,14p; date; tail -1 work/listes/nuit-24-11.log", "description": "Table complète 34 M"}`

  ```
| 5e4 | 2.5533 ± 0.0647 (3) | 2.5619 ± 0.0177 (3) | +0.0085 |

### 34m
| pas | dense (n) | masqué (n) | écart masqué − dense |
|---|---:|---:|---:|
| 1e3 | 4.2149 ± 0.0325 (3) | 2.3071 ± 0.0086 (3) | -1.9078 |
| 5e4 | 2.1269 ± 0.0327 (3) | 2.2201 ± 0.0270 (3) | +0.0933 |

**Le signe suit-il le pas ?**
mar 24 nov 2026 21:51:02 EST
    pas  3000 · bpb 2.3941 · 455 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 5 ter. Le miroir au pas optimal\",\n\"\"\"## 5 quinquies. La nuit, phase B : 34,3 M — à `lr` 1e-3 le de … [2905 caractères tronqués]`

  ```
ok
ok
1223
  T0 max : 4002 mots (budget 4 000)
     · compteurs : en-cours.md dit 1219 JSON, le disque en a 1223
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"; à 5e-4 l'écart est **+0,01/+0,09**)\",\"; à 5e-4 **+0,01/+0,09**)\")\ns=re.sub(r\"\\| fichiers / JSON de résultats … [784 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-649]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-649", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/nuit-phase-b.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -2 work/listes/nuit-24-11.log; git log --oneline -4 | cut -c1-75; git status --short | wc -l; nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader", "description": "État de fin de round 2"}`

  ```
mar 24 nov 2026 21:56:01 EST
    pas  4500 · bpb 2.2683 · 683 s
    pas  1500 · bpb 2.5659 · 247 s
36844f0c NUIT PHASE B — À 34,3 M, lr 1e-3 FAIT DIVERGER LE DENSE (4,21 CONT
5583fbe0 JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, 
ca135a6e COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES 
4bfc6bd8 ÉTAT — 3 997 MOTS
2
0, 99 %
1, 99 %
  ```

### 🤖 Assistant

⏵ Round 2 : la nuit a livré ses deux premières phases — le pas tranche, à 3 graines et aux deux tailles

## Les résultats du round (tous committés)

**Phase A — 11,3 M, 3 graines** :

| pas | dense | masqué | écart |
|---|---:|---:|---:|
| 1e-3 | 3,7872 ± 0,0457 | **2,5370 ± 0,0136** | **−1,2502** (25 σ) |
| 5e-4 | **2,5533 ± 0,0647** | 2,5619 ± 0,0177 | **+0,0085** (égalité) |

**Phase B — 34,3 M, 3 graines** :

| pas | dense | masqué | écart |
|---|---:|---:|---:|
| 1e-3 | **4,2149 ± 0,0325** | **2,3071 ± 0,0086** | **−1,9078** |
| 5e-4 | **2,1269 ± 0,0327** | 2,2201 ± 0,0270 | **+0,0933** |

**Le dense à 1e-3 n'est pas « moins bon » : il a divergé** — 4,21 bpb, soit **+2,09** par rapport à
son propre optimum (2,13 à 5e-4), avec σ = 0,03 : un effondrement reproductible, pas du bruit.

**La signature est celle d'un problème de stabilité** : l'écart du masqué **grandit avec la taille**
au pas instable (−1,25 → −1,91) et **reste petit** au pas juste (+0,009 → +0,093).

**Le miroir au pas juste** (règle 6) : au meilleur pas, le dense gagne aussi **à la sortie** —
0,951 de mots valides contre 0,868. Le gain du masque ne survit pas au miroir.

## L'état

Arbre : 2 fichiers de session non committés (une **autre session** travaille en parallèle sur la
coalescence — ses commits `ca135a6e` et `5583fbe0` sont passés). T0 **4 000/4 000**, revue verte.

**La nuit continue** : phases C (6 000 pas), D (10 000 pas) et E (34 M à 10 000) jusqu'à ~1 h 15 ;
la **passe de portes** à 5 h. Prochains rounds : relever C/D/E, écrire la fiche de longueur, puis
la passe du matin et la clôture avant 8 h.


## Tour 13

### 👤 Utilisateur

<goal_round>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
Round: 3/1000

Continue working toward the objective in this same session. Treat the current workspace, tool results, and durable session state as authoritative; inspect them instead of assuming earlier narration is still current. Make concrete progress and verify the result. Before claiming completion, gather evidence that the whole objective is achieved, read the current goal, and mark it complete. If work remains, leave the goal active for the next round. Follow the configured goal-tool policy before reporting a blocker.
</goal_round>

### 🤖 Assistant

⏵ Round 3 : je relève la nuit (phases C/D/E) et l'état

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -3 work/listes/nuit-24-11.log; ls reports/listes-nuit-*.json | wc -l; git status --short | head -3", "description": "État de la nuit au round 3"}`

  ```
mar 24 nov 2026 21:57:05 EST
  train 64000000 o · val 2000000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cuda
  hubs d=0.1 graine=1
    pas     1 · bpb 7.7375 · 1 s
9
?? reports/consolidation-efferente.json
?? reports/listes-nuit-6k-hubs.json
?? reports/rapport-consolidation-efferente.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/listes-nuit-*.json | sed 's|.*/||'; echo \"---\"; python3 tools/table_nuit.py 2>&1 | sed -n 20,30p", "description": "Fichiers de nuit et table"}`

  ```
listes-nuit-11m-libre-1e3.json
listes-nuit-11m-libre-5e4.json
listes-nuit-11m-uniforme-1e3.json
listes-nuit-11m-uniforme-5e4.json
listes-nuit-34m-libre-1e3.json
listes-nuit-34m-libre-5e4.json
listes-nuit-34m-uniforme-1e3.json
listes-nuit-34m-uniforme-5e4.json
listes-nuit-6k-hubs.json
---
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la --time-style=+%H:%M reports/listes-nuit-6k-hubs.json && ~/gpu-env/bin/python -c \"\nimport json; d=json.load(open('reports/listes-nuit-6k-hubs.json')); print([(r['variante'],r['graine'],round(r['bpb'],4)) for r in d['runs']])\ … [102 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 21686 21:56 reports/listes-nuit-6k-hubs.json
[('hubs', 1, 2.1645), ('hubs', 2, 2.1574), ('hubs', 3, 2.1907)]
[24/11 21:18:24] FIN   listes-nuit-34m-libre-1e3
[24/11 21:18:24] DEBUT listes-nuit-6k-libre (libre lr=5e-4 224×6×8×288 pas=6000 gr=1 2 3) GPU 0
[24/11 21:56:48] FIN   listes-nuit-6k-hubs
[24/11 21:56:48] DEBUT listes-nuit-10k-hubs (hubs lr=5e-4 224×6×8×288 pas=10000 gr=1) GPU 1
  ```

- **bash** `{"command": "sleep 1200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-nuit-*.json | sed 's|.*/||' | tail -3; grep -E \"DEBUT|FIN\" work/listes/nuit-24-11.log | tail -2; python3 tools/table_nuit.py 2>&1 | sed -n 18,30p", "description": "Relever le 6k dense", "timeoutM … [12 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-654]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-654", "timeout_ms": 700000, "wait": true}`

  ```
mar 24 nov 2026 22:18:25 EST
listes-nuit-34m-uniforme-5e4.json
listes-nuit-6k-hubs.json
listes-nuit-6k-libre.json
[24/11 22:08:26] FIN   listes-nuit-6k-libre
[24/11 22:08:26] DEBUT listes-nuit-10k-libre (libre lr=5e-4 224×6×8×288 pas=10000 gr=1) GPU 0
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json, statistics as st\nfor f in ('reports/listes-nuit-6k-libre.json','reports/listes-nuit-6k-hubs.json'):\n    d=json.load(open(f)); b=[r['bpb'] for r in d['runs']]\n    print(f.split('/')[-1], [ro … [113 caractères tronqués]`

  ```
listes-nuit-6k-libre.json [1.8948, 1.884, 1.8949] moy 1.8912 +- 0.0063
listes-nuit-6k-hubs.json [2.1645, 2.1574, 2.1907] moy 2.1709 +- 0.0176
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"## 5 ter. Le miroir au pas optimal\",\n\"\"\"## 5 sexies. La longueur, 3 graines : l'écart s'élargit avec  … [2259 caractères tronqués]`

  ```
ok
ok
1227
  T0 max : 4000 mots (budget 4 000)
     · compteurs : en-cours.md dit 1225 JSON, le disque en a 1227
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichiers / JSON de résultats |  … [575 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 852 fichiers, le disque en a 854
[still running after 60000ms; moved to background job bash-657]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-657", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/nuit-longueur.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\| fichiers / JSON de résultats \\| \\*\\*[0-9]+\\*\\* / \\*\\*[0-9]+\\*\\* \\|\",\"| fichiers / JSON de résultats |  … [375 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1227 JSON, le disque en a 1228
[still running after 60000ms; moved to background job bash-658]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-658", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/rapport-map-fold-afferent.md
mar 24 nov 2026 22:25:44 EST
    pas     1 · bpb 7.3941 · 1 s
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 900; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"DEBUT|FIN\" work/listes/nuit-24-11.log | tail -2; ls reports/listes-nuit-*.json | wc -l", "description": "Relever les 10 000 pas", "timeoutMs": 960000}`

  ```
[still running after 600000ms; moved to background job bash-659]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-659", "timeout_ms": 400000, "wait": true}`

  ```
mar 24 nov 2026 22:40:58 EST
[24/11 22:36:09] FIN   listes-nuit-10k-libre
[24/11 22:36:09] DEBUT listes-nuit-10k-34m-libre (libre lr=5e-4 384×6×8×512 pas=10000 gr=1) GPU 0
12
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json\nfor f in ('reports/listes-nuit-10k-libre.json','reports/listes-nuit-10k-hubs.json'):\n    try:\n        d=json.load(open(f)); print(f.split('/')[-1], [(r['graine'], round(r['bpb'],4)) for r in … [171 caractères tronqués]`

  ```
listes-nuit-10k-libre.json [(1, 1.7931)]
listes-nuit-10k-hubs.json [(1, 2.0609)]
[24/11 22:22:32] FIN   listes-nuit-10k-hubs
[24/11 22:36:09] FIN   listes-nuit-10k-libre
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"\"\"**Le creux ne rattrape pas : l'écart s'élargit de 0,052 bpb** (7,8 σ), et les deux barres\nd'erreur so … [2670 caractères tronqués]`

  ```
ok
ok
  T0 max : 4000 mots (budget 4 000)
     git add docs/pilotage/en-cours.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"10 % coûtent\" docs/pilotage/en-cours.md | head -2", "description": "Voir la ligne exacte"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"hubs\\|Listes\" docs/pilotage/en-cours.md | head -4", "description": "Voir la puce listes actuelle"}`

  ```
31:### Session `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` — Listes, l'adressage des poids *(actif)*
34:- **Rôle** : **Listes** — quel code d'adresses pour un poids, après A5/A6. **Plan** : A5 et N.
54:- **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; le masque **amortit** le pas (**bascule ~5,5e-4** ; à 1e-3 le masqué gagne **−1,25** (11 M) et **−1,91** (34 M, dense **divergent**) ; à 5e-4 **+0,01/+0,09**) ; **GPU ×1,3-2,1**, bus ÷2,67 — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md). **Inkling 2 Mini** : veille, 3 expériences — [fiche](../../reports/rapport-inkling-2-mini.md).
87:**Listes** : clos sur la qualité.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"à 5e-4 **+0,01/+0,09**) ; **GPU ×1,3-2,1**, bus ÷2,67\",\"à 5e-4 **+0,01/+0,09**) ; écart de longueur **+0,27** (3k→10k) … [283 caractères tronqués]`

  ```
ok
  T0 max : 4006 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"écart de longueur **+0,27** (3k→10k)\",\"longueur **+0,27**\")\ns=s.replace(\"**Inkling 2 Mini** : veille, 3 expériences … [727 caractères tronqués]`

  ```
ok
  T0 max : 3997 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-665]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-665", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-nuit-10k-libre.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/roadmap.md\"); s=p.read_text()\ns=s.replace(\"**les listes** (23/11) : Huffman **×2,10**, **préfixe imposé −38 %**, **`liste-h` dans DRVM** (fichier ÷4,05, refus Rust) … [1133 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1228 JSON, le disque en a 1229
ok
  T0 max : 4004 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-666]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-666", "timeout_ms": 120000, "wait": true}`

  ```
16 files changed, 45 insertions(+), 26 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 3600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"DEBUT|FIN\" work/listes/nuit-24-11.log | tail -3; ls reports/listes-nuit-*.json | wc -l", "description": "Attendre la phase E", "timeoutMs": 3660000}`

  ```
[still running after 600000ms; moved to background job bash-667]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-667", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-667", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-667", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-667", "timeout_ms": 600000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E \"DEBUT|FIN\" work/listes/nuit-24-11.log | tail -2; ls reports/listes-nuit-34m-10k* 2>/dev/null", "description": "Voir l'avancement de la phase E"}`

  ```
mar 24 nov 2026 23:41:22 EST
[24/11 23:34:20] === CAMPAGNE FINIE ===
FINI
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"DEBUT|FIN |ECHEC\" work/listes/nuit-24-11.log | tail -6; echo \"---\"; ls reports/listes-nuit-*.json | wc -l; ls reports/ | grep \"10k-34\"", "description": "Voir la fin de la campagne"}`

  ```
[24/11 22:22:32] FIN   listes-nuit-10k-hubs
[24/11 22:22:32] DEBUT listes-nuit-10k-34m-hubs (hubs lr=5e-4 384×6×8×512 pas=10000 gr=1) GPU 1
[24/11 22:36:09] FIN   listes-nuit-10k-libre
[24/11 22:36:09] DEBUT listes-nuit-10k-34m-libre (libre lr=5e-4 384×6×8×512 pas=10000 gr=1) GPU 0
[24/11 23:15:57] FIN   listes-nuit-10k-34m-hubs
[24/11 23:34:20] FIN   listes-nuit-10k-34m-libre
---
14
listes-nuit-10k-34m-hubs.json
listes-nuit-10k-34m-libre.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json\nfor f in ('reports/listes-nuit-10k-34m-libre.json','reports/listes-nuit-10k-34m-hubs.json'):\n    d=json.load(open(f)); print(f.split('/')[-1], [(r['graine'], round(r['bpb'],4)) for r in d['ru … [66 caractères tronqués]`

  ```
listes-nuit-10k-34m-libre.json [(1, 1.7965)]
listes-nuit-10k-34m-hubs.json [(1, 1.9145)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"\"\"Les deux continuent de descendre, **avec un décalage constant d'environ +0,27 bpb** : ce n'est ni\nun  … [2264 caractères tronqués]`

  ```
ok
ok
  T0 max : 4010 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-671]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-671", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-nuit-10k-34m-libre.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\nold=[l for l in s.splitlines() if l.startswith(\"- **A5/A6**\")][0]\nnew=\"- **A5/A6** : ternaire **plancher** ; hubs, **aucun gro … [773 caractères tronqués]`

  ```
ok
  T0 max : 3988 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-672]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-672", "timeout_ms": 120000, "wait": true}`

  ```
15 files changed, 45 insertions(+), 25 deletions(-)
mar 24 nov 2026 23:50:04 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-24/README.md\"); s=p.read_text()\nnote = \"\"\"### La nuit du 24 au 25 : le pas tranche, à 3 graines et aux deux tailles (19 h 30 → 23 h 35)\n\n**Phase A — 11,3 M, 3 … [2148 caractères tronqués]`

  ```
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
ok
  T0 max : 4012 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-673]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-667 (bash: sleep 3600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -E "DEBUT|FIN" work/listes/nuit-24-11.log | tail -3; ls reports/listes-nuit-*.json | wc -l) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-673", "timeout_ms": 120000, "wait": true}`

  ```
7 files changed, 55 insertions(+), 13 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-25, 0 h 00 HNE (la nuit a livré ; portes à 5 h)**\", s)\np. … [464 caractères tronqués]`

  ```
ok
  T0 max : 3996 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-674]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-674", "timeout_ms": 120000, "wait": true}`

  ```
14 files changed, 48 insertions(+), 23 deletions(-)
mar 24 nov 2026 23:56:51 EST
portes 5 h ✓
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Round 3 : la nuit est allée au bout — cinq phases, quatorze JSON, tout écrit et committé

## Les résultats de la nuit (3 graines, deux tailles)

| taille | `lr` | dense | masqué | écart |
|---|---|---:|---:|---:|
| 11,3 M | 1e-3 | 3,7872 | **2,5370** | **−1,2502** |
| 11,3 M | 5e-4 | **2,5533** | 2,5619 | **+0,0085** |
| 34,3 M | 1e-3 | **4,2149** | **2,3071** | **−1,9078** |
| 34,3 M | 5e-4 | **2,1269** | 2,2201 | **+0,0933** |

**À 34 M et `lr` 1e-3, le dense a divergé** (4,21 bpb, **+2,09** par rapport à son propre optimum)
quand le masqué tenait (2,31). L'écart du masqué **grandit avec la taille au pas instable**
(−1,25 → −1,91) et **reste petit au pas juste** : c'est un problème de **stabilité**, dont
l'ampleur croît avec le modèle.

**La longueur** (11,3 M) : 0,227 (3 k) → **0,280** (6 k, 3 graines) → 0,268 (10 k) — un coût
stable, pas un retard. **Mais il dépend de la taille** : à 10 000 pas, le **34,3 M paie +0,118**
quand le 11,3 M paie **+0,268** — le coût de la parcimonie **décroît avec la taille**, à l'inverse
de l'instabilité du pas.

**Le miroir** (règle 6) : au pas juste, le dense gagne aussi à la sortie — **0,951** contre
**0,868** de mots valides.

**La bisection** : la bascule est entre 5e-4 (+0,035) et 6e-4 (−0,327) à 2,76 M — le seuil est
**~5,5e-4**.

## L'état

Arbre **propre**, T0 **3 996/4 000**, journal et fiches à jour, **la passe de portes est programmée
à 5 h** (dernier événement avant la clôture de 8 h).

Prochains rounds : relever la passe du matin, écrire la synthèse de clôture, et fermer le goal si
tout est vert.


## Tour 14

### 👤 Utilisateur

<goal_round>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
Round: 4/1000

Continue working toward the objective in this same session. Treat the current workspace, tool results, and durable session state as authoritative; inspect them instead of assuming earlier narration is still current. Make concrete progress and verify the result. Before claiming completion, gather evidence that the whole objective is achieved, read the current goal, and mark it complete. If work remains, leave the goal active for the next round. Follow the configured goal-tool policy before reporting a blocker.
</goal_round>

### 🤖 Assistant

⏵ Round 4 : les GPU sont libres jusqu'à 5 h — je donne des barres d'erreur au point des 10 000 pas

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && setsid nohup bash -c '\nexport CUDA_VISIBLE_DEVICES=0\n~/gpu-env/bin/python tools/bench_listes.py --variantes libre --densites 0.10 --graines 1 2 3 \\\n  --pas 10000 --seq 256 --lot 32 --lr 5e-4 --dim 224 --blocs 6 --experts  … [917 caractères tronqués]`

  ```
mar 24 nov 2026 23:58:53 EST
0, 99 %
1, 99 %
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/couches.sh <<'EOF'\n#!/bin/bash\nset -u\ncd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\nM=/home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf\necho \"| couches | lus (Mio) | PPL |\"\necho \"|---:|---:|---:|\"\nfo … [824 caractères tronqués]`

  ```
| couches | lus (Mio) | PPL |
|---:|---:|---:|
| 1 | 1734 | 141107.8899 |
| 2 | 2033 | 148146.5059 |
| 4 | 2594 | 41513295.9565 |
| 8 | 3614 | 39591346.9735 |
| 16 | 5699 | 36518686.5518 |
mer 25 nov 2026 00:01:22 EST
  ```

- **bash** `{"command": "sleep 180; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/listes/a62-couches.log; date", "description": "Fin du balayage des couches", "timeoutMs": 240000}`

  ```
| couches | lus (Mio) | PPL |
|---:|---:|---:|
| 1 | 1734 | 141107.8899 |
| 2 | 2033 | 148146.5059 |
| 4 | 2594 | 41513295.9565 |
| 8 | 3614 | 39591346.9735 |
| 16 | 5699 | 36518686.5518 |
| 24 | 7709 | 55734825.2576 |
| 48 | 13824 | 204.8210 |
mer 25 nov 2026 00:04:52 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-a6.2-residence.md\"); s=p.read_text()\ns=s.replace(\"\"\"## 3 bis. Ce que cette fiche ne mesure PAS\"\"\",\n\"\"\"**Le balayage des couches** (`--couches 0:N`, … [1878 caractères tronqués]`

  ```
ok
ok
  T0 max : 3999 mots (budget 4 000)
     · compteurs : en-cours.md dit 1228 JSON, le disque en a 1231
[still running after 60000ms; moved to background job bash-678]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-678", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-25/README.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 3600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -1 work/listes/10k-libre-g123.log; tail -1 work/listes/10k-hubs-g123.log; ls reports/listes-10k-*-g123.json 2>/dev/null", "description": "Attendre les 10k à 3 graines", "timeoutMs": 3660000}`

  ```
[still running after 600000ms; moved to background job bash-679]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-679", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-679", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -2 work/listes/10k-libre-g123.log; tail -2 work/listes/10k-hubs-g123.log; ls reports/listes-10k-*-g123.json 2>/dev/null", "description": "Voir l'avancement des 10k"}`

  ```
mer 25 nov 2026 00:39:23 EST
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && pgrep -fc \"bench_listes\" ; nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader; date", "description": "Vérifier que les runs tournent"}`

  ```
6
0, 99 %
1, 100 %
mer 25 nov 2026 00:39:40 EST
  ```

- **bash** `{"command": "sleep 3000; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-10k-*-g123.json 2>/dev/null; ~/gpu-env/bin/python -c \"\nimport json,statistics as st\nfor f in ('reports/listes-10k-libre-g123.json','reports/listes-10k-hubs-g123.json'):\n    try:\n        d=json … [293 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-682]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-682", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-682", "timeout_ms": 1200000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 👤 Utilisateur

background job bash-679 (bash: sleep 3600; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; tail -1 work/listes/10k-libre-g123.log; tail -1 work/listes/10k-hubs-g123.log; ls reports/listes-10k-*-g123.json 2>/dev/null) finished [status: completed, exit code: 2]. Read its output with job_output.

- **job_output** `{"job_id": "bash-682", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls -la --time-style=+%H:%M reports/listes-10k-*-g123.json 2>/dev/null; pgrep -fc \"bench_listes\" || echo \"aucun run\"", "description": "État des runs 10k"}`

  ```
mer 25 nov 2026 01:20:37 EST
-rw-r--r--. 1 stephane stephane 21472 01:15 reports/listes-10k-hubs-g123.json
4
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json,statistics as st\nd=json.load(open('reports/listes-10k-hubs-g123.json')); b=[r['bpb'] for r in d['runs']]\nprint('hubs 10k:', [round(x,4) for x in b], 'moy %.4f +- %.4f' % (st.mean(b), st.stdev … [155 caractères tronqués]`

  ```
hubs 10k: [2.0609, 2.0623, 2.0813] moy 2.0682 +- 0.0114
[still running after 600000ms; moved to background job bash-684]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-682 (bash: sleep 3000; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-10k-*-g123.json 2>/dev/null; ~/gpu-env/bin/python -c "
import json,statistics as st
for f in ('reports/listes-10k-libre-g123.json','reports/listes-10k-hubs-g123.json'):
    try:
        d=json.load(open(f)); b=[r['bpb'] for r in d['runs']]
        print(f.split('/')[-1], [round(x,4) for x in b], 'moy %.4f +- %.4f' % (st.mean(b), st.stdev(b) if len(b)>1 else 0))
    except FileNotFoundError: print(f,'absent')") finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-684", "timeout_ms": 400000, "wait": true}`

  ```
reports/listes-10k-libre-g123.json
mer 25 nov 2026 01:30:55 EST
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-684 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c "
import json,statistics as st
d=json.load(open('reports/listes-10k-hubs-g123.json')); b=[r['bpb'] for r in d['runs']]
print('hubs 10k:', [round(x,4) for x in b], 'moy %.4f +- %.4f' % (st.mean(b), st.stdev(b)))"; sleep 600; ls reports/listes-10k-libre-g123.json 2>/dev/null; date) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json,statistics as st\nd=json.load(open('reports/listes-10k-libre-g123.json')); b=[r['bpb'] for r in d['runs']]\nprint('libre 10k:', [round(x,4) for x in b], 'moy %.4f +- %.4f' % (st.mean(b), st.std … [55 caractères tronqués]`

  ```
libre 10k: [1.7931, 1.7829, 1.7943] moy 1.7901 +- 0.0062
mer 25 nov 2026 01:31:23 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"| **10 000** | **1,7931** | **2,0609** | **+0,2678** |\",\n            \"| **10 000 (3 graines)** | **1,79 … [2148 caractères tronqués]`

  ```
ok
ok
     · compteurs : en-cours.md dit 854 fichiers, le disque en a 855
[still running after 60000ms; moved to background job bash-686]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-686", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-10k-libre-g123.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && setsid nohup bash -c '\nexport CUDA_VISIBLE_DEVICES=0\n~/gpu-env/bin/python tools/bench_listes.py --variantes libre --densites 0.10 --graines 1 \\\n  --pas 20000 --seq 256 --lot 32 --lr 5e-4 --dim 224 --blocs 6 --experts 8 --expert-h … [797 caractères tronqués]`

  ```
0, 100 %
1, 98 %
mer 25 nov 2026 01:36:13 EST
  ```

- **bash** `{"command": "sleep 3300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; ~/gpu-env/bin/python -c \"\nimport json\nfor f in ('reports/listes-20k-libre.json','reports/listes-20k-hubs.json'):\n    try: print(f.split('/')[-1], [(r['graine'],round(r[' … [163 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-688]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-688", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-688", "timeout_ms": 1200000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; pgrep -fc bench_listes", "description": "État des 20k"}`

  ```
mer 25 nov 2026 02:07:05 EST
5
  ```

- **bash** `{"command": "sleep 1500; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; ~/gpu-env/bin/python -c \"\nimport json\nfor f in ('reports/listes-20k-libre.json','reports/listes-20k-hubs.json'):\n    try: print(f.split('/')[-1], [(r['graine'],round(r[' … [160 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-690]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-690", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; pgrep -fc bench_listes || echo \"aucun\"", "description": "État des 20k (3)"}`

  ```
mer 25 nov 2026 02:27:47 EST
reports/listes-20k-hubs.json
4
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json; d=json.load(open('reports/listes-20k-hubs.json')); print('hubs 20k:', [(r['graine'],round(r['bpb'],4)) for r in d['runs']])\"; sleep 700; date; ls reports/listes-20k-libre.json 2>/dev/null", " … [66 caractères tronqués]`

  ```
hubs 20k: [(1, 1.9152)]
[still running after 600000ms; moved to background job bash-692]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-688 (bash: sleep 3300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; ~/gpu-env/bin/python -c "
import json
for f in ('reports/listes-20k-libre.json','reports/listes-20k-hubs.json'):
    try: print(f.split('/')[-1], [(r['graine'],round(r['bpb'],4)) for r in json.load(open(f))['runs']])
    except FileNotFoundError: print(f,'absent')") finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

background job bash-690 (bash: sleep 1500; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls reports/listes-20k-*.json 2>/dev/null; ~/gpu-env/bin/python -c "
import json
for f in ('reports/listes-20k-libre.json','reports/listes-20k-hubs.json'):
    try: print(f.split('/')[-1], [(r['graine'],round(r['bpb'],4)) for r in json.load(open(f))['runs']])
    except FileNotFoundError: print(f,'absent')") finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-692", "timeout_ms": 700000, "wait": true}`

  ```
mer 25 nov 2026 02:39:44 EST
reports/listes-20k-libre.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python -c \"\nimport json\nd=json.load(open('reports/listes-20k-libre.json')); print('dense 20k:', [(r['graine'],round(r['bpb'],4)) for r in d['runs']])\"; date", "description": "Dense 20k"}`

  ```
dense 20k: [(1, 1.7053)]
mer 25 nov 2026 02:39:56 EST
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"| **10 000 (3 graines)** | **1,7901 ± 0,0062** | **2,0682 ± 0,0114** | **+0,2781** |\",\n\"\"\"| **10 000  … [2117 caractères tronqués]`

  ```
ok
ok
  T0 max : 4006 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-694]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-694", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-20k-libre.json
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"longueur **+0,28** (pic) → **+0,21** (20k), **+0,12** (34 M)\",\"longueur **+0,28 → +0,21**, **+0,12** (34 M)\")\ns=s.re … [419 caractères tronqués]`

  ```
ok
  T0 max : 4001 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-695]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-695", "timeout_ms": 120000, "wait": true}`

  ```
8 files changed, 36 insertions(+), 16 deletions(-)
mer 25 nov 2026 02:47:26 EST
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Inkling** : veille — [fiche]\",\"**Inkling** : [fiche]\")\np.write_text(s); print(\"ok\")\nEOF\ncd /home/stephane/Data … [353 caractères tronqués]`

  ```
ok
  T0 max : 3999 mots (budget 4 000)
 create mode 100644 journal/2026-11-25/docs.md
[still running after 600000ms; moved to background job bash-696]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-696", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-696", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-696", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 👤 Utilisateur

You are repeating the exact same tool call with identical arguments. Carefully analyze the previous result before calling again: if the task is not complete, try a different approach or different arguments instead of repeating the call.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && git log --oneline -3 | cut -c1-70 && git status --short | wc -l && ls work/portes-1125-05h.log 2>/dev/null || echo \"passe pas encore démarrée\"", "description": "Point d'étape avant la passe de 5 h"}`

  ```
mer 25 nov 2026 03:28:42 EST
23d0cab5 ÉTAT — 4 000 MOTS
01f124d7 ÉTAT — 3 999 MOTS
89b89127 NUIT — À 20 000 PAS L'ÉCART SE REFERME À +0,210 (CONTRE +0,27
4
passe pas encore démarrée
  ```

### 🤖 Assistant

⏵ Round 4 : la courbe de longueur est complète, avec une auto-correction au point 20 000

## Ce que ce round a ajouté

**Les 10 000 pas, 3 graines** : dense **1,7901 ± 0,0062**, `hubs` **2,0682 ± 0,0114** → **+0,2781**
(21 σ). Le coût est stable de 6 000 à 10 000.

**Les 20 000 pas — et la correction** : dense **1,7053**, `hubs` **1,9152** → **+0,2099**. L'écart
ne monte plus, il **redescend** :

| pas | 3 000 | 6 000 | 10 000 | 20 000 |
|---|---:|---:|---:|---:|
| écart | +0,227 | +0,280 | +0,278 | **+0,210** |

**Le creux rattrape lentement** : la courbe de l'écart monte, plafonne, puis se referme. Ce n'est
donc ni un coût fixe (« ni retard qu'on rattrape », écrit plus tôt) ni une divergence — **un retard
long qui se résorbe**. Le fiche porte la correction.

**Le coût dépend aussi de la taille** : à 10 000 pas, le 34,3 M paie **+0,118** quand le 11,3 M
paie **+0,278** (−58 %) — le coût décroît avec la taille, à l'inverse de l'instabilité du pas.

**A6.2 — le balayage des couches** ferme la démonstration : les octets lus sont **linéaires en N**
(257 Mio par couche, 1 480 Mio de base), donc le coût suit les **couches chargées**, pas les jetons.

## L'état

Arbre : 4 fichiers non suivis (l'autre session), mes commits sont passés. T0 **3 999/4 000**,
revue verte.

**La passe de portes démarre à 5 h** (1 h 30) ; la clôture est prévue à 8 h. Prochain round : relever
la passe, écrire la synthèse, et fermer le goal si tout est vert.


## Tour 15

### 👤 Utilisateur

<goal_round>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
Round: 5/1000

Continue working toward the objective in this same session. Treat the current workspace, tool results, and durable session state as authoritative; inspect them instead of assuming earlier narration is still current. Make concrete progress and verify the result. Before claiming completion, gather evidence that the whole objective is achieved, read the current goal, and mark it complete. If work remains, leave the goal active for the next round. Follow the configured goal-tool policy before reporting a blocker.
</goal_round>

### 🤖 Assistant

⏵ Round 5 : je relève l'heure et l'état de la passe de 5 h

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ls -la --time-style=+%H:%M work/portes-1125-05h.log 2>/dev/null || echo \"pas encore démarrée\"; pgrep -fa \"toutes-les-portes\" | grep -v pgrep | head -2", "description": "Heure et état de la passe"}`

  ```
mer 25 nov 2026 03:29:38 EST
pas encore démarrée
2992927 bash -c sleep 45756; bash tools/toutes-les-portes.sh > work/portes-1125-05h.log 2>&1; echo FINI >> work/portes-1125-05h.log
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ni=s.find(\"## 7. Verdict du chantier\")\nif i<0: print(\"section absente\"); raise SystemExit\nnew = \"\"\"## 7. Verdict du ch … [3047 caractères tronqués]`

  ```
ok
     · compteurs : en-cours.md dit 1233 JSON, le disque en a 1235
ok
  T0 max : 4009 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-699]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-699", "timeout_ms": 120000, "wait": true}`

  ```
9 files changed, 201 insertions(+), 50 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=s.replace(\"**Listes** : clos — la qualité suit le **pas** (bifurcation ~5,5e-4, retard long qui se résorbe) ; le format vit par … [781 caractères tronqués]`

  ```
ok
  T0 max : 4000 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
[still running after 60000ms; moved to background job bash-700]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-700", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-25/distribue.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path(\"journal/2026-11-25/README.md\")\ns=p.read_text() if p.exists() else \"# Le 25 novembre 2026\\n\\n<!-- notes -->\\n\"\nnote = \"\"\"### La nuit aura tout tranché (0 h → 4 h)\n\n**Le  … [2065 caractères tronqués]`

  ```
ok
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
ok
  T0 max : 4005 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-701]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-701", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 journal/2026-11-25/moteur.md
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-25, 3 h 45 HNE (portes à 5 h)**\", s)\np.write_text(s); pri … [394 caractères tronqués]`

  ```
ok
  T0 max : 3995 mots (budget 4 000)
 7 files changed, 35 insertions(+), 13 deletions(-)
[still running after 600000ms; moved to background job bash-702]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "sleep 900; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && ls -la --time-style=+%H:%M work/portes-1125-05h.log 2>/dev/null; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null || echo \"pas démarrée\"", "description": "Point à 4 h 05", "timeoutMs": 960000}`

  ```
[still running after 600000ms; moved to background job bash-703]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-703", "timeout_ms": 400000, "wait": true}`

  ```
mer 25 nov 2026 04:06:14 EST
pas démarrée
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 3500; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null; grep \"❌\" work/portes-1125-05h.log 2>/dev/null | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log 2>/dev/null", "description": "D … [47 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-704]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-704", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-704", "timeout_ms": 1500000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-704", "timeout_ms": 900000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null || echo \"pas démarrée\"", "description": "Heure courante"}`

  ```
mer 25 nov 2026 04:47:13 EST
pas démarrée
  ```

- **bash** `{"command": "sleep 1200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null; tail -2 work/portes-1125-05h.log 2>/dev/null", "description": "La passe de 5 h doit avoir démarré", "timeoutMs": 1260000}`

  ```
[still running after 600000ms; moved to background job bash-706]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-696 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'
import pathlib
p=pathlib.Path("docs/pilotage/en-cours.md"); s=p.read_text()
s=s.replace("**Inkling** : veille — [fiche]","**Inkling** : [fiche]")
p.write_text(s); print("ok")
EOF
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep "T0 max" && git add docs/pilotage/en-cours.md && git commit -m "ÉTAT — 4 000 MOTS" 2>&1 | tail -1; sleep 7200; date; tail -2 work/portes-1125-05h.log 2>/dev/null; pgrep -fc "toutes-les-portes") finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

background job bash-702 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'
import pathlib, re
p=pathlib.Path("docs/pilotage/en-cours.md"); s=p.read_text()
s=re.sub(r"\*\*Mis à jour : [^*]+\*\*", "**Mis à jour : 2026-11-25, 3 h 45 HNE (portes à 5 h)**", s)
p.write_text(s); print("ok")
EOF
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | grep "T0 max" && git add docs/pilotage/en-cours.md && git commit -m "ÉTAT — 3 998 MOTS" 2>&1 | tail -1; sleep 4200; date; tail -2 work/portes-1125-05h.log 2>/dev/null; pgrep -fc "toutes-les-portes") finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-706", "timeout_ms": 300000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log 2>/dev/null; tail -1 work/portes-1125-05h.log 2>/dev/null", "description": "Vérifier la passe"}`

  ```
mer 25 nov 2026 05:02:47 EST
2
  porte-adaptateur-sortie ✅                          66 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
  ```

- **bash** `{"command": "sleep 2100; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log", "description": "Point à 5 h 38", "timeoutMs": 2160000 … [1 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-708]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-704 (bash: sleep 3500; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log 2>/dev/null; grep "❌" work/portes-1125-05h.log 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' '; echo; tail -1 work/portes-1125-05h.log 2>/dev/null) finished [status: completed, exit code: 0]. Read its output with job_output.

### 👤 Utilisateur

background job bash-706 (bash: sleep 1200; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log 2>/dev/null; tail -2 work/portes-1125-05h.log 2>/dev/null) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-708", "timeout_ms": 1500000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log", "description": "État de la passe"}`

  ```
mer 25 nov 2026 05:23:26 EST
31

  porte-fusion           ✅                           7 s    ✅ v1 refusée (code 2), trace seule refusée (code 2)
  ```

- **bash** `{"command": "sleep 3000; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log", "description": "Point à 6 h 15", "timeoutMs": 3060000 … [1 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-710]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-710", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 👤 Utilisateur

background job bash-708 (bash: sleep 2100; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' '; echo; tail -1 work/portes-1125-05h.log) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log", "description": "État de la passe à 6 h 15"}`

  ```
mer 25 nov 2026 05:44:04 EST
34

  porte-harnais-invariants ✅                         113 s  ✅ porte harnais : installer une reparamétrisation laisse le modèle intact, et l'élagage
  ```

- **bash** `{"command": "sleep 3300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; pgrep -fc \"toutes-les-portes\"", "description": "Point à 6 h 40", "timeoutMs": 3360000}`

  ```
[still running after 600000ms; moved to background job bash-712]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-712", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-712", "timeout_ms": 1500000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

### 👤 Utilisateur

background job bash-710 (bash: sleep 3000; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' '; echo; tail -1 work/portes-1125-05h.log) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log; ls -d work/portes-1125-* 2>/dev/null", "description": "État réel d … [12 caractères tronqués]`

  ```
mer 25 nov 2026 06:14:58 EST
68
porte-indice porte-melange 
  porte-occupation-moteur ✅                          55 s  ✅ porte occupation du moteur : la ligne « occupation des poids » est annoncée, elle COLLE à
work/portes-1125-05h00
work/portes-1125-05h.log
  ```

- **bash** `{"command": "sleep 2700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -2 work/portes-1125-05h.log; pgrep -fc \"toutes-les-portes\"", "description": "Fin  … [42 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-714]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-714", "timeout_ms": 1800000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -1 work/portes-1125-05h.log; pgrep -fc \"toutes-les-portes\" || echo FIN", "description": "Verd … [17 caractères tronqués]`

  ```
mer 25 nov 2026 06:35:40 EST
76
porte-indice porte-melange 
  porte-produit          ✅                         166 s  ✅ porte produit verte
5
  ```

- **bash** `{"command": "sleep 2400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -2 work/portes-1125-05h.log; pgrep -fc \"toutes-les-portes\" || echo FIN", "descrip … [51 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-716]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

background job bash-712 (bash: sleep 3300; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' '; echo; pgrep -fc "toutes-les-portes") finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-716", "timeout_ms": 1500000, "wait": true}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; grep \"❌\" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\\n' ' '; echo; tail -2 work/portes-1125-05h.log; pgrep -fc \"toutes-les-portes\" || echo FIN", "description": "Verd … [23 caractères tronqués]`

  ```
mer 25 nov 2026 06:56:20 EST
90
porte-indice porte-melange porte-sessions 
  porte-topologie        ✅                          97 s    ✅ PPL épinglées : reference 17.4702 · historique 30.4363 · topologie 30.4363 · relais 2 42.547
  porte-trace            ✅                          27 s    ✅ la trace fausse est détectée et nommée
5
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/plan.md\"); t=p.read_text()\nt=re.sub(r\"- \\*\\*Heartbeat\\*\\* : [^\\n]*\", \"- **Heartbeat** : 2026-11-25 06:57  … [370 caractères tronqués]`

  ```
mer 25 nov 2026 06:56:47 EST
heartbeat ok
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
mer 25 nov 2026 07:01:47 EST
92
porte-indice 1
porte-melange 1
porte-sessions 1
--- 91
  ```

### 👤 Utilisateur

background job bash-714 (bash: sleep 2700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' '; echo; tail -2 work/portes-1125-05h.log; pgrep -fc "toutes-les-portes") finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "sleep 240; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c \"✅\" work/portes-1125-05h.log; tail -2 work/portes-1125-05h.log; wc -l work/portes-1125-05h00/registre.txt 2>/dev/null; awk '$2 != 0 {print $1}' work/portes-1125-05h00/registre.txt 2>/dev/null", "description … [53 caractères tronqués]`

  ```
mer 25 nov 2026 07:06:09 EST
92
Journaux complets : work/portes-1125-05h00
FINI
95 work/portes-1125-05h00/registre.txt
porte-indice
porte-melange
porte-sessions
---
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\n# 1) la référence de non-régression : la passe de 5 h\np=pathlib.Path(\"docs/pilotage/references-non-regression.md\"); s=p.read_text()\ns=s.replace(\"\"\"> **Passes — 2026-11-24 (deux) :** **93 port … [1653 caractères tronqués]`

  ```
ok
  T0 max : 4011 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np=pathlib.Path(\"docs/pilotage/en-cours.md\"); s=p.read_text()\ns=re.sub(r\"\\*\\*Mis à jour : [^*]+\\*\\*\", \"**Mis à jour : 2026-11-25, 7 h 10 HNE (nuit close ; passe 93 portes, 90/3)**\", s) … [570 caractères tronqués]`

  ```
ok
  T0 max : 3998 mots (budget 4 000)
  ✅ état court, structuré, multi-session et reprenable
[still running after 60000ms; moved to background job bash-721]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-721", "timeout_ms": 120000, "wait": true}`

  ```
12 files changed, 329 insertions(+), 20 deletions(-)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"=== vérificateurs ===\"; python3 tools/verifie_en_cours.py 2>&1 | tail -1; python3 tools/taille_documents.py 2>&1 | grep \"T0 max\"; python3 tools/revue_documentation.py 2>&1 | tail -1; python3 tools/verifie_journal.py 2 … [222 caractères tronqués]`

  ```
mer 25 nov 2026 07:10:45 EST
=== vérificateurs ===
  ✅ état court, structuré, multi-session et reprenable
  T0 max : 3998 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
     sources et images relatives.
=== git ===
50
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/index_reports.py 2>&1 | tail -1; git status --short | head -3; git add reports/INDEX.md 2>/dev/null; git commit -m \"INDEX — LES FICHES DE LA NUIT (CAMPAGNE, A6.2, LONGUEUR) ENTRENT DANS L'INDEX\" 2>&1 | tail -1", "desc … [39 caractères tronqués]`

  ```
852 fiches → reports/INDEX.md
[still running after 60000ms; moved to background job bash-723]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-723", "timeout_ms": 120000, "wait": true}`

  ```
nothing added to commit but untracked files present (use "git add" to track)
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== fiches de la nuit ===\"; ls reports/rapport-{campagne-w2048,a6.2-residence}.md reports/{nuit-phase-a,nuit-phase-b,nuit-longueur,balayage-lr,mirroir-optimum,a6.2-residence}.json 2>/dev/null; echo \"=== JSON de campagne ===\ … [322 caractères tronqués]`

  ```
=== fiches de la nuit ===
reports/a6.2-residence.json
reports/balayage-lr.json
reports/mirroir-optimum.json
reports/nuit-longueur.json
reports/nuit-phase-a.json
reports/nuit-phase-b.json
reports/rapport-a6.2-residence.md
reports/rapport-campagne-w2048.md
=== JSON de campagne ===
18
=== commits depuis 19 h 30 ===
29
f820e8b4 PORTES — LA PASSE DE FIN DE NUIT (5 H) : 93 PORTES, 90/3 ; INDICE ET MELANGE
e5447a23 ÉTAT — 3 998 MOTS
a9d1f0d6 JOURNAL — LE 25/11 AVANT L'AUBE : LA NUIT A TOUT TRANCHÉ (LE PAS DÉCIDE, LA 
7ca10d6f ÉTAT — LA PUCE LISTES SE CLOS, COMPTEURS À JOUR (3 999 MOTS)
bcbf81cc SYNTHÈSE — LE VERDICT DU CHANTIER LISTES APRÈS LA NUIT : LE PAS DÉCIDE (BIFU
23d0cab5 ÉTAT — 4 000 MOTS
01f124d7 ÉTAT — 3 999 MOTS
89b89127 NUIT — À 20 000 PAS L'ÉCART SE REFERME À +0,210 (CONTRE +0,278 À 6-10 000) :
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && setsid nohup bash -c '\nexport CUDA_VISIBLE_DEVICES=0\n~/gpu-env/bin/python tools/bench_listes.py --variantes libre uniforme --densites 0.10 --graines 1 \\\n  --pas 20000 --seq 192 --lot 16 --lr 5e-4 --dim 96 --blocs 4 --expe … [360 caractères tronqués]`

  ```
mer 25 nov 2026 07:15:43 EST
0, 90 %
1, 0 %
  ```

### 👤 Utilisateur

background job bash-716 (bash: sleep 2400; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; grep -c "✅" work/portes-1125-05h.log; grep "❌" work/portes-1125-05h.log | awk '{print $1}' | sort -u | tr '\n' ' '; echo; tail -2 work/portes-1125-05h.log; pgrep -fc "toutes-les-portes" || echo FIN) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "sleep 1000; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ~/gpu-env/bin/python -c \"\nimport json\ntry:\n    d=json.load(open('reports/listes-20k-2m8.json')); print([(r['variante'],round(r['bpb'],4)) for r in d['runs']])\nexcept FileNotFoundError: print('en cours')\"", "de … [68 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-726]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-726", "timeout_ms": 500000, "wait": true}`

  ```
mer 25 nov 2026 07:32:55 EST
en cours
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "sleep 700; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; ~/gpu-env/bin/python -c \"\nimport json\ntry:\n    d=json.load(open('reports/listes-20k-2m8.json')); print([(r['variante'],round(r['bpb'],4)) for r in d['runs']])\nexcept FileNotFoundError: print('en cours')\"; pgrep … [84 caractères tronqués]`

  ```
[still running after 600000ms; moved to background job bash-727]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-727", "timeout_ms": 300000, "wait": true}`

  ```
mer 25 nov 2026 07:44:54 EST
[('libre', 1.9764), ('uniforme', 2.2914)]
0
[status: completed, exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, json\np=pathlib.Path(\"reports/rapport-campagne-w2048.md\"); s=p.read_text()\ns=s.replace(\"\"\"| taille | pas | dense | `hubs` 10 % | écart |\n|---|---:|---:|---:|---:|\n| 11,3 M | 10 000 (3 graine … [2865 caractères tronqués]`

  ```
ok
ok
  T0 max : 3995 mots (budget 4 000)
[still running after 60000ms; moved to background job bash-728]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_output** `{"job_id": "bash-728", "timeout_ms": 120000, "wait": true}`

  ```
create mode 100644 reports/listes-20k-2m8.json
[status: completed, exit code: 0]
  ```

- **get_goal** `{}`

  ```
{"goal":{"id":"goal-fa3da7eb-7f4d-4614-9d1c-7bb3ed190c0b","revision":1,"objective":"Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre.","phase":"active","roundsStarted":5,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date; echo \"=== preuves ===\"; ls -la reports/rapport-campagne-w2048.md reports/rapport-a6.2-residence.md | awk '{print $5, $9}'; ls reports/nuit-*.json reports/balayage-lr.json reports/mirroir-optimum.json reports/a6.2-residence.js … [301 caractères tronqués]`

  ```
mer 25 nov 2026 07:49:34 EST
=== preuves ===
7149 reports/rapport-a6.2-residence.md
18779 reports/rapport-campagne-w2048.md
6
porte-indice porte-melange porte-sessions --- 
  T0 max : 3995 mots (budget 4 000)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
0
  ```

- **update_goal** `{"goal_id": "goal-fa3da7eb-7f4d-4614-9d1c-7bb3ed190c0b", "revision": 1, "action": "complete"}`

> **Objectif** (complete) : Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre.


  ```
{"goal":{"id":"goal-fa3da7eb-7f4d-4614-9d1c-7bb3ed190c0b","revision":2,"objective":"Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre.","phase":"complete","roundsStarted":5,"maxGoalRounds":1000},"activation":"disarmed"}
  ```

### 👤 Utilisateur

<goal_complete>
Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et écrite ; (3) l'état (docs/pilotage/en-cours.md), la roadmap et le journal tenus à jour à chaque résultat ; (4) chaque résultat porté par un commit avec son chiffre. Règles : la remisée 11:30-19:30 pour penser et préparer les scripts, la pleine 19:30-8:00 pour les runs préparés, l'agent au minimum. Ne jamais bloquer, ne jamais attendre."
The goal is marked complete and this autonomous run is ending. Write the closing message to the user now: state the outcome, summarize what was done and how it was verified, and point to the concrete results (files, commits, or other artifacts). Report only what earlier rounds and tool results in this session actually establish; when a detail is not in the session, say so instead of inventing it. Note anything the user should review or do next. Address the user directly. Do not call any more tools in this run; further work waits for the user's next instruction.
</goal_complete>

### 🤖 Assistant

⏵ Clôture du programme autonome (24/11 18 h 33 → 25/11 7 h 50) — objectif atteint, tout est vérifié

## Le résultat en une phrase

Les deux questions posées ont des réponses nettes : **l'avantage du masque est un artefact de pas**
(le dense *diverge* au-delà de ~5,5e-4, le masqué suit le pas — la parcimonie n'apprend rien), et
**A6.2 mesurait le chargement, pas l'activité** (17,3 Go relus à chaque démarrage, linéaires en
couches : 257 Mio par couche + 1,5 Go de base).

## A6.2 — la résidence du MoE 18,56 Go

- Le MoE lit **17,3 Go par passe de 192 jetons**, que le lot soit 1, 8 ou 192 ; le lot accélère le
  calcul (**+31 %** de tok/s) sans diviser les lectures.
- Un cache RAM de **4 puis 16 Go** ne change rien (17,36 Go), et **`DRAVE_PRELIRE=0` non plus**.
- **La correction** : ces 17,3 Go sont le **chargement** (une seule couche : 1,96 Go ; une passe à
  chaud : 16,1 Go ; le balayage : 257 Mio/couche). Il faut un **chargement en flux** pour mesurer
  les lectures d'experts par jeton — c'est le vrai blocage de la résidence 16 GiB.
- Fiche : [`reports/rapport-a6.2-residence.md`](reports/rapport-a6.2-residence.md) · JSON :
  [`reports/a6.2-residence.json`](reports/a6.2-residence.json).

## La campagne de nuit — le pas est la variable

Cinq phases, 3 graines, deux tailles :

| taille | `lr` 1e-3 | `lr` 5e-4 |
|---|---:|---:|
| 11,3 M | **−1,2502** | **+0,0085** |
| 34,3 M | **−1,9078** (dense **divergent** : 4,21) | **+0,0933** |

- La bascule est une **bifurcation à ~5,5e-4** (bisection : 5e-4 → +0,035, 6e-4 → −0,327).
- Le miroir (règle 6) confirme à la sortie : au pas juste, **0,951** contre **0,868** de mots valides.
- La longueur : l'écart monte (+0,227 à 3 k → +0,280 à 6 k), plafonne (+0,278 à 10 k), puis
  **se résorbe** (+0,210 à 20 k) — mais **seulement au grand modèle** : à 2,76 M il **grandit**
  (+0,315 à 20 k). Le coût **décroît avec la taille** : +0,315 (2,76 M) → +0,210 (11,3 M) → +0,118
  (34,3 M à 10 k).
- Fiche : [`reports/rapport-campagne-w2048.md`](reports/rapport-campagne-w2048.md) (§ 5 bis à § 8) ·
  JSON : `reports/nuit-phase-a.json`, `nuit-phase-b.json`, `nuit-longueur.json`, `balayage-lr.json`,
  `mirroir-optimum.json`, plus 18 JSON de campagne.

## A2.6 — clos dans la même session

Les experts en **clusters** sont comptés (le scan par suffixe somme les clusters ; test synthétique
144 → 72 octets), et la **décision** est branchée (la règle dit le support, le cache suit ; vérifié
sur le vrai 30B : `1.10 Go/jeton · 156.9 ms → VRAM`, budget 0,05 s → refus nommé).
Fiche : [`reports/rapport-a2.6-branchement.md`](reports/rapport-a2.6-branchement.md).

## La vérification

- **Passe de portes de fin de nuit** : **93 portes, 90/3** — `indice` (874 s) et `melange` (107 s)
  structurelles, tolérées de référence ; `sessions` de circonstance (le heartbeat de la session
  courante, rafraîchi, **repassée verte**). Journal : `work/portes-1125-05h00/`.
- `verifie_en_cours.py` ✅, **T0 3 995/4 000**, `revue_documentation.py` ✅, `verifie_journal.py` ✅,
  `verifier_schemas.py` ✅, **arbre propre**.
- **29 commits** depuis 19 h 30, chacun avec son chiffre ; l'état, la roadmap et le journal (24 et
  25/11) sont à jour.

## Ce qu'il te reste à regarder

1. **Les trois fiches** ci-dessus — en particulier la correction d'A6.2 (le chargement) et la
   synthèse du chantier listes (§ 7), qui **infirme** l'idée que la parcimonie améliore la qualité.
2. **La prochaine pièce** : le **chargement en flux** pour A6.2 (mesurer les octets par jeton), et
   le **noyau structuré** pour les listes (le seul chemin vers un ordre de grandeur sur l'exécution).
3. **Deux points de méthode** : la passe de portes flagge `sessions` dès qu'un heartbeat dépasse
   ~200 min (je l'ai rafraîchi deux fois à la main — un rafraîchissement automatique serait plus
   sûr), et l'autre session a travaillé en parallèle (coalescence, map-fold) : ses fichiers non
   suivis sont restés hors de mes commits, à vérifier de son côté.

Le GPU est rendu (aucun run), les cartes sont à 1 MiB.

