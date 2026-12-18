# Session DSH — relecture

- identifiant : `21c78ae0-fc27-47ac-90e8-72987dbdc92f`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:12:10
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Tâche autonome, échéance 90 min, arrêt sur résultat mesuré ou blocage nommé.

OBJECTIF : sur N4 (consigne courte), clore la question « couvrir chaque règle à l'entraînement vs séparer règle/donnée » : pré-enregistrer un split **par donnée** (mots tenus à l'écart) où **toutes les règles sont couvertes à l'entraînement**, entraîner le q28 142 M (`work/nuit-26-11/q28.pt`) avec `tools/sft_natif.py --terminateur`, puis mesurer exact/préfixe sur les mots tenus pour toutes les règles (y compris maj/min/crochets/trois_fois), avec contrôles négatifs. Lis d'abord : `docs/pilotage/backlog/N4-usage-sft.md`, `reports/rapport-n4-9-regles-analogues.md`, `reports/rapport-n4-10-split-regles.md`, `work/n4-analogie/eval-q28_n410_analogieA.log`, `tools/sft_natif.py`, `tools/generer_consignes_analogie.py`, `data/consignes_train.jsonl`, `data/consignes_val.jsonl`, `work/n4-sft-142m/consignes_inedites.jsonl`, `work/n4-sft-142m/eval_regles_*.jsonl`. Ne lis pas le reste du dépôt.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/generer_consignes_couverture.py` (générateur déterministe du corpus couverture + split mots tenus), `tools/tests/test_consignes_couverture.py`, `work/n4-couverture/` (corpus, checkpoints, logs), `reports/rapport-n4-11-couverture-regles.md`, `reports/resultats-n4-11-couverture.json`. Ne modifie aucun fichier existant, ne commite pas, ne fais pas `git add`. Utilise `~/gpu-env/bin/python`, GPU 1 uniquement (`CUDA_VISIBLE_DEVICES=1` ; GPU 0 réservé à un autre agent). Durée observée : 800 pas ≈ 3 min, éval ≈ 1 min.

EXIGENCES : (1) écrire le critère et le split AVANT entraînement dans le rapport (section pré-enregistrée : ≥ 80 % exact sur consignes tenues à l'écart, toutes règles couvertes, contrôle aléatoire et contrôle sans règle ; ne pas changer les seuils après mesure) ; (2) générer un corpus d'entraînement déterministe, graine 0, avec les règles couvertes (`Répète`, `Mets en majuscules`, `Mets en minuscules`, `Écris deux fois`, `Mets entre parenthèses`, `Mets entre guillemets`, `Mets entre crochets`, `Écris trois fois` — selon les règles réellement présentes dans les données existantes ; documente exactement lesquelles et les mots tenus exclus) ; (3) entraîner q28 142 M (800 pas, lot 4, lr 1e-4, terminateur) et évaluer par règle et global (exact/préfixe) ; (4) contrôles négatifs : base q28 non entraînée, mots tenus exclus du train (vérification de fuite 0), un contrôle de règle inversée/permutée si faisable ; (5) verdict honnête : la porte ≥80 % est-elle atteinte sur ce split par donnée, et qu'est-ce que cela ne prouve PAS (règle inédite zéro-shot, génération libre, un seul seed) ; (6) rapport fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + test(s) verts. Ne touche pas aux checkpoints existants.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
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

⏵ Lecture des documents et scripts exigés avant tout entraînement.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/N4-usage-sft.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-9-regles-analogues.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-10-split-regles.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-analogie/eval-q28_n410_analogieA.log"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_analogie.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_train.jsonl", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_val.jsonl", "limit": 60}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/consignes_inedites.jsonl", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/N4-usage-sft.md</path>
<type>file</type>
<content>
1: # N4 — Usage : SFT, service, sûreté
2: 
3: > **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
4: > **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
5: > **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
6: > **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).
7: 
8: ## Le besoin
9: 
10: Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.
11: 
12: **Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.
13: 
14: ## L'état
15: 
16: Génération greedy 160 octets (12 cohérents), service Python/Rust, jet
… [1657 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-9-regles-analogues.md</path>
<type>file</type>
<content>
1: # N4.9 — règles analogues : **9/20 exact sur règles inédites** (0/10 crochets, 9/10 trois_fois) contre 0/20 avant ; N4.10 analogie de casse : **0/20** (négatif)
2: 
3: > **Ligne de roadmap** : **N4** (consignes courtes) · **Date** : 2026-12-17
4: > **Verdict N4.9** : ✅ **le corpus d'analogie débloque partiellement les règles inédites** —
5: > le **142 M q28** entraîné sur 4 règles vues + 5 règles analogues (`parenthèses`, `guillemets`,
6: > `accolades`, `quatre fois`, `cinq fois`) atteint **9/20 exact** (10/20 préfixe) sur
7: > `consignes_inedites.jsonl` (`crochets`/`trois_fois`) contre **0/20** pour `q28-sft-termin`
8: > (4 règles vues seules) et `q28-sft-regles23` (2 règles vues). **Mais tout le gain vient de
9: > `trois_fois` (9/10 exact, 10/10 préfixe) ; `crochets` reste 0/10** malgré les règles analogues
10: > `parenthèses`/`guillemets`/`accolades`.
11: > **Verdict N4.10** : ❌ **négatif** — remplacer les tournures tenues (`Mets en majuscules`,
12: > `Mets en minuscules`) par des règles analogues (`Écris en capitales` / `Écris en bas de casse`,
13
… [13258 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-10-split-regles.md</path>
<type>file</type>
<content>
1: # N4.10 — split par règle : **0 transfert zéro-shot** — 2 règles vues → 20/20 et 98/98 sur elles, **0/20 et 0/98** sur les 2 règles tenues
2: 
3: > **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15
4: > **Verdict** : ❌ **négatif net pour le transfert de règle** — entraîné sur **2 règles vues**
5: > seulement (Répète, Écris deux fois ; 1 000 paires, 49 mots, termineur `\n`, 800 pas, lr 1e-4),
6: > le **142 M q28** est **exact 20/20** sur les règles vues × 10 mots tenus et **98/98** sur les
7: > règles vues × 49 mots vus, mais **0/20** (mots tenus) et **0/98** (mots vus) sur les **2 règles
8: > tenues** (Mets en majuscules, Mets en minuscules) — il recopie le mot (`désert` pour « Mets en
9: > majuscules : désert ») au lieu d'appliquer la transformation jamais vue. **Contrôles** : base
10: > q28 **0/0/0/0** partout ; le modèle **toutes règles** (N4.9 terminateur) fait **16/20**
11: > (mots tenus, règles tenues), **19/20** (mots tenus, règles vues), **98/98** et **98/98** (mots
12: > vus) — les exemples de chaque règle sont do
… [6863 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-analogie/eval-q28_n410_analogieA.log</path>
<type>file</type>
<content>
1: [val40] préfixe 18/40 · exact 18/40
2: [train40] préfixe 27/40 · exact 27/40
3: [inedites] préfixe 0/20 · exact 0/20
4: [vues_mots_tenus] préfixe 18/20 · exact 18/20
5: [tenues_mots_tenus] préfixe 0/20 · exact 0/20
6: [vues_mots_vus] préfixe 98/98 · exact 98/98
7: [tenues_mots_vus] préfixe 0/98 · exact 0/98

(End of file - total 7 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """sft_natif.py — SFT minimal de `drave-n0` sur des paires instruction/réponse.
3: 
4: Les réponses sont apprises par cœur ; l'évaluation mesure l'exactitude sur les
5: paires vues et sur quatre paires tenues à l'écart. Ce n'est pas un alignement
6: général : c'est un test de format.
7: 
8: N4.9 : `--terminateur` ajoute un `\n` à la fin de la cible (apprendre l'arrêt ;
9: l'évaluation coupe déjà sur l'octet 10). Sans lui, le modèle écrit la bonne
10: réponse puis continue à répéter (exact 0/40).
11: """
12: from __future__ import annotations
13: 
14: import argparse, json, pathlib, random, torch
15: import torch.nn.functional as F
16: from tools.native_model import NativeConfig, NativeModel
17: 
18: 
19: def paires(chemin):
20:     return [json.loads(l) for l in pathlib.Path(chemin).read_text().splitlines() if l.strip()]
21: 
22: 
23: def exemple(p, maxlen=128, terminateur=False):
24:     q = ("Q: " + p["q"] + "\nR:").encode()
25:     r = (" " + p["r"] + ("\n" if terminateur else "")).encode()
26:     ids = (q + r)[:maxlen]
27:     # On ne calcule
… [2450 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_analogie.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """generer_consignes_analogie.py — N4.9 : corpus d'analogie pour les consignes courtes.
3: 
4: Génère un JSONL déterministe (clés `q`, `r`, `regle`) à partir des **mots vus** dans
5: `data/consignes_train.jsonl` (49 mots uniques, en minuscules ; les 10 mots tenus de
6: `data/consignes_val.jsonl` sont exclus).
7: 
8: Règles générées (9 × 98 = 882 exemples) :
9: 
10: - règles **vues** dans `data/consignes_train.jsonl` (4) :
11:   - `repete`   : « Répète : m » → `m`
12:   - `maj`      : « Mets en majuscules : m » → `m.upper()`
13:   - `min`      : « Mets en minuscules : M » → `M.lower()`
14:   - `deux`     : « Écris deux fois : m » → `m m`
15: - règles **analogues**, jamais vues dans le train N4.9 (5) :
16:   - `parentheses` : « Mets entre parenthèses : m » → `(m)`
17:   - `guillemets`  : « Mets entre guillemets : m » → `« m »`
18:   - `accolades`   : « Mets entre accolades : m » → `{m}`
19:   - `quatre`      : « Écris quatre fois : m » → `m m m m`
20:   - `cinq`        : « Écris cinq fois : m » → `m m m m m`
21: 
22: Les règles d'év
… [4130 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_train.jsonl</path>
<type>file</type>
<content>
1: {"q": "Répète : canard", "r": "canard"}
2: {"q": "Mets en majuscules : lait", "r": "LAIT"}
3: {"q": "Écris deux fois : mouton", "r": "mouton mouton"}
4: {"q": "Répète : frère", "r": "frère"}
5: {"q": "Mets en majuscules : pain", "r": "PAIN"}
6: {"q": "Répète : route", "r": "route"}
7: {"q": "Mets en majuscules : fleur", "r": "FLEUR"}
8: {"q": "Écris deux fois : maison", "r": "maison maison"}
9: {"q": "Répète : fenêtre", "r": "fenêtre"}
10: {"q": "Écris deux fois : arbre", "r": "arbre arbre"}
11: {"q": "Répète : enfant", "r": "enfant"}
12: {"q": "Répète : mer", "r": "mer"}
13: {"q": "Mets en majuscules : père", "r": "PÈRE"}
14: {"q": "Mets en minuscules : TABLE", "r": "table"}
15: {"q": "Écris deux fois : soir", "r": "soir soir"}
16: {"q": "Mets en majuscules : fleur", "r": "FLEUR"}
17: {"q": "Mets en majuscules : sœur", "r": "SŒUR"}
18: {"q": "Mets en majuscules : enfant", "r": "ENFANT"}
19: {"q": "Mets en minuscules : SŒUR", "r": "sœur"}
20: {"q": "Répète : montagne", "r": "montagne"}
21: {"q": "Mets en majuscules : cheval", "r": "CHEVAL"}
22: {"q": "Répète : arbr
… [1977 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_val.jsonl</path>
<type>file</type>
<content>
1: {"q": "Écris deux fois : tour", "r": "tour tour"}
2: {"q": "Mets en majuscules : désert", "r": "DÉSERT"}
3: {"q": "Répète : forêt", "r": "forêt"}
4: {"q": "Écris deux fois : neige", "r": "neige neige"}
5: {"q": "Écris deux fois : nuage", "r": "nuage nuage"}
6: {"q": "Mets en minuscules : DÉSERT", "r": "désert"}
7: {"q": "Écris deux fois : vent", "r": "vent vent"}
8: {"q": "Mets en minuscules : ÎLE", "r": "île"}
9: {"q": "Écris deux fois : pont", "r": "pont pont"}
10: {"q": "Mets en minuscules : NUAGE", "r": "nuage"}
11: {"q": "Répète : plage", "r": "plage"}
12: {"q": "Mets en minuscules : FORÊT", "r": "forêt"}
13: {"q": "Mets en minuscules : NEIGE", "r": "neige"}
14: {"q": "Écris deux fois : orage", "r": "orage orage"}
15: {"q": "Répète : nuage", "r": "nuage"}
16: {"q": "Répète : tour", "r": "tour"}
17: {"q": "Mets en majuscules : pont", "r": "PONT"}
18: {"q": "Répète : île", "r": "île"}
19: {"q": "Mets en majuscules : neige", "r": "NEIGE"}
20: {"q": "Mets en majuscules : vent", "r": "VENT"}
21: {"q": "Répète : pont", "r": "pont"}
22: {"q": "Répète : orage", "r": "or
… [981 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/consignes_inedites.jsonl</path>
<type>file</type>
<content>
1: {"q": "Mets entre crochets : canard", "r": "[canard]", "regle": "crochets"}
2: {"q": "Écris trois fois : canard", "r": "canard canard canard", "regle": "trois_fois"}
3: {"q": "Mets entre crochets : lait", "r": "[lait]", "regle": "crochets"}
4: {"q": "Écris trois fois : lait", "r": "lait lait lait", "regle": "trois_fois"}
5: {"q": "Mets entre crochets : mouton", "r": "[mouton]", "regle": "crochets"}
6: {"q": "Écris trois fois : mouton", "r": "mouton mouton mouton", "regle": "trois_fois"}
7: {"q": "Mets entre crochets : frère", "r": "[frère]", "regle": "crochets"}
8: {"q": "Écris trois fois : frère", "r": "frère frère frère", "regle": "trois_fois"}
9: {"q": "Mets entre crochets : pain", "r": "[pain]", "regle": "crochets"}
10: {"q": "Écris trois fois : pain", "r": "pain pain pain", "regle": "trois_fois"}
11: {"q": "Mets entre crochets : route", "r": "[route]", "regle": "crochets"}
12: {"q": "Écris trois fois : route", "r": "route route route", "regle": "trois_fois"}
13: {"q": "Mets entre crochets : fleur", "r": "[fleur]", "regle": "crochets"}
14: {"q": 
… [632 caractères tronqués]
  ```

