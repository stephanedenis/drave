# Session DSH — relecture

- identifiant : `ad4243ca-52a5-41fc-824b-a55e519353e0`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 23:43:25
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU/IO uniquement (GPU occupés ; pas d'entraînement).

OBJECTIF (suite N2 large : `reports/rapport-n2-large.md` — 29,06 Mo, 8 000 pas ≈1,13 époque, val 3,0255/test 3,0011 vs référence 2,6835/2,7368, négatif nommé, alerte **test ≤ val** ; prochaine action : vérifier split et tester volume à époques égales/sous-échantillon apparié) : (1) **auditer le split val/test de `data/corpus_propre/`** : tailles, sha, contamination croisée val↔test et avec train, doublons, distribution des caractères/octets, ordre/positions des fenêtres, comparaison d'une métrique simple hors modèle (entropie d'ordre n ou recouvrement de shingles) pour voir si test est intrinsèquement plus facile que val ; (2) construire un **sous-corpus apparié de ~3,24 Mo** depuis `data/corpus_propre_large/train.txt` (même volume que `data/corpus_propre/train.txt`, échantillonnage stratifié déterministe respectant les proportions de domaines ou documenté), avec exclusion de toute contamination val/test (`tools/verifie_contamination.py` ou équivalent, 0/2 814), `train.canal` généré par `tools/canal_structure.py` (même recette), manifeste JSON sha256, prêt pour un run 8 000 pas à époques comparables (`data/corpus_propre_large_3mo/`). Pré-enregistre critères/commande de comparaison dans `work/n2-large-diagnostic/preregistrement.md` avant génération ; JSON strict + test léger + fiche (conclure honnêtement sur test≤val et sur ce que le sous-corpus testera : domaines vs époques). Ne modifie aucun fichier existant ; ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/n2_large_diagnostic.py`, `tools/tests/test_n2_large_diagnostic.py`, `reports/rapport-n2-large-diagnostic.md`, `reports/n2-large-diagnostic.json`, `data/corpus_propre_large_3mo/` (`train.txt`, `train.canal`), `work/n2-large-diagnostic/`.

LIVRABLE : outil + test(s) verts + fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + commande GPU prête pour le sous-corpus. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — chiffre ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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

⏵ Cartographie rapide du dépôt, des corpus et des outils existants

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la data/ && echo '---' && ls -la data/corpus_propre/ data/corpus_propre_large/ 2>/dev/null && echo '---' && ls tools/ | head -60", "description": "List data dirs and tools"}`

  ```
total 961812
drwxr-xr-x. 1 stephane stephane      2822 18 déc 19:30 .
drwxr-xr-x. 1 stephane stephane       786 18 déc 12:50 ..
drwxr-xr-x. 1 stephane stephane       220 22 oct 22:05 adaptateurs
drwxr-xr-x. 1 stephane stephane        32 19 oct 14:30 alignement
-rw-r--r--. 1 stephane stephane  59784525 21 oct 01:02 composition-etats.npz
-rw-r--r--. 1 stephane stephane  30539912 21 oct 03:44 composition-verne-14b-etats.npz
-rw-r--r--. 1 stephane stephane  21144969 21 oct 01:38 composition-verne-7b-etats.npz
-rw-r--r--. 1 stephane stephane  12037642 21 oct 01:30 composition-verne-etats.npz
-rw-r--r--. 1 stephane stephane 151064111 21 oct 23:31 composition-verne-large-etats.npz
-rw-r--r--. 1 stephane stephane 147255554 21 oct 23:47 composition-verne-plan-etats.npz
-rw-r--r--. 1 stephane stephane     97900 29 oct 14:19 consignes_train.jsonl
-rw-r--r--. 1 stephane stephane      1931 29 oct 14:19 consignes_val.jsonl
-rw-r--r--. 1 stephane stephane 100276153  8 oct 09:42 corpus_en.txt
-rw-r--r--. 1 stephane stephane   2032162  8 oct 09:42 corpus_en_val.txt
-rw-r--r--. 1 stephane stephane  17031747 17 oct 18:26 corpus_fr_litterature.txt
-rw-r--r--. 1 stephane stephane   4402195 28 oct 12:45
… [7575 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/ 2>/dev/null | head -30 && echo '---' && ls -la reports/ | grep -i n2 | head -20 && echo '---' && wc -l reports/rapport-n2-large.md 2>/dev/null", "description": "List work, n2 reports"}`

  ```
total 7120
drwxr-xr-x. 1 stephane stephane    9102 18 déc 22:35 .
drwxr-xr-x. 1 stephane stephane     786 18 déc 12:50 ..
drwxr-xr-x. 1 stephane stephane      92 18 déc 21:59 a62-alpha
drwxr-xr-x. 1 stephane stephane      92 18 déc 21:13 a62-calibration
drwxr-xr-x. 1 stephane stephane      54 18 déc 11:47 a62-flux-int6
drwxr-xr-x. 1 stephane stephane      20 18 déc 11:24 a62-flux-quant
drwxr-xr-x. 1 stephane stephane      66 18 déc 12:49 a62-graine-reelle
drwxr-xr-x. 1 stephane stephane     128 18 déc 11:56 a6.2-int4-robustesse
drwxr-xr-x. 1 stephane stephane     190 18 déc 12:32 a6.2-int4-robustesse-en2
drwxr-xr-x. 1 stephane stephane     226 18 déc 19:10 a62-latence
drwxr-xr-x. 1 stephane stephane      82 18 déc 11:34 adaptateur-v14
drwxr-xr-x. 1 stephane stephane     242 23 nov 11:35 agent-local
-rw-r--r--. 1 stephane stephane    1040 15 nov 03:23 atomes_cohortes.py
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_portes.sh
-rw-r--r--. 1 stephane stephane    2748  1 déc 15:31 banc-contenu-run1.log
-rw-r--r--. 1 stephane stephane    2736  1 déc 15:35 banc-contenu-run3b.log
-rw-r--r--. 1 stephane stephane    2815  1 déc 15:41 banc-contenu-run3c.log
-rw-r--r--. 1 stepha
… [2533 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée du rapport N2 large et des outils de contamination/canal

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' reports/rapport-n2-large.md", "description": "Read first 60 lines of N2 report"}`

  ```
# N2 142 M sur corpus propre élargi — verdict négatif nommé

> **Chiffre** : val 1 024 **3,0255**, test **3,0011** — aucun gain vs la référence 2,6835 / 2,7368 (**+0,3420** en val, +0,2643 en test).
> **Mesure** : `tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json` (déterminisme identique, permutation 257,6271) ; courbe `eval_longueurs.py --rope` : L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255.
> **Dispositif** : 142 M q28, RoPE 512, 8 000 pas, lr 1e-4, graine 1, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, canal, contamination 0 val/test) ; évaluation sur `data/corpus_propre/{val,test}.txt` inchangés.
> **Contrôle négatif** : permutation 257,6271 (> 100) sensible, déterminisme identique (3,0255 = 3,0255), contamination 0 ; **alerte : test ≤ val** (split à vérifier).
> **Ce qui pourrait le rendre faux** : le split (test < val) ; l'étude change le volume ET les époques (~1,1 vs ~10) ET le mélange de domaines ; un seul seed ; contrôle de contamination exact seulement.
> **Limites** : corpus_litt_propre non revérifié, un seed, un lr, PPL ≠ lecture, mètre CUDA-only, pas de p
… [3573 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'def ' tools/verifie_contamination.py tools/canal_structure.py 2>/dev/null; echo '---'; ls -la tools/verifie_contamination.py tools/canal_structure.py tools/tests/ 2>/dev/null | head -40; echo '---'; ls data/corpus_propre_lar … [61 caractères tronqués]`

  ```
tools/verifie_contamination.py:34:def hache(bloc: bytes) -> str:
tools/verifie_contamination.py:38:def troncons(chemin: pathlib.Path, taille: int):
tools/verifie_contamination.py:72:def doublons_entre(train: pathlib.Path, autres: list[pathlib.Path], taille: int = 0) -> dict:
tools/verifie_contamination.py:91:def recouvrement(train: pathlib.Path, eval_: pathlib.Path, fenetre: int,
tools/verifie_contamination.py:110:def main() -> int:
tools/canal_structure.py:26:def canal(texte: str) -> bytes:
tools/canal_structure.py:45:def canal_frontieres(texte: str, classes: bytes) -> bytes:
tools/canal_structure.py:59:def main():
---
-rw-r--r--. 1 stephane stephane 2762  1 nov 18:35 tools/canal_structure.py
-rw-r--r--. 1 stephane stephane 6117  1 nov 18:41 tools/verifie_contamination.py

tools/tests/:
total 856
drwxr-xr-x. 1 stephane stephane  3964 18 déc 23:43 .
drwxr-xr-x. 1 stephane stephane 25404 18 déc 23:43 ..
drwxr-xr-x. 1 stephane stephane    90 15 nov 04:00 cic
drwxr-xr-x. 1 stephane stephane    76 29 oct 15:50 code
drwxr-xr-x. 1 stephane stephane   230 30 oct 12:57 documents
drwxr-xr-x. 1 stephane stephane  6008 17 déc 21:39 interactions
drwxr-xr-x. 1 stephane stephane  1090 27 nov 15:
… [2162 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des outils et du corpus large (format passages/domaines)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '61,103p' reports/rapport-n2-large.md && echo '===CANAL===' && sed -n '1,80p' tools/canal_structure.py", "description": "Read report tail and canal_structure.py"}`

  ```
`contamination_val: 0.0` dans `mesure-large.json`.
- **Seuils** : non appliqués (mode mesure) — `seuils_appliques: false`, `anomalies: []`.

## Ce qui pourrait rendre ce résultat faux

1. **Confusion volume / époques** : à 8 000 pas, la référence voit ~10,1 époques et le large ~1,13 ;
   la comparaison ne teste pas « plus de volume à époques égales », elle teste un corpus 9× plus grand
   vu **une seule fois**. Un sous-entraînement du large expliquerait le +0,3420 sans condamner le volume.
2. **Confusion volume / domaines** : le mélange déplace le domaine (52,8 % littérature, 36,1 % wiki,
   11,2 % dépôt) alors que val/test restent `data/corpus_propre` ; un effet de décalage de domaine
   (au moins autant qu'un effet de volume) est possible.
3. **Split anormal** : test < val peut signaler un val/test non indépendants ou un tirage particulier ;
   à vérifier avant de conclure sur toute marge fine.
4. **Contrôle exact seulement** : paraphrases et fragments < 128 o hors ligne ≥ 64 o ne sont pas couverts ;
   la contamination n'est établie que pour l'exact.
5. **Un seul seed, un seul lr** : pas de barre d'erreur ; l'écart de +0,3420 est grand mais non répliqué.

## Limites (non testé)

… [4294 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/verifie_contamination.py", "description": "Read verifie_contamination.py head"}`

  ```
#!/usr/bin/env python3
"""verifie_contamination.py — les fuites entre splits et entre corpus, mesurées.

POURQUOI CE FICHIER. Un corpus d'entraînement sans contrôle de fuite est un corpus qui mentira
sur son évaluation. Ce script vérifie deux choses, avec des chiffres :

1. **les doublons de tronçons entre splits** : chaque ligne des fichiers (tronçon de 8 Ko écrit
   par `corpus_wikipedia.py`) est hachée ; un tronçon qui apparaît dans deux splits est une fuite
   exacte (les quasi-doublons ne sont pas détectés — c'est dit). Pour le **texte intégral**
   (`corpus_wikipedia_texte.py`), l'unité est la **fenêtre** de 8 Ko coupée au mot
   (`--taille-troncon 8192`), parce que les tronçons contiennent des retours à la ligne ;
2. **le recouvrement avec les jeux d'évaluation** : des fenêtres de `--fenetre` octets,
   échantillonnées dans chaque fichier d'évaluation, sont cherchées dans l'entraînement par
   `mmap.find` — une fenêtre trouvée est une fuite.

Ce n'est pas un détecteur de paraphrase : deux textes reformulés passent. C'est un contrôle
d'**exactitude**, celui qui doit être à zéro avant d'entraîner.

Usage :
  python3 tools/verifie_contamination.py --train data/corpus_wiki_fr/tr
… [1958 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"corpus_propre_large\" tools/ --include=*.py --include=*.sh -l 2>/dev/null | head -20; echo '---'; ls -la tools/*corpus*propre* 2>/dev/null; echo '---'; head -c 600 data/corpus_propre_large/train.txt; echo; echo '---'; head … [221 caractères tronqués]`

  ```
tools/tests/test_corpus_propre_large.py
tools/corpus_propre_large.py
---
-rw-------. 1 stephane stephane 20314 18 déc 19:33 tools/corpus_propre_large.py
-rw-------. 1 stephane stephane  8990 31 oct 22:53 tools/corpus_propre.py
---
L'architecture du cerveau — et ce qui manque à Drave pour la porter
9 octobre 2026. docs/biologie-pour-drave.md traitait de la brique (le
neurone, la synapse, l'énergie). Ce document traite de l'édifice : les régions,
les fibres, les noyaux, les organes — et fait l'inventaire de ce que Drave possède
déjà, de ce qui lui manque comme moteur, et de ce qu'il ne faut pas copier.
Le contraste avec un transformeur est brutal : ce n'est pas un empilement de
couches, c'est un graphe de régions, avec des délais, des boucles, des
noyaux diffuseurs, deux mémoires et une périphérie.
2. Les 
---
L'architecture du cerveau — et ce qui manque à Drave pour la porter
9 octobre 2026. docs/biologie-pour-drave.md traitait de la brique (le
neurone, la synapse, l'énergie). Ce document traite de l'édifice : les régions,
les fibres, les noyaux, les organes — et fait l'inventaire de ce que Drave
---
, la lecture n'en transfère que 0,638, et l'écart ne se réduit ni par plus
de langu
… [310 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse du constructeur `corpus_propre_large.py` (domaines, passages, graine)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'def \\|DOMAINE\\|domaine\\|SOURCE\\|source\\|ratio\\|graine\\|seed\\|proportion\\|passage' tools/corpus_propre_large.py | head -80", "description": "Grep structure of corpus_propre_large.py"}`

  ```
5:propre plus large que `data/corpus_propre/train.txt` (3,24 Mo). Les sources propres locales
13:  par blocs répartis dans le fichier source quand `--source CHEMIN:OCTETS` borne la lecture.
27:- Contrôle négatif intégré (`autocontrole`) : une source synthétique contaminée est filtrée et
32:      --source data/corpus_propre/train.txt \\
33:      --source data/corpus_litt_propre/train.txt \\
34:      --source data/wiki_fr/propre/train.txt:10485760 \\
56:def rel(chemin: pathlib.Path) -> str:
64:def sha256_fichier(chemin: pathlib.Path, bloc: int = 4 * 1024 * 1024) -> str:
75:def parse_source(spec: str) -> tuple[pathlib.Path, int | None]:
83:def index_reference(blobs: list[bytes], fenetre: int = FENETRE):
95:def filtre_contamination(lignes, blobs: list[bytes], fenetre: int = FENETRE,
164:def iter_lignes_source(chemin: pathlib.Path, cap: int | None, bloc: int, meta: dict):
167:    meta["octets_source"] = taille
217:def autocontrole(fenetre: int = FENETRE) -> dict:
218:    """Contrôle négatif : une référence injectée dans une source est bien exclue."""
221:    source = b"ligne propre 1\n" + b"debut " + extrait + b" fin\n" + b"ligne propre 2\n"
224:    sortie = b"".join(filtre_contaminatio
… [1866 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls reports/ | grep -i 'corpus-propre' && wc -l reports/rapport-corpus-propre-large.md && sed -n '1,70p' reports/rapport-corpus-propre-large.md", "description": "Read corpus large report head"}`

  ```
corpus-propre.json
corpus-propre-large.json
rapport-corpus-propre-large.md
96 reports/rapport-corpus-propre-large.md
# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test

> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes non vides), soit **8,95×** les 3,24 Mo de `data/corpus_propre/train.txt`.
> **Chiffre** : 29 057 860 o · 297 715 passages · 375 275 lignes · canal 29 057 860 o · 21 lignes exclues (1 692 o) · **0** contamination.
> **Mesure** : `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0` → val **0/2 814**, test **0/2 814**, doublons de lignes **0/1 617** et **0/1 641**.
> **Dispositif** : `tools/corpus_propre_large.py` assemble 3 sources en flux (11,2 % dépôt, 52,8 % littérature propre, 36,1 % wiki FR échantillonné 10 Mio en 5 blocs) et retire toute ligne touchée par une fenêtre exacte de 128 o ou u
… [5403 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l data/corpus_propre/*.txt data/corpus_propre_large/train.txt && echo '---' && python3 - <<'EOF'\nimport pathlib\nfor p in ['data/corpus_propre/train.txt','data/corpus_propre/val.txt','data/corpus_propre/test.txt','data/corpus_pr … [245 caractères tronqués]`

  ```
3439 data/corpus_propre/dev.txt
    1973 data/corpus_propre/test.txt
   36291 data/corpus_propre/train.txt
    1966 data/corpus_propre/val.txt
  375275 data/corpus_propre_large/train.txt
  418944 total
---
data/corpus_propre/train.txt 3244858 8a1856022ed5eb58 36291 0 b"L'architecture du ce"
data/corpus_propre/val.txt 180224 d9ffb0bb49d5fe08 1966 0 b", la lecture n'en tr"
data/corpus_propre/test.txt 180224 566d467e3c7ecdbd 1973 0 b'guistique \xc2\xbb. Ce niv'
data/corpus_propre_large/train.txt 29057860 45385a22f6da2000 375275 0 b"L'architecture du ce"
  ```

