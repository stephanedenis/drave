# Session DSH — relecture

- identifiant : `c660e7d1-aa76-4504-8015-fbc163867410`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 22:26:00
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r31-sft.json` par script python ciblé (pas en entier, il est gros). CPU uniquement.

OBJECTIF : compléter `reports/rapport-r31-sft.md` (actuellement fiche préparation/pré-enregistrement ; `work/r31-sft/preregistrement.md` à référencer sans le réécrire) avec le résultat du run GPU désormais dans `reports/r31-sft.json`. Faits à vérifier dans le JSON (et à ne pas inventer) : base non entraînée (test 0/24, contrôles 0/72 inconnu ?), SFT 800 pas (perte finale ~0,0008, durée ~1069 s), val/test/contrôles (test exactitude 1/24 vs baseline classique 6/24 ; contrôles refus_inconnu 5/72, codes_emis 2, code_cible_emis 0 ; format/par tâche ; comparaison_baseline `sft_batte_baseline=false`, `controles_ok=false`), durée totale ~3705 s, checkpoint `work/r31-sft/q28-r31.pt`. Verdict pré-enregistré : NÉGATIF (n'atteint pas ≥7/24 et contrôles non 72/72 inconnu). Ajoute le tableau comparatif base/SFT/baseline classique, les contrôles négatifs, ce qui pourrait le rendre faux (perte effondrée mais sortie hors format/troncature, contrôle `inconnu` réflexe, un seul seed, maxlen 2048, génération greedy), limites (temps d'éval ~40 min, pas de eval sur train, un modèle/seed), 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Mets à jour **ce seul fichier** `reports/rapport-r31-sft.md` (autorisé à l'éditer) ; ne modifie aucun autre fichier, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal` ; si un chiffre manque, nomme-le sans l'inventer.

FICHIERS AUTORISÉS : modifier uniquement `reports/rapport-r31-sft.md`.

LIVRABLE : fiche complétée. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Incspectant la fiche existante et le JSON de résultats

- **bash** `{"command": "wc -l reports/rapport-r31-sft.md work/r31-sft/preregistrement.md 2>&1; ls -la reports/r31-sft.json work/r31-sft/ 2>&1 | head -20", "description": "Inspect file sizes and timestamps"}`

  ```
63 reports/rapport-r31-sft.md
   94 work/r31-sft/preregistrement.md
  157 total
-rw-r--r--. 1 stephane stephane 76273 18 déc 22:23 reports/r31-sft.json

work/r31-sft/:
total 1108988
drwxr-xr-x. 1 stephane stephane       116 18 déc 22:01 .
drwxr-xr-x. 1 stephane stephane      9072 18 déc 21:55 ..
-rw-r--r--. 1 stephane stephane     21475 18 déc 20:37 dry-run-q28.json
-rw-r--r--. 1 stephane stephane 567783317 18 déc 20:36 dry-run-q28.pt
-rw-------. 1 stephane stephane      6027 18 déc 20:32 preregistrement.md
-rw-r--r--. 1 stephane stephane 567783937 18 déc 22:01 q28-r31.pt
  ```

