# Session DSH — relecture

- identifiant : `466fc2ad-b8da-4c43-9f38-97f2602b1f72`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-26 18:07:23
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris DEUX nouveaux fichiers, rien d'autre, aucun commit : `reports/rapport-boucle-raisonnement.md` (la fiche) et `reports/boucle-raisonnement.json` (les données brutes). Réponds en français.

CONVENTIONS (à respecter absolument). Lis `docs/methode/resultats.md` : une fiche porte le chiffre, la mesure, le dispositif, le **contrôle négatif**, et **ce qui pourrait la rendre fausse**. Style : français, titres `#` et `##`, tableaux markdown, liens relatifs, aucun ASCII art. Regarde `reports/rapport-gpu-lot.md` comme modèle de ton et de structure (en-tête en citation avec Ligne de roadmap, Date, Verdict, Dispositif, Données). Ne touche ni `en-cours`, ni `roadmap`, ni `AGENTS.md`, ni `journal/`, ni `reports/INDEX.md` (l'index est régénéré par le parent).

LES FAITS (mesurés, ne les invente pas, ne les arrondis pas au-delà de ce qui est donné).
Session DSH `f0a900f6-8039-4d1e-b9c5-c2526111472c`, modèle `deepseek-flash`, `reasoningEffort: max`, `maxTokens: 256 000`, pas d'échéance murale (le délai d'inactivité du flux est 300 s et ne se déclenche jamais puisque des tokens arrivent). Trace : `~/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-.../session.v4.jsonl.zstd`.
Trois pas dégénérés, tous dans des boucles de répétition (« **the **the **the **the ») :
- tour 11 pas 5, 25/11 13:05 → 21:52 : **8,79 h**, **18 189** tokens de raisonnement, **0,6 tok/s**, **89,0 %** de répétition, délai moyen **1 739 ms**, max **57 238 ms** ; 8 099 mots « **the » sur 8 993 (90,1 %) ; 8 008 occurrences du 4-gramme.
- tour 12 pas 3, 25/11 21:58 → 22:49 : **50 min 53 s**, **10 494** tokens, **3,4 tok/s**, **71,5 %**, moyen 291 ms, max 11 314 ms. Ce pas **sort** de la boucle et émet son appel d'outil.
- tour 12 pas 4, 25/11 22:49 → 26/11 17:07 : **18,30 h**, **25 245** tokens, **0,4 tok/s**, **97,4 %**, moyen **2 610 ms**, max **81 570 ms** ; 12 315 mots « **the » sur 12 591 (97,8 %) ; 12 237 occurrences du 4-gramme.
Progression du délai inter-token par décile, pas de 13:05 : 11,3 → 37,3 → 201,6 → 507,3 → 949,1 → 1 455,3 → 2 334,8 → 3 238,6 → 3 566,6 → 5 080,8 ms. Pas de 22:49 : 34,6 → 185,3 → 513,7 → 961,0 → 1 589,6 → 2 351,2 → 3 087,3 → 4 435,6 → 5 724,8 → 7 217,7 ms. Dès que le modèle sort de la boucle (fin du pas de 21:58), le délai retombe à 7,3 ms/token : la lenteur suit la boucle, pas la machine.
Contrôle négatif : sur les **266** pas de raisonnement de la session, **263 ne sont pas signalés** ; **242 durent moins d'une minute** ; la répétition des pas normaux est de 0,3 à 1,7 % (max 6,6 %). L'outil `tools/garde_boucle.py` (déjà écrit, ne le modifie pas) signale exactement les 3 pas ci-dessus avec `rc=1` et les 263 autres avec `rc=0`. Dispositif de contrôle : trace de la même session, mêmes seuils (durée > 300 s, répétition > 30 %, délai moyen > 2 000 ms).
Cause de porte : `maxTokens` 256 000 + `reasoningEffort` max, sans échéance ; ce n'était ni un outil bloqué (368 appels / 368 résultats) ni le réseau (les tokens continuaient d'arriver, de plus en plus espacés).
Ce qui pourrait rendre la fiche fausse : la répétition est une heuristique de 4-grammes (un texte légitimement répétitif, un tableau recopié, pourrait être signalé — le seuil 30 % est haut, mais c'est un seuil) ; les délais `dt` sont mesurés **côté client** (un client bloqué ressemblerait à un modèle lent) ; une seule session, un seul modèle, une seule configuration ; les deux messages ont été tronqués par l'abandon de l'humain (`interrupted: true`), donc le débit mesuré est celui du flux reçu, pas celui du serveur.

LA FICHE doit contenir : un titre qui porte le chiffre (« 27 h dans deux pas… »), l'en-tête (ligne : « — (méthode DSH) », date 2026-11-26, verdict, dispositif, données), « Ce qui est mesuré » (tableau des 3 pas), « La progression du délai » (les deux séries de déciles), « Le contrôle négatif » (263/266), « La cause de porte », « Ce que ça change » (la règle des 30 min de `AGENTS.md`, l'outil `tools/garde_boucle.py`, le plafond `maxTokens` 32 768 du profil DSH), « Ce qui pourrait la rendre fausse ». Chaque chiffre doit être dans le JSON aussi.

LE JSON : objet avec `date`, `ligne`, `session`, `modele`, `reglages` (reasoningEffort, maxTokens), `pas` (liste des 3 avec durée_s, tokens, tok_s, repetition, delai_moyen_ms, delai_max_ms, 4gramme, occurrences), `controle` (pas_total 266, signales 3, propres 263, duree_sous_1_min 242, repetition_max_pas_propres 0.066), `outil` ("tools/garde_boucle.py"), `seuils`, `verdict`.