### 🤖 Assistant

⏵ Audit du constructeur du split d'origine `tools/corpus_propre.py` et de son JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,75p' tools/corpus_propre.py", "description": "Read corpus_propre.py header"}`

  ```
#!/usr/bin/env python3
"""corpus_propre.py — un corpus sans répétition, et un split qui ne fuit pas.

POURQUOI. N2.d a mesuré que **32,8 %** des fenêtres du protocole de validation
apparaissent **verbatim** dans l'entraînement : le corpus empile des passages qui se
recopient (127 blocs contigus, jusqu'à 1,8 Ko). Toute PPL mesurée sur ce jeu est donc
une PPL de mémoire, pas de généralisation — et 2,7078 comme 2,6998 sont mesurées dessus.

CE QUE FAIT L'OUTIL.

1. **Déduplication par shingles.** On roule un hachage de Rabin-Karp sur des fenêtres de
   `--fenetre` octets (96 par défaut). La première occurrence d'un shingle est gardée ;
   toute position couverte par un shingle déjà vu est retirée. Conséquence : après
   nettoyage, **aucune fenêtre de 128 octets ne se répète** dans le texte — donc aucune
   fenêtre de validation ne peut apparaître dans l'entraînement.
2. **Split par chunks contigus.** Le texte nettoyé est découpé en chunks de `--chunk`
   octets ; un chunk sur `--val` va en validation, le suivant en test, le reste en
   entraînement. Les fenêtres d'évaluation sont tirées **dans** leur fichier : elles ne
   traversent jamais une frontière.
3. **Vérification.** On recomp
… [1767 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nfor p in ['reports/corpus-propre.json','reports/corpus-propre-large.json','work/corpus-propre-large/verification.json']:\n    try:\n        d=json.load(open(p))\n        print('==',p)\n        print(li … [341 caractères tronqués]`

  ```
== reports/corpus-propre.json
['source', 'source_octets', 'source_sha256', 'methode', 'propre_octets', 'deduplication', 'train_octets', 'val_octets', 'test_octets', 'chunks', 'sha256', 'contamination', 'plus_longue_repetition_val_train', 'licence', 'note']
source data/corpus_fr.txt
contamination {'validation': {'fenetres': 2814, 'contaminees': 0, 'taux': 0.0}, 'test': {'fenetres': 2814, 'contaminees': 0, 'taux': 0.0}}
== reports/corpus-propre-large.json
['schema', 'sortie', 'split', 'octets', 'sha256', 'passages', 'unite_passage', 'lignes_vides', 'sources', 'reference', 'exclusion_contamination', 'contamination', 'canal', 'controle_negatif', 'limites']
schema corpus-propre-large/v1
split {'train': 'data/corpus_propre_large/train.txt', 'val': 'data/corpus_propre/val.txt (référence, non copiée)', 'test': 'data/corpus_propre/test.txt (référence, non copiée)', 'note': 'val/test de référence inchangés ; seule la partition train est écrite'}
sources [{'chemin': 'data/corpus_propre/train.txt', 'sha256_source': '8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71', 'octets_source': 3244858, 'plafond_octets': None, 'echantillonnage': 'fichier entier', 'blocs_echantillonnes': [{
… [707 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,70p' tools/tests/test_corpus_propre_large.py && echo '---' && ls work/corpus-propre-large/ && ls tools/porte-n2.sh 2>/dev/null && grep -n 'eval_longueurs\\|--json\\|--mode' tools/porte-n2.sh 2>/dev/null | head -30", "descri … [53 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_corpus_propre_large.py — tests légers de l'assemblage sans fuite.

Couvre : filtre en flux (fenêtre à cheval sur un saut de ligne, lignes propres gardées),
échantillonnage déterministe borné et aligné sur les lignes, contrôle négatif avec l'outil
existant `verifie_contamination.py`, et assemblage de bout en bout (manifeste JSON strict,
contamination 0, canal de même taille).
"""
from __future__ import annotations

import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.corpus_propre_large import (  # noqa: E402
    autocontrole, filtre_contamination, index_reference, iter_lignes_source, main,
)
from tools.verifie_contamination import recouvrement  # noqa: E402


def _ref(n: int = 600) -> bytes:
    motif = b"REFERENCE-UNIQUE-0123456789-abcdefghijklmnopqrstuvwxyz-"
    return (motif * ((n // len(motif)) + 2))[:n]


class TestFiltre(unittest.TestCase):
    def test_fenetre_a_cheval_sur_un_saut_de_ligne(self):
        ref = b"A" * 100 + b"\n" + b"B" * 200
     
… [2403 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du split d'origine, de l'évaluation et de la commande d'entraînement N2

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json\nd=json.load(open('reports/corpus-propre.json'))\nfor k,v in d.items():\n    if k in ('source_sha256','methode'): print(k,str(v)[:300]); continue\n    print(k, str(v)[:300])\nEOF", "description": "Dump  … [27 caractères tronqués]`

  ```
source data/corpus_fr.txt
source_octets 4633889
source_sha256 1e39f1a8aeac403d7b7ff5adc598fd8dd14233287707d5849a37c3e667f145d4
methode {'deduplication': 'shingles de Rabin-Karp (base 257, mod 2^61−1), première occurrence gardée, runs gardés ≥ 64 octets, joints par \\n', 'fenetre_shingle': 96, 'chunk_octets': 8192, 'split': 'un chunk sur 20 en validation, le suivant sur 20 en test'}
propre_octets 3605306
deduplication {'retires': 1029993, 'runs': 1411, 'plus_long_run': 540086, 'retires_pct': 22.23}
train_octets 3244858
val_octets 180224
test_octets 180224
chunks {'train': 397, 'val': 22, 'test': 22}
sha256 {'train': '8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71', 'val': 'd9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57', 'test': '566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531'}
contamination {'validation': {'fenetres': 2814, 'contaminees': 0, 'taux': 0.0}, 'test': {'fenetres': 2814, 'contaminees': 0, 'taux': 0.0}}
plus_longue_repetition_val_train 0
licence corpus local, licence à vérifier — ne pas diffuser
note les corpus de data/ ne sont pas versionnés ; ce manifeste porte leur empreinte
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls -la work/nuit-1218/ work/nuit-1218/n2-large/ 2>/dev/null | head -40 && echo '---PREREG---' && sed -n '1,70p' work/nuit-1218/prereg-n2-large.md 2>/dev/null", "description": "Inspect nuit-1218 prereg and run files"}`

  ```
work/nuit-1218/:
total 136
drwxr-xr-x. 1 stephane stephane 1664 18 déc 23:34 .
drwxr-xr-x. 1 stephane stephane 9102 18 déc 22:35 ..
-rwx--x--x. 1 stephane stephane 2003 18 déc 18:55 lancer_n1_40k_48k.sh
-rwx--x--x. 1 stephane stephane 1443 18 déc 20:59 lancer_n1_seed2_40k.sh
-rwx--x--x. 1 stephane stephane  249 18 déc 23:34 lancer_n1_seed2_48k_apres_sftcourt.sh
-rwx--x--x. 1 stephane stephane 1452 18 déc 23:34 lancer_n1_seed2_48k.sh
-rwx--x--x. 1 stephane stephane  262 18 déc 20:59 lancer_n1_seed2_apres_32s.sh
-rwx--x--x. 1 stephane stephane  271 18 déc 20:26 lancer_n2_large_apres_seeds.sh
-rw-------. 1 stephane stephane 1347 18 déc 19:56 lancer_n2_large.sh
-rwx--x--x. 1 stephane stephane  245 18 déc 21:26 lancer_n2_seed4.sh
-rwx--x--x. 1 stephane stephane  241 18 déc 21:26 lancer_n2_seed5.sh
-rwx--x--x. 1 stephane stephane 1494 18 déc 18:55 lancer_n2_seeds23.sh
-rwx--x--x. 1 stephane stephane 1428 18 déc 21:26 lancer_n2_seed.sh
-rwx--x--x. 1 stephane stephane  597 18 déc 22:36 lancer_r21_16sections_apres_gist160.sh
-rwx--x--x. 1 stephane stephane  626 18 déc 20:59 lancer_r21_32sections_8k_apres_sft.sh
-rw-------. 1 stephane stephane  584 18 déc 19:03 lancer_r21_32sections.sh
-rwx-
… [3088 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def \\|fenetre\\|window\\|graine\\|seed\\|canal\\|val\\|test\\|lot\" work/n2ac/eval_longueurs.py | head -60 && echo '---' && wc -l work/n2ac/eval_longueurs.py", "description": "Inspect eval_longueurs window sampling"}`

  ```
2:"""eval_longueurs.py — la courbe de longueur d'un point de contrôle (absolu ou RoPE).
4:Le mètre est celui de N2 (`work/n2j/evalue_canal.py`) : canal fourni, fenêtres Van der Corput
5:dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle
9:  PYTHONPATH=. ~/gpu-env/bin/python work/n2ac/eval_longueurs.py <point.pt> \
10:      --longueurs 128,256,512,1000 [--rope] [--val data/wiki_fr/propre]
24:from tools.eval_n2_propre import charge, charger_bytes  # noqa: E402
25:import evalue_canal as ec  # noqa: E402
28:def main() -> None:
33:    ap.add_argument("--val", default="data/wiki_fr/propre")
43:    val = charger_bytes(f"{a.val}/val.txt")
44:    ct = torch.tensor(list(pathlib.Path(f"{a.val}/val.canal").read_bytes()), dtype=torch.long)
45:    res = {"fichier": pathlib.Path(a.point).name, "val": a.val,
48:        res[f"L{L}"] = ec.ppl(m, val, ct, L, avec_canal=True)
---
57 work/n2ac/eval_longueurs.py
  ```

