# Session DSH — relecture

- identifiant : `b96f8619-b805-4cf6-9620-b967a29d37a1`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:23:18
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-8 — porte de conformité Interlingua**, **écris vite (≤10 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/porte-interlingua.sh` (exécutable), `reports/rapport-interlingua-porte.md`, `reports/interlingua-porte.json`. Ne modifie aucun fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1. (Le principal mettra à jour le compteur de portes/état.)
Regarde 2 portes existantes (`head -40 tools/porte-i12.sh`, `head -30 tools/porte-action.sh`) pour le style/last line « ✅ porte ... verte » et le code de sortie non nul en cas d'échec.
La porte doit lancer, séquentiellement, avec sortie claire et `set -euo pipefail` :
1. tests Interlingua : `python3 -m unittest tools.tests.interactions.test_interlingua tools.tests.interactions.test_corpus_interlingua tools.tests.interactions.test_contrats_modules tools.tests.interactions.test_panini_hub tools.tests.interactions.test_boucle_verification tools.tests.interactions.test_modele_interlingua` (ajoute `test_parcours_interlingua` seulement s'il existe au moment où tu l'écris ; sinon liste les 6) ;
2. vérifications de fond : modules importables, **6 formats** dans registre, **12 actions/3 capacités**, **1 interaction** (via `python3 - <<'PY'` ou CLI `--porte`/`--mesure` s'ils existent), `interlingua.equivalents`/projection, JSON des rapports `interlingua-*.json` strict (pas NaN) ;
3. contrôle négatif de la porte elle-même : par exemple un `python3 - <<'PY'` qui vérifie que `Refus`/codes attendus sont levés sur un cas invalide (objet hash altéré ou requête invalide) ; la porte échoue si un refus attendu n'est pas levé ;
4. mesure le temps total, affiche une ligne finale `✅ porte interlingua verte (6 chantiers, ... tests, ...)` ; code 0 seulement si tout est vert.
Dans le rapport/JSON : ce que la porte verrouille, commandes, tests/comptes/temps (mesure réelle), contrôles négatifs, limites (la porte n'inclut pas la passe complète 112+ portes ni le montage FUSE, pas de preuve formelle), ce qui pourrait être faux. JSON strict.
Vérifie `bash tools/porte-interlingua.sh` (doit être verte, <30 s) et `python3 -m json.tool reports/interlingua-porte.json >/dev/null`. Compte rendu ≤6 lignes : contenu de la porte, tests/temps, statut, limites, fichiers. Ne commit pas.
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

⏵ Inspecting existing door scripts and Interlingua test layout

- **bash** `{"command": "head -40 tools/porte-i12.sh; echo ---; head -30 tools/porte-action.sh; echo ---; ls tools/tests/interactions/ | grep -i interlingua; echo ---; ls reports/interlingua-*.json 2>/dev/null; echo ---; git branch --show-current", "description": "Read door scripts and list Interlingua files"}`

  ```
#!/bin/bash
# porte-i12.sh — A1/I12 : jeton, quota, sessions isolées, persistance du socle.
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I12 — RÉSEAU, SESSIONS, PERSISTANCE ==="
python3 -m tools.interactions.sessions --porte || exit 1
python3 -m unittest tools.tests.interactions.test_i12 >/tmp/porte-i12-tests.log 2>&1
if [ $? -ne 0 ]; then
  echo "  ❌ tests en échec (voir /tmp/porte-i12-tests.log)"
  tail -30 /tmp/porte-i12-tests.log
  exit 1
fi
echo "  ✅ tests $(grep -oE 'Ran [0-9]+ tests' /tmp/porte-i12-tests.log | head -1)"
python3 -m tools.interfaces.mesure_i12 --porte
CODE=$?
[ "$CODE" = 0 ] && echo "✅ porte I12 verte" || echo "❌ porte I12 ROUGE (code $CODE)"
exit "$CODE"
---
#!/bin/bash
# porte-action.sh — I02 : une action est une opération typée, pas un appel de fonction.
#
# Ce qu'elle vérifie : le contrat RSN-action et le registre de capacités (fermé), la parité
# des trois surfaces (commande console, requête HTTP, événement UI), l'idempotence de
# l'identifiant, et les refus nommés (verbe, cible, paramètre, format).
set -u
cd "$(dirname "$0")/.."
echo "=== PORTE I02 — RSN-ACTION ==="
python3 -m unittest tools.tests.interactions.test_actions >/tmp/porte-action-tests.log 
… [685 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/ | head -50; echo ---; grep -rl \"interlingua\" tools --include=\"*.py\" | head -30", "description": "Find Interlingua modules and tests"}`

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
test_contrats_modules.py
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

… [486 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/test_panini_hub.py tools/tests/interactions/test_parcours_interlingua.py 2>&1; echo ---; grep -nE \"^class |^def |Refus|FORMATS|CAPACITES|def --porte|--porte|--mesure\" tools/interactions/interlingua.py | head -60; echo ---; tail -50 tools/interactions/interl … [69 caractères tronqués]`

  ```
ls: cannot access 'tools/tests/interactions/test_parcours_interlingua.py': No such file or directory
tools/tests/interactions/test_panini_hub.py
---
7:réparation silencieuse : toute entorse donne un `Refus` nommé de `tools.interactions.commun`.
17:    Refus,
53:def dictionnaire_interlingua() -> dict:
63:def _texte(valeur: Any, code: str, message: str) -> str:
65:        raise Refus(code, message)
69:        raise Refus(code, message + " (UTF-8 invalide)") from exc
73:def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
79:            raise Refus(code, f"flottant non fini interdit dans {chemin}")
85:            raise Refus(code, f"chaîne non UTF-8 dans {chemin}") from exc
93:                raise Refus(code, f"clé non textuelle dans {chemin}")
96:    raise Refus(code, f"type non neutre dans {chemin} : {type(valeur).__name__}")
99:def _canon_json(valeur: Any) -> str:
104:        raise Refus("INTERLINGUA_INVALIDE", f"valeur non sérialisable : {exc}") from exc
107:def _valide_dictionnaire(dico: Any) -> dict:
109:        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
112:        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE", "dictionnaire : sc
… [5397 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"registre|formats|actions|capacites|6|12|3|1 interaction|equivalents|projection|Refus\" tools/interactions/interlingua.py | head -80", "description": "Search key invariants in Interlingua module"}`

  ```
7:réparation silencieuse : toute entorse donne un `Refus` nommé de `tools.interactions.commun`.
16:from tools.interactions.commun import (
17:    Refus,
35:    "schema", "version", "id", "sha256", "type_semantique", "corps",
42:    "schema", "version", "id", "sha256", "corps", "annotation",
65:        raise Refus(code, message)
69:        raise Refus(code, message + " (UTF-8 invalide)") from exc
79:            raise Refus(code, f"flottant non fini interdit dans {chemin}")
85:            raise Refus(code, f"chaîne non UTF-8 dans {chemin}") from exc
93:                raise Refus(code, f"clé non textuelle dans {chemin}")
96:    raise Refus(code, f"type non neutre dans {chemin} : {type(valeur).__name__}")
104:        raise Refus("INTERLINGUA_INVALIDE", f"valeur non sérialisable : {exc}") from exc
109:        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
112:        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE", "dictionnaire : schema inconnu")
116:        raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE", "dictionnaire : version attendue 1")
121:            raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
128:                raise Refus("DICTIONNAIRE_INTERLINGUA_INVALIDE",
131:    
… [4498 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/ | grep -E \"registre|format|action|capac|interaction|panini|corpus_|modele_|contrats_|boucle\"; echo ---; grep -nE \"formats|FORMATS|registre|porter|porte\" tools/interactions/formats.py 2>/dev/null | head -30; echo ---; grep -nE \"CAPACITES|ACTIONS|actions|porte\ … [129 caractères tronqués]`

  ```
actions.py
boucle_verification.py
capacites.json
contrats_modules.py
corpus_interactions.py
corpus_interlingua.py
formats.json
formats.py
interaction.py
modele_interlingua.py
panini_hub.py
---
2:"""formats.py — I01 : le contrat `BlocFormat`, le registre et six formats pilotes.
5:relit ; le format vit dans l'**annotation**, jamais dans le corps. Six formats pilotes :
8:fiche [`I01-formats.md`](../../docs/pilotage/backlog/I01-formats.md).
11:  python3 -m tools.interactions.formats --porte
12:  python3 -m tools.interactions.formats --mesure reports/i01-formats.json
13:  python3 -m tools.interactions.formats --demo
37:FORMATS_PATH = pathlib.Path(__file__).resolve().with_name("formats.json")
70:# --------------------------------------------------------------------------- formats pilotes
513:# --------------------------------------------------------------------------- le registre
515:def charger_registre() -> dict:
516:    """Charge le registre fermé `formats.json` ; une clé ou un format inconnu est refusé."""
521:        data = json.loads(FORMATS_PATH.read_text(encoding="utf-8"))
523:        raise Refus("FORMAT_INCONNU", f"registre des formats illisible : {exc}") from exc
524:    if not
… [2932 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor f in [\"reports/interlingua-contrats.json\",\"reports/interlingua-corpus.json\",\"reports/interlingua-modele.json\",\"reports/interlingua-panini-hub.json\",\"reports/interlingua-verification.json\",\"reports/interlingua-modele-natif.json\"]:\n    try:\ … [437 caractères tronqués]`

  ```
reports/interlingua-contrats.json ['actions', 'contrat', 'controles', 'incertitudes', 'interaction', 'interlingua', 'limites', 'modules', 'negatifs', 'ok']
reports/interlingua-corpus.json ['schema', 'version', 'seeds', 'semantique', 'actions', 'traces', 'controles', 'temps_s', 'limites']
reports/interlingua-modele.json ['schema', 'version', 'contrat', 'chiffres', 'controles_negatifs', 'limites', 'ce_qui_pourrait_etre_faux', 'dispositif', 'ligne_roadmap']
reports/interlingua-panini-hub.json ['schema', 'version', 'dispositif', 'objets', 'index', 'requetes', 'projection', 'export_import', 'ontowave', 'controles_negatifs']
reports/interlingua-verification.json ['schema', 'version', 'ok', 'dispositif', 'chiffres', 'controles_negatifs', 'rejeu', 'limites', 'ce_qui_pourrait_etre_faux']
reports/interlingua-modele-natif.json ['schema', 'version', 'seeds', 'dispositif', 'encodeur', 'decodeur', 'interpreteur', 'politique', 'controles_negatifs', 'controles']
---
tools/interactions/interlingua.py:22:SCHEMA = "drave.interlingua.objet"
tools/interactions/interlingua.py:23:SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
tools/interactions/interlingua.py:24:VERSION_DICTIONNAIRE = 1
tools/interactions
… [3670 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m tools.interactions.formats --porte; echo FCODE=$?; python3 -m tools.interactions.actions --porte; echo ACODE=$?; python3 -m tools.interactions.interaction --porte; echo ICODE=$?; echo ---; grep -nE \"^def |__main__|--porte|interaction\" tools/interactions/interaction.py | hea … [314 caractères tronqués]`

  ```
✅ porte format verte : 6 formats (console-texte, html, json-rsn, markdown, xml, csv), miroir, invariance, refus nommés
FCODE=0
  ✅ porte action verte : 3 capacités, 3 surfaces, parité et refus nommés
ACODE=0
  ✅ porte interaction verte : états, clarification, confirmation, annulation, interruption, refus
ICODE=0
---
2:"""interaction.py — I03 : le protocole d'interaction (état + événement → état/action/refus).
9:Contrat : [`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md)
10:§ 3.3 ; fiche [`I03-interaction.md`](../../docs/pilotage/backlog/I03-interaction.md).
13:  python3 -m tools.interactions.interaction --porte
14:  python3 -m tools.interactions.interaction --mesure reports/i03-interaction.json
15:  python3 -m tools.interactions.interaction --demo
30:from tools.interactions import actions as A  # noqa: E402
31:from tools.interactions.commun import (  # noqa: E402
47:def empreinte_etat(candidats: list[dict]) -> str:
52:def _candidat(action: dict, indice: int) -> dict:
67:        "provenance": {"operateur": "interaction.demande", "capacite": action.get("capacite"),
89:    """Une session d'interaction : un état courant, une pile d'états, un budget.""
… [1789 caractères tronqués]
  ```

- **bash** `{"command": "head -25 tools/interactions/interaction.py; echo ---; sed -n '1,60p' tools/interactions/contrats_modules.py; echo ---; tail -60 tools/interactions/contrats_modules.py; echo ---; tail -50 tools/interactions/panini_hub.py", "description": "Inspect interaction, contracts and panini hub ent … [6 caractères tronqués]`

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

---
#!/usr/bin/env python3
"""contrats_modules.py — C2 : contrats fermés de modules surface / action / interaction.

Décrit les modu
… [7222 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"^def (charger|mes|null|actions_mesure|_actions_mesure)\" tools/interactions/actions.py; sed -n '425,465p' tools/interactions/actions.py; echo ---; sed -n '545,585p' tools/interactions/formats.py; echo ---; grep -nE \"class Interaction|def |porte|interaction\" tools/interactio … [90 caractères tronqués]`

  ```
53:def charger_capacites() -> list[dict]:
335:def _actions_mesure() -> list[dict]:
374:def mesurer() -> dict:
def porte() -> int:
    erreurs: list[str] = []
    for fid, surface in (
        ("commande-console", "jouer case:4"),
        ("requete-http", '{"domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
        ("evenement-ui", '{"evenement":"action","domaine":"morpion","verbe":"jouer","cible":"case:4","parametres":{}}'),
    ):
        r = interpreter(surface, fid)
        if not r["ok"] or r["empreinte"] != empreinte(r["corps"]):
            erreurs.append(f"action simple {fid} : {r.get('refus')}")
    # même action par trois surfaces → même empreinte
    surfaces = _surfaces(_actions_mesure()[0])
    emps = {interpreter(s, f).get("empreinte") for f, s in surfaces.items()}
    if len(emps) != 1 or None in emps:
        erreurs.append(f"parité des surfaces : {emps}")
    # synonyme → même corps canonique
    r1 = interpreter("jouer case:4", "commande-console")
    r2 = interpreter("play case:4", "commande-console")
    if not (r1["ok"] and r2["ok"] and r1["empreinte"] == r2["empreinte"]):
        erreurs.append("synonyme play/jouer : corps différents")
   
… [4615 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nfrom tools.interactions import formats as F, actions as A, contrats_modules as CM, interlingua as IL\nfrom tools.interactions.commun import Refus\nprint(F.formats_ids())\nprint(A._actions_mesure().__len__())\nc=CM.conformite(); print(c[\"modules\"], c[\"ok\"])\no=IL.cr … [365 caractères tronqués]`

  ```
['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
12
{'surfaces': 6, 'actions': 12, 'capacites': 3, 'interaction': 1} True
sha256:bcd5c True ['codec', 'patchs', 'type', 'unites']
REFUS HASH_INCOHERENT
  ```

- **bash** `{"command": "time python3 -m unittest tools.tests.interactions.test_interlingua tools.tests.interactions.test_corpus_interlingua tools.tests.interactions.test_contrats_modules tools.tests.interactions.test_panini_hub tools.tests.interactions.test_boucle_verification tools.tests.interactions.test_mod … [90 caractères tronqués]`

  ```
..............................................
----------------------------------------------------------------------
Ran 46 tests in 2.507s

OK
[stderr]

real	0m2,773s
user	0m2,717s
sys	0m0,059s
  ```

- **bash** `{"command": "ls reports/ | grep -E \"^interlingua-.*json$\"; echo ---; grep -nE \"Refus|code\" tools/interactions/commun.py | head -20; echo ---; sed -n '1,45p' tools/interactions/formats.py", "description": "List Interlingua reports and refusal class"}`

  ```
interlingua-contrats.json
interlingua-corpus.json
interlingua-modele.json
interlingua-modele-natif.json
interlingua-panini-hub.json
interlingua-verification.json
---
19:class Refus(Exception):
20:    """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""
22:    def __init__(self, code: str, message: str = "") -> None:
23:        self.code = str(code)
24:        self.message = message or self.code
25:        super().__init__(f"{self.code}: {self.message}")
28:        return {"code": self.code, "message": self.message}
34:        raise Refus("CORPS_FLOTTANT", "un flottant est interdit dans le corps")
49:    return hashlib.sha256(canon_json(valeur).encode("utf-8")).hexdigest()
55:        raise Refus("CORPS_FLOTTANT", f"flottant interdit dans {chemin}")
65:                raise Refus("CORPS_CLE", f"clé non textuelle dans {chemin}")
68:    raise Refus("CORPS_TYPE", f"type interdit dans {chemin} : {type(valeur).__name__}")
76:        raise Refus("ANNOTATION_INVALIDE", "l'annotation doit être un objet")
79:            raise Refus("ANNOTATION_INVALIDE", "clé d'annotation non textuelle")
---
#!/usr/bin/env python3
"""formats.py — I01 : le contrat `BlocFormat`, le regis
… [1622 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '331,362p' tools/interactions/interlingua.py; echo ---; grep -nE \"def interpreter\" tools/interactions/actions.py; sed -n '374,424p' tools/interactions/actions.py", "description": "Inspect projection and action interpreter APIs"}`

  ```
def projeter_rsn(obj: Any) -> dict:
    """Projette le sens dans un corps RSN neutre du socle, réversible sans perte.

    Le corps est `{type: representation, codec: dictionnaire-v1, unites, patchs}` ;
    l'unique littéral porte en `ecart` le JSON canonique du payload sémantique
    (schema, type_semantique, corps, annotations, provenance, version, dictionnaire).
    """
    o = valider_objet(obj)
    payload = {
        "schema": o["schema"],
        "type_semantique": o["type_semantique"],
        "corps": o["corps"],
        "annotations": o["annotations"],
        "provenance": o["provenance"],
        "version": o["version"],
        "dictionnaire": o["dictionnaire"],
    }
    ecart = _canon_json(payload)
    corps = {
        "type": "representation",
        "codec": "dictionnaire-v1",
        "unites": [{"litteral": {"patch": 0}}],
        "patchs": [{
            "position": 0,
            "ecart": ecart,
            "raison": "interlingua",
            "contenu": {"type": "unite", "position": 0},
        }],
    }
    return _valeur_neutre(corps, "corps.rsn", "INTERLINGUA_INVALIDE")


---
261:def interpreter(surface: str, format_id: str, domaine: str | None = None) -> 
… [2313 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the Interlingua door script and running it

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-interlingua.sh", "content": "#!/bin/bash\n# porte-interlingua.sh — I-8 : porte de conformité Interlingua.\n#\n# Ce qu'elle verrouille (6 chantiers) :\n#   1. tests unitaires des six modules Interlingua (interlingua, corpus, c … [6959 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-interlingua.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\np='tools/porte-interlingua.sh'\ns=open(p).read()\ns=s.replace('if errors := [e for e in erreurs]:\\n    pass\\n\\n','')\ns=s.replace('obst jet hash altéré','objet hash altéré')\nopen(p,'w').write(s)\nPY\nchmod +x tools/porte-interlingua.sh\ntime bash tools/porte-interl … [78 caractères tronqués]`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 46 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 6 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 46 tests, 3.15 s)
CODE=0
[stderr]

real	0m3,158s
user	0m3,063s
sys	0m0,101s
  ```

### 🤖 Assistant

⏵ Writing the report and strict JSON, then re-validating everything

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-porte.md", "content": "# Rapport — porte de conformité Interlingua (I-8)\n\n**Date** : session e860c41f — branche `s/v7`\n**Dispositif** : `bash tools/porte-interlingua.sh` (exécutable, `set -euo pipefail`)\n* … [3177 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-porte.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-porte.json", "content": "{\n  \"schema\": \"drave.rapport.interlingua.porte\",\n  \"version\": 1,\n  \"date\": \"session-e860c41f\",\n  \"branche\": \"s/v7\",\n  \"ok\": true,\n  \"dispositif\": {\n    \"script\": \"t … [3036 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/interlingua-porte.json</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "sed -i 's/globbe/glob/' reports/rapport-interlingua-porte.md\nbash tools/porte-interlingua.sh\npython3 -m json.tool reports/interlingua-porte.json >/dev/null && echo JSON_OK\nls -l tools/porte-interlingua.sh\ngit status --short", "description": "Re-run door and validate JSON and file sc … [5 caractères tronqués]`

  ```
=== PORTE INTERLINGUA — CONFORMITÉ I-8 ===
[1/3] tests Interlingua (6 chantiers)
  ✅ tests Ran 46 tests (OK)
[2/3] vérifications de fond
  ✅ modules importables (6), formats 6, actions 12, capacités 3, interaction 1, équivalents+projection ok, 7 rapports JSON stricts
[3/3] contrôle négatif de la porte
  ✅ refus attendus levés (HASH_INCOHERENT, TYPE_INCONNU, ACTION_INCONNUE, FORMAT_ILLISIBLE)
✅ porte interlingua verte (6 chantiers, 46 tests, 3.03 s)
JSON_OK
-rwx--x--x. 1 stephane stephane 6813 17 déc 17:25 tools/porte-interlingua.sh
 M reports/interlingua-contrats.json
 M reports/rapport-interlingua-contrats.md
?? reports/interlingua-porte.json
?? reports/rapport-interlingua-porte.md
?? tools/porte-interlingua.sh
  ```

- **bash** `{"command": "git diff --stat reports/interlingua-contrats.json reports/rapport-interlingua-contrats.md; git diff reports/interlingua-contrats.json | head -30; stat -c '%y %n' reports/interlingua-contrats.json reports/rapport-interlingua-contrats.md", "description": "Inspect unexpected modified files … [2 caractères tronqués]`

  ```
reports/interlingua-contrats.json       | 2 +-
 reports/rapport-interlingua-contrats.md | 2 +-
 2 files changed, 2 insertions(+), 2 deletions(-)
diff --git a/reports/interlingua-contrats.json b/reports/interlingua-contrats.json
index 9f0d03fd1..0a774fbb7 100644
--- a/reports/interlingua-contrats.json
+++ b/reports/interlingua-contrats.json
@@ -1 +1 @@
-{"actions":{"capacites":3,"conformes":12,"controles":36,"n":12,"ok":true},"contrat":{"descripteurs":["ModuleSurface","ModuleAction","ModuleInteraction"],"lien_interlingua":["vers_objet_neutre","depuis_objet_neutre"],"module":"tools/interactions/contrats_modules.py","refus":["MODULE_INVALIDE","MODULE_DUPLIQUE","DOMAINE_INVALIDE","CONTRAT_INVALIDE","VERSION_INVALIDE"],"schemas":["drave.contrats.modules","drave.contrats.conformite"]},"controles":148,"incertitudes":["un format plus permissif pourrait rendre un corps identique sans être fidèle au sens","les préconditions/effets ne sont pas exécutés : seule leur déclaration est vérifiée","une trace hors corpus pourrait emprunter une transition non déclarée"],"interaction":{"actes":5,"actes_fermes":true,"details":[{"id":"trace-00","ok":true},{"id":"trace-01","ok":true},{"id":"trace-02","ok"
… [5939 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"write_text|open\\(|interlingua-contrats|rapport-interlingua-contrats\" tools/tests/interactions/test_contrats_modules.py tools/interactions/contrats_modules.py tools/tests/interactions/test_*.py | grep -iE \"contrats|write_text\" | head -30; echo ---; grep -rn \"rapport-inter … [84 caractères tronqués]`

  ```
tools/tests/interactions/test_contrats_modules.py:118:        (rapports / "interlingua-contrats.json").write_text(
tools/tests/interactions/test_contrats_modules.py:120:        (rapports / "rapport-interlingua-contrats.md").write_text(
tools/tests/interactions/test_contrats_modules.py:173:`reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json`.
tools/interactions/contrats_modules.py:528:        pathlib.Path(out).write_text(texte + "\n", encoding="utf-8")
tools/tests/interactions/test_adaptateur_fichiers.py:159:        p.write_text("x", encoding="utf-8")
tools/tests/interactions/test_adaptateur_fichiers.py:164:        p2.write_text("{}\n", encoding="utf-8")
tools/tests/interactions/test_adaptateur_fichiers.py:254:        (d / "x").write_text("x", encoding="utf-8")
tools/tests/interactions/test_adaptateur_fuse.py:204:        non_exec.write_text("x", encoding="utf-8")
tools/tests/interactions/test_adaptateur_fuse.py:346:                (self.point / "objets" / sha0 / "texte.txt").write_text("x")
tools/tests/interactions/test_adaptateur_fuse.py:349:                (self.point / "nouveau.txt").write_text("x")
tools/tests/interactions/test_artefacts_socle.py:300:  
… [2766 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '85,135p' tools/tests/interactions/test_contrats_modules.py", "description": "Read test that rewrites contracts report"}`

  ```
docs = C.CI.corpus_semantique(15, seed=0)["documents"]
        d = docs[0]
        for sm in reg["surfaces"]:
            r = C.vers_objet_neutre(sm, d["surfaces"][sm.id],
                                    annotations=[{"role": "titre", "valeur": d["corps"]["titre"],
                                                  "source": "test", "confiance": 1.0}])
            obj = IL.valider_objet(r["objet"])
            self.assertEqual(obj["type_semantique"], "document")
            self.assertTrue(IL.equivalents(obj, IL.deprojet_rsn(r["corps_rsn"])))
            s2 = C.depuis_objet_neutre(sm, r["corps_rsn"])
            self.assertEqual(sm.decoder(s2)["corps"], d["corps"])

    def test_determinisme_json_strict_et_mesure(self):
        t0 = time.perf_counter()
        a = C.conformite()
        b = C.conformite()
        self.assertEqual(C.json_strict(a), C.json_strict(b))
        m = C.mesurer()
        elapsed = time.perf_counter() - t0
        self.assertLess(elapsed, 12.0)
        texte = C.json_strict(m)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertEqual(json.loads(texte), json.loads(texte))
        for cle in ("modules", "co
… [1332 caractères tronqués]
  ```

- **bash** `{"command": "git checkout -- reports/interlingua-contrats.json reports/rapport-interlingua-contrats.md\ngit status --short\npython3 -m json.tool reports/interlingua-porte.json >/dev/null && echo JSON_OK", "description": "Restore test-rewritten tracked reports and verify scope"}`

  ```
M docs/pilotage/en-cours.md
 M docs/pilotage/interlingua-6-chantiers.md
 M docs/pilotage/roadmap.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
?? reports/interlingua-porte.json
?? reports/interlingua-synthese.json
?? reports/rapport-interlingua-porte.md
?? reports/rapport-interlingua-synthese.md
?? tools/porte-interlingua.sh
JSON_OK
  ```

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "I-8 terminé. Nouveaux fichiers uniquement : tools/porte-interlingua.sh (exécutable), reports/rapport-interlingua-porte.md, reports/interlingua-porte.json (JSON strict validé). Porte : set -euo pipefail ; (1) 6 modules de tests Interlin … [884 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

- **Porte** : `tools/porte-interlingua.sh` (exécutable, `set -euo pipefail`) — 6 modules de tests, contrôles de fond (imports, 6 formats, 12 actions/3 capacités, 1 interaction, équivalents/projection, JSON stricts) et 4 contrôles négatifs de refus (`HASH_INCOHERENT`, `TYPE_INCONNU`, `ACTION_INCONNUE`, `FORMAT_ILLISIBLE`).
- **Mesure** : 46 tests OK, 6 chantiers, **3,03 s** (<30 s), ligne finale `✅ porte interlingua verte`, code 0 ; `json.tool` OK.
- **Statut** : vert, aucun commit ; seuls les 3 nouveaux fichiers sont de moi (`tools/porte-interlingua.sh`, `reports/rapport-interlingua-porte.md`, `reports/interlingua-porte.json`).
- **Limites** : pas la passe complète 112+ portes, pas le montage FUSE, pas de preuve formelle, compteur/état non mis à jour.
- **Point d'attention** : `test_contrats_modules` réécrit `reports/interlingua-contrats.json` et `reports/rapport-interlingua-contrats.md` à chaque run ; restaurés à HEAD après vérification.

