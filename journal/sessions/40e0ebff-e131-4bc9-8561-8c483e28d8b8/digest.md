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

  ```
total 356
drwxr-xr-x. 1 stephane stephane     94 18 déc 11:01 .
drwxr-xr-x. 1 stephane stephane  33064 18 déc 10:17 ..
-rw-r--r--. 1 stephane stephane  84424 18 déc 10:17 digest.md
-rw-r--r--. 1 stephane stephane   1015 18 déc 11:01 plan.md
-rw-r--r--. 1 stephane stephane  11861 18 déc 10:17 rapport.md
-rw-------. 1 stephane stephane 260833 18 déc 09:34 session.v4.jsonl.zstd
  ✅ index : aucun fait stagé sans état
hook:0
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-1888]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit (hook pre-commit)

- **job_output** `{"job_id": "bash-1888", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Contrôle du hook de commit en cours

- **bash** `{"command": "ps -eo pid,etime,cmd | grep -E 'git commit|pre-commit|revue|porte|python' | grep -v grep | head -20; echo '---'; git status -sb | head -10", "description": "Inspect commit hook process and git status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2277  8-11:58:49 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   2478  8-11:58:49 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
   3352  8-11:58:42 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
 208625  8-00:03:03 /home/stephane/.local/share/pipx/venvs/docwatch/bin/python -E /home/stephane/.local/bin/docwatch --config /home/stephane/.config/docwatch/config.toml --no-browser
 235097  7-22:19:18 /opt/google/chrome/chrome --type=zygote --no-zygote-sandbox --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235098  7-22:19:18 /opt/google/chrome/chrome --type=zygote --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235100  7-22:19:17 /opt/google/chrome/chrome --type=zygote --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235130  7-22:19:17 /opt/google/chrome/chrome --type=gpu-process --gpu-recent-crash-count=0 --ozone-platform=x11 --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-9206
… [8318 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du hook pre-commit et de son attente

- **bash** `{"command": "cat .git/hooks/pre-commit 2>/dev/null; echo '---'; ps -eo pid,ppid,etime,cmd | grep -E 'git|hooks|commit' | grep -v grep | head -20", "description": "Inspect pre-commit hook and running git processes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
# Le journal du jour, par thème (sources : git + journal/sessions). L'index README est
… [1792 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des scripts et données pour préparer les sous-agents

- **bash** `{"command": "ls tools/ | grep -Ei 'n1|n2|n4|a62|sft|analog|lexique|v14|referent|retro|ocr|structure|s_' | head -80; echo '---'; ls work/ | tail -40; echo '---'; nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv,noheader 2>/dev/null || echo 'pas de nvidia-smi'", "description": " … [120 caractères tronqués]`

  ```
a62_routage_appris.py
analyse_experts_statique.py
analyse_octets_par_jeton.py
atomes_prediction.py
banc_trois_mondes.py
canal_structure.py
cas_usage
census_routage.py
chef_v14_3b.py
chef_v14_folds.py
chef_v14_lectures.py
chef_v14_mlp.py
chef_v14_mlp_torch.py
chef_v14_mots.py
chef_v14.py
clusters_moe.py
construire_profils_udhr.py
contrastif_hors_echantillon.py
corpus_commun.py
corpus_diabla.py
corpus_eurlex.py
corpus_gele.py
corpus_jrc.py
corpus_jw.py
corpus_natif.py
corpus_neuf.py
corpus_onu.py
corpus_opensubtitles.py
corpus_pidgin_asp_raw.py
corpus_pidgin_bbc.py
corpus_pidgin_bible.py
corpus_pidgin.py
corpus_pidgin_wiki_local.py
corpus_presse.py
corpus_propre.py
corpus_raisonnement_paires.py
corpus_raisonnement.py
corpus_wikimatrix.py
corpus_wikipedia.py
corpus_wikipedia_texte.py
decouper_sous_familles.py
detecte_scans_pdf.py
dhatu_v14_fr.py
dhatu_v14.py
etat_ocr.py
etats_mots.py
etats_sans_langue.py
eval_n2_budget.py
eval_n2_propre.py
eval_n2.py
evaluer_sft.py
extraire_evals_langues.py
extraire_lignes_longues.py
extraire_tables_ggml.c
extraire_tables_ggml.sh
generer_consignes_analogie.py
graphe_document_ocr.py
impulsions_activation.py
installer_ocr.sh
integrer_traductions_de.py
i
… [1191 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/pilotage/backlog/N4-usage-sft.md; echo '---'; sed -n '1,100p' reports/rapport-n4-9-regles-analogues.md; echo '---'; ls reports/ | grep -Ei 's-|structure|referent|retro|v14|lexique|n6-|n4-|n1-' | head -60", "description": "Inspect N4 backlog, N4.9 report and related  … [71 caractères tronqués]`

  ```
# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
> **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).

## Le besoin

Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.

**Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.

## L'état

Génération greedy 160 octets (12 cohérents), service Python/Rust, jeton 401/200, pas d'alignement SFT.

**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) :
… [11460 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n1-naturel-10x work/n1-neural work/n2-repin work/palier1-v4 work/n4-analogie 2>/dev/null | head -80; echo '---'; ls work/n2h 2>/dev/null | head -20; ls -lh work/n2h/base-propre.drvm 2>/dev/null", "description": "Inspect model checkpoints and experiment workspaces", "workdir" … [52 caractères tronqués]`

  ```
work/n1-naturel-10x:
total 132M
-rw-r--r--. 1 stephane stephane  16K 17 déc 09:09 corpus.json
-rw-r--r--. 1 stephane stephane 1,8M 17 déc 09:09 empreintes.json
-rw-r--r--. 1 stephane stephane  95K 17 déc 09:40 template_lexical_norm.jsonl
-rw-r--r--. 1 stephane stephane  91K 17 déc 09:40 template_random_norm.jsonl
-rw-r--r--. 1 stephane stephane 402K 17 déc 09:09 test_externe.jsonl
-rw-r--r--. 1 stephane stephane 399K 17 déc 09:09 test_externe_norm.jsonl
-rw-r--r--. 1 stephane stephane 727K 17 déc 09:09 test.jsonl
-rw-r--r--. 1 stephane stephane 726K 17 déc 09:09 test_norm.jsonl
-rw-r--r--. 1 stephane stephane  26K 17 déc 09:40 test_reel_64_norm.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 train.jsonl
-rw-r--r--. 1 stephane stephane  31M 17 déc 09:06 train_mix10.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 train_norm.jsonl
-rw-r--r--. 1 stephane stephane  31M 17 déc 09:40 train_norm_mix.jsonl
-rw-r--r--. 1 stephane stephane 731K 17 déc 09:09 val.jsonl
-rw-r--r--. 1 stephane stephane 729K 17 déc 09:09 val_norm.jsonl

work/n1-neural:
total 236K
-rw-r--r--. 1 stephane stephane    0 15 déc 19:49 branche0.done
-rw-r--r--. 1 stephane stephane    0 15 déc 19:32 branch
… [4087 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"référent\\|retro-traduction\\|rétro-traduction\\|S —\\|structures\" docs/pilotage/backlog/*.md reports/README.md | head -40; echo '---'; grep -rn \"V14.*21\\|signature.*V14\\|21 langues\" docs/ reports/README.md | head -30", "description": "Find S and L next-action artifacts" … [63 caractères tronqués]`

  ```
tW0HrJgscsDmepkhJ+1/LU6jaLWWxgLHl0NgnyekD2aF4aDvttygITLhWc7JADKVnKLEb3hoi2lfvXX3g5ZMv6HYAQ1HLjsbsLe3BhWyP/Dy4HbqxaQdKbzNYepUeNN/0OPB4wKqALnvmUlz8rdeQJFB7SjXqtgnQ3q/Jtz8w1+qPxeDJe2of+0mp5sgXkViRc5v7MBU9MN1NHvgDbBcrO8fDwJfL/FZ7b74f3BqGIfxxO/R+647Nd3ni8O7t3LkjIXE8miY7YIB7U3Q5HuNdQHgwnIYzokJyV6FhbLQ4rGwYJPYTqYW1lWWYJDw9iPCSqfVPKt8YgCZa41py1S4A6ZrdD+jSTp2CKN5Ko+ZiBH6+MJOTdupsNfjpTbetC+Qa9m9n91vndFFlq1saLt86b908c7CZ4uB/rKVPvcaEb1gvMgffIP5/E+bYtXP1YSc5tmZWp45sTw63E5X9CmZiygLymqXlLp272fSqS25cL/0xjgp8Pj2oFma5SvaCYTbtbaJjfNwpv+hcqkijenM8h/WH7UU1BlnK5d3CnCV/saGt37ftMhuR1HinnkZN7iMdf3ZIRqWp+L8aeug28Ir9YtfOMWVZz74yJcJNQGcZrq3+TzfuHT/Q/3mMddpveZK4dPjYbLysvGGrfRaFd2Y8s/V8YgmjvRuG8pyCd3J076jf6NPQ0D35So5E/ZKz6/ERplzLKLxrvyXaB8hDmwJaYrCfausRigvY8KfVGSFYyp9EGwomHbuDDMaxjpX0u497f+3wTkIrpNg7r3SscfUNmq7GINwUWhf3Tt0NEPAH4+PqHi5LbHywT3rj9BcKd+ARJB4YsIG/b1LzDUw+TszWAEluqFGPvO/Z1VzSO07qdmjIUECwjlcYde2m4hdzjxWE2cVZcrWZOKuu3W2PvfeqtfotVlpO/gvaqaKYHffytw0OUVyz24nOabmHgCFguIqd6Z8LCrUbnZvk4d+lrOoCRuSVb5Wv+ibsbgmHiGxsJpKbslCqwsZmmh/WU+mERQuHxl3eko7+XRnw7oorp7IZ4B+rPUZw3ni9tqn9TY4Q9xCy5jmX556x/9ge/eB3ImHeot3j5xiMVn9rJ24fwSd0gpej6OkW9SH/yw1Zu04gcrsZn51Z6iHum+MjfwnY4FEgXbIszKsuHJxQjRsfH5SUqnB1nQOeaosmAqVpJyyAIo3hES1
… [48729 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1888 (bash: ls -la journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/
sed -i 's/2026-12-18 10:58 EST/2026-12-18 11:10 EST/' journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md
sed -i 's/2026-12-18, 11 h 35 HNE/2026-12-18, 11 h 10 HNE/' docs/pilotage/en-cours.md
git add docs/README.md docs/methode/illustrations.md docs/pilotage/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/roadmap-a-moteur.md docs/pilotage/roadmap-b-intelligence.md docs/pilotage/roadmap-n-natif.md docs/pilotage/roadmap-r-lecteur.md docs/pilotage/programme-i.md docs/pilotage/programme-r.md docs/pilotage/manques.md docs/pilotage/references-non-regression.md docs/pilotage/backlog docs/schemas/README.md docs/schemas/backlog-dependances.svg docs/schemas/chantiers-decision.svg docs/archive/roadmap-gantt-2026-11-25.md reports/rapport-interlingua-synthese.md tools/taille_documents.py journal/README.md journal/sessions/MANIFEST.md journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741 journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8
python3 tools/verifie_etat_a_jour.py --index; echo "hook:$?"
git commit -m "Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour" | tail -5
git log --oneline -2) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Validation du commit et calcul de la durée d'une passe complète

- **job_output** `{"job_id": "bash-1888"}`

  ```
create mode 100644 docs/pilotage/roadmap-n-natif.md
 create mode 100644 docs/pilotage/roadmap-r-lecteur.md
 create mode 100644 journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 create mode 100644 journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md
 create mode 100644 journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
ce89e8c64 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "awk '$1 ~ /^porte-/ {s+=$3} END {print \"total 17/12:\", s, \"s =\", s/60, \"min\"}' work/portes/jour-1217/registre.txt; git log --oneline -3; echo '---'; ls work/n2-repin work/palier1-v4 work/n4-analogie 2>/dev/null | head -80", "description": "Check commit, gate duration and experimen … [70 caractères tronqués]`

  ```
total 17/12: 7243 s = 120.717 min
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
ce89e8c64 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
7e0dfafc9 Clôture session e860c41f — rapport de session final (archive)
---
work/n2-repin:
analyse_v4.err
analyse_v4.out
analyse_v4.py
apres-archive.json
apres-archive.log
apres-chantier.json
apres-chantier.log
apres-defaut.json
apres-defaut.log
apres-defaut-propre.code
apres-defaut-propre.json
apres-defaut-propre.log
apres-permutation-identite.json
apres-permutation-identite.log
avant-142m.json
avant-142m.log
avant-defaut.json
avant-defaut.log
porte_n2.py.avant
porte-n2.sh.avant
porte-trois-niveaux.log
test_n1_neural_rsn.log
test-porte-n2-integration.log
test_rsn_noyau.log
toutes-portes-n2.code
toutes-portes-n2.log
v4-calculs.json

work/n4-analogie:
assembler_resultats.py
chaine_34m.sh
chaine_n410.sh
consignes_train_analogie_regen.jsonl
consignes_train_echantillon40.jsonl
consignes_train_n410_analogieA.jsonl
consignes_train_n410_analogieB.jsonl
controle_negatif.py
controles_negatifs.json
eval-base_q28.json
eval-base_q28.log
eval_
… [796 caractères tronqués]
  ```

- **bash** `{"command": "grep -rniE \"référent|referent\" docs/pilotage/backlog docs/pilotage/roadmap*.md reports/README.md tools/*.py 2>/dev/null | head -40; echo '---'; ls reports/ | grep -Ei '^rapport-s|structure|referent|retro' | head -30", "description": "Locate S-program artifacts and referent task", "wor … [57 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:58:| **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types, 56 tests ; 19/19 verdicts `/paragraphes` ; migration `/` faite (324/369 à profondeur) ; rétro-traduction 9/9 | les **référents** ; l'alignement de la rétro-traduction |
docs/pilotage/roadmap.md:82:5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; **L** : la signature
docs/pilotage/roadmap.md:100:  **N4** (consigne courte) ; **A8.3** (défaut ou opt-in) ; **S** (référents, rétro-traduction) ;
tools/profil_langues.py:22:l'apport doit augmenter PRÉFÉRENTIELLEMENT sur les langues faiblement
---
rapport-consolidation-structure-partagee.md
rapport-s065.md
rapport-s4-prechargement-moteur.md
rapport-s-analyseur.md
rapport-s-analyseur-roles.md
rapport-s-arbre-referents.md
rapport-s-banque-partielle.md
rapport-schema-v1.md
rapport-schema-v2-doc.md
rapport-schema-v2.md
rapport-s-clitiques.md
rapport-s-corpus-reel.md
rapport-selection-contenu.md
rapport-semaine-2.json
rapport-semaine-2.md
rapport-semaine.json
rapport-semaine.md
rapport-semantique.md
rapport-session-2026-09-30.md
rapport-sessions-plans.md
rapport-seuil-reseau.md
rapport-s-fait-divers.
… [228 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n4-sft-142m 2>/dev/null | head -40; echo '---'; git log -1 --format=%h -- tools/sft_natif.py; grep -n \"800\\|pas\\|lr\\|temps\" reports/rapport-n4-9-regles-analogues.md | tail -20", "description": "Inspect N4 training workspace and runtime clues", "workdir": "/home/stephane … [35 caractères tronqués]`

  ```
total 4,1G
-rw-r--r--. 1 stephane stephane   95 14 déc 17:56 chaine.log
-rwxr-xr-x. 1 stephane stephane 1,2K 14 déc 17:53 chaine.sh
-rwxr-xr-x. 1 stephane stephane 1,4K 15 déc 11:11 chaine-split-regles.sh
-rwxr-xr-x. 1 stephane stephane 1,1K 15 déc 09:32 chaine-terminateur.sh
-rw-r--r--. 1 stephane stephane 1,6K 15 déc 09:32 consignes_inedites.jsonl
-rw-r--r--. 1 stephane stephane  66K 17 déc 08:51 consignes_train_analogie.jsonl
-rw-r--r--. 1 stephane stephane  47K 15 déc 11:11 consignes_train_regles23.jsonl
-rw-r--r--. 1 stephane stephane 6,1K 15 déc 11:03 critere-v3.log
-rw-r--r--. 1 stephane stephane  12K 14 déc 18:02 eval-base-34m.json
-rw-r--r--. 1 stephane stephane  133 14 déc 18:02 eval-base-34m.log
-rw-r--r--. 1 stephane stephane  12K 14 déc 17:54 eval-base.json
-rw-r--r--. 1 stephane stephane  129 14 déc 17:54 eval-base.log
-rw-r--r--. 1 stephane stephane 3,3K 15 déc 09:32 eval_consignes.py
-rw-r--r--. 1 stephane stephane  13K 17 déc 09:01 eval-fewshot-analogie1200.json
-rw-r--r--. 1 stephane stephane  13K 17 déc 08:55 eval-fewshot-analogie1600.json
-rw-r--r--. 1 stephane stephane  13K 17 déc 08:58 eval-fewshot-analogie400.json
-rw-r--r--. 1 stephane stephane  13K 17 déc 0
… [3583 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation de la première vague de sous-agents

- **bash** `{"command": "ls -l --time-style=long-iso work/n4-analogie/*.log work/n4-sft-142m/*.log 2>/dev/null | head -30; echo '---'; tail -5 work/n4-analogie/sft-n410-analogieA.log 2>/dev/null; head -5 work/n4-analogie/sft-n410-analogieA.log 2>/dev/null; echo '---'; ls -lh work/n4-sft-142m/*.pt 2>/dev/null |  … [135 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane  297 2026-12-17 09:11 work/n4-analogie/eval-base_q28.log
-rw-r--r--. 1 stephane stephane  309 2026-12-17 09:15 work/n4-analogie/eval-q28_analogie1200.log
-rw-r--r--. 1 stephane stephane  310 2026-12-17 09:16 work/n4-analogie/eval-q28_analogie1600.log
-rw-r--r--. 1 stephane stephane  310 2026-12-17 09:14 work/n4-analogie/eval-q28_analogie400.log
-rw-r--r--. 1 stephane stephane  310 2026-12-17 09:15 work/n4-analogie/eval-q28_analogie800.log
-rw-r--r--. 1 stephane stephane  305 2026-12-17 09:20 work/n4-analogie/eval-q28_n410_analogieA.log
-rw-r--r--. 1 stephane stephane  305 2026-12-17 09:22 work/n4-analogie/eval-q28_n410_analogieB.log
-rw-r--r--. 1 stephane stephane  305 2026-12-17 09:13 work/n4-analogie/eval-q28_sft_regles23.log
-rw-r--r--. 1 stephane stephane  309 2026-12-17 09:12 work/n4-analogie/eval-q28_sft_termin.log
-rw-r--r--. 1 stephane stephane  215 2026-12-17 09:24 work/n4-analogie/eval-ref34m_analogie800.log
-rw-r--r--. 1 stephane stephane  671 2026-12-17 09:19 work/n4-analogie/sft-n410-analogieA.log
-rw-r--r--. 1 stephane stephane  671 2026-12-17 09:22 work/n4-analogie/sft-n410-analogieB.log
-rw-r--r--. 1 stephane stephane  670 2026-12-17 
… [2962 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' work/n2-repin/analyse_v4.py 2>/dev/null; echo '---'; grep -rn \"34 M\\|34m\\|34M\" reports/palier1-critere-v4.md reports/rapport-palier1-critere-v4-confirmation.md | head -30; echo '---'; ls -lh work/n2ac 2>/dev/null | head -30; find work -maxdepth 2 -iname '*34m*' -o -in … [162 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""analyse_v4.py — vérifie le critère palier 1 v4 sur les données v3 existantes (sans entraînement)."""
import json, math, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import tools.banc_palier1_critere as bc

bc.VOCAB_V14 = bc.charger_vocab_v14()
bc.VOCAB_50K = set()
analyseur = bc.bl.Heuristique()
d = json.loads((RACINE / "reports/palier1-critere-v3.json").read_text(encoding="utf-8"))
p142 = json.loads((RACINE / "reports/n2-porte-propre-142m.json").read_text(encoding="utf-8"))

def recomp(lignes):
    """Re-mesure les lignes strictes UTF-8 depuis le texte sauvé (pas de GPU)."""
    out = []
    for l in lignes:
        b = l["texte"].encode("utf-8")
        try:
            strict = b.decode("utf-8").encode("utf-8") == b and l["texte"].encode("utf-8") is not None
        except UnicodeDecodeError:
            strict = False
        if "\ufffd" in l["texte"]:
            out.append({"strict": False, "skip": True, "boucle_v3_sauvee": l["boucle_v3"]})
            continue
        m = bc.mesurer_gen(b, analyseur)
        out.append({
            "strict": m["utf8"]["strict"], "v14": m["mots_valides_v14_generat
… [10140 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du statut réel du rechargement 34 M RoPE

- **bash** `{"command": "sed -n '1,120p' reports/rapport-palier1-critere-v4-confirmation.md; echo '---'; ls -l --time-style=long-iso reports/palier1-critere-v4-confirmation.* reports/rapport-palier1-critere-v4-confirmation.md reports/palier1-critere-v4.* 2>/dev/null", "description": "Read palier 1 v4 confirmati … [88 caractères tronqués]`

  ```
# N — confirmation du critère palier 1 v4 : q28 et 142 M RoPE **refusés en A**, B échoue (2,6835 > 2,5), palier 1 **NON validé**

> **Ligne de roadmap** : **N** (le palier 1) · **Date** : 2026-12-17 · **Statut** : confirmation exécutée
> sur les 5 graines pré-enregistrées (2 026, 2 718, 31 415, 1 618, 4 242), sans entraînement.
> **Verdict** : ❌ **le palier 1 reste NON validé**.
> **A (génération) v4** : aucun candidat ne passe les 25 sorties. **q28 base refusé** (R1 UTF-8
> **24/25** — une troncature à 200 o au milieu d'un caractère, 0 octet de remplacement — et R3
> **trigrammes max 4 > 3** ; boucles 2/25 = 8 % ≤ 10 %, V14 0,6786 et GV min 4/5 conformes).
> **`142m_rope_8k` refusé** (R1 25/25 et R4 min 4/5 conformes, mais R2 V14 **0,1139** et R3
> **13/25 = 52 % de boucles, trigrammes max 60** : générations dégradées, chiffres/zéros en boucle).
> **Noté 73 M refusé** (R1, R3, R4), **34 M refusé** (R2 ; 0,0586 avec le chargeur absolu v3,
> **0,0920 avec le chargeur RoPE correct** — les deux échouent), **aléatoire et unigramme refusés**
> (R1/R2). **La falsification n° 3 de v4 est déclenchée** : q28 échoue A sur les nouvelles graines,
> et pas seulement par l'artefact de troncature
… [8450 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage des tâches S (référents) et L (signature V14 multilingue)

- **bash** `{"command": "sed -n '1,120p' reports/rapport-s-arbre-referents.md 2>/dev/null; echo '---'; sed -n '1,100p' reports/rapport-s-limites-v6.md 2>/dev/null; echo '---'; ls tools/ | grep -Ei 'structure|arbre|referent|s_|coloration|paragraphe' | head -40", "description": "Read S referent report and locate  … [71 caractères tronqués]`

  ```
# S — L'arbre a une profondeur et les référents sont proposés : 99 candidats à ≥3, 294/371 formes

> **Ligne de roadmap** : S · **Date** : 2026-11-03 · **Verdict** : la validation humaine s'était
> arrêtée sur deux manques — « il manque trop souvent de profondeur » et « les référents ne
> semblent pas résolus avant que je tranche ». Le cycle les traite : l'arbre a maintenant un
> **père** et une **profondeur** réelle (**99 candidats sur 359** atteignent la profondeur 3 ou
> plus, contre **277 sur 369** bloqués à 1 avant), et `referents()` propose un antécédent pour
> **294 des 371 formes** pronominales/possessives des 207 phrases ; les **77** qui restent sont
> ceux qui demandent le **contexte d'un paragraphe**. L'exemple complet, en SVG, est
> [`docs/schemas/arbre-referents.svg`](../docs/schemas/arbre-referents.svg).

## Le problème, tel que l'humain l'a posé

La banque de 200 phrases réelles s'est arrêtée après 142 verdicts : les candidats s'affichent
comme une liste de segments plats, et rien ne dit à quoi renvoient « elle », « son » ou « lui »
avant que le valideur tranche. Le chiffre donnait raison à l'humain : 277 candidats sur 369
avaient une profondeur maximale de 1, et l'o
… [12100 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/lexique_v14.py 2>/dev/null; echo '---'; ls -lh data/ | head -40; echo '---'; find data work -maxdepth 2 -iname '*udhr*' -o -iname '*21*lang*' -o -iname '*corpus_commun*' 2>/dev/null | head -40", "description": "Inspect V14 lexicon tool and language corpora", "workd … [55 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.

POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
n'est pas un instrument : c'est un fichier. Ce module le range :

  FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
          (format, version, sha256 du npz, provenance, évaluation).
  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
  CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.

SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.

USAGE.
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
  python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
  python3 tools/lexique_v14.py --autotest
"""
from __future__ import annotations

import argparse, base64, hashlib, json, pathlib, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇
… [7350 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/a62_routage_appris.py; echo '---'; grep -n \"drvm\\|manifest\\|q4\\|f32\\|float\\|expert\" tools/a62_routage_appris.py | head -50", "description": "Inspect A6.2 routing tool format and model loading", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""a62_routage_appris.py — A6.2 : mesurer un routage appris AVEC le coût de flux.

POURQUOI CE FICHIER. Le flux d'experts est le joint dominant d'un MoE (A6.2 :
1,097 Go/jeton sur le 30B, dérivé puis compté ; 210,6 Go par passe de 192 jetons).
La question de ce chantier n'est pas « le routeur existant est-il bon ? » mais
« une politique de routage APPRISE, à partir de features d'entrée, réduit-elle
le flux (experts routés par jeton) tout en gardant la qualité ? ».

DISPOSITIF LOCAL RÉALISTE (aucun 137 Go lu) :
  * modèle `work/n2h/base-propre.drvm` (DRVM v0 `drave-n0`, 11,8 M paramètres,
    47,28 Mo, 6 blocs, d_model 224, 8 experts, top-2, fenêtre 256, bytes) ;
  * corpus réel `data/corpus_en_val.txt` (2 032 162 o), fenêtres de 128 octets,
    trois tranches DISJOINTES train / dev / test (offsets 0 / 10 000 / 20 000) ;
  * pour chaque jeton et chaque bloc, on collecte l'état d'entrée du routeur
    (sortie de LayerNorm avant FFN, 224 dims), les logits du routeur existant,
    son top-2 (oracle), l'octet courant et la position ;
  * politiques linéaires par bloc (softmax 8 classes, distillation des logits
    du routeur existant), deux jeux de features :
    
… [6301 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' work/n4-analogie/chaine_n410.sh; echo '---'; head -30 work/n4-analogie/eval-q28_n410_analogieA.log; echo '---'; sed -n '1,80p' tools/sft_natif.py", "description": "Inspect N4 chain scripts and SFT tool", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# N4.10 analogie de casse : 2 runs (variante A « Écris en … », B « Mets en … »), GPU1.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1
D=work/n4-sft-142m
OUT=work/n4-analogie
JEUX="--jeu val40=data/consignes_val.jsonl --jeu train40=$OUT/consignes_train_echantillon40.jsonl --jeu inedites=$D/consignes_inedites.jsonl --jeu vues_mots_tenus=$D/eval_regles_vues_mots_tenus.jsonl --jeu tenues_mots_tenus=$D/eval_regles_tenues_mots_tenus.jsonl --jeu vues_mots_vus=$D/eval_regles_vues_mots_vus.jsonl --jeu tenues_mots_vus=$D/eval_regles_tenues_mots_vus.jsonl"
for v in A B; do
  echo "=== train $v $(date '+%F %T') ==="
  ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt \
    --data "$OUT/consignes_train_n410_analogie$v.jsonl" \
    --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
    --sortie "$OUT/q28-n410-analogie$v.pt" > "$OUT/sft-n410-analogie$v.log" 2>&1
  echo "train $v code $? $(date '+%F %T')"
  tail -12 "$OUT/sft-n410-analogie$v.log"
  ~/gpu-env/bin/python "$D/eval_split.py" --modele "$OUT/q28-n410-analogie$v.pt" --device cuda $JEUX \
    --sortie "$OUT/eval-q28_n410_analogie$v.json"
… [3660 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification rapide de la faisabilité d'une tâche S et du corpus N4

- **bash** `{"command": "ls tools/structures 2>/dev/null | head -40; echo '---'; wc -l data/consignes_train.jsonl data/consignes_val.jsonl work/n4-sft-142m/consignes_inedites.jsonl work/n4-sft-142m/eval_regles_*.jsonl 2>/dev/null; echo '---'; head -3 data/consignes_train.jsonl; head -2 work/n4-sft-142m/eval_reg … [241 caractères tronqués]`

  ```
arbre_svg.py
candidats_corpus.py
construire_donnees.py
donnees
exporter_corpus.py
generateur.py
gold-retro-traduction.json
llm.py
mesure_analyseur.py
mesure_arbre.py
mesure_corpus.py
__pycache__
README.md
regenerer_banque.py
retro_traduction.py
serveur.py
static
tests
verifier_corpus.py
---
  2000 data/consignes_train.jsonl
    40 data/consignes_val.jsonl
    20 work/n4-sft-142m/consignes_inedites.jsonl
    20 work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl
    98 work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl
    20 work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl
    98 work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl
  2296 total
---
{"q": "Répète : canard", "r": "canard"}
{"q": "Mets en majuscules : lait", "r": "LAIT"}
{"q": "Écris deux fois : mouton", "r": "mouton mouton"}
{"q": "Mets en majuscules : désert", "r": "DÉSERT"}
{"q": "Mets en minuscules : DÉSERT", "r": "désert"}
---
test_a62_routage_appris.py
test_consignes_analogie.py
  ```

- **bash** `{"command": "find work -maxdepth 2 -iname '*udhr*' -o -iname '*corpus*commun*' -o -iname '*21*' 2>/dev/null | head -40; echo '---'; ls data/udhr | head -40; echo '---'; sed -n '1,80p' tools/corpus_commun.py", "description": "Check data for multilingual V14 signature task", "workdir": "/home/stephane … [35 caractères tronqués]`

  ```
work/n2k/base-fr21.log
work/n2k/base-fr21.pt
work/n2k/base-fr21.drvm
work/n2k/base-fr21.pt.json
work/n2k/eval-fr21.json
work/n2k/base-multi-21m.log
work/n2k/base-multi-21m.pt
work/n2k/base-multi-21m.drvm
work/n2k/base-multi-21m.pt.json
work/n2k/eval-multi-21m.json
work/n2ac/cap2165.out
work/n2ac/cap-2165m-512.log
work/n2ac/cap-2165m-512.pt
work/n2ac/cap-2165m-512.drvm
work/n2ac/cap-2165m-512.pt.json
work/n2ac/cap-2165m-128.log
work/n2ac/cap-2165m-128.pt
work/n2ac/cap-2165m-128.drvm
work/n2ac/cap-2165m-128.pt.json
work/n2ac/eval-cap-2165m-512.json
work/n2ac/eval-cap-2165m-128.json
work/n2ac/propre-2165m-512z.log
work/n2ac/propre-2165m-512z.pt
work/n2ac/propre-2165m-512z.drvm
work/n2ac/propre-2165m-512z.pt.json
work/n2ac/eval-propre-2165m-512z-val.json
work/portes/roue-1121-0410
work/portes/nuit-1213
work/portes/nuit-1213b
work/portes/jour-1215
work/portes/rsn-n3-1215
work/portes/soir-1215
work/portes/lancer_passe_1217.sh
work/portes/lancer_passe_1217.pid
work/portes/lancer_passe_1217.out
work/portes/jour-1217
work/portes/jour-1217.log
work/portes/jour-1217.done
work/portes/final-1217.log
work/portes/final-1217
---
articles.jsonl
articles_propres.jsonl
_eng.txt
familles
_fra.txt
gene
… [3030 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la vague 1 : A6.2 quant, N4 couverture, audit documentaire

- **subagent** `{"description": "A6.2 porte ÷10 quantification flux", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mesuré ou blocage nommé.\n\nOBJECTIF : sur A6.2 (routage MoE local), tester si le coût de flux peut atteindre la porte … [2637 caractères tronqués]`
- **subagent** `{"description": "N4 couverture règles couverture", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mesuré ou blocage nommé.\n\nOBJECTIF : sur N4 (consigne courte), clore la question « couvrir chaque règle à l'entraînemen … [3032 caractères tronqués]`
- **subagent** `{"description": "Audit cohérence docs vivants", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.\n\nOBJECTIF : auditer les documents vivants hors pilotage mis à jour, corriger uniquement les faits manifestement périmés/contr … [2878 caractères tronqués]`

  ```
started subagent 0eeb6148-b5c7-4dcb-b086-9a823a153109
  ```


  ```
started subagent 21c78ae0-fc27-47ac-90e8-72987dbdc92f
  ```


  ```
started subagent 29c6617f-51ff-48d6-88d5-bd48e15cad17
  ```

### 🤖 Assistant

⏵ Exploration d'une seconde vague (V14 multilingue, OCR brut) pendant la vague 1

- **bash** `{"command": "date; sed -n '1,100p' tools/dhatu_v14.py; echo '---'; sed -n '1,80p' reports/rapport-corpus-commun.md 2>/dev/null; echo '---'; head -3 data/udhr/langues.jsonl; wc -l data/udhr/langues.jsonl data/udhr/articles_propres.jsonl", "description": "Inspect V14 and UDHR corpus feasibility", "wor … [57 caractères tronqués]`

  ```
ven 18 déc 2026 11:12:21 EST
#!/usr/bin/env python3
"""dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).

POURQUOI. Drave sait signer un texte en atomes V14 (le décomposeur de Panini) et, séparément,
compter les 7 opérateurs informationnels de Panini-FS (COMM, ITER, TRANS, DECIDE, LOCATE, GROUP,
SEQ) sur des listes de mots. Les deux vocabulaires prétendent décrire la même matière —
l'information d'un texte — sans qu'aucun pont n'ait été mesuré. Ce script mesure le pont :
chaque atome V14 est affecté A PRIORI à un dhātu (une table déclarée, 14 → 7), puis on vérifie
mot par mot si le dhātu prédit par l'atome est bien celui que le mot déclenche dans les listes.

LE DISPOSITIF. Pour chaque mot de contenu du texte :
  - le décomposeur donne son atome dominant et sa confiance (source « lexicon » seulement —
    un atome deviné par le repli morphologique n'est pas une certitude) ;
  - les listes de dhātu donnent l'ensemble des dhātu que ce mot déclenche ;
  - le mot est un SUCCÈS si le dhātu prédit par la table appartient à cet ensemble.
La statistique est le taux de succès sur tous les mots observables. Le hasard est simulé par
permutation de la table (l
… [10927 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' work/portes/lancer_passe_1217.sh 2>/dev/null; echo '---'; grep -rn \"34 M\\|34M\\|RoPE\" docs/pilotage/backlog/N2-distillation.md docs/pilotage/en-cours.md docs/pilotage/roadmap*.md docs/pilotage/backlog/dependances.md | head -20; echo '---'; grep -rn \"OCR bruts\\|texte … [243 caractères tronqués]`

  ```
#!/bin/bash
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
mkdir -p work/portes/jour-1217
( while true; do python3 /tmp/refresh_hb.py >/dev/null 2>&1 || true; sleep 300; done ) &
HB=$!
JOURNAUX=work/portes/jour-1217 bash tools/toutes-les-portes.sh > work/portes/jour-1217.log 2>&1
RC=$?
kill $HB 2>/dev/null || true
echo "rc=$RC fin=$(date '+%F %T')" > work/portes/jour-1217.done
echo "passe terminée rc=$RC $(date '+%F %T')"
---
docs/pilotage/backlog/N2-distillation.md:12:La **hiérarchie** (l'état de section) a été **écartée** : R11 ne la retient pas. Le levier mesuré le **03/11** est la **fenêtre entraînée** (RoPE) — 1 024 est la recette de production.
docs/pilotage/backlog/N2-distillation.md:44:(init `work/nuit-26-11/q28.pt`, RoPE 512, 8 000 pas, lr 1e-4) donne **2,6835** val / **2,7368**
docs/pilotage/backlog/N2-distillation.md:46:2,9612**, **142 M lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M init palier 1
docs/pilotage/en-cours.md:45:- **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; critère v4 : aucun candidat ne passe A, B échoue → **palier 1 non validé** ; 34 
… [5172 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ | grep -Ei 'ocr|scan|campagne' | head -30; echo '---'; ls -lh work/ocr* work/n6-7-ocr-fr data/corpus_ocr* 2>/dev/null | head -60; echo '---'; grep -n \"OCR\\|texte brut\" reports/rapport-n6-7-ocr-fr.md | head -30", "description": "Check OCR campaign tools and data availability … [64 caractères tronqués]`

  ```
campagne-benefices.sh
campagne_synthese.py
detecte_scans_pdf.py
etat_ocr.py
graphe_document_ocr.py
installer_ocr.sh
mesurer_ocr.py
mesurer_pont_ocr_fr.py
mesurer_scans.py
nettoyer_scan.py
ocr_pdf.py
ocr_scans.py
ocr_termes.py
porte-ocr-scans.sh
porte-ocr.sh
simuler_scan.py
suivi_campagne.sh
table_campagne.py
verifier_ocr.py
---
-rw-r--r--. 1 stephane stephane  413  1 déc 12:03 work/ocr-echantillon.log
-rw-r--r--. 1 stephane stephane 1,4K  1 déc 11:52 work/ocr_echantillon.py

data/corpus_ocr:
total 15M
-rw-r--r--. 1 stephane stephane    0  1 nov 20:45 test.txt
-rw-r--r--. 1 stephane stephane  14M  2 nov 04:44 train.txt
-rw-r--r--. 1 stephane stephane 913K  2 nov 05:07 val.txt

data/corpus_ocr_cegep:
total 4,3M
-rw-r--r--. 1 stephane stephane  11K  4 nov 16:15 test.txt
-rw-r--r--. 1 stephane stephane 4,3M  4 nov 16:15 train.txt
-rw-r--r--. 1 stephane stephane  13K  4 nov 16:15 val.txt

data/corpus_ocr_cegep_avant_micro:
total 4,0M
-rw-r--r--. 1 stephane stephane  11K  2 nov 18:33 test.txt
-rw-r--r--. 1 stephane stephane 3,9M  2 nov 18:33 train.txt
-rw-r--r--. 1 stephane stephane  13K  2 nov 18:33 val.txt

data/corpus_ocr_cegep_micro:
total 348K
-rw-r--r--. 1 stephane stephane    0  2
… [5113 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Évaluation des tâches candidates pour la vague 2

- **bash** `{"command": "sed -n '1,80p' tools/ocr_scans.py; echo '---'; head -2 work/dossier-vivant/ocr-index.jsonl 2>/dev/null; wc -l work/dossier-vivant/ocr-index.jsonl 2>/dev/null; echo '---'; sed -n '1,100p' tools/porte-n6.7? 2>/dev/null || true; ls tools/porte-*.sh | grep -Ei 'ocr|n67|brut'", "description" … [123 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""ocr_scans.py — la campagne OCR des scans du dossier vivant.

POURQUOI. Le run des 17 537 documents a laissé 1 232 « texte vide (scan ?) » : des PDF dont les
pages sont des images (pdfinfo rend leurs pages), et 166 PDF corrompus (pas de Pages, exclus). Ce
script prend les vrais scans, océrise leurs pages avec tesseract 5.5.4 (installé sans root dans
work/ocr/root), signe le texte (la RSN : le lexique pour le français, le décomposeur pour l'anglais),
écrit un index dédié, affiche l'ETA à chaque document et reprend là où il s'est arrêté.

LE DISPOSITIF. L'index `work/dossier-vivant/index.jsonl` (les « texte vide ») ; `pdfinfo` (les
pages) ; `pdftoppm` (les images, 150 dpi) ; `tesseract` (le texte, fra+eng) ; le signataire du CLI ;
`work/dossier-vivant/ocr-index.jsonl` ; `work/dossier-vivant/rsn-ocr/` ; l'ETA ; la reprise.

USAGE.
  python3 tools/ocr_scans.py --limite 2        # l'essai
  python3 tools/ocr_scans.py                   # la campagne (les 794 scans, 15–25 h)
"""
from __future__ import annotations

import argparse, glob, json, os, pathlib, subprocess, sys, time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
… [2348 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' reports/rapport-a83-defaut.md 2>/dev/null; echo '---'; grep -rn \"DRAVE_PERTE_MAX\\|choisir_avec_perte\\|A8.3\" tools/*.py tools/porte-*.sh | head -30; echo '---'; sed -n '1,100p' docs/pilotage/backlog/A8.3-defaut.md", "description": "Inspect A8.3 default decision task r … [75 caractères tronqués]`

  ```
# A8.3 — le défaut place+perte n'est pas neutre : les portes épinglées bougent de −5,9 % à +19,5 %

> **Ligne de roadmap** : A8.3 (et A8.0) · **Date** : 2026-10-29 · **Verdict** : ❌ **le
> passage par défaut est refusé, chiffres en main** — la règle place+perte déplace la PPL
> des portes épinglées de **−5,9 %** (flux mode 0, budget 1 %) à **+19,5 %** (flux mode 3,
> budget 10 %). Elle **reste opt-in** ; ce qui manque n'est pas une porte, c'est un
> **régime** de référence.
>
> **Dispositif** : `DRAVE_PERTE_MAX` (budget en %) sur les portes déjà épinglées par A8.0 ;
> trois budgets — **0,001 %** (aucune couche ne passe en int8), **1 %** (le défaut prévu),
> **10 %** (toutes les couches) ; CPU/GPU comme les portes ; JSON
> [`a83-defaut.json`](a83-defaut.json) ; porte
> [`porte-flux.sh`](../tools/porte-flux.sh) et [`porte-pont.sh`](../tools/porte-pont.sh).

## La question

A8.0 a épinglé deux portes qui mesurent une PPL (flux **61,9920 / 60,8135**, pont
**113,0068**). A8.3 demandait : la règle **place et perte** peut-elle devenir le **défaut** ?
La réponse devait être oui si les portes épinglées ne bougeaient pas. Elles bougent.

## Ce qui est mesuré

| budget `DRAVE_PERTE_MAX` | flu
… [7196 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/structures/retro_traduction.py 2>/dev/null; echo '---'; sed -n '1,80p' tools/structures/README.md 2>/dev/null; echo '---'; grep -rn \"rétro-traduction\\|retro\" reports/README.md docs/pilotage/backlog docs/pilotage/roadmap*.md | head -20", "description": "Inspect r … [105 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""retro_traduction.py — la rétro-traduction : le français → l'anglais, et les référents qui reviennent.

POURQUOI. Le 03/11, les trois premiers paragraphes ont montré que la **traduction** est un lecteur
indépendant qui résout les référents pour traduire (a001-a003 : 14/14 confirmés). L'état de S du
06/11 a mesuré ce qui manquait : **0/9** paragraphe, **0 script**, **0 mesure**. Ce fichier est le
script, et la mesure est le **retour** : pour chaque anaphore du français, la forme anglaise que
rend la traduction, comparée à la forme de la **source** (l'original de Carroll) — même **classe**
(personne / objet / réflexif), ou pas.

Usage :
  source ~/.bashrc && python3 tools/structures/retro_traduction.py --json reports/retro-traduction.json
  python3 tools/structures/retro_traduction.py --sans-api   # le témoin : aucune traduction
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE))
import generateur  # noqa: E402

PARAGRAPHES = RACINE / "donnees" / "paragraphes.json"
MODELE = "deepseek-flash"
URL =
… [10318 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage d'une tâche de seconde vague sur N6.6f/v14 ou N1

- **bash** `{"command": "grep -rln \"v14\" reports/rapport-*.md | head -25; echo '---'; grep -rn \"audit\\|checkpoint\\|adaptateur\\|calibration\\|lexique\" docs/pilotage/roadmap-n-natif.md reports/rapport-rsn-preuve*.md reports/rapport-chef-v14*.md 2>/dev/null | head -50", "description": "Find v14 audit detail … [84 caractères tronqués]`

  ```
reports/rapport-banc-trois-mondes.md
reports/rapport-bilan-chantier.md
reports/rapport-bilan-exploitable.md
reports/rapport-chef-v14-3b.md
reports/rapport-chef-v14-lectures.md
reports/rapport-chef-v14.md
reports/rapport-chef-v14-mlp.md
reports/rapport-chef-v14-mots.md
reports/rapport-composition-sens.md
reports/rapport-corpus-palier1.md
reports/rapport-corpus-wikipedia.md
reports/rapport-corpus-wiki-texte.md
reports/rapport-dossier-vivant.md
reports/rapport-flou-calibration.md
reports/rapport-genealogie-deux-faces.md
reports/rapport-inventaire-panini.md
reports/rapport-journee-17-12-autonomie.md
reports/rapport-lexique-consolide.md
reports/rapport-lexique-de.md
reports/rapport-livres-paralleles.md
reports/rapport-n2-anglais.md
reports/rapport-n6-7-ocr-fr.md
reports/rapport-nuit-palier1-110k.md
reports/rapport-palier1-resumes.md
reports/rapport-panini-manifeste.md
---
docs/pilotage/roadmap-n-natif.md:7:> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 audit et **N6.7** texte brut ;
docs/pilotage/roadmap-n-natif.md:18:| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28
… [9093 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,130p' tools/n1_neural_decode.py; echo '---'; sed -n '1,100p' reports/rapport-n1-neural-decode.md; echo '---'; sed -n '1,90p' tools/n1_neural_naturel.py", "description": "Inspect N1 neural decoding and training tooling", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrin … [4 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""n1_neural_decode.py — décodage structuré du N1 neural (grammaire RSN1).

La sortie attendue est `RSN1|role=forme>cible;...\\n` (voir tools/n1_neural_rsn.py).
Ici :
  - un automate d'états valide les préfixes et fournit le masque des octets autorisés ;
  - `greedy_contraint` force la grammaire à chaque pas ;
  - `beam` explore plusieurs sorties valides et choisit la meilleure score log-prob ;
  - `evaluer` compare greedy standard / contraint / beam (exact, parse, F1 des faits).
La grammaire impose la SYNTAXE, pas le contenu sémantique : elle garantit une sortie
parsable et évite les sorties tronquées/malformées ; l'exact ne peut progresser que si
le modèle préfère une meilleure suite valide.

CLI :
  ~/gpu-env/bin/python tools/n1_neural_decode.py --modele M.pt --data D.jsonl \\
      --mode contraint --limite 61 --json out.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

PREFIXE = b"RSN1|"
# états : ("prefixe", i) | ("role", n) | ("forme", n) | ("cible", n) | ("fin", None)
… [9548 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n1-neural/ckpt 2>/dev/null | tail -20; echo '---'; ls -lh work/n1-neural/evals 2>/dev/null | tail -20; echo '---'; tail -20 work/n1-neural/nuit.log 2>/dev/null", "description": "Check N1 checkpoints and evaluation artifacts", "workdir": "/home/stephane/Data13TB/stephane/GitH … [12 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 542M 16 déc 12:20 q28_nat_grand_mix_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 12:20 q28_nat_grand_mix_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 14:16 q28_nat_grand_mix_lr1e4_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 14:16 q28_nat_grand_mix_lr1e4_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 11:04 q28_nat_mix_lr5e5_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 11:04 q28_nat_mix_lr5e5_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 15 déc 19:55 q28_qa_grand_l1_8000.pt
-rw-r--r--. 1 stephane stephane 4,9K 15 déc 19:55 q28_qa_grand_l1_8000.pt.json
-rw-r--r--. 1 stephane stephane 542M 15 déc 19:43 q28_qa_l1_4000.pt
-rw-r--r--. 1 stephane stephane 2,6K 15 déc 19:43 q28_qa_l1_4000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 13:02 q28_reel_mix_lr5e5_8000.pt
-rw-r--r--. 1 stephane stephane 4,9K 16 déc 13:02 q28_reel_mix_lr5e5_8000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 12:55 q28_reel_only_lr5e5_8000.pt
-rw-r--r--. 1 stephane stephane 4,9K 16 déc 12:55 q28_reel_only_lr5e5_8000.pt.json
-rw-r--r--. 1 stephane stephane 542M 15 déc 22:53 q28_riche_l1_8000.pt
-rw-r--r--. 1 stephane ste
… [3072 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation de la vague 2 (chef v14 sérialisé) pendant que la vague 1 tourne

- **bash** `{"command": "sed -n '139,195p' reports/rapport-rsn-preuve.md; echo '---'; sed -n '1,120p' tools/chef_v14_mlp_torch.py; echo '---'; ls -lh work/n6-6f-preuve 2>/dev/null; ls -lh work/n6-6f-preuve/* 2>/dev/null | head -30", "description": "Inspect v14 checkpoint serialization task context", "workdir":  … [50 caractères tronqués]`

  ```
## 5. Ce qui reste pour le chef `v14` (audit N6.3b3 / chef-v14*)

**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,
`meta.json`), la cible V14 française (`tools/v14_francais.py`, `reports/v14-lexique-fr.json`),
les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;
`etats-2k.npz`, `paire-30k.json`) et du 3B (`work/sonde-3b/z_*`, `Y14_atomes.npy`), et les
scripts de banc (`tools/chef_v14.py`, `chef_v14_lectures.py`, `chef_v14_mlp.py`,
`chef_v14_mlp_torch.py`, `chef_v14_mots.py`, `chef_v14_3b.py`, `etats_mots.py`).

**Ce que les mesures disent (ne pas intégrer aujourd'hui)** :

| banc | résultat | conséquence |
|---|---|---|
| N6.3b3 (MLP numpy, lecture `mots`, 5 folds) | MRR 0,0193 ± 0,0037, corr **−0,006** ; nul 0,0175 | négatif, artefact de réglage |
| N6.3b3bis (MLP torch, dropout + arrêt précoce) | MRR 0,0209 ± 0,0029, corr **+0,088** ; nul 0,0168 | signal réel mais **sous le lexique** (0,0262, corr +0,162) |
| N6.3b4 (chef par mot + attention) | corr +0,078 / +0,068 ; nul MRR 0,0285 | la localité n'ajoute pas ; le MRR seul ment |
| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ;
… [12587 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' tools/etats_mots.py; echo '---'; sed -n '1,80p' tools/ecart_natif_nipada.py", "description": "Inspect word-end adapter and native state scripts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""etats_mots.py — N6.3b4 : les états PAR MOT du natif (la lecture locale, pas la moyenne).

POURQUOI. Toutes les lectures testées (moyenne, dernière, max, fin de mot moyennée) sont des
**poolings** : elles écrasent les mots. Or un atome V14 est porté par un **mot** — la moyenne dilue.
Ce script sauve, pour chaque paire, l'état du natif à la **fin de chaque mot** (le dernier octet
avant un séparateur) : une matrice `(mots, 384)` par paire, aplatie avec des offsets. C'est l'entrée
du chef par token (N6.3b4) : un mot → 14 atomes, la paire = la somme des mots.

SORTIE. `work/nuit-27-11/etats-mots.npz` : `X` (mots × 384), `offsets` (paires + 1), `Y` (paires × 14),
et `etats-mots.docs.json` (les mots de chaque paire).

USAGE.
  python3 tools/etats_mots.py --paires 2000
"""
from __future__ import annotations

import argparse, json, pathlib, random, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.v14_francais import mots_fr
from tools.sonde_atomes import charger_decomposeur, signature_v14

SEPARATEURS = b" .,;:!?\n\t-'\"()"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
… [4984 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du statut 34 M RoPE (déjà rechargé et refusé en v4)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path, pairs):\n    p=pathlib.Path(path); t=p.read_text(); o=t\n    for a,b in pairs:\n        if a not in t: print('MISS',path,a[:60])\n        t=t.replace(a,b)\n    if t!=o: p.write_text(t)\n\nrep('docs/pilotage/en-cours.md', [\n(\"critère v4 : … [1912 caractères tronqués]`

  ```
docs/pilotage/backlog/dependances.md:52:| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la recette | porte propre **2,6835** (reste 0,1835) ; palier 1 v4 non validé ; 34 M RoPE évalué (refusé R2) |
docs/pilotage/roadmap-n-natif.md:19:| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **porte propre ouverte** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5) ; porte propre **2,6835** re-pinnée 142 M RoPE (test 2,7368, manque **0,1835** ; archive 2,7856) ; contrôle aléatoire 2,9612, lr 2e-4 2,8170 ; N2.ac 3,49/6,03/8,34 ; anglais seul et capacité paient, multilingue dilue ; canal revit à 34,3 M (3,53 sur 2 graines) ; erratum 04/11 : la distillation ne gagne rien à parité stricte ; plongement : sonde ridge .74 texte→RSN / .57 question→fait, contrôles au hasard, pas d'intégration | **palier 1 v4** : **aucun candidat ne passe A** (q28 R1/R3, 142m R2/R3), B échoue → **non validé** ; reste **0,1835** ; **34 M RoPE** évalué en confirmation (refusé R2 0,0920, verdict inchangé ; fiches [`repin`](../../reports/rapport-porte-n2-repin.md) · [`v4`](../../reports/palier1-critere-v4.md) · [`confirmation`](../../
… [1026 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement d'un 4e sous-agent : sérialisation du chef v14 (pièce manquante N6.6f)

- **subagent** `{"description": "N6.6f série checkpoint chef v14", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 60 min, contexte léger.\n\nOBJECTIF : avancer N6.6f « v14 audit seulement » en réalisant la **pièce manquante n°1** du rapport `reports/rapport-rsn- … [2542 caractères tronqués]`

  ```
started subagent 412fbc00-0c63-45a4-80a8-224bc199174a
  ```

### 🤖 Assistant

⏵ Préparation du script de passe complète avec rafraîchissement du heartbeat

- **bash** `{"command": "ls -l /tmp/refresh_hb.py 2>/dev/null && cat /tmp/refresh_hb.py 2>/dev/null; echo '---'; grep -n \"PERIME\\|perim\\|age >\\|age >\\|minutes\\|seuil\" tools/sessions.py | head -20; sed -n '170,215p' tools/sessions.py", "description": "Inspect heartbeat refresh and staleness threshold", "w … [59 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 325 15 déc 11:26 /tmp/refresh_hb.py
from pathlib import Path
import re, datetime
p=Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md')
t=p.read_text()
now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M EST')
t=re.sub(r"- \*\*Heartbeat\*\* : .*", f"- **Heartbeat** : {now}", t)
p.write_text(t)
---
63:    for alias, cible in (("role", "rôle"), ("perimetre", "périmètre"),
83:    return {"id": sid, "chemin": chemin, "champs": champs, "perimetre": per,
200:            commun = sorted(set(a["perimetre"]) & set(b["perimetre"]))
230:        per = ", ".join(p["perimetre"]) or "—"
def verifier(racine: Path, strict: bool = False) -> tuple[list[str], list[str]]:
    erreurs: list[str] = []
    avertissements: list[str] = []
    plans = decouvrir(racine)
    actifs = [p for p in plans if p["etat"] in ACTIFS]
    claims = sessions_avec_claim(racine)
    vus: dict[str, str] = {}
    for p in plans:
        manquants = [c for c in CHAMPS if c not in p["champs"]]
        if manquants:
            erreurs.append(f"{p['chemin']} : champ(s) manquant(s) — {', '.join(manquants)}")
        if p["etat"] not 
… [1927 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | head -30; echo '---'; date", "description": "Check working tree and time", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
---
ven 18 déc 2026 11:14:02 EST
  ```

- **bash** `{"command": "grep -n \"PEREMPTION_MIN\" tools/sessions.py; mkdir -p work/portes; cat > /tmp/refresh_hb_40e0ebff.py <<'PY'\nfrom pathlib import Path\nimport re, datetime\np=Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md')\nt=p.read_ … [974 caractères tronqués]`

  ```
40:PEREMPTION_MIN = 45
192:        if a["age"] is not None and a["age"] > PEREMPTION_MIN:
229:        marque = "⏰" if p["age"] is not None and p["age"] > PEREMPTION_MIN and p["etat"] in ACTIFS else " "
-rwxr-xr-x. 1 stephane stephane 541 18 déc 11:14 work/lancer_passe_18_12.sh
  ```

### 🤖 Assistant

⏵ Point d'étape sur les sous-agents en cours

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

### 🤖 Assistant

⏵ Exploration de deux pistes pour la vague 2 (B13 T132/T133, OCR brut)

- **bash** `{"command": "grep -rn \"T132\\|T133\\|132\\|133\" docs/pilotage/backlog/B13* reports/README.md reports/rapport-*B13* 2>/dev/null | head -40; echo '---'; ls tools/ | grep -Ei 'B13|pensee|t132|t133|moteur_pensee' | head -30; ls reports/ | grep -Ei 'B13|pensee|t132|t133' | head -30", "description": "Lo … [100 caractères tronqués]`

  ```
---
moteur_pensee.py
operateur_pensee.py
pas_de_pensee_contracte.py
pas_de_pensee_corrige.py
pas_de_pensee_mlp.py
pas_de_pensee_non_lineaire.py
pas_de_pensee.py
pas_de_pensee_recurrent.py
pensee
pensee_multilingue.py
pensee_silencieuse.py
b13-porte-134.json
b13-porte-138.json
b13-porte-140.json
native-pensee.json
pas-de-pensee-14b.json
pas-de-pensee-7b.json
pas-de-pensee-contracte-3b.json
pas-de-pensee-contracte-7b.json
pas-de-pensee-corrige-14b.json
pas-de-pensee-corrige-3b.json
pas-de-pensee-corrige-7b.json
pas-de-pensee-corrige-large.json
pas-de-pensee.json
pas-de-pensee-mlp-18.json
pas-de-pensee-mlp-6.json
pas-de-pensee-non-lineaire-3b.json
pas-de-pensee-non-lineaire-large.json
pas-de-pensee-recurrent.json
pensee-absents.json
pensee-ac3-alphabeta.json
pensee-adaptive.json
pensee-aleatoire.json
pensee-alternance.json
pensee-anaphore-103.json
pensee-anaphore-68.json
pensee-anaphore-bilan.json
pensee-anaphore-chaines.json
pensee-anaphore-corrige.json
pensee-anaphore-cv-graines.json
pensee-anaphore-cv.json
[stderr]
grep: write error: Broken pipe
  ```

- **bash** `{"command": "grep -rn \"T132\\|T133\" docs/theorie docs/implantation docs/pilotage/backlog reports/*.md 2>/dev/null | head -40", "description": "Search T132/T133 across theory and reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
docs/implantation/moteur-de-pensee.md:304:| **T132** | le lien automatique tient-il ? | **0/5** | le sujet ne suffit pas (ordre du gold) |
docs/implantation/moteur-de-pensee.md:305:| **T133** | et après réparation ? | **5/5** (réordonné + repli) | le lien trouve la phrase, pas le sens |
reports/dossier-decisions-2026-12-17.md:30:- **Preuve** : la porte B13 est à **183/183** (T132/T133 2/5 alignés) et le gold réel 432 donne
reports/INDEX.md:109:| [rapport-b13-porte-138.md](rapport-b13-porte-138.md) | B13 — la porte est à 138/140 : les six attendus du sous-module S 00d2a01 sont fixés ; T132/T133 restent |
reports/INDEX.md:110:| [rapport-b13-porte-140.md](rapport-b13-porte-140.md) | B13 — la porte est à 140/140 : les six attendus du sous-module S 00d2a01 sont fixés ; T132/T133 alignés sur 2/5 (distracteurs r428–r432) |
reports/rapport-b13-porte-134.md:5:> (T111, T113–T115 ; l'ancien `3b68143` les passe, **138/140**) et **2** (T132/T133) d'un
reports/rapport-b13-porte-134.md:18:(segmentation/hybride) et T132, T133 (lien anaphorique). L'hypothèse initiale — « six rouges
reports/rapport-b13-porte-134.md:35:| arbre | sous-module | anaphora T132/T133 | 4 tests S | porte |
reports/rapport-b
… [4586 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' tools/semaine_2* 2>/dev/null; find tools -maxdepth 2 -name '*B13*' -o -name '*b13*' -o -name '*pensee*' | head -30; echo '---'; grep -rn \"13/13\\|I13\" docs/pilotage/backlog/index.md | head", "description": "Search B13 source files", "workdir": "/home/stephane/Data13TB/ … [25 caractères tronqués]`

  ```
tools/__pycache__/operateur_pensee.cpython-313.pyc
tools/__pycache__/pensee_silencieuse.cpython-313.pyc
tools/__pycache__/pensee_multilingue.cpython-313.pyc
tools/__pycache__/pas_de_pensee.cpython-313.pyc
tools/__pycache__/pas_de_pensee_mlp.cpython-313.pyc
tools/__pycache__/pas_de_pensee_contracte.cpython-313.pyc
tools/__pycache__/pas_de_pensee_recurrent.cpython-313.pyc
tools/__pycache__/pas_de_pensee_non_lineaire.cpython-313.pyc
tools/__pycache__/pas_de_pensee_corrige.cpython-313.pyc
tools/__pycache__/moteur_pensee.cpython-313.pyc
tools/pensee_silencieuse.py
tools/operateur_pensee.py
tools/pensee_multilingue.py
tools/pas_de_pensee.py
tools/pas_de_pensee_contracte.py
tools/pas_de_pensee_mlp.py
tools/pas_de_pensee_recurrent.py
tools/pas_de_pensee_corrige.py
tools/pas_de_pensee_non_lineaire.py
tools/jeux/pensee.py
tools/tests/test_pensee_politique.py
tools/tests/test_pensee_store.py
tools/pensee
tools/moteur_pensee.py
---
119:| I13 | [Interlingua sémantique Drave/Panini-FS et modules natifs](I13-interlingua-semantique.md) | mesurée | P3 | I06, I10, I12 | I5.1 |
  ```

### 🤖 Assistant

⏵ Préparation de la piste OCR brut (vérification des sources)

- **bash** `{"command": "find work/dossier-vivant -maxdepth 2 -type f | head -30; echo '---'; head -1 work/dossier-vivant/terms-ocr.jsonl 2>/dev/null || head -1 work/dossier-vivant/termes-ocr.jsonl 2>/dev/null; echo '---'; python3 - <<'PY'\nimport json,pathlib\nfor nom in ['work/dossier-vivant/termes-ocr.jsonl' … [375 caractères tronqués]`

  ```
work/dossier-vivant/rsn/8bba914f5fa6fc09.rsn.json
work/dossier-vivant/rsn/24cda6ceeadaccc4.rsn.json
work/dossier-vivant/rsn/9a8bd3c1d5481d2a.rsn.json
work/dossier-vivant/rsn/6720b2fa050a27dc.rsn.json
work/dossier-vivant/rsn/baddfcd79b900e92.rsn.json
work/dossier-vivant/rsn/2e93e6402e957b2b.rsn.json
work/dossier-vivant/rsn/8077e46d2ba15dd2.rsn.json
work/dossier-vivant/rsn/be694e60ee62ca42.rsn.json
work/dossier-vivant/rsn/5e02988ca3e2455f.rsn.json
work/dossier-vivant/rsn/4931174984a77f54.rsn.json
work/dossier-vivant/rsn/19a1bb9b575b94b6.rsn.json
work/dossier-vivant/rsn/a12e5f0e41fabbb9.rsn.json
work/dossier-vivant/rsn/1dbc03ea59e140ba.rsn.json
work/dossier-vivant/rsn/4209713cbcb8f373.rsn.json
work/dossier-vivant/rsn/8d5a72999aff58c5.rsn.json
work/dossier-vivant/rsn/af3562c6b43f12a2.rsn.json
work/dossier-vivant/rsn/37477eb5e2843aa1.rsn.json
work/dossier-vivant/rsn/607a0098ccb3f823.rsn.json
work/dossier-vivant/rsn/68804fe416a49c70.rsn.json
work/dossier-vivant/rsn/8bd67a8792632282.rsn.json
work/dossier-vivant/rsn/793d8005ae4d5e7a.rsn.json
work/dossier-vivant/rsn/1f832805d09951c8.rsn.json
work/dossier-vivant/rsn/b00d735d5e233c7d.rsn.json
work/dossier-vivant/rsn/0fef6ded390672d3.rsn.json

… [9601 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification intermédiaire des documents et statut des sous-agents

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -4; python3 tools/taille_documents.py 2>&1 | tail -3; git status --short | head -40", "description": "Check docs after 34M corrections and view workspace changes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
revue de documentation · 1143 fiche(s) · 1620 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

### 🤖 Assistant

⏵ Préparation du brief vague 2 (adaptateur v14) en attendant la vague 1

- **bash** `{"command": "grep -n \"def \" tools/rsn_atomes.py | head -30; echo '---'; sed -n '1,80p' tools/rsn_atomes.py; echo '---'; grep -n \"def etats\\|class Natif\\|def __init__\" tools/ecart_natif_nipada.py | head -20", "description": "Read decomposer and native interfaces for adapter brief", "workdir": " … [49 caractères tronqués]`

  ```
56:def canonique(objet) -> str:
61:def sha(texte: str) -> str:
65:def charger_decomposeur():
76:def surface(decomp, texte: str) -> dict:
126:def corps(decomp, texte: str) -> dict:
161:def melange_mots(texte: str, graine: int) -> str:
167:def melange_caracteres(texte: str, graine: int) -> str:
173:def memes_degres(a: dict, b: dict, tolerance: float = 1e-5) -> bool:
179:def main():
---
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
    généalogie — **hors du hash** : c'est le chem
… [2981 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Passage rapide des portes documentaires après les corrections

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -4; python3 tools/verifie_en_cours.py; python3 tools/verifie_journal.py | tail -3", "description": "Run quick document gates on current tree", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
✅ 2438 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6667 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
  en-cours · 1525 mots · 7 sections · 2 session(s) · 8 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  journal · 76 jour(s) · 443 session(s) · 4676 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

### 🤖 Assistant

⏵ Suivi des fichiers produits par la vague 1

- **bash** `{"command": "git status --short | head -60; echo '---'; ls -lt reports/ | head -10", "description": "Check progress files from subagents", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
?? reports/rapport-n4-11-couverture-regles.md
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
---
total 45920
-rw-------. 1 stephane stephane    6039 18 déc 11:15 rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane   18723 18 déc 11:05 rapport-interlingua-synthese.md
-rw-r--r--. 1 stephane stephane    5096 18 déc 08:51 interlingua-synthese.json
-rw-------. 1 stephane stephane    3365 18 déc 08:51 rapport-interlingua-porte.md
-rw-------. 1 stephane stephane    3255 18 déc 08:51 interlingua-porte.json
-rw-------. 1 stephane stephane   12389 18 déc 08:48 rapport-a6.2-routage-appris.md
-rw-------. 1 stephane stephane    7918 18 déc 08:48 rapport-interlingua-decodeur-appris.md
-rw-r--r--. 1 stephane stephane   30676 18 déc 08:46 interlingua-decodeur-appris.json
-rw-r--r--. 1 stephane stephane   20669 18 déc 08:46 a6.2-routage-appris.json
[stderr]
ls: write error: Broken pipe
  ```

### 🤖 Assistant

⏵ Lecture anticipée du verdict N4 pour préparer l'intégration

- **bash** `{"command": "sed -n '1,100p' reports/rapport-n4-11-couverture-regles.md; echo '---'; ls -lt work/n4-couverture 2>/dev/null | head -20", "description": "Read N4 report draft and work outputs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N4.11 — couverture des règles à l'entraînement, split par donnée (mots tenus)

> **Statut de ce fichier au moment de l'écriture** : section de **pré-enregistrement** rédigée
> le **2026-12-18 16:15 UTC**, **avant tout entraînement**. Les résultats mesurés seront
> ajoutés **après** la section « Pré-enregistrement », sans modifier celle-ci ni ses seuils.

## 0. Pré-enregistrement (écrit avant entraînement, seuils gelés)

### Question

Clore la question de N4/R31 : « couvrir chaque règle à l'entraînement vs séparer règle/donnée ».
Le split **par règle** N4.10 a montré **0 transfert zéro-shot** (0/20, 0/98 sur les règles tenues).
Ce run teste le pendant **split par donnée** : toutes les **8 règles** sont couvertes à
l'entraînement, mais les **mots** de l'évaluation sont **tenus à l'écart**.

### Split par donnée et corpus d'entraînement

| élément | valeur gelée |
|---|---|
| mots vus (train) | les **49** mots uniques de `data/consignes_train.jsonl` |
| mots tenus (évaluation) | les **10** mots uniques de `data/consignes_val.jsonl` : `désert, forêt, neige, nuage, orage, plage, pont, tour, vent, île` (aucun overlap avec les 49) |
| règles couvertes (8) | `repete` (Répète), `maj` (Met
… [6070 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche résiduelle de chiffres périmés dans les docs vivants

- **bash** `{"command": "grep -rInE \"49 fiches|65 arêtes|112 portes|158 docs|porte 124|701 tests|vagues 1–9|4/4 cartes en JTAG|34 M RoPE à recharger\" docs/ --include='*.md' | grep -v '/archive/' | head -60", "description": "Scan living docs for residual stale figures", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
docs/pilotage/backlog/I13-interlingua-semantique.md:82:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées en vague 4** (16 tests, 856 cas, 541 refus ; non-régression). **Vague 5 livrée** : C3c corpus stratifié/bruité/60 traces, C5c FUSE+verrou Panini, C6c audit chaîné 8/8 tampering ; porte 75 tests, 6,08 s. **Vague 6 livrée** : C4c encodeur bruité, interpréteur stratifié (capacité 1,0=1,0 ; action 0,7857/0,6071), politique 60 traces (famille 0,65 vs 0,7 ; acte final 0,7 vs 0,55) ; porte 79 tests, 9,51 s. **Vague 7 livrée** : C6d audit HMAC+ancre (13 tests), C2d contrats exécutables (211 contrôles, 10 tests), C3d corpus réel 90 docs/540 surfaces (7 tests), fiche backlog I13 ; porte 93 tests, 14,33 s. 
… [1143 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état d'entraînement N4

- **bash** `{"command": "cat work/n4-couverture/train.log 2>/dev/null; echo '---'; ls -lt work/n4-couverture 2>/dev/null | head -5; date", "description": "Check N4 training log progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
start 2026-12-18 16:15:50 UTC
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py:63: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0713
---
total 208
-rw-r--r--. 1 stephane stephane   425 18 déc 11:16 train.log
-rw-------. 1 stephane stephane  6039 18 déc 11:15 preregistrement.md
-rw-r--r--. 1 stephane stephane  3310 18 déc 11:14 generation.log
-rw-r--r--. 1 stephane stephane  3310 18 déc 11:14 split_couverture.json
ven 18 déc 2026 11:16:01 EST
  ```

### 🤖 Assistant

⏵ Repérage des portes qui exécutent les tests A6.2/N4/v14

- **bash** `{"command": "grep -ln \"test_a62\\|a62_routage\\|test_consignes_analogie\\|chef_v14_mlp_torch\\|test_n1_neural\" tools/porte-*.sh | head -20; echo '---'; grep -n \"pytest\\|unittest\\|tools/tests\" tools/porte-interlingua.sh tools/porte-rsn.sh tools/porte-n2.sh tools/porte-n3-inventaire.sh 2>/dev/nu … [262 caractères tronqués]`

  ```
tools/porte-trois-niveaux.sh
---
tools/porte-interlingua.sh:20:if ! python3 -m unittest \
tools/porte-rsn.sh:343:d = json.load(open('tools/tests/cic/corpus_dor_cic_v1.json', encoding='utf-8'))
---
tools/tests/test_consignes_analogie.py:2:"""test_consignes_analogie.py — verrouille le corpus d'analogie N4.9.
  ```

- **bash** `{"command": "head -60 tools/tests/test_a62_routage_appris.py; echo '---'; head -40 tools/tests/test_consignes_analogie.py; echo '---'; ls tools/tests | wc -l; grep -rln \"tools/tests\" tools/porte-*.sh | head -20", "description": "Inspect test style and gate test runner coverage", "workdir": "/home/ … [43 caractères tronqués]`

  ```
"""Tests rapides (<20 s) de A6.2 — routage appris avec le coût de flux.

Tout est borné :
  * fixtures synthétiques pour la formule de flux (aucune constante en dur),
    l'apprentissage linéaire, la permutation des étiquettes, le déterminisme,
    les splits disjoints, les refus nommés et le JSON strict ;
  * un seul appel CLI borné sur le petit modèle local `work/n2h/base-propre.drvm`
    (47 Mo, échantillon 256/128/128 jetons, seq 64, 60 époques, JSON en tmpdir)
    — jamais de lecture des gros GGUF de 137 Go, jamais d'écriture dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_routage_appris as a62  # noqa: E402


def _manifest_synthetique(ne: int, eh: int, d: int, nb: int) -> tuple[dict, dict]:
    """Manifeste minimal avec les seuls tenseurs FFN lus par la formule de flux."""
    tenseurs = []
    for b in range(nb):
        specs = {
            f"blocks.{b}.ffn.gate.weight": (ne * eh, d),
           
… [2735 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des portes qui exécutent les tests unitaires

- **bash** `{"command": "grep -rn \"unittest\\|pytest\\|tests/\" tools/porte-*.sh | head -60", "description": "Inspect how gate scripts run tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/porte-action.sh:10:python3 -m unittest tools.tests.interactions.test_actions >/tmp/porte-action-tests.log 2>&1
tools/porte-banc-performance.sh:16:if python3 tools/tests/test_banc_performance.py >"$tmp/tests.log" 2>&1; then
tools/porte-bloc-linguistique.sh:7:python3 -m unittest discover -s tools/tests/linguistique -p 'test_bloc_linguistique.py' || { echo "❌ tests"; exit 1; }
tools/porte-bloc-linguistique.sh:8:python3 tools/tests/test_profils.py || { echo "❌ profils CLI"; exit 1; }
tools/porte-bloc-linguistique.sh:11:python3 tools/tests/linguistique/gold.py >/dev/null || { echo "❌ gold"; exit 1; }
tools/porte-bloc-linguistique.sh:12:python3 tools/tests/linguistique/evaluer_gold.py --json /tmp/pensee-gold-porte.json >/dev/null || { echo "❌ évaluation gold"; exit 1; }
tools/porte-cic.sh:85:src = "tools/tests/cic/corpus_dor_cic_v1.json"
tools/porte-cic.sh:104:src = "tools/tests/cic/corpus_dor_cic_v1.json"
tools/porte-cic.sh:119:python3 tools/tests/test_verificateur_cic.py > "$T/tests-j122.log" 2>&1 || {
tools/porte-cic.sh:124:python3 tools/tests/test_verificateur_cic_v2.py > "$T/tests-b3.log" 2>&1 || {
tools/porte-corpus-interactions.sh:6:python3 -m unittest tools.tests.interactio
… [3782 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/porte-trois-niveaux.sh; echo '---'; sed -n '1,80p' tools/porte-rsn.sh | head -60", "description": "Read gates likely to own new tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# porte-trois-niveaux.sh — le modèle natif à trois niveaux fonctionnels (N1 surface, N2 RSN, N3 pensée).
#
# Ce qu'elle verrouille :
#   N1 : surface → RSN (prédications neutres, variantes de surface, questions naturelles
#        24/24 + 72/72 variantes + 6/6 refus), RSN → surface canonique, miroir exact sur la
#        notation canonique (10/10 + 20/20 synthétiques), refus (vide, malformé), et N1 sur texte
#        réel (banc 64 phrases : déterminisme, refus, limites nommées) ;
#   N2 : RSN à trois niveaux — noyau formel (tri-état, égalité/ordre/implication, preuves
#        vérifiées, degré None), faits flous (min/max Zadeh jamais promus), affirmations
#        (contexte source validé, falsificateur), conformité des 5 adaptateurs ;
#   N3 : pensée sur la RSN seule (vue sans surface) — or 29/29 (dont 24 questions naturelles et 4 chaînes
#        bout en bout), déterminisme, table vide → inconnu, permutation des rôles → 1/12,
#        retrait des prédicats → 7/12, boucle qui termine.
set -u
cd "$(dirname "$0")/.."
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-trois-niveaux-XXXXXX")
trap 'rm -rf "$T"' EXIT

echo "=== N2 : interface RSN (5 adaptateurs) ==="
python3 tools/rsn_inte
… [7572 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"n4\\|consignes\\|a62\" tools/porte-*.sh | head -40; echo '---'; grep -rn \"test_consignes_analogie\\|test_a62\" tools/porte-*.sh tools/*.sh 2>/dev/null | head -20", "description": "Check whether N4/A6.2 tests are in existing gates", "workdir": "/home/stephane/Data13TB/stephan … [18 caractères tronqués]`

  ```
tools/porte-adaptateur-sortie.sh:6:# (`reports/rapport-n4-dessin-b.md`) ; la **porte d'exécution** consiste à rendre ce modèle
tools/porte-consolidation.sh:6:# mettre dans les poids. Elle passe par `tools/n4_dessin_b.py` (LoRA appris) et
tools/porte-homeostasie.sh:45:BASE_LORA=${BASE_LORA:-/tmp/n4/rang4-lora.pt}
tools/porte-homeostasie.sh:57:    "$PYT" tools/n4_dessin_b.py --objectif plein --train 10 --rang 4 --bras lora \
tools/porte-homeostasie.sh:81:[ -s /tmp/n4/ids-en.txt ] && $P - "$T" <<'PY'
tools/porte-homeostasie.sh:84:ids = [int(x) for x in re.split(r"[,\s]+", pathlib.Path("/tmp/n4/ids-en.txt").read_text()) if x.strip()]
tools/porte-reflexe.sh:184:    $PYT tools/n4_dessin_b.py --objectif tronque --train 1 --val 2 --test 3 --epoques 1 --graine 0 \
tools/porte-speculatif.sh:31:DISTILLE=${DISTILLE:-/tmp/n4/e5-distille.gguf}
tools/porte-speculatif.sh:32:ADAPTATEUR=${ADAPTATEUR:-/tmp/n4/e5-adaptateur.f32}
---
  ```

### 🤖 Assistant

⏵ Vérification du contenu de porte-interlingua et des tests non branchés

- **bash** `{"command": "sed -n '1,80p' tools/porte-interlingua.sh; echo '---'; grep -rn \"test_a62\\|test_consignes_analogie\\|chef_v14\" tools/porte-*.sh tools/tests/*.py 2>/dev/null | head -20", "description": "Check interlingua gate test list and unregistered tests", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne finale verte, code non nul sinon.
set -euo pipefail
cd "$(dirname "$0")/.."

T0=$(date +%s%N)
echo "=== PORTE INTERLINGUA — CONFORMITÉ I-8 ==="

echo "[1/3] tests Interlingua (6 chantiers)"
LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
if ! python3 -m unittest \
  tools.tests.interactions.test_interlingua \
  tools.tests.interactions.test_corpus_interlingua \
  tools.tests.interactions.test_contrats_modules \
  tools.tests.interactions.test_panini_hub \
  tools.tests.interactions.test_boucle_verification \
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes tools.tests.i
… [2472 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur la vague 1 et préparation des portes des nouveaux résultats

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

- **bash** `{"command": "ls tools/tests | grep -Ei 'chef_v14|v14|n4|consignes|a62' ; echo '---'; git status --short | head -60", "description": "List v14/N4/A62 tests and current changes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
test_a62_routage_appris.py
test_consignes_analogie.py
test_consignes_couverture.py
---
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
?? reports/rapport-n4-11-couverture-regles.md
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
  ```

### 🤖 Assistant

⏵ Vérification du compteur de coût API pour la clôture

- **bash** `{"command": "sed -n '1,60p' tools/cout_api.py; echo '---'; timeout 30 python3 tools/cout_api.py 2>&1 | tail -20; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run local API cost counter", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""cout_api.py — les deux usages de DeepSeek, mesurés séparément.

LE PROBLÈME. « L'API » du dépôt ne désigne qu'un usage : le **professeur** (les
scripts de `tools/llm/`). Mais DSH lui-même est un client DeepSeek : chaque tour
de l'agent est facturé, de nuit comme de jour. Un rapport qui dit « zéro appel
API » la nuit peut donc être vrai pour le professeur et faux pour l'agent. Cet
outil sépare les deux :

  DSH (l'agent)      chaque `assistant/message` des traces de session porte son
                     usage (inputTokens, outputTokens, cacheReadTokens) et son
                     horodatage — on le prix à la fenêtre de son heure ;
  professeur         les appels de `tools/llm/` (enseignant*.jsonl) portent leur
                     usage mais pas leur heure : on les prix au tarif **remisé**
                     de leur run, et on le dit.

PRIX `deepseek-flash` du 2026-11-13 ($ par million de tokens, remisé / plein) :
entrée cache hit 0,003 / 0,006 · entrée miss 0,15 / 0,30 · sortie 0,60 / 1,20.
Fenêtre remisée : **11:30 → 19:30** America/Toronto, et **le week-end toute la
journée** (la règle du dépôt, à revérifier sur la page officielle).

Usage :
  python
… [1347 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de reports/README.md pour l'intégration des nouvelles fiches

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md", "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md</path>
<type>file</type>
<content>
1: # Les rapports — données intermédiaires et références
2: 
3: > **Ce dossier porte les résultats et les données**, jamais la documentation de référence
4: > (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
5: > [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).
6: 
7: > **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
8: > [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
9: >
10: > **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
11: > **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
12: > jamais en entier. Index exhaustif des fiches : [`INDEX.md`](INDEX.md).
13: 
14: ## Les fiches courantes
15: 
16: | fichier | ce qu'il porte |
17: |---|---|
18: | [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; LoRA por
… [4474 caractères tronqués]
  ```

- **bash** `{"command": "tail -40 reports/README.md; echo '---'; wc -w reports/README.md", "description": "Read tail and size of reports README", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
- **Produit B13 — POS, morphologie, gold, schémas, partition, frontières, restitution** — `rapport-pos-*`,
  `rapport-gold-*`, `rapport-schema-*`, `rapport-restitution-v0..v3`, `rapport-partition-*`,
  `rapport-frontieres-*`, `rapport-r035`, `rapport-gn-pronom-sujet`, `rapport-r264-elision`,
  `rapport-composition-sans-perte`, `rapport-morphologie-verbes`, `rapport-convention-gv`,
  `rapport-exemples-rejoues`, `rapport-schema-v2-doc`, `rapport-evaluer-langue`, `rapport-robustesse-semaine` →
  [`INDEX.md`](INDEX.md).
- **Pensée et bloc L (B13)** — `rapport-pensee-*` (attachement, couverture, échecs, gold 342/360, politiques et
  Q-tables), `rapport-bloc-linguistique`, `rapport-pensee-gold-linguistique`, `rapport-pensee-r1r3` (exact
  **212/212**) → [`INDEX.md`](INDEX.md).
- **Audits, cache et outillage B13** — `rapport-audit-*`, `rapport-cache-*`, `rapport-topk-*`, `rapport-spans-*`,
  `rapport-echecs-*`, `rapport-classement-appris`, `rapport-multicibles`, `rapport-replis-cible`,
  `rapport-contrat-s`, `rapport-cout-chunker`, `rapport-outillage-index`, `rapport-file-taches`,
  `rapport-fiabilite-produit`, `rapport-robustesse-produit`, `rapport-produit-*`, `rapport-autotest-parallele
… [2175 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des retours de la vague 1

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

### 🤖 Assistant

⏵ Lecture d'un modèle de porte simple pour les nouveaux tests

- **bash** `{"command": "cat tools/porte-natif-multisurface.sh; echo '---'; cat tools/porte-corpus-interactions.sh; echo '---'; cat tools/porte-i10b-parite.sh", "description": "Read simple gate script conventions", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# porte-natif-multisurface.sh — I09 (partiel) : ports typés N1/N2/N3, domaine D, banc A/B.
#
# Ce qu'elle vérifie : les ports refusent hors domaine ou non entraînés ; φ(RSN) est invariant
# au format ; l'A/B est mesuré sur trois tâches (N1 format, N2 classe, N3 politique) et un
# verdict est écrit pour chacune ; drave-n0 n'est pas déclaré entraîné sans mesure.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I09 — NATIF MULTI-SURFACES (A/B) ==="
python3 -m unittest tools.tests.interactions.test_natif_multisurface >/tmp/porte-natif-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-natif-tests.log)"
  tail -20 /tmp/porte-natif-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-natif-tests.log | head -1)"
python3 -m tools.interactions.natif_multisurface --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte natif multi-surfaces verte (partielle)" || echo "❌ porte natif multi-surfaces ROUGE (code $CODE)"
exit "$CODE"
---
#!/bin/bash
# porte-corpus-interactions.sh — I07 : corpus multi-formats/actions, sondes et contrôles.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I07 — CORPUS ET SONDES MULTI-FORMATS / ACTIONS ==="
pytho
… [1172 caractères tronqués]
  ```

- **bash** `{"command": "cat tools/porte-n3-inventaire.sh; echo '---'; cat tools/porte-flux.sh | head -50; echo '---'; grep -n \"Ran\\|test_\" tools/porte-flux.sh | head -20", "description": "Check candidate gates for N4/A62 test integration", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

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
… [2509 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"test_a62_routage_appris\\|test_consignes_analogie\" tools/ docs/ reports/ --include='*.py' --include='*.sh' --include='*.md' | head -30", "description": "Find references to A62/N4 tests across repo", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/tests/test_consignes_analogie.py:2:"""test_consignes_analogie.py — verrouille le corpus d'analogie N4.9.
tools/a62_routage_appris.py:1133:            "test": "tools/tests/test_a62_routage_appris.py",
reports/rapport-n4-9-regles-analogues.md:42:| générateur | `tools/generer_consignes_analogie.py` (pur, déterministe, graine 0, `--sortie`) + `tools/tests/test_consignes_analogie.py` (5 tests OK) |
reports/rapport-n4-9-regles-analogues.md:142:| [`../tools/tests/test_consignes_analogie.py`](../tools/tests/test_consignes_analogie.py) | tests format, comptes, exclusion `crochets`/`trois_fois`, déterminisme (5 OK) |
reports/rapport-n4-9-regles-analogues.md:148:python3 tools/tests/test_consignes_analogie.py
reports/rapport-a6.2-routage-appris.md:17:> [`tools/tests/test_a62_routage_appris.py`](../tools/tests/test_a62_routage_appris.py).
reports/rapport-a6.2-routage-appris.md:182:python3 -m unittest tools.tests.test_a62_routage_appris -v
reports/rapport-a6.2-routage-appris.md:187:- [`tools/tests/test_a62_routage_appris.py`](../tools/tests/test_a62_routage_appris.py) —
  ```

### 🤖 Assistant

⏵ Estimation de la faisabilité d'une re-OCR du texte brut N6.7

- **bash** `{"command": "python3 - <<'PY'\nimport json,collections,pathlib\np=pathlib.Path('work/dossier-vivant/termes-ocr.jsonl')\ndocs=[json.loads(l) for l in p.open() if l.strip() and json.loads(l).get('langue')=='fra']\nprint('docs fra',len(docs))\nby=collections.defaultdict(list)\nfor d in docs: by[d['id'] … [565 caractères tronqués]`

  ```
docs fra 186
ids uniques 186
pages total 3798 pages uniques id 3798
paths existants 186 / 186
top pages [(40, 'f205539392.pdf'), (40, 'f14172280.pdf'), (40, 'collection/600 Technologies/658 Gestion/658.4 Mana'), (40, 'collection/100 Philosophie Psychologie/150 Psychol'), (40, 'collection/000 Informatique/006 IA Vision/006.31 M')]
---
[lexique] 22999 mots · aaa505f70c333ece…
[campagne] 186 docs fra / 76 contenus uniques…
[campagne] pool 186 : 11690 obs · taux 0.477 · p table 0.0001 · 198.84 s
[campagne] pool 76 uniques : 3894 obs · taux 0.4848 · p table 0.0001
[ocr brut] par-doc + CEGEP (protocole exact)…
[ocr brut] pool FR : 374 obs · taux 0.5481 · p table 0.0001 · 12.65 s
[json] /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n6-7-ocr-fr.json (134136 o)
  ```

### 🤖 Assistant

⏵ Contrôle d'avancement des expériences de la vague 1

- **bash** `{"command": "date; tail -4 work/n4-couverture/train.log 2>/dev/null; ls -lt work/n4-couverture 2>/dev/null | head -5; echo '---'; ls -lt work/a62-flux-quant work/chef-v14 work/adaptateur-v14 2>/dev/null | head -20; echo '---'; git status --short | head -40", "description": "Check subagent experiment … [87 caractères tronqués]`

  ```
ven 18 déc 2026 11:18:14 EST
 "paires": 784,
 "terminateur": true
}
end 2026-12-18 16:16:47 UTC
total 554824
-rw-r--r--. 1 stephane stephane       724 18 déc 11:18 eval_q28-couverture.log
-rw-r--r--. 1 stephane stephane    135050 18 déc 11:18 eval_q28-couverture.json
-rw-r--r--. 1 stephane stephane       726 18 déc 11:16 train.log
-rw-r--r--. 1 stephane stephane 567785444 18 déc 11:16 q28-couverture.pt
---
---
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/rapport-n4-11-couverture-regles.md
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
  ```

### 🤖 Assistant

⏵ Lecture anticipée des résultats N4 (entraînement terminé)

- **bash** `{"command": "cat work/n4-couverture/eval_q28-couverture.log 2>/dev/null; echo '---'; ls work/n4-couverture | head -40", "description": "Read N4 evaluation log", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
start 2026-12-18 16:16:55 UTC
[tenus_repete] préfixe 9/10 · exact 9/10
[tenus_maj] préfixe 7/10 · exact 7/10
[tenus_min] préfixe 8/10 · exact 8/10
[tenus_deux] préfixe 10/10 · exact 10/10
[tenus_parentheses] préfixe 10/10 · exact 10/10
[tenus_guillemets] préfixe 10/10 · exact 10/10
[tenus_crochets] préfixe 9/10 · exact 9/10
[tenus_trois_fois] préfixe 10/10 · exact 10/10
[tenus_deux_casses] préfixe 138/160 · exact 138/160
[vus_canonique] préfixe 389/392 · exact 389/392
[controle_aleatoire] préfixe 0/80 · exact 0/80
[controle_sans_regle] préfixe 10/80 · exact 10/80
[controle_permute] préfixe 0/80 · exact 0/80
[controle_inversion_casse] préfixe 0/20 · exact 0/20
end 2026-12-18 16:18:12 UTC
---
controle_aleatoire.jsonl
controle_inversion_casse.jsonl
controle_permute.jsonl
controle_sans_regle.jsonl
corpus_train_couverture.jsonl
eval_base_q28.log
eval_q28-couverture.json
eval_q28-couverture.log
eval_tenus_canonique.jsonl
eval_tenus_crochets.jsonl
eval_tenus_deux_casses.jsonl
eval_tenus_deux.jsonl
eval_tenus_guillemets.jsonl
eval_tenus_maj.jsonl
eval_tenus_min.jsonl
eval_tenus_parentheses.jsonl
eval_tenus_repete.jsonl
eval_tenus_trois_fois.jsonl
eval_vus_canonique.jsonl
generation.log
pre
… [65 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des fins de sous-agents

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [running] — N6.6f série checkpoint chef v14
  ```

### 🤖 Assistant

⏵ Contrôle de l'avancement rédactionnel des sous-agents

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-11-couverture-regles.md reports/resultats-n4-11-couverture.json 2>/dev/null; tail -30 reports/rapport-n4-11-couverture-regles.md 2>/dev/null", "description": "Check N4 report completion", "workdir": "/home/stephane/Data13TB/stephane/G … [15 caractères tronqués]`

  ```
ven 18 déc 2026 11:18:41 EST
-rw-------. 1 stephane stephane 6039 2026-12-18 11:15 reports/rapport-n4-11-couverture-regles.md
     « Fais ceci », jamais vu ; exact **≤ 10 %** attendu sur les **70 items non identité**
     (toutes les règles sauf `repete`, dont l'attendu est le mot lui-même et où une recopie
     vaudrait 10/80) ; le score sur les 80 est aussi rapporté ;
   - **contrôle règle permutée** (`controle_permute.jsonl`) : préfixe remplacé par la règle
     suivante du cycle des 8 règles, attendu d'origine inchangé ; exact **≤ 10 %** attendu ;
   - **contrôle inversion de casse** (`controle_inversion_casse.jsonl`) : préfixes `maj`/`min`
     échangés (20 items), attendu d'origine inchangé ; exact **≤ 10 %** attendu.
5. **Seuils non modifiables** : aucun seuil ne sera révisé après la mesure ; les résultats
   contraires sont rapportés tels quels.

### Recette d'entraînement et d'évaluation (gelée)

- Modèle : `work/nuit-26-11/q28.pt` (142 M, q28), init non modifiée.
- Commande : `PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py
  --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl
  --pas 800 --lot 4 --lr 1e-4 --de
… [818 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents et les fichiers produits

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
  ```

- **bash** `{"command": "date; git status --short | head -60; echo '---'; ls -lt reports/ | head -10", "description": "Check working tree and latest reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:18:56 EST
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/rapport-n4-11-couverture-regles.md
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
---
total 45920
-rw-------. 1 stephane stephane    6039 18 déc 11:15 rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane   18723 18 déc 11:05 rapport-interlingua-synthese.md
-rw-r--r--. 1 stephane stephane    5096 18 déc 08:51 interlingua-synthese.json
-rw-------. 1 stephane stephane    3365 18 déc 08:51 rapport-interlingua-porte.md
-rw-------. 1 stephane stephane    3255 18 déc 08:51 interlingua-porte.json
-rw-------. 1 stephane stephane   12389 18 déc 08:48 rapport-a6.2-routage-appris.m
… [295 caractères tronqués]
  ```

### 👤 Utilisateur

Background subagent 412fbc00-0c63-45a4-80a8-224bc199174a ran out of room before it finished.
Its closing message:
⏵ Écriture de l'outil de sérialisation et de vérification du chef v14

### 🤖 Assistant

⏵ Relance d'un sous-agent léger après l'échec du précédent (décodage par rôles N1)

- **subagent** `{"description": "N1 décodage contraint par rôles", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome très bornée, échéance 45 min, contexte léger (ne lis PAS de gros rapports en entier : 60 premières lignes maximum par fichier).\n\nOBJECTIF : sur N1 neural, t … [2311 caractères tronqués]`

  ```
started subagent 28a700c4-7d6d-447d-8127-67fa45404823
  ```

### 🤖 Assistant

⏵ Lecture de la définition exacte de la porte A6.2 pour juger le résultat à venir

- **bash** `{"command": "grep -n \"porte\\|÷10\\|qualité égale\\|coût\" reports/rapport-a6.2-routage-appris.md | head -40; echo '---'; sed -n '120,190p' reports/rapport-a6.2-routage-appris.md", "description": "Read A6.2 gate criteria and cost section", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet … [2 caractères tronqués]`

  ```
1:# A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B
10:> **35,99** pour l'oracle top-2. **La porte « qualité égale, coût ÷10 » n'est pas
101:   l'octet+position porte un peu d'information, mais **l'état est nécessaire**.
115:4. **La porte A6.2 (÷10, qualité égale) n'est pas franchie** : ÷2 au mieux face au
116:   routeur existant, pas ÷10. Le résultat est **positif sur le flux mais partiel
149:  portent sur les jetons, pas sur les corpus ; la perplexité de ce petit modèle
---

| contrôle | résultat |
|---|---|
| split disjoint | `fuite = 0 o` (offsets 0/2 048, 10 000/10 512, 20 000/21 024 ; SHA-256 des trois tranches distincts) |
| étiquettes permutées (mêmes features état) | top-1 **0,1815** (vs 0,993), recouvrement 0,3225, ensemble top-2 0,0690 |
| aléatoire (graine fixe) | top-1 0,1175 ; top-1 PPL 38,23 |
| majorité (fréquence train) | top-1 0,2261 ; PPL 35,00 |
| top-k fixe [0] / [0,1] | top-1 0,1825 ; PPL 36,11 / 30,81 |
| dense | même flux ×4 que top-2, PPL 51,09, ΔNLL +0,3505 [+0,2367 ; +0,4550] |
| budgets | budget 1 : `appris_etat_top1`, `oracle_top1`, `random_top1`… **RESPECTE** ; `oracle_top2`, `appris_etat
… [4160 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur la vague 1 après le résultat N4

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [running] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
  ```

### 🤖 Assistant

⏵ Vérification de la disponibilité du JSON N4 final

- **bash** `{"command": "ls -l --time-style=long-iso reports/resultats-n4-11-couverture.json reports/rapport-n4-11-couverture-regles.md 2>/dev/null; echo '---'; date", "description": "Check N4 final artifacts availability", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-------. 1 stephane stephane  6039 2026-12-18 11:15 reports/rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane 15626 2026-12-18 11:19 reports/resultats-n4-11-couverture.json
---
ven 18 déc 2026 11:19:43 EST
  ```

### 🤖 Assistant

⏵ Lecture du JSON N4 final pour préparer la mise à jour de la fiche

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/resultats-n4-11-couverture.json'))\nprint(d.keys())\nfor k,v in d.items():\n    if k in ('resultats','evaluations','jeux','controles','verdict','porte','criteres'):\n        print('\\n==',k)\n        print(json.dumps(v,ensure_asci … [140 caractères tronqués]`

  ```
dict_keys(['tache', 'ligne_roadmap', 'date_utc', 'pre_enregistrement', 'split', 'entrainement', 'evaluation', 'porte', 'limites', 'fichiers', 'reproduction'])

== porte
{"critere": "exact >= 80 % sur E80 (consignes mots tenus, 8 règles couvertes au train)", "seuil_pct": 80.0, "observe_exact_pct": 91.25, "observe_exact": "73/80", "atteinte": true, "verdict": "porte_atteinte (73/80 = 91,25 % exact) — les contrôles négatifs échouent comme attendu", "ce_que_cela_ne_prouve_pas": ["généralisation zéro-shot à une règle inédite (non testée ici ; nulle en N4.10)", "génération libre hors du format Q:/R:", "stabilité à un autre seed, lr, nombre de pas ou autre init", "absence de dépendance aux accents (5 des 7 échecs E80 sont des accents/casse)"]}
  ```

### 👤 Utilisateur

Background subagent 0eeb6148-b5c7-4dcb-b086-9a823a153109 ran out of room before it finished.
Its closing message:
⏵ Création de l'outil tools/a62_flux_quant.py

### 🤖 Assistant

⏵ Inspection des artefacts laissés par le sous-agent A6.2 interrompu

- **bash** `{"command": "git status --short | head -60; echo '---'; ls -l tools/a62_flux_quant.py tools/tests/test_a62_flux_quant.py reports/rapport-a6.2-flux-quant.md reports/a6.2-flux-quant.json 2>/dev/null; echo '---'; wc -l tools/a62_flux_quant.py 2>/dev/null; head -30 tools/a62_flux_quant.py 2>/dev/null",  … [130 caractères tronqués]`

  ```
M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
---
---
[exit code: 1]
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
  ```

### 🤖 Assistant

⏵ Extraction ciblée de l'API A6.2 pour un brief rectifié et léger

- **bash** `{"command": "grep -n \"^def \\|^class \\|def __init__\\|def collecter\\|def entrainer\\|def evaluer\\|def mesure\\|def ppl\\|def forward\" tools/a62_routage_appris.py | head -80; echo '---'; sed -n '260,380p' tools/a62_routage_appris.py | head -120", "description": "Inspect A6.2 tool API functions", … [62 caractères tronqués]`

  ```
80:class RefusRouteur(Exception):
83:    def __init__(self, code: str, message: str = "") -> None:
91:def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
126:def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
141:def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
148:def verifier_budget(k: int, budget: int) -> dict[str, Any]:
159:def _verifie_fini(v: Any, chemin: str = "racine") -> None:
171:def json_strict(donnees: dict[str, Any]) -> str:
177:def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
184:class ModeleDRVM:
187:    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
287:    def forward(self, ids: list[int],
333:def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
356:def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
388:def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
392:def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
398:def entrainer_lineaire(X: torch.Tensor, cibles: torch.Tensor, l2: float,
417:def _positions(seq: int, device: torch.devi
… [7024 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def main\\|--mesure\\|flux\\|perplexite\\|PPL\\|politique\" tools/a62_routage_appris.py | tail -80", "description": "Locate A6.2 measurement entry points and PPL logic", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
89:# --------------------------------------------------------------------------- flux
141:def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
185:    """Petit DRVM `drave-n0` en torch f32, avec manifeste conservé pour le flux."""
288:                politique: Callable[[int, torch.Tensor, torch.Tensor, torch.Tensor],
291:        """Passe avant ; `politique(bloc, h_ln2, ids_tensor, logits_routeur)`.
315:                if politique is None:
318:                    choix = politique(i, x_ffn, idt, router)
341:        _, H, L, O = modele.forward(ids, politique=None, collecter=True)
386:# --------------------------------------------------------------------------- politiques
493:def politique_oracle(k: int):
500:def politique_apprise(pol: PolitiqueApprise, k: int):
506:def politique_random(k: int, seed: int, ne: int):
516:def politique_constante(indices_par_bloc: list[list[int]], k: int):
527:def politique_dense(ne: int):
537:def _choix_offline(politique: Callable, H: np.ndarray, B: np.ndarray, P: np.ndarray,
541:    st = politique(bloc, h, torch.from_numpy(B), torch.from_numpy(O[:, bloc, :]))
570:def eval_perplexite(modele: ModeleDRVM, region: bytes, seq: int,
571:              
… [4986 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Relance d'un sous-agent A6.2 en brief ultra-borné (lecture par extraits)

- **subagent** `{"description": "A6.2 quantification flux (brief léger)", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 60 min. **CONSIGNE DE CONTEXTE STRICT** : ne lis JAMAIS un fichier de plus de 120 lignes d'un coup ; utilise `grep -n`, `sed -n 'a,bp'` ou `python3 -c` pour  … [3246 caractères tronqués]`

  ```
started subagent e17851a3-aa3e-4b2d-ba57-a61aa8c506ac
  ```

### 🤖 Assistant

⏵ Vérification de la finalisation du rapport N4

- **bash** `{"command": "grep -n \"Résultats mesurés\\|Verdict\\|73/80\\|91,25\" reports/rapport-n4-11-couverture-regles.md | head -20; wc -l reports/rapport-n4-11-couverture-regles.md; date", "description": "Check if N4 report includes final results", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet … [2 caractères tronqués]`

  ```
1:# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
2:> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
3:> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
7:> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822`).
97 reports/rapport-n4-11-couverture-regles.md
ven 18 déc 2026 11:20:22 EST
  ```

### 🤖 Assistant

⏵ Lecture du verdict N4 complet pour l'intégrer

- **bash** `{"command": "sed -n '1,35p' reports/rapport-n4-11-couverture-regles.md; echo '---'; sed -n '55,97p' reports/rapport-n4-11-couverture-regles.md", "description": "Read N4 report verdict and controls", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
> **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `tools/tests/test_consignes_couverture.py` (8 verts).
> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — tous ≤ 10 % comme pré-enregistré.
> **Ce qui pourrait le rendre faux** : un seul seed/lr/800 pas ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs sur mots accentués (forêt, désert, île) ; corpus train en deux casses (cas identité maj/min).
> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact su
… [5079 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents actifs et préparation de l'intégration N4

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
  ```

- **bash** `{"command": "git status --short | head -50; date", "description": "Check current working tree and time", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
ven 18 déc 2026 11:20:37 EST
  ```

### 🤖 Assistant

⏵ Inspection des journaux auto des sous-agents et de leur taille

- **bash** `{"command": "du -sh journal/sessions/0eeb6148-* journal/sessions/412fbc00-* journal/sessions/21c78ae0-* journal/sessions/29c6617f-* journal/sessions/28a700c4-* journal/sessions/e17851a3-* 2>/dev/null; echo '---'; ls -la journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109 journal/sessions/412fbc00- … [174 caractères tronqués]`

  ```
184K	journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109
128K	journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a
216K	journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f
436K	journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17
---
journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109:
total 184
drwxr-xr-x. 1 stephane stephane     80 18 déc 11:17 .
drwxr-xr-x. 1 stephane stephane  33352 18 déc 11:17 ..
-rw-r--r--. 1 stephane stephane  24240 18 déc 11:17 digest.md
-rw-r--r--. 1 stephane stephane   1944 18 déc 11:17 rapport.md
-rw-------. 1 stephane stephane 156061 18 déc 11:15 session.v4.jsonl.zstd

journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a:
total 128
drwxr-xr-x. 1 stephane stephane    80 18 déc 11:18 .
drwxr-xr-x. 1 stephane stephane 33352 18 déc 11:17 ..
-rw-r--r--. 1 stephane stephane 27204 18 déc 11:17 digest.md
-rw-r--r--. 1 stephane stephane  2639 18 déc 11:18 rapport.md
-rw-------. 1 stephane stephane 96553 18 déc 11:15 session.v4.jsonl.zstd
  ```

### 🤖 Assistant

⏵ Mesure des nouveaux documents de roadmap et préparation du bilan

- **bash** `{"command": "wc -w docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/roadmap-a-moteur.md docs/pilotage/roadmap-b-intelligence.md docs/pilotage/roadmap-n-natif.md docs/pilotage/roadmap-r-lecteur.md docs/pilotage/manques.md docs/pilotage/references-non-regression.md docs/pilotage/backlo … [150 caractères tronqués]`

  ```
1525 docs/pilotage/en-cours.md
 2155 docs/pilotage/roadmap.md
  728 docs/pilotage/roadmap-a-moteur.md
  684 docs/pilotage/roadmap-b-intelligence.md
  956 docs/pilotage/roadmap-n-natif.md
 1937 docs/pilotage/roadmap-r-lecteur.md
  734 docs/pilotage/manques.md
  675 docs/pilotage/references-non-regression.md
  888 docs/pilotage/backlog/dependances.md
10282 total
---
ven 18 déc 2026 11:20:56 EST
  ```

### 🤖 Assistant

⏵ Validation du test N4 pendant la fin du sous-agent

- **bash** `{"command": "timeout 60 python3 tools/tests/test_consignes_couverture.py 2>&1 | tail -12; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run N4 coverage test file", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
8 tests OK
EXIT:0
  ```

### 🤖 Assistant

⏵ Vérification de la fin du sous-agent N4

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [running] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
  ```

### 🤖 Assistant

⏵ Mise à jour de la fiche N4 et de la page natif avec N4.11

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/backlog/N4-usage-sft.md'); t=p.read_text(); o=t\nold=\"**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) : 27/40 (lr 1e-4) et 3 … [3315 caractères tronqués]`

  ```
N4 docs ok
  ```

### 🤖 Assistant

⏵ Vérification du test A6.2 de référence (contrôle de base)

- **bash** `{"command": "timeout 120 python3 -m unittest tools.tests.test_a62_routage_appris 2>&1 | tail -8; echo \"EXIT:${PIPESTATUS[0]}\"; date", "description": "Run A6.2 baseline test suite", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
........
----------------------------------------------------------------------
Ran 8 tests in 9.354s

OK
EXIT:0
ven 18 déc 2026 11:21:36 EST
  ```

### 🤖 Assistant

⏵ Contrôle de l'avancement de l'audit documentaire

- **bash** `{"command": "git status --short | grep -v '^?? journal' | head -50; echo '---'; date", "description": "Check for doc audit edits in working tree", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_consignes_couverture.py
?? tools/tests/test_consignes_couverture.py
---
ven 18 déc 2026 11:21:40 EST
  ```

### 👤 Utilisateur

Agent 21c78ae0-fc27-47ac-90e8-72987dbdc92f sent a message: 
⏵ 1. fait — Porte N4.11 atteinte sur split par donnée : 73/80 exact = 91,25 % (préfixe identique) sur 8 règles × 10 mots tenus, toutes règles couvertes au train (98 paires/règle, 784, graine 0, fuite 0) ; E160 138/160 (86,25 %), témoin mots vus 389/392 (99,23 %).
2. fichiers — tools/generer_consignes_couverture.py ; tools/tests/test_consignes_couverture.py (8 tests OK) ; work/n4-couverture/ (corpus, jeux, q28-couverture.pt, logs, preregistrement.md) ; reports/rapport-n4-11-couverture-regles.md ; reports/resultats-n4-11-couverture.json (strict).
3. mesure — PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-couverture/q28-couverture.pt ; puis eval_split.py greedy 32 o : exact 73/80, par règle repete 9, maj 7, min 8, deux 10, parentheses 10, guillemets 10, crochets 9, trois_fois 10.
4. contrôle négatif — base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80 dont 10 repete recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 ; fuite mots tenus dans train 0 occurrence — tous seuils pré-enregistrés ≤10 % respectés.
5. ce qui pourrait le rendre faux — un seul run/seed (corpus 0, torch 1), lr 1e-4, 800 pas, lot 4 ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs E80 sur mots accentués (forêt, désert, île) ; corpus en deux casses dont cas identité maj/min.
6. limites — non testé : règle inédite zéro-shot (0/98 en N4.10), génération libre hors Q:/R:, stabilité multi-seed/lr/pas, factorisation interne règle/donnée ; pré-enregistrement gelé avant train (work/n4-couverture/preregistrement.md, sha256 ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822).
7. prochaine action — marquer N4.11 dans backlog/roadmap (couvrir chaque règle suffit pour les mots tenus ; zéro-shot règle reste nul) et traiter la fragilité aux diacritiques avant R31.
8. diff d'état — N4.11 mesuré : split par donnée à 8 règles couvertes 73/80 exact (91,25 %) sur mots tenus, contrôles négatifs 0/80, fuite 0 ; la couverture des règles suffit sur mots tenus, le zéro-shot de règle reste 0/98.
9. commit — aucun (aucun git add ; aucun fichier existant modifié, checkpoints existants intacts).
10. blocage — aucun.

### 🤖 Assistant

⏵ Relance du sous-agent v14 en brief ultra-léger (sérialisation du chef)

- **subagent** `{"description": "N6.6f v14 série checkpoint (léger)", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis JAMAIS un fichier de plus de 100 lignes d'un coup, et JAMAIS un `.npz`/`.json` de données avec read ; inspecte les clés par  … [2179 caractères tronqués]`

  ```
started subagent 721fddf8-5b28-4d01-bb12-3cea7d856a8e
  ```

### 👤 Utilisateur

Background subagent 21c78ae0-fc27-47ac-90e8-72987dbdc92f finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — Porte N4.11 atteinte sur split par donnée : 73/80 exact = 91,25 % (préfixe identique) sur 8 règles × 10 mots tenus, toutes règles couvertes au train (98 paires/règle, 784, graine 0, fuite 0) ; E160 138/160 (86,25 %), témoin mots vus 389/392 (99,23 %).
2. fichiers — tools/generer_consignes_couverture.py ; tools/tests/test_consignes_couverture.py (8 tests OK) ; work/n4-couverture/ (corpus, jeux, q28-couverture.pt, logs, preregistrement.md) ; reports/rapport-n4-11-couverture-regles.md ; reports/resultats-n4-11-couverture.json (strict).
3. mesure — PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-couverture/q28-couverture.pt ; puis eval_split.py greedy 32 o : exact 73/80, par règle repete 9, maj 7, min 8, deux 10, parentheses 10, guillemets 10, crochets 9, trois_fois 10.
4. contrôle négatif — base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80 dont 10 repete recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 ; fuite mots tenus dans train 0 occurrence — tous seuils pré-enregistrés ≤10 % respectés.
5. ce qui pourrait le rendre faux — un seul run/seed (corpus 0, torch 1), lr 1e-4, 800 pas, lot 4 ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs E80 sur mots accentués (forêt, désert, île) ; corpus en deux casses dont cas identité maj/min.
6. limites — non testé : règle inédite zéro-shot (0/98 en N4.10), génération libre hors Q:/R:, stabilité multi-seed/lr/pas, factorisation interne règle/donnée ; pré-enregistrement gelé avant train (work/n4-couverture/preregistrement.md, sha256 ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822).
7. prochaine action — marquer N4.11 dans backlog/roadmap (couvrir chaque règle suffit pour les mots tenus ; zéro-shot règle reste nul) et traiter la fragilité aux diacritiques avant R31.
8. diff d'état — N4.11 mesuré : split par donnée à 8 règles couvertes 73/80 exact (91,25 %) sur mots tenus, contrôles négatifs 0/80, fuite 0 ; la couverture des règles suffit sur mots tenus, le zéro-shot de règle reste 0/98.
9. commit — aucun (aucun git add ; aucun fichier existant modifié, checkpoints existants intacts).
10. blocage — aucun.

### 🤖 Assistant

⏵ Point d'étape des sous-agents actifs

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
  ```

- **bash** `{"command": "date; git status --short | grep -v '^?? journal' | head -40", "description": "Check working tree progress and time", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:22:10 EST
 M docs/implantation/plan-4-fpga-40g.md
 M docs/methode/continuite.md
 M docs/methode/mission.md
 M docs/methode/organisation-du-depot.md
 M docs/pilotage/README.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/plan-interactions.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/produit/interactions.md
 M docs/theorie/glossaire.md
 M docs/theorie/interactions-modules.md
 M docs/theorie/lecture-rapide.md
 M docs/theorie/modele-natif.md
 M docs/theorie/trois-mondes.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 🤖 Assistant

⏵ Contrôle de l'ampleur des corrections de l'audit documentaire

- **bash** `{"command": "git diff --stat -- docs/ reports/INDEX.md | tail -25; echo '---'; date", "description": "Summary of doc audit pending changes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
docs/implantation/plan-4-fpga-40g.md     | 14 ++++++++------
 docs/methode/continuite.md               |  2 +-
 docs/methode/mission.md                  |  8 +++++---
 docs/methode/organisation-du-depot.md    |  6 +++---
 docs/pilotage/README.md                  |  2 +-
 docs/pilotage/backlog/N4-usage-sft.md    |  4 +++-
 docs/pilotage/backlog/dependances.md     |  2 +-
 docs/pilotage/en-cours.md                |  4 ++--
 docs/pilotage/interlingua-6-chantiers.md | 14 ++++++++++----
 docs/pilotage/manques.md                 |  2 +-
 docs/pilotage/natif-plan.md              |  3 ++-
 docs/pilotage/plan-interactions.md       |  2 +-
 docs/pilotage/roadmap-n-natif.md         |  4 ++--
 docs/produit/interactions.md             | 28 ++++++++++++++++------------
 docs/theorie/glossaire.md                |  4 ++--
 docs/theorie/interactions-modules.md     |  4 ++++
 docs/theorie/lecture-rapide.md           |  7 ++++---
 docs/theorie/modele-natif.md             | 10 +++++-----
 docs/theorie/trois-mondes.md             |  2 +-
 reports/INDEX.md                         | 20 +++++++++++++++++++-
 20 files changed, 91 insertions(+), 51 deletions(-)
---
ven 18 déc 2026 11:22:26 EST
  ```

### 🤖 Assistant

⏵ Attente de la fin de l'audit documentaire et des autres sous-agents

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
  ```

### 🤖 Assistant

⏵ Vérification de l'état des sous-agents

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
  ```

### 🤖 Assistant

⏵ Revue anticipée des corrections de l'audit documentaire

- **bash** `{"command": "git diff -- docs/implantation/plan-4-fpga-40g.md docs/methode/continuite.md docs/methode/mission.md docs/methode/organisation-du-depot.md docs/pilotage/README.md docs/pilotage/interlingua-6-chantiers.md docs/pilotage/natif-plan.md docs/pilotage/plan-interactions.md docs/produit/interact … [291 caractères tronqués]`

  ```
diff --git a/docs/implantation/plan-4-fpga-40g.md b/docs/implantation/plan-4-fpga-40g.md
index 8fa2610ab..b1b7b3356 100644
--- a/docs/implantation/plan-4-fpga-40g.md
+++ b/docs/implantation/plan-4-fpga-40g.md
@@ -1,17 +1,19 @@
 # Plan — les quatre FPGA, le ring 40G et Hauru
 
-> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
+> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (**3/4 JTAG au 14/12** : `1-3.2` HS ; 4/4 le 10/12) mais **aucune n'est
 > énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
 > chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
 > est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
-> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
-> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
+> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la **PHY 40G
+> émet depuis le 11/12** sans que le carrier monte (0/2 liens, refclk/
… [21895 caractères tronqués]
  ```

### 👤 Utilisateur

Agent 29c6617f-51ff-48d6-88d5-bd48e15cad17 sent a message: 
Alerte audit doc (sous-agent) — 2 échecs de contrôle viennent de fichiers HORS de mon périmètre éditable, en cours de modif concurrente par vous/une autre session :
1) docs/pilotage/roadmap-n-natif.md:21 (ligne N4) a 5 cellules au lieu de 4 dans son tableau -> `bash tools/porte-tableaux.sh` sort 1. Cause : le nouveau texte N4.11 ajoute une cellule « prochaine action » après la 4e colonne ; il faut fusionner ou retirer le `|` séparateur.
2) reports/rapport-n4-11-couverture-regles.md + resultats-n4-11-couverture.json viennent d'être ajoutés ; `python3 tools/revue_documentation.py` sort 1 : en-cours dit 1143 fichiers / 1620 JSON, le disque en a 1144 / 1621.
Autres signaux hors périmètre : docs/README.md:45 dit encore utilisation.md *(daté 27/10)* alors que utilisation.md dit « Écrit le 28/11, révisé le 29/11 » (j'ai corrigé docs/pilotage/README en 29/11) ; 2 ancres cassées dans des fiches historiques reports/ : rapport-a2.6-branchement.md -> A2.6-ordonnanceur.md#le-branchement-mode-demploi-relevé-le-19-11 (ancre réelle ...--fait-le-2411) et rapport-r0.7-decision.md -> roadmap.md#programme-r--le-lecteur (section déplacée vers roadmap-r-lecteur.md).
Mes corrections (docs vivants autorisés + reports/INDEX régénéré) sont en cours ; je relance les contrôles dès que possible.

### 🤖 Assistant

⏵ Correction immédiate de la ligne N4 du tableau natif

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text()\nfor i,l in enumerate(t.splitlines(),1):\n    if l.startswith('| **N4**'):\n        print(i, len(l.split('|'))-2, l[:300])\nPY", "description": "Inspect malformed N4 table row", "workdi … [54 caractères tronqués]`

  ```
21 4 | **N4** | l'usage : génération, service, SFT, sûreté | ✅ / ⚠️ | **N4.9** analogues : 10/20 préfixe, **9/20 exact** (0/10 crochets + 9/10 trois_fois), tenues 15/20 ; **N4.10** analogie casse **0/20** (négatif) ; **N4.11** split par donnée, 8 règles couvertes : **73/80 exact (91,25 %)** sur mots tenu
  ```

- **bash** `{"command": "sed -n '21p' docs/pilotage/roadmap-n-natif.md", "description": "Print full N4 row", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
| **N4** | l'usage : génération, service, SFT, sûreté | ✅ / ⚠️ | **N4.9** analogues : 10/20 préfixe, **9/20 exact** (0/10 crochets + 9/10 trois_fois), tenues 15/20 ; **N4.10** analogie casse **0/20** (négatif) ; **N4.11** split par donnée, 8 règles couvertes : **73/80 exact (91,25 %)** sur mots tenus (E160 138/160 ; contrôles 0/80, 0/70 non-identité sans règle, 0/20 inversion casse ; porte ≥80 % atteinte ; limites 1 seed, 7/7 échecs accentués, règle inédite zéro-shot 0/98) ([N4.11](../../reports/rapport-n4-11-couverture-regles.md)) | **R31** (restitution) ou robustesse multi-seed / 34 M sur le même split ; le zéro-shot de règle inédite reste négatif
  ```

### 🤖 Assistant

⏵ Correction du tableau natif et de la date d'utilisation

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text()\nt=t.replace(\"([N4.11](../../reports/rapport-n4-11-couverture-regles.md)) | **R31** (restitution) ou robustesse multi-seed / 34 M sur le même split ; le zéro-shot de règle inédite rest … [724 caractères tronqués]`

  ```
✅ 2439 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6688 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
EXIT:0
  ```

### 🤖 Assistant

⏵ Revue du reste du diff de l'audit documentaire

- **bash** `{"command": "git diff -- docs/theorie/interactions-modules.md docs/theorie/lecture-rapide.md docs/theorie/modele-natif.md docs/theorie/trois-mondes.md reports/INDEX.md | head -220", "description": "Review remaining documentation audit diff", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrine … [3 caractères tronqués]`

  ```
diff --git a/docs/theorie/interactions-modules.md b/docs/theorie/interactions-modules.md
index 7b7469bdf..ed6936f5f 100644
--- a/docs/theorie/interactions-modules.md
+++ b/docs/theorie/interactions-modules.md
@@ -155,6 +155,10 @@ donc par sept obligations falsifiables :
 > à `rapport-i11`) ; I09 est partiel (ports et A/B négatif ; DRVM réel en features top-5
 > testé, A/B négatif ; tête hors DRVM, `torch` absent) ; I12 est partiel
 > (réseau/jeton/quota/sessions/persistance mesurés ; FUSE/OntoWave différés).
+>
+> **Mise à jour 18/12** : **I01–I13 sont mesurés/clos** — I09 clos (17/12, négatif), I12 clos
+> (17/12), I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte `porte-interlingua`
+> 128 tests ; voir [`rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md)).
 
 ## 7. Ce qui pourrait rendre cette théorie fausse
 
diff --git a/docs/theorie/lecture-rapide.md b/docs/theorie/lecture-rapide.md
index 56c1de53a..26695d433 100644
--- a/docs/theorie/lecture-rapide.md
+++ b/docs/theorie/lecture-rapide.md
@@ -3,7 +3,7 @@
 > **Ce que ce document est.** L'analyse des **techniques de lecture rapide** humaines et de ce qui manque à Drave
 > pour les r
… [12955 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Repérage de l'emplacement des entrées 18/12 dans reports/README.md

- **bash** `{"command": "sed -n '45,120p' reports/README.md", "description": "Read reports README middle section", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | **N6.2** — sonde des atomes **négative** (p 0,067/0,334) : `z` ne décode pas les atomes ; cible V14 française requise |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, corps 2,5× texte, encodeur 0,036 ms ; sidecar, pas encore la porte |
| [`rapport-flou-calibration.md`](rapport-flou-calibration.md) | **N6.2c** — degré = confiance de **présence** (τ_haut **0,01**, 0/2 922 > 0,02) ; absence non certifiable ; l'`inconnu` n'est pas la stabilité (ρ 0,19) |
| [`rapport-v14-francais.md`](rapport-v14-francais.md) | **N6.3a** — cible V14 **française** : 2 265 mots par projection, corr. 0,21, MRR 0,044 vs 0,029, p 0,013 ; ⧖ a appris le temps |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0,0288 (3×) ; noms dominent |
| [`rapport-chef-v14.md`](rapport-chef-v14.md) | **N6.3b** — chef `v14` négatif : `z(FR)→v14(EN)` MRR 0,0169 vs 0,0219 lexique et 0,0164 hasard, p 0,317 ; `z` est pauvre |
| [`rapport-chef-v14-lectures.md`](rapp
… [13100 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents en cours et l'heure

- **bash** `{"command": "date", "description": "Show current time", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:23:34 EST
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [running] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
  ```

### 🤖 Assistant

⏵ Suivi des artefacts de la vague 1 (sans lecture des rapports en cours)

- **bash** `{"command": "ls -lt work/n1-roles work/n6-6f-preuve/chef-v14 work/a62-flux-quant 2>/dev/null | head -30; echo '---'; git status --short | grep -v '^ M docs\\|^?? journal' | head -30", "description": "Check new experiment artifacts progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrine … [3 caractères tronqués]`

  ```
work/n1-roles:
total 16
-rw-r--r--. 1 stephane stephane 9824 18 déc 11:23 predictions_standard.jsonl
-rw-r--r--. 1 stephane stephane  133 18 déc 11:23 run.log
---
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 🤖 Assistant

⏵ Contrôle des fichiers produits par les relances A6.2 et v14

- **bash** `{"command": "date; ls -lt work/chef-v14 work/a62-flux-quant 2>/dev/null | head -20; echo '---'; ls -lt reports/ | head -12", "description": "Check retry subagent artifacts progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:24:01 EST
work/chef-v14:
total 0
---
total 45948
-rw-r--r--. 1 stephane stephane  161000 18 déc 11:21 INDEX.md
-rw-------. 1 stephane stephane   14961 18 déc 11:21 rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane   15655 18 déc 11:20 resultats-n4-11-couverture.json
-rw-r--r--. 1 stephane stephane   18723 18 déc 11:05 rapport-interlingua-synthese.md
-rw-r--r--. 1 stephane stephane    5096 18 déc 08:51 interlingua-synthese.json
-rw-------. 1 stephane stephane    3365 18 déc 08:51 rapport-interlingua-porte.md
-rw-------. 1 stephane stephane    3255 18 déc 08:51 interlingua-porte.json
-rw-------. 1 stephane stephane   12389 18 déc 08:48 rapport-a6.2-routage-appris.md
-rw-------. 1 stephane stephane    7918 18 déc 08:48 rapport-interlingua-decodeur-appris.md
-rw-r--r--. 1 stephane stephane   30676 18 déc 08:46 interlingua-decodeur-appris.json
-rw-r--r--. 1 stephane stephane   20669 18 déc 08:46 a6.2-routage-appris.json
[stderr]
ls: write error: Broken pipe
  ```

### 👤 Utilisateur

Agent 29c6617f-51ff-48d6-88d5-bd48e15cad17 sent a message: 
⏵ 1. fait — 31 corrections dans 15 docs vivants autorisés + reports/INDEX régénéré (18 fiches ajoutées, 1123→1141) ; 2. fichiers — docs/implantation/plan-4-fpga-40g.md, docs/methode/{continuite,mission,organisation-du-depot}.md, docs/pilotage/{README,interlingua-6-chantiers,natif-plan,plan-interactions}.md, docs/produit/interactions.md, docs/theorie/{glossaire,interactions-modules,lecture-rapide,modele-natif,parcours,trois-mondes}.md, reports/INDEX.md ; 3. mesure — `python3 tools/revue_documentation.py` code 1 (dernières lignes : 1144 fiches/1621 JSON/162 docs/113 portes/8 chapitres ; ❌ compteurs en-cours 1143/1620 vs disque 1144/1621) ; `python3 tools/taille_documents.py` code 0 (T0 max 3650/4000 ; ✅ tous les documents chargeables dans leur budget) ; `bash tools/porte-tableaux.sh` code 1 (❌ roadmap-n-natif.md:21 — 5 cellules ≠ 4 attendues ; 2439 fichiers examinés) ; 4. contrôle négatif — 0 lien cassé dans mes 15 docs, 0 ancre introduite cassée, budgets OK (organisation 1603/1800, glossaire 1180/1500, mission 763/1200, reports/README 2779/2800 inchangé), `index_reports.py --verifier`=0, aucun tableau cassé par mes edits, aucun fichier ajouté/supprimé, pas de git add/commit ; 5. ce qui pourrait le rendre faux — éditions concurrentes pendant l'audit (N4.11 + rapport/JSON n4-11 créés, roadmap-n-natif:21 cassé, en-cours non recompté) et reports/README non complété pour les fiches 18/12 ; 6. limites — cas ambigus laissés : docs/README.md:45 utilisation.md encore *(daté 27/10)* (exclu ; en-tête du fichier dit 28/11–29/11, pilotage/README corrigé en 29/11), backlog/{A5.4:135 4/4 cartes historique, I13:82 701/124 historique}, backlog/index:156 omet I (exclu), compteurs de lignes obsolètes glossaire/parcours (vision 121 vs 147, format-flux 209 vs 187, resultats 47 vs 54), reports/README sans les fiches 18/12 (budget plein), 2 ancres cassées dans fiches historiques reports/ (rapport-a2.6-branchement.md, rapport-r0.7-decision.md) signalées seules, plan-interactions §9 reste daté 16–17/12 ; 7. prochaine action — corriger roadmap-n-natif.md:21 (fusionner la 5e cellule N4) et en-cours compteurs 1144/1621, docs/README utilisation 29/11, puis relancer revue/tableaux et intégrer/committer ; 8. diff d'état — 18/12 — Audit docs vivants : 15 docs corrigés (I01–I13, JTAG 3/4, N2 34 M, renvois roadmap, compteurs), reports/INDEX régénéré (1141 fiches) ; taille verte ; revue/tableaux rouges sur edits concurrents hors périmètre (compteurs en-cours, tableau roadmap-n-natif N4). ; 9. commit — aucun ; 10. blocage — aucun pour mes corrections ; contrôles revue/tableaux bloqués par modifications concurrentes hors périmètre (roadmap-n-natif.md:21, compteurs en-cours).

### 👤 Utilisateur

Background subagent 29c6617f-51ff-48d6-88d5-bd48e15cad17 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 31 corrections dans 15 docs vivants autorisés + reports/INDEX régénéré (18 fiches ajoutées, 1123→1141)
2. fichiers — docs/implantation/plan-4-fpga-40g.md, docs/methode/{continuite,mission,organisation-du-depot}.md, docs/pilotage/{README,interlingua-6-chantiers,natif-plan,plan-interactions}.md, docs/produit/interactions.md, docs/theorie/{glossaire,interactions-modules,lecture-rapide,modele-natif,parcours,trois-mondes}.md, reports/INDEX.md
3. mesure — `python3 tools/revue_documentation.py` code 1 (1144 fiches/1621 JSON/162 doc/113 portes/8 chapitres ; ❌ compteurs en-cours 1143/1620 vs disque 1144/1621) ; `python3 tools/taille_documents.py` code 0 (T0 max 3650/4000 ; ✅ tous les documents chargeables dans leur budget) ; `bash tools/porte-tableaux.sh` code 1 (❌ docs/pilotage/roadmap-n-natif.md:21 — 5 cellules ≠ 4 attendues ; 2439 fichiers examinés)
4. contrôle négatif — 0 lien cassé dans mes 15 docs, 0 ancre introduite cassée, budgets respectés (organisation 1603/1800, glossaire 1180/1500, mission 763/1200, reports/README 2779/2800 inchangé), `index_reports.py --verifier`=0, aucun tableau cassé par mes edits, aucun fichier ajouté/supprimé, pas de git add/commit
5. ce qui pourrait le rendre faux — éditions concurrentes pendant l'audit (N4.11 + rapport/JSON n4-11 créés, roadmap-n-natif.md:21 cassé, en-cours non recompté) et reports/README non complété pour les fiches 18/12
6. limites — cas ambigus laissés : docs/README.md:45 utilisation.md encore *(daté 27/10)* (exclu ; en-tête dit 28/11–29/11, pilotage/README corrigé en 29/11), backlog/{A5.4:135 4/4 cartes historique, I13:82 701/124 historique}, backlog/index:156 omet I (exclu), compteurs de lignes obsolètes glossaire/parcours (vision 121 vs 147, format-flux 209 vs 187, resultats 47 vs 54), reports/README sans les fiches 18/12 (budget plein), 2 ancres cassées dans fiches historiques reports/ (rapport-a2.6-branchement.md, rapport-r0.7-decision.md) signalées seules, plan-interactions §9 reste daté 16–17/12
7. prochaine action — corriger roadmap-n-natif.md:21 (fusionner la 5e cellule N4) et en-cours compteurs 1144/1621, docs/README utilisation 29/11, puis relancer revue/tableaux et intégrer/committer
8. diff d'état — 18/12 — Audit docs vivants : 15 docs corrigés (I01–I13, JTAG 3/4, N2 34 M, renvois roadmap, compteurs), reports/INDEX régénéré (1141 fiches) ; taille verte ; revue/tableaux rouges sur edits concurrents hors périmètre (compteurs en-cours, tableau roadmap-n-natif N4).
9. commit — aucun
10. blocage — aucun pour mes corrections ; contrôles revue/tableaux bloqués par modifications concurrentes hors périmètre (roadmap-n-natif.md:21, compteurs en-cours)

### 🤖 Assistant

⏵ Lancement du sous-agent « adaptateur v14 fins-de-mots » (pièce 2 de N6.6f)

- **subagent** `{"description": "N6.6f adaptateur mots v14", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un fichier de plus de 100 lignes d'un coup ; utilise `sed -n 'a,bp'` et `grep -n 'def '` ; n'ouvre aucun gros JSON avec read.  … [2586 caractères tronqués]`

  ```
started subagent 425aee4a-285a-40d5-b8f4-5cf6bdc334a7
  ```

### 🤖 Assistant

⏵ Corrections résiduelles d'audit (compteurs de lignes, backlog, ancres)

- **bash** `{"command": "grep -rn \"121\\|209 lignes\\|47 lignes\\|A, B, N, R et l'ordre\" docs/theorie/glossaire.md docs/theorie/parcours.md docs/pilotage/backlog/index.md docs/methode/organisation-du-depot.md 2>/dev/null | head -30; echo '---'; grep -n \"programme-r\\|programme-r--\" reports/rapport-r0.7-deci … [230 caractères tronqués]`

  ```
docs/theorie/glossaire.md:60:**Si tu ne lis qu'un document, lis [la vision](vision.md)** (121 lignes) : c'est la
docs/theorie/glossaire.md:73:3. **[le format DRVF](../implantation/format-flux.md)** (209 lignes) — le format `DRVF` : ce qu'est une trace,
docs/theorie/glossaire.md:76:4. **[la méthode des résultats](../methode/resultats.md)** (47 lignes) — ce qu'un résultat doit porter
docs/pilotage/backlog/index.md:156:- [La roadmap unique](../roadmap.md) — les programmes A, B, N, R et l'ordre du jour.
---
53:  [le lecteur](../docs/pilotage/roadmap.md#programme-r--le-lecteur)
87:  [le backlog A2.6](../docs/pilotage/backlog/A2.6-ordonnanceur.md) · [le mode d'emploi](../docs/pilotage/backlog/A2.6-ordonnanceur.md#le-branchement-mode-demploi-relevé-le-19-11)
  ```

### 🤖 Assistant

⏵ Mise à jour des compteurs de lignes, du backlog et des ancres historiques

- **bash** `{"command": "wc -l docs/theorie/vision.md docs/implantation/format-flux.md docs/methode/resultats.md; grep -n \"^## \" docs/pilotage/backlog/A2.6-ordonnanceur.md | head -10; python3 - <<'PY'\nimport pathlib\ndef rep(path, pairs):\n    p=pathlib.Path(path); t=p.read_text(); o=t\n    for a,b in pairs: … [1363 caractères tronqués]`

  ```
147 docs/theorie/vision.md
  187 docs/implantation/format-flux.md
   54 docs/methode/resultats.md
  388 total
9:## Le besoin
16:## L'état
28:## Le contrat
37:## Portes
43:## Contrôles négatifs
49:## Ce qui pourrait le rendre faux
55:## Étapes
65:## Voir aussi
71:## Le branchement, mode d'emploi (relevé le 19/11 ; fait le 24/11)
  ```

### 🤖 Assistant

⏵ Correction de l'ancre historique A2.6 et vérification des ancres

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\ndef slug(s):\n    s=re.sub(r'`','',s).strip().lower().replace('—','').replace('–','')\n    out=[]\n    for ch in s:\n        if ch.isalnum() or ch in '-_': out.append(ch)\n        elif ch==' ': out.append('-')\n    return ''.join(out)\np=pathlib.Path … [1384 caractères tronqués]`

  ```
heading: ## Le branchement, mode d'emploi (relevé le 19/11 ; fait le 24/11) slug: le-branchement-mode-demploi-relevé-le-1911--fait-le-2411
bad anchors docs: 0
[]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents actifs (N1 rôles, A6.2, v14)

- **bash** `{"command": "date; git status --short | grep -v '^ M docs\\|^ M reports/INDEX\\|^?? journal' | head -40; echo '---'; ls -lt reports/ | head -12", "description": "Check new files and latest reports from active agents", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:24:37 EST
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/rapport-a2.6-branchement.md
 M reports/rapport-r0.7-decision.md
?? reports/n1-decodage-roles.json
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/a62_flux_quant.py
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
---
total 45960
-rw-------. 1 stephane stephane    7511 18 déc 11:24 rapport-a2.6-branchement.md
-rw-r--r--. 1 stephane stephane    9884 18 déc 11:24 n1-decodage-roles.json
-rw-r--r--. 1 stephane stephane    3014 18 déc 11:24 rapport-r0.7-decision.md
-rw-r--r--. 1 stephane stephane  161000 18 déc 11:21 INDEX.md
-rw-------. 1 stephane stephane   14961 18 déc 11:21 rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane   15655 18 déc 11:20 resultats-n4-11-couverture.json
-rw-r--r--. 1 stephane stephane   18723 18 déc 11:05 rapport-interlingua-synthese.md
-rw-r--r--. 1 stephane stephane
… [327 caractères tronqués]
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
  ```

### 🤖 Assistant

⏵ Lecture anticipée du JSON N1 rôles pour préparer l'intégration

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n1-decodage-roles.json'))\nprint(d.keys())\nfor k in ['verdict','resultats','synthese','controles','modes']:\n    if k in d: print(k, json.dumps(d[k],ensure_ascii=False)[:1800])\nPY", "description": "Inspect N1 role decoding JSON  … [71 caractères tronqués]`

  ```
dict_keys(['schema', 'version', 'ligne', 'modele', 'modele_sha256', 'data', 'roles_vocabulaire', 'roles_n', 'max_octets', 'controles_negatifs', 'resultats'])
resultats {"standard": {"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "tp": 70, "fp": 83, "fn": 102, "duree_s": 39.3, "echecs": [{"id": "reel-00", "texte": "Le chat de la voisine qui dort sur le toit se réveille.", "attendu": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille", "obtenu": "RSN1|possession=de la voisine>chat;qualite=qui dort sur le toit se réveille>la", "parse": true}, {"id": "reel-01", "texte": "J'ai vu l'homme avec le télescope.", "attendu": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu", "obtenu": "RSN1|agent=j'ai>vu;moyen=avec le télescope>vu;patient=l'homme>vu;predicat=avec le télescope>vu", "parse": true}, {"id": "reel-03", "texte": "Il a couru pour attraper le bus.", "attendu": "RSN1|agent=il>couru;but=pour attraper le bus>couru", "obtenu": "RSN1|agent=il>couru;but=pour attraper le bus>cou
… [768 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du §9 de plan-interactions signalé par l'audit

- **bash** `{"command": "grep -n \"^## \\|2026-12-16\\|2026-12-17\\|I13\" docs/pilotage/plan-interactions.md | tail -30", "description": "Inspect plan-interactions late sections", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
5:> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-18 : planification détaillée v3 (I09 et I12 clos le 17/12 ; I13 Interlingua mesuré les 17–18/12 — voir [`programme-i.md`](programme-i.md) et [`interlingua-6-chantiers.md`](interlingua-6-chantiers.md)).**
10:## 1. Principes d'exécution
26:## 2. Arborescence cible (proposée, non créée en v0)
48:## 3. Vagues et ordre
63:## 4. Ce que chaque vague livre, fichier par fichier
142:## 5. Portes à créer (et ce qu'elles vérifient)
160:## 6. Parallélisation et coexistence avec l'autre session
173:## 7. Questions humaines (non bloquantes)
185:## 8. Definition of done
193:## 9. Exécution au 16/12/2026
  ```

### 🤖 Assistant

⏵ Suivi des nouveaux fichiers de la vague 1

- **bash** `{"command": "date; git status --short | grep '^??' | head -40", "description": "List untracked artifacts from active subagents", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:24:51 EST
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-quant.json
?? reports/n1-decodage-roles.json
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/a62_flux_quant.py
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 🤖 Assistant

⏵ Point d'étape sur les trois sous-agents restants

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [running] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
  ```

### 🤖 Assistant

⏵ Inspection des résultats N1 rôles (JSON déjà écrit)

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n1-decodage-roles.json'))\nfor k,v in d['resultats'].items():\n    if isinstance(v,dict): print(k, {x:v.get(x) for x in ('n','exact','exact_taux','parse','f1_faits','duree_s') if x in v})\nprint('roles_n', d.get('roles_n'), 'roles … [212 caractères tronqués]`

  ```
standard {'n': 61, 'exact': 9, 'exact_taux': 0.1475, 'parse': 61, 'f1_faits': 0.4308, 'duree_s': 39.3}
roles {'n': 61, 'exact': 8, 'exact_taux': 0.1311, 'parse': 61, 'f1_faits': 0.373, 'duree_s': 34.2}
roles_octets {'n': 61, 'exact': 8, 'exact_taux': 0.1311, 'parse': 61, 'f1_faits': 0.373, 'duree_s': 34.3}
roles_n 25 roles_vocabulaire ['agent', 'attribut', 'but', 'cause', 'complement', 'complément', 'concession', 'consequence', 'contenu', 'destinataire', 'groupe nominal', 'groupe_nominal', 'hypothese', 'instrument', 'lieu', 'maniere', 'moyen', 'patient', 'possession', 'predicat', 'qualite', 'qualité', 'source', 'temps', 'theme']
controles {'roles_inconnus_refuses': True, 'malformees_refusees': True, 'valides_acceptees': True, 'prefixe_force': True, 'role_hors_vocab_refuse_au_masque': True, 'json_nan_refuse': True, 'json_infinity_refuse': True, 'json_strict_ok': True, 'exemples_inconnus': ['RSN1|sujet=le chat>dort', 'RSN1|objet=le chat>dort', 'RSN1|role_inconnu=le chat>dort', 'RSN1|agentx=le chat>dort'], 'masque_role_vide_taille': 13, 'tout_ok': True}
  ```

### 🤖 Assistant

⏵ Inspection rapide du JSON A6.2 quant (en cours de rédaction)

- **bash** `{"command": "python3 - <<'PY'\nimport json,pathlib\np=pathlib.Path('reports/a6.2-flux-quant.json')\nif p.exists():\n d=json.load(open(p))\n print(d.keys())\n for k in ['verdict','porte','resultats','regimes','dispositif']:\n  if k in d: print(k, json.dumps(d[k],ensure_ascii=False)[:1500])\nelse: pri … [142 caractères tronqués]`

  ```
dict_keys(['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'resultats', 'verdict', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers'])
verdict {"reference_qualite": "controle_f32_appris_top1", "perplexite_reference_f32": 32.2952, "seuil_qualite_ecart_relatif_ppl": 0.01, "seuil_reduction_div10": 10.0, "reference_cout_top2_f32_par_jeton": 9317376, "reference_cout_dense_f32_par_jeton": 37269504, "meilleur_regime_qualite_egale": "int8_par_tenseur_appris_top1", "meilleur_schema": "int8_par_tenseur", "meilleur_k": 1, "meilleur_ppl_test": 32.0441, "meilleur_flux_par_jeton": 1164792, "meilleur_reduction_vs_top2_f32": 7.9992, "meilleur_reduction_vs_dense_f32": 31.9967, "porte_div10_atteinte_vs_top2_f32": false, "porte_div10_atteinte_vs_dense_f32": true, "bits_max_pour_div10_vs_top2_a_k1": 6.4, "note": "÷10 vs routeur existant top-2 f32 : NON ATTEINT ; ÷10 vs dense f32 : ATTEINT. À k=1, diviser le flux top-2 f32 par 10 exige <= 6.4 bits/paramètre (hors échelles) ; int8 donne ~÷8, f16 ~÷4."}
resultats {"controle_f32_appris_top1": {"description": "référence : f32, politique apprise top-1", "schema_quantification": "f32", "schema_flux": "f32", "mode_politique
… [2854 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la finalisation des rapports N1 rôles et A6.2

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n1-decodage-roles.md reports/rapport-a6.2-flux-quant.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md 2>/dev/null", "description": "Check creation of active subagent reports", "workdir": "/home/stephane/Da … [32 caractères tronqués]`

  ```
ven 18 déc 2026 11:25:19 EST
-rw-------. 1 stephane stephane 4373 2026-12-18 11:25 reports/rapport-n1-decodage-roles.md
[exit code: 2]
  ```

### 👤 Utilisateur

Agent 28a700c4-7d6d-447d-8127-67fa45404823 sent a message: 
Tâche terminée — verdict NÉGATIF NOMMÉ : restreindre le décodage N1 neural aux rôles connus n'améliore pas l'exact/F1 sur les 61 phrases réelles.

Fichiers créés (aucun fichier existant modifié, aucun commit/git add) :
- tools/n1_decodage_roles.py
- tools/tests/test_n1_decodage_roles.py
- reports/rapport-n1-decodage-roles.md
- reports/n1-decodage-roles.json (JSON strict, sans NaN/Infinity)
- work/n1-roles/{predictions_standard,predictions_roles,predictions_roles_octets}.jsonl + run.log

Mesure : CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --modes standard,roles,roles_octets --limite 61 --max-octets 320 --device cuda --json reports/n1-decodage-roles.json --sorties-dir work/n1-roles
Checkpoint : work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt, sha256 6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252.
Vocabulaire : 25 rôles connus (union corpus entraînement brut 24 + normalisé 22 + ROLES_CONNUES de modele_natif_3niveaux.py).

Résultats (61 réelles) :
- greedy standard : 9/61 exact (14,75 %), parse 61/61, F1 0,4308, 39,3 s — reproduit exactement le rapport de décodage.
- greedy rôles connus : 8/61 exact (13,11 %), parse 61/61, F1 0,3730, 34,2 s.
- rôles connus + octets de l'entrée : 8/61 exact (13,11 %), parse 61/61, F1 0,3730, 34,3 s ; 0/61 sortie différente de la variante rôles.
Le masque de rôles modifie 39/61 sorties mais perd 1 exact et baisse le F1.

Contrôles négatifs : rôles hors vocabulaire (sujet, objet, role_inconnu, agentx) refusés par l'automate/masque ; 12 chaînes malformées refusées ; préfixe RSN1| forcé ; JSON strict refuse NaN/Infinity/-Infinity et la sortie n'en contient aucun. Test unitaire rapide : CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py → OK.

Limites : un seul checkpoint, jeu réel brut work/n1-neural/test_reel_64.jsonl (le baseline publié porte sur ce fichier ; work/n1-naturel-10x/test_reel_64_norm.jsonl a des rôles normalisés et n'a pas été rejoué), pas de beam/reranking/réentraînement, contrainte forme/cible limitée à l'alphabet d'octets (pas de sous-chaînes exactes). Ce qui pourrait rendre faux : vocabulaire large 25 rôles et greedy standard déjà parse 61/61 ; un vocabulaire strictement normalisé 22 ou un autre checkpoint pourrait différer.

Ligne d'état proposée pour en-cours (non écrite car seuls les fichiers autorisés pouvaient être créés) : « N1 décodage par rôles : négatif nommé — masque de rôles connus 8/61 exact F1 0,3730 vs greedy standard 9/61 F1 0,4308 (61 réelles, q28_nat_grand_continue_mix_16000.pt, sans réentraînement) ; contrainte d'octets entrée sans effet ; ne pas imposer le masque. »
Blocage : aucun. Commit : aucun.

### 🤖 Assistant

⏵ Lancement du sous-agent robustesse N4.12 (contrôle 34 M et 1 200 pas)

- **subagent** `{"description": "N4.12 robustesse N4.11", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes (sed/grep) ; n'ouvre pas les .jsonl en entier ; pas de récit de tâtonnement.\n\nOBJECTIF : r … [2337 caractères tronqués]`

  ```
started subagent c0ba5e11-7a78-494e-8a6d-53c85a3414f0
  ```

### 👤 Utilisateur

Background subagent 28a700c4-7d6d-447d-8127-67fa45404823 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — négatif nommé : greedy standard 9/61 exact, F1 0,4308 ; rôles connus 8/61, F1 0,3730 ; rôles+octets entrée 8/61, F1 0,3730 ; masque modifie 39/61 sorties sans gagner.
⏵ 2. fichiers — `tools/n1_decodage_roles.py`, `tools/tests/test_n1_decodage_roles.py`, `reports/rapport-n1-decodage-roles.md`, `reports/n1-decodage-roles.json`, `work/n1-roles/`.
⏵ 3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --modes standard,roles,roles_octets --limite 61 --json reports/n1-decodage-roles.json --sorties-dir work/n1-roles` → standard 9/61, F1 0,4308 (39,3 s) ; roles 8/61, F1 0,3730 (34,2 s) ; roles_octets 8/61, F1 0,3730 (34,3 s) ; sha256 modèle `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`.
⏵ 4. contrôle négatif — rôles `sujet`, `objet`, `role_inconnu`, `agentx` refusés ; 12 chaînes malformées refusées ; JSON strict refuse `NaN`/`Infinity`/`-Infinity` ; test `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py` OK.
⏵ 5. ce qui pourrait le rendre faux — vocabulaire large de 25 rôles (variantes accentuées et normalisées) ; le greedy standard parse déjà 61/61, donc le masque ne répare rien et dévie le choix ; vocabulaire normalisé 22 ou autre checkpoint non testé.
⏵ 6. limites — un seul checkpoint, 61 phrases réelles brutes (`work/n1-naturel-10x/test_reel_64_norm.jsonl` non rejoué), pas de beam/reranking/réentraînement, contrainte forme/cible limitée à l'alphabet d'octets, pas de sous-chaînes exactes.
⏵ 7. prochaine action — ne pas imposer le masque de rôles par défaut ; tester reclassement par score/perte structurée ou contrainte de sous-chaînes exactes sur checkpoint normalisé.
⏵ 8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N1 décodage par rôles : négatif nommé — masque de rôles connus 8/61 exact F1 0,3730 vs greedy standard 9/61 F1 0,4308 (61 réelles, q28_nat_grand_continue_mix_16000.pt, sans réentraînement) ; contrainte d'octets entrée sans effet ; ne pas imposer le masque. »
⏵ 9. commit — aucun.
⏵ 10. blocage — aucun.

### 🤖 Assistant

⏵ Intégration du verdict N1 rôles (négatif) dans la page natif

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text(); o=t\nold=\"adaptateur + repli 8/8, décodage négatif 8/61 vs 9/61. **N1 neural** :\"\nnew=\"adaptateur + repli 8/8, décodage négatif 8/61 vs 9/61 ; **décodage par rôles** négatif : 8/61 … [428 caractères tronqués]`

  ```
ok
  ```

### 🤖 Assistant

⏵ Suivi des rapports A6.2 et v14 en cours

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-quant.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md 2>/dev/null; echo '---'; ls -lt work/chef-v14 work/adaptateur-v14 work/n4-robustesse 2>/dev/null | head  … [122 caractères tronqués]`

  ```
ven 18 déc 2026 11:25:45 EST
---
work/chef-v14:
total 0
  ```

### 🤖 Assistant

⏵ Allègement de reports/README.md pour accueillir les fiches du 18/12

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-tagger-h50.md`]'):\n        lines[i]='| [`rapport-tagger-h50.md`](rapport-tagger-h50.md) | **W2** — tagger : 402 **0,96 … [711 caractères tronqués]`

  ```
2736 reports/README.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Vérification des sous-agents restants

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
  ```

- **bash** `{"command": "date; ls -lt reports/ | head -12; echo '---'; git status --short | grep '^??' | head -30", "description": "Check latest reports and untracked files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:26:00 EST
total 46000
-rw-r--r--. 1 stephane stephane   22844 18 déc 11:25 README.md
-rw-------. 1 stephane stephane    4373 18 déc 11:25 rapport-n1-decodage-roles.md
-rw-r--r--. 1 stephane stephane   29493 18 déc 11:24 a6.2-flux-quant.json
-rw-------. 1 stephane stephane    7511 18 déc 11:24 rapport-a2.6-branchement.md
-rw-r--r--. 1 stephane stephane    9884 18 déc 11:24 n1-decodage-roles.json
-rw-r--r--. 1 stephane stephane    3014 18 déc 11:24 rapport-r0.7-decision.md
-rw-r--r--. 1 stephane stephane  161000 18 déc 11:21 INDEX.md
-rw-------. 1 stephane stephane   14961 18 déc 11:21 rapport-n4-11-couverture-regles.md
-rw-r--r--. 1 stephane stephane   15655 18 déc 11:20 resultats-n4-11-couverture.json
-rw-r--r--. 1 stephane stephane   18723 18 déc 11:05 rapport-interlingua-synthese.md
-rw-r--r--. 1 stephane stephane    5096 18 déc 08:51 interlingua-synthese.json
---
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-quant.json
?? reports/n1-decodage-roles.json
?? r
… [383 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents restants et préparation des mises à jour d'état

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-quant.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md 2>/dev/null; echo '---'; ls -lt work/n4-robustesse work/chef-v14 work/adaptateur-v14 2>/dev/null | head  … [117 caractères tronqués]`

  ```
ven 18 déc 2026 11:26:11 EST
---
work/chef-v14:
total 0
  ```

### 🤖 Assistant

⏵ Validation du test N1 rôles pendant l'attente des autres sous-agents

- **bash** `{"command": "head -30 tools/tests/test_n1_decodage_roles.py; echo '---'; timeout 60 env CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/tests/test_n1_decodage_roles.py 2>&1 | tail -8; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Inspect and run N1 role decoding tests", "workdir": "/home/stepha … [37 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_n1_decodage_roles.py — masque de rôles connus, automate et JSON strict (sans torch)."""
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.n1_decodage_roles import (  # noqa: E402
    ROLES_N1_CONNUS,
    AutomateRoles,
    charger_json_strict,
    controles_negatifs,
    dumps_strict,
    octets_entree,
)


def main():
    auto = AutomateRoles()
    assert "agent" in ROLES_N1_CONNUS and "groupe nominal" in ROLES_N1_CONNUS
    assert len(ROLES_N1_CONNUS) == 25

    # Chaînes valides acceptées, chaînes malformées ou rôles inconnus refusés.
    bons = [
        b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
        "RSN1|qualité=qui dort sur le toit>réveille\n".encode("utf-8"),
        b"RSN1|groupe nominal=le chat>dort\n",
        b"RSN1|agent=le chat>dort;but=manger>chat\n",
    ]
---
décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, masque/octets/JSON strict OK
EXIT:0
  ```

### 🤖 Assistant

⏵ Vérification des compteurs courants pendant la fin des sous-agents

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -5; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-quant.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md 2>/dev/null", "description": "Check current report  … [86 caractères tronqués]`

  ```
revue de documentation · 1145 fiche(s) · 1623 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1143 fichiers, le disque en a 1145
     · compteurs : en-cours.md dit 1620 JSON, le disque en a 1623
ven 18 déc 2026 11:26:36 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents restants

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
  ```

### 🤖 Assistant

⏵ Ajout de la section 18/12 à reports/README.md

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text(); o=t\nmarker=\"## Les autres fiches — par famille\"\nsec=\"\"\"## Les fiches du 18/12\n\n- **18/12** — N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md) (**73/80 exact,  … [668 caractères tronqués]`

  ```
2780 reports/README.md
  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Contrôle de l'avancement des quatre sous-agents restants

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-quant.md 2>/dev/null; ls -lt work/n4-robustesse work/chef-v14 work/adaptateur-v14 2>/dev/null | head -30", "description": "Check active subagent work progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:26:51 EST
work/chef-v14:
total 0
  ```

### 🤖 Assistant

⏵ Inspection des processus de sous-agents en cours

- **bash** `{"command": "ps -eo pid,etime,pcpu,pmem,cmd | grep -E 'python|pytest|unittest' | grep -vE 'grep|firewalld|eqdaemon|chrome' | head -20", "description": "Check running python processes from subagents", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2478  8-12:16:05  0.1  0.0 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
 208625  8-00:20:18  0.5  0.0 /home/stephane/.local/share/pipx/venvs/docwatch/bin/python -E /home/stephane/.local/bin/docwatch --config /home/stephane/.config/docwatch/config.toml --no-browser
1146046  4-02:15:57  0.0  0.3 /usr/bin/python3.14 /usr/bin/ebook-viewer --detach /home/stephane/Downloads/agent_engineering_using_claude.epub
1146070  4-02:15:54  0.0  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.utils.safe_atexit import main; main()
1146131  4-02:15:53  0.0  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.srv.render_book import viewer_main; viewer_main()
1151057  4-02:08:30  0.0  0.4 /usr/bin/python3.14 /usr/bin/ebook-viewer --detach /home/stephane/Downloads/emergence-agentic-ai.epub
1151086  4-02:08:27  0.0  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.utils.safe_atexit import main; main()
1151162  4-02:08:26  0.0  0.0 /usr/bin/python3.14 /usr/bin/calibre-parallel --pipe-worker from calibre.srv.render_book import viewer_main; viewer_main()
1151343  4-02:08:17  0.0  0.2 /usr/bin/python3.14 /usr/bin/eboo
… [1286 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des rapports A6.2 et v14 en fin de rédaction

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-quant.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md 2>/dev/null; echo '---'; ls -lt work/n4-robustesse work/chef-v14 work/adaptateur-v14 2>/dev/null | head  … [116 caractères tronqués]`

  ```
ven 18 déc 2026 11:27:14 EST
---
work/chef-v14:
total 0
  ```

### 🤖 Assistant

⏵ Préparation de l'intégration A6.2 (lecture de la ligne actuelle de la page moteur)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nfor i,l in enumerate(pathlib.Path('docs/pilotage/roadmap-a-moteur.md').read_text().splitlines(),1):\n    if l.startswith('| **A6**'):\n        print(i, len(l)); print(l[-800:])\nPY", "description": "Inspect A6 row tail for update", "workdir": "/home/ste … [40 caractères tronqués]`

  ```
22 1456
** : top-1 0,993, top-2 0,996, k=1 4 658 688 o/jeton = **÷2 vs top-2 et ÷8 vs dense**, PPL 32,30 vs 35,99 (oracle top-1 32,39 ; dense 51,09), contrôles permuté 0,1815 / random 0,117 / surface seule 0,381 ; **porte « qualité égale, coût ÷10 » non atteinte** (÷2), **30B non relancé** (fiches [`flux`](../../reports/rapport-flux-a6.2.md) · [`chrono`](../../reports/rapport-chrono-couches.md) · [`experts`](../../reports/rapport-compteur-experts.md) · [`coupe`](../../reports/rapport-frontiere-coupe.md) · [`trace`](../../reports/rapport-trace-v3.md) · [`lot`](../../reports/rapport-placement-lot.md) · [`HC`](../../reports/rapport-a6.2-hc.md) · [`routage`](../../reports/rapport-a6.2-routage-appris.md)) ; A6.1/A6.3 ont rendu leurs négatifs ; l'élagage topologique démarre sur un modèle non quantifié |
  ```

### 🤖 Assistant

⏵ Ajout du résultat de quantification A6.2 dans la page moteur

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-a-moteur.md'); t=p.read_text(); o=t\nold=\"· [`routage`](../../reports/rapport-a6.2-routage-appris.md)) ; A6.1/A6.3 ont rendu leurs négatifs ; l'élagage topologique démarre sur un modèle non quantifié |\"\nnew=\"· [ … [979 caractères tronqués]`

  ```
['**A6**', 'apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md)', '✅ / ⏳', '**A6.2** : flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM (11,4× le fichier), le disque ne voit que le chargem']
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents restants

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [running] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
  ```

### 🤖 Assistant

⏵ Mise à jour de la fiche backlog A6.2 avec la quantification

- **bash** `{"command": "sed -n '1,45p' docs/pilotage/backlog/A6.2-moe-local.md", "description": "Read A6.2 backlog fiche current sections", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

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
… [1854 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour de la fiche A6.2 (quantification int8 et porte ÷10)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/backlog/A6.2-moe-local.md'); t=p.read_text(); o=t\nt=t.replace(\"> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../. … [1853 caractères tronqués]`

  ```
A6.2 fiche ok
  ```

### 👤 Utilisateur

Agent e17851a3-aa3e-4b2d-ba57-a61aa8c506ac sent a message: 
A6.2 flux quantifié terminé (outil créé, mesuré, testé, rapport + JSON écrits, aucun commit, aucun fichier existant modifié).

Verdict : la porte « qualité égale, coût ÷10 » n'est PAS atteinte contre le routeur existant top-2 f32 ; elle l'est contre le dense f32.
- Référence f32 reproduite exactement : appris_etat_top1 PPL test 32,2952, flux 4 658 688 o/jeton ; oracle_top2 PPL 35,987, flux 9 317 376 ; dense 37 269 504 ; fidélité top-1 0,9930 ; fuite 0.
- Meilleur régime : int8 symétrique par tenseur à k=1 → PPL test 32,0441 (ΔNLL vs réf f32 apprise top-1 = −0,00781, IC95 [−0,01947 ; +0,00283]), flux 1 164 792 o/jeton = ÷7,9992 vs top-2, ÷31,9967 vs dense.
- f16 k=1 : PPL 32,2533 (ΔNLL −0,00130 [−0,00535 ; +0,00209]), flux 2 329 344 o/jeton = ÷4 vs top-2, ÷16 vs dense.
- int8 par expert k=1 : PPL 32,3426 (+0,15 %), flux identique 1 164 792 ; k=2 f16/int8 : PPL 35,42/35,66, ÷2/÷4 vs top-2.
- Raison du négatif : à k=1, ÷10 vs top-2 exige ≤ 6,4 bits/paramètre hors échelles ; int8 = 8 bits → max théorique ÷8 (réel ÷7,9992 avec 120 o/jeton d'échelles), f16 = ÷4.
- Contrôles négatifs : int2 k=1 PPL 57,8537 (÷31,99 vs top-2 mais qualité effondrée) ; poids d'experts aléatoires PPL 62,6681 ; déterminisme écart 0 ; original bit-à-bit intact ; refus nommés SCHEME_INCONNU, VALEUR_NON_FINIE, DIVISIBILITE_EXPERT, REFUS_NAN, REFUS_DIMENSION ; JSON strict sans NaN/Inf.
- Limites : petit modèle 11,8 M, un corpus, 1 024 jetons de test, une graine, PTQ sans calibration/réentraînement, pas de run 30B.
- Commandes : `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` (15,281 s) ; `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` (11/11 OK, 7,0 s).
- Fichiers : tools/a62_flux_quant.py, tools/tests/test_a62_flux_quant.py, reports/rapport-a6.2-flux-quant.md, reports/a6.2-flux-quant.json, work/a62-flux-quant/mesure.log.

### 🤖 Assistant

⏵ Vérification de l'avancement v14 et N4.12

- **bash** `{"command": "date; ls -lt work/chef-v14 work/adaptateur-v14 work/n4-robustesse 2>/dev/null | head -30; echo '---'; git status --short | grep '^??' | head -40", "description": "Check subagent outputs and untracked files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:28:02 EST
work/chef-v14:
total 84
-rw-r--r--. 1 stephane stephane 84745 18 déc 11:27 predictions-entrainement.npz
---
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-quant.json
?? reports/chef-v14-mlp-torch.meta.json
?? reports/chef-v14-mlp-torch.npz
?? reports/n1-decodage-roles.json
?? reports/rapport-a6.2-flux-quant.md
?? reports/rapport-n1-decodage-roles.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/a62_flux_quant.py
?? tools/chef_v14_serialiser.py
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_a62_flux_quant.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 👤 Utilisateur

Background subagent e17851a3-aa3e-4b2d-ba57-a61aa8c506ac finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — porte « qualité égale, coût ÷10 » NON atteinte vs routeur top-2 f32 ; ATTEINTE vs dense f32 ; int8/tenseur k=1 PPL 32,0441 (réf. 32,2952), flux 1 164 792 o/jeton = ÷7,9992 vs top-2 (9 317 376) et ÷31,9967 vs dense (37 269 504) ; f16 k=1 PPL 32,2533, flux 2 329 344 = ÷4 vs top-2, ÷16 vs dense.
2. fichiers — tools/a62_flux_quant.py, tools/tests/test_a62_flux_quant.py, reports/rapport-a6.2-flux-quant.md, reports/a6.2-flux-quant.json, work/a62-flux-quant/mesure.log.
3. mesure — `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s ; référence f32 exacte (PPL 32,2952, oracle top-2 35,987, flux 4 658 688/9 317 376/37 269 504, fidélité 0,9930) ; tests `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` → 11/11 OK en 7,0 s.
4. contrôle négatif — int2 k=1 PPL 57,8537 (÷31,99 vs top-2 mais qualité effondrée), poids aléatoires dégradés PPL 62,6681, déterminisme écart 0, modèle original intact bit-à-bit, refus nommés SCHEME_INCONNU/VALEUR_NON_FINIE/DIVISIBILITE_EXPERT/REFUS_NAN/REFUS_DIMENSION, JSON strict rejette NaN/Inf.
5. ce qui pourrait le rendre faux — un seul corpus, une seule graine, 1 024 jetons de test ; politique entraînée sur f32 évaluée en boucle fermée sur modèle quantifié ; quantification post-entraînement sans calibration ni réentraînement ; flux = compte d'octets sans mesure matérielle ; format ≤6,4 bits/paramètre ou routage k<1 par bloc changerait le verdict coût.
6. limites — non testé : modèle 11,8 M seulement, un corpus, 1 024 jetons de test, pas de run 30B, pas de latence/bande passante réelle, int2 contrôle seulement, une graine, échelles comptées 4 o/échelle.
7. prochaine action — mesurer int6/int4 groupés avec calibration ou réentraînement, ou réduire k par bloc/partager le payload, pour viser ÷10 vs top-2 f32 ; sinon acter que la quantification f16/int8 seule ne l'atteint pas.
8. diff d'état — A6.2 flux quantifié : f16 k=1 PPL 32,2533 ÷4 vs top-2 ; int8 k=1 PPL 32,0441 flux 1 164 792 o/jeton ÷8 vs top-2, ÷32 vs dense ; porte ÷10 non atteinte vs top-2, atteinte vs dense ; contrôles et tests verts.
9. commit — aucun
10. blocage — aucun

### 🤖 Assistant

⏵ Validation du test A6.2 quantification

- **bash** `{"command": "timeout 120 ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant 2>&1 | tail -8; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run A6.2 flux quantization test suite", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
...........
----------------------------------------------------------------------
Ran 11 tests in 8.755s

OK
EXIT:0
  ```

### 🤖 Assistant

⏵ Lancement du sous-agent « calibration v14 » (pièce 3 de N6.6f)

- **subagent** `{"description": "N6.6f calibration v14", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 80 lignes ; jamais de gros JSON/npz avec read (inspecte par `python3 -c`). Écris l'outil tôt.\n\nOBJECT … [2703 caractères tronqués]`

  ```
started subagent 3c7676a7-7e44-4f6e-a8e1-d1b667700b6d
  ```

### 🤖 Assistant

⏵ Lecture du verdict A6.2 quantification pour cohérence documentaire

- **bash** `{"command": "sed -n '1,28p' reports/rapport-a6.2-flux-quant.md 2>/dev/null", "description": "Read A6.2 flux quantization verdict header", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint)
- **Chiffre** : int8 symétrique par tenseur à k=1, PPL test **32,0441** (référence f32 apprise top-1 **32,2952**, ΔNLL −0,00781 [IC95 −0,01947 ; +0,00283]), flux **1 164 792 o/jeton** = **÷7,9992** vs top-2 f32 (**9 317 376**) et **÷31,9967** vs dense f32 (**37 269 504**). **La porte « qualité égale, coût ÷10 » vs le routeur existant top-2 n'est PAS atteinte** ; elle l'est vs dense.
- **Chiffre (f16)** : k=1, PPL test **32,2533** (ΔNLL −0,00130 [−0,00535 ; +0,00209]), flux **2 329 344 o/jeton** = **÷4** vs top-2, **÷16** vs dense.
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s, JSON strict sans NaN/Inf ; 11 tests verts : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` (7,019 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_en_val.txt`, tranches disjointes 0/2048, 10000/512, 20000/1024, seq 128, politique `etat` apprise top-1, PPL test en boucle fermée sur copie du modèle (30 tenseurs d'experts quantifiés ; routeur et `dow
… [2597 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des artefacts v14 et N4.12

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md reports/rapport-calibration-v14.md 2>/dev/null; echo '---'; git status --short | grep '^??' | head -40", "description": "Check v14 and N4.1 … [82 caractères tronqués]`

  ```
ven 18 déc 2026 11:28:51 EST
-rw-r--r--. 1 stephane stephane 4632 2026-12-18 11:28 reports/rapport-chef-v14-checkpoint.md
---
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-quant.json
?? reports/chef-v14-checkpoint.json
?? reports/chef-v14-mlp-torch.meta.json
?? reports/chef-v14-mlp-torch.npz
?? reports/n1-decodage-roles.json
?? reports/rapport-a6.2-flux-quant.md
?? reports/rapport-chef-v14-checkpoint.md
?? reports/rapport-n1-decodage-roles.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/a62_flux_quant.py
?? tools/chef_v14_serialiser.py
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/tests/test_a62_flux_quant.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 🤖 Assistant

⏵ Lecture du verdict v14 checkpoint (rapport prêt)

- **bash** `{"command": "sed -n '1,35p' reports/rapport-chef-v14-checkpoint.md; echo '---'; python3 - <<'PY'\nimport json\nd=json.load(open('reports/chef-v14-checkpoint.json'))\nprint(d.keys())\nfor k in ['verdict','metriques','folds','controles_negatifs','limites']:\n    if k in d: print(k, json.dumps(d[k],ens … [154 caractères tronqués]`

  ```
# Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé

Date : 2026-12-18 · pièce **N6.6f/v14 pièce 1** · statut : **sous le lexique, non intégré**.

## Verdict

Le chef v14 MLP torch (384→64→14, ReLU, dropout 0,2, arrêt précoce, 5 folds, graine 0) est sérialisé dans un `.npz` compact avec `.meta.json` (sha256, hyperparamètres, scalers, métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement (écart max absolu 1.509e-07 ≤ tolérance 1.0e-05 ; moyenne 8.264e-09 ≤ 1.0e-06) et les métriques par fold et agrégées (égalité exacte après arrondi à 4 décimales).

**Le chef reste sous le lexique et n'est pas intégré** : MRR MLP torch 0,0209 (corr. +0.0878) < lexique 0,0262 (corr. +0.1617), écart MRR 0,0053. Le MLP bat le ridge (0,0183) et le nul (0,0168) mais pas l'instrument lexique.

## Chiffres et dispositif

| lecture | MRR moyen | écart | corr. moyenne |
|---|---:|---:|---:|
| lexique | 0,0262 | 0,0027 | +0.1617 |
| ridge | 0,0183 | 0,0009 | +0.1046 |
| mlp_torch | 0,0209 | 0,0029 | +0.0878 |
| mlp_torch_nul | 0,0168 | 0,0015 | — |

- Dispositif : 2000 paires, features `Z_mots` (384), 5 folds, graine 0, torch 2.15.0+cpu, CPU uniquement.
- Métriq
… [3659 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du test v14 checkpoint

- **bash** `{"command": "ls -l tools/tests/test_chef_v14_serialiser.py 2>/dev/null; date; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -25", "description": "Check v14 test and other subagent artifacts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:29:01 EST
  ```

### 🤖 Assistant

⏵ Ajout de la quantification A6.2 à l'index des fiches du 18/12

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text()\nold=\"A6.2 [`rapport-a6.2-routage-appris.md`](rapport-a6.2-routage-appris.md) (÷2 top-2, ÷8 dense) ;\"\nnew=\"A6.2 [`rapport-a6.2-routage-appris.md`](rapport-a6.2-routage-appris.md) (÷2 top-2, ÷8 den … [327 caractères tronqués]`

  ```
2789 reports/README.md
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents v14 et N4.12

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
  ```

- **bash** `{"command": "date; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -30; echo '---'; ls -l tools/tests/test_chef_v14_serialiser.py 2>/dev/null", "description": "Check active subagent artifacts and tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrine … [3 caractères tronqués]`

  ```
ven 18 déc 2026 11:29:15 EST
---
-rw-------. 1 stephane stephane 14887 18 déc 11:29 tools/tests/test_chef_v14_serialiser.py
  ```

### 🤖 Assistant

⏵ Vérification des tableaux et liens après les mises à jour N4/N1/A6.2

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run table and link gate after doc updates", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
✅ 2442 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6699 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
EXIT:0
  ```

### 🤖 Assistant

⏵ Vérification de la fin du sous-agent v14 checkpoint

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
  ```

### 🤖 Assistant

⏵ Contrôle de l'avancement N4.12, v14 adaptateur et calibration

- **bash** `{"command": "date; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -30; echo '---'; git status --short | grep '^??' | head -50", "description": "Check active subagent directories", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:29:47 EST
---
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-quant.json
?? reports/chef-v14-checkpoint.json
?? reports/chef-v14-mlp-torch.meta.json
?? reports/chef-v14-mlp-torch.npz
?? reports/n1-decodage-roles.json
?? reports/rapport-a6.2-flux-quant.md
?? reports/rapport-chef-v14-checkpoint.md
?? reports/rapport-n1-decodage-roles.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/resultats-n4-11-couverture.json
?? tools/a62_flux_quant.py
?? tools/chef_v14_serialiser.py
?? tools/generer_consignes_couverture.py
?? tools/n1_decodage_roles.py
?? tools/n4_robustesse.py
?? tools/tests/test_a62_flux_quant.py
?? tools/tests/test_chef_v14_serialiser.py
?? tools/tests/test_consignes_couverture.py
?? tools/tests/test_n1_decodage_roles.py
  ```

### 🤖 Assistant

⏵ Suivi de la fin des sous-agents v14/N4.12

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-n4-12-robustesse.md reports/rapport-calibration-v14.md 2>/dev/null; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -25; echo '---'; ls -lt work/chef-v14 2>/dev … [131 caractères tronqués]`

  ```
ven 18 déc 2026 11:29:58 EST
---
total 84
-rw-r--r--. 1 stephane stephane 84765 18 déc 11:28 predictions-entrainement.npz
  ```

### 🤖 Assistant

⏵ Mise à jour de l'état courant avec les résultats A6.2, N4.11 et N1 rôles

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text(); o=t\n# bullet A6.2\nold=\"- **A6.2 — flux et routage appris (17–18/12).** Flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM ; HC 1 638 400 val/j … [4977 caractères tronqués]`

  ```
ok
  en-cours · 1638 mots · 7 sections · 2 session(s) · 9 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
EXIT:0
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement de N4.12 et des pièces v14

- **bash** `{"command": "date; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -30; echo '---'; ps -eo pid,etime,cmd | grep -E 'sft_natif|eval_split|n4_robust|chef_v14|adaptateur|calibration|pytest' | grep -v grep | head -15", "description": "Check active subagent processes … [78 caractères tronqués]`

  ```
ven 18 déc 2026 11:30:24 EST
---
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [running] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
  ```

### 🤖 Assistant

⏵ Simplification de trois lignes de reports/README.md pour faire place aux fiches v14

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-memoire-horizon.md`]'):\n        lines[i]='| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — éc … [800 caractères tronqués]`

  ```
2745 reports/README.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 👤 Utilisateur

Agent 721fddf8-5b28-4d01-bb12-3cea7d856a8e sent a message: 
N6.6f/v14 pièce 1 terminée (CPU, aucun fichier existant modifié, aucun commit/git add).

Livrables créés :
- tools/chef_v14_serialiser.py (entraînement même recette/graine que chef_v14_mlp_torch.py + sérialisation + rechargement/validation + contrôles négatifs ; sous-commandes serialiser/verifier/controles ; chargement 100 % numpy sans torch)
- tools/tests/test_chef_v14_serialiser.py (10 tests)
- reports/chef-v14-mlp-torch.npz (509 505 octets, 30 tenseurs : 5 folds × w1/b1/w2/b2/x_mean/x_std ; 127 750 flottants de poids = 25 550/fold × 5 + 3 840 scalers ; sha256 330c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b37b3e)
- reports/chef-v14-mlp-torch.meta.json (sha256, hyperparamètres, scalers complets par fold, indices de test, métriques par fold, tolérances)
- reports/rapport-chef-v14-checkpoint.md (fiche verdict)
- reports/chef-v14-checkpoint.json (JSON strict, allow_nan=False, contrôles négatifs inclus)
- work/chef-v14/predictions-entrainement.npz (prédictions de référence des 5 folds)

Mesures : entraînement 5 folds 100 % conforme à reports/chef-v14-mlp-torch.json (MLP torch MRR 0.0209 / corr +0.0878 ; lexique 0.0262 / +0.1617 ; ridge 0.0183 / +0.1046 ; nul 0.0168 ; comparaison torch_bat_lexique=false). Rechargement sans torch : 2 000 paires, max_abs_diff=1.5090455107724665e-07, moyenne_abs_diff=8.264210709754552e-09 (tolérances documentées 1e-5 max / 1e-6 moyenne), métriques par fold et agrégées identiques après arrondi 4 décimales. Statut explicite : sous_le_lexique_non_integre (sous_lexique=true, integre=false).

Tests : `python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q` → 10 passed in 2.20s. Contrôles négatifs nommés : sha256_altere, tenseur_manquant (f0_w1), forme_invalide (f1_w2 (14,63) != (14,64)), prediction_divergente (fold 0, max_abs=1.242e-01).

Limites : meta non signé cryptographiquement ; reproduction dépendante de torch 2.15.0+cpu/threads/graine ; arrêt précoce conserve les poids finaux (comme le banc d'origine) ; pas de test hors etats-2k Z_mots.

Ligne pour en-cours (≤60 mots) : « N6.6f/v14 pièce 1 : checkpoint MLP torch sérialisé (reports/chef-v14-mlp-torch.npz, 509 Ko, 5 folds, 127 750 poids) + meta sha256 + rechargement numpy vérifié (écart max 1,5e-7, métriques identiques) ; chef sous le lexique (0,0209 < 0,0262), non intégré. »

### 🤖 Assistant

⏵ Lancement du sous-agent A6.2 int6/int4 groupés (suite pour viser ÷10 vs top-2)

- **subagent** `{"description": "A6.2 flux int6/int4 groupés", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un fichier de plus de 80 lignes d'un coup ; utilise `grep -n 'def '` et `sed -n 'a,bp'` ; n'ouvre pas les gros JSON avec rea … [2573 caractères tronqués]`

  ```
started subagent 7dde7bc7-f4fe-4f24-a241-76cf21dcc90d
  ```

### 👤 Utilisateur

Background subagent 721fddf8-5b28-4d01-bb12-3cea7d856a8e finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — checkpoint MLP torch 5 folds sérialisé et rechargé : 127 750 poids (25 550/fold × 5) + 3 840 scalers, 509 505 octets ; MLP MRR 0,0209 / corr +0,0878 < lexique 0,0262 / +0,1617, **sous le lexique, non intégré**.
2. fichiers — tools/chef_v14_serialiser.py, tools/tests/test_chef_v14_serialiser.py, reports/chef-v14-mlp-torch.npz, reports/chef-v14-mlp-torch.meta.json, reports/rapport-chef-v14-checkpoint.md, reports/chef-v14-checkpoint.json, work/chef-v14/predictions-entrainement.npz.
3. mesure — `work/venv-torch/bin/python tools/chef_v14_serialiser.py serialiser` puis `python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q` → 10 passed ; rechargement : 2 000 paires, max_abs 1,509e-07 / moyenne 8,264e-09 (tolérance 1e-5 / 1e-6), métriques identiques (sha256 330c22d7…7b3e).
4. contrôle négatif — échouent avec refus nommés : sha256 altéré → `sha256_altere` ; tenseur manquant → `tenseur_manquant` (f0_w1) ; mauvaise forme → `forme_invalide` (f1_w2 (14,63)≠(14,64)) ; poids b2 altéré → `prediction_divergente` (fold 0).
5. ce qui pourrait le rendre faux — dépendance à torch 2.15.0+cpu, threads CPU, graine et ordre du split ; arrêt précoce conserve les poids finaux (comme le banc d'origine) ; reconstruction float64 depuis poids float32 ; meta non signé (sha non scellé).
6. limites — non testé : entrées hors `work/nuit-27-11/etats-2k.npz`, autres features (`Z_moyenne`, `Z_derniere`, `Z_max`), GPU, export ONNX/safetensors, intégration (volontairement absente).
7. prochaine action — pièce suivante de N6.6f/v14 ; ne pas intégrer le chef tant qu'il reste sous le lexique.
8. diff d'état — N6.6f/v14 pièce 1 : checkpoint MLP torch sérialisé (reports/chef-v14-mlp-torch.npz, 509 Ko, 5 folds, 127 750 poids) + meta sha256 + rechargement numpy vérifié (écart max 1,5e-7, métriques identiques) ; chef sous le lexique (0,0209 < 0,0262), non intégré.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Validation du test v14 checkpoint après livraison

- **bash** `{"command": "timeout 60 python3 -m pytest tools/tests/test_chef_v14_serialiser.py -q 2>&1 | tail -5; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run v14 checkpoint tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
..........                                                               [100%]
10 passed in 2.09s
EXIT:0
  ```

### 🤖 Assistant

⏵ Suivi des quatre sous-agents actifs

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n4-12-robustesse.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; echo '---'; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 work/a62-flux-int … [137 caractères tronqués]`

  ```
ven 18 déc 2026 11:31:08 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
---
work/n4-robustesse:
total 24
-rw-r--r--. 1 stephane stephane  704 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane 3391 18 déc 11:30 manifest.json
-rw-r--r--. 1 stephane stephane 5038 18 déc 11:30 rapport-pre-enregistrement.md
-rw-r--r--. 1 stephane stephane 4556 18 déc 11:30 preregistrement.md
  ```

### 🤖 Assistant

⏵ Vérification du graphe du backlog après mises à jour des fiches

- **bash** `{"command": "python3 tools/verifie_backlog.py | tail -10; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Validate backlog graph after fiche updates", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== GRAPHE DU BACKLOG ===
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
EXIT:0
  ```

### 🤖 Assistant

⏵ Suivi de l'entraînement N4.12 (34 M)

- **bash** `{"command": "tail -4 work/n4-robustesse/bras-a-34m-800-train.log 2>/dev/null; echo '---'; date; ls -lt work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -15", "description": "Check N4.12 training progress and v14 dirs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
pas 200 · perte 0.2280
pas 300 · perte 0.2606
pas 400 · perte 0.0066
pas 500 · perte 0.0040
---
ven 18 déc 2026 11:31:21 EST
  ```

### 🤖 Assistant

⏵ Vérification de l'état des sous-agents actifs

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [running] — A6.2 flux int6/int4 groupés
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement des entraînements et des rapports en cours

- **bash** `{"command": "date; tail -3 work/n4-robustesse/bras-a-34m-800-train.log 2>/dev/null; echo '---'; ls -lt reports/ | head -8; echo '---'; ls -lt work/adaptateur-v14 work/calibration-v14 work/a62-flux-int6 2>/dev/null | head -20", "description": "Monitor active subagent experiments", "workdir": "/home/s … [42 caractères tronqués]`

  ```
ven 18 déc 2026 11:31:34 EST
}
code 0
end 2026-12-18 16:31:31 UTC
---
total 46656
-rw-r--r--. 1 stephane stephane    5038 18 déc 11:30 rapport-n4-12-robustesse.md
-rw-r--r--. 1 stephane stephane   23214 18 déc 11:30 README.md
-rw-r--r--. 1 stephane stephane    4652 18 déc 11:29 rapport-chef-v14-checkpoint.md
-rw-r--r--. 1 stephane stephane    6455 18 déc 11:28 chef-v14-checkpoint.json
-rw-r--r--. 1 stephane stephane  122593 18 déc 11:28 chef-v14-mlp-torch.meta.json
-rw-r--r--. 1 stephane stephane  509505 18 déc 11:28 chef-v14-mlp-torch.npz
-rw-------. 1 stephane stephane   11176 18 déc 11:27 rapport-a6.2-flux-quant.md
---
[stderr]
ls: write error: Broken pipe
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents restants et artefacts frais

- **bash** `{"command": "date; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 work/a62-flux-int6 2>/dev/null | head -40; echo '---'; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n4-12-robustesse.md reports/rapport-a6.2- … [148 caractères tronqués]`

  ```
ven 18 déc 2026 11:31:52 EST
work/n4-robustesse:
total 134080
-rw-r--r--. 1 stephane stephane       286 18 déc 11:31 bras-b-142m-1200-train.log
-rw-r--r--. 1 stephane stephane      5253 18 déc 11:31 manifest.json
-rw-r--r--. 1 stephane stephane       345 18 déc 11:31 bras-a-34m-800-eval.log
-rw-r--r--. 1 stephane stephane     12154 18 déc 11:31 eval-bras-a-34m-800.json
-rw-r--r--. 1 stephane stephane       988 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane 137248740 18 déc 11:31 bras-a-34m-800.pt
-rw-r--r--. 1 stephane stephane      5038 18 déc 11:30 rapport-pre-enregistrement.md
-rw-r--r--. 1 stephane stephane      4556 18 déc 11:30 preregistrement.md
---
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Lecture anticipée du résultat du bras 34 M (N4.12)

- **bash** `{"command": "cat work/n4-robustesse/bras-a-34m-800-eval.log 2>/dev/null; echo '---'; tail -4 work/n4-robustesse/bras-b-142m-1200-train.log 2>/dev/null", "description": "Read N4.12 arm A eval and arm B progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
start 2026-12-18 16:31:31 UTC
commande: /home/stephane/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/n4-robustesse/bras-a-34m-800.pt --device cuda --jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl --sortie work/n4-robustesse/eval-bras-a-34m-800.json
[E80] préfixe 66/80 · exact 66/80
code 0
end 2026-12-18 16:31:41 UTC
---
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py:63: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0713
  ```

### 🤖 Assistant

⏵ Ajout du checkpoint v14 à l'index des fiches du 18/12

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text()\nold=\"A6.2 quant [`rapport-a6.2-flux-quant.md`](rapport-a6.2-flux-quant.md) (int8 ÷8 top-2, ÷32 dense) ;\"\nnew=\"A6.2 quant [`rapport-a6.2-flux-quant.md`](rapport-a6.2-flux-quant.md) (int8 ÷8 top-2, … [350 caractères tronqués]`

  ```
2752 reports/README.md
  ```

### 🤖 Assistant

⏵ Vérification des sous-agents restants

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [running] — A6.2 flux int6/int4 groupés
  ```

### 🤖 Assistant

⏵ Suivi du bras B N4.12 et de l'avancement des autres sous-agents

- **bash** `{"command": "date; tail -3 work/n4-robustesse/bras-b-142m-1200-train.log 2>/dev/null; ls -lt work/n4-robustesse | head -12; echo '---'; ls -lt work/adaptateur-v14 work/calibration-v14 work/a62-flux-int6 2>/dev/null | head -25", "description": "Check N4.12 arm B and other active workspaces", "workdir … [53 caractères tronqués]`

  ```
ven 18 déc 2026 11:32:16 EST
pas 200 · perte 0.0470
pas 300 · perte 0.0031
pas 400 · perte 0.0029
total 134080
-rw-r--r--. 1 stephane stephane       753 18 déc 11:32 bras-b-142m-1200-train.log
-rw-r--r--. 1 stephane stephane      5253 18 déc 11:31 manifest.json
-rw-r--r--. 1 stephane stephane       345 18 déc 11:31 bras-a-34m-800-eval.log
-rw-r--r--. 1 stephane stephane     12154 18 déc 11:31 eval-bras-a-34m-800.json
-rw-r--r--. 1 stephane stephane       988 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane 137248740 18 déc 11:31 bras-a-34m-800.pt
-rw-r--r--. 1 stephane stephane      5038 18 déc 11:30 rapport-pre-enregistrement.md
-rw-r--r--. 1 stephane stephane      4556 18 déc 11:30 preregistrement.md
---
  ```

### 🤖 Assistant

⏵ Contrôle de propreté du diff en attendant les sous-agents

- **bash** `{"command": "git diff --check | head -20; echo \"EXIT:${PIPESTATUS[0]}\"; date", "description": "Check whitespace errors in pending diff", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3256: trailing whitespace.
+-rw-r--r--. 1 stephane stephane  670 2026-12-17 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3399: trailing whitespace.
+    
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3594: trailing whitespace.
+docs/pilotage/en-cours.md:45:- **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test 2,7368, manque **0,1835** ; critère v4 : aucun candidat ne passe A, B échoue → **palier 1 non validé** ; 34 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:3961: trailing whitespace.
+        if p["etat"] not 
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md:4289: trailing whitespace.
+docs/pilotage/interlingua-6-chantiers.md:98:**Vague 3 livrée** : parcours intégral (`parcours_interlingua.py`, 3 tests, 13/13 refus), porte `porte-interlingua` (113ᵉ porte, 65 tests, 4,31 s), audit/propriétés (16 tests, 693 cas/397 refus) ; anomalies A1–A3 **corrigées en vague 4** (16 tests, 856 cas, 541 refus ; non-régression). **Vague 5 livrée** : C3c corpus stratifié/bruité/60 traces, C5c FUSE+verrou Panini, C6c aud
… [590 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents actifs (attente de livrables)

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n4-12-robustesse.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; ls -lt work/n4-robustesse work/adaptateur-v14 work/calibration-v14 work/a62-flux-int6 2>/dev/nul … [124 caractères tronqués]`

  ```
ven 18 déc 2026 11:32:38 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
work/n4-robustesse:
total 134080
-rw-r--r--. 1 stephane stephane       825 18 déc 11:32 bras-b-142m-1200-train.log
-rw-r--r--. 1 stephane stephane      5253 18 déc 11:31 manifest.json
-rw-r--r--. 1 stephane stephane       345 18 déc 11:31 bras-a-34m-800-eval.log
-rw-r--r--. 1 stephane stephane     12154 18 déc 11:31 eval-bras-a-34m-800.json
-rw-r--r--. 1 stephane stephane       988 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane 137248740 18 déc 11:31 bras-a-34m-800.pt
-rw-r--r--. 1 stephane stephane      5038 18 déc 11:30 rapport-pre-enregistrement.md
-rw-r--r--. 1 stephane stephane      4556 18 déc 11:30 preregistrement.md
  ```

### 🤖 Assistant

⏵ Attente courte des livrables en cours

- **bash** `{"command": "sleep 25; date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n4-12-robustesse.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; tail -2 work/n4-robustesse/bras-b-142m-1200-train.log 2>/dev/null", "description": "Wa … [101 caractères tronqués]`

  ```
ven 18 déc 2026 11:33:08 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
pas 1000 · perte 0.0005
pas 1100 · perte 0.1028
  ```

### 🤖 Assistant

⏵ Intégration du checkpoint v14 dans la page natif

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text(); o=t\nold=\"· [`bloc preuve`](../../reports/rapport-bloc-preuve.md)) |\"\nnew=\"· [`bloc preuve`](../../reports/rapport-bloc-preuve.md)) ; **18/12 v14 pièce 1** : checkpoint MLP torch s … [497 caractères tronqués]`

  ```
ok
  ```

### 🤖 Assistant

⏵ Vérification de la fin de N4.12

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-12-robustesse.md reports/resultats-n4-12-robustesse.json 2>/dev/null; tail -3 work/n4-robustesse/bras-b-142m-1200-eval.log 2>/dev/null; ls -lt work/n4-robustesse | head -10", "description": "Check N4.12 final eval and report", "workdi … [54 caractères tronqués]`

  ```
ven 18 déc 2026 11:33:18 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
start 2026-12-18 16:33:12 UTC
commande: /home/stephane/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/n4-robustesse/bras-b-142m-1200.pt --device cuda --jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl --sortie work/n4-robustesse/eval-bras-b-142m-1200.json
total 688564
-rw-r--r--. 1 stephane stephane       278 18 déc 11:33 bras-b-142m-1200-eval.log
-rw-r--r--. 1 stephane stephane      1091 18 déc 11:33 bras-b-142m-1200-train.log
-rw-r--r--. 1 stephane stephane 567785774 18 déc 11:33 bras-b-142m-1200.pt
-rw-r--r--. 1 stephane stephane      5253 18 déc 11:31 manifest.json
-rw-r--r--. 1 stephane stephane       345 18 déc 11:31 bras-a-34m-800-eval.log
-rw-r--r--. 1 stephane stephane     12154 18 déc 11:31 eval-bras-a-34m-800.json
-rw-r--r--. 1 stephane stephane       988 18 déc 11:31 bras-a-34m-800-train.log
-rw-r--r--. 1 stephane stephane 137248740 18 déc 11:31 bras-a-34m-800.pt
-rw-r--r--. 1 stephane stephane      5038 18 déc 11:30 rapport-pre-enregistrement.md
  ```

### 🤖 Assistant

⏵ Mise à jour du résumé master roadmap avec les résultats A6.2/N4.11/N1

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nlines=pathlib.Path('docs/pilotage/roadmap.md').read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| **[A —') or l.startswith('| **[N —'):\n        print(i+1,l[:200])\n        print('...tail:',l[-500:])\nPY", "description": "Ins … [100 caractères tronqués]`

  ```
53 | **[A — le moteur](roadmap-a-moteur.md)** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : ring 5 nœuds 7/7 en simulation, PHY 40G émet mais **carrie
...tail: *A3.4 bloqué** (Colab) ; **A5.4** : ring 5 nœuds 7/7 en simulation, PHY 40G émet mais **carrier 0**, NIC ne verrouille pas, **3/4 JTAG** (`1-3.2` HS), DAC/CDR manquants ; **A6.2** : flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton en RAM, HC 838,86 Mo/passe, routage appris **÷2 vs top-2 / ÷8 vs dense**, PPL 32,30 vs 35,99, **÷10 non atteint**, **30B non relancé** | **A6.2** : ÷10 et 30B (décision) ; **A5.4** : `ring_phy` + DAC/CDR ; **A3.4** bloqué ; **A8.3e** : décider le défaut ou garder opt-in |
55 | **[N — le natif](roadmap-n-natif.md)** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | N6.1/N6.2/N6.3/N6.6f mesurés (preuve Python+Rust **42/42**, `porte-rsn` 12 cas, c
...tail: .6f mesurés (preuve Python+Rust **42/42**, `porte-rsn` 12 cas, cargo 174) ; **N2** : fenêtre 1 024 2,4759/2,4373, porte propre **2,6835** (manque 0,1835), palier 1 v4 **non validé** ; **N4.9** 9/20, **N4.10** 0/20 ; **N1 neural naturel 10× 13/61 (21,31 %) F1 0,474** (seuil
… [227 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration des résultats récents dans les lignes A et N de la roadmap

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap.md'); t=p.read_text(); o=t\noldA=\"routage appris **÷2 vs top-2 / ÷8 vs dense**, PPL 32,30 vs 35,99, **÷10 non atteint**, **30B non relancé**\"\nnewA=\"routage appris **÷2 vs top-2 / ÷8 vs dense**, PPL 32,30 vs 35,9 … [1264 caractères tronqués]`

  ```
ok
  ```

### 🤖 Assistant

⏵ Vérification de la finalisation N4.12 et des autres agents

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-12-robustesse.md reports/resultats-n4-12-robustesse.json reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; echo '---'; cat work/n4-robustesse/bras-b-142m-1200-eval … [242 caractères tronqués]`

  ```
ven 18 déc 2026 11:33:38 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
---
start 2026-12-18 16:33:12 UTC
commande: /home/stephane/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/n4-robustesse/bras-b-142m-1200.pt --device cuda --jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl --sortie work/n4-robustesse/eval-bras-b-142m-1200.json
[E80] préfixe 70/80 · exact 70/80
code 0
end 2026-12-18 16:33:23 UTC
  ```

### 🤖 Assistant

⏵ Attente courte des livrables N4.12 et v14

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n4-12-robustesse.md reports/resultats-n4-12-robustesse.json reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; echo '---'; ls -lt work/adaptateur-v14 work/ca … [173 caractères tronqués]`

  ```
ven 18 déc 2026 11:34:01 EST
-rw-r--r--. 1 stephane stephane 5038 2026-12-18 11:30 reports/rapport-n4-12-robustesse.md
---
  ```

### 🤖 Assistant

⏵ Point sur les sous-agents actifs

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [running] — A6.2 flux int6/int4 groupés
  ```

### 🤖 Assistant

⏵ Attente courte des résultats N4.12 et v14

- **bash** `{"command": "sleep 10; date; ls -l --time-style=long-iso reports/rapport-n4-12-robustesse.md reports/resultats-n4-12-robustesse.json reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; ls -lt work/adaptateur-v14 work/calibration-v1 … [161 caractères tronqués]`

  ```
ven 18 déc 2026 11:34:33 EST
-rw-r--r--. 1 stephane stephane 10471 2026-12-18 11:34 reports/rapport-n4-12-robustesse.md
-rw-r--r--. 1 stephane stephane 24452 2026-12-18 11:34 reports/resultats-n4-12-robustesse.json
  ```

### 🤖 Assistant

⏵ Lecture du verdict N4.12 pour intégration

- **bash** `{"command": "sed -n '1,24p' reports/rapport-n4-12-robustesse.md", "description": "Read N4.12 robustness verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas
> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 paires) ; référence N4.11 73/80 exact (91,25 %).
> **Mesure** : `tools/sft_natif.py` (corpus 784 paires, lot 4, lr 1e-4, `--terminateur`, GPU 1) puis `work/n4-sft-142m/eval_split.py` greedy 32 o, arrêt sur `\n`, exact/préfixe globaux et par règle sur E80.
> **Dispositif** : split par donnée N4.11 (49 mots vus × 8 règles × 2 casses = 784 ; 10 mots tenus × 8 règles = 80), graines `torch.manual_seed(1)` / `random.Random(0)`, pré-enregistrement horodaté avant entraînement, sorties sous `work/n4-robustesse/`.
> **Contrôle négatif** : base q28 non entraînée 0/80 exact ; base 34 M `mix1024-60k.pt` non entraînée 0/80 exact ; fuite mots tenus 0 occurrence(s) dans le train (attendu 0).
> **Ce qui pourrait le rendre faux** : un seul seed par bras, un seul couple lot/lr, E80 limité à 80 paires / 10 mots tenus, évaluation greedy 32 o, un seul run par bras ; un item vaut 1,25 point de pourcentage sur la porte.
> **Porte (pré-enregistrée ≥ 80
… [1164 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de N4.12 (robustesse 34 M et 1 200 pas) dans la fiche, la roadmap et l'état

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:60])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/backlog/N4-usage-sft.md',[\n(\"([fiche](../../../reports … [2047 caractères tronqués]`

  ```
en-cours · 1665 mots · 7 sections · 2 session(s) · 9 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 🤖 Assistant

⏵ Suivi des sous-agents v14 et A6.2 int6

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-a6.2-flux-int6.md 2>/dev/null; ls -lt work/adaptateur-v14 work/calibration-v14 work/a62-flux-int6 2>/dev/null | head -25", "description": "Check v14 and int6 subag … [75 caractères tronqués]`

  ```
ven 18 déc 2026 11:34:59 EST
work/adaptateur-v14:
total 512
-rw-r--r--. 1 stephane stephane  37292 18 déc 11:34 mesure-copie.json
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:34 etats-fins-mots-dudh.npz
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [running] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
  ```

### 👤 Utilisateur

Background subagent 7dde7bc7-f4fe-4f24-a241-76cf21dcc90d ran out of room before it finished.
Its closing message:
⏵ Écriture de l'outil `tools/a62_flux_int6.py` (format groupé int6/int4)

### 🤖 Assistant

⏵ Inspection de l'API de quantification A6.2 pour un brief int6 minimal

- **bash** `{"command": "grep -n \"^def \\|^class \" tools/a62_flux_quant.py | head -60; echo '---'; sed -n '1,80p' tools/a62_flux_quant.py", "description": "Inspect A6.2 quantization helper functions", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
96:class RefusQuant(Exception):
107:def tenseurs_experts_par_bloc(modele: a62.ModeleDRVM) -> list[list[str]]:
111:def parametres_experts_par_bloc(modele: a62.ModeleDRVM) -> list[int]:
125:def octets_bruts_par_parametre(schema: str) -> int:
131:def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
145:def _spec_schema(schema: str) -> dict[str, Any]:
151:def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
228:def _verifier_tenseur(t: torch.Tensor, nom: str = "") -> None:
237:def _quantifier_int8_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
247:def _quantifier_int2_sym(t: torch.Tensor) -> tuple[torch.Tensor, float]:
257:def _axe_expert(nom: str) -> int:
268:def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
303:def copier_modele(modele: a62.ModeleDRVM) -> a62.ModeleDRVM:
320:def quantifier_modele(modele: a62.ModeleDRVM, schema: str) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
355:def degrader_poids_aleatoires(modele: a62.ModeleDRVM, seed: int = 424242,
379:def _ic_delta(nll_a: np.ndarray, nll_ref: np.ndarray, nom: str, n_boot: int,
388:def _fidelite_apprise_test(modele: a62.ModeleDRVM, donnees_test: dict[str, np.ndarray
… [3179 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la clôture N4.12 et de l'adaptateur v14

- **bash** `{"command": "date; ls -l tools/tests/test_n4_robustesse.py tools/n4_robustesse.py 2>/dev/null; ls -lt work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -20; echo '---'; ls -l reports/rapport-adaptateur-v14-mots.md reports/adaptateur-v14-mots.json reports/rapport-calibration-v14.md reports/ … [147 caractères tronqués]`

  ```
ven 18 déc 2026 11:35:17 EST
-rw-------. 1 stephane stephane 40232 18 déc 11:34 tools/n4_robustesse.py
-rw-------. 1 stephane stephane  8867 18 déc 11:34 tools/tests/test_n4_robustesse.py
work/adaptateur-v14:
total 512
-rw-r--r--. 1 stephane stephane  37292 18 déc 11:34 mesure-copie.json
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:34 etats-fins-mots-dudh.npz
---
-rw-r--r--. 1 stephane stephane 37292 18 déc 11:34 reports/adaptateur-v14-mots.json
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Lecture anticipée du JSON adaptateur v14

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/adaptateur-v14-mots.json'))\nprint(d.keys())\nfor k in ['verdict','resume','mesures','dudh','controles_negatifs','limites']:\n    if k in d: print('\\n==',k, json.dumps(d[k],ensure_ascii=False)[:1200])\nPY", "description": "Inspec … [90 caractères tronqués]`

  ```
dict_keys(['articles', 'controles_negatifs', 'date', 'determinisme', 'dispositif', 'ligne_roadmap', 'limites', 'non_integration', 'projection_natif_vers_14', 'reproduction', 'schema', 'sorties_work', 'statut', 'version'])

== controles_negatifs {"decomposeur_absent": {"chemin_test": "work/adaptateur-v14/__panini_absent__", "message": "source Panini introuvable (attendu : <panini>/src/nipada) dans /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/adaptateur-v14/__panini_absent__", "ok": true, "refus": "DECOMPOSEUR_ABSENT"}, "determinisme": {"ok": false, "rejeu_identique": false, "sha256_etats_run1": "e150fde65de62fdf33b70d249afc33a7af06d83f95703ac2e76ed40b5844d499", "sha256_etats_run2": "e150fde65de62fdf33b70d249afc33a7af06d83f95703ac2e76ed40b5844d499", "sha256_json_run1": "0c1aa4d826d663eb392596b018c0e98778a33fdd28758a52c8452c8832548a08", "sha256_json_run2": "534ff68b56b1fa6d9d0d4adc00085498d19d13bc388dfcdda8736fce70a1c248"}, "texte_melange": {"ok": true, "rejeu_tokens_identique": true, "sha256_texte": "021f5237ae2428be27d7323a1456a391ff873dfeb06660cbc024185d3973bc2d", "spans_valides": true, "taux_desalignement": 0.0, "texte": "asetnêelesi .ar s, nsin taTiuésrfuslbe  hmosc", "to
… [899 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du résumé de l'adaptateur v14 (statut provisoire)

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/adaptateur-v14-mots.json'))\nfor k in ['statut','non_integration','projection_natif_vers_14','articles','determinisme']:\n    print('\\n==',k, json.dumps(d.get(k),ensure_ascii=False)[:1600])\nPY", "description": "Inspect adapter v … [82 caractères tronqués]`

  ```
== statut "adaptateur_mesure_non_integre"

== non_integration "Pièce mesurée, non intégrée : l'instrument reste le décomposeur Panini ; aucune prétention que le chef bat le lexique."

== projection_natif_vers_14 {"code": "CHECKPOINT_CALIBRATION_ABSENTS", "detail": "Aucune tête apprise sérialisée 384→14 (poids, scaler/ACP, vocabulaire) ni calibration (inconnu/couverture/confiance/statut_l3) n'est fournie dans cette pièce. L'adaptateur fournit les paires alignées (état natif fin de mot, vecteur lexique) et les états natifs, mais la projection directe état natif → 14 degrés reste la pièce checkpoint/calibration.", "etats_natifs_dim": 384, "mots_adaptateur_couverts_lexique_total": 55, "mots_adaptateur_total": 150, "paires_alignees_couvertes_par_article": {"DUDH_fr_art_1": 16, "DUDH_fr_art_2": 32, "DUDH_fr_art_3": 5}, "paires_alignees_couvertes_total": 53, "projection_lexique_sur_mots": "disponible (couverture et vecteurs par article, champ lexique)", "statut": "indisponible"}

== articles [{"adapter": {"apparies": 34, "couverture_caracteres": 0.811828, "couverture_lettres": 1.0, "couverture_octets": 0.816754, "en_trop_natif": 0, "exemples_en_trop_natif": [], "exemples_manquants_decomp"
… [1772 caractères tronqués]
  ```

### 👤 Utilisateur

Agent c0ba5e11-7a78-494e-8a6d-53c85a3414f0 sent a message: 
N4.12 robustesse terminé (aucun fichier existant modifié, aucun commit).

Pré-enregistrement horodaté : 2026-12-18 16:30:44 UTC (work/n4-robustesse/preregistrement.md, sha256 fe29cb429278ea26ed1b2d840446994b4ea9e6d4a12591518267ae75420ec70b), écrit dans reports/rapport-n4-12-robustesse.md avant tout entraînement (A débuté 16:30:51 UTC ; B 16:31:44 UTC). Critère gelé : exact ≥ 80 % sur E80 (≥ 64/80).

Résultats E80 (80 paires), exact=préfixe :
- Bras A capacité 34 M (work/n2ac/mix1024-60k.pt), 800 pas : 66/80 exact = 82,50 %, préfixe 66/80, porte ✅ ; par règle : repete 9/10, maj 7/10, min 8/10, deux 9/10, parentheses 7/10, guillemets 8/10, crochets 9/10, trois_fois 9/10.
- Bras B stabilité q28 142 M (work/nuit-26-11/q28.pt), 1 200 pas : 70/80 exact = 87,50 %, préfixe 70/80, porte ✅ ; par règle : repete 9/10, maj 7/10, min 8/10, deux 10/10, parentheses 9/10, guillemets 9/10, crochets 9/10, trois_fois 9/10.
- Référence N4.11 (142 M, 800 pas) : 73/80 exact (91,25 %). Aucun bras ne retombe sous 80 % ; B est toutefois sous la référence de 3 items (−3,75 pts), A sous la référence de 7 items (marge +2 items au-dessus du seuil).
- Contrôles négatifs : base q28 non entraînée 0/80 exact (préfixe 0/80) ; base 34 M non entraînée 0/80 exact (préfixe 0/80) ; fuite mots tenus 0 occurrence dans le train (fuite=false).

Commandes : `python3 tools/n4_robustesse.py pre-registrer`, puis `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py bras --bras A`, `... bras --bras B`, `... bases`, `python3 tools/n4_robustesse.py agreger`. Entraînements via tools/sft_natif.py (lot 4, lr 1e-4, --terminateur, GPU 1 uniquement) ; évals via work/n4-sft-142m/eval_split.py (--jeu E80=work/n4-couverture/eval_tenus_canonique.jsonl, greedy 32 o).
Tests : `python3 -m pytest tools/tests/test_n4_robustesse.py -q` → 9 passed. JSON strict vérifié (parse_constant refuse NaN/Infinity).

Fichiers créés uniquement : tools/n4_robustesse.py ; tools/tests/test_n4_robustesse.py ; reports/rapport-n4-12-robustesse.md ; reports/resultats-n4-12-robustesse.json ; work/n4-robustesse/ (preregistrement.md, rapport-pre-enregistrement.md, manifest.json, logs, checkpoints bras-a-34m-800.pt et bras-b-142m-1200.pt, eval JSONs).
Verdict honnête : les deux bras tiennent la porte pré-enregistrée ; pas de négatif sous 80 %, mais B baisse de 3 items vs 800 pas (70/80 vs 73/80) et A n'a que +2 items de marge (66/80 vs 64/80).
Limites : un seul seed/lr/lot, E80 80 paires (1,25 pt/item), greedy unique ; E160/V392 et contrôles N4.11 non rejoués sur les nouveaux checkpoints.
Ligne en-cours (47 mots) : « N4.12 robustesse : bras A 34 M 800 pas 66/80 exact (82,50 %), bras B q28 1 200 pas 70/80 (87,50 %), porte ≥80 % tenue des deux côtés (réf. N4.11 73/80) ; bases non entraînées 0/80, fuite 0 ; pré-enregistrement horodaté 16:30:44 UTC avant entraînement ; JSON strict + 9 tests verts. »
Blocage : aucun. Commit : aucun.

### 🤖 Assistant

⏵ Point sur l'adaptateur v14, la calibration et éventuel reliquat int6

- **bash** `{"command": "date; ls -l tools/a62_flux_int6.py reports/rapport-a6.2-flux-int6.md 2>/dev/null; echo '---'; ls -lt work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -25; echo '---'; ls -l reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md 2>/dev/null", "description":  … [106 caractères tronqués]`

  ```
ven 18 déc 2026 11:35:37 EST
---
work/adaptateur-v14:
total 512
-rw-r--r--. 1 stephane stephane  37292 18 déc 11:34 mesure-copie.json
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:34 etats-fins-mots-dudh.npz
---
[exit code: 2]
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [running] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [inactive] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [running] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
  ```

### 👤 Utilisateur

Background subagent c0ba5e11-7a78-494e-8a6d-53c85a3414f0 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — N4.12 : les deux bras tiennent la porte ≥80 % exact sur E80 ; A 34 M/800 pas = 66/80 (82,50 %), B 142 M/1 200 pas = 70/80 (87,50 %), réf. N4.11 800 pas = 73/80 (91,25 %) ; pré-enregistrement 16:30:44 UTC avant entraînements.
2. fichiers — tools/n4_robustesse.py, tools/tests/test_n4_robustesse.py, reports/rapport-n4-12-robustesse.md, reports/resultats-n4-12-robustesse.json, work/n4-robustesse/ (preregistrement.md, manifest.json, logs, checkpoints, évals).
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_robustesse.py {pre-registrer, bras --bras A, bras --bras B, bases, agreger} via sft_natif.py (lot 4, lr 1e-4, --terminateur) puis eval_split.py --jeu E80=… ; par règle A [repete 9, maj 7, min 8, deux 9, parentheses 7, guillemets 8, crochets 9, trois_fois 9]/10, B [9,7,8,10,9,9,9,9]/10 (exact=préfixe) ; pytest 9 passed.
4. contrôle négatif — base q28 non entraînée 0/80 exact (0/80 préfixe), base 34 M mix1024-60k non entraînée 0/80 exact (0/80 préfixe), fuite mots tenus 0 occurrence (fuite=false).
5. ce qui pourrait le rendre faux — un seul seed/lr/lot, E80=80 paires (1,25 pt/item), marge A +2 items seulement, B sous la référence de 3 items (70 vs 73), greedy 32 o unique.
6. limites — non testé : multi-seed, autres lr/capacités/pas, E160/V392 et contrôles N4.11 sur les nouveaux checkpoints, règle inédite, génération libre.
7. prochaine action — rejouer ≥3 graines et balayer 600/1200 pas pour chiffrer la marge A et la baisse B, ou clore N4.12.
8. diff d'état — N4.12 robustesse : bras A 34 M 800 pas 66/80 exact (82,50 %), bras B q28 1 200 pas 70/80 (87,50 %), porte ≥80 % tenue des deux côtés (réf. N4.11 73/80) ; bases non entraînées 0/80, fuite 0 ; pré-enregistrement horodaté 16:30:44 UTC avant entraînement ; JSON strict + 9 tests verts.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Lecture ciblée des fonctions de quantification A6.2 pour concevoir un brief int6 minimal

- **bash** `{"command": "sed -n '125,310p' tools/a62_flux_quant.py", "description": "Read A6.2 quantization helpers for int6 extension", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
def octets_bruts_par_parametre(schema: str) -> int:
    if schema not in SCHEMAS_QUANT:
        raise RefusQuant("SCHEME_INCONNU", str(schema))
    return 32 if schema not in SCHEMAS_QUANT else int(SCHEMAS_QUANT[schema]["bits"])


def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
    """Octets d'un tenseur quantifié : données compactées + échelles f32."""
    spec = _spec_schema(schema)
    n_params = int(n_params)
    if n_params < 0:
        raise RefusQuant("PARAMETRES_NEGATIFS", str(n_params))
    if n_echelles < 0:
        raise RefusQuant("ECHELLES_NEGATIVES", str(n_echelles))
    bits = int(spec["bits"])
    donnees = (n_params * bits + 7) // 8
    echelles = int(n_echelles) * OCTETS_ECHELLE if spec["echelle"] else 0
    return int(donnees + echelles)


def _spec_schema(schema: str) -> dict[str, Any]:
    if schema not in SCHEMAS_QUANT:
        raise RefusQuant("SCHEME_INCONNU", str(schema))
    return SCHEMAS_QUANT[schema]


def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
                   octets_top2_f32: int | None = None,
                   octets_dense_f32: int | None = None) -> dict[str, Any]:
    """Flux d'experts r
… [6942 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse rapide des échecs N4.11 (diacritiques) pour cadrer N4.13

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/n4-couverture/eval_q28-couverture.json'))\nprint(d.keys())\n# inspect structure\nfor k,v in d.items():\n    print(k, type(v), (len(v) if hasattr(v,'__len__') else ''))\nPY", "description": "Inspect N4.11 eval JSON structure", "workdi … [54 caractères tronqués]`

  ```
dict_keys(['modele', 'parametres', 'jeux'])
modele <class 'str'> 36
parametres <class 'int'> 
jeux <class 'dict'> 14
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/n4-couverture/eval_q28-couverture.json'))\nfor name,j in d['jeux'].items():\n    if 'tenus' in name and 'deux_casses' not in name:\n        items=j.get('items') or j.get('details') or []\n        if not items: \n            print(nam … [397 caractères tronqués]`

  ```
tenus_repete 9/10 / None bad 1
  Répète : forêt | attendu: forêt | obtenu: forèt
tenus_maj 7/10 / None bad 3
  Mets en majuscules : désert | attendu: DÉSERT | obtenu: DéSERT
  Mets en majuscules : forêt | attendu: FORÊT | obtenu: FORÈT
  Mets en majuscules : île | attendu: ÎLE | obtenu: ÉSLE
tenus_min 8/10 / None bad 2
  Mets en minuscules : FORÊT | attendu: forêt | obtenu: forère
  Mets en minuscules : ÎLE | attendu: île | obtenu: àè
tenus_deux 10/10 / None bad 0
tenus_parentheses 10/10 / None bad 0
tenus_guillemets 10/10 / None bad 0
tenus_crochets 9/10 / None bad 1
  Mets entre crochets : île | attendu: [île] | obtenu: [Êle]
tenus_trois_fois 10/10 / None bad 0
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor nom in ['data/consignes_train.jsonl','data/consignes_val.jsonl']:\n ws=sorted({json.loads(l)['q'].split(' : ',1)[1] for l in open(nom) if l.strip()})\n print(nom,len(ws),ws)\nPY", "description": "List seen and held-out words for N4", "workdir": "/home/ … [43 caractères tronqués]`

  ```
data/consignes_train.jsonl 98 ['AMI', 'ARBRE', 'CANARD', 'CHAT', 'CHEVAL', 'CHIEN', 'EAU', 'ENFANT', 'FEMME', 'FENÊTRE', 'FLEUR', 'FRÈRE', 'HOMME', 'JARDIN', 'JOUR', 'LAIT', 'LAPIN', 'LIVRE', 'LOUP', 'LUNE', 'MAISON', 'MATIN', 'MER', 'MONTAGNE', 'MOUTON', 'MÈRE', 'NUIT', 'OISEAU', 'OURS', 'PAIN', 'PAYS', 'POISSON', 'POMME', 'PORTE', 'POULE', 'PÈRE', 'RENARD', 'RIVIÈRE', 'ROUTE', 'SOIR', 'SOLEIL', 'SOURIS', 'SŒUR', 'TABLE', 'TIGRE', 'VACHE', 'VILLAGE', 'VILLE', 'ami', 'arbre', 'canard', 'chat', 'cheval', 'chien', 'eau', 'enfant', 'femme', 'fenêtre', 'fleur', 'frère', 'homme', 'jardin', 'jour', 'lait', 'lapin', 'livre', 'loup', 'lune', 'maison', 'matin', 'mer', 'montagne', 'mouton', 'mère', 'nuit', 'oiseau', 'ours', 'pain', 'pays', 'poisson', 'pomme', 'porte', 'poule', 'père', 'renard', 'rivière', 'route', 'soir', 'soleil', 'souris', 'sœur', 'table', 'tigre', 'vache', 'village', 'ville', 'ÉTOILE', 'étoile']
data/consignes_val.jsonl 20 ['DÉSERT', 'FORÊT', 'NEIGE', 'NUAGE', 'ORAGE', 'PLAGE', 'PONT', 'TOUR', 'VENT', 'désert', 'forêt', 'neige', 'nuage', 'orage', 'plage', 'pont', 'tour', 'vent', 'ÎLE', 'île']
  ```

### 🤖 Assistant

⏵ Lancement d'un sous-agent N6.7 OCR brut (persistance et échantillon mesuré)

- **subagent** `{"description": "N6.7 OCR brut échantillon", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis chaque fichier que par extraits ≤ 90 lignes (`sed -n 'a,bp'`, `grep -n`) ; n'ouvre pas les gros JSONL avec read (inspecte par python  … [2250 caractères tronqués]`

  ```
started subagent 1675720e-7cd5-4e00-be86-ecf52ac8c8cf
  ```

### 🤖 Assistant

⏵ Point sur l'adaptateur v14 et la calibration

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n6-7-ocr-brut.md 2>/dev/null; echo '---'; ls -lt work/adaptateur-v14 work/calibration-v14 work/n6-7-ocr-brut 2>/dev/null | head -30", "description": "Check v14 ada … [97 caractères tronqués]`

  ```
ven 18 déc 2026 11:36:50 EST
---
work/adaptateur-v14:
total 512
-rw-r--r--. 1 stephane stephane  37292 18 déc 11:34 mesure-copie.json
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:34 etats-fins-mots-dudh.npz
  ```

### 🤖 Assistant

⏵ Ajout de N4.12 à l'index des fiches du 18/12

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text()\nold=\"N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md) (**73/80 exact, 91,25 %** sur mots tenus, 8 règles couvertes) ;\"\nnew=\"N4.11 [`rapport-n4-11-couverture-regles … [422 caractères tronqués]`

  ```
2762 reports/README.md
  ```

### 🤖 Assistant

⏵ Attente courte des livrables v14/OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n6-7-ocr-brut.md 2>/dev/null; echo '---'; ls -lt work/calibration-v14 work/n6-7-ocr-brut 2>/dev/null | head -20", "description": "Wait briefly for v14/OC … [78 caractères tronqués]`

  ```
ven 18 déc 2026 11:37:17 EST
---
work/calibration-v14:
total 16
-rw-r--r--. 1 stephane stephane 1107 18 déc 11:37 empreintes.json
-rw-r--r--. 1 stephane stephane  397 18 déc 11:37 instrument.json
-rw-r--r--. 1 stephane stephane 2273 18 déc 11:37 controles.json
drwxr-xr-x. 1 stephane stephane   78 18 déc 11:37 articles
-rw-r--r--. 1 stephane stephane 1500 18 déc 11:37 _test_texte.json
  ```

### 🤖 Assistant

⏵ Mise à jour du registre des manques avec A6.2, N1 rôles et N4

- **bash** `{"command": "sed -n '20,50p' docs/pilotage/manques.md", "description": "Read manques sections to update", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
- **A6.2 — coût ÷10 non atteint, run 30B non relancé.** Le flux est mesuré (16,6 Mo = 3,12 %,
  experts 1,097 Go/jeton en RAM, HC 838,86 Mo/passe de 128) et le routage appris donne **÷2 vs
  top-2 / ÷8 vs dense** (PPL 32,30 vs 35,99) ; la porte « qualité égale, coût ÷10 » reste ouverte.
  Mesure : [`a6.2-routage-appris`](../../reports/rapport-a6.2-routage-appris.md).
- **A3.4 — Colab bloqué** par l'absence de compte/runtime ; **A8.3** reste opt-in (défaut non
  tranché : [`A8.3`](../../reports/rapport-a83-defaut.md)).
- **Capacité au-delà de la RAM / encodeurs / apprentissage embarqué** : les manques historiques
  M4/M6 et M7 ne sont pas rouverts par une mesure nouvelle ; voir les fiches M4 dans
  [`lecture-rapide.md`](../theorie/lecture-rapide.md) et les fiches A/R du backlog.

## 2. Natif (N)

- **N1 neural sous le seuil.** Naturel 10× : **13/61 (21,31 %), F1 0,474** (32k : F1 0,505,
  littérature 10,67 %, externe 6,6 %) ; critère 50 % / F1 0,5 non atteint ; **N1 classique reste
  défaut** ([fiche](../../reports/rapport-n1-neural-naturel-10x.md)).
- **N2 — porte propre à 2,6835** (manque 0,1835) et **palier 1 v4 non validé** (aucun candidat ne
  passe A, B échoue ; 34 M RoPE rech
… [946 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour du registre des manques (A6.2, N1, N4)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/manques.md'); t=p.read_text(); o=t\nold=\"\"\"- **A6.2 — coût ÷10 non atteint, run 30B non relancé.** Le flux est mesuré (16,6 Mo = 3,12 %,\n  experts 1,097 Go/jeton en RAM, HC 838,86 Mo/passe de 128) et le routage appris d … [1871 caractères tronqués]`

  ```
manques ok
  ```

### 🤖 Assistant

⏵ Attente des livrables adaptateur/calibration/OCR

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n6-7-ocr-brut.md 2>/dev/null; echo '---'; ls -lt work/calibration-v14 work/n6-7-ocr-brut 2>/dev/null | head -20", "description": "Wait and check adapter/ … [87 caractères tronqués]`

  ```
ven 18 déc 2026 11:37:49 EST
---
work/calibration-v14:
total 12
-rw-r--r--. 1 stephane stephane 1107 18 déc 11:37 empreintes.json
-rw-r--r--. 1 stephane stephane  397 18 déc 11:37 instrument.json
-rw-r--r--. 1 stephane stephane 2273 18 déc 11:37 controles.json
drwxr-xr-x. 1 stephane stephane   78 18 déc 11:37 articles
  ```

### 🤖 Assistant

⏵ Vérification des fichiers d'adaptateur/calibration en cours

- **bash** `{"command": "date; ls -l tools/adaptateur_v14_mots.py tools/tests/test_adaptateur_v14_mots.py tools/calibration_v14.py tools/tests/test_calibration_v14.py tools/ocr_brut.py 2>/dev/null; echo '---'; ls -lt work/adaptateur-v14 work/calibration-v14 2>/dev/null | head -20", "description": "Check source/ … [95 caractères tronqués]`

  ```
ven 18 déc 2026 11:37:55 EST
-rw-------. 1 stephane stephane 37476 18 déc 11:35 tools/adaptateur_v14_mots.py
-rw-------. 1 stephane stephane 38956 18 déc 11:37 tools/calibration_v14.py
-rw-------. 1 stephane stephane 11713 18 déc 11:37 tools/tests/test_adaptateur_v14_mots.py
-rw-------. 1 stephane stephane 13428 18 déc 11:37 tools/tests/test_calibration_v14.py
---
work/calibration-v14:
total 12
-rw-r--r--. 1 stephane stephane 1107 18 déc 11:37 empreintes.json
-rw-r--r--. 1 stephane stephane  397 18 déc 11:37 instrument.json
-rw-r--r--. 1 stephane stephane 2273 18 déc 11:37 controles.json
drwxr-xr-x. 1 stephane stephane   78 18 déc 11:37 articles

work/adaptateur-v14:
total 512
-rw-r--r--. 1 stephane stephane  37381 18 déc 11:37 mesure-copie.json
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:37 etats-fins-mots-dudh.npz
  ```

### 🤖 Assistant

⏵ Inspection de l'ordre du jour master pour mise à jour

- **bash** `{"command": "sed -n '68,88p' docs/pilotage/roadmap.md", "description": "Read master roadmap order section", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[`en-cours.md`](en-cours.md) ; la file « jamais en attente » est plus bas.

1. **A — A6.2 et A5.4** : A6.2 a mesuré le flux, le HC et le routage appris **÷2** (÷8 vs dense) ;
   restent la **porte ÷10** (qualité égale) et la décision sur le **run 30B**. A5.4 : NIC 2 × 40G
   installée, câblage B, PHY 40G émet, mais **carrier 0**, 3/4 JTAG, refclk/calibration sans
   verrou → prochaine : `ring_phy` sur 2 cartes + DAC/CDR. A3.4 bloqué (Colab).
2. **N — le natif** : N1/N2/N3 fonctionnels (22/22, porte 99) ; N1 neural naturel 10× sous le
   seuil (13/61, F1 0,474) ; N2 porte propre 2,6835 (reste 0,1835), palier 1 v4 non validé ;
   N4.9 9/20, N4.10 0/20 ; N6.6f preuve Python+Rust 42/42 (v14 audit) ; N6.7 OCR FR 0,477 ;
   N5 gelé jusqu'au verdict de R11.
3. **B — B13** : le **gold de pensée** (à définir, T15) ; **T132/T133** (2/5) ; **B10.3 bloqué**
   par l'encodeur ; **J4** (l'or de rôles).
4. **R — J4 et R4.4** : arbitrer les **41 désaccords** de J4 ; **Panini** (26 signatures) ;
   R4.4 : **10 pages scannées** à transcrire (vérité humaine) ; R2/R3 attendent N5/N4.
5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; **L** : la signature
   V14 des 21 langue
… [300 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mise à jour de l'ordre du jour avec A6.2 quant, N4.11/12 et N1 rôles

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap.md'); t=p.read_text(); o=t\nold=\"\"\"1. **A — A6.2 et A5.4** : A6.2 a mesuré le flux, le HC et le routage appris **÷2** (÷8 vs dense) ;\n   restent la **porte ÷10** (qualité égale) et la décision sur le **run 30B** … [1806 caractères tronqués]`

  ```
order ok
  ```

### 🤖 Assistant

⏵ Attente des rapports adaptateur et calibration

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n6-7-ocr-brut.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut 2>/dev/null | head -10", "description": "Wait briefly and check v14/OCR reports", "wo … [58 caractères tronqués]`

  ```
ven 18 déc 2026 11:38:27 EST
-rw-------. 1 stephane stephane 10456 2026-12-18 11:38 reports/rapport-adaptateur-v14-mots.md
---
  ```

### 🤖 Assistant

⏵ Lecture du verdict adaptateur v14

- **bash** `{"command": "sed -n '1,28p' reports/rapport-adaptateur-v14-mots.md 2>/dev/null", "description": "Read v14 word adapter verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N6.6f — Adaptateur fins-de-mots natif → 14 degrés (pièce n°2)
> **Ligne de roadmap** : N6.6f (les trois mondes, pièce n°2 de l'audit chef v14) · **Date** : 2026-12-18
> **Verdict** : ✅ l'adaptateur est **mesuré** (bornes de mots en octets, états natifs aux fins de mots, alignement sur les tokens du décomposeur) — **pas intégré** ; aucune prétention que le chef bat le lexique.
> **Chiffre** : 3 articles DUDH français : **150** mots adaptateur pour **146** tokens décomposeur, **146 appariés, 0 manquant, 4 en trop** (désalignement symétrique **1,351 %**, couverture des lettres **97,77 %**, des caractères **79,19 %**) ; `SEPARATEURS` : 148 tokens, 146 appariés, 2 en trop (**0,680 %**), mêmes tokens appariés mais 2 fins de mots internes perdues.
> **Mesure** : art. 1 34/34 appariés (0 %) · art. 2 99 vs 95, 95 appariés, 4 en trop (2,062 %, lettres 96,85 %) · art. 3 17/17 (0 %) ; couverture caractères 81,18 % / 78,97 % / 76,00 % ; `SEPARATEURS` identique art. 1 et 3, art. 2 97 vs 95 (2 en trop, 1,042 %) ; états natifs 150×384, déterministes.
> **Dispositif** : `tools/adaptateur_v14_mots.py` (`spans_mots`, `etats_fins_de_mots`, `aligner_tokens`, `mesurer_article`) ; natif `work/n2ac/mix1
… [3193 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la calibration v14 et de l'OCR brut

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md reports/rapport-n6-7-ocr-brut.md 2>/dev/null; echo '---'; ls -lt work/calibration-v14 work/n6-7-ocr-brut 2>/dev/null | head -15", "description": "Wait and check calibrat … [84 caractères tronqués]`

  ```
ven 18 déc 2026 11:38:51 EST
-rw-------. 1 stephane stephane 10456 2026-12-18 11:38 reports/rapport-adaptateur-v14-mots.md
---
work/calibration-v14:
total 16
-rw-r--r--. 1 stephane stephane 1107 18 déc 11:38 empreintes.json
-rw-r--r--. 1 stephane stephane 1263 18 déc 11:38 sortie.txt
-rw-r--r--. 1 stephane stephane  397 18 déc 11:38 instrument.json
-rw-r--r--. 1 stephane stephane 2273 18 déc 11:38 controles.json
drwxr-xr-x. 1 stephane stephane   78 18 déc 11:37 articles
  ```

### 👤 Utilisateur

Agent 425aee4a-285a-40d5-b8f4-5cf6bdc334a7 sent a message: 
⏵ 1. fait — adaptateur fins-de-mots natif → 14 degrés mesuré (spans octets + états natifs 384 d + alignement décomposeur) sur 3 articles DUDH français : 150 mots vs 146 tokens, 146 appariés, 0 manquant, 4 en trop, désalignement 1,351 %, couverture lettres 97,77 %, caractères 79,19 % ; non intégré, aucune prétention chef > lexique.
2. fichiers — tools/adaptateur_v14_mots.py, tools/tests/test_adaptateur_v14_mots.py, reports/rapport-adaptateur-v14-mots.md, reports/adaptateur-v14-mots.json, work/adaptateur-v14/etats-fins-mots-dudh.npz (+ mesure-copie.json).
3. mesure — python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14 → art1 34/34 (0 %), art2 99 vs 95, 95 appariés, 4 en trop (2,062 %), art3 17/17 (0 %) ; SEPARATEURS 148 tokens, 146 appariés, 2 en trop (0,680 %), art2 97 vs 95 ; 18/18 tests verts ; JSON strict 37 381 octets.
4. contrôle négatif — texte vide 0 token/état, texte mélangé spans valides + rejeu identique, UTF-8 multi-octets é à café spans [[0,2],[3,5],[6,11]] indices [1,4,10] en octets, refus nommé DECOMPOSEUR_ABSENT (CLI code 3, aucun fichier écrit), déterminisme bit à bit art3 + texte court (sha256 identiques).
5. ce qui pourrait le rendre faux — corpus 3 articles DUDH seulement ; décomposeur filtre isalpha() et perd d’opinion/d’origine (adaptateur retrouve 4 mots lexicaux, dont opinion/origine couverts) ; taux symétrique pénalise l'adaptateur vs SEPARATEURS sur ce corpus propre ; fenêtre 1024 non découpée ; un seul modèle ; déterminisme complet des 3 articles non rejoué (coût CPU).
6. limites — non testé : autres corpus/domaines, autres .drvm, textes >1024 octets, modèles multi-langues ; projection état natif → 14 degrés indisponible (CHECKPOINT_CALIBRATION_ABSENTS : pas de tête 384→14 ni calibration dans cette pièce ; 150 états, 55 mots lexique, 53 paires alignées fournies ; projection lexicale de référence par article).
7. prochaine action — brancher un checkpoint 384→14 sérialisé + calibration (inconnu/couverture/confiance/statut_l3), tester la parité avec le décomposeur et un golden avant toute intégration ; ne pas modifier l'instrument tant que le chef ne bat pas le lexique.
8. diff d'état — N6.6f/v14 pièce n°2 : adaptateur fins-de-mots natif→14 degrés écrit et mesuré sur 3 articles DUDH fr (150 mots, 146 appariés, 4 en trop, 1,351 %) ; 18 tests verts ; projection native→14 reste checkpoint/calibration.
9. commit — aucun (pas de git add).
10. blocage — aucun ; pièce restante nommée : checkpoint/calibration pour la projection état natif → 14 degrés.

### 🤖 Assistant

⏵ Inspection de la structure de mesure A6.2 pour un brief int6 court

- **bash** `{"command": "grep -n \"SCHEMAS\\|regimes\\|pour schema\\|schema\" tools/a62_flux_quant.py | sed -n '1,80p'; sed -n '401,520p' tools/a62_flux_quant.py", "description": "Inspect A6.2 measurement loop to design int6 extension", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
72:SCHEMAS_QUANT: dict[str, dict[str, Any]] = {
125:def octets_bruts_par_parametre(schema: str) -> int:
126:    if schema not in SCHEMAS_QUANT:
127:        raise RefusQuant("SCHEME_INCONNU", str(schema))
128:    return 32 if schema not in SCHEMAS_QUANT else int(SCHEMAS_QUANT[schema]["bits"])
131:def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
133:    spec = _spec_schema(schema)
145:def _spec_schema(schema: str) -> dict[str, Any]:
146:    if schema not in SCHEMAS_QUANT:
147:        raise RefusQuant("SCHEME_INCONNU", str(schema))
148:    return SCHEMAS_QUANT[schema]
151:def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
162:    spec = _spec_schema(schema)
183:            octets_exp += octets_tenseur_quantifie(n // ne, schema, 0)
201:        "schema": schema,
268:def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
271:    spec = _spec_schema(schema)
274:    if schema == "f32":
276:    if schema == "f16":
281:    if schema == "int8_par_tenseur":
284:    if schema == "int2_par_tenseur":
287:    if schema == "int8_par_expert":
300:    raise RefusQuant("SCHEME_INCONNU", schema)
320:def quantifier_modele(modele: a62.ModeleD
… [8669 caractères tronqués]
  ```

### 👤 Utilisateur

Background subagent 425aee4a-285a-40d5-b8f4-5cf6bdc334a7 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — adaptateur fins-de-mots natif → 14 degrés mesuré (spans octets + états natifs 384 d + alignement décomposeur) sur 3 articles DUDH français : 150 mots vs 146 tokens, 146 appariés, 0 manquant, 4 en trop, désalignement 1,351 %, couverture lettres 97,77 %, caractères 79,19 % ; non intégré, aucune prétention chef > lexique.
2. fichiers — tools/adaptateur_v14_mots.py, tools/tests/test_adaptateur_v14_mots.py, reports/rapport-adaptateur-v14-mots.md, reports/adaptateur-v14-mots.json, work/adaptateur-v14/etats-fins-mots-dudh.npz (+ mesure-copie.json).
3. mesure — python3 tools/adaptateur_v14_mots.py --json reports/adaptateur-v14-mots.json --work work/adaptateur-v14 → art1 34/34 (0 %), art2 99 vs 95, 95 appariés, 4 en trop (2,062 %), art3 17/17 (0 %) ; SEPARATEURS 148 tokens, 146 appariés, 2 en trop (0,680 %), art2 97 vs 95 ; 18/18 tests verts ; JSON strict 37 381 octets.
4. contrôle négatif — texte vide 0 token/état, texte mélangé spans valides + rejeu identique, UTF-8 multi-octets é à café spans [[0,2],[3,5],[6,11]] indices [1,4,10] en octets, refus nommé DECOMPOSEUR_ABSENT (CLI code 3, aucun fichier écrit), déterminisme bit à bit art3 + texte court (sha256 identiques).
5. ce qui pourrait le rendre faux — corpus 3 articles DUDH seulement ; décomposeur filtre isalpha() et perd d’opinion/d’origine (adaptateur retrouve 4 mots lexicaux, dont opinion/origine couverts) ; taux symétrique pénalise l'adaptateur vs SEPARATEURS sur ce corpus propre ; fenêtre 1024 non découpée ; un seul modèle ; déterminisme complet des 3 articles non rejoué (coût CPU).
6. limites — non testé : autres corpus/domaines, autres .drvm, textes >1024 octets, modèles multi-langues ; projection état natif → 14 degrés indisponible (CHECKPOINT_CALIBRATION_ABSENTS : pas de tête 384→14 ni calibration dans cette pièce ; 150 états, 55 mots lexique, 53 paires alignées fournies ; projection lexicale de référence par article).
7. prochaine action — brancher un checkpoint 384→14 sérialisé + calibration (inconnu/couverture/confiance/statut_l3), tester la parité avec le décomposeur et un golden avant toute intégration ; ne pas modifier l'instrument tant que le chef ne bat pas le lexique.
8. diff d'état — N6.6f/v14 pièce n°2 : adaptateur fins-de-mots natif→14 degrés écrit et mesuré sur 3 articles DUDH fr (150 mots, 146 appariés, 4 en trop, 1,351 %) ; 18 tests verts ; projection native→14 reste checkpoint/calibration.
9. commit — aucun (pas de git add).
10. blocage — aucun ; pièce restante nommée : checkpoint/calibration pour la projection état natif → 14 degrés.

### 🤖 Assistant

⏵ Relance A6.2 int6/int4 en écriture incrémentale (contre la limite de sortie)

- **subagent** `{"description": "A6.2 flux int6/int4 (incrémental)", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les fichiers par petits blocs (≤ 80 lignes par appel d'outil, avec `cat >>` ou edits successifs) et exécute un premier  … [2812 caractères tronqués]`

  ```
started subagent 778e3881-ad18-4228-9a49-dc9ad5c4a5c9
  ```

### 🤖 Assistant

⏵ Lancement du sous-agent N4.13 (augmentation diacritique sur mots vus)

- **subagent** `{"description": "N4.13 diacritiques augmentation", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris les fichiers par blocs ≤ 80 lignes (append/edits), exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep` … [2585 caractères tronqués]`

  ```
started subagent a619f656-2491-44a5-ac0a-d1fb07c00e6a
  ```

### 🤖 Assistant

⏵ Intégration de l'adaptateur v14 (pièce 2) dans les documents de pilotage

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text(); o=t\nold=\"non intégré ([checkpoint](../../reports/rapport-chef-v14-checkpoint.md)) |\"\nnew=\"non intégré ([checkpoint](../../reports/rapport-chef-v14-checkpoint.md)) ; **pièce 2** ad … [1351 caractères tronqués]`

  ```
ok
  ```

### 👤 Utilisateur

Agent 3c7676a7-7e44-4f6e-a8e1-d1b667700b6d sent a message: 
⏵ 1. fait — tête de calibration V14 livrée : 3 articles DUDH fra, couverture moyenne 0,8053 (0,9412/0,6415/0,8333), inconnu moyen 0,1947, inconnu_déclaré 3/3, confiance moyenne par article 0,2193 (poolée 0,1887, médiane 0,2384), statut_l3 33 vrai / 9 inconnu / 0 faux à τ=0,01 ; 11 tests verts.
2. fichiers — tools/calibration_v14.py ; tools/tests/test_calibration_v14.py ; reports/rapport-calibration-v14.md ; reports/calibration-v14.json ; work/calibration-v14/ (articles/*, controles.json, instrument.json, empreintes.json, sortie.txt).
3. mesure — python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14 → 3 articles fra lus, JSON strict relu, sha256 lexique aaa505f7…0dae vérifié, degrés somme 1 (14 atomes), déterminisme identique ; python3 tools/tests/test_calibration_v14.py → 11 tests OK (~1 s).
4. contrôle négatif — mots hors lexique : couverture 0,0, inconnu 1,0, confiance 0,0, 0 vrai/14 inconnu ; caractères mélangés graines 0/1 : couverture 0,0476/0,0, inconnu 0,9524/1,0 ; NaN/±∞ refusés CALIB_NAN/CALIB_INF ; sha256 lexique altéré refusé CALIB_LEX_SHA256 ; JSON strict allow_nan=False ; mélange de mots invariant (sac).
5. ce qui pourrait le rendre faux — calibration sur lexique/proxy (pas chef), tokenisation regex + STOPWORDS_FR proxy sans rôles du décomposeur, confiance = concentration normalisée non validée, seuil couverture 0,90 de garde non mesuré, vecteurs centrés float16 dépendants de Ȳ, corpus 3 articles/76 mots de contenu.
6. limites — non testé : rôles/ordre (identite), intégration moteur, golden des 3 articles, comparaison au chef (checkpoint reports/chef-v14-mlp-torch.npz présent mais non consommé) ; on ne prétend pas battre le lexique.
7. prochaine action — évaluer le chef (matrice+mots) avec la même tête sur les 3 articles et comparer au lexique sous protocole identique ; puis mesurer le seuil de couverture et étendre le corpus.
8. diff d'état — N6.6f pièce n°3 : tête de calibration livrée (calibration_v14.py, 11 tests verts, JSON strict) ; mesure DUDH fra 3 articles : couverture 0,8053, inconnu 0,1947, statut 33 vrai/9 inconnu/0 faux ; non intégrée, aucun golden.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

### 🤖 Assistant

⏵ Lancement du sous-agent « proxy v14 » (adaptateur + chef sérialisé + calibration)

- **subagent** `{"description": "N6.6f proxy v14 complet", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n 'a,bp'`), n'ouvre aucu … [2293 caractères tronqués]`

  ```
started subagent 4d47d0b0-17d9-41f5-a045-508e97833420
  ```

### 👤 Utilisateur

Background subagent 3c7676a7-7e44-4f6e-a8e1-d1b667700b6d finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — tête de calibration V14 livrée : 3 articles DUDH fra, couverture moyenne 0,8053 (0,9412/0,6415/0,8333), inconnu moyen 0,1947, inconnu_déclaré 3/3, confiance moyenne par article 0,2193 (poolée 0,1887, médiane 0,2384), statut_l3 33 vrai / 9 inconnu / 0 faux à τ=0,01 ; 11 tests verts.
2. fichiers — tools/calibration_v14.py ; tools/tests/test_calibration_v14.py ; reports/rapport-calibration-v14.md ; reports/calibration-v14.json ; work/calibration-v14/ (articles/*, controles.json, instrument.json, empreintes.json, sortie.txt).
3. mesure — python3 tools/calibration_v14.py --mesurer --json reports/calibration-v14.json --travail work/calibration-v14 → 3 articles fra lus, JSON strict relu, sha256 lexique aaa505f7…0dae vérifié, degrés somme 1 (14 atomes), déterminisme identique ; python3 tools/tests/test_calibration_v14.py → 11 tests OK (~1 s).
4. contrôle négatif — mots hors lexique : couverture 0,0, inconnu 1,0, confiance 0,0, 0 vrai/14 inconnu ; caractères mélangés graines 0/1 : couverture 0,0476/0,0, inconnu 0,9524/1,0 ; NaN/±∞ refusés CALIB_NAN/CALIB_INF ; sha256 lexique altéré refusé CALIB_LEX_SHA256 ; JSON strict allow_nan=False ; mélange de mots invariant (sac).
5. ce qui pourrait le rendre faux — calibration sur lexique/proxy (pas chef), tokenisation regex + STOPWORDS_FR proxy sans rôles du décomposeur, confiance = concentration normalisée non validée, seuil couverture 0,90 de garde non mesuré, vecteurs centrés float16 dépendants de Ȳ, corpus 3 articles/76 mots de contenu.
6. limites — non testé : rôles/ordre (identite), intégration moteur, golden des 3 articles, comparaison au chef (checkpoint reports/chef-v14-mlp-torch.npz présent mais non consommé) ; on ne prétend pas battre le lexique.
7. prochaine action — évaluer le chef (matrice+mots) avec la même tête sur les 3 articles et comparer au lexique sous protocole identique ; puis mesurer le seuil de couverture et étendre le corpus.
8. diff d'état — N6.6f pièce n°3 : tête de calibration livrée (calibration_v14.py, 11 tests verts, JSON strict) ; mesure DUDH fra 3 articles : couverture 0,8053, inconnu 0,1947, statut 33 vrai/9 inconnu/0 faux ; non intégrée, aucun golden.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

### 🤖 Assistant

⏵ Intégration de la calibration v14 (pièce 3) dans roadmap, manques et index

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:60])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"18 tests, non intégré ([adapta … [1326 caractères tronqués]`

  ```
2775 reports/README.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Ajout de la pièce v14 à l'état courant (dix puces)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text(); o=t\nold=\"- **R / D / décisions (17/12).**\"\nnew=\"- **N6.6f v14 — pièces 1–3 (18/12).** Checkpoint MLP torch sérialisé/rejoué (MRR 0,0209 vs lexique 0,0262, rechargement 1,5e-7 ; sous le l … [935 caractères tronqués]`

  ```
ok
  en-cours · 1734 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
EXIT:0
  ```

### 🤖 Assistant

⏵ Validation groupée des nouveaux tests (N4.12, adaptateur, calibration)

- **bash** `{"command": "set +e\npython3 -m pytest tools/tests/test_n4_robustesse.py -q 2>&1 | tail -4; echo \"n4rob:$?\"\npython3 tools/tests/test_adaptateur_v14_mots.py 2>&1 | tail -4; echo \"adapt:$?\"\npython3 tools/tests/test_calibration_v14.py 2>&1 | tail -4; echo \"calib:$?\"", "description": "Run new te … [108 caractères tronqués]`

  ```
.........                                                                [100%]
9 passed in 0.13s
n4rob:0
Ran 18 tests in 4.802s

OK
[V14Projector] Loaded 7542 EN words, 57 MWEs
adapt:0

OK
jetons=6 contenu=4 connus=4 couverture=1.0000 inconnu=0.0000 inconnu_declare=False confiance=0.2174 statut_l3=11v/3i/0f
degres: ∃=0.3519, ∆=0.0339, ∼=0.0692, ↗=0.0024, ⊙=0.1323, ⧖=0.0841, ◇=0.0499, №=0.0351, ⊕=0.0653, ⊗=0.0939, λ=0.0249, ⊞=0.0526, ≍=0.0000, ≡=0.0045
calib:0
  ```

### 🤖 Assistant

⏵ Point sur les quatre sous-agents actifs (OCR, int6, N4.13, proxy v14)

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut.md reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut work/a62-flux-int6 work/n4-diacritiques work/proxy-v14 2>/dev/n … [138 caractères tronqués]`

  ```
ven 18 déc 2026 11:40:40 EST
---
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [inactive] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [inactive] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [inactive] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
1675720e-7cd5-4e00-be86-ecf52ac8c8cf [running] — N6.7 OCR brut échantillon
778e3881-ad18-4228-9a49-dc9ad5c4a5c9 [running] — A6.2 flux int6/int4 (incrémental)
a619f656-2491-44a5-ac0a-d1fb07c00e6a [running] — N4.13 diacritiques augmentation
4d47d0b0-17d9-41f5-a045-508e97833420 [running] — N6.6f proxy v14 complet
  ```

### 🤖 Assistant

⏵ Ajout de N4.12 au résumé natif de la roadmap master

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap.md'); t=p.read_text(); o=t\nold=\"**N4.11** **73/80 exact (91,25 %)** sur mots tenus (8 règles), règle inédite zéro-shot 0/98 ;\"\nnew=\"**N4.11** **73/80 exact (91,25 %)** sur mots tenus (8 règles), **N4.12 robuste … [270 caractères tronqués]`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Attente des résultats OCR/int6/N4.13/proxy v14

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut.md reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut work/a62-flux-int6 work/n4-diacritiques work/proxy-v1 … [140 caractères tronqués]`

  ```
ven 18 déc 2026 11:41:21 EST
---
work/n4-diacritiques:
total 0

work/n6-7-ocr-brut:
total 8
-rw-r--r--. 1 stephane stephane 1877 18 déc 11:41 manifeste.json
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237f5ce.txt
  ```

### 🤖 Assistant

⏵ Vérification des tableaux après les éditions de résultats

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Check tables/links after latest doc edits", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
✅ 2445 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6709 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 62 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
EXIT:0
  ```

### 🤖 Assistant

⏵ Attente courte des prochains rapports de sous-agents

- **bash** `{"command": "sleep 15; date; ls -lt reports/ | head -10; echo '---'; ls -lt work/n6-7-ocr-brut work/n4-diacritiques work/a62-flux-int6 work/proxy-v14 2>/dev/null | head -30", "description": "Wait and check incoming reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:41:51 EST
total 46760
-rw-r--r--. 1 stephane stephane   23608 18 déc 11:40 README.md
-rw-------. 1 stephane stephane   12089 18 déc 11:39 rapport-calibration-v14.md
-rw-------. 1 stephane stephane   10456 18 déc 11:38 rapport-adaptateur-v14-mots.md
-rw-r--r--. 1 stephane stephane   10988 18 déc 11:38 calibration-v14.json
-rw-r--r--. 1 stephane stephane   37381 18 déc 11:37 adaptateur-v14-mots.json
-rw-r--r--. 1 stephane stephane   10752 18 déc 11:34 rapport-n4-12-robustesse.md
-rw-r--r--. 1 stephane stephane   24452 18 déc 11:34 resultats-n4-12-robustesse.json
-rw-r--r--. 1 stephane stephane    4652 18 déc 11:29 rapport-chef-v14-checkpoint.md
-rw-r--r--. 1 stephane stephane    6455 18 déc 11:28 chef-v14-checkpoint.json
---
work/n6-7-ocr-brut:
total 12
-rw-r--r--. 1 stephane stephane 2506 18 déc 11:41 manifeste.json
-rw-r--r--. 1 stephane stephane 3502 18 déc 11:41 01ddd1cb88a1ef00.txt
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237f5ce.txt

work/n4-diacritiques:
total 0
[stderr]
ls: write error: Broken pipe
  ```

### 🤖 Assistant

⏵ Allègement de reports/README pour accueillir les fiches de la fin de journée

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-sonde-atomes-3b.md`]'):\n        lines[i]='| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** … [1303 caractères tronqués]`

  ```
2756 reports/README.md
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Attente des retours des sous-agents OCR/int6/N4.13/proxy

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut.md reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut work/n4-diacritiques work/a62-flux-int6 work/proxy-v1 … [135 caractères tronqués]`

  ```
ven 18 déc 2026 11:42:26 EST
---
work/n6-7-ocr-brut:
total 12
-rw-r--r--. 1 stephane stephane 2506 18 déc 11:41 manifeste.json
-rw-r--r--. 1 stephane stephane 3502 18 déc 11:41 01ddd1cb88a1ef00.txt
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237f5ce.txt

work/n4-diacritiques:
total 0
  ```

### 🤖 Assistant

⏵ Contrôle des processus OCR et des sous-agents

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'tesseract|pdftoppm|sft_natif|eval_split|python' | grep -vE 'grep|fail2ban|docwatch|ebook|calibre' | head -20; echo '---'; date", "description": "Check running OCR/training processes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2277  8-12:31:42  0.0 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   3352  8-12:31:35  0.1 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
1926321       01:21  0.4 python3 tools/ocr_brut.py --echantillon 3
1927056       00:05  187 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-uyoxaxjo/page-2.png - -l fra+eng
---
ven 18 déc 2026 11:42:32 EST
  ```

### 🤖 Assistant

⏵ Attente courte des livrables restants

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut.md reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut work/n4-diacritiques work/a62-flux-int6 work/proxy-v1 … [139 caractères tronqués]`

  ```
ven 18 déc 2026 11:42:59 EST
---
work/n6-7-ocr-brut:
total 24
-rw-r--r--. 1 stephane stephane 3216 18 déc 11:42 manifeste.json
-rw-r--r--. 1 stephane stephane 9593 18 déc 11:42 045fff6a8cfbf10d.txt
-rw-r--r--. 1 stephane stephane 3502 18 déc 11:41 01ddd1cb88a1ef00.txt
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237f5ce.txt

work/n4-diacritiques:
total 0
  ```

### 🤖 Assistant

⏵ Attente des rapports OCR, int6, N4.13 et proxy

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut.md reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n4-diacritiques work/a62-flux-int6 work/proxy-v14 2>/dev/null | hea … [129 caractères tronqués]`

  ```
ven 18 déc 2026 11:43:31 EST
---
work/n4-diacritiques:
total 0
  ```

### 🤖 Assistant

⏵ Vérification des statuts des sous-agents actifs

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [inactive] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [inactive] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [inactive] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
1675720e-7cd5-4e00-be86-ecf52ac8c8cf [running] — N6.7 OCR brut échantillon
778e3881-ad18-4228-9a49-dc9ad5c4a5c9 [running] — A6.2 flux int6/int4 (incrémental)
a619f656-2491-44a5-ac0a-d1fb07c00e6a [running] — N4.13 diacritiques augmentation
4d47d0b0-17d9-41f5-a045-508e97833420 [running] — N6.6f proxy v14 complet
  ```

### 🤖 Assistant

⏵ Attente des retours OCR/int6/N4.13/proxy v14

- **bash** `{"command": "sleep 20; date; ls -lt reports/ | head -12; echo '---'; ls -lt work/n6-7-ocr-brut work/n4-diacritiques work/a62-flux-int6 work/proxy-v14 2>/dev/null | head -35", "description": "Wait and check reports and work directories", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 11:44:02 EST
total 46772
-rw-------. 1 stephane stephane    2828 18 déc 11:43 rapport-n6-7-ocr-brut.md
-rw-------. 1 stephane stephane    6085 18 déc 11:43 n6-7-ocr-brut.json
-rw-r--r--. 1 stephane stephane   23470 18 déc 11:42 README.md
-rw-------. 1 stephane stephane   12089 18 déc 11:39 rapport-calibration-v14.md
-rw-------. 1 stephane stephane   10456 18 déc 11:38 rapport-adaptateur-v14-mots.md
-rw-r--r--. 1 stephane stephane   10988 18 déc 11:38 calibration-v14.json
-rw-r--r--. 1 stephane stephane   37381 18 déc 11:37 adaptateur-v14-mots.json
-rw-r--r--. 1 stephane stephane   10752 18 déc 11:34 rapport-n4-12-robustesse.md
-rw-r--r--. 1 stephane stephane   24452 18 déc 11:34 resultats-n4-12-robustesse.json
-rw-r--r--. 1 stephane stephane    4652 18 déc 11:29 rapport-chef-v14-checkpoint.md
-rw-r--r--. 1 stephane stephane    6455 18 déc 11:28 chef-v14-checkpoint.json
---
work/n6-7-ocr-brut:
total 24
-rw-r--r--. 1 stephane stephane 3216 18 déc 11:42 manifeste.json
-rw-r--r--. 1 stephane stephane 9593 18 déc 11:42 045fff6a8cfbf10d.txt
-rw-r--r--. 1 stephane stephane 3502 18 déc 11:41 01ddd1cb88a1ef00.txt
-rw-r--r--. 1 stephane stephane  363 18 déc 11:41 00ef43742237
… [77 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du verdict OCR brut (N6.7)

- **bash** `{"command": "sed -n '1,22p' reports/rapport-n6-7-ocr-brut.md", "description": "Read OCR raw sample verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# OCR brut de l'échantillon N6.7 — 3 documents fra, 9 pages (limite « texte brut non stocké »)

> **Statut** : ✅ **mesuré le 2026-12-18** — **échantillon** de 3 documents `fra` ≤ 5 pages (9 pages OCRisées) sur les 186 documents / 76 contenus uniques de la campagne ; campagne **non lancée**.
> **Chiffre** : 3/3 succès, 0 refus, **13 010 caractères**, **13 458 octets**, **9 pages**, **87,865 s** au total (1,214 s ; 11,099 s ; 75,550 s) ; rejeu `00ef43742237f5ce` : sha256 identique `98250e35…` (1,209 s).
> **Mesure** : `python3 tools/ocr_brut.py --echantillon 3` → `termine: 3 ok, 0 refus, duree_totale_s=87.865` ; sélection : 92 documents fra uniques 1..5 pages, tri par id croissant, 3 premiers = `00ef43742237f5ce` (1 p., f202028024_Radar_de_positionnement_facilitation_visuelle.png.pdf), `01ddd1cb88a1ef00` (4 p., 001.0 Plans annotes - Inconnu(e).pdf), `045fff6a8cfbf10d` (4 p., 004.0 Inconnu(e) 2022, DiagSamCD Douglas - Inconnu(e).pdf) ; chemins complets dans le manifeste.
> **Dispositif** : [`../tools/ocr_brut.py`](../tools/ocr_brut.py) ré-utilise par import `tools/ocr_scans.py:ocr_pdf` (tesseract 5.5.4, pdftoppm 150 dpi) avec TMP privé nettoyé ; sortie `work/n6-7-ocr-brut/<id>.txt` + 
… [1560 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de l'échantillon OCR brut (N6.7) dans l'état et les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:60])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"**N6.7 OCR FR** 186 docs / 76  … [1662 caractères tronqués]`

  ```
MISS docs/pilotage/roadmap-n-natif.md **N6.7 OCR FR** 186 docs / 76 uniques / 3 798 pages, 11 690 
  en-cours · 1749 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2765 reports/README.md
  ```

### 🤖 Assistant

⏵ Correction de l'insertion OCR brut dans la page natif

- **bash** `{"command": "grep -o \"\\*\\*N6.7\\*\\* OCR français[^|]*\" docs/pilotage/roadmap-n-natif.md | head -2", "description": "Find exact N6.7 text in natif roadmap", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
**N6.7** OCR français 186 docs / 76 uniques / 3 798 pages, 11 690 observables, **0,4770 vs 0,1529** (p 0,0001), anglais 0,511
  ```

### 👤 Utilisateur

Agent 1675720e-7cd5-4e00-be86-ecf52ac8c8cf sent a message: 
N6.7 OCR brut — échantillon mesuré (2026-12-18), fichiers autorisés créés uniquement, aucun commit.

FAIT : outil non intrusif tools/ocr_brut.py ré-OCRise via import tools/ocr_scans.py:ocr_pdf (tesseract 5.5.4, pdftoppm 150 dpi, TMP privé nettoyé) et stocke work/n6-7-ocr-brut/<id>.txt + manifeste.json (sha256, octets, pages, durée, source). Sélection --echantillon 3 déterministe : 92 docs fra uniques 1..5 pages triés par id → 00ef43742237f5ce, 01ddd1cb88a1ef00, 045fff6a8cfbf10d. Mode --campagne prêt : 186 docs fra dédupliqués par hash de ocr-index.jsonl → 76 contenus uniques (représentant = plus petit id), NON lancé, aucun des 76 contenus n'est prétendu stocké.

MESURE : `python3 tools/ocr_brut.py --echantillon 3` → 3 ok, 0 refus, 9 pages, 13 010 caractères, 13 458 octets, 87,865 s (1,214 + 11,099 + 75,550 s). Rejeu `--id 00ef43742237f5ce` : sha256 identique 98250e358c862fb38d6df9660940bce453877523d5bccf1629a993669545b630 (1,209 s). Tests : `python3 tools/tests/test_ocr_brut.py` → 8 tests OK en 2,85 s.

CONTRÔLE NÉGATIF : fichier texte non-PDF ou vide → REFUS ... PDF_SANS_PAGES, rc 1, aucun .txt créé, manifeste termine_avec_refus. Refus nommés mesurés via CLI : PDF_ABSENT, LANGUE_NON_FRA, PAGES_ZERO, PDF_SANS_PAGES (tous rc 1, 0 .txt) ; OCR_VIDE couvert par test unitaire.

FICHIERS : tools/ocr_brut.py, tools/tests/test_ocr_brut.py, reports/rapport-n6-7-ocr-brut.md (10 lignes), reports/n6-7-ocr-brut.json (JSON strict validé), work/n6-7-ocr-brut/ (3 .txt + manifeste.json). Aucun fichier existant modifié ; pyc nettoyés.

LIMITES / FAUX POSSIBLE : échantillon 3/186 seulement ; ré-OCR ≠ texte d'origine non stocké ; rejeu identique mesuré sur 1 doc/1 page ; coût très hétérogène (1,2–75,6 s pour 1–4 pages), campagne non estimée ; en campagne texte plafonné à --pages-max 40 et normalisé par ocr_pdf ; durées/horodatage du manifeste non déterministes.

LIGNE EN-COURS (≤60 mots) : N6.7 OCR brut : échantillon 3 docs fra (00ef…, 01dd…, 045f…) ré-OCRisés avec tools/ocr_brut.py → work/n6-7-ocr-brut/ (13 010 car., 13 458 o., 9 p., 87,9 s ; rejeu identique ; refus et contrôle négatif OK ; JSON/fiche) ; campagne 76 contenus prête via --campagne, non lancée.

PROCHAINE ACTION : lancer la campagne `python3 tools/ocr_brut.py --campagne` (76 contenus uniques) dans une fenêtre CPU, puis rapprocher du rapport N6.7. COMMIT : aucun. BLOCAGE : aucun.

### 🤖 Assistant

⏵ Insertion du résultat OCR brut dans la ligne N6

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/roadmap-n-natif.md'); t=p.read_text()\nold=\"**N6.7** OCR français 186 docs / 76 uniques / 3 798 pages, 11 690 observables, **0,4770 vs 0,1529** (p 0,0001), anglais 0,511 \"\nnew=\"**N6.7** OCR français 186 docs / 76 unique … [448 caractères tronqués]`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Estimation du coût d'une campagne OCR brute parallèle (N6.7)

- **bash** `{"command": "nproc; python3 - <<'PY'\nimport json,collections\np='work/dossier-vivant/ocr-index.jsonl'\nrows=[json.loads(l) for l in open(p) if l.strip()]\nfra=[r for r in rows if r.get('langue')=='fra'] if any('langue' in r for r in rows) else []\nprint('ocr-index keys',list(rows[0].keys())[:10])\n … [759 caractères tronqués]`

  ```
40
ocr-index keys ['id', 'source', 'relpath', 'erreur', 'ms']
fra docs 186 uniques approx 74 pages uniques 1228 pages total 3798
sample pages [('25e7492a43c7fb3d', 1, 'Notes, chiefly intended - Inconnu(e).pdf'), ('5d464305ecf61f8c', 1, '/001.0 WXX@DFROBOT-WXX, New Printout.pdf'), ('38e2dcf921fdec24', 5, '/My Kindle Content/MachineConsciente.pdf'), ('02aa29c0d3a47a26', 40, 'iblio/My Kindle Content/Electronique.pdf'), ('0df16d2ead2f5b34', 40, 're un projet informatique - Eyrolles.pdf')]
  ```

### 👤 Utilisateur

Background subagent 1675720e-7cd5-4e00-be86-ecf52ac8c8cf finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — échantillon N6.7 ré-OCRisé et stocké : 3 docs fra (00ef43742237f5ce, 01ddd1cb88a1ef00, 045fff6a8cfbf10d), 9 pages, 13 010 car., 13 458 octets, 87,865 s, rejeu sha256 identique ; 76 contenus uniques prêts mais campagne NON lancée.
2. fichiers — tools/ocr_brut.py ; tools/tests/test_ocr_brut.py ; reports/rapport-n6-7-ocr-brut.md ; reports/n6-7-ocr-brut.json ; work/n6-7-ocr-brut/ (3 .txt + manifeste.json).
3. mesure — python3 tools/ocr_brut.py --echantillon 3 → 3 ok, 0 refus, 87,865 s ; python3 tools/tests/test_ocr_brut.py → 8 tests OK (2,9 s) ; rejeu --id 00ef43742237f5ce → sha256 identique 98250e35… (1,209 s).
4. contrôle négatif — fichier texte non-PDF ou vide → REFUS PDF_SANS_PAGES, rc 1, aucun .txt, manifeste termine_avec_refus ; refus mesurés PDF_ABSENT, LANGUE_NON_FRA, PAGES_ZERO, PDF_SANS_PAGES (OCR_VIDE en test).
5. ce qui pourrait le rendre faux — ré-OCR ≠ texte d'origine non stocké ; échantillon 3/186 non représentatif ; coût hétérogène 1,2–75,6 s ; plafond --pages-max 40 et normalisation ocr_pdf ; rejeu mesuré sur 1 doc seulement.
6. limites — non testé : campagne des 76 contenus (non lancée, 0 stocké), comparaison au texte original, rejeu multi-page/multi-processus, OCR réel au-delà d'1 page.
7. prochaine action — lancer python3 tools/ocr_brut.py --campagne (76 contenus uniques) en fenêtre CPU puis rapprocher du N6.7.
8. diff d'état — en-cours (≤60 mots) : N6.7 OCR brut : échantillon 3 docs fra (00ef…, 01dd…, 045f…) ré-OCRisés avec tools/ocr_brut.py → work/n6-7-ocr-brut/ (13 010 car., 13 458 o., 9 p., 87,9 s ; rejeu identique ; refus et contrôle négatif OK ; JSON/fiche) ; campagne 76 contenus prête via --campagne, non lancée.
9. commit — aucun.
10. blocage — aucun (campagne non lancée volontairement : coût hétérogène observé).

### 🤖 Assistant

⏵ Point sur int6, N4.13 et proxy v14

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n4-diacritiques work/a62-flux-int6 work/proxy-v14 2>/dev/null | head -30; echo '---'; ls -l tools/a62_flux_int … [179 caractères tronqués]`

  ```
ven 18 déc 2026 11:44:59 EST
---
work/n4-diacritiques:
total 0
---
-rw-r--r--. 1 stephane stephane 49017 18 déc 11:44 tools/a62_flux_int6.py
-rw-------. 1 stephane stephane 27636 18 déc 11:44 tools/n4_diacritiques.py
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Inspection rapide du CLI ocr_brut pour concevoir la campagne parallèle

- **bash** `{"command": "grep -n \"add_argument\\|def main\\|def ocr_un\\|def campagne\\|--campagne\\|--id\\|--sortie\\|work\" tools/ocr_brut.py | head -60", "description": "Inspect ocr_brut CLI options", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
7:dans `work/n6-7-ocr-brut/<id>.txt` avec un manifeste JSON (sha256, octets, pages, durée,
14:  * `--campagne` : lignes `fra` dédupliquées par le champ `hash` de
15:    `work/dossier-vivant/ocr-index.jsonl` (76 contenus uniques attendus sur les 186 documents),
17:  * `--id ID` : traite une ligne précise (rejeu, contrôle des refus).
26:  python3 tools/ocr_brut.py --campagne
27:  python3 tools/ocr_brut.py --id <id> --sortie /tmp/essai
47:TERMES_DEFAUT = RACINE / "work/dossier-vivant/termes-ocr.jsonl"
48:OCR_INDEX_DEFAUT = RACINE / "work/dossier-vivant/ocr-index.jsonl"
49:SORTIE_DEFAUT = RACINE / "work/n6-7-ocr-brut"
330:def main(argv=None) -> int:
333:    g.add_argument("--echantillon", type=int, metavar="N",
335:    g.add_argument("--campagne", action="store_true",
337:    g.add_argument("--id", dest="id_cible", help="traite une ligne précise (rejeu/refus)")
338:    ap.add_argument("--entree", type=pathlib.Path, default=TERMES_DEFAUT)
339:    ap.add_argument("--index-ocr", type=pathlib.Path, default=OCR_INDEX_DEFAUT)
340:    ap.add_argument("--sortie", type=pathlib.Path, default=SORTIE_DEFAUT)
341:    ap.add_argument("--pages-max", type=int, default=40)
  ```

### 🤖 Assistant

⏵ Lancement de la campagne OCR brute parallèle (N6.7, 76 contenus)

- **subagent** `{"description": "N6.7 campagne OCR brute parallèle", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min (si dépassé, arrête-toi proprement et rends le partiel mesuré). **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichie … [2712 caractères tronqués]`

  ```
started subagent aed44b73-d356-401f-9360-1e682d58433f
  ```

### 🤖 Assistant

⏵ Allègement supplémentaire de reports/README pour les dernières fiches

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-protocole-date.md`]'):\n        lines[i]='| [`rapport-protocole-date.md`](rapport-protocole-date.md) | **Panini** — pro … [901 caractères tronqués]`

  ```
2756 reports/README.md
  ```

### 🤖 Assistant

⏵ Attente des sous-agents int6/N4.13/proxy/OCR campagne

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/n4-diacritiques work/a62-flux-int6 work/proxy-v14 work/n6- … [163 caractères tronqués]`

  ```
ven 18 déc 2026 11:45:53 EST
---
work/n4-diacritiques:
total 152
-rw-r--r--. 1 stephane stephane   239 18 déc 11:45 train.log
-rw-r--r--. 1 stephane stephane  5868 18 déc 11:45 manifeste.json
-rw-r--r--. 1 stephane stephane  3311 18 déc 11:45 preregistrement.md
-rw-r--r--. 1 stephane stephane 37260 18 déc 11:45 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane 94774 18 déc 11:45 corpus_train_augmente.jsonl

work/a62-flux-int6:
total 4
-rw-r--r--. 1 stephane stephane 2241 18 déc 11:45 resume.txt
  ```

### 🤖 Assistant

⏵ Lecture du résumé int6 (A6.2)

- **bash** `{"command": "cat work/a62-flux-int6/resume.txt 2>/dev/null", "description": "Read A6.2 int6 measurement summary", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ PAR GROUPES (int6 G=16/32/64, int4 G=32) ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/corpus_en_val.txt · train/dev/test = 2048 / 512 / 1024 jetons · seq=128 · fuite=0 o
  flux f32 : top1 4658688 · top2 9317376 · dense 37269504 o/jeton

  régime                           schéma      k  flux o/jet   ÷top2  ÷dense       PPL   ΔPPL% qual. ÷10/top2 ÷10/dense
  controle_f32_appris_top1         f32         1     4658688    2.00    8.00   32.2952    0.00   oui      non       non
  controle_f32_oracle_top2         f32         2     9317376    1.00    4.00    35.987   11.43   non      non       non
  int6_g16_appris_top1             int6_g16    1     1164672    8.00   32.00   32.2614   -0.10   oui      non       non
  int6_g32_appris_top1             int6_g32    1     1019088    9.14   36.57   32.1865   -0.34   oui      non       non
  int6_g64_appris_top1             int6_g64    1      946320    9.85   39.38   32.4714    0.55   oui      non       non
  int4_g32_appris_top1             int4_g32    1      727920   12.80   51.20   32.4768    0.56   oui      OUI       OUI
  int2_g32_appris_top1             int2_g32    
… [1007 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la finalisation du rapport int6 et de N4.13

- **bash** `{"command": "sleep 10; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n4-diacritiques work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null | head -30", "description": " … [108 caractères tronqués]`

  ```
ven 18 déc 2026 11:46:19 EST
---
work/n4-diacritiques:
total 152
-rw-r--r--. 1 stephane stephane   874 18 déc 11:46 train.log
-rw-r--r--. 1 stephane stephane  5868 18 déc 11:45 manifeste.json
-rw-r--r--. 1 stephane stephane  3311 18 déc 11:45 preregistrement.md
-rw-r--r--. 1 stephane stephane 37260 18 déc 11:45 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane 94774 18 déc 11:45 corpus_train_augmente.jsonl
  ```

### 🤖 Assistant

⏵ Attente des rapports int6 / N4.13 / proxy / campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; tail -3 work/n4-diacritiques/train.log 2>/dev/null; ls -lt work/a62-fl … [190 caractères tronqués]`

  ```
ven 18 déc 2026 11:46:42 EST
---
pas 300 · perte 0.0013
pas 400 · perte 0.0498
pas 500 · perte 0.0009
work/a62-flux-int6:
total 4
-rw-r--r--. 1 stephane stephane 2241 18 déc 11:45 resume.txt
  ```

### 🤖 Assistant

⏵ Attente courte des prochains résultats de sous-agents

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; tail -2 work/n4-diacritiques/train.log 2>/dev/null; ls -lt work/proxy- … [164 caractères tronqués]`

  ```
ven 18 déc 2026 11:47:09 EST
---
}
end 2026-12-18 16:47:02 UTC
  ```

### 🤖 Assistant

⏵ Vérification de l'évaluation N4.13 et des rapports int6/proxy

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/n4-diacritiques | head -8; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null … [134 caractères tronqués]`

  ```
ven 18 déc 2026 11:47:32 EST
---
total 554660
-rw-r--r--. 1 stephane stephane       510 18 déc 11:47 eval_q28-diacritiques.log
-rw-r--r--. 1 stephane stephane       490 18 déc 11:47 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane     14166 18 déc 11:47 eval_base_q28_e80.json
-rw-r--r--. 1 stephane stephane       924 18 déc 11:47 train_meta.json
-rw-r--r--. 1 stephane stephane      1228 18 déc 11:47 train.log
-rw-r--r--. 1 stephane stephane 567785774 18 déc 11:47 q28-diacritiques.pt
-rw-r--r--. 1 stephane stephane      5868 18 déc 11:45 manifeste.json
---
  ```

### 🤖 Assistant

⏵ Lecture anticipée du résultat N4.13

- **bash** `{"command": "cat work/n4-diacritiques/eval_q28-diacritiques.log 2>/dev/null", "description": "Read N4.13 evaluation log", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
start 2026-12-18 16:47:32 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/q28-diacritiques.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/eval_q28-diacritiques.json
  ```

### 🤖 Assistant

⏵ Attente de l'évaluation N4.13 et des rapports int6/proxy

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; cat work/n4-diacritiques/eval_q28-diacritiques.log 2>/dev/null | tail -8; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-br … [156 caractères tronqués]`

  ```
ven 18 déc 2026 11:47:58 EST
start 2026-12-18 16:47:32 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/q28-diacritiques.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques/eval_q28-diacritiques.json
[tenus_canonique] préfixe 78/80 · exact 78/80
[tenus_deux_casses] préfixe 154/160 · exact 153/160
end 2026-12-18 16:47:57 UTC
---
  ```

### 🤖 Assistant

⏵ Vérification de la rédaction des rapports N4.13 et int6

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null | head - … [166 caractères tronqués]`

  ```
ven 18 déc 2026 11:48:16 EST
---
---
total 554716
-rw-r--r--. 1 stephane stephane     20467 18 déc 11:47 synthese.json
-rw-r--r--. 1 stephane stephane       640 18 déc 11:47 eval_q28-diacritiques.log
-rw-r--r--. 1 stephane stephane     36254 18 déc 11:47 eval_q28-diacritiques.json
-rw-r--r--. 1 stephane stephane       490 18 déc 11:47 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane     14166 18 déc 11:47 eval_base_q28_e80.json
  ```

### 🤖 Assistant

⏵ Relance discrète du sous-agent proxy v14 pour un noyau minimal

- **send_message** `{"agent_id": "4d47d0b0-17d9-41f5-a045-508e97833420", "message": "Point de cadrage : écris immédiatement un noyau minimal de `tools/proxy_v14.py` (≤80 lignes, chargement du npz d'états par adapter + checkpoint npz numpy + calibration) et exécute-le ; n'ouvre aucun gros fichier avec read. Si une pièce … [77 caractères tronqués]`

  ```
message delivered to agent 4d47d0b0-17d9-41f5-a045-508e97833420
  ```

### 🤖 Assistant

⏵ Attente des rapports N4.13, int6 et proxy

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-a6.2-flux-int6.md reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md 2>/dev/null; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null | head -20", "description": "Wait and check report … [65 caractères tronqués]`

  ```
ven 18 déc 2026 11:48:45 EST
-rw-r--r--. 1 stephane stephane 5250 2026-12-18 11:48 reports/rapport-a6.2-flux-int6.md
---
work/proxy-v14:
total 96
-rw-r--r--. 1 stephane stephane 22602 18 déc 11:48 mesure-copie.json
-rw-r--r--. 1 stephane stephane 73521 18 déc 11:48 predictions-chef-dudh.npz
  ```

### 🤖 Assistant

⏵ Lecture du verdict A6.2 int6/int4 groupé

- **bash** `{"command": "sed -n '1,22p' reports/rapport-a6.2-flux-int6.md", "description": "Read A6.2 int6/int4 verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — flux d'experts quantifié par groupes (int6/int4) : porte ÷10 vs top-2 **ATTEINTE** par int4 G=32
- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, ΔNLL +0,00561 [IC95 −0,01636 ; +0,02806], +0,56 %), **≤ seuil qualité 32,618152** (1,01 × 32,2952), flux **727 920 o/jeton** = **÷12,8000** vs top-2 f32 (**9 317 376**) et **÷51,2000** vs dense f32 (**37 269 504**) → **porte qualité ET flux ≤ 931 737,6 : ATTEINTE**.
- **Chiffre (int6)** : G=16 PPL 32,2614 / flux 1 164 672 (÷8,00, non) ; G=32 PPL 32,1865 / flux 1 019 088 (÷9,14, non) ; G=64 PPL 32,4714 (qualité oui) / flux **946 320** (÷9,8459, **non** : dépasse 931 737,6 de 14 582,4 o, soit 6,50 bits/param effectifs > 6,4).
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → **14,462 s**, JSON strict sans NaN/Inf ; **10 tests verts** : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` (6,239 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_
… [2320 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de la porte A6.2 ÷10 atteinte (int4 groupé) dans tous les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:80])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n\n# fiche A6.2\nrep('docs/pilotage/backlog/A6.2-moe-local.md',[\n(\"**18/12 … [6152 caractères tronqués]`

  ```
MISS docs/pilotage/roadmap-a-moteur.md **A6.2** : chronomètre par couche **fait**
  en-cours · 1747 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2764 reports/README.md
  ```

### 🤖 Assistant

⏵ Inspection de la ligne A6 pour corriger la prochaine action

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nfor l in pathlib.Path('docs/pilotage/roadmap-a-moteur.md').read_text().splitlines():\n if l.startswith('| **A6**'):\n  cells=[c.strip() for c in l.split('|')[1:-1]]\n  print(len(cells)); print(cells[3][:500])\nPY", "description": "Inspect roadmap A6 row … [76 caractères tronqués]`

  ```
4
**A6.2** : flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM (11,4× le fichier), le disque ne voit que le chargement ; chrono 23/24 à ±2 %, MLP 84,6 % ; cache d'abord, routage à 32 jetons r 0,84 ; compteur 1,097 Go/jeton (0,773 au lot 4) ; coupe 12+12 à +0,4 % (3 584 o/jeton) ; trace v3 2,12 % pour +0,12 % de PPL ; lot 32 ×1,64 de temps, ÷4,4 de flux, −0,03 % PPL ; **HC 17/12** : 1 638 400 val/jeton = 6,55 Mo f32, 838,86 Mo/passe de 128, borne haute
  ```

### 🤖 Assistant

⏵ Vérification des rapports N4.13, proxy v14 et campagne OCR

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-n4-13-diacritiques.md reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/proxy-v14 work/n4-diacritiques work/n6-7-ocr-brut-campagne 2>/dev/null | head -30", "descrip … [119 caractères tronqués]`

  ```
ven 18 déc 2026 11:49:40 EST
-rw-------. 1 stephane stephane 8010 2026-12-18 11:49 reports/rapport-n4-13-diacritiques.md
---
work/proxy-v14:
total 96
-rw-r--r--. 1 stephane stephane 22602 18 déc 11:48 mesure-copie.json
-rw-r--r--. 1 stephane stephane 73521 18 déc 11:48 predictions-chef-dudh.npz

work/n4-diacritiques:
total 554716
-rw-r--r--. 1 stephane stephane     20467 18 déc 11:47 synthese.json
-rw-r--r--. 1 stephane stephane       640 18 déc 11:47 eval_q28-diacritiques.log
-rw-r--r--. 1 stephane stephane     36254 18 déc 11:47 eval_q28-diacritiques.json
-rw-r--r--. 1 stephane stephane       490 18 déc 11:47 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane     14166 18 déc 11:47 eval_base_q28_e80.json
-rw-r--r--. 1 stephane stephane       924 18 déc 11:47 train_meta.json
-rw-r--r--. 1 stephane stephane      1228 18 déc 11:47 train.log
-rw-r--r--. 1 stephane stephane 567785774 18 déc 11:47 q28-diacritiques.pt
-rw-r--r--. 1 stephane stephane      5868 18 déc 11:45 manifeste.json
-rw-r--r--. 1 stephane stephane      3311 18 déc 11:45 preregistrement.md
-rw-r--r--. 1 stephane stephane     37260 18 déc 11:45 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane     
… [46 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du verdict N4.13 (diacritiques)

- **bash** `{"command": "sed -n '1,24p' reports/rapport-n4-13-diacritiques.md", "description": "Read N4.13 diacritics augmentation verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80
> **Chiffre** : 78/80 exact (97,50 %) et préfixe 78/80 sur E80 (8 règles × 10 mots tenus) ; référence N4.11 73/80 (91,25 %), gain +5 items ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques/q28-diacritiques.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160 ; base q28 0/80.
> **Dispositif** : corpus N4.11 784 paires + 8 règles × 30 mots accentués × 2 casses = 480 paires (1264 paires, graine 0, ajout mélangé par `random.Random(0)` puis concaténé), fuite 0 ; sélection déterministe par fréquence décroissante puis ordre lexicographique dans `data/corpus_fr_train.txt`, hors 49 mots vus et hors 10 mots tenus ni leurs sous-chaînes (vérifié) ; pré-enregistrement horodaté avant entraînement (`work/n4-diacritiques/preregistrement.md`, sha256 `770caf7f...`, écrit 16:45:21 UTC ; entraînement 1
… [2530 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la longueur des puces avant intégration N4.13

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\nt=pathlib.Path('docs/pilotage/en-cours.md').read_text()\nsec=t.split('## Ce qui est en cours')[1].split('## Les chiffres')[0]\nfor l in sec.splitlines():\n if l.startswith('- '):\n  print(len(l.split()), l[:70])\nPY", "description": "Measure en-cours … [79 caractères tronqués]`

  ```
49 - **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interl
75 - **A6.2 — flux, routage et quantification (17–18/12).** Flux 16,6 Mo 
51 - **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 val/test, 
53 - **N1 surface, adaptateur, décodages (17–18/12).** Projection neutre 
55 - **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `142m_rope_
66 - **N4 / N6 / N6.7 (15–17/12).** N4.9 inédites 9/20 exact, N4.10 casse
75 - **N4.11 — règles couvertes, split par donnée (18/12).** 8 règles cou
56 - **N6.6f v14 — pièces 1–3 (18/12).** Checkpoint MLP torch sérialisé/r
45 - **R / D / décisions (17/12).** J4 41/46 désaccords, Panini 26 signat
35 - **Pilotage (18/12).** Roadmap découpée en pages A/B/N/R ; backlog 50
  ```

### 🤖 Assistant

⏵ Intégration de N4.13 (diacritiques) dans fiche, roadmap et état

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/backlog/N4-usage-sft.md',[\n(\"([fiche](../../../reports … [3028 caractères tronqués]`

  ```
en-cours · 1736 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2768 reports/README.md
  ```

### 👤 Utilisateur

Agent a619f656-2491-44a5-ac0a-d1fb07c00e6a sent a message: 
⏵ 1. fait — N4.13 positif pré-enregistré : exact E80 = 78/80 (97,50 %), préfixe 78/80 ; référence N4.11 73/80 (91,25 %) ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %) ; base q28 0/80 ; fuite 0 ; échecs restants E80 : 2 sur « île » (maj ÎLE→ÊLE, min ÎLE→éle) ; 5/7 échecs N4.11 corrigés.
2. fichiers — tools/n4_diacritiques.py ; tools/tests/test_n4_diacritiques.py ; reports/rapport-n4-13-diacritiques.md ; reports/resultats-n4-13-diacritiques.json ; work/n4-diacritiques/ (corpus_train_augmente.jsonl 1264 paires, preregistrement.md, manifeste.json, q28-diacritiques.pt, eval_*.json, synthese.json).
3. mesure — python3 tools/n4_diacritiques.py --etape preparer puis CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape entrainer (sft_natif.py --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur) puis --etape evaluer (work/n4-sft-142m/eval_split.py, greedy 32 o) → base 0/80, E80 78/80 exact/préfixe, E160 153/160 exact (154/160 préfixe), par règle E80 : repete 10/10, maj 9/10, min 9/10, deux 10/10, parentheses 10/10, guillemets 10/10, crochets 10/10, trois_fois 10/10 ; tests 7 passed.
4. contrôle négatif — base q28 non entraînée 0/80 (0/80 préfixe) ; fuite des 10 mots tenus 0 occurrence (sous-chaîne insensible à la casse) sur les 1264 paires ; 30 mots sélectionnés uniques/accentués hors vus/tenus et sous-chaînes.
5. ce qui pourrait le rendre faux — un seul seed, un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires / 10 mots tenus fixés (1 item = 1,25 point), un seul run, évaluation greedy 32 octets ; sélection top-30 fréquence sans î/ç/ù ; score non testé multi-seed.
6. limites — non testé : généralisation zéro-shot des règles, stabilité multi-seed, autres corpus/tailles, transfert isolé par accent ; pré-enregistrement 16:45:21 UTC, entraînement 16:46:03–16:47:02 UTC, sha256 prereg 770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c.
7. prochaine action — tester un second seed et/ou une sélection incluant î (pré-enregistrée séparément) pour cibler « île » ; ne pas requalifier ce run.
8. diff d'état — en-cours : N4.13 positif pré-enregistré, 78/80 exact E80 (97,50 %) vs 73/80 N4.11, E160 153/160, base 0/80, fuite 0 ; 2 échecs restants sur île ; rapport/JSON/tests livrés, aucun commit.
9. commit — aucun (pas de git add).
10. blocage — aucun.

### 👤 Utilisateur

Background subagent a619f656-2491-44a5-ac0a-d1fb07c00e6a finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — N4.13 positif pré-enregistré : exact E80 = 78/80 (97,50 %), préfixe 78/80 ; référence N4.11 73/80 (91,25 %) ; E160 indicatif 153/160 exact (95,62 %), préfixe 154/160 (96,25 %) ; base q28 0/80 ; fuite 0 ; échecs restants E80 : 2 sur « île » (maj ÎLE→ÊLE, min ÎLE→éle) ; 5/7 échecs N4.11 corrigés.
2. fichiers — tools/n4_diacritiques.py ; tools/tests/test_n4_diacritiques.py ; reports/rapport-n4-13-diacritiques.md ; reports/resultats-n4-13-diacritiques.json ; work/n4-diacritiques/ (corpus_train_augmente.jsonl 1264 paires, preregistrement.md, manifeste.json, q28-diacritiques.pt, eval_*.json, synthese.json).
3. mesure — python3 tools/n4_diacritiques.py --etape preparer puis CUDA_VISIBLE_DEVICES=1 python3 tools/n4_diacritiques.py --etape entrainer (sft_natif.py --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur) puis --etape evaluer (work/n4-sft-142m/eval_split.py, greedy 32 o) → base 0/80, E80 78/80 exact/préfixe, E160 153/160 exact (154/160 préfixe), par règle E80 : repete 10/10, maj 9/10, min 9/10, deux 10/10, parentheses 10/10, guillemets 10/10, crochets 10/10, trois_fois 10/10 ; tests 7 passed.
4. contrôle négatif — base q28 non entraînée 0/80 (0/80 préfixe) ; fuite des 10 mots tenus 0 occurrence (sous-chaîne insensible à la casse) sur les 1264 paires ; 30 mots sélectionnés uniques/accentués hors vus/tenus et sous-chaînes.
5. ce qui pourrait le rendre faux — un seul seed, un seul couple lot/lr, 800 pas, 30 mots ajoutés, E80 = 80 paires / 10 mots tenus fixés (1 item = 1,25 point), un seul run, évaluation greedy 32 octets ; sélection top-30 fréquence sans î/ç/ù ; score non testé multi-seed.
6. limites — non testé : généralisation zéro-shot des règles, stabilité multi-seed, autres corpus/tailles, transfert isolé par accent ; pré-enregistrement 16:45:21 UTC, entraînement 16:46:03–16:47:02 UTC, sha256 prereg 770caf7f5cef6a010df07fe7d21fad635aee2e2a7323afc8c5eb98e61826415c.
7. prochaine action — tester un second seed et/ou une sélection incluant î (pré-enregistrée séparément) pour cibler « île » ; ne pas requalifier ce run.
8. diff d'état — en-cours : N4.13 positif pré-enregistré, 78/80 exact E80 (97,50 %) vs 73/80 N4.11, E160 153/160, base 0/80, fuite 0 ; 2 échecs restants sur île ; rapport/JSON/tests livrés, aucun commit.
9. commit — aucun (pas de git add).
10. blocage — aucun.

### 🤖 Assistant

⏵ Point sur le proxy v14 et la campagne OCR brute

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null | head -30; echo '---'; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut|tesseract|proxy' | g … [142 caractères tronqués]`

  ```
ven 18 déc 2026 11:50:10 EST
---
work/proxy-v14:
total 96
-rw-r--r--. 1 stephane stephane 22602 18 déc 11:48 mesure-copie.json
-rw-r--r--. 1 stephane stephane 73521 18 déc 11:48 predictions-chef-dudh.npz
---
 176551  8-01:54:47  0.0 /usr/bin/gmenudbusmenuproxy
 176556  8-01:54:47  0.0 /usr/bin/xembedsniproxy
  ```

### 🤖 Assistant

⏵ Vérification des scripts proxy et campagne OCR

- **bash** `{"command": "ls -l tools/proxy_v14.py tools/tests/test_proxy_v14.py tools/ocr_brut_campagne.py tools/tests/test_ocr_brut_campagne.py 2>/dev/null; date", "description": "Check proxy and campaign source files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-------. 1 stephane stephane 24644 18 déc 11:50 tools/ocr_brut_campagne.py
-rw-------. 1 stephane stephane 39044 18 déc 11:48 tools/proxy_v14.py
-rw-------. 1 stephane stephane 13706 18 déc 11:49 tools/tests/test_proxy_v14.py
ven 18 déc 2026 11:50:18 EST
  ```

### 👤 Utilisateur

Agent 778e3881-ad18-4228-9a49-dc9ad5c4a5c9 sent a message: 
A6.2 flux int6/int4 groupé terminé (aucun fichier existant modifié, aucun commit).

Résultat : int4 par groupes de 32 (k=1, politique apprise top-1) ATTEINT la porte ÷10 vs top-2 f32 : PPL test 32,4768 ≤ 32,618152 (1,01×32,2952, ΔNLL +0,00561 [−0,01636 ; +0,02806]) et flux 727 920 o/jeton ≤ 931 737,6 (÷12,8000 vs top-2 9 317 376 ; ÷51,2000 vs dense 37 269 504).
int6 : G=16 PPL 32,2614 / flux 1 164 672 (÷8,00) ; G=32 PPL 32,1865 / flux 1 019 088 (÷9,14) ; G=64 PPL 32,4714 (qualité oui) / flux 946 320 (÷9,8459, échec flux de 14 582,4 o ; 946 296 avec pool agrégé, échec aussi). 6,5002 bits/param effectifs > 6,4.
Contrôles négatifs : int2 G=32 PPL 35,4535 (+9,78 %, chute confirmée) ; poids aléatoires PPL 62,6681 (+94,05 %) ; déterminisme quantification écart 0 ; original intact bit-à-bit + SHA identique ; référence f32 reproduite (32,2952 / flux 4 658 688, 9 317 376, 37 269 504) ; 13 refus nommés (BITS_INVALIDE, GROUPE_INVALIDE, VALEUR_NON_FINIE, TENSEUR_VIDE, DIVISIBILITE_EXPERT, AXE_EXPERT_INCONNU, PARAMETRES_INVALIDES, K_INVALIDE) ; JSON strict rejette NaN/Inf.
Mesure : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → 14,462 s, JSON strict `drave.a6.2-flux-int6` v1, 8 régimes. Tests : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` → 10 tests OK (6,2–6,6 s).
Fichiers créés : tools/a62_flux_int6.py, tools/tests/test_a62_flux_int6.py, reports/rapport-a6.2-flux-int6.md, reports/a6.2-flux-int6.json, work/a62-flux-int6/resume.txt et sortie_mesure.log.
Limites : petit modèle 11,8 M, un corpus, 1 024 jetons test, PTQ sans calibration/réentraînement, pas de 30B, pas de latence, une graine ; marge qualité int4 0,43 %.
Prochaine action : qualifier int4_g32 sur autres graines/corpus + calibration/réentraînement, mesurer latence/coût réel des échelles, puis 30B ; tester int6 G=128/partage d'échelles.

### 🤖 Assistant

⏵ Attente des résultats proxy v14 et campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/proxy-v14 work/n6-7-ocr-brut-campagne 2>/dev/null | head -25; echo '---'; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut|tesseract| … [161 caractères tronqués]`

  ```
ven 18 déc 2026 11:50:44 EST
-rw-------. 1 stephane stephane 8858 2026-12-18 11:50 reports/rapport-proxy-v14-chef.md
---
work/proxy-v14:
total 96
-rw-r--r--. 1 stephane stephane 22602 18 déc 11:48 mesure-copie.json
-rw-r--r--. 1 stephane stephane 73521 18 déc 11:48 predictions-chef-dudh.npz
---
1931588       00:00 25.5 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/ocr_brut_campagne.py && python3 -c " from tools import ocr_brut_campagne as oc docs, sel = oc.preparer_selection() print('sel', sel['n_selectionnes'], sel['n_hash_uniques'], sel['n_documents_fra'], sel['conforme_attendu'], sel['ids'][:2], sel['ids'][-1]) print('pages_decl', sel['pages_declarees_total']) try:     oc.preparer_selection(attendu=75) except oc.RefusCampagne as e:     print('refus attendu', e.code) " && echo "---neg---" && time python3 tools/ocr_brut_campagne.py --controle-negatif-seul && echo "rc=$?" && date
1931602       00:00  150 python3 tools/ocr_brut_campagne.py --controle-negatif-seul
  ```

### 👤 Utilisateur

Background subagent 778e3881-ad18-4228-9a49-dc9ad5c4a5c9 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — chiffre : int4 groupé G=32 (k=1, top-1 appris) atteint la porte ÷10 vs top-2 f32 : PPL test 32,4768 ≤ 32,618152 (1,01 × 32,2952), flux 727 920 o/jeton ≤ 931 737,6 (÷12,80 vs top-2, ÷51,20 vs dense) ; int6 G=64 PPL 32,4714 mais flux 946 320 (÷9,85, échec) ; int6 G=16/32 flux 1 164 672/1 019 088.
2. fichiers — chemins : `tools/a62_flux_int6.py`, `tools/tests/test_a62_flux_int6.py`, `reports/rapport-a6.2-flux-int6.md`, `reports/a6.2-flux-int6.json`, `work/a62-flux-int6/` ; aucun fichier existant modifié.
3. mesure — commande + résultat : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → 14,462 s, JSON strict 8 régimes ; `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` → 10 tests OK (6,2–6,6 s).
4. contrôle négatif — ce qui échoue : int2 G=32 PPL 35,4535 (+9,78 %) ; poids aléatoires PPL 62,6681 (+94,05 %) ; déterminisme 0 ; référence f32 reproduite ; original intact SHA ; 13 refus nommés ; JSON strict rejette NaN/Inf.
5. ce qui pourrait le rendre faux : marge qualité int4 faible (0,43 %, IC95 ΔNLL inclut 0), un seul corpus/graine, 1 024 jetons de test, politique entraînée sur f32, PTQ sans calibration, débit = compte d'octets non matériel.
6. limites — non testé : petit modèle 11,8 M, un corpus, 1 024 jetons, PTQ naïf, pas de run 30B, pas de latence, une seule graine.
7. prochaine action : qualifier int4_g32 sur autres graines/corpus avec calibration/réentraînement, mesurer latence/coût réel des échelles, puis 30B ; tester int6 G=128/partage d'échelles.
8. diff d'état — ligne pour en-cours : A6.2 flux int6/int4 groupé mesuré (outil `a62_flux_int6.py`, JSON strict, 10 tests verts) ; int4 G=32 atteint la porte ÷10 vs top-2 (PPL 32,4768, flux 727 920) ; int6 G=64 échoue le flux (946 320) ; contrôles int2 35,4535, aléatoire 62,6681 ; limite 11,8 M/PTQ.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Lecture du verdict proxy v14

- **bash** `{"command": "sed -n '1,24p' reports/rapport-proxy-v14-chef.md 2>/dev/null", "description": "Read proxy v14 verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Rapport — proxy bout-en-bout v14 : états natifs fins-de-mots → chef MLP torch → calibration → lexique

> **Ligne de roadmap** : **N6.6f/v14 pièce 4** (proxy bout-en-bout, suite des pièces 1–3) · **Date** : 2026-12-18
> **Verdict (chiffre)** : ✅ **proxy mesuré sur 3 articles DUDH français (150 états × 5 folds moyennisés)** — calibration chef : couverture **0,8053**, inconnu **0,1947**, confiance **0,2340** (lexique **0,2193**), statut Ł3 **31 vrai / 11 inconnu / 0 faux** contre **33 / 9 / 0** pour le lexique (2 divergences `№`, art. 1 et 3) ; **53 paires** alignées couvertes (47 mots uniques) : corrélation de profil **0,9777** mais corrélation centrée **0,0745**, MRR **0,1262** (aléatoire uniforme **0,0944**, identité lexique **1,0000** triviale). **Le chef reste sous le lexique et n'est pas intégré.**
> **Mesure** : `python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14` → `reports/proxy-v14-chef.json` strict relu, `work/proxy-v14/predictions-chef-dudh.npz` (5×150×14 + moyenne), 150 lignes, 3 articles `fra` de `data/udhr/_fra.txt` (lignes 1–3, identiques à `articles_propres.jsonl`), 76 mots de contenu dont 55 connus, 3×14 atomes.
> **Dispositif** : é
… [3667 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration du proxy v14 (pièce 4) dans roadmap, manques et état

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"([calibration](../../reports/r … [1748 caractères tronqués]`

  ```
en-cours · 1754 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2775 reports/README.md
  ```

### 🤖 Assistant

⏵ Point sur la campagne OCR brute en cours

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-proxy-v14-chef.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut-campagne 2>/dev/null | head -20; echo '---'; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut|tesseract|pdftoppm' | grep -v grep  … [132 caractères tronqués]`

  ```
ven 18 déc 2026 11:51:02 EST
-rw-------. 1 stephane stephane 8858 2026-12-18 11:50 reports/rapport-proxy-v14-chef.md
---
total 16
-rw-r--r--. 1 stephane stephane 7347 18 déc 11:50 manifeste.json
-rw-r--r--. 1 stephane stephane   72 18 déc 11:50 059f5a65f460e372.txt
-rw-r--r--. 1 stephane stephane  363 18 déc 11:50 00ef43742237f5ce.txt
-rw-r--r--. 1 stephane stephane    0 18 déc 11:50 campagne.log
---
1931771       00:05  1.6 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781       00:05  3.8 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1931790       00:05  2.4 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id 01ddd1cb88a1ef00 --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-tmp/ocr-brut-campagne-kwy6m90y/worke
… [4827 caractères tronqués]
  ```

### 👤 Utilisateur

Agent 4d47d0b0-17d9-41f5-a045-508e97833420 sent a message: 
N6.6f/v14 pièce 4 livrée (proxy bout-en-bout, sans toucher aux fichiers existants, aucun commit/git add).
FICHIERS : tools/proxy_v14.py (821 l.), tools/tests/test_proxy_v14.py (14 tests verts, pytest et unittest), reports/rapport-proxy-v14-chef.md (10 premières lignes = chiffre, mesure, dispositif, contrôles, ce qui pourrait le rendre faux), reports/proxy-v14-chef.json (strict, sha256 3a00068b078ca9eb1f1f053a6a5fbffb8c5ee9aeccc16475f00b49cfe35a356d), work/proxy-v14/predictions-chef-dudh.npz + mesure-copie.json.
MESURE : python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14 → 3 articles DUDH français, 150 états×384, 5 folds appliqués et prédictions normalisées moyennisées puis renormalisées (choix documenté), tête calibration_v14 τ=0,01 sur les mêmes 55 mots couverts (76 mots de contenu) : couverture 0,8053, inconnu 0,1947 (identiques lexique par construction), confiance chef 0,2340 vs lexique 0,2193, statut Ł3 31 vrai/11 inconnu/0 faux vs 33/9/0 (2 divergences № art. 1 et 3) ; 53 paires alignées (47 mots uniques ; 16/32/5) : corr. profil 0,9777 mais corr. centrée 0,0745, MRR 0,1262 vs aléatoire 0,0944 et identité lexique 1,0 triviale ; statut paires 539/41/162 vs 580/160/2, accord 539/742=0,7264. Écart nommé : chef sous le lexique (réf. entraînement MRR 0,0209<0,0262, corr. 0,0878<0,1617), non intégré ; rien ne prétend qu'il bat le lexique.
CONTRÔLES NÉGATIFS : poids permutés (graine 0) et aléatoires (graine 1, σ=0,1) → distributions normalisées, 10–13 atomes non nuls, divergentes (écart max 0,546/0,515 ; corr. profil −0,090/+0,032 ; MRR 0,091/0,104) ; texte mélangé graine 3 (140 jetons, 102 contenus) → couverture 0, inconnu 1,0, confiance 0, confiance 0, 14 inconnu ; sha256 altéré refusé (chef sha256_altere, lexique CALIB_LEX_SHA256) ; déterminisme identique (sha256_run1=run2=a9f4e82f… sur sortie par défaut) ; JSON strict relu avec refus NaN/Infinity.
LIMITES : 3 articles, 53 paires/47 mots ; couverture/inconnu partagés avec le lexique ; pas de rôles/ordre/identité, pas de torch, pas d'intégration. PROCHAINE ACTION : accepter la mesure du proxy ou entraîner une tête 384→14 sur paires DUDH pour réduire l'écart de structure par mot. Blocage : aucun.

### 🤖 Assistant

⏵ Validation des tests int6, N4.13 et proxy v14

- **bash** `{"command": "set +e\ntimeout 120 ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 2>&1 | tail -5; echo \"int6:$?\"\ntimeout 120 python3 -m pytest tools/tests/test_n4_diacritiques.py -q 2>&1 | tail -4; echo \"n413:$?\"\ntimeout 120 python3 -m pytest tools/tests/test_proxy_v14.py -q 2>& … [150 caractères tronqués]`

  ```
..........
----------------------------------------------------------------------
Ran 10 tests in 6.842s

OK
int6:0
.......                                                                  [100%]
7 passed in 3.34s
n413:0
..............                                                           [100%]
14 passed in 2.21s
proxy:0
  ```

### 👤 Utilisateur

Background subagent 4d47d0b0-17d9-41f5-a045-508e97833420 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. Fait — chiffre : proxy bout-en-bout mesuré (chef sous le lexique, non intégré) : couverture 0,8053, inconnu 0,1947, confiance chef 0,2340 vs lexique 0,2193, statut Ł3 31 vrai/11 inconnu/0 faux vs 33/9/0 (2 divergences №) ; 53 paires : corr. centrée 0,0745, MRR 0,1262 (aléatoire 0,0944, identité lexique 1,0 triviale).
2. Fichiers — tools/proxy_v14.py, tools/tests/test_proxy_v14.py, reports/rapport-proxy-v14-chef.md, reports/proxy-v14-chef.json, work/proxy-v14/{predictions-chef-dudh.npz,mesure-copie.json} ; aucun fichier existant modifié.
3. Mesure — python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14 → 3 articles DUDH, 150 états, 5 folds moyennisés, 76 mots de contenu dont 55 connus ; 14 tests verts (pytest 14 passed).
4. Contrôle négatif — poids permutés/aléatoires non triviaux et divergents (écart max 0,546/0,515, MRR 0,091/0,104) ; texte mélangé → couverture 0/inconnu 1/14 inconnu ; sha256 altéré refusé (sha256_altere, CALIB_LEX_SHA256) ; déterminisme identique ; JSON strict.
5. Ce qui pourrait le rendre faux — 3 articles/53 paires/47 mots ; couverture-inconnu partagés avec le lexique ; corr. profil 0,9777 portée par le profil moyen (corr. centrée 0,0745) ; confiance non validée ; moyenne 5 folds = choix ; MRR non comparable au checkpoint.
6. Limites — non testé : rôles/ordre/identité, intégration moteur, golden 3 articles, au-delà des 3 articles DUDH, torch/réentraînement ; texte mélangé sans états natifs précalculés.
7. Prochaine action — accepter la mesure du proxy ou entraîner une tête 384→14 sur paires DUDH pour réduire l'écart de structure par mot.
8. Diff d'état (en-cours) — Proxy v14 pièce 4 mesuré : 3 articles DUDH, 150 états, chef 5 folds, calibration couverture 0,8053, confiance 0,2340 vs lexique 0,2193, statut Ł3 31/11/0 vs 33/9/0, 53 paires corr. centrée 0,0745, MRR 0,1262 vs 0,0944 ; chef sous lexique, non intégré ; 14 tests verts.
9. Commit — aucun (pas de git add, aucun fichier existant modifié).
10. Blocage — aucun.

### 🤖 Assistant

⏵ Inspection des options a62_flux_int6 pour un brief de robustesse

- **bash** `{"command": "grep -n \"add_argument\\|def mesurer\\|def main\" tools/a62_flux_int6.py | head -40; echo '---'; grep -n \"CORPUS\\|seed\\|graine\" tools/a62_flux_int6.py | head -40", "description": "Inspect A6.2 int6 tool options for robustness task", "workdir": "/home/stephane/Data13TB/stephane/GitHu … [11 caractères tronqués]`

  ```
370:def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
968:def main(argv: list[str] | None = None) -> int:
971:    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
972:    ap.add_argument("--json", type=pathlib.Path, default=None,
974:    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
975:    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
976:    ap.add_argument("--n-train", type=int, default=2048)
977:    ap.add_argument("--n-dev", type=int, default=512)
978:    ap.add_argument("--n-test", type=int, default=1024)
979:    ap.add_argument("--seq", type=int, default=128)
980:    ap.add_argument("--epochs", type=int, default=250)
981:    ap.add_argument("--lr", type=float, default=0.05)
982:    ap.add_argument("--device", default="cpu")
983:    ap.add_argument("--seed", type=int, default=20261218)
984:    ap.add_argument("--boot", type=int, default=1000)
---
14:  * politique linéaire apprise `etat` top-1 k=1, mêmes graines/hyperparamètres ;
53:CORPUS_DEFAUT = a62.CORPUS_DEFAUT
347:              seed: int) -> dict[str, float]:
351:    graine_nom = sum((i + 1) * ord(c) for i, c in enumerate(nom))
352:  
… [1251 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de deux sous-agents de robustesse : A6.2 int4 (seed/corpus) et N4.14 (second seed)

- **subagent** `{"description": "A6.2 int4 robustesse seed/corpus", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **CONTEXTE STRICT** : ne lis aucun fichier > 70 lignes d'un coup (`sed`/`grep`) ; n'ouvre pas les gros JSON avec read ; CPU uniquement, pas de GPU. Règle a … [2377 caractères tronqués]`
- **subagent** `{"description": "N4.14 second seed N4.13", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`sed`/`grep`, `grep -n 'def '`). GPU 1 uniquemen … [1888 caractères tronqués]`

  ```
started subagent a0fc05da-8094-4e4a-bbe2-3fdefbfc4d61
  ```


  ```
started subagent 2f085528-fc64-48ed-9622-da9ee605dfad
  ```

### 🤖 Assistant

⏵ Point sur la campagne OCR brute et les robustesses A6.2/N4.14

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; echo '---'; tail -5 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-brut-campa … [222 caractères tronqués]`

  ```
ven 18 déc 2026 11:52:29 EST
---
---
total 404
-rw-r--r--. 1 stephane stephane 21822 18 déc 11:52 manifeste.json
-rw-r--r--. 1 stephane stephane   150 18 déc 11:52 4023af686a2331f8.txt
-rw-r--r--. 1 stephane stephane 78253 18 déc 11:52 141c49d0bcecfdbe.txt
-rw-r--r--. 1 stephane stephane    56 18 déc 11:52 37c5164f1f454af4.txt
-rw-r--r--. 1 stephane stephane  1847 18 déc 11:52 2b675ad04694e54f.txt
-rw-r--r--. 1 stephane stephane  3147 18 déc 11:52 328e3e71e511766d.txt
-rw-r--r--. 1 stephane stephane  1959 18 déc 11:52 2313609f03566918.txt
-rw-r--r--. 1 stephane stephane 63884 18 déc 11:52 02aa29c0d3a47a26.txt
-rw-r--r--. 1 stephane stephane 65009 18 déc 11:52 0a4f14f93e8d03a8.txt
  ```

### 🤖 Assistant

⏵ Suivi de la campagne OCR brute et des deux robustesses

- **bash** `{"command": "sleep 15; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -3 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; ls -lt work/n4-seed2 work/a … [171 caractères tronqués]`

  ```
ven 18 déc 2026 11:52:59 EST
31
---
  ```

### 🤖 Assistant

⏵ Attente des résultats A6.2 robustesse, N4.14 et campagne OCR

- **bash** `{"command": "sleep 20; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; echo '---'; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; ls -lt work/n4-seed2 work/a6.2-int4-robustesse  … [151 caractères tronqués]`

  ```
ven 18 déc 2026 11:53:26 EST
31
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
work/a6.2-int4-robustesse:
total 0
  ```

### 🤖 Assistant

⏵ Attente des robustesses et de la campagne OCR

- **bash** `{"command": "sleep 20; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -3 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; ls -lt work/a6.2-int4-robus … [168 caractères tronqués]`

  ```
ven 18 déc 2026 11:53:51 EST
34
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
work/a6.2-int4-robustesse:
total 32
-rw-r--r--. 1 stephane stephane 32388 18 déc 11:53 mesure_A_seed7_en.json
  ```

### 🤖 Assistant

⏵ Attente des prochains résultats (A6.2 robustesse, N4.14, OCR)

- **bash** `{"command": "sleep 20; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -3 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md reports/rapport-n6-7-ocr-brut-campagne.m … [196 caractères tronqués]`

  ```
ven 18 déc 2026 11:54:17 EST
37
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
work/a6.2-int4-robustesse:
total 64
-rw-r--r--. 1 stephane stephane 32368 18 déc 11:53 mesure_B_seed20261218_fr.json
-rw-r--r--. 1 stephane stephane 32388 18 déc 11:53 mesure_A_seed7_en.json
  ```

### 🤖 Assistant

⏵ Lecture anticipée des deux runs de robustesse A6.2 int4

- **bash** `{"command": "python3 - <<'PY'\nimport json,glob\nfor f in sorted(glob.glob('work/a6.2-int4-robustesse/mesure_*.json')):\n d=json.load(open(f))\n print('\\n',f)\n print(json.dumps(d.get('verdict'),ensure_ascii=False)[:800])\nPY", "description": "Summarize A6.2 int4 robustness run verdicts", "workdir" … [52 caractères tronqués]`

  ```
work/a6.2-int4-robustesse/mesure_A_seed7_en.json
{"reference_qualite": "controle_f32_appris_top1", "perplexite_reference_f32": 32.2952, "seuil_qualite_ppl": 32.618152, "seuil_qualite_formule": "PPL_test <= 1.01 * 32.2952 = 32.618152", "seuil_qualite_ppl_mesure": 32.618152, "seuil_reduction_div10": 10.0, "reference_cout_top2_f32_par_jeton": 9317376, "reference_cout_dense_f32_par_jeton": 37269504, "seuil_flux_div10_vs_top2_f32": 931737.6, "candidats_groupes": ["int6_g16_appris_top1", "int6_g32_appris_top1", "int6_g64_appris_top1", "int4_g32_appris_top1"], "candidats_porte_atteinte_vs_top2_f32": ["int4_g32_appris_top1"], "candidats_porte_qualite": ["int6_g16_appris_top1", "int6_g32_appris_top1", "int6_g64_appris_top1", "int4_g32_appris_top1"], "candidats_porte_flux_div10_vs_top2_f32": ["int4_g32_appris_top1"], "porte_div10_atteinte_vs_top2_

 work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json
{"reference_qualite": "controle_f32_appris_top1", "perplexite_reference_f32": 3.9254, "seuil_qualite_ppl": 32.618152, "seuil_qualite_formule": "PPL_test <= 1.01 * 32.2952 = 32.618152", "seuil_qualite_ppl_mesure": 3.964654, "seuil_reduction_div10": 10.0, "reference_cout_top2_f32_par_jeton": 9
… [508 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des rapports de robustesse et de la campagne OCR

- **bash** `{"command": "sleep 15; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -3 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md reports/rapport-n6-7-ocr-brut-campagne.m … [183 caractères tronqués]`

  ```
ven 18 déc 2026 11:54:45 EST
40
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
  ```

### 🤖 Assistant

⏵ Attente des rapports A6.2 robustesse, N4.14 et campagne OCR

- **bash** `{"command": "sleep 15; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -2 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; ls -lt work/n4-seed2 work/a … [160 caractères tronqués]`

  ```
ven 18 déc 2026 11:55:14 EST
46
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
work/n4-seed2:
total 4
-rw-r--r--. 1 stephane stephane 1818 18 déc 11:55 preregistrement.md

work/a6.2-int4-robustesse:
total 64
-rw-r--r--. 1 stephane stephane 32368 18 déc 11:53 mesure_B_seed20261218_fr.json
-rw-r--r--. 1 stephane stephane 32388 18 déc 11:53 mesure_A_seed7_en.json
  ```

### 🤖 Assistant

⏵ Attente des résultats en cours (campagne OCR, robustesse A6.2, N4.14)

- **bash** `{"command": "sleep 20; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -2 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md 2>/dev/null; ls -lt work/n4-seed2 2>/dev … [131 caractères tronqués]`

  ```
ven 18 déc 2026 11:55:40 EST
48
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
total 8
-rw-r--r--. 1 stephane stephane  126 18 déc 11:55 train.log
-rw-r--r--. 1 stephane stephane 1818 18 déc 11:55 preregistrement.md
  ```

### 🤖 Assistant

⏵ Attente de la fin de la campagne OCR et des robustesses

- **bash** `{"command": "sleep 15; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -2 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md reports/rapport-n6-7-ocr-brut-campagne.m … [169 caractères tronqués]`

  ```
ven 18 déc 2026 11:56:06 EST
51
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
pas 500 · perte 0.0021
pas 600 · perte 0.0056
  ```

### 🤖 Assistant

⏵ Attente de la fin des trois sous-agents actifs

- **bash** `{"command": "sleep 20; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -2 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-a6.2-int4-robustesse.md reports/rapport-n4-14-seed2.md reports/rapport-n6-7-ocr-brut-campagne.m … [174 caractères tronqués]`

  ```
ven 18 déc 2026 11:56:33 EST
57
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
total 554496
-rw-r--r--. 1 stephane stephane       526 18 déc 11:56 eval_seed2.log
-rw-r--r--. 1 stephane stephane       887 18 déc 11:56 train_meta.json
-rw-r--r--. 1 stephane stephane 567784779 18 déc 11:56 q28-seed2.pt
-rw-r--r--. 1 stephane stephane       298 18 déc 11:56 train.log
-rw-r--r--. 1 stephane stephane      1818 18 déc 11:55 preregistrement.md
  ```

### 🤖 Assistant

⏵ Vérification de l'évaluation N4.14 et des derniers résultats

- **bash** `{"command": "sleep 15; date; cat work/n4-seed2/eval_seed2.log 2>/dev/null | tail -8; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-14-seed2.md reports/rapport-a6.2-int4-robustesse.md 2>/dev/null; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l", "description": "Check N4.14 eval … [76 caractères tronqués]`

  ```
ven 18 déc 2026 11:56:52 EST
start 2026-12-18 16:56:18 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-seed2/q28-seed2.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-seed2/eval_seed2.json
[tenus_canonique] préfixe 73/80 · exact 73/80
[tenus_deux_casses] préfixe 146/160 · exact 146/160
end 2026-12-18 16:56:48 UTC
---
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
62
  ```

### 🤖 Assistant

⏵ Attente de la finalisation N4.14 / A6.2 robustesse / OCR campagne

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n4-14-seed2.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -2 work/n6-7-ocr-brut-campagne/campagne.lo … [167 caractères tronqués]`

  ```
ven 18 déc 2026 11:57:12 EST
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
---
66
---
total 554536
-rw-r--r--. 1 stephane stephane       473 18 déc 11:56 eval_base.log
-rw-r--r--. 1 stephane stephane       608 18 déc 11:56 eval_seed2.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 11:56 eval_seed2.json
-rw-r--r--. 1 stephane stephane       887 18 déc 11:56 train_meta.json
-rw-r--r--. 1 stephane stephane 567784779 18 déc 11:56 q28-seed2.pt
-rw-r--r--. 1 stephane stephane       298 18 déc 11:56 train.log
-rw-r--r--. 1 stephane stephane      1818 18 déc 11:55 preregistrement.md
  ```

### 🤖 Assistant

⏵ Attente des rapports finaux de la vague

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-14-seed2.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -3 work/n6-7-ocr-brut-campagne/campagne.lo … [129 caractères tronqués]`

  ```
ven 18 déc 2026 11:57:38 EST
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
---
67
  ```

### 🤖 Assistant

⏵ Point sur les trois sous-agents restants

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n4-14-seed2.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; ls -lt work/n4-seed2 work/a6.2-int4-robustesse  … [125 caractères tronqués]`

  ```
ven 18 déc 2026 11:58:00 EST
-rw-------. 1 stephane stephane 2624 2026-12-18 11:53 reports/rapport-a6.2-int4-robustesse.md
---
69
work/n4-seed2:
total 554580
-rw-r--r--. 1 stephane stephane       597 18 déc 11:57 eval_base.log
-rw-r--r--. 1 stephane stephane     42106 18 déc 11:57 eval_base.json
-rw-r--r--. 1 stephane stephane       608 18 déc 11:56 eval_seed2.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 11:56 eval_seed2.json
-rw-r--r--. 1 stephane stephane       887 18 déc 11:56 train_meta.json
-rw-r--r--. 1 stephane stephane 567784779 18 déc 11:56 q28-seed2.pt
-rw-r--r--. 1 stephane stephane       298 18 déc 11:56 train.log
-rw-r--r--. 1 stephane stephane      1818 18 déc 11:55 preregistrement.md

work/a6.2-int4-robustesse:
total 72
-rw-r--r--. 1 stephane stephane 32368 18 déc 11:57 mesure_B_seed20261218_fr.json
  ```

### 🤖 Assistant

⏵ Attente des rapports N4.14 et A6.2 robustesse

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-14-seed2.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; echo '---'; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; ls -lt work/n4-seed2 work/a6.2-int4-robustesse  … [121 caractères tronqués]`

  ```
ven 18 déc 2026 11:58:26 EST
-rw-------. 1 stephane stephane 11746 2026-12-18 11:58 reports/rapport-a6.2-int4-robustesse.md
-rw-r--r--. 1 stephane stephane  3614 2026-12-18 11:58 reports/rapport-n4-14-seed2.md
---
72
work/n4-seed2:
total 554580
-rw-r--r--. 1 stephane stephane       597 18 déc 11:57 eval_base.log
-rw-r--r--. 1 stephane stephane     42106 18 déc 11:57 eval_base.json
-rw-r--r--. 1 stephane stephane       608 18 déc 11:56 eval_seed2.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 11:56 eval_seed2.json
-rw-r--r--. 1 stephane stephane       887 18 déc 11:56 train_meta.json
-rw-r--r--. 1 stephane stephane 567784779 18 déc 11:56 q28-seed2.pt
-rw-r--r--. 1 stephane stephane       298 18 déc 11:56 train.log
-rw-r--r--. 1 stephane stephane      1818 18 déc 11:55 preregistrement.md

work/a6.2-int4-robustesse:
  ```

### 🤖 Assistant

⏵ Lecture des verdicts A6.2 robustesse et N4.14

- **bash** `{"command": "echo '=== A6.2 robustesse ==='; sed -n '1,18p' reports/rapport-a6.2-int4-robustesse.md; echo '=== N4.14 ==='; sed -n '1,18p' reports/rapport-n4-14-seed2.md", "description": "Read robustness report verdicts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
=== A6.2 robustesse ===
# A6.2 — robustesse de int4 groupé G=32 : porte tenue sur A (graine 7), négatif nommé sur B (corpus FR)
- **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → **porte ATTEINTE** ; B (français, graine 20261218) PPL **3,9899** (réf f32 **3,9254**, +1,64 %, **> seuil 3,964654**), flux **727 920** (÷12,8) → **qualité NON, flux OUI → PORTE_NON_ATTEINTE_QUALITE**. Bilan : **1/2, la porte ne tient pas sur les deux**.
- **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure`, deux runs CPU (~15,5 s chacun ; orchestré : A 15,917 s, B 15,453 s), JSON agrégé strict sans NaN/Inf ; test léger de l'orchestrateur `TEST_LEGER_OK`.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique apprise top-1, PTQ int4 G=32 sur 30 tenseurs d'experts (routeur et `down.bias` f32). Qualité recalculée relativement à la **référence f32 du même run** (≤1,01×) car le CLI utilise `SEUIL_PPL = 32,618152` en dur.
- **Contrôle négatif** : `int2_g32` PPL **35,4535** (
… [2961 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de la robustesse A6.2 (négatif FR) et de N4.14 (seed 2)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n\n# A6.2 fiche\nrep('docs/pilotage/backlog/A6.2-moe-local.md',[\n(\"int2 G= … [7112 caractères tronqués]`

  ```
en-cours · 1757 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 👤 Utilisateur

Agent 2f085528-fc64-48ed-9622-da9ee605dfad sent a message: 
N4.14 terminé (GPU 1, pré-enregistré avant entraînement). Critère gelé : POSITIF si exact(E80) seed=2 >= 64/80 (80 %), base q28 0/80, fuite 0.
- Verdict : POSITIF_N4_14_SEED2 — E80 seed=2 = 73/80 (91,25 %), préfixe 73/80 ; E160 indicatif = 146/160 (91,25 %). Seed=1 = 78/80 (97,50 %, delta -5). Base q28 fraîche = 0/80 (E160 0/160), fuite mots tenus = 0 occurrence sur 1264 paires.
- Entraînement : même corpus work/n4-diacritiques/corpus_train_augmente.jsonl (sha256 77c9a94d…), depuis work/nuit-26-11/q28.pt, seed=2 (torch.manual_seed(2), random.Random(2)), 800 pas, lot 4, lr 1e-4, terminateur, sans modifier tools/sft_natif.py.
- Fichiers créés uniquement : tools/n4_seed2.py, tools/tests/test_n4_seed2.py (6 tests passent), work/n4-seed2/{preregistrement.md,q28-seed2.pt,train.log,train_meta.json,eval_seed2.json,eval_base.json}, reports/rapport-n4-14-seed2.md, reports/resultats-n4-14-seed2.json. Aucun fichier existant modifié, aucun commit, pas de git add.
- Échecs E80 seed=2 : 7/80, tous sur le mot tenu « île » (obtenu « êle » / « ÊLE ») ; les autres règles 9/10 ou 10/10.
- Limites : deux seeds seulement (pas preuve de stabilité multi-seed complète), un seul corpus/hyperparamètres, E80=80 paires, comparaison seed=1 réutilise l'éval N4.13 existante.
- Ligne en-cours (23 mots) : N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91.25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.
- Blocage : aucun. Prochaine action : 3–5 seeds supplémentaires, même protocole pré-enregistré, moyenne/écart-type E80.

### 👤 Utilisateur

Background subagent 2f085528-fc64-48ed-9622-da9ee605dfad finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — seed=2 tient 73/80 exact sur E80 (91,25 %, POSITIF_N4_14_SEED2 ≥ 64/80) ; E160 146/160 ; seed=1 78/80 (delta -5).
2. fichiers — tools/n4_seed2.py, tools/tests/test_n4_seed2.py, work/n4-seed2/, reports/rapport-n4-14-seed2.md, reports/resultats-n4-14-seed2.json.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_seed2.py --etape tout` → 73/80 E80, 146/160 E160, 6 tests passent.
4. contrôle négatif — base q28 0/80 (E160 0/160) et fuite 0 occurrence sur 1264 paires ; 7 échecs E80 seed=2 (mot tenu « île »).
5. ce qui pourrait le rendre faux — non-déterminisme d'optimisation/CUDA, variance entre seeds non bornée par un seul second seed, petits jeux (±1 exemple = ±1,25 point).
6. limites — non testé : plus de deux seeds, autres couples lot/lr ou pas, autres corpus/jeux, généralisation zéro-shot, oubli catastrophique ; comparaison seed=1 réutilise l'éval N4.13.
7. prochaine action — répéter le protocole pré-enregistré sur 3–5 seeds supplémentaires et reporter moyenne/écart-type de l'exact E80.
8. diff d'état — N4.14 seed=2 : POSITIF_N4_14_SEED2 — E80 73/80 (91,25 %), base 0/80, fuite 0, seed=1 78/80 ; deux seeds seulement, pas preuve multi-seed complète.
9. commit — aucun.
10. blocage — aucun.

### 👤 Utilisateur

Agent a0fc05da-8094-4e4a-bbe2-3fdefbfc4d61 sent a message: 
A6.2 robustesse int4 groupé G=32 — terminé, négatif nommé honnête.

RÉSULTAT (critère pré-enregistré : qualité PPL <= 1,01×réf f32 du même run ET flux <= 931737,6 o ou ÷top2 >= 10) :
- A (autre graine --seed 7, corpus EN data/corpus_en_val.txt) : réf f32 32,2952 ; seuil 32,618152 ; int4_g32 PPL 32,4768 (+0,56 %) ; flux 727 920 o/jeton (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → PORTE_ATTEINTE. ATTENTION : métriques strictement identiques à la référence reports/a6.2-flux-int6.json (seul l'IC bootstrap change) car le CLI --seed n'influence pas la politique (W=b=0, Adam pleine passe déterministe) : la robustesse à une vraie autre graine n'est donc PAS testée.
- B (autre corpus FR data/corpus_fr_val.txt, seed défaut 20261218) : préalable validé (231 694 o, 3 tranches tiennent, UTF-8, fuite 0) ; réf f32 3,9254 ; seuil 3,964654 ; int4_g32 PPL 3,9899 (+1,64 %, ΔNLL +0,01631 IC95 [-0,00007 ; +0,03414]) → qualité NON ; flux 727 920 (÷12,8) → flux OUI → négatif nommé B:PORTE_NON_ATTEINTE_QUALITE.
- Contrôle int2 : PPL 35,4535 (A, +9,78 %) et 5,5495 (B, +41,37 %), > seuil du run dans les deux cas → chute confirmée. Poids aléatoires : 62,6681 (A) / 26,0807 (B).
- Incohérence CLI découverte en B : le CLI utilise SEUIL_PPL=32,618152 en dur, donc déclare à tort qualité/porte vraies et int2 non concluant en FR ; son contrôle reference_f32 vaut false (calibré EN). L'orchestrateur recalcule sur la réf f32 du run et nomme : B:PORTE_NON_ATTEINTE_QUALITE, B:INCOHERENCE_SEUIL_QUALITE_CLI, B:INCOHERENCE_PORTE_CLI, B:INCOHERENCE_CONTROLE_INT2_CLI.
- Global : porte_tient_sur_les_deux = false ; 1/2 (A seule).

COMMANDES :
- A : ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_A_seed7_en.json --seed 7 --corpus data/corpus_en_val.txt (15,599 s)
- B : ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json --corpus data/corpus_fr_val.txt (15,484 s)
- Agrégat : ~/gpu-env/bin/python tools/a62_int4_robustesse.py --json reports/a6.2-int4-robustesse.json --work-dir work/a6.2-int4-robustesse (A PORTE_ATTEINTE, B PORTE_NON_ATTEINTE_QUALITE, GLOBAL 1/2)
- Test léger : ~/gpu-env/bin/python work/a6.2-int4-robustesse/test_leger.py → TEST_LEGER_OK

FICHIERS CRÉÉS (aucun autre, aucun existant modifié, CLI intact mtime 11:47 taille 49392, pas de commit/git add) :
- tools/a62_int4_robustesse.py (orchestrateur mince, préalable corpus, appels CLI, recalcul relatif au run, JSON strict)
- reports/rapport-a6.2-int4-robustesse.md (pré-enregistrement conservé + fiche verdict + résultats + limites)
- reports/a6.2-int4-robustesse.json (strict sans NaN/Inf, validé)
- work/a6.2-int4-robustesse/{mesure_A_seed7_en.json,mesure_B_seed20261218_fr.json,test_leger.py}

LIMITES : petit modèle 11,8 M (pas 30B), PTQ sans calibration, 1 024 jetons test/config, un seul autre corpus FR court/très prévisible (PPL réf 3,9254), graine A inopérante, flux = compte d'octets non matériel. Blocage : aucun.

### 🤖 Assistant

⏵ Vérification de la fin de la campagne OCR brute

- **bash** `{"command": "date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -5 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut|tesseract' | grep -v … [128 caractères tronqués]`

  ```
ven 18 déc 2026 11:59:08 EST
73
---
1931771       08:12  0.0 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781       08:12  0.1 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1936022       02:23  0.1 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id c7fbabc5cdef3ccc --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-tmp/ocr-brut-campagne-kwy6m90y/worker-01 --pages-max 40
1936401       01:51  0.1 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id f0ad6f4befae6c0c --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data
… [401 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Validation du test N4.14 (second seed)

- **bash** `{"command": "timeout 60 python3 -m pytest tools/tests/test_n4_seed2.py -q 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"; timeout 60 ~/gpu-env/bin/python work/a6.2-int4-robustesse/test_leger.py 2>&1 | tail -4; echo \"EXIT:${PIPESTATUS[0]}\"", "description": "Run N4.14 and A6.2 robustness tests", "wo … [58 caractères tronqués]`

  ```
......                                                                   [100%]
6 passed in 1.71s
EXIT:0
TEST_LEGER_OK
EXIT:0
  ```

### 👤 Utilisateur

Background subagent a0fc05da-8094-4e4a-bbe2-3fdefbfc4d61 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — A (`--seed 7`, EN) : int4_g32 PPL 32,4768 (réf f32 32,2952, seuil 32,618152), flux 727 920 o/jeton (÷12,8 vs top-2, ÷51,2 vs dense) → porte atteinte ; B (FR) : PPL 3,9899 > seuil 3,964654 (1,01×réf 3,9254), flux 727 920 (÷12,8) → négatif nommé `PORTE_NON_ATTEINTE_QUALITE` ; 1/2, porte non tenue sur les deux.
2. fichiers — `tools/a62_int4_robustesse.py`, `reports/rapport-a6.2-int4-robustesse.md`, `reports/a6.2-int4-robustesse.json`, `work/a6.2-int4-robustesse/{mesure_A_seed7_en.json,mesure_B_seed20261218_fr.json,test_leger.py}` ; aucun existant modifié.
3. mesure — `~/gpu-env/bin/python tools/a62_int4_robustesse.py --json reports/a6.2-int4-robustesse.json --work-dir work/a6.2-int4-robustesse` (appelle le CLI pour A et B) → A `PORTE_ATTEINTE`, B `PORTE_NON_ATTEINTE_QUALITE`, `porte_tient_sur_les_deux=false`, JSON strict sans NaN/Inf ; `test_leger.py` → `TEST_LEGER_OK`.
4. contrôle négatif — int2_g32 PPL 35,4535 (A, +9,78 %) et 5,5495 (B, +41,37 %), > seuil du run → chute confirmée dans les deux ; en B le CLI déclare à tort qualité/porte vraies et int2 non concluant (seuil 32,618152 en dur) → incohérences nommées `INCOHERENCE_SEUIL_QUALITE_CLI`, `INCOHERENCE_PORTE_CLI`, `INCOHERENCE_CONTROLE_INT2_CLI`.
5. ce qui pourrait le rendre faux — marge A faible (0,43 % avant seuil) ; échec B fragile (ΔNLL +0,01631, IC95 [−0,00007 ; +0,03414] inclut 0) ; `--seed` n'a pas modifié la politique (init zéro + Adam déterministe, métriques A identiques à la référence) donc vraie variabilité de graine non testée ; un seul corpus FR court/très prévisible (PPL réf 3,9254) ; PTQ sans calibration ; flux = compte d'octets non matériel.
6. limites — petit modèle 11,8 M, PTQ naïf, pas de 30B, 1 024 jetons de test par configuration, pas de latence, un seul autre corpus, graine A inopérante.
7. prochaine action — tester une graine réellement stochastique (init aléatoire) et des corpus plus variés, corriger le seuil relatif au run dans un futur outil, calibration/QAT, puis transposer au 30B.
8. diff d'état — A6.2 robustesse int4 G=32 : A (seed 7, EN) porte atteinte (PPL 32,4768 ; flux 727 920 o) ; B (FR) négatif nommé PORTE_NON_ATTEINTE_QUALITE (PPL 3,9899 > 3,964654 = 1,01×réf 3,9254 ; flux ÷12,8) ; int2 chute confirmée ; 1/2.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Suivi des derniers documents de la campagne OCR brute

- **bash** `{"command": "sleep 15; date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; tail -6 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut --id' | grep -v grep | head -6", "description": "Check remaining OCR campaign docs", "workdir … [53 caractères tronqués]`

  ```
ven 18 déc 2026 11:59:37 EST
73
---
  ```

### 🤖 Assistant

⏵ Vérification de l'état du processus de campagne OCR

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut|tesseract|pdftoppm' | grep -v grep | head -15; echo '---'; tail -20 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; echo '---'; date", "description": "Inspect OCR campaign process and log", "workdir": "/home/stephane/Data13TB/stephane/ … [16 caractères tronqués]`

  ```
1931771       08:44  0.0 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781       08:44  0.1 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1936022       02:56  0.1 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id c7fbabc5cdef3ccc --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-tmp/ocr-brut-campagne-kwy6m90y/worker-01 --pages-max 40
1936401       02:24  0.1 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id f0ad6f4befae6c0c --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/oc
… [402 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Allègement d'une ligne de reports/README avant les dernières entrées

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-a83e-lot.md`]'):\n        lines[i]='| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — lot aligné jeton : 61, … [469 caractères tronqués]`

  ```
2756 reports/README.md
  ```

### 🤖 Assistant

⏵ Ajout des entrées robustesse A6.2 et N4.14 à reports/README.md

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text()\nold=\"A6.2 quant [`rapport-a6.2-flux-quant.md`](rapport-a6.2-flux-quant.md) (int8 ÷8 top-2) · [`rapport-a6.2-flux-int6.md`](rapport-a6.2-flux-int6.md) (int4 groupé ÷12,8 top-2 : porte ÷10 atteinte) ; … [844 caractères tronqués]`

  ```
2768 reports/README.md
  ```

### 🤖 Assistant

⏵ Vérification de la fin de la campagne OCR brute

- **bash** `{"command": "date; ls work/n6-7-ocr-brut-campagne/*.txt 2>/dev/null | wc -l; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; tail -10 work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut --id' | grep -v grep | head -5" … [111 caractères tronqués]`

  ```
ven 18 déc 2026 11:59:55 EST
73
  ```

### 🤖 Assistant

⏵ Inspection du manifeste de campagne OCR (73 textes)

- **bash** `{"command": "date; ls -l work/n6-7-ocr-brut-campagne/manifeste.json work/n6-7-ocr-brut-campagne/campagne.log 2>/dev/null; python3 - <<'PY'\nimport json,pathlib\np=pathlib.Path('work/n6-7-ocr-brut-campagne/manifeste.json')\nif p.exists():\n d=json.load(open(p))\n print(d.keys())\n for k in ['resume', … [277 caractères tronqués]`

  ```
ven 18 déc 2026 12:00:00 EST
-rw-r--r--. 1 stephane stephane     0 18 déc 11:50 work/n6-7-ocr-brut-campagne/campagne.log
-rw-r--r--. 1 stephane stephane 61270 18 déc 11:58 work/n6-7-ocr-brut-campagne/manifeste.json
dict_keys(['outil', 'version', 'date', 'statut', 'entree', 'index_ocr', 'sortie', 'pages_max', 'workers_demandes', 'workers_effectifs', 'selection', 'documents', 'refus', 'workers', 'chiffre', 'duree_totale_s', 'controle_negatif', 'stabilite'])
refus [{'id': '4167db004ad76d13', 'source': '/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', 'relpath': 'collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf', 'source_collection': 'Biblio', 'langue': 'fra', 'pages_declarees': 40, 'worker': 7, 'ok': False, 'statut': 'refus', 'code': 'OCR_VIDE', 'message': '53 caractère(s) OCR (< 50) : /home/stephane/Data13TB/stephane/GitHub/Bibli
1931771       09:04  0.0 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; 
… [1024 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du résumé du manifeste OCR campagne

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'))\nprint('selection', {k:v for k,v in d.get('selection',{}).items() if k!='ids'})\nprint('chiffre',d.get('chiffre'))\nprint('duree',d.get('duree_totale_s'))\npri … [359 caractères tronqués]`

  ```
statut en_cours
selection {'critere': "langue == 'fra', uniques par hash de ocr-index.jsonl, représentant = plus petit id, tri croissant par id", 'entree': '/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl', 'index_ocr': '/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl', 'n_documents_fra': 186, 'n_hash_uniques': 76, 'n_selectionnes': 76, 'n_attendu': 76, 'conforme_attendu': True, 'pages_declarees_total': 1270}
chiffre {'documents_selection': 76, 'documents_traites': 74, 'documents_ok': 73, 'refus': 1, 'taux_succes': 0.9605, 'pages': 1150, 'caracteres': 2098584, 'octets': 2179377, 'duree_totale_s': 452.652, 'somme_durees_documents_s': 3309.698, 'duree_moyenne_document_wall_s': 44.726, 'duree_worker_min_s': 414.421, 'duree_worker_max_s': 452.65, 'debit_pages_par_s': 2.541}
duree 452.652
refus 1
docs 74
stabilite None
    PID     ELAPSED %CPU CMD
1937688       00:09  100 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-018.png - -l fra+eng
    PID     ELAPSED %CPU CMD
1937748       00:00  101 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/us
… [64 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la fin des deux derniers documents OCR

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}).get('documents_ok'),'traités',d.get( … [279 caractères tronqués]`

  ```
ven 18 déc 2026 12:00:30 EST
statut en_cours ok 74 traités 75 refus 1
  ```

### 🤖 Assistant

⏵ Vérification finale de la campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'chiffre',d.get('chiffre' … [264 caractères tronqués]`

  ```
ven 18 déc 2026 12:00:49 EST
statut en_cours chiffre {'documents_selection': 76, 'documents_traites': 75, 'documents_ok': 74, 'refus': 1, 'taux_succes': 0.9737, 'pages': 1190, 'caracteres': 2224620, 'octets': 2310074, 'duree_totale_s': 570.437, 'somme_durees_documents_s': 3500.443, 'duree_moyenne_document_wall_s': 46.673, 'duree_worker_min_s': 414.421, 'duree_worker_max_s': 570.434, 'debit_pages_par_s': 2.086}
refus [('4167db004ad76d13', 'OCR_VIDE')]
1931771       09:52 bash -c cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/n6-7-ocr-brut-campagne && python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3 > work/n6-7-ocr-brut-campagne/campagne.log 2>&1; echo "EXIT=$?" >> work/n6-7-ocr-brut-campagne/campagne.log
1931781       09:52 python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3
1936022       04:04 /usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ocr_brut.py --id c7fbabc5cdef3ccc --entree /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/termes-ocr.jsonl --index-ocr /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/dossier-vivant/ocr-index.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-
… [55 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du dernier document de la campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}). … [290 caractères tronqués]`

  ```
ven 18 déc 2026 12:01:10 EST
statut en_cours ok 74 traités 75 refus 1
    PID     ELAPSED %CPU CMD
1938152       00:04  100 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-024.png - -l fra+eng
  ```

### 🤖 Assistant

⏵ Attente courte de la fin de page OCR (dernier document)

- **bash** `{"command": "sleep 25; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}). … [231 caractères tronqués]`

  ```
ven 18 déc 2026 12:01:39 EST
statut en_cours ok 74 traités 75 refus 1
  ```

### 🤖 Assistant

⏵ Vérification de l'achèvement de la campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}). … [301 caractères tronqués]`

  ```
ven 18 déc 2026 12:01:58 EST
statut en_cours ok 74 traités 75 refus 1
    PID     ELAPSED %CPU CMD
1938421       00:06  100 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-028.png - -l fra+eng
  ```

### 🤖 Assistant

⏵ Attente des dernières pages OCR

- **bash** `{"command": "sleep 25; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}). … [238 caractères tronqués]`

  ```
ven 18 déc 2026 12:02:27 EST
statut en_cours ok 74 traités 75 refus 1
  ```

### 🤖 Assistant

⏵ Attente de la fin du dernier worker OCR (page ~28/40)

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; ps --ppid 1936022 -o pid,etime,pcpu,cmd 2>/dev/null | head -4; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.js … [260 caractères tronqués]`

  ```
ven 18 déc 2026 12:03:05 EST
    PID     ELAPSED %CPU CMD
1938723       00:08  100 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-034.png - -l fra+eng
statut en_cours ok 74 traités 75
  ```

### 🤖 Assistant

⏵ Attente des dernières pages OCR (34/40)

- **bash** `{"command": "sleep 35; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; ps --ppid 1936022 -o pid,etime,pcpu,cmd 2>/dev/null | head -3; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.js … [257 caractères tronqués]`

  ```
ven 18 déc 2026 12:03:48 EST
    PID     ELAPSED %CPU CMD
1939004       00:07  100 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr/root/usr/bin/tesseract /tmp/ocr-brut-053kzuz7/page-038.png - -l fra+eng
statut en_cours ok 74 traités 75
  ```

### 🤖 Assistant

⏵ Attente de la fin du worker OCR (page 38/40) et du rejeu

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'),'ok',d.get('chiffre',{}). … [270 caractères tronqués]`

  ```
ven 18 déc 2026 12:04:25 EST
statut termine_avec_refus ok 75 traités 76
  ```

### 🤖 Assistant

⏵ Lecture du verdict de la campagne OCR brute (76 contenus)

- **bash** `{"command": "sleep 10; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; sed -n '1,22p' reports/rapport-n6-7-ocr-brut-campagne.md 2>/dev/null", "description": "Wait and read OCR campaign report verdict", "workdir": "/home/ste … [40 caractères tronqués]`

  ```
ven 18 déc 2026 12:04:39 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente de la rédaction du rapport de campagne OCR

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; ls -lt work/n6-7-ocr-brut-campagne | head -8", "description": "Wait and check campaign report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtri … [5 caractères tronqués]`

  ```
ven 18 déc 2026 12:04:58 EST
total 2936
-rw-r--r--. 1 stephane stephane  11872 18 déc 12:04 campagne.log
-rw-r--r--. 1 stephane stephane  64435 18 déc 12:04 manifeste.json
-rw-r--r--. 1 stephane stephane 443241 18 déc 12:04 c7fbabc5cdef3ccc.txt
-rw-r--r--. 1 stephane stephane 130697 18 déc 12:00 f0ad6f4befae6c0c.txt
-rw-r--r--. 1 stephane stephane  91194 18 déc 11:58 b2084b26efdcf02d.txt
-rw-r--r--. 1 stephane stephane  83643 18 déc 11:58 b21e396430a652df.txt
-rw-r--r--. 1 stephane stephane  98878 18 déc 11:58 9e140ab91c994010.txt
  ```

### 🤖 Assistant

⏵ Résumé final du manifeste OCR campagne pour préparer l'intégration

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/n6-7-ocr-brut-campagne/manifeste.json'))\nprint('statut',d.get('statut'))\nprint('chiffre',d.get('chiffre'))\nprint('refus',[(r.get('id'),r.get('code'),r.get('message','')[:60]) for r in d.get('refus',[])])\nprint('stabilite', {k:v f … [344 caractères tronqués]`

  ```
statut termine_avec_refus
chiffre {'documents_selection': 76, 'documents_traites': 76, 'documents_ok': 75, 'refus': 1, 'taux_succes': 0.9868, 'pages': 1230, 'caracteres': 2650025, 'octets': 2753315, 'duree_totale_s': 799.343, 'somme_durees_documents_s': 3949.981, 'duree_moyenne_document_wall_s': 51.973, 'duree_worker_min_s': 414.421, 'duree_worker_max_s': 797.695, 'debit_pages_par_s': 1.539}
refus [('4167db004ad76d13', 'OCR_VIDE', '53 caractère(s) OCR (< 50) : /home/stephane/Data13TB/stephan')]
stabilite {'ids': ['00ef43742237f5ce', '059f5a65f460e372', '121a73e298ec947a']}
controle_negatif {'id_absent': {'id': 'absent-neg-0000000000', 'code': 'DOCUMENT_INTROUVABLE', 'rc': 1, 'ok_sortie': False, 'txt_crees': 0, 'conforme': True}, 'pdf_absent': {'id': 'pdfabsent-neg-000000', 'code': 'PDF_
  ```

### 🤖 Assistant

⏵ Attente du rapport OCR campagne et notification

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-n6-7-ocr-brut-campagne.md reports/n6-7-ocr-brut-campagne.json 2>/dev/null; ls -l tools/tests/test_ocr_brut_campagne.py 2>/dev/null", "description": "Wait for campaign report/test files", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
ven 18 déc 2026 12:05:21 EST
-rw-r--r--. 1 stephane stephane 65825 2026-12-18 12:04 reports/n6-7-ocr-brut-campagne.json
-rw-------. 1 stephane stephane  6006 2026-12-18 12:05 reports/rapport-n6-7-ocr-brut-campagne.md
-rw-------. 1 stephane stephane 9454 18 déc 11:51 tools/tests/test_ocr_brut_campagne.py
  ```

### 🤖 Assistant

⏵ Lecture du verdict campagne OCR brute

- **bash** `{"command": "sed -n '1,22p' reports/rapport-n6-7-ocr-brut-campagne.md", "description": "Read OCR campaign verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE`

> **Statut** : ✅ **campagne lancée et mesurée le 2026-12-18** — les **76/76** contenus uniques tentés en 13 min 19 s ; **75 succès, 1 refus nommé** (`OCR_VIDE`, id `4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 pages déclarées) ; **75 `.txt` stockés** dans `work/n6-7-ocr-brut-campagne/`, aucun `.txt` fantôme ; aucun contenu laissé non tenté par manque de temps.
> **Chiffre** : **75/76 succès** (98,68 %), **1 refus** `OCR_VIDE`, **1 230 pages**, **2 650 025 caractères**, **2 753 315 octets**, **799,343 s** de temps mural ; somme des durées documents **3 949,981 s** ; durée par worker (0→7) : 452,655 ; 797,695 ; 414,421 ; 431,306 ; 414,927 ; 570,435 ; 427,406 ; 441,502 s ; rejeu **3/3 identiques** (1,643 s).
> **Mesure** : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` ; `rejeu: 3/3 identiques duree_totale_s=1.643` ; vérification indépendante des 75 `.txt` (sha256/octets/caractères/pages recalculés) : **0 écart**, 75 fichiers = 75 entrées ok, aucun extra.
> **Dispositif
… [3324 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de la campagne OCR brute (75/76, 1 refus) dans l'état et les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"**texte brut** : échantillon 3 … [2091 caractères tronqués]`

  ```
en-cours · 1759 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2772 reports/README.md
  ```

### 🤖 Assistant

⏵ Régénération de l'index des fiches et calcul des compteurs finaux

- **bash** `{"command": "python3 tools/index_reports.py 2>&1 | tail -5; echo '---'; python3 tools/revue_documentation.py 2>&1 | tail -12; echo '---'; python3 tools/taille_documents.py 2>&1 | tail -6", "description": "Regenerate reports index and compute counts", "workdir": "/home/stephane/Data13TB/stephane/GitH … [12 caractères tronqués]`

  ```
1154 fiches → reports/INDEX.md
---
  revue de documentation · 1157 fiche(s) · 1635 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1143 fichiers, le disque en a 1157
     · compteurs : en-cours.md dit 1620 JSON, le disque en a 1635
---
  T0 max : 3884 mots (budget 4 000)

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 👤 Utilisateur

Agent aed44b73-d356-401f-9360-1e682d58433f sent a message: 
Résultat N6.7 campagne OCR brut (76 contenus fra uniques) — terminé, partiel honnête 75/76 + 1 refus nommé.

Fichiers créés (aucun fichier existant modifié, aucun commit/git add) :
- tools/ocr_brut_campagne.py (sélection identique à ocr_brut.py via import ; 8 workers CPU max ; sous-processus ocr_brut.py --id ; copie .txt seulement après rc=0 + OK + sha256/octets/caractères recalculés ; manifeste incrémental ; contrôle négatif intégré ; rejeu)
- tools/tests/test_ocr_brut_campagne.py (6 tests, 0.44 s, OK, sans OCR complet)
- reports/rapport-n6-7-ocr-brut-campagne.md (fiche 10 premières lignes conformes)
- reports/n6-7-ocr-brut-campagne.json (JSON strict validé)
- work/n6-7-ocr-brut-campagne/ (75 .txt + manifeste.json + campagne.log)
Intacts vérifiés par sha256 avant/après : tools/ocr_brut.py et work/n6-7-ocr-brut/ (échantillon 3 docs).

Chiffre : 76/76 contenus tentés, 75 succès, 1 refus nommé OCR_VIDE (id 4167db004ad76d13, 001.0 f1556658616.pdf, 40 pages déclarées, 53 caractères bruts < 50 après strip) ; 75 fichiers .txt, 1 230 pages, 2 650 025 caractères, 2 753 315 octets ; durée totale murale 799,343 s (13 min 19 s) ; somme durées documents 3 949,981 s ; durées workers 0→7 : 452,655 / 797,695 / 414,421 / 431,306 / 414,927 / 570,435 / 427,406 / 441,502 s ; rejeu 3/3 identiques (ids 00ef43742237f5ce, 059f5a65f460e372, 121a73e298ec947a ; 1,643 s).

Mesure : `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` ; rejeu `3/3 identiques duree_totale_s=1.643` ; vérification indépendante des 75 .txt (sha256/octets/caractères/pages) : 0 écart, 0 fichier manquant/extra, aucun .txt pour le refus.

Contrôle négatif : id absent absent-neg-0000000000 → DOCUMENT_INTROUVABLE, rc=1, 0 .txt ; PDF inexistant pdfabsent-neg-000000 → PDF_ABSENT, rc=1, 0 .txt (ok=true dans manifeste) ; test sha256 incohérent → INCOHERENCE_SORTIE, aucun .txt final.

Ce qui pourrait rendre faux : texte OCR d'origine non stocké (pas de comparaison bit à bit) ; rejeu limité à 3 documents courts ; 1/76 sans .txt (refus OCR_VIDE) ; --pages-max 40 plafonne ; durées/horodatages non déterministes, CPU partagé ; tests unitaires avec runner factice (OCR réel non testé unitairement, contrôle négatif réel seul).

Aucun id non tenté par manque de temps ; aucun blocage. Prochaine action : statuer sur 4167db004ad76d13 (refus documenté ou prétraitement).

### 🤖 Assistant

⏵ Mise à jour finale des compteurs et de l'état avant commit

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text(); o=t\nt=re.sub(r'\\*\\*Mis à jour : 2026-12-18, [^*]+\\*\\*', '**Mis à jour : 2026-12-18, 12 h 05 HNE (**A6.2** porte ÷10 atteinte EN par int4 G=32, FR échoue ; **N4.13** 78/80 et **N4.14** … [1760 caractères tronqués]`

  ```
en-cours · 1811 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1157 fiche(s) · 1635 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
---
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 👤 Utilisateur

Background subagent aed44b73-d356-401f-9360-1e682d58433f finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 76/76 contenus `fra` uniques tentés, **75/76 stockés** (75 `.txt`, 1 230 pages, 2 650 025 caractères, 2 753 315 octets), **1 refus nommé `OCR_VIDE`** (`4167db004ad76d13`, `001.0 f1556658616.pdf`, 40 p. déclarées), 0 non tenté, aucun `.txt` fantôme.
2. fichiers — `tools/ocr_brut_campagne.py`, `tools/tests/test_ocr_brut_campagne.py`, `reports/rapport-n6-7-ocr-brut-campagne.md`, `reports/n6-7-ocr-brut-campagne.json`, `work/n6-7-ocr-brut-campagne/` (75 `.txt` + `manifeste.json` + `campagne.log`) ; `tools/ocr_brut.py` et `work/n6-7-ocr-brut/` intacts (sha256 identiques avant/après).
3. mesure — `python3 tools/ocr_brut_campagne.py --workers 8 --rejeu 3` → `termine_avec_refus: 75 ok, 1 refus / 76 ; pages=1230 caracteres=2650025 octets=2753315 duree_totale_s=799.343` (13 min 19 s) ; durées workers 0→7 : 452,655 / 797,695 / 414,421 / 431,306 / 414,927 / 570,435 / 427,406 / 441,502 s ; rejeu `3/3 identiques` (1,643 s) ; vérification indépendante des 75 sha256/octets/caractères/pages : 0 écart ; tests 6/6 OK (0,44 s).
4. contrôle négatif — id absent `absent-neg-0000000000` → `DOCUMENT_INTROUVABLE`, rc 1, **0 `.txt`** ; PDF inexistant `pdfabsent-neg-000000` → `PDF_ABSENT`, rc 1, **0 `.txt`** ; test sha256 incohérent → `INCOHERENCE_SORTIE`, aucun `.txt` final.
5. ce qui pourrait le rendre faux — texte OCR d'origine non stocké (pas de comparaison bit à bit) ; rejeu limité à 3 documents courts ; le refus `OCR_VIDE` laisse 1 contenu sur 76 sans `.txt` ; `--pages-max 40` plafonne ; durées/horodatages non déterministes et CPU partagé.
6. limites — non testé : comparaison au texte OCR d'origine, ré-essai du refus avec prétraitement, rejeu des 75 documents, OCR réel dans les tests unitaires (runner factice + contrôle négatif réel seulement).
7. prochaine action — statuer sur `4167db004ad76d13` (`001.0 f1556658616.pdf`, 40 p., OCR quasi vide) : refus documenté ou prétraitement dédié, puis clore N6.7.
8. diff d'état — Campagne OCR brut N6.7 : 76 contenus `fra` uniques tentés en parallèle (8 workers CPU), 75 `.txt` stockés (1 230 pages, 2 650 025 caractères), 1 refus nommé `OCR_VIDE` (`4167db004ad76d13`), rejeu 3/3 identique ; manifeste et JSON dans `work/n6-7-ocr-brut-campagne/` et `reports/`.
9. commit — aucun.
10. blocage — aucun (1 refus nommé `OCR_VIDE` documenté, campagne terminée sans id non tenté).

### 🤖 Assistant

⏵ Validation groupée de tous les nouveaux tests et portes avant commit

- **bash** `{"command": "set +e\nfor t in \"python3 tools/tests/test_consignes_couverture.py\" \"python3 tools/tests/test_n1_decodage_roles.py\" \"python3 tools/tests/test_adaptateur_v14_mots.py\" \"python3 tools/tests/test_calibration_v14.py\" \"python3 tools/tests/test_ocr_brut.py\" \"python3 tools/tests/test … [782 caractères tronqués]`

  ```
=== python3 tools/tests/test_consignes_couverture.py
8 tests OK
rc=0
=== python3 tools/tests/test_n1_decodage_roles.py
décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, masque/octets/JSON strict OK
rc=0
=== python3 tools/tests/test_adaptateur_v14_mots.py

OK
[V14Projector] Loaded 7542 EN words, 57 MWEs
rc=0
=== python3 tools/tests/test_calibration_v14.py
OK
jetons=6 contenu=4 connus=4 couverture=1.0000 inconnu=0.0000 inconnu_declare=False confiance=0.2174 statut_l3=11v/3i/0f
degres: ∃=0.3519, ∆=0.0339, ∼=0.0692, ↗=0.0024, ⊙=0.1323, ⧖=0.0841, ◇=0.0499, №=0.0351, ⊕=0.0653, ⊗=0.0939, λ=0.0249, ⊞=0.0526, ≍=0.0000, ≡=0.0045
rc=0
=== python3 tools/tests/test_ocr_brut.py
Ran 8 tests in 2.870s

OK
rc=0
=== python3 tools/tests/test_ocr_brut_campagne.py
Ran 6 tests in 0.423s

OK
rc=0
=== python3 -m pytest tools/tests/test_n4_robustesse.py -q
.........                                                                [100%]
9 passed in 0.14s
rc=0
=== python3 -m pytest tools/tests/test_n4_diacritiques.py -q
.......                                                                  [100%]
7 passed in 3.28s
rc=0
=== python3 -m pytest tools/tests/test_n4_seed2.py -q
......     
… [646 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Passage des portes documentaires et structurelles finales

- **bash** `{"command": "python3 tools/index_reports.py 2>&1 | tail -2; bash tools/porte-tableaux.sh 2>&1 | tail -4; echo \"tableaux:${PIPESTATUS[0]}\"; python3 tools/verifie_journal.py | tail -3; echo \"journal:${PIPESTATUS[0]}\"; python3 tools/verifier_schemas.py 2>&1 | tail -3; echo \"schemas:${PIPESTATUS[0] … [517 caractères tronqués]`

  ```
1154 fiches → reports/INDEX.md
  ✅ 2452 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6738 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
tableaux:0
  journal · 76 jour(s) · 447 session(s) · 4692 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
journal:0
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
schemas:0
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  ✅ plans cohérents
sessions:0
  revue de documentation · 1157 fiche(s) · 1635 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue:0
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, ja
… [3157 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la liste complète des fichiers à committer

- **bash** `{"command": "git status --short | grep '^??' | sed -n '1,200p'; echo '---counts---'; git status --short | grep '^??' | wc -l; git status --short | grep -v '^??' | wc -l", "description": "List all untracked files before staging", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
?? journal/sessions/0eeb6148-b5c7-4dcb-b086-9a823a153109/
?? journal/sessions/21c78ae0-fc27-47ac-90e8-72987dbdc92f/
?? journal/sessions/29c6617f-51ff-48d6-88d5-bd48e15cad17/
?? journal/sessions/412fbc00-0c63-45a4-80a8-224bc199174a/
?? reports/a6.2-flux-int6.json
?? reports/a6.2-flux-quant.json
?? reports/a6.2-int4-robustesse.json
?? reports/adaptateur-v14-mots.json
?? reports/calibration-v14.json
?? reports/chef-v14-checkpoint.json
?? reports/chef-v14-mlp-torch.meta.json
?? reports/chef-v14-mlp-torch.npz
?? reports/n1-decodage-roles.json
?? reports/n6-7-ocr-brut-campagne.json
?? reports/n6-7-ocr-brut.json
?? reports/proxy-v14-chef.json
?? reports/rapport-a6.2-flux-int6.md
?? reports/rapport-a6.2-flux-quant.md
?? reports/rapport-a6.2-int4-robustesse.md
?? reports/rapport-adaptateur-v14-mots.md
?? reports/rapport-calibration-v14.md
?? reports/rapport-chef-v14-checkpoint.md
?? reports/rapport-n1-decodage-roles.md
?? reports/rapport-n4-11-couverture-regles.md
?? reports/rapport-n4-12-robustesse.md
?? reports/rapport-n4-13-diacritiques.md
?? reports/rapport-n4-14-seed2.md
?? reports/rapport-n6-7-ocr-brut-campagne.md
?? reports/rapport-n6-7-ocr-brut.md
?? reports/rapport-proxy-v14-chef.m
… [1084 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit des résultats de la journée (N4, A6.2, N1, v14, OCR, audit docs)

- **bash** `{"command": "git add docs reports tools && python3 tools/verifie_etat_a_jour.py --index && git commit -m \"Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON\" | tail -8; ec … [171 caractères tronqués]`

  ```
✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-2731]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit (hook journal arc)

- **job_output** `{"job_id": "bash-2731", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit (archivage des journaux)

- **job_output** `{"job_id": "bash-2731", "wait": true, "timeout_ms": 180000}`

  ```
create mode 100644 tools/tests/test_consignes_couverture.py
 create mode 100644 tools/tests/test_n1_decodage_roles.py
 create mode 100644 tools/tests/test_n4_diacritiques.py
 create mode 100644 tools/tests/test_n4_robustesse.py
 create mode 100644 tools/tests/test_n4_seed2.py
 create mode 100644 tools/tests/test_ocr_brut.py
 create mode 100644 tools/tests/test_ocr_brut_campagne.py
 create mode 100644 tools/tests/test_proxy_v14.py
COMMIT_RC:0
418eeb944 Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
[status: completed, exit code: 0]
  ```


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
… [3959 caractères tronqués]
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
… [3959 caractères tronqués]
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
… [3959 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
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
… [3959 caractères tronqués]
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
… [3959 caractères tronqués]
  ```


  ```
reports/INDEX.md:151:| [rapport-cablage-v2.md](rapport-cablage-v2.md) | Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés |
reports/INDEX.md:1001:| [rapport-rig-acces-jtag.md](rapport-rig-acces-jtag.md) | Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2 |
reports/INDEX.md:1109:| [rapport-usb-4-liens.md](rapport-usb-4-liens.md) | Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down |
reports/rapport-nic-40g-hauru.md:21:  (`ssh rig`, clé dédiée ; **4/4** cartes en JTAG — [fiche d'accès](rapport-rig-acces-jtag.md)) ; les deux AOC sont branchés entre la NIC et les extrémités
reports/rapport-rig-acces-jtag.md:1:# Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2
reports/rapport-cablage-v2.md:1:# Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés
reports/rapport-usb-4-liens.md:1:# Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down
journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:39838:⏵ **3 FT232H sur 4 sont maintenant vus** (ports 2-1.3.1/3/4, ttyUSB0/1/2) ; le 4ᵉ manque, et tous ont `SerialNu
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


  ```
work/n3/v2-1go.txt:141321:Ainsi, dans la catégorie des langues a posteriori, l'interlingua représente un cas extrême de naturalisme, comme la lingua franca nova (lfn, elefen) ; le novial, l'occidental ou l'ido présentant cette tendance à des degrés moindres.
work/n3/v2-1go.txt:145945:Au contraire, on appelle langue construite, parfois improprement langue artificielle, une langue qui résulte d'une création normative consciente d'un ou de plusieurs individus. C'est notamment le cas de l'espéranto, seule langue construite comptant un nombre significatif de locuteurs, parlée dans plus de 120 pays du monde. Parmi les autres langues construites qui ont au mieux cent fois moins de locuteurs et qui ont dépassé le stade du simple projet on peut citer son dérivé ido, le volapük qu’elle a supplanté, l'interlingua, et plus récemment le lojban, le pandunia, le toki pona, ou des projets de langues imaginaires utilisées dans les œuvres de fiction : klingon (Star Trek), na'vi (Avatar), elfiques (Seigneur des Anneaux)
work/n3/v2-1go.txt:146002:pour faciliter la communication internationale (espéranto, interlingua, pandunia…).
work/n3/v2-1go.txt:156965:interlingua : construite par l’'
work/n3/v2-1go
… [3959 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3956 caractères tronqués]
  ```


  ```
--- L51 ---
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/jeton** (11,4× le fichier) **en RAM** — le disque ne voit que le chargement ([A6.2](../../reports/rapport-flux-a6.2.md)) ; le **chronomètre par couche** (23/24 à ±2 %, MLP **84,6 %** ; MoE : **le cache d'abord**, puis le routage à 32 jetons, r 0,84), le **compteur d'octets** (1,097 Go/jeton, 0,773 au lot 4) la **coupe** (12+12 à +0,4 %), la **trace v3** (2,12 % pour +0,12 %) et le **lot 32** (×1,64 de temps, ÷4,4 de flux, −0,03 % de PPL) ([chrono](../../reports/rapport-chrono-couches.md) · [experts](../../reports/rapport-compteur-experts.md) · [coupe](../../rep
… [3957 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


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
… [3957 caractères tronqués]
  ```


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
… [3958 caractères tronqués]
  ```


  ```
# I09 — Ports natifs multi-surfaces et A/B classique contre neuronal

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : I · **Dépend de** : I07, I08, N1
> **Ligne de roadmap** : I3.1 · **Résultats** : [`rapport-i09-natifs-multisurfaces.md`](../../../reports/rapport-i09-natifs-multisurfaces.md) — ports N1/N2/N3 et A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12, refus 4/4 ; **A2** [`rapport-i09b-drvm.md`](../../../reports/rapport-i09b-drvm.md) — DRVM réel (19 blocs, 126 tenseurs) en extraction top-5 logits : classique 1,0 vs DRVM 0,3333/0,5/0,5, négatif écrit, φ 2/2 ; tête hors DRVM, `torch` absent ; **A18** trois modèles DRVM comparés (n2h/n2k/n2j) : aucun ne bat le classique (N1 0,3333/0,1667/0,3333 ; N2 0,5/1,0/0,5 ; N3 0,5/0,5/1,0) ; **A301b** [`rapport-i09-drave-n0.md`](../../../reports/rapport-i09-drave-n0.md) : `drave-n0` MLP numpy entraîné (split disjoint 8/2/2), A/B N1 1,0=1,0, N2 1,0=1,0, N3 1,0 vs 0,1667 → négatif écrit, classique conservé ; déterminisme, φ 12/12, contrôles négatifs
> **Résumé** : Étendre le modèle natif à plusieurs surfaces et actions par des ports typés (N1 par format, N2 plongement RSN, N3 politique d'action) et ne le garder que s'il bat
… [3958 caractères tronqués]
  ```


  ```
2277  8-11:58:49 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   2478  8-11:58:49 /usr/bin/python3.13 /usr/bin/fail2ban-server -xf start
   3352  8-11:58:42 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
 208625  8-00:03:03 /home/stephane/.local/share/pipx/venvs/docwatch/bin/python -E /home/stephane/.local/bin/docwatch --config /home/stephane/.config/docwatch/config.toml --no-browser
 235097  7-22:19:18 /opt/google/chrome/chrome --type=zygote --no-zygote-sandbox --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235098  7-22:19:18 /opt/google/chrome/chrome --type=zygote --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235100  7-22:19:17 /opt/google/chrome/chrome --type=zygote --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-92063bf04a7d, --change-stack-guard-on-fork=enable
 235130  7-22:19:17 /opt/google/chrome/chrome --type=gpu-process --gpu-recent-crash-count=0 --ozone-platform=x11 --crashpad-handler-pid=235089 --enable-crash-reporter=8755d71b-0329-48b0-8a01-9206
… [3955 caractères tronqués]
  ```


  ```
# N4 — Usage : SFT, service, sûreté

> **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
> **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
> **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).

## Le besoin

Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.

**Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.

## L'état

Génération greedy 160 octets (12 cohérents), service Python/Rust, jeton 401/200, pas d'alignement SFT.

**N4.9 (14/12)** : les consignes courtes généralisent aux **mots tenus** — **142 M q28 : 35/40** en préfixe ; **34 M pré-entraîné (`mix1024-60k`) :
… [3958 caractères tronqués]
  ```


  ```
tW0HrJgscsDmepkhJ+1/LU6jaLWWxgLHl0NgnyekD2aF4aDvttygITLhWc7JADKVnKLEb3hoi2lfvXX3g5ZMv6HYAQ1HLjsbsLe3BhWyP/Dy4HbqxaQdKbzNYepUeNN/0OPB4wKqALnvmUlz8rdeQJFB7SjXqtgnQ3q/Jtz8w1+qPxeDJe2of+0mp5sgXkViRc5v7MBU9MN1NHvgDbBcrO8fDwJfL/FZ7b74f3BqGIfxxO/R+647Nd3ni8O7t3LkjIXE8miY7YIB7U3Q5HuNdQHgwnIYzokJyV6FhbLQ4rGwYJPYTqYW1lWWYJDw9iPCSqfVPKt8YgCZa41py1S4A6ZrdD+jSTp2CKN5Ko+ZiBH6+MJOTdupsNfjpTbetC+Qa9m9n91vndFFlq1saLt86b908c7CZ4uB/rKVPvcaEb1gvMgffIP5/E+bYtXP1YSc5tmZWp45sTw63E5X9CmZiygLymqXlLp272fSqS25cL/0xjgp8Pj2oFma5SvaCYTbtbaJjfNwpv+hcqkijenM8h/WH7UU1BlnK5d3CnCV/saGt37ftMhuR1HinnkZN7iMdf3ZIRqWp+L8aeug28Ir9YtfOMWVZz74yJcJNQGcZrq3+TzfuHT/Q/3mMddpveZK4dPjYbLysvGGrfRaFd2Y8s/V8YgmjvRuG8pyCd3J076jf6NPQ0D35So5E/ZKz6/ERplzLKLxrvyXaB8hDmwJaYrCfausRigvY8KfVGSFYyp9EGwomHbuDDMaxjpX0u497f+3wTkIrpNg7r3SscfUNmq7GINwUWhf3Tt0NEPAH4+PqHi5LbHywT3rj9BcKd+ARJB4YsIG/b1LzDUw+TszWAEluqFGPvO/Z1VzSO07qdmjIUECwjlcYde2m4hdzjxWE2cVZcrWZOKuu3W2PvfeqtfotVlpO/gvaqaKYHffytw0OUVyz24nOabmHgCFguIqd6Z8LCrUbnZvk4d+lrOoCRuSVb5Wv+ibsbgmHiGxsJpKbslCqwsZmmh/WU+mERQuHxl3eko7+XRnw7oorp7IZ4B+rPUZw3ni9tqn9TY4Q9xCy5jmX556x/9ge/eB3ImHeot3j5xiMVn9rJ24fwSd0gpej6OkW9SH/yw1Zu04gcrsZn51Z6iHum+MjfwnY4FEgXbIszKsuHJxQjRsfH5SUqnB1nQOeaosmAqVpJyyAIo3hES1
… [3959 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""analyse_v4.py — vérifie le critère palier 1 v4 sur les données v3 existantes (sans entraînement)."""
import json, math, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import tools.banc_palier1_critere as bc

bc.VOCAB_V14 = bc.charger_vocab_v14()
bc.VOCAB_50K = set()
analyseur = bc.bl.Heuristique()
d = json.loads((RACINE / "reports/palier1-critere-v3.json").read_text(encoding="utf-8"))
p142 = json.loads((RACINE / "reports/n2-porte-propre-142m.json").read_text(encoding="utf-8"))

def recomp(lignes):
    """Re-mesure les lignes strictes UTF-8 depuis le texte sauvé (pas de GPU)."""
    out = []
    for l in lignes:
        b = l["texte"].encode("utf-8")
        try:
            strict = b.decode("utf-8").encode("utf-8") == b and l["texte"].encode("utf-8") is not None
        except UnicodeDecodeError:
            strict = False
        if "\ufffd" in l["texte"]:
            out.append({"strict": False, "skip": True, "boucle_v3_sauvee": l["boucle_v3"]})
            continue
        m = bc.mesurer_gen(b, analyseur)
        out.append({
            "strict": m["utf8"]["strict"], "v14": m["mots_valides_v14_generat
… [3958 caractères tronqués]
  ```


  ```
# N — confirmation du critère palier 1 v4 : q28 et 142 M RoPE **refusés en A**, B échoue (2,6835 > 2,5), palier 1 **NON validé**

> **Ligne de roadmap** : **N** (le palier 1) · **Date** : 2026-12-17 · **Statut** : confirmation exécutée
> sur les 5 graines pré-enregistrées (2 026, 2 718, 31 415, 1 618, 4 242), sans entraînement.
> **Verdict** : ❌ **le palier 1 reste NON validé**.
> **A (génération) v4** : aucun candidat ne passe les 25 sorties. **q28 base refusé** (R1 UTF-8
> **24/25** — une troncature à 200 o au milieu d'un caractère, 0 octet de remplacement — et R3
> **trigrammes max 4 > 3** ; boucles 2/25 = 8 % ≤ 10 %, V14 0,6786 et GV min 4/5 conformes).
> **`142m_rope_8k` refusé** (R1 25/25 et R4 min 4/5 conformes, mais R2 V14 **0,1139** et R3
> **13/25 = 52 % de boucles, trigrammes max 60** : générations dégradées, chiffres/zéros en boucle).
> **Noté 73 M refusé** (R1, R3, R4), **34 M refusé** (R2 ; 0,0586 avec le chargeur absolu v3,
> **0,0920 avec le chargeur RoPE correct** — les deux échouent), **aléatoire et unigramme refusés**
> (R1/R2). **La falsification n° 3 de v4 est déclenchée** : q28 échoue A sur les nouvelles graines,
> et pas seulement par l'artefact de troncature
… [3958 caractères tronqués]
  ```


  ```
# S — L'arbre a une profondeur et les référents sont proposés : 99 candidats à ≥3, 294/371 formes

> **Ligne de roadmap** : S · **Date** : 2026-11-03 · **Verdict** : la validation humaine s'était
> arrêtée sur deux manques — « il manque trop souvent de profondeur » et « les référents ne
> semblent pas résolus avant que je tranche ». Le cycle les traite : l'arbre a maintenant un
> **père** et une **profondeur** réelle (**99 candidats sur 359** atteignent la profondeur 3 ou
> plus, contre **277 sur 369** bloqués à 1 avant), et `referents()` propose un antécédent pour
> **294 des 371 formes** pronominales/possessives des 207 phrases ; les **77** qui restent sont
> ceux qui demandent le **contexte d'un paragraphe**. L'exemple complet, en SVG, est
> [`docs/schemas/arbre-referents.svg`](../docs/schemas/arbre-referents.svg).

## Le problème, tel que l'humain l'a posé

La banque de 200 phrases réelles s'est arrêtée après 142 verdicts : les candidats s'affichent
comme une liste de segments plats, et rien ne dit à quoi renvoient « elle », « son » ou « lui »
avant que le valideur tranche. Le chiffre donnait raison à l'humain : 277 candidats sur 369
avaient une profondeur maximale de 1, et l'o
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.

POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
n'est pas un instrument : c'est un fichier. Ce module le range :

  FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
          (format, version, sha256 du npz, provenance, évaluation).
  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
  CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.

SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.

USAGE.
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
  python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
  python3 tools/lexique_v14.py --autotest
"""
from __future__ import annotations

import argparse, base64, hashlib, json, pathlib, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇
… [3958 caractères tronqués]
  ```


  ```
ven 18 déc 2026 11:12:21 EST
#!/usr/bin/env python3
"""dhatu_v14.py — le pont entre les 7 dhātu (Panini-FS) et les 14 atomes V14 (Panini).

POURQUOI. Drave sait signer un texte en atomes V14 (le décomposeur de Panini) et, séparément,
compter les 7 opérateurs informationnels de Panini-FS (COMM, ITER, TRANS, DECIDE, LOCATE, GROUP,
SEQ) sur des listes de mots. Les deux vocabulaires prétendent décrire la même matière —
l'information d'un texte — sans qu'aucun pont n'ait été mesuré. Ce script mesure le pont :
chaque atome V14 est affecté A PRIORI à un dhātu (une table déclarée, 14 → 7), puis on vérifie
mot par mot si le dhātu prédit par l'atome est bien celui que le mot déclenche dans les listes.

LE DISPOSITIF. Pour chaque mot de contenu du texte :
  - le décomposeur donne son atome dominant et sa confiance (source « lexicon » seulement —
    un atome deviné par le repli morphologique n'est pas une certitude) ;
  - les listes de dhātu donnent l'ensemble des dhātu que ce mot déclenche ;
  - le mot est un SUCCÈS si le dhātu prédit par la table appartient à cet ensemble.
La statistique est le taux de succès sur tous les mots observables. Le hasard est simulé par
permutation de la table (l
… [3958 caractères tronqués]
  ```


  ```
# A8.3 — le défaut place+perte n'est pas neutre : les portes épinglées bougent de −5,9 % à +19,5 %

> **Ligne de roadmap** : A8.3 (et A8.0) · **Date** : 2026-10-29 · **Verdict** : ❌ **le
> passage par défaut est refusé, chiffres en main** — la règle place+perte déplace la PPL
> des portes épinglées de **−5,9 %** (flux mode 0, budget 1 %) à **+19,5 %** (flux mode 3,
> budget 10 %). Elle **reste opt-in** ; ce qui manque n'est pas une porte, c'est un
> **régime** de référence.
>
> **Dispositif** : `DRAVE_PERTE_MAX` (budget en %) sur les portes déjà épinglées par A8.0 ;
> trois budgets — **0,001 %** (aucune couche ne passe en int8), **1 %** (le défaut prévu),
> **10 %** (toutes les couches) ; CPU/GPU comme les portes ; JSON
> [`a83-defaut.json`](a83-defaut.json) ; porte
> [`porte-flux.sh`](../tools/porte-flux.sh) et [`porte-pont.sh`](../tools/porte-pont.sh).

## La question

A8.0 a épinglé deux portes qui mesurent une PPL (flux **61,9920 / 60,8135**, pont
**113,0068**). A8.3 demandait : la règle **place et perte** peut-elle devenir le **défaut** ?
La réponse devait être oui si les portes épinglées ne bougeaient pas. Elles bougent.

## Ce qui est mesuré

| budget `DRAVE_PERTE_MAX` | flu
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""retro_traduction.py — la rétro-traduction : le français → l'anglais, et les référents qui reviennent.

POURQUOI. Le 03/11, les trois premiers paragraphes ont montré que la **traduction** est un lecteur
indépendant qui résout les référents pour traduire (a001-a003 : 14/14 confirmés). L'état de S du
06/11 a mesuré ce qui manquait : **0/9** paragraphe, **0 script**, **0 mesure**. Ce fichier est le
script, et la mesure est le **retour** : pour chaque anaphore du français, la forme anglaise que
rend la traduction, comparée à la forme de la **source** (l'original de Carroll) — même **classe**
(personne / objet / réflexif), ou pas.

Usage :
  source ~/.bashrc && python3 tools/structures/retro_traduction.py --json reports/retro-traduction.json
  python3 tools/structures/retro_traduction.py --sans-api   # le témoin : aucune traduction
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys
import urllib.request

RACINE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE))
import generateur  # noqa: E402

PARAGRAPHES = RACINE / "donnees" / "paragraphes.json"
MODELE = "deepseek-flash"
URL =
… [3958 caractères tronqués]
  ```


  ```
reports/rapport-banc-trois-mondes.md
reports/rapport-bilan-chantier.md
reports/rapport-bilan-exploitable.md
reports/rapport-chef-v14-3b.md
reports/rapport-chef-v14-lectures.md
reports/rapport-chef-v14.md
reports/rapport-chef-v14-mlp.md
reports/rapport-chef-v14-mots.md
reports/rapport-composition-sens.md
reports/rapport-corpus-palier1.md
reports/rapport-corpus-wikipedia.md
reports/rapport-corpus-wiki-texte.md
reports/rapport-dossier-vivant.md
reports/rapport-flou-calibration.md
reports/rapport-genealogie-deux-faces.md
reports/rapport-inventaire-panini.md
reports/rapport-journee-17-12-autonomie.md
reports/rapport-lexique-consolide.md
reports/rapport-lexique-de.md
reports/rapport-livres-paralleles.md
reports/rapport-n2-anglais.md
reports/rapport-n6-7-ocr-fr.md
reports/rapport-nuit-palier1-110k.md
reports/rapport-palier1-resumes.md
reports/rapport-panini-manifeste.md
---
docs/pilotage/roadmap-n-natif.md:7:> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 audit et **N6.7** texte brut ;
docs/pilotage/roadmap-n-natif.md:18:| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28
… [3958 caractères tronqués]
  ```


  ```
#!/usr/bin/env python3
"""n1_neural_decode.py — décodage structuré du N1 neural (grammaire RSN1).

La sortie attendue est `RSN1|role=forme>cible;...\\n` (voir tools/n1_neural_rsn.py).
Ici :
  - un automate d'états valide les préfixes et fournit le masque des octets autorisés ;
  - `greedy_contraint` force la grammaire à chaque pas ;
  - `beam` explore plusieurs sorties valides et choisit la meilleure score log-prob ;
  - `evaluer` compare greedy standard / contraint / beam (exact, parse, F1 des faits).
La grammaire impose la SYNTAXE, pas le contenu sémantique : elle garantit une sortie
parsable et évite les sorties tronquées/malformées ; l'exact ne peut progresser que si
le modèle préfère une meilleure suite valide.

CLI :
  ~/gpu-env/bin/python tools/n1_neural_decode.py --modele M.pt --data D.jsonl \\
      --mode contraint --limite 61 --json out.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

PREFIXE = b"RSN1|"
# états : ("prefixe", i) | ("role", n) | ("forme", n) | ("cible", n) | ("fin", None)
… [3958 caractères tronqués]
  ```


  ```
## 5. Ce qui reste pour le chef `v14` (audit N6.3b3 / chef-v14*)

**Ce qui existe** : le lexique français consolidé (`reports/lexique-v14-30k.npz`, 0,86 Mo,
`meta.json`), la cible V14 française (`tools/v14_francais.py`, `reports/v14-lexique-fr.json`),
les corpus d'états du natif (`work/nuit-27-11/etats-mots.npz` : `X` mots×384, `offsets`, `Y` ;
`etats-2k.npz`, `paire-30k.json`) et du 3B (`work/sonde-3b/z_*`, `Y14_atomes.npy`), et les
scripts de banc (`tools/chef_v14.py`, `chef_v14_lectures.py`, `chef_v14_mlp.py`,
`chef_v14_mlp_torch.py`, `chef_v14_mots.py`, `chef_v14_3b.py`, `etats_mots.py`).

**Ce que les mesures disent (ne pas intégrer aujourd'hui)** :

| banc | résultat | conséquence |
|---|---|---|
| N6.3b3 (MLP numpy, lecture `mots`, 5 folds) | MRR 0,0193 ± 0,0037, corr **−0,006** ; nul 0,0175 | négatif, artefact de réglage |
| N6.3b3bis (MLP torch, dropout + arrêt précoce) | MRR 0,0209 ± 0,0029, corr **+0,088** ; nul 0,0168 | signal réel mais **sous le lexique** (0,0262, corr +0,162) |
| N6.3b4 (chef par mot + attention) | corr +0,078 / +0,068 ; nul MRR 0,0285 | la localité n'ajoute pas ; le MRR seul ment |
| N6.3 (chef 3B, FR→EN, 30 articles) | R² +0,390 / +0,293 (p 0,005) ;
… [3958 caractères tronqués]
  ```


  ```
work/dossier-vivant/rsn/8bba914f5fa6fc09.rsn.json
work/dossier-vivant/rsn/24cda6ceeadaccc4.rsn.json
work/dossier-vivant/rsn/9a8bd3c1d5481d2a.rsn.json
work/dossier-vivant/rsn/6720b2fa050a27dc.rsn.json
work/dossier-vivant/rsn/baddfcd79b900e92.rsn.json
work/dossier-vivant/rsn/2e93e6402e957b2b.rsn.json
work/dossier-vivant/rsn/8077e46d2ba15dd2.rsn.json
work/dossier-vivant/rsn/be694e60ee62ca42.rsn.json
work/dossier-vivant/rsn/5e02988ca3e2455f.rsn.json
work/dossier-vivant/rsn/4931174984a77f54.rsn.json
work/dossier-vivant/rsn/19a1bb9b575b94b6.rsn.json
work/dossier-vivant/rsn/a12e5f0e41fabbb9.rsn.json
work/dossier-vivant/rsn/1dbc03ea59e140ba.rsn.json
work/dossier-vivant/rsn/4209713cbcb8f373.rsn.json
work/dossier-vivant/rsn/8d5a72999aff58c5.rsn.json
work/dossier-vivant/rsn/af3562c6b43f12a2.rsn.json
work/dossier-vivant/rsn/37477eb5e2843aa1.rsn.json
work/dossier-vivant/rsn/607a0098ccb3f823.rsn.json
work/dossier-vivant/rsn/68804fe416a49c70.rsn.json
work/dossier-vivant/rsn/8bd67a8792632282.rsn.json
work/dossier-vivant/rsn/793d8005ae4d5e7a.rsn.json
work/dossier-vivant/rsn/1f832805d09951c8.rsn.json
work/dossier-vivant/rsn/b00d735d5e233c7d.rsn.json
work/dossier-vivant/rsn/0fef6ded390672d3.rsn.json

… [3958 caractères tronqués]
  ```


  ```
#!/bin/bash
# porte-trois-niveaux.sh — le modèle natif à trois niveaux fonctionnels (N1 surface, N2 RSN, N3 pensée).
#
# Ce qu'elle verrouille :
#   N1 : surface → RSN (prédications neutres, variantes de surface, questions naturelles
#        24/24 + 72/72 variantes + 6/6 refus), RSN → surface canonique, miroir exact sur la
#        notation canonique (10/10 + 20/20 synthétiques), refus (vide, malformé), et N1 sur texte
#        réel (banc 64 phrases : déterminisme, refus, limites nommées) ;
#   N2 : RSN à trois niveaux — noyau formel (tri-état, égalité/ordre/implication, preuves
#        vérifiées, degré None), faits flous (min/max Zadeh jamais promus), affirmations
#        (contexte source validé, falsificateur), conformité des 5 adaptateurs ;
#   N3 : pensée sur la RSN seule (vue sans surface) — or 29/29 (dont 24 questions naturelles et 4 chaînes
#        bout en bout), déterminisme, table vide → inconnu, permutation des rôles → 1/12,
#        retrait des prédicats → 7/12, boucle qui termine.
set -u
cd "$(dirname "$0")/.."
T=$(mktemp -d "${TMPDIR:-/tmp}/porte-trois-niveaux-XXXXXX")
trap 'rm -rf "$T"' EXIT

echo "=== N2 : interface RSN (5 adaptateurs) ==="
python3 tools/rsn_inte
… [3958 caractères tronqués]
  ```


  ```
80:class RefusRouteur(Exception):
83:    def __init__(self, code: str, message: str = "") -> None:
91:def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
126:def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
141:def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
148:def verifier_budget(k: int, budget: int) -> dict[str, Any]:
159:def _verifie_fini(v: Any, chemin: str = "racine") -> None:
171:def json_strict(donnees: dict[str, Any]) -> str:
177:def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
184:class ModeleDRVM:
187:    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
287:    def forward(self, ids: list[int],
333:def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
356:def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
388:def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
392:def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
398:def entrainer_lineaire(X: torch.Tensor, cibles: torch.Tensor, l2: float,
417:def _positions(seq: int, device: torch.devi
… [3958 caractères tronqués]
  ```


  ```
diff --git a/docs/implantation/plan-4-fpga-40g.md b/docs/implantation/plan-4-fpga-40g.md
index 8fa2610ab..b1b7b3356 100644
--- a/docs/implantation/plan-4-fpga-40g.md
+++ b/docs/implantation/plan-4-fpga-40g.md
@@ -1,17 +1,19 @@
 # Plan — les quatre FPGA, le ring 40G et Hauru
 
-> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (JTAG 4/4) mais **aucune n'est
+> **Résumé —** Les quatre Storey Peak du rig sont **programmables** (**3/4 JTAG au 14/12** : `1-3.2` HS ; 4/4 le 10/12) mais **aucune n'est
 > énumérée en PCIe** : le rig n'expose que le PEG0, occupé par sa NIC. Le **ring 40G est donc le seul
 > chemin de données** vers les quatre cartes, et la **NIC 2 ports de Hauru** en est la porte. **La NIC
 > est installée (10/12)** : Mellanox ConnectX-3 Pro **MCX314A-BCCT**, **x8 Gen3** (la carte est x8 par
-> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la PHY 40G des
-> cartes n'émet pas encore. Le câblage **B** (anneau à 5 nœuds, 3 DAC + 2 AOC, 2 × 40G) est **câblé**.
+> construction), **NUMA 1**, deux ports 40GBASE-CR4/SR4 — mais **aucun lien up** : la **PHY 40G
+> émet depuis le 11/12** sans que le carrier monte (0/2 liens, refclk/
… [3958 caractères tronqués]
  ```


  ```
diff --git a/docs/theorie/interactions-modules.md b/docs/theorie/interactions-modules.md
index 7b7469bdf..ed6936f5f 100644
--- a/docs/theorie/interactions-modules.md
+++ b/docs/theorie/interactions-modules.md
@@ -155,6 +155,10 @@ donc par sept obligations falsifiables :
 > à `rapport-i11`) ; I09 est partiel (ports et A/B négatif ; DRVM réel en features top-5
 > testé, A/B négatif ; tête hors DRVM, `torch` absent) ; I12 est partiel
 > (réseau/jeton/quota/sessions/persistance mesurés ; FUSE/OntoWave différés).
+>
+> **Mise à jour 18/12** : **I01–I13 sont mesurés/clos** — I09 clos (17/12, négatif), I12 clos
+> (17/12), I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte `porte-interlingua`
+> 128 tests ; voir [`rapport-interlingua-synthese.md`](../../reports/rapport-interlingua-synthese.md)).
 
 ## 7. Ce qui pourrait rendre cette théorie fausse
 
diff --git a/docs/theorie/lecture-rapide.md b/docs/theorie/lecture-rapide.md
index 56c1de53a..26695d433 100644
--- a/docs/theorie/lecture-rapide.md
+++ b/docs/theorie/lecture-rapide.md
@@ -3,7 +3,7 @@
 > **Ce que ce document est.** L'analyse des **techniques de lecture rapide** humaines et de ce qui manque à Drave
 > pour les r
… [3958 caractères tronqués]
  ```


  ```
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | **N6.2** — sonde des atomes **négative** (p 0,067/0,334) : `z` ne décode pas les atomes ; cible V14 française requise |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, corps 2,5× texte, encodeur 0,036 ms ; sidecar, pas encore la porte |
| [`rapport-flou-calibration.md`](rapport-flou-calibration.md) | **N6.2c** — degré = confiance de **présence** (τ_haut **0,01**, 0/2 922 > 0,02) ; absence non certifiable ; l'`inconnu` n'est pas la stabilité (ρ 0,19) |
| [`rapport-v14-francais.md`](rapport-v14-francais.md) | **N6.3a** — cible V14 **française** : 2 265 mots par projection, corr. 0,21, MRR 0,044 vs 0,029, p 0,013 ; ⧖ a appris le temps |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0,0288 (3×) ; noms dominent |
| [`rapport-chef-v14.md`](rapport-chef-v14.md) | **N6.3b** — chef `v14` négatif : `z(FR)→v14(EN)` MRR 0,0169 vs 0,0219 lexique et 0,0164 hasard, p 0,317 ; `z` est pauvre |
| [`rapport-chef-v14-lectures.md`](rapp
… [3958 caractères tronqués]
  ```


  ```
72:SCHEMAS_QUANT: dict[str, dict[str, Any]] = {
125:def octets_bruts_par_parametre(schema: str) -> int:
126:    if schema not in SCHEMAS_QUANT:
127:        raise RefusQuant("SCHEME_INCONNU", str(schema))
128:    return 32 if schema not in SCHEMAS_QUANT else int(SCHEMAS_QUANT[schema]["bits"])
131:def octets_tenseur_quantifie(n_params: int, schema: str, n_echelles: int = 0) -> int:
133:    spec = _spec_schema(schema)
145:def _spec_schema(schema: str) -> dict[str, Any]:
146:    if schema not in SCHEMAS_QUANT:
147:        raise RefusQuant("SCHEME_INCONNU", str(schema))
148:    return SCHEMAS_QUANT[schema]
151:def flux_quantifie(modele: a62.ModeleDRVM, schema: str, k: int,
162:    spec = _spec_schema(schema)
183:            octets_exp += octets_tenseur_quantifie(n // ne, schema, 0)
201:        "schema": schema,
268:def quantifier_tenseur(t: torch.Tensor, schema: str, nom: str = "",
271:    spec = _spec_schema(schema)
274:    if schema == "f32":
276:    if schema == "f16":
281:    if schema == "int8_par_tenseur":
284:    if schema == "int2_par_tenseur":
287:    if schema == "int8_par_expert":
300:    raise RefusQuant("SCHEME_INCONNU", schema)
320:def quantifier_modele(modele: a62.ModeleD
… [3958 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-2731 (bash: git add docs reports tools && python3 tools/verifie_etat_a_jour.py --index && git commit -m "Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON" | tail -8; echo "COMMIT_RC:${PIPESTATUS[0]}"; git log --oneline -2) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Lancement de la vague 5 : N4 multi-seed et diagnostic OCR_VIDE

- **subagent** `{"description": "N4.15 multi-seed 3-5 seeds", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 50 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniquement … [2173 caractères tronqués]`
- **subagent** `{"description": "N6.7c diagnostic OCR_VIDE", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`) ; CPU uniquement, pas de  … [2368 caractères tronqués]`

  ```
started subagent a1627dff-05ac-4792-9bb8-06ede2e6c098
  ```


  ```
started subagent 201e7664-6c13-43ee-a2d1-664215684df7
  ```

### 🤖 Assistant

⏵ Inspection du seuil codé en dur A6.2 (incohérence FR signalée)

- **bash** `{"command": "grep -n \"SEUIL\\|32.618\\|seuil_qualite\\|porte_div10\\|qualite_egale\" tools/a62_flux_int6.py | head -80", "description": "Locate hardcoded quality threshold in A6.2 int6 tool", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
69:SEUIL_QUALITE_REL = 0.01
70:SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
73:FLUX_SEUIL_DIV10_TOP2 = FLUX_TOP2_F32_ATTENDU / 10.0
493:    seuil_ppl_mesure = round(ref_ppl * (1.0 + SEUIL_QUALITE_REL), 6)
512:        qualite = bool(ppl_val is not None and float(ppl_val) <= SEUIL_PPL + 1e-9)
516:        porte_flux_top2 = bool(flux <= FLUX_SEUIL_DIV10_TOP2)
536:            "qualite_egale_vs_reference": qualite,
540:            "porte_div10_vs_top2_f32": bool(qualite and porte_flux_top2),
541:            "porte_div10_vs_dense_f32": bool(qualite and porte_flux_dense),
563:    gate_dense = any(bool(resultats[n]["porte_div10_vs_dense_f32"]) for n in candidats)
571:            + f" : PPL {rb['perplexite_test']} <= {SEUIL_PPL} et flux "
572:            + f"{rb['octets_experts_par_jeton']} <= {FLUX_SEUIL_DIV10_TOP2} "
582:                f"<= {SEUIL_PPL} mais flux {rq['octets_experts_par_jeton']} > "
583:                f"{FLUX_SEUIL_DIV10_TOP2} (÷{rq['reduction_flux_vs_top2_f32']} vs top-2)"
586:            parts.append(f"aucun candidat avec PPL <= {SEUIL_PPL}")
591:                f"{rf['octets_experts_par_jeton']} <= {FLUX_SEUIL_DIV10_TOP2} "
593:                f"{
… [1110 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point sur la vague 5 (N4.15 multi-seed, N6.7c diagnostic OCR_VIDE)

- **bash** `{"command": "date; git status --short | head -30; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide 2>/dev/null | head -25; ls -l reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null", "description": "Check post-commit status and wave5 progress", "workdir" … [52 caractères tronqués]`

  ```
ven 18 déc 2026 12:11:16 EST
---
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Inspection de l'outil pont OCR pour une mesure sur les textes bruts de campagne

- **bash** `{"command": "grep -n \"add_argument\\|def mesurer_ocr_brut\\|ocr-brut\\|work/ocr/cegep\\|argument\" tools/mesurer_pont_ocr_fr.py | head -80; echo '---'; sed -n '1,80p' tools/mesurer_pont_ocr_fr.py", "description": "Inspect OCR bridge tool for raw-text campaign input", "workdir": "/home/stephane/Data … [30 caractères tronqués]`

  ```
22:     `work/ocr/cegep64/par-doc/`, les 40 000 premiers caractères du train CEGEP propre
23:     (`work/ocr/cegep64/propre/train.txt`), le val CEGEP (`.../val.txt`), et le test CEGEP
75:PAR_DOC = RACINE / "work/ocr/cegep64/par-doc"
76:CEGEP_TRAIN = RACINE / "work/ocr/cegep64/propre/train.txt"
77:CEGEP_VAL = RACINE / "work/ocr/cegep64/propre/val.txt"
357:def mesurer_ocr_brut(lex: dict, lex_y: tuple, n_perm: int, graine: int) -> dict:
359:    # 1) les documents uniques de work/ocr/cegep64/par-doc (dédup par sha256)
431:        "source": "work/ocr/cegep64/par-doc (dédup sha256), work/ocr/cegep64/propre/{train,val}, data/corpus_ocr_cegep/test",
480:    a.add_argument("--json", default=None, metavar="CHEMIN", help="écrit le JSON complet")
481:    a.add_argument("--n-perm", type=int, default=N_PERM)
482:    a.add_argument("--graine", type=int, default=GRAINE)
483:    a.add_argument("--essai", action="store_true", help="n'écrit pas de JSON, résumé court")
484:    a.add_argument("--sans-par-doc", action="store_true",
---
#!/usr/bin/env python3
"""mesurer_pont_ocr_fr.py — le pont dhātu × V14 sur les textes OCR FRANÇAIS (N6.7).

POURQUOI. Le pont français natif ([`rapport-pont-dhatu-v14-fr.
… [4154 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def .*ocr\\|cegep\\|par-doc\\|raw\\|brut\" tools/pont_dhatu_v14_fr.py 2>/dev/null | head -40; ls tools/ | grep -Ei 'pont.*v14|ocr.*bridge|dhatu'", "description": "Find bridge scripts usable on raw campaign texts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
dhatu_v14_fr.py
dhatu_v14.py
  ```

### 🤖 Assistant

⏵ Lancement d'un sous-agent « pont V14 sur les textes bruts de la campagne »

- **subagent** `{"description": "N6.7 pont sur OCR brut campagne", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros … [2315 caractères tronqués]`

  ```
started subagent f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69
  ```

### 🤖 Assistant

⏵ Suivi de la vague 5 (multi-seed, diagnostic OCR_VIDE, pont brut)

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -30", "description": "C … [92 caractères tronqués]`

  ```
ven 18 déc 2026 12:11:57 EST
---
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Correction du seuil relatif A6.2 dans le CLI int6 (cohérence FR)

- **bash** `{"command": "sed -n '485,545p' tools/a62_flux_int6.py; echo '---'; sed -n '595,635p' tools/a62_flux_int6.py; echo '---'; sed -n '720,745p' tools/a62_flux_int6.py", "description": "Read A6.2 int6 quality checks for patch", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
pol: Callable = a62.politique_oracle(int(k)) if mode_pol == "oracle" else pol_fn
        ppls[nom] = a62.eval_perplexite(mv, region_test, seq, pol)

    # --- résultats par régime ---
    ref_nom = "controle_f32_appris_top1"
    ref_nll = ppls[ref_nom]["nll"]
    ref_ppl = float(ppls[ref_nom]["perplexite"])
    o2_nll = ppls["controle_f32_oracle_top2"]["nll"]
    seuil_ppl_mesure = round(ref_ppl * (1.0 + SEUIL_QUALITE_REL), 6)
    resultats: dict[str, Any] = {}
    for nom, cle, bits_r, G_r, k, mode_pol, desc, kind in regimes_spec:
        r = ppls[nom]
        if kind == "groupe":
            schema_quant = f"int{bits_r}_g{G_r}"
            fx = flux_groupe(modele, int(bits_r), int(G_r), int(k),
                             flux_top2_f32, flux_dense_f32)
        else:
            schema_quant = "f32"
            fx = _flux_f32(int(k))
            if kind == "f32_controle":
                fx["note"] = ("poids aléatoires : le coût affiché est celui du schéma f32 "
                              "pour la politique k (contrôle négatif de qualité, pas un format)")
        delta_ref = _ic_delta(r["nll"], ref_nll, nom + "_ref", n_boot, seed)
        delta_o2 = _ic_delta(r["nll"], o2_nll,
… [5206 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des messages de verdict A6.2 int6 à corriger (seuil relatif)

- **bash** `{"command": "sed -n '548,600p' tools/a62_flux_int6.py", "description": "Read verdict message construction in A6.2 tool", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
qualifiants = [n for n in candidats
                   if resultats[n]["porte_atteinte_qualite_et_flux_vs_top2_f32"]]
    qualite_ok = [n for n in candidats
                  if resultats[n]["porte_qualite_ppl_le_1_01_fois_32_2952"]]
    flux_ok = [n for n in candidats if resultats[n]["porte_flux_div10_vs_top2_f32"]]

    def _plus_bas_flux(noms: list[str]) -> str | None:
        return min(noms, key=lambda n: resultats[n]["octets_experts_par_jeton"]) if noms else None

    meilleur_porte = _plus_bas_flux(qualifiants)
    meilleur_qualite = _plus_bas_flux(qualite_ok)
    meilleur_flux = (min(flux_ok, key=lambda n: (resultats[n]["perplexite_test"]
                                                 if resultats[n]["perplexite_test"] is not None
                                                 else 1e9)) if flux_ok else None)
    gate_top2 = bool(qualifiants)
    gate_dense = any(bool(resultats[n]["porte_div10_vs_dense_f32"]) for n in candidats)
    params_expert_total = int(sum(parametres_experts_par_bloc(modele)))
    bits_max_div10_top2_k1 = round(
        8.0 * ((float(flux_top2_f32) / 10.0) / float(params_expert_total)), 4)
    if gate_top2:
        rb = resultats[meilleur_porte]
 
… [1525 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du seuil qualité relatif dans a62_flux_int6.py et tests

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/a62_flux_int6.py'); t=p.read_text(); o=t\nreps=[\n(\"qualite = bool(ppl_val is not None and float(ppl_val) <= SEUIL_PPL + 1e-9)\",\n \"qualite = bool(ppl_val is not None and float(ppl_val) <= seuil_ppl_mesure + 1e-9)\"),\n(\"+ f\\\ … [1833 caractères tronqués]`

  ```
patched True
..........
----------------------------------------------------------------------
Ran 10 tests in 6.676s

OK
EXIT:0
  ```

### 🤖 Assistant

⏵ Point sur N4.15, N6.7c et le pont OCR brut

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -30", "description": "C … [92 caractères tronqués]`

  ```
ven 18 déc 2026 12:13:04 EST
---
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Mise à jour de la note de correctif du seuil A6.2 dans les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:60])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('reports/rapport-a6.2-int4-robustesse.md',[\n(\"En B le CLI déclare à t … [1172 caractères tronqués]`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 5

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -30", "descri … [102 caractères tronqués]`

  ```
ven 18 déc 2026 12:13:42 EST
---
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Contrôle des processus de la vague 5

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'sft_natif|eval_split|n4_seed|n4_multi|ocr_brut_diag|tesseract|pdftoppm|mesurer_pont' | grep -v grep | head -20", "description": "Check active wave5 processes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Exploration d'une dernière piste B13 (T132/T133) pendant la vague 5

- **bash** `{"command": "sed -n '280,330p' docs/implantation/moteur-de-pensee.md; echo '---'; grep -n \"T132\\|T133\\|anaphore\\|lien_auto\" tools/pensee/autotest.py | head -30; echo '---'; grep -rn \"T132\\|T133\" tools/pensee/*.py | head -30", "description": "Inspect B13 T132/T133 tests and next action", "wor … [57 caractères tronqués]`

  ```
| **T108** | la coréférence à 68 liens tient-elle ? | rôle 52/68, dernier nom 51/68 | le rôle passe devant |
| **T109** | la coréférence à 103 liens tient-elle ? | 86/103 pour les deux règles | la cible 100 est atteinte |
| **T110** | quel segmenteur est le meilleur ? | F1 : S 0,1722, chunker 0,1425 ; tête inversée | les deux sont complémentaires |
| **T111** | l'hybride frontières/têtes tient-il ? | tête F1 0,3732 (S 0,3552, chunker 0,4707) | le chunker garde les têtes |
| **T112** | l'union des segmenteurs paie-t-elle ? | segments F1 0,2005 (S 0,1722) | le rappel paie |
| **T113** | l'union par défaut tient-elle ? | F1 0,2005, tête 0,4662 (+0,11) | la tête gagne le plus |
| **T114** | la cascade gagne-t-elle avec l'union ? | F1 0,2170 (heur 0,2005), tête 0,4410 | F1 oui, tête non ; 587 appels |
| **T115** | la tête de la cascade se corrige-t-elle ? | 0,419 < 0,441 < 0,466 (union) | la correction dégrade |
| **T116** | le miroir entrée/sortie tient-il ? | surface 1,0 ; mots 0,2095 ; fluidité 1,0 | la fluidité n'est pas la fidélité |
| **T117** | la sortie POS restitue-t-elle ? | fidélité 0,201 (mots 0,2095) | la restitution sémantique ne restitue pas |
| **T118** | et avec les int
… [6620 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des tâches de la vague 5

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -30", "descri … [102 caractères tronqués]`

  ```
ven 18 déc 2026 12:14:28 EST
---
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Vérification des processus et artefacts de la vague 5

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'n4_|sft_natif|ocr_brut|tesseract|pdftoppm|pont' | grep -v grep | head -20; echo '---'; ls -lt tools/n4_multiseed.py tools/ocr_brut_diagnostic.py tools/mesurer_pont_ocr_campagne_brut.py 2>/dev/null; date", "description": "Check active processes and sc … [79 caractères tronqués]`

  ```
---
-rw-------. 1 stephane stephane  5129 18 déc 12:14 tools/mesurer_pont_ocr_campagne_brut.py
-rw-------. 1 stephane stephane 24029 18 déc 12:14 tools/n4_multiseed.py
ven 18 déc 2026 12:14:36 EST
  ```

### 🤖 Assistant

⏵ Attente de l'avancement N4.15, diagnostic OCR_VIDE et pont brut

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -30", "descri … [101 caractères tronqués]`

  ```
ven 18 déc 2026 12:15:11 EST
---
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Suivi de l'exécution des trois sous-agents de la vague 5

- **bash** `{"command": "sleep 20; date; ls -lt work/n4-multiseed work/n6-7-ocr-vide work/n6-7-pont-brut 2>/dev/null | head -35; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_multi|sft_natif|eval_split|ocr_brut|tesseract|mesurer_pont' | grep -v grep | head -15", "description": "Wait and check wave5 execution", "workd … [55 caractères tronqués]`

  ```
ven 18 déc 2026 12:15:40 EST
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
1948539       00:12  0.8 bash -c python3 - <<'PY' from PIL import Image import subprocess, os, time, tempfile, pathlib, hashlib P='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf' T='work/ocr/root/usr/bin/tesseract' env=dict(os.environ, TESSDATA_PREFIX=os.path.abspath('work/ocr/root/usr/share/tessdata')) def run(dpi, binar, psm, rot=0):     td=tempfile.mkdtemp()     t0=time.perf_counter()     subprocess.run(['pdftoppm','-f','1','-l','40','-r',str(dpi),'-png',P,td+'/p'],check=True,capture_output=True)     imgs=sorted(pathlib.Path(td).glob('p-*.png'), key=lambda x:int(x.stem.split('-')[-1]))     out=[]     for f in imgs:         im=Image.open(f)         if binar or rot:             im=im.convert('L')         if rot:             im=im.transpose({90:Image.Transpose.ROTATE_270,180:Image.Transpose.ROTATE_180,270:Image.Transpose.ROTATE_90}[rot])         if binar:             px=list(im.getdata()); bg=sorted(px)[len(px)//2]             bw=Image.new('L',im.size); bw.putdata([255 if abs(p-bg)<40 
… [727 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 5

- **bash** `{"command": "sleep 20; date; ls -lt work/n4-multiseed work/n6-7-pont-brut 2>/dev/null | head -25; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | … [209 caractères tronqués]`

  ```
ven 18 déc 2026 12:16:06 EST
---
1948539       00:39  0.2 bash -c python3 - <<'PY' from PIL import Image import subprocess, os, time, tempfile, pathlib, hashlib P='/home/stephane/Data13TB/stephane/GitHub/Biblio/collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf' T='work/ocr/root/usr/bin/tesseract' env=dict(os.environ, TESSDATA_PREFIX=os.path.abspath('work/ocr/root/usr/share/tessdata')) def run(dpi, binar, psm, rot=0):     td=tempfile.mkdtemp()     t0=time.perf_counter()     subprocess.run(['pdftoppm','-f','1','-l','40','-r',str(dpi),'-png',P,td+'/p'],check=True,capture_output=True)     imgs=sorted(pathlib.Path(td).glob('p-*.png'), key=lambda x:int(x.stem.split('-')[-1]))     out=[]     for f in imgs:         im=Image.open(f)         if binar or rot:             im=im.convert('L')         if rot:             im=im.transpose({90:Image.Transpose.ROTATE_270,180:Image.Transpose.ROTATE_180,270:Image.Transpose.ROTATE_90}[rot])         if binar:             px=list(im.getdata()); bg=sorted(px)[len(px)//2]             bw=Image.new('L',im.size); bw.putdata([255 if abs(p-bg)<40 else 0 for p in px])             im=bw         q=str(f)+'.x.png'; im.save(q)   
… [773 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 5 (N4.15, pont, diagnostic)

- **bash** `{"command": "sleep 25; date; ls -lt work/n4-multiseed work/n6-7-pont-brut 2>/dev/null | head -20; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | … [209 caractères tronqués]`

  ```
ven 18 déc 2026 12:16:43 EST
work/n4-multiseed:
total 4
drwxr-xr-x. 1 stephane stephane   18 18 déc 12:16 seed3
-rw-r--r--. 1 stephane stephane    0 18 déc 12:16 run-tout.log
-rw-r--r--. 1 stephane stephane 2780 18 déc 12:16 preregistrement.md
---
1949141       00:43 99.9 python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json
1949723       00:06  1.5 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       00:06  149 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
  ```

### 🤖 Assistant

⏵ Attente des résultats N4.15 et pont OCR brut

- **bash** `{"command": "sleep 30; date; ls -lt work/n4-multiseed work/n6-7-pont-brut work/n6-7-ocr-vide 2>/dev/null | head -30; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md reports/rapport-n6-7-pont-campagne-brut.md 2>/dev/null", "descri … [102 caractères tronqués]`

  ```
ven 18 déc 2026 12:17:19 EST
work/n4-multiseed:
total 8
-rw-r--r--. 1 stephane stephane  334 18 déc 12:17 run-tout.log
drwxr-xr-x. 1 stephane stephane   18 18 déc 12:16 seed3
-rw-r--r--. 1 stephane stephane 2780 18 déc 12:16 preregistrement.md

work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
---
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente de la progression multi-seed et du pont

- **bash** `{"command": "sleep 30; date; tail -5 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -lt work/n4-multiseed | head -15; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-pont-campagne-brut.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/n … [248 caractères tronqués]`

  ```
ven 18 déc 2026 12:17:55 EST
[seed 3] pas 700 · perte 0.0098
[seed 3] pas 800 · perte 0.0011
{"seed": 3, "sortie": "work/n4-multiseed/seed3/q28-seed3.pt", "sha256": "f8794bc288cf4c48cd4a8379fd237e1268509e1358a51d5f34c6ba1de51a4b02"}
[seed 4] pas 100 · perte 0.0368
[seed 4] pas 200 · perte 0.0466
---
total 8
-rw-r--r--. 1 stephane stephane  639 18 déc 12:17 run-tout.log
drwxr-xr-x. 1 stephane stephane   18 18 déc 12:17 seed4
drwxr-xr-x. 1 stephane stephane   72 18 déc 12:17 seed3
-rw-r--r--. 1 stephane stephane 2780 18 déc 12:16 preregistrement.md
---
1949723       01:17  0.1 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       01:17  103 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
  ```

### 🤖 Assistant

⏵ Attente des rapports N4.15 et pont OCR brut

- **bash** `{"command": "sleep 30; date; tail -4 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-pont-campagne-brut.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; ls -lt work/n6-7-pont-brut work/n6-7-ocr-vid … [141 caractères tronqués]`

  ```
ven 18 déc 2026 12:18:30 EST
[seed 4] pas 500 · perte 0.0040
[seed 4] pas 600 · perte 0.0011
[seed 4] pas 700 · perte 0.0098
[seed 4] pas 800 · perte 0.0010
---
-rw-------. 1 stephane stephane 9407 2026-12-18 12:18 reports/rapport-n6-7-pont-campagne-brut.md
work/n6-7-ocr-vide:
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
  ```

### 🤖 Assistant

⏵ Lecture du verdict du pont V14 sur les textes bruts de campagne

- **bash** `{"command": "sed -n '1,20p' reports/rapport-n6-7-pont-campagne-brut.md", "description": "Read OCR raw campaign bridge verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Pont dhātu × V14 sur les 75 textes OCR bruts de la campagne — 0,4753 contre 0,1520 (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-18** — mesure inédite sur les **75 textes OCR bruts** de la campagne (`work/n6-7-ocr-brut-campagne/*.txt`), roadmap **N6.7** ; aucun fichier existant modifié, aucun commit.
> **Chiffre** : pool des **75 textes** = **4 355 observables, 2 070 succès, taux 0,4753** ; nul table **0,1520**, **p 0,0001** (10 000 tirages, graine 20261203) ; comparaison : **−0,17 pt** vs termes top-600 (0,4770 / 0,1529), **−0,95 pt** vs 76 contenus uniques (0,4848 / 0,1512), **−7,28 pts** vs pool CEGEP brut (0,5481 / 0,1649) ; **59/75** textes ont ≥ 1 observable, **16/75** aucun.
> **Mesure** : `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → `[pool 75] 4355 observables, 2070 succes, taux 0.4753` ; `[controle table_permutee] nul 0.152 p 0.0001 tirages 10000` ; `[duree] 53.04 s` ; JSON strict 100 117 o (`allow_nan=False`) ; `python3 tools/tests/test_pont_ocr_campagne_brut.py` → **3 tests, 0,15 s, OK**.
> **Dispositif** : imports de `tools/dhatu_v14_fr.py` (`ATOMES`, `GRAINE`, `LIMITE`, `N_PERM`, `controle_constante`, empreintes) et `
… [3822 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration du pont V14 sur les 75 textes bruts (N6.7)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"([campagne](../../reports/rapp … [1731 caractères tronqués]`

  ```
en-cours · 1811 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
49 - **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **
80 - **A6.2 — flux, routage et quantification (17–18/12).** Flu
51 - **N1 neural — naturel 10× (17/12).** 45 000 paires, 1 000 
53 - **N1 surface, adaptateur, décodages (17–18/12).** Projecti
55 - **N2 — porte re-pinnée, palier 1 v4 (17/12).** Porte sur `
68 - **N4 / N6 / N6.7 (15–17/12).** N4.9 inédites 9/20 exact, N
60 - **N4.11–N4.14 — consignes courtes (18/12).** 8 règles couv
74 - **N6.6f v14 — pièces 1–3 (18/12).** Checkpoint MLP torch s
45 - **R / D / décisions (17/12).** J4 41/46 désaccords, Panini
35 - **Pilotage (18/12).** Roadmap découpée en pages A/B/N/R ;
  ```

### 👤 Utilisateur

Agent f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69 sent a message: 
N6.7 — pont dhātu×V14 mesuré sur les 75 textes OCR bruts de la campagne (work/n6-7-ocr-brut-campagne/*.txt) avec le protocole exact du pont FR, par import de tools/dhatu_v14_fr.py et tools/mesurer_pont_ocr_fr.py, sans modifier aucun fichier existant.
Chiffre : pool 75 textes = 4 355 observables, 2 070 succès, taux 0,4753 ; nul table 0,1520, p 0,0001 (10 000 tirages, graine 20261203). Comparaisons : −0,17 pt vs termes top-600 (0,4770/0,1529), −0,95 pt vs 76 uniques (0,4848/0,1512), −7,28 pts vs CEGEP brut (0,5481/0,1649). Population : 75 .txt non vides (0 vide/exclu), 25 tronqués à 40 000 car. (1 247 458 / 2 650 025 car.), 59/75 avec ≥1 observable, 16/75 sans ; refus nommé OCR_VIDE id 4167db004ad76d13 (001.0 f1556658616.pdf, 40 p.) sans .txt.
Contrôles pool (10 000 tirages) : table 0,1520 p 0,0001 ; atomes mélangés 0,1676 p 0,0001 ; listes mélangées 0,1553 p 0,0001 ; listes échangées 0,1543 p 0,0005 ; constante ∃→LOCATE 0,1871 ; meilleur dhātu constant COMM 0,2512. Par document : table 10 000 tirages + constante pour les 59 observables (31/59 p≤0,05 non corrigé).
Mesure : `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → taux 0,4753, durée 53,04 s, JSON strict 100 117 o (allow_nan=False). Test : `python3 tools/tests/test_pont_ocr_campagne_brut.py` → 3 tests, 0,15 s, OK.
Fichiers créés : tools/mesurer_pont_ocr_campagne_brut.py ; tools/tests/test_pont_ocr_campagne_brut.py ; reports/rapport-n6-7-pont-campagne-brut.md ; reports/n6-7-pont-campagne-brut.json. Aucun commit, aucun git add, work/n6-7-pont-brut/ non créé (cache inutile).
Limites : le pont ne valide pas le sens (sac de mots), projection apprise, listes FRANCAIS petites (128 mots uniques/132 entrées), ré-OCR ≠ original, troncature 40k, langue fra non revérifiée, p conditionnel à la table déclarée, sensibilité clés normalisées non recalculée ici. Prochaine action : intégrer 0,4753 comme référence brute N6.7, statuer sur 4167db004ad76d13 (OCR_VIDE) et clore N6.7. Blocage : aucun (refus nommé).
Ligne en-cours (≤60 mots) : « N6.7 — Pont dhātu×V14 sur les 75 textes OCR bruts de campagne (tools/mesurer_pont_ocr_campagne_brut.py) : 4 355 observables, taux 0,4753 vs nul table 0,1520 (p 0,0001, 10 000 tirages) ; comparé à 0,4770 termes top-600 et 0,5481 CEGEP ; refus OCR_VIDE 4167db004ad76d13 nommé ; test 3/3 OK. »

### 🤖 Assistant

⏵ Point sur N4.15 et le diagnostic OCR_VIDE

- **bash** `{"command": "date; tail -6 work/n4-multiseed/run-tout.log 2>/dev/null; ls -lt work/n4-multiseed | head -12; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; ls -lt work/n6-7-ocr-vide 2>/dev/null | head -12; ps -eo pid … [229 caractères tronqués]`

  ```
ven 18 déc 2026 12:18:51 EST
[seed 4] pas 600 · perte 0.0011
[seed 4] pas 700 · perte 0.0098
[seed 4] pas 800 · perte 0.0010
{"seed": 4, "sortie": "work/n4-multiseed/seed4/q28-seed4.pt", "sha256": "7b561cb7f094a56e27eebe92e2d46f726cbed9da63a765f3f78ab2688285f71a"}
[seed 5] pas 100 · perte 0.0118
[seed 5] pas 200 · perte 0.0541
total 8
-rw-r--r--. 1 stephane stephane 1043 18 déc 12:18 run-tout.log
drwxr-xr-x. 1 stephane stephane   18 18 déc 12:18 seed5
drwxr-xr-x. 1 stephane stephane   72 18 déc 12:18 seed4
drwxr-xr-x. 1 stephane stephane   72 18 déc 12:17 seed3
-rw-r--r--. 1 stephane stephane 2780 18 déc 12:16 preregistrement.md
---
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
1949723       02:13  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       02:13  102 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
  ```

### 🤖 Assistant

⏵ Attente des résultats N4.15 et diagnostic OCR

- **bash** `{"command": "sleep 30; date; tail -4 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; ls -lt work/n6-7-ocr-vide 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E ' … [175 caractères tronqués]`

  ```
ven 18 déc 2026 12:19:27 EST
[seed 5] pas 500 · perte 0.2859
[seed 5] pas 600 · perte 0.0147
[seed 5] pas 700 · perte 0.0391
[seed 5] pas 800 · perte 0.0189
---
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
1949723       02:49  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       02:49  101 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
  ```

### 👤 Utilisateur

Background subagent f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 75 textes OCR bruts de campagne : 4 355 observables, 2 070 succès, taux 0,4753 (pool) ; 59/75 textes avec ≥1 observable, 16 sans, 25 tronqués à 40 000 car. ; comparaisons : −0,17 pt vs termes top-600 (0,4770), −0,95 pt vs 76 uniques (0,4848), −7,28 pts vs CEGEP brut (0,5481).
2. fichiers — tools/mesurer_pont_ocr_campagne_brut.py ; tools/tests/test_pont_ocr_campagne_brut.py ; reports/rapport-n6-7-pont-campagne-brut.md ; reports/n6-7-pont-campagne-brut.json (100 117 o) ; aucun fichier existant modifié.
3. mesure — `python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json` → 4 355 obs, 2 070 succès, taux 0,4753, couverture 0,0364, 53,04 s ; `python3 tools/tests/test_pont_ocr_campagne_brut.py` → 3 tests, 0,15 s, OK.
4. contrôle négatif — 10 000 tirages, graine 20261203 : table permutée 0,1520 (p 0,0001), atomes mélangés 0,1676 (p 0,0001), listes mélangées 0,1553 (p 0,0001), listes échangées 0,1543 (p 0,0005), atome constant 0,1871, meilleur dhātu constant 0,2512 : tous échouent sous 0,4753.
5. ce qui pourrait le rendre faux — projection apprise (ridge), listes FRANÇAIS petites (128 mots uniques), sac de mots (le pont ne valide pas le sens), ré-OCR ≠ original sans WER, troncature 25/75 docs (47 % des caractères), 16/75 sans observable et langue `fra` héritée non revérifiée, p par document non corrigées, p conditionnel à la table déclarée.
6. limites — non testés : cosinus/vecteur global 7 dims, direction inverse, ordre/syntaxe/sens, fidélité OCR/WER, sensibilité clés normalisées sur ces 75 textes, comparaison anglaise recalculée ; refus `OCR_VIDE` id 4167db004ad76d13 (`001.0 f1556658616.pdf`, 40 p.) sans `.txt`.
7. prochaine action — intégrer 0,4753 comme référence brute N6.7, statuer sur le refus `OCR_VIDE` 4167db004ad76d13 puis clore N6.7.
8. diff d'état — en-cours : « N6.7 — Pont dhātu×V14 sur les 75 textes OCR bruts de campagne (tools/mesurer_pont_ocr_campagne_brut.py) : 4 355 observables, taux 0,4753 vs nul table 0,1520 (p 0,0001, 10 000 tirages) ; comparé à 0,4770 termes top-600 et 0,5481 CEGEP ; refus OCR_VIDE 4167db004ad76d13 nommé ; test 3/3 OK. »
9. commit — aucun (aucun git add).
10. blocage — aucun (refus nommé `OCR_VIDE`, id 4167db004ad76d13).

### 🤖 Assistant

⏵ Vérification du statut du sous-agent diagnostic OCR_VIDE

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [inactive] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [inactive] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [inactive] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
1675720e-7cd5-4e00-be86-ecf52ac8c8cf [inactive] — N6.7 OCR brut échantillon
778e3881-ad18-4228-9a49-dc9ad5c4a5c9 [inactive] — A6.2 flux int6/int4 (incrémental)
a619f656-2491-44a5-ac0a-d1fb07c00e6a [inactive] — N4.13 diacritiques augmentation
4d47d0b0-17d9-41f5-a045-508e97833420 [inactive] — N6.6f proxy v14 complet
a
… [472 caractères tronqués]
  ```

- **bash** `{"command": "date; ls -lt work/n6-7-ocr-vide 2>/dev/null | head -15; ls -l tools/ocr_brut_diagnostic.py 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'ocr_brut_diag|tesseract|pdftoppm|python3 -' | grep -v grep | head -10", "description": "Check OCR diagnostic agent status", "workdir": "/home/step … [39 caractères tronqués]`

  ```
ven 18 déc 2026 12:19:31 EST
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
-rw-------. 1 stephane stephane 21629 18 déc 12:19 tools/ocr_brut_diagnostic.py
  ```

### 🤖 Assistant

⏵ Attente des résultats N4.15 et du diagnostic OCR_VIDE

- **bash** `{"command": "sleep 30; date; tail -4 work/n4-multiseed/run-tout.log 2>/dev/null; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-vide 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E ' … [211 caractères tronqués]`

  ```
ven 18 déc 2026 12:20:05 EST
[seed 5] pas 700 · perte 0.0391
[seed 5] pas 800 · perte 0.0189
{"seed": 5, "sortie": "work/n4-multiseed/seed5/q28-seed5.pt", "sha256": "a4186a8f051874d42286fab847422abab0af0db07b93e684ec9d291191e972a8"}
{"seed": 3, "e80": "72/80", "e160": "144/160"}
---
total 0
drwxr-xr-x. 1 stephane stephane 390 18 déc 12:11 rendu
1949723       03:28  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       03:28 84.3 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
1954073       00:11  137 /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-multiseed/seed4/q28-seed4.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-multiseed/seed4/eval_seed4.json
  ```

### 🤖 Assistant

⏵ Attente de l'évaluation N4.15 et du diagnostic OCR

- **bash** `{"command": "sleep 30; date; tail -5 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; ls -lt work/n6-7-ocr-vide 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E ' … [191 caractères tronqués]`

  ```
ven 18 déc 2026 12:20:39 EST
[seed 5] pas 700 · perte 0.0391
[seed 5] pas 800 · perte 0.0189
{"seed": 5, "sortie": "work/n4-multiseed/seed5/q28-seed5.pt", "sha256": "a4186a8f051874d42286fab847422abab0af0db07b93e684ec9d291191e972a8"}
{"seed": 3, "e80": "72/80", "e160": "144/160"}
{"seed": 4, "e80": "77/80", "e160": "148/160"}
---
total 0
drwxr-xr-x. 1 stephane stephane 2520 18 déc 12:20 essais
drwxr-xr-x. 1 stephane stephane  112 18 déc 12:20 rendu
1949723       04:02  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       04:02 72.4 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
1954326       00:26  5.5 python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json
1954368       00:22  113 /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-multiseed/seed5/q28-seed5.pt --device cuda --jeu tenus_canonique=work/n4-couvert
… [375 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des résultats finaux N4.15 et diagnostic OCR

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; tail -4 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-vide | head -10", "description": "Wait and check final two reports … [64 caractères tronqués]`

  ```
ven 18 déc 2026 12:21:02 EST
{"seed": 5, "e80": "75/80", "e160": "142/160"}
[seed 3] pas 100 · perte 0.0268
[seed 3] pas 200 · perte 0.0268
[seed 3] pas 300 · perte 0.0091
---
total 0
drwxr-xr-x. 1 stephane stephane 3670 18 déc 12:20 essais
drwxr-xr-x. 1 stephane stephane  112 18 déc 12:20 rendu
  ```

### 🤖 Assistant

⏵ Attente de la finalisation des deux sous-agents

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; tail -5 work/n4-multiseed/run-tout.log 2>/dev/null; echo '---'; ls -lt work/n6-7-ocr-vide | head -8; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_multi|eval … [169 caractères tronqués]`

  ```
ven 18 déc 2026 12:21:30 EST
[seed 3] pas 300 · perte 0.0091
[seed 3] pas 400 · perte 0.0077
[seed 3] pas 500 · perte 0.0021
[seed 3] pas 600 · perte 0.0080
[seed 3] pas 700 · perte 0.0098
---
total 0
drwxr-xr-x. 1 stephane stephane 3670 18 déc 12:20 essais
drwxr-xr-x. 1 stephane stephane  112 18 déc 12:20 rendu
1949723       04:53  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       04:53 76.6 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
  ```

### 🤖 Assistant

⏵ Point sur N4.15 et le diagnostic OCR_VIDE

- **bash** `{"command": "sleep 30; date; tail -5 work/n4-multiseed/run-tout.log 2>/dev/null; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md reports/rapport-n6-7-ocr-vide-diagnostic.md 2>/dev/null; echo '---'; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_multi|eval_split|ocr_brut_diag|tesseract' | gre … [167 caractères tronqués]`

  ```
ven 18 déc 2026 12:22:06 EST
[seed 3] pas 400 · perte 0.0077
[seed 3] pas 500 · perte 0.0021
[seed 3] pas 600 · perte 0.0080
[seed 3] pas 700 · perte 0.0098
[seed 3] pas 800 · perte 0.0011
-rw-------. 1 stephane stephane 8389 2026-12-18 12:21 reports/rapport-n6-7-ocr-vide-diagnostic.md
---
1949723       05:29  0.0 bash -c PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout 2>&1 | tee work/n4-multiseed/run-tout.log
1949730       05:29 72.3 /home/stephane/gpu-env/bin/python tools/n4_multiseed.py --etape tout
total 0
drwxr-xr-x. 1 stephane stephane 3670 18 déc 12:20 essais
drwxr-xr-x. 1 stephane stephane  112 18 déc 12:20 rendu
  ```

### 🤖 Assistant

⏵ Lecture du verdict diagnostic OCR_VIDE

- **bash** `{"command": "sed -n '1,22p' reports/rapport-n6-7-ocr-vide-diagnostic.md", "description": "Read OCR_VIDE diagnostic verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Diagnostic N6.7 du refus `OCR_VIDE` — id `4167db004ad76d13` : PDF vectoriel sans texte, refus confirmé

> **Statut** : ✅ **diagnostic mesuré le 2026-12-18** — verdict `OCR_VIDE_confirme_pdf_vectoriel_sans_texte` ; `tools/ocr_brut.py`, `tools/ocr_brut_campagne.py` et `work/n6-7-ocr-brut-campagne/` intacts ; aucun commit.
> **Chiffre** : **0 prétraitement réussi / 10 essais** sur pages 1–5 ; meilleur `gris_300_psm6` = **30 caractères utiles** (**6,0 /page**) contre seuil **50 /page** (250 pour 5 pages) ; vérification sur les 40 pages de la campagne : `brut_150` reproduit **53 caractères bruts / 20 utiles** (sha campagne `fb7d8618fe3123eb`), meilleur **243 utiles / 40 pages = 6,075 /page** (seuil 2 000) ; PDF : **3 689 pages** (pas 40), 27×27 pt, **0 police, 0 image, 0 opérateur texte, 0 texte embarqué** ; rejeu **identique 1/1** (`232915b1ddd3ef51`), durée totale **32,388 s**.
> **Mesure** : `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `OK id=4167db004ad76d13 pages_pdf=3689 essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true
… [3957 caractères tronqués]
  ```

### 👤 Utilisateur

Agent 201e7664-6c13-43ee-a2d1-664215684df7 sent a message: 
Diagnostic N6.7 du refus OCR_VIDE (id 4167db004ad76d13) terminé. Verdict : refus confirmé et diagnostiqué — le PDF est vectoriel sans texte (3689 pages 27×27 pt, 0 police, 0 image, 0 opérateur texte Tj/TJ/BT, 0 texte embarqué), pas un scan ; le champ pages=40 du JSONL est le plafond de campagne. 10 prétraitements testés sur pages 1–5 (150/200/300/600 dpi, gris, binarisation médiane, rotations 90/180/270, psm 6/10) : meilleur gris_300_psm6 = 30 caractères utiles = 6,0/page contre seuil 50/page (250/5p). Vérification bornée sur les 40 pages de campagne : brut_150 reproduit 53 caractères bruts / 20 utiles (sha campagne fb7d8618fe3123eb), meilleur 243 utiles / 40 pages = 6,075/page (seuil 2000, 12,2 %), surtout du bruit OCR + libellés d'icônes (COOL, FREE, NEW, SOS, UP!, OK, VS). Rejeu identique 1/1 (sha 232915b1ddd3ef51…), durée totale 32,388 s. Contrôle négatif PDF vide 1 page → refus nommé OCR_VIDE, 0 .txt écrit ; id absent → DOCUMENT_INTROUVABLE. 9 tests, 0,605 s, OK. Fichiers créés uniquement : tools/ocr_brut_diagnostic.py, tools/tests/test_ocr_brut_diagnostic.py, reports/rapport-n6-7-ocr-vide-diagnostic.md, reports/n6-7-ocr-vide-diagnostic.json, work/n6-7-ocr-vide/. Aucun fichier interdit modifié, aucun commit/git add. Prochaine action : classer ce PDF comme non textuel hors OCR et clore N6.7 ; ne pas OCRiser les 3689 pages.

### 🤖 Assistant

⏵ Intégration du diagnostic OCR_VIDE et clôture N6.7 dans les documents

- **bash** `{"command": "grep -rn \"N6.7.*texte brut\\|texte brut OCR\\|N6.7\" docs/pilotage/roadmap.md docs/pilotage/roadmap-n-natif.md docs/pilotage/manques.md docs/pilotage/en-cours.md | head -30; echo '---'; wc -w reports/README.md", "description": "Locate N6.7 mentions for closure updates", "workdir": "/ho … [46 caractères tronqués]`

  ```
docs/pilotage/roadmap.md:55:| **[N — le natif](roadmap-n-natif.md)** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | N6.1/N6.2/N6.3/N6.6f mesurés (preuve Python+Rust **42/42**, `porte-rsn` 12 cas, cargo 174) ; **N2** : fenêtre 1 024 2,4759/2,4373, porte propre **2,6835** (manque 0,1835), palier 1 v4 **non validé** ; **N4.9** 9/20, **N4.10** 0/20 ; **N4.11** **73/80 exact (91,25 %)** sur mots tenus (8 règles), **N4.12 robuste** (34 M 66/80, 1 200 pas 70/80), règle inédite zéro-shot 0/98 ; **N1 neural naturel 10× 13/61 (21,31 %) F1 0,474** (seuil non atteint, N1 classique reste défaut) ; **N1 rôles** négatif (8/61 vs 9/61) ; N6.7 OCR FR 0,477 ; **N5 gelé** | **N1 neural** : corpus + objectif contrastif ; **N2** : reste 0,1835 ; **N6.6f** v14 pièces (checkpoint sérialisé, sous lexique) ; **N6.7** texte brut OCR ; **N4.12** robustesse en cours |
docs/pilotage/roadmap.md:82:   Python+Rust 42/42, v14 checkpoint sérialisé ; N6.7 OCR FR 0,477 ; N5 gelé jusqu'au verdict de R11.
docs/pilotage/roadmap-n-natif.md:5:> conçus pour Drave. **N6.6f** preuve Python+Rust **42/42** et **N6.7** OCR FR 0,477 sont mesurés ;
docs/pilotage/roadmap-n-natif.md:7:> v4 non validé)
… [5032 caractères tronqués]
  ```

### 👤 Utilisateur

Background subagent 201e7664-6c13-43ee-a2d1-664215684df7 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 0/10 prétraitements réussis ; meilleur `gris_300_psm6` = 6,0 car. utiles/page (seuil 50) sur 1–5, 6,075 sur 40 pages ; PDF vectoriel 3 689 p. (27×27 pt, 0 police/image/opérateur texte), refus `OCR_VIDE` confirmé.
2. fichiers — `tools/ocr_brut_diagnostic.py` ; `tools/tests/test_ocr_brut_diagnostic.py` ; `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; `reports/n6-7-ocr-vide-diagnostic.json` ; `work/n6-7-ocr-vide/`.
3. mesure — `python3 tools/ocr_brut_diagnostic.py --id 4167db004ad76d13 --pages 5 --pages-verification 40 --sortie work/n6-7-ocr-vide --json reports/n6-7-ocr-vide-diagnostic.json` → `essais=10 meilleur=gris_300_psm6 utiles_par_page=6.0 reussi=false rejeu_identique=true negatif_ok=true duree_s=32.388` ; 9 tests, 0,605 s, OK.
4. contrôle négatif — PDF vide 1 page → refus nommé `OCR_VIDE`, 0 caractère, 0 `.txt` écrit (`fichier_txt_ecrit=false`) ; id absent `0000000000000000` → `DOCUMENT_INTROUVABLE` ; aucun succès silencieux.
5. ce qui pourrait le rendre faux — échantillon borné 1–40/3 689 pages ; autres psm/seuils non testés ; seuil 50 car./page conventionnel ; bruit OCR et sensibilité au rééchantillonnage/version ; `pages: 40` du JSONL = plafond de campagne, pas 3 689.
6. limites — pas d'OCR des 3 689 pages (extrapolation ≈ 861 s ≈ 14 min) ; pas de test exhaustif psm/binarisation ; pas de vérification visuelle par le modèle ; pas de rejeu inter-version tesseract/poppler.
7. prochaine action — classer ce PDF comme non textuel (icônes/emoji vectoriels) hors OCR et clore N6.7 ; ne pas OCRiser les 3 689 pages.
8. diff d'état — N6.7 : refus `OCR_VIDE` de `4167db004ad76d13` confirmé — PDF vectoriel sans texte (3 689 p., 27×27 pt, 0 police/image/texte) ; 10 prétraitements ≤ 6,075 car. utiles/page (seuil 50) ; fiche `reports/rapport-n6-7-ocr-vide-diagnostic.md` ; prochaine action : classer non textuel et clore N6.7.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Intégration de la clôture N6.7 (diagnostic PDF vectoriel) dans tous les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"**N6.6f** preuve Python+Rust … [4115 caractères tronqués]`

  ```
en-cours · 1810 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2785 reports/README.md
  ```

### 🤖 Assistant

⏵ Point sur N4.15 (multi-seed) et préparation de la clôture

- **bash** `{"command": "date; tail -8 work/n4-multiseed/run-tout.log 2>/dev/null; ls -l --time-style=long-iso reports/rapport-n4-15-multiseed.md 2>/dev/null; echo '---'; ls -lt work/n4-multiseed | head -15; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_multi|sft_natif|eval_split' | grep -v grep | head -6", "descript … [102 caractères tronqués]`

  ```
ven 18 déc 2026 12:22:40 EST
[seed 3] pas 300 · perte 0.0091
[seed 3] pas 400 · perte 0.0077
[seed 3] pas 500 · perte 0.0021
[seed 3] pas 600 · perte 0.0080
[seed 3] pas 700 · perte 0.0098
[seed 3] pas 800 · perte 0.0011
{"determinisme_ok": true, "etats_identiques": true, "eval_identique": true}
{"verdict": {"code": "POSITIF_N4_15_MULTISEED_5SEEDS", "positif": true, "negatif_nomme": null, "libelle": "POSITIF_N4_15_MULTISEED_5SEEDS : 5 seeds >= 64/80, moyenne E80 75.00/80 (ecart-type 2.55)", "critere": "rapporter moyenne/ecart-type/min/max de l'exact E80 et E160 sur 5 seeds, sans seuil sur la moyenne ; negatif nomme NEGATIF_N4_15_SEED_SOUS_64 si un seed < 64/80 ; base q28 0/80, fuite 0, determinisme et JSON strict", "exact_n_e80_par_seed": {"1": 78, "2": 73, "3": 72, "4": 77, "5": 75}, "moyenne_e80": 75.0, "ecart_type_e80": 2.54951, "seuil_exact_n": 64, "n_e80": 80, "seeds_sous_seuil": [], "base_exact_n": 0, "base_n": 80, "fuite_occurrences": 0, "determinisme_ok": true, "json_strict_ok": true}, "ligne_en_cours": "N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80,
… [554 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du verdict N4.15 multi-seed

- **bash** `{"command": "sed -n '1,18p' reports/rapport-n4-15-multiseed.md", "description": "Read N4.15 multi-seed verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14

**Fiche verdict**
- **Chiffre** : exact(E80) moyenne = **75.00/80** (93.75 %), écart-type (échantillon) 2.55, min 72/80, max 78/80 ; exact(E160) moyenne = 146.60/160 (91.62 %), écart-type 4.22, min 142/160, max 153/160 ; verdict `POSITIF_N4_15_MULTISEED_5SEEDS`.
- **Mesure** : seeds 1 (N4.13) et 2 (N4.14) réutilisés ; seeds 3, 4, 5 entraînés et évalués ici ; `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; GPU 1.
- **Dispositif** : `work/n4-diacritiques/corpus_train_augmente.jsonl` (1264 paires), init `work/nuit-26-11/q28.pt`, 800 pas, lot 4, lr 1e-4, terminateur `\n`, E80 80 paires / E160 160 paires via `work/n4-sft-142m/eval_split.py` (greedy 32 octets).
- **Contrôle négatif** : base q28 = 0/80 sur E80 (0/160 sur E160) ; fuite mots tenus = 0 ; rejeu déterministe seed 3 : poids identiques=True, sorties identiques=True ; JSON strict ok=True.
- **Ce qui pourrait le rendre faux** : 5 seeds seulement, seeds 1/2 réutilisés avec couples RNG différents (1/0 et 2/2), variance résiduelle d'optimisation, E80 = 80 paires (±1 exemple = ±1,25 point), un seul corpus et un seul jeu d'hyperparamètres.

## 1
… [630 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de N4.15 (multi-seed 5 seeds) dans les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/backlog/N4-usage-sft.md',[\n(\"([fiche](../../../reports … [2735 caractères tronqués]`

  ```
MISS docs/pilotage/backlog/N4-usage-sft.md ou **multi-seed** ; la robustesse 34 M/1 200 pas (N4.12 : 66/80, 70/80
  en-cours · 1826 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2792 reports/README.md
  ```

### 🤖 Assistant

⏵ Vérification de la prochaine action N4 à corriger

- **bash** `{"command": "grep -n \"Prochaine action\" -A3 docs/pilotage/backlog/N4-usage-sft.md", "description": "Read N4 fiche next action line", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
31:## Prochaine action
32-
33:**N4.11 (18/12)** : la couverture des 8 règles + split par données (mots tenus) passe la porte **73/80 exact (91,25 %)** ; les contrôles négatifs échouent comme pré-enregistré ; le zéro-shot de règle inédite reste **0/20 / 0/98** (N4.10) ([fiche](../../../reports/rapport-n4-11-couverture-regles.md)). **N4.12 (18/12) — robustesse** : contrôle capacité **34 M** 800 pas **66/80 exact (82,50 %)** ; stabilité **142 M à 1 200 pas** **70/80 exact (87,50 %)** ; base q28 et base 34 M **0/80** ; les deux bras tiennent la porte ≥80 % ([fiche](../../../reports/rapport-n4-12-robustesse.md)). **N4.13 (18/12) — diacritiques** : ajout de 30 mots accentués (hors vus/tenus, fuite 0) au corpus N4.11 : **78/80 exact (97,50 %)** sur E80 (vs 73/80), E160 153/160 ; base 0/80 ; restent 2 échecs sur `île` (`î` absent des 30 mots) ([fiche](../../../reports/rapport-n4-13-diacritiques.md)). **N4.14 (18/12) — second seed** : seed=2 sur le corpus N4.13 : **73/80 exact (91,25 %)** sur E80, E160 146/160 ; porte ≥80 % tenue (écart 5 items vs seed 1 : 78/80) ([fiche](../../../reports/rapport-n4-14-seed2.md)). **N4.15 (18/12) — multi-seed 5 seeds** : E80 moyenne **75,00/80 (93,75 %)** ±
… [446 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de la prochaine action N4 (N4.15 inclus)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/backlog/N4-usage-sft.md'); t=p.read_text()\nold=\"Prochaine action : **R31** (restitution) ou multi-seed ; la robustesse 34 M/1 200 pas (N4.12 : 66/80, 70/80), l'augmentation diacritique (N4.13 : 78/80, `î` en échec) et le  … [681 caractères tronqués]`

  ```
ven 18 déc 2026 12:23:07 EST
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/pilotage/roadmap.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/README.md
 M reports/rapport-a6.2-int4-robustesse.md
 M tools/a62_flux_int6.py
?? journal/sessions/201e7664-6c13-43ee-a2d1-664215684df7/
?? journal/sessions/a1627dff-05ac-4792-9bb8-06ede2e6c098/
?? journal/sessions/f1d0f1e3-3762-4cbb-8e6f-f6be6f1c6d69/
?? reports/n6-7-ocr-vide-diagnostic.json
?? reports/n6-7-pont-campagne-brut.json
?? reports/rapport-n4-15-multiseed.md
?? reports/rapport-n6-7-ocr-vide-diagnostic.md
?? reports/rapport-n6-7-pont-campagne-brut.md
?? reports/resultats-n4-15-multiseed.json
?? tools/mesurer_pont_ocr_campagne_brut.py
?? tools/n4_multiseed.py
?? tools/ocr_brut_diagnostic.py
?? tools/tests/test_n4_multiseed.py
?? tools/tests/test_ocr_brut_diagnostic.py
?? tools/tests/test_pont_ocr_campagne_brut.py
  ```

### 👤 Utilisateur

Agent a1627dff-05ac-4792-9bb8-06ede2e6c098 sent a message: 
N4.15 multi-seed terminé (GPU 1, aucun fichier existant modifié, aucun commit/git add).

RÉSULTAT — 5 seeds (1/2 réutilisés N4.13/N4.14 ; 3/4/5 entraînés+évalués par tools/n4_multiseed.py) :
- E80 exact par seed : 1=78/80, 2=73/80, 3=72/80, 4=77/80, 5=75/80 -> moyenne 75.00/80 (93.75 %), écart-type échantillon 2.55 (population 2.28), min 72/80, max 78/80.
- E160 exact par seed : 1=153/160, 2=146/160, 3=144/160, 4=148/160, 5=142/160 -> moyenne 146.60/160 (91.62 %), écart-type 4.22 (population 3.77), min 142/160, max 153/160.
- Par règle E80 (moyenne/10, min–max) : repete 9.80 (9–10), maj 9.00 (9–9), min 8.60 (8–9), deux 9.40 (9–10), parentheses 9.80 (9–10), guillemets 9.60 (9–10), crochets 9.40 (9–10), trois_fois 9.40 (9–10). E160 règle : repete 19.0, maj 17.8, min 17.6, deux 17.8, parentheses 19.4, guillemets 19.0, crochets 18.6, trois_fois 17.4 (sur 20).
- Verdict pré-enregistré : POSITIF_N4_15_MULTISEED_5SEEDS — aucun seed sous 64/80 (seeds_sous_seuil=[]) ; critère descriptif sans nouveau seuil sur la moyenne.
- Contrôles : base q28 0/80 et 0/160 (réutilisée), fuite mots tenus 0 occurrence / 1264 paires, rejeu déterministe seed 3 : poids identiques=True, sha256 checkpoint identiques=True, sorties E80/E160 identiques=True, JSON strict ok=True (allow_nan=False, refus NaN/Infinity).
- Tests : `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py` -> 9 passed.
- Commande mesure : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout`.
- Fichiers créés : tools/n4_multiseed.py, tools/tests/test_n4_multiseed.py, reports/rapport-n4-15-multiseed.md, reports/resultats-n4-15-multiseed.json, work/n4-multiseed/ (prereg, checkpoints seeds 3-5, logs, evals, determinisme/rejeu.json). Aucun fichier existant modifié, commit aucun, blocage aucun.
- Ligne en-cours (38 mots) : N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.

### 👤 Utilisateur

Background subagent a1627dff-05ac-4792-9bb8-06ede2e6c098 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 5 seeds E80 exact 78,73,72,77,75/80 → moyenne 75,00/80 (93,75 %), écart-type 2,55, min 72, max 78 ; E160 153,146,144,148,142/160 → moyenne 146,60/160 (91,62 %), écart-type 4,22, min 142, max 153 ; par règle E80 8,60/10 (min) à 9,80/10 (repete, parentheses) ; verdict POSITIF_N4_15_MULTISEED_5SEEDS, aucun seed < 64/80.
2. fichiers — tools/n4_multiseed.py, tools/tests/test_n4_multiseed.py, reports/rapport-n4-15-multiseed.md, reports/resultats-n4-15-multiseed.json, work/n4-multiseed/ (prereg, checkpoints/logs/evals seeds 3-5, determinisme/rejeu.json).
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n4_multiseed.py --etape tout` ; seeds 3-5 entraînés/évalués, rejeu seed 3 identique ; tests `python3 -m pytest -q -p no:cacheprovider tools/tests/test_n4_multiseed.py` → 9 passed.
4. contrôle négatif — base q28 0/80 (0/160), fuite 0 occurrence / 1264 paires, déterminisme seed 3 poids+sha256+sorties identiques, JSON strict ok ; échouent : aucun contrôle (tous valides, aucun seuil caché).
5. ce qui pourrait le rendre faux — 5 seeds seulement, seeds 1 (torch 1/random 0) et 2 (2/2) réutilisés d'évaluations antérieures, variance résiduelle d'optimisation, E80 80 paires (±1 exemple = ±1,25 pt), un seul corpus/hyperparamètres.
6. limites — non testé : autres seeds, autres couples pas/lot/lr, autres corpus, E80/E160 élargis, généralisation zéro-shot, oubli catastrophique, calibration, latence.
7. prochaine action — étendre la mesure à d'autres couples d'hyperparamètres et corpus élargi, consigner la variance inter-seed comme borne empirique (5 seeds, un corpus, E80 80 paires), sans nouveau seuil.
8. diff d'état — N4.15 multi-seed (5 seeds) : POSITIF_N4_15_MULTISEED_5SEEDS — E80 moyenne 75.00/80 (ecart-type 2.55, min 72, max 78), E160 moyenne 146.60/160 (ecart-type 4.22) ; base 0/80, fuite 0, determinisme ok ; limites : 5 seeds, un corpus/hyperparametres, E80 80 paires.
9. commit — aucun (pas de git add).
10. blocage — aucun.

### 🤖 Assistant

⏵ Mise à jour des compteurs finaux après la vague 5

- **bash** `{"command": "python3 tools/index_reports.py 2>&1 | tail -2; python3 tools/revue_documentation.py 2>&1 | tail -6", "description": "Regenerate index and get final counts", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
1157 fiches → reports/INDEX.md
  revue de documentation · 1160 fiche(s) · 1638 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1157 fichiers, le disque en a 1160
     · compteurs : en-cours.md dit 1635 JSON, le disque en a 1638
  ```

### 🤖 Assistant

⏵ Mise à jour finale de l'état courant (compteurs, session, vague 5)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nt=re.sub(r'\\*\\*Mis à jour : 2026-12-18, [^*]+\\*\\*', '**Mis à jour : 2026-12-18, 12 h 25 HNE (**A6.2** int4 G=32 porte ÷10 EN, FR échoue ; **N4.13–15** 78/80 et 5 seeds 75,00 ± 2,55 ; * … [1386 caractères tronqués]`

  ```
en-cours · 1870 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1160 fiche(s) · 1638 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Validation finale de la vague 5 et commit

- **bash** `{"command": "set +e\npython3 tools/tests/test_pont_ocr_campagne_brut.py 2>&1 | tail -3; echo \"pont:$?\"\npython3 tools/tests/test_ocr_brut_diagnostic.py 2>&1 | tail -3; echo \"diag:$?\"\npython3 -m pytest tools/tests/test_n4_multiseed.py -q 2>&1 | tail -4; echo \"multi:$?\"\nbash tools/porte-tablea … [408 caractères tronqués]`

  ```
Ran 3 tests in 0.147s

OK
pont:0
Ran 9 tests in 0.664s

OK
diag:0
.........                                                                [100%]
9 passed in 1.79s
multi:0
  ✅ 2456 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6750 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
tab:0
  journal · 76 jour(s) · 464 session(s) · 4799 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  ✅ plans cohérents
  revue de documentation · 1160 fiche(s) · 1638 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Commit de la vague 5 (N4.15, pont brut, diagnostic OCR, correctif A6.2)

- **bash** `{"command": "git add docs reports tools && python3 tools/verifie_etat_a_jour.py --index && git commit -m \"Vague 5 — N4.15 multi-seed 75,00/80 ±2,55, pont OCR brut 0,4753 vs 0,1520, OCR_VIDE diagnostiqué PDF vectoriel (N6.7 clos), correctif seuil relatif A6.2 ; 1 160 fiches / 1 638 JSON\" | tail -6; … [142 caractères tronqués]`

  ```
✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-2868]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit de la vague 5

- **job_output** `{"job_id": "bash-2868", "wait": true, "timeout_ms": 180000}`

  ```
create mode 100644 tools/mesurer_pont_ocr_campagne_brut.py
 create mode 100644 tools/n4_multiseed.py
 create mode 100644 tools/ocr_brut_diagnostic.py
 create mode 100644 tools/tests/test_n4_multiseed.py
 create mode 100644 tools/tests/test_ocr_brut_diagnostic.py
 create mode 100644 tools/tests/test_pont_ocr_campagne_brut.py
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Recherche d'un second corpus anglais pour la robustesse A6.2

- **bash** `{"command": "date; ls -lh data/*.txt data/udhr/*.txt 2>/dev/null | head -30; echo '---'; git status --short | head -10", "description": "Find candidate English corpora for A6.2 robustness", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:27:18 EST
-rw-r--r--. 1 stephane stephane  96M  8 oct 09:42 data/corpus_en.txt
-rw-r--r--. 1 stephane stephane 2,0M  8 oct 09:42 data/corpus_en_val.txt
-rw-r--r--. 1 stephane stephane  17M 17 oct 18:26 data/corpus_fr_litterature.txt
-rw-r--r--. 1 stephane stephane 4,2M 28 oct 12:45 data/corpus_fr_train.txt
-rw-r--r--. 1 stephane stephane 4,5M 17 oct 15:01 data/corpus_fr.txt
-rw-r--r--. 1 stephane stephane 227K 28 oct 12:45 data/corpus_fr_val.txt
-rw-r--r--. 1 stephane stephane 600K 31 oct 22:24 data/corpus_mixte_dev.txt
-rw-r--r--. 1 stephane stephane  15M 17 oct 18:27 data/corpus_mixte_litt2.txt
-rw-r--r--. 1 stephane stephane  12M 17 oct 16:31 data/corpus_mixte_litt.txt
-rw-r--r--. 1 stephane stephane 5,9M 31 oct 22:24 data/corpus_mixte_propre.txt
-rw-r--r--. 1 stephane stephane  11M 17 oct 15:01 data/corpus_mixte.txt
-rw-r--r--. 1 stephane stephane 111M 28 oct 13:18 data/corpus_multi_train.txt
-rw-r--r--. 1 stephane stephane 116M 28 oct 13:18 data/corpus_multi.txt
-rw-r--r--. 1 stephane stephane 5,8M 28 oct 13:18 data/corpus_multi_val.txt
-rw-r--r--. 1 stephane stephane 6,1M  1 nov 07:11 data/corpus_repo.txt
-rw-r--r--. 1 stephane stephane 8,1K 17 oct 23:49 da
… [927 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la vague 6 : N1 sous-chaînes et A6.2 second corpus anglais

- **subagent** `{"description": "N1 décodage sous-chaînes entrée", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniqu … [2229 caractères tronqués]`
- **subagent** `{"description": "A6.2 int4 second corpus anglais", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 30 min. **CONTEXTE STRICT** : ne lis aucun fichier > 70 lignes d'un coup ; pas de gros JSON avec read. CPU uniquement, pas de GPU. Règle anti-débordement : écris pa … [2030 caractères tronqués]`

  ```
started subagent f761b095-8305-4f46-92a6-3a3a8dd27b2f
  ```


  ```
started subagent cccb0923-cac0-4717-9f4c-3e76b60b3c0a
  ```

### 🤖 Assistant

⏵ Suivi de la vague 6 (N1 sous-chaînes, A6.2 second corpus)

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines work/a6.2-int4-robustesse-en2 2>/dev/null | head -25; git status --short | head -10", "description": "Wa … [91 caractères tronqués]`

  ```
ven 18 déc 2026 12:27:55 EST
---
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 6

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines work/a6.2-int4-robustesse-en2 2>/dev/null | head -25", "description": "Wait and check wave6 progress", " … [60 caractères tronqués]`

  ```
ven 18 déc 2026 12:28:32 EST
-rw-------. 1 stephane stephane 2618 2026-12-18 12:28 reports/rapport-a6.2-int4-robustesse-en2.md
---
work/a6.2-int4-robustesse-en2:
total 0
-rw-r--r--. 1 stephane stephane 0 18 déc 12:28 mesure_wikitext2.log
  ```

### 🤖 Assistant

⏵ Attente des résultats N1 sous-chaînes et A6.2 wikitext2

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines work/a6.2-int4-robustesse-en2 2>/dev/null | head -25; cat work/a6.2-int4-robustesse-en2/mesure_wikitext2 … [138 caractères tronqués]`

  ```
ven 18 déc 2026 12:29:06 EST
-rw-------. 1 stephane stephane 2618 2026-12-18 12:28 reports/rapport-a6.2-int4-robustesse-en2.md
---
work/a6.2-int4-robustesse-en2:
total 36
-rw-r--r--. 1 stephane stephane  2458 18 déc 12:28 mesure_wikitext2.log
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:28 mesure_wikitext2.json
  int2_g32_appris_top1             int2_g32    1      436752   21.33   85.33   30.0141    5.03   non      non       non
  poids_aleatoires_appris_top1     f32         1     4658688    2.00    8.00   65.4139  128.91   non      non       non

  verdict : ÷10 vs top-2 f32 = False · ÷10 vs top-2 f32 NON ATTEINTE ; meilleur candidat qualité (int6_g64_appris_top1) : PPL 28.7686 <= 28.862467 mais flux 946320 > 931737.6 (÷9.8459 vs top-2) ; candidat sous le seuil de flux (int4_g32_appris_top1) : flux 727920 <= 931737.6 (÷12.8 vs top-2) mais PPL 29.0286 > 28.862467.
  contrôles : fuite=0 · int2 chute=True (PPL 30.0141) · aléatoire chute=True (PPL 65.4139) · déterminisme=True · référence f32=False · original intact=True
  refus : bits_invalide_5=BITS_INVALIDE, bits_invalide_0=BITS_INVALIDE, bits_invalide_3=BITS_INVALIDE, groupe_0=GROUPE_INVALIDE, groupe_24=GROUPE_INVALIDE, groupe_n
… [385 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des rapports N1 sous-chaînes et A6.2 wikitext2

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines 2>/dev/null | head -15; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | h … [118 caractères tronqués]`

  ```
ven 18 déc 2026 12:29:33 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
---
  ```

### 🤖 Assistant

⏵ Lecture du verdict A6.2 wikitext2

- **bash** `{"command": "sed -n '1,18p' reports/rapport-a6.2-int4-robustesse-en2.md", "description": "Read A6.2 wikitext2 robustness verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — robustesse int4 groupé G=32 : second corpus anglais (`wikitext2_test.txt`)

## 1. Pré-enregistrement (écrit avant exécution ; critères conservés tels quels)

- **Date de pré-enregistrement** : 2026-12-18 (avant le lancement de la mesure).
- **Question** : la porte A6.2 `int4 groupé G=32` (déjà atteinte sur
  `data/corpus_en_val.txt`, graine 20261218 : PPL 32,4768 / flux 727 920 o/jeton,
  ÷12,8 vs top-2 ; échec qualité sur `data/corpus_fr_val.txt` à +1,64 %) tient-elle
  sur un **second corpus anglais** `data/wikitext2_test.txt` ?
- **Préalable corpus vérifié avant ce pré-enregistrement** :
  `data/wikitext2_test.txt` existe (359 041 octets, 358 464 caractères, 1 995 lignes),
  UTF-8 valide, et les tranches 0..2048 / 10 000..10 512 / 20 000..21 024 tiennent
  (max 21 024 ≤ 359 041 octets). Sinon le refus nommé aurait été
  `PREALABLE_CORPUS_SLICES`, `PREALABLE_CORPUS_ABSENT` ou `PREALABLE_CORPUS_NON_UTF8`.
- **Dispositif** : CLI existant `tools/a62_flux_int6.py --mesure`, modèle
  `work/n2h/base-propre.drvm` (11,8 M), tranches 0..2048 / 10000..10512 /
  20000..21024, seq 128, device cpu, graine par défaut 20261218, corpus
  `data/wikitext2_test.txt`. Aucun algorithme nouve
… [20 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des rapports finaux N1 sous-chaînes et A6.2 wikitext2

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines work/a6.2-int4-robustesse-en2 2>/dev/null | head -20", "description": "Wait and check wave6 reports", "w … [59 caractères tronqués]`

  ```
ven 18 déc 2026 12:30:03 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
---
work/a6.2-int4-robustesse-en2:
total 72
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:29 mesure_corpus_en.json
-rw-r--r--. 1 stephane stephane  2453 18 déc 12:29 mesure_corpus_en.log
-rw-r--r--. 1 stephane stephane  2458 18 déc 12:28 mesure_wikitext2.log
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:28 mesure_wikitext2.json
  ```

### 🤖 Assistant

⏵ Attente de la finalisation des deux sous-agents

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | h … [117 caractères tronqués]`

  ```
ven 18 déc 2026 12:30:28 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
---
  ```

### 🤖 Assistant

⏵ Point sur N1 sous-chaînes et A6.2 second corpus

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; ls -lt tools/n1_decodage_souschaines.py work/n1-souschaines 2>/dev/null | head -10; echo '---'; ls -lt work/a6.2-int4-robustesse-en2 | head -10 … [112 caractères tronqués]`

  ```
ven 18 déc 2026 12:30:52 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
---
total 72
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:29 mesure_corpus_en.json
-rw-r--r--. 1 stephane stephane  2453 18 déc 12:29 mesure_corpus_en.log
-rw-r--r--. 1 stephane stephane  2458 18 déc 12:28 mesure_wikitext2.log
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:28 mesure_wikitext2.json
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 6

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; ls -lt work/n1-souschaines 2>/dev/null | head -10; echo '---'; ls -lt work/a6.2-int4-robustesse-en2 | head -6", "description": "Wait and check  … [78 caractères tronqués]`

  ```
ven 18 déc 2026 12:31:30 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
---
total 72
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:29 mesure_corpus_en.json
-rw-r--r--. 1 stephane stephane  2453 18 déc 12:29 mesure_corpus_en.log
-rw-r--r--. 1 stephane stephane  2458 18 déc 12:28 mesure_wikitext2.log
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:28 mesure_wikitext2.json
  ```

### 🤖 Assistant

⏵ Vérification de la place dans reports/README avant les dernières entrées

- **bash** `{"command": "wc -w reports/README.md; date; git status --short | head -20", "description": "Check reports README size and status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2792 reports/README.md
ven 18 déc 2026 12:31:41 EST
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
?? tools/n1_decodage_souschaines.py
  ```

### 🤖 Assistant

⏵ Attente des mesures N1 sous-chaînes et A6.2 wikitext2

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; ls -lt work/n1-souschaines work/a6.2-int4-robustesse-en2 2>/dev/null | head -20; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines'  … [136 caractères tronqués]`

  ```
ven 18 déc 2026 12:32:17 EST
-rw-------. 1 stephane stephane 3716 2026-12-18 12:29 reports/rapport-a6.2-int4-robustesse-en2.md
work/a6.2-int4-robustesse-en2:
total 76
-rw-------. 1 stephane stephane  2983 18 déc 12:31 test_leger.py
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:29 mesure_corpus_en.json
-rw-r--r--. 1 stephane stephane  2453 18 déc 12:29 mesure_corpus_en.log
-rw-r--r--. 1 stephane stephane  2458 18 déc 12:28 mesure_wikitext2.log
-rw-r--r--. 1 stephane stephane 32517 18 déc 12:28 mesure_wikitext2.json
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 6

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/rapport-a6.2-int4-robustesse-en2.md 2>/dev/null; echo '---'; ls -lt work/n1-souschaines 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | h … [117 caractères tronqués]`

  ```
ven 18 déc 2026 12:32:43 EST
-rw-------. 1 stephane stephane 6302 2026-12-18 12:32 reports/rapport-a6.2-int4-robustesse-en2.md
---
  ```

### 🤖 Assistant

⏵ Lecture du verdict A6.2 wikitext2

- **bash** `{"command": "sed -n '1,16p' reports/rapport-a6.2-int4-robustesse-en2.md", "description": "Read A6.2 second English corpus verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — robustesse int4 groupé G=32 : NÉGATIF qualité sur `wikitext2_test.txt` et `corpus_en.txt`
- **Chiffre** : `wikitext2_test.txt` `int4_g32` PPL **29,0286** (réf f32 **28,5767**, +1,58 %, **> seuil 28,862467**), flux **727 920 o/jeton** (≤ 931 737,6, ÷12,8 vs top-2) → qualité NON, flux OUI → **PORTE_NON_ATTEINTE_QUALITE** ; repli `corpus_en.txt` PPL **24,3462** (réf **23,9284**, +1,75 %, **> seuil 24,167684**), flux **727 920** → **PORTE_NON_ATTEINTE_QUALITE**. Verdict global **ROBUSTESSE_NEGATIVE (0/2)** : la porte ne tient sur aucun des deux nouveaux corpus anglais.
- **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure --json ... --corpus <corpus>` ; W 15,089 s (17,768 s process), repli E 14,877 s (17,337 s process), CPU ; seuil relatif désormais correct dans le CLI (`seuil_qualite_ppl_mesure` = 28,862467 / 24,167684, booléens cohérents) ; JSON agrégé strict sans NaN/Inf ; test léger `TEST_LEGER_OK`.
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, graine par défaut 20261218, politique apprise top-1, PTQ int4 groupé G=32 (routeur et biais f32), 1 024 jetons de test par corpus.
… [1813 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration du négatif de robustesse A6.2 sur wikitext2/corpus_en

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/backlog/A6.2-moe-local.md',[\n(\"**porte non tenue hors  … [4415 caractères tronqués]`

  ```
en-cours · 1873 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ❌ 1 anomalie(s) :
     · puce > 80 mots : **A6.2 — flux, routage et quantification (17–18/12).** Flux 
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Raccourcissement de la puce A6.2 (limite 80 mots)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nold=\"- **A6.2 — flux, routage et quantification (17–18/12).** Flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton ; routage appris ÷2 top-2 ; **int4 groupé G=32 : PPL 32,4768 ≤ 32,6182, flux 727 9 … [1320 caractères tronqués]`

  ```
en-cours · 1865 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 🤖 Assistant

⏵ Point sur N1 sous-chaînes et clôture des agents

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md 2>/dev/null; ls -lt work/n1-souschaines 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -5; echo '---'; git status --short | head -20", "description": … [98 caractères tronqués]`

  ```
ven 18 déc 2026 12:33:23 EST
total 0
-rw-r--r--. 1 stephane stephane 0 18 déc 12:33 run.log
1964610       00:03  2.9 bash -c mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines > work/n1-souschaines/run.log 2>&1; echo "exit=$?"; tail -20 work/n1-souschaines/run.log
1964618       00:03  189 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
---
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
?? reports/a6.2-int4-robustesse-en2.json
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
?? tools/n1_decodage_souschaines.py
  ```

### 🤖 Assistant

⏵ Attente du résultat N1 sous-chaînes

- **bash** `{"command": "sleep 20; date; cat work/n1-souschaines/run.log 2>/dev/null | tail -15; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null", "description": "Wait and check N1 substring result", "workdir": "/home/stephane/Data13TB/step … [21 caractères tronqués]`

  ```
ven 18 déc 2026 12:33:48 EST
[exit code: 2]
  ```

### 👤 Utilisateur

Agent cccb0923-cac0-4717-9f4c-3e76b60b3c0a sent a message: 
A6.2 robustesse int4 G=32 — second corpus anglais : verdict ROBUSTESSE_NEGATIVE (0/2).
- Prérequis vérifiés : data/wikitext2_test.txt existe (359041 o, UTF-8 valide, tranches 0..2048/10000..10512/20000..21024 tiennent) ; pré-enregistrement écrit avant exécution dans reports/rapport-a6.2-int4-robustesse-en2.md.
- Mesure W (commande pré-enregistrée) : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt` → réf f32 PPL 28,5767, seuil 28,862467 ; int4 G=32 PPL 29,0286 (+1,58 %, > seuil → qualité NON), flux 727920 o/jeton (≤931737.6, ÷12,8 vs top-2 → flux OUI) → PORTE_NON_ATTEINTE_QUALITE ; ΔNLL +0,01569, IC95 [-0,00348;+0,03589]. CLI corrigé cohérent (seuil relatif 28,862467, booléens qualité=False, porte=False, int2=True).
- Repli corpus_en.txt (déclenché par échec W, pré-enregistré avant exécution) : réf PPL 23,9284, seuil 24,167684 ; int4 PPL 24,3462 (+1,75 %, > seuil → qualité NON), flux 727920 (flux OUI) → PORTE_NON_ATTEINTE_QUALITE ; ΔNLL +0,01731, IC95 [-0,00760;+0,03958]. Prérequis : 100276153 o, UTF-8, tranches OK.
- Contrôle négatif int2 : W PPL 30,0141 (>28,862467, chute confirmée) ; E PPL 26,7908 (>24,167684, chute confirmée) ; poids aléatoires 65,4139 / 59,9421 ; déterminisme vrai, original intact, fuite 0, 13 refus nommés, JSON strict OK. Int6_g64 passe qualité mais flux 946320 > 931737.6 (÷9,85).
- Agrégation : `~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser` → reports/a6.2-int4-robustesse-en2.json (strict, verdict_global ROBUSTESSE_NEGATIVE, negatifs W/E PORTE_NON_ATTEINTE_QUALITE). Test léger : `~/gpu-env/bin/python work/a6.2-int4-robustesse-en2/test_leger.py` → TEST_LEGER_OK.
- Fichiers créés : tools/a62_int4_robustesse_en2.py, reports/rapport-a6.2-int4-robustesse-en2.md, reports/a6.2-int4-robustesse-en2.json, work/a6.2-int4-robustesse-en2/{mesure_wikitext2.json,mesure_wikitext2.log,mesure_corpus_en.json,mesure_corpus_en.log,test_leger.py}. Aucun fichier existant modifié par moi, CLI intact, aucun commit/git add. (5 docs modifiés dans git status proviennent d'un autre agent.) Cache .pyc généré supprimé.
- Ligne en-cours (≤60 mots) : A6.2 int4 G=32 robustesse EN2 : négatif qualité sur wikitext2_test (PPL 29,0286 > seuil 28,862467, +1,58 %) et repli corpus_en (24,3462 > 24,167684, +1,75 %) ; flux 727920 OK (÷12,8) ; int2 chute confirmée ; verdict ROBUSTESSE_NEGATIVE ; prochaine action calibration/QAT puis 30B.
- Blocage : aucun.

### 🤖 Assistant

⏵ Attente du résultat N1 sous-chaînes

- **bash** `{"command": "sleep 20; date; cat work/n1-souschaines/run.log 2>/dev/null | tail -20; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -5", "desc … [117 caractères tronqués]`

  ```
ven 18 déc 2026 12:34:13 EST
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
1964610       00:52  0.2 bash -c mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines > work/n1-souschaines/run.log 2>&1; echo "exit=$?"; tail -20 work/n1-souschaines/run.log
1964618       00:52  108 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
  ```

### 👤 Utilisateur

Background subagent cccb0923-cac0-4717-9f4c-3e76b60b3c0a finished and will do no further work unless you send it more.
Its closing message:
⏵ Rapport final A6.2 robustesse int4 EN2
1. **Fait — chiffre** : NÉGATIF qualité sur les deux corpus anglais testés (0/2). `wikitext2_test.txt` : PPL int4 29,0286 vs réf f32 28,5767 (+1,58 %, > seuil 28,862467), flux 727 920 o/jeton (≤ 931 737,6, ÷12,8) → qualité NON, flux OUI, `PORTE_NON_ATTEINTE_QUALITE`. Repli `corpus_en.txt` : PPL 24,3462 vs réf 23,9284 (+1,75 %, > seuil 24,167684), flux 727 920 → `PORTE_NON_ATTEINTE_QUALITE`. Verdict global `ROBUSTESSE_NEGATIVE`.
2. **Fichiers** : `reports/rapport-a6.2-int4-robustesse-en2.md`, `reports/a6.2-int4-robustesse-en2.json`, `tools/a62_int4_robustesse_en2.py`, `work/a6.2-int4-robustesse-en2/` (`mesure_wikitext2.json`, `mesure_corpus_en.json`, logs, `test_leger.py`) ; aucun fichier existant modifié, CLI intact.
3. **Mesure** : prérequis corpus vérifiés (UTF-8, 359 041 o / 100 276 153 o, tranches présentes) ; pré-enregistrement écrit avant exécution ; `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt` (15,089 s), puis même CLI sur `data/corpus_en.txt` (14,877 s) ; agrégation `~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser` → JSON strict `ROBUSTESSE_NEGATIVE` ; `test_leger.py` → `TEST_LEGER_OK` ; booléens CLI cohérents avec le seuil relatif corrigé.
4. **Contrôle négatif** : `int2_g32` PPL 30,0141 > 28,862467 sur wikitext2 (+5,03 %) et 26,7908 > 24,167684 sur corpus_en (+11,96 %) → chute confirmée ; poids aléatoires 65,4139 / 59,9421 ; déterminisme vrai, original intact, 13 refus nommés, fuite 0.
5. **Ce qui pourrait le rendre faux** : marges de dépassement modestes (+0,58 % / +0,74 % au-delà du seuil 1,01×) ; IC95 du ΔNLL int4 inclut 0 dans les deux cas ([−0,00348 ; +0,03589] et [−0,00760 ; +0,03958]) ; 1 024 jetons de test ; graine de politique déterministe ; flux théorique en octets.
6. **Limites — non testé** : petit modèle 11,8 M (pas 30B), PTQ naïf sans calibration/QAT, un seul modèle/architecture, 1 024 jetons de test, corpus anglais seulement, un seul corpus historique positif contre deux nouveaux en échec, pas de latence ni mesure matérielle.
7. **Prochaine action** : qualifier la qualité int4 (calibration/QAT, marge au seuil 1 %, corpus plus variés), puis transposer à l'échelle 30B avant conclusion de robustesse.
8. **Diff d'état — en-cours (≤ 60 mots)** : A6.2 int4 G=32 robustesse EN2 : négatif qualité sur wikitext2_test (29,0286 > 28,862467) et repli corpus_en (24,3462 > 24,167684) ; flux 727920 OK ; int2 chute confirmée ; verdict ROBUSTESSE_NEGATIVE ; prochaine action calibration/QAT puis 30B.
9. **Commit** : aucun (ni `git add`).
10. **Blocage** : aucun.

### 🤖 Assistant

⏵ Allègement de reports/README pour les fiches de la vague 6

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('| [`rapport-livres-traductions-restantes.md`]'):\n        lines[i]='| [`rapport-livres-traductions-restantes.md`](rapport-livres-tr … [590 caractères tronqués]`

  ```
2784 reports/README.md
  ```

### 🤖 Assistant

⏵ Attente du verdict N1 sous-chaînes

- **bash** `{"command": "sleep 25; date; cat work/n1-souschaines/run.log 2>/dev/null | tail -12; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -5", "desc … [107 caractères tronqués]`

  ```
ven 18 déc 2026 12:34:45 EST
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
{"mode": "souschaines", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
1964610       01:24  0.1 bash -c mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines > work/n1-souschaines/run.log 2>&1; echo "exit=$?"; tail -20 work/n1-souschaines/run.log
1964618       01:24  105 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
  ```

### 🤖 Assistant

⏵ Attente de la finalisation N1 sous-chaînes

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; sed -n '1,14p' reports/rapport-n1-decodage-souschaines.md 2>/dev/null", "description": "Wait and read N1 substring report", "workdir": "/home/stephane … [35 caractères tronqués]`

  ```
ven 18 déc 2026 12:35:09 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente du rapport N1 sous-chaînes

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; tail -4 work/n1-souschaines/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -4", "description … [107 caractères tronqués]`

  ```
ven 18 déc 2026 12:35:27 EST
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
{"mode": "souschaines", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_roles", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
1964610       02:07  0.0 bash -c mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines > work/n1-souschaines/run.log 2>&1; echo "exit=$?"; tail -20 work/n1-souschaines/run.log
1964618       02:06  103 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_160
… [136 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la clôture du sous-agent N1 sous-chaînes

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -4", "description": "Wait for N1 substring report/test completion" … [63 caractères tronqués]`

  ```
ven 18 déc 2026 12:35:46 EST
1964610       02:26  0.0 bash -c mkdir -p work/n1-souschaines reports && CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines > work/n1-souschaines/run.log 2>&1; echo "exit=$?"; tail -20 work/n1-souschaines/run.log
1964618       02:25  103 /home/stephane/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines
  ```

### 🤖 Assistant

⏵ Ajout de la robustesse EN2 à reports/README.md

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('reports/README.md'); t=p.read_text()\nold=\"[`rapport-a6.2-int4-robustesse.md`](rapport-a6.2-int4-robustesse.md) (FR : qualité +1,64 %, échec) ;\"\nnew=\"[`rapport-a6.2-int4-robustesse.md`](rapport-a6.2-int4-robustesse.md) (FR +1,64 %) · … [321 caractères tronqués]`

  ```
2785 reports/README.md
  ```

### 🤖 Assistant

⏵ Vérification de la fin de l'évaluation N1 sous-chaînes

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md reports/n1-decodage-souschaines.json 2>/dev/null; tail -6 work/n1-souschaines/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -4", "description … [106 caractères tronqués]`

  ```
ven 18 déc 2026 12:36:10 EST
-rw-r--r--. 1 stephane stephane 14334 2026-12-18 12:35 reports/n1-decodage-souschaines.json
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.6, "violations_masque": null, "sorties_champs_hors_entree": 2}
{"mode": "souschaines", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_roles", "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3718, "duree_s": 35.7, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"mode": "souschaines_brut", "n": 61, "exact": 0, "exact_taux": 0.0, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.1981, "duree_s": 35.1, "violations_masque": 0, "sorties_champs_hors_entree": 0}
{"modele_sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "controles_tout_ok": true}
  ```

### 🤖 Assistant

⏵ Attente du rapport N1 sous-chaînes et de ses tests

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -4; ls -lt tools/tests/test_n1_decodage_souschaines.py 2>/dev/null", "description": "Wait for N1 substr … [80 caractères tronqués]`

  ```
ven 18 déc 2026 12:36:31 EST
-rw-------. 1 stephane stephane 4999 18 déc 12:33 tools/tests/test_n1_decodage_souschaines.py
  ```

### 🤖 Assistant

⏵ Attente de la rédaction du rapport N1 sous-chaînes

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage|souschaines' | grep -v grep | head -4", "description": "Wait for N1 substring final report", "workdir": "/home/stephane/Data13TB/stephane/ … [16 caractères tronqués]`

  ```
ven 18 déc 2026 12:36:50 EST
  ```

### 🤖 Assistant

⏵ Vérification de la création du rapport N1 sous-chaînes

- **bash** `{"command": "sleep 12; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-souschaines.md 2>/dev/null; head -3 reports/rapport-n1-decodage-souschaines.md 2>/dev/null", "description": "Check N1 substring report file", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:37:08 EST
-rw-------. 1 stephane stephane 7379 2026-12-18 12:37 reports/rapport-n1-decodage-souschaines.md
# N1 neural — décodage contraint par les sous-chaînes exactes de l'entrée : négatif nommé
**Ligne N** · **Chiffre** : le greedy standard retrouve **9/61 exact** (14,75 %), parse 61/61, **F1 0,4308** ; la contrainte par sous-chaînes exactes de l'entrée normalisée tombe à **8/61 exact** (13,11 %), parse 61/61, **F1 0,3718** (rôle libre) ; rôle connu = identique (61/61 sorties), variante brute sensible à la casse = **0/61 exact**, F1 0,1981.
**Mesure** : comparaison greedy sans réentraînement sur le même checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (sha256 `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`) et les 61 phrases de `work/n1-neural/test_reel_64.jsonl`, `max_octets=320`, GPU 1 ; le baseline standard reproduit exactement 9/61 et F1 0,4308.
  ```

### 🤖 Assistant

⏵ Intégration du verdict N1 sous-chaînes (négatif) dans les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"(61 réelles, 0/61 sortie chang … [2281 caractères tronqués]`

  ```
en-cours · 1868 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2788 reports/README.md
  ```

### 👤 Utilisateur

Agent f761b095-8305-4f46-92a6-3a3a8dd27b2f sent a message: 
N1 sous-chaînes — verdict NÉGATIF NOMMÉ. Même checkpoint q28_nat_grand_continue_mix_16000.pt (sha256 6db2a2a5…3252), 61 phrases test_reel_64.jsonl, GPU 1, sans réentraînement/beam. Baseline standard reproduite exactement : 9/61 exact (14,75 %), parse 61/61, F1 0,4308, 39,6 s. Contrainte trie des sous-chaînes exactes de l'entrée normalisée (NFC + str.lower(), ponctuation/espaces conservés, frontières de caractères Unicode), rôle libre : 8/61 exact (13,11 %), parse 61/61, F1 0,3718, 35,7 s ; rôle connu (25) : identique 8/61, F1 0,3718, 61/61 sorties identiques ; variante texte brut sensible à la casse : 0/61, F1 0,1981. Contrôle négatif : champs absents/non contigus/concaténés refusés par le masque, 0 violation sur 61 sorties contraintes (standard : 2 sorties / 4 champs hors entrée), multi-octets/frontières UTF-8 gérés, 8 malformées refusées, JSON strict OK, contrôles tout_ok. Tests : `python3 tools/tests/test_n1_decodage_souschaines.py` exit 0. Fichiers créés seulement : tools/n1_decodage_souschaines.py, tools/tests/test_n1_decodage_souschaines.py, reports/rapport-n1-decodage-souschaines.md, reports/n1-decodage-souschaines.json, work/n1-souschaines/ (4 predictions + run.log). Aucun fichier existant modifié, aucun commit, pas de git add. Limites : 1 checkpoint, 61 phrases, greedy, une seule convention de normalisation ; 344/344 champs d'or sont sous-chaînes en normalisé (268/344 en brut). Prochaine action : ne pas retenir ce masque par défaut ; explorer beam contraint/reclassement/perte structurée.

### 🤖 Assistant

⏵ Mise à jour des compteurs et validation avant commit de la vague 6

- **bash** `{"command": "python3 tools/index_reports.py 2>&1 | tail -2; python3 tools/revue_documentation.py 2>&1 | tail -5; echo '---'; set +e\npython3 tools/tests/test_n1_decodage_souschaines.py 2>&1 | tail -3; echo \"n1sous:$?\"\n~/gpu-env/bin/python work/a6.2-int4-robustesse-en2/test_leger.py 2>&1 | tail -2 … [145 caractères tronqués]`

  ```
1159 fiches → reports/INDEX.md
  revue de documentation · 1162 fiche(s) · 1640 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1160 fichiers, le disque en a 1162
     · compteurs : en-cours.md dit 1638 JSON, le disque en a 1640
---
décodage sous-chaînes : trie, masque, refus hors entrée, multi-octets, rôles, JSON strict OK
n1sous:0
TEST_LEGER_OK
en2:0
  ```

### 👤 Utilisateur

Background subagent f761b095-8305-4f46-92a6-3a3a8dd27b2f finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — négatif nommé : contrainte `forme`/`cible` en sous-chaînes exactes de l'entrée normalisée = 8/61 exact, F1 0,3718, parse 61/61, vs baseline standard 9/61 exact, F1 0,4308, parse 61/61 ; rôle libre = rôle connu (61/61 sorties identiques) ; brut 0/61, F1 0,1981.
2. fichiers — `tools/n1_decodage_souschaines.py` ; `tools/tests/test_n1_decodage_souschaines.py` ; `reports/rapport-n1-decodage-souschaines.md` ; `reports/n1-decodage-souschaines.json` ; `work/n1-souschaines/`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines` → standard 9/61 F1 0,4308 (39,6 s) ; souschaines 8/61 F1 0,3718 (35,7 s) ; souschaines_roles 8/61 F1 0,3718 ; brut 0/61 F1 0,1981 ; tests `python3 tools/tests/test_n1_decodage_souschaines.py` exit 0.
4. contrôle négatif — `le chien`, `mange`, `le chat dort`, `chatdort`, casse hors convention, `caf\xc3>` refusés par le masque ; 8 chaînes malformées refusées ; 0 violation du masque sur 61 sorties contraintes ; JSON strict OK, contrôles tout_ok.
5. ce qui pourrait le rendre faux — une seule convention NFC + minuscules (344/344 champs d'or sous-chaînes en normalisé, 268/344 en brut) ; le trie accepte les sous-chaînes intra-mot ; `lire_compact` normalise après coup ; un seul checkpoint, 61 phrases, greedy déterministe.
6. limites — non testé : beam/reranking/réentraînement, autre checkpoint ou corpus, suppression de ponctuation, 22 rôles normalisés, jugement sémantique.
7. prochaine action — écarter ce masque par défaut ; essayer beam contraint, reclassement par score ou perte structurée.
8. diff d'état — en-cours : N1 neural — sous-chaînes exactes : négatif nommé (8/61 vs 9/61 standard, F1 0,3718 vs 0,4308 ; rôle libre = rôle connu ; brut 0/61) ; masque non retenu par défaut ; suite beam contraint/reclassement/perte structurée.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Commit de la vague 6 et mise à jour finale de l'état

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nt=re.sub(r'\\*\\*Mis à jour : 2026-12-18, [^*]+\\*\\*', '**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence ; robustesse négative FR/wikitex … [1916 caractères tronqués]`

  ```
en-cours · 1914 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1162 fiche(s) · 1640 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ 2459 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6754 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)

  ❌ 1 violation(s) :
     · T0 : 4039 mots (AGENTS + en-cours + une tâche) > budget 4 000
  journal · 76 jour(s) · 464 session(s) · 4807 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  ```

### 🤖 Assistant

⏵ Réduction de l'état courant pour repasser sous le budget T0

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\nt=pathlib.Path('docs/pilotage/en-cours.md').read_text()\nfor i,l in enumerate(t.splitlines(),1):\n print(f'{i:3d} {len(l.split()):3d} {l[:160]}')\nPY", "description": "Inspect en-cours lines and word counts", "workdir": "/home/stephane/Data13TB/stephane … [17 caractères tronqués]`

  ```
1   4 # En ce moment
  2   0 
  3 192 **Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence ; robustesse négative FR/wikitext2/corpus_en ; **N4.13–15** 7
  4   0 
  5  19 > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
  6  18 > **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
  7  16 > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.
  8   0 
  9   4 ## Sessions en cours
 10   0 
 11   9 ### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*
 12   0 
 13   6 - **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
 14  20 - **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.
 15  23 - **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
 16  16 - **Ambition** : un état court, fiable
… [7777 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la ligne d'en-tête de l'état (source de dépassement T0)

- **bash** `{"command": "sed -n '3p' docs/pilotage/en-cours.md", "description": "Print en-cours header line", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence ; robustesse négative FR/wikitext2/corpus_en ; **N4.13–15** 78/80 et 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **N1** rôles et sous-chaînes négatifs ; **1 162 f. / 1 640 JSON**)**A6.2** int4 G=32 porte ÷10 EN, FR échoue ; **N4.13–15** 78/80 et 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4, sous lexique ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 160 f. / 1 638 JSON**)**A6.2** porte ÷10 atteinte EN par int4 G=32, FR échoue ; **N4.13** 78/80 et **N4.14** seed 2 73/80 ; **v14** pièces 1–4 mesurées, sous lexique ; **OCR brut** campagne 75/76 ; **1 157 f. / 1 635 JSON**)**I13 Interlingua vagues 1–10** 713 tests / porte 128 ; **A6.2** routage appris ÷2 vs top-2 ; **N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N2** porte 2,6835, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; **backlog** 50 fiches / 68 arêtes / frontière 3 ; **roadmap découpée** en pages A/B/N/R)**
  ```

### 🤖 Assistant

⏵ Nettoyage de l'en-tête concaténé de l'état et retour sous budget T0

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); lines=p.read_text().splitlines()\nfor i,l in enumerate(lines):\n    if l.startswith('**Mis à jour : '):\n        lines[i]='**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus … [498 caractères tronqués]`

  ```
en-cours · 1771 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  revue de documentation · 1162 fiche(s) · 1640 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Commit de la vague 6 (N1 sous-chaînes négatif, A6.2 robustesse EN2 négative)

- **bash** `{"command": "git add docs reports tools && python3 tools/verifie_etat_a_jour.py --index && git commit -m \"Vague 6 — N1 sous-chaînes négatif (8/61), A6.2 int4 robustesse EN2 négative (0/2), état 1 771 mots, 1 162 fiches / 1 640 JSON\" | tail -6; echo \"RC:${PIPESTATUS[0]}\"", "description": "Commit  … [77 caractères tronqués]`

  ```
✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-2960]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit de la vague 6

- **job_output** `{"job_id": "bash-2960", "wait": true, "timeout_ms": 180000}`

  ```
create mode 100644 reports/n1-decodage-souschaines.json
 create mode 100644 reports/rapport-a6.2-int4-robustesse-en2.md
 create mode 100644 reports/rapport-n1-decodage-souschaines.md
 create mode 100644 tools/a62_int4_robustesse_en2.py
 create mode 100644 tools/n1_decodage_souschaines.py
 create mode 100644 tools/tests/test_n1_decodage_souschaines.py
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Lancement de la vague 7 : audit final des documents et A6.2 vraie graine

- **subagent** `{"description": "Audit final documentation et contexte", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min, contexte léger. **RÈGLE ANTI-DÉBORDEMENT** : ne lis aucun fichier > 100 lignes d'un coup ; utilise `grep`, `sed`, python.\n\nOBJECTIF : audit final de … [2592 caractères tronqués]`
- **subagent** `{"description": "A6.2 vraie graine initialisation", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). CPU unique … [2366 caractères tronqués]`

  ```
started subagent 71aa6ae0-afc6-463b-9861-b2c5d8c73521
  ```


  ```
started subagent f84d95c3-8a95-4ed3-937c-39e556768a38
  ```

### 🤖 Assistant

⏵ Vérification de l'état Git après la vague 6

- **bash** `{"command": "git log --oneline -4; echo '---'; git status --short | head -20; date", "description": "Check latest commit and working tree", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
af628944c Vague 6 — N1 sous-chaînes négatif (8/61), A6.2 int4 robustesse EN2 négative (0/2), état 1 771 mots, 1 162 fiches / 1 640 JSON
a358b1d37 Vague 5 — N4.15 multi-seed 75,00/80 ±2,55, pont OCR brut 0,4753 vs 0,1520, OCR_VIDE diagnostiqué PDF vectoriel (N6.7 clos), correctif seuil relatif A6.2 ; 1 160 fiches / 1 638 JSON
418eeb944 Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
---
ven 18 déc 2026 12:42:11 EST
  ```

### 🤖 Assistant

⏵ Suivi de la vague 7 (audit final et A6.2 vraie graine)

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ls -lt work/a62-graine-reelle 2>/dev/null | head -15; echo '---'; git status --short | head -15", "description": "Wait and check wave7 progress", "workdir": "/home/stephane/Data13TB/steph … [20 caractères tronqués]`

  ```
ven 18 déc 2026 12:42:41 EST
---
  ```

### 🤖 Assistant

⏵ Attente des résultats de la vague 7

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ls -lt work/a62-graine-reelle 2>/dev/null | head -15; ps -eo pid,etime,pcpu,cmd | grep -E 'graine|a62_flux|python3 -' | grep -v grep | head -8", "description": "Wait and check A6.2 true-s … [76 caractères tronqués]`

  ```
ven 18 déc 2026 12:43:19 EST
  ```

### 🤖 Assistant

⏵ Point sur l'audit final et A6.2 graine réelle

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ls -lt work/a62-graine-reelle 2>/dev/null | head -15; echo '---'; git status --short | head -20", "description": "Wait and check wave7 files", "workdir": "/home/stephane/Data13TB/stephane … [17 caractères tronqués]`

  ```
ven 18 déc 2026 12:43:53 EST
---
  ```

### 🤖 Assistant

⏵ Attente de l'avancement de la vague 7

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ls -lt work/a62-graine-reelle 2>/dev/null | head -15; git status --short | head -25; ps -eo pid,etime,pcpu,cmd | grep -E 'a62_|graine|python3' | grep -vE 'grep|docwatch|fail2ban|ebook|cal … [129 caractères tronqués]`

  ```
ven 18 déc 2026 12:44:28 EST
   2277  8-13:33:38  0.0 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   3352  8-13:33:31  0.1 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
  ```

### 🤖 Assistant

⏵ Vérification du budget T0 après nettoyage

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E 'T0 max|en-cours|roadmap|violation' | head -10", "description": "Check T0 budget and top documents", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2344    153   T1   3200  docs/pilotage/roadmap.md
  T0 max : 3896 mots (budget 4 000)
  ```

### 🤖 Assistant

⏵ Suivi de la vague 7 (audit doc, A6.2 graine réelle)

- **bash** `{"command": "sleep 30; date; git status --short | head -30; echo '---'; ls -lt work/a62-graine-reelle tools/n1_decodage_souschaines.py 2>/dev/null | head -10; ls -l reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null", "description": "Wait and check wave7 progress", "workdir": "/home/stephane/Dat … [31 caractères tronqués]`

  ```
ven 18 déc 2026 12:45:12 EST
---
-rw-------. 1 stephane stephane 22793 18 déc 12:33 tools/n1_decodage_souschaines.py
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente des premiers artefacts de la vague 7

- **bash** `{"command": "sleep 30; date; git status --short | head -30; ls -lt work/a62-graine-reelle 2>/dev/null | head -10; ls -l tools/a62_flux_int6_graine.py reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null", "description": "Wait and check wave7 outputs", "workdir": "/home/stephane/Data13TB/stephane/G … [15 caractères tronqués]`

  ```
ven 18 déc 2026 12:45:48 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente des retours de la vague 7

- **bash** `{"command": "sleep 30; date; git status --short | head -30; ls -lt work/a62-graine-reelle 2>/dev/null | head -10; ls -l tools/a62_flux_int6_graine.py reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'a62_|graine|python3 ' | grep -vE 'grep|docwatch|fail2ban| … [136 caractères tronqués]`

  ```
ven 18 déc 2026 12:46:24 EST
?? tools/a62_flux_int6_graine.py
-rw-------. 1 stephane stephane 5342 18 déc 12:46 tools/a62_flux_int6_graine.py
   3352  8-13:35:27  0.1 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
  ```

### 🤖 Assistant

⏵ Attente des résultats A6.2 graine réelle et audit final

- **bash** `{"command": "sleep 20; date; ls -lt work/a62-graine-reelle 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'a62_flux_int6_graine' | grep -v grep | head -5; git status --short | head -20", "description": "Wait and check wave7 progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/ … [9 caractères tronqués]`

  ```
ven 18 déc 2026 12:46:50 EST
?? tools/a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Point sur la vague 7

- **bash** `{"command": "sleep 20; date; ps -eo pid,etime,pcpu,cmd | grep -E 'a62_flux_int6_graine|revue_documentation|taille_documents|porte-tableaux' | grep -v grep | head -8; ls -lt work/a62-graine-reelle 2>/dev/null | head -10; git status --short | head -20", "description": "Wait and check active processes  … [73 caractères tronqués]`

  ```
ven 18 déc 2026 12:47:15 EST
?? tools/a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Attente des exécutions de la vague 7

- **bash** `{"command": "sleep 30; date; ls -lt work/a62-graine-reelle 2>/dev/null | head -12; ls -l reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; git status --short | head -25", "description": "Wait and check wave7 progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:47:53 EST
?? tools/a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Attente de l'exécution A6.2 graine réelle

- **bash** `{"command": "sleep 30; date; ls -lt work/a62-graine-reelle 2>/dev/null | head -12; ls -l reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'graine|a62_flux' | grep -v grep | head -5; git status --short | head -20", "description": "Wait and check A6.2 true-se … [76 caractères tronqués]`

  ```
ven 18 déc 2026 12:48:29 EST
?? tools/a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Point sur A6.2 graine réelle et audit final

- **bash** `{"command": "sleep 30; date; ls -lt work/a62-graine-reelle 2>/dev/null | head -12; ls -l reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; git status --short | head -20; ps -eo pid,etime,pcpu,cmd | grep -E 'graine|a62_flux' | grep -v grep | head -5", "description": "Wait and check A6.2 true-se … [76 caractères tronqués]`

  ```
ven 18 déc 2026 12:49:11 EST
total 4
-rw-r--r--. 1 stephane stephane 798 18 déc 12:48 pre_enregistrement.json
?? tools/a62_flux_int6_graine.py
1976757       00:31  0.2 bash -c time ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json
1976764       00:31  109 /home/stephane/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json
  ```

### 🤖 Assistant

⏵ Attente de la mesure A6.2 graine réelle

- **bash** `{"command": "sleep 30; date; ps -eo pid,etime,pcpu,cmd | grep -E 'a62_flux_int6_graine' | grep -v grep | head -4; ls -lt work/a62-graine-reelle | head -12; ls -l reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null", "description": "Wait and check A6.2 true-seed run", "workdir": "/home/stephane/Da … [32 caractères tronqués]`

  ```
ven 18 déc 2026 12:49:45 EST
total 8
-rw-r--r--. 1 stephane stephane 1138 18 déc 12:49 resume.txt
-rw-r--r--. 1 stephane stephane  798 18 déc 12:48 pre_enregistrement.json
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Lecture du résumé A6.2 graine réelle

- **bash** `{"command": "cat work/a62-graine-reelle/resume.txt", "description": "Read A6.2 real-seed summary", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
A6.2 int4 G=32 graine réelle — POSITIF_GRAINE_3_SUR_3 (3/3)
  modèle /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2h/base-propre.drvm · corpus /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_en_val.txt · seq 128
  politique etat top-1 init aléatoire 0.01 · seeds [0, 1, 2] · epochs 250 · lr 0.05
  flux int4_g32 = 727920 o/jeton (seuil 931737.6)
  seed      L2  fid_t1   PPL f32  PPL int4   écart%  PPL int2  porte
     0   1e-04  0.9930   32.2777   32.3338   +0.174   35.3948    OUI
     1   1e-04  0.9928   32.3484   32.3643   +0.049   35.5061    OUI
     2   1e-04  0.9774   31.8656   31.9996   +0.421   35.3325    OUI
  stabilité PPL f32 [31.8656 ; 32.3484] étendue 0.4828 · PPL int4 [31.9996 ; 32.3643] étendue 0.3647
  fidélité top-1 [0.9774 ; 0.993] · poids distincts 3/3 · L2 {'0': 0.0001, '1': 0.0001, '2': 0.0001}
  déterminisme (seed 0) : True (écart poids 0.0, écart PPL 0.0)
  contrôle int2 toutes graines chute=True · étiquettes permutées : PPL f32 34.4075 (fid 0.1896), échec confirmé=True
  original intact=True · refus nommés=True · JSON strict=True · durée 29.614 s
  ```

### 🤖 Assistant

⏵ Attente du rapport A6.2 graine réelle et de l'audit final

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md reports/a6.2-int4-graine-reelle.json 2>/dev/null; ls -lt tools/tests/test_a62_flux_int6_graine.py 2>/dev/null; echo '---'; git status --short | head -20", "description": "Wait and check A6.2 true-seed … [71 caractères tronqués]`

  ```
ven 18 déc 2026 12:50:18 EST
-rw-r--r--. 1 stephane stephane 12614 2026-12-18 12:49 reports/a6.2-int4-graine-reelle.json
-rw-------. 1 stephane stephane 8162 18 déc 12:50 tools/tests/test_a62_flux_int6_graine.py
---
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
?? reports/a6.2-int4-graine-reelle.json
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Inspection des modifications inattendues de l'audit dans deux fiches backlog

- **bash** `{"command": "git diff -- docs/pilotage/backlog/R21-memoire-travail-gist.md docs/pilotage/backlog/R44-encodeur-visuel.md | head -120", "description": "Review backlog edits made during audit", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
diff --git a/docs/pilotage/backlog/R21-memoire-travail-gist.md b/docs/pilotage/backlog/R21-memoire-travail-gist.md
index 8d0e3d462..058ae8051 100644
--- a/docs/pilotage/backlog/R21-memoire-travail-gist.md
+++ b/docs/pilotage/backlog/R21-memoire-travail-gist.md
@@ -1,7 +1,7 @@
 # R21 — Mémoire de travail et gist
 
-> **Statut** : spécifiée · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 8 pas est négative (mesuré)
-> **Ligne de roadmap** : R2.1 · **Fiche de résultat attendue** : rapport-r21-memoire-gist.md (à créer dans `reports/`)
+> **Statut** : partiel · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 8 pas est négative (mesuré)
+> **Ligne de roadmap** : R2.1 · **Fiche de résultat** : [`rapport-r21-gist.md`](../../../reports/rapport-r21-gist.md) (mesuré 04/12 : gist extractif ; restent gist appris, table d'entités, 32 sections)
 > **Résumé** : Tenir un état de résumé, une table d'entités et de faits, et un tampon en entrée.
 > **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [closed-book](../../theorie/glossaire/entrees/closed-book.md) · [span](../../theorie/
… [1193 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des rapports A6.2 graine réelle et audit final

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; git status --short | head -30; echo '---'; ls -lt work/a62-graine-reelle | head -8", "description": "Wait and check wave7 reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtr … [6 caractères tronqués]`

  ```
ven 18 déc 2026 12:50:56 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
---
total 8
-rw-r--r--. 1 stephane stephane 1138 18 déc 12:49 resume.txt
-rw-r--r--. 1 stephane stephane  798 18 déc 12:48 pre_enregistrement.json
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

### 🤖 Assistant

⏵ Revue des modifications de l'audit final (AGENTS, backlog, index, README)

- **bash** `{"command": "git diff -- AGENTS.md docs/pilotage/backlog/index.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/N4-usage-sft.md docs/pilotage/backlog/dependances.md reports/README.md | head -260", "description": "Inspect audit modifications across allowed/excluded files", "workdir":  … [50 caractères tronqués]`

  ```
diff --git a/AGENTS.md b/AGENTS.md
index 94d4a6c47..3a5ee16b7 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -23,13 +23,13 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
    `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
 2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
    rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
-   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
+   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
    résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
 3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
    tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   
… [18285 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la correction « 400 hasards » dans reports/README

- **bash** `{"command": "grep -rn \"bats\\? .*hasards\\|400\\|500\" reports/rapport-sonde-atomes-3b.md reports/rapport-sonde-atomes.md 2>/dev/null | head -20", "description": "Verify hasards count in sonde atomes report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
reports/rapport-sonde-atomes-3b.md:6:> **Contrôle de la table** : la table 14 → 7 bat 400 regroupements aléatoires de même taille à partir de la couche 12 (p 0,0025–0,055), pas à la couche 0 (p 0,26–0,32) — la structure est **construite par la profondeur**, pas un effet de fréquence (§ 4 bis).
reports/rapport-sonde-atomes-3b.md:64:La cible 7 est une **projection linéaire** de la cible 14 : un regroupement en 7 dimensions peut être plus lisible simplement parce qu'il débruite, sans que la table a priori soit la bonne. Contrôle : **400 regroupements aléatoires** des 14 atomes en 7 groupes de **même taille** (2, 1, 1, 3, 2, 4, 1), même sonde, même couche (`tools/table_14_7_controle.py`, [JSON](sonde-atomes-3b-table.json)).
reports/rapport-sonde-atomes-3b.md:78:**Réserves.** 14 tests non corrigés (7 couches × 2 sondes) : au seuil de Bonferroni 0,0036, seul le point L36/B (0,0025) passe ; l'argument est la **tendance**, pas un point. Les regroupements gardent les tailles de la table ; une table de tailles différentes n'est pas testée, et 400 tirages ne résolvent pas un p en dessous de 0,0025. (Un premier passage à 500 tirages avait donné les mêmes conclusions ; c'est 400 que le JSON et 
… [251 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente des rapports finaux de la vague 7

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-a6.2-int4-graine-reelle.md 2>/dev/null; git status --short | head -30; echo '---'; git diff --stat | tail -10", "description": "Wait and check final wave7 files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:51:38 EST
-rw-------. 1 stephane stephane 7861 2026-12-18 12:51 reports/rapport-a6.2-int4-graine-reelle.md
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
---
 AGENTS.md                                         | 4 ++--
 docs/pilotage/backlog/A6.2-moe-local.md           | 4 ++--
 docs/pilotage/backlog/N4-usage-sft.md             | 2 +-
 docs/pilotage/backlog/R21-memoire-travail-gist.md | 4 ++--
 docs/pilotage/backlog/R44-encodeur-visuel.md      | 2 +-
 docs/pilotage/backlog/dependances.md              | 4 ++--
 docs/pilotage/backlog/index.md                    | 2 +-
 reports/README.md                                 | 6 +++---
 8 files changed, 14 insertions(+), 14 deletions(-)
  ```

### 🤖 Assistant

⏵ Lecture du verdict A6.2 graine réelle

- **bash** `{"command": "sed -n '1,20p' reports/rapport-a6.2-int4-graine-reelle.md", "description": "Read A6.2 true-seed verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3**
- **Chiffre** : pour les 3 graines (0, 1, 2), la qualité int4 G=32 reste **≤ 1,01 × la PPL f32 du même seed** et le flux vaut **727 920 o/jeton ≤ 931 737,6** → **verdict pré-enregistré POSITIF_GRAINE_3_SUR_3** ; aucun négatif nommé.
- **Chiffre par seed** : seed 0 PPL f32 **32,2777** / int4 **32,3338** (écart **+0,174 %**, seuil 32,600477) ; seed 1 **32,3484** / **32,3643** (+0,049 %, seuil 32,671884) ; seed 2 **31,8656** / **31,9996** (+0,421 %, seuil 32,184256).
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json` → **29,614 s** (CPU, 1 thread), JSON strict sans NaN/Inf ; tests **5 verts** en **7,251 s** (`~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v`).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts), corpus `data/corpus_en_val.txt`, splits disjoints 0..2048 / 10000..10512 / 20000..21024 (fuite 0), seq 128, politique linéaire `etat` top-1, **init aléatoire `0.01 * torch.randn(..., generator=g)`**, 250 époques, lr 0,05, L2 choisie sur dev (1e-4 pou
… [2216 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration du verdict A6.2 graine réelle (3/3) dans les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\nrep('docs/pilotage/backlog/A6.2-moe-local.md',[\n(\"seuil relatif du CLI co … [4916 caractères tronqués]`

  ```
en-cours · 1782 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ❌ 1 anomalie(s) :
     · puce > 80 mots : **A6.2 — flux, routage, quantification (17–18/12).** Flux 16
2799 reports/README.md
  ```

### 👤 Utilisateur

Agent f84d95c3-8a95-4ed3-937c-39e556768a38 sent a message: 
A6.2 int4 G=32 graine réelle terminé : POSITIF_GRAINE_3_SUR_3 (critère pré-enregistré).
- Politique linéaire `etat` top-1 réentraînée avec init aléatoire W,b = 0.01*randn(generator=g), torch.manual_seed(seed), seeds 0/1/2, mêmes hyperparamètres (250 époques, lr 0.05, L2 choix dev 1e-4 pour les 3, splits 0/2048, 10000/512, 20000/1024, seq 128, corpus data/corpus_en_val.txt, modèle work/n2h/base-propre.drvm, CPU 1 thread).
- Résultats par seed (PPL f32 / PPL int4 G=32 / écart / seuil 1,01×f32 / fidélité top-1) : seed 0 32,2777 / 32,3338 / +0,174 % / 32,600477 / 0,9930 ; seed 1 32,3484 / 32,3643 / +0,049 % / 32,671884 / 0,9928 ; seed 2 31,8656 / 31,9996 / +0,421 % / 32,184256 / 0,9774. Flux int4 G=32 = 727 920 o/jeton (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense 37 269 504) ≤ 931 737,6, indépendant de la graine. Stabilité : étendues PPL f32 0,4828 et int4 0,3647 ; poids distincts 3/3 (écart max W 0,058–0,073).
- Contrôles négatifs : int2 G=32 PPL 35,3948 / 35,5061 / 35,3325 (chute confirmée 3/3) ; étiquettes permutées (seed 0, L2 1e-4) fidélité top-1 0,1896, PPL f32 34,4075 (+6,598 % vs seuil 32,600477), échec confirmé. Déterminisme seed 0 : écart max poids 0,0, empreinte identique, PPL 32,2777 deux fois, fidélité identique. Modèle original intact (SHA+empreinte), 8 refus nommés, JSON strict OK.
- Commande : ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json → 29,614 s. Tests : ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v → 5 tests OK en 7,251 s.
- Fichiers créés (aucun existant modifié, aucun commit) : tools/a62_flux_int6_graine.py, tools/tests/test_a62_flux_int6_graine.py, reports/rapport-a6.2-int4-graine-reelle.md, reports/a6.2-int4-graine-reelle.json, work/a62-graine-reelle/pre_enregistrement.json et resume.txt.
- Limites : petit modèle 11,8 M, un corpus anglais, 1 024 jetons test, 3 graines, init faible 0,01, PTQ sans calibration, flux en octets ; aucune généralisation au 30B, pas de FR/wikitext2.
- Ligne pour en-cours (≤60 mots) : A6.2 int4 G=32 : graine réelle testée (init aléatoire 0,01, seeds 0/1/2) — porte tenue 3/3 (PPL int4 31,9996–32,3643 vs f32 31,8656–32,3484, écart ≤0,42 %, flux 727 920 ≤ 931 737,6) ; contrôles int2/étiquettes permutées et déterminisme OK ; JSON+rapport créés, aucun commit.

### 🤖 Assistant

⏵ Raccourcissement de la puce A6.2 après ajout graine réelle

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nold=\"- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton ; routage ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12 … [1343 caractères tronqués]`

  ```
en-cours · 1776 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

### 👤 Utilisateur

Background subagent f84d95c3-8a95-4ed3-937c-39e556768a38 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — POSITIF_GRAINE_3_SUR_3 : int4 G=32 tient sur les 3 seeds (0,1,2) avec politique à init aléatoire 0,01 ; PPL f32/int4 : 32,2777/32,3338 (+0,174 %), 32,3484/32,3643 (+0,049 %), 31,8656/31,9996 (+0,421 %) ; flux 727 920 ≤ 931 737,6 o/jeton.
2. fichiers — tools/a62_flux_int6_graine.py ; tools/tests/test_a62_flux_int6_graine.py ; reports/rapport-a6.2-int4-graine-reelle.md ; reports/a6.2-int4-graine-reelle.json ; work/a62-graine-reelle/ (pre_enregistrement.json, resume.txt).
3. mesure — ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json → 29,614 s, JSON strict OK ; tests : ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v → 5 tests OK en 7,251 s.
4. contrôle négatif — int2 G=32 : PPL 35,3948/35,5061/35,3325 (chute confirmée 3/3) ; étiquettes permutées : fidélité 0,1896, PPL f32 34,4075 (+6,598 % vs seuil 32,600477), échec confirmé ; déterminisme seed 0 : écart poids 0,0, PPL 32,2777 deux fois.
5. ce qui pourrait le rendre faux — 3 seeds seulement, init faible 0,01 (politiques proches), un corpus anglais, 1 024 jetons test, PTQ sans calibration, flux compté en octets.
6. limites — petit modèle local 11,8 M uniquement, pas de FR/wikitext2 ni 30B, pas de latence matérielle.
7. prochaine action — tester la robustesse de graine sur wikitext2/FR, avec calibration/QAT, puis transposer au 30B.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : A6.2 int4 G=32 : graine réelle testée (init aléatoire 0,01, seeds 0/1/2) — porte tenue 3/3 (PPL int4 31,9996–32,3643 vs f32 31,8656–32,3484, écart ≤0,42 %, flux 727 920 ≤ 931 737,6) ; contrôles int2/étiquettes permutées et déterminisme OK ; JSON+rapport créés, aucun commit.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

### 🤖 Assistant

⏵ Point sur l'audit final et préparation du commit vague 7

- **bash** `{"command": "date; git status --short | head -30; echo '---'; git diff --stat | tail -15; python3 tools/revue_documentation.py 2>&1 | tail -5; python3 tools/sessions.py --check | tail -2; python3 tools/taille_documents.py 2>&1 | tail -3", "description": "Check audit changes and validators", "workdir … [53 caractères tronqués]`

  ```
ven 18 déc 2026 12:52:19 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
---
 AGENTS.md                                         | 4 ++--
 docs/pilotage/backlog/A6.2-moe-local.md           | 6 +++---
 docs/pilotage/backlog/N4-usage-sft.md             | 2 +-
 docs/pilotage/backlog/R21-memoire-travail-gist.md | 4 ++--
 docs/pilotage/backlog/R44-encodeur-visuel.md      | 2 +-
 docs/pilotage/backlog/dependances.md              | 4 ++--
 docs/pilotage/backlog/index.md                    | 2 +-
 docs/pilotage/en-cours.md                         | 2 +-
 docs/pilotage/manques.md                          | 3 ++-
 docs/pilotage/roadmap-a-moteur.md                 | 2 +
… [799 caractères tronqués]
  ```

- **list_agents** `{}`

  ```
29c6617f-51ff-48d6-88d5-bd48e15cad17 [inactive] — Audit cohérence docs vivants
0eeb6148-b5c7-4dcb-b086-9a823a153109 [inactive] — A6.2 porte ÷10 quantification flux
21c78ae0-fc27-47ac-90e8-72987dbdc92f [inactive] — N4 couverture règles couverture
412fbc00-0c63-45a4-80a8-224bc199174a [inactive] — N6.6f série checkpoint chef v14
28a700c4-7d6d-447d-8127-67fa45404823 [inactive] — N1 décodage contraint par rôles
e17851a3-aa3e-4b2d-ba57-a61aa8c506ac [inactive] — A6.2 quantification flux (brief léger)
721fddf8-5b28-4d01-bb12-3cea7d856a8e [inactive] — N6.6f v14 série checkpoint (léger)
425aee4a-285a-40d5-b8f4-5cf6bdc334a7 [inactive] — N6.6f adaptateur mots v14
c0ba5e11-7a78-494e-8a6d-53c85a3414f0 [inactive] — N4.12 robustesse N4.11
3c7676a7-7e44-4f6e-a8e1-d1b667700b6d [inactive] — N6.6f calibration v14
7dde7bc7-f4fe-4f24-a241-76cf21dcc90d [inactive] — A6.2 flux int6/int4 groupés
1675720e-7cd5-4e00-be86-ecf52ac8c8cf [inactive] — N6.7 OCR brut échantillon
778e3881-ad18-4228-9a49-dc9ad5c4a5c9 [inactive] — A6.2 flux int6/int4 (incrémental)
a619f656-2491-44a5-ac0a-d1fb07c00e6a [inactive] — N4.13 diacritiques augmentation
4d47d0b0-17d9-41f5-a045-508e97833420 [inactive] — N6.6f proxy v14 complet
a
… [808 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la clôture de l'audit final

- **bash** `{"command": "sleep 15; date; git status --short | head -25; ls -l tools/tests/test_a62_flux_int6_graine.py 2>/dev/null", "description": "Wait for audit final report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:52:46 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/INDEX.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
-rw-------. 1 stephane stephane 8162 18 déc 12:50 tools/tests/test_a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Attente du rapport de l'audit final

- **bash** `{"command": "sleep 15; date; git status --short | head -20", "description": "Wait for audit completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:53:08 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/INDEX.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Validation du test A6.2 graine réelle et mise à jour des compteurs

- **bash** `{"command": "set +e\ntimeout 120 ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine 2>&1 | tail -5; echo \"graine:$?\"\npython3 - <<'PY'\nimport pathlib,re\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nt=t.replace(\"| fichiers / JSON de résultats | **1162** / **1 … [974 caractères tronqués]`

  ```
.....
----------------------------------------------------------------------
Ran 5 tests in 7.155s

OK
graine:0
  en-cours · 1779 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 🤖 Assistant

⏵ Point sur l'audit final et préparation du commit vague 7

- **bash** `{"command": "sleep 15; date; git status --short | head -25; echo '---'; ls -l reports/INDEX.md reports/README.md", "description": "Wait and check audit completion status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:53:54 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/INDEX.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
---
-rw-r--r--. 1 stephane stephane 164061 18 déc 12:52 reports/INDEX.md
-rw-r--r--. 1 stephane stephane  24362 18 déc 12:52 reports/README.md
  ```

### 🤖 Assistant

⏵ Attente du rapport final de l'audit

- **bash** `{"command": "sleep 15; date; git status --short | head -20; ls -lt /tmp/dsh-* 2>/dev/null | head -5", "description": "Wait for audit final report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:54:15 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/INDEX.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
-rw-r--r--. 1 stephane stephane 44068 14 déc 17:20 /tmp/dsh-pkgs.txt
-rw-r--r--. 1 stephane stephane    13 14 déc 17:09 /tmp/dsh-web-open.log
-rw-r--r--. 1 stephane stephane  1706 11 déc 09:36 /tmp/dsh-boot-panini.log

/tmp/dsh-subprocess-launch-DFcj5h:
  ```

### 🤖 Assistant

⏵ Attente de la conclusion de l'audit final

- **bash** `{"command": "sleep 20; date; git status --short | head -20", "description": "Wait for audit completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 12:54:41 EST
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap.md
 M reports/INDEX.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? reports/rapport-a6.2-int4-graine-reelle.md
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
  ```

### 🤖 Assistant

⏵ Vérification des processus de l'audit final

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'revue_documentation|taille_documents|porte-tableaux|verifier_schemas|index_reports|python3' | grep -vE 'grep|docwatch|fail2ban|ebook|calibre' | head -12; date", "description": "Check running processes for audit agent", "workdir": "/home/stephane/Data … [30 caractères tronqués]`

  ```
2277  8-13:44:01  0.0 /usr/bin/python3.13 /usr/sbin/firewalld --nofork --nopid
   3352  8-13:43:54  0.1 /usr/bin/python3 /home/stephane/.local/share/pipewire-eq/eqdaemon.py
ven 18 déc 2026 12:54:51 EST
  ```

### 🤖 Assistant

⏵ Demande de clôture à l'audit final et validations globales

- **send_message** `{"agent_id": "71aa6ae0-afc6-463b-9861-b2c5d8c73521", "message": "Merci de conclure maintenant avec ton rapport de 10 lignes ; ne modifie plus aucun fichier. Les validateurs passent de notre côté."}`

  ```
message delivered to agent 71aa6ae0-afc6-463b-9861-b2c5d8c73521
  ```

- **bash** `{"command": "python3 tools/verifie_en_cours.py && python3 tools/revue_documentation.py 2>&1 | tail -3 && bash tools/porte-tableaux.sh 2>&1 | tail -3 && python3 tools/taille_documents.py 2>&1 | tail -3 && python3 tools/verifie_journal.py | tail -2 && python3 tools/verifier_schemas.py 2>&1 | tail -2 & … [259 caractères tronqués]`

  ```
en-cours · 1779 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ 2461 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6756 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  journal · 76 jour(s) · 466 session(s) · 4822 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sourc
… [379 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit de la vague 7 (audit final, A6.2 graine réelle 3/3)

- **bash** `{"command": "git add docs reports tools AGENTS.md && python3 tools/verifie_etat_a_jour.py --index && git commit -m \"Vague 7 — audit final docs (AGENTS/backlog/README), A6.2 int4 graine réelle 3/3 ; 1 163 fiches / 1 641 JSON\" | tail -5; echo \"RC:${PIPESTATUS[0]}\"", "description": "Commit wave7 re … [85 caractères tronqués]`

  ```
✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-3095]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 👤 Utilisateur

Agent 71aa6ae0-afc6-463b-9861-b2c5d8c73521 sent a message: 
⏵ 1. fait — 15 édits ciblés sur 8 fichiers + INDEX régénéré (9 fichiers) ; ~19 écarts relevés, corrigés ici ou listés ligne 6 ; toutes les commandes demandées RC=0 au dernier contrôle.
2. fichiers — AGENTS.md, reports/README.md, reports/INDEX.md (via index_reports.py), docs/pilotage/backlog/{A6.2-moe-local,N4-usage-sft,R21-memoire-travail-gist,R44-encodeur-visuel,dependances,index}.md ; aucun autre fichier édité par moi (en-cours, manques, roadmap-a, roadmap et A6.2 l.26 modifiés en parallèle par une autre session).
3. mesure — revue_documentation.py RC=0 (1163 fiche(s)/1641 JSON/162 doc(s)/113 porte(s)/8 chapitre(s) ; « ✅ tout passe ») ; taille_documents.py RC=0 (« ✅ tous les documents chargeables sont dans leur budget », reports/README 2 799/2 800 mots, T0 3 907/4 000) ; porte-tableaux.sh RC=0 (2 461 fichiers, 6 756 liens, page du 2026-12-18) ; verifier_schemas.py RC=0 (503 docs, 70 SVG, 2 sources) ; index_reports.py --verifier RC=0 (aucune sortie).
4. contrôle négatif — script maison : 506 fichiers, 5 730 liens, 70 ancres, 0 cassé ; verifie_backlog.py 50 fiches/68 arêtes/frontière 3, verifie_en_cours.py 1 771 mots, verifie_journal.py 76 j/466 sessions, tous RC=0 ; aucun fichier hors périmètre édité par moi, aucun nouveau document, aucun git add/commit ; INDEX régénéré par l'outil après ajout concurrent ; compteurs disque réels : 1 163 reports/*.md, 1 641 reports/*.json, 162 docs vivants (503 md hors archive − README − 336 cartes glossaire), 113 portes.
5. ce qui pourrait le rendre faux — arbre partagé modifié pendant l'audit (en-cours, manques, roadmap-a, roadmap, A6.2 l.26, reports/README l.113 + 4 fichiers non suivis a6.2-graine) : compteurs/diff peuvent encore bouger ; INDEX inclut la fiche non suivie rapport-a6.2-int4-graine-reelle.md ; « 162 docs » dépend de l'exclusion des 336 cartes ; int4 ÷10 seulement sur corpus de référence (robustesse FR/EN2 négative) ; 43,8 s vs 44,12 s ; cascade B13 issue de 2 fiches ; pas de passe complète des portes.
6. limites — écarts non corrigés (hors périmètre/datés) : en-cours.md l.19 « 1 868 mots »→1 771, l.47 « N4.11–N4.14 »→N4.11–15, l.48 « v14 pièces 1–3 »→1–4, l.62 43,8 s→44,12 s, l.78 A6.2 « ÷10 reste ouvert » périmé (int4 réf. atteint), l.59 « 162 (hors archive et README) » omet les cartes ; references-non-regression l.67 43,8 s ; roadmap-a l.5 résumé « ÷10 non atteinte » ; roadmap-b l.30 cascade 0,6130/0,7574 vs 0,9415/0,7539 ; roadmap-n résumé N4.9/N4.10 omet N4.11–15 et N6.3b3 confond MLP/token (b4) ; roadmap l.38 critère palier 1 v1 obsolète et « R31 ou multi-seed » ; manques l.46 « 7/7 accentués » (N4.13 78/80, reste 2), l.47 pièces 1–2/1–3+proxy→1–4 ; natif-plan §10 daté 17/12 (v14 audit seul, texte brut non conservé, budgets 2 775/956) et rapport-n6-7-ocr-brut daté « campagne non lancée » non réécrits ; backlog : N4 l.20/l.33 redondant, index l.11 « lignes ouvertes A/B/N » (10/17 mesurées), R21 §Documents encore au futur.
7. prochaine action — intégrer/committer le résultat concurrent graine réelle (fiche/JSON/outils + INDEX), appliquer les corrections listées dans les fichiers hors périmètre, puis relancer les 5 outils et la passe complète des 113 portes avant clôture.
8. diff d'état — Audit doc 18/12 : liens/ancres 0 cassé, budgets T1 OK (README 2 799/2 800, T0 3 907/4 000), INDEX régénéré, 9 fichiers corrigés ; reste renvois en-cours (1 868→1 771 mots ; N4.11–15 ; v14 1–4 ; 43,8→44,12 s ; A6.2 ÷10).
9. commit — aucun (pas de git add, aucun nouveau document ; modifications laissées dans l'arbre de travail).
10. blocage — aucun ; rouge transitoire réglé par la session concurrente (compteurs en-cours passés à 1 163/1 641, revue RC=0 à cet instant).

### 👤 Utilisateur

Background subagent 71aa6ae0-afc6-463b-9861-b2c5d8c73521 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — 15 édits ciblés sur 8 fichiers + INDEX régénéré (9 fichiers) ; ~19 écarts relevés, corrigés ici ou listés ligne 6 ; toutes les commandes demandées RC=0 au dernier contrôle.
2. fichiers — AGENTS.md, reports/README.md, reports/INDEX.md (via index_reports.py), docs/pilotage/backlog/{A6.2-moe-local,N4-usage-sft,R21-memoire-travail-gist,R44-encodeur-visuel,dependances,index}.md ; aucun autre fichier édité par moi (en-cours, manques, roadmap-a, roadmap et A6.2 l.26 modifiés en parallèle par une autre session).
3. mesure — revue_documentation.py RC=0 (1163 fiche(s)/1641 JSON/162 doc(s)/113 porte(s)/8 chapitre(s) ; « ✅ tout passe ») ; taille_documents.py RC=0 (« ✅ tous les documents chargeables sont dans leur budget », reports/README 2 799/2 800 mots, T0 3 907/4 000) ; porte-tableaux.sh RC=0 (2 461 fichiers, 6 756 liens, page du 2026-12-18) ; verifier_schemas.py RC=0 (503 docs, 70 SVG, 2 sources) ; index_reports.py --verifier RC=0 (aucune sortie).
4. contrôle négatif — script maison : 506 fichiers, 5 730 liens, 70 ancres, 0 cassé ; verifie_backlog.py 50 fiches/68 arêtes/frontière 3, verifie_en_cours.py 1 771 mots, verifie_journal.py 76 j/466 sessions, tous RC=0 ; aucun fichier hors périmètre édité par moi, aucun nouveau document, aucun git add/commit ; INDEX régénéré par l'outil après ajout concurrent ; compteurs disque réels : 1 163 reports/*.md, 1 641 reports/*.json, 162 docs vivants (503 md hors archive − README − 336 cartes glossaire), 113 portes.
5. ce qui pourrait le rendre faux — arbre partagé modifié pendant l'audit (en-cours, manques, roadmap-a, roadmap, A6.2 l.26, reports/README l.113 + 4 fichiers non suivis a6.2-graine) : compteurs/diff peuvent encore bouger ; INDEX inclut la fiche non suivie rapport-a6.2-int4-graine-reelle.md ; « 162 docs » dépend de l'exclusion des 336 cartes ; int4 ÷10 seulement sur corpus de référence (robustesse FR/EN2 négative) ; 43,8 s vs 44,12 s ; cascade B13 issue de 2 fiches ; pas de passe complète des portes.
6. limites — écarts non corrigés (hors périmètre/datés) : en-cours.md l.19 « 1 868 mots »→1 771, l.47 « N4.11–N4.14 »→N4.11–15, l.48 « v14 pièces 1–3 »→1–4, l.62 43,8 s→44,12 s, l.78 A6.2 « ÷10 reste ouvert » périmé (int4 réf. atteint), l.59 « 162 (hors archive et README) » omet les cartes ; references-non-regression l.67 43,8 s ; roadmap-a l.5 résumé « ÷10 non atteinte » ; roadmap-b l.30 cascade 0,6130/0,7574 vs 0,9415/0,7539 ; roadmap-n résumé N4.9/N4.10 omet N4.11–15 et N6.3b3 confond MLP/token (b4) ; roadmap l.38 critère palier 1 v1 obsolète et « R31 ou multi-seed » ; manques l.46 « 7/7 accentués » (N4.13 78/80, reste 2), l.47 pièces 1–2/1–3+proxy→1–4 ; natif-plan §10 daté 17/12 (v14 audit seul, texte brut non conservé, budgets 2 775/956) et rapport-n6-7-ocr-brut daté « campagne non lancée » non réécrits ; backlog : N4 l.20/l.33 redondant, index l.11 « lignes ouvertes A/B/N » (10/17 mesurées), R21 §Documents encore au futur.
7. prochaine action — intégrer/committer le résultat concurrent graine réelle (fiche/JSON/outils + INDEX), appliquer les corrections listées dans les fichiers hors périmètre, puis relancer les 5 outils et la passe complète des 113 portes avant clôture.
8. diff d'état — Audit doc 18/12 : liens/ancres 0 cassé, budgets T1 OK (README 2 799/2 800, T0 3 907/4 000), INDEX régénéré, 9 fichiers corrigés ; reste renvois en-cours (1 868→1 771 mots ; N4.11–15 ; v14 1–4 ; 43,8→44,12 s ; A6.2 ÷10).
9. commit — aucun (pas de git add, aucun nouveau document ; modifications laissées dans l'arbre de travail).
10. blocage — aucun ; rouge transitoire réglé par la session concurrente (compteurs en-cours passés à 1 163/1 641, revue RC=0 à cet instant).

### 🤖 Assistant

⏵ Attente de la fin du commit vague 7 avant corrections résiduelles

- **job_output** `{"job_id": "bash-3095", "wait": true, "timeout_ms": 180000}`

  ```
create mode 100644 journal/sessions/f84d95c3-8a95-4ed3-937c-39e556768a38/rapport.md
 create mode 100644 reports/a6.2-int4-graine-reelle.json
 create mode 100644 reports/rapport-a6.2-int4-graine-reelle.md
 create mode 100644 tools/a62_flux_int6_graine.py
 create mode 100644 tools/tests/test_a62_flux_int6_graine.py
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Application des corrections résiduelles signalées par l'audit

- **bash** `{"command": "date; echo '--- en-cours lines ---'; sed -n '15,90p' docs/pilotage/en-cours.md | grep -nE '1 868|1 771|N4\\.11|v14|43,8|44,12|÷10|documents de|A6\\.2|R31|multi-seed' | head -30; echo '--- references ---'; grep -n \"43,8\" docs/pilotage/references-non-regression.md; echo '--- roadmap-a s … [344 caractères tronqués]`

  ```
ven 18 déc 2026 12:58:53 EST
--- en-cours lines ---
1:- **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
5:- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, état 1 868 mots, backlog 50/68/3) ; vagues 1–7 livrées : N4.11–15, A6.2 int4 + robustesse FR/EN2 + graine réelle 3/3, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75/76 + pont 0,4753 + diagnostic PDF vectoriel (N6.7 clos), audit final docs ; passe complète des 113 portes à lancer.
27:- **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
28:- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 % ; routage ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 → porte ÷10 vs top-2 atteinte sur le corpus de référence** ; **graine réelle 3/3** 
… [12188 caractères tronqués]
  ```

- **bash** `{"command": "echo '--- natif-plan ---'; sed -n '1,25p' docs/pilotage/natif-plan.md; grep -n \"v14\\|texte brut\\|audit\\|2 775\\|956\\|budget\" docs/pilotage/natif-plan.md | head -20; echo '--- rapport-n6-7-ocr-brut ---'; sed -n '1,14p' reports/rapport-n6-7-ocr-brut.md; echo '--- R21 fiche tail ---' … [359 caractères tronqués]`

  ```
--- natif-plan ---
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
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 strict, V14 ≥ 0,50, aucune boucle (12/
… [9326 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des valeurs B13 et des lignes résiduelles avant corrections

- **bash** `{"command": "sed -n '20,36p' docs/pilotage/roadmap-b-intelligence.md; echo '---'; grep -rn \"0,6130\\|0,7574\\|0,9415\\|0,7539\" reports/rapport-pensee*.md reports/README.md docs/pilotage/roadmap-b-intelligence.md docs/implantation/moteur-de-pensee.md 2>/dev/null | head -20; echo '---'; grep -n \"b3 … [205 caractères tronqués]`

  ```
| **B3** | le plan et la dynamique | ✅ **close** | aucune — le plan résiste (0,43), la ligne est close |
| **B4** | les opérateurs abstraits : négation, composition, [LoRA](../theorie/glossaire/entrees/lora.md) | ✅ **close** | aucune — six mesures, le LoRA **inverse** la lecture |
| **B5** | la sémantique des jeux : contrat [RSN-jeu](../theorie/glossaire/entrees/rsn-jeu.md), cinq niveaux, bruit | ✅ | aucune — 112 items, **100 %** au niveau 4 |
| **B6** | la logique dans la pensée : règles, recherche, cartes, invariance | ✅ | aucune — perft, **3/3** mats, dames **20/20**, cartes **79,7 %** |
| **B7** | les langues : 71 langues, 1 433 couples, 449 surfaces | ✅ | aucune — **449/449**, **11/11** paires invariantes |
| **B8** | les maîtres : 17 principes, 9 sources, livre, parties | ✅ | aucune — livre **10/10**, go 9×9 **10/10** contre 3/10, cartes **44,7 %** |
| **B9** | le banc externe et l'[élève](../theorie/glossaire/entrees/eleve.md) natif : DeepSeek, 610/910 prompts | ✅ | resserrer la transition **9,23–9,96 M** ; porter le masque dans le trainer |
| **B10** | le protocole sémantique : encodeur `z`, décodeur, raisonnement | ✅ / ❌ / ⏳ | **B10.3 bloqué** ; 5 leviers : l'**objectif mo
… [6048 caractères tronqués]
  ```


  ```
1   4 # En ce moment
  2   0 
  3 192 **Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence ; robustesse négative FR/wikitext2/corpus_en ; **N4.13–15** 7
  4   0 
  5  19 > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
  6  18 > **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
  7  16 > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.
  8   0 
  9   4 ## Sessions en cours
 10   0 
 11   9 ### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*
 12   0 
 13   6 - **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
 14  20 - **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.
 15  23 - **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
 16  16 - **Ambition** : un état court, fiable
… [3956 caractères tronqués]
  ```


  ```
diff --git a/AGENTS.md b/AGENTS.md
index 94d4a6c47..3a5ee16b7 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -23,13 +23,13 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
    `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
 2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
    rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
-   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
+   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
    résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
 3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
    tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   
… [3958 caractères tronqués]
  ```


  ```
ven 18 déc 2026 12:58:53 EST
--- en-cours lines ---
1:- **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
5:- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, état 1 868 mots, backlog 50/68/3) ; vagues 1–7 livrées : N4.11–15, A6.2 int4 + robustesse FR/EN2 + graine réelle 3/3, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75/76 + pont 0,4753 + diagnostic PDF vectoriel (N6.7 clos), audit final docs ; passe complète des 113 portes à lancer.
27:- **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
28:- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 % ; routage ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 → porte ÷10 vs top-2 atteinte sur le corpus de référence** ; **graine réelle 3/3** 
… [3958 caractères tronqués]
  ```


  ```
--- natif-plan ---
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
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 strict, V14 ≥ 0,50, aucune boucle (12/
… [3957 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des lignes exactes à corriger (natif-plan, R21, manques, roadmap)

- **bash** `{"command": "echo '=== natif-plan 210-245 ==='; sed -n '210,245p' docs/pilotage/natif-plan.md; echo '=== manques 38-56 ==='; sed -n '38,56p' docs/pilotage/manques.md; echo '=== roadmap 35-42 ==='; sed -n '35,42p' docs/pilotage/roadmap.md; echo '=== roadmap-n top 1-12 ==='; sed -n '1,12p' docs/pilota … [319 caractères tronqués]`

  ```
=== natif-plan 210-245 ===
  archive 2,7856 conservée ; v4 **A refusé pour tous** (q28 R1 24/25 + trigrammes 4 ; 142m R2/R3 ;
  73 M/34 M refusés ; contrôles refusés), **B échoue** → palier 1 **non validé** ; note : 34 M est
  un checkpoint RoPE rechargé avec `charge_rope` en confirmation : refusé R2 (0,0920), verdict
  inchangé.
- **N6.6f preuve** ([Python](../../reports/rapport-rsn-preuve.md) ·
  [Rust](../../reports/rapport-rsn-preuve-rust.md)) : `preuve` exécuté en Python et Rust ; parité
  **42/42** verdict+code+preuve+trace, **36/36** altérées rejetées, **6/6** refus typés, **3/3**
  articles DUDH document identique octet pour octet, RSN lié par sha256, 22/22 contrôles,
  `porte-rsn` **12 cas**, `cargo test --release` **174** ; `v14` : audit seulement (chef sous le
  lexique, checkpoint/adaptateur/calibration manquants).
- **N1 surface neutre / adaptateur / décodage** : projection neutre **0** fuite langue/span/surface
  (2 438 → 0), 171/171 prédications conservées, miroir sémantique 28/64 inchangé, annotation
  assistée 64/64 non sémantique ([fiche](../../reports/rapport-n1-surface-v2.md)) ; `N1Neural`
  avec repli **8/8**, défaut inchangé, 9/61 réel, 2/28 replis
  ([fiche](
… [6457 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' docs/pilotage/backlog/R21-memoire-travail-gist.md", "description": "Read R21 fiche full for future-tense cleanup", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# R21 — Mémoire de travail et gist

> **Statut** : partiel · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 8 pas est négative (mesuré)
> **Ligne de roadmap** : R2.1 · **Fiche de résultat** : [`rapport-r21-gist.md`](../../../reports/rapport-r21-gist.md) (mesuré 04/12 : gist extractif ; restent gist appris, table d'entités, 32 sections)
> **Résumé** : Tenir un état de résumé, une table d'entités et de faits, et un tampon en entrée.
> **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [closed-book](../../theorie/glossaire/entrees/closed-book.md) · [span](../../theorie/glossaire/entrees/span.md).

## Le besoin

Sans gist, le modèle ne comprend pas un document en plusieurs sections. N5 est négatif : le réseau ne retient pas le signal à 8 pas, mais le tampon gelé lit +0,879. Il faut donc commencer par le tampon, pas par un entraînement de mémoire.

## Le contrat

| élément | contenu |
|---|---|
| **entrée** | les sections lues (R01), les états de section (R11) et une question éventuelle |
| **sortie** | un gist : résumé, entités, faits, dates, citations ; état borné |
| **coût** | coût linéaire en sections ; le gist ne 
… [1278 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction des extraits exacts pour les dernières corrections documentaires

- **bash** `{"command": "sed -n '1,8p' docs/pilotage/roadmap-a-moteur.md; echo '---'; sed -n '232,242p' docs/pilotage/natif-plan.md; echo '---'; python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/backlog/N4-usage-sft.md')\nfor l in p.read_text().splitlines():\n if l.startswith('**N4.11 (18/12)**'): … [189 caractères tronqués]`

  ```
# Roadmap — programme A, le moteur (la drave, les flux)

> **Résumé.** Le moteur est **mature** : A1–A8 ont leurs mesures. Les lignes ouvertes sont **A3.4**
> (Colab bloqué), **A5.4** (ring matériel, 3/4 JTAG, carrier 0, DAC/CDR) et **A6.2** (flux et
> routage appris mesurés jusqu'à ÷2 ; porte ÷10 non atteinte, 30B non relancé). **A8.3e** est fait
> mais la règle reste opt-in. **Charger** pour une tâche A ; l'état courant est dans
> [`en-cours.md`](en-cours.md), l'index du plan dans [`roadmap.md`](roadmap.md).

---
  sonde ridge texte→RSN reel61 **0,738/0,825** (contre TF-IDF 0,984/0,992), naturel300
  **0,590/0,659** (contre 1,0) ; question→fait **0,571/0,724** (gold) et 0,500/0,632 (holdout)
  au-dessus de TF-IDF, en domaine synthétique ; contrôles au hasard ; pas d'intégration.
- **D / décisions / docs** : 3 traductions DE intégrées dans Panini (sauvegardes Qtrinet,
  métadonnées, sha256 ; Panini non committé ; Dracula FR bloquée,
  [fiche](../../reports/rapport-integration-traductions-de.md)) ; dossier décisions
  ([J4/B13/Panini/R4.4/D/Windows](../../reports/dossier-decisions-2026-12-17.md)) ; budgets docs
  réduits (reports/README 2 775, docs/README 956, carte 1 060, ressourc
… [4139 caractères tronqués]
  ```


> **Compactage de contexte** — résumé conservé :

```
## Primary Request and Intent
- Initial user request (French): “vérifie l'état du projet vs vision et roadmap”.
- Evolving request (verbatim): “met à jour les documents. n'hésites pas à simplifier et découper afin que ces documents soient facilement intégrables au contexte avec un maximum d'efficacité. Asure-toi que tout est cohérent et à jour, puis enchaine avec des tâches en subagent (contextes légers) jusqu'à 17h en autonomie totale”.
- Created active goal: id `goal-cda1d1b7-1594-4e80-9a50-ef74b4e9d37c`, revision 1, max_goal_rounds 1000. Objective: update/simplify/split Drave pilotage docs, run full validation, then pursue measured tasks from the “jamais en attente” queue via light-context subagents until 17:00.
- Session identity: DSH session `40e0ebff-e131-4bc9-8561-8c483e28d8b8`; plan at `journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md`; registered active in `en-cours`; paused session `a9775987-49a7-4c03-82b1-375e8f0c5e03` (Coût/Windows) kept.
- Current time at checkpoint: 2026-12-18 ~11:50 EST. Deadline: 17:00 EST.

## Key Technical Concepts
- Drave repo `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`, branch `s/v7` synced with `origin/s/v7`.
- AGENTS.md rules: `docs/` = method/pilotage/theory/implementation; `reports/` = measured results/JSON; `journal/` = dated narrative; `docs/pilotage/roadmap.md` + `en-cours.md` are single plan/state sources; one writer for `en-cours`; `git add` explicit, never `-A`/`commit -a`; each result needs number, measure, negative control, limits, fiche, journal, state; gates via `bash tools/toutes-les-portes.sh`, registry parsing `awk '$1 ~ /^porte-/ && $2'`; doc review `python3 tools/revue_documentation.py`, budgets `python3 tools/taille_documents.py`, tables `bash tools/porte-tableaux.sh`, schemas `python3 tools/verifier_schemas.py`, state `python3 tools/verifie_en_cours.py`, backlog `python3 tools/verifie_backlog.py`.
- Subagents 2–4 per wave, light context, no commits, cannot touch `en-cours`, `roadmap`, `AGENTS`, `journal`; principal integrates/commits. Subagent context limits are tight; use ultra-light prompts and incremental file writes (≤80 lines/tool call), no reading large JSON/NPZ via read.
- Context budgets: `AGENTS.md`+`en-cours`+one task doc ≤4000 words; `en-cours` ≤2000; roadmap split pages budgets added to `tools/taille_documents.py`.
- Time-window rule 12: discounted window 11:30–19:30 EST.
- GPU: 2× Quadro RTX 5000 16GB; GPU1 used for N4 runs, GPU0 for A6.2; CPU 40 cores. Python GPU env `~/gpu-env/bin/python`; torch CPU env `work/venv-torch/bin/python`.
- Every assistant response must begin with exactly one standalone status line `⏵ ...` (≤20 words).

## Files and Code
- Committed docs overhaul: commit `db5a68d4f` (“Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour”). Previous HEAD `ce89e8c64`.
- New roadmap split pages (living docs):
  - `docs/pilotage/roadmap-a-moteur.md` (728 words initially), `roadmap-b-intelligence.md` (684), `roadmap-n-natif.md` (956), `roadmap-r-lecteur.md` (1937).
  - `docs/pilotage/roadmap.md` reduced 8348→~2155 words (index + summary + order + queue/blockers/questions).
  - `docs/archive/roadmap-gantt-2026-11-25.md` archived Gantt; master keeps pointer.
- Updated docs: `docs/pilotage/en-cours.md` (~1736 words, 10 bullets max, 2 sessions), `docs/pilotage/programme-i.md` (I01–I13, 10 waves, 713 tests, gate 128), `docs/pilotage/programme-r.md` (state 18/12, R2.1 gist), `docs/pilotage/backlog/index.md` (50 fiches: 20 R/17 ABN/13 I), `docs/pilotage/backlog/dependances.md` rewritten concise (50/68/3, frontier A6.2/N2/N4; tables via `--tables`), `docs/pilotage/backlog/I13-interlingua-semantique.md` (vague 10), `docs/pilotage/manques.md` rewritten dated 18/12 (~734 words), `docs/pilotage/references-non-regression.md` rewritten (~675 words), `docs/README.md`, `docs/pilotage/README.md`, `docs/schemas/README.md`, `docs/methode/illustrations.md`, `reports/rap
… [12974 caractères tronqués]
```

### 👤 Utilisateur

This is an automatically generated checkpoint condensing an earlier span of the conversation to free up context. Treat the captured context as established background and build on it without restating it. Continue the task directly from the messages that follow, without acknowledging this checkpoint.

<compacted-summary>
## Primary Request and Intent
- Initial user request (French): “vérifie l'état du projet vs vision et roadmap”.
- Evolving request (verbatim): “met à jour les documents. n'hésites pas à simplifier et découper afin que ces documents soient facilement intégrables au contexte avec un maximum d'efficacité. Asure-toi que tout est cohérent et à jour, puis enchaine avec des tâches en subagent (contextes légers) jusqu'à 17h en autonomie totale”.
- Created active goal: id `goal-cda1d1b7-1594-4e80-9a50-ef74b4e9d37c`, revision 1, max_goal_rounds 1000. Objective: update/simplify/split Drave pilotage docs, run full validation, then pursue measured tasks from the “jamais en attente” queue via light-context subagents until 17:00.
- Session identity: DSH session `40e0ebff-e131-4bc9-8561-8c483e28d8b8`; plan at `journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md`; registered active in `en-cours`; paused session `a9775987-49a7-4c03-82b1-375e8f0c5e03` (Coût/Windows) kept.
- Current time at checkpoint: 2026-12-18 ~11:50 EST. Deadline: 17:00 EST.

## Key Technical Concepts
- Drave repo `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`, branch `s/v7` synced with `origin/s/v7`.
- AGENTS.md rules: `docs/` = method/pilotage/theory/implementation; `reports/` = measured results/JSON; `journal/` = dated narrative; `docs/pilotage/roadmap.md` + `en-cours.md` are single plan/state sources; one writer for `en-cours`; `git add` explicit, never `-A`/`commit -a`; each result needs number, measure, negative control, limits, fiche, journal, state; gates via `bash tools/toutes-les-portes.sh`, registry parsing `awk '$1 ~ /^porte-/ && $2'`; doc review `python3 tools/revue_documentation.py`, budgets `python3 tools/taille_documents.py`, tables `bash tools/porte-tableaux.sh`, schemas `python3 tools/verifier_schemas.py`, state `python3 tools/verifie_en_cours.py`, backlog `python3 tools/verifie_backlog.py`.
- Subagents 2–4 per wave, light context, no commits, cannot touch `en-cours`, `roadmap`, `AGENTS`, `journal`; principal integrates/commits. Subagent context limits are tight; use ultra-light prompts and incremental file writes (≤80 lines/tool call), no reading large JSON/NPZ via read.
- Context budgets: `AGENTS.md`+`en-cours`+one task doc ≤4000 words; `en-cours` ≤2000; roadmap split pages budgets added to `tools/taille_documents.py`.
- Time-window rule 12: discounted window 11:30–19:30 EST.
- GPU: 2× Quadro RTX 5000 16GB; GPU1 used for N4 runs, GPU0 for A6.2; CPU 40 cores. Python GPU env `~/gpu-env/bin/python`; torch CPU env `work/venv-torch/bin/python`.
- Every assistant response must begin with exactly one standalone status line `⏵ ...` (≤20 words).

## Files and Code
- Committed docs overhaul: commit `db5a68d4f` (“Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour”). Previous HEAD `ce89e8c64`.
- New roadmap split pages (living docs):
  - `docs/pilotage/roadmap-a-moteur.md` (728 words initially), `roadmap-b-intelligence.md` (684), `roadmap-n-natif.md` (956), `roadmap-r-lecteur.md` (1937).
  - `docs/pilotage/roadmap.md` reduced 8348→~2155 words (index + summary + order + queue/blockers/questions).
  - `docs/archive/roadmap-gantt-2026-11-25.md` archived Gantt; master keeps pointer.
- Updated docs: `docs/pilotage/en-cours.md` (~1736 words, 10 bullets max, 2 sessions), `docs/pilotage/programme-i.md` (I01–I13, 10 waves, 713 tests, gate 128), `docs/pilotage/programme-r.md` (state 18/12, R2.1 gist), `docs/pilotage/backlog/index.md` (50 fiches: 20 R/17 ABN/13 I), `docs/pilotage/backlog/dependances.md` rewritten concise (50/68/3, frontier A6.2/N2/N4; tables via `--tables`), `docs/pilotage/backlog/I13-interlingua-semantique.md` (vague 10), `docs/pilotage/manques.md` rewritten dated 18/12 (~734 words), `docs/pilotage/references-non-regression.md` rewritten (~675 words), `docs/README.md`, `docs/pilotage/README.md`, `docs/schemas/README.md`, `docs/methode/illustrations.md`, `reports/rapport-interlingua-synthese.md` title v1–10.
- `tools/taille_documents.py` budgets changed: roadmap 3200, roadmap-* 2500, programme-* 4000, backlog index 2000, dependances 1500.
- Regenerated SVGs: `docs/schemas/backlog-dependances.svg`, `docs/schemas/chantiers-decision.svg`.
- Backlog 38 files links retargeted from `../roadmap.md#...` to `../roadmap-a-moteur.md`, `roadmap-b-intelligence.md`, `roadmap-n-natif.md`, `roadmap-r-lecteur.md`.
- Doc audit (subagent `29c6617f`, finished): 31 corrections in 15 living docs + `reports/INDEX.md` regenerated (1123→1141 entries), including `docs/implantation/plan-4-fpga-40g.md` (JTAG 3/4), `docs/methode/{continuite,mission,organisation-du-depot}.md`, `docs/pilotage/{README,interlingua-6-chantiers,natif-plan,plan-interactions}.md`, `docs/produit/interactions.md`, `docs/theorie/{glossaire,interactions-modules,lecture-rapide,modele-natif,parcours,trois-mondes}.md`.
- Main fixes after audit: `docs/README.md` utilisation date 27/10→29/11; line counts vision 147, format-flux 187, resultats 54; backlog index includes I/S/L/D; fixed historical anchors in `reports/rapport-a2.6-branchement.md` and `reports/rapport-r0.7-decision.md`; N4/N6 table cells fixed; manques phrase lowercase “ne pas charger par défaut”; references label fixed.
- `reports/README.md`: added “Les fiches du 18/12” section, trimmed old rows to stay under 2800 words (currently ~2768 words; room only ~32 words).
- New result/tool files from completed tasks:
  - N4.11: `tools/generer_consignes_couverture.py`, `tools/tests/test_consignes_couverture.py` (8 OK), `reports/rapport-n4-11-couverture-regles.md`, `reports/resultats-n4-11-couverture.json`, `work/n4-couverture/`.
  - N4.12: `tools/n4_robustesse.py`, `tools/tests/test_n4_robustesse.py` (pytest 9 passed), `reports/rapport-n4-12-robustesse.md`, `reports/resultats-n4-12-robustesse.json`, `work/n4-robustesse/`.
  - N4.13: `tools/n4_diacritiques.py`, `tools/tests/test_n4_diacritiques.py` (7 passed), `reports/rapport-n4-13-diacritiques.md`, `reports/resultats-n4-13-diacritiques.json`, `work/n4-diacritiques/`.
  - N1 roles: `tools/n1_decodage_roles.py`, `tools/tests/test_n1_decodage_roles.py` (OK), `reports/rapport-n1-decodage-roles.md`, `reports/n1-decodage-roles.json`, `work/n1-roles/`.
  - A6.2 quant: `tools/a62_flux_quant.py`, `tools/tests/test_a62_flux_quant.py` (11 OK), `reports/rapport-a6.2-flux-quant.md`, `reports/a6.2-flux-quant.json`, `work/a62-flux-quant/`.
  - A6.2 int6/int4: `tools/a62_flux_int6.py`, `tools/tests/test_a62_flux_int6.py` (10 OK), `reports/rapport-a6.2-flux-int6.md`, `reports/a6.2-flux-int6.json`, `work/a62-flux-int6/`.
  - v14 checkpoint: `tools/chef_v14_serialiser.py`, `tools/tests/test_chef_v14_serialiser.py` (pytest 10 passed), `reports/chef-v14-mlp-torch.npz` (509,505 bytes, sha256 `330c22d7...`), `reports/chef-v14-mlp-torch.meta.json`, `reports/rapport-chef-v14-checkpoint.md`, `reports/chef-v14-checkpoint.json`, `work/chef-v14/predictions-entrainement.npz`.
  - v14 adapter: `tools/adaptateur_v14_mots.py`, `tools/tests/test_adaptateur_v14_mots.py` (18 OK), `reports/rapport-adaptateur-v14-mots.md`, `reports/adaptateur-v14-mots.json`, `work/adaptateur-v14/`.
  - v14 calibration: `tools/calibration_v14.py`, `tools/tests/test_calibration_v14.py` (11 OK), `reports/rapport-calibration-v14.md`, `reports/calibration-v14.json`, `work/calibration-v14/`.
  - OCR sample: `tools/ocr_brut.py`, `tools/tests/test_ocr_brut.py` (8 OK), `reports/rapport-n6-7-ocr-brut.md`, `reports/n6-7-ocr-brut.json`, `work/n6-7-ocr-brut/`.
- Pending/active task files:
  - Proxy v14 agent `4d47d0b0-17d9-41f5-a045-508e97833420`: created `tools/proxy_v14.py`, `tools/tests/test_proxy_v14.py`, `work/proxy-v14/mesure-copie.json`, `predictions-chef-dudh.npz`; report/JSON pending.
  - OCR campaign agent `aed44b73-d356-401f-9360-1e682d58433f`: created `tools/ocr_brut_campagne.py`; campaign of 76 unique French docs not yet visible complete; report/JSON pending.
- Prepared scripts:
  - `work/lancer_passe_18_12.sh`: runs all gates with `JOURNAUX=work/portes/18-12-autonomie`, refreshes heartbeat via `/tmp/refresh_hb_40e0ebff.py` every 300s, writes `work/portes/18-12-autonomie.log/.done`.
  - `/tmp/refresh_hb_40e0ebff.py`: updates plan heartbeat line.
- Session plan heartbeat last set 2026-12-18 11:10 EST; threshold 45 min; needs refresh before/at full pass.

## Errors and Fixes
- Write/edit observation policy: had to use `read` tool before overwriting `dependances.md`/others; switched to read-then-write/read-before-edit.
- roadmap-n-natif N4 row produced 5 cells after adding N4.11; fixed by merging R31 text into same action cell and trailing pipe. Also docs/README new row briefly 3 cells; fixed.
- `docs/pilotage/manques.md` violated “ne pas charger par défaut” because line break split phrase; fixed same-line lowercase.
- `references-non-regression.md` label mismatch (`journal/AAAA-MM-JJ.md` pointing `../../journal/`); changed label to `journal/`.
- Subagent context/output exhaustion failures:
  - first A6.2 quant agent `0eeb6148` failed while creating tool (no files); retried with ultra-light/grep/sed prompt -> succeeded.
  - first v14 checkpoint agent `412fbc00` failed before files; retried with strict no-large-reads/incremental prompt -> succeeded.
  - first int6 agent `7dde7bc7` failed while writing tool; retried with “≤80 lines per tool call, write/execute early” -> succeeded.
  - A6.2 retry agent `e17851a3` succeeded.
- `cout_api.py` timed out at 30s; not updated; current cost line remains 149.03$/0.148$ (1005×).
- J4/doc audit found broken historical anchors; fixed by main.
- `reports/README.md` is near budget 2800 (2768 words); trim before adding proxy/OCR campaign entries.
- Int6 doc replacement for one roadmap-a next-action string missed (row has merged 4th cell which already contains int6 result; no functional issue).

## Pending Jobs
- Finish proxy v14 subagent (`4d47d0b0-17d9-41f5-a045-508e97833420`) and integrate its report/JSON into docs (`roadmap-n`, `manques`, `en-cours` v14 bullet, `reports/README`) without exceeding 10 en-cours bullets/80 words each.
- Finish OCR campaign subagent (`aed44b73-d356-401f-9360-1e682d58433f`) of 76 unique FR docs (8 workers max); integrate exact count/refusals/durations into `roadmap-n` N6.7, `manques`, `en-cours` N4/N6 bullet, `reports/README`.
- Update `en-cours.md` counters from disk via `python3 tools/revue_documentation.py`: docs likely 162, gates 113, chapters 8, reports/JSON expected ~1153/1630 (+ proxy/campaign additions; verify exact).
- Regenerate `reports/INDEX.md` via `python3 tools/index_reports.py` after all new reports.
- Run dynamic validators: `python3 tools/revue_documentation.py`, `python3 tools/taille_documents.py`, `bash tools/porte-tableaux.sh`, `python3 tools/verifier_schemas.py`, `python3 tools/verifie_en_cours.py`, `python3 tools/verifie_journal.py`, `python3 tools/verifie_backlog.py`, `python3 tools/sessions.py --check`, `python3 tools/verifie_etat_a_jour.py`.
- Run all new tests: `python3 tools/tests/test_consignes_couverture.py`, `python3 -m pytest tools/tests/test_chef_v14_serialiser.py`, `python3 -m pytest tools/tests/test_n4_robustesse.py`, `python3 tools/tests/test_adaptateur_v14_mots.py`, `python3 tools/tests/test_calibration_v14.py`, `python3 tools/tests/test_n1_decodage_roles.py`, `python3 tools/tests/test_ocr_brut.py`, `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant tools.tests.test_a62_flux_int6` (verified individually already for most).
- Commit all pending results/docs with explicit `git add` and state updated; then run full pass `bash work/lancer_passe_18_12.sh` (takes ~2h; historical 17/12 112 gates sum 7243s=120.7 min); afterwards update `references-non-regression.md` and `en-cours` counts/last-pass row, commit final state, push `s/v7`.
- Continue autonomous task waves until 17:00 if time remains after integration/full pass; schedule freeze/full pass so final state/commit/push completes before 17:00.

## Current Work
- Just received completion of int6/int4 agent (`778e3881`); its results were already integrated into `en-cours`, `roadmap-a-moteur`, `roadmap.md`, `manques`, `A6.2 fiche`, `reports/README`.
- Also integrated N4.13, N4.12, N4.11, N1 roles, A6.2 quant, v14 checkpoint/adapter/calibration, OCR sample into docs.
- Active subagents remaining: proxy v14 (`4d47d0b0`) and OCR campaign (`aed44b73`). Both running; proxy had files but no report yet; OCR campaign script created but campaign report/files not yet observed.
- Working tree is dirty with all doc audit changes + new reports/tools/tests + pending doc integrations; uncommitted. Journal auto dirs for subagents created untracked; commit hook (`tools/archive_sessions.py`, `session_report.py`, `journal_auto.py`, `git add journal`) will handle journal.
- Current docs state: `en-cours` 1736 words, 10 bullets, 5 questions, 2 sessions, passes `verifie_en_cours`; `taille_documents` green; last `porte-tableaux` green before latest N4/int6/OCR patches (re-run before commit); `revue_documentation` currently fails only counters until updated.

## Next Step
- Wait for proxy v14 and OCR campaign subagents to finish (check `list_agents`, avoid duplicate work), integrate their results/counts into docs, update `en-cours` counters via revue, regenerate `reports/INDEX.md`, run full validation/tests, update plan heartbeat, commit with explicit `git add` (include `en-cours` + new files + journal), then launch `bash work/lancer_passe_18_12.sh` and continue toward 17:00.

## Critical Context
- Key measured results integrated:
  - N4.11: 8 rules covered, 10 held-out words, 784 train pairs: **73/80 exact (91.25%)**, E160 138/160, controls base 0/80, random 0/80, sans_règle 0/70 non-identity (10/80 repete), permute 0/80, casse inversion 0/20; zero-shot new rule still 0/98.
  - N4.12 robustness: arm A 34M 800 steps **66/80 (82.50%)**, arm B 142M 1200 steps **70/80 (87.50%)**, both ≥80%; base q28/34M 0/80; prereg timestamp 16:30:44 UTC.
  - N4.13 diacritics: 30 accented words added (no leak): **78/80 exact (97.50%)**, E160 153/160; remaining 2 fails on `île` (`î` absent); prereg sha256 `770caf7f...`; tests 7.
  - N1 roles negative: standard 9/61 exact F1 0.4308 vs known roles 8/61 F1 0.3730; roles+input bytes same 8/61; checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt`; 25 roles; do not impose mask.
  - A6.2 quant: f32 reference PPL 32.2952, top2 PPL 35.987, flux top2 9,317,376, dense 37,269,504; int8/tenseur k=1 PPL 32.0441, flux 1,164,792 = ÷7.9992 top2 / ÷31.9967 dense; f16 32.2533 flux 2,329,344 ÷4/÷16; ÷10 vs top2 not.
  - A6.2 int6/int4: **int4 G=32 k=1 PPL 32.4768 ≤ 32.618152 (1.01×32.2952), flux 727,920 o/token = ÷12.8 top2 / ÷51.2 dense → gate ÷10 vs top2 ATTEINTE locally**; int6 G=16 flux 1,164,672 ÷8; G=32 1,019,088 ÷9.14; G=64 32.4714 flux 946,320 ÷9.8459 misses 931,737.6 (6.5002 bits/param); int2 G32 PPL 35.4535; random 62.6681; 13 named refusals; tests 10.
  - v14 checkpoint: `reports/chef-v14-mlp-torch.npz` 509,505 o, 127,750 weights + 3,840 scalers, sha256 `330c22d7...`; MLP MRR 0.0209/corr +0.0878 vs lexique 0.0262/+0.1617, ridge 0.0183, null 0.0168; reload max 1.509e-7; tests 10; **sous lexique, non intégré**.
  - v14 adapter: 3 DUDH FR articles: 150 adapter words vs 146 decomp tokens, 146 matched, 0 missing, 4 extra, symmetric mismatch 1.351%, letters 97.77%, chars 79.19%; SEPARATEURS 148 tokens, 146 matched, 2 extra 0.680%; 18 tests; non-integrated.
  - v14 calibration: 3 DUDH FR: coverage mean 0.8053 (0.9412/0.6415/0.8333), inconnu mean 0.1947, inconnu_declare 3/3, confidence mean 0.2193 (pooled 0.1887, median 0.2384), statut_l3 33 vrai/9 inconnu/0 faux at τ=0.01; 11 tests; non-integrated.
  - OCR sample: 3 FR docs ≤5p, 9 pages, 13,010 chars/13,458 bytes, 87.865s (1.214/11.099/75.550), replay sha same; `tools/ocr_brut.py`; 8 tests; campaign 76 unique via `--campagne` now delegated.
- Docs audit results: 31 corrections, reports/INDEX regenerated; doc audit noted remaining ambiguities (some historical values intentionally kept); main fixed docs/README date, line counts, anchors, backlog I mention.
- Full pass history: last complete 17/12 112 gates /109 green/3 red (`indice` 859s + `melange` 105s tolerated; `sessions` circumstantial corrected/replayed green); 113th gauge `porte-interlingua` green standalone 18/12 with 128 tests 43.8s. Full pass now 113 gates; need refresh heartbeat due 45-min peremption.
- `toutes-les-portes.sh` writes registry at `$JOURNAUX/registre.txt`; never verdict via markers/tube; `work/lancer_passe_18_12.sh` prepared.
- Keep `en-cours` ≤2000 words and ≤10 bullets ≤80 words each; currently exactly 10 bullets; merge new results into existing bullets rather than adding 11th.
- User prefers simplification/decoupage for context efficiency; roadmap now master index ~2k words + per-program pages 700–2k; `reports/README` near budget.
- No final answer yet; continue autonomous work; push branch after final commit.
</compacted-summary>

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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

<system-reminder>
The available skill catalog changed. This complete catalog replaces every earlier available-skills list in this session:

<available_skills>
- `microsoft-foundry`: Deploy, evaluate, fine-tune, and manage Foundry agents end-to-end with azd: hosted agent scaffold/run/deploy, prompt agent create, batch eval, continuous eval, prompt optimizer, Agent Optimizer scaffold, agent.yaml, dataset curation from traces, model fine-tuning (SFT/DPO/RFT). USE FOR: azd ai agent, azd provision/deploy, deploy agent, hosted agent, create agent, add tool to agent, invoke agent, evaluate agent, continuous eval, continuous monitoring, agent CI/CD, optimize prompt, improve prom...
</available_skills>

Use only names in this replacement catalog. If the user names a listed skill, or the task clearly matches its description, call the `skill` tool with the exact name before acting.
A user may also invoke a skill directly; its <skill_content> block then appears in this conversation. Follow it, and do not call the `skill` tool again for that skill.
</system-reminder>

### 🤖 Assistant

⏵ Application groupée des dernières corrections documentaires

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n# en-cours\nrep('docs/pilotage/en-cours.md',[\n(\"docs remis à plat (roa … [7017 caractères tronqués]`

  ```
MISS docs/pilotage/references-non-regression.md 128 tests, 43,8 s
  en-cours · 1787 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
2799 reports/README.md
  ```

### 👤 Utilisateur

Current runtime context. This snapshot supersedes earlier runtime-context snapshots.

Current DSH file policy: danger-full-access. The DSH file sandbox does not restrict file modifications by available operations.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

### 🤖 Assistant

⏵ Correction de la dernière référence temporelle et de la fiche R21

- **bash** `{"command": "grep -n \"43,8\\|44,12\\|porte-interlingua\" docs/pilotage/references-non-regression.md | head -10; echo '---'; grep -n \"Documents à écrire\\|Ce qui est mesuré\\|Étapes\\|Portes\" docs/pilotage/backlog/R21-memoire-travail-gist.md", "description": "Locate reference duration and R21 sect … [68 caractères tronqués]`

  ```
6:> depuis l'ajout de `porte-interlingua` (128 tests, verte isolément le 18/12) ; la passe complète
66:- **Passe complète du 18/12** : `porte-interlingua` (113ᵉ porte) **verte isolément** (128 tests,
67:  43,8 s) ; la passe complète de la ligne 113 est à jouer avant de clore le cycle, et son registre
---
21:## Ce qui est mesuré
27:## Portes
44:## Étapes
50:## Documents à écrire
  ```

### 🤖 Assistant

⏵ Finalisation des corrections résiduelles (références, R21)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/references-non-regression.md'); t=p.read_text(); t=t.replace('43,8 s','44,12 s'); p.write_text(t)\np=pathlib.Path('docs/pilotage/backlog/R21-memoire-travail-gist.md'); t=p.read_text()\nt=t.replace('## Documents à écrire\\n\ … [845 caractères tronqués]`

  ```
revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ 2461 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6759 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  en-cours · 1787 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
  journal · 76 jour(s) · 468 session(s) · 4835 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ```

### 🤖 Assistant

⏵ Lancement de N4.16 : sélection diacritique incluant « î »

- **subagent** `{"description": "N4.16 diacritiques inclure î", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 35 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU 1 uniqueme … [2267 caractères tronqués]`

  ```
started subagent 43dfce04-2a40-42f9-a4d6-febe5840ee03
  ```

### 🤖 Assistant

⏵ Commit des corrections résiduelles d'audit avant N4.16

- **bash** `{"command": "git status --short | head -20; git add docs && git commit -m \"Audit docs 18/12 — corrections résiduelles (renvois en-cours, roadmap A/B/N, manques, natif-plan, R21, références)\" | tail -5; echo \"RC:${PIPESTATUS[0]}\"", "description": "Commit residual documentation corrections", "work … [56 caractères tronqués]`

  ```
M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/index.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/natif-plan.md
 M docs/pilotage/references-non-regression.md
 M docs/pilotage/roadmap-a-moteur.md
 M docs/pilotage/roadmap-b-intelligence.md
 M docs/pilotage/roadmap-n-natif.md
 M docs/pilotage/roadmap.md
 M reports/rapport-n6-7-ocr-brut.md
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-3107]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente du commit des corrections résiduelles

- **job_output** `{"job_id": "bash-3107", "wait": true, "timeout_ms": 180000}`

  ```
[s/v7 59ec5f966] Audit docs 18/12 — corrections résiduelles (renvois en-cours, roadmap A/B/N, manques, natif-plan, R21, références)
 24 files changed, 1219 insertions(+), 56 deletions(-)
 create mode 100644 journal/sessions/43dfce04-2a40-42f9-a4d6-febe5840ee03/digest.md
 create mode 100644 journal/sessions/43dfce04-2a40-42f9-a4d6-febe5840ee03/rapport.md
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Point sur N4.16 et préparation de la passe complète

- **bash** `{"command": "date; git status --short | head -20; echo '---'; ls -l --time-style=long-iso reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null; ls -lt work/n4-diacritiques2 2>/dev/null | head -12; tail -4 work/n4-diacritiques2/*.log 2>/dev/null | tail -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_di … [174 caractères tronqués]`

  ```
ven 18 déc 2026 13:05:05 EST
 M reports/rapport-n6-7-ocr-brut.md
?? tools/n4_diacritiques2.py
---
  ```

### 🤖 Assistant

⏵ Attente de l'exécution N4.16

- **bash** `{"command": "sleep 20; date; ls -lt work/n4-diacritiques2 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split' | grep -v grep | head -5; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Wait and check N4.16 execution", "work … [56 caractères tronqués]`

  ```
ven 18 déc 2026 13:05:30 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente du démarrage de l'entraînement N4.16

- **bash** `{"command": "sleep 30; date; ls -lt work/n4-diacritiques2 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split' | grep -v grep | head -5; git status --short | head -10", "description": "Wait and check N4.16 execution", "workdir": "/home/stephane/Data13TB … [26 caractères tronqués]`

  ```
ven 18 déc 2026 13:06:04 EST
 M reports/rapport-n6-7-ocr-brut.md
?? tools/n4_diacritiques2.py
  ```

### 🤖 Assistant

⏵ Suivi du sous-agent N4.16

- **bash** `{"command": "sleep 20; date; ls -lt work/n4-diacritiques2 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split|python3' | grep -vE 'grep|docwatch|fail2ban|ebook|calibre|firewalld|pipewire' | head -6; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev … [117 caractères tronqués]`

  ```
ven 18 déc 2026 13:06:30 EST
total 136
-rw-r--r--. 1 stephane stephane 38666 18 déc 13:06 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane 96180 18 déc 13:06 corpus_train_augmente.jsonl
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Vérification du script de passe complète et du heartbeat

- **bash** `{"command": "ls -l work/lancer_passe_18_12.sh /tmp/refresh_hb_40e0ebff.py 2>/dev/null; sed -n '1,80p' work/lancer_passe_18_12.sh 2>/dev/null; echo '---'; cat /tmp/refresh_hb_40e0ebff.py 2>/dev/null | head -40", "description": "Inspect prepared full-pass launcher and heartbeat script", "workdir": "/h … [47 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 325 18 déc 11:14 /tmp/refresh_hb_40e0ebff.py
-rwxr-xr-x. 1 stephane stephane 541 18 déc 11:14 work/lancer_passe_18_12.sh
#!/bin/bash
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
mkdir -p work/portes/18-12-autonomie
( while true; do python3 /tmp/refresh_hb_40e0ebff.py >/dev/null 2>&1 || true; sleep 300; done ) &
HB=$!
JOURNAUX=work/portes/18-12-autonomie bash tools/toutes-les-portes.sh > work/portes/18-12-autonomie.log 2>&1
RC=$?
kill $HB 2>/dev/null || true
python3 /tmp/refresh_hb_40e0ebff.py >/dev/null 2>&1 || true
echo "rc=$RC fin=$(date '+%F %T')" > work/portes/18-12-autonomie.done
echo "passe terminée rc=$RC $(date '+%F %T')"
---
from pathlib import Path
import re, datetime
p=Path('/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md')
t=p.read_text()
now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M EST')
t=re.sub(r"- \*\*Heartbeat\*\* : .*", f"- **Heartbeat** : {now}", t)
p.write_text(t)
  ```

### 🤖 Assistant

⏵ Examen rapide de la piste A8.3 pendant l'entraînement N4.16

- **bash** `{"command": "sed -n '1,35p' docs/pilotage/backlog/A8.3-defaut.md; echo '---'; grep -n \"Prochaine action\" -A3 docs/pilotage/backlog/A8.3-defaut.md; ls reports/rapport-a83* 2>/dev/null", "description": "Inspect A8.3 decision state and next action", "workdir": "/home/stephane/Data13TB/stephane/GitHub … [10 caractères tronqués]`

  ```
# A8.3 — Passer la règle place+perte par défaut

> **Statut** : mesurée · **Priorité** : P3 · **Programme** : A · **Dépend de** : A8.0
> **Ligne de roadmap** : A8.3 · **Fiches de résultat** :
> [`a83-defaut`](../../../reports/rapport-a83-defaut.md) et
> [`a83b-regimes`](../../../reports/rapport-a83b-regimes.md).
> **Résumé** : décider si `DRAVE_PERTE_MAX` devient le défaut ; la mesure dit **non**, pas
> encore.

## Le besoin

La règle choisit la précision du KV par couche selon la perte mesurée. Elle payait (+0,03 %
sur les dernières couches) et rendait le choix de la main. La passer par défaut ferait
bénéficier tout le monde de l'int8 tardif — à condition de ne pas déplacer les chiffres.

## L'état

**Mesurée négative** — le défaut déplace les portes épinglées de **−5,9 % à +19,5 %** ; trois
régimes sont reproductibles (f32, mélange tardif 1 %, int8 partout), et le **mélange** est un
troisième point : il **améliore deux mesures sur trois** et dégrade le mode de lot. **A8.3e
(15/12)** : la non-équivalence du lot est **corrigée** (deux causes de chemin : produit scalaire
d'attention `dot8` vs `dot8_avx` ; parenthèse f32 `Source8::Propre`) — lots 1/2/4/8 = **61,9920**
(Q8_0), **47,37
… [796 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi de N4.16 (entraînement diacritiques)

- **bash** `{"command": "date; ls -lt work/n4-diacritiques2 | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split' | grep -v grep | head -5; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Check N4.16 training progress", "workdir": "/home/stephane/D … [33 caractères tronqués]`

  ```
ven 18 déc 2026 13:06:44 EST
total 136
-rw-r--r--. 1 stephane stephane 38666 18 déc 13:06 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane 96180 18 déc 13:06 corpus_train_augmente.jsonl
1994309       00:00 98.5 /home/stephane/gpu-env/bin/python tools/n4_diacritiques2.py --etape preparer --sortie-dir work/n4-diacritiques2
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Vérification des budgets T0/T1 des documents de contexte

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | head -25", "description": "Inspect document word budgets and largest docs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
    2799    162   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2354    153   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T
… [348 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de l'exécution N4.16

- **bash** `{"command": "sleep 20; date; ls -lt work/n4-diacritiques2 2>/dev/null | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split' | grep -v grep | head -5; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Wait and check N4.16 training/eval", " … [60 caractères tronqués]`

  ```
ven 18 déc 2026 13:07:38 EST
total 160
-rw-r--r--. 1 stephane stephane  1000 18 déc 13:07 train.log
-rw-r--r--. 1 stephane stephane 10039 18 déc 13:06 manifeste.json
-rw-r--r--. 1 stephane stephane  5595 18 déc 13:06 preregistrement.md
-rw-r--r--. 1 stephane stephane 38666 18 déc 13:06 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane 96180 18 déc 13:06 corpus_train_augmente.jsonl
1994371       00:45  0.3 /home/stephane/gpu-env/bin/python tools/n4_diacritiques2.py --etape entrainer --sortie-dir work/n4-diacritiques2
1994380       00:45  107 /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py --init /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt --data /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 0.0001 --device cuda --terminateur --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/q28-diacritiques-ile.pt
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente de l'évaluation N4.16

- **bash** `{"command": "sleep 30; date; tail -4 work/n4-diacritiques2/train.log 2>/dev/null; ls -lt work/n4-diacritiques2 | head -12; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|sft_natif|eval_split' | grep -v grep | head -5; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description" … [99 caractères tronqués]`

  ```
ven 18 déc 2026 13:08:16 EST
 "paires": 1264,
 "terminateur": true
}
end 2026-12-18 18:07:50 UTC
total 554648
-rw-r--r--. 1 stephane stephane       417 18 déc 13:07 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane       980 18 déc 13:07 train_meta.json
-rw-r--r--. 1 stephane stephane      1239 18 déc 13:07 train.log
-rw-r--r--. 1 stephane stephane 567786306 18 déc 13:07 q28-diacritiques-ile.pt
-rw-r--r--. 1 stephane stephane     10039 18 déc 13:06 manifeste.json
-rw-r--r--. 1 stephane stephane      5595 18 déc 13:06 preregistrement.md
-rw-r--r--. 1 stephane stephane     38666 18 déc 13:06 corpus_train_accentue_ajoute.jsonl
-rw-r--r--. 1 stephane stephane     96180 18 déc 13:06 corpus_train_augmente.jsonl
1994834       00:21  0.8 /home/stephane/gpu-env/bin/python tools/n4_diacritiques2.py --etape evaluer --sortie-dir work/n4-diacritiques2
1994841       00:21  121 /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --sortie /home/stephane/Data13TB/stephane/Git
… [71 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du verdict N4.16

- **bash** `{"command": "sleep 30; date; ls -lt work/n4-diacritiques2 | head -12; ls -l reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n4_diacritiques2|eval_split' | grep -v grep | head -4", "description": "Wait for N4.16 evaluation result", "workdir": "/home/stephan … [36 caractères tronqués]`

  ```
ven 18 déc 2026 13:08:49 EST
total 554728
-rw-r--r--. 1 stephane stephane     20971 18 déc 13:08 synthese.json
-rw-r--r--. 1 stephane stephane       650 18 déc 13:08 eval_q28-diacritiques-ile.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 13:08 eval_q28-diacritiques-ile.json
-rw-r--r--. 1 stephane stephane       491 18 déc 13:08 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane     14166 18 déc 13:08 eval_base_q28_e80.json
-rw-r--r--. 1 stephane stephane       980 18 déc 13:07 train_meta.json
-rw-r--r--. 1 stephane stephane      1239 18 déc 13:07 train.log
-rw-r--r--. 1 stephane stephane 567786306 18 déc 13:07 q28-diacritiques-ile.pt
-rw-r--r--. 1 stephane stephane     10039 18 déc 13:06 manifeste.json
-rw-r--r--. 1 stephane stephane      5595 18 déc 13:06 preregistrement.md
-rw-r--r--. 1 stephane stephane     38666 18 déc 13:06 corpus_train_accentue_ajoute.jsonl
  ```

### 🤖 Assistant

⏵ Lecture du résultat N4.16

- **bash** `{"command": "cat work/n4-diacritiques2/eval_q28-diacritiques-ile.log 2>/dev/null; echo '---'; cat work/n4-diacritiques2/eval_base_q28_e80.log 2>/dev/null", "description": "Read N4.16 evaluation logs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
start 2026-12-18 18:08:25 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/q28-diacritiques-ile.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --jeu tenus_deux_casses=work/n4-couverture/eval_tenus_deux_casses.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/eval_q28-diacritiques-ile.json
[tenus_canonique] préfixe 76/80 · exact 76/80
[tenus_deux_casses] préfixe 154/160 · exact 154/160
end 2026-12-18 18:08:49 UTC
---
start 2026-12-18 18:07:55 UTC
commande: /home/stephane/gpu-env/bin/python /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_split.py --modele /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-26-11/q28.pt --device cuda --jeu tenus_canonique=work/n4-couverture/eval_tenus_canonique.jsonl --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-diacritiques2/eval_base_q28_e80.json
[tenus_canonique] préfixe 0/80 · exact 0/80
end 2026-12-18 18:08:25 UTC
  ```

### 🤖 Assistant

⏵ Exploration rapide d'une dernière piste B13 en attendant N4.16

- **bash** `{"command": "ls reports/ | grep -i 'lien\\|anaphore\\|T132\\|b13' | head -20; echo '---'; grep -rn \"T132\\|T133\\|2/5\" reports/rapport-*b13* reports/rapport-pensee*.md 2>/dev/null | head -20; echo '---'; grep -n \"t132_lien_auto\\|t133_lien_auto_fixe\" -A25 tools/pensee/autotest.py | head -60", "d … [126 caractères tronqués]`

  ```
b13-porte-134.json
b13-porte-138.json
b13-porte-140.json
lien-coupe.json
mac-client-vide.json
pensee-anaphore-103.json
pensee-anaphore-68.json
pensee-anaphore-bilan.json
pensee-anaphore-chaines.json
pensee-anaphore-corrige.json
pensee-anaphore-cv-graines.json
pensee-anaphore-cv.json
pensee-anaphore-hybride.json
pensee-anaphore.json
pensee-anaphore-kappa.json
pensee-anaphore-limite.json
pensee-anaphore-meta.json
pensee-anaphore-objets.json
pensee-anaphore-pieges.json
pensee-anaphore-pondere.json
---
reports/rapport-b13-porte-134.md:5:> (T111, T113–T115 ; l'ancien `3b68143` les passe, **138/140**) et **2** (T132/T133) d'un
reports/rapport-b13-porte-134.md:6:> **test périmé** : `fidelite_lien_auto` rend **2/5** sur l'arbre exact du commit `702b368c`
reports/rapport-b13-porte-134.md:18:(segmentation/hybride) et T132, T133 (lien anaphorique). L'hypothèse initiale — « six rouges
reports/rapport-b13-porte-134.md:31:  `data/`) rend le même 2/5 — `data/` n'est pas la variable.
reports/rapport-b13-porte-134.md:35:| arbre | sous-module | anaphora T132/T133 | 4 tests S | porte |
reports/rapport-b13-porte-134.md:37:| `702b368c` | `3b68143` | **2/5** | passent | **138/140** (inféré) |
reports/ra
… [4950 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du rapport N4.16

- **bash** `{"command": "date; ls -l --time-style=long-iso reports/rapport-n4-16-diacritiques-ile.md reports/resultats-n4-16-diacritiques-ile.json 2>/dev/null; sed -n '1,16p' reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Wait and read N4.16 report", "workdir": "/home/stephane/Data13TB/ … [25 caractères tronqués]`

  ```
ven 18 déc 2026 13:09:05 EST
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente de la finalisation N4.16

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n4-16-diacritiques-ile.md reports/resultats-n4-16-diacritiques-ile.json 2>/dev/null; ls -lt work/n4-diacritiques2 | head -8", "description": "Wait for N4.16 report/JSON", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtri … [5 caractères tronqués]`

  ```
ven 18 déc 2026 13:09:29 EST
-rw-r--r--. 1 stephane stephane 20388 2026-12-18 13:09 reports/resultats-n4-16-diacritiques-ile.json
total 554732
-rw-r--r--. 1 stephane stephane        98 18 déc 13:09 tests.log
-rw-r--r--. 1 stephane stephane     20971 18 déc 13:08 synthese.json
-rw-r--r--. 1 stephane stephane       650 18 déc 13:08 eval_q28-diacritiques-ile.log
-rw-r--r--. 1 stephane stephane     36257 18 déc 13:08 eval_q28-diacritiques-ile.json
-rw-r--r--. 1 stephane stephane       491 18 déc 13:08 eval_base_q28_e80.log
-rw-r--r--. 1 stephane stephane     14166 18 déc 13:08 eval_base_q28_e80.json
-rw-r--r--. 1 stephane stephane       980 18 déc 13:07 train_meta.json
  ```

### 🤖 Assistant

⏵ Attente du rapport N4.16

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null; cat work/n4-diacritiques2/tests.log 2>/dev/null; sed -n '1,12p' reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Wait and read N4.16 report", "workdir": "/home/steph … [38 caractères tronqués]`

  ```
ven 18 déc 2026 13:09:48 EST
.......                                                                  [100%]
7 passed in 3.48s
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente du rapport N4.16 et clôture du sous-agent

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null; head -12 reports/rapport-n4-16-diacritiques-ile.md 2>/dev/null", "description": "Wait for N4.16 report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:10:09 EST
-rw-------. 1 stephane stephane 7957 2026-12-18 13:09 reports/rapport-n4-16-diacritiques-ile.md
# N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13
> **Chiffre** : 76/80 exact (95,00 %) et préfixe 76/80 sur E80 ; E160 154/160 exact (96,25 %) préfixe 154/160 ; porte ≥ 80 % atteinte mais **baisse de 2 items vs N4.13 (78/80)** ; N4.11 73/80.
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt` puis `work/n4-sft-142m/eval_split.py --device cuda` (greedy 32 octets, arrêt sur `\n`) sur E80 et E160.
> **Dispositif** : 30 mots accentués pré-enregistrés couvrant é/è/ê/à/â/ç/ù/ô/î (dont exactement 3 avec `î` : entraînement, chaîne, entraîné ; exception documentée `où` len 2, seul mot à `ù`), hors 49 vus N4.11 + 30 mots N4.13 + 10 tenus et hors sous-chaînes ; 784 paires N4.11 + 8 règles × 30 × 2 casses = 480 paires = **1264 paires** (volume N4.13 identique ; variante +3 formes par 
… [1530 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration de N4.16 (négatif vs N4.13) dans les documents

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n# N4 fiche\np=pathlib.Path('docs/pilotage/backlog/N4-usage-sft.md'); t=p.re … [3766 caractères tronqués]`

  ```
en-cours · 1792 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2798 reports/README.md
  ```

### 👤 Utilisateur

Agent 43dfce04-2a40-42f9-a4d6-febe5840ee03 sent a message: 
N4.16 terminé (sous-agent, aucun commit, aucun fichier existant modifié). Verdict pré-enregistré : NEGATIF_N4_16_BAISSE — E80 76/80 exact (95,00 %), porte ≥80 % atteinte mais baisse de 2 items vs N4.13 78/80 ; E160 154/160 (96,25 %) vs N4.13 153/160 ; base q28 0/80 ; fuite 0 (tenus absents train/base ; 30 mots sélectionnés absents base/E80/E160). Dispositif : 30 mots accentués couvrant é/è/ê/à/â/ç/ù/ô/î avec 3 mots à î (entraînement, chaîne, entraîné), exception pré-enregistrée « où » len 2 seul mot à ù, hors vus N4.11 + 30 mots N4.13 + tenus et sous-chaînes ; 784 + 480 = 1264 paires (volume N4.13 ; variante +90=1354 documentée non exécutée), même protocole exact que N4.13 (800 pas, lot 4, lr 1e-4, terminateur, seed torch 1 / random 0, GPU 1). Pré-enregistrement 18:06:43 UTC sha256 2f411cdc..., entraînement 18:06:52→18:07:50 UTC, sha vérifié avant train. Échecs E80 : maj île→ÊLE, min FORÊT→forrêT, min ÎLE→ÎLE, crochets île→[Île]. Fichiers créés : tools/n4_diacritiques2.py, tools/tests/test_n4_diacritiques2.py (7 tests verts), reports/rapport-n4-16-diacritiques-ile.md, reports/resultats-n4-16-diacritiques-ile.json (strict OK), work/n4-diacritiques2/. Limites : 1 seed, E80 80 paires, sélection orientée î = sur-ajustement. Ligne en-cours suggérée (≤60 mots) : « N4.16 diacritiques île : NEGATIF_N4_16_BAISSE, E80 76/80 (95 %) vs N4.13 78/80, E160 154/160, base 0/80, fuite 0 ; 3 mots î, 1264 paires, 1 seed ; prochaine : variante 1354 ou multi-seed dédiée. » NB : git diff montre reports/rapport-n6-7-ocr-brut.md modifié par un autre acteur, pas par moi.

### 👤 Utilisateur

Background subagent 43dfce04-2a40-42f9-a4d6-febe5840ee03 finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — N4.16 76/80 exact E80 (95,00 %), E160 154/160 (96,25 %), base 0/80, fuite 0 ; verdict pré-enregistré NEGATIF_N4_16_BAISSE (porte ≥80 % atteinte mais baisse de 2 items vs N4.13 78/80).
2. fichiers — tools/n4_diacritiques2.py, tools/tests/test_n4_diacritiques2.py, reports/rapport-n4-16-diacritiques-ile.md, reports/resultats-n4-16-diacritiques-ile.json, work/n4-diacritiques2/ (aucun existant modifié).
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-diacritiques2/corpus_train_augmente.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur --sortie work/n4-diacritiques2/q28-diacritiques-ile.pt puis work/n4-sft-142m/eval_split.py --device cuda → E80 76/80, E160 154/160, 7 tests pytest verts, JSON strict OK.
4. contrôle négatif — base q28 non entraînée 0/80 exact ; fuite 0 : tenus absents train augmenté/base N4.11, 30 mots sélectionnés absents base/E80/E160.
5. ce qui pourrait le rendre faux — un seul seed (torch 1/random 0), un seul couple lot/lr, un seul run, E80 = 80 paires (1 item = 1,25 point), sélection orientée î et accents requis = risque de sur-ajustement ; 4 échecs E80 dont maj/min/crochets île et min FORÊT.
6. limites — non testé : multi-seed, autres hyperparamètres, variante +90 paires = 1354 documentée non exécutée, généralisation zéro-shot, autres jeux.
7. prochaine action — ne pas requalifier ; tester séparément la variante 1354 paires ou un multi-seed dédié pré-enregistré.
8. diff d'état — en-cours (suggéré, non édité) : « N4.16 diacritiques île : NEGATIF_N4_16_BAISSE, E80 76/80 (95 %) vs N4.13 78/80, E160 154/160, base 0/80, fuite 0 ; 3 mots î, 1264 paires, 1 seed ; prochaine : variante 1354 ou multi-seed dédiée. »
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Validation et commit de N4.16 avant la passe complète

- **bash** `{"command": "set +e\npython3 -m pytest tools/tests/test_n4_diacritiques2.py -q 2>&1 | tail -4; echo \"n416:${PIPESTATUS[0]}\"\npython3 tools/index_reports.py 2>&1 | tail -2\npython3 tools/revue_documentation.py 2>&1 | tail -5", "description": "Test N4.16, regenerate index and check counts", "workdir … [53 caractères tronqués]`

  ```
.......                                                                  [100%]
7 passed in 3.50s
n416:0
  1161 fiches → reports/INDEX.md
  revue de documentation · 1164 fiche(s) · 1642 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1163 fichiers, le disque en a 1164
     · compteurs : en-cours.md dit 1641 JSON, le disque en a 1642
  ```

### 🤖 Assistant

⏵ Mise à jour des compteurs et commit de la vague 8 (N4.16)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nt=t.replace(\"| fichiers / JSON de résultats | **1163** / **1641** | `reports/*.md` / `reports/*.json` |\",\n            \"| fichiers / JSON de résultats | **1164** / **1642** | `reports/* … [1527 caractères tronqués]`

  ```
en-cours · 1838 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1164 fiche(s) · 1642 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ 2462 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6761 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  journal · 76 jour(s) · 469 session(s) · 4841 lien(s)
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sourc
… [110 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit de la vague 8 (N4.16 + état à 1 164 fiches)

- **bash** `{"command": "git add docs reports tools && python3 tools/verifie_etat_a_jour.py --index && git commit -m \"Vague 8 — N4.16 diacritiques île 76/80 négatif vs N4.13, note campagne OCR, état 1 838 mots ; 1 164 fiches / 1 642 JSON\" | tail -5; echo \"RC:${PIPESTATUS[0]}\"", "description": "Commit wave8  … [71 caractères tronqués]`

  ```
✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-3160]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente de la fin du commit vague 8

- **job_output** `{"job_id": "bash-3160", "wait": true, "timeout_ms": 180000}`

  ```
25 files changed, 3456 insertions(+), 50 deletions(-)
 create mode 100644 reports/rapport-n4-16-diacritiques-ile.md
 create mode 100644 reports/resultats-n4-16-diacritiques-ile.json
 create mode 100644 tools/n4_diacritiques2.py
 create mode 100644 tools/tests/test_n4_diacritiques2.py
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Lancement de N1.17 : décodage beam contraint (dernière tâche avant la passe complète)

- **subagent** `{"description": "N1 décodage beam contraint", "prompt": "Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min maximum**. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). GPU  … [2143 caractères tronqués]`

  ```
started subagent 2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f
  ```

### 🤖 Assistant

⏵ Suivi de N1 beam contraint

- **bash** `{"command": "sleep 20; date; git status --short | head -15; ls -l tools/n1_decodage_beam.py reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:15:05 EST
  ```

### 🤖 Assistant

⏵ Attente des premiers artefacts N1 beam

- **bash** `{"command": "sleep 30; date; ls -l tools/n1_decodage_beam.py 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHu … [11 caractères tronqués]`

  ```
ven 18 déc 2026 13:15:41 EST
  ```

### 🤖 Assistant

⏵ Attente de l'implémentation N1 beam

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso tools/n1_decodage_beam.py reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam pro … [69 caractères tronqués]`

  ```
ven 18 déc 2026 13:16:16 EST
  ```

### 🤖 Assistant

⏵ Point sur N1 beam contraint

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso tools/n1_decodage_beam.py reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam pro … [69 caractères tronqués]`

  ```
ven 18 déc 2026 13:16:51 EST
  ```

### 🤖 Assistant

⏵ Suivi de N1 beam contraint

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso tools/n1_decodage_beam.py reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam|python3 tools/n1' | grep -v grep | head -4", "description": "Wait and  … [101 caractères tronqués]`

  ```
ven 18 déc 2026 13:17:35 EST
  ```

### 🤖 Assistant

⏵ Point sur N1 beam contraint

- **bash** `{"command": "sleep 30; date; ls -l --time-style=long-iso tools/n1_decodage_beam.py reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt work/n1-beam 2>/dev/null | head -10", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:18:10 EST
-rw-------. 1 stephane stephane 4821 2026-12-18 13:18 tools/n1_decodage_beam.py
total 0
  ```

### 🤖 Assistant

⏵ Attente de l'exécution du décodage beam N1

- **bash** `{"command": "sleep 30; date; ls -lt work/n1-beam 2>/dev/null | head -10; cat work/n1-beam/run.log 2>/dev/null | tail -6; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam run", "workdir": "/home/stephane/Data13TB/stephane/GitHub/ … [9 caractères tronqués]`

  ```
ven 18 déc 2026 13:18:46 EST
total 0
  ```

### 🤖 Assistant

⏵ Attente du lancement beam N1

- **bash** `{"command": "sleep 30; date; ls -lt work/n1-beam 2>/dev/null | head -10; cat work/n1-beam/run.log 2>/dev/null | tail -6; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam run", "workdir": "/home/stephane/Data13TB/stephane/GitHub/ … [9 caractères tronqués]`

  ```
ven 18 déc 2026 13:19:21 EST
total 0
  ```

### 🤖 Assistant

⏵ Suivi du sous-agent N1 beam

- **bash** `{"command": "sleep 30; date; ls -lt work/n1-beam 2>/dev/null | head -10; cat work/n1-beam/run.log 2>/dev/null | tail -8; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4; ls -l tools/tests/test_n1_decodage_beam.py 2>/dev/null", "description": "Wait and check N1 beam ex … [71 caractères tronqués]`

  ```
ven 18 déc 2026 13:19:55 EST
total 0
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Point sur N1 beam

- **bash** `{"command": "sleep 30; date; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam|python3 tools' | grep -v grep | head -5; git status --short | head -10", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHu … [11 caractères tronqués]`

  ```
ven 18 déc 2026 13:20:29 EST
total 0
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f/
?? tools/n1_decodage_beam.py
  ```

### 🤖 Assistant

⏵ Attente de l'exécution N1 beam

- **bash** `{"command": "sleep 20; date; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4", "description": "Wait and check N1 beam run", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:20:55 EST
total 0
  ```

### 🤖 Assistant

⏵ Suivi de N1 beam

- **bash** `{"command": "sleep 30; date; ls -lt work/n1-beam 2>/dev/null | head -10; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam|python3 tools/n1' | grep -v grep | head -5; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Wait and check N1 beam execution", "workdir": "/home/step … [39 caractères tronqués]`

  ```
ven 18 déc 2026 13:21:29 EST
total 8
-rw-r--r--. 1 stephane stephane 426 18 déc 13:21 run.log
-rw-r--r--. 1 stephane stephane 737 18 déc 13:20 preregistrement.json
2006858       00:33  0.3 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       00:33  114 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Attente de la fin du décodage beam N1

- **bash** `{"command": "sleep 40; date; tail -8 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stepha … [19 caractères tronqués]`

  ```
ven 18 déc 2026 13:22:12 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       01:16  0.1 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       01:16  106 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [100 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du résultat beam N1

- **bash** `{"command": "sleep 60; date; tail -8 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Wait and check N1 beam result", "workdir": "/home/stephane/Data13TB/stephane … [17 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-3188]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

### 🤖 Assistant

⏵ Attente du contrôle beam N1

- **job_output** `{"job_id": "bash-3188", "wait": true, "timeout_ms": 30000}`

  ```
ven 18 déc 2026 13:23:15 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       02:19  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       02:19  103 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [119 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-3188 (bash: sleep 60; date; tail -8 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -4; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null) finished [status: completed, exit code: 2]. Read its output with job_output.

### 🤖 Assistant

⏵ Attente de la fin du beam N1 (largeur 4)

- **bash** `{"command": "sleep 40; date; tail -5 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:24:03 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       03:07  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       03:07  102 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi du décodage beam N1

- **bash** `{"command": "sleep 40; date; tail -4 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:24:47 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       03:52  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       03:51  102 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du résultat beam N1

- **bash** `{"command": "sleep 40; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:25:31 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       04:35  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       04:35  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Suivi du beam N1 (largeur 4)

- **bash** `{"command": "sleep 40; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:26:13 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       05:17  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       05:17  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Attente de la fin du beam N1

- **bash** `{"command": "sleep 40; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:26:57 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       06:01  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       06:01  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Attente du résultat beam N1

- **bash** `{"command": "sleep 45; date; tail -4 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:27:45 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       06:49  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       06:49  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Suivi du beam N1

- **bash** `{"command": "sleep 45; date; tail -4 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3", "description": "Wait and check N1 beam status", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:28:33 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       07:38  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       07:37  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des tolérances de la passe complète pendant le beam N1

- **bash** `{"command": "sed -n '1,90p' docs/pilotage/references-non-regression.md", "description": "Review tolerated failures for full pass", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Références de non-régression

> **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière
> passe complète : **17/12 — 112 portes, 109 vertes, 3 rouges** (`indice` et `melange` tolérées ;
> `sessions` rouge de circonstance corrigée et rejouée verte). Le disque porte **113 portes**
> depuis l'ajout de `porte-interlingua` (128 tests, verte isolément le 18/12) ; la passe complète
> du 18/12 est la prochaine étape. **Charger** dès qu'une porte est rouge ; l'état courant est dans
> [`en-cours.md`](en-cours.md).

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à travers un tube** : le registre est la source
(`awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"`), pas les marqueurs `✅`/`❌` du source.

## 2. Les rouges tolérées

| por
… [3217 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement du beam N1

- **bash** `{"command": "date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -3; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>/dev/null | head -2", "description": "Check N1 beam progress and GPU state",  … [61 caractères tronqués]`

  ```
ven 18 déc 2026 13:28:42 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       07:46  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       07:46  101 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
0, 1039 MiB, 6 %
1, 2743 MiB, 96 %
  ```

### 🤖 Assistant

⏵ Attente du beam N1 (GPU occupé)

- **bash** `{"command": "sleep 45; date; tail -4 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:29:30 EST
{"preregistrement": "work/n1-beam/preregistrement.json", "sha256": "c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692", "horodatage_utc": "2026-12-18T18:20:56Z"}
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       08:34  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       08:34  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-oct
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la fin du beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stepha … [19 caractères tronqués]`

  ```
ven 18 déc 2026 13:30:18 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       09:22  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       09:22  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Suivi du beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:31:10 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       10:14  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       10:14  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Attente du beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam completion", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:31:58 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       11:02  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       11:02  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Attente du beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:32:48 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       11:52  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       11:52  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Suivi du beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:33:36 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       12:40  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       12:40  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 🤖 Assistant

⏵ Attente du résultat beam N1

- **bash** `{"command": "sleep 45; date; tail -3 work/n1-beam/run.log 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait and check N1 beam progress", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:34:24 EST
{"controles_grammaire_ok": true, "controle_piege_ok": true}
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
2006858       13:28  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       13:28  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
  ```

### 👤 Utilisateur

You are repeating the exact same tool call with identical arguments. Carefully analyze the previous result before calling again: if the task is not complete, try a different approach or different arguments instead of repeating the call.

### 🤖 Assistant

⏵ Analyse du script beam N1 pour estimer sa durée

- **bash** `{"command": "sed -n '1,140p' tools/n1_decodage_beam.py", "description": "Inspect beam decoder implementation for runtime estimate", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""n1_decodage_beam.py — décodage beam search RSN1 du N1 neural (sans réentraînement).

Suite N1 rôles/sous-chaînes (tous négatifs). Teste, sans modifier le checkpoint ni les
outils existants, un décodage par beam search de largeur 4 avec :
  - la grammaire RSN1 de `tools/n1_neural_decode.py` (même automate que le décodeur
    greedy contraint : préfixe `RSN1|`, items `role=forme>cible`, `;` ou `\\n` final) ;
  - un score de log-probabilité cumulé : somme des log-softmax (256 octets) des octets
    générés, le masque de grammaire ne servant qu'à l'éligibilité des candidats ;
  - réutilisation par import de `tools/n1_neural_decode.py` et
    `tools/n1_decodage_roles.py` (métriques, JSON strict, évaluation des sorties).

Baseline de référence : greedy standard (`generer_standard`), 9/61 exact, F1 0,4308.
Critère pré-enregistré : positif seulement si exact > 9/61 ou F1 > 0,4308, avec parse
61/61, baseline reproduite et aucun contrôle négatif cassé ; sinon négatif nommé honnête.

CLI (GPU 1 uniquement) :
  CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py \\
      --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt \\
      --data
… [4040 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la boucle de génération du beam N1

- **bash** `{"command": "sed -n '140,260p' tools/n1_decodage_beam.py", "description": "Read beam decoder generation loop", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
`actifs` : liste de (score, octets_generes, etat) ; `finis` : idem mais état final.
    Les faisceaux finis sont conservés à part pour ne jamais perdre une sortie valide.
    """
    if len(logprobs) != len(actifs):
        raise ValueError("logprobs et faisceaux actifs de tailles différentes")
    nouveaux_actifs = []
    nouveaux_finis = list(finis)
    for (score, gen, etat), row in zip(actifs, logprobs):
        for b in top_octets(row, etat, largeur):
            ne = transition(etat, b)
            if ne is None:
                continue
            cand = (score + float(row[b]), gen + bytes([b]), ne)
            if ne == ("fin", None):
                nouveaux_finis.append(cand)
            else:
                nouveaux_actifs.append(cand)
    nouveaux_actifs.sort(key=lambda t: (-t[0], t[1]))
    nouveaux_finis.sort(key=lambda t: (-t[0], t[1]))
    vus = set()
    finis_dedup = []
    for c in nouveaux_finis:
        if c[1] not in vus:
            vus.add(c[1])
            finis_dedup.append(c)
    return nouveaux_actifs[:largeur], finis_dedup


def beam_avec_logprobs(fonction_logprobs, prompt: bytes, largeur: int = LARGEUR_DEFAUT,
                       max_octets: int = 
… [3978 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente du beam N1 (script lent par construction)

- **bash** `{"command": "sleep 45; date; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | wc -l; tail -2 work/n1-beam/run.log", "description": "Check whether N1 beam process is still running", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:35:28 EST
2
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
  ```

### 🤖 Assistant

⏵ Vérification de la marge T0 avant la clôture

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E 'T0 max|T1|en-cours' | head -10", "description": "Check current T0 context budget margin", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2798    162   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2355    153   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
  ```

### 🤖 Assistant

⏵ Lecture du budget T0 exact

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | tail -12", "description": "Show T0 max and warnings", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2355    153   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
  T0 max : 3966 mots (budget 4 000)

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Compactage de l'état courant pour élargir la marge de contexte

- **bash** `{"command": "sed -n '11,24p' docs/pilotage/en-cours.md; echo '---'; sed -n '40,50p' docs/pilotage/en-cours.md; echo '---'; sed -n '52,82p' docs/pilotage/en-cours.md", "description": "Read en-cours sections to compact", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.
- **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
- **Ambition** : un état court, fiable et reprenable ; des tâches mesurées livrées sans attendre.
- **Stratégie** : réécriture et découpage des docs, portes ciblées puis passe complète, sous-agents 2–4 par vague, intégration et commit par le principal.
- **Objectif final** : docs cohérents committés, passe complète des 113 portes, résultats mesurés/écrits/committés jusqu'à 17 h.
- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, backlog 50/68/3) ; vagues 1–8 livrées : N4.11–16, A6.2 int4 + robustesse FR/EN2 + graine réelle 3/3, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75/76 + pont 0,4753 + diagnostic PDF vectoriel (N6.7 clos), audit final docs ; passe complète des 113
… [8707 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Compactage ciblé de l'état (marge T0 élargie)

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('docs/pilotage/en-cours.md'); t=p.read_text()\nreps=[\n(\"- **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.\",\n \"- **Rôle** : pilotage documentaire, puis file « … [7525 caractères tronqués]`

  ```
en-cours · 1754 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  T0 max : 3882 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ```

### 🤖 Assistant

⏵ Point sur le beam N1 après compactage de l'état

- **bash** `{"command": "date; tail -3 work/n1-beam/run.log; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2; ls -l reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Check N1 beam completion and report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet" … [1 caractères tronqués]`

  ```
ven 18 déc 2026 13:35:59 EST
{"modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt", "sha256": "6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252", "device": "cuda", "n": 61, "largeur": 4}
{"mode": "standard", "n": 61, "exact": 9, "exact_taux": 0.1475, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4308, "duree_s": 39.3}
{"mode": "beam_l4", "largeur": 4, "n": 61, "exact": 8, "exact_taux": 0.1311, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.3733, "finis": 61, "grammaire_valide": 61, "duree_s": 837.9}
2006858       15:04  0.0 bash -c CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam 2>&1 | tee work/n1-beam/run.log; echo EXIT=${PIPESTATUS[0]}
2006865       15:03  100 /home/stephane/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam
… [47 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente de la finalisation du rapport beam N1

- **bash** `{"command": "sleep 20; date; ls -l reports/rapport-n1-decodage-beam.md reports/n1-decodage-beam.json 2>/dev/null; ps -eo pid,etime,pcpu,cmd | grep -E 'n1_decodage_beam' | grep -v grep | head -2", "description": "Wait for N1 beam report and JSON", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Q … [8 caractères tronqués]`

  ```
ven 18 déc 2026 13:36:22 EST
-rw-r--r--. 1 stephane stephane 9572 18 déc 13:36 reports/n1-decodage-beam.json
  ```

### 🤖 Assistant

⏵ Attente du rapport N1 beam

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-beam.md 2>/dev/null; head -4 reports/rapport-n1-decodage-beam.md 2>/dev/null", "description": "Wait for N1 beam markdown report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:36:41 EST
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Attente du rapport beam N1

- **bash** `{"command": "sleep 20; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-beam.md 2>/dev/null; ls -lt tools/tests/test_n1_decodage_beam.py 2>/dev/null", "description": "Wait for N1 beam final files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:37:06 EST
-rw-------. 1 stephane stephane 4881 18 déc 13:20 tools/tests/test_n1_decodage_beam.py
  ```

### 🤖 Assistant

⏵ Attente de la rédaction du rapport beam N1

- **bash** `{"command": "sleep 15; date; ls -l --time-style=long-iso reports/rapport-n1-decodage-beam.md 2>/dev/null; git status --short | grep -E 'beam|journal' | head -10", "description": "Wait for N1 beam report", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:37:25 EST
-rw-------. 1 stephane stephane 4589 2026-12-18 13:37 reports/rapport-n1-decodage-beam.md
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f/
?? reports/n1-decodage-beam.json
?? reports/rapport-n1-decodage-beam.md
?? tools/n1_decodage_beam.py
?? tools/tests/test_n1_decodage_beam.py
  ```

### 🤖 Assistant

⏵ Lecture du verdict N1 beam

- **bash** `{"command": "sed -n '1,16p' reports/rapport-n1-decodage-beam.md", "description": "Read N1 beam verdict", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Rapport — N1 neural : décodage par beam search RSN1 (largeur 4)

- **Verdict** : NÉGATIF — critère pré-enregistré non atteint ; ligne N (N1 neural, décodage structuré).
- **Chiffre** : beam RSN1 largeur 4 : exact **8/61** (13,11 %), F1 faits **0,3733**, parse **61/61** ; baseline greedy standard reproduite : **9/61**, F1 **0,4308**, parse **61/61** (Δ exact −1, Δ F1 −0,0575).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam` → baseline 39,3 s, beam 837,9 s (×21,3), sortie JSON stricte vérifiée.
- **Dispositif** : 1 checkpoint (`q28_nat_grand_continue_mix_16000.pt`, sha256 `6db2a2a5…`), 61 phrases réelles (`test_reel_64.jsonl`), 0 réentraînement ; beam search RSN1 largeur 4, score log-prob cumulé (log-softmax 256 octets, masque de l'automate RSN1 de `tools/n1_neural_decode.py`), faisceaux finis conservés, vs greedy standard (`generer_standard`) ; imports de `tools/n1_neural_decode.py` et `tools/n1_decodage_roles.py` sans le
… [1862 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Intégration du négatif N1 beam dans les documents et compteurs

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\ndef rep(path,pairs):\n p=pathlib.Path(path); t=p.read_text(); o=t\n for a,b in pairs:\n  if a not in t: print('MISS',path,a[:70])\n  t=t.replace(a,b)\n if t!=o: p.write_text(t)\n# tests quick later\nrep('docs/pilotage/roadmap-n-natif.md',[\n(\"([sous … [3123 caractères tronqués]`

  ```
en-cours · 1760 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
2794 reports/README.md
  1162 fiches → reports/INDEX.md
  revue de documentation · 1165 fiche(s) · 1643 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ```

### 👤 Utilisateur

Agent 2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f sent a message: 
Résultat N1 beam RSN1 (négatif) :
- Verdict : NÉGATIF — beam RSN1 largeur 4 : exact 8/61 (13,11 %), F1 0,3733, parse 61/61, 61/61 finis et valides grammaire ; baseline greedy standard reproduite 9/61, F1 0,4308, parse 61/61. Δ exact -1, Δ F1 -0,0575. Durée beam 837,9 s vs baseline 39,3 s (x21,3).
- Pré-enregistrement écrit avant chargement du modèle : work/n1-beam/preregistrement.json (2026-12-18T18:20:56Z, sha256 c0cbff4ffcf5c87bef2e0d3d0651329bf55b3fdd8a24ee487fb767172fc80692), critère positif exact>9/61 ou F1>0,4308 avec parse 61/61, baseline reproduite et aucun contrôle cassé.
- Contrôles tous verts (tout_ok=true) : 10 malformées refusées + bloquées par masque, 3 valides acceptées, préfixe R forcé ; LM-piège synthétique (octets malformés à +10 logp masqués) → sortie valide RSN1|agent=chat>dort\n score -0,05, largeur 1 piégée ; déterminisme unitaire + réel 3/3 octets identiques ; 61/61 sorties valides/parsables/finies ; JSON strict (NaN/Infinity refusés).
- Différences exact : perd reel-02, reel-16, reel-27, reel-32 ; gagne reel-03, reel-22, reel-57. Sorties beam souvent plus courtes (score cumulé brut sans normalisation de longueur).
- Fichiers créés uniquement : tools/n1_decodage_beam.py, tools/tests/test_n1_decodage_beam.py (test vert python3), reports/rapport-n1-decodage-beam.md, reports/n1-decodage-beam.json (JSON strict), work/n1-beam/ (preregistrement.json, predictions_standard.jsonl, predictions_beam_l4.jsonl, run.log). Aucun fichier existant modifié, aucun git add, aucun commit.
- Limites : 1 checkpoint, 61 phrases, largeur 4 seulement, sans réentraînement ; largeur 8 / normalisation longueur / autres checkpoints non testés.
- Commande : CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 --max-octets 320 --device cuda --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
- Blocage : aucun. Temps ~24 min depuis 18:16 UTC.

### 🤖 Assistant

⏵ Validation et commit de la vague 9 (N1 beam) avant la passe complète

- **bash** `{"command": "set +e\npython3 tools/tests/test_n1_decodage_beam.py 2>&1 | tail -3; echo \"beam:$?\"\npython3 tools/verifie_en_cours.py && python3 tools/revue_documentation.py 2>&1 | tail -2 && bash tools/porte-tableaux.sh 2>&1 | tail -2 && python3 tools/taille_documents.py 2>&1 | tail -2 && python3 t … [703 caractères tronqués]`

  ```
beam RSN1 : malformés refusés, piège greedy écarté, déterminisme, verdict pré-enregistré et JSON strict OK
beam:0
  en-cours · 1760 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  revue de documentation · 1165 fiche(s) · 1643 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
  ✅ 6763 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ✅ un dossier par jour, sessions ancrées, liens relatifs résolus
     sources et images relatives.
✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  ✅ plans cohérents
  ✅ aucun fait commité après le dernier état
  ✅ index : aucun fait stagé sans état
[stderr]
  ✅ index : aucun fait stagé sans état
[still running after 60000ms; moved to background job bash-3223]
The command keeps running in the background. You will be notified when it finishes; read newer outp
… [42 caractères tronqués]
  ```

### 👤 Utilisateur

Background subagent 2de6ff1a-c145-4ed4-9ea5-58cb7b4ec26f finished and will do no further work unless you send it more.
Its closing message:
⏵ 1. fait — NÉGATIF : beam RSN1 largeur 4 = 8/61 exact, F1 0,3733, parse 61/61 vs baseline 9/61, F1 0,4308.
2. fichiers — tools/n1_decodage_beam.py ; tools/tests/test_n1_decodage_beam.py ; reports/rapport-n1-decodage-beam.md ; reports/n1-decodage-beam.json ; work/n1-beam/.
3. mesure — CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py --limite 61 --largeur 4 → baseline 9/61 F1 0,4308 (39,3 s), beam 8/61 F1 0,3733 parse 61/61 (837,9 s, ×21,3), JSON strict.
4. contrôle négatif — 10 malformées + octets pièges refusés par le masque, déterminisme 3/3 identique, 61/61 valides/parsables, JSON strict OK ; aucun contrôle cassé.
5. ce qui pourrait le rendre faux — score cumulé brut sans normalisation de longueur (sorties plus courtes), largeur 4 seule, déterminisme sur 3 phrases, 1 checkpoint/61 phrases, contrôles syntaxiques non sémantiques.
6. limites — largeur 8, normalisation/reclassement, autres checkpoints/corpus et beam avec rôles/sous-chaînes non testés.
7. prochaine action — arrêter ce bras tel quel ; si relance, tester largeur 8 avec normalisation de longueur ou reclassement N meilleurs, puis élargir.
8. diff d'état — N1 neural : beam RSN1 largeur 4 négatif (8/61, F1 0,3733, parse 61/61 vs 9/61, F1 0,4308 ; 837,9 s) ; outils/JSON/rapport créés ; prochaine : largeur 8/normalisation ou abandon du bras beam.
9. commit — aucun.
10. blocage — aucun.

### 🤖 Assistant

⏵ Attente de la fin du commit vague 9

- **job_output** `{"job_id": "bash-3223", "wait": true, "timeout_ms": 180000}`

  ```
create mode 100644 reports/n1-decodage-beam.json
 create mode 100644 reports/rapport-n1-decodage-beam.md
 create mode 100644 tools/n1_decodage_beam.py
 create mode 100644 tools/tests/test_n1_decodage_beam.py
RC:0
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Lancement de la passe complète des 113 portes

- **bash** `{"command": "date; git status --short | head -10; git log --oneline -1; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>/dev/null | head -2", "description": "Verify clean tree and GPU before full pass", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:41:43 EST
e003cfdb4 Vague 9 — N1 beam RSN1 l4 négatif (8/61), état compacté (1 760 mots), 1 165 fiches / 1 643 JSON
0, 1101 MiB, 5 %
1, 2 MiB, 0 %
  ```

### 🤖 Assistant

⏵ Démarrage de la passe complète (script avec heartbeat)

- **bash** `{"command": "bash work/lancer_passe_18_12.sh", "description": "Launch full 113-gate validation pass", "run_in_background": true, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
started background job bash-3225
  ```

### 🤖 Assistant

⏵ Suivi initial de la passe complète

- **bash** `{"command": "sleep 45; date; ls -l work/portes/18-12-autonomie.log work/portes/18-12-autonomie.done 2>/dev/null; tail -15 work/portes/18-12-autonomie.log 2>/dev/null; echo '---'; if [ -f work/portes/18-12-autonomie/registre.txt ]; then awk '$1 ~ /^porte-/ && $2' work/portes/18-12-autonomie/registre. … [132 caractères tronqués]`

  ```
ven 18 déc 2026 13:42:52 EST
-rw-r--r--. 1 stephane stephane 338 18 déc 13:41 work/portes/18-12-autonomie.log
=== PASSE COMPLÈTE DES PORTES (113 portes, borne 1800 s) ===
    journaux : work/portes/18-12-autonomie
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-action           ✅                           0 s  ✅ porte action verte
---
  ```

### 🤖 Assistant

⏵ Préparation du bilan pendant la passe (commits et fichiers livrés)

- **bash** `{"command": "git log --oneline db5a68d4f..HEAD; echo '---'; git diff --stat db5a68d4f..HEAD | tail -5; echo '---'; git diff --name-status db5a68d4f..HEAD | awk '{print $1}' | sort | uniq -c; echo '---'; ls reports/rapport-*.md | wc -l; ls tools/tests/test_*.py | wc -l", "description": "Summarize bra … [95 caractères tronqués]`

  ```
e003cfdb4 Vague 9 — N1 beam RSN1 l4 négatif (8/61), état compacté (1 760 mots), 1 165 fiches / 1 643 JSON
eace85a99 Vague 8 — N4.16 diacritiques île 76/80 négatif vs N4.13, note campagne OCR, état 1 838 mots ; 1 164 fiches / 1 642 JSON
59ec5f966 Audit docs 18/12 — corrections résiduelles (renvois en-cours, roadmap A/B/N, manques, natif-plan, R21, références)
d8bd4c802 Vague 7 — audit final docs (AGENTS/backlog/README), A6.2 int4 graine réelle 3/3 ; 1 163 fiches / 1 641 JSON
af628944c Vague 6 — N1 sous-chaînes négatif (8/61), A6.2 int4 robustesse EN2 négative (0/2), état 1 771 mots, 1 162 fiches / 1 640 JSON
a358b1d37 Vague 5 — N4.15 multi-seed 75,00/80 ±2,55, pont OCR brut 0,4753 vs 0,1520, OCR_VIDE diagnostiqué PDF vectoriel (N6.7 clos), correctif seuil relatif A6.2 ; 1 160 fiches / 1 638 JSON
418eeb944 Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON
---
 tools/tests/test_ocr_brut_campagne.py              |   200 +
 tools/tests/test_ocr_brut_diagnostic.py            |   145 +
 tools/tests/test_pont_ocr_campagne_brut.py         |   140 +
 tools/tests/tes
… [139 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Point de progression de la passe complète

- **bash** `{"command": "sleep 50; date; if [ -f work/portes/18-12-autonomie/registre.txt ]; then awk '$1 ~ /^porte-/ && $2' work/portes/18-12-autonomie/registre.txt | wc -l; awk '$1 ~ /^porte-/ && $2 && $2 ~ /rouge|fail|echec|ko/i' work/portes/18-12-autonomie/registre.txt | tail -5; fi; tail -4 work/portes/18- … [128 caractères tronqués]`

  ```
ven 18 déc 2026 13:43:53 EST
0
    journaux : work/portes/18-12-autonomie
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-action           ✅                           0 s  ✅ porte action verte
  porte-adaptateur-sortie ✅                          75 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
  ```

### 🤖 Assistant

⏵ Vérification indépendante des JSON livrés pendant la passe

- **bash** `{"command": "python3 - <<'PY'\nimport json,glob,os,pathlib,re\nbad=[]; n=0\nfor f in glob.glob('reports/*.json'):\n    n+=1\n    try:\n        json.loads(pathlib.Path(f).read_text(), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))\n    except Exception as e:\n        bad.append((f,str … [333 caractères tronqués]`

  ```
JSON 1643 bad [('reports/atomes-prediction-mesures.json', 'NaN'), ('reports/atomes-prediction.json', 'NaN'), ('reports/ecart-natif-nipada.json', 'NaN')]
---
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-action           ✅                           0 s  ✅ porte action verte
  porte-adaptateur-sortie ✅                          75 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
ven 18 déc 2026 13:44:06 EST
  ```

### 🤖 Assistant

⏵ Point sur la passe complète (premières portes)

- **bash** `{"command": "sleep 50; date; tail -5 work/portes/18-12-autonomie.log; echo '---'; grep -c '✅' work/portes/18-12-autonomie.log; grep -c '❌' work/portes/18-12-autonomie.log", "description": "Check full pass progress and failures", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
ven 18 déc 2026 13:45:09 EST
=== PASSE COMPLÈTE DES PORTES (113 portes, borne 1800 s) ===
    journaux : work/portes/18-12-autonomie
  porte-a2.6-experts     ✅                           0 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace
  porte-action           ✅                           0 s  ✅ porte action verte
  porte-adaptateur-sortie ✅                          75 s    ✅ porte tenue (écriture fidèle · invariant · effet · refus)
---
3
0
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Identification de la porte en cours

- **bash** `{"command": "ps -eo pid,etime,pcpu,cmd | grep -E 'porte-|cargo|toutes-les-portes' | grep -v grep | head -8; wc -l work/portes/18-12-autonomie.log", "description": "Check which gate is currently running", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2018268       03:27  0.0 bash tools/toutes-les-portes.sh
2031435       02:12  0.0 timeout 1800 bash tools/porte-audit-drapeaux.sh
2031436       02:12  0.0 bash tools/porte-audit-drapeaux.sh
2031510       02:08  0.0 timeout 1800 /home/stephane/gpu-env/bin/python -u tools/audit_drapeaux_harnais.py --pas 200 --sortie /tmp/porte-audit-drapeaux
2031512       02:08  4.0 /home/stephane/gpu-env/bin/python -u tools/audit_drapeaux_harnais.py --pas 200 --sortie /tmp/porte-audit-drapeaux
2032736       00:14  148 /home/stephane/gpu-env/bin/python -u tools/entrainer_moteur.py --famille route --dim 192 --couches 4 --tetes 4 --cache 768 --experts 8 --k 2 --seq 128 --lot 32 --lr 3e-4 --graine 1 --pas 200 --eval-tous 200 --sortie /tmp/porte-audit-drapeaux/ratio50 --ratio-signes 0.5
5 work/portes/18-12-autonomie.log
  ```

### 🤖 Assistant

⏵ Attente de la progression de la passe complète

- **bash** `{"command": "sleep 240; date; tail -6 work/portes/18-12-autonomie.log; echo '---'; grep -c '✅' work/portes/18-12-autonomie.log; grep -c '❌' work/portes/18-12-autonomie.log || true", "description": "Wait 4 minutes and check full-pass progress", "timeoutMs": 260000, "workdir": "/home/stephane/Data13TB … [26 caractères tronqués]`

  ```
ven 18 déc 2026 13:49:19 EST
  porte-bloc-code        ✅                          22 s  ✅ porte bloc code verte
  porte-bloc-linguistique ✅                          20 s  ✅ porte bloc linguistique verte
  porte-bloc-maths       ✅                           1 s  ✅ porte bloc maths verte
  porte-bloc-tableaux    ✅                           2 s  ✅ porte bloc tableaux verte
  porte-budget           ✅                          46 s    ✅ paires depassees : nommees (total, budget, pas, plafond), code 9, AUCUNE perplexite
  porte-bus              ✅                          83 s    ✅ le canal diffusé par fichier change la région du milieu
---
13
0
  ```

### 🤖 Assistant

⏵ Attente de la passe complète (13/113 portes vertes, 0 rouge)

- **bash** `{"command": "sleep 280; date; tail -4 work/portes/18-12-autonomie.log; echo '---'; grep -c '✅' work/portes/18-12-autonomie.log; grep -c '❌' work/portes/18-12-autonomie.log || true", "description": "Wait ~5 minutes and check full-pass progress", "timeoutMs": 300000, "workdir": "/home/stephane/Data13T … [27 caractères tronqués]`

  ```
ven 18 déc 2026 13:54:05 EST
  porte-coalescence      ✅                           1 s  ✅ porte coalescence verte : identité, somme, annulation, joint exact, consolidation
  porte-codec-listes     ❌ code 1                    1 s    ❌ le codec dépend d'autre chose que numpy
  porte-consolidation    ✅                          75 s    ✅ porte tenue (fusion exacte : nulle ⇒ identique, réelle ⇒ visible, lecteur ⇒ hors fichier)
  porte-corpus-interactions ✅                           0 s  ✅ porte corpus interactions verte
---
21
1
  ```

### 🤖 Assistant

⏵ Investigation de la porte rouge codec-listes

- **bash** `{"command": "grep -n -A4 -B2 'porte-codec-listes' work/portes/18-12-autonomie.log | head -20; echo '---'; sed -n '1,160p' tools/porte-codec-listes.sh", "description": "Inspect codec-listes gate failure output and script", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
20-  porte-cic              ✅                          10 s  ✅ porte CIC verte : 42/42 verdicts, empreintes, de Bruijn, sha256 2e implémentation,
21-  porte-coalescence      ✅                           1 s  ✅ porte coalescence verte : identité, somme, annulation, joint exact, consolidation
22:  porte-codec-listes     ❌ code 1                    1 s    ❌ le codec dépend d'autre chose que numpy
23-  porte-consolidation    ✅                          75 s    ✅ porte tenue (fusion exacte : nulle ⇒ identique, réelle ⇒ visible, lecteur ⇒ hors fichier)
24-  porte-corpus-interactions ✅                           0 s  ✅ porte corpus interactions verte
---
#!/bin/bash
# porte-codec-listes.sh — l'adressage des listes ne peut pas mentir en silence.
#
# POURQUOI CETTE PORTE EXISTE. Le dépôt a déjà retiré un gain de ×2,17 parce que
# le code proposé violait l'inégalité de Kraft (Σ2^−l ≈ 1,99) : le modèle de coût
# oubliait ce qu'il fallait transmettre pour décoder. Toute mesure d'adressage
# Huffman doit donc prouver, à chaque passe, quatre choses :
#   1. le code est DÉCODABLE (Kraft ≤ 1, et l'aller-retour rend les symboles) ;
#   2. il ne dépend que de la marginale — permuter l'alphabet ne chang
… [3345 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reproduction du contrôle d'import sans torch

- **bash** `{"command": "which python3; python3 -c 'import importlib.util,sys; print(sys.executable); print(importlib.util.find_spec(\"torch\"))'; echo '---'; env | grep -E '^(PATH|PYTHONPATH|VIRTUAL_ENV|CONDA)'", "description": "Check python3 environment and torch presence", "workdir": "/home/stephane/Data13TB … [26 caractères tronqués]`

  ```
/usr/bin/python3
/usr/bin/python3
ModuleSpec(name='torch', loader=<_frozen_importlib_external.SourceFileLoader object at 0x7f1ca9147450>, origin='/home/stephane/.local/lib/python3.13/site-packages/torch/__init__.py', submodule_search_locations=['/home/stephane/.local/lib/python3.13/site-packages/torch'])
---
PATH=/home/stephane/IA/outils:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/IA/outils:/home/stephane/.local/share/../bin:/home/stephane/.cargo/bin:/usr/local/cuda-13/bin:/home/stephane/.lmstudio/bin:/home/stephane/.local/bin:/usr/local/bin:/usr/bin:/bin:/home/stephane/.dotnet/tools:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin:/home/stephane/.lmstudio/bin
  ```

### 🤖 Assistant

⏵ Vérification de l'ancienneté de torch dans ~/.local et de la porte

- **bash** `{"command": "ls -ld --time-style=long-iso /home/stephane/.local/lib/python3.13/site-packages/torch /home/stephane/.local/lib/python3.13/site-packages/torch-* 2>/dev/null | head; echo '---'; git log --oneline -3 -- tools/porte-codec-listes.sh; echo '---'; grep -n \"codec-listes\" work/portes/jour-121 … [258 caractères tronqués]`

  ```
drwxr-xr-x. 1 stephane stephane 2420 2026-12-17 20:59 /home/stephane/.local/lib/python3.13/site-packages/torch
drwxr-xr-x. 1 stephane stephane  148 2026-12-17 20:59 /home/stephane/.local/lib/python3.13/site-packages/torch-2.16.0.dist-info
---
15fc7526f LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE
---
20:porte-codec-listes 0 1
  ```

### 🤖 Assistant

⏵ Diagnostic de l'environnement Python (~/.local) et de la porte codec-listes

- **bash** `{"command": "ls /home/stephane/.local/lib/python3.13/site-packages | head -60; echo '---'; python3 -c 'import numpy, pytest; print(numpy.__file__, pytest.__file__)' 2>&1; echo '---'; python3 -c 'import sys; print([p for p in sys.path if \"local\" in p])'", "description": "Inspect user-site packages  … [81 caractères tronqués]`

  ```
cocotb
cocotb-2.0.1.dist-info
cocotb_tools
cuda
cuda_bindings-13.5.1.dist-info
cuda_pathfinder-1.10.0.dist-info
cuda_toolkit-13.2.2.dist-info
filelock
filelock-4.6.2.dist-info
find_libpython
find_libpython-0.5.1.dist-info
fsspec
fsspec-2026.9.0.dist-info
functorch
iniconfig
iniconfig-2.3.0.dist-info
networkx
networkx-3.7.dist-info
nvidia
nvidia_cublas-13.4.3.11.dist-info
nvidia_cuda_cccl-13.3.5.0.6.dist-info
nvidia_cuda_cupti-13.2.86.dist-info
nvidia_cuda_nvrtc-13.2.86.dist-info
nvidia_cuda_runtime-13.2.86.dist-info
nvidia_cudnn_cu13-9.28.1.4.dist-info
nvidia_cufft-12.2.0.57.dist-info
nvidia_cufile-1.17.1.22.dist-info
nvidia_cusolver-12.2.0.11.dist-info
nvidia_cusparse-12.7.10.12.dist-info
nvidia_cusparselt_cu13-0.8.1.post1.dist-info
nvidia_nccl_cu13-2.32.3.dist-info
nvidia_nvjitlink-13.5.79.dist-info
nvidia_nvshmem_cu13-3.8.0.dist-info
nvidia_nvtx-13.2.86.dist-info
pluggy
pluggy-1.6.0.dist-info
__pycache__
pygpi
py.py
_pytest
pytest
pytest-9.1.1.dist-info
torch
torch-2.16.0.dist-info
torchgen
triton
triton-3.9.0.dist-info
---
/usr/lib64/python3.13/site-packages/numpy/__init__.py /home/stephane/.local/lib/python3.13/site-packages/pytest/__init__.py
---
['/home/stephane/.local/lib/p
… [25 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche d'autres portes sensibles à torch installé dans ~/.local

- **bash** `{"command": "grep -rn \"find_spec(\\\"torch\\\")\\|find_spec('torch')\\|torch est installé\\|sans torch\" tools/porte-*.sh tools/*.py | head -20", "description": "Find gates checking torch absence", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/porte-codec-listes.sh:26:echo "=== 2. le codec s'importe sans torch (un format n'est pas un entraînement) ==="
tools/porte-codec-listes.sh:29:assert importlib.util.find_spec("torch") is None, "torch est installé dans cet interpréteur : test non concluant"
tools/porte-codec-listes.sh:32:print("  codec importé sans torch")
tools/banc_palier1_critere_v4.py:193:    # import paresseux : le module reste importable sans torch pour les tests CPU purs
tools/chef_v14_serialiser.py:8:métriques par fold), puis recharge le tout sans torch et vérifie que l'inférence
tools/chef_v14_serialiser.py:839:        "métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement "
tools/couche_distante.py:254:# Mesures (numpy seul : testables sans torch)
tools/drave.py:1232:    """Le natif : torch (.pt) ou numpy (le DRVM, sans torch) ; torch absent → 4."""
tools/drave.py:1644:                         help="le moteur : torch (.pt) ou numpy (le DRVM, sans torch)")
tools/drvm_infere.py:2:"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.
tools/drvm_infere.py:4:POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
tools/n2_plongement
… [273 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Arrêt de la passe pour corriger la porte codec-listes (torch utilisateur)

- **job_kill** `{"job_id": "bash-3225", "reason": "Arrêt pour corriger porte-codec-listes (torch installé dans ~/.local depuis le 17/12) puis relancer la passe propre"}`

  ```
requested cancellation of job bash-3225
  ```

### 🤖 Assistant

⏵ Vérification de l'arrêt des processus de la passe

- **bash** `{"command": "ps -eo pid,ppid,etime,cmd | grep -E 'toutes-les-portes|porte-|lancer_passe|refresh_hb' | grep -v grep | head -20", "description": "Check remaining full-pass processes after kill", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Correction du test « sans torch » de la porte codec-listes

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-codec-listes.sh — l'adressage des listes ne peut pas mentir en silence.
3: #
4: # POURQUOI CETTE PORTE EXISTE. Le dépôt a déjà retiré un gain de ×2,17 parce que
5: # le code proposé violait l'inégalité de Kraft (Σ2^−l ≈ 1,99) : le modèle de coût
6: # oubliait ce qu'il fallait transmettre pour décoder. Toute mesure d'adressage
7: # Huffman doit donc prouver, à chaque passe, quatre choses :
8: #   1. le code est DÉCODABLE (Kraft ≤ 1, et l'aller-retour rend les symboles) ;
9: #   2. il ne dépend que de la marginale — permuter l'alphabet ne change pas un bit,
10: #      et c'est la définition même de ce qu'un Huffman d'adresses peut ou ne peut
11: #      pas voir ;
12: #   3. il est DOMINÉ à basse densité (le fait négatif, qui décide de la conclusion) ;
13: #   4. le préfixe partagé ne s'invente pas de hubs quand il n'y en a pas (contrôle
14: #      négatif du contrôle).
15: # Puis la porte relit le JSON de la fiche : s'il contient un hub « gagnant » sans
16: # hubs détectés, ou un Huffman « gagnant » sur du uniforme, la fiche est fausse.
17: #

… [2073 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Blocage explicite de torch dans le test d'import codec-listes

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh", "old_string": "python3 - <<'PY' || { echo \"  ❌ le codec dépend d'autre chose que numpy\"; exit 1; }\nimport importlib.util, sys\nassert importlib.util.find_spec(\"torch\") is None, \"torch est installé dans … [672 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh has been updated successfully.
  ```

### 🤖 Assistant

⏵ Test de la porte corrigée puis commit

- **bash** `{"command": "bash tools/porte-codec-listes.sh; echo \"RC:$?\"", "description": "Test corrected codec-listes gate", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
  codec importé sans torch (torch bloqué)
=== 3. les chiffres publiés sont cohérents entre eux ===
  JSON : reports/listes-huffman.json
  45 course(s) cohérentes : hubs, hubs_zipf, libre, taille, uniforme
=== 4. l'
… [107 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit du correctif porte-codec-listes

- **bash** `{"command": "git add tools/porte-codec-listes.sh && git commit -m \"Porte codec-listes — bloquer torch explicitement dans le test d'import (torch installé dans ~/.local depuis le 17/12)\" | tail -4; echo \"RC:${PIPESTATUS[0]}\"", "description": "Commit codec-listes gate fix", "workdir": "/home/steph … [38 caractères tronqués]`
