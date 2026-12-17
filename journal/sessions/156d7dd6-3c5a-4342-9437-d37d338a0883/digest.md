# Session DSH — relecture

- identifiant : `156d7dd6-3c5a-4342-9437-d37d338a0883`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 08:45:24
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Journée du 2026-12-17, mission A301 : clôturer I09 (natif multi-surfaces) autant que possible SANS torch (absent), avec numpy. Tu écris UNIQUEMENT : `tools/interactions/natif_multisurface.py`, nouveaux `tools/interactions/drave_n0.py` (ou nom voisin), `tools/tests/interactions/test_i09_*.py`, `reports/rapport-i09-drave-n0.md`, `reports/i09-drave-n0.json`. Ne touche AUCUN autre fichier (surtout pas `docs/`, `journal/`, `en-cours`, `roadmap`, `AGENTS.md`, `work/`, `docs/pilotage/natif-plan.md`, `reports/README.md`, ni les fichiers de la session 5bfd42e1). Ne commit pas. Lis : `tools/interactions/natif_multisurface.py`, `tools/interactions/sondes.py`, `tools/interactions/corpus_interactions.py`, `tools/interactions/formats.py`, `tools/cas_usage/morpion.py`, `tools/porte-natif-multisurface.sh`, `reports/rapport-i09-natifs-multisurfaces.md`, `reports/rapport-i09b-drvm.md`, `reports/i09-natifs-multisurfaces.json`, `reports/i09-drvm.json`, `docs/pilotage/backlog/I09-natifs-multisurfaces.md`.

