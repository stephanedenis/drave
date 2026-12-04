# Session DSH — relecture

- identifiant : `8f4c45a0-1222-4f24-88a9-bbb32ccbe6c9`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-03 22:36:15
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. Règles absolues : ne commite pas ; ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/ ; n'écris que les fichiers listés ci-dessous ; ne modifie pas tools/dhatu_v14.py ni tools/memoire_travail.py. Utilise python3 (numpy 2.5.3 disponible). Pas de GPU.

OBJECTIF (une phrase) : mesurer le pont dhātu × V14 sur le FRANÇAIS — une langue que le décomposeur anglais ne couvre pas — en utilisant l'artefact de lexique V14 français comme source d'atomes.

CONTEXTE MESURÉ (à lire avant) : reports/rapport-pont-dhatu-v14.md. Le pont est mesuré en anglais : chaque mot de contenu reçoit son atome V14 dominant du décomposeur de Panini (source « lexicon » seulement), la table déclarée 14 → 7 (MAPPING dans tools/dhatu_v14.py) prédit un dhātu, et le mot est un succès si ce dhātu est dans ceux que le mot déclenche dans les listes de dhātu (LEXIQUE anglais, FRANCAIS français, dans tools/dhatu_v14.py). Contrôles : table permutée (10 000), atomes mélangés selon la fréquence. Résultat en anglais : 0,403 contre 0,143, p 0,0008 ; le français n'est pas testé parce que le décomposeur est anglais (il ne rend que des atomes de repli, écartés).

