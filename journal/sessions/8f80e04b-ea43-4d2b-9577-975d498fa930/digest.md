# Session DSH — relecture

- identifiant : `8f80e04b-ea43-4d2b-9577-975d498fa930`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:08:27
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C2 — contrats de modules surface/action/interaction**, **écris les fichiers d'abord, vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`, `reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json`. Ne modifie aucun fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : C1 `tools/interactions/interlingua.py` et C3 `tools/interactions/corpus_interlingua.py` existent ; les modules existants sont `formats.py` (`formats_ids`, `lire`, `rendre`, `charger_registre`), `actions.py` (`_actions_mesure`, `_surfaces`, `interpreter`, `valider_parametres`, `capacites_ids`), `interaction.py` (`Session`, `rejouer`). Lis seulement signatures/docstrings (grep + sed court).
Livre un module compact (~250-350 lignes) :
- **Descriptors fermés** de modules : `ModuleSurface` (id format, version, schema de corps/document, domaine `D`, `decoder`, `encoder`, refus), `ModuleAction` (capacite/action, domaine, params schema, pre/postconditions déclaratives, permissions, version), `ModuleInteraction` (actes de dialogue fermés, états, transitions, version) ; `registre_modules()` construit le registre **6 surfaces + 12 actions/3 capacités + 1 module interaction** ; validation fermée : doublons/versions inconnues/domaines vides/champs manquants → refus nommés (`MODULE_INVALIDE`, `MODULE_DUPLIQUE`, `DOMAINE_INVALIDE`, `CONTRAT_INVALIDE`, `VERSION_INVALIDE`…).
- **Conformité** : `verifier_contrat(module, ...)` ; `conformite()` : pour chaque surface, au moins 2 documents neutres (via `corpus_interlingua.corpus_semantique` ou `formats` docs) aller-retour `encoder→decoder` fidèle (corps/doc identique) sur les 6 formats ; pour chaque action, les 3 surfaces `actions.interpreter` produisent la même action neutre/capacité/params et `valider_parametres` accepte ; interaction : actes fermés, transitions valides, trace rejouable ; **contrôles négatifs** : format inconnu, action inconnue, params invalides, double module, version invalide, surface altérée/non UTF-8, acte de dialogue inconnu → refus nommés, comptés.
- **Lien interlingua** : `vers_objet_neutre(surface, format)` ou `depuis_surface` utilisant `interlingua.creer_objet`/`projeter_rsn` si compatible (ou adaptation documentée) ; montrer que les contrats produisent/consomment l'objet neutre sans logique métier dans les surfaces.
- Tests rapides (<12 s) : registre 6/12/1, conformité complète, refus négatifs, déterminisme 2 appels, JSON strict ; mesure nb modules/contrôles/temps/fidélité.
- Rapport/JSON courts : contrat, registre, chiffres, contrôles négatifs, limites (pré/postconditions déclaratives non prouvées formellement, modules existants encapsulés, pas de nouveau format/action), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_contrats_modules -v`. Compte rendu ≤7 lignes : API, registre/conformité, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Inspection rapide des signatures des modules existants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -nE \"^(def |class |    def )\" tools/interactions/formats.py tools/interactions/actions.py tools/interactions/interaction.py tools/interactions/interlingua.py tools/interactions/corpus_interlingua.py | head -80", "description": … [51 caractères tronqués]`

  ```
tools/interactions/formats.py:45:def valide_document(corps: Any) -> dict:
tools/interactions/formats.py:72:class FormatBase:
tools/interactions/formats.py:76:    def capacites(self) -> dict:
tools/interactions/formats.py:79:    def score_detection(self, surface: str) -> float:
tools/interactions/formats.py:82:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:85:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:89:def _echappe_console(s: str) -> str:
tools/interactions/formats.py:93:def _deséchappe_console(s: str) -> str:
tools/interactions/formats.py:114:class ConsoleTexte(FormatBase):
tools/interactions/formats.py:117:    def score_detection(self, surface: str) -> float:
tools/interactions/formats.py:127:    def lire(self, surface: str, langue: str | None = None) -> tuple[dict, str | None]:
tools/interactions/formats.py:149:    def rendre(self, corps: dict, langue: str | None = None) -> str:
tools/interactions/formats.py:156:class _ParseurHtml(HTMLParser):
tools/interactions/formats.py:159:    def __init__(self) -> None:
tools/interactions/formats.py:168:    def han
… [5605 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interactions tools/tests/interactions reports 2>/dev/null | head -60 && git branch --show-current", "description": "List directories and current branch"}`

  ```
reports:
07
07-mesures-couche-commune.md
0x2840-global.json
0x2840-introuvable.json
0x2840.json
100g.json
732147.json
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-hc.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-adaptateur.json
a80-porte-budget.json
a80-porte-bus.json
a80-porte-bus-socket.json
a80-porte-c4-retard.json
a80-porte-consolidation.json
a80-porte-cycle-c2.json
a80-porte-delais.json
a80-porte-flux.json
a80-porte-fusion.json
a80-porte-gain.json
a80-porte-pont.json
a80-porte-profondeur.json
a80-porte-reflexe.json
a80-porte-reparti.json
a80-portes-ppl.json
a80-porte-topologie.json
a80-porte-trace.json
a83a-coupe.json
a83a-flux.json
a83a-pont.json
a83b-decision.json
a83b-lot.json
a83b-regimes.json
a83c-ctx.json
a83c-lot.json
a83-defaut.json
a83d-lot-threads.json
a83e-lot.json
address-map-doc.json
adresse-mif.json
aiguille-30b.md
aiguille-gpt-oss.md
alerte-ppl-73m.json
alignement-3b.json
alignement-7b.json
alignement-verne.md
analyse-litteraire.json
anneau.json
archive
archive-429.json
atomes-niveaux.json
atomes-prediction.json
s/v7
  ```