### 🤖 Assistant

⏵ Lecture de la commande N2 large et du tirage des fenêtres d'évaluation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/nuit-1218/lancer_n2_large.sh && echo '===EVALUE===' && grep -n 'def \\|van der\\|corput\\|chunk\\|8192\\|16\\|lot\\|fenetre' work/n2j/evalue_canal.py | head -50 && wc -l work/n2j/evalue_canal.py", "description": "Read traini … [35 caractères tronqués]`

  ```
#!/bin/bash
# Nuit 18→19/12 — N2 142 M sur corpus propre large (GPU0). Pré-enregistré : prereg-n2-large.md
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=0
D=work/nuit-1218/n2-large
mkdir -p "$D"
echo "=== N2 large 142m · $(date '+%F %T') ===" >> "$D/142m_large.log"
~/gpu-env/bin/python work/n2ac/entrainer_rope.py \
  --corpus data/corpus_propre_large/train.txt --canal data/corpus_propre_large/train.canal \
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine 1 \
  --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \
  --sortie "$D/142m_large_8k.pt" --drvm "$D/142m_large_8k.drvm" >> "$D/142m_large.log" 2>&1
code=$?
echo "=== entrainement large fini code $code $(date '+%F %T') ===" >> "$D/142m_large.log"
if [ "$code" -eq 0 ]; then
  bash tools/porte-n2.sh "$D/142m_large_8k.pt" --mode mesure --json "$D/mesure-large.json" > "$D/mesure-large.log" 2>&1
  echo "=== mesure large finie code $? $(date '+%F %T') ===" >> "$D/mesure-large.log"
  ~/gpu-env/bin/python work/n2ac/eval_longueurs.py "$D/142m_large_8k.pt" \
    --longueurs 128,256,512,1024 --rope --val data/corpus_propre \
    --sortie "$D/courbe-large.j
… [588 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,70p' work/n2j/evalue_canal.py", "description": "Read evalue_canal.py head"}`

  ```
#!/usr/bin/env python3
"""evalue_canal.py — PPL avec et sans le canal de structure, par longueur, et au mélange."""
import json, math, pathlib, random, sys
import torch, torch.nn.functional as F
sys.path.insert(0, '.')
from tools.eval_n2_propre import charge, charger_bytes, departs_vdc
from tools.canal_structure import canal as canal_de

CHUNK = 8192


def fenetres(data, canal, n, long, compteur):
    n_chunks = max(1, len(data) // CHUNK)
    xs, cs = [], []
    for k in range(n):
        c = departs_vdc(compteur + k, 1, n_chunks, long)[0]
        debut = c * CHUNK
        marge = min(CHUNK, len(data) - debut) - long - 1
        if marge <= 0:
            continue
        r = departs_vdc(compteur + 10_000_003 + k, 1, marge, long)[0]
        j = debut + r
        xs.append(data[j:j + long])
        cs.append(canal[j:j + long] if canal is not None else torch.zeros(long, dtype=torch.long))
    return torch.stack(xs).cuda(), (torch.stack(cs).cuda() if canal is not None else None)


def ppl(m, data, canal, long=128, n_lots=8, avec_canal=True):
    m.eval(); tot, n = 0.0, 0
    with torch.no_grad():
        for k in range(n_lots):
            x, c = fenetres(data, canal, 16, long + 1, k 
… [1225 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la logique de split (`corpus_propre.py`) et positions des chunks val/test

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'chunk\\|val\\|test\\|split\\|20\\|ecrit\\|write' tools/corpus_propre.py | head -70", "description": "Grep split logic in corpus_propre.py"}`

  ```
2:"""corpus_propre.py — un corpus sans répétition, et un split qui ne fuit pas.
4:POURQUOI. N2.d a mesuré que **32,8 %** des fenêtres du protocole de validation
15:   fenêtre de validation ne peut apparaître dans l'entraînement.
16:2. **Split par chunks contigus.** Le texte nettoyé est découpé en chunks de `--chunk`
17:   octets ; un chunk sur `--val` va en validation, le suivant en test, le reste en
18:   entraînement. Les fenêtres d'évaluation sont tirées **dans** leur fichier : elles ne
21:   validation apparaissent verbatim dans l'entraînement — le chiffre doit être **zéro**.
109:def decoupe(texte: bytes, chunk: int) -> list[bytes]:
110:    return [texte[i:i + chunk] for i in range(0, len(texte), chunk)]
113:def split(chunks: list[bytes], val_un_sur: int, test_un_sur: int):
114:    train, val, test = [], [], []
115:    for i, c in enumerate(chunks):
116:        if i % val_un_sur == val_un_sur - 1:
117:            val.append(c)
118:        elif i % test_un_sur == test_un_sur - 2:  # décalé : sinon val et test se recouvrent
119:            test.append(c)
122:    return b"".join(train), b"".join(val), b"".join(test)
125:def taux_contamination(train: bytes, val: bytes, fenetre: int
… [2243 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '150,280p' tools/corpus_propre.py", "description": "Read corpus_propre split section"}`

  ```
g = 0
        while j - g > 0 and p - g > 0 and val[j - g - 1] == train[p - g - 1]:
            g += 1
        d = 0
        while (j + 129 + d < len(val) and p + 129 + d < len(train)
               and val[j + 129 + d] == train[p + 129 + d]):
            d += 1
        pire = max(pire, g + 129 + d)
    return pire


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default="data/corpus_fr.txt")
    ap.add_argument("--sortie", default="data/corpus_propre")
    ap.add_argument("--manifeste", default="reports/corpus-propre.json")
    ap.add_argument("--fenetre", type=int, default=96)
    ap.add_argument("--chunk", type=int, default=8192)
    ap.add_argument("--val", type=int, default=20)
    ap.add_argument("--test", type=int, default=20)
    ap.add_argument("--verif-max", type=int, default=None,
                    help="borne le nombre de fenêtres vérifiées (gros corpus)")
    a = ap.parse_args()

    source = pathlib.Path(a.source)
    data = source.read_bytes()
    propre, stats = deduit(data, a.fenetre)
    chunks = decoupe(propre, a.chunk)
    train, val, test = split(chunks, a.val, a.test)
    val_chunks = [i for i in range(len(chunks)) if i
… [2251 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des frontières de domaines dans le corpus large et des positions val/test

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,hashlib,pathlib\nd=json.load(open('reports/corpus-propre-large.json'))\nb=pathlib.Path('data/corpus_propre_large/train.txt').read_bytes()\noff=0\nfor s in d['sources']:\n    n=s['octets_retenus']; seg=b … [389 caractères tronqués]`

  ```
data/corpus_propre/train.txt off 0 n 3243167 sha_match True sha 618708de74f6 src_octets 3244858 passages 35732 exclues 21 debut b"L'architecture du cerveau \xe2\x80\x94 " fin b'2 chez le pair, 300 jetons th\n'
data/corpus_litt_propre/train.txt off 3243167 n 15332927 sha_match True sha 303e5f1a91d9 src_octets 15332926 passages 249513 exclues 0 debut b'Au lecteur\n\n  Cette version \xc3\xa9' fin b'embrassant ses enfants.\n\n\nFIN\n'
data/wiki_fr/propre/train.txt off 18576094 n 10481766 sha_match True sha eca7a45a62fb src_octets 186089472 passages 12470 exclues 0 debut b'Antoine Meillet\n\nAntoine Meill' fin b'Chattanoog\n\nVitali Klitschko\n\n'
total 29057860 29057860
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib\nval=pathlib.Path('data/corpus_propre/val.txt').read_bytes()\ntest=pathlib.Path('data/corpus_propre/test.txt').read_bytes()\nprint('val',len(val),'test',len(test))\n# check starts/ends and chunk stru … [429 caractères tronqués]`

  ```
val 180224 test 180224
val debut b", la lecture n'en transf\xc3\xa8re que 0,638, et l'\xc3\xa9cart ne se r\xc3\xa9duit ni par plus\nde" fin b'024 cases, somme du filet) pendant que 1023\nT1 pour la collecte et \xe2\x89\x88900\xc3\x97 pour'
test debut b'guistique \xc2\xbb. Ce niveau existe, il est\nmesurable, il tient en 157 canaux sur 896' fin b'13\xe2\x86\x9248 tests, 11 440\xe2\x86\x9211 901 lignes.\n\nSession fba448b3 \xe2\x80\x94 Tu travailles dans '
shingle 16 val 169555 test 171176 inter 6052
shingle 32 val 177369 test 178707 inter 1078
shingle 64 val 179716 test 179956 inter 172
shingle 128 val 180097 test 180097 inter 0
  ```