CE QUI CHANGE : reports/lexique-v14-30k.npz + reports/lexique-v14-30k.meta.json — 22 999 mots français, vecteurs V14 de 14 dimensions (float16), appris par ridge sur des paires parallèles (corr. 0,34, 84× le hasard ; voir reports/rapport-lexique-consolide.md). Le chargeur est tools/lexique_v14.py, fonction charger(meta_chemin, avec_ybar=False) → dict mot → vecteur de 14 flottants (l'ordre des 14 atomes est ATOMES dans tools/rsn_atomes.py : ∃ ∆ ∼ ↗ ⊙ ⧖ ◇ № ⊕ ⊗ λ ⊞ ≍ ≡). C'est une PROJECTION APPRISE, pas un lexique : c'est une limite à déclarer, pas un défaut à cacher.

PROTOCOLE EXACT :
1. Charge l'artefact (charger) et vérifie sa couverture (mots, sha256 via --verifier si utile).
2. Textes français, au moins 3 sources : (a) les 30 premiers articles de data/udhr/articles.jsonl avec iso3 == "fra" ; (b) un extrait de data/corpus_fr.txt (40 000 caractères) ; (c) un extrait de data/corpus_fr_litterature.txt (40 000 caractères). Découpe en mots (regex Unicode avec accents), minuscule, sans ponctuation.
3. Pour chaque mot présent dans l'artefact : atome dominant = argmax du vecteur 14. Observable si le mot déclenche au moins un dhātu dans FRANCAIS (de tools/dhatu_v14.py). Succès si MAPPING[atome dominant] est dans ces dhātu.
4. Statistique : taux = succès / observables, par texte et réunis. Couverture = mots observables / mots de contenu (définis comme les mots non-stopwords ; donne la liste de stopwords utilisée).
5. TROIS contrôles négatifs, chacun 10 000 tirages, graine 20261203, p = (1 + #{nul ≥ observé}) / (1 + tirages) :
   a. table permutée (réaffecter les 14 atomes aux 7 dhātu en conservant les tailles de groupes) ;
   b. atomes mélangés entre mots (rompt mot ↔ atome, garde les marges) ;
   c. listes de dhātu mélangées entre elles (même taille par dhātu, rompt mot ↔ dhātu) — le contrôle propre à ce test.
6. Contrôle de cohérence : rejoue le même protocole avec un atome CONSTANT (le plus fréquent) et dis le taux — il doit être proche du nul des marges.
7. Vérifie la reproductibilité : deux exécutions identiques donnent le même taux.

LIVRABLES (exactement) :
- tools/dhatu_v14_fr.py — réutilise par import MAPPING, DHATUS, FRANCAIS, permuter, melanger_atomes, normaliser de tools/dhatu_v14.py (ne le modifie pas) ; CLI : python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json ; un --autotest qui vérifie le banc sur un signal synthétique et sur du bruit (le contrôle positif doit sortir significatif, le bruit non).
- reports/pont-dhatu-v14-fr.json — tous les chiffres : par texte, réunis, couverture, les trois nuls, les p, les paramètres, la graine, les sha256 des entrées.
- reports/rapport-pont-dhatu-v14-fr.md — fiche en français, 60-100 lignes, structure : verdict en tête (chiffre + p), § 1 dispositif, § 2 résultats (tableau par texte), § 3 les trois contrôles négatifs, § 4 ce qui pourrait le rendre faux (dont : l'artefact est une projection apprise et non un lexique ; les listes FR sont petites ; le français et l'anglais partagent des racines ; la cible V14 française est elle-même une prédiction — un pont mesuré sur une prédiction hérite de son bruit), § 5 limites (ce qui n'est pas testé), § 6 suite.

CONDITION D'ARRÊT : 90 minutes, ou dès que la mesure et les trois nuls sont écrits et reproductibles. Si un texte échoue (fichier absent), nomme-le et continue avec les autres.

RAPPORT FINAL (10 lignes, en français, pas de logs) : 1 fait (le chiffre et le verdict) ; 2 fichiers ; 3 mesure (la commande exacte et le résultat) ; 4 contrôle négatif (les trois nuls et leurs p) ; 5 ce qui pourrait le rendre faux ; 6 limites ; 7 prochaine action ; 8 diff d'état (la ligne exacte à mettre dans en-cours) ; 9 commit (« aucun ») ; 10 blocage (nommé ou « aucun »).
Your parent agent id is "633dfc38-d48d-4cdb-8719-4d05b1441f30". Before you finish, send your result to that agent with send_message({ agent_id: "633dfc38-d48d-4cdb-8719-4d05b1441f30", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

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

⏵ Je commence par lire le rapport existant, les outils et l'artefact V14 français.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/ | head -50 && echo \"---\" && ls -la data/ | head -40 && echo \"---\" && ls -la tools/ | grep -i -E \"dhatu|lexique|rsn\" ", "description": "List reports, data and relevant tools"}`

  ```
total 41048
drwxr-xr-x. 1 stephane stephane  111640  1 déc 16:19 .
drwxr-xr-x. 1 stephane stephane     786  3 déc 08:33 ..
drwxr-xr-x. 1 stephane stephane     102 24 oct 15:52 07
-rw-r--r--. 1 stephane stephane    4447 28 oct 09:17 07-mesures-couche-commune.md
-rw-r--r--. 1 stephane stephane     629 18 nov 09:34 a2.6-bande-experts.json
-rw-r--r--. 1 stephane stephane     907 29 oct 16:25 a26-bilan.json
-rw-r--r--. 1 stephane stephane    1163  1 nov 20:40 a26-lot-disque.json
-rw-r--r--. 1 stephane stephane    2766 25 nov 00:05 a6.2-residence.json
-rw-r--r--. 1 stephane stephane    1121 30 oct 08:57 a80-audit-final.json
-rw-r--r--. 1 stephane stephane     560 30 oct 00:04 a80-indice-qualifie.json
-rw-r--r--. 1 stephane stephane     672 29 oct 23:42 a80-melange-qualifie.json
-rw-r--r--. 1 stephane stephane     430 30 oct 08:57 a80-pannes-ppl.json
-rw-r--r--. 1 stephane stephane     630 29 oct 17:07 a80-porte-adaptateur.json
-rw-r--r--. 1 stephane stephane     521 29 oct 16:40 a80-porte-budget.json
-rw-r--r--. 1 stephane stephane     625 29 oct 22:07 a80-porte-bus.json
-rw-r--r--. 1 stephane stephane     654 29 oct 22:19 a80-porte-bus-socket.json
-rw-r--r--. 1 stephane stephane     677
… [6209 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 — la table 14 → 7, mot par mot (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-11-29** : la table a priori des **14 atomes V14** vers les
4: > **7 dhātu** de Panini-FS tient **mot par mot** sur **3 textes anglais sur 4** — Mandarin
5: > **0,447** (nul 0,143, **p 0,0003**), *corpus_en* **0,313** (nul 0,136, **p 0,0127**),
6: > *wikitext2* **0,522** (nul 0,130, **p 0,0003**), réunis **583 observables, 0,403** contre
7: > **0,143** (**p 0,0008**). Le contrôle du **mélange des atomes** effondre le taux
8: > (**p 0,0001**) : c'est bien la liaison mot ↔ atome qui porte, pas la fréquence. La table
9: > **gelée dans un fichier** (sha256 `737a72d6…`) reproduit ces taux à l'identique, et le pont
10: > **tient sur 7 textes OCR anglais** : réunis **1 552 observables, 0,511 contre 0,150**
11: > (**p 0,0005**), cosinus **0,9018** (**p 0,0245**).
12: > **Verdict** : ✅ **le pont existe** entre les deux vocabulaires — c'est une **projection
13: > lexicale**, pas une dérivation ; le vecteur global à 7 dimensions, lui, n'est **pas** prouvé
14: > (cosinus 
… [10023 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des outils dhātu, lexique V14 et de la liste des atomes.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).
3: 
4: POURQUOI. Drave sait signer un texte en atomes V14 (le décomposeur de Panini) et, séparément,
5: compter les 7 opérateurs informationnels de Panini-FS (COMM, ITER, TRANS, DECIDE, LOCATE, GROUP,
6: SEQ) sur des listes de mots. Les deux vocabulaires prétendent décrire la même matière —
7: l'information d'un texte — sans qu'aucun pont n'ait été mesuré. Ce script mesure le pont :
8: chaque atome V14 est affecté A PRIORI à un dhātu (une table déclarée, 14 → 7), puis on vérifie
9: mot par mot si le dhātu prédit par l'atome est bien celui que le mot déclenche dans les listes.
10: 
11: LE DISPOSITIF. Pour chaque mot de contenu du texte :
12:   - le décomposeur donne son atome dominant et sa confiance (source « lexicon » seulement —
13:     un atome deviné par le repli morphologique n'est pas une certitude) ;
14:   - les listes de dhātu donnent l'ensemble des dhātu que ce mot déclenche ;
15:   - le mot est un SUCCÈS si le dhātu prédit par la table appartient à cet
… [19896 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.
3: 
4: POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
5: dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
6: n'est pas un instrument : c'est un fichier. Ce module le range :
7: 
8:   FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
9:           (format, version, sha256 du npz, provenance, évaluation).
10:   REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
11:   CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.
12: 
13: SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.
14: 
15: USAGE.
16:   python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
17:   python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
18:   python3 tools/lexique_v14.py --autotest
19: """
20: from __future__ import ann
… [5709 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'artefact, de la méta et des sources de textes français.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la reports/lexique-v14-30k.* && echo \"=== META ===\" && cat reports/lexique-v14-30k.meta.json && echo && echo \"=== VERIF ===\" && python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json; echo \"exit=$?\"", "de … [63 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane    559 28 nov 13:07 reports/lexique-v14-30k.meta.json
-rw-r--r--. 1 stephane stephane 856713 28 nov 13:07 reports/lexique-v14-30k.npz
=== META ===
{
 "format": "LEXVIE",
 "version": 0,
 "type": "lexique-v14",
 "npz": "lexique-v14-30k.npz",
 "sha256": "aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae",
 "mots": 22999,
 "atomes": 14,
 "quant": "float16",
 "provenance": "OpenSubtitles en-fr.tmx.gz → projections parallèles (N6.3a)",
 "ybar": [
  0.434549,
  0.025151,
  0.049861,
  0.003572,
  0.143049,
  0.055143,
  0.030144,
  0.018588,
  0.07613,
  0.082609,
  0.026937,
  0.037624,
  0.0002,
  0.002544
 ],
 "evaluation": {
  "note": "voir reports/rapport-lexique-consolide.md"
 }
}
=== VERIF ===
VALIDE
exit=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== UDHR ===\" && ls -la data/udhr/ | head -20 && echo \"=== first lines ===\" && head -c 1200 data/udhr/articles.jsonl && echo && echo \"=== fra count ===\" && python3 -c \"\nimport json\nn=0; fra=0\nfor line in open('data/ud … [448 caractères tronqués]`

  ```
=== UDHR ===
total 19588
drwxr-xr-x. 1 stephane stephane     502 25 oct 00:01 .
drwxr-xr-x. 1 stephane stephane    2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane 7661342 17 oct 23:14 articles.jsonl
-rw-r--r--. 1 stephane stephane 6481755 17 oct 23:14 articles_propres.jsonl
-rw-r--r--. 1 stephane stephane    8286 17 oct 23:49 _eng.txt
drwxr-xr-x. 1 stephane stephane    1206 27 oct 22:33 familles
-rw-r--r--. 1 stephane stephane    9734 17 oct 23:49 _fra.txt
-rw-r--r--. 1 stephane stephane   90808 18 oct 10:30 genealogie.json
-rw-r--r--. 1 stephane stephane  126982 17 oct 23:14 langues.jsonl
-rw-r--r--. 1 stephane stephane   57191 17 oct 23:14 meta.json
-rw-r--r--. 1 stephane stephane   70498 18 oct 01:19 udhr_10_train.txt
-rw-r--r--. 1 stephane stephane   29232 18 oct 01:19 udhr_10_val.txt
-rw-r--r--. 1 stephane stephane    6834 18 oct 01:31 udhr_1_train.txt
-rw-r--r--. 1 stephane stephane    2239 18 oct 01:31 udhr_1_val.txt
-rw-r--r--. 1 stephane stephane  459299 18 oct 01:19 udhr_50_train.txt
-rw-r--r--. 1 stephane stephane  180892 18 oct 01:19 udhr_50_val.txt
-rw-r--r--. 1 stephane stephane    8818 18 oct 00:20 udhr_fra_train.txt
-rw-r--r--. 1 stephane stephane    5490 18 oc
… [2482 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des stopwords français existants et examen des clés de l'artefact.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"stopword\\|STOPWORD\\|mots_vides\\|MOTS_VIDES\" --include=*.py --include=*.json --include=*.md tools/ reports/ 2>/dev/null | head -40", "description": "Find existing French stopword lists"}`

  ```
tools/lecteur_controleur.py:43:STOPWORDS = {
tools/lecteur_controleur.py:60:    return [j for j in RE_JETON.findall(texte.lower()) if j not in STOPWORDS and len(j) > 1]
tools/atomes_prediction.py:67:MOTS_VIDES = set(
tools/atomes_prediction.py:185:        stop = sum(1 for m in mots if m.lower() in MOTS_VIDES) / len(mots)
tools/atomes_prediction.py:200:        return {"n_jetons": 0, "stopwords": 0.0, "balises": 0.0, "lettres": 0.0,
tools/atomes_prediction.py:202:    stop = sum(1 for x in jetons if re.sub(r"\W", "", x.lower()) in MOTS_VIDES) / n
tools/atomes_prediction.py:208:        "stopwords": round(stop, 4),
tools/banc_rag_contenu.py:383:            "tokenisation": "élisions coupées + stopwords de question",
reports/atomes-prediction-mesures.json:47:    "stopwords": 0.0592,
reports/atomes-prediction-mesures.json:136:    "stopwords": 0.5012,
reports/atomes-prediction-mesures.json:226:    "stopwords": 0.4981,
reports/atomes-prediction-mesures.json:315:    "stopwords": 0.4614,
reports/atomes-prediction-mesures.json:405:    "stopwords": 0.4899,
reports/atomes-prediction-mesures.json:494:    "stopwords": 0.3188,
reports/atomes-prediction-mesures.json:583:    "stopwords": 0.1137,
repor
… [1708 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nimport pathlib\nlex = charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\nprint('mots', len(lex))\nech = list(lex.ite … [655 caractères tronqués]`

  ```
mots 22999
"'club" 14 [('∃', 0.26220703125), ('⊕', 0.045166015625), ('⊙', 0.03863525390625)]
"'directeur'" 14 [('≍', -0.0001939535140991211), ('≡', -0.002536773681640625), ('↗', -0.0035457611083984375)]
"'elegant" 14 [('∼', 0.021697998046875), ('⊗', 0.017333984375), ('⊞', 0.0168914794921875)]
"'femme'" 14 [('∆', 0.1287841796875), ('◇', 0.056427001953125), ('№', 0.05242919921875)]
"'feuilles" 14 [('⊗', 0.0443115234375), ('∃', 0.04351806640625), ('◇', 0.03045654296875)]
avec accents 6083 ["'forêt", "'sculpté", "-j'espère", '-lumière', '-peut-être', "-t'étais", '-ça', 'abandonné', 'abandonnée', 'abandonnées', 'abandonnés', 'abcès', 'abordée', 'abrité', 'abritée', 'abrège', 'absenté', 'absorbée', 'absurdités', 'abélard']
avec apostrophe ["'club", "'directeur'", "'elegant", "'femme'", "'feuilles", "'forêt", "'groupe'", "'je", "'l'anneau", "'le"]
avec tiret ['-ah', '-alors', '-au', '-bas', '-bon', "-c'est", '-de', '-dites-moi', '-elles', '-et']
majuscule []
argmax Counter({'∃': 7418, '⊗': 4338, '⊞': 2254, '⧖': 1967, '⊙': 1417, '∼': 1368, '◇': 961, 'λ': 866, '№': 839, '∆': 768, '⊕': 654, '≍': 78, '↗': 65, '≡': 6})
vecteurs vides 0
  ```

### 🤖 Assistant

⏵ Examen des listes de stopwords existantes et test de couverture réel.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '35,70p' tools/lecteur_controleur.py && echo \"=== atomes_prediction ===\" && sed -n '60,95p' tools/atomes_prediction.py", "description": "Read existing stopword definitions"}`

  ```
import sys
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import graphe_document  # noqa: E402  (le manifeste de R0.1)

# Les mots outils ne portent pas la question. Les retirer n'est pas de la linguistique,
# c'est ce qui empêche « quelle est la taille de l'en-tête » de scorer sur « est/la/de ».
STOPWORDS = {
    "le", "la", "les", "de", "des", "du", "un", "une", "et", "en", "a", "au", "aux", "que",
    "qui", "quoi", "dont", "ou", "où", "pour", "par", "sur", "dans", "avec", "est", "sont",
    "ce", "cet", "cette", "ces", "il", "elle", "ils", "elles", "on", "se", "sa", "son",
    "ses", "leur", "leurs", "ne", "pas", "plus", "moins", "comme", "mais", "si", "tout",
    "tous", "toute", "toutes", "quel", "quelle", "quels", "quelles", "combien", "quand",
    "comment", "pourquoi", "the", "of", "and", "to", "is", "are", "what", "how", "many",
}

RE_JETON = re.compile(r"[0-9a-zà-öø-ÿ]+")
RE_PHRASE = re.compile(r"(?<=[.!?…])\s+(?=[0-9A-ZÀÂÄÉÈÊËÎÏÔÖÙÛÜÇ«\"(])")
RE_VALEUR = re.compile(r"\b\d[\d\s.,]*\s?(octets?|ko|mo|go|%|ms|s|×|pts?)?\b", re.I)
RE_DATE = re.compile(r"\b(\d{1,2}\s+(janvier|février|mars|avril|mai|juin|juillet|août|septembre
… [2087 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json, re, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nlex = charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\nfor w in [\"femme\",\"club\",\"directeur\",\"être\",\" … [720 caractères tronqués]`

  ```
'femme' True
'club' True
'directeur' True
'être' False
'etre' True
'été' True
'apres' True
'après' True
'tout' False
"d'abord" True
'abord' True
"l'anneau" True
'anneau' False
"j'espère" True
'espère' False
tokens 6617 uniq 1543
hits 1981 uniq hits 809 types couverts 0.524303305249514
top hits [('modèle', 43), ('cerveau', 28), ('poids', 28), ('moteur', 20), ('porte', 17), ('ordre', 15), ('plan', 15), ('attention', 14), ('biologie', 13), ('événements', 13), ('donne', 13), ('contre', 13), ('couches', 12), ('coût', 12), ('mesure', 12), ('référence', 12), ('fichier', 12), ('couche', 12), ('appris', 12), ('coûte', 12)]
top miss [('la', 258), ('le', 248), ('de', 234), ('est', 202), ('et', 191), ('un', 146), ('les', 129), ('pas', 120), ('à', 111), ('l', 94), ('d', 84), ('ce', 81), ('que', 75), ('une', 74), ('qui', 67), ('par', 66), ('des', 62), ('du', 58), ('c', 58), ('ne', 57)]
  ```

### 🤖 Assistant

⏵ Lecture du rapport du lexique consolidé et examen des articles UDHR français.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -i \"lexique\" && echo \"=== rapport ===\" && wc -l reports/rapport-lexique-consolide.md && sed -n '1,70p' reports/rapport-lexique-consolide.md", "description": "Read consolidated lexicon report"}`

  ```
lexique-folds.json
lexique-transfert.json
lexique-v14-30k.meta.json
lexique-v14-30k.npz
pensee-lexique-elargi.json
pensee-lexique-verbal.json
rapport-lexique-consolide.md
rapport-lexique-de.md
rapport-pensee-lexique-elargi.md
rapport-pensee-lexique-verbal.md
v14-lexique-fr.json
=== rapport ===
140 reports/rapport-lexique-consolide.md
# Le lexique V14 français consolidé — artefact, jeu caché, 5 folds, transfert

> **Ligne de roadmap** : **N6.3a** (les trois mondes) · **Date** : 2026-11-28
> **Verdict** : ✅ **le lexique est devenu un instrument.** Il a maintenant un **artefact** versionné
> et refusable (22 999 mots, **0,86 Mo**, float16, sha256, Ȳ), un **jeu de données caché** (30 000
> paires + cibles + mots, empreinté), une évaluation **5 folds** honnête (centroïde corr. **0,342** ;
> ridge λ=1 : corr. **0,340**, MRR **0,0141** — **84×** le hasard), un **transfert hors domaine**
> mesuré (Verne : corr. **0,220** contre **0,067** pour la constante, couverture **68 %**), et un
> **contrôle de quantification** exact (float16 = float32 au bit de la métrique près). ⚠️ **Une fuite
> a été trouvée et corrigée** : le JSON sauvegardé par `v14_francais.py` est le centroïde **plein**
> (le b
… [3373 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, sys\nsys.path.insert(0,'.')\nfrom tools.dhatu_v14 import DHATUS, FRANCAIS\nfor d in DHATUS:\n    print(d, len(FRANCAIS[d]), sorted(FRANCAIS[d]))\nprint('union', len(set().union(*FRANCAIS.values())))\nf … [780 caractères tronqués]`

  ```
COMM 22 ['appelle', 'auteur', 'communication', 'communiquer', 'dire', 'disons', 'dit', 'langage', 'langue', 'lecteur', 'livre', 'message', 'mot', 'mots', 'nom', 'parole', 'phrase', 'sens', 'signifie', 'texte', 'écrire', 'écrit']
ITER 17 ['autre', 'autres', 'chaque', 'compte', 'encore', 'fois', 'même', 'nombre', 'plusieurs', 'répéter', 'somme', 'souvent', 'total', 'toujours', 'tous', 'tout', 'toute']
TRANS 17 ['action', 'agir', 'changer', 'construire', 'convertir', 'créer', 'devenir', 'devient', 'faire', 'fait', 'fonctionner', 'former', 'opération', 'produire', 'traduire', 'transformer', 'travail']
DECIDE 18 ['besoin', 'choisir', 'choix', 'condition', 'critère', 'devrait', 'doit', 'décider', 'décision', 'falloir', 'nécessaire', 'ou', 'peut', 'possible', 'règle', 'seuil', 'si', 'soit']
LOCATE 22 ['après', 'avant', 'contexte', 'dans', 'dedans', 'dehors', 'dessous', 'dessus', 'droite', 'entre', 'gauche', 'ici', 'loin', 'là', 'où', 'place', 'position', 'près', 'situer', 'sous', 'sur', 'travers']
GROUP 18 ['appartenir', 'catégorie', 'classe', 'collection', 'contenir', 'ensemble', 'famille', 'groupe', 'inclure', 'liste', 'membre', 'ordre', 'partie', 'sorte', 'structure', 'système', 'tout'
… [958 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison de deux tokenisations (apostrophes internes ou non) sur la couverture réelle.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, pathlib, unicodedata\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import normaliser, FRANCAIS, DHATUS\nlex = charger(pathlib.Path('reports/lexique-v14-30k.met … [1718 caractères tronqués]`

  ```
cles sales (normaliser change) 3995 ex ["'club", "'directeur'", "'elegant", "'femme'", "'feuilles", "'forêt", "'groupe'", "'je"]
== data/corpus_fr.txt 40000
apostrophes gardees: tokens 6230 contenu 3581 lex 1901 (0.531) obs 138 (0.0385) types obs 45
  top obs [('structure', 12), ('fois', 10), ('avant', 10), ('règle', 8), ('puis', 7), ('écrit', 6), ('ici', 6), ('partie', 5), ('ordre', 5), ('nombre', 5), ('temps', 4), ('compte', 4)]
  obs non uniques ['après', 'avant', 'ordre']
apostrophes coupees: tokens 6617 contenu 3484 lex 1981 (0.569) obs 158 (0.0454) types obs 46
  top obs [('ordre', 15), ('structure', 12), ('avant', 11), ('fois', 10), ('règle', 8), ('puis', 7), ('écrit', 6), ('ici', 6), ('partie', 5), ('nombre', 5), ('temps', 4), ('compte', 4)]
  obs non uniques ['après', 'avant', 'ordre']
== data/corpus_fr_litterature.txt 40000
apostrophes gardees: tokens 6591 contenu 4054 lex 2293 (0.566) obs 134 (0.0331) types obs 41
  top obs [('mots', 13), ('ici', 13), ('fois', 11), ('temps', 10), ('puis', 10), ('après', 9), ('près', 9), ('enfin', 6), ('avant', 4), ('sorte', 4), ('fin', 3), ('livre', 3)]
  obs non uniques ['après', 'avant']
apostrophes coupees: tokens 7113 contenu 3989 le
… [266 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Prototype rapide pour estimer le taux observé avant d'écrire l'outil.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex = charger(pathlib.Path('reports/lexique-v14-30k.m … [1730 caractères tronqués]`

  ```
udhr articles 30 chars 9276
udhr_fra chars 9305 obs 25 succes 10 taux 0.4
  atomes [('⊗', 6), ('№', 5), ('⊙', 4), ('⊞', 4), ('∃', 3), ('⧖', 2), ('∼', 1)]
corpus_fr chars 40000 obs 158 succes 74 taux 0.4684
  atomes [('∃', 50), ('⧖', 23), ('№', 22), ('⊗', 21), ('⊞', 19), ('⊙', 10), ('◇', 8), ('λ', 2), ('∆', 2), ('∼', 1)]
corpus_fr_litterature chars 40000 obs 136 succes 65 taux 0.4779
  atomes [('∃', 43), ('⊗', 29), ('⧖', 29), ('⊙', 20), ('∼', 8), ('λ', 3), ('⊞', 2), ('№', 2)]
POOL 319 149 0.4671
  ```

### 🤖 Assistant

⏵ Prototype des trois nuls pour vérifier que le signal dépasse les marges.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, permuter, melanger_atomes, normaliser\nlex = charger … [3112 caractères tronqués]`

  ```
udhr 25 10 0.4
corpus_fr 158 74 0.4684
lit 136 65 0.4779
pool 319 149 0.4671
null table 0.1557 p 0.0011998800119988001
null atomes 0.1855 p 9.999000099990002e-05
null listes echangees 0.1633 p 0.0015998400159984002
constante ∃ taux 0.2288
cibles [('SEQ', 105), ('LOCATE', 73), ('GROUP', 53), ('COMM', 48), ('ITER', 42), ('DECIDE', 25), ('TRANS', 20)] max part 0.3292
[stderr]

real	0m11,046s
user	0m10,047s
sys	0m0,116s
  ```

### 🤖 Assistant

⏵ Prototype complet : p par texte, variantes du contrôle des listes, types et par-dhātu.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser, permuter, melanger_atomes\nlex = charger … [4773 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 74, in <module>
  File "<stdin>", line 74, in <genexpr>
ValueError: not enough values to unpack (expected 3, got 2)

real	0m0,942s
user	0m0,867s
sys	0m0,075s
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Correction du prototype (types) et relance.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser, permuter\nlex = charger(pathlib.Path('re … [4605 caractères tronqués]`

  ```
udhr_fra: tok 1593 contenu 811 lex 581 obs 25 types 14 taux 0.4000 | nA 0.1892 pA 0.0864 | nB 0.1829 pB 0.0072 | nC 0.1826 pC 0.0047 | nC' 0.1595 pC' 0.0549 | types 0.3571 pT 0.1124 | const ⊗ 0.3200
corpus_fr: tok 6617 contenu 3415 lex 1981 obs 158 types 46 taux 0.4684 | nA 0.1718 pA 0.0017 | nB 0.1815 pB 0.0001 | nC 0.1813 pC 0.0001 | nC' 0.1694 pC' 0.0016 | types 0.3913 pT 0.0008 | const ∃ 0.1835
corpus_fr_litterature: tok 7113 contenu 3982 lex 2442 obs 136 types 43 taux 0.4779 | nA 0.1321 pA 0.0024 | nB 0.2183 pB 0.0001 | nC 0.2180 pC 0.0001 | nC' 0.1577 pC' 0.0054 | types 0.4186 pT 0.0002 | const ∃ 0.3162
POOL: obs 319 succes 149 taux 0.4671 | nA 0.1563 pA 0.0002
const ∃ LOCATE 0.22884012539184953
par dhatu predit {'GROUP': (20, 35, 0.571), 'COMM': (18, 34, 0.529), 'LOCATE': (59, 96, 0.615), 'ITER': (9, 29, 0.31), 'SEQ': (24, 54, 0.444), 'TRANS': (11, 56, 0.196), 'DECIDE': (8, 15, 0.533)}
cibles Counter({'SEQ': 105, 'LOCATE': 73, 'GROUP': 53, 'COMM': 48, 'ITER': 42, 'DECIDE': 25, 'TRANS': 20}) {'TRANS': 0.063, 'COMM': 0.15, 'LOCATE': 0.229, 'SEQ': 0.329, 'GROUP': 0.166, 'DECIDE': 0.078, 'ITER': 0.132}
[stderr]

real	0m5,277s
user	0m5,195s
sys	0m0,082s
  ```

### 🤖 Assistant

⏵ Sensibilités : cognats anglais, mots multi-dhātu, niveau type.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, LEXIQUE, normaliser\nlex = charger(pathlib.Path('reports/lexique- … [2143 caractères tronqués]`

  ```
pool (149, 319, 0.4671)
cognats (mot dans listes EN) (4, 24, 0.1667) types ['action', 'phrase', 'place', 'position', 'possible', 'structure', 'type']
non-cognats (145, 295, 0.4915) types ['agir', 'appelle', 'après', 'auteur', 'avant', 'besoin', 'changer', 'choisir', 'choix', 'classe', 'commencer', 'compte', 'construire', 'depuis', 'dessous', 'dessus', 'devenir', 'décision', 'enfin', 'ensuite', 'famille', 'fin', 'fois', 'gauche', 'ici', 'langue', 'liste', 'livre', 'loin', 'membre', 'mot', 'mots', 'nom', 'nombre', 'ordre', 'parole', 'partie', 'pendant', 'près', 'puis', 'règle', 'répéter', 'sens', 'somme', 'sorte', 'souvent', 'suivre', 'temps', 'texte', 'travail', 'travers', 'écrire', 'écrit']
multi (47, 47, 1.0) ['après', 'avant', 'ordre']
uni (102, 272, 0.375)
types pool 23 60 0.3833
types non-cognats 20 53 0.3774
  ```

### 🤖 Assistant

⏵ Test de la variante « tous les jetons » (protocole littéral, étape 3 sans filtre stopwords).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex = charger(pathlib.Path('reports/lexique-v14-30k.m … [1669 caractères tronqués]`

  ```
udhr tous jetons 1593 contenu 817 obs 25 succes 10 taux 0.4
  obs stopwords 0 []
corpus_fr tous jetons 6617 contenu 3442 obs 158 succes 74 taux 0.4684
  obs stopwords 0 []
lit tous jetons 7113 contenu 4044 obs 136 succes 65 taux 0.4779
  obs stopwords 0 []
POOL tous jetons 319 149 0.4671
  ```

### 🤖 Assistant

⏵ Vérification des stopwords dans l'artefact (la distinction est-elle nulle ?).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import FRANCAIS, DHATUS\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\nSTOP=set(\"\"\"le la … [776 caractères tronqués]`

  ```
stopwords dans artefact: ['combien', 'quel', 'quelle', 'quelles', 'quels']
stopwords observables: []
mots listes FR 128 dans artefact 93
absents ['autre', 'autres', 'catégorie', 'chaque', 'contexte', 'convertir', 'critère', 'dans', 'dire', 'dit', 'doit', 'encore', 'entre', 'faire', 'fait', 'fonctionner', 'inclure', 'lecteur', 'là', 'même', 'ou', 'où', 'peut', 'plusieurs', 'quand', 'seuil', 'si', 'situer', 'soit', 'sous', 'sur', 'toujours', 'tous', 'tout', 'toute']
  ```

### 🤖 Assistant

⏵ Vérification des imports de rsn_atomes (coût du pont) avant d'écrire l'outil.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,45p' tools/rsn_atomes.py && echo \"=== grep import ===\" && grep -n \"^import\\|^from\" tools/rsn_atomes.py", "description": "Inspect rsn_atomes imports and overhead"}`

  ```
#!/usr/bin/env python3
"""rsn_atomes.py — le corps RSN à deux identités : le sac exact et l'ordre exact.

POURQUOI. La confrontation du natif et de Nipada a montré que les deux « sens » déclarés
manquent chacun la moitié de l'objet : la signature V14 est un **sac** (0,000 sur l'ordre),
et `z` ne sépare pas l'ordre du contenu. Ce banc construit le corps qui les réunit, et il
le teste :

  - **le sac** : les comptes d'atomes (entiers) → le **produit de premiers**
    `∏ p_a^{compte_a}` — exact, unique (théorème fondamental de l'arithmétique) ;
  - **l'ordre** : un atome (ou `·` pour un mot fonction) par token → le **hash** du corps —
    exact, et sensible à l'ordre ;
  - **l'annotation** : les degrés (14 flottants), la confiance, l'inconnu, la langue, la
    généalogie — **hors du hash** : c'est le chemin, pas l'invariant.

LES TESTS (contrôles négatifs compris).
  1. même texte **mélangé** : le produit est **identique** (le sac), le hash est
     **différent** (l'ordre), l'annotation est **identique** (les degrés sont un sac) ;
  2. **texte différent** : produit et hash différents ;
  3. **non-sens** (caractères mélangés) : taux d'`inconnu` élevé, produit vide ;
  4. **annotation h
… [874 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport time; t=time.time()\nimport sys; sys.path.insert(0,'.')\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, permuter, melanger_atomes, normaliser\nfrom tools.lexique_v14 import charger\nprint('imports ok', r … [151 caractères tronqués]`

  ```
imports ok 0.12 s
 M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/17ad3e92-53c8-42c1-a25b-38135a12adb7/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/rapport.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/memoire_travail.py
 m tools/structures
?? journal/sessions/556cdd10-8f6d-4462-acaf-636864046e67/
?? journal/sessions/56e3daab-7c1d-4a2e-81a7-65f59bdc194d/
?? journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/
?? reports/sonde-atomes-3b.json
?? tools/r21_gist.py
?? tools/sonde_atomes_qwen.py
f79662a9e N6.2c — le seuil Ł3 de rsn_atomes passe de 0,05 (valeur d'avant la mesure) à 0,01 (calibré) ; JSON régénéré, identités inchangées
  ```

### 🤖 Assistant

⏵ Correction d'un bug de contrôle (indexation atome vs dhātu) et recalcul des nuls.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser, permuter\nfrom tools.rsn_atomes import ATOMES … [2428 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 32, in <module>
KeyError: '∼'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Inspection de la structure d'ATOMES dans rsn_atomes puis recalcul.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.rsn_atomes import ATOMES, PREMIER\nprint(type(ATOMES), len(ATOMES)); print(ATOMES[:4]); print(PREMIER)\nfrom tools.lexique_v14 import ATOMES as A2; print(A2==[a for a,_ in … [58 caractères tronqués]`

  ```
<class 'list'> 14
[('∃', 2), ('∆', 3), ('∼', 5), ('↗', 7)]
{'∃': 2, '∆': 3, '∼': 5, '↗': 7, '⊙': 11, '⧖': 13, '◇': 17, '№': 19, '⊕': 23, '⊗': 29, 'λ': 31, '⊞': 37, '≍': 41, '≡': 43}
True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser, permuter\nfrom tools.rsn_atomes import ATOMES … [2506 caractères tronqués]`

  ```
udhr obs 25 taux 0.4 nulA 0.1881 pA 0.0838 min/max 0.0 0.68
corpus_fr obs 158 taux 0.4684 nulA 0.171 pA 0.0026 min/max 0.0 0.538
lit obs 136 taux 0.4779 nulA 0.132 pA 0.0037 min/max 0.0 0.5662
POOL obs 319 taux 0.4671 nulA 0.1557 pA 0.0011998800119988001 min/max 0.0 0.5235
  ```

### 🤖 Assistant

⏵ Quantification des clés non normalisables de l'artefact (limite à déclarer).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, pathlib, unicodedata\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger\nfrom tools.dhatu_v14 import normaliser\nlex=charger(pathlib.Path('reports/lexique-v14-30k.meta.json'))\ncles=set(lex) … [433 caractères tronqués]`

  ```
cles 22999 sales 3995 0.174
formes seulement sales 3838 ['abandonnele', 'accepteraitil', 'acceptezvous', 'accordelui', 'accordezmoi', 'achetezvous', 'adressezvous', 'agrochem', 'ah', 'aidele', 'aidemoi', 'aidezla', 'aidezmoi', 'aideznous', 'aije', 'aimeraistu', 'aimeriezvous', 'aimestu', 'aimezvous', 'airwk']
NFC change cles 0
  ```

### 🤖 Assistant

⏵ Test de sensibilité : clés de l'artefact normalisées et fusionnées.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex=charger(pathlib.Path('reports/lexique-v14 … [1893 caractères tronqués]`

  ```
formes normalisees 22842
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 33, in <module>
  File "<stdin>", line 33, in <genexpr>
ValueError: not enough values to unpack (expected 3, got 2)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex=charger(pathlib.Path('reports/lexique-v14 … [1845 caractères tronqués]`

  ```
formes normalisees 22842
udhr obs 66 succes 10 taux 0.1515 couv 0.0814
corpus_fr obs 220 succes 74 taux 0.3364 couv 0.0644
lit obs 334 succes 65 taux 0.1946 couv 0.0839
POOL 620 149 0.2403
  ```

### 🤖 Assistant

⏵ Enquête : pourquoi les formes récupérées par normalisation échouent-elles toutes ?

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex=charger(pathlib.Path('reports/lexique-v14 … [1843 caractères tronqués]`

  ```
== udhr extra observables 41
  atomes [('≍', 26), ('⊙', 8), ('∃', 4), ('∆', 3)]
  ex [('peut', '⊙', ['DECIDE'], ['peut-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('tout', '∃', ['GROUP', 'ITER'], ['tout-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('peut', '⊙', ['DECIDE'], ['peut-']), ('où', '∆', ['LOCATE'], ["où'", 'où-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-'])]
  succes 0
== corpus_fr extra observables 62
  atomes [('∆', 14), ('∃', 13), ('⊞', 13), ('≍', 10), ('№', 7), ('⊙', 5)]
  ex [('si', '№', ['DECIDE'], ['si-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('si', '№', ['DECIDE'], ['si-']), ('tout', '∃', ['GROUP', 'ITER'], ['tout-']), ('où', '∆', ['LOCATE'], ["où'", 'où-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('si', '№', ['DECIDE'], ['si-']), ('si', '№', ['DECIDE'], ['si-']), ('ou', '≍', ['DECIDE'], ["ou'", 'ou-']), ('si', '№', ['DECIDE'], ['si-']
… [975 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Variante clés normalisées en population « mots de contenu » uniquement.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser\nlex=charger(pathlib.Path('reports/lexique-v14 … [1908 caractères tronqués]`

  ```
udhr obs 33 succes 10 taux 0.303
corpus_fr obs 180 succes 74 taux 0.4111
lit obs 208 succes 65 taux 0.3125
POOL 421 149 0.3539
extra atoms [(('dit', '⊞'), 67), (('peut', '⊙'), 18), (('dire', '∃'), 17)]
  ```

### 🤖 Assistant

⏵ Calcul du p du variant « clés réparées » et inspection des clés sources.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, re, json, pathlib, random\nsys.path.insert(0,'.')\nfrom tools.lexique_v14 import charger, ATOMES\nfrom tools.dhatu_v14 import MAPPING, DHATUS, FRANCAIS, normaliser, permuter\nfrom tools.rsn_atomes impor … [2837 caractères tronqués]`

  ```
dit ['dit-'] atome ⊞
peut ['peut-'] atome ⊙
dire ['dire-'] atome ∃
ou ["ou'", 'ou-'] atome ≍
tout ['tout-'] atome ∃
où ["où'", 'où-'] atome ∆
si ['si-'] atome №
udhr obs 33 taux 0.303 nul 0.1943 p 0.2505
corpus_fr obs 180 taux 0.4111 nul 0.1697 p 0.003
lit obs 208 taux 0.3125 nul 0.1376 p 0.1043
POOL 421 149 0.3539 nul 0.1558 p 0.0174982501749825
  ```

### 🤖 Assistant

⏵ J'écris maintenant tools/dhatu_v14_fr.py (banc complet, autotest, CLI).

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "content": "#!/usr/bin/env python3\n\"\"\"dhatu_v14_fr.py — le pont dhātu × V14 mesuré sur le FRANÇAIS, sans décomposeur anglais.\n\nPOURQUOI. Le pont des vocabulaires ([`rapport-pont-dhatu-v14.md`]) a été mesuré  … [34095 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Nettoyage du code (union de dicts, code mort, méta du pool) avant le premier run.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"populations.items\\|if False else\\|identiques = all\\|r_pool, _\\|mesurer_cles_normalisees\\|le minimum devrait\\|le maximum devrait\" tools/dhatu_v14_fr.py", "description": "Locate lines to clean"}`

  ```
371:    for nom, obs in populations.items() | {"_pool": pool}.items():
412:def mesurer_cles_normalisees(lex: dict, textes: dict, n_perm: int, graine: int,
474:            "mots_contenu": mesurer_cles_normalisees(lex, textes, n_perm, graine, False),
475:            "tous_jetons": mesurer_cles_normalisees(lex, textes, n_perm, graine, True)["resultats"]["_pool"],
494:        echecs.append("p_valeur : le minimum devrait valoir 1")
496:        echecs.append("p_valeur : le maximum devrait valoir 1/(1+n)")
589:    r_pool, _ = mesurer_texte("", lex, n_perm=args.n_perm, graine=args.graine) if False else (
606:        identiques = all(r_pool.get(c.split("_")[0] + "_" + "_".join(c.split("_")[1:]))
607:                         if False else True for c in [])
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "offset": 355, "limit": 100}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py</path>
<type>file</type>
<content>
355:     """Rejoue le protocole avec un atome constant : le plus fréquent des observables réunies."""
356:     pool = [o for obs in populations.values() for o in obs]
357:     compte = Counter(a for _, a in pool)
358:     a0 = max(ATOMES, key=lambda a: compte[a])  # max garde le premier en cas d'égalité
359:     d0 = MAPPING[a0]
360:     cache: dict = {}
361:     out = {
362:         "atome": a0,
363:         "dhatu": d0,
364:         "choix": "atome dominant le plus fréquent des observables réunies",
365:         "frequence_atome_pool": compte[a0],
366:         "observables_pool": len(pool),
367:         "taux": {},
368:         "marge_dhatu": {},
369:         "coherent": {},
370:     }
371:     for nom, obs in populations.items() | {"_pool": pool}.items():
372:         n = len(obs)
373:         s = sum(1 for mot, _ in obs if d0 in dhatau_fr(mot, FRANCAIS, cache))
374:         marge = s / n if n else None
375:         out["taux"][nom] = round(s / n, 4) if n else None
376:         out["marge_dhatu"][nom] = round(marge, 4) if marge is not None else None
377:         out["co
… [3688 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "old_string": "    for nom, obs in populations.items() | {\"_pool\": pool}.items():\n        n = len(obs)\n        s = sum(1 for mot, _ in obs if d0 in dhatau_fr(mot, FRANCAIS, cache))\n        marge = s / n if n  … [794 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "def mesurer_cles_normalisees(lex2: dict, textes: dict, n_perm: int, graine: int,\n                             tous_jetons: bool = False, pool_seulement: bool = False) -> dict:\n    \"\"\"Rejoue la  … [2529 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "limit": 55, "offset": 435}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py</path>
<type>file</type>
<content>
435:             r["mots_population"] = len(population)
436:             r["couverture"] = round(len(obs) / len(population), 4) if population else None
437:             sorties[nom] = r
438:     r = mesurer(pool, n_perm=n_perm, graine=graine, controles=("table",))
439:     r["mots_population"] = population_totale
440:     r["couverture"] = round(len(pool) / population_totale, 4) if population_totale else None
441:     sorties["_pool"] = r
442:     return {"resultats": sorties}
443: 
444: 
445: def sensibilites(observables: list[tuple[str, str]], lex: dict, textes: dict,
446:                  n_perm: int, graine: int) -> dict:
447:     """Trois découpages du taux principal + la variante des clés réparées."""
448:     cache: dict = {}
449:     multi = [o for o in observables if len(dhatau_fr(o[0], FRANCAIS, cache)) > 1]
450:     sans_multi = [o for o in observables if len(dhatau_fr(o[0], FRANCAIS, cache)) == 1]
451:     en = set().union(*LEXIQUE.values())
452:     cognats = [o for o in observables if o[0] in en]
453:     sans_cognats = [o for o in observables if o[0] not in 
… [1803 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "    lex2 = lexique_normalise(lex)\n    out = {\n        \"sans_mots_multi\": {\n            \"note\": \"mots déclenchant 2 dhātu ou plus (après, avant, ordre) retirés\",\n            \"retires\": le … [2644 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "limit": 130, "offset": 490}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py</path>
<type>file</type>
<content>
490: # --------------------------------------------------------------------------- autotest
491: 
492: 
493: def autotest() -> int:
494:     echecs = []
495: 
496:     if set(MAPPING) != set(ATOMES):
497:         echecs.append("la table ne couvre pas les 14 atomes")
498:     if sorted(set(MAPPING.values())) != sorted(DHATUS):
499:         echecs.append("la table ne couvre pas les 7 dhātu")
500:     if abs(p_valeur(0.5, [0.1, 0.2, 0.3]) - 0.25) > 1e-12:
501:         echecs.append("p_valeur : mauvais compte")
502:     if p_valeur(0.05, [0.1, 0.2, 0.3]) != 1.0:
503:         echecs.append("p_valeur : le minimum devrait valoir 1")
504:     if abs(p_valeur(0.9, [0.1, 0.2, 0.3]) - 0.25) > 1e-12:
505:         echecs.append("p_valeur : le maximum devrait valoir 1/(1+n)")
506: 
507:     attendu = ["l", "homme", "d", "abord", "été"]
508:     if tokeniser("L’homme d'abord, ÉTÉ 2026 !") != attendu:
509:         echecs.append(f"tokeniser : {tokeniser('L’homme d\'abord, ÉTÉ 2026 !')} != {attendu}")
510: 
511:     # signal synthétique : chaque mot de la liste reçoit un atome dont le dhātu
… [5664 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "    if p_valeur(0.05, [0.1, 0.2, 0.3]) != 1.0:\n        echecs.append(\"p_valeur : le maximum devrait valoir 1\")\n    if abs(p_valeur(0.9, [0.1, 0.2, 0.3]) - 0.25) > 1e-12:\n        echecs.append(\ … [314 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "    pool = [o for obs in populations.values() for o in obs]\n    r_pool = mesurer(pool, n_perm=args.n_perm, graine=args.graine)\n    r_pool[\"caracteres\"] = sum(len(e[\"texte\"]) for e in textes.va … [1438 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "        r2 = mesurer(pool, n_perm=args.n_perm, graine=args.graine)\n        # comparaison explicite, champ par champ (taux, succès, et les quatre contrôles)\n        identiques = (r_pool[\"observabl … [664 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Premier essai : compilation et autotest du banc.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/dhatu_v14_fr.py && echo COMPILE_OK && time python3 tools/dhatu_v14_fr.py --autotest; echo \"exit=$?\"", "description": "Compile and run autotest"}`

  ```
COMPILE_OK
autotest OK — signal : taux 1,0, p table 0.0020 ; bruit : taux 0.1328, p table 0.7186 ; constante ∃→LOCATE 0.1719 = marge ; reproductible.
exit=0
[stderr]

real	0m0,402s
user	0m0,375s
sys	0m0,027s
  ```

### 🤖 Assistant

⏵ Lancement de la mesure complète (10 000 tirages, JSON).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json; echo \"exit=$?\"", "description": "Run full measurement and write JSON", "timeoutMs": 600000}`

  ```
[artefact] 22999 mots · sha256 aaa505f70c333ece… · 93/128 mots des listes FR présents
[udhr_fra] 9305 car · 811 mots de contenu · 25 observables · couverture 0.0308 · taux 0.4000 (nul table 0.1881, p 0.0838)
[corpus_fr] 40000 car · 3415 mots de contenu · 158 observables · couverture 0.0463 · taux 0.4684 (nul table 0.1710, p 0.0026)
[corpus_fr_litterature] 40000 car · 3982 mots de contenu · 136 observables · couverture 0.0342 · taux 0.4779 (nul table 0.1320, p 0.0037)
[_pool] 89305 car · 8208 mots de contenu · 319 observables · couverture 0.0389 · taux 0.4671 (nul table 0.1557, p 0.0012)
[constante] ∃→LOCATE 0.2288 (marge 0.2288)
[réunis] 319 observables · 149 succès · taux 0.4671 · p table 0.0012 · p atomes 0.0001 · p listes 0.0001
exit=0
[stderr]
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-fr.json

real	0m17,653s
user	0m17,302s
sys	0m0,126s
  ```

### 🤖 Assistant

⏵ Inspection du JSON produit : contrôles, sensibilités, reproductibilité.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nj=json.load(open('reports/pont-dhatu-v14-fr.json',encoding='utf-8'))\nprint('top keys', list(j))\nprint('graine',j['graine'],'n_perm',j['n_perm'])\nprint('artefact', {k:v for k,v in j['entrees']['artef … [1870 caractères tronqués]`

  ```
top keys ['outil', 'date', 'objet', 'graine', 'n_perm', 'formule_p', 'population', 'tokenisation', 'stopwords', 'entrees', 'table', 'listes_fr', 'resultats', 'controle_constante', 'sensibilites', 'reproductibilite']
graine 20261203 n_perm 10000
artefact {'sha256_npz': 'aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae', 'mots': 22999, 'cles_non_normalisees': 3995, 'formes_seulement_sales': 3838}
textes {'udhr_fra': {'articles': 30, 'caracteres_utilises': 9305, 'sha256_texte_utilise': '60afb568319a860cc16966b2146af15c52d027a85df58b9b062cbbafeb7f3dec'}, 'corpus_fr': {'caracteres_fichier': 4450260, 'caracteres_utilises': 40000, 'sha256_texte_utilise': '86f56fa1dbae9534ce0153676afe4236400fe1dc67d97024eec1d3b8c8a92b09'}, 'corpus_fr_litterature': {'caracteres_fichier': 16502139, 'caracteres_utilises': 40000, 'sha256_texte_utilise': 'ebda21bd6d020091d835243e61f5bbd29d1662989b83cc90e257f8224a89ca1e'}}
erreurs {}
== udhr_fra obs 25 succes 10 taux 0.4 couv 0.0308 hors_contenu 0 tous 25
    table_permutee nul 0.1881 p 0.083792 min 0.0 max 0.68
    atomes_melanges nul 0.1829 p 0.007199 min 0.0 max 0.48
    listes_melangees nul 0.1826 p 0.0047 min 0.0 max 0.48
    listes_echangee
… [3079 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification externe de reproductibilité : seconde exécution comparée bit à bit.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/dhatu_v14_fr.py --json /tmp/pont-fr-run2.json > /tmp/pont-fr-run2.out 2>/tmp/pont-fr-run2.err; echo \"exit=$?\" && sha256sum reports/pont-dhatu-v14-fr.json /tmp/pont-fr-run2.json && cmp reports/pont-dhatu-v14-fr.js … [154 caractères tronqués]`

  ```
exit=0
2639628d4e5b89c9552bc721c19033fec2d6a98bee860891ff047d1cc4fb3af0  reports/pont-dhatu-v14-fr.json
2639628d4e5b89c9552bc721c19033fec2d6a98bee860891ff047d1cc4fb3af0  /tmp/pont-fr-run2.json
IDENTIQUES
[artefact] 22999 mots · sha256 aaa505f70c333ece… · 93/128 mots des listes FR présents
[udhr_fra] 9305 car · 811 mots de contenu · 25 observables · couverture 0.0308 · taux 0.4000 (nul table 0.1881, p 0.0838)
[corpus_fr] 40000 car · 3415 mots de contenu · 158 observables · couverture 0.0463 · taux 0.4684 (nul table 0.1710, p 0.0026)
[corpus_fr_litterature] 40000 car · 3982 mots de contenu · 136 observables · couverture 0.0342 · taux 0.4779 (nul table 0.1320, p 0.0037)
[_pool] 89305 car · 8208 mots de contenu · 319 observables · couverture 0.0389 · taux 0.4671 (nul table 0.1557, p 0.0012)
[constante] ∃→LOCATE 0.2288 (marge 0.2288)
[réunis] 319 observables · 149 succès · taux 0.4671 · p table 0.0012 · p atomes 0.0001 · p listes 0.0001
[stderr]

real	0m25,195s
user	0m21,246s
sys	0m0,115s
  ```

### 🤖 Assistant

⏵ Collecte des valeurs exactes pour la fiche (sha, stopwords, mots absents).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nj=json.load(open('reports/pont-dhatu-v14-fr.json',encoding='utf-8'))\nprint('sha meta',j['entrees']['artefact']['sha256_meta'])\nprint('sha npz',j['entrees']['artefact']['sha256_npz'])\nprint('outils', … [1674 caractères tronqués]`

  ```
sha meta 3416c8010a12173a70153c142dbaf62414ddb64b89784e8534dd7fbb19ffc53e
sha npz aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae
outils {'tools/dhatu_v14.py': 'dde0efc972bd1eb2028fd67af34c653361f97194e9e4af733679df0afdf1330b', 'tools/lexique_v14.py': '3d5dfab50bbc1d4eeb056269a909fef51c32511c736f46baa7e442c99ea56534', 'tools/rsn_atomes.py': '8047b60e09f2c9c7cd8ae2ee9356c1a62534b67819e9a10560b28ace0f5c7a1d'}
stopwords: a, au, aux, avec, c, ce, ces, cet, cette, combien, comme, comment, d, dans, de, des, dont, du, elle, elles, en, est, et, il, ils, j, l, la, le, les, leur, leurs, m, mais, moins, n, ne, on, ou, où, par, pas, plus, pour, pourquoi, qu, quand, que, quel, quelle, quelles, quels, qui, quoi, s, sa, se, ses, si, son, sont, sur, t, tous, tout, toute, toutes, un, une, y, à
absents: autre, autres, catégorie, chaque, contexte, convertir, critère, dans, dire, dit, doit, encore, entre, faire, fait, fonctionner, inclure, lecteur, là, même, ou, où, peut, plusieurs, quand, seuil, si, situer, soit, sous, sur, toujours, tous, tout, toute
multi: {'après': ['LOCATE', 'SEQ'], 'avant': ['LOCATE', 'SEQ'], 'ordre': ['GROUP', 'SEQ'], 'tout': ['ITER', 'GROUP']}
table groupes {'
… [2162 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche reports/rapport-pont-dhatu-v14-fr.md (60–100 lignes).

- **write** `{"content": "# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-03** : sur les trois textes français réunis, **319 mots\n> observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557** — **p 0,0012**\n> (10 … [12257 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Contrôle de la longueur de la fiche et de l'exactitude de la liste de stopwords.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-pont-dhatu-v14-fr.md && python3 - <<'EOF'\nimport json, re, pathlib\nmd=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md').read_text(encoding='utf-8')\nj=json.load(open('reports/pont-dhatu-v14-fr.json',encodin … [701 caractères tronqués]`

  ```
162 reports/rapport-pont-dhatu-v14-fr.md
md 71 json 71
manquants dans md []
en trop dans md []
1 # Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
19 ## 1. Dispositif
55 ## 2. Résultats
79 ## 3. Les trois contrôles négatifs
107 ## 4. Ce qui pourrait le rendre faux
134 ## 5. Limites (ce qui n'est pas testé)
150 ## 6. Suite
lignes 162
  ```

### 🤖 Assistant

⏵ La fiche fait 162 lignes ; je la resserre à ~95 lignes sans perdre les chiffres.

- **write** `{"content": "# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un\n> nul de table de **0,1557**, **p 0,0012** (10 000 permutations, graine 20261203) ; atomes mé … [9886 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-pont-dhatu-v14-fr.md && awk 'NF==0{n++} END{print \"lignes vides\",n}' reports/rapport-pont-dhatu-v14-fr.md && grep -n '^#' reports/rapport-pont-dhatu-v14-fr.md", "description": "Check report length after tighte … [6 caractères tronqués]`

  ```
132 reports/rapport-pont-dhatu-v14-fr.md
lignes vides 18
1:# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
14:## 1. Dispositif
42:## 2. Résultats
63:## 3. Les trois contrôles négatifs
88:## 4. Ce qui pourrait le rendre faux
109:## 5. Limites (ce qui n'est pas testé)
122:## 6. Suite
  ```

### 🤖 Assistant

⏵ Reflow de la fiche en lignes plus longues pour tenir sous 100 lignes.

- **write** `{"content": "# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations, graine 20261203) ; atomes mélan … [9718 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-pont-dhatu-v14-fr.md && awk 'NF==0{n++} END{print \"vides\",n}' reports/rapport-pont-dhatu-v14-fr.md && awk '{print NR, length($0)}' reports/rapport-pont-dhatu-v14-fr.md | sort -k2 -nr | head -5", "description": … [33 caractères tronqués]`

  ```
63 reports/rapport-pont-dhatu-v14-fr.md
vides 18
10 901
12 770
23 579
45 480
3 477
  ```

### 🤖 Assistant

⏵ Reflow manuel des paragraphes trop longs pour une fiche lisible (~90–95 lignes).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && awk 'length($0)>200 {print NR\": \"length($0)}' reports/rapport-pont-dhatu-v14-fr.md", "description": "List lines over 200 chars"}`

  ```
3: 477
4: 464
8: 449
10: 901
12: 770
23: 579
25: 384
38: 437
39: 321
44: 267
45: 480
47: 264
48: 232
55: 301
61: 252
  ```

- **write** `{"content": "# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)\n\n> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de\n> **0,1557**, **p 0,0012** (10 000 permutations, graine 20261203) ; atomes mé … [9871 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-pont-dhatu-v14-fr.md && awk 'length($0)>160 {print NR\": \"length($0)}' reports/rapport-pont-dhatu-v14-fr.md && echo \"--- sections ---\" && grep -n '^#' reports/rapport-pont-dhatu-v14-fr.md", "description": "Ch … [40 caractères tronqués]`

  ```
125 reports/rapport-pont-dhatu-v14-fr.md
--- sections ---
1:# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
14:## 1. Dispositif
39:## 2. Résultats
60:## 3. Les trois contrôles négatifs
82:## 4. Ce qui pourrait le rendre faux
103:## 5. Limites (ce qui n'est pas testé)
115:## 6. Suite
  ```

### 🤖 Assistant

⏵ Vérification des contraintes de style (longueur de ligne) avant reflow final.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"longueur\\|len(ligne)\\|len(line)\\|100\\|120\" tools/revue_documentation.py | head -30 && echo \"---\" && grep -rn \"lignes\\b\" tools/revue_documentation.py | head -20", "description": "Check documentation linter line-len … [11 caractères tronqués]`

  ```
---
167:        etat, _fait, lignes = retard
172:                f"fraîcheur : {len(lignes)} fait(s) commité(s) après le dernier état "
  ```

### 🤖 Assistant

⏵ Reflow automatique contrôlé à ~165 caractères, en préservant tableaux et listes.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport re, textwrap, pathlib\np=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md')\nlines=p.read_text(encoding='utf-8').splitlines()\nW=165\nout=[]\ndef flush(kind, parts, marker=None):\n    if not parts: return\ … [2414 caractères tronqués]`

  ```
lignes 94
94 reports/rapport-pont-dhatu-v14-fr.md
16: 901
1:# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
10:## 1. Dispositif
24:## 2. Résultats
42:## 3. Les trois contrôles négatifs
60:## 4. Ce qui pourrait le rendre faux
76:## 5. Limites (ce qui n'est pas testé)
86:## 6. Suite
  ```

### 🤖 Assistant

⏵ Relecture de la fiche reflowée et découpage de la longue ligne de stopwords.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md</path>
<type>file</type>
<content>
1: # Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)
2: 
3: > **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
4: > graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1855 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
5: > taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif (25 obs, p 0,0838).
6: > **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
7: > [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
8: > **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `2639628d…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.
9: 
10:
… [9220 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Découpage de la liste de stopwords en quatre spans lisibles (97 lignes au total).

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md", "new_string": "hors **71 stopwords** :\n`a, au, aux, avec, c, ce, ces, cet, cette, combien, comme, comment, d, dans, de, des, dont, du,`\n`elle, elles, en, est, et, il, ils, j, l, la, le, les, leur, … [653 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-pont-dhatu-v14-fr.md && sed -n '14,22p' reports/rapport-pont-dhatu-v14-fr.md && python3 - <<'EOF'\nimport re, json, pathlib\nmd=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md').read_text(encoding='utf-8')\nj … [583 caractères tronqués]`

  ```
98 reports/rapport-pont-dhatu-v14-fr.md
**projection apprise**, pas un lexique : le vecteur français est la *prédiction* d'atomes anglais, et la mesure hérite de ce bruit.

**Les textes.** (a) les **30 articles** français de `data/udhr/articles.jsonl` (`iso3 == "fra"`, `art ≥ 1` ; le préambule, art 0, est exclu), 9 305 car. ; (b) **40 000** car. de `data/corpus_fr.txt` ; (c) **40 000** de `data/corpus_fr_litterature.txt`. Découpe `[^\W\d_]+` (lettres Unicode, accents), NFC, minuscule, ponctuation retirée — l'élision coupe (`l'homme` → `l` + `homme`). Mots de contenu = jetons de longueur ≥ 2 hors **71 stopwords** :
`a, au, aux, avec, c, ce, ces, cet, cette, combien, comme, comment, d, dans, de, des, dont, du,`
`elle, elles, en, est, et, il, ils, j, l, la, le, les, leur, leurs, m, mais, moins, n, ne, on, ou, où, par, pas,`
`plus, pour, pourquoi, qu, quand, que, quel, quelle, quelles, quels, qui, quoi, s, sa, se, ses, si, son, sont, sur,`
`t, tous, tout, toute, toutes, un, une, y, à` (provenance `tools/lecteur_controleur.py` + élisions ; liste complète dans le JSON).

**La règle.** Atome dominant = **argmax** du vecteur 14 ; observable si le mot déclenche au moins un dhātu dans `FRANC
… [98 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Deux corrections de robustesse (pool vide, types réunis) puis régénération finale.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"types_contenu\\|pool = \\[o for obs in populations\\|if not textes\" tools/dhatu_v14_fr.py | head -20", "description": "Locate lines for robustness fixes"}`

  ```
341:        "types_contenu": len(set(contenu)),
356:    pool = [o for obs in populations.values() for o in obs]
585:    if not textes:
597:    pool = [o for obs in populations.values() for o in obs]
604:    r_pool["types_contenu"] = sum(r["types_contenu"] for r in resultats.values())
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "    pool = [o for obs in populations.values() for o in obs]\n    if not pool:\n        print(\"aucun observable : aucun mot des textes n'est dans l'artefact et dans les listes\",\n              file … [1266 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Régénération du JSON après corrections, puis nouveau hash.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/dhatu_v14_fr.py && python3 tools/dhatu_v14_fr.py --autotest && time python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json; echo \"exit=$?\" && sha256sum reports/pont-dhatu-v14-fr.json", "desc … [70 caractères tronqués]`

  ```
autotest OK — signal : taux 1,0, p table 0.0020 ; bruit : taux 0.1328, p table 0.7186 ; constante ∃→LOCATE 0.1719 = marge ; reproductible.
[artefact] 22999 mots · sha256 aaa505f70c333ece… · 93/128 mots des listes FR présents
[udhr_fra] 9305 car · 811 mots de contenu · 25 observables · couverture 0.0308 · taux 0.4000 (nul table 0.1881, p 0.0838)
[corpus_fr] 40000 car · 3415 mots de contenu · 158 observables · couverture 0.0463 · taux 0.4684 (nul table 0.1710, p 0.0026)
[corpus_fr_litterature] 40000 car · 3982 mots de contenu · 136 observables · couverture 0.0342 · taux 0.4779 (nul table 0.1320, p 0.0037)
[_pool] 89305 car · 8208 mots de contenu · 319 observables · couverture 0.0389 · taux 0.4671 (nul table 0.1557, p 0.0012)
[constante] ∃→LOCATE 0.2288 (marge 0.2288)
[réunis] 319 observables · 149 succès · taux 0.4671 · p table 0.0012 · p atomes 0.0001 · p listes 0.0001
exit=0
51daa63382443095921b1fd603aa872213f77af3526e4b6711cd8bbbbd1a6209  reports/pont-dhatu-v14-fr.json
[stderr]
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-fr.json

real	0m21,056s
user	0m19,801s
sys	0m0,111s
  ```

### 🤖 Assistant

⏵ Mise à jour du sha256 du JSON cité dans la fiche.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md", "new_string": "(sha256 `51daa633…`, deux exécutions identiques bit à bit).", "old_string": "(sha256 `2639628d…`, deux exécutions identiques bit à bit)."}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"2639628d\\|51daa633\" reports/rapport-pont-dhatu-v14-fr.md", "description": "Find remaining old hash references"}`

  ```
8:> **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `51daa633…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.
62:- **Reproductibilité** : deux exécutions complètes donnent le même JSON **bit à bit** (sha256 `2639628d…`), taux 0,4671 et p 0,0012.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md", "new_string": "- **Reproductibilité** : deux exécutions complètes donnent le même JSON **bit à bit** (sha256 `51daa633…`), taux 0,4671 et p 0,0012.", "old_string": "- **Reproductibilité** : deux exé … [101 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-pont-dhatu-v14-fr.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Seconde exécution finale et comparaison bit à bit du JSON.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/dhatu_v14_fr.py --json /tmp/pont-fr-run3.json > /tmp/pont-fr-run3.out 2>/tmp/pont-fr-run3.err; echo \"exit=$?\" && sha256sum reports/pont-dhatu-v14-fr.json /tmp/pont-fr-run3.json && cmp reports/pont-dhatu-v14-fr.json /t … [113 caractères tronqués]`

  ```
exit=0
51daa63382443095921b1fd603aa872213f77af3526e4b6711cd8bbbbd1a6209  reports/pont-dhatu-v14-fr.json
51daa63382443095921b1fd603aa872213f77af3526e4b6711cd8bbbbd1a6209  /tmp/pont-fr-run3.json
IDENTIQUES
  ```

### 🤖 Assistant

⏵ Trois précisions de lecture dans la fiche (contrôle de table, atomes à contre-courant).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md')\nt=p.read_text(encoding='utf-8')\nt=t.replace(\"L'UDHR seul n'est pas\\n> significatif (25 obs, p 0,0838).\", \"L'UDHR seul n'est pas\\n> signi … [678 caractères tronqués]`

  ```
23:dans ces dhātu. Listes : **128 mots, 132 entrées** (4 mots à double liste : `après`, `avant`, `ordre`, `tout`), **93 présents dans l'artefact** — les 35 absents sont
38:significatifs seuls au contrôle de table ; l'UDHR (25 observables, registre juridique) ne l'est pas — **manque de puissance**, pas réfutation, comme l'UDHR anglais du pont (0/40). Par
42:**Sensibilités (réunis).** Sans les 3 mots à double liste observés (47 jetons) : **0,3750** (272 obs, p 0,0027). Sans les **24 jetons cognats** des listes anglaises :
98 reports/rapport-pont-dhatu-v14-fr.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '3,8p;36,42p' reports/rapport-pont-dhatu-v14-fr.md", "description": "Inspect lines for remaining precision edits"}`

  ```
> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1855 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
> taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif (25 obs, p 0,0838).
> **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
> [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
> **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `51daa633…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.

**Lecture.** Réunis, le taux fait **3,0×** le nul des tables ; la couverture est le facteur limitant (**3,9 %** des mots de contenu). Deux textes sur trois sont
significatifs seuls au contrôle de table ; l'UDHR (25 observables, registre juridique) 
… [520 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md')\nt=p.read_text(encoding='utf-8')\nt=t.replace(\"L'UDHR seul n'est pas significatif (25 obs, p 0,0838).\", \"L'UDHR seul n'est pas significatif  … [313 caractères tronqués]`

  ```
5:> taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif au contrôle de table (25 obs, p 0,0838).
38:significatifs seuls au contrôle de table ; l'UDHR (25 observables, registre juridique) ne l'est pas — **manque de puissance**, pas réfutation, comme l'UDHR anglais du pont (0/40). Par
40:validée **en moyenne**, pas atome par atome (`∼ → GROUP` 1/10, `∆ → DECIDE` 0/2, `λ → DECIDE` 0/5).
98 reports/rapport-pont-dhatu-v14-fr.md
  ```

### 🤖 Assistant

⏵ Vérifications finales : fichiers, JSON strict, liens, empreintes, état git.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== git status ===\" && git status --short | grep -E \"dhatu_v14|pont-dhatu-v14-fr|en-cours|roadmap|AGENTS|journal|memoire_travail\" && echo \"=== pyc ===\" && ls tools/__pycache__/ 2>/dev/null | grep -E \"dhatu_v14_fr|dhatu_v … [94 caractères tronqués]`

  ```
=== git status ===
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M journal/README.md
 M journal/sessions/17ad3e92-53c8-42c1-a25b-38135a12adb7/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/rapport.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/memoire_travail.py
?? journal/sessions/556cdd10-8f6d-4462-acaf-636864046e67/
?? journal/sessions/56e3daab-7c1d-4a2e-81a7-65f59bdc194d/
?? journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/
?? reports/pont-dhatu-v14-fr.json
?? reports/rapport-pont-dhatu-v14-fr.md
?? tools/dhatu_v14_fr.py
=== pyc ===
dhatu_v14.cpython-313.pyc
dhatu_v14_fr.cpython-313.pyc
lexique_v14.cpython-313.pyc
rsn_atomes.cpython-313.pyc
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== JSON strict ===\" && python3 - <<'EOF'\nimport json, math, pathlib\nraw=pathlib.Path('reports/pont-dhatu-v14-fr.json').read_text(encoding='utf-8')\nprint('NaN dans le texte ?', 'NaN' in raw or 'Infinity' in raw)\nj=json.lo … [939 caractères tronqués]`

  ```
=== JSON strict ===
NaN dans le texte ? False
cles top 16 resultats ['udhr_fra', 'corpus_fr', 'corpus_fr_litterature', '_pool']
types_contenu pool 3139 types_obs 60
repro {'executions': 2, 'identiques': True, 'taux': [0.4671, 0.4671], 'p_table': [0.0012, 0.0012], 'note': 'deux appels indépendants du banc, même graine'}
sha npz aaa505f70c333eceb41782d3cf6eae2f1a082b6a84d7ac720cd3e1cb79fc0dae
sha meta 3416c8010a12173a70153c142dbaf62414ddb64b89784e8534dd7fbb19ffc53e
nb observations 319
nulls pool {'table_permutee': (0.1557, 0.0012), 'atomes_melanges': (0.186, 0.0001), 'listes_melangees': (0.1855, 0.0001), 'listes_echangees': (0.1647, 0.0022)}
=== liens MD ===
OK ../tools/dhatu_v14.py
OK ../tools/dhatu_v14_fr.py
OK lexique-v14-30k.npz
OK pont-dhatu-v14-fr.json
OK pont-dhatu-v14-table.json
OK rapport-lexique-consolide.md
  ```

### 🤖 Assistant

⏵ Je rends le contrôle (c) fidèle aux tailles de listes : échange des signatures au niveau des types.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"if \\\"listes\\\" in controles\" -A 12 tools/dhatu_v14_fr.py", "description": "Locate control c implementation"}`

  ```
276:    if "listes" in controles:
277-        rng = random.Random(graine)
278-        masques = [m for _, _, m in O]
279-        nuls = []
280-        for _ in range(n_perm):
281-            rng.shuffle(masques)
282-            s = sum(1 for (_, cible, _), m2 in zip(O, masques) if (m2 >> cible) & 1)
283-            nuls.append(s / n)
284-        out["controles"]["listes_melangees"] = _stats_nul(nuls, taux)
285-
286-    if "listes_echangees" in controles:
287-        rng = random.Random(graine)
288-        nuls = []
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py", "new_string": "    if \"listes\" in controles:\n        # échange des signatures AU NIVEAU DES TYPES : chaque dhātu garde exactement sa taille\n        # en mots (la taille déclarée des listes), chaque type garde  … [1163 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14_fr.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Régénération après correction du contrôle (c) au niveau des types.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/dhatu_v14_fr.py && python3 tools/dhatu_v14_fr.py --autotest && time python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json; echo \"exit=$?\" && sha256sum reports/pont-dhatu-v14-fr.json", "desc … [65 caractères tronqués]`

  ```
autotest OK — signal : taux 1,0, p table 0.0020 ; bruit : taux 0.1328, p table 0.7186 ; constante ∃→LOCATE 0.1719 = marge ; reproductible.
[artefact] 22999 mots · sha256 aaa505f70c333ece… · 93/128 mots des listes FR présents
[udhr_fra] 9305 car · 811 mots de contenu · 25 observables · couverture 0.0308 · taux 0.4000 (nul table 0.1881, p 0.0838)
[corpus_fr] 40000 car · 3415 mots de contenu · 158 observables · couverture 0.0463 · taux 0.4684 (nul table 0.1710, p 0.0026)
[corpus_fr_litterature] 40000 car · 3982 mots de contenu · 136 observables · couverture 0.0342 · taux 0.4779 (nul table 0.1320, p 0.0037)
[_pool] 89305 car · 8208 mots de contenu · 319 observables · couverture 0.0389 · taux 0.4671 (nul table 0.1557, p 0.0012)
[constante] ∃→LOCATE 0.2288 (marge 0.2288)
[réunis] 319 observables · 149 succès · taux 0.4671 · p table 0.0012 · p atomes 0.0001 · p listes 0.0001
exit=0
665be38d1eaee330131250b3242acc9bfe6224af328186279b449700f3d25b95  reports/pont-dhatu-v14-fr.json
[stderr]
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/pont-dhatu-v14-fr.json

real	0m26,209s
user	0m23,444s
sys	0m0,110s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nj=json.load(open('reports/pont-dhatu-v14-fr.json',encoding='utf-8'))\nfor nom,r in j['resultats'].items():\n    print(nom, 'taux',r['taux'])\n    for c,v in r['controles'].items():\n        print('  ', … [259 caractères tronqués]`

  ```
udhr_fra taux 0.4
   table_permutee nul 0.1881 p 0.083792 min 0.0 max 0.68 sd 0.1285
   atomes_melanges nul 0.1829 p 0.007199 min 0.0 max 0.48 sd 0.0745
   listes_melangees nul 0.166 p 0.059194 min 0.0 max 0.72 sd 0.1206
   listes_echangees nul 0.1617 p 0.060494 min 0.0 max 0.64 sd 0.1206
corpus_fr taux 0.4684
   table_permutee nul 0.171 p 0.0026 min 0.0 max 0.538 sd 0.0899
   atomes_melanges nul 0.1815 p 0.0001 min 0.0823 max 0.3101 sd 0.0294
   listes_melangees nul 0.1561 p 0.0002 min 0.0 max 0.4747 sd 0.0708
   listes_echangees nul 0.1709 p 0.0022 min 0.0 max 0.5253 sd 0.0889
corpus_fr_litterature taux 0.4779
   table_permutee nul 0.132 p 0.0037 min 0.0 max 0.5662 sd 0.1002
   atomes_melanges nul 0.2183 p 0.0001 min 0.0882 max 0.3603 sd 0.0335
   listes_melangees nul 0.187 p 0.0016 min 0.0 max 0.5588 sd 0.0879
   listes_echangees nul 0.158 p 0.006899 min 0.0 max 0.5662 sd 0.1063
_pool taux 0.4671
   table_permutee nul 0.1557 p 0.0012 min 0.0 max 0.5235 sd 0.084
   atomes_melanges nul 0.186 p 0.0001 min 0.1066 max 0.2821 sd 0.0206
   listes_melangees nul 0.1596 p 0.0001 min 0.0 max 0.4514 sd 0.0642
   listes_echangees nul 0.1647 p 0.0022 min 0.0 max 0.5141 sd 0.0863
repro {'execu
… [312 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour de la fiche avec les chiffres du contrôle (c) au niveau des types.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('reports/rapport-pont-dhatu-v14-fr.md')\nt=p.read_text(encoding='utf-8')\nt=t.replace(\"listes mélangées 0,1855 (p 0,0001)\", \"listes mélangées 0,1596 (p 0,0001)\")\nt=t.replace(\"(s … [1792 caractères tronqués]`

  ```
ok
98 reports/rapport-pont-dhatu-v14-fr.md
4:> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
8:> **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `665be38d…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.
52:| **c.** listes mélangées entre elles | 0,1596 | **0,0001** | 0,1660 | 0,0592 | 0,1561 | 0,0002 | 0,1870 | 0,0016 |
57:- **c. Listes mélangées** : les signatures de dhātu sont échangées entre les types observés — chaque dhātu garde **exactement sa taille en mots**, chaque type sa
62:- **Reproductibilité** : deux exécutions complètes donnent le même JSON **bit à bit** (sha256 `665be38d…`), taux 0,4671 et p 0,0012.
  ```

### 🤖 Assistant

⏵ Seconde exécution finale (contrôle c corrigé) et comparaison bit à bit.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/dhatu_v14_fr.py --json /tmp/pont-fr-run4.json > /tmp/pont-fr-run4.out 2>/tmp/pont-fr-run4.err; echo \"exit=$?\" && sha256sum reports/pont-dhatu-v14-fr.json /tmp/pont-fr-run4.json && cmp reports/pont-dhatu-v14-fr.json /t … [156 caractères tronqués]`

  ```
exit=0
665be38d1eaee330131250b3242acc9bfe6224af328186279b449700f3d25b95  reports/pont-dhatu-v14-fr.json
665be38d1eaee330131250b3242acc9bfe6224af328186279b449700f3d25b95  /tmp/pont-fr-run4.json
IDENTIQUES
[_pool] 89305 car · 8208 mots de contenu · 319 observables · couverture 0.0389 · taux 0.4671 (nul table 0.1557, p 0.0012)
[constante] ∃→LOCATE 0.2288 (marge 0.2288)
[réunis] 319 observables · 149 succès · taux 0.4671 · p table 0.0012 · p atomes 0.0001 · p listes 0.0001
  ```

### 🤖 Assistant

⏵ Nettoyage du .pyc créé et contrôle final des trois livrables.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -l tools/__pycache__/dhatu_v14_fr.cpython-313.pyc && rm -f tools/__pycache__/dhatu_v14_fr.cpython-313.pyc && echo \"pyc supprimé\" && git status --short | grep -E \"dhatu_v14|pont-dhatu-v14-fr|en-cours|roadmap|AGENTS|memoire_trava … [66 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 47386  3 déc 22:57 tools/__pycache__/dhatu_v14_fr.cpython-313.pyc
pyc supprimé
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M tools/memoire_travail.py
?? reports/pont-dhatu-v14-fr.json
?? reports/rapport-pont-dhatu-v14-fr.md
?? tools/dhatu_v14_fr.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== md ===\" && wc -l reports/rapport-pont-dhatu-v14-fr.md && grep -c \"2639628d\\|51daa633\" reports/rapport-pont-dhatu-v14-fr.md || true; echo \"=== json ===\" && python3 -c \"\nimport json; j=json.load(open('reports/pont-dh … [680 caractères tronqués]`

  ```
=== md ===
98 reports/rapport-pont-dhatu-v14-fr.md
0
=== json ===
repro True [0.4671, 0.4671]
pool 0.4671 0.0012
c pool {'nul': 0.1596, 'p': 0.0001, 'min': 0.0, 'max': 0.4514, 'ecart_type': 0.0642, 'tirages': 10000}
665be38d1eaee330131250b3242acc9bfe6224af328186279b449700f3d25b95  reports/pont-dhatu-v14-fr.json
dde0efc972bd1eb2028fd67af34c653361f97194e9e4af733679df0afdf1330b  tools/dhatu_v14.py
=== sha attendus ===
dde0efc972bd1eb2028fd67af34c653361f97194e9e4af733679df0afdf1330b
=== help ===
usage: dhatu_v14_fr.py [-h] [--json [CHEMIN]] [--autotest] [--n-perm N_PERM]
                       [--graine GRAINE] [--sans-reproduction]

Le pont dhātu × V14 sur le français.

options:
  -h, --help           show this help message and exit
  --json [CHEMIN]      écrit le JSON complet (défaut : stdout si --json est
                       seul)
  --autotest
  --n-perm N_PERM
  --graine GRAINE
  ```

### 🤖 Assistant

⏵ Contrôle des horodatages (roadmap externe) puis envoi du rapport au parent.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && stat -c '%y  %n' docs/pilotage/roadmap.md docs/pilotage/en-cours.md tools/dhatu_v14_fr.py reports/pont-dhatu-v14-fr.json reports/rapport-pont-dhatu-v14-fr.md && date", "description": "Check mtimes to identify external changes"}`

  ```
2026-12-03 22:54:29.485581178 -0500  docs/pilotage/roadmap.md
2026-12-03 22:58:50.381430356 -0500  docs/pilotage/en-cours.md
2026-12-03 22:57:26.932158271 -0500  tools/dhatu_v14_fr.py
2026-12-03 22:58:04.016278876 -0500  reports/pont-dhatu-v14-fr.json
2026-12-03 22:58:40.611052701 -0500  reports/rapport-pont-dhatu-v14-fr.md
jeu 03 déc 2026 22:59:40 EST
  ```

### 🤖 Assistant

⏵ Envoi du rapport final autoporteur au parent.

- **send_message** `{"agent_id": "633dfc38-d48d-4cdb-8719-4d05b1441f30", "message": "1. **Fait** : le pont dhātu × V14 est mesuré en français sur 319 observables — 149 succès, **0,4671** contre un nul de table de **0,1557**, **p 0,0012** ; pont positif, avec une réserve d'ampleur (0,3539 après réparation des clés sales … [1723 caractères tronqués]`

  ```
message delivered to agent 633dfc38-d48d-4cdb-8719-4d05b1441f30
  ```

### 🤖 Assistant

1. **Fait** : le pont dhātu × V14 est mesuré en français sur **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** — pont positif, avec une réserve d'ampleur (0,3539 après réparation des clés sales, p 0,0175).
2. **Fichiers** : `tools/dhatu_v14_fr.py` ; `reports/pont-dhatu-v14-fr.json` (sha256 `665be38d…`) ; `reports/rapport-pont-dhatu-v14-fr.md` (98 lignes).
3. **Mesure** : `python3 tools/dhatu_v14_fr.py --json reports/pont-dhatu-v14-fr.json` → UDHR 25 obs, 0,4000 (p 0,0838) ; *corpus_fr* 158 obs, 0,4684 (p 0,0026) ; littérature 136 obs, 0,4779 (p 0,0037) ; réunis 319 obs, 0,4671 (p 0,0012) ; artefact sha256 `aaa505f7…` ; deux exécutions byte-identiques.
4. **Contrôles négatifs** : table permutée 0,1557 (p 0,0012) ; atomes mélangés 0,1860 (p 0,0001) ; listes mélangées au niveau des types 0,1596 (p 0,0001) ; variante listes échangées 0,1647 (p 0,0022) ; constante ∃→LOCATE 0,2288 (= marge LOCATE), sous le taux.
5. **Ce qui pourrait le rendre faux** : artefact = projection apprise (corr 0,340), pas un lexique ; 17,4 % de clés sales → 0,3539 (p 0,0175) ; listes FR petites (128 mots, 35 absents) ; cible V14 française = prédiction ; p de jetons, pas de mots indépendants.
6. **Limites** : 3 textes (2 registres + juridique), couverture 3,9 %, sac de mots, pas d'OCR/parlé, une seule table/liste, pas de réplication indépendante.
7. **Prochaine action** : reconstruire l'artefact avec des clés propres et rejouer (~0,35 attendu) ; puis pré-enregistrement par un tiers et élargissement des listes FR.
8. **Diff d'état** (ligne pour en-cours) : `- **N6.7** — pont dhātu × V14 mesuré en français : 319 observables, 0,4671 contre 0,1557 (p 0,0012) ; réserve clés sales 0,3539 (p 0,0175) ; fiche reports/rapport-pont-dhatu-v14-fr.md, outil tools/dhatu_v14_fr.py.`
9. **Commit** : aucun.
10. **Blocage** : aucun. (Note : `docs/pilotage/roadmap.md` et `en-cours.md` ont changé pendant la session — pas par moi ; je n'y ai pas touché.)

