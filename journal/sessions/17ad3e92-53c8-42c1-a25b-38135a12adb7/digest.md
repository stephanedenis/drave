# Session DSH — relecture

- identifiant : `17ad3e92-53c8-42c1-a25b-38135a12adb7`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-01 15:49:32
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du projet Drave, chargé de la **vérification croisée** des résultats du 2026-12-01. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.

CONTEXTE : six résultats ont été produits le 01/12 par des sous-agents et committés :
1. `reports/rapport-flux-a6.2.md` + `reports/flux-a6.2.json` (A6.2 : 16 592 092 o de flux, 502,7 Mio lus, PPL 22,7321).
2. `reports/rapport-palier1-banc.md` + `reports/palier1-banc.json` (palier 1 : V14 gén. 0,715 greedy / 0,539 top-40 ; 34 M : 0,188 / 0,067 ; 0/3 de cohérence).
3. `reports/rapport-porte-n2.md` + `reports/porte-n2.json` + `tools/porte-n2.sh` (2,7856 deux fois, test 2,8566, permuté 1 636).
4. `reports/rapport-livres-paralleles.md` + `reports/livres-paralleles.json` (5 paires, 7 330 954 o, 1 226 225 mots ; le corpus « vérifié » faux 3/11).
5. `reports/rapport-ocr-seuil.md` + `reports/ocr-seuil.json` (645 docs, 0 ≥ 50 car., 520 à 0, 605 `f*.pdf`).
6. `reports/rapport-banc-rag-contenu.md` + `reports/banc-rag-contenu.json` (retrieval 100 %, réponse 84 %, fidélité 96 %, 2/2 refus).

