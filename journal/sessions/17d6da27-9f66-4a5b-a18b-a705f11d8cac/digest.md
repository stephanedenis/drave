# Session DSH — relecture

- identifiant : `17d6da27-9f66-4a5b-a18b-a705f11d8cac`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-16 16:35:09
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission STRICTEMENT LECTURE SEULE (ne crée/modifie AUCUN fichier, ne commit pas) : auditer la fiche `reports/rapport-vague2-programme-i.md` contre les faits du dépôt : vérifier chaque chiffre clé (6 formats, 9 modules, 3 capacités, 34 commandes, 19 fichiers schémas/36 clés via `python3 -m tools.interfaces.catalogue --json`, diagnostic 16/16, audit 13/13, 494 tests interaction (relire /tmp/broad_final5.log ou lancer la découverte des tests ? ne relance pas 110 s si inutile ; vérifier le log), 21 bugs listés vs sections A* des rapports I01/I02/I06/I08/I10/I12, 13 portes I, portes produit/jeux/bloc-maths), liens relatifs de la fiche (les fichiers cibles existent), compteurs en-cours (1099/1583/155/112) et cohérence des dates. Ne modifie rien ; signale uniquement les écarts précis (fichier/ligne/attendu/obtenu) ou confirme « conforme » avec ≤8 lignes. Ne commit pas.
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

⏵ Lecture de la fiche et des données de référence

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && wc -l reports/rapport-vague2-programme-i.md", "description": "Check branch and target file size"}`

  ```
s/v7
104 reports/rapport-vague2-programme-i.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-vague2-programme-i.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-vague2-programme-i.md</path>
<type>file</type>
<content>
1: # Vague 2 — Programme I : synthèse autonome A13–A279
2: 
3: > **Ligne de roadmap** : Programme I / Interfaces (I01–I12, A13–A279) · **Date** : 2026-12-16 ·
4: > **Verdict** : ✅ **vague 2 autonome mesurée, corrigée et vérifiée** — 6 formats, 9 modules,
5: > 3 capacités, 34 commandes, 19 fichiers de schémas (36 clés), 13 portes I vertes, audit
6: > sécurité 13/13, diagnostic 16/16, aucune erreur 500 sur les charges HTTP/TLS, tests
7: > d'interaction complets verts ; **21 bugs réels** trouvés par propriétés/fuzz et corrigés.
8: >
9: > **Dispositif** : CPU seul, bibliothèque standard (sauf `numpy` déjà requis par les ports
10: > natifs), hors ligne ; branche `s/v7` ; routeur unique
11: > [`commandes.py`](../tools/interfaces/commandes.py), console/API/UI
12: > [`tools/interfaces/`](../tools/interfaces/), noyaux
13: > [`tools/interactions/`](../tools/interactions/), cas d'usage
14: > [`tools/cas_usage/`](../tools/cas_usage/), tests
15: > [`tools/tests/interactions/`](../tools/tests/interactions/), schémas
16: > [`tools/schemas/`](../tools/schemas/), guide
17: 
… [9732 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du catalogue, diagnostic et audit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== CATALOGUE ===\" && python3 -m tools.interfaces.catalogue --json > /tmp/_audit_cat.json 2>/tmp/_audit_cat.err; echo \"exit=$?\"; python3 - <<'EOF'\nimport json\nd=json.load(open('/tmp/_audit_cat.json'))\nprint(type(d), list … [363 caractères tronqués]`

  ```
=== CATALOGUE ===
exit=0
<class 'dict'> ['schema', 'version', 'formats', 'modules', 'capacites', 'commandes', 'schemas', 'resume', 'versions']
{"schema": "drave.catalogue", "version": 1, "formats": [{"id": "console-texte", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}, {"id": "html", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}, {"id": "json-rsn", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}, {"id": "markdown", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}, {"id": "xml", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}, {"id": "csv", "capacites": {"lire": true, "rendre": true, "detecte": true, "miroir": true}}], "modules": [{"id": "format.console-texte", "domaine": {"id": "presentation.console-texte", "formats": ["console-texte"], "actions": []}, "regime": "noyau", "ports": {"entree": ["surface"], "sortie": ["rsn"]}, "schemas": ["drave.format"]}, {"id": "format.html", "domaine": {"id": "presentation.html", "formats": ["html"], "actions": []}, "regime": "noyau", "ports": {"entree": ["surface"], "sortie": ["rsn"]}, "schemas": [
… [3783 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== broad log tail ===\" && ls -la /tmp/broad_final5.log 2>&1 && tail -30 /tmp/broad_final5.log 2>&1; echo \"=== grep tests count ===\"; grep -E \"passed|failed|collected|494\" /tmp/broad_final5.log 2>&1 | tail -20", "descript … [47 caractères tronqués]`

  ```
=== broad log tail ===
-rw-r--r--. 1 stephane stephane 5432 16 déc 16:28 /tmp/broad_final5.log
Ran 494 tests in 106.846s

OK
  mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.011 · moy 0.011 · p50 0.011 · p95 0.012 · max 0.024 ms (n=50)
  format.lire        : min 0.145 · moy 0.151 · p50 0.148 · p95 0.167 · max 0.188 ms (n=50)
  action.interpreter : min 0.169 · moy 0.175 · p50 0.173 · p95 0.191 · max 0.194 ms (n=50)
  maths.calculer     : min 0.103 · moy 0.106 · p50 0.105 · p95 0.116 · max 0.121 ms (n=50)
  socle.enregistrer  : min 0.312 · moy 0.341 · p50 0.34 · p95 0.356 · max 0.378 ms (n=50)
  promotion.detecter : min 4.675 · moy 4.741 · p50 4.712 · p95 4.942 · max 5.275 ms (n=50)
  session.creer      : min 0.018 · moy 0.021 · p50 0.021 · p95 0.024 · max 0.027 ms (n=50)
  http get_sante     : min 0.911 · moy 1.076 · p50 0.986 · p95 1.344 · max 1.409 ms (n=30) · débit 929.707 req/s
  http post_commande : min 1.052 · moy 1.119 · p50 1.109 · p95 1.169 · max 1.404 ms (n=20) · débit 893.508 req/s
  contrôle négatif   : 50 appels, statuts ['refus'], HTTP [400], refus ['COMMANDE_INCONNUE'], sans exception True ·
… [1668 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== schemas dir ===\" && ls tools/schemas/ && echo \"count=$(ls tools/schemas/ | wc -l)\"; echo \"=== gates I ===\"; ls tools/porte-*.sh | sed 's#tools/##'; echo \"=== reports links ===\"; for f in rapport-i01-formats.md rappo … [880 caractères tronqués]`

  ```
=== schemas dir ===
drave-action-v1.json
drave-annotation-v1.json
drave-annotation-v2.json
drave-capacites-v1.json
drave-diagnostic-v1.json
drave-dictionnaire-v1.json
drave-execution-v1.json
drave-formats-v1.json
drave-format-v1.json
drave-info-v1.json
drave-interaction-v1.json
drave-modules-v1.json
drave-module-v1.json
drave-objet-v1.json
drave-promotion-v1.json
drave-reponse-v1.json
drave-requete-v1.json
drave-session-v1.json
drave-socle-v1.json
count=19
=== gates I ===
porte-a2.6-experts.sh
porte-action.sh
porte-adaptateur-sortie.sh
porte-audit-drapeaux.sh
porte-b1110-hybride.sh
porte-balayage.sh
porte-banc-performance.sh
porte-bloc-code.sh
porte-bloc-linguistique.sh
porte-bloc-maths.sh
porte-bloc-tableaux.sh
porte-budget.sh
porte-bus.sh
porte-bus-socket.sh
porte-c4-retard.sh
porte-cerveau.sh
porte-chrono-couches.sh
porte-cic.sh
porte-coalescence.sh
porte-codec-listes.sh
porte-consolidation.sh
porte-corpus-interactions.sh
porte-coupe.sh
porte-cycle-c2.sh
porte-deepseek.sh
porte-delais.sh
porte-diff-couche.sh
porte-document.sh
porte-drvm-listes.sh
porte-echange-experts.sh
porte-episodique.sh
porte-etat.sh
porte-executeur.sh
porte-flux.sh
porte-format.sh
porte-fusion.sh
porte-gain
… [2288 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== en-cours grep ===\"; grep -nE \"1099|1583|155|112|2026-12-16|2026-\" docs/pilotage/en-cours.md | head -40; echo \"=== journal session ===\"; ls -d journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/ 2>&1; echo \"=== dat … [234 caractères tronqués]`

  ```
=== en-cours grep ===
3:**Mis à jour : 2026-12-16, 16 h 35 HNE (**programme I** 8 mesurées + I09/I12 partiels + A3/A4 ; **N1 neural q28** 100 % aléatoire / 99,28 % lexical ; **naturel** F1 0,295/0,395, critère non atteint ; N1 réel 28/64 ; N6.6f 11 cas ; critère v3 2/3 ; N4.9 35/40 ; N2 2,6835 ; **1 099 f. / 1 583 JSON**)**
108:| portes | **112** (dont les portes I01–I12 + robustesse I07 + parité I10b 16/12) | `tools/porte-*.sh` |
110:| fichiers / JSON de résultats | **1099** / **1583** | `reports/*.md` / `reports/*.json` |
111:| documents de `docs/` | **155** (hors archive et README) | `docs/**/*.md` |
=== journal session ===
journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/
=== dates in reports ===
==> reports/rapport-i01-formats.md <==
# I01 — BlocFormat : 6 formats, miroir 144/144, invariance 24/24, sonde de format au hasard

> **Ligne de roadmap** : I0.1 · **Date** : 2026-12-16 · **Verdict** : ✅ **le format est une
> surface, pas un corps** — **144/144** miroirs exacts (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`),
> **24/24** invariants (même corps → même empreinte), **0** fuite de format dans le corps,

