# Session DSH — relecture

- identifiant : `1b725c95-ec02-49cd-8d5a-30c52302ebe8`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 21:04:36
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 est installé**, CUDA OK (2× RTX 5000 16 Go). Mission compacte **T-1 — baseline PyTorch GPU pour C4 Interlingua**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/modele_torch_interlingua.py`, `tools/tests/interactions/test_modele_torch_interlingua.py`, `reports/rapport-interlingua-torch.md`, `reports/interlingua-torch.json`. Ne modifie AUCUN fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Lis signatures seulement (grep + sed court) : `tools/interactions/corpus_interlingua.py` (`corpus_semantique`, `corpus_semantique_bruite`, `exemples_actions_stratifies`, `traces_interaction(n=60)`), `modele_interlingua.py` (features/classes/API existante pour comparer), `sondes.py`.
Objectif : baseline **PyTorch** (CPU/GPU, device auto `cuda` si dispo, fallback CPU, seeds déterministes) honnête et comparée au classique/numpy :
1. **Encodeur sémantique** : petits modèles torch (MLP/linéaire) sur features neutres des corpus C3/C3c/C3d (propres, bruité, réel) → classe ; split disjoint ; A/B vs Naïve Bayes/numpy C4c ; 3 seeds ; invariance 6 formats ; contrôles (fuite=0, permutées, abstention/HORS_DOMAINE).
2. **Interpréteur d'action stratifié** : sur `exemples_actions_stratifies()` (84 ex 28/28/28), prédire capacité/action sémantique ; A/B vs classique/numpy ; 3 seeds ; refus.
3. **Politique d'interaction** : 60 traces, famille/acte final ; A/B vs NB/majoritaire ; rejeu.
4. **Décodeur symbolique** : comparer baseline symbolique 360/360 ou 6 formats (pas de prétention neuronale) ; documente la limite.
5. Mesure temps GPU (si cuda), device utilisé, params, exactitude, contrôles négatifs ; JSON strict sans NaN ; tests rapides (<25 s ; si CUDA indisponible fallback CPU et skip/named) ; `mesurer(seeds=...)` + CLI `--mesure` ; **aucune écriture dans reports/ par les tests** (tmpdir seulement).
Rapport/JSON : dispositif (torch/CUDA/device, GPU), A/B par tâche (classique vs numpy vs torch), contrôles négatifs, temps, limites (torch externe non dans pyproject, corpus synthétique, CR/CUDA, pas B13/T15/DRVM), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_modele_torch_interlingua -v` + `bash tools/porte-interlingua.sh` (ne modifie pas la porte ; signale juste le test). Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤8 lignes : API, device/temps, chiffres A/B, contrôles, tests/porte, limites, fichiers. Ne commit pas.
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

