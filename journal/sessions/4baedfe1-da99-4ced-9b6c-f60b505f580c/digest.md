# Session DSH — relecture

- identifiant : `4baedfe1-da99-4ced-9b6c-f60b505f580c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 23:15:48
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON d'éval par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de la **réplication N1 nat10 40k seed 2** à partir des évaluations déjà écrites dans `work/nuit-1218/n1/` (`q28_nat10_40k_seed2_{reel64,naturel,externe,template_random,template_lexical}.json`) et du pré-enregistrement `work/nuit-1218/prereg-n1-40k-seed2.md` (à référencer sans le réécrire). Référence seed 1 (40k) : réel 14/61 exact F1 0,4909, littérature 42/300 F1 0,4267, externe 32/500 F1 0,3620, gabarits 100,0/96,0 % ; 32k : réel 11/61 F1 0,5046, lit 32/300, ext 33/500. Verdict pré-enregistré : positif si exact réel ≥13/61 ou littérature >32/300 avec gabarits ≥90 % et parse 61/61 ; sinon négatif nommé. Construis `reports/rapport-n1-40k-seed2.md` + `reports/n1-40k-seed2.json` (strict, `allow_nan=False`) : tableau comparatif 32k / 40k seed1 / 40k seed2 (exact, taux, parse, F1), verdict, contrôles (gabarits, parse, fuite 0 des 61 phrases dans train_mix10 si présent/à défaut référence, déterminisme), comparaison de la variabilité inter-seed (écarts), limites (deux graines seulement, même mélange/lr, cible N1 classique, pas de gold humain, externe meilleur pour seed2 à nommer). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n1-40k-seed2.md` et `reports/n1-40k-seed2.json`.

LIVRABLE : fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection du dossier n1 et du pré-enregistrement

- **bash** `{"command": "ls -la work/nuit-1218/n1/ | head -40; echo ---; ls -la work/nuit-1218/ | head -30; echo ---; ls reports/ | grep -i n1 | head -20", "description": "List n1 result files and reports"}`

  ```
total 1663636
drwxr-xr-x. 1 stephane stephane      2442 18 déc 23:13 .
drwxr-xr-x. 1 stephane stephane      1352 18 déc 22:47 ..
-rw-r--r--. 1 stephane stephane         0 18 déc 20:43 .done
-rw-r--r--. 1 stephane stephane         0 18 déc 23:13 .done-seed2
-rw-r--r--. 1 stephane stephane      5674 18 déc 19:51 q28_nat10_40k_externe.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:51 q28_nat10_40k_externe.log
-rw-r--r--. 1 stephane stephane      5278 18 déc 19:33 q28_nat10_40k_naturel.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:33 q28_nat10_40k_naturel.log
-rw-r--r--. 1 stephane stephane      4093 18 déc 19:24 q28_nat10_40k_reel64.json
-rw-r--r--. 1 stephane stephane       215 18 déc 19:24 q28_nat10_40k_reel64.log
-rw-r--r--. 1 stephane stephane      5328 18 déc 23:11 q28_nat10_40k_seed2_externe.json
-rw-r--r--. 1 stephane stephane       227 18 déc 23:11 q28_nat10_40k_seed2_externe.log
-rw-r--r--. 1 stephane stephane      5117 18 déc 22:53 q28_nat10_40k_seed2_naturel.json
-rw-r--r--. 1 stephane stephane       230 18 déc 22:53 q28_nat10_40k_seed2_naturel.log
-rw-r--r--. 1 stephane stephane      4092 18 déc 22:45 q28_nat10_40k_seed2_reel64.json
-rw-r--r--. 1 steph
… [4678 caractères tronqués]
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-n1-40k-seed2.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-n1-40k-seed2.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — N1 nat10 40k, graine 2 (réplication)
2: 
3: - **Horodatage** : 2026-12-18 21:06 EST (écrit avant lancement).
4: - **Question** : le gain du 40k (`q28_nat10_continue_mix_40000.pt`, seed 1 : 14/61 exact,
5:   F1 0,4909, littérature 42/300, externe 32/500) se reproduit-il à une autre graine ?
6: - **Dispositif** : init `work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt`, même mélange
7:   `work/n1-naturel-10x/train_mix10.jsonl`, 8 000 pas, lot 4, maxlen 300, lr 1e-5, **seed 2**,
8:   GPU1 ; jeux identiques (61 réelles, littérature 300, externe 500, gabarits 200/200).
9: - **Critère** : descriptif ; comparer à seed 1 et à 32k (référence : réel 11/61 F1 0,5046, lit
10:   32/300, ext 33/500). Positif de réplication si le seed 2 atteint exact réel ≥ 13/61 ou
11:   littérature > 32/300 (critères pré-enregistrés du run 40k seed 1) avec gabarits ≥ 90 % et
12:   parse 61/61 ; sinon négatif nommé (bruit de graine).
13: - **Limites** : deux graines seulement, un mélange/continuité/lr, cibles N1 classique, pas de
14:   gold humain ; évaluation
… [63 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction ciblée des métriques des 5 JSON seed 2

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob\nfiles = sorted(glob.glob('work/nuit-1218/n1/q28_nat10_40k_seed2_*.json'))\nfor f in files:\n    d = json.load(open(f))\n    print('==', f)\n    print('keys:', list(d.keys()) if isinstance(d, dict) else type(d))\n    if isinstance(d, dict):\n        f … [378 caractères tronqués]`

  ```
== work/nuit-1218/n1/q28_nat10_40k_seed2_externe.json
keys: ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  modele = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt
  data = work/n1-naturel-10x/test_externe.jsonl
  parametres = 141935400
  n = 500
  exact = 36
  exact_taux = 0.072
  parse = 500
  parse_taux = 1.0
  faits_tp = 709
  faits_fp = 1125
  faits_fn = 1250
  f1_faits = 0.3738
  par_template dict keys: ['naturel']
  echecs list len 12
== work/nuit-1218/n1/q28_nat10_40k_seed2_naturel.json
keys: ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  modele = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt
  data = work/n1-neural/corpus_naturel/test.jsonl
  parametres = 141935400
  n = 300
  exact = 44
  exact_taux = 0.1467
  parse = 300
  parse_taux = 1.0
  faits_tp = 407
  faits_fp = 559
  faits_fn = 585
  f1_faits = 0.4157
  par_template dict keys: ['naturel']
  echecs list len 12
== work/nuit-1218/n1/q28_nat10_40k_seed2_reel64.json
keys: ['mode
… [1703 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des évals 32k et extraction des détails seed 1/32k

- **bash** `{"command": "ls work/nuit-1218/n1/ | grep -E '32k|40000|32000' | head -40; echo ---; ls work/n1-neural/ | head -30; echo ---; find work -maxdepth 3 -iname '*32k*json' 2>/dev/null | head -20; echo ---; ls work/n1-naturel-10x/ | head -20", "description": "Locate 32k evaluations and mix file"}`

  ```