### 🤖 Assistant

⏵ Inspection de `departs_vdc`, recouvrement val↔test et statistiques de positions

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n 'def departs_vdc\\|def charger_bytes\\|def charge' tools/eval_n2_propre.py && sed -n '1,70p' tools/eval_n2_propre.py", "description": "Read departs_vdc implementation"}`

  ```
40:def charger_bytes(chemin) -> torch.Tensor:
44:def charge(chemin, device="cuda"):
#!/usr/bin/env python3
"""eval_n2_propre.py — la porte honnête : PPL sur un corpus dédupliqué, et hors domaine.

Le corpus de `data/corpus_propre/` est construit par `tools/corpus_propre.py` : passages
répétés retirés, split par chunks contigus, **zéro fenêtre de validation dans
l'entraînement** (vérifié). Ce script évalue un point de contrôle :

  val / test        : in-domain, fenêtres tirées **dans** un chunk (jamais à cheval sur le
                      collage de deux chunks, qui est un artefact du split) ;
  litterature       : `data/corpus_fr_litterature.txt` (Verne, public domain) — jamais vu ;
  anglais           : `data/corpus_en.txt` (Wikipédia) — jamais vu ;
  wikitext2         : `data/wikitext2_test.txt` — jamais vu ;
  permute           : contrôle négatif, mêmes octets de validation, ordre détruit ;
  decomposition     : PPL des têtes précoces (après 2, 4, 6 blocs) et sans la boucle de
                      pensée — ce que chaque pièce porte, et ce que l'arrêt précoce coûte ;
  longueurs         : PPL à 129, 192, 256, 384, 512 octets — le verrou de longueur, mesuré
                    
… [1613 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, collections, math, unicodedata\nfor p in ['data/corpus_propre/train.txt','data/corpus_propre/val.txt','data/corpus_propre/test.txt']:\n    b=pathlib.Path(p).read_bytes()\n    t=b.decode('utf-8')\n   … [726 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 1179648: invalid start byte
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Vérification UTF-8 et distributions des trois splits (octets)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, collections, math\nfor p in ['data/corpus_propre/train.txt','data/corpus_propre/val.txt','data/corpus_propre/test.txt','data/corpus_propre/dev.txt']:\n    b=pathlib.Path(p).read_bytes()\n    try:\n  … [772 caractères tronqués]`

  ```
data/corpus_propre/train.txt INVALID utf8 at 1179648 b"n\n\xc3\xa9cart de NLL 6\xc3\x97 \x80\x94\nc'est-\xc3\xa0-dire le "
data/corpus_propre/train.txt bytes 3244858 chars 3116177 lines 36292 nonempty 35753 byteH 4.9448 distinct 163 utf8 False
  ascii% 92.6 spaces% 16.07 nl% 1.12 top [("' '", 521449), ("'e'", 327291), ("'t'", 174539), ("'s'", 161785), ("'a'", 152419), ("'r'", 150222)]
data/corpus_propre/val.txt INVALID utf8 at 65535 b"s et deux processus \xe2re. C'est la phrase"
data/corpus_propre/val.txt bytes 180224 chars 172872 lines 1967 nonempty 1940 byteH 4.9516 distinct 146 utf8 False
  ascii% 92.43 spaces% 16.0 nl% 1.09 top [("' '", 28842), ("'e'", 18172), ("'t'", 9644), ("'s'", 8886), ("'a'", 8687), ("'n'", 8389)]
data/corpus_propre/test.txt INVALID utf8 at 114688 b'ocompatible v1) : tr\x97(sx\xc3\x97s) \xe2\x80\x94 deux ar'
data/corpus_propre/test.txt bytes 180224 chars 172882 lines 1974 nonempty 1949 byteH 4.9425 distinct 143 utf8 False
  ascii% 92.36 spaces% 15.88 nl% 1.09 top [("' '", 28626), ("'e'", 18593), ("'t'", 9682), ("'s'", 9103), ("'r'", 8366), ("'n'", 8237)]
data/corpus_propre/dev.txt INVALID utf8 at 49151 b"c. Si l'humain m'arr\xc3est donc l\xc3\xa0 qu'il "
d
… [252 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,80p' tools/vdc.py", "description": "Read Van der Corput sampling helper"}`

  ```
#!/usr/bin/env python3
"""vdc.py — échantillonnage déterministe par van der Corput (base 2).

On n'utilise plus `randint` ni `shuffle` pour choisir les fenêtres : la suite de
van der Corput parcourt [0, 1) en **discrépance faible**. Deux exécutions avec le
même compteur donnent exactement les mêmes indices, sans dépendre d'un état
global de générateur.
"""
from __future__ import annotations


def vdc(i: int, base: int = 2) -> float:
    """i-ème terme de van der Corput dans [0, 1)."""
    if i < 0:
        raise ValueError("l'indice doit être >= 0")
    n, d, r = i, 1, 0.0
    while n:
        n, reste = divmod(n, base)
        d *= base
        r += reste / d
    return r


def ordre_vdc(n: int) -> list[int]:
    """Permutation déterministe de 0..n-1, par valeur de van der Corput."""
    return sorted(range(n), key=lambda i: (vdc(i), i))


def departs_vdc(compteur: int, n: int, borne: int, seq: int) -> list[int]:
    """`n` débuts de fenêtre dans [0, borne), à partir du compteur global."""
    if borne <= 0:
        return [0] * n
    return [min(borne - 1, int(vdc(compteur + j) * borne)) for j in range(n)]
  ```