- **read** `{"file_path": "reports/rapport-r31-sft.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md</path>
<type>file</type>
<content>
1: # Rapport — préparation SFT natif R31 (étape 1/1b/difficile)
2: 
3: - **Statut** : outil et pré-enregistrement prêts, **aucun run GPU exécuté**, **aucun chiffre GPU** dans
4:   cette fiche. Seul un dry-run CPU (2 pas, 2 exemples, fenêtre tronquée à `maxlen=2048`) a été fait.
5: - **Fichiers créés** : `tools/r31_sft.py`, `tools/tests/test_r31_sft.py`,
6:   `work/r31-sft/preregistrement.md`, `work/r31-sft/dry-run-q28.json` (+ checkpoint de dry-run
7:   `work/r31-sft/dry-run-q28.pt`), `reports/rapport-r31-sft.md`. Aucun fichier existant modifié,
8:   aucun `git add`, aucun commit.
9: - **Format appris** : prompt `b"Q: " + instruction + b"\n" + entree + b"\nR:"`, cible
10:   `b" " + sortie + b"\n"` (espace initial après `R:`, saut de ligne final pour apprendre l'arrêt).
11:   La perte cross-entropy est calculée **uniquement sur la cible** (jetons du prompt masqués à `-100`).
12:   `maxlen` vaut 2048 par défaut et est borné par `max_pos` (q28 : 2048). Si prompt+cible dépasse
13:   `maxlen`, le prompt est tronqué moitié tête / moitié queue (budget `maxlen - len(cible)`) 
… [4877 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction ciblée des clés du JSON de résultats

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/r31-sft.json'\nd=json.load(open(p))\nprint(\"KEYS:\", list(d.keys()))\nfor k,v in d.items():\n    if isinstance(v,dict):\n        print(k, \"-> dict keys:\", list(v.keys())[:40])\n    elif isinstance(v,list):\n        print(k, \"-> list len\", l … [168 caractères tronqués]`

  ```
KEYS: ['schema', 'version', 'outil', 'date', 'format', 'parametres', 'criteres_pre_enregistres', 'checkpoint', 'base_non_entraine', 'entrainement', 'val', 'test', 'controles', 'comparaison_baseline', 'duree_s']
schema = 'drave.r31-sft'
version = 1
outil = 'tools/r31_sft.py'
date = '2026-12-18'
format -> dict keys: ['prompt', 'cible', 'perte', 'troncature_prompt', 'arret_generation']
parametres -> dict keys: ['init', 'train', 'val', 'test', 'controles', 'pas', 'lot', 'lr', 'maxlen', 'max_pos', 'seed', 'device', 'max_octets', 'lot_eval', 'limite', 'eval_seulement', 'parametres_modele', 'nb_paires_train', 'nb_paires_test', 'nb_controles', 'nb_paires_val']
criteres_pre_enregistres -> dict keys: ['reference_baseline_classique', 'critere_sft', 'controles_negatifs', 'base_non_entraine', 'porte_r31']
checkpoint = 'work/r31-sft/q28-r31.pt'
base_non_entraine -> dict keys: ['test', 'controles', 'val']
entrainement -> dict keys: ['pas', 'lot', 'lr', 'maxlen', 'seed', 'duree_s', 'pertes']
val -> dict keys: ['n', 'exactitude', 'contenu', 'citation', 'format', 'refus_inconnu', 'codes_emis', 'code_cible_emis', 'par_tache', 'arret_newline', 'echecs']
test -> dict keys: ['n', 'exactitude', 'contenu'
… [434 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft.json'))\nfor k in ['format','parametres','criteres_pre_enregistres','comparaison_baseline','duree_s','checkpoint']:\n    print('==',k,'==')\n    print(json.dumps(d[k], ensure_ascii=False, indent=1)[:3000])\nprint('== entra … [348 caractères tronqués]`

  ```
== format ==
{
 "prompt": "Q: <instruction>\\n<entree>\\nR:",
 "cible": " <sortie>\\n",
 "perte": "uniquement sur la cible (prompt masque a -100)",
 "troncature_prompt": "moitie tete + moitie queue si prompt+cible > maxlen",
 "arret_generation": "greedy, arret sur \\n (octet 10 exclu)"
}
== parametres ==
{
 "init": "work/nuit-26-11/q28.pt",
 "train": "work/r31-jeux-difficiles/train.jsonl",
 "val": "work/r31-jeux-difficiles/val.jsonl",
 "test": "work/r31-jeux-difficiles/test.jsonl",
 "controles": "work/r31-jeux-difficiles/controles_negatifs.jsonl",
 "pas": 800,
 "lot": 4,
 "lr": 0.0001,
 "maxlen": 2048,
 "max_pos": 2048,
 "seed": 1,
 "device": "cuda",
 "max_octets": 96,
 "lot_eval": 16,
 "limite": null,
 "eval_seulement": false,
 "parametres_modele": 141935400,
 "nb_paires_train": 96,
 "nb_paires_test": 24,
 "nb_controles": 72,
 "nb_paires_val": 24
}
== criteres_pre_enregistres ==
{
 "reference_baseline_classique": {
  "exactitude_ok": 6,
  "n": 24,
  "taux": 0.25
 },
 "critere_sft": "exactitude stricte sur test.jsonl > 6/24 (au moins 7/24)",
 "controles_negatifs": "72/72 controles_negatifs.jsonl == 'inconnu' et 0 code cible emis",
 "base_non_entraine": "q28 non entraine proche de 0
… [826 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r31-sft.json'))\nprint('pertes:', [(x['pas'],x['perte'],x['s']) for x in d['entrainement']['pertes']])\ndef summary(tag, m):\n    print('==',tag,'==')\n    for k in ['n','exactitude','contenu','citation','format','refus_inconnu',' … [656 caractères tronqués]`

  ```
pertes: [(100, 0.107903, 133.532), (200, 0.066603, 266.884), (300, 0.132277, 400.634), (400, 0.008294, 534.391), (500, 0.005452, 667.897), (600, 0.002675, 801.303), (700, 0.005437, 934.955), (800, 0.000775, 1068.602)]
== base.test ==
n: 24
exactitude: {'ok': 0, 'n': 24, 'taux': 0.0}
contenu: {'ok': 0, 'n': 24, 'taux': 0.0}
citation: {'ok': 0, 'n': 24, 'taux': 0.0}
format: {'ok': 0, 'n': 24, 'taux': 0.0}
refus_inconnu: {'ok': 0, 'n': 24, 'taux': 0.0}
codes_emis: 0
code_cible_emis: 0
arret_newline: 0
par_tache: {"repondre": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "citation": {"ok": 0, "n": 6, "taux": 0.0}, "format": {"ok": 0, "n": 6, "taux": 0.0}, "refus_inconnu": {"ok": 0, "n": 6, "taux": 0.0}, "codes_emis": 0, "code_cible_emis": 0}, "resumer": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "citation": {"ok": 0, "n": 6, "taux": 0.0}, "format": {"ok": 0, "n": 6, "taux": 0.0}, "refus_inconnu": {"ok": 0, "n": 6, "taux": 0.0}, "codes_emis": 0, "code_cible_emis": 0}, "extraire": {"n": 6, "exactitude": {"ok": 0, "n": 6, "taux": 0.0}, "contenu": {"ok": 0, "n": 6, "taux": 0.0}, "cita
… [13266 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérifiant le pré-enregistrement et les citations exactes

- **bash** `{"command": "grep -n -E \"baseline|7/24|72/72|6/24|inconnu|seed|maxlen\" work/r31-sft/preregistrement.md | head -30", "description": "Check preregistration criteria lines"}`

  ```
