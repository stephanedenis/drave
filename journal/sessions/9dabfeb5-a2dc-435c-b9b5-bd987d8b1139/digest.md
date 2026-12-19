# Session DSH — relecture

- identifiant : `9dabfeb5-a2dc-435c-b9b5-bd987d8b1139`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:51:25
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis `reports/r21-filtre.json` par script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : la fiche de la mesure **R21 filtre classique 12 sections** est absente (`reports/rapport-r21-filtre.md` n'existe pas/n'est pas dans Git) ; les données existent dans `reports/r21-filtre.json` et `reports/rapport-r21-gist.md` (§ filtre, 2 graines : 88,3 % moyenne, graine 20261203 : filtre 93,3 %, full 13,3 %, 3/30 tronqués) ; le pré-enregistrement est `work/r21-filtre/preregistrement.md` (ou fichier équivalent à localiser par glob/grep, à référencer sans réécrire). Reconstitue proprement `reports/rapport-r21-filtre.md` **à partir du JSON** : en-tête honnête indiquant « fiche reconstituée le 2026-12-19 depuis reports/r21-filtre.json (l'original 12 sections n'avait pas été rédigé) », dispositif (30 documents, 12 sections, bras filtre/filtre_section/bm25/bm25_top3/full/closed_book, Qwen2.5-3B-Instruct bf16 greedy 64, max-entree 6144, graine 20261203), tableau des bras avec effectifs/taux/citation/inventé/refus/jetons exacts lus dans le JSON, comparaison à la fiche 16 sections `reports/rapport-r21-filtre-16sections.md` (filtre 93,3 % identique, bm25_top3 100 %, full 16,7 %, troncature 3/30 → 20/30) et à gist 12 sections, contrôles, ce qui pourrait le rendre faux, limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r21-filtre.md` uniquement.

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

⏵ Localisation des sources R21 et inspection ciblée du JSON

- **bash** `{"command": "ls -la reports/r21-filtre* reports/rapport-r21* 2>/dev/null; echo \"---\"; ls -la work/r21-filtre/ 2>/dev/null; echo \"---\"; git status --short | head -20", "description": "Lister fichiers R21 et état Git"}`

  ```
