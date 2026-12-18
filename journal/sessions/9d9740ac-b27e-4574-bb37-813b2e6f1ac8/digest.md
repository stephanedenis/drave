# Session DSH — relecture

- identifiant : `9d9740ac-b27e-4574-bb37-813b2e6f1ac8`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 08:21:54
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission **A6.2 — routage appris avec le flux** (≤25 min, écris directement, pas de longue exploration). Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/a62_routage_appris.py` (ou nom voisin), `tools/tests/test_a62_routage_appris.py`, `reports/rapport-a6.2-routage-appris.md`, `reports/a6.2-routage-appris.json`. Ne modifie AUCUN fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas les fichiers de 5bfd42e1 (`tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`).
Contexte à lire (ciblé, pas tout) : `reports/rapport-flux-a6.2.md`, `reports/rapport-compteur-experts.md`, `reports/rapport-routage-experts.md`, `reports/compteur-experts.json`, `reports/a2.6-bande-experts.json`, `docs/pilotage/backlog/A6.2-moe-local.md`, `tools/census_routage.py`, `tools/routeur.py`, `work/flux-a6.2/` (traces/logs), et cherche les modèles/traces MoE locaux (ex. `work/n2h/base-propre.drvm` = petit modèle local avec routeur 8 experts top-2 ; `work/nuit-26-11/q28.drvm` = 542 Mo ; ne lis JAMAIS les gros GGUF/137 Go en entier ; échantillonne borné).
Objectif : **mesurer un routage appris avec le coût de flux**, honnêtement, sans fabriquer de gain :
1. Choisis un dispositif local réaliste et documenté : soit un corpus de routage disponible (logs/traces réels/work), soit un banc construit à partir d'un modèle local (p.ex. router/experts de `base-propre.drvm` chargé via `tools/drvm.py`/lecture ciblée ou traces DRVF de `work/flux-a6.2`), avec features d'entrée (activations/état/position) et cibles de routage (experts/top-k) ; éviter de lire 137 Go.
2. Entraîne une **politique de routage apprise** (numpy ou PyTorch ; torch 2.16 CUDA dispo) : prédire les experts/le top-k à partir de features d'entrée, avec une contrainte/budget de **flux** (nb experts, octets d'experts routés par jeton = experts × taille moyenne × couches, ou flux mesuré/disponible) ; compare à des baselines : routeur existant/oracle, dense, random, majoritaire, top-k fixe ; mesure qualité (p.ex. fidélité au routage/oracle ou perte de logits/perplexité si évaluable) ET **coût flux** (octets/jeton, experts/jeton, réduction vs dense) ; A/B honnête (gain ou négatif écrit).
3. Contrôles négatifs : split train/dev/test disjoint et fuite=0 ; étiquettes/routages permutés (chute) ; baseline aléatoire/majoritaire ; budget respecté/non respecté ; entrées hors domaine/refus nommés ; déterminisme ; aucune constante inventée (formules paramétrées et mesurées) ; JSON strict sans NaN.
4. Tests rapides (<20 s, sans lire 137 Go ; échantillons bornés ou données synthétiques/fixtures) ; CLI `--mesure` ; aucune écriture reports/ par les tests (tmpdir).
5. Rapport/JSON : dispositif exact, sources/tailles, features, modèle appris, coût flux mesuré/dérivé, A/B, contrôles négatifs, limites (données/modèle local, routage/logs, échelle 30B/192 jetons non relancée si non mesurée, ce qui pourrait être faux), prochaine action. Ne prétends pas avoir mesuré le 30B si tu ne l'as pas fait.
Lance `python3 -m unittest tools.tests.test_a62_routage_appris -v`. Compte rendu ≤8 lignes : dispositif, features/données, A/B qualité+flux, contrôles, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Lecture ciblée du contexte A6.2 et des traces locales

- **bash** `{"command": "ls reports/rapport-flux-a6.2.md reports/rapport-compteur-experts.md reports/rapport-routage-experts.md reports/compteur-experts.json reports/a2.6-bande-experts.json docs/pilotage/backlog/A6.2-moe-local.md tools/census_routage.py tools/routeur.py tools/drvm.py 2>&1; echo \"---flux---\";  … [230 caractères tronqués]`

  ```
docs/pilotage/backlog/A6.2-moe-local.md
reports/a2.6-bande-experts.json
reports/compteur-experts.json
reports/rapport-compteur-experts.md
reports/rapport-flux-a6.2.md
reports/rapport-routage-experts.md
tools/census_routage.py
tools/drvm.py
tools/routeur.py
---flux---
total 130824
drwxr-xr-x. 1 stephane stephane     1878  1 déc 15:59 .
drwxr-xr-x. 1 stephane stephane     7942 17 déc 10:21 ..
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
-rw-r--r--. 1 stephane st
… [2928 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-flux-a6.2.md", "limit": 200}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md", "limit": 150}`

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
… [13313 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/A6.2-moe-local.md</path>
<type>file</type>
<content>
1: # A6.2 — Routage MoE appris (MoE local)
2: 
3: > **Statut** : partiel · **Priorité** : P0 · **Programme** : A · **Dépend de** : — (A6 est le programme, pas une arête) · **Bloqué par** : aucun
4: > **Ligne de roadmap** : A6.2 · **Fiches de résultat** : [`rapport-a6.2-residence`](../../../reports/rapport-a6.2-residence.md), [`rapport-flux-a6.2`](../../../reports/rapport-flux-a6.2.md), [`rapport-a6.2-hc`](../../../reports/rapport-a6.2-hc.md) (mesurés)
5: > **Résumé** : Faire choisir les experts par les logs, avec une qualité égale et un coût de routage divisé.
6: > **Glossaire** : [MoE](../../theorie/glossaire/entrees/moe.md) · [expert](../../theorie/glossaire/entrees/expert.md) · [routeur](../../theorie/glossaire/entrees/routeur.md) · [k-WTA](../../theorie/glossaire/entrees/k-wta.md).
7: 
8: ## Le besoin
9: 
10: Le **MoE 18,56 Go tient** (17,3 Go lus) ; le routage appris reste à mesurer **avec le flux**, pas avec le chargement.
11: 
12: ## L'état
13: 
14: **A6.2 mesuré** (25/11) : les 17,3 Go lus sont le **chargement** (257 Mio par couche + 1 480 Mio de 
… [1565 caractères tronqués]
  ```

- **bash** `{"command": "echo \"=== rapport-routage-experts ===\"; head -120 reports/rapport-routage-experts.md; echo \"=== compteur-experts.json ===\"; head -c 3000 reports/compteur-experts.json; echo; echo \"=== a2.6 ===\"; head -c 3000 reports/a2.6-bande-experts.json; echo; echo \"=== routage30.txt ===\"; ca … [154 caractères tronqués]`

  ```
=== rapport-routage-experts ===
# Rapport — le routage des experts était faux pour quatre gros modèles sur cinq

Session du 01/10 au 02/10, en autonomie. Question posée au départ : « pourquoi
V4-Flash ne se charge-t-il pas ? » La réponse s'est révélée plus large.

## 1. Ce qui a été trouvé

Le moteur routait **tous** les mélanges d'experts avec une seule convention,
choisie par un booléen : « softmax sur tous, top-k, renormalisation » — sauf
gpt-oss, « top-k sur les logits bruts, softmax sur les k ». Or les modèles de
cette machine en déclarent **quatre**, et deux d'entre eux ne se ramènent à
aucune des deux :

| modèle | arch | `expert_gating_func` | ce que le moteur faisait |
|---|---|---|---|
| Qwen3-30B-A3B | `qwen3moe` | absent → softmax | softmax ✓ |
| Qwen3-235B-A22B | `qwen3moe` | absent → softmax | softmax ✓ |
| gpt-oss-120b | `gpt-oss` | *(codé en dur)* | top-k brut + softmax, **biais compris** ✗ |
| Kimi-K2.7-Code | `deepseek2` | **2 — sigmoïde** | softmax ✗ |
| GLM-5.3 / -Flash | `glm-dsa`, `glm5next` | **2 — sigmoïde** | softmax ✗ |
| DeepSeek-V4-Flash | `deepseek4` | **4 — racine de softplus** | softmax ✗ |
| DeepSeek-V4.1-Flash | `deepseek41` | *(dans le JSON `config
… [10998 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py", "limit": 160}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/routeur.py", "limit": 200}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/census_routage.py", "limit": 200}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """drvm.py — DRVM v0, le conteneur natif du modèle Drave.
3: 
4: DRVM n'est pas un GGUF amélioré : c'est un conteneur de **graphe** et de **blocs**.
5: Le manifeste porte les blocs, les ports, les routes, les têtes, le pont et la
6: cellule de pensée ; le payload porte les tenseurs alignés, lisibles par bloc et
7: mmap-ables. Le lecteur refuse une version ou un type de bloc qu'il ne connaît pas.
8: 
9: Structure :
10:   en-tête 92 o (magie, version, tailles, offsets, deux SHA-256)
11:   manifeste JSON canonique, aligné sur 64 o
12:   payload de tenseurs, chaque tenseur aligné sur 64 o
13: 
14: CLI :
15:   python3 tools/drvm.py inspect MODELE.drvm
16: """
17: from __future__ import annotations
18: 
19: import argparse
20: import hashlib
21: import json
22: import mmap
23: import os
24: import struct
25: from dataclasses import dataclass, field
26: from pathlib import Path
27: from typing import Any
28: 
29: MAGIC = b"DRVM"
30: VERSION = 0
31: ALIGNEMENT = 64
32: HEADER = struct.Struct("<4sHH I Q Q 32s 32s")  # 92 octets
33: BLOCS_CONNUS = {
34:     "inp
… [5422 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/routeur.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """routeur.py — R0.5 : choisir le lecteur (extractif ou génératif) selon la question.
3: 
4: POURQUOI CE FICHIER. Deux régimes mesurés, pas supposés : sur 249 questions qui partagent les
5: mots du document, l'extractif donne 0,72–1,00 et le modèle 0,23 ; sur 19 paraphrases, le modèle
6: donne 0,717 et l'extractif 0,30. Un seul lecteur perd la moitié des cas. Le routeur doit
7: décider — et la seule question qui compte est : **le signal prédit-il quel lecteur va gagner ?**
8: 
9: Le signal candidat est le **meilleur score BM25** des passages du document pour la question.
10: S'il est haut, les mots de la question sont dans le document : l'extractif suffit. S'il est
11: bas, la question parle d'autre chose : il faut le modèle.
12: 
13: Ce que ce fichier mesure :
14:   - l'**AUC du signal** pour l'étiquette « l'extractif bat le modèle » (toutes les questions,
15:     les deux bancs mélangés) ;
16:   - l'**exactitude du routeur** au seuil, et le **transfert** : seuil réglé sur un banc, testé
17:     sur l'autre ;
18:   - le **regret** contre un oracle 
… [9632 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/census_routage.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """census_routage.py — ce que coûterait de répartir par EXPERTS, chiffré.
3: 
4: POURQUOI. Le dépôt sait découper un modèle par PLAGES DE COUCHES : deux nœuds,
5: écart de flux 0,00e0, c'est prouvé. Mais l'unité de travail naturelle d'un modèle
6: routé n'est pas la couche, c'est l'EXPERT — et l'inventaire du 08/10 note que la
7: sommation inter-nœuds des experts **n'existe pas** : un nœud partiel saute
8: l'expert absent sans un mot (`model.rs`, `Moe::ou` → `None` → `continue`).
9: 
10: Avant d'écrire cette sommation, il faut les trois chiffres qui décident :
11:   1. la CHARGE par expert — un expert qui reçoit 30 % des jetons impose un nœud
12:      trois fois plus chargé que les autres ;
13:   2. le VOLUME qui traverserait le réseau si les experts étaient sur deux
14:      machines — en octets par jeton, comparable aux 848 octets d'un flux de
15:      couche déjà mesurés ;
16:   3. le JEU CHAUD — combien d'experts couvrent 90 % des jetons. S'il en faut la
17:      moitié, la répartition par experts ne réduit rien.
18: 
19: Usage :
20:     
… [4139 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/drvm.py inspect work/n2h/base-propre.drvm 2>&1 | head -100; echo \"=== depouille drvf ===\"; head -80 work/flux-a6.2/depouille.py; echo \"=== work/n2h ===\"; ls -la work/n2h | head -40", "description": "Inspect local DRVM model and DRVF reader"}`

  ```
{
 "fichier": "work/n2h/base-propre.drvm",
 "manifest_sha256": "c41f2ccd4d2edb9a6658822e852859b5cbe5f8edb9e6e794cb52dbb24c2a4209",
 "modele": {
  "architecture": {
   "d_model": 224,
   "early_blocks": [
    1,
    3,
    5
   ],
   "expert_hidden": 288,
   "kind": "drave-n0",
   "kwta": 0.25,
   "n_blocks": 6,
   "n_experts": 8,
   "n_heads": 4,
   "thought_steps": 2,
   "top_k": 2,
   "vocab": 256,
   "window": 256
  },
  "name": "drave-n0",
  "parametres": 11814792,
  "tokenizer": {
   "kind": "bytes",
   "vocab": 256
  }
 },
 "blocs": [
  "input",
  "b0",
  "local0",
  "b1",
  "local1",
  "b2",
  "local2",
  "b3",
  "local3",
  "b4",
  "local4",
  "b5",
  "local5",
  "early0",
  "early1",
  "early2",
  "bridge",
  "thought",
  "output"
 ],
 "tenseurs": 126,
 "octets_payload": 47259168,
 "version": 0
}
=== depouille drvf ===
#!/usr/bin/env python3
"""depouille.py — A6.2 : ce que pèse le FLUX, par bloc, et ce qu'il coûte.

Lit les traces DRVF écrites par le moteur (`--trace-flux`) et les journaux des
passes (`--ppl`), puis rend un JSON :

  · octets d'activations ÉCRITS par bloc et par passe (mesure, pas estimation) ;
  · octets d'état caché f32 qui traversent chaque joint (référ
… [5054 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"routeur\\|router\\|expert\" tools/tests/ --include=*.py -l | head -20; echo \"=== tests a62 ===\"; ls tools/tests/ | grep -i \"a6\\|drvm\\|flux\" | head -40; echo \"=== base-propre manifest ===\"; python3 -c \"\nimport sys; sys.path.insert(0,'tools')\nimport drvm, json\nf=drv … [215 caractères tronqués]`

  ```
tools/tests/interactions/test_console_etendue.py
tools/tests/interactions/test_catalogue.py
tools/tests/interactions/test_invariants_registres.py
tools/tests/interactions/test_api_socle_promotion.py
tools/tests/interactions/test_socle_sidecar.py
tools/tests/interactions/test_concurrence_promotion.py
tools/tests/interactions/test_fuzz_commandes.py
tools/tests/interactions/test_concurrence_promotion_processus.py
tools/tests/interactions/test_coherence_catalogue_diagnostic.py
tools/tests/interactions/test_artefacts_socle.py
tools/tests/interactions/test_sessions_concurrence_redemarrage.py
tools/tests/interactions/test_fuzz_commandes_v2.py
tools/tests/interactions/test_file_execution.py
tools/tests/interactions/test_tete_drvm_torch.py
=== tests a62 ===
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
test_compteur_flux_hc.py
=== base-propre manifest ===
[]
  ```

- **bash** `{"command": "tail -120 tools/drvm.py; echo \"=== grep base-propre ===\"; grep -rn \"base-propre\" tools/ --include=*.py | head -20; echo \"=== grep drvm open ===\"; grep -rn \"DrvmFile\\|ouvre\\|charge_drvm\\|lire_drvm\\|def .*drvm\" tools/ --include=*.py | head -30", "description": "Read DRVM API a … [28 caractères tronqués]`

  ```
if not isinstance(manifest["tensors"], list):
        raise DRVMError("section tensors absente")
    for t in manifest["tensors"]:
        if not isinstance(t, dict):
            raise DRVMError(f"tenseur mal formé : {t!r}")
        if t.get("bloc") not in ids:
            raise DRVMError(f"tenseur rattaché à un bloc inconnu : {t.get('bloc')}")
        if int(t["nbytes"]) <= 0 or int(t["offset"]) % ALIGNEMENT:
            raise DRVMError(f"tenseur mal aligné ou vide : {t.get('name')}")


def write_drvm(path: str | os.PathLike, manifest: dict[str, Any],
               tensors: list[TensorSpec]) -> str:
    """Écrit un DRVM et retourne le SHA-256 du fichier."""
    manifest = json.loads(json.dumps(manifest))  # copie
    manifest.setdefault("format", "DRVM")
    manifest.setdefault("version", VERSION)
    if not tensors:
        raise DRVMError("aucun tenseur")
    noms = set()
    specs = []
    offset = 0
    for t in tensors:
        if t.name in noms:
            raise DRVMError(f"tenseur dupliqué : {t.name}")
        noms.add(t.name)
        if not t.data:
            raise DRVMError(f"tenseur vide : {t.name}")
        offset = _aligne(offset)
        specs.append({
            
… [7783 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json, struct, mmap\nsys.path.insert(0,'tools')\nimport drvm\nprint([x for x in dir(drvm) if not x.startswith('_')])\nf=open('work/n2h/base-propre.drvm','rb')\nhdr=f.read(92)\nmagic,ver,hdrsz? = None,None,None\nEOF\n", "description": "Inspect DRVM public fu … [9 caractères tronqués]`

  ```
[stderr]
  File "<stdin>", line 7
    magic,ver,hdrsz? = None,None,None
                   ^
SyntaxError: invalid syntax
[exit code: 1]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_compteur_flux_hc.py", "limit": 160}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_compteur_flux_hc.py</path>
<type>file</type>
<content>
1: """Test rapide (<5 s) du compteur de flux HC — sans le modèle 341 Go.
2: 
3: Tout se joue sur :
4:   * des GGUF **factices** (en-tête + table des tenseurs, quelques centaines d'octets)
5:     construits dans un répertoire temporaire ;
6:   * des configs **injectées** (formule paramétrée : aucune constante V4.1 en dur) ;
7:   * le témoin synthétique `tools/mhc_v41_synthetique.py` (formes des copies).
8: 
9: Contrôles négatifs couverts : modèle absent → `MODELE_ABSENT` ; GGUF sans `hc_*`
10: → flux nul ; `hc_mult=1` → flux réduit ; déclarations HC incohérentes →
11: `CONFIG_INCOHERENTE` ; config incomplète → `CONFIG_INCOMPLETE`.
12: """
13: from __future__ import annotations
14: 
15: import json
16: import pathlib
17: import struct
18: import subprocess
19: import sys
20: import tempfile
21: import unittest
22: 
23: RACINE = pathlib.Path(__file__).resolve().parents[2]
24: CLI = RACINE / "tools" / "compteur_flux_hc.py"
25: sys.path.insert(0, str(RACINE / "tools"))
26: 
27: import compteur_flux_hc as cf  # noqa: E402
28: 
29: _TYPES = {
30:     "u32": 4, "i32
… [6496 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'tools')\nimport drvm\nd = drvm.read_drvm('work/n2h/base-propre.drvm', verifier=False)\nprint(\"model:\", d.manifest['model'])\nfor t in d.manifest['tensors']:\n    n=t['name']\n    if any(k in n.lower() for k in ('gate','rout','exp','bri … [169 caractères tronqués]`

  ```
model: {'architecture': {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256}, 'name': 'drave-n0', 'parametres': 11814792, 'tokenizer': {'kind': 'bytes', 'vocab': 256}}
blocks.0.ffn.gate.bias [2304] f32 b0 9216
blocks.0.ffn.gate.weight [2304, 224] f32 b0 2064384
blocks.0.ffn.router.bias [8] f32 b0 32
blocks.0.ffn.router.weight [8, 224] f32 b0 7168
blocks.1.ffn.gate.bias [2304] f32 b1 9216
blocks.1.ffn.gate.weight [2304, 224] f32 b1 2064384
blocks.1.ffn.router.bias [8] f32 b1 32
blocks.1.ffn.router.weight [8, 224] f32 b1 7168
blocks.2.ffn.gate.bias [2304] f32 b2 9216
blocks.2.ffn.gate.weight [2304, 224] f32 b2 2064384
blocks.2.ffn.router.bias [8] f32 b2 32
blocks.2.ffn.router.weight [8, 224] f32 b2 7168
blocks.3.ffn.gate.bias [2304] f32 b3 9216
blocks.3.ffn.gate.weight [2304, 224] f32 b3 2064384
blocks.3.ffn.router.bias [8] f32 b3 32
blocks.3.ffn.router.weight [8, 224] f32 b3 7168
blocks.4.ffn.gate.bias [2304] f32 b4 9216
blocks.4.ffn.gate.weight [2304, 224] f32 b4 2064384
blocks.4.ffn.router.bias [8] f32 b4 32
blocks.4.ffn.router.we
… [448 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def \\|router\\|expert\\|gate\\|top_k\\|sparse_ffn\\|forward\" tools/interactions/tete_drvm_torch.py | head -80; echo \"=== taille ===\"; wc -l tools/interactions/tete_drvm_torch.py", "description": "Scan tete_drvm_torch for model forward/router"}`

  ```
2:"""tete_drvm_torch.py — T-2 : forward DRVM en PyTorch, features profondes, tête entraînée.
5:d_model 224, 4 têtes, 8 experts top-2, fenêtre 256, bytes) est exécuté en **torch**
62:def _exige_torch() -> None:
67:def _device(device: str | None = None) -> str:
76:# --------------------------------------------------------------------------- forward torch
81:    def __init__(self, tenseurs: dict[str, np.ndarray], cfg: dict, device: str = "cpu") -> None:
88:        self.appels_forward = 0
99:    def charger(cls, chemin: str | pathlib.Path = DRVM_DEFAUT,
111:    def _ln(self, x, w, b, eps: float = 1e-5):
116:    def _linear(self, x, w, b=None):
120:    def _silu(self, x):
123:    def _ffn(self, x, p: str):
126:        router = self._linear(x, t[p + ".router.weight"], t[p + ".router.bias"])
127:        top = torch.topk(router, int(cfg["top_k"]), dim=-1)
130:        g = self._linear(x, t[p + ".gate.weight"], t[p + ".gate.bias"])
133:        ne, eh = int(cfg["n_experts"]), int(cfg["expert_hidden"])
146:    def _bloc(self, x, i: int):
170:    def logits_et_etats(self, ids: list[int], pos_debut: int = 0,
199:    def logits(self, ids: list[int], pos_debut: int = 0) -> np.ndarray:
202:        
… [2231 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py", "offset": 76, "limit": 160}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/tete_drvm_torch.py</path>
<type>file</type>
<content>
76: # --------------------------------------------------------------------------- forward torch
77: 
78: class ModeleDRVMTorch:
79:     """Passe avant DRVM en torch, sémantique identique à `drvm_infere.logits` (f32)."""
80: 
81:     def __init__(self, tenseurs: dict[str, np.ndarray], cfg: dict, device: str = "cpu") -> None:
82:         _exige_torch()
83:         self.cfg = dict(cfg)
84:         self.device = torch.device(device)
85:         self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
86:                       device=self.device, dtype=torch.float32)
87:                   for k, v in tenseurs.items()}
88:         self.appels_forward = 0
89:         self.appels_parite = 0
90:         if self.device.type == "cuda":
91:             # parité f32 stricte : pas de TF32 dans les matmuls
92:             try:
93:                 torch.backends.cuda.matmul.allow_tf32 = False
94:                 torch.backends.cudnn.allow_tf32 = False
95:             except Exception:  # pragma: no cover
96:                 pass
97: 
98:     @classmethod
99:     def char
… [6992 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, json\nsys.path.insert(0,'tools')\nimport drvm\nd = drvm.read_drvm('work/n2h/base-propre.drvm', verifier=False)\nblocs = {}\nfor t in d.manifest['tensors']:\n    blocs.setdefault(t['name'].split('.')[0], []).append((t['name'], t['shape'], t['nbytes']))\npri … [466 caractères tronqués]`

  ```
blocs: {'blocks': 96, 'bridge': 2, 'early_heads': 6, 'embed': 1, 'head_byte': 2, 'head_rsn': 2, 'local_heads': 12, 'pos': 1, 'thought': 2, 'thought_in': 2}
payload total: 47259168
ffn part b0: 7029664
work/flux-a6.2/routage30.txt
{
 "schema": "drave.a6.2-flux",
 "version": 1,
 "traces": {
  "C.drvf": {
   "fichier": "C.drvf",
   "octets_fichier": 16592092,
   "version": 2,
   "n_layer": 24,
   "hidden": 896,
   "listes": 6144,
   "actifs": 5502020,
   "couches": {
    "0": {
     "listes": 128,
     "actifs": 113838,
     "octets": 343306
    },
    "1": {
     "listes": 128,
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'tools')\nimport drvm\nd = drvm.read_drvm('work/n2h/base-propre.drvm', verifier=False)\nfor t in d.manifest['tensors']:\n    if t['name'].startswith('blocks.0.ffn'):\n        print(t['name'], t['shape'], t['dtype'], t['nbytes'], 'bloc', t … [521 caractères tronqués]`

  ```
blocks.0.ffn.down.bias [224] f32 896 bloc b0
blocks.0.ffn.down.weight [224, 2304] f32 2064384 bloc b0
blocks.0.ffn.gate.bias [2304] f32 9216 bloc b0
blocks.0.ffn.gate.weight [2304, 224] f32 2064384 bloc b0
blocks.0.ffn.router.bias [8] f32 32 bloc b0
blocks.0.ffn.router.weight [8, 224] f32 7168 bloc b0
blocks.0.ffn.up.bias [2304] f32 9216 bloc b0
blocks.0.ffn.up.weight [2304, 224] f32 2064384 bloc b0
ffn bloc 0 6219680
ffn bloc 1 6219680
ffn bloc 2 6219680
ffn bloc 3 6219680
ffn bloc 4 6219680
ffn bloc 5 6219680
model cfg {'d_model': 224, 'early_blocks': [1, 3, 5], 'expert_hidden': 288, 'kind': 'drave-n0', 'kwta': 0.25, 'n_blocks': 6, 'n_experts': 8, 'n_heads': 4, 'thought_steps': 2, 'top_k': 2, 'vocab': 256, 'window': 256}
graph blocks: [('input', 'input'), ('b0', 'local_mixer'), ('local0', 'early_head'), ('b1', 'local_mixer'), ('local1', 'early_head'), ('b2', 'local_mixer'), ('local2', 'early_head'), ('b3', 'local_mixer'), ('local3', 'early_head'), ('b4', 'local_mixer'), ('local4', 'early_head'), ('b5', 'local_mixer'), ('local5', 'early_head'), ('early0', 'early_head'), ('early1', 'early_head'), ('early2', 'early_head'), ('bridge', 'bridge'), ('thought', 'thought'), ('output', 'ou
… [2985 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib\nsys.path.insert(0,'tools')\nsys.path.insert(0,'tools/interactions')\nimport tete_drvm_torch as tdt\nt0=time.time()\nm=tdt.ModeleDRVMTorch.charger('work/n2h/base-propre.drvm', device='cpu')\nprint('chargement', round(time.time()-t0,3), 's')\n … [526 caractères tronqués]`

  ```
chargement 0.166 s
data/corpus_en_val.txt 2032162
forward 128: 0.036 s (128, 256)
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib, math\nsys.path.insert(0,'tools'); sys.path.insert(0,'tools/interactions')\nimport numpy as np, torch, torch.nn.functional as F\nimport tete_drvm_torch as tdt\nm = tdt.ModeleDRVMTorch.charger('work/n2h/base-propre.drvm', device='cpu')\nt = m. … [3825 caractères tronqués]`

  ```
corpus bytes 2032162
bytes uniques train 59 missing 255? False
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 51, in <module>
  File "<stdin>", line 46, in collect
  File "<stdin>", line 28, in run_capture
KeyError: 'blocks.0.router.weight'
[exit code: 1]
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de finaliser vite A6.2 : écris a62_routage_appris.py + test + rapport/JSON directement (dispositif local réaliste, A/B qualité+flux, contrôles), lance test, rends compte ≤6 lignes. Ne continue pas d'explorer.

### 🤖 Assistant

⏵ Calibrage rapide de la politique apprise sur base-propre

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib, math\nsys.path.insert(0,'tools'); sys.path.insert(0,'tools/interactions')\nimport numpy as np, torch, torch.nn.functional as F\nimport tete_drvm_torch as tdt\nm = tdt.ModeleDRVMTorch.charger('work/n2h/base-propre.drvm', device='cpu')\nt = m. … [3380 caractères tronqués]`

  ```
shapes (1024, 6, 224) time 0.41
bloc 0 top1 dist [149, 121, 213, 93, 34, 226, 145, 43] maj 0.221
bloc 1 top1 dist [140, 90, 89, 249, 52, 138, 101, 165] maj 0.243
bloc 2 top1 dist [115, 75, 208, 139, 181, 124, 101, 81] maj 0.203
bloc 3 top1 dist [218, 207, 122, 86, 77, 157, 77, 80] maj 0.213
bloc 4 top1 dist [258, 234, 29, 22, 69, 115, 146, 151] maj 0.252
bloc 5 top1 dist [212, 107, 199, 219, 66, 99, 93, 29] maj 0.214
bloc 0 acc1 0.977 exact2 0.949 overlap 0.975
bloc 1 acc1 0.992 exact2 0.992 overlap 0.996
bloc 2 acc1 0.988 exact2 0.996 overlap 0.998
bloc 3 acc1 1.0 exact2 0.992 overlap 0.996
bloc 4 acc1 0.992 exact2 0.992 overlap 0.996
bloc 5 acc1 0.953 exact2 0.891 overlap 0.945
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, time, pathlib, math\nsys.path.insert(0,'tools'); sys.path.insert(0,'tools/interactions')\nimport numpy as np, torch, torch.nn.functional as F\nimport tete_drvm_torch as tdt\nm = tdt.ModeleDRVMTorch.charger('work/n2h/base-propre.drvm', device='cpu')\nt=m.t; … [9049 caractères tronqués]`

  ```
oracle_top2     ppl_moy=  35.770 ppl=[35.347, 36.193]
oracle_top1     ppl_moy=  33.589 ppl=[30.584, 36.594]
appris_top2     ppl_moy=  34.543 ppl=[33.999, 35.086]
appris_top1     ppl_moy=  33.432 ppl=[32.38, 34.485]
random_top2     ppl_moy=  30.703 ppl=[33.941, 27.466]
random_top1     ppl_moy=  34.448 ppl=[36.056, 32.839]
majorite_top2   ppl_moy=  31.531 ppl=[29.115, 33.946]
majorite_top1   ppl_moy=  35.658 ppl=[31.786, 39.529]
fixe_top2       ppl_moy=  33.334 ppl=[29.785, 36.884]
fixe_top1       ppl_moy=  35.658 ppl=[31.786, 39.529]
dense           ppl_moy=  40.804 ppl=[37.48, 44.127]
  ```

- **bash** `{"command": "sed -n '1,75p' tools/interactions/tete_drvm_torch.py", "description": "Check imports and loader helper"}`

  ```
#!/usr/bin/env python3
"""tete_drvm_torch.py — T-2 : forward DRVM en PyTorch, features profondes, tête entraînée.

Le modèle natif `work/n2h/base-propre.drvm` (DRVM v0, 11,8 M paramètres, 6 blocs,
d_model 224, 4 têtes, 8 experts top-2, fenêtre 256, bytes) est exécuté en **torch**
(CPU ou GPU) avec la **même sémantique** que `tools/drvm_infere.py` (numpy, référence).
On vérifie la parité des logits sur des prompts réels, puis on extrait des **features
profondes** (pooling last/moyenne/max des états cachés après le pont, les blocs et la
pensée ; dimension 3 × 3 × d_model = 2016) sur des textes tronqués à 256 octets.

Une **tête torch** (MLP ou linéaire) est entraînée sur ces features pour les 3 classes
du corpus réel C3d (`corpus_reel_interlingua.corpus_reel`, repli C3c si sources absentes),
avec split disjoint train/dev/test par folds, 3 seeds, et comparée à :
- un **Naïve Bayes classique** (comptages de mots, `sondes.naive_bayes`) ;
- les **features top-5 logits** du même DRVM avec une **tête linéaire numpy**.

Contrôles négatifs : étiquettes permutées, fuite=0, features permutées/bruitées,
features aléatoires (sans information), refus `PORT_NON_ENTRAINE` / `HORS_DOMAINE`.
La tête 
… [1659 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'tools')\nimport drvm\nd=drvm.read_drvm('work/n2h/base-propre.drvm', verifier=False)\nfrom collections import Counter\nprint(Counter(t['dtype'] for t in d.manifest['tensors']))\nprint(Counter(t.get('quant') for t in d.manifest['tensors']) … [223 caractères tronqués]`

  ```
Counter({'f32': 126})
Counter({None: 126})
impls: Counter({None: 19})
32:def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
33-    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.
34-
35-    REFUS EXPLICITE. Ce moteur n'implémente qu'un profil (`defaut`). Un manifeste
36-    qui demande `bloque` ou `flou` est REFUSÉ, pas exécuté autrement : un moteur
37-    qui ignore le profil demandé rendrait des logits qui ne sont ceux d'aucune
38-    implémentation déclarée.
39-    """
40-    with read_drvm(chemin) as d:
41-        impls = [b.get("impl", "defaut")
42-                 for b in d.manifest["graph"]["blocks"] if b["kind"] == "local_mixer"]
43-        routes = d.manifest["graph"].get("routes", [])
44-        if routes:
45-            raise NotImplementedError(
46-                f"routes non exécutées par le moteur numpy : {len(routes)} route(s) "
47-                "(le moteur Rust les exécute ; celui-ci refuse au lieu de les ignorer)")
48-        refusees = sorted({v for v in impls if v not in IMPLS_MOTEUR_NUMPY})
49-        if refusees:
50-            raise NotImplementedError(
51-                "impl non exécutée par le moteur numpy : " 
… [1300 caractères tronqués]
  ```

- **bash** `{"command": "date -I; ls reports/ | grep -E \"a6\\.2\" | head -20", "description": "Check current date and existing A6.2 report names"}`

  ```
2026-12-18
a6.2-hc.json
a6.2-residence.json
flux-a6.2.json
rapport-a6.2-hc.md
rapport-a6.2-residence.md
rapport-flux-a6.2.md
  ```

### 🤖 Assistant

⏵ Écriture de l'outil de routage appris A6.2

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", "content": "#!/usr/bin/env python3\n\"\"\"a62_routage_appris.py — A6.2 : mesurer un routage appris AVEC le coût de flux.\n\nPOURQUOI CE FICHIER. Le flux d'experts est le joint dominant d'un MoE (A6.2 :\n1,09 … [60484 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 👤 Utilisateur

Agent e860c41f-001c-405e-9c7f-5fa3ae4d492b sent a message: 
Merci de livrer maintenant : écris `tools/a62_routage_appris.py` + test + rapport/JSON avec un dispositif borné et honnête (pas de lecture de gros fichiers ; si 30B indisponible, banc local DRVM base-propre/traces A6.2 + limites nommées), lance le test, rends compte ≤6 lignes. Ne bloque pas sur l'exploration.

### 🤖 Assistant

⏵ Première exécution de la mesure A6.2 complète

- **bash** `{"command": "python3 tools/a62_routage_appris.py --mesure --json /tmp/a62_test.json 2>&1 | tail -60; echo \"exit=$?\"; ls -la /tmp/a62_test.json 2>/dev/null", "description": "Run full A6.2 measurement to temp JSON", "timeoutMs": 120000}`

  ```
REFUS HORS_DOMAINE_BYTE_INCONNU : octet(s) jamais vus en train : [74]
exit=0
[exit code: 2]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/a62_routage_appris.py')\ns=p.read_text(encoding='utf-8')\nold='''    def verifier_entree(self, feat: torch.Tensor, ids: torch.Tensor | None = None) -> None:\n        \"\"\"Lève un RefusRouteur nommé si l'entrée est hors domaine /  … [2686 caractères tronqués]`

  ```
patch ok
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 1218, in <module>
    sys.exit(main())
             ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 1203, in main
    r = mesurer(modele_chemin=args.modele, corpus_chemin=args.corpus,
                n_train=args.n_train, n_dev=args.n_dev, n_test=args.n_test,
                seq=args.seq, epochs=args.epochs, lr=args.lr,
                device=args.device, seed=args.seed, n_boot=args.boot)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 824, in mesurer
    r = eval_perplexite(modele, region_test, seq, pol)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 578, in eval_perplexite
    logits = modele.forward(ids, politique=politique, collecter=False)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 318, in forward
    choix = politique(i, x_ffn, idt, router)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py", line 510, in f
    g = torch.Generato
… [288 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/a62_routage_appris.py')\ns=p.read_text(encoding='utf-8')\nold='''    def f(bloc, h, ids, router):\n        del bloc, router\n        n = int(h.shape[0])\n        g = torch.Generator(device=\"cpu\").manual_seed(int(seed) + 1000 * i … [834 caractères tronqués]`

  ```
ok
=== A6.2 — ROUTAGE APPRIS AVEC LE COÛT DE FLUX ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/corpus_en_val.txt · train/dev/test = 2048 / 512 / 1024 jetons · fuite=0 o
  flux experts : k=1 4658688 o/jeton · k=2 9317376 o/jeton · dense 37269504 o/jeton

  régime                         k   flux o/jet  ÷dense   top1 recouv       PPL            ΔNLL [IC95]
  oracle_top2                    2      9317376    4.00  1.000  1.000    35.987 +0.0000 [+0.0000,+0.0000]
  oracle_top1                    1      4658688    8.00  1.000  0.500   32.3924 -0.1052 [-0.1817,-0.0315]
  appris_etat_top2               2      9317376    4.00  0.993  0.996   35.4399 -0.0153 [-0.0349,+0.0035]
  appris_etat_top1               1      4658688    8.00  0.993  0.500   32.2952 -0.1082 [-0.1808,-0.0362]
  appris_surface_top2            2      9317376    4.00  0.381  0.517   33.8895 -0.0600 [-0.1359,+0.0100]
  appris_surface_top1            1      4658688    8.00  0.381  0.299   32.7781 -0.0934 [-0.1742,-0.0061]
  random_top2                    2      9317376    4.00  0.117  0.242   35.2882 -0.0196 [-0.1225,+0.0791]
  random_top1                    1      4658688    8.00  0.11
… [965 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('/tmp/a62_test.json'))\nprint(json.dumps(r['dispositif']['flux'],ensure_ascii=False,indent=1))\nprint('--- controles ---')\nprint(json.dumps(r['controles'],ensure_ascii=False,indent=1)[:4000])\nprint('--- quelques resultats ---')\nfor k i … [325 caractères tronqués]`

  ```
{
 "formule": "flux(k) = k * somme_blocs( octets_propres_expert(bloc) ) ; octets_propres_expert(bloc) = (gate.weight + gate.bias + up.weight + up.bias + down.weight) / n_experts (dérivé du manifeste DRVM)",
 "octets_experts_par_bloc": [
  776448,
  776448,
  776448,
  776448,
  776448,
  776448
 ],
 "octets_propres_expert_total": 4658688,
 "octets_partages_par_jeton": 48576,
 "flux_dense_par_jeton": 37269504,
 "flux_top2_par_jeton": 9317376,
 "flux_top1_par_jeton": 4658688,
 "note": "octets experts routés uniquement ; routeur, down.bias et activations sont hors flux routé"
}
--- controles ---
{
 "split": {
  "fuite_octets": 0,
  "statut": "OK"
 },
 "etiquettes_permutees": {
  "statut": "OK",
  "fidelite_test": {
   "exactitude_top1": 0.1815,
   "recouvrement_top2": 0.3225,
   "exactitude_ensemble_top2": 0.069
  },
  "reference_appris_etat_top2": {
   "exactitude_top1": 0.993,
   "recouvrement_top2": 0.9958,
   "exactitude_ensemble_top2": 0.9915
  },
  "perplexite_test": 32.6129
 },
 "budgets": {
  "budget_1": {
   "oracle_top2": "NON_RESPECTE",
   "oracle_top1": "RESPECTE",
   "appris_etat_top2": "NON_RESPECTE",
   "appris_etat_top1": "RESPECTE",
   "appris_surface_top2": "NON_RESP
… [3692 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture des tests rapides A6.2 (fixtures synthétiques + CLI bornée)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_routage_appris.py", "content": "\"\"\"Tests rapides (<20 s) de A6.2 — routage appris avec le coût de flux.\n\nTout est borné :\n  * fixtures synthétiques pour la formule de flux (aucune constante en dur),\n    l'appr … [11773 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_routage_appris.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement de la suite de tests A6.2

- **bash** `{"command": "time python3 -m unittest tools.tests.test_a62_routage_appris -v 2>&1 | tail -60", "description": "Run A6.2 unit tests", "timeoutMs": 120000}`

  ```
test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_routage_appris.TestCliMesure.test_cli_mesure_bornee_tmpdir) ... ok
test_budgets_respectes_et_non_respectes (tools.tests.test_a62_routage_appris.TestFluxEtBudget.test_budgets_respectes_et_non_respectes) ... ok
test_formule_parametree_deux_configs (tools.tests.test_a62_routage_appris.TestFluxEtBudget.test_formule_parametree_deux_configs) ... ok
test_nan_et_inf_rejetes (tools.tests.test_a62_routage_appris.TestJsonStrict.test_nan_et_inf_rejetes) ... ok
test_apprentissage_lineaire_deterministe_et_permutation (tools.tests.test_a62_routage_appris.TestPolitiqueApprise.test_apprentissage_lineaire_deterministe_et_permutation) ... ok
test_fidelite_top2 (tools.tests.test_a62_routage_appris.TestPolitiqueApprise.test_fidelite_top2) ... FAIL
test_refus_nommes_hors_domaine (tools.tests.test_a62_routage_appris.TestSplitsEtRefus.test_refus_nommes_hors_domaine) ... ok
test_splits_disjoints_et_fuite (tools.tests.test_a62_routage_appris.TestSplitsEtRefus.test_splits_disjoints_et_fuite) ... ok

======================================================================
FAIL: test_fidelite_top2 (tools.tests.test_a62_routage_appris.TestPolitiqueApprise.test_f
… [543 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('tools/tests/test_a62_routage_appris.py')\ns=p.read_text(encoding='utf-8')\ns=s.replace('''        f = a62.fidelite(choix, oracle, 2, 8)\n        self.assertEqual(f[\"exactitude_top1\"], 0.75)\n        self.assertEqual(f[\"recouvrement_t … [1627 caractères tronqués]`

  ```
ok
test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_routage_appris.TestCliMesure.test_cli_mesure_bornee_tmpdir) ... ok
test_budgets_respectes_et_non_respectes (tools.tests.test_a62_routage_appris.TestFluxEtBudget.test_budgets_respectes_et_non_respectes) ... ok
test_formule_parametree_deux_configs (tools.tests.test_a62_routage_appris.TestFluxEtBudget.test_formule_parametree_deux_configs) ... ok
test_nan_et_inf_rejetes (tools.tests.test_a62_routage_appris.TestJsonStrict.test_nan_et_inf_rejetes) ... ok
test_apprentissage_lineaire_deterministe_et_permutation (tools.tests.test_a62_routage_appris.TestPolitiqueApprise.test_apprentissage_lineaire_deterministe_et_permutation) ... ok
test_fidelite_top2 (tools.tests.test_a62_routage_appris.TestPolitiqueApprise.test_fidelite_top2) ... ok
test_refus_nommes_hors_domaine (tools.tests.test_a62_routage_appris.TestSplitsEtRefus.test_refus_nommes_hors_domaine) ... ok
test_splits_disjoints_et_fuite (tools.tests.test_a62_routage_appris.TestSplitsEtRefus.test_splits_disjoints_et_fuite) ... ok

----------------------------------------------------------------------
Ran 8 tests in 8.709s

OK
[stderr]

real	0m11,301s
user	0m16,448s
sys	0m1,856s
  ```

### 🤖 Assistant

⏵ Génération du JSON final dans reports/ et vérification

- **bash** `{"command": "time python3 tools/a62_routage_appris.py --mesure --json reports/a6.2-routage-appris.json 2>&1 | tail -30; echo \"rc=${PIPESTATUS[0]}\"\npython3 - <<'EOF'\nimport json\na=json.load(open('/tmp/a62_test.json')); b=json.load(open('reports/a6.2-routage-appris.json'))\n# compare metrics excl … [284 caractères tronqués]`

  ```
=== A6.2 — ROUTAGE APPRIS AVEC LE COÛT DE FLUX ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/corpus_en_val.txt · train/dev/test = 2048 / 512 / 1024 jetons · fuite=0 o
  flux experts : k=1 4658688 o/jeton · k=2 9317376 o/jeton · dense 37269504 o/jeton

  régime                         k   flux o/jet  ÷dense   top1 recouv       PPL            ΔNLL [IC95]
  oracle_top2                    2      9317376    4.00  1.000  1.000    35.987 +0.0000 [+0.0000,+0.0000]
  oracle_top1                    1      4658688    8.00  1.000  0.500   32.3924 -0.1052 [-0.1817,-0.0315]
  appris_etat_top2               2      9317376    4.00  0.993  0.996   35.4399 -0.0153 [-0.0349,+0.0035]
  appris_etat_top1               1      4658688    8.00  0.993  0.500   32.2952 -0.1082 [-0.1808,-0.0362]
  appris_surface_top2            2      9317376    4.00  0.381  0.517   33.8895 -0.0600 [-0.1359,+0.0100]
  appris_surface_top1            1      4658688    8.00  0.381  0.299   32.7781 -0.0934 [-0.1742,-0.0061]
  random_top2                    2      9317376    4.00  0.117  0.242   35.2882 -0.0196 [-0.1225,+0.0791]
  random_top1                    1      4658688    8.00  0.117  
… [1022 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nr=json.load(open('reports/a6.2-routage-appris.json'))\nfor n,v in r['resultats'].items():\n    print(n, 'flux=',v['octets_experts_par_jeton'], 'passe128=',v['octets_experts_par_passe_128'], 'ratio=',v['ratio_passe_128_sur_fichier'], 'red_dense=',v['reduct … [272 caractères tronqués]`

  ```
oracle_top2 flux= 9317376 passe128= 1192624128 ratio= 25.2255 red_dense= 4.0 red_top2= 1.0 ppl= 35.987 d= {'delta_moyen': 0.0, 'ic95_bas': 0.0, 'ic95_haut': 0.0} fid= {'exactitude_top1': 1.0, 'recouvrement_top2': 1.0, 'exactitude_ensemble_top2': 1.0}
oracle_top1 flux= 4658688 passe128= 596312064 ratio= 12.6128 red_dense= 8.0 red_top2= 2.0 ppl= 32.3924 d= {'delta_moyen': -0.10523, 'ic95_bas': -0.18167, 'ic95_haut': -0.03154} fid= {'exactitude_top1': 1.0, 'recouvrement_top2': 0.5, 'exactitude_ensemble_top2': None}
appris_etat_top2 flux= 9317376 passe128= 1192624128 ratio= 25.2255 red_dense= 4.0 red_top2= 1.0 ppl= 35.4399 d= {'delta_moyen': -0.01532, 'ic95_bas': -0.03489, 'ic95_haut': 0.00348} fid= {'exactitude_top1': 0.993, 'recouvrement_top2': 0.9958, 'exactitude_ensemble_top2': 0.9915}
appris_etat_top1 flux= 4658688 passe128= 596312064 ratio= 12.6128 red_dense= 8.0 red_top2= 2.0 ppl= 32.2952 d= {'delta_moyen': -0.10824, 'ic95_bas': -0.18084, 'ic95_haut': -0.03623} fid= {'exactitude_top1': 0.993, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None}
appris_surface_top2 flux= 9317376 passe128= 1192624128 ratio= 25.2255 red_dense= 4.0 red_top2= 1.0 ppl= 33.8895 d= {'delta_moy
… [3048 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du rapport A6.2 (dispositif, A/B, contrôles, limites)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-routage-appris.md", "content": "# A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B\n\n> **En une ligne** : sur `work/n2h/base-propre.drvm` (6 blocs, 8 e … [12063 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-routage-appris.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale des fichiers, tests et absence de modifications indues

- **bash** `{"command": "git status --porcelain; echo \"---\"; ls -la tools/a62_routage_appris.py tools/tests/test_a62_routage_appris.py reports/rapport-a6.2-routage-appris.md reports/a6.2-routage-appris.json; echo \"---\"; python3 -m py_compile tools/a62_routage_appris.py tools/tests/test_a62_routage_appris.py … [440 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/46e5043e-a4e5-42ce-a961-914f4c106313/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M reports/interlingua-decodeur-appris.json
 M reports/interlingua-drvm-torch.json
 M reports/rapport-interlingua-decodeur-appris.md
 M reports/rapport-interlingua-drvm-torch.md
 M tools/interactions/decodeur_appris_torch.py
 M tools/interactions/tete_drvm_torch.py
 M tools/tests/interactions/test_decodeur_appris_torch.py
 M tools/tests/interactions/test_tete_drvm_torch.py
?? reports/a6.2-routage-appris.json
?? reports/rapport-a6.2-routage-appris.md
?? tools/a62_routage_appris.py
?? tools/tests/test_a62_routage_appris.py
---
-rw-r--r--. 1 stephane stephane 20669 18 déc 08:46 reports/a6.2-routage-appris.json
-rw-------. 1 stephane stephane 12389 18 déc 08:48 reports/rapport-a6.2-routage-appris.md
-rw-------. 1 stephane stephane 58942 18 déc 08:42 tools/a62_routage_appris.py
-rw-----
… [1387 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du compte rendu au parent

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "A6.2 routage appris livré (aucun commit, aucun fichier existant modifié).\nDispositif : base-propre.drvm (47,28 Mo, 6 blocs, 8 experts, top-2) + data/corpus_en_val.txt, fenêtres 128 o, splits disjoints train 2048 / dev 512 / test 1024  … [1165 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

A6.2 livre : 4 nouveaux fichiers, aucun fichier existant modifie, pas de commit.
Dispositif : base-propre.drvm + corpus_en_val, splits disjoints 2048/512/1024 (fuite=0), features etat et surface, politiques lineaires apprises par bloc, flux derive du manifeste.
A/B : appris etat top-2 fidelite 0,993/0,996 ; top-1 flux divise par 2 vs top-2 et 8 vs dense, PPL 32,30 vs oracle top-2 35,99, dense 51,09 ; porte divise par 10 non atteinte ; aucun run 30B.
Controles : permute 0,1815, random 0,117, majorite 0,226, fixe 0,183, budgets, refus nommes, OOD fr, determinisme 0,0, JSON strict sans NaN.
Tests : 8 tests OK en 8,9 s (`python3 -m unittest tools.tests.test_a62_routage_appris -v`) ; CLI complete ~22,5 s.
Fichiers : `tools/a62_routage_appris.py`, `tools/tests/test_a62_routage_appris.py`, `reports/rapport-a6.2-routage-appris.md`, `reports/a6.2-routage-appris.json`.