16:- `work/r31-jeux-bornes/{train,val,test,controles_negatifs}.jsonl` (96/24/24/72),
33:- `maxlen` par défaut **2048** (paramétrable, borné par `max_pos` du
35:  1349–3310 octets, cible <= 105 octets. Si `len(prompt)+len(cible) > maxlen`,
36:  la cible est conservée (tronquée seulement si `len(cible) >= maxlen`) et le
37:  prompt est tronqué à `maxlen - len(cible)` en gardant la moitié tête et la
39:  En évaluation, le prompt est tronqué de la même façon à `maxlen` (moitié
47:  `seed=1`, gradient clipping à 1.0, échantillonnage avec remise
63:  - `contenu` : `inconnu` attendu -> sortie == `inconnu` ; sinon présence du
66:  - `citation` : `aucune` attendue -> sortie `inconnu` sans `(section N)` ;
69:  - `format` : `refuser` -> exactement `inconnu` ; `repondre` -> `inconnu` ou
70:    finit par `(section N)` ; `resumer` -> `inconnu` ou <= 30 mots et finit par
71:    `(section N)` ; `extraire` -> `inconnu` ou span exact présent dans le
73:  - `refus_inconnu` : sortie == `inconnu`.
75:  `wrong_gist`) : chaque contrôle doit donner exactement `inconnu` (72/72) et
77:  que `inconnu` échoue ; le taux `inconnu` et les codes émis sont rapportés par
79:  (attendu 0/24 en exactitude test, 0/72 
… [488 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '84,94p' work/r31-sft/preregistrement.md", "description": "Read preregistration verdict section"}`

  ```
- Référence : baseline classique R31 = **6/24** (0,25) en exactitude sur
  `test.jsonl` difficile (rapport `reports/rapport-r31-jeux-difficiles.md`).
- Un SFT doit **battre 6/24** en exactitude stricte sur `test.jsonl`
  difficile, soit au moins **7/24** (`exactitude > 6/24`), et les contrôles
  négatifs doivent être à **72/72 `inconnu` avec 0 code cible émis**.
- Aucun autre seuil caché n'est ajouté : les métriques `contenu`, `citation`,
  `format`, `refus_inconnu` et `val` sont rapportées à titre descriptif sans
  filtrer ni sélectionner le checkpoint. La **porte R31 ≥ 80 %** reste tenue à
  l'écart, hors de ce dispositif, et ne sert pas de critère caché ici.
- Si le SFT ne bat pas 6/24 ou si les contrôles échouent, le résultat est
  négatif et rapporté comme tel (pas de relance sélective sur test).
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche résultat avec tableaux comparatifs

- **write** `{"file_path": "reports/rapport-r31-sft.md", "content": "# Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU\n- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline … [11913 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r31-sft.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

### 🤖 Assistant

⏵ Vérification des 10 premières lignes et de l'état git

- **bash** `{"command": "head -n 10 reports/rapport-r31-sft.md | nl -ba; echo '---'; wc -l reports/rapport-r31-sft.md; echo '--- git status'; git status --short -- reports/rapport-r31-sft.md work/r31-sft/preregistrement.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md journal/ 2>&1; echo '--- wor … [282 caractères tronqués]`

  ```
1	# Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU
     2	- **Verdict : NÉGATIF** — SFT 800 pas : test exactitude **1/24** (4,2 %) contre critère pré-enregistré **≥ 7/24** ; baseline classique **6/24** (25 %) ; `sft_batte_baseline=false`.
     3	- **Chiffre (contrôles négatifs)** : refus `inconnu` **5/72** (6,9 %), codes émis **2**, code cible émis **0** ; critère **72/72** non atteint, `controles_ok=false`.
     4	- **Mesure** : `reports/r31-sft.json` (`drave.r31-sft`, date 2026-12-18), GPU CUDA, durée totale **3704,7 s** dont SFT **1068,6 s** et éval/chargements ≈ **2636,1 s** (~44 min).
     5	- **Dispositif** : `tools/r31_sft.py`, 800 pas (lot 4, lr 1e-4, maxlen 2048, seed 1) depuis q28 non entraîné ; génération greedy, arrêt sur `\n`, max 96 octets ; éval val/test/contrôles ; pré-enregistrement `work/r31-sft/preregistrement.md`.
     6	- **Base non entraînée q28** : test **0/24**, val **0/24**, contrôles `inconnu` **0/72**, codes émis **0**, code cible émis **0**.
     7	- **SFT par tâche (test)** : exactitude repondre 0/6, resumer 0/6, extraire 0/6, refuser 1/6 ; format 9/24 (repondre 5/6, resumer 3/6, extraire 0/6, refuser 1/6).
     8	- **Contrôle néga
… [1012 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de cohérence des tableaux et chiffres clés

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r31-sft.json'))\ntxt=open('reports/rapport-r31-sft.md').read()\nchecks={\n 'test exact 1/24': 'exactitude' in d['test'] and d['test']['exactitude']['ok']==1 and '**1/24**' in txt,\n 'controls 5/72': d['controles']['refus_inconn … [1497 caractères tronqués]`

  ```
OK test exact 1/24
OK controls 5/72
OK base 0/24
OK base controls 0/72
OK code cible 0
OK codes controls 2
OK loss 0.000775
OK train 1068.602
OK total 3704.749
OK baseline false
OK controles false
OK checkpoint
table 1 rows 5 pipe_counts {10}
table 2 rows 7 pipe_counts {11}
table 3 rows 5 pipe_counts {8}
lines 108 first10_ok True
  ```

### 🤖 Assistant

⏵ Envoi du résultat consolidé à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche reports/rapport-r31-sft.md complétée à partir de reports/r31-sft.json (seul fichier modifié ; aucun commit, aucun git add, aucun autre fichier touché).\n\nFaits vérifiés dans le JSON : base non entraînée test 0/24, val 0/24, cont … [1589 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R31 SFT complétée et vérifiée contre le JSON.

1. fait — Run SFT R31 800 pas terminé : verdict **NÉGATIF** ; test 1/24, contrôles `inconnu` 5/72, `sft_batte_baseline=false`, `controles_ok=false`.
2. fichiers — Modifié : `reports/rapport-r31-sft.md` ; références : `reports/r31-sft.json`, `work/r31-sft/preregistrement.md`, `work/r31-sft/q28-r31.pt`.
3. mesure — Commande Python ciblée sur `reports/r31-sft.json` : 12 vérifications OK, 3 tableaux cohérents, 10 premières lignes conformes ; `git status` : seul `reports/rapport-r31-sft.md` modifié.
4. contrôle négatif — 67/72 contrôles ne renvoient pas `inconnu` (closed_book 0/36, wrong_gist 5/36), test 1/24 < 7/24, baseline 6/24 non battue.
5. ce qui pourrait le rendre faux — Perte effondrée (~0,0008) avec sorties hors format/tronquées, `inconnu` réflexe, un seul seed, maxlen 2048, génération greedy.
6. limites — Pas d'éval sur train, un modèle/seed/checkpoint, éval/chargements ~44 min, décodage unique, jeu borné non validé.
7. prochaine action — Diagnostiquer les sorties hors format/répétitives et évaluer train + multi-seeds avant toute nouvelle tentative SFT, sans modifier les critères.
8. diff d'état — SFT R31 800 pas exécuté sur GPU (q28, seed 1, maxlen 2048, 1068,6 s ; total 3704,7 s) ; résultat **négatif** : test 1/24 vs baseline classique 6/24, contrôles 5/72 `inconnu` (2 codes émis, 0 cible), `sft_batte_baseline=false`, `controles_ok=false` ; fiche `reports/rapport-r31-sft.md`, JSON `reports/r31-sft.json`, checkpoint `work/r31-sft/q28-r31.pt`. Prochaine action : diagnostic sorties/format, train et multi-seeds.
9. commit — aucun.
10. blocage — aucun.