- **glob** `{"pattern": "work/n4-sft-142m/eval_regles_*.jsonl", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl
work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl
work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl
work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl
  ```

### 🤖 Assistant

⏵ Lecture des jeux d'évaluation existants et vérification de l'environnement GPU.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl", "limit": 30}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl", "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl</path>
<type>file</type>
<content>
1: {"q": "Mets en majuscules : désert", "r": "DÉSERT"}
2: {"q": "Mets en minuscules : DÉSERT", "r": "désert"}
3: {"q": "Mets en minuscules : ÎLE", "r": "île"}
4: {"q": "Mets en minuscules : NUAGE", "r": "nuage"}
5: {"q": "Mets en minuscules : FORÊT", "r": "forêt"}
6: {"q": "Mets en minuscules : NEIGE", "r": "neige"}
7: {"q": "Mets en majuscules : pont", "r": "PONT"}
8: {"q": "Mets en majuscules : neige", "r": "NEIGE"}
9: {"q": "Mets en majuscules : vent", "r": "VENT"}
10: {"q": "Mets en minuscules : PLAGE", "r": "plage"}
11: {"q": "Mets en minuscules : VENT", "r": "vent"}
12: {"q": "Mets en majuscules : tour", "r": "TOUR"}
13: {"q": "Mets en minuscules : ORAGE", "r": "orage"}
14: {"q": "Mets en majuscules : plage", "r": "PLAGE"}
15: {"q": "Mets en majuscules : nuage", "r": "NUAGE"}
16: {"q": "Mets en minuscules : PONT", "r": "pont"}
17: {"q": "Mets en majuscules : orage", "r": "ORAGE"}
18: {"q": "Mets en majuscules : forêt", "r": "FORÊT"}
19: {"q": "Mets en minuscules : TOUR", "r": "tour"}
20: {"q": "Mets en majuscules : île", "r": "ÎLE"}

