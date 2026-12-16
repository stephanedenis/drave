# Session DSH — relecture

- identifiant : `85dc69d6-3636-43d2-a55c-e88f902764ea`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 16:35:09
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission STRICTEMENT LECTURE SEULE (ne crée/modifie AUCUN fichier, ne commit pas) : vérifier la cohérence finale : `docs/pilotage/en-cours.md` (≤2000 mots ; lien synthèse valide ; compta 1099/1583/155/112), `docs/produit/interactions.md` (tous les fichiers `tools/tests/interactions/test_*.py` référencés existent, aucun lien relatif mort), `docs/pilotage/plan-interactions.md`, `journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md` et `plan-autonome-2.md` (cohérence 494 tests/13 portes/21 bugs), `journal/README.md` (liens), `git status --short` (fichiers modifiés/untracked : distinguer ceux de la session e860c41f / autres sessions 5bfd42e1, sans modifier), `git log -5 --oneline`. Exécute sans modifier : `python3 tools/verifie_en_cours.py`, `python3 tools/revue_documentation.py`, `python3 tools/verifie_journal.py`, `python3 tools/verifie_backlog.py`, `python3 tools/verifier_schemas.py`, `bash tools/porte-tableaux.sh`, `python3 tools/taille_documents.py` (note les dépassements nommés). Signale uniquement les écarts/risques précis ou « conforme » ≤8 lignes. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Vérification en lecture seule de la cohérence documentaire et des outils

- **bash** `{"command": "git status --short; echo \"---LOG---\"; git log -5 --oneline; echo \"---BRANCH---\"; git branch --show-current", "description": "Check git status, log, branch"}`

  ```
M  docs/pilotage/en-cours.md
MM journal/2026-12-16/README.md
MM journal/2026-12-16/distribue.md
MM journal/2026-12-16/docs.md
MM journal/2026-12-16/memoire.md
MM journal/2026-12-16/mesures.md
MM journal/2026-12-16/modele.md
MM journal/2026-12-16/moteur.md
MM journal/2026-12-16/portes.md
MM journal/README.md
MM journal/sessions/3d2812b8-9fbc-48b5-a8d7-77420a6e5498/digest.md
MM journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
MM journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
MM journal/sessions/MANIFEST.md
MM journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
MM journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
M  reports/rapport-vague2-programme-i.md
---LOG---
50d359178 Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel : critère non atteint, meilleur compromis 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 % ; N1 classique reste défaut
112944d27 Programme I — vagues 26/27 : A291/A297 fuzz sessions 150 appels + 3 bugs corrigés, A294/A298 fuzz socle 150 appels + 2 surrogates corrigés, A295 routeur seed 2 300 requêtes
7d439c892 Programme I — vague 25 : A285 HTTP brut 21 requêtes (codes 200/400/403/404/414
… [477 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_en_cours.py; echo \"EXIT=$?\"", "description": "Run verifie_en_cours"}`

  ```
en-cours · 1989 mots · 7 sections · 3 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
EXIT=0
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"EXIT=$?\"", "description": "Run revue_documentation"}`

  ```
revue de documentation · 1099 fiche(s) · 1583 JSON · 155 doc(s) · 112 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
EXIT=0
  ```

- **bash** `{"command": "python3 tools/verifie_journal.py; echo \"EXIT=$?\"", "description": "Run verifie_journal"}`

  ```
journal · 74 jour(s) · 384 session(s) · 4276 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
EXIT=0
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py; echo \"EXIT=$?\"", "description": "Run verifie_backlog"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 49 · lignes sans fiche 1 · arêtes dures 65 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (5) : A6.2, I09, I12, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
EXIT=0
  ```

- **bash** `{"command": "python3 tools/verifier_schemas.py; echo \"EXIT=$?\"", "description": "Run verifier_schemas"}`

  ```
schémas · 496 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
EXIT=0
  ```

- **bash** `{"command": "bash tools/porte-tableaux.sh; echo \"EXIT=$?\"", "description": "Run porte-tableaux"}`

  ```
✅ 2375 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6546 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-16)
EXIT=0
  ```

- **bash** `{"command": "python3 tools/taille_documents.py; echo \"EXIT=$?\"", "description": "Run taille_documents"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    7852    431   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4758    288   T1   2800  reports/README.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2145    227   T1   2500  docs/implantation/format-rsn.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1989    159   T0   2000  docs/pil
… [660 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des documents ciblés et vérification des liens/cohérences

- **bash** `{"command": "ls tools/tests/interactions/test_*.py 2>/dev/null | sort; echo \"---FILES---\"; ls -la journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/", "description": "List interaction tests and session dir"}`

  ```
