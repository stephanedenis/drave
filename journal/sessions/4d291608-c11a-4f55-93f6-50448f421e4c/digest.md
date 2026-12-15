# Session DSH — relecture

- identifiant : `4d291608-c11a-4f55-93f6-50448f421e4c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-15 11:04:53
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, docs/pilotage/backlog/, AGENTS.md, journal/, ni aucun commit.

CONTEXTE (A8.3c/d) : sur Qwen2.5-0.5B-Q8_0 coupé à 12 couches, ctx 64, 24 ids, `tools/porte-flux.sh` mode 3 (`--lot`) : lot 1 → PPL 61,9920, lot 2/4 → 60,8135 (écart −1,90 %), identique à 1 et 8 threads. Le lot déplace la PPL à lui seul (sommes réordonnées dans le noyau par lots ; `drave-core/src/main.rs` vers l. 799-812). A8.3 reste opt-in ; la suite notée est « réduire la non-équivalence du lot (ordre de somme déterministe dans le noyau par lots) ou l'assumer comme références distinctes ».

OBJECTIF (timebox 45 min) :
1. Lire `reports/rapport-a83c-lot.md`, `reports/rapport-a83d-lot-threads.md`, `docs/pilotage/backlog/A8.3-defaut.md`, `tools/porte-flux.sh` et le code du chemin par lots dans `drave-core/src/` (`--lot`, forward_lot ou équivalent). Localiser précisément la/les différence(s) d'ordre de somme entre lot 1 et lot 4.
2. Mesurer : lots {1,2,4,8} en f32 (et si pertinent une seconde coupe ou un autre modèle déjà présent) pour caractériser l'écart ; vérifier le déterminisme (deux mesures identiques) et rejouer les contrôles de `porte-flux`.
3. Si une correction raisonnable et sûre est possible (ordre de somme déterministe, accumulation f64 ou alignement du chemin lot sur le chemin jeton sans casser les perfs ni les portes), l'implémenter et mesurer : lot 1 vs lot 4 doivent se rapprocher (idéalement ≤ 0,1 %) ; sinon, ne force pas une correction risquée : documente la décision « assumer deux références par chemin » avec la mesure qui la justifie et le contrôle négatif (ce que la correction aurait dû changer).
4. Livrable : `reports/rapport-a83e-lot.md` + `reports/a83e-lot.json` (mesures, dispositif, contrôle négatif, ce qui pourrait le rendre faux, limites, reproduction). Si tu modifies le code moteur, fournis les preuves `car les portes` : `LOT=1 bash tools/porte-flux.sh`, `LOT=4 bash tools/porte-flux.sh`, `bash tools/porte-n3-moteurs.sh` (au minimum), et signale tout changement de référence à mettre à jour (ne touche pas `docs/pilotage/references-non-regression.md`).

FICHIERS AUTORISÉS (uniquement) : drave-core/src/** (si correction), tools/porte-flux.sh (si nécessaire), reports/rapport-a83e-lot.md, reports/a83e-lot.json. Rien d'autre. Timebox 45 min.

RAPPORT FINAL (10 lignes, pas de logs) : 1 fait + chiffres ; 2 fichiers ; 3 commandes+preuves ; 4 contrôle négatif ; 5 ce qui pourrait le rendre faux ; 6 limites ; 7 prochaine action ; 8 diff d'état suggéré ; 9 commit (aucun) ; 10 blocage nommé ou aucun.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture des rapports, du backlog et du script de porte

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls reports/ | grep -E 'a83' && wc -l reports/rapport-a83c-lot.md reports/rapport-a83d-lot-threads.md docs/pilotage/backlog/A8.3-defaut.md tools/porte-flux.sh", "description": "Check  … [35 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/banc_palier1_critere_v3.py
?? reports/palier1-critere-v3.json
s/v7
a83a-coupe.json
a83a-flux.json
a83a-pont.json
a83b-decision.json
a83b-lot.json
a83b-regimes.json
a83c-ctx.json
a83c-lot.json
a83-defaut.json
a83d-lot-threads.json
rapport-a83a-coupe.md
rapport-a83a-flux.md
rapport-a83a-pont.md
rapport-a83b-decision.md
rapport-a83b-lot.md
rapport-a83b-regimes.md
rapport-a83c-ctx.md
rapport-a83c-lot.md
rapport-a83-defaut.md
rapport-a83d-lot-threads.md
   80 reports/rapport-a83c-lot.md
   59 reports/rapport-a83d-lot-threads.md
   60 docs/pilotage/backlog/A8.3-defaut.md
  153 tools/porte-flux.sh
  352 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83c-lot.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83d-lot-threads.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A8.3-defaut.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83c-lot.md</path>
<type>file</type>
<content>
1: # A8.3c — le lot n'est pas neutre : la « non-monotonie » du KV était un effet de chemin
2: 
3: > **Ligne de roadmap** : A8.3 (suite d'A8.3b) · **Date** : 2026-10-29 · **Verdict** : ✅
4: > **expliqué** — le régime du KV a un effet **cohérent sur chaque chemin** : **−5,9 %** sur le
5: > chemin jeton par jeton, **+3,2 %** sur le chemin par lots. La « non-monotonie » d'A8.3b
6: > n'était pas la règle : c'étaient **deux chemins différents**, et le lot déplace à lui seul la
7: > PPL de **1,90 %** (61,9920 à lot 1 contre 60,8135 à lot ≥ 2, en f32).
8: >
9: > **Dispositif** : `porte-flux`, mode 3 (`--lot`), deux régimes de KV (f32 ; mélange 1 % par
10: > `DRAVE_PERTE_MAX=1`), trois lots (1, 2, 4) ; Qwen2.5-0.5B-Q8_0, GPU ; JSON
11: > [`a83c-lot.json`](a83c-lot.json) ; suite d'[A8.3](rapport-a83-defaut.md) et
12: > [A8.3b](rapport-a83b-regimes.md).
13: 
14: ## La question
15: 
16: A8.3b a montré que le mélange KV « améliore » le mode 0 (−5,9 %) et « dégrade » le mode 3
17: (+3,2 %) — un signe qui n'est pas celui d'une quantification. D'où vient-il : de la règle, du
18: nom
… [3443 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83d-lot-threads.md</path>
<type>file</type>
<content>
1: # A8.3d — le lot n'est pas les threads : l'écart de 1,90 % survit à 1 thread
2: 
3: > **Ligne de roadmap** : A8.3 (suite d'A8.3c) · **Date** : 2026-10-30 · **Verdict** : ✅
4: > **condition affinée** — l'écart de PPL entre lot 1 et lot 4 (**1,90 %**) est **le même à 1 et à
5: > 8 threads**. Ce n'est donc pas le pool de threads : c'est le **noyau par lots** lui-même.
6: >
7: > **Dispositif** : `tools/porte-flux.sh` (mode 3, `--lot`), quatre réglages `THREADS` 1/8 ×
8: > `LOT` 1/4, Qwen2.5-0.5B-Q8_0, 24 ids, ctx 64 ; JSON
9: > [`a83d-lot-threads.json`](a83d-lot-threads.json).
10: 
11: ## La question
12: 
13: A8.3c a montré que le lot déplace la PPL à lui seul : **61,9920** au lot 1 contre **60,8135** au lot
14: ≥ 2 (−1,90 %), et l'a attribué aux « sommes réordonnées ». Deux causes restaient possibles : le
15: **pool de threads** (8 par défaut) ou le **noyau par lots** (sommes par bloc). Passer à **1 thread**
16: sépare les deux.
17: 
18: ## Ce qui est mesuré
19: 
20: | threads | lot 1 | lot 4 | écart |
21: |---:|---:|---:|---:|
22: | **8** | **61,9920** | **6
… [2238 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A8.3-defaut.md</path>
<type>file</type>
<content>
1: # A8.3 — Passer la règle place+perte par défaut
2: 
3: > **Statut** : mesurée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A8.0
4: > **Ligne de roadmap** : A8.3 · **Fiches de résultat** :
5: > [`a83-defaut`](../../../reports/rapport-a83-defaut.md) et
6: > [`a83b-regimes`](../../../reports/rapport-a83b-regimes.md).
7: > **Résumé** : décider si `DRAVE_PERTE_MAX` devient le défaut ; la mesure dit **non**, pas
8: > encore.
9: 
10: ## Le besoin
11: 
12: La règle choisit la précision du KV par couche selon la perte mesurée. Elle payait (+0,03 %
13: sur les dernières couches) et rendait le choix de la main. La passer par défaut ferait
14: bénéficier tout le monde de l'int8 tardif — à condition de ne pas déplacer les chiffres.
15: 
16: ## L'état
17: 
18: **Mesurée négative** — le défaut déplace les portes épinglées de **−5,9 % à +19,5 %** ; trois
19: régimes sont reproductibles (f32, mélange tardif 1 %, int8 partout), et le **mélange** est un
20: troisième point : il **améliore deux mesures sur trois** et dégrade le mode de lot. La cause du
21: signe
… [1581 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de porte-flux.sh et localisation du chemin par lots

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # Porte du DÉCOUPAGE : deux nœuds, un petit modèle, cinq modes de flux.
3: #
4: # Pourquoi elle existe : le défaut de la `pre` reçue (sprint 13) a vécu jusqu'à
5: # ce qu'on compare des tenseurs à la main sur un modèle de 365 Go et quatre
6: # minutes par passe. Aucune porte ne couvrait un COUPLE DE NŒUDS ; celle-ci le
7: # fait en quelques secondes, sur Qwen2.5-0.5B, et elle attrape trois familles de
8: # défauts d'un coup :
9: #   · la couture (l'état rendu par le second nœud doit être celui de la passe
10: #     complète — pour les modes exacts, au bit près) ;
11: #   · le cadriciel de flux lui-même (en-tête, mode, compte `np`, positions) ;
12: #   · l'accord entre les modes (un mode avec perte ne doit pas coûter plus que
13: #     son codec).
14: #
15: # Les modes 0 (f32 dense), 1 et 3 (lot dense) sont EXACTS : écart attendu 0,00e0.
16: # Les modes 2 et 4 passent par le codec quantifié (indices par écarts, valeurs i8,
17: # une échelle par bloc de 32 canaux) : leur écart est une perte assumée, et la
18: # porte vérifie qu'il reste sous un plafond mesuré
… [7328 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls drave-core/src/ && grep -rn \"lot\" drave-core/src/ --include=*.rs | head -80", "description": "List source files and grep for lot logic"}`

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
liste_h.rs
list.rs
main.rs
materiel.rs
model.rs
mrope.rs
native.rs
placement.rs
rsn.rs
sha256.rs
tokenizer.rs
topologie.rs
trace_globale.rs
drave-core/src/list.rs:392:    /// mais depuis nos flottants. À qualité de quantification, c'est ce que
drave-core/src/list.rs:922:    /// activations, et une seule multiplication flottante applique `d × sc`.
drave-core/src/list.rs:1030:    /// Le format stocke des flottants, mais ses huit magnitudes sont
drave-core/src/list.rs:1280:    /// l'échelle flottante par bloc — la conversion en flottant ne coûte donc
drave-core/src/engram.rs:127:    /// dans un seul lot (le cas du préremplissage) suffit : le palier
drave-core/src/kimi_k3.rs:379:        // lot. Ici les jetons sont traités un par un, donc la couche 0 empile
drave-core/src/kimi_k3.rs:697:/// puis somme en flottant : mêmes poids, ordre et arithmétique différents. Il est
drave-core/src/kimi_k3.rs:772:    /// Un jeton. Délègue au chemin par lots avec un lot de un — il n'y a qu'une
drave-core/src/kimi_k3.rs:775:        let mut v = self.avant_lot(std::slice::from_ref(&cur.to_vec()))?;
drave-core/
… [7358 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du chemin par lots dans main.rs et engine.rs

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"lot\" drave-core/src/main.rs | head -100 && echo ---- && sed -n '680,860p' drave-core/src/engine.rs", "description": "Inspect lot handling in main.rs and engine.rs"}`

  ```
