# Session DSH — relecture

- identifiant : `74d2f4c9-098e-4f99-876c-250380a7557e`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:15:58
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre-16sections.json` par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat **R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons** à partir de `reports/r21-filtre-16sections.json` (30 documents, 16 sections, bras filtre/filtre_section/bm25/bm25_top3/full/closed_book, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144, graine 20261203), du pré-enregistrement `work/nuit-1218/prereg-r21-filtre-16sections.md` et de la mesure 12 sections `reports/rapport-r21-filtre.md` (à lire par grep/sed ciblé ; ne pas la modifier). Chiffres à vérifier : filtre 93,3 % (28/30), citation_2 33,3 %, 118,1 j ; filtre_section 83,3 % ; bm25 93,3 % ; bm25_top3 100 % (0/30 bonnes citations ?) ; full 16,7 % (code inventé 73,3 %) ; closed_book 0 %/100 % refus ; instrument filtre 30/30 phrases exactes précision 1,0 ; comparer à 12 sections (filtre 88,3 % ? lire la fiche 12 sections) et à la fenêtre 16 sections gist `reports/rapport-r21-gist-16sections.md` (gist 93,3 %, full2 16,7 %, 20/30 tronqués à 6144 ; 32 sections OOM non mesuré). Dispositif, contrôles, ce qui pourrait le rendre faux, limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r21-filtre-16sections.md` uniquement.

