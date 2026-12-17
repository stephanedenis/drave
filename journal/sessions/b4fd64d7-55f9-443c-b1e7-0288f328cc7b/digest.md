# Session DSH — relecture

- identifiant : `b4fd64d7-55f9-443c-b1e7-0288f328cc7b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 18:32:11
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C3d — corpus réel Interlingua** (≤15 min, écris directement). Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/corpus_reel_interlingua.py`, `tools/tests/interactions/test_corpus_reel_interlingua.py`, `reports/rapport-interlingua-corpus-reel.md`, `reports/interlingua-corpus-reel.json`. Ne modifie AUCUN fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Contexte : `data/corpus_fr.txt`, `data/corpus_fr_litterature.txt`, `data/corpus_fr_val.txt`, `data/udhr/articles.jsonl` (français/autres langues ?), `docs/theorie/*.md`, `docs/methode/*.md`, `docs/implantation/*.md` existent (lecture seule, ne pas copier tout : échantillonner). Vérifie tailles/format avec `head`/`wc -l` (attention data 137 Go : ne lis QUE des tranches bornées, ex. 200 lignes max par source avec `head`/open+readline limité).
Objectif : construire un **corpus de contenu réel** (pas le vocabulaire jouet de 6 mots) pour l'interlingua :
- 3 classes équilibrées (ex. `litterature`, `theorie-methode`, `technique-implantation` ou 3 sources réelles), ≥ **90 documents** (30/classe) courts (ex. 20–80 mots), extraits déterministes de sources réelles (français), avec provenance `{source, ligne/offset}` ; aucun secret/PII ; ne pas embarquer de données lourdes, le corpus est généré à la demande depuis les sources locales.
- Rendu parallèle dans les **6 formats** via `formats.rendre` ; split disjoint 3 folds (ou 60/20/20), multi-seed/contrôles : fuite=0, étiquettes permutées chutent, corpus permuté chute, sonde classique train/test (Naive Bayes `sondes.sonde`) ; mesures tailles/mots/vocabulaire (vocabulaire réel > jouet : donne nb tokens uniques) ; comparer au corpus jouet C3c (mêmes contrôles) ; ajouter variantes bruitées légères (espaces/casse) gold conservé.
- API : `corpus_reel(n=90, seed=0)`, `mesurer(seeds=(0,1,2))`, CLI `--mesure` ; JSON strict sans NaN ; tests <12 s (ne pas dépendre de data 137 Go : sources bornées, skip/named si absentes) ; vérifier déterminisme 2 appels, 6 formats×n, split disjoint, contrôles négatifs, provenance.
- Rapport/JSON : sources/échantillonnage, chiffres (docs, mots, vocab unique, surfaces, fuite, chutes), contrôles négatifs, limites (extraits locaux courts, 3 classes, surfaces rendues par `formats.rendre`, pas B13/T15/humain), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_corpus_reel_interlingua -v` + `bash tools/porte-interlingua.sh` (ajoute ton test à la porte seulement si tu crées un script ? NON : ne touche pas la porte ; signale juste le test). Vérifie qu'aucun autre rapport suivi n'est modifié. Compte rendu ≤7 lignes : sources, chiffres, contrôles, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Exploration du dépôt et des modules d'interactions existants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/interactions tools/tests/interactions && ls -la data/corpus_fr.txt data/corpus_fr_litterature.txt data/corpus_fr_val.txt data/udhr/articles.jsonl 2>/dev/null; wc -l data/corpus_fr.txt data/corpus_fr_litterature.txt data/corp … [181 caractères tronqués]`

  ```
tools/interactions:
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

tools/tests/interactions:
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
test_cli_sessions_typ
… [4482 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -30; git branch --show-current; ls reports | grep -i interlingua | head -30; bash -c 'head -c 400 data/udhr/articles.jsonl' 2>/dev/null", "description": "Vérifier git, rapports et format udhr"}`

  ```
s/v7
interlingua-audit.json
interlingua-contrats.json
interlingua-corpus.json
interlingua-modele.json
interlingua-modele-natif.json
interlingua-panini-hub.json
interlingua-parcours.json
interlingua-porte.json
interlingua-synthese.json
interlingua-verification.json
rapport-interlingua-audit.md
rapport-interlingua-contrats.md
rapport-interlingua-corpus.md
rapport-interlingua-modele.md
rapport-interlingua-modele-natif.md
rapport-interlingua-panini-hub.md
rapport-interlingua-parcours.md
rapport-interlingua-porte.md
rapport-interlingua-synthese.md
rapport-interlingua-verification.md
{"fichier": "udhr_007.xml", "iso3": "cri", "nom": "Sãotomense", "script": "Latn", "art": 0, "titre": "Préambule", "texte": "Punda dignidade di tudo nguê di mundu e dirêtu d'inem igual e andeji cu a na pô bêndê fa sá stê di liberdade, di justiça e di paz ni mundu; Punda fata di conheximentu e displêzu di dirêtu di hómé plovocá atu di malvadez cu ca revoltá cunxença di tudu hómé d
  ```

### 🤖 Assistant

