# Session DSH — relecture

- identifiant : `9e8d85fb-99f4-4b6a-98f5-bb4a0cb74636`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:04:50
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un NOUVEL AGENT IA qui démarre sur Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premier audit avait relevé 6 frictions ; les docs ont été corrigés. Vérifie UNIQUEMENT ces 6 points, en 5 à 8 minutes, sans modifier aucun fichier.

1. **T0 contradictoire.** `AGENTS.md` §3 disait qu'`en-cours` était « facultatif » alors que `docs/methode/contexte.md` en fait la règle d'or. Que dit AGENTS maintenant ? Est-ce cohérent avec contexte ?
2. **Détenteur de l'état / sessions.** Dans `docs/pilotage/en-cours.md`, y a-t-il une règle claire sur **qui écrit** et une commande à lancer avant d'écrire ? La session `a9775987` est-elle marquée active ou en pause ? Le compte « 1 ouvert » a-t-il disparu ?
3. **`liste-h`.** Dans `en-cours.md`, la ligne « Fait » et la « Prochaine action » se contredisent-elles encore sur `liste-h` ? Que disent-elles exactement ?
4. **R0.7.** Dans `en-cours.md` (table des chantiers), R0.7 est-il encore présenté comme la ligne ouverte du lecteur, alors que `roadmap.md` le dit livré ? Quelle est la ligne ouverte maintenant ?
5. **Passe 91/3.** `en-cours.md` et `references-non-regression.md` disent-ils clairement que `sessions` était rouge **pendant** la passe puis rejouée verte, sans laisser croire que la passe était 91/2 ?
6. **R4.4.** `roadmap.md` liste-t-il encore R4.4 à la fois dans « non bloqué, à faire » et dans « ce qui est bloqué » ?

Pour chaque point : **corrigé / partiel / non**, avec fichier + citation courte. Termine par une note /10 « prêt à agir sans supervision » et les 2 points les plus fragiles. Sois concis (500 mots max), en français, factuel. Ne modifie rien.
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

⏵ Vérification des 6 points de friction dans les docs

Je commence par lire les fichiers concernés.

- **bash** `{"command": "ls docs/pilotage/ docs/methode/ 2>&1 | head -40; echo \"---\"; wc -l AGENTS.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/methode/contexte.md docs/pilotage/references-non-regression.md", "description": "Lister les fichiers et tailles"}`

  ```
docs/methode/:
chantier-autonome.md
contexte.md
continuite.md
echantillonnage-vdc.md
illustrations.md
miroir.md
mission.md
modularisation.md
organisation-du-depot.md
panini-nipada.md
portes.md
rangement.md
relations-humaines.md
ressources.md
resultats.md

docs/pilotage/:
backlog
chantiers.md
en-cours.md
manques.md
natif-plan.md
plans-tarif.md
plan-travail.md
programme-r.md
README.md
references-non-regression.md
roadmap.md
semaine-2.md
semaine-autonome.md
utilisation.md
---
  107 AGENTS.md
  115 docs/pilotage/en-cours.md
  398 docs/pilotage/roadmap.md
  102 docs/methode/contexte.md
   63 docs/pilotage/references-non-regression.md
  785 total
  ```

- **grep** `{"pattern": "liste-h|R0\\.7|R4\\.4|91/3|91/2|a9775987", "path": "docs"}`

  ```
Found 80 matches

docs/README.md
Line 76: | [`implantation/format-clusters.md`](implantation/format-clusters.md) · [`implantation/format-liste-h.md`](implantation/format-liste-h.md) | le modèle éclaté en clusters · le format des listes Huffman |

docs/pilotage/programme-r.md
Line 37: | **R4 — les blocs structurels** | tables, code, maths, scans : peut-on les lire sans modèle ? | ✅ R4.1–R4.3 ; **R4.4 close avec limites** |
Line 127: | **R0.7 couche linguistique** | 9 niveaux, heuristique/neuronal, 398 langues | **0,9687** langue, **1,0000** script | [`bloc`](../implantation/bloc-linguistique.md) |
Line 169: ### 4.5 R4 — les blocs structurels : ✅ trois blocs, R4.4 close avec limites
Line 179: - **R4.4 — scans** : 100 scans simulés, 5 familles ; **4/5** familles ≥ **90 %** de parité
Line 184: R4.4 est **close avec ses limites nommées** : le fax 1 bit (l'information n'est plus là),
Line 208: | **les scans** (R4.4) | 4/5 ≥ 90 %, réel **7,10 %** | [`r44`](../../reports/rapport-r44-scans.md) |
Line 216: | **le fax** (R4.4) | parité **56,7 %** | 120 dpi, 1 bit : l'information n'est plus là |
Line 236:   (R4.4).
Line 250: | R4 | R0 | ✅ trois blocs ; R4.4 close avec limites |
Line 278: - **R
… [12597 caractères tronqués]
  ```

