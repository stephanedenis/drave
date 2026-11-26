# Session DSH — relecture

- identifiant : `ac3f3c09-2ed3-44b7-a0ea-c3549d496796`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-26 17:47:02
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu modifies UNIQUEMENT docs/methode/continuite.md : deux sections ajoutées, ≤ 45 lignes au total, style du fichier. Ne touche ni AGENTS.md, ni docs/pilotage/en-cours.md, ni roadmap, ni journal/, ni tools/. Ne commit pas. Réponds en français.

CONTEXTE. (1) La session DSH f0a900f6 a perdu 27 h dans deux pas de raisonnement dégénérés (8 h 47 et 18 h 17 ; « **the » = 90 % puis 98 % des mots ; délai inter-token de 11 ms à 81 s ; plafond maxTokens 256 000 et reasoningEffort max). Ce n'était ni un outil bloqué ni le réseau : l'agent principal ne pouvait plus rien faire, et seul l'Échap de l'humain a clos les pas. Un outil `tools/garde_boucle.py` est écrit en parallèle : il relit une trace DSH et signale ces pas. (2) Consigne de l'humain : utiliser beaucoup de sous-agents pour l'exécution afin que l'agent principal reste en coordination.

À ÉCRIRE (français, liens relatifs valides, pas d'ASCII art, respecte la longueur du fichier et son ton).
- Section « L'agent principal coordonne, les sous-agents exécutent » : 2 à 4 sous-agents par cycle pour les tâches indépendantes (recherche, mesure, outil, fiche) ; brief autoporteur (chemin du dépôt, conventions, livrable attendu, preuves à rendre) ; les sous-agents ne touchent jamais en-cours/roadmap/AGENTS/journal et ne commitent pas ; ils rendent un diff et les preuves (commandes, chiffres) ; l'agent principal garde l'état, l'intégration, les portes et le commit ; une seule session écrit l'état. Règle : tout ce qui prend plus de ~10 min ou qui est parallélisable part en sous-agent ; l'agent principal ne garde que la coordination et les gestes courts.
- Section « Surveiller le débit d'un pas » : un pas de plus de 30 min sans résultat est un pas suspect ; symptômes (répétition, délai inter-token qui monte) ; geste (Échap, puis relire la trace avec tools/garde_boucle.py, relancer avec un objectif plus étroit) ; les chiffres de l'incident (8 h 47 / 18 h 17, 90 % / 98 %, 11 ms → 81 s) et la cause de porte (maxTokens 256 k + reasoningEffort max, sans échéance) ; la règle : ne jamais attendre des heures.

VÉRIFIE ensuite : `python3 tools/taille_documents.py` (le document doit rester dans son budget) et `python3 tools/revue_documentation.py` si le script existe (signale ce qu'il dit de TON fichier, ne corrige rien hors de ce fichier). LIVRABLE : le diff exact et la sortie des vérifications.
Your parent agent id is "757b47b5-f578-4090-a0a9-84794bf7e342". Before you finish, send your result to that agent with send_message({ agent_id: "757b47b5-f578-4090-a0a9-84794bf7e342", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture du fichier cible et de ses conventions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l docs/methode/continuite.md && ls tools/ | head -50", "description": "Count lines and list tools"}`

  ```
141 docs/methode/continuite.md
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_tableaux.py
boucle-cerveau.sh
boucle_directe.py
bpb_natif.py
bruit_entree.py
budget_execution_locale.py
c4_retard.sh
c8_carte_profondeur.sh
c8_corpus.sh
c8_entrainer_tete.py
[stderr]
ls: write error: Broken pipe
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
1: # Continuité — cycles longs, sous-agents, état unique
2: 
3: > **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
4: > [`en-cours`](../pilotage/en-cours.md). Ni planning ni résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
5: >
6: > **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa
7: > **prochaine action**, et que la roadmap est à jour.
8: 
9: ## 1. Les cycles DSH
10: 
11: | réglage | valeur | pourquoi |
12: |---|---|---|
13: | `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif : on ne s'arrête pas à 20 ou 50 rounds |
14: | goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
15: | reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |
16: | fin de cycle | résultat + fiche + commit + `en-cours` + roadmap | jamais « le temps est écoulé » |
17: 
18: - **Un cycle = un sous-chantier**, pas un round : plusieurs heures et 
… [6960 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des outils et des références au fichier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la tools/garde_boucle.py tools/taille_documents.py tools/revue_documentation.py 2>&1; echo '--- refs avec ancre ---'; grep -rn \"continuite.md#\" --include=*.md . | head -20; echo '--- refs nues ---'; grep -rln \"methode/continui … [82 caractères tronqués]`

  ```
ls: cannot access 'tools/garde_boucle.py': No such file or directory
-rw-r--r--. 1 stephane stephane 17055 25 nov 22:31 tools/revue_documentation.py
-rw-r--r--. 1 stephane stephane  8082 25 nov 13:21 tools/taille_documents.py
--- refs avec ancre ---
--- refs nues ---
./reports/rapport-r03-banc-durci.md
./reports/rapport-corpus-gele.md
./tools/tests/documents/corpus/tableau/en-cours.md
./journal/sessions/71d57f53-8b41-4220-84dd-7bb9eedc88d9/digest.md
./journal/sessions/71d57f53-8b41-4220-84dd-7bb9eedc88d9/rapport.md
./journal/sessions/71d57f53-8b41-4220-84dd-7bb9eedc88d9/plan.md
./journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md
./journal/sessions/0b69f616-5c75-4c34-b97a-ae05564812af/digest.md
./journal/sessions/22e518ee-81b8-4081-ae1b-f0d7a777a1d7/digest.md
./journal/sessions/3de141c0-089b-4ceb-8a2e-bd6d83044a5f/digest.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --porcelain | head -20 && git log --oneline -3", "description": "Show git status and recent log"}`

  ```
M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
a4882b240 DOCS — SOUS-MODULES : SEUL tools/structures EST LOCAL ; tools/docwatch EST PUBLIC ET SE RÉCUPÈRE
efca0a383 DOCS — CHAMPS DE SESSION : DOUZE (ONZE + FAIT) DANS CONTINUITE, PILOTAGE ET PLAN-TRAVAIL
56e3d6a6e DOCS — MARGE T0 : EN-COURS 1 596 MOTS (T0 3 988 / 4 000), PUBLICATION ET REGISTRE CONCIS
  ```

### 🤖 Assistant

⏵ Lecture des deux scripts de vérification pour connaître leurs critères

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/revue_documentation.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """taille_documents.py — le budget de contexte et la cohésion des documents.
3: 
4: Ce que l'outil vérifie :
5:   1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
6:   2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
7:      « Résumé » + « ne pas charger par défaut » ;
8:   3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
9:   4. le classement des plus gros documents, pour voir où le contexte part.
10: 
11: Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
12: ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
13: est donnée à titre indicatif (≈ caractères / 4).
14: 
15: Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** :
16: elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
17: """
18: from __future__ import annotations
19: import pathlib
20: import re
21: impor
… [7781 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/revue_documentation.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """revue_documentation.py — LA REVUE DE FIN DE SOUS-CHANTIER (AGENTS.md §4).
3: 
4: Ce qu'elle vérifie, et qu'il faut corriger AVANT le commit de clôture :
5:   1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
6:   2. structure  : les sept chantiers de en-cours.md ont leur entrée, leur état et leur fiche ;
7:   3. annotation : les liens relatifs des docs/ et reports/ résolvent, et leur libellé ne
8:      ment pas sur la cible ; les sources externes sont citées ;
9:   4. fraîcheur  : en-cours.md date du dernier commit, ET aucun fait n'a été commité après
10:      le dernier état (comparaison de commits, pas de dates : voir verifie_etat_a_jour.py) ;
11:   5. cohérence  : la synthèse (index.md) liste les huit chapitres, le chapitre 7 et B10–B12 ;
12:      les compteurs de la page d'état sont ceux du disque (portes, chapitres, fiches, docs) ;
13:   6. vocabulaire : « jeton » ne désigne **jamais** la représentation sémantique neutre (RSN) ;
14:   7. navigation : aucun document vivant n'est orphelin, et a
… [17779 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure de l'état de base (mots, revue) avant toute écriture

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | tail -30", "description": "Run document size check"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5789    398   T1   9000  docs/pilotage/roadmap.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2799    239   T1   2800  reports/README.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2111    218   T1   2500  docs/pilotage/utilisation.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
… [458 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | tail -40; echo \"EXIT=$?\"; ls -la tools/garde_boucle.py 2>&1", "description": "Run documentation review baseline"}`

  ```
revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
EXIT=0
ls: cannot access 'tools/garde_boucle.py': No such file or directory
[exit code: 2]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes, RACINE\np = RACINE/'docs/methode/continuite.md'\nt = p.read_text()\nprint('continuite.md :', mots_hors_diagram … [555 caractères tronqués]`

  ```
continuite.md : 1199 mots, budget 1200, marge 1 ; lignes 142
  886  chantier-autonome.md
 1010  contexte.md
 1199  continuite.md
  330  echantillonnage-vdc.md
  668  illustrations.md
  412  miroir.md
  744  mission.md
  262  panini-nipada.md
  638  portes.md
  760  rangement.md
 1196  ressources.md
  524  resultats.md
AGENTS 1192
en-cours 1596
  ```

### 🤖 Assistant

⏵ Vérification des dépendances (portes, scripts, citations de sections)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"continuite\" tools/ --include=*.py --include=*.sh | grep -v \"^Binary\" | head -20; echo '--- garde_boucle ---'; grep -rn \"garde_boucle\" . --include=*.md --include=*.py --include=*.sh 2>/dev/null | head; echo '--- sectio … [120 caractères tronqués]`

  ```
tools/banc_complet.py:67:        "docs/implantation/numa-segregation.md", "docs/methode/continuite.md",
tools/banc_durci.py:36:# DÉRIVE DES DOCUMENTS VIVANTS : la question « plafond de mots » de continuite.md a été retirée
tools/corpus_gele.py:5:une session réécrit `continuite.md`, le gold d'une question ne résout plus et le banc ment
--- garde_boucle ---
./journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md:865:Je peux enchaîner sur l'un de ces trois gestes, dis-moi lequel : **(a)** écrire la fiche du négatif `dp4a` (fiche + JSON + commit) et retirer le noyau cassé du `.cu` ; **(b)** seulement nettoyer l'arbre de travail ; **(c)** ajouter un petit `tools/garde_boucle.py` qui détecte ce type de dégénérescence dans une trace de session (et prévenir avant 28 h).
./AGENTS.md:54:    fond) : couper (Échap), relire la trace (`tools/garde_boucle.py`), relancer plus étroit — jamais
--- sections citees ---
./journal/sessions/22e518ee-81b8-4081-ae1b-f0d7a777a1d7/digest.md:3422:plan. Convention écrite dans continuite.md § 4 ; le contrôle automatique reste
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"champs\\|Id\\|Fait\" tools/verifie_en_cours.py | head -30", "description": "Inspect en-cours checker expectations"}`

  ```
8:     **Id**, **Rôle**, **Plan**, **Ambition**, **Stratégie**, **Objectif final**,
36:    "**Id**",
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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. **L'agent principal
    coordonne, les sous-agents exécutent** : ce qui prend plus de ~10 min ou qui est parallélisable
    (recherche, mesure, outil, fiche, nettoyage) part en **sous-agents** (2–4 par vague), avec un brief
    autoporteur ; ils ne touchent ni `en-cours`/`roadmap`/`AGENTS`/`journal`, ne commitent pas, et rendent
    un **diff** et ses **preuves** (commandes, chiffres). L'agent principal garde l'état, l'intégration,
    les portes et le commit. **Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de
    fond) : couper (Échap), relire la trace (`tools/garde_boucle.py`), relancer plus étroit — jamais
    attendre des heures. **État** : une session écrit `en-cours` à la fois ; aucun fait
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

### 🤖 Assistant

⏵ AGENTS.md a changé en cours de route ; je relis l'état réel du fichier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --porcelain | head -25; echo '---'; ls -la tools/garde_boucle.py 2>&1; echo '--- continuite ---'; wc -l docs/methode/continuite.md; md5sum docs/methode/continuite.md; python3 - <<'EOF'\nimport sys; sys.path.insert(0,'tools … [209 caractères tronqués]`

  ```
M AGENTS.md
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
---
ls: cannot access 'tools/garde_boucle.py': No such file or directory
--- continuite ---
141 docs/methode/continuite.md
ef3c970dcbf7255aaac9a70c4eb22d96  docs/methode/continuite.md
1199 mots
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat && git diff AGENTS.md | head -40", "description": "Inspect working-tree changes"}`

  ```
AGENTS.md                                          |  11 ++-
 journal/README.md                                  |   5 +-
 .../3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | 110 +++++++++++++++++++++
 .../rapport.md                                     |  45 +++++++--
 journal/sessions/MANIFEST.md                       |   7 +-
 .../rapport.md                                     |   4 +-
 6 files changed, 165 insertions(+), 17 deletions(-)
diff --git a/AGENTS.md b/AGENTS.md
index 098651a3d..f9e3e51ed 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -45,9 +45,14 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
    `docs/schemas/` ou `docs/theorie/synthese/schemas/`. Vérifier : `python3 tools/verifier_schemas.py`.
    → [`docs/methode/illustrations.md`](docs/methode/illustrations.md)
 10. **Pilotage : cycles longs, sous-agents, état unique.** Un goal par programme (`max_goal_rounds`
-    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
-    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
-    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
+   
… [1008 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure des mots par section pour calibrer les coupes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\np = pathlib.Path('docs/methode/continuite.md')\nt = p.read_text()\nparts = re.split(r'(?m)^(## .*)$', t)\n# parts[0] = avant, puis titre, corps, titre, corps...\ndef m(s): return len(re.findall( … [443 caractères tronqués]`

  ```
section                                                       mots lignes
(chapeau)                                                       64      8
## 1. Les cycles DSH                                           183     16
## 2. Les sous-agents                                          338     53
## 3. La discipline de `en-cours`                              508     48
## 4. Arrimer l'écran à la session                              52      6
## 5. Reprendre un goal en pause                                18      4
## 6. Vérifier                                                  36      6
TOTAL 1199
  ```

### 🤖 Assistant

⏵ Rédaction des deux sections et compression des redites pour tenir le budget

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "content": "# Continuité — cycles longs, sous-agents, état unique\n\n> **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de\n> [`en-cours`](../pilotage/en-cours.md). Ni planning ni  … [7745 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Mesure du budget et des lignes ajoutées

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\np = pathlib.Path('docs/methode/continuite.md')\nt = p.read_text()\nprint('mots :', mots_hors_diagrammes(t), '/ … [545 caractères tronqués]`

  ```
mots : 1270 / 1200  (avant 1199)
lignes : 146 (avant 141)
  ## 1. Les cycles DSH                                        183 mots   16 l.
  ## 2. L'agent principal coordonne, les sous-agents exéc     364 mots   47 l.
  ## 3. Surveiller le débit d'un pas                          137 mots   15 l.
  ## 4. La discipline de `en-cours`                           416 mots   43 l.
  ## 5. Arrimer l'écran à la session                           52 mots    6 l.
  ## 6. Reprendre un goal en pause                             18 mots    4 l.
  ## 7. Vérifier                                               36 mots    6 l.
--- diff stat ---
 docs/methode/continuite.md | 92 ++++++++++++++++++++++++----------------------
 1 file changed, 48 insertions(+), 44 deletions(-)
--- lignes ajoutees/supprimees ---
48	44	docs/methode/continuite.md
  ```

### 🤖 Assistant

⏵ Nouvelle coupe : il reste 70 mots à gagner ; je vérifie aussi le T0

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, pathlib; sys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes, RACINE\ndef w(rel): return mots_hors_diagrammes((RACINE/rel).read_text())\na, e, c = w('AGENTS.md'), w('docs/pilot … [236 caractères tronqués]`

  ```
AGENTS 1270 | en-cours 1596 | continuite 1270 | T0 = 4136
  ```

### 🤖 Assistant

⏵ Compression ciblée : je remplace le tableau d'outils par une ligne et je resserre les redites

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "2. **chemin absolu du dépôt** et conventions : `AGENTS.md` + le document de tâche ;\n3. fichiers autorisés — rien d'autre, **un seul écrivain par fichier** ;\n4. critères d'acceptation, **contr … [1453 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "Pas de logs bruts, pas de récit de tâtonnements, pas de tableau de mesures.\n\n### L'intégration\n\nLa session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **commite** et **m … [432 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '/ 1200') … [237 caractères tronqués]`

  ```
mots : 1216 / 1200
  ## 1. Les cycles DSH                                        183
  ## 2. L'agent principal coordonne, les sous-agents exéc     310
  ## 3. Surveiller le débit d'un pas                          137
  ## 4. La discipline de `en-cours`                           416
  ## 5. Arrimer l'écran à la session                           52
  ## 6. Reprendre un goal en pause                             18
  ## 7. Vérifier                                               36
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**Lecture** : `AGENTS.md` + `en-cours` (« Sessions en cours », « Les chantiers et leurs bloquants »,\n« Ce qui reste ») + **un** document de tâche ; ni journal ni rapports « pour suivre ». **Éc … [737 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "Le **plan**, l'**ambition**, la **stratégie** et l'**objectif final** forment le **contrat de synergie** :\nce que la session réserve, attend des autres, et quand elle s'arrête.", "old_string": … [189 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**Un pas de plus de 30 min sans résultat est un pas suspect** (hors job de fond). Symptômes : le même\nfragment — « `**the` » pesait **90 %** puis **98 %** des mots — et un **délai inter-token* … [1107 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
Ton diff va trop loin : tu as réécrit et raccourci les sections existantes (tu supprimes la ligne « écriture » et « pas de doublon » du tableau, tu compresses « sessions actives », « lecture », « écriture », les sessions terminées, etc.). Ce n'est pas le mandat : on ajoute, on ne retire pas.

À refaire, proprement, depuis HEAD :
1. `git checkout -- docs/methode/continuite.md` (le fichier revient à l'état committé).
2. Applique le MINIMUM, sans rien supprimer ni reformuler d'existant :
   a. Renomme seulement le titre `## 2. Les sous-agents` en `## 2. L'agent principal coordonne, les sous-agents exécutent`.
   b. Juste sous ce titre, ajoute UN paragraphe (4–6 lignes) : ce qui prend plus de ~10 min ou se parallélise part en sous-agent (2 à 4 par vague, brief autoporteur, preuves à rendre) ; l'agent principal garde l'état, l'intégration, les portes et le commit ; les sous-agents ne touchent ni en-cours/roadmap/AGENTS/journal et ne commitent pas. Laisse les sous-sections « Quand déléguer », « Comment », le tableau, le contrat de prompt (7 points) et le rapport (10 lignes) INTACTS.
   c. Insère la nouvelle section « ## 3. Surveiller le débit d'un pas » entre la section 2 et « ## 3. La discipline de en-cours » (qui devient 4, puis 5, 6, 7 : renumérote uniquement les titres, sans toucher le contenu). Contenu : un pas d'agent de plus de 30 min sans résultat est suspect (hors job de fond) ; symptômes (même fragment répété — « **the » 90 % puis 98 % des mots — et délai inter-token qui monte, 11 ms → 81 s) ; geste (Échap, relire la trace avec `tools/garde_boucle.py`, relancer plus étroit) ; l'incident (session f0a900f6, 8 h 47 + 18 h 17 = 27 h perdues, maxTokens 256 000 et reasoningEffort max sans échéance, ni outil bloqué ni réseau) ; règle (jamais attendre des heures, le brief porte une échéance et un critère d'arrêt).
3. Vérifie : `git diff --stat docs/methode/continuite.md` doit être ~1 fichier, ~16 insertions et 4 suppressions (les 4 titres renumérotés), AUCUNE autre suppression. Puis `python3 tools/revue_documentation.py` (il doit rester silencieux sur ce fichier) et `python3 tools/taille_documents.py`.
Rends le diff final.

### 🤖 Assistant

⏵ Compris : je repars de HEAD et j'applique le minimum additif

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git checkout -- docs/methode/continuite.md && git status --porcelain docs/methode/continuite.md; wc -l docs/methode/continuite.md; git diff --stat docs/methode/continuite.md; grep -n '^## \\|^### ' docs/methode/continuite.md", "descr … [52 caractères tronqués]`

  ```
141 docs/methode/continuite.md
9:## 1. Les cycles DSH
25:## 2. Les sous-agents
27:### Quand déléguer
36:### Comment
57:### Le rapport d'un sous-agent (10 lignes)
72:### L'intégration
78:## 3. La discipline de `en-cours`
126:## 4. Arrimer l'écran à la session
132:## 5. Reprendre un goal en pause
136:## 6. Vérifier
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la tools/garde_boucle.py 2>&1; grep -n \"garde_boucle\" AGENTS.md", "description": "Check garde_boucle existence and AGENTS mention"}`

  ```
ls: cannot access 'tools/garde_boucle.py': No such file or directory
54:    fond) : couper (Échap), relire la trace (`tools/garde_boucle.py`), relancer plus étroit — jamais
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "## 2. Les sous-agents\n\n### Quand déléguer", "new_string": "## 2. L'agent principal coordonne, les sous-agents exécutent\n\n**Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallé … [430 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "## 3. La discipline de `en-cours`", "new_string": "## 3. Surveiller le débit d'un pas\n\n**Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même\n … [618 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md": file changed since it was read — re-read the file, then retry
  ```

### 🤖 Assistant

⏵ Relecture du fichier restauré avant de réappliquer les ajouts

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
1: # Continuité — cycles longs, sous-agents, état unique
2: 
3: > **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
4: > [`en-cours`](../pilotage/en-cours.md). Ni planning ni résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
5: >
6: > **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa
7: > **prochaine action**, et que la roadmap est à jour.
8: 
9: ## 1. Les cycles DSH
10: 
11: | réglage | valeur | pourquoi |
12: |---|---|---|
13: | `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif : on ne s'arrête pas à 20 ou 50 rounds |
14: | goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
15: | reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |
16: | fin de cycle | résultat + fiche + commit + `en-cours` + roadmap | jamais « le temps est écoulé » |
17: 
18: - **Un cycle = un sous-chantier**, pas un round : plusieurs heures et 
… [1092 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && md5sum docs/methode/continuite.md && git status --porcelain docs/methode/continuite.md && python3 -c \"\nimport sys; sys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nprint(mots_hors_diagrammes(open('docs … [100 caractères tronqués]`

  ```
ef3c970dcbf7255aaac9a70c4eb22d96  docs/methode/continuite.md
1199 mots
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "## 2. Les sous-agents\n\n### Quand déléguer", "new_string": "## 2. L'agent principal coordonne, les sous-agents exécutent\n\n**Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallé … [430 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "## 3. Surveiller le débit d'un pas\n\n**Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même\nfragment répété — `**the` pesait **90 %** puis **98 … [618 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "## 5. Arrimer l'écran à la session", "old_string": "## 4. Arrimer l'écran à la session"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "## 6. Reprendre un goal en pause", "old_string": "## 5. Reprendre un goal en pause"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "## 7. Vérifier", "old_string": "## 6. Vérifier"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérifications finales : diff, budget, revue

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat docs/methode/continuite.md && git diff --numstat docs/methode/continuite.md && echo '--- titres ---' && grep -n '^## \\|^### ' docs/methode/continuite.md && echo '--- diff ---' && git diff docs/methode/continuite.md", … [47 caractères tronqués]`

  ```
docs/methode/continuite.md | 31 ++++++++++++++++++++++++++-----
 1 file changed, 26 insertions(+), 5 deletions(-)
26	5	docs/methode/continuite.md
--- titres ---
9:## 1. Les cycles DSH
25:## 2. L'agent principal coordonne, les sous-agents exécutent
33:### Quand déléguer
42:### Comment
63:### Le rapport d'un sous-agent (10 lignes)
78:### L'intégration
84:## 3. Surveiller le débit d'un pas
99:## 4. La discipline de `en-cours`
147:## 5. Arrimer l'écran à la session
153:## 6. Reprendre un goal en pause
157:## 7. Vérifier
--- diff ---
diff --git a/docs/methode/continuite.md b/docs/methode/continuite.md
index 86df3060a..0e1dcba13 100644
--- a/docs/methode/continuite.md
+++ b/docs/methode/continuite.md
@@ -22,7 +22,13 @@
   [`REPRISE`](../../REPRISE.md), committer, puis `update_goal resume`.
 - **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.
 
-## 2. Les sous-agents
+## 2. L'agent principal coordonne, les sous-agents exécutent
+
+**Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallélise part en **sous-agent**,
+**2 à 4 par vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves à
+rendre). Les sous-agents ne touchent ni `
… [2516 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | tail -12; echo \"EXIT=$?\"", "description": "Run document budget check"}`

  ```
2000    179   T1   2000  REPRISE.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1932    108   T1   2500  docs/pilotage/manques.md
  T0 max : 4260 mots (budget 4 000)

  avertissements :
     · 71 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 3 violation(s) :
     · AGENTS.md : 1270 mots > budget 1200 (T0)
     · docs/methode/continuite.md : 1394 mots > budget 1200 (T0)
     · T0 : 4260 mots (AGENTS + en-cours + une tâche) > budget 4 000
EXIT=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | tail -15; echo \"EXIT=$?\"; ls -la tools/garde_boucle.py 2>&1", "description": "Run documentation review"}`

  ```
revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · chemin mort : docs/methode/continuite.md:90 → tools/garde_boucle.py
     · chemin mort : AGENTS.md:54 → tools/garde_boucle.py
EXIT=0
ls: cannot access 'tools/garde_boucle.py': No such file or directory
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Contrôle des codes de sortie réels et de l'état du dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py > /tmp/taille.out 2>&1; echo \"taille_documents EXIT=$?\"; python3 tools/revue_documentation.py > /tmp/revue.out 2>&1; echo \"revue_documentation EXIT=$?\"; echo '--- taille (violations) ---'; grep - … [157 caractères tronqués]`

  ```
taille_documents EXIT=1
revue_documentation EXIT=1
--- taille (violations) ---
  ❌ 3 violation(s) :
     · AGENTS.md : 1270 mots > budget 1200 (T0)
     · docs/methode/continuite.md : 1394 mots > budget 1200 (T0)
     · T0 : 4260 mots (AGENTS + en-cours + une tâche) > budget 4 000
--- revue (anomalies) ---
  ❌ 2 anomalie(s) :
     · chemin mort : docs/methode/continuite.md:90 → tools/garde_boucle.py
     · chemin mort : AGENTS.md:54 → tools/garde_boucle.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l docs/methode/continuite.md && git status --porcelain && echo '---' && python3 -c \"\nimport sys; sys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nprint('continuite :', mots_hors_diagrammes(open('do … [97 caractères tronqués]`

  ```
162 docs/methode/continuite.md
 M AGENTS.md
 M docs/methode/continuite.md
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/
---
continuite : 1394 mots
  ```

### 🤖 Assistant

⏵ Relecture finale des zones ajoutées

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "offset": 22, "limit": 85}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
22:   [`REPRISE`](../../REPRISE.md), committer, puis `update_goal resume`.
23: - **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.
24: 
25: ## 2. L'agent principal coordonne, les sous-agents exécutent
26: 
27: **Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallélise part en **sous-agent**,
28: **2 à 4 par vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves à
29: rendre). Les sous-agents ne touchent ni `en-cours`, ni `roadmap`, ni `AGENTS`, ni `journal/`, et ne
30: commitent pas ; ils rendent un **diff** et leurs **preuves** (commandes, chiffres). L'agent principal
31: garde l'**état**, l'**intégration**, les **portes** et le **commit**.
32: 
33: ### Quand déléguer
34: 
35: - **deux tâches indépendantes** : **2 à 4** en parallèle ;
36: - une tâche **longue et isolée** ;
37: - une **revue adverse** ou une **continuation** : `subagent_fork`.
38: 
39: **On ne délègue pas** : une édition triviale d'une ligne, l'écriture de `en-cours`/`roadmap`/`AGENTS`,
40: la décision humaine, ou deux agents sur le **
… [3084 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du diff et des constats au parent

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "FAIT — docs/methode/continuite.md seul modifié, non commité. Reparti de HEAD (checkout), ajout minimum : 26 insertions / 5 suppressions, dont 4 suppressions = les 4 titres renumérotés (3→4, 4→5, 5→6, 6→7) et 1 = le titre §2 renommé. Au … [5004 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

### 🤖 Assistant

⏵ Rendu final : diff et sorties des vérifications

## Livrable

`docs/methode/continuite.md` seul fichier modifié (non commité), reparti de HEAD : **26 insertions, 5 suppressions** (4 = titres renumérotés, 1 = titre §2 renommé). Aucune autre suppression ni reformulation.

### Diff exact

```diff
diff --git a/docs/methode/continuite.md b/docs/methode/continuite.md
index 86df3060a..0e1dcba13 100644
--- a/docs/methode/continuite.md
+++ b/docs/methode/continuite.md
@@ -22,7 +22,13 @@
   [`REPRISE`](../../REPRISE.md), committer, puis `update_goal resume`.
 - **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.
 
-## 2. Les sous-agents
+## 2. L'agent principal coordonne, les sous-agents exécutent
+
+**Règle de partage.** Ce qui prend plus de ~10 min ou qui se parallélise part en **sous-agent**,
+**2 à 4 par vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves à
+rendre). Les sous-agents ne touchent ni `en-cours`, ni `roadmap`, ni `AGENTS`, ni `journal/`, et ne
+commitent pas ; ils rendent un **diff** et leurs **preuves** (commandes, chiffres). L'agent principal
+garde l'**état**, l'**intégration**, les **portes** et le **commit**.
 
 ### Quand déléguer
 
@@ -75,7 +81,22 @@ La session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **
 **marque la roadmap**. Un résultat de sous-agent n'est **pas fini** tant qu'il n'est pas intégré :
 le sous-agent ne clôt pas la tâche, il la rend intégrale.
 
-## 3. La discipline de `en-cours`
+## 3. Surveiller le débit d'un pas
+
+**Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même
+fragment répété — `**the` pesait **90 %** puis **98 %** des mots — et un **délai inter-token** qui monte
+(11 ms → 81 s).
+
+**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**. Jamais de
+relance à l'identique.
+
+**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** — 27 h perdues —, `maxTokens`
+256 000 et `reasoningEffort` max **sans échéance** ; ni outil bloqué ni réseau, l'agent principal était
+inerte.
+
+**Règle** : ne jamais attendre des heures ; le brief porte une **échéance** et un **critère d'arrêt**.
+
+## 4. La discipline de `en-cours`
 
 `docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les
 fiches sont des résultats, la roadmap est le plan : aucun ne remplace l'état.
@@ -123,17 +144,17 @@ Un nouvel agent lit `AGENTS` + `en-cours` + **un** document de tâche, puis [`RE
 Le journal ne se lit que pour le **récit** d'une journée ; chaque rapport de session renvoie à son jour,
 à l'index des sessions et à `en-cours` (`python3 tools/verifie_journal.py`).
 
-## 4. Arrimer l'écran à la session
+## 5. Arrimer l'écran à la session
 
 `en-cours`, `journal/sessions/<id>/plan.md` et le premier item du TUI portent la même identité
 (`Session <id> — rôle`). Le premier item suit le plan ; sinon la session est non déclarée ou le
 plan périmé. `tools/sessions.py --check` compare plans et `en-cours` ; le TUI reste une convention.
 
-## 5. Reprendre un goal en pause
+## 6. Reprendre un goal en pause
 
 `get_goal`, puis `update_goal action="resume"` ; si `max_goal_rounds` est atteint, `edit` d'abord.
 
-## 6. Vérifier
+## 7. Vérifier
 
 `verifie_en_cours.py`, `verifie_etat_a_jour.py`, `sessions.py --check`, `taille_documents.py`,
 `revue_documentation.py` ; le hook refuse un fait sans `en-cours`.
```

### Vérifications

1. `git diff --stat docs/methode/continuite.md` → `1 file changed, 26 insertions(+), 5 deletions(-)` — 141 → 162 lignes. La section §3 pèse 15 lignes et le paragraphe §2 6 lignes, d'où l'écart avec l'estimation de ~16/4.
2. `python3 tools/taille_documents.py` → **EXIT 1**, 3 violations :
   - `AGENTS.md : 1270 mots > budget 1200 (T0)` *(hors de mon fichier)* ;
   - `docs/methode/continuite.md : 1394 mots > budget 1200 (T0)` — 1199 + 195 ;
   - `T0 : 4260 mots > budget 4 000` — déjà 4065 sans mon ajout (AGENTS 1270 + en-cours 1596 + 1199).
3. `python3 tools/revue_documentation.py` → **EXIT 1**, 2 anomalies :
   - `chemin mort : docs/methode/continuite.md:90 → tools/garde_boucle.py` ;
   - `chemin mort : AGENTS.md:54 → tools/garde_boucle.py` — le script n'existe pas encore ; l'alerte disparaîtra à sa création.

### Deux points à trancher par le parent

- **Budget** : ajouter deux sections sans rien retirer est structurellement incompatible avec le budget de 1 200 mots (il manque ~195). Il faut soit relever le budget dans `tools/taille_documents.py` (hors mandat), soit m'autoriser ~200 mots de compression dans le même fichier — chose que tu as refusée.
- **Chemin mort** : je garde `tools/garde_boucle.py` (ta consigne et `AGENTS.md:54`), donc la revue n'est pas silencieuse tant que le script n'est pas écrit. Alternative : `garde_boucle.py` sans préfixe (revue silencieuse, information conservée).


## Tour 2

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
Ta mesure du budget est la bonne alerte : il faut passer sous 1 200 mots SANS perdre de règle, et le T0 (AGENTS + en-cours + le plus gros doc de docs/methode) doit rester ≤ 4 000. Cible : continuite.md ≤ 1 160 mots.

Fais une passe de COMPRESSION par redites uniquement, en gardant intactes toutes les règles. Sont candidats (vérifie chaque cas) : la répétition « une session écrit en-cours à la fois / aucun fait sans sa ligne » (elle apparaît dans le tableau, dans « Lecture » et dans « Écriture ») ; le paragraphe « Lecture » qui redit AGENTS ; « sessions actives » qui redit la liste des champs déjà donnée plus bas ; les phrases redondantes sur les sessions terminées et le journal. Interdits : supprimer une des règles du tableau (budget, cadence, une ligne par résultat, prochaine action, écriture, sessions actives, plan, bloquants, questions ouvertes, pas de logs, pas de doublon), le contrat de prompt en 7 points, le rapport en 10 lignes, ni les sections 1 à 7. Tu peux fusionner des phrases qui disent la même chose, pas retirer une information.

Les deux nouvelles sections restent (elles peuvent être resserrées d'une ligne ou deux, pas plus).

Vérifie et rends : `python3 tools/taille_documents.py` doit sortir EXIT 0 (ou seulement des avertissements, aucune violation), `git diff --stat docs/methode/continuite.md`, et la liste précise de ce que tu as fusionné (quel paragraphe, combien de mots). Ne touche à aucun autre fichier, ne commit pas.

### 🤖 Assistant

⏵ Relecture intégrale avant la passe de compression

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "offset": 99, "limit": 64}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
99: ## 4. La discipline de `en-cours`
100: 
101: `docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les
102: fiches sont des résultats, la roadmap est le plan : aucun ne remplace l'état.
103: 
104: | règle | détail |
105: |---|---|
106: | **budget** | **≤ 2 000 mots** ; au-delà, on **coupe** (résumé + lien) et on ne relève pas |
107: | **cadence** | mise à jour **à chaque cycle**, et **avant chaque commit de clôture** |
108: | **une ligne par résultat** | le chiffre + le lien vers la fiche ; jamais le protocole |
109: | **prochaine action** | toujours nommée, avec son identifiant (N0.3b, N2.4…) |
110: | **écriture** | toute session écrit `en-cours`, **une à la fois** ; aucun fait (`reports/`, roadmap, backlog) ne se commite sans sa ligne (hook `pre-commit`) |
111: | **sessions actives** | une sous-section par session : Id, rôle, **plan, ambition, stratégie, objectif final**, action, autres sessions, prochaine action, bloquants, journal ; le rôle nomme le chantier |
112: | **plan** | `journal/sessions/<id>/plan.md` |
113: | **b
… [3149 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\nt = pathlib.Path('docs/methode/continuite.md').read_text()\n# blocs = paragraphes separes par lignes vides\nblocs = [b for b in t.split('\\n\\n')]\ndef m(s): return len(re.findall(r'\\S+', s))\n … [167 caractères tronqués]`

  ```
--- bloc 00 |    8 mots | debut: # Continuité — cycles longs, sous-agents, état unique
--- bloc 01 |   56 mots | debut: > **Objet.** Comment un travail continue : cycles DSH, sous-agents, di
--- bloc 02 |    5 mots | debut: ## 1. Les cycles DSH
--- bloc 03 |  101 mots | debut: | réglage | valeur | pourquoi |
--- bloc 04 |   77 mots | debut: - **Un cycle = un sous-chantier**, pas un round : plusieurs heures et 
--- bloc 05 |    8 mots | debut: ## 2. L'agent principal coordonne, les sous-agents exécutent
--- bloc 06 |   70 mots | debut: **Règle de partage.** Ce qui prend plus de ~10 min ou qui se paralléli
--- bloc 07 |    3 mots | debut: ### Quand déléguer
--- bloc 08 |   27 mots | debut: - **deux tâches indépendantes** : **2 à 4** en parallèle ;
--- bloc 09 |   23 mots | debut: **On ne délègue pas** : une édition triviale d'une ligne, l'écriture d
--- bloc 10 |    2 mots | debut: ### Comment
--- bloc 11 |   40 mots | debut: | outil | usage |
--- bloc 12 |    5 mots | debut: **Contrat de prompt** (obligatoire) :
--- bloc 13 |   60 mots | debut: 1. **objectif** en une phrase, et le résultat attendu ;
--- bloc 14 |   23 mots | debut: **Un seul écrivain par fichier** : la session qui c
… [2445 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

### 🤖 Assistant

⏵ Vérification des poids après recompression d'AGENTS.md

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys; sys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes, RACINE\ndef w(rel): return mots_hors_diagrammes((RACINE/rel).read_text())\na, e, c = w('AGENTS.md'), w('docs/pilotage/en-co … [483 caractères tronqués]`

  ```
AGENTS 1199 | en-cours 1596 | continuite 1394 | ressources 1196
T0 avec continuite=1160 et ressources=1196 : 3991
T0 si continuite=1160 et max=1196 : 3991
cible : AGENTS + en-cours + max <= 4000 -> marge 9
 M AGENTS.md
 M docs/methode/continuite.md
  ```

### 🤖 Assistant

⏵ Réécriture avec fusions de redites ciblées (budget ≤ 1 160)

- **write** `{"content": "# Continuité — cycles longs, sous-agents, état unique\n\n> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni\n> résultats : **qui écrit l'état, quand, et avec quoi on reprend**.\n>\n> **Règle d'or.** Un cycle est fini quand le résult … [7731 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '| cible  … [279 caractères tronqués]`

  ```
mots : 1253 | cible 1160 | lignes 154
  ## 1. Les cycles DSH                                     160
  ## 2. L'agent principal coordonne, les sous-agents e     385
  ## 3. Surveiller le débit d'un pas                       117
  ## 4. La discipline de `en-cours`                        423
  ## 5. Arrimer l'écran à la session                        55
  ## 6. Reprendre un goal en pause                          18
  ## 7. Vérifier                                            36
  ```

### 🤖 Assistant

⏵ Seconde passe de fusion et mesure

- **write** `{"content": "# Continuité — cycles longs, sous-agents, état unique\n\n> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni\n> résultats : **qui écrit l'état, quand, et avec quoi on reprend**.\n>\n> **Règle d'or.** Un cycle est fini quand le résult … [7452 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '| cible  … [280 caractères tronqués]`

  ```
mots : 1206 | cible 1160 | lignes 153
  ## 1. Les cycles DSH                                     157
  ## 2. L'agent principal coordonne, les sous-agents e     382
  ## 3. Surveiller le débit d'un pas                       117
  ## 4. La discipline de `en-cours`                        390
  ## 5. Arrimer l'écran à la session                        48
  ## 6. Reprendre un goal en pause                          18
  ## 7. Vérifier                                            35
  ```

### 🤖 Assistant

⏵ Dernières fusions : redites résiduelles et mesure

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "old_string": "> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa\n> **prochaine action**, et que la roadmap est à jour.", "new_string": "> **Règle d … [200 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "| reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |\n", "old_string": "| reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre p … [121 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "pas ; ils rendent un **diff** et leurs **preuves** (commandes, chiffres). L'agent principal garde\nl'**état**, l'**intégration**, les **portes**, les **directives** et le **commit** ; un seul é … [203 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "7. **interdits** : `en-cours`, `roadmap`, `AGENTS`, les fichiers d'un autre agent.\n\n### Le rapport d'un sous-agent (10 lignes)", "old_string": "7. **interdits** : `en-cours`, `roadmap`, `AGEN … [185 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**.", "old_string": "**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **p … [38 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "`docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les fiches\ndes résultats : aucun ne remplace l'état.", "old_string": "`docs/pilotage/en-cours.md` e … [139 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
Arithmétique exacte du T0 : AGENTS.md = 1 199 mots, en-cours = 1 596 (il va recevoir ~45 mots de résultats), donc continuite.md doit tenir à **1 158 mots** pour que le T0 reste ≤ 4 000. Tu es à 1 183 : enlève encore ~25 mots, et prends-les de préférence dans TES deux sections neuves (le paragraphe « Règle de partage » et la section « Surveiller le débit »), pas dans les règles existantes ni dans le tableau. Garde impérativement : les chiffres 8 h 47 / 18 h 17 / 27 h, 90 % / 98 %, 11 ms → 81 s, `maxTokens` 256 000, `reasoningEffort` max, l'outil `tools/garde_boucle.py`, et la règle des 30 min. Vérifie : `python3 tools/taille_documents.py` sans violation, et donne le nombre final de mots de continuite.md.

### 🤖 Assistant

⏵ Mesure de l'état réel avant les dernières coupes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '| cible  … [478 caractères tronqués]`

  ```
mots : 1176 | cible 1158
  ## 1. Les cycles DSH                                     134
  ## 2. L'agent principal coordonne, les sous-agents e     373
  ## 3. Surveiller le débit d'un pas                       114
  ## 4. La discipline de `en-cours`                        386
  ## 5. Arrimer l'écran à la session                        48
  ## 6. Reprendre un goal en pause                          18
  ## 7. Vérifier                                            35
    bloc  76 : **Règle de partage.** Ce qui prend plus de ~10 min ou qui se
    bloc  42 : **Un pas d'agent de plus de 30 min sans résultat est suspect
    bloc  11 : **Geste** : **Échap**, relire la trace avec `tools/garde_bou
    bloc  37 : **L'incident** : session f0a900f6, deux pas de **8 h 47** et
    bloc  17 : **Règle** : ne jamais attendre des heures ; le brief porte u
  ```

### 🤖 Assistant

⏵ Coupes finales dans les deux sections neuves

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**Règle de partage.** Ce qui prend plus de ~10 min ou se parallélise part en **sous-agent**, **2 à 4\npar vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves … [831 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**Un pas de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même\nfragment répété (`**the` : **90 %** puis **98 %** des mots), un **délai inter-token** qui monte\n … [253 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** (27 h perdues), `maxTokens`\n256 000 et `reasoningEffort` max, **sans échéance** ; ni outil ni réseau, l'agent principal … [446 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '| cible  … [273 caractères tronqués]`

  ```
mots : 1164 | cible 1158
   71 : **Règle de partage.** Ce qui prend plus de ~10 min ou se p
   40 : **Un pas de plus de 30 min sans résultat est suspect** (ho
   11 : **Geste** : **Échap**, relire la trace avec `tools/garde_b
   34 : **L'incident** : session f0a900f6, deux pas de **8 h 47** 
   15 : **Règle** : jamais des heures ; le brief porte une **échéa
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "Ce qui prend plus de ~10 min ou se parallélise part en **sous-agent**, **2 à 4\npar vague**, avec un **brief autoporteur** (chemin du dépôt, conventions, livrable, preuves). Les\nsous-agents ne … [777 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** (27 h perdues), `maxTokens`\n256 000 et `reasoningEffort` max, **sans échéance** ; ni outil ni réseau, l'agent était ine … [425 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "- les **questions ouvertes** bloquent encore ; **commit** et **fiche** liés.", "old_string": "- les **questions ouvertes** bloquent encore ; le **commit** et la **fiche** sont liés."}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re, sys\nsys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nt = pathlib.Path('docs/methode/continuite.md').read_text()\nprint('mots :', mots_hors_diagrammes(t), '| cible  … [291 caractères tronqués]`

  ```
mots : 1157 | cible 1158 | lignes 148
   68 : Ce qui prend plus de ~10 min ou se parallélise part en **s
   40 : **Un pas de plus de 30 min sans résultat est suspect** (ho
   11 : **Geste** : **Échap**, relire la trace avec `tools/garde_b
   33 : **L'incident** : session f0a900f6, deux pas de **8 h 47** 
   15 : **Règle** : ne jamais attendre des heures ; le brief porte
  ```

### 🤖 Assistant

⏵ Vérification finale : budget, revue, intégrité des règles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py > /tmp/taille2.out 2>&1; echo \"taille_documents EXIT=$?\"; tail -8 /tmp/taille2.out; echo '---'; python3 tools/revue_documentation.py > /tmp/revue2.out 2>&1; echo \"revue_documentation EXIT=$?\"; ta … [74 caractères tronqués]`

  ```
taille_documents EXIT=0
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1932    108   T1   2500  docs/pilotage/manques.md
  T0 max : 3991 mots (budget 4 000)

  avertissements :
     · 71 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
---
revue_documentation EXIT=0
  revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo '--- tableaux/règles ---' && grep -c '^| \\*\\*' docs/methode/continuite.md && grep -n '^## ' docs/methode/continuite.md && echo '--- contrat 7 + rapport 10 ---' && sed -n '/Contrat de prompt/,/interdits/p' docs/methode/continui … [374 caractères tronqués]`

  ```
--- tableaux/règles ---
11
9:## 1. Les cycles DSH
24:## 2. L'agent principal coordonne, les sous-agents exécutent
79:## 3. Surveiller le débit d'un pas
92:## 4. La discipline de `en-cours`
132:## 5. Arrimer l'écran à la session
138:## 6. Reprendre un goal en pause
142:## 7. Vérifier
--- contrat 7 + rapport 10 ---
7
9
--- chiffres ---
      1 11 ms → 81 s
      1 18 h 17
      1 27 h
      1 8 h 47
      1 90 %
      1 98 %
      1 garde_boucle.py
      1 maxTokens
      1 reasoningEffort
  ```

### 🤖 Assistant

⏵ Contrôle du diff, des sections et des comptes de fusions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la tools/garde_boucle.py && git status --porcelain | head -12 && echo '---' && git diff --stat docs/methode/continuite.md && git diff --numstat docs/methode/continuite.md && wc -l docs/methode/continuite.md", "description": "Chec … [33 caractères tronqués]`

  ```
-rwxr-xr-x. 1 stephane stephane 15087 26 nov 18:13 tools/garde_boucle.py
 M AGENTS.md
 M docs/methode/continuite.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md
 M journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md
?? journal/sessions/466fc2ad-b8da-4c43-9f38-97f2602b1f72/
---
 docs/methode/continuite.md | 108 ++++++++++++++++++++++++---------------------
 1 file changed, 57 insertions(+), 51 deletions(-)
57	51	docs/methode/continuite.md
147 docs/methode/continuite.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git show HEAD:docs/methode/continuite.md > /tmp/avant.md && python3 - <<'EOF'\nimport pathlib, re\ndef m(s): return len(re.findall(r'\\S+', s))\navant = pathlib.Path('/tmp/avant.md').read_text()\napres = pathlib.Path('docs/methode/co … [1083 caractères tronqués]`

  ```
section                                                 avant apres  gain
## 1. Les cycles DSH                                      183   134    49
## 2. L'agent principal coordonne, les sous-agents ex       0   365  -365
## 2. Les sous-agents                                     338     0   338
## 3. La discipline de `en-cours`                         508     0   508
## 3. Surveiller le débit d'un pas                          0   106  -106
## 4. Arrimer l'écran à la session                         52     0    52
## 4. La discipline de `en-cours`                           0   383  -383
## 5. Arrimer l'écran à la session                          0    48   -48
## 5. Reprendre un goal en pause                           18     0    18
## 6. Reprendre un goal en pause                            0    18   -18
## 6. Vérifier                                             36     0    36
## 7. Vérifier                                              0    35   -35
(chapeau)                                                  64    68    -4
TOTAL                                                    1199  1157    42

blocs §4 :
  Lecture         avant   38
  Lecture         apres   51
  Écriture        av
… [182 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relecture intégrale du fichier final

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
1: # Continuité — cycles longs, sous-agents, état unique
2: 
3: > **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni
4: > résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
5: >
6: > **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
7: > porte sa **prochaine action**, et que la roadmap est à jour — jamais « le temps est écoulé ».
8: 
9: ## 1. Les cycles DSH
10: 
11: | réglage | valeur | pourquoi |
12: |---|---|---|
13: | `max_goal_rounds` | **1 000** (ou le maximum du harnais) | la limite est un **filet**, pas un objectif |
14: | goal | **un par programme** (N, B, docs) | recréer un goal à chaque tâche casse la continuité et l'historique |
15: | reprise | `update_goal resume` | on reprend le **même** goal, on n'en ouvre pas un nouveau |
16: 
17: - **Un cycle = un sous-chantier**, pas un round.
18: - **Le cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ;
19:   l'agent lance, vérifie, note. [`plans-tarif`](.
… [6837 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md", "new_string": "256 000 et `reasoningEffort` max, **sans échéance** ; ni outil ni réseau, l'agent principal était inerte.", "old_string": "256 000 et `reasoningEffort` max, **sans échéance** ; ni outil ni rése … [27 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"\nimport sys; sys.path.insert(0,'tools')\nfrom taille_documents import mots_hors_diagrammes\nprint('continuite :', mots_hors_diagrammes(open('docs/methode/continuite.md').read()), 'mots')\" && python3 tools/taille_docume … [243 caractères tronqués]`

  ```
continuite : 1158 mots
taille EXIT=0
  T0 max : 3991 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
revue EXIT=1
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat /tmp/r3.out; echo '---'; git status --porcelain docs/methode/continuite.md docs/pilotage/roadmap.md", "description": "Show full review output and file status"}`

  ```
revue de documentation · 859 fiche(s) · 1243 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ❌ 3 anomalie(s) :
     · compteurs : en-cours.md dit 1242 JSON, le disque en a 1243
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)
---
 M docs/methode/continuite.md
 M docs/pilotage/roadmap.md
  ```

### 🤖 Assistant

⏵ Mesure des blocs fusionnés pour le rapport

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\ndef m(s): return len(re.findall(r'\\S+', s))\navant = pathlib.Path('/tmp/avant.md').read_text()\napres = pathlib.Path('docs/methode/continuite.md').read_text()\ndef bloc(t, prefixe):\n    for b  … [1166 caractères tronqués]`

  ```
bloc                       avant final  gain
Tableau §4                   197   178    19
Liste reprise                 13     0    13
Liste reprise (finale)         0     5    -5
Lecture                       38    51   -13
Nouvel agent                  43     0    43
Écriture                      49    22    27
Sessions terminées            18    30   -12
Synergie                      30     0    30
Synergie (finale)              0    25   -25
Intro §4                      27    21     6
Tableau §1                   101    68    33
Puces §1                      77    61    16
Paragraphe §2 (final)          0    68   -68
Intégration                   39    23    16
Compteur                       0     0     0
Cycle nuit                     0     0     0
Un seul écrivain              23     0    23
Pas de logs                   14     8     6
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, re\ndef m(s): return len(re.findall(r'\\S+', s))\navant = pathlib.Path('/tmp/avant.md').read_text()\napres = pathlib.Path('docs/methode/continuite.md').read_text()\nfor lbl, t in (('avant', avant),  … [273 caractères tronqués]`

  ```
avant liste complète : 87 mots
final liste complète : 45 mots
--- diff ---
diff --git a/docs/methode/continuite.md b/docs/methode/continuite.md
index 86df3060a..92f28e2fb 100644
--- a/docs/methode/continuite.md
+++ b/docs/methode/continuite.md
@@ -1,28 +1,33 @@
 # Continuité — cycles longs, sous-agents, état unique
 
-> **Objet.** Comment un travail continue : cycles DSH, sous-agents, discipline de
-> [`en-cours`](../pilotage/en-cours.md). Ni planning ni résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
+> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni
+> résultats : **qui écrit l'état, quand, et avec quoi on reprend**.
 >
-> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit, committé**, qu'`en-cours` porte sa
-> **prochaine action**, et que la roadmap est à jour.
+> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
+> porte sa **prochaine action**, et que la roadmap est à jour — jamais « le temps est écoulé ».
 
 ## 1. Les cycles DSH
 
 | réglage | valeur | pourquoi |
 |---|---|---|
-| `max_goal_rounds` | **1 000** (ou le maxim
… [9568 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du bilan chiffré et du diff final au parent

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "FAIT — continuite.md = **1 158 mots** (cible 1 158). `python3 tools/taille_documents.py` → **EXIT 0**, T0 max 3 991/4 000, aucune violation. Seul continuite.md modifié par moi, non commité.\n\n`git diff --stat docs/methode/continuite.m … [13713 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

### 🤖 Assistant

⏵ Rendu final : chiffres, vérifications et fusions

## Résultat

`docs/methode/continuite.md` : **1 158 mots** (cible 1 158), 147 lignes, seul fichier modifié, non commité.

```text
1 file changed, 57 insertions(+), 51 deletions(-)
```

## Vérifications

```text
$ python3 tools/taille_documents.py        → EXIT 0
  T0 max : 3991 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
```

```text
$ python3 tools/revue_documentation.py     → EXIT 1
  ❌ 3 anomalie(s) :
     · compteurs : en-cours.md dit 1242 JSON, le disque en a 1243
     · annotation : docs/pilotage/roadmap.md → ../../reports/rapport-dp4a-sm75.md (cassé)  ×2
```

**Aucune anomalie sur `continuite.md`** : les 3 restantes viennent de changements concurrents (`en-cours.md`, `roadmap.md`, hors de mon périmètre). `tools/garde_boucle.py` existe désormais : le chemin mort a disparu.

## Fusions (mots avant → après)

| bloc | avant | après | gain |
|---|---|---|---|
| §1 tableau — ligne « fin de cycle » absorbée par la Règle d'or | 101 | 68 | 33 |
| §1 puces — compteur, sous-chantier, cycle de nuit | 77 | 61 | 16 |
| §2 « Un seul écrivain » absorbé dans le paragraphe | 23 | 0 | 23 |
| §2 « L'intégration » | 39 | 23 | 16 |
| §2 « Pas de logs…tableau de mesures » | 14 | 8 | 6 |
| §4 tableau — `sessions actives` → renvoi, `écriture` → hook nommé | 197 | 178 | 19 |
| §4 « Lecture » + « Un nouvel agent » (REPRISE, journal conservés) | 38+43 | 51 | 30 |
| §4 « Écriture » — règle déjà au tableau, garde `porte-etat.sh` + Git | 49 | 22 | 27 |
| §4 liste de reprise — champs donnés une seule fois, puces couvertes | 87 | 45 | 42 |
| §4 « Sessions terminées » + « chaque rapport renvoie… » | 18+43 | 30 | 31 |
| §4 intro, « Contrat de synergie », §5, §7 | 145 | 129 | 16 |

**Gardés intacts** : les 11 règles du tableau §4 (comptées : 11), le contrat de prompt en 7 points, le rapport en 10 lignes, les sections 1–7, les deux sections neuves. Chiffres vérifiés par `grep` : 8 h 47, 18 h 17, 27 h, 90 %, 98 %, 11 ms → 81 s, `maxTokens`, `reasoningEffort`, `tools/garde_boucle.py`, règle des 30 min.

La compression a dû toucher l'existant : les deux sections neuves pèsent +174 mots (68 + 106), il fallait donc en retirer 216. Détails absorbés (restaurables si besoin) : « il n'explore pas » (4), « plusieurs heures et délégations possibles » (6), « si la limite tombe avant un résultat » (7), « la roadmap est le plan » (5), « le sous-agent possède son périmètre » (5), « pas de tableau de mesures » dans le rapport (5).

