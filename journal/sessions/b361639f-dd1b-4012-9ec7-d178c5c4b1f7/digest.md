# Session DSH — relecture

- identifiant : `b361639f-dd1b-4012-9ec7-d178c5c4b1f7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 21:04:36
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). **torch 2.16.0+cu132 installé**, CUDA OK. Mission compacte **T-3 — décodeur/générateur sémantique appris (baseline PyTorch honnête)**, ≤20 min, écris directement. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/rapport-interlingua-decodeur-appris.md`, `reports/interlingua-decodeur-appris.json`. Ne modifie AUCUN fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : `formats.rendre(corps, format_id)` est le décodeur **symbolique** 100 % fidèle (6 formats) ; `corpus_interlingua.py` (`documents_formats`/`corpus_semantique`/`corpus_reel_interlingua.corpus_reel` si présent) fournit des corps neutres `{type:"document", titre, paragraphes, liste}` → surfaces 6 formats (console-texte, markdown, html, xml, csv, json-rsn). Limite actuelle C4 : pas de générateur/décodeur neuronal.
Objectif : implémenter un **petit décodeur PyTorch** `objet neutre → surface` (baseline apprise) et le mesurer honnêtement vs le décodeur symbolique :
- Construire un jeu train/dev/test disjoint (ex. 60 docs C3 + 90 docs réels C3d si dispo ; split par document, pas par format ; 6 formats) ; entrée = sérialisation canonique courte de l'objet neutre (ex. `type|titre|paragraphes|liste`) en caractères/tokens, sortie = surface cible (tronquée à une longueur max raisonnable, ex. 512 chars) ; modèle compact (GRU/Transformer char-level, embedding 32-64, 1-2 couches, ~10-20 époques max, device GPU si dispo sinon CPU, seeds) ; teacher forcing entraînement, génération greedy sur test ; métriques : **exact match**, similarité/char accuracy, formats 6, par doc ; comparer au décodeur symbolique `formats.rendre` (exact 100 % ) → le symbole gagne probablement (négatif écrit/limite), documenter la taille du modèle/temps/device ; si un format simple (console/markdown) est appris mieux, dire le chiffre exact sans maquiller.
- Contrôles négatifs : split disjoint/fuite=0, étiquettes/surfaces permutées ou cible aléatoire → exact 0/chute ; modèle non entraîné refuse ; objet hors domaine/format inconnu refusé ; **aucune donnée test dans train** ; JSON strict sans NaN.
- Tests rapides (<25 s ; petit modèle/epochs réduits en test ; skip/named si torch absent) ; CLI `--mesure` ; aucune écriture reports/ par tests (tmpdir).
- Rapport/JSON : dispositif, tailles/train/dev/test, exact/char accuracy par format, comparaison symbolique, contrôles négatifs, temps/device/params, limites (petit modèle, corpus court, génération greedy, pas B13/T15/tête DRVM), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v` + `bash tools/porte-interlingua.sh` (ne modifie pas la porte). Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤8 lignes : API, device/modèle/temps, chiffres vs symbolique, contrôles, tests/porte, limites, fichiers. Ne commit pas.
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

⏵ Exploring the repo to locate formats, corpus interlingua, and existing patterns.

- **bash** `{"command": "ls -la tools/interactions/ 2>/dev/null | head -50; echo \"---\"; ls -la tools/tests/interactions/ 2>/dev/null | head -50; echo \"---\"; find . -name \"corpus_interlingua.py\" -o -name \"formats.py\" | head -20; echo \"---\"; ls reports/ | head -40; echo \"---\"; find . -name \"porte-int … [70 caractères tronqués]`

  ```
total 856
drwxr-xr-x. 1 stephane stephane   1030 17 déc 18:48 .
drwxr-xr-x. 1 stephane stephane  23924 17 déc 17:25 ..
-rw-------. 1 stephane stephane  23989 17 déc 08:46 actions.py
-rw-------. 1 stephane stephane  21499 17 déc 09:05 adaptateur_fichiers.py
-rw-------. 1 stephane stephane  39115 17 déc 15:30 adaptateur_fuse.py
-rw-------. 1 stephane stephane  14380 17 déc 09:03 adaptateur_ontowave.py
-rw-------. 1 stephane stephane 100597 17 déc 18:44 boucle_verification.py
-rw-------. 1 stephane stephane   1893 16 déc 10:20 capacites.json
-rw-------. 1 stephane stephane   4392 16 déc 10:18 commun.py
-rw-------. 1 stephane stephane  47441 17 déc 18:43 contrats_modules.py
-rw-------. 1 stephane stephane  19047 16 déc 12:17 corpus_interactions.py
-rw-------. 1 stephane stephane  46715 17 déc 18:01 corpus_interlingua.py
-rw-------. 1 stephane stephane  37577 17 déc 18:48 corpus_reel_interlingua.py
-rw-r--r--. 1 stephane stephane   4374 16 déc 13:18 diagnostic.py
-rw-------. 1 stephane stephane    405 16 déc 10:48 dictionnaire.json
-rw-------. 1 stephane stephane  26596 17 déc 09:28 drave_n0.py
-rw-r--r--. 1 stephane stephane   6418 16 déc 13:10 drvm_modeles.py
-rw-------. 1 stephane st
… [6061 caractères tronqués]
  ```

- **bash** `{"command": "git branch --show-current; git status --short | head -30; python3 -c \"import torch; print(torch.__version__, torch.cuda.is_available())\"", "description": "Check git status and torch"}`

  ```
s/v7
 M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
2.16.0+cu132 True
  ```

- **bash** `{"command": "grep -n \"^def \\|^class \\|^FORMATS\\|^FMT\" tools/interactions/formats.py | head -80; echo \"=== corpus_interlingua ===\"; grep -n \"^def \\|^class \" tools/interactions/corpus_interlingua.py | head -80; echo \"=== corpus_reel ===\"; grep -n \"^def \\|^class \" tools/interactions/corp … [83 caractères tronqués]`

  ```
37:FORMATS_PATH = pathlib.Path(__file__).resolve().with_name("formats.json")
45:def valide_document(corps: Any) -> dict:
72:class FormatBase:
89:def _echappe_console(s: str) -> str:
93:def _deséchappe_console(s: str) -> str:
114:class ConsoleTexte(FormatBase):
156:class _ParseurHtml(HTMLParser):
216:class Html(FormatBase):
260:class JsonRsn(FormatBase):
280:class Markdown(FormatBase):
322:def _echappe_xml(s: str) -> str:
328:class Xml(FormatBase):
372:def _refuse_xml(message: str) -> None:
376:def _verifie_element_simple(el: ET.Element, role: str) -> str:
387:def _lire_document_xml(racine: ET.Element) -> tuple[str, list[str], list[str]]:
437:class Csv(FormatBase):
515:def charger_registre() -> dict:
546:def formats_ids() -> list[str]:
550:def _bloc(format_id: str | None) -> FormatBase:
559:def detecte(surface: str) -> dict:
591:def lire(surface: str, format_id: str | None = None, niveau: int = 4,
629:def rendre(corps: dict, format_id: str, langue: str | None = "fr",
652:def miroir(surface: str, format_id: str | None = None, langue: str | None = None) -> dict:
683:def _documents_mesure() -> list[dict]:
702:def mesurer() -> dict:
781:def porte() -> int:
819:def main(argv: list[str] |
… [2583 caractères tronqués]
  ```

- **bash** `{"command": "cat tools/porte-interlingua.sh; echo \"=== reports interlingua ===\"; ls reports/ | grep -i interlingua; echo \"=== models ===\"; ls -la tools/interactions/modele_interlingua.py tools/tests/interactions/test_modele_interlingua.py 2>/dev/null", "description": "Inspect porte and existing  … [9 caractères tronqués]`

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
… [6584 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,170p tools/interactions/corpus_interlingua.py; echo \"=== rendre ===\"; sed -n 620,700p tools/interactions/formats.py", "description": "Read corpus_semantique and formats.rendre"}`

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
… [10208 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,110p tools/interactions/corpus_reel_interlingua.py; sed -n 260,460p tools/interactions/corpus_reel_interlingua.py", "description": "Read corpus_reel functions"}`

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
… [11267 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"documents_formats\" tools/interactions/*.py | head -20; echo \"=== torch in repo ===\"; grep -rln \"import torch\" tools/ | head -20; echo \"=== formats ===\"; python3 -c \"\nfrom tools.interactions import formats as F\nprint(F.formats_ids())\nfrom tools.interactions import c … [267 caractères tronqués]`

  ```
tools/interactions/corpus_interactions.py:45:def documents_formats(n: int = 12) -> list[dict]:
tools/interactions/corpus_interactions.py:63:    docs = documents_formats(n)
tools/interactions/corpus_interactions.py:82:def documents_formats_robustes(n: int = 60) -> list[dict]:
tools/interactions/corpus_interactions.py:111:    docs = documents_formats_robustes(n)
tools/interactions/corpus_interlingua.py:115:    docs = CI.documents_formats_robustes(n)
tools/interactions/drave_n0.py:41:from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
tools/interactions/drave_n0.py:376:    docs = documents_formats(12)
tools/interactions/drvm_modeles.py:23:from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
tools/interactions/drvm_modeles.py:31:    docs = documents_formats(12)
tools/interactions/natif_multisurface.py:53:from tools.interactions.corpus_interactions import documents_formats  # noqa: E402
tools/interactions/natif_multisurface.py:360:    docs = documents_formats(12)
=== torch in repo ===
tools/trace_gpu.py
tools/essai_decharge.py
tools/essai_blocs.py
tools/porte-reparti-moteur.sh
tools/porte_moteur.py
tools/speculatif.py
tools/ce
… [552 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,80p tools/tests/interactions/test_modele_interlingua.py; echo \"=== formats.json ===\"; cat tools/interactions/formats.json", "description": "Inspect test style and formats registry"}`

  ```
"""Tests C4 — baseline modèle natif sur l'interlingua (rapides, sans réseau)."""
from __future__ import annotations

import json
import unittest

from tools.interactions import actions as A
from tools.interactions import corpus_interlingua as C
from tools.interactions import formats as F
from tools.interactions import interlingua as I
from tools.interactions import modele_interlingua as M
from tools.interactions.commun import Refus
from tools.interactions.sondes import aplatir, features_texte


class TestModeleInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cs = C.corpus_semantique(60, 0)
        docs = cls.cs["documents"]
        cls.formats = list(F.formats_ids())
        cls.train = [d for d in docs if d["fold"] in (2, 3, 4)]
        cls.dev = [d for d in docs if d["fold"] == 1]
        cls.test = [d for d in docs if d["fold"] == 0]
        cls.doc = docs[0]

        def ex(sel, fid):
            fs, ys = [], []
            for d in sel:
                fs.append(M.features_surface(d["surfaces"][fid], fid))
                ys.append(d["classe"])
            return fs, ys

        cls.f_tr, cls.y_tr = ex(cls.train, "markdown")
       
… [4835 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as CI, corpus_reel_interlingua as CR, formats as F\nfrom tools.interactions.corpus_interactions import documents_formats_robustes\ncs = CI.corpus_semantique(60,0)\ncr = CR.corpus_reel(90,0)\nprint(\"C3 docs\", len(cs[\" … [861 caractères tronqués]`

  ```
C3 docs 60
C3d docs 90
== C3
console-texte min 110 median 129 max 155 over512 0
html min 226 median 255 max 290 over512 0
json-rsn min 140 median 157 max 180 over512 0
markdown min 87 median 104 max 129 over512 0
xml min 208 median 231 max 259 over512 0
csv min 119 median 138 max 167 over512 0
corps sample: {'type': 'document', 'titre': 'Document  0  ALPHA', 'paragraphes': ['ALPHA Beta gamma delta; epsilon; zeta', 'alpha beta gamma delta EPSILON'], 'liste': ['gamma']}
surf md: '# Document  0  ALPHA\n\n> ALPHA Beta gamma delta; epsilon; zeta\n\n> alpha beta gamma delta EPSILON\n\n- gamma\n'
== C3d
console-texte min 156 median 293 max 506 over512 0
html min 267 median 404 max 617 over512 11
json-rsn min 196 median 333 max 550 over512 4
markdown min 142 median 279 max 492 over512 0
xml min 260 median 397 max 610 over512 11
csv min 168 median 305 max 522 over512 1
corps sample: {'type': 'document', 'titre': 'Extrait', 'paragraphes': ["langue des profils de trigrammes de caractères par langue 398 langues UDHR voir 7 ou un profil de secours à mots-outils l'indice de langue est un prior 0 02 jamais un verdict un score sous le seuil rend und script"], 'liste': []}
surf md: "# Extrait\n\n> 
… [305 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,140p tools/interactions/corpus_interactions.py; echo \"=== sample real doc ===\"; python3 - <<'PY'\nfrom tools.interactions import corpus_reel_interlingua as CR\ncr=CR.corpus_reel(9,0)\nd=cr[\"documents\"][0]\nprint(repr(d[\"corps\"][\"paragraphes\"][0])[:200])\nprint(repr(d[\" … [195 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""corpus_interactions.py — I07 : corpus multi-formats/actions et sondes de neutralité.

Le corpus est **construit par le code** (reproductible) : 12 documents neutres × 3 formats
(`console-texte`, `html`, `json-rsn`), 12 actions × 3 surfaces (`commande-console`,
`requete-http`, `evenement-ui`), des paires équivalentes et des paires négatives. Les sondes
sont des Naïve Bayes déterministes (`sondes.py`) sur des features du **corps** ; le découpage
est **par document** (8 train / 4 test) pour ne pas mesurer la mémorisation.

- **sonde de format** (corps → format) : doit être au **hasard** ;
- **sonde de classe** (corps → classe lexicale) : doit **réussir** ;
- **contrôles négatifs** : étiquettes de classe inversées → la sonde de classe chute ;
  format injecté dans le corps → la sonde de format réussit (le contrôle attrape la fuite).
Fiche : [`I07-corpus-sondes.md`](../../docs/pilotage/backlog/I07-corpus-sondes.md).

Usage :
  python3 -m tools.interactions.corpus_interactions --porte
  python3 -m tools.interactions.corpus_interactions --mesure reports/i07-corpus-interactions.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
… [6168 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import corpus_interlingua as CI, corpus_reel_interlingua as CR, formats as F\ncs=CI.corpus_semantique(60,0)\ncr=CR.corpus_reel(90,0)\ndef ser(c):\n    return \"|\".join([c[\"type\"],c[\"titre\"],\"¶\".join(c[\"paragraphes\"]),\"¶\".join(c[\"list … [778 caractères tronqués]`

  ```
C3 docs 60 unique ser 60
  console-texte unique 60 maxlen 155
  html unique 60 maxlen 290
  json-rsn unique 60 maxlen 180
  markdown unique 60 maxlen 129
  xml unique 60 maxlen 259
  csv unique 60 maxlen 167
C3d docs 90 unique ser 90
  console-texte unique 90 maxlen 506
  html unique 90 maxlen 617
  json-rsn unique 90 maxlen 550
  markdown unique 90 maxlen 492
  xml unique 90 maxlen 610
  csv unique 90 maxlen 522
overlap ser C3/C3d 0
cuda True Quadro RTX 5000
threads 20
CLES_CAPACITES = {"lire", "rendre", "detecte", "miroir"}


# --------------------------------------------------------------------------- le corps neutre

def valide_document(corps: Any) -> dict:
    """Le corps neutre pilote : un document {type, titre, paragraphes, liste}, clés fermées."""
    valide_corps(corps)
    if not isinstance(corps, dict):
        raise Refus("CORPS_INVALIDE", "un document neutre est un objet")
    if set(corps) != CLES_DOCUMENT:
        raise Refus("CORPS_INVALIDE",
                    f"clés attendues exactement {sorted(CLES_DOCUMENT)}, reçues {sorted(corps)}")
    if corps["type"] != "document":
        raise Refus("CORPS_INVALIDE", "type attendu : document")
    if not isinstance(corps[
… [813 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,120p tools/interactions/modele_interlingua.py; echo \"=== Refus ===\"; sed -n 1,80p tools/interactions/commun.py", "description": "Inspect Refus and model module conventions"}`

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
… [7063 caractères tronqués]
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite T-3 : écris decodeur_appris_torch.py + test + rapport/JSON (petit générateur char/GRU ou baseline, A/B vs formats.rendre, contrôles), lance test + porte, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Writing the PyTorch learned decoder module now.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py", "content": "#!/usr/bin/env python3\n\"\"\"decodeur_appris_torch.py — T-3 : décodeur/générateur sémantique appris (baseline PyTorch).\n\nObjet neutre `{type, titre, paragraphes, liste}` -> sur … [50971 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/decodeur_appris_torch.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Smoke-testing the module with a tiny run and timing.

- **bash** `{"command": "time python3 -m tools.interactions.decodeur_appris_torch --mesure /tmp/t3_smoke.json --n-c3 15 --n-reels 0 --epochs 2 --batch-size 16 --embedding 16 --cache 32 --longueur-max 96 --device cpu --sans-controles && python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/t3_smoke.json'))\nprin … [556 caractères tronqués]`

  ```
T-3 écrit /tmp/t3_smoke.json | device=cpu params=90045 appris exact=0.0 char=0.0544 symbolique exact=1.0 temps=3.2968s
cpu 15 {'dev': 3, 'test': 3, 'train': 9}
test global {'char_accuracy': 0.0544, 'exact_match': 0.0, 'exact_match_n': 0, 'similarite': 0.074}
par format {'console-texte': 0.0243, 'csv': 0.0347, 'html': 0.0694, 'json-rsn': 0.059, 'markdown': 0.0903, 'xml': 0.0486}
symbolique 1.0
disjoint {'docs_test_dans_train': 0, 'fuite_entrees_train_test': 0, 'fuite_ids_dev_test': 0, 'fuite_ids_train_dev': 0, 'fuite_ids_train_test': 0, 'fuite_surfaces_train_dev': 0, 'fuite_surfaces_train_test': 0, 'ok': True, 'test_dans_train': 0}
refus {'modele_non_entraine': {'attendu': 'PORT_NON_ENTRAINE', 'code': 'PORT_NON_ENTRAINE', 'refus': True, 'refuse': True}, 'objet_hors_domaine': {'attendu': 'HORS_DOMAINE', 'code': 'HORS_DOMAINE', 'refus': True, 'refuse': True}, 'format_inconnu': {'attendu': 'FORMAT_INCONNU', 'code': 'FORMAT_INCONNU', 'refus': True, 'refuse': True}}
[stderr]

real	0m6,221s
user	0m24,184s
sys	0m0,873s
  ```

### 🤖 Assistant

⏵ Launching the full GPU measurement in background; writing tests meanwhile.

- **bash** `{"command": "python3 -m tools.interactions.decodeur_appris_torch --mesure reports/interlingua-decodeur-appris.json --n-c3 60 --n-reels 90 --seed 0 --epochs 15 --batch-size 16 --lr 0.003 --embedding 48 --cache 128 --couches 1 --longueur-max 512 2>&1 | tee /tmp/t3_full.log", "description": "Run full T … [50 caractères tronqués]`

  ```
started background job bash-2271
  ```

- **bash** `{"command": "sed -n 1,60p tools/tests/interactions/test_corpus_reel_interlingua.py", "description": "Check test style for skip/setup"}`

  ```
#!/usr/bin/env python3
"""Tests C3d — corpus réel interlingua (sources bornées, déterministe, contrôles)."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

from tools.interactions import corpus_reel_interlingua as M
from tools.interactions import formats as F

RACINE = pathlib.Path(__file__).resolve().parents[3]


def _json_strict(texte: str):
    def _rejette(const: str):
        raise ValueError(f"constante interdite : {const}")

    return json.loads(texte, parse_constant=_rejette)


@unittest.skipUnless(M.sources_disponibles(), "sources locales du corpus réel absentes")
class TestCorpusReelInterlingua(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cr = M.corpus_reel(90, 0)
        cls.mesure = M.mesurer(seeds=(0, 1), n=90)

    def test_construction_equilibre_et_provenance(self):
        cr = self.cr
        self.assertEqual(cr["n_docs"], 90)
        self.assertEqual(cr["tailles"]["par_classe"],
                         {c: 30 for c in M.CLASSES})
        self.assertEqual(len(cr["documents"]), 90)
        self.assertEqual(len({d["id"] for d in cr["documents"]}), 90)
        
… [1124 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_decodeur_appris_torch.py", "content": "#!/usr/bin/env python3\n\"\"\"Tests T-3 — décodeur/générateur sémantique appris PyTorch (rapides, tmpdir, sans réseau).\"\"\"\nfrom __future__ import annotations\n\nimp … [11562 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_decodeur_appris_torch.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

background job bash-2271 (bash: python3 -m tools.interactions.decodeur_appris_torch --mesure reports/interlingua-decodeur-appris.json --n-c3 60 --n-reels 90 --seed 0 --epochs 15 --batch-size 16 --lr 0.003 --embedding 48 --cache 128 --couches 1 --longueur-max 512 2>&1 | tee /tmp/t3_full.log) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Full measurement finished; reading results and running the new test suite.

- **bash** `{"command": "cat /tmp/t3_full.log; echo \"---\"; time python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v", "description": "Read measurement log and run tests"}`

  ```
T-3 écrit reports/interlingua-decodeur-appris.json | device=cuda params=1053526 appris exact=0.0 char=0.1115 symbolique exact=1.0 temps=54.3514s
---
T-3 écrit /tmp/tmpxie8tnr0/rapport.json | device=cpu params=90045 appris exact=0.0 char=0.0191 symbolique exact=1.0 temps=1.1233s
[stderr]
test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_train) ... FAIL
test_evaluation_metriques_et_symbolique (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_evaluation_metriques_et_symbolique) ... ok
test_jeu_disjoint_6_formats_et_troncature (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_jeu_disjoint_6_formats_et_troncature) ... FAIL
test_mesure_controles_et_cli_json_strict (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_mesure_controles_et_cli_json_strict) ... ok
test_modele_entraine_decoder_et_refus (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_modele_entraine_decoder_et_refus) ... ok
test_serialisation_et_validation (tools.tests.interaction
… [1737 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='reports/interlingua-decodeur-appris.json'\nd=json.load(open(p))\nprint('device',d['dispositif']['device'],d['dispositif']['gpu_nom'],'torch',d['dispositif']['torch'])\nprint('temps',d['temps_s'])\nprint('params',d['modele']['parametres_total'],d['modele … [747 caractères tronqués]`

  ```
device cuda Quadro RTX 5000 torch 2.16.0+cu132
temps {'construction_jeu': 0.1649, 'controles': 30.0678, 'entrainement': 11.3474, 'evaluation_dev': 6.3776, 'evaluation_test': 6.3802, 'symbolique': 0.008, 'total': 54.3514}
params 1053526 {'console-texte': 175181, 'csv': 175181, 'html': 175791, 'json-rsn': 175791, 'markdown': 175791, 'xml': 175791}
tailles {'documents': 150, 'exemples': 900, 'formats': 6, 'longueur_cible_moyenne': 271.2, 'longueur_entree_max_observee': 496, 'longueur_max': 512, 'par_split_documents': {'dev': 30, 'test': 30, 'train': 90}, 'par_split_exemples': {'dev': 180, 'test': 180, 'train': 540}, 'troncatures_par_format': {'console-texte': 0, 'csv': 1, 'html': 11, 'json-rsn': 4, 'markdown': 0, 'xml': 11}, 'troncatures_total': 27}
test global {'char_accuracy': 0.1115, 'exact_match': 0.0, 'exact_match_n': 0, 'similarite': 0.1946}
test par_doc {'char_accuracy_moyenne_par_doc': 0.1115, 'documents': 30, 'exact_moyen_par_doc': 0.0, 'exact_tous_formats': 0.0, 'exact_tous_formats_n': 0}
dev global {'char_accuracy': 0.1134, 'exact_match': 0.0, 'exact_match_n': 0, 'similarite': 0.1943}
par format:
  console-texte {'char_accuracy': 0.0762, 'exact_match': 0.0, 'exact_match_n':
… [2848 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/interlingua-decodeur-appris.json'))\nfor f,h in d['modele']['historique_entrainement'].items():\n    print(f, h)\nPY", "description": "Inspect training histories"}`

  ```
console-texte {'epochs': 15, 'n_dev': 30, 'n_train': 90, 'parametres': 0, 'perte_dev_finale': 1.9265, 'perte_dev_meilleure': 1.9265, 'perte_train_finale': 1.8718, 'perte_train_initiale': 4.1571, 'vocab_entree': 109, 'vocab_sortie': 109}
csv {'epochs': 15, 'n_dev': 30, 'n_train': 90, 'parametres': 0, 'perte_dev_finale': 1.8814, 'perte_dev_meilleure': 1.8814, 'perte_train_finale': 1.8381, 'perte_train_initiale': 4.1107, 'vocab_entree': 109, 'vocab_sortie': 109}
html {'epochs': 15, 'n_dev': 30, 'n_train': 90, 'parametres': 0, 'perte_dev_finale': 1.4147, 'perte_dev_meilleure': 1.4147, 'perte_train_finale': 1.3755, 'perte_train_initiale': 4.1703, 'vocab_entree': 109, 'vocab_sortie': 111}
json-rsn {'epochs': 15, 'n_dev': 30, 'n_train': 90, 'parametres': 0, 'perte_dev_finale': 1.7016, 'perte_dev_meilleure': 1.7016, 'perte_train_finale': 1.6689, 'perte_train_initiale': 4.1575, 'vocab_entree': 109, 'vocab_sortie': 111}
markdown {'epochs': 15, 'n_dev': 30, 'n_train': 90, 'parametres': 0, 'perte_dev_finale': 2.0358, 'perte_dev_meilleure': 2.0358, 'perte_train_finale': 1.9693, 'perte_train_initiale': 4.1475, 'vocab_entree': 109, 'vocab_sortie': 111}
xml {'epochs': 15, 'n_dev': 30, 'n_train': 9
… [182 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\n# check permuter fixed points currently in tiny dataset\nfrom tools.interactions import decodeur_appris_torch as D\njeu=D.construire_jeu(n_c3=15,n_reels=0,seed=0,longueur_max=96)\ntrain=[e for e in jeu['exemples'] if e['split']=='train']\nperm=D.permuter_cibles(train,s … [193 caractères tronqués]`

  ```
par id fixed 0 n 54
  ```

### 🤖 Assistant

⏵ Fixing the permutation control and params history, then aligning the tests.

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/interactions/decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\nold='''def permuter_cibles(exemples: list[dict], seed: int = 0) -> list[dict]:\n    \"\"\"Contrôle négatif : permute (dérange) les surfaces cibles du train p … [2877 caractères tronqués]`

  ```
module patched
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/tests/interactions/test_decodeur_appris_torch.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('''        ex_test = copy.deepcopy(next(e for e in jeu_fuite[\"exemples\"]\n                                     if e[\"split\"] == \" … [2330 caractères tronqués]`

  ```
test patched
  ```

### 🤖 Assistant

⏵ Running the corrected test suite.

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v", "description": "Run T-3 unit tests"}`

  ```
T-3 écrit /tmp/tmpg6gqs059/rapport.json | device=cpu params=90045 appris exact=0.0 char=0.0191 symbolique exact=1.0 temps=0.8706s
[stderr]
test_controles_permutation_aleatoire_et_vocab_train (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_controles_permutation_aleatoire_et_vocab_train) ... ok
test_evaluation_metriques_et_symbolique (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_evaluation_metriques_et_symbolique) ... ok
test_jeu_disjoint_6_formats_et_troncature (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_jeu_disjoint_6_formats_et_troncature) ... ok
test_mesure_controles_et_cli_json_strict (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_mesure_controles_et_cli_json_strict) ... ok
test_modele_entraine_decoder_et_refus (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_modele_entraine_decoder_et_refus) ... ok
test_serialisation_et_validation (tools.tests.interactions.test_decodeur_appris_torch.TestDecodeurApprisTorch.test_serialisation_et_validation) ... ok

----------------------------------------------------------
… [82 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Re-running the full GPU measurement with patched controls.

- **bash** `{"command": "python3 -m tools.interactions.decodeur_appris_torch --mesure reports/interlingua-decodeur-appris.json --n-c3 60 --n-reels 90 --seed 0 --epochs 15 --batch-size 16 --lr 0.003 --embedding 48 --cache 128 --couches 1 --longueur-max 512 2>&1 | tee /tmp/t3_full2.log", "description": "Re-run fu … [54 caractères tronqués]`

  ```
started background job bash-2291
  ```

- **bash** `{"command": "sed -n 1,80p reports/rapport-interlingua-modele.md", "description": "Inspect existing report markdown style"}`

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
… [3517 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Waiting for the full measurement to finish before writing the report.

- **job_output** `{"job_id": "bash-2291", "wait": true, "timeout_ms": 120000}`

  ```
T-3 écrit reports/interlingua-decodeur-appris.json | device=cuda params=1053526 appris exact=0.0 char=0.1115 symbolique exact=1.0 temps=56.0083s
[status: completed, exit code: 0]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/interlingua-decodeur-appris.json'))\nprint('temps',d['temps_s'])\nprint('dispositif', {k:d['dispositif'][k] for k in ['torch','cuda_disponible','device','gpu_nom','seed','epochs','batch_size','lr','embedding','cache','couches','lo … [1237 caractères tronqués]`

  ```
temps {'construction_jeu': 0.1729, 'controles': 30.7219, 'entrainement': 10.9961, 'evaluation_dev': 7.0492, 'evaluation_test': 7.0537, 'symbolique': 0.0086, 'total': 56.0083}
dispositif {'torch': '2.16.0+cu132', 'cuda_disponible': True, 'device': 'cuda', 'gpu_nom': 'Quadro RTX 5000', 'seed': 0, 'epochs': 15, 'batch_size': 16, 'lr': 0.003, 'embedding': 48, 'cache': 128, 'couches': 1, 'longueur_max': 512}
sources {'c3_demandes': 60, 'reels_demandes': 90, 'reels_disponibles': True, 'reels_effectifs': 90}
tailles {'documents': 150, 'exemples': 900, 'formats': 6, 'longueur_cible_moyenne': 271.2, 'longueur_entree_max_observee': 496, 'longueur_max': 512, 'par_source': {'C3': 60, 'C3d': 90}, 'par_split_documents': {'dev': 30, 'test': 30, 'train': 90}, 'par_split_exemples': {'dev': 180, 'test': 180, 'train': 540}, 'troncatures_par_format': {'console-texte': 0, 'csv': 1, 'html': 11, 'json-rsn': 4, 'markdown': 0, 'xml': 11}, 'troncatures_total': 27}
modele 1053526 {'console-texte': 175181, 'csv': 175181, 'html': 175791, 'json-rsn': 175791, 'markdown': 175791, 'xml': 175791}
test global {'char_accuracy': 0.1115, 'exact_match': 0.0, 'exact_match_n': 0, 'similarite': 0.1946}
par_doc {'char_accur
… [1478 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the T-3 report markdown from the measured JSON.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-decodeur-appris.md", "content": "# Rapport — T-3, décodeur/générateur sémantique appris (baseline PyTorch)\n\n**Ligne** : C4 (limite actuelle : pas de générateur/décodeur neuronal) — mission T-3.\n**Dispositif … [6317 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-decodeur-appris.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running the Interlingua gate and verifying no other tracked report changed.

- **bash** `{"command": "bash tools/porte-interlingua.sh", "description": "Run porte-interlingua gate", "timeoutMs": 180000}`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 95 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 14 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 95 tests, 13.94 s)
  ```

- **bash** `{"command": "git status --short; echo \"--- tracked reports modified ---\"; git diff --name-only -- reports/; echo \"--- untracked new files ---\"; git ls-files --others --exclude-standard tools/interactions/decodeur_appris_torch.py tools/tests/interactions/test_decodeur_appris_torch.py reports/rapp … [377 caractères tronqués]`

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
?? tools/interactions/decodeur_appris_torch.py
?? tools/interactions/modele_torch_interlingua.py
?? tools/interactions/tete_drvm_torch.py
?? tools/tests/interactions/test_decodeur_appris_torch.py
?? tools/tests/interactions/te
… [463 caractères tronqués]
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "T-3 terminé (aucun commit, aucun fichier existant modifié par T-3).\nFichiers créés : tools/interactions/decodeur_appris_torch.py, tools/tests/interactions/test_decodeur_appris_torch.py, reports/interlingua-decodeur-appris.json, report … [1752 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

⏵ Terminé : T-3 livré et rapport envoyé au parent.

- **Fichiers créés** (aucun existant modifié, pas de commit) : `tools/interactions/decodeur_appris_torch.py`, `tools/tests/interactions/test_decodeur_appris_torch.py`, `reports/rapport-interlingua-decodeur-appris.md`, `reports/interlingua-decodeur-appris.json`.
- **API** : `serialiser_objet`, `construire_jeu`, `verifier_disjoint`, `DecoderAppris.{entrainer,decoder,generer_lot,evaluer}`, `comparer_symbolique`, `mesurer`, CLI `--mesure`.
- **Dispositif** : C3 60 + C3d 90 = 150 docs / 900 ex., split 90/30/30 docs, 6 formats, GRU char attention emb 48/cache 128/1 couche, 1 053 526 params (6 modèles), 15 époques, CUDA RTX 5000, 56,0 s total.
- **Chiffres** : appris exact 0/180 tous formats, char accuracy 11,15 %, similarité 19,46 % ; symbolique `formats.rendre` exact 180/180 en 0,0086 s.
- **Contrôles** : fuite 0, vocabulaire train seul, surfaces permutées exact 0 / char 3,21 %, cible aléatoire exact 0 / char 0,51 %, refus `PORT_NON_ENTRAINE`/`HORS_DOMAINE`/`FORMAT_INCONNU`, JSON strict.
- **Validation** : 6 tests OK en 7,7 s ; `porte-interlingua.sh` verte (95 tests, 13,94 s).

