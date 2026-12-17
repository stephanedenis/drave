# Session DSH — relecture

- identifiant : `166a1428-4482-475e-9e2f-c648415348d1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:11:46
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~35 min : faire passer les budgets de contexte suivants sous leur plafond SANS perte d'information utile ni casse des liens.

CONTRAINTES ABSOLUES : ne touche jamais AGENTS.md, docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas les autres docs/code. Fichiers autorisés UNIQUEMENT : reports/README.md, docs/README.md, docs/theorie/carte.md, docs/methode/ressources.md. Ne tue aucun processus.

ÉTAT (mesuré par python3 tools/taille_documents.py) :
- reports/README.md : 4758 mots > budget 2800 (T1) — le plus gros chantier. C'est un catalogue de fiches : garder la structure/titre/tableau ou index, mais condenser fortement chaque ligne (1 ligne courte par fiche ou regroupement par famille avec liens vers reports/INDEX.md pour le détail), sans casser les liens relatifs ni perdre l'accès aux fiches phares. Objectif final ≤ 2800 mots (idéal ~2500–2700).
- docs/README.md : 1087 mots > budget 1000 (T1) — objectif ≤ 1000 (idéal ≤ 960).
- docs/theorie/carte.md : 1117 mots > budget 1100 (T1) — objectif ≤ 1100 (idéal ≤ 1060).
- docs/methode/ressources.md : 1196 mots ; il participe au T0 (AGENTS 1178 + en-cours ~1998 + ressources) qui doit passer ≤ 4000 : réduire ressources.md à ≤ 1000 mots (idéal ~900–950), en déplaçant le détail non essentiel vers des documents liés existants plutôt qu'en le supprimant, si un lien pertinent existe déjà (ne crée pas de nouveau gros doc).
Règles de rédaction : garder titres, liens valides, cohérence, français, aucune suppression d'information critique (règles, commandes, avertissements) ; pour reports/README.md, ne pas inventer de liens morts, vérifier que chaque fiche liée existe ; conserver les entrées récentes N/N1 neural (les fiches `rapport-modele-natif-3-niveaux.md`, `rapport-n1-surface.md`, `rapport-n1-neural.md`, `rapport-n1-neural-naturel.md` si présentes) et les lignes structurantes.

VALIDATION OBLIGATOIRE :
- `python3 tools/taille_documents.py` : les 4 fichiers sous budget (et T0 le plus bas possible ; indique la somme AGENTS+en-cours+ressources restante).
- `python3 tools/revue_documentation.py` : vert (si des compteurs/en-cours se plaignent de fichiers ajoutés par d'autres, ne touche pas en-cours, signale-le).
- `bash tools/porte-document.sh` et `bash tools/porte-tableaux.sh` : verts.
- `python3 tools/verifie_liens.py` ou équivalent s'il existe, sinon revue suffit.

Livrable final : mots avant/après des 4 fichiers, sorties des validations, description des regroupements/condensations, tout lien ou contenu non supprimable signalé. Ne modifie que ces 4 fichiers.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Mesure les budgets et inspecte les 4 fichiers cibles

- **bash** `{"command": "python3 tools/taille_documents.py", "description": "Measure document word counts"}`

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
    1994    159   T0   2000  docs/pil
… [620 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/carte.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/ressources.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md</path>
<type>file</type>
<content>
1: # La documentation de Drave — la carte
2: 
3: > **`docs/` dit ce qui reste vrai** : la méthode, l'état, la théorie, l'implantation. Les **chiffres** vivent dans
4: > [`reports/`](../reports/) ; le **récit daté** dans [`journal/`](../journal/). Une page de `docs/` qui se remplit de
5: > tableaux de mesures **déménage** dans `reports/`.
6: 
7: > **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), puis la
8: > [roadmap](pilotage/roadmap.md) § « Lire les identifiants ». L'**état courant** est
9: > [`pilotage/en-cours.md`](pilotage/en-cours.md). **Chargement facultatif** : un document par tâche.
10: 
11: ## Méthode — comment on travaille
12: 
13: | document | pour quoi |
14: |---|---|
15: | [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
16: | [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
17: | [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
18: | [`methode/rangement.md`](methode/rangement.md) | les quatre dossiers et la revue |
19: | [`methode
… [10794 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/carte.md</path>
<type>file</type>
<content>
1: # La carte de [Drave](../theorie/glossaire/entrees/drave.md) — l'index des sujets
2: 
3: > **Le hub des sujets.** Un lien, **un fichier**. Les autres portes : [la vision](vision.md) ·
4: > [l'état](../pilotage/en-cours.md) · [la roadmap](../pilotage/roadmap.md) · [l'inventaire](../README.md) · [les résultats](../../reports/README.md) ·
5: > [le journal](../../journal/README.md) · [l'archive](../archive/README.md).
6: 
7: ## Où l'on va, où l'on en est
8: 
9: | | |
10: |---|---|
11: | [la vision](vision.md) — le bus, les blocs, l'hybridation | |
12: | [la RSN à trois niveaux](rsn-3-niveaux.md) — le noyau, les faits, les affirmations | [le rapport](../../reports/rapport-rsn.md) |
13: | [l'interface de la RSN](rsn-interface.md) — cinq verbes, six paradigmes, la substitution | [les comparables](../../reports/rapport-rsn-comparables.md) |
14: | [la mission](../methode/mission.md) — les deux programmes, l'ordre des priorités | |
15: | [l'état](../pilotage/en-cours.md) — ce qui est en cours, les chiffres qui comptent, les questions | |
16: | [la roadmap](../pilotage/roadmap.md)
… [8711 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/ressources.md</path>
<type>file</type>
<content>
1: # Ressources et philosophie de travail
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **quand on planifie une campagne** ou
4: > qu'on se demande si on peut travailler en parallèle.
5: 
6: ## La machine (Hauru)
7: 
8: - **2 × RTX 5000 en NVLink**, 16 Go chacune : dédiées au projet (la carte AMD est dédiée à l'affichage). Turing :
9:   **fp16 natif, bf16 non natif** — le bf16 est *lent* (pas faux) ; préférer `float16` pour les gros modèles.
10: - **RAID NVMe 4 × 256 Go** (`/home/stephane/IA`) à disposition entière pour les modèles et les caches ; les textes
11:   et le dépôt sont sur `/home`.
12: - **Beaucoup de RAM, 2 CPU avec beaucoup de cœurs** — attention aux subtilités hyperthread et à l'affinité des
13:   processus.
14: - **Allocation de traitement élevée et extensible** : on peut travailler **24/7** sur plusieurs tâches en parallèle.
15: - Environnement Python du dépôt : `/home/stephane/gpu-env/bin/python` (torch + transformers installés) ; un venv
16:   local (`/home/stephane/IA/venv-drave`) sert pour les mesures récentes.
1
… [7497 caractères tronqués]
  ```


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
11: > **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par
12: > partie**, jamais en entier ; l'index exhaustif des fiches est [`INDEX.md`](INDEX.md).
13: 
14: ## Les fiches courantes
15: 
16: | fichier | ce qu'il porte |
17: |---|---|
18: | [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — l'écho de la mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8
… [37969 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/ | head -50; echo ---; wc -l reports/INDEX.md; echo ---; sed -n '1,80p' reports/INDEX.md; echo ---; cat tools/porte-document.sh; echo ---; cat tools/porte-tableaux.sh", "description": "Inspect tools and reports index"}`

  ```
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
---
1103 reports/INDEX.md
---
# Index des fiches de reports/

> **Généré** par `tools/index_reports.py` — **1095 fiches**. Les fichiers
> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
> la pa
… [18203 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/rapport-modele-natif-3-niveaux.md reports/rapport-n1-surface.md reports/rapport-n1-neural.md reports/rapport-n1-neural-naturel.md 2>&1; echo ---; ls tools/verifie_liens* tools/revue_documentation.py 2>&1; echo ---; sed -n '1,160p' tools/revue_documentation.py", "description": … [46 caractères tronqués]`

  ```
reports/rapport-modele-natif-3-niveaux.md
reports/rapport-n1-neural.md
reports/rapport-n1-neural-naturel.md
reports/rapport-n1-surface.md
---
ls: cannot access 'tools/verifie_liens*': No such file or directory
tools/revue_documentation.py
---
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
  6. vocabulaire : « jeton » ne désigne **jamais** la représentation sémantiq
… [4648 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo \"EXIT=$?\"; echo ===; bash tools/porte-document.sh >/tmp/pd.log 2>&1; echo \"PD=$?\"; tail -20 /tmp/pd.log; echo ===; bash tools/porte-tableaux.sh >/tmp/pt.log 2>&1; echo \"PT=$?\"; tail -30 /tmp/pt.log; echo ===; python3 tools/verifier_liens. … [103 caractères tronqués]`

  ```
revue de documentation · 1107 fiche(s) · 1587 JSON · 155 doc(s) · 112 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1106 fichiers, le disque en a 1107
EXIT=1
===
PD=0
=== PORTE R0.1 — LE GRAPHE DE DOCUMENT ===
=== PORTE R0.1 — LE GRAPHE DE DOCUMENT ===
  30 documents · 51 pages · 1482 régions
  types : {'blanc': 1452, 'code': 4, 'figure': 5, 'legende': 1, 'liste': 207, 'note': 120, 'paragraphe': 845, 'section': 233, 'tableau': 35, 'titre': 32}
  deux colonnes : 6 G puis 6 D, 0 retour(s)
  contrôle texte plat : échoue comme attendu
  notes hors corps : 120 région(s), 0 fuite(s)
    data/onu/pdf/A_RES_80_1-en.pdf                         85 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-es.pdf                         93 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-fr.pdf                         91 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-ru.pdf                         95 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-zh.pdf                         83 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_10-en.pdf                       155 régions  fidélité 1.000
    … et 24 autres

✅ les 50 pages sont découpées, les partitions 
… [572 caractères tronqués]
  ```

- **bash** `{"command": "git status --porcelain | head -40; echo ---; git log -3 --format='%h %ad %s' --date=short; echo ---; sed -n '160,400p' tools/revue_documentation.py", "description": "Check git status and rest of revue script"}`

  ```
M AGENTS.md
 M tools/modele_natif_3niveaux.py
 M tools/porte-n2.sh
 M tools/porte_n2.py
?? reports/integration-traductions-de.json
?? reports/palier1-critere-v4.json
?? reports/palier1-critere-v4.md
?? reports/porte-n2-repin.json
?? reports/rapport-integration-traductions-de.md
?? reports/rapport-porte-n2-repin.md
?? tools/generer_consignes_analogie.py
?? tools/integrer_traductions_de.py
?? tools/n1_neural_adapter.py
?? tools/n1_neural_decode.py
?? tools/n1_neural_naturel.py
?? tools/tests/test_consignes_analogie.py
?? tools/tests/test_integrer_traductions_de.py
?? tools/tests/test_n1_neural_adapter.py
?? tools/tests/test_n1_neural_decode.py
?? tools/tests/test_n1_neural_naturel.py
?? tools/tests/test_porte_n2.py
---
adcd28cd2 2026-12-17 Programme I — 17/12 A304/A306 : adaptateurs fichiers et OntoWave (10 objets fidèles, 42 fichiers, 9304 o, 24 tests) ; mTLS/CRL TLS≥1.2 (CA clients, VERIFY_CRL_CHECK_LEAF, CLI+env, 5 tests)
7137e611d 2026-12-17 Programme I — 17/12 A303 : comptes persistants atomiques 0600 (PBKDF2 salé, rôles/permissions, admin CLI+HTTP, --comptes-fichier/DRAVE_COMPTES, non-élévation, compat jetons) — 14 tests
b211e140e 2026-12-17 Programme I — 17/12 A302 : verrou in
… [11367 caractères tronqués]
  ```

- **bash** `{"command": "cat tools/taille_documents.py; echo ---; wc -w AGENTS.md docs/pilotage/en-cours.md docs/methode/ressources.md reports/README.md docs/README.md docs/theorie/carte.md", "description": "Read word count tool and raw counts"}`

  ```
#!/usr/bin/env python3
"""taille_documents.py — le budget de contexte et la cohésion des documents.

Ce que l'outil vérifie :
  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
  2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
     « Résumé » + « ne pas charger par défaut » ;
  3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
  4. le classement des plus gros documents, pour voir où le contexte part.

Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
est donnée à titre indicatif (≈ caractères / 4).

Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** :
elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
"""
from __future__ import annotations
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent

# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
BUDGETS: list[tuple[str, str, int
… [6975 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"plan-travail\\|§ 10\\|ressources\\|GPU\\|DeepSeek\\|gpu-guard\" docs/methode/plan-travail.md 2>/dev/null | head; echo ---; grep -rn \"§ 10\\|section 10\\|## 10\" docs/pilotage/plan-travail.md | head; echo ---; grep -n \"ressources\" docs/methode/*.md docs/pilotage/*.md | head  … [205 caractères tronqués]`

  ```
---
53:diff que la session intègre (AGENTS § 10, `continuite.md` § 2). Le fan-out massif (`workflow`) est
104:deux mesures sur le même corpus se sérialisent. La passe complète réserve `machine` (§ 10) :
116:  par socket (§ 10) : `cpu0` pour les GPU, `cpu1` pour le CPU seul.
225:- **Une ressource se réserve** : `python3 tools/ressources.py --claim ...` (§ 10) ; un GPU, un
234:## 10. La coordination des ressources — le registre et le protocole
248:### 10.1 Le modèle
262:### 10.2 La règle NUMA
277:### 10.3 Le protocole
294:### 10.4 L'allocation type
309:### 10.5 Le stockage
---
docs/methode/illustrations.md:62:d'un `viewBox` et d'un titre, l'absence de ressources externes, les liens d'image relatifs et
docs/methode/organisation-du-depot.md:37:| **`docs/methode/`** | **comment on travaille** : mission, résultats, rangement, portes, contexte, miroir, Panini, ressources, illustrations, organisation | `mission.md`, `resultats.md`, `portes.md` |
docs/methode/relations-humaines.md:105:> soutenable 24/7 sans soucis. Tu as accès à toutes les ressources matérielles de
docs/methode/relations-humaines.md:107:> et un FPGA en USB. D'autres ressources peuvent être ajoutées. C'est un très grand
docs
… [4286 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib,re\nfor p in sorted(pathlib.Path('docs/methode').glob('*.md')):\n    n=len(re.findall(r'\\S+',p.read_text()))\n    print(f\"{n:5d} {p}\")\nPY", "description": "Count words of all methode docs"}`

  ```
886 docs/methode/chantier-autonome.md
 1010 docs/methode/contexte.md
 1158 docs/methode/continuite.md
  330 docs/methode/echantillonnage-vdc.md
  668 docs/methode/illustrations.md
  412 docs/methode/miroir.md
  744 docs/methode/mission.md
 1234 docs/methode/modularisation.md
 1600 docs/methode/organisation-du-depot.md
  292 docs/methode/panini-nipada.md
  638 docs/methode/portes.md
  760 docs/methode/rangement.md
 1260 docs/methode/relations-humaines.md
 1196 docs/methode/ressources.md
  524 docs/methode/resultats.md
  ```

- **bash** `{"command": "grep -n \"ressources\\|Tailles\\|budget\" docs/pilotage/en-cours.md | head -20; echo ---; sed -n '1,80p' docs/methode/contexte.md; echo ---; sed -n '1,160p' docs/methode/continuite.md", "description": "Inspect context/method docs for content routing"}`

  ```
---
# Le [contexte](../theorie/glossaire/entrees/contexte.md) de l'IA — ce qu'on [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md), et ce qu'on ne charge pas

> **Principe.** Le contexte est un **budget**, pas un espace gratuit. On charge le **minimum** qui
> permet de faire la tâche, et **jamais** « pour être complet ». Un document qui n'est pas nécessaire
> à la décision du moment est du bruit — et le bruit coûte plus cher que le manque.
>
> **Règle d'or.** `AGENTS.md` + `docs/pilotage/en-cours.md` + **un** document de tâche. Tout le reste est
> **à la demande**, par section, jamais en entier.

## Les trois niveaux

| niveau | ce qu'on charge | budget | exemples |
|---|---|---:|---|
| **T0 — toujours** | les règles, l'[état](../theorie/glossaire/entrees/etat.md), **un** document de tâche | **≤ 4 000 mots** | `AGENTS.md` · `docs/pilotage/en-cours.md` · `docs/methode/<tâche>.md` |
| **T1 — à la demande** | **un** concept, **une** section de roadmap, **un** verdict de fiche, **une** fiche de glossaire | **budget par document** (dans `tools/taille_documents.py`) | `docs/theorie/vision.md` · `docs/theorie/synthese/0*.md` · `reports/<fiche>.md` (verdict + section) · `doc
… [11541 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérifie la couverture des détails de ressources.md dans les docs liés

- **bash** `{"command": "sed -n '230,340p' docs/pilotage/plan-travail.md; echo ===; sed -n '1,120p' docs/pilotage/plans-tarif.md; echo ===; sed -n '1,140p' docs/implantation/llm-externe.md", "description": "Read linked docs for resource details coverage"}`

  ```
automatique ne dit pas ce qui est livré, et le hub la sort d'`en-cours` vers
`journal/sessions/`.


## 10. La coordination des ressources — le registre et le protocole

**Pourquoi.** Le pilotage réservait les **fichiers** (`sessions.py`) et surveillait les fichiers
en mouvement (`surveille_sessions.py`), mais pas la **machine** : deux sessions pouvaient lancer
deux entraînements sur le même GPU, ou saturer le même NVMe, sans le voir. Le registre
[`tools/ressources.py`](../../tools/ressources.py) rend les ressources explicites, les réserve
et met en file ce qui ne tient pas.

> **Consigne de nuit (02/11 20 h → 03/11 08 h).** Une session écrit `en-cours` à la fois ; tout
> job lourd **réserve** (`--claim`) et **libère** (`--release`) ; `--actual` à chaque checkpoint
> dénonce les usages non déclarés ; les tâches légères (portes doc, liens, compteurs, journal,
> backlog) remplissent les ressources libres ; la passe complète réserve `machine`. Chaque axe
> garde une **prochaine action** : aucun axe ne s'arrête pendant qu'un autre tourne.

### 10.1 Le modèle

| ressource | capacité | NUMA | règle |
|---|---|---:|---|
| `gpu0` | 1 job exclusif, 16 Gio | 0 | carte du haut (plafonnée 180 W
… [17092 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"hauru-gpu-guard\\|gpu-guard.allow\\|127.0.0.1:8000\\|qwen3-30b-a3b\\|bonsai-27b\\|gpt-oss-120b\\|agent-local\" docs/ README.md REPRISE.md AGENTS.md 2>/dev/null | head -40; echo ===; ls tools/agent-local/; echo ===; sed -n '1,120p' tools/agent-local/serve.sh 2>/dev/null", "des … [53 caractères tronqués]`

  ```
docs/archive/campagne-benefices.md:51:| **décodage spéculatif** | **NON** | `eagle3-gpt-oss-120b` est sur le disque, le moteur n'a aucune notion de brouillon (`grep eagle\|brouillon\|specul` = 0) |
docs/archive/note-lecteurs-paralleles.md:100:python3 tools/banc-experts.py ~/IA/modeles/qwen3-30b-a3b-Q4_K_M.gguf     # bras « populate »
docs/archive/plan-modeles-lourds.md:45:| gpt-oss-120b, Qwen3-30B-A3B, Muse-Glimmer-30B | déjà là, servent de témoins | — | 128 k–262 k | ✅ |
docs/methode/ressources.md:100:est `llama-server` sur `127.0.0.1:8000` (alias `qwen3-30b-a3b`, `bonsai-27b`, `gpt-oss-120b`),
docs/methode/ressources.md:101:lancé par [`serve.sh`](../../tools/agent-local/serve.sh). Le garde-fou
docs/methode/ressources.md:102:`hauru-gpu-guard` lit `~/.config/drave/gpu-guard.allow` (copie :
docs/methode/ressources.md:103:[`gpu-guard.allow`](../../tools/agent-local/gpu-guard.allow)) : il **laisse** ce serveur et
docs/methode/ressources.md:107:([`banc.py`](../../tools/agent-local/banc.py)) compare le local et `deepseek-flash`
docs/methode/ressources.md:108:([fiche](../../reports/rapport-agent-local-qwen3.md)) ; le profil `local` est écrit ; la **session
docs/methode/ressources.md:115:
… [4382 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"25,781\\|2\\.28\\.9\\|NCCL\\|8,8 cœurs\\|560–680\\|560-680\\|102 s pour\" docs reports journal 2>/dev/null | head -20; echo ===; grep -rn \"40 threads\\|0/20\\|frères SMT\" docs reports journal 2>/dev/null | head -20; echo ===; grep -rn \"309\\|310/310\\|82,82\\|9,23\\|9,96  … [121 caractères tronqués]`

  ```
docs/schemas/pipeline.mmd.svg
docs/methode/ressources.md
docs/implantation/numa-segregation.md
reports/rapport-gpu-tandem-nvlink.md
reports/semantique-mesures.json
reports/rapport-semantique.md
reports/r03-banc-extractif.json
reports/r03-banc-modele.json
reports/r03-banc-durci-extractif.json
reports/r03-banc-durci-modele.json
reports/r07-routeur.json
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/rapport.md
journal/sessions/22bcae27-254b-47b2-acda-87467dab060c/digest.md
journal/sessions/bbd6969f-0f70-42b2-8951-64d1f2f36d2e/session.jsonl.zstd
journal/sessions/8b6d46ab-6ad0-4648-92a8-0bec40a02526/digest.md
journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/rapport.md
journal/sessions/d31b3d9b-58e4-4d34-85fa-381b6f6a6a76/digest.md
journal/sessions/1966e052-ebc6-4f4b-b7f9-6d1c6cb4b445/digest.md
journal/sessions/1966e052-ebc6-4f4b-b7f9-6d1c6cb4b445/rapport.md
journal/sessions/482522d1-31f1-43eb-ae9c-a681336404f7/digest.md
===
docs/archive/README.md:64:| [etat-modules-2026-10-10.md](etat-modules-2026-10-10.md) | l'index des modules du 10/10/2026 (remplacé par `en-cours.md`) |
docs/archive/biologie-pour-drave.md:86:- Balance **excitation / inhibition** maintenue autour de 80/20,
… [9171 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' docs/methode/mission.md; echo ===; sed -n '1,100p' docs/methode/relations-humaines.md", "description": "Read mission and relations docs for philosophy coverage"}`

  ```
# La mission, la stratégie et l'ordre des priorités

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). Il développe **la mission** ; les règles
> opérationnelles restent dans `AGENTS.md`, les résultats dans [`reports/`](../../reports/), l'état dans
> [`en-cours.md`](../pilotage/en-cours.md), le plan dans [`roadmap.md`](../pilotage/roadmap.md).
>
> **Vocabulaire** : *couche* = **couche de neurones** ; *étage* = **niveau d'architecture** (étage 1 entrée-sortie,
> étage 2 pensée) ; *jeton* = unité du **tokeniseur**, jamais la **représentation sémantique neutre (RSN)**, faite
> d'**unités de sens**. Voir le [glossaire](../theorie/glossaire.md).

## La vision, en une page

**Drave est un bus d'événements pour l'IA.** Les activations sont des **faits** — « le neurone 2 539 de la couche 23
a valu 27,8 » — regroupés en **listes valuées poussées** vers leurs lecteurs : le coût suit l'**activité**, pas la
taille du modèle. Le modèle devient **observable**, **décomposable**, **répartissable** et **rejouable**.

Le bus traite les **blocs** de la même façon, qu'ils soient **neuronaux** (l'intuition, la langue, la perception) ou
**classiques** (une règle, un solveur, un index, u
… [8896 caractères tronqués]
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Point bloquant T0 hors périmètre : taille_documents.py calcule T0 = AGENTS (1178) + en-cours (1994) + MAX des docs/methode/*.md hors les 3 T1 spécifiques. Réduire ressources.md à ~900 fera basculer le max sur docs/methode/continuite.md … [469 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nfor f in ['docs/README.md','docs/theorie/carte.md','docs/methode/ressources.md']:\n    t=pathlib.Path(f).read_text()\n    print('==',f,len(re.findall(r'\\S+',t)))\n    parts=re.split(r'(?=^## )',t,flags=re.M)\n    for p in parts:\n        head=p.spli … [142 caractères tronqués]`

  ```
== docs/README.md 1087
    77 # La documentation de Drave — la carte
   161 ## Méthode — comment on travaille
   158 ## Pilotage — planification, état, suivi
   272 ## Théorie — ce qui reste vrai
   256 ## Implantation — comment c'est construit
    74 ## Produit — ce qui s'utilise aujourd'hui
    45 ## Transversal et archive
    44 ## La règle de rangement
== docs/theorie/carte.md 1117
    41 # La carte de [Drave](../theorie/glossaire/entrees
   169 ## Où l'on va, où l'on en est
   167 ## Les blocs
   634 ## Les chantiers
    61 ## Les preuves
    45 ## L'archive et la théorie
== docs/methode/ressources.md 1196
    31 # Ressources et philosophie de travail
   130 ## La machine (Hauru)
    88 ## La règle des ressources
   258 ## La composition mesurée (26/10)
   305 ## La répartition du 26/10 — le langage hors GPU
   177 ## La philosophie carpe diem
   168 ## Les GPU, l'agent local et les professeurs
    39 ## Ce qui reste à l'humain
  ```

### 🤖 Assistant

⏵ Condense docs/README.md et docs/theorie/carte.md

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md", "content": "# La documentation de Drave — la carte\n\n> **`docs/` dit ce qui reste vrai** (méthode, état, théorie, implantation) ; les **chiffres** sont dans\n> [`reports/`](../reports/), le **récit daté** dans [`journal … [10669 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/README.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nprint(len(re.findall(r'\\S+',pathlib.Path('docs/README.md').read_text())))\nPY", "description": "Count words in trimmed docs/README"}`

  ```
956
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/theorie/carte.md')\nt=p.read_text()\nsubs=[\n(\"> **Le hub des sujets.** Un lien, **un fichier**. Les autres portes : [la vision](vision.md) ·\\n> [l'état](../pilotage/en-cours.md) · [la roadmap](../pilotage/roadmap.md) · [l'inven … [7469 caractères tronqués]`

  ```
MISSING: - [les preuves](../pilotage/references-non-regression.md) — les rouges
mots: 1076
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\np=Path('docs/theorie/carte.md')\nt=p.read_text()\nsubs=[\n(\"- [les portes](../pilotage/references-non-regression.md) — les rouges tolérées et le verdict ; le compte du jour est\\n  dans [l'état](../pilotage/en-cours.md) ;\",\n \"- [les portes … [2227 caractères tronqués]`

  ```
MISSING: - [les schémas](synthese/schemas/vue-ensemble.svg) — la vue 
mots: 1060
1060 docs/theorie/carte.md
  ```

- **bash** `{"command": "grep -n \"31,97\\|64,39\\|31.97\\|64.39\\|NVLink\\|25,781\\|2\\.28\\.9\\|seq\\|rang\" reports/rapport-gpu-tandem-nvlink.md | head -30; echo ===; wc -l reports/rapport-gpu-tandem-nvlink.md; sed -n '1,80p' reports/rapport-gpu-tandem-nvlink.md", "description": "Check NVLink report coverage … [2 caractères tronqués]`

  ```
1:# Le tandem GPU (2 × Quadro RTX 5000, NVLink) : ce qu'il fait, ce qu'il pourrait faire
3:> Question posée le 03/10 : « fais-tu bon usage du tandem de GPU en NVLink pour
15:topologie : GPU0 NV1 GPU1         (NVLink, 1 lien)
16:nvidia-smi nvlink -s : 25,781 Go/s par lien et par sens
82:résidents, activations sur le bus. Pour ces modèles, NVLink sert à mettre en commun
97:   c'est là que NVLink compte, pas pour l'hôte.
===
121 reports/rapport-gpu-tandem-nvlink.md
# Le tandem GPU (2 × Quadro RTX 5000, NVLink) : ce qu'il fait, ce qu'il pourrait faire

> Question posée le 03/10 : « fais-tu bon usage du tandem de GPU en NVLink pour
> distribuer la charge principale ? »
>
> Réponse courte : **non — pour V4-Flash et V4.1, la charge principale (le MoE) est
> entièrement sur le CPU, et les deux GPU sont au repos.** Ce n'est pas un oubli :
> c'est la condition même du chemin GPU du moteur qui l'exclut. Ce rapport chiffre
> l'écart et ce qu'il faudrait pour le combler.

## 1. Le matériel, mesuré

```
GPU 0: Quadro RTX 5000 (16 Go)   GPU 1: Quadro RTX 5000 (16 Go)
topologie : GPU0 NV1 GPU1         (NVLink, 1 lien)
nvidia-smi nvlink -s : 25,781 Go/s par lien et par sens
NUMA : les deux GPU sur 
… [3299 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"31,97\\|64,39\\|31.97\\|64.39\" docs reports journal 2>/dev/null | head; echo ===; grep -rn \"31,97\\|64,39\\|all_gather\\|seq 256\\|lot 8\" reports/rapport-semantique.md docs 2>/dev/null | head -20", "description": "Check coverage of semantic protocol rank details"}`

  ```
docs/methode/ressources.md
reports/restitution-udhr.json
reports/restitution-udhr-flux.json
reports/traduction-eurlex-7b-fraeng.json
reports/traduction-eurlex-3b-fraeng.json
reports/traduction-eurlex-0.5b.json
reports/traduction-eurlex-1.5b.json
reports/traduction-eurlex-14b.json
reports/traduction-langues-7b.json
reports/traduction-langues-3b.json
===
reports/rapport-semantique.md:42:Entraînement **encodeur seul** : deux rangs, `all_gather` des `z` par NVLink, contrastive globale
reports/rapport-semantique.md:43:(articles distincts) + locale, adversaire 0,2, base lr 2e-4, tête lr 1e-3, seq 256, lot 8/rang,
reports/rapport-semantique.md:62:À partir de l'état du pas 250, encodeur **gelé**, décodeur **séparé** (`base_decode`, 64,39 M au total),
reports/rapport-semantique.md:126:  `all_gather` différentiable des `z` et `all_reduce` des gradients par NVLink.
reports/rapport-semantique.md:127:- **Étage A** : 31,97 M, seq 256, lot 8/rang, GPU 65–78 %, ~80 s pour 300 pas.
reports/rapport-semantique.md:128:- **Étage B** : 64,39 M (deux bases), GPU ~61 %, ~160 s pour 200 pas.
docs/archive/note-cancellation-evenementielle.md:74:  d'événements à tracer (0 événement en `--lot 8`, mesuré).
docs
… [766 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Condense docs/methode/ressources.md en conservant règles et commandes

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/ressources.md", "content": "# Ressources et philosophie de travail\n\n> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **quand on planifie une campagne** ou\n> qu'on se demande si on peut travailler  … [6759 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/ressources.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nt=pathlib.Path('docs/methode/ressources.md').read_text()\nprint('ressources:',len(re.findall(r'\\S+',t)))\nPY", "description": "Count words in ressources.md"}`

  ```
ressources: 977
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/ressources.md')\nt=p.read_text()\nsubs=[\n(\"> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **quand on planifie une campagne** ou\\n> qu'on se demande si on peut travailler en parallèl … [2859 caractères tronqués]`

  ```
ressources: 951
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/ressources.md')\nt=p.read_text()\na=\"La **vision** de l'**étage**, la **philosophie** du projet et les arbitrages qui engagent le sens de la mission ;\\nils vont dans `en-cours.md` (« Questions en attente ») et … [378 caractères tronqués]`

  ```
ressources: 946
  ```

### 🤖 Assistant

⏵ Analyse les 245 lignes du catalogue reports/README.md pour le condenser

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\nt=Path('reports/README.md').read_text()\nlines=t.splitlines()\nrows=[]\nfor i,l in enumerate(lines,1):\n    if l.startswith('| [`') or l.startswith('| `rapport') or l.startswith('| `rapport'):\n        # extract first cell\n         … [493 caractères tronqués]`

  ```
rows 245 total words rows 4484
18 39 | [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — l'écho de la mémoire : r **0,891** (
19 43 | [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — la mémoire d'un jeton : 0,725 
20 45 | [`rapport-memoire-scala.md`](rapport-memoire-scala.md) | **N5-k-scala** — la taille n'achète pas la mémoire 
21 38 | [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — les **7 dhātu** dans `z` (R² **
22 42 | [`rapport-chef-v14-3b.md`](rapport-chef-v14-3b.md) | **N6.3** — le chef `v14` à 7 dhātu : entraîné sur les é
23 23 | [`rapport-pont-dhatu-v14-fr.md`](rapport-pont-dhatu-v14-fr.md) | **N6.7 (FR)** — le pont tient **sans décomp
24 46 | [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — la **séparation des concurrents** décide : adjacen
25 11 | [`rapport-gpu-tandem.md`](rapport-gpu-tandem.md) | **N** — les 2 GPU vs CPU |
26 9 | [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) | **N4** — le 2,40 invérifiable |
27 8 | [`rapport-natif-numpy.md`](rapport-natif-numpy.md) | **N4** — l'inférence numpy |
28 8 | [`rapport-bilan-natif.md`](rapport-bilan-natif.md) |
… [2244 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '18,85p' reports/README.md", "description": "View recent section rows in reports README"}`

  ```
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — l'écho de la mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; le LoRA porte k=2 à **0,791** ; le R² publié (−2,77) était l'échelle d'une sonde, pas le signal |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — la mémoire d'un jeton : 0,725 / 0,156 / 0,075 à 0,5B (hasard 0,0625) ; tampon 0,392 ; 3B 0,977 / 0,281 ; mots réels 0,818 / 0,193 — la taille et la représentation portent le contenu |
| [`rapport-memoire-scala.md`](rapport-memoire-scala.md) | **N5-k-scala** — la taille n'achète pas la mémoire : à gain 1,0 le 3B lit k=2 à 0,317 contre 0,618 pour le 0,5B, mais à gain calibré (2,4) il lit 0,663 — l'écart était l'échelle ; l'horizon appris ne tranche pas |
| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — les **7 dhātu** dans `z` (R² **+0,239**, p 0,001, L30, FR→EN) ; la table **14 → 7** bat 500 regroupements au hasard dès L12 ; les 14 atomes restent partiels (+0,110) |
| [`rapport-chef-v14-3b.md`](rapport-chef-v14-3b.md) | **N6.3** — le chef `v14` à 7 dhātu : entraîné sur les états anglais, il prédit la signature V14
… [14709 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '86,130p' reports/README.md; echo '...'; sed -n '190,263p' reports/README.md", "description": "View remaining rows sections"}`

  ```
| [`note-panini-334.md`](note-panini-334.md) | **Panini** — la note à envoyer : H0 reproduite, β époque non, la collinéarité |
| [`rapport-panini-334.md`](rapport-panini-334.md) | **Panini** — le §334 : H0 0,909/0,906, la |
| [`rapport-exemples-rejoues.md`](rapport-exemples-rejoues.md) | **B13** — les 5 exemples de la doc |
| [`rapport-exemples-tagger.md`](rapport-exemples-tagger.md) | **D1** — les 3 exemples `--tagger` (coût affiché) et les 2 `--reel` (base honnête) |
| [`rapport-exemples-v2.md`](rapport-exemples-v2.md) | **V2/B13** — 5 exemples rejoués, rôles normalisés, **27/27** |
| [`rapport-evaluer-langue.md`](rapport-evaluer-langue.md) | **B13** — `evaluer --par-langue` : fr 0,8159 / |
| [`rapport-robustesse-semaine.md`](rapport-robustesse-semaine.md) | **B13** — les 50 textes libres après le |
| [`rapport-schema-v2-doc.md`](rapport-schema-v2-doc.md) | **B13** — le schéma v2 documenté |
| [`rapport-cloture-chantier.md`](rapport-cloture-chantier.md) | **J14.1** — la clôture : **84/81/3**, trois rouges |
| [`rapport-tableau-mesures.md`](rapport-tableau-mesures.md) | **J13.1** — la table des mesures : POS |
| [`rapport-bilan-chantier.md`](rapport-bilan-chantier.md) | **J10.1** 
… [11948 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"reports/README\" tools/*.py tools/*.sh 2>/dev/null | head -20; echo ===; grep -rn \"rapport-n1-neural\\|rapport-modele-natif-3-niveaux\" tools/*.py tools/*.sh 2>/dev/null | head -20", "description": "Check tools referencing reports README or neural fiches"}`

  ```
tools/revue_documentation.py:185:    if not (RACINE / "reports/README.md").exists():
tools/revue_documentation.py:186:        alertes.append("classement : reports/ n'a pas d'index (reports/README.md)")
tools/taille_documents.py:11:Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
tools/taille_documents.py:44:    ("T1", "reports/README.md", 2800),
===
  ```

### 🤖 Assistant

⏵ Réécrit reports/README.md en catalogue condensé et familles

- **bash** `{"command": "cat > reports/README.md <<'EOF'\n# Les rapports — données intermédiaires et références\n\n> **Ce dossier porte les résultats et les données**, jamais la documentation de référence\n> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord\n> [`docs/pilotage … [21358 caractères tronqués]`

  ```
mots reports/README: 2725
lignes: 158
  ```

- **bash** `{"command": "python3 tools/verifier_liens.py; echo VL=$?; echo ===; bash tools/porte-tableaux.sh >/tmp/pt2.log 2>&1; echo PT=$?; cat /tmp/pt2.log; echo ===; grep -n \"INDEX.md\" reports/README.md | head -20; echo ===; grep -n \"[^`]\\[INDEX\" reports/README.md | head", "description": "Check links an … [22 caractères tronqués]`

  ```
[stderr]
bash: -c: line 1: unexpected EOF while looking for matching ``'
[exit code: 2]
  ```

- **bash** `{"command": "python3 tools/taille_documents.py; echo EXIT=$?", "description": "Measure document budgets after edits"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    7852    431   T1   9000  docs/pilotage/roadmap.md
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
    2725    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2145    227   T1   2500  docs/implantation/format-rsn.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1996    159   T0   2000  docs/pil
… [443 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifier_liens.py; echo VL=$?; echo ===; bash tools/porte-tableaux.sh > /tmp/pt2.log 2>&1; echo PT=$?; cat /tmp/pt2.log; echo ===; grep -n \"INDEX.md\" reports/README.md | head -20; echo ===; grep -n '\\[`INDEX' reports/README.md | head", "description": "Run links and tabl … [15 caractères tronqués]`

  ```
✅ 6475 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
VL=0
===
PT=0
  ✅ 2391 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6475 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-17)
===
12:> jamais en entier. L'index **exhaustif** et généré des fiches est [`INDEX.md`](INDEX.md).
105:| [`INDEX.md`](INDEX.md) | index exhaustif généré : une ligne par fiche |
109:L'index **exhaustif** et généré est [`INDEX.md`](INDEX.md) : une ligne par fiche, triée par nom. Les fiches qui ne
114:  `rapport-tableau-mesures`, `rapport-bilan-chantier`, `rapport-passe-honnetete` → [`INDEX.md`](INDEX.md).
120:  [`INDEX.md`](INDEX.md).
123:  **212/212**) → [`INDEX.md`](INDEX.md).
129:  [`INDEX.md`](INDEX.md).
132:  `rapport-n2-capacite`, `rapport-n2-combine`, `rapport-n2-budget` → [`INDEX.md`](INDEX.md).
134:  synthèse [`rapport-native-plafond.md`](rapport-native-plafond.md) → [`INDEX.md`](INDEX.md).
136:  `rapport-genealogie-deux-faces`, `rapport-cic-verifica
… [1187 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py; echo REVUE=$?; echo ===; bash tools/porte-document.sh > /tmp/pd2.log 2>&1; echo PD=$?; tail -5 /tmp/pd2.log; echo ===; git diff --stat", "description": "Run revue and porte document"}`

  ```
revue de documentation · 1111 fiche(s) · 1589 JSON · 155 doc(s) · 112 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
REVUE=0
===
PD=0
    … et 24 autres

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
===
 AGENTS.md                                          |   5 +-
 docs/README.md                                     | 116 +++---
 docs/methode/ressources.md                         | 158 +++-----
 docs/theorie/carte.md                              |  52 +--
 drave-core/src/drvm.rs                             |   9 +-
 drave-core/src/rsn_blocs.rs                        |  21 +
 journal/README.md                                  |  15 +-
 .../rapport.md                                     |  23 +-
 .../rapport.md                                     |  43 +-
 .../2468e2d5-6f62-431c-996f-09b0e1e24108/digest.md |  90 +++++
 .../rapport.md                                     |  16 +-
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md | 436 +++++++++++++++++++++
 .../rapport
… [1333 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\nfor f in ['reports/README.md','docs/README.md','docs/theorie/carte.md','docs/methode/ressources.md']:\n    t=Path(f).read_text()\n    print(f, len(re.findall(r'\\S+',t)))\np=Path('reports/README.md')\nt=p.read_text()\nsubs=[\n(\"L'i … [4771 caractères tronqués]`

  ```
reports/README.md 2725
docs/README.md 956
docs/theorie/carte.md 1060
docs/methode/ressources.md 946
reports: 2701
  ```

### 👤 Utilisateur

Agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741 sent a message: 
Tu es aussi autorisé à réduire docs/methode/continuite.md (actuellement ~1158 mots) à ≤ 950 mots et docs/methode/contexte.md (~1010) à ≤ 950 mots, en plus des 4 fichiers déjà autorisés (reports/README.md, docs/README.md, docs/theorie/carte.md, docs/methode/ressources.md). Objectif : que le max des docs/methode/*.md (hors 3 T1 spécifiques) passe ≤ 950–1000 pour que T0 puisse passer sous 4000 après réduction d'en-cours par le main. Ne touche toujours pas AGENTS.md/en-cours/roadmap/journal/backlog. Signale les 6 mots après réduction et la valeur T0 résiduelle avec en-cours inchangé.

### 🤖 Assistant

⏵ Réduis continuite.md et contexte.md sous 950 mots à leur tour

- **bash** `{"command": "wc -l docs/methode/continuite.md docs/methode/contexte.md; python3 - <<'PY'\nimport re,pathlib\nfor f in ['docs/methode/continuite.md','docs/methode/contexte.md']:\n    t=pathlib.Path(f).read_text()\n    print('==',f,len(re.findall(r'\\S+',t)))\n    parts=re.split(r'(?=^## )',t,flags=re … [172 caractères tronqués]`

  ```
147 docs/methode/continuite.md
  101 docs/methode/contexte.md
  248 total
== docs/methode/continuite.md 1158
    68 # Continuité — cycles longs, sous-agents, état unique
   134 ## 1. Les cycles DSH
   365 ## 2. L'agent principal coordonne, les sous-agents exécutent
   107 ## 3. Surveiller le débit d'un pas
   383 ## 4. La discipline de `en-cours`
    48 ## 5. Arrimer l'écran à la session
    18 ## 6. Reprendre un goal en pause
    35 ## 7. Vérifier
== docs/methode/contexte.md 1010
    94 # Le [contexte](../theorie/glossaire/entrees/contexte.md) de
   162 ## Les trois niveaux
   144 ## Le protocole de chargement
    95 ## Le cycle : lire, déléguer, écrire
   193 ## Les budgets
    88 ## Ce qui n'entre jamais
   133 ## La cohésion d'un document
   101 ## Vérifier
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md", "offset": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md</path>
<type>file</type>
<content>
60: automatique. On lit le **verdict** (les 10 premières lignes) et **une** section ; le reste est du
61: détail de protocole.
62: 
63: ## Ce qui n'entre jamais
64: 
65: - `journal/` — le récit daté, y compris `journal/sessions/` : c'est de l'histoire, pas de l'état.
66: - `docs/archive/` — les plans et notes conservés pour l'histoire.
67: - `reports/` en entier — une fiche par question ; on cite la fiche, on ne l'avale pas.
68: - `docs/theorie/glossaire/` en entier — on charge la **fiche** du terme, ou on `grep` la famille.
69: - `reports/historique-passes-portes.md` — l'historique des passes, pas les repères courants.
70: - les documents datés — sauf si la tâche est **précisément** leur sujet.
71: 
72: ## La cohésion d'un document
73: 
74: Un document chargeable doit :
75: 
76: 1. avoir **un seul sujet** — un document = une question ;
77: 2. porter un **titre** et un **résumé de 3 à 6 lignes** dans les 15 premières lignes ;
78: 3. dire **quand le charger** (et quand ne pas le charger) ;
79: 4. avoir des **sections** si plus de 200 lignes, et un **résumé** si plus de 5
… [1219 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/contexte.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/continuite.md"}`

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
… [5807 caractères tronqués]
  ```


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
… [6847 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/contexte.md')\nt=p.read_text()\nsubs=[\n(\"> **Principe.** Le contexte est un **budget**, pas un espace gratuit. On charge le **minimum** qui\\n> permet de faire la tâche, et **jamais** « pour être complet ». Un … [5463 caractères tronqués]`

  ```
contexte: 934
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/continuite.md')\nt=p.read_text()\nsubs=[\n(\"> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md). Ni planning ni\\n> résultats : **qui écrit l'état, quand, et avec quoi on r … [9573 caractères tronqués]`

  ```
continuite: 1090
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nt=pathlib.Path('docs/methode/continuite.md').read_text()\nprint('total',len(re.findall(r'\\S+',t)))\nfor p in re.split(r'(?=^## )',t,flags=re.M):\n    print(len(re.findall(r'\\S+',p)), p.splitlines()[0][:50])\nPY\nsed -n '1,160p' docs/methode/continu … [60 caractères tronqués]`

  ```
total 1090
64 # Continuité — cycles longs, sous-agents, état uni
122 ## 1. Les cycles DSH
348 ## 2. L'agent principal coordonne, les sous-agents
99 ## 3. Surveiller le débit d'un pas
359 ## 4. La discipline de `en-cours`
45 ## 5. Arrimer l'écran à la session
18 ## 6. Reprendre un goal en pause
35 ## 7. Vérifier
# Continuité — cycles longs, sous-agents, état unique

> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md) : **qui écrit l'état,
> quand, et avec quoi on reprend**.
>
> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
> porte sa **prochaine action** et que la roadmap est à jour — jamais « le temps est écoulé ».

## 1. Les cycles DSH

| réglage | valeur | pourquoi |
|---|---|---|
| `max_goal_rounds` | **1 000** (ou max harnais) | la limite est un **filet**, pas un objectif |
| goal | **un par programme** (N, B, docs) | recréer un goal casse continuité et historique |
| reprise | `update_goal resume` | on reprend le **même** goal |

- **Un cycle = un sous-chantier**, pas un round.
- **Le cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ; l'agen
… [6031 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/continuite.md')\nt=p.read_text()\nsubs=[\n(\"| `max_goal_rounds` | **1 000** (ou max harnais) | la limite est un **filet**, pas un objectif |\\n| goal | **un par programme** (N, B, docs) | recréer un goal casse  … [8182 caractères tronqués]`

  ```
continuite: 1004
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nt=pathlib.Path('docs/methode/continuite.md').read_text()\nprint('total',len(re.findall(r'\\S+',t)))\nfor p in re.split(r'(?=^## )',t,flags=re.M):\n    print(len(re.findall(r'\\S+',p)), p.splitlines()[0][:50])\nPY", "description": "Recount continuite  … [10 caractères tronqués]`

  ```
total 1004
64 # Continuité — cycles longs, sous-agents, état uni
112 ## 1. Les cycles DSH
311 ## 2. L'agent principal coordonne, les sous-agents
96 ## 3. Surveiller le débit d'un pas
324 ## 4. La discipline de `en-cours`
44 ## 5. Arrimer l'écran à la session
18 ## 6. Reprendre un goal en pause
35 ## 7. Vérifier
  ```

- **bash** `{"command": "cat -n docs/methode/continuite.md", "description": "View current continuite.md"}`

  ```
1	# Continuité — cycles longs, sous-agents, état unique
     2	
     3	> **Objet.** Cycles DSH, sous-agents, discipline de [`en-cours`](../pilotage/en-cours.md) : **qui écrit l'état,
     4	> quand, et avec quoi on reprend**.
     5	>
     6	> **Règle d'or.** Un cycle est fini quand le résultat est **mesuré, écrit** (fiche), **committé**, qu'`en-cours`
     7	> porte sa **prochaine action** et que la roadmap est à jour — jamais « le temps est écoulé ».
     8	
     9	## 1. Les cycles DSH
    10	
    11	| réglage | valeur | pourquoi |
    12	|---|---|---|
    13	| `max_goal_rounds` | **1 000** (ou max harnais) | **filet**, pas objectif |
    14	| goal | **un par programme** (N, B, docs) | recréer casse continuité/historique |
    15	| reprise | `update_goal resume` | on reprend le **même** goal |
    16	
    17	- **Un cycle = un sous-chantier**, pas un round.
    18	- **Cycle de nuit** : préparer en remisée (plan, scripts, contrôles), exécuter en local ; l'agent lance, vérifie,
    19	  note ([`plans-tarif`](../pilotage/plans-tarif.md) § 3).
    20	- **On ne s'arrête pas sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), committer,
    21	  puis `update_goal resu
… [6282 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/continuite.md')\nt=p.read_text()\nsubs=[\n(\"- **Un cycle bloqué** se **nomme** et l'on prend la **ligne suivante**.\",\n \"- **Cycle bloqué** : le **nommer** et prendre la **ligne suivante**.\"),\n(\"Ils ne tou … [5295 caractères tronqués]`

  ```
continuite: 959
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/continuite.md')\nt=p.read_text()\nsubs=[\n(\"- **On ne s'arrête pas sur un compteur** : écrire `en-cours` + [`REPRISE`](../../REPRISE.md), committer,\\n  puis `update_goal resume`.\",\n \"- **Pas d'arrêt sur un  … [1482 caractères tronqués]`

  ```
MISSING: journal dans `journal/AAAA-MM-JJ/etat-transfere.md` ; chaque rapport r
continuite: 951
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('docs/methode/continuite.md')\nt=p.read_text()\nsubs=[\n(\"| **questions ouvertes** | **5 au plus**, chacune avec ce qui la débloque |\",\n \"| **questions ouvertes** | **5 au plus**, chacune avec son déblocage |\"),\n(\"###  … [498 caractères tronqués]`

  ```
continuite: 947
  budget de contexte · documents chargeables
    mots lignes  cat budget  document
    7852    431   T1   9000  docs/pilotage/roadmap.md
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
    2701    155   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2145    227   T1   2500  docs/implantation/format-rsn.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1997    159   T
… [461 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Valide les 6 fichiers avec toutes les portes et la revue

- **bash** `{"command": "python3 tools/verifier_liens.py; echo VL=$?; echo ===; bash tools/porte-tableaux.sh > /tmp/pt3.log 2>&1; echo PT=$?; cat /tmp/pt3.log; echo ===; bash tools/porte-document.sh > /tmp/pd3.log 2>&1; echo PD=$?; tail -8 /tmp/pd3.log; echo ===; python3 tools/revue_documentation.py; echo REVUE … [48 caractères tronqués]`

  ```
✅ 6497 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
VL=0
===
PT=0
  ✅ 2394 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6497 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-17)
===
PD=0
    data/onu/pdf/A_RES_80_1-ru.pdf                         95 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-zh.pdf                         83 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_10-en.pdf                       155 régions  fidélité 1.000
    … et 24 autres

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
===
  revue de documentation · 1113 fiche(s) · 1591 JSON · 155 doc(s) · 112 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1111 fichiers, le disque en a 1113
REVUE=1
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nfiles=['reports/README.md','docs/README.md','docs/theorie/carte.md','docs/methode/ressources.md','docs/methode/continuite.md','docs/methode/contexte.md']\ntot=0\nfor f in files:\n    n=len(re.findall(r'\\S+',pathlib.Path(f).read_text()))\n    print(f … [723 caractères tronqués]`

  ```
2701 reports/README.md
  956 docs/README.md
 1060 docs/theorie/carte.md
  946 docs/methode/ressources.md
  947 docs/methode/continuite.md
  934 docs/methode/contexte.md
AGENTS 1178 en-cours 1997 max methode 947 continuite.md T0 4122
 M docs/README.md
 M docs/methode/contexte.md
 M docs/methode/continuite.md
 M docs/methode/ressources.md
 M docs/theorie/carte.md
 M reports/README.md
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nimport re\np=Path('reports/README.md')\nt=p.read_text()\na=\"L'index **exhaustif** des JSON est [`INDEX.md`](INDEX.md) ; les fichiers sont dans ce dossier. Les principaux\\nagrégats sont :\"\nb=\"Index exhaustif des JSON : [`INDEX.md`](INDEX.m … [191 caractères tronqués]`

  ```
reports: 2693
  ```

### 🤖 Assistant

⏵ Relance la validation finale des portes et compteurs

- **bash** `{"command": "python3 tools/taille_documents.py > /tmp/taille_final.log 2>&1; echo TAILLE_EXIT=$?; grep -E \"reports/README|docs/README|carte.md|ressources.md|continuite.md|contexte.md|T0 max|violation|T0 :\" /tmp/taille_final.log; echo ===; python3 tools/verifier_liens.py; echo VL_EXIT=$?; echo ===; … [328 caractères tronqués]`

  ```
TAILLE_EXIT=1
    2693    154   T1   2800  reports/README.md
  T0 max : 4122 mots (budget 4 000)
  ❌ 1 violation(s) :
     · T0 : 4122 mots (AGENTS + en-cours + une tâche) > budget 4 000
===
  ✅ 6497 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
VL_EXIT=0
===
PT_EXIT=0
  ✅ 2394 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6497 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 56 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-17)
===
PD_EXIT=0
✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
===
  revue de documentation · 1113 fiche(s) · 1591 JSON · 155 doc(s) · 112 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1111 fichiers, le disque en a 1113
REVUE_EXIT=1
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,pathlib\nfiles={'reports/README.md':(4758,2800),'docs/README.md':(1087,1000),'docs/theorie/carte.md':(1117,1100),'docs/methode/ressources.md':(1196,1000),'docs/methode/continuite.md':(1158,950),'docs/methode/contexte.md':(1010,950)}\nfor f,(av,bud) in files.i … [1100 caractères tronqués]`

  ```
reports/README.md: 4758 -> 2693 (budget 2800)
docs/README.md: 1087 -> 956 (budget 1000)
docs/theorie/carte.md: 1117 -> 1060 (budget 1100)
docs/methode/ressources.md: 1196 -> 946 (budget 1000)
docs/methode/continuite.md: 1158 -> 947 (budget 950)
docs/methode/contexte.md: 1010 -> 934 (budget 950)
top methode: [(947, 'continuite.md'), (946, 'ressources.md'), (934, 'contexte.md'), (886, 'chantier-autonome.md'), (760, 'rangement.md')]
AGENTS=1178 en-cours=1997 max=947 (continuite.md) T0=4122
AGENTS+en-cours+ressources=4121
en-cours max pour T0<=4000 (avec max 947): 1875
 M docs/README.md
 M docs/methode/contexte.md
 M docs/methode/continuite.md
 M docs/methode/ressources.md
 M docs/theorie/carte.md
 M reports/README.md
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom pathlib import Path\nt=Path('reports/README.md').read_text()\nrows=[l for l in t.splitlines() if l.startswith('| [')]\nfam=[l for l in t.splitlines() if l.startswith('- **')]\nprint('rows',len(rows),'family bullets',len(fam))\nPY", "description": "Count final kept … [25 caractères tronqués]`

  ```
rows 88 family bullets 8
  ```

### 🤖 Assistant

⏵ Envoie au parent le bilan final et les validations

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Bilan final — 6 fichiers réduits, aucun fichier interdit touché, aucun git add/commit/push.\n\nMOTS AVANT → APRÈS (budget) :\n- reports/README.md : 4758 → 2693 (budget 2800, idéal 2500–2700) ✅\n- docs/README.md : 1087 → 956 (budget 100 … [3583 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Bilan final des réductions et validations

## Mots avant → après

| fichier | avant | après | budget / cible |
|---|---:|---:|---|
| `reports/README.md` | 4758 | **2693** | ≤ 2800 (idéal 2500–2700) ✅ |
| `docs/README.md` | 1087 | **956** | ≤ 1000 (idéal ≤960) ✅ |
| `docs/theorie/carte.md` | 1117 | **1060** | ≤ 1100 (idéal ≤1060) ✅ |
| `docs/methode/ressources.md` | 1196 | **946** | ≤ 1000 (idéal 900–950) ✅ |
| `docs/methode/continuite.md` | 1158 | **947** | cible ≤ 950 ✅ |
| `docs/methode/contexte.md` | 1010 | **934** | cible ≤ 950 ✅ |

**T0 résiduel (en-cours inchangé)** : AGENTS 1178 + en-cours 1997 + max `docs/methode/*.md` 947 (`continuite.md`) = **4122 mots** > 4000.
Somme AGENTS + en-cours + `ressources.md` = **4121 mots**.
Seuil pour que le main fasse passer T0 ≤ 4000 : **en-cours ≤ 1875 mots** (le plancher du max `methode` est 886, `chantier-autonome.md`, non autorisé).

## Condensations et regroupements

- **`reports/README.md`** : en-tête, navigation, hub `07-mesures-couche-commune.md` (168 mesures/10 parties) et `INDEX.md` conservés. Le tableau des fiches passe de **245 à 88 lignes** condensées, incluant toutes les fiches récentes et les quatre entrées N/N1 neural (`rapport-modele-natif-3-niveaux.md`, `rapport-n1-surface.md`, `rapport-n1-neural.md`, `rapport-n1-neural-naturel.md`). Les autres fiches sont regroupées en **8 familles** (bilans, produit B13, pensée/L, audits/cache/outillage, coordination/états, N2 PPL, Panini/atomes/CIC, OCR/corpus/DRVM) renvoyant vers `INDEX.md`. La section « données brutes » et ses liens JSON sont conservés.
- **`docs/README.md` / `docs/theorie/carte.md`** : libellés et verdicts resserrés, tous les liens et chiffres clés conservés.
- **`docs/methode/ressources.md`** : règles et commandes critiques conservées ; détails déjà couverts par `plan-travail.md` § 10, `llm-externe.md`, `plans-tarif.md`, `rapport-deepseek.md`, `mission.md`, `roadmap.md`, avec lien ajouté vers `rapport-semantique.md` pour les mesures du protocole.
- **`continuite.md` / `contexte.md`** : condensations internes ; contrat de prompt (7 points), rapport 10 lignes, discipline `en-cours` (11 règles) et protocole de chargement (7 étapes) intégralement conservés.

## Validations

- `python3 tools/verifier_liens.py` : ✅ 6497 liens relatifs résolvent.
- `bash tools/porte-tableaux.sh` : ✅ 2394 fichiers, tableaux et liens valides, page vivante datée du dernier commit.
- `bash tools/porte-document.sh` : ✅ porte document verte.
- `python3 tools/revue_documentation.py` : ❌ **1 anomalie externe** — `en-cours.md` dit 1111 fichiers, le disque en a 1113 (deux fiches ajoutées par d'autres agents pendant la tâche ; la revue était verte à 1111 avant ces ajouts). Je n'ai pas touché `en-cours`.
- `python3 tools/taille_documents.py` : les 6 fichiers sont sous budget individuellement ; seule violation restante : T0 = 4122 > 4000 (AGENTS + en-cours inchangé + max `methode`).

Seuls les 6 fichiers autorisés ont été modifiés ; aucun `git add/commit/push`, aucun processus tué.