==> reports/rapport-i12-adaptateurs.md <==
# I12 
… [728 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du catalogue, audit et croisement des bugs A*

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open('/tmp/_audit_cat.json'))\nprint(\"resume:\", json.dumps(d.get('resume'), ensure_ascii=False))\nprint(\"formats:\", len(d['formats']), \"modules:\", len(d['modules']), \"capacites:\", l … [719 caractères tronqués]`

  ```
resume: {"n_formats": 6, "n_modules": 9, "n_capacites": 3, "n_commandes": 34, "n_schemas": 36}
formats: 6 modules: 9 capacites: 3 commandes: 34
schemas keys: 36 ['drave.action', 'drave.action@1', 'drave.annotation', 'drave.annotation@1', 'drave.annotation@2', 'drave.capacites', 'drave.capacites@1', 'drave.commande', 'drave.commande@1', 'drave.diagnostic']
=== charger_schemas ===
err module 'tools.schemas' has no attribute 'charger_schemas'
=== AUDIT PORTE ===
  audit sécurité : 13/13
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
AttributeError: module 'tools.schemas' has no attribute 'charger_schemas'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
ModuleNotFoundError: No module named 'tools.interfaces.schemas'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== A-number mentions in reports ===\"; grep -nE \"^#|A[0-9]{2,3}\" reports/rapport-i01-formats.md | head -80", "description": "Inspect report I01 headings and A refs"}`

  ```
=== A-number mentions in reports ===
1:# I01 — BlocFormat : 6 formats, miroir 144/144, invariance 24/24, sonde de format au hasard
20:## La question
27:## Ce qui est mesuré
46:## Les contrôles négatifs
57:## Ce qui pourrait le rendre faux
71:## Limites nommées
80:## Reproduire
87:## Fichiers
96:**A282/A283 — fuzz `rendre` sur corps malformés (16/12)** : `test_fuzz_formats_rendre.py`
100:**A283** valide l'encodage UTF-8 des textes du document (`CORPS_INVALIDE`) et refuse les
102:XML, sécurité XML, propriétés A20a/A254).
104:**A209/A215 — sécurité XML et DOCTYPE (16/12)** : `test_format_xml_securite.py` (8 tests,
109:ok ; **A215** : `Xml.score_detection` reconnaît `<!DOCTYPE document` (insensible à la casse) et
113:**A91 — détection CSV vs console (16/12)** : `ConsoleTexte.score_detection` n'accepte que si la
118:**A62 — format CSV (16/12)** : 6ᵉ format `csv` (RFC 4180 strict, `type,valeur`, `TITRE/PARAGRAPHE/ITEM`, `csv.reader` strict, `StringIO(newline="")`) + module `format.csv` (9 modules) ; I01 **144/144** miroirs, sonde format **0,1667**.
120:**A17 — format XML (16/12)** : 5ᵉ format pilote `xml` (schéma fermé `document`/`titre`/`paragraphes`/`liste`, échappement strict `& < >` 
… [591 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in rapport-i02-actions.md rapport-i06-socle.md rapport-i08-promotion.md rapport-i10-interfaces.md rapport-i12-adaptateurs.md; do echo \"===== $f =====\"; grep -nE \"^#{1,3} |A[0-9]{2,3}\" reports/$f | head -100; done", "descrip … [47 caractères tronqués]`

  ```
===== rapport-i02-actions.md =====
1:# I02 — RSN-action : 12 actions, 3 surfaces, parité 12/12, refus 8/8
19:## La question
26:## Ce qui est mesuré
47:## Les contrôles négatifs
60:## Ce qui pourrait le rendre faux
74:**A20b — propriétés actions (16/12)** : `test_proprietes_core.py` (seed 20261216, 11 tests,
79:## Limites nommées
87:## Reproduire
94:## Fichiers
===== rapport-i06-socle.md =====
1:# I06 — Socle neutre : fidélité 10/10, déterminisme 10/10, traçabilité 10/10, refus 7/7
20:## Ce qui est mesuré
50:**A20b — propriétés socle (16/12)** : `test_proprietes_core.py` vérifie 25 textes (Unicode,
55:**A294/A298 — fuzz `lire`/`diff`/`decoder`/`versionner`/`candidats` (16/12)** :
57:**2 bugs réels** corrigés en A298 : dictionnaire avec `patchs=['\ud800']` et objet avec
63:**A180 — fuzz des fichiers JSONL (16/12)** : `test_fuzz_socle_fichier.py` (8 tests, 0,06 s) :
72:## A14 — persistance JSONL durcie (16/12)
89:## Les contrôles négatifs
100:## Ce qui pourrait le rendre faux
115:## Limites nommées
123:## Reproduire
130:## Fichiers
===== rapport-i08-promotion.md =====
1:# I08 — Promotion par le fait : `dragon` résorbe 3 patchs, 6/6 ré-encodages fidèles, extension conservatrice, 8/8 re
… [8645 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"reports md: $(ls reports/*.md | wc -l)\"; echo \"reports json: $(ls reports/*.json | wc -l)\"; echo \"docs md (hors archive/README): $(find docs -name '*.md' ! -path '*/archive/*' ! -name 'README.md' | wc -l)\"; echo \"=== per … [117 caractères tronqués]`

  ```
reports md: 1099
reports json: 1583
docs md (hors archive/README): 491
=== perf I10c ===
# I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local

> **Ligne de roadmap** : I0.5 · **Date** : 2026-12-16 · **Verdict** : ✅ **banc reproductible et
> rapide** — 7 commandes du routeur mesurées **en processus** (50 appels chacune, échauffement 5) :
> p50 de **0,005 ms** (`sante`) à **0,490 ms** (`promotion.detecter`) ; **HTTP local** sur serveur
> éphémère `127.0.0.1:0` : `GET /api/v1/sante` p50 **1,147 ms** (854,360 req/s), `POST
> /api/v1/commande` p50 **1,392 ms** (707,306 req/s) ; **contrôle négatif** : commande inconnue
> refusée **50/50** (`COMMANDE_INCONNUE`, HTTP 400, sans exception) en p50 **0,003 ms** ; serveur
> arrêté **proprement** (thread arrêté, socket fermé).
>
> **Dispositif** : CPU seul, bibliothèque standard uniquement (`time.perf_counter`,
> `http.client.HTTPConnection`, `http.server`), sans numpy, aucun modèle, hors réseau (boucle
> locale) ; routeur [`commandes.py`](../tools/interfaces/commandes.py), serveur
> [`serveur.py`](../tools/interfaces/serveur.py), mesure
> [`mesure_perf.py`](../tools/interfaces/m
… [4556 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Croisement des numéros A* et des sections des rapports

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for a in A30 A62 A91 A89 A123 A132 A146 A150 A172 A177 A181 A190 A215 A222 A228 A224 A247 A250 A251 A270 A271 A276 A277 A278 A279 A280 A282 A283 A285 A286 A291 A294 A297 A298; do echo \"--- $a ---\"; grep -rln -E \"$a([^0-9]|$)\" rep … [165 caractères tronqués]`

  ```
--- A30 ---
reports/rapport-i10-interfaces.md
--- A62 ---
reports/rapport-i01-formats.md
reports/rapport-i05-modules.md
--- A91 ---
reports/rapport-i01-formats.md
--- A89 ---
reports/rapport-i03-interaction.md
--- A123 ---
reports/rapport-i08-promotion.md
--- A132 ---
reports/rapport-i10-interfaces.md
--- A146 ---
reports/rapport-i08-promotion.md
reports/rapport-i10d-concurrence.md
reports/rapport-i10-interfaces.md
--- A150 ---
reports/rapport-i10-interfaces.md
--- A172 ---
reports/rapport-i10-interfaces.md
--- A177 ---
reports/rapport-i08-promotion.md
reports/rapport-i10-interfaces.md
--- A181 ---
reports/rapport-i12-adaptateurs.md
--- A190 ---
reports/rapport-i08-promotion.md
reports/rapport-i10d-concurrence.md
--- A215 ---
reports/rapport-i01-formats.md
--- A222 ---
reports/rapport-i10-interfaces.md
--- A228 ---
reports/rapport-i10-interfaces.md
--- A224 ---
reports/rapport-i08-promotion.md
reports/rapport-i10-interfaces.md
--- A247 ---
reports/rapport-i08-promotion.md
--- A250 ---
reports/rapport-i08-promotion.md
--- A251 ---
reports/rapport-i10-interfaces.md
--- A270 ---
reports/rapport-i10-interfaces.md
--- A271 ---
reports/rapport-i10-interfaces.md
--- A276 ---
reports/rappo
… [672 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== count portes ===\"; ls tools/porte-*.sh | wc -l; echo \"=== docs md variants ===\"; find docs -name '*.md' | wc -l; find docs -name '*.md' ! -path '*/archive/*' | wc -l; find docs -name '*.md' ! -path '*/archive/*' ! -name … [340 caractères tronqués]`

  ```
=== count portes ===
112
=== docs md variants ===
538
496
491
439
=== en-cours 100-115 ===
**N6.7 (29/11).** Table 14 → 7 : anglais **0,403**, OCR 7 textes **0,511** (p 0,0005), **gelée** ([fiche](../../reports/rapport-pont-dhatu-v14.md)).

## Les chiffres de l'état

> Vérifié par `tools/revue_documentation.py`.

| invariant | valeur | contrôle |
|---|---|---|
| portes | **112** (dont les portes I01–I12 + robustesse I07 + parité I10b 16/12) | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1099** / **1583** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **155** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| sessions / mandats | **voir l'outil** | `python3 tools/audit_sessions.py` |
| dernière passe | **16/12 02 h 27** : passe complète **99/99**, 2 rouges **tolérées** (`indice` 851 s, `melange` 104 s), `porte-tableaux` (page datée du 15/12) **corrigée au 16/12** et rejouée verte ; `porte-trois-niveaux` verte dans la passe | `work/portes/nuit-1612/registre.txt` (local) — lire `awk '$1 ~ /
… [126 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in rapport-i01-formats.md rapport-i02-actions.md rapport-i06-socle.md rapport-i08-promotion.md rapport-i10-interfaces.md rapport-i12-adaptateurs.md; do echo \"===== $f A mentions =====\"; grep -oE \"A[0-9]{2,3}[a-z]?\" reports/ … [95 caractères tronqués]`

  ```
===== rapport-i01-formats.md A mentions =====
A17 A209 A20a A215 A23 A254 A282 A283 A62 A91 
===== rapport-i02-actions.md A mentions =====
A20b 
===== rapport-i06-socle.md A mentions =====
A14 A180 A20b A294 A298 
===== rapport-i08-promotion.md A mentions =====
A123 A146 A177 A183 A190 A224 A247 A250 A40 A94 
===== rapport-i10-interfaces.md A mentions =====
A110 A113 A116 A118 A121r A122 A124 A127 A132 A141 A146 A148 A149 A15 A150 A16 A168 A171 A172 A173 A175 A177 A187 A19 A199 A201 A204 A206 A207 A20b A221 A222 A223 A224 A225 A226 A227r A228 A23 A24 A241 A242 A248 A249 A251 A252 A254 A259 A26 A263 A269 A270 A271 A272 A273 A275 A276 A277 A278 A279 A280 A285 A286 A29 A294 A295 A297 A298 A30 A31 A32 A35 A36 A39 A42 A44 A46 A48 A56 A61 A65 A74 A78 A92 
===== rapport-i12-adaptateurs.md A mentions =====
A109 A181 A291 A297 A85
  ```

### 🤖 Assistant

⏵ Lecture ciblée des rapports I01/I06/I08/I10/I12

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== I01 90-132 ===\"; sed -n '90,132p' reports/rapport-i01-formats.md; echo \"=== I02 70-80 ===\"; sed -n '70,80p' reports/rapport-i02-actions.md; echo \"=== I06 48-75 ===\"; sed -n '48,75p' reports/rapport-i06-socle.md", "des … [46 caractères tronqués]`

  ```
=== I01 90-132 ===
- [`tools/interactions/formats.py`](../tools/interactions/formats.py) — `BlocFormat`, registre, 4 formats, mesure.
- [`tools/interactions/formats.json`](../tools/interactions/formats.json) — registre fermé.
- [`tools/interactions/sondes.py`](../tools/interactions/sondes.py) — sondes Naïve Bayes.
- [`tools/tests/interactions/test_formats.py`](../tools/tests/interactions/test_formats.py) — 6 tests.
- [`tools/porte-format.sh`](../tools/porte-format.sh) — porte I01.

**A282/A283 — fuzz `rendre` sur corps malformés (16/12)** : `test_fuzz_formats_rendre.py`
(4 tests, 0,031 s : 150 corps × 6 formats = 900 appels + 72 négatifs + 6 positifs) a révélé
**86 anomalies** : surrogates isolés dans les corps (84 cas) → `UnicodeEncodeError` dans
l'empreinte, `\x00` dans un titre XML (2 cas) → surface `ok:true` relue en `FORMAT_ILLISIBLE` ;
**A283** valide l'encodage UTF-8 des textes du document (`CORPS_INVALIDE`) et refuse les
caractères de contrôle interdits XML à l'écriture ; 39 tests formats verts (rendre/lire,
XML, sécurité XML, propriétés A20a/A254).

**A209/A215 — sécurité XML et DOCTYPE (16/12)** : `test_format_xml_securite.py` (8 tests,
0,008 s, 37 appels chronométrés, ma
… [4786 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== I08 38-110 ===\"; sed -n '38,110p' reports/rapport-i08-promotion.md; echo \"=== I12 18-55 ===\"; sed -n '18,55p' reports/rapport-i12-adaptateurs.md", "description": "Read A sections of I08 and I12"}`

  ```
=== I08 38-110 ===
restent valides, donc les objets de `D_i` se décodent encore avec `D_i`, et le ré-encodage sur
`D_{i+1}` est vérifié avant toute promotion.

## A123 — dictionnaire actif persisté côté routeur (16/12)

`commandes.py` persiste le dictionnaire promu dans un **sidecar** `socle.jsonl.dico.json`
(écriture atomique `tmp`+`fsync`+`replace`, mode `0600`) quand `--socle` / `DRAVE_SOCLE` est
utilisé ; `_socle()` le recharge ensuite à chaque commande. Conséquences vérifiées par
`test_api_socle_promotion.py` (3 tests, 2,3 s) : après `promotion.promouvoir dragon`,
`socle.version` rend la version D1 ; re-promouvoir `dragon` → **`DEJA_PRESENT`** ; décoder un
objet D0 avec D1 → **`VERSION_DICTIONNAIRE`** ; redémarrage serveur → D1 conservé ; JSONL
toujours en `0600`. **A177** : le JSONL est réécrit atomiquement (tmp+fsync+replace, `0600`) avec
tous les objets ré-encodés sous D1 (leurs ids changent si des patchs sont résorbés ; un ancien
id D0 rend `OBJET_INCONNU`) ; deux promotions successives sur le même `--socle` fonctionnent
(`test_concurrence_promotion.py` : 4 promotions concurrentes via le routeur, 4/4 ok, sidecar
valide, JSONL décodable sous D1, re-promotion `DEJA_PRESENT`)
… [6763 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== I10 110-200 ===\"; sed -n '110,200p' reports/rapport-i10-interfaces.md; echo \"=== I10 240-265 ===\"; sed -n '240,265p' reports/rapport-i10-interfaces.md", "description": "Read bug sections of I10"}`

  ```
=== I10 110-200 ===
  détection HTML sur un JSON contenant `<html>`, corrigé dans `formats.py` (détection par préfixe).

- **A149/A150/A168 (16/12)** : `test_fuzz_commandes.py` (2 tests, 0,03 s, **250 requêtes**
  aléatoires) : le routeur ne lève jamais, enveloppes valides, 9 refus négatifs nommés ;
  il a révélé 3 bords **corrigés en A150** : entiers >4300 chiffres dans `schema`/`version`
  (`_court` tronqué), format d'action non textuel (`FORMAT_ACTION_INCONNU` au lieu de
  `TypeError`), `ttl_s=10**5000` (`CONFIG_INVALIDE` au lieu de `OverflowError`) ;
  `test_api_executeur.py` (8 tests, 0,66 s) : les 3 capacités via l'API (morpion ok/refus,
  maths ok/refus, traduction `PERMISSION_REFUSEE`/`CONFIRMATION_REQUISE`/`EFFET_NON_VERIFIABLE`),
  cycle session exécuteur (exécution, annulation, audit, rejeu `rejoue:true`), budget 0,
  jetons 401/403, aucune 500 ; note : exécution directe HTTP sans session → idempotence éphémère
  (`rejoue:false`), annulation via session uniquement.
- **A294/A295/A297/A298 (16/12)** : `test_fuzz_socle_diff_lire.py` (3 tests, 0,031 s : 150
  appels + 10 négatifs + positif) a révélé 2 surrogates non encodés dans dictionnaire/objet
  corrigés en A298 (I06) ;
… [8908 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== I03 A89 ===\"; grep -n -B3 -A12 \"A89\" reports/rapport-i03-interaction.md; echo \"=== charger_schemas def ===\"; grep -rn \"def charger_schemas\" tools/ | head; echo \"=== interactions tests count ===\"; ls tools/tests/in … [94 caractères tronqués]`

  ```
=== I03 A89 ===
65-`test_interaction.py`), parents/statuts/empreintes, statuts terminaux, invariance d'empreinte
66-finale malgré des refus intercalés ; 0,062 s, aucun bug produit.
67-
68:**A89 — machine d'interaction aléatoire (16/12)** : `test_machine_interaction.py` (seed
69-20261216, 60 séquences de 15–25 événements, **1 160 transitions** dont 367 créations d'état et
70-837 refus, budgets 3/7/20/50) vérifie enveloppes/refus nommés, graphe (parent, statut, empreinte,
71-id unique, budget), états terminaux, déterminisme de rejeu et contrôle négatif
72-(`EVENEMENT_INVALIDE`). Il a révélé un **bug réel** : à budget atteint, l'état `epuise` créé
73-avait `budget.noeuds = max_noeuds + 1` (ex. `max_noeuds=3` → `noeuds=4`, 327 occurrences) ;
74-**corrigé** dans `interaction.py` par `budget.noeuds = min(seq - 1, max_noeuds)` ; 4 tests
75:A89 + `test_interaction` + `test_proprietes_core` verts après correctif.
76-
77-## Limites nommées
78-
79-- Pas de session multi-utilisateur ni de persistance (I12 plus tard).
80-- Un seul type d'action par événement ; pas de plan multi-actions.
81-- Le budget compte les nœuds, pas les octets ni le temps.
82-
83-## Reproduire
84-
85-```bash
86-bash tool
… [288 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chiffres détaillés et des compteurs

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== docs tree counts ===\"; find docs -name '*.md' | sed 's#^docs/##' | awk -F/ '{print $1}' | sort | uniq -c; echo \"=== excluding archive README ===\"; find docs -name '*.md' ! -path 'docs/archive/*' ! -name 'README.md' | se … [420 caractères tronqués]`

  ```
=== docs tree counts ===
     42 archive
     26 implantation
     15 methode
     67 pilotage
      5 produit
      1 README.md
      1 schemas
    381 theorie
=== excluding archive README ===
     26 implantation
     15 methode
     66 pilotage
      4 produit
    380 theorie
=== possible 155 definitions ===
docs: 1 max1, 538 all
docs/pilotage: 15 max1, 67 all
docs/theorie: 22 max1, 381 all
docs/methode: 15 max1, 15 all
docs/produit: 5 max1, 5 all
docs/schemas: 1 max1, 1 all
tools/verifier_faq.py:136:    assert round(apres["cout"]["latence_s"], 1) == 155.6, apres["cout"]["latence_s"]
tools/verifier_faq.py:148:        "tagger": {"appels": 609, "tokens": 22299, "latence_s": 155.6,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== A30 in I10 ===\"; grep -n -B4 -A12 \"A30\" reports/rapport-i10-interfaces.md; echo \"=== A132 in I10 ===\"; sed -n '255,272p' reports/rapport-i10-interfaces.md; echo \"=== A222/A228 section ===\"; sed -n '210,220p' reports … [167 caractères tronqués]`

  ```
=== A30 in I10 ===
322-- **A36 (16/12)** : la console CLI lit `DRAVE_SESSIONS` et `DRAVE_SOCLE` : les sessions et le
323-  socle persistent entre processus (`test_cli_persistance.py` : 2 tests, 0,82 s ; création dans
324-  un processus, lecture/audit dans un second ; fichier sessions `0600` ; contrôle négatif
325-  `SESSION_INCONNUE` sans la variable).
326:- **A29/A30 (16/12)** : `rapport-i10d-concurrence.md` / `i10d-concurrence.json` — 8 threads ×
327-  20 = **160/160** POST `maths.calculer` (p50 ~8 ms, p95 ~14 ms, 136–141 req/s), 8 × 5 =
328-  **40/40 sessions** (40 ids uniques, persistance + reprise 40/40), contrôle négatif **40/40**
329-  refus HTTP 400 `COMMANDE_INCONNUE` (0 succès), 2 serveurs arrêtés proprement ; pic max ~1 s
330-  attribué à `request_queue_size=5` de `ThreadingHTTPServer` avec connexions neuves.
331-  `test_fuzz_adversarial.py` (seed 20261216) : 300 surfaces adversariales, 100 actions,
332-  20 séquences (138 événements), 10 textes socle → a trouvé un **bug réel** :
333-  `json.loads()` lève un `ValueError` nu sur un entier de >4 300 chiffres (Python ≥3.11), non
334-  rattrapé par `JSONDecodeError` dans `formats.JsonRsn.lire` et `actions._json_objet` (et
33
… [3724 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== I10d ===\"; sed -n '1,140p' reports/rapport-i10d-concurrence.md", "description": "Read concurrency report I10d"}`

  ```
=== I10d ===
# I10d — Concurrence HTTP locale : 160/160 commandes, 40 sessions uniques, 40/40 refus, pics max ~1 s

> **Mission** : A29 · **Ligne** : I10d (concurrence HTTP) · **Date** : 2026-12-16 · **Verdict** : ✅
> **mesure concurrente réelle** — serveur éphémère `127.0.0.1:0`, **8 threads** Python :
> **charge** 8 × 20 = **160** `POST /api/v1/commande` (`maths.calculer`, `2*x+3`, x=4) : **160/160**
> `ok`, HTTP `[200]`, aucune exception, durée **1,178789 s**, débit **135,733 req/s**, latences
> p50 **7,971 ms** · p95 **14,231 ms** · max **1044,435 ms** ; **sessions** 8 × 5 = **40**
> `session.creer` : **40/40** HTTP 200, **40 identifiants uniques**, persistance et reprise HTTP
> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95
> **26,507 ms** · max **1066,003 ms** ; **contrôle négatif** 8 × 5 = **40** commandes inconnues :
> **40/40** refus HTTP **400** `COMMANDE_INCONNUE`, enveloppes valides **40/40**, aucune exception,
> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;
> **bilan HTTP 200 : 200/200** (160 charge + 40 sessions) ; **2 serveurs arrêtés proprement**
> (thread arrêté, socket fermé).
>
> 
… [8722 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== log head ===\"; head -40 /tmp/broad_final5.log; echo \"=== I05 ===\"; sed -n '1,80p' reports/rapport-i05-modules.md; echo \"=== I02 measured ===\"; sed -n '1,70p' reports/rapport-i02-actions.md", "description": "Inspect te … [33 caractères tronqués]`

  ```
=== log head ===
.........................................................................  audit sécurité : 13/13
  écrit : /tmp/tmpm1wsvpz2/mesure.json
  ✅ porte catalogue verte : 6 formats, 9 modules, 3 capacités, 34 commandes, 36 schémas, dictionnaire 9379c6c6ef23d3b4…
[A259] n=200 p50=6.440 ms p95=38.828 ms max=71.923 ms
A272 charge TLS : requetes=120 distribution={200: 90, 401: 20, 404: 10} p50=46.8ms p95=59.1ms max=69.3ms total=1.50s arret=0.461s refus_401=20 500=0
.............................................................................................................................................................................................................................  ✅ porte diagnostic verte : 16/16 contrôles

--- temps par cas (s) ---
billion-laughs-lire : 0.000053
billion-laughs-detecte : 0.000024
commentaire-avant-racine : 0.000079
commentaire-dans-document : 0.000040
commentaire-dans-p : 0.000053
pi-avant-racine : 0.000071
pi-dans-document : 0.000040
declaration-encodage-utf-8 : 0.000075
declaration-encodage-iso-8859-1 : 0.000068
declaration-encodage-UTF-8 : 0.000067
declaration-encodage-inconnu : 0.000064
controle-positif-valide : 0.000073
controle-posi
… [9307 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des chiffres de concurrence et des références A manquantes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== search latencies 35.3 / 53.0 / 6.8 ===\"; grep -rn -E \"35[.,]3|53[.,]0|6[.,]8\" reports/rapport-i10*.md reports/i10d-concurrence.json 2>/dev/null | head -40; echo \"=== A259 search ===\"; grep -rn \"A259\" reports/ | head … [354 caractères tronqués]`

  ```
=== search latencies 35.3 / 53.0 / 6.8 ===
reports/rapport-i10d-concurrence.md:9:> **40/40**, durée **1,086603 s**, débit **36,812 créations/s**, p50 **20,055 ms** · p95
reports/rapport-i10d-concurrence.md:12:> **succès 0/40** (pas 160/160), p50 **6,875 ms** · p95 **10,5 ms** · max **1063,758 ms** ;
reports/rapport-i10d-concurrence.md:34:| **sessions** : `POST /api/v1/sessions` `{"genre":"interaction"}` | 40 | 3,843 | 44,449 | **20,055** | 26,507 | 1066,003 | 1,086603 s | **36,812 créations/s** | **40/40** HTTP 200, **40 ids uniques** |
reports/rapport-i10d-concurrence.md:35:| **contrôle négatif** : `POST /api/v1/commande` `commande.inconnue` | 40 | 1,552 | 32,98 | **6,875** | 10,5 | 1063,758 | 1,074412 s | **37,23 req/s** | **40/40** refus HTTP 400 `COMMANDE_INCONNUE` |
reports/rapport-i10d-concurrence.md:77:`COMMANDE_INCONNUE`, **aucune exception**, `threads_restants = 0`, latences p50 6,875 ms · p95
reports/rapport-i10d-concurrence.md:109:  explique le débit `36,812 créations/s` de ce run. Un magasin en mémoire sans fichier donnerait
reports/i10d-concurrence.json:99:  "debit_creations_s": 36.812,
reports/i10d-concurrence.json:152:   "p50": 6.875,
=== A259 search ===
reports/rapp
… [3368 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== A132 everywhere ===\"; grep -rn \"A132\" --include='*.md' . | head -20; echo \"=== A279 everywhere ===\"; grep -rn \"A279\" reports/ | head -20; echo \"=== A278/A279 I10 ===\"; grep -rn -n \"A278\\|A279\\|A280\" reports/ra … [305 caractères tronqués]`

  ```
=== A132 everywhere ===
./reports/rapport-i10-interfaces.md:259:- **A121r/A124/A127/A132/A146 (16/12)** : `test_fuzz_formats_nouveaux.py` (3 tests, 0,16 s :
./reports/rapport-vague2-programme-i.md:54:4. **A123/A132/A146** — dictionnaire actif non persisté, puis sidecar corrompu silencieux → sidecar `.dico.json` 0600 et refus `DICTIONNAIRE_ACTIF_INVALIDE`.
./journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md:16420:⏵ Vague 8 : 4 sous-agents (A121r fuzz formats, A124 CLI sidecar, A127 paquet, A132 sidecar) + passe tests existants
./journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md:16425:- **subagent** `{"description": "A132 sidecar socle robustesse", "prompt": "Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Mission ciblée A132 : créer UNIQUEMENT `tools/tests/interactions/test_socle_sidecar.py` (unittest stdlib, français, déterministe, <10 s). Ne modifie AUCUN autre fichier,  … [2252 caractères tronqués]`
./journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md:16644:Mission A132 terminée — fichier unique créé : `tools/tests/interactions/test_socle_sidecar.py` (unittest stdlib, français, déterministe). Aucun autre fichier modif
… [8035 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== test genre ===\"; grep -n -B4 -A10 \"genre\" tools/tests/interactions/test_fuzz_sessions_evenements.py | head -80; echo \"=== A215/A23 details ===\"; grep -n \"prefix\\|préfixe\\|A23\" reports/rapport-i01-formats.md | head … [328 caractères tronqués]`

  ```
=== test genre ===
36-
37-def _appels_fuzz() -> list[tuple[str, tuple, dict]]:
38-    """Génère 150 appels malformés/aléatoires reproductibles (graine 20261216)."""
39-    rng = random.Random(20261216)
40:    genres = ["interaction", "executeur", None, {}, [], True, GEANT, GEANT,
41-              "inconnu", 0, "magie"]
42-    permissions = [None, [], ["lire"], ["partie.jouer", "lire"], {}, [None],
43-                   [1], GEANT, [GEANT], True, "lire", {"x": 1}]
44-    ttls = [None, 60.0, 3600.0, 0, -1, True, [], {}, GEANT, "60", 30.0, 7200.0]
45-    maxs = [1, 5, 50, None, True, 0, -1, {}, [], "50", GEANT, 1.5]
46-    etats = [None, {}, {"jeu": "morpion"}, [], "etat", GEANT, True,
47-             {"x": GEANT}, {"sous": [GEANT]}, 3]
48-    ids_malformes = [None, {}, [], GEANT, 7, "", "inconnu", "sess-999"]
49-    evenements = [
50-        None, {}, [], [], [], "evenement", "evenement", "evenement", 7, True,
--
88-    rng.shuffle(operations)
89-    appels: list[tuple[str, tuple, dict]] = []
90-    for operation in operations:
91-        if operation == "creer":
92:            kwargs = {"genre": "interaction", "permissions": [],
93-                      "ttl_s": 3600.0, "max_noeuds"
… [4584 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== fiche dates and links check via script ===\"; python3 - <<'EOF'\nimport re,os\np='reports/rapport-vague2-programme-i.md'\ns=open(p).read()\nlinks=re.findall(r'\\[[^\\]]*\\]\\(([^)]+)\\)',s)\nfor l in links:\n    if l.start … [406 caractères tronqués]`

  ```
=== fiche dates and links check via script ===
OK ../tools/interfaces/commandes.py -> tools/interfaces/commandes.py
OK ../tools/interfaces/ -> tools/interfaces
OK ../tools/interactions/ -> tools/interactions
OK ../tools/cas_usage/ -> tools/cas_usage
OK ../tools/tests/interactions/ -> tools/tests/interactions
OK ../tools/schemas/ -> tools/schemas
OK ../docs/produit/interactions.md -> docs/produit/interactions.md
OK ../docs/pilotage/plan-interactions.md -> docs/pilotage/plan-interactions.md
OK ../docs/pilotage/backlog/ -> docs/pilotage/backlog
OK rapport-i01-formats.md -> reports/rapport-i01-formats.md
OK rapport-i02-actions.md -> reports/rapport-i02-actions.md
OK rapport-i03-interaction.md -> reports/rapport-i03-interaction.md
OK rapport-i05-modules.md -> reports/rapport-i05-modules.md
OK rapport-i06-socle.md -> reports/rapport-i06-socle.md
OK rapport-i07-corpus-interactions.md -> reports/rapport-i07-corpus-interactions.md
OK rapport-i07-robustesse.md -> reports/rapport-i07-robustesse.md
OK rapport-i08-promotion.md -> reports/rapport-i08-promotion.md
OK rapport-i09-natifs-multisurfaces.md -> reports/rapport-i09-natifs-multisurfaces.md
OK rapport-i09b-drvm.md -> reports/rapport-i09b-
… [2659 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des valeurs A259, du compteur docs et des tests

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== search 35,3/53,0/6,8 ===\"; grep -rn -E \"35,3|53,0|6,8 ms|35\\.3|53\\.0\" reports/rapport-i10*.md reports/*.json docs/ journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan*.md 2>/dev/null | head -30; echo \"=== test … [317 caractères tronqués]`

  ```
=== search 35,3/53,0/6,8 ===
reports/a6.2-residence.json:68:    "mur_s": 53.03,
reports/banc-rag-7b.json:178:   "ms": 453.0
reports/banc-rag-bm25-stop.json:491:   "ms": 253.0
reports/banc-rag-titre.json:439:   "ms": 253.0
reports/banc-rag-top5.json:74:   "ms": 553.0
reports/carte-24langues-3b.json:61:    35.3,
reports/carte-24langues-3b.json:115:   "plancher": 35.3,
reports/carte-24langues.json:149:   "plancher": 35.3,
reports/couche-distante.json:911:          "forward_ms": 53.045344015117735
reports/cout-api.json:1131:    "fin": "2026-10-01T12:04:53.083000-04:00"
reports/cout-api.json:1466:    "debut": "2026-09-28T14:46:53.025000-04:00",
reports/cout-api.json:2096:    "debut": "2026-11-16T00:31:35.322000-05:00",
reports/derives-27b.json:2310:   "bits_masque": 1153.0939448432548,
reports/flux-a6.2.json:113:    "rss_Mio": 653.0
reports/kfold-pidgin-7.json:272:   "chrf": 53.035111201518475,
reports/kfold-pidgin-bible.json:12:  "plancher": 35.3
reports/kfold-pidgin.json:12:  "plancher": 35.3
reports/kfold-pidgin-tw.json:12:  "plancher": 35.3
reports/kfold-pidgin-web.json:12:  "plancher": 35.3
reports/listes-balayage-lr-libre-5e-4.json:132:      "hub_huffman": 843753.0,
reports/listes
… [7587 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== count def test_ ===\"; grep -rhE \"^[[:space:]]*def test_\" tools/tests/interactions/test_*.py | wc -l; echo \"=== docs subdirs ===\"; find docs -name '*.md' | sed 's#^docs/##' | awk -F/ '{if (NF>1) print $1\"/\"$2; else p … [331 caractères tronqués]`

  ```
=== count def test_ ===
496
=== docs subdirs ===
    350 theorie/glossaire
     52 pilotage/backlog
      9 theorie/synthese
      1 theorie/vision.md
      1 theorie/trois-mondes.md
      1 theorie/semantique-universaux.md
      1 theorie/rsn-interface.md
      1 theorie/rsn-3-niveaux.md
      1 theorie/protocole-semantique.md
      1 theorie/pre-traitement-linguistique.md
      1 theorie/pensee-iterative.md
      1 theorie/parcours.md
      1 theorie/modules-cerveau-langage.md
      1 theorie/modele-natif.md
      1 theorie/memoire-de-travail.md
      1 theorie/lecture-rapide.md
      1 theorie/jeux-symboliques.md
      1 theorie/interactions-modules.md
      1 theorie/histoire.md
      1 theorie/glossaire.md
=== 155 related tool ===
tools/revue_documentation.py:191:    documents = extrait_entier(t, r"\|\s*documents de[^|]*\|\s*\*\*(\d+)\*\*")
tools/corpus_onu.py:11:LA SOURCE ✓✓. L'API des documents de l'ONU sert le document par symbole et par langue :
tools/recherche.py:183:    """La matrice (documents × 14) des degrés RSN, alignée sur les documents de l'index."""
tools/revue_documentation.py:191:    documents = extrait_entier(t, r"\|\s*documents de[^|]*\|\s*\*\*(\d+)\*\*")
tool
… [2067 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== log lines 40-100 ===\"; sed -n '40,100p' /tmp/broad_final5.log; echo \"=== A279/A280 session plan ===\"; grep -rn \"A279\\|A280\\|A259\" journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan*.md | head -30", "descript … [46 caractères tronqués]`

  ```
=== log lines 40-100 ===
plusieurs-racines : 0.000028
deux-document-racines : 0.000028
racine-inconnue : 0.000025
1000-p-dans-paragraphes : 0.000578
1000-item-dans-liste : 0.000506
1000-balises-inconnues-dans-titre : 0.000399
total des appels mesurés : 0.003097

[A227r] requetes=82 distribution={200: 4, 400: 24, 403: 5, 404: 11, 422: 1, 501: 37}
drave-interfaces sur http://127.0.0.1:12345 · API /api/v1 · UI /
.......................................................................................................................................Programme I absent (signalé sans échec) : rapport-i01-formats.json, rapport-i05-modules.json, rapport-i07-*.json, rapport-i08-promotion.json, rapport-i09*.json, rapport-i12-adaptateurs.json
.................................................................
----------------------------------------------------------------------
Ran 494 tests in 106.846s

OK
  mesure perf : 7 commandes × 50 (échauffement 5) · HTTP GET 30 / POST 20 · contrôle négatif × 50
  sante              : min 0.011 · moy 0.011 · p50 0.011 · p95 0.012 · max 0.024 ms (n=50)
  format.lire        : min 0.145 · moy 0.151 · p50 0.148 · p95 0.167 · max 0.188 ms (n=50)
  action.interp
… [4606 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== portes registre latest ===\"; ls -lt work/portes/*/registre.txt 2>/dev/null | head -5; echo \"=== search recent gates for programme I ===\"; grep -rn -E \"porte-(produit|jeux|bloc-maths|format|action|interaction|modules|in … [279 caractères tronqués]`

  ```
=== portes registre latest ===
-rw-r--r--. 1 stephane stephane  537 16 déc 13:27 work/portes/nat-rsn-1612/registre.txt
-rw-r--r--. 1 stephane stephane 2161 16 déc 02:27 work/portes/nuit-1612/registre.txt
-rw-r--r--. 1 stephane stephane  538 15 déc 17:47 work/portes/final-rsn-n3/registre.txt
-rw-r--r--. 1 stephane stephane 2162 15 déc 17:16 work/portes/soir-1215/registre.txt
-rw-r--r--. 1 stephane stephane  538 15 déc 15:18 work/portes/rsn-n3-1215/registre.txt
=== search recent gates for programme I ===
work/portes/passe-2404-23h45/registre.txt:32:porte-jeux 0 137
work/portes/roue-1116/registre.txt:8:porte-bloc-maths 0 1
work/portes/roue-1116/registre.txt:34:porte-jeux 0 131
work/portes/roue-1116/registre.txt:70:porte-produit 1 187
work/portes/roue-1117-2042/registre.txt:8:porte-bloc-maths 0 1
work/portes/roue-1117-2042/registre.txt:34:porte-jeux 0 107
work/portes/roue-1117-2042/registre.txt:74:porte-produit 0 165
work/portes/roue-1118-1057/registre.txt:8:porte-bloc-maths 0 1
work/portes/roue-1118-1057/registre.txt:34:porte-jeux 0 108
work/portes/roue-1118-1057/registre.txt:74:porte-produit 0 165
work/portes/roue-1118-1712/registre.txt:8:porte-bloc-maths 0 1
work/portes/roue-1118-17
… [1482 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de revue_documentation et vérification du compteur 155

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,260p' tools/revue_documentation.py", "description": "Read documentation review tool"}`

  ```
#!/usr/bin/env python3
"""revue_documentation.py — LA REVUE DE FIN DE SOUS-CHANTIER (AGENTS.md §4).

Ce qu'elle vérifie, et qu'il faut corriger AVANT le commit de clôture :
  1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
  2. structure  : les sept chantiers de en-cours.md ont leur entrée, leur état et leur fiche ;
  3. annotation : les liens relatifs des docs/ et reports/ résolvent, et leur libellé ne
     ment pas sur la cible ; les sources externes sont citées ;
  4. fraîcheur  : en-cours.md date du dernier commit, ET aucun fait n'a été commité après
     le dernier état (comparaison de commits, pas de dates : voir verifie_etat_a_jour.py) ;
  5. cohérence  : la synthèse (index.md) liste les huit chapitres, le chapitre 7 et B10–B12 ;
     les compteurs de la page d'état sont ceux du disque (portes, chapitres, fiches, docs) ;
  6. vocabulaire : « jeton » ne désigne **jamais** la représentation sémantique neutre (RSN) ;
  7. navigation : aucun document vivant n'est orphelin, et aucun chemin en code inline
     ne pointe vers un fichier absent (hors gabarits `AAAA`, `<...>`, `*`).

Sortie : un rapport lisible, code 0 si tout passe, 1 sinon (u
… [8977 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== commit 6ef4841d9 details ===\"; git show --stat --format=fuller 6ef4841d9 | head -40; echo \"=== diff fiche in commit ===\"; git show 6ef4841d9 -- reports/rapport-vague2-programme-i.md | head -120", "description": "Inspect … [32 caractères tronqués]`

  ```
=== commit 6ef4841d9 details ===
commit 6ef4841d9c917ac90ba4844cbc3a7e43d021469b
Author:     Stéphane <stephane@localhost>
AuthorDate: Wed Dec 16 16:32:07 2026 -0500
Commit:     Stéphane <stephane@localhost>
CommitDate: Wed Dec 16 16:32:07 2026 -0500

    Programme I — clôture finale vague 2 : 494 tests interaction verts, 13/13 portes I, 21 bugs réels corrigés, synthèse A13–A298 (6 formats/9 modules/3 capacités/34 commandes/36 clés)

 docs/pilotage/en-cours.md                          |  2 +-
 journal/2026-12-16/README.md                       |  9 +--
 journal/2026-12-16/distribue.md                    |  4 +-
 journal/2026-12-16/docs.md                         |  4 +-
 journal/2026-12-16/memoire.md                      |  4 +-
 journal/2026-12-16/mesures.md                      |  4 +-
 journal/2026-12-16/modele.md                       |  9 +--
 journal/2026-12-16/moteur.md                       |  4 +-
 journal/2026-12-16/portes.md                       |  4 +-
 journal/README.md                                  |  4 +-
 journal/THEMES.md                                  |  2 +-
 .../5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md | 27 +++++++++
 .../rapport.md                  
… [4038 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== log date/git file date ===\"; stat -c '%y %n' /tmp/broad_final5.log reports/rapport-vague2-programme-i.md; echo \"=== tests 496 vs 494 ===\"; python3 - <<'EOF'\nimport ast,glob\nn=0; files={}\nfor f in sorted(glob.glob('to … [524 caractères tronqués]`

  ```
=== log date/git file date ===
2026-12-16 16:28:19.831428153 -0500 /tmp/broad_final5.log
2026-12-16 16:26:27.258627216 -0500 reports/rapport-vague2-programme-i.md
=== tests 496 vs 494 ===
total 496
496
=== maybe skipped files ===
tools/tests/interactions/test_doc_exemples.py
tools/tests/interactions/test_fuzz_http_methodes.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys; sys.path.insert(0,'tools')\nimport revue_documentation as R\nprint('docs_vivants', R.compte_docs())\nprint('docs_tous', len(R.docs_tous()))\nprint('portes', R.compte_portes(), 'chapitres', R.compte_chap … [393 caractères tronqués]`

  ```
docs_vivants 155
docs_tous 538
portes 112 chapitres 8 fiches 1099 json 1583
Counter({'pilotage': 66, 'theorie': 44, 'implantation': 26, 'methode': 15, 'produit': 4})
=== test_charge_http_finale output in log ===
4:[A259] n=200 p50=6.440 ms p95=38.828 ms max=71.923 ms
5:A272 charge TLS : requetes=120 distribution={200: 90, 401: 20, 404: 10} p50=46.8ms p95=59.1ms max=69.3ms total=1.50s arret=0.461s refus_401=20 500=0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== commit parent fiche line 1 ===\"; git show 8d8d9ae51:reports/rapport-vague2-programme-i.md | sed -n '1,10p'; echo \"=== current line 1-8 ===\"; sed -n '1,8p' reports/rapport-vague2-programme-i.md; echo \"=== diff 8d8d9ae51 … [275 caractères tronqués]`

  ```
=== commit parent fiche line 1 ===
# Vague 2 — Programme I : synthèse autonome A13–A279

> **Ligne de roadmap** : Programme I / Interfaces (I01–I12, A13–A279) · **Date** : 2026-12-16 ·
> **Verdict** : ✅ **vague 2 autonome mesurée, corrigée et vérifiée** — 6 formats, 9 modules,
> 3 capacités, 34 commandes, 19 fichiers de schémas (36 clés), 13 portes I vertes, audit
> sécurité 13/13, diagnostic 16/16, aucune erreur 500 sur les charges HTTP/TLS, tests
> d'interaction complets verts ; **18 bugs réels** trouvés par propriétés/fuzz et corrigés.
>
> **Dispositif** : CPU seul, bibliothèque standard (sauf `numpy` déjà requis par les ports
> natifs), hors ligne ; branche `s/v7` ; routeur unique
=== current line 1-8 ===
# Vague 2 — Programme I : synthèse autonome A13–A279

> **Ligne de roadmap** : Programme I / Interfaces (I01–I12, A13–A279) · **Date** : 2026-12-16 ·
> **Verdict** : ✅ **vague 2 autonome mesurée, corrigée et vérifiée** — 6 formats, 9 modules,
> 3 capacités, 34 commandes, 19 fichiers de schémas (36 clés), 13 portes I vertes, audit
> sécurité 13/13, diagnostic 16/16, aucune erreur 500 sur les charges HTTP/TLS, tests
> d'interaction complets verts ; **21 bugs réels** trouvés par 
… [1180 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== search '53,0' or 35,3 in session plan/report/digest ===\"; grep -n -E \"35,3|53,0|6,8 ms|35\\.3 ms|53\\.0 ms\" journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md journal/sessions/e860c41f-001c-405e-9c7f-5fa3a … [274 caractères tronqués]`

  ```
=== search '53,0' or 35,3 in session plan/report/digest ===
=== run test_charge_http_finale? grep test output expected ===
126:    rang = max(0, min(len(tri) - 1, math.ceil(q / 100.0 * len(tri)) - 1))
281:    def test_03_statistiques_latence_p50_p95_max(self) -> None:
285:        p50 = _centile(latences, 50)
286:        p95 = _centile(latences, 95)
288:        maxi = max(latences)
289:        for valeur in (mini, p50, p95, maxi):
292:        self.assertLessEqual(mini, p50)
293:        self.assertLessEqual(p50, p95)
294:        self.assertLessEqual(p95, maxi)
295:        self.assertLess(maxi, 5000.0, f"latence max excessive : {maxi} ms")
296:        print(f"[A259] n={len(latences)} p50={p50:.3f} ms "
297:              f"p95={p95:.3f} ms max={maxi:.3f} ms")
  ```

### 🤖 Assistant

⏵ Dernières vérifications : découverte des tests et portes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport ast,glob,unittest\ntotal=0; in_tc=0; non_tc=[]\nfor f in sorted(glob.glob('tools/tests/interactions/test_*.py')):\n    src=open(f,encoding='utf-8').read(); t=ast.parse(src)\n    tc_classes=[]\n    for node i … [961 caractères tronqués]`

  ```
total 496 in TestCase direct 0 non_tc [('tools/tests/interactions/test_actions.py', 'test_surfaces_meme_action', 18), ('tools/tests/interactions/test_actions.py', 'test_synonymes_et_assert', 27), ('tools/tests/interactions/test_actions.py', 'test_capacite_et_enveloppe', 37), ('tools/tests/interactions/test_actions.py', 'test_refus_nommes', 47), ('tools/tests/interactions/test_actions.py', 'test_mesure', 64), ('tools/tests/interactions/test_api_contrats.py', 'test_01_get_routes_et_entetes', 218), ('tools/tests/interactions/test_api_contrats.py', 'test_02_jeton_obligatoire_et_refus', 272), ('tools/tests/interactions/test_api_contrats.py', 'test_03_serveur_sans_jeton', 290), ('tools/tests/interactions/test_api_contrats.py', 'test_04_session_interaction_cycle_complet', 318), ('tools/tests/interactions/test_api_contrats.py', 'test_05_session_executeur_cycle_complet', 364)]
=== digest recent gate evidence ===
340:J'ai exécuté le programme I en autonomie jusqu'à épuisement de la file non bloquée (arrêt à **11 h 23** : il ne reste que I09 natif bloqué par `torch` et I12 différé par conception). **10 portes I vertes**, **3 portes existantes vertes** (`produit` 169 s, `jeux` 108 s, `bloc-mat
… [3809 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== verify gates scripts list ===\"; for g in format action interaction modules interfaces executeur socle corpus-interactions promotion natif-multisurface i07-robustesse i10b-parite i12 produit jeux bloc-maths; do [ -f tools/ … [372 caractères tronqués]`

  ```
=== verify gates scripts list ===
OK format
OK action
OK interaction
OK modules
OK interfaces
OK executeur
OK socle
OK corpus-interactions
OK promotion
OK natif-multisurface
OK i07-robustesse
OK i10b-parite
OK i12
OK produit
OK jeux
OK bloc-maths
OK test_empaquetage
=== test_charge queue assert ===
5:`127.0.0.1:0`, sans jeton, avec socle/sessions temporaires et file d'écoute 128.
144:        cls.file_attente = None
158:            cls.file_attente = cls.srv.request_queue_size
219:        self.assertEqual(self.file_attente, 128,
220:                         "file d'écoute du serveur éphémère : 128 attendu")
  ```

### 🤖 Assistant

⏵ Comptage de la découverte des tests sans exécution

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport unittest\nsuite = unittest.TestLoader().discover('tools/tests/interactions', pattern='test_*.py')\ndef count(s):\n    n=0\n    for x in s:\n        if isinstance(x, unittest.TestSuite): n+=count(x)\n         … [135 caractères tronqués]`

  ```
discovered 496
  ```

### 🤖 Assistant

⏵ Identification des 2 tests d'écart entre découverte et log

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '24235,24310p' journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md", "description": "Inspect session digest around final 494-test run"}`

  ```
```
2026-12-16 16:26 EST
lock_libre
  ```

### 🤖 Assistant

⏵ Passe finale combinée en arrière-plan : 494 tests + 13 portes I

- **bash** `{"command": "python3 - <<'PY' >/tmp/test_list_final5.txt\nimport pathlib\nfiles = sorted(p.stem for p in pathlib.Path('tools/tests/interactions').glob('test_*.py') if p.stem not in ('test_natif_multisurface',))\nprint(' '.join('tools.tests.interactions.'+f for f in files))\nPY\npython3 -m unittest $ … [651 caractères tronqués]`

  ```
started background job bash-1268
  ```

### 🤖 Assistant

⏵ Collecte du commit vague 26/27 et vérifications de clôture

- **job_output** `{"job_id": "bash-1265", "wait": true, "timeout_ms": 120000}`

  ```
create mode 100644 journal/sessions/3dcb4f26-9220-41dc-bcc1-ce817e3b59d7/rapport.md
 create mode 100644 journal/sessions/64f41a3e-c48b-4af7-8c09-e3018b095cee/digest.md
 create mode 100644 journal/sessions/64f41a3e-c48b-4af7-8c09-e3018b095cee/rapport.md
 create mode 100644 journal/sessions/85ec4e6a-fb2a-4266-b616-d367b6caf791/digest.md
 create mode 100644 journal/sessions/85ec4e6a-fb2a-4266-b616-d367b6caf791/rapport.md
 create mode 100644 tools/tests/interactions/test_fuzz_commandes_v2.py
 create mode 100644 tools/
… [2392 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/tests/interactions/test_*.py | sed 's#.*/##' | sort | grep -iE \"natif|drvm|multisurface|lent\"; echo \"=== per-file test counts (top) ===\"; for f in tools/tests/interactions/test_*.py; do c=$(grep -cE \"^[[:space:]]*def te … [293 caractères tronqués]`

  ```
test_drvm_erreurs.py
test_drvm_modeles.py
test_natif_multisurface.py
=== per-file test counts (top) ===
19 tools/tests/interactions/test_paquet_programme_i.py
19 tools/tests/interactions/test_invariants_registres.py
15 tools/tests/interactions/test_coherence_catalogue_diagnostic.py
11 tools/tests/interactions/test_proprietes_core.py
11 tools/tests/interactions/test_concurrence.py
10 tools/tests/interactions/test_hotes_reseau.py
9 tools/tests/interactions/test_fuzz_adversarial.py
9 tools/tests/interactions/test_format_xml_securite.py
9 tools/tests/interactions/test_executeur_12_actions.py
9 tools/tests/interactions/test_doc_exemples.py
=== files modified after 16:28 ===
  ```

### 🤖 Assistant

⏵ Recherche de l'origine des chiffres A259 et des portes produit/jeux/maths

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== A259 runs in digest ===\"; grep -n \"\\[A259\\]\" journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md | tail -10; echo \"=== 35.3 / 53.0 ms anywhere digest ===\"; grep -n -E \"35\\.3|53\\.0 ms|53,0 ms|6\\.8 ms| … [148 caractères tronqués]`

  ```
=== A259 runs in digest ===
21679:tests code=0 [A259] n=200 p50=6.843 ms p95=35.345 ms max=53.016 ms
=== 35.3 / 53.0 ms anywhere digest ===
21679:tests code=0 [A259] n=200 p50=6.843 ms p95=35.345 ms max=53.016 ms
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== gates produit/jeux/bloc-maths evidence ===\"; grep -n -E \"porte-produit|porte-jeux|porte-bloc-maths|produit.*verte|jeux.*verte|bloc-maths.*verte|produit.*code=0|jeux.*code=0\" journal/sessions/e860c41f-001c-405e-9c7f-5fa3 … [101 caractères tronqués]`

  ```
=== gates produit/jeux/bloc-maths evidence ===
1622:- Réutilise `porte-jeux.sh` : invariance (deux surfaces équivalentes → même décision), minimax exact, refus des grilles impossibles.
1726:Une nouvelle porte `tools/porte-interfaces.sh` (en plus de `porte-jeux.sh`, `porte-bloc-maths.sh`, `porte-produit.sh`) doit vérifier :
1821:3. **Réutilisation des portes et des mesures** : les blocs sont déjà couverts par `porte-jeux.sh`, `porte-bloc-maths.sh`, `porte-produit.sh`. Une façade qui les appelle hérite de leurs contrôles ; une réécriture Rust les perdrait jusqu'à ce qu'ils soient rejoués.
4499:> [`porte-bloc-maths.sh`](../tools/porte-bloc-maths.sh).
6966:> porte produit est verte. Le **tagger POS par API** est livré **en 
6977:> [`porte-bloc-maths.sh`](../../tools/porte-bloc-maths.sh) ; les chiffres sont dans
8496:> porte produit est verte. Le **tagger POS par API** est livré **en option** (`--tagger`,
8706:produit      code=0 (169s) ✅ porte produit verte
8717:jeux         code=0 (108s)      71 langues et les principes des maîtres mesurés.
8718:bloc-maths   code=0 (1s) ✅ porte bloc maths verte
16365:produit code=0 (168s) ✅ porte produit verte
16366:jeux code=0 (112s)      71 langues 
… [584 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat d'audit au parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "Audit fiche reports/rapport-vague2-programme-i.md (lecture seule, aucun fichier modifié) — écarts précis :\n1. Lignes 1 et 3 : plage « A13–A279 » obsolète ; la fiche cite des correctifs jusqu'à A298 (lignes 69-71) et le commit 6ef4841d … [1480 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

Écarts précis (lecture seule, aucun fichier modifié) :
1. `reports/rapport-vague2-programme-i.md:1,3` — plage « A13–A279 » obsolète ; la fiche cite des correctifs jusqu'à A298 (lignes 69-71) et le commit `6ef4841d9` annonce « A13–A298 ». Attendu A298, obtenu A279.
2. `reports/rapport-vague2-programme-i.md:34` (A259) — p50 6,8 / p95 35,3 / max 53,0 ms ; attendu selon `rapport-i10-interfaces.md:180-181` p50 9,84 / p95 60,25 / max 87,59 ms ; le log final `/tmp/broad_final5.log:4` donne 6.440 / 38.828 / 71.923 ms (les valeurs de la fiche viennent d'un run antérieur, `digest.md:21679`).
3. `reports/rapport-vague2-programme-i.md:52` — « HTML par préfixe » attribué à A62/A91 ; attendu A23 (`rapport-i01-formats.md:129`). A62 = ajout CSV (I01:118), A91 = détection CSV/console (I01:113).
4. `reports/rapport-vague2-programme-i.md:53` — A89 absent des six rapports I01/I02/I06/I08/I10/I12 ; documenté uniquement dans `rapport-i03-interaction.md:68-75` (I03 est lié ligne 97).
5. `reports/rapport-vague2-programme-i.md:54` — A132 n'est pas un correctif de bug dans I10:259 (création du test sidecar) ; le correctif sidecar corrompu est A146 (I08:53, I10:263).
Conformes : 6 formats, 9 modules, 3 capacités, 34 commandes, 19 fichiers/36 clés (`catalogue --json`), diagnostic 16/16, audit 13/13, 494 tests interaction (log final 494 OK ; découverte actuelle 496 = 494 + 2 `test_natif_multisurface` exclus/couverts par la porte native), 21 items de bugs, 13 portes I existantes et vertes (log de clôture : 13 code=0), portes produit/jeux/bloc-maths vertes (`digest:22003-22005`), 26/26 liens relatifs résolvent, compteurs en-cours (1099/1583/155/112) conformes, dates cohérentes au 2026-12-16.

