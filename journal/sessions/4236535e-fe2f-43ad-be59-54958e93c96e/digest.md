# Session DSH — relecture

- identifiant : `4236535e-fe2f-43ad-be59-54958e93c96e`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:16:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier contrôle, 3 à 5 minutes, lecture seule, aucun fichier modifié. Vérifie 4 points et réponds **corrigé / partiel / non** avec fichier + citation courte :

1. **A6.2** : les statuts de `docs/pilotage/roadmap.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/backlog/index.md`, `docs/pilotage/backlog/A6.2-moe-local.md` et `docs/pilotage/backlog/dependances.md` §2 sont-ils tous cohérents (partiel, prenable, pas de « bloqué par aucun MoE ») ?
2. **Frontière** : `python3 tools/verifie_backlog.py` sort-il toujours `A6.2, N2, N4`, et `dependances.md` §2/§5, `en-cours.md` et `backlog/index.md` disent-ils le même compte ?
3. **Première contribution** : dans `docs/produit/demarrage.md` §2 bis, le clone du dépôt de développement, `tools/installe_hooks.sh` et une première tâche nommée sont-ils présents et exécutables de bout en bout ?
4. **Une contradiction restante** : en 3 minutes, trouves-tu encore une contradiction visible dans les pages d'entrée (README, REPRISE, docs/README, en-cours, roadmap) ? Si oui, donne-la ; sinon, dis « aucune ».

