# Session DSH — relecture

- identifiant : `40e0ebff-e131-4bc9-8561-8c483e28d8b8`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 09:23:47
- agent : standard


## Tour 1

### 👤 Utilisateur

vérifie l'état du projet vs vision et roadmap

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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

⏵ Lecture de l'état, de la roadmap et de la vision pour confronter le projet

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-18, 09 h 10 HNE (**N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N4.9** inédites 9/20 ; **N2** porte 2,6835 re-pinnée, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; N6.7 OCR FR 0,477 ; **1 143 f. / 1 620 JSON**)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: > **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
7: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.
8: 
9: ## Sessions en cours
10: 
11: ### Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(clôturée 18/12)*
12: 
13: - **Id** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — [`plan.md`](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md).
14: - **Rôle** : **N6.6f + natif non-FPGA** — blocs RSN, N1 neural, N2/N4, D.
15: - **Plan** : N6.6f (preuve Python+Rust fait) ; journée 17/12 : N1 natu
… [13019 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, cinq programmes et trois lignes
2: 
3: > **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N), le **lecteur** (R), les
4: > **interactions** (I) — et les lignes **S** (structures), **L** (bloc langue), **D** (données).
5: > L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
6: > contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
7: >
8: > **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
9: > [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
10: > [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
11: > dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
12: > [`backlog/dependances.md`](backlog/dependances.md). La **
… [50307 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md</path>
<type>file</type>
<content>
1: # [Drave](../theorie/glossaire/entrees/drave.md) — la vision
2: 
3: > *« Stream of logs »* : le flux des listes. Et, en français d'ici, **la drave** — ces billots qu'on confiait à la
4: > rivière au printemps, qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que [fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md) ce moteur : il ne lit
5: > pas des matrices, il conduit un flux.
6: 
7: Ce document dit **ce que le projet cherche**, et ce qu'il refuse. Les chiffres, les protocoles et les comptes rendus
8: vivent dans [`reports/`](../../reports/) ; l'[état](../theorie/glossaire/entrees/etat.md) courant dans [`en-cours.md`](../pilotage/en-cours.md) ; le plan dans
9: [`roadmap.md`](../pilotage/roadmap.md). Ici : ce qui reste vrai quand les chiffres changent.
10: 
11: ## La raison d'être
12: 
13: **Drave est un bus d'événements pour l'IA.** Les activations d'un réseau sont des **faits** — « le [neurone](../theorie/glossaire/entrees/neurone.md) 2 539 de
14: la [couche](../theorie/glossaire/entrees/couche.md) 23 a valu 27,8 » —, regroupés en **listes 
… [10323 caractères tronqués]
  ```

- **bash** `{"command": "git status --short && echo '---' && git log --oneline -15", "description": "Show working tree status and recent commits", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
---
ce89e8c64 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
7e0dfafc9 Clôture session e860c41f — rapport de session final (archive)
519d48f6e Clôture session e860c41f — bilan (Programme I, Interlingua vagues 1–10, A6.2/décodeur/DRVM), 713 tests, porte 128, last commit 8aa382a3e
8aa382a3e Vague 10 — A6.2 routage appris ÷2 (PPL 32,30 vs 35,99 ; ÷10 non atteint), décodeur hybride COPY 180/180 (libre 0/180, ablation 0,0), DRVM renforcé 0,6296 vs NB 0,80 ; porte 128 tests
76a1f3abd Interlingua vague 9 — T-5 gold de référence non humain (1014 items, humain=false, protocole T15/B13, 9 tests), I13 mesurée, porte 124 tests (40,17 s), 701 tests interaction
8ae82e967 Interlingua vague 8 post-torch — T-1 PyTorch C4 CUDA, T-2 tête DRVM torch (parité 1,7e-5, A/B négatif), T-3 décodeur appris (0/180 vs symbolique 180/180), T-4 signature Ed25519+rotation ; porte 115 tests (41,97 s)
3fdb75b1c Interlingua — compteur final 670 tests (vague 7 comprise), état 19 h 00
d991d8ce3 Interlingua vague 7 — C6d HMAC+ancre audit (13 tests), C2d contrats exécutables 211 contrôles (10 tests), C3d corpus réel 90 docs/540 surfaces (7 tests) ; fiche backlog I13, porte 93 tests (14,33 s)
7d3d9bff3
… [1257 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des validateurs d'état et de la cohérence des documents

- **bash** `{"command": "ls tools/ | head -80; echo '---'; ls work/portes 2>/dev/null | tail -5; echo '---'; ls -t work/portes/*/registre.txt 2>/dev/null | head -5", "description": "List tools and recent gate registries", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
a62_routage_appris.py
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
banc_modele.py
banc_palier1_critere.py
banc_palier1_critere_v3.py
banc_palier1_critere_v4.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
banc_rag_contenu.py
banc_rag.py
banc_semantique.py
banc_trois_mondes.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_preuve.py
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
c8_sonde_lineaire.py
cache_pont.py
c
… [633 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_etat_a_jour.py; echo \"EXIT:$?\"", "description": "Check state freshness validator", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
état · dernier fait 8aa382a3e · dernier état 519d48f6e
  ✅ aucun fait commité après le dernier état
EXIT:0
  ```

- **bash** `{"command": "python3 tools/verifie_en_cours.py; echo \"EXIT:$?\"", "description": "Check en-cours document validator", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
en-cours · 1851 mots · 7 sections · 3 session(s) · 0 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
EXIT:0
  ```

- **bash** `{"command": "python3 tools/verifie_journal.py; echo \"EXIT:$?\"", "description": "Check journal validator", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
journal · 76 jour(s) · 442 session(s) · 4670 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
EXIT:0
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -40; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run documentation review", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
revue de documentation · 1143 fiche(s) · 1620 JSON · 158 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
EXIT:0
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | tail -30; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Check document size budgets", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    8005    430   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2779    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1976    188   T1   2500  docs/imp
… [435 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifier_schemas.py 2>&1 | tail -20; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Validate SVG schemas", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
schémas · 499 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
EXIT:0
  ```

### 🤖 Assistant

⏵ Contrôle des portes, du registre et des écarts entre documents

- **bash** `{"command": "awk '$1 ~ /^porte-/ && $2' work/portes/final-1217/registre.txt | wc -l; awk '$1 ~ /^porte-/ && $2' work/portes/final-1217/registre.txt | grep -v 'OK\\|ok\\|vert' | head -30; echo '---summary---'; tail -40 work/portes/final-1217/registre.txt; echo '---jour---'; ls -la work/portes/final-1 … [146 caractères tronqués]`

  ```
0
---summary---
porte-n2 0 60
porte-n3-cache 0 6
porte-n3-composition 0 6
porte-n3-court 0 6
porte-n3-deux-processus 0 5
porte-n3-deux-regions 0 4
porte-n3-generation 0 9
porte-n3-inventaire 0 0
porte-n3-moteurs 0 4
porte-n3-placement 0 4
porte-n3-pont 0 5
porte-n3-positions 0 5
porte-n3-profondeur 0 5
porte-n3-refus 0 7
porte-n3-reseau 0 4
porte-n3-route 0 5
porte-n3-routes 0 4
porte-n3-service-briques 0 6
porte-n3-service 0 5
porte-n3-seuil 0 5
porte-n3-sparsite-compte 0 5
porte-n3-sparsite 0 4
porte-n3-variante 0 6
porte-rsn 0 17
--- 24 vertes, 0 rouges ---
---jour---
work/portes/final-1217/:
total 100
drwxr-xr-x. 1 stephane stephane 1018 17 déc 15:54 .
drwxr-xr-x. 1 stephane stephane 2190 17 déc 15:51 ..
-rw-r--r--. 1 stephane stephane 1085 17 déc 15:52 porte-n2.log
-rw-r--r--. 1 stephane stephane  418 17 déc 15:52 porte-n3-cache.log
-rw-r--r--. 1 stephane stephane  755 17 déc 15:52 porte-n3-composition.log
-rw-r--r--. 1 stephane stephane  907 17 déc 15:52 porte-n3-court.log
-rw-r--r--. 1 stephane stephane  369 17 déc 15:52 porte-n3-deux-processus.log
-rw-r--r--. 1 stephane stephane  481 17 déc 15:52 porte-n3-deux-regions.log
-rw-r--r--. 1 stephane stephane  353 17 déc 15:52 po
… [9832 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "offset": 402}`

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
7: > **Sous-ensemble final du 17/12 (15 h 51 → 15 h 54, après les commits concurrents A6.2/I12) :**
8: > `PORTES="rsn n2 n3"` — **24/24 vertes, 0 rouge** (`porte-rsn` 12 cas, `porte-n2` 2,6835,
9: > `porte-trois-niveaux` ; journal `work/portes/final-1217/registre.txt`) ; docs, état, sessions,
10: > tableaux, journal et schémas verts au même moment (`T0 4 000`, `en-cours` 1 875 mots).
11: >
12: > **Passe du 17/12 (jour, 11 h 36 → 13 h 36) :** **112 portes, 109 vertes, 3 rouges** —
13: > `indice` (859 s) et `melange` (105 s) **tolérées** ; `porte-sessions` **rouge de circonstance**
14: > (plan d'une session clôturée `e860c41f` dont la ligne d'état était du texte libre, parseur strict),
15: > **corrigée** (`
… [8535 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
402: | A5.4 FPGA | le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel | **NIC installée (10/12)** : ConnectX-3 Pro **x8 Gen3** (la carte plafonne), **2 × 40G**, **NUMA 1**, **2/2 liens down** ([fiche](../../reports/rapport-nic-40g-hauru.md)) ; câblage **B** en place ; **G6a fait**, **G6b** attend **G3** ; **accès rig opérationnel** (`ssh rig`) et **4/4 cartes** en JTAG ; **PHY 40G émet** (`tx_lanes_stable=1` sur QSFP0 et QSFP1, refclk T7/T6) ; **VJTAG lu** ; **l'horloge 125 MHz est vivante** (125 MHz, compteur) ; **le refclk 644 MHz est vivant** (compteur LVDS) ; **tls=0** sur les deux cartes ; **diagnostic logiciel complet** : contrôleur `0x2840` et bus status `0x00E01400`, tous deux sans ID ni verrou — **blocage matériel** (refclk/calibration) ([synthèse](../../reports/rapport-synthese-40g.md)) ; les écritures et l'égalisation ne donnent **aucun lien** ; la carte des registres est introuvable des sources locales — le **forwarding passe 9/9** et la **chaîne 4/4** en simulation ; les **AOC sont présents et 40G** (ID 0x0D, 40GBASE-CR4) ; le NIC n
… [2619 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/porte-*.sh | wc -l; echo '---'; ls tools/ | grep -E 'verifie|revue|porte-tableaux|sessions' ; echo '---'; python3 tools/sessions.py --status 2>&1 | tail -20", "description": "Count gate scripts and check sessions status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtri … [5 caractères tronqués]`

  ```
113
---
archive_sessions.py
audit_sessions.py
porte-sessions.sh
porte-tableaux.sh
revue_documentation.py
sessions.py
surveille_sessions.py
verifie_backlog.py
verifie_contamination.py
verifie_en_cours.py
verifie_etat_a_jour.py
verifie_exemples.py
verifie_journal.py
verifier_bilan.py
verifier_chaine_etat.py
verifier_ci.py
verifier_faq.py
verifier_formats.py
verifier_liens_faq.py
verifier_liens.py
verifier_ocr.py
verifier_parite_native.py
verifier_performance_fix.py
verifier_schema_produit.py
verifier_schemas.py
verifier_table_types.sh
verifier_v41_engram.py
verifier_v41_mhc.py
verifie_structures_secours.py
---
    71d57f53-8b41-4220 · terminé  · 70307 min · docs/pilotage/en-cours.md, docs/methode/continuite.md, tools/sessions.py, journal/sessions/README.md, journal/sessions/_modele/plan.md, tools/porte-sessions.sh
      → aucune — coordination close ; les trois plans migrés et les sessions archivées par `22e518ee`.
    8156fdcb-5033-4ba4 · terminé  · 70311 min · R0.1–R0.5
      → la boucle de lecture (R11, dépend de N2) ou la restitution (R31, dépend de R21) — toutes deux hors R0 ; sinon consolidation.
    9a4f27c3-962c-4b60 · terminé  · 6336 min · N5-k (campagne cerveau), R2.1 (tamp
… [2352 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E 'en-cours|roadmap|T0|T1' | head -30; echo '---'; wc -w docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/theorie/vision.md", "description": "Check key document word counts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrine … [3 caractères tronqués]`

  ```
8005    430   T1   9000  docs/pilotage/roadmap.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    3498    334   T1   3500  README.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2779    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1976    188   T1   2500  docs/implantation/format-flux.md
  T0 max : 3976 mots (budget 4 000)
---
 1851 docs/pilotage/en-cours.md
 8348 docs/pilotage/roadmap.md
 1472 docs/theorie/vision.md
11671 total
  ```

### 🤖 Assistant

⏵ Lecture du registre des portes et des journaux de clôture récents

- **bash** `{"command": "head -5 work/portes/jour-1217/registre.txt; echo '---'; awk '$1 ~ /^porte-/ && $2 != 0' work/portes/jour-1217/registre.txt; echo '---count---'; awk '$1 ~ /^porte-/' work/portes/jour-1217/registre.txt | wc -l; awk '$1 ~ /^porte-/ && $2 == 0' work/portes/jour-1217/registre.txt | wc -l; ta … [306 caractères tronqués]`

  ```
porte-a2.6-experts 0 0
porte-action 0 0
porte-adaptateur-sortie 0 72
porte-audit-drapeaux 0 171
porte-b1110-hybride 0 0
---
porte-indice 1 859
porte-melange 1 105
porte-sessions 1 0
---count---
112
109
--- 109 vertes, 3 rouges ---
---final---
porte-n3-variante 0 6
porte-rsn 0 17
--- 24 vertes, 0 rouges ---
---other registres---
work/portes-jour-full.log
work/portes-nuit-full.log
work/portes-1130-1410.log
work/portes-1130-1315.log
work/portes-1130-0855.log
  ```

- **bash** `{"command": "date; git log -5 --format='%h %ci %s'; echo '---'; ls -t journal/ | head -10; echo '---'; ls journal/2026-12-18 2>/dev/null | head -20", "description": "Check dates and recent journal directories", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 09:24:37 EST
ce89e8c64 2026-12-18 09:17:18 -0500 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
7e0dfafc9 2026-12-18 09:11:02 -0500 Clôture session e860c41f — rapport de session final (archive)
519d48f6e 2026-12-18 09:07:11 -0500 Clôture session e860c41f — bilan (Programme I, Interlingua vagues 1–10, A6.2/décodeur/DRVM), 713 tests, porte 128, last commit 8aa382a3e
8aa382a3e 2026-12-18 08:51:04 -0500 Vague 10 — A6.2 routage appris ÷2 (PPL 32,30 vs 35,99 ; ÷10 non atteint), décodeur hybride COPY 180/180 (libre 0/180, ablation 0,0), DRVM renforcé 0,6296 vs NB 0,80 ; porte 128 tests
76a1f3abd 2026-12-17 21:42:46 -0500 Interlingua vague 9 — T-5 gold de référence non humain (1014 items, humain=false, protocole T15/B13, 9 tests), I13 mesurée, porte 124 tests (40,17 s), 701 tests interaction
---
THEMES.md
README.md
2026-12-18
sessions
2026-12-17
2026-12-16
2026-12-15
2026-12-14
2026-12-13
2026-12-12
---
modele.md
portes.md
README.md
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py 2>&1 | tail -15; echo \"EXIT:${PIPESTATUS[0]}\"; echo '---'; bash tools/porte-tableaux.sh 2>&1 | tail -5; echo \"EXIT:${PIPESTATUS[0]}\"; echo '---'; bash tools/porte-vision.sh 2>&1 | tail -5; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run backlog, … [88 caractères tronqués]`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
EXIT:0
---
  ✅ 2434 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6663 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
EXIT:0
---
[still running after 60000ms; moved to background job bash-1812]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "grep -rn \"113\" docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md docs/pilotage/roadmap.md | head -20; echo '---'; ls tools/porte-interlingua.sh 2>/dev/null; ls -l tools/porte-*.sh | tail -5", "description": "Check gate count references across pilotage docs", "workdi … [54 caractères tronqués]`

  ```
docs/pilotage/en-cours.md:85:| portes | **113** | `tools/porte-*.sh` |
---
tools/porte-interlingua.sh
-rwxr-xr-x. 1 stephane stephane  3193 10 oct 11:21 tools/porte-tokenizer-kimi.sh
-rwxr-xr-x. 1 stephane stephane  9998 31 oct 12:55 tools/porte-topologie.sh
-rwxr-xr-x. 1 stephane stephane  3232 29 oct 20:52 tools/porte-trace.sh
-rwxr-xr-x. 1 stephane stephane  5568 17 déc 10:05 tools/porte-trois-niveaux.sh
-rwx--x--x. 1 stephane stephane  9653 15 oct 18:09 tools/porte-vision.sh
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md</path>
<type>file</type>
<content>
1: # Registre des manques
2: 
3: > **Dernière vérification : 2026-10-27.**
4: 
5: > **Résumé —** Le registre des manques mesurés (M1–M9, N1–N5, architecture) ; chaque ligne porte la
6: > mesure qui l'établit et ce qu'elle bloque. **Chargement :** document daté ; **ne pas charger par
7: > défaut**. Lire ce résumé, puis la section utile.
8: 
9: > **Document daté.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
10: > **feuille de route courante** est [`roadmap.md`](roadmap.md) ; l'**état** est
11: > [`en-cours.md`](en-cours.md).
12: 
13: > 9 octobre 2026 (**dernière vérification : 2026-10-27**). Ce que le dépôt **ne sait pas faire**,
14: > consigné comme manque — pas comme résultat. Chaque ligne porte la mesure qui l'établit, ce
15: > qu'elle bloque, et où c'est documenté. Rien ici n'est une feuille de route : la feuille de route
16: > courante est [`roadmap.md`](roadmap.md) ; le plan d'origine est archivé
17: > (`docs/archive/plan-cerveau-complet.md`).
18: 
19: ---
20: 
21: ## 1. Les manques du MOTEUR
22: 
23: | # | manque | ce qui l'établit
… [11356 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecte de la porte vision et contrôle des écarts de comptage et de clôture

- **job_output** `{"job_id": "bash-1812", "wait": true, "timeout_ms": 30000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "grep -rn \"porte-interlingua\\|interlingua\" work/ 2>/dev/null | head -20; echo '---'; git log --oneline -- tools/porte-interlingua.sh | head -5; echo '---'; bash tools/porte-interlingua.sh 2>&1 | tail -8; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Check interlingua gate history a … [73 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1814]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "ls journal/2026-12-18; echo '---'; ls journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/; echo '---'; sed -n '1,160p' journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/cloture.md", "description": "Read session closure for Programme I session", "workdir": "/home/stephane/Data13TB … [26 caractères tronqués]`

  ```
modele.md
portes.md
README.md
---
cloture.md
digest.md
plan-autonome-2.md
plan-autonome-3.md
plan-autonome.md
plan-interlingua-6-chantiers.md
plan.md
rapport.md
session.v4.jsonl.zstd
---
# Session `e860c41f` — fermée le 2026-12-18 à 09 h 10

> **Id DSH** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b`.
> **Rôle** : **Programme I** (formats, actions, interactions, socle sémantique neutre Panini-FS),
> puis **I13 Interlingua** (6 chantiers, vagues 1–10) et déblocage post-torch (A6.2, décodeur,
> DRVM natif).
> **Clôture** : demande humaine « peut-on clore cette session » du 2026-12-18 ; arbre propre,
> branche `s/v7` synchronisée avec `origin/s/v7` à `8aa382a3e`.

## Ce qui a été fait

- **Programme I (I01–I12)** : 6 formats, 12 actions/3 capacités, 3 surfaces, 34 commandes,
  socle I06/I08, adaptateurs I12 (comptes persistants/admin, verrou sessions, fichiers/OntoWave,
  **FUSE noyau réel**, file d'exécution durable + bail worker, mTLS/CRL, parcours intégral) ;
  I09 clos par le négatif (`drave-n0` MLP numpy, N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0).
- **A6.2 HC** : flux hyper-connexions V4.1 compté (1 638 400 val/jeton, 838,86 Mo/passe de 128,
  borne haute 3,36 Go, dérivé sans trace 
… [2495 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/; echo '---'; sed -n '1,160p' journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/cloture.md", "description": "Read session closure for native/non-FPGA session", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
cloture.md
digest.md
plan.md
rapport.md
session.v4.jsonl.zstd
---
# Session `5bfd42e1` — fermée le 2026-12-18 à 09 h 15 HAE

> **Id DSH** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`.
> **Rôle** : **N6.6f + natif non-FPGA** — blocs RSN par le moteur, N1 neural (gabarits puis naturel),
> N2/N4/N6/N7, miroir/fuite N1, D et budgets documentaires.
> **Clôture** : demande humaine « est-on prêt à clore cette session ? » du 2026-12-18 ; arbre propre,
> branche `s/v7` synchronisée avec `origin/s/v7` avant le commit de clôture (dernier commit public
> `8aa382a3e`).

## Ce qui a été fait

- **N1 neural — gabarits** : q28 SFT surface → `RSN1`, 100 % aléatoire (1000/1000), 99,28 % lexical
  (1382/1392), 5ᵉ gabarit 99,4 %, bout en bout 400/400, QA neural ~15 % vs N3 100 % (N2/N3
  symboliques conservés).
- **N1 neural — naturel 10× (17/12)** : corpus 45 000 paires multi-sources, 1 000 val/test, 500
  externes ; base 16k réel 12/61 (19,67 %) F1 0,474 ; **24k** réel 13/61 (21,31 %) F1 0,474 ;
  **32k** réel 11/61 (18,03 %) **F1 0,5046** (seuil F1 franchi seul), littérature 32/300 (10,67 %)
  F1 0,380, externe 33/500 (6,6 %) F1 0,354, gabarits 96–99 % ; littérature 1 000 : 62/1000
  (6,2 %) F1 0,307. 
… [2681 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"I13\\|I09\\|I12\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -30; echo '---'; grep -rn \"3/4 JTAG\\|4/4 cartes\\|G3\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -20", "description": "Cross-check I-phase and JTAG statements in docs", "workdir": "/ … [48 caractères tronqués]`

  ```
docs/pilotage/en-cours.md:33:- **Ce qu'elle fait** : I01–I12 clos ; A301b–A312 ; A6.2 HC/routage ÷2 ; Interlingua 6 chantiers, vagues 1–10 (A6.2/décodeur/DRVM ; [synthèse](../../reports/rapport-interlingua-synthese.md)) ; clôture [`cloture.md`](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/cloture.md).
docs/pilotage/en-cours.md:55:**Programme I — les interactions (17/12).** 12 mesurées : I01 [144/144](../../reports/rapport-i01-formats.md) · I02 [12/12, 8/8](../../reports/rapport-i02-actions.md) · I03 [36](../../reports/rapport-i03-interaction.md) · I05 [9/9](../../reports/rapport-i05-modules.md) · I10 [12/12, 15/15](../../reports/rapport-i10-interfaces.md) · I11 [12/12](../../reports/rapport-i11-cas-usage.md) · I04 [10/10](../../reports/rapport-i04-executeur.md) · I06 [10/10](../../reports/rapport-i06-socle.md) · I07 [12/12](../../reports/rapport-i07-corpus-interactions.md) · I08 [4→1, 8/8](../../reports/rapport-i08-promotion.md) · I09/I12 [clos 17/12](../../reports/rapport-journee-17-12.md) · A3 60/5, A4 27/27.
docs/pilotage/en-cours.md:100:| **I — les interactions** | **I09, I12** | `torch` absent tête DRVM ; FUSE/OntoWave/TLS différés | clôturée 17/12 (13/13 portes
… [4954 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des écarts factuels (JTAG, I13, backlog, publication)

- **bash** `{"command": "git status -sb; echo '---'; git log --oneline origin/s/v7..HEAD 2>/dev/null | head; echo '---remote---'; git remote -v | head -4; echo '---'; git branch -vv | head -5", "description": "Check branch sync with origin", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
## s/v7...origin/s/v7
---
---remote---
origin	git@github.com:stephanedenis/drave.git (fetch)
origin	git@github.com:stephanedenis/drave.git (push)
---
  backup/pre-scrub-20261101-133055 5d5c1ee93 DONNÉES — LES DIX LANGUES SONT LÀ : 21,6 M ARTICLES, 31,4 G CARACTÈRES, 38,8 GO, 0 FUITE
  master                           f80a173b4 [origin/master] Dernier lot du 01/12 — les 9 grammaticalité du banc de nuit et la courbe PPL wikitext2 (16), les sessions des sous-agents (palier 1, porte, OCR) ; état à 899 fiches / 1 370 JSON
  s/close                          1d2cd6af4 ÉTAT — HEURE 16 H 33 ; B13 165/165 (CANDIDATS VERBES), D RESTAURÉ 62, 2 048 À 3 950 PAS
* s/v7                             ce89e8c64 [origin/s/v7] 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
  ```

- **bash** `{"command": "grep -rn \"JTAG\" reports/rapport-synthese-40g.md reports/rapport-ring-40g-phy.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md 2>/dev/null | head -30; echo '---date reports---'; ls -lt reports/*40g* reports/*nic* 2>/dev/null | head -10", "description": "Find current JTAG status in … [72 caractères tronqués]`

  ```
reports/rapport-ring-40g-phy.md:60:  manquer. À vérifier avec un JTAG Avalon.
reports/rapport-ring-40g-phy.md:71:2. **Ajouter le JTAG Avalon** (`altera_jtag_avalon_master`) au Qsys : lire les compteurs du MAC et
reports/rapport-ring-40g-phy.md:97:## 7. VJTAG — le registre d'état est en place, pas encore lisible (11/12, 9 h)
reports/rapport-ring-40g-phy.md:110:cartes ont été laissées en deux ports (1-3.2..4) et en test VJTAG (1-3.1).
reports/rapport-ring-40g-phy.md:112:## 8. VJTAG : le protocole est craqué, la PHY 40G émet (11/12, 10 h 40)
reports/rapport-ring-40g-phy.md:114:**Le protocole.** Le hub VJTAG se lit avec l'instruction **USER1** (`0x00E`) et un DR de
reports/rapport-ring-40g-phy.md:116:registre d'identification du hub donne **m = 3, n = 2**, et le nœud VJTAG est à l'**adresse 1**
reports/rapport-ring-40g-phy.md:168:pilote par un **JTAG Avalon master** et un script. Piste suivante : un petit maître `status`
reports/rapport-ring-40g-phy.md:169:(séquence ROM) ou le JTAG Avalon constructeur, pour lire/écrire les registres de la PCS.
reports/rapport-ring-40g-phy.md:174:(Avalon-MM, 125 MHz), et un **VJTAG à IR 3 bits** dont la valeur sélectionne le registre à lire.
reports/rap
… [2762 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"I13\" docs/pilotage/programme-i.md docs/pilotage/backlog/index.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -30; echo '---'; sed -n '1,80p' docs/pilotage/backlog/I13-interlingua-semantique.md 2>/dev/null", "description": "Check I13 status across plan documents … [64 caractères tronqués]`

  ```
docs/pilotage/programme-i.md:67:| **I5 — l'interlingua sémantique** | un sens neutre Panini-FS/RSN typé, N surfaces, N modules contractuels, vérification et corpus — sans compression comme finalité | I13 interlingua sémantique | ✅ **mesurée (17/12)** : 6 chantiers, vagues 1–9 livrées, 701 tests, porte `porte-interlingua` 124 tests ; limites nommées (gold humain T15/B13, ACME, HSM) |
docs/pilotage/backlog/index.md:119:| I13 | [Interlingua sémantique Drave/Panini-FS et modules natifs](I13-interlingua-semantique.md) | mesurée | P3 | I06, I10, I12 | I5.1 |
docs/pilotage/roadmap.md:73:- **I — les interactions (17/12)** : **I01–I13 sont mesurés** — I13 **mesurée 17/12** (6 chantiers, 701 tests, porte 124, limites humaines/ACME/HSM nommées) ; I09 **clos 17/12** par le
---
# I13 — Interlingua sémantique Drave/Panini-FS et modules natifs

> **Statut** : mesurée · **Priorité** : P3 · **Programme** : I · **Dépend de** : I06, I10, I12
> **Ligne de roadmap** : I5.1 · **Fiches de résultat** : [`rapport-interlingua-synthese`](../../../reports/rapport-interlingua-synthese.md), [`entrée interlingua`](../../../reports/rapport-interlingua-modele.md), [`corpus`](../../../reports/rapport-interlingua-co
… [5575 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"49 fiches\\|50 fiches\\|65 arêtes\\|68 arêtes\\|5 à la frontière\\|frontière (3)\\|frontière (5)\" docs/ | head -20; echo '---'; tail -20 work/portes/final-1217/porte-rsn.log; echo '---'; sed -n '1,100p' journal/2026-12-18/portes.md", "description": "Check backlog counts and  … [86 caractères tronqués]`

  ```
docs/schemas/backlog-dependances.svg:4:  <desc>50 nœuds : les 49 fiches du backlog et 1 ligne(s) ouverte(s) sans fiche, avec les dépendances dures et douces entre elles. Les flèches pleines sont des dépendances dures, les pointillés des plafonds. La lecture va de haut en bas ; un nœud sans flèche entrante est non bloqué.</desc>
docs/schemas/chantiers-decision.svg:8:  <text x="24" y="66" font-family="Verdana, DejaVu Sans, sans-serif" font-size="9" fill="#2e7d32">frontière (5) : A6.2, I09, I12, N2, N4</text>
docs/pilotage/backlog/index.md:11:> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **49 fiches** : 20 pour R, 17 pour les lignes
docs/pilotage/backlog/dependances.md:9:> **Relevé du 2026-12-16.** 49 fiches, 1 ligne ouverte **sans fiche**, 65 arêtes dures,
docs/pilotage/roadmap.md:424:- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — 65 arêtes dures,
docs/pilotage/en-cours.md:102:| **Backlog — graphe** | **49 fiches, 65 arêtes, 5 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |
---
=== 7. le moteur EXÉCUTE les blocs identite et flou (N6.6f) ===
  ✅ identite et flou exécutés 
… [4622 caractères tronqués]
  ```

- **bash** `{"command": "ls journal/2026-12-18; echo '---'; sed -n '1,120p' journal/2026-12-18/README.md; echo '---'; sed -n '1,120p' journal/2026-12-18/modele.md", "description": "Read latest journal entries", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
modele.md
portes.md
README.md
---
# 2026-12-18

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-18/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**3 commits** · **5 session(s)** · **2 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| modele | 2 | [modele.md](modele.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `535c9590-ca9e-4b67-a625-241768482dea` | Dépôt /home/stephane/Data13TB/stephane | 2026-12-18 08:21 | 0.5 h | [rapport](../sessions/535c9590-ca9e-4b67-a625-241768482dea/rapport.md) · [digest](../sessions/535c9590-ca9e-4b67-a625-241768482dea/digest.md) |
| `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` | Avancement des travaux sans FPGA | 2026-12-14 17:27 | 87.8 h | [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md) |
| `898a3c94-cdc5-4c11-87be-a5fcbf50fc9c` | Dépôt /home/stephane/
… [3550 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des faits JTAG et de la fraîcheur du backlog

- **bash** `{"command": "grep -rn \"4/4.*JTAG\\|JTAG.*4/4\\|3/4.*JTAG\\|JTAG.*3/4\" reports/ journal/ docs/ --include='*.md' | head -30", "description": "Search JTAG card counts across repo", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
reports/INDEX.md:151:| [rapport-cablage-v2.md](rapport-cablage-v2.md) | Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés |
reports/INDEX.md:1001:| [rapport-rig-acces-jtag.md](rapport-rig-acces-jtag.md) | Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2 |
reports/INDEX.md:1109:| [rapport-usb-4-liens.md](rapport-usb-4-liens.md) | Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down |
reports/rapport-nic-40g-hauru.md:21:  (`ssh rig`, clé dédiée ; **4/4** cartes en JTAG — [fiche d'accès](rapport-rig-acces-jtag.md)) ; les deux AOC sont branchés entre la NIC et les extrémités
reports/rapport-rig-acces-jtag.md:1:# Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2
reports/rapport-cablage-v2.md:1:# Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés
reports/rapport-usb-4-liens.md:1:# Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:39838:⏵ **3 FT232H sur 4 sont maintenant vus** (ports 2-1.3.1/3/4, ttyUSB0/1/2) ; le 4ᵉ manque, et tous ont `SerialNu
… [7259 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"49 fiches\\|50 fiches\\|fiches\" docs/pilotage/backlog/index.md | head -10; echo '---'; sed -n '1,30p' docs/pilotage/backlog/dependances.md; echo '---'; python3 tools/verifie_backlog.py", "description": "Inspect backlog counts and dependency summary", "workdir": "/home/stephan … [36 caractères tronqués]`

  ```
11:> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **49 fiches** : 20 pour R, 17 pour les lignes
45:**20 fiches.** La colonne « dépend de » ne porte que les **arêtes dures** ; les plafonds et les
74:**17 fiches compactes.** Elles ne recopient pas les mesures : elles disent l'état, ce qui bloque, la porte et la
99:**13 fiches.** La charte est [`../programme-i.md`](../programme-i.md), le plan détaillé
159:- [Les résultats](../../../reports/README.md) — les fiches mesurées.
---
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> cinq chantiers (A, B, N, R, I), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-12-16.** 49 fiches, 1 ligne ouverte **sans fiche**, 65 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont é
… [1450 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"porter.*vision\\|vision\" docs/pilotage/en-cours.md | head -20; echo '---'; grep -rn \"dernière passe\\|derniere passe\" docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md | head -10; echo '---'; grep -rn \"porte-interlingua\" work/portes/jour-1217/registre. … [200 caractères tronqués]`

  ```
---
docs/pilotage/en-cours.md:90:| dernière passe | **17/12 13 h 36** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et `melange` (105 s) tolérées ; `sessions` rouge de circonstance corrigée et rejouée verte ; `porte-trois-niveaux`/`porte-rsn` 12 cas/`cargo` 174 verts | `work/portes/jour-1217/registre.txt` (local) |
docs/pilotage/references-non-regression.md:77:| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
---
(absent si vide)
  ```

- **bash** `{"command": "sed -n '1,80p' docs/pilotage/backlog/A6.2-moe-local.md 2>/dev/null | head -50; echo '---'; sed -n '1,80p' reports/rapport-a6.2-routage-appris.md 2>/dev/null | head -60", "description": "Read A6.2 latest report and backlog fiche", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrin … [4 caractères tronqués]`

  ```
# A6.2 — Routage MoE appris (MoE local)

> **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md) (mesurés)
> **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
> **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).

## Le besoin

Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux**, pas avec le chargement.

## L'état

**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ; le **flux** est mesuré (16,6 Mo/128 jetons, 5 400 o/bloc/j
… [5178 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Datation des faits JTAG et contrôle du résumé roadmap

- **bash** `{"command": "ls -l --time-style=long-iso reports/rapport-rig-acces-jtag.md reports/rapport-cablage-v2.md reports/rapport-usb-4-liens.md reports/rapport-nic-40g-hauru.md 2>/dev/null; echo '---'; sed -n '1,40p' reports/rapport-usb-4-liens.md; echo '---'; sed -n '1,25p' reports/rapport-cablage-v2.md",  … [114 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 1016 2026-12-13 12:00 reports/rapport-cablage-v2.md
-rw-------. 1 stephane stephane 5758 2026-12-10 22:51 reports/rapport-nic-40g-hauru.md
-rw-------. 1 stephane stephane 4832 2026-12-10 22:51 reports/rapport-rig-acces-jtag.md
-rw-------. 1 stephane stephane 7181 2026-12-14 15:05 reports/rapport-usb-4-liens.md
---
# Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down

> **Le chiffre.** Sur le rig, **3 des 4 liaisons USB** sont présentes : **`1-3.1`**, **`1-3.3`**,
> **`1-3.4`** ; **`1-3.2`** échoue à l'énumération sur le **port 2 du hub** (`usb 1-3-port2:
> Cannot enable. Maybe the USB cable is bad?` → `unable to enumerate USB device`), y compris
> après un cycle `authorized 0 → 1` du hub. Les 3 cartes joignables ont été **reprogrammées**
> avec le design courant (`ring_top.svf`, md5 `3912e270…`) : **`1-3.3` et `1-3.4` = `0xA5A501E6`**
> (`tx_stable = 1`), **`1-3.1` = `0xA5A501E4`** (`tx_stable = 0`). Le **lien NIC reste down**
> (`carrier 0`, `Link detected: no` sur `p6p1` et `p6p2`).
>
> **Ligne de roadmap** : A5.4 · **Date** : 2026-12-14 · **JSON** : [`usb-4-liens.json`](usb-4-liens.json).

## 1. Les 4 liaison
… [2488 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"dernière passe\\|112 portes\\|113 portes\\|113ᵉ porte\" docs/pilotage/en-cours.md docs/pilotage/references-non-regression.md docs/pilotage/roadmap.md docs/pilotage/programme-i.md | head -20; echo '---'; sed -n '1,80p' docs/pilotage/programme-i.md", "description": "Read progra … [99 caractères tronqués]`

  ```
docs/pilotage/en-cours.md:90:| dernière passe | **17/12 13 h 36** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et `melange` (105 s) tolérées ; `sessions` rouge de circonstance corrigée et rejouée verte ; `porte-trois-niveaux`/`porte-rsn` 12 cas/`cargo` 174 verts | `work/portes/jour-1217/registre.txt` (local) |
docs/pilotage/references-non-regression.md:12:> **Passe du 17/12 (jour, 11 h 36 → 13 h 36) :** **112 portes, 109 vertes, 3 rouges** —
docs/pilotage/references-non-regression.md:77:| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
---
# Le programme I — les interactions, les formats et les actions

> **Charte de programme.** Ce document dit ce qu'est **I**, pourquoi il existe, ses phases I0–I5,
> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-17 : I01–I12 clos ou
> mesurés — I09 clos par le négatif (`drave-n0` MLP numpy entraîné ; `torch` absent pour une
> tête DRVM) ; I12 clos (FUSE noyau, OntoWave-vue, comptes, mTLS/CRL, file, verrou).**
> La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), le plan détaillé
… [6165 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"rapport-journee-17-12\\|rapport-journee-17-12-autonomie\\|rapport-interlingua-synthese\" reports/README.md reports/INDEX.md | head -20; echo '---'; grep -rn \"I13\" docs/pilotage/en-cours.md | head", "description": "Check report index coverage of latest sessions", "workdir":  … [50 caractères tronqués]`

  ```
reports/README.md:109:- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (`N1Neural`, repli, 9/61, défaut inchangé) · [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md) (décodage contraint 8/61, négatif) · [`rapport-n1-surface-v2.md`](rapport-n1-surface-v2.md) (corps neutres, miroir 28/64) ; N4.9 [`rapport-n4-9-regles-analogues.md`](rapport-n4-9-regles-analogues.md) (9/20 inédites) ; palier 1 non validé [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`rapport-palier1-critere-v4-confirmation.md`](rapport-palier1-critere-v4-confirmation.md) · [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) (2,6835) ; N6.7 [`rapport-n6-7-ocr-fr.md`](rapport-n6-7-ocr-fr.md) ; N2 [`rapport-n2-plongement.md`](rapport-n2-plongement.md) · [`rapport-n2-plongement-probe.md`](rapport-n2-plongement-probe.md) ; D [`rapport-integration-traductions-de.md`](rapport-integration-traductions-de.md) ; décisions [`dossier-decisions-2026-12-17.md`](dossier-decisions-2026-12-17.md) · [`inventaire-panini-v14.md`]
… [625 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des portes en cours et des derniers écarts de compteurs

- **job_list** `{}`

  ```
bash-1812 [bash] running — python3 tools/verifie_backlog.py 2>&1 | tail -15; echo "EXIT:${PIPESTATUS[0]}"; echo '---'; bash tools/porte-tableaux.sh 2>&1 | tail -5; echo "EXIT:${PIPESTATUS[0]}"; echo '---'; bash tools/porte-vision.sh 2>&1 | tail -5; echo "EXIT:${PIPESTATUS[0]}"
bash-1814 [bash] running — grep -rn "porte-interlingua\|interlingua" work/ 2>/dev/null | head -20; echo '---'; git log --oneline -- tools/porte-interlingua.sh | head -5; echo '---'; bash tools/porte-interlingua.sh 2>&1 | tail -8; echo "EXIT:${PIPESTATUS[0]}"
  ```

- **bash** `{"command": "grep -rn \"vagues 1–10\\|vagues 1–9\\|701 tests\\|713 tests\\|porte 128\\|porte 124\" docs/pilotage/roadmap.md docs/pilotage/programme-i.md docs/pilotage/en-cours.md docs/pilotage/backlog/I13-interlingua-semantique.md journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/cloture.md | he … [131 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:73:- **I — les interactions (17/12)** : **I01–I13 sont mesurés** — I13 **mesurée 17/12** (6 chantiers, 701 tests, porte 124, limites humaines/ACME/HSM nommées) ; I09 **clos 17/12** par le
docs/pilotage/programme-i.md:67:| **I5 — l'interlingua sémantique** | un sens neutre Panini-FS/RSN typé, N surfaces, N modules contractuels, vérification et corpus — sans compression comme finalité | I13 interlingua sémantique | ✅ **mesurée (17/12)** : 6 chantiers, vagues 1–9 livrées, 701 tests, porte `porte-interlingua` 124 tests ; limites nommées (gold humain T15/B13, ACME, HSM) |
docs/pilotage/en-cours.md:33:- **Ce qu'elle fait** : I01–I12 clos ; A301b–A312 ; A6.2 HC/routage ÷2 ; Interlingua 6 chantiers, vagues 1–10 (A6.2/décodeur/DRVM ; [synthèse](../../reports/rapport-interlingua-synthese.md)) ; clôture [`cloture.md`](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/cloture.md).
docs/pilotage/backlog/I13-interlingua-semantique.md:81:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans l
… [522 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"49 fiches\\|50 fiches\\|65 arêtes\\|68 arêtes\\|frontière (5)\\|frontière (3)\" docs/ tools/verifie_backlog.py | head -20; echo '---'; grep -rn \"0/26\\|B1 0/26\\|26 signatures\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/backlog/*.md | head -10", "descr … [113 caractères tronqués]`

  ```
docs/schemas/backlog-dependances.svg:4:  <desc>50 nœuds : les 49 fiches du backlog et 1 ligne(s) ouverte(s) sans fiche, avec les dépendances dures et douces entre elles. Les flèches pleines sont des dépendances dures, les pointillés des plafonds. La lecture va de haut en bas ; un nœud sans flèche entrante est non bloqué.</desc>
docs/schemas/chantiers-decision.svg:8:  <text x="24" y="66" font-family="Verdana, DejaVu Sans, sans-serif" font-size="9" fill="#2e7d32">frontière (5) : A6.2, I09, I12, N2, N4</text>
docs/pilotage/backlog/index.md:11:> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **49 fiches** : 20 pour R, 17 pour les lignes
docs/pilotage/backlog/dependances.md:9:> **Relevé du 2026-12-16.** 49 fiches, 1 ligne ouverte **sans fiche**, 65 arêtes dures,
docs/pilotage/roadmap.md:424:- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — 65 arêtes dures,
docs/pilotage/en-cours.md:102:| **Backlog — graphe** | **49 fiches, 65 arêtes, 5 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |
---
docs/pilotage/en-cours.md:77:**Décisions humaines (17/12).** Dossier [J4/B13/Panini/R4.4/D/Win
… [1735 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py --help 2>&1 | head -20; echo '---'; grep -n \"frontière\\|frontiere\\|fiches\" tools/verifie_backlog.py | head -30", "description": "Inspect backlog verifier definition of frontier", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
usage: verifie_backlog.py [-h] [--svg SVG] [--tables]

Vérifie le graphe des dépendances du backlog.

options:
  -h, --help  show this help message and exit
  --svg SVG   écrit aussi le graphe en SVG
  --tables    imprime les tables du graphe
---
4:POURQUOI CET OUTIL EXISTE. Le backlog est passé de 19 à 29 fiches en une nuit, et les
19:  6. il calcule la **frontière** : ce qui est réellement non bloqué aujourd'hui, et la
61:# (elles bloquent des fiches) mais elles ne portent ni porte ni contrôle négatif : c'est un
71:def fiches() -> list[pathlib.Path]:
73:    modèle et le graphe lui-même ne sont pas des fiches."""
111:    for p in fiches():
132:        # explicitement libre était exclue de la frontière (A6.2, 25/11).
164:    """L'index et les fiches disent-ils le MÊME statut ? Le backlog est écrit deux fois (la
260:def frontiere(noeuds: dict) -> list[str]:
400:        f"{sum(1 for d in noeuds.values() if not d['sans_fiche'])} fiches du backlog et "
551:    libres = frontiere(noeuds)
555:    fiches_n = sum(1 for d in noeuds.values() if not d["sans_fiche"])
559:        f"  fiches {fiches_n} · lignes sans fiche {len(SANS_FICHE)} · "
563:    print(f"  frontière ({len(libres)}) : {', '.
… [39 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des documents touchés par la clôture et des mentions d'Interlingua

- **bash** `{"command": "git show --stat --oneline 8aa382a3e | head -40; echo '---'; git show --stat --oneline 519d48f6e | head -30; echo '---'; grep -in \"interlingua\\|I13\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/programme-i.md | head -30", "description": "Inspect closure commit stat … [90 caractères tronqués]`

  ```
8aa382a3e Vague 10 — A6.2 routage appris ÷2 (PPL 32,30 vs 35,99 ; ÷10 non atteint), décodeur hybride COPY 180/180 (libre 0/180, ablation 0,0), DRVM renforcé 0,6296 vs NB 0,80 ; porte 128 tests
 docs/pilotage/backlog/A6.2-moe-local.md            |    2 +-
 docs/pilotage/en-cours.md                          |    6 +-
 docs/pilotage/interlingua-6-chantiers.md           |    2 +-
 docs/pilotage/roadmap.md                           |    6 +-
 journal/2026-12-18/README.md                       |   28 +
 journal/README.md                                  |    5 +-
 .../46e5043e-a4e5-42ce-a961-914f4c106313/digest.md |   12 +
 .../535c9590-ca9e-4b67-a625-241768482dea/digest.md |  735 ++++++++++++
 .../rapport.md                                     |   99 ++
 .../898a3c94-cdc5-4c11-87be-a5fcbf50fc9c/digest.md |  863 ++++++++++++++
 .../rapport.md                                     |  112 ++
 .../9d9740ac-b27e-4574-bb37-813b2e6f1ac8/digest.md | 1114 ++++++++++++++++++
 .../rapport.md                                     |  119 ++
 journal/sessions/MANIFEST.md                       |    9 +-
 .../e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md |  915 +++++++++++++++
 .../plan-interlingua-6-chan
… [3662 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"version\\|vague 10\\|vague 9\\|713 tests\\|128 tests\" reports/rapport-interlingua-synthese.md docs/pilotage/interlingua-6-chantiers.md 2>/dev/null | head -30; echo '---'; sed -n '1,60p' reports/rapport-interlingua-synthese.md", "description": "Read Interlingua synthesis curr … [75 caractères tronqués]`

  ```
reports/rapport-interlingua-synthese.md:136:  embargo/version, critères de remplacement) + `echantillon_annotation_humaine(n=30)` ; refus
reports/rapport-interlingua-synthese.md:173:- Porte Interlingua : **128 tests verts**, 44,12 s ; 15 JSON stricts ; tests vague 10 :
reports/rapport-interlingua-synthese.md:193:- C2 : format/action/params/version/acte inconnus, surface non UTF-8 → 11/11 refus ;
docs/pilotage/interlingua-6-chantiers.md:7:> patches, versions). La compression est au mieux un effet secondaire, jamais le critère.
docs/pilotage/interlingua-6-chantiers.md:24:versionné, provenance, patches/versions. Canonicalisation déterministe, équivalence
docs/pilotage/interlingua-6-chantiers.md:31:  surface` ; fidélité, équivalence inter-formats, domaine, version, refus nommés ;
docs/pilotage/interlingua-6-chantiers.md:36:Registre unique des modules (nom, type, version, domaine `D`, schéma, refus, tests/A/B).
docs/pilotage/interlingua-6-chantiers.md:52:Registre/index sémantique (type, hash, rôle, annotation, provenance, version, capacité),
docs/pilotage/interlingua-6-chantiers.md:53:requêtes neutres, transformations (annoter, patcher, promouvoir/versionner, projeter),
docs/pilotage/in
… [7480 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"Dernière mise à jour\\|Mis à jour\\|État au\" docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/programme-i.md docs/pilotage/backlog/dependances.md docs/theorie/vision.md | head -20; echo '---'; sed -n '1,25p' docs/pilotage/backlog/index.md", "description": "Ch … [102 caractères tronqués]`

  ```
docs/pilotage/en-cours.md:3:**Mis à jour : 2026-12-18, 09 h 10 HNE (**N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N4.9** inédites 9/20 ; **N2** porte 2,6835 re-pinnée, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; N6.7 OCR FR 0,477 ; **1 143 f. / 1 620 JSON**)**
docs/pilotage/programme-i.md:4:> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-17 : I01–I12 clos ou
---
# Le backlog des fonctionnalités — index

> **Ce que ce dossier est.** Une **fiche par fonctionnalité** à documenter et à implémenter : le programme
> **R (le lecteur)**, les lignes ouvertes des programmes A, B et N, et le **programme I** (formats, actions,
> interactions, socle sémantique). Une fiche n'est **pas** un résultat :
> elle porte le besoin, le contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse. Le
> résultat, quand il existe, vit dans `reports/`.
>
> **La roadmap** est [`../roadmap.md`](../roadmap.md) ; l'**analyse** qui a ouvert le programme R est
> [`../../theorie/lecture-rapide.md`](../../theorie/lecture-rapide.md) ; l'**état courant** est
> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à
… [883 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Collecte des portes lancées en arrière-plan

- **job_output** `{"job_id": "bash-1812", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

- **job_output** `{"job_id": "bash-1814", "wait": true, "timeout_ms": 120000}`

  ```
work/n3/v2-1go.txt:141321:Ainsi, dans la catégorie des langues a posteriori, l'interlingua représente un cas extrême de naturalisme, comme la lingua franca nova (lfn, elefen) ; le novial, l'occidental ou l'ido présentant cette tendance à des degrés moindres.
work/n3/v2-1go.txt:145945:Au contraire, on appelle langue construite, parfois improprement langue artificielle, une langue qui résulte d'une création normative consciente d'un ou de plusieurs individus. C'est notamment le cas de l'espéranto, seule langue construite comptant un nombre significatif de locuteurs, parlée dans plus de 120 pays du monde. Parmi les autres langues construites qui ont au mieux cent fois moins de locuteurs et qui ont dépassé le stade du simple projet on peut citer son dérivé ido, le volapük qu’elle a supplanté, l'interlingua, et plus récemment le lojban, le pandunia, le toki pona, ou des projets de langues imaginaires utilisées dans les œuvres de fiction : klingon (Star Trek), na'vi (Avatar), elfiques (Seigneur des Anneaux)
work/n3/v2-1go.txt:146002:pour faciliter la communication internationale (espéranto, interlingua, pandunia…).
work/n3/v2-1go.txt:156965:interlingua : construite par l’'
work/n3/v2-1go
… [10401 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1814 (bash: grep -rn "porte-interlingua\|interlingua" work/ 2>/dev/null | head -20; echo '---'; git log --oneline -- tools/porte-interlingua.sh | head -5; echo '---'; bash tools/porte-interlingua.sh 2>&1 | tail -8; echo "EXIT:${PIPESTATUS[0]}") finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Vérification de la porte vision et de son périmètre

- **bash** `{"command": "sed -n '1,160p' tools/porte-vision.sh", "description": "Inspect vision gate contents and duration", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# porte-vision.sh — LA VISION : ce qui est VÉRIFIÉ est vérifié, ce qui ne l'est pas est DIT.
#
# POURQUOI CETTE PORTE, ET POURQUOI ELLE NE JUGE PAS LA TOUR. Depuis le 15/10 la faculté de vision
# a un modèle (`models/vision/…`), un banc qui déroule **toute la tour**, et une **référence
# indépendante** (`transformers`) qui dit que la tour **ne concorde pas encore** (55 à 79 % d'écart
# pour une quantification de ~1 % ; `reports/rapport-vision-qwen2vl.md`). Une porte qui exigerait
# l'accord de la tour serait **rouge** — et une porte rouge permanente ne dit plus rien. Cette porte
# vérifie donc **ce qui est établi**, et **dit** ce qui ne l'est pas :
#
#   1. **le banc refuse un fichier sans tour de vision** (un modèle de texte : message clair, pas de
#      panique) — c'est la première chose qu'un banc doit faire ;
#   2. **l'embedding de patchs est EXACT** contre la référence numpy (`tools/vision_ref.py`), sur
#      les **mêmes poids** lus dans le GGUF : l'écart doit rester dans le bruit de virgule
#      flottante (publié le 10/10 : **5,4e-7**) ;
#   3. **les formes sont celles du modèle** (256 patchs × 1280 canaux, 64 jetons × 1536 après
#      fusion) — une tour qui
… [8159 caractères tronqués]
  ```

- **bash** `{"command": "ps -eo pid,etime,cmd | grep -E 'porte-vision|vision' | grep -v grep | head -10", "description": "Check running vision gate process", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
1860862       05:52 bash -c python3 tools/verifie_backlog.py 2>&1 | tail -15; echo "EXIT:${PIPESTATUS[0]}"; echo '---'; bash tools/porte-tableaux.sh 2>&1 | tail -5; echo "EXIT:${PIPESTATUS[0]}"; echo '---'; bash tools/porte-vision.sh 2>&1 | tail -5; echo "EXIT:${PIPESTATUS[0]}"
1860890       05:50 bash tools/porte-vision.sh
1860897       05:50 timeout 2400 env DRAVE_VISION_POIDS=all DRAVE_VISION_COUCHES=32 DRAVE_VISION_FUSION=1 ./drave-core/target/release/drave models/vision/mmproj-Qwen2-VL-2B-Instruct-Q8_0.gguf --banc-vision /tmp/porte-vision/tour.bin
1860898       05:50 ./drave-core/target/release/drave models/vision/mmproj-Qwen2-VL-2B-Instruct-Q8_0.gguf --banc-vision /tmp/porte-vision/tour.bin
  ```

### 🤖 Assistant

⏵ Vérification complémentaire des portes état, sessions et document

- **bash** `{"command": "for g in porte-etat porte-sessions porte-document; do echo \"=== $g ===\"; timeout 120 bash tools/$g.sh 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"; done", "description": "Run quick state, sessions and document gates", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== porte-etat ===
  état · dernier fait 8aa382a3e · dernier état 519d48f6e
  ✅ aucun fait commité après le dernier état
  ✅ autotest : 6 cas, dont 3 refus attendus et 3 passes
✅ porte état verte : aucun fait commité après le dernier état
EXIT:0
=== porte-sessions ===
autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
EXIT:0
=== porte-document ===

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
EXIT:0
  ```

- **bash** `{"command": "python3 tools/verifier_chaine_etat.py 2>&1 | tail -15; echo \"EXIT:${PIPESTATUS[0]}\"; echo '---'; python3 tools/verifie_exemples.py 2>&1 | tail -15; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run state chain and examples validators", "workdir": "/home/stephane/Data13TB/stephane/G … [15 caractères tronqués]`

  ```
usage: verifier_chaine_etat.py [-h] --etats ETATS --ids IDS --modele MODELE
                               --ppl-attendue PPL_ATTENDUE
                               [--tolerance TOLERANCE]
verifier_chaine_etat.py: error: the following arguments are required: --etats, --ids, --modele, --ppl-attendue
EXIT:2
---
  ✅ demarrage §3.2 analyser — 10 ligne(s)
  ✅ demarrage §3.3 evaluer — 13 ligne(s)
  ✅ demarrage §3.4 JSON — 22 lignes
  ✅ demarrage §3.4 octets — 5899 octets
  ✅ demarrage §3.4 consommateur — 2 ligne(s)
  ✅ demarrage §3.5 profils — 9 ligne(s)
  ✅ note dev analyser — rôle=agent
  ✅ note dev cible — → chat
  ✅ note dev f1 — F1 79.02 %
  ✅ note dev attachement — ATTACHEMENT exact 99.58 %
  ✅ invariants candidats objets — 18 candidats objets, 0 span faux
  ✅ invariants rôles normalisés — 4 rôle(s), tous dans les 8 du vocabulaire
  ✅ invariants durée — absente sans --duree, numérique avec

27/27 cas conformes — ✅ aucun écart
EXIT:0
  ```

### 🤖 Assistant

⏵ Attente de la porte vision (dernière vérification en cours)

- **job_output** `{"job_id": "bash-1812", "wait": true, "timeout_ms": 240000}`

  ```
totale 0,94) — c'est pourquoi la vérification se fait EN ISOLATION (étape 5).
  ⚠️ 5. déchargement des poids ou noyau réparé absent : les couches isolées ne sont pas
     vérifiées ici (DRAVE_VISION_POIDS=all et le noyau sommé, voir la fiche)
  ✅ 6. le PROJECTEUR reproduit la référence (écart 0.7139 % = la quantification)
  ✅ porte tenue (refus dit · embedding NON comparé · formes · couches isolées NON vérifiées · projecteur juste)
EXIT:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Vérification terminée : état, vision et roadmap confrontés

**Verdict.** Le fond est cohérent avec la vision : le moteur tient ses cinq propriétés, les programmes sont mesurés avec leurs négatifs nommés, et les validateurs passent. En revanche, la documentation de pilotage a dérivé depuis les commits du 18/12 (I13/vague 10, backlog, JTAG, comptage des portes) : rien de bloquant pour la vision, mais plusieurs chiffres de `en-cours`/`roadmap` sont faux ou en retard.

## Ce qui est vérifié vert

- Arbre propre, branche `s/v7` synchronisée avec `origin/s/v7` (`ce89e8c64`).
- Validateurs verts : `verifie_etat_a_jour`, `verifie_en_cours` (1 851 mots), `verifie_journal`, `revue_documentation`, `taille_documents` (T0 3 976/4 000), `verifier_schemas`, `verifie_backlog`, `porte-tableaux` (2 434 fichiers, 6 663 liens), `porte-etat`, `porte-sessions`, `porte-document`, `verifie_exemples` (27/27).
- Compteurs confirmés : **1 143 fiches / 1 620 JSON / 158 docs / 113 portes / 8 chapitres**.
- Portes lancées à la demande : `porte-interlingua` **128 tests verts** (43,8 s) ; `porte-vision` verte, avec ce qu'elle dit ne pas vérifier (embedding non comparé, couches isolées non vérifiées, projecteur juste à 0,7139 %).
- Dernière passe complète : **112 portes, 109 vertes, 3 rouges** — `indice` et `melange` tolérées, `sessions` rouge de circonstance corrigée puis rejouée verte. La **113ᵉ porte** (`porte-interlingua`, ajoutée après) est verte isolément mais n'a pas encore été incluse dans une passe complète.

## État vs vision

| critère de la vision | état réel |
|---|---|
| Un bloc neuf se branche sans modifier le bus | **Tenu** : I01–I13 (formats, actions, interactions, socle Panini-FS, adaptateurs), blocs classiques R4.1–R4.3, preuve N6.6f Python+Rust 42/42 |
| Bloc classique + neuronal coopèrent, l'A/B départage | **Tenu, avec négatifs écrits** : I09/I13 A/B négatifs, R0.4/R0.5 négatifs, pipeline R0.6 extractif par défaut, B13 hybride |
| Substitution mesurée sur la même trace et les mêmes portes | **Tenu** : I05 substitution 18/18, N1/N2/N3, parité DRVM↔GGUF, listes/`dp4a` |
| Rejeu identique + diff qui dit où ça diverge | **Tenu** : rejeu exact 0,00e0, trace v3, diff par couche, rejeu de preuve 42/42 |
| Le coût suit l'activité, pas seulement la taille | **Partiel** : A6.2 flux 16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, 1,097 Go/jeton experts en RAM ; routage appris 18/12 **÷2 vs top-2** (÷8 vs dense), PPL 32,30 vs 35,99, mais **porte ÷10 non atteinte** et **30B non relancé** |

- **Moteur (A)** : mature, A1–A8 mesurés ; restent A3.4 (Colab), A5.4 (ring matériel : PHY émet, horloges vivantes, mais **carrier 0**, NIC ne verrouille pas, 3/4 JTAG, DAC/CDR manquants), A6.2 et la décision de défaut A8.3e.
- **Intelligence (B)** : étage 1 mesuré (398 langues 0,9687, codec 100 % des surfaces) mais qualité de traduction bloquée par B1.5 (corpus) et B10.3 (décodeur sous le plancher chrF) ; étage 2 B13 à 183/183 portes internes mais **gold de pensée T15 absent**, T132/T133 2/5. L'ordre strict est respecté dans les affirmations : la restitution R3 n'est pas revendiquée.
- **Natif (N)** : la thèse « la structure bat la taille » est étayée, mais aucun modèle natif ne passe encore ses critères : N1 neural naturel 10× **13/61 (21,31 %), F1 0,474** vs seuil 50 %/F1 0,5 ; porte propre N2 **2,6835** vs < 2,5 (manque 0,1835) ; palier 1 v4 non validé ; N5 gelé ; N1 classique reste défaut. N6.6f preuve faite, v14 seulement audité, N6.7 OCR FR 0,477.
- **Lecteur (R)** : R0.1–R0.3 mesurés, R0.4/R0.5 clos négatifs, R4.1–R4.3 mesurés, R4.4 simulé mais **vérité humaine des 10 scans réels manquante** ; R2/R3 attendent N5/N4 ; J4 41 désaccords et Panini 26 signatures/21 langues sont des décisions humaines.
- **Interactions (I)** : I01–I12 clos/mesurés, I13 mesuré (6 chantiers, vagues 1–10, gold non humain 1 014 items, **713 tests** au total, porte **128 tests**) ; limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust.
- **Données / autres** : 3/3 traductions DE intégrées dans Panini (Panini non committé, diff à valider par son propriétaire), Dracula FR bloquée, Les Misérables et Vingt mille lieues à faire ; session Coût en pause faute de machine Windows.

## Écarts documentaires relevés

1. **Backlog périmé** : `en-cours` annonce 49 fiches / 65 arêtes / 5 à la frontière ; `verifie_backlog.py` donne **50 fiches / 68 arêtes / frontière 3 (A6.2, N2, N4)**. Même retard dans `backlog/index.md` (49 fiches), `backlog/dependances.md` (relevé du 16/12), `roadmap.md` (65 arêtes), `docs/schemas/backlog-dependances.svg` (49 fiches) et `chantiers-decision.svg` (frontière 5 avec I09/I12).
2. **I13 / vague 10 en retard** : `roadmap.md` et `programme-i.md` disent encore « vagues 1–9, 701 tests, porte 124 » ; la fiche I13 s'arrête à la vague 9 ; l'état réel est **vagues 1–10, 713 tests, porte 128**. Surtout, `en-cours.md` § « Ce qui est en cours » dit « 12 mesurées » et **n'expose pas I13/Interlingua** ; la ligne I du tableau dit encore « ligne ouverte I09, I12 » et « 13/13 portes I » ; la roadmap n'a pas de ligne I5/I13 dans le tableau principal I0–I4.
3. **JTAG contradictoire** : `roadmap.md` (ligne A5.4) dit **4/4 cartes en JTAG** (état du 10/12) alors que le dernier rapport (14/12, `rapport-usb-4-liens.md`) et `en-cours` disent **3/4** (`1-3.2` ne s'énumère pas).
4. **Comptage des portes** : l'invariant est à **113**, mais la dernière passe complète documentée est à **112** ; il manque une passe incluant `porte-interlingua` et une mise à jour de `references-non-regression.md`.
5. **« L'ordre du jour (25/11) »** dans la roadmap contredit plusieurs lignes actualisées : D « intégrer les 3 candidats DE » alors qu'ils sont intégrés, N2 « N6.6f 16/16, 11 cas » alors que c'est 42/42 et 12 cas, etc.
6. **`manques.md`** date du 27/10 et cite encore 49 portes / 2 rouges structurelles et des manques M8/M9 déjà résolus ; s'il reste référencé comme registre « ce qui manque », il est très en retard.
7. **Publication** : `en-cours` demandait de « vérifier `origin` » ; c'est fait, la branche est à jour.

Aucun fichier n'a été modifié. Je peux enchaîner sur une passe de correction documentaire ciblée (compteurs, I13, JTAG, schémas, ordre du jour, passe complète des 113 portes) si tu veux que je l'applique.


## Tour 2

### 👤 Utilisateur

met à jour les documents. n'hésites pas à simplifier et découper afin que ces documents soient facilement intégrables au contexte avec un maximum d'efficacité. Asure-toi que tout est cohérent et à jour, puis enchaine avec des tâches en subagent (contextes légers) jusqu'à 17h en autonomie totale

### 🤖 Assistant

⏵ Création du goal et chargement des règles de contexte et de clôture

- **create_goal** `{"objective": "Mettre à jour et simplifier/découper la documentation de pilotage de Drave pour qu'elle soit cohérente avec l'état mesuré (backlog, I13/vague 10, JTAG, portes, ordre du jour, schémas, manques), exécuter une passe de vérification complète, puis poursuivre en autonomie totale jusqu'à 17 … [158 caractères tronqués]`

> **Objectif** (create) : Mettre à jour et simplifier/découper la documentation de pilotage de Drave pour qu'elle soit cohérente avec l'état mesuré (backlog, I13/vague 10, JTAG, portes, ordre du jour, schémas, manques), exécuter une passe de vérification complète, puis poursuivre en autonomie totale jusqu'à 17h des tâches mesurées de la file « jamais en attente » via des sous-agents à contexte léger, avec fiches, journal, état et commits.


  ```
{"goal":{"id":"goal-cda1d1b7-1594-4e80-9a50-ef74b4e9d37c","revision":1,"objective":"Mettre à jour et simplifier/découper la documentation de pilotage de Drave pour qu'elle soit cohérente avec l'état mesuré (backlog, I13/vague 10, JTAG, portes, ordre du jour, schémas, manques), exécuter une passe de vérification complète, puis poursuivre en autonomie totale jusqu'à 17h des tâches mesurées de la file « jamais en attente » via des sous-agents à contexte léger, avec fiches, journal, état et commits.","phase":"active","roundsStarted":0,"maxGoalRounds":1000},"activation":"armed"}
  ```

- **bash** `{"command": "date; python3 tools/sessions.py --status 2>&1 | head -40", "description": "Check current time and session status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 10:58:23 EST
sessions · plans de mandat
    0733c5bb-f90b-4f58 · terminé  · 61956 min · N2 (200 000 pas sur le mélange, PPL domaine/littérature/anglais/wikitext2, courbe de longueur), R1.1/R1.2 mesurés depuis N2
      → **surveiller les runs relancés à 09 h 30** — `kd2` (gpu0, chargement du corpus) et `rope2048` (gpu1, en cours) ; puis mesurer et committer ; ensuite la **porte propre (0,29)**.
    0b0a6a0d-05f5-4308 · terminé  · 67823 min · N2.h — corpus propre, porte honnête, généralité, verrou de longueur
      → close — N2.i (3,13 / 12,93 / 33,83) et Pensée v0 (6/6 portes) sont committés.
    0b69f616-5c75-4c34 · terminé  · 69897 min · R0.4, R0.5, R13, R4.1–R4.3, en-cours, roadmap, backlog
      → clôture reprise par la session `22e518ee` — commit, archives, état.
    1e7ef596-93e6-45f1 · terminé  · 62463 min · docs/pilotage/` (en-cours, roadmap, chantiers, plan-travail, références), journal/` (hors `sessions/<id>/`), reports/README.md, reports/INDEX.md, tools/sessions.py, tools/ressources.py, tools/index_reports.py, tools/surveille_sessions.py, l'index git.
      → aucune — session close ; la passe du 04/11 est livrée et les runs N2 sont portés par `0733c5bb` et
… [4623 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/rangement.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md</path>
<type>file</type>
<content>
1: # Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas
2: 
3: > **Principe.** Le contexte est un **budget**, pas un espace gratuit : charger le **minimum** qui permet la
4: > tâche, jamais « pour être complet » — un document inutile à la décision est du bruit, et le bruit coûte plus
5: > cher que le manque.
6: >
7: > **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche ; tout le reste **à la
8: > demande**, par section, jamais en entier.
9: 
10: ## Les trois niveaux
11: 
12: | niveau | ce qu'on charge | budget | exemples |
13: |---|---|---:|---|
14: | **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
15: | **T1 — à la demande** | un concept, une section, un verdict, une fiche de glossaire | **budget par document** (dans `tools/taille_documents.py`) | `docs/theorie/vision.md` · `
… [5363 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md</path>
<type>file</type>
<content>
1: # Continuité — cycles longs, sous-agents, état unique
2: 
3: > **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md) : **qui écrit l'état,
4: > quand et comment on reprend**.
5: >
6: > **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
7: > porte sa **prochaine action** et que la roadmap est à jour — jamais « le temps est écoulé ».
8: 
9: ## 1. Les cycles DSH
10: 
11: | réglage | valeur | pourquoi |
12: |---|---|---|
13: | `max_goal_rounds` | **1 000** (ou max harnais) | **filet**, pas objectif |
14: | goal | **un par programme** (N, B, docs) | recréer casse continuité/historique |
15: | reprise | `update_goal resume` | on reprend le **même** goal |
16: 
17: - **Un cycle = un sous-chantier**, pas un round.
18: - **Cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ; l'agent lance, vérifie,
19:   note ([`plans-tarif`](../pilotage/plans-tarif.md) § 3).
20: - **Pas d'arrêt sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), 
… [5776 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/rangement.md</path>
<type>file</type>
<content>
1: # Le rangement, et la revue de documentation
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). La règle la plus souvent violée du dépôt : à lire
4: > **avant de classer un fichier** ou de clore un sous-chantier.
5: 
6: ## Les quatre dossiers (règle stricte)
7: 
8: | dossier | ce qu'il contient | ce qu'il ne contient **jamais** |
9: |---|---|---|
10: | **`docs/`** | quatre familles : **méthode**, **pilotage**, **théorie**, **implantation** — ce qui reste vrai quand les chiffres changent | des **résultats** de mesure, des tableaux de chiffres, des comptes rendus de round |
11: | **`reports/`** | les **résultats mesurés** : fiches, séries de mesures, tableaux, erratums, récits de round, JSON de résultats | la documentation de référence |
12: | **`journal/`** | le **récit daté** : ce qui a été fait, quand, et ce qu'on en a appris | les chiffres seuls (ils vont dans `reports/`) |
13: | **`data/`** | les corpus et leur généalogie (`data/udhr/`, `data/corpus_*.txt`, `data/eurlex/`) | du code |
14: 
15: Dans `docs/`, les quatre familles sont **séparé
… [4435 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des outils de session, portes et budgets de documents

- **bash** `{"command": "env | grep -E '^DSH'_ || true; env | grep -i session | head -20; echo '---'; python3 tools/sessions.py --help 2>&1 | head -40; echo '---'; sed -n '1,120p' journal/sessions/_modele/plan.md", "description": "Inspect DSH env and session plan model", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
DSH_PROFILE=dsh-tui
DSH_PROFILE_DIR=/home/stephane/.dsh/profiles/dsh-tui
DSH_SHELL=1
DSH_SESSION_ID=40e0ebff-e131-4bc9-8561-8c483e28d8b8
DSH_HOME=/home/stephane/.dsh
SESSION_MANAGER=local/Hauru:@/tmp/.ICE-unix/176329,unix/Hauru:/tmp/.ICE-unix/176329
XDG_SESSION_PATH=/org/freedesktop/DisplayManager/Session1
SHELL_SESSION_ID=0b335ad9c8e14ac7b18e82bf9b9391fc
DESKTOP_SESSION=plasma6
XDG_SESSION_DESKTOP=KDE
XDG_SESSION_TYPE=x11
DSH_SESSION_ID=40e0ebff-e131-4bc9-8561-8c483e28d8b8
MEMORY_PRESSURE_WATCH=/sys/fs/cgroup/user.slice/user-1000.slice/user@1000.service/session.slice/plasma-ksmserver.service/memory.pressure
KONSOLE_DBUS_SESSION=/Sessions/1
XSESSION_IS_UP=yes
KDE_SESSION_UID=1000
XDG_SESSION_CLASS=user
KDE_SESSION_VERSION=6
XDG_SESSION_ID=4
KDE_FULL_SESSION=true
DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus
---
usage: sessions.py [-h] [--racine RACINE] [--status] [--check] [--strict]
                   [--modele] [--autotest] [--depuis-en-cours]

sessions.py — plans de session : qui fait quoi, avant d'écrire `en-cours`.
Chaque session active expose son mandat dans `journal/sessions/<id>/plan.md` :
périmètre, fichiers réservés, heartbeat, prochaine action, état. Les autres
s
… [1709 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,160p' tools/toutes-les-portes.sh; echo '---'; sed -n '1,140p' docs/methode/portes.md", "description": "Read gate runner and gate method", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
#   5. il sort en 1 s'il y a la moindre rouge, en
… [7929 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,220p' tools/verifie_en_cours.py; echo '---'; sed -n '1,120p' tools/taille_documents.py", "description": "Read state validator and document budget tool", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""verifie_en_cours.py — l'état doit rester court, structuré, reprenable et multi-session.

Le fichier `docs/pilotage/en-cours.md` est la seule source de l'état. Ce contrôle vérifie :
  1. un budget de **2 000 mots** ;
  2. les **sept sections** du template ;
  3. « Sessions en cours » : une sous-section `### Session ...` par session active, avec
     **Id**, **Rôle**, **Plan**, **Ambition**, **Stratégie**, **Objectif final**,
     **Ce qu'elle fait**, **Ce que font les autres**, **Prochaine action**, **Bloquants** et
     **Journal** ;
  4. **10 puces au plus** dans « Ce qui est en cours », sans doublon et sans puce de plus de 80 mots ;
  5. « Les chantiers et leurs bloquants » : une ligne **A**, **B**, **N**, **R** avec un bloquant
     **non vide** (le mot « aucun » est une information, une cellule vide est un oubli) ;
  6. **5 questions ouvertes au plus**, chacune avec ce qui la débloque (`→`) ;
  7. une **prochaine action nommée** dans « Ce qui reste » (A/B/C/N/R) ;
  8. aucune ligne de journal A7.x dans l'état (les mesures vont dans `reports/`).

Usage : python3 tools/verifie_en_cours.py   (code 0 = l'état est reprenable)
"""
from __future__ import anno
… [9802 caractères tronqués]
  ```

- **bash** `{"command": "ls docs/pilotage/; echo '---'; wc -w docs/pilotage/*.md docs/pilotage/backlog/index.md docs/pilotage/backlog/dependances.md docs/README.md docs/pilotage/README.md | sort -n | tail -30", "description": "List pilotage docs and word counts", "workdir": "/home/stephane/Data13TB/stephane/Git … [13 caractères tronqués]`

  ```
backlog
chantiers.md
en-cours.md
interlingua-6-chantiers.md
manques.md
natif-plan.md
plan-interactions.md
plans-tarif.md
plan-travail.md
programme-i.md
programme-r.md
README.md
references-non-regression.md
roadmap.md
semaine-2.md
semaine-autonome.md
utilisation.md
---
   663 docs/pilotage/README.md
   663 docs/pilotage/README.md
   956 docs/README.md
  1133 docs/pilotage/interlingua-6-chantiers.md
  1350 docs/pilotage/references-non-regression.md
  1418 docs/pilotage/plans-tarif.md
  1478 docs/pilotage/programme-i.md
  1717 docs/pilotage/backlog/index.md
  1851 docs/pilotage/en-cours.md
  1932 docs/pilotage/manques.md
  2500 docs/pilotage/utilisation.md
  2539 docs/pilotage/semaine-2.md
  2872 docs/pilotage/natif-plan.md
  3269 docs/pilotage/backlog/dependances.md
  3483 docs/pilotage/programme-r.md
  3509 docs/pilotage/plan-interactions.md
  3635 docs/pilotage/semaine-autonome.md
  4372 docs/pilotage/chantiers.md
  5418 docs/pilotage/plan-travail.md
  8348 docs/pilotage/roadmap.md
 53106 total
  ```

- **bash** `{"command": "grep -n \"DATE_DOCS\\|BUDGET\\|T1\\|T0\\|docs/pilotage\" tools/taille_documents.py | head -80; echo '---'; grep -n \"orph\\|navigation\\|docs/pilotage\" tools/revue_documentation.py | head -40", "description": "Inspect budget and navigation checks", "workdir": "/home/stephane/Data13TB/s … [24 caractères tronqués]`

  ```
5:  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
26:BUDGETS: list[tuple[str, str, int]] = [
27:    ("T0", "AGENTS.md", 1200),
28:    ("T0", "docs/pilotage/en-cours.md", 2000),
29:    ("T1", "docs/methode/organisation-du-depot.md", 1800),
30:    ("T1", "docs/methode/modularisation.md", 1600),
31:    ("T1", "docs/methode/relations-humaines.md", 1400),
32:    ("T0", "docs/methode/*.md", 1200),
33:    ("T1", "docs/README.md", 1000),
34:    ("T1", "docs/theorie/carte.md", 1100),
35:    ("T1", "docs/theorie/synthese/index.md", 2000),
36:    ("T1", "docs/theorie/synthese/0*.md", 2000),
37:    ("T1", "docs/pilotage/roadmap.md", 9000),
38:    ("T1", "docs/theorie/glossaire.md", 1500),
39:    ("T1", "docs/theorie/glossaire/0*.md", 5000),
40:    ("T1", "docs/theorie/glossaire/1*.md", 5000),
41:    ("T1", "docs/theorie/glossaire/README.md", 2000),
42:    ("T1", "docs/schemas/README.md", 1500),
44:    ("T1", "reports/README.md", 2800),
45:    ("T1", "README.md", 3500),
46:    ("T1", "REPRISE.md", 2000),
47:    ("T1", "docs/pilotage/utilisation.md", 2500),
48:    ("T1", "docs/pilotage/references-non-regression.md", 2500),
49:    ("T1", "docs/implanta
… [2047 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des pages existantes à réutiliser ou simplifier

- **bash** `{"command": "sed -n '1,200p' docs/pilotage/README.md; echo '---DOCS README---'; sed -n '1,200p' docs/README.md", "description": "Read docs and pilotage navigation READMEs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Le dossier pilotage — carte et ordre de lecture

> **Ce que ce dossier est.** Le **pilotage** du projet : l'état courant, l'ordre des chantiers,
> le plan de travail multi-sessions, les relations entre chantiers, les contrats du backlog, les
> manques et les références de non-régression. **Ce n'est pas** la documentation de conception
> (celle-ci est dans `docs/theorie/`, `docs/implantation/`, `docs/methode/`) ni les résultats
> (`reports/`) ni le récit (`journal/`).
>
> **Machine** : une seule ; plusieurs sessions travaillent en parallèle sur le même arbre de
> travail. Les territoires et la surveillance sont dans [`plan-travail.md`](plan-travail.md) ; le
> registre des ressources machine (GPU, CPU, RAM, IO) et son protocole sont au **§ 10** du même
> plan, outillé par `tools/ressources.py`.

## L'ordre de lecture

| ordre | document | ce qu'il répond | quand le lire |
|---|---|---|---|
| 1 | [`en-cours.md`](en-cours.md) | que se passe-t-il **maintenant** ? | au début de chaque session |
| 2 | [`roadmap.md`](roadmap.md) | dans quel **ordre** et avec quel état ? | pour choisir la tâche |
| 3 | [`programme-r.md`](programme-r.md) · [`programme-i.md`](programme-i.md) · [`plan-intera
… [14125 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,140p' docs/pilotage/programme-r.md; echo '---'; grep -n \"^#\\|^##\\|^###\" docs/pilotage/programme-r.md | head -50", "description": "Inspect programme R chart structure", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Le programme R — le lecteur, de la surface à la réponse

> **Charte de programme.** Ce document dit ce qu'est **R**, pourquoi il existe, ses six phases, ses
> lois, ce qui tient et ce qui ne tient pas, ses dépendances et sa prochaine action. **État au
> 2026-11-01.** Les chiffres sont dans les fiches [`reports/`](../../reports/) ; l'ordre et les
> états dans [`roadmap.md`](roadmap.md) ; la théorie de la lecture dans
> [`lecture-rapide.md`](../theorie/lecture-rapide.md). Cette page ne remplace ni les unes ni les
> autres : elle dit **ce qu'on peut affirmer** et **ce qui manque**.
>
> **Ce que R n'est pas.** Ni la ligne **N** (le natif), ni la ligne **B** (le sens), ni **A** (le
> moteur). R n'est pas un modèle ni un benchmark : c'est le **lecteur** — la cible mesurable qui
> donne un sens aux trois autres. Un modèle qui a une bonne perplexité mais qui ne sait pas
> répondre à une question sur un document n'a pas encore de lecteur.

## 1. Qu'est-ce que le programme R ?

Drave a quatre lignes de travail : **A** (le moteur : bus, blocs, DRVM), **B** (l'intelligence :
sémantique, codec, jeux), **N** (le natif : `drave-n0`, la RSN, la pensée) et **R** (le lecteur).
Les trois premières 
… [8843 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' docs/theorie/deux-entropies.md; echo '---'; grep -rn \"manques.md\" docs/ reports/ tools/ | head -30; echo '---'; grep -rn \"roadmap.md#\" docs/ reports/ tools/ | head -30", "description": "Check two-entropy doc and links to roadmap/manques", "workdir": "/home/stephane/Da … [32 caractères tronqués]`

  ```
# Les deux entropies — pourquoi l'ordre des neurones n'a jamais été appris

> **En une ligne** : dans un modèle entraîné, l'entropie mesurée sur les **axes** (le support, les blocs, les
> adresses, les listes) est un **artefact** — de la symétrie de permutation, de l'initialisation, et de la base choisie
> par l'encodeur. L'entropie **sans coordonnées** (le spectre, le rang) est, elle, une **propriété de la fonction**,
> forcée par la donnée. Drave doit donc cesser de *chercher* la première, l'**imposer** quand elle en a besoin, et
> s'appuyer sur la seconde.

Ce document est la **théorie** : les chiffres qui la portent vivent dans les fiches, liées au § 9.

## 1. La question

Sept mesures indépendantes ont trouvé la même chose sur un modèle entraîné : support quasi i.i.d., lignes gaussiennes,
aucune localité d'ordre, modularité faible, pas de groupes partagés, adresses presque équiprobables, ordonnancement
sans gain. Faut-il en conclure que la donnée est ainsi — ou que le **mode d'apprentissage** ne peut pas produire autre
chose ?

La réponse est : **les deux, mais pas sur le même objet**, et c'est la distinction qui commande la stratégie.

## 2. La symétrie de permutation : l'ord
… [12568 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,200p' tools/carte_decisions.py; echo '---'; sed -n '360,430p' tools/verifie_backlog.py; echo '---'; grep -n \"svg\\|SVG\" tools/verifie_backlog.py | head -30", "description": "Inspect SVG generators for decision and backlog diagrams", "workdir": "/home/stephane/Data13TB/stepha … [19 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""carte_decisions.py — la carte de décision des chantiers (SVG).

POURQUOI CETTE CARTE EXISTE. Trois vues ont échoué à aider la décision rapide : le WBS d'états
(il ne montre ni les dépendances ni les sources de blocage, et il dérive), le Gantt (il étale le
travail en jours alors qu'on décide par périodes courtes), et le graphe d'items (37 nœuds, juste
pour la lecture d'ensemble mais dense). Ce qui manque est une vue **par chantier**, où la
position verticale n'est pas le temps mais la **profondeur de dépendance** : en haut, ce qui
peut démarrer maintenant ; en dessous, ce que ça débloque ; en rouge, ce qu'une ressource
externe bloque, avec la ressource nommée.

La carte se lit donc de haut en bas comme un ordre de travail, jamais comme un calendrier.

Usage :
  python3 tools/carte_decisions.py --svg docs/schemas/chantiers-decision.svg
"""
from __future__ import annotations

import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verifie_backlog as vb  # noqa: E402

RACINE = pathlib.Path(__file__).resolve().parent.parent
LARGEUR, HAUTEUR = 1560, 760
COULOIRS = (("A", "le moteur"), ("B", "l'intelligen
… [13270 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,190p' tools/revue_documentation.py; echo '---'; sed -n '250,330p' tools/revue_documentation.py", "description": "Read documentation review navigation checks", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def docs_vivants():
    return [p for p in (RACINE / "docs").rglob("*.md")
            if "archive" not in p.parts and p.name != "README.md" and not est_carte(p)]


def docs_tous():
    return list((RACINE / "docs").rglob("*.md"))


def rapports():
    return list((RACINE / "reports").glob("*.md"))


def sources_nav():
    """Les fichiers vivants dont les liens comptent pour la navigation (orphelins)."""
    return (docs_vivants() + rapports()
            + [RACINE / "docs/README.md", RACINE / "README.md",
               RACINE / "REPRISE.md", RACINE / "AGENTS.md"])


def sources_propres():
    """Les documents vivants dont on vérifie les libellés et les chemins en code inline."""
    return (docs_vivants()
            + [RACINE / "README.md", RACINE / "REPRISE.md", RACINE / "AGENTS.md"])


def sources_liens():
    """Les fichiers dont les liens doivent résoudre (docs, fiches courantes, racine)."""
    return (docs_tous()
            + [RACINE / "reports/07-mesures-couche-commune.md",
               RACINE / "reports/fiche-nuit-17-10.md",
               RACINE / "README.md", RACINE / "REPRISE.md", RACINE / "AGENTS.md"])


def compte_portes() -> int:
    return len(list((RACINE / "t
… [6259 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des tâches non bloquées prêtes pour les vagues de sous-agents

- **bash** `{"command": "python3 tools/verifie_backlog.py --tables 2>&1 | sed -n '1,220p'", "description": "List backlog graph tables and frontier items", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
### A — le moteur

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **A2.6** | mesurée | A2 (acquis) | — | — | [A2.6-ordonnanceur.md](A2.6-ordonnanceur.md) |
| **A3.2** | mesurée | A3 (acquis) | — | A3.3 | [A3.2-granularite.md](A3.2-granularite.md) |
| **A3.3** | mesurée | A3.2 (dure) | — | — | [A3.3-seuil.md](A3.3-seuil.md) |
| **A3.4** | bloquée | A3 (acquis) | bloqué : le compte et le runtime Colab | — | [A3.4-colab.md](A3.4-colab.md) |
| **A5.4** | bloquée | A5 (acquis) | bloqué : le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel | — | [A5.4-fpga.md](A5.4-fpga.md) |
| **A6.2** | partiel | — | — | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
| **A8.0** | mesurée | A8 (acquis) | — | A8.3 | [A8.0-portes-ppl.md](A8.0-portes-ppl.md) |
| **A8.3** | mesurée | A8.0 (dure) | — | — | [A8.3-defaut.md](A8.3-defaut.md) |

### B — l'intelligence

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **B1.5** | bloquée | B1 (acquis) | bloqué : aucun corpus parallèle humain d'articles | — | [B1.5-prose-scientifique.md](B1.5-prose-scientifique.md) |
| **B10.2bis**
… [5348 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,200p' docs/pilotage/backlog/index.md", "description": "Read backlog index and statuses", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Le backlog des fonctionnalités — index

> **Ce que ce dossier est.** Une **fiche par fonctionnalité** à documenter et à implémenter : le programme
> **R (le lecteur)**, les lignes ouvertes des programmes A, B et N, et le **programme I** (formats, actions,
> interactions, socle sémantique). Une fiche n'est **pas** un résultat :
> elle porte le besoin, le contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse. Le
> résultat, quand il existe, vit dans `reports/`.
>
> **La roadmap** est [`../roadmap.md`](../roadmap.md) ; l'**analyse** qui a ouvert le programme R est
> [`../../theorie/lecture-rapide.md`](../../theorie/lecture-rapide.md) ; l'**état courant** est
> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **49 fiches** : 20 pour R, 17 pour les lignes
> ouvertes A/B/N, 12 pour le **programme I** ; le **graphe** des dépendances est dans [`dependances.md`](dependances.md).

## Comment utiliser une fiche

1. **Lire le besoin et le contrat** — c'est ce qui dit si la fonctionnalité est prête à être codée.
2. **Vérifier la porte et les contrôles négatifs** — sans eux, la fonctionnalité n'est pas mesurable.
3. **É
… [9598 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '120,210p' tools/taille_documents.py; echo '---'; sed -n '190,255p' tools/revue_documentation.py", "description": "Read remaining budget and review checks", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
violations.append(f"{rel} : pas de titre (#) en tête")
                if "> " not in tete:
                    violations.append(f"{rel} : pas de résumé (blockquote) dans les 20 premières lignes")
            if rel in DATE_DOCS:
                if "Résumé" not in tete:
                    violations.append(f"{rel} : document daté sans « Résumé » en tête")
                if "ne pas charger" not in tete.lower() and "ne jamais charger" not in tete.lower():
                    violations.append(f"{rel} : document daté sans consigne « ne pas charger par défaut »")
            if budget and n > budget:
                violations.append(f"{rel} : {n} mots > budget {budget} ({cat})")

    # fiches de résultats trop longues : avertissement, pas échec
    longues = []
    for p in sorted((RACINE / "reports").glob("*.md")):
        if p.name in ("README.md", "INDEX.md") or p.name.startswith("historique-"):
            continue
        n = p.read_text(encoding="utf-8", errors="ignore").count("\n") + 1
        if n > 300:
            longues.append((n, p.name))
    if longues:
        longues.sort(reverse=True)
        avertissements.append(
            f"{len(longues)} fiche(s) > 300 lignes
… [4809 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"Document daté\" docs/pilotage/*.md | head -20; echo '---'; ls -lt work/ | head -20; echo '---'; ls -lt reports/ | head -15", "description": "Check dated docs, work area and latest reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
docs/pilotage/chantiers.md:10:> **Document daté — dernière vérification : 2026-11-02. Résumé —** la vue d'ensemble des chantiers au
docs/pilotage/manques.md:9:> **Document daté.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
docs/pilotage/plan-travail.md:9:> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
docs/pilotage/semaine-autonome.md:11:> **Document daté — dernière vérification : 2026-11-14. Résumé —** le plan et le bilan du chantier autonome
---
total 7104
drwxr-xr-x. 1 stephane stephane    2190 17 déc 15:51 portes
drwxr-xr-x. 1 stephane stephane    1866 17 déc 15:34 n1-neural
drwxr-xr-x. 1 stephane stephane     160 17 déc 13:43 n1-adapter
drwxr-xr-x. 1 stephane stephane     562 17 déc 11:40 banc-performance
drwxr-xr-x. 1 stephane stephane      72 17 déc 10:21 decisions-2026-12-17
drwxr-xr-x. 1 stephane stephane     304 17 déc 10:07 n2-plongement-probe
drwxr-xr-x. 1 stephane stephane      20 17 déc 10:01 n6-6f-preuve-rust
drwxr-xr-x. 1 stephane stephane     170 17 déc 09:51 palier1-v4
drwxr-xr-x. 1 stephane stephane      40 17 déc 09:45 n6-7-ocr-fr
drwxr-xr-x. 1 stephane stephane     510 17 déc
… [1865 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du plan de session et repérage des sections de la roadmap

- **bash** `{"command": "grep -n '^#\\|^##\\|^###' docs/pilotage/roadmap.md; echo '---'; grep -n '^#\\|^##\\|^###' docs/pilotage/programme-i.md; echo '---'; grep -n '^#\\|^##\\|^###' docs/pilotage/backlog/I13-interlingua-semantique.md; echo '---'; grep -n '^#\\|^##' docs/pilotage/backlog/dependances.md", "descr … [124 caractères tronqués]`

  ```
1:# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, cinq programmes et trois lignes
14:## Comment lire cette roadmap
27:### Lire les identifiants (nouveau lecteur)
47:## En un coup d'œil
68:## L'ordre du jour (25/11)
88:## Le Gantt indicatif
142:## Programme A — Le moteur (la drave, les flux)
163:## Programme B — L'intelligence (les deux étages)
192:## Programme N — Le natif (DRVM, `drave-n0`, distillation)
225:## Programme R — Le lecteur (la nouvelle cible)
237:### Les six phases
248:### R0 — le lecteur v0 (système, sans entraînement)
269:### R1 — la fenêtre native
283:### R2 — la mémoire
293:### R3 — la restitution
303:### R4 — les blocs structurels
315:### R5 — la lecture croisée et le multilingue
322:### Ce que R ne fait pas
339:## Programme I — Les interactions (formats, actions, socle sémantique)
365:## Ce que les deux entropies changent (22-23/11)
383:## La file « jamais en attente »
396:## Ce qui est bloqué, et par quoi
406:## Les questions ouvertes
417:## Le détail et l'histoire
---
1:# Le programme I — les interactions, les formats et les actions
18:## 1. Pourquoi le programme I
42:## 2. Ce qui existe, ce qui manque
58:## 3. Les phases
72:## 4
… [1095 caractères tronqués]
  ```

- **bash** `{"command": "mkdir -p journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8 && cat > journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md <<'EOF'\n# Plan de session — 40e0ebff-e131-4bc9-8561-8c483e28d8b8\n\n> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque  … [1045 caractères tronqués]`

  ```
⚠ plan actif non listé dans en-cours : 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ❌ /home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md : heartbeat illisible
  ```

### 🤖 Assistant

⏵ Vérification du format attendu pour le heartbeat de session

- **bash** `{"command": "sed -n '1,60p' journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md; echo '---'; grep -n \"heartbeat\\|Heartbeat\" tools/sessions.py | head -30", "description": "Inspect existing session plan format and parser", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Plan de session — travaux non-FPGA (N6.6f, puis la nuit N2/N4)

> **Mandat demandé par l'humain le 2026-12-14** : « avance sur les travaux ne nécessitant pas de FPGA ».
> On prend la file non bloquée hors matériel : **N6.6f** (le moteur DRVM exécute les blocs
> `identite`/`flou`), puis on prépare la nuit (N2/N4) sans toucher A5.4.

- **Session** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`
- **Rôle** : **N6.6f + nuit non-FPGA** — l'exécution des blocs RSN par le moteur, puis la file N non matérielle.
- **Périmètre** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.
- **Fichiers réservés** : les mêmes ; aucun autre écrivain.
- **Heartbeat** : 2026-12-17 16:44 EST
- **Prochaine action** : clôturée le 2026-12-18 — aucune ; limites et suite dans [`cloture.md`](cloture.md).
- **État** : terminé

- **Fait — N6.6f** (`4b6242b09`) : le moteur exécute les blocs `identite`/`flou` ; document RSN valide, identique au codec (`4cfe5c19…`), **11/11** contrôles, `RSN_BLOC`/`RSN_HASH` (co
… [7851 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '60,95p' tools/sessions.py", "description": "Read heartbeat parser", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
valeur = " ".join(x.strip() for x in m.group(2).splitlines()).strip()
        champs[_cle(m.group(1))] = _valeur(valeur)
    # tolérances : Role / Perimetre sans accent
    for alias, cible in (("role", "rôle"), ("perimetre", "périmètre"),
                         ("fichiers reserves", "fichiers réservés"),
                         ("prochaine", "prochaine action"), ("etat", "état")):
        if cible not in champs and alias in champs:
            champs[cible] = champs[alias]
    sid = champs.get("session") or chemin.parent.name
    per = [x.strip().strip("`") for x in re.split(r"[,;]", champs.get("périmètre", "")) if x.strip()]
    fic = [x.strip().strip("`") for x in re.split(r"[,;]", champs.get("fichiers réservés", "")) if x.strip()]
    hb = champs.get("heartbeat", "")
    heartbeat = None
    age = None
    try:
        brut = re.sub(r"\s*(HAE|EDT|EST|UTC[−-]?[0-9]+)\s*$", "", hb).strip()
        if "T" in brut:
            heartbeat = datetime.fromisoformat(brut)
        else:
            heartbeat = datetime.strptime(brut, "%Y-%m-%d %H:%M")
        age = (datetime.now() - heartbeat).total_seconds() / 60.0
    except Exception:
        pass
    return {"id": sid, "chemin": c
… [442 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction lisible des sections à déplacer dans les pages de programme

- **bash** `{"command": "sed -i 's/2026-12-18 10:58 HNE/2026-12-18 10:58 EST/' journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md\npython3 - <<'PY'\nimport pathlib, textwrap\nt = pathlib.Path('docs/pilotage/roadmap.md').read_text()\nlines = t.splitlines()\nfor a,b,name in [(46,68,'OVERVIEW'),(67,88,' … [471 caractères tronqués]`

  ```
===== OVERVIEW (47-68) =====
[47] ## En un coup d'œil
[48] 
[49] | chantier | ce qu'il couvre | état | prochaine action |
[50] |---|---|---|---|
[51] | **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien  ... <2719 chars>
[52] | **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5** bloquée (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; le **décodeur** est l ... <650 chars>
[53] | **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | **N6.1** corps deux identités (sac 8/8, ordre 8/8, inconnu WER ρ 1,0) ; **N2** fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre ... <1430 chars>
[54] | **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** (2,6256 à 1 000 o) ; **R4.1–R4.4** (4/5  ... <917 chars>
[55] 
… [30979 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"roadmap\" tools/revue_documentation.py tools/porte-*.sh tools/verifie_*.py | head -40", "description": "Find automated checks that depend on roadmap content", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/porte-n2.sh:31:#   · **seuil scientifique : PPL_val < 2,5** (la porte de la roadmap). Aujourd'hui **non atteint**
tools/verifie_backlog.py:6:deux fois diverge : au premier passage, `N5` désignait à la fois l'échelle (roadmap) et la
tools/verifie_backlog.py:51:# Les lignes mesurées ou closes de la roadmap. Une fiche peut en dépendre : elles ne
tools/verifie_backlog.py:52:# demandent aucun travail, elles sont le socle. (Relevé le 2026-10-29, roadmap § A/B/N.)
tools/verifie_backlog.py:60:# Les lignes ouvertes de la roadmap qui n'ont PAS de fiche. Elles sont des nœuds du graphe
tools/verifie_backlog.py:64:    "N5": ("Échelle 50–100 M", ["N2", "N4"], "roadmap § N, ligne N5"),
tools/verifie_backlog.py:122:            "ligne": c.get("Ligne de roadmap", ""),
tools/verifie_etat_a_jour.py:12:  --index  (hook pre-commit) : un commit qui prépare un fait (reports/, roadmap,
tools/verifie_etat_a_jour.py:32:FAITS = ("reports/", "docs/pilotage/roadmap.md", "docs/pilotage/backlog/")
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nlines=pathlib.Path('docs/pilotage/roadmap.md').read_text().splitlines()\nfor n in [51,52,53,54,55,56,57,58,73,78,80,206,402]:\n    print(f'\\n--- L{n} ---\\n{lines[n-1]}')\nPY", "description": "Print full long roadmap rows for reference", "workdir": "/h … [47 caractères tronqués]`

  ```
--- L51 ---
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/jeton** (11,4× le fichier) **en RAM** — le disque ne voit que le chargement ([A6.2](../../reports/rapport-flux-a6.2.md)) ; le **chronomètre par couche** (23/24 à ±2 %, MLP **84,6 %** ; MoE : **le cache d'abord**, puis le routage à 32 jetons, r 0,84), le **compteur d'octets** (1,097 Go/jeton, 0,773 au lot 4) la **coupe** (12+12 à +0,4 %), la **trace v3** (2,12 % pour +0,12 %) et le **lot 32** (×1,64 de temps, ÷4,4 de flux, −0,03 % de PPL) ([chrono](../../reports/rapport-chrono-couches.md) · [experts](../../reports/rapport-compteur-experts.md) · [coupe](../../rep
… [14633 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,180p' tools/verifie_etat_a_jour.py", "description": "Read state freshness hook rules", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
  python3 tools/verifie_eta
… [6062 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recensement des liens vers la roadmap à préserver lors du découpage

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\nroot=pathlib.Path('.')\nlinks={}\nfor p in list((root/'docs').rglob('*.md'))+[root/'AGENTS.md',root/'README.md',root/'REPRISE.md']:\n    if 'archive' in p.parts: continue\n    try: t=p.read_text()\n    except: continue\n    for m in re.finditer(r'\\] … [300 caractères tronqués]`

  ```
1 ../../journal/2026-10-27/decisions-roadmap.md <- docs/pilotage/roadmap.md
7 ../../pilotage/roadmap.md <- docs/theorie/synthese/01-le-cerveau-drave.md, docs/theorie/synthese/02-anatomie-interne.md, docs/theorie/synthese/03-les-modes-et-les-portes.md, docs/theorie/synthese/04-les-facultes-et-la-biologie.md
29 ../pilotage/roadmap.md <- docs/methode/modularisation.md, docs/methode/mission.md, docs/methode/mission.md, docs/methode/mission.md
2 ../pilotage/roadmap.md#le-gantt-indicatif <- docs/schemas/README.md, docs/methode/illustrations.md
5 ../roadmap.md <- docs/pilotage/backlog/index.md, docs/pilotage/backlog/index.md, docs/pilotage/backlog/index.md, docs/pilotage/backlog/dependances.md
8 ../roadmap.md#programme-a--le-moteur-la-drave-les-flux <- docs/pilotage/backlog/A3.4-colab.md, docs/pilotage/backlog/A6.2-moe-local.md, docs/pilotage/backlog/A3.2-granularite.md, docs/pilotage/backlog/A3.3-seuil.md
5 ../roadmap.md#programme-b--lintelligence-les-deux-étages <- docs/pilotage/backlog/B12.10-pipeline-m1-m4-m8.md, docs/pilotage/backlog/B10.3-raisonnement-z.md, docs/pilotage/backlog/B11.10-cartes-ambiguites.md, docs/pilotage/backlog/B1.5-prose-scientifique.md
5 ../roadmap.md#programme-n
… [1826 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du détail du graphe de dépendances et de la charte R

- **bash** `{"command": "sed -n '30,270p' docs/pilotage/backlog/dependances.md", "description": "Read dependency graph document content", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
## 2. Le graphe

**La vue de décision** est la [carte des chantiers](../../schemas/chantiers-decision.svg) :
cinq couloirs (A, B, N, R, I), la **profondeur de dépendance** comme axe vertical — pas une date —
la frontière encadrée en vert et les **sources de blocage** nommées en bas. Elle se régénère par
`python3 tools/carte_decisions.py --svg docs/schemas/chantiers-decision.svg`. Le graphe d'items
qui suit reste la vue de détail.

![Le graphe des dépendances du backlog : cinq chantiers, arêtes dures et plafonds](../../schemas/backlog-dependances.svg)

*Lecture de haut en bas ; trait plein = arête dure, pointillé = plafond, bord interrompu = bloquée
ou sans fiche. La marge de gauche est un rail : les arêtes longues y descendent pour ne traverser
aucune boîte.*

Quatre chiffres se lisent sur le graphe.

- **La profondeur est 5** : `R01 → R02 → R03 → R31 → R32 → R51`. C'est le chemin le plus long du
  backlog ; tout le reste est plus court.
- **La frontière fait 5 items** : `A6.2`, `I09`, `I12`, `N2`, `N4` — le « jamais en attente » n'est pas une file d'un seul élément.
- **Le chemin critique passe par le banc** (`R03`) : `R04`, `R05`, `R06`, `R31`, `R51` en dépendent.
  Le banc n'est
… [16341 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '140,360p' docs/pilotage/programme-r.md", "description": "Read remainder of programme R chart", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
choisit bien ses lecteurs. La suite n'est plus dans R0.

### 4.2 R1 — la fenêtre native : 🟡

R1 est la phase du **contexte** : R11 (état de section), R12 (curriculum), R13 (tokenisation).
R13 est **close** : à budget d'octets égal, le BPE perd partout — **+0,39 %** (512, deux graines),
**+3,92 à +4,09 %** (1024), **+4,22 % / +6,59 %** en anglais. Le natif reste en **octets** ; le
« gain de 11 % » du pilote était un artefact de budget, corrigé par la mesure.

La question R1 est : **1 000 octets sans refaire 130–256 ?** La hiérarchie de N2 a été écartée
(elle ne répond pas) ; R1.1 (état de section) et R1.2 (curriculum) sont les routes spécifiées.
R1 dépend de N1/N2 : sans un contexte natif qui tient, R1 ne peut pas se mesurer. C'est le
**verrou** du programme, avec l'encodeur (voir § 7).

### 4.3 R2 — la mémoire : ⛔

R2 doit garder un **gist**, des **entités**, des **faits**, un **store épisodique**, et savoir
**relire**. R21 (mémoire de travail et gist) et R22 (mémoire épisodique) sont spécifiées ; N5 est
**gelé** et le négatif de mémoire est acquis. R2 dépend de R1 et du verdict de N5 : sans un
contexte qui porte, il n'y a rien à mémoriser ; sans un gist, il n'y a rien à relire.

#
… [11488 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,180p' docs/theorie/deux-entropies.md; echo '---'; sed -n '1,120p' docs/pilotage/backlog/I13-interlingua-semantique.md; echo '---'; sed -n '76,140p' docs/pilotage/programme-i.md", "description": "Read two-entropies tail, I13 fiche and programme I tail", "workdir": "/home/steph … [38 caractères tronqués]`

  ```
## 7. Ce que chaque chantier peut en tirer

**A — le moteur (les flux, les formats, le placement).**
Le levier n'est ni l'ordre des poids ni la compaction : c'est le **choix de représentation** et la **géométrie réelle**.
À retenir : les hubs forment le seul préfixe dense légitime (un bloc partagé, lu par presque toutes les destinations) ;
le profil de colonnes est la seule structure alignée qui vaut d'être préservée, et il coûte un vecteur par matrice ;
les **plans de bits** donnent une précision progressive et emboîtée — un bouton qualité-coût par couche, pas par
événement (la géométrie est uniforme) ; l'ordonnancement ne paie que group-aware, et faiblement ; et le vrai levier
d'activité est la **parcimonie d'activation**, pas la troncature des listes. Placement : la partition par **lignes** est
gratuite (aucun all-reduce), la partition par colonnes en exige un.

**N — le natif (le modèle, la distillation, l'entraînement).**
C'est le programme qui hérite du plus gros changement : **la structure doit être imposée dès l'init**, pas compressée
après coup. Un modèle natif entraîné avec une pénalité de localité ou une quantification structurée dès le départ
n'aura pas à payer la décou
… [13323 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des faits R récents et des liens vers dependances/manques

- **bash** `{"command": "grep -rn \"2,6256\\|R1.2-1024\\|J4\\|Panini\\|R4.4\" docs/pilotage/programme-r.md | head -30; echo '---'; grep -rn \"dependances.md\" docs/ reports/ tools/ --include='*.md' --include='*.py' | grep -v archive | head -40; echo '---'; grep -rn \"manques\" docs/pilotage/backlog/*.md docs/pi … [152 caractères tronqués]`

  ```
37:| **R4 — les blocs structurels** | tables, code, maths, scans : peut-on les lire sans modèle ? | ✅ R4.1–R4.3 ; **R4.4 mesurée sur scans simulés, ouverte sur les scans réels** (vérité humaine) |
169:### 4.5 R4 — les blocs structurels : ✅ trois blocs, R4.4 mesurée sur les scans simulés
179:- **R4.4 — scans** : 100 scans simulés, 5 familles ; **4/5** familles ≥ **90 %** de parité
184:R4.4 est **mesurée sur les scans simulés** ; les **scans réels** restent ouverts (vérité humaine manquante). Le fax 1 bit (l'information n'est plus là),
208:| **les scans** (R4.4) | 4/5 ≥ 90 %, réel **7,10 %** | [`r44`](../../reports/rapport-r44-scans.md) |
216:| **le fax** (R4.4) | parité **56,7 %** | 120 dpi, 1 bit : l'information n'est plus là |
236:  (R4.4).
250:| R4 | R0 | ✅ trois blocs ; R4.4 mesurée sur scans simulés, ouverte sur les réels |
278:- **R4.4** : la parité réelle sans questions humaines ? Le fax 1 bit ? L'exposant fusionné ? Ce
288:**R0 est close ; R4.4 est mesurée sur les scans simulés, ouverte sur les réels ; R13 est close.** La prochaine action du
---
docs/schemas/README.md:23:| [backlog-dependances.svg](backlog-dependances.svg) | le graphe des dépendances du backlog A/B/N/R/I, pa
… [8722 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"2,6256\\|R1.2\" reports/README.md | head -10; ls reports/*1024* reports/*r1* 2>/dev/null | head -20; echo '---'; grep -rn \"R1.2\" docs/pilotage/backlog/R12-curriculum-contexte.md | head -20", "description": "Check R1.2-1024 evidence and backlog fiche", "workdir": "/home/step … [39 caractères tronqués]`

  ```
reports/balayage-decodage-r1.json
reports/banc-612-palier1-3k.json
reports/banc-612-palier1.json
reports/banc-generation-r1.json
reports/banc-grammaticalite-r1.json
reports/banc-modele-deepseek-r1-distill-qwen-1.5b-q4_k_m.json
reports/banc-modele-dur-deepseek-r1-distill-qwen-14b-q4_k_m.json
reports/banc-modele-dur-deepseek-r1-distill-qwen-1.5b-q4_k_m.json
reports/corpus-epingle-palier1.json
reports/corpus-wiki-fr-palier1.json
reports/n2-r11.json
reports/n2-r12-2048.json
reports/palier1-banc.json
reports/palier1-critere.json
reports/palier1-critere-seeds.json
reports/palier1-critere-v3.json
reports/palier1-critere-v4-confirmation.json
reports/palier1-critere-v4.json
reports/palier1-critere-v4.md
reports/pensee-audit-r1r3.json
---
4:> **Ligne de roadmap** : R1.2 · **Fiche de résultat attendue** : rapport-r12-curriculum-contexte.md (à créer dans `reports/`)
53:- mettre à jour R1.2
  ```

- **bash** `{"command": "sed -n '1,100p' docs/pilotage/backlog/I09-natifs-multisurfaces.md; echo '---'; sed -n '1,80p' docs/pilotage/backlog/I12-adaptateurs-lourds.md; echo '---'; sed -n '1,80p' docs/pilotage/backlog/A8.3-defaut.md", "description": "Check statuses of backlog I09, I12 and A8.3 fiches", "workdir" … [52 caractères tronqués]`

  ```
# I09 — Ports natifs multi-surfaces et A/B classique contre neuronal

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : I · **Dépend de** : I07, I08, N1
> **Ligne de roadmap** : I3.1 · **Résultats** : [`rapport-i09-natifs-multisurfaces.md`](../../../reports/rapport-i09-natifs-multisurfaces.md) — ports N1/N2/N3 et A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12, refus 4/4 ; **A2** [`rapport-i09b-drvm.md`](../../../reports/rapport-i09b-drvm.md) — DRVM réel (19 blocs, 126 tenseurs) en extraction top-5 logits : classique 1,0 vs DRVM 0,3333/0,5/0,5, négatif écrit, φ 2/2 ; tête hors DRVM, `torch` absent ; **A18** trois modèles DRVM comparés (n2h/n2k/n2j) : aucun ne bat le classique (N1 0,3333/0,1667/0,3333 ; N2 0,5/1,0/0,5 ; N3 0,5/0,5/1,0) ; **A301b** [`rapport-i09-drave-n0.md`](../../../reports/rapport-i09-drave-n0.md) : `drave-n0` MLP numpy entraîné (split disjoint 8/2/2), A/B N1 1,0=1,0, N2 1,0=1,0, N3 1,0 vs 0,1667 → négatif écrit, classique conservé ; déterminisme, φ 12/12, contrôles négatifs
> **Résumé** : Étendre le modèle natif à plusieurs surfaces et actions par des ports typés (N1 par format, N2 plongement RSN, N3 politique d'action) et ne le garder que s'il bat
… [13708 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation des rapports R récents avant rédaction de la page R

- **bash** `{"command": "grep -rln \"2,6256\\|2.6256\" reports/*.md reports/*.json 2>/dev/null | head -10; ls reports/*r1*.md reports/*1024*.md 2>/dev/null | head -20; echo '---'; grep -rn \"R1.2-1024\\|2,6256\" reports/README.md docs/pilotage/en-cours.md | head -10", "description": "Find evidence file for R1.2 … [76 caractères tronqués]`

  ```
reports/rapport-etat-r.md
reports/rapport-n2-distillation-native.md
reports/rapport-n2-porte-propre.md
reports/rapport-n2-r12-2048.md
reports/atomes-prediction.json
reports/atomes-prediction-mesures.json
reports/listes-controle-init.json
reports/listes-huffman-rodage.json
reports/n2-distillation-native.json
reports/n2-r12-2048.json
reports/palier1-critere-v4.md
reports/rapport-100m-palier1.md
reports/rapport-audit-r1r3.md
reports/rapport-corpus-palier1.md
reports/rapport-courbe-r1-r3.md
reports/rapport-decodage-r1.md
reports/rapport-n2-fenetre-r1.md
reports/rapport-n2-r11.md
reports/rapport-n2-r12-2048.md
reports/rapport-nuit-palier1-110k.md
reports/rapport-palier1-banc.md
reports/rapport-palier1-critere.md
reports/rapport-palier1-critere-v3.md
reports/rapport-palier1-critere-v4-confirmation.md
reports/rapport-palier1-resumes.md
reports/rapport-pensee-r1r3.md
reports/rapport-r1-13000-pas.md
reports/rapport-r13.1-bpe.md
reports/rapport-r13.1-campagne.md
reports/rapport-r13.1-condition.md
---
  ```

- **bash** `{"command": "ls docs/archive/ | head -30; echo '---'; sed -n '1,40p' docs/archive/README.md", "description": "Inspect archive directory conventions", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
architecture-cerveau-et-drave.md
architecture-kimi-k3.md
biologie-pour-drave.md
campagne-benefices.md
cerveau-facultes.md
colab-reparti.md
comparaison-spiking.md
etat-cerveau.md
etat-emulation-professeur.md
etat-modules-2026-10-10.md
hebbien-differentiel-et-biologie.md
impulsion-pure-apprenant.md
modele-pour-drave.md
note-cancellation-evenementielle.md
note-chemin-court-n4.md
note-corpus-panini.md
note-cout-professeur.md
note-cycle-c2.md
note-ingestion-corpus.md
note-lateralite-c9.md
note-lecteurs-paralleles.md
note-peripherie-c8.md
note-regle-contrastive.md
note-un-pont-par-professeur.md
plan-cerveau-complet.md
plan-deepseek41-complet.md
plan-deepseek-v4-flash.md
plan-gpu-topk.md
plan-kimi-k3.md
plan-mla-vision.md
---
# Archives de la documentation — 2026-09 → 2026-11

> **Facultatif.** Ces documents sont **conservés pour l'histoire** : décisions, plans, notes et études datés. Ils ne
> sont **pas** l'état courant, ni la feuille de route, ni les résultats. Le chargement par défaut ne les lit pas ;
> on y va pour retrouver une décision ou une mesure ancienne.
>
> L'état : [`docs/pilotage/en-cours.md`](../pilotage/en-cours.md) · le plan : [`docs/pilotage/roadmap.md`](../pilotage/road
… [2040 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '88,110p' docs/schemas/README.md; echo '---'; sed -n '35,55p' docs/methode/illustrations.md", "description": "Read Gantt references in schemas and illustration docs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
## Les schémas du matériel

| schéma | ce qu'il montre | où il est utilisé |
|---|---|---|
| [fpga-ring-4-cartes.svg](fpga-ring-4-cartes.svg) | l'anneau fermé, l'anneau à cinq nœuds et l'étoile 4×10G, et les quatre rôles par étage (passerelle PCIe conditionnelle, riser) | [le plan des 4 FPGA](../implantation/plan-4-fpga-40g.md) |

Le **schéma des chantiers** n'est plus un fichier : c'est un bloc **PlantUML inline** dans
[`en-cours.md`](../pilotage/en-cours.md) (structure et états, sans axe de temps) et un **Gantt
indicatif** inline dans la [`roadmap.md`](../pilotage/roadmap.md#le-gantt-indicatif) ; docwatch les
rend en SVG, la source reste dans la page.

## Les sources générées par docwatch

docwatch convertit un source **Mermaid** (`.mmd`) ou **PlantUML** (`.puml`) en `<source>.svg` à la
demande. L'image Markdown pointe vers ce SVG généré, **même s'il n'est pas versionné**.

![Le pipeline des schémas](pipeline.mmd.svg)

*Source : [pipeline.mmd](pipeline.mmd) ; docwatch génère `pipeline.mmd.svg`.*

![Choisir une source de schéma](decision.puml.svg)

*Source : [decision.puml](decision.puml) ; docwatch génère `decision.puml.svg`.*
---
  couleurs et les polices sont dans le fichier.
-
… [988 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction des quatre pages de programme et allègement de la roadmap

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-a-moteur.md", "content": "# Roadmap — programme A, le moteur (la drave, les flux)\n\n> **Résumé.** Le moteur est **mature** : A1–A8 ont leurs mesures. Les lignes ouvertes sont **A3.4**\n> (Colab bloqué), **A5.4** (r … [5079 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-a-moteur.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-b-intelligence.md", "content": "# Roadmap — programme B, l'intelligence (les deux étages)\n\n> **Résumé.** L'étage 1 (langue) et l'étage 2 (pensée) sont mesurés avec leurs négatifs. Les lignes\n> ouvertes sont **B1. … [4431 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-b-intelligence.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-n-natif.md", "content": "# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)\n\n> **Résumé.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base\n> (GGUF, Qwen3-MoE, le  … [6784 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-n-natif.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-r-lecteur.md", "content": "# Roadmap — programme R, le lecteur (la nouvelle cible)\n\n> **Résumé.** R0 est **close** (lecteur v0, R0.1–R0.3, R0.6, R0.7 ; R0.4/R0.5 négatifs nommés) ;\n> R4.1–R4.3 sont mesurés et R4. … [12515 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap-r-lecteur.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Découpage de la roadmap et mise à jour des liens du backlog

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib, re\np = pathlib.Path('docs/pilotage/roadmap.md')\nt = p.read_text()\nm = re.search(r'```plantuml\\n.*?\\n```', t, re.S)\nassert m, 'bloc plantuml introuvable'\ngantt = m.group(0)\narch = pathlib.Path('docs/archive/roadmap-gantt-2026-11-25.md')\narch.wri … [2179 caractères tronqués]`

  ```
archive gantt écrite docs/archive/roadmap-gantt-2026-11-25.md 1954 chars
backlog liens mis à jour dans 38 fichiers
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "content": "# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — le plan unique\n\n> **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur),\n> **I** (intera … [14166 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour du graphe, du backlog, d'I13 et des chartes de programme

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md", "content": "# Le graphe des dépendances du backlog\n\n> **Résumé.** Le **graphe** que l'index ne peut pas porter : arêtes dures, plafonds, frontière.\n> **Relevé du 2026-12-18 : 50 fiches, 1 ligne o … [5055 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md": file has not been read — read the file, then retry
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\n# index backlog : compteurs\np = pathlib.Path('docs/pilotage/backlog/index.md')\nt = p.read_text()\nt = t.replace(\"**49 fiches** : 20 pour R, 17 pour les lignes\\n> ouvertes A/B/N, 12 pour le **programme I**\",\n              \"**50 fiches** : 20 pour  … [6345 caractères tronqués]`

  ```
index/I13/programme I mis à jour
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np = pathlib.Path('docs/pilotage/programme-r.md')\nt = p.read_text()\nt = t.replace(\"> **Charte de programme.** Ce document dit ce qu'est **R**, pourquoi il existe, ses six phases, ses\\n> lois, ce qui tient et ce qui ne tient pas, ses dépendances et sa … [3399 caractères tronqués]`

  ```
programme-r mis à jour
  ```

### 🤖 Assistant

⏵ Lecture préalable des fichiers à réécrire (graphe, manques, références)

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md", "limit": 20}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md", "limit": 25}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md", "limit": 25}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md</path>
<type>file</type>
<content>
1: # Le graphe des dépendances du backlog
2: 
3: > **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
4: > cinq chantiers (A, B, N, R, I), ce qu'il attend, ce qu'il débloque, et de **quel type** est
5: > l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
6: > inversées, frontière) et **dessiné** dans
7: > [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
8: >
9: > **Relevé du 2026-12-16.** 49 fiches, 1 ligne ouverte **sans fiche**, 65 arêtes dures,
10: > 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
11: > les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.
12: 
13: ## 1. Trois types d'arête, et pourquoi un seul ne suffit pas
14: 
15: | type | clé de la fiche | ce que ça veut dire | effet |
16: |---|---|---|---|
17: | **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
18: | **douce** | `Plafonné par` | le travail peut avan
… [284 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md</path>
<type>file</type>
<content>
1: # Registre des manques
2: 
3: > **Dernière vérification : 2026-10-27.**
4: 
5: > **Résumé —** Le registre des manques mesurés (M1–M9, N1–N5, architecture) ; chaque ligne porte la
6: > mesure qui l'établit et ce qu'elle bloque. **Chargement :** document daté ; **ne pas charger par
7: > défaut**. Lire ce résumé, puis la section utile.
8: 
9: > **Document daté.** Plan, note ou étude d'un chantier : il porte sa date et son état en tête. La
10: > **feuille de route courante** est [`roadmap.md`](roadmap.md) ; l'**état** est
11: > [`en-cours.md`](en-cours.md).
12: 
13: > 9 octobre 2026 (**dernière vérification : 2026-10-27**). Ce que le dépôt **ne sait pas faire**,
14: > consigné comme manque — pas comme résultat. Chaque ligne porte la mesure qui l'établit, ce
15: > qu'elle bloque, et où c'est documenté. Rien ici n'est une feuille de route : la feuille de route
16: > courante est [`roadmap.md`](roadmap.md) ; le plan d'origine est archivé
17: > (`docs/archive/plan-cerveau-complet.md`).
18: 
19: ---
20: 
21: ## 1. Les manques du MOTEUR
22: 
23: | # | manque | ce qui l'établit
… [494 caractères tronqués]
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
7: > **Sous-ensemble final du 17/12 (15 h 51 → 15 h 54, après les commits concurrents A6.2/I12) :**
8: > `PORTES="rsn n2 n3"` — **24/24 vertes, 0 rouge** (`porte-rsn` 12 cas, `porte-n2` 2,6835,
9: > `porte-trois-niveaux` ; journal `work/portes/final-1217/registre.txt`) ; docs, état, sessions,
10: > tableaux, journal et schémas verts au même moment (`T0 4 000`, `en-cours` 1 875 mots).
11: >
12: > **Passe du 17/12 (jour, 11 h 36 → 13 h 36) :** **112 portes, 109 vertes, 3 rouges** —
13: > `indice` (859 s) et `melange` (105 s) **tolérées** ; `porte-sessions` **rouge de circonstance**
14: > (plan d'une session clôturée `e860c41f` dont la ligne d'état était du texte libre, parseur strict),
15: > **corrigée** (`
… [949 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Réécriture du graphe, du registre des manques et des références de non-régression

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md", "content": "# Le graphe des dépendances du backlog\n\n> **Résumé.** Le **graphe** que l'index ne peut pas porter : arêtes dures, plafonds, frontière.\n> **Relevé du 2026-12-18 : 50 fiches, 1 ligne o … [5055 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md", "content": "# Registre des manques — état au 18/12/2026\n\n> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas\n> encore faire**, par programme, avec la mesure qui l … [4822 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/manques.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md", "content": "# Références de non-régression\n\n> **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière\n> passe complète : **17/12 — 112 portes, 109 ver … [4317 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/references-non-regression.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Lecture des fichiers de navigation et budgets avant édition

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md", "limit": 70}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/schemas/README.md", "offset": 80, "limit": 30}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/illustrations.md", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/taille_documents.py", "limit": 80}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-synthese.md", "limit": 12}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md</path>
<type>file</type>
<content>
1: # La documentation de Drave — la carte
2: 
3: > **`docs/` dit ce qui reste vrai** (méthode, état, théorie, implantation) ; les **chiffres** sont dans
4: > [`reports/`](../reports/), le **récit daté** dans [`journal/`](../journal/). Un tableau de mesures dans `docs/`
5: > **déménage** dans `reports/`.
6: 
7: > **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), la
8: > [roadmap](pilotage/roadmap.md) § « Lire les identifiants », l'**état** [`pilotage/en-cours.md`](pilotage/en-cours.md).
9: > **Chargement facultatif** : un document par tâche.
10: 
11: ## Méthode — comment on travaille
12: 
13: | document | pour quoi |
14: |---|---|
15: | [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
16: | [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
17: | [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
18: | [`methode/rangement.md`](methode/rangement.md) | les dossiers et la revue |
19: | [`methode/organisation-du-depot.md`](methode/organisation-du-depot.m
… [3788 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/README.md</path>
<type>file</type>
<content>
1: # Le dossier pilotage — carte et ordre de lecture
2: 
3: > **Ce que ce dossier est.** Le **pilotage** du projet : l'état courant, l'ordre des chantiers,
4: > le plan de travail multi-sessions, les relations entre chantiers, les contrats du backlog, les
5: > manques et les références de non-régression. **Ce n'est pas** la documentation de conception
6: > (celle-ci est dans `docs/theorie/`, `docs/implantation/`, `docs/methode/`) ni les résultats
7: > (`reports/`) ni le récit (`journal/`).
8: >
9: > **Machine** : une seule ; plusieurs sessions travaillent en parallèle sur le même arbre de
10: > travail. Les territoires et la surveillance sont dans [`plan-travail.md`](plan-travail.md) ; le
11: > registre des ressources machine (GPU, CPU, RAM, IO) et son protocole sont au **§ 10** du même
12: > plan, outillé par `tools/ressources.py`.
13: 
14: ## L'ordre de lecture
15: 
16: | ordre | document | ce qu'il répond | quand le lire |
17: |---|---|---|---|
18: | 1 | [`en-cours.md`](en-cours.md) | que se passe-t-il **maintenant** ? | au début de chaque session |
19: | 2 | [`roadma
… [3622 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/schemas/README.md</path>
<type>file</type>
<content>
80: | [diehl-cook-pipeline.svg](diehl-cook-pipeline.svg) | le pipeline de référence à trois niveaux et le miroir | [le bloc D&C](../implantation/diehl-cook.md) |
81: | [diehl-cook-boucle.svg](diehl-cook-boucle.svg) | la boucle d'entraînement et ses contrôles négatifs | [le bloc D&C](../implantation/diehl-cook.md) |
82: | [diehl-cook-dynamique.svg](diehl-cook-dynamique.svg) | STDP, poids, seuil adaptatif et WTA : le clustering compétitif | [le bloc D&C](../implantation/diehl-cook.md) |
83: | [diehl-cook-taux.svg](diehl-cook-taux.svg) | pourquoi c'est un modèle de taux, et le contrôle qui tranche | [le bloc D&C](../implantation/diehl-cook.md) |
84: | [diehl-cook-memoire.svg](diehl-cook-memoire.svg) | la mémoire N2 : RSN, φ, prototypes, graphe, annotation | [le bloc D&C](../implantation/diehl-cook.md) |
85: | [diehl-cook-banc.svg](diehl-cook-banc.svg) | le banc v0 pré-enregistré : hypothèses et contrôles | [le bloc D&C](../implantation/diehl-cook.md) |
86: | [diehl-cook-conformite.svg](diehl-cook-conformite.svg) | la pyramide des tests et les tolérances | [le bloc D&C](../im
… [1267 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/illustrations.md</path>
<type>file</type>
<content>
1: # Les illustrations — SVG obligatoire, jamais d'ASCII art
2: 
3: > **Règle non négociable.** Un schéma, une architecture, un flux, un arbre, une carte : c'est un
4: > **fichier SVG**. **Jamais** d'ASCII art, jamais de boîtes en `┌─┬─┐`, jamais de flèches en
5: > `──►` dans un bloc de code. Un agent qui dessine en ASCII est en faute.
6: >
7: > **Pourquoi.** Un SVG se rend, se zoome, s'imprime, se cite et se vérifie ; l'ASCII art dépend de
8: > la police, casse au moindre changement de largeur et ne peut pas être validé. Le dépôt est lu par
9: > des humains **et** des agents : une illustration doit être un objet, pas une suite de caractères.
10: 
11: ## Les quatre voies autorisées
12: 
13: 1. **SVG direct** — un fichier `.svg` écrit à la main, avec `viewBox`.
14: 2. **Mermaid → SVG** — source `.mmd` ; **docwatch** génère `<source>.mmd.svg` ; l'image Markdown
15:    pointe vers ce SVG.
16: 3. **PlantUML → SVG** — source `.puml` ; **docwatch** génère `<source>.puml.svg`.
17: 4. **Bloc inline** — un bloc ` ```plantuml ` ou ` ```mermaid ` **dans le Markdown** ; docwat
… [2326 caractères tronqués]
  ```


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
… [2742 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-synthese.md</path>
<type>file</type>
<content>
1: # Interlingua sémantique Drave/Panini-FS — synthèse des 6 chantiers (vagues 1–2)
2: 
3: > **En une ligne** : les 6 chantiers du plan [`interlingua-6-chantiers.md`](../docs/pilotage/interlingua-6-chantiers.md)
4: > ont leurs premières briques mesurées et testées — interlingua typé (C1), contrats de modules
5: > (C2), corpus/gold (C3), baseline native numpy (C4), Panini-FS hub (C5), boucle de vérification
6: > (C6) — avec **négatifs écrits** là où le classique gagne et **limites nommées** ; vague 3
7: > (parcours intégral, porte, audit de propriétés) en cours.
8: >
9: > **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
10: > · **Données** : [`interlingua-synthese.json`](interlingua-synthese.json) · **Aucun commit
11: > de sous-agent** : intégration et commits par le principal.
12: 

(Showing lines 1-12 of 223. Use offset=13 to continue.)
</content>
  ```

### 🤖 Assistant

⏵ Mise à jour des cartes de navigation, budgets de contexte et titres de synthèse

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path, pairs):\n    p=pathlib.Path(path); t=p.read_text(); o=t\n    for a,b in pairs:\n        if a not in t:\n            print('MISS', path, a[:70])\n        t=t.replace(a,b)\n    if t!=o: p.write_text(t)\n\nrep('docs/README.md', [\n(\"| [`pilo … [5125 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "ls docs/pilotage/roadmap-*.md docs/pilotage/backlog/I13-interlingua-semantique.md docs/pilotage/backlog/dependances.md; echo '---'; python3 tools/verifie_backlog.py --tables | tail -5", "description": "Check rewritten files and backlog tool status", "workdir": "/home/stephane/Data13TB/s … [24 caractères tronqués]`

  ```
docs/pilotage/backlog/dependances.md
docs/pilotage/backlog/I13-interlingua-semantique.md
docs/pilotage/roadmap-a-moteur.md
docs/pilotage/roadmap-b-intelligence.md
docs/pilotage/roadmap-n-natif.md
docs/pilotage/roadmap-r-lecteur.md
---
| **I10** | mesurée | I01 (dure), I02 (dure), I03 (dure) | — | I11, I12, I13 | [I10-interfaces.md](I10-interfaces.md) |
| **I11** | mesurée | I01 (dure), I02 (dure), I03 (dure), I10 (dure) | — | — | [I11-cas-usage-pilotes.md](I11-cas-usage-pilotes.md) |
| **I12** | mesurée | I06 (dure), I10 (dure) | — | I13 | [I12-adaptateurs-lourds.md](I12-adaptateurs-lourds.md) |
| **I13** | mesurée | I06 (dure), I10 (dure), I12 (dure) | — | — | [I13-interlingua-semantique.md](I13-interlingua-semantique.md) |
  ```

### 🤖 Assistant

⏵ Rédaction de l'état courant allégé et à jour

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "content": "# En ce moment\n\n**Mis à jour : 2026-12-18, 11 h 35 HNE (**I13 Interlingua vagues 1–10** 713 tests / porte 128 ; **A6.2** routage appris ÷2 vs top-2 ; **N1 neural naturel 10×** 13/61 exact 21,31 % … [10044 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Correction des coquilles et première passe de validateurs

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nt=t.replace('simplification/s découpage','simplification / découpage')\nt=t.replace('../methode/continuité.md','../methode/continuite.md')\np.write_text(t)\np=pathlib.Path('docs/pilotage/READ … [852 caractères tronqués]`

  ```
en-cours · 1512 mots · 7 sections · 2 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
EXIT:0
---
  budget de contexte · documents chargeables
    mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2779    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2155    148   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000 
… [869 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py --svg docs/schemas/backlog-dependances.svg 2>&1 | tail -10; echo '---'; python3 tools/carte_decisions.py --svg docs/schemas/chantiers-decision.svg 2>&1 | tail -5", "description": "Regenerate backlog and decision SVG diagrams", "workdir": "/home/stephane/ … [34 caractères tronqués]`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4
  dessin : docs/schemas/backlog-dependances.svg

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
---
carte écrite : docs/schemas/chantiers-decision.svg · 51 items · frontière 3 · chemin R01 → R02 → R03 → R31 → R32 → R51
  ```

### 🤖 Assistant

⏵ Correction des deux anomalies de revue documentaire

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/manques.md'); t=p.read_text()\nt=t.replace(\"**Ne pas\\n> charger par défaut**\", \"**ne pas charger par défaut**\")\np.write_text(t)\np=pathlib.Path('docs/pilotage/references-non-regression.md'); t=p.read_text()\nt=t.repla … [728 caractères tronqués]`

  ```
taille:0

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  revue de documentation · 1143 fiche(s) · 1620 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue:0
  en-cours · 1512 mots · 7 sections · 2 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
encours:0
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
schemas:0
  état · dernier fait 8aa382a3e · dernier état 519d48f6e
  ✅ aucun fait commité après le dernier état
etat:0
=== GRAPHE DU BACKLOG ===
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe 
… [73 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des portes documentaires, sessions et journal après la refonte

- **bash** `{"command": "for g in porte-sessions porte-tableaux porte-document porte-etat; do echo \"=== $g ===\"; timeout 180 bash tools/$g.sh 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"; done; echo '=== journal ==='; python3 tools/verifie_journal.py 2>&1 | tail -8; echo \"EXIT:${PIPESTATUS[0]}\"", "descrip … [120 caractères tronqués]`

  ```
=== porte-sessions ===
autotest OK : plan valide, périmètre dupliqué refusé, champ manquant refusé, pause sans heartbeat exigé, mandat long avec claim accepté, reservation imbriquée avertie sans refus
  ✅ plans cohérents
PORTE TENUE : plans lisibles · autotest doublon/champ manquant/pause · check strict
EXIT:0
=== porte-tableaux ===
  ❌ 2 tableau(x) ne rendront pas (mistune refuse le tableau ENTIER) :
     docs/README.md:38 — 3 cellules ≠ 2 attendues
     docs/pilotage/roadmap-n-natif.md:18 — 5 cellules ≠ 4 attendues
  2438 fichier(s) examiné(s)
EXIT:1
=== porte-document ===

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
EXIT:0
=== porte-etat ===
  état · dernier fait 8aa382a3e · dernier état 519d48f6e
  ✅ aucun fait commité après le dernier état
  ✅ autotest : 6 cas, dont 3 refus attendus et 3 passes
✅ porte état verte : aucun fait commité après le dernier état
EXIT:0
=== journal ===
  journal · 76 jour(s) · 443 session(s) · 4674 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
EXIT:0
  ```

- **bash** `{"command": "python3 - <<'PY'\n# vérifier que les ancres markdown internes utilisées pointent vers un titre existant\nimport pathlib,re,unicodedata\ndef slug(s):\n    s=re.sub(r'`','',s).strip().lower()\n    s=s.replace('—','').replace('–','')\n    out=[]\n    for ch in s:\n        if ch.isalnum() o … [916 caractères tronqués]`

  ```
total ancres manquantes: 0
  ```

### 🤖 Assistant

⏵ Correction des deux tableaux refusés par la porte

- **bash** `{"command": "sed -n '35,41p' docs/README.md; echo '---'; sed -n '14,22p' docs/pilotage/roadmap-n-natif.md", "description": "Inspect malformed table lines", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
| [`pilotage/README.md`](pilotage/README.md) | la **carte du pilotage** : [lecture](theorie/glossaire/entrees/lecture.md), qui écrit quoi, outils |
| [`pilotage/en-cours.md`](pilotage/en-cours.md) | l'**état courant** : synthèse, chantiers, sessions |
| [`pilotage/roadmap.md`](pilotage/roadmap.md) | l'**ordre** : index du plan (A/B/N/R/I · S/L/D), prochaine action |
| [`pilotage/roadmap-a-moteur.md`](pilotage/roadmap-a-moteur.md) · [`roadmap-b-intelligence.md`](pilotage/roadmap-b-intelligence.md) · [`roadmap-n-natif.md`](pilotage/roadmap-n-natif.md) · [`roadmap-r-lecteur.md`](pilotage/roadmap-r-lecteur.md) | le **détail par programme** A · B · N · R | pour une tâche A, B, N ou R |
| [`pilotage/chantiers.md`](pilotage/chantiers.md) | relations, capacité *(daté 02/11)* |
| [`pilotage/plan-travail.md`](pilotage/plan-travail.md) | territoires, cadence *(daté 02/11)* |
| [`pilotage/programme-r.md`](pilotage/programme-r.md) · [`pilotage/programme-i.md`](pilotage/programme-i.md) · [`pilotage/plan-interactions.md`](pilotage/plan-interactions.md) | charte R · charte et plan I (interactions) |
---

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [mani
… [2939 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nfor f,ln in [('docs/pilotage/roadmap-n-natif.md',18)]:\n    l=pathlib.Path(f).read_text().splitlines()[ln-1]\n    print(len(l.split('|'))-2, [c[:60] for c in l.split('|')])\nPY", "description": "Find extra pipe in N1 table row", "workdir": "/home/stepha … [37 caractères tronqués]`

  ```
5 ['', ' **N1** ', ' `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FF', ' ✅ / 🔬 ', ' **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir ', ' **corpus plus grand + objectif contrastif/décodage par rôle', '']
  ```

### 🤖 Assistant

⏵ Réparation des cellules et nouvelle passe de la porte tableaux

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/README.md'); t=p.read_text()\nt=t.replace(\"| [`pilotage/roadmap-a-moteur.md`](pilotage/roadmap-a-moteur.md) · [`roadmap-b-intelligence.md`](pilotage/roadmap-b-intelligence.md) · [`roadmap-n-natif.md`](pilotage/roadmap-n-natif.md) · … [1081 caractères tronqués]`

  ```
✅ 2438 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6667 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
EXIT:0
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  revue de documentation · 1143 fiche(s) · 1620 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Commit de la refonte documentaire et vérification de l'arbre

- **bash** `{"command": "date; git status --short | head -80; echo '---'; git diff --stat | tail -10", "description": "Review working tree changes before commit", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:06:21 EST
 M docs/README.md
 M docs/methode/illustrations.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/A2.6-ordonnanceur.md
 M docs/pilotage/backlog/A3.2-granularite.md
 M docs/pilotage/backlog/A3.3-seuil.md
 M docs/pilotage/backlog/A3.4-colab.md
 M docs/pilotage/backlog/A5.4-fpga.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/A8.0-portes-ppl.md
 M docs/pilotage/backlog/A8.3-defaut.md
 M docs/pilotage/backlog/B1.5-prose-scientifique.md
 M docs/pilotage/backlog/B10.2bis-decodeur-attention-croisee.md
 M docs/pilotage/backlog/B10.3-raisonnement-z.md
 M docs/pilotage/backlog/B11.10-cartes-ambiguites.md
 M docs/pilotage/backlog/B12.10-pipeline-m1-m4-m8.md
 M docs/pilotage/backlog/I13-interlingua-semantique.md
 M docs/pilotage/backlog/N0.3b-parite-ppl.md
 M docs/pilotage/backlog/N2-distillation.md
 M docs/pilotage/backlog/N3-operations-natives.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R01-graphe-document.md
 M docs/pilotage/backlog/R02-controleur-lecture.md
 M docs/pilotage/backlog/R03-banc-lecture-rapide.md
 M docs/pilotage/backlog/R04-tete-survol.md
 M docs/pilotage/backlog/R05-tete-balayage.md
 M docs/pilo
… [2270 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des modifications inattendues du journal

- **bash** `{"command": "git diff -- journal/README.md journal/sessions/MANIFEST.md | head -80; echo '---'; git diff -- journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md | head -80", "description": "Inspect unexpected journal modifications", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtr … [6 caractères tronqués]`

  ```
diff --git a/journal/README.md b/journal/README.md
index 70f015597..71d54c38d 100644
--- a/journal/README.md
+++ b/journal/README.md
@@ -200,6 +200,7 @@ de la session ; le `digest.md` voisin en donne le verbatim complet.
 | `3ed98d2f` | Tu es un NOUVEL UTILISATEUR | 2026-11-25 15:56 | 0.3 h | 2 | 33 | 0 | 0 | [rapport](sessions/3ed98d2f-d84a-4fd4-a28b-cba95482c1c9/rapport.md) |
 | `3f8f2bb8` | Tu travailles dans le dépôt | 2026-11-05 14:22 | 1.3 h | 1 | 108 | 1 | 0 | [rapport](sessions/3f8f2bb8-781b-44a6-9e14-58025004b6fc/rapport.md) |
 | `3fb87dc7` | Tu travailles dans le dépôt | 2026-11-05 23:24 | 1.7 h | 1 | 99 | 3 | 0 | [rapport](sessions/3fb87dc7-7d24-42e2-a68e-e37e2734b755/rapport.md) |
+| `40e0ebff` | Vérification état projet vision roadmap | 2026-12-18 09:23 | 0.2 h | 1 | 52 | 0 | 0 | [rapport](sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) |
 | `42059fde` | Tu es vérificateur de documentation | 2026-09-30 12:20 | 0.2 h | 1 | 157 | 1 | 0 | [rapport](sessions/42059fde-f06f-4e2c-9a23-8292d887fb6e/rapport.md) |
 | `4236535e` | Tu es un DÉVELOPPEUR qui | 2026-11-25 22:16 | 0.1 h | 1 | 25 | 0 | 0 | [rapport](sessions/4236535e-fe2f-43ad-be59-54958e93c96e/rapport.md) |

… [5995 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit de la documentation unifiée (roadmap découpée, état et compteurs à jour)

- **bash** `{"command": "ls -la journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/\nsed -i 's/2026-12-18 10:58 EST/2026-12-18 11:10 EST/' journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md\nsed -i 's/2026-12-18, 11 h 35 HNE/2026-12-18, 11 h 10 HNE/' docs/pilotage/en-cours.md\ngit add docs/README. … [1127 caractères tronqués]`