⏵ Exploring repo and reading signatures of existing Interlingua modules.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && git branch --show-current && ls tools/interactions/ && ls tools/tests/interactions/ && ls reports/ | grep -i interlingua", "description": "Check git status and list relevant directories"}`

  ```
M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
s/v7
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
boucle_verification.py
capacites.json
commun.py
contrats_modules.py
corpus_interactions.py
corpus_interlingua.py
corpus_reel_interlingua.py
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
modele_interlingua.py
modules.json
modules.py
natif_multisurface.py
panini_hub.py
parcours_interlingua.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
validation.py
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
test_
… [3203 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.device_count() if torch.cuda.is_available() else 0)\"", "description": "Check torch and CUDA availability"}`

  ```
2.16.0+cu132 True 2
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/interactions/corpus_interlingua.py tools/interactions/modele_interlingua.py tools/interactions/sondes.py tools/interactions/interlingua.py tools/porte-interlingua.sh && grep -n \"^def \\|^class \\|^    def \" tools/intera … [161 caractères tronqués]`

  ```
987 tools/interactions/corpus_interlingua.py
  1267 tools/interactions/modele_interlingua.py
    98 tools/interactions/sondes.py
   530 tools/interactions/interlingua.py
   173 tools/porte-interlingua.sh
  3055 total
tools/interactions/corpus_interlingua.py:66:def _bruiter_texte(texte: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:89:def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
tools/interactions/corpus_interlingua.py:98:def _folds_par_seed(docs: list[dict], seed: int) -> dict[int, int]:
tools/interactions/corpus_interlingua.py:113:def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
tools/interactions/corpus_interlingua.py:158:def _evaluer_seed(n: int, seed: int) -> dict:
tools/interactions/corpus_interlingua.py:231:def _synonymes_classe(classe: str) -> dict[str, str]:
tools/interactions/corpus_interlingua.py:237:def _synonymes_texte(texte: str, classe: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:241:    def repl(m: re.Match) -> str:
tools/interactions/corpus_interlingua.py:259:def _bruiter_texte_ambigu(texte: str, classe: str, rng: random.Random) -> str:
tools/interactions/corpus_interlingua.py:268:de
… [7238 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat tools/porte-interlingua.sh", "description": "Read porte-interlingua script"}`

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
… [5702 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/interlingua-modele.json | head -80 && echo ---- && head -60 reports/rapport-interlingua-modele.md", "description": "Read existing modele report and JSON"}`

  ```
{
 "schema": "drave.rapport.interlingua",
 "version": 1,
 "contrat": {
  "objet": {
   "schema": "drave.interlingua.objet",
   "version": 1,
   "cles_fermees": [
    "annotations",
    "corps",
    "dictionnaire",
    "id",
    "provenance",
    "schema",
    "sha256",
    "type_semantique",
    "version"
   ]
  },
  "types_semantiques": [
   "document",
   "requete",
   "action",
   "etape_interaction",
   "annotation",
   "etiquette"
  ],
  "roles_annotation": [
   "titre",
   "classe",
   "intention",
   "capacite",
   "parametre",
   "action",
   "etat",
   "note",
   "provenance"
  ],
  "annotation": {
   "cles": [
    "confiance",
    "role",
    "source",
    "valeur"
   ],
   "confiance": "0..1, normalisee flottant fini",
   "unicite": "role+source unique; doublon exact ou conflit de valeur refuses",
   "multiplicite": "plusieurs sources conservees"
  },
  "corps": "JSON neutre (dict/list/str/int/bool/float fini/None), flottants non finis refuses",
  "provenance": {
   "cles": [
    "date",
    "source"
   ],
   "source": "texte non vide",
   "date": "texte optionnel"
  },
  "dictionnaire": {
   "schema": "drave.dictionnaire_ig",
   "version": 1,
   "listes": [
    "types",
… [4199 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,230p' tools/interactions/corpus_interlingua.py", "description": "Read corpus_semantique implementation"}`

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
… [8995 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '268,360p' tools/interactions/corpus_interlingua.py && echo ==== && sed -n '484,612p' tools/interactions/corpus_interlingua.py && echo ==== && sed -n '754,821p' tools/interactions/corpus_interlingua.py", "description": "Read b … [36 caractères tronqués]`

  ```
def corpus_semantique_bruite(n: int = 60, seed: int = 0) -> dict:
    """Variantes bruitées supplémentaires du corpus sémantique, gold conservé, 5 folds."""
    cs = corpus_semantique(n, seed)
    formats = cs["formats"]
    docs_base = cs["documents"]
    rng = random.Random(seed * 104729 + 37)
    variantes = []
    for i, dbase in enumerate(docs_base):
        classe = dbase["classe"]
        corps = dbase["corps"]
        bruite = {
            "type": "document",
            "titre": _bruiter_texte_ambigu(corps["titre"], classe, rng),
            "paragraphes": [_bruiter_texte_ambigu(p, classe, rng)
                            for p in corps["paragraphes"]],
            "liste": [_bruiter_texte_ambigu(x, classe, rng) for x in corps["liste"]],
        }
        surfaces = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu ambigu impossible {fid} doc {i} : {r.get('refus')}")
            surfaces[fid] = r["surface"]
        variantes.append({
            "id": f"amb-{i:03d}",
            "doc_id": dbase["id"],
            "classe": classe,
            "label": {"type": "document"
… [13624 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,180p' tools/interactions/sondes.py && echo ==== && sed -n '1,140p' tools/tests/interactions/test_modele_interlingua.py", "description": "Read sondes and existing model tests"}`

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
… [9752 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' tools/interactions/modele_interlingua.py && sed -n '196,400p' tools/interactions/modele_interlingua.py", "description": "Read modele header and features/classes"}`

  ```
"""modele_interlingua.py — C4 : baseline modèle natif sur l'interlingua (numpy).

Quatre blocs mesurés, tous sur des features **neutres** (jamais de méta-format, jamais de label) :

1. **Encodeur** surface/format -> classe sémantique : `formats.lire` (corps neutre) ->
   sac de mots `sondes.features_texte(aplatir(corps))` -> régression softmax numpy.
   Split 5 folds C3 disjoints (train/dev/test), 3 seeds, A/B honnête contre Naïve Bayes.
2. **Décodeur** objet neutre -> surface : baseline **symbolique** déterministe
   `formats.rendre` sur le corps neutre de l'objet. Aucune prétention neuronale.
3. **Interpréteur d'action** requête -> capacité : features neutres = sac de mots de la
   surface (sans le format), classifieur numpy, split C3 disjoint par action. A/B contre
   `actions.interpreter` (le classique gagne : négatif structurel écrit).
4. **Politique d'interaction** premier événement -> acte de dialogue : features neutres du
   premier événement, split temporel 20/10, baseline majoritaire + Naïve Bayes vs numpy.

Contrôles négatifs : étiquettes permutées, corpus permuté, fuite train/test=0, modèle non
entraîné (`PORT_NON_ENTRAINE`), surface corrompue/hors domaine (`HORS_DOMAIN
… [10241 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '387,545p' tools/interactions/modele_interlingua.py && sed -n '665,710p' tools/interactions/modele_interlingua.py", "description": "Read evaluer_encodeur and decodeur"}`

  ```
def _evaluer_encodeur_seed(seed: int, n: int = 60) -> dict:
    cs = C.corpus_semantique(n, seed)
    docs = cs["documents"]
    formats = list(cs["formats"])
    par_doc: dict[str, list[dict[str, int]]] = {}
    for d in docs:
        par_doc[d["id"]] = [features_surface(d["surfaces"][fid], fid) for fid in formats]
    train_acc, dev_acc, test_acc, clas_acc = [], [], [], []
    perm_acc, corpus_acc = [], []
    invariance_ok = invariance_tot = 0
    fuite = 0
    determinisme = True

    def exemples(sel: list[dict]) -> tuple[list[dict[str, int]], list[str]]:
        feats, labs = [], []
        for d in sel:
            for f in par_doc[d["id"]]:
                feats.append(f)
                labs.append(d["classe"])
        return feats, labs

    for fold in range(C.NB_FOLDS):
        test = [d for d in docs if d["fold"] == fold]
        dev = [d for d in docs if d["fold"] == (fold + 1) % C.NB_FOLDS]
        train = [d for d in docs if d["fold"] not in (fold, (fold + 1) % C.NB_FOLDS)]
        ids = [(set(d["id"] for d in train), set(d["id"] for d in dev), set(d["id"] for d in test))]
        fuite += len(ids[0][0] & ids[0][2]) + len(ids[0][0] & ids[0][1]) + len(ids[0][1] & ids
… [8435 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '780,1000p' tools/interactions/modele_interlingua.py && sed -n '1140,1267p' tools/interactions/modele_interlingua.py", "description": "Read evaluer_interpreteur_stratifie, politique, mesurer, main"}`

  ```
def evaluer_interpreteur_stratifie(seeds: tuple[int, ...] = (0, 1, 2),
                                   precedent: dict | None = None) -> dict:
    """Interpréteur C4c sur `exemples_actions_stratifies` (12 actions vues partout).

    Cibles : capacité (3 classes), action sémantique (9 labels `domaine:verbe:cible`),
    action canonique (12 index_action du corpus). A/B honnête contre
    `actions.interpreter` (règle classique, 1,0 attendu sur capacité/action sémantique).
    """
    eas = C.exemples_actions_stratifies()
    ex = eas["exemples"]
    tr = [e for e in ex if e["split"] == "train"]
    dev = [e for e in ex if e["split"] == "dev"]
    te = [e for e in ex if e["split"] == "test"]
    ids = {s: {e["id"] for e in ex if e["split"] == s}
           for s in C.SPLITS_ACTIONS}
    cles = {s: {(e["surface"], e["format"]) for e in ex if e["split"] == s}
            for s in C.SPLITS_ACTIONS}
    fuite = (sum(len(ids[a] & ids[b])
                 for i, a in enumerate(C.SPLITS_ACTIONS)
                 for b in C.SPLITS_ACTIONS[i + 1:])
             + sum(len(cles[a] & cles[b])
                   for i, a in enumerate(C.SPLITS_ACTIONS)
                   for b in C.SPLITS_ACTIONS
… [16764 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '542,665p' tools/interactions/modele_interlingua.py && echo ==== && sed -n '989,1140p' tools/interactions/modele_interlingua.py", "description": "Read bruite and politique evaluations"}`

  ```
def _evaluer_encodeur_bruite_seed(seed: int, n: int = 60) -> dict:
    """Encodeur C4 : entraîné sur le corpus propre, évalué propre vs bruité (gold conservé)."""
    cs = C.corpus_semantique(n, seed)
    cb = C.corpus_semantique_bruite(n, seed)
    docs = cs["documents"]
    variantes = cb["variantes"]
    formats = list(F.formats_ids())
    classe_par_id = {d["id"]: d["classe"] for d in docs}
    par_doc = {d["id"]: [features_surface(d["surfaces"][fid], fid) for fid in formats]
               for d in docs}
    par_var = {v["doc_id"]: [features_surface(v["surfaces"][fid], fid) for fid in formats]
               for v in variantes}

    def ex(sel: list[dict], cle: str, index: dict) -> tuple[list[dict[str, int]], list[str]]:
        feats, labs = [], []
        for x in sel:
            for f in index[x[cle]]:
                feats.append(f)
                labs.append(x["classe"])
        return feats, labs

    acc_c, acc_b, nb_c, nb_b, perm_acc = [], [], [], [], []
    fuite = 0
    determinisme = True
    labels_absents = True
    for fold in range(C.NB_FOLDS):
        train = [d for d in docs if d["fold"] != fold]
        test = [d for d in docs if d["fold"] == fold]
        
… [12367 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,200p' reports/rapport-interlingua-modele.md | tail -120 && echo ==== && python3 -c \"\nimport json\nm=json.load(open('reports/interlingua-modele.json'))\nfor k in ['encodeur','encodeur_bruite','decodeur','politique']:\n     … [535 caractères tronqués]`

  ```
# Rapport — C1b, modèle interlingua neutre typé

**Ligne de roadmap** : C1b. **Dispositif** : `tools/interactions/interlingua.py` (stdlib + `Refus` de
`tools.interactions.commun`), tests `tools/tests/interactions/test_interlingua.py`, chiffres
`reports/interlingua-modele.json`. Aucun fichier existant modifié, aucun commit.

## Contrat

- **Objet** : schéma `drave.interlingua.objet` v1, clés fermées `{schema, version, id, sha256,
  type_semantique, corps, annotations, provenance, dictionnaire}`.
- **Types sémantiques fermés** (6) : `document`, `requete`, `action`, `etape_interaction`,
  `annotation`, `etiquette`.
- **Corps neutre** : `dict/list/str/int/bool/float` fini (`None` toléré), `NaN`/`Inf` refusés.
- **Annotations multiples** : liste de `{role, valeur, source, confiance}` ; rôles fermés (9) :
  `titre`, `classe`, `intention`, `capacite`, `parametre`, `action`, `etat`, `note`,
  `provenance` ; `source` non vide ; `confiance` numérique dans `[0, 1]` normalisée en flottant
  fini. Doublon exact `role/source/valeur` → `ANNOTATION_DUPLIQUEE` ; même `role/source` avec
  valeur différente → `ANNOTATION_CONFLIT` ; plusieurs sources sont conservées.
- **Dictionnaire** : `drave.dictio
… [3842 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '140,260p' tools/tests/interactions/test_modele_interlingua.py && echo ==== && grep -n \"mesurer\\|_json_strict\" tools/tests/interactions/test_modele_interlingua.py", "description": "Read remaining model test file"}`

  ```
self.assertTrue(all(v for k, v in m["controles_negatifs"].items()
                            if k not in ("etiquettes_permutees", "corpus_permute",
                                         "chute_etiquettes_permutees", "chute_corpus_permute",
                                         "fuite_train_test", "invariance_format")
                            for v in [bool(v)]))
        self.assertEqual(m["controles_negatifs"]["fuite_train_test"], 0)
        self.assertEqual(m["encodeur"]["invariance"], 1.0)
        self.assertEqual(m["decodeur"]["fidelite"], 1.0)
        self.assertEqual(m["decodeur"]["n_projections"], 60 * 6)
        self.assertLess(m["interpreteur"]["numpy_test"], m["interpreteur"]["classique_test"])
        self.assertTrue(m["politique"]["rejeu_identique"])
        # JSON strict : pas de NaN, sérialisable et relisible
        texte = M._json_strict(m)
        self.assertNotIn("NaN", texte)
        self.assertEqual(json.loads(texte)["version"], 1)

    def test_encodeur_bruite_robustesse_et_controles(self) -> None:
        eb = M.evaluer_encodeur_bruite(seeds=(0,), n=30)
        self.assertEqual(eb["seeds"], [0])
        self.assertEqual(eb["n_docs"], 30)
        self.
… [5916 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/rapport-interlingua-modele-natif.md && echo ==== && python3 -c \"\nimport json\nm=json.load(open('reports/interlingua-modele-natif.json'))\nprint('schema', m['schema'])\nfor k in ['encodeur','encodeur_bruite','decodeur']: … [586 caractères tronqués]`

  ```
# C4c — baseline modèle natif Interlingua enrichie

**Verdict court** : encodeur robuste au bruit (propre 1,0 → bruité 1,0, chute 0,0, égalité NB) ;
interpréteur stratifié : capacité 1,0 (égalité classique), action sémantique 0,7857 et action
canonique 12 classes 0,6071 (négatif face à la règle classique 1,0) ; politique sur 60 traces :
numpy famille 0,65 vs NB 0,7 (négatif honnête), majoritaire 0,2, acte final numpy 0,7 vs NB
0,55 et majoritaire 0,6 ; décodeur symbolique 360/360 fidèle. Tous les contrôles passent.
JSON : `reports/interlingua-modele-natif.json` (JSON strict, sans NaN).

## Dispositif et API

- Module : `tools/interactions/modele_interlingua.py` (numpy, régression softmax linéaire,
  Adam pleine batch, L2, arrêt anticipé dev, déterministe). CLI inchangée :
  `python3 -m tools.interactions.modele_interlingua --mesure reports/interlingua-modele-natif.json`
  (`mesurer(seeds=(0,1,2), n=60, n_traces=60)` ; mesure 5,19 s).
- **API conservée** : `ModeleLineaire`, `features_neutres`, `features_surface`,
  `EncodeurSemantique`, `projeter`/`decoder`, `features_action`, `InterpreteurAction`,
  `features_evenement`, `PolitiqueInteraction`, `evaluer_encodeur`, `evaluer_decodeur
… [8380 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"torch\" pyproject.toml setup.cfg requirements*.txt 2>/dev/null | head; grep -rln \"import torch\" tools/ | head; sed -n '258,300p' tools/tests/interactions/test_modele_interlingua.py; grep -n \"_CLES_METADONNEES_INTERDITES … [184 caractères tronqués]`

  ```
tools/trace_gpu.py
tools/essai_decharge.py
tools/essai_blocs.py
tools/porte-reparti-moteur.sh
tools/porte_moteur.py
tools/speculatif.py
tools/census_routage.py
tools/porte_mistral.py
tools/c8_entrainer_tete.py
tools/peripherie_memoire.py
        self.assertEqual(m["controles_negatifs"]["stratifie_fuite_zero"], True)
        self.assertEqual(m["politique"]["n_traces"], 60)
        self.assertEqual(m["interpreteur_stratifie"]["fuite"], 0)
        self.assertEqual(m["encodeur_bruite"]["fuite"], 0)
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "mesure.json"
            with mock.patch.object(M, "mesurer", return_value=m):
                self.assertEqual(M.main(["--mesure", str(p)]), 0)
            texte = p.read_text(encoding="utf-8")
        data = json.loads(texte)
        self.assertEqual(data["schema"], "drave.mesure.interlingua_modele_natif")
        self.assertEqual(data["version"], 1)
        self.assertNotIn("NaN", texte)
        self.assertTrue(all(data["controles"].values()))


if __name__ == "__main__":
    unittest.main()
187:_CLES_METADONNEES_INTERDITES = frozenset({
193:_CLES_TYPE_NEUTRE = frozenset({"document"})
194:_CLES_FEATURES_IN
… [820 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^def \\|^class \\|^[A-Z_]* =\\|schema\" tools/interactions/corpus_reel_interlingua.py | head -60 && wc -l tools/interactions/corpus_reel_interlingua.py", "description": "Inspect corpus_reel_interlingua signatures"}`

  ```
39:RACINE = pathlib.Path(__file__).resolve().parents[2]
47:SCHEMA = "drave.corpus.interlingua.corpus_reel"
48:VERSION = 1
49:CLASSES = ("litterature", "theorie-methode", "technique-implantation")
50:NB_FOLDS = 3
51:SEEDS_DEFAUT = (0, 1, 2)
52:MOTS_MIN = 20
53:MOTS_MAX = 80
54:RAPPORT_DEFAUT = "reports/interlingua-corpus-reel.json"
81:_MOT = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9'’\-]+")
82:_SENTENCE = re.compile(r"(?<=[.!?…])\s+")
83:_SECRETS = (
93:_CHUTE_MIN = 0.20
94:_CLASSE_MIN = 0.70
95:_NEG_MAX = 0.60
96:_BRUIT_CHUTE_MAX = 0.05
99:class SourcesIndisponibles(RuntimeError):
105:def _lire_bornees(chemin: pathlib.Path, debut: int, limite: int) -> list[tuple[int, int, str]]:
123:def _nettoyer_ligne(brute: str, markdown: bool) -> str:
142:def _sensible(texte: str) -> bool:
147:def _paragraphes(lignes: list[tuple[int, int, str]], markdown: bool) -> list[dict]:
171:def _decouper_paragraphe(texte: str, min_mots: int = MOTS_MIN,
219:def _candidats_classe(classe: str) -> tuple[list[dict], dict]:
272:def sources_disponibles() -> bool:
290:def _bruiter_texte(texte: str, rng: random.Random) -> str:
316:def _bruiter_corps(corps: dict, rng: random.Random) -> dict:
327:def _assigner_folds(docs: lis
… [646 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/interactions/corpus_reel_interlingua.py && grep -n \"def corpus_reel\\|def mesurer\" tools/interactions/corpus_reel_interlingua.py", "description": "Read corpus reel header"}`

  ```
#!/usr/bin/env python3
"""corpus_reel_interlingua.py — C3d : corpus de contenu réel pour l'interlingua.

Construit **à la demande** un corpus équilibré de 3 classes (≥ 90 documents courts,
20–80 mots) extrait de **sources réelles locales** (lecture seule, bornée) :

- `litterature` : `data/corpus_fr_litterature.txt` (lignes 170–369, 200 lignes lues) ;
- `theorie-methode` : `docs/theorie/*.md` et `docs/methode/*.md` (8 premiers fichiers
  triés par motif, 150 lignes lues par fichier) ;
- `technique-implantation` : `docs/implantation/*.md` (8 premiers fichiers triés,
  150 lignes lues par fichier).

Chaque document porte sa **provenance** `{source, ligne, offset}` (fichier relatif,
ligne 1-based, offset caractères du début de ligne) et son texte extrait est rendu sans
identifiant de classe dans les **6 formats** (`formats.rendre`), avec une variante
**bruitée légère** (casse/espaces) dont le gold est conservé.

`corpus_reel(n=90, seed=0)` est déterministe par seed ; `mesurer(seeds=(0, 1, 2))`
évalue 3 folds disjoints par classe, fuite=0, sonde Naïve Bayes classique
(`sondes.sonde`), contrôles négatifs (étiquettes permutées, corpus permuté, neutre),
variantes bruitées, et compare au c
… [1791 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '354,540p' tools/interactions/corpus_reel_interlingua.py", "description": "Read corpus_reel structure and evaluation"}`

  ```
def corpus_reel(n: int = 90, seed: int = 0) -> dict:
    """Corpus réel équilibré : n documents (n multiple de 3), 6 formats, provenance, bruit."""
    if not isinstance(n, int) or n <= 0 or n % len(CLASSES) != 0:
        raise ValueError(f"n doit être un entier positif multiple de {len(CLASSES)} (reçu {n!r})")
    par_classe = n // len(CLASSES)
    rng_global = random.Random(int(seed) * 1000003 + 31)
    formats = F.formats_ids()
    docs: list[dict] = []
    sources_resume: dict[str, dict] = {}
    candidats_total = 0
    for idx_classe, classe in enumerate(CLASSES):
        candidats, resume = _candidats_classe(classe)
        candidats_total += resume["candidats"]
        if len(candidats) < par_classe:
            raise SourcesIndisponibles(
                f"classe {classe} : {len(candidats)} candidats < {par_classe} demandés")
        sources_resume[classe] = resume
        rng = random.Random(int(seed) * 1009 + idx_classe * 131 + 7)
        indices = list(range(len(candidats)))
        rng.shuffle(indices)
        for cand in (candidats[i] for i in indices[:par_classe]):
            corps = {"type": "document", "titre": "Extrait",
                     "paragraphes": [cand["
… [8100 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '57,200p' tools/interactions/modele_interlingua.py && sed -n '770,780p' tools/interactions/modele_interlingua.py", "description": "Read ModeleLineaire and abstention helper"}`

  ```
class ModeleLineaire:
    """Régression softmax numpy (Adam pleine batch, L2, arrêt anticipé dev optionnel)."""

    def __init__(self, n_classes: int, seed: int = 0, epochs: int = 180,
                 lr: float = 0.08, l2: float = 1e-3, patience: int = 30) -> None:
        self.n_classes = int(n_classes)
        self.seed = int(seed)
        self.epochs = int(epochs)
        self.lr = float(lr)
        self.l2 = float(l2)
        self.patience = int(patience)
        self.vocab: list[str] = []
        self.W: np.ndarray | None = None
        self.b: np.ndarray | None = None
        self.epochs_effectifs = 0

    @property
    def entraine(self) -> bool:
        return self.W is not None and self.b is not None

    def _mat(self, features: list[dict[str, int]]) -> np.ndarray:
        idx = {w: i for i, w in enumerate(self.vocab)}
        X = np.zeros((len(features), len(self.vocab)), dtype=np.float64)
        for i, f in enumerate(features):
            for w, n in f.items():
                if w in idx:
                    X[i, idx[w]] = float(n)
        normes = np.linalg.norm(X, axis=1, keepdims=True)
        return X / np.where(normes > 0, normes, 1.0)

    @staticmethod
    d
… [5368 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport time\nfrom tools.interactions import corpus_reel_interlingua as CR\nt=time.time()\ntry:\n    c=CR.corpus_reel(90,0)\n    print('ok docs',c['n_docs'],'folds',c['folds'],'classes',c['classes'],'time',round(time … [272 caractères tronqués]`

  ```
ok docs 90 folds 3 classes ['litterature', 'theorie-methode', 'technique-implantation'] time 0.16
par classe {'litterature': 30, 'theorie-methode': 30, 'technique-implantation': 30}
surface sample len 241
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"FAMILLES\" tools/interactions/corpus_interlingua.py | head && ls pyproject.toml && grep -n \"dependencies\\|numpy\\|torch\" pyproject.toml | head -20", "description": "Check FAMILLES and pyproject deps"}`

  ```
678:FAMILLES = ("execution", "confirmation", "clarification", "refus", "annulation")
686:    famille = FAMILLES[i % len(FAMILLES)]
688:    tour = i // len(FAMILLES)
pyproject.toml
10:dependencies = []
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite T-1 : écris modele_torch_interlingua.py + test + rapport/JSON directement (petit modèle torch GPU/CPU, A/B, contrôles), lance test + porte, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Writing the PyTorch baseline module now, then tests and measures.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py", "content": "#!/usr/bin/env python3\n\"\"\"modele_torch_interlingua.py — T-1 : baseline PyTorch GPU/CPU pour C4 Interlingua.\n\nQuatre blocs, mêmes corpus et contrôles que C4c (`modele_inte … [72037 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\ns=s.replace('''        \"seeds\": list(seeds), \"n_docs\": n, \"n_formats\": len(C.corpus_semantique(\n          … [2137 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py", line 1301, in mesurer
    all(p["refus"]["non_entraine"] for p in refus_enc)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/modele_torch_interlingua.py", line 1301, in <genexpr>
    all(p["refus"]["non_entraine"] for p in refus_enc)
        ~^^^^^^^^^
KeyError: 'refus'

real	0m16,352s
user	0m18,467s
sys	0m1,020s
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\ns=s.replace('''        \"modele_non_entraine_refuse\": (\n            all(p[\"refus\"][\"non_entraine\"] for p in re … [3126 caractères tronqués]`

  ```
enc 5.75
bruite 2.8
reel 2.66
interp 1.9
pol 1.3
T device cuda
enc 1.0 1.0 1.0 {'fuite_zero': True, 'invariance_6_formats': True, 'determinisme': True, 'torch_reussit': True, 'etiquettes_permutees_chutent': True, 'corpus_permute_chute': True, 'seuil_abstention': True, 'refus': True}
eb 1.0 1.0 1.0 {'fuite_zero': True, 'gold_conserve': True, 'torch_propre_reussit': True, 'torch_bruite_reussit': True, 'robustesse_elevee': True, 'etiquettes_permutees_chutent': True, 'determinisme': True, 'labels_absents_features': True, 'refus': True}
er True {'torch_propre_test': 0.7556, 'torch_bruite_test': 0.7556, 'numpy_propre_test': 0.0, 'nb_propre_test': 0.8, 'controles': {'fuite_zero': True, 'invariance_6_formats': True, 'torch_reussit': True, 'etiquettes_permutees_chutent': True, 'determinisme': True}}
st {'capacite': {'torch_test': 1.0, 'numpy_test': 1.0, 'classique_test': 1.0, 'etiquettes_permutees': 0.0}, 'action_semantique': {'torch_test': 0.7143, 'numpy_test': 0.7857, 'classique_test': 1.0, 'etiquettes_permutees': 0.0}, 'action_12': {'torch_test': 0.6071, 'numpy_test': 0.6071, 'classique_test': None, 'etiquettes_permutees': 0.2857}}
st ctrl {'fuite_zero': True, 'disjoints': True, 'toutes_
… [679 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nfrom tools.interactions import corpus_reel_interlingua as CR\nfrom tools.interactions import modele_interlingua as M\nimport collections\ncr=CR.corpus_reel(45,0); docs=cr['documents']; formats=list(cr['formats'])\np … [862 caractères tronqués]`

  ```
classes ['classe-a', 'classe-b', 'classe-c'] n vocab 670 train size 180
Counter({'classe-a': 30, 'classe-b': 30, 'classe-c': 30}) Counter({'litterature': 30, 'theorie-methode': 30, 'technique-implantation': 30})
etat epochs 180
nb 0.7333
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\ns=s.replace('EPOCHS_DEFAUT = 80','EPOCHS_DEFAUT = 50')\ns=s.replace('PATIENCE_DEFAUT = 20','PATIENCE_DEFAUT = 15')\n … [1746 caractères tronqués]`

  ```
enc 4.76 1.0 1.0 1.0 {'fuite_zero': True, 'invariance_6_formats': True, 'determinisme': True, 'torch_reussit': True, 'etiquettes_permutees_chutent': True, 'corpus_permute_chute': True, 'seuil_abstention': True, 'refus': True}
bruite 2.01 1.0 1.0 {'fuite_zero': True, 'gold_conserve': True, 'torch_propre_reussit': True, 'torch_bruite_reussit': True, 'robustesse_elevee': True, 'etiquettes_permutees_chutent': True, 'determinisme': True, 'labels_absents_features': True, 'refus': True}
reel 2.12 0.7778 0.7778 0.7555 0.8 {'fuite_zero': True, 'invariance_6_formats': True, 'torch_reussit': True, 'etiquettes_permutees_chutent': True, 'determinisme': True}
interp 1.14 {'capacite': 1.0, 'action_semantique': 0.7143, 'action_12': 0.6071} {'fuite_zero': True, 'disjoints': True, 'toutes_actions_vues': True, 'labels_absents_features': True, 'refus': True, 'etiquettes_permutees_chutent': True, 'classique_reussit': True, 'torch_capacite_reussit': True}
pol 0.83 0.65 0.75 {'temporel_disjoint': True, 'familles_equilibrees': True, 'actes_6_couverts': True, 'rejeu_identique': True, 'rejeu_altere_different': True, 'etiquettes_permutees_chutent': True, 'acte_final_permute_chutent': True, 'refus': True, 'la
… [606 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\ns=s.replace('''        \"abstention_seuil_refuse\": (\n            all(p[\"seuil_abstention_ok\"] for p in refus_enc … [854 caractères tronqués]`

  ```
mesurer short 10.16 {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} total 10.1138
cn {'fuite_train_test': 0, 'etiquettes_permutees': 0.0, 'chute_etiquettes_permutees': 1.0, 'corpus_permute': 0.4, 'chute_corpus_permute': 0.6, 'invariance_format': 1.0, 'invariance_format_reel': 1.0, 'modele_non_entraine_refuse': True, 'surface_corrompue_hors_domaine_refuse': True, 'abstention_seuil_refuse': True, 'aucun_acces_labels_features': True, 'determinisme_encodeur': True, 'determinisme_encodeur_bruite': True, 'determinisme_encodeur_reel': True, 'bruite_gold_conserve': True, 'stratifie_fuite_zero': True, 'politique_temporel_disjoint': True, 'rejeu_identique': True, 'rejeu_altere_different': True}
time {'total_s': 10.1138, 'blocs_s': {'encodeur': 3.7979, 'encodeur_bruite': 1.1827, 'encodeur_reel': 2.0785, 'interpreteur_stratifie': 1.3206, 'politique': 0.8254}, 'mesure_modele': {'device': 'cuda', 'gpu_utilise': True, 'repetitions': 5, 'fit_moyen_ms': 147.002, 'inference_moyenne_ms': 2.019, 'n_exemples_fit': 24, 'n_exemples_inference': 6, 'synchronisation': 'torch.cuda.synchronize'}}
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_torch_interlingua.py", "content": "\"\"\"Tests T-1 — baseline PyTorch GPU/CPU pour C4 Interlingua (rapides, sans réseau).\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport pathlib\nimpo … [9775 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_modele_torch_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_modele_torch_interlingua -v", "description": "Run new torch tests"}`

  ```
device : cuda (torch 2.16.0+cu132, cuda True)
  encodeur : torch 1.0 vs numpy 1.0 vs NB 1.0 · invariance 1.0 · fuite 0
  encodeur bruité : torch 1.0 vs numpy 0.0 vs NB 1.0
  encodeur réel : torch 0.7778 vs numpy 0.7555 vs NB 0.8
  décodeur : 180/180 fidèles (1.0)
  interpréteur : capacité torch 1.0 / numpy 1.0 / classique 1.0 · action_sem torch 0.7143 / numpy 0.7857 / classique 1.0 · action_12 torch 0.6071 / numpy 0.6071
  politique : famille torch 0.65 vs numpy 0.7 vs NB 0.7 vs maj 0.2 · acte_final torch 0.75 vs numpy 0.7 vs NB 0.55 vs maj 0.6
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 9.405s · fit moyen 104.265 ms
[stderr]
test_decodeur_symbolique_sans_pretention_neuronale (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_decodeur_symbolique_sans_pretention_neuronale) ... ok
test_device_auto_fallback_et_graines (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_device_auto_fallback_et_graines) ... ok
test_encodeur_ab_et_encodeur_bruite (tools.tests.interactions.test_modele_torch_interlin
… [2341 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nl -ba tools/tests/interactions/test_modele_torch_interlingua.py | sed -n '72,88p'", "description": "Identify failing assertion line"}`

  ```
72	            T.EncodeurSemantiqueTorch().encode(
    73	                self.test_docs[0]["surfaces"]["markdown"], "markdown")
    74	        self.assertEqual(ctx.exception.code, "PORT_NON_ENTRAINE")
    75	        for surface, fid in (("<document><titre>incomplet", "xml"),
    76	                             ("bonjour le monde ceci est inconnu", "console-texte")):
    77	            with self.assertRaises(Refus) as ctx:
    78	                self.encodeur.encode(surface, fid)
    79	            self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
    80	        strict = T.EncodeurSemantiqueTorch(
    81	            seed=0, seuil_abstention=0.999999).fit(self.f_tr, self.y_tr)
    82	        with self.assertRaises(Refus) as ctx:
    83	            strict.predire_features(self.f_tr[0])
    84	        self.assertEqual(ctx.exception.code, "HORS_DOMAINE")
    85	        self.assertFalse(set(self.f_tr[0]) & set(M.CLASSES))
    86	
    87	    def test_encodeur_ab_et_encodeur_bruite(self) -> None:
    88	        e = T.evaluer_encodeur(seeds=(0,), n=30)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\ns=s.replace('strict = EncodeurSemantiqueTorch(seed=0, seuil_abstention=0.999999, device=device)',\n            'stri … [714 caractères tronqués]`

  ```
device : cuda (torch 2.16.0+cu132, cuda True)
  encodeur : torch 1.0 vs numpy 1.0 vs NB 1.0 · invariance 1.0 · fuite 0
  encodeur bruité : torch 1.0 vs numpy 0.0 vs NB 1.0
  encodeur réel : torch 0.7778 vs numpy 0.7555 vs NB 0.8
  décodeur : 180/180 fidèles (1.0)
  interpréteur : capacité torch 1.0 / numpy 1.0 / classique 1.0 · action_sem torch 0.7143 / numpy 0.7857 / classique 1.0 · action_12 torch 0.6071 / numpy 0.6071
  politique : famille torch 0.65 vs numpy 0.7 vs NB 0.7 vs maj 0.2 · acte_final torch 0.75 vs numpy 0.7 vs NB 0.55 vs maj 0.6
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 9.887s · fit moyen 144.182 ms
[stderr]
test_decodeur_symbolique_sans_pretention_neuronale (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_decodeur_symbolique_sans_pretention_neuronale) ... ok
test_device_auto_fallback_et_graines (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_device_auto_fallback_et_graines) ... ok
test_encodeur_ab_et_encodeur_bruite (tools.tests.interactions.test_modele_torch_interlin
… [1058 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m tools.interactions.modele_torch_interlingua --mesure reports/interlingua-torch.json", "description": "Run full 3-seed torch measurement and write JSON"}`

  ```
device : cuda (torch 2.16.0+cu132, cuda True)
  encodeur : torch 1.0 vs numpy 1.0 vs NB 1.0 · invariance 1.0 · fuite 0
  encodeur bruité : torch 1.0 vs numpy 0.0 vs NB 1.0
  encodeur réel : torch 0.7778 vs numpy 0.7704 vs NB 0.863
  décodeur : 360/360 fidèles (1.0)
  interpréteur : capacité torch 1.0 / numpy 1.0 / classique 1.0 · action_sem torch 0.7619 / numpy 0.7857 / classique 1.0 · action_12 torch 0.7024 / numpy 0.6071
  politique : famille torch 0.65 vs numpy 0.7 vs NB 0.7 vs maj 0.2 · acte_final torch 0.7333 vs numpy 0.7 vs NB 0.55 vs maj 0.6
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 37.1941s · fit moyen 119.686 ms
[stderr]

real	0m40,285s
user	0m46,268s
sys	0m1,535s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"enc_np = M.EncodeurSemantique\" -A2 tools/interactions/modele_torch_interlingua.py", "description": "Locate numpy encoder instantiations"}`

  ```
446:        enc_np = M.EncodeurSemantique(seed=seed * 100003 + fold)
447-        enc_np.fit(f_tr, y_tr, f_dev, y_dev)
448-        te_n.append(_exactitude(
--
625:        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CR.CLASSES)),
626-                                      seed=seed * 100003 + fold)
627-        enc_np.fit(f_tr, y_tr)
--
766:        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CR.CLASSES)),
767-                                      seed=seed * 100003 + fold)
768-        enc_np.fit(f_tr, y_tr)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text()\nold='''        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CR.CLASSES)),\n                                    … [1510 caractères tronqués]`

  ```
446:        enc_np = M.EncodeurSemantique(seed=seed * 100003 + fold)
447-        enc_np.fit(f_tr, y_tr, f_dev, y_dev)
448-        te_n.append(_exactitude(
--
625:        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CLASSES)),
626-                                      seed=seed * 100003 + fold)
627-        enc_np.fit(f_tr, y_tr)
--
766:        enc_np = M.EncodeurSemantique(classes=tuple(sorted(CR.CLASSES)),
767-                                      seed=seed * 100003 + fold)
768-        enc_np.fit(f_tr, y_tr)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/modele_torch_interlingua.py')\ns=p.read_text().replace('EPOCHS_DEFAUT = 50','EPOCHS_DEFAUT = 40').replace('PATIENCE_DEFAUT = 15','PATIENCE_DEFAUT = 12')\np.write_te … [169 caractères tronqués]`

  ```
test_device_auto_fallback_et_graines (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_device_auto_fallback_et_graines) ... ok
test_encodeur_ab_et_encodeur_bruite (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_encodeur_ab_et_encodeur_bruite) ... ok
test_encodeur_api_invariance_et_refus (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_encodeur_api_invariance_et_refus) ... ok
test_gpu_utilise_si_cuda (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_gpu_utilise_si_cuda) ... ok
test_interpreteur_stratifie_ab_et_refus (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_interpreteur_stratifie_ab_et_refus) ... ok
test_mesurer_cli_json_strict_sans_ecriture_reports (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_mesurer_cli_json_strict_sans_ecriture_reports) ... ok
test_politique_60_familles_actes_rejeu (tools.tests.interactions.test_modele_torch_interlingua.TestModeleTorchInterlingua.test_politique_60_familles_actes_rejeu) ... ok

------------------------------
… [867 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m tools.interactions.modele_torch_interlingua --mesure reports/interlingua-torch.json", "description": "Regenerate full measurement JSON with fixes"}`

  ```
device : cuda (torch 2.16.0+cu132, cuda True)
  encodeur : torch 1.0 vs numpy 1.0 vs NB 1.0 · invariance 1.0 · fuite 0
  encodeur bruité : torch 1.0 vs numpy 1.0 vs NB 1.0
  encodeur réel : torch 0.8 vs numpy 0.7704 vs NB 0.863
  décodeur : 360/360 fidèles (1.0)
  interpréteur : capacité torch 1.0 / numpy 1.0 / classique 1.0 · action_sem torch 0.7619 / numpy 0.7857 / classique 1.0 · action_12 torch 0.7024 / numpy 0.6071
  politique : famille torch 0.65 vs numpy 0.7 vs NB 0.7 vs maj 0.2 · acte_final torch 0.7167 vs numpy 0.7 vs NB 0.55 vs maj 0.6
  contrôles : {'encodeur': True, 'encodeur_bruite': True, 'encodeur_reel': True, 'decodeur': True, 'interpreteur_stratifie': True, 'politique': True} · temps total 33.6838s · fit moyen 115.146 ms
[stderr]

real	0m36,595s
user	0m42,724s
sys	0m1,315s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nm=json.load(open('reports/interlingua-torch.json'))\nprint('DISPOSITIF', json.dumps(m['dispositif'], ensure_ascii=False, indent=1))\nfor k in ['encodeur','encodeur_bruite','encodeur_reel']:\n    v=m[k]\ … [1985 caractères tronqués]`

  ```
DISPOSITIF {
 "device": {
  "torch": "2.16.0+cu132",
  "torch_cuda": "13.2",
  "cuda_disponible": true,
  "device": "cuda",
  "gpu_utilise": true,
  "gpu": "Quadro RTX 5000",
  "gpu_count": 2,
  "gpu_memoire_go": 16.7
 },
 "corpus": "C3 corpus_semantique (60×6, 5 folds), C3c corpus_semantique_bruite (60×6), C3d corpus_reel (90×6, 3 folds, sources locales), exemples_actions_stratifies (84, 28/28/28, 12 actions), traces_interaction (60, 5 familles/6 actes)",
 "features": "sac de mots neutre (formats.lire -> features_texte/aplatir, filtres A1) ; jamais de méta-format ni de label",
 "modele": "PyTorch MLP 1 couche cachée ReLU (hidden=16) ou linéaire, Adam pleine batch, L2=1e-4, early stopping dev ; graines Python/torch/CUDA",
 "decodeur": "baseline symbolique formats.rendre (aucune prétention neuronale)",
 "torch_externe_pyproject": true,
 "parametres": {
  "encodeur_n_params_max": 1011,
  "encodeur_bruite_n_params_max": 1203,
  "encodeur_reel_n_params_max": 18819,
  "interpreteur_n_params_max": 988,
  "politique_n_params_max": 1941,
  "hidden": 16,
  "epochs": 40
 }
}
encodeur {'torch_test': 1.0, 'numpy_test': 1.0, 'classique_test': 1.0, 'delta_torch_moins_classique': 0.0, 'delta_torc
… [3860 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time bash tools/porte-interlingua.sh", "description": "Run Interlingua gate"}`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 95 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 14 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 95 tests, 14.42 s)
[stderr]

real	0m14,436s
user	0m14,214s
sys	0m0,273s
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-torch.md", "content": "# T-1 — baseline PyTorch GPU pour C4 Interlingua\n\n**Ligne de roadmap** : C4 (baseline PyTorch, complément C4c). **Dispositif** : `tools/interactions/modele_torch_interlingua.py`,\ntest … [6948 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-torch.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo --- && git diff --name-only && echo --- && python3 - <<'PY'\nimport json, pathlib\nfor f in ['reports/interlingua-torch.json']:\n    t=pathlib.Path(f).read_text()\n    assert 'NaN' not in t and 'Infinity' n … [239 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/interlingua-verification.json
 M reports/rapport-interlingua-verification.md
 M tools/interactions/boucle_verification.py
 M tools/tests/interactions/test_boucle_verification.py
?? journal/sessions/065a2f2b-cebd-4685-91bf-5dcae20575e3/
?? journal/sessions/1b725c95-ec02-49cd-8d5a-30c52302ebe8/
?? journal/sessions/b361639f-dd1b-4012-9ec7-d178c5c4b1f7/
?? journal/sessions/f9da5381-2164-4f3c-82c4-801d36869b5a/
?? reports/interlingua-decodeur-appris.json
?? reports/interlingua-drvm-torch.json
?? reports/interlingua-torch.json
?? reports/rapport-interlingua-decodeur-appris.md
?? reports/rapport-interlingua-drvm-torch.md
?? reports/rapport-interlingua-torch.md
?? tools/interactions/decodeur_appris_torch.py
?? tools/interactions/modele_torch_interlingua.py
?? tools/interactions/tete_drvm_torch.py
?? tools/tests/interactions/test_decodeur_appris
… [684 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "T-1 terminé. Fichiers NOUVEAUX : tools/interactions/modele_torch_interlingua.py, tools/tests/interactions/test_modele_torch_interlingua.py, reports/rapport-interlingua-torch.md, reports/interlingua-torch.json (aucun fichier existant mo … [1583 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Résultat T-1 envoyé à l'agent parent.

T-1 terminé — 4 nouveaux fichiers uniquement, aucun commit : `tools/interactions/modele_torch_interlingua.py`, `tools/tests/interactions/test_modele_torch_interlingua.py`, `reports/rapport-interlingua-torch.md`, `reports/interlingua-torch.json`.
Device `cuda` (torch 2.16.0+cu132, Quadro RTX 5000, 2 GPUs) ; `mesurer` 3 seeds 33,68 s (fit 115,1 ms, inférence 1,66 ms) ; tests 8/8 OK 14,07 s ; porte verte 95 tests 14,42 s.
A/B : C3/C3c 1,0 partout ; C3d réel torch 0,8 vs numpy 0,7704 vs NB 0,863 ; interpréteur capacité 1,0 partout, action sém 0,7619 vs numpy 0,7857 vs classique 1,0, action_12 0,7024 vs 0,6071 ; politique famille 0,65 vs numpy/NB 0,7 (maj 0,2), acte final 0,7167 vs 0,7 vs NB 0,55, maj 0,6 ; décodeur symbolique 360/360.
Contrôles négatifs tous vrais (fuite 0, permutées, corpus permuté, invariance, refus, abstention, déterminisme, rejeu, JSON strict) ; tests en tmpdir uniquement.
Limites : torch externe absent de pyproject, corpus jouets/C3d 90 docs, MLP sac-de-mots sans DRVM/B13/T15, CR/CUDA, décodeur symbolique ; d'autres fichiers suivis modifiés par des agents concurrents, pas par T-1.