Vérifie : `python3 -c "import json;json.load(open('reports/boucle-raisonnement.json'))"`, les liens relatifs de la fiche, et que la fiche ne dépasse pas 120 lignes. Rends le contenu des deux fichiers (ou leur chemin + les 10 premières lignes) et la sortie des vérifications.
Your parent agent id is "757b47b5-f578-4090-a0a9-84794bf7e342". Before you finish, send your result to that agent with send_message({ agent_id: "757b47b5-f578-4090-a0a9-84794bf7e342", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture des conventions et du modèle de fiche

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-gpu-lot.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/resultats.md</path>
<type>file</type>
<content>
1: # Ce qu'un résultat doit porter
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant d'écrire une fiche**, un JSON de
4: > résultats, ou un message de commit.
5: 
6: ## Les cinq pièces d'un résultat
7: 
8: 1. **Le chiffre** — la valeur, avec son [unité](../theorie/glossaire/entrees/unite.md) et son arrondi utile (jamais plus de chiffres que l'instrument n'en
9:    [porte](../theorie/glossaire/entrees/porte.md)) ;
10: 2. **La mesure qui le produit** — le calcul exact, la métrique ([chrF](../theorie/glossaire/entrees/chrf.md), précision, rappel, [AUC](../theorie/glossaire/entrees/auc.md)…), et ce qu'elle ne
11:    mesure pas ;
12: 3. **Le dispositif** — quel [corpus](../theorie/glossaire/entrees/corpus.md) (et sa provenance), quel modèle (taille, [quantification](../theorie/glossaire/entrees/quantification.md), date de coupure),
13:    quelles **couches de neurones** sondées, quel découpage, **quelle unité de mesure** (unité de sens ou unité
14:    grammaticale ; si c'est un [jeton](../theorie/glossaire/entrees/jeton.md), le dire co
… [2865 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-gpu-lot.md</path>
<type>file</type>
<content>
1: # Le lot Q8 sur GPU — la tête 2–3× le noyau warp et 14× le CPU ; le noyau reste borné par le calcul
2: 
3: > **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-25 ·
4: > **Verdict** : ✅ le noyau **lot** (`tete_q8_lot`) fait **2,0–3,1×** le noyau warp série et
5: > **~14×** le CPU sur la tête 151 936 × 896 du Qwen 0,5B ; ✅ exact (écart 2–3·10⁻⁷, l'ordre de
6: > la somme flottante) ; ⚠️ le gain reste **loin** du 64× de la bande passante — le noyau est
7: > **borné par le calcul** (170 GMAC/s), la suite est le `__dp4a` / les tenseurs INT8, le lot du
8: > modèle complet et la tuile LIF.
9: >
10: > **Dispositif** : GPU 1 = Quadro RTX 5000 (16 Go, sm_75) ; moteur `drave-core` (Rust,
11: > `drave_gpu.ptx` clang) ; tête Qwen2.5-0.5B-Q8_0, 151 936 × 896, 28 blocs de 32 ; noyau série
12: > `tete_q8_warp` (une warp par ligne) ; noyau lot `tete_q8_lot` (tuile de 32 lignes en mémoire
13: > partagée, 256 fils, B jetons) ; CPU 20 fils ; contrôle = sorties série (le même produit
14: > entier, seul l'ordre de la somme flottante change).
15: > **Données*
… [3616 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de l'outil de garde et des exemples JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | head -50 && echo \"---\" && ls -la tools/garde_boucle.py && echo \"---\" && wc -l tools/garde_boucle.py", "description": "Lister reports et vérifier l'outil"}`

  ```
07
07-mesures-couche-commune.md
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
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
aiguille-30b.md
aiguille-gpt-oss.md
alerte-ppl-73m.json
alignement-3b.json
alignement-7b.json
alignement-verne.md
analyse-litteraire.json
archive
atomes-niveaux.json
atomes-prediction.json
atomes-prediction-mesures.json
b102bis-capacite.json
---
-rw-------. 1 stephane stephane 16060 26 nov 18:07 tools/garde_boucle.py
---
348 tools/garde_boucle.py
[stderr]
ls: write error: Broken pipe
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/garde_boucle.py", "description": "Lire le début de garde_boucle.py"}`

  ```
#!/usr/bin/env python3
"""garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.

POURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé
8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien
produire : le modèle répétait « **the **the **the … » (90 % puis 98 % des mots)
et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ;
seul l'Échap de l'humain a clos les deux pas, 27 h plus tard. Cet outil relit une
trace DSH et signale ces pas avant qu'ils ne coûtent une nuit.

Par pas (turn/step) : tokens = len(dt) du flux `reasoning-chunks` ; durée =
somme(dt)/1000 s ; débit = tokens/durée ; délais moyen et max ; part de
répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / mots du
raisonnement, occurrences sans chevauchement (sinon une boucle de 4 mots se
compterait 4 fois par bloc). Sous 50 mots, la part n'est pas interprétable : 0.
Un pas est signalé (⚠) si durée > 300 s OU répétition > 0,30 OU délai moyen >
2 000 ms.

Options : --seuil-secondes, --seuil-repetition, --json, --toutes, --help.
Sortie : tableau (tour, pas, heure, durée, tokens, tok/s, rép., verdict), détail
des signal
… [2176 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la garde sur la trace réelle pour recouper les chiffres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la ~/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/ 2>&1 | head", "description": "Vérifier la trace de session"}`

  ```
total 2776
drwx------. 1 stephane stephane      66 24 nov 20:10 .
drwx------. 1 stephane stephane   20592 26 nov 18:07 ..
-rw-r--r--. 1 stephane stephane       0 25 nov 21:54 session.lock
-rw-------. 1 stephane stephane 2839815 26 nov 17:08 session.v4.jsonl.zstd
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 300 python3 tools/garde_boucle.py 2>&1 | head -60; echo \"RC=$?\"", "description": "Lancer garde_boucle sans argument"}`

  ```
usage: garde_boucle.py [-h] [--seuil-secondes S] [--seuil-repetition PART]
                       [--json] [--toutes]
                       [TRACE]
garde_boucle.py: error: indiquez une TRACE ou --toutes (voir --help)
RC=0
  ```

### 🤖 Assistant

⏵ Exécution de l'outil sur la trace f0a900f6

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 600 python3 tools/garde_boucle.py ~/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd > /tmp/garde.out 2>&1; echo \"RC=$?\"; tail -40 /tmp/garde.out",  … [64 caractères tronqués]`

  ```
RC=1
  garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms
  tour   pas  heure              durée   tokens   tok/s     rép.  verdict
     2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok
     2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok
     3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok
     4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok
     5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok
     6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok
     6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok
     8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok
    10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok
    10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok
    10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok
    10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok
    10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok
    10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok
    10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 
… [747 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recoupement des délais et de la répétition maximale en JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 600 python3 tools/garde_boucle.py --json ~/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd > /tmp/garde.json 2>/tmp/garde.err; echo \"RC=$?\"; python … [228 caractères tronqués]`

  ```
RC=1
<class 'dict'> ['outil', 'genere', 'seuils', 'sessions', 'total']
{"outil": "garde_boucle", "genere": "2026-11-26T18:08:03", "seuils": {"secondes": 300.0, "repetition": 0.3, "delai_moyen_ms": 2000.0}, "sessions": [{"trace": "/home/stephane/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c2526111472c/session.v4.jsonl.zstd", "session": "f0a900f6", "ignores": 45, "pas": [{"tour": 1, "pas": 1, "debut_ms": 1795569327756, "tokens": 275, "duree": 1.94, "moyen_ms": 7.054545454545455, "max_ms": 220, "mots": 196, "repetition": 0.04081632653061224, "occurrences": 2, "motifs": [], "tok_s": 141.75, "signale": false, "debut": "24/11 20:15"}, {"tour": 1, "pas": 2, "debut_ms": 1795569332202, "tokens": 121, "duree": 0.742, "moyen_ms": 6.132231404958677, "max_ms": 115, "mots": 77, "repetition": 0.05194805194805195, "occurrences": 1
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/garde.json'))\ns=d['sessions'][0]\npas=s['pas']\nprint(\"n pas\", len(pas), \"total\", d['total'])\nsig=[p for p in pas if p['signale']]\nprint(\"signales\", len(sig))\nfor p in s … [509 caractères tronqués]`

  ```
n pas 266 total {'sessions': 1, 'pas': 266, 'signales': 3, 'pire': {'tour': 12, 'pas': 4, 'debut_ms': 1795664965126, 'tokens': 25245, 'duree': 65878.401, 'moyen_ms': 2609.562329174094, 'max_ms': 81570, 'mots': 12591, 'repetition': 0.9737113811452625, 'occurrences': 3065, 'motifs': ['durée', 'répétition', 'délai'], 'tok_s': 0.38, 'signale': True, 'debut': '25/11 22:49', 'session': 'f0a900f6'}}
signales 3
{'tour': 11, 'pas': 5, 'debut': '25/11 13:05', 'duree': 31639.567, 'tokens': 18189, 'tok_s': 0.57, 'repetition': 0.8904703658400979, 'moyen_ms': 1739.4890868107098, 'max_ms': 57238, 'mots': 8993, 'occurrences': 2002, 'motifs': ['durée', 'répétition']}
{'tour': 12, 'pas': 3, 'debut': '25/11 21:58', 'duree': 3053.229, 'tokens': 10494, 'tok_s': 3.44, 'repetition': 0.7151491518814583, 'moyen_ms': 290.9499714122356, 'max_ms': 11314, 'mots': 5129, 'occurrences': 917, 'motifs': ['durée', 'répétition']}
{'tour': 12, 'pas': 4, 'debut': '25/11 22:49', 'duree': 65878.401, 'tokens': 25245, 'tok_s': 0.38, 'repetition': 0.9737113811452625, 'moyen_ms': 2609.562329174094, 'max_ms': 81570, 'mots': 12591, 'occurrences': 3065, 'motifs': ['durée', 'répétition', 'délai']}
propres 263 rep max 0.148148148
… [64 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"décile\\|decile\\|10 494\\|18189\\|18 189\" --include=*.py --include=*.md --include=*.json tools/ reports/ docs/ scripts/ 2>/dev/null | head -20", "description": "Chercher un script de déciles existant"}`

  ```
reports/rapport-sommeil-selection.md
reports/atomes-prediction-mesures.json
reports/atomes-prediction.json
reports/localite-poids-27b.json
reports/rapport-localite-poids-27b.md
reports/rapport-final-bonsai-ternaire.md
docs/theorie/deux-entropies.md
  ```

### 🤖 Assistant

⏵ Vérification directe des comptes de 4-grammes et des déciles dans la trace

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '80,348p' tools/garde_boucle.py", "description": "Lire le reste de garde_boucle.py"}`

  ```
i += 4
        else:
            i += 1
    return (4.0 * occurrences / n if n >= MIN_MOTS else 0.0), occurrences, n

def analyser(chemin: Path) -> tuple[list[dict], list[str], int]:
    """Reconstruit les pas depuis les événements `assistant/message`."""
    texte, avert = lire(chemin)
    pas: dict[tuple[int, int], dict] = {}
    ignores = invalides = 0
    for ligne in texte.splitlines():
        if not ligne.strip():
            continue
        try:
            evenement = json.loads(ligne)
        except json.JSONDecodeError:
            invalides += 1
            continue
        if not isinstance(evenement, dict) or evenement.get("type") != "assistant/message":
            continue
        donnees = evenement.get("data")
        if not isinstance(donnees, dict):
            continue
        tour, etape = donnees.get("turn"), donnees.get("step")
        if not isinstance(tour, int) or not isinstance(etape, int):
            continue
        message = donnees.get("message")
        contenu = message.get("content") if isinstance(message, dict) else None
        raisonnement = "".join(
            (bloc.get("text") or "") for bloc in (contenu or [])
            if isinstance(bl
… [10536 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif_boucle.py <<'PY'\nimport json, re, sys\nfrom pathlib import Path\nsys.path.insert(0,'tools')\nimport garde_boucle as g\n\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8 … [2372 caractères tronqués]`

  ```
=== tour 11 pas 5
  mots 8993 | 'the' 8460 (94.1 %)
  top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 18189 (89.1 %) | non chev: 2002 (89.0 %) mots couverts 8008
  tokens 18189 duree_s 31639.567 tok_s 0.57
  moyen_ms 1739.5 max_ms 57238
  deciles_ms [0, 0, 0, 0, 0, 1, 1, 1, 3456, 57238]
  p50 0
=== tour 12 pas 3
  mots 5129 | 'the' 4368 (85.2 %)
  top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 10494 (71.6 %) | non chev: 917 (71.5 %) mots couverts 3668
  tokens 10494 duree_s 3053.229 tok_s 3.44
  moyen_ms 290.9 max_ms 11314
  deciles_ms [0, 0, 0, 0, 0, 1, 1, 1, 458, 11314]
  p50 0.0
=== tour 12 pas 4
  mots 12591 | 'the' 12410 (98.6 %)
  top 4-gramme ('**the', '**the', '**the', '**the') chevauche: 25245 (97.2 %) | non chev: 3065 (97.4 %) mots couverts 12260
  tokens 25245 duree_s 65878.401 tok_s 0.38
  moyen_ms 2609.6 max_ms 81570
  deciles_ms [0, 0, 0, 0, 0, 1, 1, 1, 6366, 81570]
  p50 0
  ```

### 🤖 Assistant

⏵ Débogage des comptes (variable réutilisée) et distribution des délais

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif2.py <<'PY'\nimport json, sys\nfrom pathlib import Path\nfrom collections import Counter\nsys.path.insert(0,'tools')\nimport garde_boucle as g\n\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitH … [2334 caractères tronqués]`

  ```
=== (11, 5) variantes: [(18189, 54089)]
  tokens 18189 mots 8993 gram 8990 | **the 8099 (90.1 %) | the 8443 (93.9 %)
  top4 ('**the', '**the', '**the', '**the') cnt 8008 (89.08 % des 4-grammes)
  outil: rep 0.8905 occ 2002 mots 8993
  N 18189 zeros 10116 (55.6 %) somme_s 31639.6
  déciles [0, 0, 0, 0, 0, 1, 1, 1, 3456, 57238]
  sans zéros: n 8073 moyen 3919.2 déciles [1, 1, 1, 1, 1, 2, 248, 5175, 16813, 57238]
=== (12, 3) variantes: [(10494, 31027)]
  tokens 10494 mots 5129 gram 5126 | **the 3931 (76.6 %) | the 4364 (85.1 %)
  top4 ('**the', '**the', '**the', '**the') cnt 3668 (71.56 % des 4-grammes)
  outil: rep 0.7151 occ 917 mots 5129
  N 10494 zeros 5694 (54.3 %) somme_s 3053.2
  déciles [0, 0, 0, 0, 0, 1, 1, 1, 458, 11314]
  sans zéros: n 4800 moyen 636.1 déciles [1, 1, 1, 1, 1, 3, 42, 650, 2779, 11314]
=== (12, 4) variantes: [(25245, 75563)]
  tokens 25245 mots 12591 gram 12588 | **the 12298 (97.7 %) | the 12391 (98.4 %)
  top4 ('**the', '**the', '**the', '**the') cnt 12238 (97.22 % des 4-grammes)
  outil: rep 0.9737 occ 3065 mots 12591
  N 25245 zeros 14445 (57.2 %) somme_s 65878.4
  déciles [0, 0, 0, 0, 0, 1, 1, 1, 6366, 81570]
  sans zéros: n 10800 moyen 6099.9 déciles [1,
… [42 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test des déciles moyens par bloc et des variantes de comptage

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif3.py <<'PY'\nimport json, sys, re\nfrom pathlib import Path\nsys.path.insert(0,'tools')\nimport garde_boucle as g\n\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d … [2077 caractères tronqués]`

  ```
=== (11, 5) N 18189 moyenne 1739.5
  blocs de tokens (moyenne ms): [11.3, 37.3, 201.5, 509.3, 950.8, 1456.6, 2327.3, 3249.2, 3568.6, 5082.5]
  blocs cumulés temps (moyenne ms): [11.3, 37.3, 201.5, 509.3, 950.8, 1456.6, 2327.3, 3249.2, 3568.6, 5082.5]
  mots 8993
  '**the' exact 8099 | startswith 8099 | regex \*\*the 8099 | substr 8099
   4-gramme '**the' chevauchant: 8008
   4-gramme 'the' chevauchant: 0
=== (12, 3) N 10494 moyenne 290.9
  blocs de tokens (moyenne ms): [11.4, 32.5, 89.6, 136.2, 218.0, 334.2, 531.4, 1025.5, 523.2, 7.3]
  blocs cumulés temps (moyenne ms): [11.4, 32.5, 89.6, 136.2, 218.0, 334.2, 531.4, 1025.5, 523.2, 7.3]
  mots 5129
  '**the' exact 3931 | startswith 3931 | regex \*\*the 3931 | substr 3932
   4-gramme '**the' chevauchant: 3668
   4-gramme 'the' chevauchant: 0
=== (12, 4) N 25245 moyenne 2609.6
  blocs de tokens (moyenne ms): [34.6, 185.2, 513.5, 961.0, 1594.4, 2345.5, 3095.5, 4426.2, 5740.1, 7199.5]
  blocs cumulés temps (moyenne ms): [34.6, 185.2, 513.5, 961.0, 1594.4, 2345.5, 3095.5, 4426.2, 5740.1, 7199.5]
  mots 12591
  '**the' exact 12298 | startswith 12315 | regex \*\*the 12298 | substr 12332
   4-gramme '**the' chevauchant: 12238
   4-gramme 't
… [18 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de la convention exacte des déciles (bornes entières)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif4.py <<'PY'\nimport json, sys\nfrom pathlib import Path\nsys.path.insert(0,'tools')\nimport garde_boucle as g\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c … [2331 caractères tronqués]`

  ```
=== (11, 5)
  floor: [11.3, 37.3, 201.5, 507.0, 952.7, 1456.6, 2327.3, 3249.2, 3568.6, 5082.5]  ✘
  round: [11.3, 37.3, 201.5, 509.3, 950.8, 1456.6, 2327.3, 3249.2, 3568.6, 5082.5]  ✘
  temps égal: [346.6, 1866.8, 3211.2, 4700.7]  ✘
  sans le 1er dt : [11.1, 37.7, 201.2, 509.3, 950.3, 1456.6, 2327.3, 3251.0, 3568.6, 5082.5]
  split(): mots 8993 **the 8099
=== (12, 4)
  floor: [34.6, 185.2, 513.7, 960.6, 1594.4, 2345.5, 3096.7, 4424.4, 5740.1, 7199.5]  ✘
  round: [34.6, 185.2, 513.5, 961.0, 1594.4, 2345.5, 3095.5, 4426.2, 5740.1, 7199.5]  ✘
  temps égal: [564.1, 2464.6, 4587.4, 6761.7]  ✘
  sans le 1er dt : [34.5, 186.0, 512.9, 960.6, 1594.4, 2346.4, 3095.5, 4426.2, 5737.9, 7202.4]
  split(): mots 12591 **the 12315
  ```

### 🤖 Assistant

⏵ Test de la convention « array_split » (extras en tête)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif5.py <<'PY'\nimport json, sys\nfrom pathlib import Path\nsys.path.insert(0,'tools')\nimport garde_boucle as g\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c … [1600 caractères tronqués]`

  ```
(11, 5) [11.3, 37.3, 201.5, 509.3, 950.3, 1456.6, 2327.3, 3249.2, 3568.6, 5085.3]
   attendu [11.3, 37.3, 201.6, 507.3, 949.1, 1455.3, 2334.8, 3238.6, 3566.6, 5080.8] écart max 10.6
(12, 4) [34.6, 186.0, 512.7, 960.6, 1593.8, 2346.4, 3096.7, 4439.0, 5727.4, 7202.4]
   attendu [34.6, 185.3, 513.7, 961.0, 1589.6, 2351.2, 3087.3, 4435.6, 5724.8, 7217.7] écart max 15.3
(12,3) array_split [11.4, 32.5, 89.6, 136.2, 218.0, 334.2, 531.9, 1031.1, 518.2, 7.3]
  ```

### 🤖 Assistant

⏵ Recherche du plafond maxTokens du profil DSH et des fiches voisines

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"32768\\|32 768\\|maxTokens\" --include=*.md --include=*.json --include=*.toml --include=*.yaml --include=*.yml docs/ tools/ reports/ 2>/dev/null | grep -iv \"qwen\\|gguf\\|context\" | head -20", "description": "Chercher ma … [15 caractères tronqués]`

  ```
docs/archive/plan-mla-vision.md:26:DeepSeek-V3, contre 2 × 128 × 128 = 32 768 pour une attention à 128 têtes). Le
docs/methode/continuite.md:93:**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** — 27 h perdues —, `maxTokens`
docs/theorie/synthese/07-modeles-alternatifs-entree-sortie.md:88:- **La langue est un petit paramètre** : **1,33 %** des poids (32 768 au dernier étage), bascule **5 ms**,
tools/windows/settings.snippet.json:7:  "github.copilot.llm-gateway.defaultMaxTokens": 32768,
tools/windows/README.md:114:  "github.copilot.llm-gateway.defaultMaxTokens": 32768,
reports/rapport-attention-creuse.md:46:| 32 768 | 0,1 % |
reports/rapport-gpu-topk-tout.md:24:| 32 768 | **0,29** | 0,35 | 30,97 | fusionné (×1,2) |
reports/07/p1.md:66:| 3 | où le brancher ? | LoRA sur le **dernier étage** seul ✓ | **−44,6 %** pour **32 768** poids = **1,33 %** (84 % du gain) | ✓✓ la **surface** suffit |
reports/07/p1.md:116:2. **La langue est un paramètre de 1,33 %** ✓✓ (32 768 poids au dernier étage), qui **commande la sortie** ✓ et
reports/07/p1.md:327:| **dernier étage** (rang 8 ✓) | **32 768** | **1,33 %** | **1,7714** ✓✓ (−44,6 %) | 2,7439 (+44,4 %) |
reports/07/p1.md:330:
… [864 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"boucle-raisonnement\\|garde_boucle\\|garde-boucle\" --include=*.md --include=*.json . 2>/dev/null | head -20; echo \"---\"; grep -n \"30 min\\|Échap\" AGENTS.md", "description": "Vérifier si une fiche existe déjà et la rè … [16 caractères tronqués]`

  ```
./journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md
./docs/methode/continuite.md
./AGENTS.md
---
50:    toucher `en-cours`/`roadmap`/`AGENTS`/`journal` ni committer. **Un pas de plus de 30 min sans
51:    résultat : Échap, `tools/garde_boucle.py`, relance étroite.** **État** : une session
  ```

### 🤖 Assistant

⏵ Lecture du passage sur l'incident et du digest de session

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '80,120p' docs/methode/continuite.md", "description": "Lire le passage de continuite.md"}`

  ```
La session **vérifie** (porte, lien, contrôle), **met à jour `en-cours`**, **commite** et
**marque la roadmap**. Un résultat de sous-agent n'est **pas fini** tant qu'il n'est pas intégré :
le sous-agent ne clôt pas la tâche, il la rend intégrale.

## 3. Surveiller le débit d'un pas

**Un pas d'agent de plus de 30 min sans résultat est suspect** (hors job de fond). Symptômes : le même
fragment répété — `**the` pesait **90 %** puis **98 %** des mots — et un **délai inter-token** qui monte
(11 ms → 81 s).

**Geste** : **Échap**, relire la trace avec `tools/garde_boucle.py`, relancer **plus étroit**. Jamais de
relance à l'identique.

**L'incident** : session f0a900f6, deux pas de **8 h 47** et **18 h 17** — 27 h perdues —, `maxTokens`
256 000 et `reasoningEffort` max **sans échéance** ; ni outil bloqué ni réseau, l'agent principal était
inerte.

**Règle** : ne jamais attendre des heures ; le brief porte une **échéance** et un **critère d'arrêt**.

## 4. La discipline de `en-cours`

`docs/pilotage/en-cours.md` est **la seule source de l'état**. Le journal est de l'histoire, les
fiches sont des résultats, la roadmap est le plan : aucun ne remplace l'état.

| règle | détail |
|---|---|
| 
… [1282 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md", "description": "Lire le digest de la session parente"}`

  ```
# Session DSH — relecture

- identifiant : `757b47b5-f578-4090-a0a9-84794bf7e342`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-26 17:08:53
- agent : standard


## Tour 1

### 👤 Utilisateur

la session f0a900f6-8039-4d1e-b9c5-c2526111472c est restée coincée pendant de nombreuses heures. que s'est-il passé

### 👤 Utilisateur

<system-reminder>
The following workspace instructions may be relevant to your work. Use them as guidance when applicable. More specific instructions take precedence over broader ones. They do not override system, developer, or direct user instructions.

Instructions from: AGENTS.md

# Directives de l'agent — Drave

> **Compteurs vivants.** Dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; ne pas les recopier ici.

> **Porte d'entrée.** Lis ce fichier en entier (2 min) : il porte la **vision**, les règles non négociables et le
> **routage** vers le document de chaque tâche. Le détail n'est pas ici : il est dans [`docs/methode/`](docs/methode/)
> (tableau § 3). L'**état courant** est dans [`docs/pilotage/en-cours.md`](docs/pilotage/en-cours.md) ; la **roadmap** dans
> [`docs/pilotage/roadmap.md`](docs/pilotage/road
… [8488 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"32 768\\|32768\\|maxTokens\\|18 189\\|8 099\\|12 315\\|décile\\|18189\" journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md | head -40", "description": "Chercher les chiffres dans le digest"}`

  ```
630:  n_dt 18189 sum_dt_ms 31639567 max_dt_ms 57238 top10 [57238, 54452, 51182, 48633, 45425, 43422, 40229, 3801
641:=== seq 2109 reasoning: 18189 tokens, start 11-25 13:05:40 ===
642:  décile 0:   1818 tok  mean     11.3 ms  max     307 ms   11-25 13:05:40 → 11-25 13:06:00
643:  décile 1:   1818 tok  mean     37.3 ms  max     720 ms   11-25 13:06:00 → 11-25 13:07:08
644:  décile 2:   1818 tok  mean    201.6 ms  max    3172 ms   11-25 13:07:08 → 11-25 13:13:15
645:  décile 3:   1818 tok  mean    507.3 ms  max    7891 ms   11-25 13:13:15 → 11-25 13:28:37
646:  décile 4:   1818 tok  mean    949.1 ms  max   11510 ms   11-25 13:28:37 → 11-25 13:57:22
647:  décile 5:   1818 tok  mean   1455.3 ms  max   11490 ms   11-25 13:57:22 → 11-25 14:41:28
648:  décile 6:   1818 tok  mean   2334.8 ms  max   16395 ms   11-25 14:41:28 → 11-25 15:52:13
649:  décile 7:   1818 tok  mean   3238.6 ms  max   43422 ms   11-25 15:52:13 → 11-25 17:30:21
650:  décile 8:   1818 tok  mean   3566.6 ms  max   57238 ms   11-25 17:30:21 → 11-25 19:18:25
651:  décile 9:   1818 tok  mean   5080.8 ms  max   38015 ms   11-25 19:18:25 → 11-25 21:52:22
656:  décile 0:   1049 tok  mean     11.4 ms  max     289 ms   11-25 2
… [1239 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des déciles exacts du digest (méthode des blocs)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '620,700p' journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md", "description": "Lire les déciles du digest"}`

  ```
seq 2096 event types: ['chunk', 'reasoning-chunks', 'chunk', 'chunk', 'text-chunks', 'chunk', 'chunk', 'tool-call-chunks', 'tool-call-chunks', 'chunk', 'chunk', 'chunk'] ... total 12
  block-start at 11-25 13:03:58
  block-start at 11-25 13:04:05
  block-start at 11-25 13:04:05
  n_dt 610 sum_dt_ms 6429 max_dt_ms 194 top10 [194, 66, 65, 64, 57, 55, 54, 51, 51, 50]
  t0 11-25 13:03:59 tend 11-25 13:04:05 span_h 0.0
  last events: [{"type": "chunk", "time": 1795629846700, "chunk": {"type": "block-end", "index": 2, "block": {"type": "tool-call", "id": "call_00_gx6ihVdKOB92lEEtukcE5434", "name": "bash", "arguments": "{\"command\": \"cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core && echo \\\"=== dp4a 8192 ===\\\" && DRAVE_GPU=1 timeout 300 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp
================================================================================
seq 2109 event types: ['chunk', 'reasoning-chunks'] ... total 2
  block-start at 11-25 13:05:39
  n_dt 18189 sum_dt_ms 31639567 max_dt_ms 57238 top10 [57238, 54452, 51182, 48633, 45425, 43422, 40229, 3801
… [2196 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking how token latenc
… [3971 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reproduction exacte des déciles avec des blocs de N//10

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/verif6.py <<'PY'\nimport json, sys\nfrom pathlib import Path\nsys.path.insert(0,'tools')\nimport garde_boucle as g\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c … [1368 caractères tronqués]`

  ```
(11, 5) N 18189 bloc 1818 reste 9
   [11.3, 37.3, 201.6, 507.3, 949.1, 1455.3, 2334.8, 3238.6, 3566.6, 5080.8]
   attendu [11.3, 37.3, 201.6, 507.3, 949.1, 1455.3, 2334.8, 3238.6, 3566.6, 5080.8] | écart max 0.04
   reste moyen 4186.3
(12, 4) N 25245 bloc 2524 reste 5
   [34.6, 185.3, 513.7, 961.0, 1589.6, 2351.2, 3087.3, 4435.6, 5724.8, 7217.7]
   attendu [34.6, 185.3, 513.7, 961.0, 1589.6, 2351.2, 3087.3, 4435.6, 5724.8, 7217.7] | écart max 0.04
   reste moyen 0.2
(12, 3) N 10494 bloc 1049 reste 4
   [11.4, 32.5, 89.6, 136.4, 218.0, 331.6, 534.5, 1019.9, 529.3, 7.3]
   reste moyen 13.8
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"8 008\\|8008\\|12 237\\|12237\\|4-gramme\\|4‑gramme\" journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md | head -20", "description": "Chercher les occurrences du 4-gramme dans le digest"}`

  ```
585:  top 4-grams: [('**the **the **the **the', 8008), ('the fine. The **the', 10), ('The **the `dp4a` the', 6)]
592:  top 4-grams: [('**the **the **the **the', 12237), ('**the **the **the **the**the', 14), ('**the **the **the**the **the', 8)]
860:2. **Détection de répétition côté client** : si le même 4-gramme dépasse N répétitions, on coupe le pas (c'est exactement le signal qui manquait).
  ```

- **bash** `{"command": "grep -rn \"32768\\|maxTokens\\|max_tokens\" ~/.dsh/*.json ~/.dsh/*.jsonc ~/.dsh/profiles/* ~/.dsh/config* 2>/dev/null | head -20; echo \"---\"; ls ~/.dsh/ 2>/dev/null", "description": "Chercher le profil DSH maxTokens 32768"}`

  ```
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/channel/model-capabilities.js:11:export const MODEL_CAPABILITY_FIELDS = ['contextWindow', 'maxTokens', 'reasoningEfforts', 'input'];
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/channel/model-capabilities.d.ts:3:export declare const MODEL_CAPABILITY_FIELDS: readonly ["contextWindow", "maxTokens", "reasoningEfforts", "input"];
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/adapter/ports/channel-view.d.ts:1226:    maxTokens?: number;
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/adapter/ports/channel-settings.d.ts:117:    readonly maxTokens?: number;
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/components/questions/ProviderModelEditor.js:15:const FIELDS = ['contextWindow', 'maxTokens', 'reasoningEfforts', 'input', 'save'];
/home/stephane/.dsh/profiles/dsh-tui/node_modules/@deepseek-harness-tui/dsh-tui/lib/types/components/questions/ProviderModelEditor.js:23:        maxTokens: String(initial.values.maxTokens ?? ''),
/home/
… [2931 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"32 768\\|32768\" journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md | head -10; echo \"=== ~/.dsh ===\"; ls -la ~/.dsh/ | head -20; echo \"=== settings ===\"; for f in ~/.dsh/settings.yaml ~/.dsh/settings.json … [198 caractères tronqués]`

  ```
=== ~/.dsh ===
total 16
drwx------. 1 stephane stephane  292 22 nov 09:01 .
drwx--x---+ 1 stephane stephane 2458 25 nov 21:54 ..
drwxr-xr-x. 1 stephane stephane   18 20 sep 18:09 .agent-presets
-rw-r--r--. 1 stephane stephane   37  7 sep 13:46 .anonymous-user-id
drwx------. 1 stephane stephane    4 13 oct 09:11 attachments
drwxr-xr-x. 1 stephane stephane   28 12 oct 10:07 backups
-rw-------. 1 stephane stephane  161  7 sep 13:46 .credentials.yaml
drwxr-xr-x. 1 stephane stephane   70 23 nov 13:14 profiles
drwx------. 1 stephane stephane 1544 16 nov 10:35 sessions
-rw-------. 1 stephane stephane  200 10 sep 10:35 settings.yaml.bak.20260910-103507
-rw-------. 1 stephane stephane 2460 10 sep 14:55 settings.yaml.imported
drwx------. 1 stephane stephane   62 26 nov 17:08 storages
=== settings ===
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat ~/.dsh/settings.yaml.imported; echo \"=== bak ===\"; cat ~/.dsh/settings.yaml.bak.20260910-103507; echo \"=== profiles ===\"; ls -la ~/.dsh/profiles/ ~/.dsh/profiles/dsh-tui/ 2>/dev/null | head -30", "description": "Lire les régl … [19 caractères tronqués]`

  ```
ui-onboarding:
  welcomeNoticeVersion: 2026-08-13.1
permission:
  defaultPreset: danger-full-access
agent-default-model:
  provider: deepseek-official
  model: deepseek-flash
  reasoningEffort: high

# ── Catalogue DeepSeek à jour ──────────────────────────────────────────────
# V4.1 Flash est le modèle canonique (`deepseek-flash`). V4 Pro / Flash / Vision-Exp
# sont retirés (V4 Pro redirigé vers V4.1 Flash après le 14 sept 2026).
# Déclaré text-only ici : la vision native de V4.1 Flash pourra être câblée plus tard.
llm-deepseek:
  models:
    - id: deepseek-flash
      name: "DeepSeek-V4.1-Flash"
      description: "V4.1 Flash — remplace V4 Pro/Flash (multimodal natif, 1M contexte)."
      contextWindow: 1000000

# ── Modèle local via llama.cpp (Codestral 22B, port 8000) ─────────────────────
# Route OpenAI-compatible déclarée à la main (dsh-llm-pi-ai). Section rechargée
# à chaud ; la route "Hauru local" apparaît dans la page Modèles de l'UI web.
llm-pi-ai:
  providers:
    hauru-local:
      displayName: "Hauru local (llama.cpp)"
      api: openai-completions
      baseURL: http://127.0.0.1:8000/v1
      # Serveur local sans clé : pi-ai exige une crédential → header factice.
   
… [2451 caractères tronqués]
  ```

- **bash** `{"command": "cat ~/.dsh/profiles/dsh-tui/cordis.patch.yml; echo \"=== cordis.yml ===\"; cat ~/.dsh/profiles/dsh-tui/cordis.yml", "description": "Lire la configuration du profil dsh-tui"}`

  ```
# Your patch layer for this dsh profile, applied after every bundle layer:
# a top-level YAML array of loader patch entries (id-targeted config
# overrides, disables, and insert lists; `!!js` expressions allowed).
- id: permission
  name: "@deepseek-ai/dsh-permission-presets"
  config:
    presets:
      read-only:
        sandbox: read-only
        approval: ask
      workspace-write:
        sandbox: workspace-write
        approval: ask
      danger-full-access:
        sandbox: danger-full-access
        approval: never
    defaultPreset: danger-full-access
- id: agent-default-model
  name: "@deepseek-ai/dsh-agent-default-model"
  config:
    provider: deepseek-official
    model: deepseek-flash
    reasoningEffort: high
- id: llm-deepseek
  name: "@deepseek-ai/dsh-llm-deepseek-api-key"
  config:
    models:
      - id: deepseek-flash
        name: DeepSeek-V4.1-Flash
        description: V4.1-Flash-1017 (multimodal, 1M) ; le V4 Pro n'est pas utilisé.
        contextWindow: 1000000
        # Plafond de sortie. Le défaut du greffon est 256 000 tokens : une boucle de
        # raisonnement y coûte des heures (incident f0a900f6 : 8 h 47 + 18 h 17, le
        # débit tombant de 11 
… [1759 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Audit des pas « propres » à répétition élevée (le 6,6 % annoncé)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nd=json.load(open('/tmp/garde.json'))\npas=d['sessions'][0]['pas']\npropres=[p for p in pas if not p['signale']]\npropres.sort(key=lambda p:-p['repetition'])\nprint(\"top 12 des pas propres par répétitio … [862 caractères tronqués]`

  ```
top 12 des pas propres par répétition :
  tour  8 pas 20  25/11 10:24      1.6s     107 tok  mots    54  rép 14.8 %  occ 2
  tour 10 pas 14  25/11 12:03     32.4s    4728 tok  mots  2497  rép 11.9 %  occ 74
  tour  1 pas 99  24/11 20:43      1.5s     179 tok  mots    88  rép 9.1 %  occ 2
  tour  8 pas 15  25/11 10:21      3.3s     200 tok  mots    96  rép 8.3 %  occ 2
  tour  1 pas 34  24/11 20:23      0.5s      67 tok  mots    52  rép 7.7 %  occ 1
  tour  8 pas 19  25/11 10:24      1.3s      85 tok  mots    52  rép 7.7 %  occ 1
  tour  1 pas 14  24/11 20:16      1.4s      82 tok  mots    53  rép 7.5 %  occ 1
  tour  1 pas 30  24/11 20:22      1.3s     110 tok  mots    54  rép 7.4 %  occ 1
  tour  9 pas 25  25/11 11:27      2.6s     234 tok  mots   108  rép 7.4 %  occ 2
  tour  2 pas  4  24/11 21:53      1.7s     238 tok  mots   115  rép 7.0 %  occ 2
  tour  1 pas  4  24/11 20:15      0.8s      92 tok  mots    60  rép 6.7 %  occ 1
  tour  2 pas 20  24/11 22:02      2.9s     215 tok  mots   120  rép 6.7 %  occ 2

nb propres > 6,6 % : 12
nb propres > 6,6 % et >= 500 mots : 1
nb propres >= 500 mots : 111
rép max parmi >=500 mots : 0.1185
rép max parmi >=50 mots : 0.1481
mots médian 37
… [1 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul de la répétition selon la durée (pour qualifier le 6,6 %)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, statistics\nd=json.load(open('/tmp/garde.json'))\npas=d['sessions'][0]['pas']\npropres=[p for p in pas if not p['signale']]\nfor seuil in (0,30,60,120,300):\n    sel=[p for p in propres if p['duree']>=s … [649 caractères tronqués]`

  ```
>=   0 s : n=263  rép min 0.0 %  médiane 1.7 %  max 14.8 %
>=  30 s : n= 54  rép min 0.3 %  médiane 0.8 %  max 11.9 %
>=  60 s : n= 21  rép min 0.3 %  médiane 0.6 %  max 6.6 %
>= 120 s : n=  8  rép min 0.3 %  médiane 0.5 %  max 6.6 %
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 8, in <module>
ValueError: min() iterable argument is empty
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Inspection de la structure `dt`/`time0` et des jetons réels (usage) d'un pas

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [1140 caractères tronqués]`

  ```
clés data: ['turn', 'step', 'message', 'interrupted', 'stream']
clés message: ['role', 'content', 'source', 'id']
usage: null
nb morceaux stream: 2
  morceau: {'type': 'chunk', 'time': 1795664964498, 'chunk': "{'type': 'block-start', 'index': 0, 'blockType': 'reasoning'}"}
  morceau: {'type': 'reasoning-chunks', 'time0': 1795664965126, 'index': 0, 'dt': '[335, 84, 1, 0, 1, 41, 0, 29, 35, 1, 0, 1, 0, 0, 28, 36, 0, 1, 0, 34, 0, 1, 0, 39, 0, 0, 1, 34, 30, 31, 0, 28, 0, 1, 0, ', 'texts': "['The', ' p', 'tx', 'as', ' rejects', ' **', 'all', '**', ' `', 'dp', '4', 'a', '`', ' variants', ' on', ' the', ' sm', "}
  rc keys: ['type', 'time0', 'index', 'dt', 'texts'] len dt: 25245 time0: 1795664965126
  dt[:30]: [335, 84, 1, 0, 1, 41, 0, 29, 35, 1, 0, 1, 0, 0, 28, 36, 0, 1, 0, 34, 0, 1, 0, 39, 0, 0, 1, 34, 30, 31]
  ```

### 🤖 Assistant

⏵ Vérification des 368 appels/résultats d'outils et de la part de `dt` nuls

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nfrom collections import Counter\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/ … [362 caractères tronqués]`

  ```
{'session': 1, 'permission/preset': 1, 'sandbox/mode': 1, 'approval/policy': 1, 'subagent/model-selection-policy': 1, 'agent/inbox/spliced': 42, 'turn/start': 12, 'step/start': 311, 'system/message': 1, 'user/message': 29, 'request/header': 4, 'request/context': 1, 'session/title': 2, 'session/title-llm-request': 1, 'session-log-deepseek/delivery-accepted': 314, 'assistant/message': 311, 'tool/call': 368, 'tool/result': 379, 'step/end': 311, 'turn/end': 12, 'web/deepseek-search-llm-request': 26, 'compaction/prune': 11, 'compaction/start': 1, 'compaction/summary': 1, 'compaction/end': 1, 'goal/change': 1, 'todo/write': 1, 'session/end-seed': 1}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [1018 caractères tronqués]`

  ```
calls 368 results 379
ids call uniques 368 ids result uniques 1
calls sans résultat: 368 ['call_00_5iRwOeDVRxNS3aiz626e9391', 'call_01_kkXjH8Vpic0Qt31dvi1K2250', 'call_00_JhCxK5dbLwVuwmcMLWJy8750', 'call_00_Ak5R2jVIzh41C6AP6bmJ8298', 'call_00_pCNKRvQntJb50ExTt9ZO4122']
résultats sans call visible: 1
exemple call: ('call_00_MdgNn6rDgio8sgVSCwNm7512', 'bash', 1, 1)
exemple result: (None, 1, 1)
noms d'outils: [('bash', 255), ('job_output', 31), ('read', 24), ('edit', 18), ('write', 17), ('web_fetch', 14), ('web_search', 7), ('create_goal', 1)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [451 caractères tronqués]`

  ```
keys: ['turn', 'step', 'message']
{"turn": 1, "step": 1, "message": {"role": "tool", "source": {"kind": "tool", "callId": "call_00_MdgNn6rDgio8sgVSCwNm7512"}, "toolCallId": "call_00_MdgNn6rDgio8sgVSCwNm7512", "content": [{"type": "text", "text": "total 212\ndrwxr-xr-x. 1 stephane stephane    774 16 nov 03:32 .\ndrwxr-xr-x. 1 stephane stephane   2574 16 nov 10:32 ..\n-rw-r--r--. 1 stephane stephane  10029 23 nov 18:53 AGENTS.md\ndrwxr-xr-x. 1 stephane stephane    226 19 nov 16:43 bench\ndrwxr-xr-x. 1 stephane stephane     42 16 nov 02:01 build\ndrwxr-xr-x. 1 stephane stephane     56 30 sep 12:20 colab\ndrwxr-xr-x. 1 stephane st
keys: ['turn', 'step', 'message', 'meta']
{"turn": 1, "step": 1, "message": {"role": "tool", "source": {"kind": "tool", "callId": "call_01_6fYGEMvKT4kmSwJwFwvY1831"}, "toolCallId": "call_01_6fYGEMvKT4kmSwJwFwvY1831", "content": [{"type": "text", "text": "<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md</path>\n<type>file</type>\n<content>\n1: # En ce moment\n2: \n3: **Mis à jour : 2026-11-24, 19 h 40 HNE (A5.4 : six stratégies FPGA)**\n4: \n5: > **État courant, pas histoire** : une sous-section par session active ; preuves et pl
… [76 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [856 caractères tronqués]`

  ```
calls 368 uniques 368 | results 379 uniques 368
calls sans résultat: 0 []
résultats sans call visible (prunés ?): 0
  ```

### 🤖 Assistant

⏵ Vérification de `interrupted` et du chemin `rc=0`

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [873 caractères tronqués]`

  ```
(11, 5) interrupted = True | blocs: ['reasoning']
(12, 3) interrupted = None | blocs: ['reasoning', 'text', 'tool-call']
(12, 4) interrupted = True | blocs: ['reasoning']
=== rc=0 si aucun pas au-dessus ===
RC=1
  45 pas sans raisonnement ignoré(s) (aucun texte, aucun délai)
  242 pas sur 266 durent moins d'une minute
  pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %
  ```

### 🤖 Assistant

⏵ Vérification du déclencheur CUDA à 13:04 dans la trace

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [368 caractères tronqués]`

  ```
tool/result 11 3 time 1795629849034
assistant/message 11 4 time 1795629884459
tool/result 11 4 time 1795629938403
tool/result 12 1 time 1795661886046
occurrences: 4
  ```

### 🤖 Assistant

⏵ Rédaction du JSON brut puis de la fiche

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/boucle-raisonnement.json", "content": "{\n  \"date\": \"2026-11-26\",\n  \"ligne\": \"— (méthode DSH)\",\n  \"session\": \"f0a900f6-8039-4d1e-b9c5-c2526111472c\",\n  \"modele\": \"deepseek-flash\",\n  \"reglages\": {\n    \"reaso … [4526 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/boucle-raisonnement.json</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Calcul des caractères par fragment et des parts de `dt` nuls

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json, sys\nsys.path.insert(0,'tools')\nimport garde_boucle as g\nfrom pathlib import Path\ntrace=Path.home()/'.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--/f0a900f6-8039-4d1e-b9c5-c25261114 … [1205 caractères tronqués]`

  ```
(11, 5) | dt 18189 | nuls 10116 55.6 % | chars 54089 | chars/dt 2.97 | fragments texts 18190 | chars/frag 2.97
(12, 3) | dt 10494 | nuls 5694 54.3 % | chars 31027 | chars/dt 2.96 | fragments texts 10495 | chars/frag 2.96
(12, 4) | dt 25245 | nuls 14445 57.2 % | chars 75563 | chars/dt 2.99 | fragments texts 25246 | chars/frag 2.99
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\np='reports/boucle-raisonnement.json'\nd=json.load(open(p))\nextra={(11,5):(0.556,54089,2.97),(12,3):(0.543,31027,2.96),(12,4):(0.572,75563,2.99)}\nfor e in d['pas']:\n    nuls,chars,cpf=extra[(e['tour'] … [881 caractères tronqués]`

  ```
ok 4397
JSON valide
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\np='reports/boucle-raisonnement.json'\nd=json.load(open(p))\nd['controle']['pas_le_plus_repete_propre_duree_s']=1.6\nd['declencheur']={'tour':11,'pas':3,'heure':'2026-11-25 13:04','evenement':'tool/resul … [440 caractères tronqués]`

  ```
{
 "pas_total": 266,
 "signales": 3,
 "propres": 263,
 "duree_sous_1_min": 242,
 "repetition_max_pas_propres": 0.066,
 "champ_repetition_max_pas_propres": "pas non signalés de plus d'une minute (n = 21)",
 "pas_propres_plus_1_min": 21,
 "repetition_min_pas_propres_plus_1_min": 0.003,
 "repetition_mediane_pas_propres_plus_1_min": 0.006,
 "repetition_max_tous_pas_propres": 0.148,
 "pas_le_plus_repete_propre": "tour 8, pas 20 — 1,6 s",
 "repetition_mediane_pas_propres": 0.017,
 "repetition_min_pas_propres": 0.0,
 "appels_outil": 368,
 "resultats_outil": 368,
 "appels_outil_sans_resultat": 0,
 "pas_sans_raisonnement_ignores": 45,
 "rc_garde_boucle": 1,
 "rc_sans_pas_signale": 0,
 "pas_le_plus_repete_propre_duree_s": 1.6
}
  ```

- **write** `{"content": "# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons\n\n> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·\n> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas sur 266** (8,79 h puis\n> 18,30 h) ; ✅ la même s … [6996 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérifications : lignes, JSON, liens, chiffres

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"lignes fiche : $(wc -l < reports/rapport-boucle-raisonnement.md)\" && echo \"lignes JSON : $(wc -l < reports/boucle-raisonnement.json)\" && python3 -c \"import json;json.load(open('reports/boucle-raisonnement.json'));print('JS … [71 caractères tronqués]`

  ```
lignes fiche : 97
lignes JSON : 182
JSON valide
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, os\nf='reports/rapport-boucle-raisonnement.md'\ntxt=open(f).read()\nliens=re.findall(r'\\[[^\\]]*\\]\\(([^)]+)\\)', txt)\nprint(\"liens:\", liens)\nbase=os.path.dirname(f)\nfor l in liens:\n    if l.start … [302 caractères tronqués]`

  ```
liens: ['../tools/garde_boucle.py', 'boucle-raisonnement.json', '../AGENTS.md']
  ../tools/garde_boucle.py -> tools/garde_boucle.py : OK
  boucle-raisonnement.json -> reports/boucle-raisonnement.json : OK
  ../AGENTS.md -> AGENTS.md : OK
titres: ['# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons', '## Ce qui est mesuré', '## La progression du délai', '## Le contrôle négatif', '## La cause de porte', '## Ce que ça change', '## Ce qui pourrait la rendre fausse']
  ```

### 🤖 Assistant

⏵ Correction d'une phrase (chronologie) et ajout des ratios dérivés au JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\np='reports/boucle-raisonnement.json'\nd=json.load(open(p))\nfor e in d['pas']:\n    if (e['tour'],e['pas'])==(12,3):\n        e['duree_texte']='50 min 53 s'\n    if (e['tour'],e['pas'])==(11,5):\n       … [284 caractères tronqués]`

  ```
ok
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "old_string": "97,4 % pour les trois signalés. La répétition la plus haute d'un pas propre est **14,8 %**, sur un pas de **1,6\ns** : le seuil de 30 % laisse passer le texte court et répétitif ; i … [271 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "new_string": "Le déclencheur immédiat est visible : le pas précédent (11 · 3) se termine sur un `tool/result` qui porte\n`CUDA_ERROR_INVALID_PTX` (13:04) ; la bascule dans `**the` suit à 13:05. L … [665 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relecture complète de la fiche

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md</path>
<type>file</type>
<content>
1: # 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons
2: 
3: > **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
4: > **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas sur 266** (8,79 h puis
5: > 18,30 h) ; ✅ la même signature dans les deux — répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de
6: > **1 739** puis **2 610 ms**, **81 570 ms** au pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont
7: > pas signalés, **242** durent moins d'une minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 +
8: > `reasoningEffort: max` **sans échéance** — ni outil bloqué (**368** appels, **368** résultats) ni réseau (les
9: > jetons arrivent, de plus en plus espacés).
10: >
11: > **Dispositif** : session DSH `f0a900f6-…`, modèle `deepseek-flash`, `reasoningEffort: max`, `maxTokens`
12: > 256 000, aucune échéance murale ; délai d'inactivité du flux **300 s**, jamais atteint puisque le flux n'est
13: > jamais inactif ; une seule trace (`session.v4.jsonl.zstd`),
… [6501 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Clarification des occurrences chevauchantes et du `rc=0`

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "old_string": "mots. Le texte est `**the **the **the **the` : **8 099** mots `**the` sur **8 993** (90,1 %) et **8 008**\noccurrences du 4-gramme pour le pas de 13:05 ; **12 315** sur **12 591** ( … [628 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "new_string": "L'outil applique les trois seuils à la même trace et signale **exactement** les trois pas de la table (`rc=1`) ;\nles **263** autres sortent `ok` — `rc=0` quand aucun pas ne dépasse … [445 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Contrôle automatisé : chaque chiffre de la fiche existe dans le JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, json, unicodedata\nfiche=open('reports/rapport-boucle-raisonnement.md',encoding='utf-8').read()\nmodele=open('reports/rapport-gpu-lot.md',encoding='utf-8').read()\ndef espaces(t):\n    return {hex(ord(c)) … [229 caractères tronqués]`

  ```
espaces modèle: {'0x20': 740}
espaces fiche : {'0x20': 1296}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, json\nfiche=open('reports/rapport-boucle-raisonnement.md',encoding='utf-8').read()\nd=json.load(open('reports/boucle-raisonnement.json'))\n\n# ensemble des représentations possibles des nombres du JSON\nd … [1717 caractères tronqués]`

  ```
tokens non retrouvés dans le JSON : 0
  ```

### 👤 Utilisateur

Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message: 
Une incohérence à corriger dans l'en-tête de `reports/rapport-boucle-raisonnement.md` : le verdict dit « 43 434 jetons perdus dans **2 pas sur 266** » alors que le tableau en montre **3** et que l'outil en signale **3** (le pas de 50 min 53 s est un vrai signalement). Corrige en « **2 pas longs** sur 266 (8,79 h et 18,30 h ; un troisième, 50 min 53 s, est signalé par l'outil) » ou équivalent, sans changer les chiffres. Vérifie que le JSON est cohérent (`pas` contient bien les 3 entrées, `controle.signales` = 3) et que la fiche ne dit nulle part « 2 signalés ». Rends la ligne corrigée et `wc -l`.

### 🤖 Assistant

⏵ Correction du verdict d'en-tête et contrôle de cohérence

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "old_string": "> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas sur 266** (8,79 h puis\n> 18,30 h) ; ✅ la même signature dans les deux — répétition `**the` de … [351 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== wc -l ===\" && wc -l reports/rapport-boucle-raisonnement.md && echo \"=== JSON cohérence ===\" && python3 - <<'PY'\nimport json\nd=json.load(open('reports/boucle-raisonnement.json'))\nprint(\"pas (entrées) :\", len(d['pas' … [631 caractères tronqués]`

  ```
=== wc -l ===
99 reports/rapport-boucle-raisonnement.md
=== JSON cohérence ===
pas (entrées) : 3 [(11, 5), (12, 3), (12, 4)]
controle.signales : 3
controle.propres : 263 | total : 266
total.pas_longs : 2
=== occurrences '2 signalés' / 'deux signalés' ===
aucune
=== mentions '2 pas' ===
1:# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons
4:> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
74:  `tools/garde_boucle.py`, relance étroite » — a maintenant sa mesure : **27,09 h** dans deux pas, **54 fois** le
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,18p' reports/rapport-boucle-raisonnement.md", "description": "Relire l'en-tête corrigé"}`

  ```
# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons

> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
> 18,30 h ; un troisième, **50 min 53 s**, est signalé par l'outil) ; ✅ la même signature dans les deux —
> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de
> **1 739** puis **2 610 ms**, **81 570 ms** au pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont
> pas signalés, **242** durent moins d'une minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 +
> `reasoningEffort: max` **sans échéance** — ni outil bloqué (**368** appels, **368** résultats) ni réseau (les
> jetons arrivent, de plus en plus espacés).
>
> **Dispositif** : session DSH `f0a900f6-…`, modèle `deepseek-flash`, `reasoningEffort: max`, `maxTokens`
> 256 000, aucune échéance murale ; délai d'inactivité du flux **300 s**, jamais atteint puisque le flux n'est
> jamais inactif ; une seule trace (`session.v4.jsonl.zstd`), relue par [`tools/garde_boucle.py`](../tools/garde_boucle.py)
> avec les seuils durée > 300 s, répétition >
… [214 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport re, json\nfiche=open('reports/rapport-boucle-raisonnement.md',encoding='utf-8').read()\nd=json.load(open('reports/boucle-raisonnement.json'))\ndef nombres(o, acc):\n    if isinstance(o,bool): return\n    if i … [1277 caractères tronqués]`

  ```
chiffres de la fiche absents du JSON : aucun
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md", "new_string": "> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de **1 739** puis **2 610 ms**, **81 570 ms** au\n> pire — et un **contrôle négatif** net : **263** pas sur 266 ne so … [728 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-boucle-raisonnement.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== wc -l ===\" && wc -l reports/rapport-boucle-raisonnement.md && echo \"=== tête ===\" && sed -n '1,10p' reports/rapport-boucle-raisonnement.md && echo \"=== JSON ===\" && python3 -c \"import json;d=json.load(open('reports/b … [273 caractères tronqués]`

  ```
=== wc -l ===
98 reports/rapport-boucle-raisonnement.md
=== tête ===
# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons

> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
> 18,30 h ; un troisième, **50 min 53 s**, est signalé par l'outil) ; ✅ la même signature dans les deux —
> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de **1 739** puis **2 610 ms**, **81 570 ms** au
> pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont pas signalés, **242** durent moins d'une
> minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 + `reasoningEffort: max` **sans échéance** — ni outil
> bloqué (**368** appels, **368** résultats) ni réseau (les jetons arrivent, de plus en plus espacés).
>
=== JSON ===
valide · pas 3 · signales 3 · propres 263 · pas_longs 2
=== git ===
 M AGENTS.md
 M docs/methode/continuite.md
 M docs/pilotage/en-cours.md
 M docs/pilotage/roadmap.md
 M drave-core/gpu/drave_gpu.cu
 M drave-core/gpu/drave_gpu.ptx
 M drave-core/src/gpu.rs
 M drave-core/src/main.rs
 M journal/README.md
 M 
… [798 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== 1. JSON ===\" && python3 -c \"import json;json.load(open('reports/boucle-raisonnement.json'));print('OK json.load')\" && echo \"=== 2. liens ===\" && python3 - <<'PY'\nimport re,os\nf='reports/rapport-boucle-raisonnement.m … [500 caractères tronqués]`

  ```
=== 1. JSON ===
OK json.load
=== 2. liens ===
  ../tools/garde_boucle.py -> OK
  boucle-raisonnement.json -> OK
  ../AGENTS.md -> OK
=== 3. lignes ===
98 reports/rapport-boucle-raisonnement.md
=== 4. mtimes ===
-rw-r--r--. 1 stephane stephane 10037 11-26 18:06 AGENTS.md
-rw-------. 1 stephane stephane  5525 11-26 18:23 reports/boucle-raisonnement.json
-rw-------. 1 stephane stephane  7513 11-26 18:25 reports/rapport-boucle-raisonnement.md
  ```

- **send_message** `{"agent_id": "757b47b5-f578-4090-a0a9-84794bf7e342", "message": "Correction faite. En-tête corrigé (verdict), sans changer les chiffres :\n\n> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et\n> 18,30 h ; un troisième, **50 min 53 s**, e … [2591 caractères tronqués]`

  ```
message delivered to agent 757b47b5-f578-4090-a0a9-84794bf7e342
  ```

### 🤖 Assistant

⏵ Rédaction de la réponse finale et des preuves

Deux fichiers écrits, aucun commit, rien d'autre touché.

## 1. `reports/rapport-boucle-raisonnement.md` — 98 lignes (≤ 120)

```
# 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons

> **Ligne de roadmap** : — (méthode DSH) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ **27,09 h** et **43 434 jetons** de raisonnement perdus dans **2 pas longs sur 266** (8,79 h et
> 18,30 h ; un troisième, **50 min 53 s**, est signalé par l'outil) ; ✅ la même signature dans les deux —
> répétition `**the` de **89,0 %** puis **97,4 %**, délai moyen de **1 739** puis **2 610 ms**, **81 570 ms** au
> pire — et un **contrôle négatif** net : **263** pas sur 266 ne sont pas signalés, **242** durent moins d'une
> minute ; ⚠️ la cause est la **porte** `maxTokens` 256 000 + `reasoningEffort: max` **sans échéance** — ni outil
> bloqué (**368** appels, **368** résultats) ni réseau (les jetons arrivent, de plus en plus espacés).
```

Sections : Ce qui est mesuré (tableau des 3 pas) · La progression du délai (deux séries de déciles) · Le contrôle négatif (263/266, 242 < 1 min, 21 pas de plus d'une minute) · La cause de porte · Ce que ça change (règle des 30 min d'`AGENTS.md`, `tools/garde_boucle.py`, plafond 32 768) · Ce qui pourrait la rendre fausse (5 puces). Liens relatifs vers `../tools/garde_boucle.py`, `../AGENTS.md`, `boucle-raisonnement.json`.

## 2. `reports/boucle-raisonnement.json` — 182 lignes

```
{
  "date": "2026-11-26",
  "ligne": "— (méthode DSH)",
  "session": "f0a900f6-8039-4d1e-b9c5-c2526111472c",
  "modele": "deepseek-flash",
  "reglages": {
    "reasoningEffort": "max",
    "maxTokens": 256000,
    "echeance_murale": null,
    "delai_inactivite_flux_s": 300
  },
```

Objet : `pas` (3 entrées, avec `durée_s`, `tokens`, `tok_s`, `repetition`, `delai_moyen_ms`, `delai_max_ms`, `4gramme`, `occurrences`, + déciles, `dt_nuls`, mots `**the`), `controle` (266/3/263/242/0.066, plus les champs qui documentent la portée), `outil`, `seuils`, `total`, `profil_dsh`, `methode`, `verdict`.

## Vérifications

```
$ python3 -c "import json;json.load(open('reports/boucle-raisonnement.json'))"
OK json.load
valide · pas 3 · signales 3 · propres 263 · pas_longs 2

$ wc -l reports/rapport-boucle-raisonnement.md
98

$ liens relatifs
  ../tools/garde_boucle.py -> OK
  boucle-raisonnement.json -> OK
  ../AGENTS.md -> OK

$ croisement automatique des chiffres fiche → JSON
chiffres de la fiche absents du JSON : aucun
```

Recoupements faits sur la trace elle-même : les 3 pas (8,79 h / 18 189 / 0,6 / 89,0 % / 1 739 ms / 57 238 ms ; 50 min 53 s / 10 494 / 3,4 / 71,5 % ; 18,30 h / 25 245 / 0,4 / 97,4 % / 2 610 ms / 81 570 ms), 266 pas dont 3 signalés, 242 sous la minute, les deux séries de déciles, 368 appels ↔ 368 résultats, `interrupted: true` pour 11/5 et 12/4, `CUDA_ERROR_INVALID_PTX` à 13:04 (tour 11 pas 3).

Deux points resserrés pour rester vrais, signalés au parent : le « max 6,6 % » ne vaut que pour les 21 pas propres de plus d'une minute (sur les 263, le max est 14,8 %, sur un pas de 1,6 s) ; et `rc=0` est présenté comme le contrat de l'outil (le seuil de délai, non réglable, est dépassé par le pas de 22:49, donc la trace entière ne peut pas rendre `rc=0`).

