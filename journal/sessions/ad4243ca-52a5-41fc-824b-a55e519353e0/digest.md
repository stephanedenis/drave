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

