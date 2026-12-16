# Session DSH — relecture

- identifiant : `bdfe22e5-b3b4-4226-9712-22260491cce6`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 13:09:07
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A14 : durcir la persistance JSONL du socle sémantique dans `tools/interactions/socle.py`.

CONTRAINTES STRICTES :
- Fichiers que tu peux MODIFIER/CRÉER uniquement : `tools/interactions/socle.py` et un nouveau test `tools/tests/interactions/test_socle_persistance.py`.
- Ne modifie AUCUN autre fichier (pas commandes.py, serveur.py, sessions.py, docs, reports, journal, roadmap, en-cours, AGENTS). Ne fais AUCUN commit. Ne touche pas aux fichiers de l'autre session (tools/n1_neural_rsn.py, etc.).
- Lis `tools/interactions/socle.py`, `tools/tests/interactions/test_socle.py`, `tools/interactions/promotion.py` (qui utilise `Socle(chemin=...)` et `objets()`) et `tools/interfaces/commandes.py` (verrou `_VERROU_SOCLE`). Comprends le format JSONL existant (un objet JSON par ligne, id = sha256 du corps) et ne casse pas la compatibilité des fichiers existants.
- Objectifs :
  1. écriture durable : verrou de fichier inter-processus (`fcntl.flock`) autour de l'ajout (et de la relecture/vérification de doublon), `flush` + `os.fsync` avant retour ; mode du fichier `0600` (et répertoire créé) ; ne jamais laisser une ligne partielle en cas d'échec d'écriture (écrire la ligne complète en un seul `write`, ou approche équivalente sans casser le JSONL).
  2. déduplication robuste : si deux processus ou instances `Socle(chemin=...)` enregistrent le même texte/id, le fichier ne doit pas contenir de doublon (relire le fichier sous verrou avant d'ajouter, ou vérifier l'id existant) ; enregistrer un texte déjà présent rend `nouveau: false` sans réécrire.
  3. lecture tolérante/contrôlée : comportement existant à préserver (lignes existantes valides) ; si une ligne est illisible, soit refus nommé clair, soit ignorée avec trace — choisis et documente dans le docstring, sans casser les tests existants ; vérifie aussi que `objets()`/`lire()`/`decoder()`/`candidats()` fonctionnent après rechargement.
  4. ne pas modifier l'API publique existante (signatures, clés de réponse) ; ajoute seulement ce qui est nécessaire.
- Test `test_socle_persistance.py` (unittest stdlib) : roundtrip persistant (enregistrer → nouveau `Socle(chemin)` → lire/decoder/objets exacts), doublon sans duplication de ligne, mode `0600`, append concurrent depuis 2 processus (via `subprocess`/`multiprocessing` avec `python3 -c` et `sys.path.insert(0, RACINE)`) sans perte ni doublon (relire tous les objets), et refus d'un fichier illisible/corrompu selon le comportement retenu. Doit être rapide (<10 s) et déterministe.
- Vérifie : `bash tools/porte-socle.sh`, `bash tools/porte-promotion.sh`, `bash tools/porte-i12.sh`, `python3 -m unittest tools.tests.interactions.test_socle tools.tests.interactions.test_socle_persistance -v` (tous verts). Ne modifie pas les tests existants.

RENDS : détail du mécanisme (verrou, fsync, 0600, déduplication), fichiers modifiés/créés, sorties exactes des tests/portes, limites restantes. Ne commit pas.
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