MISSION : pour **chaque** fiche, choisis le chiffre-clé et **vérifie-le indépendamment** :
- re-exécute les mesures **légères** (par ex. `tools/porte-n2.sh` ~27 s ; les agrégats des JSON ; les comptes de mots des livres depuis les fichiers `data/livres_paralleles/` ; les 645/520 de l'OCR depuis `reports/ocr-seuil.json` et `work/ocr-seuil/`) ;
- pour les mesures **lourdes** (génération du palier 1 : 368 s), **audite** au lieu de refaire : recompte le taux V14 à partir des textes stockés dans le JSON avec la même méthode (mots pleins, lexique), vérifie la cohérence interne (les comptes, les répétitions, les pourcentages), et signale tout écart ;
- vérifie les **sha256** annoncés quand ils sont dans le JSON (fichiers de livres, checkpoint `propre512-8k.pt`) ;
- vérifie que **chaque commande de reproduction** citée dans la fiche existe et fonctionne (au moins `--help` ou un `--dry-run`).

Écris `reports/verification-croisee-2026-12-01.md` + `reports/verification-croisee.json` : un tableau par fiche (chiffre annoncé, méthode de vérification, résultat concordant/discordant, écart), les discordances nommées, et ce que la vérification ne couvre pas. **45 min maximum.** Si une mesure est trop lourde, dis-le et audite.

Rends : le nombre de chiffres vérifiés, les discordances (s'il y en a), les fichiers, ce qui reste non vérifié.
Your parent agent id is "868aa6c8-7570-437a-a51a-c50d37c2e49c". Before you finish, send your result to that agent with send_message({ agent_id: "868aa6c8-7570-437a-a51a-c50d37c2e49c", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Exploration du dépôt et des six fiches à vérifier

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | head -50 && echo \"---\" && ls work/ 2>/dev/null | head -30 && echo \"---\" && git log --oneline -12", "description": "Lister reports/, work/ et derniers commits"}`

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
agent-local
atomes_cohortes.py
attente_portes.sh
banc-contenu-run1.log
banc-contenu-run3b.log
banc-contenu-run3c.log
banc-contenu-run3.log
banc-contenu-verif.json
banc-perform
… [2212 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-flux-a6.2.md reports/rapport-palier1-banc.md reports/rapport-porte-n2.md reports/rapport-livres-paralleles.md reports/rapport-ocr-seuil.md reports/rapport-banc-rag-contenu.md 2>&1", "description": "Compter les l … [22 caractères tronqués]`

  ```
182 reports/rapport-flux-a6.2.md
   249 reports/rapport-palier1-banc.md
   203 reports/rapport-porte-n2.md
   405 reports/rapport-livres-paralleles.md
   234 reports/rapport-ocr-seuil.md
   224 reports/rapport-banc-rag-contenu.md
  1497 total
  ```

### 🤖 Assistant

⏵ Lecture des fiches et JSON associés

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-flux-a6.2.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-flux-a6.2.md</path>
<type>file</type>
<content>
1: # A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas
2: 
3: > **En une ligne** : sur le petit modèle (0,53 Go, 24 couches), une passe de 128 jetons
4: > **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**
5: > pour charger le modèle ; la trace ne change **ni la perplexité (22,7321) ni un seul octet
6: > lu**. Le flux est donc mesurable **à part** du chargement. Et le calcul sur le 30B montre
7: > pourquoi A6.2 s'est trompé de poste : ses **210,6 Go d'experts par passe** (11,4× le
8: > fichier de 18,56 Go) sont lus **en RAM**, jamais sur le disque — le disque ne peut voir
9: > que les 17,3 Go du chargement.
10: >
11: > **Ligne de roadmap** : A6.2 (les MoE locaux, le flux) · **Date** : 2026-12-01 · Données :
12: > [`flux-a6.2.json`](flux-a6.2.json) · Dispositif :
13: > [`work/flux-a6.2/mesure_flux.sh`](../work/flux-a6.2/mesure_flux.sh) et
14: > [`work/flux-a6.2/repetitions.sh`](../work/flux-a6.2/repetitions.sh) · Dépouill
… [12992 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -c reports/flux-a6.2.json reports/palier1-banc.json reports/porte-n2.json reports/livres-paralleles.json reports/ocr-seuil.json reports/banc-rag-contenu.json tools/porte-n2.sh", "description": "Taille des JSON et du script porte-n … [3 caractères tronqués]`

  ```
12074 reports/flux-a6.2.json
 41735 reports/palier1-banc.json
  3360 reports/porte-n2.json
114457 reports/livres-paralleles.json
 20177 reports/ocr-seuil.json
246139 reports/banc-rag-contenu.json
  5708 tools/porte-n2.sh
443650 total
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-banc.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-palier1-banc.md</path>
<type>file</type>
<content>
1: # Le banc du palier 1 — 50 octets sur trois prompts
2: 
3: > **Ligne de roadmap** : N2 (le natif) · **Date** : 2026-12-01 · **Verdict** : ⚠️ **le critère
4: > n'est pas atteint au sens strict, il est approché.** Le 73 M du palier 1
5: > (`work/n2ac/mix1024-100m-palier1.drvm`, PPL val 3,0209) écrit du **français local** sur les
6: > trois prompts ; 2 des 3 sorties **greedy bouclent** avant 50 octets et les 3 échantillonnées
7: > contiennent une faute (mot inventé, sémantique). Le 34 M de référence
8: > (`work/n2ac/mix1024-60k.drvm`, PPL val 2,4038) produit du **bruit numérique** sur les 3 : le
9: > palier 1 le bat nettement, malgré une PPL **pire** — mots pleins V14 sur la génération
10: > **0,715 / 0,539** contre **0,188 / 0,067**, et **0,000** pour les deux contrôles. La clause
11: > « répétition ≤ 3 » est satisfaite par **les deux** modèles (max 2) : à 50 octets, elle ne sépare
12: > pas le français du bruit.
13: 
14: ## 1. Ce que les restes de session contenaient — et ne contenaient pas
15: 
16: Les fichiers non committés `reports/banc-generation-q11…q28.js
… [15482 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor f in [\"flux-a6.2\",\"porte-n2\",\"ocr-seuil\",\"palier1-banc\",\"livres-paralleles\",\"banc-rag-contenu\"]:\n    d=json.load(open(f\"reports/{f}.json\"))\n    print(\"=\"*20,f)\n    def walk(o,pre … [777 caractères tronqués]`

  ```
==================== flux-a6.2
schema: drave.a6.2-flux
version: 1
date: 2026-12-01
ligne: A6.2
titre: le flux d'activations mesuré à part du chargement ; le joint experts du 30B est en RAM
modele: dict[6]
  nom: Qwen2.5-0.5B-Q8_0.gguf
  chemin: models/Qwen2.5-0.5B-Q8_0.gguf
  octets: 531068480
  couches: 24
  hidden: 896
  quantification: Q8_0
dispositif: dict[11]
  harnais: list[2]
    [0]: work/flux-a6.2/mesure_flux.sh
    [1]: work/flux-a6.2/repetitions.sh
  depouillement: work/flux-a6.2/depouille.py
  jetons: 128
  contexte: 256
  threads: 20
  ids: /tmp/ids30.txt
  froid: posix_fadvise(POSIX_FADV_DONTNEED) sur le fichier du modèle
  chaud: même passe immédiatement après, sans éviction
  lecture: /usr/bin/time -v File system inputs (blocs de 512 o)
  trace: --trace-flux (DRVF v2, 3 o par activation)
  repetitions: 3 par cellule pour les 4 cellules froid/chaud × sans/avec trace
mesure: dict[6]
  passes: dict[7]
    A_froid_128: dict[8]
    B_chaud_128: dict[8]
    C_froid_128_trace: dict[11]
    D_chaud_128_trace: dict[11]
    E_froid_128_c0: dict[11]
    F_froid_32: dict[8]
    G_froid_128_c99: dict[11]
  medianes: dict[4]
    froid_sans: dict[6]
    froid_trace: dict[6]
    ch
… [29303 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2.md</path>
<type>file</type>
<content>
1: # N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856
2: 
3: > **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-12-01 · **Verdict** : le
4: > chiffre publié **2,7856** (PPL RoPE à 1 024 octets sur `data/corpus_propre`) est **reproduit à
5: > l'identique** (2,7856 deux fois, test **2,8566**, contrôle permuté **1 636,11**), et il tient
6: > maintenant dans une porte : **`tools/porte-n2.sh`**, 27 s de GPU, code **0** en non-régression
7: > (≤ 2,80), code **1** en mode chantier (seuil 2,5). Le seuil scientifique **n'est pas atteint** :
8: > il manque **0,2856** en validation et **0,3566** en test. Le **palier 1** (`mix1024-100m-palier1.pt`,
9: > 73,4 M, positions absolues, corpus wiki de 3,7 Go) donne **13,4683** au mètre absolu et
10: > **34,4472** au mètre RoPE sur le corpus propre : **aucun** de ces chiffres n'est comparable à
11: > son **3,02** (autre corpus, autre architecture) ni au seuil **2,5**.
12: 
13: ## La question
14: 
15: `reports/rapport-etat-n2.md` laisse trois ch
… [12953 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md</path>
<type>file</type>
<content>
1: # Le seuil des textes courts — 645 documents, 1 909 caractères, aucun au-delà de 48 : garder 50
2: 
3: > **Ligne** : **R4.4** (vision/OCR, scans réels) · **D** (données du dossier vivant) · **Date** :
4: > 2026-12-01 · **Statut** : ✅ **décision mesurée** — le seuil de la campagne reste **50
5: > caractères** ; le lot « pages présentes, texte < 50 car. » est **du bruit à 80,6 %**, pas des
6: > textes courts.
7: > **Dispositif** : l'index de campagne `work/dossier-vivant/ocr-index.jsonl` (1 232 lignes) ;
8: > `pdfinfo` (pages, taille de page) ; la **même** fonction d'OCR que la campagne
9: > (`tools.ocr_scans.ocr_pdf`, 150 dpi, `fra+eng`, plafond 40 pages) ré-exécutée sur **645/645**
10: > documents du lot ; les empreintes **MD5** (doublons exacts) ; le contrôle à **300 dpi** ; le
11: > banc de recherche `recherche-banc-ocr-*` (n = 5). **Travaux** :
12: > `work/ocr-seuil/` (scripts et sorties). **JSON** : [`ocr-seuil.json`](ocr-seuil.json).
13: > **Temps** : ~20 min de calcul (dont 457 s de ré-OCR), 3,7 min de mur pour le ré-OCR (2 processus).
14: 
15: ## 1. Le seu
… [15324 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md", "limit": 220}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-banc-rag-contenu.md", "limit": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
1: # D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction
2: 
3: > **Ligne de roadmap** : D (les données) · **Date** : 2026-12-01 · **Verdict** : **5 paires réelles**
4: > extraites — 10 volumes, **7 330 954 octets**, **1 226 225 mots**. Les **3 paires de la note
5: > d'ingestion sont retrouvées**, mais **Monte-Cristo est partiel** : le français n'est que le tome I,
6: > **31 chapitres sur 117**. Le corpus dit « vérifié » de Panini **ne l'est pas** : **3 de ses 11
7: > fichiers sont faux**. Gutenberg répond **503** (`retry-after: 21600`) : aucune traduction
8: > manquante n'a pu être téléchargée.
9: 
10: ## 1. Le dispositif
11: 
12: | élément | valeur |
13: |---|---|
14: | bases | `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es,de}.db` (SQLite, colonne `raw_text`) |
15: | corpus Panini | `data/gutenberg_multilingual_verified/` (11 fichiers, 6 œuvres) ; `data/gutenberg_multilingual_corpus/` (11 fichiers, 6 œuvres) |
16: | corpus Qtrinet | `data/wikisource/` (11 livres français, manifeste `reports/corpus-wikisource.json`) 
… [15066 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-banc-rag-contenu.md</path>
<type>file</type>
<content>
1: # Le banc RAG à gold de contenu — 25 questions, 3 répétitions, le fait dans le texte (Phase D)
2: 
3: > **Statut** : ✅ **mesuré le 2026-12-01 à 15 h 40** : **25 questions de contenu** sur **25 documents
4: > distincts** de `work/dossier-vivant/`, dont le gold est un **fait vérifié dans les 40 premières
5: > pages** (un nom, un nombre, une date, une définition), posées **3 fois** à **température 0** à
6: > **Qwen2.5-3B-Instruct**, avec les **3 premiers textes** (fusion BM25 + titre) et un **passage
7: > autour de la question**. Résultats : **retrieval@3 100 %** (fusion), **réponse@1 84 %**,
8: > **citation@1 84 %**, **fidélité@1 96 %**, **602 ms** par réponse. Le **contrôle négatif** est
9: > **2/2** : le modèle refuse les deux questions dont la réponse n'est pas dans la bibliothèque.
10: > **Verdict** : ✅ **le RAG de contenu est mesurable** — 84 % de réponses justes, proche des 86 % de
11: > la famille « auteur », mais **le maillon faible a changé** : ce n'est plus le retrieval (100 % en
12: > fusion), c'est le **choix du passage** (la phrase-preuve exacte
… [12901 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lancement de la porte N2 et inventaire des artefacts de mesure

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && mkdir -p work/verification-croisee && ls work/ocr-seuil/ && echo \"---LIVRES---\" && ls data/livres_paralleles/ && echo \"---FLUX---\" && ls -l work/flux-a6.2/ | head -30", "description": "Créer work/verification-croisee et lister ar … [9 caractères tronqués]`

  ```
analyser.py
classer.py
classification.jsonl
controle_300dpi.py
dedup.json
dedup.py
delais.json
ids-succes-courts.json
__pycache__
reocr-0.jsonl
reocr-1.jsonl
reocr.py
reocr-succes.jsonl
reocr_succes.py
verifier_delais.py
---LIVRES---
alice-au-pays-des-merveilles
crime-et-chatiment
monte-cristo
README.md
romeo-et-juliette
tour-du-monde-80-jours
---FLUX---
total 130824
-rw-r--r--. 1 stephane stephane     1440  1 déc 15:00 A_froid_128.log
-rw-r--r--. 1 stephane stephane      932  1 déc 15:00 A_froid_128.temps
-rw-r--r--. 1 stephane stephane     1440  1 déc 15:00 B_chaud_128.log
-rw-r--r--. 1 stephane stephane      925  1 déc 15:00 B_chaud_128.temps
-rw-r--r--. 1 stephane stephane 16592092  1 déc 15:00 C.drvf
-rw-r--r--. 1 stephane stephane     1549  1 déc 15:00 C_froid_128_trace.log
-rw-r--r--. 1 stephane stephane      970  1 déc 15:00 C_froid_128_trace.temps
-rw-r--r--. 1 stephane stephane     1548  1 déc 15:00 D_chaud_128_trace.log
-rw-r--r--. 1 stephane stephane      963  1 déc 15:00 D_chaud_128_trace.temps
-rw-r--r--. 1 stephane stephane 16592092  1 déc 15:00 D.drvf
-rw-------. 1 stephane stephane     6923  1 déc 15:05 depouille.py
-rw-r--r--. 1 stephane stephane   343322  1 déc 1
… [1209 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader 2>/dev/null; git status --porcelain | head -20", "description": "Vérifier GPU et état git"}`

  ```
1 MiB, 16384 MiB
1 MiB, 16384 MiB
 M journal/README.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
 M tools/structures
?? journal/sessions/0057eac2-1cb9-42bc-8450-d668f60ead8e/
?? journal/sessions/778e50a5-7bcc-4195-99e0-a16ec3d59c2f/
?? journal/sessions/b459ee3f-4cc5-4589-a1a8-acffbf87f872/
?? journal/sessions/c51298dc-4a9a-4fe7-bdb3-a1a2cd7f5637/
?? journal/sessions/e93eca51-064c-46a4-a1bd-f819b574a421/
?? journal/sessions/edda3594-0c98-4a93-b187-b3e6bb7ecf18/
?? reports/banc-grammaticalite-q18.json
?? reports/banc-grammaticalite-q21.json
?? reports/banc-grammaticalite-q22.json
?? reports/banc-grammaticalite-q23.json
?? reports/banc-grammaticalite-q24.json
?? reports/banc-grammaticalite-q25.json
?? reports/banc-grammaticalite-q26.json
?? reports/banc-grammaticalite-q27.json
?? reports/banc-grammaticalite-q28.json
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup bash tools/porte-n2.sh --json work/verification-croisee/porte-n2.json > work/verification-croisee/porte-n2.log 2>&1 & echo \"job $!\"", "description": "Lancer porte-n2 en arrière-plan", "run_in_background": true}`

  ```
started background job bash-1697
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/livres-paralleles.json\"))\nfor nom,o in d[\"oeuvres\"].items():\n    print(nom, json.dumps(o, ensure_ascii=False)[:700])\n    print()\nEOF", "description": "Inspecter la str … [34 caractères tronqués]`

  ```
monte-cristo {"fichiers": {"en": {"octets": 2706052, "sha256": "a8d3b3bb257b45d0e52836bba4ab47f11596ee6f81b8fce4d003e58fff3cf667", "utf8_valide": true, "erreur_utf8": null, "bom": false, "crlf": 0, "nul": 0, "remplacement": 0, "mojibake": 0, "lignes": 61301, "ligne_max": 71, "controles": 0, "mots": 463433, "mots_distincts": 17368, "langue_scores": {"en": 0.2897, "fr": 0.0027, "de": 0.0004, "es": 0.0026}, "langue_detectee": "en", "chapitres": {"chapter": 234, "chapitre": 0, "scene": 1}, "pg_start": 0, "pg_end": 2627313, "pg_entete_octets": 0, "pg_pied_octets": 48, "debut": "*** START OF THE PROJECT GUTENBERG EBOOK 1184 *** / THE COUNT OF MONTE CRISTO / by Alexandre Dumas [père] / Contents", "fin": "refere

romeo-et-juliette {"fichiers": {"en": {"octets": 144501, "sha256": "754d169a16d1d28f0f6fbefa2b79c136a6c35eeea0983f8c1bb7b8f51400d4ea", "utf8_valide": true, "erreur_utf8": null, "bom": false, "crlf": 0, "nul": 0, "remplacement": 0, "mojibake": 0, "lignes": 5273, "ligne_max": 71, "controles": 0, "mots": 26011, "mots_distincts": 3766, "langue_scores": {"en": 0.2028, "fr": 0.0, "de": 0.0011, "es": 0.0003}, "langue_detectee": "en", "chapitres": {"chapter": 0, "chapitre": 0, "scene": 48
… [2410 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, hashlib, re, os\nd=json.load(open(\"reports/livres-paralleles.json\"))\nMOT=re.compile(r\"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*\")\ntot_o=tot_m=0; ecarts=[]\nfor nom,o in d[\"oeuvres\" … [1434 caractères tronqués]`

  ```
monte-cristo/en: octets 2706052 (json 2706052) mots 463433 (json 463433) sha OK
monte-cristo/fr: octets 747954 (json 747954) mots 121603 (json 121603) sha OK
romeo-et-juliette/en: octets 144501 (json 144501) mots 26011 (json 26011) sha OK
romeo-et-juliette/fr: octets 246163 (json 246163) mots 39582 (json 39582) sha OK
crime-et-chatiment/en: octets 1201725 (json 1201725) mots 207273 (json 207273) sha OK
crime-et-chatiment/es: octets 1102944 (json 1102944) mots 177863 (json 177863) sha OK
alice-au-pays-des-merveilles/en: octets 151191 (json 151191) mots 26646 (json 26646) sha OK
alice-au-pays-des-merveilles/fr: octets 184217 (json 184217) mots 29558 (json 29558) sha OK
tour-du-monde-80-jours/en: octets 383991 (json 383991) mots 63492 (json 63492) sha OK
tour-du-monde-80-jours/fr: octets 462216 (json 462216) mots 70764 (json 70764) sha OK
TOTAL octets 7330954 mots 1226225
attendu 7 330 954 / 1 226 225 -> OK
ecarts: []

--- onze_gutenberg_verifie ---
ABSENT data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_en.txt
ABSENT data/gutenberg_multilingual_verified/alice_wonderland/alice_wonderland_fr.txt
ABSENT data/gutenberg_multilingual_verified/around_world_80_days/arou
… [665 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -l work/n2ac/propre512-8k.pt && sha256sum work/n2ac/propre512-8k.pt && sha256sum data/corpus_propre/val.txt data/corpus_propre/test.txt", "description": "Vérifier sha256 du checkpoint et du corpus"}`

  ```
-rw-r--r--. 1 stephane stephane 137248474  3 nov 02:01 work/n2ac/propre512-8k.pt
37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc  work/n2ac/propre512-8k.pt
d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57  data/corpus_propre/val.txt
566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531  data/corpus_propre/test.txt
  ```

### 👤 Utilisateur

background job bash-1697 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && nohup bash tools/porte-n2.sh --json work/verification-croisee/porte-n2.json > work/verification-croisee/porte-n2.log 2>&1 & echo "job $!") finished [status: completed, exit code: 0]. Read its output with job_output.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/verification-croisee/porte-n2.log && echo \"=== JSON ===\" && python3 -c \"import json;d=json.load(open('work/verification-croisee/porte-n2.json'));print(json.dumps(d['mesures'],indent=1));print(d['verdict'])\"", "descriptio … [38 caractères tronqués]`

  ```
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/propre512-8k.pt (137 248 474 o)
  sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,7856   (6.6 s)
  val   1 024 : 2,7856   (6.5 s, exécution 2)
=== JSON ===
[stderr]
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import json;d=json.load(open('work/verification-croisee/porte-n2.json'));print(json.dumps(d['mesures'],indent=1));print(d['verdict'])
                            ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'work/verification-croisee/porte-n2.json'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls data/ | head -40 && echo \"---\" && find . -maxdepth 4 -type d -name \"*gutenberg*verified*\" 2>/dev/null; find /home/stephane/Data13TB/stephane/GitHub -maxdepth 5 -type d -name \"gutenberg_multilingual_verified\" 2>/dev/null", "d … [53 caractères tronqués]`

  ```
adaptateurs
alignement
composition-etats.npz
composition-verne-14b-etats.npz
composition-verne-7b-etats.npz
composition-verne-etats.npz
composition-verne-large-etats.npz
composition-verne-plan-etats.npz
consignes_train.jsonl
consignes_val.jsonl
corpus_en.txt
corpus_en_val.txt
corpus_fr_litterature.txt
corpus_fr_train.txt
corpus_fr.txt
corpus_fr_val.txt
corpus_litt_propre
corpus_mixte_dev.txt
corpus_mixte_litt2.txt
corpus_mixte_litt.txt
corpus_mixte_propre.txt
corpus_mixte.txt
corpus_multi_train.txt
corpus_multi.txt
corpus_multi_val.txt
corpus_nonambigu
corpus_ocr
corpus_ocr_cegep
corpus_ocr_cegep_avant_micro
corpus_ocr_cegep_micro
corpus_ocr_cegep_pilote-2pages
corpus_pdf
corpus_pdf_documents
corpus_propre
corpus_repo_propre
corpus_repo.txt
corpus_wiki_ar
corpus_wiki_ar_texte
corpus_wiki_de
corpus_wiki_de_texte
---
/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ps aux | grep -E \"porte_n2|porte-n2|eval_longueurs\" | grep -v grep | head; sleep 15; echo \"--- après 15 s ---\"; tail -20 work/verification-croisee/porte-n2.log; ls -l work/verification-croisee/", "description": "Attendre la fin r … [22 caractères tronqués]`

  ```
--- après 15 s ---
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/propre512-8k.pt (137 248 474 o)
  sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,7856   (6.6 s)
  val   1 024 : 2,7856   (6.5 s, exécution 2)
  test  1 024 : 2,8566   (6.5 s)
  perm. 1 024 : 1636,1104   (6.6 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence 2,7856 (écart 0,0000)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
  json         : work/verification-croisee/porte-n2.json
total 8
-rw-r--r--. 1 stephane stephane 3378  1 déc 15:51 porte-n2.json
-rw-r--r--. 1 stephane stephane 1112  1 d
… [21 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, hashlib, os\nd=json.load(open(\"reports/livres-paralleles.json\"))\nbase=\"/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified\"\nn_ok=0; tot=0\nfor rel,meta in d[\"onze … [448 caractères tronqués]`

  ```
sha ok 11 / 11
  ```

### 🤖 Assistant

⏵ Porte N2 reproduite à l'identique ; audit du flux et du palier 1

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 1,80p work/flux-a6.2/mesure_flux.sh && echo \"---\" && ls -l models/Qwen2.5-0.5B-Q8_0.gguf /tmp/ids30.txt drave-core/target/release/drave 2>&1", "description": "Lire le script de mesure du flux"}`

  ```
#!/bin/bash
# mesure_flux.sh — A6.2 : séparer le CHARGEMENT du FLUX d'activations.
#
# Chaque passe est jouée deux fois : à froid (pages du modèle évincées par
# posix_fadvise) et à chaud (sans éviction). Le contraste dit ce qui est du
# disque (chargement) et ce qui reste quand le disque ne lit plus (le flux).
#
# Usage : work/flux-a6.2/mesure_flux.sh
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
D=./drave-core/target/release/drave
M=models/Qwen2.5-0.5B-Q8_0.gguf
IDS=/tmp/ids30.txt
OUT=work/flux-a6.2
EVINCER=/home/stephane/gpu-env/bin/python

evincer() {
  "$EVINCER" - "$M" <<'PY'
import os, sys
f = os.open(sys.argv[1], os.O_RDONLY)
os.posix_fadvise(f, 0, os.fstat(f).st_size, os.POSIX_FADV_DONTNEED)
os.close(f)
PY
}

run() {  # run <nom> <froid|chaud> <args...>
  local nom=$1 etat=$2; shift 2
  [ "$etat" = froid ] && evincer
  /usr/bin/time -v "$D" "$M" --ppl "$IDS" --ctx 256 --threads 20 "$@" \
      > "$OUT/$nom.log" 2> "$OUT/$nom.temps"
  echo "$nom $etat exit=$?"
}

run A_froid_128         froid --limit 128
run B_chaud_128         chaud --limit 128
run C_froid_128_trace   froid --limit 128 --trace-flux "$OUT/C.drvf"
run D_chaud_128_trace   chaud --limit 1
… [502 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/palier1-banc.json\"))\nfor nom,m in d[\"modeles\"].items():\n    print(\"=\"*15,nom)\n    print(json.dumps({k:v for k,v in m.items() if k!=\"impls\" and k!=\"architecture\"}, … [347 caractères tronqués]`

  ```
=============== palier1_73m
{"drvm": "work/n2ac/mix1024-100m-palier1.drvm", "role": "palier 1", "chargement_s": 1.4, "parametres": 73366568, "ppl_val": 3.0208581484129358, "regimes": {"greedy": {"lignes": [{"octets_generes": 50, "utf8": {"strict": true, "invalides": 0, "queue_incomplete": false}, "texte_genere": " un film de Jean Bertrand et de Jean Bertrand et d", "texte_complet": "La France est un film de Jean Bertrand et de Jean Bertrand et d", "mots": 14, "mots_valides_v14": 0.7143, "mots_valides_50k": 0.6429, "mots_valides_v14_generation": 0.7273, "mots_valides_50k_generation": 0.6364, "repetition_trigrammes": 2, "repetition_trigrammes_generation": 2, "repetition_mots": {"max_2grammes": {"occurrences": 2, "ngramme": ["de", "jean"]}, "max_3grammes": {"occurrences": 2, "ngramme": ["de", "jean", "bertrand"]}, "max_
 impl: "defaut"
 regime greedy : {"lignes": [{"octets_generes": 50, "utf8": {"strict": true, "invalides": 0, "queue_incomplete": false}, "texte_genere": " un film de Jean Bertrand et de Jean Bertrand et d", "texte_complet": "La France est un film de Jean Bertrand et de Jean Bertrand et d", "mots": 14, "mots_valides_v14": 0.7143, "mots_valides_50k": 0.6429, "mots_valide
… [5887 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rIl \"V14\\|v14\" tools work/palier1-banc reports/palier1-banc.json 2>/dev/null | head -20; echo \"---\"; ls work/palier1-banc/ 2>/dev/null; echo \"---\"; find data -iname \"*v14*\" 2>/dev/null | head", "description": "Chercher … [17 caractères tronqués]`

  ```
tools/wiki_apparie.py
tools/corpus_wikipedia.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_vendor/certifi/cacert.pem
tools/docwatch/.venv/lib/python3.13/site-packages/certifi/cacert.pem
tools/corpus_wikipedia_texte.py
tools/chantier/plan.json
tools/genealogie_deux_faces.py
tools/panini_334.py
tools/protocole_date.py
tools/atomes_prediction.py
tools/panini_signatures_26.py
tools/panini_manifeste.py
tools/ecart_natif_nipada.py
tools/rsn_atomes.py
tools/sonde_atomes.py
tools/flou_calibration.py
tools/v14_francais.py
tools/chef_v14.py
tools/extraire_tmx.py
tools/nuit-27-11.sh
---
banc.log
banc.py
banc-reference.log
fix_unigramme.py
merge.py
mesures.json
mesures-reference.json
parite.py
__pycache__
rejeu.py
vocab50k.json
---
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/palier1-banc.json\"))\nfor nom,m in d[\"modeles\"].items():\n    print(\"=\"*10,nom)\n    for reg,rv in m.get(\"regimes\",{}).items():\n        print(\" \",reg, \"cles:\", li … [484 caractères tronqués]`

  ```
========== palier1_73m
  greedy cles: ['lignes', 'agregat']
   0: gen=' un film de Jean Bertrand et de Jean Bertrand et d'
      v14gen=0.7273 v14full=0.7143 50kgen=0.6364 rep=2
   1: gen='te de la commune de Berlin est un chanteur de la c'
      v14gen=0.6667 v14full=0.6923 50kgen=0.9167 rep=1
   2: gen=' de Paris et de la commune de Paris et de la commu'
      v14gen=0.75 v14full=0.6667 50kgen=1.0 rep=2
    agregat = {'textes': 3, 'mots_valides_v14': 0.6911, 'mots_valides_50k': 0.8297, 'repetition_trigrammes_max': 2, 'repetition_trigrammes_gen_max': 2, 'plus_long_segment_repete_max': 24, 'plus_long_cycle_max': 20, 'utf8_strict': 3, 'octets_invalides': 0, 'gv_moyen': 1.33, 'gn_moyen': 1.33, 'ciment': 0.6435, 'attaches': 0.7996, 'sans_verbe': 0.3333, 'secondes': 367.86}
  top40_0.5 cles: ['lignes', 'agregat']
   0: gen=" créée en 1938 par le portrait de l'architecte C"
      v14gen=0.4444 v14full=0.5 50kgen=1.0 rep=1
   1: gen="ine de l'année 1969 est élu à l'année 1960 et "
      v14gen=0.6 v14full=0.6364 50kgen=1.0 rep=1
   2: gen=', comme précisément à Marseille Pays et réalis'
      v14gen=0.5714 v14full=0.5 50kgen=0.7143 rep=1
    agregat = {'textes': 3, 'mots_valides_v14': 0.
… [3102 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"v14\\|V14\\|lexique\\|50k\" work/palier1-banc/banc.py | head -40; echo \"---\"; sed -n 1,60p work/palier1-banc/banc.py", "description": "Lire la méthode V14 du banc"}`

  ```
16:(lexique V14 23 k et 50 k formes du corpus), répétition (trigrammes de mots,
69:def charger_vocab_50k(cache: pathlib.Path) -> set[str]:
83:def charger_vocab_v14() -> set[str]:
84:    d = np.load(RACINE / "reports/lexique-v14-30k.npz", allow_pickle=True)
156:def mesurer(texte: str, prompt: str, gen: bytes, vocab_v14: set[str],
157:            vocab_50k: set[str], analyseur) -> dict:
165:    val14 = sum(1 for m in mots if m in vocab_v14) / max(1, len(mots))
166:    val50 = sum(1 for m in mots if m in vocab_50k) / max(1, len(mots))
167:    val14_gen = sum(1 for m in gen_mots if m in vocab_v14) / max(1, len(gen_mots))
168:    val50_gen = sum(1 for m in gen_mots if m in vocab_50k) / max(1, len(gen_mots))
187:        "mots_valides_v14": round(val14, 4),
188:        "mots_valides_50k": round(val50, 4),
189:        "mots_valides_v14_generation": round(val14_gen, 4),
190:        "mots_valides_50k_generation": round(val50_gen, 4),
260:def run_modele(nom: str, spec: dict, vocab_v14, vocab_50k, analyseur,
280:            m = mesurer(prompt, prompt, gen, vocab_v14, vocab_50k, analyseur)
293:                "mots_valides_v14": round(sum(l["mots_valides_v14"] for l in lignes) / n, 4),
294:    
… [3188 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && find . -maxdepth 3 \\( -iname \"*lexique*\" -o -iname \"*v14*\" \\) -not -path \"./tools/docwatch/*\" 2>/dev/null | head -20; echo \"---\"; grep -rn \"22882\" tools work/palier1-banc 2>/dev/null | head", "description": "Localiser le  … [28 caractères tronqués]`

  ```
./reports/rapport-pensee-lexique-verbal.md
./reports/pensee-lexique-verbal.json
./reports/rapport-pensee-lexique-elargi.md
./reports/pensee-lexique-elargi.json
./reports/banc-generation-v14.json
./reports/banc-grammaticalite-v14.json
./reports/v14-lexique-fr.json
./reports/rapport-v14-francais.md
./reports/v14-francais-30k.json
./reports/rapport-v14-francais-30k.md
./reports/chef-v14-2k.json
./reports/rapport-chef-v14.md
./reports/chef-v14-lectures.json
./reports/rapport-chef-v14-lectures.md
./reports/chef-v14-folds.json
./reports/v14-francais.json
./reports/v14-filtre.json
./reports/rapport-v14-filtre.md
./reports/chef-v14-mlp.json
./reports/rapport-chef-v14-mlp.md
---
tools/tokenizer_kimi/tiktoken.model:22883:LkFycmF5 22882
tools/tokenizer_kimi/tiktoken.model:122883:5pyJ5LqG5a2p5a2Q 122882
work/palier1-banc/banc.log:1:lexiques : V14 22882 mots · 50k 50000 formes (60.5 s)
work/palier1-banc/banc-reference.log:1:lexiques : V14 22882 mots · 50k 50000 formes (0.0 s)
work/palier1-banc/mesures-reference.json:16:   "v14": 22882,
work/palier1-banc/mesures.json:16:   "v14": 22882,
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 60,100p work/palier1-banc/banc.py && sed -n 150,200p work/palier1-banc/banc.py", "description": "Lire le tokeniseur et le calcul V14"}`

  ```
}

PONCT = string.punctuation + "«»…—–’‘“”"


def normaliser(mot: str) -> str:
    return mot.strip(PONCT).lower()


def charger_vocab_50k(cache: pathlib.Path) -> set[str]:
    if cache.exists():
        return set(json.loads(cache.read_text(encoding="utf-8")))
    corpus = RACINE / "data/wiki_mix/propre/train.txt"
    c = collections.Counter()
    with corpus.open("r", encoding="utf-8", errors="replace") as f:
        for ligne in f:
            c.update(ligne.split())
    vocab = sorted({m for m, _ in c.most_common(50_000)})
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(vocab, ensure_ascii=False), encoding="utf-8")
    return set(vocab)


def charger_vocab_v14() -> set[str]:
    d = np.load(RACINE / "reports/lexique-v14-30k.npz", allow_pickle=True)
    mots = d["mots"].tobytes().decode("utf-8", "replace").split("\n")
    return {normaliser(m) for m in mots if m.strip()}


def utf8_etat(b: bytes) -> dict:
    try:
        b.decode("utf-8")
        strict = True
    except UnicodeDecodeError:
        strict = False
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    txt = dec.decode(b, final=False)  # la queue incomplète n'est pas un
… [2494 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport numpy as np\nz=np.load(\"reports/lexique-v14-30k.npz\",allow_pickle=True)\nprint(z.files)\nfor k in z.files:\n    a=z[k]\n    print(k,a.dtype,a.shape,type(a.flat[0]) if a.size else None)\n    print(repr(a.fl … [87 caractères tronqués]`

  ```
['poids', 'mots']
poids float16 (22999, 14) <class 'numpy.float16'>
np.float16(0.2622)
mots uint8 (212237,) <class 'numpy.uint8'>
np.uint8(39)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -2 work/ocr-seuil/reocr-0.jsonl | cut -c1-500; echo; echo \"--- classification ---\"; head -2 work/ocr-seuil/classification.jsonl | cut -c1-500; echo; wc -l work/ocr-seuil/*.jsonl work/dossier-vivant/ocr-index.jsonl 2>/dev/null" … [45 caractères tronqués]`

  ```
{"id": "528bf0782af67efc", "pages_ocr": 1, "car_total": 45, "car_par_page": [45], "texte": "Android Continuous Integration And Deployment", "ms": 2162}
{"id": "2d7d90ee576077b6", "pages_ocr": 1, "car_total": 17, "car_par_page": [17], "texte": "Venant [Ser amma)", "ms": 1001}

--- classification ---
{"id": "5ed8bf62c18e6cd8", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Dewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf", "pages": 0, "taille_pts": 0.0, "classe": "sans_pages", "timeout": true, "secondes": 8.0, "ms_ocr": 4122, "taille_octets": 644861933}
{"id": "9412db21dff2ae7d", "source": "Bibliotheque", "relpath": "Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf", "pages": 0, "taille_pts": 0.0, "classe": "sans_pages", "timeout": true, "secondes": 8.0, "ms_ocr": 15365, "taille_octets": 1319366663}

   947 work/ocr-s
… [194 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/ocr-seuil.json\"))\nprint(json.dumps(d[\"lot_pages_sans_texte\"][\"distribution\"],ensure_ascii=False))\nprint(json.dumps(d[\"classification\"][\"classes\"][\"pages_sans_text … [265 caractères tronqués]`

  ```
{"0": 520, "1-9": 44, "10-19": 55, "20-29": 7, "30-49": 19, ">=50": 0}
{"lignes": 645, "sources": {"pdf": 605, "Biblio": 37, "Bibliotheque": 3}, "pages": {"somme": 1266, "mediane": 1, "max": 96, "une_page": 628}, "octets_somme": 961525018, "timeouts_pdfinfo": 0}
delais n 14
{"etat_du_29_11": {"pages_sans_texte": 646, "sans_pages": 210, "page_minuscule": 91}, "refait_le_01_12": {"pages_sans_texte": 645, "sans_pages": 211, "page_minuscule": 91}, "cause": "pdfinfo 8 s ici contre 20 s dans etat_ocr.py : 1 document bascule en sans_pages"}
  ```

### 🤖 Assistant

⏵ Reproduction d'une passe de flux et recomptage OCR/RAG

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && /usr/bin/time -v ./drave-core/target/release/drave models/Qwen2.5-0.5B-Q8_0.gguf --ppl /tmp/ids30.txt --ctx 256 --threads 20 --limit 128 --trace-flux work/verification-croisee/verif.drvf > work/verification-croisee/flux.log 2> work/v … [295 caractères tronqués]`

  ```
exit=0
-rw-r--r--. 1 stephane stephane 16592092  1 déc 15:53 work/verification-croisee/verif.drvf
    dont en listes (une paire y est un événement) : 0.0 M — le reste est dense (déquantifié ou f32)
    part de l'attention dans le flux total : 8.9 %
    postes (ms/token) : projets-attn 3.65 | rope 0.66 | attention 4.79 | proj+mlp 23.62 | somme 32.73 | reste (tête + échantillonnage) 6.59
    dont tête de sortie 7.20 | notation log-sum-exp 1.61 (le reste du « reste » n'est pas chronométré)
    dont attention : scores 0.40 | softmax 0.20 | somme pondérée + écriture KV 4.19
	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:09.61
	File system inputs: 644296
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, collections\nrows=[]\nfor f in [\"work/ocr-seuil/reocr-0.jsonl\",\"work/ocr-seuil/reocr-1.jsonl\"]:\n    for l in open(f):\n        if l.strip(): rows.append(json.loads(l))\nprint(\"lignes reocr:\",len … [1473 caractères tronqués]`

  ```
lignes reocr: 645
car_total somme: 1909 max: 48 min: 0 zero: 520 ≥50: 0
distribution recomputée: {'0': 520, '1-9': 44, '10-19': 55, '20-29': 7, '30-49': 19, '>=50': 0}
classification: 947
Counter({'pages_sans_texte': 645, 'sans_pages': 211, 'page_minuscule': 91})
sans_texte: 645
sources: Counter({'pdf': 605, 'Biblio': 37, 'Bibliotheque': 3})
f*.pdf: 611
pages somme: 1266 une page: 628
octets somme: 961525018
ids lot/reocr: 645 645 intersection: 645
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"ppl|PPL|trace|listes|octets|écrit\" work/verification-croisee/flux.log | head -20; echo \"=== JSON audit ===\"; python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/flux-a6.2.json\"))\nf=d[\"mesure\"][\"flux\"]; pc=f[ … [732 caractères tronqués]`

  ```
[trace] flux enregistré dans work/verification-croisee/verif.drvf
[trace] 6144 listes · 5502020 neurones actifs · 17 Mo
    dont en listes (une paire y est un événement) : 0.0 M — le reste est dense (déquantifié ou f32)
    dont attention : scores 0.40 | softmax 0.20 | somme pondérée + écriture KV 4.19
=== JSON audit ===
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
KeyError: 'par_couche'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nq=d[\"questions\"]\nprint(\"n questions:\",len(q))\nprint(\"cles question:\",list(q[0].keys()))\nprint(\"cles rangs:\",q[0][\"rangs\"])\nprint(\"cl … [288 caractères tronqués]`

  ```
n questions: 25
cles question: ['n', 'titre', 'question', 'golds', 'evidence', 'doc_id', 'relpath', 'path', 'rangs', 'retrieval_ok', 'passage_gold', 'passage_preuve', 'preuve_top', 'passages', 'ctx', 'reps', 'ms']
cles rangs: {'bm25': 1, 'titre': 1, 'fusion': 1, 'fusion_auteur': 1}
cles rep: dict_keys(['reponse', 'ms', 'erreur', 'fidelite', 'noms_absents', 'nombres_absents', 'classe', 'cite_gold'])
   reponse = [1] La méthode SADT est apparue en 1977.
   ms = 351
   erreur = None
   fidelite = True
   noms_absents = []
   nombres_absents = []
   classe = juste
   cite_gold = True
negatifs: [('N1', True, [True, True, True]), ('N2', True, [True, True, True])]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/flux-a6.2.json\"))\nf=d[\"mesure\"][\"flux\"]; pc=d[\"mesure\"][\"par_couche\"]\ns=sum(v[\"octets\"] for v in pc.values())\nlst=sum(v[\"listes\"] for v in pc.values())\nact=s … [1001 caractères tronqués]`

  ```
somme par_couche: 16592076 listes: 6144 actifs: 5502020
densite: 99.9454 pct  (json 99.945 )
flux/fichier: 3.1243 pct (json 3.12 )
Mio: 15.823
moyenne/couche: 691336.5 json 691337.0
etat f32: 22020096 ratio: 75.35 json 75.35
blocs -> Mio: 502.68 GiB: 0.49
cles couche: ['listes', 'actifs', 'octets']
min/max: 343306 345826
octets par couche uniques: [343306, 345358, 345370, 345427, 345535]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,collections\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nq=d[\"questions\"]; n=len(q)\nfor mode in [\"bm25\",\"titre\",\"fusion\",\"fusion_auteur\"]:\n    ok=sum(1 for x in q if x[\"rangs\"][m … [1380 caractères tronqués]`

  ```
retrieval@3 bm25: 24/25 = 96.0%
retrieval@3 titre: 22/25 = 88.0%
retrieval@3 fusion: 25/25 = 100.0%
retrieval@3 fusion_auteur: 23/25 = 92.0%
passage_gold: 25 / 25
passage_preuve: 22 / 25
preuve_top: 22 / 25
classes reps: Counter({'juste': 63, 'refus': 9, 'faux': 3})
reponse@1 (1re rep juste): 21 / 25 84.0
reponse@3rep (au moins une juste): 21 / 25
fidelite@1: 24 / 25 96.0
citation@1: 21 / 25 84.0
refus negatifs: 2 / 2
ms moyen: 442.9
agregat: {'retrieval@3_bm25': 0.96, 'retrieval@3_titre': 0.88, 'retrieval@3_fusion': 1.0, 'passage_preuve@1': 0.88, 'reponse@1': 0.84, 'fidelite@1': 0.96, 'negatifs_refus': 2}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in work/flux-a6.2/*.temps; do n=$(basename \"$f\" .temps); p=$(grep -oP \"File system inputs: \\K[0-9]+\" \"$f\"); e=$(grep -oP \"Elapsed \\(wall clock\\) time.*\\): \\K.*\" \"$f\"); echo \"$n blocs=$p mur=$e\"; done; echo \"-- … [202 caractères tronqués]`

  ```
A_froid_128 blocs=1029496 mur=0:09.14
B_chaud_128 blocs=0 mur=0:06.23
C_froid_128_trace blocs=1029496 mur=0:08.89
D_chaud_128_trace blocs=0 mur=0:06.58
E_froid_128_c0 blocs=1029496 mur=0:08.78
experts30 blocs=3563560 mur=0:10.11
F_froid_32 blocs=1029496 mur=0:05.35
G_froid_128_c99 blocs=1029496 mur=0:09.01
R1_chaud_sans blocs=0 mur=0:07.45
R1_chaud_trace blocs=0 mur=0:07.64
R2_chaud_sans blocs=0 mur=0:07.65
R2_chaud_trace blocs=0 mur=0:06.59
R3_chaud_sans blocs=0 mur=0:07.38
R3_chaud_trace blocs=0 mur=0:07.62
S1_froid_sans blocs=1029496 mur=0:09.73
S1_froid_trace blocs=1029496 mur=0:09.76
S2_froid_sans blocs=1029496 mur=0:09.15
S2_froid_trace blocs=1029496 mur=0:09.26
S3_froid_sans blocs=1029496 mur=0:09.77
S3_froid_trace blocs=1029496 mur=0:09.82
--- PPL ---
A_froid_128.log: perplexité 22.7321
B_chaud_128.log: perplexité 22.7321
C_froid_128_trace.log: perplexité 22.7321
D_chaud_128_trace.log: perplexité 22.7321
E_froid_128_c0.log: perplexité 22.7321
execution.log: 
experts30.log: perplexité 141107.8899
F_froid_32.log: perplexité 26.5973
G_froid_128_c99.log: perplexité 22.7321
R1_chaud_sans.log: perplexité 22.7321
R1_chaud_trace.log: perplexité 22.7321
R2_chaud_sans.log: perplexité
… [373 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md", "offset": 220, "limit": 185}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md</path>
<type>file</type>
<content>
220: - **Aucun alignement paragraphe à paragraphe** n'est fait ici : les structures (chapitres, scènes)
221:   sont vérifiées, pas les unités fines. C'est la limite explicite de ce rapport.
222: 
223: ## 8. Les « 11 livres » : deux listes, et une troisième lecture
224: 
225: Le dépôt emploie « les 11 livres » pour **deux ensembles différents**. Il faut les séparer, sinon la
226: question « lesquels manquent ? » n'a pas de réponse.
227: 
228: ### 8.1 Si ce sont les 11 livres Wikisource — **0 manquant**
229: 
230: Les 11 fichiers sont présents, mesurés, cohérents avec le manifeste (§ 6). Ce qui manque n'est pas
231: le fichier, c'est la **contrepartie** : 1 paire existe (*Le Tour du monde*), 1 candidat
232: (*Les Misérables*), **8 traductions anglaises ne sont pas téléchargées** (Les Trois Mousquetaires,
233: Madame Bovary, Germinal, Le Rouge et le Noir, Vingt mille lieues, Bel-Ami, Le Père Goriot, La Mare au
234: Diable). Où les prendre : `gutenberg.org`, traduction anglaise du même titre ; identifiants à
235: confirmer au catalogue (le réseau est en 503).
23
… [11772 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, string, numpy as np\nPONCT = string.punctuation + \"«»…—–’‘“”\"\ndef norm(m): return m.strip(PONCT).lower()\nz=np.load(\"reports/lexique-v14-30k.npz\",allow_pickle=True)\nV={norm(m) for m in z[\"mots\" … [824 caractères tronqués]`

  ```
lexique V14: 22882
palier1_73m     greedy     par ligne [0.7273, 0.6667, 0.75] moyenne 0.7146 arrondi 0.715
palier1_73m     top40_0.5  par ligne [0.4444, 0.6, 0.5714] moyenne 0.5386 arrondi 0.539
reference_34m   greedy     par ligne [0.0625, 0.1, 0.4] moyenne 0.1875 arrondi 0.188
reference_34m   top40_0.5  par ligne [0.1333, 0.0667, 0.0] moyenne 0.0667 arrondi 0.067
controle_aleatoire greedy     par ligne [0.0, 0.0, 0.0] moyenne 0.0000 arrondi 0.0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in reports/banc-generation-34m-64o.json; do ls -l $f; done; python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/palier1-banc.json\"))\nprint(\"rejeu:\",json.dumps(d[\"controle_moteur\"],ensure_ascii=False)[:600])\nprint( … [610 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane 19530 18 nov 08:52 reports/banc-generation-34m-64o.json
rejeu: {"rejeu_torch_34m_64o": {"prompt": "La France est un pays", "n": 64, "attendu_torch_18_11": "La France est un pays don d d da d 20 n dese de 1 20 20 aba dele  1  la  1 20 20 201 ", "obtenu_numpy_moins_prompt": " don d d da d 20 n dese de 1 20 20 aba dele  1  la  1 20 20 201 ", "identiques": true, "note": "64/64 octets identiques ; le moteur numpy reproduit le texte torch enregistré"}, "reproductibilite_reference": true, "torch_disponible": false}
verdict: {"critere_atteint_sens_strict": false, "critere_atteint_sens_faible": {"palier1_greedy": "3/3 mots français et syntaxe locale", "palier1_top40": "3/3 mots français et syntaxe locale", "reference_34m": "0/3"}, "repetition": {"palier1_73m_greedy": 2, "palier1_73m_top40": 1, "reference_34m_greedy": 2, "reference_34m_top40": 1, "lecture": "≤ 3 partout : la métrique trigramme ne sépare pas le français du bruit à 50 octets"}, "boucles": {"palier1_73m_greedy_segments_12o": 2, "palier1_73m_top40_segments_12o": 1, "reference_34m_segments_12o": 0}, "jugements": [{"modele": "palier1_73m", "regime": "greedy", "prompt": "La France est", "jugement": "
… [647 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-banc-rag-contenu.md", "offset": 180}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-banc-rag-contenu.md</path>
<type>file</type>
<content>
180: - **L'ordre compte.** Q8 refuse alors que la preuve est dans le **3ᵉ** extrait, derrière deux
181:   *datasheets*. Un **rerank** par entité/titre, un dédoublonnage des voisins, ou un prompt qui
182:   demande explicitement de lire les trois extraits avant de refuser sont des pistes ; le **7 B**
183:   (23/24, 591 ms dans le rapport auteur) lira peut-être mieux, à 3× le temps.
184: - **La requête de contenu doit couper les élisions et retirer les mots de question.** La fusion
185:   passe de **92 %** (tokenizer auteur) à **100 %** (élisions coupées, « selon »/« combien » retirés)
186:   sur ces 25 questions. C'est une correction de **tokenisation**, pas de modèle : à intégrer dans
187:   `chat_local --bibliotheque` pour les questions de contenu.
188: - **La citation mérite une vérification plus stricte.** Deux réponses justes (Q3, Q18) citent un
189:   extrait qui ne contient **pas** le fait ; le contrôle actuel (noms/nombres) ne le voit pas. Pour la
190:   Phase D, vérifier que **le passage cité contient le gold** (ou la phrase-preuve), pas seulement
191
… [1975 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nq=d[\"questions\"]\nms_q=[x[\"ms\"] for x in q]\nms_r=[r[\"ms\"] for x in q for r in x[\"reps\"] if r.get(\"ms\") is not None]\nprint(\"ms question … [437 caractères tronqués]`

  ```
ms questions: n 25 moy 442.9
ms reps: n 75 moy 442.9 min 161 max 1259
agregat ms_moyen: 601.8
somme ms toutes reps: 33.2 s
somme ms questions: 11.1 s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"ms_moyen\\|duree\\|46.8\\|attente\" tools/banc_rag_contenu.py | head -20; echo \"---\"; grep -n \"ms\" tools/banc_rag_contenu.py | grep -i \"moy\\|sum\\|total\\|time\" | head -20", "description": "Chercher le calcul du temp … [13 caractères tronqués]`

  ```
343:        "ms_moyen": round(sum(r["ms"] for r in rep1) / m, 1),
393:    srv, attente, erreur_llm, distant = None, 0.0, None, False
401:                attente = srv.attendre()
402:                print(f"[banc-contenu] serveur prêt en {attente:.1f} s", flush=True)
410:    sortie["dispositif"]["attente_serveur_s"] = round(attente, 1)
---
343:        "ms_moyen": round(sum(r["ms"] for r in rep1) / m, 1),
483:                ms = round((time.perf_counter() - t0) * 1000)
512:        q["ms"] = round(sum(r["ms"] for r in q["reps"]) / len(q["reps"]), 1) if q["reps"] else 0.0
547:                         "ms": round((time.perf_counter() - t0) * 1000),
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in work/flux-a6.2/depouille.py work/palier1-banc/banc.py work/palier1-banc/merge.py work/palier1-banc/rejeu.py work/livres_paralleles/extraire_livres_paralleles.py work/livres_paralleles/analyser_onze.py work/livres_paralleles/ … [510 caractères tronqués]`

  ```
OK work/flux-a6.2/depouille.py
OK work/palier1-banc/banc.py
OK work/palier1-banc/merge.py
OK work/palier1-banc/rejeu.py
OK work/livres_paralleles/extraire_livres_paralleles.py
OK work/livres_paralleles/analyser_onze.py
OK work/livres_paralleles/controler_bases.py
OK work/ocr-seuil/classer.py
OK work/ocr-seuil/reocr.py
OK work/ocr-seuil/dedup.py
OK work/ocr-seuil/analyser.py
OK tools/banc_rag_contenu.py
OK tools/drvm_infere.py
--- argparse ---
work/palier1-banc/banc.py
work/livres_paralleles/analyser_onze.py
work/livres_paralleles/controler_bases.py
work/livres_paralleles/extraire_livres_paralleles.py
work/ocr-seuil/reocr.py
tools/banc_rag_contenu.py
tools/drvm_infere.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 320,350p tools/banc_rag_contenu.py", "description": "Lire le calcul du temps moyen du banc RAG"}`

  ```
"passage@1": round(sum(q["passage_gold"] for q in questions) / n, 4),
                "passage_preuve@1": round(sum(q.get("passage_preuve", False) for q in questions) / n, 4),
                "preuve_top@3": round(sum(q.get("preuve_top", False) for q in questions) / n, 4)}
    repondus = [r for r in rep1 if r["classe"] != "refus"]
    return {
        "questions": n, "llm": True, "reponses": m,
        "retrieval@3_bm25": round(sum(q["retrieval_ok"]["bm25"] for q in questions) / n, 4),
        "retrieval@3_titre": round(sum(q["retrieval_ok"]["titre"] for q in questions) / n, 4),
        "retrieval@3_fusion": round(sum(q["retrieval_ok"]["fusion"] for q in questions) / n, 4),
        "retrieval@3_fusion_auteur": round(sum(q["retrieval_ok"]["fusion_auteur"] for q in questions) / n, 4),
        "passage@1": round(sum(q["passage_gold"] for q in questions) / n, 4),
        "passage_preuve@1": round(sum(q.get("passage_preuve", False) for q in questions) / n, 4),
        "preuve_top@3": round(sum(q.get("preuve_top", False) for q in questions) / n, 4),
        "reponse@1": round(sum(r["classe"] == "juste" for r in rep1) / n, 4),
        "reponse@3rep": round(sum(any(x["classe"] == "juste" f
… [835 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for cmd in \"python3 work/palier1-banc/banc.py --help\" \"python3 work/palier1-banc/merge.py --help\" \"python3 work/livres_paralleles/extraire_livres_paralleles.py --help\" \"python3 work/livres_paralleles/analyser_onze.py --help\"  … [396 caractères tronqués]`

  ```
=== python3 work/palier1-banc/banc.py --help
exit=0
usage: banc.py [-h] [--sortie SORTIE] [--modeles MODELES] [--controles]

options:
  -h, --help         show this help message and exit
  --sortie SORTIE
  --modeles MODELES
=== python3 work/palier1-banc/merge.py --help
exit=0
écrit reports/palier1-banc.json
référence reproductible : True
rejeu torch : True
=== python3 work/livres_paralleles/extraire_livres_paralleles.py --help
exit=0
usage: extraire_livres_paralleles.py [-h] [--ecrire]

options:
  -h, --help  show this help message and exit
  --ecrire    écrire les fichiers et le JSON
=== python3 work/livres_paralleles/analyser_onze.py --help
exit=0
usage: analyser_onze.py [-h] [--ecrire]

options:
  -h, --help  show this help message and exit
  --ecrire
=== python3 work/livres_paralleles/controler_bases.py --help
exit=0
usage: controler_bases.py [-h] [--ecrire]

options:
  -h, --help  show this help message and exit
  --ecrire
=== python3 work/ocr-seuil/reocr.py --help
exit=0
usage: reocr.py [-h] [--shard SHARD] [--budget BUDGET] [--pages-max PAGES_MAX]

options:
  -h, --help            show this help message and exit
  --shard SHARD
  --budget BUDGET       secondes de mur avant 
… [1056 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --porcelain reports/palier1-banc.json reports/porte-n2.json reports/flux-a6.2.json reports/livres-paralleles.json reports/ocr-seuil.json reports/banc-rag-contenu.json; echo \"---\"; git diff --stat reports/palier1-banc.jso … [118 caractères tronqués]`

  ```
---
  ```

### 🤖 Assistant

⏵ Vérification des identités de livres, des 11 Wikisource et des fichiers OCR

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== 3 faux (début de fichier) ===\"; for f in dracula/dracula_fr.txt metamorphosis/metamorphosis_de.txt pride_prejudice/pride_prejudice_de.txt around_world_80_days/around_world_80_days_es.txt frankenstein/frankenstein_de.txt;  … [178 caractères tronqués]`

  ```
=== 3 faux (début de fichier) ===
-- dracula/dracula_fr.txt

-- metamorphosis/metamorphosis_de.txt

-- pride_prejudice/pride_prejudice_de.txt

-- around_world_80_days/around_world_80_days_es.txt

-- frankenstein/frankenstein_de.txt
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, os\n# Wikisource sommes\nd=json.load(open(\"reports/livres-paralleles.json\"))\nws=d[\"onze_wikisource\"]\nprint(\"wikisource:\",ws[\"n\"],\"total_octets\",ws[\"total_octets\"],\"total_mots\",ws[\"tota … [1030 caractères tronqués]`

  ```
wikisource: 11 total_octets 8756698 total_mots 1379587 coherent True
livre0 cles: ['livre', 'fichier', 'pages', 'octets', 'mots', 'sha256', 'utf8_valide', 'langue_detectee', 'mojibake', 'bom', 'artefacts']
{'fichier': 'data/wikisource/livre-balzac-le-p-re-goriot-1910-djvu.txt', 'octets': 559199, 'mots': 89848, 'sha256': '392182703d221e9b0884444961862ed00ac1cdc6af7ff9cfd95ababc0b757c00'}
{'fichier': 'data/wikisource/livre-dumas-les-trois-mousquetaires-1849-pdf.txt', 'octets': 1381699, 'mots': 218287, 'sha256': '2765852892667f3b6402ed56573b762b25aca329e50f20a0cd37f59c817d0da5'}
OCR sources absentes: 0 / 947
succes courts: 28 car min/max: 51 148 somme: 2496 <=100: 18
dedup cles: <class 'list'>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && P=/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified; for f in dracula/dracula_fr.txt metamorphosis/metamorphosis_de.txt pride_prejudice/pride_prejudice_de.txt around_world_80_days/around_world_80_day … [167 caractères tronqués]`

  ```
-- dracula/dracula_fr.txt
﻿The Project Gutenberg eBook of Vocations Explained: Matrimony, Virginity, the Religious State and the Priesthood      This ebook is for the use of anyone anywhere in the United States and most o
-- metamorphosis/metamorphosis_de.txt
﻿The Project Gutenberg eBook of Library Work with Children      This ebook is for the use of anyone anywhere in the United States and most other parts of the world at no cost and with almost no r
-- pride_prejudice/pride_prejudice_de.txt
*** START OF THE PROJECT GUTENBERG EBOOK 42671 ***  Note: Project Gutenberg also has an HTML version of this       file which includes the original illustrations.       See 42671-h.htm or 42671-h.
-- around_world_80_days/around_world_80_days_es.txt

-- frankenstein/frankenstein_de.txt

[stderr]
head: cannot open '/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/around_world_80_days/around_world_80_days_es.txt' for reading: No such file or directory
head: cannot open '/home/stephane/Data13TB/stephane/GitHub/Panini/data/gutenberg_multilingual_verified/frankenstein/frankenstein_de.txt' for reading: No such file or directory
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, hashlib, re, os\nMOT=re.compile(r\"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+(?:['’\\-][0-9A-Za-zÀ-ÖØ-öø-ÿ]+)*\")\nd=json.load(open(\"reports/livres-paralleles.json\"))\nto=tm=0; bad=[]\nfor l in d[\"onze_wikisource\"][\"l … [571 caractères tronqués]`

  ```
wikisource recomputé: 8756698 octets 1379587 mots écarts: []
dedup type: <class 'list'> len: 645 premier: {"id": "528bf0782af67efc", "source": "Bibliotheque", "relpath": "Divers/Biblio/My Kindle Content/CI.pdf", "path": "/home/stephane/Data13TB/stephane/Documents/Bibliotheque/Divers/Biblio/My Kindle Content/CI.pdf", "pages": 1, "taille_pts": 950.0, "classe": "pages_sans_texte", "timeout": false, "second
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json, os, collections\ncl=[json.loads(x) for x in open(\"work/ocr-seuil/classification.jsonl\") if x.strip()]\nsans=[r for r in cl if r[\"classe\"]==\"pages_sans_texte\"]\nf=[r for r in sans if os.path.basen … [357 caractères tronqués]`

  ```
f*.pdf basename: 611
par source: Counter({'pdf': 605, 'Biblio': 6})
  non-pdf: Biblio f97221608 EEtitleEEtitleend - Inconnu(e).pdf
  non-pdf: Biblio f97440688 - Inconnu(e).pdf
  non-pdf: Biblio f97503672 - Inconnu(e).pdf
  non-pdf: Biblio f97509176 - Inconnu(e).pdf
  non-pdf: Biblio f172267808 - Inconnu(e).pdf
  non-pdf: Biblio f28090400 - Inconnu(e).pdf
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nrep=json.load(open(\"reports/palier1-banc.json\"))\nmes=json.load(open(\"work/palier1-banc/mesures.json\"))\n# comparer sections modeles\na=rep[\"modeles\"]; b=mes[\"modeles\"]\nfor nom in a:\n    for  … [1064 caractères tronqués]`

  ```
palier1_73m greedy textes identiques rapport/mesures: True
palier1_73m top40_0.5 textes identiques rapport/mesures: True
reference_34m greedy textes identiques rapport/mesures: True
reference_34m top40_0.5 textes identiques rapport/mesures: True
controle_aleatoire greedy textes identiques rapport/mesures: True
controle_unigramme unigramme_octets textes identiques rapport/mesures: True
reference greedy run1==run2: True
reference top40_0.5 run1==run2: True
cles banc 34m: ['modele', 'aleatoire', 'n', 'vocabulaire', 'reglages', 'prompts']
attendu présent dans le JSON 18/11: True
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,collections\ndd=json.load(open(\"work/ocr-seuil/dedup.json\"))\nprint(\"entrées:\",len(dd),\"clés:\",list(dd[0].keys()))\nmd5=[x.get(\"md5\") for x in dd]\nprint(\"md5 distincts:\",len(set(m for m in md … [532 caractères tronqués]`

  ```
entrées: 645 clés: ['id', 'source', 'relpath', 'path', 'pages', 'taille_pts', 'classe', 'timeout', 'secondes', 'ms_ocr', 'taille_octets', 'md5']
md5 distincts: 617 doublons: 28
incohérences retrieval_ok/rangs: []
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,hashlib,os\nd=json.load(open(\"work/verification-croisee/porte-n2.json\"))\nprint(\"durée:\",d[\"duree_s\"],\"mesures:\",d[\"mesures\"],\"verdict:\",d[\"verdict\"][\"code\"],d[\"verdict\"][\"non_regress … [341 caractères tronqués]`

  ```
durée: 26.7 mesures: {'val': 2.7856, 'val_bis': 2.7856, 'test': 2.8566, 'permute': 1636.1104} verdict: 0 True
sha checkpoint: 37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc
sha sidecar drvm annoncé: b2034de3cd0d84f4ea2481fe5f7b449eabf5534e4a8463fa0b000fbb73fb8bcf
drvm existe: True 137224476
  ```

### 🤖 Assistant

⏵ Derniers contrôles : hash DRVM, routage 30B, dépouillement du flux

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum work/n2ac/propre512-8k.drvm; echo \"--- routage ---\"; wc -l work/flux-a6.2/routage30.txt; head -3 work/flux-a6.2/routage30.txt; echo \"--- 30B ---\"; ls -l /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf 2>&1; ech … [292 caractères tronqués]`

  ```
b2034de3cd0d84f4ea2481fe5f7b449eabf5534e4a8463fa0b000fbb73fb8bcf  work/n2ac/propre512-8k.drvm
--- routage ---
8 work/flux-a6.2/routage30.txt
0 0 101 18 24 38 79 86 4 29
0 1 86 24 41 67 83 3 14 18
0 2 120 32 50 83 21 72 81 14
--- 30B ---
-rw-r--r--. 1 stephane stephane 18556686752 23 nov 08:53 /home/stephane/FastNVMe/models/qwen3-30b-a3b-Q4_K_M.gguf
--- RAG docs ---
doc_ids distincts: 25 relpaths: 25
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile work/flux-a6.2/depouille.py work/palier1-banc/merge.py work/palier1-banc/rejeu.py work/ocr-seuil/classer.py work/ocr-seuil/dedup.py work/ocr-seuil/analyser.py work/ocr-seuil/verifier_delais.py work/ocr-seuil/con … [286 caractères tronqués]`

  ```
py_compile OK
bash -n OK
/usr/bin/sqlite3
sqlite3-ok
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && tail -25 work/flux-a6.2/depouille.py; echo \"---\"; grep -n \"mesures.json\\|open(.*w\" work/flux-a6.2/depouille.py | head", "description": "Vérifier où depouille.py écrit"}`

  ```
100.0 * corpus["etat_f32_attendu"] / corpus["modele_octets"], 2)
    # débits : le chargement froid, le flux écrit
    froid = med.get("froid_sans", {})
    chaud = med.get("chaud_sans", {})
    if froid and chaud:
        corpus["chargement_par_difference_s"] = round(
            froid["mur_median_s"] - chaud["mur_median_s"], 2)
        corpus["debit_chargement_Mio_s"] = round(
            (froid["lus_blocs512"][0] * 512 / 2**20) /
            max(1e-9, froid["mur_median_s"] - chaud["mur_median_s"]), 1)
    sortie = {"schema": "drave.a6.2-flux", "version": 1,
              "traces": traces, "runs": runs, "medianes": med,
              "corpus": corpus}
    (RACINE / "mesures.json").write_text(json.dumps(sortie, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"medianes": med, "corpus": {k: v for k, v in corpus.items()
                                                  if k != "par_couche_logique"}},
                     ensure_ascii=False, indent=1))
    print("\npar couche logique (C.drvf) :")
    for l, d in sorted(par_logique.items()):
        print(f"  couche {l:2d} : {d['listes']:4d} listes · {d['actifs']:7d} actifs · "
              f"{d['octets']:8d} o")


if __na
… [136 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,collections\nrows=[l.split() for l in open(\"work/flux-a6.2/routage30.txt\") if l.strip()]\nprint(\"lignes:\",len(rows),\"colonnes:\",{len(r) for r in rows})\nexps=list(range(2,len(rows[0])))\nsel=[int( … [175 caractères tronqués]`

  ```
lignes: 8 colonnes: {10}
sélections: 64 distincts: 43 expert 14: 7
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cp work/flux-a6.2/mesures.json work/verification-croisee/mesures-avant.json && time python3 work/flux-a6.2/depouille.py > work/verification-croisee/depouille.log 2>&1; echo \"exit=$?\"; tail -4 work/verification-croisee/depouille.log … [321 caractères tronqués]`

  ```
exit=0
  couche 20 :  256 listes ·  229313 actifs ·   691523 o
  couche 21 :  256 listes ·  229289 actifs ·   691451 o
  couche 22 :  256 listes ·  229338 actifs ·   691598 o
  couche 23 :  256 listes ·  229329 actifs ·   691571 o
mesures.json IDENTIQUE après dépouillement
work/flux-a6.2/S2_froid_trace.log:1
work/flux-a6.2/S3_froid_sans.log:1
work/flux-a6.2/S3_froid_trace.log:1
[stderr]

real	0m7,300s
user	0m7,235s
sys	0m0,055s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/livres-paralleles.json\"))\nfor nom,o in d[\"oeuvres\"].items():\n    w={l:o[\"fichiers\"][l][\"mots\"] for l in o[\"fichiers\"]}\n    r=o[\"ratios\"]\n    print(nom,w,\"rati … [78 caractères tronqués]`

  ```
monte-cristo {'en': 463433, 'fr': 121603} ratios json {'mots_fr_sur_en': 0.2624, 'octets_fr_sur_en': 0.2764, 'jaccard_8grammes': 0.0}
romeo-et-juliette {'en': 26011, 'fr': 39582} ratios json {'mots_fr_sur_en': 1.5217, 'octets_fr_sur_en': 1.7035, 'jaccard_8grammes': 0.0}
crime-et-chatiment {'en': 207273, 'es': 177863} ratios json {'mots_es_sur_en': 0.8581, 'octets_es_sur_en': 0.9178, 'jaccard_8grammes': 0.0}
alice-au-pays-des-merveilles {'en': 26646, 'fr': 29558} ratios json {'mots_fr_sur_en': 1.1093, 'octets_fr_sur_en': 1.2184, 'jaccard_8grammes': 0.0}
tour-du-monde-80-jours {'en': 63492, 'fr': 70764} ratios json {'mots_fr_sur_en': 1.1145, 'octets_fr_sur_en': 1.2037, 'jaccard_8grammes': 0.0}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n 285,325p tools/banc_rag_contenu.py", "description": "Lire la définition de rep1 et m dans l'agrégat RAG"}`

  ```
def resoudre(idx, sous_chaine):
    docs = [d for d in idx.docs if sous_chaine.lower() in (d.get("relpath") or "").lower()]
    if not docs:
        raise SystemExit(f"document introuvable : {sous_chaine}")
    if len(docs) > 1:
        print(f"[banc-contenu] ⚠ {len(docs)} documents pour « {sous_chaine} », le premier retenu",
              flush=True)
    return docs[0]


def classer(reponse, golds):
    if any(norm(g) in norm(reponse) for g in golds):
        return "juste"
    if est_refus(reponse):
        return "refus"
    return "faux"


def ecrire(chemin, sortie):
    pathlib.Path(chemin).write_text(json.dumps(sortie, ensure_ascii=False, indent=1),
                                    encoding="utf-8")


def agregat(questions, negatifs):
    n = len(questions)
    rep1 = [q["reps"][0] for q in questions if q["reps"]]
    m = len(rep1)
    if not m:
        return {"questions": n, "llm": False,
                "retrieval@3_bm25": round(sum(q["retrieval_ok"]["bm25"] for q in questions) / n, 4),
                "retrieval@3_titre": round(sum(q["retrieval_ok"]["titre"] for q in questions) / n, 4),
                "retrieval@3_fusion": round(sum(q["retrieval_ok"]["fusion"] for q i
… [554 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -E \"perplexité|Elapsed|File system inputs\" work/verification-croisee/flux.log work/verification-croisee/flux.temps | head; python3 - <<'EOF'\nimport json\nr=json.load(open(\"reports/flux-a6.2.json\"))[\"mesure\"]\nw=json.load( … [240 caractères tronqués]`

  ```
work/verification-croisee/flux.log:     127 tokens notés — perplexité cumulée 22.732  (26.3 tok/s)
work/verification-croisee/flux.log:=== perplexité 22.7321 sur 127 tokens (0 événements, 4.8 s) ===
work/verification-croisee/flux.temps:	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:09.61
work/verification-croisee/flux.temps:	File system inputs: 644296
clés mesures.json: ['schema', 'version', 'traces', 'runs', 'medianes', 'corpus']
passes JSON: {"A_froid_128": {"ppl": 22.7321, "tokens": 127, "chargement_s": 3.167731109, "calcul_moteur_s": 5.2, "mur_s": 9.14, "lus_blocs512": 1029496, "lus_Mio": 502.7, "rss_Mio": 652.2}, "B_chaud_128": {"ppl": 22.7321, "tokens": 127, "chargement_s": 1.271975716, "calcul_moteur_s": 4.3, "mur_s": 6.23, "lus_blocs512": 0, "lus_Mio": 0.0, "rss_Mio": 654.1}, "C_froid_128_trace": {"ppl": 22.7321, "tokens": 127, "chargement_s": 2.982608549, "calcul_moteur_s": 5.3, "trace_listes": 6144, "trace_actifs": 5502020, "trace_Mo": 17.0, "mur_s": 8.89, "lus_blocs512": 1029496, "lus_Mio": 502.7, "rss_Mio": 652.7}, "D_chaud_128_trace": {"ppl": 22.7321, "tokens": 127, "chargement_s": 1.187057574, "calcul_moteur_s": 4.8, "trace_listes": 6144, "trace_actifs": 5502020, "tra
… [148 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nq=d[\"questions\"]\nfirst=[x[\"reps\"][0][\"ms\"] for x in q]\nallr=[r[\"ms\"] for x in q for r in x[\"reps\"]]\nprint(\"moy 1re rep:\",round(sum(f … [247 caractères tronqués]`

  ```
moy 1re rep: 601.8 moy toutes reps: 442.9
min/max 1re: 351 1259
Q1 reps ms: [351, 174, 161]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/flux-a6.2.json\"))\npc=d[\"mesure\"][\"par_couche\"]\npairs={i:pc[str(i)][\"octets\"]+pc[str(1000+i)][\"octets\"] for i in range(24)}\nprint(\"min paire:\",min(pairs.values() … [464 caractères tronqués]`

  ```
min paire: 689117 max: 691613 moy: 691336.5
écart %: 0.362
par bloc/jeton: 5401.1
poids couche / flux: 4097.0
chargement/flux: 31.78
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,collections\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nmix=[]\nfor q in d[\"questions\"]:\n    cs={r[\"classe\"] for r in q[\"reps\"]}\n    if len(cs)>1: mix.append((q[\"n\"],cs))\nprint(\"q … [373 caractères tronqués]`

  ```
questions à classes mixtes: []
non refusés: 22 fidèles: 21 ratio 0.9545
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -l work/porte-n2/ 2>/dev/null; for f in work/porte-n2/palier1-mesure.json work/porte-n2/essai-nominal.json; do [ -f \"$f\" ] && python3 -c \"import json;d=json.load(open('$f'));print('$f',d.get('mesures'),d.get('verdict',{}).get(' … [311 caractères tronqués]`

  ```
total 12
-rw-r--r--. 1 stephane stephane 3411  1 déc 15:11 essai-chantier.json
-rw-r--r--. 1 stephane stephane 3292  1 déc 15:09 essai-nominal.json
-rw-r--r--. 1 stephane stephane 3733  1 déc 15:16 palier1-mesure.json
drwxr-xr-x. 1 stephane stephane   48  1 déc 15:14 passe
work/porte-n2/palier1-mesure.json {'val': 34.4472, 'val_bis': 34.4472, 'test': 33.0432, 'permute': 194.9952} 0
work/porte-n2/essai-nominal.json {'val': 2.7856, 'val_bis': 2.7856, 'test': 2.8566, 'permute': 1636.1104} 0
--- OCR hasard ---
[(None, 'f305274296.pdf'), (None, 'f159669304.pdf'), (None, 'f645725000.pdf'), (None, 'f192803752.pdf'), (None, 'f222881232.pdf'), (None, 'f804502136.pdf'), (None, 'f629201576_Aide_m_moire_pour_les_d_tentrices_et_d_tenteurs.pdf'), (None, 'f629297464.pdf'), (None, 'f10274688_Printer_Test_Page.pdf'), (None, 'f193272728.pdf')]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open(\"reports/banc-rag-contenu.json\"))\nbad=[(q[\"n\"],q[\"reps\"][0][\"classe\"],q[\"reps\"][0][\"cite_gold\"]) for q in d[\"questions\"] if q[\"reps\"][0][\"classe\"]==\"juste\" and not … [345 caractères tronqués]`

  ```
justes non citées: [(3, 'juste', False), (18, 'juste', False), (25, 'juste', False)]
refus: [8, 9, 23]
faux: [7]
  ```

### 🤖 Assistant

⏵ Rédaction du JSON de vérification (77 contrôles)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\n\ndef c(id_, chiffre, annonce, methode, resultat, ecart, sur_pieces=False):\n    return {\"id\": id_, \"chiffre\": chiffre, \"annonce\": annonce, \"methode\": methode,\n            \"resultat\": resulta … [21415 caractères tronqués]`

  ```
{
 "chiffres_controles": 77,
 "chiffres_verifies": 72,
 "concordants": 69,
 "nuances_de_libelle": 2,
 "discordants": 1,
 "non_verifies": 4,
 "non_verifiables": 1,
 "controles_sur_pieces": 4,
 "chiffres_cles_concordants": 6,
 "chiffres_cles_discordants": 0
}
total checks 77 par fiche [('flux-a6.2', 14), ('palier1-banc', 14), ('porte-n2', 11), ('livres-paralleles', 11), ('ocr-seuil', 14), ('banc-rag-contenu', 13)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"13.4683\\|13,4683\" work/ porte-n2* reports/porte-n2.json 2>/dev/null | head; ls work/porte-n2/passe/ 2>/dev/null; find work -maxdepth 2 -name \"*palier1*\" -newermt \"2026-12-01\" 2>/dev/null | head", "description": "Cher … [36 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1813]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **job_kill** `{"job_id": "bash-1813", "reason": "Recherche trop large, cibler les fichiers de la porte"}`

  ```
requested cancellation of job bash-1813
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && timeout 20 grep -rn \"13.4683\\|13,4683\" work/porte-n2 reports/porte-n2.json 2>/dev/null | head; echo \"---\"; ls -la work/porte-n2/passe/ 2>/dev/null; find work/porte-n2 -maxdepth 2 -type f -printf '%p %s\\n' 2>/dev/null", "descrip … [56 caractères tronqués]`

  ```
---
total 8
drwxr-xr-x. 1 stephane stephane   48  1 déc 15:14 .
drwxr-xr-x. 1 stephane stephane  122  1 déc 15:16 ..
-rw-r--r--. 1 stephane stephane 1055  1 déc 15:14 porte-n2.log
-rw-r--r--. 1 stephane stephane   41  1 déc 15:14 registre.txt
work/porte-n2/essai-nominal.json 3292
work/porte-n2/essai-chantier.json 3411
work/porte-n2/palier1-mesure.json 3733
work/porte-n2/passe/porte-n2.log 1055
work/porte-n2/passe/registre.txt 41
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\np=\"reports/verification-croisee.json\"\nd=json.load(open(p))\nf=[x for x in d[\"fiches\"] if x[\"id\"]==\"porte-n2\"][0]\nfor ch in f[\"checks\"]:\n    if ch[\"id\"]==\"3.11\":\n        ch[\"chiffre\"] … [1831 caractères tronqués]`

  ```
{
 "chiffres_controles": 78,
 "chiffres_verifies": 72,
 "chiffres_verifies_independamment": 68,
 "chiffres_verifies_sur_pieces": 4,
 "concordants": 69,
 "nuances_de_libelle": 2,
 "discordants": 1,
 "non_verifies": 5,
 "non_verifiables": 1,
 "chiffres_cles_concordants": 6,
 "chiffres_cles_discordants": 0
}
par fiche: [('flux-a6.2', 14), ('palier1-banc', 14), ('porte-n2', 12), ('livres-paralleles', 11), ('ocr-seuil', 14), ('banc-rag-contenu', 13)]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de vérification croisée

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/gen_verif_md.py <<'PY'\nimport json\n\nd = json.load(open(\"reports/verification-croisee.json\"))\nS = d[\"synthese\"]\nLAB = {\n \"concordant\": \"concordant\",\n \"concordant_nuance\": \"concordant (nuance)\",\n \"discor … [10860 caractères tronqués]`

  ```
écrit 22001 caractères
256 reports/verification-croisee-2026-12-01.md
# Vérification croisée des six résultats du 2026-12-01

> **En une ligne** : les **six chiffres-clés** sont **concordants**. Sur **78 chiffres contrôlés**,
> **72 sont vérifiés** — **68 indépendamment**, **4 sur pièces** — dont **69 concordants**,
> **2 nuances de libellé** et **1 discordance interne** (facteur 48 dans la table dérivée du 30B,
> sans effet sur le chiffre mesuré). **5 ne sont pas vérifiés** et **1 n'est pas vérifiable**.
> Aucune des six mesures phares n'est fausse : les écarts trouvés portent sur des **libellés** ou
> des **colonnes**, pas sur des comptes.

**Date** : 2026-12-01 · **Périmètre** : les six fiches et leurs JSON · **Hors périmètre** :
`docs/pilotage/`, `AGENTS.md`, `journal/`, tout commit. **Détail complet** :
[`verification-croisee.json`](verification-croisee.json).

## 1. Méthode

| type de contrôle | ce qui a été fait | fiches |
|---|---|---|
| **ré-exécution** | porte N2 complète (26,7 s) ; passe C du flux avec trace ; dépouillement `depouille.py` ; sha256 des checkpoint, corpus, DRVM et livres | 1, 3, 4 |
| **recomptage depuis les artefacts bruts** | 1 029 496 blocs de 512 o ; 1
… [935 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "offset": 30, "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md</path>
<type>file</type>
<content>
30: **Chiffre-clé : 16 592 092 o** pour 128 jetons. Il est reproduit **à l'octet** par une nouvelle
31: passe avec `--trace-flux` (fichier `work/verification-croisee/verif.drvf`, 16 592 092 o), par la
32: taille de la trace `C.drvf`, et par la somme des 48 joints plus l'en-tête de 16 o. Les 502,7 Mio
33: sont 1 029 496 blocs × 512 o = 527 102 952 o, mesurés dans les 15 journaux `.temps` froids.
34: 
35: 
36: | # | chiffre annoncé | méthode de vérification | résultat | écart |
37: |---|---|---|---|---|
38: | 1.1 | 16 592 092 o pour 128 jetons | ré-exécution de la passe C avec trace (work/verification-croisee/verif.drvf) ; taille de C.drvf ; somme des 48 joints + en-tête de 16 o | concordant | 16 592 092 o exactement, trois mesures indépendantes |
39: | 1.2 | 502,7 Mio | 1 029 496 blocs de 512 o dans les 15 fichiers .temps froids | concordant | 527 102 952 o = 502,68 Mio |
40: | 1.3 | 22,7321 | 18 journaux de passe (A–E, G, 12 répétitions) + passe rejouée | concordant | 22,7321 partout (127 jetons notés) |
41: | 1.4 | 3,12 % | 16 592 092 / 531 068 480 | 
… [11023 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"temps à 1029496 blocs:\"; grep -l \"File system inputs: 1029496\" work/flux-a6.2/*.temps | wc -l; grep -l \"File system inputs: 1029496\" work/flux-a6.2/*.temps | xargs -n1 basename; echo \"--- total .temps ---\"; ls work/flux … [76 caractères tronqués]`

  ```
temps à 1029496 blocs:
11
A_froid_128.temps
C_froid_128_trace.temps
E_froid_128_c0.temps
F_froid_32.temps
G_froid_128_c99.temps
S1_froid_sans.temps
S1_froid_trace.temps
S2_froid_sans.temps
S2_froid_trace.temps
S3_froid_sans.temps
S3_froid_trace.temps
--- total .temps ---
20
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "offset": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md</path>
<type>file</type>
<content>
150: | 5.3 | 520 | comptage des car_total == 0 | concordant | 520 |
151: | 5.4 | 44 / 55 / 7 / 19 | reclassement des car_total | concordant | 1–9 : 44 ; 10–19 : 55 ; 20–29 : 7 ; 30–49 : 19 |
152: | 5.5 | 1 909 car. ; max 48 | somme et maximum des car_total | concordant | 1 909 ; 48 |
153: | 5.6 | 605 | comptage de source == pdf dans classification.jsonl | concordant | 605 |
154: | 5.7 | 617 uniques ; 28 doublons | recomptage de work/ocr-seuil/dedup.json | concordant | 617 ; 28 |
155: | 5.8 | 947/947 fichiers présents | os.path.exists sur les 947 chemins de classification.jsonl | concordant | 947/947 |
156: | 5.9 | 1 266 pages ; 628 documents à 1 page | somme des pages de classification.jsonl | concordant | 1 266 ; 628 |
157: | 5.10 | 645 + 211 + 91 = 947 | comptage des trois classes | concordant | 645 + 211 + 91 = 947 |
158: | 5.11 | 28 documents, 51–148 car., 2 496 car., 18 ≤ 100 | recomptage de reocr-succes.jsonl | concordant | 28 ; 51–148 ; 2 496 ; 18 |
159: | 5.12 | 1 232 lignes | wc -l work/dossier-vivant/ocr-index.jsonl | concordant | 1 232 |
160
… [8050 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "old_string": "sont 1 029 496 blocs × 512 o = 527 102 952 o, mesurés dans les 15 journaux `.temps` froids.", "new_string": "sont 1 029 496 blocs × 512 o = 527 102 952 o, mesurés dans les 11 jo … [25 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "old_string": "| 1.2 | 502,7 Mio | 1 029 496 blocs de 512 o dans les 15 fichiers .temps froids | concordant | 527 102 952 o = 502,68 Mio |", "new_string": "| 1.2 | 502,7 Mio | 1 029 496 blocs  … [89 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "old_string": "| **recomptage depuis les artefacts bruts** | 1 029 496 blocs de 512 o ; 18 journaux de PPL ; 645 lignes de ré-OCR ; 25 questions RAG ; 44 fichiers de livres | 1, 4, 5, 6 |", "n … [234 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "old_string": "été refaites ou recomptées. Le détail des 78 contrôles est dans le JSON.", "new_string": "été refaites ou recomptées. Le détail des 78 contrôles est dans le JSON. Les **quatre c … [117 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "**Discordance interne et nuance JSON :** La ligne « activations » du tableau dérivé du 30B (§5) donne 12 288 o « par jeton » et 113,2 Mo « par passe de 192 jetons » : le premier … [885 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "**Nuance de présentation :** dans le tableau §3, les lignes du 34 M incluent le « est » du prompt (« esta dome… ») alors que les lignes du palier 1 ne l'incluent pas. Le JSON st … [368 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "**Nuance de libellé :** « 605 f*.pdf » désigne 605 documents de source `pdf` ; 611 fichiers ont un basename f*.pdf (6 viennent de la bibliothèque, ce que la fiche dit par ailleu … [352 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "| 1.14 | 31 461 jetons (activations) ; 16 jetons (experts) | 18 556 686 752 / 48 / 12 288 ; 18 556 686 752 / 1 097 088 000 | concordant | 31 461 ; 16,91 → ~16 |", "old_string":  … [170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "## 3. Les écarts, nommés\n\n**Discordance interne (1).**\n\n1. **A6.2, table dérivée du 30B — facteur 48.** La ligne « activations » donne **12 288 o par\n   jeton** et **113,2  … [2980 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md", "new_string": "- [`verification-croisee.json`](verification-croisee.json) — les 78 contrôles, les statuts, les\n  écarts et les limites.", "old_string": "- [`verification-croisee.json`](verifi … [91 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/verification-croisee-2026-12-01.md has been updated successfully.
  ```

### 👤 Utilisateur

Agent 868aa6c8-7570-437a-a51a-c50d37c2e49c sent a message: 
Temps écoulé : termine MAINTENANT (10 min max). Écris `reports/rapport-verification-croisee-2026-12-01.md` avec ce que tu as déjà (le JSON `reports/verification-croisee.json` est prêt : 78 chiffres, 69 concordants, 2 nuances + 1 discordance de libellé, 5 non vérifiés). Pas de nouvelle mesure. Rends la fiche + la liste des discordances exactes, et arrête-toi.

### 🤖 Assistant

⏵ Finalisation de la fiche demandée et envoi au parent

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cp reports/verification-croisee-2026-12-01.md reports/rapport-verification-croisee-2026-12-01.md && python3 - <<'PY'\nimport json\np=\"reports/verification-croisee.json\"\nd=json.load(open(p))\nd[\"fichiers_ecrits\"]=[\n \"reports/ra … [924 caractères tronqués]`

  ```
{
 "chiffres_controles": 78,
 "chiffres_verifies": 72,
 "chiffres_verifies_independamment": 68,
 "chiffres_verifies_sur_pieces": 4,
 "concordants": 69,
 "nuances_de_libelle": 2,
 "discordants": 1,
 "non_verifies": 5,
 "non_verifiables": 1,
 "chiffres_cles_concordants": 6,
 "chiffres_cles_discordants": 0
}
---
  266 reports/rapport-verification-croisee-2026-12-01.md
  266 reports/verification-croisee-2026-12-01.md
  532 total
- [`verification-croisee.json`](verification-croisee.json) — les 78 contrôles, les statuts, les
  écarts et les limites.
- `work/verification-croisee/` — traces et journaux de la vérification : `verif.drvf` (16 592 092 o),
  `porte-n2.json`, `porte-n2.log`, `flux.log`, `flux.temps`, `depouille.log`,
  `mesures-avant.json`.
- Aucun fichier de `docs/pilotage/`, `AGENTS.md` ou `journal/` n'a été touché ; aucun commit.
--- git ---
 M reports/rapport-flux-a6.2.md
 M reports/rapport-ocr-seuil.md
 M reports/rapport-palier1-banc.md
?? reports/banc-grammaticalite-q18.json
?? reports/banc-grammaticalite-q21.json
?? reports/banc-grammaticalite-q22.json
?? reports/banc-grammaticalite-q23.json
?? reports/banc-grammaticalite-q24.json
?? reports/banc-grammaticalite-q25.json
?
… [38 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git diff --stat reports/rapport-flux-a6.2.md reports/rapport-ocr-seuil.md reports/rapport-palier1-banc.md; echo \"---\"; git diff reports/rapport-flux-a6.2.md | head -30; echo \"---\"; ls -l --time-style=full-iso reports/rapport-flux … [139 caractères tronqués]`

  ```
reports/rapport-flux-a6.2.md    | 2 +-
 reports/rapport-ocr-seuil.md    | 4 ++--
 reports/rapport-palier1-banc.md | 4 ++++
 3 files changed, 7 insertions(+), 3 deletions(-)
---
diff --git a/reports/rapport-flux-a6.2.md b/reports/rapport-flux-a6.2.md
index 5dde0eb50..1aa250948 100644
--- a/reports/rapport-flux-a6.2.md
+++ b/reports/rapport-flux-a6.2.md
@@ -108,7 +108,7 @@ sont pas un run.
 
 | flux | par jeton | par passe de 192 jetons | / fichier (18,56 Go) |
 |---|---:|---:|---:|
-| **activations** (2 joints × 2048 × 3 o) | 12 288 o | **113,2 Mo** | 0,61 % |
+| **activations** (2 joints × 2048 × 3 o) | 12 288 o **(par couche)** | **113,2 Mo** (× 48 couches) | 0,61 % |
 | **experts routés** (8 × 2,857 Mo × 48) | **1,097 Go** | **210,6 Go** | **11,4×** |
 | état de frontière (1 coupe, 2048 f32) | 8 192 o | 1,5 Mio | 0,008 % |
 
---
-rw-r--r--. 1 stephane stephane 13539 2026-12-01 16:13:41.328711670 -0500 reports/rapport-flux-a6.2.md
-rw-------. 1 stephane stephane 15871 2026-12-01 16:13:41.332447820 -0500 reports/rapport-ocr-seuil.md
-rw-------. 1 stephane stephane 16108 2026-12-01 16:13:41.330923998 -0500 reports/rapport-palier1-banc.md
  ```

- **send_message** `{"agent_id": "868aa6c8-7570-437a-a51a-c50d37c2e49c", "message": "VÉRIFICATION CROISÉE TERMINÉE — fiche écrite, aucun commit, docs/pilotage, AGENTS.md et journal/ non touchés.\n\nFICHIERS\n- reports/rapport-verification-croisee-2026-12-01.md (nom demandé)\n- reports/verification-croisee-2026-12-01.md … [3360 caractères tronqués]`

  ```
message delivered to agent 868aa6c8-7570-437a-a51a-c50d37c2e49c
  ```

### 🤖 Assistant

⏵ Bilan final de la vérification croisée

**Fiche écrite** : `reports/rapport-verification-croisee-2026-12-01.md` (nom demandé), doublon volontaire `reports/verification-croisee-2026-12-01.md` (nom du brief initial), et `reports/verification-croisee.json`. Preuves dans `work/verification-croisee/`. Aucun commit ; `docs/pilotage/`, `AGENTS.md` et `journal/` non touchés.

## Chiffres

- **78 chiffres contrôlés** ; **72 vérifiés** (68 indépendamment, 4 sur pièces).
- **69 concordants**, **2 nuances de libellé**, **1 discordance interne**.
- **5 non vérifiés**, **1 non vérifiable**.
- **6/6 chiffres-clés concordants.**

Les mesures refaites : passe C du flux → **16 592 092 o à l'octet** ; porte N2 complète → **2,7856 / 2,7856 / 2,8566 / 1 636,1104** en 26,7 s ; dépouillement → `mesures.json` identique ; 10 volumes → **7 330 954 o / 1 226 225 mots** et **10/10 sha256** ; 11 fichiers du corpus « vérifié » → **11/11 sha256** ; OCR → **645 / 1 909 car. / max 48 / 520 à 0 / 0 ≥ 50** ; RAG → **25/25, 21/25, 24/25, 2/2**. Le taux V14 du palier 1 a été recalculé depuis les textes stockés : **0,7146 / 0,5386 / 0,1875 / 0,0667**.

## Discordances exactes

1. **A6.2, table dérivée du 30B, facteur 48** : « 12 288 o par jeton » est **par couche** ; 12 288 × 192 = 2,36 Mo, pas 113,2 Mo. La passe de 192 jetons vaut bien 113 246 208 o (× 48 couches, 0,61 %). Le total est juste, la colonne « par jeton » devrait dire 589 824 o.
2. **A6.2, JSON `par_couche`** : min/max 343 306 / 345 826 sont par joint ; moyenne et bornes de la fiche (691 337 ; 689 117–691 613) sont par couche. Aucun compte faux, granularités différentes.
3. **OCR** : 605 = documents de source `pdf` ; **611** fichiers ont un basename `f*.pdf` (6 importés de la bibliothèque). 605 est juste pour la source ; la parenthèse « les f*.pdf » est ambiguë.
4. **Palier 1** : le verbatim 34 M inclut le « est » du prompt (« esta dome… ») ; les 50 octets générés commencent à « a dome… ». Présentation seulement.

## Reste non vérifié

Les mesures lourdes n'ont pas été rejouées : génération du palier 1 (368 s), ré-OCR (457 s), run RAG complet. Restent non vérifiés : 13,4683 au mètre absolu (absent des artefacts), chapitres 31/117, « 5 faux distincts / 6 copies », coût du ré-OCR 457,4 s, temps total RAG 46,8 s. Non vérifiable : le **0/3 de cohérence** (jugement manuel). Non couverts aussi : table des tenseurs GGUF du 30B, parité torch du 73 M (`torch` absent), WER OCR, vérité externe des golds.

