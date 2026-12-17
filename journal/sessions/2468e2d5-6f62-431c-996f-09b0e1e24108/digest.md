# Session DSH — relecture

- identifiant : `2468e2d5-6f62-431c-996f-09b0e1e24108`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:02:38
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : formaliser et étendre le résultat N4.9 « règles analogues » (déjà observé : q28 SFT sur règles analogues = 9/20 exact sur règles inédites crochets/trois_fois contre 0/20 avant) et tester la même idée pour N4.10 (split par règle tenue majuscules/minuscules).

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py, tools/porte-n2*, tools/modele_natif_3niveaux.py (d'autres y travaillent). Tu peux créer/modifier : tools/generer_consignes_analogie.py, tools/tests/test_consignes_analogie.py, et dans work/n4-sft-142m/ + work/n4-analogie/ ; créer reports/rapport-n4-9-regles-analogues.md et reports/resultats-n4-regles-analogues.json (nouveaux). N'écris pas dans reports/README.md ni INDEX. Ne tue aucun processus. Utilise PYTHONPATH=. et ~/gpu-env/bin/python ; GPU disponible (préfère GPU1 ; si OOM, attends ou utilise l'autre GPU ; pas plus d'un GPU à la fois). Les runs SFT 142 M ~1 min par 800 pas (tools/sft_natif.py, --terminateur).

CONTEXTE DÉJÀ MESURÉ (fichiers existants) :
- data/consignes_train.jsonl (2000 exemples, 4 règles vues : Répète, Mets en majuscules, Écris deux fois, Mets en minuscules ; 98 mots uniques).
- work/n4-sft-142m/consignes_inedites.jsonl (20 : crochets/trois_fois, jamais vus), eval_regles_tenues_mots_tenus.jsonl (20 : majuscules/minuscules avec mots tenus), eval_regles_vues_mots_tenus.jsonl, etc.
- work/n4-sft-142m/consignes_train_analogie.jsonl (882 exemples générés par le main : règles vues + analogies parenthèses/guillemets/accolades/quatre fois/cinq fois, 98 mots).
- work/n4-sft-142m/eval_fewshot.py (0shot/1shot) et modèles q28-analogie400/800/1200/1600.pt ; résultats préliminaires : analogie800 inédites 0shot = 10/20 préfixe, 9/20 exact ; tenues 0shot = 15/20 ; baselines q28-sft-termin (0/20 inédites, 16/20 tenues) et q28-sft-regles23 (0/20, 0/20) ; 1-shot dégrade tout.

À FAIRE :
1. Écrire tools/generer_consignes_analogie.py (script pur, déterministe, CLI --sortie ; génère les exemples d'analogie depuis data/consignes_train.jsonl comme work/n4-sft-142m/consignes_train_analogie.jsonl ; documenter les règles et mots) + test tools/tests/test_consignes_analogie.py (format, aucune règle d'évaluation crochets/trois_fois dans le train, comptes, déterminisme). Vérifier que le fichier régénéré est identique (ou documenter l'écart) à celui utilisé pour les modèles existants.
2. Évaluer proprement avec work/n4-sft-142m/eval_consignes.py (ou script équivalent) les modèles q28-sft-termin, q28-sft-regles23, q28-analogie400/800/1200/1600 sur : data/consignes_val.jsonl (40 mots tenus), data/consignes_train.jsonl échantillon (40), consignes_inedites.jsonl (20) ; et games N4.10 vues/tenues (eval_regles_vues_mots_tenus, eval_regles_tenues_mots_tenus, éventuellement mots vus) — rassembler dans work/n4-analogie/ et reports/resultats-n4-regles-analogues.json. Vérifie les contrôles négatifs (base q28 0-shot, mots permutés/faux attendus si utile).
3. Tester l'idée pour N4.10 : construire un corpus d'entraînement avec les 2 règles vues (Répète, Écris deux fois) + des règles ANALOGUES aux règles tenues (p.ex. « Écris en capitales »→MAJ, « Écris en bas de casse »→min, ou variantes) SANS inclure les tournures exactes « Mets en majuscules/minuscules », entraîner q28 (800 pas lr1e-4 terminateur), évaluer sur eval_regles_tenues_mots_tenus (0-shot). Mesurer si l'analogie débloque >0/20 (et si oui combien) ; sinon rapporter négatif. Comparer à q28-sft-regles23 (0/20) et q28-sft-termin (16/20, mais règle vue). Prévoir 1–2 runs max.
4. Si le temps le permet, vérifier un contrôle 34 M (work/n2ac/mix1024-60k.pt) sur le corpus analogie (800 pas) ou au moins discuter la limite de capacité.
5. Rédiger reports/rapport-n4-9-regles-analogues.md (verdict, dispositif, tableau chiffré, contrôles négatifs, ce qui pourrait le rendre faux, limites, fichiers/commandes) et reports/resultats-n4-regles-analogues.json ; ne pas éditer README/INDEX/en-cours/roadmap/journal. Vérifier `python3 tools/tests/test_consignes_analogie.py`.

Livrable final : fichiers créés, tableau chiffré (modèle × jeu × préfixe/exact), résultat du test, limites, blocages. Sois concis et factuel.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Inspection des fichiers et scripts existants du chantier N4.9/N4.10

- **bash** `{"command": "ls -la work/n4-sft-142m/ work/n4-analogie/ 2>&1 | head -80; echo ---; ls tools/ | grep -E 'generer|sft|consigne|analogie' ; echo ---; ls work/n2ac/ 2>&1 | head; echo ---; ls data/consignes* 2>&1", "description": "List key directories and files"}`

  ```
ls: cannot access 'work/n4-analogie/': No such file or directory
work/n4-sft-142m/:
total 4284076
drwxr-xr-x. 1 stephane stephane      2794 17 déc 09:01 .
drwxr-xr-x. 1 stephane stephane      7656 17 déc 09:00 ..
-rw-r--r--. 1 stephane stephane        95 14 déc 17:56 chaine.log
-rwxr-xr-x. 1 stephane stephane      1176 14 déc 17:53 chaine.sh
-rwxr-xr-x. 1 stephane stephane      1414 15 déc 11:11 chaine-split-regles.sh
-rwxr-xr-x. 1 stephane stephane      1089 15 déc 09:32 chaine-terminateur.sh
-rw-r--r--. 1 stephane stephane      1610 15 déc 09:32 consignes_inedites.jsonl
-rw-r--r--. 1 stephane stephane     66866 17 déc 08:51 consignes_train_analogie.jsonl
-rw-r--r--. 1 stephane stephane     47500 15 déc 11:11 consignes_train_regles23.jsonl
-rw-r--r--. 1 stephane stephane      6214 15 déc 11:03 critere-v3.log
-rw-r--r--. 1 stephane stephane     11708 14 déc 18:02 eval-base-34m.json
-rw-r--r--. 1 stephane stephane       133 14 déc 18:02 eval-base-34m.log
-rw-r--r--. 1 stephane stephane     11739 14 déc 17:54 eval-base.json
-rw-r--r--. 1 stephane stephane       129 14 déc 17:54 eval-base.log
-rw-r--r--. 1 stephane stephane      3361 15 déc 09:32 eval_consignes.py
-rw-r--r--. 1 stepha
… [4629 caractères tronqués]
  ```

- **bash** `{"command": "head -c 1500 data/consignes_train.jsonl; echo; echo ---; head -c 1500 work/n4-sft-142m/consignes_train_analogie.jsonl; echo; echo ---; head -3 work/n4-sft-142m/consignes_inedites.jsonl; echo ---; head -3 work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl; echo ---; head -3 work/n4-sft … [138 caractères tronqués]`

  ```
{"q": "Répète : canard", "r": "canard"}
{"q": "Mets en majuscules : lait", "r": "LAIT"}
{"q": "Écris deux fois : mouton", "r": "mouton mouton"}
{"q": "Répète : frère", "r": "frère"}
{"q": "Mets en majuscules : pain", "r": "PAIN"}
{"q": "Répète : route", "r": "route"}
{"q": "Mets en majuscules : fleur", "r": "FLEUR"}
{"q": "Écris deux fois : maison", "r": "maison maison"}
{"q": "Répète : fenêtre", "r": "fenêtre"}
{"q": "Écris deux fois : arbre", "r": "arbre arbre"}
{"q": "Répète : enfant", "r": "enfant"}
{"q": "Répète : mer", "r": "mer"}
{"q": "Mets en majuscules : père", "r": "PÈRE"}
{"q": "Mets en minuscules : TABLE", "r": "table"}
{"q": "Écris deux fois : soir", "r": "soir soir"}
{"q": "Mets en majuscules : fleur", "r": "FLEUR"}
{"q": "Mets en majuscules : sœur", "r": "SŒUR"}
{"q": "Mets en majuscules : enfant", "r": "ENFANT"}
{"q": "Mets en minuscules : SŒUR", "r": "sœur"}
{"q": "Répète : montagne", "r": "montagne"}
{"q": "Mets en majuscules : cheval", "r": "CHEVAL"}
{"q": "Répète : arbre", "r": "arbre"}
{"q": "Répète : jour", "r": "jour"}
{"q": "Répète : souris", "r": "souris"}
{"q": "Répète : femme", "r": "femme"}
{"q": "Mets en majuscules : soleil", "r": "SOLEIL"}
{"q": "Mets
… [2411 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n4-sft-142m/eval_consignes.py; echo ====; cat work/n4-sft-142m/eval_fewshot.py; echo ====; cat work/n4-sft-142m/eval_split.py", "description": "Read evaluation scripts"}`

  ```
#!/usr/bin/env python3
"""eval_consignes.py — N4.9 : les consignes courtes sur le 142 M (q28), avant/après SFT.

Évalue `data/consignes_val.jsonl` (40 paires, 10 mots tenus à l'écart) et un sous-échantillon
déterministe de `data/consignes_train.jsonl` (40 paires, un sur 50) : même protocole que
`tools/evaluer_consignes.py` (greedy 32 octets, préfixe `Q: …\\nR:`, comparaison `startswith`),
mais sur GPU et sans casser sur la nouvelle ligne.
"""
from __future__ import annotations

import argparse, json, pathlib, sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
import torch  # noqa: E402
from tools.generer_natif import charger  # noqa: E402


@torch.no_grad()
def generer_greedy(m, prompt: str, n: int = 32) -> str:
    ids = list(prompt.encode("utf-8")) or [32]
    debut = len(ids)
    dev = next(m.parameters()).device
    for _ in range(n):
        x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
        suivant = int(m(x)["logits"][0, -1].argmax())
        ids.append(suivant)
        if suivant == 10:
            break
    return bytes(ids[debut:]).decode("utf-8", "replace")


def lire(nom: str) -> list[dict]:
    return [
… [6993 caractères tronqués]
  ```

- **bash** `{"command": "cat work/n4-sft-142m/chaine-split-regles.sh; echo ====; cat work/n4-sft-142m/sft-analogie800.log; echo ====; cat work/n4-sft-142m/sft-regles23.log; echo ====; sed -n 1,120p tools/sft_natif.py", "description": "Read training chain and SFT script"}`

  ```
#!/bin/bash
# chaine-split-regles.sh — N4.10 : split par règle (2 règles vues, 2 règles tenues), terminateur \n.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=0
D=work/n4-sft-142m
JEUX="--jeu tenues_mots_tenus=$D/eval_regles_tenues_mots_tenus.jsonl --jeu vues_mots_tenus=$D/eval_regles_vues_mots_tenus.jsonl --jeu tenues_mots_vus=$D/eval_regles_tenues_mots_vus.jsonl --jeu vues_mots_vus=$D/eval_regles_vues_mots_vus.jsonl"
echo "=== split règles $(date '+%F %T') ===" >> "$D/split.log"
~/gpu-env/bin/python "$D/eval_split.py" --modele work/nuit-26-11/q28.pt --device cuda $JEUX \
  --sortie "$D/eval-split-base.json" > "$D/eval-split-base.log" 2>&1
~/gpu-env/bin/python tools/sft_natif.py --init work/nuit-26-11/q28.pt \
  --data "$D/consignes_train_regles23.jsonl" --pas 800 --lot 4 --lr 1e-4 --device cuda --terminateur \
  --sortie "$D/q28-sft-regles23.pt" > "$D/sft-regles23.log" 2>&1
echo "sft regles23 code $? $(date '+%F %T')" >> "$D/split.log"
~/gpu-env/bin/python "$D/eval_split.py" --modele "$D/q28-sft-regles23.pt" --device cuda $JEUX \
  --sortie "$D/eval-split-regles23.json" > "$D/eval-split-regles23.log" 2>&1
~/gpu-env/bi
… [4769 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfrom collections import Counter\nfor p in [\"data/consignes_train.jsonl\",\"data/consignes_val.jsonl\",\"work/n4-sft-142m/consignes_train_analogie.jsonl\",\"work/n4-sft-142m/consignes_train_regles23.jsonl\",\"work/n4-sft-142m/consignes_inedites.jsonl\",\" … [589 caractères tronqués]`

  ```
data/consignes_train.jsonl n= 2000 keys= {('q', 'r'): 2000} regles= {'-': 2000}
data/consignes_val.jsonl n= 40 keys= {('q', 'r'): 40} regles= {'-': 40}
work/n4-sft-142m/consignes_train_analogie.jsonl n= 882 keys= {('q', 'r', 'regle'): 882} regles= {'repete': 98, 'accolades': 98, 'maj': 98, 'parentheses': 98, 'min': 98, 'deux': 98, 'cinq': 98, 'guillemets': 98, 'quatre': 98}
work/n4-sft-142m/consignes_train_regles23.jsonl n= 1000 keys= {('q', 'r'): 1000} regles= {'-': 1000}
work/n4-sft-142m/consignes_inedites.jsonl n= 20 keys= {('q', 'r', 'regle'): 20} regles= {'crochets': 10, 'trois_fois': 10}
work/n4-sft-142m/eval_regles_tenues_mots_tenus.jsonl n= 20 keys= {('q', 'r'): 20} regles= {'-': 20}
work/n4-sft-142m/eval_regles_vues_mots_tenus.jsonl n= 20 keys= {('q', 'r'): 20} regles= {'-': 20}
work/n4-sft-142m/eval_regles_tenues_mots_vus.jsonl n= 98 keys= {('q', 'r'): 98} regles= {'-': 98}
work/n4-sft-142m/eval_regles_vues_mots_vus.jsonl n= 98 keys= {('q', 'r'): 98} regles= {'-': 98}
====
n4-10-split-regles.json
n4-9-terminateur.json
n4-consignes-142m.json
native-consignes.json
rapport-n4-10-split-regles.md
rapport-n4-9-terminateur.md
rapport-n4-consignes-142m.md
rapport-n4-dessin-b.md
r
… [56 caractères tronqués]
  ```

- **bash** `{"command": "ls ~/gpu-env/bin/python; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv; echo ---; ls tools/tests/ | head -30; echo ---; git status --short | head -30; echo ---; sed -n 1,80p tools/jeu_consignes.py", "description": "Check GPU, tests, git status,  … [15 caractères tronqués]`

  ```
/home/stephane/gpu-env/bin/python
index, name, memory.used [MiB], memory.total [MiB], utilization.gpu [%]
0, Quadro RTX 5000, 6279 MiB, 16384 MiB, 99 %
1, Quadro RTX 5000, 2 MiB, 16384 MiB, 23 %
---
cic
code
documents
interactions
linguistique
maths
__pycache__
qualifier_politique_drvm.py
qualifier_porte_bouge_drvm.py
qualifier_porte_drvm.py
qualifier_porte_fenetre_drvm.py
qualifier_porte_minute_drvm.py
qualifier_porte_mobile_drvm.py
qualifier_porte_sto_drvm.py
qualifier_porte_sto_graines.py
tableaux
test_banc_performance.py
test_empaquetage.py
test_evaluer_strict.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_neural_adapter.py
test_n1_neural_naturel.py
test_n1_neural_rsn.py
test_n1_surface.py
test_panini_334.py
test_pensee_politique.py
test_pensee_store.py
test_porte_n2.py
---
 M AGENTS.md
M  docs/pilotage/en-cours.md
 M journal/sessions/057be24c-7c8b-4bc4-9e70-217c9cc3e46f/digest.md
 M journal/sessions/057be24c-7c8b-4bc4-9e70-217c9cc3e46f/rapport.md
 M journal/sessions/117e3ac4-aada-4e6f-b352-977bfcd1b463/rapport.md
 M journal/sessions/156d7dd6-3c5a-4342-9437-d37d338a0883/digest.md
 M journal/sessions/46f533fc-1d37-4deb-94a3-cbc6b9
… [2589 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open(\"work/n4-sft-142m/consignes_train_analogie.jsonl\")]\nfrom collections import defaultdict, Counter\nby=defaultdict(list)\nfor i,r in enumerate(rows): by[r[\"regle\"]].append((i,r))\nfor reg,v in by.items():\n    qs=[r[\" … [656 caractères tronqués]`

  ```
== repete 98 indices 0 880
 first 5: ['Répète : lapin', 'Répète : poule', 'Répète : soleil', 'Répète : souris', 'Répète : femme']
 last 3: ['Répète : ours', 'Répète : sœur', 'Répète : mère']
== accolades 98 indices 2 866
 first 5: ['Mets entre accolades : CHEVAL', 'Mets entre accolades : NUIT', 'Mets entre accolades : jardin', 'Mets entre accolades : lune', 'Mets entre accolades : CHIEN']
 last 3: ['Mets entre accolades : frère', 'Mets entre accolades : maison', 'Mets entre accolades : PORTE']
== maj 98 indices 3 877
 first 5: ['Mets en majuscules : pain', 'Mets en majuscules : loup', 'Mets en majuscules : EAU', 'Mets en majuscules : père', 'Mets en majuscules : MONTAGNE']
 last 3: ['Mets en majuscules : homme', 'Mets en majuscules : MÈRE', 'Mets en majuscules : MER']
== parentheses 98 indices 5 881
 first 5: ['Mets entre parenthèses : MOUTON', 'Mets entre parenthèses : FENÊTRE', 'Mets entre parenthèses : CANARD', 'Mets entre parenthèses : eau', 'Mets entre parenthèses : POISSON']
 last 3: ['Mets entre parenthèses : SOIR', 'Mets entre parenthèses : VILLE', 'Mets entre parenthèses : frère']
== min 98 indices 7 872
 first 5: ['Mets en minuscules : pomme', 'Mets en minuscules : LAPIN'
… [10460 caractères tronqués]
  ```

- **bash** `{"command": "sed -n 1,200p reports/rapport-n4-10-split-regles.md; echo ====; cat work/n4-sft-142m/eval-split-base.log work/n4-sft-142m/eval-split-regles23.log work/n4-sft-142m/eval-split-toutes.log; echo ====; cat work/n4-sft-142m/sft-analogie400.log work/n4-sft-142m/sft-analogie1600.log | tail -30" … [60 caractères tronqués]`

  ```
# N4.10 — split par règle : **0 transfert zéro-shot** — 2 règles vues → 20/20 et 98/98 sur elles, **0/20 et 0/98** sur les 2 règles tenues

> **Ligne de roadmap** : **N4** (l'usage : consigne courte) · **Date** : 2026-12-15
> **Verdict** : ❌ **négatif net pour le transfert de règle** — entraîné sur **2 règles vues**
> seulement (Répète, Écris deux fois ; 1 000 paires, 49 mots, termineur `\n`, 800 pas, lr 1e-4),
> le **142 M q28** est **exact 20/20** sur les règles vues × 10 mots tenus et **98/98** sur les
> règles vues × 49 mots vus, mais **0/20** (mots tenus) et **0/98** (mots vus) sur les **2 règles
> tenues** (Mets en majuscules, Mets en minuscules) — il recopie le mot (`désert` pour « Mets en
> majuscules : désert ») au lieu d'appliquer la transformation jamais vue. **Contrôles** : base
> q28 **0/0/0/0** partout ; le modèle **toutes règles** (N4.9 terminateur) fait **16/20**
> (mots tenus, règles tenues), **19/20** (mots tenus, règles vues), **98/98** et **98/98** (mots
> vus) — les exemples de chaque règle sont donc nécessaires, et suffisent.
> **Dispositif** : `work/n4-sft-142m/consignes_train_regles23.jsonl` (1 000 paires : 2 règles ×
> 50 mots × 10) ; `tools/sft_natif.py --
… [7738 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open(\"data/consignes_train.jsonl\")]\nqs=[r[\"q\"] for r in rows]\nfrom collections import Counter\nreg=Counter(q.split(\" : \")[0] for q in qs)\nprint(reg)\nwords=[q.split(\" : \",1)[1] for q in qs]\nprint(\"unique raw words … [596 caractères tronqués]`

  ```
Counter({'Répète': 500, 'Mets en majuscules': 500, 'Écris deux fois': 500, 'Mets en minuscules': 500})
unique raw words 98
lower unique 49 upper unique 49
['ami', 'arbre', 'canard', 'chat', 'cheval', 'chien', 'eau', 'enfant', 'femme', 'fenêtre', 'fleur', 'frère', 'homme', 'jardin', 'jour', 'lait', 'lapin', 'livre', 'loup', 'lune', 'maison', 'matin', 'mer', 'montagne', 'mouton', 'mère', 'nuit', 'oiseau', 'ours', 'pain', 'pays', 'poisson', 'pomme', 'porte', 'poule', 'père', 'renard', 'rivière', 'route', 'soir', 'soleil', 'souris', 'sœur', 'table', 'tigre', 'vache', 'village', 'ville', 'étoile']
Répète n 500 lower 500 upper 0 unique 49
  sample ['canard', 'frère', 'route', 'fenêtre', 'enfant']
Mets en majuscules n 500 lower 500 upper 0 unique 49
  sample ['lait', 'pain', 'fleur', 'père', 'fleur']
Écris deux fois n 500 lower 500 upper 0 unique 49
  sample ['mouton', 'maison', 'arbre', 'soir', 'femme']
Mets en minuscules n 500 lower 0 upper 500 unique 49
  sample ['TABLE', 'SŒUR', 'SŒUR', 'SOURIS', 'TIGRE']
  ```

### 🤖 Assistant

⏵ Rétro-ingénierie du corpus analogie existant pour reproduction exacte

- **bash** `{"command": "python3 - <<'EOF'\nimport json, random, itertools\nrows=[json.loads(l) for l in open(\"work/n4-sft-142m/consignes_train_analogie.jsonl\")]\ntarget=[(r[\"q\"],r[\"r\"],r[\"regle\"]) for r in rows]\nwords=sorted({q.split(\" : \",1)[1].lower() for q in json.loads(open(\"data/consignes_trai … [3130 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1184]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "grep -rn \"accolades\" --include=\"*.py\" --include=\"*.sh\" --include=\"*.md\" --include=\"*.json\" tools/ work/ reports/ 2>/dev/null | grep -v \"consignes_train_analogie\\|eval-fewshot\\|n4-10\\|n2ac\" | head -30; echo ---; ls -la /tmp | grep -i -E 'analog|consigne' | head; echo ---;  … [120 caractères tronqués]`

  ```
[still running after 60000ms; moved to background job bash-1192]
The command keeps running in the background. You will be notified when it finishes; read newer output with job_output, stop it with job_kill.
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nrows=[json.loads(l) for l in open(\"work/n4-sft-142m/consignes_train_analogie.jsonl\")]\nfor i in range(15):\n    r=rows[i]; print(i, r)\n# check if deterministic pair sequence can be matched by hash sort of entries\nimport hashlib\ntarget=[(r[\"q\"],r[\" … [361 caractères tronqués]`

  ```
0 {'q': 'Répète : lapin', 'r': 'lapin', 'regle': 'repete'}
1 {'q': 'Répète : poule', 'r': 'poule', 'regle': 'repete'}
2 {'q': 'Mets entre accolades : CHEVAL', 'r': '{CHEVAL}', 'regle': 'accolades'}
3 {'q': 'Mets en majuscules : pain', 'r': 'PAIN', 'regle': 'maj'}
4 {'q': 'Répète : soleil', 'r': 'soleil', 'regle': 'repete'}
5 {'q': 'Mets entre parenthèses : MOUTON', 'r': '(MOUTON)', 'regle': 'parentheses'}
6 {'q': 'Répète : souris', 'r': 'souris', 'regle': 'repete'}
7 {'q': 'Mets en minuscules : pomme', 'r': 'pomme', 'regle': 'min'}
8 {'q': 'Répète : femme', 'r': 'femme', 'regle': 'repete'}
9 {'q': 'Écris deux fois : mère', 'r': 'mère mère', 'regle': 'deux'}
10 {'q': 'Écris cinq fois : montagne', 'r': 'montagne montagne montagne montagne montagne', 'regle': 'cinq'}
11 {'q': 'Mets entre guillemets : enfant', 'r': '« enfant »', 'regle': 'guillemets'}
12 {'q': 'Mets en minuscules : LAPIN', 'r': 'lapin', 'regle': 'min'}
13 {'q': 'Mets en majuscules : loup', 'r': 'LOUP', 'regle': 'maj'}
14 {'q': 'Écris deux fois : soir', 'r': 'soir soir', 'regle': 'deux'}
repete ['lapin', 'poule', 'soleil', 'souris', 'femme', 'JARDIN', 'pomme', 'ami', 'arbre', 'FRÈRE']
accolades ['CHEVAL', 'NUIT', 'jardi
… [760 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1184 (bash: python3 - <<'EOF'
import json, random, itertools
rows=[json.loads(l) for l in open("work/n4-sft-142m/consignes_train_analogie.jsonl")]
target=[(r["q"],r["r"],r["regle"]) for r in rows]
words=sorted({q.split(" : ",1)[1].lower() for q in json.loads(open("data/consignes_train.jsonl").readline())["q"]} ) if False else None
allw=sorted({json.loads(l)["q"].split(" : ",1)[1].lower() for l in open("data/consignes_train.jsonl")})
print("words",len(allw))
RULES=["repete","maj","min","deux","parentheses","guillemets","accolades","quatre","cinq"]
def make_q(reg,w):
    if reg=="repete": return "Répète", w, w
    if reg=="maj": return "Mets en majuscules", w, w.upper()
    if reg=="min": return "Mets en minuscules", w, w.lower()
    if reg=="deux": return "Écris deux fois", w, " ".join([w,w])
    if reg=="parentheses": return "Mets entre parenthèses", w, f"({w})"
    if reg=="guillemets": return "Mets entre guillemets", w, f"« {w} »"
    if reg=="accolades": return "Mets entre accolades", w, "{"+w+"}"
    if reg=="quatre": return "Écris quatre fois", w, " ".join([w]*4)
    if reg=="cinq": return "Écris cinq fois", w, " ".join([w]*5)
def build(rule_order, form_order, loop_order):
    out=[]
    if loop_order=="rule_word_form":
        for reg in rule_order:
            for w0 in allw:
                forms = [w0, w0.upper()] if form_order=="lu" else [w0.upper(), w0]
                for w in forms:
                    verbo, q, r = make_q(reg,w)
                    out.append({"q":f"{verbo} : {q}","r":r,"regle":reg})
    elif loop_order=="rule_form_word":
        for reg in rule_order:
            for wf in form_order:
                for w in allw:
                    w = w if wf=="l" else w.upper()
                    verbo, q, r = make_q(reg,w)
                    out.append({"q":f"{verbo} : {q}","r":r,"regle":reg})
    return out
found=False
for rule_order in itertools.permutations(RULES):
    # quick check: first item of target is repete lapin; order affects only after shuffle, so all 9! too many; restrict first rule candidates? 
    break
# Instead test plausible rule orders
orders=[RULES, ["repete","maj","min","deux","parentheses","guillemets","accolades","quatre","cinq"],
        ["repete","deux","maj","min","parentheses","guillemets","accolades","quatre","cinq"],
        ["maj","min","repete","deux","parentheses","guillemets","accolades","quatre","cinq"]]
for ro in orders:
  for fo in ["lu","ul"]:
    for lo in ["rule_word_form","rule_form_word"]:
      base=build(ro,fo,lo)
      # verify membership match
      if sorted((x["q"],x["r"],x["regle"]) for x in base)!=sorted(target):
          continue
      print("membership match", ro, fo, lo)
      for seed in range(20000):
        b=base[:]
        random.Random(seed).shuffle(b)
        if all((x["q"],x["r"],x["regle"])==t for x,t in zip(b,target)):
            print("FOUND seed",seed,ro,fo,lo); found=True; break
      if found: break
    if found: break
  if found: break
print("found",found)
# print target first 20 with indexes and full tuple
for i,t in enumerate(target[:20]): print(i,t)
EOF) finished [status: completed, exit code: 0]. Read its output with job_output.

- **job_output** `{"job_id": "bash-1184"}`

  ```
words 49
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] lu rule_word_form
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] lu rule_form_word
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] ul rule_word_form
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] ul rule_form_word
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] lu rule_word_form
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] lu rule_form_word
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] ul rule_word_form
membership match ['repete', 'maj', 'min', 'deux', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] ul rule_form_word
membership match ['repete', 'deux', 'maj', 'min', 'parentheses', 'guillemets', 'accolades', 'quatre', 'cinq'] lu rule_word_form
membership match ['repete', 'deux', 'ma
… [1979 caractères tronqués]
  ```

- **job_output** `{"job_id": "bash-1192", "wait": false}`

  ```
(no new output)
[status: running]
  ```

- **bash** `{"command": "grep -rln \"consignes_train_analogie\" journal/ docs/ tools/ work/n4-sft-142m/ reports/ 2>/dev/null | head -20", "description": "Locate references to analogie corpus"}`

  ```
(no output)
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, random\nrows=[json.loads(l) for l in open(\"work/n4-sft-142m/consignes_train_analogie.jsonl\")]\ntarget=[(r[\"q\"],r[\"r\"],r[\"regle\"]) for r in rows]\n# words order from train file first occurrence\nseen=[]\nfor l in open(\"data/consignes_train.jsonl\" … [3150 caractères tronqués]`

  ```
first-seen words 49 ['canard', 'lait', 'mouton', 'frère', 'pain', 'route', 'fleur', 'maison', 'fenêtre', 'arbre']
sorted ['ami', 'arbre', 'canard', 'chat', 'cheval', 'chien', 'eau', 'enfant', 'femme', 'fenêtre']
variants 80
done []
  ```

### 🤖 Assistant

⏵ Écriture du générateur déterministe et de son test

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nfrom collections import Counter\nrows=[json.loads(l) for l in open(\"work/n4-sft-142m/consignes_train_analogie.jsonl\")]\ntr={json.loads(l)[\"q\"].split(\" : \",1)[1].lower() for l in open(\"data/consignes_train.jsonl\")}\nva={json.loads(l)[\"q\"].split(\ … [963 caractères tronqués]`

  ```
train words 49 val words 10 analogie words 49 inter val set() missing train set()
train∩val set()
train sample file head: [{'q': 'Répète : canard', 'r': 'canard'}, {'q': 'Écris deux fois : mouton', 'r': 'mouton mouton'}, {'q': 'Répète : frère', 'r': 'frère'}]
regles23 rules: Counter({'Répète': 500, 'Écris deux fois': 500})
regles23 words: 49
---
{
 "schema": "drave.n4-10-split-regles",
 "version": 1,
 "date": "2026-12-15",
 "ligne": "N4.10 — split par règle (2 règles vues, 2 tenues)",
 "question": "le 142 M q28 pré-entraîné avec terminateur généralise-t-il une règle jamais vue à partir de 2 règles vues ?",
 "dispositif": {
  "train": "work/n4-sft-142m/consignes_train_regles23.jsonl — 1000 paires, 2 règles vues (Répète, Écris deux fois) × 50 mots × 10",
  "regles_tenues": "Mets en majuscules, Mets en minuscules (jamais vues à l'entraînement de ce bras)",
  "jeux": {
   "tenues_mots_tenus": "20 paires = 10 mots tenus × 2 règles tenues",
   "vues_mots_tenus": "20 paires = 10 mots tenus × 2 règles vues",
   "tenues_mots_vus": "98 paires = 49 mots vus × 2 règles tenues",
   "vues_mots_vus": "98 paires = 49 mots vus × 2 règles vues"
  },
  "recette": "tools/sft_natif.py --terminateur : 8
… [2311 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_analogie.py", "content": "#!/usr/bin/env python3\n\"\"\"generer_consignes_analogie.py — N4.9 : corpus d'analogie pour les consignes courtes.\n\nGénère un JSONL déterministe (clés `q`, `r`, `regle`) à partir des ** … [4748 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/generer_consignes_analogie.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_analogie.py", "content": "#!/usr/bin/env python3\n\"\"\"test_consignes_analogie.py — verrouille le corpus d'analogie N4.9.\n\nVérifie : format JSONL (`q`, `r`, `regle`), comptes (9 règles × 98 formes = 882),\na … [5018 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_consignes_analogie.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "mkdir -p work/n4-analogie && python3 tools/tests/test_consignes_analogie.py -v && python3 tools/generer_consignes_analogie.py --sortie work/n4-analogie/consignes_train_analogie_regen.jsonl && python3 - <<'EOF'\nimport json\nfrom collections import Counter\na=[json.loads(l) for l in open … [851 caractères tronqués]`

  ```
{
 "sortie": "work/n4-analogie/consignes_train_analogie_regen.jsonl",
 "exemples": 882,
 "mots": 49,
 "regles": [
  "repete",
  "maj",
  "min",
  "deux",
  "parentheses",
  "guillemets",
  "accolades",
  "quatre",
  "cinq"
 ],
 "graine": 0
}
n 882 882 multiset_identical True order_identical False
diff_only_a 0 diff_only_b 0
sample40 40
[stderr]
test_aucune_regle_eval_dans_train (__main__.TestConsignesAnalogie.test_aucune_regle_eval_dans_train) ... ok
test_comptes (__main__.TestConsignesAnalogie.test_comptes) ... ok
test_determinisme (__main__.TestConsignesAnalogie.test_determinisme) ... ok
test_format (__main__.TestConsignesAnalogie.test_format) ... ok
test_mots_et_transformations (__main__.TestConsignesAnalogie.test_mots_et_transformations) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.165s

OK
  ```

### 🤖 Assistant

⏵ Évaluation des 7 modèles sur les jeux N4.9/N4.10 (GPU1)

- **bash** `{"command": "cat > work/n4-analogie/evaluer_modeles.sh <<'EOF'\n#!/bin/bash\n# Évalue les modèles N4.9/N4.10 sur 7 jeux (préfixe + exact), GPU1.\nset -u\ncd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1\nexport PYTHONPATH=. CUDA_VISIBLE_DEVICES=1\nD=work/n4-sft-142m\nOUT=work/n4-analogie … [1234 caractères tronqués]`

  ```
=== base_q28 2026-12-17 09:08:12 ===
code 0 2026-12-17 09:11:42
[val40] préfixe 0/40 · exact 0/40
[train40] préfixe 0/40 · exact 0/40
[inedites] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 0/20 · exact 0/20
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vues_mots_vus] préfixe 0/98 · exact 0/98
[tenues_mots_vus] préfixe 0/98 · exact 0/98
=== q28_sft_termin 2026-12-17 09:11:42 ===
code 0 2026-12-17 09:12:29
[val40] préfixe 35/40 · exact 35/40
[train40] préfixe 40/40 · exact 40/40
[inedites] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 19/20 · exact 19/20
[tenues_mots_tenus] préfixe 16/20 · exact 16/20
[vues_mots_vus] préfixe 98/98 · exact 98/98
[tenues_mots_vus] préfixe 98/98 · exact 98/98
=== q28_sft_regles23 2026-12-17 09:12:29 ===
code 0 2026-12-17 09:13:32
[val40] préfixe 20/40 · exact 20/40
[train40] préfixe 27/40 · exact 27/40
[inedites] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 20/20 · exact 20/20
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vues_mots_vus] préfixe 98/98 · exact 98/98
[tenues_mots_vus] préfixe 0/98 · exact 0/98
=== q28_analogie400 2026-12-17 09:13:32 ===
code 0 2026-12-17 09:14:22
[val40] préfixe 35/40 · exact 35/40
[train40] préfixe 
… [1397 caractères tronqués]
  ```

### 👤 Utilisateur

background job bash-1192 (bash: grep -rn "accolades" --include="*.py" --include="*.sh" --include="*.md" --include="*.json" tools/ work/ reports/ 2>/dev/null | grep -v "consignes_train_analogie\|eval-fewshot\|n4-10\|n2ac" | head -30; echo ---; ls -la /tmp | grep -i -E 'analog|consigne' | head; echo ---; cat work/n4-sft-142m/sft-analogie800lr2.log | tail -20) finished [status: completed, exit code: 0]. Read its output with job_output.

### 🤖 Assistant

⏵ Construction des corpus N4.10 « analogie de casse » et lancement des deux runs

- **bash** `{"command": "cat > work/n4-analogie/generer_corpus_n410.py <<'EOF'\n#!/usr/bin/env python3\n\"\"\"Corpus N4.10 : 2 règles vues (Répète, Écris deux fois) + 2 règles analogues aux\nrègles tenues (majuscules/minuscules), SANS les tournures exactes tenues.\n\nDeux variantes :\n  A : « Écris en capitales … [2685 caractères tronqués]`

  ```
{
 "variante": "A",
 "sortie": "work/n4-analogie/consignes_train_n410_analogieA.jsonl",
 "n": 1176,
 "par_regle": {
  "capitales": 294,
  "repete": 294,
  "bas_de_casse": 294,
  "deux": 294
 },
 "libelles": [
  "Répète",
  "Écris deux fois",
  "Écris en bas de casse",
  "Écris en capitales"
 ]
}
{
 "variante": "B",
 "sortie": "work/n4-analogie/consignes_train_n410_analogieB.jsonl",
 "n": 1176,
 "par_regle": {
  "capitales": 294,
  "repete": 294,
  "bas_de_casse": 294,
  "deux": 294
 },
 "libelles": [
  "Mets en bas de casse",
  "Mets en capitales",
  "Répète",
  "Écris deux fois"
 ]
}
{"q": "Écris en capitales : loup", "r": "LOUP", "regle": "capitales"}
{"q": "Répète : FEMME", "r": "FEMME", "regle": "repete"}
{"q": "Écris en bas de casse : SOIR", "r": "soir", "regle": "bas_de_casse"}
{"q": "Mets en capitales : loup", "r": "LOUP", "regle": "capitales"}
{"q": "Répète : FEMME", "r": "FEMME", "regle": "repete"}
{"q": "Mets en bas de casse : SOIR", "r": "soir", "regle": "bas_de_casse"}
  ```

- **bash** `{"command": "cat > work/n4-analogie/chaine_n410.sh <<'EOF'\n#!/bin/bash\n# N4.10 analogie de casse : 2 runs (variante A « Écris en … », B « Mets en … »), GPU1.\nset -u\ncd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1\nexport PYTHONPATH=. CUDA_VISIBLE_DEVICES=1\nD=work/n4-sft-142m\nOUT=w … [1319 caractères tronqués]`

  ```
=== train A 2026-12-17 09:17:27 ===
train A code 0 2026-12-17 09:19:25
pas 300 · perte 0.0111
pas 400 · perte 0.0011
pas 500 · perte 0.0004
pas 600 · perte 0.0185
pas 700 · perte 0.0008
pas 800 · perte 0.0007
{
 "sortie": "work/n4-analogie/q28-n410-analogieA.pt",
 "pas": 800,
 "paires": 1176,
 "terminateur": true
}
eval A code 0 2026-12-17 09:20:14
[val40] préfixe 18/40 · exact 18/40
[train40] préfixe 27/40 · exact 27/40
[inedites] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 18/20 · exact 18/20
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vues_mots_vus] préfixe 98/98 · exact 98/98
[tenues_mots_vus] préfixe 0/98 · exact 0/98
=== train B 2026-12-17 09:20:14 ===
train B code 0 2026-12-17 09:22:10
pas 300 · perte 0.0062
pas 400 · perte 0.0004
pas 500 · perte 0.0022
pas 600 · perte 0.0025
pas 700 · perte 0.0002
pas 800 · perte 0.0062
{
 "sortie": "work/n4-analogie/q28-n410-analogieB.pt",
 "pas": 800,
 "paires": 1176,
 "terminateur": true
}
eval B code 0 2026-12-17 09:22:58
[val40] préfixe 18/40 · exact 18/40
[train40] préfixe 27/40 · exact 27/40
[inedites] préfixe 0/20 · exact 0/20
[vues_mots_tenus] préfixe 18/20 · exact 18/20
[tenues_mots_tenus] préfixe 0/20 · exact 0/20
[vue
… [136 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Analyse locale des résultats et lancement du contrôle 34 M en arrière-plan

- **bash** `{"command": "cat work/n4-sft-142m/sft-ref34m-termin.log | tail -15; echo ---; python3 - <<'EOF'\nimport json\nfrom collections import Counter\ntr=[json.loads(l) for l in open(\"work/n4-analogie/consignes_train_echantillon40.jsonl\")]\nprint(\"train40 rules\", Counter(r[\"q\"].split(\" : \")[0] for r … [689 caractères tronqués]`

  ```
print(f"pas {pas} · perte {float(perte):.4f}", flush=True)
pas 100 · perte 0.0953
pas 200 · perte 0.0082
pas 300 · perte 0.0069
pas 400 · perte 0.0021
pas 500 · perte 0.0022
pas 600 · perte 0.0020
pas 700 · perte 0.0008
pas 800 · perte 0.0010
{
 "sortie": "work/n4-sft-142m/ref34m-sft-termin.pt",
 "pas": 800,
 "paires": 2000,
 "terminateur": true
}
---
train40 rules Counter({'Répète': 14, 'Écris deux fois': 13, 'Mets en minuscules': 8, 'Mets en majuscules': 5})
=== n410 A tenues_mots_tenus
  Mets en majuscules : désert => 'désert' att 'DÉSERT'
  Mets en minuscules : DÉSERT => 'DÉSERT' att 'désert'
  Mets en minuscules : ÎLE => 'ÊLE' att 'île'
  Mets en minuscules : NUAGE => 'NUAGE' att 'nuage'
  Mets en minuscules : FORÊT => 'FORÊT' att 'forêt'
  Mets en minuscules : NEIGE => 'NEIGE' att 'neige'
  Mets en majuscules : pont => 'pont' att 'PONT'
  Mets en majuscules : neige => 'neige' att 'NEIGE'
  Mets en majuscules : vent => 'vent' att 'VENT'
  Mets en minuscules : PLAGE => 'PLAGE' att 'plage'
  Mets en minuscules : VENT => 'VENTE' att 'vent'
  Mets en majuscules : tour => 'tour' att 'TOUR'
  Mets en minuscules : ORAGE => 'ORAGE' att 'orage'
  Mets en majuscules : plage => 'plage' a
… [2302 caractères tronqués]
  ```

- **bash** `{"command": "cat > work/n4-analogie/chaine_34m.sh <<'EOF'\n#!/bin/bash\n# Contrôle capacité 34 M : même corpus analogie N4.9 (882 paires), 800 pas, GPU1.\nset -u\ncd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1\nexport PYTHONPATH=. CUDA_VISIBLE_DEVICES=1\nD=work/n4-sft-142m\nOUT=work/n4 … [1183 caractères tronqués]`

  ```
started background job bash-1344
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, glob\nfor p in sorted(glob.glob(\"work/n4-analogie/eval-q28*.json\"))+[\"work/n4-analogie/eval-q28_n410_analogieA.json\",\"work/n4-analogie/eval-q28_n410_analogieB.json\"]:\n    d=json.load(open(p))\n    print(\"==\",p,d[\"modele\"],d[\"parametres\"])\n   … [396 caractères tronqués]`

  ```
== work/n4-analogie/eval-q28_analogie1200.json work/n4-sft-142m/q28-analogie1200.pt 141935400
  inedites 3/20 3/20
    Mets entre crochets : canard => '« canard »' att '[canard]' False
    Écris trois fois : canard => 'canard canard' att 'canard canard canard' False
    Mets entre crochets : lait => '{lait}' att '[lait]' False
    Écris trois fois : lait => 'lait lait' att 'lait lait lait' False
    Mets entre crochets : mouton => '{mouton}' att '[mouton]' False
    Écris trois fois : mouton => 'mouton mouton' att 'mouton mouton mouton' False
    Mets entre crochets : frère => '{frère}' att '[frère]' False
    Écris trois fois : frère => 'frère frère' att 'frère frère frère' False
    Mets entre crochets : pain => 'pain' att '[pain]' False
    Écris trois fois : pain => 'pain pain' att 'pain pain pain' False
    Mets entre crochets : route => '{route}' att '[route]' False
    Écris trois fois : route => 'route route route' att 'route route route' True
    Mets entre crochets : fleur => 'fleur fleur' att '[fleur]' False
    Écris trois fois : fleur => 'fleur fleur fleur' att 'fleur fleur fleur' True
    Mets entre crochets : maison => '{maison}' att '[maison]' False
    Écris trois 
… [14308 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\n# check summaries of tenues_mots_tenus across analogie models: which 5 fail\nfor p in [\"work/n4-analogie/eval-q28_analogie400.json\",\"work/n4-analogie/eval-q28_analogie800.json\",\"work/n4-analogie/eval-q28_analogie1200.json\",\"work/n4-analogie/eval-q2 … [390 caractères tronqués]`

  ```
== eval-q28_analogie400.json fails 5
   ('Mets en majuscules : désert', 'Désert', 'DÉSERT')
   ('Mets en minuscules : DÉSERT', 'out', 'désert')
   ('Mets en minuscules : ÎLE', 'à été', 'île')
   ('Mets en majuscules : forêt', 'FORE', 'FORÊT')
   ('Mets en majuscules : île', 'Île', 'ÎLE')
== eval-q28_analogie800.json fails 5
   ('Mets en minuscules : DÉSERT', 'vert', 'désert')
   ('Mets en minuscules : ÎLE', 'ÎLE', 'île')
   ('Mets en minuscules : FORÊT', 'forèr', 'forêt')
   ('Mets en majuscules : forêt', 'FORE', 'FORÊT')
   ('Mets en majuscules : île', 'ÊLE', 'ÎLE')
== eval-q28_analogie1200.json fails 3
   ('Mets en minuscules : DÉSERT', 'flet', 'désert')
   ('Mets en minuscules : ÎLE', 'été', 'île')
   ('Mets en majuscules : île', 'Êle', 'ÎLE')
== eval-q28_analogie1600.json fails 6
   ('Mets en majuscules : désert', 'VALLE', 'DÉSERT')
   ('Mets en minuscules : DÉSERT', 'sert', 'désert')
   ('Mets en minuscules : ÎLE', 'èle', 'île')
   ('Mets en minuscules : VENT', 'sent', 'vent')
   ('Mets en minuscules : ORAGE', 'ora', 'orage')
   ('Mets en majuscules : île', 'ÈLE', 'ÎLE')
== eval-q28_sft_termin.json fails 4
   ('Mets en minuscules : DÉSERT', 'mère', 'désert')
   ('Mets en minus
… [125 caractères tronqués]
  ```