### 🤖 Assistant

⏵ Statistiques des passages du corpus large (lignes vides, doublons) avant pré-enregistrement

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, hashlib, collections\nb=pathlib.Path('data/corpus_propre_large/train.txt').read_bytes()\nbounds=[('depot',0,3243167),('litt',3243167,18576094),('wiki',18576094,29057860)]\nfor name,a,c in bounds:\n  … [656 caractères tronqués]`

  ```
depot bytes 3243167 lines 36271 blanks 539 passages 35732 dup_passages 590 unique 35142 avg 90.7
litt bytes 15332927 lines 315529 blanks 66016 passages 249513 dup_passages 8970 unique 240543 avg 61.2
wiki bytes 10481766 lines 23475 blanks 11005 passages 12470 dup_passages 34 unique 12436 avg 839.7
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '70,96p' reports/rapport-corpus-propre-large.md && python3 - <<'EOF'\nimport json\nd=json.load(open('reports/corpus-propre-large.json'))\nprint(json.dumps(d.get('exclusion_contamination'),ensure_ascii=False)[:800])\nprint(json … [252 caractères tronqués]`

  ```
2. **Échantillon wiki borné** : 10 Mio sur 186 Mo (5,6 %), en 5 blocs contigus répartis ; ces blocs
   peuvent être localement corrélés (ordre alphabétique des titres) et ne représentent pas tout le wiki.
3. **Mélange de domaines** : 52,8 % littérature, 36,1 % wiki, 11,2 % dépôt. Un gain de PPL sur
   `data/corpus_propre/{val,test}` confondrait donc volume, propreté et déplacement de domaine ; le probe
   brut `data/corpus_fr_litterature.txt` d'`eval_n2_propre.py` est largement vu. Le probe littérature
   tenu à l'écart est `data/corpus_litt_propre/val.txt` (split d'origine, contamination 0/3 000 au
   manifeste `corpus-litt-propre.json`), non revérifié ici.
