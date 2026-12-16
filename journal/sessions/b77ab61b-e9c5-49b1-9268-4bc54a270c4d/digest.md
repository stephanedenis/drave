# Session DSH — relecture

- identifiant : `b77ab61b-e9c5-49b1-9268-4bc54a270c4d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 14:32:51
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission A180 : créer UNIQUEMENT `tools/tests/interactions/test_fuzz_socle_fichier.py` (unittest stdlib, français, déterministe, <8 s). Ne modifie AUCUN autre fichier, ne commit pas, ne touche ni docs/journal/roadmap/en-cours/AGENTS ni fichiers d'autres sessions. Lis seulement `tools/interactions/socle.py` (chargement JSONL, `_charger_fichier`, `Socle(chemin=...)`, `enregistrer`, mode 0600) et `tools/interactions/validation.py`/tests existants pour le style.

Teste la robustesse de `Socle(chemin=...)` face à des fichiers JSONL corrompus/adversariaux (répertoire temporaire) :
- lignes invalides : JSON cassé, entier >4300 chiffres (`{"x":` + `9`*5000 + `}`), UTF-8 invalide (`b"\xff\xfe"`), ligne non-objet (`[]`, `"x"`, `42`), objet sans `id` ou `id` non textuel/vide, ligne vide/espaces, plusieurs lignes mêlant valides et corrompues ; vérifie que `Socle(chemin=...)` lève un `Refus` nommé `SOCLE_CORRUPTE` (ou le code réel constaté selon le code/documentation) et JAMAIS une exception non rattrapée (`ValueError`, `UnicodeDecodeError`, `json.JSONDecodeError`) ; si un code d'erreur différent/une exception fuit, signale-le précisément ;
- fichier valide avec doublons d'id (même objet deux fois, ou deux objets même id mais contenu différent) : observe et asserte le comportement réel (dernier gagnant / dédup), sans crash ;
- fichier valide avec 2 objets + permissions 0644 existant : après `Socle(chemin=...)` / `enregistrer`, le fichier est resserré en 0600 ; fichier vide : 0 objet, pas de crash ; fichier absent : 0 objet ;
- `enregistrer` sur un Socle ouvert dont le fichier devient corrompu entre-temps : rend une enveloppe `ok:false` avec refus nommé (pas d'exception), fichier non modifié ;
- contrôle négatif : un fichier corrompu n'est jamais accepté silencieusement (soit Refus à la construction, soit refus nommé à l'enregistrement).
Vérifie : `python3 -m unittest tools.tests.interactions.test_fuzz_socle_fichier -v`. Si un vrai bug produit apparaît, ne corrige pas le produit : donne contenu exact/attendu/obtenu et laisse échouer. Rends : cas testés, sortie exacte, temps, bugs éventuels, fichier créé. Ne commit pas.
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

⏵ Lecture de `tools/interactions/socle.py` et des tests existants pour le style.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/interactions/ tools/tests/interactions/ 2>&1 | head -60", "description": "Check git status and list interaction files"}`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/plan-interactions.md
M  docs/produit/interactions.md
 M journal/sessions/204d383f-123e-4fea-ab71-f1a299c82f92/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
M  reports/rapport-i10-interfaces.md
M  tools/interfaces/console.py
A  tools/tests/interactions/test_fuzz_cli_argv.py
A  tools/tests/interactions/test_fuzz_shell.py
M  tools/tests/interactions/test_schemas_commandes.py
?? journal/sessions/204d383f-123e-4fea-ab71-f1a299c82f92/digest.md
?? journal/sessions/86de3d08-3b33-4796-a38e-eb3f2e74c117/digest.md
s/v7
tools/interactions/:
actions.py
capacites.json
commun.py
corpus_interactions.py
diagnostic.py
dictionnaire.json
drvm_modeles.py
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
validation.py

tools/tests/interactions/:
__init__.py
__pycache__
test_actions.py