tools/tests/interactions/test_actions.py
tools/tests/interactions/test_api_contrats.py
tools/tests/interactions/test_api_diagnostic.py
tools/tests/interactions/test_api_enveloppes_valides.py
tools/tests/interactions/test_api_executeur.py
tools/tests/interactions/test_api_socle_corrompu.py
tools/tests/interactions/test_api_socle_promotion.py
tools/tests/interactions/test_api_tls_reseau.py
tools/tests/interactions/test_api_ttl_quota.py
tools/tests/interactions/test_artefacts_socle.py
tools/tests/interactions/test_audit_securite.py
tools/tests/interactions/test_cas_usage.py
tools/tests/interactions/test_catalogue.py
tools/tests/interactions/test_chaines_promotion.py
tools/tests/interactions/test_charge_http_finale.py
tools/tests/interactions/test_charge_tls_roles.py
tools/tests/interactions/test_cli_persistance.py
tools/tests/interactions/test_cli_promotion_sidecar.py
tools/tests/interactions/test_cli_serveur.py
tools/tests/interactions/test_cli_serveur_tls_roles.py
tools/tests/interactions/test_cli_sessions_typed.py
tools/tests/interactions/test_coherence_catalogue_diagnostic.py
tools/tests/interactions/test_concurrence_promotion_processus.py
tools/tests/interactions/test_concurrence
… [4144 caractères tronqués]
  ```

- **bash** `{"command": "git status --porcelain=v1; echo \"---STAGED---\"; git diff --cached --name-status; echo \"---UNSTAGED---\"; git diff --name-status; echo \"---UNTRACKED---\"; git ls-files --others --exclude-standard", "description": "Detailed git status breakdown"}`

  ```