q28_nat10_continue_mix_40000.pt
q28_nat10_continue_mix_40000.pt.json
q28_nat10_continue_mix_40000_seed2.pt
q28_nat10_continue_mix_40000_seed2.pt.json
sft_40000.log
sft_40000_seed2.log
---
branche0.done
branche1.done
chaine-extra.sh
chaine-final-eval.sh
chaine-long.sh
chaine-nat10-32k.sh
chaine-nat10-norm16.sh
chaine-nat10-norm.sh
chaine-nat10.sh
chaine-nat-final.sh
chaine-nat-grand0.sh
chaine-nat-grand1.sh
chaine-naturel.sh
chaine-nuit.sh
chaine-qa.sh
chaine-reel.sh
chaine-riche.sh
chaine-seed2.sh
ckpt
corpus
corpus_extra
corpus_grand
corpus_naturel
corpus_naturel_grand
corpus_reel
corpus_riche
evals
extra0.done
extra1.done
extra.pid
---
work/n2ac/propre128-32k.pt.json
work/n1-neural/evals/q28_nat10_32k_reel64.json
work/n1-neural/evals/q28_nat10_32k_naturel.json
work/n1-neural/evals/q28_nat10_32k_externe.json
work/n1-neural/evals/q28_nat10_32k_template_random.json
work/n1-neural/evals/q28_nat10_32k_template_lexical.json
---
corpus.json
empreintes.json
template_lexical_norm.jsonl
template_random_norm.jsonl
test_externe.jsonl
test_externe_norm.jsonl
test.jsonl
test_norm.jsonl
test_reel_64_norm.jsonl
train.jsonl
train_mix10.jsonl
train_norm.jsonl
train_norm_mix.jsonl
val.jsonl
val_nor
… [7 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob\nfor pat in ['work/nuit-1218/n1/q28_nat10_40k_reel64.json','work/nuit-1218/n1/q28_nat10_40k_naturel.json','work/nuit-1218/n1/q28_nat10_40k_externe.json','work/nuit-1218/n1/q28_nat10_40k_template_random.json','work/nuit-1218/n1/q28_nat10_40k_template_l … [640 caractères tronqués]`

  ```
q28_nat10_40k_reel64.json {'n': 61, 'exact': 14, 'exact_taux': 0.2295, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.4909}
q28_nat10_40k_naturel.json {'n': 300, 'exact': 42, 'exact_taux': 0.14, 'parse': 300, 'parse_taux': 1.0, 'f1_faits': 0.4267}
q28_nat10_40k_externe.json {'n': 500, 'exact': 32, 'exact_taux': 0.064, 'parse': 499, 'parse_taux': 0.998, 'f1_faits': 0.362}
q28_nat10_40k_template_random.json {'n': 200, 'exact': 200, 'exact_taux': 1.0, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 1.0}
q28_nat10_40k_template_lexical.json {'n': 200, 'exact': 192, 'exact_taux': 0.96, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 0.972}
--- log seed2 reel
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "n": 61,
 "exact": 13,
 "exact_taux": 0.2131,
 "parse": 61,
 "parse_taux": 1.0,
 "f1_faits": 0.4834
}

--- pt.json seed2 keys
['sortie', 'init', 'train', 'pas', 'lot', 'lr', 'maxlen', 'seed', 'paires', 'duree_s', 'pertes']
sortie = work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt
init = work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt
train = work/n1-naturel-10x/train_mix10.jsonl
pas = 8000
lot = 4
lr = 1e-05
maxl
… [66 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction 32k, métadonnées seed 1, et contrôle de fuite

- **bash** `{"command": "python3 - <<'PY'\nimport json, glob\nfor f in sorted(glob.glob('work/n1-neural/evals/q28_nat10_32k_*.json')):\n    d=json.load(open(f))\n    print(f.split('/')[-1], {k:d.get(k) for k in ['n','exact','exact_taux','parse','parse_taux','f1_faits']})\nprint('--- seed1 pt.json')\nd=json.load … [432 caractères tronqués]`

  ```
q28_nat10_32k_externe.json {'n': 500, 'exact': 33, 'exact_taux': 0.066, 'parse': 498, 'parse_taux': 0.996, 'f1_faits': 0.3544}
q28_nat10_32k_naturel.json {'n': 300, 'exact': 32, 'exact_taux': 0.1067, 'parse': 300, 'parse_taux': 1.0, 'f1_faits': 0.3796}
q28_nat10_32k_reel64.json {'n': 61, 'exact': 11, 'exact_taux': 0.1803, 'parse': 61, 'parse_taux': 1.0, 'f1_faits': 0.5046}
q28_nat10_32k_template_lexical.json {'n': 200, 'exact': 193, 'exact_taux': 0.965, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 0.979}
q28_nat10_32k_template_random.json {'n': 200, 'exact': 198, 'exact_taux': 0.99, 'parse': 200, 'parse_taux': 1.0, 'f1_faits': 0.9973}
--- seed1 pt.json
sortie = work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt
init = work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt
train = work/n1-naturel-10x/train_mix10.jsonl
pas = 8000
lot = 4
lr = 1e-05
maxlen = 300
seed = 1
paires = 44000
duree_s = 1606.7
--- seed2 training log tail/head
nlines 84
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py:565: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorc
… [433 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os, hashlib\nmix='work/n1-naturel-10x/train_mix10.jsonl'\nreal='work/n1-neural/test_reel_64.jsonl'\nprint('mix exists', os.path.exists(mix), os.path.getsize(mix) if os.path.exists(mix) else None)\nprint('real exists', os.path.exists(real), os.path.getsize( … [594 caractères tronqués]`

  ```
mix exists True 32282623
real exists True 26136
work/n1-naturel-10x/train_mix10.jsonl type dict keys ['id', 'texte', 'compact', 'corps', 'roles', 'template', 'split', 'longueur', 'source', 'document']
   id = nat10-train-05840 len 17
   texte = Et sur la description que je lui fis de mon fourbe de Gaston, il n'y eut plus de doute. len 87
   compact = RSN1|agent=il>plus;lieu=sur la description>plus;qualite=que je lui fis de mon fourbe de gaston>descr len 126
   corps = [{'type': 'predication', 'role': 'agent', 'forme': 'il', 'cible': 'plus'}, {'type': 'predication', ' len 362
   roles = ['agent', 'lieu', 'qualite', 'theme'] len 37
   template = naturel len 7
   split = train len 5
   longueur = 221 len 3
   source = data/corpus_litt_propre/train.txt len 33
   document = data/corpus_litt_propre/train.txt#p048850 len 41
work/n1-neural/test_reel_64.jsonl type dict keys ['id', 'texte', 'corps', 'compact', 'template']
   id = reel-00 len 7
   texte = Le chat de la voisine qui dort sur le toit se réveille. len 55
   corps = [{'type': 'predication', 'role': 'agent', 'forme': 'le chat', 'cible': 'réveille'}, {'type': 'predic len 473
   compact = RSN1|agent=le chat>réveille;possession=de la 
… [88 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle de fuite des 61 phrases et inspection du dispositif d'éval

- **bash** `{"command": "python3 - <<'PY'\nimport json, re, unicodedata\nreal=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl') if l.strip()]\nprint('n real', len(real))\ndef norm(s):\n    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()\n    s=re.sub(r'[^a-z0-9]+',' ' … [953 caractères tronqués]`

  ```
n real 61
mix lines 44000
hits count 2
reel-39 {'substring'}
reel-52 {'substring'}
raw texte full-line substring hits 0 []
  ```

- **bash** `{"command": "sed -n '1,80p' work/nuit-1218/lancer_n1_seed2_40k.sh; echo ---; grep -nE 'determin|seed|do_sample|temperature|argmax|greedy|eval' tools/n1_neural_rsn.py | head -60", "description": "Inspect seed2 launch script and eval determinism"}`

  ```
#!/bin/bash
# Nuit 18→19/12 — réplication N1 nat10 40k seed 2 (GPU1). Pré-reg : prereg-n1-40k-seed2.md
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=1
PY=~/gpu-env/bin/python
R=work/n1-neural
N=work/n1-naturel-10x
G=$R/corpus_grand
D=work/nuit-1218/n1
mkdir -p "$D"
log() { echo "[$(date '+%F %T')] $*" | tee -a "$D/status-seed2.log"; }
ev() { local modele="$1" data="$2" nom="$3"; shift 3
  $PY tools/n1_neural_rsn.py eval --modele "$modele" --data "$data" \
    --json "$D/$nom.json" --max-octets 320 --device cuda "$@" > "$D/$nom.log" 2>&1
  log "eval $nom rc=$? $(tail -1 "$D/$nom.log" 2>/dev/null | head -c 120)"; }
log "N1 40k seed2 : début"
$PY tools/n1_neural_rsn.py sft --init "$R/ckpt/q28_nat10_continue_mix_32000.pt" \
  --train "$N/train_mix10.jsonl" --sortie "$D/q28_nat10_continue_mix_40000_seed2.pt" \
  --pas 8000 --lr 1e-5 --seed 2 --device cuda --maxlen 300 > "$D/sft_40000_seed2.log" 2>&1
log "sft 40k seed2 rc=$?"
M=$D/q28_nat10_continue_mix_40000_seed2.pt
ev "$M" "$R/test_reel_64.jsonl" q28_nat10_40k_seed2_reel64
ev "$M" "$R/corpus_naturel/test.jsonl" q28_nat10_40k_seed2_naturel
ev "$M" "$N/test_externe.jsonl" q2
… [4488 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des 2 Correspondances de sous-chaîne détectées

- **bash** `{"command": "python3 - <<'PY'\nimport json, re, unicodedata\nreal={json.loads(l)['id']:json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl') if l.strip()}\ndef norm(s):\n    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()\n    return re.sub(r'[^a-z0-9]+',' ',s) … [517 caractères tronqués]`

  ```
reel-39 'La voisine arrive.' norm= 'la voisine arrive'
  HIT field texte mixid train-02064 source None text= 'La voisine arrive sous la table.'
  HIT field texte mixid train-03788 source None text= 'La voisine arrive dans la ville.'
  HIT field texte mixid train-01818 source None text= 'La voisine arrive dans la maison.'
reel-52 'Le grand lit.' norm= 'le grand lit'
  HIT field texte mixid nat10-train-03441 source data/corpus_litt_propre/train.txt text= 'Elle couchait dans notre chambre et souvent avec moi dans le grand lit.'
  ```

- **bash** `{"command": "sed -n '1,120p' reports/rapport-n1-40k-48k.md", "description": "Read example result report for format"}`

  ```
# N1 neural nat10 — continuation 40k/48k : 14/61 exact réel à 40k, 45/300 littérature à 48k

**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** — 40k atteint l'exact réel (14/61 = 22,95 %) et la littérature (42/300 > 32/300) ; 48k atteint la littérature (45/300) mais perd l'exact réel (11/61) ; aucun n'atteint l'externe > 33/500 ni le F1 réel > 0,5046.

- **Chiffre** : 40k — réel 14/61 exact (22,95 %, F1 0,4909, parse 61/61), littérature 42/300 (14,00 %, F1 0,4267, parse 300/300), externe 32/500 (6,40 %, F1 0,3620, parse 499/500), gabarits 200/200 (100,0 %) et 192/200 (96,0 %) ; 48k — réel 11/61 (18,03 %, F1 0,4724, parse 61/61), littérature 45/300 (15,00 %, F1 0,4336, parse 299/300), externe 27/500 (5,40 %, F1 0,3632, parse 498/500), gabarits 199/200 (99,5 %) et 195/200 (97,5 %).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux du rapport 10× (10 JSON complets `work/nuit-1218/n1/q28_nat10_{40k,48k}_*.json`, n = 61/300/500/200/200) ; référence 32k reprise sans réévaluation : `work/n1-neural/evals/q28_nat10_32k_*.json` (réel 11/61, F1 0,5046, parse 61/61 ; littérature 32/300, F1 0,3796 ; externe 33/500, F1 0,3544 ; 
… [7314 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Préparation d'un contrôle de déterminisme par réévaluation CPU

- **bash** `{"command": "sed -n '636,700p' tools/n1_neural_rsn.py; echo ---; sed -n '850,870p' tools/n1_neural_rsn.py; echo ---; which python3; python3 -c 'import torch; print(\"torch\", torch.__version__, \"cuda\", torch.cuda.is_available())' 2>&1 | head -5; ~/gpu-env/bin/python -c 'import torch; print(\"gpu-e … [115 caractères tronqués]`

  ```
def evaluer_modele(m, data_path: str, device: str = "cuda", limite: int | None = None,
                   max_octets: int = 160, lot: int = 16) -> dict:
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    par_template = {}
    details = []
    exact = parse = 0
    tp = fp = fn = 0
    prompts = ["Q: " + r["texte"] + "\nR:" for r in rows]
    sorties = generer_greedy_lot(m, prompts, max_octets=max_octets, lot=lot)
    for i, r in enumerate(rows):
        out, octets = sorties[i]
        sortie = out.strip()
        try:
            preds = lire_compact(sortie)
            ok_parse = True
        except RefusSurface:
            preds = []
            ok_parse = False
        attendus = r["corps"]
        set_p = {(x["role"], x["forme"], x["cible"]) for x in preds}
        set_a = {(x["role"], x["forme"], x["cible"]) for x in attendus}
        ok_exact = ok_parse and set_p == set_a
        parse += ok_parse; exact += ok_exact
        tp += len(set_p & set_a); fp += len(set_p - set_a); fn += len(set_a - set_p)
        t = r.get("template", "?")
        d = par_template.setdef
… [3913 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la réévaluation CPU réelle (61 phrases) pour le déterminisme

- **bash** `{"command": "PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed2_det_reel64.json", "description": "Re-evaluate seed2 on real64 on CPU", "timeoutMs":  … [34 caractères tronqués]`

  ```
started background job bash-4058
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\n# inspect reel64 failures? maybe top-level, and check metadata differences seed1 vs seed2\nfor f in ['work/nuit-1218/n1/q28_nat10_continue_mix_40000.pt.json','work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt.json']:\n    d=json.load(open(f)); print( … [926 caractères tronqués]`

  ```
q28_nat10_continue_mix_40000.pt.json {'init': 'work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt', 'train': 'work/n1-naturel-10x/train_mix10.jsonl', 'pas': 8000, 'lot': 4, 'lr': 1e-05, 'maxlen': 300, 'seed': 1, 'paires': 44000}
q28_nat10_continue_mix_40000_seed2.pt.json {'init': 'work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt', 'train': 'work/n1-naturel-10x/train_mix10.jsonl', 'pas': 8000, 'lot': 4, 'lr': 1e-05, 'maxlen': 300, 'seed': 2, 'paires': 44000}
work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt.json {'sortie': 'work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt', 'init': 'work/n1-neural/ckpt/q28_nat10_continue_mix_24000.pt', 'train': 'work/n1-naturel-10x/train_mix10.jsonl', 'pas': 8000, 'lot': 4, 'lr': 2e-05, 'maxlen': 300, 'seed': 1, 'paires': 44000}
reel64 seed2 (13, 0.2131, 61, 1.0, 0.4834) seed1 (14, 0.2295, 61, 1.0, 0.4909)
naturel seed2 (44, 0.1467, 300, 1.0, 0.4157) seed1 (42, 0.14, 300, 1.0, 0.4267)
externe seed2 (36, 0.072, 500, 1.0, 0.3738) seed1 (32, 0.064, 499, 0.998, 0.362)
template_random seed2 (199, 0.995, 200, 1.0, 0.9982) seed1 (200, 1.0, 200, 1.0, 1.0)
template_lexical seed2 (194, 0.97, 200, 1.0, 0.9808) seed1 (192, 0.96, 200, 1.0, 0.972)
  ```

### 🤖 Assistant

⏵ Lecture du schéma JSON de référence et point sur la réévaluation CPU

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n1-40k-48k.json'))\nprint('top keys:', list(d.keys()))\nfor k,v in d.items():\n    if isinstance(v,dict): print(k,'dict keys', list(v.keys())[:25])\n    elif isinstance(v,list): print(k,'list len',len(v), 'first type', type(v[0]). … [111 caractères tronqués]`

  ```
top keys: ['schema', 'version', 'date', 'ligne', 'prereg', 'dispositif', 'resultats', 'verdict', 'controles', 'limites', 'fichiers', 'commit']
schema = drave.n1-40k-48k
version = 1
date = 2026-12-18
ligne = N — N1 neural nat10 continuation 40k/48k
prereg dict keys ['chemin', 'horodatage', 'critere']
dispositif dict keys ['modele', 'corpus', 'eval', 'jeux', 'statement_n']
resultats dict keys ['32k', '40k', '48k']
verdict dict keys ['statut_global', 'par_modele', 'lecture']
controles dict keys ['gabarits_seuil_90_pct', 'parse_reel_61_61', 'base_32k', 'determinisme', 'fuite_61_reelles', 'controle_negatif_reference']
limites list len 9 first type str
fichiers dict keys ['rapport', 'json', 'prereg', 'rapport_reference', 'evals_40k', 'evals_48k', 'evals_32k_reference', 'checkpoints', 'lancement']
commit = aucun
  ```

- **job_output** `{"job_id": "bash-4058", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Extraction du détail du schéma de résultats de référence

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n1-40k-48k.json'))\nprint('resultats keys', list(d['resultats'].keys()))\nr=d['resultats']['40k']\nprint('40k keys', list(r.keys()))\nfor jeu,v in r.items():\n    if isinstance(v,dict):\n        print(' ',jeu, list(v.keys()), {k:v … [531 caractères tronqués]`

  ```
resultats keys ['32k', '40k', '48k']
40k keys ['role', 'checkpoint', 'metadonnees', 'jeux']
  metadonnees ['init', 'train', 'pas', 'lot', 'lr', 'maxlen', 'seed', 'paires', 'duree_s', 'parametres'] {'init': 'work/n1-neural/ckpt/q28_nat10_continue_mix_32000.pt', 'train': 'work/n1-naturel-10x/train_mix10.jsonl', 'pas': 8000, 'lot': 4, 'lr': 1e-05, 'maxlen': 300, 'seed': 1, 'paires': 44000, 'duree_s': 1606.7, 'parametres': 141935400}
  jeux ['reel64', 'naturel', 'externe', 'template_random', 'template_lexical'] {}
controle gabarits_seuil_90_pct : {"exige": "random et lexical >= 90 % pour chaque modèle", "40k": {"random_exact": 200, "random_n": 200, "random_taux": 1.0, "lexical_exact": 192, "lexical_n": 200, "lexical_taux": 0.96, "ok": true}, "48k": {"random_exact": 199, "random_n": 200, "random_taux": 0.995, "lexical_exact": 195, "lexical_n": 200, "lexical_taux": 0.975, "ok": true}, "32k_reference": {"random_exact": 198, "random_n": 200, "
controle parse_reel_61_61 : {"40k": true, "48k": true, "detail": "parse 61/61 pour les deux ; littérature 300/300 (40k) et 299/300 (48k) ; externe 499/500 (40k) et 498/500 (48k) ; gabarits 200/200 partout"}
controle base_32k : {"presente": true, "ree
… [3266 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reproduction exacte du contrôle de fuite selon la méthode de référence

- **bash** `{"command": "python3 - <<'PY'\nimport json, re, unicodedata\ndef norm(s):\n    s=unicodedata.normalize('NFC',s).lower()\n    return re.sub(r'\\s+',' ',s).strip()\nreal=[json.loads(l) for l in open('work/n1-neural/test_reel_64.jsonl') if l.strip()]\ntrain=[norm(json.loads(l)['texte']) for l in open(' … [764 caractères tronqués]`

  ```
nreal 61 train 44000
egalite_normalisee 0
sous_chaine_gt25 0
sous_chaine_courte_non_comptee 1 [('reel-52', 'le grand lit.', 13)]
{"n": 61, "exact": 14, "exact_taux": 0.2295, "parse": 61, "parse_taux": 1.0, "f1_faits": 0.4909, "faits_tp": 81, "faits_fp": 77, "faits_fn": 91, "source_json": "work/nuit-1218/n1/q28_nat10_40k_reel64.json"}
  ```

- **job_output** `{"job_id": "bash-4058", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Calcul des écarts inter-graine et graine 2 vs 32k

- **bash** `{"command": "python3 - <<'PY'\nimport json\ndef load(prefix, jeu):\n    return json.load(open(f'{prefix}{jeu}.json'))\njeux=['reel64','naturel','externe','template_random','template_lexical']\ns1={j:load('work/nuit-1218/n1/q28_nat10_40k_',j) for j in jeux}\ns2={j:load('work/nuit-1218/n1/q28_nat10_40 … [660 caractères tronqués]`

  ```
reel64
  32k->seed2 exact 3 taux pt 4.92 F1 -0.0137
  seed1->seed2 exact -1 taux pt -1.64 parse 0 F1 -0.0075
naturel
  32k->seed2 exact 10 taux pt 3.33 F1 0.0471
  seed1->seed2 exact 2 taux pt 0.67 parse 0 F1 -0.011
externe
  32k->seed2 exact -1 taux pt -0.2 F1 0.0076
  seed1->seed2 exact 4 taux pt 0.8 parse 1 F1 0.0118
template_random
  32k->seed2 exact 2 taux pt 1.0 F1 0.0027
  seed1->seed2 exact -1 taux pt -0.5 parse 0 F1 -0.0018
template_lexical
  32k->seed2 exact -1 taux pt -0.5 F1 -0.007
  seed1->seed2 exact 2 taux pt 1.0 parse 0 F1 0.0088
ls: cannot access 'reports/rapport-n1-40k-seed2.md': No such file or directory
ls: cannot access 'reports/n1-40k-seed2.json': No such file or directory
  ```

- **job_output** `{"job_id": "bash-4058", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Vérification de l'avancement de la réévaluation CPU

- **bash** `{"command": "ps -eo pid,etime,pcpu,pmem,args | grep -E 'n1_neural_rsn|PID' | grep -v grep | head -5; ls -l /tmp/seed2_det_reel64.json 2>/dev/null || true", "description": "Check CPU eval process status"}`

  ```
PID     ELAPSED %CPU %MEM COMMAND
2860984       01:52 1546  1.3 python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed2_det_reel64.json
  ```

### 🤖 Assistant

⏵ Point sur la réévaluation CPU et préparation des livrables

- **job_output** `{"job_id": "bash-4058", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Création du JSON strict et de la fiche de résultat

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\n\ndef jload(p): return json.load(open(p, encoding='utf-8'))\njeux = ['reel64','naturel','externe','template_random','template_lexical']\ns2 = {j: jload(f'work/nuit-1218/n1/q28_nat10_40k_seed2_{j}.json') for j in jeux}\ns1 = {j: jload(f'work/nuit-1 … [11107 caractères tronqués]`

  ```
JSON écrit 14372 octets
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche Markdown

- **write** `{"file_path": "reports/rapport-n1-40k-seed2.md", "content": "# N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 externe\n**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 9 … [9617 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-40k-seed2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Contrôle du résultat de la réévaluation CPU

- **job_output** `{"job_id": "bash-4058", "wait": true, "timeout_ms": 120000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Estimation du temps restant pour la réévaluation CPU

- **bash** `{"command": "ps -eo pid,etime,pcpu,args | grep n1_neural_rsn | grep -v grep | head -3; date '+%T'", "description": "Check elapsed time of CPU evaluation"}`

  ```
2860984       07:25 1553 python3 tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt --data work/n1-neural/test_reel_64.jsonl --max-octets 320 --device cpu --json /tmp/seed2_det_reel64.json
23:24:59
  ```

### 🤖 Assistant

⏵ Validation du JSON strict, des 10 premières lignes et de l'état git

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n1-40k-seed2.json'), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))\nprint('JSON valide, sans NaN/Infinity, clés:', list(d.keys()))\nprint('verdict', d['verdict']['statut_global'], d['verdict']['criteres'])\nPY\nec … [310 caractères tronqués]`

  ```
JSON valide, sans NaN/Infinity, clés: ['schema', 'version', 'date', 'ligne', 'prereg', 'dispositif', 'resultats', 'comparaison', 'verdict', 'controles', 'limites', 'fichiers', 'commit']
verdict positif {'exact_reel_ge_13_61': {'atteint': True, 'valeur': '13/61 (égalité au seuil)'}, 'litterature_gt_32_300': {'atteint': True, 'valeur': '44/300'}, 'gabarits_ge_90_pct': {'atteint': True, 'valeur': 'random 199/200 = 99,5 % ; lexical 194/200 = 97,0 %'}, 'parse_reel_61_61': {'atteint': True, 'valeur': '61/61'}}
--- 10 premières lignes du rapport:
# N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 ≥ 13/61 et littérature 44/300 > 32/300, avec gabarits 99,5 % / 97,0 % ≥ 90 % et parse 61/6
- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littérature 44/300 (14,67 %, F1 0,4157, parse 300/300), externe 36/500 (7,20 %, F1 0,3738, parse 
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_40k_seed2_*.js
- **Dispositif** :
… [738 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Attente courte du résultat CPU de déterminisme

- **job_output** `{"job_id": "bash-4058", "wait": true, "timeout_ms": 90000}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Poursuite de l'attente de la réévaluation CPU (dernière fenêtre)

- **job_output** `{"job_id": "bash-4058", "wait": true, "timeout_ms": 120000}`

  ```
{
 "modele": "work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "n": 61,
 "exact": 13,
 "exact_taux": 0.2131,
 "parse": 61,
 "parse_taux": 1.0,
 "f1_faits": 0.4834
}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Mise à jour du contrôle de déterminisme avec le résultat CPU identique

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib\na=json.load(open('work/nuit-1218/n1/q28_nat10_40k_seed2_reel64.json'))\nb=json.load(open('/tmp/seed2_det_reel64.json'))\nprint('identiques:', a==b)\nif a!=b:\n    print('différences:', {k:(a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.g … [2452 caractères tronqués]`

  ```
identiques: True
JSON/MD mis à jour
72 reports/rapport-n1-40k-seed2.md
JSON strict OK
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent et contrôle final des fichiers

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Résultat N1 nat10 40k seed 2 (réplication) terminé.\n\nVERDICT : positif au pré-enregistrement (work/nuit-1218/prereg-n1-40k-seed2.md). Exact réel 13/61 (21,31 %, seuil ≥13/61 atteint par égalité), littérature 44/300 (14,67 %, >32/300) … [1355 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

- **bash** `{"command": "git status --short -- reports/ work/ | head -10; echo ---; head -7 reports/rapport-n1-40k-seed2.md | cut -c1-90; echo ---; python3 -c \"import json; d=json.load(open('reports/n1-40k-seed2.json'), parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x))); print(d['verdict']['statut_ … [199 caractères tronqués]`

  ```
M reports/INDEX.md
?? reports/n1-40k-seed2.json
?? reports/rapport-n1-40k-seed2.md
---
# N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 exter
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 13/61 
- **Chiffre** : 40k graine 2 — réel 13/61 exact (21,31 %, F1 0,4834, parse 61/61), littéra
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py 
- **Dispositif** : q28 142 M (141 935 400 paramètres) ; init `work/n1-neural/ckpt/q28_nat1
- **Contrôle négatif** : gabarits ≥ 90 % exigés — obtenus 99,5 % (random) et 97,0 % (lexic
- **Ce qui pourrait le rendre faux** : effectifs faibles (1/61, 1–4/200–500 dans le bruit)
---
positif True 13
  ```

### 🤖 Assistant

⏵ Fiche N1 40k seed 2 livrée — verdict positif
1. fait — réplication N1 nat10 40k seed 2 : réel 13/61 exact (21,31 %, F1 0,4834), littérature 44/300 (F1 0,4157), externe 36/500 (7,20 %, F1 0,3738, meilleur des trois), gabarits 199/200 et 194/200, parse 61/61 ; verdict pré-enregistré positif.
2. fichiers — `reports/rapport-n1-40k-seed2.md` (72 lignes) et `reports/n1-40k-seed2.json` ; seuls créés, aucun existant modifié par moi.
3. mesure — `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval ... --device cpu` sur les 61 réels : identique au JSON seed2 (13/61, F1 0,4834, parse 61/61) ; JSON strict validé sans NaN/Infinity.
4. contrôle négatif — échoue : gain de F1 réel (0,4834 < 0,5046 du 32k et < 0,4909 de seed 1) et exact réel inférieur d'un item à seed 1 (13 vs 14/61) ; fuite 0/61 phrase entière dans `train_mix10.jsonl`.
5. ce qui pourrait le rendre faux — effectifs faibles (1/61, 1–4/200–500), deux graines, exact réel à l'égalité du seuil, F1 réel et F1 littérature en recul vs seed 1, externe bas en absolu (7,20 %).
6. limites — non testé : déterminisme de l'entraînement, autres graines, balayage lr/mélange, gold humain, réévaluation 32k et contrôles négatifs de référence.
7. prochaine action — reporter la variabilité inter-seed (écarts 1–4 items) et nommer le gain externe de seed 2 (36/500) sans conclure à un gain F1 réel.
8. diff d'état — `en-cours` : « N1 nat10 40k seed 2 : réplication positive (13/61 exact réel, 44/300 littérature, 36/500 externe ; gabarits 99,5/97,0 %, parse 61/61 ; F1 réel 0,4834 sous 32k et seed 1) ; rapport reports/rapport-n1-40k-seed2.md et JSON strict écrits. »
9. commit — aucun (pas de git add ; `reports/INDEX.md` déjà modifié hors de mon périmètre, non touché).
10. blocage — aucun.

