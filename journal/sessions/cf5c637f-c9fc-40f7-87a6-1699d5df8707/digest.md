# Session DSH — relecture

- identifiant : `cf5c637f-c9fc-40f7-87a6-1699d5df8707`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 01:04:39
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat **N2 142 M, graines 1–5 (n=5)** à partir des mesures `work/nuit-1218/n2/mesure-142m_seed{2,3,4,5}.json` et `courbe-142m_seed{2,3,4,5}.json`, de la référence seed 1 (`reports/rapport-n2-porte-propre-142m.md` ou `work/nuit-1218/prereg-n2-seeds23.md` : val 2,6835 / test 2,7368, courbe 128/256/512/1024 = 2,8610/2,7666/2,7323/2,6835), et des pré-enregistrements `work/nuit-1218/prereg-n2-seeds23.md` + `prereg-n2-seeds45.md` (à référencer sans réécrire). Faits : seed2 2,6920/2,7443 ; seed3 2,6840/test à lire ; seed4 2,6834/2,7390 ; seed5 2,6889/2,7331 ; toutes < 2,5 ? non ; contrôles déterminisme/permutation/test>val/corpus. Calcule moyenne, écart-type échantillon, min/max pour val, test et courbe L128–L1024 sur n=5, le verdict descriptif (seuil scientifique <2,5 non atteint ; variabilité inter-graines), les contrôles et limites (corpus 3,24 Mo, un lr/archi, anciennes seeds CUDA, pas de graine négative etc.). Construis `reports/rapport-n2-seeds-n5.md` + `reports/n2-seeds-n5.json` (strict, `allow_nan=False`) ; fiche 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n2-seeds-n5.md` et `reports/n2-seeds-n5.json`.

LIVRABLE : fiche + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inventaire des mesures N2 142M et pré-enregistrements

- **bash** `{"command": "ls -la work/nuit-1218/n2/ 2>/dev/null | head -40; echo '---'; ls -la reports/rapport-n2-porte-propre-142m.md work/nuit-1218/prereg-n2-seeds23.md work/nuit-1218/prereg-n2-seeds45.md 2>&1", "description": "List N2 measurement and prereg files"}`

  ```