691:    // …mais PAS si la topologie est là pour DÉCRIRE une exécution : le pilote
761:    if opt.gpu_banc_lot { run_gpu_banc_lot(opt); return; }
762:    if opt.gpu_banc_lot_dp4a { run_gpu_banc_lot_dp4a(opt); return; }
1180:    println!("[options] fenêtre {} · motif {} · seuil push {} · lot {} · ffn_gain {:?} · hebb {}",
1181:             mdl.attn_window, mdl.swa_pattern, mdl.seuil_push, mdl.lot,
1194:    // `--lot N > 1` n'est PAS une simple affaire de vitesse : le chemin par lots
1200:    // ici, une fois, plutôt que de laisser croire que le lot est neutre.
1201:    if mdl.lot > 1 {
1202:        println!("[options] lot {} : le préremplissage par lots n'est PAS identique bit à bit \
1206:change : ×1,58 mesuré de lot 1 à lot 192 (invite de 192 jetons, 16 fils).",
1207:                 mdl.lot);
1233:        } else if mdl.lot > 1 {
1234:            "inactif en mode lot : l'attention par lots est DENSE"
1268:    infer: bool, ppl: bool, plan: bool, tokenize: bool, gpu_banc: bool, gpu_banc_lot: bool, gpu_banc_lot_dp4a: bool, k3_essai: bool,
1408:    /// Phase 3 : pilote qui répartit le calcul sur un nœud distant (hôte:port).
1410:    /// Nombre de couches gardées en local par le pilote
… [15225 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '760,840p' drave-core/src/main.rs && echo ==== && sed -n '930,1035p' drave-core/src/engine.rs", "description": "Read main.rs lot docs and engine test"}`

  ```
if opt.gpu_banc { run_gpu_banc(opt); return; }
    if opt.gpu_banc_lot { run_gpu_banc_lot(opt); return; }
    if opt.gpu_banc_lot_dp4a { run_gpu_banc_lot_dp4a(opt); return; }
    if opt.k3_essai { run_k3_essai(opt.couches); return; }
    if opt.plan { run_plan(opt); return; }
    if opt.tokenize { run_tokenize(opt); return; }
    if opt.ppl { run_ppl(opt); return; }
    if opt.infer { run_infer(opt); return; }
    let path = &args[1];
    let mut matrix = "blk.0.ffn_gate.weight".to_string();
    // Par défaut : les cœurs PHYSIQUES, pas les threads logiques. Mesuré au banc
    // sur 20 cœurs / 40 threads : 18 threads = 22,6 Go/s, 20 = 18,7 (bruité),
    // 15 = 19,9, 10 = 14,3. Le `× 3/4` d'avant visait à laisser un quart des CPU
    // au système, mais il comptait les threads logiques : il donnait 30 fils sur
    // 20 cœurs. Prendre les 20 cœurs laisse de toute façon leurs 20 hyperthreads
    // au système, et l'attente active de la barrière ne tolère aucune
    // sursouscription (mesuré : ×1,3 de perte à 40+1 threads sur 40 CPU).
    let cpu = engine::coeurs_physiques();
    let mut n_threads = cpu.max(1);
    // Pas de 2 SEULEMENT devant un drapeau qui prend une valeur : un pa
… [7372 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de forward_lot et du noyau gemm dans le code

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"forward_lot\\|logits_lot\\|fn forward\\|gemm_dense_i8\\|matvec_dense_i8\\|MODE_LOT\\|lot\\b\" drave-core/src/model.rs | head -120", "description": "Locate forward_lot and lot paths in model.rs"}`

  ```
27:/// implémentation partagée par le jeton seul et le lot (voir [`router`]).
382:/// par le jeton seul ET par le lot.
3000:    /// États imposés pour un LOT entier (`forward_lot`) : `t × hidden`, aplati.
3006:    pub emb_imposee_lot: Option<Vec<f32>>,
3118:    /// Taille du lot de PRÉREMPLISSAGE en inférence (1 = jeton par jeton).
3121:    pub lot: usize,
3669:        // dernière. Mesuré : `--ppl-reparti --ids 300 --ctx 256 --lot 8` →
3874:/// Un seul message pour `--attn-topk` ignoré en mode lot (voir `forward_lot`).
5152:            emb_imposee: None, emb_imposee_lot: None, lot: 1,
5311:            let y = pool.matvec_dense_i8(d, &xd, sx);
6076:    /// matrice-matrice pour le lot, donc chaque ligne de poids n'est lue qu'une
6082:    /// en lot. Les modèles à experts retombent sur le chemin jeton par jeton :
6084:    pub fn forward_lot(&mut self, toks: &[u32], pos0: usize) -> Vec<Vec<f32>> {
6087:        // additionné au lieu d'être remélangé. Un `--lot 8` sur V4-Flash ou V4.1
6090:        // (Vérifié le 02/10 : `grep -c hc` dans le corps de `forward_lot` = 0.)
6093:résidu y est additionné au lieu d'être remélangé par `hc_post`) — utilisez `--lot 1`, ou \
6094:implémentez-le. Le 
… [5153 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"mode == 5\\|mode == 6\\|mode == 3\\|match mode\\|5 =>\\|6 =>\" drave-core/src/engine.rs | head -60", "description": "Find pool worker dispatch for gemm modes"}`

  ```
486:                    if mode == 5 || mode == 6 {
503:                        if mode == 5 {
558:                    if mode == 3 {
626:                        match mode {
  ```

### 🤖 Assistant

⏵ Lecture des noyaux gemm/matvec et du dispatch worker

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,220p' drave-core/src/engine.rs", "description": "Read engine.rs top kernels"}`

  ```
//! Moteur d'exécution par événements — version optimisée (4 optimisations).
//!
//! 1. **Réduction incrémentale** : chaque worker ne remet à zéro que les
//!    destinations qu'il a touchées, et le demandeur ne réduit que la fenêtre
//!    utile. Fini le memset de 114 Ko (16 × 896 × 8 o) par appel.
//! 2. **Traitement par blocs + décodage SWAR** : les écarts d'un octet sont
//!    décodés 8 à la fois dans un mot de 64 bits (`word & 0x8080…` = test
//!    vectoriel), et l'accumulation se fait sans contrôle de borne.
//! 3. **Vecteur d'activation creux explicite** (`SparseVec`) : indices et valeurs
//!    contigus, plus aucun test de zéro ni accès indirect au tableau dense.
//! 4. **Listes fusionnées** (`FusedSign`) : une seule liste triée par destination
//!    au lieu de deux (+, −) — l'accès à l'accumulateur devient **monotone**.
//!
//! Barrière par *spin* (atomiques) au lieu de canaux : le coût fixe d'un appel
//! passe de quelques dizaines de microsecondes à quelques microsecondes.

use crate::list::{DenseQ4, DenseQ8, FusedSign, PushMat, SignedDelta, BLOC_Q4};
use std::sync::atomic::{AtomicBool, AtomicPtr, AtomicUsize, Ordering};
use std::sync::Arc;

// -----------------------
… [7151 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '220,680p' drave-core/src/engine.rs", "description": "Read engine Pool worker loop"}`

  ```
tuile_lot: AtomicUsize,
    /// Workers tués par une panique. Sans ce compteur, le fil principal
    /// tournait indéfiniment sur `done` : un `index out of bounds` chez un
    /// worker se manifestait par un blocage muet de tout le programme
    /// (constaté : 10 minutes d'attente active au lieu d'une erreur).
    morts: AtomicUsize,
    stop: AtomicBool,
    lists: AtomicPtr<FusedSign>,
    delta: AtomicPtr<SignedDelta>,
    push: AtomicPtr<PushMat>,
    dense: AtomicPtr<DenseQ8>,
    dense4: AtomicPtr<DenseQ4>,
    /// activation dense pour le mode 3 (produit scalaire par ligne de sortie)
    xv: AtomicPtr<i32>,
    /// Lot d'activations du produit matrice-matrice (modes 5 et 6).
    gx: AtomicPtr<i32>,
    /// Mêmes activations en i16 et leurs sommes par bloc (mode 6).
    gx16: AtomicPtr<i16>,
    /// Sommes par bloc de chaque jeton du lot. Attention : c'est un pointeur
    /// FIN vers le premier `Vec<i32>`, pas vers la tranche — stocker le pointeur
    /// de tranche (gras) dans un `AtomicPtr<Vec<...>>` le faisait relire comme un
    /// `Vec<Vec<i32>>` fantôme dont la longueur était celle du PREMIER jeton
    /// (90 blocs au lieu de 128 jetons) : d'où un « index out of b
… [24101 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Comparaison des parenthèses et des noyaux DenseQ8

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"struct DenseQ8\\|impl DenseQ8\\|fn dot_q8_source\\|fn dot_blocs\\|fn dot_chunked\\|fn matvec_dense_i8\\|fn quant\" drave-core/src/list.rs drave-core/src/model.rs drave-core/src/engine.rs | head -60", "description": "Locate  … [34 caractères tronqués]`

  ```
drave-core/src/list.rs:352:pub struct DenseQ8 {
drave-core/src/list.rs:371:impl DenseQ8 {
drave-core/src/list.rs:421:    pub fn dot_blocs(&self, o: usize, x: &[i32]) -> f32 {
drave-core/src/list.rs:448:    pub fn dot_q8_source(&self, o: usize, x: &[i32]) -> f32 {
drave-core/src/list.rs:485:    pub fn dot_chunked(&self, o: usize, x: &[i32]) -> i64 {
drave-core/src/model.rs:5172:    fn quant_scratch(x: &[f32], levels: f32, thresh: f32, topk: usize, renorm: bool,
drave-core/src/engine.rs:690:    pub fn matvec_dense_i8(&mut self, d: &DenseQ8, x: &[i32], sx: f32) -> Vec<f32> {
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '6084,6220p' drave-core/src/model.rs", "description": "Read forward_lot start"}`

  ```
pub fn forward_lot(&mut self, toks: &[u32], pos0: usize) -> Vec<Vec<f32>> {
        // **Le chemin par lots ne porte PAS les hyper-connexions** : son corps
        // n'a aucune occurrence de `hc_*`, et l'état résiduel y est donc
        // additionné au lieu d'être remélangé. Un `--lot 8` sur V4-Flash ou V4.1
        // calculait donc un AUTRE modèle, sans un mot — le pire cas du dépôt.
        // On refuse, au lieu de rendre un chiffre faux qui a l'air d'un chiffre.
        // (Vérifié le 02/10 : `grep -c hc` dans le corps de `forward_lot` = 0.)
        if self.hc.is_some() && toks.len() > 1 {
            panic!("chemin par LOTS et hyper-connexions : ce chemin n'est pas porté (le \
résidu y est additionné au lieu d'être remélangé par `hc_post`) — utilisez `--lot 1`, ou \
implémentez-le. Le lot n'est pas neutre ici : il change le modèle");
        }
        // Modèle MLA : le chemin par lots ne connaît que Q/K/V denses. On
        // repasse par le jeton seul, qui porte la MLA et le cache latent. Le
        // préremplissage par lots perd son intérêt sur ces modèles — c'est dit
        // ici plutôt que découvert par un panic « projection sans format ».
        if self.mla.is_some
… [6282 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '340,530p' drave-core/src/list.rs", "description": "Read DenseQ8 dot implementations"}`

  ```
/// Origine des poids d'une matrice int8 dense.
#[derive(Clone, Copy, PartialEq, Eq)]
pub enum Source8 {
    /// Construite par nous : **une échelle par ligne** (historique).
    Propre,
    /// Construite par nous : **une échelle par bloc de 32**, comme Q8_0. C'est
    /// l'hypothèse à tester — le 6 bits gagne peut-être grâce à ses échelles
    /// fines et non grâce à ses deux bits de plus.
    PropreBloc,
    Q8_0,
}

pub struct DenseQ8 {
    pub n_in: usize,
    pub n_out: usize,
    pub q: Vec<i8>,        // n_out × n_in — vide si `src == Q8_0`
    pub scale: Vec<f32>,   // une par sortie — vide si `src == Q8_0`
    /// `Q8_0` : les blocs sont lus **en place** dans le fichier (34 octets par
    /// bloc de 32 : une échelle f16 puis trente-deux niveaux signés). Aucune
    /// copie, et l'échelle est celle du fichier — donc plus fidèle que la
    /// nôtre, qui est unique par ligne.
    pub src: Source8,
    /// Échelles par bloc de 32 (une par ligne × n_in/32), pour `PropreBloc`.
    pub scb: Vec<f32>,
    pub base: *const u8,
    pub nb_ligne: usize,
}

unsafe impl Send for DenseQ8 {}
unsafe impl Sync for DenseQ8 {}

impl DenseQ8 {
    pub fn build(w: &[f32], n_out: usize, n_
… [7089 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '6220,6710p' drave-core/src/model.rs", "description": "Read forward_lot body"}`

  ```
for l in self.couche_debut..self.couche_fin {
            let t_couche = Instant::now();
            let lay = &self.layers[l];
            // 1. norme d'entrée du lot
            for i in 0..t {
                let r = &x[i * h..(i + 1) * h];
                Self::rmsnorm(r, &lay.attn_norm, self.cfg.eps, &mut hn[i * h..(i + 1) * h]);
            }
            quantifier(&hn, &mut xi, &mut sx, self.act_levels, self.act_thresh);
            Self::flux_lot(&mut self.trace, &mut self.flux_force, j0,
                           0, l, t, &mut xi, &mut sx, h);
            let t_proj = Instant::now();
            // 2. q, k, v : un produit matrice-matrice chacun. Trois tampons
            //    DISTINCTS (un `y` partagé avec un pas par projection mélangeait
            //    les sorties : mesuré, une perplexité de 1,6 million).
            let nq = nh * hd;
            let nk = nkv * hd;
            for (pj, dst, taille) in [(&lay.wq, &mut qa, nq),
                                      (&lay.wk, &mut ka, nk),
                                      (&lay.wv, &mut va, nk)] {
                if let Some(c) = pj.creux.as_ref() {
                    // CHEMIN PAR LOTS, FORME CREUSE : le même par
… [27214 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du chemin jeton par jeton (forward, matvec, quant_scratch)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '5140,5340p' drave-core/src/model.rs", "description": "Read quant_scratch and matvec helper"}`

  ```
Some(CacheExpertsRam::nouveau(1 << 30))
                } else { match std::env::var("DRAVE_EXPERTS_RAM").ok()
                            .and_then(|v| v.parse::<usize>().ok()) {
                Some(mo) if mo > 0 => {
                    println!("[experts] cache RAM des experts : {mo} Mo — ATTENTION, mesuré \
PLUS LENT que le cache de pages du noyau (ctx 32 : +4 % à 4 Go, +21 % à 32 Go ; voir \
`CacheExpertsRam`). Aucun octet du calcul ne change, mais le temps, si.");
                    Some(CacheExpertsRam::nouveau(mo << 20))
                }
                _ => None,
            } },
            mla, mla_cache, jeton_trace: 0, trace: None, flux_force: None,
            emb_imposee: None, emb_imposee_lot: None, lot: 1,
            patch: None, ffn_gain: None, hebb: None, hebb_diff: None,
            fusion_etat: None, fusion_alpha: 1.0, fusion_pos: usize::MAX,
            etat_sortie: None,
        }
    }

    // ----------------------------------------------------------------------- //
    // Briques de calcul
    // ----------------------------------------------------------------------- //

    /// Quantifie un vecteur (une échelle pour tout le vecteur).
    #[inline]
   
… [9624 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '7632,8100p' drave-core/src/model.rs", "description": "Read forward single-token body part 1"}`

  ```
pub fn forward(&mut self, tok: u32, pos: usize) -> Vec<f32> {
        assert!(pos < self.ctx, "contexte dépassé ({pos} ≥ {})", self.ctx);
        self.jeton_trace += 1;
        // lus AVANT l'emprunt destructuré : la parcimonie par projection
        let tkp = self.act_topk_proj;
        let tkg = self.act_topk;
        let tk = |p: usize| if tkp[p] > 0 { tkp[p] } else { tkg };
        // Lus AVANT l'emprunt destructuré (comme la parcimonie par projection).
        let largeur_profil = self.cfg.ffn.max(self.cfg.ffn_exp);
        // Fils à donner à la déquantification des experts IQ. Lus avant
        // l'emprunt destructuré, comme le reste.
        // Fils pour la déquantification des experts **sans noyau** (grilles Q2_K
        // & co, c'est-à-dire tous les experts de V4.1). Ils étaient BORNÉS à 8
        // sur une machine qui en a 20 : mesuré au bloc 17, ce chemin de
        // déquantification est **borné par le calcul** (deux passes identiques,
        // la seconde trouvant 12 Go d'experts dans le cache de pages, donnent le
        // même temps à 0,1 s près) — un fil en plus est donc un gain direct, et
        // le découpage par lignes le rend identique au bit près.
     
… [28420 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la suite de forward() : attention et FFN

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '8100,8620p' drave-core/src/model.rs", "description": "Read forward single-token attention and FFN"}`

  ```
}
                let tr = Instant::now();
                match cfg.yarn {
                    Some((f, bf, bl, orig, ms)) => {
                        Self::rope_yarn(&mut q, nh, hd, pos, cfg.rope_base, f, bf, bl, orig, ms, cfg.n_rot);
                        Self::rope_yarn(&mut k, nkv, hd, pos, cfg.rope_base, f, bf, bl, orig, ms, cfg.n_rot);
                    }
                    None => {
                        Self::rope(&mut q, nh, hd, pos, cfg.rope_base, cfg.n_rot);
                        Self::rope(&mut k, nkv, hd, pos, cfg.rope_base, cfg.n_rot);
                    }
                }
                if self.qk_topk > 0 {
                    Self::creuse_tetes(&mut q, nh, hd, self.qk_topk);
                    Self::creuse_tetes(&mut k, nkv, hd, self.qk_topk);
                }
                let d_rope = tr.elapsed().as_secs_f64();
                self.prof[1] += d_rope;
                if let Some(c) = self.chrono_couches.as_mut() { c[l][1] += d_rope; }
                // écriture du cache KV à la position courante
                {
                    let kvc = &mut kv[l];
                    for hh in 0..nkv {
                        kvc.ecrire(hh, pos, &k[hh * 
… [31366 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '8620,9010p' drave-core/src/model.rs", "description": "Read forward FFN/tail and logits_lot"}`

  ```
// `e` n'est pas forcément dans ce nœud.
                    let Some((kexp, loc)) = moe.ou(e) else { continue; };
                    // A6.2 #2 : le flux d'experts que le CALCUL traverse (pas le disque :
                    // les pages peuvent être en cache). Un expert = gate + up + down.
                    if COMPTE_EXPERTS.load(std::sync::atomic::Ordering::Relaxed) {
                        let o = moe.gate[kexp].octets_expert()
                              + moe.up[kexp].octets_expert()
                              + moe.down[kexp].octets_expert();
                        EXPERTS_OCTETS.fetch_add(o as u64, std::sync::atomic::Ordering::Relaxed);
                        EXPERTS_LECTURES.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                    }
                    // ---- experts MXFP4 sur le GPU ----
                    // Le noyau MXFP4 est BIT À BIT identique au chemin CPU
                    // (écart mesuré 0,00e0 sur un expert) : seule la vitesse
                    // change, la perplexité ne peut pas bouger. Les poids
                    // montent une fois et restent (cache LRU), sinon on
                    // repasserait 4,4 Mo sur le bus à chaque j
… [21999 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la boucle --ppl-reparti et du choix des chemins

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '5400,5670p' drave-core/src/main.rs", "description": "Read ppl-reparti pilot loop"}`

  ```
{
        let b = bus.lock().unwrap();
        if !b.est_neutre() {
            println!("[bus] canaux actifs : {} · gain de région appliqué à la région locale",
                     b.canaux().iter().map(|(k, v)| format!("{k}={v}")).collect::<Vec<_>>().join(" "));
        }
    }
    // C12 : la trace globale — créée ici, écrite (ou vérifiée) à la fin.
    let mut trace = trace_globale::TraceGlobale::nouvelle();
    let (debut_pair, fin_pair) = if tp_fin > 0 {
        (tp_debut, tp_fin + 1)
    } else {
        (couches_locales, n_layer)
    };
    // `--lot T` : préremplissage par LOTS sur le fil. La référence locale est
    // alors calculée avec le MÊME découpage — sinon l'écart mesurerait la
    // différence entre deux ordres de sommation, pas celle du découpage.
    let lot = opt.lot.max(1);
    let mut mdl = model::Model::load(&chemin,
                                     ctx, fils(&opt), true, opt.keep, false, 0, 0);
    appliquer_quantification(&mut mdl, &opt);

    // C2/E4 : le gain de la FFN. Il était câblé dans `run_infer` et `run_ppl`, et PAS ici :
    // dans le chemin RÉPARTI, `--ffn-gain` ne faisait donc RIEN, en silence — mesuré :
    // 42,5477 avec et sans le d
… [13557 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '8900,8965p' drave-core/src/model.rs && grep -n \"fn logits\\b\\|fn logits(\" drave-core/src/model.rs", "description": "Read logits_lot and locate logits"}`

  ```
}
            x = z;
        }
        Self::capturer_etat(etat_sortie, pos, &x);
        // La position est un CHOIX, et il compte : injecter à chaque jeton de la
        // question perturbe aussi la question. On rappelle un souvenir au moment de
        // répondre, et c'est ce que `--fusion-pos` permet de dire.
        let injecter = self.fusion_pos == usize::MAX || self.fusion_pos == pos;
        if let Some(f) = self.fusion_etat.as_ref().filter(|_| injecter) {
            if f.len() != x.len() {
                panic!("fusion : l'état injecté a {} valeurs, le modèle en attend {} — \
refuser vaut mieux qu'injecter un vecteur tronqué ou débordant", f.len(), x.len());
            }
            let a = self.fusion_alpha;
            if a != 0.0 {
                // Trace de mise au point : la greffe d'état est invisible autrement —
                // un poids énorme qui ne change rien veut dire que l'injection n'a pas
                // lieu, et il faut pouvoir le distinguer d'un effet trop faible.
                if std::env::var("DRAVE_DEBUG_FUSION").is_ok() {
                    let nx: f32 = x.iter().map(|v| v * v).sum::<f32>().sqrt();
                    let nf: f32 = f.iter
… [2424 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du chemin GPU des projections et de logits()

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"\\.gpu\\b\\|gpu:\\|charger_gpu\\|ProjGpu\\|proj_gpu\\|instance()\" drave-core/src/model.rs drave-core/src/gpu.rs drave-core/src/main.rs | head -80", "description": "Check GPU projection path usage"}`

  ```
drave-core/src/model.rs:771:    pub gpu: Option<crate::gpu::MatriceGpu>,
drave-core/src/model.rs:1864:        Proj { gpu: None, m: None, m_paresseux: std::sync::OnceLock::new(), nom_push: None,
drave-core/src/model.rs:1886:            return Proj { gpu: None, m: None, m_paresseux: std::sync::OnceLock::new(),
drave-core/src/model.rs:1967:        let gpu = match (&d, crate::gpu::instance()) {
drave-core/src/model.rs:1993:    cartes: std::collections::HashMap<(usize, usize), (crate::gpu::MatriceGpu,
drave-core/src/model.rs:1994:                                                       crate::gpu::MatriceGpu,
drave-core/src/model.rs:1995:                                                       crate::gpu::MatriceGpu, u64)>,
drave-core/src/model.rs:2010:    libres: Vec<crate::gpu::MatriceGpu>,
drave-core/src/model.rs:2029:    fn monter(&mut self, machine: &crate::gpu::Gpu, blocs: &[u8], n_out: usize, nb: usize)
drave-core/src/model.rs:2030:        -> Option<crate::gpu::MatriceGpu> {
drave-core/src/model.rs:2046:    fn obtenir<'a>(&'a mut self, machine: &crate::gpu::Gpu, l: usize, e: usize,
drave-core/src/model.rs:2048:        -> Option<(&'a crate::gpu::MatriceGpu, &'a crate::gpu::MatriceGpu,
… [3191 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '9300,9420p' drave-core/src/model.rs && echo ==== && sed -n '5670,5790p' drave-core/src/main.rs", "description": "Read logits and the lot=1 split path"}`

  ```
pub fn logits(&mut self, h: &[f32]) -> Vec<f32> {
        let mut scratch = Vec::with_capacity(h.len());
        let (sv, sx) = match Self::quant_scratch(h, self.act_levels, self.act_thresh,
                                                self.act_topk, self.act_renorm, &mut scratch) {
            Some(v) => v,
            None => return vec![0f32; self.cfg.vocab],
        };
        // La tête est la plus grosse matrice du modèle et elle est TOUJOURS
        // dense : la compter dans « partagé » est ce qui explique qu'un petit
        // modèle ait un flux partagé énorme (Qwen 0.5B : 136 M paires pour la
        // seule tête, contre 313 M pour ses 24 FFN).
        self.paires[2] += (h.len() as u64) * (self.cfg.vocab as u64);
        // Chemin GPU : les poids de la tête sont déjà en mémoire vidéo ; seules
        // les activations montent et les logits descendent.
        if self.tete_gpu.is_some() {
            let mut xd = vec![0i32; h.len()];
            for (&i, &v) in sv.idx.iter().zip(sv.val.iter()) { xd[i as usize] = v; }
            if let Some(y) = self.logits_gpu(&xd, sx) { return y; }
        }
        // Tête 4 bits : chemin DIRECT par tranches de vocabulaire, comme 
… [11373 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du chargement des projections (dense, GPU, Q8_0)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1830,1995p' drave-core/src/model.rs", "description": "Read projection loading and GPU assignment"}`

  ```
/// L'hypothèse testée : si le 6 bits bat notre int8, c'est peut-être grâce à ses
/// échelles par bloc de 32 et non grâce à ses deux bits supplémentaires.
fn construire_q8(w: &[f32], n_out: usize, n_in: usize) -> DenseQ8 {
    if std::env::var("DRAVE_Q8_BLOCS").is_ok() && n_in % 32 == 0 {
        DenseQ8::build_blocs(w, n_out, n_in)
    } else {
        DenseQ8::build(w, n_out, n_in)
    }
}

impl Proj {
    /// La plage **mmappée** de cette projection : `(adresse, octets)`, ou `None` si les
    /// poids sont propres (calculés) ou déjà en RAM.
    ///
    /// Sert à la prélecture de la couche suivante (S4) : ce sont les lectures que la
    /// passe paie le plus cher, et elles sont connues d'avance — aucun routage ne les
    /// conditionne.
    pub fn plage(&self) -> Option<(usize, usize)> {
        if let Some(d8) = self.d.as_ref() {
            if !d8.base.is_null() && d8.nb_ligne > 0 {
                return Some((d8.base as usize, d8.n_out * d8.nb_ligne));
            }
        }
        if let Some(d4) = self.q4.as_ref() {
            if !d4.base.is_null() && d4.nb_ligne > 0 {
                return Some((d4.base as usize, d4.n_out * d4.nb_ligne));
            }
        }
 
… [8456 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn proj\\|pub fn proj\\|f_proj_lot\\|proj_k8\\|MatriceGpu\" drave-core/src/gpu.rs | head -50", "description": "Inspect GPU proj kernel"}`

  ```
74:pub struct MatriceGpu {
160:    f_proj_lot: *mut c_void,
162:    f_proj_lot_dp4a: *mut c_void,
275:            let mut f_proj_lot_dp4a: *mut c_void = std::ptr::null_mut();
276:            let rc = cuModuleGetFunction(&mut f_proj_lot_dp4a, module, nom_pld.as_ptr());
283:            let mut f_proj_lot: *mut c_void = std::ptr::null_mut();
284:            let rc = cuModuleGetFunction(&mut f_proj_lot, module, nom_pl.as_ptr());
369:            Some(Gpu { ctx, module, f_tete, f_proj, f_tete_warp, f_proj_warp, f_tete_lot, f_proj_lot, f_tete_lot_dp4a, f_proj_lot_dp4a,
383:    pub fn charger_tete(&self, blocs: &[u8], n_out: usize, _n_in: usize, nb: usize) -> Option<MatriceGpu> {
401:            Some(MatriceGpu { poids, x_dev, out_dev, n_out, nb, octets_poids })
407:    pub fn charger_lot(&self, blocs: &[u8], n_out: usize, nb: usize, b: usize) -> Option<MatriceGpu> {
423:            Some(MatriceGpu { poids, x_dev, out_dev, n_out, nb, octets_poids })
428:    pub fn charger_lot_dp4a(&self, blocs: &[u8], n_out: usize, nb: usize, b: usize) -> Option<MatriceGpu> {
440:            Some(MatriceGpu { poids, x_dev, out_dev, n_out, nb, octets_poids })
445:    pub fn charger_proj(&self, blocs: &[u8],
… [1847 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chemins matvec (push vs dense) et dot8/dot8_avx

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pub fn load(\" drave-core/src/model.rs && sed -n '4780,5010p' drave-core/src/model.rs | grep -n \"fn load\\|load_proj\\|Proj::load\\|seuil_push\\|dense\\b\" | head -40 && grep -n \"fn dot8\\b\\|fn dot8_avx\" drave-core/src/ … [64 caractères tronqués]`

  ```
3175:    pub fn load(path: &str) -> std::io::Result<Patch> {
3893:    pub fn load(path: &str, ctx: usize, n_threads: usize, dense: bool, keep: f32,
8:        // dans le chemin dense et panique cent lignes plus loin, sur un
9:        // message (« projection dense requise ») qui ne dit pas pourquoi.
5704:    pub fn dot8(a: &[f32], b: &[f32]) -> f32 {
5724:    unsafe fn dot8_avx(a: &[f32], b: &[f32]) -> f32 {
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pub fn load(\" -A 20 drave-core/src/model.rs | head -40 && grep -n \"fn dot8\" -A 30 drave-core/src/model.rs | head -80", "description": "Read load signature and dot8 implementations"}`

  ```
3175:    pub fn load(path: &str) -> std::io::Result<Patch> {
3176-        use std::io::Read;
3177-        let mut buf = Vec::new();
3178-        std::fs::File::open(path)?.read_to_end(&mut buf)?;
3179-        if buf.len() < 16 || &buf[0..4] != b"QPAT" {
3180-            return Err(std::io::Error::new(std::io::ErrorKind::InvalidData, "magie QPAT absente"));
3181-        }
3182-        let g = |o: usize| u32::from_le_bytes(buf[o..o+4].try_into().unwrap()) as usize;
3183-        let (layer, n) = (g(8), g(12));
3184-        let f = |base: usize| (0..n).map(|i| {
3185-            let o = base + 4*i;
3186-            f32::from_le_bytes(buf[o..o+4].try_into().unwrap())
3187-        }).collect::<Vec<f32>>();
3188-        Ok(Patch { layer, u: f(16), v: f(16 + 4*n), d: f(16 + 8*n) })
3189-    }
3190-}
3191-
3192-/// Trace hebbienne d'une projection : `H[o][i] += y[o] · x[i]` accumulée sur
3193-/// les seules sorties qui « déchargent » (|y| au-dessus du quantile), ce qui est
3194-/// le principe neuromorphique : seuls les neurones qui tirent apprennent.
3195-pub struct Hebb {
--
3893:    pub fn load(path: &str, ctx: usize, n_threads: usize, dense: bool, keep: f32,
3894-                auto: b
… [3500 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du chemin CPU de logits_lot (tête)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '8960,9100p' drave-core/src/model.rs", "description": "Read logits_lot CPU branch"}`

  ```
}
        }
        // Tête déportée : un appel par jeton (le noyau avale une ligne de
        // vocabulaire entière, il n'a pas besoin du lot pour être efficace).
        // Sans ce chemin, une mesure de perplexité — qui passe toujours par des
        // lots — n'aurait jamais touché le GPU.
        if self.tete_gpu.is_some() {
            let mut xd = vec![0i32; h];
            let mut tous: Vec<Vec<f32>> = Vec::with_capacity(t);
            let mut complet = true;
            for i in 0..t {
                for (a, &b) in xd.iter_mut().zip(qx[i * h..(i + 1) * h].iter()) {
                    *a = b as i32;
                }
                match self.logits_gpu(&xd, sxs[i]) {
                    Some(y) => tous.push(y),
                    None => { complet = false; break; }
                }
            }
            if complet { return tous; }
        }
        let vocab = self.cfg.vocab;
        let nt = self.pool.threads().max(1);
        // Liste restreinte : on ne calcule QUE ces lignes. Les autres restent à
        // zéro, ce qui suffit à la génération (elles ne seront jamais choisies)
        // et serait faux pour une perplexité — d'où le refus explicite ailleurs.
   
… [6005 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn q8_dot_at\\|fn q8_view\" -A 45 drave-core/src/gguf.rs | head -120", "description": "Inspect q8_dot_at in gguf.rs"}`

  ```
1883:    pub fn q8_view(&self, name: &str) -> Q8View {
1884-        let t = self.tensor(name).unwrap_or_else(|| panic!("tenseur {name} absent"));
1885-        let q4 = match t.ttype {
1886-            GGML_Q8_0 => false,
1887-            GGML_Q4_0 => true,
1888-            GGML_Q4_K | GGML_Q6_K => true,
1889-            other => panic!("q8_view : type {other} non géré"),
1890-        };
1891-        let n_cols = t.dims[1] as usize;
1892-        let bloc = if t.ttype == GGML_Q4_K || t.ttype == GGML_Q6_K { 256 } else { 32 };
1893-        Q8View { fichier: t.fichier, base: t.offset as usize, n_cols, nb: n_cols / bloc,
1894-                 q4, ttype: t.ttype }
1895-    }
1896-
1897-    /// Pointeur sur le premier octet des données d'un tenseur.
1898-    pub fn data_ptr(&self, name: &str) -> Option<*const u8> {
1899-        let t = self.tensor(name)?;
1900-        Some(self.tbuf(t).as_ptr())
1901-    }
1902-
1903-    /// Type ggml d'un tenseur.
1904-    pub fn type_de(&self, name: &str) -> Option<u32> {
1905-        self.tensor(name).map(|t| t.ttype)
1906-    }
1907-
1908-    /// Blocs **Q8_0** bruts : `(octets, nb de blocs de 32 par ligne)`.
1909-    pub fn q8_blocks(&self, name: &str
… [5089 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de toutes les utilisations AVX2/FMA et des diffs de chemin

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"dot8_avx\\|point(\\|simd\\b\\|movement\\|_mm256\\|is_x86_feature\" drave-core/src/model.rs | head -60 && echo ==== && grep -n \"fn dot8\\|dot8(\" drave-core/src/model.rs | head -40", "description": "Find all AVX/FMA usage i … [12 caractères tronqués]`

  ```
1276:        let possible = std::is_x86_feature_detected!("avx2") && std::is_x86_feature_detected!("fma");
1280:            eprintln!("[simd] DRAVE_SIMD_DOT demandé mais AVX2+FMA indisponible sur ce \
1283:            eprintln!("[simd] DRAVE_SIMD_DOT est actif : le produit scalaire des experts est \
1292:/// `simd = false` est le chemin historique : une accumulation, de gauche à droite.
1294:fn dot_bloc_f32(valeurs: &[f32], x: &[f32], simd: bool) -> f32 {
1296:    if simd {
1297:        // Sûreté : `simd` n'est vrai que si AVX2 et FMA ont été détectés.
1314:    let (mut a0, mut a1, mut a2, mut a3) = (_mm256_setzero_ps(), _mm256_setzero_ps(),
1315:                                           _mm256_setzero_ps(), _mm256_setzero_ps());
1318:        a0 = _mm256_fmadd_ps(_mm256_loadu_ps(pv.add(j)), _mm256_loadu_ps(px.add(j)), a0);
1319:        a1 = _mm256_fmadd_ps(_mm256_loadu_ps(pv.add(j + 8)), _mm256_loadu_ps(px.add(j + 8)), a1);
1320:        a2 = _mm256_fmadd_ps(_mm256_loadu_ps(pv.add(j + 16)), _mm256_loadu_ps(px.add(j + 16)), a2);
1321:        a3 = _mm256_fmadd_ps(_mm256_loadu_ps(pv.add(j + 24)), _mm256_loadu_ps(px.add(j + 24)), a3);
1324:    let s = _mm256_add_ps(_mm256_add_ps(a0, a1
… [1796 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"rmsnorm\\|activation\" -A 25 drave-core/src/model.rs | grep -n \"fn rmsnorm\\|fn activation\" | head", "description": "Locate rmsnorm and activation definitions"}`

  ```
900:5674:    fn activation(gate: &mut [f32], up: &[f32], n: usize, oss: bool, clamp_v4: f32) {
927:5752:    fn rmsnorm(x: &[f32], w: &[f32], eps: f32, out: &mut [f32]) {
  ```

### 🤖 Assistant

⏵ Vérification du chargement GPU (tête, KV) et de l'environnement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4870,5010p' drave-core/src/model.rs && echo === && sed -n '1780,1820p' drave-core/src/gpu.rs && echo === && ls -la models/ | head && ls -la drave-core/target/release/drave 2>/dev/null && (nvidia-smi -L 2>&1 | head -5)", "desc … [63 caractères tronqués]`

  ```
.or_else(|| g.json_nombre("factor")).unwrap_or(1.0)),
            _ => println!("[config] rotation : RoPE simple (le modèle ne déclare pas YaRN)"),
        }
        // Tête en 4 bits : la plus grosse matrice du modèle, donc le plus gros
        // gain possible sur un noyau déjà au mur de la bande passante.
        // La tête emprunte dès que la source est déjà quantifiée sur 4 ou
        // 6 bits : c'est exact (aucune requantification) et six fois plus
        // rapide que le chemin scalaire Q6_K, qui coûtait 42 % du temps par
        // jeton sur un 7B.
        let tete_quantifiee = g.q6k_blocks(&tete).is_some() || g.q4k_blocks(&tete).is_some()
            || g.mxfp4_blocks(&tete).is_some() || g.q4_blocks(&tete).is_some();
        // --- chemin GPU : la tête Q8_0 est copiée UNE fois dans la mémoire vidéo
        // La tête N'EST PAS déportée en l'état : mesuré sur gpt-oss, elle passe
        // de 23 à 159 ms. Le noyau lit une ligne par fil, donc des adresses
        // distantes de 34 octets : chaque accès d'une même warp tombe dans une
        // ligne de cache différente. Il faut une warp par ligne avec réduction
        // — à écrire avant de réactiver.
        // Le noyau
… [8970 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '5670,5705p' drave-core/src/model.rs && echo === && sed -n '5752,5795p' drave-core/src/model.rs && echo === && sed -n '1270,1345p' drave-core/src/model.rs", "description": "Read activation, rmsnorm, dot_bloc_f32"}`

  ```
/// `clamp_v4` : borne des activations d'expert de DeepSeek-V4 — `gate` est
    /// borné SUPÉRIEUREMENT (`min(g, limite)`), `up` des deux côtés, puis
    /// `silu(gate) * up`. C'est le `swiglu_clamp_exp` du modèle, par couche, et
    /// l'oublier ne se voit que sur les jetons où l'activation dépasse 10.
    fn activation(gate: &mut [f32], up: &[f32], n: usize, oss: bool, clamp_v4: f32) {
        if oss {
            const LIMITE: f32 = 7.0;
            const ALPHA: f32 = 1.702;
            for i in 0..n {
                let g = gate[i].min(LIMITE);
                let u = up[i].clamp(-LIMITE, LIMITE);
                gate[i] = (g / (1.0 + (-ALPHA * g).exp())) * (u + 1.0);
            }
        } else if clamp_v4 > 1e-6 {
            for i in 0..n {
                let g = gate[i].min(clamp_v4);
                let u = up[i].clamp(-clamp_v4, clamp_v4);
                gate[i] = (g / (1.0 + (-g).exp())) * u;
            }
        } else {
            for i in 0..n { gate[i] = (gate[i] / (1.0 + (-gate[i]).exp())) * up[i]; }
        }
    }

    /// Produit scalaire f32 à huit accumulateurs indépendants.
    ///
    /// Un `iter().zip().map().sum()` est une **chaîne** d'additions :
… [6567 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure de base LOT=1 et LOT=4 pour confirmer l'écart

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (LOT=1 bash tools/porte-flux.sh; echo \"code=$?\") 2>&1 | tail -15", "description": "Run baseline porte-flux at LOT=1", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ❌ référence PPL 61.9920 (attendu 60.8135)
  mode 4 — lot en listes           3.65e-2  ❌ référence PPL 61.9920 (attendu 60.8135)
code=1
[stderr]

real	0m23,953s
user	4m10,667s
sys	0m5,752s
  ```

### 🤖 Assistant

⏵ Mesure de base LOT=4 (référence 60,8135)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (LOT=4 bash tools/porte-flux.sh; echo \"code=$?\") 2>&1 | tail -15", "description": "Run baseline porte-flux at LOT=4", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 60.8135 / deux nœuds 60.8135)
  mode 4 — lot en listes           4.45e-3  ✅  (réf 60.8135 / deux nœuds 60.5427)
code=0
[stderr]

real	0m22,843s
user	3m52,553s
sys	0m5,225s
  ```

### 🤖 Assistant

⏵ Alignement du produit scalaire d'attention du chemin lot sur `point` (AVX2+FMA) du chemin jeton

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '6210,6228p' drave-core/src/model.rs && echo ---- && sed -n '6372,6422p' drave-core/src/model.rs", "description": "Read exact lines to edit in forward_lot"}`

  ```
let s = if mx > 0.0 { mx / niveaux } else { 1.0 };
                ech[i] = s;
                let inv = 1.0 / s;
                let se = (seuil * niveaux) as i32;
                for (j, &val) in ligne.iter().enumerate() {
                    let r = (val * inv).round() as i32;
                    dst[i * n + j] = if r.abs() > se { r } else { 0 };
                }
            }
        };
        for l in self.couche_debut..self.couche_fin {
            let t_couche = Instant::now();
            let lay = &self.layers[l];
            // 1. norme d'entrée du lot
            for i in 0..t {
                let r = &x[i * h..(i + 1) * h];
                Self::rmsnorm(r, &lay.attn_norm, self.cfg.eps, &mut hn[i * h..(i + 1) * h]);
            }
            quantifier(&hn, &mut xi, &mut sx, self.act_levels, self.act_thresh);
----
                    }
                }
                if groupe && !fait_en_gpu {
                    for kvh in 0..nkv {
                        let h0 = kvh * rep;
                        let h1 = (h0 + rep).min(nh);
                        for tt in 0..n {
                            kvc.cle(kvh, tt, &mut kd);
                            for hh in h0..h
… [2357 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "        };\n        for l in self.couche_debut..self.couche_fin {\n            let t_couche = Instant::now();\n            let lay = &self.layers[l];\n            // 1. norme d'entrée du lot", "ne … [947 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "                                sc2[hh * ctx + tt] = Self::dot8(qh, &kd) * scale;", "new_string": "                                sc2[hh * ctx + tt] = point(qh, &kd) * scale;"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "                        sc[tt] = Self::dot8(&qh, &kd) * scale;", "new_string": "                        sc[tt] = point(&qh, &kd) * scale;"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs": file has not been read — read the file, then retry
  ```

### 🤖 Assistant

⏵ Lecture ciblée du fichier modèle avant édition

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "offset": 6210, "limit": 20}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "offset": 6370, "limit": 55}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs</path>
<type>file</type>
<content>
6210:                 let s = if mx > 0.0 { mx / niveaux } else { 1.0 };
6211:                 ech[i] = s;
6212:                 let inv = 1.0 / s;
6213:                 let se = (seuil * niveaux) as i32;
6214:                 for (j, &val) in ligne.iter().enumerate() {
6215:                     let r = (val * inv).round() as i32;
6216:                     dst[i * n + j] = if r.abs() > se { r } else { 0 };
6217:                 }
6218:             }
6219:         };
6220:         for l in self.couche_debut..self.couche_fin {
6221:             let t_couche = Instant::now();
6222:             let lay = &self.layers[l];
6223:             // 1. norme d'entrée du lot
6224:             for i in 0..t {
6225:                 let r = &x[i * h..(i + 1) * h];
6226:                 Self::rmsnorm(r, &lay.attn_norm, self.cfg.eps, &mut hn[i * h..(i + 1) * h]);
6227:             }
6228:             quantifier(&hn, &mut xi, &mut sx, self.act_levels, self.act_thresh);
6229:             Self::flux_lot(&mut self.trace, &mut self.flux_force, j0,

(Showing lines 6210-6229 of 10508. Use offset
… [30 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs</path>
<type>file</type>
<content>
6370:                             fait_en_gpu = true;
6371:                         }
6372:                     }
6373:                 }
6374:                 if groupe && !fait_en_gpu {
6375:                     for kvh in 0..nkv {
6376:                         let h0 = kvh * rep;
6377:                         let h1 = (h0 + rep).min(nh);
6378:                         for tt in 0..n {
6379:                             kvc.cle(kvh, tt, &mut kd);
6380:                             for hh in h0..h1 {
6381:                                 let qh = &qi[hh * hd..(hh + 1) * hd];
6382:                                 sc2[hh * ctx + tt] = Self::dot8(qh, &kd) * scale;
6383:                             }
6384:                         }
6385:                         for hh in h0..h1 {
6386:                             let row = &mut sc2[hh * ctx..hh * ctx + n];
6387:                             let mut mx = f32::NEG_INFINITY;
6388:                             for &val in row.iter() { if val > mx { mx = val; } }
6389:                             let puits = lay.sinks.as_ref().map(|s
… [2276 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "        };\n        for l in self.couche_debut..self.couche_fin {\n            let t_couche = Instant::now();\n            let lay = &self.layers[l];\n            // 1. norme d'entrée du lot", "ne … [947 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "                                sc2[hh * ctx + tt] = Self::dot8(qh, &kd) * scale;", "new_string": "                                sc2[hh * ctx + tt] = point(qh, &kd) * scale;"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs", "old_string": "                        sc[tt] = Self::dot8(&qh, &kd) * scale;", "new_string": "                        sc[tt] = point(&qh, &kd) * scale;"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs has been updated successfully.
  ```

### 🤖 Assistant

⏵ Compilation release du moteur après la correction

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && time cargo build --release 2>&1 | tail -8", "description": "Build drave release binary", "timeoutMs": 600000}`

  ```
|
1867 |         ids: mut ids, ids_file, prompt, n: n_new, temp, top_p, topk, rep_pen, hist,
     |         ^^^^^^^^^^^^ help: use shorthand field pattern: `mut ids`
     |
     = note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave") generated 71 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 50.94s
[stderr]

real	0m50,961s
user	0m50,582s
sys	0m0,463s
  ```

### 🤖 Assistant

⏵ Test post-correction à LOT=4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (LOT=4 bash tools/porte-flux.sh; echo \"code=$?\") 2>&1 | tail -12", "description": "Run porte-flux at LOT=4 after fix", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ❌ référence PPL 61.9920 (attendu 60.8135)
  mode 4 — lot en listes           3.65e-2  ❌ référence PPL 61.9920 (attendu 60.8135)
code=1
[stderr]

real	0m23,563s
user	4m5,118s
sys	0m5,221s
  ```

### 🤖 Assistant

⏵ Inspection du codec « lot en listes » (mode 4)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4319,4370p' drave-core/src/main.rs && echo ==== && sed -n '4835,4910p' drave-core/src/main.rs && echo ==== && grep -n \"fn recevoir_lot\\|fn recevoir_flux\" drave-core/src/main.rs | head", "description": "Read lot-list codec  … [19 caractères tronqués]`

  ```
for v in etats { corps.extend_from_slice(&v.to_le_bytes()); }
    // UNE SEULE ÉCRITURE, et ce n'est pas de la cosmétique : le protocole écrivait la trame en
    // DEUX fois (en-tête puis corps), donc un pas coûtait QUATRE messages sur un lien qui facture
    // par message — mesuré par la pente délai → pas médian : 4,24 à 2 ms, 4,01 à 5 ms. Une trame,
    // un envoi : le pas retombe à ~2 messages, soit −29 % de sa durée sur un lien à 5 ms/message,
    // sans toucher ni au calcul ni aux octets.
    let mut trame = Vec::with_capacity(tete.len() + corps.len());
    trame.extend_from_slice(&tete);
    trame.extend_from_slice(&corps);
    s.write_all(&trame)?;
    s.flush()?;
    Ok(TAILLE_TETE + corps.len())
}

/// **Un état** encodé comme le mode 2 : `a_j · n_blocs_j · longueur_j`, puis les
/// échelles f32 par bloc de 32 canaux, puis les paires (écart u8, valeur i8).
///
/// L'ordre est délibéré : les trois tailles se lisent d'un `read_exact` de 12
/// octets AVANT toute allocation, et un état est sautable sans lire le reste.
fn encoder_etat_blocs(mdl: &model::Model, etat: &[f32]) -> Vec<u8> {
    let (idx, val, echelles) = mdl.flux_en_liste_blocs(etat);
    let paires = encoder_
… [6448 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4380,4565p' drave-core/src/main.rs", "description": "Read reception functions for lots"}`

  ```
let mut tete = [0u8; TAILLE_TETE];
    s.read_exact(&mut tete)?;
    let u = |o: usize| u32::from_le_bytes([tete[o], tete[o+1], tete[o+2], tete[o+3]]);
    if u(0) != MAGIE_FLUX {
        return Err(std::io::Error::new(std::io::ErrorKind::InvalidData,
                                       "magie de flux absente"));
    }
    let version = tete[4];
    let mode = tete[5];
    if version != VERSION_FLUX {
        // Refus EXPLICITE : on ne devine pas la version du pair, on la nomme.
        return Err(std::io::Error::new(std::io::ErrorKind::InvalidData,
            format!("flux en version {version}, cette build parle la {VERSION_FLUX} \
                     (pair incompatible : rien n'a été interprété)")));
    }
    let (debut, fin, pos) = (u(6), u(10), u(14));
    let n = u(18) as usize;
    let echelle = f32::from_le_bytes([tete[22], tete[23], tete[24], tete[25]]);
    let mut topk_proj = [0u32; 7];
    for (i, v) in topk_proj.iter_mut().enumerate() { *v = u(39 + i * 4); }
    // v8 : le compte de paires du pair (0 si c'est le pilote qui a parlé).
    let paires_du_pair = u64::from_le_bytes([tete[91], tete[92], tete[93], tete[94],
                                             tet
… [9697 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du nœud pour le mode 4 et mesure directe des deux nœuds

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4870,4915p' drave-core/src/main.rs", "description": "Read exact node response code"}`

  ```
// calculent pas la même chose.
                f.act.appliquer(&mut mdl);
                mdl.couche_debut = f.debut as usize;
                mdl.couche_fin = f.fin as usize;
                // Le nœud moteur rend TOUJOURS un flux résiduel brut : la norme
                // finale appartient au nœud qui a la tête de sortie, et à lui
                // seul. C'est ce qui manquait — 798,3 au lieu de 18,2.
                mdl.flux_brut = true;
                // Les DEUX modes de lot : 3 (dense f32) et 4 (listes). Oublier le
                // second faisait tomber un flux de listes dans le chemin « un seul
                // vecteur » et paniquait sur `en_dense` — attrapé au premier essai.
                if f.mode == MODE_LOT || f.mode == MODE_LOT_LISTES {
                    // Préremplissage réparti : N états d'un coup. Le nœud n'a pas
                    // les identifiants de jetons — il n'en a pas besoin, les
                    // états entrent directement dans SA première couche.
                    let t = f.n;
                    // Refus EXPLICITE plutôt qu'une boucle sans fin : au-delà de
                    // son contexte, `KvCache::assurer` ne peut pas agrandir et
  
… [1664 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn recevoir_flux\" -A 10 drave-core/src/main.rs | head -20 && grep -n \"écart\\|ecart\" drave-core/src/main.rs | grep -i \"println\\|format\" | head -20", "description": "Find ecart printing in main.rs"}`

  ```
4377:fn recevoir_flux(s: &mut std::net::TcpStream, hidden: usize, hc_destinataire: usize)
4378-                -> std::io::Result<Flux> {
4379-    use std::io::Read;
4380-    let mut tete = [0u8; TAILLE_TETE];
4381-    s.read_exact(&mut tete)?;
4382-    let u = |o: usize| u32::from_le_bytes([tete[o], tete[o+1], tete[o+2], tete[o+3]]);
4383-    if u(0) != MAGIE_FLUX {
4384-        return Err(std::io::Error::new(std::io::ErrorKind::InvalidData,
4385-                                       "magie de flux absente"));
4386-    }
4387-    let version = tete[4];
865:        println!("  listes signées + écarts {}", fmt_bits(sd.bits(), n));
866:        println!("  (varint : {} événements, {:.1} écart moyen)",
965:                 else { format!("DIVERGENT rang {} (écart relatif {:.3}) ❌", pire.0, pire.1) });
974:                 else { format!("DIVERGENT rang {} (écart relatif {:.3}) ❌", pire.0, pire.1) });
3316:            Err(_) => eprintln!("[k3-essai] {} : en-tête incomplet (shard en cours), écarté",
3335:            println!("  couche {l} : {} écart(s)", e.len());
5887:    println!("  écart             : {:.2e}", (ppl - ppl_ref).abs() / ppl_ref);
6012:    println!("  écart max {mx:.3e} 
… [1108 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure directe mode 3 et mode 4 à LOT=4 (référence et deux nœuds)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf; T=$(mktemp -d); $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1; for args in \"--lot 4\" \"--lot 4 --flux-blocs\" \"--lot 1  … [510 caractères tronqués]`

  ```
=== --lot 4
  référence locale  : perplexité 61.9920  (1.1 s)
  deux nœuds        : perplexité 61.9920  (1.0 s)
  écart             : 0.00e0
=== --lot 4 --flux-blocs
  référence locale  : perplexité 61.9920  (1.0 s)
  deux nœuds        : perplexité 64.2535  (1.0 s)
  écart             : 3.65e-2
=== --lot 1 --flux-blocs
  référence locale  : perplexité 61.9920  (1.3 s)
  deux nœuds        : perplexité 64.2535  (1.2 s)
  écart             : 3.65e-2
  transport         : listes à échelle par bloc (2 octets/actif, écarts) · 1974 octets par flux (aller) · 1989 au retour · 97.9 % d'activité (877 neurones par flux) · 23 flux
  ```

### 🤖 Assistant

⏵ Lecture de la réponse du nœud (mode 4) et de la réception pilote

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4905,4945p' drave-core/src/main.rs && echo ==== && sed -n '4565,4665p' drave-core/src/main.rs", "description": "Read node return and pilot reception for lot modes"}`

  ```
}
                    }
                    trace.enregistrer_mode(&region_trace, f.pos as u32, "local->pair",
                                           &recu_lot, 0.0, f.mode);
                    mdl.emb_imposee_lot = Some(recu_lot);
                    let hs = mdl.forward_lot(&vec![0u32; t], f.pos as usize);
                    let mut plat: Vec<f32> = hs.concat();
                    if opt.pont_k > 0 {
                        for q in plat.chunks_mut(largeur_etat) {
                            pont_sparsifier(q, opt.pont_k);
                        }
                    }
                    if std::env::var("DRAVE_DEBUG_FLUX").is_ok() {
                        eprintln!("[debug] lot reçu : n={t} pos={} états={} plat={} corps={}",
                                  f.pos, hs.len(), plat.len(), f.octets_corps);
                    }
                    mdl.paires_flux = mdl.paires.iter().sum();
                    trace.enregistrer_mode(&region_trace, f.pos as u32, "pair->local",
                                           &plat, 0.0, f.mode);
                    let reponse = if f.mode == MODE_LOT_LISTES {
                        envoyer_lot_listes(&mut sock, f.debut, f.fin, f
… [6623 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des références documentées et du régime DRAVE_PERTE_MAX=1

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"60\\.8135\\|62\\.7357\\|61\\.9920\\|58\\.3200\" docs/pilotage/references-non-regression.md tools/porte-*.sh reports/a83d-lot-threads.json 2>/dev/null | head -30", "description": "Locate pinned references for lot PPL"}`

  ```
tools/porte-flux.sh:80:            "mode 0"*|"mode 1"*|"mode 2"*) ref_attendue="58.3200" ;;
tools/porte-flux.sh:81:            "mode 3"*|"mode 4"*) ref_attendue="62.7357" ;;
tools/porte-flux.sh:146:tester "mode 0 — f32 dense"          "0"      "61.9920" --flux
tools/porte-flux.sh:147:tester "mode 1 — listes quantifiées" "0"      "61.9920" --flux-listes
tools/porte-flux.sh:148:tester "mode 2 — listes par blocs"   "6e-2"   "61.9920" --flux-blocs --lot 1
tools/porte-flux.sh:149:tester "mode 3 — lot dense f32"      "0"      "60.8135" --lot "${LOT:-4}"
tools/porte-flux.sh:150:tester "mode 4 — lot en listes"      "1e-2"   "60.8135" --lot "${LOT:-4}" --flux-blocs
reports/a83d-lot-threads.json:13:    "threads_8": {"lot_1": 61.9920, "lot_4": 60.8135},
reports/a83d-lot-threads.json:14:    "threads_1": {"lot_1": 61.9920, "lot_4": 60.8135}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf; T=$(mktemp -d); $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1; for args in \"--lot 4\" \"--lot 4 --flux-blocs\" \"--lot 2\ … [1005 caractères tronqués]`

  ```
=== --lot 4
  référence locale  : perplexité 61.9920  (1.1 s)
  deux nœuds        : perplexité 61.9920  (0.9 s)
  écart             : 0.00e0
=== --lot 4 --flux-blocs
  référence locale  : perplexité 61.9920  (0.8 s)
  deux nœuds        : perplexité 64.2535  (0.8 s)
  écart             : 3.65e-2
=== --lot 2
  référence locale  : perplexité 61.9920  (1.2 s)
  deux nœuds        : perplexité 61.9920  (1.0 s)
  écart             : 0.00e0
=== --lot 8
  référence locale  : perplexité 61.9920  (1.2 s)
  deux nœuds        : perplexité 61.9920  (1.0 s)
  écart             : 0.00e0
=== perte max 1
--- --lot 4
  référence locale  : perplexité 58.3200  (1.2 s)
  deux nœuds        : perplexité 61.9920  (1.0 s)
  écart             : 6.30e-2
--- --lot 4 --flux-blocs
  référence locale  : perplexité 58.3200  (1.2 s)
  deux nœuds        : perplexité 64.2535  (1.0 s)
  écart             : 1.02e-1
--- --lot 1
  référence locale  : perplexité 58.3200  (1.1 s)
  deux nœuds        : perplexité 61.9920  (1.0 s)
  écart             : 6.30e-2
  ```

### 🤖 Assistant

⏵ Mesures complémentaires : déterminisme, 1 thread, seconde coupe, régime perte 1 %

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf; T=$(mktemp -d); $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1\nrun() { # label envprefix port couches threads args\n  loca … [1427 caractères tronqués]`

  ```
f32 lot1 c12 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0 
f32 lot4 c12 t8 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0 
f32 lot4 c12 t8 (bis) |   référence locale  : perplexité 61.9920  (0.9 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0 
f32 lot1 c12 t1 |   référence locale  : perplexité 61.9920  (5.0 s)   deux nœuds        : perplexité 61.9920  (4.9 s)   écart             : 0.00e0 
f32 lot4 c12 t1 |   référence locale  : perplexité 61.9920  (4.9 s)   deux nœuds        : perplexité 61.9920  (4.9 s)   écart             : 0.00e0 
f32 lot1 c6 t8 |   référence locale  : perplexité 61.9920  (0.9 s)   deux nœuds        : perplexité 61.9920  (1.1 s)   écart             : 0.00e0 
f32 lot4 c6 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (0.8 s)   écart             : 0.00e0 
f32 lot1 c18 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (1.1 s)   écart             : 0.00e0 
f32 lot4 c18
… [594 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des autres portes qui épinglent les références du lot

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"60\\.8135\\|62\\.7357\" tools/ drave-core/src/ docs/pilotage/references-non-regression.md 2>/dev/null | head -30", "description": "Find all hardcoded lot reference PPLs"}`

  ```
tools/tests/documents/corpus/tableau/references-non-regression.md:116:| `porte-flux.sh` | 20 s | mode 4 — lot en listes           4.45e-3  ✅  (réf 60.8135 / deux nœuds 60.5427) |
tools/porte-flux.sh:81:            "mode 3"*|"mode 4"*) ref_attendue="62.7357" ;;
tools/porte-flux.sh:149:tester "mode 3 — lot dense f32"      "0"      "60.8135" --lot "${LOT:-4}"
tools/porte-flux.sh:150:tester "mode 4 — lot en listes"      "1e-2"   "60.8135" --lot "${LOT:-4}" --flux-blocs
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q8_0.gguf; T=$(mktemp -d); $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1; export DRAVE_PERTE_MAX=1; for args in \"--lot 1 --flux-bloc … [522 caractères tronqués]`

  ```
=== --lot 1 --flux-blocs
  référence locale  : perplexité 58.3200  (1.1 s)
  deux nœuds        : perplexité 64.9975  (1.1 s)
  écart             : 1.14e-1
  transport         : listes à échelle par bloc (2 octets/actif, écarts) · 1974 octets par flux (aller) · 1989 au retour · 97.9 % d'activité (877 neurones par flux) · 23 flux
=== --lot 4 --flux-blocs
  référence locale  : perplexité 58.3200  (1.2 s)
  deux nœuds        : perplexité 64.9975  (0.9 s)
  écart             : 1.14e-1
  ```

### 🤖 Assistant

⏵ Mise à jour des références et plafonds de porte-flux.sh

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh", "old_string": "    if [ \"${DRAVE_PERTE_MAX:-}\" = \"1\" ]; then\n        case \"$nom\" in\n            \"mode 0\"*|\"mode 1\"*|\"mode 2\"*) ref_attendue=\"58.3200\" ;;\n            \"mode 3\"*|\"mode 4\"*) ref_atte … [676 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh", "old_string": "# Plafonds : 0 pour les modes SANS perte (0, 1, 3) ; pour les deux modes à codec\n# quantifié, une valeur mesurée majorée d'un facteur ~2 — et le mode 4 doit en\n# plus rester sous le mode 2 (même cod … [1683 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lecture rapide de porte-n3-moteurs.sh avant exécution des preuves

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n3-moteurs.sh"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n3-moteurs.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-n3-moteurs.sh — N3.9 : les deux moteurs du même manifeste rendent le même corps.
3: #
4: # LA QUESTION. Un DRVM a deux moteurs : le Rust (`native.rs`, le chemin de
5: # service, avec cache KV) et le numpy (`drvm_infere.py`, le « 0 dépendance
6: # lourde »). Le théorème d'indifférence ne vaut que si les deux rendent le MÊME
7: # corps pour les mêmes entrées : sinon « le même modèle » n'en est pas un, et
8: # une substitution mesurée sur un moteur ne dit rien de l'autre. La parité 4/4
9: # de N4 a été mesurée une fois ; rien ne la gardait.
10: #
11: # LE DISPOSITIF. Un même modèle (même graine) exporté avec les profils `defaut`,
12: # `bloque` et `court` ; trois exécutions : les logits du dernier pas par
13: # `--drvm-pas-hex` (Rust) et par `logits()` (numpy), comparés à la tolérance
14: # déclarée par le manifeste (`contrat.tolerance`).
15: #
16: # CONTRÔLES NÉGATIFS. (1) Le comparateur doit VOIR une différence réelle : le
17: # profil `flou` (autre fonction) diffère de `defaut` de 5,790e-03 > 1e-4 — s'il
18: # passait la tolérance, le comparat
… [4066 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (LOT=1 bash tools/porte-flux.sh; echo \"code_LOT1=$?\") 2>&1 | tail -10", "description": "Run required gate LOT=1", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
code_LOT1=0
[stderr]

real	0m23,656s
user	4m17,785s
sys	0m5,094s
  ```

### 🤖 Assistant

⏵ Preuves : porte-flux LOT=4 et porte-n3-moteurs

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (LOT=4 bash tools/porte-flux.sh; echo \"code_LOT4=$?\") 2>&1 | tail -9", "description": "Run required gate LOT=4", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
code_LOT4=0
[stderr]

real	0m25,108s
user	4m29,472s
sys	0m5,608s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-n3-moteurs.sh; echo \"code_n3=$?\"", "description": "Run porte-n3-moteurs gate", "timeoutMs": 300000}`

  ```
=== 1. un modèle, trois profils (même graine) ===
  defaut  132720 paramètres
  bloque  132720 paramètres
  court   132720 paramètres
  flou    132720 paramètres
=== 2. Rust et numpy : les mêmes logits dans la tolérance déclarée ===
  defaut  Rust vs numpy : max|Δ| = 2.980e-07  (tolérance 0.0001)
  bloque  Rust vs numpy : max|Δ| = 3.576e-07  (tolérance 0.0001)
  court   Rust vs numpy : max|Δ| = 2.980e-07  (tolérance 0.0001)
  contrôle : Rust defaut vs flou = 3.730e-03 > 0.0001
  ✅ deux moteurs d'accord (defaut, bloque, court) · déterminisme des deux côtés · comparateur non vide · numpy refuse flou
PORTE TENUE : Rust et numpy rendent le même corps dans la tolérance (defaut, bloque, court) · le comparateur voit une différence réelle · les deux moteurs sont déterministes · numpy refuse ce qu'il n'exécute pas
code_n3=0
  ```

### 🤖 Assistant

⏵ Test d'un second modèle (Q4_0) pour caractériser l'écart lot 1 vs lot 4

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; M=models/Qwen2.5-0.5B-Q4_0.gguf; T=$(mktemp -d); $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1; for args in \"--lot 1\" \"--lot 4\"; do echo \"=== Q4_0 $ar … [465 caractères tronqués]`

  ```
=== Q4_0 --lot 1
  référence locale  : perplexité 47.3769  (1.1 s)
  deux nœuds        : perplexité 47.3769  (1.1 s)
  écart             : 0.00e0
=== Q4_0 --lot 4
  référence locale  : perplexité 48.6948  (1.0 s)
  deux nœuds        : perplexité 48.6948  (1.0 s)
  écart             : 0.00e0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time (DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh; echo \"code_perte1=$?\") 2>&1 | tail -9", "description": "Validate updated porte-flux under perte max 1", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 2 — listes par blocs        1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 4 — lot en listes           1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
code_perte1=0
[stderr]

real	0m22,476s
user	4m5,116s
sys	0m4,850s
  ```

### 🤖 Assistant

⏵ Correction de la parenthèse `Propre` du GEMM par lots (alignement sur le jeton)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs", "offset": 500, "limit": 20}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs</path>
<type>file</type>
<content>
500:                         let sx = unsafe { std::slice::from_raw_parts(
501:                             sh.gsx.load(Ordering::Acquire), t) };
502:                         const TUILE: usize = 16;
503:                         if mode == 5 {
504:                             let d = unsafe { &*sh.dense.load(Ordering::Acquire) };
505:                             let x = unsafe { std::slice::from_raw_parts(
506:                                 sh.gx.load(Ordering::Acquire), t * d.n_in) };
507:                             for i0 in (0..t).step_by(TUILE) {
508:                                 let i1 = (i0 + TUILE).min(t);
509:                                 for o in lo..hi {
510:                                     for i in i0..i1 {
511:                                         let xi = &x[i * d.n_in..(i + 1) * d.n_in];
512:                                         let v = match d.src {
513:                                             crate::list::Source8::Q8_0 => d.dot_q8_source(o, xi),
514:                                             crate::list::Source8::PropreBloc => d.
… [430 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs", "old_string": "                                        let xi = &x[i * d.n_in..(i + 1) * d.n_in];\n                                        let v = match d.src {\n                                            crat … [1865 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs has been updated successfully.
  ```

### 🤖 Assistant

⏵ Reconstruction après l'alignement de la parenthèse `Propre`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && cargo build --release 2>&1 | tail -4", "description": "Rebuild release after engine fix", "timeoutMs": 600000}`

  ```
= note: `#[warn(non_shorthand_field_patterns)]` on by default

warning: `drave-core` (bin "drave") generated 73 warnings (run `cargo fix --bin "drave" -p drave-core` to apply 30 suggestions)
    Finished `release` profile [optimized] target(s) in 51.03s
  ```

### 🤖 Assistant

⏵ Vérification Q4_0 et Q8_0 après le second correctif

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && D=./drave-core/target/release/drave; T=$(mktemp -d)\nrun() { local M=\"$1\"; shift; local lab=\"$1\"; shift; local args=\"$*\"; $D $M --tokenize --fichier data/wikitext2_test.txt --sortie $T/ids.txt >/dev/null 2>&1; $D $M --flux-serv … [745 caractères tronqués]`

  ```
Q4_0 lot1 |   référence locale  : perplexité 47.3769  (1.1 s)   deux nœuds        : perplexité 47.3769  (1.1 s)   écart             : 0.00e0 
Q4_0 lot2 |   référence locale  : perplexité 47.3769  (1.2 s)   deux nœuds        : perplexité 47.3769  (1.2 s)   écart             : 0.00e0 
Q4_0 lot4 |   référence locale  : perplexité 47.3769  (1.0 s)   deux nœuds        : perplexité 47.3769  (1.1 s)   écart             : 0.00e0 
Q4_0 lot8 |   référence locale  : perplexité 47.3769  (1.2 s)   deux nœuds        : perplexité 47.3769  (1.0 s)   écart             : 0.00e0 
Q8_0 lot1 |   référence locale  : perplexité 61.9920  (1.2 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0 
Q8_0 lot2 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0 
Q8_0 lot4 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0 
Q8_0 lot8 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (0.8 s)   écart             : 0.00e0 
Q8_0 lot4 bis |   référence locale  : perplexité 61.9920  (1.0 s
… [80 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rejeu final des portes : LOT=1, LOT=4, porte-n3 et régime perte 1 %

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && LOT=1 bash tools/porte-flux.sh; echo \"code_LOT1=$?\"", "description": "Final proof gate LOT=1", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
code_LOT1=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && LOT=4 bash tools/porte-flux.sh; echo \"code_LOT4=$?\"", "description": "Final proof gate LOT=4", "timeoutMs": 300000}`

  ```
mode 0 — f32 dense               0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 2 — listes par blocs        3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 61.9920 / deux nœuds 61.9920)
  mode 4 — lot en listes           3.65e-2  ✅  (réf 61.9920 / deux nœuds 64.2535)
code_LOT4=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-n3-moteurs.sh >/tmp/n3.out 2>&1; echo \"code_n3=$?\"; tail -2 /tmp/n3.out; DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh; echo \"code_perte1=$?\"", "description": "Final proof porte-n3 and perte1 flux", "timeoutMs … [10 caractères tronqués]`

  ```
code_n3=0
  ✅ deux moteurs d'accord (defaut, bloque, court) · déterminisme des deux côtés · comparateur non vide · numpy refuse flou
PORTE TENUE : Rust et numpy rendent le même corps dans la tolérance (defaut, bloque, court) · le comparateur voit une différence réelle · les deux moteurs sont déterministes · numpy refuse ce qu'il n'exécute pas
  mode 0 — f32 dense               0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 1 — listes quantifiées     0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 2 — listes par blocs        1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
  mode 3 — lot dense f32           0.00e0  ✅  (réf 58.3200 / deux nœuds 58.3200)
  mode 4 — lot en listes           1.14e-1  ✅  (réf 58.3200 / deux nœuds 64.9975)
code_perte1=0
  ```

### 🤖 Assistant

⏵ Vérification de references-non-regression.md et des tableaux de sortie attendus

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -I && grep -n \"porte-flux\\|mode 3\\|mode 4\" docs/pilotage/references-non-regression.md | head -30 && echo ==== && sed -n '100,125p' tools/tests/documents/corpus/tableau/references-non-regression.md && grep -rn \"60\\.8135\\|6 … [132 caractères tronqués]`

  ```
2026-12-15
69:   passage des portes (`porte-flux` au minimum, cinq modes, ~2 min).
====
> peut venir de l'outil qu'elle appelle ✓ — c'est le **code de sortie** qui fait foi, et la passe le
> lisait déjà correctement ✓✓.*

## 2. Les repères imprimés par chaque porte

| porte | durée | ce qu'elle vérifie, chiffré (passe du 2026-10-11 06:30) |
|---|---|---|
| `porte-audit-drapeaux.sh` | 149 s | ✅ porte audit des drapeaux : occupation, ratio de signes et densité de croissance — chacun |
| `porte-budget.sh` | 42 s | ✅ paires depassees : nommees (total, budget, pas, plafond), code 9, AUCUNE perplexite |
| `porte-bus.sh` | 75 s | ✅ le canal diffusé par fichier change la région du milieu |
| `porte-bus-socket.sh` | 88 s | ✅ le bus du pilote agit (113.0068 -> 148.9144) |
| `porte-c4-retard.sh` | 60 s | PORTE TENUE : un état n'est valide qu'à sa position (×633 pour un pas), et l'asynchronisme ne |
| `porte-coupe.sh` | 125 s | ✅ le coût du pont va de +0.52 % (coupe 18/24) à +17.09 % (coupe 15/24) — il y a un bon endroit |
| `porte-delais.sh` | 20 s | ✅ le temps, lui, augmente : 6.43 s → 9.75 s (+3.3 s ≈ 50 ms × 64 pas) |
| `porte-episodique.sh` | 166 s | ✅ la porte C6 est franchie — et elle d
… [1474 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"flux\" docs/pilotage/references-non-regression.md | head -30 && sed -n '55,80p' docs/pilotage/references-non-regression.md", "description": "Inspect live references-non-regression entries"}`

  ```
69:   passage des portes (`porte-flux` au minimum, cinq modes, ~2 min).
`porte-sessions` n'est **pas** tolérée : une rouge vient d'un heartbeat périmé (mandat arrêté ou session
courante non rafraîchie). On met la session `en pause` ou on rafraîchit son heartbeat, puis on la rejoue : elle
doit être **verte**. `porte-reflexe` est **conditionnelle** : elle échoue par OOM quand l'agent désigné occupe le
GPU (règle 11) ; GPU libre, elle est verte.

Toute rouge **hors de ce tableau** est une **régression** : on la corrige avant de continuer.

Un **heartbeat** peut redevenir périmé après une passe : `python3 tools/sessions.py --status` le dit ;
on le rafraîchit et on rejoue `porte-sessions`.

## 3. Les repères stables

1. **Le crate reste `std` seul, zéro dépendance** — toute dépendance ajoutée est un refus, pas une négociation.
2. **Le profil `release` est le binaire de mesure** : toute promotion dans le chemin d'exécution se paie d'un
   passage des portes (`porte-flux` au minimum, cinq modes, ~2 min).
3. **On ne laisse jamais l'arbre cassé** : une tentative qui échoue se **renverse** (et la tentative est écrite
   dans le journal), elle ne reste pas à moitié appliquée.
4. **Chaque port
… [581 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du format JSON A8.3d et rédaction du rapport A8.3e

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83d-lot-threads.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83d-lot-threads.json</path>
<type>file</type>
<content>
1: {
2:   "ligne": "A8.3d",
3:   "date": "2026-10-30",
4:   "dispositif": {
5:     "modele": "Qwen2.5-0.5B-Q8_0",
6:     "porte": "porte-flux mode 3 (--lot)",
7:     "lots": [1, 4],
8:     "threads": [1, 8],
9:     "ids": 24,
10:     "ctx": 64
11:   },
12:   "mesures": {
13:     "threads_8": {"lot_1": 61.9920, "lot_4": 60.8135},
14:     "threads_1": {"lot_1": 61.9920, "lot_4": 60.8135}
15:   },
16:   "ecart_pct": {"threads_8": -1.90, "threads_1": -1.90},
17:   "verdict": "le lot n'est pas les threads : l'ecart de 1,90 % survit a 1 thread",
18:   "condition": "le noyau par lots (sommes par bloc) est la cause restante ; le pool de threads n'y est pour rien"
19: }

(End of file - total 19 lines)
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat -- drave-core/src/model.rs drave-core/src/engine.rs tools/porte-flux.sh && git diff -- drave-core/src/model.rs drave-core/src/engine.rs tools/porte-flux.sh | head -160", "description": "Review working diff of code and … [7 caractères tronqués]`

  ```
drave-core/src/engine.rs | 18 ++++++++++++++----
 drave-core/src/model.rs  | 17 +++++++++++++++--
 tools/porte-flux.sh      | 19 +++++++++++--------
 3 files changed, 40 insertions(+), 14 deletions(-)
diff --git a/drave-core/src/engine.rs b/drave-core/src/engine.rs
index e0084479a..ac1fe7910 100644
--- a/drave-core/src/engine.rs
+++ b/drave-core/src/engine.rs
@@ -509,13 +509,23 @@ impl Pool {
                                 for o in lo..hi {
                                     for i in i0..i1 {
                                         let xi = &x[i * d.n_in..(i + 1) * d.n_in];
+                                        // A8.3e — EXACTEMENT la parenthèse du chemin
+                                        // jeton (mode 3, `matvec_dense_i8`) : pour
+                                        // `Propre`, `dot × (échelle_poids × échelle_act)`
+                                        // et non `(dot × échelle_poids) × échelle_act`.
+                                        // La multiplication f32 n'est pas associative :
+                                        // sur Q4_0 (Source8::Propre), lot 1 → 47,3769
+                                        // contre lot 4 → 48,6948 avant ce correc
… [5945 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de reports/rapport-a83e-lot.md et reports/a83e-lot.json

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json", "content": "{\n  \"ligne\": \"A8.3e\",\n  \"date\": \"2026-12-15\",\n  \"dispositif\": {\n    \"modele\": \"Qwen2.5-0.5B-Q8_0\",\n    \"second_modele\": \"Qwen2.5-0.5B-Q4_0\",\n    \"porte\": \"tools/porte-flux.sh … [8481 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md", "content": "# A8.3e — le lot est aligné sur le jeton : l'écart de 1,90 % venait de deux différences de chemin\n\n> **Ligne de roadmap** : A8.3 (suite d'A8.3d) · **Date** : 2026-12-15 · **Verdict** : ✅\n> **c … [8049 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation JSON et vérification des numéros de ligne et de l'état git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import json;d=json.load(open('reports/a83e-lot.json'));print('json ok', d['ligne'])\" && grep -n \"point(qh\\|point(&qh\\|let point = \" drave-core/src/model.rs && grep -n \"A8.3e\\|matvec_dense_i8\\|gemm_dense_i8\" drav … [117 caractères tronqués]`

  ```
json ok A8.3e
6228:        let point = |a: &[f32], b: &[f32]| -> f32 {
6395:                                sc2[hh * ctx + tt] = point(qh, &kd) * scale;
6429:                        sc[tt] = point(&qh, &kd) * scale;
7818:        let point = |a: &[f32], b: &[f32]| -> f32 {
8186:                                sc2[hh * ctx + t] = point(qh, &kd) * scale;
8347:                        sc[t] = point(qh, &kd) * scale;
512:                                        // A8.3e — EXACTEMENT la parenthèse du chemin
513:                                        // jeton (mode 3, `matvec_dense_i8`) : pour
582:                        // `matvec_dense_i8` somme les vecteurs de TOUS les
700:    pub fn matvec_dense_i8(&mut self, d: &DenseQ8, x: &[i32], sx: f32) -> Vec<f32> {
718:    pub fn gemm_dense_i8(&mut self, d: &DenseQ8, x: &[i32], t: usize, sx: &[f32], out: &mut [f32]) {
974:                let _ = pool.matvec_dense_i8(&d, xi, sx[i]);
982:            pool.gemm_dense_i8(&d, &x, t, &sx, &mut out);
990:            let r = pool.matvec_dense_i8(&d, xi, sx[i]);
 M docs/implantation/format-rsn.md
M  docs/pilotage/backlog/N4-usage-sft.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/roadmap.md
 M drave-cor
… [1145 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des changements concurrents et correction des numéros de ligne

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"if mode == 5\\|if mode == 3\\|if mode == 4\" drave-core/src/engine.rs && git diff --stat -- drave-core/src/main.rs drave-core/src/drvm.rs drave-core/src/rsn.rs && git diff -- drave-core/src/main.rs | head -40", "description … [58 caractères tronqués]`

  ```
464:                    if mode == 4 {
486:                    if mode == 5 || mode == 6 {
503:                        if mode == 5 {
568:                    if mode == 3 {
 drave-core/src/drvm.rs | 107 ++++++++++++++++++++++++++++++++++++++++++++++++-
 drave-core/src/main.rs |  32 +++++++++++++++
 drave-core/src/rsn.rs  |  27 ++++++++++---
 3 files changed, 159 insertions(+), 7 deletions(-)
diff --git a/drave-core/src/main.rs b/drave-core/src/main.rs
index 53c161969..a6856814d 100644
--- a/drave-core/src/main.rs
+++ b/drave-core/src/main.rs
@@ -93,6 +93,7 @@ mod episodique;
 mod bus;
 mod sha256;
 mod rsn;
+mod rsn_blocs;
 
 use engine::{matvec_dense, matvec_shift_add, Pool, SparseVec};
 use gguf::Gguf;
@@ -124,6 +125,37 @@ fn rapport_hebb_diff(mdl: &model::Model) {
 
 fn main() {
     let mut args: Vec<String> = std::env::args().collect();
+    // N6.6f suite : le moteur Rust exécute les blocs RSN `identite` et `flou` sur une
+    // entrée STRUCTURÉE (`{atomes, ordre, niveaux, degres, inconnus, contenus}`, et en
+    // option confiance/fonction/langue). Le document canonique est imprimé sur stdout
+    // (octets identiques à `rsn_blocs.executer_sur_entree`) ; la trace (hash, p
… [924 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction des références de lignes dans les rapports

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '7810,7828p' drave-core/src/model.rs && sed -n '568,615p' drave-core/src/engine.rs | tail -8", "description": "Check exact point block end line"}`

  ```
let mut sc = vec![0f32; pos + 1];
        // scores par TÊTE pour le chemin groupé (cf. plus bas) : les têtes
        // d'un même groupe KV partagent les mêmes clés et valeurs.
        let mut sc2 = vec![0f32; nh * ctx];
        #[cfg(target_arch = "x86_64")]
        let simd = std::is_x86_feature_detected!("avx2") && std::is_x86_feature_detected!("fma");
        #[cfg(not(target_arch = "x86_64"))]
        let simd = false;
        let point = |a: &[f32], b: &[f32]| -> f32 {
            #[cfg(target_arch = "x86_64")]
            if simd { return unsafe { Self::dot8_avx(a, b) }; }
            Self::dot8(a, b)
        };
        let mut attn_idx: Vec<u32> = Vec::with_capacity(ctx);
        let attn_all: Vec<u32> = (0..ctx as u32).collect();

        // `DRAVE_SANS_ENGRAM=1` : mesure de VIVACITÉ, lue une fois et ANNONCÉE.
        // Une injection branchée, vérifiée contre la référence numpy et non nulle
        // peut encore n'entrer dans aucun calcul sans que rien ne le dise ; le
                    let f = unsafe { &*sh.lists.load(Ordering::Acquire) };
                    let dl = unsafe { &*sh.delta.load(Ordering::Acquire) };
                    let pm = unsafe { &*sh.push.load(O
… [551 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json", "old_string": "      \"ou\": \"drave-core/src/model.rs, forward_lot (l. 6392 et 6426) vs forward (point l. 7802-7808)\",", "new_string": "      \"ou\": \"drave-core/src/model.rs, forward_lot (l. 6395 et 6429) vs f … [32 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json", "old_string": "      \"ou\": \"drave-core/src/engine.rs, mode 5 gemm_dense_i8 (l. 503-530) vs mode 3 matvec_dense_i8 (l. 626-637)\",", "new_string": "      \"ou\": \"drave-core/src/engine.rs, branche mode == 5 (l. … [48 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md", "old_string": "1. **Produit scalaire d'attention** (`drave-core/src/model.rs`, `forward_lot` l. 6392/6426\n   contre `forward` l. 7802-7808). `forward` passe par `point`, qui appelle `dot8_avx`", "new_string … [184 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md", "old_string": "2. **Parenthèse de multiplication `Source8::Propre`** (`drave-core/src/engine.rs`, mode 5\n   `gemm_dense_i8` contre mode 3 `matvec_dense_i8`). Pour `Propre`, le jeton calcule", "new_string":  … [194 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation finale du JSON et envoi du résultat à l'agent parent

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import json;d=json.load(open('reports/a83e-lot.json'));print('json ok', d['ligne'])\" && wc -l reports/rapport-a83e-lot.md reports/a83e-lot.json && git status --short -- drave-core/src/model.rs drave-core/src/engine.rs t … [121 caractères tronqués]`

  ```
json ok A8.3e
  141 reports/rapport-a83e-lot.md
  126 reports/a83e-lot.json
  267 total
 M drave-core/src/engine.rs
 M drave-core/src/model.rs
 M tools/porte-flux.sh
?? reports/a83e-lot.json
?? reports/rapport-a83e-lot.md
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "A8.3e — corrigé : l'écart lot 1/lot 4 (1,90 % sur Qwen2.5-0.5B-Q8_0 f32) venait de DEUX différences de chemin, toutes deux alignées sur le chemin jeton.\n\nCAUSES LOCALISÉES\n1) Attention : forward() utilise `point` = dot8_avx (AVX2+FM … [4045 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Terminé — rapport final A8.3e

1. **Fait + chiffres** : l'écart lot 1/lot 4 (1,90 % sur Qwen2.5-0.5B-Q8_0) venait de deux différences de chemin (attention `dot8` scalaire vs `dot8_avx` AVX2+FMA ; parenthèse f32 `Propre`) ; après correction, lots 1/2/4/8 = 61,9920 (Q8_0) et 47,3769 (Q4_0), écart 0,00 % à 1 et 8 threads.
2. **Fichiers** : `drave-core/src/model.rs`, `drave-core/src/engine.rs`, `tools/porte-flux.sh`, `reports/rapport-a83e-lot.md`, `reports/a83e-lot.json`.
3. **Commandes + preuves** : `LOT=1 bash tools/porte-flux.sh` code 0 (5 modes verts, mode 3 61,9920/0,00e0) ; `LOT=4 bash tools/porte-flux.sh` code 0 (idem) ; `DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh` code 0 (réfs 58,3200) ; `bash tools/porte-n3-moteurs.sh` code 0.
4. **Contrôle négatif** : lot 4 Q8_0 60,8135→61,9920 et Q4_0 48,6948→47,3769 attendus et obtenus ; modes 0/1/2 (61,9920, écart codec 3,65e-2 / 64,2535) inchangés ; le seul correctif attention laisse Q4_0 à +2,78 %, prouvant la seconde cause.
5. **Ce qui pourrait le rendre faux** : 61,9920 dépend d'AVX2+FMA ; seuls deux modèles denses testés sans MoE/MLA/hc ni options GPU/Q8_BLOCS.
6. **Limites** : 24 ids, ctx 64, coupes 6/18 non indépendantes (référence = modèle complet) ; plafond mode 4 élargi à 6e-2 (et 1,2e-1 en perte 1 %), garde-fou relatif mode 4 ≤ mode 2 conservé ; pas de `toutes-les-portes.sh`.
7. **Prochaine action** : mettre à jour `docs/pilotage/references-non-regression.md` si lieu, régénérer le corpus tableau (`tools/tests/documents/corpus/tableau/references-non-regression.md`), acter A8.3e dans backlog/en-cours et garder A8.3 opt-in.
8. **Diff d'état suggéré** : A8.3e = lot aligné sur jeton, une seule référence 61,9920 (58,3200 en perte 1 %), non-équivalence lot traitée.
9. **Commit** : aucun.
10. **Blocage** : aucun.