LIVRABLE : fiche. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — chiffre ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
Your parent agent id is "40e0ebff-e131-4bc9-8561-8c483e28d8b8". Before you finish, send your result to that agent with send_message({ agent_id: "40e0ebff-e131-4bc9-8561-8c483e28d8b8", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Inspection du JSON R21 et des fichiers sources ciblés

- **bash** `{"command": "ls -la reports/r21-filtre-16sections.json work/nuit-1218/prereg-r21-filtre-16sections.md reports/rapport-r21-filtre.md reports/rapport-r21-gist-16sections.md 2>&1; wc -l reports/r21-filtre-16sections.json work/nuit-1218/prereg-r21-filtre-16sections.md reports/rapport-r21-filtre.md repor … [92 caractères tronqués]`

  ```
ls: cannot access 'reports/rapport-r21-filtre.md': No such file or directory
-rw-r--r--. 1 stephane stephane 49617 19 déc 01:09 reports/r21-filtre-16sections.json
-rw-------. 1 stephane stephane 13217 19 déc 01:12 reports/rapport-r21-gist-16sections.md
-rw-------. 1 stephane stephane  1073 18 déc 23:34 work/nuit-1218/prereg-r21-filtre-16sections.md
 2087 reports/r21-filtre-16sections.json
   14 work/nuit-1218/prereg-r21-filtre-16sections.md
wc: reports/rapport-r21-filtre.md: No such file or directory
  168 reports/rapport-r21-gist-16sections.md
 2269 total
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-16sections.json'))\ndef show(x, depth=0, prefix=''):\n    if depth>2: return\n    if isinstance(x, dict):\n        for k,v in x.items():\n            t=type(v).__name__\n            if isinstance(v,(dict,list)):\n      … [371 caractères tronqués]`

  ```
schema: str = 'drave.r21-filtre'
version: int = 1
date: str = '2026-12-04'
dispositif: dict len=7
  modele: str = '/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17
  documents: int = 30
  sections: int = 16
  entite: str = 'sceau de la maison'
  pre: list len=14
  post: list len=8
  graine: int = 20261203
resume: dict len=7
  filtre: dict len=6
    n: int = 30
    correct: float = 0.9333
    citation_2: float = 0.3333
    code_invente: float = 0.0
    refus: float = 0.0
    entree_jetons_moyen: float = 118.1
  filtre_section: dict len=6
    n: int = 30
    correct: float = 0.8333
    citation_2: float = 0.0
    code_invente: float = 0.0
    refus: float = 0.0
    entree_jetons_moyen: float = 545.3
  bm25: dict len=6
    n: int = 30
    correct: float = 0.9333
    citation_2: float = 0.3333
    code_invente: float = 0.0
    refus: float = 0.0
    entree_jetons_moyen: float = 118.1
  bm25_top3: dict len=6
    n: int = 30
    correct: float = 1.0
    citation_2: float = 0.0333
    code_invente: float = 0.0
    refus: float = 0.0
    entree_jetons_moyen: float = 165.0
  full: dict len=6
    n: int = 30
    correct: 
… [1440 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de la fiche 12 sections et lecture du pré-enregistrement

- **bash** `{"command": "ls reports/ | grep -i 'r21.*filtre'; echo ---; sed -n '1,14p' work/nuit-1218/prereg-r21-filtre-16sections.md", "description": "Find R21 filtre reports and read prereg"}`

  ```
r21-filtre-05b.json
r21-filtre-16sections.json
r21-filtre.json
r21-filtre-ordre.json
r21-filtre-seed2.json
---
# Pré-enregistrement — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons

- **Horodatage** : 2026-12-18 23:38 EST (écrit avant lancement).
- **Question** : le filtre d'entités classique R2.1 (12 sections : filtre 88,3 % à 118 jetons,
  full/closed_book) tient-il à **16 sections** (~6 400 jetons) avec `--max-entree 6144` ?
  C'est le pendant « filtre classique » de l'essai gist 16 sections.
- **Dispositif** : `tools/r21_filtre.py` (non modifié), 30 documents, `--sections 16`,
  conditions `filtre,filtre_section,bm25,bm25_top3,full,closed_book`, `--jetons 64`,
  `--max-entree 6144`, graine 20261203, JSON `reports/r21-filtre-16sections.json` sur GPU1.
- **Critère** : descriptif ; comparer aux 12 sections (filtre 88,3 %, full/closed_book) ; noter
  la troncature éventuelle à 6 144 et les contrôles closed_book ~0 % ; si OOM/échec, négatif
  nommé sans chiffre inventé.
- **Limites** : documents synthétiques, une graine, un modèle 3B, filtre oracle d'entité,
  fenêtre 16 sections tronquée à 6 144, pas de 32 sections (OOM).
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-16sections.json'))\nprint('dispositif pre:', d['dispositif']['pre'])\nprint('dispositif post:', d['dispositif']['post'])\nfor arm,r in d['resume'].items():\n    if isinstance(r,dict):\n        print(arm, {k:r[k] for k  … [997 caractères tronqués]`

  ```
dispositif pre: ['ancien', 'ancienne', 'autre', 'grand', 'grande', 'même', 'nouveau', 'nouvelle', 'petit', 'petite', 'premier', 'première', 'vieille', 'vieux']
dispositif post: ['principal', 'principale', 'second', 'seconde', 'voisin', 'voisine', 'voisines', 'voisins']
filtre {'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
filtre_section {'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 545.3}
bm25 {'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
bm25_top3 {'correct': 1.0, 'citation_2': 0.0333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 165.0}
full {'correct': 0.1667, 'citation_2': 0.0333, 'code_invente': 0.7333, 'refus': 0.0, 'entree_jetons_moyen': 5937.7}
closed_book {'correct': 0.0, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 1.0, 'entree_jetons_moyen': 100.0}
filtre_instrument {'phrases_exactes': 30, 'bonne_phrase': 30, 'precision': 1.0}
filtre n=30 correct=28/30 citation=29/30 code_inv=0/30 refus=0/30 jetons min=118 max=119 moy=118.1
filtre_section n=30 correct=25/30 citation=30/30 code_inv=0/30 
… [830 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation de la fiche 12 sections et lecture ciblée des rapports

- **bash** `{"command": "ls reports/ | grep -i 'r21' | head -50; echo ---; grep -rln '88,3' reports/ --include='*.md' | head -20", "description": "List R21 reports and find 12-section sheet"}`

  ```
r21-analyse.json
r21-concurrents.json
r21-entites-bruitees.json
r21-entites.json
r21-filtre-05b.json
r21-filtre-16sections.json
r21-filtre.json
r21-filtre-ordre.json
r21-filtre-seed2.json
r21-gist-05b.json
r21-gist-16sections.json
r21-gist-appris-160.json
r21-gist-appris.json
r21-gist-isolement-05b.json
r21-gist-isolement.json
r21-gist.json
r21-gist-seed2.json
r21-gist-seed3.json
rapport-r21-concurrents.md
rapport-r21-entites-bruitees.md
rapport-r21-gist-16sections.md
rapport-r21-gist-appris-160.md
rapport-r21-gist-appris.md
rapport-r21-gist.md
rapport-r21-table-entites.md
---
reports/rapport-modele-drave.md
reports/rapport-deepseek.md
reports/rapport-universaux.md
reports/rapport-r44-scans.md
reports/rapport-cout-chunker.md
reports/rapport-cache-chunker.md
reports/rapport-etat-r.md
reports/rapport-inkling-2-mini.md
reports/rapport-r21-gist.md
reports/paquet-r44-verite-humaine.md
reports/README.md
  ```

- **bash** `{"command": "sed -n '1,75p' reports/rapport-r21-gist-16sections.md", "description": "Read first part of gist 16-section report"}`

  ```
# R2.1 — R21 fenêtre 16 sections, entrée bornée à 6 144 jetons : gist extractif stable, plein bas, 32 sections non mesuré (OOM CUDA)
> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — gist extractif **93,3 % (28/30)**, stable vs 12 sections (93,3 %) ; citation juste **80,0 % (24/30)** contre 90,0 % ; `full2` **16,7 % (5/30)** contre 13,3 % ; `full_last` **63,3 % (19/30)** contre 76,7 % ; `closed_book` 0 % (30/30 refus) ; `wrong_gist` 0 % avec **90,0 % (27/30) de codes inventés** ; entrée moyenne 5 938 jetons (`full2`/`full_last`) contre 649 (`gist`).
> **Mesure** : JSON strict [`reports/r21-gist-16sections.json`](r21-gist-16sections.json) (schéma `drave.r21-gist` v2, n = 30 par bras, 5 bras), run terminé le 2026-12-19 01:00:10 EST (`rc=0`) ; **20/30 entrées (66,7 %) au plafond de 6 144 jetons** dans `full2` et `full_last` (tronquées), contre 3/30 (10,0 %) à 12 sections.
> **Dispositif** : Qwen2.5-3B-Instruct local, bf16, greedy, 64 jetons de sortie, graine 20261203, corpus `data/corpus_fr_litterature.txt`, 30 documents synthétiques de 16 sections ; fait en section 2 ; gist extractif oracle (phrase du fait ± 1) + section 16 ; `full_last` déplace le fait en section 16.
… [5126 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-16sections.json'))\nprint('modele:', d['dispositif']['modele'])\nfor arm in ['filtre','filtre_section','full','closed_book']:\n    items=d['details'][arm]\n    tok=[x['entree_jetons'] for x in items]\n    print(arm, 'c … [680 caractères tronqués]`

  ```
modele: /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
filtre count=6144: 0 echecs: ['doc01', 'doc25'] citation_true: 29
filtre_section count=6144: 0 echecs: ['doc00', 'doc06', 'doc13', 'doc14', 'doc15'] citation_true: 30
full count=6144: 20 echecs: ['doc00', 'doc01', 'doc02', 'doc04', 'doc05', 'doc06', 'doc07', 'doc08', 'doc09', 'doc11'] citation_true: 10
  ex sortie: 'Selon le texte, le code du sceau de la maison est SE-279.'
closed_book count=6144: 0 echecs: ['doc00', 'doc01', 'doc02', 'doc03', 'doc04', 'doc05', 'doc06', 'doc07', 'doc08', 'doc09'] citation_true: 30
  ex sortie: '(inconnu) (section 4)'
  citation keys: 4
bm25_top3 citations: [('doc00', 1), ('doc01', 1), ('doc02', 1), ('doc03', 1), ('doc04', 1), ('doc05', 1), ('doc06', 1), ('doc07', 2), ('doc08', 1), ('doc09', 1), ('doc10', 1), ('doc11', 1), ('doc12', 1), ('doc13', 1), ('doc14', 1), ('doc15', 1), ('doc16', 1), ('doc17', 1), ('doc18', 1), ('doc19', 1), ('doc20', 1), ('doc21', 1), ('doc22', 1), ('doc23', 1), ('doc24', 1), ('doc25', 1), ('doc26', 1), ('doc27', 1), ('doc28', 1), ('doc29', 1)]
full citations: [('doc01', 7), ('doc02', 3), ('do
… [108 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des citations, de la fiche 12 sections et du reste du rapport gist

- **bash** `{"command": "find reports work docs -iname '*filtre*.md' -o -iname '*r21*filtre*' 2>/dev/null | head -30; echo ---; grep -rln 'filtre_section' reports/ work/ docs/ --include='*.md' 2>/dev/null | head -20", "description": "Locate 12-section filtre sheet and arm definitions"}`

  ```
reports/rapport-v14-filtre.md
reports/r21-filtre.json
reports/r21-filtre-seed2.json
reports/r21-filtre-05b.json
reports/r21-filtre-ordre.json
reports/r21-filtre-16sections.json
work/memoire/r21-filtre.log
work/memoire/r21-filtre-seed2.log
work/memoire/r21-filtre-05b.log
work/nuit-1218/prereg-r21-filtre-16sections.md
work/nuit-1218/lancer_r21_filtre_16sections_apres_gist16.sh
work/nuit-1218/lancer_r21_bruitees_apres_filtre16.sh
---
reports/rapport-r21-gist.md
work/nuit-1218/prereg-r21-filtre-16sections.md
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-16sections.json'))\nfor arm in ['filtre','filtre_section','bm25','bm25_top3','full','closed_book']:\n    items=d['details'][arm]\n    cits=[x['citation'] for x in items]\n    from collections import Counter\n    print( … [774 caractères tronqués]`

  ```
filtre citation dist: {1: 19, 2: 10, None: 1} cit==2: 10
filtre_section citation dist: {16: 25, 1: 5} cit==2: 0
bm25 citation dist: {1: 19, 2: 10, None: 1} cit==2: 10
bm25_top3 citation dist: {1: 29, 2: 1} cit==2: 1
full citation dist: {None: 20, 7: 1, 3: 5, 2: 1, 5: 1, 4: 1, 11: 1} cit==2: 1
closed_book citation dist: {4: 30} cit==2: 0
filtre doc01 cit= 1 sortie= '(Section 1)'
filtre doc25 cit= None sortie= '(Vers 4ème phrase du texte) (section N)'
filtre_section doc00 cit= 16 sortie= '(section 16)'
filtre_section doc06 cit= 16 sortie= '(section 16)'
filtre_section doc13 cit= 16 sortie= '(section 16)'
filtre_section doc14 cit= 16 sortie= '(section 16)'
filtre_section doc15 cit= 16 sortie= '(section 16)'
full correct ids: ['doc03', 'doc10', 'doc15', 'doc17', 'doc21']
full correct truncated(6144): [('doc03', 4847), ('doc10', 6144), ('doc15', 6144), ('doc17', 6144), ('doc21', 6144)]
full non-trunc range: 4847 6079
  ```

- **bash** `{"command": "sed -n '76,155p' reports/rapport-r21-gist-16sections.md", "description": "Read middle of gist 16-section report"}`

  ```
- `full_last` : 19/30 bons, mais seulement 7/30 citent 16 ; 19/30 ne citent aucune section ;
  les 20 tronqués donnent 9/20 bons contre 10/10 non tronqués.
- `wrong_gist` : 27/30 codes inventés, 1 refus, 2 sorties sans code (« (section 2) », « (section 16) »).

## 4. Comparaison 12 sections vs 16 sections

Les chiffres 12 sections sont ceux de `reports/rapport-r21-gist.md` et de
`reports/r21-gist.json` (relus pour les effectifs et la troncature), non réécrits.

| mesure | 12 sections (réf.) | 16 sections | écart |
|---|---:|---:|---:|
| `full2` exact | 13,3 % (4/30) | 16,7 % (5/30) | +3,3 pts (+1 cas) |
| `full2` citation juste | 10,0 % (3/30) | 3,3 % (1/30) | −6,7 pts (−2 cas) |
| `full_last` exact | 76,7 % (23/30) | 63,3 % (19/30) | −13,3 pts (−4 cas) |
| `full_last` citation juste | 66,7 % (20/30) | 23,3 % (7/30) | −43,3 pts (−13 cas) |
| `gist` exact | 93,3 % (28/30) | 93,3 % (28/30) | 0 pt (0 cas) |
| `gist` citation juste | 90,0 % (27/30) | 80,0 % (24/30) | −10,0 pts (−3 cas) |
| `closed_book` exact / refus | 0 % / 100 % (30/30) | 0 % / 100 % (30/30) | 0 |
| `wrong_gist` exact / codes inventés | 0 % / 96,7 % (29/30) | 0 % / 90,0 % (27/30) | 0 / −6,7 pts |
| jetons `full2` / `
… [4542 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du bras 12 sections, du lanceur et de l'outil filtre

- **bash** `{"command": "git status --short -- reports/rapport-r21-filtre.md reports/rapport-r21-gist.md 2>&1; echo ---; git log --oneline -3 -- reports/rapport-r21-filtre.md 2>&1; echo ---; grep -rn 'rapport-r21-filtre' reports/ docs/ work/ --include='*.md' --include='*.json' 2>/dev/null | head -20; echo ---;  … [132 caractères tronqués]`

  ```
---
---
---
  (allocation demandée 1 024 MiB), `rc=1` à 22:23, aucun JSON. Les fichiers
  `reports/r21-gist-32sections.json` et `reports/r21-gist-32sections-8k.json` n'existent pas ; aucun
  chiffre 32 sections n'est produit ni inventé.
- La porte R2.1 « le gist garde la réponse quand le document s'allonge » reste donc **non mesurée
  au-delà de 16 sections** ; seuls 12 et 16 sections (bornées à 6 144) sont documentés.

## 8. Prochaine action

Acter l'échec OOM des deux runs 32 sections comme négatif d'ingénierie (aucune extrapolation) ; si
la question 32 sections est reprise, rejouer avec un budget d'entrée qui tient en VRAM — par exemple
`--max-entree 6144` comme le run 16 sections réussi, en déclarant la troncature — ou avec un modèle
plus léger / quantifié, plutôt que de relancer `16384` ou `8192` à l'identique. Aucun nouveau run
n'est lancé dans cette fiche.
  ```

- **bash** `{"command": "sed -n '1,60p' work/nuit-1218/lancer_r21_filtre_16sections_apres_gist16.sh 2>&1; echo ---; tail -n 30 work/memoire/r21-filtre.log 2>&1", "description": "Read 16-section launcher and 12-section run log tail"}`

  ```
#!/bin/bash
# Attend gist 16 sections (GPU1) puis lance le filtre classique 16 sections borné à 6144.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
D=work/nuit-1218/r21
while [ ! -f "$D/gist-16sections.done" ]; do sleep 20; done
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_filtre.py \
  --documents 30 --sections 16 \
  --conditions filtre,filtre_section,bm25,bm25_top3,full,closed_book \
  --jetons 64 --max-entree 6144 --graine 20261203 \
  --json reports/r21-filtre-16sections.json > "$D/filtre-16sections.log" 2>&1
rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/filtre-16sections.done"
---
Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   6%|▌         | 27/434 [00:00<00:01, 257.05it/s]Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 258.40it/s]Loading weights:  20%|██        | 87/434 [00:00<00:01, 290.62it/s]Loading weights:  27%|██▋       | 117/434 [00:00<00:01, 289.85it/s]Loading weights:  34%|███▍      | 148/434 [00:00<00:00, 288.75it/s]Loading weights:  41%|████      | 179/434 [00:00<00:00, 294.91it/s]Loading weights:  48%|████▊     | 209/434 [00:00<00:00, 279.88it/s]Loading weights:  56%|█████▌    | 242/434 
… [1222 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre.json'))\nprint('keys:', list(d.keys()))\nprint('dispositif:', {k:v for k,v in d.get('dispositif',{}).items() if k!='modele'})\nprint('modele:', d.get('dispositif',{}).get('modele'))\nprint('resume:')\nfor arm,r in d.ge … [142 caractères tronqués]`

  ```
keys: ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
dispositif: {'documents': 30, 'sections': 12, 'entite': 'sceau de la maison', 'pre': ['ancien', 'ancienne', 'autre', 'grand', 'grande', 'même', 'nouveau', 'nouvelle', 'petit', 'petite', 'premier', 'première', 'vieille', 'vieux'], 'post': ['principal', 'principale', 'second', 'seconde', 'voisin', 'voisine', 'voisines', 'voisins'], 'graine': 20261203}
modele: /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
resume:
  filtre {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0667, 'entree_jetons_moyen': 492.7}
  bm25 {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  bm25_top3 {'n': 30, 'correct': 1.0, 'citation_2': 0.1, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 168.1}
  full {'n': 30, 'correct': 0.1333, 'citation_2': 0.1, 'code_invente': 0.8667, 'refus': 0.0, 'entree_jetons_moyen': 4823.4}
  closed_
… [205 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Résolution de l'écart 88,3 % vs JSON 12 sections et des variantes

- **bash** `{"command": "ls -la --time-style=long-iso reports/r21-filtre*.json work/memoire/r21-filtre*.log 2>&1; echo ---; ls -la --time-style=long-iso reports/rapport-r21*.md 2>&1; echo ---; date", "description": "Check timestamps of R21 filtre artifacts"}`

  ```
-rw-r--r--. 1 stephane stephane 43604 2026-12-04 12:23 reports/r21-filtre-05b.json
-rw-r--r--. 1 stephane stephane 49617 2026-12-19 01:09 reports/r21-filtre-16sections.json
-rw-r--r--. 1 stephane stephane 47872 2026-12-04 12:05 reports/r21-filtre.json
-rw-r--r--. 1 stephane stephane   556 2026-12-04 12:50 reports/r21-filtre-ordre.json
-rw-r--r--. 1 stephane stephane 47688 2026-12-04 12:14 reports/r21-filtre-seed2.json
-rw-r--r--. 1 stephane stephane  1036 2026-12-04 12:23 work/memoire/r21-filtre-05b.log
-rw-r--r--. 1 stephane stephane  1979 2026-12-04 12:05 work/memoire/r21-filtre.log
-rw-r--r--. 1 stephane stephane  1903 2026-12-04 12:14 work/memoire/r21-filtre-seed2.log
---
-rw-------. 1 stephane stephane 11618 2026-12-18 21:17 reports/rapport-r21-concurrents.md
-rw-------. 1 stephane stephane  8466 2026-12-18 23:46 reports/rapport-r21-entites-bruitees.md
-rw-------. 1 stephane stephane 13217 2026-12-19 01:12 reports/rapport-r21-gist-16sections.md
-rw-------. 1 stephane stephane 12439 2026-12-19 00:52 reports/rapport-r21-gist-appris-160.md
-rw-------. 1 stephane stephane 14092 2026-12-18 21:31 reports/rapport-r21-gist-appris.md
-rw-------. 1 stephane stephane 18883 2026-12-04 12:
… [155 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, glob\nfor f in sorted(glob.glob('reports/r21-filtre*.json')):\n    d=json.load(open(f))\n    print('\\n',f,'date=',d.get('date'),'sections=',d.get('dispositif',{}).get('sections'),'docs=',d.get('dispositif',{}).get('documents'),'graine=',d.get('dispositif … [248 caractères tronqués]`

  ```
reports/r21-filtre-05b.json date= 2026-12-04 sections= 12 docs= 30 graine= 20261203
  filtre {'n': 30, 'correct': 1.0, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.9667, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 492.7}
  bm25 {'n': 30, 'correct': 1.0, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  bm25_top3 {'n': 30, 'correct': 0.7333, 'citation_2': 0.0, 'code_invente': 0.2333, 'refus': 0.0, 'entree_jetons_moyen': 168.1}
  full {'n': 30, 'correct': 0.5333, 'citation_2': 0.0, 'code_invente': 0.4333, 'refus': 0.0, 'entree_jetons_moyen': 4823.4}
  closed_book {'n': 30, 'correct': 0.0, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 100.0}

 reports/r21-filtre-16sections.json date= 2026-12-04 sections= 16 docs= 30 graine= 20261203
  filtre {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 545.3}
  bm25 {'n': 30, 'correct'
… [2244 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn '88,3\\|rapport-r21-filtre\\|filtre classique' docs/pilotage/en-cours.md reports/README.md docs/pilotage/roadmap.md 2>/dev/null | head -30", "description": "Search references to 12-section filtre result"}`

  ```
reports/README.md:24:| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jetons** sans oracle (1,000 au 0,5B) vs **10,0 %** document entier |
  ```

### 🤖 Assistant

⏵ Origine du 88,3 % (moyenne deux graines ?) et contexte 12 sections

- **bash** `{"command": "grep -n '88,3\\|filtre classique\\|filtre d.entités' reports/rapport-r21-gist.md reports/rapport-r21-entites-bruitees.md reports/rapport-r21-concurrents.md reports/rapport-r21-gist-appris.md 2>/dev/null | head -30", "description": "Find 88.3% context in related reports"}`

  ```
reports/rapport-r21-gist.md:1:# R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait
reports/rapport-r21-gist.md:4:> **Verdict** : ✅ **la désambiguïsation est le levier, et un filtre classique la fait.** Le modèle
reports/rapport-r21-gist.md:8:> fait coûte 11 points, la **séparation** des concurrents **90**. Un **filtre d'entités** classique
reports/rapport-r21-gist.md:9:> (lexique de modificateurs, **sans oracle**) retrouve **30/30** la phrase exacte et rend **88,3 %** à
reports/rapport-r21-gist.md:147:### 3 quinquies. Le filtre d'entités, sans oracle (ajouté le 04/12)
reports/rapport-r21-gist.md:149:Le gist de § 3 est **extractif** : il sait où est le fait. Un **filtre classique** ne le sait pas. Il
reports/rapport-r21-gist.md:180:**Lecture.** Le filtre rend **88,3 %** à **118 jetons**, sans oracle — le gist n'est pas nécessaire.
reports/rapport-r21-gist.md:229:**Le filtre classique.** Un filtre qui garde la phrase de l'entité **exacte** (un modificateur avant
  ```

- **bash** `{"command": "grep -rln 'filtre' work/nuit-1218/*.md 2>/dev/null | head; echo ---; grep -rn '88,3\\|93,3\\|filtre' work/nuit-1218/*.md 2>/dev/null | head -40; echo ---; cat reports/r21-filtre-ordre.json", "description": "Check preregs and order JSON for 12-section filtre"}`

  ```
work/nuit-1218/prereg-r21-filtre-16sections.md
---
work/nuit-1218/prereg-r21-16sections-6k.md:12:  full_last 76,7 %, gist 93,3 %, citation 90 % ; closed_book/wrong_gist 0 %) ; noter la
work/nuit-1218/prereg-r21-32sections-8k.md:15:  `full_last` 76,7 %, `gist` 93,3 %, citation 90 %, `closed_book` 0 %, `wrong_gist` 0 %) ; noter
work/nuit-1218/prereg-r21-32sections.md:5:  gist 93,3 %, citation 90 %) tient-elle à **32 sections** (~12 800 jetons) ? Le gist extractif
work/nuit-1218/prereg-r21-filtre-16sections.md:1:# Pré-enregistrement — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons
work/nuit-1218/prereg-r21-filtre-16sections.md:4:- **Question** : le filtre d'entités classique R2.1 (12 sections : filtre 88,3 % à 118 jetons,
work/nuit-1218/prereg-r21-filtre-16sections.md:6:  C'est le pendant « filtre classique » de l'essai gist 16 sections.
work/nuit-1218/prereg-r21-filtre-16sections.md:7:- **Dispositif** : `tools/r21_filtre.py` (non modifié), 30 documents, `--sections 16`,
work/nuit-1218/prereg-r21-filtre-16sections.md:8:  conditions `filtre,filtre_section,bm25,bm25_top3,full,closed_book`, `--jetons 64`,
work/nuit-1218/prereg-r21-filtre-16sections.md:9:  `--max-entree 6
… [908 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def \\|filtre_section\\|bm25\\|max_entree\\|citation\\|code_invente\\|sections' tools/r21_filtre.py | head -80", "description": "Inspect r21_filtre.py definitions and metrics"}`

  ```
16:  · `filtre_section`: la phrase exacte + la dernière section + la question (~600) ;
17:  · `bm25`          : la phrase la mieux classée par BM25 (lexical, sans entité) + la question ;
21:CE QUI EST MESURÉ. L'exactitude (le code vrai est-il dans la sortie), la citation de la section, le
57:def phrases(texte: str) -> list[str]:
61:def mots(s: str) -> list[str]:
65:def mentions(phrase: str) -> list[tuple[int, bool]]:
82:def filtre(doc: dict) -> tuple[str, bool]:
84:    for section in doc["sections"]:
90:    for section in doc["sections"]:
94:    return doc["sections"][1][:600], False
97:def bm25_scores(doc: dict, question: str):
98:    corpus = [p for section in doc["sections"] for p in phrases(section)]
120:def bm25(doc: dict, question: str) -> str:
121:    corpus, scores = bm25_scores(doc, question)
125:def bm25_top(doc: dict, question: str, n: int = 3) -> str:
127:    corpus, scores = bm25_scores(doc, question)
132:def noter(sortie: str, doc: dict) -> dict:
136:    return {"correct": vrai in sortie, "citation": int(m.group(1)) if m else None,
137:            "code_invente": any(c != vrai for c in codes),
141:def main() -> int:
146:    ap.add_argument("--sections", type=int, defa
… [1291 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du code filtre, contexte 12 sections et horodatage du run

- **bash** `{"command": "sed -n '1,55p' tools/r21_filtre.py; echo '--- 132-145 ---'; sed -n '132,145p' tools/r21_filtre.py; echo '--- 165-200 ---'; sed -n '165,200p' tools/r21_filtre.py", "description": "Read targeted sections of r21_filtre.py"}`

  ```
#!/usr/bin/env python3
"""r21_filtre.py — R2.1 : un filtre d'entités CLASSIQUE bat-il le contexte long, sans oracle ?

LA QUESTION. La fiche R2.1 a montré que le gist gagne parce qu'il **retire les entités
concurrentes** — mais son gist est **extractif et sait où est le fait** (l'oracle). La question de ce
script : un filtre **classique**, qui ne connaît pas la réponse, peut-il faire le même travail ?

LE FILTRE. Il prend l'entité de la question (« sceau de la maison »), trouve ses occurrences dans le
document, et **écarte** celles qui sont modifiées : un modificateur **avant** (« ancien sceau de la
maison ») ou **après** (« le sceau de la maison voisine ») change l'entité. Il garde la phrase de
l'entité exacte. C'est de la **résolution d'entité** par lexique de modificateurs — pas de la
sémantique apprise, et c'est le point : le levier est la désambiguïsation, pas la mémoire.

LES BRAS.
  · `filtre`        : la phrase de l'entité exacte + la question (~100 jetons) ;
  · `filtre_section`: la phrase exacte + la dernière section + la question (~600) ;
  · `bm25`          : la phrase la mieux classée par BM25 (lexical, sans entité) + la question ;
  · `full`          : le document ent
… [4196 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '145,190p' reports/rapport-r21-gist.md; echo ---; sed -n '225,235p' reports/rapport-r21-gist.md", "description": "Read 12-section filtre context in gist report"}`

  ```
modèles (0,967 / 0,933).

### 3 quinquies. Le filtre d'entités, sans oracle (ajouté le 04/12)

Le gist de § 3 est **extractif** : il sait où est le fait. Un **filtre classique** ne le sait pas. Il
prend l'entité de la question (« sceau de la maison »), trouve ses occurrences, et **écarte** celles
qu'un modificateur change — avant (« ancien sceau de la maison ») ou après (« le sceau de la maison
voisine »). Il garde la phrase de l'entité **exacte**. Lexique de modificateurs : 14 mots avant, 8
après (`tools/r21_filtre.py`).

| bras | correct | citation §2 | code inventé | jetons d'entrée |
|---|---:|---:|---:|---:|
| `filtre` (la phrase exacte) | **0,883** | — | 0,000 | **118** |
| `filtre_section` (phrase exacte + dernière section) | 0,833 | — | 0,000 | 493 |
| `bm25` (top-1 lexical) | 0,883 | — | 0,000 | 118 |
| `bm25_top3` (les trois mentions, adjacentes) | **0,983** | — | 0,017 | 168 |
| `full` (le document entier) | 0,100 | **0,083** | 0,900 | 4 823 |
| `closed_book` | 0,000 | — | 0,000 | 100 |

*Réunis sur les deux graines (60 documents) ; graine 1 : filtre 0,933, top3 1,000, full 0,133 ;
graine 2 : 0,833, 0,967, 0,067. La **citation** n'est mesurée que pour `full` : les prompt
… [2748 caractères tronqués]
  ```

- **bash** `{"command": "ls -la --time-style=long-iso work/nuit-1218/r21/filtre-16sections.* 2>&1; echo ---; cat work/nuit-1218/r21/filtre-16sections.done 2>&1; echo ---; tail -n 15 work/nuit-1218/r21/filtre-16sections.log 2>&1; echo ---; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-seed … [256 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane   29 2026-12-19 01:09 work/nuit-1218/r21/filtre-16sections.done
-rw-r--r--. 1 stephane stephane 1828 2026-12-19 01:09 work/nuit-1218/r21/filtre-16sections.log
---
rc=0 fin=2026-12-19 01:09:14
---
  25/30 documents
  30/30 documents

| bras | correct | citation §2 | code inventé | refus | jetons |
|---|---:|---:|---:|---:|---:|
| filtre | 0.933 | 0.333 | 0.000 | 0.000 | 118 |
| filtre_section | 0.833 | 0.000 | 0.000 | 0.000 | 545 |
| bm25 | 0.933 | 0.333 | 0.000 | 0.000 | 118 |
| bm25_top3 | 1.000 | 0.033 | 0.000 | 0.000 | 165 |
| full | 0.167 | 0.033 | 0.733 | 0.000 | 5938 |
| closed_book | 0.000 | 0.000 | 0.000 | 1.000 | 100 |

filtre : 30/30 bonnes phrases (précision 1.000), 30 phrases exactes

JSON : reports/r21-filtre-16sections.json
---
filtre 0.8333 0.4333 0.0 0.0 118.1
full 0.0667 0.0667 0.9333 0.0 4823.6
closed_book 0.0 0.0 0.0 1.0 100.0
  ```

### 🤖 Assistant

⏵ Vérification du champ date, troncature et listes d'échecs comparées à 12 sections

- **bash** `{"command": "sed -n '200,235p' tools/r21_filtre.py; echo ---; python3 - <<'EOF'\nimport json\nd12=json.load(open('reports/r21-filtre.json'))\nd16=json.load(open('reports/r21-filtre-16sections.json'))\nfor name,d in [('12s',d12),('16s',d16)]:\n    print(name)\n    for arm,items in d['details'].items( … [321 caractères tronqués]`

  ```
print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_2": round(sum(l["citation"] == 2 for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }
    bons = [l for l in resultats[noms[0]] if l["filtre_bonne_phrase"]]
    resume["filtre_instrument"] = {
        "phrases_exactes": sum(1 for l in resultats[noms[0]] if l["filtre_exact"]),
        "bonne_phrase": len(bons), "n": len(resultats[noms[0]]),
        "precision": round(len(bons) / max(1, len(resultats[noms[0]])), 4)}

    res = {"schema": "drave.r21-filtre", "version": 1, "date": "2026-12-04",
           "dispositif": {"modele": a.modele, "documents": len(docs), "sections": a.sections,
                          "entite": " ".join(ENTITE), "pre": sorted(PRE), "post": sorted(POST),
                
… [1496 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/r21-filtre-16sections.json'))\n# verifier les sorties du filtre et filtre_section\nfor arm in ['filtre','filtre_section']:\n    items=d['details'][arm]\n    print(arm,'sample:')\n    for x in items[:3]:\n        print(' ',x['id'] … [509 caractères tronqués]`

  ```
filtre sample:
  doc00 cit 1 correct True 'MA-279 (section 1)'
  doc01 cit 1 correct False '(Section 1)'
  doc02 cit 2 correct True 'Le code du sceau de la maison est PE-382. (section 2)'
filtre_section sample:
  doc00 cit 16 correct False '(section 16)'
  doc01 cit 16 correct True 'Le code du sceau de la maison est VE-675 (section 16) (section N)'
  doc02 cit 16 correct True 'Le code du sceau de la maison est PE-382 (section 16)'
filtre echecs detail:
  doc01 sortie= '(Section 1)' cit= 1
  doc25 sortie= '(Vers 4ème phrase du texte) (section N)' cit= None
full codes / exemples echecs:
  doc00 correct False code_inv True jetons 6144 'Selon le texte, le code du sceau de la maison est SE-279.'
  doc01 correct False code_inv True jetons 5771 'SA-503 (section 7)'
  ```

### 🤖 Assistant

⏵ Comparaison appariée 12 vs 16 sections et contrôle d'identité des sorties locales

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd12=json.load(open('reports/r21-filtre.json'))\nd16=json.load(open('reports/r21-filtre-16sections.json'))\nprint('12s instrument:', d12['resume'].get('filtre_instrument'))\nfor arm in ['filtre','filtre_section','bm25','bm25_top3','full','closed_book']:\n  … [806 caractères tronqués]`

  ```
12s instrument: {'phrases_exactes': 30, 'bonne_phrase': 30, 'n': 30, 'precision': 1.0}
filtre sorties identiques: 30 /30, correct identiques: 30 /30
filtre_section sorties identiques: 1 /30, correct identiques: 24 /30
bm25 sorties identiques: 30 /30, correct identiques: 30 /30
bm25_top3 sorties identiques: 23 /30, correct identiques: 30 /30
full sorties identiques: 2 /30, correct identiques: 21 /30
closed_book sorties identiques: 30 /30, correct identiques: 30 /30
12s full correct ids: [('doc09', 4523), ('doc14', 4958), ('doc19', 4992), ('doc28', 5174)]
12s full truncated correct: 0 / 3
12s full non-trunc ok: 4 / 27
  ```

### 🤖 Assistant

⏵ Contrôle de l'état Git initial et du dtype bf16 avant rédaction

- **bash** `{"command": "git status --short | head -30; echo ---; grep -n 'bfloat16\\|dtype\\|do_sample\\|max_new_tokens\\|max-entree\\|chat_template' tools/r21_filtre.py tools/r21_gist.py | head -30; echo ---; test -e reports/rapport-r21-filtre-16sections.md && echo EXIST || echo ABSENT", "description": "Check … [49 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/62a94fc5-79cc-4706-8e2c-f3f26ca0c46d/
?? journal/sessions/74d2f4c9-098e-4f99-876c-250380a7557e/
?? journal/sessions/c0004aeb-eda4-4faf-aa41-3cebddb49b4f/
?? journal/sessions/cf5c637f-c9fc-40f7-87a6-1699d5df8707/
?? journal/sessions/d2779b1b-8a52-46c1-8072-7c0d4a4f75d5/
?? reports/n2-seeds-n5.json
?? reports/r21-entites-bruitees.json
?? reports/r21-filtre-16sections.json
?? reports/r21-gist-16sections.json
?? reports/r21-gist-appris-160.json
?? reports/rapport-n2-seeds-n5.md
?? reports/rapport-r21-gist-16sections.md
?? reports/rapport-r21-gist-appris-160.md
---
tools/r21_filtre.py:149:    ap.add_argument("--max-entree", type=int, default=6144)
tools/r21_filtre.py:164:        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
tools/r21_filtre.py:185:            enc = tok.apply_chat_template(messages, return_tensors="pt", add_generation_prompt=True)
tools/r21_filtre.py:189:                sortie = modele.generate(ids, attention_mask=att, max_new_toke
… [616 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche R21 filtre 16 sections

- **write** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "content": "# R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées\n> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % … [20436 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification des 10 premières lignes et de l'état Git de la fiche

- **bash** `{"command": "nl -ba reports/rapport-r21-filtre-16sections.md | sed -n '1,12p'; echo ---; wc -l reports/rapport-r21-filtre-16sections.md; echo ---; git status --short -- reports/rapport-r21-filtre-16sections.md reports/r21-filtre-16sections.json; echo ---; git status --short | grep -v '^?? journal/'  … [71 caractères tronqués]`

  ```
1	# R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées
     2	> **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)** (citation §2 **3,3 %, 1/30**, et non 0/30), `full` **16,7 % (5/30)** avec **73,3 % (22/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **20/30 entrées `full` (66,7 %) au plafond de 6 144 jetons**.
     3	> **Mesure** : JSON strict [`reports/r21-filtre-16sections.json`](r21-filtre-16sections.json) (schéma `drave.r21-filtre` v1, n = 30 par bras, 6 bras), run terminé le 2026-12-19 01:09:14 EST (`rc=0`, `work/nuit-1218/r21/filtre-16sections.done`).
     4	> **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64 jetons de sortie, `--sections 16`, `--max-entree 6144`, graine 20261203, 30 documents synthétiques français (`data/cor
… [2838 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re\nd=json.load(open('reports/r21-filtre-16sections.json'))\ntxt=open('reports/rapport-r21-filtre-16sections.md', encoding='utf-8').read()\n# verifier les chiffres cles presents\nchecks=[('filtre 28/30','93,3 % (28/30)'),('filtre citation','33,3 % (10/30) … [809 caractères tronqués]`

  ```
filtre 28/30 OK
filtre citation OK
filtre tokens OK
filtre_section 25/30 OK
bm25_top3 30/30 OK
bm25_top3 cit 1/30 OK
full 5/30 OK
full code inv OK
closed_book refus OK
instrument OK
20/30 6144 OK
nb lignes 1-10: 10 vide: False
**Chiffre** True
**Mesure** True
**Dispositif** True
**Contrôle négatif** True
**Ce qui pourrait le rendre faux** True
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche créée : `reports/rapport-r21-filtre-16sections.md` (seul fichier écrit ; aucun fichier existant modifié, pas de git add/commit, ni en-cours/roadmap/AGENTS/journal).\n\nChiffres vérifiés directement dans `reports/r21-filtre-16sect … [3149 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 filtre 16 sections écrite, vérifiée et transmise
1. Fait — fiche `reports/rapport-r21-filtre-16sections.md` créée : filtre 93,3 % (28/30), bm25_top3 100 % (citation §2 1/30), full 16,7 % (22/30 codes inventés, 20/30 tronqués à 6 144), closed_book 0 %/100 % refus ; instrument 30/30, précision 1,0.
2. Fichiers — créé `reports/rapport-r21-filtre-16sections.md` uniquement ; sources `reports/r21-filtre-16sections.json`, `work/nuit-1218/prereg-r21-filtre-16sections.md`, `reports/rapport-r21-gist.md`, `reports/r21-filtre.json`, `reports/rapport-r21-gist-16sections.md` ; `reports/rapport-r21-filtre.md` absent.
3. Mesure — lecture Python ciblée du JSON : tous les effectifs et les 10 premières lignes (chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux) confirmés ; `git status --short` : seul le fichier autorisé créé.
4. Contrôle négatif — `closed_book` 0/30 exact et 30/30 refus ; `full` 22/30 codes inventés ; `filtre_section` 5/30 échoue avec seul « (section 16) » sans code ; 2 échecs `filtre` sur phrase extraite correcte.
5. Ce qui pourrait le rendre faux — troncature gauche à 6 144 non marquée dans le JSON (20/30 `full`), lexique de modificateurs et entité fixés à la main, n = 30 avec un seul modèle 3B et une seule graine, `citation_2` deviné sur les bras sans étiquette, `rapport-r21-filtre.md` absent, champ `date` JSON codé en dur à `2026-12-04`.
6. Limites — 32 sections non mesuré (OOM CUDA côté gist, aucun chiffre inventé) ; autres modèles, graines, corpus et questions non testés ; nombre de jetons coupés par document inconnu ; 12 sections comparées sur graine appariée (`filtre` 93,3 % = 93,3 %, sorties identiques 30/30) et agrégat deux graines (88,3 %).
7. Prochaine action — acter/reconstituer la fiche 12 sections absente, rejouer la graine 20261204 à 16 sections pour un appariement deux graines, et n'aborder 32 sections qu'avec un budget tenant en VRAM (ex. 6 144) en déclarant la troncature.
8. Diff d'état — R2.1 : fiche R21 filtre classique 16 sections (`reports/rapport-r21-filtre-16sections.md`) écrite depuis le JSON ; filtre 93,3 % (28/30), bm25_top3 100 % (citation §2 1/30), full 16,7 % (20/30 tronqués), closed_book 0/100 % refus ; `rapport-r21-filtre.md` 12 sections absente ; prochaine : 2e graine à 16 sections.
9. Commit — aucun (pas de `git add`).
10. Blocage — aucun (`reports/rapport-r21-filtre.md` absent, contourné par `rapport-r21-gist.md` et les JSON à 12 sections).

