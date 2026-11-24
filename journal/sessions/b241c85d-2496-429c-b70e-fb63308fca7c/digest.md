# Session DSH — relecture

- identifiant : `b241c85d-2496-429c-b70e-fb63308fca7c`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-11-24 08:25:44
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es le sous-agent « Inkling 2 Mini → Drave ». Mission : étudier https://thinkingmachines.ai/news/inkling-2-mini/ (Thinking Machines Lab, 20/11/2026) et produire une note de veille qui dit ce que Drave peut en tirer, avec des expériences candidates et leurs contrôles.

Le texte de l'article a été récupéré dans /tmp/inkling.html (445 Ko, rendu JS). Extrais-le avec :
python3 - <<'PY'
import re, html
t=open('/tmp/inkling.html',encoding='utf-8',errors='ignore').read()
t=re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S|re.I)
t=re.sub(r'<[^>]+>',' ',t)
t=html.unescape(re.sub(r'\s+',' ',t))
print(t)
PY
Lis les sections : Capabilities, Limitations, Architecture and training, Looping design, NVFP4 and low-bit quantization, Pruning and healing, Training Inkling 2 Mini, Monitorability of looped transformers, No-CoT capabilities, CoT monitorability, Agentic monitorability, Mechanistic interpretability.

Contexte du dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis d'abord AGENTS.md, docs/theorie/vision.md, docs/pilotage/roadmap.md, et les fiches récentes de reports/ (le 30B local, les listes/Huffman, le V4.1, le natif, le harnais DSH). Drave : les activations = des faits/listes valuées poussées ; la décomposition, la répartition, l'observabilité, le rejeu ; les lignes A (moteur), B (intelligence), N (natif), R (lecteur) ; le petit modèle natif, l'adressage Huffman des poids, la quantification/les listes, le 30B local, le harnais DSH.

Faits clés à vérifier et discuter (ne les gobe pas) : modèle open-weights « laptop », transformer **bouclé** (couches médianes **3×** par jeton), MoE **26,4 B total / 3,4 B actifs**, **5,4 B d'activations de poids par jeton** (comptabilité des boucles), **NVFP4** (poids entraînés/déployés nativement), **pruning and healing**, DeepSWE v1.1 **48,2 %**, Vals Index v2.2 **46,5 %**, SWE-bench Pro v2 Hard, monitorabilité : horizon sans CoT **16 s → 37 s** à 3 boucles, raisonnement sériel qui s'améliore jusqu'à **10 boucles**, CoT plus court mais lisible, pas de tendance à la sabotage agentique, variante à boucles variables, interprétabilité mécaniste, Tinker/Hugging Face.

Livrable : un fichier NEUF `reports/rapport-inkling-2-mini.md` (≤ 250 lignes), avec :
1. **Ce que dit l'article** : les chiffres, le dispositif, les claims, les limites — cite l'URL.
2. **Ce qui résonne avec Drave** : pour chaque idée, la ligne A/B/N/R, le mécanisme (pas le slogan), l'expérience candidate la plus petite (le fichier/la commande), la mesure, le contrôle négatif, le coût.
3. **Ce qui ne s'applique pas / les risques** : claims non vérifiés, différences d'échelle/matériel (RTX 5000 Turing, pas de NVFP4 natif), compute, données, boucle vs natif.
4. **Recommandation** : 2-3 idées à tester en premier, avec la mesure, le contrôle, le fichier/la commande, et la ligne de roadmap.
5. **Sources** : l'URL, les docs lues, les fiches.

Contraintes : ne touche pas à `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`, `AGENTS.md` (règle 10) ; ne commit pas ; n'exécute pas de gros entraînement (une expérience minuscule < 2 min est permise, sinon propose) ; respecte les budgets de documents (`tools/taille_documents.py`). Le serveur local llama est **arrêté** : travaille avec l'API/l'outillage du dépôt, pas avec le serveur local.