… [738 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/socle.py"}`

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

### 🤖 Assistant

⏵ Lecture des tests existants et de `validation.py` pour le style.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,160p' tools/tests/interactions/test_fuzz_adversarial.py && echo '=====API SOCLE=====' && sed -n '1,180p' tools/tests/interactions/test_api_socle_promotion.py", "description": "Read existing fuzz and socle tests"}`

  ```
#!/usr/bin/env python3
"""test_fuzz_adversarial.py — A30 : fuzz adversarial déterministe des interactions.

Graine unique et fixe : ``random.Random(20261216)``. Chaque test recrée sa propre
instance de générateur pour être indépendant de l'ordre d'exécution.

Couvre :
- formats : 300 chaînes/surfaces adversariales (très longues 5 000 caractères,
  Unicode aléatoire hors substituts, octets nuls ``\\x00``, ``\\r\\n``, guillemets,
  JSON tronqué ``{"type":``, HTML malformé ``<script>``, Markdown malformé
  ``#`` / ``> `` / ``- ``, chaînes vides, espaces seuls, formats inconnus) ;
  ``F.lire``, ``F.miroir`` et ``F.detecte`` ne doivent jamais lever, doivent rendre
  une enveloppe dict avec ``ok`` booléen et un refus nommé (code non vide) si
  ``ok`` est faux, et être déterministes sur deux appels ;
- actions : 100 surfaces aléatoires/invalides sur les trois formats
  (``commande-console``, ``requete-http``, ``evenement-ui``) ; ``A.interpreter``
  ne lève jamais, refuse nommément l'invalide, est déterministe ;
- interaction : 20 séquences aléatoires d'événements (types valides, inconnus et
  quelques formes malformées, surfaces aléatoires) sur deux ``Session()``
  fraîches ; ``evenement`
… [13374 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,140p' tools/tests/interactions/test_i07_robustesse.py && echo '=====VALIDATION=====' && sed -n '1,120p' tools/interactions/validation.py && echo '=====COMMUN REFUS=====' && grep -n \"class Refus\\|SOCLE_CORR\" -n tools/inte … [224 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_i07_robustesse.py — A3/I07 : 60 docs, 3 classes, 5 folds, seuils pré-enregistrés."""
from __future__ import annotations

import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interactions as C  # noqa: E402


class TestRobustesseI07(unittest.TestCase):
    def test_corpus_robuste_deterministe(self):
        a = C.documents_formats_robustes(60)
        b = C.documents_formats_robustes(60)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 60)
        self.assertEqual(len({d["_classe"] for d in a}), 3)
        self.assertEqual(len({d["_fold"] for d in a}), 5)
        for f in range(5):
            self.assertEqual(sum(1 for d in a if d["_fold"] == f), 12)

    def test_mesure_robuste(self):
        m = C.mesurer_robustesse()
        self.assertEqual(m["n_docs"], 60)
        self.assertEqual(len(m["classes"]), 3)
        self.assertEqual(m["folds"], 5)
        self.assertEqual(m["controles"], {k: True for k in m["controles"]})
        r = m["agregats"]
        self.assertLessEqual(r["format_max"
… [6685 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de `commun.py`, du style des fuzz tests récents et des tests socle existants.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/interactions/commun.py && echo '=====FUZZ SHELL HEAD=====' && sed -n '1,90p' tools/tests/interactions/test_fuzz_shell.py && echo '=====FUZZ ARGV HEAD=====' && sed -n '1,80p' tools/tests/interactions/test_fuzz_cli … [66 caractères tronqués]`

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
    
… [7927 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"SOCLE_CORROMPU\\|SOCLE_CORRUPTE\\|0o600\\|0o644\\|S_IMODE\" tools/tests/interactions/ tools/interactions/ docs/produit/interactions.md docs/theorie/interactions-modules.md 2>/dev/null | head -60", "description": "Find refe … [44 caractères tronqués]`

  ```
tools/tests/interactions/test_socle_persistance.py:6:processus sans perte ni doublon, et refus nommé `SOCLE_CORROMPU` d'un fichier corrompu.
tools/tests/interactions/test_socle_persistance.py:90:        self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
tools/tests/interactions/test_socle_persistance.py:94:        large.chmod(0o644)
tools/tests/interactions/test_socle_persistance.py:97:        self.assertEqual(stat.S_IMODE(large.stat().st_mode), 0o600)
tools/tests/interactions/test_socle_persistance.py:147:        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
tools/tests/interactions/test_socle_persistance.py:152:        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
tools/tests/interactions/test_socle_persistance.py:157:        self.assertEqual(ctx.exception.code, "SOCLE_CORROMPU")
tools/tests/interactions/test_socle_persistance.py:167:        self.assertEqual(r["refus"]["code"], "SOCLE_CORROMPU")
tools/tests/interactions/test_cli_persistance.py:62:            self.assertEqual((pathlib.Path(chemin).stat().st_mode & 0o777), 0o600)
tools/tests/interactions/test_sessions_persistance.py:37:            self.assertEqual(oct(chemin.stat().st_mode & 0o777), "0o6
… [1789 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de `test_socle_persistance.py` déjà existant pour éviter les doublons et voir le comportement attendu.

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_socle_persistance.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_socle_persistance.py — A14 : persistance JSONL durable du socle sémantique.
3: 
4: Vérifie : roundtrip persistant exact (objets/lire/decoder/candidats), déduplication sans
5: duplication de ligne, mode 0600 + création du répertoire, append concurrent depuis deux
6: processus sans perte ni doublon, et refus nommé `SOCLE_CORROMPU` d'un fichier corrompu.
7: """
8: from __future__ import annotations
9: 
10: import json
11: import pathlib
12: import stat
13: import subprocess
14: import sys
15: import tempfile
16: import unittest
17: 
18: RACINE = pathlib.Path(__file__).resolve().parents[3]
19: if str(RACINE) not in sys.path:
20:     sys.path.insert(0, str(RACINE))
21: 
22: from tools.interactions import socle as S  # noqa: E402
23: from tools.interactions.commun import Refus  # noqa: E402
24: 
25: 
26: class TestSoclePersistance(unittest.TestCase):
27:     def setUp(self):
28:         self._tmp = tempfile.TemporaryDirectory(prefix="drave_socle_persistance_")
29:         self.tmp = pathlib.Path(self._tmp.name)
30
… [7295 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/interactions/ | tail -25 && python3 --version", "description": "List remaining tests and python version"}`

  ```
test_integration_bout_en_bout.py
test_integration_formats_cli.py
test_interaction.py
test_interfaces.py
test_invariants_registres.py
test_machine_interaction.py
test_modules.py
test_natif_multisurface.py
test_paquet_programme_i.py
test_perf.py
test_promotion.py
test_proprietes_core.py
test_proprietes_formats.py
test_proprietes_promotion.py
test_schemas_commandes.py
test_schemas_json.py
test_serveur_ameliorations.py
test_sessions_persistance.py
test_shell_console.py
test_socle_persistance.py
test_socle.py
test_socle_sidecar.py
test_ui_exemples_http.py
test_ui_exemples.py
test_validation_schemas.py
Python 3.13.18
  ```

### 🤖 Assistant

⏵ Sonde rapide du comportement réel de `Socle` sur tous les cas limites.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib, tempfile, stat, json, copy, time\nfrom tools.interactions import socle as S\nfrom tools.interactions.commun import Refus\n\nwith tempfile.TemporaryDirectory() as td:\n    tmp = pathlib.Path(td)\n     … [3253 caractères tronqués]`

  ```
json_casse   -> Refus SOCLE_CORROMPU (0.0004s)
geant        -> Refus SOCLE_CORROMPU (0.0003s)
utf8         -> Refus SOCLE_CORROMPU (0.0003s)
liste        -> Refus SOCLE_CORROMPU (0.0003s)
chaine       -> Refus SOCLE_CORROMPU (0.0003s)
entier       -> Refus SOCLE_CORROMPU (0.0003s)
sans_id      -> Refus SOCLE_CORROMPU (0.0003s)
id_vide      -> Refus SOCLE_CORROMPU (0.0003s)
id_int       -> Refus SOCLE_CORROMPU (0.0003s)
vide         -> OK n=0 (0.0003s)
espaces      -> OK n=0 (0.0003s)
dup meme objet -> 1 True
dup diff -> 1 True {'code': 'HASH_INVALIDE', 'message': 'objet : sha256/id ne correspondent pas au corps'}
mode apres chargement: 0o644
mode apres enregistrer: 0o600 ok True nouveau True
mode apres doublon: 0o600 ok True nouveau False
vide -> 0
absent -> 0 existe False
creation: True
entre -> False {'code': 'SOCLE_CORROMPU', 'message': '/tmp/tmp4irrv3_t/entre.jsonl ligne 2 illisible : Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() to increase the limit'} inchange True 0.0003s
  ```

### 🤖 Assistant

⏵ Création du test `test_fuzz_socle_fichier.py` avec tous les cas de la mission.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_socle_fichier.py", "content": "#!/usr/bin/env python3\n\"\"\"test_fuzz_socle_fichier.py — A180 : robustesse de `Socle(chemin=...)` face aux JSONL hostiles.\n\nTeste, dans un répertoire temporaire et san … [20716 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_fuzz_socle_fichier.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution du test demandé et mesure du temps.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -f '\\nTEMPS_REEL=%es' python3 -m unittest tools.tests.interactions.test_fuzz_socle_fichier -v 2>&1", "description": "Run the new unittest suite verbosely"}`

  ```
test_controle_negatif_aucune_acceptation_silencieuse (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_controle_negatif_aucune_acceptation_silencieuse) ... ok
test_controle_positif_fichier_valide_accepte (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_controle_positif_fichier_valide_accepte) ... ok
test_doublons_id_dernier_gagnant_sans_crash (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_doublons_id_dernier_gagnant_sans_crash) ... ok
test_enregistrer_sur_fichier_corrompu_entre_temps (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_enregistrer_sur_fichier_corrompu_entre_temps) ... ok
test_fichier_2_objets_0644_resserre_en_0600_par_enregistrer (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_fichier_2_objets_0644_resserre_en_0600_par_enregistrer) ... ok
test_fichier_corrompu_leve_refus_socle_corrompu (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_fichier_corrompu_leve_refus_socle_corrompu) ... ok
test_fichier_vide_et_fichier_absent (tools.tests.interactions.test_fuzz_socle_fichier.TestFuzzSocleFichier.test_fichier_vide_e
… [295 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification que seul le fichier demandé a été créé.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short -- tools/tests/interactions/test_fuzz_socle_fichier.py && ls -l tools/tests/interactions/test_fuzz_socle_fichier.py && git status --short | grep -v '^??' | head -3 >/dev/null; git status --short -- tools/tests/inte … [72 caractères tronqués]`

  ```
?? tools/tests/interactions/test_fuzz_socle_fichier.py
-rw-------. 1 stephane stephane 20156 16 déc 14:35 tools/tests/interactions/test_fuzz_socle_fichier.py
?? tools/tests/interactions/test_fuzz_socle_fichier.py
  ```

### 🤖 Assistant

⏵ Alignement des permissions du nouveau fichier sur celles du dépôt.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod 0644 tools/tests/interactions/test_fuzz_socle_fichier.py && stat -c '%a %n' tools/tests/interactions/test_fuzz_socle_fichier.py tools/tests/interactions/test_fuzz_shell.py && python3 -m unittest tools.tests.interactions.test_fu … [97 caractères tronqués]`

  ```
644 tools/tests/interactions/test_fuzz_socle_fichier.py
600 tools/tests/interactions/test_fuzz_shell.py
----------------------------------------------------------------------
Ran 8 tests in 0.060s

OK
  ```

### 🤖 Assistant

⏵ Envoi du rapport au parent puis synthèse finale.

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A180 terminé — fichier créé uniquement : `tools/tests/interactions/test_fuzz_socle_fichier.py` (unittest stdlib, français, déterministe, répertoire temporaire). Aucun autre fichier touché (ni docs/journal/roadmap/en-cours/AGENTS), aucu … [3587 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Mission A180 terminée.

**Fichier créé (seul fichier touché, non commité)** : `tools/tests/interactions/test_fuzz_socle_fichier.py`

**Commande** : `python3 -m unittest tools.tests.interactions.test_fuzz_socle_fichier -v`
**Résultat** : `Ran 8 tests in 0.061s` — **OK** (0,15 s réel).

**Cas couverts**
1. 21 fichiers corrompus (JSON cassé, entier >4 300 chiffres, UTF-8 invalide, non-objets `[]`/`"x"`/`42`/`null`, `id` absent/non textuel/vide, 6 mélanges valide+corrompu) → `Refus` nommé `SOCLE_CORROMPU`, aucune exception non rattrapée, fichier inchangé.
2. Lignes vides/espaces → ignorées, 0 objet, pas de crash.
3. Doublons d'id (identique ou contenu différent) → dernier gagnant, 1 entrée, dédup sans réécriture, `decoder` rend `HASH_INVALIDE` si contenu incohérent, pas de crash.
4. Permissions 0644 : reste 0644 au chargement seul, resserré en 0600 par `enregistrer` (nouvel objet et doublon, contenu inchangé).
5. Fichier vide → 0 objet ; absent → 0 objet, non créé.
6. Corruption entre ouverture et `enregistrer` (21 variantes) → enveloppe `ok:false`, refus `SOCLE_CORROMPU`, fichier strictement inchangé, aucune exception.
7. Contrôle négatif (aucune acceptation silencieuse) et contrôle positif (fichier valide accepté puis enrichi).

**Bugs produit** : aucun. Deux écarts de libellé mission vs comportement réel, documentés dans le test : le code réel est `SOCLE_CORROMPU` (pas `SOCLE_CORRUPTE`), et les lignes vides/espaces sont ignorées (0 objet) sans `Refus`, conformément au code et cohérent avec le fichier vide.

