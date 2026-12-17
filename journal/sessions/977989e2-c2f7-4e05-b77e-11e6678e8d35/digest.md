# Session DSH — relecture

- identifiant : `977989e2-c2f7-4e05-b77e-11e6678e8d35`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:46:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome, bornée à ~60 min : construire un corpus français naturel ~10× plus grand et divers que work/n1-neural/corpus_naturel_grand, pour le N1 neural q28.

CONTRAINTES ABSOLUES : ne touche JAMAIS à docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/, et ne fais AUCUN git add/commit/push. Ne modifie pas tools/n1_neural_rsn.py (d'autres y travaillent) ; crée un nouveau module tools/n1_neural_naturel.py et un test tools/tests/test_n1_neural_naturel.py. Tu peux lire/import tools.n1_neural_rsn (N1Surface, rendre_compact, normaliser, _jeu_reel_exclu, _phrases_litteraires). N'écris que dans tools/n1_neural_naturel.py, tools/tests/test_n1_neural_naturel.py et work/n1-naturel-10x/ (données + stats). Ne tue aucun processus.

OBJECTIF :
1. Extraire des phrases françaises naturelles depuis plusieurs sources disponibles : data/corpus_litt_propre/{train,val,test}.txt, data/corpus_fr_litterature.txt, data/corpus_fr_val.txt, data/udhr/_fra.txt, data/presse/presse_2026.json, data/onu/onu_2026.json, data/jw/jw_2026.json (inspecte les formats JSON pour extraire les textes), éventuellement un échantillon de data/wiki_fr/articles.txt ou data/corpus_wiki_fr/train.txt (fichiers énormes : stream/limite, ne charge pas tout en RAM).
2. Exclure strictement les 61 phrases réelles d'évaluation via _jeu_reel_exclu() (correspondance normalisée), dédupliquer, filtrer phrases 25–180 caractères, ≥5 mots, caractères raisonnables, et longueur totale Q+R <= 288 octets (ou 320 si nécessaire, documente). Cible = RSN neutre du N1 classique (N1Surface.encoder_texte + rendre_compact), refus et caractères interdits écartés.
3. Produire dans work/n1-naturel-10x/ : train.jsonl (~40 000–50 000 paires si possible, sinon maximum atteignable en ≤5 min), val.jsonl (1 000), test.jsonl (1 000), et un NOUVEAU test hors-source/hors-gabarits test_externe.jsonl (~500 phrases issues d'une source tenue à l'écart, p.ex. data/corpus_fr_val.txt et/ou un document unique non utilisé en train), avec métadonnées source/document dans chaque ligne. Évite toute fuite : un document/source entièrement tenu à l'écart pour test_externe, et les 61 phrases réellement exclues partout.
4. Ajouter aussi une fonction/commande de normalisation des rôles/forme/cible (ex. mapping accents/qualité→qualite, complément→complement, etc. documenté) qui peut produire work/n1-naturel-10x/train_norm.jsonl + val_norm/test_norm/test_externe_norm.jsonl, en gardant les fichiers bruts. Mesure et rapporte le taux de rôles normalisés (nombre de faits affectés). Ne modifie pas les cibles du test 61 réel.
5. Écrire work/n1-naturel-10x/corpus.json (stats par source et par split, compteurs, maxlen, exclusions, temps de génération) et un test pur Python tools/tests/test_n1_neural_naturel.py qui vérifie le format RSN1, l'exclusion des 61, la longueur, la présence de sources multiples, et que test_externe ne recoupe pas train (ids/textes normalisés). Le test doit tourner en <30 s (utilise de petits quotas ou des fonctions unitaires ; le test ne doit pas relire 40k lignes si évitable).
6. Ne lance pas d'entraînement GPU. Vérifie `python3 tools/tests/test_n1_neural_naturel.py`.

Livrable final (réponse concise) : chemins et tailles des jeux, stats clés (n train/val/test/externe, sources, refus, maxlen, rôles normalisés), résultat du test, et diff résumé des fichiers créés. Signale tout blocage.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. Construire le moteur et modèle optimisé qui rend cette structure observable, décomposable, répartissable et rejouable permet d'atteindre de nouveaux sommets. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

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

⏵ Je commence par inspecter le corpus existant, l'outil N1 et les sources disponibles.

- **bash** `{"command": "ls -la work/n1-neural/ 2>/dev/null; echo \"---\"; ls -la work/n1-neural/corpus_naturel_grand 2>/dev/null | head -30; echo \"---\"; ls -la data/ | head -60; echo \"---\"; ls -la data/corpus_litt_propre data/presse data/onu data/jw data/udhr 2>/dev/null | head -80", "description": "List c … [28 caractères tronqués]`

  ```
total 192
drwxr-xr-x. 1 stephane stephane  1410 16 déc 14:39 .
drwxr-xr-x. 1 stephane stephane  7574 15 déc 18:12 ..
-rw-r--r--. 1 stephane stephane     0 15 déc 19:49 branche0.done
-rw-r--r--. 1 stephane stephane     0 15 déc 19:32 branche1.done
-rwxr-xr-x. 1 stephane stephane  2937 15 déc 20:06 chaine-extra.sh
-rwxr-xr-x. 1 stephane stephane  1294 15 déc 21:52 chaine-final-eval.sh
-rwxr-xr-x. 1 stephane stephane  4128 15 déc 19:21 chaine-long.sh
-rwxr-xr-x. 1 stephane stephane  2601 16 déc 13:31 chaine-nat-final.sh
-rwxr-xr-x. 1 stephane stephane  1382 16 déc 11:36 chaine-nat-grand0.sh
-rwxr-xr-x. 1 stephane stephane  1444 16 déc 11:22 chaine-nat-grand1.sh
-rwxr-xr-x. 1 stephane stephane  2614 16 déc 10:18 chaine-naturel.sh
-rwxr-xr-x. 1 stephane stephane  7599 15 déc 18:23 chaine-nuit.sh
-rwxr-xr-x. 1 stephane stephane  2510 15 déc 19:38 chaine-qa.sh
-rwxr-xr-x. 1 stephane stephane  2296 16 déc 12:32 chaine-reel.sh
-rwxr-xr-x. 1 stephane stephane  2734 15 déc 22:39 chaine-riche.sh
-rwxr-xr-x. 1 stephane stephane  1080 15 déc 21:59 chaine-seed2.sh
drwxr-xr-x. 1 stephane stephane  3110 16 déc 14:16 ckpt
drwxr-xr-x. 1 stephane stephane   218 15 déc 18:12 corpus
drwxr-xr-x. 1 stepha
… [10196 caractères tronqués]
  ```

- **bash** `{"command": "wc -l tools/n1_neural_rsn.py; grep -n \"^class \\|^def \\|^    def \" tools/n1_neural_rsn.py | head -120", "description": "Inspect N1 neural RSN module API"}`

  ```
904 tools/n1_neural_rsn.py
119:def rendre_compact(corps_list: list[dict]) -> str:
133:def lire_compact(texte: str) -> list[dict]:
158:def empreinte_preds(preds: list[dict]) -> str:
162:def _split_vocab(seed: int = 7, frac: float = 0.2):
164:    def part(lst):
173:def _candidat(template: str, rng: random.Random, voc: dict, lexical: bool = False) -> str:
176:    def pick(nom):
212:def _analyser(n1: N1Surface, texte: str, template: str):
229:def construire_corpus(sortie: str | pathlib.Path, seed: int = 7, quotas: dict | None = None):
284:def _candidat_riche(template: str, rng: random.Random, voc: dict) -> str:
310:def construire_corpus_riche(sortie: str | pathlib.Path, seed: int = 7):
364:def _phrases_litteraires(chemin: str | pathlib.Path, rng: random.Random):
384:def _jeu_reel_exclu() -> set[str]:
397:def construire_corpus_naturel(sortie: str | pathlib.Path, seed: int = 7,
476:def construire_corpus_reel(sortie: str | pathlib.Path, seed: int = 7):
530:def _exemple(pair: dict, maxlen: int = 224, terminateur: bool = True):
538:def sft(train: str, init: str, sortie: str, pas: int = 4000, lot: int = 4,
580:def _charger(chemin: str, device: str = "cuda"):
589:def generer_greedy(m, prompt:
… [916 caractères tronqués]
  ```

- **bash** `{"command": "ls -la tools/tests/ | head -40; echo \"---\"; git status --short | head -30", "description": "List tests and git status"}`

  ```
total 296
drwxr-xr-x. 1 stephane stephane  1634 16 déc 10:18 .
drwxr-xr-x. 1 stephane stephane 23406 16 déc 12:22 ..
drwxr-xr-x. 1 stephane stephane    90 15 nov 04:00 cic
drwxr-xr-x. 1 stephane stephane    76 29 oct 15:50 code
drwxr-xr-x. 1 stephane stephane   230 30 oct 12:57 documents
drwxr-xr-x. 1 stephane stephane  4664 16 déc 16:21 interactions
drwxr-xr-x. 1 stephane stephane  1090 27 nov 15:37 linguistique
drwxr-xr-x. 1 stephane stephane    26 29 oct 15:58 maths
drwxr-xr-x. 1 stephane stephane  2344 27 nov 15:42 __pycache__
-rw-------. 1 stephane stephane  7758  3 nov 11:21 qualifier_politique_drvm.py
-rw-------. 1 stephane stephane  6567  2 nov 21:15 qualifier_porte_bouge_drvm.py
-rw-------. 1 stephane stephane  5290  2 nov 18:45 qualifier_porte_drvm.py
-rw-r--r--. 1 stephane stephane  5997  4 nov 08:44 qualifier_porte_fenetre_drvm.py
-rw-------. 1 stephane stephane  5982  3 nov 11:21 qualifier_porte_minute_drvm.py
-rw-------. 1 stephane stephane  7580  2 nov 20:11 qualifier_porte_mobile_drvm.py
-rw-------. 1 stephane stephane  6445  2 nov 21:22 qualifier_porte_sto_drvm.py
-rw-------. 1 stephane stephane  6007  2 nov 21:29 qualifier_porte_sto_graines.py
drwxr-xr-x. 1 stepha
… [2156 caractères tronqués]
  ```

### 🤖 Assistant

⏵ J'examine le module RSN, le corpus naturel existant et les formats de sources.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py", "offset": 1, "limit": 160}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py", "offset": 360, "limit": 170}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_neural_rsn.py — N1 neural : le natif q28 apprend surface → RSN (format compact).
3: 
4: LE BUT. Le modèle natif à trois niveaux utilise le bloc de langue classique en N1. Ici on
5: prépare le **remplacement neural** : un corpus synthétique de phrases simples, leur RSN
6: neutre (prédications `role/forme/cible`), et un SFT de `drave-n0` (q28 142 M / 34 M) sur
7: `Q: phrase\\nR: RSN1|role=forme>cible;...` avec terminateur `\\n`.
8: 
9: CE QUI EST MESURÉ. Le corpus (par gabarit), l'apprentissage (perte), et sur des jeux tenus à
10: l'écart — aléatoire, lexical (mots jamais vus), gabarit tenu (sans `est_lieu`) — le taux de
11: sorties parsables, l'exactitude structurelle et le F1 des faits (role, forme, cible), avec la
12: référence classique et le contrôle q28 de base (sans SFT).
13: 
14: USAGE.
15:   python3 tools/n1_neural_rsn.py corpus --sortie work/n1-neural/corpus
16:   python3 tools/n1_neural_rsn.py sft --init work/nuit-26-11/q28.pt --train ... --sortie ...
17:   python3 tools/n1_neural_rsn.py eval --modele ... --data ... --json ...
1
… [8946 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py</path>
<type>file</type>
<content>
360: 
361: 
362: # --------------------------------------------------------------------------- naturel
363: 
364: def _phrases_litteraires(chemin: str | pathlib.Path, rng: random.Random):
365:     """Phrases du corpus littéraire propre : paragraphes recollés, phrases ponctuées."""
366:     texte = pathlib.Path(chemin).read_text(encoding="utf-8", errors="ignore")
367:     paras = re.split(r"\n\s*\n", texte)
368:     rng.shuffle(paras)
369:     for para in paras:
370:         p = " ".join(para.split())
371:         for s in re.split(r"(?<=[.!?…])\s+", p):
372:             s = s.strip().strip('"').strip("'")
373:             if len(s) < 30 or len(s) > 140 or len(s.split()) < 5:
374:                 continue
375:             if sum(ch.isalpha() for ch in s) / max(1, len(s)) < 0.65:
376:                 continue
377:             if sum(ch.isdigit() for ch in s) > 3:
378:                 continue
379:             if any(ch in s for ch in "\t{}[]<>|_`"):
380:                 continue
381:             yield s
382: 
383: 
384: def _jeu_reel_exclu() -> set[str]:
385:     """Les 61 
… [7859 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n1-neural/corpus_naturel_grand/corpus.json; echo \"---\"; head -c 1500 work/n1-neural/corpus_naturel_grand/train.jsonl; echo; echo \"---\"; for f in data/presse/presse_2026.json data/onu/onu_2026.json data/jw/jw_2026.json; do echo \"== $f\"; head -c 1200 \"$f\"; echo; done", "d … [64 caractères tronqués]`

  ```
{
 "schema": "drave.n1-neural.corpus-naturel",
 "version": 1,
 "date": "2026-12-16",
 "seed": 7,
 "quotas": {
  "train": 16000,
  "val": 500,
  "test": 500,
  "test_udhr": 7
 },
 "stats": {
  "train": {
   "n": 16000,
   "essais": 30356,
   "refus": 522,
   "trop_long": 13766,
   "interdits": 0,
   "exclus_reel": 0,
   "source": "data/corpus_litt_propre/train.txt"
  },
  "val": {
   "n": 500,
   "essais": 953,
   "refus": 19,
   "trop_long": 433,
   "interdits": 0,
   "exclus_reel": 0,
   "source": "data/corpus_litt_propre/val.txt"
  },
  "test": {
   "n": 500,
   "essais": 1042,
   "refus": 24,
   "trop_long": 513,
   "interdits": 0,
   "exclus_reel": 0,
   "source": "data/corpus_litt_propre/test.txt"
  },
  "test_udhr": {
   "n": 7,
   "essais": 49,
   "refus": 0,
   "trop_long": 42,
   "interdits": 0,
   "exclus_reel": 0,
   "source": "data/udhr/_fra.txt"
  }
 },
 "format": "Q: phrase\nR: RSN1|role=forme>cible;...\n",
 "exclusion": "les 61 phrases réelles (gold-analyseur + 5 EN) sont exclues du train",
 "maxlen": 256
}
---
{"id": "nat-train-04705", "texte": "«Monsieur Cyrus, je suis superstitieux.", "compact": "RSN1|agent=je>superstitieux", "corps": [{"type": "predication", "rol
… [4975 caractères tronqués]
  ```

- **bash** `{"command": "head -c 600 data/corpus_litt_propre/train.txt; echo; echo \"---sample lines---\"; sed -n '1,8p' data/corpus_litt_propre/train.txt | cut -c1-300; echo \"---udhr fra---\"; head -c 800 data/udhr/_fra.txt; echo; echo \"---corpus_fr_val---\"; sed -n '1,5p' data/corpus_fr_val.txt | cut -c1-30 … [184 caractères tronqués]`

  ```
Au lecteur

  Cette version électronique reproduit dans son intégralité
  la version originale.

  La ponctuation n'a pas été modifiée hormis quelques corrections
  mineures.

  L'orthographe a été conservée. Seuls quelques mots ont été modifiés.
  La liste des modifications se trouve à la fin du texte.




  AVENTURES D'ALICE

  AU

  PAYS DES MERVEILLES.




  AVENTURES D'ALICE

  _AU PAYS DES MERVEILLES_.


  PAR

  LEWIS CARROLL.


  TRADUIT DE L'ANGLAIS PAR HENRI BUÉ.


  _OUVRAGE ILLUSTRÉ DE 42 VIGNETTES PAR
  JOHN TENNIEL._


  Londres:

  MACMILLAN AND CO.

  1869.


  [
---sample lines---
Au lecteur

  Cette version électronique reproduit dans son intégralité
  la version originale.

  La ponctuation n'a pas été modifiée hormis quelques corrections
  mineures.

---udhr fra---
Tous les êtres humains naissent libres et égaux en dignité et en droits. Ils sont doués de raison et de conscience et doivent agir les uns envers les autres dans un esprit de fraternité.
Chacun peut se prévaloir de tous les droits et de toutes les libertés proclamés dans la présente Déclaration, sans distinction aucune, notamment de race, de couleur, de sexe, de langue, de religion, d’opinion politiqu
… [2504 caractères tronqués]
  ```

### 🤖 Assistant

⏵ J'inspecte la structure des JSON et l'encodeur N1Surface.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in [\"data/presse/presse_2026.json\",\"data/onu/onu_2026.json\",\"data/jw/jw_2026.json\"]:\n    d=json.load(open(f))\n    print(\"==\",f, \"keys:\", list(d.keys()))\n    for k,v in d.items():\n        if isinstance(v,list):\n            print(\" \",k … [381 caractères tronqués]`

  ```
== data/presse/presse_2026.json keys: ['source', 'references', 'documents', 'langues', 'unites']
  source = Commission européenne, presse, 2026
  references len 15 first keys <class 'str'>
  documents len 15 first keys ['ref', 'date', 'n', 'titre_en']
   sample: {"ref": "IP/26/1633", "date": "2026-07-16", "n": 13, "titre_en": "Commission welcomes political agreement on the Programme for agile and rapid defence innovation"}
  langues len 3 first keys <class 'str'>
  unites len 253 first keys ['id', 'ref', 'date', 'type', 'textes']
   sample: {"id": "IP_26_1633_p1", "ref": "IP/26/1633", "date": "2026-07-16", "type": "paragraphe", "textes": {"eng": "The European Commission welcomes the political agreement reached today between the European Parliament and the Council on the Programme for agile and rapid defence innovation (AGILE), to bring disruptive defence technology from the lab to the field at record speed.", "fra": "La Commission européenne salue l'accord politique auquel sont parvenus aujourd'hui le Parlement européen et le Conseil sur le programme pour l'innovation agile et rapide dans le domaine de la défense (AGILE), qui vis
== data/onu/onu_2026.json keys: ['source', 'referenc
… [2005 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"class N1Surface\\|def encoder_texte\\|def normaliser\\|class RefusSurface\\|def _phrase\" tools/modele_natif_3niveaux.py | head -40; echo \"---\"; grep -n \"normaliser\" tools/modele_natif_3niveaux.py | head -20", "description": "Locate N1Surface and normaliser definitions"}`

  ```
51:def normaliser(texte: str) -> str:
63:class RefusSurface(ValueError):
67:class N1Surface:
74:    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
---
51:def normaliser(texte: str) -> str:
87:                     "role": normaliser(meta.get("role") or e.type),
88:                     "forme": normaliser(e.valeur),
89:                     "cible": normaliser(att.get("cible", ""))}
127:            out.append({"type": "predication", "role": normaliser(ch[0]),
128:                        "forme": normaliser(ch[1]), "cible": normaliser(ch[2])})
147:        q = normaliser(texte)
399:            val = normaliser(val)
405:                if normaliser(b.get("forme", "")) == val or normaliser(b.get("cible", "")) == val:
413:        mots = normaliser(forme).split()
429:            forme = normaliser(b.get("forme", ""))
  ```

- **bash** `{"command": "head -c 1200 data/wiki_fr/articles.txt; echo; echo \"---propre---\"; ls -la data/wiki_fr/propre | head; echo \"---litt---\"; head -c 800 data/corpus_fr_litterature.txt; echo; echo \"---test n1---\"; sed -n '1,90p' tools/tests/test_n1_neural_rsn.py", "description": "Inspect wiki, literat … [24 caractères tronqués]`

  ```
Antoine Meillet

Antoine Meillet, né le  à Moulins (Allier) et mort le  à Châteaumeillant (Cher), est un philologue français, le principal linguiste français des premières décennies du . Biographie Enfance et formation Paul Jules Antoine Meillet est d'origine bourbonnaiseSa famille paternelle est une famille de notables de Saint-Désiré, commune de l'Allier limitrophe du Cher ; la famille de sa mère, Louise Poirier, qu'il perd à l'âge de 11 ans, est de Moulins., fils d'un notaire de Châteaumeillant (Cher). Il naît à Moulins le Son acte de naissance précise qu'il est « né le 11 novembre courant [1866] à quatre heures et demie du matin, au domicile de Monsieur Poirier ayeul maternel situé en cette ville rue de Bourgogne ». Acte de naissance.Encyclopædia Britannica.Nécrologie par Alfred Merlin dans les Comptes rendus des séances de l'Académie des Inscriptions et Belles-Lettres, , 1952, .. Il passe son enfance à Châteaumeillant, puis fait ses études secondaires au lycée de Moulins. Étudiant à partir de 1885 à la faculté des lettres de Paris où il suit notamment les cours de Louis Havet, il assiste également à ceux de Michel Bréal au Collège de Fran
---propre---
total 603712
drwxr-xr-x. 
… [6375 caractères tronqués]
  ```

### 🤖 Assistant

⏵ J'examine normaliser(), N1Surface et la performances d'encodage sur les sources.

- **bash** `{"command": "sed -n '40,165p' tools/modele_natif_3niveaux.py", "description": "Read normaliser and N1Surface encoder code"}`

  ```
from tools.rsn import canonicaliser  # noqa: E402
from tools.rsn_interface import (  # noqa: E402
    RSNBase, RSNFlou, RSNFormel, RSNNatif, RSNProvenance, conformite,
)

GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
HEADER = "RSN-PREDICATIONS v1"
ROLES_CONNUES = ("agent", "patient", "lieu", "predicat", "destinataire", "temps",
                 "possession", "theme", "but", "moyen", "groupe nominal")


def normaliser(texte: str) -> str:
    s = unicodedata.normalize("NFC", str(texte)).strip().lower()
    s = re.sub(r"[.,!?;:]+$", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def empreinte(obj) -> str:
    c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(c.encode("utf-8")).hexdigest()


class RefusSurface(ValueError):
    pass


class N1Surface:
    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""

    def __init__(self) -> None:
        self._analyseur = bl.Heuristique()

    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
        if not isinstance(texte, str) or 
… [4292 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,sys,time,re\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser\nfrom tools.n1_neural_rsn import rendre_compact, _jeu_reel_exclu\nn1=N1Surface()\nex=_jeu_reel_exclu()\nprint(\"exclus:\",len(ex))\n# test encod … [997 caractères tronqués]`

  ```
exclus: 64
OK 0.0063 424 RSN1|agent=l'accord politique auquel>salue;agent=la commission européenne salue>parvenus;patient=la commission européenn
OK 0.0024 289 RSN1|complément=en dignité et en droits>naissent;groupe nominal=les êtres>tous;patient=les êtres humains naissent>tous;p
OK 0.0011 97 RSN1|agent=le chat>dort;lieu=sur le toit>dort;predicat=dort>chat
OK 0.0031 417 RSN1|destinataire=à châteaumeillant>cher;destinataire=à moulins>allier;groupe nominal=un philologue>français;patient=le>
OK 0.0017 351 RSN1|agent=les états parties>parties;destinataire=à la présente convention reconnaissent les droits>parties;destinataire
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f,langs in [(\"data/presse/presse_2026.json\",[\"fra\"]),(\"data/onu/onu_2026.json\",[\"fra\"]),(\"data/jw/jw_2026.json\",[\"fra\",\"fre\",\"vie\"])]:\n    d=json.load(open(f))\n    print(\"==\",f,\"unites\",len(d[\"unites\"]),\"langues\",d.get(\"langu … [488 caractères tronqués]`

  ```
== data/presse/presse_2026.json unites 253 langues ['eng', 'fra', 'deu']
 keys textes: ['eng', 'fra', 'deu']
  fra : La Commission européenne salue l'accord politique auquel sont parvenus aujourd'hui le Parlement européen et le Conseil sur le programme pour l'innovation agile et rapide dans le domaine de la défense (AGILE), qui vise à faire passer les technologies de rupture en matière de défense du laboratoire au
  lang fra units 253 chars 62982
== data/onu/onu_2026.json unites 61 langues ['eng', 'fra', 'spa', 'rus', 'zho', 'ara']
 keys textes: ['eng', 'fra', 'spa', 'rus', 'zho', 'ara']
  fra : Décide, sans que cela ne crée de précédent pour les futurs débats généraux et réunions de haut niveau convoquées par elle en prévision de semaines de haut niveau futures, et tout en insistant sur le fait que les représentants de l’État de Palestine devraient pouvoir participer en personne aux réunio
  lang fra units 61 chars 75959
== data/jw/jw_2026.json unites 139 langues ['arz', 'ben', 'eng', 'hau', 'hin', 'ind', 'jpn', 'mar', 'swh', 'tel', 'urd', 'vie']
 keys textes: ['eng', 'hin', 'ben', 'ind', 'urd', 'jpn', 'mar', 'tel', 'vie', 'swh', 'hau', 'arz']
  vie : “Nhưng tôi lại muốn nài xin a
… [72 caractères tronqués]
  ```

- **bash** `{"command": "head -c 1000 data/corpus_wiki_fr/val.txt 2>/dev/null | head -20; echo \"---\"; wc -l data/corpus_litt_propre/*.txt data/corpus_fr_litterature.txt data/corpus_fr_val.txt data/udhr/_fra.txt data/wiki_fr/articles.txt 2>/dev/null; echo \"---\"; grep -c \"^$\" data/corpus_litt_propre/train.t … [119 caractères tronqués]`

  ```
LAfghanistan (en pachto et en dari : , ), en forme longue de facto lémirat islamique d'Afghanistan (en , ; en dari : , ), est un pays d'Asie du Sud Selon l'ONU l'Afghanistan est un pays d'Asie du Sud. ou d'Asie centrale sans accès à la mer entouré par l'Ouzbékistan au nord, la Chine et le Tadjikistan au nord-est, le Pakistan à l'est-sud-est, l’Iran à l'ouest et le Turkménistan au nord-ouest. Carrefour de l'Asie, ce pays constituait, dans l'Antiquité, un point de passage important sur la route de la soie et pour les conquérants qui souhaitaient prendre le contrôle de l'Inde tels que Cyrus le Grand, Alexandre le Grand, Gengis Khan et Babur. Cette région était aussi le noyau de vastes empires comme l'Empire bactrien, l'Empire kouchan ou encore l'Empire ghaznévide. L'expansion de l'islam y a commencé dès la fin du . C'est à la suite de l'effondrement du royaume perse afcharide que l'Afghanistan devient une entité souveraine, en 1747, sous le commandement du général Ah---
    17370 data/corpus_litt_propre/test.txt
   315528 data/corpus_litt_propre/train.txt
    17374 data/corpus_litt_propre/val.txt
   350641 data/corpus_fr_litterature.txt
     1546 data/corpus_fr_val.txt
       29 data/
… [712 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Je vérifie les sources françaises réelles (jw, val, litt) et la structure documentaire du corpus.

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open(\"data/jw/jw_2026.json\"))\nprint(\"jw langs:\", d[\"langues\"])\nfor l in d[\"langues\"]:\n    n=sum(1 for u in d[\"unites\"] if l in u[\"textes\"] and u[\"textes\"][l].strip())\n    print(l,n)\nprint(\"has fra?\", any(\"fra\" in u[\"text … [733 caractères tronqués]`

  ```
jw langs: ['arz', 'ben', 'eng', 'hau', 'hin', 'ind', 'jpn', 'mar', 'swh', 'tel', 'urd', 'vie']
arz 139
ben 139
eng 139
hau 139
hin 139
ind 139
jpn 139
mar 139
swh 139
tel 139
urd 139
vie 139
has fra? False
--- jw html ---
81_E0_B0_AF_E0_B1_87_E0_B0_B8_E0_B1_81_E0_B0_A8_E0_B1_81_E0_B0_A8_E0_B0_AE_E0_B1_8D_E0_B0_AE_E0_B0_82_E0_B0_A1_E0_B0_BF_.html
82_E3_81_AA_E3_81_9F_E3_82_82_E3_82_B5_E3_82_BF_E3_83_B3_E3_81_AB_E5_BF_85_E3_81_9A_E5_8B_9D_E3_81_A6_E3_81_BE_E3_81_99_.html
86_E0_A4_AA_E0_A4_95_E0_A5_80_E0_A4_9C_E0_A5_80_E0_A4_A4_E0_A4_AA_E0_A4_95_E0_A5_8D_E0_A4_95_E0_A5_80_E0_A4_B9_E0_A5_88_.html
87_E0_A4_B6_E0_A5_82_E0_A4_B5_E0_A4_B0_E0_A4_AD_E0_A4_B0_E0_A4_B5_E0_A4_B8_E0_A4_BE_E0_A4_A0_E0_A5_87_E0_A4_B5_E0_A4_BE_.html
87_E0_A6_86_E0_A6_AA_E0_A6_A8_E0_A6_BF_E0_A6_87_E0_A6_9C_E0_A6_AF_E0_A6_BC_E0_A7_80_E0_A6_B9_E0_A6_AC_E0_A7_87_E0_A6_A8_.html
87_E0_A6_AA_E0_A7_8D_E0_A6_B0_E0_A6_A5_E0_A6_AE_E0_A7_87_E0_A6_AB_E0_A7_81_E0_A6_B2_E0_A6_AB_E0_A7_8B_E0_A6_9F_E0_A7_87_.html
8D_E0_A4_AF_E0_A4_BE_E0_A4_95_E0_A4_A1_E0_A5_87_E0_A4_B2_E0_A4_95_E0_A5_8D_E0_A4_B7_E0_A4_A6_E0_A4_BF_E0_A4_B2_E0_A4_82_.html
95_E0_A5_8D_E0_A4_AF_E0_A4_BE_E0_A4_86_E0_A4_AA_E0_A4_9C_E0_A4_BE_E0_A4_A8_E0_A4_A4_E0_A5_87_E0_
… [3709 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"corpus_litt_propre\" tools/*.py tools/**/*.py 2>/dev/null | head -30; echo \"---\"; grep -rn \"corpus_fr_val\" tools/*.py tools/**/*.py 2>/dev/null | head -20", "description": "Find corpus construction scripts and document metadata"}`

  ```
tools/eval_n2_propre.py:125:    litt_propre = charger_bytes(RACINE / "data/corpus_litt_propre/val.txt")
tools/n1_neural_rsn.py:410:        "train": RACINE / "data/corpus_litt_propre/train.txt",
tools/n1_neural_rsn.py:411:        "val": RACINE / "data/corpus_litt_propre/val.txt",
tools/n1_neural_rsn.py:412:        "test": RACINE / "data/corpus_litt_propre/test.txt",
---
tools/distiller_budget.py:149:    ap.add_argument("--val", default="data/corpus_fr_val.txt")
tools/distiller_natif.py:51:    ap.add_argument("--val", default="data/corpus_fr_val.txt")
tools/distiller_section.py:111:    ap.add_argument("--val", default="data/corpus_fr_val.txt")
tools/eval_n2_budget.py:8:1. **Le protocole historique est contaminé.** `data/corpus_fr_val.txt` est la queue de
tools/eval_n2_budget.py:52:    return torch.tensor(list((RACINE / "data/corpus_fr_val.txt").read_bytes()), dtype=torch.long)
tools/eval_n2.py:67:    val = charger("data/corpus_fr_val.txt")
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,json\nsys.path.insert(0,'.')\nfrom tools.n1_neural_rsn import _jeu_reel_exclu\nex=_jeu_reel_exclu()\nprint(\"total ex\",len(ex))\ng=json.load(open(\"tools/structures/donnees/gold-analyseur.json\"))\nprint(\"gold-analyseur phrases\",len(g[\"phrases\"]))\nv2=j … [304 caractères tronqués]`

  ```
total ex 64
gold-analyseur phrases 61
v2 textes 46 ['f07', 'f08', 'f09', 'f35', 'f36']
sample: ['le roi louis parle', 'la vieille porte est ouverte', 'le grand lit est dur']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,json\ndef sents(texte):\n    p=\" \".join(texte.split())\n    return [s.strip() for s in re.split(r\"(?<=[.!?…])\\s+\",p) if s.strip()]\ntot=0\nfor name,f in [(\"presse\",\"data/presse/presse_2026.json\"),(\"onu\",\"data/onu/onu_2026.json\"),(\"udhr\",\"data/ … [494 caractères tronqués]`

  ```
presse sents 395 ok 216
onu sents 115 ok 30
udhr sents 60 ok 42
external ok total 288
  ```

### 🤖 Assistant

⏵ J'explore le wiki, les recoupements littéraires et les documents disponibles pour l'externe.

- **bash** `{"command": "ls -la data/wiki_fr/; echo \"--- articles head lines lengths ---\"; python3 - <<'PY'\nimport itertools\nfor f in [\"data/wiki_fr/articles.txt\",\"data/wiki_fr/propre/train.txt\",\"data/wiki_fr/propre/val.txt\",\"data/wiki_fr/propre/test.txt\"]:\n    print(\"==\",f)\n    try:\n        wi … [274 caractères tronqués]`

  ```
total 231928
drwxr-xr-x. 1 stephane stephane        36  1 nov 11:54 .
drwxr-xr-x. 1 stephane stephane      2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane 237491315  1 nov 11:41 articles.txt
drwxr-xr-x. 1 stephane stephane       160  1 nov 18:42 propre
--- articles head lines lengths ---
== data/wiki_fr/articles.txt
 line 0 len 16 start: 'Antoine Meillet\n'
 line 1 len 1 start: '\n'
 line 2 len 2001 start: 'Antoine Meillet, né le  à Moulins (Allier) et mort le  à Châteaumeillant (Cher), est un philologue français, le principal linguiste français des premières décen'
== data/wiki_fr/propre/train.txt
 line 0 len 16 start: 'Antoine Meillet\n'
 line 1 len 1 start: '\n'
 line 2 len 2001 start: 'Antoine Meillet, né le  à Moulins (Allier) et mort le  à Châteaumeillant (Cher), est un philologue français, le principal linguiste français des premières décen'
== data/wiki_fr/propre/val.txt
 line 0 len 1147 start: "minisation et de l'humanité. Le terme anthropologie vient de deux mots grecs, , qui signifie , et , qui signifie science, parole, discours. L'anthropologie cons"
 line 1 len 1 start: '\n'
 line 2 len 7 start: 'Arendt\n'
== data/wiki_fr/propre/test.txt
 line 0 len 990 start: ' d
… [238 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,hashlib\ndef paras(f):\n    t=open(f,encoding='utf-8',errors='ignore').read()\n    return [\" \".join(p.split()) for p in re.split(r'\\n\\s*\\n',t) if p.strip()]\na=set(paras(\"data/corpus_litt_propre/train.txt\"))\nb=paras(\"data/corpus_fr_litterature.txt\") … [601 caractères tronqués]`

  ```
litt train paras 53708 litterature paras 67958 overlap exact 61990
data/corpus_litt_propre/train.txt rough ok sents 79121
data/corpus_litt_propre/val.txt rough ok sents 4284
data/corpus_litt_propre/test.txt rough ok sents 4266
data/corpus_fr_litterature.txt rough ok sents 87729
  ```

- **bash** `{"command": "grep -rn \"articles.txt\\|wiki_fr\" tools/*.py 2>/dev/null | head -30; echo \"---\"; ls tools | grep -i \"wiki\\|litt\\|corpus\" | head -40", "description": "Find wiki/litt corpus scripts"}`

  ```
tools/banc_palier1_critere.py:235:        corpus = RACINE / "data/corpus_wiki_fr_palier1/train.txt"
tools/canal_structure.py:9:    python3 tools/canal_structure.py --entree data/wiki_fr/propre/train.txt --sortie data/wiki_fr/propre/train.canal
tools/compare_genres.py:55:    "fr": "data/corpus_wiki_fr_texte/train.txt",
tools/dedup_blocs.py:6:`data/corpus_wiki_fr_texte/train.txt` demanderait ≈ 600 Go de RAM pour 125 Go installés.
tools/dedup_blocs.py:60:  python3 tools/dedup_blocs.py --entree data/corpus_wiki_fr_texte/train.txt \\
tools/dedup_lignes.py:5:retire rien sur `data/corpus_wiki_fr_texte/train.txt` (112 blocs sur 112 gardés, 0 %) : la
tools/dedup_lignes.py:54:  python3 tools/dedup_lignes.py --entree data/corpus_wiki_fr_texte/train.txt \\
tools/verifie_contamination.py:20:  python3 tools/verifie_contamination.py --train data/corpus_wiki_fr/train.txt \
tools/verifie_contamination.py:21:      --val data/corpus_wiki_fr/val.txt --test data/corpus_wiki_fr/test.txt \
---
aligneur_litteraire.py
analyse_litteraire.py
c8_corpus.sh
catalogue_corpus.py
collecter_wikisource.py
collecter_wikisource_v2.py
corpus_commun.py
corpus_diabla.py
corpus_eurlex.py
corpus_gele.py
corpus_jrc.py
corpu
… [510 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nfor f in [\"data/presse/presse_2026.json\",\"data/onu/onu_2026.json\"]:\n    d=json.load(open(f))\n    print(\"==\",f)\n    u=d[\"unites\"]\n    print(\"keys unit:\",list(u[0].keys()))\n    # structure of types/ref\n    from collections import Counter\n … [447 caractères tronqués]`

  ```
== data/presse/presse_2026.json
keys unit: ['id', 'ref', 'date', 'type', 'textes']
Counter({'paragraphe': 238, 'titre': 15})
refs: [('IP/26/1983', 24), ('IP/26/2039', 23), ('IP/26/1990', 22), ('IP/26/2137', 22), ('IP/26/1829', 19)]
units with fra 253 tabs 0 newlines 0
== data/onu/onu_2026.json
keys unit: ['id', 'ref', 'num', 'textes']
refs: [('A/RES/80/5', 44), ('A/RES/80/2', 6), ('A/RES/80/4', 5), ('A/RES/80/1', 3), ('A/RES/80/10', 3)]
units with fra 61 tabs 15 newlines 1
  ```

### 🤖 Assistant

⏵ Je sonde le format wiki et mesure les taux d'acceptation RSN par source.

- **bash** `{"command": "python3 - <<'PY'\nwith open(\"data/wiki_fr/articles.txt\",encoding='utf-8',errors='ignore') as f:\n    lines=[next(f) for _ in range(30)]\nfor i,l in enumerate(lines):\n    print(i,len(l),repr(l[:100]))\nPY\necho \"--- propre val first 12 lines ---\"\npython3 - <<'PY'\nwith open(\"data/ … [223 caractères tronqués]`

  ```
0 16 'Antoine Meillet\n'
1 1 '\n'
2 2001 'Antoine Meillet, né le  à Moulins (Allier) et mort le  à Châteaumeillant (Cher), est un philologue f'
3 1 '\n'
4 17 'Algèbre linéaire\n'
5 1 '\n'
6 2001 "L’algèbre linéaire est la branche des mathématiques qui s'intéresse aux espaces vectoriels et aux tr"
7 1 '\n'
8 17 'Algèbre générale\n'
9 1 '\n'
10 2001 "L'algèbre générale, ou algèbre abstraite, est la branche des mathématiques qui porte principalement "
11 1 '\n'
12 14 'Algorithmique\n'
13 1 '\n'
14 2001 "vignette|Organigramme de programmation représentant l'algorithme d'Euclide. Lalgorithmique est l'étu"
15 1 '\n'
16 23 'Politique en Argentine\n'
17 1 '\n'
18 2001 "thumb|Congrès de la Nation argentine. L'Argentine est une république présidentielle multipartite, où"
19 1 '\n'
20 30 'Armée républicaine irlandaise\n'
21 1 '\n'
22 2001 "thumb|Durant la guerre d'indépendance de l'Irlande, en 1920 ou 1921 L'Armée républicaine irlandaise "
23 1 '\n'
24 9 'Autriche\n'
25 1 '\n'
26 2000 "LAutriche ( ), en forme longue la république d'Autriche ( ), est un État fédéral d'Europe centrale, "
27 1 '\n'
28 28 "Arc de triomphe de l'Étoile\n"
29 1 '\n'
--- propre val first 12 lines ---
0 1147 "minisati
… [621 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,re,random,json\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser\nfrom tools.n1_neural_rsn import rendre_compact, _jeu_reel_exclu\nn1=N1Surface()\nex=_jeu_reel_exclu()\n\ndef sents_from_text(t):\n    p= … [3264 caractères tronqués]`

  ```
sample cands 400
litt: ok<=288 204/400 refus 4 trop 192 inter 0 dt 0.88s rate 2.21ms/sent
lens p50 277 p90 531 max 694
presse cands 161
presse: ok<=288 49/161 refus 0 trop 112 inter 0 dt 0.41s
onu: ok<=288 5/23 refus 0 trop 18 inter 0
udhr: ok<=288 10/42 refus 0 trop 32 inter 0
  ```

### 🤖 Assistant

⏵ J'analyse la distribution des rôles et le potentiel de test_externe.

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,random,json,collections,time\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser\nfrom tools.n1_neural_rsn import rendre_compact, _jeu_reel_exclu\nn1=N1Surface(); ex=_jeu_reel_exclu()\ndef sents(t):\n    p= … [1260 caractères tronqués]`

  ```
kept 277 facts 957
roles 22
'agent' 183 19.12
'predicat' 136 14.21
'patient' 132 13.79
'theme' 82 8.57
'destinataire' 57 5.96
'complément' 56 5.85
'groupe nominal' 49 5.12
'qualite' 48 5.02
'lieu' 33 3.45
'qualité' 31 3.24
'possession' 31 3.24
'temps' 25 2.61
'contenu' 23 2.4
'but' 21 2.19
'moyen' 13 1.36
'cause' 13 1.36
'complement' 8 0.84
'hypothese' 4 0.42
'maniere' 4 0.42
'instrument' 3 0.31
'attribut' 3 0.31
'concession' 2 0.21
samples ['RSN1|patient=votre histoire>contez', 'RSN1|contenu=que je ne sais pas tout>est-ce;qualité=que je ne>est-ce', 'RSN1|complément=en riant doucement>dit;patient=le père rouault>dit;predicat=en riant doucement>rouault']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,re,json,random\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser\nfrom tools.n1_neural_rsn import rendre_compact, _jeu_reel_exclu\nn1=N1Surface(); ex=_jeu_reel_exclu()\ndef sents(t):\n    p=\" \".join(t.spli … [1111 caractères tronqués]`

  ```
corpus_fr_val raw cands 993
corpus_fr_val ok 554 refus 18 trop 421 of 993
samples: ['Tour 36 — allons-y pour un sprint cerveau complet.', "Vasy en mode autonome jusqu'à demain matin (9h hae 10 octobre)", "Tour 43 — ajuste tes sprints en timeboxing plus qu'en tranche de backlog.", "C'est à dire que tu dois continuer pour occupper le temps imparti au lieu de t'arrêter là où ta planification de sprint arrive au terme.", "C'est du gaspillage de temps précieux que d'arrêter trop vite."]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/eval_n2_budget.py; echo \"---\"; grep -n \"corpus_fr_litterature\" -r tools/*.py | head -10", "description": "Read contamination note about corpus_fr_val"}`

  ```
#!/usr/bin/env python3
"""eval_n2_budget.py — N2.d : PPL des points de contrôle, validation décontaminée.

La campagne N2.d (`tools/distiller_budget.py`) a mesuré le budget, les données et le
curriculum. Deux choses ont été trouvées en l'évaluant, et ce script les rend
reproductibles :

1. **Le protocole historique est contaminé.** `data/corpus_fr_val.txt` est la queue de
   `data/corpus_fr.txt`, `corpus_fr_train.txt` sa tête : les positions sont disjointes,
   mais le corpus empile des documents qui se recopient. Un tiers des fenêtres du
   protocole (8 lots × 16 × 128, compteur 0) apparaissent **verbatim** dans
   l'entraînement — la PPL y est plus basse de 0,3 à 0,4.
2. **La grille de la campagne décale la PPL.** L'entraînement évalue sur des fenêtres de
   seq+1 (borne len−seq−2) ; le protocole historique échantillonne sur des fenêtres de
   seq (borne len−seq−1). L'écart vaut +0,0014 à 128 et +0,0102 à 129 : ce script
   rétablit la grille d'origine pour que les colonnes soient comparables à 2,7078
   (N2.19) et 2,6998 (N2.33).

Colonnes rendues, pour chaque point de contrôle :
  ppl_protocole    : 8 × 16 × 128 depuis le compteur 0 — le protocole publié ;
  ppl_129          : 
… [2161 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Je teste l'extraction wiki et le volume de test_externe hors-source.

- **bash** `{"command": "python3 - <<'PY'\nimport re,sys,json,random,time\nsys.path.insert(0,'.')\nfrom tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser\nfrom tools.n1_neural_rsn import rendre_compact, _jeu_reel_exclu\nn1=N1Surface(); ex=_jeu_reel_exclu()\ndef sents(t):\n    p=\" \".join(t … [2458 caractères tronqués]`

  ```
parsed propre/val articles 3000 in 0.13 s
titles sample ["minisation et de l'humanité. Le terme anthropologie vient de deux mots grecs, , qui signifie , et , qui signifie science, parole, discours. L'anthropologie constitue jusqu'au  une branche du savoir philosophique plaçant l'homme au centre de ses préoccupations mais, avec la naissance des « sciences sociales et humaines », le terme change de sens pour désigner essentiellement la nouvelle science. La démarche anthropologique .. Terminologie Anthropologie et ethnographie Les premiers anthropologues s’appuient sur des documents de seconde main comme les récits de voyages d'explorateurs ou de missionnaires ou encore les rapports des administrations coloniales. Cette division du travail entre celui qui collecte les informations et celui qui les interprète reste la norme dans les pays d’Europe jusqu'en 1914De L’Estoile (2007), .. La figure de l’« anthropologue en chambre » (armchair anthroplogist) dont James George Frazer peut faire figure d’archétype est alors dominanteDeliège (2006), .. Les voyages d’exploration à visée scientifique formalisent progressivement la tâche que remplissaient spontanément mais de manière aléatoire les e
… [8447 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\n# inspect corpus_fr_val candidate sentences after filter to judge quality\nimport re\ndef sents(t):\n    p=\" \".join(t.split())\n    return [s.strip() for s in re.split(r\"(?<=[.!?…])\\s+\",p) if s.strip()]\ndef ok_s(s):\n    if len(s)<25 or len(s)>180 or len(s.split( … [540 caractères tronqués]`

  ```
raw 993
- Tour 36 — allons-y pour un sprint cerveau complet.
- Vasy en mode autonome jusqu'à demain matin (9h hae 10 octobre)
- Tour 43 — ajuste tes sprints en timeboxing plus qu'en tranche de backlog.
- C'est à dire que tu dois continuer pour occupper le temps imparti au lieu de t'arrêter là où ta planification de sprint arrive au terme.
- C'est du gaspillage de temps précieux que d'arrêter trop vite.
- Je préfère interrompre un sprint car j'ai de nouvelles idées que de consatater que tout a été arreté car on est arrivé au bout du plan.
- Tour 104 — ferme tes activités et prépare le terrain pour une session suivante.
- ⏵ Point complet sur l'état du projet Drave
- \### Les trois chantiers du mandat en cours
- Tour 2 — ça fait plusieurs jours qu'on est sur des travaux lourds avec peu de résultats constructifs.
- Il faut revenir à l'essence …
- ⏵ Cycle 1 bouclé et commité : la cible se déplace, et c'est la mesure qui la déplace
- \## Le chiffre qui manquait, et qui déplace la cible
- J'ai fait tourner le banc du moteur (binaire du dépôt, blk.0.ffngate.weight, 16 fils) :
- Et le constat qui commande la suite : à 1,9 M paramètres, le modèle dense tient dans le cache et le chemin par li
… [2276 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

### 🤖 Assistant

⏵ Je vérifie les recoupements documentaires entre corpus littéraires avant de figer les splits.

- **bash** `{"command": "python3 - <<'PY'\nimport re,hashlib\ndef paras(f):\n    t=open(f,encoding='utf-8',errors='ignore').read()\n    return [hashlib.sha1(\" \".join(p.split()).encode()).hexdigest() for p in re.split(r'\\n\\s*\\n',t) if p.strip()]\nfiles={\n \"ltrain\":\"data/corpus_litt_propre/train.txt\",\n … [464 caractères tronqués]`

  ```
ltrain 53708
lval 3004
ltest 3016
litt 59471
ltrain x lval 143
ltrain x ltest 141
ltrain x litt 53550
lval x ltest 61
lval x litt 2900
ltest x litt 2908
  ```

- **bash** `{"command": "python3 - <<'PY'\n# verify articles.txt pattern globally (title, blank, content, blank)\nimport itertools\nbad=0; nonblank=0; n=0; titles=[]; contents_len=0\nwith open(\"data/wiki_fr/articles.txt\",encoding='utf-8',errors='ignore') as f:\n    prev=None\n    for i,l in enumerate(f):\n    … [555 caractères tronqués]`

  ```
lines 200000 bad 0 articles 50000 avg content len 1907.36182
titles sample ['Antoine Meillet', 'Algèbre linéaire', 'Algèbre générale', 'Algorithmique', 'Politique en Argentine']
  ```

- **bash** `{"command": "python3 - <<'PY'\n# inspect overlap titles of propre/val with articles to decide; and parse propre properly\nimport re\nwith open(\"data/wiki_fr/propre/val.txt\",encoding='utf-8',errors='ignore') as f:\n    lines=[next(f) for _ in range(30)]\nfor i,l in enumerate(lines):\n    print(i,le … [88 caractères tronqués]`

  ```
0 1146 "minisation et de l'humanité. Le terme anthropologie vient de deux mots grecs, , "
1 0 ''
2 6 'Arendt'
3 0 ''
4 959 "Le mot Arendt est un nom de famille germanique, une variante d'.  Employé seul, "
5 0 ''
6 6 'Anvers'
7 0 ''
8 2000 'Anvers (prononcé Voir #Prononciation, en néerlandais :  ) est une ville belge da'
9 0 ''
10 12 'Aston Martin'
11 0 ''
12 1999 'thumb|Deux Aston Martin au ravitaillement, lors des 24 Heures du Mans 1935. est '
13 0 ''
14 5 'Azote'
15 0 ''
16 2198 "L'azote est l'élément chimique de numéro atomique 7, de symbole N (du latin ). C"
17 0 ''
18 19 'Active Server Pages'
19 0 ''
20 2000 '(ASP) est un ensemble de logiciels développés par Microsoft et utilisés dans la '
21 0 ''
22 12 'Agnosticisme'
23 0 ''
24 1999 "vignette|Un symbole de l'agnosticisme. vignette|Deux balances de la croyance rep"
25 0 ''
26 24 'Code Morse international'
27 0 ''
28 2000 'right|thumb|upright=1.5|Code morse international. Le code Morse internationalRec'
29 0 ''
  ```

### 🤖 Assistant

⏵ Je mesure le coût du scan wiki et les paragraphes uniques réutilisables.

- **bash** `{"command": "python3 - <<'PY'\nimport time,hashlib\nt0=time.time()\nn=0; held=0; train=0; ext=0; sel_train=[]; sel_ext=[]\nH=lambda s: int.from_bytes(hashlib.sha256(s.encode()).digest()[:8],'big')\nwith open(\"data/wiki_fr/articles.txt\",encoding='utf-8',errors='ignore') as f:\n    while True:\n     … [815 caractères tronqués]`

  ```
scan 120000 articles in 1.00s held=6070 ext=291 train_sel=2384 kept_train=2384 kept_ext=291
ext titles sample ['Burkina Faso', 'Indre (département)', 'Lexicologie', 'Philosophie', '1915']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport re,hashlib\ndef paras(f):\n    t=open(f,encoding='utf-8',errors='ignore').read()\n    return [hashlib.sha1(\" \".join(p.split()).encode()).hexdigest() for p in re.split(r'\\n\\s*\\n',t) if p.strip()]\nlt=set(paras(\"data/corpus_litt_propre/train.txt\"))\nlv=set( … [475 caractères tronqués]`

  ```
litt unique vs all litt splits: 400
litt not in val/test: 53724
litt not in val/test nor train: 400
train paras in val/test: 226
40
 08:53:09  up 7 days  9:42,  2 users,  load average: 6,19, 5,65, 3,88
  ```

### 🤖 Assistant

⏵ Je regarde la convention des tests existants avant d'écrire le module.

- **bash** `{"command": "tail -40 tools/tests/test_n1_neural_rsn.py; echo \"---date---\"; date -Iseconds; date +%F", "description": "Inspect test entry point convention and date"}`

  ```
root = pathlib.Path(d)
        for nom in ("train", "val", "test", "test_udhr"):
            lignes = [json.loads(l) for l in (root / f"{nom}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            assert lignes, nom
            for r in lignes:
                assert lire_compact(r["compact"]) == r["corps"], r["id"]
                assert r["longueur"] <= 256, r["longueur"]
                assert r["texte"].strip().lower() not in exclus
        assert meta["stats"]["train"]["n"] == 3
    print("OK naturel : exclusion 61 phrases, 4 jeux, format et longueur")


def test_reel():
    import tempfile
    from tools.n1_neural_rsn import construire_corpus_reel, _jeu_reel_exclu
    exclus = _jeu_reel_exclu()
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus_reel(d)
        assert meta["n"] >= 100, meta["n"]
        lignes = [json.loads(l) for l in (pathlib.Path(d) / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        assert len(lignes) == meta["n"]
        for r in lignes:
            assert lire_compact(r["compact"]) == r["corps"], r["id"]
            assert r["longueur"] <= 256
            assert r["texte"].strip()
… [360 caractères tronqués]
  ```

### 🤖 Assistant

⏵ J'écris le module d'extraction, normalisation et contrôle du corpus 10×.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_neural_naturel.py — corpus naturel français 10× pour le N1 neural q28.\n\nBut : construire, à partir de plusieurs sources françaises naturelles, un corpus\n`Q: phr … [38975 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Je nettoie le compteur de normalisation et je lance un mini-corpus de contrôle.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "old_string": "        \"splits\": {},\n        \"global\": {},\n        \"mapping_roles\": {},\n    }\n    tot = collections.Counter()\n    mapping_roles: dict[str, dict] = collections.defaultdict(lambda: {\ … [408 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "old_string": "                for b in r.get(\"corps\", []):\n                    rb = normaliser_role(b[\"role\"])\n                    m = mapping_roles[rb]\n                    m[\"brut\"] = b[\"role\"]\n … [2198 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "old_string": "    stats[\"mapping_roles\"] = {\n        k: {\"n\": v[\"n\"], \"exemple_brut\": v[\"brut\"]} for k, v in sorted(mapping_roles.items())\n    }\n    stats[\"roles_bruts_distincts\"] = len({v[\"b … [584 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,tempfile,json,pathlib\nsys.path.insert(0,'.')\nfrom tools.n1_neural_naturel import construire_corpus, normaliser_corpus, SPLITS\nt0=time.time()\nquotas={\"train\":120,\"val\":30,\"test\":30,\"test_externe\":40}\nplafonds={\n \"litt_train_paragraphes\":6 … [2521 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 17, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", line 665, in construire_corpus
    wiki_train_arts, wiki_ext_arts = collecter_articles_wiki(
                                     ~~~~~~~~~~~~~~~~~~~~~~~^
        RACINE / "data/wiki_fr/articles.txt",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        lignes_max=P.get("wiki_lignes_max"),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        cap_articles=P.get("wiki_cap_articles"))
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", line 241, in collecter_articles_wiki
    elif doc_wiki_train(titre):
         ~~~~~~~~~~~~~~^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", line 206, in doc_wiki_train
    return (h % WIKI_MOD_TRAIN < WIKI_TRAIN_SEUIL) and (h % WIKI_MOD_TENU != 0)
                ^^^^^^^^^^^^^^
NameError: name 'WIKI_MOD_TRAIN' is not defined. Did you mean: 'WIKI_MOD_TENU'?
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Je corrige la constante wiki manquante puis relance le mini-corpus.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "old_string": "WIKI_MOD_TENU = 20          # 5 % des documents sont tenus à l'écart du train\nWIKI_MOD_EXTERNE = 200      # 0,5 % (sous-ensemble du précédent) sert au test externe\nWIKI_TRAIN_MOD = 100        … [473 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,time,tempfile,json,pathlib\nsys.path.insert(0,'.')\nfrom tools.n1_neural_naturel import construire_corpus, normaliser_corpus, SPLITS\nt0=time.time()\nquotas={\"train\":120,\"val\":30,\"test\":30,\"test_externe\":40}\nplafonds={\n \"litt_train_paragraphes\":6 … [2501 caractères tronqués]`

  ```
time 2.55
n {'train': 120, 'val': 30, 'test': 30, 'test_externe': 40}
sources train ['data/corpus_fr_litterature.txt', 'data/corpus_litt_propre/train.txt', 'data/wiki_fr/articles.txt']
sources externe ['data/corpus_fr_val.txt', 'data/onu/onu_2026.json', 'data/presse/presse_2026.json', 'data/udhr/_fra.txt', 'data/wiki_fr/articles.txt']
max 288 288
norm global {'lignes': 220, 'faits': 779, 'faits_role_normalise': 75, 'faits_forme_normalise': 19, 'faits_cible_normalise': 0, 'faits_affectes': 93, 'taux_faits_role_normalise': 0.096277, 'taux_faits_affectes': 0.119384}
mapping {'complément': {'complement': 26}, 'groupe nominal': {'groupe_nominal': 33}, 'qualité': {'qualite': 16}}
bilan ext {'wiki_train': {'articles_selectionnes': 689, 'articles_lus': 16}, 'externe_presse': {'cap': 8, 'unites_lues': 37}, 'externe_onu': {'cap': 3, 'unites_lues': 42}, 'externe_udhr': {'cap': 3, 'unites_lues': 8}, 'externe_corpus_fr_val': {'cap': 5, 'unites_lues': 34}, 'wiki_externe': {'articles_selectionnes': 39, 'articles_lus': 7}}
holdout ext docs 7
OK mini
  ```

### 🤖 Assistant

⏵ Je lance la génération complète 10× en arrière-plan et j'écris le test pendant ce temps.

- **bash** `{"command": "python3 tools/n1_neural_naturel.py corpus --sortie work/n1-naturel-10x --budget 290", "description": "Generate full natural 10x corpus", "run_in_background": true}`

  ```
started background job bash-1164
  ```

### 🤖 Assistant

⏵ J'écris le test unitaire et d'intégrité du corpus naturel.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_neural_naturel.py — corpus naturel 10× : format RSN1, exclusions, longueur,\nsources multiples, holdout externe et non-fuite (sans torch, <30 s).\n … [13383 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Je vérifie l'état de la génération en arrière-plan.

- **job_output** `{"job_id": "bash-1164", "wait": false}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ J'attends la fin de la génération du corpus complet.

- **job_output** `{"job_id": "bash-1164", "wait": true, "timeout_ms": 240000}`

  ```
{
 "sortie": "work/n1-naturel-10x",
 "n": {
  "train": 45000,
  "val": 1000,
  "test": 1000,
  "test_externe": 500
 },
 "maxlen": 288,
 "temps_generation_s": 228.96,
 "budget_atteint": false,
 "faits_normalises": {
  "faits": 164948,
  "faits_role_normalise": 20387,
  "faits_affectes": 24426,
  "taux_faits_role_normalise": 0.123597
 }
}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Je lance le test complet et j'inspecte les statistiques produites.

- **bash** `{"command": "time python3 tools/tests/test_n1_neural_naturel.py", "description": "Run natural corpus test suite"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", line 260, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", line 253, in main
    test_filtres_et_normalisation()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", line 64, in test_filtres_et_normalisation
    assert lire_compact(compact) == nc
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

real	0m0,140s
user	0m0,121s
sys	0m0,019s
[exit code: 1]
  ```

- **bash** `{"command": "ls -lh work/n1-naturel-10x/; echo \"---\"; python3 - <<'PY'\nimport json\nm=json.load(open(\"work/n1-naturel-10x/corpus.json\"))\nprint(\"schema\",m[\"schema\"],\"date\",m[\"date\"],\"seed\",m[\"seed\"],\"maxlen\",m[\"maxlen\"],\"temps\",m[\"temps_generation_s\"],\"budget_atteint\",m[\" … [1672 caractères tronqués]`

  ```
total 71M
-rw-r--r--. 1 stephane stephane  16K 17 déc 09:04 corpus.json
-rw-r--r--. 1 stephane stephane 1,8M 17 déc 09:04 empreintes.json
-rw-r--r--. 1 stephane stephane 402K 17 déc 09:04 test_externe.jsonl
-rw-r--r--. 1 stephane stephane 399K 17 déc 09:04 test_externe_norm.jsonl
-rw-r--r--. 1 stephane stephane 727K 17 déc 09:04 test.jsonl
-rw-r--r--. 1 stephane stephane 726K 17 déc 09:04 test_norm.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:04 train.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:04 train_norm.jsonl
-rw-r--r--. 1 stephane stephane 731K 17 déc 09:04 val.jsonl
-rw-r--r--. 1 stephane stephane 729K 17 déc 09:04 val_norm.jsonl
---
schema drave.n1-neural.corpus-naturel-10x date 2026-12-17 seed 7 maxlen 288 temps 228.96 budget_atteint False
quotas {'train': 45000, 'val': 1000, 'test': 1000, 'test_externe': 500}
== train n 45000 essais 160487 refus 1495 trop_long 42455 interdits 4 exclus_reel 0 doublons 753 rejetes_texte 70780 longueur 50 288 moy 179.08 roles 24
    data/corpus_litt_propre/train.txt n 41736 essais 139763 refus 1384 trop_long 35280 exclus 0 doublons 328 rejet 61035
    data/corpus_fr_litterature.txt n 246 essais 2267 refus 20 trop_long 702 ex
… [4865 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Je corrige le cas de casse du test unitaire puis je relance la suite.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py", "old_string": "    corps = [\n        {\"type\": \"predication\", \"role\": \"qualité\", \"forme\": \"L’été\", \"cible\": \"chaud\"},\n        {\"type\": \"predication\", \"role\": \"groupe nominal … [1010 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_naturel.py has been updated successfully.
  ```

- **bash** `{"command": "time python3 tools/tests/test_n1_neural_naturel.py", "description": "Rerun natural corpus test suite"}`

  ```
OK filtres/normalisation/holdout wiki
OK mini-corpus : format, exclusions, longueur, sources, holdout, non-fuite, normalisation
OK corpus complet : n={'train': 45000, 'val': 1000, 'test': 1000, 'test_externe': 500}, maxlen=288, sources train=['data/corpus_fr_litterature.txt', 'data/corpus_litt_propre/train.txt', 'data/wiki_fr/articles.txt'], ext=['data/corpus_fr_val.txt', 'data/onu/onu_2026.json', 'data/presse/presse_2026.json', 'data/udhr/_fra.txt', 'data/wiki_fr/articles.txt']
N1 neural naturel : 3/3 tests (sans torch) en 2.8s
[stderr]

real	0m2,981s
user	0m2,821s
sys	0m0,159s
  ```

### 🤖 Assistant

⏵ Je contrôle la non-fuite documentaire, la qualité de test_externe et l'état git.

- **bash** `{"command": "python3 - <<'PY'\nimport json,collections,pathlib\nfrom tools.modele_natif_3niveaux import normaliser\nd=pathlib.Path(\"work/n1-naturel-10x\")\n# doc-level checks\next_docs=collections.defaultdict(set)\next_sources=collections.Counter()\next_samples=collections.defaultdict(list)\nfor l  … [981 caractères tronqués]`

  ```
external counts {'data/wiki_fr/articles.txt': 378, 'data/presse/presse_2026.json': 47, 'data/corpus_fr_val.txt': 60, 'data/udhr/_fra.txt': 10, 'data/onu/onu_2026.json': 5}
src data/wiki_fr/articles.txt docs ext 135 inter train docs 0
src data/presse/presse_2026.json docs ext 14 inter train docs 0
src data/corpus_fr_val.txt docs ext 57 inter train docs 0
src data/udhr/_fra.txt docs ext 7 inter train docs 0
src data/onu/onu_2026.json docs ext 1 inter train docs 0
== data/wiki_fr/articles.txt
  - Université de Florence | Le pape établit aussi que la première faculté de théologie soit instaurée à Florence. | RSN1|qualite=que la première faculté de théologie soit instaurée à flo
  - Claude Tillier | Il finit par être renvoyé. | RSN1|agent=il>finit;predicat=être renvoyé>finit
== data/presse/presse_2026.json
  - IP/26/2039 | 30e anniversaire des AMSC: publication interactive | RSN1|predicat=publication interactive>amsc;theme=des amsc>anniversaire
  - IP/26/1990 | Fiche d'information: Défense européenne - Protéger ce qui compte | RSN1|patient=ce>protéger;predicat=défense européenne - protéger>fiche;
== data/corpus_fr_val.txt
  - corpus_fr_val#l0413 | Après correction (le nombre de jetons e
… [1004 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; echo \"---\"; git diff --stat -- tools/n1_neural_rsn.py tools/modele_natif_3niveaux.py docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md; echo \"---sizes---\"; du -sh work/n1-naturel-10x; wc -l work/n1-naturel-10x/*.jsonl", "description": "Check git status … [23 caractères tronqués]`

  ```
M AGENTS.md
M  docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/057be24c-7c8b-4bc4-9e70-217c9cc3e46f/digest.md
 M journal/sessions/057be24c-7c8b-4bc4-9e70-217c9cc3e46f/rapport.md
 M journal/sessions/117e3ac4-aada-4e6f-b352-977bfcd1b463/rapport.md
 M journal/sessions/156d7dd6-3c5a-4342-9437-d37d338a0883/digest.md
 M journal/sessions/46f533fc-1d37-4deb-94a3-cbc6b94f1a03/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/977989e2-c2f7-4e05-b77e-11e6678e8d35/digest.md
 M journal/sessions/977989e2-c2f7-4e05-b77e-11e6678e8d35/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/a0a1d8a4-6c6b-4554-a5c8-379d4ebe8931/digest.md
 M journal/sessions/a0a1d8a4-6c6b-4554-a5c8-379d4ebe8931/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M journal/sessions/ece498cf-8e90-4e30-945c-a81260470467/digest.md
 M journal/sessions/ece498cf-8e90-4e30-945c-a81260470467/rapport.md
A  reports/rapport-i12-comptes.md
A  tools/interfaces/comptes.py
M  tools/interfaces/console.p
… [1389 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m py_compile tools/n1_neural_naturel.py tools/tests/test_n1_neural_naturel.py && echo \"py_compile OK\"; echo \"---\"; python3 - <<'PY'\nimport json\nm=json.load(open(\"work/n1-naturel-10x/corpus.json\"))\nprint(\"refus total\", sum(m[\"stats\"][s][\"refus\"] for s in m[\"stats … [747 caractères tronqués]`

  ```
py_compile OK
---
refus total 1598
trop_long total 45107
interdits total 4
exclus_reel total 0
rejetes_texte total 75271
doublons total 769
essais total 170249
maxlen observed overall 288
norm {'lignes': 47500, 'faits': 164948, 'faits_role_normalise': 20387, 'faits_forme_normalise': 4633, 'faits_cible_normalise': 32, 'faits_affectes': 24426, 'lignes_affectees': 19046, 'taux_faits_role_normalise': 0.123597, 'taux_faits_affectes': 0.148083}
  ```

### 🤖 Assistant

⏵ J'inspecte les 60 phrases retenues de corpus_fr_val pour juger leur qualité.

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nrows=[json.loads(l) for l in open(\"work/n1-naturel-10x/test_externe.jsonl\",encoding='utf-8')]\nfr=[r for r in rows if r[\"source\"]==\"data/corpus_fr_val.txt\"]\nprint(len(fr))\nfor r in fr:\n    t=r[\"texte\"]\n    print((\"PUNCT\" if re.search(r'[.! … [108 caractères tronqués]`

  ```
60
SANS  | Après correction (le nombre de jetons est compté, plus supposé) :
SANS  | Ce n'est pas un compromis : les deux vont dans le même
SANS  | Je continue sur cette liste — il
SANS  | Ce qui reste à faire, écrit précisément :
PUNCT | Six sur dix agissent, trois inertes pour une raison identifiée, un seul candidat ouvert.
PUNCT | C'est la distribution sur plusieurs instances concertées demandée, avec sa porte tenue.
SANS  | 13: partagent pas leur remplissage ;
SANS  | connaît pas hc : il lit le compte et refuse poliment un pré-mix non
SANS  | Deux paires d'entraînement sur les deux GPU, à lecture égale — pour voir si l'avantage du routage tient à l'échelle :
SANS  | Fichiers du dépôt cités ou définis
PUNCT | Deux énigmes du sprint 12 sont fermées, et l'une était un vrai défaut du moteur.
SANS  | Un affichage mal étiqueté est un affichage qui ment — et il a
SANS  | (modes 3 et 4) non — le décodeur du pair lisait donc le premier octet du premier
PUNCT | Signale tout entraînement de type « professeur » (teacher), distillation, ou calibration de modes.
SANS  | Attention : le moteur affiche AUSSI une perplexité cumulée par fenêtre, avant
PUNCT | Et la seconde raison est plus profond
… [3058 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Je teste un filtre plus strict pour corpus_fr_val (phrases ponctuées seulement).

- **bash** `{"command": "python3 - <<'PY'\nimport re,sys\nsys.path.insert(0,'.')\nfrom tools.n1_neural_naturel import decouper_phrases, texte_acceptable\ndef strict(s):\n    if not texte_acceptable(s): return False\n    if any(ch in s for ch in \"\\\\#`⏵*\"): return False\n    if re.match(r\"^(Tour|Cycle|T\\d+) … [769 caractères tronqués]`

  ```
strict cands 461
 - C'est à dire que tu dois continuer pour occupper le temps imparti au lieu de t'arrêter là où ta planification de sprint arrive au terme.
 - C'est du gaspillage de temps précieux que d'arrêter trop vite.
 - Je préfère interrompre un sprint car j'ai de nouvelles idées que de consatater que tout a été arreté car on est arrivé au bout du plan.
 - Il faut revenir à l'essence …
 - Et le constat qui commande la suite : à 1,9 M paramètres, le modèle dense tient dans le cache et le chemin par listes n'a structurellement rien à gagn
 - L'avantage de Drave — ne lire que ce qui parle — n'existe que sur un modèle plus gros que la mémoire, avec une activité par jeton minuscule.
 - C'est exactement la leçon du disque de Kimi-K3, et ça recentre tout : un modèle « à son meilleur dans Drave » se mesure en octets lus par jeton, pas e
 - Une partie est bénéfique, une autre est probablement contre-productive, et la raison invoquée — le QPI — n'est pas le goulot sur cette machine.
 - Le dépôt a déjà mesuré les trois régimes qui comptent, et ils ne répondent pas de la même façon.
 - Les deux dernières lignes sont la clé : la passe lourde du projet est liée au disque, pas à l'interconn
… [2755 caractères tronqués]
  ```

### 🤖 Assistant

⏵ J'améliore le filtre corpus_fr_val (phrases ponctuées équilibrées) et relance la génération.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py", "old_string": "    if any(ch in s for ch in \"\\\\#`⏵*\"):\n        return False\n    if s.rstrip().endswith(\"…\"):\n        return False\n    if re.match(r\"^(Tour|Cycle|T\\d+)\\b\", s):\n        return Fal … [496 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_naturel.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/n1_neural_naturel.py corpus --sortie work/n1-naturel-10x --budget 290", "description": "Regenerate full corpus with cleaner external filter", "run_in_background": true}`

  ```
started background job bash-1205
  ```

### 🤖 Assistant

⏵ J'attends la régénération complète avec le filtre externe renforcé.

- **job_output** `{"job_id": "bash-1205", "wait": true, "timeout_ms": 240000}`

  ```
{
 "sortie": "work/n1-naturel-10x",
 "n": {
  "train": 45000,
  "val": 1000,
  "test": 1000,
  "test_externe": 500
 },
 "maxlen": 288,
 "temps_generation_s": 231.9,
 "budget_atteint": false,
 "faits_normalises": {
  "faits": 164948,
  "faits_role_normalise": 20398,
  "faits_affectes": 24437,
  "taux_faits_role_normalise": 0.123663
 }
}
[status: completed, exit code: 0]
  ```

### 🤖 Assistant

⏵ Je relance le test final et vérifie les stats et la qualité de test_externe.

- **bash** `{"command": "time python3 tools/tests/test_n1_neural_naturel.py", "description": "Run final natural corpus test suite"}`

  ```
OK filtres/normalisation/holdout wiki
OK mini-corpus : format, exclusions, longueur, sources, holdout, non-fuite, normalisation
OK corpus complet : n={'train': 45000, 'val': 1000, 'test': 1000, 'test_externe': 500}, maxlen=288, sources train=['data/corpus_fr_litterature.txt', 'data/corpus_litt_propre/train.txt', 'data/wiki_fr/articles.txt'], ext=['data/corpus_fr_val.txt', 'data/onu/onu_2026.json', 'data/presse/presse_2026.json', 'data/udhr/_fra.txt', 'data/wiki_fr/articles.txt']
N1 neural naturel : 3/3 tests (sans torch) en 3.0s
[stderr]

real	0m3,148s
user	0m2,912s
sys	0m0,232s
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,collections,re,pathlib\nd=pathlib.Path(\"work/n1-naturel-10x\")\nm=json.load(open(d/\"corpus.json\"))\nprint(\"n\",{s:m[\"stats\"][s][\"n\"] for s in m[\"stats\"]},\"temps\",m[\"temps_generation_s\"],\"maxlen\",m[\"maxlen\"],\"budget_atteint\",m[\"budget_at … [869 caractères tronqués]`

  ```
n {'train': 45000, 'val': 1000, 'test': 1000, 'test_externe': 500} temps 231.9 maxlen 288 budget_atteint False
train refus 1495 trop_long 42455 interdits 4 exclus 0 longueur_max 288 moy 179.08
    data/corpus_litt_propre/train.txt 41736 essais 139763
    data/corpus_fr_litterature.txt 246 essais 2267
    data/wiki_fr/articles.txt 3018 essais 18457
val refus 38 trop_long 857 interdits 0 exclus 0 longueur_max 288 moy 178.07
    data/corpus_litt_propre/val.txt 1000 essais 3376
test refus 47 trop_long 778 interdits 0 exclus 0 longueur_max 288 moy 175.12
    data/corpus_litt_propre/test.txt 1000 essais 3197
test_externe refus 23 trop_long 1051 interdits 0 exclus 0 longueur_max 288 moy 203.56
    data/presse/presse_2026.json 47 essais 395
    data/onu/onu_2026.json 5 essais 115
    data/udhr/_fra.txt 10 essais 60
    data/corpus_fr_val.txt 60 essais 757
    data/wiki_fr/articles.txt 378 essais 2266
norm global {'lignes': 47500, 'faits': 164948, 'faits_role_normalise': 20398, 'faits_forme_normalise': 4633, 'faits_cible_normalise': 32, 'faits_affectes': 24437, 'lignes_affectees': 19052, 'taux_faits_role_normalise': 0.123663, 'taux_faits_affectes': 0.14815}
mapping {'complément': {'compleme
… [923 caractères tronqués]
  ```

- **bash** `{"command": "ls -lh work/n1-naturel-10x/; echo \"---\"; git status --short -- tools/n1_neural_naturel.py tools/tests/test_n1_neural_naturel.py work/n1-naturel-10x tools/n1_neural_rsn.py tools/structures/donnees/gold-analyseur.json tools/tests/linguistique/gold_restitution_v2.json", "description": "L … [61 caractères tronqués]`

  ```
total 102M
-rw-r--r--. 1 stephane stephane  16K 17 déc 09:09 corpus.json
-rw-r--r--. 1 stephane stephane 1,8M 17 déc 09:09 empreintes.json
-rw-r--r--. 1 stephane stephane 402K 17 déc 09:09 test_externe.jsonl
-rw-r--r--. 1 stephane stephane 399K 17 déc 09:09 test_externe_norm.jsonl
-rw-r--r--. 1 stephane stephane 727K 17 déc 09:09 test.jsonl
-rw-r--r--. 1 stephane stephane 726K 17 déc 09:09 test_norm.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 train.jsonl
-rw-r--r--. 1 stephane stephane  31M 17 déc 09:06 train_mix10.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 train_norm.jsonl
-rw-r--r--. 1 stephane stephane 731K 17 déc 09:09 val.jsonl
-rw-r--r--. 1 stephane stephane 729K 17 déc 09:09 val_norm.jsonl
---
?? tools/n1_neural_naturel.py
?? tools/tests/test_n1_neural_naturel.py
  ```

### 🤖 Assistant

⏵ Je récupère les tailles finales et le diff résumé avant de rapporter au parent.

- **bash** `{"command": "wc -l tools/n1_neural_naturel.py tools/tests/test_n1_neural_naturel.py; echo \"---\"; ls -lh work/n1-naturel-10x/{train,val,test,test_externe,train_norm,val_norm,test_norm,test_externe_norm}.jsonl work/n1-naturel-10x/{corpus,empreintes}.json; echo \"---\"; git status --short -- tools/n1 … [274 caractères tronqués]`

  ```
887 tools/n1_neural_naturel.py
  260 tools/tests/test_n1_neural_naturel.py
 1147 total
---
-rw-r--r--. 1 stephane stephane  16K 17 déc 09:09 work/n1-naturel-10x/corpus.json
-rw-r--r--. 1 stephane stephane 1,8M 17 déc 09:09 work/n1-naturel-10x/empreintes.json
-rw-r--r--. 1 stephane stephane 402K 17 déc 09:09 work/n1-naturel-10x/test_externe.jsonl
-rw-r--r--. 1 stephane stephane 399K 17 déc 09:09 work/n1-naturel-10x/test_externe_norm.jsonl
-rw-r--r--. 1 stephane stephane 727K 17 déc 09:09 work/n1-naturel-10x/test.jsonl
-rw-r--r--. 1 stephane stephane 726K 17 déc 09:09 work/n1-naturel-10x/test_norm.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 work/n1-naturel-10x/train.jsonl
-rw-r--r--. 1 stephane stephane  33M 17 déc 09:09 work/n1-naturel-10x/train_norm.jsonl
-rw-r--r--. 1 stephane stephane 731K 17 déc 09:09 work/n1-naturel-10x/val.jsonl
-rw-r--r--. 1 stephane stephane 729K 17 déc 09:09 work/n1-naturel-10x/val_norm.jsonl
---
 M AGENTS.md
?? tools/n1_neural_naturel.py
?? tools/tests/test_n1_neural_naturel.py
  ```

### 🤖 Assistant

⏵ J'envoie le résultat complet au parent avant de conclure.

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "MISSION CORPUS NATUREL 10x TERMINÉE (sans commit, sans entraînement GPU, aucun processus tué).\n\nFICHIERS CRÉÉS\n- tools/n1_neural_naturel.py (887 lignes) : extraction multi-sources, exclusion _jeu_reel_exclu(), RSN neutre N1Surface+r … [3263 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Livrable terminé et rapporté au parent.

**Livrable — corpus naturel français 10× pour N1 neural**

**Fichiers créés**
- `tools/n1_neural_naturel.py` (887 l.) : extraction multi-sources, exclusion `_jeu_reel_exclu()`, cible RSN neutre (`N1Surface.encoder_texte` + `rendre_compact`), splits + holdout wiki par hachage de document, normalisation rôles/forme/cible, CLI `corpus` / `normaliser`.
- `tools/tests/test_n1_neural_naturel.py` (260 l.) : test pur Python sans torch.
- `work/n1-naturel-10x/` (~71 Mo pour mes fichiers) :
  - `train.jsonl` 33 Mo / **45 000** ; `val.jsonl` 731 K / **1 000** ; `test.jsonl` 727 K / **1 000** ; `test_externe.jsonl` 402 K / **500**
  - `train_norm.jsonl`, `val_norm.jsonl`, `test_norm.jsonl`, `test_externe_norm.jsonl` (mêmes volumes)
  - `corpus.json` (stats par split/source, compteurs, exclusions, maxlen, temps, normalisation, holdout) et `empreintes.json` (manifeste de hachés ids/textes pour le test de non-fuite).
  - Observation : `train_mix10.jsonl` (31 Mo) est apparu dans ce dossier pendant la mission ; il n'est pas produit par ce sous-agent et n'a pas été modifié.

**Stats clés**
- Train : 41 736 `litt_propre/train` + 246 `corpus_fr_litterature` + 3 018 `wiki_fr/articles`.
- Val / test : `litt_propre/{val,test}` ; test_externe : presse 47, ONU 5, UDHR 10, `corpus_fr_val` 60, wiki tenu à l'écart 378 (135 documents, critère `hash(titre)%200==0`, disjoint du train `hash%20!=0`/`hash%100<8`).
- Exclusions : 64 clés normalisées de `_jeu_reel_exclu()` (61 gold + 5 EN), absentes de tous les splits ; golds intacts.
- Longueur : **maxlen 288** (max observé 288 ; 320 non utilisé).
- Refus/écarts (tous splits) : refus 1 603, trop_long 45 141, interdits 4, rejetés texte 75 271, doublons 769, exclus réels 0.
- Normalisation : 164 948 faits, **20 398 rôles normalisés (12,37 %)**, 4 633 formes, 32 cibles, 24 437 faits affectés (14,82 %), 19 052 lignes ; `complément→complement` 7 608, `groupe nominal→groupe_nominal` 7 730, `qualité→qualite` 5 060.
- `jw_2026.json` : aucune langue française (0/139) → ignoré et documenté.
- Génération : 231,9 s (< 5 min, budget non atteint), seed 7.

**Test** : `python3 tools/tests/test_n1_neural_naturel.py` → **3/3 OK en 3,0 s** (format RSN1, exclusions, longueur, sources multiples, non-fuite ids/textes normalisés, holdout wiki, normalisation).

**Diff résumé** : seuls `tools/n1_neural_naturel.py` et `tools/tests/test_n1_neural_naturel.py` sont nouveaux côté dépôt (git status `??`) ; aucun fichier protégé modifié, aucun `git add/commit/push`, aucun processus tué. **Aucun blocage.**

