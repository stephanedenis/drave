# Session DSH — relecture

- identifiant : `70c1ec42-3f16-4436-9627-831c2b0f8225`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-03 22:36:15
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet (dépôt Drave, tout en français). Date : 2026-12-03. Règles absolues : ne commite pas ; ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/ ; n'écris que les fichiers listés ci-dessous ; ne modifie pas tools/sonde_atomes.py (importe-le, il est en lecture seule). Le GPU 0 est occupé par un autre run : utilise UNIQUEMENT CUDA_VISIBLE_DEVICES=1. Python : /home/stephane/Data13TB/stephane/gpu-env/bin/python (torch 2.11, transformers 5.15). Modèle local : /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1 — charge-le avec local_files_only=True, torch_dtype=torch.bfloat16, device_map sur cuda:0 (le seul visible).

OBJECTIF (une phrase) : mesurer si l'état caché d'un modèle de 3B (Qwen2.5-3B-Instruct) contient les 14 atomes V14 — la question de N6.2, qui était négative sur le natif de 11 M.

CONTEXTE MESURÉ (à lire avant) : reports/rapport-sonde-atomes.md et tools/sonde_atomes.py. Sur le natif (11 M, Wikipédia française), la sonde `z` (moyenne des états cachés) ne décode pas les atomes : R² = −0,045 (nul −0,115, p 0,067) même texte, et −0,099 (p 0,334) à travers la traduction. Le dispositif : 30 articles de la DUDH (data/udhr/articles.jsonl), source française, cible = signature V14 du texte ANGLAIS du même article par le décomposeur à graphe de Panini (7 542 mots), fenêtre 192 octets, ridge LOO sur les 6 premières ACP de z, 1 000 permutations des cibles.

