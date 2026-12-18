# Session DSH — relecture

- identifiant : `71aa6ae0-afc6-463b-9861-b2c5d8c73521`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:41:59
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min, contexte léger. **RÈGLE ANTI-DÉBORDEMENT** : ne lis aucun fichier > 100 lignes d'un coup ; utilise `grep`, `sed`, python.

OBJECTIF : audit final de cohérence et d'efficacité de la documentation vivante après la mise à jour du 18/12. Périmètre de lecture : `docs/` (hors `docs/archive/`), `reports/README.md`, `reports/INDEX.md`, `AGENTS.md`, `docs/README.md`. Vérifie : (1) liens internes/ancres cassés (script python maison + `bash tools/porte-tableaux.sh`) ; (2) chiffres/compteurs périmés (113 portes, 50 fiches/68 arêtes/frontière 3, I13 vagues 1–10/713 tests/porte 128, N4.11–15, A6.2 int4 + robustesse négative, N6.7 clos 75/76/pont 0,4753, v14 pièces 1–4, 1 162 fiches / 1 640 JSON / 162 docs — vérifie les compteurs réels du disque) ; (3) contradictions entre `docs/pilotage/en-cours.md`, `roadmap.md`, `roadmap-*.md`, `manques.md`, `backlog/*.md` et `reports/rapport-n6-7-…`/`a6.2-…` ; (4) budgets T0/T1 (`python3 tools/taille_documents.py`), redondances/coquilles manifestes ; (5) `reports/README.md` lien et budget, `reports/INDEX.md` cohérent (`python3 tools/index_reports.py --verifier`). Corrige directement les **petites erreurs factuelles/typos/renvois** uniquement dans les fichiers autorisés ci-dessous ; ne réécris pas les fichiers de pilotage principaux ni les résultats ; liste les corrections proposées pour eux.