Dans ta réponse finale : le diff (le fichier créé), un résumé de 10 lignes, et les 3 expériences proposées avec leur contrôle négatif.
Your parent agent id is "a9775987-49a7-4c03-82b1-375e8f0c5e03". Before you finish, send your result to that agent with send_message({ agent_id: "a9775987-49a7-4c03-82b1-375e8f0c5e03", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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
    **professeurs** restent à l'API ; **réseau local seulement** (clé + firewall).
    Garde-fous : `hauru-gpu-guard` (allowlist), `porte-ressources`. → [`ressources.md`](docs/methode/ressources.md)

12. **Trois usages de DeepSeek, trois coûts** : **DSH (l'agent)** est un client API, au plein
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

> **Chargement facultatif.** Les documents de cette table, `en-cours`, `roadmap`, `reports/` et
> `journal/` ne se lisent **que pour la tâche** : le fichier de tâche suffit. Charger « pour être
> complet » coûte et périme.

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

⏵ Lecture du contexte du dépôt et extraction de l'article

- **bash** `{"command": "ls /tmp/inkling.html && wc -c /tmp/inkling.html && pwd && git -C /home/stephane/Data13TB/stephane/GitHub/Qtrinet branch --show-current", "description": "Vérifier article et branche"}`

  ```
/tmp/inkling.html
445783 /tmp/inkling.html
/home/stephane/GitHub/Qtrinet
s/v7
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls && ls reports/ | tail -40", "description": "Lister racine et reports"}`

  ```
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
traduction-eurlex-7b-fraeng.json
traduction-eurlex-7b.json
traduction-jw-A.json
traduction-jw-B.json
traduction-langues-3b.json
traduction-langues-7b.json
traduction-legal-0.5b-6.json
traduction-legal-1.5b.json
traduction-legal-3b.json
traduction-legal-7b.json
traduction-legal.json
traduction-litteraire-3b.json
traduction-litteraire-7b.json
traduction-onu-3b.json
traduction-onu6-3b.json
traduction-onu6-7b.json
traduction-onu-7b.json
traduction-pidgin-14b.json
traduction-pidgin-7b.json
traduction-presse-3b.json
traduction-presse-7b.json
traduction-udhr-propre-3b-fraeng.json
traduction-udhr-propre-7b-fraeng.json
traduction-udhr-propre-7b.json
universaux-mesures.json
xnli-14b.json
xnli-14b-l18.json
xnli-14b-l24.json
xnli-14b-l30.json
xnli-14b-l36.json
xnli-1.5b.json
xnli-1.5b-l14.json
xnli-1.5b-l22.json
xnli-32b.json

… [117 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Extraction du texte de l'article et lecture des documents de contexte

- **bash** `{"command": "cd /tmp && python3 - <<'PY' > /tmp/inkling.txt\nimport re, html\nt=open('/tmp/inkling.html',encoding='utf-8',errors='ignore').read()\nt=re.sub(r'<(script|style)[^>]*>.*?</\\1>',' ',t,flags=re.S|re.I)\nt=re.sub(r'<[^>]+>',' ',t)\nt=html.unescape(re.sub(r'\\s+',' ',t))\nprint(t)\nPY\nwc - … [69 caractères tronqués]`

  ```
34793 /tmp/inkling.txt
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -iE \"30b|local|huffman|liste|v4|natif|dsh|harness|harnais\" | head -40", "description": "Trouver fiches récentes pertinentes"}`

  ```
aiguille-30b.md
banc-agent-local.json
decoupage-v41-digest.txt
deepseek-natif-300.json
drvm-listes.json
fiche-modele-natif.md
listes-capacite-28m.json
listes-controle-init.json
listes-diag-localisation.json
listes-diag-lr-1e-2.json
listes-diag-lr-3e-3.json
listes-diag-routage.json
listes-huffman.json
listes-huffman-rodage.json
listes-modele-12m.json
listes-modele-73m.json
listes-natif-12m.json
listes-natif-6000.json
listes-natif-densites.json
listes-plateau-dense.json
localite-poids-27b.json
natif-val-deux-decoupages.json
native-local.json
pensee-segmentation-v4.json
r04-tete-survol-v4.json
rapport-agent-local-qwen3.md
rapport-agent-local-windows.md
rapport-bilan-natif.md
rapport-decoupage-v41.md
rapport-deepseek-v41.md
rapport-drvm-listes.md
rapport-execution-v41.md
rapport-harnais.md
rapport-listes-huffman.md
rapport-listes-modele-natif.md
rapport-localite-activation.md
rapport-localite-poids-27b.md
rapport-mode4-lot-listes.md
rapport-mode-listes.md
rapport-natif-exploitable.md
  ```

- **read** `{"file_path": "/tmp/inkling.txt"}`

  ```
<path>/tmp/inkling.txt</path>
<type>file</type>
<content>
1:  Introducing Inkling 2 Mini - Thinking Machines Lab THINKING MACHINES Inkling Tinker Connectionism News Join us Home Inkling Tinker Connectionism News Join us Introducing Inkling 2 Mini Nov 20, 2026 Capabilities Limitations Architecture and training Looping design NVFP4 and low-bit quantization Pruning and healing Training Inkling 2 Mini Monitorability of looped transformers No-CoT capabilities CoT monitorability Agentic monitorability Mechanistic interpretability Try Inkling 2 Mini today Try on Tinker Hugging Face Model card Today we are releasing Inkling 2 Mini, a fast, powerful model that’s small enough to run on your laptop. Inkling 2 Mini is a looped transformer, running the middle layers of the model three times for every token. This allows the model to apply more reasoning and reach the right answer with fewer tokens, especially on tasks such as agentic coding that depend on reasoning quality. Inkling 2 Mini leads every open-weights model with less than 100B total parameters on benchmarks such as DeepSWE v1.1 (48.2%) and Vals Index v2.2 (46.5%). It runs faster than similarly performing models as well. DeepSWE v1.1 
… [937 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp && python3 - <<'PY'\nt=open('/tmp/inkling.txt').read()\n# fold at ~160 chars on spaces\nimport textwrap\nlines=textwrap.wrap(t, width=170)\nopen('/tmp/inkling_fold.txt','w').write('\\n'.join(lines))\nprint(len(lines))\nPY", "description": "Plier le texte pour lecture"}`

  ```
207
  ```

- **read** `{"file_path": "/tmp/inkling_fold.txt", "limit": 120}`

  ```
<path>/tmp/inkling_fold.txt</path>
<type>file</type>
<content>
1:  Introducing Inkling 2 Mini - Thinking Machines Lab THINKING MACHINES Inkling Tinker Connectionism News Join us Home Inkling Tinker Connectionism News Join us Introducing
2: Inkling 2 Mini Nov 20, 2026 Capabilities Limitations Architecture and training Looping design NVFP4 and low-bit quantization Pruning and healing Training Inkling 2 Mini
3: Monitorability of looped transformers No-CoT capabilities CoT monitorability Agentic monitorability Mechanistic interpretability Try Inkling 2 Mini today Try on Tinker
4: Hugging Face Model card Today we are releasing Inkling 2 Mini, a fast, powerful model that’s small enough to run on your laptop. Inkling 2 Mini is a looped transformer,
5: running the middle layers of the model three times for every token. This allows the model to apply more reasoning and reach the right answer with fewer tokens, especially
6: on tasks such as agentic coding that depend on reasoning quality. Inkling 2 Mini leads every open-weights model with less than 100B total parameters on benchmarks such as
7: DeepSWE v1.1 (48.2%) and Vals Index v2.2 (46.5%). It runs faster than similarly performing models
… [19589 caractères tronqués]
  ```

- **read** `{"file_path": "/tmp/inkling_fold.txt", "offset": 121, "limit": 90}`

  ```
<path>/tmp/inkling_fold.txt</path>
<type>file</type>
<content>
121: techniques for understanding the computation within loops. To explore how different amounts of looping affect model properties like monitorability, we also trained a
122: variable-looped model, TML-d24-varloop-research, because Inkling 2 Mini only supports a fixed number of looping passes. To enable variable looping, TML-d24-varloop-
123: research was trained with between one and five looping passes. TML-d24-varloop-research was primarily trained for 3 passes of looping, with lower exposure to 1, 2, 4, and
124: 5 passes. Performance at these latter pass counts may understate what training specifically for them could achieve. See the model card for details. We have also made this
125: model publicly available on Hugging Face . Below we describe our preliminary analysis of how looping affects monitorability. Overall, we find that looping increases what
126: these models can do without a verbalized chain of thought, but at this scale we do not see a meaningful reduction in the monitorability of their reasoning. No-CoT
127: capabilities As a first step, we measured how much additional reasoning looping enables by compa
… [13789 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des documents du dépôt (vision, roadmap, fiches récentes)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l AGENTS.md docs/theorie/vision.md docs/pilotage/roadmap.md && git log --oneline -5 && git status --short | head -20", "description": "Tailles docs et état git"}`

  ```
108 AGENTS.md
  147 docs/theorie/vision.md
  538 docs/pilotage/roadmap.md
  793 total
87a86ead MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (CODE 3) ; DIAGNOSTIC — QUATRE HYPOTHÈSES TOMBENT (ROUTAGE, PAS, INIT, BUDGET), LE MASQUE CHANGE LA DYNAMIQUE ET PERSONNE NE LA REPRODUIT
a1a29db4 ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'AUTRE) : 1 576 MOTS, T0 3 976/4 000, AUCUNE PUCE AU-DESSUS DE 80 MOTS
a3b1b4d2 CAMPAGNE — LE PLATEAU DU DENSE N'EXISTE PAS : À 5 000 PAS IL DESCEND À 3,4485 ET LE MASQUÉ À 2,5605, L'ÉCART S'ÉLARGIT (−0,754 → −0,888) ; NI CAPACITÉ NI PAS, LE MASQUÉ CONVERGE PLUS VITE ET PLUS BAS
1c64920e CAMPAGNE — LE POINT 2,76 M AGGRAVE L'ÉNIGME : LE DENSE NE BOUGE PAS (3,5759 → 3,5899 QUAND LA CAPACITÉ +50 %) ALORS QUE LE MASQUÉ S'AMÉLIORE (−0,454 → −0,754) ; CE N'EST DONC PAS UNE RÉGULARISATION, LE MÉCANISME RESTE À IDENTIFIER — LE CODE D'ADRESSES, LUI, DONNE −38,9 % AU TROISIÈME POINT
6b4f44ea CAMPAGNE W = 2 048 — LE CONFONDANT D'INIT EST LEVÉ : LE DENSE À L'ÉCHELLE DES MASQUES FAIT 3,6327 (PIRE DE 0,057), DONC L'AVANTA
… [659 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-listes-huffman.md reports/rapport-modele-natif.md reports/rapport-harnais.md reports/rapport-decoupage-v41.md reports/rapport-bilan-natif.md reports/rapport-natif-exploitable.md reports/rapport-agent-local-qwen3 … [117 caractères tronqués]`

  ```
268 reports/rapport-listes-huffman.md
   72 reports/rapport-harnais.md
  180 reports/rapport-decoupage-v41.md
   57 reports/rapport-bilan-natif.md
  122 reports/rapport-natif-exploitable.md
  102 reports/rapport-agent-local-qwen3.md
   85 reports/rapport-deepseek-v41.md
  886 total
2026-11-13
2026-11-14
2026-11-15
2026-11-16
2026-11-17
2026-11-18
2026-11-19
2026-11-20
2026-11-21
2026-11-22
2026-11-23
2026-11-24
README.md
sessions
THEMES.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/vision.md</path>
<type>file</type>
<content>
1: # [Drave](../theorie/glossaire/entrees/drave.md) — la vision
2: 
3: > *« Stream of logs »* : le flux des listes. Et, en français d'ici, **la drave** — ces billots qu'on confiait à la
4: > rivière au printemps, qu'on guidait de l'estacade jusqu'à la scierie. Le nom dit ce que [fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md) ce moteur : il ne lit
5: > pas des matrices, il conduit un flux.
6: 
7: Ce document dit **ce que le projet cherche**, et ce qu'il refuse. Les chiffres, les protocoles et les comptes rendus
8: vivent dans [`reports/`](../../reports/) ; l'[état](../theorie/glossaire/entrees/etat.md) courant dans [`en-cours.md`](../pilotage/en-cours.md) ; le plan dans
9: [`roadmap.md`](../pilotage/roadmap.md). Ici : ce qui reste vrai quand les chiffres changent.
10: 
11: ## La raison d'être
12: 
13: **Drave est un bus d'événements pour l'IA.** Les activations d'un réseau sont des **faits** — « le [neurone](../theorie/glossaire/entrees/neurone.md) 2 539 de
14: la [couche](../theorie/glossaire/entrees/couche.md) 23 a valu 27,8 » —, regroupés en **listes 
… [10323 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "limit": 200}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
1: # La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, quatre chantiers
2: 
3: > **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N) et le **lecteur** (R).
4: > L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
5: > contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
6: >
7: > **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
8: > [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
9: > [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
10: > dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
11: > [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).
12: 
13: ## Comment lire cette roadmap
14: 
15: - **Les états** : ✅ m
… [24026 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "offset": 200, "limit": 200}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
200:    **R4.1 — le bloc tableaux** est **mesurée** (996 cellules, **802** exactes, texte plat **0/3**),
201:    **R4.2 — le bloc code** aussi (294 fichiers, 24/24 extraits, texte seul **0/3**) et **R4.3 —
202:    le bloc maths** (32 formules, 10/10 dérivées, surface **0/3**) ; **R4.4 est mesurée** sur
203:    **100 scans simulés** : la photo passe de **55,9 %** à **6,7 %** de [WER](../theorie/glossaire/entrees/wer.md) (test **5,7 %**) et la
204:    **préservation** du lecteur atteint **90–97 %** sur **4 familles sur 5** (propre **96,7 %** ;
205:    fax **56,7 %**, la limite d'information) ; les **colonnes** tombent de **89,4 %** à **0,5 %**,
206:    les **tableaux** donnent **92,6 %** de cellules exactes, et **trois vrais scans** s'accordent à
207:    **7,10 %** et **88,4 %** de mots, l'**ordre des colonnes** prouvé (**15,3 %** contre **98,0 %**
208:    en ordre inverse) — les **scans réels de bout en bout** restent ouverts.
209: 2. **N2 — la fenêtre est la recette** (clôturée le 03/11) : **N2.ac** (1,02 Go, 60 k pas) donnait
210:    **3,49 / 6,03 / 8,34 / 9,05** ; **2
… [24794 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md", "offset": 400}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/roadmap.md</path>
<type>file</type>
<content>
400: 
401: ### R1 — la fenêtre native
402: 
403: | # | fonctionnalité | état | porte |
404: |---|---|---|---|
405: | **R1.1** | **contexte hiérarchique** : [span](../theorie/glossaire/entrees/span.md) → paragraphe → section → document, avec un **état de section** ; le modèle n'a pas besoin de voir toute la page | ⏳ | PPL à 1 000 octets dans un facteur **1,5** de celle à 129 ; aiguille **native** ≥ 15/18 à 4 000 octets |
406: | **R1.2** | **curriculum de contexte** : une recette qui ne refait pas les négatifs 130/136/160/256 ; piste : états de résumé, pas seulement des positions | ⏳ | 1 000 octets **stable**, pas un point isolé |
407: | **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 graines BPE512 **+0,39 %** (bruit), BPE1024 **+4,09 %** ; anglais **+4,22 / +6,59 %** ; réouverture conditionnée à un modèle 50–100 M ou à un contexte égal |
408: 
409: **Ce qui bloque** : les 130–256 sont **tous négatifs** — mais N2.h3 en donne le mécanisme : la
410: **position appris
… [11700 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-harnais.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-agent-local-qwen3.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-harnais.md</path>
<type>file</type>
<content>
1: # Drave — harnais de test : qualité et débit variable
2: 
3: Modèle : **qwen2 Q8_0** · corpus : WikiText-2 test (4080 tokens évalués).
4: 
5: ## 1. Qualité — perplexité
6: 
7: **PPL = 24.77** sur 4080 tokens.
8: 
9: Référence : un Qwen2.5-0.5B correct tourne autour de 15-25 sur WikiText-2 ;
10: cette valeur valide l'implémentation numpy (aucune bibliothèque ML).
11: 
12: ## 2. Événements par couche
13: 
14: | Couche | Activations nulles (MLP) | Nulles (après SiLU) | Événements MLP | Événements attention |
15: |---|---|---|---|---|
16: | 0 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
17: | 1 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
18: | 2 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
19: | 3 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
20: | 4 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
21: | 5 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
22: | 6 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
23: | 7 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
24: | 8 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
25: | 9 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
26: | 10 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
27: | 11 | 0.00 % | 0.00 % | 13.0 M | 1.8 M |
28
… [2060 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-agent-local-qwen3.md</path>
<type>file</type>
<content>
1: # L'agent local — Qwen3-30B-A3B pilote DSH : 5/5 outils, 3,2× plus vite que la frontière
2: 
3: > **Le chiffre.** **Qwen3-30B-A3B-Instruct-2507 Q4_K_M**, servi par `llama.cpp` build CUDA
4: > (SM 7.5) sur les **deux GPU** (18,56 Go de poids, **10,7 Go par carte**), fait **5/5** au banc
5: > d'outils — comme `deepseek-flash` (**5/5**) — à **0,42 s** de moyenne contre **1,34 s**
6: > (**3,2×**), **52-60 t/s**. **DSH headless tourne dessus** : il répond, lit, et appelle l'outil
7: > `subagent` ; le prompt DSH fait **3 672 tokens**, **0 troncature** à 32 k.
8: 
9: > **Ligne de roadmap** : **B13** (le moteur de pensée) — le harnais peut tourner sur un modèle
10: > **local** ; la frontière reste le **sous-agent** pour les tâches dures. Le modèle local est un
11: > hôte, pas le natif Drave.
12: 
13: ## 1. Le dispositif
14: 
15: - **Modèle** : `Qwen3-30B-A3B-Instruct-2507` Q4_K_M (Unsloth), `qwen3moe`, 48 blocs,
16:   128 experts / 8 actifs, contexte nominal 262 144, **18 556 686 752 octets**.
17: - **Serveur** : `llama.cpp/build-cuda` (fork BeeLlama, CUDA 13, GC
… [4947 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-huffman.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-huffman.md</path>
<type>file</type>
<content>
1: # Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale)
2: 
3: > **En une ligne** : sur un petit `drave-n0` (575 540 paramètres, octets, FFN en listes de
4: > 1 024 adresses à 10 % de densité), le support coûte **480 bits/liste** au code d'ensemble
5: > (1,2 % au-dessus du plancher de 474), **1 008 bits** à un Huffman sur les adresses absolues
6: > (**×2,10** : il est aveugle à la structure), et **294 bits** — **−38,4 %** — à un code à deux
7: > niveaux **une fois qu'un préfixe partagé a été imposé à l'init** ; avec une queue de Zipf, la
8: > queue tombe à **250 bits (−45,5 %)**. Le coût qualité de cette structure est **nul** :
9: > **+0,0073 à +0,0109 bpb** contre **+0,0125** pour un masque uniforme et **+0,0274** pour
10: > prune → réentraînement.
11: >
12: > **Ligne de roadmap** : **A5** (formats, la représentation) et **N** (« la structure s'impose
13: > dès l'init », [`deux-entropies.md`](../docs/theorie/deux-entropies.md) § 7) · **Date** : 2026-11-23.
14: > Données : [`lis
… [16863 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-decoupage-v41.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-bilan-natif.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-decoupage-v41.md</path>
<type>file</type>
<content>
1: # Rapport — Le découpage de V4.1 : la couture exacte, et l'instrument innocenté
2: 
3: 02/10 (sprint 13), sur `/home/stephane/FastNVMe/modeles-lourds/DeepSeek-V4.1-Flash-Q2.gguf`
4: (365,71 Go, 40 couches) et deux nœuds sur la même machine.
5: 
6: **Verdict en une ligne : un V4.1 découpé à la couche 20 rend maintenant le même
7: état, au bit près, qu'une passe complète à un seul nœud — et l'écart de 7,05e-1
8: qui l'en empêchait était un vrai défaut du moteur, pas un défaut de l'instrument
9: qui le mesurait.**
10: 
11: ## 1. Les deux questions laissées ouvertes par le sprint 12
12: 
13: | question | réponse |
14: |---|---|
15: | pourquoi un V4.1 découpé donnait-il 514 722,06 là où sa propre référence locale donnait 1 743 713,62 ? | la `pre` reçue du pair pour le jeton *p* restait posée sur le modèle et le `forward` du jeton *p+1* la reprenait : le nœud qui commence à la couche 0 amorçait sa chaîne mHC retardée sur les coefficients de la **dernière FFN du pair au jeton précédent** |
16: | pourquoi la référence locale (1 743 713,62) différait-elle de `--ppl` (
… [9930 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-bilan-natif.md</path>
<type>file</type>
<content>
1: # Le bilan du 16/11 — le natif : le diagnostic est tranché
2: 
3: > **La question du jour.** « Que manque-t-il pour que le modèle Drave natif soit exploitable ? »
4: > **La réponse, mesurée.** Il **modélise** (PPL 2,40) et **ne compose pas** (le banc : la
5: > répétition 15 en greedy, 0,87 de mots valides) ; **l'échelle achète le vocabulaire** (0,247 →
6: > 0,494 → 0,870 sur trois tailles) **pas la composition** (la répétition monte 1 → 6 → 15) ; le
7: > **tokenizer** n'est pas le levier (les R13 : +0,4 % en français à l'échelle) ; il reste
8: > **l'échelle, la donnée, l'alignement et le runtime**.
9: 
10: ## 1. Les sept livrables
11: 
12: | # | livrable | ce qu'il dit |
13: |---|---|---|
14: | 1 | [`banc-generation.json`](banc-generation.json) + [la fiche](rapport-banc-generation.md) | 20 prompts × 3 réglages : 0,87 de mots valides, répétition 15, 36 octets/s ; le contrôle aléatoire 0,336 |
15: | 2 | [`banc-grammaticalite.json`](banc-grammaticalite.json) + [le banc](../tools/banc_grammaticalite.py) | notre analyseur juge le modèle : GV 6,9 contre 2,3, mais cim
… [3249 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/ | head -80 && echo --- && ls tools/agent-local/ 2>/dev/null && echo --- && ls models/ | head -20", "description": "Inventaire outils et modèles"}`

  ```
adaptateur_langue.py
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
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_tableaux.py
boucle-cerveau.sh
boucle_directe.py
bpb_natif.py
bruit_entree.py
budget_execution_locale.py
c4_retard.sh
c8_carte_profondeur.sh
c8_corpus.sh
c8_entrainer_tete.py
c8_sonde_lineaire.py
cache_pont.py
calibre_modes.py
calibrer.py
campagne-benefices.sh
campagne_synthese.py
canal_structure.py
cancellation_langue.py
carte_chantiers.py
carte_coupe.sh
carte_decisions.py
carte-facultes.sh
carte-fenetre-puit
… [474 caractères tronqués]
  ```

- **grep** `{"pattern": "boucle|loop|passe|recurren|pensée", "include": "*.py", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools"}`

  ```
Found 250 of 724 matches

tools/controle_capacite.py
Line 16:             capacité passe de 22× à 4,5×.

tools/hc_synthetique.py
Line 36:     Ordre exact : softmax sur les destinations, +eps, une passe « sources », puis

tools/bpb_natif.py
Line 7: (donc il passe par le MÊME décodeur que le moteur numpy — c'est le format qui est mesuré,

tools/mesurer_lecture_experts.py
Line 14: compare deux passes sur des blocs DIFFÉRENTS de même taille (comparaison
Line 44:     # fichier : les deux passes lisent donc des octets différents.
Line 50:     def passe(base, fils):
Line 70:     go_s_1, dt1 = passe(zone_a, 1)
Line 71:     go_s_n, dtn = passe(zone_b, nb_fils)

tools/pont_fidele.py
Line 4: Correction d'une faute de mesure : `pont_recurrent.py` comparait la fidélité DANS

tools/verifier_formats.py
Line 14: passe par `row_f32` — le chemin du chargement réel du modèle. Vérifier un

tools/applique_pont.py
Line 10: dans n'importe quelle langue, dès lors qu'on peut le faire passer par le modèle.

tools/analyse_empreinte.py
Line 181:     print("  Un écart qui dépasse nettement ses voisins révèle une périodicité.")

tools/pont_recurrent.py
Line 2: """pont_recurrent.py — notre pont linguistique-séma
… [23736 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -iE \"cycle|boucle|pensee|recurr|iterer|passe\" ", "description": "Fiches cycle/boucle/pensée"}`

  ```
a80-porte-cycle-c2.json
historique-passes-portes.md
miroir-boucle-3b.json
miroir-boucle.json
native-pensee.json
pas-de-pensee-14b.json
pas-de-pensee-7b.json
pas-de-pensee-contracte-3b.json
pas-de-pensee-contracte-7b.json
pas-de-pensee-corrige-14b.json
pas-de-pensee-corrige-3b.json
pas-de-pensee-corrige-7b.json
pas-de-pensee-corrige-large.json
pas-de-pensee.json
pas-de-pensee-mlp-18.json
pas-de-pensee-mlp-6.json
pas-de-pensee-non-lineaire-3b.json
pas-de-pensee-non-lineaire-large.json
pas-de-pensee-recurrent.json
passe-honnetete.json
pensee-absents.json
pensee-ac3-alphabeta.json
pensee-adaptive.json
pensee-aleatoire.json
pensee-alternance.json
pensee-anaphore-103.json
pensee-anaphore-68.json
pensee-anaphore-bilan.json
pensee-anaphore-chaines.json
pensee-anaphore-corrige.json
pensee-anaphore-cv-graines.json
pensee-anaphore-cv.json
pensee-anaphore-hybride.json
pensee-anaphore.json
pensee-anaphore-kappa.json
pensee-anaphore-limite.json
pensee-anaphore-meta.json
pensee-anaphore-objets.json
pensee-anaphore-pieges.json
pensee-anaphore-pondere.json
pensee-anaphore-roles.json
pensee-anaphore-semantique.json
pensee-annotation-independante.json
pensee-asym.json
pensee-attachement-cible.json
pe
… [13310 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' tools/cycle_entraine.py && echo ===== && sed -n '1,60p' tools/iterer_bloc.py", "description": "Lire en-têtes cycle_entraine et iterer_bloc"}`

  ```
#!/usr/bin/env python3
"""cycle_entraine.py — C2 bis : un cycle ENTRAÎNÉ vaut-il mieux qu'une passe ?

CE QUI A ÉTÉ MESURÉ HIER SOIR (14/10). Le cycle à deux régions **existe** et il est exact : au
pas 1, il rend exactement la perplexité de la chaîne (`reports/rapport-cycle-c2.md`). Mais **non
entraîné, il diverge** : 14,65 → 275,52 → 940,22 → 2 988,46 en quatre pas — ce que la note
annonçait (« un cycle à gain ≥ 1 diverge ») et ce que la récurrence locale disait déjà (« un écho,
pas une mémoire »). Ce fichier pose la question qui reste, et c'est **la seule** qui compte pour
le cerveau : **un cycle entraîné peut-il servir à quelque chose ?**

L'IDÉE, ET ELLE EST CELLE DU CORTEX. Une boucle cortico-thalamique ne « repasse » pas pour rien :
elle **raffine** — chaque passage doit rendre la représentation plus utile. Ici, cela se mesure
exactement : la perplexité du prochain jeton **à chaque pas**. Un cycle utile est un cycle dont la
perplexité **baisse** avec les pas ; un cycle inutile diverge ou stagne.

CE QUI EST ENTRAÎNÉ. Un LoRA (rang faible sur q/k/v/o) sur les couches, avec pour objectif la
somme des pertes **de tous les pas** — donc le réseau apprend à ce que son propre retour
… [4376 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat reports/rapport-c2-recurrence.md 2>/dev/null | head -80 && echo \"=====CYCLE-ENTRAINE\" && cat reports/rapport-cycle-entraine.md | head -80", "description": "Lire fiches récurrence et cycle"}`

  ```
# C2 — la récurrence (boucle sur soi) : la boucle existe, elle est bornée… et elle DÉGRADE la lisibilité

> Campagne : **cerveau** · expérience : une région consomme sa propre sortie du pas précédent
> Question (le plan, § C2) : « une région peut consommer sa propre sortie du pas précédent (état
> explicite par région) » — et le validateur de topologie **refuse encore un cycle**. La boucle
> est-elle utile ?
> Verdict : **la boucle est implémentée, bornée, sans coût — et elle NUIT.** Avec un poids de
> rétroaction α, la lecture du signal **présent** tombe de R² **0,906** (α = 0) à **0,112**
> (α = 0,5) et **0,125** (α = 1,0) ; la lecture du signal d'il y a 8 pas passe de **−0,350** à
> **−4,873**. La boucle ne crée pas de mémoire : elle ajoute au signal un **écho de la
> transformation du réseau**, qui noie l'information d'entrée au lieu de la conserver.
> Date réelle : **2026-10-10 20:07 HAE** (heure lue sur la machine).
> Protocole : `drave --entree signal:F --recurrence α --recurent --sortie G`, puis
> `tools/peripherie_poursuite.py` (lecture apprise, 64 pas de bruit). Porte :
> `tools/porte-recurrence.sh`.

## 1. Ce qui est implémenté

`--recurrence α` : au pas `t`, l'entrée re
… [8951 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -70 reports/rapport-pensee-sans-verbaliser.md && echo \"=====TROISIEME\" && head -60 reports/rapport-pensee-troisieme-passe.md", "description": "Lire pensées silencieuse et troisième passe"}`

  ```
# Rapport — la pensée sans verbaliser : le journal des mesures 77–168

> **Objet.** Le détail des mesures de l'étage 2 : l'état porte-t-il le sens ? le pont l'aligne-t-il ?
> le plan se transpose-t-il ? Les chiffres, les contrôles et les pièges, dans l'ordre où ils ont été
> obtenus. La **synthèse** est dans [`docs/theorie/synthese/05`](../docs/theorie/synthese/05-la-pensee-sans-verbaliser.md).
>
> **Verdict.** L'état porte le raisonnement (1,00 → 0,51 selon la profondeur), un **pont linéaire**
> l'aligne (0,46-0,97 selon la langue et la longueur), et le **plan** est le contre-exemple : ni
> pont, ni bilinguisme, ni contraste ne l'alignent — il s'entraîne dans le modèle.
>
> **Date réelle.** 2026-10-27, d'après les mesures 77–168 (16-24/10/2026).
>
> **Ce qui pourrait le rendre faux.** Les mesures 82–85, 88 et 108 ont été **retirées** (erratum 6 :
> carte des lignes cassée) ; les chiffres de plan sont sur 88 items (h2/h3 dans le bruit) ; le
> « pont » est linéaire et supervisé ; les résultats sont des **corrélations lisibles**, pas des
> preuves de causalité. Chaque section porte son contrôle négatif.
>
> **Chargement :** fiche de résultats — lire ce verdict et **une** section, jam
… [7968 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '730,780p' tools/entrainer_moteur.py && echo ==== && sed -n '900,1000p' tools/entrainer_moteur.py", "description": "Lire option récurrence du trainer natif"}`

  ```
p.add_argument("--validation", default="data/corpus_en_val.txt")
    p.add_argument("--dim", type=int, default=192)
    p.add_argument("--couches", type=int, default=4)
    p.add_argument("--tetes", type=int, default=4)
    p.add_argument("--cache", type=int, default=768, help="FFN dense, ou largeur d'expert")
    p.add_argument("--cache-perle", type=int, default=0, help="largeur d'un expert (routé)")
    p.add_argument("--experts", type=int, default=8)
    p.add_argument("--k", type=int, default=2)
    p.add_argument("--seq", type=int, default=128)
    p.add_argument("--lot", type=int, default=32)
    p.add_argument("--pas", type=int, default=20000)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--graine", type=int, default=1)
    p.add_argument("--verifier-sauvegarde", action="store_true",
                   help="APRÈS l'écriture : recalculer la perte de validation avec le modèle EN "
                        "MÉMOIRE et avec le modèle RELU du disque, et refuser si les deux "
                        "diffèrent. C'est le défaut M8 (« le fichier sauvé ne reproduit pas le "
                        "modèle entraîné ») transformé en vérification automatique."
… [9703 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/taille_documents.py", "description": "Lire l'outil de budget documents"}`

  ```
#!/usr/bin/env python3
"""taille_documents.py — le budget de contexte et la cohésion des documents.

Ce que l'outil vérifie :
  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
  2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
     « Résumé » + « ne pas charger par défaut » ;
  3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
  4. le classement des plus gros documents, pour voir où le contexte part.

Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
est donnée à titre indicatif (≈ caractères / 4).

Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **rendues, pas lues** :
elles ne comptent pas dans le budget ; le document les porte, la page montre le SVG.
"""
from __future__ import annotations
import pathlib
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent

# (catégorie, budget en mots). Les globs sont résolus dans l'ordre ; le premier match gagne.
BUDGETS: list[tuple[str, str, int
… [2329 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -40 reports/aiguille-30b.md && echo ==== && head -60 reports/fiche-modele-natif.md", "description": "Lire aiguille 30B et fiche natif"}`

  ```
# aiguille v2 — /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf
lot 256, 40 jetons de réponse, 16 fils

| contexte | profondeur | trouvé | secondes | détail |
|---|---|---|---|---|
| 2048 | 0.1 | **oui** | 667.6 | prompt 2147 jetons |
| 2048 | 0.5 | **oui** | 690.5 | prompt 2147 jetons |
| 2048 | 0.9 | **oui** | 651.5 | prompt 2147 jetons |
====
# Fiche du modèle natif — `drave-n0-rope` (34,3 M)

> **Ce que cette fiche est.** La **carte d'identité** du modèle natif : ce qu'il est, sur quoi il a
> été entraîné, ce qu'il sait faire, ses limites, sa licence et son usage prévu. Elle ne remplace
> pas les mesures : elle les **situe**. Les chiffres renvoient à leurs fiches.

## 1. Identité

| champ | valeur |
|---|---|
| nom | **`drave-n0-rope`** (le checkpoint `mix1024-60k`) |
| paramètres | **34 301 224** |
| architecture | `drave-n0` : **d_model 384**, **6 blocs**, **4 têtes**, la **MoE** (8 experts, `expert_hidden` 512, top-2, k-WTA 0,25), la **pensée** (2 pas `tanh`), les têtes précoces (blocs 1, 3, 5), le pont de région |
| positions | **RoPE** |
| tokenizer | **octets** (vocab 256) — pas de BPE |
| contexte | **1 024** octets |
| fichier | le 
… [2206 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/analyse_octets_par_jeton.py", "description": "Lire l'outil octets par jeton"}`

  ```
#!/usr/bin/env python3
"""analyse_octets_par_jeton.py — combien d'octets de POIDS un jeton fait-il lire ?

Lit l'en-tête d'un GGUF (sans lire les données), repère les tenseurs d'experts,
et calcule le volume lu par jeton :

    octets/jeton = Σ_couches [ (k_routés / n_experts) × octets(exps)
                               + octets(expert partagé) ]

C'est le chiffre qui décide de trois choses :
  - si un modèle tient en RAM (sinon chaque passe relit ces octets du disque) ;
  - ce que coûterait un chemin GPU qui streame les poids (PCIe) au lieu de les
    garder en VRAM ;
  - ce que coûte un découpage en nœuds (chaque nœud ne lit que sa part).

Usage : analyse_octets_par_jeton.py <modele.gguf> [--experts-par-jeton N]
                                    [--tous]
"""
import struct
import sys

# Éléments par bloc et octets par bloc des formats ggml (le strict nécessaire ;
# un type absent est signalé, jamais deviné).
TYPES = {
    0: ("F32", 1, 4), 1: ("F16", 1, 2), 2: ("Q4_0", 32, 18), 3: ("Q4_1", 32, 20),
    6: ("Q5_0", 32, 22), 7: ("Q5_1", 32, 24), 8: ("Q8_0", 32, 34), 9: ("Q8_1", 32, 36),
    10: ("Q2_K", 256, 84), 11: ("Q3_K", 256, 110), 12: ("Q4_K", 256, 144),
    13: ("Q5_K", 2
… [1911 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/pensee/ 2>/dev/null | head -40; grep -rln \"n-hop\\|nhop\\|N-Hop\\|tables de consultation\\|lookup\" tools/ docs/ reports/ 2>/dev/null | head -20", "description": "Chercher tâche N-Hop existante"}`

  ```
audit.py
autotest.py
banc.py
coeur.py
courbe.py
cruches.py
csp.py
graines.py
__init__.py
jeux.py
moteur.py
operateurs.py
__pycache__
store.py
taquin.py
trace.py
tools/ref_logits_k3
tools/ref_logits
tools/__pycache__/panini_334.cpython-313.pyc
tools/cerveau/__pycache__/pipeline_memoire.cpython-313.pyc
tools/cerveau/pipeline_memoire.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/cli/cmdoptions.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/cli/__pycache__/cmdoptions.cpython-313.pyc
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/index/collector.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/index/__pycache__/collector.cpython-313.pyc
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/metadata/base.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/metadata/__pycache__/base.cpython-313.pyc
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/resolution/resolvelib/base.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/resolution/resolvelib/factory.py
tools/docwatch/.venv/lib/python3.13/site-packages/pip/_internal/resolution/resolvelib/provider.py
tools/do
… [663 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '80,200p' tools/analyse_octets_par_jeton.py", "description": "Lire la fin de l'outil octets"}`

  ```
l.chaine()
        t = struct.unpack("<I", l.lire(4))[0]
        l.valeur(t)
    tenseurs = []
    for _ in range(n_tensors):
        nom = l.chaine()
        nd = struct.unpack("<I", l.lire(4))[0]
        dims = [struct.unpack("<Q", l.lire(8))[0] for _ in range(nd)]
        ttype = struct.unpack("<I", l.lire(4))[0]
        l.lire(8)  # décalage dans le fichier
        tenseurs.append((nom, dims, ttype))
    return version, tenseurs


def octets(dims, ttype):
    n = 1
    for d in dims:
        n *= d
    if ttype not in TYPES:
        raise KeyError(f"type ggml {ttype} inconnu de ce script")
    _, par_bloc, taille_bloc = TYPES[ttype]
    return n // par_bloc * taille_bloc, TYPES[ttype][0]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    chemin = sys.argv[1]
    k = 6
    if "--experts-par-jeton" in sys.argv:
        k = int(sys.argv[sys.argv.index("--experts-par-jeton") + 1])
    version, tenseurs = lire_entete(chemin)
    print(f"{chemin} : version {version}, {len(tenseurs)} tenseurs")

    exps = {}   # couche -> octets des tenseurs *_exps (gate+up+down)
    shexp = {}  # couche -> octets de l'expert partagé
    formats = {}
    total = 0
   
… [2014 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pensee\\|pensée\" tools/entrainer_moteur.py | head -30 && grep -rn \"pensee\" src/ 2>/dev/null | head -10", "description": "Chercher cellule de pensée"}`

  ```
(no output)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -l /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf models/Qwen2.5-0.5B-Q8_0.gguf 2>&1 | head", "description": "Vérifier présence des GGUF"}`

  ```
-rw-r--r--. 1 stephane stephane 18556686752 25 sep 08:26 /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf
-rw-r--r--. 1 stephane stephane   531068480 25 sep 16:52 models/Qwen2.5-0.5B-Q8_0.gguf
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/analyse_octets_par_jeton.py /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf --tous > /tmp/octets_30b.txt 2>&1; tail -20 /tmp/octets_30b.txt; wc -l /tmp/octets_30b.txt", "descri … [42 caractères tronqués]`

  ```
couche  28 :   0.340 ·   0.000
    couche  29 :   0.392 ·   0.000
    couche  30 :   0.340 ·   0.000
    couche  31 :   0.340 ·   0.000
    couche  32 :   0.392 ·   0.000
    couche  33 :   0.340 ·   0.000
    couche  34 :   0.340 ·   0.000
    couche  35 :   0.392 ·   0.000
    couche  36 :   0.340 ·   0.000
    couche  37 :   0.340 ·   0.000
    couche  38 :   0.392 ·   0.000
    couche  39 :   0.340 ·   0.000
    couche  40 :   0.340 ·   0.000
    couche  41 :   0.392 ·   0.000
    couche  42 :   0.392 ·   0.000
    couche  43 :   0.392 ·   0.000
    couche  44 :   0.392 ·   0.000
    couche  45 :   0.392 ·   0.000
    couche  46 :   0.392 ·   0.000
    couche  47 :   0.392 ·   0.000
62 /tmp/octets_30b.txt
[stderr]

real	0m0,544s
user	0m0,435s
sys	0m0,015s
  ```

- **bash** `{"command": "head -16 /tmp/octets_30b.txt", "description": "Voir le résumé 30B"}`

  ```
/home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf : version 3, 579 tenseurs

48 couches à experts · 128 experts · 6 routés par jeton
  poids totaux du fichier      :    18.55 Go
  dont experts (toutes couches):    17.55 Go
  dont expert partagé          :     0.00 Go
  formats                      : Q4_K 14.26 Go · Q6_K 4.24 Go · F32 0.05 Go

  ⇒ OCTETS DE POIDS PAR JETON  :    0.823 Go
     à 6,5 Go/s sur le bus (PCIe x8, chiffre du dépôt) :    127 ms/jeton
     à 20 Go/s (lecture CPU mesurée)                   :     41 ms/jeton
     à 200 Mo/s (disque dur, lectures non cachées)     :    4.1 s/jeton

  détail par couche (Go) : experts · partagé
    couche   0 :   0.392 ·   0.000
    couche   1 :   0.392 ·   0.000
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/analyse_octets_par_jeton.py /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf --experts-par-jeton 8 --tous > /tmp/octets_30b_k8.txt 2>&1; head -12 /tmp/octets_30b_k8.txt; python3 - << … [627 caractères tronqués]`

  ```
/home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf : version 3, 579 tenseurs

48 couches à experts · 128 experts · 8 routés par jeton
  poids totaux du fichier      :    18.55 Go
  dont experts (toutes couches):    17.55 Go
  dont expert partagé          :     0.00 Go
  formats                      : Q4_K 14.26 Go · Q6_K 4.24 Go · F32 0.05 Go

  ⇒ OCTETS DE POIDS PAR JETON  :    1.097 Go
     à 6,5 Go/s sur le bus (PCIe x8, chiffre du dépôt) :    169 ms/jeton
     à 20 Go/s (lecture CPU mesurée)                   :     55 ms/jeton
     à 200 Mo/s (disque dur, lectures non cachées)     :    5.5 s/jeton
48 17.568
base expert/token 17.568 Go ; milieu x3 34.720 Go ; facteur 1.976
Inkling facteur applications 2.0
tout x3 52.70400000000001
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport sys, struct\nsys.path.insert(0,'tools')\nfrom analyse_octets_par_jeton import lire_entete, octets\np='/home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf'\nv,ts=lire_entete(p … [1499 caractères tronqués]`

  ```
total fichier 18.55 Go ; global (emb/tête) 0.430 Go ; couches 18.12 Go
base jeton 2.095 Go   (experts seuls 1.097)
milieu 12-35 x3      3.731 Go  facteur 1.781  +78.1%
fin 24-47 x3         3.759 Go  facteur 1.795  +79.5%
tout x3              5.423 Go  facteur 2.589  +158.9%
ratio article 5.4/3.4 = 1.588 ; 48/24 = 2.0
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' reports/README.md && echo ==== && grep -n \"reports/\" tools/revue_documentation.py | head -20", "description": "Lire index reports et revue doc"}`

  ```
# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par
> partie**, jamais en entier ; l'index exhaustif des fiches est [`INDEX.md`](INDEX.md).

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-gpu-tandem.md`](rapport-gpu-tandem.md) | **N** — les 2 GPU vs CPU |
| [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) | **N4** — le 2,40 invérifiable |
| [`rapport-natif-numpy.md`](rapport-natif-numpy.md) | **N4** — l'inférence numpy |
| [`rapport-bilan-natif.md`](rapport-bilan-natif.md) | **Bi
… [5834 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/taille_documents.py 2>&1 | tail -25", "description": "Baseline budget documents"}`

  ```
5999    597 DATÉ      0  docs/implantation/contexte-long.md
    4858    515   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3498    335   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2799    239   T1   2800  reports/README.md
    2471    168   T1   2500  docs/pilotage/references-non-regression.md
    2111    218   T1   2500  docs/pilotage/utilisation.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2010    219   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    1942    218   T1   5000  docs/theorie/glossaire/04-le-moteur-drave-execution-structures-out.md
    1942    172   T1   2000  REPRISE.md
    1932    108   T1   2500  docs/pilotage/manques.md
    1931    185   T1   2500  docs/implantation/format-flux.md
    1833    210   T1   5000  docs/theorie/glossaire/06-repartition-materiel-et-energie.md
  T0 max : 3981 mots (budget 4 000)

 
… [427 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '140,185p' tools/revue_documentation.py", "description": "Lire la règle des fiches courantes"}`

  ```
m = re.search(r"Mis à jour : (\d{4}-\d\d-\d\d)", t)
    if not m:
        alertes.append("fraîcheur : en-cours.md n'a pas de date « Mis à jour : AAAA-MM-JJ »")
    else:
        page, dernier = m.group(1), date_dernier_commit()
        if dernier and page != dernier:
            alertes.append(
                f"fraîcheur : en-cours.md dit {page}, le dernier commit date du {dernier}"
            )
    retard = retards(RACINE)
    if retard and not etat_modifie(RACINE):
        etat, _fait, lignes = retard
        if etat == "absent":
            alertes.append("fraîcheur : en-cours.md n'a jamais été commité")
        else:
            alertes.append(
                f"fraîcheur : {len(lignes)} fait(s) commité(s) après le dernier état "
                f"({etat[1]}) — mettre en-cours.md à jour"
            )

    # 1. classement : aucune donnée de résultat dans docs/
    for f in (RACINE / "docs").rglob("*"):
        if f.suffix in (".json", ".csv", ".npz", ".jsonl") and f.is_file():
            if f.name == "index.json" and f.parent.name == "glossaire":
                continue
            alertes.append(f"classement : donnée de résultat dans docs/ → {f.relative_to(RACINE)}")
    f
… [1190 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -50 reports/rapport-natif-listes-12m.md", "description": "Lire fiche listes 12M"}`

  ```
# Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo

> **En une ligne** : sur le **11 299 752** paramètres natif entraîné 3 000 pas au corpus épinglé,
> le FFN à **10 %** coûte **+0,2272 bpb (+10,8 %)** quand la structure est **imposée avec un
> préfixe partagé**, contre **+0,2439** (prune → réentraînement) et **+0,2826** (masque
> aléatoire) : **le préfixe imposé est le meilleur des trois**, et il divise le coût des
> adresses par **1,65** (656,1 contre 1 082,4 bits/liste). Encodé en `liste-h`, le modèle
> entraîné est **quasi sans perte** (2,31855 contre 2,31879) et le fichier passe de **45,20 à
> 9,40 Mo (×4,81)**. À taille égale, il **bat le dense 2 bits de 0,41 bpb et le dense ternaire
> de 0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main.
>
> **Lignes de roadmap** : **N** (le modèle) et **A5** (la représentation) · **Date** : 2026-11-23 ·
> Données : [`listes-natif-12m.json`](listes-natif-12m.json) · Dispositif :
> [`bench_listes.py`](../tools/bench_listes.py), [`nuit-natif-listes.sh`](../tools/nuit-natif-listes.sh),
> format [`ra
… [1884 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -45 reports/rapport-drvm-listes.md", "description": "Lire fiche DRVM listes"}`

  ```
# Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 %

> **En une ligne** : `liste-h` v1 est dans le conteneur — préfixe partagé, écarts
> entropiques (Kraft vérifié), valeurs int8 **ou** ternaires, une échelle par liste — et le
> moteur numpy le décode à **1,4·10⁻⁴** des logits de référence, tandis que le moteur Rust le
> **refuse** (code 3, format nommé) au lieu de lire des f32 qui n'en sont pas. Sur un modèle
> de banc entraîné dense, ranger le FFN en listes à 10 % divise le FFN par 21,3 (fichier
> ×3,67) et coûte **+0,6735 bpb (+18,6 %)** — et **int8 ou ternaire donnent le même bpb** :
> ce n'est pas la précision des valeurs qui coûte, c'est la **parcimonie**. Or la même
> parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** en passant par le
> format, et le fichier tombe à **0,618 Mo (÷3,72)** : le format n'a de sens qu'avec le modèle
> qui la porte ([banc](rapport-listes-huffman.md)).
>
> **Lignes de roadmap** : **A — le moteur** (le format, le refus, la parité) et **N** (le
> modèle entraîné qui rend le format rent
… [2683 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"Turing\\|RTX 5000\\|SM 7.5\\|NVFP4\\|FP4\" docs/methode/ressources.md docs/theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md docs/pilotage/plans-tarif.md 2>/dev/null | head -20", "description": "Vérifier  … [14 caractères tronqués]`

  ```
docs/methode/ressources.md:8:- **2 × RTX 5000 en NVLink**, 16 Go chacune : dédiées au projet (la carte AMD est dédiée à l'affichage). Turing :
docs/methode/ressources.md:34:- **GPU** : 2 × RTX 5000 16 Go. Deux petits `route` (10–32 M) entraînés **en parallèle**, un par
docs/methode/ressources.md:51:Décision : **le langage sort des GPU**. Les 2 × RTX 5000 et les CPU servent au **modèle natif**
docs/theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md:2:# GPU · Quadro RTX 5000 · miroir VRAM · déport
docs/theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md:4:> **TL;DR — GPU · Quadro RTX 5000 · miroir VRAM · déport.** Les deux Quadro RTX 5000 (16 Go chacune) servent de *déport* : le cache KV y est recopié en **miroir** paginé, ce qui fait passer l'attention à 1 M de clés de 968 ms à 13,2 ms par couche (×73) et rend le poste « attention » plat (3,3 ms/jeton) au lieu de croître linéairement (`docs/implantation/contexte-long.md:212-297`). **Où** : `DRAVE_GPU`, `DRAVE_GPU_KV`,…
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"14900\\|RTX\\|VRAM\\|16 Go\\|deux GPU\" docs/methode/ressources.md | head -20", "description": "Lire ressources matérielles"}`

  ```
8:- **2 × RTX 5000 en NVLink**, 16 Go chacune : dédiées au projet (la carte AMD est dédiée à l'affichage). Turing :
20:Les GPU ne se partagent pas bien : **une mesure qui charge 28 Go de VRAM bloque toute porte ou tout autre modèle**.
34:- **GPU** : 2 × RTX 5000 16 Go. Deux petits `route` (10–32 M) entraînés **en parallèle**, un par
37:  pas la VRAM.
43:  Pendant une porte CPU, les deux GPU sont **libres** : on peut y lancer **deux entraînements**, pas
51:Décision : **le langage sort des GPU**. Les 2 × RTX 5000 et les CPU servent au **modèle natif**
61:- **GPU** : `entrainer_moteur.py` (CUDA), `drave-core`, les portes blanches ; 16 Go par carte,
97:Les deux GPU sont **réservés à Drave en priorité** ; un **agent local** peut utiliser un GPU
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"pensée\\|récurrence\\|boucle\\|itér\" docs/theorie/modele-natif.md | head -20", "description": "Lire modèle natif pensée"}`

  ```
5:> niveaux** — surface, RSN, pensée — qui rend la neutralité **mesurable** au lieu de la promettre. Les **chiffres**
14:> de pensée et un pont.
44:## 2. Les trois niveaux — surface, RSN, pensée
61:| **N3 — pensée** | les opérations : composer, inférer, planifier, décider | une RSN **seulement** | une RSN d'action |
71:- **surface → pensée** : la pensée dépend de la surface ; deux écritures du même sens peuvent donner deux
76:Le troisième niveau insère le **contrat** qui manque : la RSN est ce qui rend la pensée **substituable** (un
128:**Mais la RSN de travail est plurielle.** Le quotient décrit **un** candidat ; l'état de pensée est un **ensemble**
135:> **Note de vocabulaire.** Un **niveau** est un **contrat de port** : N1 surface, N2 RSN, N3 pensée. Un **étage**
136:> est une **étape d'architecture** : l'étage 1 est l'entrée-sortie (N1 ↔ N2), l'étage 2 est la pensée (N3). Une
230:   en boucle ;
233:3. **le bruit voyage avec le sens** — le module de pensée reçoit une RSN **annotée**, pas une RSN « propre » qui
274:(après les blocs 2, 4, 6), une **cellule de pensée** récurrente et un **pont** entre deux régions. Les chiffres
285:| `state` | l'état | récurrence, mémoire de travail
… [719 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"partage\\|recurrence\" tools/entrainer_moteur.py | grep -n \"def\\|modele.model.layers\\[0\\]\" | head; grep -rn \"recurrence-max\\|--partage\" reports/*.md docs/*.md 2>/dev/null | head -10", "description": "Chercher usage … [27 caractères tronqués]`

  ```
10:749:    p.add_argument("--recurrence-max", type=int, default=0,
reports/rapport-modele-drave.md:469:`--partage` a été ajouté à l'entraîneur ✓ (toutes les couches partagent les poids de la première ✓ → le
reports/rapport-modele-drave.md:512:Le § 16 laissait deux explications ✓ ; la mesure les a départagées ✓. `--recurrence-max 4` ajouté à
reports/rapport-modele-drave.md:547:`--recurrence-max 2` ✓ — et il tranche ✓ :
reports/rapport-modele-drave.md:630:`--partage --recurrence-max 4` ✓ — c'est-à-dire **la recette du § 17** ✓, seule la **taille** change ✓.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '440,560p' reports/rapport-modele-drave.md", "description": "Lire récurrence du rapport modèle Drave"}`

  ```
| λ de l'opérateur | **0,9994** ✓ (contracte ✓) |
| contenu après **1** pas | **87,0 %** = **exactement l'identité** ✗ |
| contenu après 2 · 4 · 8 pas | 87,0 · 87,0 · **86,9** ✗ — identiques à l'identité ✓✗ |
| *(rappel : l'opérateur d'un pas donnait 72,0 % à 1 pas ✓)* | |

* **l'optimisation a trouvé la solution triviale** ✓✗ : `f ≈ 0` ✓, c'est-à-dire `C = identité` ✓ — et elle
  est **la seule** qui reste bonne à k = 8 ✓✓, parce que **tout déplacement de l'état dégrade** sa
  lisibilité ✓ ;
* **donc « itérer aide » est FAUX sur cet état** ✗✓, et ce n'est pas une question d'entraînement de
  l'opérateur ✗ : **c'est une propriété de l'état lui-même** ✓✓ — un état **à un coup** ✓ (un « one-shot
  readout ») ✓, pas un espace de travail ✓ ;
* **et cela referme la boucle de la nuit** ✓✓ : les quatre voies essayées (boucle directe ✗, pas
  `h_p → h_{p+1}` ✗, cycle ✗, opérateur post-hoc ✗) échouent **toutes** pour la même raison ✓ — **aucune
  ne rend l'état habitable par l'itération** ✗, parce qu'**aucun modèle entraîné ici n'a jamais eu
  l'itération dans sa boucle** ✗✓ ;
* **la conséquence est nette, et c'est le programme** ✓✓ : il ne suffit pas d'**aligner** les espaces ✓ ni
  d'**aj
… [6895 caractères tronqués]
  ```

- **bash** `{"command": "date '+%Y-%m-%d %H:%M %Z' && cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -60 docs/pilotage/en-cours.md", "description": "Date et état courant"}`

  ```
2026-11-24 08:31 EST
# En ce moment

**Mis à jour : 2026-11-23, 18 h 55 HNE (DeepSeek : V4.1 `deepseek-flash` partout, le Pro retiré des configs ; 20 tests)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).

## Sessions en cours

> Contrat : [`continuite.md`](../methode/continuite.md) · sessions terminées :
> [`journal/sessions/`](../../journal/sessions/). Chaque session expose son mandat dans son
> `plan.md` (`python3 tools/sessions.py --status`). **Une session écrit l'état à la fois** :
> le hook pre-commit refuse un fait sans ligne d'état ; une session arrêtée passe `État : en pause`.
>
> **Règle 11** : serveurs locaux arrêtés ; professeurs par l'**API DeepSeek** ; GPU à Drave.

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût, les deux usages de DeepSeek *(actif)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — mesurer l'agent (**DSH**) et le **professeur**, corriger la règle de la fenêtre pleine.
- **Plan** : coût.
- **Ambition** : le prix d'une tâche en deux lignes, et la nuit plus jamais « g
… [5678 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -60 reports/rapport-a2.6-branchement.md", "description": "Lire fiche A2.6 branchement"}`

  ```
# A2.6 — la règle des experts est branchée (trace sous opt-in) : 1,10 Go/jeton, 6,99 Go/s, 156,9 ms → VRAM

> **Ligne de roadmap** : A2.6 (les experts et la tête) · **Date** : 2026-11-19 · **Verdict** : ✅
> **branchée** — sous `DRAVE_PERTE_MAX` (l'opt-in du KV), la construction du moteur appelle la règle
> et imprime la trace sur le vrai 30B : `experts : 1.10 Go/jeton · 8 lecteurs · bande 6.99 Go/s ·
> 156.9 ms/jeton → VRAM (VRAM libre 14.57 Go, RAM libre 68.72 Go, budget 1000.0 ms)`. **Sans
> l'opt-in, aucune trace et le défaut ne bouge pas.** 146 tests, les cinq portes A2.6 vertes.
>
> **Dispositif** : `placement::octets_experts(total, n_expert, n_expert_used)` (arithmétique pure,
> testée) · `model::octets_experts_par_jeton(g, couches, n, n_used)` (somme des trois tenseurs
> `ffn_*_exps` par couche via `Gguf::octets_tensor`) · la trace au site de construction, après
> `libre_vram` · `qwen3-30b-a3b-Q4_K_M.gguf`, `--ppl --ctx 512 --limit 8`.

## Ce que le branchement fait, et ne fait pas

**Fait** : la règle **voit** le vrai modèle (le helper scanne les tenseurs d'experts du fichier),
**calcule** ce qu'un jeton lit (1,10 Go), **applique** la bande mesurée (6,99 Go/s à 8 lecteurs),
… [2676 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,50p' tools/pensee/banc.py && echo ==== && sed -n '1,40p' tools/pensee/jeux.py", "description": "Lire banc de pensée et jeux"}`

  ```
"""banc.py — le banc anytime : AUC, regret et budget du but, par problème et stratégie.

Pour chaque budget croissant, on relance le moteur **à froid** et on lit la meilleure qualité
**visitée** (le score des états du store). La courbe best-so-far donne :

  - l'**AUC** : la moyenne des meilleures qualités aux budgets (1 = parfait) ;
  - le **regret** : 1 − la meilleure qualité au budget maximal ;
  - le **budget du but** : le premier budget où la qualité atteint 1.

Le contrôle négatif est une stratégie **aléatoire** : même budget, AUC basse.

    python3 -m tools.pensee.banc --json reports/pensee-banc.json
"""
from __future__ import annotations

import argparse
import json
import random
import time
from dataclasses import dataclass, field

from .cruches import CRUCHES
from .moteur import AStar, BFS, Greedy, MCTSLite, Moteur, Proposition, Strategie
from .store import Budget
from .taquin import TAQUIN


class Random(Strategie):
    nom = "random"

    def __init__(self, graine: int = 0):
        self.rng = random.Random(graine)

    def choisir(self, store, probleme):
        return self.rng.choice(list(store.ouverts))

    def proposer(self, etat, probleme):
        ops = [n for n
… [1907 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -iE \"raisonn|séri|serie|chaine|multi-hop|multihop|hop\" | head -20; grep -rln \"raisonnement sériel\\|chaîne de consultation\\|multi-hop\\|multi-hop\\|série de\" tools/*.py | head -10", "description": "Chercher ba … [26 caractères tronqués]`

  ```
cca-raisonnement-3b.json
pensee-anaphore-chaines.json
pont-raisonnement-14b.json
pont-raisonnement-3b.json
pont-raisonnement-7b.json
pont-raisonnement-ar-3b.json
pont-raisonnement-de-3b.json
pont-raisonnement-es-3b.json
pont-raisonnement-l12-3b.json
pont-raisonnement-l24-3b.json
pont-raisonnement-taille-3b.json
raisonnement-b4-p800.json
raisonnement-b8-p1600.json
raisonnement-b8-p400.json
raisonnement-bilingue-3b.json
raisonnement-contrastif-3b.json
raisonnement-contrastif-fort-3b.json
raisonnement-contrastif-melange-3b.json
raisonnement-entrainement-3b.json
raisonnement-latent-3b.json
tools/pas_de_pensee.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/ | grep -iE \"raisonn|nhop|serie|chaine|logique|arith\" | head -20; head -30 tools/entrainer_raisonnement.py 2>/dev/null", "description": "Lister outils raisonnement"}`

  ```
cca_raisonnement.py
corpus_raisonnement_paires.py
corpus_raisonnement.py
courbe_chaine.py
pont_raisonnement.py
raisonnement_entrainement.py
raisonnement_latent.py
verifier_chaine_etat.py
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && head -40 tools/corpus_raisonnement.py && echo ==== && head -30 tools/raisonnement_entrainement.py", "description": "Lire corpus raisonnement"}`

  ```
#!/usr/bin/env python3
"""corpus_raisonnement.py — un corpus CONTRÔLÉ de raisonnement transitif, en français et en anglais.

POURQUOI ✓✓. La « tête bien faite » de l'étage 2 ne se mesure pas à la taille : elle se mesure à la **composition**
d'opérations. La plus simple est la **transitivité** : si A est devant B et B devant C, alors A est devant C. On
génère des chaînes d'ordres totaux, on mélange l'ordre des prémisses (le modèle doit composer, pas suivre la liste),
et on demande qui est devant tout le monde. Le même exemple existe en FR et en EN : le raisonnement doit être
**indépendant de la langue** ✓✓.

CE QUE LE CORPUS CONTIENT ✓✓ : pour chaque langue et chaque longueur (2 à 6 entités), des exemples **cohérents**
(ordre total, réponse = le maximum), des exemples **incohérents** (cycle, pas de maximum — contrôle) et des exemples
**sans relation** (paires indépendantes — contrôle) ; une graine de découpage entraînement/test par chaîne ✓✓.
"""
from __future__ import annotations
import argparse, json, pathlib, random

NOMS = ["Alice", "Bruno", "Chloé", "David", "Emma", "Farid", "Gina", "Hugo", "Inès", "Jules",
        "Karim", "Léa", "Marco", "Nina", "Omar", "Paula", "Quentin", "R
… [2790 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '40,120p' tools/corpus_raisonnement.py", "description": "Lire CLI corpus raisonnement"}`

  ```
return prompt(langue, premisses, t["question"], t["reponse"]), rng.choice(noms)
    # sans relation : paires indépendantes, réponse arbitraire
    premisses = []
    for i in range(0, len(noms) - 1, 2):
        premisses.append(f"{noms[i]} {t['devant']} {noms[i + 1]}.")
    rng.shuffle(premisses)
    return prompt(langue, premisses, t["question"], t["reponse"]), rng.choice(noms)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exemples", type=int, default=300, help="exemples par langue, longueur et condition")
    ap.add_argument("--sortie", default="data/raisonnement/transitif.json")
    a = ap.parse_args()
    rng = random.Random(1234)
    donnees = []
    for langue in ("fr", "en"):
        for longueur in (2, 3, 4, 5, 6):
            for condition in ("coherent", "cycle", "sans_relation"):
                if condition != "coherent" and longueur != 3:
                    continue  # les contrôles ne sont générés qu'à longueur 3
                for i in range(a.exemples):
                    noms = rng.sample(NOMS, longueur)
                    texte, reponse = exemple(langue, noms, condition, rng)
                    donnees.append({"langue": langue
… [537 caractères tronqués]
  ```

- **bash** `{"command": "cd /tmp && grep -oE 'href=\"[^\"]+\"' inkling.html | sort -u | grep -iE \"huggingface|tinker|model|connectionism|goodfire|ndif\" | head -20", "description": "Extraire les liens de l'article"}`

  ```
href="/blog/interaction-models/"
href="https://huggingface.co/thinkingmachines/Inkling-2-Mini"
href="https://huggingface.co/thinkingmachines/TML-d24-varloop-research"
href="https://ndif.us/"
href="https://tinker-docs.thinkingmachines.ai/tinker/"
href="https://tinker.thinkingmachines.ai/playground?utm_source=blog&amp;utm_campaign=inkling_2_mini_model_release"
href="https://www.goodfire.com/"
href="https://www.goodfire.com/research/interpreting-inkling-2-mini/"
href="/model-card/inkling-2-mini/"
href="/model-card/tml-d24-varloop-research/"
href="/tinker/"
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"sens est au milieu\\|mi-profondeur\\|couche 18\\|dernière couche s'effondre\" reports/rapport-pensee-sans-verbaliser.md docs/theorie/*.md | head -8", "description": "Vérifier la citation mi-profondeur"}`

  ```
reports/rapport-pensee-sans-verbaliser.md:31:la composition **est là** — retrieval **0,61** (hasard 0,5 %), **ordre 0,84** (hasard 25 %) à la **couche 18** ; le
reports/rapport-pensee-sans-verbaliser.md:32:pont est inutile (0,42) et la dernière couche s'effondre (0,09) : *le sens est au milieu, la langue à la fin*.
reports/rapport-pensee-sans-verbaliser.md:34:profondeur) contre 0,61 / 0,84 au 3 B (couche 18 sur 36) ; la fin s'effondre encore plus (0,125). *Le sens neutre
reports/rapport-pensee-sans-verbaliser.md:35:vit à mi-profondeur, et la composition est un levier de taille, pas un plafond.* **Mesure 87** : la courbe **plafonne** entre 7 et 14 B
reports/rapport-pensee-sans-verbaliser.md:205:**0,83** (pont) ; au **32 B** (nf4), 0,410 à la couche 18 (précoce) et **0,600/0,772** à la couche 32 (50 %). Mais
reports/rapport-pensee-sans-verbaliser.md:208:corrigées le même jour (la couche 18, puis la profondeur 50 %) : c'étaient des effets du **point de mesure**.
  ```

### 🤖 Assistant

⏵ Rédaction de la note de veille (≤250 lignes) dans `reports/`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "content": "# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer\n\n> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nou … [24340 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && awk 'END{print NR}' reports/rapport-inkling-2-mini.md", "description": "Compter les lignes"}`

  ```
310 reports/rapport-inkling-2-mini.md
310
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/verifier_liens.py 2>&1 | tail -20", "description": "Vérifier les liens"}`

  ```
✅ 5377 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ```

- **write** `{"content": "# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer\n\n> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure\n> faite ce matin est une **comptabilité** de lectures de poids (§ 2.2) … [24161 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && python3 tools/taille_documents.py 2>&1 | tail -6 && python3 tools/verifier_liens.py 2>&1 | tail -3", "description": "Contrôles lignes, budget, liens"}`

  ```
311 reports/rapport-inkling-2-mini.md
  avertissements :
     · 71 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 2 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
  ✅ 5377 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && awk '/^## /{if(s)print s\": \"NR-a; s=$0; a=NR} END{print s\": \"NR-a}' reports/rapport-inkling-2-mini.md", "description": "Compter les lignes par section"}`

  ```
## 1. Ce que dit l'article: 62
## 2. Ce qui résonne avec Drave: 124
## 3. Ce qui ne s'applique pas / les risques: 38
## 4. Recommandation — trois expériences, dans cet ordre: 45
## 5. Sources: 29
  ```

- **write** `{"content": "# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer\n\n> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure\n> faite ce matin est une **comptabilité** de lectures de poids (§ 2.2) … [23576 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && awk '/^## /{if(s)print s\": \"NR-a; s=$0; a=NR} END{print s\": \"NR-a}' reports/rapport-inkling-2-mini.md", "description": "Recompter les lignes"}`

  ```
302 reports/rapport-inkling-2-mini.md
## 1. Ce que dit l'article: 60
## 2. Ce qui résonne avec Drave: 123
## 3. Ce qui ne s'applique pas / les risques: 36
## 4. Recommandation — trois expériences, dans cet ordre: 43
## 5. Sources: 28
  ```

- **write** `{"content": "# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer\n\n> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure\n> faite ce matin est une **comptabilité** de lectures de poids (§ 2.2) … [22897 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md", "description": "Compter les lignes finales"}`

  ```
295 reports/rapport-inkling-2-mini.md
  ```

- **write** `{"content": "# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer\n\n> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure\n> faite ce matin est une **comptabilité** de lectures de poids (§ 2.2) … [22526 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
Updated file
</content>
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && grep -n \"^#\\|^###\" reports/rapport-inkling-2-mini.md", "description": "Repérer les sections"}`

  ```
291 reports/rapport-inkling-2-mini.md
1:# Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer
12:## 1. Ce que dit l'article
14:### 1.1 Le dispositif
28:### 1.2 Les claims, et ce qu'ils valent
67:## 2. Ce qui résonne avec Drave
69:### 2.1 Boucler le milieu avec une porte à zéro — la réponse à notre falaise · **N, B13**
93:### 2.2 Une boucle n'est pas de l'activité — il faut la compter et la tracer · **A2.6, A4**
122:### 2.3 Entraîner dans le format déployé — NVFP4 chez eux, `liste-h` chez nous · **A5, N**
142:### 2.4 Élaguer puis guérir par distillation — l'ingrédient manquant est le professeur · **A6, N2**
162:### 2.5 La boucle achète du sériel, pas des faits — le banc transitif existe déjà · **B13, N**
175:### 2.6 La variante à passes variables = notre sortie précoce · **N3.3, B13**
185:## 3. Ce qui ne s'applique pas / les risques
220:## 4. Recommandation — trois expériences, dans cet ordre
222:### 4.1 Comptabilité et trace des passes — **A2.6, A4** (le moins cher, et il conditionne le reste)
234:### 4.2 Boucle du milieu + porte à zéro — **N, B13** (le cœur du transfert)
246:### 4.3 Transitif natif 1 vs 3 passes — **B13, N
… [43 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 12}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
1: # Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer
2: 
3: > **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure
4: > faite ce matin est une **comptabilité** de lectures de poids (§ 2.2), rejouable en une seconde.
5: > **Lignes de roadmap** : **N** (le natif) et **B13** (le moteur de pensée) d'abord ; **A2.6/A4**,
6: > **A5/A6** et **N2** ensuite. **Date** : 2026-11-24.
7: > **Source** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/).
8: > **Ce qui pourrait rendre cette note fausse** : l'article est un **communiqué**, pas un rapport ;
9: > ses chiffres sont auto-déclarés, ses harnais varient d'un modèle à l'autre (il le dit), et aucune
10: > de ses expériences n'est reproduite ici. Les chiffres de Drave cités sont dans les fiches liées.
11: 
12: ## 1. Ce que dit l'article

(Showing lines 1-12 of 291. Use offset=13 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "old_string": "> **Note de veille, pas un résultat.** Aucun chiffre de qualité n'est nouveau ici ; la seule mesure\n> faite ce matin est une **comptabilité** de lectures de poids (§ 2.2), rejouable en  … [1229 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "offset": 26, "limit": 42}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
26: 
27: ### 1.2 Les claims, et ce qu'ils valent
28: 
29: - **« Boucler le milieu achète du calcul sériel »** — gain équivalent-calcul **1,51–1,91×** pour le
30:   milieu contre **1,24–1,36×** pour la fin, **27/28** évaluations ; le non-bouclé coûte **7,5 %**
31:   d'entraînement en moins mais **140 %** d'inférence en plus pour la même perte sur 512 k. Le choix
32:   du milieu recoupe Drave : *« le sens est au milieu, la langue à la fin »* (couche 18/36, dernière
33:   effondrée à 0,09 ; [fiche](rapport-pensee-sans-verbaliser.md), mesure 80).
34: - **« Une boucle n'ajoute pas de faits »** — l'article le dit : AA-Omniscience, SimpleQA, SimpleVQA,
35:   WorldVQA sont **invariants** au nombre de passes ; seuls multi-hop, long contexte et agentique
36:   simple progressent. C'est la limite la plus utile pour Drave (§ 3).
37: - **« Le no-CoT progresse »** — horizon sans CoT **16 s → 37 s** à 3 passes ; au-delà, plateau
38:   (5 passes : 42 s ; 10 : 40 s) ; N-Hop s'améliore jusqu'à **10** passes alors que le modèle n'a été
39:   entraîné qu'à **5**. *Pas d'accuracy N
… [2339 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "- **« Plus rapide », « laptop », « meilleur que tous les modèles ouverts < 100 B »** — le graphe de\n  vitesse est un **plafond théorique** à **614 Go/s**, poids **BF16**, lot 1, boucles … [1066 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 56, "offset": 66}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
66: ### 2.1 Boucler le milieu avec une porte à zéro — la réponse à notre falaise · **N, B13**
67: 
68: Drave a déjà mesuré la boucle et le résultat est une **falaise** : un bloc partagé entraîné sans
69: récurrence donne un contenu de **82,9 / 84,2 / 86,7** (t = 1/2/4, erreur relative, plus bas est
70: mieux) ; avec `--recurrence-max 2` l'itération devient **plate** (88,0 / 87,9 / 88,3) mais **le t = 1
71: perd ≈ 5–6 points** — « précis ou itérable », il n'y a pas de milieu ([§ 16–18](rapport-modele-drave.md)) ;
72: le cycle entraîné par LoRA sur Qwen2.5-0.5B fait 18,40 → 52,24 en 4 pas contre 18,40 à une passe
73: ([fiche](rapport-cycle-entraine.md)). Inkling change **quatre** choses : (a) on ne boucle que le
74: **milieu**, (b) prélude et bloc final restent à une passe, (c) les poids sont partagés **dans le
75: milieu seulement**, (d) une **porte** injecte le message du passage précédent et **bloque à zéro à
76: l'init** — le message est nul au départ, donc le pas 2 ne voit rien du pas 1, et le gain monte
77: pendant l'entraînement. Drave a testé (c) **seul**
… [3626 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Drave a déjà mesuré la boucle et le résultat est une **falaise** : un bloc partagé entraîné sans\nrécurrence donne un contenu de **82,9 / 84,2 / 86,7** (t = 1/2/4, erreur relative, plus  … [1649 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Deux lectures : (i) la **position ne change presque pas le coût** (3,731 vs 3,759), donc une\ndifférence de qualité n'est pas un artefact de coût ; (ii) le 30B bouclé lirait **20,1 %** d … [587 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 66, "offset": 114}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
114: 
115: ### 2.3 Entraîner dans le format déployé — NVFP4 chez eux, `liste-h` chez nous · **A5, N**
116: 
117: Les poids n'existent jamais dans une autre précision : pas de perte de conversion, et les 4 dernières
118: couches en 8 bits (précision **par profondeur**). Drave a mesuré le même principe au niveau des
119: listes : compresser **après coup** coûte **+0,6735 bpb (+18,6 %)** à 575 k, alors que la même
120: parcimonie **imposée à l'entraînement** coûte **+0,0054 bpb (+0,15 %)** et le fichier tombe à
121: **0,618 Mo (÷3,72)** ([fiche](rapport-drvm-listes.md)). À 11,3 M, `liste-h` est **sans perte
122: mesurable** et le fichier passe de **45,20 à 9,40 Mo (×4,81)** ; mais **10 % de FFN coûtent +0,2272
123: bpb (+10,8 %)** et le dense 4 bits reprend la main au-dessus de **~11 Mo**
124: ([fiche](rapport-natif-listes-12m.md)). Le claim transférable est **la boucle d'entraînement, pas le
125: nombre de bits** : « 4 bits natif » ≠ « 4 bits gratuits ».
126: 
127: **Expérience.** **Fausse quantification 4 bits par groupe** (QAT, STE) dans
128: [`tools/entrainer_
… [4286 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Les poids n'existent jamais dans une autre précision : pas de perte de conversion, et les 4 dernières\ncouches en 8 bits (précision **par profondeur**). Drave a mesuré le même principe a … [1401 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "mesuré que prune → réentraînement est le **pire** des trois supports à 11,3 M (+0,2439 bpb contre\n+0,2272 pour le préfixe imposé, +0,2826 pour le masque aléatoire) — mais **sans profess … [688 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "**Coût** : ≈ 3 min/bras à 575 k, ≈ 8 min à 11 M. **Falsification** : si le professeur ne change pas\nla pente, « guérir » est un mot pour « réentraîner ».", "old_string": "**Coût** : ≈ 3 … [249 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Le trou de l'article est aussi le nôtre : multi-hop et long contexte montent, les faits en livre fermé\nne bougent pas — et le goulot du natif Drave est **données/connaissances + composi … [1783 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Le gain sature après **3** passes et 10 passes ne s'effondrent pas (entraîné à ≤ 5). Drave a déjà la\ndécision au **jeton** : la sortie précoce gagne **24,05 %** de temps pour **−1,61**  … [1051 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && grep -n \"^## \" reports/rapport-inkling-2-mini.md", "description": "Compter après trims"}`

  ```
282 reports/rapport-inkling-2-mini.md
11:## 1. Ce que dit l'article
64:## 2. Ce qui résonne avec Drave
176:## 3. Ce qui ne s'applique pas / les risques
211:## 4. Recommandation — trois expériences, dans cet ordre
254:## 5. Sources
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "offset": 254}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
254: ## 5. Sources
255: 
256: - **L'article** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/),
257:   Thinking Machines Lab, 20/11/2026 ; poids
258:   [Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) et
259:   [TML-d24-varloop-research](https://huggingface.co/thinkingmachines/TML-d24-varloop-research) ;
260:   [model card](https://thinkingmachines.ai/model-card/inkling-2-mini/).
261: - **Docs lues** : [`AGENTS.md`](../AGENTS.md) · [`docs/theorie/vision.md`](../docs/theorie/vision.md) ·
262:   [`docs/pilotage/roadmap.md`](../docs/pilotage/roadmap.md) ·
263:   [`docs/methode/ressources.md`](../docs/methode/ressources.md) ·
264:   [`docs/theorie/modele-natif.md`](../docs/theorie/modele-natif.md) ·
265:   [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md) (lecture seule).
266: - **Fiches** : [`rapport-modele-drave.md`](rapport-modele-drave.md) (§ 16–18) ·
267:   [`rapport-cycle-entraine.md`](rapport-cycle-entraine.md) ·
268:   [`rapport-c2-recurrence.md`](rapport-c2-recurrence.md) ·
269:   [`rapport-
… [1043 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "## 5. Sources\n\n- **L'article** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/), Thinking Machines Lab, 20/11/2026 ; poids [Inkling-2-Mini](https://hugg … [3683 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md", "description": "Compter après sources compactes"}`

  ```
259 reports/rapport-inkling-2-mini.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 45, "offset": 210}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
210: 
211: ## 4. Recommandation — trois expériences, dans cet ordre
212: 
213: ### 4.1 Comptabilité et trace des passes — **A2.6, A4** (le moins cher, et il conditionne le reste)
214: 
215: - **Mesure** : Go de poids lus par jeton et ms/jeton, **avec** et **sans** boucle ; deux nombres,
216:   `actifs/passe` et `lus/jeton`. **Contrôle** : boucle sur la **dernière** moitié (même coût, autre
217:   position) et **zéro expert** (plancher non-expert) ; le contrôle qui compte est que le milieu et la
218:   fin **coûtent pareil**.
219: - **Fichier/commande** : `--boucle` dans
220:   [`tools/analyse_octets_par_jeton.py`](../tools/analyse_octets_par_jeton.py) ; `passe`/`boucles`
221:   dans la trace A2.6 et le DRVM ; `python3 tools/analyse_octets_par_jeton.py <30B> --boucle 12:36:3`.
222:   **Coût** : 1 s + ≈ 20 lignes. **Falsification** : si les deux nombres ne suffisent pas à décrire le
223:   coût, la boucle n'est pas encore une notion du moteur.
224: 
225: ### 4.2 Boucle du milieu + porte à zéro — **N, B13** (le cœur du transfert)
226: 
227: - **Mesure** : contenu 
… [2173 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "- **Mesure** : Go de poids lus par jeton et ms/jeton, **avec** et **sans** boucle ; deux nombres,\n  `actifs/passe` et `lus/jeton`. **Contrôle** : boucle sur la **dernière** moitié (même … [5249 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md", "description": "Compter"}`

  ```
245 reports/rapport-inkling-2-mini.md
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
1: # Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer
2: 
3: > **Note de veille, pas un résultat.** La seule mesure faite ce matin est une **comptabilité** de
4: > lectures de poids (§ 2.2), rejouable en une seconde ; les expériences sont **proposées**.
5: > **Lignes de roadmap** : **N** et **B13** d'abord ; **A2.6/A4**, **A5/A6** et **N2** ensuite.
6: > **Date** : 2026-11-24. **Source** : [Introducing Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/).
7: > **Ce qui pourrait rendre cette note fausse** : l'article est un **communiqué**, ses chiffres sont
8: > auto-déclarés, ses harnais varient (il le dit) et rien n'est reproduit ici ; les chiffres de Drave
9: > cités sont dans les fiches liées.
10: 
11: ## 1. Ce que dit l'article
12: 
13: ### 1.1 Le dispositif
14: 
15: | élément | valeur |
16: |---|---|
17: | architecture | transformer **bouclé**, **24 couches**, 4 blocs de 6 ; les **deux blocs du milieu** tournent **3×**, le premier et le dernier **1×** |
18: | applications | **48 app
… [4939 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 80, "offset": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
70: mieux) ; avec `--recurrence-max 2` l'itération devient **plate** (88,0 / 87,9 / 88,3) mais **le t = 1
71: perd ≈ 5–6 points** — « précis ou itérable », il n'y a pas de milieu ([§ 16–18](rapport-modele-drave.md)).
72: Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final
73: restent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une **porte**
74: injecte le message du passage précédent et **bloque à zéro à l'init** — le pas 2 ne voit rien du pas
75: 1, et le gain monte. Drave a testé (c) **seul** (`--partage`, toutes les couches), pas (a), (b) ni (d).
76: 
77: **Expérience.** `--boucle-milieu 2:4 --porte-message 0` dans
78: [`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) (à côté de `--recurrence-max`, l. 749) ;
79: `--couches 6 --dim 192 --experts 8 --partage --recurrence-max 3 --pas 2000` (4 bras) ; contenu avec
80: [`tools/iterer_bloc.py`](../tools/iterer_bloc.py) (`--iterations 1,2,4`), bpb avec
81: [`tools/bpb_natif.py`](../tools/bpb_natif.py). **Mesure** : contenu à t = 1
… [5670 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Le bus paie le calcul au prorata de l'**activité** (des faits, des listes valuées) ; une boucle est un\n**calendrier déterministe de lectures répétées**, sans zéro à sauter. Le harnais l … [1181 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "384 → 128 experts (**2/3**), les plus utilisés **par couche**, puis **1 T** de jetons distillés d'un\nplus gros modèle. Point que le post ne dit pas : à **8 experts actifs constants**, l … [981 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 20, "offset": 134}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
134: ### 2.4 Élaguer puis guérir par distillation — l'ingrédient manquant est le professeur · **A6, N2**
135: 
136: 384 → 128 experts (**2/3**), les plus utilisés **par couche**, puis **1 T** de jetons distillés d'un
137: plus gros modèle. Point que le post ne dit pas : à **8 experts actifs constants**, l'élagage ne
138: réduit **pas** les lectures par jeton (8 avant comme après) ; il réduit l'**empreinte**, donc le gain
139: de débit est un effet de **mémoire/cache**, pas d'activité. Drave a
140: mesuré que prune → réentraînement est le **pire** des trois supports à 11,3 M (+0,2439 bpb contre
141: +0,2272 pour le préfixe imposé, +0,2826 pour le masque aléatoire) — mais **sans professeur**
142: ([fiche](rapport-natif-listes-12m.md)). Or le trainer a déjà `--enseignant` et `--alpha-distill`, et
143: le natif 34 M est un MoE **8 experts, top-2** : le test ne demande **pas** le 30B local (8 → 3 garde
144: 2 actifs sur 3, 67 %, contre 8 sur 128 chez eux — échelle, pas mécanisme).
145: 
146: **Expérience.** `--elagage-experts 3` (sélection par usage) dans
147: [`too
… [650 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "réduit **pas** les lectures par jeton (8 avant comme après) ; il réduit l'**empreinte**, donc le gain\nde débit est un effet de **mémoire/cache**, pas d'activité. Drave a mesuré que prun … [372 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "mêmes jetons. **Coût** : ≈ 3 min/bras à 575 k, ≈ 8 min à 11 M. **Falsification** : si le professeur\nne change pas la pente, « guérir » est un mot pour « réentraîner ».", "old_string": " … [170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 70, "offset": 150}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
150: **contrôle** : prune + continuation sans professeur, prune **aléatoire** + professeur, pas de prune +
151: mêmes jetons. **Coût** : ≈ 3 min/bras à 575 k, ≈ 8 min à 11 M. **Falsification** : si le professeur
152: ne change pas la pente, « guérir » est un mot pour « réentraîner ».
153: 
154: ### 2.5 La boucle achète du sériel, pas des faits — le banc transitif existe déjà · **B13, N**
155: 
156: Le trou de l'article est aussi le nôtre : multi-hop et long contexte montent, les faits en livre fermé
157: ne bougent pas — et le goulot du natif Drave est **données/connaissances + composition**, pas la
158: profondeur sérielle. Mais la **mesure** est propre et pas chère :
159: [`tools/corpus_raisonnement.py`](../tools/corpus_raisonnement.py) génère des chaînes transitives
160: **2–6 entités**, FR/EN, avec **cycle** et **paires indépendantes** comme contrôles et un split 70/30.
161: Entraîner le natif avec **1** puis **3** passes médianes, mesurer l'exactitude par longueur de
162: chaîne. **Contrôle** : chaînes **vues** (mémorisation : doit être > hasard, sinon le 
… [5109 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "offset": 220}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
220: ### 4.2 Boucle du milieu + porte à zéro — **N, B13** (le cœur du transfert)
221: 
222: - **Mesure** : contenu à t = 1/2/4 (`iterer_bloc.py`) et bpb à t = 1/3 (`bpb_natif.py`) ; critère
223:   **t = 1 ≈ 82,9** *et* **t = 4 ≤ 82,9**. **Contrôle** : dernier bloc bouclé (même coût), porte
224:   **fixée à 1**, et les deux bras existants (82,9 / 88,4).
225: - **Fichier/commande** : `--boucle-milieu 2:4 --porte-message 0` dans [`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) (l. 749) ; `python3 tools/entrainer_moteur.py --couches 6 --dim 192 --experts 8 --partage --recurrence-max 3 --pas 2000 --sortie /tmp/e1.pt` puis `python3 tools/iterer_bloc.py --partage /tmp/e1.pt --iterations 1,2,4`. **Coût** : ≈ 8 min GPU pour 4 bras. **Falsification** : la pénalité de t = 1 reste → la falaise est le partage.
226: 
227: ### 4.3 Transitif natif 1 vs 3 passes — **B13, N** (l'arbitre de qualité)
228: 
229: - **Mesure** : exactitude par longueur de chaîne 2–6, à 1 et 3 passes médianes. **Contrôle** :
230:   chaînes **vues** (le banc marche-t-il ?), **cycles** (s'abs
… [2915 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && awk 'length($0)>200 {print NR\": \"length($0)}' reports/rapport-inkling-2-mini.md && echo --- && awk 'length($0)>0 {s+=length($0); n++} END {print \"lignes non vides\", n, \"chars\", s}' reports/rapport-inkling-2-mini.md", "descripti … [39 caractères tronqués]`

  ```
24: 220
218: 362
225: 459
232: 377
242: 380
243: 372
244: 794
245: 321
---
lignes non vides 209 chars 21222
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/verifier_liens.py 2>&1 | tail -3 && python3 tools/taille_documents.py 2>&1 | tail -6", "description": "Liens et budget"}`

  ```
✅ 5376 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  avertissements :
     · 70 fiche(s) > 300 lignes : lire le verdict + une section, jamais tout (plus longues : 888 l. rapport-modele-drave.md, 759 l. rapport-vision-qwen2vl.md, 754 l. rapport-frontieres-phrase.md, 730 l. rapport-partition-syntagmes.md, 662 l. rapport-fiabilite-produit.md)

  ❌ 2 violation(s) :
     · docs/README.md : 1022 mots > budget 1000 (T1)
     · docs/pilotage/roadmap.md : 9339 mots > budget 9000 (T1)
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "- **« Une boucle n'ajoute pas de faits »** — l'article le dit : AA-Omniscience, SimpleQA, SimpleVQA,\n  WorldVQA sont **invariants** au nombre de passes ; seuls multi-hop, long contexte  … [665 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Deux lectures : (i) la **position ne change presque pas le coût** (3,731 vs 3,759), donc une\ndifférence de qualité n'est pas un artefact de coût ; (ii) le 30B bouclé lirait **20,1 %** d … [668 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && python3 tools/verifier_liens.py 2>&1 | tail -2", "description": "Compter et vérifier les liens"}`

  ```
250 reports/rapport-inkling-2-mini.md
  ✅ 5376 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "- **Interprétabilité et ouverture** : le post annonce un accès (NDIF, Goodfire), pas un résultat ;\n  l'axe mécaniste de Drave est le **bus et le diff par couche**. Poids ouverts ≠ entra … [321 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "**En second rideau** : prune + guérir (2.4, **A6/N2**) et QAT 4 bits dès l'init (2.3, **A5/N**), qui\nréutilisent le trainer sans le 30B ; la sortie précoce (2.6) attend un modèle bouclé … [632 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md", "description": "Compter"}`

  ```
248 reports/rapport-inkling-2-mini.md
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "- **Limites déclarées** — pas le meilleur en chat multi-tours ni en instructions contraintes :\n  MultiChallenge **50,0 %**, ComplexConstraints **33,4 %**, « derrière Qwen3.8-27B » — mai … [427 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "  local (18,55 Go, deux cartes), pas la même machine. Et 2,2 T jetons de RL + 1 T de guérison + le\n  préentraînement de la « mainline » contre **34 M / 1,017 Go** épinglé chez Drave : l … [390 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && python3 tools/verifier_liens.py 2>&1 | tail -2 && git status --short | head -20", "description": "Contrôles finaux et état git"}`

  ```
248 reports/rapport-inkling-2-mini.md
  ✅ 5376 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code)
M  docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md
 M journal/sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md
 M journal/sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md
?? reports/listes-diag-recette.json
?? reports/rapport-inkling-2-mini.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -nE '\\b(le|la|les|de|des|du|un|une|et|à|en|que|qui|pour|sur|dans)\\s+\\1\\b' reports/rapport-inkling-2-mini.md | head; echo \"---titres\"; grep -c '^#' reports/rapport-inkling-2-mini.md; echo \"---tableaux\"; grep -c '^|' repor … [166 caractères tronqués]`

  ```
---titres
17
---tableaux
11
---doubles espaces
30:  milieu contre **1,24–1,36×** pour la fin, **27/28** évaluations ; le non-bouclé coûte **7,5 %**
31:  d'entraînement en moins mais **140 %** d'inférence en plus pour la même perte sur 512 k. Le choix
32:  du milieu recoupe Drave : *« le sens est au milieu, la langue à la fin »* (couche 18/36, dernière
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | grep -iE \"inkling|alert|❌|✅\" | head -20", "description": "Revue doc ciblée"}`

  ```
❌ 1 anomalie(s) :
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/revue_documentation.py 2>&1 | tail -12", "description": "Voir l'anomalie de revue"}`

  ```
revue de documentation · 850 fiche(s) · 1182 JSON · 133 doc(s) · 93 porte(s) · 8 chapitre(s)
  ❌ 1 anomalie(s) :
     · compteurs : en-cours.md dit 1181 JSON, le disque en a 1182
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "1, et le gain monte. Drave a testé le partage et la répétition **sur toutes les couches**\n(`--partage --recurrence-max`), pas (a), (b) ni (d).", "old_string": "1, et le gain monte. Drav … [80 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "limit": 12, "offset": 68}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md</path>
<type>file</type>
<content>
68: 
69: ### 2.1 Boucler le milieu avec une porte à zéro — la réponse à notre falaise · **N, B13**
70: 
71: Drave a déjà mesuré la boucle et le résultat est une **falaise** : un bloc partagé entraîné sans
72: récurrence donne un contenu de **82,9 / 84,2 / 86,7** (t = 1/2/4, erreur relative, plus bas est
73: mieux) ; avec `--recurrence-max 2` l'itération devient **plate** (88,0 / 87,9 / 88,3) mais **le t = 1
74: perd ≈ 5–6 points** — « précis ou itérable », il n'y a pas de milieu ([§ 16–18](rapport-modele-drave.md)).
75: Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final
76: restent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une **porte**
77: injecte le message du passage précédent et **bloque à zéro à l'init** — le pas 2 ne voit rien du pas
78: 1, et le gain monte. Drave a testé le partage et la répétition **sur toutes les couches**
79: (`--partage --recurrence-max`), pas (a), (b) ni (d).

(Showing lines 68-79 of 249. Use offset=80 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final\nrestent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une * … [707 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && sed -n '69,82p' reports/rapport-inkling-2-mini.md", "description": "Vérifier la ligne 2.1"}`

  ```
249 reports/rapport-inkling-2-mini.md
### 2.1 Boucler le milieu avec une porte à zéro — la réponse à notre falaise · **N, B13**

Drave a déjà mesuré la boucle et le résultat est une **falaise** : un bloc partagé entraîné sans
récurrence donne un contenu de **82,9 / 84,2 / 86,7** (t = 1/2/4, erreur relative, plus bas est
mieux) ; avec `--recurrence-max 2` l'itération devient **plate** (88,0 / 87,9 / 88,3) mais **le t = 1
perd ≈ 5–6 points** — « précis ou itérable », il n'y a pas de milieu ([§ 16–18](rapport-modele-drave.md)).
Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final
restent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une **porte**
injecte le message du passage précédent, **nul à l'init** (le pas 2 ne voit rien du pas 1), puis son
gain monte. Drave a testé le partage et la répétition **sur toutes les couches**
(`--partage --recurrence-max`), pas (a), (b) ni (d).

**Expérience.** `--boucle-milieu 2:4 --porte-message 0` dans
[`tools/entrainer_moteur.py`](../tools/entrainer_moteur.py) (à côté de `--recurrence-max`, l. 749) ;
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md", "new_string": "injecte le message du passage précédent, **nul à l'init** : chaque passe repart du prélude, donc les\ntrois passes sont identiques et le modèle vaut le non-bouclé ; le gain monte ensuite … [380 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-inkling-2-mini.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l reports/rapport-inkling-2-mini.md && sed -n '75,80p' reports/rapport-inkling-2-mini.md", "description": "Vérifier après edit mécanisme"}`

  ```
249 reports/rapport-inkling-2-mini.md
Inkling change **quatre** choses : (a) on ne boucle que le **milieu**, (b) prélude et bloc final
restent à une passe, (c) les poids sont partagés **dans le milieu seulement**, (d) une **porte**
injecte le message du passage précédent, **nul à l'init** : chaque passe repart du prélude, donc les
trois passes sont identiques et le modèle vaut le non-bouclé ; le gain monte ensuite. Drave a testé le
partage et la répétition **sur toutes les couches** (`--partage --recurrence-max`), pas (a), (b) ni (d).
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sha256sum reports/rapport-inkling-2-mini.md && git diff --no-index --stat /dev/null reports/rapport-inkling-2-mini.md; echo \"[diff exit $? — 1 attendu]\"", "description": "Empreinte et stat du fichier"}`

  ```
9c571f02d439cd49dfc5f4d749e1738b568d6eca7b72dd71de8715cab47ba143  reports/rapport-inkling-2-mini.md
 /dev/null => reports/rapport-inkling-2-mini.md | 249 +++++++++++++++++++++++++
 1 file changed, 249 insertions(+)
[diff exit 1 — 1 attendu]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && awk 'BEGIN{FS=\"|\"} /^\\|/ {print NR\": \"NF-2\" cellules\"}' reports/rapport-inkling-2-mini.md | head -12 && echo --- && git status --short reports/rapport-inkling-2-mini.md docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS … [54 caractères tronqués]`

  ```
15: 2 cellules
16: 2 cellules
17: 2 cellules
18: 2 cellules
19: 2 cellules
20: 2 cellules
21: 2 cellules
22: 2 cellules
23: 2 cellules
24: 2 cellules
25: 2 cellules
---
?? reports/rapport-inkling-2-mini.md
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short | head -15 && echo --- && git log --oneline -2", "description": "État git courant"}`

  ```
?? reports/listes-diag-recette.json
?? reports/rapport-inkling-2-mini.md
---
ceabf8c3 ÉTAT — L'EN-TÊTE PASSE AU 24/11 : DÉCODEUR RUST, LE 34 M TRANCHE À ~11 M, LA LOCALISATION DIT QUE L'ENTRÉE DU FFN PORTE L'EFFET
355498e3 CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DESSUS DE ~11 M) ; LA LOCALISATION MONTRE QUE L'ENTRÉE DU FFN PORTE L'EFFET (GATE+UP SEULS : 2,7726, MIEUX QUE LES TROIS) ET LE MIROIR À 6 000 PAS S'INVERSE (0,994 CONTRE 0,982 DE MOTS VALIDES)
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent et vérifications finales

- **send_message** `{"agent_id": "a9775987-49a7-4c03-82b1-375e8f0c5e03", "message": "Résultat — note de veille Inkling 2 Mini → Drave.\n\nFICHIER CRÉÉ : `reports/rapport-inkling-2-mini.md` (249 lignes, sha256 9c571f02…ba143), non committé, non staged. `git diff --no-index --stat /dev/null reports/rapport-inkling-2-mini … [3204 caractères tronqués]`

  ```
message delivered to agent a9775987-49a7-4c03-82b1-375e8f0c5e03
  ```

### 🤖 Assistant

⏵ Note livrée, vérifiée, et transmise au parent

## Diff

**Fichier neuf** : `reports/rapport-inkling-2-mini.md` — **249 lignes**, untracked (`??`), non committé.

```
$ git diff --no-index --stat /dev/null reports/rapport-inkling-2-mini.md
 /dev/null => reports/rapport-inkling-2-mini.md | 249 +++++++++++++++++
 1 file changed, 249 insertions(+)
```

Structure : §1 ce que dit l'article (dispositif + 11 claims vérifiés/critiqués) · §2 six idées avec
ligne A/B/N/R, mécanisme, plus petite expérience, mesure, contrôle, coût · §3 ce qui ne s'applique
pas/risques · §4 trois expériences prioritaires · §5 sources. Je n'ai touché ni `en-cours`, ni
`roadmap`, ni `AGENTS` ; aucun autre fichier modifié de mon fait, aucun commit, aucun gros
entraînement (la seule mesure est une arithmétique d'en-tête GGUF, < 1 s). Liens : 5 376 OK ;
budget : inchangé (les 2 violations `docs/README` et `roadmap` sont préexistantes).

## Résumé en 10 lignes

1. **Inkling 2 Mini** : 24 couches bouclées, milieu ×3 (48 applications), MoE 26,4 B / 3,4 B actifs /
   5,4 B lus par jeton, NVFP4 sur 20 couches + MXFP8 sur 4, ~20 Go, DeepSWE 48,2 %, Vals 46,5 %.
2. Le mécanisme gagnant n'est pas « boucler » : boucler **le milieu**, garder prélude/final à une
   passe, partager le milieu, et une **porte nulle à l'init** — chaque passe repart du prélude, donc
   les trois passes sont identiques au départ et **t = 1 vaut le non-bouclé**.
3. Drave a mesuré la **falaise** : 82,9 (sans récurrence) → 88,0/88,4 (`--recurrence-max 2/4`),
   « précis ou itérable » ; Inkling donne précisément le degré de liberté manquant.
4. La comptabilité de l'article est **cohérente** (5,4 = 2 × 2,7 ; 3,4 = 2,7 + 0,7), mais le tableau
   étiquette 5,4 comme « actifs » alors que c'est le **total lu par jeton** : convention à nommer.
5. Mesure du jour sur le 30B local : **2,095 Go/jeton** ; milieu ×3 = **3,731 Go (+78,1 %)**, dernière
   moitié ×3 = **3,759** (même coût), tout ×3 = **5,423** ; **20,1 %** des poids/jeton comme Inkling.
6. **NVFP4 natif = « entraîner dans le format »** : +18,6 % de bpb en post-hoc contre +0,15 % en
   imposé (`liste-h`) ; mais 10 % de FFN coûtent +10,8 % à 11,3 M, et le dense 4 bits gagne au-delà
   de ~11 Mo.
7. L'élagage 384 → 128 ne réduit **pas** les lectures/jeton (8 actifs constants), seulement
   l'empreinte : le « plus rapide » est un effet **mémoire/cache**, pas d'activité.
8. Le vrai ingrédient manquant de « pruning and healing » est le **professeur** (1 T jetons
   distillés) ; Drave a `--enseignant` et un petit MoE natif, donc le test est faisable sans le 30B.
9. Claims fragiles : **ComplexConstraints** contredit par le tableau (Qwen 30,1 < Inkling 33,4), la
   vitesse est un **plafond théorique BF16 614 Go/s**, et la monitorabilité « pas de réduction » est
   une conjonction de nuls (plancher, n = 184, sélection).
10. Ce qui ne s'applique pas : pas de **FP4 sur Turing SM 7.5**, 10³–10⁶ d'écart de jetons/calcul,
    boucle ≠ remède au goulot données/composition, et la **CoT n'est pas la trace de Drave**.

## Les 3 expériences et leurs contrôles négatifs

**1. Comptabilité + trace des passes — A2.6/A4** (le moins cher, il conditionne le reste)
- *Mesure* : Go de poids lus/jeton et ms/jeton, avec et sans boucle ; deux nombres seulement,
  `actifs/passe` et `lus/jeton`.
- *Contrôle négatif* : boucle sur la **dernière** moitié (même coût, autre position) et **zéro
  expert** (plancher non-expert) — le milieu et la fin doivent **coûter pareil**.
- *Commande* : `--boucle 12:36:3` dans `tools/analyse_octets_par_jeton.py`, puis `--boucle 24:48:3`
  et `--experts-par-jeton 0` ; `passe`/`boucles` dans la trace A2.6 et le DRVM. *Coût* : 1 s + ~20 lignes.

**2. Boucle du milieu + porte à zéro — N/B13** (le cœur du transfert)
- *Mesure* : contenu à t = 1/2/4 (`iterer_bloc.py`) et bpb à t = 1/3 (`bpb_natif.py`) ; critère
  **t = 1 ≈ 82,9** *et* **t = 4 ≤ 82,9**.
- *Contrôle négatif* : boucle sur le **dernier** bloc (`--boucle-milieu 4:6`) et porte **fixée à 1**
  (`--porte-message 1`), plus les deux bras existants (82,9 sans récurrence / 88,4 avec).
- *Commande* : `--boucle-milieu 2:4 --porte-message 0` dans `tools/entrainer_moteur.py` (l. 749) ;
  `--couches 6 --dim 192 --experts 8 --partage --recurrence-max 3 --pas 2000` (4 bras). *Coût* : ~8 min GPU.

**3. Transitif natif 1 vs 3 passes — B13/N** (l'arbitre de qualité)
- *Mesure* : exactitude par longueur de chaîne 2–6, à 1 et 3 passes médianes.
- *Contrôle négatif* : chaînes **vues** (le banc marche-t-il ?), **cycles** (doit s'abstenir),
  **paires indépendantes** (réponse arbitraire) ; le contrôle décisif est le bras **mémorisé** — s'il
  est à 0, le banc est cassé, pas la boucle.
- *Commande* : `python3 tools/corpus_raisonnement.py --exemples 300 --sortie /tmp/transitif.json`,
  conversion en texte, `tools/entrainer_moteur.py --corpus …` ; `tools/evaluer_transitif.py`
  (à ajouter, ~60 lignes). *Coût* : ~6 min GPU.

**Second rideau** : prune + guérir par professeur (A6/N2) et QAT 4 bits dès l'init (A5/N) ; la sortie
précoce (N3.3) attend un modèle bouclé qui vaille la peine d'être écourté. Détail complet, coûts et
falsifications dans `reports/rapport-inkling-2-mini.md`.

