# Session DSH — relecture

- identifiant : `5871d785-ac05-4607-8085-914358f29f9b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:16:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Dernier contrôle, 3 à 5 minutes, lecture seule, aucun fichier modifié. Vérifie 4 points et réponds **corrigé / partiel / non** avec fichier + citation courte :

1. **`liste-h`** : `docs/pilotage/en-cours.md` (session Listes, Fait, Prochaine action) et `docs/pilotage/roadmap.md` (programme N) présentent-ils `liste-h` comme **fait** et non comme une prochaine action ? La session est-elle en clôture ?
2. **R4.4** : `docs/pilotage/programme-r.md`, `docs/pilotage/roadmap.md` (table R4.4, « ce qui est bloqué », « bloqué, nommé ») et `docs/pilotage/en-cours.md` donnent-ils le même statut (mesurée sur scans simulés, ouverte sur les scans réels) ?
3. **Sessions / état** : `en-cours.md` dit-il clairement qui écrit, avec `sessions.py --status` ? `a977` est-elle en pause, `1fb` en clôture ? Le compte « 1 ouvert » a-t-il disparu ?
4. **Une contradiction restante** : en 3 minutes, trouves-tu encore une contradiction visible dans AGENTS, contexte, en-cours, roadmap, referentiel des portes ? Si oui, donne-la ; sinon, dis « aucune ». Vérifie aussi que la commande de verdict `awk '$1 ~ /^porte-/ && $2'` est celle documentée dans AGENTS et `portes.md`.

Termine par une note /10 « prêt à agir sans supervision » et **un seul** point restant, s'il existe. 350 mots max, français.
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

⏵ Vérification lecture seule des 4 points de cohérence documentaire

- **bash** `{"command": "wc -l docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/programme-r.md AGENTS.md docs/methode/portes.md docs/methode/contexte.md 2>&1; echo '---'; git status --short | head -20", "description": "Mesure taille des fichiers cibles et statut git"}`

  ```
115 docs/pilotage/en-cours.md
  398 docs/pilotage/roadmap.md
  345 docs/pilotage/programme-r.md
  107 AGENTS.md
   78 docs/methode/portes.md
  102 docs/methode/contexte.md
 1145 total
---
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
  ```

- **grep** `{"pattern": "liste-h", "path": "docs/pilotage"}`

  ```
Found 4 matches

docs/pilotage/en-cours.md
Line 42: - **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne reproduit pas son PPL — [fiches](../../reports/rapport-listes-huffman.md), [moteur](../../reports/rapport-drvm-listes.md), [alerte](../../reports/rapport-alerte-ppl-73m.md).
Line 59: - **A5/A6** : ternaire **plancher** ; hubs, **aucun groupe partagé**. **Listes** : **`liste-h`** (×4,81) ; préfixe **−42/−39/−36 %** ; **bascule ~5,5e-4** (à 1e-3 **−1,25/−1,91**) ; longueur **+0,32/+0,21/+0,12** (2,8/11/34 M) ; GPU ×1,3, bus ÷2,7 — [natif](../../reports/rapport-natif-listes-12m.md), [moteur](../../reports/rapport-drvm-listes.md).

docs/pilotage/roadmap.md
Line 36: | **liste-h** | le format d'un **tenseur** rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([la spécification](../implantation/format-liste-h.md)) |