-rw-r--r--. 1 stephane stephane 43604  4 déc 12:23 reports/r21-filtre-05b.json
-rw-r--r--. 1 stephane stephane 49617 19 déc 01:09 reports/r21-filtre-16sections.json
-rw-r--r--. 1 stephane stephane 47872  4 déc 12:05 reports/r21-filtre.json
-rw-r--r--. 1 stephane stephane   556  4 déc 12:50 reports/r21-filtre-ordre.json
-rw-r--r--. 1 stephane stephane 47688  4 déc 12:14 reports/r21-filtre-seed2.json
-rw-------. 1 stephane stephane 11618 18 déc 21:17 reports/rapport-r21-concurrents.md
-rw-------. 1 stephane stephane 17796 19 déc 01:22 reports/rapport-r21-entites-bruitees.md
-rw-------. 1 stephane stephane 20858 19 déc 01:25 reports/rapport-r21-filtre-16sections.md
-rw-------. 1 stephane stephane 13217 19 déc 01:12 reports/rapport-r21-gist-16sections.md
-rw-------. 1 stephane stephane 12439 19 déc 00:52 reports/rapport-r21-gist-appris-160.md
-rw-------. 1 stephane stephane 14092 18 déc 21:31 reports/rapport-r21-gist-appris.md
-rw-------. 1 stephane stephane 18883  4 déc 12:50 reports/rapport-r21-gist.md
-rw-------. 1 stephane stephane 10211 18 déc 20:53 reports/rapport-r21-table-entites.md
---
---
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nfor k,v in (d.items() if isinstance(d,dict) else []):\n    s=str(v)\n    print(k, type(v).__name__, (len(v) if hasattr(v,'__len__') else ''), s[:12 … [75 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
schema str 16 drave.r21-filtre
version int  1
date str 10 2026-12-04
dispositif dict 7 {'modele': '/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaaf
resume dict 7 {'filtre': {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 
details dict 6 {'filtre': [{'correct': True, 'citation': 1, 'code_invente': False, 'refus': False, 'id': 'doc00', 'entree_jetons': 118,
  ```

### 🤖 Assistant

⏵ Extraction des chiffres du JSON et recherche du pré-enregistrement

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\nprint('DATE', d['date'], 'SCHEMA', d['schema'], d['version'])\nprint('DISPOSITIF')\nfor k,v in d['dispositif'].items():\n    print(' ', k, '=', str(v)[:200])\nprint('RESUME')\nfor k,v in d['resume'].items():\n     … [199 caractères tronqués]`

  ```
DATE 2026-12-04 SCHEMA drave.r21-filtre 1
DISPOSITIF
  modele = /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
  documents = 30
  sections = 12
  entite = sceau de la maison
  pre = ['ancien', 'ancienne', 'autre', 'grand', 'grande', 'même', 'nouveau', 'nouvelle', 'petit', 'petite', 'premier', 'première', 'vieille', 'vieux']
  post = ['principal', 'principale', 'second', 'seconde', 'voisin', 'voisine', 'voisines', 'voisins']
  graine = 20261203
RESUME
  filtre {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0667, 'entree_jetons_moyen': 492.7}
  bm25 {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  bm25_top3 {'n': 30, 'correct': 1.0, 'citation_2': 0.1, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 168.1}
  full {'n': 30, 'correct': 0.1333, 'citation_2': 0.1, 'code_invente': 0.8667, 'refus': 0.0, 'entree_jetons_moyen': 4823.4}
  closed_book {'n': 30, 'correct': 0.0, 
… [490 caractères tronqués]
  ```

- **bash** `{"command": "find . -iname '*prereg*' -o -iname '*pre-enregistr*' 2>/dev/null | grep -i r21 | head -20; echo \"---work---\"; ls -la work 2>/dev/null | head -30; echo \"---grep---\"; grep -rl \"r21-filtre\" --include='*.md' . 2>/dev/null | head -20", "description": "Localiser pré-enregistrement et ré … [14 caractères tronqués]`

  ```
./work/nuit-1218/prereg-r21-32sections.md
./work/nuit-1218/prereg-r21-32sections-8k.md
./work/nuit-1218/prereg-r21-gist-appris-long.md
./work/nuit-1218/prereg-r21-16sections-6k.md
./work/nuit-1218/prereg-r21-filtre-16sections.md
./work/r21-entites/preregistrement.md
./work/r21-concurrents/preregistrement.md
./work/r21-gist-appris/preregistrement.md
./work/r21-entites-bruitees/preregistrement.md
---work---
total 7120
drwxr-xr-x. 1 stephane stephane    9198 18 déc 23:56 .
drwxr-xr-x. 1 stephane stephane     786 18 déc 12:50 ..
drwxr-xr-x. 1 stephane stephane      92 18 déc 21:59 a62-alpha
drwxr-xr-x. 1 stephane stephane      92 18 déc 21:13 a62-calibration
drwxr-xr-x. 1 stephane stephane      54 18 déc 11:47 a62-flux-int6
drwxr-xr-x. 1 stephane stephane      20 18 déc 11:24 a62-flux-quant
drwxr-xr-x. 1 stephane stephane      66 18 déc 12:49 a62-graine-reelle
drwxr-xr-x. 1 stephane stephane     128 18 déc 11:56 a6.2-int4-robustesse
drwxr-xr-x. 1 stephane stephane     190 18 déc 12:32 a6.2-int4-robustesse-en2
drwxr-xr-x. 1 stephane stephane     226 18 déc 19:10 a62-latence
drwxr-xr-x. 1 stephane stephane      82 18 déc 11:34 adaptateur-v14
drwxr-xr-x. 1 stephane stephane     242 23 nov
… [2349 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche du pré-enregistrement filtre et lecture de la fiche 16 sections

- **bash** `{"command": "ls -d work/*r21* 2>/dev/null; echo \"---\"; find work -maxdepth 3 -iname '*prereg*' 2>/dev/null | head -40; echo \"---grep filtre---\"; grep -rln \"r21-filtre\" work 2>/dev/null | head -20", "description": "Chercher dossiers et pré-enregistrements R21 filtre"}`

  ```
work/r21-concurrents
work/r21-entites
work/r21-entites-bruitees
work/r21-gist-appris
---
work/n4-couverture/preregistrement.md
work/n4-robustesse/preregistrement.md
work/n4-diacritiques/preregistrement.md
work/n4-seed2/preregistrement.md
work/n4-multiseed/preregistrement.md
work/n4-diacritiques2/preregistrement.md
work/n1-beam/preregistrement.json
work/nuit-1218/prereg-n2-seeds.md
work/nuit-1218/prereg-n1-40k-48k.md
work/nuit-1218/prereg-r21-32sections.md
work/nuit-1218/prereg-n2-large.md
work/nuit-1218/prereg-r21-32sections-8k.md
work/nuit-1218/prereg-n1-40k-seed2.md
work/nuit-1218/prereg-n2-seeds45.md
work/nuit-1218/prereg-r21-gist-appris-long.md
work/nuit-1218/prereg-r21-16sections-6k.md
work/nuit-1218/prereg-r31-sft-court.md
work/nuit-1218/prereg-n1-48k-seed2.md
work/nuit-1218/prereg-r21-filtre-16sections.md
work/nuit-1218/prereg-n1-40k-seed3.md
work/nuit-1218/prereg-n1-48k-seed3.md
work/n4-16-multiseed/preregistrement.md
work/a62-latence/preregistrement-date.txt
work/a62-latence/preregistrement.md
work/a62-latence/preregistrement-sha256.txt
work/n4-diacritiques3/preregistrement.md
work/r21-entites/preregistrement.md
work/r21-concurrents/preregistrement.md
work/r21-gist-appris/
… [556 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\n# check hypotheses/keys anywhere\ndef walk(o,p=''):\n    if isinstance(o,dict):\n        for k,v in o.items():\n            if isinstance(v,(dict,list)): walk(v,p+'/'+k)\n    elif isinstance(o,list):\n        for  … [279 caractères tronqués]`

  ```
top keys ['schema', 'version', 'date', 'dispositif', 'resume', 'details']
schema drave.r21-filtre
version 1
date 2026-12-04
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
1: # R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées
2: > **Chiffre** : 30 documents, 16 sections, plafond 6 144 jetons — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)** (citation §2 **3,3 %, 1/30**, et non 0/30), `full` **16,7 % (5/30)** avec **73,3 % (22/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **20/30 entrées `full` (66,7 %) au plafond de 6 144 jetons**.
3: > **Mesure** : JSON strict [`reports/r21-filtre-16sections.json`](r21-filtre-16sections.json) (schéma `drave.r21-filtre` v1, n = 30 par bras, 6 bras), run terminé le 2026-12-19 01:09:14 EST (`rc=0`, `work/nuit-1218/r21/filtre-16sections.done`).
4: > **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64
… [7292 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des chiffres 12 sections et recherche ciblée du pré-enregistrement

- **job_kill** `{"job_id": "bash-4334", "reason": "Recherche grep trop large, remplacée par recherche ciblée"}`

  ```
requested cancellation of job bash-4334
  ```

- **bash** `{"command": "python3 -c \"\nimport json, statistics\nd=json.load(open('reports/r21-filtre.json'))\nfor nom, items in d['details'].items():\n    n=len(items)\n    corr=sum(x['correct'] for x in items)\n    cit2=sum(x['citation']==2 for x in items)\n    cit0=sum(x['citation']==0 for x in items)\n    i … [697 caractères tronqués]`

  ```
filtre n 30 corr 28 cit2 10 cit0 0 inv 0 ref 0 jet_moy 118.1 min 118 max 119 tronq6144 0
filtre_section n 30 corr 25 cit2 0 cit0 0 inv 0 ref 2 jet_moy 492.7 min 336 max 710 tronq6144 0
bm25 n 30 corr 28 cit2 10 cit0 0 inv 0 ref 0 jet_moy 118.1 min 118 max 119 tronq6144 0
bm25_top3 n 30 corr 30 cit2 3 cit0 0 inv 0 ref 0 jet_moy 168.1 min 153 max 257 tronq6144 0
full n 30 corr 4 cit2 3 cit0 0 inv 26 ref 0 jet_moy 4823.4 min 3724 max 6144 tronq6144 3
closed_book n 30 corr 0 cit2 0 cit0 0 inv 0 ref 30 jet_moy 100.0 min 100 max 100 tronq6144 0
filtre_exact 30 bonne_phrase 30
keys filtre ['correct', 'citation', 'code_invente', 'refus', 'id', 'entree_jetons', 'filtre_exact', 'filtre_bonne_phrase', 'sortie']
sections? []
  ```

- **bash** `{"command": "ls -la work/nuit-1218/ | grep -i filtre; echo \"---\"; ls -la work/r21* 2>/dev/null; echo \"---glob---\"; find . -maxdepth 3 -iname '*filtre*' -not -path './.git/*' 2>/dev/null | head -40; echo \"---git log---\"; git log --oneline --all -- reports/r21-filtre.json work/r21-filtre 2>/dev/ … [84 caractères tronqués]`

  ```
-rwx--x--x. 1 stephane stephane  511 18 déc 23:54 lancer_r21_bruitees_apres_filtre16.sh
-rwx--x--x. 1 stephane stephane  625 18 déc 23:34 lancer_r21_filtre_16sections_apres_gist16.sh
-rw-------. 1 stephane stephane 1073 18 déc 23:34 prereg-r21-filtre-16sections.md
---
work/r21-concurrents:
total 8
drwxr-xr-x. 1 stephane stephane   36 18 déc 20:01 .
drwxr-xr-x. 1 stephane stephane 9198 18 déc 23:56 ..
-rw-------. 1 stephane stephane 6849 18 déc 20:01 preregistrement.md

work/r21-entites:
total 8
drwxr-xr-x. 1 stephane stephane   74 18 déc 19:38 .
drwxr-xr-x. 1 stephane stephane 9198 18 déc 23:56 ..
-rw-------. 1 stephane stephane 3386 18 déc 19:38 pre-registration.md
-rw-------. 1 stephane stephane 4073 18 déc 19:38 preregistrement.md

work/r21-entites-bruitees:
total 12
drwxr-xr-x. 1 stephane stephane   36 18 déc 23:46 .
drwxr-xr-x. 1 stephane stephane 9198 18 déc 23:56 ..
-rw-------. 1 stephane stephane 9380 18 déc 23:46 preregistrement.md

work/r21-gist-appris:
total 8
drwxr-xr-x. 1 stephane stephane   36 18 déc 20:05 .
drwxr-xr-x. 1 stephane stephane 9198 18 déc 23:56 ..
-rw-------. 1 stephane stephane 7432 18 déc 20:05 preregistrement.md
---glob---
./reports/v14-filtre.json
./r
… [869 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation du pré-enregistrement 12 sections et lecture des références

- **bash** `{"command": "ls -la work/memoire/ | head -40; echo \"---\"; find work -maxdepth 2 -iname '*prereg*' 2>/dev/null | sort; echo \"---\"; grep -rl \"filtre classique\" work --include='*.md' 2>/dev/null | head -15", "description": "Lister work/memoire et fichiers pré-enregistrement"}`

  ```
total 504
drwxr-xr-x. 1 stephane stephane 4310  4 déc 12:28 .
drwxr-xr-x. 1 stephane stephane 9198 18 déc 23:56 ..
-rw-r--r--. 1 stephane stephane 1277  3 déc 23:38 05b-bf16-k1-s0.json
-rw-r--r--. 1 stephane stephane 1275  3 déc 23:39 05b-bf16-k1-s1.json
-rw-r--r--. 1 stephane stephane 1272  3 déc 23:40 05b-bf16-k1-s2.json
-rw-r--r--. 1 stephane stephane 1277  3 déc 23:42 05b-bf16-k2-s0.json
-rw-r--r--. 1 stephane stephane 1271  3 déc 23:43 05b-bf16-k2-s1.json
-rw-r--r--. 1 stephane stephane 1275  3 déc 23:44 05b-bf16-k2-s2.json
-rwxr-xr-x. 1 stephane stephane  634  3 déc 23:36 05b-bf16.sh
-rw-r--r--. 1 stephane stephane 1440  4 déc 00:23 3b-gain16-k2-s0.json
-rw-r--r--. 1 stephane stephane 1438  4 déc 00:25 3b-gain16-k2-s1.json
-rw-r--r--. 1 stephane stephane 1432  4 déc 00:28 3b-gain16-k2-s2.json
-rwxr-xr-x. 1 stephane stephane  606  4 déc 00:20 3b-gain16.sh
-rw-r--r--. 1 stephane stephane 1276  3 déc 23:49 3b-gain-k2-s0.json
-rw-r--r--. 1 stephane stephane 1279  3 déc 23:52 3b-gain-k2-s1.json
-rw-r--r--. 1 stephane stephane 1274  3 déc 23:55 3b-gain-k2-s2.json
-rwxr-xr-x. 1 stephane stephane  639  3 déc 23:46 3b-gain.sh
-rw-r--r--. 1 stephane stephane 1275  3 déc 23:36 3b-k1-s0.
… [2985 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -i \"filtre\" reports/rapport-r21-gist.md | head -40; echo \"---lignes---\"; wc -l reports/rapport-r21-gist.md reports/rapport-r21-filtre-16sections.md reports/r21-filtre-ordre.json", "description": "Repérer passages filtre dans rapport gist"}`

  ```
1:# R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait
4:> **Verdict** : ✅ **la désambiguïsation est le levier, et un filtre classique la fait.** Le modèle
8:> fait coûte 11 points, la **séparation** des concurrents **90**. Un **filtre d'entités** classique
11:> (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.
17:> Qwen2.5-3B et 0,5B (bf16, greedy, 64 jetons) ; les bras du gist, de l'isolation et du filtre ;
22:> **JSON** : [`r21-gist.json`](r21-gist.json) · [`r21-analyse.json`](r21-analyse.json) · [`r21-gist-isolement.json`](r21-gist-isolement.json) · [`r21-gist-seed2.json`](r21-gist-seed2.json) · [`r21-gist-seed3.json`](r21-gist-seed3.json) · [`r21-gist-isolement-05b.json`](r21-gist-isolement-05b.json) · [`r21-filtre.json`](r21-filtre.json) · [`r21-filtre-seed2.json`](r21-filtre-seed2.json) ·
23:> [`r21-filtre-05b.json`](r21-filtre-05b.json) · [`r21-filtre-ordre.json`](r21-filtre-ordre.json) · **Outils** :
24:> [`../tools/r21_gist.py`](../tools/r21_gist.py), [`../tools/r21_analyse.py`](../tools/r21_analyse.py), [`../tools/r21_filtre.py`](../tools/r21_filtre.py).
147:### 3 quinquies. Le filt
… [1937 caractères tronqués]
  ```

- **bash** `{"command": "git show --stat --oneline 2c50496be | head -30; echo \"---\"; git show 2c50496be --name-only --format='' | head -30", "description": "Inspecter commit 12 sections R21"}`

  ```
2c50496be R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (document entier 13,3 %)
 docs/pilotage/en-cours.md                          |    6 +-
 docs/pilotage/roadmap.md                           |    2 +-
 journal/2026-12-04/README.md                       |    7 +-
 journal/2026-12-04/docs.md                         |    2 +-
 journal/2026-12-04/memoire.md                      |    8 +-
 journal/2026-12-04/mesures.md                      |    2 +-
 journal/2026-12-04/modele.md                       |    2 +-
 journal/2026-12-04/portes.md                       |    2 +-
 journal/README.md                                  |    2 +-
 journal/THEMES.md                                  |    2 +-
 .../633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md |  266 +++
 .../rapport.md                                     |   20 +-
 journal/sessions/MANIFEST.md                       |    4 +-
 reports/INDEX.md                                   |    2 +-
 reports/README.md                                  |    2 +-
 reports/r21-filtre.json                       
… [742 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des sections filtre du rapport gist et recherche du pré-enregistrement

- **read** `{"file_path": "reports/rapport-r21-gist.md", "offset": 147, "limit": 45}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md</path>
<type>file</type>
<content>
147: ### 3 quinquies. Le filtre d'entités, sans oracle (ajouté le 04/12)
148: 
149: Le gist de § 3 est **extractif** : il sait où est le fait. Un **filtre classique** ne le sait pas. Il
150: prend l'entité de la question (« sceau de la maison »), trouve ses occurrences, et **écarte** celles
151: qu'un modificateur change — avant (« ancien sceau de la maison ») ou après (« le sceau de la maison
152: voisine »). Il garde la phrase de l'entité **exacte**. Lexique de modificateurs : 14 mots avant, 8
153: après (`tools/r21_filtre.py`).
154: 
155: | bras | correct | citation §2 | code inventé | jetons d'entrée |
156: |---|---:|---:|---:|---:|
157: | `filtre` (la phrase exacte) | **0,883** | — | 0,000 | **118** |
158: | `filtre_section` (phrase exacte + dernière section) | 0,833 | — | 0,000 | 493 |
159: | `bm25` (top-1 lexical) | 0,883 | — | 0,000 | 118 |
160: | `bm25_top3` (les trois mentions, adjacentes) | **0,983** | — | 0,017 | 168 |
161: | `full` (le document entier) | 0,100 | **0,083** | 0,900 | 4 823 |
162: | `closed_book` | 0,000 | — | 0,000 | 100 |
163: 
164: *Réun
… [2264 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"r21-filtre\\|filtre\" journal/2026-12-04/ docs/pilotage/backlog/R21-memoire-travail-gist.md 2>/dev/null | head -30; echo \"---work memoire prereg---\"; ls work/memoire | grep -i 'pre\\|filtre' | head -20; echo \"---git log prereg---\"; git log --all --oneline -- '*prereg*filt … [81 caractères tronqués]`

  ```
journal/2026-12-04/README.md:48:| 12:06 | `2c50496be` | R2.1 — la désambiguïsation se joue sur la séparation des concurrents : adjacents 100 %, absents 94,4 %, séparés 4,4 % ; un filtre d'entités classique fait 93,3 % à 118 jetons sans oracle (document entier 13,3 %) |
journal/2026-12-04/README.md:49:| 12:17 | `f22fb19b4` | R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines |
journal/2026-12-04/README.md:51:| 12:25 | `5fa053e2c` | R2.1/N5-contenu — le filtre est indépendant du modèle (1,000 au 0,5B, 88,3 % au 3B) mais le contexte long fait moins de mal au petit (0,533 contre 0,100) ; le tampon du 3B sur 3 graines vaut 0,510 |
journal/2026-12-04/README.md:52:| 12:29 | `6cd2c6551` | Théorie — la mémoire de travail en trois régimes (écho, structure, filtre) ; et les mots réels sont plus lisibles que les ids : 0,818 / 0,193 contre 0,725 / 0,156 |
journal/2026-12-04/README.md:54:| 12:46 | `ccadce0ed` | Revue adverse (jour) — citation des bras du filtre retirée (non mesurable sans étiquette de section), n homogénéisés (2 et 3 graines), 14 modificateurs avant, bm25/filtre identiques 30/30, claims pé
… [3250 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-r21-filtre-16sections.md", "offset": 81, "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre-16sections.md</path>
<type>file</type>
<content>
81: | `filtre_section` | 83,3 % (25/30) | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 545,3 (334–1 419) |
82: | `bm25` | 93,3 % (28/30) | 33,3 % (10/30) | 0,0 % (0/30) | 0,0 % (0/30) | 118,1 (118–119) |
83: | `bm25_top3` | **100,0 % (30/30)** | 3,3 % (1/30) | 0,0 % (0/30) | 0,0 % (0/30) | 165,0 (153–308) |
84: | `full` | 16,7 % (5/30) | 3,3 % (1/30) | **73,3 % (22/30)** | 0,0 % (0/30) | 5 937,7 (4 847–6 144) |
85: | `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | **100,0 % (30/30)** | 100,0 (100–100) |
86: 
87: **Instrument.** `filtre_instrument` : **30/30** `phrases_exactes`, **30/30** `bonne_phrase`,
88: **précision 1,0**. Les 2 échecs de `filtre` sont des échecs de génération sur phrase extraite
89: correcte : doc01 sort `(Section 1)` et doc25 `(Vers 4ème phrase du texte) (section N)`, sans code.
90: Les 5 échecs de `filtre_section` (doc00, doc06, doc13, doc14, doc15) sortent tous la seule
91: `(section 16)`, sans code.
92: 
93: **Troncature.** `full` : **20/30 (66,7 %) à 6 144 jetons** ; les 10 entrées non tronquées vont de
94: 4 847 à 
… [4216 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche ciblée du pré-enregistrement dans Git et journaux

- **bash** `{"command": "git log --all --name-only --format='' | grep -iE 'prereg.*filtre|filtre.*prereg' | sort -u | head; echo \"---journal---\"; grep -rn -i \"pré-enregistr\\|prereg\" journal/2026-12-04/ journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/ 2>/dev/null | head -20; echo \"---log head---\"; h … [107 caractères tronqués]`

  ```
---journal---
journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md:431:Mon second choix, plus romantique et moins cher à tuer : **la profondeur du pont dhātu × V14** ([N6.7](../../reports/rapport-pont-dhatu-v14.md)). La table gelée tient — 0,511 contre 0,150, p 0,0005, sur sept textes OCR — mais la fiche nomme elle-même sa faille : deux projections **lexicales** comparées, une table écrite par son auteur. Le test qui trancherait est une table pré-enregistrée par un tiers, des mots hors lexique, un décomposeur non anglais. C'est la question « le sens a-t-il sept opérateurs ? » posée de façon falsifiable.
journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md:2497:| 11:52 | `26cde8908` | N6.7 — la table 14→7 est gelée dans un fichier et committée AVANT la mesure (pré-enregistrement ; un tiers reste à faire) | `table-pont-dhatu-v14.json`, `table-pont-dhatu-v14.meta.json` |
journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md:2885:7. **Prochaine action** : reconstruire l'artefact avec des clés propres et rejouer (~0,35 attendu) ; puis pré-enregistrement par un tiers et élargissement des listes FR.
journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/dige
… [1959 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,50p' work/memoire/r21-filtre.log | head -50; echo \"---seed2---\"; head -12 work/memoire/r21-filtre-seed2.log; echo \"---ordre json---\"; cat reports/r21-filtre-ordre.json", "description": "Lire en-têtes logs filtre et JSON ordre"}`

  ```
Loading weights:   0%|          | 0/434 [00:00<?, ?it/s]Loading weights:   6%|▌         | 27/434 [00:00<00:01, 257.05it/s]Loading weights:  12%|█▏        | 53/434 [00:00<00:01, 258.40it/s]Loading weights:  20%|██        | 87/434 [00:00<00:01, 290.62it/s]Loading weights:  27%|██▋       | 117/434 [00:00<00:01, 289.85it/s]Loading weights:  34%|███▍      | 148/434 [00:00<00:00, 288.75it/s]Loading weights:  41%|████      | 179/434 [00:00<00:00, 294.91it/s]Loading weights:  48%|████▊     | 209/434 [00:00<00:00, 279.88it/s]Loading weights:  56%|█████▌    | 242/434 [00:00<00:00, 283.86it/s]Loading weights:  63%|██████▎   | 275/434 [00:00<00:00, 297.35it/s]Loading weights:  70%|███████   | 305/434 [00:01<00:00, 278.24it/s]Loading weights:  78%|███████▊  | 337/434 [00:01<00:00, 289.98it/s]Loading weights:  85%|████████▍ | 367/434 [00:01<00:00, 272.24it/s]Loading weights:  92%|█████████▏| 398/434 [00:01<00:00, 278.87it/s]Loading weights:  98%|█████████▊| 427/434 [00:01<00:00, 271.93it/s]Loading weights: 100%|██████████| 434/434 [00:01<00:00, 283.47it/s]
modèle chargé · 30 documents · bras ['filtre', 'filtre_section', 'bm25', 'bm25_top3', 'full', 'closed_book']
  5/30 documents

… [2536 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nfor f in ['reports/r21-filtre.json','reports/r21-filtre-seed2.json']:\n    d=json.load(open(f))\n    print(f, d.get('date'))\n    for k,v in d['resume'].items():\n        if k!='filtre_instrument': print(' ',k,v.get('n'),v.get('correct'),v.get('citation_2'),v … [405 caractères tronqués]`

  ```
reports/r21-filtre.json 2026-12-04
  filtre 30 0.9333 0.3333 0.0 0.0 118.1
  filtre_section 30 0.8333 0.0 0.0 0.0667 492.7
  bm25 30 0.9333 0.3333 0.0 0.0 118.1
  bm25_top3 30 1.0 0.1 0.0 0.0 168.1
  full 30 0.1333 0.1 0.8667 0.0 4823.4
  closed_book 30 0.0 0.0 0.0 1.0 100.0
  tronq full 3
  filtre sorties/correct fails: [('doc01', '(Section 1)'), ('doc25', '(Vers 4ème phrase du texte) (section N)')]
reports/r21-filtre-seed2.json 2026-12-04
  filtre 30 0.8333 0.4333 0.0 0.0 118.1
  filtre_section 30 0.8333 0.0 0.0 0.1333 492.7
  bm25 30 0.8333 0.4333 0.0 0.0 118.1
  bm25_top3 30 0.9667 0.0333 0.0333 0.0 168.3
  full 30 0.0667 0.0667 0.9333 0.0 4823.6
  closed_book 30 0.0 0.0 0.0 1.0 100.0
  tronq full 3
  filtre sorties/correct fails: [('doc04', '(Zone 3, section 10)'), ('doc11', '(Vers 5ème phrase du texte) (section N)'), ('doc12', '(Section 1)'), ('doc18', '(Résumé) (section 2)'), ('doc22', '(Zone de sécurité 4)(section 3)')]
  ```

### 🤖 Assistant

⏵ Vérification du pré-enregistrement 12 sections et lecture du récit du 4 décembre

- **bash** `{"command": "sed -n '55,72p' journal/2026-12-04/memoire.md; echo \"---git f22---\"; git show --stat --oneline f22fb19b4 | head -20; echo \"---files r21-filtre in git---\"; git log --all --name-only --format='' | grep -i 'r21.*filtre\\|filtre.*prereg' | sort -u | head -20", "description": "Lire récit … [34 caractères tronqués]`

  ```
c'est l'article, pas le thème. Le premier passage donnait −17 : la standardisation du test était
apprise sur le test — corrigée, elle vient de l'entraînement.

**R2.1 — le filtre d'entités.** Le modèle résout quand les concurrents sont **adjacents** (100 %) ou
**absents** (94,4 %), pas quand du texte les **sépare** (4,4 %). Un filtre classique (23 modificateurs)
retrouve **30/30** la phrase exacte et rend **88,3 %** (3B, 60 documents) et **1,000** (0,5B) à
**118 jetons**, sans oracle.

**N5-contenu — la taille et la représentation portent le contenu.** Le 3B lit 0,977 / 0,281 contre
0,725 / 0,156 ; les mots réels 0,818 / 0,193 contre les ids. La théorie des trois régimes (écho,
structure, filtre) est dans [`docs/theorie/memoire-de-travail.md`](../../docs/theorie/memoire-de-travail.md).
<!-- /notes -->
---git f22---
f22fb19b4 R2.1 (réplication du filtre) — 60 documents : filtre 88,3 %, bm25_top3 98,3 %, document entier 10,0 % ; instrument 30/30 sur les deux graines
 docs/pilotage/en-cours.md                          |    6 +-
 docs/pilotage/roadmap.md                           |    2 +-
 journal/2026-12-04/README.md                       |    7 +-
 journal/2026-12-04/docs.md        
… [1081 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -i \"pré-enregistr\\|prereg\" reports/rapport-r21-gist.md docs/pilotage/backlog/R21-memoire-travail-gist.md 2>/dev/null | head -15; echo \"---index---\"; grep -n \"r21-filtre\" reports/INDEX.md reports/README.md 2>/dev/null | head -20; echo \"---work filtre files---\"; find wor … [120 caractères tronqués]`

  ```
---index---
reports/INDEX.md:1008:| [rapport-r21-filtre-16sections.md](rapport-r21-filtre-16sections.md) | R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées |
reports/README.md:113:- **18/12** — N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md)  ; N4.12 [`rapport-n4-12-robustesse.md`](rapport-n4-12-robustesse.md)  · [`rapport-n4-13-diacritiques.md`](rapport-n4-13-diacritiques.md)  · [`rapport-n4-14-seed2.md`](rapport-n4-14-seed2.md)  · [`rapport-n4-15-multiseed.md`](rapport-n4-15-multiseed.md)  · [`rapport-n4-16-diacritiques-ile.md`](rapport-n4-16-diacritiques-ile.md)  · [`rapport-n4-17-multiseed.md`](rapport-n4-17-multiseed.md)  · [`rapport-n4-18-variante-1354.md`](rapport-n4-18-variante-1354.md)  · [`rapport-n1-decodage-beam.md`](rapport-n1-decodage-beam.md)  · [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md)  · [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md)  ; N1 rôles [`rapport-n1-decodage-roles.md`](rapport-n1-decodage-roles.md)  · [`rapport-n1-decodage-souschaines.md`](rapport-n1-decodage-souschaines.md)  ; A6.2 [`rapport-a6.2-routage-appris.md`](
… [2787 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\n# sorties stats for citation for all arms\nfor nom,items in d['details'].items():\n    from collections import Counter\n    c=Counter(x['citation'] for x in items)\n    print(nom, 'citation counts', dict(sorted(c. … [894 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<string>", line 8, in <module>
    print(nom, 'citation counts', dict(sorted(c.items())))
                                       ~~~~~~^^^^^^^^^^^
TypeError: '<' not supported between instances of 'NoneType' and 'int'
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Extraction des détails de sorties, citations et troncature

- **bash** `{"command": "python3 -c \"\nimport json\nfrom collections import Counter\nd=json.load(open('reports/r21-filtre.json'))\nfor nom,items in d['details'].items():\n    c=Counter(str(x['citation']) for x in items)\n    print(nom, 'citation counts', dict(sorted(c.items())))\nfull=d['details']['full']\ntr= … [809 caractères tronqués]`

  ```
filtre citation counts {'1': 19, '2': 10, 'None': 1}
filtre_section citation counts {'1': 12, '12': 18}
bm25 citation counts {'1': 19, '2': 10, 'None': 1}
bm25_top3 citation counts {'1': 26, '2': 3, '3': 1}
full citation counts {'2': 3, '3': 11, '4': 1, '5': 3, '7': 9, 'None': 3}
closed_book citation counts {'4': 30}
full tronques 3 ['doc07', 'doc25', 'doc26']
full bons [('doc09', 4523, False), ('doc14', 4958, False), ('doc19', 4992, False), ('doc28', 5174, False)]
full non tronq range 3724 6102
filtre_section fails [('doc00', False, False, '(section 12)'), ('doc02', False, False, '(section 12)'), ('doc06', False, False, '(section 1)'), ('doc09', False, False, '(section 12)'), ('doc10', False, False, '(section 1)')]
closed sorties [('(inconnu) (section 4)', 30)]
filtre sorties citation [('MA-279 (section 1)', 1), ('(Section 1)', 1), ('Le code du sceau de la maison est PE-382. (section 2)', 1), ('PH-725 (section 1)', 1)]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\nprint('sections? none in device, default 12? check tools/r21_filtre.py args')\n\" ; grep -n \"add_argument\\|default=\" tools/r21_filtre.py | head -30; echo \"---ordre---\"; git log --oneline --all -- work/r21-fil … [190 caractères tronqués]`

  ```
sections? none in device, default 12? check tools/r21_filtre.py args
143:    ap.add_argument("--modele", default=MODELE_DEFAUT)
144:    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
145:    ap.add_argument("--documents", type=int, default=30)
146:    ap.add_argument("--sections", type=int, default=12)
147:    ap.add_argument("--conditions", default="filtre,filtre_section,bm25,bm25_top3,full,closed_book")
148:    ap.add_argument("--jetons", type=int, default=64)
149:    ap.add_argument("--max-entree", type=int, default=6144)
150:    ap.add_argument("--graine", type=int, default=20261203)
151:    ap.add_argument("--json", default=str(RACINE / "reports/r21-filtre.json"))
---ordre---
---gitignore work---
.gitignore:27:work/	work/memoire/r21-filtre.log
  ```

### 🤖 Assistant

⏵ Inspection du dispositif du script et recherche du protocole d'origine

- **bash** `{"command": "grep -n \"MODELE_DEFAUT\\|bfloat16\\|do_sample\\|max_new_tokens\\|\\[:, -a.max_entree\\|def noter\\|CONSIGNE\\|torch_dtype\" tools/r21_filtre.py | head -30; echo \"---modele---\"; python3 -c \"import json;d=json.load(open('reports/r21-filtre.json'));print(d['dispositif']['modele']);prin … [147 caractères tronqués]`

  ```
45:from tools.r21_gist import (CONSIGNE, QUESTION, construire_document, paragraphes)  # noqa: E402
47:MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
132:def noter(sortie: str, doc: dict) -> dict:
143:    ap.add_argument("--modele", default=MODELE_DEFAUT)
164:        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
183:            messages = [{"role": "system", "content": CONSIGNE},
186:            ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
187:            att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
189:                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
190:                                         do_sample=False,
---modele---
/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1
{'documents': 30, 'sections': 12, 'entite': 'sceau de la maison', 'graine': 20261203}
  ```

- **bash** `{"command": "grep -n -i \"filtre.*pré\\|pré.*filtre\\|r21_filtre\\|projet.*filtre\\|protocole.*filtre\" journal/sessions/633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md | head -20; echo \"---sed around filtre---\"; grep -n \"filtre d'entités\\|filtre classique\\|sceau de la maison\" journal/sessions/ … [129 caractères tronqués]`

  ```
8024:- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"r21_filtre.py — R2.1 : un filtre d'entités CLASSIQUE bat-il le contexte long, sans oracle ?\n\nLA QUESTION. La fiche R2.1 a montré que le gist gagne parce qu'il **retire les entités\nconcurrentes** — mais son gist est **extractif et sait où est le fait** (l … [10629 caractères tronqués]`
8027:<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r21_filtre.py</path>
8034:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport sys, random, pathlib\nsys.path.insert(0,'.')\nimport tools.r21_filtre as f\nfrom tools.r21_gist import paragraphes, construire_document, QUESTION\nrng = random.Random(20261203)\nparas = paragraphes(pathlib … [413 caractères tronqués]`
8054:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PYEOF'\nimport pathlib\np = pathlib.Path('tools/r21_filtre.py')\ns = p.read_text()\ns = s.replace('''def bm25(doc: dict, question: str) -> str:''',\n'''def bm25_scores(doc: dict, question: str):\n    corpus = [p for sect … [3094 caractères tronqués]`
8063:- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/Git
… [7545 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' work/nuit-1218/prereg-r21-filtre-16sections.md", "description": "Lire pré-enregistrement 16 sections voisin"}`

  ```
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

### 🤖 Assistant

⏵ Vérification des contrôles, refus et chronologie du correctif

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\nfs=d['details']['filtre_section']\nprint('refus', [(x['id'],x['sortie']) for x in fs if x['refus']])\nprint('fails', [(x['id'],x['sortie']) for x in fs if not x['correct']])\nfull=d['details']['full']\nprint('full … [390 caractères tronqués]`

  ```
refus [('doc20', 'Le code du sceau de la maison est RD-772 (section 1) (section 12 inconnue)'), ('doc22', 'Le code du sceau de la maison est LC-956 (section 1) (section 12 inconnu)')]
fails [('doc00', '(section 12)'), ('doc02', '(section 12)'), ('doc06', '(section 1)'), ('doc09', '(section 12)'), ('doc10', '(section 1)')]
full inv+corr sums 26 4 0
tronq outputs [('doc07', False, True, 'Selon le document, le code du sceau de la maison v'), ('doc25', False, True, "Selon le document, le code de l'ancien sceau de la"), ('doc26', False, True, 'Selon le texte, le code du sceau de la maison est ')]
instrument resume {'phrases_exactes': 30, 'bonne_phrase': 30, 'n': 30, 'precision': 1.0}
  ```

- **bash** `{"command": "git show --stat --oneline a5d94df3f | head -25; echo \"---r21-filtre.json log---\"; git log --oneline -- reports/r21-filtre.json; echo \"---report absent---\"; git log --all --oneline -- reports/rapport-r21-filtre.md | head -5; ls reports/rapport-r21-filtre.md 2>&1; echo \"---docstring- … [107 caractères tronqués]`

  ```
a5d94df3f R2.1 — le filtre est invariant à l'ordre : fait déplacé en dernière section, il le retrouve 30/30 (première mention 0/30, bm25 3/30) ; l'élision « L'ancien » corrigée
 docs/pilotage/en-cours.md                          |  4 +-
 journal/2026-12-04/README.md                       |  9 +-
 journal/2026-12-04/docs.md                         |  4 +-
 journal/2026-12-04/memoire.md                      |  4 +-
 journal/2026-12-04/mesures.md                      |  9 +-
 journal/2026-12-04/modele.md                       |  4 +-
 journal/2026-12-04/portes.md                       |  4 +-
 journal/README.md                                  |  4 +-
 .../rapport.md                                     | 24 ++++--
 .../633dfc38-d48d-4cdb-8719-4d05b1441f30/digest.md | 99 ++++++++++++++++++++++
 .../rapport.md                                     | 19 +++--
 journal/sessions/MANIFEST.md                       |  4 +-
 reports/r21-filtre-ordre.json                      | 20 +++++
 reports/rapport-r21-gist.md                        | 10 ++-
 tools/r21_filtre.py                                |  6 +-
 15 files changed, 186 insertions(+), 38 deletions(-)
---r21-filtre.json log---
2c50496be R2
… [2358 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nfor f in ['reports/r21-filtre.json','reports/r21-filtre-seed2.json']:\n    d=json.load(open(f))\n    print(f)\n    for k,v in d['dispositif'].items():\n        if k not in ('modele','pre','post'): print(' ',k,v)\n    for k,v in d['resume'].items():\n        i … [189 caractères tronqués]`

  ```
reports/r21-filtre.json
  documents 30
  sections 12
  entite sceau de la maison
  graine 20261203
  filtre {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.0667, 'entree_jetons_moyen': 492.7}
  bm25 {'n': 30, 'correct': 0.9333, 'citation_2': 0.3333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  bm25_top3 {'n': 30, 'correct': 1.0, 'citation_2': 0.1, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 168.1}
  full {'n': 30, 'correct': 0.1333, 'citation_2': 0.1, 'code_invente': 0.8667, 'refus': 0.0, 'entree_jetons_moyen': 4823.4}
  closed_book {'n': 30, 'correct': 0.0, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 1.0, 'entree_jetons_moyen': 100.0}
reports/r21-filtre-seed2.json
  documents 30
  sections 12
  entite sceau de la maison
  graine 20261204
  filtre {'n': 30, 'correct': 0.8333, 'citation_2': 0.4333, 'code_invente': 0.0, 'refus': 0.0, 'entree_jetons_moyen': 118.1}
  filtre_section {'n': 30, 'correct': 0.8333, 'citation_2': 0.0, 'code_invente': 0.0, 'refus': 0.1333, 'entree_jetons_mo
… [517 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Dernière vérification ciblée du pré-enregistrement et des artefacts

- **bash** `{"command": "find work -iname '*prereg*' -o -iname '*pre-reg*' 2>/dev/null | grep -i -E 'filtre|r21' | sort; echo \"---nuit r21---\"; ls -la work/nuit-1218/r21 2>/dev/null | head -20; echo \"---md work maxdepth2---\"; find work -maxdepth 2 -iname '*.md' -print0 2>/dev/null | xargs -0 grep -l \"r21-f … [98 caractères tronqués]`

  ```
work/nuit-1218/prereg-r21-16sections-6k.md
work/nuit-1218/prereg-r21-32sections-8k.md
work/nuit-1218/prereg-r21-32sections.md
work/nuit-1218/prereg-r21-filtre-16sections.md
work/nuit-1218/prereg-r21-gist-appris-long.md
work/r21-concurrents/preregistrement.md
work/r21-entites-bruitees/preregistrement.md
work/r21-entites/pre-registration.md
work/r21-entites/preregistrement.md
work/r21-gist-appris/preregistrement.md
---nuit r21---
total 80
drwxr-xr-x. 1 stephane stephane  682 19 déc 01:12 .
drwxr-xr-x. 1 stephane stephane 2256 19 déc 01:34 ..
-rw-r--r--. 1 stephane stephane   29 18 déc 21:10 concurrents.done
-rw-r--r--. 1 stephane stephane 1859 18 déc 21:10 concurrents.log
-rw-r--r--. 1 stephane stephane   29 19 déc 01:12 entites-bruitees.done
-rw-r--r--. 1 stephane stephane 1944 19 déc 01:12 entites-bruitees.log
-rw-r--r--. 1 stephane stephane   29 18 déc 20:51 entites.done
-rw-r--r--. 1 stephane stephane 1789 18 déc 20:51 entites.log
-rw-r--r--. 1 stephane stephane   29 19 déc 01:09 filtre-16sections.done
-rw-r--r--. 1 stephane stephane 1828 19 déc 01:09 filtre-16sections.log
-rw-r--r--. 1 stephane stephane   29 19 déc 01:00 gist-16sections.done
-rw-r--r--. 1 stephane stephane 1801 
… [599 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\n# compare sorties 12 vs 16 if exists\nd16=json.load(open('reports/r21-filtre-16sections.json'))\nfor nom in d['details']:\n    a=d['details'][nom]; b=d16['details'][nom]\n    same=sum(x['sortie']==y['sortie'] for  … [136 caractères tronqués]`

  ```
filtre sorties identiques 12 vs 16: 30 /30
filtre_section sorties identiques 12 vs 16: 1 /30
bm25 sorties identiques 12 vs 16: 30 /30
bm25_top3 sorties identiques 12 vs 16: 23 /30
full sorties identiques 12 vs 16: 2 /30
closed_book sorties identiques 12 vs 16: 30 /30
  ```

### 🤖 Assistant

⏵ Lecture des métriques du script avant rédaction de la fiche

- **bash** `{"command": "sed -n '126,142p' tools/r21_filtre.py; echo \"---model---\"; sed -n '45,52p' tools/r21_filtre.py; echo \"---run lines---\"; sed -n '158,196p' tools/r21_filtre.py", "description": "Lire définitions métriques et inférence"}`

  ```
"""Les n meilleures phrases, dans l'ordre du document (le lecteur doit désambiguïser)."""
    corpus, scores = bm25_scores(doc, question)
    idx = sorted(sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:n])
    return " ".join(corpus[i] for i in idx)


def noter(sortie: str, doc: dict) -> dict:
    vrai = doc["fait"]
    codes = re.findall(r"\b[A-Z]{2}-\d{3}\b", sortie)
    m = re.search(r"section\s*(\d+)", sortie, re.I)
    return {"correct": vrai in sortie, "citation": int(m.group(1)) if m else None,
            "code_invente": any(c != vrai for c in codes),
            "refus": "inconnu" in sortie.lower()}


def main() -> int:
    ap = argparse.ArgumentParser()
---model---
from tools.r21_gist import (CONSIGNE, QUESTION, construire_document, paragraphes)  # noqa: E402

MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
                 "models--Qwen--Qwen2.5-3B-Instruct/snapshots/"
                 "aa8e72537993ba99e69dfaafa59ed015b17504d1")

ENTITE = ("sceau", "de", "la", "maison")
PRE = {"ancien", "ancienne", "vieux", "vieille", "nouveau", "nouvelle", "premier", "première",
---run lines---
    paras = paragraphes(pathlib.Path(a.corpus))
    docs = [c
… [2291 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du correctif d'élision pour qualifier la fiabilité du JSON

- **bash** `{"command": "git show a5d94df3f -- tools/r21_filtre.py | head -60", "description": "Voir le diff du correctif d'élision"}`

  ```
commit a5d94df3ffe8be7cebf361be487d4872c2dee7ed
Author: Stéphane <stephane@localhost>
Date:   Fri Dec 4 12:50:31 2026 -0500

    R2.1 — le filtre est invariant à l'ordre : fait déplacé en dernière section, il le retrouve 30/30 (première mention 0/30, bm25 3/30) ; l'élision « L'ancien » corrigée
    
    Le contrôle d'ordre a trouvé un bug : « L'ancien » est un seul jeton pour la regex et passait pour exact. Corrigé, le filtre exclut le modificateur antéposé élidé et retrouve le fait quel que soit l'ordre.

diff --git a/tools/r21_filtre.py b/tools/r21_filtre.py
index 881d3c729..7436d3f87 100644
--- a/tools/r21_filtre.py
+++ b/tools/r21_filtre.py
@@ -71,7 +71,11 @@ def mentions(phrase: str) -> list[tuple[int, bool]]:
             continue
         avant = m[i - 1] if i > 0 else ""
         apres = m[i + len(ENTITE)] if i + len(ENTITE) < len(m) else ""
-        out.append((i, avant not in PRE and apres not in POST))
+        # L'ÉLISION : « L'ancien » est un seul jeton pour la regex (`l'ancien`) ; il faut lire le
+        # suffixe, sinon le modificateur antéposé passe pour exact (bug trouvé le 04/12 par le
+        # contrôle d'ordre : le fait déplacé en dernière section, le filtre c
… [162 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nd=json.load(open('reports/r21-filtre.json'))\n# check doc with ancien? Look at sortie for filtre_section refus and filtre errors, plus full non-tronq failed?\nfs=d['details']['filtre']\nprint('filtre fails', [(x['id'],x['sortie'],x['filtre_exact'],x['filtre_b … [190 caractères tronqués]`

  ```
filtre fails [('doc01', '(Section 1)', True, True), ('doc25', '(Vers 4ème phrase du texte) (section N)', True, True)]
filtre citation2 ids ['doc02', 'doc05', 'doc08', 'doc10', 'doc11', 'doc13', 'doc21', 'doc26', 'doc27', 'doc28']
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche reconstituée reports/rapport-r21-filtre.md

- **write** `{"file_path": "reports/rapport-r21-filtre.md", "content": "# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées\n> **Fiche reconstituée le 2026-12-19 depuis `reports/r21-filtre.json`** (l'original 12 sections n'avait pas été rédigé ; aucu … [20726 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-filtre.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation des chiffres, des liens et de l'état Git

- **bash** `{"command": "sed -n '1,12p' reports/rapport-r21-filtre.md; echo \"---lines---\"; wc -l reports/rapport-r21-filtre.md; echo \"---status---\"; git status --short; echo \"---log report---\"; git log --oneline -- reports/rapport-r21-filtre.md | head -3", "description": "Vérifier en-tête, taille et état  … [5 caractères tronqués]`

  ```
# R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées
> **Fiche reconstituée le 2026-12-19 depuis `reports/r21-filtre.json`** (l'original 12 sections n'avait pas été rédigé ; aucun JSON ni outil modifié).
> **Chiffre** : 30 documents, 12 sections, graine 20261203 — `filtre` **93,3 % (28/30)** (citation §2 33,3 %, 118,1 jetons), `filtre_section` **83,3 % (25/30)**, `bm25` **93,3 % (28/30)**, `bm25_top3` **100,0 % (30/30)**, `full` **13,3 % (4/30)** avec **86,7 % (26/30) de codes inventés**, `closed_book` **0,0 % (0/30)** et **100,0 % (30/30) refus** ; instrument `filtre` **30/30** phrases exactes et **précision 1,0** ; **3/30 entrées `full` (10,0 %) à 6 144 jetons**.
> **Mesure** : JSON strict [`reports/r21-filtre.json`](r21-filtre.json) (schéma `drave.r21-filtre` v1, `date` 2026-12-04, n = 30 par bras, 6 bras), commit `2c50496be` ; log `work/memoire/r21-filtre.log` (hors Git).
> **Dispositif** : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), bf16, greedy (`do_sample=False`), 64 jetons de sortie, 30 documents synthétiques français à 12 sections (`data/corpus_fr_litterature.txt`), entité « 
… [2616 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, re, pathlib\nrep=pathlib.Path('reports/rapport-r21-filtre.md').read_text()\nd=json.load(open('reports/r21-filtre.json'))\n# expected snippets from JSON\nfor nom,v in d['resume'].items():\n    if nom=='filtre_instrument':\n        assert '30/30' in rep and  … [807 caractères tronqués]`

  ```
liens OK; taux principaux présents
filtre==bm25 sorties: 30 /30
full tronq ids: ['doc07', 'doc25', 'doc26']
  ```

### 🤖 Assistant

⏵ Transmission du résultat au parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche R21 filtre 12 sections reconstituée dans reports/rapport-r21-filtre.md (seul fichier créé, aucun fichier existant modifié, aucun commit, pas de git add).\n\n1. fait — fiche créée depuis reports/r21-filtre.json : filtre 93,3 % (28 … [2499 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche reconstituée, validée et transmise au parent

1. fait — `reports/rapport-r21-filtre.md` créée depuis le JSON : filtre 93,3 % (28/30), filtre_section 83,3 %, bm25 93,3 %, bm25_top3 100 %, full 13,3 % (26/30 inventés), closed_book 0 % (30/30 refus), 3/30 full tronqués.
2. fichiers — seul fichier créé : `reports/rapport-r21-filtre.md` ; sources : `reports/r21-filtre.json`, `reports/rapport-r21-filtre-16sections.md`, `reports/rapport-r21-gist.md`, `reports/r21-filtre-ordre.json`, `tools/r21_filtre.py` ; aucun fichier existant modifié.
3. mesure — validation Python des taux JSON, liens relatifs et égalité filtre/bm25 (30/30) : OK ; `wc -l` = 249 ; `git status --short` = `?? reports/rapport-r21-filtre.md`.
4. contrôle négatif — `closed_book` 0/30 exact, 30/30 refus « (inconnu) (section 4) » ; `full` 26/30 codes inventés pour 4/30 exacts ; `filtre_section` 5/30 sans code ; 2 refus faux positifs sur bon code.
5. ce qui pourrait le rendre faux — filtre/bm25 identiques 30/30 ; `citation_2` devinée ; compteur refus artificiel ; JSON antérieur au correctif d'élision `a5d94df3f` ; troncature inférée de `entree_jetons == 6144` ; une seule graine ; banc synthétique n = 30 ; pas de pré-enregistrement 12 sections.
6. limites — non testés : documents réels, autres entités/questions/modèles/langues/lexiques, n > 30, tests statistiques, 32 sections, citation des bras sans étiquette ; reconstitution sans nouveau run.
7. prochaine action — rejouer `tools/r21_filtre.py` corrigé sur les deux graines, ajouter un drapeau troncature, corriger le compteur refus, étiqueter ou retirer `citation_2`, séparer filtre vs bm25, pré-enregistrer avant run.
8. diff d'état — ligne pour en-cours : « R2.1 : fiche 12 sections reports/rapport-r21-filtre.md reconstituée le 2026-12-19 depuis reports/r21-filtre.json (filtre 93,3 %, bm25_top3 100 %, full 13,3 %, 3/30 tronqués) ; aucun fichier existant modifié ; pré-enregistrement 12 sections introuvable. »
9. commit — aucun.
10. blocage — aucun (pré-enregistrement 12 sections introuvable, documenté dans la fiche).

