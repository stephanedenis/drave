# Session DSH — relecture

- identifiant : `a0a1d8a4-6c6b-4554-a5c8-379d4ebe8931`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:46:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~60 min : intégrer proprement un adaptateur N1Neural (q28) avec REPLI sur le N1 classique, sans casser le modèle à trois niveaux.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_rsn.py, tools/n1_neural_naturel.py, tools/n1_neural_decode.py (d'autres y travaillent). Tu peux créer tools/n1_neural_adapter.py, tools/tests/test_n1_neural_adapter.py, et éventuellement modifier tools/modele_natif_3niveaux.py de façon additive et rétrocompatible (paramètre optionnel `n1=None` dans ModeleNatif3Niveaux ; ne change pas le comportement par défaut). N'écris que dans ces fichiers + work/n1-adapter/ (mesures). Ne tue aucun processus ; utilise ~/gpu-env/bin/python pour torch/GPU (un seul GPU à la fois, pas d'entraînement lourd).

OBJECTIF :
1. Lire tools/modele_natif_3niveaux.py (N1Surface, N2RSN, N3Pensee, ModeleNatif3Niveaux, VueSansSurface) et tools/n1_neural_rsn.py (_charger, generer_greedy_lot, lire_compact, rendre_compact).
2. Créer tools/n1_neural_adapter.py avec une classe `N1Neural` :
   - chargement paresseux d'un checkpoint q28 (chemin passé), device configurable (cpu/cuda), sans import torch tant que non utilisé ; si le checkpoint est absent/erreur de chargement, elle reste utilisable et se replie sur N1Surface classique (mode dégradé explicite).
   - API compatible avec N1Surface pour ce que le modèle utilise : `encoder_texte(texte, source_id="")`, `requete_texte(texte)`, `lire_canonique`, `decoder` (délègue au classique ou expose), et une méthode `encoder_texte_neurale` optionnelle ; retourne des occurrences au format attendu par N2RSN (corps neutres `{type:"predication", role, forme, cible}`, contexte valide, source_id, confiance/degre) à partir de la sortie compacte RSN1 du neural.
   - RÈGLE DE REPLI : si la sortie neurale est vide/malformée/non parsable (lire_compact échoue) ou ne produit aucune prédication valide, basculer sur `N1Surface.encoder_texte` classique ; journaliser/compter `derniere_voie` ("neurale"/"classique") et des compteurs ; jamais de crash.
   - déterminisme (greedy), pas de lecture de surface par N3 ; le contexte fourni doit rester valide (span dans bornes du texte source).
3. Intégration additive dans ModeleNatif3Niveaux : accepter `n1=None` (défaut N1Surface()) et l'utiliser pour ingérer/interroger ; conserver tous les tests existants. Vérifier que `ModeleNatif3Niveaux()` par défaut reste identique (22/22 critères, tests existants).
4. Test tools/tests/test_n1_neural_adapter.py (sans GPU de préférence) : fallback quand checkpoint inexistant/factice ; parse d'une sortie RSN1 valide ; cohérence des occurrences/contexte ; intégration `ModeleNatif3Niveaux(n1=...)` avec un faux N1 ; et si possible un test réel court (charge work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt sur GPU ou CPU pour 1–3 phrases seulement) dans work/n1-adapter/. Mesure sur les 61 phrases réelles (work/n1-neural/test_reel_64.jsonl) et un échantillon naturel (work/n1-neural/corpus_naturel/test.jsonl, 30 phrases) : nombre de voies neurales/classiques, exact/parse/F1, et vérifie que le bout en bout N3 sur le gold holdout existant reste vert.
5. Fournir aussi un petit script/CLI de démonstration ou fonction `construire_modele(chemin_modele=None)` pour brancher l'adaptateur sans changer le défaut. Ne mets pas l'adaptateur par défaut.

Livrable final : fichiers créés/modifiés (diff résumé), résultats des tests existants (test_modele_natif_3_niveaux 22/22, holdout 20/20+3/3) + nouveaux tests, mesures fallback/exact/parse/F1, limites. Signale tout blocage.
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

⏵ Lecture du modèle 3 niveaux et du module N1 neural

- **todo_write** `{"todos": [{"content": "Lire modele_natif_3niveaux.py et n1_neural_rsn.py (+ format occurrences/contexte)", "status": "in_progress"}, {"content": "Créer tools/n1_neural_adapter.py avec N1Neural et fallback robuste", "status": "pending"}, {"content": "Intégration additive n1=None dans ModeleNatif3Niv … [289 caractères tronqués]`

  ```
Updated todo list: 5 pending, 1 in progress, 0 completed.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_rsn.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).
3: 
4: LE CONTRAT (docs/theorie/modele-natif.md § 2) :
5:   - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
6:     notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
7:   - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
8:     degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
9:     (contexte source structuré et validé, provenance) ;
10:   - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
11:     requête RSN + faits RSN → décision tracée, refus `inconnu` sinon.
12: 
13: CE QUI EST MESURÉ (banc `--bench`) : N1 (prédications exactes, miroir canonique, invariance
14: aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
15: tri-état, degré None dans le noyau, composition floue min/max non promue, falsificateur,
16: conte
… [48681 caractères tronqués]
  ```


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
… [50428 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des tests existants et des artefacts N1 neural

- **bash** `{"command": "ls -la work/n1-neural/ work/n1-neural/ckpt/ 2>&1 | head -60; echo ---; ls -la work/n1-neural/corpus_naturel/ 2>&1 | head; echo ---; ls tools/tests/ | grep -i -E '3_niveaux|natif|neural' ; echo ---; git status --porcelain | head -40", "description": "List neural artifacts, tests, and git … [9 caractères tronqués]`

  ```
work/n1-neural/:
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
drw
… [3708 caractères tronqués]
  ```

- **glob** `{"pattern": "tools/tests/*natif*3*"}`

  ```
tools/tests/test_modele_natif_3_niveaux_holdout.py
tools/tests/test_modele_natif_3_niveaux.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_modele_natif_3_niveaux.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_modele_natif_3_niveaux.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_modele_natif_3_niveaux.py — banc du modèle natif à 3 niveaux (N1/N2/N3)."""
3: import pathlib
4: import sys
5: 
6: sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
7: 
8: from tools.modele_natif_3niveaux import banc, manifeste  # noqa: E402
9: 
10: 
11: def main():
12:     mf = manifeste()
13:     assert [n["id"] for n in mf["niveaux"]] == ["N1", "N2", "N3"]
14:     assert mf["niveaux"][2]["lit_surface"] is False
15:     assert mf["niveaux"][1]["noyau"]["degre"] is None
16:     r = banc()
17:     assert r["verdict"], [k for k, v in r["criteres"].items() if not v]
18:     assert len(r["criteres"]) == 22
19:     assert r["n1"]["predications_exactes"]["n"] == 12
20:     assert r["n1"]["corps_neutres"]["n"] == 36
21:     assert r["n1"]["variantes_surface"]["n"] == 25
22:     assert r["n1"]["miroir_naturel"]["n"] == 12
23:     assert r["n1"]["miroir_synthetique"]["n"] == 20
24:     assert r["n1"]["refus"]["vide"] == 4 and r["n1"]["refus"]["canonique_malforme"] == 3
25:     assert r["n1"]["questions_pa
… [1591 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_modele_natif_3_niveaux_holdout.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_modele_natif_3_niveaux_holdout.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_modele_natif_3_niveaux_holdout.py — validation hors gold du modèle à trois niveaux.
3: 
4: 10 phrases, 20 questions et une chaîne de 2 pas écrites APRÈS le banc, sans réglage : la
5: surface passe par N1 (`requete_texte`), les phrases par N1/N2, la réponse par N3 seule ; une
6: question sans réponse doit rendre `inconnu`.
7: """
8: import json
9: import pathlib
10: import sys
11: 
12: RACINE = pathlib.Path(__file__).resolve().parents[2]
13: sys.path.insert(0, str(RACINE))
14: 
15: from tools.modele_natif_3niveaux import ModeleNatif3Niveaux  # noqa: E402
16: 
17: 
18: def main():
19:     hold = json.loads((RACINE / "tools/tests/trois_niveaux/holdout.json").read_text(encoding="utf-8"))
20:     gold = json.loads((RACINE / "tools/tests/trois_niveaux/gold.json").read_text(encoding="utf-8"))
21:     textes_gold = {s["texte"] for s in gold["statements"]}
22:     toutes = list(hold["phrases"]) + list(hold.get("chaines", {}).get("phrases", []))
23:     assert not (set(toutes) & textes_gold), "la validation hors gold 
… [1506 caractères tronqués]
  ```

- **bash** `{"command": "ls -lah work/n1-neural/ckpt/ | tail -30; echo ---; head -2 work/n1-neural/test_reel_64.jsonl; echo ---; wc -l work/n1-neural/test_reel_64.jsonl work/n1-neural/corpus_naturel/test.jsonl; echo ---; ls -la work/n1-adapter 2>&1; echo ---; nvidia-smi --query-gpu=index,name,memory.used,memory … [105 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 542M 15 déc 18:37 q28_l1_8000.pt
-rw-r--r--. 1 stephane stephane 4,9K 15 déc 18:37 q28_l1_8000.pt.json
-rw-r--r--. 1 stephane stephane 542M 15 déc 18:50 q28_l2_4000.pt
-rw-r--r--. 1 stephane stephane 2,6K 15 déc 18:50 q28_l2_4000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 11:14 q28_nat_continue_lr5e5_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 11:14 q28_nat_continue_lr5e5_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 12:19 q28_nat_grand_continue_24000.pt
-rw-r--r--. 1 stephane stephane  15K 16 déc 12:19 q28_nat_grand_continue_24000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 14:08 q28_nat_grand_continue_mix_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 14:08 q28_nat_grand_continue_mix_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 12:20 q28_nat_grand_mix_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 12:20 q28_nat_grand_mix_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 14:16 q28_nat_grand_mix_lr1e4_16000.pt
-rw-r--r--. 1 stephane stephane 9,7K 16 déc 14:16 q28_nat_grand_mix_lr1e4_16000.pt.json
-rw-r--r--. 1 stephane stephane 542M 16 déc 11:04 q28_nat_mix_lr5e5_16000.pt
-rw-r--r
… [2597 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_rsn.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_n1_neural_rsn.py — le format compact RSN1, le corpus et ses contrôles (sans torch)."""
3: import json
4: import pathlib
5: import sys
6: 
7: RACINE = pathlib.Path(__file__).resolve().parents[2]
8: sys.path.insert(0, str(RACINE))
9: 
10: from tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser  # noqa: E402
11: from tools.n1_neural_rsn import (construire_corpus, construire_qa, lire_compact,  # noqa: E402
12:                                  rendre_compact, question_depuis_corps, _split_vocab,
13:                                  ROLES_ATTENDUS)
14: 
15: 
16: def test_compact():
17:     n1 = N1Surface()
18:     for s in ("Le chat dort sur le toit.", "Le chien mange la souris.", "Le toit est sur la maison."):
19:         corps = [o["corps"] for o in n1.encoder_texte(s, "t")]
20:         compact = rendre_compact(corps)
21:         assert compact.startswith("RSN1|")
22:         relu = lire_compact(compact)
23:         assert relu == sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"]))
24:     for ma
… [7112 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des règles de contexte RSN et de l'interface N2

- **bash** `{"command": "grep -n \"contexte\\|span\\|source_id\\|def assert_\\|class RSNNatif\\|class RSN\" tools/rsn_interface.py | head -80", "description": "Locate context validation in rsn_interface"}`

  ```
9:  - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
13:  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.
15:ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition), `RSNProvenance` (le contexte,
56:def _valide_contexte(contexte: Any) -> dict:
57:    """Contexte source structuré : {texte, span, langue, version, ...}.
59:    Le span est dans les bornes du texte ; les clés supplémentaires (source_id, etc.) sont
60:    conservées. Un contexte vide est accepté. Refus nommé sinon.
62:    if contexte is None:
64:    if not isinstance(contexte, dict):
65:        raise ValueError("RSN_CONTEXTE : contexte non objet")
66:    if not contexte:
68:    for cle in ("texte", "span", "langue", "version"):
69:        if cle not in contexte:
71:    texte = contexte["texte"]
74:    span = contexte["span"]
75:    if (not isinstance(span, list) or len(span) != 2
76:            or any(not isinstance(x, int) or isinstance(x, bool) for x in span)):
77:        raise ValueError("RSN_CONTEXTE : span invalide")
78:    if span[0] < 0 or span[1] < span[0] or span[1] > len(texte):
79:        raise ValueError("RSN_CONTEXTE : span
… [3456 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport torch, pathlib\nprint(\"torch\", torch.__version__, \"cuda\", torch.cuda.is_available())\np = pathlib.Path(\"work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt\")\nprint(p.exists(), p.stat().st_size if p.exists() else None)\nPY", "description": … [51 caractères tronqués]`

  ```
torch 2.11.0+cu130 cuda True
True 567787966
  ```

- **bash** `{"command": "ls work/n1-neural/evals/ | tail -40; echo ---; grep -l \"q28_nat_grand_continue_mix_16000\" work/n1-neural/evals/* 2>/dev/null | head; echo ---; cat work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt.json | head -40", "description": "Inspect existing evals and checkpoint metadata"}`

  ```
q28_nat_grand_continue_mix_reel64.json
q28_nat_grand_continue_mix_template_lexical.json
q28_nat_grand_continue_mix_template_random.json
q28_nat_grand_continue_naturel.json
q28_nat_grand_continue_reel64.json
q28_nat_grand_continue_template_lexical.json
q28_nat_grand_continue_template_random.json
q28_nat_grand_mix_lr1e4_naturel.json
q28_nat_grand_mix_lr1e4_reel64.json
q28_nat_grand_mix_lr1e4_template_lexical.json
q28_nat_grand_mix_lr1e4_template_random.json
q28_nat_grand_mix_naturel.json
q28_nat_grand_mix_reel64.json
q28_nat_grand_mix_template_lexical.json
q28_nat_grand_mix_template_random.json
q28_nat_mix_naturel.json
q28_nat_mix_reel64.json
q28_nat_mix_template_lexical.json
q28_nat_mix_template_random.json
q28_qa_4000_test_lexical.json
q28_qa_4000_test_random.json
q28_qa_4000_val.json
q28_qa_grand_8000_test_lexical.json
q28_qa_grand_8000_test_random.json
q28_qa_grand_8000_val.json
q28_reel_mix_naturel.json
q28_reel_mix_reel64.json
q28_reel_mix_template_lexical.json
q28_reel_mix_template_random.json
q28_reel_only_naturel.json
q28_reel_only_reel64.json
q28_reel_only_template_lexical.json
q28_reel_only_template_random.json
q28_riche_l1_8000_random.json
q28_riche_l1_8000_reel64.json
q2
… [1059 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n1-neural/evals/q28_nat_grand_continue_mix_reel64.json | head -80; echo ---; cat work/n1-neural/evals/q28_nat_grand_continue_mix_naturel.json | head -80; echo ---; ls -la work/n1-neural/evals/q28_nat_grand_continue_mix*; echo ---; tail -25 work/n1-neural/logs/*mix* 2>/dev/null  … [66 caractères tronqués]`

  ```
{
 "modele": "work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt",
 "data": "work/n1-neural/test_reel_64.jsonl",
 "parametres": 141935400,
 "n": 61,
 "exact": 9,
 "exact_taux": 0.1475,
 "parse": 61,
 "parse_taux": 1.0,
 "faits_tp": 70,
 "faits_fp": 83,
 "faits_fn": 102,
 "f1_faits": 0.4308,
 "par_template": {
  "reel": {
   "n": 61,
   "exact": 9,
   "parse": 61,
   "exact_taux": 0.1475,
   "parse_taux": 1.0
  }
 },
 "echecs": [
  {
   "id": "reel-00",
   "texte": "Le chat de la voisine qui dort sur le toit se réveille.",
   "attendu": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se réveille>réveille",
   "obtenu": "RSN1|possession=de la voisine>chat;qualite=qui dort sur le toit se réveille>la",
   "parse": true
  },
  {
   "id": "reel-01",
   "texte": "J'ai vu l'homme avec le télescope.",
   "attendu": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu",
   "obtenu": "RSN1|agent=j'ai>vu;moyen=avec le télescope>vu;patient=l'homme>vu;predicat=avec le télescope>vu",
   "parse": true
  },
  {
   "id": "reel-03",
   "texte": "Il a couru pour attraper l
… [5637 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,180p' tools/native_model.py; echo ---; cat work/n1-neural/corpus_naturel/corpus.json | head -50", "description": "Inspect native model class and natural corpus metadata"}`

  ```
#!/usr/bin/env python3
"""native_model.py — `drave-n0`, le modèle natif du programme N.

Ce n'est pas un Qwen3-MoE : c'est un graphe de blocs en **octets**, avec
attention locale, FFN creux routé, sorties précoces, cellule de pensée et pont.
Le modèle est petit (12 M) : c'est un **banc de mécanismes**, pas un assistant.

Le fichier définit l'architecture, l'export DRVM et les tests de forme. Il ne
prétend pas que l'entraînement est fait : N1.2 reste à mesurer.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F

from tools.drvm import TensorSpec, write_drvm


@dataclass
class NativeConfig:
    vocab: int = 256
    d_model: int = 224
    n_blocks: int = 6
    n_heads: int = 4
    expert_hidden: int = 288
    n_experts: int = 8
    top_k: int = 2
    kwta: float = 0.25
    window: int = 256
    max_pos: int = 2048
    thought_steps: int = 2
    early_blocks: tuple[int, ...] = (1, 3, 5)  # 0-based : après 2, 4, 6
    rsn_dim: int = 120


class SparseFFN(nn.Module):
    def __init__(self, cfg: NativeConfig):
        super().__init__()
        self.cfg = cfg
        self.rou
… [7356 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,160p' tools/rsn.py; echo ---; sed -n '50,100p' tools/rsn_interface.py; echo ---; sed -n '513,565p' tools/rsn_interface.py", "description": "Read canonicaliser and RSNNatif assertion context code"}`

  ```
#!/usr/bin/env python3
"""rsn.py — la représentation sémantique neutre : les candidats, l'état, l'empreinte.

LA FONDATION. Le produit lit un texte et rend une `Annotation` (le POS, les syntagmes, les
attachements). Ce module en tire la **RSN** : un **état** fait de **candidats**, chacun avec un
**corps canonique**, une **annotation** (confiance, provenance), un **statut**, un **coût** et un
**score**. C'est le matériau que le moteur de pensée manipule (`moteur-de-pensee.md`) : sans RSN, il
n'a rien à faire tourner.

LE CONTRAT (repris de `docs/implantation/moteur-de-pensee.md`) :
  - `corps` : un dict canonique — clés triées, pas de flottants, UTF-8. `H(corps)` est stable.
  - `empreinte` : le Merkle des empreintes des candidats, **triées** — deux états identiques ont la
    même empreinte quel que soit l'ordre d'insertion.
  - `statut` : `hypothese` · `retenu` · `refute` · `ouvert`.
  - `confiance` : la confiance **déclarée** du candidat (celle de l'étiquette source), pas une
    précision mesurée.

LA SURFACE → LA RSN. Un candidat est une **lecture possible** d'un fait de surface :
  - une étiquette (POS, syntagme, attachement) devient un candidat « fait » ;
  - un syntagme avec
… [10146 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/tests/test_modele_natif_3_niveaux.py; python3 tools/tests/test_modele_natif_3_niveaux_holdout.py", "description": "Run baseline 3-level and holdout tests"}`

  ```
Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions 24/24 + variantes 72/72 + refus 6/6 + réel neutre 61/64, N2 18/18+5/5, N3 29/29 dont 4 chaînes, contrôles OK
Modèle natif 3 niveaux — hors gold : 20/20 (10 phrases, 20 questions, 0 recoupement) · chaînes 3/3
  ```

- **bash** `{"command": "sed -n '1,56p' tools/rsn_interface.py; echo ---; grep -n \"ROLES_CONNUES\" -r tools/ | head -20", "description": "Check RSN corps validation and known roles usage"}`

  ```
#!/usr/bin/env python3
"""rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.

LE CONTRAT (voir `docs/theorie/rsn-interface.md`) : un paradigme (formel, flou, probabiliste,
provenance, TMS, Dung) est **substituable** s'il accepte les cinq verbes et rend les mêmes
structures :

  - `assert(affirmation)` → un id stable (idempotent) ;
  - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
    (`prouve`, `refute`, `inconnu`) — jamais « refusé par défaut » ;
  - `promote(id, preuve)` → le nouveau statut — **sans** preuve, `refuse` ;
  - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.

ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition), `RSNProvenance` (le contexte,
l'explain), `RSNFormel` (le noyau : tri-état, égalité, ordre, implication, preuves vérifiées),
et `RSNNatif` (la composition des trois niveaux : noyau + faits flous + provenance). Les
adaptateurs lourds (PSL, ProbLog, Dung) restent à écrire si le besoin est mesuré.
"""
from __future__ import annotations

import json
from typing i
… [1315 caractères tronqués]
  ```

- **bash** `{"command": "head -2 work/n1-neural/corpus_naturel/test.jsonl; echo ---; python3 - <<'PY'\nimport json\nrows=[json.loads(l) for l in open('work/n1-neural/corpus_naturel/test.jsonl')]\nprint(len(rows), rows[0].keys())\nprint(rows[0]['compact'][:100])\nPY", "description": "Preview natural test sample" … [1 caractères tronqués]`

  ```
{"id": "nat-test-00019", "texte": "Je crois que la mienne est ainsi.", "compact": "RSN1|agent=je>crois;complément=que la mienne est ainsi>crois;contenu=que la mienne>crois;predicat=est ainsi>crois", "corps": [{"type": "predication", "role": "agent", "forme": "je", "cible": "crois"}, {"type": "predication", "role": "complément", "forme": "que la mienne est ainsi", "cible": "crois"}, {"type": "predication", "role": "contenu", "forme": "que la mienne", "cible": "crois"}, {"type": "predication", "role": "predicat", "forme": "est ainsi", "cible": "crois"}], "roles": ["agent", "complément", "contenu", "predicat"], "template": "naturel", "split": "test", "longueur": 155, "source": "data/corpus_litt_propre/test.txt"}
{"id": "nat-test-00142", "texte": "Et puis, la maladie s'aggravait, il fallait une garde.", "compact": "RSN1|agent=il>fallait;patient=la maladie s'aggravait>fallait;patient=une garde>s'aggravait", "corps": [{"type": "predication", "role": "agent", "forme": "il", "cible": "fallait"}, {"type": "predication", "role": "patient", "forme": "la maladie s'aggravait", "cible": "fallait"}, {"type": "predication", "role": "patient", "forme": "une garde", "cible": "s'aggravait"}], "roles"
… [334 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in ['work/n1-neural/test_reel_64.jsonl','work/n1-neural/corpus_naturel/test.jsonl']:\n    n=empty=0\n    for l in open(f):\n        r=json.loads(l)\n        for c in r['corps']:\n            n+=1\n            if not c['cible'].strip() or not c['forme … [140 caractères tronqués]`

  ```
work/n1-neural/test_reel_64.jsonl 172 0
work/n1-neural/corpus_naturel/test.jsonl 992 0
  ```

- **bash** `{"command": "sed -n '1,200p' work/n1-neural/chaine-nat-final.sh; echo ---; ls -la --time-style=full-iso work/n1-neural/evals/q28_nat_grand_continue_mix*", "description": "Inspect final eval chain script and timing"}`

  ```
#!/bin/bash
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=.
PY=~/gpu-env/bin/python; R=work/n1-neural; N=$R/corpus_naturel_grand; T=$R/corpus_naturel; G=$R/corpus_grand; CK=$R/ckpt; EV=$R/evals; LG=$R/logs
log() { echo "[$(date '+%F %T')] $*" | tee -a "$R/nuit.log"; }
ev() { local gpu="$1" modele="$2" data="$3" nom="$4"; shift 4
  CUDA_VISIBLE_DEVICES="$gpu" $PY tools/n1_neural_rsn.py eval --modele "$modele" --data "$data" \
    --json "$EV/$nom.json" --max-octets 280 --device cuda "$@" > "$LG/$nom.log" 2>&1
  log "eval $nom rc=$? $(tail -1 "$LG/$nom.log" 2>/dev/null | head -c 140)"; }
b0() {
  export CUDA_VISIBLE_DEVICES=0
  log "final0 : début"
  $PY tools/n1_neural_rsn.py sft --init work/nuit-26-11/q28.pt --train $N/train_mix.jsonl \
    --sortie $CK/q28_nat_grand_mix_lr1e4_16000.pt --pas 16000 --lr 1e-4 --seed 1 --device cuda --maxlen 272 \
    > $LG/sft_q28_nat_grand_mix_lr1e4.log 2>&1 && log "sft q28_nat_grand_mix_lr1e4 ok" || log "sft q28_nat_grand_mix_lr1e4 KO"
  ev 0 $CK/q28_nat_grand_mix_lr1e4_16000.pt $N/test.jsonl q28_nat_grand_mix_lr1e4_naturel --limite 500
  ev 0 $CK/q28_nat_grand_mix_lr1e4_16000.pt $R/test_reel_64.jsonl q28_nat
… [1951 caractères tronqués]
  ```

- **bash** `{"command": "nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader 2>&1; echo ---; nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader", "description": "Check active GPU processes before measurement"}`

  ```
GPU-bd161106-3e3e-c50f-161a-2550ab688ce2, 592634, /home/stephane/gpu-env/bin/python, 8118 MiB
---
0, GPU-ff8cc368-1bb8-ccef-8a76-4d17375e212e, 1123 MiB
1, GPU-bd161106-3e3e-c50f-161a-2550ab688ce2, 8123 MiB
  ```

### 🤖 Assistant

⏵ Écriture de l'adaptateur N1Neural avec repli compté

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_neural_adapter.py — adaptateur N1Neural (q28, sortie RSN1 compacte) avec REPLI.\n\nLE BUT. Brancher le N1 neural (checkpoint q28 appris surface → `RSN1|role=forme> … [25961 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", "old_string": "    def __init__(self) -> None:\n        self.n1 = N1Surface()\n        self.n2 = N2RSN()\n        self.vues_n3 = []", "new_string": "    def __init__(self, n1=None) -> None:\n        # N1  … [196 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py has been updated successfully.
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

⏵ Correction du compteur de génération en lot et écriture des tests

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py", "old_string": "                except Exception as exc:\n                    compacts = [None] * len(valides)\n                    erreur_generation = f\"génération en échec : {type(exc).__name__}: {exc}\"\n  … [1323 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py has been updated successfully.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_neural_adapter.py — tests de N1Neural : repli, parse RSN1, contexte, intégration.\n\nSans GPU ni torch : le checkpoint réel est simulé par un faux  … [16731 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des nouveaux tests et des tests existants

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"; echo ---; python3 tools/tests/test_modele_natif_3_niveaux.py; echo \"RC=$?\"; python3 tools/tests/test_modele_natif_3_niveaux_holdout.py; echo \"RC=$?\"", "description": "Run new adapter tests and existing model tests", "tim … [16 caractères tronqués]`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
RC=1
---
Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions 24/24 + variantes 72/72 + refus 6/6 + réel neutre 61/64, N2 18/18+5/5, N3 29/29 dont 4 chaînes, contrôles OK
RC=0
Modèle natif 3 niveaux — hors gold : 20/20 (10 phrases, 20 questions, 0 recoupement) · chaînes 3/3
RC=0
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 366, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 355, in main
    test_fallback_checkpoint_inexistant()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 105, in test_fallback_checkpoint_inexistant
    _verifier_contexte(o["contexte"], texte, "s1")
    ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 60, in _verifier_contexte
    assert ctx["span"] == [0, len(texte)]

… [56 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/n1_neural_adapter.py --phrase \"Le chat dort sur le toit.\" 2>&1 | head -60; echo \"RC=${PIPESTATUS[0]}\"", "description": "Smoke test adapter CLI in degraded mode"}`

  ```
{
 "statistiques": {
  "chemin_modele": null,
  "device": "cpu",
  "langue": "fr",
  "max_octets": 160,
  "mode_degrade": true,
  "raison_degrade": "aucun checkpoint fourni",
  "est_charge": false,
  "derniere_voie": "classique",
  "derniere_raison": "modèle neural indisponible (aucun checkpoint fourni)",
  "compteurs": {
   "appels": 1,
   "neurale": 0,
   "classique": 1,
   "replis": 1,
   "echecs_chargement": 0,
   "echecs_generation": 0,
   "echecs_vides": 0,
   "echecs_parse": 0,
   "echecs_predications_vides": 0,
   "refus_classique": 0
  },
  "journal_taille": 1
 },
 "phrases": [
  {
   "source_id": "demo0",
   "texte": "Le chat dort sur le toit.",
   "voie": "classique",
   "raison": "modèle neural indisponible (aucun checkpoint fourni)",
   "predications": [
    {
     "type": "predication",
     "role": "agent",
     "forme": "le chat",
     "cible": "dort"
    },
    {
     "type": "predication",
     "role": "lieu",
     "forme": "sur le toit",
     "cible": "dort"
    },
    {
     "type": "predication",
     "role": "predicat",
     "forme": "dort",
     "cible": "chat"
    }
   ],
   "contexte": {
    "texte": "Le chat dort sur le toit.",
    "span": [
     0,
     7
… [87 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajustement du test de contexte pour les spans classiques

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "def _verifier_contexte(ctx: dict, texte: str, source_id: str) -> None:\n    assert ctx[\"texte\"] == texte\n    assert isinstance(ctx[\"span\"], list) and len(ctx[\"span\"]) == 2\n   … [668 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "        _verifier_contexte(o[\"contexte\"], texte, \"s3\")\n        assert o[\"contexte\"][\"version\"] == \"n1-neural\"", "new_string": "        _verifier_contexte(o[\"contexte\"],  … [95 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "    occ2 = faux2.encoder_texte(t2, \"d2\")\n    _verifier_contexte(occ2[0][\"contexte\"], t2, \"d2\")", "new_string": "    occ2 = faux2.encoder_texte(t2, \"d2\")\n    _verifier_conte … [57 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"", "description": "Rerun new adapter tests", "timeoutMs": 120000}`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
RC=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 368, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 357, in main
    test_fallback_checkpoint_inexistant()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 115, in test_fallback_checkpoint_inexistant
    assert all(o["contexte"]["source_id"] == "s0" for o in occ2)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
  ```

### 🤖 Assistant

⏵ Normalisation du source_id avant tout repli classique

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py", "old_string": "    def _replier_classique(self, texte: str, source_id: str, raison: str,\n                           code: str | None = None) -> list[dict]:\n        self.compteurs[\"replis\"] += 1\n        i … [2933 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py", "old_string": "        n = len(textes)\n        if source_ids is None:\n            source_ids = [\"s0\"] * n\n        if len(source_ids) != n:\n            raise ValueError(\"source_ids et textes n'ont pas l … [314 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_neural_adapter.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"", "description": "Rerun adapter tests after source_id fix", "timeoutMs": 120000}`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
OK repli checkpoint inexistant : classique, compteurs et contexte valides
OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash
OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide
OK repli sorties invalides : 7 cas + modèle indisponible, classique rendu
RC=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 368, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 361, in main
    test_determinisme_et_api()
    ~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 257, in test_determinisme_et_api
    assert empreinte(relu) == empreinte(o1)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "    relu = faux.lire_canonique(surf)\n    assert empreinte(relu) == empreinte(o1)", "new_string": "    relu = faux.lire_canonique(surf)\n    assert empreinte(relu) == empreinte(corps … [58 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"", "description": "Rerun adapter tests after empreinte fix", "timeoutMs": 120000}`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
OK repli checkpoint inexistant : classique, compteurs et contexte valides
OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash
OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide
OK repli sorties invalides : 7 cas + modèle indisponible, classique rendu
RC=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 369, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 362, in main
    test_determinisme_et_api()
    ~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 263, in test_determinisme_et_api
    assert occ == o1
           ^^^^^^^^^
AssertionError
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "    occ = faux.encoder_texte_neurale(texte, \"d1\")\n    assert occ == o1", "new_string": "    occ = faux.encoder_texte_neurale(texte, \"d0\")\n    assert occ == o1"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"", "description": "Rerun adapter tests after sid fix", "timeoutMs": 120000}`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
OK repli checkpoint inexistant : classique, compteurs et contexte valides
OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash
OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide
OK repli sorties invalides : 7 cas + modèle indisponible, classique rendu
OK déterminisme et API : 2 encodages identiques, requête/décodeur/canonique délégués
RC=1
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 369, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 363, in main
    test_integration_modele_natif_faux_n1()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", line 329, in test_integration_modele_natif_faux_n1
    f" + chaînes {okc}/{nc} ; adapter dégradé {okd}/{len(hold['questions'])} ; défaut intact")
                        ^^
UnboundLocalError: cannot access local variable 'nc' where it i
… [29 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py", "old_string": "        assert okc == len(chaine[\"requetes\"]), f\"{okc}/{len(chaine['requetes'])}\"\n    else:\n        okc, nc = 0, 0", "new_string": "        assert okc == len(chaine[\"requetes\ … [118 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_neural_adapter.py has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"", "description": "Rerun adapter tests after chain variable fix", "timeoutMs": 120000}`

  ```
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
OK repli checkpoint inexistant : classique, compteurs et contexte valides
OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash
OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide
OK repli sorties invalides : 7 cas + modèle indisponible, classique rendu
OK déterminisme et API : 2 encodages identiques, requête/décodeur/canonique délégués
OK intégration ModeleNatif3Niveaux(n1=...) : faux N1 20/20 + chaînes 3/3 ; adapter dégradé 20/20 ; défaut intact
OK lot : voies et replis par phrase, compteurs cohérents
N1 neural adapter : 8/8 tests OK (sans GPU)
RC=0
  ```

### 🤖 Assistant

⏵ Préparation du script de mesure sur les corpus réels et naturels

- **bash** `{"command": "mkdir -p work/n1-adapter", "description": "Create measurement output directory"}`

  ```
(no output)
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", "content": "#!/usr/bin/env python3\n\"\"\"mesurer.py — mesures de N1Neural : 61 phrases réelles, 30 naturelles, test réel court.\n\nSortie JSON dans work/n1-adapter/. Le repli classique rend par construction  … [10602 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Mesure GPU du N1Neural sur 61 phrases réelles et 30 naturelles

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n1-adapter/mesurer.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --device cuda --max-octets 160 --limite-naturel 30 --sortie work/n1-adapter/mesures_160.json", "description": "Run GPU measurements with max_octets 160 … [23 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", line 233, in <module>
    main()
    ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", line 187, in main
    res["reel_61"] = mesurer_jeu(n1, reel, "reel-")
                     ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", line 100, in mesurer_jeu
    contexte_valide += int(ok_ctx)
                       ~~~^^^^^^^^
ValueError: invalid literal for int() with base 10: 'reel-00'
[exit code: 1]
  ```

- **bash** `{"command": "sed -n '70,115p' work/n1-adapter/mesurer.py", "description": "Inspect measurement loop for variable shadowing"}`

  ```
paires_effectif.append((pred, ref))
        # brut : le compact neural, sans repli
        compact = res_i.get("compact")
        pred_brut: set = set()
        ok_p = False
        if isinstance(compact, str) and compact.strip():
            try:
                pred_brut = triplets(lire_compact(compact.strip()))
                ok_p = True
            except Exception:
                pass
        parse_ok += int(ok_p)
        exact_brut += int(ok_p and pred_brut == ref)
        paires_brut.append((pred_brut, ref))
        if res_i["voie"] == "neurale":
            n_neurale += 1
            exact_neurale += int(pred == ref)
            paires_neurale.append((pred, ref))
        # validation des occurrences finales
        for occ in res_i["preds"]:
            ctx = occ["contexte"]
            ctx_total += 1
            span = ctx.get("span")
            ok_ctx = (isinstance(ctx.get("texte"), str) and isinstance(span, list)
                      and len(span) == 2
                      and all(isinstance(x, int) and not isinstance(x, bool) for x in span)
                      and 0 <= span[0] <= span[1] <= len(ctx["texte"])
                      and isinstance(ctx.get("langue"),
… [942 caractères tronqués]
  ```

- **bash** `{"command": "nl -ba work/n1-adapter/mesurer.py | sed -n '40,110p'", "description": "Number lines around measurement error"}`

  ```
40	        fp += len(p - a)
    41	        fn += len(a - p)
    42	    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    43	    return {"tp": tp, "fp": fp, "fn": fn, "f1": round(f1, 4)}
    44	
    45	
    46	def mesurer_jeu(n1: N1Neural, lignes: list[dict], prefixe_id: str) -> dict:
    47	    textes = [r["texte"] for r in lignes]
    48	    sids = [r.get("id") or f"{prefixe_id}{i:03d}" for i, r in enumerate(lignes)]
    49	    t0 = time.time()
    50	    res = n1.encoder_textes_lot(textes, sids)
    51	    duree = round(time.time() - t0, 2)
    52	    refs = [r["corps"] for r in lignes]
    53	    voies = collections.Counter(r["voie"] for r in res)
    54	    raisons = collections.Counter(r["raison"] for r in res if r["voie"] == "classique")
    55	    parse_ok = 0
    56	    exact_effectif = 0
    57	    exact_brut = 0
    58	    exact_neurale = 0
    59	    n_neurale = 0
    60	    contexte_valide = 0
    61	    ctx_total = 0
    62	    corps_neutres = 0
    63	    paires_effectif, paires_brut, paires_neurale = [], [], []
    64	    ech_paires = []
    65	    for i, (r, res_i) in enumerate(zip(lignes, res)):
    66	        ref = triplets(refs[i])
    67	    
… [2392 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction du calcul booléen de validation de contexte et relance

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", "old_string": "            ok_ctx = (isinstance(ctx.get(\"texte\"), str) and isinstance(span, list)\n                      and len(span) == 2\n                      and all(isinstance(x, int) and not isinstan … [969 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", "old_string": "import json\nimport pathlib\nimport re\nimport subprocess", "new_string": "import json\nimport pathlib\nimport subprocess"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py has been updated successfully.
  ```

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n1-adapter/mesurer.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --device cuda --max-octets 160 --limite-naturel 30 --sortie work/n1-adapter/mesures_160.json", "description": "Run GPU measurements with max_octets 160 … [23 caractères tronqués]`

  ```
{"charge": true, "temps_chargement_s": 4.14, "mode_degrade": false, "parametres": 141935400}
reel_61: n=61 voies={'neurale': 61, 'classique': 0} parse={'n': 61, 'total': 61, 'taux': 1.0} exact_effectif=0/61 exact_neurale=0/61 exact_brut=9/61 f1_effectif=0.0 f1_brut=0.4308 f1_neurale=0.0 dur=124.2s
  replis: {}
naturel_30: n=30 voies={'neurale': 28, 'classique': 2} parse={'n': 28, 'total': 30, 'taux': 0.9333} exact_effectif=0/30 exact_neurale=0/28 exact_brut=2/30 f1_effectif=0.0 f1_brut=0.28 f1_neurale=0.0 dur=67.99s
  replis: {"sortie neurale malformée : item mal formé : 'theme=de r�'": 1, "sortie neurale malformée : item mal formé : 'qualité=où il s'": 1}
test_reel_court: [('reel-00', 'neurale', 2, 3.0), ('reel-01', 'neurale', 4, 3.51), ('reel-02', 'neurale', 4, 3.04)]
tests: {'modele_3_niveaux': (0, 'Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions '), 'holdout_n3': (0, 'Modèle natif 3 niveaux — hors gold : 20/20 (10 phrases, 20 questions, 0 recoupement) · cha'), 'adapter': (0, 'N1 neural adapter : 8/8 tests OK (sans GPU)')}
JSON: /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesures_160.json
  ```

### 🤖 Assistant

⏵ Correction des métriques d'occurrences puis relance des mesures

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", "old_string": "    for i, (r, res_i) in enumerate(zip(lignes, res)):\n        ref = triplets(refs[i])\n        pred = triplets(res_i[\"preds\"])", "new_string": "    for i, (r, res_i) in enumerate(zip(lignes, … [255 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py", "old_string": "        # validation des occurrences finales\n        for occ in res_i[\"preds\"]:\n            ctx = occ[\"contexte\"]\n            ctx_total += 1", "new_string": "        # validation des occ … [268 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesurer.py has been updated successfully.
  ```

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n1-adapter/mesurer.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --device cuda --max-octets 160 --limite-naturel 30 --sortie work/n1-adapter/mesures_160.json", "description": "Rerun GPU measurements with corrected me … [28 caractères tronqués]`

  ```
{"charge": true, "temps_chargement_s": 3.46, "mode_degrade": false, "parametres": 141935400}
reel_61: n=61 voies={'neurale': 61, 'classique': 0} parse={'n': 61, 'total': 61, 'taux': 1.0} exact_effectif=9/61 exact_neurale=9/61 exact_brut=9/61 f1_effectif=0.4308 f1_brut=0.4308 f1_neurale=0.4308 dur=48.68s
  replis: {}
naturel_30: n=30 voies={'neurale': 28, 'classique': 2} parse={'n': 28, 'total': 30, 'taux': 0.9333} exact_effectif=4/30 exact_neurale=2/28 exact_brut=2/30 f1_effectif=0.3301 f1_brut=0.28 f1_neurale=0.2887 dur=49.29s
  replis: {"sortie neurale malformée : item mal formé : 'theme=de r�'": 1, "sortie neurale malformée : item mal formé : 'qualité=où il s'": 1}
test_reel_court: [('reel-00', 'neurale', 2, 1.07), ('reel-01', 'neurale', 4, 1.06), ('reel-02', 'neurale', 4, 0.88)]
tests: {'modele_3_niveaux': (0, 'Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions '), 'holdout_n3': (0, 'Modèle natif 3 niveaux — hors gold : 20/20 (10 phrases, 20 questions, 0 recoupement) · cha'), 'adapter': (0, 'N1 neural adapter : 8/8 tests OK (sans GPU)')}
JSON: /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesures_160.json
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/n1-adapter/mesures_160.json'))\nfor k in ('reel_61','naturel_30'):\n    m=d[k]\n    print(k, {kk:m[kk] for kk in ('n','voies','parse','exact_effectif','exact_neurale_seule','exact_brut_sans_repli','f1_effectif','f1_brut_sans_repli',' … [353 caractères tronqués]`

  ```
reel_61 {'n': 61, 'voies': {'neurale': 61, 'classique': 0}, 'parse': {'n': 61, 'total': 61, 'taux': 1.0}, 'exact_effectif': {'n': 9, 'total': 61, 'taux': 0.1475}, 'exact_neurale_seule': {'n': 9, 'total': 61, 'taux': 0.1475}, 'exact_brut_sans_repli': {'n': 9, 'total': 61, 'taux': 0.1475}, 'f1_effectif': {'tp': 70, 'fp': 83, 'fn': 102, 'f1': 0.4308}, 'f1_brut_sans_repli': {'tp': 70, 'fp': 83, 'fn': 102, 'f1': 0.4308}, 'f1_neurale_seule': {'tp': 70, 'fp': 83, 'fn': 102, 'f1': 0.4308}, 'contexte_valide': {'n': 153, 'total': 153}, 'corps_neutres': {'n': 153, 'total': 153}}
  exemples: [{"id": "reel-00", "texte": "Le chat de la voisine qui dort sur le toit se réveille.", "voie": "neurale", "raison": null, "attendu": "RSN1|agent=le chat>réveille;possession=de la voisine>réveille;predicat=se réveille>voisine;qualite=qui dort sur le toit>voisine;qualité=qui dort sur le toit se ", "obtenu": " RSN1|possession=de la voisine>chat;qualite=qui dort sur le toit se réveille>la\n"}, {"id": "reel-01", "texte": "J'ai vu l'homme avec le télescope.", "voie": "neurale", "raison": null, "attendu": "RSN1|agent=j'ai>vu;attribut=avec le télescope>vu;patient=l'homme>vu", "obtenu": " RSN1|agent=j'ai>vu;moyen=a
… [2523 caractères tronqués]
  ```

- **bash** `{"command": "CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n1-adapter/mesurer.py --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt --device cuda --max-octets 280 --limite-naturel 30 --sortie work/n1-adapter/mesures_280.json", "description": "Run GPU measurements at max_octets 280 f … [36 caractères tronqués]`

  ```
{"charge": true, "temps_chargement_s": 3.58, "mode_degrade": false, "parametres": 141935400}
reel_61: n=61 voies={'neurale': 61, 'classique': 0} parse={'n': 61, 'total': 61, 'taux': 1.0} exact_effectif=9/61 exact_neurale=9/61 exact_brut=9/61 f1_effectif=0.4308 f1_brut=0.4308 f1_neurale=0.4308 dur=48.53s
  replis: {}
naturel_30: n=30 voies={'neurale': 30, 'classique': 0} parse={'n': 30, 'total': 30, 'taux': 1.0} exact_effectif=2/30 exact_neurale=2/30 exact_brut=2/30 f1_effectif=0.2718 f1_brut=0.2718 f1_neurale=0.2718 dur=57.04s
  replis: {}
test_reel_court: [('reel-00', 'neurale', 2, 1.08), ('reel-01', 'neurale', 4, 1.03), ('reel-02', 'neurale', 4, 0.88)]
tests: {'modele_3_niveaux': (0, 'Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions '), 'holdout_n3': (0, 'Modèle natif 3 niveaux — hors gold : 20/20 (10 phrases, 20 questions, 0 recoupement) · cha'), 'adapter': (0, 'N1 neural adapter : 8/8 tests OK (sans GPU)')}
JSON: /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/mesures_280.json
  ```

### 🤖 Assistant

⏵ Vérification finale des tests, du diff et des mesures avec gpu-env

- **bash** `{"command": "python3 tools/tests/test_n1_neural_rsn.py; echo \"RC=$?\"; echo ---; ~/gpu-env/bin/python tools/tests/test_n1_neural_adapter.py; echo \"RC=$?\"; echo ---; python3 tools/tests/test_modele_natif_3_niveaux.py; echo \"RC=$?\"; python3 tools/tests/test_modele_natif_3_niveaux_holdout.py; echo … [97 caractères tronqués]`

  ```
OK compact : 3 allers-retours, 5 refus
OK corpus : mini-corpus, 6 jeux, lexical tenu, formats valides
OK questions/QA : 3 questions, construction QA
OK riche : 8 gabarits génèrent une phrase
OK naturel : exclusion 61 phrases, 4 jeux, format et longueur
OK réel : golds réels hors 61, format et longueur
N1 neural RSN : 6/6 tests (sans torch)
RC=0
---
OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch
OK repli checkpoint inexistant : classique, compteurs et contexte valides
OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash
OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide
OK repli sorties invalides : 7 cas + modèle indisponible, classique rendu
OK déterminisme et API : 2 encodages identiques, requête/décodeur/canonique délégués
OK intégration ModeleNatif3Niveaux(n1=...) : faux N1 20/20 + chaînes 3/3 ; adapter dégradé 20/20 ; défaut intact
OK lot : voies et replis par phrase, compteurs cohérents
N1 neural adapter : 8/8 tests OK (sans GPU)
RC=0
---
Modèle natif 3 niveaux : manifeste N1/N2/N3 valide ; 22/22 critères, N1 12/12 + questions 24/24 + variantes 72/72 + refus 6/6 + réel neutre 61/64, N2
… [158 caractères tronqués]
  ```

- **bash** `{"command": "git status --porcelain; echo ---; git diff --stat -- tools/modele_natif_3niveaux.py; echo ---; git diff -- tools/modele_natif_3niveaux.py; echo ---; ls -la work/n1-adapter/; echo ---; git diff --name-only -- docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md journal/ backlog/  … [84 caractères tronqués]`

  ```
M AGENTS.md
 M tools/interfaces/console.py
 M tools/interfaces/serveur.py
 M tools/modele_natif_3niveaux.py
 M tools/porte-n2.sh
 M tools/porte_n2.py
?? reports/palier1-critere-v4.json
?? reports/palier1-critere-v4.md
?? reports/rapport-i12-adaptateurs-fichiers.md
?? tools/interactions/adaptateur_fichiers.py
?? tools/interactions/adaptateur_ontowave.py
?? tools/interfaces/tls_extra.py
?? tools/n1_neural_adapter.py
?? tools/n1_neural_naturel.py
?? tools/tests/interactions/test_adaptateur_fichiers.py
?? tools/tests/interactions/test_adaptateur_ontowave.py
?? tools/tests/interactions/test_tls_extra.py
?? tools/tests/test_n1_neural_adapter.py
?? tools/tests/test_n1_neural_naturel.py
?? tools/tests/test_porte_n2.py
---
 tools/modele_natif_3niveaux.py | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)
---
diff --git a/tools/modele_natif_3niveaux.py b/tools/modele_natif_3niveaux.py
index 4c0818374..c16cdc5a8 100644
--- a/tools/modele_natif_3niveaux.py
+++ b/tools/modele_natif_3niveaux.py
@@ -503,8 +503,9 @@ class N3Pensee:
 class ModeleNatif3Niveaux:
     """Le modèle : N1 surface + N2 RSN à trois niveaux + N3 pensée sur RSN seule."""
 
-    def __init__(self) -> None:
-        se
… [604 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la synthèse des mesures et notification à l'agent parent

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md", "content": "# N1Neural — adaptateur q28 avec repli N1Surface (synthèse de mesures)\n\n## Fichiers\n\n- `tools/n1_neural_adapter.py` (créé) : `N1Neural`, `occurrences_depuis_compact`,\n  `construire_modele(ch … [3660 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "sed -i 's/test_n1_neural_adapteur.py.*nom exact : `test_n1_neural_adapter.py`/test_n1_neural_adapter.py/' work/n1-adapter/synthese.md; grep -n \"test_n1_neural\" work/n1-adapter/synthese.md", "description": "Fix test filename typo in synthesis"}`

  ```
7:- `tools/tests/test_n1_neural_adapter.py` (créé) : 8 tests sans GPU/torch.
52:- `python3 tools/tests/test_n1_neural_adapter.py) :
54:- `python3 tools/tests/test_n1_neural_rsn.py` : 6/6 (non modifié).
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md", "old_string": "- `python3 tools/tests/test_n1_neural_adapter.py) :\n  8/8 tests sans GPU, et 8/8 sous `~/gpu-env/bin/python`.", "new_string": "- `python3 tools/tests/test_n1_neural_adapter.py` : 8/8 tests sa … [48 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md": file changed since it was read — re-read the file, then retry
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "N1Neural (q28) + repli N1Surface intégré sans changer le défaut — terminé, aucun blocage.\n\nFICHIERS\n- créé tools/n1_neural_adapter.py : classe N1Neural(chemin_modele=None, device=\"cpu\", langue=\"fr\", max_octets=160, lot=16, degre … [4296 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md</path>
<type>file</type>
<content>
1: # N1Neural — adaptateur q28 avec repli N1Surface (synthèse de mesures)
2: 
3: ## Fichiers
4: 
5: - `tools/n1_neural_adapter.py` (créé) : `N1Neural`, `occurrences_depuis_compact`,
6:   `construire_modele(chemin_modele=None)`, CLI de démonstration.
7: - `tools/tests/test_n1_neural_adapter.py` (créé) : 8 tests sans GPU/torch.
8: - `tools/modele_natif_3niveaux.py` (modifié additivement) : `ModeleNatif3Niveaux(n1=None)`,
9:   défaut `N1Surface()` inchangé.
10: - `work/n1-adapter/mesurer.py`, `mesures_160.json`, `mesures_280.json`.
11: 
12: ## Dispositif
13: 
14: Checkpoint `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (141 935 400 paramètres),
15: GPU 0 (`CUDA_VISIBLE_DEVICES=0`), génération greedy `generer_greedy_lot` lot 16, chargement
16: paresseux (3,5 s), mode dégradé jamais atteint en mode réel. Les cibles des deux corpus sont
17: produites par `N1Surface` : le repli classique rend donc la référence par construction ; les
18: mesures « brut » et « neurale seule » isolent la qualité du neural.
19: 
20: ## Mesures (`max_octets=160`, défaut de l'adaptate
… [2961 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md", "old_string": "- `python3 tools/tests/test_n1_neural_adapter.py) :\n  8/8 tests sans GPU, et 8/8 sous `~/gpu-env/bin/python`.", "new_string": "- `python3 tools/tests/test_n1_neural_adapter.py` : 8/8 tests sa … [48 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n1-adapter/synthese.md has been updated successfully.
  ```

- **todo_write** `{"todos": [{"content": "Lire modele_natif_3niveaux.py et n1_neural_rsn.py (+ format occurrences/contexte)", "status": "completed"}, {"content": "Créer tools/n1_neural_adapter.py avec N1Neural et fallback robuste", "status": "completed"}, {"content": "Intégration additive n1=None dans ModeleNatif3Niv … [297 caractères tronqués]`

  ```
Updated todo list: 0 pending, 0 in progress, 6 completed.
  ```

### 🤖 Assistant

⏵ Synthèse finale de l'intégration N1Neural et des mesures

Mission terminée, aucun blocage. Résultat transmis à l'agent parent (`send_message`).

## Fichiers

- **Créé** `tools/n1_neural_adapter.py`
  - `N1Neural(chemin_modele=None, device="cpu", langue="fr", max_octets=160, lot=16, degre=0.5, classique=None)` : chargement paresseux, aucun import `torch` avant usage réel, mode dégradé explicite (`mode_degrade`, `raison_degrade`, `erreur_chargement`) si checkpoint absent/illisible.
  - API compatible `N1Surface` : `encoder_texte(texte, source_id="")` (`""` → `"s0"`), `requete_texte`, `decoder`, `lire_canonique`, `empreinte` ; plus `encoder_texte_neurale`, `encoder_textes_lot`, `statistiques`.
  - Repli classique sur sortie vide, erreur de génération, `lire_compact` en échec ou aucune prédication valide ; `derniere_voie`, `compteurs`, `journal`.
  - Occurrences neutres `{type, role, forme, cible}` triées/dédoublonnées, contexte valide `{texte, span:[0,len], langue, version:"n1-neural", source_id}`, degré borné.
  - Greedy via `generer_greedy_lot`.
  - `construire_modele(chemin_modele=None, device="cpu", n1=None, **kwargs)` : `None` → modèle par défaut inchangé, chemin fourni → adaptateur ; CLI de démo.
- **Modifié additivement** `tools/modele_natif_3niveaux.py` : `ModeleNatif3Niveaux(n1=None)`, défaut `N1Surface()` inchangé (+3 lignes).
- **Créé** `tools/tests/test_n1_neural_adapter.py` : 8 tests sans GPU.
- **Créé** `work/n1-adapter/{mesurer.py, mesures_160.json, mesures_280.json, synthese.md}`.

## Tests

- `test_modele_natif_3_niveaux.py` : **22/22 critères**, FONCTIONNEL.
- `test_modele_natif_3_niveaux_holdout.py` : **20/20** questions, **3/3** chaînes.
- `test_n1_neural_adapter.py` : **8/8** (python3 et `~/gpu-env/bin/python`).
- `test_n1_neural_rsn.py` : **6/6** (non modifié).

## Mesures (checkpoint `q28_nat_grand_continue_mix_16000.pt`, GPU 0)

À `max_octets=160` (défaut adaptateur) :
- **Réel 61** : voies **61 neurale / 0 classique**, parse **61/61**, exact **9/61**, F1 **0,4308**, contexte valide 153/153.
- **Naturel 30** : voies **28 neurale / 2 classique**, parse **28/30**, exact neurale seule **2/28**, exact effectif 4/30, F1 neurale seule **0,2887**, F1 brut **0,2800**, contexte valide 101/101. Les 2 replis viennent de sorties tronquées en milieu d'UTF-8 → `lire_compact` échoue → classique.
- **Test réel court** : 3 phrases GPU, voie neurale, ~0,9–1,1 s/phrase.

À `max_octets=280` : réel 61 = exact 9/61, parse 61/61, F1 0,4308 (identique à l'évaluation existante) ; naturel 30 = 30/30 neurale, parse 30/30, exact 2/30, F1 0,2718.

## Limites

- Les cibles des corpus étant produites par `N1Surface`, le repli classique rend la référence par construction : privilégier les colonnes « neurale seule » et « brut ».
- Qualité intrinsèque du neural sur texte naturel faible ; l'adaptateur sécurise le repli sans corriger q28.
- Span neuronal = texte entier `[0, len(texte)]`, valide pour N2/N3.
- Aucun fichier interdit touché, aucun git add/commit/push, aucun processus tué.

