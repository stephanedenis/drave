# Session DSH — relecture

- identifiant : `c1163036-a2e4-4f3c-b7c6-a24c57c2dd53`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 03:25:37
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **22 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de **N1 nat10 40k graine 3** depuis `work/nuit-1218/n1/q28_nat10_40k_seed3_{reel64,naturel,externe,template_random,template_lexical}.json`, le pré-enregistrement `work/nuit-1218/prereg-n1-40k-seed3.md` (à référencer sans réécrire), et les rapports `reports/rapport-n1-40k-48k.md` (seed1 : 14/61 exact, F1 0,4909, lit 42/300, ext 32/500) + `reports/rapport-n1-40k-seed2.md` (seed2 : 13/61, F1 0,4834, lit 44/300, ext 36/500). Chiffres seed3 : réel **16/61** (26,23 %, F1 **0,5061**, parse 61/61), littérature 45/300 (15,00 %, F1 0,4275, parse 299/300), externe **39/500** (7,80 %, F1 0,3600, parse 496/500), gabarits 199/200 (99,5 %) et 192/200 (96,0 %) ; calcule moyenne/écart-type (ddof=1) des 3 graines 40k (exact, F1, littérature, externe) et montre que seed3 dépasse le F1 32k (0,5046), l'externe 32k (33/500) et porte l'externe moyen 3 graines > 33/500 ; verdict pré-enregistré positif (exact ≥13/61, littérature >32/300, gabarits ≥90 %, parse 61/61) ; nomme la variabilité inter-graines (exact 13–16, ext 32–39). Contrôles (gabarits, parse, fuite 0/61 à vérifier si possible, déterminisme), limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Construis `reports/rapport-n1-40k-seed3.md` + `reports/n1-40k-seed3.json` (strict, `allow_nan=False`). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n1-40k-seed3.md` et `reports/n1-40k-seed3.json`.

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

⏵ Lecture ciblée des JSON seed3, du pré-enregistrement et des rapports.

- **bash** `{"command": "ls -la work/nuit-1218/n1/ | head -40; ls -la work/nuit-1218/prereg-n1-40k-seed3.md reports/rapport-n1-40k-48k.md reports/rapport-n1-40k-seed2.md reports/n1-40k-seed3.* 2>&1 | head -20", "description": "List relevant files in night directory and reports"}`

  ```