Termine par une note /10 « prêt à contribuer » et **un seul** point restant, s'il existe. 350 mots max, français.
Your parent agent id is "3133b0ff-561f-41d4-9134-ed8afc4a55b0". Before you finish, send your result to that agent with send_message({ agent_id: "3133b0ff-561f-41d4-9134-ed8afc4a55b0", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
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

⏵ Lecture des pages de pilotage et lancement du vérificateur de backlog

- **bash** `{"command": "git -C . status --short | head -20; git log --oneline -3", "description": "Check git status and recent commits"}`

  ```
M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
de7b8b11c DOCS — RE-TESTS 8/10 ET 7,5/10 : DÉPENDANCES §2 ALIGNÉES (A2.6 MESURÉE, A6.2 PARTIEL), R4.4 OUVERTE SUR LES SCANS RÉELS, LISTES EN CLÔTURE (LISTE-H FAIT), PREMIÈRE CONTRIBUTION EXÉCUTABLE (CLONE DEV + A6.2)
bb9e36dbd DOCS — VERDICT DES PORTES LISIBLE (awk '$1 ~ /^porte-/ && $2', LE RÉSUMÉ N'EST PLUS UNE FAUSSE PORTE), GANTT N2 À 80 %, COMPTEURS DE FAMILLES ET DE DOCUMENTS SANS CHIFFRE PÉRIMÉ
e01af2b0b DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py; echo \"EXIT=$?\"", "description": "Run backlog verifier"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
EXIT=0
  ```

- **bash** `{"command": "grep -n \"A6.2\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md docs/pilotage/backlog/index.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/dependances.md | head -80", "description": "Grep A6.2 occurrences in pilotage docs"}`

  ```
docs/pilotage/roadmap.md:32:| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
docs/pilotage/roadmap.md:50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) | **A6.2** : le **flux** (joint réel du graphe) ; **A5.4** : M0/M1 puis rig+ring ; le lot ≥ 2 assumé |
docs/pilotage/roadmap.md:71:1. **A — A6.2** : le **flux** (le joint réel du graphe : exp
… [3119 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des comptes de frontière et de la section « première contribution »

- **bash** `{"command": "sed -n '55,95p' docs/pilotage/backlog/dependances.md; echo '---- §5 ----'; sed -n '145,215p' docs/pilotage/backlog/dependances.md", "description": "Read dependances sections 2 and 5"}`

  ```
table recopiée à la main diverge au premier ajout. « Acquis » = la ligne est mesurée ou close, elle
ne demande aucun travail ; « sans fiche » = une ligne ouverte de la roadmap qui n'a pas encore de
contrat, donc pas de porte ni de contrôle négatif.

### A — le moteur

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **A2.6** | mesurée | A2 (acquis) | — | — | [A2.6-ordonnanceur.md](A2.6-ordonnanceur.md) |
| **A3.2** | mesurée | A3 (acquis) | — | A3.3 | [A3.2-granularite.md](A3.2-granularite.md) |
| **A3.3** | mesurée | A3.2 (dure) | — | — | [A3.3-seuil.md](A3.3-seuil.md) |
| **A3.4** | bloquée | A3 (acquis) | bloqué : le compte et le runtime Colab | — | [A3.4-colab.md](A3.4-colab.md) |
| **A5.4** | bloquée | A5 (acquis) | bloqué : la carte Stratix V | — | [A5.4-fpga.md](A5.4-fpga.md) |
| **A6.2** | partiel | — | — (le MoE 18,56 Go **tourne** ; le **flux** manque) | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
| **A8.0** | mesurée | A8 (acquis) | — | A8.3 | [A8.0-portes-ppl.md](A8.0-portes-ppl.md) |
| **A8.3** | mesurée | A8.0 (dure) | — | — | [A8.3-defaut.md](A8.3-defaut.md) |

### B — l'intelligence

| item | état | dépend de 
… [6419 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"fronti\\|libre\\|bloqu\\|partiel\" docs/pilotage/en-cours.md docs/pilotage/backlog/index.md | head -50", "description": "Grep frontier wording in en-cours and index"}`

  ```
docs/pilotage/en-cours.md:33:- **Bloquants** : aucun ; la remise du week-end est à confirmer (borne **169,41 $**).
docs/pilotage/en-cours.md:46:- **Bloquants** : aucun. **Journal** : [la session](../../journal/sessions/1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7/).
docs/pilotage/en-cours.md:52:- **L** : contrat ; frontière 1,0 / langue 0,137/0,9687 ; fusion **0,9309/0,8226/0,8784/0,9954**.
docs/pilotage/en-cours.md:75:## Les chantiers et leurs bloquants
docs/pilotage/en-cours.md:77:**Dépendances** : [le graphe](backlog/dependances.md) ; cette table ne garde que les **bloquants
docs/pilotage/en-cours.md:80:| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
docs/pilotage/en-cours.md:87:| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |
docs/pilotage/backlog/index.md:32:| **partiel** | une partie est mesurée, l'autre reste ; la fiche dit laquelle |
docs/pilotage/backlog/index.md:34:| **bloquée** | une dépendance nommée l'empêche d'avancer |
docs/pilotage/backlog/index.md:39:**P0** = prochaine action non bloquée ; **P1** = après P0 ou dépend d'une ligne en cours ; **P2** = utile mais
docs/pilotage/backlog/i
… [1358 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"2 bis\" -A 40 docs/produit/demarrage.md | head -70", "description": "Read demarrage section 2 bis"}`

  ```
56:## 2 bis. Contribuer (dépôt de développement)
57-
58-Le clone public suffit pour le produit ; pour **contribuer**, il faut le dépôt de développement :
59-
60-```bash
61-git -c protocol.file.allow=always clone --recurse-submodules https://github.com/stephanedenis/drave.git
62-cd drave
63-bash tools/installe_hooks.sh      # le pre-commit versionné (état + journal)
64-```
65-
66-Puis trois réflexes :
67-
68-1. les hooks sont installés par la commande ci-dessus ;
69-2. lire `AGENTS.md`, `docs/pilotage/en-cours.md`, puis **un** document de tâche
70-   ([`docs/methode/resultats.md`](../methode/resultats.md) pour écrire, [`docs/methode/portes.md`](../methode/portes.md) pour vérifier) ;
71-3. choisir une ligne **non bloquée** : `python3 tools/verifie_backlog.py` imprime la **frontière** ;
72-   la roadmap donne l'ordre et la prochaine action. **Première tâche possible aujourd'hui** :
73-   **A6.2 — le flux** (partiel, non réclamée ; fiche `A6.2-moe-local.md`).
74-
75-Avant de conclure : `python3 tools/revue_documentation.py`, `bash tools/porte-tableaux.sh`,
76-`python3 tools/taille_documents.py`, `python3 tools/verifie_en_cours.py` ; puis commit explicite
77-(`git add` fichier par fichi
… [815 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des hooks, du clone et chasse à une contradiction résiduelle

- **bash** `{"command": "ls -l tools/installe_hooks.sh; head -25 tools/installe_hooks.sh; echo '--- hooks versionnés ---'; ls -l tools/hooks 2>/dev/null || git ls-files | grep -i hook; echo '--- gitmodules ---'; cat .gitmodules; echo '--- remote ---'; git remote -v", "description": "Inspect hooks installer and  … [12 caractères tronqués]`

  ```
-rwxr-xr-x. 1 stephane stephane 601 31 oct 12:55 tools/installe_hooks.sh
#!/bin/sh
# installe_hooks.sh — installe le hook pre-commit versionné (état + journal).
#
# Le hook est dans tools/hooks/pre-commit, pas seulement dans .git/hooks : il est
# ainsi versionné, relu en revue, et réinstallable. À lancer après un clone.
set -u
cd "$(dirname "$0")/.."
install -m 0755 tools/hooks/pre-commit .git/hooks/pre-commit \
    || { echo "  ❌ hook NON installé (voir l'erreur ci-dessus)"; exit 1; }
[ -x .git/hooks/pre-commit ] || { echo "  ❌ .git/hooks/pre-commit absent ou non exécutable"; exit 1; }
echo "  hook installé : .git/hooks/pre-commit (état + journal)"
--- hooks versionnés ---
total 4
-rwxr-xr-x. 1 stephane stephane 1470 31 oct 12:55 pre-commit
--- gitmodules ---
[submodule "tools/docwatch"]
	path = tools/docwatch
	url = https://github.com/stephanedenis/docwatch.git
[submodule "tools/structures"]
	path = tools/structures
	url = /home/stephane/Data13TB/stephane/GitHub/drave-structures
--- remote ---
origin	git@github.com:stephanedenis/drave.git (fetch)
origin	git@github.com:stephanedenis/drave.git (push)
  ```

- **bash** `{"command": "grep -n -i \"A6\\.2\\|frontière\\|3 à la\\|libre\\|première tâche\\|installe_hooks\" README.md REPRISE.md docs/README.md | head -40", "description": "Grep entry pages for A6.2 and hooks"}`

  ```
(no output)
  ```

- **bash** `{"command": "sed -n '1,60p' docs/pilotage/backlog/index.md; echo '=== EN-COURS 75-100 ==='; sed -n '75,100p' docs/pilotage/en-cours.md", "description": "Read backlog index intro and en-cours table"}`

  ```
# Le backlog des fonctionnalités — index

> **Ce que ce dossier est.** Une **fiche par fonctionnalité** à documenter et à implémenter : le programme
> **R (le lecteur)** et les lignes ouvertes des programmes A, B et N. Une fiche n'est **pas** un résultat :
> elle porte le besoin, le contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse. Le
> résultat, quand il existe, vit dans `reports/`.
>
> **La roadmap** est [`../roadmap.md`](../roadmap.md) ; l'**analyse** qui a ouvert le programme R est
> [`../../theorie/lecture-rapide.md`](../../theorie/lecture-rapide.md) ; l'**état courant** est
> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **37 fiches** : 20 pour R, 17 pour les lignes
> ouvertes A/B/N ; le **graphe** des dépendances est dans [`dependances.md`](dependances.md).

## Comment utiliser une fiche

1. **Lire le besoin et le contrat** — c'est ce qui dit si la fonctionnalité est prête à être codée.
2. **Vérifier la porte et les contrôles négatifs** — sans eux, la fonctionnalité n'est pas mesurable.
3. **Écrire la fiche de résultat dans `reports/`** quand la mesure existe, puis mettre à jour la fiche et la
… [4557 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,55p' docs/pilotage/backlog/dependances.md; echo '=== FICHE A6.2 ==='; sed -n '1,45p' docs/pilotage/backlog/A6.2-moe-local.md", "description": "Read dependances intro and A6.2 sheet"}`

  ```
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> quatre chantiers (A, B, N, R), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-11-25.** 37 fiches, 1 ligne ouverte **sans fiche**, 43 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrai
… [3705 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"clone\\|sous-module\\|submodule\\|installe_hooks\\|contribu\" README.md REPRISE.md docs/README.md docs/produit/demarrage.md | head -40", "description": "Grep clone and contribution mentions"}`

  ```
README.md:275:| le **serveur de documentation** (sous-module) | [`tools/docwatch/`](tools/docwatch/) · [dépôt public](https://github.com/stephanedenis/docwatch) |
README.md:281:**Sous-module.** `tools/docwatch/` est un dépôt Git indépendant, épinglé comme sous-module. Après un clone :
README.md:282:`git submodule update --init --recursive`. Ses évolutions se font là, puis le pointeur est
README.md:294:2. [`AGENTS.md`](AGENTS.md) — les règles non négociables ; **contribuer** : [`docs/produit/demarrage.md`](docs/produit/demarrage.md) § 2 bis ;
docs/produit/demarrage.md:4:> les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
docs/produit/demarrage.md:6:> clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
docs/produit/demarrage.md:14:## 1. Cloner
docs/produit/demarrage.md:17:git clone --recurse-submodules https://github.com/stephanedenis/drave.git
docs/produit/demarrage.md:21:> **Les sous-modules.** `tools/structures` (les données de S) et `tools/docwatch` sont des
docs/produit/demarrage.md:22:> sous-modules ; sur cette machine leurs URLs sont **locales** (`/home/stephane/...`) et Git
docs/produit/demarrage.md:24:> (
… [1402 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"réclam\\|personne\\|auteur\\|assign\" docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/roadmap.md docs/produit/demarrage.md | head -20; echo '=== gantt ==='; sed -n '90,125p' docs/pilotage/roadmap.md", "description": "Check claim wording and roadmap gantt A6.2"}`

  ```
docs/produit/demarrage.md:73:   **A6.2 — le flux** (partiel, non réclamée ; fiche `A6.2-moe-local.md`).
=== gantt ===
@startgantt
scale 2
Title Les chantiers — ordre de dépendance (durées indicatives, aucune échéance)
Project starts 2026-10-29
[A1–A8] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32
[A2.6] lasts 2 days and is 100% complete and is colored in #2e7d32
[A3.4/A5.4] lasts 1 day and is colored in #b03a2e
[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00
[B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e
[B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32
[B12.10] lasts 1 day and is colored in #6a1b9a
[R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R0.5] lasts 2 days and is 100% comp
… [756 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche ciblée d'états contradictoires dans README, REPRISE et docs/README

- **bash** `{"command": "wc -l README.md REPRISE.md docs/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md; echo '=== REPRISE ==='; sed -n '1,120p' REPRISE.md", "description": "Read REPRISE.md and sizes"}`

  ```
334 README.md
  178 REPRISE.md
  113 docs/README.md
  115 docs/pilotage/en-cours.md
  398 docs/pilotage/roadmap.md
 1138 total
=== REPRISE ===
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).

**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».

## 1. Les cinq premières minutes

```bash
date                 
… [8051 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -E \"37|43|3 à|trois|fronti|prochaine action|A6|N2|N4\" docs/README.md docs/pilotage/backlog/index.md docs/pilotage/roadmap.md | head -50", "description": "Grep counts and frontier in index/roadmap/docs README"}`

  ```
docs/README.md:37:| [`pilotage/roadmap.md`](pilotage/roadmap.md) | l'**ordre** : A/B/N/R · S/L/D, état et prochaine action |
docs/README.md:56:| [`theorie/histoire.md`](theorie/histoire.md) | [Qtrinet](theorie/glossaire/entrees/qtrinet.md) → Drave, les trois âges |
docs/README.md:62:| [`theorie/rsn-3-niveaux.md`](theorie/rsn-3-niveaux.md) · [`theorie/rsn-interface.md`](theorie/rsn-interface.md) · [`theorie/contrat-bloc-langue.md`](theorie/contrat-bloc-langue.md) | le RSN à trois niveaux · son interface · le contrat du bloc langue |
docs/README.md:94:| [`produit/demarrage.md`](produit/demarrage.md) | le **quickstart** : cinq minutes, trois commandes |
docs/pilotage/backlog/index.md:10:> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **37 fiches** : 20 pour R, 17 pour les lignes
docs/pilotage/backlog/index.md:39:**P0** = prochaine action non bloquée ; **P1** = après P0 ou dépend d'une ligne en cours ; **P2** = utile mais
docs/pilotage/backlog/index.md:57:| R11 | [Contexte hiérarchique et état de section](R11-contexte-hierarchique.md) | spécifiée | P1 | R01, N1, N2 | R1.1 |
docs/pilotage/backlog/index.md:66:| R43 | [Bloc maths](R43-
… [8936 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,12p' docs/pilotage/backlog/N4-usage-sft.md; echo '=== deps N4 ==='; grep -n \"N4\" docs/pilotage/backlog/dependances.md | head; echo '=== roadmap 190-202 ==='; sed -n '190,202p' docs/pilotage/roadmap.md", "description": "Compare N4 dependency claims"}`

  ```
# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
> **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).

## Le besoin

Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.

**Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.
=== deps N4 ===
89:| **N4** | partiel | — | N2 (plafond) | N5 | [N4-usage-sft.md](N4-usage-sft.md) |
90:| **N5** | sans fiche | N2 (dure), N4 (dure) | — | — | — |
108:| **R31** | spécifiée | R01 (dure), R03 (dure), R21 (dure) | N4 (plafond) | R32, R51, R52 | [R31
… [3045 caractères tronqués]
  ```

- **bash** `{"command": "ls -ld /home/stephane/Data13TB/stephane/GitHub/drave-structures 2>&1; timeout 20 git ls-remote https://github.com/stephanedenis/drave.git HEAD 2>&1 | head -5; echo \"EXIT=$?\"", "description": "Check local submodule path and public remote access"}`

  ```
drwxr-xr-x. 1 stephane stephane 566 20 nov 23:03 /home/stephane/Data13TB/stephane/GitHub/drave-structures
06c912f67571d872bdd30e0896ddb6aeb6d2f610	HEAD
EXIT=0
  ```

- **bash** `{"command": "sed -n '270,300p' README.md; echo '=== demarrage 14-35 ==='; sed -n '14,35p' docs/produit/demarrage.md", "description": "Read README submodule and demarrage clone notes"}`

  ```
| **les résultats**, mesure par mesure, avec les contrôles | [`reports/README.md`](reports/README.md) · [`reports/`](reports/) |
| **la théorie** (8 chapitres) et la carte du raisonnement | [`docs/theorie/synthese/index.md`](docs/theorie/synthese/index.md) · [chap. 5](docs/theorie/synthese/05-la-pensee-sans-verbaliser.md) |
| **la méthode** et ses pièges | [`docs/theorie/synthese/06-comment-savoir.md`](docs/theorie/synthese/06-comment-savoir.md) |
| le **récit daté** de la recherche | [`journal/`](journal/) |
| les **instruments** (les expériences sont rejouables) | [`tools/`](tools/) |
| le **serveur de documentation** (sous-module) | [`tools/docwatch/`](tools/docwatch/) · [dépôt public](https://github.com/stephanedenis/docwatch) |
| les **corpus** | [`data/`](data/) (non versionné) |
| le **moteur d'inférence** (Rust) | [`drave-core/`](drave-core/) |
| l'**état des capacités du moteur** (archive) | [`docs/archive/etat-cerveau.md`](docs/archive/etat-cerveau.md) |
| les **règles de travail** du dépôt | [`AGENTS.md`](AGENTS.md) |

**Sous-module.** `tools/docwatch/` est un dépôt Git indépendant, épinglé comme sous-module. Après un clone :
`git submodule update --init --recursive`. Se
… [2275 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la publication du commit et de la validité du hook

- **bash** `{"command": "git status -sb | head -3; git rev-parse HEAD origin/main 2>&1; echo '--- non poussés ---'; git log --oneline origin/main..HEAD 2>&1 | head -5; echo '--- fichiers suivis ---'; git ls-files tools/installe_hooks.sh tools/hooks/pre-commit docs/produit/demarrage.md", "description": "Check br … [29 caractères tronqués]`

  ```
## s/v7...origin/s/v7 [ahead 134]
M  docs/pilotage/en-cours.md
M  docs/pilotage/programme-r.md
fatal: ambiguous argument 'origin/main': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
de7b8b11c2fa3cda8107c42610e25d239471ea19
origin/main
--- non poussés ---
fatal: ambiguous argument 'origin/main..HEAD': unknown revision or path not in the working tree.
Use '--' to separate paths from revisions, like this:
'git <command> [<revision>...] -- [<file>...]'
--- fichiers suivis ---
docs/produit/demarrage.md
tools/hooks/pre-commit
tools/installe_hooks.sh
  ```

- **bash** `{"command": "bash -n tools/installe_hooks.sh && echo SYNTAX_OK; bash -n tools/hooks/pre-commit && echo HOOK_SYNTAX_OK; head -30 tools/hooks/pre-commit; echo '--- ls-remote submodule ---'; timeout 10 git -c protocol.file.allow=always ls-remote /home/stephane/Data13TB/stephane/GitHub/drave-structures  … [80 caractères tronqués]`

  ```
SYNTAX_OK
HOOK_SYNTAX_OK
#!/bin/sh
# pre-commit — l'état accompagne le fait, le journal accompagne le code.
#
# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
# ne vit que dans .git/hooks ne survit ni au clone ni au nettoyage.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 0

# 1. Aucun fait (reports/, roadmap, backlog) ne se commite sans sa ligne d'état.
#    C'est la garantie de fraîcheur de docs/pilotage/en-cours.md : elle ne dépend
#    pas de la survie d'une session « principale », elle est vérifiée au commit.
if ! python3 tools/verifie_etat_a_jour.py --index; then
    echo "  ⛔ commit refusé : un fait sans ligne d'état."
    echo "     mets docs/pilotage/en-cours.md à jour, puis :"
    echo "     git add docs/pilotage/en-cours.md"
    exit 1
fi

# 2. Archive les traces de session DSH avant chaque commit : le journal doit
#    accompagner le code, pas le suivre.
python3 tools/archive_sessions.py --quiet >/dev/null || { echo "  ⛔ archivage des sessions en échec"; exit 1; }
python3 tools/session_report.py --quiet >/dev/null || { echo "  ⛔ rapport de session en échec"; exit 1; }
# Le journal du jour, par thème (sources : git + journal/sess
… [333 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"moE\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md docs/pilotage/backlog/index.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/dependances.md", "description": "Grep all MoE mentions"}`

  ```
docs/pilotage/roadmap.md:150:| **A6** | apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md) | ✅ / ⏳ | **A6.2** : 17,3 Go lus = le chargement, pas les experts — il manque le **flux** ; A6.1/A6.3 ont rendu leurs négatifs ; l'élagage topologique démarre sur un modèle non quantifié |
docs/pilotage/roadmap.md:191:(GGUF, Qwen3-MoE, le modèle monolithique) par un **format** (DRVM) et un **modèle** (`drave-n0`) conçus pour les
docs/pilotage/backlog/index.md:86:| A6.2 | [Routage MoE appris](A6.2-moe-local.md) | partiel | P0 | — | A6.2 |
docs/pilotage/backlog/A6.2-moe-local.md:1:# A6.2 — Routage MoE appris (MoE local)
docs/pilotage/backlog/A6.2-moe-local.md:6:> **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
docs/pilotage/backlog/A6.2-moe-local.md:10:Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux**, pas avec le chargement.
docs/pilotage/backlog/dependances.md:68:| **A6.2** | partiel | — | — (le MoE 18,56 Go **tourne** ; le **
… [279 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de la présence du commit documentaire sur le dépôt public

- **bash** `{"command": "git branch -a | head -10; echo '--- refs publiques ---'; timeout 25 git ls-remote --heads --tags https://github.com/stephanedenis/drave.git 2>&1 | head -20; echo '--- local présent ? ---'; timeout 25 git ls-remote https://github.com/stephanedenis/drave.git 2>&1 | grep -c de7b8b11c", "de … [44 caractères tronqués]`

  ```
backup/pre-scrub-20261101-133055
  master
  s/close
* s/v7
  remotes/origin/HEAD -> origin/master
  remotes/origin/master
  remotes/origin/s/close
  remotes/origin/s/v7
--- refs publiques ---
06c912f67571d872bdd30e0896ddb6aeb6d2f610	refs/heads/master
f7195ce06a9967839a0f0803b51ed952c5d04980	refs/heads/s/close
06c912f67571d872bdd30e0896ddb6aeb6d2f610	refs/heads/s/v7
efb4a4562ce8297b273a94d81f8115ac9e8c674d	refs/tags/chantier-2026-11-14
0e75f101734145489cc45389feb6489591d324fd	refs/tags/chantier-2026-11-14^{}
fba7b1d93b46b06ea6661beaaf284ac961926c94	refs/tags/exploitable-2026-11-16
ae3c24f2d8bb36311bc1d05e349b032c429a732c	refs/tags/exploitable-2026-11-16^{}
9960b37f7d28fd77d85f0868fefa53d0ab7aa67b	refs/tags/semaine-2-2026-11-20
b2ac298a62214c2364f022a449695e87fdd7b1df	refs/tags/semaine-2026-11-14
0e75f101734145489cc45389feb6489591d324fd	refs/tags/semaine-2026-11-14^{}
--- local présent ? ---
0
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Vérification de ce que contient réellement le clone public

- **bash** `{"command": "for f in tools/installe_hooks.sh docs/produit/demarrage.md docs/pilotage/backlog/A6.2-moe-local.md; do printf '%s : ' \"$f\"; git cat-file -e \"06c912f:$f\" 2>/dev/null && echo present || echo ABSENT; done; echo '--- §2 bis dans le clone public ---'; git show 06c912f:docs/produit/demarr … [210 caractères tronqués]`

  ```
tools/installe_hooks.sh : present
docs/produit/demarrage.md : present
docs/pilotage/backlog/A6.2-moe-local.md : present
--- §2 bis dans le clone public ---
0
--- A6.2 statut public ---
# A6.2 — Routage MoE appris (MoE local)

> **Statut** : bloquée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A6 · **Bloqué par** : aucun MoE local dans 16 Go de VRAM
> **Ligne de roadmap** : A6.2 · **Fiche de résultat attendue** : rapport-a62-moe.md (à créer dans `reports/`)
> **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
> **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
  ```

- **bash** `{"command": "git log -1 --format='%ci %s' 06c912f; echo '--- en-cours public ---'; git show 06c912f:docs/pilotage/en-cours.md | grep -n \"A6.2\\|frontière\\|3 à\" | head -10; echo '--- roadmap public ---'; git show 06c912f:docs/pilotage/roadmap.md | grep -n \"A6.2\" | head -10; echo '--- index publi … [140 caractères tronqués]`

  ```
2026-11-22 05:25:32 -0500 SYNTHÈSE — LE CLASSEMENT FINAL DES CINQ CHECKPOINTS EST COMPLET : 34 M 0,666 · 100 M 1 Go 0,755/0,763 · 100 M 3,44 Go 0,842 (15 MIN) / 0,854 (2 H 25) ; LE MEILLEUR RAPPORT TEMPS/QUALITÉ EST 15 MINUTES POUR 0,842
--- en-cours public ---
48:- **L — le bloc langue** : contrat ; frontière script 1,0 / langue 0,137/0,9687 ; fusion réparée **0,9309/0,8226/0,8784/0,9954**.
73:| chantier | frontière (graphe) | bloquant (ressource) | prochaine action |
75:| **A — le moteur** | **A2.6** | A3.4 Colab ; A5.4 rig+ring ; **A6.2 libre** (MoE 18,56 Go, PPL 37,2013 ; résidence 16 GiB) | **A2.6** (experts et tête) ; **A6.2** rapport + A8.3b2 |
80:| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | 1 ligne sans fiche | `verifie_backlog.py` |
86:**A** : les clusters et les bandes d'A2.6 ; A3.4 (Colab), A5.4 (FPGA : P2 + RTL), A6.2. **R** : la
--- roadmap public ---
30:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règle) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les 
… [1420 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"dépôt de développement\" README.md REPRISE.md docs/README.md docs/produit/demarrage.md | head; echo '--- statut local A6.2 ---'; sed -n '1,4p' docs/pilotage/backlog/A6.2-moe-local.md; echo '--- gantt N4 ---'; sed -n '126,130p' docs/pilotage/roadmap.md; echo '--- N4 fiche ---' … [105 caractères tronqués]`

  ```
docs/produit/demarrage.md:56:## 2 bis. Contribuer (dépôt de développement)
docs/produit/demarrage.md:58:Le clone public suffit pour le produit ; pour **contribuer**, il faut le dépôt de développement :
docs/produit/demarrage.md:84:> obtient. Le dépôt de développement, avec ce sous-module, rend `rôle=agent`, `GV → chat`, et
docs/produit/demarrage.md:102:**Clone sans `tools/structures`** : `rôle=objet` ; le dépôt de développement rend `rôle=agent` et `→ chat`.
docs/produit/demarrage.md:126:**Clone sans `tools/structures`** : F1 **81,88 %**, attachement **88,70 %** ; le dépôt de développement rend F1 **79,02 %**, attachement **99,58 %**.
--- statut local A6.2 ---
# A6.2 — Routage MoE appris (MoE local)

> **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
> **Ligne de roadmap** : A6.2 · **Fiche de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md) (mesuré) ; il reste le **flux**
--- gantt N4 ---
[R4.4] starts at [R4.1–R4.3]'s end
[N2] starts at [N0/N1]'s end
[N4] starts at [N2]'s end
[N5] starts at [N4]'s end
@endgantt
--- N4 fiche ---
# N4 — Usage : SFT, servic
… [250 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du verdict au parent puis réponse finale

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "**1. A6.2 — corrigé.** Localement cohérent : fiche `A6.2-moe-local.md` « Statut : partiel · … · Bloqué par : aucun » ; `dependances.md` §2 « A6.2 | partiel | — | — (le MoE 18,56 Go tourne ; le flux manque) » ; `index.md` « partiel | P0 … [1714 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Verdict final, lecture seule, aucun fichier modifié

**1. A6.2 — corrigé.** Localement cohérent : fiche `A6.2-moe-local.md` « Statut : partiel · … · Bloqué par : aucun » ; `dependances.md` §2 « A6.2 | partiel | — | — (le MoE 18,56 Go tourne ; le flux manque) » ; `index.md` « partiel | P0 | — » ; `roadmap.md` « il manque le flux » ; `en-cours.md` « A6.2 | A3.4 (Colab) ; A5.4 | A6.2 : le flux ». Aucune occurrence locale de « bloqué par aucun MoE ».

**2. Frontière — corrigé.** `verifie_backlog.py` sort « frontière (3) : A6.2, N2, N4 ». `dependances.md` §2 : « La frontière fait 3 items » ; §5 : « Trois items » et les trois mêmes ; `en-cours.md` : « 3 à la frontière ». `backlog/index.md` ne chiffre pas la frontière, mais ses lignes concordent (A6.2 P0 ; N2/N4 P1). 37 fiches / 43 arêtes concordent aussi.

**3. Première contribution — partiel.** Les pièces existent dans l'arbre local : `demarrage.md` §2 bis, `tools/installe_hooks.sh` exécutable, « Première tâche possible aujourd'hui : A6.2 — le flux ». Mais le clone documenté ne les rend pas : HEAD public `06c912f` (22/11), branche locale `s/v7` « ahead 134 », et `git show 06c912f:docs/produit/demarrage.md` ne contient aucun « 2 bis » ; la fiche publique dit « bloquée · P3 … aucun MoE local dans 16 Go de VRAM ». De plus, `--recurse-submodules` bute sur `.gitmodules` : `url = /home/stephane/.../drave-structures`, chemin non portable.

**4. Contradiction restante — oui.** Dans `roadmap.md`, le Gantt déclare `[N4] starts at [N2]'s end`, alors que la fiche N4 dit « Dépend de : — · Plafonné par : N2 », `dependances.md` §5 « aucune arête dure ; N2 est un plafond » et `en-cours.md` « N2, N4 | aucun ». N4 est donc à la fois libre et posté après N2.

**Note : 7/10 prêt à contribuer.** Le contenu local est cohérent et la frontière exacte ; ce qui bloque, c'est la publication et le sous-module en chemin absolu.

**Seul point restant :** pousser `s/v7` (134 commits) pour que le clone public porte réellement le §2 bis et l'A6.2 « partiel » ; corriger le Gantt N4 au passage.

