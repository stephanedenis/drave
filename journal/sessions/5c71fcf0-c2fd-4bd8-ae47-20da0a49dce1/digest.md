# Session DSH — relecture

- identifiant : `5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 04:17:04
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **20 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat de **N1 nat10 48k graine 3** depuis `work/nuit-1218/n1/q28_nat10_48k_seed3_{reel64,naturel,externe,template_random,template_lexical}.json`, le pré-enregistrement `work/nuit-1218/prereg-n1-48k-seed3.md` (à référencer sans réécrire), et les rapports `reports/rapport-n1-40k-48k.md` (48k seed1 11/61, F1 0,4724, lit 45/300, ext 27/500) + `reports/rapport-n1-48k-seed2.md` (48k seed2 12/61, F1 0,4939, lit 47/300, ext 29/500). Chiffres seed3 : réel **15/61** (24,59 %, F1 **0,5046**, parse 61/61), littérature 43/300 (14,33 %, F1 0,4237, parse 299/300), externe **37/500** (7,40 %, F1 0,3592, parse 498/500), gabarits 198/200 (99,0 %) et 193/200 (96,5 %) ; calcule moyenne/écart-type ddof=1 des 3 graines 48k (exact 11–15, F1, littérature 43–47, externe 27–37) et compare 40k (3 graines : exact 14,33 ± 1,53, externe 35,67 ± 3,51, littérature 43,67) ; verdict pré-enregistré positif (exact ≥11/61, littérature >32/300, gabarits ≥90 %, parse 61/61) ; nomme l'arbitrage 40k meilleur en exact/externe, 48k meilleur en littérature/F1 s3, et la variabilité inter-graines. Contrôles (gabarits, parse, fuite 0/61 à vérifier si possible, déterminisme), limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Construis `reports/rapport-n1-48k-seed3.md` + `reports/n1-48k-seed3.json` (strict, `allow_nan=False`). Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n1-48k-seed3.md` et `reports/n1-48k-seed3.json`.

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

⏵ Inspection des JSON seed3, pré-enregistrement et rapports 48k