⏵ Lecture du socle et des fichiers liés

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/promotion.py"}`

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
… [28571 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle.py — I06 : fidélité, déterminisme, patchs (traces d'échec), version, refus."""
3: from __future__ import annotations
4: 
5: import copy
6: import pathlib
7: import sys
8: import unittest
9: 
10: RACINE = pathlib.Path(__file__).resolve().parents[3]
11: if str(RACINE) not in sys.path:
12:     sys.path.insert(0, str(RACINE))
13: 
14: from tools.interactions import socle as S  # noqa: E402
15: from tools.interactions.commun import empreinte  # noqa: E402
16: 
17: 
18: class TestSocle(unittest.TestCase):
19:     def setUp(self):
20:         self.socle = S.Socle()
21: 
22:     def test_encode_decode_fidele(self):
23:         for t in ("Le chat dort.", "Le chien mange la souris.",
24:                   "Le chat dort à Paris.", "Le dragon dort."):
25:             r = self.socle.enregistrer(t, langue="fr")
26:             self.assertTrue(r["ok"], r)
27:             obj = r["objet"]
28:             self.assertEqual(obj["schema"], "drave.objet")
29:             self.assertEqual(obj["id"], "sha256:" + obj["sha256"])
30:      
… [4826 caractères tronqués]
  ```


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

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && git status --porcelain && ls tools/interactions/ tools/tests/interactions/", "description": "Check branch, status, and list directories"}`

  ```
s/v7
 M tools/n1_neural_rsn.py
 M tools/tests/test_n1_neural_rsn.py
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
tools/interactions/:
actions.py
capacites.json
commun.py
corpus_interactions.py
dictionnaire.json
executeur.py
formats.json
formats.py
__init__.py
interaction.py
modules.json
modules.py
natif_multisurface.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py

tools/tests/interactions/:
__init__.py
__pycache__
test_actions.py
test_cas_usage.py
test_corpus_interactions.py
test_executeur.py
test_formats.py
test_i07_robustesse.py
test_i10b.py
test_i12.py
test_interaction.py
test_interfaces.py
test_modules.py
test_natif_multisurface.py
test_promotion.py
test_schemas_json.py
test_socle.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"_VERROU_SOCLE\\|Socle(\\|\\.enregistrer\\|\\.objets()\\|socle\" tools/interfaces/commandes.py | head -80", "description": "Find socle usage in commandes.py"}`

  ```
41:from tools.interactions import socle as SOC  # noqa: E402
53:_VERROU_SOCLE = threading.Lock()
56:def configurer(*, socle_path: str | None = None, store: SES.SessionStore | None = None,
58:    """Configure le socle persisté et le magasin de sessions (serveur, tests)."""
60:    if socle_path is not None:
61:        _SOCLE_PATH = str(socle_path) if str(socle_path) else None
70:def _socle() -> SOC.Socle:
71:    return SOC.Socle(chemin=_SOCLE_PATH) if _SOCLE_PATH else SOC.Socle()
201:def _cmd_socle_enregistrer(p: dict) -> dict:
203:    with _VERROU_SOCLE:
204:        return _socle().enregistrer(p["texte"], langue=p.get("langue"), source=p.get("source"))
207:def _cmd_socle_decoder(p: dict) -> dict:
209:    with _VERROU_SOCLE:
210:        return _socle().decoder(p["objet"])
213:def _cmd_socle_diff(p: dict) -> dict:
215:    with _VERROU_SOCLE:
216:        return _socle().diff(p["a"], p["b"])
219:def _cmd_socle_version(p: dict) -> dict:
221:    s = _socle()
225:def _cmd_socle_candidats(p: dict) -> dict:
229:    with _VERROU_SOCLE:
230:        s = _socle()
232:            r = s.enregistrer(t)
242:    with _VERROU_SOCLE:
243:        s = _socle()
245:            r = s.enregistrer(t)
255:   
… [464 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"Socle(\\|socle\\.py\\|socle import\" tools/ --include=\"*.py\" | grep -v \"test_socle\" | head -60; echo ---; cat tools/porte-socle.sh tools/porte-promotion.sh tools/porte-i12.sh", "description": "Find Socle usages and ins … [19 caractères tronqués]`

  ```
tools/tests/interactions/test_promotion.py:14:from tools.interactions.socle import Socle  # noqa: E402
tools/tests/interactions/test_promotion.py:55:        socle2 = Socle(d_apres)
tools/tests/interactions/test_schemas_json.py:85:        soc = SOC.Socle()
tools/interactions/socle.py:2:"""socle.py — I06 : le socle sémantique neutre (registre, dictionnaire versionné, patchs).
tools/interactions/socle.py:382:    socle = Socle()
tools/interactions/socle.py:490:    socle = Socle()
tools/interactions/socle.py:544:        socle = Socle()
tools/interactions/promotion.py:32:from tools.interactions.socle import (  # noqa: E402
tools/interactions/promotion.py:145:        socle_apres = Socle(dico_apres)
tools/interactions/promotion.py:220:    socle = Socle()
tools/interactions/promotion.py:264:        socle_apres = Socle(r["dictionnaire"])
tools/interfaces/commandes.py:71:    return SOC.Socle(chemin=_SOCLE_PATH) if _SOCLE_PATH else SOC.Socle()
tools/interfaces/mesure_i12.py:166:            socle2 = SOC.Socle(chemin=socle_path)
tools/interfaces/mesure_i12.py:190:        socle_re = SOC.Socle(chemin=socle_path)
---
#!/bin/bash
# porte-socle.sh — I06 : fidélité, déterminisme, traçabilité des patch
… [1919 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py", "limit": 290}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py", "offset": 120, "limit": 120}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/commandes.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """commandes.py — I10 : le routeur unique de commandes du programme I.
3: 
4: Une requête JSON `{schema:"drave.commande", version:1, commande, params, trace}` est validée,
5: routée vers un noyau (I01, I02, I03, I05, I11) et transformée en **réponse canonique**
6: `schema:"drave.reponse"` : `statut` (`ok`, `refus`, `indisponible`, `erreur`), `resultat`, `rsn`,
7: `refus`, `trace`, `cout`. La console et l'API HTTP appellent **cette** fonction ; aucune logique
8: métier ne vit dans les adaptateurs. Contrat :
9: [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
10: fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).
11: 
12: Usage :
13:   python3 -m tools.interfaces.commandes --porte
14:   python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
15: """
16: from __future__ import annotations
17: 
18: import argparse
19: import json
20: import os
21: import pathlib
22: import sys
23: import threading
24: from typing import Any, Callable
25: 
26: RACINE = 
… [11162 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interfaces/mesure_i12.py</path>
<type>file</type>
<content>
120:             r.get("statut") == "ok"
121:             and r.get("resultat", {}).get("resultat", {}).get("effets"))
122:         # rejeu : une seconde session créée au même état initial rend le même état après
123:         st, hs, brut = MI.http_req(port, "POST", "/api/v1/sessions",
124:                                     {"genre": "executeur", "permissions": ["partie.jouer"],
125:                                      "etat": etat}, entetes=h)
126:         sid_rej = json.loads(brut).get("resultat", {}).get("session_id")
127:         st, hs, brut = MI.http_req(
128:             port, "POST", f"/api/v1/sessions/{sid_rej}/executer",
129:             {"action": act}, entetes=h)
130:         r2 = json.loads(brut)
131:         etat1 = r.get("resultat", {}).get("etat")
132:         etat2 = r2.get("resultat", {}).get("etat")
133:         sessions_ok["executeur_rejoue"] = bool(
134:             r2.get("statut") == "ok" and etat1 == etat2
135:             and r.get("resultat", {}).get("resultat", {}).get("execution_id")
136:             == r2.get("resultat", {}).get("re
… [6014 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_i12.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_i12.py — A1/I12 : jeton, quota, sessions, persistance, TTL."""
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
13: from tools.interactions import sessions as SES  # noqa: E402
14: from tools.interfaces import mesure_i12 as M  # noqa: E402
15: 
16: 
17: class TestI12(unittest.TestCase):
18:     def test_sessions_direct(self):
19:         h = {"t": 100.0}
20:         store = SES.SessionStore(horloge=lambda: h["t"], ttl_s=5.0, max_sessions=2)
21:         a = store.creer("interaction")
22:         self.assertTrue(a["ok"], a)
23:         sid = a["session_id"]
24:         r = store.evenement(sid, {"type": "demande", "surface": "jouer case:4",
25:                                   "format": "commande-console"})
26:         self.assertTrue(r["ok"], r)
27:         h["t"] += 6.0
28:         self.assertEqual(store.evenement(sid, {"type": "interruptio
… [1755 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,140p' tools/interactions/commun.py", "description": "Read commun.py top"}`

  ```
"""commun.py — le socle partagé des modules du programme I.

Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

TYPES_CORPS = (type(None), bool, int, str, list, dict)
SCHEMA_FORMAT = "drave.format"
SCHEMA_FORMATS = "drave.formats"
VERSION_FORMAT = 1


class Refus(Exception):
    """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""

    def __init__(self, code: str, message: str = "") -> None:
        self.code = str(code)
        self.message = message or self.code
        super().__init__(f"{self.code}: {self.message}")

    def vers_dict(self) -> dict:
        return {"code": self.code, "message": self.message}


def canon(valeur: Any) -> Any:
    """Canonicalise récursivement : clés triées, tuples en listes, aucun flottant."""
    if isinstance(valeur, float):
        raise Refus("CORPS_FLOTTANT", "un flottant est interdit dans le corps")
    
… [3172 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,140p' tools/tests/interactions/test_schemas_json.py && echo --- && grep -rn \"SOCLE\\|socle\" tools/tests/interactions/test_interfaces.py | head -40 && echo --- && grep -rn \"Socle(chemin\\|SOCLE_PATH\\|DRAVE_SOCLE\" tools  … [103 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_schemas_json.py — A7 : tous les schémas JSON se lisent, et les enveloppes réelles valident."""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions import promotion as P  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

SCHEMAS = sorted(pathlib.Path(RACINE / "tools/schemas").glob("drave-*-v1.json"))
TYPES = {"object": dict, "array": list, "string": str, "boolean": bool,
         "integer": int, "number": (int, float), "null": type(None)}


def valider(instance, schema, chemin="$"):
    erreurs = []
    if "type" in schema:
        autorises 
… [5579 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '125,190p' tools/interfaces/mesure_i10b.py && sed -n '25,60p' tools/tests/interactions/test_interfaces.py", "description": "Inspect i10b socle persistence checks"}`

  ```
srv = S.creer_serveur("127.0.0.1", 0)
    port, fil = _demarrer(srv)
    detail = []
    try:
        for nom, req in cas:
            rep_cli, code_cli = _cli(req)
            st, rep_api = _api(port, req)
            egal = (_noyau(rep_cli) == _noyau(rep_api))
            detail.append({"cas": nom, "ok": bool(egal), "cli_code": code_cli, "http": st,
                           "statut": (rep_api or {}).get("statut")})
    finally:
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=5)
    # -- socle.lire : persistance partagée CLI (DRAVE_SOCLE) ↔ API (--socle)
    temp = tempfile.TemporaryDirectory(prefix="drave_i10b_")
    socle_path = pathlib.Path(temp.name) / "socle.jsonl"
    C.configurer(socle_path=str(socle_path), reinitialiser_store=True)
    srv2 = S.creer_serveur("127.0.0.1", 0, socle_path=str(socle_path))
    port2, fil2 = _demarrer(srv2)
    try:
        req_reg = _requete("socle.enregistrer", {"texte": "Le dragon dort.", "langue": "fr"})
        _st, rep_reg = _api(port2, req_reg)
        oid = (rep_reg or {}).get("resultat", {}).get("objet", {}).get("id")
        req_lire = _requete("socle.lire", {"id": oid})
        st_l, rep_api_l = _api(port2
… [4654 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Implémentation du verrou, fsync, 0600 et déduplication dans socle.py

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py", "old_string": "import argparse\nimport copy\nimport hashlib\nimport json\nimport pathlib\nimport re\nimport sys\nfrom typing import Any", "new_string": "import argparse\nimport copy\nimport fcntl\nimport has … [93 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py", "old_string": "TOKEN_RE = re.compile(r\"\\w+|[^\\w\\s]|\\s+\", re.UNICODE)\n", "new_string": "TOKEN_RE = re.compile(r\"\\w+|[^\\w\\s]|\\s+\", re.UNICODE)\n\n\ndef _lire_lignes_jsonl(texte: str, origine: str) … [1146 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py", "old_string": "class Socle:\n    \"\"\"Registre d'objets neutres + dictionnaire versionné + patchs (en mémoire ou fichier).\"\"\"\n\n    def __init__(self, dictionnaire: dict | None = None,\n                 … [6560 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py", "old_string": "        try:\n            obj = self.encoder(texte, langue=langue, source=source)\n            nouveau = obj[\"id\"] not in self._objets\n            if nouveau:\n                self._objets[ … [828 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Écriture du test de persistance JSONL

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py", "content": "#!/usr/bin/env python3\n\"\"\"test_socle_persistance.py — A14 : persistance JSONL durable du socle sémantique.\n\nVérifie : roundtrip persistant exact (objets/lire/decoder/ … [7797 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom pathlib import Path\np = Path(\"tools/tests/interactions/test_socle_persistance.py\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace(\"rechargé\", \"recharge\")\np.write_text(s, encoding=\"utf-8\")\nPY\npy … [166 caractères tronqués]`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Exécution des tests unitaires et des portes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.interactions.test_socle tools.tests.interactions.test_socle_persistance -v", "description": "Run socle and persistence unit tests"}`

  ```
[stderr]
test_encode_decode_fidele (tools.tests.interactions.test_socle.TestSocle.test_encode_decode_fidele) ... ok
test_mesure (tools.tests.interactions.test_socle.TestSocle.test_mesure) ... ok
test_patch_trace_et_candidats (tools.tests.interactions.test_socle.TestSocle.test_patch_trace_et_candidats) ... ok
test_refus (tools.tests.interactions.test_socle.TestSocle.test_refus) ... ok
test_version_et_diff (tools.tests.interactions.test_socle.TestSocle.test_version_et_diff) ... ok
test_append_concurrent_deux_processus (tools.tests.interactions.test_socle_persistance.TestSoclePersistance.test_append_concurrent_deux_processus) ... ok
test_doublon_sans_duplication_de_ligne (tools.tests.interactions.test_socle_persistance.TestSoclePersistance.test_doublon_sans_duplication_de_ligne) ... ok
test_mode_0600_et_repertoire_cree (tools.tests.interactions.test_socle_persistance.TestSoclePersistance.test_mode_0600_et_repertoire_cree) ... ok
test_refus_fichier_corrompu (tools.tests.interactions.test_socle_persistance.TestSoclePersistance.test_refus_fichier_corrompu) ... ok
test_roundtrip_persistant (tools.tests.interactions.test_socle_persistance.TestSoclePersistance.test_roundtrip_persistant) ...
… [102 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-socle.sh", "description": "Run porte-socle"}`

  ```
=== PORTE I06 — SOCLE SÉMANTIQUE NEUTRE ===
  ✅ tests Ran 5 tests
  ✅ porte socle verte : dictionnaire socle-v1, fidélité, déterminisme, patchs, refus
✅ porte socle verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-promotion.sh", "description": "Run porte-promotion"}`

  ```
=== PORTE I08 — PROMOTION PAR LE FAIT ===
  ✅ tests Ran 4 tests
  ✅ porte promotion verte : candidats ['dragon'], dragon résorbé 3 patchs, extension conservatrice, versions
✅ porte promotion verte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && bash tools/porte-i12.sh", "description": "Run porte-i12"}`

  ```
=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ===
  ✅ porte sessions verte : création, TTL, borne, genres
  ✅ tests Ran 2 tests
  ✅ porte I12 verte : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, sessions persistées 8/8, multi-utilisateurs 8/8, TLS 3/3
✅ porte I12 verte
  ```

### 🤖 Assistant

⏵ Vérification du diff et de la non-régression des interfaces

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --porcelain && git diff --stat -- tools/interactions/socle.py && git diff -- tools/interactions/socle.py", "description": "Review git status and socle diff"}`

  ```
M docs/produit/interactions.md
 M tools/interactions/formats.py
 M tools/interactions/socle.py
 M tools/interfaces/console.py
 M tools/interfaces/vues/app.js
 M tools/interfaces/vues/index.html
 M tools/interfaces/vues/style.css
 M tools/n1_neural_rsn.py
 M tools/tests/test_n1_neural_rsn.py
?? journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-2.md
?? reports/i10c-performance.json
?? tools/interactions/drvm_modeles.py
?? tools/interactions/validation.py
?? tools/interfaces/mesure_perf.py
?? tools/tests/interactions/test_integration_bout_en_bout.py
?? tools/tests/interactions/test_perf.py
?? tools/tests/interactions/test_socle_persistance.py
?? tools/tests/interactions/test_validation_schemas.py
 tools/interactions/socle.py | 143 +++++++++++++++++++++++++++++++++++++++-----
 1 file changed, 129 insertions(+), 14 deletions(-)
diff --git a/tools/interactions/socle.py b/tools/interactions/socle.py
index 9bb77092c..adb6f91b9 100644
--- a/tools/interactions/socle.py
+++ b/tools/interactions/socle.py
@@ -20,8 +20,10 @@ from __future__ import annotations
 
 import argparse
 import copy
+import fcntl
 import hashlib
 import json
+import os
 import pathlib
 import re
 import
… [8125 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.interactions.test_interfaces tools.tests.interactions.test_schemas_json -v 2>&1 | tail -20", "description": "Run interface and schema tests for regression"}`

  ```
test_commandes_etendues (tools.tests.interactions.test_interfaces.TestInterfaces.test_commandes_etendues) ... ok
test_enveloppe_et_codes (tools.tests.interactions.test_interfaces.TestInterfaces.test_enveloppe_et_codes) ... ok
test_mesure_complete (tools.tests.interactions.test_interfaces.TestInterfaces.test_mesure_complete) ... ok
test_enveloppes_reelles_valides (tools.tests.interactions.test_schemas_json.TestSchemasJson.test_enveloppes_reelles_valides) ... ok
test_tous_les_schemas (tools.tests.interactions.test_schemas_json.TestSchemasJson.test_tous_les_schemas) ... ok

----------------------------------------------------------------------
Ran 5 tests in 3.267s

OK
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Mission A14 terminée (aucun commit).\n\nFICHIERS :\n- MODIFIÉ : tools/interactions/socle.py\n- CRÉÉ : tools/tests/interactions/test_socle_persistance.py\nAucun autre fichier touché (les autres modifs/untracked visibles dans git status  … [6000 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Mission A14 terminée, résultats transmis au parent

## Fichiers modifiés / créés
- **Modifié** : `tools/interactions/socle.py`
- **Créé** : `tools/tests/interactions/test_socle_persistance.py`
- Aucun autre fichier touché, **aucun commit**.

## Mécanisme implémenté
- **Verrou inter-processus** : `_ajouter_persistant()` ouvre le JSONL en `O_RDWR | O_CREAT | O_APPEND` (mode `0600`), applique `os.fchmod(fd, 0o600)`, puis `fcntl.flock(fd, LOCK_EX)` autour de la relecture complète (`os.pread`), de l'analyse JSONL et de l'ajout ; `LOCK_UN` + `os.close(fd)` en `finally`. La lecture initiale dans `Socle.__init__` passe par `_charger_fichier()` sous `LOCK_SH`.
- **Écriture durable** : ligne JSON canonique encodée en bytes avec `\n`, écrite en **un seul `os.write`** sur fd `O_APPEND`, puis `os.fsync(fd)` avant retour (pas de buffer Python). En cas d'échec ou d'écriture partielle : `os.ftruncate(fd, taille_avant)` + `os.fsync` pour ne jamais laisser de ligne partielle. Si le fichier ne se termine pas par `\n`, un `\n` est préfixé.
- **Permissions** : répertoire parent créé par `mkdir(parents=True, exist_ok=True)` ; fichier créé en `0600` et resserré à `0600` via `os.fchmod` même s'il existait avec des droits plus larges.
- **Déduplication** : sous `LOCK_EX`, le fichier est relu et analysé ; si l'id existe déjà, retour `nouveau: false` **sans aucune écriture** (fichier identique octet pour octet). Les objets écrits par d'autres processus sont fusionnés dans `self._objets` (`setdefault`). Comportement en mémoire inchangé.
- **Lecture contrôlée** : lignes valides existantes préservées ; ligne illisible (JSON invalide, objet sans id textuel, UTF-8 invalide) → **refus nommé `SOCLE_CORROMPU`**, levé à la construction `Socle(chemin=...)` ou renvoyé en enveloppe `ok: false` par `enregistrer()` si le fichier devient corrompu ; échec d'E/S → `SOCLE_ECRITURE`. Politique documentée dans le docstring de `Socle`.
- **API publique inchangée** : mêmes signatures et mêmes clés de réponse.

## Tests exécutés (sorties exactes)

```
$ python3 -m unittest tools.tests.interactions.test_socle tools.tests.interactions.test_socle_persistance -v
test_encode_decode_fidele ... ok
test_mesure ... ok
test_patch_trace_et_candidats ... ok
test_refus ... ok
test_version_et_diff ... ok
test_append_concurrent_deux_processus ... ok
test_doublon_sans_duplication_de_ligne ... ok
test_mode_0600_et_repertoire_cree ... ok
test_refus_fichier_corrompu ... ok
test_roundtrip_persistant ... ok
----------------------------------------------------------------------
Ran 10 tests in 0.108s
OK
```

```
$ bash tools/porte-socle.sh
=== PORTE I06 — SOCLE SÉMANTIQUE NEUTRE ===
  ✅ tests Ran 5 tests
  ✅ porte socle verte : dictionnaire socle-v1, fidélité, déterminisme, patchs, refus
✅ porte socle verte
```

```
$ bash tools/porte-promotion.sh
=== PORTE I08 — PROMOTION PAR LE FAIT ===
  ✅ tests Ran 4 tests
  ✅ porte promotion verte : candidats ['dragon'], dragon résorbé 3 patchs, extension conservatrice, versions
✅ porte promotion verte
```

```
$ bash tools/porte-i12.sh
=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ===
  ✅ porte sessions verte : création, TTL, borne, genres
  ✅ tests Ran 2 tests
  ✅ porte I12 verte : jeton 5/5, quota 4/4, sessions 11/11, persistance 5/5, TTL 2/2, sessions persistées 8/8, multi-utilisateurs 8/8, TLS 3/3
✅ porte I12 verte
```

Régression complémentaire : `test_interfaces` + `test_schemas_json` → **Ran 5 tests in 3.267s, OK**.

## Limites restantes
- POSIX uniquement (`fcntl.flock`, `os.pread`), pas de fallback Windows.
- Pas de `fsync` du répertoire parent après création du fichier (durabilité du nom non garantie en cas de crash machine).
- Politique de corruption stricte : un fichier corrompu rend `Socle(chemin=...)` inouvrable ; pas de récupération partielle des lignes valides.
- Une instance déjà ouverte ne voit pas les écritures d'un autre processus dans `objets()`/`lire()`/`candidats()` sans rechargement (`Socle(chemin=...)`), sauf fusion lors d'un `enregistrer()`.
- Les systèmes de fichiers réseau où `flock` n'est pas fiable ne sont pas couverts.

