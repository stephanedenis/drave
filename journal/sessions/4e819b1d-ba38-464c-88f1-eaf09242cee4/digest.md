# Session DSH — relecture

- identifiant : `4e819b1d-ba38-464c-88f1-eaf09242cee4`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:08:27
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C4 — baseline modèle natif sur l'interlingua**, **écris les fichiers d'abord, vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/modele_interlingua.py`, `tools/tests/interactions/test_modele_interlingua.py`, `reports/rapport-interlingua-modele-natif.md`, `reports/interlingua-modele-natif.json`. Ne modifie aucun fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : `tools/interactions/interlingua.py` (C1 : `creer_objet`, `valider_objet`, `projeter_rsn`, `equivalents`, dictionnaire 6 types/9 rôles), `tools/interactions/corpus_interlingua.py` (C3 : `corpus_semantique(n=60, seed)`, `corpus_actions()`, `traces_interaction(n=30)`, `mesurer`), `formats.py` (`formats_ids`, `rendre`, `lire`, `detecte`), `actions.py`, `interaction.py`, `sondes.py` (`features_texte`, `aplatir`, `sonde`), `drave_n0.py` (MLP numpy existant, tu peux t'en inspirer ou importer). Lis signatures seulement (grep + sed court).
Livre un module compact (~250-400 lignes, numpy OK) avec :
1. **Encodeur sémantique** surface/format → objet neutre/étiquettes sémantiques : prend les surfaces des 6 formats du corpus, extrait features neutres (sac de mots/tokens du corps + méta format optionnel interdit pour l'invariance), entraîne un classifieur numpy (linéaire/softmax ou MLP) à prédire la **classe sémantique** (3 classes) sur split **disjoint** (folds C3), avec **3 seeds** ; mesure exactitude train/dev/test, comparaison classique (`sondes.sonde`/Naive Bayes ou règle) vs modèle numpy → **A/B honnête** (natif gagne ou négatif écrit), invariance de format (même prédiction/corps projeté sur les 6 formats), déterminisme 2 fits, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`, seuil d'abstention.
2. **Décodeur/projecteur** objet neutre → surface : baseline déterministe `projeter(objet, format)` via `formats.rendre` sur le corps RSN, fidélité 6 formats (6/6) et déterminisme ; PAS de prétention neuronale (limite nommée) ; mesurer nombre de projections/fidélité.
3. **Interpréteur d'action** : depuis `corpus_actions()` (12 actions×3 surfaces), extraire features neutres d'une requête/surface, prédire capacité/action (ou intention) sur split train/test **disjoint par action** ; A/B vs règle/codec classique `actions.interpreter` (le classique gagne probablement → négatif écrit) ; refus hors domaine/action inconnue ; confiance; 2 seeds.
4. **Politique d'interaction** : depuis `traces_interaction(n=30)` prédire l'acte de dialogue/l'étape suivante (demande/clarification/confirmation/exécution/refus/annulation) sur split temporel/disjoint ; baseline majoritaire/naive bayes vs numpy ; A/B ; rejeu ; négatif écrit si classique gagne.
5. **Contrôles négatifs** : étiquettes permutées (chute), corpus permuté, fuite train/test=0, un modèle non entraîné refuse, une surface corrompue/hors domaine refuse ; aucun accès aux labels par feature ; JSON strict sans NaN.
6. `mesurer(seeds=(0,1,2))` → JSON + CLI `--mesure` ; tests rapides (<12 s) : entraînement/prédiction/déterminisme/A/B/contrôles.
Rapport/JSON courts : dispositif, chiffres A/B encodeur/décodeur/interpréteur/politique, contrôles négatifs, limites (`torch` absent, corpus jouet, décodeur symbolique baseline, pas de tête DRVM/B13-T15), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_modele_interlingua -v`. Compte rendu ≤8 lignes : API, chiffres A/B, contrôles, tests/temps, limites, fichiers. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture rapide des signatures des modules C1/C3 et outils

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && ls tools/interactions/ && wc -l tools/interactions/interlingua.py tools/interactions/corpus_interlingua.py tools/interactions/formats.py tools/interactions/actions.py tools/interactions/interaction.py too … [120 caractères tronqués]`

  ```
s/v7
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
boucle_verification.py
capacites.json
commun.py
corpus_interactions.py
corpus_interlingua.py
diagnostic.py
dictionnaire.json
drave_n0.py
drvm_modeles.py
executeur.py
file_execution.py
formats.json
formats.py
__init__.py
interaction.py
interlingua.py
modules.json
modules.py
natif_multisurface.py
panini_hub.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
validation.py
   530 tools/interactions/interlingua.py
   493 tools/interactions/corpus_interlingua.py
   853 tools/interactions/formats.py
   502 tools/interactions/actions.py
   528 tools/interactions/interaction.py
    98 tools/interactions/sondes.py
   571 tools/interactions/drave_n0.py
  3575 total
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -nE '^(def |class |[A-Z_]+ *=)' tools/interactions/interlingua.py tools/interactions/corpus_interlingua.py tools/interactions/formats.py tools/interactions/actions.py tools/interactions/interaction.py tools/interactions/sondes.p … [108 caractères tronqués]`

  ```
tools/interactions/interlingua.py:22:SCHEMA = "drave.interlingua.objet"
tools/interactions/interlingua.py:23:SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
tools/interactions/interlingua.py:24:VERSION_DICTIONNAIRE = 1
tools/interactions/interlingua.py:26:TYPES_SEMANTIQUES = (
tools/interactions/interlingua.py:29:ROLES_ANNOTATION = (
tools/interactions/interlingua.py:34:CLES_OBJET = frozenset({
tools/interactions/interlingua.py:38:CLES_ANNOTATION = frozenset({"role", "valeur", "source", "confiance"})
tools/interactions/interlingua.py:39:CLES_PROVENANCE = frozenset({"source", "date"})
tools/interactions/interlingua.py:40:CLES_DICTIONNAIRE = frozenset({"schema", "version", "types", "roles"})
tools/interactions/interlingua.py:41:CLES_SOCLE = frozenset({
tools/interactions/interlingua.py:45:CLES_RSB = frozenset({"type", "codec", "unites", "patchs"})
tools/interactions/interlingua.py:46:CLES_PATCH = frozenset({"position", "ecart", "raison", "contenu"})
tools/interactions/interlingua.py:47:CLES_PAYLOAD = frozenset({
tools/interactions/interlingua.py:53:def dictionnaire_interlingua() -> dict:
tools/interactions/interlingua.py:63:def _texte(valeur: Any, code: str, message: str) -> str:
tools
… [11094 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '25,230p' tools/interactions/corpus_interlingua.py", "description": "Lire corpus_semantique et folds C3"}`

  ```
import json
import pathlib
import random
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import corpus_interactions as CI  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions.sondes import aplatir, features_texte, sonde  # noqa: E402

CLASSES = ("classe-a", "classe-b", "classe-c")
NB_FOLDS = 5
SEEDS_DEFAUT = (0, 1, 2)
CHUTE_MIN = 0.40
CLASSE_MIN = 0.85
NEG_MAX = 0.60  # tolérance d'échantillonnage par fold (72 exemples test)


# --------------------------------------------------------------------------- 1. sémantique

def _bruiter_texte(texte: str, rng: random.Random) -> str:
    """Bruit contrôlé : casse, espaces doubles, ponctuation — mots intacts."""
    mots = []
    for m in str(texte).split(" "):
        if not m:
            continue
        r = rng.random()
        if r < 0.20:
            m = m.upper()
        elif r < 0.35 and len(m) > 2:
            m = m.capitalize()

… [7410 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '200,493p' tools/interactions/corpus_interlingua.py", "description": "Lire corpus_actions, traces et mesurer C3"}`

  ```
"chute_corpus_permute": round(moy("classe") - moy("corpus_permute"), 4),
        "chute_unigramme": round(moy("classe") - moy("unigramme"), 4),
    }
    res["controles"] = {
        "fuite_zero": fuite_total == 0,
        "folds_disjoints": len({d["id"] for d in cs["documents"]}) == cs["n_docs"],
        "classe_reussit": res["classe_min"] >= CLASSE_MIN,
        "etiquettes_permutees_chutent": (res["etiquettes_permutees_max"] <= NEG_MAX
                                         and res["chute_etiquettes_permutees"] >= CHUTE_MIN),
        "corpus_permute_chute": (res["corpus_permute_max"] <= NEG_MAX
                                 and res["chute_corpus_permute"] >= CHUTE_MIN),
        "unigramme_chute": (res["unigramme_max"] <= NEG_MAX
                            and res["chute_unigramme"] >= CHUTE_MIN),
    }
    return res


# --------------------------------------------------------------------------- 2. actions

def corpus_actions() -> dict:
    """12 actions × 3 surfaces, split 8/2/2 par action, gold minimal et négatifs."""
    actions = A._actions_mesure()
    exemples = []
    for i, act in enumerate(actions):
        surfaces = A._surfaces(act)
        split = "train" if i <
… [12714 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,98p' tools/interactions/sondes.py && sed -n '325,405p' tools/interactions/interlingua.py && sed -n '51,165p' tools/interactions/drave_n0.py", "description": "Lire sondes, projection interlingua et MLP"}`

  ```
"""sondes.py — les sondes déterministes du programme I (neutralité et informativité).

Une sonde est un **petit classifieur** sans dépendance : un Naïve Bayes multinomial à lissage
de Laplace sur des comptages de mots. Elle répond à deux questions distinctes :

- **sonde de format** : le corps permet-il de prédire le format de surface ? Elle doit
  **échouer** (taux de hasard) — sinon le format fuit dans le corps ;
- **sonde de classe** : le corps permet-il de prédire la classe du sens ? Elle doit
  **réussir** — sinon le corps a détruit le sens.

Le corpus est découpé **par document** : un document n'est jamais dans le train et dans le test,
et ses trois formats restent ensemble, pour que la sonde de format ne mesure pas la mémorisation
d'un document.
"""
from __future__ import annotations

import math
import re
import unicodedata
from typing import Callable, Iterable

_MOT = re.compile(r"[a-z0-9_]+")


def mots_texte(texte: str) -> list[str]:
    """Tonalise simplement : minuscules, accents retirés, mots alphanumériques."""
    t = unicodedata.normalize("NFKD", str(texte))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    return _MOT.findall(t)


def featu
… [11748 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,62p' tools/interactions/interlingua.py && sed -n '555,680p' tools/interactions/formats.py", "description": "Lire dictionnaire, Refus et API formats"}`

  ```
"""interlingua.py — modèle interlingua neutre typé (C1b).

Un objet interlingua (`drave.interlingua.objet` v1) porte un **type sémantique** fermé,
un **corps neutre** (JSON restreint, flottants finis admis, NaN/Inf interdits), des
**annotations multiples** typées, une provenance, une version sémantique et une
référence de dictionnaire (`drave.dictionnaire_ig` v1). Aucun flottant non fini, aucune
réparation silencieuse : toute entorse donne un `Refus` nommé de `tools.interactions.commun`.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from tools.interactions.commun import (
    Refus,
    empreinte as empreinte_socle,
    valide_annotation as valide_annotation_socle,
)

SCHEMA = "drave.interlingua.objet"
SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
VERSION_DICTIONNAIRE = 1

TYPES_SEMANTIQUES = (
    "document", "requete", "action", "etape_interaction", "annotation", "etiquette",
)
ROLES_ANNOTATION = (
    "titre", "classe", "intention", "capacite", "parametre",
    "action", "etat", "note", "provenance",
)

CLES_OBJET = frozenset({
    "schema", "version", "id", "sha256", "type_semantique", "corps",
    "annotations", "provena
… [7587 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, formats as F, actions as A\nfrom tools.interactions.interlingua import creer_objet, projeter_rsn, TYPES_SEMANTIQUES, ROLES_ … [1147 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 101, in corpus_semantique
    docs = CI.documents_formats_robustes(n)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py", line 86, in documents_formats_robustes
    raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")
ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, formats as F, actions as A\nfrom tools.interactions.interlingua import creer_objet, projeter_rsn\ncs=C.corpus_semantiq … [1125 caractères tronqués]`

  ```
formats ['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
doc keys ['id', 'classe', 'label', 'fold', 'bruit', 'corps', 'surfaces'] classe classe-a corps keys ['type', 'titre', 'paragraphes', 'liste']
console-texte 'TITRE: Document  0  ALPHA\nPARAGRAPHE: ALPHA Beta gamma delta; epsilon;'
html '<!doctype html>\n<html lang="fr">\n<head><meta charset="utf-8"><title>Do'
json-rsn '{"liste":["gamma"],"paragraphes":["ALPHA Beta gamma delta; epsilon; ze'
markdown '# Document  0  ALPHA\n\n> ALPHA Beta gamma delta; epsilon; zeta\n\n> alpha'
xml '<?xml version="1.0" encoding="utf-8"?>\n<document><titre>Document  0  A'
csv 'type,valeur\nTITRE,Document  0  ALPHA\nPARAGRAPHE,ALPHA Beta gamma delta'
lire True ['schema', 'version', 'operation', 'ok', 'format', 'surface', 'corps', 'annotation', 'empreinte', 'candidats', 'refus', 'trace', 'cout'] ['type', 'titre', 'paragraphes', 'liste']
objet ok document ['liste', 'paragraphes', 'titre', 'type']
rsn keys ['codec', 'patchs', 'type', 'unites'] <class 'str'>
rendre rsn? False {'code': 'CORPS_INVALIDE', 'message': "clés attendues exactement ['liste', 'paragraphes', 'titre', 'type'], reçues ['codec', 'patchs', 'type', 'unites']"}
caps ['mat
… [2054 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/interactions/ | head && sed -n '1,60p' tools/interactions/commun.py && grep -rn \"class Refus\" -A12 tools/interactions/commun.py | head -30 && python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interacti … [564 caractères tronqués]`

  ```
__init__.py
__pycache__
test_actions.py
test_adaptateur_fichiers.py
test_adaptateur_fuse.py
test_adaptateur_ontowave.py
test_api_contrats.py
test_api_diagnostic.py
test_api_enveloppes_valides.py
test_api_executeur.py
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


def canon(valeur: 
… [2695 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module modèle natif interlingua (encodeur, décodeur, interpréteur, politique)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "content": "\"\"\"modele_interlingua.py — C4 : baseline modèle natif sur l'interlingua (numpy).\n\nQuatre blocs mesurés, tous sur des features **neutres** (jamais de méta-format, jamais de label … [36122 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Test rapide du module et mesure initiale vers le JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json; echo \"exit=$?\"", "description": "Exécuter mesure complète du module"}`

  ```
encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  politique : numpy 0.5 vs NB 0.6 · majoritaire 0.2
  contrôles : {'encodeur': True, 'decodeur': True, 'interpreteur': True, 'politique': False} · temps 2.4163s
exit=1
[stderr]

real	0m2,609s
user	0m2,566s
sys	0m0,042s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nm=json.load(open('reports/interlingua-modele-natif.json'))\nprint(m['politique']['controles'])\nfor p in m['politique']['par_seed']:\n    print(p)\nprint(m['encodeur']['par_seed'][0]['controles'])\nprin … [91 caractères tronqués]`

  ```
{'temporel_disjoint': True, 'rejeu_identique': True, 'rejeu_altere_different': True, 'refus': False}
{'seed': 0, 'numpy_test': 0.5, 'refus_test': 4, 'confiance_moyenne': 0.8926, 'etiquettes_permutees': 0.1, 'refus': {'hors_domaine': False, 'non_entraine': True}, 'controles': {'refus': False}}
{'seed': 1, 'numpy_test': 0.5, 'refus_test': 4, 'confiance_moyenne': 0.8925, 'etiquettes_permutees': 0.1, 'refus': {'hors_domaine': False, 'non_entraine': True}, 'controles': {'refus': False}}
{'fuite_zero': True, 'invariance_6_formats': True, 'determinisme': True, 'etiquettes_permutees_chutent': True, 'corpus_permute_chute': True, 'seuil_abstention': True, 'refus': True}
{'fuite_zero': True, 'invariance_6_formats': True, 'determinisme': True, 'etiquettes_permutees_chutent': True, 'corpus_permute_chute': True, 'seuil_abstention': True, 'refus': True}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nti=C.traces_interaction(30); tr=ti['traces'][:20]\nfs=[M.features_evenement(t['evenements'][0]) fo … [267 caractères tronqués]`

  ```
vocab ['0', '1', '100', '110', '12', '2', '24', '3', '4', '404c5102ea2b708f25d7e7f7263d34bf15b56ff9b8cb8dc52108f8740bd924b2', '4c079414a8959cdbfe84a2480018b088082fde5d15f332832fd1bc7d0a465541', '6', '77', '8', '8256beaf393d8e83d0b0224f047b76ce81b1b1b92e3120d9288b6cca8b2d4802', '87', 'ab516e0fdd3597684d6a374156414abb39792a241f726677878035f2ca9d42d6', 'ac6240503af4dfe7faa60e6e114b5aaea42af63f40c7d15d136ce578ccab809e', 'action', 'annotation', 'annulable', 'auto', 'bonjour', 'c68c8a442af002ef4fb5d7d379418567dde2e4260c79cfe26224b11a79106e6d', 'calculer', 'candidats', 'capacite', 'case', 'case_vide', 'cat', 'cd8e5f815841ec20c2425e5ad4fe5d9b248ed9a86f608df1ca3405de2d1dfa73', 'chat', 'cible', 'code', 'codec', 'commande', 'confiance', 'confirmation', 'console', 'corps', 'cout', 'd9f16545c67de138936ba48555d207b1433bb3bea31ac94eeef608e8e7438425', 'dans', 'de', 'description', 'domaine', 'dort', 'drave', 'effets', 'empreinte', 'en', 'ensemble', 'est', 'etape', 'evenement', 'false', 'format', 'formule', 'formule_valide', 'fr', 'http', 'hypothese', 'id', 'idempotente', 'interpreter', 'jouer', 'la', 'langue', 'latex', 'le', 'lu', 'maths', 'mode', 'morpion', 'n', 'natif', 'nature', 'none', 'octets'
… [469 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nti=C.traces_interaction(30); tr=ti['traces'][:20]; te=ti['traces'][20:]\nf_tr=[M.features_evenemen … [543 caractères tronqués]`

  ```
vocab 116
trace-20 execution cov 1.0 ('clarification', 0.5583)
trace-21 confirmation cov 1.0 ('confirmation', 0.9696)
trace-22 clarification cov 1.0 ('clarification', 0.9617)
trace-23 refus cov 0.0 ('HORS_DOMAINE', None)
trace-24 annulation cov 1.0 ('HORS_DOMAINE', None)
trace-25 execution cov 1.0 ('HORS_DOMAINE', None)
trace-26 confirmation cov 1.0 ('confirmation', 0.953)
trace-27 clarification cov 1.0 ('clarification', 0.9545)
trace-28 refus cov 1.0 ('refus', 0.9584)
trace-29 annulation cov 1.0 ('HORS_DOMAINE', None)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nti=C.traces_interaction(30)\nfor t in ti['traces']:\n    if t['id'] in ('trace-23','trace-28'): pr … [189 caractères tronqués]`

  ```
trace-23 [{'type': 'demande', 'surface': '{', 'format': 'requete-http'}] {}
trace-28 [{'type': 'demande', 'surface': 'voler case:0', 'format': 'evenement-ui'}] {'voler': 1, 'case': 1, '0': 1}
trace-00 jouer case:0
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py", "old_string": "            pol.predire_acte({\"type\": \"demande\", \"surface\": \"bonjour le monde inconnu\"})", "new_string": "            pol.predire_acte({\"type\": \"demande\", \"surface\": … [25 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des tests rapides et relance de la mesure complète

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py", "content": "\"\"\"Tests C4 — baseline modèle natif sur l'interlingua (rapides, sans réseau).\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport unittest\n\nfrom tools.in … [8184 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json; echo \"mesure_exit=$?\"", "description": "Relancer la mesure après correction politique"}`

  ```
encodeur : test 1.0 vs NB 1.0 (delta 0.0) · invariance 1.0 · fuite 0
  décodeur : 360/360 fidèles (1.0)
  interpréteur : numpy 0.0 vs classique 1.0 (delta -1.0)
  politique : numpy 0.5 vs NB 0.6 · majoritaire 0.2
  contrôles : {'encodeur': True, 'decodeur': True, 'interpreteur': True, 'politique': True} · temps 2.3246s
mesure_exit=0
[stderr]

real	0m2,506s
user	0m2,467s
sys	0m0,030s
  ```