- **bash** `{"command": "ls -la work/nuit-1218/n1/ | head -40; echo ---; ls reports/ | grep -E 'n1|48k|40k' | head -40; echo ---; wc -l work/nuit-1218/prereg-n1-48k-seed3.md reports/rapport-n1-40k-48k.md reports/rapport-n1-48k-seed2.md", "description": "Lister fichiers pertinents et tailles"}`

  ```
total 3327284
drwxr-xr-x. 1 stephane stephane      5314 19 déc 04:15 .
drwxr-xr-x. 1 stephane stephane      2510 19 déc 02:43 ..
-rw-r--r--. 1 stephane stephane         0 18 déc 20:43 .done
-rw-r--r--. 1 stephane stephane         0 18 déc 23:13 .done-seed2
-rw-r--r--. 1 stephane stephane         0 19 déc 02:35 .done-seed2-48k
-rw-r--r--. 1 stephane stephane         0 19 déc 03:24 .done-seed3-40k
-rw-r--r--. 1 stephane stephane         0 19 déc 04:15 .done-seed3-48k
-rw-r--r--. 1 stephane stephane      5674 18 déc 19:51 q28_nat10_40k_externe.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:51 q28_nat10_40k_externe.log
-rw-r--r--. 1 stephane stephane      5278 18 déc 19:33 q28_nat10_40k_naturel.json
-rw-r--r--. 1 stephane stephane       222 18 déc 19:33 q28_nat10_40k_naturel.log
-rw-r--r--. 1 stephane stephane      4093 18 déc 19:24 q28_nat10_40k_reel64.json
-rw-r--r--. 1 stephane stephane       215 18 déc 19:24 q28_nat10_40k_reel64.log
-rw-r--r--. 1 stephane stephane      5328 18 déc 23:11 q28_nat10_40k_seed2_externe.json
-rw-r--r--. 1 stephane stephane       227 18 déc 23:11 q28_nat10_40k_seed2_externe.log
-rw-r--r--. 1 stephane stephane      5117 18 déc 22:53 q28_nat10_40k
… [2941 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,glob\nfor f in sorted(glob.glob('work/nuit-1218/n1/q28_nat10_48k_seed3_*.json')):\n    d=json.load(open(f))\n    print(f, type(d).__name__, list(d.keys())[:30] if isinstance(d,dict) else len(d))\nEOF", "description": "Inspecter clés des JSON seed3"}`

  ```
work/nuit-1218/n1/q28_nat10_48k_seed3_externe.json dict ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
work/nuit-1218/n1/q28_nat10_48k_seed3_naturel.json dict ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
work/nuit-1218/n1/q28_nat10_48k_seed3_reel64.json dict ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
work/nuit-1218/n1/q28_nat10_48k_seed3_template_lexical.json dict ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
work/nuit-1218/n1/q28_nat10_48k_seed3_template_random.json dict ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-n1-48k-seed3.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-n1-48k-seed3.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — N1 nat10 48k, graine 3 (troisième graine)
2: 
3: - **Horodatage** : 2026-12-19 00:25 EST (écrit avant lancement).
4: - **Question** : les 48k des graines 1 et 2 (11/61 et [seed2 en cours]) reproduisent-ils la
5:   littérature > 32/300 et le comportement exact réel ?
6: - **Dispositif** : init `q28_nat10_continue_mix_40000_seed3.pt` (40k seed 3), même mélange,
7:   8 000 pas, lr 5e-6, **seed 3**, maxlen 300, GPU1 ; jeux identiques.
8: - **Critère** : descriptif ; comparer aux graines 1/2 et au 40k seed3 ; positif de réplication
9:   si exact réel ≥ 11/61 et littérature > 32/300 avec gabarits ≥90 % et parse 61/61 ; sinon
10:   négatif nommé.
11: - **Limites** : trois graines, même init/mélange/lr, cibles N1 classique, pas de gold humain.

(End of file - total 11 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor kind in ['reel64','naturel','externe','template_random','template_lexical']:\n    p=f'work/nuit-1218/n1/q28_nat10_48k_seed3_{kind}.json'\n    d=json.load(open(p))\n    print('==',kind)\n    for k in ['modele','data','parametres','n','exact','exact_tau … [421 caractères tronqués]`

  ```
== reel64
modele : work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt
data : work/n1-neural/test_reel_64.jsonl
parametres : 141935400
n : 61
exact : 15
exact_taux : 0.2459
parse : 61
parse_taux : 1.0
faits_tp : 82
faits_fp : 71
faits_fn : 90
f1_faits : 0.5046
par_template: {'reel': {'n': 61, 'exact': 15, 'parse': 61, 'exact_taux': 0.2459, 'parse_taux': 1.0}}
echecs: list 12
  ex0: {'id': 'reel-00', 'texte': 'Le chat de la voisine qui dort sur le toit se réveille.', 'attendu': 'RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille', 'obtenu': 'RSN1|possession=de la voisine>chat;qualite=qui dort>voisine;qualite=qui dort>voisine;theme=de la voisine>chat;theme=de la voisine>chat', 'parse': True}
== naturel
modele : work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt
data : work/n1-neural/corpus_naturel/test.jsonl
parametres : 141935400
n : 300
exact : 43
exact_taux : 0.1433
parse : 299
parse_taux : 0.9967
faits_tp : 418
faits_fp : 563
faits_fn : 574
f1_faits : 0.4237
par_template: {'naturel': {'n': 300, 'exact': 43, 'parse': 299, 'exact_taux': 0.1433, 'pa
… [3132 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-n1-48k-seed2.md", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-48k-seed2.md</path>
<type>file</type>
<content>
1: # N1 nat10 48k graine 2 — réplication : 12/61 exact réel, 47/300 littérature, 29/500 externe
2: **Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 12/61 ≥ 11/61 et littérature 47/300 > 32/300, avec gabarits 99,0 % / 98,5 % ≥ 90 % et parse 61/61 ; 48k graine 2 fait toutefois moins bien que 40k graine 2 en exact (12 vs 13) et mieux en littérature (47 vs 44/300).
3: - **Chiffre** : 48k graine 2 — réel 12/61 exact (19,67 %, F1 0,4939, parse 61/61), littérature 47/300 (15,67 %, F1 0,4262, parse 297/300), externe 29/500 (5,80 %, F1 0,3590, parse 499/500), gabarits 198/200 (99,0 %, F1 0,9963) et 197/200 (98,5 %, F1 0,9913), parse 200/200 partout.
4: - **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py eval` sur les 5 jeux identiques (JSON complets `work/nuit-1218/n1/q28_nat10_48k_seed2_*.json`, n = 61/300/500/200/200) ; références reprises des rapports [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md) et [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md) sans réévaluation.
5: - **Dispositif** : q2
… [11775 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,statistics as st\ndef m(d):\n    return d['exact'],d['exact_taux'],d['parse'],d['parse_taux'],d['f1_faits']\nfor pal in ['40k','48k']:\n    print('######',pal)\n    for seed in [1,2,3]:\n        suf='' if seed==1 else f'_seed{seed}'\n        row={}\n       … [356 caractères tronqués]`

  ```
###### 40k
seed 1
  reel64 (14, 0.2295, 61, 1.0, 0.4909)
  naturel (42, 0.14, 300, 1.0, 0.4267)
  externe (32, 0.064, 499, 0.998, 0.362)
  template_random (200, 1.0, 200, 1.0, 1.0)
  template_lexical (192, 0.96, 200, 1.0, 0.972)
seed 2
  reel64 (13, 0.2131, 61, 1.0, 0.4834)
  naturel (44, 0.1467, 300, 1.0, 0.4157)
  externe (36, 0.072, 500, 1.0, 0.3738)
  template_random (199, 0.995, 200, 1.0, 0.9982)
  template_lexical (194, 0.97, 200, 1.0, 0.9808)
seed 3
  reel64 (16, 0.2623, 61, 1.0, 0.5061)
  naturel (45, 0.15, 299, 0.9967, 0.4275)
  externe (39, 0.078, 496, 0.992, 0.36)
  template_random (199, 0.995, 200, 1.0, 0.9945)
  template_lexical (192, 0.96, 200, 1.0, 0.972)
###### 48k
seed 1
  reel64 (11, 0.1803, 61, 1.0, 0.4724)
  naturel (45, 0.15, 299, 0.9967, 0.4336)
  externe (27, 0.054, 498, 0.996, 0.3632)
  template_random (199, 0.995, 200, 1.0, 0.9991)
  template_lexical (195, 0.975, 200, 1.0, 0.9843)
seed 2
  reel64 (12, 0.1967, 61, 1.0, 0.4939)
  naturel (47, 0.1567, 297, 0.99, 0.4262)
  externe (29, 0.058, 499, 0.998, 0.359)
  template_random (198, 0.99, 200, 1.0, 0.9963)
  template_lexical (197, 0.985, 200, 1.0, 0.9913)
seed 3
  reel64 (15, 0.2459, 61, 1.0, 0.5046)
  nature
… [175 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfor f in ['reports/n1-48k-seed2.json','reports/n1-40k-seed3.json','reports/n1-40k-48k.json']:\n    d=json.load(open(f))\n    print('==',f, 'keys:',list(d.keys()))\n    print(json.dumps(d,ensure_ascii=False)[:1200])\nEOF", "description": "Inspecter structu … [28 caractères tronqués]`

  ```
== reports/n1-48k-seed2.json keys: ['schema', 'version', 'date', 'ligne', 'prereg', 'dispositif', 'resultats', 'comparaison', 'verdict', 'controles', 'limites', 'fichiers', 'commit']
{"schema": "drave.n1-48k-seed2", "version": 1, "date": "2026-12-19", "ligne": "N — N1 neural nat10 48k graine 2 (réplication)", "prereg": {"chemin": "work/nuit-1218/prereg-n1-48k-seed2.md", "horodatage": "2026-12-18 23:38 EST (écrit avant lancement)", "critere": {"exact_reel": ">= 11/61", "litterature": "> 32/300", "gabarits": "random et lexical >= 90 %", "parse_reel": "61/61", "regle": "positif de réplication si exact réel >= 11/61 et littérature > 32/300, avec gabarits >= 90 % et parse 61/61 ; sinon négatif nommé", "pas_de_reglage_sur_les_tests": true}, "reference": "pré-enregistrement référencé sans réécriture"}, "dispositif": {"modele": "q28 142 M (141 935 400 paramètres)", "corpus": "work/n1-naturel-10x/train_mix10.jsonl (44 000 paires)", "entrainement_seed2_48k": {"init": "work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt", "train": "work/n1-naturel-10x/train_mix10.jsonl", "pas": 8000, "lot": 4, "lr": 5e-06, "maxlen": 300, "seed": 2, "paires": 44000, "duree_s": 1448.4, "device": "cuda (GPU0
… [2933 caractères tronqués]
  ```

- **bash** `{"command": "tail -6 reports/rapport-n1-48k-seed2.md; echo ---; head -30 reports/rapport-n1-40k-seed3.md", "description": "Lire fin rapport seed2 et début 40k seed3"}`

  ```
- **Pré-enregistrement** : [`../work/nuit-1218/prereg-n1-48k-seed2.md`](../work/nuit-1218/prereg-n1-48k-seed2.md) (référencé, non réécrit) ; **rapports de référence** : [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md) et [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md).
- **JSON strict** : [`n1-48k-seed2.json`](n1-48k-seed2.json) (`json.dump(..., allow_nan=False)`).
- **Évaluations seed 2 48k** : `work/nuit-1218/n1/q28_nat10_48k_seed2_{reel64,naturel,externe,template_random,template_lexical}.json` ; **seed 1 48k** : `work/nuit-1218/n1/q28_nat10_48k_*.json` ; **40k seed 2** : `work/nuit-1218/n1/q28_nat10_40k_seed2_*.json` ; **40k seed 1** : `work/nuit-1218/n1/q28_nat10_40k_*.json` ; **32k (réf.)** : `work/n1-neural/evals/q28_nat10_32k_*.json`.
- **Checkpoints** : `work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed2.pt` (+ `.pt.json`), init `work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt` ; lancement `work/nuit-1218/lancer_n1_seed2_48k.sh`.
- **Commande d'éval** : `PYTHONPATH=. python3 tools/n1_neural_rsn.py eval --modele <ckpt> --data <jeu> --json <sortie> --max-octets 320 --device cuda` (gabarits avec `--limite 200` ; script de lancement en device cuda).
- **Intégrité
… [4362 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/nuit-1218/n1/*seed3* | grep -E '48k'; echo ---; ls work/nuit-1218/ | grep -i seed3; echo ---; tail -5 work/nuit-1218/n1/q28_nat10_48k_seed3_reel64.log 2>/dev/null; wc -l work/nuit-1218/n1/q28_nat10_48k_seed3_*.log 2>/dev/null", "description": "Lister artefacts et logs seed3  … [5 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane      5367 19 déc 04:13 work/nuit-1218/n1/q28_nat10_48k_seed3_externe.json
-rw-r--r--. 1 stephane stephane       229 19 déc 04:13 work/nuit-1218/n1/q28_nat10_48k_seed3_externe.log
-rw-r--r--. 1 stephane stephane      5313 19 déc 03:55 work/nuit-1218/n1/q28_nat10_48k_seed3_naturel.json
-rw-r--r--. 1 stephane stephane       233 19 déc 03:55 work/nuit-1218/n1/q28_nat10_48k_seed3_naturel.log
-rw-r--r--. 1 stephane stephane      4082 19 déc 03:46 work/nuit-1218/n1/q28_nat10_48k_seed3_reel64.json
-rw-r--r--. 1 stephane stephane       221 19 déc 03:46 work/nuit-1218/n1/q28_nat10_48k_seed3_reel64.log
-rw-r--r--. 1 stephane stephane      2863 19 déc 04:15 work/nuit-1218/n1/q28_nat10_48k_seed3_template_lexical.json
-rw-r--r--. 1 stephane stephane       236 19 déc 04:15 work/nuit-1218/n1/q28_nat10_48k_seed3_template_lexical.log
-rw-r--r--. 1 stephane stephane      1361 19 déc 04:14 work/nuit-1218/n1/q28_nat10_48k_seed3_template_random.json
-rw-r--r--. 1 stephane stephane       234 19 déc 04:14 work/nuit-1218/n1/q28_nat10_48k_seed3_template_random.log
-rw-r--r--. 1 stephane stephane       884 19 déc 04:15 work/nuit-1218/n1/status-seed3-48k.log
---
lancer_n1_seed3
… [560 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,statistics as st\ndef vals(pal):\n    out={}\n    for seed in [1,2,3]:\n        suf='' if seed==1 else f'_seed{seed}'\n        for kind in ['reel64','naturel','externe','template_random','template_lexical']:\n            d=json.load(open(f'work/nuit-1218/n … [987 caractères tronqués]`

  ```
#### 40k
reel64 exact [14, 13, 16] mean 14.3333 sd1 1.5275 f1 [0.4909, 0.4834, 0.5061] mean 0.4935 sd1 0.0116 parse [61, 61, 61]
naturel exact [42, 44, 45] mean 43.6667 sd1 1.5275 f1 [0.4267, 0.4157, 0.4275] mean 0.4233 sd1 0.0066 parse [300, 300, 299]
externe exact [32, 36, 39] mean 35.6667 sd1 3.5119 f1 [0.362, 0.3738, 0.36] mean 0.3653 sd1 0.0075 parse [499, 500, 496]
template_random exact [200, 199, 199] mean 199.3333 sd1 0.5774 f1 [1.0, 0.9982, 0.9945] mean 0.9976 sd1 0.0028 parse [200, 200, 200]
template_lexical exact [192, 194, 192] mean 192.6667 sd1 1.1547 f1 [0.972, 0.9808, 0.972] mean 0.9749 sd1 0.0051 parse [200, 200, 200]
#### 48k
reel64 exact [11, 12, 15] mean 12.6667 sd1 2.0817 f1 [0.4724, 0.4939, 0.5046] mean 0.4903 sd1 0.0164 parse [61, 61, 61]
naturel exact [45, 47, 43] mean 45 sd1 2.0 f1 [0.4336, 0.4262, 0.4237] mean 0.4278 sd1 0.0051 parse [299, 297, 299]
externe exact [27, 29, 37] mean 31 sd1 5.2915 f1 [0.3632, 0.359, 0.3592] mean 0.3605 sd1 0.0024 parse [498, 499, 498]
template_random exact [199, 198, 198] mean 198.3333 sd1 0.5774 f1 [0.9991, 0.9963, 0.9927] mean 0.996 sd1 0.0032 parse [200, 200, 200]
template_lexical exact [195, 197, 193] mean 195 sd1 2.0 f1 [
… [414 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,unicodedata,re\ndef norm(s):\n    s=unicodedata.normalize('NFC',s).lower()\n    return re.sub(r'\\s+',' ',s).strip()\nreels=[]\nfor l in open('work/n1-neural/test_reel_64.jsonl'):\n    d=json.loads(l)\n    t=d.get('texte') or d.get('text') or d.get('input' … [509 caractères tronqués]`

  ```
reels 61 train 44000
egalite 0 sous_chaine>25 0
  ```

- **bash** `{"command": "cat work/nuit-1218/n1/status-seed3-48k.log; echo ---; ls work/nuit-1218/n1/*48000_seed3*; echo ---; head -30 work/nuit-1218/lancer_n1_seed3_48k.sh", "description": "Lire statut et script de lancement seed3 48k"}`

  ```
[2026-12-19 02:30:03] N1 48k seed3 : début
[2026-12-19 02:30:05] sft 48k seed3 rc=1
[2026-12-19 02:30:07] eval q28_nat10_48k_seed3_reel64 rc=1
[2026-12-19 02:30:10] eval q28_nat10_48k_seed3_naturel rc=1
[2026-12-19 02:30:12] eval q28_nat10_48k_seed3_externe rc=1
[2026-12-19 02:30:14] eval q28_nat10_48k_seed3_template_random rc=1
[2026-12-19 02:30:16] eval q28_nat10_48k_seed3_template_lexical rc=1
[2026-12-19 02:30:16] N1 48k seed3 : fin
[2026-12-19 03:25:03] N1 48k seed3 : début
[2026-12-19 03:45:25] sft 48k seed3 rc=0
[2026-12-19 03:46:42] eval q28_nat10_48k_seed3_reel64 rc=0
[2026-12-19 03:55:30] eval q28_nat10_48k_seed3_naturel rc=0
[2026-12-19 04:13:09] eval q28_nat10_48k_seed3_externe rc=0
[2026-12-19 04:14:26] eval q28_nat10_48k_seed3_template_random rc=0
[2026-12-19 04:15:51] eval q28_nat10_48k_seed3_template_lexical rc=0
[2026-12-19 04:15:51] N1 48k seed3 : fin
---
work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt
work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt.json
work/nuit-1218/n1/sft_48000_seed3.log
---
#!/bin/bash
# Nuit 18→19/12 — N1 nat10 48k seed 3 (GPU1). Pré-reg : prereg-n1-48k-seed3.md
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exi
… [1221 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,glob\nfor f in glob.glob('work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt.json'):\n    print(f,open(f).read()[:1000])\nprint('--- rapports 40k/48k seed1 chiffres ---')\nfor seed,f in [(1,'reports/n1-40k-48k.json')]:\n    d=json.load(open(f))\n    p … [212 caractères tronqués]`

  ```
work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt.json {
 "sortie": "work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt",
 "init": "work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed3.pt",
 "train": "work/n1-naturel-10x/train_mix10.jsonl",
 "pas": 8000,
 "lot": 4,
 "lr": 5e-06,
 "maxlen": 300,
 "seed": 3,
 "paires": 44000,
 "duree_s": 1216.0,
 "pertes": [
  {
   "pas": 100,
   "perte": 0.0206,
   "s": 15.2
  },
  {
   "pas": 200,
   "perte": 0.034,
   "s": 30.2
  },
  {
   "pas": 300,
   "perte": 0.0232,
   "s": 45.3
  },
  {
   "pas": 400,
   "perte": 0.0431,
   "s": 60.5
  },
  {
   "pas": 500,
   "perte": 0.0919,
   "s": 76.1
  },
  {
   "pas": 600,
   "perte": 0.0666,
   "s": 90.9
  },
  {
   "pas": 700,
   "perte": 0.0386,
   "s": 106.0
  },
  {
   "pas": 800,
   "perte": 0.0209,
   "s": 121.2
  },
  {
   "pas": 900,
   "perte": 0.0145,
   "s": 136.2
  },
  {
   "pas": 1000,
   "perte": 0.0433,
   "s": 151.9
  },
  {
   "pas": 1100,
   "perte": 0.0236,
   "s": 167.1
  },
  {
   "pas": 1200,
   "perte": 0.008,
   "s": 182.6
  },

--- rapports 40k/48k seed1 chiffres ---
['schema', 'version', 'date', 'ligne', 'prereg', 'dispositif', 'resultats', 'verdict', 'controles'
… [1471 caractères tronqués]
  ```

- **bash** `{"command": "head -2 work/n1-neural/test_reel_64.jsonl > /tmp/reel2_seed3.jsonl && timeout 180 ~/gpu-env/bin/python tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt --data /tmp/reel2_seed3.jsonl --json /tmp/seed3_det_a.json --max-octets 320 --device cpu >  … [162 caractères tronqués]`

  ```
started background job bash-4504
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/n1-48k-seed2.json'))\ndef shape(o,pre=''):\n    if isinstance(o,dict):\n        for k,v in o.items():\n            t=type(v).__name__\n            if isinstance(v,(dict,list)):\n                print(pre+k+':',t, len(v))\n        … [322 caractères tronqués]`

  ```
schema: 'drave.n1-48k-seed2'
version: 1
date: '2026-12-19'
ligne: 'N — N1 neural nat10 48k graine 2 (réplication)'
prereg: dict 4
  chemin: 'work/nuit-1218/prereg-n1-48k-seed2.md'
  horodatage: '2026-12-18 23:38 EST (écrit avant lancement)'
  critere: dict 6
    exact_reel: '>= 11/61'
    litterature: '> 32/300'
    gabarits: 'random et lexical >= 90 %'
    parse_reel: '61/61'
    regle: 'positif de réplication si exact réel >= 11/61 et littérature > 32/300, avec gabarits >= 90 % et par
    pas_de_reglage_sur_les_tests: True
  reference: 'pré-enregistrement référencé sans réécriture'
dispositif: dict 7
  modele: 'q28 142 M (141 935 400 paramètres)'
  corpus: 'work/n1-naturel-10x/train_mix10.jsonl (44 000 paires)'
  entrainement_seed2_48k: dict 12
    init: 'work/nuit-1218/n1/q28_nat10_continue_mix_40000_seed2.pt'
    train: 'work/n1-naturel-10x/train_mix10.jsonl'
    pas: 8000
    lot: 4
    lr: 5e-06
    maxlen: 300
    seed: 2
    paires: 44000
    duree_s: 1448.4
    device: 'cuda (GPU0, CUDA_VISIBLE_DEVICES=0)'
    lancement: 'work/nuit-1218/lancer_n1_seed2_48k.sh'
    checkpoint: 'work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed2.pt'
  reference_seed1_48k: dict 9
    init: 
… [18895 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | head -30", "description": "Vérifier état git initial"}`

  ```
M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1/
  ```

- **job_output** `{"job_id": "bash-4504", "wait": true, "timeout_ms": 90000}`

  ```
rc=0
 "exact_taux": 0.0,
 "parse": 2,
 "parse_taux": 1.0,
 "f1_faits": 0.2857
}
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json,statistics as st\ndef j(p): return json.load(open(p))\n# per-template seed3\nfor k in ['template_random','template_lexical']:\n    d=j(f'work/nuit-1218/n1/q28_nat10_48k_seed3_{k}.json')\n    print(k,d['par_template'])\n# deltas 48k s3 vs 40k s3, vs 48k s1/ … [1823 caractères tronqués]`

  ```
template_random {'est_lieu': {'n': 54, 'exact': 54, 'parse': 54, 'exact_taux': 1.0, 'parse_taux': 1.0}, 'trans': {'n': 46, 'exact': 44, 'parse': 46, 'exact_taux': 0.9565, 'parse_taux': 1.0}, 'intr': {'n': 55, 'exact': 55, 'parse': 55, 'exact_taux': 1.0, 'parse_taux': 1.0}, 'intr_lieu': {'n': 45, 'exact': 45, 'parse': 45, 'exact_taux': 1.0, 'parse_taux': 1.0}}
template_lexical {'intr_lieu': {'n': 57, 'exact': 54, 'parse': 57, 'exact_taux': 0.9474, 'parse_taux': 1.0}, 'trans': {'n': 64, 'exact': 61, 'parse': 64, 'exact_taux': 0.9531, 'parse_taux': 1.0}, 'est_lieu': {'n': 51, 'exact': 50, 'parse': 51, 'exact_taux': 0.9804, 'parse_taux': 1.0}, 'intr': {'n': 28, 'exact': 28, 'parse': 28, 'exact_taux': 1.0, 'parse_taux': 1.0}}
--- 48k_s3 vs 40k_s3
reel64 exact -1 pts -1.64 f1 -0.0015 parse 0
naturel exact -2 pts -0.67 f1 -0.0038 parse 0
externe exact -2 pts -0.4 f1 -0.0008 parse 2
template_random exact -1 pts -0.5 f1 -0.0018 parse 0
template_lexical exact 1 pts 0.5 f1 0.0043 parse 0
--- 48k_s3 vs 48k_s2
reel64 exact 3 pts 4.92 f1 0.0107 parse 0
naturel exact -4 pts -1.33 f1 -0.0025 parse 2
externe exact 8 pts 1.6 f1 0.0002 parse -1
template_random exact 0 pts 0.0 f1 -0.0036 parse 0
templ
… [588 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-4504 (bash: head -2 work/n1-neural/test_reel_64.jsonl > /tmp/reel2_seed3.jsonl && timeout 180 ~/gpu-env/bin/python tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt --data /tmp/reel2_seed3.jsonl --json /tmp/seed3_det_a.json --max-octets 320 --device cpu > /tmp/seed3_det_a.log 2>&1; echo rc=$?; tail -5 /tmp/seed3_det_a.log) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Second passage CPU pour vérifier le déterminisme champ par champ

- **bash** `{"command": "timeout 180 ~/gpu-env/bin/python tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt --data /tmp/reel2_seed3.jsonl --json /tmp/seed3_det_b.json --max-octets 320 --device cpu > /tmp/seed3_det_b.log 2>&1; echo rc=$?; tail -5 /tmp/seed3_det_b.log",  … [91 caractères tronqués]`

  ```
started background job bash-4508
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('/tmp/seed3_det_a.json'))\nprint({k:d[k] for k in ['n','exact','exact_taux','parse','parse_taux','f1_faits','faits_tp','faits_fp','faits_fn']})\nprint('keys',list(d.keys()))\nEOF", "description": "Lire résultat premier passage CPU"}`

  ```
{'n': 2, 'exact': 0, 'exact_taux': 0.0, 'parse': 2, 'parse_taux': 1.0, 'f1_faits': 0.2857, 'faits_tp': 2, 'faits_fp': 4, 'faits_fn': 6}
keys ['modele', 'data', 'parametres', 'n', 'exact', 'exact_taux', 'parse', 'parse_taux', 'faits_tp', 'faits_fp', 'faits_fn', 'f1_faits', 'par_template', 'echecs']
  ```

- **job_output** `{"job_id": "bash-4508", "wait": true, "timeout_ms": 120000}`

  ```
rc=0
 "exact_taux": 0.0,
 "parse": 2,
 "parse_taux": 1.0,
 "f1_faits": 0.2857
}
[status: completed, exit code: 0]
  ```

### 👤 Utilisateur

background job bash-4508 (bash: timeout 180 ~/gpu-env/bin/python tools/n1_neural_rsn.py eval --modele work/nuit-1218/n1/q28_nat10_continue_mix_48000_seed3.pt --data /tmp/reel2_seed3.jsonl --json /tmp/seed3_det_b.json --max-octets 320 --device cpu > /tmp/seed3_det_b.log 2>&1; echo rc=$?; tail -5 /tmp/seed3_det_b.log) finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "python3 - <<'EOF'\nimport json\na=json.load(open('/tmp/seed3_det_a.json')); b=json.load(open('/tmp/seed3_det_b.json'))\nprint('a==b:',a==b)\nprint('keys egaux:',a.keys()==b.keys())\nfor k in a:\n    if a[k]!=b[k]:\n        print('diff',k, str(a[k])[:100], str(b[k])[:100])\nEOF", "descri … [57 caractères tronqués]`

  ```
a==b: True
keys egaux: True
  ```

### 🤖 Assistant

⏵ Construction du JSON strict et de la fiche de résultat

- **bash** `{"command": "cat > /tmp/build_seed3.py <<'PY'\nimport json, statistics as st, os\nKINDS=['reel64','naturel','externe','template_random','template_lexical']\ndef load(p):\n    return json.load(open(p))\ndef jeu_entry(p, source_json):\n    d=load(p)\n    return {k:d[k] for k in ['n','exact','exact_tau … [33401 caractères tronqués]`

  ```
JSON written 40390
MD written 95 lines
  ```

- **bash** `{"command": "head -12 reports/rapport-n1-48k-seed3.md; echo '--- tail'; tail -8 reports/rapport-n1-48k-seed3.md; echo '--- json valid'; python3 - <<'EOF'\nimport json,re,os\nraw=open('reports/n1-48k-seed3.json',encoding='utf-8').read()\nd=json.loads(raw)\nassert not re.search(r'\\b(NaN|Infinity|-Inf … [650 caractères tronqués]`

  ```
# N1 nat10 48k graine 3 — réplication à 3 graines : 15/61 exact réel, 43/300 littérature, 37/500 externe
**Ligne N** · **Verdict pré-enregistré** : ✅ **positif** (réplication) — exact réel 15/61 ≥ 11/61 et littérature 43/300 > 32/300, avec gabarits 99,0 % / 96,5 % ≥ 90 % et parse 61/61 ; sur 3 graines 48k, la graine 3 est la meilleure en exact réel (15/61) et en externe (37/500) mais la moins bonne en littérature (43/300) et en gabarit lexical (193/200).
- **Chiffre** : 48k graine 3 — réel **15/61** exact (24,59 %, F1 **0,5046**, parse 61/61), littérature **43/300** (14,33 %, F1 0,4237, parse 299/300), externe **37/500** (7,40 %, F1 0,3592, parse 498/500), gabarits 198/200 (99,0 %, F1 0,9927) et 193/200 (96,5 %, F1 0,9763), parse 200/200 partout ; 3 graines 48k — exact réel moyen **12,67** (écart-type ddof=1 2,08 ; 11–15), F1 réel 0,4903 (0,0164), littérature moyenne 45,00 (2,00 ; 43–47, F1 0,4278 ± 0,0051), externe moyen 31,00 (5,29 ; 27–37, F1 0,3605 ± 0,0024) ; 3 graines 40k — exact réel 14,33 ± 1,53, littérature 43,67 ± 1,53 (F1 0,4233 ± 0,0066), externe 35,67 ± 3,51 (F1 0,3653 ± 0,0075).
- **Mesure** : évaluations greedy 0-shot (`--max-octets 320`) par `tools/n1_neural_rsn.py 
… [4369 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo ---; git diff --name-only", "description": "Vérifier qu'aucun fichier existant n'est modifié"}`

  ```
M journal/README.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/5c71fcf0-c2fd-4bd8-ae47-20da0a49dce1/
?? reports/n1-48k-seed3.json
?? reports/rapport-n1-48k-seed3.md
---
journal/README.md
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md
journal/sessions/MANIFEST.md
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche seed3 48k terminée. Livrables créés (aucun fichier existant modifié, aucun commit/git add, en-cours/roadmap/AGENTS/journal non touchés par moi) : reports/rapport-n1-48k-seed3.md (95 lignes) et reports/n1-48k-seed3.json (40 390 o, … [1781 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche seed3 48k et JSON strict créés, validés et transmis au parent

1. **Fait** — 48k graine 3 : réel 15/61 (24,59 %, F1 0,5046, parse 61/61), littérature 43/300 (14,33 %, F1 0,4237, parse 299/300), externe 37/500 (7,40 %, F1 0,3592, parse 498/500), gabarits 198/200 et 193/200 ; verdict pré-enregistré positif ; 3 graines 48k : exact 12,67 ± 2,08, F1 0,4903 ± 0,0164, littérature 45,00 ± 2,00, externe 31,00 ± 5,29 ; 40k : exact 14,33 ± 1,53, littérature 43,67 ± 1,53, externe 35,67 ± 3,51 ; arbitrage : 40k meilleur en exact/externe, 48k meilleur en littérature moyenne, F1 réel s3 48k 0,5046 > moyenne 40k 0,4935 mais < 40k s3 0,5061 ; variabilité inter-graines 48k nommée (4 items réel/littérature, 10 externe).
2. **Fichiers** — `reports/rapport-n1-48k-seed3.md` (95 lignes) et `reports/n1-48k-seed3.json` (40 390 o, strict `allow_nan=False`) ; aucun fichier existant modifié.
3. **Mesure** — lecture JSON ciblée + calcul Python des moyennes/écarts-types ddof=1 ; fuite vérifiée sur `train_mix10.jsonl` : 0/61 égalité et sous-chaîne >25 car. ; déterminisme CPU sur 2 items réels : deux passages `~/gpu-env/bin/python tools/n1_neural_rsn.py eval ... --device cpu` donnent `a == b` vraie (0/2 exact, parse 2/2, F1 0,2857) ; JSON rechargeable sans NaN/Infinity ; liens du rapport tous résolus.
4. **Contrôle négatif** — échoue : 48k s3 < 40k s3 en exact réel (15 vs 16), littérature (43 vs 45), externe (37 vs 39), gabarit random (198 vs 199) ; < 48k s2 en littérature (43 vs 47) et lexical (193 vs 197) ; F1 réel 0,5046 < 40k s3 0,5061 ; moyenne 48k < 40k en exact et externe ; parse non parfait (299/300, 498/500).
5. **Ce qui pourrait le rendre faux** — faibles effectifs et variabilité inter-graines (10 items en externe, 4 sur réel/littérature), trois graines partageant init/mélange/lr, cibles N1 classique sans gold humain, direction littérature 48k vs 40k incohérente (+3/+3/−2), F1 réel sous 40k s3, externe bas en absolu (7,40 %).
6. **Limites / non testé** — déterminisme de l'entraînement non rejoué, réexécution complète des 61 items non faite (contrôle sur 2 items), base 32k et contrôles négatifs de référence non réévalués, critère global 50 % exact / F1 0,5 non atteint.
7. **Prochaine action** — intégrer la ligne d'état et l'arbitrage 3 graines dans `en-cours`/`roadmap` par l'agent parent, puis décider la suite N1 (le critère global 50 % reste non atteint).
8. **Diff d'état (proposé pour en-cours, ≤ 60 mots)** — « N1 48k graine 3 : verdict pré-enregistré positif (réel 15/61, littérature 43/300, externe 37/500, gabarits 198/193 sur 200). Sur 3 graines : 40k meilleur en exact (14,33 vs 12,67) et externe (35,67 vs 31,00) ; 48k meilleur en littérature (45,00 vs 43,67), direction incohérente ; forte variabilité inter-graines (externe 27–37). Fiche `reports/rapport-n1-48k-seed3.md` + JSON. »
9. **Commit** — aucun (pas de `git add`).
10. **Blocage** — aucun.