⏵ Lecture des modules corpus, formats et sondes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,240p' tools/interactions/corpus_interlingua.py", "description": "Lire corpus_interlingua existant"}`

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
… [9472 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^def \\|^class \" tools/interactions/formats.py tools/interactions/sondes.py tools/interactions/corpus_interactions.py tools/interactions/commun.py | head -100", "description": "Lister API formats, sondes, corpus"}`

  ```
tools/interactions/formats.py:45:def valide_document(corps: Any) -> dict:
tools/interactions/formats.py:72:class FormatBase:
tools/interactions/formats.py:89:def _echappe_console(s: str) -> str:
tools/interactions/formats.py:93:def _deséchappe_console(s: str) -> str:
tools/interactions/formats.py:114:class ConsoleTexte(FormatBase):
tools/interactions/formats.py:156:class _ParseurHtml(HTMLParser):
tools/interactions/formats.py:216:class Html(FormatBase):
tools/interactions/formats.py:260:class JsonRsn(FormatBase):
tools/interactions/formats.py:280:class Markdown(FormatBase):
tools/interactions/formats.py:322:def _echappe_xml(s: str) -> str:
tools/interactions/formats.py:328:class Xml(FormatBase):
tools/interactions/formats.py:372:def _refuse_xml(message: str) -> None:
tools/interactions/formats.py:376:def _verifie_element_simple(el: ET.Element, role: str) -> str:
tools/interactions/formats.py:387:def _lire_document_xml(racine: ET.Element) -> tuple[str, list[str], list[str]]:
tools/interactions/formats.py:437:class Csv(FormatBase):
tools/interactions/formats.py:515:def charger_registre() -> dict:
tools/interactions/formats.py:546:def formats_ids() -> list[str]:
tools/interactions/for
… [2725 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,160p' reports/rapport-interlingua-corpus.md; echo ---; python3 -c \"import json;d=json.load(open('reports/interlingua-corpus.json'));print(list(d.keys()));print({k:(type(v).__name__, (len(v) if hasattr(v,'__len__') else '') … [75 caractères tronqués]`

  ```
# Rapport — C3c : corpus/gold interlingua enrichi

**Ligne** : C3c · **Module** : `tools/interactions/corpus_interlingua.py` · **Mesure** :
`reports/interlingua-corpus.json` · **Tests** : `tools/tests/interactions/test_corpus_interlingua.py`

## Dispositif

Corpus **synthétiques construits par le code**, sans réseau ni dépendance :

1. **Sémantique** — 60 documents neutres à 3 classes lexicales (20 chacune), rendus dans
   les **6 formats** (`formats.rendre` : console-texte, html, json-rsn, markdown, xml, csv),
   variantes **bruitées** de façon contrôlée (casse, espaces doubles, ponctuation, seed),
   labels `{type: document, classe}`, **5 folds disjoints par document** (attribution seedée,
   équilibrée par classe), **3 seeds** (0, 1, 2) → 1080 surfaces.
   Sonde : Naïve Bayes déterministe (`sondes.sonde`) sur features du texte de surface, découpage
   par document (train/test jamais le même doc).
2. **Actions** — 12 actions canoniques (`actions._actions_mesure`) × 3 surfaces
   (`actions._surfaces` : commande-console, requete-http, evenement-ui) = 36 exemples
   `{capacite, action, surface, format, params, neutre}`, **split déterministe par action
   8/2/2** (24/6/6 exemples), g
… [5399 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des formats, sondes et échantillons de sources

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,115p' tools/interactions/formats.py && sed -n '620,660p' tools/interactions/formats.py && sed -n '1,150p' tools/interactions/sondes.py", "description": "Lire structure document et sondes"}`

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
… [9083 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo '== corpus_fr =='; head -5 data/corpus_fr.txt; echo '== lit =='; head -5 data/corpus_fr_litterature.txt; echo '== val =='; head -5 data/corpus_fr_val.txt; echo '== docs docs =='; wc -l docs/theorie/*.md docs/methode/*.md docs/im … [173 caractères tronqués]`

  ```
== corpus_fr ==
L'architecture du cerveau — et ce qui manque à Drave pour la porter
9 octobre 2026. docs/biologie-pour-drave.md traitait de la brique (le
neurone, la synapse, l'énergie). Ce document traite de l'édifice : les régions,
les fibres, les noyaux, les organes — et fait l'inventaire de ce que Drave possède
déjà, de ce qui lui manque comme moteur, et de ce qu'il ne faut pas copier.
== lit ==
Au lecteur

  Cette version électronique reproduit dans son intégralité
  la version originale.

== val ==
e Drave — listes d'événements, streaming depuis le disque, répartition entre nœuds — vaut pour CHAQUE famille de tâches disponible sur la machine : langage, génération et latence, contexte long, code, raisonnement, MoE/routage d'experts, multilingue et sémantique, prérempl … [1197 caractères tronqués]
Tour 27 — <goalround> Objective: "Pendant 24 h (et jusqu'à l'arrivée du nouveau matériel), mesurer et documenter ce que l'architecture de Drave — listes d'événements, streaming depuis le disque, répartition entre nœuds — vaut pour CHAQUE famille de tâches disponible sur la machine : langage, génération et latence, contexte long, code, raisonnement, MoE/routage d'experts, multilingue e
… [2312 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Étude du corpus jouet et des sources réelles disponibles

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,130p' tools/interactions/corpus_interactions.py && sed -n '240,430p' tools/interactions/corpus_interlingua.py", "description": "Lire corpus jouet et fin module C3c"}`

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
… [13309 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo '== corpus_fr themes =='; grep -n -m15 '^#\\|^L.architecture\\|^[A-Z].*$' data/corpus_fr.txt | head -20; echo '== lit 20-60 =='; sed -n '15,60p' data/corpus_fr_litterature.txt; echo '== theory files =='; ls docs/theorie/*.md | w … [253 caractères tronqués]`

  ```
== corpus_fr themes ==
1:L'architecture du cerveau — et ce qui manque à Drave pour la porter
6:Le contraste avec un transformeur est brutal : ce n'est pas un empilement de
22:En une phrase : Drave possède les briques d'une architecture cérébrale
25:Chacun est justifié par une mesure du dépôt, pas par l'analogie.
27:Le cortex n'est pas un transformeur, et l'inverse est vrai aussi. On ne sait
30:Pas de rétropropagation dans le cerveau. Nos modèles en vivent. Copier
32:Pas d'horloge globale, pas de tokens. Nos passes sont synchrones et
34:Le corps n'est pas un accessoire. Un cerveau sans périphérie n'a ni fonction ni
36:Et une réserve de méthode : les chiffres du § 1 sont des ordres de grandeur
39:Sur les huit manques, deux seulement correspondent à un défaut que nos propres
47:Les six autres (graphe, délais, périphérie, latéralité, budgets) sont des chantiers
52:Architecture Kimi-K3 — spécification tirée de la référence
53:Écrite le 03/10 (bloc 28) pour préparer l'exécution locale du premier modèle de
57:Ce que contiennent les tenseurs (relevé sur le shard 2)
58:La cadence hybride, vérifiée SUR LE FICHIER
== lit 20-60 ==
  AVENTURES D'ALICE

  AU

  PAYS DES MERVEILLES.




  AVENTUR
… [4675 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure rapide des candidats extractibles par source

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, pathlib\nR=pathlib.Path('.')\nMOT=re.compile(r\"[A-Za-zÀ-ÖØ-öø-ÿ0-9'’\\-]+\")\ndef clean(l):\n    l=l.strip()\n    if not l or l.startswith(('#','```','|','>','---','===')): return ''\n    l=re.sub(r'!\\[ … [1640 caractères tronqués]`

  ```
data/corpus_fr_litterature.txt paras 27 words 1750 >=20 16 max 245
data/corpus_fr.txt paras 3 words 2298 >=20 3 max 1332
docs/theorie/*.md files 12 paras>=20 118 words 7662
docs/methode/*.md files 12 paras>=20 93 words 5380
docs/implantation/*.md files 12 paras>=20 115 words 6469
  ```

### 🤖 Assistant

⏵ Repérage de la zone utile du corpus littéraire

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nl -ba data/corpus_fr_litterature.txt | sed -n '100,175p'", "description": "Voir lignes 100-175 du corpus littéraire"}`

  ```
100	  Pour se confier à l'erreur.
   101	
   102	  Le conteur (espoir chimérique!)
   103	  Cherche, se sentant épuisé,
   104	  A briser le pouvoir magique
   105	  Du charme qu'il a composé,
   106	  Et "Tantôt" voudrait de ce rêve
   107	  Finir le récit commencé:
   108	  "Non, non, c'est tantôt! pas de trêve!"
   109	  Est le jugement prononcé.
   110	
   111	  Ainsi du pays des merveilles
   112	  Se racontèrent lentement
   113	  Les aventures sans pareilles,
   114	  Incident après incident.
   115	  Alors vers le prochain rivage
   116	  Où nous devions tous débarquer
   117	  Rama le joyeux équipage;
   118	  La nuit commençait à tomber.
   119	
   120	  Douce Alice, acceptez l'offrande
   121	  De ces gais récits enfantins,
   122	  Et tressez-en une guirlande,
   123	  Comme on voit faire aux pèlerins
   124	  De ces fleurs qu'ils ont recueillies,
   125	  Et que plus tard, dans l'avenir,
   126	  Bien qu'elles soient, hélas! flétries,
   127	  Ils chérissent en souvenir.
   128	
   129	
   130	
   131	
   132	  TABLE.
   133	
   134	
   135	  CHAPITRE.                                 PAGE.
   136	
   137	     I. AU FOND DU TERRIER.                     1
   138	
   139	
… [1167 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/porte-interlingua.sh && sed -n '1,160p' tools/porte-interlingua.sh && ls reports/*.json | wc -l && git status --short | head -20", "description": "Inspecter la porte et état git"}`

  ```
173 tools/porte-interlingua.sh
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
  tools.tests.interactions.test_modele_interlingua tools.tests.interactions.test_parcours_interlingua tools.tests.interactions.test_inter
… [5334 caractères tronqués]
  ```

