# Session DSH — relecture

- identifiant : `74cd6664-694b-4447-a079-0a2995824089`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 15:52:19
- agent : standard


## Tour 1

### 👤 Utilisateur

Évalue la possibilité de faire un modèle neuronal à poids fixe multicouche sur fpga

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

⏵ Exploration du dépôt pour comprendre l'état et les travaux liés au FPGA

- **bash** `{"command": "ls -la && echo \"---\" && ls docs reports journal 2>/dev/null | head -100", "description": "Lister la racine et les dossiers principaux"}`

  ```
total 212
drwxr-xr-x. 1 stephane stephane    786 18 déc 12:50 .
drwxr-xr-x. 1 stephane stephane   2710  5 déc 08:54 ..
-rw-r--r--. 1 stephane stephane   9928 18 déc 12:50 AGENTS.md
drwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench
drwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build
drwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab
drwxr-xr-x. 1 stephane stephane   2868 19 déc 00:01 data
drwxr-xr-x. 1 stephane stephane     56 16 nov 00:38 dist
drwxr-xr-x. 1 stephane stephane    138 19 déc 13:53 docs
drwxr-xr-x. 1 stephane stephane     92 28 oct 16:25 drave-core
drwxr-xr-x. 1 stephane stephane    136 16 nov 04:07 drave.egg-info
drwxr-xr-x. 1 stephane stephane    220 19 déc 15:50 .git
drwxr-xr-x. 1 stephane stephane     22 16 nov 03:51 .github
-rw-r--r--. 1 stephane stephane    653 15 nov 22:25 .gitignore
-rw-r--r--. 1 stephane stephane    225  1 nov 10:50 .gitmodules
drwxr-xr-x. 1 stephane stephane   1592 19 déc 00:15 journal
drwxr-xr-x. 1 stephane stephane      0  3 déc 08:33 lig-fr
drwxr-xr-x. 1 stephane stephane    100  3 nov 09:12 models
drwxr-xr-x. 1 stephane stephane    114 25 sep 15:24 __pycache__
-rw-------. 1 stephane stephane   1593 16 déc 15:09 pyproj
… [2406 caractères tronqués]
  ```

- **grep** `{"pattern": "FPGA|fpga|poids fixe|poids fixes|fixed.weight|multicouche", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
Found 250 of 5453 matches

README.md
Line 147: Quadro, logique FPGA). Deux chiffres qui comptent : l'int8 sur le cache KV coûte **+1,5 %** de perplexité à 512
Line 317: 29,37 G év/s bat la projection FPGA de 19,3 G). Les **chiffres, les contrôles et les négatifs**
Line 326: - **Le FPGA** : le matériel existe (4 cartes + ring 40G, et P1 est clos — le débit ne le justifie pas) ; il

bench/gpu_scatter.py
Line 2: """bench/gpu_scatter.py — P1 : la dispersion GPU optimisée bat-elle la projection FPGA ?
Line 6: pour 4 cartes Stratix V (4 × 4,83 G, bornées par leur DDR3). Le FPGA n'a donc,
Line 113:     print(f"meilleur débit : {meilleur:.2f} G év/s  (projection FPGA 4 cartes : 19,3 · "

docs/README.md
Line 94: | [`implantation/strategies-fpga.md`](implantation/strategies-fpga.md) | stratégies [FPGA](theorie/glossaire/entrees/fpga.md) : P0/P1/P2, M0/M1, RTL |
Line 95: | [`implantation/plan-4-fpga-40g.md`](implantation/plan-4-fpga-40g.md) | quatre cartes : câblages 40G, rôles, images, portes |
Line 96: | [`implantation/plan-blocs-fpga.md`](implantation/plan-blocs-fpga.md) | plan des blocs fonctionnels candidats au FPGA (P0–P5, J0–J5) |

run_sparsity.py
Line 175:           "≈ 3 400 ALM pour 
… [39667 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de l'état courant, de la roadmap et des documents FPGA

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-12-19, 15 h 20 HNE (A5.4 : horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2)**
4: 
5: > **État courant, pas histoire.** Une page courte pour entretenir : les **capacités** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), le **plan** dans [`roadmap.md`](roadmap.md), le détail complet dans l'[archive](../archive/etat-detail-2026-12-19.md). Les sessions actives gardent leur plan lié.
6: 
7: ## Sessions en cours
8: 
9: ### Session `a1801d4d-74cf-44ec-a409-c240e11ff56c` — Chantiers FPGA *(active)*
10: 
11: - **Id** : `a1801d4d-74cf-44ec-a409-c240e11ff56c` — [`plan.md`](../../journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md).
12: - **Rôle** : FPGA (A5.4), 40G/ring.
13: - **Plan** : retest 4 JTAG, VJTAG/I2C, lien 40G.
14: - **Ambition** : lien 40G.
15: - **Stratégie** : mesurer, consigner, isoler.
16: - **Objectif final** : lien NIC mesuré.
17: - **Ce qu'elle fait** : **horloge MAC/PCS 312,5 MHz** corrigée, **4/4 loopback** `0xA5A503E3`, **3 liens DAC** carte↔carte, **NIC 
… [5727 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de Drave — le plan unique
2: 
3: > **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur), **I** (interactions) et les lignes **S** (structures), **L** (langue), **D** (données). L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Cette page est un **index de pilotage** : les **capacités acquises** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), l'**état courant** dans [`en-cours.md`](en-cours.md), les détails dans [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) et [`reports/README.md`](../../reports/README.md).
4: 
5: ## Comment lire
6: 
7: - **États** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une ressource absente.
8: - **Carpe diem** : un chantier est **fait** quand il est mesuré, écrit (fiche + docs) et committé ; sinon il reste dans la liste.
9: - **Un seul plan, cinq programmes** : on charge **une** page de programme, jamais tout le plan.
10: - **Règle d'entretien** : une ligne par item ouver
… [4184 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rniE \"poids (fixe|fixés|fixees|figés|figes|gelés|gelés)|fixed[- ]weight|virgule fixe|fixed[- ]point|poids fixe\" docs reports journal --include=\"*.md\" --include=\"*.json\" | head -80", "description": "Chercher les mentions d … [30 caractères tronqués]`

  ```
docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md:416:> convergence ; fixed point)* — une méthode qui s'approche du résultat par étapes
docs/implantation/diehl-cook.md:669:| H1 | STDP apprend mieux que des poids gelés | accuracy tenue à l'écart | poids aléatoires gelés | **+5 pts** |
docs/implantation/diehl-cook.md:785:| **D3** | STDP apprend-il ? | accuracy > poids aléatoires gelés | poids gelés = témoin |
reports/rapport-r06-calibration.md:6:> que les poids fixés (égaux sur le lexical, **pires** sur les paraphrases : 0,366 contre 0,415).
reports/rapport-r06-calibration.md:33:la logistique sur-apprend 25 à 42 exemples. Les poids fixés restent.
reports/rapport-r06-calibration.md:54:   paie — et les poids fixés sont déjà bons.
reports/rapport-r06-calibration.md:71:- `tools/declencheur.py --courbe` — la courbe (tailles × tirages × poids fixés/appris).
reports/rapport-natif-val-deux-decoupages.md:24:(17,3 à 22,6 selon le morceau) ; ici on le chiffre sur des poids figés : **le choix de la
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md:12798:// Format fixed-point : Q0.16 (16 bits fractionnaires, valeurs [0, 1))
journal/sessions/8b6d46ab-6ad0-4648-92a
… [8789 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/Qtrinet-bootstrap.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/Qtrinet-bootstrap.md</path>
<type>file</type>
<content>
1: # CAHIER DES CHARGES : Architecture d'Inférence LLM Ternaire (Bit-Slicing) sur Cluster FPGA
2: 
3: **Destinataire :** Instance DeepSeek-V4.1 (Rôle : Ingénieur Système HPC & Concepteur FPGA Senior)
4: **Projet :** Portages de modèles LLM vers une exécution 100% logique (sans DSP) via adressage relationnel (CSR) et anneau matériel.
5: 
6: ---
7: 
8: ## 1. Contexte et Topologie Matérielle
9: L'objectif de ce projet est de concevoir un pipeline complet (Python -> Linux -> PCIe -> FPGA) pour exécuter l'inférence de modèles de langage (LLMs) locaux. La méthode repose sur la décomposition des poids quantifiés en plans de bits ternaires (1.58-bit : -1, 0, +1), permettant de remplacer les multiplications (DSP) par de simples opérations de routage, d'addition et de décalage (Shift) implémentées dans les LUTs.
10: 
11: **Infrastructure cible :**
12: *   **Hôte :** Station Dell Precision 7910 sous openSUSE Tumbleweed.
13: *   **CPU Hôte :** Dual Intel Xeon E5-2687 v3.
14: *   **GPU Hôte :** Dual Nvidia Quadro RTX 5000 (couplées via NVLink, 32 Go VRAM unifiée) pour le traitement des 
… [4110 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des stratégies FPGA, du plan des blocs et des documents récents

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-blocs-fpga.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/blocs-fonctionnels.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/strategies-fpga.md</path>
<type>file</type>
<content>
1: # FPGA et architecture native — six stratégies, leurs coûts, leurs portes
2: 
3: > **Document daté — dernière vérification : 2026-12-01** (voir § 11). Note de conception, pas une fiche de
4: > résultat : elle **calcule** à partir des mesures existantes et **projette** explicitement. La
5: > feuille de route courante est [`roadmap.md`](../pilotage/roadmap.md) ; l'état est
6: > [`en-cours.md`](../pilotage/en-cours.md).
7: >
8: > **Résumé —** Le modèle natif de 11 M change le régime du FPGA : **1,68 M d'événements par
9: > token** au lieu de **352,8 M** pour le 0,5 B Q8, et un fichier quantifié de **3,61 Mo**
10: > (mesuré sur la variante 11,3 M à 6 000 pas) pour **4,91 Mo** de M20K — à condition de ramener
11: > le KV à la **fenêtre 256** (0,69 Mo) ; la fenêtre 512 du point de contrôle fait déborder (104 %).
12: > Mais **84 % de l'arithmétique est l'attention** (projections 1,20 M + QK/AV 1,38 M), pas le FFN creux
13: > (**5,7 %**, 0,17 M) : la bonne implantation n'est pas un moteur d'événements homogène, c'est
14: > une **pipeline hétérogène par bloc** — D
… [45766 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/plan-blocs-fpga.md</path>
<type>file</type>
<content>
1: # Plan des blocs fonctionnels pour le FPGA (19/12/2026)
2: 
3: > **Résumé.** Plan de candidature et d'ordre des **blocs fonctionnels** qui bénéficieront du FPGA quand l'infrastructure A5.4 sera fonctionnelle. Ce n'est pas un engagement RTL : chaque bloc doit d'abord passer le contrat [`blocs-fonctionnels.md`](../theorie/blocs-fonctionnels.md), un A/B CPU/GPU, puis les portes du ring. L'infra est en cours : **horloge MAC/PCS 312,5 MHz corrigée**, 4/4 loopback, 3 liens DAC carte↔carte, **NIC 0/2** (`Disabled`) → design deux ports QSFP0+QSFP1 puis isoler NIC/AOC ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md)). **Ne pas charger** pour une autre tâche ; les stratégies matérielles détaillées sont dans [`strategies-fpga.md`](strategies-fpga.md) et [`plan-4-fpga-40g.md`](plan-4-fpga-40g.md).
4: 
5: ## 1. Critères de sélection
6: 
7: Un bloc est candidat FPGA seulement si les **quatre conditions** sont réunies :
8: 
9: 1. **Gain mesuré** contre CPU/GPU sur le même contrat : débit (événements/s, jetons/s, octets/s), latence, énergie par événement ou p
… [6003 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/blocs-fonctionnels.md</path>
<type>file</type>
<content>
1: # Blocs fonctionnels — surface native Drave, intérieur multicouche natif ou matriciel
2: 
3: > **Résumé.** Un **bloc fonctionnel** est l'unité que le bus expose : seules ses **couches de surface** sont dans le graphe natif Drave (ports typés, DRVM/DRVF, trace et rejeu de surface) ; son **intérieur multicouche** reste opaque au bus et peut être exécuté soit en **natif Drave** (blocs événementiels/creux), soit par une **version matricielle standard** (noyaux denses CPU/GPU, puis FPGA), sous le même contrat et les mêmes portes. On peut ainsi optimiser une pile de couches (fusion, quantification, dense vs creux, backend) sans changer le bus ni la surface observable.
4: 
5: ## 1. Le problème
6: 
7: Aujourd'hui, un modèle natif expose ses **blocs/couches** dans DRVM et le bus peut tracer, router et rejouer chaque frontière. C'est précieux pour l'observabilité, mais coûteux quand on veut :
8: 
9: - optimiser une **pile multicouche** (par exemple un MLP profond, un encodeur, un petit décodeur) sans exposer chaque couche au bus ;
10: - comparer une implémentation **
… [6693 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls journal/2026-12-19 journal/2026-12-18 2>/dev/null && echo \"---\" && git log --oneline -15 && echo \"---\" && git status --short | head -30", "description": "Lister journaux récents et état git"}`

  ```
journal/2026-12-18:
distribue.md
docs.md
memoire.md
mesures.md
modele.md
moteur.md
portes.md
README.md

journal/2026-12-19:
distribue.md
docs.md
memoire.md
mesures.md
moteur.md
README.md
---
2e8f720af A5.4 — horloge MAC/PCS 312,5 MHz : loopback 4/4 (0xA5A503E3), 3 liens DAC, NIC 0/2
0c9458432 REFONTE DOCS — horodatage en-cours corrigé (13 h 55 HNE)
57aebd895 REFONTE DOCS — en-cours/manques/roadmap courts et référencés, archive détaillée du 19/12, capacités réelles, blocs fonctionnels surface/matriciel (POC + plan FPGA)
f13a27a98 A5.4 — 4/4 JTAG, 4 cartes reprogrammées 0xA5A501E6, 8/8 cages avec module ; lien 0/2
31093c4ab Journal — digest de session des suites Sophontic
8132a8cc7 VEILLE SOPHONTIC, PORTE-PERTURBATION R31/R21, INSPECTION QSD — 102 paires flip/hold (raccourci 18/18 et 30/30), QSD 16 tests, 55 obligations, Lean 8 jobs 0 sorry ; 1 204 fiches / 1 681 JSON
ff2f258c9 Matin 19/12 clôture — passe complète 113 portes (111 vertes, 2 rouges tolérées indice 841 s/melange 104 s), réplications R31/R21/R22 intégrées ; 1 201 fiches / 1 678 JSON
eb329ecd7 Matin 19/12 vague 18 — réplications : R31 court s2 8/24 (70/72), R21 table s2 30/30, R22 store s2 96,7 % ; 1 201 fiches / 1 678 JS
… [1653 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des travaux existants sur MLP, poids aléatoires/gelés et RTL FPGA

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls docs/implantation && echo \"--- sessions ---\" && ls journal/sessions | tail -20 && echo \"--- FPGA sibling ---\" && ls ../FPGA-Stratix-V 2>/dev/null && ls ../FPGA-Stratix-V/rtl 2>/dev/null | head -50 && ls ../FPGA-Stratix-V/docs  … [93 caractères tronqués]`

  ```
adaptateurs-i12.md
banc-lecture.md
bloc-code.md
bloc-linguistique.md
bloc-maths.md
bloc-tableaux.md
configuration-nvme-raid-amd.md
contexte-long.md
convertisseur.md
corpus-gele.md
diehl-cook.md
document-graph.md
encodeur-visuel.md
format-clusters.md
format-flux.md
format-liste-h.md
format-rsn.md
lecteur-controleur.md
llm-externe.md
modele-natif-3-niveaux.md
moteur-de-pensee.md
numa-segregation.md
pipeline-lecture.md
plan-4-fpga-40g.md
plan-blocs-fpga.md
strategies-fpga.md
tete-balayage.md
tokenisation.md
--- sessions ---
session-c3f599ea-570a-4db4-ad78-8eff22004a4c
session-c6d0e659-7d2e-4d23-a2b4-d50387bb6f61
session-cbce9c66-4423-4a44-a112-b8c9f8b333dc
session-cd495112-6c06-43ec-b56a-47ad7d92ba6f
session-cdb927b4-dcca-467a-b92d-d81e6210e8d3
session-ce875934-0cf6-4434-a91d-cbca647b11b3
session-d58794d6-d201-493e-b6ab-fffee9656e15
session-e0896820-1b14-4849-a926-cc56f678b88d
session-e1ad947b-50b1-4758-a921-5267225bf642
session-e3fa8f1c-e304-4a0b-922a-79e5a1a580e5
session-e466b49c-4fcb-4b34-b5a8-5bc193487415
session-e73a3601-e2c6-417c-a009-88ffadca4e61
session-e859fb38-db3e-4156-84d9-b0dd56bc7aa2
session-e8c327f2-a7ec-464a-8e40-0615e5befecb
session-e9ee2692-96f9-42d2-886c-c5abfb51ce0
… [731 caractères tronqués]
  ```