FICHIERS AUTORISÉS EN ÉDITION (aucun autre) : documents vivants hors `docs/pilotage/{en-cours.md,roadmap.md,roadmap-a-moteur.md,roadmap-b-intelligence.md,roadmap-n-natif.md,roadmap-r-lecteur.md,manques.md,references-non-regression.md,programme-i.md,programme-r.md}`, `docs/pilotage/backlog/**`, `AGENTS.md`, `journal/**`, `tools/**`, `reports/**` (sauf `reports/README.md` si tu peux le faire sans dépasser 2 800 mots ; `reports/INDEX.md` via `tools/index_reports.py` seulement s'il est désynchronisé). Ne crée aucun nouveau document, ne commite pas, pas de git add. Si un document daté est concerné, ne le réécris pas (signale).

LIVRABLE : diff résumé (fichiers + corrections), liste des corrections proposées hors périmètre, état des commandes `python3 tools/revue_documentation.py`, `python3 tools/taille_documents.py`, `bash tools/porte-tableaux.sh`, `python3 tools/verifier_schemas.py`, `python3 tools/index_reports.py --verifier` (codes + dernières lignes).

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
1. fait — nombre de corrections/écarts ; 2. fichiers — chemins ; 3. mesure — commandes + codes ; 4. contrôle négatif — ce qui a été refusé/vérifié ; 5. ce qui pourrait le rendre faux ; 6. limites — cas ambigus/écarts non corrigés ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
Your parent agent id is "40e0ebff-e131-4bc9-8561-8c483e28d8b8". Before you finish, send your result to that agent with send_message({ agent_id: "40e0ebff-e131-4bc9-8561-8c483e28d8b8", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Audit de la documentation vivante : lancement des vérificateurs

- **bash** `{"command": "git status --short | head -30; echo \"---\"; ls; echo \"---\"; ls docs/pilotage; echo \"---\"; ls tools | head -50", "description": "Inspect repo status and structure"}`

  ```
---
AGENTS.md
bench
build
colab
data
dist
docs
drave-core
drave.egg-info
journal
lig-fr
models
__pycache__
pyproject.toml
Qtrinet-bootstrap.md
README.md
reports
REPRISE.md
run_8bit_perfection.py
run_clusters.py
run_cpu.py
run_encoding.py
run_harness.py
run_list_mode.py
run_precision.py
run_quantify.py
run_real_clusters.py
run_sparsity.py
run_value_encoding.py
sprints
src
tools
work
---
backlog
chantiers.md
en-cours.md
interlingua-6-chantiers.md
manques.md
natif-plan.md
plan-interactions.md
plans-tarif.md
plan-travail.md
programme-i.md
programme-r.md
README.md
references-non-regression.md
roadmap-a-moteur.md
roadmap-b-intelligence.md
roadmap.md
roadmap-n-natif.md
roadmap-r-lecteur.md
semaine-2.md
semaine-autonome.md
utilisation.md
---
a62_flux_int6.py
a62_flux_quant.py
a62_int4_robustesse_en2.py
a62_int4_robustesse.py
a62_routage_appris.py
adaptateur_langue.py
adaptateur_v14_mots.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professe
… [589 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -40; echo \"CODE=$?\"", "description": "Run documentation review tool"}`

  ```
revue de documentation · 1162 fiche(s) · 1640 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
CODE=0
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | tail -40; echo \"CODE=$?\"", "description": "Check document size budgets"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2788    162   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2344    153   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T
… [431 caractères tronqués]
  ```

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -40; echo \"CODE=$?\"", "description": "Run table gate script"}`

  ```
✅ 2460 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6754 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
CODE=0
  ```

- **bash** `{"command": "python3 tools/verifier_schemas.py 2>&1 | tail -20; echo \"CODE=$?\"", "description": "Verify SVG schemas"}`

  ```
schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
CODE=0
  ```

- **bash** `{"command": "python3 tools/index_reports.py --verifier 2>&1 | tail -30; echo \"CODE=$?\"", "description": "Verify reports index consistency"}`

  ```
CODE=0
  ```

### 🤖 Assistant

⏵ Vérification des codes de sortie réels et comptage disque

- **bash** `{"command": "for c in \"python3 tools/revue_documentation.py\" \"python3 tools/taille_documents.py\" \"bash tools/porte-tableaux.sh\" \"python3 tools/verifier_schemas.py\" \"python3 tools/index_reports.py --verifier\"; do echo \"=== $c\"; out=$($c 2>&1); rc=$?; echo \"$out\" | tail -5; echo \"RC=$rc … [89 caractères tronqués]`

  ```
=== python3 tools/revue_documentation.py
  revue de documentation · 1162 fiche(s) · 1640 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
RC=0
=== python3 tools/taille_documents.py

  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
RC=0
=== bash tools/porte-tableaux.sh
  ✅ 2460 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6754 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
RC=0
=== python3 tools/verifier_schemas.py
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images r
… [66 caractères tronqués]
  ```

- **bash** `{"command": "echo \"fiches (*.md in reports excluding README/INDEX?):\"; find reports -type f -name '*.md' | grep -v -E 'reports/(README|INDEX)\\.md$' | wc -l; echo \"reports md all:\"; find reports -type f -name '*.md' | wc -l; echo \"reports json:\"; find reports -type f -name '*.json' | wc -l; ec … [548 caractères tronqués]`

  ```
fiches (*.md in reports excluding README/INDEX?):
1330
reports md all:
1332
reports json:
1717
docs md (hors archive):
503
docs md all:
546
docs other ext:
      1 json
      1 mmd
      1 puml
     70 svg
portes registre:
JOURNAUX=
tools/porte-*.sh:
113
113
  ```

- **bash** `{"command": "date; git log -5 --oneline; echo \"---\"; find . -maxdepth 2 -newer .git/index -type f 2>/dev/null | head; echo \"---\"; ls reports | head -30; echo \"---\"; ls reports | wc -l", "description": "Check git history and reports directory"}`

  ```
ven 18 déc 2026 12:42:24 EST
af628944c Vague 6 — N1 sous-chaînes négatif (8/61), A6.2 int4 robustesse EN2 négative (0/2), état 1 771 mots, 1 162 fiches / 1 640 JSON
a358b1d37 Vague 5 — N4.15 multi-seed 75,00/80 ±2,55, pont OCR brut 0,4753 vs 0,1520, OCR_VIDE diagnostiqué PDF vectoriel (N6.7 clos), correctif seuil relatif A6.2 ; 1 160 fiches / 1 638 JSON
418eeb944 Résultats 18/12 — N4.11–14 (78/80, robuste, seed2), A6.2 int4 porte ÷10 EN / FR négatif, N1 rôles négatif, v14 pièces 1–4, OCR brut 75/76, audit docs ; 1 157 fiches / 1 635 JSON
db5a68d4f Pilotage 18/12 — roadmap découpée A/B/N/R, en-cours 1512 mots, backlog 50/68/3, I13/vague 10 et JTAG 3/4, manques et références à jour
ce89e8c64 18/12 — journaux auto de clôture (e860c41f archive) ; arbre propre
---
---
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
a6.2-flux-int6.json
a6.2-flux-quant.json
a6.2-hc.json
a6.2-int4-robustesse-en2.json
a6.2-int4-robustesse.json
a6.2-residence.json
a6.2-routage-appris.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-a
… [248 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Compréhension des définitions de compteurs et de l'index des rapports

- **bash** `{"command": "grep -n \"fiche\\|JSON\\|json\\|doc(s)\\|porte\\|glob\\|rglob\\|count\" tools/revue_documentation.py | head -60; echo \"---\"; wc -l tools/revue_documentation.py tools/index_reports.py", "description": "Inspect counting logic of review tool"}`

  ```
5:  1. classement : pas de résultats dans docs/ (les fiches sont dans reports/ et citées) ;
6:  2. structure  : les sept chantiers de en-cours.md ont leur entrée, leur état et leur fiche ;
12:     les compteurs de la page d'état sont ceux du disque (portes, chapitres, fiches, docs) ;
17:Sortie : un rapport lisible, code 0 si tout passe, 1 sinon (utilisable comme porte).
31:    r"[^`\s]+?\.(?:md|json|sh|py|rs|txt|svg|csv|jsonl))`"
68:    Un clone public ne la porte pas : un lien vers elle n'est pas un lien mort."""
83:    return [p for p in (RACINE / "docs").rglob("*.md")
88:    return list((RACINE / "docs").rglob("*.md"))
92:    return list((RACINE / "reports").glob("*.md"))
109:    """Les fichiers dont les liens doivent résoudre (docs, fiches courantes, racine)."""
112:               RACINE / "reports/fiche-nuit-17-10.md",
116:def compte_portes() -> int:
117:    return len(list((RACINE / "tools").glob("porte-*.sh")))
121:    return len(list((RACINE / "docs/theorie/synthese").glob("0*.md")))
124:def compte_fiches() -> int:
128:def compte_json() -> int:
129:    return len(list((RACINE / "reports").glob("*.json")))
177:    for f in (RACINE / "docs").rglob("*"):
178:        if f.suffi
… [1854 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' tools/index_reports.py", "description": "Read index_reports tool first part"}`

  ```
#!/usr/bin/env python3
"""index_reports.py — génère reports/INDEX.md à partir des en-têtes de fiches.

L'index est **exhaustif** et **déterministe** : une ligne par fiche, triée par nom,
avec son titre (premier `# `). Les fichiers d'infrastructure (`README.md`, `INDEX.md`
et `historique-*`) sont exclus du tableau ; les compteurs de `docs/pilotage/en-cours.md`
comptent, eux, tous les `.md` de `reports/`.

Usage :
    python3 tools/index_reports.py              # réécrit reports/INDEX.md
    python3 tools/index_reports.py --verifier   # ne réécrit rien, sort 1 si périmé
    python3 tools/index_reports.py --aide       # affiche l'aide (ne touche à rien)
"""
from __future__ import annotations

import argparse
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent


def titre(p: pathlib.Path) -> str:
    for ligne in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        if ligne.startswith("# "):
            return ligne[2:].strip().replace("|", "—")
    return p.stem.replace("-", " ")


def fiches() -> list[pathlib.Path]:
    return sorted(
        p for p in (RACINE / "reports").glob("*.md")
        if p.name not in ("README.md", "INDEX.md") and not p.n
… [1392 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '78,135p' tools/revue_documentation.py; echo \"---\"; echo \"reports/*.md:\"; ls reports/*.md | wc -l; echo \"reports/*.json:\"; ls reports/*.json | wc -l; echo \"reports md recursive:\"; find reports -name '*.md' | wc -l; echo \"JSON recursive:\"; find reports -name '*.json' | w … [76 caractères tronqués]`

  ```
def est_carte(p: pathlib.Path) -> bool:
    return p.parent.name == "entrees" and p.parent.parent.name == "glossaire"


def docs_vivants():
    return [p for p in (RACINE / "docs").rglob("*.md")
            if "archive" not in p.parts and p.name != "README.md" and not est_carte(p)]


def docs_tous():
    return list((RACINE / "docs").rglob("*.md"))


def rapports():
    return list((RACINE / "reports").glob("*.md"))


def sources_nav():
    """Les fichiers vivants dont les liens comptent pour la navigation (orphelins)."""
    return (docs_vivants() + rapports()
            + [RACINE / "docs/README.md", RACINE / "README.md",
               RACINE / "REPRISE.md", RACINE / "AGENTS.md"])


def sources_propres():
    """Les documents vivants dont on vérifie les libellés et les chemins en code inline."""
    return (docs_vivants()
            + [RACINE / "README.md", RACINE / "REPRISE.md", RACINE / "AGENTS.md"])


def sources_liens():
    """Les fichiers dont les liens doivent résoudre (docs, fiches courantes, racine)."""
    return (docs_tous()
            + [RACINE / "reports/07-mesures-couche-commune.md",
               RACINE / "reports/fiche-nuit-17-10.md",
               RACINE / "
… [547 caractères tronqués]
  ```

- **bash** `{"command": "echo \"docs md excluding archive via find:\"; find docs -name '*.md' -not -path 'docs/archive/*' | wc -l; echo \"docs archive md:\"; find docs/archive -name '*.md' 2>/dev/null | wc -l; echo \"---\"; ls docs; echo \"---\"; head -20 reports/README.md; echo \"...\"; wc -l reports/README.md … [90 caractères tronqués]`

  ```
docs md excluding archive via find:
503
docs archive md:
43
---
agent
archive
implantation
methode
pilotage
produit
README.md
schemas
theorie
---
# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
> jamais en entier. Index exhaustif des fiches : [`INDEX.md`](INDEX.md).

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho : r 0,891 (k=1), 0,593 (k=2), 0,125 (k=4), 0,084 (k=8) ; LoRA k=2 0,791 |
| [`rapport-memoire-contenu.md`](rappor
… [359 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inventaire des documents vivants et recherche des compteurs cités

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re\nR=pathlib.Path('.')\ndef vivants():\n    return sorted(str(p) for p in (R/'docs').rglob('*.md') if 'archive' not in p.parts and p.name!='README.md' and not (p.parent.name=='entrees' and p.parent.parent.name=='glossaire'))\nv=vivants()\nprint(\"docs … [122 caractères tronqués]`

  ```
docs vivants (hors cards): 162
docs/implantation/adaptateurs-i12.md
docs/implantation/banc-lecture.md
docs/implantation/bloc-code.md
docs/implantation/bloc-linguistique.md
docs/implantation/bloc-maths.md
docs/implantation/bloc-tableaux.md
docs/implantation/configuration-nvme-raid-amd.md
docs/implantation/contexte-long.md
docs/implantation/convertisseur.md
docs/implantation/corpus-gele.md
docs/implantation/diehl-cook.md
docs/implantation/document-graph.md
docs/implantation/encodeur-visuel.md
docs/implantation/format-clusters.md
docs/implantation/format-flux.md
docs/implantation/format-liste-h.md
docs/implantation/format-rsn.md
docs/implantation/lecteur-controleur.md
docs/implantation/llm-externe.md
docs/implantation/modele-natif-3-niveaux.md
docs/implantation/moteur-de-pensee.md
docs/implantation/numa-segregation.md
docs/implantation/pipeline-lecture.md
docs/implantation/plan-4-fpga-40g.md
docs/implantation/strategies-fpga.md
docs/implantation/tete-balayage.md
docs/implantation/tokenisation.md
docs/methode/chantier-autonome.md
docs/methode/contexte.md
docs/methode/continuite.md
docs/methode/echantillonnage-vdc.md
docs/methode/illustrations.md
docs/methode/miroir.md
docs/methode/miss
… [5207 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn --include='*.md' -E '\\b(113|50|68|713|128|1157|1160|1162|1635|1638|1640|162|75/76|0,4753|0\\.4753)\\b' docs AGENTS.md reports/README.md 2>/dev/null | grep -v 'docs/archive/' | grep -v 'glossaire/entrees/' | head -120", "description": "Search key counters across living docs"}`

  ```
docs/methode/organisation-du-depot.md:141:**enfreinte l'après-midi** : des fiches ont porté 16:50, 17:55, 18:35, 19:00 alors que l'horloge
docs/pilotage/backlog/R43-bloc-maths.md:42:1. 50 formules parsées et évaluées exactement
docs/pilotage/backlog/R06-tete-relecture.md:4:> **Ligne de roadmap** : R0.4 · **Résultat** : [rapport-r06-relecture.md](../../../reports/rapport-r06-relecture.md) (triple négatif : relire plus ne change rien, 0/249) ; **v2** [rapport-r06-cascade.md](../../../reports/rapport-r06-cascade.md) — la **cascade** span → extractif → modèle : **0,325** contre 0,313 sur les paraphrases, 0,976 sur le lexical, 0,450 au pilote ; +1,2 point pour 9 appels. **v3** [rapport-r06-declencheur.md](../../../reports/rapport-r06-declencheur.md) : signaux sans échelle (couverture 0,906, accord 0,848) ; **v4** [rapport-r06-cascade-confiance.md](../../../reports/rapport-r06-cascade-confiance.md) : **cascade à confiance calibrée = oracle hors échantillon** (0,911 / 0,415). Le verrou est levé. **v5** [rapport-r06-calibration.md](../../../reports/rapport-r06-calibration.md) : **~50 golds** suffisent pour calibrer (0,906 à k=49), les poids appris n'ajoutent rien ; le pilote complété (extr
… [40841 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée de reports/README.md et docs/README.md, vérification du backlog

- **bash** `{"command": "wc -l docs/README.md AGENTS.md reports/README.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md docs/pilotage/manques.md; echo \"---\"; ls tools/verifie*.py; echo \"---\"; python3 tools/verifie_backlog.py 2>&1 | tail -15; echo \"RC=$?\"; echo \"---\"; python3 tools/verifie_en_cours. … [172 caractères tronqués]`

  ```
120 docs/README.md
  108 AGENTS.md
  161 reports/README.md
   99 docs/pilotage/en-cours.md
  152 docs/pilotage/roadmap.md
   81 docs/pilotage/manques.md
  721 total
---
tools/verifie_backlog.py
tools/verifie_contamination.py
tools/verifie_en_cours.py
tools/verifie_etat_a_jour.py
tools/verifie_exemples.py
tools/verifie_journal.py
tools/verifier_bilan.py
tools/verifier_chaine_etat.py
tools/verifier_ci.py
tools/verifier_faq.py
tools/verifier_formats.py
tools/verifier_liens_faq.py
tools/verifier_liens.py
tools/verifier_ocr.py
tools/verifier_parite_native.py
tools/verifier_performance_fix.py
tools/verifier_schema_produit.py
tools/verifier_schemas.py
tools/verifier_v41_engram.py
tools/verifier_v41_mhc.py
tools/verifie_structures_secours.py
---
=== GRAPHE DU BACKLOG ===
  fiches 50 · lignes sans fiche 1 · arêtes dures 68 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
RC=0
---
  en-cours · 1771 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
RC=0
---
  journal · 76 jour(s) · 466 session(s) · 4
… [82 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' reports/README.md", "description": "Read reports README first 100 lines"}`

  ```
# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
> jamais en entier. Index exhaustif des fiches : [`INDEX.md`](INDEX.md).

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho : r 0,891 (k=1), 0,593 (k=2), 0,125 (k=4), 0,084 (k=8) ; LoRA k=2 0,791 |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — mémoire : 0,725/0,156/0,075 à 0,5B (hasard 0,0625), tampon 0,392 ; 3B 0,977/0,281 |
| [`rapport-memoire-s
… [14532 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '101,161p' reports/README.md; echo \"=== words:\"; python3 -c \"from pathlib import Path; print(len(Path('reports/README.md').read_text().split()))\"", "description": "Read reports README remainder and word count"}`

  ```
| [`rapport-native-plafond.md`](rapport-native-plafond.md) | **N2 synthèse** — plafond 2,708, six essais, porte 2,5 |
| [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) | hub des 168 mesures de la couche commune (10 parties) |
| [`fiche-nuit-17-10.md`](fiche-nuit-17-10.md) | synthèse de la nuit du 17–18/10 (couche commune) |
| [`alignement-verne.md`](alignement-verne.md) | alignement phrase à phrase du *Tour du monde*, validé aux ancres |
| [`INDEX.md`](INDEX.md) | index exhaustif généré : une ligne par fiche |

## Les fiches du 17/12

- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (`N1Neural`, repli, 9/61, défaut inchangé) · [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md) (décodage contraint 8/61, négatif) · [`rapport-n1-surface-v2.md`](rapport-n1-surface-v2.md) (corps neutres, miroir 28/64) ; N4.9 [`rapport-n4-9-regles-analogues.md`](rapport-n4-9-regles-analogues.md) (9/20 inédites) ; palier 1 non validé [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`rappor
… [6704 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/README.md", "description": "Read docs README"}`

  ```
# La documentation de Drave — la carte

> **`docs/` dit ce qui reste vrai** (méthode, état, théorie, implantation) ; les **chiffres** sont dans
> [`reports/`](../reports/), le **récit daté** dans [`journal/`](../journal/). Un tableau de mesures dans `docs/`
> **déménage** dans `reports/`.

> **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), la
> [roadmap](pilotage/roadmap.md) § « Lire les identifiants », l'**état** [`pilotage/en-cours.md`](pilotage/en-cours.md).
> **Chargement facultatif** : un document par tâche.

## Méthode — comment on travaille

| document | pour quoi |
|---|---|
| [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
| [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
| [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
| [`methode/rangement.md`](methode/rangement.md) | les dossiers et la revue |
| [`methode/organisation-du-depot.md`](methode/organisation-du-depot.md) | où écrire, nommer, horodater |
| [`methode/portes.md`](methode/portes.md) | lancer les portes, lire le registre |
| [`methode/illustrations.md`](methode/illustrations
… [9862 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des chiffres clés dans les fiches de résultats et compteurs glossaire

- **bash** `{"command": "echo \"entrees cards:\"; ls docs/theorie/glossaire/entrees/*.md 2>/dev/null | wc -l; echo \"README exists:\"; ls docs/produit/README.md docs/pilotage/README.md reports/INDEX.md; echo \"07 parts:\"; ls reports/07/p*.md 2>/dev/null | wc -l; ls reports/07/ | head -15; echo \"---\"; head -3 … [199 caractères tronqués]`

  ```
entrees cards:
336
README exists:
docs/pilotage/README.md
docs/produit/README.md
reports/INDEX.md
07 parts:
10
p10.md
p1.md
p2.md
p3.md
p4.md
p5.md
p6.md
p7.md
p8.md
p9.md
---
> **Fiche de résultats** — ce document est le journal des mesures de la couche commune entrée-sortie
> (168 mesures, 6 erratums, les pièges d'instrument). La **théorie** et l'**état** sont dans
> [`docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md`](../docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md).

# 7. Les modèles alternatifs pour l'entrée et la sortie — vers une couche commune

> **Vocabulaire** : « couche commune » est le **nom historique** de l'**étage entrée-sortie** (voir le
> [glossaire](../docs/theorie/glossaire.md)) ; « couche 1 » désigne, lui, une **couche de neurones**. Les deux ne se
> confondent pas.

> **La question.** Peut-on arriver **plus vite** à une couche d'entrée-sortie **commune**, qui fasse
> **abstraction de la langue** — la langue, le dialecte, le style n'étant plus que des **paramètres** ?
> Cette note examine les familles de solutions, avec pour chacune : ce qu'elle gagne, ce qu'elle coûte, et
> **comment on le mesure**.

![Une couche commune, et la lan
… [1710 caractères tronqués]
  ```

- **bash** `{"command": "for f in reports/rapport-n6-7-ocr-fr.md reports/rapport-n6-7-ocr-brut.md reports/rapport-n6-7-ocr-brut-campagne.md reports/rapport-n6-7-pont-campagne-brut.md reports/rapport-n6-7-ocr-vide-diagnostic.md; do echo \"=== $f\"; grep -n -E '186|76|3 798|3798|11 690|11690|0,4770|0,477|0,1529|0 … [154 caractères tronqués]`

  ```
=== reports/rapport-n6-7-ocr-fr.md
3:> **Statut** : ✅ **mesuré le 2026-12-17** — **campagne OCR française** (186 documents `fra` indexés, **76 contenus uniques**) :
4:> **11 690 observables, 5 576 succès, taux 0,4770** contre un nul de table de **0,1529**, **p 0,0001** (10 000 permutations,
5:> graine 20261203) ; sur les **76 contenus uniques** : **3 894 observables, 0,4848** contre **0,1512** (**p 0,0001**).
9:> **anglais OCR** reprise de l'artefact existant : **1 552 observables, 0,511** contre 0,1499 (p 0,0005).
10:> ⚠️ **Réserve** : le texte brut des 186 documents OCR de la campagne n'est **pas stocké** (seuls `rsn-ocr/` et
12:> approximation. Artéfact V14 français = projection apprise (bruit) ; clés sales réparées, le taux campagne 76
13:> tombe à **0,4076** (p 0,0003) et l'OCR brut à **0,4635** (p 0,0001) — le pont tient, l'ampleur est incertaine.
25:1. **La campagne OCR française** (`work/dossier-vivant/ocr-index.jsonl` : 186 lignes `fra`, 3 798 pages,
26:   76 contenus uniques — 110 copies de catalogues différents). Les textes bruts de cette campagne **ne sont pas
27:   stockés** : `work/dossier-vivant/rsn-ocr/` ne contient que la RSN (atomes V14, degrés — **186/186 valides
… [16001 caractères tronqués]
  ```

- **bash** `{"command": "for f in reports/rapport-a6.2-flux-int6.md reports/rapport-a6.2-int4-robustesse.md reports/rapport-a6.2-int4-robustesse-en2.md reports/rapport-a6.2-flux-quant.md reports/rapport-a6.2-routage-appris.md; do echo \"=== $f\"; grep -n -E '32,4768|32,6182|32,2952|727 920|÷12,8|12,8|51,2|0,43| … [209 caractères tronqués]`

  ```
=== reports/rapport-a6.2-flux-int6.md
1:# A6.2 — flux d'experts quantifié par groupes (int6/int4) : porte ÷10 vs top-2 **ATTEINTE** par int4 G=32
2:- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, ΔNLL +0,00561 [IC95 −0,01636 ; +0,02806], +0,56 %), **≤ seuil qualité 32,618152** (1,01 × 32,2952), flux **727 920 o/jeton** = **÷12,8000** vs top-2 f32 (**9 317 376**) et **÷51,2000** vs dense f32 (**37 269 504**) → **porte qualité ET flux ≤ 931 737,6 : ATTEINTE**.
3:- **Chiffre (int6)** : G=16 PPL 32,2614 / flux 1 164 672 (÷8,00, non) ; G=32 PPL 32,1865 / flux 1 019 088 (÷9,14, non) ; G=64 PPL 32,4714 (qualité oui) / flux **946 320** (÷9,8459, **non** : dépasse 931 737,6 de 14 582,4 o, soit 6,50 bits/param effectifs > 6,4).
4:- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json` → **14,462 s**, JSON strict sans NaN/Inf ; **10 tests verts** : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6 -v` (6,239 s).
6:- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 
… [13388 caractères tronqués]
  ```

- **bash** `{"command": "for f in reports/rapport-n4-11-couverture-regles.md reports/rapport-n4-12-robustesse.md reports/rapport-n4-13-diacritiques.md reports/rapport-n4-14-seed2.md reports/rapport-n4-15-multiseed.md reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-c … [409 caractères tronqués]`

  ```
=== reports/rapport-n4-11-couverture-regles.md
1:# N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus
2:> **Chiffre** : 73/80 exact = 91,25 % et préfixe 73/80 sur E80 (8 règles × 10 mots tenus) ; E160 138/160 (86,25 %) ; témoin mots vus 389/392 (99,23 %).
3:> **Mesure** : `tools/sft_natif.py --init work/nuit-26-11/q28.pt --data work/n4-couverture/corpus_train_couverture.jsonl --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur` puis `work/n4-sft-142m/eval_split.py` greedy 32 o (exact 73/80).
7:> **Porte** : ✅ atteinte (91,25 % ≥ 80 % exact sur E80) ; seuils gelés avant entraînement (`work/n4-couverture/preregistrement.md`, sha256 `ac90f2991c220888b211de95cbe26ba7169c4a3ee05d27361b8a9a3caf7d0822`).
117:| **Global E80** | **73/80 = 91,25 %** | **73/80 = 91,25 %** | 7 échecs, tous sur mots accentués (`forêt`, `désert`, `île`) |
146:- **Porte atteinte** sur ce split par donnée : **73/80 = 91,25 % exact** (≥ 80 % pré-enregistré),
=== reports/rapport-n4-12-robustesse.md
2:> **Chiffre** : bras A (capacité 34 M, 800 pas) **66/80 exact (82,50 %)**, préfixe 66/80 ; bras B (stabilité 142 M, 1 200 pas) **70/80 exact (87,50 %)**, préfixe 70/80 ; sur E80 (80 p
… [10521 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des rapports v14/interlingua et lecture des fichiers de pilotage

- **bash** `{"command": "head -40 reports/rapport-chef-v14-checkpoint.md; echo \"---\"; grep -n -E '43,8|44,12|128 tests|713 tests|1 014' reports/rapport-interlingua-synthese.md docs/pilotage/*.md docs/pilotage/backlog/*.md | head -30; echo \"---\"; grep -rn '43,8\\|44,12' reports docs journal 2>/dev/null | gre … [87 caractères tronqués]`

  ```
# Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé

Date : 2026-12-18 · pièce **N6.6f/v14 pièce 1** · statut : **sous le lexique, non intégré**.

## Verdict

Le chef v14 MLP torch (384→64→14, ReLU, dropout 0,2, arrêt précoce, 5 folds, graine 0) est sérialisé dans un `.npz` compact avec `.meta.json` (sha256, hyperparamètres, scalers, métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement (écart max absolu 1.509e-07 ≤ tolérance 1.0e-05 ; moyenne 8.264e-09 ≤ 1.0e-06) et les métriques par fold et agrégées (égalité exacte après arrondi à 4 décimales).

**Le chef reste sous le lexique et n'est pas intégré** : MRR MLP torch 0,0209 (corr. +0.0878) < lexique 0,0262 (corr. +0.1617), écart MRR 0,0053. Le MLP bat le ridge (0,0183) et le nul (0,0168) mais pas l'instrument lexique.

## Chiffres et dispositif

| lecture | MRR moyen | écart | corr. moyenne |
|---|---:|---:|---:|
| lexique | 0,0262 | 0,0027 | +0.1617 |
| ridge | 0,0183 | 0,0009 | +0.1046 |
| mlp_torch | 0,0209 | 0,0029 | +0.0878 |
| mlp_torch_nul | 0,0168 | 0,0015 | — |

- Dispositif : 2000 paires, features `Z_mots` (384), 5 folds, graine 0, torch 2.15.0+cpu, CPU uniquement.
- Métriq
… [10928 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/pilotage/en-cours.md", "description": "Read en-cours in full (99 lines)"}`

  ```
# En ce moment

**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence, robustesse négative FR/EN2 ; **N4.13–15** 78/80, 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 162 f. / 1 640 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.

## Sessions en cours

### Session `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — Pilotage documentaire et relance *(active)*

- **Id** : `40e0ebff-e131-4bc9-8561-8c483e28d8b8` — [`plan.md`](../../journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/plan.md).
- **Rôle** : pilotage documentaire, simplification / découpage de la roadmap, puis file « jamais en attente » en sous-agents.
- **Plan** : mettre à jour et découper les documents de pilotage, vérifier la cohérence, puis enchaîner des sous-agents légers jusqu'à 17 h.
- **Ambition** : un état court, fiable et reprenable ; des tâc
… [11207 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/pilotage/manques.md; echo \"=== backlog index\"; sed -n '1,100p' docs/pilotage/backlog/index.md", "description": "Read manques and backlog index"}`

  ```
# Registre des manques — état au 18/12/2026

> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas
> encore faire**, par programme, avec la mesure qui l'établit et le lien vers la fiche. **ne pas charger par défaut** : lire le résumé puis la section utile. L'état courant est dans
> [`en-cours.md`](en-cours.md), l'ordre dans [`roadmap.md`](roadmap.md), les contrats dans
> [`backlog/index.md`](backlog/index.md).

> **Note.** Le registre historique **M1–M9 / N1–N5** du 27/10 (moteur, modèle, architecture) a été
> remplacé : plusieurs de ses entrées sont closes ou ont changé de nom depuis (M8 corrigé, M9 livré
> partiellement, N3/N6 mesurés, portes 49 → 113). Il reste lisible dans l'historique git de ce
> fichier ; ci-dessous, seuls les **manques vérifiés au 18/12** sont consignés.

## 1. Moteur (A)

- **A5.4 — ring matériel non établi.** La NIC 2 × 40G est installée (x8 Gen3, NUMA 1, 2/2 liens
  down), la PHY 40G émet, les horloges 125/644 MHz vivent, mais **carrier 0** : le NIC ne verrouille
  pas (modules sans CDR), le diagnostic logiciel ne lit ni ID ni verrou (refclk/calibration),
  **3/4 JTAG** (`1-3.2` HS) et les **DAC/CDR** manquent. M
… [12067 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' docs/pilotage/roadmap.md; echo \"=== PART 2\"; sed -n '101,152p' docs/pilotage/roadmap.md", "description": "Read roadmap in two chunks"}`

  ```
# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — le plan unique

> **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur),
> **I** (interactions) et les lignes **S** (structures), **L** (langue), **D** (données). L'ordre
> se décide par la **valeur** et les **dépendances**, jamais par une date. Ce document est
> l'**index** : les chiffres et le détail vivent dans les fiches `reports/` et les pages de
> programme ; l'**état courant** est [`en-cours.md`](en-cours.md). **Charger** une section ou une
> page de programme, jamais tout le plan.

> **Détail par programme** : [A — moteur](roadmap-a-moteur.md) · [B — intelligence](roadmap-b-intelligence.md) ·
> [N — natif](roadmap-n-natif.md) · [R — lecteur](roadmap-r-lecteur.md) · [I — interactions](programme-i.md).
> **Backlog** : [`backlog/index.md`](backlog/index.md) · [graphe](backlog/dependances.md) ·
> **carte** : [`chantiers-decision.svg`](../schemas/chantiers-decision.svg).
> **Histoire** : [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md) ·
> [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
> [`roadmap-chronique-2026-11-16.md
… [14156 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Script maison de vérification des liens et ancres sur le périmètre

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re, unicodedata\nR=pathlib.Path('.')\nscope=[]\ndef in_scope(p):\n    s=str(p)\n    if s.startswith('docs/archive/'): return False\n    if s.startswith('docs/theorie/glossaire/entrees/'): return False\n    return s.startswith('docs/') or s in ('AGENTS. … [2334 caractères tronqués]`

  ```
fichiers vérifiés: 170
liens locaux: 4277 ancres vérifiées: 70
problèmes: 0
  ```

- **bash** `{"command": "grep -rn --include='*.md' -E '1 ?1(5[0-9]|6[0-9]) (fiche|JSON|f\\.)|1 ?6(3[0-9]|4[0-9]) JSON|16[0-9] doc|11[0-9] porte|112 portes|49 portes|50 fiches|68 arêtes|frontière 3|1 ?868 mots' docs AGENTS.md reports/README.md 2>/dev/null | grep -v 'docs/archive/' | grep -v 'glossaire/entrees/'  … [71 caractères tronqués]`

  ```
docs/pilotage/backlog/index.md:11:> [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **50 fiches** : 20 pour R, 17 pour les lignes
docs/pilotage/backlog/dependances.md:4:> **Relevé du 2026-12-18 : 50 fiches, 1 ligne ouverte sans fiche, 68 arêtes dures, 3 plafonds ;
docs/pilotage/backlog/dependances.md:5:> profondeur 5 ; frontière 3 (`A6.2`, `N2`, `N4`).** La source est `python3 tools/verifie_backlog.py`
docs/pilotage/roadmap.md:145:- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — **50 fiches**,
docs/pilotage/roadmap.md:146:  **68 arêtes dures**, 3 plafonds, **frontière 3** (`A6.2`, `N2`, `N4`).
docs/pilotage/references-non-regression.md:4:> passe complète : **17/12 — 112 portes, 109 vertes, 3 rouges** (`indice` et `melange` tolérées ;
docs/pilotage/references-non-regression.md:5:> `sessions` rouge de circonstance corrigée et rejouée verte). Le disque porte **113 portes**
docs/pilotage/references-non-regression.md:60:- **17/12 (jour, 11 h 36 → 13 h 36)** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et
docs/pilotage/en-cours.md:3:**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 
… [1495 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn --include='*.md' -E '1 160|1 161|1 157|1 635|1 638|1 639|1 640|1 162|1638|1640|1160|1162' docs AGENTS.md reports/README.md 2>/dev/null | grep -v 'docs/archive/' | grep -v 'glossaire/entrees/' | head -60", "description": "Search all fiche/JSON count variants"}`

  ```
docs/pilotage/backlog/A6.2-moe-local.md:14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ; le **flux** est mesuré (16,6 Mo/128 jetons, 5 400 o/bloc/jeton, trace sans effet ; experts 1,097 Go/jeton en RAM ; frontières 3 584 o/jeton) ([rapport-flux-a6.2](../../../reports/rapport-flux-a6.2.md)). **17/12 — flux HC compté** sur le V4.1 local (`DeepSeek-V4.1-Flash-Q2.gguf`, 365,7 Go ; config lue par sonde GGUF + `drave --config`) : 40 couches × 2 raccords × 4 copies × 5 120 cachés = **1 638 400 valeurs f32/jeton (6 553 600 o)**, **838 860 800 o (800 Mio) par passe de 128** en borne basse ; borne haute 3 356 590 080 o (3 201 Mio) ; témoin synthétique et contrôles négatifs (`MODELE_ABSENT`, `SANS_HC`, `HC_REDUIT`, configs incohérentes) ; **7 tests, 0,55 s** ; dérivé sans trace moteur des copies HC, dtype f32 lu dans `model.rs` mais non mesuré ([rapport-a6.2-hc](../../../reports/rapport-a6.2-hc.md), [JSON](../../../reports/a6.2-hc.json)). **18/12 — quantification groupée** : `int4` par groupes de 32 (échelle f32/groupe) à k
… [1934 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn --include='*.md' -E 'vagues? 1[–-][0-9]+|713 tests|701 tests|128 tests|124 tests|porte-interlingua|43,8|44,12' docs AGENTS.md reports/README.md 2>/dev/null | grep -v 'docs/archive/' | grep -v 'glossaire/entrees/' | head -60", "description": "Search interlingua counts and timing … [3 caractères tronqués]`

  ```
docs/pilotage/backlog/I13-interlingua-semantique.md:24:| **coût** | CPU seul, numpy/PyTorch optionnel ; porte `porte-interlingua` ≈ 44 s (128 tests) ; pas de réseau/GPU |
docs/pilotage/backlog/I13-interlingua-semantique.md:27:## Ce qui est mesuré (vagues 1–6, 17/12)
docs/pilotage/backlog/I13-interlingua-semantique.md:44:- **Parcours intégral** : 6 étapes C1→C6, 13/13 refus (3 tests) ; **porte `porte-interlingua`**
docs/pilotage/backlog/I13-interlingua-semantique.md:49:1. `bash tools/porte-interlingua.sh` : verte (8 modules de tests, 6 formats, 12 actions/3
docs/pilotage/backlog/I13-interlingua-semantique.md:79:1. ✅ vagues 1–6 : C1, C2, C3, C4, C5, C6 + parcours + porte + audit propriétés + corrections A1–A3 ;
docs/pilotage/backlog/I13-interlingua-semantique.md:82:4. ✅ vague 9 : gold de référence T15/B13 non humain (1 014 items, humain=false, protocole) + I13 mesurée ; porte 124 tests ; 701 tests interaction ; limites nommées : gold humain T15/B13, ACME, HSM/révocation, tête native dans le binaire DRVM, qualité du décodeur appris ;
docs/pilotage/backlog/I13-interlingua-semantique.md:83:5. ✅ vague 10 (18/12) : A6.2 routage appris **÷2** vs top-2 / **÷8** vs dense (PPL 32,30 vs 35,99 
… [8410 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des pages roadmap par programme et du backlog tail

- **bash** `{"command": "wc -l docs/pilotage/roadmap-*.md docs/pilotage/programme-*.md docs/pilotage/backlog/index.md docs/pilotage/backlog/dependances.md docs/pilotage/backlog/I13-interlingua-semantique.md docs/pilotage/backlog/N4-usage-sft.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/interlingua-6 … [119 caractères tronqués]`

  ```
32 docs/pilotage/roadmap-a-moteur.md
    41 docs/pilotage/roadmap-b-intelligence.md
    40 docs/pilotage/roadmap-n-natif.md
   120 docs/pilotage/roadmap-r-lecteur.md
   128 docs/pilotage/programme-i.md
   353 docs/pilotage/programme-r.md
   159 docs/pilotage/backlog/index.md
    81 docs/pilotage/backlog/dependances.md
    95 docs/pilotage/backlog/I13-interlingua-semantique.md
    38 docs/pilotage/backlog/N4-usage-sft.md
    31 docs/pilotage/backlog/A6.2-moe-local.md
   110 docs/pilotage/interlingua-6-chantiers.md
  1228 total
---
# Roadmap — programme A, le moteur (la drave, les flux)

> **Résumé.** Le moteur est **mature** : A1–A8 ont leurs mesures. Les lignes ouvertes sont **A3.4**
> (Colab bloqué), **A5.4** (ring matériel, 3/4 JTAG, carrier 0, DAC/CDR) et **A6.2** (flux et
> routage appris mesurés jusqu'à ÷2 ; porte ÷10 non atteinte, 30B non relancé). **A8.3e** est fait
> mais la règle reste opt-in. **Charger** pour une tâche A ; l'état courant est dans
> [`en-cours.md`](en-cours.md), l'index du plan dans [`roadmap.md`](roadmap.md).

## Programme A — Le moteur (la drave, les flux)

Le moteur est **mature** : les six axes de la vision ont leurs mesures. Les lignes restantes sont

… [5569 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/pilotage/roadmap-b-intelligence.md; echo \"=== R\"; cat docs/pilotage/roadmap-r-lecteur.md", "description": "Read roadmap B and R"}`

  ```
# Roadmap — programme B, l'intelligence (les deux étages)

> **Résumé.** L'étage 1 (langue) et l'étage 2 (pensée) sont mesurés avec leurs négatifs. Les lignes
> ouvertes sont **B1.5** (corpus humain, bloquée), **B10.3** (décodeur/encodeur sous le plancher
> chrF) et **B13** (gold de pensée T15 absent, T132/T133 2/5) ; **B12.10, B10.2bis, B11.10** sont
> closes. **Charger** pour une tâche B ; l'état courant est dans [`en-cours.md`](en-cours.md),
> l'index du plan dans [`roadmap.md`](roadmap.md).

## Programme B — L'intelligence (les deux étages)

L'étage 1 (langue) est mesuré ; l'étage 2 (pensée) est mesuré dans ses opérations, avec des
négatifs nommés. Les lignes ouvertes sont **B10.3** (décodeur) et **B13** (**gold de pensée** à
définir, T15) ; **B12.10** et **B10.2bis** sont **closes** (négatif) ; **B1.5** est bloquée par le
corpus. Détail philosophique : [`vision.md`](../theorie/vision.md) · [`protocole-semantique.md`](../theorie/protocole-semantique.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **B1** | l'entrée-sortie linguistique : juge, [chrF](../theorie/glossaire/entrees/chrf.md), registres, 24 langues, dialogue | ✅ | **B1.5 bloquée** (aucun corpus pa
… [15957 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,100p' docs/pilotage/roadmap-n-natif.md; echo \"=== PART 2\"; sed -n '101,180p' docs/pilotage/roadmap-n-natif.md; echo \"=== dependances\"; cat docs/pilotage/backlog/dependances.md", "description": "Read roadmap N and dependencies"}`

  ```
# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)

> **Résumé.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base
> (GGUF, Qwen3-MoE, le modèle monolithique) par un format (**DRVM**) et un modèle (`drave-n0`)
> conçus pour Drave. **N6.6f** preuve Python+Rust **42/42** et **N6.7** OCR FR 0,477 (campagne brute 75/76, pont 0,4753 ; **N6.7 clos**) sont mesurés ;
> restent **N1 neural** (13/61, F1 0,474 ; seuil non atteint), **N2** (porte propre 2,6835 ; palier 1
> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 pièces 1–4 (non intégré) et **N6.7** clos (brut 75/76, refus PDF vectoriel non textuel) ;
> **N5 est gelé**. **Charger** pour une tâche N ; l'état courant est dans [`en-cours.md`](en-cours.md).

## Programme N — Le natif (DRVM, `drave-n0`, distillation)

**Repartir à neuf, pas à zéro.** Détail historique : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
plan : [`natif-plan.md`](natif-plan.md) · théorie : [`trois-mondes.md`](../theorie/trois-mondes.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifes
… [13908 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '95,140p' docs/pilotage/backlog/index.md; echo \"=== A6.2 fiche\"; cat docs/pilotage/backlog/A6.2-moe-local.md; echo \"=== I13 fiche\"; sed -n '1,100p' docs/pilotage/backlog/I13-interlingua-semantique.md", "description": "Read backlog index tail and key fiches"}`

  ```
| A8.3 | [Passer la règle place+perte par défaut](A8.3-defaut.md) | mesurée | P3 | A8.0 | A8.3 |

## Le programme I (interactions, formats, actions)

**13 fiches.** La charte est [`../programme-i.md`](../programme-i.md), le plan détaillé
[`../plan-interactions.md`](../plan-interactions.md), la théorie
[`../../theorie/interactions-modules.md`](../../theorie/interactions-modules.md). Le programme I étend
la neutralité de la langue aux formats de présentation, aux actions et à l'interaction ; il ne
remplace ni A, ni B, ni N, ni R.

| id | fiche | statut | prio | dépend de | ligne |
|---|---|---|---|---|---|
| I01 | [Contrat `BlocFormat` et registre des formats](I01-formats.md) | mesurée | P0 | — | I0.1 |
| I02 | [`RSN-action`, capacités et codecs d'action](I02-actions.md) | mesurée | P0 | — | I0.2 |
| I03 | [Protocole d'interaction : état, tours, clarification](I03-interaction.md) | mesurée | P0 | I02 | I0.3 |
| I04 | [Exécuteur d'actions : permissions, effets, audit](I04-executeur.md) | mesurée | P1 | I02, I03 | I1.2 |
| I05 | [Manifeste de module, domaine `D` et routage](I05-modules.md) | mesurée | P1 | I01, I02 | I0.4 |
| I06 | [Socle sémantique neutre (Panini-FS)](I06-socle-semant
… [14730 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des valeurs divergentes dans les rapports sources

- **bash** `{"command": "grep -rn -E '400 hasards|500 hasards|0,6130|0,7574|0,9415|0,7539|0,9440|0,7606' reports/rapport-sonde-atomes-3b.md reports/rapport-tagger-*.md reports/rapport-pragmatique*.md reports/README.md docs/pilotage/roadmap*.md docs/pilotage/chantiers.md docs/pilotage/en-cours.md 2>/dev/null | h … [137 caractères tronqués]`

  ```
reports/README.md:21:| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — **7 dhātu** dans `z` (R² +0,239, p 0,001, L30) ; table 14→7 bat 500 hasards dès L12 ; 14 atomes partiels |
docs/pilotage/roadmap-b-intelligence.md:30:| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **183/183 portes** T0–T178 (6 S fixés ; T132/T133 2/5) ; state store v0, AC-3/alpha-bêta, DRVF `thought`, banc anytime, opérateurs hétérogènes ; **gold neuronal** POS **0,9415**, cascade **0,6130/0,7574/1,0**, gold réel 432 **0,9065/0,4598/0,5633/0,9954** ; pragmatique 130 **1,0/1,0/0,9846/0,9769** ; attachement v2 exact **0,9448**, top-k **0,9724** ; cibles 1 863 segments, couverture 0,1283 ; fenêtre solvable (BFS 228) mais non discriminante ; politique DRVM/native mesurée | **le gold de pensée** (à définir, T15) ; **T132/T133** (2/5) |
docs/pilotage/roadmap.md:54:| **[B — l'intelligence](roadmap-b-intelligence.md)** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5 bloquée** (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; décodeur sous le plancher chrF, **B10.3 bloqué** p
… [10710 caractères tronqués]
  ```

- **bash** `{"command": "echo \"=== preuve-rust\"; head -15 reports/rapport-rsn-preuve-rust.md; echo \"=== preuve\"; head -10 reports/rapport-rsn-preuve.md; echo \"=== interlingua json\"; ls reports/interlingua* 2>/dev/null; grep -o '\"[^\"]*duree[^\"]*\"[^,}]*' reports/interlingua-*.json 2>/dev/null | head -20 … [115 caractères tronqués]`

  ```
=== preuve-rust
# N6.6f suite — le noyau CIC porté en Rust : le bloc `preuve` exécuté par `drave-core`

> **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
> **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Rust** —
> le noyau CIC-lite de `tools/verificateur_cic.py` est porté dans `drave-core/src/cic.rs`
> (format de de Bruijn canonique, portée, noyau bidirectionnel, conversion, corpus d'or
> embarqué) et branché dans `rsn_blocs.rs` / `main.rs` (`--rsn-preuve`,
> `--rsn-entree --rsn-blocs preuve`, composition `identite,flou,preuve`). **Parité
> Python↔Rust** : **42/42** entrées du corpus (verdict, code, JSON `preuve`, trace,
> rejeux identiques), **36/36** preuves altérées rejetées (parité de code et de trace),
> **6/6** refus typés du contrat, **12/12** refus du codec RSN dans le bloc, **3/3**
> compositions sur les articles DUDH 1–3 (document canonique **identique octet pour
> octet** à Python et **inchangé** par `preuve`, verdict `accepte`, `rsn_sha256` lié).
> `RSN_PREUVE_RUST` n'est plus émis ni présent dans le source. **22/22 contrôles** dans
> [`rsn-preuve-rust.json`](rsn-preuve-rust.json).
=== preuve
# N6.6f — le bloc `p
… [2733 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,12p' docs/pilotage/en-cours.md | cat -A | head -5; echo \"---\"; sed -n '15,60p' docs/pilotage/natif-plan.md; echo \"--- N4 fiche\"; cat docs/pilotage/backlog/N4-usage-sft.md", "description": "Check en-cours bold, natif criteria, N4 fiche"}`

  ```
# En ce moment$
$
**Mis M-CM-  jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de rM-CM-)fM-CM-)rence, robustesse nM-CM-)gative FR/EN2 ; **N4.13M-bM-^@M-^S15** 78/80, 5 seeds 75,00 M-BM-1 2,55 ; **v14** piM-CM-(ces 1M-bM-^@M-^S4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 162 f. / 1 640 JSON**)**$
$
> **M-CM-^Itat courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).$
---

| palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
|---|---|---|---|---|---|
| **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 strict, V14 ≥ 0,50, aucune boucle (12/16 o), ≥ 4/5 GV, ciment ≥ 0,40 ; ≥ 2/3 graines — **q28 PASSE 2/3** | des phrases |
| **2 — le produit** | **300–600 M** | **10–20 Go** | **~2–4 semaines GPU** | **une phrase sur deux sans faute** (le juge : notre analyseur) | de la prose courte |
| **3 — le service** | 1–3 Md | 20–60 Go | de
… [7911 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn --include='*.md' -E 'int4|int6|32,4768|727 920|0,4753|75/76|v14|pièce [1-4]|N4\\.1[1-5]|50/68/3|1 868|43,8|44,12|0,4770|186 docs' docs AGENTS.md 2>/dev/null | grep -v 'docs/archive/' | grep -v 'glossaire/entrees/' | grep -vE 'roadmap-(a|b|n|r)-|en-cours|manques|references-non-r … [124 caractères tronqués]`

  ```
docs/pilotage/backlog/A6.2-moe-local.md:14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ;
docs/pilotage/backlog/A6.2-moe-local.md:26:**18/12 — routage appris avec le flux** : sur `base-propre.drvm` + `corpus_en_val.txt`, politique softmax linéaire par bloc (état routeur+position 225 dims) : fidélité top-1 **0,993** / top-2 **0,996** ; au budget k=1
docs/pilotage/backlog/N4-usage-sft.md:20:**N4.11 (18/12)** : split **par donnée** (8 règles couvertes au train, 10 mots tenus exclus) : **73/80 exact (91,25 %)** sur E80, E160 138/160 (86,25 %), témoin vus 389/392 (99,23 %) ; contrôles négatifs : base 0/80, al
docs/pilotage/backlog/N4-usage-sft.md:33:**N4.11 (18/12)** : la couverture des 8 règles + split par données (mots tenus) passe la porte **73/80 exact (91,25 %)** ; les contrôles négatifs échouent comme pré-enregistré ; le zéro-shot de règle inédite reste **0/2
docs/pilotage/utilisation.md:73:un artefact pré-enregistrable (`reports/pont-dhatu-v14-table.json`, option `--table`).
docs/pilotage/utilisation.md:107:| **
… [7163 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des renvois périmés et des incohérences dans le backlog

- **bash** `{"command": "grep -rn -E 'Fiche de résultat attendue|à créer dans|N6\\.7|N6\\.6f|A6\\.2|I13|N4\\.1[0-5]|v14.*pièce|N4.*attendu|statut.*attendu' docs/pilotage/backlog/*.md | cut -c1-300 | head -80", "description": "Search backlog for stale result headers and references"}`

  ```
docs/pilotage/backlog/A3.4-colab.md:4:> **Ligne de roadmap** : A3.4 · **Fiche de résultat attendue** : rapport-a34-colab.md (à créer dans `reports/`)
docs/pilotage/backlog/A5.4-fpga.md:5:> **Ligne de roadmap** : A5.4 · **Fiche de résultat attendue** : rapport-a54-fpga.md (à créer dans `reports/`)
docs/pilotage/backlog/A5.4-fpga.md:100:  les identités RSN, la trace A6.2) ; les noyaux **K1/K2** à l'ingestion.
docs/pilotage/backlog/A6.2-moe-local.md:1:# A6.2 — Routage MoE appris (MoE local)
docs/pilotage/backlog/A6.2-moe-local.md:4:> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport
docs/pilotage/backlog/A6.2-moe-local.md:14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ; le **flux** est mesuré (16,6 Mo/128 jet
docs/pilotage/backlog/B10.3-raisonnement-z.md:4:> **Ligne de roadmap** : B10.3 · **Fiche de résultat atte
… [5009 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn -E '0,6130|0,7574|0,9415|0,7539|0,9440|0,7606' reports/*.md | cut -c1-240 | head -30", "description": "Locate source of cascade metrics"}`

  ```
reports/INDEX.md:744:| [rapport-pensee-cascade-vrai-modele.md](rapport-pensee-cascade-vrai-modele.md) | B13 — la cascade complète avec le vrai modèle : POS 0,9415 / syntagmes 0,6130 / tête 0,7574 / acte 1,0 sur 180 phrases |
reports/INDEX.md:781:| [rapport-pensee-gold-cascade.md](rapport-pensee-gold-cascade.md) | B13 — la cascade complète : POS 0,9415, syntagmes 0,7539, acte 1,0 |
reports/INDEX.md:790:| [rapport-pensee-gold-syntagmes.md](rapport-pensee-gold-syntagmes.md) | B13 — les syntagmes neuronaux : BIO, tête 0,7606, et la politique de fusion |
reports/rapport-coordination-r.md:272:  l'interdit comme serveur local. Le 0,9440 du 180 n'est pas comparable au 612.
reports/rapport-coordination-r.md:380:  serveur local. Le 0,9440 du 180 reste un chiffre historique, pas un concurrent mesuré ici.
reports/rapport-etat-r.md:15:> (POS **0,8483**, cascade **0,9440**) et **API DeepSeek sur 432 phrases réelles** (POS
reports/rapport-etat-r.md:19:> aujourd'hui), **pas +9,4** (0,9440 − 0,8500) : ce serait comparer deux corpus. Enfin, **R2.1
reports/rapport-etat-r.md:260:| **7B local** (Qwen2.5-7B-Instruct Q4_K_M, `llama-server` b11017, **CPU** `-ngl 0`) | `gold.json` **20 réelles** (14 fr / 6
… [3230 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib,re\nR=pathlib.Path('.')\nfiles=[p for p in R.rglob('*.md') if (str(p).startswith('docs/') and 'docs/archive/' not in str(p)) or str(p) in ('AGENTS.md','reports/README.md','reports/INDEX.md')]\nprint('scope files',len(files))\nfor p in files:\n    txt=p. … [725 caractères tronqués]`

  ```
si DRVM devient un second GGUF, on a échoué ; le critère est **un bloc
BOLD_ODD docs/theorie/architecture-native.md 121   lisible seul**.
BOLD_ODD docs/theorie/architecture-native.md 129 **On ne cherche plus à faire entrer Drave dans un format et une architecture qui ne sont pas les
BOLD_ODD docs/theorie/architecture-native.md 131 entraîne le modèle qui va avec.**
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 4 > qu'elle peut étiqueter, du mot au document, en plusieurs langues, et ce qu'elle **retire au
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 5 > réseau de neurones**. Elle ne remplace pas une mesure : elle fixe les niveaux, la cascade, le
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 22    où l'heuristique hésite. C'est la différence entre un **étiqueteur** et un **générateur de
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 23    candidats** — et c'est exactement le contrat de la coloration.
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 24 3. **Le gain se mesure, il ne se proclame pas.** La cascade paie si la **couverture × la
BOLD_ODD docs/theorie/pre-traitement-linguistique.md 25    précision** des étiquettes acceptées dépasse le coût de l
… [48731 caractères tronqués]
  ```

- **bash** `{"command": "head -20 reports/rapport-pont-dhatu-v14-fr.md; echo \"---\"; grep -n -E '0,4671|0,1557|0,0012|0,3539' reports/rapport-pont-dhatu-v14-fr.md | head; echo \"--- report titles recent\"; head -5 reports/rapport-n4-9-regles-analogues.md reports/rapport-n4-10-split-regles.md 2>/dev/null; echo  … [138 caractères tronqués]`

  ```
# Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7)

> **Statut** : ✅ **mesuré le 2026-12-03** — **319 observables, 149 succès, taux 0,4671** contre un nul de table de **0,1557**, **p 0,0012** (10 000 permutations,
> graine 20261203) ; atomes mélangés 0,1860 (p 0,0001), listes mélangées 0,1596 (p 0,0001). ⚠️ **Réserve** : 17,4 % des clés de l'artefact sont sales ; réparées, le
> taux des mots de contenu tombe à **0,3539** (p 0,0175) — le pont tient, l'ampleur est incertaine. L'UDHR seul n'est pas significatif au contrôle de table (25 obs, p 0,0838).
> **Dispositif** : [`tools/dhatu_v14_fr.py`](../tools/dhatu_v14_fr.py), qui importe `MAPPING`, `FRANCAIS`, `permuter`, `melanger_atomes`, `normaliser` de
> [`dhatu_v14.py`](../tools/dhatu_v14.py) (non modifié) ; artefact [`lexique-v14-30k.npz`](lexique-v14-30k.npz) (sha256 `aaa505f7…`) ; 3 textes ; graine
> **20261203**. **JSON** : [`pont-dhatu-v14-fr.json`](pont-dhatu-v14-fr.json) (sha256 `665be38d…`, deux exécutions identiques bit à bit). **Roadmap** : **N6.7**.

## 1. Dispositif

**L'artefact.** 22 999 mots, vecteurs V14 de 14 dimensions (float16), ridge sur paires OpenSubtitles en-fr ; corrélat
… [3835 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des renvois de fiches du backlog vers les rapports existants

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib,re\nR=pathlib.Path('.')\nrep={p.name for p in (R/'reports').glob('*.md')}\nfor f in sorted((R/'docs/pilotage/backlog').glob('*.md')):\n    t=f.read_text(encoding='utf-8')\n    m=re.search(r'Fiche de résultat attendue\\*\\*\\s*:\\s*([`\\[]?)([^\\s`\\])]+ … [871 caractères tronqués]`

  ```
A3.4-colab.md | statut: bloquée | cible: rapport-a34-colab.md existe: False | simil: []
A5.4-fpga.md | statut: bloquée | cible: rapport-a54-fpga.md existe: False | simil: []
B1.5-prose-scientifique.md | statut: bloquée | cible: rapport-b15-prose-scientifique.md existe: False | simil: []
B10.3-raisonnement-z.md | statut: bloquée | cible: rapport-b103-raisonnement-z.md existe: False | simil: []
N4-usage-sft.md | statut: partiel | cible: rapport-n4-usage.md existe: False | simil: ['rapport-n4-10-split-regles.md', 'rapport-n4-11-couverture-regles.md', 'rapport-n4-12-robustesse.md', 'rapport-n4-13-diacritiques.md', 'rapport-n4-14-seed2.md', 'rapport-n4-15-multiseed.md', 'rapport-n4-9-regles-analogues.md', 'rapport-n4-9-terminateur.md']
R11-contexte-hierarchique.md | statut: spécifiée | cible: rapport-r11-contexte-hierarchique.md existe: False | simil: []
R12-curriculum-contexte.md | statut: spécifiée | cible: rapport-r12-curriculum-contexte.md existe: False | simil: []
R21-memoire-travail-gist.md | statut: spécifiée | cible: rapport-r21-memoire-gist.md existe: False | simil: ['rapport-r21-gist.md']
R22-memoire-episodique.md | statut: spécifiée | cible: rapport-r22-memoire-episodique.md 
… [4723 caractères tronqués]
  ```

- **bash** `{"command": "ls reports | grep -E '^rapport-(r21|r44|r11|r12|r22|r31|r32|r51|r52|a34|a54|b10|b15|n4)' | sort; echo \"---\"; grep -n -E 'rapport-r21|gist' docs/pilotage/backlog/R21-memoire-travail-gist.md | head; echo \"---\"; grep -n -E 'rapport-ocr|rapport-r44|r44' docs/pilotage/backlog/R44-encodeu … [77 caractères tronqués]`

  ```
rapport-b102bis-capacite.md
rapport-b102bis-corpus-jw.md
rapport-b102bis-decodeur.md
rapport-b10-contraste.md
rapport-b10-decodeur-mots.md
rapport-b10-mots-jw.md
rapport-n4-10-split-regles.md
rapport-n4-11-couverture-regles.md
rapport-n4-12-robustesse.md
rapport-n4-13-diacritiques.md
rapport-n4-14-seed2.md
rapport-n4-15-multiseed.md
rapport-n4-9-regles-analogues.md
rapport-n4-9-terminateur.md
rapport-n4-consignes-142m.md
rapport-n4-dessin-b.md
rapport-n4-porte-execution.md
rapport-r21-gist.md
rapport-r44-ocr-pilote.md
rapport-r44-scans.md
---
1:# R21 — Mémoire de travail et gist
4:> **Ligne de roadmap** : R2.1 · **Fiche de résultat attendue** : rapport-r21-memoire-gist.md (à créer dans `reports/`)
6:> **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [closed-book](../../theorie/glossaire/entrees/closed-book.md) · [span](../../theorie/glossaire/entrees/span.md).
10:Sans gist, le modèle ne comprend pas un document en plusieurs sections. N5 est négatif : le réseau ne retient pas le signal à 8 pas, mais le tampon gelé lit +0,879. Il faut donc commencer par le tampon, pas par un entraînement de mémoire.
17:| **sortie** | un gist : résumé, entités, faits, dates, citations
… [944 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,108p' AGENTS.md", "description": "Read AGENTS full (108 lines, in chunks)"}`

  ```
# Directives de l'agent — Drave

> **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).

## 1. La vision (l'essentiel)

**Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

Né du besoin de faire tourner des modèles **de types différents** sur des machines **limitées**, de les
**combiner**, de les **décomposer
… [8483 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle des plans datés et du README de pilotage

- **bash** `{"command": "head -25 docs/pilotage/README.md; echo \"=== wc\"; wc -l docs/pilotage/README.md docs/pilotage/natif-plan.md docs/pilotage/plan-interactions.md docs/pilotage/chantiers.md; echo \"=== natif-plan tail\"; sed -n '205,245p' docs/pilotage/natif-plan.md; echo \"=== natif-plan head\"; sed -n ' … [100 caractères tronqués]`

  ```
# Le dossier pilotage — carte et ordre de lecture

> **Ce que ce dossier est.** Le **pilotage** du projet : l'état courant, l'ordre des chantiers,
> le plan de travail multi-sessions, les relations entre chantiers, les contrats du backlog, les
> manques et les références de non-régression. **Ce n'est pas** la documentation de conception
> (celle-ci est dans `docs/theorie/`, `docs/implantation/`, `docs/methode/`) ni les résultats
> (`reports/`) ni le récit (`journal/`).
>
> **Machine** : une seule ; plusieurs sessions travaillent en parallèle sur le même arbre de
> travail. Les territoires et la surveillance sont dans [`plan-travail.md`](plan-travail.md) ; le
> registre des ressources machine (GPU, CPU, RAM, IO) et son protocole sont au **§ 10** du même
> plan, outillé par `tools/ressources.py`.

## L'ordre de lecture

| ordre | document | ce qu'il répond | quand le lire |
|---|---|---|---|
| 1 | [`en-cours.md`](en-cours.md) | que se passe-t-il **maintenant** ? | au début de chaque session |
| 2 | [`roadmap.md`](roadmap.md) | dans quel **ordre** et avec quel état ? (index du plan) | pour choisir la tâche |
| 3 | [`roadmap-a-moteur.md`](roadmap-a-moteur.md) · [`roadmap-b-intelligence
… [4799 caractères tronqués]
  ```

- **bash** `{"command": "grep -n -E '^>.*(daté|Date|Mis à jour|État au|dernière)' docs/pilotage/*.md | cut -c1-200; echo \"---\"; grep -rn -E 'passe complète|112 portes|113 portes|1 162|1640|162 doc' docs/pilotage/*.md docs/methode/*.md docs/theorie/*.md AGENTS.md 2>/dev/null | cut -c1-220 | head -30", "descrip … [49 caractères tronqués]`

  ```
docs/pilotage/chantiers.md:4:> 48 dernières heures ont déplacé, l'inventaire élargi (A, B, N, R, **S**, **L**, **D**, B13),
docs/pilotage/chantiers.md:10:> **Document daté — dernière vérification : 2026-11-02. Résumé —** la vue d'ensemble des chantiers au
docs/pilotage/interlingua-6-chantiers.md:8:> **Date** : 2026-12-17 · **Goal** : `goal-74fb00cd-589e-4282-a4b9-9f6bcbc8dac7` (rounds 1 000)
docs/pilotage/manques.md:3:> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas
docs/pilotage/plan-interactions.md:5:> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-18 : planification détaillée v3 (I09 et I12 clos le 17/12 ; I13 Interlingua mesuré les 17–18/12 — v
docs/pilotage/plan-travail.md:9:> **Document daté — dernière vérification : 2026-11-02. Résumé —** le plan multi-sessions au 02/11 :
docs/pilotage/programme-i.md:4:> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-18 : I01–I13 mesurés/clos —
docs/pilotage/programme-r.md:4:> lois, ce qui tient et ce qui ne tient pas, ses dépendances et sa prochaine action. **État au
docs/pilotage/semaine-autonome.md:11:> **Document daté — dernière vérification : 2026-11-14.
… [4502 caractères tronqués]
  ```

- **bash** `{"command": "cat docs/pilotage/references-non-regression.md", "description": "Read references non-regression (out of edit scope)"}`

  ```
# Références de non-régression

> **Résumé.** Les **rouges tolérées**, les **repères stables** et où lire les chiffres. Dernière
> passe complète : **17/12 — 112 portes, 109 vertes, 3 rouges** (`indice` et `melange` tolérées ;
> `sessions` rouge de circonstance corrigée et rejouée verte). Le disque porte **113 portes**
> depuis l'ajout de `porte-interlingua` (128 tests, verte isolément le 18/12) ; la passe complète
> du 18/12 est la prochaine étape. **Charger** dès qu'une porte est rouge ; l'état courant est dans
> [`en-cours.md`](en-cours.md).

## 1. Ce qui se vérifie en une commande

| quoi | commande | attendu |
|---|---|---|
| tests unitaires | `cargo test --release` (dans `drave-core/`) | zéro échec ; le compte est dans la sortie |
| toutes les portes | `bash tools/toutes-les-portes.sh` | le nombre de portes est celui du disque (`ls tools/porte-*.sh`) ; voir la dernière passe ci-dessus |
| une porte | `bash tools/porte-<nom>.sh` | sa dernière ligne dit ce qu'elle verrouille |

**Ne jamais lire un verdict à travers un tube** : le registre est la source
(`awk '$1 ~ /^porte-/ && $2' "$JOURNAUX/registre.txt"`), pas les marqueurs `✅`/`❌` du source.

## 2. Les rouges tolérées

| por
… [3216 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' docs/pilotage/programme-i.md", "description": "Read programme-i first part"}`

  ```
# Le programme I — les interactions, les formats et les actions

> **Charte de programme.** Ce document dit ce qu'est **I**, pourquoi il existe, ses phases I0–I5,
> ses lois, ses dépendances et sa prochaine action. **État au 2026-12-18 : I01–I13 mesurés/clos —
> I09 clos par le négatif (le classique reste) ; I12 clos (FUSE noyau, OntoWave-vue, comptes,
> mTLS/CRL, file, verrou) ; I13 Interlingua mesuré (6 chantiers, vagues 1–10, 713 tests, porte
> 128 tests).**
> La théorie est [`interactions-modules.md`](../theorie/interactions-modules.md), le plan détaillé
> [`plan-interactions.md`](plan-interactions.md), les contrats
> [`backlog/index.md`](backlog/index.md) § programme I, l'ordre dans
> [`roadmap.md`](roadmap.md). Cette page ne remplace ni la roadmap ni les fiches.
>
> **Ce que I n'est pas.** Ni un nouveau modèle monolithique, ni un projet de compression, ni un
> remplacement de A/B/N/R. C'est le **système de modules** qui étend la neutralité déjà acquise
> pour les **langues** aux **formats de présentation**, aux **actions** et à l'**interaction**.
> Drave reste l'hôte : les modules Panini (noyau, NIPADA, Panini-FS) s'exécutent **dans** Drave
> ([`ECOSYSTEME.md`](../../../Panin
… [8190 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'état daté dans natif-plan et des budgеts restants

- **bash** `{"command": "grep -n -E '^## |^### |État au|17/12|18/12|Dernière' docs/pilotage/natif-plan.md docs/pilotage/plan-interactions.md | head -40; echo \"---\"; sed -n '155,212p' docs/pilotage/natif-plan.md", "description": "Inspect natif-plan dated sections"}`

  ```
docs/pilotage/natif-plan.md:9:## 1. Le diagnostic, en une ligne
docs/pilotage/natif-plan.md:14:## 2. Les paliers
docs/pilotage/natif-plan.md:29:## 6 bis. Le critère du palier 1, réécrit (v2, pré-enregistré le 14/12)
docs/pilotage/natif-plan.md:54:## 3. L'ordre des chantiers
docs/pilotage/natif-plan.md:70:## 4. Ce qui ne dépend pas du modèle (et qu'on peut faire maintenant)
docs/pilotage/natif-plan.md:78:## 5. Les risques
docs/pilotage/natif-plan.md:87:## 6 ter. Le critère du palier 1, v3 (pré-enregistré le 15/12)
docs/pilotage/natif-plan.md:115:## 6. La règle du jeu
docs/pilotage/natif-plan.md:122:## 6. La file de travail, par coût (2026-11-23)
docs/pilotage/natif-plan.md:151:## 7. Résultat du 15/12 — le modèle natif à trois niveaux fonctionnel
docs/pilotage/natif-plan.md:164:## 8. Résultat de la nuit 15→16/12 — N1 neural q28
docs/pilotage/natif-plan.md:176:## 9. Résultat du 16/12 — N1 neural sur texte naturel
docs/pilotage/natif-plan.md:188:## 10. Résultat du 17/12 — N1 naturel 10×, N4 analogies, N6.6f preuve, N2 re-pin/v4, N6.7 OCR
docs/pilotage/plan-interactions.md:5:> **coexistence** avec la session `5bfd42e1`. **État au 2026-12-18 : planification détaillée v3 (I09 et I12 clos 
… [8233 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nfor f in ['docs/README.md','reports/README.md','AGENTS.md','docs/pilotage/en-cours.md','docs/pilotage/roadmap.md','docs/pilotage/natif-plan.md','docs/pilotage/backlog/N4-usage-sft.md','docs/pilotage/backlog/A6.2-moe-local.md','docs/pilotage/b … [315 caractères tronqués]`

  ```
980 docs/README.md
2788 reports/README.md
1178 AGENTS.md
1771 docs/pilotage/en-cours.md
2344 docs/pilotage/roadmap.md
2879 docs/pilotage/natif-plan.md
774 docs/pilotage/backlog/N4-usage-sft.md
725 docs/pilotage/backlog/A6.2-moe-local.md
383 docs/pilotage/backlog/R21-memoire-travail-gist.md
682 docs/pilotage/backlog/R44-encodeur-visuel.md
---
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    3592    354   T1   4000  docs/pilotage/programme-r.md
    3498    334   T1   3500  README.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2788    162   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
    2344    153   T1   3200  docs/pilotage/roadmap.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
  T0 max : 3896 mots (budget 4 000)
  ```

- **bash** `{"command": "grep -rn -E 'reports/README|2 775|956 mots|1 060|budgets docs' docs/pilotage/natif-plan.md docs/methode/*.md docs/pilotage/*.md 2>/dev/null | cut -c1-240 | head -20; echo \"---\"; grep -n -E 'N6\\.7|v14|N4\\.1[1-5]|passe complète' docs/pilotage/plan-interactions.md | cut -c1-240 | head  … [81 caractères tronqués]`

  ```
docs/pilotage/natif-plan.md:238:  ([J4/B13/Panini/R4.4/D/Windows](../../reports/dossier-decisions-2026-12-17.md)) ; budgets docs
docs/pilotage/natif-plan.md:239:  réduits (reports/README 2 775, docs/README 956, carte 1 060, ressources 946, continuité 947,
docs/pilotage/chantiers.md:249:| les résultats mesurés | [reports/README.md](../../reports/README.md) |
docs/pilotage/manques.md:79:  [`reports/README.md`](../../reports/README.md) et [`en-cours.md`](en-cours.md).
docs/pilotage/natif-plan.md:238:  ([J4/B13/Panini/R4.4/D/Windows](../../reports/dossier-decisions-2026-12-17.md)) ; budgets docs
docs/pilotage/natif-plan.md:239:  réduits (reports/README 2 775, docs/README 956, carte 1 060, ressources 946, continuité 947,
docs/pilotage/plan-travail.md:370:| **hub** `536cd5d6` | `docs/pilotage/`, `journal/` (hors sessions), `reports/README.md`, `reports/INDEX.md`, ``tools/sessions.py`, `tools/ressources.py`, `tools/index_reports.py`, `tools/surveille_sessions
docs/pilotage/roadmap.md:47:Les résultats sont dans [`reports/README.md`](../../reports/README.md).
docs/pilotage/roadmap.md:144:- **Les fiches** : [`reports/README.md`](../../reports/README.md) et [`reports/INDEX.md`](../../reports/
… [361 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des ancres sur tout docs/ et préparation des corrections

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, re\nR=pathlib.Path('.')\ndef in_scope(p):\n    s=str(p)\n    if s.startswith('docs/archive/'): return False\n    return s.startswith('docs/') or s in ('AGENTS.md','reports/README.md','reports/INDEX.md')\nfiles=[p for p in R.rglob('*.md') if in_scope(p) … [1741 caractères tronqués]`

  ```
fichiers: 506
liens: 5711 ancres: 70 problemes: 0
  ```

- **bash** `{"command": "python3 - <<'EOF'\nfrom pathlib import Path\nimport re\nfor f in ['reports/README.md','AGENTS.md']:\n    p=Path(f); t=p.read_text()\n    print(f, len(t.split()))\nEOF\ngrep -n 'Index exhaustif des JSON\\|500 hasards\\|porte-tableaux\\|A… / B… / N… / R…' reports/README.md AGENTS.md", "de … [62 caractères tronqués]`

  ```
reports/README.md 2788
AGENTS.md 1178
reports/README.md:21:| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — **7 dhātu** dans `z` (R² +0,239, p 0,001, L30) ; table 14→7 bat 500 hasards dès L12 ; 14 atomes partiels |
reports/README.md:148:Index exhaustif des JSON : [`INDEX.md`](INDEX.md) ; principaux agrégats :
AGENTS.md:26:   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
AGENTS.md:32:   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
  ```

### 🤖 Assistant

⏵ Application des corrections factuelles dans les fichiers autorisés

- **bash** `{"command": "grep -n 'Fiches de résultat\\|porte ÷10 vs top-2 ATTEINTE' docs/pilotage/backlog/A6.2-moe-local.md | cut -c1-600; echo \"---\"; grep -n 'Ligne de roadmap\\|Statut' docs/pilotage/backlog/R21-memoire-travail-gist.md docs/pilotage/backlog/R44-encodeur-visuel.md docs/pilotage/backlog/N4-usa … [225 caractères tronqués]`

  ```
4:> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport-a6.2-routage-appris`](../../../reports/rapport-a6.2-routage-appris.md), [`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md) (mesurés)
14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ; le **flux** est mesuré (16,6 Mo/128 jetons, 5 400 o/bloc/jeton, trace sans effet ; experts 1,097 Go/jeton en RAM ; frontières 3 584 o/jeton) ([rapport-flux-a6.2](../../../reports/rapport-flux-a6.2.md)). **17/12 — flux HC compté** sur le V4.1 local (`DeepSeek-V4.1-Flash-Q2.gguf`, 365,7 Go ; config lue par sonde GGUF + `drave --config`) : 40 couches × 2 raccords × 4 copies × 5 1
---
docs/pilotage/backlog/R21-memoire-travail-gist.md:3:> **Statut** : spécifiée · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 
… [1514 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/backlog/R21-memoire-travail-gist.md"}`
- **read** `{"file_path": "docs/pilotage/backlog/R44-encodeur-visuel.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R21-memoire-travail-gist.md</path>
<type>file</type>
<content>
1: # R21 — Mémoire de travail et gist
2: 
3: > **Statut** : spécifiée · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 8 pas est négative (mesuré)
4: > **Ligne de roadmap** : R2.1 · **Fiche de résultat attendue** : rapport-r21-memoire-gist.md (à créer dans `reports/`)
5: > **Résumé** : Tenir un état de résumé, une table d'entités et de faits, et un tampon en entrée.
6: > **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [closed-book](../../theorie/glossaire/entrees/closed-book.md) · [span](../../theorie/glossaire/entrees/span.md).
7: 
8: ## Le besoin
9: 
10: Sans gist, le modèle ne comprend pas un document en plusieurs sections. N5 est négatif : le réseau ne retient pas le signal à 8 pas, mais le tampon gelé lit +0,879. Il faut donc commencer par le tampon, pas par un entraînement de mémoire.
11: 
12: ## Le contrat
13: 
14: | élément | contenu |
15: |---|---|
16: | **entrée** | les sections lues (R01), les états de section (R11) et une question éventuelle |
17: | **sortie** | u
… [1602 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R44-encodeur-visuel.md</path>
<type>file</type>
<content>
1: # R44 — Encodeur visuel / OCR (scans, figures, layout)
2: 
3: > **Statut** : partiel · **Priorité** : P3 · **Programme** : R · **Dépend de** : R41, R42, R43 · **Bloqué par** : — (l'OCR est installé ; restent les scans réels, le layout et les exposants)
4: > **Ligne de roadmap** : R4.4 · **Fiche de résultat attendue** : rapport-r44-encodeur-visuel.md (à créer dans `reports/`)
5: > **Résumé** : Lire les pages scannées, les figures et le layout, et retrouver la réponse du texte natif.
6: > **Glossaire** : [OCR](../../theorie/glossaire/entrees/ocr.md) · [layout](../../theorie/glossaire/entrees/layout.md) · [WER](../../theorie/glossaire/entrees/wer.md).
7: 
8: ## Le besoin
9: 
10: Une partie des documents n'existe qu'en image. Sans OCR et layout, Drave ne lit que le texte déjà extrait. C'est le dernier bloc de R4, après les blocs structurels classiques.
11: 
12: ## Le contrat
13: 
14: | élément | contenu |
15: |---|---|
16: | **entrée** | une image ou une page PDF et une question |
17: | **sortie** | des régions, du texte et un layout ; la même réponse
… [3738 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Édition des renvois et compteurs faux dans les fichiers autorisés

- **edit** `{"file_path": "reports/README.md", "old_string": "table 14→7 bat 500 hasards dès L12", "new_string": "table 14→7 bat 400 hasards dès L12"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "reports/README.md", "old_string": "Index exhaustif des JSON : [`INDEX.md`](INDEX.md) ; principaux agrégats :", "new_string": "Index exhaustif des fiches : [`INDEX.md`](INDEX.md) ; principaux agrégats (JSON) :"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "reports/README.md", "old_string": "(int4 groupé : porte ÷10 atteinte EN)", "new_string": "(int4 groupé : porte ÷10 atteinte sur le corpus EN de référence)"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "AGENTS.md", "old_string": "il **nomme sa ligne de roadmap** (A… / B… / N… / R…).", "new_string": "il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…)."}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "AGENTS.md", "old_string": "   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale.", "new_string": "   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale."}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "[`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md) (mesurés)", "new_string": "[`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md), [`rapport-a6.2-flux-int6`](../../../reports/rapport-a6 … [204 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "flux **727 920 o/jeton = ÷12,8 vs top-2 f32 / ÷51,2 vs dense f32** → **porte ÷10 vs top-2 ATTEINTE**", "new_string": "flux **727 920 o/jeton = ÷12,8 vs top-2 f32 / ÷51,2 vs dense f32** → **porte ÷10 vs top-2 ATTEINTE sur le seul … [24 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/N4-usage-sft.md", "old_string": "> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)", "new_string": "> **Ligne de roadmap** : N4 · **Fiches de résultat** : [`N4.9`](../../../reports/rapport-n4-9-regles-ana … [365 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/N4-usage-sft.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/R21-memoire-travail-gist.md", "old_string": "> **Statut** : spécifiée · **Priorité** : P1 · **Programme** : R · **Dépend de** : R01, R11 · **Contraint par** : la mémoire à 8 pas est négative (mesuré)\n> **Ligne de roadmap** : R2.1 · **Fiche de résultat attendue** … [431 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R21-memoire-travail-gist.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/R44-encodeur-visuel.md", "old_string": "> **Ligne de roadmap** : R4.4 · **Fiche de résultat attendue** : rapport-r44-encodeur-visuel.md (à créer dans `reports/`)", "new_string": "> **Ligne de roadmap** : R4.4 · **Fiches de résultat** : [`rapport-r44-ocr-pilote`]( … [175 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R44-encodeur-visuel.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/dependances.md", "old_string": "| **A6.2** | partiel | A6 est le programme, pas une arête ; aucun blocage | porter la porte **qualité égale ÷10** (÷2 atteint) ; décider le run 30B |", "new_string": "| **A6.2** | partiel | A6 est le programme, pas une arête ; aucu … [132 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/dependances.md", "old_string": "| **N4** | partiel | aucune arête dure ; N2 est un plafond | la **consigne courte** tenue à l'écart ; N4.9 9/20, N4.10 0/20 |", "new_string": "| **N4** | partiel | aucune arête dure ; N2 est un plafond | **N4.11–15 mesurés** (73/80 … [75 caractères tronqués]`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md": file has not been read — read the file, then retry
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/index.md", "old_string": "| R21 | [Mémoire de travail et gist](R21-memoire-travail-gist.md) | spécifiée | P1 | R01, R11 | R2.1 |", "new_string": "| R21 | [Mémoire de travail et gist](R21-memoire-travail-gist.md) | partiel | P1 | R01, R11 | R2.1 |"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/index.md": file has not been read — read the file, then retry
  ```

### 🤖 Assistant

⏵ Lecture réglementaire des fichiers restants puis application des édits

- **read** `{"file_path": "reports/README.md", "limit": 100}`
- **read** `{"file_path": "reports/README.md", "offset": 101, "limit": 61}`
- **read** `{"file_path": "AGENTS.md", "limit": 100}`
- **read** `{"file_path": "AGENTS.md", "offset": 101, "limit": 8}`
- **read** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md"}`
- **read** `{"file_path": "docs/pilotage/backlog/N4-usage-sft.md"}`
- **read** `{"file_path": "docs/pilotage/backlog/dependances.md", "limit": 81}`
- **read** `{"file_path": "docs/pilotage/backlog/index.md", "limit": 100}`
- **read** `{"file_path": "docs/pilotage/backlog/index.md", "offset": 101, "limit": 59}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md</path>
<type>file</type>
<content>
1: # Les rapports — données intermédiaires et références
2: 
3: > **Ce dossier porte les résultats et les données**, jamais la documentation de référence
4: > (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
5: > [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).
6: 
7: > **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
8: > [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
9: >
10: > **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
11: > **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
12: > jamais en entier. Index exhaustif des fiches : [`INDEX.md`](INDEX.md).
13: 
14: ## Les fiches courantes
15: 
16: | fichier | ce qu'il porte |
17: |---|---|
18: | [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho : r 0,891 (k=1), 0,593 (k=2), 0,125 (k=4), 0,084 (k=8) ; LoRA k=2 0,791 |
19: | [`rapport
… [15101 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md</path>
<type>file</type>
<content>
101: | [`rapport-native-plafond.md`](rapport-native-plafond.md) | **N2 synthèse** — plafond 2,708, six essais, porte 2,5 |
102: | [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) | hub des 168 mesures de la couche commune (10 parties) |
103: | [`fiche-nuit-17-10.md`](fiche-nuit-17-10.md) | synthèse de la nuit du 17–18/10 (couche commune) |
104: | [`alignement-verne.md`](alignement-verne.md) | alignement phrase à phrase du *Tour du monde*, validé aux ancres |
105: | [`INDEX.md`](INDEX.md) | index exhaustif généré : une ligne par fiche |
106: 
107: ## Les fiches du 17/12
108: 
109: - **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (`N1Neural`, repli, 9/61, défaut inchangé) · [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md) (décodage contraint 8/61, négatif) · [`rapport-n1-surface-v2.md`](rapport-n1-surface-v2.md) (corps neutres, miroir 28/64) ; N4.9 [`rapport-n4-9-r
… [7158 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md</path>
<type>file</type>
<content>
1: # Directives de l'agent — Drave
2: 
3: > **Compteurs vivants** : [`en-cours`](docs/pilotage/en-cours.md).
4: 
5: > **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
6: > **routage** vers le document de chaque tâche. L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
7: > [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; le récit daté dans [`journal/`](journal/).
8: 
9: ## 1. La vision (l'essentiel)
10: 
11: **Drave est une vision de l'IA centrée sur les flots de données, pas sur le calcul brut.** Les activations d'un
12: réseau sont des **faits** regroupés en **listes valuées poussées** vers leurs lecteurs : le coût du calcul devient proportionnel à l'**activité**, et le modèle devient **décomposable**, **répartissable** et **observable**. Le principe : la structure bat la taille. L'approche par **bus d'événements** rend chaque bloc fonctionnel optimisable, comparable et substituable (neuronal là où l'intuition aide, computationnel là où la fiabilité prime).

… [8311 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md</path>
<type>file</type>
<content>
101: - l'état est à jour dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) (synthèse, chantiers, questions en attente) ;
102: - la **roadmap** est à jour : le chantier fini y est marqué, le suivant est désigné ;
103: - la fiche est dans `reports/`, le récit dans `journal/`, le commit porte le chiffre ;
104: - les portes sont vertes, **hors les rouges tolérées listées dans `docs/pilotage/references-non-regression.md`** ;
105: - la revue de documentation passe, et les liens résolvent.
106: - le budget de contexte est vérifié : `python3 tools/taille_documents.py`.
107: - l'état est court et reprenable : `tools/verifie_en_cours.py` ; journal : `tools/verifie_journal.py`.
108: - les schémas sont des SVG valides et référencés : `tools/verifier_schemas.py`.

(End of file - total 108 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md</path>
<type>file</type>
<content>
1: # A6.2 — Routage MoE appris (MoE local)
2: 
3: > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4: > **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport-a6.2-routage-appris`](../../../reports/rapport-a6.2-routage-appris.md), [`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md) (mesurés)
5: > **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
6: > **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
7: 
8: ## Le besoin
9: 
10: Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux
… [3701 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/N4-usage-sft.md</path>
<type>file</type>
<content>
1: # N4 — Usage : SFT, service, sûreté
2: 
3: > **Statut** : partiel · **Priorité** : P1 · **Programme** : N · **Dépend de** : — · **Plafonné par** : N2 (la qualité du student)
4: > **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)
5: > **Résumé** : Rendre le natif utilisable : répondre, s'arrêter, suivre une consigne, servir sur une API.
6: > **Glossaire** : [SFT](../../theorie/glossaire/entrees/sft.md) · [perplexité](../../theorie/glossaire/entrees/perplexite.md) · [jeton](../../theorie/glossaire/entrees/jeton.md).
7: 
8: ## Le besoin
9: 
10: Le service tourne (69 octets, 611 ms) mais le SFT mémorise : 24/24 vus, 0/4 tenus. Sans tenue à l'écart, il n'y a pas d'assistant.
11: 
12: **Périmètre arrêté le 2026-10-29** : la **consigne courte, sans document** (format, arrêt, refus). La restitution depuis un document lu est **R31** ; les deux partagent le même protocole de partage par document, écrit une fois.
13: 
14: ## L'état
15: 
16: Génération greedy 160 octets (12 cohérents), service Python/Rust, jet
… [4299 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md</path>
<type>file</type>
<content>
1: # Le graphe des dépendances du backlog
2: 
3: > **Résumé.** Le **graphe** que l'index ne peut pas porter : arêtes dures, plafonds, frontière.
4: > **Relevé du 2026-12-18 : 50 fiches, 1 ligne ouverte sans fiche, 68 arêtes dures, 3 plafonds ;
5: > profondeur 5 ; frontière 3 (`A6.2`, `N2`, `N4`).** La source est `python3 tools/verifie_backlog.py`
6: > (et `--tables` pour les tables par chantier) ; ce document ne recopie pas les tables.
7: > **Charger** avant de déclarer une dépendance ; l'état courant est dans [`../en-cours.md`](../en-cours.md).
8: 
9: ## 1. Trois types d'arête, et pourquoi un seul ne suffit pas
10: 
11: | type | clé de la fiche | ce que ça veut dire | effet |
12: |---|---|---|---|
13: | **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
14: | **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
15: | **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : 
… [4448 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/index.md</path>
<type>file</type>
<content>
1: # Le backlog des fonctionnalités — index
2: 
3: > **Ce que ce dossier est.** Une **fiche par fonctionnalité** à documenter et à implémenter : le programme
4: > **R (le lecteur)**, les lignes ouvertes des programmes A, B et N, et le **programme I** (formats, actions,
5: > interactions, socle sémantique). Une fiche n'est **pas** un résultat :
6: > elle porte le besoin, le contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse. Le
7: > résultat, quand il existe, vit dans `reports/`.
8: >
9: > **La roadmap** est [`../roadmap.md`](../roadmap.md) ; l'**analyse** qui a ouvert le programme R est
10: > [`../../theorie/lecture-rapide.md`](../../theorie/lecture-rapide.md) ; l'**état courant** est
11: > [`../en-cours.md`](../en-cours.md). **Chargement** : une fiche à la fois, jamais le dossier entier. **50 fiches** : 20 pour R, 17 pour les lignes
12: > ouvertes A/B/N, 13 pour le **programme I** ; le **graphe** des dépendances est dans [`dependances.md`](dependances.md).
13: 
14: ## Comment utiliser une fiche
15: 
16: 1. **Lire le besoin et le contrat
… [6202 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/index.md</path>
<type>file</type>
<content>
101: [`../../theorie/interactions-modules.md`](../../theorie/interactions-modules.md). Le programme I étend
102: la neutralité de la langue aux formats de présentation, aux actions et à l'interaction ; il ne
103: remplace ni A, ni B, ni N, ni R.
104: 
105: | id | fiche | statut | prio | dépend de | ligne |
106: |---|---|---|---|---|---|
107: | I01 | [Contrat `BlocFormat` et registre des formats](I01-formats.md) | mesurée | P0 | — | I0.1 |
108: | I02 | [`RSN-action`, capacités et codecs d'action](I02-actions.md) | mesurée | P0 | — | I0.2 |
109: | I03 | [Protocole d'interaction : état, tours, clarification](I03-interaction.md) | mesurée | P0 | I02 | I0.3 |
110: | I04 | [Exécuteur d'actions : permissions, effets, audit](I04-executeur.md) | mesurée | P1 | I02, I03 | I1.2 |
111: | I05 | [Manifeste de module, domaine `D` et routage](I05-modules.md) | mesurée | P1 | I01, I02 | I0.4 |
112: | I06 | [Socle sémantique neutre (Panini-FS)](I06-socle-semantique.md) | mesurée | P1 | I05 | I2.1 |
113: | I07 | [Corpus et sondes multi-formats / actions](I07-corpus-sondes.md) | mesu
… [3250 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Application des corrections sur README, AGENTS et backlog

- **edit** `{"file_path": "reports/README.md", "old_string": "table 14→7 bat 500 hasards dès L12", "new_string": "table 14→7 bat 400 hasards dès L12"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "reports/README.md", "old_string": "Index exhaustif des JSON : [`INDEX.md`](INDEX.md) ; principaux agrégats :", "new_string": "Index exhaustif des fiches : [`INDEX.md`](INDEX.md) ; principaux agrégats (JSON) :"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "reports/README.md", "old_string": "(int4 groupé : porte ÷10 atteinte EN)", "new_string": "(int4 groupé : porte ÷10 atteinte sur le corpus EN de référence)"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md has been updated successfully.
  ```

- **edit** `{"file_path": "AGENTS.md", "old_string": "il **nomme sa ligne de roadmap** (A… / B… / N… / R…).", "new_string": "il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…)."}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md has been updated successfully.
  ```

- **edit** `{"file_path": "AGENTS.md", "old_string": "   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale.", "new_string": "   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale."}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/AGENTS.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "[`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md) (mesurés)", "new_string": "[`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md), [`rapport-a6.2-flux-int6`](../../../reports/rapport-a6 … [204 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "→ **porte ÷10 vs top-2 ATTEINTE**", "new_string": "→ **porte ÷10 vs top-2 ATTEINTE sur le seul corpus de référence**"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/N4-usage-sft.md", "old_string": "> **Ligne de roadmap** : N4 · **Fiche de résultat attendue** : rapport-n4-usage.md (à créer dans `reports/`)", "new_string": "> **Ligne de roadmap** : N4 · **Fiches de résultat** : [`N4.9`](../../../reports/rapport-n4-9-regles-ana … [365 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/N4-usage-sft.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/dependances.md", "old_string": "| **A6.2** | partiel | A6 est le programme, pas une arête ; aucun blocage | porter la porte **qualité égale ÷10** (÷2 atteint) ; décider le run 30B |\n| **N2** | en cours | N1 acquis ; la fenêtre 1 024 (2,4759 / 2,4373) est la rece … [790 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/dependances.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/pilotage/backlog/index.md", "old_string": "| R21 | [Mémoire de travail et gist](R21-memoire-travail-gist.md) | spécifiée | P1 | R01, R11 | R2.1 |", "new_string": "| R21 | [Mémoire de travail et gist](R21-memoire-travail-gist.md) | partiel | P1 | R01, R11 | R2.1 |"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/index.md has been updated successfully.
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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
   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
   résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `bash tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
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

### 🤖 Assistant

⏵ Validation complète après corrections et relevé du diff

- **bash** `{"command": "for c in \"python3 tools/revue_documentation.py\" \"python3 tools/taille_documents.py\" \"bash tools/porte-tableaux.sh\" \"python3 tools/verifier_schemas.py\" \"python3 tools/index_reports.py --verifier\" \"python3 tools/verifie_backlog.py\" \"python3 tools/verifie_en_cours.py\" \"pytho … [201 caractères tronqués]`

  ```
=== python3 tools/revue_documentation.py
  revue de documentation · 1162 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1640 JSON, le disque en a 1641
RC=1
=== python3 tools/taille_documents.py
  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
RC=0
=== bash tools/porte-tableaux.sh
  ✅ 2460 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6754 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
RC=0
=== python3 tools/verifier_schemas.py
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
RC=0
=== pytho
… [590 caractères tronqués]
  ```

- **bash** `{"command": "git diff --stat; echo \"---\"; git status --short; echo \"---\"; python3 -c \"from pathlib import Path; print('reports README words:', len(Path('reports/README.md').read_text().split()))\"; echo \"---\"; git diff --numstat | wc -l", "description": "Review changed files and README word c … [6 caractères tronqués]`

  ```
AGENTS.md                                         | 4 ++--
 docs/pilotage/backlog/A6.2-moe-local.md           | 4 ++--
 docs/pilotage/backlog/N4-usage-sft.md             | 2 +-
 docs/pilotage/backlog/R21-memoire-travail-gist.md | 4 ++--
 docs/pilotage/backlog/R44-encodeur-visuel.md      | 2 +-
 docs/pilotage/backlog/dependances.md              | 4 ++--
 docs/pilotage/backlog/index.md                    | 2 +-
 reports/README.md                                 | 6 +++---
 8 files changed, 14 insertions(+), 14 deletions(-)
---
 M AGENTS.md
 M docs/pilotage/backlog/A6.2-moe-local.md
 M docs/pilotage/backlog/N4-usage-sft.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M docs/pilotage/backlog/dependances.md
 M docs/pilotage/backlog/index.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
---
reports README words: 2794
---
8
  ```

- **bash** `{"command": "git diff -- docs/pilotage/backlog/dependances.md docs/pilotage/backlog/index.md docs/pilotage/backlog/N4-usage-sft.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/R21-memoire-travail-gist.md docs/pilotage/backlog/R44-encodeur-visuel.md reports/README.md AGENTS.md | head … [55 caractères tronqués]`

  ```
diff --git a/AGENTS.md b/AGENTS.md
index 94d4a6c47..3a5ee16b7 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -23,13 +23,13 @@ en réseau**, de les **diagnostiquer** en étudiant leurs **flux**, et de **rejo
    `docs/` **déménage**.* → [`docs/methode/rangement.md`](docs/methode/rangement.md)
 2. **Un résultat** porte le chiffre, la mesure, le dispositif, un **contrôle négatif**, et **ce qui pourrait le
    rendre faux** — puis un **commit**, la **fiche** dans `reports/`, le **récit** dans `journal/`, l'**état** dans
-   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R…). *Sans contrôle négatif, ce n'est pas un
+   `docs/pilotage/en-cours.md`, et il **nomme sa ligne de roadmap** (A… / B… / N… / R… / I…). *Sans contrôle négatif, ce n'est pas un
    résultat.* → [`docs/methode/resultats.md`](docs/methode/resultats.md)
 3. **Les portes** : `bash tools/toutes-les-portes.sh` ; registre `$JOURNAUX/registre.txt`, verdict : `awk '$1 ~ /^porte-/ && $2'` — **jamais** les marqueurs ni un tube. Rouges
    tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   
… [15221 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérifications finales, liens après édition et relevé des écarts hors périmètre

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib,re\nR=pathlib.Path('.')\ndef in_scope(p):\n    s=str(p); return (s.startswith('docs/') and not s.startswith('docs/archive/')) or s in ('AGENTS.md','reports/README.md','reports/INDEX.md')\nfiles=[p for p in R.rglob('*.md') if in_scope(p)]\nlink_re=re.com … [2180 caractères tronqués]`

  ```
fichiers=506 liens=5725 ancres=70 problemes=0
=== revue
  revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1162 fichiers, le disque en a 1163
     · compteurs : en-cours.md dit 1640 JSON, le disque en a 1641
RC=1
=== taille
    2794    162   T1   2800  reports/README.md
  T0 max : 3899 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
RC=0
=== porte-tableaux
  ✅ 2461 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6754 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
RC=0
=== schemas
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
RC=0
=== index
RC=1
  ```

- **bash** `{"command": "grep -n 'N4.11–N4.14\\|v14 — pièces 1–3\\|état 1 868\\|43,8 s\\|reste ouvert (int8' docs/pilotage/en-cours.md | cut -c1-220; echo \"---\"; grep -n 'porte ÷10 non atteinte' docs/pilotage/roadmap-a-moteur.md | cut -c1-220; echo \"---\"; grep -n '0,6130' docs/pilotage/roadmap-b-intelligenc … [498 caractères tronqués]`

  ```
19:- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, état 1 868 mots, backlog 50/68/3) ; vagues 1–6 livrées : N4.11–15, A6.2 int4 + robustesse FR/EN2, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75
47:- **N4.11–N4.14 — consignes courtes (18/12).** 8 règles couvertes, mots tenus exclus : **N4.11 73/80 (91,25 %)** ; **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80) ; **N4.13 diacritiques 78/80 (97,5 %)** ; **N4.14 see
48:- **N6.6f v14 — pièces 1–3 (18/12).** Checkpoint MLP torch sérialisé/rejoué (MRR 0,0209 vs lexique 0,0262, rechargement 1,5e-7 ; sous le lexique, non intégré) ; adaptateur fins-de-mots (150 mots vs 146 tokens, 4 en tr
62:| 113ᵉ porte | `porte-interlingua` **verte isolément** le 18/12 : 128 tests, 43,8 s | passe complète du 18/12 à jouer |
78:**A** : A6.2 ÷10 vs top-2 reste ouvert (int8 = ÷8 ; il faut ≤ 6,4 bits/param ; ÷10 vs dense atteint) et run 30B à décider ; A5.4 `ring_phy` + DAC/CDR ; A3.4 bloqué (Colab) ; A8.3e défaut à trancher.
---
5:> routage appris mesurés jusqu'à ÷2 ; porte ÷10 non atteinte, 30B non relancé). **A8.3e** est fait
---
30:| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **183/183 portes** T
… [1353 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Resynchronisation de l'index des rapports et contrôle final

- **bash** `{"command": "python3 tools/index_reports.py; echo \"RC=$?\"; python3 tools/index_reports.py --verifier; echo \"VERIF_RC=$?\"; echo \"---\"; git diff --stat; echo \"---\"; python3 tools/revue_documentation.py 2>&1 | tail -5; echo \"REVUE_RC=${PIPESTATUS[0]}\"; echo \"---\"; python3 tools/verifie_back … [155 caractères tronqués]`

  ```
1160 fiches → reports/INDEX.md
RC=0
VERIF_RC=0
---
 AGENTS.md                                         | 4 ++--
 docs/pilotage/backlog/A6.2-moe-local.md           | 6 +++---
 docs/pilotage/backlog/N4-usage-sft.md             | 2 +-
 docs/pilotage/backlog/R21-memoire-travail-gist.md | 4 ++--
 docs/pilotage/backlog/R44-encodeur-visuel.md      | 2 +-
 docs/pilotage/backlog/dependances.md              | 4 ++--
 docs/pilotage/backlog/index.md                    | 2 +-
 docs/pilotage/en-cours.md                         | 2 +-
 docs/pilotage/manques.md                          | 3 ++-
 docs/pilotage/roadmap-a-moteur.md                 | 2 +-
 docs/pilotage/roadmap.md                          | 6 +++---
 reports/INDEX.md                                  | 3 ++-
 reports/README.md                                 | 6 +++---
 13 files changed, 24 insertions(+), 22 deletions(-)
---
  revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1162 fichiers, le disque en a 1163
     · compteurs : en-cours.md dit 1640 JSON, le disque en a 1641
REVUE_RC=1
---
  frontière (3) : A6.2, N2, N4

✅ le graphe est co
… [682 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse des modifications concurrentes apparues dans l'arbre partagé

- **bash** `{"command": "git diff -- docs/pilotage/en-cours.md docs/pilotage/manques.md docs/pilotage/roadmap-a-moteur.md docs/pilotage/roadmap.md | cut -c1-500 | head -80", "description": "Inspect concurrent edits in shared workspace"}`

  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index de6fddd93..e3ededbeb 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -39,7 +39,7 @@
 ## Ce qui est en cours
 
 - **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
-- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton ; routage appris ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 / ÷51,2 dense → porte ÷10 vs top-2 atteinte sur le seul corpus de référence** ; **robustesse négative** : FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 % ; **30B non relancé** ([routage](../../reports/rapport-a6.2-routage-appris.md) · [int6](../../reports/rapport-a6.2-flux-int6.md) · [robustesse]
+- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 % ; routage ÷2 top-2 ; 
… [9206 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/*.md | wc -l; ls reports/*.json | wc -l; ls reports/historique-*.md 2>/dev/null; python3 tools/index_reports.py --verifier; echo \"RC=$?\"; head -8 reports/INDEX.md; grep -n 'graine-reelle' reports/INDEX.md | head", "description": "Check current disk counters and generated IN … [5 caractères tronqués]`

  ```
1163
1641
reports/historique-passes-portes.md
RC=0
# Index des fiches de reports/

> **Généré** par `tools/index_reports.py` — **1160 fiches**. Les fichiers
> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
> la page d'état, elle, compte tous les `.md` de `reports/`.

| fiche | titre |
|---|---|
44:| [rapport-a6.2-int4-graine-reelle.md](rapport-a6.2-int4-graine-reelle.md) | A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3** |
  ```

- **bash** `{"command": "git diff -- docs/pilotage/en-cours.md | sed -n '1,60p'", "description": "Show concurrent en-cours diff"}`

  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index de6fddd93..e3ededbeb 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -39,7 +39,7 @@
 ## Ce qui est en cours
 
 - **I — interactions (17–18/12).** I01–I12 clos/mesurés ; **I13 Interlingua** mesuré : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items. Limites nommées : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors binaire Rust, A6.2 ÷10/30B. [Synthèse](../../reports/rapport-interlingua-synthese.md).
-- **A6.2 — flux, routage, quantification (17–18/12).** Flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton ; routage appris ÷2 top-2 ; **int4 G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 top-2 / ÷51,2 dense → porte ÷10 vs top-2 atteinte sur le seul corpus de référence** ; **robustesse négative** : FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 % ; **30B non relancé** ([routage](../../reports/rapport-a6.2-routage-appris.md) · [int6](../../reports/rapport-a6.2-flux-int6.md) · [robustesse](../../reports/rapport-a6.2-int4-robustesse.md) · [EN2](../../reports/rapport-a6.2-int4-robustesse-e
… [2033 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du renvoi vers la nouvelle fiche A6.2 apparue concurremment

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "[`rapport-a6.2-int4-robustesse-en2`](../../../reports/rapport-a6.2-int4-robustesse-en2.md) (mesurés)", "new_string": "[`rapport-a6.2-int4-robustesse-en2`](../../../reports/rapport-a6.2-int4-robustesse-en2.md), [`rapport-a6.2-int … [82 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md": file changed since it was read — re-read the file, then retry
  ```

- **bash** `{"command": "python3 tools/revue_documentation.py 2>&1 | tail -4; echo \"REVUE_RC=${PIPESTATUS[0]}\"; bash tools/porte-tableaux.sh 2>&1 | tail -3; echo \"TABLEAUX_RC=${PIPESTATUS[0]}\"; python3 tools/index_reports.py --verifier; echo \"INDEX_RC=$?\"; python3 tools/taille_documents.py 2>&1 | grep -E  … [399 caractères tronqués]`

  ```
revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ❌ 2 anomalie(s) :
     · compteurs : en-cours.md dit 1162 fichiers, le disque en a 1163
     · compteurs : en-cours.md dit 1640 JSON, le disque en a 1641
REVUE_RC=1
  ✅ 2461 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6756 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
TABLEAUX_RC=0
INDEX_RC=0
    2799    162   T1   2800  reports/README.md
  T0 max : 3907 mots (budget 4 000)
  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
TAILLE_RC=0
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images relatives.
SCHEMAS_RC=0

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
BACKLOG_RC=0
 AGENTS.md                                         | 4 ++--
 docs/pilotage/backlog/A6.2-moe-local.md           | 6 +++---
 docs/pilotage/backlog/N4-usage-sft.md             | 2 +-
 docs/pilotage/backlog/R21-mem
… [378 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des modifications concurrentes sur A6.2 et reports/README

- **bash** `{"command": "git diff -- reports/README.md docs/pilotage/backlog/A6.2-moe-local.md | cut -c1-600 | head -80", "description": "Inspect shared edits on README and A6.2"}`

  ```
diff --git a/docs/pilotage/backlog/A6.2-moe-local.md b/docs/pilotage/backlog/A6.2-moe-local.md
index 88004c428..1b2b1c4aa 100644
--- a/docs/pilotage/backlog/A6.2-moe-local.md
+++ b/docs/pilotage/backlog/A6.2-moe-local.md
@@ -1,7 +1,7 @@
 # A6.2 — Routage MoE appris (MoE local)
 
 > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
-> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport-a6.2-routage-appris`](../../../reports/rapport-a6.2-routage-appris.md), [`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md) (mesurés)
+> **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport-a6.2-routage-appris`](../../../reports/rapport-a6.2-routage-appris.md), [`rapport-a6.2-flux-quant`]
… [6671 caractères tronqués]
  ```

- **read** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "limit": 10}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md</path>
<type>file</type>
<content>
1: # A6.2 — Routage MoE appris (MoE local)
2: 
3: > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4: > **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md), [`rapport-a6.2-routage-appris`](../../../reports/rapport-a6.2-routage-appris.md), [`rapport-a6.2-flux-quant`](../../../reports/rapport-a6.2-flux-quant.md), [`rapport-a6.2-flux-int6`](../../../reports/rapport-a6.2-flux-int6.md), [`rapport-a6.2-int4-robustesse`](../../../reports/rapport-a6.2-int4-robustesse.md), [`rapport-a6.2-int4-robustesse-en2`](../../../reports/rapport-a6.2-int4-robustesse-en2.md) (mesurés)
5: > **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
6: > **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossair
… [342 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du dernier renvoi A6.2 et vérification finale des compteurs

- **edit** `{"file_path": "docs/pilotage/backlog/A6.2-moe-local.md", "old_string": "[`rapport-a6.2-int4-robustesse-en2`](../../../reports/rapport-a6.2-int4-robustesse-en2.md) (mesurés)", "new_string": "[`rapport-a6.2-int4-robustesse-en2`](../../../reports/rapport-a6.2-int4-robustesse-en2.md), [`rapport-a6.2-int … [82 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md has been updated successfully.
  ```

- **bash** `{"command": "for c in \"python3 tools/revue_documentation.py\" \"python3 tools/taille_documents.py\" \"bash tools/porte-tableaux.sh\" \"python3 tools/verifier_schemas.py\" \"python3 tools/index_reports.py --verifier\" \"python3 tools/verifie_backlog.py\"; do echo \"=== $c\"; out=$($c 2>&1); rc=$?; e … [285 caractères tronqués]`

  ```
=== python3 tools/revue_documentation.py
  revue de documentation · 1163 fiche(s) · 1641 JSON · 162 doc(s) · 113 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation
RC=0
=== python3 tools/taille_documents.py
  avertissements :
     · 73 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
RC=0
=== bash tools/porte-tableaux.sh
  ✅ 2461 fichier(s) : chaque tableau a le même nombre de cellules partout (en-tête, séparateur, lignes), et aucun « \| » ne s'affichera
  ✅ 6756 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 64 ressource(s) externe(s) ignorée(s))
  ✅ la page vivante date du dernier commit (2026-12-18)
RC=0
=== python3 tools/verifier_schemas.py
  schémas · 503 document(s) · 70 SVG · 2 source(s)
  ✅ aucun ASCII art, SVG valides et référencés, blocs PlantUML inline valides,
     sources et images re
… [1492 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle final des chiffres et des écarts restants hors périmètre

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E 'reports/README|T0 max'; python3 -c \"from pathlib import Path; print('README words', len(Path('reports/README.md').read_text().split()))\"; echo \"---\"; grep -n '1 868\\|N4.11–N4.14\\|v14 — pièces 1–3\\|43,8 s\\|reste ouvert (int8\\|hor … [2395 caractères tronqués]`

  ```
2799    162   T1   2800  reports/README.md
  T0 max : 3907 mots (budget 4 000)
README words 2799
---
3:**Mis à jour : 2026-12-18, 12 h 40 HNE (**A6.2** int4 G=32 atteint sur le seul corpus de référence, robustesse négative FR/EN2 ; **N4.13–15** 78/80, 5 seeds 75,00 ± 2,55 ; **v14** pièces 1–4 ; **N6.7 clos** 75/76 bruts, pont 0,4753 ; **1 163 f. / 1
19:- **Ce qu'elle fait** : docs remis à plat (roadmap découpée A/B/N/R, état 1 868 mots, backlog 50/68/3) ; vagues 1–7 livrées : N4.11–15, A6.2 int4 + robustesse FR/EN2 + graine réelle 3/3, N1 rôles/sous-chaînes, v14 pièces 1–4, OCR brut 75/76 + pont
47:- **N4.11–N4.14 — consignes courtes (18/12).** 8 règles couvertes, mots tenus exclus : **N4.11 73/80 (91,25 %)** ; **N4.12 robuste** (34 M 66/80 ; 1 200 pas 70/80) ; **N4.13 diacritiques 78/80 (97,5 %)** ; **N4.14 seed 2 73/80** ; **N4.15 5 seeds 
48:- **N6.6f v14 — pièces 1–3 (18/12).** Checkpoint MLP torch sérialisé/rejoué (MRR 0,0209 vs lexique 0,0262, rechargement 1,5e-7 ; sous le lexique, non intégré) ; adaptateur fins-de-mots (150 mots vs 146 tokens, 4 en trop, 1,351 %, 18 tests) ; calib
59:| documents de `docs/` | **162** (hors archive et README) | `docs/**/*.md` |
62:| 113ᵉ porte
… [1278 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du rapport final à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ 1. fait — 15 édits ciblés sur 8 fichiers + INDEX régénéré (9 fichiers) ; ~19 écarts relevés, corrigés ici ou listés ligne 6 ; toutes les commandes demandées RC=0 au dernier contrôle.\n2. fichiers — AGENTS.md, reports/README.md, repor … [3445 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 👤 Utilisateur

Agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8 sent a message: 
Merci de conclure maintenant avec ton rapport de 10 lignes ; ne modifie plus aucun fichier. Les validateurs passent de notre côté.

### 🤖 Assistant

⏵ 1. fait — 15 édits ciblés sur 8 fichiers + INDEX régénéré (9 fichiers) ; ~19 écarts relevés, corrigés ici ou listés ligne 6 ; toutes les commandes demandées RC=0 au dernier contrôle.
2. fichiers — AGENTS.md, reports/README.md, reports/INDEX.md (via index_reports.py), docs/pilotage/backlog/{A6.2-moe-local,N4-usage-sft,R21-memoire-travail-gist,R44-encodeur-visuel,dependances,index}.md ; aucun autre fichier édité par moi (en-cours, manques, roadmap-a, roadmap et A6.2 l.26 modifiés en parallèle par une autre session).
3. mesure — revue_documentation.py RC=0 (1163 fiche(s)/1641 JSON/162 doc(s)/113 porte(s)/8 chapitre(s) ; « ✅ tout passe ») ; taille_documents.py RC=0 (« ✅ tous les documents chargeables sont dans leur budget », reports/README 2 799/2 800 mots, T0 3 907/4 000) ; porte-tableaux.sh RC=0 (2 461 fichiers, 6 756 liens, page du 2026-12-18) ; verifier_schemas.py RC=0 (503 docs, 70 SVG, 2 sources) ; index_reports.py --verifier RC=0 (aucune sortie).
4. contrôle négatif — script maison : 506 fichiers, 5 730 liens, 70 ancres, 0 cassé ; verifie_backlog.py 50 fiches/68 arêtes/frontière 3, verifie_en_cours.py 1 771 mots, verifie_journal.py 76 j/466 sessions, tous RC=0 ; aucun fichier hors périmètre édité par moi, aucun nouveau document, aucun git add/commit ; INDEX régénéré par l'outil après ajout concurrent ; compteurs disque réels : 1 163 reports/*.md, 1 641 reports/*.json, 162 docs vivants (503 md hors archive − README − 336 cartes glossaire), 113 portes.
5. ce qui pourrait le rendre faux — arbre partagé modifié pendant l'audit (en-cours, manques, roadmap-a, roadmap, A6.2 l.26, reports/README l.113 + 4 fichiers non suivis a6.2-graine) : compteurs/diff peuvent encore bouger ; INDEX inclut la fiche non suivie rapport-a6.2-int4-graine-reelle.md ; « 162 docs » dépend de l'exclusion des 336 cartes ; int4 ÷10 seulement sur corpus de référence (robustesse FR/EN2 négative) ; 43,8 s vs 44,12 s ; cascade B13 issue de 2 fiches ; pas de passe complète des portes.
6. limites — écarts non corrigés (hors périmètre/datés) : en-cours.md l.19 « 1 868 mots »→1 771, l.47 « N4.11–N4.14 »→N4.11–15, l.48 « v14 pièces 1–3 »→1–4, l.62 43,8 s→44,12 s, l.78 A6.2 « ÷10 reste ouvert » périmé (int4 réf. atteint), l.59 « 162 (hors archive et README) » omet les cartes ; references-non-regression l.67 43,8 s ; roadmap-a l.5 résumé « ÷10 non atteinte » ; roadmap-b l.30 cascade 0,6130/0,7574 vs 0,9415/0,7539 ; roadmap-n résumé N4.9/N4.10 omet N4.11–15 et N6.3b3 confond MLP/token (b4) ; roadmap l.38 critère palier 1 v1 obsolète et « R31 ou multi-seed » ; manques l.46 « 7/7 accentués » (N4.13 78/80, reste 2), l.47 pièces 1–2/1–3+proxy→1–4 ; natif-plan §10 daté 17/12 (v14 audit seul, texte brut non conservé, budgets 2 775/956) et rapport-n6-7-ocr-brut daté « campagne non lancée » non réécrits ; backlog : N4 l.20/l.33 redondant, index l.11 « lignes ouvertes A/B/N » (10/17 mesurées), R21 §Documents encore au futur.
7. prochaine action — intégrer/committer le résultat concurrent graine réelle (fiche/JSON/outils + INDEX), appliquer les corrections listées dans les fichiers hors périmètre, puis relancer les 5 outils et la passe complète des 113 portes avant clôture.
8. diff d'état — Audit doc 18/12 : liens/ancres 0 cassé, budgets T1 OK (README 2 799/2 800, T0 3 907/4 000), INDEX régénéré, 9 fichiers corrigés ; reste renvois en-cours (1 868→1 771 mots ; N4.11–15 ; v14 1–4 ; 43,8→44,12 s ; A6.2 ÷10).
9. commit — aucun (pas de git add, aucun nouveau document ; modifications laissées dans l'arbre de travail).
10. blocage — aucun ; rouge transitoire réglé par la session concurrente (compteurs en-cours passés à 1 163/1 641, revue RC=0 à cet instant).