---STAGED---
---UNSTAGED---
---UNTRACKED---
  ```

- **read** `{"file_path": "docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "docs/produit/interactions.md"}`
- **read** `{"file_path": "journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md"}`
- **read** `{"file_path": "journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-16, 16 h 35 HNE (**programme I** 8 mesurées + I09/I12 partiels + A3/A4 ; **N1 neural q28** 100 % aléatoire / 99,28 % lexical ; **naturel** F1 0,295/0,395, critère non atteint ; N1 réel 28/64 ; N6.6f 11 cas ; critère v3 2/3 ; N4.9 35/40 ; N2 2,6835 ; **1 099 f. / 1 583 JSON**)**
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
17: >
… [13758 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/interactions.md</path>
<type>file</type>
<content>
1: # Programme I — la console, l'API et l'UI des interactions
2: 
3: > **Ce que ce document est.** La **notice d'usage** du programme I (formats, actions,
4: > interactions, socle sémantique, exécuteur, cas d'usage pilotes). Elle dit comment lancer la
5: > console, l'API HTTP et l'UI locale, quelles commandes existent, ce qu'elles garantissent et
6: > ce qu'elles ne font pas. La **théorie** est dans
7: > [`interactions-modules.md`](../theorie/interactions-modules.md), la **charte** dans
8: > [`programme-i.md`](../pilotage/programme-i.md), le **plan** dans
9: > [`plan-interactions.md`](../pilotage/plan-interactions.md), les **résultats** dans
10: > [`reports/`](../../reports/) (fiches I01–I09) et l'**état** dans
11: > [`en-cours.md`](../pilotage/en-cours.md).
12: >
13: > **État au 2026-12-16** : I01–I08 et I10–I11 **mesurés**, I09 **partiel** (`drave-n0` non
14: > entraîné, `torch` absent), I12 **partiel** (réseau/jeton/quota/sessions/persistance ;
15: > FUSE/OntoWave différés) ; **hors ligne, CPU, bibliothèque standard**.
16: 
17: ## 1. Démarrage
18: 
19: Tout se la
… [19687 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md</path>
<type>file</type>
<content>
1: # Plan de session — programme I (formats, actions, interactions, socle sémantique)
2: 
3: > **Mandat demandé par l'humain le 2026-12-16** : « fais-en notre nouveau plan de travail à grande
4: > échelle et commence la planification détaillée pendant que l'autre session dsh continue. »
5: > La session 5bfd42e1 poursuit ses chantiers N/A/B/R ; cette session ouvre le **programme I** et
6: > en écrit la charte, le plan détaillé et les fiches de backlog.
7: 
8: - **Session** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b`
9: - **Rôle** : **Programme I — les interactions** : formats, actions, protocole d'interaction, socle sémantique neutre (Panini-FS).
10: - **Périmètre** : `docs/theorie/interactions-modules.md`, `docs/pilotage/programme-i.md`, `docs/pilotage/plan-interactions.md`, `docs/pilotage/backlog/I*.md`, `docs/pilotage/backlog/index.md`, `docs/pilotage/backlog/dependances.md`, `tools/verifie_backlog.py`, `tools/carte_decisions.py`, `docs/schemas/backlog-dependances.svg`, `docs/schemas/chantiers-decision.svg`, `docs/README.md`, `docs/pi
… [25253 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md</path>
<type>file</type>
<content>
1: # Plan de travail autonome — vague 2 (13 h → 17 h, session `e860c41f`)
2: 
3: > **Mandat humain (2026-12-16)** : « continue en autonomie totale jusqu'à 17h. utilise les
4: > subagents pour paralléliser et travailler jusqu'à 17h sans t'arrêter ».
5: > **Début** : 2026-12-16 13 h 08 HNE · **Fin** : 17 h 00 HNE.
6: > **Indépendance** : aucune dépendance à la session `5bfd42e1` ; ses fichiers réservés
7: > (`tools/n1_neural_rsn.py`, `tools/tests/test_n1_neural_rsn.py`, etc.) ne sont ni lus pour
8: > modification ni touchés. Les seuls fichiers partagés (`roadmap`, `en-cours`, `reports/`),
9: > sont mis à jour par le **principal** en passes courtes.
10: 
11: ## 1. Règles de la vague 2 (sous-agents)
12: 
13: 1. **Un sous-agent = un territoire de fichiers disjoint**, brief autoporteur, **sans commit**,
14:    **sans toucher** `en-cours`, `roadmap`, `AGENTS.md`, `journal/`, ni les fichiers d'un autre
15:    sous-agent. Il rend un **diff + preuves** (commandes et sorties) au principal.
16: 2. Les sous-agents écrivent uniquement l
… [10442 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des références de tests, liens relatifs et git status actualisé

- **bash** `{"command": "git status --short; echo \"---STAGED---\"; git diff --cached --name-status; echo \"---UNSTAGED---\"; git diff --name-status; echo \"---UNTRACKED---\"; git ls-files --others --exclude-standard; echo \"---LOG---\"; git log -5 --oneline", "description": "Re-check git status and log"}`

  ```
---STAGED---
---UNSTAGED---
---UNTRACKED---
---LOG---
6ef4841d9 Programme I — clôture finale vague 2 : 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés, synthèse A13–A298 (6 formats/9 modules/3 capacités/34 commandes/36 clés)
50d359178 Journal — heartbeat session 5bfd42e1 à 16 h 30 ; N1 neural naturel : critère non atteint, meilleur compromis 9/61 exact (14,75 %), F1 0,431, gabarits 97,5/97,5 % ; N1 classique reste défaut
112944d27 Programme I — vagues 26/27 : A291/A297 fuzz sessions 150 appels + 3 bugs corrigés, A294/A298 fuzz socle 150 appels + 2 surrogates corrigés, A295 routeur seed 2 300 requêtes
7d439c892 Programme I — vague 25 : A285 HTTP brut 21 requêtes (codes 200/400/403/404/414/501/505, 0×500), A286 BrokenPipe/ConnectionReset propres dans _send et handle_error (4 tests)
f3a2f6fae Programme I — vague 25 : A282/A283 fuzz formats.rendre 150 corps ×6 (900 appels) + 2 bugs corrigés (surrogates UTF-8, caractères interdits XML)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho \"=== test refs presentes dans interactions.md ===\"\ngrep -oE 'tools/tests/interactions/test_[A-Za-z0-9_]+\\.py' docs/produit/interactions.md | sort -u > /tmp/refs_inter.txt\nwc -l /tmp/refs_inter.txt\nmissing=0\nwhile read -r f; … [936 caractères tronqués]`

  ```
=== test refs presentes dans interactions.md ===
0 /tmp/refs_inter.txt
missing=0
=== test_*.py existants non referencés ===
tools/tests/interactions/test_actions.py
tools/tests/interactions/test_api_contrats.py
tools/tests/interactions/test_api_diagnostic.py
tools/tests/interactions/test_api_enveloppes_valides.py
tools/tests/interactions/test_api_executeur.py
tools/tests/interactions/test_api_socle_corrompu.py
tools/tests/interactions/test_api_socle_promotion.py
tools/tests/interactions/test_api_tls_reseau.py
tools/tests/interactions/test_api_ttl_quota.py
tools/tests/interactions/test_artefacts_socle.py
tools/tests/interactions/test_audit_securite.py
tools/tests/interactions/test_cas_usage.py
tools/tests/interactions/test_catalogue.py
tools/tests/interactions/test_chaines_promotion.py
tools/tests/interactions/test_charge_http_finale.py
tools/tests/interactions/test_charge_tls_roles.py
tools/tests/interactions/test_cli_persistance.py
tools/tests/interactions/test_cli_promotion_sidecar.py
tools/tests/interactions/test_cli_serveur.py
tools/tests/interactions/test_cli_serveur_tls_roles.py
tools/tests/interactions/test_cli_sessions_typed.py
tools/tests/interactions/test_coherence_catalo
… [3841 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/plan-interactions.md"}`
- **read** `{"file_path": "journal/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/plan-interactions.md</path>
<type>file</type>
<content>
1: # Le plan détaillé du programme I — vagues, fichiers, portes
2: 
3: > **Ce que ce document est.** Le **plan d'exécution** du programme I : vagues de travail, fichiers
4: > et dossiers à créer, portes d'acceptation, contrôles négatifs, parallélisation et
5: > **coexistence** avec la session `5bfd42e1`. **État au 2026-12-16 : planification détaillée v0.**
6: > La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), la charte
7: > [`programme-i.md`](programme-i.md), les contrats [`backlog/index.md`](backlog/index.md).
8: > **Ne pas charger par défaut** : on charge la fiche de la vague en cours.
9: 
10: ## 1. Principes d'exécution
11: 
12: 1. **Contrats d'abord** : aucune implémentation avant le contrat, le schéma et la porte (vague 0).
13: 2. **Classique d'abord, natif ensuite** : I1–I2 sont classiques, déterministes, hors ligne ; le
14:    natif (I09) ne vient qu'avec un corpus et un A/B sur la même RSN.
15: 3. **Zéro dépendance** : bibliothèque standard Python, pas de framework web, pas de clé, pas de
16:    réseau par défaut ; sympy 
… [20930 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/README.md</path>
<type>file</type>
<content>
1: # Journal
2: 
3: Le journal consigne les **événements datés**, avec des liens vers le reste : les
4: **mesures** sont dans `reports/` (une fiche par expérience) et l'**état** dans
5: `docs/pilotage/en-cours.md` — convention : `docs/methode/organisation-du-depot.md`.
6: Tout horodatage est en heure locale de la machine (**HAE = EDT, UTC−4**).
7: 
8: **Une journée = un dossier** `journal/AAAA-MM-JJ/` : `README.md` (index), les thèmes
9: et les autres pièces datées. Les sessions DSH sont dans `journal/sessions/<id>/` ;
10: chaque rapport renvoie à son jour et à `en-cours`.
11: 
12: ## Journées
13: 
14: | jour | index | thèmes |
15: |---|---|---|
16: | **2026-12-16** | [2026-12-16/README.md](2026-12-16/README.md) | [distribue](2026-12-16/distribue.md) · [docs](2026-12-16/docs.md) · [memoire](2026-12-16/memoire.md) · [mesures](2026-12-16/mesures.md) · [modele](2026-12-16/modele.md) · [moteur](2026-12-16/moteur.md) · [portes](2026-12-16/portes.md) |
17: | **2026-12-15** | [2026-12-15/README.md](2026-12-15/README.md) | [distribue](2026-12-15/distribue.md) · [docs](2026-12-15/docs.
… [50616 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des références de tests pointées et du commit de clôture

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho \"=== refs dotted test modules dans interactions.md ===\"\ngrep -oE 'tools\\.tests\\.interactions\\.test_[A-Za-z0-9_]+' docs/produit/interactions.md | sort -u > /tmp/refs_dot.txt\nwc -l < /tmp/refs_dot.txt\nmiss=0\nwhile read -r m … [1026 caractères tronqués]`

  ```
=== refs dotted test modules dans interactions.md ===
96
missing=0
=== doublons dans la liste ===
tools.tests.interactions.test_hotes_reseau
=== synthese link check ===
-rw-r--r--. 1 stephane stephane 10630 16 déc 16:26 reports/rapport-vague2-programme-i.md
synth link: synthèse vague 2 -> ../../reports/rapport-vague2-programme-i.md exists= True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ngit show --stat --oneline 6ef4841d9 | head -60\necho \"=== parents/status ===\"\ngit status --short\ngit rev-parse HEAD", "description": "Inspect closure commit and current status"}`

  ```
6ef4841d9 Programme I — clôture finale vague 2 : 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés, synthèse A13–A298 (6 formats/9 modules/3 capacités/34 commandes/36 clés)
 docs/pilotage/en-cours.md                          |  2 +-
 journal/2026-12-16/README.md                       |  9 +--
 journal/2026-12-16/distribue.md                    |  4 +-
 journal/2026-12-16/docs.md                         |  4 +-
 journal/2026-12-16/memoire.md                      |  4 +-
 journal/2026-12-16/mesures.md                      |  4 +-
 journal/2026-12-16/modele.md                       |  9 +--
 journal/2026-12-16/moteur.md                       |  4 +-
 journal/2026-12-16/portes.md                       |  4 +-
 journal/README.md                                  |  4 +-
 journal/THEMES.md                                  |  2 +-
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md | 27 +++++++++
 .../rapport.md                                     | 16 ++---
 journal/sessions/MANIFEST.md                       |  4 +-
 .../e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md | 69 ++++++++++++++++++++++
 .../rapport.md                                     | 16 ++---
 reports/rappo
… [164 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\npython3 - <<'PY'\nimport re,os\nfor p in ['journal/README.md']:\n    base=os.path.dirname(p)\n    txt=re.sub(r'```.*?```','',open(p).read(),flags=re.S)\n    bad=[]\n    for m in re.finditer(r'\\[[^\\]]*\\]\\(([^)]+)\\)',txt):\n         … [430 caractères tronqués]`

  ```
journal/README.md liens morts: 0 []
=== grep stale en-cours ===
127:| **I — les interactions** | **I09, I12 (partiels)** | `torch` absent pour une tête native DRVM ; FUSE/OntoWave/TLS différés | A5 clôture (repli A6–A8) |
137:**I** : six fiches mesurées ; suite I04, I06, I07, I08.
  ```

### 🤖 Assistant

⏵ Nettoyage des fichiers temporaires hors dépôt

- **bash** `{"command": "rm -f /tmp/refs_inter.txt /tmp/exist_inter.txt /tmp/refs_dot.txt && git status --short && echo CLEAN_OK", "description": "Remove own temp files and confirm clean tree"}`

  ```
CLEAN_OK
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Conforme : verifie_en_cours (1989 mots), revue_documentation (1099/1583/155/112), verifie_journal (4276 liens), verifie_backlog, verifier_schemas, porte-tableaux.\nÉcart outil : taille_documents EXIT=1 — 5 dépassements pré-existants :  … [1110 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Conforme : verifie_en_cours (1989 mots), revue_documentation (1099/1583/155/112), verifie_journal (4276 liens), verifie_backlog, verifier_schemas, porte-tableaux.
Écart outil : taille_documents EXIT=1 — 5 dépassements pré-existants : AGENTS.md 1212/1200, docs/README 1087/1000, carte.md 1117/1100, reports/README 4758/2800, T0 4397/4000.
en-cours.md : lien synthèse OK ; écarts de comptage : « 8 mesurées » (l.3, 65) alors que 10 fiches mesurées (I01–I08, I10, I11) ; « Ce qui reste » l.137 cite encore « suite I04, I06, I07, I08 » et l.127 « A5 clôture » alors que ces items sont livrés.
interactions.md : 96 références tools.tests.interactions.test_* toutes existantes, 0 lien relatif mort ; doublon test_hotes_reseau (l.201 et 203).
plan-interactions.md : §9 conserve des chiffres antérieurs (I01 120/120, sonde 0,2, I05 8 modules, I07 60 surfaces) vs final 144/144, 0,1667, 9 modules, 72 surfaces ; en-tête encore « v0 ».
plan.md et plan-autonome-2.md : cohérents sur 494 tests / 13 portes I / 21 bugs.
journal/README.md : 0 lien mort ; git status --short vide (arbre propre, aucune untracked) ; HEAD 6ef4841d9 (git log -5 : 6ef4841d9, 50d359178, 112944d27, 7d439c892, f3a2f6fae).
Note git : avant le commit 6ef4841d9 (fait pendant le contrôle), modifs en-cours/rapport-vague2 = e860c41f ; journal auto-régénéré = 5bfd42e1/3d2812b8.