- **grep** `{"pattern": "MLP|multicouche|perceptron|poids aléatoires|poids gelés|poids figés|non entraîné|frozen|ELM|reservoir|réserve|random feature|features aléatoires", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs"}`

  ```
Found 113 matches

docs/produit/interactions.md
Line 144: | **I09 natif** | (banc) | ports N1/N2/N3 + A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12 ([rapport](../../reports/rapport-i09-natifs-multisurfaces.md)) ; **DRVM réel** (19 blocs, 126 tenseurs) en features top-5 : A/B négatif (1,0 vs 0,3333/0,5/0,5) ([rapport](../../reports/rapport-i09b-drvm.md)) ; **A301b `drave-n0`** MLP numpy entraîné (N1/N2 égalité 1,0, N3 0,1667 vs minimax 1,0, négatif écrit) ([rapport](../../reports/rapport-i09-drave-n0.md)) | **clos (17/12, négatif)** : tête hors DRVM, `torch`/B13-T15 absents |
Line 169: - **Modèle natif réel** : I09 est clos (17/12, négatif) — `drave-n0` MLP numpy entraîné (N1/N2

docs/methode/continuite.md
Line 103: **Contrat de synergie** : **plan**, **ambition**, **stratégie**, **objectif final** — ce que la session réserve/attend

docs/methode/modularisation.md
Line 74: **Contrainte à préserver** : le crate est aujourd'hui **std seul, sans aucune

docs/methode/portes.md
Line 64:   [`plan-travail.md`](../pilotage/plan-travail.md) (la passe complète réserve `machine`) : elle ne vaut que si le
Line 65:   verdict est lu avec la réserve des portes de temps — la charge CPU de l'a
… [32032 caractères tronqués]
  ```