CE QUE TU AJOUTES :
1. Le modèle est Qwen2.5-3B-Instruct (36 couches, hidden 2048) au lieu du natif.
2. Tu sondes PLUSIEURS COUCHES : hidden_states[0], [6], [12], [18], [24], [30], [36] (avec output_hidden_states=True), et pour chaque couche z = moyenne des états sur les positions (hors padding). Tu peux aussi ajouter le dernier token comme seconde lecture.
3. Deux cibles : les 14 atomes (comme N6.2) ET les 7 dhātu agrégés par la table MAPPING de tools/dhatu_v14.py (cible plus grossière, donc plus de puissance statistique).
4. Deux sondes : A = z(EN) → v14(EN) (le modèle lit-il les atomes du texte qu'il voit ?) et B = z(FR) → v14(EN) (traversent-ils la traduction ?). La cible V14 est calculée une seule fois par article sur l'anglais (réutilise signature_v14 et charger_decomposeur de tools/sonde_atomes.py ; attention au défaut MWE déjà contourné dans ce fichier).
5. Contrôles : l'autotest de tools/sonde_atomes.py (signal synthétique R² ≈ +0,9, cible aléatoire p > 0,05), la permutation des cibles (1 000), et un contrôle de taille : refais la sonde A avec le texte anglais décalé (par exemple la fenêtre de l'article i+1 comme cible de l'article i) — elle doit tomber au niveau du nul.

MESURES À RENDRE (dans le JSON) : pour chaque couche et chaque sonde, R² moyen, nul moyen, p, composantes, variance expliquée, atomes valides, R² par atome ; et pour la cible 7 dhātu les mêmes champs ; et la courbe R² par couche (c'est le résultat principal : où les atomes apparaissent, s'ils apparaissent).

LIVRABLES (exactement) :
- tools/sonde_atomes_qwen.py — CLI : --modele, --articles 30, --fenetre 192, --couches 0 6 12 18 24 30 36, --permutations 1000, --json reports/sonde-atomes-3b.json, --sauver-etats work/sonde-3b/ (écrit les matrices z en .npy pour réanalyse) ; et un --autotest.
- reports/sonde-atomes-3b.json — tous les chiffres et les paramètres.
- reports/rapport-sonde-atomes-3b.md — fiche en français, 60-100 lignes : verdict en tête, § 1 la question et le dispositif, § 2 la courbe par couche (tableau), § 3 les deux sondes et la traduction, § 4 contrôles (autotest, permutation, décalage), § 5 ce qui pourrait le rendre faux (n = 30 ; sonde linéaire ; fenêtre 192 octets ; la cible est un sac lexical ; le modèle Instruct n'est pas le natif), § 6 limites, § 7 suite.

CONDITION D'ARRÊT : 90 minutes, ou dès que la courbe par couche est écrite et reproductible. Si le GPU 1 manque de mémoire, réduis à 24 articles et dis-le.

RAPPORT FINAL (10 lignes, en français, pas de logs) : 1 fait (le meilleur R², la couche, p, et le verdict) ; 2 fichiers ; 3 mesure (la commande exacte et le résultat) ; 4 contrôle négatif (autotest, permutation, décalage) ; 5 ce qui pourrait le rendre faux ; 6 limites ; 7 prochaine action ; 8 diff d'état (la ligne exacte à mettre dans en-cours) ; 9 commit (« aucun ») ; 10 blocage (nommé ou « aucun »).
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

⏵ Lecture du contexte mesuré (rapport-sonde, sonde_atomes.py, dhatu_v14.py)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -20 && echo \"---\" && ls reports/ | head -30 && echo \"---\" && ls tools/ | grep -i -E \"atome|dhatu|sonde\"", "description": "Vérifier l'état du dépôt et les fichiers concernés"}`

  ```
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
---
07
07-mesures-couche-commune.md
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-adaptateur.json
a80-porte-budget.json
a80-porte-bus.json
a80-porte-bus-socket.json
a80-porte-c4-retard.json
a80-porte-consolidation.json
a80-porte-cycle-c2.json
a80-porte-delais.json
a80-porte-flux.json
a80-porte-fusion.json
a80-porte-gain.json
a80-porte-pont.json
a80-porte-profondeur.json
a80-porte-reflexe.json
a80-porte-reparti.json
a80-po
… [264 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-sonde-atomes.md tools/sonde_atomes.py tools/dhatu_v14.py data/udhr/articles.jsonl 2>&1 && nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv 2>&1", "description": "Compter les lignes et véri … [10 caractères tronqués]`

  ```
145 reports/rapport-sonde-atomes.md
    224 tools/sonde_atomes.py
    411 tools/dhatu_v14.py
  13996 data/udhr/articles.jsonl
  14776 total
index, name, memory.used [MiB], memory.total [MiB]
0, Quadro RTX 5000, 5872 MiB, 16384 MiB
1, Quadro RTX 5000, 1 MiB, 16384 MiB
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """sonde_atomes.py — l'état du natif contient-il les atomes de Nipada, à travers la traduction ?
3: 
4: POURQUOI. Le programme des trois mondes (docs/theorie/trois-mondes.md) dit que le natif doit
5: intégrer les atomes V14. Avant d'entraîner un chef, une question moins chère : l'information
6: est-elle **déjà** dans l'état caché ? Si oui, un chef linéaire suffit ; si non, il faut
7: entraîner — et la sonde le dit avant la dépense.
8: 
9: LE DISPOSITIF. Pour chaque article de la DUDH (1..N) :
10:   - la **source** est le texte **français** (le natif est entraîné en français) ;
11:   - la **cible** est la signature V14 du texte **anglais** du même article, calculée par le
12:     décomposeur à graphe de Panini (lexique 7 542 mots) — l'instrument fort ;
13:   - la **lecture** est `z`, la moyenne des états cachés du natif sur la fenêtre (192 octets).
14: 
15: Deux sondes, deux questions :
16:   A. `z(EN) → v14(EN)` : le natif lit-il les atomes du texte qu'il voit ? (contrôle lexical)
17:   B. `z(FR) → v14(EN)` : les atomes traversent-ils la traduc
… [10135 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes.md</path>
<type>file</type>
<content>
1: # La sonde des atomes — l'état du natif ne les contient pas (encore)
2: 
3: > **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-11-27
4: > **Verdict** : ⚠️ **négatif, et c'est le résultat attendu d'une sonde.** `z`, la lecture déclarée du
5: > sens du natif (moyenne des états cachés), **ne décode pas linéairement** les 14 atomes V14 : sur le
6: > texte vu, R² = **−0,045** (nul **−0,115**, p = **0,067**) ; à travers la traduction, R² = **−0,099**
7: > (nul **−0,119**, p = **0,334**). Le seul atome qui approche est ∆ (+0,331 en A), et il ne survit pas
8: > au contrôle. **Conséquence : le chef `v14` n'est pas un simple probe linéaire — il faut l'entraîner,
9: > et pour l'entraîner il faut une signature V14 dans la langue du modèle (le français), qui n'existe
10: > pas encore.** C'est la mesure manquante de J3.2, et elle devient la première action de N6.3.
11: > **Dispositif** : 30 articles de la DUDH ; source **française** pour le modèle (dans sa langue
12: > d'entraînement), cible **anglaise** pour les atomes (l'instrument fort : décomposeur à
… [9387 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"MAPPING\\|^ATOMES\\|dhatu\\|DHATU\" tools/dhatu_v14.py | head -50", "description": "Localiser MAPPING dans dhatu_v14.py"}`

  ```
2:"""dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).
34:  python3 tools/dhatu_v14.py --autotest
35:  python3 tools/dhatu_v14.py --texte chemin.txt [--n-perm 10000] [--json]
36:  python3 tools/dhatu_v14.py --campagne [--json]
53:DHATUS = ["COMM", "ITER", "TRANS", "DECIDE", "LOCATE", "GROUP", "SEQ"]
58:MAPPING = {
134:    for d in DHATUS:
155:        if dominant not in MAPPING:
200:    v_mots = [0.0] * len(DHATUS)
201:    v_atomes = [0.0] * len(DHATUS)
204:            v_mots[DHATUS.index(d)] += 1.0
205:        v_atomes[DHATUS.index(MAPPING[atome])] += 1.0
210:    succes, total = taux(observables, MAPPING)
216:        s, t = taux(observables, permuter(MAPPING, rng))
223:        s, t = taux(melanger_atomes(observables, rng2), MAPPING)
232:        v_atomes_p = [0.0] * len(DHATUS)
233:        mp = permuter(MAPPING, rng3)
235:            v_atomes_p[DHATUS.index(mp[atome])] += 1.0
239:    par_dhatu = {}
240:    for d in DHATUS:
241:        par_dhatu[d] = {"mots": 0, "atomes": 0, "succes": 0, "observables": 0}
244:        par_dhatu[MAPPING[atome]]["atomes"] += 1
246:            par_dhatu[d]["mots"] += 1
248:            par_dhatu[MAPPING[atome]]["observabl
… [915 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -5 data/udhr/articles.jsonl | cut -c1-300 && echo \"---\" && /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"import torch, transformers; print(torch.__version__, transformers.__version__, torch.cuda.is_available(), torc … [89 caractères tronqués]`

  ```
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 0, "titre": "Préambule", "texte": "Punda dignidade di tudo nguê di mundu e dirêtu d'inem igual e andeji cu a na pô bêndê fa sá stê di liberdade, di justiça e di paz ni mundu; Punda fata di conheximentu e displêz
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 1, "titre": "", "texte": "Tudu nguê di mundu ca nancê livli e igual ni dignidade e ni dirêtu. Punda nen ca pensá e nen tê cunxensa, selá nen fé tudu cuá cu tençón de lumón."}
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 2, "titre": "", "texte": "Tudu nguê ca pô flá ni dirêtu cu liberdade cu sa ploclamadu ni Declaraçón sé, sê distinçón, mó fala di laça, di côlô, di sexo, di lungua, di religiôn, di pensamento político ô ôtlo, di 
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 3, "titre": "", "texte": "Tudu nguê tê dirêtu di vida, di liberdade e di segurança pessoal."}
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 4, "titre": "", "texte": "Nê ua nguê ca pô vivê ni esclavatura
… [87 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py", "offset": 40, "limit": 100}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/dhatu_v14.py</path>
<type>file</type>
<content>
40: import contextlib
41: import io
42: import json
43: import pathlib
44: import random
45: import sys
46: import unicodedata
47: 
48: RACINE = pathlib.Path(__file__).resolve().parent.parent
49: sys.path.insert(0, str(RACINE))
50: 
51: from tools.rsn_atomes import ATOMES, PREMIER, charger_decomposeur  # noqa: E402
52: 
53: DHATUS = ["COMM", "ITER", "TRANS", "DECIDE", "LOCATE", "GROUP", "SEQ"]
54: 
55: # La table du pont, déclarée A PRIORI (jamais ajustée sur les données). Chaque atome reçoit le
56: # dhātu dont la définition de Panini-FS est la plus proche ; les groupes sont inégaux (1 à 4)
57: # parce que le vocabulaire V14 est plus fin que les 7 opérateurs.
58: MAPPING = {
59:     "∃": "LOCATE",   # ÊTRE — existence, substrat : l'ancrage
60:     "∆": "DECIDE",   # DIFFÉRENCE — gradient : ce qui départage (seuil, critère)
61:     "∼": "GROUP",    # RAPPORT — relation, appartenance
62:     "↗": "COMM",     # ORIENTATION — direction du flux : le canal
63:     "⊙": "COMM",     # SUJET — agent, source de l'énoncé
64:     "⧖": "SEQ",      # TEMPS — durée, séquence
65:     "◇": "
… [5164 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^ATOMES\\|^PREMIER\\|^def charger_decomposeur\" -A8 tools/rsn_atomes.py | head -60 && echo \"---PANINI---\" && ls ../Panini-Research/src 2>&1 | head -3; ls ../Panini/research 2>&1 | head -3", "description": "Inspecter rsn_a … [27 caractères tronqués]`

  ```
47:ATOMES = [("∃", 2), ("∆", 3), ("∼", 5), ("↗", 7), ("⊙", 11), ("⧖", 13), ("◇", 17),
48-          ("№", 19), ("⊕", 23), ("⊗", 29), ("λ", 31), ("⊞", 37), ("≍", 41), ("≡", 43)]
49:PREMIER = dict(ATOMES)
50-SYMBOLE = {p: s for s, p in ATOMES}
51-GLU = "·"          # la marque d'un mot fonction : il porte l'ordre, pas le sens
52-TAU_VRAI = 0.01    # seuil Ł3 **mesuré** (flou-calibration, N6.2c) : 0/2 922 basculements au-dessus de 0,02 ;
53-                   # l'ancien 0,05 était une valeur d'avant la calibration
54-
55-
56-def canonique(objet) -> str:
57-    """JSON canonique : clés triées, séparateurs fixes — le hash ne dépend que du corps."""
--
65:def charger_decomposeur():
66-    sys.path.insert(0, str(PANINI / "src"))
67-    from nipada.compute.multilevel_decomposer import MultiLevelDecomposer
68-    graphe = PANINI / "nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json"
69-    d = MultiLevelDecomposer(str(graphe))
70-    # Même contournement que dans `sonde_atomes.py` : la boucle MWE n'avance pas quand elle
71-    # trouve une expression (DUDH art. 26) — on désactive les 57 MWE, et on le déclare.
72-    d.v14_projector.mwe_lexicon = {}
73-    return d, graphe
---PANINI---
an
… [66 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.dhatu_v14 import MAPPING, DHATUS\nprint(len(MAPPING), sorted(set(MAPPING.values())))\nfrom tools.sonde_atomes import charger_de … [272 caractères tronqués]`

  ```
14 ['COMM', 'DECIDE', 'GROUP', 'ITER', 'LOCATE', 'SEQ', 'TRANS']
[V14Projector] Loaded 7542 EN words, 57 MWEs
[0.21396837 0.05655633 0.08171312 0.00125712 0.15011214 0.0668419
 0.07648462 0.07657033 0.06188483 0.07215611 0.0462422  0.09621291
 0.         0.        ]
1.0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"\nimport json, collections\nc = collections.Counter()\nfor l in open('data/udhr/articles.jsonl', encoding='utf-8'):\n    d = json.loads(l)\n    if d.get( … [324 caractères tronqués]`

  ```
Counter({'eng': 30, 'fra': 30})
config.json
generation_config.json
LICENSE
merges.txt
model-00001-of-00002.safetensors
model-00002-of-00002.safetensors
model.safetensors.index.json
README.md
tokenizer_config.json
tokenizer.json
vocab.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"\nimport json, time\nfrom tools.sonde_atomes import charger_decomposeur, signature_v14, fenetre\nd = charger_decomposeur()\nfr = en = None\nfor l in open('data/udhr/articles.js … [463 caractères tronqués]`

  ```
[V14Projector] Loaded 7542 EN words, 57 MWEs
EN [0.187 0.088 0.092 0.081 0.15  0.047 0.099 0.054 0.035 0.059 0.036 0.071
 0.    0.001] 0.01s
FR [0.566 0.007 0.048 0.003 0.106 0.071 0.004 0.    0.067 0.12  0.    0.007
 0.    0.   ] 0.01s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"\nimport time, torch\nfrom transformers import AutoModelForCausalLM, AutoTokenizer\np='/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-I … [926 caractères tronqués]`

  ```
[transformers] `torch_dtype` is deprecated! Use `dtype` instead!
Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   3%|▎         | 14/434 [00:00<00:03, 139.75it/s]Loading weights:   9%|▉         | 39/434 [00:00<00:01, 202.87it/s]Loading weights:  15%|█▍        | 64/434 [00:00<00:01, 216.96it/s]Loading weights:  20%|██        | 88/434 [00:00<00:01, 217.92it/s]Loading weights:  26%|██▋       | 115/434 [00:00<00:01, 235.39it/s]Loading weights:  33%|███▎      | 143/434 [00:00<00:01, 250.01it/s]Loading weights:  39%|███▉      | 169/434 [00:00<00:01, 250.57it/s]Loading weights:  45%|████▍     | 195/434 [00:00<00:00, 246.33it/s]Loading weights:  51%|█████     | 220/434 [00:00<00:00, 240.08it/s]Loading weights:  56%|█████▋    | 245/434 [00:01<00:00, 235.97it/s]Loading weights:  64%|██████▍   | 279/434 [00:01<00:00, 259.11it/s]Loading weights:  70%|███████   | 305/434 [00:01<00:00, 242.89it/s]Loading weights:  76%|███████▌  | 330/434 [00:01<00:00, 241.58it/s]Loading weights:  82%|████████▏ | 355/434 [00:01<00:00, 238.30it/s]Loading weights:  87%|████████▋ | 379/434 [00:01<00:00, 237.37it/s]Loading weights:  93%|█████████▎| 403/434 [00:01<00:00, 237.4
… [355 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Le banc est validé (modèle chargé, 37 états, GPU 1 libre) ; j'écris la sonde Qwen

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "content": "#!/usr/bin/env python3\n\"\"\"sonde_atomes_qwen.py — l'état d'un modèle de 3B contient-il les 14 atomes V14 ?\n\nPOURQUOI. N6.2 a mesuré, sur le natif de 11 M (`mix1024-60k`), que `z` (moyenne des … [22080 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "old_string": "                i0 = 10 * c + 0 * 1", "new_string": "                i0 = 10 * c"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --autotest; echo \"[exit $?]\"", "description": "Lancer l'autotest de la sonde Qwen"}`

  ```
autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅
agrégation 14 atomes → 7 dhātu : ✅ (partition complète : True, forme [3, 7])
groupes : COMM:2, ITER:1, TRANS:1, DECIDE:3, LOCATE:2, GROUP:4, SEQ:1
[exit 0]
  ```

### 🤖 Assistant

⏵ Autotest vert (+0,907 / −0,107) ; je lance la mesure complète sur GPU 1

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --modele /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504 … [280 caractères tronqués]`

  ```
[sonde-3b] 14_atomes dernier_token couche 30 · A R² -0.068 p 0.177 | B R² -0.124 p 0.709
[sonde-3b] 14_atomes dernier_token couche 36 · A R² -0.137 p 0.634 | B R² -0.073 p 0.166
[sonde-3b] 7_dhatu   moyenne       couche  0 · A R² +0.169 p 0.001 | B R² +0.011 p 0.034
[sonde-3b] 7_dhatu   moyenne       couche  6 · A R² +0.132 p 0.001 | B R² +0.151 p 0.001
[sonde-3b] 7_dhatu   moyenne       couche 12 · A R² +0.207 p 0.001 | B R² +0.162 p 0.001
[sonde-3b] 7_dhatu   moyenne       couche 18 · A R² +0.112 p 0.002 | B R² +0.130 p 0.002
[sonde-3b] 7_dhatu   moyenne       couche 24 · A R² +0.077 p 0.006 | B R² +0.161 p 0.001
[sonde-3b] 7_dhatu   moyenne       couche 30 · A R² +0.216 p 0.001 | B R² +0.239 p 0.001
[sonde-3b] 7_dhatu   moyenne       couche 36 · A R² +0.142 p 0.001 | B R² +0.164 p 0.001
[sonde-3b] 7_dhatu   dernier_token couche  0 · A R² -0.136 p 0.710 | B R² -0.075 p 0.416
[sonde-3b] 7_dhatu   dernier_token couche  6 · A R² -0.162 p 0.858 | B R² -0.050 p 0.462
[sonde-3b] 7_dhatu   dernier_token couche 12 · A R² -0.091 p 0.470 | B R² -0.091 p 0.652
[sonde-3b] 7_dhatu   dernier_token couche 18 · A R² -0.146 p 0.749 | B R² -0.121 p 0.576
[sonde-3b] 7_dhatu   dernier_token couche 2
… [6931 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Résultats en main ; j'inspecte les R² par atome/dhātu et les confonds possibles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr = json.load(open('reports/sonde-atomes-3b.json'))\nprint('CLES', list(r))\nprint('config', r['modele'])\nfor k,v in r['resume'].items(): print(k, v)\nprint( … [942 caractères tronqués]`

  ```
CLES ['schema', 'version', 'date', 'modele', 'logiciel', 'dispositif', 'cible', 'resume', 'courbe', 'controles', 'duree_s']
config {'nom': 'Qwen2.5-3B-Instruct', 'chemin': '/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1', 'couches_totales': 36, 'hidden': 2048, 'vocabulaire': 151936, 'dtype': 'bfloat16', 'device': 'cuda:0', 'parametres_milliards': 3.086, 'etats_caches_rendus_par_forward': 37}
14_atomes|moyenne|A {'couche': 0, 'r2_moyen': 0.1097, 'nul_moyen': -0.1188, 'p': 0.001}
14_atomes|moyenne|B {'couche': 6, 'r2_moyen': 0.0658, 'nul_moyen': -0.1139, 'p': 0.002}
14_atomes|dernier_token|A {'couche': 30, 'r2_moyen': -0.0684, 'nul_moyen': -0.1229, 'p': 0.1768}
14_atomes|dernier_token|B {'couche': 6, 'r2_moyen': -0.0603, 'nul_moyen': -0.0593, 'p': 0.5365}
7_dhatu|moyenne|A {'couche': 30, 'r2_moyen': 0.2161, 'nul_moyen': -0.1191, 'p': 0.001}
7_dhatu|moyenne|B {'couche': 30, 'r2_moyen': 0.2388, 'nul_moyen': -0.1181, 'p': 0.001}
7_dhatu|dernier_token|A {'couche': 30, 'r2_moyen': -0.0099, 'nul_moyen': -0.1236, 'p': 0.0759}
7_dhatu|dernier_token|B {'couche': 6, 'r2_moyen': -0.0498, 'nul_moyen': -0.0578, 'p': 0.4
… [2344 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/sonde-3b/ | head -35 && du -sh work/sonde-3b/ reports/sonde-atomes-3b.json", "description": "Vérifier les états sauvegardés"}`

  ```
total 6856
drwxr-xr-x. 1 stephane stephane   1704  3 déc 22:39 .
drwxr-xr-x. 1 stephane stephane   7260  3 déc 22:39 ..
-rw-r--r--. 1 stephane stephane  15855  3 déc 22:39 manifeste.json
-rw-r--r--. 1 stephane stephane   3488  3 déc 22:39 Y14_atomes.npy
-rw-r--r--. 1 stephane stephane   1808  3 déc 22:39 Y7_dhatu.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche00.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche06.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche12.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche18.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche24.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche30.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_dernier_token_couche36.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_moyenne_couche00.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_moyenne_couche06.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:39 z_eng_moyenne_couche12.npy
-rw-r--r--. 1 stephane stephane 245888  3 déc 22:
… [1467 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np\nr = json.load(open('reports/sonde-atomes-3b.json'))\nfor sonde in ('A','B'):\n    for lay in (12,30):\n        rec = [x for x in r['courbe'] if x … [686 caractères tronqués]`

  ```
A L 12 moyenne 0.0667 mediane 0.1156
   {'∃': 0.1799, '∆': 0.1753, '∼': 0.0117, '↗': -0.2232, '⊙': 0.2526, '⧖': -0.1947, '◇': 0.2125, '№': 0.1282, '⊕': 0.103, '⊗': 0.2905, 'λ': -0.0377, '⊞': 0.2068, '≍': -0.0904, '≡': -0.08}
A L 30 moyenne 0.0578 mediane 0.0292
   {'∃': 0.2579, '∆': 0.2339, '∼': -0.054, '↗': -0.2385, '⊙': -0.0663, '⧖': -0.031, '◇': 0.1106, '№': 0.2048, '⊕': 0.0895, '⊗': 0.2927, 'λ': -0.0789, '⊞': 0.2903, '≍': -0.1307, '≡': -0.0704}
B L 12 moyenne 0.0444 mediane 0.0345
   {'∃': -0.0775, '∆': 0.0318, '∼': 0.0371, '↗': -0.2423, '⊙': 0.2136, '⧖': 0.0288, '◇': 0.1013, '№': 0.1501, '⊕': 0.0382, '⊗': 0.389, 'λ': -0.177, '⊞': 0.218, '≍': -0.0824, '≡': -0.0065}
B L 30 moyenne 0.0588 mediane 0.0314
   {'∃': 0.2118, '∆': 0.3192, '∼': -0.0504, '↗': -0.2681, '⊙': -0.0261, '⧖': -0.1816, '◇': 0.2917, '№': 0.1919, '⊕': 0.089, '⊗': 0.4529, 'λ': -0.203, '⊞': 0.2161, '≍': -0.1424, '≡': -0.0776}
variance des colonnes [4.44e-03 4.00e-04 3.80e-04 2.20e-04 7.50e-04 3.30e-04 6.60e-04 4.70e-04
 3.00e-04 6.40e-04 1.60e-04 6.70e-04 0.00e+00 1.00e-05]
moyennes [0.3807 0.0298 0.0712 0.0065 0.1437 0.0509 0.0458 0.0331 0.0617 0.0866
 0.018  0.0711 0.     0.0009]
var Y7 [0.00091 0.00047 0.00064 0
… [361 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np, sys\nsys.path.insert(0, '.')\nfrom tools.sonde_atomes import standardiser, reduire, ridge_loo_r2\nman = json.load(open('work/sonde-3b/manifeste.json'))\nlon = man['longueurs']\nfen = np.array([[l[ … [1376 caractères tronqués]`

  ```
[stderr]
bash: line 1: cd: too many arguments
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np, sys\nsys.path.insert(0, '.')\nfrom tools.sonde_atomes import standardiser, reduire, ridge_loo_r2\nman = json.load(open('work/sonde-3b/manifeste.j … [1334 caractères tronqués]`

  ```
tokens EN min/med/max 13.0 32.5 40.0
tokens FR min/med/max 19.0 43.5 53.0
Y7 ~ EN tokens      : R2 moyen -0.037 var 1.00
Y7 ~ FR tokens      : R2 moyen -0.031 var 1.00
Y7 ~ EN+FR tokens   : R2 moyen -0.080 var 1.00
Y14 ~ EN tokens      : R2 moyen -0.014 var 1.00
Y14 ~ FR tokens      : R2 moyen -0.005 var 1.00
Y14 ~ EN+FR tokens   : R2 moyen -0.045 var 1.00
eng L 30 |corr PC avec longueur| [0.6  0.43 0.21 0.12 0.13 0.09] var 0.46
eng L 12 |corr PC avec longueur| [0.4  0.67 0.36 0.31 0.07 0.  ] var 0.46
fra L 30 |corr PC avec longueur| [0.32 0.21 0.22 0.11 0.15 0.6 ] var 0.46
fra L 12 |corr PC avec longueur| [0.11 0.78 0.42 0.09 0.04 0.01] var 0.44
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport numpy as np, sys\nsys.path.insert(0, '.')\nfrom tools.sonde_atomes import standardiser, reduire, ridge_loo_r2\nY7 = np.load('work/sonde-3b/Y7_dhatu.npy'); Y14 = np. … [756 caractères tronqués]`

  ```
== 7_dhatu
  L12 k= 4 lam=    1 var=0.33 | A +0.169 B +0.077
  L12 k= 4 lam=   10 var=0.33 | A +0.196 B +0.113
  L12 k= 4 lam=  100 var=0.33 | A +0.093 B +0.059
  L12 k= 6 lam=    1 var=0.44 | A +0.159 B +0.087
  L12 k= 6 lam=   10 var=0.44 | A +0.207 B +0.162
  L12 k= 6 lam=  100 var=0.44 | A +0.099 B +0.084
  L12 k= 8 lam=    1 var=0.52 | A +0.028 B +0.057
  L12 k= 8 lam=   10 var=0.52 | A +0.128 B +0.158
  L12 k= 8 lam=  100 var=0.52 | A +0.075 B +0.083
  L12 k=10 lam=    1 var=0.59 | A +0.018 B +0.036
  L12 k=10 lam=   10 var=0.59 | A +0.138 B +0.156
  L12 k=10 lam=  100 var=0.59 | A +0.077 B +0.083
  L30 k= 4 lam=    1 var=0.34 | A +0.043 B +0.250
  L30 k= 4 lam=   10 var=0.34 | A +0.095 B +0.254
  L30 k= 4 lam=  100 var=0.34 | A +0.060 B +0.103
  L30 k= 6 lam=    1 var=0.46 | A +0.184 B +0.199
  L30 k= 6 lam=   10 var=0.46 | A +0.216 B +0.239
  L30 k= 6 lam=  100 var=0.46 | A +0.098 B +0.104
  L30 k= 8 lam=    1 var=0.54 | A +0.105 B +0.064
  L30 k= 8 lam=   10 var=0.54 | A +0.172 B +0.184
  L30 k= 8 lam=  100 var=0.54 | A +0.083 B +0.090
  L30 k=10 lam=    1 var=0.62 | A -0.001 B +0.035
  L30 k=10 lam=   10 var=0.62 | A +0.153 B +0.183
  L30 k=10 lam=  100 var=0.62 | A +0.07
… [1223 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python -c \"\nimport numpy as np\nY=np.load('work/sonde-3b/Y14_atomes.npy'); print(Y.var(0))\nprint('somme par article', Y.sum(1)[:5])\n\"", "description": "Vérifier la variance exacte des … [12 caractères tronqués]`

  ```
[4.44484791e-03 3.99964332e-04 3.76280161e-04 2.15005074e-04
 7.49646587e-04 3.27591487e-04 6.60540509e-04 4.69236415e-04
 2.95167918e-04 6.42520744e-04 1.56442140e-04 6.68086112e-04
 2.82799558e-08 6.01364103e-06]
somme par article [1. 1. 1. 1. 1.]
  ```

### 🤖 Assistant

⏵ J'ajoute la médiane (les atomes quasi constants faussent la moyenne) et une sensibilité k/λ

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "old_string": "    return {\n        \"r2_moyen\": round(observe, 4),\n        \"nul_moyen\": round(float(nul.mean()), 4),", "new_string": "    return {\n        \"r2_moyen\": round(observe, 4),\n        # la … [282 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "def sonde_compacte(X: np.ndarray, Y: np.ndarray, lam: float, permutations: int,\n                   graine: int, k: int) -> dict:\n    s = sonde(X, Y, lam, permutations, graine, k, \"r2_par_cib … [1540 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "x", "old_string": "x"}`

  ```
Error: old_string and new_string must differ
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "offset": 330, "limit": 75}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py</path>
<type>file</type>
<content>
330:                                     a.composantes)
331:                 for nom, s in (("A", A), ("B", B)):
332:                     courbe.append({"couche": c, "lecture": lec, "cible": cible_nom,
333:                                    "sonde": nom, **s})
334:                 decalages.setdefault(cible_nom, []).append(
335:                     {"couche": c, "lecture": lec,
336:                      "A_decale": Ad, "B_decale": Bd})
337:                 print(f"[sonde-3b] {cible_nom:9s} {lec:13s} couche {c:2d} · "
338:                       f"A R² {A['r2_moyen']:+.3f} p {A['p']:.3f} | "
339:                       f"B R² {B['r2_moyen']:+.3f} p {B['p']:.3f}",
340:                       file=sys.stderr, flush=True)
341: 
342:     # ---- résumé : meilleure couche de chaque sonde (sélection déclarée, non corrigée)
343:     resume = {}
344:     for cible_nom in cibles:
345:         for lec in LECTURES:
346:             for nom in ("A", "B"):
347:                 recs = [r for r in courbe if r["cible"] == cible_nom
348:                         and r["lecture"] == lec and
… [3374 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "    # ---- contrôles\n    print(\"[sonde-3b] autotest du banc…\", file=sys.stderr, flush=True)\n    banc = controle_banc(a.permutations)\n    agregation = verifier_agregation()\n    couches_sen … [305 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "        \"cible\": {\n            \"articles_cibles_non_nulles\": int((Y14.sum(1) > 0).sum()),\n            \"moyenne_14_atomes\": {s: round(float(v), 4) for s, v in zip(ATOMES, Y14.mean(0))},\ … [802 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "limit": 30, "offset": 405}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py</path>
<type>file</type>
<content>
405:             "moyenne_7_dhatu": {d: round(float(v), 4) for d, v in zip(DHATUS, Y7.mean(0))},
406:             "variance_14_atomes": {s: round(float(v), 8) for s, v in zip(ATOMES, Y14.var(0))},
407:             "variance_7_dhatu": {d: round(float(v), 8) for d, v in zip(DHATUS, Y7.var(0))},
408:             "atomes_quasi_constants": [s for s, v in zip(ATOMES, Y14.var(0)) if v < 1e-5],
409:             "dhatu_groupes": agregation["groupes"],
410:         },
411:         "resume": resume,
412:         "courbe": courbe,
413:         "controles": {"autotest_banc": banc, "agregation": agregation,
414:                       "decale": decalages},
415:         "duree_s": {"inference": round(duree_inference, 1),
416:                     "total": round(time.time() - t0, 1)},
417:     }
418:     chemin_json = pathlib.Path(a.json)
419:     chemin_json.parent.mkdir(parents=True, exist_ok=True)
420:     chemin_json.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
421: 
422:     # ---- tableau markdown
423:     print("\n### Sonde A — z(EN) → v14(EN)\n")

… [800 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "        \"resume\": resume,\n        \"courbe\": courbe,\n        \"sensibilite\": sens,\n        \"controles\": {\"autotest_banc\": banc, \"agregation\": agregation,\n                      \"d … [221 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python -m py_compile tools/sonde_atomes_qwen.py && echo OK && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --autotest; echo \"[exit … [69 caractères tronqués]`

  ```
OK
autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅
agrégation 14 atomes → 7 dhātu : ✅ (partition complète : True, forme [3, 7])
groupes : COMM:2, ITER:1, TRANS:1, DECIDE:3, LOCATE:2, GROUP:4, SEQ:1
[exit 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --modele /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504 … [298 caractères tronqués]`

  ```
| 0 | moyenne | 7_dhatu | -0.1320 | 0.584 | -0.0377 | 0.120 |
| 6 | moyenne | 7_dhatu | -0.2121 | 0.923 | -0.0816 | 0.316 |
| 12 | moyenne | 7_dhatu | -0.2485 | 0.970 | -0.2355 | 0.957 |
| 18 | moyenne | 7_dhatu | -0.1867 | 0.857 | -0.2046 | 0.912 |
| 24 | moyenne | 7_dhatu | -0.2337 | 0.940 | -0.2266 | 0.961 |
| 30 | moyenne | 7_dhatu | -0.2657 | 0.990 | -0.2052 | 0.906 |
| 36 | moyenne | 7_dhatu | -0.2538 | 0.983 | -0.1998 | 0.885 |
| 0 | dernier_token | 7_dhatu | -0.1025 | 0.567 | -0.0567 | 0.340 |
| 6 | dernier_token | 7_dhatu | -0.0751 | 0.429 | -0.0421 | 0.392 |
| 12 | dernier_token | 7_dhatu | -0.0154 | 0.132 | -0.1640 | 0.922 |
| 18 | dernier_token | 7_dhatu | -0.1171 | 0.593 | -0.1585 | 0.761 |
| 24 | dernier_token | 7_dhatu | -0.0656 | 0.340 | -0.1812 | 0.808 |
| 30 | dernier_token | 7_dhatu | -0.1388 | 0.568 | -0.1207 | 0.634 |
| 36 | dernier_token | 7_dhatu | -0.1233 | 0.497 | -0.2497 | 0.948 |

Autotest du banc : autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅

JSON : reports/sonde-atomes-3b.json · états : work/sonde-3b/
[exit 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr = json.load(open('reports/sonde-atomes-3b.json'))\nprint('clés', [k for k in r])\nprint('autotest ok', r['controles']['autotest_banc']['ok'], r['controles'] … [604 caractères tronqués]`

  ```
clés ['schema', 'version', 'date', 'modele', 'logiciel', 'dispositif', 'cible', 'resume', 'courbe', 'sensibilite', 'controles', 'duree_s']
autotest ok True autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅
quasi constants ['≍', '≡']
duree {'inference': 14.7, 'total': 46.7}
sensibilite 72 [12, 30]
14_atomes|moyenne|A {'couche': 0, 'r2_moyen': 0.1097, 'nul_moyen': -0.1188, 'p': 0.001}
14_atomes|moyenne|B {'couche': 6, 'r2_moyen': 0.0658, 'nul_moyen': -0.1139, 'p': 0.002}
14_atomes|dernier_token|A {'couche': 30, 'r2_moyen': -0.0684, 'nul_moyen': -0.1229, 'p': 0.1768}
14_atomes|dernier_token|B {'couche': 6, 'r2_moyen': -0.0603, 'nul_moyen': -0.0593, 'p': 0.5365}
7_dhatu|moyenne|A {'couche': 30, 'r2_moyen': 0.2161, 'nul_moyen': -0.1191, 'p': 0.001}
7_dhatu|moyenne|B {'couche': 30, 'r2_moyen': 0.2388, 'nul_moyen': -0.1181, 'p': 0.001}
7_dhatu|dernier_token|A {'couche': 30, 'r2_moyen': -0.0099, 'nul_moyen': -0.1236, 'p': 0.0759}
7_dhatu|dernier_token|B {'couche': 6, 'r2_moyen': -0.0498, 'nul_moyen': -0.0578, 'p': 0.4615}
A 0.2161 0.243 -0.1191 0.001 6 0.461
B 0.2388 0.2563 -0.1181 0.001 6 0.4573
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr = json.load(open('reports/sonde-atomes-3b.json'))\ncourbe = r['courbe']\nfor cible in ('14_atomes','7_dhatu'):\n    print('==', cible)\n    for lay in (0,6, … [1264 caractères tronqués]`

  ```
== 14_atomes
0 {'A': (0.1097, 0.0891, -0.1188, 0.001), 'B': (-0.0297, -0.0279, -0.1173, 0.036)}
6 {'A': (0.0429, 0.031, -0.1187, 0.002), 'B': (0.0658, 0.0674, -0.1139, 0.002)}
12 {'A': (0.0667, 0.1156, -0.1181, 0.001), 'B': (0.0444, 0.0344, -0.1185, 0.002)}
18 {'A': (0.002, -0.0312, -0.118, 0.009), 'B': (0.0303, 0.0279, -0.1173, 0.004)}
24 {'A': (-0.0165, -0.0703, -0.1185, 0.016), 'B': (0.0356, 0.0002, -0.1203, 0.001)}
30 {'A': (0.0578, 0.0293, -0.1193, 0.001), 'B': (0.0588, 0.0314, -0.1172, 0.003)}
36 {'A': (0.0277, 0.0183, -0.1192, 0.002), 'B': (0.0134, -0.0506, -0.1175, 0.006)}
== 7_dhatu
0 {'A': (0.1687, 0.1326, -0.1172, 0.001), 'B': (0.0105, 0.0487, -0.1162, 0.034)}
6 {'A': (0.1316, 0.1805, -0.1195, 0.001), 'B': (0.1508, 0.1134, -0.1132, 0.001)}
12 {'A': (0.2074, 0.2192, -0.1187, 0.001), 'B': (0.1619, 0.1501, -0.1182, 0.001)}
18 {'A': (0.1123, 0.1428, -0.118, 0.002), 'B': (0.1303, 0.1387, -0.1153, 0.002)}
24 {'A': (0.0766, 0.0788, -0.116, 0.006), 'B': (0.1606, 0.2226, -0.1217, 0.001)}
30 {'A': (0.2161, 0.243, -0.1191, 0.001), 'B': (0.2388, 0.2563, -0.1181, 0.001)}
36 {'A': (0.1423, 0.1404, -0.1208, 0.001), 'B': (0.1635, 0.231, -0.1164, 0.001)}
per-atom A 0 {'∃': 0.359, '∆': 0.
… [1147 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np\nr = json.load(open('reports/sonde-atomes-3b.json'))\nA = ['∃','∆','∼','↗','⊙','⧖','◇','№','⊕','⊗','λ','⊞','≍','≡']\nfor sonde in ('A','B'):\n     … [434 caractères tronqués]`

  ```
== A
0 positifs >0.05 : ∃∆◇⊕⊗λ⊞ 7
6 positifs >0.05 : ∃∆⊙№⊗⊞ 6
12 positifs >0.05 : ∃∆⊙◇№⊕⊗⊞ 8
18 positifs >0.05 : ◇№⊗⊞ 4
24 positifs >0.05 : ∃∆◇№⊗⊞ 6
30 positifs >0.05 : ∃∆◇№⊕⊗⊞ 7
36 positifs >0.05 : ∃∆◇№⊕⊗⊞ 7
== B
0 positifs >0.05 : ∃∆⊕⊞ 4
6 positifs >0.05 : ∃∆⧖◇№⊕⊗⊞ 8
12 positifs >0.05 : ⊙◇№⊗⊞ 5
18 positifs >0.05 : ∆∼⊙◇№⊗⊞ 7
24 positifs >0.05 : ∃∆◇№⊗⊞ 6
30 positifs >0.05 : ∃∆◇№⊕⊗⊞ 7
36 positifs >0.05 : ∆◇№⊗⊞ 5
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr = json.load(open('reports/sonde-atomes-3b.json'))\nfor lay in (0,30):\n    rec=[x for x in r['courbe'] if x['couche']==lay and x['lecture']=='moyenne' and x … [1020 caractères tronqués]`

  ```
0 nul -0.1162 sd 0.0669 q95 -0.0019 var 0.441
30 nul -0.1181 sd 0.0664 q95 -0.0083 var 0.4573
duree {'inference': 14.7, 'total': 46.7}
tokens EN 13 32.5 40 FR 19 43.5 53
autotest 0.9074 0.001 -0.1068 0.3546
A p min/max couches 6-36 0.001 0.006
B p min/max couches 6-36 0.001 0.002
  ```

### 🤖 Assistant

⏵ J'écris la fiche de 60-100 lignes à partir des chiffres du JSON

- **write** `{"content": "# La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié\n\n> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03\n> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés\n> sont décodables linéai … [10363 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-sonde-atomes-3b.md && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport re, json\nt = open('reports/rapport-sonde-atomes-3b.md', encoding='utf-8').read()\n# vérifier les liens relatifs\nfor m  … [438 caractères tronqués]`

  ```
150 reports/rapport-sonde-atomes-3b.md
lien sonde-atomes-3b.json
lien ../tools/sonde_atomes_qwen.py
lien rapport-sonde-atomes.md
lien ../docs/theorie/trois-mondes.md
best B7 {'couche': 30, 'r2_moyen': 0.2388, 'nul_moyen': -0.1181, 'p': 0.001} best A7 {'couche': 30, 'r2_moyen': 0.2161, 'nul_moyen': -0.1191, 'p': 0.001}
best A14 {'couche': 0, 'r2_moyen': 0.1097, 'nul_moyen': -0.1188, 'p': 0.001} best B14 {'couche': 6, 'r2_moyen': 0.0658, 'nul_moyen': -0.1139, 'p': 0.002}
  ```

### 🤖 Assistant

⏵ La fiche fait 150 lignes ; je la resserre à moins de 100 sans perdre les chiffres

- **write** `{"content": "# La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié\n\n> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03\n> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés\n> sont décodables linéai … [9874 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-sonde-atomes-3b.md", "description": "Compter les lignes de la fiche"}`

  ```
146 reports/rapport-sonde-atomes-3b.md
  ```

- **write** `{"content": "# La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié\n\n> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03\n> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairem … [9733 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-sonde-atomes-3b.md && sed -n '1,12p' reports/rapport-sonde-atomes-3b.md | cut -c1-160", "description": "Compter et vérifier le début de la fiche"}`

  ```
95 reports/rapport-sonde-atomes-3b.md
# La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié

> **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03
> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairement de `z`, aux couches moyennes et prof
> **Ce que cela change** : le nul du natif n'était pas une propriété de `z` en général. Un 3B porte la structure V14 **grossière**, et elle **traverse la traduc
> **Dispositif** : 30 articles de la DUDH ; cible = signature V14 du texte **anglais** (décomposeur à graphe, 7 542 mots, MWE contournés) ; lecture `z` = moyenn
> **Contrôles** : autotest du banc (signal R² **+0,907**, p 0,001 ; bruit **−0,107**, p 0,355), permutation (incluse), décalage de la cible (i+1), sensibilité k
> **JSON** : [sonde-atomes-3b.json](sonde-atomes-3b.json) · **Outil** : [../tools/sonde_atomes_qwen.py](../tools/sonde_atomes_qwen.py) · **Précédent** : [rappor

## 1. La question et le dispositif

N6.2 avait mesuré, sur le natif de 11 M (`mix1024-60k`), que `z` ne décode pas les 14 atomes : R² −0,045 (nul −0,115, p 0,067) sur le texte vu, −0,099 (p 0,
… [4 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr=json.load(open('reports/sonde-atomes-3b.json'))\nfor sonde in ('A','B'):\n    print('==',sonde)\n    for a in ('⊗','⊞','◇','№','∃','∆','⊕'):\n        vals=[ … [383 caractères tronqués]`

  ```
== A
⊗ ['+0.13', '+0.12', '+0.29', '+0.34', '+0.28', '+0.29', '+0.29'] min 0.1231
⊞ ['+0.39', '+0.21', '+0.21', '+0.21', '+0.16', '+0.29', '+0.26'] min 0.164
◇ ['+0.21', '+0.02', '+0.21', '+0.08', '+0.06', '+0.11', '+0.17'] min 0.0166
№ ['+0.05', '+0.10', '+0.13', '+0.14', '+0.18', '+0.20', '+0.12'] min 0.0456
∃ ['+0.36', '+0.19', '+0.18', '-0.10', '+0.08', '+0.26', '+0.11'] min -0.0957
∆ ['+0.29', '+0.38', '+0.18', '+0.04', '+0.18', '+0.23', '+0.17'] min 0.0388
⊕ ['+0.30', '+0.04', '+0.10', '-0.04', '-0.05', '+0.09', '+0.06'] min -0.052
== B
⊗ ['+0.05', '+0.16', '+0.39', '+0.39', '+0.38', '+0.45', '+0.40'] min 0.0487
⊞ ['+0.20', '+0.32', '+0.22', '+0.23', '+0.13', '+0.22', '+0.30'] min 0.1317
◇ ['+0.02', '+0.07', '+0.10', '+0.14', '+0.28', '+0.29', '+0.24'] min 0.0173
№ ['-0.05', '+0.14', '+0.15', '+0.15', '+0.23', '+0.19', '+0.10'] min -0.0464
∃ ['+0.12', '+0.06', '-0.08', '-0.12', '+0.11', '+0.21', '-0.09'] min -0.1247
∆ ['+0.25', '+0.19', '+0.03', '+0.18', '+0.29', '+0.32', '+0.32'] min 0.0318
⊕ ['+0.20', '+0.18', '+0.04', '-0.10', '-0.01', '+0.09', '-0.04'] min -0.1005
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md", "new_string": "> **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairement de `z`, aux couches moyennes et profondes, **des deux côtés** … [1113 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md", "new_string": "1. **7 dhātu : le signal culmine à la couche 30 et, pour B, se construit avec la profondeur.** A passe de +0,169 (L0) à +0,216 (L30) ; B de +0,011 (L0) à +0,239 (L30) : pour B, la struc … [372 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Je vérifie la cohérence chiffres/JSON, les liens et l'état git (fichiers autorisés seulement)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date +%F && wc -l reports/rapport-sonde-atomes-3b.md && git status --short -- tools/sonde_atomes_qwen.py reports/sonde-atomes-3b.json reports/rapport-sonde-atomes-3b.md work/sonde-3b docs/pilotage/en-cours.md docs/pilotage/roadmap.md … [84 caractères tronqués]`

  ```
2026-12-03
95 reports/rapport-sonde-atomes-3b.md
 M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/17ad3e92-53c8-42c1-a25b-38135a12adb7/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/digest.md
 M journal/sessions/49e03a56-3bf6-4588-a9c8-1b1b585610e9/rapport.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/556cdd10-8f6d-4462-acaf-636864046e67/
?? journal/sessions/56e3daab-7c1d-4a2e-81a7-65f59bdc194d/
?? journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/
?? reports/rapport-sonde-atomes-3b.md
?? reports/sonde-atomes-3b.json
?? tools/sonde_atomes_qwen.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, pathlib\nr = json.load(open('reports/sonde-atomes-3b.json'))\n# champs requis\nreq = ['r2_moyen','nul_moyen','p','composantes','variance_expliquee','atomes_va … [1218 caractères tronqués]`

  ```
courbe enregistrements 56 champs manquants []
couches [0, 6, 12, 18, 24, 30, 36]
lectures ['dernier_token', 'moyenne']
sondes ['A', 'B']
cibles ['14_atomes', '7_dhatu']
autotest ok True
decalages 28
sensibilite 72
date 2026-12-03
lien sonde-atomes-3b.json existe
lien ../tools/sonde_atomes_qwen.py existe
lien rapport-sonde-atomes.md existe
lien ../docs/theorie/trois-mondes.md existe
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path('reports/rapport-sonde-atomes-3b.md')\nt = p.read_text(encoding='utf-8')\nt = t.replace(\"Ce n'est pas un plateau isolé : les couches 6 à 36 sont toutes à p ≤ 0,002.\",\n             … [577 caractères tronqués]`

  ```
95
40:3. **Meilleur R² global : B / 7 dhātu / couche 30, +0,239**, ~5 écarts-types au-dessus du nul (σ = 0,066). Ce n'est pas un plateau isolé : les couches 6 à 36 sont toutes à p ≤ 0,006 (A) et p ≤ 0,002 (B).
60:Le décalage tombe **sous** le nul moyen de permutation (−0,118) : c'est un appariement structuré, pas un tirage aléatoire ; aucune décodabilité positive n'apparaît (p ≥ 0,12 partout, p ≥ 0,62 dès la couche 12).
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np\nr=json.load(open('reports/sonde-atomes-3b.json'))\nnuls=[(x['nul_moyen'],x['nul_ecart']) for x in r['courbe']]\nprint('nul moyen min/max', min(n[ … [782 caractères tronqués]`

  ```
nul moyen min/max -0.1236 -0.0578
nul sd min/max 0.045 0.084
lambda 10.0 min/max 0.0949 0.2536
lambda 100.0 min/max 0.0587 0.1038
lambda1 k8 7dhatu [0.0283, 0.0568, 0.1054, 0.0639]
lambda1 k8 14atomes [-0.106, -0.12, -0.1061, -0.1789]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json\nr=json.load(open('reports/sonde-atomes-3b.json'))\nfor lec in ('moyenne','dernier_token'):\n    xs=[x for x in r['courbe'] if x['lecture']==lec]\n    print(le … [203 caractères tronqués]`

  ```
moyenne nul moyen -0.1217 -0.1132 sd 0.045 0.0751
dernier_token nul moyen -0.1236 -0.0578 sd 0.045 0.084
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path('reports/rapport-sonde-atomes-3b.md')\nt = p.read_text(encoding='utf-8')\nt = t.replace(\"R² moyen (p) par couche, lecture `z` ; nul moyen −0,118 (écart-type 0,066) partout ; p minim … [833 caractères tronqués]`

  ```
95
7:> **Contrôles** : autotest du banc (signal R² **+0,907**, p 0,001 ; bruit **−0,107**, p 0,355), permutation (incluse), décalage de la cible (i+1), sensibilité k × λ.
26:R² moyen (p) par couche, lecture `z` ; nul moyen −0,113 à −0,122, écart-type 0,045 à 0,075 ; p minimal possible 0,001 avec 1 000 permutations.
40:3. **Meilleur R² global : B / 7 dhātu / couche 30, +0,239**, ~5 écarts-types au-dessus du nul (σ = 0,066 au point). Ce n'est pas un plateau isolé : les couches 6 à 36 sont toutes à p ≤ 0,006 (A) et p ≤ 0,002 (B).
57:| sensibilité k × λ (L12, L30) | 7 dhātu : +0,09 à +0,25 (λ = 10), +0,06 à +0,10 (λ = 100) ; chute à λ = 1 pour k ≥ 8 (+0,03 à +0,11, et négatif pour les 14 atomes) | le résultat vit dans une plage de λ, pas d'un point |
60:Le décalage tombe **sous** le nul moyen de permutation (−0,118) : c'est un appariement structuré, pas un tirage aléatoire ; aucune décodabilité positive n'apparaît (p ≥ 0,12 partout, p ≥ 0,62 dès la couche 12).
  ```

### 🤖 Assistant

⏵ Dernier ajout : le dossier d'états dans le JSON, puis re-run déterministe pour le régénérer

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py", "new_string": "            \"cible_decalee\": \"cible de l'article i+1 (circulaire : le dernier reçoit le premier)\",\n            \"table_7_dhatu\": \"MAPPING de tools/dhatu_v14.py (a priori, jamais ajustée) … [274 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sonde_atomes_qwen.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python -m py_compile tools/sonde_atomes_qwen.py && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --modele /home/stephane/IA/cache/hu … [377 caractères tronqués]`

  ```
Autotest du banc : autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅

JSON : reports/sonde-atomes-3b.json · états : work/sonde-3b/
[exit 0]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport json, numpy as np\nr=json.load(open('reports/sonde-atomes-3b.json'))\nprint('sauver_etats', r['dispositif']['sauver_etats'])\nprint('date', r['date'], 'duree', r['d … [587 caractères tronqués]`

  ```
sauver_etats work/sonde-3b/
date 2026-12-03 duree {'inference': 13.7, 'total': 47.0}
7_dhatu|moyenne|B {'couche': 30, 'r2_moyen': 0.2388, 'nul_moyen': -0.1181, 'p': 0.001}
7_dhatu|moyenne|A {'couche': 30, 'r2_moyen': 0.2161, 'nul_moyen': -0.1191, 'p': 0.001}
14_atomes|moyenne|A {'couche': 0, 'r2_moyen': 0.1097, 'nul_moyen': -0.1188, 'p': 0.001}
14_atomes|moyenne|B {'couche': 6, 'r2_moyen': 0.0658, 'nul_moyen': -0.1139, 'p': 0.002}
autotest True autotest · signal : R² +0.907, p 0.001 | bruit : R² -0.107, p 0.355 → ✅
shift A_decale L30 7d -0.2657
quasi constants ['≍', '≡']
courbe 56 sens 72
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short -- tools/sonde_atomes.py tools/sonde_atomes_qwen.py reports/sonde-atomes-3b.json reports/rapport-sonde-atomes-3b.md && echo \"---dernier commit---\" && git log --oneline -1 && echo \"---fichiers modifiés depuis 40  … [213 caractères tronqués]`

  ```
?? reports/rapport-sonde-atomes-3b.md
?? reports/sonde-atomes-3b.json
?? tools/sonde_atomes_qwen.py
---dernier commit---
f79662a9e N6.2c — le seuil Ł3 de rsn_atomes passe de 0,05 (valeur d'avant la mesure) à 0,01 (calibré) ; JSON régénéré, identités inchangées
---fichiers modifiés depuis 40 min (hors work)---
reports/sonde-atomes-3b.json
reports/sonde-atomes-3b-table.json
reports/rapport-sonde-atomes-3b.md
reports/pont-dhatu-v14-fr.json
tools/r21_gist.py
tools/table_14_7_controle.py
tools/sonde_atomes_qwen.py
tools/dhatu_v14_fr.py
tools/memoire_travail.py
tools/memoire_courbe.py
docs/pilotage/en-cours.md
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md
journal/sessions/27c99b10-c57e-4599-a23a-f7b1a54c17a1/rapport.md
journal/sessions/27c99b10-c57e-4599-a23a-f7b1a54c17a1/digest.md
journal/sessions/bbd6969f-0f70-42b2-8951-64d1f2f36d2e/rapport.md
journal/sessions/bbd6969f-0f70-42b2-8951-64d1f2f36d2e/digest.md
journal/sessions/e7dfe34f-d596-4f98-93c2-cad5a92d3b1e/rapport.md
journal/sessions/e7dfe34f-d596-4f98-93c2-cad5a92d3b1e/digest.md
journal/sessions/15fd322f-7e9e-48c0-a970-f36335eb622a/digest.md
[stderr]
… [31 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && stat -c '%y %n' reports/rapport-sonde-atomes-3b.md reports/sonde-atomes-3b.json reports/sonde-atomes-3b-table.json tools/sonde_atomes_qwen.py 2>&1 && echo \"---\" && head -20 reports/sonde-atomes-3b-table.json 2>&1", "description": " … [53 caractères tronqués]`

  ```
2026-12-03 22:46:33.290032490 -0500 reports/rapport-sonde-atomes-3b.md
2026-12-03 22:47:40.956697381 -0500 reports/sonde-atomes-3b.json
2026-12-03 22:45:27.315928977 -0500 reports/sonde-atomes-3b-table.json
2026-12-03 22:46:45.058070762 -0500 tools/sonde_atomes_qwen.py
---
{
 "schema": "drave.sonde-atomes-3b-table",
 "version": 2,
 "date": "2026-12-03",
 "couches": [
  0,
  6,
  12,
  18,
  24,
  30,
  36
 ],
 "tirages": 400,
 "groupes_table": [
  [
   3,
   4
  ],
  [
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la tools/__pycache__/sonde_atomes_qwen* 2>/dev/null; p=$(ls tools/__pycache__/sonde_atomes_qwen*.pyc 2>/dev/null | head -1); if [ -n \"$p\" ]; then rm -v -- \"$p\"; fi; echo \"reste:\"; ls tools/__pycache__/sonde_atomes_qwen* 2>/ … [83 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 34331  3 déc 22:46 tools/__pycache__/sonde_atomes_qwen.cpython-313.pyc
removed 'tools/__pycache__/sonde_atomes_qwen.cpython-313.pyc'
reste:
aucun
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-sonde-atomes-3b.md</path>
<type>file</type>
<content>
1: # La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié
2: 
3: > **Ligne de roadmap** : **N6.2** (les trois mondes) · **Date** : 2026-12-03
4: > **Verdict** : 🟡 **positif au grain grossier, partiel au grain fin.** Les **7 dhātu** agrégés sont décodables linéairement de `z`, aux couches moyennes et profondes, **des deux côtés** : A (EN→EN) R² **+0,216** (nul −0,119, p **0,001**, couche 30) et B (FR→EN) R² **+0,239** (nul −0,118, p **0,001**, couche 30). Les **14 atomes** ne le sont que partiellement : le vecteur complet plafonne à R² **+0,110** (A, couche 0 = embeddings) et **+0,066** (B, couche 6) ; un noyau de 4 atomes est positif aux couches 6–36 dans les deux sondes (⊗, ⊞, ◇, №), ∆ l'est partout et ∃ à presque toutes ; ∼, ↗, ⧖, λ, ≍ et ≡ restent négatifs ou instables, ⊙ et ⊕ par intermittence.
5: > **Ce que cela change** : le nul du natif n'était pas une propriété de `z` en général. Un 3B porte la structure V14 **grossière**, et elle **traverse la traduction** : un chef linéaire `v14` est viable pour les 7 dhātu, pas pour le
… [9320 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path('reports/rapport-sonde-atomes-3b.md')\nt = p.read_text(encoding='utf-8')\nt = t.replace(\"aucune décodabilité positive n'apparaît (p ≥ 0,12 partout, p ≥ 0,62 dès la couche 12).\",\n  … [422 caractères tronqués]`

  ```
95
60:Le décalage tombe **sous** le nul moyen de permutation (−0,118) : c'est un appariement structuré, pas un tirage aléatoire ; aucune décodabilité positive n'apparaît (p ≥ 0,12 partout, p ≥ 0,42 dès la couche 12).
95:47,0 s au total (13,7 s d'inférence), 3,086 G de paramètres en bf16 ; autotest seul : `python tools/sonde_atomes_qwen.py --autotest`.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /home/stephane/Data13TB/stephane/gpu-env/bin/python - <<'PY'\nimport numpy as np, json, glob, os\nz = np.load('work/sonde-3b/z_fra_moyenne_couche30.npy')\nprint('z FR L30', z.shape, z.dtype, 'norme moyenne', float(np.linalg.norm(z, a … [498 caractères tronqués]`

  ```
z FR L30 (30, 2048) float32 norme moyenne 152.43136596679688
Y14 (30, 14) Y7 (30, 7)
articles [1, 2, 3] ... 30 30
npy 30
taille json 69382
  ```

### 🤖 Assistant

⏵ Vérification finale de la CLI, puis envoi du rapport à l'agent parent

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --help | head -25 && echo \"---\" && git status --short -- tools/sonde_atomes.py tools/sonde_atomes_qwen.py | cat && git diff --sta … [109 caractères tronqués]`

  ```
usage: sonde_atomes_qwen.py [-h] [--modele MODELE] [--articles ARTICLES]
                            [--fenetre FENETRE]
                            [--couches COUCHES [COUCHES ...]]
                            [--permutations PERMUTATIONS]
                            [--composantes COMPOSANTES] [--lam LAM]
                            [--json JSON] [--sauver-etats SAUVER_ETATS]
                            [--autotest]

Les 14 atomes V14 sont-ils dans l'état caché de Qwen2.5-3B-Instruct ?

options:
  -h, --help            show this help message and exit
  --modele MODELE
  --articles ARTICLES
  --fenetre FENETRE
  --couches COUCHES [COUCHES ...]
  --permutations PERMUTATIONS
  --composantes COMPOSANTES
  --lam LAM
  --json JSON
  --sauver-etats SAUVER_ETATS
                        dossier des matrices z en .npy (ex. work/sonde-3b/)
  --autotest            contrôle positif et négatif du banc, puis sortie
---
?? tools/sonde_atomes_qwen.py
  ```

- **send_message** `{"agent_id": "633dfc38-d48d-4cdb-8719-4d05b1441f30", "message": "1. **Fait** — les 7 dhātu V14 sont décodables linéairement de `z` de Qwen2.5-3B-Instruct : meilleur R² **+0,239** (couche 30, FR→EN, nul −0,118, p **0,001**, 1 000 permutations) ; les 14 atomes ne le sont que partiellement (meilleur ** … [2080 caractères tronqués]`

  ```
message delivered to agent 633dfc38-d48d-4cdb-8719-4d05b1441f30
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-sonde-atomes-3b.md && stat -c '%y %s %n' reports/rapport-sonde-atomes-3b.md reports/sonde-atomes-3b.json tools/sonde_atomes_qwen.py && sha256sum reports/sonde-atomes-3b.json tools/sonde_atomes_qwen.py reports/ra … [90 caractères tronqués]`

  ```
95 reports/rapport-sonde-atomes-3b.md
2026-12-03 22:48:24.301557093 -0500 10397 reports/rapport-sonde-atomes-3b.md
2026-12-03 22:47:40.956697381 -0500 69382 reports/sonde-atomes-3b.json
2026-12-03 22:46:45.058070762 -0500 23315 tools/sonde_atomes_qwen.py
a8fe5efbbde87a26c986aa2aaff91f6f6e107c3c4d403d0e2dcbf4e8cfcb807a  reports/sonde-
1641aea27edf42ac2605703b1bb18beadab2c250c164e02431afb1efd7ff3591  tools/sonde_at
649f2170560472073913314e19eff86bb946df91d9d9319b4519bcca19533624  reports/rappor
  ```

- **send_message** `{"agent_id": "633dfc38-d48d-4cdb-8719-4d05b1441f30", "message": "Correctif pour la ligne 8 de mon rapport (le backtick double la rendait littérale) — ligne exacte à mettre dans `en-cours`, sans code inline autour :\n\n- **N6.2 (3B)** : les **7 dhātu** V14 sont dans `z` de Qwen2.5-3B (R² +0,239, nul  … [245 caractères tronqués]`

  ```
message delivered to agent 633dfc38-d48d-4cdb-8719-4d05b1441f30
  ```

### 🤖 Assistant

1. **Fait** — les 7 dhātu V14 sont décodables linéairement de `z` de Qwen2.5-3B-Instruct : meilleur R² **+0,239** (couche 30, FR→EN, nul −0,118, p **0,001**, 1 000 permutations) ; les 14 atomes ne le sont que partiellement (meilleur **+0,110**, couche 0, EN→EN) → verdict **positif au grain grossier, partiel au grain fin**.
2. **Fichiers** — `tools/sonde_atomes_qwen.py`, `reports/sonde-atomes-3b.json` (69 Ko), `reports/rapport-sonde-atomes-3b.md` (95 lignes) ; états réanalysables dans `work/sonde-3b/` (30 `.npy`, 30×2048).
3. **Mesure** — `CUDA_VISIBLE_DEVICES=1 /home/stephane/Data13TB/stephane/gpu-env/bin/python tools/sonde_atomes_qwen.py --modele /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1 --articles 30 --fenetre 192 --couches 0 6 12 18 24 30 36 --permutations 1000 --json reports/sonde-atomes-3b.json --sauver-etats work/sonde-3b/` → 56 enregistrements couche×lecture×cible×sonde, 47,0 s, exit 0.
4. **Contrôle négatif** — autotest importé : signal R² **+0,907** (p 0,001), bruit **−0,107** (p 0,355) ; permutation des cibles p = 0,001 ; décalage i+1 à L30 : A **−0,266** (p 0,990), B **−0,205** (p 0,906) pour les 7 dhātu, −0,179 (p 0,913) / −0,133 (p 0,619) pour les 14 atomes → au niveau du nul.
5. **Ce qui pourrait le rendre faux** — n = 30 et k = 6 ACP, 56 tests non corrigés (p plancher 0,001) ; sonde seulement linéaire ; fenêtre 192 octets coupée au dernier espace ; cible = sac lexical (contrôle de paraphrase manquant) ; Qwen Instruct n'est pas le natif.
6. **Limites** — un modèle, un corpus, un instrument (MWE désactivés), une lecture agrégée (`z`), aucune mesure de sortie ; présence linéaire ≠ usage.
7. **Prochaine action** — N6.2b : sonde non linéaire (PLS/forêt) et par token sur `work/sonde-3b/`, puis contrôle de paraphrase.
8. **Diff d'état** — ligne exacte pour `en-cours` : `- **N6.2 (3B)** : les **7 dhātu** V14 sont dans z de Qwen2.5-3B (R² +0,239, nul −0,118, p 0,001, couche 30, FR→EN) mais les **14 atomes** ne le sont que partiellement (+0,110 au mieux, couche 0) — reports/rapport-sonde-atomes-3b.md, reports/sonde-atomes-3b.json.`
9. **Commit** — aucun.
10. **Blocage** — aucun (GPU 0 non touché, `CUDA_VISIBLE_DEVICES=1` uniquement ; 30 articles, pas de repli à 24).

