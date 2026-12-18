# Session DSH — relecture

- identifiant : `46e5043e-a4e5-42ce-a961-914f4c106313`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 21:29:18
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **T-5 — gold de référence T15/B13 minimal (non humain) et protocole de gold humain**, ≤15 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/gold_reference.py`, `tools/tests/interactions/test_gold_reference.py`, `reports/rapport-interlingua-gold-reference.md`, `reports/interlingua-gold-reference.json`. Ne modifie AUCUN fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : B13/T15 = gold de pensée / gold humain toujours absent (limite nommée dans I09/I13) ; on ne fabrique PAS de gold humain. On livre un **gold de référence non humain** clairement étiqueté `humain=false`, traçable, reproductible, avec un **protocole** pour le futur gold humain (double annotation, adjudication, désaccord, provenance, licence).
Objectif :
- Module `gold_reference.py` : construit un gold de référence à partir des sources déterministes existantes — C3 `corpus_interlingua` (documents/formats/classes, exemples d'actions stratifiés, traces d'interaction) et C3d `corpus_reel_interlingua` si disponible (documents réels/provenance) — avec champs : `schema`, `version`, `humain: false`, `source`, `provenance`, `tache` (`classe_document`, `action_stratifiee`, `dialogue`), `entree`, `cible`, `split` (train/dev/test disjoint), `licence/usage`, `revue_humaine: "absente"`.
- **Protocole T15/B13** : structure/fiche de spécification (dans le module/rapport) : définition des tâches de pensée/action, unités d'annotation, double codage + adjudication (accord attendu, kappa ou accord brut), désaccords conservés, split tenu à l'écart, provenance, embargo/version, critères de remplacement du gold de référence ; échantillon minimal prêt à annoter (ex. 20-30 items) exporté en JSON/JSONL dans le rapport ou fonction `echantillon_annotation_humaine(n=30)` (ne pas écrire hors tmpdir dans les tests).
- **Contrôles négatifs** : tentative de marquer `humain=true` refusée (`GOLD_HUMAIN_NON_FOURNI`/refus nommé), fuite train/test=0, labels permutés → chute mesurée, gold vide/invalide refusé, provenance manquante refusée, déterminisme 2 appels, JSON strict sans NaN ; tests <12s.
- API : `gold_reference()`, `echantillon_annotation_humaine(n=30)`, `valider_gold(g)`, `mesurer()`/CLI `--mesure` ; JSON strict ; aucune écriture reports/ par tests (tmpdir).
- Rapport/JSON : dispositif, tailles par tâche/split, sources/provenance, protocole humain (étapes, accord, adjudication), contrôles, limites (gold non humain, corpus synthétique/réel borné, pas de validation humaine, dérive possible), ce qui pourrait être faux. Ne prétends jamais que c'est B13/T15 humain.
Lance `python3 -m unittest tools.tests.interactions.test_gold_reference -v` + `bash tools/porte-interlingua.sh` (ne modifie pas la porte ; signale juste le test). Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤7 lignes : API, tailles/protocole, contrôles, tests/porte/temps, limites, fichiers. Ne commit pas.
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

⏵ Exploring existing C3/C3d interlingua modules and repo conventions

- **bash** `{"command": "ls tools/interactions/ tools/tests/interactions/ reports/ | head -100; echo ---; git status --short; echo ---; git branch --show-current", "description": "List interactions tools, tests, reports, git status"}`

  ```
reports/:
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
atomes-prediction-mesures.json
b102bis-capacite.jso
… [2574 caractères tronqués]
  ```

- **glob** `{"pattern": "tools/**/*interlingua*.py"}`

  ```
tools/interactions/interlingua.py
tools/tests/interactions/test_interlingua.py
tools/interactions/parcours_interlingua.py
tools/tests/interactions/test_parcours_interlingua.py
tools/tests/interactions/test_interlingua_proprietes.py
tools/interactions/corpus_interlingua.py
tools/tests/interactions/test_corpus_interlingua.py
tools/tests/interactions/test_modele_interlingua.py
tools/interactions/modele_interlingua.py
tools/tests/interactions/test_corpus_reel_interlingua.py
tools/interactions/corpus_reel_interlingua.py
tools/tests/interactions/test_modele_torch_interlingua.py
tools/interactions/modele_torch_interlingua.py
  ```

- **bash** `{"command": "sed -n 1,220p tools/interactions/corpus_interlingua.py; echo '=====REEL====='; sed -n 1,220p tools/interactions/corpus_reel_interlingua.py", "description": "Read C3 and C3d corpus modules"}`

  ```
