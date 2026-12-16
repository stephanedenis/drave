# Session DSH — relecture

- identifiant : `6f9c07cc-9a7f-407f-a1d3-7eaea9ce0a98`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:41:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A40 : créer UNIQUEMENT `tools/tests/interactions/test_proprietes_promotion.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/promotion.py`, `tools/interactions/socle.py`, `tools/tests/interactions/test_promotion.py`.

Tests de propriétés avec `random.Random(20261216)` :
- génère ~20 corpus déterministes de 8–15 phrases (vocabulaire français simple + mots inconnus partagés, accents) ; pour chaque corpus : `detecter_candidats(socle)` déterministe, candidats attendus avec `n_contenus >= 2` éligibles et tokens uniques non éligibles ; le total des patchs détectés est cohérent avec les `patchs` des objets ;
- pour chaque candidat éligible (au moins 10 promotions) : `promouvoir(..., fait valide)` → `ok`, listes du dictionnaire anciennes = préfixes des nouvelles, aucun objet ne grossit (`taille_apres <= taille_avant`), aucun `patchs_apres > patchs_avant`, le token promu disparaît des patchs de tous les objets, ré-encodage fidèle `decoder(objet) == texte`, version SHA changée, `patchs_resorbes == sum(avant-apres)`, `reference_git` tracée ;
- contrôles négatifs : candidat non éligible → `CANDIDAT_UNIQUE` ; sans fait / fait incomplet → `FAIT_ABSENT`/`FAIT_INSUFFISANT` ; déjà présent → `DEJA_PRESENT` ; cible invalide → `CIBLE_INVALIDE` ; version absente/invalide → `VERSION_ABSENTE`/`VERSION_INVALIDE` ; promotion sur dictionnaire de rechange (`noyau`) : ajout dans `noyau.structures`, préfixes conservés ;
- déterminisme : deux exécutions du même corpus+promotion donnent les mêmes versions/dictionnaire ; rejeu sur le nouveau `Socle` avec les mêmes textes reconstruit les objets fidèlement.
Si un vrai bug apparaît (extension non conservatrice, fidélité perdue, déterminisme), ne corrige pas le produit : donne corpus/seed/entrée/attendu/obtenu et laisse le test échouer explicitement. Vérifie : `python3 -m unittest tools.tests.interactions.test_proprietes_promotion -v`. Rends : nombre de corpus/promotions, seed, temps, sortie exacte, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture des fichiers autorisés pour concevoir les tests de propriétés

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_promotion.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """promotion.py — I08 : la promotion par le fait, l'extension conservatrice et les versions.
3: 
4: La boucle est celle de Panini-FS, vue depuis Drave : un **patch** est une trace d'échec
5: (token absent du dictionnaire) ; détecter les contenus porteurs ; un candidat n'entre dans
6: `D_{i+1}` que s'il réduit **plusieurs contenus indépendants** et qu'un **fait mesuré** (porte +
7: contrôle négatif) le justifie. L'extension est **conservatrice** : les listes du dictionnaire
8: sont des préfixes de la nouvelle version, aucun objet ne grossit, chaque objet se ré-encode et
9: se décode à l'identique. La **version** est le SHA-256 du dictionnaire ; la **référence git**
10: (commit/tag) peut être attachée par l'appelant. Contrat :
11: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
12: fiche [`I08-promotion.md`](../../docs/pilotage/backlog/I08-promotion.md).
13: 
14: Usage :
15:   python3 -m tools.interactions.promotion --porte
16:   python3 -m tools.interactions.promotion --mesure reports/i08-prom
… [19056 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).
3: 
4: Lien avec **Panini-FS** : un **dictionnaire** (`noyau` = structures, `nipada` = contenus,
5: `patchs`), un **encodage** (le flou peut être dans l'encodage), un **décodage déterministe** à
6: `(représentation, dictionnaire, patchs)` figés ; un **patch est la trace d'un échec** (un token
7: absent du dictionnaire), stocké dans le contenu. **Le taux de compression n'est pas le critère** :
8: ce sont la fidélité, le déterminisme et la traçabilité. Ici, c'est un **registre d'objets**
9: (fichier/mémoire) et une **API**, pas un système de fichiers FUSE ; le capital Panini-FS (POC E2)
10: n'est pas encore branché (Q9/D8). Contrat :
11: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
12: fiche [`I06-socle-semantique.md`](../../docs/pilotage/backlog/I06-socle-semantique.md).
13: 
14: Usage :
15:   python3 -m tools.interactions.socle --porte
16:   python3 -m tools.interactions.socle --mesure reports/i06-socle.
… [34180 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_promotion.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_promotion.py — I08 : candidats, fait, extension conservatrice, version."""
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
13: from tools.interactions import promotion as P  # noqa: E402
14: from tools.interactions.socle import Socle  # noqa: E402
15: 
16: 
17: class TestPromotion(unittest.TestCase):
18:     def setUp(self):
19:         self.socle = P._socle_mesure()
20:         self.fait = {"porte": True, "controle_negatif": "temoin"}
21: 
22:     def test_detection(self):
23:         d = P.detecter_candidats(self.socle)
24:         self.assertTrue(d["ok"])
25:         self.assertEqual(d["eligibles"], ["dragon"])
26:         par = {c["ecart"]: c for c in d["candidats"]}
27:         self.assertEqual(par["dragon"]["n_contenus"], 3)
28:         self.assertEqual(par["à"]["n_contenus"], 1)
29: 
30:     def test_promotion_et_conservatisme
… [3711 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Création du fichier de tests de propriétés avec seed fixe

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "content": "#!/usr/bin/env python3\n\"\"\"test_proprietes_promotion.py — I08/A40 : propriétés déterministes de la promotion.\n\nTests de propriétés avec une graine fixe (20261216) : … [27312 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests de propriétés et mesure du temps

- **bash** `{"command": "/usr/bin/time -f 'TEMPS=%e s' env PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tools.tests.interactions.test_proprietes_promotion -v", "description": "Run property tests with timing", "timeoutMs": 120000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[stderr]
test_controles_negatifs (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_controles_negatifs)
Refus nommés : fait, candidat unique, cible, version, déjà présent. ... ok
test_corpus_et_detection (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_corpus_et_detection)
20 corpus de 8–15 phrases : détection déterministe et attendus cohérents. ... ok
test_determinisme_et_rejeu (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_determinisme_et_rejeu)
Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle. ... ok
test_promotion_noyau (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotion_noyau)
Cible noyau : ajout dans noyau.structures, préfixes conservés. ... ok
test_promotions_eligibles (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotions_eligibles)
Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10). ... ok

----------------------------------------------------------------------
Ran 5 tests in 7.892s

OK
TEMPS=7.99 s
  ```

### 🤖 Assistant

⏵ Comptage des promotions et vérification de l’état Git

- **bash** `{"command": "env PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nfrom tools.tests.interactions import test_proprietes_promotion as T\nc = T._construire_corpus()\nn = sum(len(T.P.detecter_candidats(e['socle'])['eligibles']) for e in c)\nprint('corpus=', len(c))\nprint('promotions_eligibles=', n)\nprint(' … [467 caractères tronqués]`

  ```
corpus= 20
promotions_eligibles= 252
phrases_min_max= 8 15
eligibles_par_corpus= [12, 8, 10, 15, 10, 8, 16, 13, 14, 13, 11, 19, 15, 10, 16, 14, 9, 15, 11, 13]
unis_par_corpus= [13, 21, 20, 13, 15, 16, 16, 17, 15, 15, 18, 12, 12, 20, 14, 21, 19, 19, 10, 10]
  ```

- **bash** `{"command": "git status --short -- tools/tests/interactions/test_proprietes_promotion.py tools/interactions/promotion.py tools/interactions/socle.py tools/tests/interactions/test_promotion.py", "description": "Check git status for touched files", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Q … [8 caractères tronqués]`

  ```
?? tools/tests/interactions/test_proprietes_promotion.py
  ```

### 🤖 Assistant

⏵ Inspection des mots du vocabulaire connus du dictionnaire

- **bash** `{"command": "env PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nimport re\nfrom tools.interactions.socle import Socle\nfrom tools.tests.interactions import test_proprietes_promotion as T\ns=Socle(); connus=set(s.dictionnaire['noyau']['structures'])|set(s.dictionnaire['nipada']['contenus'])\nfor nom in  … [710 caractères tronqués]`

  ```
ARTICLES connus= ['Le', 'La', 'Les'] inconnus= []
NOMS connus= ['chat', 'chien', 'maison'] inconnus= ['oiseau', 'renard', 'jardin', 'livre', 'soleil', 'lune', 'étoile', 'rivière', 'montagne', 'forêt', 'école', 'fleur', 'arbre', 'pont', 'bateau', 'fromage', 'nuage', 'vent', 'matin', 'soir']
ADJECTIFS connus= [] inconnus= ['petit', 'grand', 'rouge', 'bleu', 'doux', 'calme', 'fier', 'léger', 'sombre', 'brillant']
VERBES connus= ['dort', 'mange'] inconnus= ['court', 'chante', 'regarde', 'écoute', 'saute', 'nage', 'rêve', 'travaille']
COMPLEMENTS connus= ['sur le toit']
COMPLEMENTS inconnus= ['dans le jardin', 'près de la rivière', 'avec le vent', 'sous une étoile', 'vers la montagne', 'vers Paris', 'dans la forêt', 'sur le pont', 'devant une école']
inconnus_dispo n= 45 accents= ['mélopée', 'chéchia', 'yéti', 'comète', 'pétarade', 'crépuscule', 'câlinerie', 'émeraude', 'pétrichor', 'tralalère']
  ```

### 🤖 Assistant

⏵ Filtrage du vocabulaire aux mots connus pour accélérer et cibler les inconnus

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "old_string": "NOMS = (\n    \"chat\", \"chien\", \"oiseau\", \"renard\", \"maison\", \"jardin\", \"livre\", \"soleil\",\n    \"lune\", \"étoile\", \"rivière\", \"montagne\", \"forê … [1569 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "old_string": "def _inconnus_disponibles(connus: set[str]) -> list[str]:\n    \"\"\"Mots candidats absents du dictionnaire et du vocabulaire contrôlé.\"\"\"\n    interdits = connus  … [7830 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance des tests après filtrage du vocabulaire

- **bash** `{"command": "/usr/bin/time -f 'TEMPS=%e s' env PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tools.tests.interactions.test_proprietes_promotion -v", "description": "Rerun property tests with timing", "timeoutMs": 120000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[stderr]
test_controles_negatifs (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_controles_negatifs)
Refus nommés : fait, candidat unique, cible, version, déjà présent. ... ok
test_corpus_et_detection (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_corpus_et_detection)
20 corpus de 8–15 phrases : détection déterministe et attendus cohérents. ... ok
test_determinisme_et_rejeu (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_determinisme_et_rejeu)
Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle. ... ok
test_promotion_noyau (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotion_noyau)
Cible noyau : ajout dans noyau.structures, préfixes conservés. ... ok
test_promotions_eligibles (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotions_eligibles)
Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10). ... ok

----------------------------------------------------------------------
Ran 5 tests in 2.457s

OK
TEMPS=2.55 s
  ```

- **bash** `{"command": "env PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nfrom tools.tests.interactions import test_proprietes_promotion as T\nc = T._construire_corpus()\nn = sum(len(T.P.detecter_candidats(e['socle'])['eligibles']) for e in c)\nprint('corpus=', len(c))\nprint('promotions_eligibles=', n)\nprint(' … [382 caractères tronqués]`

  ```
corpus= 20
promotions_eligibles= 60
phrases_min_max= 8 15
eligibles_par_corpus= [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
exemple_corpus_0= ['Les Paris mange avec le chien comète émeraude.', 'Le souris mange sur le toit de la maison.', 'Le toit mange sur le toit de la maison.', 'Les Paris est avec le chien.', 'Le chat dort avec le chien passerelle émeraude.', 'Le souris dort avec le chien tornade.', 'Le maison dort sur le toit sarabande.', 'Les chat mange sur le toit de la maison comète.', 'La Paris mange sur le toit de la maison passerelle.']
  ```

### 🤖 Assistant

⏵ Amélioration de la génération de phrases françaises simples et naturelles

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "old_string": "ARTICLES = (\"Le\", \"La\", \"Les\")\nNOMS = (\n    \"chat\", \"chien\", \"oiseau\", \"renard\", \"maison\", \"jardin\", \"livre\", \"soleil\",\n    \"lune\", \"étoil … [1620 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "old_string": "def _vocabulaire_tokens() -> set[str]:\n    mots = set(ARTICLES) | set(NOMS) | set(ADJECTIFS) | set(VERBES)\n    for complement in COMPLEMENTS:\n        mots |= _toke … [219 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py", "old_string": "def _vocabulaire_connu(connus: set[str]) -> dict[str, object]:\n    \"\"\"Ne garde du vocabulaire français que les tokens déjà connus du dictionnaire.\n\n    Seuls le … [2759 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_proprietes_promotion.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification finale des tests et du fichier créé

- **bash** `{"command": "/usr/bin/time -f 'TEMPS=%e s' env PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tools.tests.interactions.test_proprietes_promotion -v", "description": "Run final property tests with timing", "timeoutMs": 120000, "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
[stderr]
test_controles_negatifs (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_controles_negatifs)
Refus nommés : fait, candidat unique, cible, version, déjà présent. ... ok
test_corpus_et_detection (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_corpus_et_detection)
20 corpus de 8–15 phrases : détection déterministe et attendus cohérents. ... ok
test_determinisme_et_rejeu (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_determinisme_et_rejeu)
Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle. ... ok
test_promotion_noyau (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotion_noyau)
Cible noyau : ajout dans noyau.structures, préfixes conservés. ... ok
test_promotions_eligibles (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotions_eligibles)
Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10). ... ok

----------------------------------------------------------------------
Ran 5 tests in 2.444s

OK
TEMPS=2.54 s
  ```

- **bash** `{"command": "env PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'\nfrom tools.tests.interactions import test_proprietes_promotion as T\nc = T._construire_corpus()\nn = sum(len(T.P.detecter_candidats(e['socle'])['eligibles']) for e in c)\nprint('corpus=', len(c))\nprint('promotions_eligibles=', n)\nprint(' … [504 caractères tronqués]`

  ```
corpus= 20
promotions_eligibles= 60
phrases_min_max= 8 15
eligibles_par_corpus= [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
unis_par_corpus= [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
exemple_corpus_0= ['Le chien mange avec le chat comète émeraude.', 'Le chat dort sur le toit de la maison.', 'Le chien mange avec le chat.', 'Le chien mange sur le toit.', 'Le chien mange sur le toit de la maison passerelle émeraude.', 'Le chien dort avec le chat tornade.', 'Le chien mange sur le toit sarabande.', 'Le chien mange sur le toit comète.', 'La souris est avec le chat passerelle.']
  ```

- **bash** `{"command": "git status --short -- tools/tests/interactions/test_proprietes_promotion.py tools/interactions/promotion.py tools/interactions/socle.py tools/tests/interactions/test_promotion.py && wc -l tools/tests/interactions/test_proprietes_promotion.py", "description": "Verify only target file is  … [67 caractères tronqués]`

  ```
?? tools/tests/interactions/test_proprietes_promotion.py
548 tools/tests/interactions/test_proprietes_promotion.py
  ```

### 🤖 Assistant

⏵ Transmission du résultat final à l’agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A40 terminée.\n\nFichier créé uniquement : `tools/tests/interactions/test_proprietes_promotion.py` (548 lignes, unittest stdlib, français, déterministe, aucun autre fichier modifié, aucun commit).\nSeed : `random.Random(2026121 … [1978 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Mission A40 terminée.

- Fichier créé uniquement : `tools/tests/interactions/test_proprietes_promotion.py` (548 lignes)
- Seed : `20261216`
- Corpus : 20 corpus déterministes (8–15 phrases uniques, accents, 3 inconnus partagés + 2 inconnus uniques par corpus)
- Promotions de propriétés : 60 (tous les candidats éligibles), plus contrôles négatifs, promotions `noyau`, déterminisme et rejeu
- Temps : **2,444 s** (5 tests, 2,54 s au total)
- Bugs : aucun
- Aucun autre fichier modifié, aucun commit

Sortie exacte :

```text
test_controles_negatifs (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_controles_negatifs)
Refus nommés : fait, candidat unique, cible, version, déjà présent. ... ok
test_corpus_et_detection (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_corpus_et_detection)
20 corpus de 8–15 phrases : détection déterministe et attendus cohérents. ... ok
test_determinisme_et_rejeu (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_determinisme_et_rejeu)
Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle. ... ok
test_promotion_noyau (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotion_noyau)
Cible noyau : ajout dans noyau.structures, préfixes conservés. ... ok
test_promotions_eligibles (tools.tests.interactions.test_proprietes_promotion.TestProprietesPromotion.test_promotions_eligibles)
Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10). ... ok

----------------------------------------------------------------------
Ran 5 tests in 2.444s

OK
```