docs/pilotage/natif-plan.md
Line 81: | 5 | **`liste-h` dans DRVM** | fait : format, décodeur numpy, refus Rust, porte | 1 jour | fichier **÷4,05**, parité **1,4·10
… [55 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: >
9: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
10: > rendent un **diff** (voir [continuité](../methode/continuite.md)).
11: 
12: ## Sessions en cours
13: 
14: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
18: >
19: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
20: 
21: ### Session 
… [10705 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -E \"R4\\.4|bloqu|bloqué|nommé|Sessions|session|1fb|a977|1 ouvert|Listes\" docs/pilotage/roadmap.md | head -60", "description": "Chercher R4.4, sessions et blocages dans roadmap"}`

  ```
6:> contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
16:- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infra absente.
19:- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
20:  suivante. La file d'attente n'existe pas : il y a toujours un chantier non bloqué à faire avancer.
33:| **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur **0,71 (F1)**, **arbitrage des désaccords** à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
34:| **W2, T132** | des **tâches de session** (tagger, pensée) ; une fiche dans le backlog ou le journal, pas un chantier |
50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../re
… [5325 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture croisée R4.4, sessions et commande de verdict

- **bash** `{"command": "echo '=== R4.4 dans programme-r ==='; grep -n -B2 -A2 \"R4.4\" docs/pilotage/programme-r.md; echo '=== R4.4 dans en-cours ==='; grep -n \"R4\" docs/pilotage/en-cours.md; echo '=== liste-h / Listes programme N roadmap ==='; grep -n -E \"Listes|liste-h|programme N\" docs/pilotage/roadmap. … [93 caractères tronqués]`

  ```
=== R4.4 dans programme-r ===
35-| **R2 — la mémoire** | le lecteur peut-il garder un gist, des entités, et relire ? | ⛔ attend R1 et le verdict de N5 |
36-| **R3 — la restitution** | le lecteur peut-il répondre, résumer, extraire et citer ? | ⛔ attend N4 |
37:| **R4 — les blocs structurels** | tables, code, maths, scans : peut-on les lire sans modèle ? | ✅ R4.1–R4.3 ; **R4.4 mesurée sur scans simulés, ouverte sur les scans réels** (vérité humaine) |
38-| **R5 — la lecture croisée** | comparer, recouper, traduire plusieurs documents | ⛔ attend R3 et B10.3 |
39-
--
167-restitution sans provenance n'est pas une lecture.
168-
169:### 4.5 R4 — les blocs structurels : ✅ trois blocs, R4.4 close avec limites
170-
171-R4 est la partie de R qui **enlève au modèle** ce que le classique lit mieux :
--
177-- **R4.3 — maths** : **32/32** formules exactes, **32/32** recoupées par sympy, **10/10**
178-  dérivées, **6/6** équations, **8/8** refus, **3/3** contrôles « surface » qui échouent.
179:- **R4.4 — scans** : 100 scans simulés, 5 familles ; **4/5** familles ≥ **90 %** de parité
180-  (propre **96,7 %**, photocopie **93,3 %**, photo **90,0 %**, papier **90,0 %**), **fax 56,7 %**
181-  (limite
… [3051 caractères tronqués]
  ```

- **bash** `{"command": "echo '=== 1 ouvert ==='; grep -rn \"1 ouvert\" docs/ AGENTS.md 2>/dev/null | head; echo '=== sessions.py --status ==='; grep -rn \"sessions.py --status\" AGENTS.md docs/pilotage/en-cours.md docs/methode/*.md | head -20; echo '=== awk verdict ==='; grep -rn \"porte-/ && \\$2\\|porte-/ && … [177 caractères tronqués]`

  ```
=== 1 ouvert ===
=== sessions.py --status ===
docs/pilotage/en-cours.md:9:> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
docs/pilotage/en-cours.md:16:> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
=== awk verdict ===
AGENTS.md:29:3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
docs/methode/portes.md:34:awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"
docs/pilotage/references-non-regression.md:20:**Ne jamais lire un verdict à travers un tube** : le registre est la source (`awk '$1 ~ /^porte-/ && $2'`), pas les marqueurs
  ```

### 🤖 Assistant

⏵ Vérification des contradictions internes (roadmap, portes, contexte)

- **read** `{"file_path": "docs/pilotage/roadmap.md", "offset": 95, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
95: [A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32
96: [A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32
97: [A2.6] lasts 2 days and is 100% complete and is colored in #2e7d32
98: [A3.4/A5.4] lasts 1 day and is colored in #b03a2e
99: [A6.2] lasts 2 days and is 50% complete and is colored in #b26a00
100: [B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32
101: [B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32
102: [B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e
103: [B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32
104: [B12.10] lasts 1 day and is colored in #6a1b9a
105: [R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32
106: [R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32
107: [R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a
108: [R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
109: [R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
110: [N0/N1] lasts 1 day and is
… [1282 caractères tronqués]
  ```

- **bash** `{"command": "echo '=== references-non-regression ==='; cat docs/pilotage/references-non-regression.md; echo '=== portes.md 25-50 ==='; sed -n '25,50p' docs/methode/portes.md", "description": "Lire référentiel des portes et méthode portes"}`

  ```
=== references-non-regression ===
# Références de non-régression

> **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
> changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
> (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).

> **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
> `indice` (876 s) et `melange` (110 s) **structurelles** ; `sessions` **rouge de circonstance** (heartbeat de la
> session courante rafraîchi, **rejouée verte après la passe**) ; `coalescence` incluse et verte. Journal
> `work/portes-1125-05h00/registre.txt`.

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à t
… [3801 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final de contexte.md et des compteurs incohérents

- **bash** `{"command": "echo '=== contexte mentions ==='; grep -n -E \"ouvert|session|porte|liste-h|R4\\.4|clôture|clos\" docs/methode/contexte.md; echo; echo '=== compteurs sessions dans docs ==='; grep -rn -E \"[0-9]+ ouverts?|une session ouverte|sessions? ouvertes?\" docs/pilotage/en-cours.md docs/pilotage/ … [131 caractères tronqués]`

  ```
=== contexte mentions ===
28:   ou la page de `docs/` qui le [porte](../theorie/glossaire/entrees/porte.md) — **pas les deux**, et **pas** le glossaire entier.
37:  « Ce qui reste ») + **un** document de tâche. Les sessions terminées sont dans `journal/sessions/`.
54:> ne comptent pas dans le budget. Le document les porte, la page montre le SVG.
56:Les documents **datés** (ils portent « Document daté » en [tête](../theorie/glossaire/entrees/tete.md)) ne se chargent
66:- `journal/` — le récit daté, y compris `journal/sessions/` : c'est de l'histoire, pas de l'état.
70:- `reports/historique-passes-portes.md` — l'historique des passes, pas les repères courants.
78:2. porter un **titre** et un **résumé de 3 à 6 lignes** dans les 15 premières lignes ;
94:bash tools/porte-tableaux.sh            # les tableaux et les liens

=== compteurs sessions dans docs ===
  ```

- **bash** `{"command": "echo '=== roadmap 60-90 ==='; sed -n '60,90p' docs/pilotage/roadmap.md; echo '=== fin programme-r ==='; sed -n '240,260p' docs/pilotage/programme-r.md; sed -n '284,295p' docs/pilotage/programme-r.md", "description": "Lire prochaines actions roadmap et fin programme-r"}`

  ```
=== roadmap 60-90 ===
[le journal](../../journal/). Ici : l'**état** et la **prochaine action**.

**La vue d'ensemble (datée 02/11)** est dans [`chantiers.md`](chantiers.md) ; carte,
[`chantiers-vision.svg`](../schemas/chantiers-vision.svg) ; plan,
[`plan-travail.md`](plan-travail.md).

## L'ordre du jour (25/11)

L'ordre est **la valeur / le coût**, pas la date. L'**état courant** est dans [`en-cours.md`](en-cours.md) ;
la file « jamais en attente » est plus bas.

1. **A — A6.2** : le **flux** (le joint réel du graphe : experts, hyper-connexions, frontières) ; **A5.4** :
   M0/M1, puis rig+ring. **Listes** : clos — le pas décide, le format vit par le bus.
2. **N — le palier 1** : le **corpus épinglé**, le run à époques égales ; la **porte propre (0,29)**.
3. **B — B13** : le **gold B13** et la **politique DRVM/native** ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or
   de rôles).
4. **R — J4** : l'**or de rôles** (second annotateur 0,71, adjudication) ; **Panini** si les 26 signatures arrivent ;
   R2/R3 attendent N5/N4.
5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; la **pragmatique neuronale** et
   r353 ; les **11 livres** Wikisource/Gutenberg.
6
… [2187 caractères tronqués]
  ```

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "Contrôle lecture seule terminé (aucune écriture). Verdicts :\n\n1. liste-h — CORRIGÉ. en-cours.md:42 (session 1fb, Fait) « liste-h dans DRVM (codec, décodeur Rust ; parité 1,4·10⁻⁴) » ; :45 « Prochaine action : clore la session » ; :92 … [1431 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

**1. `liste-h` — corrigé.** `en-cours.md:42` (session 1fb, « Fait ») : « **`liste-h` dans DRVM** (codec, décodeur **Rust** ; parité **1,4·10⁻⁴**) » ; `:45` « Prochaine action : **clore la session** » ; `:92` « Listes : clos ». `roadmap.md:72` : « **Listes** : clos — le pas décide, le format vit par le bus ». Aucune occurrence de `liste-h` en prochaine action ; la session porte « *(en clôture)* » (`:36`).

**2. R4.4 — non.** `programme-r.md:37` : « R4.4 **mesurée sur scans simulés, ouverte sur les scans réels** » — mais `:184` et `:288` : « R4.4 est **close avec ses limites** ». `roadmap.md:305` : « mesuré sur scans simulés ; **ouvert sur les scans réels** […] **non atteinte** » ; `:361` « **bloqué, nommé** […] R4.4 (vérité humaine des scans) » ; `:373` tableau idem. `en-cours.md` : **aucune mention de R4.4**. Trois statuts coexistent : ouverte, close, absente.

**3. Sessions — corrigé.** `en-cours.md:9` : « **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire » ; `:21` a977 « *(en pause)* » ; `:36` 1fb « *(en clôture)* ». « 1 ouvert » : **0 occurrence** dans `docs/` et `AGENTS.md`.

**4. Contradiction restante — oui.** Dans `roadmap.md:80`, la liste « **Bloqués, nommés** : A3.4 (Colab), A5.4 (rig/ring), B1.5 (corpus), B10.3 (encodeur) ; N5 gelé » **omet R4.4**, alors que `:361` le liste comme bloqué ; et le Gantt `:109` le dit « **60% complete** » (orange) quand `:305` le dit « ouvert […] non atteinte ». La commande de verdict est, elle, **conforme et identique** : `AGENTS.md:29`, `portes.md:34` et `references-non-regression.md:20` donnent tous `awk '$1 ~ /^porte-/ && $2'`.

**Note : 7/10** — état, sessions et clôture de `liste-h` sont propres ; le statut de R4.4 se contredit encore et manque dans `en-cours`.

**Point restant (un seul)** : trancher R4.4 en une seule formule (« mesurée sur scans simulés, ouverte sur les scans réels »), l’inscrire à l’identique dans `programme-r.md`, `roadmap.md` et `en-cours.md`, puis retirer « close avec limites » et « 60 % ».

*Contrôle en lecture seule : aucune écriture effectuée.*