#!/usr/bin/env python3
"""corpus_interlingua.py — C3b : corpus/gold interlingua (sémantique, actions, traces).

Trois corpus synthétiques déterministes construits par le code, sans réseau ni dépendance :

1. `corpus_semantique(n=60, seed=0)` : documents neutres à 3 classes lexicales, rendus
   dans les 6 formats (`formats.rendre`), variantes bruitées contrôlées (casse, espaces,
   ponctuation, seed), labels `{type, classe}`, 5 folds disjoints par document.
2. `corpus_actions()` : 12 actions canoniques × 3 surfaces (`actions._surfaces`), exemples
   `{capacite, action, surface, format, params, neutre}`, split déterministe par action
   (8/2/2), contrôles négatifs (action inconnue, paramètres invalides, surface corrompue).
   Gold minimal : `{capacite, params}` ; **T15/B13 absents** (limite déclarée).
3. `traces_interaction(n=60)` : traces déterministes via `interaction.Session`
   (demande → clarification/confirmation → exécution/refus/annulation) ; événements
   rejouables par `interaction.rejouer`, rejeu identique et rejeu altéré différent ;
   couverture des 6 actes (demande, clarification, confirmation, exécution, refus,
   annulation), familles équilibrées.
4. `exemples_actions
… [16455 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,200p tools/porte-interlingua.sh; echo ===; grep -rn \"B13\\|T15\\|gold\" docs/pilotage/backlog/I13-interlingua-semantique.md docs/pilotage/interlingua-6-chantiers.md | head -40", "description": "Read gate script and B13/T15 context"}`

  ```
#!/bin/bash
# porte-interlingua.sh — I-8 : porte de conformité Interlingua.
#
# Ce qu'elle verrouille (6 chantiers) :
#   1. tests unitaires des six modules Interlingua (interlingua, corpus, contrats,
#      panini_hub, boucle_verification, modele_interlingua) ;
#   2. modules importables, 6 formats au registre, 12 actions / 3 capacités,
#      1 interaction, équivalents + projection RSN, rapports JSON stricts ;
#   3. contrôle négatif : objet hash altéré et requête d'action invalide refusés ;
#   4. temps total et ligne finale verte, code non nul sinon.
set -euo pipefail
cd "$(dirname "$0")/.."

T0=$(date +%s%N)
echo "=== PORTE INTERLINGUA — CONFORMITÉ I-8 ==="

echo "[1/3] tests Interlingua (6 chantiers)"
LOG=$(mktemp)
trap 'rm -f "$LOG"' EXIT
if ! python3 -m unittest \
  tools.tests.interactions.test_interlingua \
  tools.tests.interactions.test_corpus_interlingua \
  tools.tests.interactions.test_contrats_modules \
  tools.tests.interactions.test_panini_hub \
  tools.tests.interactions.test_boucle_verification \
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes tools.tests.i
… [7877 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"^def \\|^SCHEMA\\|^VERSION\\|return {\" tools/interactions/corpus_interlingua.py tools/interactions/corpus_reel_interlingua.py; echo ====; sed -n 220,520p tools/interactions/corpus_interlingua.py", "description": "Inspect corpus functions and output shapes"}`

  ```
tools/interactions/corpus_interlingua.py:66:def _bruiter_texte(texte: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:89:def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
tools/interactions/corpus_interlingua.py:90:    return {
tools/interactions/corpus_interlingua.py:98:def _folds_par_seed(docs: list[dict], seed: int) -> dict[int, int]:
tools/interactions/corpus_interlingua.py:113:def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
tools/interactions/corpus_interlingua.py:140:    return {
tools/interactions/corpus_interlingua.py:158:def _evaluer_seed(n: int, seed: int) -> dict:
tools/interactions/corpus_interlingua.py:231:def _synonymes_classe(classe: str) -> dict[str, str]:
tools/interactions/corpus_interlingua.py:234:    return {vocab[i]: vocab[(i + 1) % len(vocab)] for i in range(len(vocab))}
tools/interactions/corpus_interlingua.py:237:def _synonymes_texte(texte: str, classe: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:259:def _bruiter_texte_ambigu(texte: str, classe: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:268:def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> 
… [18116 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p tools/interactions/commun.py; echo ====; sed -n 1,130p tools/tests/interactions/test_corpus_reel_interlingua.py; echo ====; cat reports/interlingua-corpus-reel.json | head -60", "description": "Read Refus class, test style, report example"}`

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
    
… [10325 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 520,625p tools/interactions/corpus_interlingua.py; sed -n 754,830p tools/interactions/corpus_interlingua.py; echo ====REEL; sed -n 272,300p tools/interactions/corpus_reel_interlingua.py; sed -n 354,455p tools/interactions/corpus_reel_interlingua.py", "description": "Inspect strat … [44 caractères tronqués]`

  ```
if pv is not None:
                act2 = {"domaine": act["domaine"], "verbe": act["verbe"],
                        "cible": act["cible"], "parametres": pv}
                surf_p = A._surfaces(act2)[fid]
                r_p = A.interpreter(surf_p, fid)
                if not r_p["ok"] or r_p["capacite"] != r_base["capacite"]:
                    raise RuntimeError(f"stratifié : variante params invalide {i} {fid}")
                exemples.append({
                    "id": f"strat-{split}-{i:02d}-params-{fid}", "index_action": i,
                    "split": split, "variante": "params", "surface": surf_p,
                    "format": fid, "capacite": r_p["capacite"], "action": _label_action(r_p),
                    "params": r_p["corps"]["parametres"], "neutre": True,
                    "confirmation": bool(r_p["confirmation"]),
                })
    splits = {s: sorted({e["index_action"] for e in exemples if e["split"] == s})
              for s in SPLITS_ACTIONS}
    toutes = set(range(len(actions)))
    cles = {s: {(e["surface"], e["format"]) for e in exemples if e["split"] == s}
            for s in SPLITS_ACTIONS}
    ids = {s: {e["id"] for e in exemples if e["split"] ==
… [13882 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/ | grep -i \"interlingua\\|gold\"; echo ===; grep -rn \"gold\" reports/rapport-interlingua-synthese.md docs/pilotage/backlog/I13-interlingua-semantique.md | head -30; echo ===; sed -n 1,80p reports/rapport-interlingua-synthese.md", "description": "Check existing reports and I … [17 caractères tronqués]`

  ```
banc-perplexite-gold.json
interlingua-audit.json
interlingua-contrats.json
interlingua-corpus.json
interlingua-corpus-reel.json
interlingua-decodeur-appris.json
interlingua-drvm-torch.json
interlingua-modele.json
interlingua-modele-natif.json
interlingua-panini-hub.json
interlingua-parcours.json
interlingua-porte.json
interlingua-synthese.json
interlingua-torch.json
interlingua-verification.json
pensee-gold-200.json
pensee-gold-342.json
pensee-gold-anglais.json
pensee-gold-cascade-200.json
pensee-gold-cascade.json
pensee-gold-complexes100.json
pensee-gold-complexes20.json
pensee-gold-complexes50.json
pensee-gold-complexes.json
pensee-gold-discours.json
pensee-gold-gele.json
pensee-gold-gp-corrige.json
pensee-gold-linguistique.json
pensee-gold-neuronal.json
pensee-gold-pragmatique.json
pensee-gold-reel-cascade.json
pensee-gold-split.json
pensee-gold-subsets.json
pensee-gold-syntagmes.json
rapport-gold-452.json
rapport-gold-452.md
rapport-gold-anglais.md
rapport-gold-gp-corrige.md
rapport-gold-reel-50.json
rapport-gold-reel-50.md
rapport-gold-split.md
rapport-interlingua-audit.md
rapport-interlingua-contrats.md
rapport-interlingua-corpus.md
rapport-interlingua-corpus-reel.md
rapport-
… [10286 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,180p tools/interactions/sondes.py; echo ===; grep -n \"famille\\|FAMILLES\" tools/interactions/corpus_interlingua.py | head -30", "description": "Inspect probe helper and trace families"}`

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
… [4022 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 930,1010p tools/interactions/corpus_interlingua.py; echo ====; sed -n 820,900p tools/interactions/corpus_reel_interlingua.py; echo ====; python3 - <<'PY'\nimport time\nfrom tools.interactions import corpus_interlingua as CI, corpus_reel_interlingua as CR\nt=time.perf_counter(); c … [558 caractères tronqués]`

  ```
"pas de gold humain, pas de T15/B13",
            "gold actions dérivé mécaniquement de actions.interpreter (circulaire)",
            "exemples stratifiés et variantes bruitées dérivés du registre fermé",
            "traces issues d'actions canoniques du registre (pas de langage libre)",
            "acte demande présent dans toutes les traces (équilibre des 5 familles de sortie)",
        ],
    }


def _json_strict(valeur: Any) -> str:
    return json.dumps(valeur, ensure_ascii=False, indent=1, allow_nan=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(_json_strict(m), encoding="utf-8")
        s, ac, tr = m["semantique"], m["actions"], m["traces"]
        print(f"  sémantique : {s['n_docs']} docs × 6 formats × {len(s['seeds'])} seeds"
              f" = {s['n_surfaces_total']} surfaces · fuite {s['fuite']}"
              f" · classe min {s['classe_min']}")
        print(f"  co
… [4783 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as CI, corpus_reel_interlingua as CR\nfrom tools.interactions.sondes import sonde, features_texte, aplatir\n# dialogue\nti=CI.traces_interaction(30)\ntr=[]; te=[]\ncomp={}\nfor t in ti['traces']:\n    fam=t['famille'];  … [2451 caractères tronqués]`

  ```
dialogue 0.8 0.0 chute 0.8 classes ['annulation', 'clarification', 'confirmation', 'execution', 'refus']
reel 0.7111 0.1 chute 0.6111
synth 1.0 0.0 chute 1.0
actions 1.0 0.0 chute 1.0
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite T-5 : écris gold_reference.py + test + rapport/JSON directement (gold non humain, protocole, contrôles), lance test, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Writing the gold_reference module with protocol, controls and CLI

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/gold_reference.py", "content": "#!/usr/bin/env python3\n\"\"\"gold_reference.py — T-5 : gold de référence interlingua **non humain** + protocole humain.\n\nCe module ne fabrique **jamais** de gold humain. Il assemble u … [41510 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/gold_reference.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Writing tests for gold construction, protocol, and negative controls

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_gold_reference.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests T-5 — gold de référence interlingua non humain + protocole T15/B13.\"\"\"\nfrom __future__ import annotations\n\nimport copy\nimport json\n … [10588 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_gold_reference.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running the new gold_reference unit tests

- **bash** `{"command": "python3 -m unittest tools.tests.interactions.test_gold_reference -v", "description": "Run gold_reference unit tests", "timeoutMs": 120000}`

  ```
[stderr]
test_champs_humain_false_et_provenance (tools.tests.interactions.test_gold_reference.TestGoldReference.test_champs_humain_false_et_provenance) ... ok
test_cli_mesure_ecrit_tmpdir_json_strict (tools.tests.interactions.test_gold_reference.TestGoldReference.test_cli_mesure_ecrit_tmpdir_json_strict) ... ok
test_controles_negatifs_refus_nommes (tools.tests.interactions.test_gold_reference.TestGoldReference.test_controles_negatifs_refus_nommes) ... ok
test_determinisme_et_json_strict (tools.tests.interactions.test_gold_reference.TestGoldReference.test_determinisme_et_json_strict) ... ok
test_echantillon_annotation_humaine_jsonl (tools.tests.interactions.test_gold_reference.TestGoldReference.test_echantillon_annotation_humaine_jsonl) ... ok
test_labels_permutes_chutent (tools.tests.interactions.test_gold_reference.TestGoldReference.test_labels_permutes_chutent) ... ok
test_rapport_et_json_livres_si_presents (tools.tests.interactions.test_gold_reference.TestGoldReference.test_rapport_et_json_livres_si_presents) ... ok
test_sources_c3_et_c3d_tailles (tools.tests.interactions.test_gold_reference.TestGoldReference.test_sources_c3_et_c3d_tailles) ... ok
test_split_disjoint_fuite_zero 
… [200 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Generating the strict JSON measurement report

- **bash** `{"command": "python3 -m tools.interactions.gold_reference --mesure reports/interlingua-gold-reference.json", "description": "Generate gold reference JSON report", "timeoutMs": 120000}`

  ```
{
 "ok": true,
 "rapport": "reports/interlingua-gold-reference.json",
 "items": 1014,
 "par_tache": {
  "classe_document": {
   "total": 900,
   "par_split": {
    "train": 396,
    "dev": 252,
    "test": 252
   }
  },
  "action_stratifiee": {
   "total": 84,
   "par_split": {
    "train": 28,
    "dev": 28,
    "test": 28
   }
  },
  "dialogue": {
   "total": 30,
   "par_split": {
    "train": 20,
    "dev": 5,
    "test": 5
   }
  }
 },
 "controles": {
  "humain_true_refuse": true,
  "humain_item_true_refuse": true,
  "fuite_train_test_zero": true,
  "gold_vide_refuse": true,
  "gold_invalide_refuse": true,
  "provenance_manquante_refusee": true,
  "fuite_refusee": true,
  "revue_humaine_affirmee_refusee": true,
  "labels_permutes_chutent": true,
  "determinisme_deux_appels": true,
  "json_strict": true,
  "echantillon_valide": true,
  "revue_humaine_absente": true,
  "gold_valide": true
 },
 "temps_s": 1.004
}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nm=json.load(open('reports/interlingua-gold-reference.json'))\nprint(json.dumps({'chiffres':m['chiffres'],'probes':m['labels_permutes'],'temps_s':m['temps_s'],'sha':m['gold_sha256'],'sources':m['provenance']['sources'],'echantillon':m['echantillon']['repart … [99 caractères tronqués]`

  ```
{
 "chiffres": {
  "items": 1014,
  "par_tache": {
   "classe_document": {
    "total": 900,
    "par_split": {
     "train": 396,
     "dev": 252,
     "test": 252
    }
   },
   "action_stratifiee": {
    "total": 84,
    "par_split": {
     "train": 28,
     "dev": 28,
     "test": 28
    }
   },
   "dialogue": {
    "total": 30,
    "par_split": {
     "train": 20,
     "dev": 5,
     "test": 5
    }
   }
  },
  "par_split": {
   "train": 444,
   "dev": 285,
   "test": 285
  },
  "par_source": {
   "corpus_interlingua.corpus_semantique": 360,
   "corpus_reel_interlingua.corpus_reel": 540,
   "corpus_interlingua.exemples_actions_stratifies": 84,
   "corpus_interlingua.traces_interaction": 30
  },
  "echantillon": 30,
  "echantillon_repartition": {
   "classe_document": 10,
   "action_stratifiee": 10,
   "dialogue": 10
  }
 },
 "probes": {
  "classe_document": {
   "tache": "classe_document",
   "par_source": {
    "corpus_interlingua.corpus_semantique": {
     "n_train": 216,
     "n_test": 72,
     "reference": 1.0,
     "permutees": 0.0,
     "chute": 1.0,
     "classes": [
      "classe-a",
      "classe-b",
      "classe-c"
     ]
    },
    "corpus_reel_interlingua.corpus_r
… [3279 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the markdown report with protocol and measured controls

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-gold-reference.md", "content": "# T-5 — Gold de référence interlingua **non humain** et protocole T15/B13\n\n> **En une ligne** : un gold de **référence non humain** (`humain=false`,\n> `revue_humaine=\"absent … [7923 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-gold-reference.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running final unit tests, the Interlingua gate, and git status check

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_gold_reference -v; echo '=== PORTE ==='; time bash tools/porte-interlingua.sh; echo '=== STATUS ==='; git status --short", "description": "Run tests, gate, and verify changed files", "timeoutMs": 180000}`

  ```
=== PORTE ===
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
=== STATUS ===
 M docs/pilotage/en-cours.md
 M tools/porte-interlingua.sh
?? reports/interlingua-gold-reference.json
?? reports/rapport-interlingua-gold-reference.md
?? tools/interactions/gold_reference.py
?? tools/tests/interactions/test_gold_reference.py
[stderr]
test_champs_humain_false_et_provenance (tools.tests.interactions.test_gold_reference.TestGoldReference.test_champs_humain_false_et_provenance) ... ok
test_cli_mesure_ecrit_tmpdir_json_strict (tools.tests.interactions.test_gold_reference.TestGoldReference.test_cli_mesure_ecrit_tmpdir_json_strict) ... ok
test_controles_negatifs_refus_nommes (tools.tests.interactions.test_gold_reference.TestGoldReference.test_controles_negatifs_refus_nommes) ... ok
test_determinisme_et_json_strict (tools.tests.interactions.test_gold_reference.TestGoldReference.test_determinisme_et_json_strict) ... ok
test_echantillon_annotation_humaine_jsonl (tools.tests.interactions.test_gold_reference.TestGoldReference.test_echantillon_annotation_humaine_jsonl) ... ok
test_labels_permutes_chutent (tools.tests.interactions.test_gold_reference.TestGoldReference.te
… [714 caractères tronqués]
  ```

- **bash** `{"command": "nl -ba tools/porte-interlingua.sh | sed -n '20,55p'; echo ===; git diff -- tools/porte-interlingua.sh | head -80", "description": "Inspect gate syntax error context"}`

  ```
20	if ! python3 -m unittest \
    21	  tools.tests.interactions.test_interlingua \
    22	  tools.tests.interactions.test_corpus_interlingua \
    23	  tools.tests.interactions.test_contrats_modules \
    24	  tools.tests.interactions.test_panini_hub \
    25	  tools.tests.interactions.test_boucle_verification \
    26	  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_interlingua_proprietes tools.tests.interactions.test_corpus_reel_interlingua tools.tests.interactions.test_modele_torch_interlingua tools.tests.interactions.test_tete_drvm_torch tools.tests.interactions.test_decodeur_appris_torch tools.tests.interactions.test_gold_reference >"$LOG" 2>&1; then
    27	  echo "  ❌ tests Interlingua en échec"
    28	  tail -30 "$LOG"
    29	  exit 1
    30	fi
    31	NB_TESTS=$(grep -oE 'Ran [0-9]+ tests' "$LOG" | head -1 | grep -oE '[0-9]+')
    32	echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' "$LOG" | head -1) (OK)"
    33	
    34	echo "[2/3] vérifications de fond"
    35	python3 - <<'PY'
    36	import copy
    37	import glob
    38	import json
    39	import math
    40	import sys
    41	
    42	from tools.
… [1939 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Re-running the gate after the concurrent script edit settled

- **bash** `{"command": "time bash tools/porte-interlingua.sh; echo \"rc=$?\"", "description": "Re-run Interlingua gate", "timeoutMs": 180000}`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 124 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 15 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 124 tests, 42.23 s)
rc=0
[stderr]

real	0m42,251s
user	0m43,891s
sys	0m1,472s
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "T-5 livré (aucun commit, 4 nouveaux fichiers uniquement) : `tools/interactions/gold_reference.py`, `tools/tests/interactions/test_gold_reference.py`, `reports/rapport-interlingua-gold-reference.md`, `reports/interlingua-gold-reference. … [1796 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ T-5 terminé et transmis à l'agent parent

- 4 nouveaux fichiers livrés : `tools/interactions/gold_reference.py`, `tools/tests/interactions/test_gold_reference.py`, `reports/rapport-interlingua-gold-reference.md`, `reports/interlingua-gold-reference.json` (aucun commit).
- API : `gold_reference()` (1 014 items non humains, 3 tâches, splits 444/285/285, provenance C3/C3d, `humain=false`), `echantillon_annotation_humaine(n=30)` (30 items JSON/JSONL), `valider_gold(g)`, `mesurer()` / CLI `--mesure`.
- Protocole T15/B13 complet (double codage, kappa/accord, adjudication, désaccords conservés, test gelé, provenance, embargo/version, remplacement) ; aucun gold humain revendiqué.
- Contrôles tous verts : refus nommés (`GOLD_HUMAIN_NON_FOURNI`, `GOLD_VIDE`, `GOLD_PROVENANCE_MANQUANTE`, `GOLD_FUITE`…), fuite=0, chutes labels permutés 0,7222/1,0/0,8, déterminisme, JSON/JSONL stricts.
- Tests : 9 OK en 3,01 s ; porte `porte-interlingua.sh` verte (124 tests, 42,23 s, 15 rapports stricts).
- Limites documentées : non humain, corpus synthétique/réel borné, circularité actions possible, dérive, pas de validation humaine.
- Aucun autre rapport suivi modifié ; seuls `docs/pilotage/en-cours.md` et `tools/porte-interlingua.sh` sont modifiés hors périmètre (par le parent).