total 4435900
drwxr-xr-x. 1 stephane stephane      1430 19 déc 01:03 .
drwxr-xr-x. 1 stephane stephane      2220 19 déc 01:03 ..
-rw-r--r--. 1 stephane stephane      9682 18 déc 20:25 142m_seed2.log
-rw-r--r--. 1 stephane stephane 567761628 18 déc 20:25 142m_seed2_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567786040 18 déc 20:25 142m_seed2_rope_8k.pt
-rw-r--r--. 1 stephane stephane       535 18 déc 20:25 142m_seed2_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane      9682 18 déc 21:57 142m_seed3.log
-rw-r--r--. 1 stephane stephane 567761628 18 déc 21:57 142m_seed3_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567786040 18 déc 21:57 142m_seed3_rope_8k.pt
-rw-r--r--. 1 stephane stephane       535 18 déc 21:57 142m_seed3_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane      9683 19 déc 00:29 142m_seed4.log
-rw-r--r--. 1 stephane stephane 567761628 19 déc 00:29 142m_seed4_rope_8k.drvm
-rw-r--r--. 1 stephane stephane 567786040 19 déc 00:29 142m_seed4_rope_8k.pt
-rw-r--r--. 1 stephane stephane       536 19 déc 00:29 142m_seed4_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane      9687 19 déc 01:02 142m_seed5.log
-rw-r--r--. 1 stephane stephane 567761628 19 déc 01:02 142m_seed5_rope_8k.drv
… [1939 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, glob, os\nfor f in sorted(glob.glob('work/nuit-1218/n2/mesure-142m_seed*.json')+glob.glob('work/nuit-1218/n2/courbe-142m_seed*.json')):\n    try:\n        d=json.load(open(f))\n        print('==',os.path.basename(f), type(d).__name__, (list(d.keys()) if i … [151 caractères tronqués]`

  ```
== courbe-142m_seed2.json dict ['fichier', 'val', 'positions', 'L128', 'L256', 'L512', 'L1024']
== courbe-142m_seed3.json dict ['fichier', 'val', 'positions', 'L128', 'L256', 'L512', 'L1024']
== courbe-142m_seed4.json dict ['fichier', 'val', 'positions', 'L128', 'L256', 'L512', 'L1024']
== courbe-142m_seed5.json dict ['fichier', 'val', 'positions', 'L128', 'L256', 'L512', 'L1024']
== mesure-142m_seed2.json dict ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'reference_active', 'archive', 'checkpoint', 'corpus', 'metre', 'mesures', 'durees_s', 'controles', 'seuils', 'verdict', 'limites']
== mesure-142m_seed3.json dict ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'reference_active', 'archive', 'checkpoint', 'corpus', 'metre', 'mesures', 'durees_s', 'controles', 'seuils', 'verdict', 'limites']
== mesure-142m_seed4.json dict ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'reference_active', 'archive', 'checkpoint', 'corpus', 'metre', 'mesures', 'durees_s', 'controles', 'seuils', 'verdict', 'limites']
== mesure-142m_seed5.json dict ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'reference_active', 'archive', 'checkpoi
… [91 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Localisation du pré-enregistrement seeds 2–3 et lecture ciblée des mesures

- **bash** `{"command": "find work/nuit-1218 -maxdepth 2 -name '*prereg*' -o -name '*142m*' | head -30; echo '---'; ls work/nuit-1218 | head -40", "description": "Find preregistration files for N2 seeds"}`

  ```
work/nuit-1218/prereg-n2-seeds.md
work/nuit-1218/prereg-n1-40k-48k.md
work/nuit-1218/n2/142m_seed2.log
work/nuit-1218/n2/142m_seed2_rope_8k.pt
work/nuit-1218/n2/142m_seed2_rope_8k.drvm
work/nuit-1218/n2/142m_seed2_rope_8k.pt.json
work/nuit-1218/n2/mesure-142m_seed2.log
work/nuit-1218/n2/mesure-142m_seed2.json
work/nuit-1218/n2/courbe-142m_seed2.log
work/nuit-1218/n2/courbe-142m_seed2.json
work/nuit-1218/n2/142m_seed3.log
work/nuit-1218/n2/142m_seed3_rope_8k.pt
work/nuit-1218/n2/142m_seed3_rope_8k.drvm
work/nuit-1218/n2/142m_seed3_rope_8k.pt.json
work/nuit-1218/n2/mesure-142m_seed3.log
work/nuit-1218/n2/mesure-142m_seed3.json
work/nuit-1218/n2/courbe-142m_seed3.log
work/nuit-1218/n2/courbe-142m_seed3.json
work/nuit-1218/n2/142m_seed4.log
work/nuit-1218/n2/142m_seed5.log
work/nuit-1218/n2/142m_seed4_rope_8k.pt
work/nuit-1218/n2/142m_seed4_rope_8k.drvm
work/nuit-1218/n2/142m_seed4_rope_8k.pt.json
work/nuit-1218/n2/mesure-142m_seed4.log
work/nuit-1218/n2/mesure-142m_seed4.json
work/nuit-1218/n2/courbe-142m_seed4.log
work/nuit-1218/n2/courbe-142m_seed4.json
work/nuit-1218/n2/142m_seed5_rope_8k.pt
work/nuit-1218/n2/142m_seed5_rope_8k.drvm
work/nuit-1218/n2/142m_seed5_rope_8k.pt.json
---

… [990 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor s in [2,3,4,5]:\n    d=json.load(open(f'work/nuit-1218/n2/mesure-142m_seed{s}.json'))\n    print('=== seed',s,'===')\n    for k in ['porte','version','date_utc','duree_s','mode','commande','reference_active','archive','checkpoint','corpus','metre','me … [398 caractères tronqués]`

  ```
=== seed 2 ===
porte : "porte-n2"
version : 2
date_utc : "2026-12-19T01:26:46+00:00"
duree_s : 55.9
mode : "mesure"
commande : "tools/porte-n2.sh work/nuit-1218/n2/142m_seed2_rope_8k.pt --mode mesure --json work/nuit-1218/n2/mesure-142m_seed2.json"
reference_active : {"nom": "active", "pt": "work/n2-clean-nuit/142m_rope_8k.pt", "sha256": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f", "octets": 567785178, "parametres": 141935400, "window": 512, "positions": "rope", "corpus": "data/corpus_propre/train.txt", "val_1024": 2.6835, "test_1024": 2.7
archive : {"nom": "archive", "pt": "work/n2ac/propre512-8k.pt", "sha256": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc", "octets": 137248474, "parametres": 34301224, "window": 512, "positions": "rope", "corpus": "data/corpus_propre/train.txt", "val_1024": 2.7856, "test_1024": 2.8566}
checkpoint : {"chemin": "work/nuit-1218/n2/142m_seed2_rope_8k.pt", "octets": 567786040, "sha256": "0238917f8df2cfa86fd63fc017242854115b06bbde59f94e82dc7f63fbea8667", "reference": false, "reference_nom": null, "sha256_attendu": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f", "sidecar": {"modele": "drave-n
… [13733 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor s in [2,3,4,5]:\n    d=json.load(open(f'work/nuit-1218/n2/courbe-142m_seed{s}.json'))\n    print(s, json.dumps(d,ensure_ascii=False))\nEOF\necho '--- prereg45 ---'\nsed -n '1,80p' work/nuit-1218/prereg-n2-seeds45.md", "description": "Read curve JSONs  … [20 caractères tronqués]`

  ```
2 {"fichier": "142m_seed2_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 2.8906, "L256": 2.7854, "L512": 2.7471, "L1024": 2.692}
3 {"fichier": "142m_seed3_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 2.8523, "L256": 2.7644, "L512": 2.7408, "L1024": 2.684}
4 {"fichier": "142m_seed4_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 2.8989, "L256": 2.7748, "L512": 2.7408, "L1024": 2.6834}
5 {"fichier": "142m_seed5_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 2.8764, "L256": 2.7751, "L512": 2.7469, "L1024": 2.6889}
--- prereg45 ---
# Pré-enregistrement — N2 142 M, graines 4 et 5 (étendue n=5)

- **Horodatage** : 2026-12-18 21:27 EST (écrit avant lancement).
- **Question** : compléter la variabilité inter-graines de N2 (seed 1 : val 2,6835 / test 2,7368 ;
  seed 2 : val 2,6920 / test 2,7443 ; seed 3 en cours) avec **seeds 4 et 5**, même recette
  142 M q28 RoPE 512, 8 000 pas, lr 1e-4, init `work/nuit-26-11/q28.pt`, corpus
  `data/corpus_propre`.
- **Dispositif** : `work/nuit-1218/lancer_n2_seed.sh <gpu> <seed>` (mêmes arguments que
  `work/n2-clean-nuit/chaine.sh`), `--graine 4` puis `--gra
… [490 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des pré-enregistrements et de la fiche de référence seed 1

- **bash** `{"command": "wc -l work/nuit-1218/prereg-n2-seeds.md work/nuit-1218/prereg-n2-seeds45.md reports/rapport-n2-porte-propre-142m.md; echo '--- prereg seeds ---'; sed -n '1,80p' work/nuit-1218/prereg-n2-seeds.md", "description": "Count lines and read seeds preregistration"}`

  ```
17 work/nuit-1218/prereg-n2-seeds.md
   15 work/nuit-1218/prereg-n2-seeds45.md
  157 reports/rapport-n2-porte-propre-142m.md
  189 total
--- prereg seeds ---
# Pré-enregistrement — N2 142 M, graines 2 et 3 (variabilité inter-graines)

- **Horodatage** : 2026-12-18 18:55 EST (écrit avant lancement).
- **Question** : le meilleur point de la porte propre N2 (`142 M q28`, RoPE, seq/window 512,
  lot 8, lr 1e-4, 8 000 pas, `data/corpus_propre/train.txt`, init `work/nuit-26-11/q28.pt`)
  tient-il à d'autres graines ? Référence seed 1 : val 1 024 = **2,6835**, test = **2,7368**,
  courbe 128/256/512/1024 = 2,8610 / 2,7666 / 2,7323 / 2,6835.
- **Dispositif** : même commande que `work/n2-clean-nuit/chaine.sh` (dim 896, expert-hidden 896,
  canal fourni), seules `--graine 2` et `--graine 3` changent ; sorties sous `work/nuit-1218/n2/`;
  évaluation par `tools/porte-n2.sh --mode mesure` (val deux fois, test, permutation, JSON) et
  `work/n2ac/eval_longueurs.py --rope --longueurs 128,256,512,1024`.
- **Critère** : descriptif (pas de nouveau seuil caché) — rapporter val/test/courbe par graine,
  moyenne et écart-type inter-graines (n=3 avec seed 1), min/max. Le seuil scientifique de N2
  reste 
… [355 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' reports/rapport-n2-porte-propre-142m.md", "description": "Read first 80 lines of reference report"}`

  ```
# N2 — la porte propre : **2,6835** au 142 M q28, le prior pré-entraîné porte le gain (aléatoire 2,9612, lr 2e-4 2,8170) ; le seuil 2,5 manque de **0,1835**

> **Ligne de roadmap** : **N2** (la porte propre < 2,5) · **Date** : 2026-12-14 (pose) · **15/12** (contrôles)
> **Verdict** : ✅ **le meilleur point de la porte propre est 2,6835** en validation (test **2,7368**)
> — **−0,1021** sous la référence 2,7856, **36 %** de l'écart au seuil 2,5 comblé ; il reste
> **0,1835**. Les **contrôles du 15/12** disent d'où vient le gain : à architecture égale (142 M),
> le **142 M aléatoire** fait **2,9612** (+0,2777 par rapport au q28) et le **142 M lr 2e-4** fait
> **2,8170** (+0,1335) ; le **34 M lr 1e-4** fait **2,7551** (+0,0716), le **73 M aléatoire**
> **2,8533**, le **73 M init palier 1** **2,9303**. **Le gain vient du prior q28 + lr 1e-4**, pas de
> la taille seule ; la capacité aléatoire (73 M ou 142 M) ne bat pas le 34 M à lr 1e-4. Tous les
> bras sont **déterministes** (`val == val_bis`), la **permutation** est sensible (725–3 328 > 100),
> le test est au-dessus du val ; `porte-n2.sh --mode mesure` ne pose aucun seuil (code 0).
> **Dispositif** : `work/n2ac/entrainer_rope.py` (RoPE
… [4430 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/ | grep -i 'n2' | head -30; echo '--- json n2 ---'; ls reports/*n2*.json 2>/dev/null | head -20; echo '--- seed1 files ---'; ls work/n2-clean-nuit/ 2>/dev/null | head -20; ls work/nuit-1218/n2/142m_seed*.log 2>/dev/null", "description": "List related N2 reports and seed1 arti … [7 caractères tronqués]`

  ```
a6.2-int4-robustesse-en2.json
banc-modele-dur-Qwen2.5-0.5B-Q8_0.json
banc-modele-dur-qwen2.5-3b-instruct-q4_k_m.json
banc-modele-dur-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json
banc-modele-Qwen2.5-0.5B-Q8_0.json
banc-modele-qwen2.5-3b-instruct-q4_k_m.json
banc-modele-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json
n2-200k.json
n2-budget.json
n2-capacite-fenetre.json
n2-distillation.json
n2-distillation-native.json
n2-fenetre.json
n2-hierarchie.json
n2-large-diagnostic.json
n2-large.json
n2-plongement.json
n2-plongement-probe.json
n2-porte-propre-142m.json
n2-porte-propre.json
n2-production-fenetre.json
n2-propre.json
n2-r11.json
n2-r12-2048.json
pensee-etat-n2.json
pensee-quatre-modes-432-run2.json
pensee-quatre-modes-run2.json
porte-n2.json
porte-n2-repin.json
rapport-a6.2-int4-robustesse-en2.md
--- json n2 ---
reports/a6.2-int4-robustesse-en2.json
reports/banc-modele-dur-Qwen2.5-0.5B-Q8_0.json
reports/banc-modele-dur-qwen2.5-3b-instruct-q4_k_m.json
reports/banc-modele-dur-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json
reports/banc-modele-Qwen2.5-0.5B-Q8_0.json
reports/banc-modele-qwen2.5-3b-instruct-q4_k_m.json
reports/banc-modele-qwen2.5-7b-instruct-q4_k_m-00001-of-00002.json

… [911 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la fin de la fiche de référence et du format JSON

- **bash** `{"command": "sed -n '81,157p' reports/rapport-n2-porte-propre-142m.md", "description": "Read end of reference report"}`

  ```
**Les contrôles** : chaque bras est **déterministe** (deux exécutions du val : chiffres égaux) ;
la **permutation** des octets de validation (graine 0, même canal) donne 725–3 328, très au-dessus
de 100 ; le **test est au-dessus du val** pour tous ; les sept JSON `porte-n2 --mode mesure`
sortent **code 0**, sans anomalie. Le corpus propre est intact (sha256 val `d9ffb0bb…`, test
`566d467e…`).

## 4. Ce que les contrôles disent (15/12)

1. **Le prior q28 porte le gain, pas la taille** : à architecture égale 142 M, `142m_random`
   fait **2,9612** contre **2,6835** pour l'init q28 — **−0,2777** par le seul pré-entraînement.
   La capacité aléatoire est même **pire** que le 73 M aléatoire (2,8533) et que le 34 M à lr 1e-4
   (2,7551).
2. **Le lr compte** : `142m_lr2` (2e-4) fait **2,8170**, soit **+0,1335** de plus que lr 1e-4
   sur la même init — et +0,0619 de plus que le 34 M à lr 1e-4. Le lr 1e-4 (celui de la recette
   palier 1/q28) est le meilleur des deux testés.
3. **Le prior palier 1 nuit** : le 73 M init palier 1 fait **2,9303**, pire que le 73 M aléatoire
   (2,8533) et que la référence 34 M (2,7856) — un prior de résumés Wikipédia ne transfère pas à
   `corpus_propre`.
4. 
… [3407 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n2-porte-propre-142m.json'))\ndef show(o, depth=0, maxdepth=2):\n    if isinstance(o, dict):\n        for k,v in o.items():\n            t=type(v).__name__\n            if isinstance(v,(dict,list)) and depth<maxdepth:\n           … [384 caractères tronqués]`

  ```
schema : "drave.n2-porte-propre-142m"
version : 2
date : "2026-12-15"
ligne : "N2 — la porte propre < 2,5"
question : "la capacité, une init pré-entraînée (q28, palier 1) ou le lr ferment-ils l écart au seuil 2,5 sur data/corpus_propre ?"
dispositif dict 5
  corpus : "data/corpus_propre (train 3 244 858 o ; val/test 180 224 o ; sha_val d9ffb0bb… ; sha_test 566d467e…)"
  recette : "RoPE, seq 512, window 512, lot 8, graine 1, 8 000 pas = 33 Mo vus (budget de propre512-8k) ; lr 1e-4 sauf mention"
  metre : "tools/porte-n2.sh <pt> --mode mesure (eval_longueurs.py --rope, 8 lots x 16 fenêtres, canal fourni, L 1024) ; courbe eval_longueurs 128/256/512/1024"
  reference_publiee dict 10
    cas : "propre512-8k.pt"
    params : 34301224
    init : "work/n2j/base-wiki-45m.pt"
    lr : 0.0003
    pas : 8000
    val : 2.7856
    test : 2.8566
    permute : 1636.1104
    courbe : {"128": 2.9726, "256": 2.8988, "512": 2.8443, "1024": 2.7856}
    source : "reports/rapport-n2-porte-propre.md"
  controles_negatifs list 7
     [list len 7 ] ["34 M lr 1e-4 (effet du lr, même init)", "73 M aléatoire (capacité seule)"]
mesures list 6
   [list len 6 ] [{"cas": "34m_lr1e4", "parametres": 34301224, "pas":
… [946 caractères tronqués]
  ```

- **bash** `{"command": "for s in 2 3 4 5; do echo \"=== seed $s log ===\"; grep -inE 'graine|seed|cuda|device|gpu|duree|init|pas|lr|corpus' work/nuit-1218/n2/142m_seed$s.log | head -12; done; echo '=== seed5.done ==='; cat work/nuit-1218/n2/seed5.done; echo; cat work/nuit-1218/n2/seed4.done; echo '=== status = … [107 caractères tronqués]`

  ```
=== seed 2 log ===
1:=== N2 142m seed 2 · 2026-12-18 18:55:44 ===
2:  init : work/nuit-26-11/q28.pt
6:pas      1 · perte 7.1882 · PPL val 31.587 · 1 s
7:pas     50 · perte 2.2915 · PPL val 8.253 · 34 s
8:pas    100 · perte 1.9979 · PPL val 6.233 · 68 s
9:pas    150 · perte 1.9192 · PPL val 5.374 · 101 s
10:pas    200 · perte 1.7023 · PPL val 4.901 · 135 s
11:pas    250 · perte 1.6788 · PPL val 4.573 · 169 s
12:pas    300 · perte 1.5776 · PPL val 4.452 · 202 s
13:pas    350 · perte 1.5623 · PPL val 4.281 · 236 s
14:pas    400 · perte 1.4800 · PPL val 4.176 · 269 s
15:pas    450 · perte 1.5006 · PPL val 4.061 · 303 s
=== seed 3 log ===
1:=== N2 142m seed 3 · 2026-12-18 20:27:07 ===
2:  init : work/nuit-26-11/q28.pt
6:pas      1 · perte 7.1882 · PPL val 31.587 · 1 s
7:pas     50 · perte 2.2893 · PPL val 8.246 · 34 s
8:pas    100 · perte 1.9968 · PPL val 6.258 · 68 s
9:pas    150 · perte 1.9223 · PPL val 5.332 · 102 s
10:pas    200 · perte 1.7031 · PPL val 4.873 · 136 s
11:pas    250 · perte 1.6788 · PPL val 4.577 · 169 s
12:pas    300 · perte 1.5782 · PPL val 4.456 · 203 s
13:pas    350 · perte 1.5616 · PPL val 4.297 · 237 s
14:pas    400 · perte 1.4791 · PPL val 4.155 · 271 s
15:pas 
… [1537 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des en-têtes de logs d'entraînement et de la graine 1

- **bash** `{"command": "for f in work/nuit-1218/n2/142m_seed2.log work/nuit-1218/n2/142m_seed3.log work/nuit-1218/n2/142m_seed4.log work/nuit-1218/n2/142m_seed5.log; do echo \"=== $f ===\"; sed -n '1,6p' \"$f\"; tail -n 3 \"$f\"; done; echo '=== seed1 log header ==='; sed -n '1,6p' work/n2-clean-nuit/142m.log  … [248 caractères tronqués]`

  ```
=== work/nuit-1218/n2/142m_seed2.log ===
=== N2 142m seed 2 · 2026-12-18 18:55:44 ===
  init : work/nuit-26-11/q28.pt
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py:89: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  pertes.append(float(perte))
pas      1 · perte 7.1882 · PPL val 31.587 · 1 s
 "duree_s": 5400.203563690186
}
=== entrainement seed 2 fini code 0 2026-12-18 20:25:50 ===
=== work/nuit-1218/n2/142m_seed3.log ===
=== N2 142m seed 3 · 2026-12-18 20:27:07 ===
  init : work/nuit-26-11/q28.pt
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py:89: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  pertes.append(float(perte))
pas      1 · perte 7.1882 · PPL val 31.587 · 1 s
 "duree_s": 5416.32554101944
}
=== entrainement seed 3 fini code 0 2026-12-18 
… [2304 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor s in [2,3,4,5]:\n    d=json.load(open(f'work/nuit-1218/n2/mesure-142m_seed{s}.json'))\n    c=json.load(open(f'work/nuit-1218/n2/courbe-142m_seed{s}.json'))\n    print(s, 'val',d['mesures']['val'],'vbis',d['mesures']['val_bis'],'test',d['mesures']['tes … [512 caractères tronqués]`

  ```
2 val 2.692 vbis 2.692 test 2.7443 perm 2115.0793 det True tsv True corpus_val True corpus_test True contam 0.0 curve 2.8906 2.7854 2.7471 2.692 verdict 0 [] []
3 val 2.684 vbis 2.684 test 2.7198 perm 2020.6601 det True tsv True corpus_val True corpus_test True contam 0.0 curve 2.8523 2.7644 2.7408 2.684 verdict 0 [] []
4 val 2.6834 vbis 2.6834 test 2.739 perm 1931.9756 det True tsv True corpus_val True corpus_test True contam 0.0 curve 2.8989 2.7748 2.7408 2.6834 verdict 0 [] []
5 val 2.6889 vbis 2.6889 test 2.7331 perm 2011.7918 det True tsv True corpus_val True corpus_test True contam 0.0 curve 2.8764 2.7751 2.7469 2.6889 verdict 0 [] []
  ```

### 🤖 Assistant

⏵ Calcul des statistiques n=5 (moyenne, écart-type échantillon, min/max)

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st\nseeds=[1,2,3,4,5]\n# seed1 from reference fiche/prereg\ndata={\n 1: dict(val=2.6835, test=2.7368, L128=2.8610, L256=2.7666, L512=2.7323, L1024=2.6835, perm=2113.03),\n}\nfor s in [2,3,4,5]:\n    d=json.load(open(f'work/nuit-1218/n2/mesur … [1210 caractères tronqués]`

  ```
val   n=5 mean=2.686360 sd=0.003898 min=2.6834 max=2.6920 range=0.0086 vals=[2.6835, 2.692, 2.684, 2.6834, 2.6889]
test  n=5 mean=2.734600 sd=0.009214 min=2.7198 max=2.7443 range=0.0245 vals=[2.7368, 2.7443, 2.7198, 2.739, 2.7331]
L128  n=5 mean=2.875840 sd=0.019521 min=2.8523 max=2.8989 range=0.0466 vals=[2.861, 2.8906, 2.8523, 2.8989, 2.8764]
L256  n=5 mean=2.773260 sd=0.008307 min=2.7644 max=2.7854 range=0.0210 vals=[2.7666, 2.7854, 2.7644, 2.7748, 2.7751]
L512  n=5 mean=2.741580 sd=0.006044 min=2.7323 max=2.7471 range=0.0148 vals=[2.7323, 2.7471, 2.7408, 2.7408, 2.7469]
L1024 n=5 mean=2.686360 sd=0.003898 min=2.6834 max=2.6920 range=0.0086 vals=[2.6835, 2.692, 2.684, 2.6834, 2.6889]
perm  n=5 mean=2038.507360 sd=77.133241 min=1931.9756 max=2115.0793 range=183.1037 vals=[2113.03, 2115.0793, 2020.6601, 1931.9756, 2011.7918]
--- gaps ---
val mean manque 2.5 = 0.1864 min manque = 0.1834
test mean manque 2.5 = 0.2346 min manque = 0.2198
test-val: [0.0533, 0.0523, 0.0358, 0.0556, 0.0442] mean 0.0482
val seed4 vs seed1: -0.0001 seed2 vs seed1: 0.0085
ecart-type / moyenne val (%) 0.145
  ```

### 🤖 Assistant

⏵ Vérification de la source primaire seed 1 (JSON de mesure et courbe)

- **bash** `{"command": "ls -la work/n2-clean-nuit/ | grep -iE 'mesure|courbe|json' | head -20; echo '--- 142m entry in report json ---'; python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n2-porte-propre-142m.json'))\nfor m in d['mesures']:\n    if m.get('cas')=='142m':\n        print(json.dumps({k:m[k] … [220 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane       534 15 déc 10:47 142m_lr2_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       517 15 déc 11:02 142m_random_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       531 14 déc 19:27 142m_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       537 14 déc 19:53 34m_lr1e4_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       517 14 déc 19:27 73m_random_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       540 14 déc 18:40 73m_rope_8k.pt.json
-rw-r--r--. 1 stephane stephane       154 14 déc 19:29 courbe-142m.json
-rw-r--r--. 1 stephane stephane       262 14 déc 19:29 courbe-142m.log
-rw-r--r--. 1 stephane stephane       158 15 déc 10:48 courbe-142m_lr2.json
-rw-r--r--. 1 stephane stephane       270 15 déc 10:48 courbe-142m_lr2.log
-rw-r--r--. 1 stephane stephane       161 15 déc 11:03 courbe-142m_random.json
-rw-r--r--. 1 stephane stephane       276 15 déc 11:03 courbe-142m_random.log
-rw-r--r--. 1 stephane stephane       160 14 déc 19:54 courbe-34m_lr1e4.json
-rw-r--r--. 1 stephane stephane       274 14 déc 19:54 courbe-34m_lr1e4.log
-rw-r--r--. 1 stephane stephane       154 14 déc 18:41 courbe-73m.json
-rw-r--r--. 1 stephane stephane       262 14 déc
… [603 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle seed 1 et recherche de conventions statistiques existantes

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('work/n2-clean-nuit/mesure-142m.json'))\nc=json.load(open('work/n2-clean-nuit/courbe-142m.json'))\nprint('seed1 mesures', json.dumps(d['mesures'],ensure_ascii=False))\nprint('seed1 controles', json.dumps(d['controles'],ensure_ascii=False) … [226 caractères tronqués]`

  ```
seed1 mesures {"val": 2.6835, "val_bis": 2.6835, "test": 2.7368, "permute": 2113.0265}
seed1 controles {"determinisme": true, "permutation": {"graine": 0, "ppl": 2113.0265, "seuil": 100.0, "sensible": true}, "test_superieur_val": true, "reference": null}
seed1 corpus sha conform True True
seed1 courbe {"fichier": "142m_rope_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 2.861, "L256": 2.7666, "L512": 2.7323, "L1024": 2.6835}
  ```

- **bash** `{"command": "grep -rlE 'écart-type|ecart_type|inter-graines|seeds' reports/*.md reports/*.json 2>/dev/null | head -20", "description": "Find existing reports with seed variability conventions"}`

  ```
reports/INDEX.md
reports/rapport-a6.2-flux-int6.md
reports/rapport-a6.2-int4-graine-reelle.md
reports/rapport-a6.2-latence.md
reports/rapport-atomes-niveaux.md
reports/rapport-audit-v2.md
reports/rapport-campagne-w2048.md
reports/rapport-chef-v14-3b.md
reports/rapport-chef-v14-lectures.md
reports/rapport-chef-v14-mlp.md
reports/rapport-chef-v14-mots.md
reports/rapport-consolidation-structure-partagee.md
reports/rapport-ecart-natif-nipada.md
reports/rapport-interlingua-corpus.md
reports/rapport-interlingua-corpus-reel.md
reports/rapport-interlingua-drvm-torch.md
reports/rapport-interlingua-modele-natif.md
reports/rapport-interlingua-synthese.md
reports/rapport-interlingua-torch.md
reports/rapport-lexique-consolide.md
  ```

- **bash** `{"command": "grep -rnE '\"(ecart_type|ecart_type_echantillon|moyenne|min|max)\"' reports/*.json 2>/dev/null | head -25", "description": "Check statistical field naming in reports JSON"}`

  ```
reports/atomes-niveaux.json:447:    "moyenne": 0.107443,
reports/atomes-niveaux.json:448:    "ecart_type": 0.032566,
reports/atomes-niveaux.json:449:    "min": 0.050592,
reports/atomes-niveaux.json:450:    "max": 0.165658,
reports/atomes-niveaux.json:454:    "moyenne": 0.023207,
reports/atomes-niveaux.json:455:    "ecart_type": 0.010585,
reports/atomes-niveaux.json:456:    "min": 0.004031,
reports/atomes-niveaux.json:457:    "max": 0.043502,
reports/atomes-niveaux.json:461:    "moyenne": 0.088174,
reports/atomes-niveaux.json:462:    "ecart_type": 0.034694,
reports/atomes-niveaux.json:463:    "min": 0.033223,
reports/atomes-niveaux.json:464:    "max": 0.175124,
reports/atomes-niveaux.json:468:    "moyenne": 0.006197,
reports/atomes-niveaux.json:469:    "ecart_type": 0.00308,
reports/atomes-niveaux.json:470:    "min": 0.000913,
reports/atomes-niveaux.json:471:    "max": 0.014632,
reports/atomes-niveaux.json:475:    "moyenne": 0.189031,
reports/atomes-niveaux.json:476:    "ecart_type": 0.028152,
reports/atomes-niveaux.json:477:    "min": 0.087297,
reports/atomes-niveaux.json:478:    "max": 0.233076,
reports/atomes-niveaux.json:482:    "moyenne": 0.080068,
reports/atomes-niveaux.json:4
… [192 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification version/métadonnées seed 1 et intégrité du corpus

- **bash** `{"command": "python3 - <<'EOF'\nimport json, hashlib, os\nd=json.load(open('work/n2-clean-nuit/mesure-142m.json'))\nprint('seed1 meta:', {k:d.get(k) for k in ['porte','version','date_utc','mode','commande']})\nprint('seed1 metre:', d.get('metre'))\nprint('seed1 corpus:', {k:(d['corpus'][k] if k!='va … [368 caractères tronqués]`

  ```
seed1 meta: {'porte': 'porte-n2', 'version': 1, 'date_utc': '2026-12-15T00:28:45+00:00', 'mode': 'mesure', 'commande': 'tools/porte-n2.sh work/n2-clean-nuit/142m_rope_8k.pt --mode mesure --json work/n2-clean-nuit/mesure-142m.json'}
seed1 metre: {'script': 'work/n2ac/eval_longueurs.py', 'positions': 'rope', 'longueur': 1024, 'n_lots': 8, 'fenetres': 16, 'canal': 'fourni'}
seed1 corpus: {'repertoire': 'data/corpus_propre', 'val': ('d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57', True), 'test': ('566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531', True), 'manifeste': 'reports/corpus-propre.json', 'contamination_val': 0.0}
data/corpus_propre/train.txt 3244858 8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71
data/corpus_propre/val.txt 180224 d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57
data/corpus_propre/test.txt 180224 566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st\nseeds=[1,2,3,4,5]\ndata={1: dict(val=2.6835, test=2.7368, L128=2.8610, L256=2.7666, L512=2.7323, L1024=2.6835, perm=2113.0265)}\nfor s in [2,3,4,5]:\n    d=json.load(open(f'work/nuit-1218/n2/mesure-142m_seed{s}.json'))\n    c=json.load(o … [459 caractères tronqués]`

  ```
val mean 2.68636 sd 0.003897819903484564 min 2.6834 max 2.692
test mean 2.7346 sd 0.009213848273115754 min 2.7198 max 2.7443
L128 mean 2.87584 sd 0.019521091158026898 min 2.8523 max 2.8989
L256 mean 2.77326 sd 0.008306503476192615 min 2.7644 max 2.7854
L512 mean 2.74158 sd 0.006043757109613251 min 2.7323 max 2.7471
L1024 mean 2.68636 sd 0.003897819903484564 min 2.6834 max 2.692
perm mean 2038.50666 sd 77.13239582622204 min 1931.9756 max 2115.0793
  ```

### 🤖 Assistant

⏵ Vérification de la différence de version du mètre (v1 seed 1 vs v2 seeds 2–5)

- **bash** `{"command": "grep -nE 'version|VERSION|v2|corpus|contamination' tools/porte-n2.sh | head -30; echo '--- git log porte-n2 ---'; git log --oneline -5 -- tools/porte-n2.sh", "description": "Inspect gate version differences"}`

  ```
2:# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
4:# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,6835 de PPL sur `data/corpus_propre` à 1 024 octets,
13:# Re-pin du 2026-12-16 : le point 2,6835 (142 M q28, 8 000 pas sur corpus_propre) devient la
18:#   1. identité du checkpoint : sha256 épinglé + sidecar (paramètres, window, positions, corpus) ;
19:#   2. identité du corpus : sha256 de `val.txt`/`test.txt` comparés aux constantes du manifeste
20:#      `reports/corpus-propre.json` (un corpus régénéré est une sortie 2, pas un chiffre) ;
45:#                   (palier 1, autre corpus) dont on veut le chiffre sans verdict. Les contrôles
56:# pu être établie (fichier absent, mètre en échec, corpus modifié) — jamais 0 dans ce cas.
63:#   data/corpus_propre/{val,test}.{txt,canal}, et — suivis — tools/eval_n2_propre.py, tools/vdc.py,
64:#   reports/corpus-propre.json.
68:# corpus à la place du corpus propre, utiliser `eval_n2_propre.py` sans `--rope`, ni comparer un
69:# checkpoint entraîné sur un autre corpus au seuil 2,5 sans le dire (voir reports/rapport-porte-n2.md § 4).
87:         tools/eval_n2_propre.py tools/vdc.py reports/corpus-pro
… [707 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diff ciblé du script de porte entre v1 et v2

- **bash** `{"command": "git diff --stat 3ef462799 aed66be91 -- tools/porte-n2.sh; git diff 3ef462799 aed66be91 -- tools/porte-n2.sh | grep -E '^[+-]' | grep -vE '^[+-]{3}' | head -60", "description": "Show concise diff of gate script v1 to v2"}`

  ```
tools/porte-n2.sh | 55 ++++++++++++++++++++++++++++++++-----------------------
 1 file changed, 32 insertions(+), 23 deletions(-)
-# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,
-# contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre
-# n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil suivi
-# `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur le
-# checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,7856** — 5 points de PPL
-# d'écart pour un mètre qui ne mesure pas la même chose (`load_state_dict(strict=False)` charge
+# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,6835 de PPL sur `data/corpus_propre` à 1 024 octets,
+# contre un seuil de 2,5 » (reports/n2-porte-propre-142m.json, reports/rapport-n2-porte-propre-142m.md).
+# Ce chiffre n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil
+# suivi `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur
+# l'ancien checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,78
… [3853 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des changements de code effectifs de la porte v1→v2

- **bash** `{"command": "git diff 3ef462799 aed66be91 -- tools/porte-n2.sh | grep -E '^[+-][^+-]' | grep -vE '^[+-][[:space:]]*#' | head -60", "description": "Filter non-comment changes in gate script"}`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Identification du générateur JSON de la porte et du champ version

- **bash** `{"command": "grep -nE 'eval_longueurs|python|\\.json|mesure-' tools/porte-n2.sh | head -25; echo '--- files ---'; ls tools/*porte*n2* tools/*n2* 2>/dev/null | head -20", "description": "Locate JSON generator for gate measurements"}`

  ```
5:# contre un seuil de 2,5 » (reports/n2-porte-propre-142m.json, reports/rapport-n2-porte-propre-142m.md).
12:# de 0,18. Cette porte appelle donc **`work/n2ac/eval_longueurs.py --rope`**, pas l'outil suivi.
20:#      `reports/corpus-propre.json` (un corpus régénéré est une sortie 2, pas un chiffre) ;
51:#   N2_PYTHON : interpréteur (défaut ~/gpu-env/bin/python, torch 2.11.0+cu130).
60:#   work/n2ac/eval_longueurs.py, work/n2ac/rope_model.py, work/n2j/evalue_canal.py,
61:#   work/n2-clean-nuit/142m_rope_8k.pt (+ .pt.json) [référence active],
62:#   work/n2ac/propre512-8k.pt (+ .pt.json) [archive, --archive],
64:#   reports/corpus-propre.json.
82:PY=${N2_PYTHON:-$HOME/gpu-env/bin/python}
86:for f in work/n2ac/eval_longueurs.py work/n2ac/rope_model.py work/n2j/evalue_canal.py \
87:         tools/eval_n2_propre.py tools/vdc.py reports/corpus-propre.json; do
--- files ---
tools/a62_int4_robustesse_en2.py
tools/eval_n2_budget.py
tools/eval_n2_propre.py
tools/eval_n2.py
tools/n2_large_diagnostic.py
tools/n2_plongement_probe.py
tools/n2_plongement.py
tools/porte_n2.py
tools/porte_n2.py
tools/porte-n2.sh
tools/porte-n2.sh
  ```

- **bash** `{"command": "grep -nE 'VERSION|version|reference_active|archive' tools/porte_n2.py | head -20; git log --oneline -3 -- tools/porte_n2.py", "description": "Check version constant and history in gate Python helper"}`

  ```
11:(`work/n2ac/propre512-8k.pt`, 34 M) est conservé comme **archive** et rejouable par `--archive`.
49:# — la référence archivée (porte publiée du 03/11 02:01, conservée pour l'archive et --archive) —
84:    "L'archive 2,7856 (34 M, lr 3e-4) reste rejouable via --archive ; elle ne définit plus la référence active.",
89:    """La référence active (142 M q28, 2,6835) ou l'archive (34 M, 2,7856)."""
90:    if nom == "archive":
92:            "nom": "archive", "pt": ARCHIVE_PT, "sha256": ARCHIVE_SHA,
181:    ap.add_argument("--archive", action="store_true",
195:    ref = reference_epinglee("archive" if a.archive else "active")
310:                              + (" (ou --archive pour l'ancien point 2,7856)" if ref["nom"] == "active" else "")))
408:        arch = reference_epinglee("archive")
418:            "version": 2,
423:            "reference_active": ref_json,
424:            "archive": arch_json,
aed66be91 17/12 — N1 neural naturel 10× 13/61 (F1 0,474), N4.9 analogues 9/20, N6.6f preuve Python+Rust 42/42, N2 2,6835 / v4 non validé, N6.7 OCR FR, N2 plongement, D 3/3 DE, décisions, docs budgets
3ef462799 Sous-agents 01/12 — palier 1 (73,4 M bat le 34 M mais critère non atteint), p
… [132 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des lanceurs de graines pour citer le dispositif exact

- **bash** `{"command": "wc -l work/nuit-1218/lancer_n2_seeds23.sh work/nuit-1218/lancer_n2_seed.sh work/nuit-1218/lancer_n2_seed4.sh work/nuit-1218/lancer_n2_seed5.sh", "description": "Count lines of seed launcher scripts"}`

  ```
30 work/nuit-1218/lancer_n2_seeds23.sh
  28 work/nuit-1218/lancer_n2_seed.sh
   6 work/nuit-1218/lancer_n2_seed4.sh
   6 work/nuit-1218/lancer_n2_seed5.sh
  70 total
  ```

- **read** `{"file_path": "work/nuit-1218/lancer_n2_seed.sh", "limit": 80}`
- **read** `{"file_path": "work/nuit-1218/lancer_n2_seeds23.sh", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_n2_seed.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # Nuit 18→19/12 — N2 142 M, une graine (GPU en $1, seed en $2).
3: set -u
4: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
5: GPU=${1:?gpu}; S=${2:?seed}
6: export PYTHONPATH=. CUDA_VISIBLE_DEVICES=$GPU
7: D=work/nuit-1218/n2
8: mkdir -p "$D"
9: OUT="$D/142m_seed${S}_rope_8k.pt"
10: LOG="$D/142m_seed${S}.log"
11: echo "=== N2 142m seed $S (GPU$GPU) · $(date '+%F %T') ===" >> "$LOG"
12: ~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
13:   --corpus data/corpus_propre/train.txt --canal data/corpus_propre/train.canal \
14:   --seq 512 --window 512 --lot 8 --lr 1e-4 --graine "$S" \
15:   --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \
16:   --sortie "$OUT" --drvm "$D/142m_seed${S}_rope_8k.drvm" >> "$LOG" 2>&1
17: code=$?
18: echo "=== entrainement seed $S fini code $code $(date '+%F %T') ===" >> "$LOG"
19: if [ "$code" -eq 0 ]; then
20:   bash tools/porte-n2.sh "$OUT" --mode mesure --json "$D/mesure-142m_seed${S}.json" \
21:     > "$D/mesure-142m_seed${S}.log" 2>&1
22:   echo "=== mesure seed $S finie code
… [490 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/lancer_n2_seeds23.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # Nuit 18→19/12 — N2 142 M, graines 2 puis 3 (GPU0). Pré-enregistré : prereg-n2-seeds.md
3: set -u
4: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
5: export PYTHONPATH=. CUDA_VISIBLE_DEVICES=0
6: D=work/nuit-1218/n2
7: mkdir -p "$D"
8: for S in 2 3; do
9:   OUT="$D/142m_seed${S}_rope_8k.pt"
10:   LOG="$D/142m_seed${S}.log"
11:   echo "=== N2 142m seed $S · $(date '+%F %T') ===" >> "$LOG"
12:   ~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
13:     --corpus data/corpus_propre/train.txt --canal data/corpus_propre/train.canal \
14:     --seq 512 --window 512 --lot 8 --lr 1e-4 --graine "$S" \
15:     --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \
16:     --sortie "$OUT" --drvm "$D/142m_seed${S}_rope_8k.drvm" >> "$LOG" 2>&1
17:   code=$?
18:   echo "=== entrainement seed $S fini code $code $(date '+%F %T') ===" >> "$LOG"
19:   if [ "$code" -eq 0 ]; then
20:     bash tools/porte-n2.sh "$OUT" --mode mesure --json "$D/mesure-142m_seed${S}.json" \
21:       > "$D/mesure-142m_seed${S}.log" 2>&1
22:     ech
… [565 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des métadonnées seed 1 pour le JSON agrégé

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('work/n2-clean-nuit/mesure-142m.json'))\nprint('keys:', list(d.keys()))\nfor k in ['date_utc','duree_s','verdict','seuils','checkpoint','controles']:\n    print(k, ':', json.dumps(d.get(k),ensure_ascii=False)[:500])\nEOF\nstat -c '%n %s'  … [150 caractères tronqués]`

  ```
keys: ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'checkpoint', 'corpus', 'metre', 'mesures', 'durees_s', 'controles', 'seuils', 'verdict', 'limites']
date_utc : "2026-12-15T00:28:45+00:00"
duree_s : 57.2
verdict : {"code": 0, "seuils_appliques": false, "non_regression": null, "marge_non_regression": null, "porte_chantier_atteinte": null, "manque_chantier": null, "anomalies": [], "avertissements": []}
seuils : {"non_regression": 2.8, "chantier": 2.5}
checkpoint : {"chemin": "work/n2-clean-nuit/142m_rope_8k.pt", "octets": 567785178, "sha256": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f", "reference": false, "sha256_attendu": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc", "sidecar": {"modele": "drave-n0-rope", "parametres": 141935400, "corpus": "data/corpus_propre/train.txt", "octets": 3244858, "pas": 8000, "seq": 512, "lot": 8, "lr": 0.0001, "graine": 1, "window": 512, "positions": "rope", "init": "work/nuit-26-1
controles : {"determinisme": true, "permutation": {"graine": 0, "ppl": 2113.0265, "seuil": 100.0, "sensible": true}, "test_superieur_val": true, "reference": null}
work/n2-clean-nuit/142m_rope_8k.pt 567785178
wo
… [47 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du JSON strict n=5 à partir des sources

- **bash** `{"command": "ls reports/rapport-n2-seeds-n5.md reports/n2-seeds-n5.json 2>&1; python3 - <<'EOF'\nimport json, statistics as st, os, hashlib\n\nseeds = [1, 2, 3, 4, 5]\nsources_mesure = {\n    1: 'work/n2-clean-nuit/mesure-142m.json',\n    2: 'work/nuit-1218/n2/mesure-142m_seed2.json',\n    3: 'work/ … [15894 caractères tronqués]`

  ```
ls: cannot access 'reports/rapport-n2-seeds-n5.md': No such file or directory
ls: cannot access 'reports/n2-seeds-n5.json': No such file or directory
wrote reports/n2-seeds-n5.json bytes= 19952
stats val {'moyenne': 2.68636, 'ecart_type_echantillon': 0.003898, 'min': 2.6834, 'max': 2.692, 'etendue': 0.0086, 'manque_moyen_au_seuil_2_5': 0.18636, 'manque_min_au_seuil_2_5': 0.1834}
stats test {'moyenne': 2.7346, 'ecart_type_echantillon': 0.009214, 'min': 2.7198, 'max': 2.7443, 'etendue': 0.0245, 'manque_moyen_au_seuil_2_5': 0.2346, 'manque_min_au_seuil_2_5': 0.2198}
stats L128 {'moyenne': 2.87584, 'ecart_type_echantillon': 0.019521, 'min': 2.8523, 'max': 2.8989, 'etendue': 0.0466}
stats L256 {'moyenne': 2.77326, 'ecart_type_echantillon': 0.008307, 'min': 2.7644, 'max': 2.7854, 'etendue': 0.021}
stats L512 {'moyenne': 2.74158, 'ecart_type_echantillon': 0.006044, 'min': 2.7323, 'max': 2.7471, 'etendue': 0.0148}
stats L1024 {'moyenne': 2.68636, 'ecart_type_echantillon': 0.003898, 'min': 2.6834, 'max': 2.692, 'etendue': 0.0086, 'egale_val': True}
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-n2-seeds-n5.md`

- **write** `{"file_path": "reports/rapport-n2-seeds-n5.md", "content": "# N2 142 M, graines 1–5 (n=5) : val **2,6864 ± 0,0039**, test **2,7346 ± 0,0092** — seuil < 2,5 non atteint (manque 0,1864 en val)\n> **Ligne de roadmap** : N2 (la porte propre < 2,5) · **Date** : 2026-12-19 · **Verdict descriptif** : 5 gra … [17794 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-seeds-n5.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Validation stricte du JSON, des statistiques et des 10 premières lignes

- **bash** `{"command": "sed -n '1,12p' reports/rapport-n2-seeds-n5.md; echo '--- first 10 lines count check ---'; python3 - <<'EOF'\nlines = open('reports/rapport-n2-seeds-n5.md', encoding='utf-8').read().splitlines()\nprint('total lines', len(lines), '| first10 nonempty', sum(1 for l in lines[:10] if l.strip( … [135 caractères tronqués]`

  ```
# N2 142 M, graines 1–5 (n=5) : val **2,6864 ± 0,0039**, test **2,7346 ± 0,0092** — seuil < 2,5 non atteint (manque 0,1864 en val)
> **Ligne de roadmap** : N2 (la porte propre < 2,5) · **Date** : 2026-12-19 · **Verdict descriptif** : 5 graines, 5 résultats au-dessus de 2,5 ; val 2,6834–2,6920, test 2,7198–2,7443 ; variabilité inter-graines faible (~24–48× plus petite que le manque au seuil).
> **Mesure** : `tools/porte-n2.sh <pt> --mode mesure --json …` (val deux fois, test, permutation graine 0 ; mètre `work/n2ac/eval_longueurs.py --rope`, 8 lots × 16 fenêtres, canal fourni, L 1 024) ; courbe `eval_longueurs.py --rope --longueurs 128,256,512,1024` ; agrégation n=5 recalculée par script Python (moyenne, écart-type d'échantillon ddof=1, min/max).
> **Dispositif** : 142 M q28 (`work/nuit-26-11/q28.pt`, dim 896, expert-hidden 896), RoPE, seq/window 512, lot 8, lr 1e-4, 8 000 pas = 33 Mo vus, corpus `data/corpus_propre` (train 3 244 858 o, val/test 180 224 o, sha256 épinglés) ; graines 1–5, seule la graine change ; pré-enregistrements `work/nuit-1218/prereg-n2-seeds.md` (graines 2–3) et `prereg-n2-seeds45.md` (graines 4–5).
> **Contrôles** : déterminisme `val == val_bis` sur les 5 ; pe
… [2281 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st, re, os\n# strict parse with constant rejection\ndef bad_const(x):\n    raise ValueError('non-finite constant: ' + x)\nraw = open('reports/n2-seeds-n5.json', encoding='utf-8').read()\nassert not re.search(r'\\b(NaN|Infinity|-Infinity)\\b' … [3827 caractères tronqués]`

  ```
JSON strict OK, schema= drave.n2-seeds-n5 bytes= 19952
mesures seeds 1-5 OK ; 5/5 val/test > 2,5 ; 5/5 controles vrais
stats n=5 val/test/courbe OK (ddof=1)
val {'moyenne': 2.68636, 'ecart_type_echantillon': 0.003898, 'min': 2.6834, 'max': 2.692, 'etendue': 0.0086, 'manque_moyen_au_seuil_2_5': 0.18636, 'manque_min_au_seuil_2_5': 0.1834}
test {'moyenne': 2.7346, 'ecart_type_echantillon': 0.009214, 'min': 2.7198, 'max': 2.7443, 'etendue': 0.0245, 'manque_moyen_au_seuil_2_5': 0.2346, 'manque_min_au_seuil_2_5': 0.2198}
seuil {'seuil': 2.5, 'atteint': False, 'graines_sous_seuil': [], 'tous_points_courbe_superieurs_2_5': True, 'manque_moyen_val': 0.18636, 'manque_min_val': 0.1834, 'manque_moyen_test': 0.2346, 'manque_min_test': 0.2198}
10 premieres lignes: mots-cles OK (chiffre/mesure/dispositif/controle negatif/risque)
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 68, in <module>
AssertionError: ('missing token:', '1931,9756')
[exit code: 1]
  ```

- **bash** `{"command": "git status --porcelain -- reports/rapport-n2-seeds-n5.md reports/n2-seeds-n5.json; echo '--- existing target dirs untouched check ---'; git status --porcelain | head -20", "description": "Check git status for created files only"}`

  ```
?? reports/n2-seeds-n5.json
?? reports/rapport-n2-seeds-n5.md
--- existing target dirs untouched check ---
 M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? reports/n2-seeds-n5.json
?? reports/r21-entites-bruitees.json
?? reports/r21-filtre-16sections.json
?? reports/r21-gist-16sections.json
?? reports/r21-gist-appris-160.json
?? reports/rapport-n2-seeds-n5.md
?? reports/rapport-r21-gist-16sections.md
?? reports/rapport-r21-gist-appris-160.md
  ```

### 🤖 Assistant

⏵ Contrôle du diff de `porte_n2.py` (v1→v2) et fin de validation

- **bash** `{"command": "git diff --stat 3ef462799 aed66be91 -- tools/porte_n2.py; echo '--- added/removed code lines (non-comment) ---'; git diff 3ef462799 aed66be91 -- tools/porte_n2.py | grep -E '^[+-][^+-]' | grep -vE '^[+-][[:space:]]*#' | head -80", "description": "Inspect actual Python gate changes v1 to … [5 caractères tronqués]`

  ```
tools/porte_n2.py | 129 ++++++++++++++++++++++++++++++++++++++++--------------
 1 file changed, 97 insertions(+), 32 deletions(-)
--- added/removed code lines (non-comment) ---
-à positions absolues et rend 8,02 sur le checkpoint de la porte (2,7856 au mètre RoPE).
+à positions absolues et rend 8,02 sur l'ancien checkpoint de la porte (2,7856 au mètre RoPE).
+Référence active (re-pin du 2026-12-16) : `work/n2-clean-nuit/142m_rope_8k.pt` (142 M q28,
+8 000 pas sur `data/corpus_propre`), val 2,6835 / test 2,7368. L'ancien point 2,7856
+(`work/n2ac/propre512-8k.pt`, 34 M) est conservé comme **archive** et rejouable par `--archive`.
-REF_PT = "work/n2ac/propre512-8k.pt"
-REF_SHA = "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc"
-REF_OCTETS = 137248474
-REF_PARAMS = 34301224
+REF_PT = "work/n2-clean-nuit/142m_rope_8k.pt"
+REF_SHA = "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f"
+REF_OCTETS = 567785178
+REF_PARAMS = 141935400
-REF_VAL_1024 = 2.7856          # publié : reports/n2-porte-propre.json
-REF_TEST_1024 = 2.8566         # publié ; informatif
+REF_VAL_1024 = 2.6835          # repin : reports/n2-porte-propre-142m.json
+REF_TEST_1024 = 2.7368  
… [3953 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, re, os\nmd = open('reports/rapport-n2-seeds-n5.md', encoding='utf-8').read()\n# tokens formatted in French with thousands space\nfor token in ['2,6835','2,7368','2,8610','2,7666','2,7323','2,6920','2,7443','2,6840','2,7198','2,6834','2,7390','2,6889','2,7 … [695 caractères tronqués]`

  ```
valeurs sources et stats presentes dans la fiche OK
liens locaux OK
allow_nan=False re-dump OK
  ```

### 🤖 Assistant

⏵ Ajustement de la note de version v1/v2 dans la fiche et le JSON, puis revalidation

- **edit** `{"file_path": "reports/rapport-n2-seeds-n5.md", "old_string": "- **Versions** : seed 1 mesurée le 15/12 avec `porte-n2` v1, seeds 2–5 les 18–19/12 avec v2 ;\n  mêmes paramètres de mètre (script `eval_longueurs.py --rope`, L 1 024, 8 lots × 16 fenêtres,\n  canal fourni) et diff v1→v2 de `tools/porte- … [477 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-seeds-n5.md has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st, os, re\np = 'reports/n2-seeds-n5.json'\nd = json.load(open(p, encoding='utf-8'))\nd['dispositif']['note_versions'] = (\"seed 1 mesurée avec porte-n2 v1 (2026-12-15) ; seeds 2-5 avec v2 \"\n    \"(2026-12-18/19) ; mêmes paramètres de mètr … [3016 caractères tronqués]`

  ```
updated note_versions, bytes= 20051
VALIDATION FINALE OK: JSON strict sans NaN, 5 mesures conformes, stats ddof=1, 5/5 controles, 0/5 < 2,5
val mean/sd/min/max: 2.68636 0.003898 2.6834 2.692
test mean/sd/min/max: 2.7346 0.009214 2.7198 2.7443
  ```

- **bash** `{"command": "python3 - <<'EOF'\nmd = open('reports/rapport-n2-seeds-n5.md', encoding='utf-8').read().splitlines()\nassert len(md) >= 10\nhead = '\\n'.join(md[:10]).lower()\nfor kw in ['2,6864', '2,7346', '0,0039', '0,0092', 'mesure', 'dispositif', 'contrôle négatif', 'pourrait le rendre faux']:\n    … [227 caractères tronqués]`

  ```
first 10 lines OK, total lines 255
?? reports/n2-seeds-n5.json
?? reports/rapport-n2-seeds-n5.md
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N2 142 M graines 1–5 (n=5) terminé. Fichiers créés uniquement : reports/rapport-n2-seeds-n5.md et reports/n2-seeds-n5.json (JSON strict allow_nan=False, 20051 octets). Aucun fichier existant modifié, aucun git add/commit, en-cours/road … [2201 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Livraison de la fiche N2 graines 1–5 et du JSON strict
1. Fait — N2 142 M graines 1–5 (n=5) : val 2,6864 ± 0,0039 (min 2,6834, max 2,6920), test 2,7346 ± 0,0092 (min 2,7198, max 2,7443) ; 0/5 graine < 2,5 (manque 0,1864 val, 0,2346 test).
2. Fichiers — reports/rapport-n2-seeds-n5.md ; reports/n2-seeds-n5.json (créés seuls ; aucun existant modifié).
3. Mesure — script Python de relecture stricte + recalcul des 10 JSON sources (statistics.mean/stdev ddof=1, contrôles) : « VALIDATION FINALE OK: JSON strict sans NaN, 5 mesures conformes, stats ddof=1, 5/5 controles, 0/5 < 2,5 », exit 0.
4. Contrôle négatif — le seuil scientifique < 2,5 échoue pour les 5 graines (val min 2,6834, test min 2,7198) ; aucun contrôle de porte n'échoue (déterminisme, permutation 1932–2115 > 100, test > val, corpus intact).
5. Ce qui pourrait le rendre faux — n=5, une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo), entraînements CUDA non rejoués bit-à-bit, sidecar config non épinglé par sha256, incertitude du mètre sur 180 224 o non quantifiée, PPL n'est pas lecture.
6. Limites — non testé : autre lr/architecture/budget, autre corpus, n>5, graine négative dédiée, intervalle de confiance, généralisation 30B ; mètre CUDA-only non rejoué en CPU ; checkpoints work/ non suivis ; seed 1 en porte v1 vs seeds 2–5 v2 ; prereg réel prereg-n2-seeds.md (pas prereg-n2-seeds23.md).
7. Prochaine action — ne pas empiler les graines (effet ~0,004 vs manque 0,1834) ; suivre le levier nommé en amont : corpus propre plus large (3,24 Mo ≈ 10 époques).
8. Diff d'état — en-cours (non écrit) : « N2 142 M graines 1–5 (n=5) : val 2,6864 ± 0,0039, test 2,7346 ± 0,0092, 0/5 < 2,5 (manque 0,1834) ; contrôles OK (déterminisme, permutation, test > val, corpus) ; variabilité faible ; prochain levier : corpus propre plus large. »
9. Commit — aucun (pas de git add).
10. Blocage — aucun.