Objectif mesuré : passer d'un port « softmax de référence » à un vrai modèle entraîné **drave-n0** (numpy, déterministe, sans torch) et produire un A/B honnête avec contrôle négatif, puis décider (gain mesuré ou négatif écrit). Exigences :
1. Implémente dans `drave_n0.py` un vrai classifieur neuronal numpy (MLP 1 couche cachée ReLU/tanh + softmax, init seedée, descente de gradient/Adam déterministe, early stop sur dev, régularisation simple) + éventuellement sauvegarde/rechargement déterministe des poids (JSON ou npz) ; pas de dépendance externe autre que numpy.
2. Ports N1 (surface→format, 6 formats), N2 (corps→classe/format, φ(RSN) fitté sur le corps seul), N3 (état→coup morpion, 4 actions/capacités ou selon corpus) : entraîne sur split train/dev/test **disjoint** (graine fixée, écrire les tailles), évalue exactitude/recall, φ invariant au format, déterminisme/rejeu (2 entraînements/mêmes prédictions), refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE` et sortie neuronale jamais exécutée sans vérification.
3. Contrôles négatifs : poids/étiquettes aléatoires (permutation des labels), unigramme, corpus permuté/mélangé → le score doit chuter au hasard ; entraînement/test sur le même contenu interdit (vérifier split disjoint) ; porte `porte-natif-multisurface.sh` doit rester verte (vérifier ce qu'elle exige).
4. Évaluation DRVM réelle (`work/n2h/base-propre.drvm` + `drave-core/target/release/drave --drvm-forward`, READ-ONLY) étendue : au moins les 6 formats et une tâche d'action en split tenu à l'écart (adapter le nombre d'appels pour que la porte reste < ~3 min ; cache déjà présent) ; garder `MOTEUR_DRVM_ABSENT` si binaire/modèle absent. Compare classique vs tête numpy-softmax/MLP sur les mêmes exemples, rapporte le négatif ou le gain, sans maquiller.
5. Intègre au `mesurer()` existant (garder compatibilité des clés JSON/porte, ajouter section `drave_n0` + `ab` étendu ; ne casse pas `test_natif_multisurface` ou tests existants). Écris `reports/i09-drave-n0.json` (JSON strict, sans NaN) et `reports/rapport-i09-drave-n0.md` (chiffres, dispositif, contrôle négatif, ce qui pourrait être faux, limites : torch absent, tête hors DRVM, B13/T15 absent). Ajoute des tests dédiés rapides (<10 s) `tools/tests/interactions/test_i09_*.py`.
6. Vérifie : `bash tools/porte-natif-multisurface.sh`, `python3 -m unittest tools.tests.interactions.test_i09_*` (ou pattern), et les tests interactions liés (`test_*natif*`, `test_proprietes_core` si utile). Rends un compte rendu concis (≤12 lignes) : fichiers créés, résultats A/B chiffrés (classique vs drave-n0 vs DRVM), contrôles négatifs, tests/porte/temps, blocages nommés, écarts. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture des fichiers I09 et de l'état du dépôt

- **bash** `{"command": "git status --short && git branch --show-current && git log -1 --oneline", "description": "Check git status and branch", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
s/v7
d29959e32 Programme I — clôture : synthèse vague 2 corrigée (A13–A298, latences A259 dernier run, attributions A23/A62/A91/A123/A146), état 16 h 45
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/cas_usage/morpion.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-natif-multisurface.sh"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09-natifs-multisurfaces.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09b-drvm.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i09-natifs-multisurfaces.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i09-drvm.json"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I09-natifs-multisurfaces.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """natif_multisurface.py — I09 (partiel) : ports typés N1/N2/N3 et banc A/B.
3: 
4: Le contrat des ports est posé : chaque port a un **domaine `D`** déclaré, un état
5: `entraine` (sinon `PORT_NON_ENTRAINE`), et opère sur la **RSN** (jamais la surface pour N2/N3).
6: Le banc A/B compare, sur le même corpus tenu à l'écart, un **classique** (détecteur de format,
7: Naive Bayes de classe, minimax exact) à un **port neuronal de référence** (softmax linéaire
8: numpy, déterministe, entraîné par descente de gradient). Règle : le neuronal ne remplace le
9: classique que s'il **bat** ; sinon le négatif est écrit et le classique reste.
10: 
11: **Limite nommée** : le modèle natif `drave-n0` n'est pas entraîné ici (`torch` absent de la
12: machine) ; ce banc mesure le **contrat des ports et l'A/B** avec un port de référence numpy.
13: Le port natif réel (N1 par format, N2 plongement, N3 politique) reste à brancher quand un
14: modèle natif et un corpus/gold seront disponibles. Fiche :
15: [`I09-natifs-multisurfaces.md`](../../docs/pilo
… [28698 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/sondes.py</path>
<type>file</type>
<content>
1: """sondes.py — les sondes déterministes du programme I (neutralité et informativité).
2: 
3: Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
4: de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :
5: 
6: - **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
7:   **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
8: - **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
9:   **réussir** — sinon le corps a détruit le sens.
10: 
11: Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
12: et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
13: d'un document.
14: """
15: from __future__ import annotations
16: 
17: import math
18: import re
19: import unicodedata
20: from typing import Callable, Iterable
21: 
22: _MOT = re.compile(r"[a-z0-9_]+")
23: 
24: 
25: def mots_texte(texte: str) -> list[str]:
26:     """Tonalise simplement :
… [3302 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """corpus_interactions.py — I07 : corpus multi-formats/actions et sondes de neutralité.
3: 
4: Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats
5: (`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,
6: `requete-http`, `evenement-ui`), des paires équivalentes et des paires négatives. Les sondes
7: sont des Naïve Bayes déterministes (`sondes.py`) sur des features du **corps** ; le découpage
8: est **par document** (8 train / 4 test) pour ne pas mesurer la mémorisation.
9: 
10: - **sonde de format** (corps → format) : doit être au **hasard** ;
11: - **sonde de classe** (corps → classe lexicale) : doit **réussir** ;
12: - **contrôles négatifs** : étiquettes de classe inversées → la sonde de classe chute ;
13:   format injecté dans le corps → la sonde de format réussit (le contrôle attrape la fuite).
14: Fiche : [`I07-corpus-sondes.md`](../../docs/pilotage/backlog/I07-corpus-sondes.md).
15: 
16: Usage :
17:   python3 -m tools.interactions.corpus_interaction
… [19837 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/formats.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.
3: 
4: Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
5: relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
6: `console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
7: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
8: fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).
9: 
10: Usage :
11:   python3 -m tools.interactions.formats --porte
12:   python3 -m tools.interactions.formats --mesure reports/i01-formats.json
13:   python3 -m tools.interactions.formats --demo
14: """
15: from __future__ import annotations
16: 
17: import argparse
18: import csv
19: import html as _html
20: import io
21: import json
22: import pathlib
23: import sys
24: import xml.etree.ElementTree as ET
25: from html.parser import HTMLParser
26: from typing import Any
27: 
28: RACINE = pathlib.Path(__file__
… [40425 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/cas_usage/morpion.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """morpion.py — I11 : la façade du morpion (codec, règles et minimax existants).
3: 
4: Le noyau réutilise `tools/jeux/codecs/morpion.py`, `tools/jeux/regles/morpion.py` et
5: `tools/jeux/pensee.py` : surface → RSN-jeu, validation des règles, minimax exact mémoïsé.
6: L'état est **stateless** : le client porte l'état RSN et le serveur le revalide à chaque coup.
7: Fiche : [`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).
8: 
9: Usage :
10:   python3 -m tools.cas_usage.morpion --demo
11: """
12: from __future__ import annotations
13: 
14: import argparse
15: import json
16: import pathlib
17: import random
18: import sys
19: from typing import Any
20: 
21: RACINE = pathlib.Path(__file__).resolve().parents[2]
22: if str(RACINE) not in sys.path:
23:     sys.path.insert(0, str(RACINE))
24: 
25: from tools.interactions.commun import Refus, valide_corps  # noqa: E402
26: from tools.jeux import pensee as P  # noqa: E402
27: from tools.jeux.codecs.morpion import CodecMorpion  # noqa: E402
28: from tools.jeux.regle
… [8854 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-natif-multisurface.sh</path>
<type>file</type>
<content>
1: #!/bin/bash
2: # porte-natif-multisurface.sh — I09 (partiel) : ports typés N1/N2/N3, domaine D, banc A/B.
3: #
4: # Ce qu'elle vérifie : les ports refusent hors domaine ou non entraînés ; φ(RSN) est invariant
5: # au format ; l'A/B est mesuré sur trois tâches (N1 format, N2 classe, N3 politique) et un
6: # verdict est écrit pour chacune ; drave-n0 n'est pas déclaré entraîné sans mesure.
7: set -u
8: cd "$(dirname "$0")/.."
9: echo "=== PORTE I09 — NATIF MULTI-SURFACES (A/B) ==="
10: python3 -m unittest tools.tests.interactions.test_natif_multisurface >/tmp/porte-natif-tests.log 2>&1
11: if [ $? -ne 0 ]; then
12:   echo "  ❌ tests en échec (voir /tmp/porte-natif-tests.log)"
13:   tail -20 /tmp/porte-natif-tests.log
14:   exit 1
15: fi
16: echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-natif-tests.log | head -1)"
17: python3 -m tools.interactions.natif_multisurface --porte
18: CODE=$?
19: [ "$CODE" = 0 ] && echo "✅ porte natif multi-surfaces verte (partielle)" || echo "❌ porte natif multi-surfaces ROUGE (code $CODE)"
20: exit "$CODE"

(End of file - 
… [26 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09-natifs-multisurfaces.md</path>
<type>file</type>
<content>
1: # I09 — Ports natifs multi-surfaces (partiel) : A/B négatif écrit, classique conservé, φ invariant 12/12
2: 
3: > **Ligne de roadmap** : I3.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **contrat des ports
4: > et banc A/B livrés ; négatif écrit** — sur trois tâches, le **classique** reste :
5: > N1 format **1,0 vs 1,0** (égalité), N2 classe **1,0 vs 1,0** (égalité), N3 politique
6: > **1,0 vs 0,4** (le neuronal perd) ; **φ(RSN) invariant au format 12/12** ; **4/4** refus de
7: > port (non entraîné / hors domaine `D`). **`drave-n0` n'est pas entraîné ici** (`torch`
8: > absent de la machine) : le port neuronal est une **référence numpy** (softmax linéaire) qui
9: > sert à mesurer l'A/B, pas à remplacer le natif.
10: >
11: > **Dispositif** : CPU seul, numpy (déjà dans le dépôt), aucun GPU ; module
12: > [`natif_multisurface.py`](../tools/interactions/natif_multisurface.py), tests
13: > [`test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py),
14: > porte [`porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.s
… [4314 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-i09b-drvm.md</path>
<type>file</type>
<content>
1: # I09b (A2) — DRVM réel en features : A/B négatif (classique 1,0 vs 0,3333 / 0,5 / 0,5)
2: 
3: > **Ligne de roadmap** : I3.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **le modèle natif
4: > DRVM réel est branché dans le banc A/B ; le classique reste** — modèle
5: > `work/n2h/base-propre.drvm` (**19 blocs, 126 tenseurs, 47 259 392 o**) lu par le binaire Rust
6: > `drave-core/target/release/drave` en mode `--drvm-forward` (top-5 logits) : **20 appels** ;
7: > N1 format **classique 1,0 vs DRVM 0,3333** (6 test), N2 classe **1,0 vs 0,5** (2 test),
8: > N3 politique **1,0 vs 0,5** (2 test) → **négatif écrit, classique conservé** ; φ invariant au
9: > format **2/2**.
10: >
11: > **Dispositif** : CPU seul, sans `torch`, sans GPU, sans réseau ; port
12: > [`PortDRVM`](../tools/interactions/natif_multisurface.py), mesure
13: > [`i09-drvm.json`](i09-drvm.json), test
14: > [`test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py), porte
15: > [`porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh). Contexte :
16: > [`rapport-i09-n
… [6707 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i09-natifs-multisurfaces.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.natifs_multisurfaces",
3:  "version": 1,
4:  "port_natif_reel": {
5:   "modele": "drave-n0 (DRVM)",
6:   "entraine": false,
7:   "modele_pretrained": true,
8:   "tete": "softmax numpy sur top-5 logits (hors DRVM)",
9:   "raison": "torch absent ; DRVM utilisée en extraction de caractéristiques"
10:  },
11:  "drvm": {
12:   "disponible": true,
13:   "binaire": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/target/release/drave",
14:   "modele": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2h/base-propre.drvm",
15:   "inspect": {
16:    "version": 0,
17:    "blocs": 19,
18:    "tenseurs": 126,
19:    "payload_octets": 47259392
20:   },
21:   "blocage": null,
22:   "appels": 20,
23:   "ab": [
24:    {
25:     "tache": "N1 format — DRVM réel (features top-5)",
26:     "n": 6,
27:     "classique": 1.0,
28:     "neuronal": 0.3333,
29:     "gagnant": "classique",
30:     "verdict": "négatif écrit : le classique reste"
31:    },
32:    {
33:     "tache": "N2 classe — DRVM réel (features top-5)",
34:     "n": 2,
… [5468 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/i09-drvm.json</path>
<type>file</type>
<content>
1: {
2:  "schema": "drave.mesure.natifs_multisurfaces",
3:  "version": 1,
4:  "port_natif_reel": {
5:   "modele": "drave-n0 (DRVM)",
6:   "entraine": false,
7:   "modele_pretrained": true,
8:   "tete": "softmax numpy sur top-5 logits (hors DRVM)",
9:   "raison": "torch absent ; DRVM utilisée en extraction de caractéristiques"
10:  },
11:  "drvm": {
12:   "disponible": true,
13:   "binaire": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/target/release/drave",
14:   "modele": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2h/base-propre.drvm",
15:   "inspect": {
16:    "version": 0,
17:    "blocs": 19,
18:    "tenseurs": 126,
19:    "payload_octets": 47259392
20:   },
21:   "blocage": null,
22:   "appels": 20,
23:   "ab": [
24:    {
25:     "tache": "N1 format — DRVM réel (features top-5)",
26:     "n": 6,
27:     "classique": 1.0,
28:     "neuronal": 0.3333,
29:     "gagnant": "classique",
30:     "verdict": "négatif écrit : le classique reste"
31:    },
32:    {
33:     "tache": "N2 classe — DRVM réel (features top-5)",
34:     "n": 2,
35:     "classi
… [5452 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/I09-natifs-multisurfaces.md</path>
<type>file</type>
<content>
1: # I09 — Ports natifs multi-surfaces et A/B classique contre neuronal
2: 
3: > **Statut** : partiel · **Priorité** : P2 · **Programme** : I · **Dépend de** : I07, I08, N1
4: > **Ligne de roadmap** : I3.1 · **Résultats** : [`rapport-i09-natifs-multisurfaces.md`](../../../reports/rapport-i09-natifs-multisurfaces.md) — ports N1/N2/N3 et A/B négatif (classique 1,0 vs 1,0/1,0/0,4), φ 12/12, refus 4/4 ; **A2** [`rapport-i09b-drvm.md`](../../../reports/rapport-i09b-drvm.md) — DRVM réel (19 blocs, 126 tenseurs) en extraction top-5 logits : classique 1,0 vs DRVM 0,3333/0,5/0,5, négatif écrit, φ 2/2 ; tête hors DRVM, `torch` absent ; **A18** trois modèles DRVM comparés (n2h/n2k/n2j) : aucun ne bat le classique (N1 0,3333/0,1667/0,3333 ; N2 0,5/1,0/0,5 ; N3 0,5/0,5/1,0)
5: > **Résumé** : Étendre le modèle natif à plusieurs surfaces et actions par des ports typés (N1 par format, N2 plongement RSN, N3 politique d'action) et ne le garder que s'il bat le classique sur son domaine.
6: > **Glossaire** : [RSN](../../theorie/glossaire/entrees/representation-sema
… [5122 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des tests existants et de l'environnement DRVM/numpy

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/drvm_modeles.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_natif_multisurface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
3: from __future__ import annotations
4: 
5: import pathlib
6: import sys
7: import unittest
8: 
9: RACINE = pathlib.Path(__file__).resolve().parents[3]
10: if str(RACINE) not in sys.path:
11:     sys.path.insert(0, str(RACINE))
12: 
13: from tools.interactions import natif_multisurface as N  # noqa: E402
14: 
15: 
16: class TestNatifMultisurface(unittest.TestCase):
17:     def test_ports_et_domaine(self):
18:         corps = {"type": "document", "titre": "x", "paragraphes": [], "liste": []}
19:         p = N.PortN2(["classe-a", "classe-b"]).entrainer([corps], ["classe-a"])
20:         self.assertEqual(p.phi(corps), p.phi(corps))
21:         with self.assertRaises(N.Refus) as ctx:
22:             N.PortN2(["classe-a"]).predire({"type": "document"})
23:         self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
24:         with self.assertRaises(N.Refus) as ctx2:
25:             p.predire({"type": "document"}, tache="autre")
26
… [2085 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/drvm_modeles.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """drvm_modeles.py — A18 : comparaison de plusieurs modèles DRVM réels en features top-5.
3: 
4: Réutilise `PortDRVM` (binaire Rust `--drvm-forward`, top-5 logits) et le banc A/B de I09 ; pour
5: chaque modèle DRVM présent dans `work/`, mesure N1 format, N2 classe, N3 politique contre les
6: classiques (détecteur de format, Naïve Bayes, minimax exact) sur de petits corpus déterministes.
7: Négatif attendu : aucune tête n'est entraînée dans le DRVM ; le classique reste. Ajoute des
8: contrôles négatifs (modèle absent → blocage nommé ; égalité → classique ; φ invariant).
9: """
10: from __future__ import annotations
11: 
12: import argparse
13: import json
14: import pathlib
15: import sys
16: 
17: RACINE = pathlib.Path(__file__).resolve().parents[2]
18: if str(RACINE) not in sys.path:
19:     sys.path.insert(0, str(RACINE))
20: 
21: from tools.interactions import natif_multisurface as N  # noqa: E402
22: from tools.interactions import formats as F  # noqa: E402
23: from tools.interactions.corpus_interactions import documents_formats
… [5870 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/actions.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """actions.py — I02 : `RSN-action`, registre de capacités et codecs d'action.
3: 
4: Une action est une **opération typée** : un corps `{domaine, nature, verbe, cible, parametres}`
5: (sans flottant), plus l'enveloppe de sa **capacité** (préconditions, effets, permissions,
6: confirmation, idempotence, annulation, statut, trace). Trois surfaces pilotes : commande
7: console, requête HTTP, événement UI. Le contrat est dans
8: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.2 et la
9: fiche [`I02-actions.md`](../../docs/pilotage/backlog/I02-actions.md).
10: 
11: Usage :
12:   python3 -m tools.interactions.actions --porte
13:   python3 -m tools.interactions.actions --mesure reports/i02-actions.json
14:   python3 -m tools.interactions.actions --demo
15: """
16: from __future__ import annotations
17: 
18: import argparse
19: import json
20: import pathlib
21: import re
22: import shlex
23: import sys
24: import unicodedata
25: from typing import Any
26: 
27: RACINE = pathlib.Path(__file__).resolve().p
… [25223 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/commun.py</path>
<type>file</type>
<content>
1: """commun.py — le socle partagé des modules du programme I.
2: 
3: Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
4: un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
5: empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
6: """
7: from __future__ import annotations
8: 
9: import hashlib
10: import json
11: from typing import Any
12: 
13: TYPES_CORPS = (type(None), bool, int, str, list, dict)
14: SCHEMA_FORMAT = "drave.format"
15: SCHEMA_FORMATS = "drave.formats"
16: VERSION_FORMAT = 1
17: 
18: 
19: class Refus(Exception):
20:     """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""
21: 
22:     def __init__(self, code: str, message: str = "") -> None:
23:         self.code = str(code)
24:         self.message = message or self.code
25:         super().__init__(f"{self.code}: {self.message}")
26: 
27:     def vers_dict(self) -> dict:
28:         return {"code": self.code, "message": self.message}
29: 
30: 
31: de
… [3786 caractères tronqués]
  ```

- **bash** `{"command": "ls -la drave-core/target/release/drave work/n2h/base-propre.drvm 2>&1; python3 -c \"import numpy; print('numpy', numpy.__version__)\"; python3 -c \"import torch\" 2>&1 | head -2; ls tools/tests/interactions/ | grep -i -E 'i09|natif|drvm'; ls tools/interactions/ | grep -i -E 'drave|natif … [129 caractères tronqués]`

  ```
-rwxr-xr-x. 2 stephane stephane  3415048 15 déc 11:14 drave-core/target/release/drave
-rw-r--r--. 1 stephane stephane 47278428 31 oct 22:35 work/n2h/base-propre.drvm
numpy 2.5.3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
test_drvm_erreurs.py
test_drvm_modeles.py
test_natif_multisurface.py
drvm_modeles.py
natif_multisurface.py
jeu 17 déc 2026 08:45:44 EST
  ```

### 🤖 Assistant

⏵ Recherche des références I09 et lecture des tests voisins

- **bash** `{"command": "grep -rn \"natif_multisurface\\|drave_n0\\|i09\" tools/tests tools --include=\"*.py\" | head -60; echo \"---\"; ls tools/tests/interactions/ | head -80", "description": "Search references to I09 across tests", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/tests/interactions/test_natif_multisurface.py:2:"""test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
tools/tests/interactions/test_natif_multisurface.py:13:from tools.interactions import natif_multisurface as N  # noqa: E402
tools/tests/interactions/test_drvm_erreurs.py:17:from tools.interactions import natif_multisurface as N  # noqa: E402
tools/tests/interactions/test_paquet_programme_i.py:68:    "natif_multisurface",
tools/tests/interactions/test_reports_json_valides.py:32:    "rapport-i09*.json",
tools/tests/interactions/test_natif_multisurface.py:2:"""test_natif_multisurface.py — I09 (partiel) : ports N1/N2/N3, domaine D, A/B."""
tools/tests/interactions/test_natif_multisurface.py:13:from tools.interactions import natif_multisurface as N  # noqa: E402
tools/tests/interactions/test_drvm_erreurs.py:17:from tools.interactions import natif_multisurface as N  # noqa: E402
tools/tests/interactions/test_paquet_programme_i.py:68:    "natif_multisurface",
tools/tests/interactions/test_reports_json_valides.py:32:    "rapport-i09*.json",
tools/interactions/natif_multisurface.py:2:"""natif_multisurface.py — I09 (partiel) : ports typés N1/N2/N3 et banc A
… [2316 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_drvm_erreurs.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_drvm_modeles.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_drvm_erreurs.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_drvm_erreurs.py — A54 : robustesse du port DRVM (absent/erreur/timeout/illisible/cache)."""
3: from __future__ import annotations
4: 
5: import os
6: import pathlib
7: import stat
8: import sys
9: import tempfile
10: import textwrap
11: import unittest
12: 
13: RACINE = pathlib.Path(__file__).resolve().parents[3]
14: if str(RACINE) not in sys.path:
15:     sys.path.insert(0, str(RACINE))
16: 
17: from tools.interactions import natif_multisurface as N  # noqa: E402
18: from tools.interactions.commun import Refus  # noqa: E402
19: 
20: 
21: class TestDrvmErreurs(unittest.TestCase):
22:     def _script(self, dossier: pathlib.Path, nom: str, contenu: str) -> pathlib.Path:
23:         p = dossier / nom
24:         p.write_text("#!/usr/bin/env python3\n" + textwrap.dedent(contenu), encoding="utf-8")
25:         p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
26:         return p
27: 
28:     def test_absent(self):
29:         with tempfile.TemporaryDirectory() as d:
30:             port = N.PortD
… [3249 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_drvm_modeles.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_drvm_modeles.py — A74 : comparateur DRVM multi-modèles (absent + modèle factice)."""
3: from __future__ import annotations
4: 
5: import pathlib
6: import sys
7: import unittest
8: 
9: RACINE = pathlib.Path(__file__).resolve().parents[3]
10: if str(RACINE) not in sys.path:
11:     sys.path.insert(0, str(RACINE))
12: 
13: from tools.interactions import drvm_modeles as D  # noqa: E402
14: 
15: 
16: class TestDrvmModeles(unittest.TestCase):
17:     def test_modele_absent(self):
18:         m = D.mesurer_modeles(["work/absent-inexistant.drvm"])
19:         self.assertEqual(len(m["modeles"]), 1)
20:         e = m["modeles"][0]
21:         self.assertFalse(e["disponible"])
22:         self.assertEqual(e["blocage"], "MODELE_DRVM_ABSENT")
23:         self.assertTrue(m["controles"]["aucun_ne_bat_classique"])
24:         self.assertTrue(m["controles"]["blocages_nommes"])
25: 
26:     def test_modele_absent_deterministe(self):
27:         a = D.mesurer_modeles(["work/absent-inexistant.drvm"])
28:         b = D.mesurer_model
… [318 caractères tronqués]
  ```

- **bash** `{"command": "./drave-core/target/release/drave --help 2>&1 | head -60", "description": "Inspect drave CLI options", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
thread 'main' (589314) panicked at src/main.rs:827:35:
ouverture du GGUF: Os { code: 2, kind: NotFound, message: "No such file or directory" }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
  ```

### 🤖 Assistant

⏵ Lecture des contraintes de validité JSON et paquet programme I

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_paquet_programme_i.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_reports_json_valides.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_paquet_programme_i.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_paquet_programme_i.py — A127 : le paquet du programme I est complet et cohérent.
3: 
4: Test statique, sans construction de roue, sans réseau, sans pip :
5: 
6: - `pyproject.toml` (lu via `tomllib`) déclare les paquets `tools.interactions`,
7:   `tools.interfaces`, `tools.cas_usage` et les données JSON / `vues/*` ;
8: - les données du programme I (`formats.json`, `capacites.json`, `modules.json`,
9:   `dictionnaire.json`) existent, sont du JSON valide et respectent leurs schémas et
10:   compteurs (6 formats, 3 capacités, 9 modules, 29 structures / 8 contenus) ; les
11:   vues (`index.html`, `app.js`, `style.css`) existent et sont non vides ;
12: - les modules Python attendus existent et s'importent ;
13: - `commandes.COMMANDES` a 34 commandes callables ; `formats_ids()` = 6, `M.ids()` = 9,
14:   `A.capacites_ids()` = 3 ;
15: - tous les schémas `tools/schemas/drave-*.json` se chargent ; les nouveaux schémas du
16:   programme I (`drave-session-v1.json`, `drave-promotion-v1.json`, et tout schéma
17:   `drave
… [20767 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_reports_json_valides.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_reports_json_valides.py — A241 : santé des JSON de résultats du dépôt.
3: 
4: Vérifie sans réécrire les fichiers que :
5: - tous les `reports/*.json` sont du JSON strict, objets ou listes, sans NaN/Infinity,
6:   sauf 3 fichiers hérités hors programme I explicitement listés (`NAN_CONNUS`) ;
7: - les JSON du programme I présents sont non vides, déterministes et portent une clé de mesure ;
8: - `verifier_json` détecte un JSON cassé ou scalaire nu et accepte un JSON valide.
9: """
10: from __future__ import annotations
11: 
12: import json
13: import pathlib
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: # 3 résultats hérités hors programme I contiennent des NaN non standard (constat A241) :
20: NAN_CONNUS = {
21:     "atomes-prediction-mesures.json",
22:     "atomes-prediction.json",
23:     "ecart-natif-nipada.json",
24: }
25: 
26: # Fichiers et motifs du programme I attendus dans reports/.
27: ATTENDUS_PROGRAMME_I = (
28:     "rappo
… [5459 caractères tronqués]
  ```

- **bash** `{"command": "time ./drave-core/target/release/drave --drvm-forward work/n2h/base-propre.drvm \"TITRE: Document 0 alpha\" 2>&1 | head -20", "description": "Time one DRVM forward call", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
DRVM natif · prompt "TITRE: Document 0 alpha" · 23 octets
  octet  98 'b' · logit 6.9008
  octet  32 ' ' · logit 5.7564
  octet 101 'e' · logit 4.6588
  octet 110 'n' · logit 4.6520
  octet 195 'Ã' · logit 4.2060
[stderr]

real	0m0,309s
user	0m0,269s
sys	0m0,042s
  ```

### 🤖 Assistant

⏵ Test rapide des features de format et latence DRVM

- **bash** `{"command": "python3 - <<'PY'\nimport time, subprocess, pathlib, sys\nsys.path.insert(0, '.')\nfrom tools.interactions import formats as F\nfrom tools.interactions.corpus_interactions import documents_formats\nfrom tools.interactions.sondes import features_texte\nfrom tools.interactions import natif … [1128 caractères tronqués]`

  ```
softmax 6 formats acc: 24 / 24
Counter({('console-texte', 'console-texte'): 4, ('html', 'html'): 4, ('json-rsn', 'json-rsn'): 4, ('markdown', 'markdown'): 4, ('xml', 'xml'): 4, ('csv', 'csv'): 4})
5 drvm calls: 0.99 s
  ```

### 🤖 Assistant

⏵ Exploration du corpus morpion et des capacités d'action

- **bash** `{"command": "cat tools/interactions/capacites.json; python3 - <<'PY'\nimport sys, time, random\nsys.path.insert(0,'.')\nfrom tools.cas_usage import morpion as MO\nfrom tools.interactions.commun import empreinte\n\ndef gen(target=500):\n    rng = random.Random(3)\n    vus = set(); buckets = {}\n    n … [1067 caractères tronqués]`

  ```
{
 "schema": "drave.capacites",
 "version": 1,
 "capacites": [
  {
   "id": "morpion.jouer",
   "domaine": "morpion",
   "verbe": "jouer",
   "synonymes": ["placer", "coup", "play", "joue"],
   "cible": "^case:[0-8]$",
   "parametres": {},
   "preconditions": [
    {"code": "partie_en_cours", "description": "la partie n'est pas terminée"},
    {"code": "case_vide", "description": "la case cible est vide"}
   ],
   "effets": [
    {"code": "pose_symbole", "verifiable": true}
   ],
   "permissions": ["partie.jouer"],
   "confirmation": false,
   "idempotente": false,
   "annulable": true
  },
  {
   "id": "maths.calculer",
   "domaine": "maths",
   "verbe": "calculer",
   "synonymes": ["evaluer", "compute", "calc"],
   "cible": "^formule:.+$",
   "parametres": {},
   "preconditions": [
    {"code": "formule_valide", "description": "la formule est dans le sous-ensemble LaTeX lu"}
   ],
   "effets": [
    {"code": "resultat_calcule", "verifiable": true}
   ],
   "permissions": ["maths.calculer"],
   "confirmation": false,
   "idempotente": true,
   "annulable": false
  },
  {
   "id": "traduction.traduire",
   "domaine": "traduction",
   "verbe": "traduire",
   "synonymes": ["translate
… [2011 caractères tronqués]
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

⏵ Inspection de la structure d'état morpion et test des buckets

- **bash** `{"command": "python3 - <<'PY'\nimport sys, time, random, json, hashlib\nsys.path.insert(0,'.')\nfrom tools.cas_usage import morpion as MO\n\ndef fp(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()).hexdigest()\n\ndef gen(target=500):\n    rng … [1268 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1416]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_kill** `{"job_id": "bash-1416", "reason": "Exploration trop lente"}`

  ```
requested cancellation of job bash-1416
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, time, random, json, hashlib\nsys.path.insert(0,'.')\nfrom tools.cas_usage import morpion as MO\n\ndef fp(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()).hexdigest()\n\ndef gen(target=400):\n    rng … [1273 caractères tronqués]`

  ```
time 21.46 essais 889 total 400
{0: 149, 1: 53, 2: 57, 3: 24, 4: 55, 5: 12, 6: 24, 7: 10, 8: 16}
exemple etat {"jeu": "morpion", "nature": "etat", "corps": {"cases": [null, null, "O", null, null, null, null, null, "X"], "taille": 3, "trait": "X"}, "annotation": {"langue": "notation", "format": "grille", "confiance": 1.0, "ambiguites": [], "surface": "..O/.../..X", "niveau": 4}, "empreinte": "c0a778277c66b4f
  ```

### 🤖 Assistant

⏵ Optimisation du corpus morpion (états profonds, minimax court)

- **bash** `{"command": "python3 - <<'PY'\nimport sys, time, random, json, hashlib\nsys.path.insert(0,'.')\nfrom tools.cas_usage import morpion as MO\n\ndef fp(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()).hexdigest()\n\ndef gen(target=400, mini=4, m … [1278 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1423]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_kill** `{"job_id": "bash-1423", "reason": "Benchmark trop lent"}`

  ```
requested cancellation of job bash-1423
  ```

- **bash** `{"command": "sed -n '1,180p' tools/jeux/pensee.py; echo ---; time python3 - <<'PY'\nimport sys, time\nsys.path.insert(0,'.')\nfrom tools.interactions import natif_multisurface as N\nt=time.time(); p=N._positions_morpion(40, seed=3); print(len(p), round(time.time()-t,2))\nPY", "description": "Inspect … [115 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""pensee.py — l'étage 2 : décider sur la RSN, jamais sur la surface.

Ce module est la **logique de la pensée** des jeux. Il reçoit une RSN d'état
(produite par l'étage 1), la convertit en état interne, cherche, et rend une RSN
d'action. Il ne lit **aucune** chaîne de surface : c'est le contrat qui rend
mesurable l'invariance (« la même position écrite de cinq façons donne le même
coup »).

Cinq logiques, une par jeu :
- **morpion** : minimax exact (le jeu est résolu, la valeur de la position vide
  est 0) ;
- **échecs** : négamax alpha-bêta, approfondissement itératif, table de
  transposition, ordre des coups (prises, promotions), budget de temps ;
- **dames** : négamax alpha-bêta, prises d'abord, budget de temps ;
- **go** : MCTS (UCT), playouts aléatoires, budget de playouts — le go est le
  jeu où la recherche exhaustive est hors de portée ;
- **cartes** : politique (fournir, ne pas surjouer le partenaire, gagner au plus
  bas), parce que l'information est imparfaite.

Toutes les décisions sont **déterministes** à graine et budget fixés : la
mesure peut donc être rejouée.
"""
from __future__ import annotations

import math
import random
import time
from
… [5115 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def resous\\|memo\\|cache\\|def coups_legaux\\|def applique\\|def etat_initial\" -n tools/jeux/regles/morpion.py | head -40; sed -n '1,120p' tools/jeux/regles/morpion.py", "description": "Inspect morpion rules and minimax memoization", "workdir": "/home/stephane/Data13TB/steph … [20 caractères tronqués]`

  ```
11:from functools import lru_cache
22:def etat_initial(trait: str = "X") -> RSN:
62:def coups_legaux(rsn: RSN) -> list[RSN]:
86:def applique(rsn: RSN, coup: RSN) -> RSN:
98:def applique_indice(rsn: RSN, i: int) -> RSN:
159:def resous(rsn: RSN) -> tuple[float, int | None]:
162:    @lru_cache(maxsize=None)
#!/usr/bin/env python3
"""regles.morpion — le morpion 3×3 : règles, terminalité, utilité.

Le morpion est le **témoin** de l'étage 2 : il est petit, résolu, et sa valeur
minimax est connue (0, nulle, depuis la position vide). Il sert donc de
référence exacte à la recherche : si le minimax ne rend pas 0, c'est le moteur
de recherche qui est faux, pas le jeu.
"""
from __future__ import annotations

from functools import lru_cache
from typing import Iterable

from ..rsn import Annotation, RSN

N = 3
LIGNES = ((0, 1, 2), (3, 4, 5), (6, 7, 8),
          (0, 3, 6), (1, 4, 7), (2, 5, 8),
          (0, 4, 8), (2, 4, 6))


def etat_initial(trait: str = "X") -> RSN:
    return RSN("morpion", "etat", {"taille": N, "cases": [None] * 9, "trait": trait},
               Annotation(langue="notation", format="canonique", surface=""))


def cases(rsn: RSN) -> list[str | None]:
    return list(rsn.co
… [2639 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '150,220p' tools/jeux/regles/morpion.py", "description": "Read resous memoization", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
continue
        for i, v in enumerate(c):
            if v is None:
                cc = list(c)
                cc[i] = t
                pile.append((tuple(cc), "O" if t == "X" else "X"))
    return sorted(vus, key=repr)


def resous(rsn: RSN) -> tuple[float, int | None]:
    """La valeur minimax exacte et le meilleur coup (mémoïsé)."""

    @lru_cache(maxsize=None)
    def valeur(c: tuple, t: str) -> float:
        r = RSN("morpion", "etat", {"taille": N, "cases": list(c), "trait": t})
        if terminal(r):
            if resultat(r) == "N":
                return 0.0
            return -1.0 if resultat(r) != t else 1.0
        vals = []
        for i, v in enumerate(c):
            if v is None:
                cc = list(c)
                cc[i] = t
                vals.append(-valeur(tuple(cc), "O" if t == "X" else "X"))
        v = max(vals)
        return 0.0 if v == 0 else v

    c = tuple(cases(rsn))
    t = trait(rsn)
    if terminal(rsn):
        return valeur(c, t), None
    meilleur, coup = -2.0, None
    for i, v in enumerate(c):
        if v is None:
            cc = list(c)
            cc[i] = t
            s = -valeur(tuple(cc), "O" if t == "X" else "X")
       
… [85 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul rapide du minimax mémoïsé et distribution des coups optimaux

- **bash** `{"command": "python3 - <<'PY'\nimport time\nfrom functools import lru_cache\nLIGNES=((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))\ndef gagnant(c):\n    for a,b,d in LIGNES:\n        if c[a] is not None and c[a]==c[b]==c[d]: return c[a]\n    return None\ndef plein(c): return all(x … [1464 caractères tronqués]`

  ```
time 0.08 reachable 5478 nonterminal 4520
{0: 1081, 1: 587, 2: 676, 3: 365, 4: 713, 5: 244, 6: 365, 7: 171, 8: 318}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys, json, time\nsys.path.insert(0,'.')\nfrom tools.jeux.rsn import RSN, Annotation\nfrom tools.jeux.regles import morpion as M\nfrom tools.cas_usage import morpion as MO\ncases=[None,None,'O',None,None,None,None,None,'X']\nrsn=RSN('morpion','etat',{'taille':3,' … [502 caractères tronqués]`

  ```
decision True None {'coup': {'case': 0, 'symbole': 'X'}, 'methode': 'minimax exact (mémoïsé)', 'score': 1.0, 'profondeur': 9, 'noeuds': 0} 0.017
{"jeu": "morpion", "nature": "etat", "corps": {"cases": [null, null, "O", null, null, null, null, null, "X"], "taille": 3, "trait": "X"}, "annotation": {"langue": "notation", "format": "canonique", "confiance": 1.0, "ambiguites": [], "surface": "", "niveau": 4}, "empreinte": "c0a778277c66b4f2efc12776b8fd24a6f25253d7f4c5f82f9a62c9e731b83aa7"}
coup ok True None
  ```

### 🤖 Assistant

⏵ Écriture du module drave_n0 (MLP numpy, ports, contrôles)