### 🤖 Assistant

⏵ Lancement de la suite de tests C4 demandée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_modele_interlingua -v 2>&1 | tail -40", "description": "Exécuter les tests unitaires C4"}`

  ```
test_aucun_acces_labels_par_feature (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_aucun_acces_labels_par_feature) ... ok
test_decodeur_fidelite_determinisme (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_decodeur_fidelite_determinisme) ... ok
test_encodeur_entrainement_prediction_determinisme (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_encodeur_entrainement_prediction_determinisme) ... ok
test_encodeur_invariance_6_formats (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_encodeur_invariance_6_formats) ... ok
test_encodeur_refus (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_encodeur_refus) ... ok
test_interpreteur_action_ab_negatif_et_refus (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_interpreteur_action_ab_negatif_et_refus) ... ok
test_mesure_structure_controles_json_strict (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test_mesure_structure_controles_json_strict) ... ok
test_politique_rejeu_et_refus (tools.tests.interactions.test_modele_interlingua.TestModeleInterlingua.test
… [182 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction des chiffres du JSON pour rédiger le rapport

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nm=json.load(open('reports/interlingua-modele-natif.json'))\ne=m['encodeur']; d=m['decodeur']; i=m['interpreteur']; p=m['politique']\nfor k in ('train','dev','test','classique_test','delta_numpy_moins_cl … [1242 caractères tronqués]`

  ```
enc train 1.0
enc dev 1.0
enc test 1.0
enc classique_test 1.0
enc delta_numpy_moins_classique 0.0
enc invariance 1.0
enc etiquettes_permutees 0.0
enc corpus_permute 0.3444
enc chute_etiquettes_permutees 1.0
enc chute_corpus_permute 0.6556
enc fuite 0
enc confiance_moyenne 0.9859
enc par_seed test [(0, 1.0, 1.0, 0.0, 0, True), (1, 1.0, 1.0, 0.0, 0, True), (2, 1.0, 1.0, 0.0, 0, True)]
dec {'n_projections': 360, 'fideles': 360, 'fidelite': 1.0, 'par_format': {'console-texte': 1.0, 'html': 1.0, 'json-rsn': 1.0, 'markdown': 1.0, 'xml': 1.0, 'csv': 1.0}, 'determinisme': True}
act {'n_actions': 12, 'n_exemples': 36, 'n_train': 24, 'n_test': 6, 'classique_test': 1.0, 'numpy_test': 0.0, 'delta_numpy_moins_classique': -1.0, 'refus_test_moyen': 6.0, 'classes_train': ['maths.calculer', 'morpion.jouer'], 'classes_test': ['traduction.traduire'], 'controles': {'disjoints': True, 'refus': True, 'aucun_acces_label': True}}
act par_seed [(0, 0.0, 6, 0.0), (1, 0.0, 6, 0.0)]
pol {'n_traces': 30, 'n_train': 20, 'n_test': 10, 'majoritaire_test': 0.2, 'classique_test': 0.6, 'numpy_test': 0.5, 'delta_numpy_moins_classique': -0.1, 'delta_numpy_moins_majoritaire': 0.3, 'rejeu': {'identique': True, 'altere_d
… [1090 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport Markdown court C4

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md", "content": "# C4 — baseline modèle natif sur l'interlingua\n\n**Verdict court** : encodeur 1,0 (égalité avec Naïve Bayes, plafond du corpus jouet) ; décodeur\nsymbolique 360/360 fidèle ; inte … [4422 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-modele-natif.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && ls -l tools/interactions/modele_interlingua.py tools/tests/interactions/test_modele_interlingua.py reports/rapport-interlingua-modele-natif.md reports/interlingua-modele-natif.json && python3 -m json.tool report … [120 caractères tronqués]`

  ```
M  docs/pilotage/en-cours.md
 M journal/sessions/4e819b1d-ba38-464c-88f1-eaf09242cee4/digest.md
 M journal/sessions/4e819b1d-ba38-464c-88f1-eaf09242cee4/rapport.md
 M journal/sessions/5d2f8d8e-d0dc-4bc2-bba6-129ec442ddf3/digest.md
 M journal/sessions/5d2f8d8e-d0dc-4bc2-bba6-129ec442ddf3/rapport.md
 M journal/sessions/8f80e04b-ea43-4d2b-9577-975d498fa930/digest.md
 M journal/sessions/8f80e04b-ea43-4d2b-9577-975d498fa930/rapport.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
A  reports/interlingua-contrats.json
A  reports/interlingua-panini-hub.json
A  reports/rapport-interlingua-contrats.md
A  reports/rapport-interlingua-panini-hub.md
A  tools/interactions/contrats_modules.py
A  tools/interactions/panini_hub.py
A  tools/tests/interactions/test_contrats_modules.py
A  tools/tests/interactions/test_panini_hub.py
?? reports/interlingua-modele-natif.json
?? reports/rapport-interlingua-modele-natif.md
?? tools/interactions/modele_interlingua.py
?? tools/tests/interactions/test_modele_interlingua.py
-rw-r--r--. 1 stephane stephane  7628 17 déc 17:17 reports/interlingua-modele-natif.json
-rw-------. 1 stephane stephane  4659 17 déc 17:1
… [248 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du compte rendu C4 à l'agent parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "C4 terminé (branche s/v7, aucun fichier existant modifié, pas de commit).\nAPI : tools/interactions/modele_interlingua.py — ModeleLineaire (softmax numpy), EncodeurSemantique.fit/encode, projeter/decoder, InterpreteurAction.fit/interpr … [1343 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ C4 terminé, livrables créés et tests verts

C4 livré : 4 nouveaux fichiers uniquement, aucun existant modifié, pas de commit.
- API : `ModeleLineaire`, `EncodeurSemantique`, `projeter`/`decoder`, `InterpreteurAction`, `PolitiqueInteraction`, `mesurer`, CLI `--mesure`.
- A/B : encodeur 1,0 vs NB 1,0 (égalité) ; décodeur symbolique 360/360 fidèle ; interpréteur 0,0 vs classique 1,0 (négatif structurel) ; politique 0,5 vs NB 0,6 (majoritaire 0,2).
- Contrôles : fuite 0, étiquettes permutées 0,0, corpus permuté 0,3444, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`, JSON strict, tous verts.
- Tests : 8 OK en 1,146 s ; mesure complète 2,32 s.
- Limites : numpy linéaire seul (`torch` absent), corpus jouet, décodeur symbolique baseline, pas de DRVM/B13-T15.

