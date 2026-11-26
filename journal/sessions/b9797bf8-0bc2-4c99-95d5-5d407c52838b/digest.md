# Session DSH — relecture

- identifiant : `b9797bf8-0bc2-4c99-95d5-5d407c52838b`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-25 22:04:50
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un DÉVELOPPEUR qui rejoint Drave (répertoire : /home/stephane/Data13TB/stephane/GitHub/Qtrinet). Un premier audit avait relevé 5 frictions ; les docs ont été corrigés. Vérifie UNIQUEMENT ces 5 points, en 5 à 8 minutes, sans modifier aucun fichier.

1. **A6.2 prenable ?** Compare `docs/pilotage/roadmap.md` (A6.2, ordre du jour), `docs/pilotage/en-cours.md` (ligne A, prochaine action), `docs/pilotage/backlog/index.md` (statut A6.2) et `docs/pilotage/backlog/A6.2-moe-local.md` (statut, bloqué par, état). Le statut est-il cohérent ? Peut-on savoir si A6.2 est libre ?
2. **Frontière du backlog.** Lance `python3 tools/verifie_backlog.py`. Compare sa sortie à `docs/pilotage/backlog/dependances.md` §2/§5 et à `docs/pilotage/en-cours.md` (ligne Backlog). Les items et le compte sont-ils les mêmes ? A2.6 et N3 sont-ils bien exclus ?
3. **Quickstart.** Dans `docs/produit/demarrage.md`, les sorties sont-elles explicitement étiquetées « clone sans sous-module » vs « dépôt de développement » ? Les deux jeux de chiffres (F1, attachement) sont-ils visibles ?
4. **Hooks.** La commande `bash tools/installe_hooks.sh` est-elle documentée à un point d'entrée (quickstart, REPRISE, etc.) ? Où ?
5. **Première contribution.** Existe-t-il un chemin court et unique (5-6 lignes) pour une première contribution ? Où, et que manque-t-il ?

