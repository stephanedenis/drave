# Session DSH — relecture

- identifiant : `0bc13247-f398-4cf4-be8d-c661ce4a2480`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 02:32:06
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat du run **N2 142 M sur le sous-corpus apparié 3,24 Mo** à partir de `work/nuit-1218/n2-3mo/{142m_3mo.log,mesure-3mo.log,courbe-3mo.log,mesure-3mo.json,courbe-3mo.json,142m_3mo_8k.pt.json}`, du pré-enregistrement `work/n2-large-diagnostic/preregistrement.md` et des rapports `reports/rapport-n2-large-diagnostic.md`, `reports/rapport-n2-large.md`, `reports/rapport-n2-seeds-n5.md` (à référencer sans les réécrire). Faits : sous-corpus `data/corpus_propre_large_3mo/` 3 244 855 o, 32 461 passages, proportions 11,16/52,77/36,07 %, canal, 0/2 814 contamination ; run 8 000 pas, 142 M q28 RoPE 512, lr 1e-4, graine 1, init q28 ; **val 1 024 = 3,5783**, **test = 3,5716**, permutation 1 353,4991, déterminisme identique, **test ≤ val** (alerte split), courbe L128 3,9363, L256 3,7265, L512 3,6321, L1024 3,5783 ; comparaison : référence 2,6835/2,7368, grand large 3,0255/3,0011 → **négatif nommé, encore plus mauvais** (+0,8948 val vs référence, +0,5528 vs large). Vérifie dans les logs/JSON les paramètres/epochs (~10,1 époques comme la référence) et cherche une explication factuelle (perte finale, PPL val du log d'entraînement, longueur/dedup/passages, canal, mélange de domaines) sans inventer ; si tu ne peux pas expliquer, nomme-le comme anomalie à investiguer (ex. qualité/mélange du sous-corpus, canal, fenêtres). Construis `reports/rapport-n2-3mo.md` + `reports/n2-3mo.json` (strict, `allow_nan=False`) ; 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux, tableau comparatif référence/large/3mo, contrôles, limites, prochaine action. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n2-3mo.md` et `reports/n2-3mo.json`.

LIVRABLE : fiche + JSON strict. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection des fichiers du run N2 142M sur 3,24 Mo

- **bash** `{"command": "ls -l work/nuit-1218/n2-3mo/ work/n2-large-diagnostic/preregistrement.md reports/rapport-n2-large-diagnostic.md reports/rapport-n2-large.md reports/rapport-n2-seeds-n5.md 2>&1; echo \"---\"; wc -l work/nuit-1218/n2-3mo/* work/n2-large-diagnostic/preregistrement.md 2>&1", "description":  … [40 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 14507 19 déc 00:05 reports/rapport-n2-large-diagnostic.md
-rw-------. 1 stephane stephane  7748 18 déc 23:35 reports/rapport-n2-large.md
-rw-------. 1 stephane stephane 18202 19 déc 01:17 reports/rapport-n2-seeds-n5.md
-rw-------. 1 stephane stephane  7879 18 déc 23:50 work/n2-large-diagnostic/preregistrement.md

work/nuit-1218/n2-3mo/:
total 1108972
-rw-r--r--. 1 stephane stephane 567761628 19 déc 02:28 142m_3mo_8k.drvm
-rw-r--r--. 1 stephane stephane 567785045 19 déc 02:28 142m_3mo_8k.pt
-rw-r--r--. 1 stephane stephane       542 19 déc 02:28 142m_3mo_8k.pt.json
-rw-r--r--. 1 stephane stephane      9676 19 déc 02:28 142m_3mo.log
-rw-r--r--. 1 stephane stephane       154 19 déc 02:29 courbe-3mo.json
-rw-r--r--. 1 stephane stephane       262 19 déc 02:29 courbe-3mo.log
-rw-r--r--. 1 stephane stephane      4227 19 déc 02:29 mesure-3mo.json
-rw-r--r--. 1 stephane stephane      1091 19 déc 02:29 mesure-3mo.log
---
   1813839 work/nuit-1218/n2-3mo/142m_3mo_8k.drvm
   1813878 work/nuit-1218/n2-3mo/142m_3mo_8k.pt
        21 work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json
       188 work/nuit-1218/n2-3mo/142m_3mo.log
         9 work/nuit-1218/n2-3mo/courbe-3mo.jso
… [218 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des logs courts et JSON de mesure/courbe

- **read** `{"file_path": "work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json"}`
- **read** `{"file_path": "work/nuit-1218/n2-3mo/mesure-3mo.log"}`
- **read** `{"file_path": "work/nuit-1218/n2-3mo/courbe-3mo.log"}`
- **read** `{"file_path": "work/nuit-1218/n2-3mo/courbe-3mo.json"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json</path>
<type>file</type>
<content>
1: {
2:  "modele": "drave-n0-rope",
3:  "parametres": 141935400,
4:  "corpus": "data/corpus_propre_large_3mo/train.txt",
5:  "octets": 3244855,
6:  "pas": 8000,
7:  "seq": 512,
8:  "lot": 8,
9:  "lr": 0.0001,
10:  "graine": 1,
11:  "window": 512,
12:  "positions": "rope",
13:  "init": "work/nuit-26-11/q28.pt",
14:  "perte_finale": 1.016634464263916,
15:  "ppl_val": 3.922787794885866,
16:  "jetons_val": 32768,
17:  "tetes": true,
18:  "drvm": "work/nuit-1218/n2-3mo/142m_3mo_8k.drvm",
19:  "sha256_drvm": "5378c7d26de543c92c090eaddf3b365e1eb859f62c2f7b791cf899651833ba78",
20:  "duree_s": 4533.1213755607605
21: }

(End of file - total 21 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/mesure-3mo.log</path>
<type>file</type>
<content>
1: === PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
2:   point        : work/nuit-1218/n2-3mo/142m_3mo_8k.pt (567 785 045 o)
3:   sha256       : 4ba56b56db79abad…8134  (HORS RÉFÉRENCE)
4:   sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre_large_3mo/train.txt
5:   corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
6:   mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
7:   val   1 024 : 3,5783   (12.0 s)
8:   val   1 024 : 3,5783   (11.8 s, exécution 2)
9:   test  1 024 : 3,5716   (12.0 s)
10:   perm. 1 024 : 1353,4991   (12.0 s, graine 0, même canal)
11:   contrôles    : déterminisme identique · permutation sensible · test SOUS le val
12:   seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
13:   ⚠️  test (3,5716) ≤ val (3,5783) : vérifier le split
14:   ✅ porte-n2 : mesure établie : PPL 3,5783 ; aucun seuil appliqué
15:   json         : work/nuit-1218/n2-3mo/mesure-3mo.json
16: === mesure 3mo fin
… [76 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/courbe-3mo.log</path>
<type>file</type>
<content>
1:   L128 : 3.9363
2:   L256 : 3.7265
3:   L512 : 3.6321
4:   L1024 : 3.5783
5: {"fichier": "142m_3mo_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 3.9363, "L256": 3.7265, "L512": 3.6321, "L1024": 3.5783}
6: === courbe 3mo finie code 0 2026-12-19 02:29:44 ===

(End of file - total 6 lines)
</content>
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/courbe-3mo.json</path>
<type>file</type>
<content>
1: {
2:  "fichier": "142m_3mo_8k.pt",
3:  "val": "data/corpus_propre",
4:  "positions": "rope",
5:  "L128": 3.9363,
6:  "L256": 3.7265,
7:  "L512": 3.6321,
8:  "L1024": 3.5783
9: }

(End of file - total 9 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\np='work/nuit-1218/n2-3mo/mesure-3mo.json'\nd=json.load(open(p))\nprint(json.dumps(d, ensure_ascii=False, indent=1))\nPY", "description": "Print measurement JSON contents"}`

  ```
{
 "porte": "porte-n2",
 "version": 2,
 "date_utc": "2026-12-19T07:29:27+00:00",
 "duree_s": 49.3,
 "mode": "mesure",
 "commande": "tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode mesure --json work/nuit-1218/n2-3mo/mesure-3mo.json",
 "reference_active": {
  "nom": "active",
  "pt": "work/n2-clean-nuit/142m_rope_8k.pt",
  "sha256": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f",
  "octets": 567785178,
  "parametres": 141935400,
  "window": 512,
  "positions": "rope",
  "corpus": "data/corpus_propre/train.txt",
  "val_1024": 2.6835,
  "test_1024": 2.7368,
  "tolerance": 0.01
 },
 "archive": {
  "nom": "archive",
  "pt": "work/n2ac/propre512-8k.pt",
  "sha256": "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc",
  "octets": 137248474,
  "parametres": 34301224,
  "window": 512,
  "positions": "rope",
  "corpus": "data/corpus_propre/train.txt",
  "val_1024": 2.7856,
  "test_1024": 2.8566
 },
 "checkpoint": {
  "chemin": "work/nuit-1218/n2-3mo/142m_3mo_8k.pt",
  "octets": 567785045,
  "sha256": "4ba56b56db79abad53ef768fed8d0ea2586eb9fa236ac2590ade238b73068134",
  "reference": false,
  "reference_nom": null,
  "sha256_attendu": "c1203b2a1
… [3013 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du log d'entraînement et du pré-enregistrement

- **read** `{"file_path": "work/nuit-1218/n2-3mo/142m_3mo.log", "limit": 80}`
- **read** `{"file_path": "work/nuit-1218/n2-3mo/142m_3mo.log", "offset": 81, "limit": 80}`
- **read** `{"file_path": "work/nuit-1218/n2-3mo/142m_3mo.log", "offset": 161, "limit": 40}`
- **read** `{"file_path": "work/n2-large-diagnostic/preregistrement.md", "limit": 80}`
- **read** `{"file_path": "work/n2-large-diagnostic/preregistrement.md", "offset": 81, "limit": 40}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/142m_3mo.log</path>
<type>file</type>
<content>
1: === N2 3mo 142m · 2026-12-19 01:12:59 ===
2:   init : work/nuit-26-11/q28.pt
3: /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py:89: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected behavior.
4: Consider using tensor.detach() first. (Triggered internally at /pytorch/torch/csrc/autograd/generated/python_variable_methods.cpp:836.)
5:   pertes.append(float(perte))
6: pas      1 · perte 7.1458 · PPL val 21.242 · 1 s
7: pas     50 · perte 2.3701 · PPL val 8.913 · 29 s
8: pas    100 · perte 2.1084 · PPL val 7.315 · 57 s
9: pas    150 · perte 2.0782 · PPL val 6.104 · 85 s
10: pas    200 · perte 1.8443 · PPL val 5.330 · 113 s
11: pas    250 · perte 1.8195 · PPL val 4.950 · 142 s
12: pas    300 · perte 1.7756 · PPL val 4.529 · 170 s
13: pas    350 · perte 1.7186 · PPL val 4.222 · 198 s
14: pas    400 · perte 1.7015 · PPL val 4.007 · 226 s
15: pas    450 · perte 1.6609 · PPL val 3.908 · 255 s
16: pas    500 · perte 1.6083 · PPL val 3.821 · 283 s
17: pas    550 · perte 1.5536 · PPL val 3.756 · 311 s
… [3509 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/142m_3mo.log</path>
<type>file</type>
<content>
81: pas   3750 · perte 1.2146 · PPL val 3.363 · 2122 s
82: pas   3800 · perte 1.2563 · PPL val 3.371 · 2150 s
83: pas   3850 · perte 1.2489 · PPL val 3.329 · 2179 s
84: pas   3900 · perte 1.2403 · PPL val 3.354 · 2207 s
85: pas   3950 · perte 1.2185 · PPL val 3.356 · 2235 s
86: pas   4000 · perte 1.2399 · PPL val 3.382 · 2264 s
87: pas   4050 · perte 1.3079 · PPL val 3.323 · 2292 s
88: pas   4100 · perte 1.2070 · PPL val 3.335 · 2320 s
89: pas   4150 · perte 1.2017 · PPL val 3.449 · 2349 s
90: pas   4200 · perte 1.1769 · PPL val 3.472 · 2377 s
91: pas   4250 · perte 1.1967 · PPL val 3.416 · 2405 s
92: pas   4300 · perte 1.2356 · PPL val 3.409 · 2433 s
93: pas   4350 · perte 1.2787 · PPL val 3.506 · 2462 s
94: pas   4400 · perte 1.2164 · PPL val 3.459 · 2490 s
95: pas   4450 · perte 1.2548 · PPL val 3.468 · 2518 s
96: pas   4500 · perte 1.1713 · PPL val 3.436 · 2547 s
97: pas   4550 · perte 1.2262 · PPL val 3.395 · 2575 s
98: pas   4600 · perte 1.2554 · PPL val 3.441 · 2603 s
99: pas   4650 · perte 1.2214 · PPL val 3.450 · 2632 s
100: pas   4700 · perte 1.1493 
… [3455 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-3mo/142m_3mo.log</path>
<type>file</type>
<content>
161: pas   7750 · perte 1.0582 · PPL val 4.136 · 4386 s
162: pas   7800 · perte 1.0960 · PPL val 4.103 · 4414 s
163: pas   7850 · perte 1.1279 · PPL val 3.995 · 4442 s
164: pas   7900 · perte 1.0544 · PPL val 4.119 · 4471 s
165: pas   7950 · perte 1.0681 · PPL val 4.032 · 4499 s
166: pas   8000 · perte 1.0166 · PPL val 4.210 · 4527 s
167: {
168:  "modele": "drave-n0-rope",
169:  "parametres": 141935400,
170:  "corpus": "data/corpus_propre_large_3mo/train.txt",
171:  "octets": 3244855,
172:  "pas": 8000,
173:  "seq": 512,
174:  "lot": 8,
175:  "lr": 0.0001,
176:  "graine": 1,
177:  "window": 512,
178:  "positions": "rope",
179:  "init": "work/nuit-26-11/q28.pt",
180:  "perte_finale": 1.016634464263916,
181:  "ppl_val": 3.922787794885866,
182:  "jetons_val": 32768,
183:  "tetes": true,
184:  "drvm": "work/nuit-1218/n2-3mo/142m_3mo_8k.drvm",
185:  "sha256_drvm": "5378c7d26de543c92c090eaddf3b365e1eb859f62c2f7b791cf899651833ba78",
186:  "duree_s": 4533.1213755607605
187: }
188: === entrainement 3mo fini code 0 2026-12-19 02:28:38 ===

(End of file - total 188 lines
… [12 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — diagnostic N2 large (audit split + sous-corpus apparié 3,24 Mo)
2: 
3: - **Horodatage** : 2026-12-19 (écrit avant toute génération de `data/corpus_propre_large_3mo/`).
4: - **Contexte** : `reports/rapport-n2-large.md` — 142 M q28, 8 000 pas sur
5:   `data/corpus_propre_large/train.txt` (29 057 860 o, 8,95×), val **3,0255**, test **3,0011**
6:   (référence 3,24 Mo, mêmes 8 000 pas : val **2,6835**, test 2,7368). Alerte test ≤ val.
7:   Le run large confond **volume/époques** (~1,13 vs ~10,1 époques) et **mélange de domaines**
8:   (11,2 % dépôt / 52,8 % littérature / 36,1 % wiki contre dépôt seul en référence).
9: 
10: ## A. Audit du split `data/corpus_propre/{train,val,test}` (descriptif, CPU, hors modèle)
11: 
12: 1. Tailles, sha256, lignes/passages, UTF-8 valide ou non, structure en chunks de 8 192 o
13:    (val = 22 chunks, test = 22 chunks, indices de split `test i≡18`, `val i≡19` mod 20 : chunks
14:    adjacents dans la source) ; statistiques octets/caractères (entropie d'ordre 1, ASCII, espaces,
15:    sauts de ligne, l
… [5203 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md</path>
<type>file</type>
<content>
81:   --sortie "$D/142m_3mo_8k.pt" --drvm "$D/142m_3mo_8k.drvm" > "$D/142m_3mo.log" 2>&1
82: bash tools/porte-n2.sh "$D/142m_3mo_8k.pt" --mode mesure --json "$D/mesure-3mo.json"
83: ~/gpu-env/bin/python work/n2ac/eval_longueurs.py "$D/142m_3mo_8k.pt" \
84:   --longueurs 128,256,512,1024 --rope --val data/corpus_propre --sortie "$D/courbe-3mo.json"
85: ```
86: 
87: - **Comparaison primaire** (val 1024, mètre `porte-n2.sh` en mode mesure, même déterminisme) :
88:   sous-corpus 3mo vs référence **2,6835 / test 2,7368** et vs large **3,0255 / test 3,0011**.
89:   Égalité des époques avec la référence (~10,1), égalité du mélange de domaines avec le large.
90: - **Règles de lecture pré-enregistrées** (descriptives, pas de seuil scientifique) :
91:   1. si val(3mo) est nettement **plus basse** que val(large) (écart ≤ −0,10) et proche de la
92:      référence (écart à 2,6835 ≤ 0,15 en valeur absolue) → l'écart large est compatible avec un
93:      **effet époques/volume à pas égal** (le sous-corpus répète 10× un mélange apparié) ;
94:   2. si val(3mo) reste p
… [817 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des époques, du calcul de PPL val et du manifeste du sous-corpus

- **bash** `{"command": "python3 - <<'PY'\nimport os, glob, json\nfor p in ['data/corpus_propre_large_3mo/train.txt','data/corpus_propre_large_3mo/train.canal','data/corpus_propre/train.txt','data/corpus_propre/val.txt','data/corpus_propre/test.txt']:\n    print(p, os.path.getsize(p) if os.path.exists(p) else ' … [475 caractères tronqués]`

  ```
data/corpus_propre_large_3mo/train.txt 3244855
data/corpus_propre_large_3mo/train.canal 3244855
data/corpus_propre/train.txt 3244858
data/corpus_propre/val.txt 180224
data/corpus_propre/test.txt 180224
reports/n2-large-diagnostic.json True
work/n2-clean-nuit/142m_rope_8k.pt.json True
work/n2-clean-nuit/142m_rope_8k.log False
work/nuit-1218/n2-large/142m_large_8k.pt.json True
work/nuit-1218/n2-large/142m_large_8k.log False
--- grep ppl_val ---
60:    n_val = max(10_000, len(data) // 20)
61:    train, val = data[:-n_val], data[-n_val:]
62:    canal_train = canal_data[:-n_val] if canal_data is not None else None
63:    canal_val = canal_data[-n_val:] if canal_data is not None else None
91:            p, n = ppl(modele, val, a.seq, a.lot, a.device, n_lots=2, canal=canal_val)
92:            print(f"pas {pas:6d} · perte {float(perte):.4f} · PPL val {p:.3f} · "
94:    p_val, n_tok = ppl(modele, val, a.seq, a.lot, a.device, n_lots=8, canal=canal_val)
95:    modele.eval()
102:           "perte_finale": pertes[-1], "ppl_val": p_val, "jetons_val": n_tok,
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os\np='reports/n2-large-diagnostic.json'\nif os.path.exists(p):\n    d=json.load(open(p))\n    print(json.dumps(d, ensure_ascii=False, indent=1)[:7000])\nelse:\n    print('MISSING')\nPY", "description": "Inspect subcorpus manifest JSON"}`

  ```
{
 "schema": "n2-large-diagnostic/v1",
 "preregistrement": {
  "chemin": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md",
  "sha256": "22df0f8ccf0f1d2c053047d095f89d6a38c59fb9cffdc3ff16da1902eda1e58a",
  "ecrit_avant_generation": true
 },
 "audit_split": {
  "stats_fichiers": {
   "train": {
    "octets": 3244858,
    "sha256": "8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71",
    "lignes": 36292,
    "passages_non_vides": 35753,
    "utf8_valide": false,
    "caracteres_remplacement_utf8": 5,
    "premiere_position_invalide": 1179648,
    "entropie_octets_ordre1": 4.944788,
    "octets_distincts": 163,
    "ascii_pct": 92.597,
    "espaces_pct": 16.07,
    "sauts_ligne_pct": 1.118,
    "longueur_ligne_moyenne": 88.41,
    "longueur_ligne_mediane": 80.0,
    "longueur_ligne_p95": 173,
    "top_octets": [
     {
      "octet": 32,
      "count": 521449
     },
     {
      "octet": 101,
      "count": 327291
     },
     {
      "octet": 116,
      "count": 174539
     },
     {
      "octet": 115,
      "count": 161785
     },
     {
      "octet": 97,
      "count": 152419
     },
     {
      "octet": 114,
      "cou
… [5795 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"0,10\\|époques\\|epoch\\|branche\\|négatif\\|test ≤ val\\|test <= val\\|3,24\" reports/rapport-n2-large-diagnostic.md reports/rapport-n2-large.md reports/rapport-n2-seeds-n5.md | head -60", "description": "Locate key sections in referenced reports"}`

  ```
reports/rapport-n2-large-diagnostic.md:1:# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo
reports/rapport-n2-large-diagnostic.md:3:> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zéro » pour les fragments < 96 o (172 shingles de 64 o val↔test, 13/1 617 + 6/1 641 lignes ≥ 64 o partagées avec train) ; alertes test ≤ val non expliquée par une facilité intrinsèque robuste (métriques hors modèle mixtes, écart neural −0,8 %).
reports/rapport-n2-large-diagnostic.md:7:> **Contrôle négatif** : permutation des octets de val (graine 0) → CE **15,1339** vs **2,2843** bits/octet (+12,8496, sensible) ; injection d'une fenêtre exacte de 128 o dans un train synthétique → **1/9** fenêtre trouvée avant retrait, **0/9** après (`passe: true`) ; seconde génération du sous-corpus → sha256 identique ; sha256 des sources val/test/train/large inchangés.
reports/rapport-n2-large-diagnostic.md:8:> **Ce qui pourrait le rendre faux** : le n-gramme d'octets n'est pas le modèle neural (contexte court, pas de sémantique) et ses écarts val/test sont minuscules et de signes opposés (fichier −0,0042 bit, fenêtres éval +0,0491 bit moyen,
… [6955 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du protocole PPL interne, du manifeste et des fiches comparables

- **read** `{"file_path": "work/n2ac/entrainer_rope.py", "offset": 40, "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py</path>
<type>file</type>
<content>
40:     ap.add_argument("--pas", type=int, default=20000)
41:     ap.add_argument("--seq", type=int, default=128)
42:     ap.add_argument("--lot", type=int, default=8)
43:     ap.add_argument("--lr", type=float, default=3e-4)
44:     ap.add_argument("--device", default="cuda")
45:     ap.add_argument("--sortie", default="work/n2ac/rope.pt")
46:     ap.add_argument("--drvm", default="work/n2ac/rope.drvm")
47:     ap.add_argument("--graine", type=int, default=1)
48:     ap.add_argument("--dim", type=int, default=384)
49:     ap.add_argument("--expert-hidden", type=int, default=512)
50:     ap.add_argument("--window", type=int, default=256)
51:     ap.add_argument("--positions-aleatoires", type=int, default=0,
52:                     help="neutre avec RoPE (gardé pour la parité de l'interface)")
53:     ap.add_argument("--init", default=None)
54:     ap.add_argument("--tetes", action=argparse.BooleanOptionalAction, default=True)
55:     a = ap.parse_args()
56: 
57:     torch.manual_seed(a.graine)
58:     data = charger(a.corpus)
59:     canal_data = charger_canal(a.cana
… [2977 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n2-large-diagnostic.json'))\nprint('TOP KEYS:', list(d.keys()))\nfor k in ['sous_corpus_3mo','sous_corpus','corpus_3mo','generation_3mo']:\n    if k in d:\n        print(k, json.dumps(d[k], ensure_ascii=False, indent=1)[:4000])\nP … [128 caractères tronqués]`

  ```
TOP KEYS: ['schema', 'preregistrement', 'audit_split', 'sous_corpus_3mo', 'comparaison', 'fichiers_produits']
sous_corpus_3mo {
 "schema": "n2-large-diagnostic-sous-corpus/v1",
 "source": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large/train.txt",
 "source_sha256": "45385a22f6da2000bb85b8233fc5af577594ceaba9c1c4abd348d75178121d51",
 "source_octets": 29057860,
 "segments": [
  {
   "nom": "depot",
   "chemin_source": "data/corpus_propre/train.txt",
   "debut": 0,
   "fin": 3243167,
   "octets": 3243167,
   "sha256_attendu": "618708de74f6474a1ae15af77ea3eb6977e723a72877f2099c21c49d467caa11",
   "sha256_verifie": "618708de74f6474a1ae15af77ea3eb6977e723a72877f2099c21c49d467caa11",
   "sha_ok": true
  },
  {
   "nom": "litterature",
   "chemin_source": "data/corpus_litt_propre/train.txt",
   "debut": 3243167,
   "fin": 18576094,
   "octets": 15332927,
   "sha256_attendu": "303e5f1a91d9c046f84a2a227fbd465e07858b2ad51ec27ea00988c02d76d42a",
   "sha256_verifie": "303e5f1a91d9c046f84a2a227fbd465e07858b2ad51ec27ea00988c02d76d42a",
   "sha_ok": true
  },
  {
   "nom": "wiki",
   "chemin_source": "data/wiki_fr/propre/train.txt",
   "debut": 18576094,
   "fin": 2905786
… [3300 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, os\nfor p in ['work/n2-clean-nuit/142m_rope_8k.pt.json','work/nuit-1218/n2-large/142m_large_8k.pt.json','work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json']:\n    if os.path.exists(p):\n        d=json.load(open(p))\n        print(p)\n        for k in ['octets','pa … [390 caractères tronqués]`

  ```
work/n2-clean-nuit/142m_rope_8k.pt.json
  octets 3244858
  pas 8000
  seq 512
  lot 8
  lr 0.0001
  graine 1
  init work/nuit-26-11/q28.pt
  perte_finale 0.9032784104347229
  ppl_val 3.1779070517474564
  jetons_val 32768
  corpus data/corpus_propre/train.txt
  duree_s 5476.477614879608
work/nuit-1218/n2-large/142m_large_8k.pt.json
  octets 29057860
  pas 8000
  seq 512
  lot 8
  lr 0.0001
  graine 1
  init work/nuit-26-11/q28.pt
  perte_finale 1.1247968673706055
  ppl_val 2.820850171621987
  jetons_val 32768
  corpus data/corpus_propre_large/train.txt
  duree_s 5469.303415775299
work/nuit-1218/n2-3mo/142m_3mo_8k.pt.json
  octets 3244855
  pas 8000
  seq 512
  lot 8
  lr 0.0001
  graine 1
  init work/nuit-26-11/q28.pt
  perte_finale 1.016634464263916
  ppl_val 3.922787794885866
  jetons_val 32768
  corpus data/corpus_propre_large_3mo/train.txt
  duree_s 4533.1213755607605
--- large log candidates ---
work/nuit-1218/**/*large*.log ['work/nuit-1218/n2-large/142m_large.log', 'work/nuit-1218/n2-large/mesure-large.log', 'work/nuit-1218/n2-large/courbe-large.log']
work/nuit-1218/**/*large*.json ['work/nuit-1218/n2-large/142m_large_8k.pt.json', 'work/nuit-1218/n2-large/mesure-large.json', 
… [44 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de la contamination et du format des fiches/JSON existants

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/n2-large-diagnostic.json'))\nc=d['sous_corpus_3mo']['contamination']\nprint(json.dumps(c, ensure_ascii=False, indent=1)[:3500])\nprint('COMPARAISON:', json.dumps(d.get('comparaison'), ensure_ascii=False, indent=1)[:1500])\nPY", "d … [56 caractères tronqués]`

  ```
{
 "outil": {
  "commande": "/usr/bin/python3 /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/verifie_contamination.py --train /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt --fenetre 128 --pas 64 --echantillon 0 --val /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --test /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt",
  "resultat": {
   "train": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt",
   "doublons_entre_splits": {
    "train_troncons": 22815,
    "par_split": {
     "val.txt": {
      "troncons": 1617,
      "doublons": 0,
      "taux": 0.0
     },
     "test.txt": {
      "troncons": 1641,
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
    },
    {
     "fichier": "test.txt",
     "fenetre": 128,
     "fenetres": 2814,
… [1732 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor p in ['reports/n2-large.json','reports/n2-seeds-n5.json']:\n    d=json.load(open(p))\n    print('===',p, list(d.keys()))\n    def shape(x, depth=0):\n        if depth>2: return type(x).__name__\n        if isinstance(x, dict):\n            return {k: s … [300 caractères tronqués]`

  ```
=== reports/n2-large.json ['schema', 'ligne_roadmap', 'date_utc', 'verdict', 'question', 'reponse', 'prereg', 'corpus_report', 'dispositif', 'checkpoint', 'reference_active', 'mesures', 'ecarts_vs_reference', 'controles', 'ce_qui_pourrait_le_rendre_faux', 'limites', 'prochaine_action', 'sources', 'fichiers']
{"schema": "str", "ligne_roadmap": "str", "date_utc": "str", "verdict": "str", "question": "str", "reponse": "str", "prereg": "str", "corpus_report": "str", "dispositif": {"modele": "str", "parametres": "int", "dim": "int", "expert_hidden": "int", "positions": "str", "window": "int", "seq": "int", "lot": "int", "pas": "int", "lr": "float", "graine": "int", "init": "str"}, "checkpoint": {"chemin": "str", "octets": "int", "sha256": "str", "reference": "bool", "sha256_attendu_reference": "str"}, "reference_active": {"nom": "str", "pt": "str", "corpus": "str", "corpus_octets": "int", "pas": "int", "epoques_vues_estimees": "float", "val_1024": "float", "test_1024": "float", "seuil_chantier": "float"}, "mesures": {"val_1024": "float", "val_1024_bis": "float", "test_1024": "float", "permutation_1024": "float", "permutation_seuil": "float", "courbe": {"L128": "float", "L256": "float", 
… [2323 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,14p' reports/rapport-n2-large.md; echo '---'; sed -n '1,12p' reports/rapport-n2-seeds-n5.md", "description": "Preview headers of related result sheets"}`

  ```
# N2 142 M sur corpus propre élargi — verdict négatif nommé

> **Chiffre** : val 1 024 **3,0255**, test **3,0011** — aucun gain vs la référence 2,6835 / 2,7368 (**+0,3420** en val, +0,2643 en test).
> **Mesure** : `tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json` (déterminisme identique, permutation 257,6271) ; courbe `eval_longueurs.py --rope` : L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255.
> **Dispositif** : 142 M q28, RoPE 512, 8 000 pas, lr 1e-4, graine 1, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, canal, contamination 0 val/test) ; évaluation sur `data/corpus_propre/{val,test}.txt` inchangés.
> **Contrôle négatif** : permutation 257,6271 (> 100) sensible, déterminisme identique (3,0255 = 3,0255), contamination 0 ; **alerte : test ≤ val** (split à vérifier).
> **Ce qui pourrait le rendre faux** : le split (test < val) ; l'étude change le volume ET les époques (~1,1 vs ~10) ET le mélange de domaines ; un seul seed ; contrôle de contamination exact seulement.
> **Limites** : corpus_litt_propre non revérifié, un seed, un lr, PPL ≠ lecture, mètre CUDA-only, pas de p
… [3004 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calculs de contrôle (époques, parts, écarts) avant rédaction

- **bash** `{"command": "python3 - <<'PY'\nimport math, os\nseen=8000*8*512\nfor name,b in [('ref',3244858),('3mo',3244855),('large',29057860)]:\n    print(name,'vus',seen,'epochs',round(seen/b,4))\nfor name,b in [('depot',362160),('litt',1712209),('wiki',1170486)]:\n    print(name, round(100*b/3244855,4))\npri … [678 caractères tronqués]`

  ```
ref vus 32768000 epochs 10.0984
3mo vus 32768000 epochs 10.0984
large vus 32768000 epochs 1.1277
depot 11.1611
litt 52.7669
wiki 36.0721
val-ref 0.8948 test-ref 0.8348
val-large 0.5528 test-large 0.5705
test-val -0.0067
train_ppl 2.764
manque_2.5 val 1.0783 test 1.0716
passages sum 32461
n_val interne 162242 debut 3082613 wiki start 2074369
exists md/json? False False
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `reports/rapport-n2-3mo.md`

- **write** `{"file_path": "reports/rapport-n2-3mo.md", "content": "# N2 142 M sur sous-corpus apparié 3,24 Mo — négatif nommé, encore plus mauvais\n> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : négatif nommé — val 3,5783 / test 3,5716, plus mauvais que la référence (2,6835 / 2,7368) et que … [8265 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-3mo.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Création du JSON strict `reports/n2-3mo.json` et validation

- **bash** `{"command": "python3 - <<'PY'\nimport json, math, pathlib\n\nobj = {\n \"schema\": \"n2-3mo/v1\",\n \"ligne_roadmap\": \"N2\",\n \"date_utc\": \"2026-12-19\",\n \"verdict\": \"negatif nomme — encore plus mauvais que la reference et le large ; regle pre-enregistree 3 (mixte/indetermine), anomalie a i … [11907 caractères tronqués]`

  ```
ecrit reports/n2-3mo.json 11416 octets
  ```

### 🤖 Assistant

⏵ Correction d'une coquille et validation stricte des livrables

- **edit** `{"file_path": "reports/n2-3mo.json", "old_string": "metrre CUDA-only", "new_string": "mètre CUDA-only"}`

  ```
Error: cannot modify "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-3mo.json": file has not been read — read the file, then retry
  ```

### 🤖 Assistant

⏵ Localisation de la coquille dans le JSON

- **grep** `{"pattern": "metrre", "path": "reports/n2-3mo.json"}`

  ```
Found 1 match

reports/n2-3mo.json
Line 283:   "Configuration lue dans le sidecar non epinglee par le sha256 des poids ; metrre CUDA-only."
  ```

### 🤖 Assistant

⏵ Lecture du bloc concerné puis correction

- **read** `{"file_path": "reports/n2-3mo.json", "offset": 275, "limit": 20}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-3mo.json</path>
<type>file</type>
<content>
275:   "anomalie": "La regle pre-enregistree attendait un point intermediaire entre 2,6835 et 3,0255 ; le point 3mo est plus mauvais que les deux (+0,5528 vs large, +0,8948 vs reference) : anomalie a investiguer (qualite/melange du sous-corpus, canal, fenetres)."
276:  },
277:  "ce_qui_pourrait_le_rendre_faux": [
278:   "Un seul seed et un seul lr : pas de barre d'erreur ni de replication.",
279:   "La val/test est du depot alors que le sous-corpus n'a que 11,16 % de depot (3 912 passages) repete 10,1x : l'ecart peut refleter le decalage de domaine et le sur-apprentissage, pas un effet propre du melange.",
280:   "Qualite/melange du sous-corpus, canal (meme recette sans frontieres mais non compare classe a classe) et fenetres d'evaluation non ecartes.",
281:   "Le split : test <= val (3,5716 <= 3,5783, -0,0067), alerte split non resolue.",
282:   "Le log de PPL val (4,210 au pas 8 000) et le sidecar (3,9228, 8 lots) different ; la tranche val interne est la queue wiki, non representative du depot evalue.",
283:   "Configuration lue dans le sidecar non epinglee par le sha256 
… [919 caractères tronqués]
  ```

- **edit** `{"file_path": "reports/n2-3mo.json", "old_string": "metrre CUDA-only", "new_string": "mètre CUDA-only"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/n2-3mo.json has been updated successfully.
  ```

### 🤖 Assistant

⏵ Validation JSON stricte et contrôle des 10 premières lignes

- **bash** `{"command": "python3 - <<'PY'\nimport json, math, pathlib\n\ndef reject(x):\n    raise ValueError('constante non finie: '+x)\nd = json.loads(pathlib.Path('reports/n2-3mo.json').read_text(encoding='utf-8'), parse_constant=reject)\ndef walk(x, path=''):\n    if isinstance(x, float):\n        assert ma … [1613 caractères tronqués]`

  ```
JSON strict OK; clés: 20 ; NaN/Inf: 0
Recoupement sources OK
lignes MD: 92 ; 10 premières lignes = 10 ; ligne 11 vide: True
1: # N2 142 M sur sous-corpus apparié 3,24 Mo — négatif nommé, encore plus mauvais
2: > **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : négatif nommé — v
3: > **Chiffre** : val 1 024 **3,5783**, test **3,5716** ; écart **+0,8948** en val vs r
4: > **Mesure** : `bash tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode me
5: > **Dispositif** : 142 M q28 (141 935 400 paramètres), RoPE, seq/window 512, lot 8, l
6: > **Contrôle négatif** : les deux branches pré-enregistrées échouent — val 3,5783 n'e
7: > **Ce qui pourrait le rendre faux** : l'écart est réel dans le mètre (déterminisme e
8: > **Limites** : 3mo ne teste pas « 29 Mo × 10 époques » ; un seul seed/lr ; pas de va
9: > **Prochaine action** : investiguer l'anomalie 3mo (évaluer le même point sur une va
10: > **Fichiers** : [`rapport-n2-3mo.md`](rapport-n2-3mo.md) · [`n2-3mo.json`](n2-3mo.js
--- statut fichiers ---
?? reports/n2-3mo.json
?? reports/rapport-n2-3mo.md
  ```

### 🤖 Assistant

⏵ Envoi du résultat à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche N2 142 M sur sous-corpus apparié 3,24 Mo terminée. Créés uniquement : reports/rapport-n2-3mo.md (92 lignes, 10 premières = synthèse) et reports/n2-3mo.json (strict, allow_nan=False, 20 clés, 0 NaN/Inf, recoupement sources OK). Au … [1986 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche et JSON N2 3mo écrits et validés

1. fait — val 1 024 = 3,5783, test = 3,5716, permutation = 1 353,4991, 10,0984 époques ; +0,8948 en val vs référence 2,6835, +0,5528 vs large 3,0255 : négatif nommé, anomalie à investiguer (sur-apprentissage visible : PPL val interne ~3,251→4,210 ; 11,16 % dépôt répété 10,1×).
2. fichiers — `reports/rapport-n2-3mo.md` (92 lignes, 10 premières = synthèse) et `reports/n2-3mo.json` (strict, `allow_nan=False`, 20 clés) ; aucun fichier existant modifié.
3. mesure — `bash tools/porte-n2.sh work/nuit-1218/n2-3mo/142m_3mo_8k.pt --mode mesure --json work/nuit-1218/n2-3mo/mesure-3mo.json` → val 3,5783 = val bis, test 3,5716, perm 1 353,4991 ; validation `json.loads(..., parse_constant=reject)` OK, 0 NaN/Inf, recoupement sources OK.
4. contrôle négatif — les deux branches pré-enregistrées échouent (ni ≤ large−0,10 ni ±0,05 du large ; écarts +0,5528/+0,8948) et le garde-fou test > val échoue (3,5716 ≤ 3,5783) ; seuil < 2,5 non atteint (manque 1,0783).
5. ce qui pourrait le rendre faux — un seul seed/lr ; val/test = dépôt alors que le sous-corpus n'a que 11,16 % dépôt (3 912 passages) répété 10,1× ; qualité/mélange, canal et fenêtres non écartés ; alerte split non résolue ; config sidecar non épinglée par sha256.
6. limites — non testé : 29 Mo × 10 époques, val appariée littérature/wiki, autre seed, contamination non exacte (< 96 o/paraphrases), rejeu bit-à-bit ; PPL ≠ lecture.
7. prochaine action — évaluer le checkpoint 3mo sur une val appariée littérature/wiki (ou les fenêtres du sous-corpus), vérifier canal/fenêtres, répliquer avec un autre seed.
8. diff d'état — N2 3mo (142 M, 8 000 pas, 10,1 époques, mélange 11,16/52,77/36,07) : val 3,5783 / test 3,5716, négatif nommé plus mauvais que référence 2,6835 et large 3,0255 ; anomalie à investiguer (sur-apprentissage, dépôt 11,16 %) ; fiche reports/rapport-n2-3mo.md + n2-3mo.json ; prochaine : val appariée litt/wiki et autre seed.
9. commit — aucun (pas de git add/commit ; seuls les 2 fichiers créés, untracked).
10. blocage — aucun ; anomalie nommée à investiguer.