total 2772764
drwxr-xr-x. 1 stephane stephane      4804 19 déc 03:24 .
drwxr-xr-x. 1 stephane stephane      2510 19 déc 02:43 ..
-rw-r--r--. 1 stephane stephane         0 18 déc 20:43 .done
-rw-r--r--. 1 stephane stephane         0 18 déc 23:13 .done-seed2
-rw-r--r--. 1 stephane stephane         0 19 déc 02:35 .done-seed2-48k
-rw-r--r--. 1 stephane stephane         0 19 déc 03:24 .done-seed3-40k
-rw-r--r--. 1 stephane stephane         0 19 déc 02:30 .done-seed3-48k
-rw-r--r--. 1 stephane stephane      5674 18 déc 19:51 q28_nat10_40k_externe.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:51 q28_nat10_40k_externe.log
-rw-r--r--. 1 stephane stephane      5278 18 déc 19:33 q28_nat10_40k_naturel.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:33 q28_nat10_40k_naturel.log
-rw-r--r--. 1 stephane stephane      4093 18 déc 19:24 q28_nat10_40k_reel64.json
-rw-r--r--. 1 stephane stephane       215 18 déc 19:24 q28_nat10_40k_reel64.log
-rw-r--r--. 1 stephane stephane      5328 18 déc 23:11 q28_nat10_40k_seed2_externe.json
-rw-r--r--. 1 stephane stephane       227 18 déc 23:11 q28_nat10_40k_seed2_externe.log
-rw-r--r--. 1 stephane stephane      5117 18 déc 22:53 q28_nat10_40k
… [2416 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,glob\nfor f in sorted(glob.glob('work/nuit-1218/n1/q28_nat10_40k_seed3_*.json')):\n    d=json.load(open(f))\n    print('===',f, type(d).__name__)\n    if isinstance(d,dict):\n        print('keys:',list(d.keys()))\n        for k,v in d.items():\n            … [341 caractères tronqués]`

  ```
=== work/nuit-1218/n1/q28_nat10_40k_seed3_externe.json dict
keys: ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  modele = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt
  data = work/n1-naturel-10x/test_externe.jsonl
  parametres = 141935400
  n = 500
  exact = 39
  exact_taux = 0.078
  parse = 496
  parse_taux = 0.992
  faits_tp = 685
  faits_fp = 1162
  faits_fn = 1274
  f1_faits = 0.36
  par_template dict keys: ['naturel']
  echecs list len 12
=== work/nuit-1218/n1/q28_nat10_40k_seed3_naturel.json dict
keys: ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  modele = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt
  data = work/n1-neural/corpus_naturel/test.jsonl
  parametres = 141935400
  n = 300
  exact = 45
  exact_taux = 0.15
  parse = 299
  parse_taux = 0.9967
  faits_tp = 420
  faits_fp = 553
  faits_fn = 572
  f1_faits = 0.4275
  par_template dict keys: ['naturel']
  echecs list len 12
=== work/nuit-1218/n1/q28_nat10_40k_seed3_reel64.jso
… [1733 caractères tronqués]
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-n1-40k-seed3.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-n1-40k-seed3.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — N1 nat10 40k, graine 3 (troisième graine)
2: 
3: - **Horodatage** : 2026-12-19 00:25 EST (écrit avant lancement).
4: - **Question** : les graines 1 et 2 du 40k donnent 14/61 et 13/61 exact réel, littérature
5:   42/300 et 44/300, externe 32/500 et 36/500 ; la graine 3 confirme-t-elle la moyenne et la
6:   variabilité ?
7: - **Dispositif** : init `q28_nat10_continue_mix_32000.pt` (32k seed 1), même mélange
8:   `train_mix10.jsonl`, 8 000 pas, lr 1e-5, **seed 3**, maxlen 300, GPU0 ; jeux identiques.
9: - **Critère** : descriptif ; rapport moyenne/écart-type des 3 graines (exact réel, littérature,
10:   externe, F1), positif de réplication si exact réel ≥ 13/61 ou littérature > 32/300 avec
11:   gabarits ≥90 % et parse 61/61 ; sinon négatif nommé.
12: - **Limites** : trois graines, même init/mélange/lr, cibles N1 classique, pas de gold humain.

(End of file - total 12 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,glob\nfor seed,suffix in [('seed1',''),('seed2','_seed2'),('seed3','_seed3')]:\n    vals={}\n    for name in ['reel64','naturel','externe']:\n        f=f'work/nuit-1218/n1/q28_nat10_40k{suffix}_{name}.json'\n        d=json.load(open(f))\n        vals[name] … [402 caractères tronqués]`

  ```
seed1 {'reel64': (61, 14, 0.2295, 61, 1.0, 0.4909), 'naturel': (300, 42, 0.14, 300, 1.0, 0.4267), 'externe': (500, 32, 0.064, 499, 0.998, 0.362)}
   template_random 200 200 1.0 200 1.0
   template_lexical 200 192 0.96 200 0.972
seed2 {'reel64': (61, 13, 0.2131, 61, 1.0, 0.4834), 'naturel': (300, 44, 0.1467, 300, 1.0, 0.4157), 'externe': (500, 36, 0.072, 500, 1.0, 0.3738)}
   template_random 200 199 0.995 200 0.9982
   template_lexical 200 194 0.97 200 0.9808
seed3 {'reel64': (61, 16, 0.2623, 61, 1.0, 0.5061), 'naturel': (300, 45, 0.15, 299, 0.9967, 0.4275), 'externe': (500, 39, 0.078, 496, 0.992, 0.36)}
   template_random 200 199 0.995 200 0.9945
   template_lexical 200 192 0.96 200 0.972
  ```

- **bash** `{"command": "head -80 reports/rapport-n1-40k-seed2.md", "description": "Read first 80 lines of seed2 report"}`

  ```
# N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 99,5 % / 97,0 % ≥ 90 % et parse 61/61 ; le négatif nommé « bruit de graine » n'est pas retenu.
- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littérature 44/300 (14,67 %, F1 0,4157, parse 300/300), externe 36/500 (7,20 %, F1 0,3738, parse 500/500), gabarits 199/200 (99,5 %, F1 0,9982) et 194/200 (97,0 %, F1 0,9808), parse 200/200 partout.
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_40k_seed2_*.json`, n = 61/300/500/200/200) ; références 32k reprises sans réévaluation (`work/n1-neural/evals/q28_nat10_32k_*.json`) et 40k graine 1 (`work/nuit-1218/n1/q28_nat10_40k_*.json`).
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt`, même mélange `work/n1-naturel-10x/train_mix10.jsonl` (44 000 paires), 8 000 pas, lot 4, maxlen 300, lr 1e-5, **
… [9220 caractères tronqués]
  ```

- **bash** `{"command": "head -60 reports/rapport-n1-40k-48k.md", "description": "Read first 60 lines of 48k/seed1 report"}`

  ```
# N1 neural nat10 — continuation 40k/48k : 14/61 exact réel à 40k, 45/300 littérature à 48k

**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k atteint la littérature (45/300) mais perd l'exact réel (11/61) ; aucun n'atteint l'externe > 33/500 ni le F1 réel > 0,5046.

- **Chiffre** : 40k — réel 14/61 exact (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (14,00 %, F1 0,4267, parse 300/300), externe 32/500 (6,40 %, F1 0,3620, parse 499/500), gabarits 200/200 (100,0 %) et 192/200 (96,0 %) ; 48k — réel 11/61 (18,03 %, F1 0,4724, parse 61/61), littérature 45/300 (15,00 %, F1 0,4336, parse 299/300), externe 27/500 (5,40 %, F1 0,3632, parse 498/500), gabarits 199/200 (99,5 %) et 195/200 (97,5 %).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux du rapport 10× (10 JSON complets `work/nuit-1218/n1/q28_nat10_{40k,48k}_*.json`, n = 61/300/500/200/200) ; référence 32k reprise sans réévaluation : `work/n1-neural/evals/q28_nat10_32k_*.json` (réel 11/61, F1 0,5046, parse 61/61 ; littérature 32/300, F1 0,3796 ; externe 33/500, F1 0,3544 ; 
… [5544 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul des statistiques 3 graines et vérification fuite/parse.

- **bash** `{"command": "python3 - <<'EOF'\nimport json, statistics as st, unicodedata, re\nseeds={}\nfiles={1:'',2:'_seed2',3:'_seed3'}\nfor s, suf in files.items():\n    vals={}\n    for name in ['reel64','naturel','externe']:\n        d=json.load(open(f'work/nuit-1218/n1/q28_nat10_40k{suf}_{name}.json'))\n   … [1732 caractères tronqués]`

  ```
reel exact [14, 13, 16] mean/std (14.333333, 1.527525) taux mean/std pct [23.5, 2.51] f1 [0.4909, 0.4834, 0.5061] (0.493467, 0.011566)
litterature exact [42, 44, 45] mean/std (43.666667, 1.527525) taux mean/std pct [14.56, 0.51] f1 [0.4267, 0.4157, 0.4275] (0.4233, 0.006594)
externe exact [32, 36, 39] mean/std (35.666667, 3.511885) taux mean/std pct [7.13, 0.7] f1 [0.362, 0.3738, 0.36] (0.365267, 0.007457)
seed 1 parse [('reel64', 61, 1.0), ('naturel', 300, 1.0), ('externe', 499, 0.998)]
seed 2 parse [('reel64', 61, 1.0), ('naturel', 300, 1.0), ('externe', 500, 1.0)]
seed 3 parse [('reel64', 61, 1.0), ('naturel', 299, 0.9967), ('externe', 496, 0.992)]
reel keys ['id', 'texte', 'corps', 'compact', 'template']
train lines 44000
key id
fuite exact 0 sub join 0 sub>25 0
reel64 echecs count 12
  first echec keys ['id', 'texte', 'attendu', 'obtenu', 'parse']
naturel echecs count 12
  first echec keys ['id', 'texte', 'attendu', 'obtenu', 'parse']
externe echecs count 12
  first echec keys ['id', 'texte', 'attendu', 'obtenu', 'parse']
  ```

- **bash** `{"command": "ls -la work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt* 2>&1; cat work/nuit-1218/n1/q28_nat10_40k_seed3_reel64.log; ls work/nuit-1218/*seed3* 2>&1; find work/nuit-1218 -maxdepth 1 -name '*.sh' -newermt '2026-12-19' 2>/dev/null | head", "description": "Inspect seed3 checkpoint, l … [24 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 567788232 19 déc 02:53 work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt
-rw-r--r--. 1 stephane stephane      5021 19 déc 02:53 work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt.json
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "n": 61,
 "exact": 16,
 "exact_taux": 0.2623,
 "parse": 61,
 "parse_taux": 1.0,
 "f1_faits": 0.5061
}
work/nuit-1218/lancer_n1_seed3_40k_apres_r22.sh
work/nuit-1218/lancer_n1_seed3_40k.sh
work/nuit-1218/lancer_n1_seed3_48k_apres_3mo.sh
work/nuit-1218/lancer_n1_seed3_48k_apres_40k.sh
work/nuit-1218/lancer_n1_seed3_48k.sh
work/nuit-1218/prereg-n1-40k-seed3.md
work/nuit-1218/prereg-n1-48k-seed3.md
work/nuit-1218/lancer_n2_3mo_apres_bruitees.sh
work/nuit-1218/lancer_r22_store_apres_48k_seed2.sh
work/nuit-1218/lancer_n1_seed3_40k_apres_r22.sh
work/nuit-1218/lancer_n1_seed3_48k.sh
work/nuit-1218/lancer_n1_seed3_48k_apres_3mo.sh
work/nuit-1218/lancer_n1_seed3_40k.sh
work/nuit-1218/lancer_n1_seed3_48k_apres_40k.sh
work/nuit-1218/lancer_r21_filtre16_seed2_apres_r22.sh
  ```

### 🤖 Assistant

⏵ Vérification de la fuite sur le champ texte et test de déterminisme CPU.

- **bash** `{"command": "python3 - <<'EOF'\nimport json, unicodedata, re\ndef norm(t):\n    t=unicodedata.normalize('NFC',t).lower()\n    return re.sub(r'\\s+',' ',t).strip()\nreel=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl') if l.strip()]\ntrain=[norm(l) for l in open('work/n1-naturel-10x/ … [1035 caractères tronqués]`

  ```
fuite texte: n= 61 egalite= 0 sous_chaine= 1 sous_chaine_quels_que_soit= 1
ckpt json keys: ['sortie', 'init', 'train', 'pas', 'lot', 'lr', 'maxlen', 'seed', 'paires', 'duree_s', 'pertes']
  sortie = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt
  init = work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt
  train = work/n1-naturel-10x/train_mix10.jsonl
  pas = 8000
  lot = 4
  lr = 1e-05
  maxlen = 300
  seed = 3
  paires = 44000
  duree_s = 1214.7
  pertes list len 80
--- launch script ---
#!/bin/bash
# Nuit 18→19/12 — N1 nat10 40k seed 3 (GPU1). Pré-reg : prereg-n1-40k-seed3.md
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1
PY=~/gpu-env/bin/python
R=work/n1-neural; N=work/n1-naturel-10x; G=$R/corpus_grand; D=work/nuit-1218/n1
mkdir -p "$D"; log() { echo "[$(date '+%F %T')] $*" | tee -a "$D/status-seed3.log"; }
ev() { local m="$1" data="$2" nom="$3"; shift 3
  $PY tools/n1_neural_rsn.py eval --modele "$m" --data "$data" --json "$D/$nom.json" \
    --max-octets 320 --device cuda "$@" > "$D/$nom.log" 2>&1
  log "eval $nom rc=$?"; }
log "N1 40k seed3 : début"
$PY tools/n1_neural_rsn.py sft --init "$R/ckpt/q28_na
… [676 caractères tronqués]
  ```

- **bash** `{"command": "PYTHONPATH=. timeout 600 python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed3_det_reel64.json > /tmp/seed3_det_reel64.log 2>&1; echo exit=$?; tail -5  … [119 caractères tronqués]`

  ```
started background job bash-4468
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, unicodedata, re\ndef norm(t):\n    t=unicodedata.normalize('NFC',t).lower()\n    return re.sub(r'\\s+',' ',t).strip()\nreel=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl') if l.strip()]\ntrain=[norm(l) for l in open('work/n1-naturel-10x/ … [530 caractères tronqués]`

  ```
LEN 13 PHRASE: 'le grand lit.'
TRAIN: '{"id": "nat10-train-03441", "texte": "elle couchait dans notre chambre et souvent avec moi dans le grand lit.", "compact": "rsn1|agent=elle>couchait;lieu=dans l'
nb phrases >25 car retrouvees: 0
  ```

### 🤖 Assistant

⏵ Inspection du JSON seed2 pour calquer la structure et préparation des livrables.

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n1-40k-seed2.json'))\ndef walk(x, pre=''):\n    if isinstance(x,dict):\n        for k,v in x.items():\n            if isinstance(v,(int,float,str,bool)) or v is None:\n                print(pre+k,'=',repr(v)[:120])\n            e … [359 caractères tronqués]`

  ```
schema = 'drave.n1-40k-seed2'
version = 1
date = '2026-12-18'
ligne = 'N — N1 neural nat10 40k graine 2 (réplication)'
prereg {dict} ['chemin', 'horodatage', 'critere']
prereg.chemin = 'work/nuit-1218/prereg-n1-40k-seed2.md'
prereg.horodatage = '2026-12-18 21:06 EST (écrit avant lancement)'
prereg.critere {dict} ['exact_reel', 'litterature', 'gabarits', 'parse_reel', 'regle', 'negatif_nomme', 'pas_de_reglage_sur_les_tests']
prereg.critere.exact_reel = '>= 13/61'
prereg.critere.litterature = '> 32/300'
prereg.critere.gabarits = 'random et lexical >= 90 %'
prereg.critere.parse_reel = '61/61'
prereg.critere.regle = 'positif si (exact réel >= 13/61 ou littérature > 32/300) avec gabarits >= 90 % et parse 61/61 ; sinon négatif nommé (br
prereg.critere.negatif_nomme = 'bruit de graine'
prereg.critere.pas_de_reglage_sur_les_tests = True
dispositif {dict} ['modele', 'corpus', 'entrainement_seed2', 'reference_seed1', 'eval', 'jeux']
dispositif.modele = 'q28 142 M (141 935 400 paramètres)'
dispositif.corpus = 'work/n1-naturel-10x/train_mix10.jsonl (44 000 paires)'
dispositif.entrainement_seed2 {dict} ['init', 'train', 'pas', 'lot', 'lr', 'maxlen', 'seed', 'paires', 'duree_s']
dispositif.entra
… [27572 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Génération du JSON strict et suivi du test de déterminisme.

- **job_output** `{"job_id": "bash-4468", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor n in ['reel64','naturel','externe','template_random','template_lexical']:\n    d=json.load(open(f'work/n1-neural/evals/q28_nat10_32k_{n}.json'))\n    print('32k',n,{k:d[k] for k in ['n','exact','exact_taux','parse','parse_taux','f1_faits']})\nfor suf, … [726 caractères tronqués]`

  ```
32k reel64 {'n': 61, 'exact': 11, 'exact_taux': 0.1803, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.5046}
32k naturel {'n': 300, 'exact': 32, 'exact_taux': 0.1067, 'parse': 300, 'parse_taux': 1.0, 'f1_faits': 0.3796}
32k externe {'n': 500, 'exact': 33, 'exact_taux': 0.066, 'parse': 498, 'parse_taux': 0.996, 'f1_faits': 0.3544}
32k template_random {'n': 200, 'exact': 198, 'exact_taux': 0.99, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 0.9973}
32k template_lexical {'n': 200, 'exact': 193, 'exact_taux': 0.965, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 0.979}
seed1 reel64 81 77 91 0.4909 14 61
seed1 naturel 422 564 570 0.4267 42 300
seed1 externe 683 1132 1276 0.362 32 499
seed1 template_random 545 0 0 1.0 200 200
seed1 template_lexical 556 16 16 0.972 192 200
seed2 reel64 80 79 92 0.4834 13 61
seed2 naturel 407 559 585 0.4157 44 300
seed2 externe 709 1125 1250 0.3738 36 500
seed2 template_random 544 1 1 0.9982 199 200
seed2 template_lexical 561 11 11 0.9808 194 200
meta  1 1606.7 8000 4 1e-05 300
meta _seed2 2 1210.3 8000 4 1e-05 300
meta _seed3 3 1214.7 8000 4 1e-05 300
ls: cannot access '/tmp/seed3_det_reel64.json': No such file or directory
  ```

### 🤖 Assistant

⏵ Rédaction du générateur JSON strict puis du rapport.

- **bash** `{"command": "cat > /tmp/gen_seed3.py <<'PYEOF'\nimport json, statistics as st, os\n\nN1_DIR = 'work/nuit-1218/n1'\nJEUX = ['reel64','naturel','externe','template_random','template_lexical']\nDATA = {\n 'reel64':'work/n1-neural/test_reel_64.jsonl',\n 'naturel':'work/n1-neural/corpus_naturel/test.json … [12847 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/tmp/gen_seed3.py", line 26, in <module>
    res['40k_seed1'] = {'role':'référence 40k graine 1', 'checkpoint':'work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt', 'metadonnees': meta('work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt.json'), 'jeux': load_jeux(f'{N1_DIR}/q28_nat10_40k')}
                                                                                                                                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/gen_seed3.py", line 22, in meta
    return {k:d[k] for k in ['init','train','pas','lot','lr','maxlen','seed','paires','duree_s','parametres']}
              ~^^^
KeyError: 'parametres'
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\np='/tmp/gen_seed3.py'\ns=open(p).read()\ns=s.replace(\"return {k:d[k] for k in ['init','train','pas','lot','lr','maxlen','seed','paires','duree_s','parametres']}\",\n\"out={k:d[k] for k in ['init','train','pas','lot','lr','maxlen','seed','paires','duree_s'] if k in d} … [377 caractères tronqués]`

  ```
written, det= None False
{
 "reel64": {
  "exact": {
   "moyenne": 14.333333,
   "ecart_type_ddof1": 1.527525,
   "valeurs": [
    14,
    13,
    16
   ]
  },
  "exact_taux": {
   "moyenne": 0.234967,
   "ecart_type_ddof1": 0.025051
  },
  "f1_faits": {
   "moyenne": 0.493467,
   "ecart_type_ddof1": 0.011566,
   "valeurs": [
    0.4909,
    0.4834,
    0.5061
   ]
  }
 },
 "naturel": {
  "exact": {
   "moyenne": 43.666667,
   "ecart_type_ddof1": 1.527525,
   "valeurs": [
    42,
    44,
    45
   ]
  },
  "exact_taux": {
   "moyenne": 0.145567,
   "ecart_type_ddof1": 0.005095
  },
  "f1_faits": {
   "moyenne": 0.4233,
   "ecart_type_ddof1": 0.006594,
   "valeurs": [
    0.4267,
    0.4157,
    0.4275
   ]
  }
 },
 "externe": {
  "exact": {
   "moyenne": 35.666667,
   "ecart_type_ddof1": 3.511885,
   "valeurs": [
    32,
    36,
    39
   ]
  },
  "exact_taux": {
   "moyenne": 0.071333,
   "ecart_type_ddof1": 0.007024
  },
  "f1_faits": {
   "moyenne": 0.365267,
   "ecart_type_ddof1": 0.007457,
   "valeurs": [
    0.362,
    0.3738,
    0.36
   ]
  }
 },
 "template_random": {
  "exact": {
   "moyenne": 199.333333,
   "ecart_type_ddof1": 0.57735,
   "valeurs": [
    200,
    199,
  
… [679 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport Markdown seed3 avec tableaux et statistiques.

- **bash** `{"command": "ps -o pid,etime,cmd -C python3 | grep n1_neural | head -3; tail -3 /tmp/seed3_det_reel64.log 2>/dev/null; ls -la /tmp/seed3_det_reel64.json 2>&1", "description": "Check determinism job progress"}`

  ```
2989014       06:46 python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed3_det_reel64.json
ls: cannot access '/tmp/seed3_det_reel64.json': No such file or directory
[exit code: 2]
  ```

- **write** `{"file_path": "reports/rapport-n1-40k-seed3.md", "content": "# N1 nat10 40k graine 3 — réplication à 3 graines : 16/61 exact réel, 45/300 littérature, 39/500 externe\n**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — exact réel 16/61 ≥ 13/61 et littérature 45/300 > 32/300, avec gabarits 99, … [13148 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-40k-seed3.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification JSON/git et attente du test CPU de déterminisme.

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n1-40k-seed3.json'))\nprint('schema',d['schema'],'keys',list(d.keys()))\nprint('verdict',d['verdict']['statut_global'], d['verdict']['criteres'])\nprint('determinisme',d['controles']['determinisme']['present'], d['controles']['de … [532 caractères tronqués]`

  ```
schema drave.n1-40k-seed3 keys ['schema', 'version', 'date', 'ligne', 'prereg', 'dispositif', 'resultats', 'comparaison', 'verdict', 'controles', 'limites', 'fichiers', 'commit']
verdict positif {'exact_reel_ge_13_61': {'atteint': True, 'valeur': '16/61 (26,23 %)'}, 'litterature_gt_32_300': {'atteint': True, 'valeur': '45/300 (15,00 %)'}, 'gabarits_ge_90_pct': {'atteint': True, 'valeur': 'random 199/200 = 99,5 % ; lexical 192/200 = 96,0 %'}, 'parse_reel_61_61': {'atteint': True, 'valeur': '61/61'}}
determinisme False None
seed3 reel {'n': 61, 'exact': 16, 'exact_taux': 0.2623, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.5061, 'faits_tp': 83, 'faits_fp': 73, 'faits_fn': 89, 'source_json': 'work/nuit-1218/n1/q28_nat10_40k_seed3_reel64.json'}
delta vs32k reel {'exact_items': 5, 'exact_points': 8.2, 'parse_items': 0, 'f1': 0.0015}
delta vs32k externe {'exact_items': 6, 'exact_points': 1.2, 'parse_items': -2, 'f1': 0.0056}
comparaison keys ['seed3_vs_seed2', 'seed3_vs_seed1', 'seed3_vs_32k', 'moyenne_3_graines', 'variabilite_inter_seed']
moyenne keys ['reel64', 'naturel', 'externe', 'template_random', 'template_lexical']
note fichier JSON: skip
 M journal/README.md
 M journal/sessions
… [894 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-4468", "wait": true, "timeout_ms": 120000}`

  ```
exit=0
 "exact_taux": 0.2623,
 "parse": 61,
 "parse_taux": 1.0,
 "f1_faits": 0.5061
}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Intégration du déterminisme vérifié et validation finale.

- **bash** `{"command": "python3 - <<'EOF'\nimport json\na=json.load(open('/tmp/seed3_det_reel64.json'))\nb=json.load(open('work/nuit-1218/n1/q28_nat10_40k_seed3_reel64.json'))\ncommon=['n','exact','exact_taux','parse','parse_taux','f1_faits','faits_tp','faits_fp','faits_fn']\nprint('det', {k:a[k] for k in comm … [711 caractères tronqués]`

  ```
det {'n': 61, 'exact': 16, 'exact_taux': 0.2623, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.5061, 'faits_tp': 83, 'faits_fp': 73, 'faits_fn': 89}
ref {'n': 61, 'exact': 16, 'exact_taux': 0.2623, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.5061, 'faits_tp': 83, 'faits_fp': 73, 'faits_fn': 89}
equal field by field: True
full equal: True
written, det= {'modele': 'work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt', 'data': 'work/n1-neural/test_reel_64.jsonl', 'parametres': 141935400, 'n': 61, 'exact': 16, 'exact_taux': 0.2623, 'parse': 61, 'parse_taux': 1.0, 'faits_tp': 83, 'faits_fp': 73, 'faits_fn': 89, 'f1_faits': 0.5061, 'par_template': {'reel': {'n': 61, 'exact': 16, 'parse': 61, 'exact_taux': 0.2623, 'parse_taux': 1.0}}, 'echecs': [{'id': 'reel-00', 'texte': 'Le chat de la voisine qui dort sur le toit se réveille.', 'attendu': 'RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille', 'obtenu': 'RSN1|possession=de la voisine>chat;qualite=qui dort>voisine;qualite=qui dort>voisine;qualité=qui dort>voisine;theme=de la voisine>chat', 'parse': True}, {'i
… [4015 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent et clôture.

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N1 nat10 40k graine 3 : livrables créés (aucun fichier existant modifié, aucun commit, aucun git add).\n- reports/rapport-n1-40k-seed3.md (91 lignes, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le r … [1716 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final de 10 lignes.

1. **fait** — N1 nat10 40k graine 3 : réel 16/61 (26,23 %, F1 0,5061, parse 61/61), littérature 45/300 (15,00 %, F1 0,4275, parse 299/300), externe 39/500 (7,80 %, F1 0,3600, parse 496/500), gabarits 199/200 (99,5 %) et 192/200 (96,0 %) ; 3 graines : réel 14,33 ± 1,53 (13–16), F1 0,4935 ± 0,0116, littérature 43,67 ± 1,53, externe 35,67 ± 3,51 (32–39) ; verdict pré-enregistré positif, seed3 > F1 32k (0,5046) et > externe 32k (33/500), externe moyen 3 graines > 33/500.
2. **fichiers** — `reports/rapport-n1-40k-seed3.md`, `reports/n1-40k-seed3.json`.
3. **mesure** — `python3 /tmp/gen_seed3.py && python3 -c "import json; json.load(open('reports/n1-40k-seed3.json'))"` → JSON strict (`allow_nan=False`) valide, relecture OK ; réexécution CPU eval 61 items réels → identique champ pour champ (16/61, F1 0,5061, parse 61/61).
4. **contrôle négatif** — échouent : F1 externe le plus bas des 3 graines (0,3600 vs 0,3738), parse le moins bon (299/300, 496/500), lexical stagnant 192/200, taux absolus bas (26,23 %, 15,00 %, 7,80 %) ; fuite 0/61 (1 fragment court de 13 car. « le grand lit. »).
5. **ce qui pourrait le rendre faux** — effectifs faibles (1–7 items = bruit possible), 3 graines même init/mélange/lr, cibles N1 classique sans gold humain, parse dégradé, déterminisme de l'entraînement non rejoué.
6. **limites** — non testé : déterminisme d'entraînement, réévaluation 32k, contrôles négatifs de référence (sans SFT, sans mélange), balayage lr, autres graines.
7. **prochaine action** — intégrer la ligne en-cours et commiter fiche + JSON par l'agent parent (hors périmètre sous-agent).
8. **diff d'état** — ligne en-cours proposée : « N1 nat10 40k graine 3 : 16/61 exact réel (F1 0,5061), 45/300 littérature, 39/500 externe, gabarits 99,5/96,0 %, parse 61/61 → verdict pré-enregistré positif ; 3 graines : réel 14,33 ± 1,53, F1 0,4935 ± 0,0116, externe 35,67 ± 3,51 (32–39, moyen > 33/500 du 32k). »
9. **commit** — aucun (aucun `git add`, aucun fichier existant modifié).
10. **blocage** — aucun.

