# Session DSH — relecture

- identifiant : `edda3594-0c98-4a93-b187-b3e6bb7ecf18`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-01 14:50:46
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/, tools/ (le script de porte) et work/.

MISSION : construire et mesurer la **porte propre de N2** — le mètre RoPE sur le corpus propre à 1 024 octets.

CONTEXTE : `reports/rapport-etat-n2.md` : la porte est **2,7856** (PPL) contre le seuil **2,5** (0,29 d'écart) ; le mètre est `work/n2ac/eval_longueurs.py` (usage : `PYTHONPATH=. ~/gpu-env/bin/python work/n2ac/eval_longueurs.py <point.pt> --longueurs 1024 --rope --val data/corpus_propre`) ; le corpus `data/corpus_propre/` (val.txt/val.canal 180 Ko) ; les checkpoints dans `work/n2ac/` (34 M `mix1024-*`, sidecars `.pt.json`). La fiche propose `tools/porte-n2.sh` (non-régression ≤ 2,80, seuil 2,5 en mode chantier, ~30–40 s GPU). Attention : le mètre `eval_n2_propre.py` (absolu) ne mesure pas la même chose que le mètre RoPE — utilise `eval_longueurs.py --rope`, et vérifie la cohérence du chiffre avec 2,7856.

À FAIRE :
1. Retrouver le checkpoint **34 M RoPE** qui donne **2,7856** sur `data/corpus_propre` à 1 024 (parmi `work/n2ac/*.pt` ; les sidecars aident) et le reproduire (deux exécutions identiques ; contrôle permuté si le mètre le permet).
2. Écrire `tools/porte-n2.sh` : prend un checkpoint, mesure la PPL à 1 024 sur `data/corpus_propre`, compare aux seuils (2,80 non-régression, 2,5 chantier), code 0/1, JSON de sortie ; en-tête documenté (usage, dépendances `work/` et `data/` non suivies). Teste-le.
3. Mesure aussi le **palier 1** (`mix1024-100m-palier1.pt`) avec le **même** mètre et le même corpus : donne le chiffre, mais **ne le compare pas** à 2,5 sans dire que son corpus d'entraînement diffère (son PPL val est 3,02 sur son propre corpus) — nomme la limite.
4. Écris `reports/rapport-porte-n2.md` + `reports/porte-n2.json` ; time-box 75 min.

Rends : les PPL mesurées, le code de la porte, les fichiers, la commande exacte, ce qui pourrait être faux.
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

⏵ Cadrage de la mission et inventaire des checkpoints N2 disponibles

Je commence par l'inventaire du dépôt et des checkpoints, puis je vérifie le mètre.

- **bash** `{"command": "ls -la work/n2ac/ 2>/dev/null | head -60; echo \"---\"; ls -la data/corpus_propre/ 2>/dev/null; echo \"---\"; ls reports/ | head -40", "description": "Inventaire checkpoints, corpus, reports", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
total 10612268
drwxr-xr-x. 1 stephane stephane     11002 22 nov 05:17 .
drwxr-xr-x. 1 stephane stephane      6204  1 déc 12:10 ..
-rw-r--r--. 1 stephane stephane 137224476  2 nov 17:31 absolu-pos1152.drvm
-rw-r--r--. 1 stephane stephane     21807  2 nov 17:31 absolu-pos1152.log
-rw-r--r--. 1 stephane stephane 137248740  2 nov 17:30 absolu-pos1152.pt
-rw-r--r--. 1 stephane stephane       561  2 nov 17:31 absolu-pos1152.pt.json
-rw-------. 1 stephane stephane      2763  2 nov 21:05 agrege_fenetre.py
-rw-r--r--. 1 stephane stephane      1680  2 nov 23:31 agrege_production.py
-rw-------. 1 stephane stephane      3151  2 nov 18:50 agrege_r11.py
-rw-r--r--. 1 stephane stephane  47283932  3 nov 04:04 cap-1147m-128.drvm
-rw-r--r--. 1 stephane stephane     35105  3 nov 04:04 cap-1147m-128.log
-rw-r--r--. 1 stephane stephane  47308063  3 nov 04:04 cap-1147m-128.pt
-rw-r--r--. 1 stephane stephane       505  3 nov 04:04 cap-1147m-128.pt.json
-rw-r--r--. 1 stephane stephane  47283932  3 nov 03:33 cap-1147m-512.drvm
-rw-r--r--. 1 stephane stephane      9444  3 nov 03:33 cap-1147m-512.log
-rw-r--r--. 1 stephane stephane  47308063  3 nov 03:33 cap-1147m-512.pt
-rw-r--r--. 1 stephane stephane      
… [4568 caractères tronqués]
  ```

- **bash** `{"command": "git status --short | head -40; echo \"---\"; git log --oneline -5", "description": "État git du dépôt", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
M journal/2026-11-28/README.md
 M journal/2026-11-28/attention.md
 M journal/2026-11-28/docs.md
 M journal/2026-11-28/memoire.md
 M journal/2026-11-28/mesures.md
 M journal/2026-11-28/modele.md
 M journal/2026-11-28/moteur.md
 M journal/2026-11-28/portes.md
 M journal/README.md
 M journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md
 M journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/rapport.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md
 M journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/INDEX.md
 M tools/or_roles_adjudication.py
 M tools/or_roles_second.py
 M tools/pensee/operateurs.py
 m tools/structures
 M tools/tests/linguistique/qualifier_quatre_modes.py
 M tools/tests/linguistique/qualifier_tagger_612.py
 M tools/tests/linguistique/qualifier_tagger_h50.py
 M tools/tests/test_banc_performance.py
 M tools/tests/test_tagger_api.py
 M tools/verifier_faq.py
?? journal/sessions/36f6c4ab-e16b-4c84-bd1c-5ef55239dba4/
?? journal/sessions/c3ec41b7-cda6-4d5a-9026-51347547eb39/
?? reports/banc-generation-q11.json
?? reports/banc-generation-q12.json
?? reports/banc-generation-q13.json
?? rep
… [1040 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche des checkpoints mix1024-* et de leurs sidecars

- **bash** `{"command": "ls -la work/n2ac/ | grep -i 'mix1024'; echo \"===\"; ls -la work/n2ac/*.pt | wc -l; echo \"===\"; du -sh work/n2ac 2>/dev/null", "description": "Lister les checkpoints mix1024", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-r--r--. 1 stephane stephane       427  3 nov 02:51 eval-mix1024-30k.json
-rw-r--r--. 1 stephane stephane       426  3 nov 17:29 eval-mix1024-60k.json
-rw-r--r--. 1 stephane stephane       427  2 nov 21:56 eval-mix1024-7.5k.json
-rw-r--r--. 1 stephane stephane       252  3 nov 18:38 miroir-mix1024-60k.json
-rw-r--r--. 1 stephane stephane 293486236 21 nov 22:50 mix1024-100m-30k.drvm
-rw-r--r--. 1 stephane stephane 293510446 21 nov 22:50 mix1024-100m-30k.pt
-rw-r--r--. 1 stephane stephane       731 21 nov 22:50 mix1024-100m-30k.pt.json
-rw-r--r--. 1 stephane stephane 293509850 22 nov 00:54 mix1024-100m-3k.pt
-rw-r--r--. 1 stephane stephane 293485916 17 nov 09:57 mix1024-100m.drvm
-rw-r--r--. 1 stephane stephane 293486236 22 nov 05:17 mix1024-100m-palier1-3k.drvm
-rw-r--r--. 1 stephane stephane 293511441 22 nov 05:17 mix1024-100m-palier1-3k.pt
-rw-r--r--. 1 stephane stephane       749 22 nov 05:17 mix1024-100m-palier1-3k.pt.json
-rw-r--r--. 1 stephane stephane 293486236 22 nov 04:40 mix1024-100m-palier1.drvm
-rw-r--r--. 1 stephane stephane 293510978 22 nov 04:40 mix1024-100m-palier1.pt
-rw-r--r--. 1 stephane stephane       747 22 nov 04:40 mix1024-100m-palier1.pt.json
-rw-r--r--. 1
… [1178 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' work/n2ac/eval_longueurs.py 2>/dev/null || echo ABSENT", "description": "Lire le mètre eval_longueurs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""eval_longueurs.py — la courbe de longueur d'un point de contrôle (absolu ou RoPE).

Le mètre est celui de N2 (`work/n2j/evalue_canal.py`) : canal fourni, fenêtres Van der Corput
dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle
longueur, y compris **1 000 octets** (la porte R1.1).

Usage :
  PYTHONPATH=. ~/gpu-env/bin/python work/n2ac/eval_longueurs.py <point.pt> \
      --longueurs 128,256,512,1000 [--rope] [--val data/wiki_fr/propre]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

sys.path.insert(0, ".")
sys.path.insert(0, "work/n2j")

import torch  # noqa: E402

from tools.eval_n2_propre import charge, charger_bytes  # noqa: E402
import evalue_canal as ec  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("point")
    ap.add_argument("--longueurs", default="128,256,512")
    ap.add_argument("--rope", action="store_true")
    ap.add_argument("--val", default="data/wiki_fr/propre")
    ap.add_argument("--sortie", default=None)
    a = ap.parse_args()

    if a.rope:
        from work.n2ac.rope_model import charge_rope
        m = ch
… [732 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des sidecars et du rapport d'état N2

- **bash** `{"command": "for f in work/n2ac/mix1024-*.pt.json; do echo \"### $f\"; cat \"$f\"; echo; done", "description": "Lire tous les sidecars mix1024", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
### work/n2ac/mix1024-100m-30k.pt.json
{
 "modele": "drave-n0",
 "parametres": 73366568,
 "corpus": "data/wiki_mix/propre/train.txt",
 "octets": 1017487092,
 "val": "fin du train",
 "octets_train": 966612738,
 "octets_val": 50874354,
 "epingle": "fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f",
 "pas": 30000,
 "seq": 1024,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "perte_finale": 1.1791338920593262,
 "ppl_val": 2.940632766656191,
 "jetons_val": 65536,
 "tetes": false,
 "precision_main": 0.67645263671875,
 "precision_early": [
  0.001708984375,
  0.004180908203125,
  0.0020751953125
 ],
 "drvm": "work/n2ac/mix1024-100m-30k.drvm",
 "sha256_drvm": "f6e9a80152b7a98f724430fa04514313d5bebc91c4bcf76a312f793f64d066cd",
 "duree_s": 8758.927411794662
}

### work/n2ac/mix1024-100m-palier1-3k.pt.json
{
 "modele": "drave-n0",
 "parametres": 73366568,
 "corpus": "data/corpus_wiki_fr_palier1/train.txt",
 "octets": 3691727067,
 "val": "fin du train",
 "octets_train": 3507140714,
 "octets_val": 184586353,
 "epingle": "fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f",
 "pas": 3000,
 "seq": 1024,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "perte_finale": 1.846905469894
… [3448 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/rapport-etat-n2.md 2>/dev/null && sed -n '1,160p' reports/rapport-etat-n2.md", "description": "Lire le rapport d'état N2", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-------. 1 stephane stephane 19539  6 nov 22:21 reports/rapport-etat-n2.md
# N2 — l'état du chantier et de sa porte : inventaire, vérification, proposition

> **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-11-06 · **Verdict** :
> N2 n'a **pas** de porte unique dans la passe : sa rouge est une **mesure** — **2,7856** de PPL
> sur le corpus propre à 1 024 octets contre la porte **< 2,5**, soit **0,29** en validation
> (**0,36** en test). Le mètre est **reproductible** (2,7856 / 2,8566 à l'identique, contrôle
> permuté **1 692,39**, deux exécutions égales) et tient en **12 s** de GPU. `tools/eval_n2_propre.py`
> **tourne** sur le checkpoint le plus récent mais **ne le mesure pas** : il charge l'architecture à
> positions **absolues** et rend **12,91** (pire que l'uniforme, 5,55) là où le mètre RoPE rend
> **4,63** ; sur le checkpoint de la porte, **8,02** contre **2,97** à 128 octets. Une
> `tools/porte-n2.sh` est **proposable** : non-régression **≤ 2,80** par défaut, seuil **2,5** en
> mode chantier, **~30–40 s** de GPU, dépendante de `work/` et `data/` **non suivis**.

## La question

Trois choses à établir, sans code : (1) **ce qui existe** — checkpoints, r
… [9823 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du checkpoint réel de la porte et du chargeur RoPE

- **bash** `{"command": "ls -la work/n2ac/propre512-8k.pt* work/n2ac/propre128-32k.pt* 2>/dev/null; echo \"===\"; cat work/n2ac/propre512-8k.pt.json 2>/dev/null", "description": "Vérifier le checkpoint propre512-8k", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
-rw-r--r--. 1 stephane stephane 137248607  3 nov 02:33 work/n2ac/propre128-32k.pt
-rw-r--r--. 1 stephane stephane       525  3 nov 02:33 work/n2ac/propre128-32k.pt.json
-rw-r--r--. 1 stephane stephane 137248474  3 nov 02:01 work/n2ac/propre512-8k.pt
-rw-r--r--. 1 stephane stephane       524  3 nov 02:01 work/n2ac/propre512-8k.pt.json
===
{
 "modele": "drave-n0-rope",
 "parametres": 34301224,
 "corpus": "data/corpus_propre/train.txt",
 "octets": 3244858,
 "pas": 8000,
 "seq": 512,
 "lot": 8,
 "lr": 0.0003,
 "graine": 1,
 "window": 512,
 "positions": "rope",
 "init": "work/n2j/base-wiki-45m.pt",
 "perte_finale": 0.8525079488754272,
 "ppl_val": 3.363862704237594,
 "jetons_val": 32768,
 "tetes": true,
 "drvm": "work/n2ac/propre512-8k.drvm",
 "sha256_drvm": "b2034de3cd0d84f4ea2481fe5f7b449eabf5534e4a8463fa0b000fbb73fb8bcf",
 "duree_s": 1561.0706672668457
}
  ```

- **bash** `{"command": "sed -n '1,140p' work/n2ac/rope_model.py 2>/dev/null || echo ABSENT", "description": "Lire le chargeur RoPE", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""rope_model.py — la variante **positions relatives** du modèle natif (R1.1/R1.2).

Le modèle de `tools/native_model.py` ajoute une **position apprise absolue** (`self.pos`) et
compte sur les positions aléatoires à l'entraînement (N2.j2) : le gain à 512 octets est réel
(÷2,1 à ÷2,4) mais c'est une **astuce d'entraînement**, pas une propriété de l'architecture.
Ce module remplace la position absolue par un **RoPE** (rotation des q/k, aucune position
apprise) : le score d'attention ne dépend plus que de l'**écart** entre positions, donc
l'extrapolation en longueur est acquise par construction.

Rien n'est modifié dans `tools/` : les blocs réutilisent les **mêmes noms de paramètres**
(`ln1`, `qkv`, `out`, `ln2`, `ffn`), ce qui permet de charger un point de contrôle absolu
comme initialisation (`strict=False`, `pos` reste inutilisé).

Usage :
  PYTHONPATH=. python3 -c "from work.n2ac.rope_model import charge_rope; ..."
"""
from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F

from tools.native_model import Block, NativeConfig, NativeModel, exporter_drvm


def rope(x: torch.Tensor, base: float = 10_00
… [3915 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de la proposition de porte et du mètre `evalue_canal`

- **bash** `{"command": "sed -n '160,320p' reports/rapport-etat-n2.md", "description": "Fin du rapport d'état N2", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
2,3911 / 2,3522, run 60 k ; 2,53 / 2,48 sur la validation française), mais ce n'est **pas** le
corpus propre. Enfin, **0,29 est optimiste** : c'est le meilleur de quatre longueurs choisi sur la
validation ; le **test** donne 2,8566, soit **0,36** de manque.

## 4. `tools/eval_n2_propre.py` sur le checkpoint le plus récent

Le script **tourne** (code 0, 23 s) sur `work/n2ac/rope2048-20k.pt` :

```bash
PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/eval_n2_propre.py \
  work/n2ac/rope2048-20k.pt --device cuda
```

| checkpoint | architecture | val | test | ce que ça vaut |
|---|---|---:|---:|---|
| `rope2048-20k.pt` (le plus récent) | RoPE | **12,9098** | 12,5881 | **non-sens** : pire que l'uniforme (ln 256 = 5,545) |
| `propre512-8k.pt` (la porte) | RoPE | **8,0225** | 8,0126 | **faux** : le mètre RoPE donne 2,9726 à 128 / 2,7856 à 1 024 |
| `A-propre-g1.pt` (N2.h) | absolue | 3,0971 | 3,2098 | **cohérent** avec 3,0904 / 3,1960 (moyenne de 3 graines) |

**Diagnostic.** `tools/eval_n2_propre.py` charge `NativeModel` (`tools/native_model.py`), qui a une
**table de positions apprises absolue** (`self.pos`) et une attention sans RoPE. Les checkpoints
N2 depuis le 02/11 s
… [7069 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' work/n2j/evalue_canal.py; echo \"=== GPU\"; nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv 2>/dev/null; echo \"=== env\"; ls -la ~/gpu-env/bin/python 2>/dev/null && ~/gpu-env/bin/python -c \"import torch;print(torch.__version__, torch.c … [142 caractères tronqués]`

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
… [2234 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reproduire 2,7856 sur le checkpoint de la porte et tester les candidats mix1024

- **bash** `{"command": "set -o pipefail\nexport PYTHONPATH=.\nfor ck in work/n2ac/propre512-8k.pt work/n2ac/mix1024-30k.pt work/n2ac/mix1024-60k.pt; do\n  echo \"### $ck\"\n  /usr/bin/time -f \"  temps=%es\" env CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/eval_longueurs.py \"$ck\" --longueurs 1024 -- … [204 caractères tronqués]`

  ```
### work/n2ac/propre512-8k.pt
  L1024 : 2.7856
{"fichier": "propre512-8k.pt", "val": "data/corpus_propre", "positions": "rope", "L1024": 2.7856}
  temps=8.27s
### work/n2ac/mix1024-30k.pt
  L1024 : 4.6855
{"fichier": "mix1024-30k.pt", "val": "data/corpus_propre", "positions": "rope", "L1024": 4.6855}
  temps=7.29s
### work/n2ac/mix1024-60k.pt
  L1024 : 4.5406
{"fichier": "mix1024-60k.pt", "val": "data/corpus_propre", "positions": "rope", "L1024": 4.5406}
  temps=7.74s
  ```

### 🤖 Assistant

⏵ Recherche du contrôle permuté documenté et vérification du déterminisme

- **bash** `{"command": "grep -rl \"1692\" work/n2ac reports tools 2>/dev/null | head; echo \"===\"; grep -rn \"permut\" work/n2ac/*.py work/n2ac/*.sh 2>/dev/null | head -20; echo \"=== vdc\"; sed -n '1,60p' tools/vdc.py 2>/dev/null", "description": "Chercher le script de contrôle permuté", "workdir": "/home/st … [41 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1241]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "cat reports/n2-porte-propre.json 2>/dev/null | head -60; echo \"=== fiche\"; sed -n '1,80p' reports/rapport-n2-porte-propre.md 2>/dev/null", "description": "Lire le JSON et la fiche de la porte propre", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
{
 "propre512_8k": {
  "fichier": "propre512-8k.pt",
  "val": "data/corpus_propre",
  "positions": "rope",
  "L128": 2.9726,
  "L256": 2.8988,
  "L512": 2.8443,
  "L1024": 2.7856
 },
 "propre512_8k_test": {
  "fichier": "propre512-8k.pt",
  "val": "/tmp/propre_test",
  "positions": "rope",
  "L128": 3.0649,
  "L512": 2.8875,
  "L1024": 2.8566
 },
 "propre128_32k": {
  "fichier": "propre128-32k.pt",
  "val": "data/corpus_propre",
  "positions": "rope",
  "L128": 2.9027,
  "L256": 2.9034,
  "L512": 3.0464,
  "L1024": 3.1107
 },
 "propre128_32k_test": {
  "fichier": "propre128-32k.pt",
  "val": "/tmp/propre_test",
  "positions": "rope",
  "L128": 3.015,
  "L512": 3.1104,
  "L1024": 3.1876
 },
 "entrainement_512": {
  "modele": "drave-n0-rope",
  "parametres": 34301224,
  "corpus": "data/corpus_propre/train.txt",
  "octets": 3244858,
  "pas": 8000,
  "seq": 512,
  "lot": 8,
  "lr": 0.0003,
  "graine": 1,
  "window": 512,
  "positions": "rope",
  "init": "work/n2j/base-wiki-45m.pt",
  "perte_finale": 0.8525079488754272,
  "ppl_val": 3.363862704237594,
  "jetons_val": 32768,
  "tetes": true,
  "drvm": "work/n2ac/propre512-8k.drvm",
  "sha256_drvm": "b2034de3cd0d84f4ea2481fe5f7b449eabf553
… [4895 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des conventions de portes du dépôt

- **bash** `{"command": "sed -n '1,160p' docs/methode/portes.md", "description": "Lire la méthode des portes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
# Les portes : lancer, lire le verdict, ne pas se tromper de rouge

> Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant de lancer ou de lire les portes**.

## La commande

```bash
bash tools/toutes-les-portes.sh
```

Elle lance **toutes** les `tools/porte-*.sh`, séquentiellement, **sans s'arrêter à la première rouge** (on veut le
[tableau](../theorie/glossaire/entrees/tableau.md), pas la première tuile), et borne **chaque** [porte](../theorie/glossaire/entrees/porte.md) à `DELAI=1800` s. Durée observée d'une passe complète :
**plusieurs heures** sur Hauru (le compte est dans [l'état](../pilotage/en-cours.md) ; ≈5 h le 25/11 ; certaines entraînent de petits modèles,
d'autres utilisent les [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md) ; `porte-deepseek` est **hors réseau** et rapide).
La dernière passe (25/11, 5 h) a donné **91 vertes, 3 rouges** : `indice` et `melange` **structurelles**, `sessions`
**de circonstance** (heartbeat rafraîchi, **repassée verte**). La liste et le diagnostic sont dans
[`references-non-regression.md`](../pilotage/references-non-regression.md) ; `porte-deepseek` est **incluse** et verte.

## Où e
… [3612 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/toutes-les-portes.sh; echo \"=== exemple\"; sed -n '1,80p' tools/porte-adapter.sh 2>/dev/null || ls tools/porte-*.sh | head -20", "description": "Lire la passe complète et une porte exemple", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait.
#
# POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS
# (`--attn-window` en réparti) que le v7 avait **délibérément retiré** en faisant voyager les
# trois réglages dans la trame (`main.rs:4432`). La porte ne pouvait donc plus passer — et
# personne ne l'a vu, parce que les portes étaient lancées **une par une**, à la main, quand
# on touchait la fonctionnalité du jour. Une porte qu'on croit verte et qui n'a pas tourné est
# exactement le défaut que ce dépôt traque (un drapeau inerte, une mesure qui ne mesure rien) :
# ici, appliqué aux instruments eux-mêmes.
#
# Ce que fait ce script, et ce qu'aucun autre ne faisait :
#   1. il lance **TOUTES** les `tools/porte-*.sh`, séquentiellement ;
#   2. il ne s'arrête PAS à la première rouge — il veut le tableau, pas la première tuile ;
#   3. il borne chaque porte dans le temps (`DELAI`, 1800 s par défaut) : une porte qui pend
#      est une porte ROUGE, pas une porte qu'on attend ;
#   4. il garde le journal de chacune (`JOURNAUX`) et n'affiche qu'une ligne par porte ;
#   5. il sort en 1 s'il y a la moindre rouge, en
… [3652 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection d'une porte représentative et du job de recherche

- **bash** `{"command": "sed -n '1,90p' tools/porte-budget.sh; echo \"=== MIROIR\"; sed -n '1,60p' tools/porte-miroir.sh 2>/dev/null", "description": "Lire deux portes pour le style", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/bin/bash
# porte-budget.sh — C10 : le BUDGET D'OCTETS par lien, déclaré et vérifié.
#
# POURQUOI UN BUDGET SE VÉRIFIE AU PREMIER FLUX, ET PAS AU DÉMARRAGE. La taille d'un flux
# n'est pas une propriété du mode : elle dépend de l'ACTIVITÉ réelle (listes par blocs :
# 1 951 octets à 97,7 % d'activité, 1 096 à 50 % — mesuré). Un contrôle au démarrage ne
# pourrait donc comparer qu'à une valeur nominale inventée. Ici, le budget se compare à ce
# qui PASSE, et le dépassement ARRÊTE l'exécution en le disant, au pas où il survient.
#
# Ce que la porte verrouille :
#   1. un budget GÉNÉREUX ne change RIEN au résultat (le lien déclaré est celui qui passe) ;
#   2. un budget INSUFFISANT arrête l'exécution, nomme le lien, le dépassement et le pas,
#      sort en code 6, et **ne rend aucune perplexité** — jamais un résultat partiel ;
#   3. l'absence de budget ne change rien (le défaut) : c'est la porte de non-régression.
set -u
cd "$(dirname "$0")/.."
D=${D:-./drave-core/target/release/drave}
M=${MODELE:-models/Qwen2.5-0.5B-Q8_0.gguf}
IDS=${IDS:-/tmp/campagne24/ids_0.5B-Q8.txt}
. tools/_corpus.sh    # régénère le corpus si /tmp a été effacé (redémarrage)
LIMITE=${LIMITE:-48}
PORT=${PORT:-$
… [3085 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1241"}`

  ```
(no new output)
[status: running]
  ```

### 🤖 Assistant

⏵ Arrêt du grep sur les binaires et recherche du protocole permuté dans les fiches

- **job_kill** `{"job_id": "bash-1241", "reason": "grep -r lisait les .pt de 137 Mo, inutile"}`

  ```
requested cancellation of job bash-1241
  ```

- **bash** `{"command": "grep -rn \"permut\\|1 692\\|1692\" reports/rapport-n2-porte-propre.md reports/n2-porte-propre.json reports/rapport-etat-n2.md | head -20", "description": "Chercher le contrôle permuté dans les fiches N2", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
reports/rapport-etat-n2.md:7:> permuté **1 692,39**, deux exécutions égales) et tient en **12 s** de GPU. `tools/eval_n2_propre.py`
reports/rapport-etat-n2.md:137:les mêmes octets de validation **permutés** (ordre Van der Corput), même canal, à 1 024 octets,
reports/rapport-etat-n2.md:138:donnent **1 692,3919** — le mètre est bien sensible à l'ordre. **Déterminisme** : deux appels
reports/rapport-etat-n2.md:212:| contrôle négatif | val **permutée** (VDC), même canal, 1 024 | **1 692,39** | > 100 |
reports/rapport-etat-n2.md:228:**Temps.** Mesuré : 12 s (val 4 longueurs), 8 s (test 3 longueurs), 13 s (permutation + double
  ```

### 🤖 Assistant

⏵ Vérification de l'architecture du palier 1 et de son corpus

- **bash** `{"command": "ls -la data/corpus_wiki_fr_palier1/ 2>/dev/null | head; echo \"=== config palier1\"; PYTHONPATH=. ~/gpu-env/bin/python - <<'PY'\nimport torch, json\nfor p in [\"work/n2ac/mix1024-100m-palier1.pt\",\"work/n2ac/propre512-8k.pt\"]:\n    ck=torch.load(p,map_location=\"cpu\",weights_only=Fal … [444 caractères tronqués]`

  ```
total 3717160
drwxr-xr-x. 1 stephane stephane         48 20 nov 09:31 .
drwxr-xr-x. 1 stephane stephane       2750 20 nov 23:16 ..
-rw-r--r--. 1 stephane stephane   38220407 20 nov 09:40 test.txt
-rw-r--r--. 1 stephane stephane 3691727067 20 nov 09:40 train.txt
-rw-r--r--. 1 stephane stephane   76417263 20 nov 09:40 val.txt
=== config palier1
### work/n2ac/mix1024-100m-palier1.pt
 config: {"vocab": 256, "d_model": 640, "n_blocks": 6, "n_heads": 4, "expert_hidden": 640, "n_experts": 8, "top_k": 2, "kwta": 0.25, "window": 256, "max_pos": 2048, "thought_steps": 2, "early_blocks": [1, 3, 5], "rsn_dim": 120}
 cles etat: 127 True ['pos.weight']
 cles racine: ['config', 'state', 'pas_cumules']
### work/n2ac/propre512-8k.pt
 config: {"vocab": 256, "d_model": 384, "n_blocks": 6, "n_heads": 4, "expert_hidden": 512, "n_experts": 8, "top_k": 2, "kwta": 0.25, "window": 512, "max_pos": 2048, "thought_steps": 2, "early_blocks": [1, 3, 5], "rsn_dim": 120}
 cles etat: 127 True ['pos.weight']
 cles racine: ['config', 'state']
  ```

- **bash** `{"command": "sha256sum work/n2ac/propre512-8k.pt; ls -la data/corpus_wiki_fr_palier1 2>/dev/null | wc -l; du -sh data/corpus_wiki_fr_palier1 2>/dev/null; ls data/ | head -30", "description": "Empreinte du checkpoint et corpus palier1", "timeoutMs": 120000, "workdir": "/home/stephane/Data13TB/stephan … [18 caractères tronqués]`

  ```
37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc  work/n2ac/propre512-8k.pt
6
3,6G	data/corpus_wiki_fr_palier1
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
  ```

### 🤖 Assistant

⏵ Lecture du chargeur d'octets et du manifeste du corpus

- **bash** `{"command": "grep -n \"def charge\\|def charger_bytes\\|def departs_vdc\" -A 25 tools/eval_n2_propre.py | head -80", "description": "Lire charge et charger_bytes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
40:def charger_bytes(chemin) -> torch.Tensor:
41-    return torch.tensor(list(pathlib.Path(chemin).read_bytes()), dtype=torch.long)
42-
43-
44:def charge(chemin, device="cuda"):
45-    ck = torch.load(chemin, map_location="cpu", weights_only=False)
46-    cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
47-                          if k in NativeConfig.__annotations__})
48-    m = NativeModel(cfg).to(device)
49-    m.load_state_dict(ck["state"], strict=False)
50-    m.eval()
51-    return m
52-
53-
54-def fenetres_dans_chunks(data, n, long, compteur, chunk, device="cuda"):
55-    """n fenêtres de `long` octets, chacune **dans** un chunk (jamais sur un collage)."""
56-    n_chunks = max(1, len(data) // chunk)
57-    out = []
58-    for k in range(n):
59-        c = departs_vdc(compteur + k, 1, n_chunks, long)[0]
60-        debut = c * chunk
61-        marge = min(chunk, len(data) - debut) - long - 1
62-        if marge <= 0:
63-            continue
64-        r = departs_vdc(compteur + 10_000_003 + k, 1, marge, long)[0]
65-        j = debut + r
66-        out.append(data[j:j + long])
67-    return torch.stack(out).to(device)
68-
69-
  ```

- **bash** `{"command": "cat reports/corpus-propre.json 2>/dev/null; echo \"=== gitignore work/data\"; grep -nE \"^(work|data)/?$|work/|data/\" .gitignore | head -20", "description": "Lire le manifeste du corpus et gitignore", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
{
 "source": "data/corpus_fr.txt",
 "source_octets": 4633889,
 "source_sha256": "1e39f1a8aeac403d7b7ff5adc598fd8dd14233287707d5849a37c3e667f145d4",
 "methode": {
  "deduplication": "shingles de Rabin-Karp (base 257, mod 2^61−1), première occurrence gardée, runs gardés ≥ 64 octets, joints par \\n",
  "fenetre_shingle": 96,
  "chunk_octets": 8192,
  "split": "un chunk sur 20 en validation, le suivant sur 20 en test"
 },
 "propre_octets": 3605306,
 "deduplication": {
  "retires": 1029993,
  "runs": 1411,
  "plus_long_run": 540086,
  "retires_pct": 22.23
 },
 "train_octets": 3244858,
 "val_octets": 180224,
 "test_octets": 180224,
 "chunks": {
  "train": 397,
  "val": 22,
  "test": 22
 },
 "sha256": {
  "train": "8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71",
  "val": "d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57",
  "test": "566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531"
 },
 "contamination": {
  "validation": {
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "test": {
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  }
 },
 "plus_longue_repetition_val_train": 0,
 "licence": "corpus local, licence à vér
… [158 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Mesure du test et du contrôle permuté (protocole à figer)

- **bash** `{"command": "set -o pipefail\nexport PYTHONPATH=.\nmkdir -p work/porte-n2/tmp/test work/porte-n2/tmp/perm\nln -sfn \"$PWD/data/corpus_propre/test.txt\" work/porte-n2/tmp/test/val.txt\nln -sfn \"$PWD/data/corpus_propre/test.canal\" work/porte-n2/tmp/test/val.canal\n~/gpu-env/bin/python - <<'PY'\nimpo … [1056 caractères tronqués]`

  ```
permutation seed 0 : 180224 octets, histogramme identique
--- test
  L1024 : 2.8566
{"fichier": "propre512-8k.pt", "val": "work/porte-n2/tmp/test", "positions": "rope", "L1024": 2.8566}
  temps=6.27s
--- permuté
  L1024 : 1636.1104
{"fichier": "propre512-8k.pt", "val": "work/porte-n2/tmp/perm", "positions": "rope", "L1024": 1636.1104}
  temps=6.25s
  ```

### 🤖 Assistant

⏵ Mesure du palier 1 avec les deux architectures (absolue fidèle, RoPE du mètre)

- **bash** `{"command": "set -o pipefail\nexport PYTHONPATH=.\necho \"=== palier1 ABSOLU (architecture d'entraînement, fenêtre 256) L256,L1024\"\n/usr/bin/time -f \"  temps=%es\" env CUDA_VISIBLE_DEVICES=0 ~/gpu-env/bin/python work/n2ac/eval_longueurs.py work/n2ac/mix1024-100m-palier1.pt --longueurs 256,1024 -- … [468 caractères tronqués]`

  ```
=== palier1 ABSOLU (architecture d'entraînement, fenêtre 256) L256,L1024
  L256 : 21.1246
  L1024 : 13.4683
{"fichier": "mix1024-100m-palier1.pt", "val": "data/corpus_propre", "positions": "absolues", "L256": 21.1246, "L1024": 13.4683}
  temps=9.62s
=== palier1 ROPE (le mètre de la porte, architecture non conforme) L1024
  L1024 : 34.4472
{"fichier": "mix1024-100m-palier1.pt", "val": "data/corpus_propre", "positions": "rope", "L1024": 34.4472}
  temps=8.97s
  ```

### 🤖 Assistant

⏵ Vérification du canal (par octet ?) pour mesurer le palier 1 sur son propre domaine

- **bash** `{"command": "sed -n '1,80p' tools/canal_structure.py", "description": "Lire le calcul du canal", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
#!/usr/bin/env python3
"""canal_structure.py — la classe de structure de chaque octet, pour le canal d'annotation.

Le canal est une **seconde entrée** : à chaque octet du texte, une classe (0–5) que le modèle
reçoit en plus de l'octet. Les classes viennent du générateur de structures
([`tools/structures/generateur.py`](../tools/structures/generateur.py)) : mot plein, mot
grammatical, espace, ponctuation, chiffre, et **frontière de proposition**.

    python3 tools/canal_structure.py --entree data/wiki_fr/propre/train.txt --sortie data/wiki_fr/propre/train.canal
"""
from __future__ import annotations

import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "structures"))
import generateur  # noqa: E402

MOTIF = __import__("re").compile(r"[A-Za-zÀ-ÿ'’-]+|\d+|[.,;:!?…()«»]|\s+|[^\s]")
PLEIN, GRAMMA, ESPACE, PONCT, CHIFFRE, FRONTIERE = 0, 1, 2, 3, 4, 5
CLASSES_GRAM = {"DET", "PREP", "CONJ", "RELATIF", "PRON", "AUX"}
PONCT_FORTE = set(".;:!?…")


def canal(texte: str) -> bytes:
    """Une classe par octet, de la même longueur que `texte.encode('utf-8')`."""
    sortie = bytearray()
    for m in MOTIF.finditer(texte):
        t = m.gro
… [1537 caractères tronqués]
  ```

- **bash** `{"command": "head -c 600 data/corpus_propre/val.txt | cat -v | head -12; echo; echo \"=== palier1 val\"; head -c 300 data/corpus_wiki_fr_palier1/val.txt | cat -v", "description": "Inspecter les textes", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
, la lecture n'en transfM-CM-(re que 0,638, et l'M-CM-)cart ne se rM-CM-)duit ni par plus
de langues, ni par normalisation.
3. L'attrition ne gM-CM-)nM-CM-)ralise pas : elle rM-CM-)duit la taille M-CM-  coM-CM-;t faible et
monotone. Le critM-CM-(re de validation est trop indulgent pour l'arrM-CM-*ter au bon
13. RECTIFICATION M-bM-^@M-^T l'oracle du M-BM-'10.2 M-CM-)tait faux, et le plafond se dM-CM-)compose
Le diagnostic du M-BM-'10.2 (oracle 0,7762 contre nous 0,6383, M-BM-+ M-CM-)cart +0,138 M-BM-;) M-CM-)tait
Or Pont ne dM-CM-)tient que les langues d'entraM-CM-.nement. ite y dM-CM-)signe donc les
six premiM-CM-(res langues d'apprentissage : l'oracle ajustait et M-CM-)valuait sur le
mM-CM-*me 
=== palier1 val
LAfghanistan (en pachto et en dari : , ), en forme longue de facto lM-CM-)mirat islamique d'Afghanistan (en , ; en dari : , ), est un pays d'Asie du Sud Selon l'ONU l'Afghanistan est un pays d'Asie du Sud. ou d'Asie centrale sans accM-CM-(s M-CM-  la mer entourM-CM-) par l'OuzbM-CM-)kistan au nord, la Chine et le Tadji
  ```

### 🤖 Assistant

⏵ Mise en place du plan et écriture de la porte

- **todo_write** `{"todos": [{"content": "Retrouver et reproduire le checkpoint de la porte (2,7856)", "status": "completed"}, {"content": "Mesurer test, déterminisme et contrôle permuté", "status": "completed"}, {"content": "Mesurer le palier 1 (absolu et RoPE) et nommer la limite de corpus", "status": "completed"}, … [269 caractères tronqués]`

  ```
Updated todo list: 2 pending, 1 in progress, 3 completed.
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh", "content": "#!/bin/bash\n# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.\n#\n# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 oc … [5194 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh", "old_string": "[ -s work/n2ac/prepropre512-8k.pt ] && { echo \"  ❌ nom de fichier incohérent (contrôle interne)\"; exit 2; }\n\nexec \"$PY\" tools/porte_n2.py \"$@\"", "new_string": "\nexec \"$PY\" tools/porte_n2.py \ … [7 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-n2.sh has been updated successfully.
  ```

### 🤖 Assistant

⏵ Écriture du corps de mesure de la porte

- **write** `{"content": "#!/usr/bin/env python3\n\"\"\"porte_n2.py — le corps de `tools/porte-n2.sh` (mesure, contrôles, verdict, JSON).\n\nCe fichier ne porte **pas** la documentation d'usage : elle est dans `tools/porte-n2.sh`, qui est\nl'entrée de la porte (globée par `tools/toutes-les-portes.sh`). Il exécut … [19838 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte_n2.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Corrections du corps (chemins temporaires, verdict, cohérence 1024)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\n\ns = s.replace(\"\"\"import random\nimport subprocess\"\"\", \"\"\"import random\nimport shutil\nimport subprocess\"\"\" … [5439 caractères tronqués]`

  ```
corrections appliquées
syntaxe ok
bash ok
USAGE.
  tools/porte-n2.sh [POINT] [--mode non-regression|chantier|mesure] [--json FICHIER]
                    [--longueur 1024] [--seuil 2.5] [--non-regression 2.80] [--sans-controle]
  POINT par défaut : work/n2ac/propre512-8k.pt (le checkpoint de la porte publiée).
  --mode mesure : aucun seuil appliqué ; pour un checkpoint **hors référence** (palier 1, autre
                  corpus) dont on veut le chiffre sans verdict. Les contrôles restent bloquants.
  --json FICHIER : écrit le JSON complet (verdict, mesures, contrôles, limites).
  --sans-controle : saute test, permutation et seconde mesure (diagnostic rapide, ~8 s) ; le
                  verdict ne porte alors que sur les seuils et l'identité.
  N2_PYTHON : interpréteur (défaut ~/gpu-env/bin/python, torch 2.11.0+cu130).

CODES DE SORTIE. 0 = porte tenue ; 1 = un contrôle ou un seuil est rouge ; 2 = la mesure n'a pas
  ```

### 🤖 Assistant

⏵ Premier test nominal de la porte avec JSON

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time tools/porte-n2.sh --json work/porte-n2/essai-nominal.json; echo \"CODE=$?\"", "description": "Test nominal de la porte", "timeoutMs": 600000}`

  ```
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/propre512-8k.pt (137 248 474 o)
  sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val      1 024 : 2,7856   (6.7 s)
  val      1 024 : 2,7856   (6.8 s, exécution 2)
  test     1 024 : 2,8566   (6.5 s)
  permuté  1 024 : 1636,1104   (6.5 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence 2,7856 (écart 0,0000)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
  json         : work/porte-n2/essai-nominal.json
CODE=0
[stderr]

real	0m27,107s
user	0m27,378s
sys	0m11,077s
  ```

### 🤖 Assistant

⏵ Inspection du JSON produit

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat work/porte-n2/essai-nominal.json", "description": "Lire le JSON nominal"}`

  ```
{
 "porte": "porte-n2",
 "version": 1,
 "date_utc": "2026-12-01T20:09:34+00:00",
 "duree_s": 27.0,
 "mode": "non-regression",
 "commande": "tools/porte-n2.sh --json work/porte-n2/essai-nominal.json",
 "checkpoint": {
  "chemin": "work/n2ac/propre512-8k.pt",
  "octets": 137248474,
  "sha256": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc",
  "reference": true,
  "sha256_attendu": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc",
  "sidecar": {
   "modele": "drave-n0-rope",
   "parametres": 34301224,
   "corpus": "data/corpus_propre/train.txt",
   "octets": 3244858,
   "pas": 8000,
   "seq": 512,
   "lot": 8,
   "lr": 0.0003,
   "graine": 1,
   "window": 512,
   "positions": "rope",
   "init": "work/n2j/base-wiki-45m.pt",
   "perte_finale": 0.8525079488754272,
   "ppl_val": 3.363862704237594,
   "jetons_val": 32768,
   "tetes": true,
   "drvm": "work/n2ac/propre512-8k.drvm",
   "sha256_drvm": "b2034de3cd0d84f4ea2481fe5f7b449eabf5534e4a8463fa0b000fbb73fb8bcf",
   "duree_s": 1561.0706672668457
  },
  "sidecar_conforme": true,
  "metre_conforme": true
 },
 "corpus": {
  "repertoire": "data/corpus_propre",
  "val": {
   "fichier": "data/corpus_propre
… [2085 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du mode mesure sans seuil et du crochet d'auto-test de la permutation

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\n\n# 1) crochet d'auto-test : permutation volontairement identité (le contrôle doit alors rougir)\ns = s.replace(\"\"\"    … [3986 caractères tronqués]`

  ```
ok
[stderr]
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ast,pathlib; ast.parse(pathlib.Path('tools/porte_n2.py').read_text()); print('syntaxe ok')
                        ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.13/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
                   _feature_version=feature_version, optimize=optimize)
  File "<unknown>", line 324
    raison = f"mesure établie : PPL {fr(mesures['val'])} ; aucun seuil appliqué")
                                                                                ^
SyntaxError: unmatched ')'
[exit code: 1]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '318,328p' tools/porte_n2.py", "description": "Voir la ligne fautive"}`

  ```
if code == 0:
        if a.mode == "chantier":
            raison = (f"porte tenue : PPL {fr(mesures['val'])} < {fr(a.seuil, 2)} "
                      f"(marge {fr(a.seuil - mesures['val'])})")
        elif a.mode == "mesure":
            raison = f"mesure établie : PPL {fr(mesures['val'])} ; aucun seuil appliqué")
        else:
            raison = (f"non-régression tenue : {fr(mesures['val'])} ≤ {fr(a.non_regression, 2)} ; "
                      f"le seuil scientifique reste à {fr(manque)}")
        print(f"  ✅ porte-n2 : {raison}")
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace('raison = f\"mesure établie : PPL {fr(mesures[\\'val\\'])} ; aucun seuil appliqué\")',\n              'rais … [389 caractères tronqués]`

  ```
syntaxe ok
            mesures["permute"], durees["permute"] = mesure(
                py, str(point), str(dossier_permute(tmp)), l, "permute", tmp)
            print(f"  {'perm.':<5} {mille(l):>5} : {fr(mesures['permute'])}"
                  f"   ({durees['permute']:.1f} s, graine {PERM_GRAINE}, même canal)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # — contrôles —
    anomalies: list[tuple[str, str]] = []   # (famille, message) ; famille « identite » = code 2
    avertissements: list[str] = []
    if not a.sans_controle:
        if mesures["val_bis"] != mesures["val"]:
            anomalies.append(("determinisme",
                              f"deux exécutions identiques donnent {fr(mesures['val'])} et "
                              f"{fr(mesures['val_bis'])}"))
        if not mesures["permute"] > PERM_SEUIL:
            anomalies.append(("permutation",
                              f"la validation permutée donne {fr(mesures['permute'])} "
                              f"(≤ {fr(PERM_SEUIL, 0)}) : le mètre ne mesure plus l'ordre"))
        test_sup = mesures["test"] > mesures["val"]
        if not test_sup:
            avertissements.append(
            
… [119 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace(\"\"\"    anomalies: list[tuple[str, str]] = []   # (famille, message) ; famille « identite » = code 2\"\"\ … [1609 caractères tronqués]`

  ```
ok
bash ok
  N2_PERMUTATION=identite : auto-test du contrôle négatif (permutation identité → la porte doit
                  rougir « le mètre ne mesure plus l'ordre ») ; jamais à laisser en passe.
  ```

### 🤖 Assistant

⏵ Tests des chemins rouges et du mode mesure

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho \"########## 1. CHANTIER (attendu 1)\"\ntools/porte-n2.sh --mode chantier --json work/porte-n2/essai-chantier.json 2>&1 | tail -5; echo \"CODE=${PIPESTATUS[0]}\"\necho; echo \"########## 2. PALIER 1, MODE MESURE (attendu 0, hors r … [250 caractères tronqués]`

  ```
########## 1. CHANTIER (attendu 1)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (appliqué)
  ❌ porte chantier non atteinte : PPL 2,7856 ≥ seuil 2,50 (manque 0,2856)
  ❌ porte-n2 : porte chantier non atteinte : PPL 2,7856 ≥ seuil 2,50 (manque 0,2856)
  json         : work/porte-n2/essai-chantier.json
CODE=1

########## 2. PALIER 1, MODE MESURE (attendu 0, hors référence)
  sha256       : cfef5fe0d519e1f9…424b  (HORS RÉFÉRENCE)
  sidecar      : drave-n0 · 73 366 568 paramètres · window ? · positions ? · corpus data/corpus_wiki_fr_palier1/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 34,4472   (9.4 s)
  val   1 024 : 34,4472   (9.5 s, exécution 2)
  test  1 024 : 33,0432   (9.5 s)
  perm. 1 024 : 194,9952   (9.5 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test SOUS le val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ⚠️  test (33,0432) ≤ val (34,4472) : vérifier le split
  ⚠️  le mètre --rope ne me
… [239 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Tests hors référence, artefact absent, auto-test du permuté

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho \"########## 3. HORS RÉFÉRENCE, DÉFAUT (attendu 1)\"\ntools/porte-n2.sh work/n2ac/mix1024-30k.pt --sans-controle 2>&1 | tail -7; echo \"CODE=${PIPESTATUS[0]}\"\necho; echo \"########## 4. CHECKPOINT ABSENT (attendu 2)\"\ntools/por … [460 caractères tronqués]`

  ```
########## 3. HORS RÉFÉRENCE, DÉFAUT (attendu 1)
  val   1 024 : 4,6855   (6.8 s)
  contrôles    : 
  non-régression : 4,6855 ≤ 2,80 — ROUGE (marge -1,8855)
  seuil chantier : 4,6855 < 2,50 — non atteint, manque 2,1855 (statut absolu, non appliqué ici)
  ❌ checkpoint hors référence (fa9c02bbd4f5bb2c… ; référence 37c5673b3d51f6f8…) : la non-régression ne porte que sur work/n2ac/propre512-8k.pt ; utiliser --mode mesure pour un chiffre sans verdict
  ❌ régression : PPL 4,6855 > 2,80
  ❌ porte-n2 : checkpoint hors référence (fa9c02bbd4f5bb2c… ; référence 37c5673b3d51f6f8…) : la non-régression ne porte que sur work/n2ac/propre512-8k.pt ; utiliser --mode mesure pour un chiffre sans verdict
CODE=1

########## 4. CHECKPOINT ABSENT (attendu 2)
  ❌ checkpoint absent : work/n2ac/inexistant.pt
CODE=2

########## 5. AUTO-TEST PERMUTATION IDENTITÉ (attendu 1)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ❌ la validation permutée donne 2,7856 (≤ 100) : le mètre ne mesure plus l'ordre
  ❌ porte-n2 : la validation permutée donne 2,7856 (≤ 100) : le mètre ne mesure plus l'ordre
CODE=1

#######
… [135 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Polissage de l'affichage et des messages d'architecture

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\n\ns = s.replace(\"\"\"        if sidecar is not None:\n            print(f\"  sidecar      : {sidecar.get('modele', '?')} … [2834 caractères tronqués]`

  ```
ok
syntaxe ok
bash ok
  ```

### 🤖 Assistant

⏵ Génération du JSON de référence et intégration dans la passe des portes

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ntime tools/porte-n2.sh --json reports/porte-n2.json\necho \"CODE=$?\"", "description": "Exécution nominale finale avec JSON", "timeoutMs": 600000}`

  ```
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/propre512-8k.pt (137 248 474 o)
  sha256       : 37c5673b3d51f6f8…eefc  (référence épinglée)
  sidecar      : drave-n0-rope · 34 301 224 paramètres · window 512 · positions rope · corpus data/corpus_propre/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 2,7856   (6.7 s)
  val   1 024 : 2,7856   (6.7 s, exécution 2)
  test  1 024 : 2,8566   (6.6 s)
  perm. 1 024 : 1636,1104   (6.7 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence 2,7856 (écart 0,0000)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
  json         : reports/porte-n2.json
CODE=0
[stderr]

real	0m27,425s
user	0m27,043s
sys	0m11,177s
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\nls tools/porte-*.sh | grep -c n2; ls tools/porte-*.sh | grep n2\nJOURNAUX=work/porte-n2/passe PORTES=n2 DELAI=300 bash tools/toutes-les-portes.sh 2>&1 | tail -8\necho \"code passe=$?\"\necho \"=== registre\"; awk '$1 ~ /^porte-/ && $2' … [192 caractères tronqués]`

  ```
1
tools/porte-n2.sh
=== PASSE COMPLÈTE DES PORTES (1 portes, borne 300 s) ===
    journaux : work/porte-n2/passe
  porte-n2               ✅                          28 s    ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
--- 1 vertes, 0 rouges ---
TOUTES LES PORTES SONT VERTES — et elles ont TOUTES tourné, ce que rien ne garantissait avant.
Journaux : work/porte-n2/passe
code passe=0
=== registre
=== dernières lignes du log
  contrôles    : déterminisme identique · permutation sensible · test au-dessus du val · référence 2,7856 (écart 0,0000)
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
  ```

### 🤖 Assistant

⏵ Vérification finale des JSON produits

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport json\nfor f in (\"reports/porte-n2.json\", \"work/porte-n2/palier1-mesure.json\"):\n    d = json.load(open(f, encoding=\"utf-8\"))\n    print(\"###\", f)\n    print(\" mode:\", d[\"mode\"], \"| durée:\", d[\" … [631 caractères tronqués]`

  ```
### reports/porte-n2.json
 mode: non-regression | durée: 27.3 | point: work/n2ac/propre512-8k.pt | référence: True | metre_conforme: True
 mesures: {'val': 2.7856, 'val_bis': 2.7856, 'test': 2.8566, 'permute': 1636.1104}
 contrôles: {"determinisme": true, "permutation": {"graine": 0, "ppl": 1636.1104, "seuil": 100.0, "sensible": true}, "test_superieur_val": true, "reference": {"attendu_val_1024": 2.7856, "ecart": 0.0, "tolerance": 0.01, "coherente": true}}
 verdict: {"code": 0, "seuils_appliques": true, "non_regression": true, "marge_non_regression": 0.0144, "porte_chantier_atteinte": false, "manque_chantier": 0.2856, "anomalies": [], "avertissements": []}
 avertissements: []
### work/porte-n2/palier1-mesure.json
 mode: mesure | durée: 39.0 | point: work/n2ac/mix1024-100m-palier1.pt | référence: False | metre_conforme: False
 mesures: {'val': 34.4472, 'val_bis': 34.4472, 'test': 33.0432, 'permute': 194.9952}
 contrôles: {"determinisme": true, "permutation": {"graine": 0, "ppl": 194.9952, "seuil": 100.0, "sensible": true}, "test_superieur_val": false, "reference": null}
 verdict: {"code": 0, "seuils_appliques": false, "non_regression": null, "marge_non_regression": null, "porte_chan
… [801 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Régénération de la mesure palier 1 avec le code final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\nchmod 755 tools/porte-n2.sh; chmod 644 tools/porte_n2.py\nrm -rf work/porte-n2/tmp\ntools/porte-n2.sh work/n2ac/mix1024-100m-palier1.pt --mode mesure --json work/porte-n2/palier1-mesure.json\necho \"CODE=$?\"\nls -la tools/porte-n2.sh  … [85 caractères tronqués]`

  ```
=== PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
  point        : work/n2ac/mix1024-100m-palier1.pt (293 510 978 o)
  sha256       : cfef5fe0d519e1f9…424b  (HORS RÉFÉRENCE)
  sidecar      : drave-n0 · 73 366 568 paramètres · corpus data/corpus_wiki_fr_palier1/train.txt
  corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
  mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
  val   1 024 : 34,4472   (9.7 s)
  val   1 024 : 34,4472   (9.5 s, exécution 2)
  test  1 024 : 33,0432   (9.4 s)
  perm. 1 024 : 194,9952   (9.5 s, graine 0, même canal)
  contrôles    : déterminisme identique · permutation sensible · test SOUS le val
  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
  ⚠️  test (33,0432) ≤ val (34,4472) : vérifier le split
  ⚠️  le mètre --rope ne mesure pas l'architecture du checkpoint (sidecar : positions=None, window=None) : chiffre non comparable à une mesure de la porte
  ✅ porte-n2 : mesure établie : PPL 34,4472 ; aucun seuil appliqué
  json         : work/porte-n2/palier1-mesure.json
CODE=0
-rw-r--r--. 1 stephane stephane 19665  1 déc 15:13 tools/porte_n2.py
-rwxr-xr-x.
… [57 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche de résultat

- **write** `{"content": "# N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856\n\n> **Ligne de roadmap** : N2 (la porte de perplexité) · **Date** : 2026-12-01 · **Verdict** : le\n> chiffre publié **2,7856** (PPL RoPE à 1 024 octets sur `data/ … [12439 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Corrections factuelles de la fiche (chiffres de sidecar, commandes, fichiers)

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"reports/rapport-porte-n2.md\")\ns = p.read_text(encoding=\"utf-8\")\n\ns = s.replace(\"\"\"(2,4828 / 3,3556 pour 30 k / 60 k)\"\"\", \"\"\"(2,4828 / 2,4038 pour 30 k / 60 k)\"\"\") … [1411 caractères tronqués]`

  ```
ok
34:(2,4828 / 2,4038 pour 30 k / 60 k) est mesuré sur **leur** validation wiki, à `seq 1024` — ce
133:# architecture d'entraînement : positions absolues, window 256
195:  modifié aucun autre fichier ; les modifications déjà présentes dans l'arbre (journal,
  ```

### 🤖 Assistant

⏵ Relecture de la fiche et inventaire final

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\necho \"=== mes fichiers\"; git status --short reports/porte-n2.json reports/rapport-porte-n2.md tools/porte-n2.sh tools/porte_n2.py; echo \"(?? = nouveau)\"\necho \"=== work/porte-n2\"; ls -la work/porte-n2/ work/porte-n2/passe/ 2>/dev … [420 caractères tronqués]`

  ```
=== mes fichiers
?? reports/porte-n2.json
?? reports/rapport-porte-n2.md
?? tools/porte-n2.sh
?? tools/porte_n2.py
(?? = nouveau)
=== work/porte-n2
work/porte-n2/:
total 12
drwxr-xr-x. 1 stephane stephane  122  1 déc 15:16 .
drwxr-xr-x. 1 stephane stephane 6828  1 déc 15:14 ..
-rw-r--r--. 1 stephane stephane 3411  1 déc 15:11 essai-chantier.json
-rw-r--r--. 1 stephane stephane 3292  1 déc 15:09 essai-nominal.json
-rw-r--r--. 1 stephane stephane 3733  1 déc 15:16 palier1-mesure.json
drwxr-xr-x. 1 stephane stephane   48  1 déc 15:14 passe

work/porte-n2/passe/:
total 8
drwxr-xr-x. 1 stephane stephane   48  1 déc 15:14 .
drwxr-xr-x. 1 stephane stephane  122  1 déc 15:16 ..
-rw-r--r--. 1 stephane stephane 1055  1 déc 15:14 porte-n2.log
-rw-r--r--. 1 stephane stephane   41  1 déc 15:14 registre.txt
=== liens de la fiche
ok  reports/corpus-propre.json
ok  reports/n2-porte-propre.json
ok  reports/rapport-etat-n2.md
ok  reports/rapport-n2-porte-propre.md
=== taille
203 reports/rapport-porte-n2.md
     · docs/README.md : 1041 mots > budget 1000 (T1)
     · reports/README.md : 3925 mots > budget 2800 (T1)
     · T0 : 4392 mots (AGENTS + en-cours + une tâche) > budget 4 000
  ```

### 🤖 Assistant

⏵ Ajout de l'attendu test au JSON et régénération finale

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte_n2.py\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace(\"\"\"                \"reference\": ({\"attendu_val_1024\": REF_VAL_1024, \"ecart\": ecart_ref,\n          … [1081 caractères tronqués]`

  ```
ok
syntaxe ok
  non-régression : 2,7856 ≤ 2,80 — tenue (marge 0,0144)
  seuil chantier : 2,7856 < 2,50 — non atteint, manque 0,2856 (statut absolu, non appliqué ici)
  ✅ porte-n2 : non-régression tenue : 2,7856 ≤ 2,80 ; le seuil scientifique reste à 0,2856
  json         : reports/porte-n2.json
CODE=0
{"determinisme": true, "permutation": {"graine": 0, "ppl": 1636.1104, "seuil": 100.0, "sensible": true}, "test_superieur_val": true, "reference": {"attendu_val_1024": 2.7856, "ecart": 0.0, "attendu_test_1024": 2.8566, "test": 2.8566, "tolerance": 0.01, "coherente": true}}
{'code': 0, 'seuils_appliques': True, 'non_regression': True, 'marge_non_regression': 0.0144, 'porte_chantier_atteinte': False, 'manque_chantier': 0.2856, 'anomalies': [], 'avertissements': []}
[stderr]

real	0m26,798s
user	0m26,760s
sys	0m10,808s
  ```

### 🤖 Assistant

⏵ Contrôle final de l'en-tête et de la fiche

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\nsed -n '1,60p' tools/porte-n2.sh\necho \"...\"\ngrep -n \"35–45\\|27–30\\|27,4\\|27 s\" reports/rapport-porte-n2.md tools/porte-n2.sh", "description": "Relire l'en-tête et les durées"}`

  ```
#!/bin/bash
# porte-n2.sh — LA PORTE PROPRE DE N2 : la perplexité RoPE à 1 024 octets sur le corpus propre.
#
# POURQUOI CETTE PORTE EXISTE. N2 publie « 2,7856 de PPL sur `data/corpus_propre` à 1 024 octets,
# contre un seuil de 2,5 » (reports/n2-porte-propre.json, reports/rapport-etat-n2.md). Ce chiffre
# n'était rejoué par **aucune** porte : le mètre vit dans `work/` (gitignoré), et l'outil suivi
# `tools/eval_n2_propre.py` mesure l'**ancienne** architecture (positions absolues) : sur le
# checkpoint de la porte il rend **8,02** là où le mètre RoPE rend **2,7856** — 5 points de PPL
# d'écart pour un mètre qui ne mesure pas la même chose (`load_state_dict(strict=False)` charge
# les 127 tenseurs sans rien signaler, et applique une table de positions jamais apprise).
# Une porte qui utiliserait `eval_n2_propre.py` conclurait à une catastrophe au lieu d'un manque
# de 0,29. Cette porte appelle donc **`work/n2ac/eval_longueurs.py --rope`**, pas l'outil suivi.
#
# CE QU'ELLE MESURE (une exécution = 4 appels au mètre, 27–30 s de GPU mesurées) :
#   1. identité du checkpoint : sha256 épinglé + sidecar (paramètres, window, positions, corpus) ;
#   2. identité du corpus : sha256 de `val.t
… [3819 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"tools/porte-n2.sh\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace(\"# CE QU'ELLE MESURE (une exécution = 4 appels au mètre, 27–30 s de GPU mesurées) :\",\n              \"#  … [626 caractères tronqués]`

  ```
ok
bash ok
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-porte-n2.md"}`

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
… [12972 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Deux corrections de formulation dans la fiche

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'PY'\nimport pathlib\np = pathlib.Path(\"reports/rapport-porte-n2.md\")\ns = p.read_text(encoding=\"utf-8\")\ns = s.replace(\"\"\"Les trois\ncheckpoints RoPE de 34 301 224 paramètres de `work/n2ac/` mesurés à 1 024 octets … [525 caractères tronqués]`

  ```
ok
23:checkpoints de 34 301 224 paramètres mesurés ici à 1 024 octets sur `data/corpus_propre`, même
64:| permuté, graine 0, **même canal** | **1 636,1104** | contrôle négatif : la PPL monte de ×587 |
  ```

### 🤖 Assistant

⏵ Sanity finale de la porte et des livrables

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet\ntools/porte-n2.sh --help >/dev/null && echo \"help ok (code 0)\"\npython3 -c \"\nimport json\nd=json.load(open('reports/porte-n2.json'))\nassert d['verdict']['code']==0 and d['mesures']['val']==2.7856 and d['mesures']['test']==2.8566\n … [666 caractères tronqués]`

  ```
help ok (code 0)
json final ok : 2026-12-01T20:21:01+00:00 · 26.7 s · tools/porte-n2.sh --json reports/porte-n2.json
=== livrables
-rw-r--r--. 1 stephane stephane  3360  1 déc 15:21 reports/porte-n2.json
-rw-------. 1 stephane stephane 13424  1 déc 15:22 reports/rapport-porte-n2.md
-rw-r--r--. 1 stephane stephane 19823  1 déc 15:20 tools/porte_n2.py
-rwxr-xr-x. 1 stephane stephane  5708  1 déc 15:21 tools/porte-n2.sh
=== empreintes
0452916f4759da31
bfd8da1100ce6555
faf5a538cb6a06b6
=== arbre (mes fichiers seulement)
?? reports/porte-n2.json
?? reports/rapport-porte-n2.md
?? tools/porte-n2.sh
?? tools/porte_n2.py
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && chmod 644 reports/rapport-porte-n2.md && ls -l reports/rapport-porte-n2.md | cut -d' ' -f1", "description": "Uniformiser les permissions de la fiche"}`

  ```
-rw-r--r--.
  ```

- **todo_write** `{"todos": [{"content": "Retrouver et reproduire le checkpoint de la porte (2,7856)", "status": "completed"}, {"content": "Mesurer test, déterminisme et contrôle permuté", "status": "completed"}, {"content": "Mesurer le palier 1 (absolu et RoPE) et nommer la limite de corpus", "status": "completed"}, … [273 caractères tronqués]`

  ```
Updated todo list: 0 pending, 1 in progress, 5 completed.
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur au parent

- **send_message** `{"agent_id": "868aa6c8-7570-437a-a51a-c50d37c2e49c", "message": "PORTE N2 — construite, mesurée, testée. Aucun commit ; en-cours/roadmap/AGENTS/journal/docs non touchés.\n\n1) CORRECTION DU BRIEF. Le checkpoint de 2,7856 n'est PAS un mix1024 : c'est work/n2ac/propre512-8k.pt (34 301 224 params, RoPE … [3855 caractères tronqués]`

  ```
message delivered to agent 868aa6c8-7570-437a-a51a-c50d37c2e49c
  ```

### 🤖 Assistant

⏵ Clôture de la mission et synthèse

**Mission N2 remplie** — porte construite, mesurée, testée. Aucun commit ; `docs/pilotage/en-cours.md`, `roadmap.md`, `AGENTS.md`, `journal/` intacts.

## Le checkpoint (correction du brief)

Le 2,7856 n'est pas un `mix1024-*` mais **`work/n2ac/propre512-8k.pt`** : 34 301 224 params, RoPE, `window` 512, entraîné sur `data/corpus_propre/train.txt`, 137 248 474 o, sha256 `37c5673b…eefc`. Au même mètre à 1 024 sur le corpus propre : `mix1024-30k` = **4,6855**, `mix1024-60k` = **4,5406** (34 M RoPE, mais corpus wiki_mix de 1 Go).

## PPL mesurées

| mesure | valeur |
|---|---:|
| val 1 024, exécution 1 | **2,7856** |
| val 1 024, exécution 2 | **2,7856** (déterminisme) |
| test 1 024 | **2,8566** |
| permuté graine 0, même canal | **1 636,1104** |
| **seuil 2,5** | manque **0,2856** (val), **0,3566** (test) |

Le permuté publié (1 692,39) n'est **pas** reproduit à l'identique : son protocole n'est documenté nulle part ; la porte épingle son propre contrôle à `> 100`.

## La porte

`tools/porte-n2.sh` (+ `tools/porte_n2.py`) :
```bash
tools/porte-n2.sh                                  # non-régression ≤ 2,80, code 0
tools/porte-n2.sh --mode chantier                  # seuil < 2,5, code 1 aujourd'hui
tools/porte-n2.sh --json reports/porte-n2.json
tools/porte-n2.sh work/n2ac/mix1024-100m-palier1.pt --mode mesure
```
Contrôles : sha256 checkpoint + corpus, val 2×, test, permuté, cohérence ±0,01 avec 2,7856. Codes **0/1/2** (2 = mesure non établie). Coût **27 s**. Tests observés : nominal 0, chantier 1, palier 1 mesure 0, mix1024-30k défaut 1, checkpoint absent 2, longueur 512 2, auto-test permutation 1. Intégration : `PORTES=n2 … toutes-les-portes.sh` → **1 verte, 28 s**.

## Palier 1 — mesuré, pas comparé

`mix1024-100m-palier1.pt` : 73 366 568 params, positions **absolues**, `window` 256, corpus wiki 3,69 Go, `ppl_val` sidecar **3,0209** (fin de train, 65 536 jetons). Sur le corpus propre : absolu fidèle **13,4683** à 1 024 (21,1246 à 256) ; mètre RoPE de la porte (inadapté) **34,4472**. **Aucun** n'est comparable au 3,02 ni à 2,5 : trois écarts (corpus, architecture, protocole). `--mode mesure` n'applique ni n'imprime aucun seuil.

## Fichiers

`tools/porte-n2.sh`, `tools/porte_n2.py`, `reports/rapport-porte-n2.md`, `reports/porte-n2.json` ; traces non suivies dans `work/porte-n2/` (dont `palier1-mesure.json` et la passe filtrée).

## Ce qui pourrait être faux

- 2,7856 est le **meilleur de quatre longueurs choisi sur la validation** ; le test laisse 0,3566.
- La marge de non-régression est de **0,0144** et la tolérance de cohérence de **0,01** : un changement de torch/carte peut rougir sans que le checkpoint ait bougé.
- Le mètre n'évalue que 128 fenêtres (**≈ 73 %** de la validation), pas le split entier.
- L'architecture est lue dans le **sidecar** (sha256 = poids, pas config) ; `charge_rope` charge en `strict=False`.
- Une graine, un run, un torch (2.11.0+cu130), une carte.
- **Décision à prendre** : la porte dépend de `work/` et `data/` non suivis ; sur un clone neuf elle sort 2 → rouge non tolérée, et elle n'est pas déclarée dans `references-non-regression.md` (docs/ hors mission). À trancher : déclaration « circonstance locale », promotion du mètre + checkpoint dans `tools/`, ou retrait du glob.