### 🤖 Assistant

⏵ Lecture ciblée des APIs (registre, actions, interlingua)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '505,660p' tools/interactions/formats.py", "description": "Read formats registre and API"}`

  ```
"json-rsn": JsonRsn,
    "markdown": Markdown,
    "xml": Xml,
    "csv": Csv,
}
_REGISTRE: dict | None = None


# --------------------------------------------------------------------------- le registre

def charger_registre() -> dict:
    """Charge le registre fermé `formats.json` ; une clé ou un format inconnu est refusé."""
    global _REGISTRE
    if _REGISTRE is not None:
        return _REGISTRE
    try:
        data = json.loads(FORMATS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        raise Refus("FORMAT_INCONNU", f"registre des formats illisible : {exc}") from exc
    if not isinstance(data, dict) or set(data) != {"schema", "version", "formats"}:
        raise Refus("FORMAT_INCONNU", "registre des formats : clés fermées attendues")
    if data.get("schema") != "drave.formats" or data.get("version") != 1:
        raise Refus("FORMAT_INCONNU", "registre des formats : schema/version inconnus")
    if not isinstance(data["formats"], list):
        raise Refus("FORMAT_INCONNU", "registre des formats : formats doit être une liste")
    vus: set[str] = set()
    for f in data["formats"]:
        if not isinstance(f, dict) or 
… [6410 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,140p' tools/interactions/actions.py && echo --- && sed -n '255,375p' tools/interactions/actions.py", "description": "Read actions API"}`

  ```
#!/usr/bin/env python3
"""actions.py — I02 : `RSN-action`, registre de capacités et codecs d'action.

Une action est une **opération typée** : un corps `{domaine, nature, verbe, cible, parametres}`
(sans flottant), plus l'enveloppe de sa **capacité** (préconditions, effets, permissions,
confirmation, idempotence, annulation, statut, trace). Trois surfaces pilotes : commande
console, requête HTTP, événement UI. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.2 et la
fiche [`I02-actions.md`](../../docs/pilotage/backlog/I02-actions.md).

Usage :
  python3 -m tools.interactions.actions --porte
  python3 -m tools.interactions.actions --mesure reports/i02-actions.json
  python3 -m tools.interactions.actions --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import shlex
import sys
import unicodedata
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotation, vali
… [11428 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -nE \"^(def |class |    def )\" tools/interactions/interlingua.py tools/interactions/corpus_interlingua.py | head -60 && echo --- && sed -n '1,120p' tools/interactions/interlingua.py && echo --- && sed -n '85,210p' tools/interac … [77 caractères tronqués]`

  ```
tools/interactions/interlingua.py:53:def dictionnaire_interlingua() -> dict:
tools/interactions/interlingua.py:63:def _texte(valeur: Any, code: str, message: str) -> str:
tools/interactions/interlingua.py:73:def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
tools/interactions/interlingua.py:99:def _canon_json(valeur: Any) -> str:
tools/interactions/interlingua.py:107:def _valide_dictionnaire(dico: Any) -> dict:
tools/interactions/interlingua.py:138:def _valide_provenance(prov: Any) -> dict:
tools/interactions/interlingua.py:150:def _valide_annotation(annotation: Any, dico: dict) -> dict:
tools/interactions/interlingua.py:176:def _cle_annotation(a: dict) -> tuple:
tools/interactions/interlingua.py:180:def _valide_annotations(annotations: Any, dico: dict) -> list[dict]:
tools/interactions/interlingua.py:205:def _charge_semantique(obj: dict) -> dict:
tools/interactions/interlingua.py:215:def _sha_semantique(obj: dict) -> str:
tools/interactions/interlingua.py:223:def _construire(type_semantique: Any, corps: Any, annotations: Any,
tools/interactions/interlingua.py:252:def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
too
… [13771 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fonctions interlingua/corpus et de rejouer()

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '250,365p' tools/interactions/interlingua.py && echo === && sed -n '95,145p' tools/interactions/corpus_interlingua.py && echo === && sed -n '219,240p' tools/interactions/corpus_interlingua.py && echo === && sed -n '355,397p' t … [108 caractères tronqués]`

  ```
def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
                provenance: Any = None, dictionnaire: Any = None,
                version: int = 1) -> dict:
    """Crée un objet interlingua canonique avec id/sha256 calculés."""
    return _construire(type_semantique, corps, annotations, provenance,
                       dictionnaire, version)


def valider_objet(obj: Any) -> dict:
    """Valide un objet et rend sa copie canonique ; refuse tout écart nommément."""
    if not isinstance(obj, dict) or set(obj) != CLES_OBJET:
        raise Refus("INTERLINGUA_INVALIDE", "objet : clés fermées attendues")
    if obj.get("schema") != SCHEMA:
        raise Refus("INTERLINGUA_INVALIDE", "objet : schema inconnu")
    dico = _valide_dictionnaire(obj.get("dictionnaire"))
    type_semantique = obj.get("type_semantique")
    if (not isinstance(type_semantique, str)
            or type_semantique not in TYPES_SEMANTIQUES
            or type_semantique not in dico["types"]):
        raise Refus("TYPE_INCONNU", f"type sémantique inconnu : {type_semantique!r}")
    version = obj.get("version")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
 
… [8583 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def rejouer\\|def .*rejou\" tools/interactions/interaction.py && sed -n '/def rejouer/,/^def /p' tools/interactions/interaction.py | head -60 && echo === && sed -n '1,80p' tools/interactions/commun.py && echo === && cat too … [93 caractères tronqués]`

  ```
323:def rejouer(evenements: list[dict], max_noeuds: int = 50) -> list[dict]:
def rejouer(evenements: list[dict], max_noeuds: int = 50) -> list[dict]:
    """Rejoue une séquence d'événements sur une session neuve (déterminisme)."""
    s = Session(max_noeuds=max_noeuds)
    return [s.evenement(e) for e in evenements]


# --------------------------------------------------------------------------- mesure et porte

def _actions_mesure() -> list[dict]:
===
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
      
… [4126 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/interactions/ && grep -rn \"VERIFIER\\|MODULE_\\|CONTRAT_\\|VERSION_\\|DOMAINE_\" tools/interactions/commun.py tools/interactions/formats.py | head -20 && git log --oneline -5", "description": "List tests and recent co … [7 caractères tronqués]`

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
test_api_socle_corrompu.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_api_ttl_quota.py
test_artefacts_socle.py
test_audit_securite.py
test_boucle_verification.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_charge_http_finale.py
test_charge_tls_roles.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_cli_sessions_typed.py
test_coherence_catalogue_diagnostic.py
test_comptes_console.py
test_comptes_magasin.py
test_comptes_pbkdf2.py
test_comptes_serveur.py
test_concurrence_promotion_processus.py
test_concurrence_promotion.py
test_concurrence.py
test_concurrence_sessions.py
test_console_etendue.py
test_corpus_interactions.py
test_corpus_interlingua.py
test_diagnostic.py
test_doc_exemples.py
test_drvm_erreurs.py
test_drvm_modeles.py
test_executeur_12_actions.py
test_executeur.py
test_file_execution.py
test_format_csv.py
test_formats.py
test_format_xml.py
test_format_xml_securite.
… [2526 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification rapide des allers-retours formats/interlingua

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '223,252p' tools/interactions/interlingua.py && sed -n '399,410p' tools/interactions/interlingua.py && python3 - <<'EOF'\nfrom tools.interactions import formats as F, interlingua as IL, corpus_interlingua as CI\nc=CI.corpus_se … [672 caractères tronqués]`

  ```
def _construire(type_semantique: Any, corps: Any, annotations: Any,
                provenance: Any, dictionnaire: Any, version: Any) -> dict:
    dico = _valide_dictionnaire(
        dictionnaire if dictionnaire is not None else dictionnaire_interlingua())
    if (not isinstance(type_semantique, str)
            or type_semantique not in TYPES_SEMANTIQUES
            or type_semantique not in dico["types"]):
        raise Refus("TYPE_INCONNU", f"type sémantique inconnu : {type_semantique!r}")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
        raise Refus("VERSION_INVALIDE", "version : entier >= 1 attendu")
    corps_c = _valeur_neutre(corps, "corps", "CORPS_INVALIDE")
    anns_c = _valide_annotations(annotations, dico)
    prov_c = _valide_provenance(
        provenance if provenance is not None else {"source": "interlingua"})
    base = {
        "schema": SCHEMA,
        "version": version,
        "type_semantique": type_semantique,
        "corps": corps_c,
        "annotations": anns_c,
        "provenance": prov_c,
        "dictionnaire": dico,
    }
    sha = _sha_semantique(base)
    base["sha256"] = sha
    base["id"] = "sha256:" + sh
… [1265 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test des allers-retours avec corpus 15 documents

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport time\nt=time.time()\nfrom tools.interactions import formats as F, interlingua as IL, corpus_interlingua as CI\nc=CI.corpus_semantique(15,seed=0)\nn=0\nfor d in c[\"documents\"]:\n    for fid in F.formats_ids … [691 caractères tronqués]`

  ```
roundtrip ok 90 0.056
deproj eq True
doc 0 corps keys ['type', 'titre', 'paragraphes', 'liste']
  ```

### 🤖 Assistant

⏵ Vérification des types d'événement d'interaction

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,90p' tools/interactions/interaction.py", "description": "Read interaction constants"}`

  ```
#!/usr/bin/env python3
"""interaction.py — I03 : le protocole d'interaction (état + événement → état/action/refus).

Un **état** est une RSN plurielle : des candidats (corps canonique, annotation, statut,
provenance, score), un parent, une profondeur, un budget, un statut et une empreinte (hash des
empreintes des candidats triées). Un **événement** est typé : `demande`, `choix`,
`confirmation`, `interruption`, `annulation`. Le protocole tient la clarification,
la confirmation, l'arrêt explicite, l'historique et le rejeu ; il ne dépend d'aucun transport.
Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
§ 3.3 ; fiche [`I03-interaction.md`](../../docs/pilotage/backlog/I03-interaction.md).

Usage :
  python3 -m tools.interactions.interaction --porte
  python3 -m tools.interactions.interaction --mesure reports/i03-interaction.json
  python3 -m tools.interactions.interaction --demo
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools
… [2468 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du schéma de document de formats.py

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,75p' tools/interactions/formats.py && head -50 tools/interactions/formats.json && sed -n '630,680p' tools/interactions/formats.py", "description": "Read formats document schema and registry file"}`

  ```
#!/usr/bin/env python3
"""formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.

Un **format** est une **surface** comme une langue : il rend un corps neutre en surface et le
relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`. Le contrat est dans
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 3.1 et la
fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).

Usage :
  python3 -m tools.interactions.formats --porte
  python3 -m tools.interactions.formats --mesure reports/i01-formats.json
  python3 -m tools.interactions.formats --demo
"""
from __future__ import annotations

import argparse
import csv
import html as _html
import io
import json
import pathlib
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import (  # noqa: E402
    Refus, canon_json, empreinte, enveloppe, enveloppe_refus, valide_annotat
… [5724 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des codes de refus paramètres/actions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '140,175p' tools/interactions/actions.py && python3 - <<'EOF'\nimport json\nfrom tools.interactions import actions as A\nr=A.interpreter('{\"domaine\":\"traduction\",\"verbe\":\"traduire\",\"cible\":\"texte\",\"parametres\":{\ … [391 caractères tronqués]`

  ```
valeur = int(valeur) if isinstance(valeur, (int, str)) else None
            except (TypeError, ValueError) as exc:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier") from exc
            if valeur is None:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un entier")
            if "min" in schema and valeur < schema["min"]:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} < {schema['min']}")
            if "max" in schema and valeur > schema["max"]:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} > {schema['max']}")
        elif typ == "bool":
            if isinstance(valeur, bool):
                pass
            elif str(valeur).strip().lower() in ("true", "1", "oui"):
                valeur = True
            elif str(valeur).strip().lower() in ("false", "0", "non"):
                valeur = False
            else:
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être un booléen")
        else:
            if not isinstance(valeur, str):
                raise Refus("PARAMETRE_INVALIDE", f"{cle} doit être une chaîne")
        if "enum" in schema and valeur not in schema["enum"]:
            raise 
… [769 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module contrats_modules.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "content": "#!/usr/bin/env python3\n\"\"\"contrats_modules.py — C2 : contrats fermés de modules surface / action / interaction.\n\nDécrit les modules existants (`formats.py`, `actions.py`, `intera … [26833 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de l'import et nettoyage de la boucle surfaces

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "old_string": "from tools.interactions.commun import CLES_DOCUMENT if False else Refus  # noqa: E402\nfrom tools.interactions.commun import canon_json  # noqa: E402", "new_string": "from tools.int … [57 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "old_string": "        fuseaux: dict[str, tuple[int, int]] = {}\n        for d in docs:\n            surf = d[\"surfaces\"][fid]\n            dec = sm.decoder(surf)\n            enc = sm.encoder(d … [1191 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution du module pour vérifier la conformité

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfrom tools.interactions import contrats_modules as C\nm=C.mesurer()\nprint(\"ok\",m[\"ok\"],\"temps\",m[\"temps_s\"],\"modules\",m[\"modules\"],\"controles\",m[\"controles\"])\nprint(\"surfaces\", {k:v … [383 caractères tronqués]`

  ```
ok False temps 0.0387 modules {'surfaces': 6, 'actions': 12, 'capacites': 3, 'interaction': 1} controles 148
surfaces {'n': 6, 'documents': 15, 'controles': 90, 'fideles': 90, 'fidelite': 1.0, 'ok': True}
actions {'n': 12, 'capacites': 3, 'controles': 36, 'conformes': 12, 'ok': True}
interaction {'n': 1, 'actes': 5, 'etats': 6, 'transitions': 18, 'traces': 5, 'rejouables': 5, 'actes_fermes': True, 'ok': True}
interlingua {'formats': 6, 'controles': 6, 'conformes': 6, 'ok': True}
negatifs [('format_inconnu', 'FORMAT_INCONNU', True), ('action_inconnue', 'ACTION_INCONNUE', True), ('params_invalides', 'PARAMETRE_INVALIDE', True), ('double_module', 'MODULE_DUPLIQUE', True), ('version_invalide', 'VERSION_INVALIDE', True), ('surface_non_utf8', 'FORMAT_ILLISIBLE', True), ('surface_alteree', None, False), ('acte_dialogue_inconnu', 'EVENEMENT_INCONNU', True), ('domaine_vide', 'DOMAINE_INVALIDE', True), ('champ_manquant', 'MODULE_INVALIDE', True), ('contrat_invalide', 'CONTRAT_INVALIDE', True)]
  ```

### 🤖 Assistant

⏵ Recherche d'une surface altérée refusée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nfrom tools.interactions import formats as F\nfor s,f in [(\"<h1>titre</h1><script>x</script>\",\"html\"),(\"<racine><inconnu/></racine>\",\"xml\"),(\"a,b\",\"csv\"),('{\"pas\":\"document\"}',\"json-rsn\"),(\"PARAGR … [188 caractères tronqués]`

  ```
html False FORMAT_ILLISIBLE
xml False FORMAT_ILLISIBLE
csv False FORMAT_ILLISIBLE
json-rsn False CORPS_INVALIDE
console-texte False FORMAT_ILLISIBLE
  ```

### 🤖 Assistant

⏵ Correction de la surface altérée et écriture des tests

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "old_string": "        _negatif(\"surface_alteree\", \"FORMAT_ILLISIBLE\",\n                 lambda: F.lire(\"<h1>titre</h1>\", \"html\")),", "new_string": "        _negatif(\"surface_alteree\", \ … [105 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py has been updated successfully.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_contrats_modules.py", "content": "\"\"\"Tests C2 — contrats fermés de modules surface / action / interaction.\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimport time\nimport uni … [8390 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_contrats_modules.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement de la suite de tests contrats_modules

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_contrats_modules -v", "description": "Run contracts module unit tests"}`

  ```
[stderr]
test_conformite_complete (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_conformite_complete) ... ok
test_determinisme_json_strict_et_mesure (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_determinisme_json_strict_et_mesure) ... ok
test_interlingua_surfaces (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_interlingua_surfaces) ... ok
test_refus_negatifs (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_refus_negatifs) ... ok
test_registre_6_12_3_1 (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_registre_6_12_3_1) ... ok
test_validation_fermee (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_validation_fermee) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.164s

OK

real	0m0,328s
user	0m0,299s
sys	0m0,027s
  ```

### 🤖 Assistant

⏵ Vérification finale des fichiers et de l'état git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/interactions/contrats_modules.py tools/tests/interactions/test_contrats_modules.py reports/rapport-interlingua-contrats.md && head -c 400 reports/interlingua-contrats.json && echo && git status --short", "description": "C … [42 caractères tronqués]`

  ```
530 tools/interactions/contrats_modules.py
  180 tools/tests/interactions/test_contrats_modules.py
   59 reports/rapport-interlingua-contrats.md
  769 total
{"actions":{"capacites":3,"conformes":12,"controles":36,"n":12,"ok":true},"controles":148,"incertitudes":["un format plus permissif pourrait rendre un corps identique sans être fidèle au sens","les préconditions/effets ne sont pas exécutés : seule leur déclaration est vérifiée","une trace hors corpus pourrait emprunter une transition non déclarée"],"interaction":{"actes":5,"actes_fermes"
?? reports/interlingua-contrats.json
?? reports/interlingua-panini-hub.json
?? reports/rapport-interlingua-contrats.md
?? reports/rapport-interlingua-panini-hub.md
?? tools/interactions/contrats_modules.py
?? tools/interactions/panini_hub.py
?? tools/tests/interactions/test_contrats_modules.py
?? tools/tests/interactions/test_panini_hub.py
  ```

### 🤖 Assistant

⏵ Compactage des transitions et ajout du champ contrat au JSON

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "old_string": "def _transitions() -> tuple[dict, ...]:\n    \"\"\"Transitions déclaratives du protocole d'interaction (traces du corpus couvertes).\"\"\"\n    return (\n        {\"de\": \"ouvert\" … [2631 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py", "old_string": "    return {**c, \"temps_s\": round(time.perf_counter() - t0, 4),\n            \"limites\": list(LIMITES), \"incertitudes\": list(INCERTITUDES)}", "new_string": "    return {**c, \" … [675 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/contrats_modules.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_contrats_modules.py", "old_string": "import json\nimport pathlib\nimport time\nimport unittest\nfrom unittest import mock\n\nfrom tools.interactions import actions as A\nfrom tools.interactions import contra … [148 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_contrats_modules.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance des tests et vérification des rapports

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m unittest tools.tests.interactions.test_contrats_modules -v && wc -l tools/interactions/contrats_modules.py && python3 -c \"import json; d=json.load(open('reports/interlingua-contrats.json')); print(sorted(d)); print(d['mod … [252 caractères tronqués]`

  ```
534 tools/interactions/contrats_modules.py
['actions', 'contrat', 'controles', 'incertitudes', 'interaction', 'interlingua', 'limites', 'modules', 'negatifs', 'ok', 'registre', 'schema', 'surfaces', 'temps_s', 'temps_tests_s', 'version']
{'actions': 12, 'capacites': 3, 'interaction': 1, 'surfaces': 6} 148 1.0 11 0.0377
?? reports/interlingua-contrats.json
?? reports/rapport-interlingua-contrats.md
?? tools/interactions/contrats_modules.py
?? tools/tests/interactions/test_contrats_modules.py
[stderr]
test_conformite_complete (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_conformite_complete) ... ok
test_determinisme_json_strict_et_mesure (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_determinisme_json_strict_et_mesure) ... ok
test_interlingua_surfaces (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_interlingua_surfaces) ... ok
test_refus_negatifs (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_refus_negatifs) ... ok
test_registre_6_12_3_1 (tools.tests.interactions.test_contrats_modules.TestContratsModules.test_registre_6_12_3_1) ... ok
test_validation_fermee (tools.tests.interaction
… [172 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "C2 terminé (branche s/v7, aucun fichier existant modifié, pas de commit).\n- API : `tools/interactions/contrats_modules.py` — `ModuleSurface`/`ModuleAction`/`ModuleInteraction`, `registre_modules`, `valider_module`, `valider_registre`, … [1385 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Livraison du compte rendu C2

- **API** : `tools/interactions/contrats_modules.py` expose `ModuleSurface`, `ModuleAction`, `ModuleInteraction`, `registre_modules`, `valider_module`, `valider_registre`, `verifier_contrat`, `conformite`, `mesurer`, `json_strict`, `vers_objet_neutre`, `depuis_objet_neutre`.
- **Registre** : 6 surfaces, 12 actions / 3 capacités, 1 interaction ; refus fermés `MODULE_INVALIDE`, `MODULE_DUPLIQUE`, `DOMAINE_INVALIDE`, `CONTRAT_INVALIDE`, `VERSION_INVALIDE`.
- **Conformité** : 148 contrôles, `ok=true` — surfaces 90/90 fidèles (1,0), actions 12/12 (36 interprétations), interaction 5/5 traces rejouables, interlingua 6/6, négatifs 11/11 refus nommés attendus.
- **Tests** : 6 tests OK en 0,17 s, déterminisme et JSON strict vérifiés.
- **Limites** : pré/postconditions déclaratives non prouvées, modules existants encapsulés, pas de nouveau format/action, seed fixe.
- **Fichiers** : `tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`, `reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json` — aucune modification existante, aucun commit.