- **grep** `{"pattern": "MLP|multicouche|perceptron|poids aléatoires|poids gelés|poids figés|frozen|ELM|reservoir|réserve|random feature", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports", "include": "*.md"}`

  ```
Found 250 of 457 matches

reports/rapport-portes-p0-p9.md
Line 59: **Ce qu'il ne dit pas.** Deux réserves, nommées :

reports/rapport-localite-activation.md
Line 15: PCIe. S'y ajoutent un **prédicteur** (un petit MLP qui devine l'ensemble actif

reports/rapport-travail-reel.md
Line 120: **Oui pour gpt-oss aussi**, avec deux réserves : son gabarit de conversation

reports/rapport-harnais.md
Line 14: | Couche | Activations nulles (MLP) | Nulles (après SiLU) | Événements MLP | Événements attention |

reports/rapport-mur-memoire-4bits.md
Line 109: | configuration | PPL | écart | tok/s | projets+MLP (ms/jeton) |

reports/rapport-grappes.md
Line 3: Modèle : MLP 32→64→10, structure **imposée à l'entraînement**
Line 56: > ⚠️ Mesures sur un MLP de 2 688 poids : les valeurs absolues ne se transposent

reports/rapport-optimisations-auto.md
Line 69: `VRAM libre − 2 Go de réserve CUDA − le commun`. La VRAM lit à 84,9 Go/s contre

reports/rapport-encodage.md
Line 8: Modèle : MLP 32→64→10 (2688 poids), référence float 76.07 %.
Line 83: > *densités atteignables* viennent du MLP jouet : sur un LLM réel, 5-12 % de

reports/rapport-precision.md
Line 3: Modèle minimal (MLP 32→64→10, 2688 poids), référ
… [29365 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-12-19/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/2026-12-19/README.md</path>
<type>file</type>
<content>
1: # 2026-12-19
2: 
3: > **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
4: > [`journal/2026-12-19/`](README.md). Le récit écrit à la main est conservé plus bas, dans
5: > le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
6: > [l'index des sessions](../README.md#sessions).
7: 
8: **17 commits** · **22 session(s)** · **5 thème(s)**
9: 
10: ## Thèmes du jour
11: 
12: | thème | commits | fichier |
13: |---|---|---|
14: | distribue | 5 | [distribue.md](distribue.md) |
15: | docs | 3 | [docs.md](docs.md) |
16: | memoire | 2 | [memoire.md](memoire.md) |
17: | mesures | 6 | [mesures.md](mesures.md) |
18: | moteur | 1 | [moteur.md](moteur.md) |
19: 
20: ## Sessions DSH
21: 
22: | session | titre | début | durée | liens |
23: |---|---|---|---|---|
24: | `0ae8bd82-4596-49b8-97a6-0acbfe4959d4` | Dépôt : /home/stephane/Data13TB/stepha | 2026-12-19 11:50 | 0.4 h | [rapport](../sessions/0ae8bd82-4596-49b8-97a6-0acbfe4959d4/rapport.md) · [digest](../sessions/0ae8bd82-4596-49b8-97a6-0acbfe4959d4/digest.md) |
25: | `0bc13
… [8903 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des rapports MLP/FPGA et du prototype bloc fonctionnel

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-bloc-fonctionnel-drvm.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/bilan-multi-materiel.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-bloc-fonctionnel-drvm.md</path>
<type>file</type>
<content>
1: Objet : intégrer le champ optionnel `bloc_fonctionnel` dans DRVM (Rust et Python) et mesurer un A/B réel matriciel dense vs natif événementiel sur un MLP réel.  
2: Question : le contrat DRVM est-il validé strictement sans casser les anciens manifestes, et les deux profils d'exécution sont-ils équivalents sur un MLP réel avec quels coûts mesurés ?  
3: Verdict : oui — validation stricte Rust/Python verte, ancien manifeste inchangé, A/B réel équivalent (écart max 3,11e-15 ≤ tolérance 1e-4), matriciel 0,991 ms médian vs natif 6,189 ms (×6,24).  
4: Date : 2026-12-19  
5: Chiffre : écart max matriciel/natif 3,1086e-15 (tolérance 1e-4) ; temps médian 0,9914 ms (matriciel) contre 6,1891 ms (natif), rapport 6,24× ; 1 539 événements (12 312 o à 8 o/événement) contre 2 752 valeurs denses (11 008 o à 4 o/valeur).  
6: Mesure : `python3 tools/bloc_fonctionnel_ab.py --repetitions 30 --tolerance 1e-4 --sortie-json reports/bloc-fonctionnel-drvm.json` ; Rust `cargo test --release` 175 tests verts ; Python `pytest` 14 tests + 30 sous-tests verts ; `bloc_fonctionnel.
… [4824 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/bilan-multi-materiel.md</path>
<type>file</type>
<content>
1: # Bilan multi-matériel — CPU, FPGA, GPU
2: 
3: État au terme des trois implémentations. Tous les chiffres marqués **mesuré** ont
4: été pris sur cette machine, avec le code de ce dépôt ; ceux marqués *projeté* ou
5: *déduit* le sont explicitement, avec leur base.
6: 
7: Machine : 2 × Xeon E5-2687W v3 (20 cœurs / 40 threads, 125 Go), 2 × Quadro
8: RTX 5000 (16 Go, NVLink 25,78 Go/s), 1 carte Stratix V GS (Storey Peak,
9: DDR3 9,66 Go/s, PCIe Gen3 ×8 6,5 Go/s, QSFP+ 4,8 Go/s).
10: 
11: Modèle de référence pour toutes les comparaisons : **Qwen2.5-0.5B-Instruct Q8_0**,
12: 494 M de poids, 4 864 dimensions cachées, 24 couches. Un token = **352,8 M
13: d'événements** (0,7 Go de listes lues).
14: 
15: ---
16: 
17: ## 1. Ce qui a été construit
18: 
19: | Cible | Livrable | Taille | Vérification |
20: |---|---|---|---|
21: | **CPU** | `drave-core` — moteur d'événements, tokenizer BPE, forward Qwen2, génération, perplexité | **2 547 lignes de Rust, `std` seul, 0 dépendance** | tokens identiques à la référence numpy ; perplexité identique ; 14/14 au banc des décodeurs |

… [8710 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls work | head -80 && echo \"---\" && ls work | grep -iE \"fpga|bloc|mlp|poids|fixe\" && echo \"---\" && wc -l docs/implantation/diehl-cook.md docs/theorie/modele-natif.md docs/theorie/architecture-native.md reports/rapport-minimal.m … [148 caractères tronqués]`

  ```
a62-alpha
a62-calibration
a62-flux-int6
a62-flux-quant
a62-graine-reelle
a6.2-int4-robustesse
a6.2-int4-robustesse-en2
a62-latence
a62-politique-q
adaptateur-v14
agent-local
atomes_cohortes.py
attente_portes.sh
banc-contenu-run1.log
banc-contenu-run3b.log
banc-contenu-run3c.log
banc-contenu-run3.log
banc-contenu-verif.json
banc-performance
bge-m3-build.log
bge-m3.log
bge-test.log
bilan-nuit-1213.md
bilan-nuit-1218.md
bloc-fonctionnel-drvm
calibration-v14
chantier
chef-v14
chrono-couches
clean
coalescence
corpus-commun
corpus-propre-large
corpus-wiki-langues.log
corpus-wiki.log
corpus-wiki-reste.log
cout_fpga.py
decisions-2026-12-17
dedup
dossier-vivant
dr
echantillon-seuil.log
echantillon_seuil.py
entete-references.txt
essai-banc-contenu.json
essai-banc-contenu-llm2.json
essai-banc-contenu-llm.json
etat-final.err
etat-final.json
finaliser_ocr.py
flux-a6.2
fpga-couts.png
fpga-strategies.png
frontiere
gen_svg_fpga.py
hub-nuit.md
j32
j71
lancer_passe_18_12.sh
lancer_passe_matin_1219.sh
lancer_passe_nuit_1218.sh
lexique-de-build.log
lexique-de-serveur.log
lexique-v14
listes
livres_paralleles
llama-14b.log
llama-14b-ngl20.log
llama-1.5b.log
llama-3b-test.log
long
lot-100
maj_references2
… [487 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-minimal.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-minimal.md</path>
<type>file</type>
<content>
1: # Drave — test de principe : modèle minimal en ternaire / multi-bits
2: 
3: Modèle : MLP 32→64→10, entraîné sur 4096 exemples synthétiques, évalué sur 1024.
4: 
5: ## 1. Fidélité de la quantification
6: 
7: | Format des poids | b/poids | Accuracy | Δ vs float |
8: |---|---|---|---|
9: | float32 (référence) | 32.00 | 76.07 % | +0.00 pt |
10: | int8 (signe-magnitude) | 8.00 | 76.27 % | +0.20 pt |
11: | int4 (signe-magnitude) | 4.00 | 74.12 % | -1.95 pt |
12: | ternaire 1,58 b (dense 2 b) | 2.00 | 49.71 % | -26.37 pt |
13: | multi 2 plans ternaires | 4.00 | 73.44 % | -2.64 pt |
14: | multi 3 plans ternaires | 6.00 | 74.12 % | -1.95 pt |
15: | multi 4 plans ternaires | 8.00 | 75.98 % | -0.10 pt |
16: 
17: ### Chemin entier (ce que fera le FPGA : add/sub, aucun DSP)
18: 
19: | Mesure | Valeur |
20: |---|---|
21: | Exactitude arithmétique — couche 1 (entier vs flottant, mêmes entrées) | 4.233e-07 |
22: | Exactitude arithmétique — couche 2 | 1.861e-06 |
23: | Erreur de quantification des activations — couche 1 | 1.089e-01 |
24: | Erreur de quantification des activations —
… [4134 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche ciblée « fixed-weight » et lecture des documents natifs/diehl-cook

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rniE \"fixed[- ]weight|poids fixe|poids fixes|poids constant|constants? weight|weight[- ]frozen|gel[ée]s?|[ée]pingl[ée]s?|fig[ée]s?\" docs reports --include=\"*.md\" | grep -iE \"poids|weight|fpga|neuron|r[ée]seau|MLP\" | head  … [81 caractères tronqués]`

  ```
docs/archive/cerveau-facultes.md:25:| **mémoire de travail** | **tampon exact** `--memoire K` — et le réseau **ne l'apprend pas** (R² −1,09 → **−2,77** entraîné) | R² **1,000**, erreur nulle, poursuite de `v[t−8]` ; avec le tampon en entrée, le modèle gelé lit **+0,879** et l'entraîné **+0,964** | **0 paire de plus** | ✅ |
docs/archive/etat-cerveau.md:107:| **E6** | poids log-normaux | ⚠️ **chiffres RÉTRACTÉS, puis corrigés** | le plan 2×2 refait proprement (occupation identique dans les quatre cases) : à **25 %** gardés — dense **49,4291** · signes figés + magnitudes libres **41,6677** · log-normal signes libres **59,1526** · log-normal signes figés **71,1531**. ⇒ **la loi log-normale COÛTE** (seul effet cohérent, ×1,20 à ×1,71) et **la contrainte de signe n'a pas d'effet cohérent** (×1,19 dans un sens, ×0,83 dans l'autre : interaction). Les chiffres du 11/10 annonçant ×1,09 et « trois graines » sont **retirés** : ils venaient de deux défauts du harnais (l'attention n'était pas élaguée pour les variantes reparamétrées ; l'inverse était appliqué deux fois à l'installation, poids ±12 au lieu de ±0,08). Les deux défauts sont **rallumables** et surveillés par `tools/porte-harnais-inva
… [10852 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/diehl-cook.md", "limit": 220}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/architecture-native.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/diehl-cook.md</path>
<type>file</type>
<content>
1: # Un bloc Diehl & Cook dans Drave — implémenter un réseau impulsionnel sans franchir les niveaux
2: 
3: > **Ce que ce document est.** Le **cahier d'implémentation** d'un bloc de type **Diehl & Cook (2015)** dans
4: > Drave : le modèle d'origine, ses équations, le contrat de ports, le manifeste DRVM, le flux DRVF,
5: > l'entraînement, les contrôles et les portes — et surtout **où le placer** dans la séparation à trois niveaux
6: > (surface → RSN → pensée) sans que la surface fuite au centre. Le modèle d'origine : Diehl & Cook,
7: > *Unsupervised learning of digit recognition using spike-timing-dependent plasticity*, Front. Comput.
8: > Neurosci. 9:99, 2015, [doi:10.3389/fncom.2015.00099](https://doi.org/10.3389/fncom.2015.00099).
9: > Le code de référence est [peter-u-diehl/stdp-mnist](https://github.com/peter-u-diehl/stdp-mnist).
10: 
11: > **Fiche concept — le bloc impulsionnel.**
12: > Un réseau **LIF à conductance**, entraîné par **STDP** locale, avec **inhibition latérale** et **seuil
13: > adaptatif**, qui apprend des **prototypes** sans étiquette. Dans D
… [14298 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/architecture-native.md</path>
<type>file</type>
<content>
1: # Architecture native Drave — le format et le modèle
2: 
3: > **Décision.** Drave ne doit pas être un consommateur de GGUF ni un petit Qwen3-MoE. GGUF est un
4: > **conteneur de tenseurs** ; Qwen3-MoE est une **architecture générique**. Les deux supposent un
5: > modèle **monolithique, dense, exécuté d'un bloc**, alors que Drave est un **graphe de blocs
6: > événementiels**, avec des sorties précoces, des routes, des contrats d'activation et du rejeu.
7: > On repart donc **à neuf** : un format **DRVM** et un modèle **`drave-n0`**, entraîné pour ce
8: > régime, pas adapté après coup.
9: 
10: ## 1. Ce qui ne va pas avec GGUF
11: 
12: GGUF sait stocker des **tenseurs** et des **métadonnées** ; il ne sait pas dire :
13: 
14: | ce dont Drave a besoin | GGUF |
15: |---|---|
16: | un **graphe de blocs** avec ports et régions | absent |
17: | des **sorties précoces** et un **réflexe** | absent |
18: | une **table de routage** (experts, blocs, seuils) | absent |
19: | un **contrat d'activation** (liste valuée, dtype, échelle) | absent |
20: | un **rejeu** reproduct
… [6494 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,140p' docs/theorie/modele-natif.md && echo \"=== fin ===\" && sed -n '1,120p' README.md", "description": "Lire le modèle natif et le README"}`

  ```
# Le modèle Drave natif — un graphe, un flux, trois niveaux

> **Ce que ce document est.** La **théorie** du modèle natif : ce qu'il est (un **graphe de blocs** exécuté sur un
> **bus de faits**), ce qui le distingue d'un transformeur monolithique, et le **principe de séparation à trois
> niveaux** — surface, RSN, pensée — qui rend la neutralité **mesurable** au lieu de la promettre. Les **chiffres**
> de `drave-n0` et des campagnes N sont dans [`reports/`](../../reports/) ; le **format** dans
> [`architecture-native.md`](architecture-native.md) et [`format-flux.md`](../implantation/format-flux.md) ;
> l'**implémentation d'un bloc impulsionnel** dans [`diehl-cook.md`](../implantation/diehl-cook.md).

> **Fiche concept — le modèle natif.**
> Un modèle Drave n'est pas un fichier de tenseurs : c'est un **graphe de blocs** dont les arêtes portent des
> **contrats typés**, exécuté par un **bus de listes valuées**, et **rejouable** à l'octet. `drave-n0` en est la
> première instance : 6 blocs, des octets, une attention locale, un FFN creux routé, 3 têtes précoces, une cellule
> de pensée et un pont.
> **Glossaire :** [couche / étage](glossaire/entrees/couche-etage.md) · [RSN](glossaire/e
… [15538 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des poids réels du MLP et des outils de quantification/chargement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -lh work/n2h/ 2>/dev/null | head -20 && ls -lh work/listes/ 2>/dev/null | head -20 && echo \"--- drvm ---\" && python3 tools/drvm.py inspect work/n2h/base-propre.drvm 2>&1 | head -60", "description": "Vérifier le DRVM réel et insp … [20 caractères tronqués]`

  ```
total 1,4G
-rw-r--r--. 1 stephane stephane 2,3K 31 oct 22:27 agrege.py
-rw-r--r--. 1 stephane stephane 8,5K 31 oct 23:12 A-propre-g1.json
-rw-r--r--. 1 stephane stephane 6,1K 31 oct 23:12 A-propre-g1.log
-rw-r--r--. 1 stephane stephane 6,6K 31 oct 23:12 A-propre-g1.out
-rw-r--r--. 1 stephane stephane  46M 31 oct 23:12 A-propre-g1.pt
-rw-r--r--. 1 stephane stephane 8,5K 31 oct 23:35 A-propre-g2.json
-rw-r--r--. 1 stephane stephane 6,1K 31 oct 23:35 A-propre-g2.log
-rw-r--r--. 1 stephane stephane 6,5K 31 oct 23:35 A-propre-g2.out
-rw-r--r--. 1 stephane stephane  46M 31 oct 23:35 A-propre-g2.pt
-rw-r--r--. 1 stephane stephane 8,5K 31 oct 23:58 A-propre-g3.json
-rw-r--r--. 1 stephane stephane 6,1K 31 oct 23:58 A-propre-g3.log
-rw-r--r--. 1 stephane stephane 6,6K 31 oct 23:58 A-propre-g3.out
-rw-r--r--. 1 stephane stephane  46M 31 oct 23:58 A-propre-g3.pt
-rw-r--r--. 1 stephane stephane  83M  1 nov 04:20 base-capacite.drvm
-rw-r--r--. 1 stephane stephane  22K  1 nov 04:20 base-capacite.log
-rw-r--r--. 1 stephane stephane  83M  1 nov 04:20 base-capacite.pt
-rw-r--r--. 1 stephane stephane  552  1 nov 04:20 base-capacite.pt.json
-rw-r--r--. 1 stephane stephane  22K 31 oct 22:35 base.log
-r
… [2176 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,220p' tools/bloc_fonctionnel_ab.py", "description": "Lire le banc A/B du bloc fonctionnel"}`

  ```
#!/usr/bin/env python3
"""bloc_fonctionnel_ab.py — A/B réel matriciel dense vs natif événementiel (CPU).

Lit un MLP réel à deux couches dans un DRVM local (par défaut le FFN du bloc b0 de
`work/n2h/base-propre.drvm`), exécute la même fonction en profil `matriciel`
(numpy.matmul dense) et en profil `natif` (listes valuées creuses [indice, valeur]),
compare la sortie à la tolérance déclarée, mesure le temps médian et les
octets/événements, et vérifie des contrôles négatifs nommés. Aucun GPU.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import statistics
import time
from pathlib import Path
from typing import Any

import numpy as np

try:
    from tools import drvm
except ImportError:  # exécution directe : python3 tools/bloc_fonctionnel_ab.py
    import drvm  # type: ignore


class RefusAB(ValueError):
    """Refus nommé d'un profil ou d'une entrée de l'A/B."""


def sha256_fichier(chemin: str | Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def charger_mlp(chemin: str | Path, bloc: str
… [7060 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat ../FPGA-Stratix-V/docs/carte-storey-peak.md 2>/dev/null | head -120 && echo \"=== event_pe ===\" && sed -n '1,160p' ../FPGA-Stratix-V/rtl/event_pe.sv 2>/dev/null", "description": "Lire la fiche carte et le PE événementiel"}`

  ```
# Carte Microsoft « Storey Peak » — référence matérielle vérifiée

> Consolidation des connaissances sur la carte, vérifiées sur sources (constructeur,
> rétro-ingénierie publique) et par mesure sur la machine `Hauru` (T7910) le 2026-09-25.
> Tout ce qui n'est pas vérifié est explicitement marqué **[à vérifier]**.

## 1. Identité

| Champ | Valeur |
|-------|--------|
| Désignations | `X930613-001` (Microsoft), HP `X930613`, Microsoft `DAT6MTHUEB0`, « Storey Peak » |
| Variante | « Pikes Peak » = même carte en version PCIe seule (sans QSFP) |
| Type | SmartNIC / accélérateur FPGA (Catapult v2, Microsoft Azure) |
| FPGA | Altera **Stratix V GS** `5SGSKF40I3LNAC` — **pièce custom Microsoft** |
| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |
| PCI ID | `1414:b100` et `1414:b101` (vendor = Microsoft) |
| Format | 111 mm × 168 mm, hauteur pleine, demi-longueur, **refroidissement actif obligatoire** |
| Date | ~2014, End of Life |

Sources : [TheRetroWeb](https://theretroweb.com/expansioncards/s/microsoft-azure-x930613-001-fpga-card),
[TechInfoDepot](https://techinfodepot.shoutwiki.com/wiki/Microsoft_Azure_X930613-001),
[série de blogs J
… [13546 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' work/cout_fpga.py && echo \"=== listes json ===\" && python3 - <<'PY'\nimport json\np='reports/listes-natif-12m.json'\ntry:\n d=json.load(open(p))\n print(json.dumps(d, indent=1, ensure_ascii=False)[:3000])\nexcept Ex … [96 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""Calculs de l'étude FPGA — à partir du DRVM natif et des mesures du dépôt.
Statut : calculs, pas mesures. Les entrées mesurées sont marquées.
"""
import sys, json
sys.path.insert(0, '.')
from tools.drvm import read_drvm

D = 224; L = 6; E = 8; EH = 288; TOP = 2; DENS = 0.10; KWTA = 0.25
VOCAB = 256; WINDOW = 512; HEADS = 4

# --- 1. octets réels du DRVM 12m (mesuré) ---
f = read_drvm('work/listes/12m-lh-10.drvm')
cat = {}
for n, t in f.tensors.items():
    if 'ffn.' in n: c = 'ffn'
    elif 'qkv' in n or n.endswith('.out.weight') or n.endswith('.out.bias'): c = 'attention'
    elif 'pos.weight' in n: c = 'positions'
    elif 'embed' in n: c = 'embed'
    elif 'head' in n: c = 'heads'
    elif 'thought' in n: c = 'thought'
    elif 'bridge' in n: c = 'bridge'
    elif '.ln' in n or 'norm' in n: c = 'norms'
    else: c = 'autres'
    cat[c] = cat.get(c, 0) + t['nbytes']
total = sum(cat.values())
print('== octets DRVM 12m (mesuré) ==')
for k, v in sorted(cat.items(), key=lambda x: -x[1]):
    print(f'{k:12s} {v/1e6:8.3f} Mo  {100*v/total:5.1f}%')
print(f'{"total":12s} {total/1e6:8.3f} Mo')

# --- 2. événements par token (calculé) ---
ev = {}
ev['attention proj
… [4784 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chiffres DSP/M20K, des résultats de quantification et des négatifs réservoir

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rniE \"1 ?590|DSP.*(18|nombre|count)|1590\" ../FPGA-Stratix-V/docs ../FPGA-Stratix-V/rtl ../FPGA-Stratix-V/syn 2>/dev/null | head -40 && echo \"=== pe report ===\" && cat ../FPGA-Stratix-V/docs/rapport-pe-evenementiel.md 2>/dev … [80 caractères tronqués]`

  ```
../FPGA-Stratix-V/docs/rapport-pe-evenementiel.md:77:le chemin critique n'est pas le multiplieur. Sur 1 590 DSP et 172 600 ALMs, cela
../FPGA-Stratix-V/docs/carte-storey-peak.md:30:| DSP 18×18 | **[à vérifier]** (ordre de 1 000+) | non utilisé par les kernels « zéro DSP » |
../FPGA-Stratix-V/docs/journal-bringup.md:182:| DSP | 13 / **1 590** |
../FPGA-Stratix-V/docs/journal-bringup.md:193:   annonce **2 014 M20K** et **1 590 DSP** pour ce part.
../FPGA-Stratix-V/rtl/v14_l2_distance.sv:17:// Ressources     : 14 DSP blocks (multiplieurs 18×18 Stratix V)
../FPGA-Stratix-V/syn/db/event_pe_dsp1.map.qmsg:17:{ "Info" "ICUT_CUT_TM_SUMMARY" "477 " "Implemented 477 device resources after synthesis - the final resource count might be different" { { "Info" "ICUT_CUT_TM_IPINS" "41 " "Implemented 41 input pins" {  } {  } 0 21058 "Implemented %1!d! input pins" 0 0 "Design Software" 0 -1 1790423426127 ""} { "Info" "ICUT_CUT_TM_OPINS" "90 " "Implemented 90 output pins" {  } {  } 0 21059 "Implemented %1!d! output pins" 0 0 "Design Software" 0 -1 1790423426127 ""} { "Info" "ICUT_CUT_TM_LCELLS" "321 " "Implemented 321 logic cells" {  } {  } 0 21061 "Implemented %1!d! logic cells" 0 0 "Design Software"
… [7336 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/rapport-precision.md && echo \"=== eparsite ===\" && cat reports/rapport-eparsite.md && echo \"=== encodage ===\" && sed -n '1,120p' reports/rapport-encodage.md", "description": "Lire les rapports de précision, éparsité,  … [10 caractères tronqués]`

  ```
# Drave — la sparsité peut-elle acheter de la précision ?

Modèle minimal (MLP 32→64→10, 2688 poids), référence float **76.07 %**.

Protocole : **prune → retrain (masque fixe) → quantize → refit d'échelle**.

## Modèle de coût

Un poids ternaire non nul ne porte qu'un signe, donc un encodage creux coûte :

```
bitmap (1 bit/poids) + k bits par non-nul   =   1 + k·d   bits/poids
```

À densité donnée, **on peut dépenser les bits économisés en précision** au lieu
de les dépenser en zéros. C'est la forme utile de l'intuition « plus de nœuds ».

## Résultats (triés par coût)

| Encodage | k | Densité | b/poids | Accuracy | tok/s 7B (1 carte) |
|---|---|---|---|---|---|
| creux 1 bits d=0.125 | 1 | 8.4 % | 1.08 | 60.06 % | 10.2 **◀** |
| creux 1 bits d=0.250 | 1 | 16.8 % | 1.17 | 64.84 % | 9.5 **◀** |
| creux 2 bits d=0.125 | 2 | 11.8 % | 1.24 | 65.04 % | 8.9 **◀** |
| creux 1 bits d=0.500 | 1 | 26.6 % | 1.27 | 48.63 % | 8.7 |
| creux 3 bits d=0.125 | 3 | 12.3 % | 1.37 | 67.29 % | 8.1 **◀** |
| creux 2 bits d=0.250 | 2 | 24.0 % | 1.48 | 70.41 % | 7.5 **◀** |
| creux 4 bits d=0.125 | 4 | 12.4 % | 1.50 | 67.48 % | 7.4 |
| creux 3 bits d=0.250 | 3 | 24.8 % | 1.74 | 71.09 % | 6.3 **◀** |
| 
… [11824 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -A35 -B5 \"ELM\\|2 couches, 64 cachés\" reports/rapport-pont-semantique.md | head -120 && echo \"=== reservoir ===\" && grep -n -A15 -B5 \"réservoir\" reports/toutes-langues.md | head -80 && echo \"=== diehl H1 ===\" && grep  … [123 caractères tronqués]`

  ```
195-| constante (sortie moyenne) | 0,6677 | 0,5582 | 896 | 0,3763 |
196-| linéaire, 1 neurone | 0,6943 | 0,4752 | 1 792 | 0,7461 |
197-| linéaire, 4 | 0,7372 | 0,4343 | 4 480 | 0,5381 |
198-| linéaire, 16 | 0,7943 | 0,4096 | 15 232 | 0,3785 |
199-| linéaire, 128 | 0,8444 | **0,3691** | 115 584 | 0,2812 |
200:| **2 couches, 64 cachés** | 0,7278 | **0,5725** | 114 688 | **0,8882** |
201-| 2 couches, 256 cachés | 0,7753 | **0,5795** | 458 752 | 0,7855 |
202-| 2 couches, 1 024 | 0,8505 | 0,5564 | 1 835 008 | 0,6374 |
203-| 2 couches, 4 096 | 0,8947 | 0,5557 | 7 340 032 | 0,6048 |
204-
205-**Trois conclusions, et la première contredit l'intuition :**
206-
207-1. **Ajouter des neurones à un modèle LINÉAIRE détruit la fidélité** — 0,475 à un
208-   neurone, 0,369 à cent vingt-huit, pendant que l'entraînement monte de 0,69 à
209-   0,84. C'est du surajustement pur, et il est visible sur la seule colonne qui
210-   compte.
211-2. **Ajouter une COUCHE aide vraiment** : le deux-couches (projection aléatoire
212-   gelée + non-linéarité + lecture par moindres carrés) est la **seule** famille
213-   qui bat la constante, et il porte **la meilleure invariance** (0,8882) en même
214-   temps que 
… [18713 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,240p' tools/drvm.py | head -160 && echo \"...\" && grep -n \"def \\|class \" tools/drvm.py | head -80", "description": "Inspecter l'API de lecture DRVM"}`

  ```
#!/usr/bin/env python3
"""drvm.py — DRVM v0, le conteneur natif du modèle Drave.

DRVM n'est pas un GGUF amélioré : c'est un conteneur de **graphe** et de **blocs**.
Le manifeste porte les blocs, les ports, les routes, les têtes, le pont et la
cellule de pensée ; le payload porte les tenseurs alignés, lisibles par bloc et
mmap-ables. Le lecteur refuse une version ou un type de bloc qu'il ne connaît pas.

Structure :
  en-tête 92 o (magie, version, tailles, offsets, deux SHA-256)
  manifeste JSON canonique, aligné sur 64 o
  payload de tenseurs, chaque tenseur aligné sur 64 o

CLI :
  python3 tools/drvm.py inspect MODELE.drvm
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import mmap
import os
import struct
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

MAGIC = b"DRVM"
VERSION = 0
ALIGNEMENT = 64
HEADER = struct.Struct("<4sHH I Q Q 32s 32s")  # 92 octets
BLOCS_CONNUS = {
    "input", "local_mixer", "sparse_ffn", "state", "early_head",
    "thought", "bridge", "output",
}
SECTIONS = ("model", "graph", "tensors", "execution")

# Les clés sont des listes FERMÉES : une clé inconnue est refusée, ja
… [5687 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation d'une mesure de quantification du MLP réel (int8/int4/ternaire, chemin entier)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat .gitignore && echo \"---\" && sed -n '160,215p' ../FPGA-Stratix-V/docs/journal-bringup.md && echo \"---\" && grep -n -B10 -A25 \"−0,041\\|−0,344\\|réservoir\" reports/toutes-langues/072-72-le-dernier-mecanisme-sanctionne-par-le-m … [96 caractères tronqués]`

  ```
__pycache__/
*.pyc
.venv/
*.egg-info/
/build/
/dist/
reports/*.tmp
models/
data/
qtrinet-core/target/

# Traces de session : la copie brute reste sur disque (volumineuse, binaire),
# le digest markdown est versionné.
journal/sessions/*/session*.jsonl.zstd
journal/sessions/archive.log

# Outil de référence : la source est versionnée, le binaire se recompile
# (commande exacte dans tools/ref_logits.md).
tools/ref_logits
target/

# docwatch — SVG générés depuis les sources .puml/.mmd (docwatch les produit)
docs/**/*.puml.svg
docs/**/*.mmd.svg

# Campagnes GPU : points de contrôle et journaux de run (hors dépôt, archivés à part)
work/
---
Le calcul n'est pas le facteur limitant de cette carte : **c'est la mémoire**.

## 7. ✅ Licence Quartus obtenue et première synthèse Stratix V (2026-09-25)

**Licence** : `LR-193822_License.dat`, émise le 25/09/2026 pour la fiche SSLC `Hauru2`
(NIC `64006A551B60`) — *Quartus Prime Software 90-Day Evaluation (Standard and Pro
Editions)*, valide jusqu'au **2026-12-24**. Installée par `tools/install_license.sh`
dans `~/.altera.quartus/license.dat`. L'ancienne (`LR-171690`, NIC `b8ca3a840e66`,
expirée le 12/09) est à jeter.

> ⚠️ La licence d'évaluation *
… [6794 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools import drvm\nimport numpy as np\nwith drvm.read_drvm('work/n2h/base-propre.drvm') as d:\n    for n,t in d.tensors.items():\n        if 'blocks.0.ffn' in n or n in ('blocks.0.attn.qkv.weight',):\n          … [136 caractères tronqués]`

  ```
blocks.0.ffn.down.bias [224] f32 896 None
blocks.0.ffn.down.weight [224, 2304] f32 2064384 None
blocks.0.ffn.gate.bias [2304] f32 9216 None
blocks.0.ffn.gate.weight [2304, 224] f32 2064384 None
blocks.0.ffn.router.bias [8] f32 32 None
blocks.0.ffn.router.weight [8, 224] f32 7168 None
blocks.0.ffn.up.bias [2304] f32 9216 None
blocks.0.ffn.up.weight [2304, 224] f32 2064384 None
  ```

### 🤖 Assistant

⏵ Exécution de la mesure : quantification int8/int4/ternaire du MLP réel 224→2304→224

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/poids-fixe-fpga && cat > work/poids-fixe-fpga/mesure_quant.py <<'PY'\n#!/usr/bin/env python3\n\"\"\"Mesure de quantification du MLP réel 224->2304->224 (FFN b0, base-propre.drvm).\nSortie JSON dans work/poids-fixe-fpga/ … [11079 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/poids-fixe-fpga/mesure_quant.py", line 8, in <module>
    from tools import drvm
ModuleNotFoundError: No module named 'tools'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Relance de la mesure avec PYTHONPATH vers le dépôt

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. python3 work/poids-fixe-fpga/mesure_quant.py", "description": "Exécuter la mesure de quantification du MLP réel"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/poids-fixe-fpga/mesure_quant.py", line 202, in <module>
    res = chemin_entier(8, per_row, et)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/poids-fixe-fpga/mesure_quant.py", line 148, in chemin_entier
    W1q = np.clip(np.round(up_w / (s1 if per_row else s1)), -qmax, qmax).astype(np.int64)
                           ~~~~~^~~~~~~~~~~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (2304,224) (2304,) 
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Correction du script de mesure (broadcast et référence creuse)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path('work/poids-fixe-fpga/mesure_quant.py')\nt = p.read_text()\nt = t.replace(\"\"\"def chemin_entier(bits=8, per_row=True, etalonnage='max', X_cal=X_cal, X_eval=X_test):\n    qmax = 2 … [3333 caractères tronqués]`

  ```
{
  "date": "2026-12-19",
  "fichier": "work/n2h/base-propre.drvm",
  "sha256_drvm": "4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880",
  "dimensions": [
    224,
    2304,
    224
  ],
  "mac_par_inference": 1032192,
  "poids": 1032192,
  "octets_poids_f32": 4128768,
  "graine": 20261219,
  "n_cal": 128,
  "n_test": 64,
  "variantes": {
    "int8_par_tenseur": {
      "bps_poids": 8,
      "rel_l2_median_test": 0.006335681676641256,
      "rel_l2_max_test": 0.007583201038932521,
      "cos_median_test": 0.99998019395236,
      "rel_l2_median_sparse": 0.006280145912402022,
      "rel_l2_max_sparse": 0.007241250405378506,
      "err_poids_up_rel_l2": 0.009552900552828173,
      "err_poids_down_rel_l2": 0.011714839946256606,
      "zeros_up": 0.012166341145833334,
      "zeros_down": 0.016522119915674604
    },
    "int8_par_ligne": {
      "bps_poids": 8,
      "rel_l2_median_test": 0.0045882950724548816,
      "rel_l2_max_test": 0.0053668433512860676,
      "cos_median_test": 0.9999895668371609,
      "rel_l2_median_sparse": 0.004536100069677198,
      "rel_l2_max_sparse": 0.005200244355434857,
      "err_poids_up_rel_l2": 0.006256450914440241,
      "err_poids_dow
… [6323 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du contrôle flottant du chemin entier et recherche des résultats H1 STDP

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path('work/poids-fixe-fpga/mesure_quant.py')\nt = p.read_text()\nt = t.replace(\"\"\"    qx_f = qx.astype(np.float64) * sx\n    y1f = np.maximum(qx_f @ W1d.T + up_b, 0.0)\n    qh_f = np … [1021 caractères tronqués]`

  ```
int8_par_tenseur rel_l2_med=0.006336 max=0.007583 cos=0.99998 err_float=0 sat=0/0
int8_par_ligne rel_l2_med=0.004588 max=0.005367 cos=0.99999 err_float=0 sat=0/0
int4_par_tenseur rel_l2_med=0.1151 max=0.1405 cos=0.99368 err_float=0 sat=0/0
int4_par_ligne rel_l2_med=0.08367 max=0.09943 cos=0.99662 err_float=0 sat=0/0
ternaire_twn rel_l2_med=0.832 max=0.8418 cos=0.95869 err_float=0 sat=0/0
chemin_entier_int8_par_ligne_max rel_l2_med=0.008181 max=0.01873 cos=0.99997 err_float=9.46e-16 sat=0.00014/1.36e-05
chemin_entier_int8_par_ligne_p999 rel_l2_med=0.0102 max=0.04694 cos=0.99995 err_float=9.67e-16 sat=0.000907/0.001
chemin_entier_int8_par_tenseur_max rel_l2_med=0.009285 max=0.0189 cos=0.99996 err_float=9.56e-16 sat=0.00014/1.36e-05
chemin_entier_int8_par_tenseur_p999 rel_l2_med=0.01086 max=0.04599 cos=0.99994 err_float=9.39e-16 sat=0.000907/0.000983
chemin_entier_int4_par_ligne_max rel_l2_med=0.1496 max=0.1851 cos=0.98948 err_float=9.09e-16 sat=0.00014/1.36e-05
{'permutation_lignes_rel_l2_median': 1.3485451335777325, 'permutation_lignes_cos_median': 0.045186916093707626, 'melange_poids_rel_l2_median': 1.0751786746022685, 'melange_poids_cos_median': 0.02190382201360711, 'entree_plus_b
… [2029 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état du lien hôte↔FPGA (PCIe x1/rig) et des jalons

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '330,420p' docs/implantation/plan-4-fpga-40g.md && echo \"=== pcie x1 ===\" && head -80 ../FPGA-Stratix-V/docs/journal-pcie-x1.md 2>/dev/null && echo \"=== plan 4 cartes resume ===\" && sed -n '1,60p' docs/implantation/plan-4- … [66 caractères tronqués]`

  ```
| **PHY 40G** | aucun exemple public ; le ref design n'a que l'I2C ; pas de MAC/PCS | PRBS 2 cartes ; PCS 10G hard IP ; repli **E** (4×10G) |
| **AOC / PCIe** | AOC directionnel (A/B) et module non lisible sans root ; 3 m impose le rig à côté de Hauru ; la carte est **x8 native** (pas de x16) : 6,4 Go/s utiles, donc le pipeline oui, les deux ports dans le même sens non | vérifier le sens A/B au **premier lien** (G6b) ; `ethtool -m` avec root ; `LnkSta` déjà lu (10/12) |
| **Alimentation** | 4 × 75 W ; un slot x1 ne garantit que 25 W | slots/risers x16 câblés 12 V ; mesurer les rails ; ventilation |
| **Slot Hauru** | la NIC occupe Slot1_CPU2 (x8) ; la carte labo n'a pas de slot ; F/F+ se disputent le second | vérifier **Slot2_CPU2** : s'il est libre, la labo y va **sans riser** (NIC x8 + labo x8/x16) ; sinon, riser 2×NVMe x8x4x4 |
| **PCIe du rig** | seul PEG0 visible ; PCH absents ; la NIC l'occupe | ne pas compter sur le PCIe ; x8 sur Hauru ; JTAG ; ring |
| **Identité** | pas de serial ; les FTDI changent de chemin | étiquettes + cartographie ; ID par énumération |
| **Débit de la trace** | 5,2 Go/s > 4,8 Go/s à 40 k tok/s | compresser (`liste-h` ×2,10) ou répartir sur 2 ports |
… [12585 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' docs/pilotage/capacites.md && echo \"=== manques ===\" && cat docs/pilotage/manques.md", "description": "Lire capacités et manques actuels"}`

  ```
# Capacités réelles — ce que Drave sait faire (19/12/2026)

> **Résumé.** Ce document ne liste que les capacités **mesurées, écrites et rejouables** ; les seuils non atteints et les blocages sont dans [`manques.md`](manques.md), les prochaines actions dans [`roadmap.md`](roadmap.md), le détail chiffré et l'histoire dans les fiches `reports/` et l'[archive](../archive/etat-detail-2026-12-19.md). Une capacité marquée **prototype** est mesurée sur banc synthétique ou borné, pas encore un service général. **Ne pas charger** pour une tâche précise : lire la ligne utile.

| bloc | capacités acquises | preuve |
|---|---|---|
| **Moteur et bus (A)** | DRVM (manifeste, graphe, poids, exécution, refus), DRVF v1–v3 (trace, transport, rejeu), diff par couche, ordonnanceur opt-in A8, grappe intra-couche A7 ; flux A6.2 : 16,6 Mo = 3,12 %, routage appris ÷2 vs top-2, int4 G=32 ÷12,8 top-2 / ÷51,2 dense **porte ÷10 locale sur corpus de référence** (3/3 graines réelles), politique réentraînée sur int4 EN 32,4704 / FR 3,9837 (vs naïf 32,4768/3,9899, gain dans le bruit, flux 727 920) ; A5.4 : 4/4 JTAG, 4/4 cartes, 8/8 cages, **horloge 312,5 MHz, loopback 4/4, 3 liens DAC**, NIC 0/2 | [`A`](roadmap-a-
… [9669 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/rapport-*fpga* reports/rapport-*ring* 2>/dev/null && echo \"---\" && sed -n '1,160p' reports/rapport-fpga-40g-horloge-loopback.md 2>/dev/null | head -120", "description": "Lire les derniers rapports FPGA"}`

  ```
reports/rapport-connecteur-fpga.md
reports/rapport-fpga-40g-horloge-loopback.md
reports/rapport-fpga-jtag-4-sur-4.md
reports/rapport-module-fpga.md
reports/rapport-plan-40g-ring.md
reports/rapport-refclk-wiring.md
reports/rapport-ring-40g-phy.md
reports/rapport-ring5-bilan.md
reports/rapport-ring5-decouverte.md
reports/rapport-ring5-pass.md
reports/rapport-ring5-run2.md
reports/rapport-ring5-sim.md
reports/rapport-ring-chain-sim.md
reports/rapport-ring-chan-l4.md
reports/rapport-ring-forwarding-sim.md
reports/rapport-ring-node-dec.md
reports/rapport-ring-p1-sim.md
reports/rapport-rx-fpga.md
reports/rapport-wiring.md
---
# Le lien 40G FPGA était bloqué par l'horloge MAC/PCS à 125 MHz — corrigé à 312,5 MHz

> **Le chiffre.** `clk_txmac`/`clk_rxmac` de l'IP `alt_e40` étaient câblées sur `CLK_125M` ; l'IP
> exige **≥ 312,5 MHz** (`MAC + PCS clock - at least 312.5Mhz` dans l'adaptateur, ~315 MHz dans
> l'exemple Intel). Après PLL **125 → 312,5 MHz** : **4/4 cartes** en loopback PMA à `0xA5A503E3`
> (`lanes_deskewed=1`, `local_fault=0`), **3 liens DAC carte↔carte** à `0xA5A503E3`, NIC toujours
> **0/2** malgré lumière dans les deux sens.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`fpg
… [5876 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des règles de rédaction d'une fiche et du rangement

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md</path>
<type>file</type>
<content>
1: # Ce qu'un résultat doit porter
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
4: > résultats, ou un message de commit.
5: 
6: ## Les cinq pièces d'un résultat
7: 
8: 1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
9:    [porte](../theorie/glossaire/entrees/porte.md)) ;
10: 2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
11:    mesure pas ;
12: 3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
13:    quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
14:    grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire co
… [2865 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,160p' docs/methode/rangement.md && echo \"=== reports README head ===\" && sed -n '1,120p' reports/README.md", "description": "Lire rangement et index des rapports"}`

  ```
# Le rangement, et la revue de documentation

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). La règle la plus souvent violée du dépôt : à lire
> **avant de classer un fichier** ou de clore un sous-chantier.

## Les quatre dossiers (règle stricte)

| dossier | ce qu'il contient | ce qu'il ne contient **jamais** |
|---|---|---|
| **`docs/`** | quatre familles : **méthode**, **pilotage**, **théorie**, **implantation** — ce qui reste vrai quand les chiffres changent | des **résultats** de mesure, des tableaux de chiffres, des comptes rendus de round |
| **`reports/`** | les **résultats mesurés** : fiches, séries de mesures, tableaux, erratums, récits de round, JSON de résultats | la documentation de référence |
| **`journal/`** | le **récit daté** : ce qui a été fait, quand, et ce qu'on en a appris | les chiffres seuls (ils vont dans `reports/`) |
| **`data/`** | les corpus et leur généalogie (`data/udhr/`, `data/corpus_*.txt`, `data/eurlex/`) | du code |

Dans `docs/`, les quatre familles sont **séparées** : `methode/` (comment on travaille), `pilotage/` (où l'on en
est), `theorie/` (ce qui reste vrai), `implantation/` (comment c'est construit). Une page de `docs/`
… [26437 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,200p' tools/revue_documentation.py | head -120 && echo \"---\" && grep -n \"reports/README\\|budget\\|mots\" tools/revue_documentation.py | head -40", "description": "Inspecter la revue de documentation"}`

  ```
#!/usr/bin/env python3
"""revue_documentation.py — LA REVUE DE FIN DE SOUS-CHANTIER (AGENTS.md §4).

Ce qu'elle vérifie, et qu'il faut corriger AVANT le commit de clôture :
  1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
  2. structure  : les sept chantiers de en-cours.md ont leur entrée, leur état et leur fiche ;
  3. annotation : les liens relatifs des docs/ et reports/ résolvent, et leur libellé ne
     ment pas sur la cible ; les sources externes sont citées ;
  4. fraîcheur  : en-cours.md date du dernier commit, ET aucun fait n'a été commité après
     le dernier état (comparaison de commits, pas de dates : voir verifie_etat_a_jour.py) ;
  5. cohérence  : la synthèse (index.md) liste les huit chapitres, le chapitre 7 et B10–B12 ;
     les compteurs de la page d'état sont ceux du disque (portes, chapitres, fiches, docs) ;
  6. vocabulaire : « jeton » ne désigne **jamais** la représentation sémantique neutre (RSN) ;
  7. navigation : aucun document vivant n'est orphelin, et aucun chemin en code inline
     ne pointe vers un fichier absent (hors gabarits `AAAA`, `<...>`, `*`).

Sortie : un rapport lisible, code 0 si tout passe, 1 sinon (u
… [3402 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des plans de sessions actives pour situer la demande

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md && echo \"=== FPGA plan ===\" && cat journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/plan.md && echo \"=== derniers fichiers modifies ===\" && ls -lt docs/pilota … [95 caractères tronqués]`

  ```
# Plan de session — 40e0ebff-e131-4bc9-8561-8c483e28d8b8

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8`
- **Rôle** : pilotage local (GPU/CPU, sous-agents), intégration, simplification documentaire et suites immédiates
- **Périmètre** : docs/pilotage (en-cours, capacites, manques, roadmap et pages A/B/N/R), docs/README, docs/theorie, docs/archive, tools P0/P1, reports des suites ; A5.4 suivi via session `a1801d4d` (ne pas piloter le matériel en parallèle)
- **Fichiers réservés** : `docs/pilotage/`, `docs/archive/`, `docs/theorie/carte.md`, `docs/theorie/blocs-fonctionnels.md`, `docs/implantation/plan-blocs-fpga.md`, `docs/README.md`, `tools/bloc_fonctionnel.py`, `tools/bloc_fonctionnel_ab.py`, `tools/ring_p1_sim.py`, `tools/a62_politique_quantifiee.py`, `tools/r31_diagnostic.py`, `journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/`
- **Heartbeat** : 2026-12-19 15:37 EST
- **Prochaine action** : intégrer P0 (DRVM/A-B MLP), P1 (ring/DRVF/liste-h), A6.2 (politique quantifiée), R31 (diagnostic), N2 3mo seed2 et N1 20× ; mettre à
… [2969 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '150,330p' tools/revue_documentation.py", "description": "Lire les contrôles de navigation et compteurs"}`

  ```
ids = sorted(set(re.findall(r"\*\*(C[1-7])\*\*", t)))
    if len(ids) < 7:
        alertes.append(f"structure : {len(ids)} chantiers sur 7 dans en-cours.md ({ids})")

    # 4. fraîcheur : la date de la page, ET aucun fait commité après le dernier état.
    #    La date seule ne suffit pas : deux commits du même jour passaient (A8.0, 29/10).
    m = re.search(r"Mis à jour : (\d{4}-\d\d-\d\d)", t)
    if not m:
        alertes.append("fraîcheur : en-cours.md n'a pas de date « Mis à jour : AAAA-MM-JJ »")
    else:
        page, dernier = m.group(1), date_dernier_commit()
        if dernier and page != dernier:
            alertes.append(
                f"fraîcheur : en-cours.md dit {page}, le dernier commit date du {dernier}"
            )
    retard = retards(RACINE)
    if retard and not etat_modifie(RACINE):
        etat, _fait, lignes = retard
        if etat == "absent":
            alertes.append("fraîcheur : en-cours.md n'a jamais été commité")
        else:
            alertes.append(
                f"fraîcheur : {len(lignes)} fait(s) commité(s) après le dernier état "
                f"({etat[1]}) — mettre en-cours.md à jour"
            )

    # 1. classement : aucune donn
… [6986 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'état de la revue de documentation avant d'écrire

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | head -60; echo \"exit=$?\"", "description": "Lancer la revue de documentation"}`

  ```
revue de documentation · 1210 fiche(s) · 1687 JSON · 165 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1206 fichiers, le disque en a 1210
     · compteurs : en-cours.md dit 1683 JSON, le disque en a 1687
exit=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, re\nt=pathlib.Path('docs/pilotage/en-cours.md').read_text()\nprint('fiches disque', len(list(pathlib.Path('reports').glob('*.md'))))\nprint('json disque', len(list(pathlib.Path('reports').glob('*.jso … [133 caractères tronqués]`

  ```
fiches disque 1210
json disque 1687
docs md 557
  ```

### 🤖 Assistant

⏵ Vérification du budget de reports/README.md et des règles de fiche

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -w reports/README.md && python3 tools/taille_documents.py 2>&1 | grep -iE \"README|reports/README|budget\" | head -20 && sed -n '1,120p' docs/methode/contexte.md | head -100", "description": "Vérifier budget de reports/README et r … [17 caractères tronqués]`

  ```
2794 reports/README.md
  budget de contexte · documents chargeables
    mots lignes  cat budget  document
    3498    334   T1   3500  README.md
    2794    163   T1   2800  reports/README.md
  T0 max : 2923 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
# Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas

> **Principe.** Le contexte est un **budget**, pas un espace gratuit : charger le **minimum** qui permet la
> tâche, jamais « pour être complet » — un document inutile à la décision est du bruit, et le bruit coûte plus
> cher que le manque.
>
> **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche ; tout le reste **à la
> demande**, par section, jamais en entier.

## Les trois niveaux

| niveau | ce qu'on charge | budget | exemples |
|---|---|---:|---|
| **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
| **T1 — à la demande** | un concept, u
… [5134 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche d'un forward natif pour mesurer la quantification sur activations réelles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools | grep -iE \"natif|moteur|forward|train|n2|n0|drvm|eval\" | head -50 && echo \"---\" && grep -rln \"base-propre.drvm\\|blocks.0.ffn.up\" tools/*.py 2>/dev/null | head -20 && echo \"---\" && ls work/n2h | head -40", "descript … [67 caractères tronqués]`

  ```
a62_int4_robustesse_en2.py
bpb_natif.py
c8_entrainer_tete.py
corpus_natif.py
cycle_entraine.py
distiller_natif.py
drvm_infere.py
drvm_listes.py
drvm.py
drvm_trace.py
ecart_natif_nipada.py
entrainer_moteur.py
entrainer_native.py
entrainer_native_tokens.py
entrainer_section.py
eval_n2_budget.py
eval_n2_propre.py
eval_n2.py
evaluer_consignes.py
evaluer_sft.py
extraire_evals_langues.py
generer_natif.py
gguf_drvm.py
modele_natif_3niveaux.py
moteur_pensee.py
n2_large_diagnostic.py
n2_plongement_probe.py
n2_plongement.py
nuit-natif-listes.sh
plan_entrainement_bilingue.py
plan_entrainement.py
porte-drvm-listes.sh
porte_moteur.py
porte_n2.py
porte-n2.sh
porte-n3-moteurs.sh
porte-natif-multisurface.sh
porte-occupation-moteur.sh
porte-reparti-moteur.sh
raisonnement_entrainement.py
retrieval_epoque.py
retrieval_familles.py
retrieval_parallele.py
retrieval_udhr.py
serveur_natif.py
sft_natif.py
speculatif_moteur.py
xnli_entrainement.py
xnli_train_complet.py
---
tools/a62_flux_int6_graine.py
tools/a62_flux_int6.py
tools/a62_flux_quant.py
tools/a62_int4_robustesse_en2.py
tools/a62_int4_robustesse.py
tools/a62_latence.py
tools/a62_routage_appris.py
tools/bloc_fonctionnel_ab.py
---
agrege.py
A-propr
… [579 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"def forward\\|def avancer\\|class .*Modele\\|def generer\" tools/*.py 2>/dev/null | grep -iE \"natif|moteur|n2|modele|forward\" | head -40 && echo \"---\" && ls drave-core/src && grep -rn \"drvm\\|DRVM\" drave-core/src | h … [75 caractères tronqués]`

  ```
tools/a62_routage_appris.py:184:class ModeleDRVM:
tools/a62_routage_appris.py:287:    def forward(self, ids: list[int],
tools/adaptateur_langue.py:52:        def forward(self, x):
tools/banc_generation.py:128:def generer(modele, prompt: str, n: int, top_k: int, temperature: float) -> tuple[str, int]:
tools/chef_v14_mlp.py:40:def forward(p, X):
tools/chef_v14_mlp_torch.py:71:            def forward(self, x):
tools/chef_v14_mots.py:69:        def forward(self, x, pair_index, n):
tools/chef_v14_serialiser.py:591:            def forward(self, x):
tools/coalescence_join.py:130:    def forward(self, mode="exact"):
tools/composition_latente.py:34:    def forward(self, x):
tools/couche_distante.py:542:    def forward(
tools/couche_distante.py:677:        def forward(
tools/cycle_entraine.py:61:    def forward(self, x):
tools/distiller_section.py:49:    def forward(self, ids, etat=None):
tools/entrainer_moteur.py:170:    def forward(self, theta):
tools/entrainer_moteur.py:204:    def forward(self, theta):
tools/entrainer_section.py:38:    def forward(self, ids, etat=None):
tools/essai_blocs.py:73:    def forward(self, x, rap=None, nom=""):
tools/essai_blocs.py:97:    def forward(self, x, ra
… [3753 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du forward natif Python pour capturer des activations réelles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/drvm_infere.py && echo \"=== a62 modele ===\" && sed -n '180,340p' tools/a62_routage_appris.py", "description": "Lire drvm_infere et le forward de a62_routage_appris"}`

  ```
#!/usr/bin/env python3
"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.

POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.

LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
texte généré (et les ids). `--parite` compare à torch (si torch est là).

Usage :
  python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
      --prompt "La France est un pays" --n 16
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.drvm import DRVMError, IMPLS_MOTEUR_NUMPY, read_drvm  # noqa: E402

F32 = np.float32


def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.
… [11969 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"fn forward\\|pub fn\\|ffn\" drave-core/src/native.rs | head -60 && echo \"---\" && ls tools/*.py | xargs grep -ln \"function.*ffn\\|ffn.up\\|blocks.0\" 2>/dev/null | head -20", "description": "Chercher le forward natif Rust … [21 caractères tronqués]`

  ```
21:    pub fn depuis(s: &str) -> Option<Profil> {
30:    pub fn nom(self) -> &'static str {
82:    appels_ffn: AtomicUsize,
88:    pub fn open(d: &Drvm) -> Result<Self, ErreurDrvm> {
152:        Ok(Native { cfg, poids, impls, routes, appels_ffn: AtomicUsize::new(0),
231:    fn ffn(&self, x: &[f32], b: usize, p: Profil) -> Vec<f32> {
233:        self.appels_ffn.fetch_add(1, Ordering::Relaxed);
234:        let rout = self.matvec(p, &format!("blocks.{b}.ffn.router.weight"),
235:                              &format!("blocks.{b}.ffn.router.bias"), x, c.n_experts);
243:        let g = self.matvec(p, &format!("blocks.{b}.ffn.gate.weight"),
244:                            &format!("blocks.{b}.ffn.gate.bias"), x, c.n_experts * c.expert_hidden);
245:        let u = self.matvec(p, &format!("blocks.{b}.ffn.up.weight"),
246:                            &format!("blocks.{b}.ffn.up.bias"), x, c.n_experts * c.expert_hidden);
277:        self.matvec(p, &format!("blocks.{b}.ffn.down.weight"),
278:                    &format!("blocks.{b}.ffn.down.bias"), &h, c.d)
281:    pub fn forward(&self, ids: &[u32]) -> Vec<f32> {
335:                let f = self.ffn(&z2, b, p);
379:    pub fn pas(&self, id: u32
… [1604 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des activations réelles (couche LN2) et de la disponibilité de torch

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\ntry:\n    import torch\n    print('torch', torch.__version__)\nexcept Exception as e:\n    print('torch absent:', e)\nPY\necho \"---\" && sed -n '120,320p' tools/drvm_infere.py", "description": "Vérifier torch et li … [30 caractères tronqués]`

  ```
torch 2.16.0+cu132
---
    h = h.reshape(h.shape[0], ne, eh)
    k = max(1, int(eh * cfg["kwta"]))
    seuil = -np.partition(-h, k - 1, axis=-1)[..., k - 1:k]
    h = np.where(h >= seuil, h, 0.0)
    masque = np.zeros((h.shape[0], ne), dtype=bool)
    np.put_along_axis(masque, idx, True, axis=-1)
    h = h * masque[:, :, None]
    return _linear(h.reshape(h.shape[0], ne * eh), t[prefix + ".down.weight"],
                   t[prefix + ".down.bias"], impl)


def _bloc(x: np.ndarray, t: dict, cfg: dict, i: int,
          impl: str = "defaut") -> np.ndarray:
    p = f"blocks.{i}"
    h = _ln(x, t[p + ".ln1.weight"], t[p + ".ln1.bias"])
    qkv = _linear(h, t[p + ".qkv.weight"], t[p + ".qkv.bias"], impl)
    q, k, v = np.split(qkv, 3, axis=-1)
    n, d = x.shape
    nh = cfg["n_heads"]
    dh = d // nh
    q = q.reshape(n, nh, dh)
    k = k.reshape(n, nh, dh)
    v = v.reshape(n, nh, dh)
    scores = np.einsum("ihd,jhd->hij", q, k) / np.sqrt(F32(dh))
    # causal + fenêtre : celle du modèle, ou la fenêtre courte du profil `court`.
    fen = max(1, cfg["window"] // 4) if impl == "court" else cfg["window"]
    pos = np.arange(n)
    masque = (pos[:, None] >= pos[None, :]) & ((pos[:, None]
… [8599 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction d'activations réelles (LN2 du bloc b0) pour tester la quantification

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && PYTHONPATH=. python3 - <<'PY'\nimport numpy as np, pathlib\nfrom tools import drvm_infere as DI\n\nt, cfg, impls = DI.charger('work/n2h/base-propre.drvm')\nprint('cfg', {k:cfg[k] for k in ('d_model','n_blocks','n_experts','expert_hid … [1706 caractères tronqués]`

  ```
cfg {'d_model': 224, 'n_blocks': 6, 'n_experts': 8, 'expert_hidden': 288, 'n_heads': 4, 'window': 256}
x_ffn (256, 224) mean -0.0045803627 std 0.6304789 maxabs 2.820513
per-token std min/med/max [0.57035857 0.62715    0.67648458]
gauss mean/std/max 0.001009237047758753 1.0017252611864136 4.947001894473095
  ```

### 🤖 Assistant

⏵ Préparation de l'outil reproductible avec activations réelles et estimations de ressources

- **bash** `{"command": "date -I && cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -lh data/wiki_mix/propre/val.txt 2>/dev/null; sha256sum data/wiki_mix/propre/val.txt 2>/dev/null | cut -c1-64", "description": "Vérifier la date système et le corpus de validation"}`

  ```
2026-12-19
-rw-r--r--. 1 stephane stephane 9,9M  2 nov 12:25 data/wiki_mix/propre/val.txt
fbddef918166f1d659b6647a8d45aa8e88528ee7808d388990a88bce52b22ef5
  ```

### 🤖 Assistant

⏵ Écriture de l'outil reproductible de mesure et d'estimation FPGA

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_poids_fixe_fpga.py", "content": "#!/usr/bin/env python3\n\"\"\"modele_poids_fixe_fpga.py — faisabilité d'un MLP multicouche à poids fixes sur FPGA.\n\nMesure sur CPU la quantification d'un MLP réel (le FFN `up/down` du bloc  … [25338 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_poids_fixe_fpga.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution de l'outil complet sur entrées gaussiennes et activations réelles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/modele_poids_fixe_fpga.py')\nt = p.read_text()\nt = t.replace(\"\"\"    test = X[2 * fen:].reshape(-1, fen, d) if False else X[2 * fen:4 * fen]\n    test = test[:: max(1, te … [293 caractères tronqués]`

  ```
DRVM work/n2h/base-propre.drvm · MLP [224, 2304, 224] · 1032192 poids · 1032192 MAC/inférence
-- gaussien --
  int8_par_tenseur                   rel_l2 méd 0.006336 max 0.007583 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004588 max 0.005367 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08367 max 0.09943 cos 0.99662
  ternaire_twn                       rel_l2 méd 0.832 max 0.8418 cos 0.95869
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.009285 max 0.0189 cos 0.99996
  chemin_entier_int8_par_ligne       rel_l2 méd 0.008181 max 0.01873 cos 0.99997
  chemin_entier_int4_par_ligne       rel_l2 méd 0.1496 max 0.1851 cos 0.98948
-- reel --
  int8_par_tenseur                   rel_l2 méd 0.006304 max 0.007186 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004571 max 0.005369 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08077 max 0.103 cos 0.99679
  ternaire_twn                       rel_l2 méd 0.8348 max 0.845 cos 0.95333
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.01326 max 0.02078 cos 0.99991
  chemin_entier_int8_par_ligne       rel_l2 méd 0.01256 max 0.01731 cos 0.99992
  chemin_entier_int4_par_ligne       rel_
… [489 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de la latence selon l'utilisation DSP et de deux libellés

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/modele_poids_fixe_fpga.py')\nt = p.read_text()\nt = t.replace('us = n_mac / (gm * 1e9) * 1e6', 'us = n_mac / (u * gm * 1e9) * 1e6')\nt = t.replace('\"lignes_extraltes\": int … [955 caractères tronqués]`

  ```
DRVM work/n2h/base-propre.drvm · MLP [224, 2304, 224] · 1032192 poids · 1032192 MAC/inférence
-- gaussien --
  int8_par_tenseur                   rel_l2 méd 0.006336 max 0.007583 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004588 max 0.005367 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08367 max 0.09943 cos 0.99662
  ternaire_twn                       rel_l2 méd 0.832 max 0.8418 cos 0.95869
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.009285 max 0.0189 cos 0.99996
  chemin_entier_int8_par_ligne       rel_l2 méd 0.008181 max 0.01873 cos 0.99997
  chemin_entier_int4_par_ligne       rel_l2 méd 0.1496 max 0.1851 cos 0.98948
-- reel --
  int8_par_tenseur                   rel_l2 méd 0.006304 max 0.007186 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004571 max 0.005369 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08077 max 0.103 cos 0.99679
  ternaire_twn                       rel_l2 méd 0.8348 max 0.845 cos 0.95333
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.01326 max 0.02078 cos 0.99991
  chemin_entier_int8_par_ligne       rel_l2 méd 0.01256 max 0.01731 cos 0.99992
  chemin_entier_int4_par_ligne       rel_
… [6178 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du chemin entier int4 (poids int4, activations int8) et relance

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path('tools/modele_poids_fixe_fpga.py')\nt = p.read_text()\nold = '''    def chemin_entier(bits: int, per_row: bool) -> dict[str, Any]:\n        qmax = 2 ** (bits - 1) - 1\n        if p … [4809 caractères tronqués]`

  ```
DRVM work/n2h/base-propre.drvm · MLP [224, 2304, 224] · 1032192 poids · 1032192 MAC/inférence
-- gaussien --
  int8_par_tenseur                   rel_l2 méd 0.006336 max 0.007583 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004588 max 0.005367 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08367 max 0.09943 cos 0.99662
  ternaire_twn                       rel_l2 méd 0.832 max 0.8418 cos 0.95869
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.009285 max 0.0189 cos 0.99996
  chemin_entier_int8_par_ligne       rel_l2 méd 0.008181 max 0.01873 cos 0.99997
  chemin_entier_int4_par_ligne       rel_l2 méd 0.08426 max 0.09902 cos 0.99659
-- reel --
  int8_par_tenseur                   rel_l2 méd 0.006304 max 0.007186 cos 0.99998
  int8_par_ligne                     rel_l2 méd 0.004571 max 0.005369 cos 0.99999
  int4_par_ligne                     rel_l2 méd 0.08077 max 0.103 cos 0.99679
  ternaire_twn                       rel_l2 méd 0.8348 max 0.845 cos 0.95333
  chemin_entier_int8_par_tenseur     rel_l2 méd 0.01326 max 0.02078 cos 0.99991
  chemin_entier_int8_par_ligne       rel_l2 méd 0.01256 max 0.01731 cos 0.99992
  chemin_entier_int4_par_ligne       re
… [1872 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chiffres réservoir/poids gelés pour la note

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -B25 -A20 \"−0,041 de fidélité\" reports/archive/rapport-toutes-langues.md | head -80 && echo \"--- fin ---\" && grep -n -B5 -A10 \"§72.5\\|réservoir aléatoire gelé\" reports/archive/rapport-toutes-langues.md | head -80", "de … [58 caractères tronqués]`

  ```
--- fin ---
1543-neurones, avec la même entrée linéaire. Deux questions précises :
1544-
1545-1. **Où est le coude ?** Si +0,037 à 200 devient +0,06 à 800, l'architecture est la
1546-   bonne et le problème est un budget de neurones. Si l'apport plafonne vers 200,
1547-   c'est la **forme** de la récurrence qu'il faut revoir.
1548:2. **Le réservoir aléatoire gelé est-il le bon ?** Les poids `P` et `B` sont tirés
1549-   au hasard et ne changent jamais — seul le readout est ajusté. C'est ce qui rend
1550-   le pont si peu coûteux, et c'est peut-être ce qui le limite.
1551-
1552-
1553----
1554-
1555-## 35. Où va le temps — profil mesuré, et un remède gratuit
1556-
1557-Question posée : le professeur ne devrait tourner qu'**une fois**, et l'apprentissage
1558-par croissance devrait être quasi instantané sur cette machine. Où va le temps ?
--
4143-
4144-La mission demande d'**émuler les premières couches** d'un gros modèle par un **modèle
4145-récurrent n-couches**. Les §58-§71 établissent que :
4146-
4147-1. la transformation qui **crée** la séparation contenu/langue entre la couche 0 et la
4148:   couche 8 **n'est pas reproduite** par un réservoir aléatoire gelé (§70) ;
4149-2. aucun
… [2776 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n -B10 -A10 \"0,041\" reports/archive/rapport-toutes-langues.md | head -60", "description": "Retrouver le chiffre exact du réservoir"}`

  ```
2478-| 1,0 | 0,6689 | **0,6242** | **0,9677** | **0,8600** |
2479-
2480-**La prédiction est confirmée** : l'invariance monte, la fidélité baisse, et la
2481-courbe est régulière sur trois ordres de grandeur de μ.
2482-
2483-### 48.4 Le taux d'échange, et il est favorable
2484-
2485-| de μ=0 à | gain d'invariance | gain de pire paire | coût de fidélité TEST |
2486-|---|---:|---:|---:|
2487-| μ=0,03 | +0,0169 | +0,0689 | **−0,0022** |
2488:| **μ=0,1** | **+0,0417** | **+0,1761** | **−0,0082** |
2489-| μ=0,3 | +0,0707 | +0,3080 | −0,0217 |
2490-| μ=1,0 | +0,0937 | +0,4137 | −0,0404 |
2491-
2492-**À μ = 0,1, on achète +0,042 d'invariance et +0,176 de pire paire pour 0,008 de
2493-fidélité.** Le rapport est de **5 pour 1**, et sur la pire paire de **21 pour 1**.
2494-
2495-C'est le premier levier de toute la session qui améliore **l'axe que la mission
2496-cherche** sans coûter cher, et il ne demande ni neurone, ni couche, ni apprentissage
2497-supplémentaire — seulement un terme de plus dans une équation qu'on résolvait déjà.
2498-
--
2581-
2582-### 50.1 Les deux tailles, côte à côte
2583-
2584-| | 40 neurones | 179 neurones |
2585-|---|---:|---:|
2586-| **μ = 0** : fid TEST | 0,6646 |
… [1551 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '4025,4070p' reports/archive/rapport-toutes-langues.md", "description": "Lire le tableau du §70 sur le réservoir"}`

  ```
323,3). La dynamique aléatoire ne démêle pas : elle **ajoute** de la langue et
**retire** du contenu.

**3. Le réservoir COÛTE aussi en fidélité.** L'entrée seule atteint **0,5161**, le
réservoir seul **0,4751** — soit **−0,041**. C'est une troisième confirmation
indépendante du §29 (« une lecture sans aucun neurone bat le réservoir »), cette fois
avec l'explication structurelle.

**Et C (entrée + états) est le meilleur en fidélité (0,5309) mais a un rapport de 1,598,
inférieur à l'entrée seule (1,698).** Ajouter le réservoir achète donc de la fidélité en
vendant de la structure contenu/langue.

### 70.4 Le constat qui commande tout le reste

**Le professeur a un rapport de 10,912 à sa couche 8. Sa propre couche 0, lue le mieux
possible, en a 1,698.** Autrement dit :

> **La séparation contenu/langue que le professeur atteint à la couche 8 n'existe PAS
> dans sa couche 0. Elle est CRÉÉE par la transformation couche 0 → couche 8.**

Et cette transformation, le pont ne la reproduit pas. Un réservoir à poids aléatoires
gelés, aussi large soit-il, **n'est pas** cette transformation : mesuré, il fait passer
le rapport de 1,698 à 1,354 — il l'**abaisse**.

### 70.5 Ce que cela dit de l'a
… [1181 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche d'évaluation et des chiffres mesurés

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-poids-fixe-fpga.md", "content": "# Modèle neuronal à poids fixe multicouche sur FPGA — faisabilité, budget et conditions\n\n> **Verdict.** **Oui pour un MLP à poids fixés** (entraînés hors ligne, gelés à l'inférenc … [18656 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-poids-fixe-fpga.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation de la fiche (liens, tableaux, compilation de l'outil)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/modele_poids_fixe_fpga.py && echo \"py ok\" && python3 tools/revue_documentation.py 2>&1 | head -30; echo \"--- porte-tableaux ---\"; bash tools/porte-tableaux.sh 2>&1 | tail -30; echo \"--- exists ---\";  … [186 caractères tronqués]`

  ```
py ok
  revue de documentation · 1211 fiche(s) · 1688 JSON · 165 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1206 fichiers, le disque en a 1211
     · compteurs : en-cours.md dit 1683 JSON, le disque en a 1688
--- porte-tableaux ---
  ✅ 2520 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6967 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 94 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-19)
--- exists ---
-rw-r--r--. 1 stephane stephane 3824 10 oct 10:20 reports/toutes-langues/076-76-la-reserve-du-75-4-est-mesuree-et-elle-t.md
 M tools/tests/test_bloc_fonctionnel.py
?? reports/a6.2-politique-quantifiee.json
?? reports/bloc-fonctionnel-drvm.json
?? reports/poids-fixe-fpga.json
?? reports/r31-diagnostic-sft.json
?? reports/rapport-a6.2-politique-quantifiee.md
?? reports/rapport-bloc-fonctionnel-drvm.md
?? reports/rapport-modele-poids-fixe-fpga.md
?? reports/rapport-r31-diagnostic-sft.md
?? reports/rapport-ring-p1-sim.md
?? reports/ring-p1-sim.json
?? tools/a62_politique_quantifiee.py
?? tools
… [275 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'index des rapports et des portes liées avant commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"INDEX.md\\|index_reports\" tools/*.py tools/porte-*.sh 2>/dev/null | head -30 && echo \"--- index_reports ---\" && sed -n '1,120p' tools/index_reports.py", "description": "Vérifier l'outil d'index des rapports et son usage … [2 caractères tronqués]`

  ```
tools/index_reports.py:2:"""index_reports.py — génère reports/INDEX.md à partir des en-têtes de fiches.
tools/index_reports.py:5:avec son titre (premier `# `). Les fichiers d'infrastructure (`README.md`, `INDEX.md`
tools/index_reports.py:10:    python3 tools/index_reports.py              # réécrit reports/INDEX.md
tools/index_reports.py:11:    python3 tools/index_reports.py --verifier   # ne réécrit rien, sort 1 si périmé
tools/index_reports.py:12:    python3 tools/index_reports.py --aide       # affiche l'aide (ne touche à rien)
tools/index_reports.py:32:        if p.name not in ("README.md", "INDEX.md") and not p.name.startswith("historique-")
tools/index_reports.py:41:        f"> **Généré** par `tools/index_reports.py` — **{len(fs)} fiches**. Les fichiers",
tools/index_reports.py:42:        "> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;",
tools/index_reports.py:53:    ap = argparse.ArgumentParser(description="Génère reports/INDEX.md (déterministe).")
tools/index_reports.py:61:    sortie = RACINE / "reports/INDEX.md"
tools/index_reports.py:67:    print(f"  {len(fiches())} fiches → reports/INDEX.md")
tools/surveille_sessions.py:33:          
… [2790 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit explicite de la fiche, du JSON et de l'outil de mesure

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --cached --name-only | head -20 && git add reports/rapport-modele-poids-fixe-fpga.md reports/poids-fixe-fpga.json tools/modele_poids_fixe_fpga.py && git status --short | grep -E \"poids-fixe|modele_poids\" && git commit -m \ … [978 caractères tronqués]`

  ```
A  reports/poids-fixe-fpga.json
A  reports/rapport-modele-poids-fixe-fpga.md
A  tools/modele_poids_fixe_fpga.py
[stderr]
  ❌ commit refusé : 2 fait(s) stagé(s) sans docs/pilotage/en-cours.md
     · reports/poids-fixe-fpga.json
     · reports/rapport-modele-poids-fixe-fpga.md
     → mettre l'état à jour, puis `git add docs/pilotage/en-cours.md`
  ⛔ commit refusé : un fait sans ligne d'état.
     mets docs/pilotage/en-cours.md à jour, puis :
     git add docs/pilotage/en-cours.md
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Commit refusé par le hook : mise à jour minimale de l'état exigée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat .git/hooks/pre-commit 2>/dev/null | head -200 && echo \"---\" && ls .git/hooks | head -20", "description": "Lire le hook pre-commit pour connaître l'exigence exacte"}`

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
… [541 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du vérificateur d'état pour satisfaire le hook sans casser le pilotage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,240p' tools/verifie_etat_a_jour.py", "description": "Lire verifie_etat_a_jour.py"}`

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
… [7182 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout de la ligne d'état et mise à jour des compteurs (hook pre-commit)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "old_string": "- **Maintenant** : contrat [`bloc fonctionnel`](../theorie/blocs-fonctionnels.md) ; plan FPGA [`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md) ; A5.4 horloge corrigée, 3 liens DAC, NIC … [809 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md", "old_string": "| fichiers / JSON de résultats | **1206** / **1683** | `reports/*.md` / `reports/*.json` |", "new_string": "| fichiers / JSON de résultats | **1211** / **1688** | `reports/*.md` / `reports/*.jso … [6 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification finale des portes documentaires avant le commit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py; echo \"revue=$?\"; python3 tools/verifie_en_cours.py; echo \"en_cours=$?\"; python3 tools/taille_documents.py >/tmp/taille.log 2>&1; echo \"taille=$?\"; tail -5 /tmp/taille.log; bash tools/porte- … [165 caractères tronqués]`

  ```
revue de documentation · 1211 fiche(s) · 1688 JSON · 165 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
revue=0
  en-cours · 856 mots · 7 sections · 2 session(s) · 4 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
en_cours=0
taille=0

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  ✅ 2520 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6967 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 94 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-19)
  ❌ commit refusé : 2 fait(s) stagé(s) sans docs/pilotage/en-cours.md
     · reports/poids-fixe-fpga.json
     · reports/rapport-modele-poids-fixe-fpga.md
     → me
… [68 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Commit final avec la ligne d'état (journal automatique inclus)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add reports/rapport-modele-poids-fixe-fpga.md reports/poids-fixe-fpga.json tools/modele_poids_fixe_fpga.py docs/pilotage/en-cours.md && git status --short | grep -E \"poids-fixe|modele_poids|en-cours\" && git commit -m \"POIDS FI … [960 caractères tronqués]`