Pour chaque point : **corrigé / partiel / non**, avec fichier + citation courte. Termine par une note /10 « prêt à contribuer » et les 2 points les plus fragiles. Sois concis (500 mots max), en français, factuel. Ne modifie rien.
Your parent agent id is "3133b0ff-561f-41d4-9134-ed8afc4a55b0". Before you finish, send your result to that agent with send_message({ agent_id: "3133b0ff-561f-41d4-9134-ed8afc4a55b0", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
3. **Les portes** : `bash tools/toutes-les-portes.sh` ; le registre est dans `$JOURNAUX/registre.txt` et le verdict se lit par `awk '$2 != 0'` — **jamais** par les marqueurs ni à travers un tube. Rouges
   tolérées : **celles listées dans [`docs/pilotage/references-non-regression.md`](docs/pilotage/references-non-regression.md)** ; toute autre est une régression. →
   [`docs/methode/portes.md`](docs/methode/portes.md)
4. **La revue de documentation** avant chaque commit de clôture : `python3 tools/revue_documentation.py` (et
   `tools/porte-tableaux.sh`) ; **corriger** ce qu'elle signale. → [`docs/methode/rangement.md`](docs/methode/rangement.md)
5. **Panini et Nipada** à chaque cycle : lire ce qui a bougé chez eux, confronter ; la théorie va dans
   [`docs/theorie/genealogie-des-langues.md`](docs/theorie/genealogie-des-langues.md), **jamais** les chiffres. La surface capte **l'époque** (β +0,138) bien plus que la **filiation** (β +0,049) — contrôler la date dans tout
   test de style, la surface dans tout test de famille. → [`docs/methode/panini-nipada.md`](docs/methode/panini-nipada.md)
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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

⏵ Lecture des documents de pilotage pour vérifier A6.2 et le backlog

- **bash** `{"command": "ls docs/pilotage/ docs/pilotage/backlog/ docs/produit/ 2>&1", "description": "List pilotage and produit directories"}`

  ```
docs/pilotage/:
backlog
chantiers.md
en-cours.md
manques.md
natif-plan.md
plans-tarif.md
plan-travail.md
programme-r.md
README.md
references-non-regression.md
roadmap.md
semaine-2.md
semaine-autonome.md
utilisation.md

docs/pilotage/backlog/:
A2.6-ordonnanceur.md
A3.2-granularite.md
A3.3-seuil.md
A3.4-colab.md
A5.4-fpga.md
A6.2-moe-local.md
A8.0-portes-ppl.md
A8.3-defaut.md
B10.2bis-decodeur-attention-croisee.md
B10.3-raisonnement-z.md
B11.10-cartes-ambiguites.md
B12.10-pipeline-m1-m4-m8.md
B1.5-prose-scientifique.md
dependances.md
index.md
_modele.md
N0.3b-parite-ppl.md
N2-distillation.md
N3-operations-natives.md
N4-usage-sft.md
R01-graphe-document.md
R02-controleur-lecture.md
R03-banc-lecture-rapide.md
R04-tete-survol.md
R05-tete-balayage.md
R06-tete-relecture.md
R07-routeur-extractif-generatif.md
R11-contexte-hierarchique.md
R12-curriculum-contexte.md
R13-tokenisation-bpe.md
R21-memoire-travail-gist.md
R22-memoire-episodique.md
R31-restitution-sft.md
R32-citations-provenance.md
R41-bloc-tableaux.md
R42-bloc-code.md
R43-bloc-maths.md
R44-encodeur-visuel.md
R51-lecture-croisee.md
R52-multilingue-decodeur.md

docs/produit/:
ci.md
demarrage.md
exemples.md
README.md
  ```

- **bash** `{"command": "wc -l docs/pilotage/roadmap.md docs/pilotage/en-cours.md docs/pilotage/backlog/index.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/dependances.md docs/produit/demarrage.md 2>&1", "description": "Count lines of key docs"}`

  ```
398 docs/pilotage/roadmap.md
  115 docs/pilotage/en-cours.md
  134 docs/pilotage/backlog/index.md
   31 docs/pilotage/backlog/A6.2-moe-local.md
  244 docs/pilotage/backlog/dependances.md
  315 docs/produit/demarrage.md
 1237 total
  ```

- **bash** `{"command": "ls REPRISE* README* 2>&1; python3 tools/verifie_backlog.py 2>&1; echo \"[exit: $?]\"", "description": "Run backlog verifier"}`

  ```
README.md
REPRISE.md
=== GRAPHE DU BACKLOG ===
  fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3
  profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
[exit: 0]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md</path>
<type>file</type>
<content>
1: # A6.2 — Routage MoE appris (MoE local)
2: 
3: > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4: > **Ligne de roadmap** : A6.2 · **Fiche de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md) (mesuré) ; il reste le **flux**
5: > **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
6: > **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
7: 
8: ## Le besoin
9: 
10: Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux**, pas avec le chargement.
11: 
12: ## L'état
13: 
14: **A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rend
… [656 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"A6.2\\|A6\\.2\" docs/pilotage/roadmap.md docs/pilotage/en-cours.md docs/pilotage/backlog/index.md docs/pilotage/backlog/dependances.md docs/pilotage/backlog/A2.6-ordonnanceur.md docs/pilotage/backlog/N3-operations-natives.md 2>&1", "description": "Locate A6.2 mentions"}`

  ```
docs/pilotage/roadmap.md:32:| **A6.2, B13, R0.7** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 |
docs/pilotage/roadmap.md:50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) | **A6.2** : le **flux** (joint réel du graphe) ; **A5.4** : M0/M1 puis rig+ring ; le lot ≥ 2 assumé |
docs/pilotage/roadmap.md:71:1. **A — A6.2** : le **flux** (le joint réel du graphe : exp
… [2600 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>
<type>file</type>
<content>
1: # En ce moment
2: 
3: **Mis à jour : 2026-11-25, 13 h 15 HNE (nuit close ; passe 94 portes, 91/3)**
4: 
5: > **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
6: >
7: > **Comment lire.** Identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
8: >
9: > **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire. Les autres
10: > rendent un **diff** (voir [continuité](../methode/continuite.md)).
11: 
12: ## Sessions en cours
13: 
14: > Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
15: > [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
16: > `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
17: > le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
18: >
19: > **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.
20: 
21: ### Session 
… [10681 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '40,135p' docs/pilotage/roadmap.md", "description": "Read roadmap sections around A6.2"}`

  ```
| **PPL, bpb** | perplexité (qualité du modèle, plus bas est mieux) ; bits par octet (qualité d'un codec, plus bas est mieux) |

**Le chemin court** : ce tableau (5 min) → [`en-cours.md`](en-cours.md) § « Ce qui est en cours » (3 min) →
la fiche de [`backlog/index.md`](backlog/index.md) de la ligne qui vous intéresse (5 min). Les résultats sont
dans [`reports/README.md`](../../reports/README.md).

## En un coup d'œil

| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus = le **chargement**, pas les experts — il manque le **flux** ([A6.2](../../reports/rapport-a6.2-residence.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](..
… [7140 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"fronti\\|§ 2\\|§ 5\\|## 2\\|## 5\\|libre\\|pr[êe]t\" docs/pilotage/backlog/dependances.md | head -60", "description": "Grep frontier and free mentions in dependances"}`

  ```
6:> inversées, frontière) et **dessiné** dans
22:là où il est libre : `R21` attendait `N5`, la mémoire — or `N5` n'est pas une ligne à faire, c'est
23:un négatif déjà mesuré (le signal à 8 pas n'est pas lisible, R² −0,681). Il se croit **libre** là
30:## 2. Le graphe
34:la frontière encadrée en vert et les **sources de blocage** nommées en bas. Elle se régénère par
48:- **La frontière fait 3 items** : le « jamais en attente » n'est pas une file d'un seul élément.
68:| **A6.2** | libre | A6 (acquis) | **pas** « aucun MoE local » : le MoE existe (Qwen3-30B-A3B Q4, 18 Go) ; le blocage est la **résidence mono-GPU 16 Go**, relevé le 06/11 | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
141:6. **Sept dépendances manquantes.** `R11` prend en entrée les frontières de section de `R01` sans
150:l'avancement de la fiche (`spécifiée`, `prête`, `en cours`) et l'état de la mesure (`partiel`,
154:## 5. La frontière : ce qui est réellement non bloqué
161:| item | état | pourquoi c'est libre | la prochaine action |
172:## 6. Les priorités (instantané du 2026-10-29 ; la frontière vivante est § 5)
208:| **bloqués** | `A3.4`, `A5.4`, `B1.5` | ressource externe nommée : on prend la ligne suivante (`A6.2
… [136 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' docs/pilotage/backlog/dependances.md", "description": "Read dependances header and section 2"}`

  ```
# Le graphe des dépendances du backlog

> **Ce que ce document est.** Le **graphe** que l'index ne peut pas porter : pour chaque item des
> quatre chantiers (A, B, N, R), ce qu'il attend, ce qu'il débloque, et de **quel type** est
> l'arête. Il est **vérifié** par `tools/verifie_backlog.py` (arêtes mortes, cycles, priorités
> inversées, frontière) et **dessiné** dans
> [`backlog-dependances.svg`](../../schemas/backlog-dependances.svg).
>
> **Relevé du 2026-11-25.** 37 fiches, 1 ligne ouverte **sans fiche**, 43 arêtes dures,
> 3 plafonds. La roadmap donne l'ordre, l'index donne le statut, ce document donne le graphe ;
> les trois se contredisent s'ils sont écrits trois fois — d'où l'outil.

## 1. Trois types d'arête, et pourquoi un seul ne suffit pas

| type | clé de la fiche | ce que ça veut dire | effet |
|---|---|---|---|
| **dure** | `Dépend de` | l'artefact d'entrée n'existe pas encore | la fiche est bloquée, elle ne peut pas être mesurée |
| **douce** | `Plafonné par` | le travail peut avancer, le résultat est borné par autre chose | la fiche avance, son chiffre est plafonné |
| **fait** | `Contraint par` | un résultat déjà mesuré fixe le contrat | rien à attendre : la contrai
… [2284 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '148,215p' docs/pilotage/backlog/dependances.md", "description": "Read dependances sections 5 and 6"}`

  ```
Et un défaut de méthode, qui n'est pas dans le graphe : **le statut mélange deux axes** —
l'avancement de la fiche (`spécifiée`, `prête`, `en cours`) et l'état de la mesure (`partiel`,
`mesurée`). `N4` est à la fois « partiel » et « non bloqué » ; `B12.10` aussi. La disponibilité se
**calcule** (c'est ce que fait l'outil), elle ne se déclare pas dans un champ à deux sens.

## 5. La frontière : ce qui est réellement non bloqué

**Trois items** — c'est la file « jamais en attente » réelle. Une ligne **mesurée**, **bloquée**
ou dont une dépendance dure n'est pas levée n'y figure pas ; les lignes `bloquée` (B10.3 par le
négatif de B10.2bis, R44 par l'OCR) en sont exclues par leur statut. La sortie de
`python3 tools/verifie_backlog.py` est la **source** de cette liste.

| item | état | pourquoi c'est libre | la prochaine action |
|---|---|---|---|
| **A6.2** | partiel | `A6` est le programme, pas une arête ; le MoE 18,56 Go **tourne** (17,3 Go lus = le chargement) ; aucun blocage | le **flux** (le joint réel du graphe) |
| **N2** | en cours | `N1` acquis ; la **fenêtre 1 024** est la recette | la **porte propre (0,29)** ; R1.1/R1.2 |
| **N4** | partiel | aucune arête dure ; `N2` est un 
… [3510 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '70,100p' docs/pilotage/backlog/index.md; echo ---; grep -n \"A2.6\\|N3\\|fronti\" docs/pilotage/backlog/index.md", "description": "Read index backlog table and A2.6/N3"}`

  ```
## Les lignes ouvertes A/B/N

**17 fiches compactes.** Elles ne recopient pas les mesures : elles disent l'état, ce qui bloque, la porte et la
prochaine action. Les mesures sont dans `reports/` et dans l'archive de la roadmap.

| id | fiche | statut | prio | dépend de | ligne |
|---|---|---|---|---|---|
| N0.3b | [Parité de perplexité DRVM ↔ GGUF](N0.3b-parite-ppl.md) | mesurée | P1 | N0 | N0.3b |
| N2 | [Distillation native (50 000 séquences)](N2-distillation.md) | en cours | P1 | N1 | N2 |
| N4 | [Usage : SFT, service, sûreté](N4-usage-sft.md) | partiel | P1 | — | N4 |
| B10.2bis | [Décodeur à attention croisée](B10.2bis-decodeur-attention-croisee.md) | mesurée | P2 | — | B10.2bis |
| B10.3 | [Raisonnement sur `z` gelé](B10.3-raisonnement-z.md) | bloquée | P2 | B10.2bis | B10.3 |
| B12.10 | [Pipeline M1 → M4 → M8](B12.10-pipeline-m1-m4-m8.md) | mesurée | P2 | B12 | B12.10 |
| A3.4 | [Démonstration Colab](A3.4-colab.md) | bloquée | P3 | A3 | A3.4 |
| A5.4 | [Opérateur FPGA complet](A5.4-fpga.md) | bloquée | P3 | A5 | A5.4 |
| A6.2 | [Routage MoE appris](A6.2-moe-local.md) | partiel | P0 | — | A6.2 |
| B1.5 | [Prose scientifique (corpus humain)](B1.5-prose-scientifique.md) | bloqué
… [1319 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '52,72p' docs/pilotage/backlog/dependances.md", "description": "Read dependances table header rows"}`

  ```
## 3. Le graphe, par chantier

Les tables sont **générées** depuis les fiches (`python3 tools/verifie_backlog.py --tables`) : une
table recopiée à la main diverge au premier ajout. « Acquis » = la ligne est mesurée ou close, elle
ne demande aucun travail ; « sans fiche » = une ligne ouverte de la roadmap qui n'a pas encore de
contrat, donc pas de porte ni de contrôle négatif.

### A — le moteur

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **A2.6** | partiel | A2 (acquis) | — | — | [A2.6-ordonnanceur.md](A2.6-ordonnanceur.md) |
| **A3.2** | mesurée | A3 (acquis) | — | A3.3 | [A3.2-granularite.md](A3.2-granularite.md) |
| **A3.3** | mesurée | A3.2 (dure) | — | — | [A3.3-seuil.md](A3.3-seuil.md) |
| **A3.4** | bloquée | A3 (acquis) | bloqué : le compte et le runtime Colab | — | [A3.4-colab.md](A3.4-colab.md) |
| **A5.4** | bloquée | A5 (acquis) | bloqué : la carte Stratix V | — | [A5.4-fpga.md](A5.4-fpga.md) |
| **A6.2** | libre | A6 (acquis) | **pas** « aucun MoE local » : le MoE existe (Qwen3-30B-A3B Q4, 18 Go) ; le blocage est la **résidence mono-GPU 16 Go**, relevé le 06/11 | — | [A6.2-moe-local.md](A6.2-moe-local.md) |

… [194 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"installe_hooks\" --include=\"*.md\" --include=\"*.sh\" . | head -30; echo \"---ROOT---\"; ls -1 | head -40; echo \"---CONTRIB---\"; ls -1 CONTRIBUTING* 2>/dev/null", "description": "Find hooks command references"}`

  ```
./tools/tests/documents/corpus/code/continuite.md:138:Le hook `pre-commit` (`tools/installe_hooks.sh`) refuse un fait sans `en-cours` ; `--head` et `porte-etat.sh` signalent un état en retard.
./tools/installe_hooks.sh:2:# installe_hooks.sh — installe le hook pre-commit versionné (état + journal).
./journal/sessions/71d57f53-8b41-4220-84dd-7bb9eedc88d9/digest.md:25301:# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
./journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md:14652:Le hook `pre-commit` (`tools/installe_hooks.sh`) refuse un fait sans `en-cours` ; `--head` et `porte-etat.sh` signalent un état en retard.
./journal/sessions/0b69f616-5c75-4c34-b97a-ae05564812af/digest.md:537:# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
./journal/sessions/22e518ee-81b8-4081-ae1b-f0d7a777a1d7/digest.md:1070:# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
./journal/sessions/c3d0f0bd-e344-4600-a023-0ed50d25b48b/digest.md:4460:# Versionné dans tools/hooks/ et installé par tools/installe_hooks.sh : un hook qui
./journal/sessions/cf0456ab-e3f0-4f81-a4f5-bec4b3455f9f/digest.md:916:
… [5044 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"premi[èe]re contribution\\|Premi[èe]re contribution\\|contribuer\" --include=\"*.md\" . | head -30", "description": "Find first contribution path mentions"}`

  ```
./reports/rapport-e6-poids-lognormaux.md:83:  zéro (plancher 6,1e-6), donc un poids « élagué » continue de contribuer — n'est **pas** testée
./reports/rapport-exemples-tagger.md:64:coûtait un second appel sans contribuer, a été retiré (1 appel/phrase).
./journal/sessions/session-02ebc573-ec84-46cf-945c-cfd7d563a9fc/digest.md:943:./reports/traduction-eurlex-7b.json:276:    "sortie": "(24) Une Union plus forte et plus capable dans le domaine de la sécurité et de la défense contribuera positivement à la sécurité globale et transatlantique et complétera l'OTAN, qui reste, pour les États qui en font partie, la base de leur défense collective. L'Union s'engage à renforcer et approfondir davantage la coopération et l'engagement transatlantiques en matière de sécurité et de défense, avec pour objectif d'améliorer l'interopérabilité, de poursuivre la coopération industrielle et de garantir un accès réciproque aux technologies d'avant-garde avec des partenaires de confiance, renforçant également le GDETI. Cette Réglementation devrait contribuer à ces objectifs.",
./journal/sessions/session-02ebc573-ec84-46cf-945c-cfd7d563a9fc/digest.md:944:./reports/traduction-eurlex-3b.json:276:    "sortie"
… [5832 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"installe_hooks\" README.md REPRISE.md AGENTS.md docs/ 2>/dev/null", "description": "Find hook install docs outside journal"}`

  ```
docs/produit/demarrage.md:61:1. `bash tools/installe_hooks.sh` — installe le `pre-commit` versionné (état + journal) ;
  ```

- **bash** `{"command": "grep -n \"clone\\|sous-module\\|F1\\|attachement\\|contribution\\|Contribuer\\|contribuer\" docs/produit/demarrage.md README.md REPRISE.md | head -60", "description": "Grep quickstart labels and contribution path"}`

  ```
docs/produit/demarrage.md:4:> les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
docs/produit/demarrage.md:6:> clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
docs/produit/demarrage.md:17:git clone --recurse-submodules https://github.com/stephanedenis/drave.git
docs/produit/demarrage.md:21:> **Les sous-modules.** `tools/structures` (les données de S) et `tools/docwatch` sont des
docs/produit/demarrage.md:22:> sous-modules ; sur cette machine leurs URLs sont **locales** (`/home/stephane/...`) et Git
docs/produit/demarrage.md:24:> (`git -c protocol.file.allow=always clone --recurse-submodules …`), ou lancez
docs/produit/demarrage.md:25:> `git -c protocol.file.allow=always submodule update --init` après le clone. Le produit
docs/produit/demarrage.md:33:Le clone ne télécharge **pas** les sous-modules : `tools/docwatch` et `tools/structures`
docs/produit/demarrage.md:56:## 2 bis. Contribuer (dépôt de développement)
docs/produit/demarrage.md:58:Le clone public suffit pour le produit ; pour **contribuer**, il faut le dépôt de développement
docs/produit/demarrage.md:59:(sous-modules `tools/structures` et `tools/docwa
… [2264 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '280,320p' README.md", "description": "Read README start section"}`

  ```
**Sous-module.** `tools/docwatch/` est un dépôt Git indépendant, épinglé comme sous-module. Après un clone :
`git submodule update --init --recursive`. Ses évolutions se font là, puis le pointeur est
commité ici.

**Le vocabulaire, en trois lignes** : une **couche** est une couche de neurones ; un **étage** est un
niveau d'architecture ; une **unité de sens** est un élément de la RSN, jamais un « jeton ». Le glossaire : [`docs/theorie/glossaire.md`](docs/theorie/glossaire.md).

## Par où commencer

0. [`docs/theorie/parcours.md`](docs/theorie/parcours.md) — **les six parcours** (curieux 20 min, utilisateur 15, ingénieur 2 h, chercheur 1 h, agent 10, nouveau lecteur 15) : chaque profil a **son** chemin ;
1. [`docs/theorie/carte.md`](docs/theorie/carte.md) — **la carte** : trouver un sujet (un concept, un chantier, une phase)
   directement, fichier par fichier ;
1. [`docs/theorie/vision.md`](docs/theorie/vision.md) — la vision complète (le cœur et les cinq axes) ;
2. [`AGENTS.md`](AGENTS.md) — les règles non négociables ; **contribuer** : [`docs/produit/demarrage.md`](docs/produit/demarrage.md) § 2 bis ;
3. [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) — l'état courant, d
… [1880 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/demarrage.md", "offset": 1, "limit": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/produit/demarrage.md</path>
<type>file</type>
<content>
1: # Démarrage en 5 minutes
2: 
3: > **Ce que ce document est.** Le parcours le plus court pour installer **drave** et lancer
4: > les commandes. Il part d'un **clone public** et ne suppose aucun fichier du dépôt de
5: > développement. Chaque commande et chaque sortie ont été **rejouées le 2026-11-15** sur un
6: > clone neuf (commit **7f1519f**, Python **3.13.16**, pip **26.2.1**), sans clé DeepSeek.
7: > Le relevé complet, les temps et le contrôle négatif sont dans
8: > [`reports/rapport-quickstart.md`](../../reports/rapport-quickstart.md) et
9: > [`reports/quickstart.json`](../../reports/quickstart.json).
10: 
11: **Prérequis** : Python **3.10+**, `git`, un terminal. Aucun GPU, aucun modèle, aucune clé pour
12: le chemin par défaut : le produit est **CPU, hors ligne et déterministe**.
13: 
14: ## 1. Cloner
15: 
16: ```bash
17: git clone --recurse-submodules https://github.com/stephanedenis/drave.git
18: cd drave
19: ```
20: 
21: > **Les sous-modules.** `tools/structures` (les données de S) et `tools/docwatch` sont des
22: > sous-modules ; sur cette machine leurs URLs
… [5915 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"hook\\|pre-commit\\|garde-fou\\|Contribution\\|contribu\" REPRISE.md docs/produit/README.md README.md docs/methode/continuite.md 2>/dev/null | head -40", "description": "Grep hooks in entry points"}`

  ```
docs/produit/README.md:587:**Le coût.** **Un appel par phrase** (le tagger de syntagmes, qui était appelé sans contribuer,
README.md:294:2. [`AGENTS.md`](AGENTS.md) — les règles non négociables ; **contribuer** : [`docs/produit/demarrage.md`](docs/produit/demarrage.md) § 2 bis ;
docs/methode/continuite.md:89:| **écriture** | toute session écrit `en-cours`, **une à la fois** ; aucun fait (`reports/`, roadmap, backlog) ne se commite sans sa ligne (hook `pre-commit`) |
docs/methode/continuite.md:104:backlog) ne se commite sans sa ligne — `tools/verifie_etat_a_jour.py` le refuse (hook) et
docs/methode/continuite.md:139:`revue_documentation.py` ; le hook refuse un fait sans `en-cours`.
  ```

- **bash** `{"command": "grep -n \"F1\\|F2\\|F3\\|F4\\|F5\\|friction\" journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md | sed -n '1,40p'", "description": "Locate audit frictions in parent digest"}`

  ```
695:141: **contrôle négatif**, son **commit** et sa **fiche** : produit (**F1 0,7533 → 0,7902**,
700:146: re-mesurée au HEAD `b20a4c31` : **0,7902 / 0,7882** (F1), **238/239 / 234/239** (attachement).
835:78: | **B — l'intelligence** | **B13** | **B13 : 183/183, F1 0,7902, 238/239** ; le produit installable (roue, quickstart) ; le tagger 95,75 % ; D1–E2 ; le natif (le banc, la numpy) | **le palier 1** (le corpus épinglé) ; B10.3 bloqué |
2404:**État au 15/11 (nuit).** Semaine 2 close ; tag `semaine-2-2026-11-20` sur `73edb3dd` ; [rapport](../../reports/rapport-semaine-2.md). **État au 14/11 07 h 10.** B13 : **POS 86,25 %**, **F1 0,7902**, attachement **238/239** (0,9958), **1 span (`g017`)** ; **183/183** ; contrat **v2** (v1 lue) ; restitution **v3** (gold S **144/144**) ; **84 portes, 81/3** (`indice`, `melange`, `sessions`) ; [fiche `s065`](../../reports/rapport-s065.md).
3529:Q4. Mesuré : 94 portes, 91/3 au 25/11 (en-cours.md:68) ; A2.6 clos ; POS 86,25 % (95,75 % avec --tagger), F1 0,7902, attachement 238/239 (README.md:36-37) ; N2 2,4759/2,4373 ; 398 langues 0,9687. Bloqué : A3.4 (Colab), A5.4 (rig/ring), B1.5 (corpus), B10.3 (encodeur), R4.4 (scans), N5 gelé ; B13/R0.7 atten
… [10681 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' REPRISE.md", "description": "Read REPRISE entry point"}`

  ```
# Reprise — démarrer une session de travail

> **Check-list, pas un état.** L'état vit dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; le plan
> dans [`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) ; l'ancien index par module est archivé
> ([`docs/archive/etat-modules-2026-10-10.md`](docs/archive/etat-modules-2026-10-10.md)). Ce fichier ne dit que : quoi lire, quoi vérifier,
> quels pièges éviter, et où écrire. Le détail mesuré est dans [`reports/`](reports/) — **une fiche
> par expérience**. Version longue d'avant le 2026-10-10 :
> [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).

**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».

## 1. Les cinq premières minutes

```bash
date                                   # le fuseau réel (HNE en hiver, HAE en été) : on LIT l'horloge
git log --oneline -5                   # ce qui vient d'être f
… [4430 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"A6.2\\|Plafonn\\|Contraint\\|Bloqué\\|Dépend\" docs/pilotage/backlog/A6.2-moe-local.md; echo ---; grep -n \"def .*table\\|--tables\\|frontiere\\|frontière\" tools/verifie_backlog.py | head -30", "description": "Inspect fiche metadata and verifier table logic"}`

  ```
1:# A6.2 — Routage MoE appris (MoE local)
3:> **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4:> **Ligne de roadmap** : A6.2 · **Fiche de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md) (mesuré) ; il reste le **flux**
14:**A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de base), pas les experts ([fiche](../../../reports/rapport-a6.2-residence.md)). A6.1 et A6.3 ont rendu leurs négatifs ; il manque le **flux** — le joint réel du graphe (experts, hyper-connexions, frontières).
---
19:  6. il calcule la **frontière** : ce qui est réellement non bloqué aujourd'hui, et la
132:        # explicitement libre était exclue de la frontière (A6.2, 25/11).
260:def frontiere(noeuds: dict) -> list[str]:
506:def tables(noeuds: dict) -> str:
542:    ap.add_argument("--tables", action="store_true", help="imprime les tables du graphe")
550:    libres = frontiere(noeuds)
562:    print(f"  frontière ({len(libres)}) : {', '.join(libres) if libres else 'aucune'}")
  ```

- **bash** `{"command": "sed -n '110,145p' tools/verifie_backlog.py; echo '---TABLES---'; sed -n '470,535p' tools/verifie_backlog.py", "description": "Read verifier frontier and tables logic"}`

  ```
noeuds: dict[str, dict] = {}
    for p in fiches():
        c = champs(p)
        nid = id_de(p)
        titre = p.read_text(encoding="utf-8").splitlines()[0].lstrip("#").strip()
        titre = re.sub(r"^[A-Za-z0-9.]+ — ", "", titre)
        noeuds[nid] = {
            "titre": titre,
            "fiche": p.name,
            "statut": c.get("Statut", ""),
            "prio": c.get("Priorité", ""),
            "programme": c.get("Programme", nid[0]),
            "ligne": c.get("Ligne de roadmap", ""),
            "dures": liste(c.get("Dépend de")),
            "douces": liste(c.get("Plafonné par")),
            "faits": [
                f.strip() for f in re.split(r"[;]", c.get("Contraint par", "")) if f.strip()
            ],
            "bloque": c.get("Bloqué par", ""),
            "sans_fiche": False,
        }
        # « Bloqué par : aucun » n'est pas un blocage : sans cette normalisation, une fiche
        # explicitement libre était exclue de la frontière (A6.2, 25/11).
        if noeuds[nid]["bloque"].strip().lower().rstrip(".") in {"aucun", "aucune", "non", "—", "-"}:
            noeuds[nid]["bloque"] = ""
    for nid, (titre, deps, note) in SANS_FICHE.items():
        n
… [3346 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,10p' docs/pilotage/backlog/A2.6-ordonnanceur.md; echo '---'; sed -n '1,10p' docs/pilotage/backlog/N3-operations-natives.md", "description": "Read A2.6 and N3 fiche headers"}`

  ```
# A2.6 — Ordonnanceur : experts et tête

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : A · **Dépend de** : A2
> **Ligne de roadmap** : A2.6 · **Fiches de résultat** :
> [`placement-kv-8k`](../../../reports/rapport-placement-kv-8k.md) · [`branchement`](../../../reports/rapport-a2.6-branchement.md).
> **Résumé** : chaque opérateur là où son flux coûte le moins cher — et **seulement** là où
> la qualité le permet.

## Le besoin

---
# N3 — Opérations natives : de la mesure à la production

> **Statut** : mesurée · **Priorité** : P2 · **Programme** : N · **Dépend de** : N1
> **Ligne de roadmap** : N3 · **Fiches de résultat** :
> [`n4-porte-execution`](../../../reports/rapport-n4-porte-execution.md),
> [`n4-dessin-b`](../../../reports/rapport-n4-dessin-b.md),
> [`design-H`](../../../reports/rapport-design-H-profondeur-routee.md),
> [`n3.1-etat`](../../../reports/rapport-n3.1-etat.md),
> [`n3.2a-service`](../../../reports/rapport-n3.2a-service.md),
> [`n3.3a-routes`](../../../reports/rapport-n3.3a-routes.md),
  ```

- **bash** `{"command": "git log --oneline -12; echo '---'; git log --oneline -6 -- docs/produit/demarrage.md README.md docs/pilotage/backlog/A6.2-moe-local.md docs/pilotage/backlog/dependances.md", "description": "Recent commits touching corrected docs"}`

  ```
e01af2b0b DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE
7e705d64f DOCS — RE-CONTRÔLE À FROID 8/10 : PALIER 1 « BUTTE » (PPL DE SUIVI, CRITÈRE = BANC), B13 SOUS-PROJET « CHAÎNE SÉMANTIQUE », J4 EN F1 ; T0 3 999/4 000
6754fe20b DOCS — UN NOUVEAU LECTEUR COMPREND LES CHANTIERS : LÉGENDE DES IDENTIFIANTS (A6.2, B13, J4, PALIER 1, LISTE-H, DSH, PORTE, FRONTIÈRE) DANS LA ROADMAP, PROFIL 6 « NOUVEAU LECTEUR », ENTRÉE « CHANTIER » (336 FICHES), SCHÉMA v2 DANS LE README ; T0 3 999/4 000
ec0281a1a DOCS — LA CARTE, LA ROADMAP ET LES RÉFÉRENCES SONT À JOUR : 3 BUDGETS TENUS (README, ROADMAP 9 559 → 5 404, RÉFÉRENCES), COMPTEURS 94 PORTES / 335 FICHES, CHRONIQUE 14–16/11 ARCHIVÉE, TROIS DOCS DATÉS MARQUÉS ; PORTES DOCUMENTAIRES VERTES
da63abd08 JOURNAL — LE LOT Q8 : LA TÊTE 2–3× LA SÉRIE, 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
5adfbeb29 GPU — LE LOT Q8 : LA TÊTE 2–3× LE NOYAU WARP ET 14× LE CPU ; LE NOYAU RESTE BORNÉ PAR LE CALCUL (170 GMAC/s)
37758e57c JOURNAL — GROS MODÈLES SPIKE : LE NORD 1,
… [2479 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_backlog.py --tables 2>/dev/null | sed -n '/### A —/,/### B —/p'", "description": "Print generated A table for comparison"}`

  ```
### A — le moteur

| item | état | dépend de (dure) | plafond / contrainte | débloque | fiche |
|---|---|---|---|---|---|
| **A2.6** | mesurée | A2 (acquis) | — | — | [A2.6-ordonnanceur.md](A2.6-ordonnanceur.md) |
| **A3.2** | mesurée | A3 (acquis) | — | A3.3 | [A3.2-granularite.md](A3.2-granularite.md) |
| **A3.3** | mesurée | A3.2 (dure) | — | — | [A3.3-seuil.md](A3.3-seuil.md) |
| **A3.4** | bloquée | A3 (acquis) | bloqué : le compte et le runtime Colab | — | [A3.4-colab.md](A3.4-colab.md) |
| **A5.4** | bloquée | A5 (acquis) | bloqué : l'accès au rig (4 cartes + ring 40G + Ethernet dédiés, à bringup) et le programme RTL | — | [A5.4-fpga.md](A5.4-fpga.md) |
| **A6.2** | partiel | — | — | — | [A6.2-moe-local.md](A6.2-moe-local.md) |
| **A8.0** | mesurée | A8 (acquis) | — | A8.3 | [A8.0-portes-ppl.md](A8.0-portes-ppl.md) |
| **A8.3** | mesurée | A8.0 (dure) | — | — | [A8.3-defaut.md](A8.3-defaut.md) |

### B — l'intelligence
  ```

- **bash** `{"command": "git show --stat e01af2b0b | head -40; echo '---DIFF-README/DEMARRAGE---'; git show e01af2b0b -- README.md docs/produit/demarrage.md | head -160", "description": "Inspect correction commit diff"}`

  ```
commit e01af2b0b6f621d6a21491f06d7a57649b47721d
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 22:01:31 2026 -0500

    DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE

 AGENTS.md                                          |    9 +-
 README.md                                          |    6 +-
 REPRISE.md                                         |   21 +-
 docs/README.md                                     |    4 +-
 docs/methode/contexte.md                           |   40 +-
 docs/pilotage/backlog/A2.6-ordonnanceur.md         |   16 +-
 docs/pilotage/backlog/A6.2-moe-local.md            |   12 +-
 docs/pilotage/backlog/dependances.md               |   22 +-
 docs/pilotage/backlog/index.md                     |    4 +-
 docs/pilotage/en-cours.md                          |   23 +-
 docs/pilotage/references-non-regression.md         |    4 +-
 docs/pilotage/roadmap.md                           |    8 +-
 docs/produit/demarrage.md                          |   22 +-
 docs/schemas/README.md            
… [5773 caractères tronqués]
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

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
    1 000) ; on s'arrête sur un résultat mesuré, écrit, committé, ou un blocage. Les tâches
    indépendantes : **sous-agents** (2–4), sans toucher `en-cours`/`roadmap`/`AGENTS` ; ils
    rendent un **diff**. **État** : une session écrit `en-cours` à la fois ; aucun fait
    sans sa ligne (hook `verifie_etat_a_jour.py`). Git : `git add` explicite. La clôture met `en-cours` à jour (≤ 2 000 mots).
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

> **Le contexte est un budget.** Par défaut : `AGENTS.md` + `en-cours` + **un** document de tâche
> ([`docs/methode/contexte.md`](docs/methode/contexte.md) ; vérifier `tools/taille_documents.py`).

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

- **bash** `{"command": "git show e01af2b0b -- REPRISE.md docs/pilotage/backlog/dependances.md | sed -n '1,170p'", "description": "Inspect REPRISE and dependances corrections"}`

  ```
commit e01af2b0b6f621d6a21491f06d7a57649b47721d
Author: Stéphane <stephane@localhost>
Date:   Wed Nov 25 22:01:31 2026 -0500

    DOCS — EMBARQUEMENT HUMAIN ET AGENT : A6.2 PRENABLE (FRONTIÈRE A6.2, N2, N4), A2.6/N3 MESURÉS, T0 SANS « EN-COURS FACULTATIF », DÉTENTEUR DE L'ÉTAT, HOOKS ET PREMIÈRE CONTRIBUTION, QUICKSTART LABELLISÉ, 10 FAMILLES DE GLOSSAIRE

diff --git a/REPRISE.md b/REPRISE.md
index 3ce34ccce..20b985fa4 100644
--- a/REPRISE.md
+++ b/REPRISE.md
@@ -7,10 +7,15 @@
 > par expérience**. Version longue d'avant le 2026-10-10 :
 > [`journal/2026-10-10/reprise-historique.md`](journal/2026-10-10/reprise-historique.md).
 
+**Vous arrivez ?** Ce fichier est la **check-list d'une session**, pas une introduction. Le parcours
+est [`docs/theorie/parcours.md`](docs/theorie/parcours.md) (profil 6) ; le produit
+[`docs/produit/demarrage.md`](docs/produit/demarrage.md) ; le vocabulaire
+[`docs/pilotage/roadmap.md`](docs/pilotage/roadmap.md) § « Lire les identifiants ».
+
 ## 1. Les cinq premières minutes
 
 ```bash
-date                                   # HAE (EDT, UTC−4) : on LIT l'horloge, on ne la suppose pas
+date                                   # le fuseau réel (HNE en hiver, 
… [6506 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | head -20; echo \"[status exit: $?]\"", "description": "Confirm working tree untouched"}`

  ```
M  AGENTS.md
M  docs/methode/portes.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/references-non-regression.md
M  docs/pilotage/roadmap.md
M  docs/theorie/glossaire.md
M  docs/theorie/parcours.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
[status exit: 0]
  ```

- **bash** `{"command": "sed -n '44,50p' docs/pilotage/backlog/dependances.md; echo ---; sed -n '84,88p' docs/pilotage/en-cours.md", "description": "Confirm exact citations"}`

  ```
Trois chiffres se lisent sur le graphe.

- **La profondeur est 5** : `R01 → R02 → R03 → R31 → R32 → R51`. C'est le chemin le plus long du
  backlog ; tout le reste est plus court.
- **La frontière fait 3 items** : le « jamais en attente » n'est pas une file d'un seul élément.
- **Le chemin critique passe par le banc** (`R03`) : `R04`, `R05`, `R06`, `R31`, `R51` en dépendent.
  Le banc n'est pas un instrument parmi d'autres, c'est le nœud par lequel tout le reste se mesure.
---
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **le palier 1** (corpus épinglé) ; **`liste-h` dans DRVM** ; la porte propre (0,29) |
| **R — le lecteur** | **J4** | J4 (décision humaine) ; Panini (26 signatures externes) | **J4** ; Panini ; R2/R3 attendent N5/N4 |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **37 fiches, 43 arêtes, 3 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |
  ```

- **bash** `{"command": "git diff --cached -- docs/pilotage/en-cours.md docs/pilotage/roadmap.md | head -80", "description": "Check concurrent edits to state docs"}`

  ```
diff --git a/docs/pilotage/en-cours.md b/docs/pilotage/en-cours.md
index 63a238b65..7afba761d 100644
--- a/docs/pilotage/en-cours.md
+++ b/docs/pilotage/en-cours.md
@@ -70,7 +70,7 @@
 | documents de `docs/` | **134** (hors archive et README) | `docs/**/*.md` |
 | coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
 | sessions / mandats | **240** / **15** | `python3 tools/audit_sessions.py` |
-| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` |
+| dernière passe | **25/11 05 h 00** : **94** portes, **91/3** — `indice` (876 s) et `melange` (110 s) structurelles, `sessions` **rouge de circonstance** (heartbeat rafraîchi, **rejouée verte après la passe**) ; `coalescence` verte | `work/portes-1125-05h00/registre.txt` — lire `awk '$1 ~ /^porte-/ && $2'` |
 
 ## Les chantiers et leurs bloquants
 
diff --git a/docs/pilotage/roadmap.md b/docs/pilotage/roadmap.md
index 96b5878ec..ad0f94dd5 100644
--- a/docs/pilotage/road
… [563 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '5706,5790p' journal/sessions/3133b0ff-561f-41d4-9134-ed8afc4a55b0/digest.md", "description": "Read parent verification of corrections"}`

  ```
⏵ Vérification des corrections F1–F5 et de la frontière recalculée

- **bash** `{"command": "python3 tools/verifie_backlog.py 2>&1 | tail -4; python3 tools/revue_documentation.py 2>&1 | tail -2; python3 tools/taille_documents.py 2>&1 | tail -2; python3 tools/verifie_en_cours.py 2>&1 | tail -2", "description": "Verify backlog, review, budgets, state", "timeoutMs": 180000}`

  ```
profondeur 5 : R01 → R02 → R03 → R31 → R32 → R51
  frontière (3) : A6.2, N2, N4

✅ le graphe est cohérent : aucune arête morte, aucun cycle, aucune priorité inversée.
  revue de documentation · 859 fiche(s) · 1242 JSON · 134 doc(s) · 94 porte(s) · 8 chapitre(s)
  ✅ tout passe : classement, structure, annotation, fraîcheur, compteurs, cohérence, vocabulaire, navigation

  ✅ tous les documents chargeables sont dans leur budget et ont un résumé.
  en-cours · 1599 mots · 7 sections · 2 session(s) · 10 puces · 5 questions
  ✅ état court, structuré, multi-session et reprenable
  ```

- **bash** `{"command": "bash tools/porte-tableaux.sh 2>&1 | tail -3; python3 tools/verifier_schemas.py 2>&1 | tail -2", "description": "Verify tables and schemas", "timeoutMs": 120000}`

  ```
✅ 2027 fichier(s) : chaque tableau a le
… [3300 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"contribu\\|hook\\|6 lignes\\|six lignes\" docs/theorie/parcours.md README.md REPRISE.md | head -20", "description": "Final check for contribution path elsewhere"}`

  ```
README.md:294:2. [`AGENTS.md`](AGENTS.md) — les règles non négociables ; **contribuer** : [`docs/produit/demarrage.md`](docs/produit/demarrage.md) § 2 bis ;
  ```

### 🤖 Assistant

⏵ Envoi du verdict des 5 points au parent

- **send_message** `{"agent_id": "3133b0ff-561f-41d4-9134-ed8afc4a55b0", "message": "RE-VÉRIFICATION CIBLÉE DES 5 POINTS (lecture seule ; aucun fichier modifié)\n\n**1. A6.2 prenable — CORRIGÉ.** Statut unique « partiel », sans blocage : `A6.2-moe-local.md:3` « Statut : partiel … Bloqué par : aucun » ; `backlog/index.m … [2307 caractères tronqués]`

  ```
message delivered to agent 3133b0ff-561f-41d4-9134-ed8afc4a55b0
  ```

### 🤖 Assistant

⏵ Rédaction du verdict final, lecture seule respectée

**1. A6.2 prenable — corrigé.** Statut unique « partiel », sans blocage : `A6.2-moe-local.md:3` « Statut : partiel … Bloqué par : aucun » ; `backlog/index.md:86` « partiel | P0 | — » ; `en-cours.md:82` ligne ouverte A6.2, prochaine action « le flux » ; `roadmap.md:71` « 1. A — A6.2 : le flux ». Oui, A6.2 se lit comme libre. Réserve : la ligne A d'`en-cours` cite A3.4/A5.4 dans « bloquant » (autres lignes) et `dependances.md:68` garde « le blocage est la résidence mono-GPU 16 Go, relevé le 06/11 ».

**2. Frontière — corrigé (frontière) ; §2 périmée.** `verifie_backlog.py` : « fiches 37 · lignes sans fiche 1 · arêtes dures 43 · plafonds 3 » ; « frontière (3) : A6.2, N2, N4 ». Même compte que `dependances.md:48` « La frontière fait 3 items », §5 (A6.2/N2/N4) et `en-cours.md:87` « 37 fiches, 43 arêtes, 3 à la frontière ». A2.6 et N3 exclus : §5 « A2.6 et N3 sont mesurés ». Mais §2 diverge : A2.6 y est « partiel » (fiche/index : « mesurée ») et A6.2 « libre » avec la phrase 16 Go ; `--tables` imprime A2.6 « mesurée », A6.2 « partiel / — ».

**3. Quickstart — corrigé.** `demarrage.md:72` « ## 3. Les commandes (sorties d'un clone sans sous-module) » ; note :74-78 « clone public » vs « dépôt de développement » ; :118 « Clone sans tools/structures : F1 81,88 %, attachement 88,70 % ; le dépôt de développement rend F1 79,02 %, attachement 99,58 % ». Les deux jeux sont explicites (aussi :94 pour `rôle=agent`).

**4. Hooks — corrigé.** `bash tools/installe_hooks.sh` figure à `demarrage.md:61`, § 2 bis « Contribuer (dépôt de développement) », étape 1 ; `README.md:294` y renvoie. Absent de REPRISE §1, mais le point d'entrée existe.

**5. Première contribution — partiel.** Le chemin est `demarrage.md:56-70` § 2 bis : hooks → lire AGENTS/en-cours/un doc → `verifie_backlog.py` → 4 vérifications + commit (≈5 lignes). Mais README n'a qu'un lien d'une ligne (:294), pas l'encadré de 6 lignes prévu ; le chemin ne donne pas la commande du dépôt de développement (sous-modules) et ne nomme aucune première tâche (« choisir une ligne non bloquée »). Ni tout à fait unique, ni exécutable de bout en bout.

**Note : 8/10 « prêt à contribuer ».** 4/5 corrigés. Les 2 plus fragiles : **(1)** le chemin première contribution (partiel, hors README, sans clone dev ni tâche nommée) ; **(2)** `dependances.md` §2, table manuelle périmée qui réintroduit les contradictions A2.6/A6.2 que §5 et les fiches ont corrigées.