### 🤖 Assistant

Je lis maintenant les sections clés.

- **read** `{"file_path": "docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "docs/methode/contexte.md"}`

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
… [10681 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md</path>
<type>file</type>
<content>
1: # Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas
2: 
3: > **Principe.** Le contexte est un **budget**, pas un espace gratuit. On charge le **minimum** qui
4: > permet de faire la tâche, et **jamais** « pour être complet ». Un document qui n'est pas nécessaire
5: > à la décision du moment est du bruit — et le bruit coûte plus cher que le manque.
6: >
7: > **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche. Tout le reste est
8: > **à la demande**, par section, jamais en entier.
9: 
10: ## Les trois niveaux
11: 
12: | niveau | ce qu'on charge | budget | exemples |
13: |---|---|---:|---|
14: | **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
15: | **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budg
… [5856 caractères tronqués]
  ```

- **read** `{"file_path": "AGENTS.md", "offset": 70, "limit": 38}`
- **read** `{"file_path": "docs/pilotage/references-non-regression.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md</path>
<type>file</type>
<content>
70: |---|---|
71: | comprendre la **vision** (les flots, les cinq axes, ce qu'elle n'est pas) | [`docs/theorie/vision.md`](docs/theorie/vision.md) |
72: | la **roadmap** (A/B/N/R, l'ordre, la file « jamais en attente ») | [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) |
73: | **la lecture rapide** et son backlog | [`docs/theorie/lecture-rapide.md`](docs/theorie/lecture-rapide.md) · [`docs/pilotage/backlog/index.md`](docs/pilotage/backlog/index.md) |
74: | comprendre la mission et les priorités | [`docs/methode/mission.md`](docs/methode/mission.md) |
75: | écrire un résultat (fiche, JSON, commit, journal) | [`docs/methode/resultats.md`](docs/methode/resultats.md) |
76: | ranger un fichier, revue de documentation, synthèse | [`docs/methode/rangement.md`](docs/methode/rangement.md) |
77: | **charger le contexte** | [`docs/methode/contexte.md`](docs/methode/contexte.md) |
78: | **cycles DSH, sous-agents, reprise** | [`docs/methode/continuite.md`](docs/methode/continuite.md) |
79: | **rapporter à l'humain, un round** | [`docs/methode/relations-humaines.md`](docs/methode/relations-h
… [2602 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md</path>
<type>file</type>
<content>
1: # Références de non-régression
2: 
3: > **Ce que ce fichier porte.** Les **rouges tolérées** d'une passe complète, les **repères stables** qui ne
4: > changent pas d'une machine à l'autre, et où lire les chiffres. Les mesures de campagne sont dans `reports/`
5: > (une fiche par expérience) ; l'état courant est dans [`en-cours.md`](en-cours.md).
6: 
7: > **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
8: > `indice` (876 s) et `melange` (110 s) **structurelles** ; `sessions` **rouge de circonstance** (heartbeat de la
9: > session courante rafraîchi, **rejouée verte après la passe**) ; `coalescence` incluse et verte. Journal
10: > `work/portes-1125-05h00/registre.txt`.
11: 
12: ## 1. Ce qui se vérifie en une commande
13: 
14: | quoi | commande | attendu |
15: |---|---|---|
16: | tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
17: | toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; 
… [3177 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/roadmap.md", "offset": 340, "limit": 58}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
340: > structure alignée (coût de qualité à mesurer), **chercher** dans un modèle entraîné (mesuré : nul, clos).
341: 
342: | programme | ce qui change |
343: |---|---|
344: | **A — le moteur** | plus de recherche de structure alignée dans les poids ; le levier est le **choix de représentation** et la **géométrie réelle** : préfixe de hubs, profil de colonnes préservé, plans de bits comme précision progressive, ordonnancement group-aware seulement, parcimonie d'**activation** comme vrai levier d'activité ; partition par **lignes** gratuite, par colonnes non |
345: | **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) — plus de compression après coup. **23/11** : un préfixe imposé divise le coût du support par **1,62 à 1,83** ; à **11,3 M**, 10 % de FFN coûtent **+10,8 %** de bpb et le préfixe gagne quand même (2,3409 contre 2,3576/2,3963) — la niche du format est **sous ~11 Mo** ([natif](../../reports/rapport-natif-listes-12m.m
… [4605 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"1 ouvert\\|ouvert\\b\" docs/pilotage/en-cours.md; echo \"--- facultatif ---\"; grep -rn \"facultatif\\|toujours lu\" AGENTS.md docs/methode/contexte.md docs/methode/continuite.md", "description": "Chercher '1 ouvert' et 'f … [12 caractères tronqués]`

  ```
--- facultatif ---
AGENTS.md:92:> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"1 ouvert\\|ouverts\\? \\|ouvertes\\? :\\|sessions ouvertes\\|en pause\\|active\" docs/pilotage/en-cours.md docs/pilotage/continuite.md docs/methode/continuite.md 2>/dev/null | head -30; echo \"=== git log ===\"; git log -- … [131 caractères tronqués]`

  ```
docs/pilotage/en-cours.md:5:> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
docs/pilotage/en-cours.md:17:> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
docs/pilotage/en-cours.md:21:### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*
docs/methode/continuite.md:90:| **sessions actives** | une sous-section par session : Id, rôle, **plan, ambition, stratégie, objectif final**, action, autres sessions, prochaine action, bloquants, journal ; le rôle nomme le chantier |
docs/methode/continuite.md:111:- **« Sessions en cours »** : une sous-section par session active, avec ses **onze champs** (Id, rôle,
docs/methode/continuite.md:132:## 5. Reprendre un goal en pause
=== git log ===
e01af2b0b DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE
7e705d64f DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET «
… [1293 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -40 reports/rapport-drvm-listes.md; echo \"=== natif-plan 75-90 ===\"; sed -n '75,90p' docs/pilotage/natif-plan.md", "description": "Lire verdict DRVM listes et natif-plan"}`

  ```
# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %

> **En une ligne** : `liste-h` v1 est dans le conteneur — préfixe partagé, écarts
> entropiques (Kraft vérifié), valeurs int8 **ou** ternaires, une échelle par liste — et le
> moteur numpy le décode à **1,4·10⁻⁴** des logits de référence, tandis que le moteur Rust le
> **refuse** (code 3, format nommé) au lieu de lire des f32 qui n'en sont pas. Sur un modèle
> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier
> ×3,67) et coûte **+0,6735 bpb (+18,6 %)** — et **int8 ou ternaire donnent le même bpb** :
> ce n'est pas la précision des valeurs qui coûte, c'est la **parcimonie**. Or la même
> parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** en passant par le
> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle
> qui la porte ([banc](rapport-listes-huffman.md)).
>
> **Lignes de roadmap** : **A — le moteur** (le format, le refus, la parité) et **N** (le
> modèle entraîné qui rend le format rent
… [4053 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat docs/pilotage/roadmap.md && git diff docs/pilotage/roadmap.md | head -80", "description": "Voir le diff non committé de roadmap"}`

  ```
docs/pilotage/roadmap.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index 96b5878ec..ad0f94dd5 100644
--- a/docs/pilotage/roadmap.md
+++ b/docs/pilotage/roadmap.md
@@ -109,7 +109,7 @@ Project starts 2026-10-29
 [R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
 [R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
 [N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32
-[N2] lasts 4 days and is 100% complete and is colored in #2e7d32
+[N2] lasts 4 days and is 80% complete and is colored in #b26a00
 [N4] lasts 2 days and is 50% complete and is colored in #b26a00
 [N5] lasts 1 day and is colored in #9e9e9e
 [A8.0/A8.3a] starts at [A1–A8]'s end
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git log --oneline -6 -- docs/pilotage/en-cours.md && echo \"=== diff dernier commit sur en-cours ===\" && git show e01af2b0b -- docs/pilotage/en-cours.md | head -120", "description": "Historique des corrections d'en-cours"}`

  ```
e01af2b0b DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE
7e705d64f DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000
6754fe20b DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 « NOUVEAU LECTEUR », ENTRÉE « CHANTIER » (336 FICHES), SCHÉMA v2 DANS LE README ; T0 3 999/4 000
ec0281a1a DOCS — LA CARTE, LA ROADMAP ET LES RÉFÉRENCES SONT À JOUR : 3 BUDGETS TENUS (README, ROADMAP 9 559 → 5 404, RÉFÉRENCES), COMPTEURS 94 PORTES / 335 FICHES, CHRONIQUE 14–16/11 ARCHIVÉE, TROIS DOCS DATÉS MARQUÉS ; PORTES DOCUMENTAIRES VERTES
5adfbeb29 GPU — LE LOT Q8 : LA TÊTE 2–3× LE NOYAU WARP ET 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
61924ddc8 GROS MODÈLES SPIKE — LE NORD 1,088B TOURNE (PPL 458, ZONES 23,6 %, 33 Ko/JETON), LE 618M FAIT 266, LE 140M 415 ; LE SPIKEGPT 216M RESTE LE MEILLEUR (201) ET 
… [6407 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"prochaine\\|reste\\|ouvert\\|refus\" reports/rapport-drvm-listes.md | head -25; echo \"=== fin ===\"; tail -35 reports/rapport-drvm-listes.md", "description": "Lire la fin du rapport DRVM listes"}`

  ```
1:# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %
6:> **refuse** (code 3, format nommé) au lieu de lire des f32 qui n'en sont pas. Sur un modèle
14:> **Lignes de roadmap** : **A — le moteur** (le format, le refus, la parité) et **N** (le
25:| [`drvm_listes.py`](../tools/drvm_listes.py) | écrit un DRVM dont les **trois matrices FFN** sont `quant="liste-h"` (le reste en f32), avec le **même manifeste** que l'export de référence (`manifeste_drvm`) — deux exporteurs, un manifeste |
26:| [`drvm_infere.py`](../tools/drvm_infere.py) | décode le payload **avant** de le donner au moteur numpy ; refuse une `quant` qu'il ne connaît pas |
87:173 ms — il lit 2,6× moins d'octets), et le creux à 10 % reste à ~600 ms, soit **2× mieux**
131:3. **Le refus** : le Rust sort en **code 3** et **nomme** `liste-h` ; il ne lit pas le payload.
132:4. **Kraft** : chaque codebook est vérifié (Σ2^−l ≤ 1) ; le décodeur refuse une version de
135:5. **Les valeurs restent non nulles** : un arrondi int8 à zéro est remonté à ±1 LSB pour que
139:7. **Un hub à 95 % est r
… [2656 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"1,4\\|logits\\|parité\" reports/rapport-drvm-listes.md | head -20; echo \"=== git log liste_h ===\"; git log --oneline -4 -- drave-core/src/liste_h.rs; echo; echo \"=== grep logits en-cours ===\"; grep -n \"logits\" docs/pi … [64 caractères tronqués]`

  ```
5:> moteur numpy le décode à **1,4·10⁻⁴** des logits de référence, tandis que le moteur Rust le
14:> **Lignes de roadmap** : **A — le moteur** (le format, le refus, la parité) et **N** (le
128:2. **Parité de logits** : le moteur numpy sur le DRVM `liste-h` donne les logits de la
129:   référence quantifiée à **1,41·10⁻⁴**, et le DRVM **f32** à **1,94·10⁻⁷** — la différence
155:- **La parité Rust n'est pas testée** : le Rust refuse (c'est voulu) ; le décodeur Rust est
173:3. **le décodeur Rust** (et sa parité) : le format devient exécutable par le moteur principal ;
=== git log liste_h ===
87a86ead7 MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (CODE 3) ; DIAGNOSTIC — QUATRE HYPOTHÈSES TOMBENT (ROUTAGE, PAS, INIT, BUDGET), LE MASQUE CHANGE LA DYNAMIQUE ET PERSONNE NE LA REPRODUIT

=== grep logits en-cours ===
45:- **Prochaine action** : **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"1 ouvert\\|14 terminés\" --include=*.md --include=*.py --include=*.json . | head; echo \"=== plan session a977 ===\"; grep -n \"État\\|statut\\|actif\\|pause\" journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md  … [179 caractères tronqués]`

  ```
./reports/rapport-cloture-sessions.md:5:> d'`en-cours`) ; **241 dossiers** inventoriés — **15 mandats** (14 terminés, 1 ouvert), **225
./journal/sessions/0b0a6a0d-05f5-4308-800c-4792ddb9cbf2/digest.md:9564:decision (0,5) consomme 1 ouverts 0 etats 2
./journal/sessions/e181ce02-cd50-488a-a6be-e84b79d40dcc/digest.md:43611:**Recommandation** : (1) segmentation anglaise d'abord (S language-aware ou chunker anglais) — seul levier des 60 spans ; (2) corriger `_pos` via `VERBES_CONNUS` + contexte (simulation +6,9 pts POS, +14,1 ouvert, attachement inchangé) ; (3) hygiène gold (7 tags, 4 cibles après verbe, rôles `r165`/`r239`/`r180`, modalité `r247`, `r028`/`r102`/`r165`, doublon `r336`/`r358`, coref `r340`/`r368`) ; (4) mesurer fr/en séparément, plein + réel, 239 segments à cible / 282 chaînes, exact-first + exact-any ; (5) ne pas ajuster le lexique au gold. La v2 (137/145) est périmée : v3 = 141/145, anglais inchangé.
./journal/sessions/abb58991-fe0a-4d6e-b039-6552b09f8454/digest.md:25262:parallele    pos 0.9280 ferme 0.9121 ouvert 0.9447 synt 0.8020 tete 0.8570 acte 0.9954 frac 0.5165
./journal/sessions/abb58991-fe0a-4d6e-b039-6552b09f8454/digest.md:25263:cascade      pos 0.9280 ferme 
… [2709 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"== AGENTS diff ==\"; git show e01af2b0b -- AGENTS.md | grep -E \"^[-+].*(facultatif|en-cours|T0)\" | head -20; echo \"== 91/2 ou 92/2 ==\"; grep -rn \"91/2\\|92/2\\|91/3\\|91 vertes\" docs AGENTS.md | head; echo \"== audit_ses … [153 caractères tronqués]`

  ```
== AGENTS diff ==
-> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
+> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
== 91/2 ou 92/2 ==
docs/archive/roadmap-native-2026-10-29.md:39:| N0.5 | Trace et rejeu d'un bloc DRVM | ✅ **mesuré** — contenu **291/291**, trace **6 144 listes**, rejeu **0 manquante**, logits **SHA identique**, PPL **28,7355** |
docs/methode/portes.md:15:La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
docs/pilotage/en-cours.md:3:**Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
docs/pilotage/en-cours.md:73:| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` |
docs/pilotage/references-non-regression.md:7:> **Dernière passe — 2026-11-25 (5 h, fin de nuit) :** **94 portes, 91 vertes, 3 rouges** —
== audit_sessions wording ==
5:son travail est 
… [619 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '240,262p' docs/pilotage/roadmap.md; echo \"=== programme-r 30-40, 175-190 ===\"; sed -n '33,40p;175,188p' docs/pilotage/programme-r.md", "description": "Lire R0.7 et R4.4 dans roadmap/programme-r"}`

  ```
| **R3 — la restitution** | SFT de lecture, réponse/résumé/extraction, citations | exactitude tenue à l'écart, [fidélité](../theorie/glossaire/entrees/fidelite.md) | R0, R2 ; plafonné par N4 |
| **R4 — les blocs structurels** | tableaux ✅, code ✅, maths ✅, vision/OCR 🧱 | extraction exacte, exécution, [layout](../theorie/glossaire/entrees/layout.md) | R0 |
| **R5 — la lecture croisée** | multi-documents, [retrieval](../theorie/glossaire/entrees/retrieval.md), multilingue | comparaison, provenance, traduction | R3 ; encodeur exécutable (manque M4) |

### R0 — le lecteur v0 (système, sans entraînement)

C'est la **priorité** : un lecteur au niveau **système**, avec le moteur existant et un modèle externe, pour
établir la cible avant de la porter dans le natif.

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R0.1** | **graphe de document** : régions typées (titre, section, paragraphe, [tableau](../theorie/glossaire/entrees/tableau.md), code, maths, figure), offsets, provenance ; parseurs PDF/HTML/DOCX/Markdown ; sans modèle | ✅ **51 pages**, fidélité **1,000** | 50 pages découpées, provenance exacte, rejeu identique |
| **R0.2** | **[contrôleur de lecture](../theorie/gloss
… [5462 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '8,26p' docs/methode/portes.md; echo \"=== continuite 80-125 ===\"; sed -n '80,125p' docs/methode/continuite.md", "description": "Lire portes.md et continuité"}`

  ```
bash tools/toutes-les-portes.sh
```

Elle lance **toutes** les `tools/porte-*.sh`, séquentiellement, **sans s'arrêter à la première rouge** (on veut le
[tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
**plusieurs heures** sur Hauru (le compte est dans [l'état](../pilotage/en-cours.md) ; ≈5 h le 25/11 ; certaines entraînent de petits modèles,
d'autres utilisent les [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md) ; `porte-deepseek` est **hors réseau** et rapide).
La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
**de circonstance** (heartbeat rafraîchi, **repassée verte**). La liste et le diagnostic sont dans
[`references-non-regression.md`](../pilotage/references-non-regression.md) ; `porte-deepseek` est **incluse** et verte.

## Où est le registre (et comment lire le verdict)

Le registre n'est **pas** à la racine : il est écrit dans le dossier des journaux, par défaut
`work/portes-<MMJJ>-<HHhMM>/registre.txt` (variable `JOURNAUX`). **`/tm
… [3303 caractères tronqués]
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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date && git status --porcelain && echo \"=== mtimes ===\" && ls -l --time-style=+%H:%M:%S AGENTS.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/references-non-regression.md docs/methode/contexte.md docs/methode/p … [122 caractères tronqués]`

  ```
mer 25 nov 2026 22:07:36 EST
 M AGENTS.md
 M docs/methode/portes.md
 M docs/pilotage/references-non-regression.md
 M docs/pilotage/roadmap.md
 M docs/theorie/glossaire.md
 M docs/theorie/parcours.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
=== mtimes ===
-rw-r--r--. 1 stephane stephane 10013 22:07:26 AGENTS.md
-rw-r--r--. 1 stephane stephane  6660 21:47:32 docs/methode/contexte.md
-rw-r--r--. 1 stephane stephane  4905 22:07:26 docs/methode/portes.md
-rw-r--r--. 1 stephane stephane 11520 22:00:56 docs/pilotage/en-cours.md
-rw-r--r--. 1 stephane stephane  4074 22:07:26 docs/pilotage/references-non-regression.md
-rw-r--r--. 1 stephane stephane 40927 22:05:27 docs/pilotage/roadmap.md
=== AGENTS diff ===
diff --git a/AGENTS.md b/AGENTS.md
index 96e53ae8d..098651a3d 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -26,7 +26,7 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
    rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
    `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle
… [811 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== ROADMAP DIFF ===\"; git diff docs/pilotage/roadmap.md; echo \"=== REFS DIFF ===\"; git diff docs/pilotage/references-non-regression.md; echo \"=== PORTES DIFF ===\"; git diff docs/methode/portes.md | head -40", "descriptio … [40 caractères tronqués]`

  ```
=== ROADMAP DIFF ===
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index 96b5878ec..ad0f94dd5 100644
--- a/docs/pilotage/roadmap.md
+++ b/docs/pilotage/roadmap.md
@@ -109,7 +109,7 @@ Project starts 2026-10-29
 [R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
 [R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
 [N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32
-[N2] lasts 4 days and is 100% complete and is colored in #2e7d32
+[N2] lasts 4 days and is 80% complete and is colored in #b26a00
 [N4] lasts 2 days and is 50% complete and is colored in #b26a00
 [N5] lasts 1 day and is colored in #9e9e9e
 [A8.0/A8.3a] starts at [A1–A8]'s end
=== REFS DIFF ===
diff --git a/docs/pilotage/references-non-regression.md b/docs/pilotage/references-non-regression.md
index 6f86f5003..b8f9bef59 100644
--- a/docs/pilotage/references-non-regression.md
+++ b/docs/pilotage/references-non-regression.md
@@ -17,7 +17,7 @@
 | toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
 | une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne 
… [1870 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"write_text\\|open(\\|json.dump\\|argparse\\|--status\" tools/sessions.py | head -25; echo \"=== run ===\"; python3 tools/sessions.py --status 2>&1 | head -30; echo \"=== git status after ===\"; git status --porcelain | head … [71 caractères tronqués]`

  ```
6:sessions consultent `--status` avant de claim, et `--check --strict` refuse les
23:import argparse
140:        chemin.write_text(f"""# Plan de session — {s['id']}
245:        (r / ETAT).write_text("### Session `a` — test\n", encoding="utf-8")
248:        (d / "plan.md").write_text(
256:        (b / "plan.md").write_text(
263:        (d / "plan.md").write_text(
269:        (d / "plan.md").write_text(
279:        (r / "work/ressources.json").write_text(
280:            json.dumps({"claims": [{"session": "a"}], "queue": []}), encoding="utf-8")
281:        (d / "plan.md").write_text(
292:        (r / ETAT).write_text("### Session `a` — test\n### Session `b` — test\n",
294:        (d / "plan.md").write_text(
300:        (b / "plan.md").write_text(
329:    ap = argparse.ArgumentParser(description=__doc__)
331:    ap.add_argument("--status", action="store_true")
=== run ===
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 29506 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) 
… [3811 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"subprocess\\|git \\|os.system\\|add(\" tools/sessions.py | head -15; echo \"=== cached stat ===\"; git diff --cached --stat; echo \"=== worktree stat ===\"; git diff --stat | head", "description": "Vérifier si sessions.py t … [22 caractères tronqués]`

  ```
=== cached stat ===
 AGENTS.md                                  | 2 +-
 docs/methode/portes.md                     | 4 ++--
 docs/pilotage/references-non-regression.md | 2 +-
 docs/pilotage/roadmap.md                   | 2 +-
 docs/theorie/glossaire.md                  | 2 +-
 docs/theorie/parcours.md                   | 4 ++--
 6 files changed, 8 insertions(+), 8 deletions(-)
=== worktree stat ===
 drave-core/gpu/drave_gpu.cu  |   75 +++
 drave-core/gpu/drave_gpu.ptx | 1307 ++++++++++++++++++++++++++++++------------
 drave-core/src/gpu.rs        |   98 +++-
 drave-core/src/main.rs       |   48 +-
 4 files changed, 1161 insertions(+), 367 deletions(-)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work/portes-1125-05h00/ 2>&1 | head -3; echo \"=== code non nuls ===\"; awk '$1 ~ /^porte-/ && $2' work/portes-1125-05h00/registre.txt 2>&1 | head -8; echo \"=== compte ===\"; awk '$1 ~ /^porte-/' work/portes-1125-05h00/registre.t … [209 caractères tronqués]`

  ```
porte-a2.6-experts.log
porte-adaptateur-sortie.log
porte-audit-drapeaux.log
=== code non nuls ===
porte-indice 1 876
porte-melange 1 110
porte-sessions 1 0
=== compte ===
94
91
porte-sessions 1 0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"Chargement facultatif\\|Par défaut\" AGENTS.md; grep -n \"Règle d'or\\|AGENTS.md.*en-cours\" docs/methode/contexte.md | head -3; echo \"=== en-cours key lines ===\"; sed -n '9,10p;21p;42p;45p;72,73p;80,85p' docs/pilotage/en … [65 caractères tronqués]`

  ```
92:> **Chargement facultatif.** Sauf `en-cours` (toujours lu), les documents de cette table, `roadmap`, `reports/` et
95:> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
7:> **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche. Tout le reste est
14:| **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
36:- **Début** : `AGENTS.md` + `en-cours` (« Sessions en cours » + « Les chantiers et leurs bloquants » +
=== en-cours key lines ===
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
> rendent un **diff** (voir [continuité](../methode/continuite.md)).
### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(en pause)*
- **Fait** : Huffman **×2,10** (invariant par permutation) ; préfixe **−38/−45 %** ; **codec `liste-h`** (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ; non-FFN quantifié **3,61 Mo** ; sortie **0,952**/**0,971** ; **alerte** : 73 M ne re
… [1311 caractères tronqués]
  ```

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "Audit des 6 frictions — état du 25/11 22:10, aucun fichier écrit. (Docs modifiés en direct par une autre passe sur la règle 3 `awk` ; mes citations restent valides.)\n\n1. T0 — CORRIGÉ. `AGENTS.md` §3 : « Sauf `en-cours` (toujours lu)… … [2559 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Audit terminé, 6 points vérifiés sans écrire

**1. T0 — CORRIGÉ.** `AGENTS.md` §3 : « **Chargement facultatif.** Sauf `en-cours` (toujours lu)… » et « Par défaut : `AGENTS.md` + `en-cours` + un document de tâche ». Identique à la « Règle d'or » de `docs/methode/contexte.md` : « `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche ». (Corrigé au commit e01af2b0b.)

**2. Détenteur / sessions — CORRIGÉ.** `docs/pilotage/en-cours.md` l.9 : « **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres rendent un **diff** » (+ l.16-17). `a9775987` est « *(en pause)* » (l.21), confirmé par son `plan.md` (« État : en pause »). Le compte « (14 terminés, 1 ouvert) » a disparu de « sessions / mandats | **240** / **15** » ; il ne subsiste que dans un rapport daté (`reports/rapport-cloture-sessions.md`). Vérifié : `--status` donne 1fb7c4cb actif, a977 en pause.

**3. `liste-h` — PARTIEL.** Fait (l.42) : « codec `liste-h` (parité **1,4·10⁻⁴** ; décodeur **Rust** : même PPL que numpy) ». Prochaine action (l.45) : « **campagne de nuit** (`tools/nuit-listes.sh`), puis `quant: "liste-h"` dans DRVM + parité de logits ». La contradiction littérale a disparu (Fait ne dit plus « dans DRVM »), mais `reports/rapport-drvm-listes.md` documente déjà un DRVM `quant="liste-h"` et une « Parité de logits … 1,41·10⁻⁴ », et `natif-plan.md` #5 dit « `liste-h` dans DRVM ✅ fait ». Le nouveau périmètre (modèle de la nuit ? Rust vs numpy ?) n'est pas nommé.

**4. R0.7 — CORRIGÉ.** Table des chantiers (l.85) : « R — le lecteur | **J4** » ; R0.7 n'est plus la ligne ouverte. `roadmap.md` l.255 : R0.7 « — (livré ; la prochaine mesure est la **signature V14 multilingue**) ». Ligne ouverte = **J4**. Résidu : l.31 « B13 et R0.7 attendent J4 ».

**5. Passe 91/3 — CORRIGÉ.** en-cours l.3 « passe 94 portes, **91/3** » ; l.73 : `sessions` « **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ». `references-non-regression.md` l.7 : « **94 portes, 91 vertes, 3 rouges** — `indice` … `melange` structurelles ; `sessions` … rejouée verte après la passe ». Aucun « 91/2 ». Registre `work/portes-1125-05h00/registre.txt` : 94 lignes, 91 à 0, 3 non nulles (`indice`, `melange`, `sessions`).

**6. R4.4 — CORRIGÉ pour la double liste.** « non bloqué, à faire » (roadmap l.357) = A6.2, N, N4, A8.3b, S, L : R4.4 absent. Il ne reste que dans « Ce qui est bloqué » (l.373 : « pas de **vérité humaine** sur les scans réels »). Résidu de statut : `programme-r.md` l.37 « **R4.4 close avec limites** » vs roadmap l.306 « **ouvert sur les scans réels** » ; R4.4 absent de la liste « bloqué, nommé » (l.361).

**Note : 7,5/10** « prêt à agir sans supervision ». Les 2 plus fragiles : **#3** (prochaine action `liste-h` indistinguable d'un travail déjà consigné) et **#6** (R4.4 « close » vs « ouvert » selon le document).

*Réserve : docs édités en direct pendant l'audit (passe concurrente sur `awk` règle 3, 22:07) ; constat figé à 22:10. Aucune écriture de ma part.*