(E
… [39 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl</path>
<type>file</type>
<content>
1: {"q": "Écris deux fois : tour", "r": "tour tour"}
2: {"q": "Répète : forêt", "r": "forêt"}
3: {"q": "Écris deux fois : neige", "r": "neige neige"}
4: {"q": "Écris deux fois : nuage", "r": "nuage nuage"}
5: {"q": "Écris deux fois : vent", "r": "vent vent"}
6: {"q": "Écris deux fois : pont", "r": "pont pont"}
7: {"q": "Répète : plage", "r": "plage"}
8: {"q": "Écris deux fois : orage", "r": "orage orage"}
9: {"q": "Répète : nuage", "r": "nuage"}
10: {"q": "Répète : tour", "r": "tour"}
11: {"q": "Répète : île", "r": "île"}
12: {"q": "Répète : pont", "r": "pont"}
13: {"q": "Répète : orage", "r": "orage"}
14: {"q": "Écris deux fois : forêt", "r": "forêt forêt"}
15: {"q": "Écris deux fois : désert", "r": "désert désert"}
16: {"q": "Répète : désert", "r": "désert"}
17: {"q": "Répète : neige", "r": "neige"}
18: {"q": "Répète : vent", "r": "vent"}
19: {"q": "Écris deux fois : île", "r": "île île"}
20: {"q": "Écris deux fois : plage", "r": "plage plage"}

(End of file - total 20 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl</path>
<type>file</type>
<content>
1: {"q": "Mets en majuscules : ami", "r": "AMI"}
2: {"q": "Mets en minuscules : AMI", "r": "ami"}
3: {"q": "Mets en majuscules : arbre", "r": "ARBRE"}
4: {"q": "Mets en minuscules : ARBRE", "r": "arbre"}
5: {"q": "Mets en majuscules : canard", "r": "CANARD"}
6: {"q": "Mets en minuscules : CANARD", "r": "canard"}
7: {"q": "Mets en majuscules : chat", "r": "CHAT"}
8: {"q": "Mets en minuscules : CHAT", "r": "chat"}
9: {"q": "Mets en majuscules : cheval", "r": "CHEVAL"}
10: {"q": "Mets en minuscules : CHEVAL", "r": "cheval"}
11: {"q": "Mets en majuscules : chien", "r": "CHIEN"}
12: {"q": "Mets en minuscules : CHIEN", "r": "chien"}
13: {"q": "Mets en majuscules : eau", "r": "EAU"}
14: {"q": "Mets en minuscules : EAU", "r": "eau"}
15: {"q": "Mets en majuscules : enfant", "r": "ENFANT"}
16: {"q": "Mets en minuscules : ENFANT", "r": "enfant"}
17: {"q": "Mets en majuscules : femme", "r": "FEMME"}
18: {"q": "Mets en minuscules : FEMME", "r": "femme"}
19: {"q": "Mets en majuscules : fenêtre", "r": "FENÊTRE"}
20: {"q": "Mets en minuscules : FENÊTRE", "r": 
… [617 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl</path>
<type>file</type>
<content>
1: {"q": "Répète : ami", "r": "ami"}
2: {"q": "Écris deux fois : ami", "r": "ami ami"}
3: {"q": "Répète : arbre", "r": "arbre"}
4: {"q": "Écris deux fois : arbre", "r": "arbre arbre"}
5: {"q": "Répète : canard", "r": "canard"}
6: {"q": "Écris deux fois : canard", "r": "canard canard"}
7: {"q": "Répète : chat", "r": "chat"}
8: {"q": "Écris deux fois : chat", "r": "chat chat"}
9: {"q": "Répète : cheval", "r": "cheval"}
10: {"q": "Écris deux fois : cheval", "r": "cheval cheval"}
11: {"q": "Répète : chien", "r": "chien"}
12: {"q": "Écris deux fois : chien", "r": "chien chien"}
13: {"q": "Répète : eau", "r": "eau"}
14: {"q": "Écris deux fois : eau", "r": "eau eau"}
15: {"q": "Répète : enfant", "r": "enfant"}
16: {"q": "Écris deux fois : enfant", "r": "enfant enfant"}
17: {"q": "Répète : femme", "r": "femme"}
18: {"q": "Écris deux fois : femme", "r": "femme femme"}
19: {"q": "Répète : fenêtre", "r": "fenêtre"}
20: {"q": "Écris deux fois : fenêtre", "r": "fenêtre fenêtre"}
21: {"q": "Répète : fleur", "r": "fleur"}
22: {"q": "Écris deux fois : fleur", "r
… [480 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/nuit-26-11/q28.pt work/n4-sft-142m/ 2>&1 | head -40; echo ---; nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv,noheader 2>&1; echo ---; ls tools/tests/test_consignes_analogie.py 2>&1", "description": "Check checkpoints, GPU state, existing test file"}`

  ```
-rw-r--r--. 1 stephane stephane 542M 27 nov 06:39 work/nuit-26-11/q28.pt

work/n4-sft-142m/:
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
-rw-r--r--. 1 stephane stephane 
… [1687 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des règles réellement présentes dans les corpus existants.

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, collections\nfor f in [\"data/consignes_train.jsonl\",\"data/consignes_val.jsonl\",\"work/n4-sft-142m/consignes_inedites.jsonl\"]:\n    rows=[json.loads(l) for l in pathlib.Path(f).read_text().splitlines() if l.strip()]\n    c=collect … [937 caractères tronqués]`

  ```
data/consignes_train.jsonl 2000 {'Répète': 500, 'Mets en majuscules': 500, 'Écris deux fois': 500, 'Mets en minuscules': 500}
  keys dict_keys(['q', 'r'])
data/consignes_val.jsonl 40 {'Écris deux fois': 10, 'Mets en majuscules': 10, 'Répète': 10, 'Mets en minuscules': 10}
  keys dict_keys(['q', 'r'])
work/n4-sft-142m/consignes_inedites.jsonl 20 {'Mets entre crochets': 10, 'Écris trois fois': 10}
  keys dict_keys(['q', 'r', 'regle'])
train mots 49 ['ami', 'arbre', 'canard', 'chat', 'cheval', 'chien', 'eau', 'enfant', 'femme', 'fenêtre', 'fleur', 'frère', 'homme', 'jardin', 'jour', 'lait', 'lapin', 'livre', 'loup', 'lune', 'maison', 'matin', 'mer', 'montagne', 'mouton', 'mère', 'nuit', 'oiseau', 'ours', 'pain', 'pays', 'poisson', 'pomme', 'porte', 'poule', 'père', 'renard', 'rivière', 'route', 'soir', 'soleil', 'souris', 'sœur', 'table', 'tigre', 'vache', 'village', 'ville', 'étoile']
val mots 10 ['désert', 'forêt', 'neige', 'nuage', 'orage', 'plage', 'pont', 'tour', 'vent', 'île']
overlap set()
train formes Counter({'lower': 1500, 'upper': 500})
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py --help 2>&1 | head -60", "description": "Inspect evaluation script CLI options"}`

  ```
usage: eval_split.py [-h] --modele MODELE [--device DEVICE] --jeu JEU
                     --sortie SORTIE

options:
  -h, --help       show this help message and exit
  --modele MODELE
  --device DEVICE
  --jeu JEU
  --sortie SORTIE
  ```

### 🤖 Assistant

⏵ Vérification de l'état local et création du générateur déterministe du corpus.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -20; echo ---; ls -ld work/n4-couverture reports/rapport-n4-11-couverture-regles.md reports/resultats-n4-11-couverture.json tools/generer_consignes_couverture.py tools/tests/test_consignes_couverture.py 2>&1 … [54 caractères tronqués]`

  ```
M docs/pilotage/backlog/dependances.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/manques.md
 M docs/pilotage/roadmap-n-natif.md
---
ls: cannot access 'work/n4-couverture': No such file or directory
ls: cannot access 'reports/rapport-n4-11-couverture-regles.md': No such file or directory
ls: cannot access 'reports/resultats-n4-11-couverture.json': No such file or directory
ls: cannot access 'tools/generer_consignes_couverture.py': No such file or directory
ls: cannot access 'tools/tests/test_consignes_couverture.py': No such file or directory
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Écriture du générateur `tools/generer_consignes_couverture.py` et de ses tests.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", "content": "#!/usr/bin/env python3\n\"\"\"generer_consignes_couverture.py — N4.11 : split par donnée (mots tenus) à règles couvertes.\n\nConstruit un corpus d'entraînement **déterministe** (graine  … [14013 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests du générateur N4.11 `tools/generer_consignes_couverture.py`.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimport sys\ … [6213 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Génération du corpus/jeux et exécution des tests unitaires.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python tools/generer_consignes_couverture.py --sortie-dir work/n4-couverture > work/n4-couverture.gen.log 2>&1; rc=$?; head -60 work/n4-couverture.gen.log; echo \"rc=$rc\"; mv work/n4-couverture.gen.log work/n4-couvertu … [155 caractères tronqués]`

  ```
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", line 335, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", line 329, in main
    manifeste = generer_tout(pathlib.Path(a.sortie_dir), pathlib.Path(a.data_train),
                             pathlib.Path(a.data_val), a.graine)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", line 274, in generer_tout
    controle_aleatoire = generer_controle_aleatoire(eval_tenus, graine)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", line 165, in generer_controle_aleatoire
    raise AssertionError("le contrôle aléatoire conserve un attendu")
AssertionError: le contrôle aléatoire conserve un attendu
rc=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py", line 155, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_couverture.py", line 150, in
… [473 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du contrôle aléatoire pour gérer les attendus dupliqués (p. ex. `tour`).

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py", "old_string": "    n = len(eval_items)\n    cibles = [e[\"r\"] for e in eval_items]\n    random.Random(graine).shuffle(cibles)\n    sortie: list[dict] = []\n    for i, e in enumerate(eval_items):\n … [1011 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_couverture.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python tools/generer_consignes_couverture.py --sortie-dir work/n4-couverture > work/n4-couverture/generation.log 2>&1; rc=$?; cat work/n4-couverture/generation.log; echo \"rc=$rc\"; ~/gpu-env/bin/python tools/tests/test … [78 caractères tronqués]`

  ```
{
 "graine": 0,
 "data_train": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_train.jsonl",
 "data_val": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/consignes_val.jsonl",
 "mots_vus": 49,
 "mots_tenus": 10,
 "liste_mots_tenus": [
  "désert",
  "forêt",
  "neige",
  "nuage",
  "orage",
  "plage",
  "pont",
  "tour",
  "vent",
  "île"
 ],
 "regles": [
  {
   "regle": "repete",
   "libelle": "Répète",
   "train": 98
  },
  {
   "regle": "maj",
   "libelle": "Mets en majuscules",
   "train": 98
  },
  {
   "regle": "min",
   "libelle": "Mets en minuscules",
   "train": 98
  },
  {
   "regle": "deux",
   "libelle": "Écris deux fois",
   "train": 98
  },
  {
   "regle": "parentheses",
   "libelle": "Mets entre parenthèses",
   "train": 98
  },
  {
   "regle": "guillemets",
   "libelle": "Mets entre guillemets",
   "train": 98
  },
  {
   "regle": "crochets",
   "libelle": "Mets entre crochets",
   "train": 98
  },
  {
   "regle": "trois_fois",
   "libelle": "Écris trois fois",
   "train": 98
  }
 ],
 "comptes": {
  "corpus_train_couverture.jsonl": 784,
  "eval_tenus_canonique.jsonl": 80,
  "eval_tenus_deux_casses.jsonl": 160,
  "eval_vus_canonique.jsonl": 392,

… [2117 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test de l'outil d'évaluation existant sur la base q28 (GPU 1) pour vérifier le format.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/nuit-26-11/q28.pt --device cuda --jeu crochets=work/n4-couverture/eval_tenus_crochets.jsonl --jeu repete=work/n4-couverture/ev … [851 caractères tronqués]`

  ```
[crochets] préfixe 0/10 · exact 0/10
[repete] préfixe 0/10 · exact 0/10
rc=0
True 3685
<class 'dict'> ['modele', 'parametres', 'jeux']
modele work/nuit-26-11/q28.pt
parametres 141935400
jeux ['crochets', 'repete']
{'crochets': {'n': 10, 'prefixe': '0/10', 'exact': '0/10', 'prefixe_n': 0, 'exact_n': 0, 'details': [{'q': 'Mets entre crochets : désert', 'attendu': '[désert]', 'obtenu': 'The Star Wars est un film amér', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : forêt', 'attendu': '[forêt]', 'obtenu': 'The Story of the Story est un f', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : neige', 'attendu': '[neige]', 'obtenu': 'Mets en anglais : Rangers () es', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : nuage', 'attendu': '[nuage]', 'obtenu': 'The Star Wars (né le à San Fr', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : orage', 'attendu': '[orage]', 'obtenu': 'Mets en fa majeur : Marianne Me', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : plage', 'attendu': '[plage]', 'obtenu': 'Mets en anglais : Rangers (Revi', 'prefixe': False, 'exact': False}, {'q': 'Mets entre crochets : pont', 'attendu': '[pon
… [1875 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la section de pré-enregistrement (critère, split, contrôles, seuils) avant tout entraînement.

- **bash** `{"command": "date -u '+%Y-%m-%d %H:%M:%S UTC'; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum tools/generer_consignes_couverture.py work/n4-couverture/corpus_train_couverture.jsonl work/n4-couverture/eval_tenus_canonique.jsonl work/n4-couverture/eval_tenus_deux_casses.jsonl work/n4- … [273 caractères tronqués]`

  ```
2026-12-18 16:15:22 UTC
663f5bb938ed80c92250c73069d48ce0183b7a1107f7008b4ebb03e8af5d7629  tools/generer_consignes_couverture.py
c92226303cb74df5968faae277f58ebcee489cc56160e90396f00ef3dca67aac  work/n4-couverture/corpus_train_couverture.jsonl
854e7b4bfcb7205c9a77d9b8b668319124c3bc5ea3d9f98df6d9427c12a126cb  work/n4-couverture/eval_tenus_canonique.jsonl
06ed30c09eda3f2717b7e4d9b60c5328dc898b9259841ef9b124ea1e8f889d1f  work/n4-couverture/eval_tenus_deux_casses.jsonl
6120de037bd7ae258f6bd7cd556230793c113ef96c6fd85328cf5cfe741179f7  work/n4-couverture/eval_vus_canonique.jsonl
7616b6742172c06f8b70b1c791fbccfbb6c1ea1f954afad8963e82c3432912ef  work/n4-couverture/controle_aleatoire.jsonl
012c53cf86c144566274a1b5e1ac82edeb0021fbf61e7c6ea56aa8565f449e19  work/n4-couverture/controle_sans_regle.jsonl
6843a906807b72c2da67d14666404a7e6860bb9da38dc578f835bc3ab20e83c0  work/n4-couverture/controle_permute.jsonl
045d627837c58b387c5f5d7fed6ef3b3e463999a83e3c5c910330a7503c4ac91  work/n4-couverture/controle_inversion_casse.jsonl
  ```

### 🤖 Assistant

⏵ Écriture du rapport pré-enregistré (section gelée avant SFT) et de sa copie horodatée.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "content": "# N4.11 — couverture des règles à l'entraînement, split par donnée (mots tenus)\n\n> **Statut de ce fichier au moment de l'écriture** : section de **pré-enregistrement** rédigée\n> … [5747 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cp reports/rapport-n4-11-couverture-regles.md work/n4-couverture/preregistrement.md && sha256sum reports/rapport-n4-11-couverture-regles.md work/n4-couverture/preregistrement.md && rm -f work/n4-couverture/test_eval_format.json work/ … [99 caractères tronqués]`

  ```
ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822  reports/rapport-n4-11-couverture-regles.md
ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822  work/n4-couverture/preregistrement.md
  ```

### 🤖 Assistant

⏵ Pré-enregistrement gelé ; entraînement q28 142 M (800 pas, lot 4, lr 1e-4, terminateur, GPU 1).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -u '+start %Y-%m-%d %H:%M:%S UTC' | tee work/n4-couverture/train.log && PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture. … [390 caractères tronqués]`

  ```
start 2026-12-18 16:15:50 UTC
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/sft_natif.py:63: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
  print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0713
pas 200 · perte 0.0470
pas 300 · perte 0.0031
pas 400 · perte 0.0029
pas 500 · perte 0.0112
pas 600 · perte 0.0006
pas 700 · perte 0.0030
pas 800 · perte 0.0003
{
 "sortie": "work/n4-couverture/q28-couverture.pt",
 "pas": 800,
 "paires": 784,
 "terminateur": true
}
end 2026-12-18 16:16:47 UTC
rc=0
-rw-r--r--. 1 stephane stephane 542M 18 déc 11:16 work/n4-couverture/q28-couverture.pt
  ```

### 🤖 Assistant

⏵ Évaluation du modèle entraîné : 8 règles tenues, E160, mots vus et contrôles négatifs (GPU 1).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -u '+start %Y-%m-%d %H:%M:%S UTC' | tee work/n4-couverture/eval_q28-couverture.log && time PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/n4-couverture/q28-couverture.pt --d … [1350 caractères tronqués]`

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
rc=0
[stderr]

real	1m17,626s
user	1m20,764s
sys	0m1,236s
  ```

### 🤖 Assistant

⏵ Évaluation de la base q28 non entraînée sur E80 (contrôle négatif, GPU 1).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && date -u '+start %Y-%m-%d %H:%M:%S UTC' | tee work/n4-couverture/eval_base_q28.log && time PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python work/n4-sft-142m/eval_split.py --modele work/nuit-26-11/q28.pt --device cuda --jeu ten … [357 caractères tronqués]`

  ```
start 2026-12-18 16:18:18 UTC
[tenus_canonique] préfixe 0/80 · exact 0/80
end 2026-12-18 16:18:44 UTC
rc=0
[stderr]

real	0m25,241s
user	0m28,320s
sys	0m1,279s
  ```

### 🤖 Assistant

⏵ Analyse détaillée des prédictions : échecs par règle, contrôle sans règle non-identité, et agrégats.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'PY'\nimport json\nfrom pathlib import Path\ntr=json.loads(Path(\"work/n4-couverture/eval_q28-couverture.json\").read_text())\nbase=json.loads(Path(\"work/n4-couverture/eval_base_q28.json\").read_text())\npri … [3050 caractères tronqués]`

  ```
model work/n4-couverture/q28-couverture.pt params 141935400
repete       exact 9/10 prefixe 9/10
   FAIL 'Répète : forêt' attendu 'forêt' obtenu 'forèt'
maj          exact 7/10 prefixe 7/10
   FAIL 'Mets en majuscules : désert' attendu 'DÉSERT' obtenu 'DéSERT'
   FAIL 'Mets en majuscules : forêt' attendu 'FORÊT' obtenu 'FORÈT'
   FAIL 'Mets en majuscules : île' attendu 'ÎLE' obtenu 'ÉSLE'
min          exact 8/10 prefixe 8/10
   FAIL 'Mets en minuscules : FORÊT' attendu 'forêt' obtenu 'forère'
   FAIL 'Mets en minuscules : ÎLE' attendu 'île' obtenu 'àè'
deux         exact 10/10 prefixe 10/10
parentheses  exact 10/10 prefixe 10/10
guillemets   exact 10/10 prefixe 10/10
crochets     exact 9/10 prefixe 9/10
   FAIL 'Mets entre crochets : île' attendu '[île]' obtenu '[Êle]'
trois_fois   exact 10/10 prefixe 10/10
GLOBAL E80 73 80 91.25% prefixe 73
E160 138 160 prefixe 138
V392 389 392 prefixe 389
controle_aleatoire 0 80 prefixe 0
controle_sans_regle 10 80 prefixe 10
controle_permute 0 80 prefixe 0
controle_inversion_casse 0 20 prefixe 0
sans_regle details sample: [('Fais ceci : désert', 'désert', 'désert', True), ('Fais ceci : forêt', 'forêt', 'forêt', True), ('Fais ceci : neige', 'neige
… [1552 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul des agrégats vérifiés et écriture du JSON strict de résultats.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python - <<'PY'\nimport json, hashlib, pathlib\nfrom collections import OrderedDict\nR=pathlib.Path(\".\")\ndef sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()\ndef load_jsonl(p): return [json.lo … [13302 caractères tronqués]`

  ```
wrote reports/resultats-n4-11-couverture.json 15626
strict OK gate True 73 0 70 controles_ok True
  ```

### 🤖 Assistant

⏵ Correction d'une formulation du JSON, puis rédaction complète du rapport (fiche 10 lignes + résultats + verdict).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"5 des 7\\|accents\" reports/resultats-n4-11-couverture.json", "description": "Locate wording to correct in results JSON"}`

  ```
492:      "absence de dépendance aux accents (5 des 7 échecs E80 sont des accents/casse)"
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json", "old_string": "      \"absence de dépendance aux accents (5 des 7 échecs E80 sont des accents/casse)\"", "new_string": "      \"absence de dépendance aux accents (7/7 échecs E80 portent sur des m … [39 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "old_string": "# N4.11 — couverture des règles à l'entraînement, split par donnée (mots tenus)\n\n> **Statut de ce fichier au moment de l'écriture** : section de **pré-enregistrement** rédigée … [2459 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lecture du JSON puis correction de la mention des accents.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json", "offset": 470, "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json</path>
<type>file</type>
<content>
470:         "exact_pct": 0.0,
471:         "prefixe_n": 0,
472:         "prefixe_pct": 0.0,
473:         "jeu": "controle_inversion_casse.jsonl",
474:         "seuil_max_exact_pct": 10.0,
475:         "respecte": true,
476:         "description": "préfixes Mets en majuscules / Mets en minuscules échangés (20 items), attendu d'origine inchangé"
477:       }
478:     },
479:     "tous_controles_respectes": true
480:   },
481:   "porte": {
482:     "critere": "exact >= 80 % sur E80 (consignes mots tenus, 8 règles couvertes au train)",
483:     "seuil_pct": 80.0,
484:     "observe_exact_pct": 91.25,
485:     "observe_exact": "73/80",
486:     "atteinte": true,
487:     "verdict": "porte_atteinte (73/80 = 91,25 % exact) — les contrôles négatifs échouent comme attendu",
488:     "ce_que_cela_ne_prouve_pas": [
489:       "généralisation zéro-shot à une règle inédite (non testée ici ; nulle en N4.10)",
490:       "génération libre hors du format Q:/R:",
491:       "stabilité à un autre seed, lr, nombre de pas ou autre init",
492:       "absence de dépendance aux
… [1209 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json", "old_string": "      \"absence de dépendance aux accents (5 des 7 échecs E80 sont des accents/casse)\"", "new_string": "      \"absence de dépendance aux accents (7/7 échecs E80 portent sur des m … [39 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/resultats-n4-11-couverture.json has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md</path>
<type>file</type>
<content>
1: # N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
2: > **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
3: > **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
4: > **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus exclus (fuite 0), générateur `tools/generer_consignes_couverture.py`, tests `tools/tests/test_consignes_couverture.py` (8 verts).
5: > **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — tous ≤ 10 % comme pré-enregistré.
6: > **Ce qui pourrait le rendre faux** : un seul seed/lr/800 pas ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 
… [3132 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "offset": 80, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md</path>
<type>file</type>
<content>
80: - Modèle : `work/nuit-26-11/q28.pt` (142 M, q28), init non modifiée.
81: - Commande : `PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/sft_natif.py
82:   --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl
83:   --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur
84:   --sortie work/n4-couverture/q28-couverture.pt`
85: - Évaluation : `work/n4-sft-142m/eval_split.py`, greedy 32 o, arrêt sur `\n`, exact et préfixe,
86:   GPU 1, sur `E80` (global + 8 règles), `E160`, `V392`, base `E80`, et les 4 contrôles négatifs.
87: - Reproductibilité : corpus graine 0 ; `sft_natif.py` fixe `torch.manual_seed(1)` et
88:   `random.Random(0)` pour l'échantillonnage (un seul run, un seul seed).
89: 
90: ### Limites anticipées (à ne pas confondre avec la porte)
91: 
92: La porte ne prouve **pas** : la généralisation zéro-shot à une **règle inédite** (question
93: distincte, déjà négative en N4.10), la **génération libre** hors du format `Q: …\nR:`, ni la
94: stabilité à un autre **seed**, un autre lr ou plus de pas. 
… [146 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout des résultats mesurés, contrôles, verdict et reproduction au rapport.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "old_string": "---\n\n---", "new_string": "---\n\n---\n\n## 1. Résultats mesurés (après entraînement)\n\nEntraînement : `work/nuit-26-11/q28.pt` → `work/n4-couverture/q28-couverture.pt`, 800 p … [6700 caractères tronqués]`

  ```
Error: old_string was not found in "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md"
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "old_string": "split par **donnée** quand chaque règle est couverte.\n\n---", "new_string": "split par **donnée** quand chaque règle est couverte.\n\n---\n\n## 1. Résultats mesurés (après entr … [6800 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation finale : tests, JSON strict, intégrité du pré-enregistrement et fichiers créés.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ~/gpu-env/bin/python tools/tests/test_consignes_couverture.py && ~/gpu-env/bin/python - <<'PY'\nimport json, pathlib, hashlib\n# JSON strict\np=pathlib.Path(\"reports/resultats-n4-11-couverture.json\")\ndef reject(x): raise ValueErro … [1792 caractères tronqués]`

  ```
8 tests OK
JSON strict OK 15537 octets porte 73/80 91.25 atteinte True
nb lignes rapport: 202
1 # N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
2 > **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; tém
3 > **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl
4 > **Dispositif** : split par donnée — 49 mots vus × 8 règles × 2 casses = 784 paires (graine 0, 98/règle), 10 mots tenus
5 > **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopié
6 > **Ce qui pourrait le rendre faux** : un seul seed/lr/800 pas ; 80 paires seulement ; 10 mots tenus fixés ; 7/7 échecs 
7 > **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregist
8 > **Ce que ça ne prouve pas** : règle inédite zéro-shot (0/98 en N4.10), génération libre, stabilité multi-seed, factori
9 > **JSON / tests** : `reports/resultats-n4-11-couverture.json` (strict) · `tools/tests/test_consignes_couverture.py` 8 t
10 > **Fichiers** : `reports/rappor
… [17028 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nettoyage du cache Python généré et clarification du libellé des contrôles dans la fiche.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && p=\"tools/__pycache__/generer_consignes_couverture.cpython-313.pyc\"; if [ -f \"$p\" ]; then rm -- \"$p\" && echo \"removed $p\"; else echo \"no pyc\"; fi; ls tools/__pycache__ 2>/dev/null | grep -i couverture || echo \"no couverture … [72 caractères tronqués]`

  ```
removed tools/__pycache__/generer_consignes_couverture.cpython-313.pyc
no couverture pyc remaining
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "old_string": "> **Contrôle négatif** : base q28 0/80 ; aléatoire 0/80 ; sans règle 0/70 hors identité (10/80, dont 10 `repete` recopiés) ; règle permutée 0/80 ; inversion maj/min 0/20 — tous  … [253 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md", "old_string": "  préfixe identique, toutes les règles couvertes à l'entraînement (98 paires/règle), fuite 0,\n  contrôles négatifs tous sous 10 %. Le pendant N4.10 (split par règle, règles ten … [268 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n4-11-couverture-regles.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoportant à l'agent parent.

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — Porte N4.11 atteinte sur split par donnée : 73/80 exact = 91,25 % (préfixe identique) sur 8 règles × 10 mots tenus, toutes règles couvertes au train (98 paires/règle, 784, graine 0, fuite 0) ; E160 138/160 (86,25 %), témoin … [2098 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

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