4. **Non testé** : entraînement N2 (aucun pas, CPU uniquement), autres probes OOD (anglais, wikitext2),
   et réutilisation par un entraîneur qui attend val/test dans le même répertoire (`data/corpus_propre/`
   reste la référence à passer séparément).

## Prochaine action

Entraîner N2 (même recette 142m_rope, 8 000 pas, prior q28) sur
`data/corpus_propre_large/train.txt` + `train.canal`, évaluer sur `data/corpus_propre/{val,test}` et
`data/corpus_litt_propre/val.txt` inchangés, et comparer au **2,6835** de la fiche 142m.

```
… [2255 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement avant toute génération du sous-corpus

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md", "content": "# Pré-enregistrement — diagnostic N2 large (audit split + sous-corpus apparié 3,24 Mo)\n\n- **Horodatage** : 2026-12-19 (écrit avant toute génération de `data/corpus_propre_large_ … [7588 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lecture de la fin de `verifie_contamination.py` pour ses options et sortie JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '72,170p' tools/verifie_contamination.py", "description": "Read rest of verifie_contamination.py"}`

  ```
def doublons_entre(train: pathlib.Path, autres: list[pathlib.Path], taille: int = 0) -> dict:
    vus: set[str] = set()
    n_train = 0
    for t in troncons(train, taille):
        vus.add(hache(t))
        n_train += 1
    resultat = {"train_troncons": n_train, "par_split": {}}
    for autre in autres:
        n = 0
        dup = 0
        for t in troncons(autre, taille):
            n += 1
            if hache(t) in vus:
                dup += 1
        resultat["par_split"][autre.name] = {"troncons": n, "doublons": dup,
                                             "taux": round(dup / max(n, 1), 6)}
    return resultat


def recouvrement(train: pathlib.Path, eval_: pathlib.Path, fenetre: int,
                 pas: int, echantillon: int) -> dict:
    with eval_.open("rb") as f:
        texte = f.read()
    if len(texte) <= fenetre:
        return {"fichier": eval_.name, "fenetres": 0, "trouvees": 0, "taux": 0.0}
    positions = list(range(0, len(texte) - fenetre, pas))
    if echantillon and len(positions) > echantillon:
        pas_ech = max(len(positions) // echantillon, 1)
        positions = positions[::pas_ech][:echantillon]
    trouvees = 0
    with train.open("rb") as f, 
… [2012 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -c \"import numpy, sys; print(numpy.__version__)\" 2>&1; nproc; python3 --version; ls tools/tests/ | grep -i n2 | head", "description": "Check environment and existing n2 tests"}`

  ```
2.5.3
40
Python 3.13.18
test_n2_plongement_probe.py
test_n2_plongement.py
test_porte_n2.py
  ```

### 🤖 Assistant

⏵ Prototype de la métrique hors modèle n-gramme d'octets (ordre 4) val vs test

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, time, math, sys\nsys.path.insert(0,'.')\nfrom tools.vdc import departs_vdc\nt0=time.time()\ntrain=pathlib.Path('data/corpus_propre/train.txt').read_bytes()\nval=pathlib.Path('data/corpus_propre/val. … [2738 caractères tronqués]`

  ```
ordre ctx 1 ctxs 163 t 2.94
ordre ctx 2 ctxs 4681 t 5.58
ordre ctx 3 ctxs 35955 t 8.55
train built 8.55
val 2.2843 bits 4.8713 t 8.94
test 2.2801 bits 4.8572 t 9.38
val_shuffle 15.1339
  ```

### 🤖 Assistant

⏵ Analyse appariée sur chunks et fenêtres d'évaluation exactes (L=1024)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, math, sys, collections, zlib, bz2\nsys.path.insert(0,'.')\nfrom tools.vdc import departs_vdc\nval=pathlib.Path('data/corpus_propre/val.txt').read_bytes()\ntest=pathlib.Path('data/corpus_propre/test. … [858 caractères tronqués]`

  ```
n_chunks 22
chunks distinct 22 counts [(0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 5), (6, 6), (7, 6), (8, 6), (9, 6), (10, 5), (11, 6), (12, 6), (13, 6), (14, 6), (15, 6), (16, 5), (17, 6), (18, 6), (19, 6), (20, 6), (21, 5)]
offsets unique 128 debut [5413, 91047, 45478, 133798, 22693, 106983, 69606, 157926] fin [48109, 131097, 85528, 173848]
cross_chunk 0
per chunk {0: 6, 1: 6, 2: 6, 3: 6, 4: 6, 5: 5, 6: 6, 7: 6, 8: 6, 9: 6, 10: 5, 11: 6, 12: 6, 13: 6, 14: 6, 15: 6, 16: 5, 17: 6, 18: 6, 19: 6, 20: 6, 21: 5}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, math, sys, collections, zlib, bz2, random\nsys.path.insert(0,'.')\nfrom tools.vdc import departs_vdc\ntrain=pathlib.Path('data/corpus_propre/train.txt').read_bytes()\nval=pathlib.Path('data/corpus_p … [3434 caractères tronqués]`

  ```
windows val CE mean 2.2758 test 2.3249 diff(test-val) 0.04912
test<val windows 67 /128; median diff -0.0112
mean diff by chunk:
0 n 6 val_mean 2.2148 diff -0.0362
1 n 6 val_mean 2.2536 diff 0.0175
2 n 6 val_mean 2.4108 diff -0.26724
3 n 6 val_mean 2.3811 diff 0.02873
4 n 6 val_mean 2.2169 diff -0.0609
5 n 5 val_mean 2.0856 diff 0.08687
6 n 6 val_mean 2.1026 diff 0.4988
7 n 6 val_mean 2.2588 diff -0.1084
8 n 6 val_mean 2.1932 diff 0.05289
9 n 6 val_mean 2.3197 diff -0.11063
10 n 5 val_mean 2.4902 diff -0.19354
11 n 6 val_mean 2.2918 diff -0.03934
12 n 6 val_mean 2.0273 diff 0.23262
13 n 6 val_mean 2.2678 diff 1.27879
14 n 6 val_mean 2.1936 diff -0.05863
15 n 6 val_mean 2.3491 diff -0.19374
16 n 5 val_mean 2.3777 diff -0.1609
17 n 6 val_mean 2.2556 diff 0.10352
18 n 6 val_mean 2.2499 diff -0.01917
19 n 6 val_mean 2.3599 diff 0.16488
20 n 6 val_mean 2.3623 diff -0.22419
21 n 5 val_mean 2.4571 diff 0.01387
chunk full mean val 2.2819 test 2.2778 diff -0.00407 test<val 11 /22
val zlib 68647 bz2 57138 ratio z 0.3809
test zlib 69837 bz2 57288 ratio z 0.3875
empirical H 1 val 4.9516 test 4.9425 train 4.9448
empirical H 2 val 3.5196 test 3.5057 train 3.5533
empirical H 3 val 2.6402 test 2.64
… [64 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des fenêtres d'évaluation extrêmes (chunks 6 et 13) et de leur contenu

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, sys\nsys.path.insert(0,'.')\nfrom tools.vdc import departs_vdc\nval=pathlib.Path('data/corpus_propre/val.txt').read_bytes()\ntest=pathlib.Path('data/corpus_propre/test.txt').read_bytes()\nCHUNK=8192 … [751 caractères tronqués]`

  ```
c 13 compteur 5 offset 106983 off_in_chunk 487
  val  b'\xe2\x88\x9260,9 %), les\n16: En une ligne : la trace DRVF v1 co\xc3\xbbte 6'
  test b'esure de performance. Il se lit seul : chaque notion est d\xc3\xa9'
c 6 compteur 10 offset 54118 off_in_chunk 4966
c 6 compteur 18 offset 53894 off_in_chunk 4742
c 13 compteur 25 offset 108103 off_in_chunk 1607
  val  b'es DRAVE, histoire du renommage dans docs/histoire.md). Le d'
  test b"e multi-t\xc3\xaates)')]\n3. Formats, quantification, encodage 27 e"
c 6 compteur 50 offset 54006 off_in_chunk 4854
c 13 compteur 57 offset 108215 off_in_chunk 1719
  val  b't \xe2\x80\x94 les chemins ci-dessous sont ceux\n16: drave-core est un'
  test b"tNet b1.58'), ('GGUF (GPT-Generated Unified Format)', 'ggml "
c 13 compteur 69 offset 107039 off_in_chunk 543
  val  b'te 6,04 octets par neurone actif quand\n17: le transport en c'
  test b' d\xc3\xa9finie sur place, et\n7: chaque d\xc3\xa9finition renvoie au fic'
c 6 compteur 82 offset 53950 off_in_chunk 4798
c 13 compteur 89 offset 108159 off_in_chunk 1663
  val  b"Le dossier\n9: > de travail, lui, s'appelle encore Qtrinet \xe2\x80"
  test b"27 entr\xc3\xa9es D\xc3\x89SORDRE: [('b/poids (bits par poids)
… [1576 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôles de contamination croisée, doublons de lignes et shingles val↔test/train

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport pathlib, sys, time\nsys.path.insert(0,'.')\nt0=time.time()\nval=pathlib.Path('data/corpus_propre/val.txt').read_bytes()\ntest=pathlib.Path('data/corpus_propre/test.txt').read_bytes()\ntrain=pathlib.Path('dat … [2382 caractères tronqués]`

  ```
val-test k 16 (6052, 8473, 0.04702)
val-test k 32 (1078, 1198, 0.00665)
val-test k 64 (172, 172, 0.00095)
val-test k 96 (0, 0, 0.0)
val-test k 128 (0, 0, 0.0)
train vs k 32 val shared uniq 19185 trainpos 27641 test shared uniq 19302 trainpos 27874
train vs k 64 val shared uniq 4431 trainpos 5594 test shared uniq 4574 trainpos 5679
train vs k 96 val shared uniq 0 trainpos 0 test shared uniq 0 trainpos 0
train vs k 128 val shared uniq 0 trainpos 0 test shared uniq 0 trainpos 0
t 7.56
lines val 1940 uniq 1915 test 1949 uniq 1939 train 35753 uniq 35159
shared lines val-test 6 bytes>=64 0
shared val-train 28 test-train 24
val internal dup occurrences 25
test internal dup occurrences 10
train internal dup occurrences 594
longest common substring val-test 94
valpos 169523 testpos 64291 b'Question (registre des manques, M8) : \xc2\xab le d\xc3\xa9faut de sauvegarde du variant log-normal \xe2\x80\x94 le'
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/verifie_contamination.py --train data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 | head -40 && echo '---reverse---' && python3 tool … [543 caractères tronqués]`

  ```
{
 "train": "data/corpus_propre/val.txt",
 "doublons_entre_splits": {
  "train_troncons": 1617,
  "par_split": {
   "test.txt": {
    "troncons": 1641,
    "doublons": 0,
    "taux": 0.0
   }
  }
 },
 "recouvrement_eval": [
  {
   "fichier": "test.txt",
   "fenetre": 128,
   "fenetres": 2814,
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
---reverse---
{
 "train": "data/corpus_propre/test.txt",
 "doublons_entre_splits": {
  "train_troncons": 1641,
  "par_split": {
   "val.txt": {
    "troncons": 1617,
    "doublons": 0,
    "taux": 0.0
   }
  }
 },
 "recouvrement_eval": [
  {
   "fichier": "val.txt",
   "fenetre": 128,
   "fenetres": 2814,
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
---train---
{
 "train": "data/corpus_propre/train.txt",
 "doublons_entre_splits": {
  "train_troncons": 29371,
  "par_split": {
   "val.txt": {
    "troncons": 1617,
    "doublons": 13,
    "taux": 0.00804
   },
   "test.txt": {
    "troncons": 1641,
    "doublons": 6,
    "taux": 0.003656
   }
  }
 },
 "recouvrement_eval": [
  {
   "fichier": "val.txt",
   "fenetre": 128,
   "fenetres": 2814,
   "trouvees": 0,
   "taux": 0.0
  },
  {
   "fichier": "test.txt",
   "fenetre": 128,
   "fenetres": 2814,
   "trouve
… [31 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'import `tools` et écriture de l'outil de diagnostic

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && ls tools/__init__.py tools/tests/__init__.py 2>&1; grep -n \"sys.path\" tools/corpus_propre_large.py | head", "description": "Check tools package init and sys.path usage"}`

  ```
ls: cannot access 'tools/__init__.py': No such file or directory
ls: cannot access 'tools/tests/__init__.py': No such file or directory
  ```

### 🤖 Assistant

⏵ Écriture de `tools/n2_large_diagnostic.py` (audit split + construction sous-corpus)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_large_diagnostic.py", "content": "#!/usr/bin/env python3\n\"\"\"n2_large_diagnostic.py — audit du split val/test propre et sous-corpus apparié 3,24 Mo.\n\nCPU uniquement. Deux fonctions :\n1. auditer() : tailles, sha256, contami … [36931 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_large_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Écriture des tests légers de l'outil

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_large_diagnostic.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n2_large_diagnostic.py — tests légers (CPU) du diagnostic N2 large.\"\"\"\nfrom __future__ import annotations\n\nimport hashlib\nimport json\nimport … [9007 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_large_diagnostic.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests et compilation de l'outil

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 -m py_compile tools/n2_large_diagnostic.py tools/tests/test_n2_large_diagnostic.py && python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py 2>&1 | tail -30", "description": "Compile and run new tests"}`

  ```
.........                                                                [100%]
9 passed in 0.28s
  ```

### 🤖 Assistant

⏵ Exécution complète de l'outil (audit + génération sous-corpus + JSON)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 tools/n2_large_diagnostic.py tout > work/n2-large-diagnostic/sortie-tout.txt 2> work/n2-large-diagnostic/sortie-tout.err; code=$?; echo EXIT=$code; tail -60 work/n2-large-diagnostic/sortie-tout.txt; echo '---ERR---'; tai … [132 caractères tronqués]`

  ```
EXIT=0
     "n": 6,
     "val_moy_bits": 2.102582,
     "test_moy_bits": 2.601384,
     "diff_moy_test_moins_val_bits": 0.498802
    },
    {
     "chunk": "2",
     "n": 6,
     "val_moy_bits": 2.410796,
     "test_moy_bits": 2.143559,
     "diff_moy_test_moins_val_bits": -0.267237
    }
   ]
  }
 },
 "sous_corpus_resume": {
  "train_octets": 3244855,
  "train_sha256": "d66aed6cf460cfc0c8adf1e4a9f7299497d115c9b5885da958ee69b3c85337e9",
  "passages": 32461,
  "canal_octets": 3244855,
  "canal_sha256": "6e7ac741e4979c380d864470ff98ad4b27ce249242e5cf12e76e9b53c8b6ebcb",
  "contamination_passe": true,
  "domaines": [
   {
    "domaine": "depot",
    "quota_octets": 362161,
    "lignes_source": 36271,
    "passages_non_vides": 35732,
    "passages_uniques": 35142,
    "passages_retenus": 3912,
    "octets_disponibles_uniques": 3216007,
    "octets_retenus": 362160,
    "manque_octets": 1
   },
   {
    "domaine": "litterature",
    "quota_octets": 1712210,
    "lignes_source": 315529,
    "passages_non_vides": 249513,
    "passages_uniques": 240543,
    "passages_retenus": 27157,
    "octets_disponibles_uniques": 15154589,
    "octets_retenus": 1712209,
    "manque_octets": 1
   },
   
… [443 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des résultats JSON, du canal et de l'intégrité des sources

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,pathlib,hashlib\nd=json.load(open('reports/n2-large-diagnostic.json'))\na=d['audit_split']\nprint('schema',d['schema'],'json_bytes',pathlib.Path('reports/n2-large-diagnostic.json').stat().st_size)\nprin … [2902 caractères tronqués]`

  ```
schema n2-large-diagnostic/v1 json_bytes 49925
stats {'train': (3244858, 35753, False, 5, 4.944788, 92.597, 88.41, 80.0, 173), 'val': (180224, 1940, False, 1, 4.951552, 92.429, 90.62, 82, 173), 'test': (180224, 1949, False, 1, 4.942461, 92.358, 90.3, 82.0, 171)}
utf8 val/train {'train': (1179648, 5), 'val': (65535, 1), 'test': (114688, 1)}
contam outil:
  val_vers_test eval [('test.txt', 2814, 0)] doublons {'test.txt': (1641, 0)}
  test_vers_val eval [('val.txt', 2814, 0)] doublons {'val.txt': (1617, 0)}
  train_vers_val_test eval [('val.txt', 2814, 0), ('test.txt', 2814, 0)] doublons {'val.txt': (1617, 13), 'test.txt': (1641, 6)}
shingles val-test [(16, 6052, 8473, 0.047018), (32, 1078, 1198, 0.006648), (64, 172, 172, 0.000955), (96, 0, 0, 0.0), (128, 0, 0, 0.0)]
shingles train [(32, {'val': (19185, 27641), 'test': (19302, 27874)}), (64, {'val': (4431, 5594), 'test': (4574, 5679)}), (96, {'val': (0, 0), 'test': (0, 0)}), (128, {'val': (0, 0), 'test': (0, 0)})]
lcs {'longueur': 94, 'position_a': 169523, 'position_b': 64291, 'echantillon': 'Question (registre des manques, M8) : « le défaut de sauvegarde du variant log-normal — le'}
lignes {'val_test': {'a_non_vides': 1940, 'a_unique
… [5277 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification JSON strict, état git, nettoyage éventuel des caches et test de non-régression

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport json,pathlib\ntxt=pathlib.Path('reports/n2-large-diagnostic.json').read_text(encoding='utf-8')\ndef rej(x): raise ValueError(x)\nd=json.loads(txt,parse_constant=rej)\nprint('json strict ok, keys',list(d.keys … [464 caractères tronqués]`

  ```
json strict ok, keys ['schema', 'preregistrement', 'audit_split', 'sous_corpus_3mo', 'comparaison', 'fichiers_produits']
NaN False
Infinity False
-Infinity False
--- git status ---
?? reports/n2-large-diagnostic.json
?? reports/rapport-r21-entites-bruitees.md
?? tools/n2_large_diagnostic.py
?? tools/r21_entites_bruitees.py
?? tools/r22_store.py
?? tools/tests/test_n2_large_diagnostic.py
?? tools/tests/test_r21_entites_bruitees.py
--- tests ---
.........                                                                [100%]
9 passed in 0.25s
--- canal ref check? quick sha ---
d66aed6cf460cfc0c8adf1e4a9f7299497d115c9b5885da958ee69b3c85337e9  data/corpus_propre_large_3mo/train.txt
6e7ac741e4979c380d864470ff98ad4b27ce249242e5cf12e76e9b53c8b6ebcb  data/corpus_propre_large_3mo/train.canal
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-n2-large-diagnostic.md`

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large-diagnostic.md", "content": "# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo\n\n> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zér … [13962 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large-diagnostic.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction d'une valeur de reste de chunk dans la fiche et vérification des 10 premières lignes

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large-diagnostic.md", "old_string": "| `train.txt` | 3 244 858 | `8a1856022ed5eb58…` | 36 291 / 35 753 | 396 + 154 o | invalide (5 U+FFFD) | 4,9448 | 92,597 |", "new_string": "| `train.txt` | 3 244 858 | `8a1856022ed5e … [95 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large-diagnostic.md has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,12p' reports/rapport-n2-large-diagnostic.md && echo '---' && wc -l reports/rapport-n2-large-diagnostic.md && python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py && python3 - <<'EOF'\nimport json\nd=json.load(open(' … [610 caractères tronqués]`

  ```
# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo

> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zéro » pour les fragments < 96 o (172 shingles de 64 o val↔test, 13/1 617 + 6/1 641 lignes ≥ 64 o partagées avec train) ; alertes test ≤ val non expliquée par une facilité intrinsèque robuste (métriques hors modèle mixtes, écart neural −0,8 %).
> **Chiffre** : val = test = **180 224 o** (22 chunks de 8 192 o) ; train **3 244 858 o** ; contamination outil **0/2 814** partout ; LCS val↔test **94 o** ; n-gramme ordre 4 : val **2,2843** / test **2,2801** bits/octet (fichiers), fenêtres L1024 **2,2758** / **2,3249** (moyenne test plus haute, médiane −0,0112) ; sous-corpus **3 244 855 o**, **32 461 passages**, canal **3 244 855 o**.
> **Mesure** : `python3 tools/n2_large_diagnostic.py tout` (60 s CPU, JSON strict `reports/n2-large-diagnostic.json`, 49 925 o) ; contamination via `tools/verifie_contamination.py --fenetre 128 --pas 64 --echantillon 0` ; contrôle canal `tools/canal_structure.py` (sans `--frontieres`) ; tests `python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py` → **9 passed** (0,25 s).
> **
… [3004 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat complet à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N2 large diagnostic terminé (CPU, 60 s, aucun fichier existant modifié, aucun commit/git add).\n\nFAITS/CHIFFRES\n- Audit split data/corpus_propre : val=test=180 224 o (22 chunks de 8 192 o). Règle du manifeste : test i%20==18, val i%2 … [3911 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final N2 large — audit split et sous-corpus apparié 3,24 Mo
1. Fait — audit split : val=test=180 224 o (22 chunks de 8 192 o, paires adjacentes test→val), 0/2 814 contamination outil partout, LCS val↔test 94 o, 172 shingles partagés à 64 o mais 0 à 96/128 o ; métrique n-gramme hors modèle mixte (fichiers −0,0042 bit, fenêtres éval +0,0491 bit moyen, médiane −0,0112) → pas de preuve robuste de test intrinsèquement plus facile ; sous-corpus 3 244 855 o, 32 461 passages, proportions 11,16/52,77/36,07 %, 0/2 814 val et test.
2. Fichiers — `tools/n2_large_diagnostic.py`, `tools/tests/test_n2_large_diagnostic.py`, `reports/rapport-n2-large-diagnostic.md`, `reports/n2-large-diagnostic.json` (strict, 49 925 o), `data/corpus_propre_large_3mo/{train.txt,train.canal}`, `work/n2-large-diagnostic/preregistrement.md` (sha `22df0f8c…`).
3. Mesure — `python3 tools/n2_large_diagnostic.py tout` → exit 0 en 60 s CPU, JSON strict re-parsé sans NaN/Infinity ; `python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py` → 9 passed (0,25 s) ; sous-corpus sha256 `d66aed6c…`, canal `6e7ac741…` (classes 0–4).
4. Contrôle négatif — permutation des octets de val : CE 15,1339 vs 2,2843 bits/o (+12,85) → sensible ; injection d'une fenêtre exacte de 128 o : 1/9 trouvée avant retrait, 0/9 après ; seconde génération du sous-corpus : sha256 identique ; si l'injection n'était pas trouvée ou si la permutation ne faisait pas exploser la CE, le contrôle échouerait.
5. Ce qui pourrait le rendre faux — n-gramme d'octets ≠ modèle neural (écarts minimes, signes opposés, chunk 13 outlier +1,279) ; contrôle exact seulement ≥96 o, fragments courts et paraphrases non couverts ; sous-corpus dédupliqué sans lignes vides, donc différent structurellement du large ; 8 000 pas n'isolent pas 29 Mo × 10 époques.
6. Limites — aucun entraînement exécuté ; un seul seed/lr ; 128 fenêtres d'évaluation seulement ; `corpus_litt_propre/val.txt` et probes OOD non testés ; PPL ≠ lecture ; canal vérifié en longueur/classes mais split source non régénéré.
7. Prochaine action — lancer la commande GPU pré-enregistrée (142 M q28, 8 000 pas, graine 1, `work/n2-large-diagnostic/run-3mo`), comparer val/test/courbe à la référence 2,6835/2,7368 et au large 3,0255/3,0011, appliquer les règles pré-enregistrées et voir si test ≤ val se reproduit.
8. Diff d'état — « N2 large diagnostic : split val/test 0 contamination ≥96 o mais 172 shingles 64 o val↔test ; métriques hors modèle mixtes, test≤val non expliqué ; sous-corpus apparié 3,24 Mo (32 461 passages, canal, 0/2 814) prêt ; prochaine action : lancer run GPU 8k et comparer 2,6835/2,7368 et 3,0255/3,0011. »
9. Commit — aucun (aucun `git add`, aucun fichier existant modifié).
10. Blocage — aucun.

