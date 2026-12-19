# Session DSH — relecture

- identifiant : `c7f37175-3875-4864-9682-996603ae8985`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 23:34:20
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup ; lis les JSON par script python ciblé. CPU uniquement.

OBJECTIF : écrire la fiche de résultat du run **N2 142 M sur corpus propre élargi** à partir de `work/nuit-1218/n2-large/{mesure-large.json,courbe-large.json,142m_large.log,mesure-large.log,courbe-large.log}`, du pré-enregistrement `work/nuit-1218/prereg-n2-large.md` et du rapport `reports/rapport-corpus-propre-large.md` (à référencer sans réécrire). Faits mesurés : entraînement 142 M q28 RoPE 512, 8 000 pas, lr 1e-4, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, contamination 0 val/test, canal) ; mesure val 1 024 = **3,0255**, test = **3,0011** (test ≤ val : alerte split à nommer), permutation 257,6271, déterminisme identique, vs référence seed 1 sur `data/corpus_propre` (3,24 Mo, 8 000 pas) : val **2,6835**, test 2,7368 ; courbe L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255. Verdict : **négatif nommé** (pas de baisse ; +0,3420 val vs 2,6835 ; l'étude change volume ET époques ~1,1 vs 10 et mélange de domaines). Construis `reports/rapport-n2-large.md` + `reports/n2-large.json` (strict, `allow_nan=False`) : fiche 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux, tableau comparatif référence/large, contrôles (permutation, déterminisme, test≤val, contamination 0), limites (nombre d'époques, mélange domaines, un seed, pas de preuve volume vs pas, corpus_litt_propre non revérifié), prochaine action. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-n2-large.md` et `reports/n2-large.json`.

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

⏵ Lecture ciblée des sources du run N2 142 M

- **bash** `{"command": "ls -la work/nuit-1218/n2-large/ reports/rapport-corpus-propre-large.md work/nuit-1218/prereg-n2-large.md 2>&1; wc -l work/nuit-1218/n2-large/*.log work/nuit-1218/prereg-n2-large.md reports/rapport-corpus-propre-large.md 2>&1", "description": "List source files and line counts"}`

  ```
-rw-------. 1 stephane stephane 8204 18 déc 19:37 reports/rapport-corpus-propre-large.md
-rw-------. 1 stephane stephane 1538 18 déc 19:56 work/nuit-1218/prereg-n2-large.md

work/nuit-1218/n2-large/:
total 1108972
drwxr-xr-x. 1 stephane stephane       280 18 déc 23:31 .
drwxr-xr-x. 1 stephane stephane      1352 18 déc 22:47 ..
-rw-r--r--. 1 stephane stephane 567761628 18 déc 23:30 142m_large_8k.drvm
-rw-r--r--. 1 stephane stephane 567785311 18 déc 23:30 142m_large_8k.pt
-rw-r--r--. 1 stephane stephane       543 18 déc 23:30 142m_large_8k.pt.json
-rw-r--r--. 1 stephane stephane      9688 18 déc 23:30 142m_large.log
-rw-r--r--. 1 stephane stephane       156 18 déc 23:31 courbe-large.json
-rw-r--r--. 1 stephane stephane       266 18 déc 23:31 courbe-large.log
-rw-r--r--. 1 stephane stephane         0 18 déc 23:31 .done
-rw-r--r--. 1 stephane stephane      4238 18 déc 23:31 mesure-large.json
-rw-r--r--. 1 stephane stephane      1096 18 déc 23:31 mesure-large.log
  188 work/nuit-1218/n2-large/142m_large.log
    6 work/nuit-1218/n2-large/courbe-large.log
   16 work/nuit-1218/n2-large/mesure-large.log
   19 work/nuit-1218/prereg-n2-large.md
   96 reports/rapport-corpus-propre-large.md
  3
… [8 caractères tronqués]
  ```

- **read** `{"file_path": "work/nuit-1218/prereg-n2-large.md"}`
- **read** `{"file_path": "work/nuit-1218/n2-large/mesure-large.log"}`
- **read** `{"file_path": "work/nuit-1218/n2-large/courbe-large.log"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-n2-large.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — N2 142 M sur le corpus propre élargi (29,06 Mo)
2: 
3: - **Horodatage** : 2026-12-18 19:55 EST (écrit avant lancement).
4: - **Question** : le levier nommé « corpus propre plus large » améliore-t-il la porte propre N2 ?
5:   Référence : 142 M q28, 8 000 pas sur `data/corpus_propre` 3,24 Mo (10 époques ≈ 33 Mo vus) :
6:   val 1 024 **2,6835**, test 2,7368 ; seuil scientifique < 2,5.
7: - **Dispositif** : même architecture/recette que `work/n2-clean-nuit/142m` (dim 896, expert-hidden
8:   896, RoPE seq/window 512, lot 8, lr 1e-4, graine 1, init `work/nuit-26-11/q28.pt`, 8 000 pas)
9:   mais sur `data/corpus_propre_large/train.txt` + `train.canal` (29 057 860 o, 297 715 passages,
10:   contamination 0/2 814 val et 0/2 814 test, canal reproduit le format de référence). Évaluation
11:   sur `data/corpus_propre/val.txt`/`test.txt` inchangés par `tools/porte-n2.sh --mode mesure` et
12:   `work/n2ac/eval_longueurs.py --rope --longueurs 128,256,512,1024` ; JSON sous
13:   `work/nuit-1218/n2-large/`.
14: - **Critère** : descriptif — comparer val
… [527 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-large/mesure-large.log</path>
<type>file</type>
<content>
1: === PORTE N2 — perplexité RoPE à 1 024 octets sur le corpus propre ===
2:   point        : work/nuit-1218/n2-large/142m_large_8k.pt (567 785 311 o)
3:   sha256       : 8267523073212f98…937a  (HORS RÉFÉRENCE)
4:   sidecar      : drave-n0-rope · 141 935 400 paramètres · window 512 · positions rope · corpus data/corpus_propre_large/train.txt
5:   corpus       : data/corpus_propre/val.txt (180 224 o, sha256 d9ffb0bb…)
6:   mètre        : work/n2ac/eval_longueurs.py --rope (8 lots × 16 fenêtres, canal fourni)
7:   val   1 024 : 3,0255   (14.9 s)
8:   val   1 024 : 3,0255   (14.2 s, exécution 2)
9:   test  1 024 : 3,0011   (14.2 s)
10:   perm. 1 024 : 257,6271   (13.9 s, graine 0, même canal)
11:   contrôles    : déterminisme identique · permutation sensible · test SOUS le val
12:   seuils         : non appliqués (--mode mesure) — aucun verdict de seuil
13:   ⚠️  test (3,0011) ≤ val (3,0255) : vérifier le split
14:   ✅ porte-n2 : mesure établie : PPL 3,0255 ; aucun seuil appliqué
15:   json         : work/nuit-1218/n2-large/mesure-large.json
16: === mesure 
… [85 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/n2-large/courbe-large.log</path>
<type>file</type>
<content>
1:   L128 : 3.3908
2:   L256 : 3.1792
3:   L512 : 3.0976
4:   L1024 : 3.0255
5: {"fichier": "142m_large_8k.pt", "val": "data/corpus_propre", "positions": "rope", "L128": 3.3908, "L256": 3.1792, "L512": 3.0976, "L1024": 3.0255}
6: === courbe large finie code 0 2026-12-18 23:31:29 ===

(End of file - total 6 lines)
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nfor p in ['work/nuit-1218/n2-large/mesure-large.json','work/nuit-1218/n2-large/courbe-large.json','work/nuit-1218/n2-large/142m_large_8k.pt.json']:\n    print('===',p)\n    try:\n        d=json.load(open(p))\n        print(json.dumps(d,ensure_ascii=False,i … [130 caractères tronqués]`

  ```
=== work/nuit-1218/n2-large/mesure-large.json
{
 "porte": "porte-n2",
 "version": 2,
 "date_utc": "2026-12-19T04:31:08+00:00",
 "duree_s": 58.8,
 "mode": "mesure",
 "commande": "tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json",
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
  "chemin": "work/nuit-1218/n2-large/142m_large_8k.pt",
  "octets": 567785311,
  "sha256": "8267523073212f98af056e85b82e14b5f43cea70f7ec6c6e71333df44df9937a",
  "reference": fals
… [3141 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('work/nuit-1218/n2-large/mesure-large.json'))\nprint('limites:', json.dumps(d.get('limites'),ensure_ascii=False,indent=1))\nprint('top keys:', list(d.keys()))\nPY\nhead -n 30 work/nuit-1218/n2-large/142m_large.log; echo ...; tail -n 25 wor … [98 caractères tronqués]`

  ```
limites: [
 "PPL n'est pas lecture : un chiffre sous 2,5 ne prouverait pas la restitution (règle du miroir).",
 "2,6835 est le meilleur point validé (142 M q28, 8 000 pas) ; le test (2,7368) est la mesure honnête, il manque 0,2368 (0,1835 en validation).",
 "Une seule graine, un seul run : la porte n'a pas de barre d'erreur.",
 "La porte dépend de work/ et data/ non suivis : elle est locale à Hauru et ne se rejoue pas sur un clone neuf.",
 "Le mètre est CUDA-only (evalue_canal.fenetres fait .cuda()) : sans GPU, la porte sort 2.",
 "L'architecture est lue dans le sidecar .pt.json (le sha256 épingle les poids, pas la config).",
 "L'archive 2,7856 (34 M, lr 3e-4) reste rejouable via --archive ; elle ne définit plus la référence active."
]
top keys: ['porte', 'version', 'date_utc', 'duree_s', 'mode', 'commande', 'reference_active', 'archive', 'checkpoint', 'corpus', 'metre', 'mesures', 'durees_s', 'controles', 'seuils', 'verdict', 'limites']
=== N2 large 142m · 2026-12-18 21:58:51 ===
  init : work/nuit-26-11/q28.pt
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2ac/entrainer_rope.py:89: UserWarning: Converting a tensor with requires_grad=True to a scalar may lead to unexpected 
… [2181 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-corpus-propre-large.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md</path>
<type>file</type>
<content>
1: # N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test
2: 
3: > **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes non vides), soit **8,95×** les 3,24 Mo de `data/corpus_propre/train.txt`.
4: > **Chiffre** : 29 057 860 o · 297 715 passages · 375 275 lignes · canal 29 057 860 o · 21 lignes exclues (1 692 o) · **0** contamination.
5: > **Mesure** : `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0` → val **0/2 814**, test **0/2 814**, doublons de lignes **0/1 617** et **0/1 641**.
6: > **Dispositif** : `tools/corpus_propre_large.py` assemble 3 sources en flux (11,2 % dépôt, 52,8 % littérature propre, 36,1 % wiki FR échantillonné 10 Mio en 5 blocs) et retire toute ligne touchée par une
… [5030 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-corpus-propre-large.md", "offset": 61, "limit": 36}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md</path>
<type>file</type>
<content>
61:   après `filtre_contamination`, il en trouve **0**.
62: - **Non-régression des sources** : sha256 des sources et des références recalculés et vérifiés dans le
63:   JSON ; `data/corpus_propre/{train,val,test}.{txt,canal}` n'ont pas été écrits.
64: 
65: ## Ce qui pourrait rendre le résultat faux, et limites
66: 
67: 1. **Contrôle exact seulement** : une paraphrase, ou un fragment de moins de 128 o qui ne constitue pas
68:    une ligne entière ≥ 64 o, passe ; la fenêtre 128 o est vérifiée à toutes les positions par le filtre
69:    mais le vérificateur CLI échantillonne aux pas 64 (2 814 fenêtres par split).
70: 2. **Échantillon wiki borné** : 10 Mio sur 186 Mo (5,6 %), en 5 blocs contigus répartis ; ces blocs
71:    peuvent être localement corrélés (ordre alphabétique des titres) et ne représentent pas tout le wiki.
72: 3. **Mélange de domaines** : 52,8 % littérature, 36,1 % wiki, 11,2 % dépôt. Un gain de PPL sur
73:    `data/corpus_propre/{val,test}` confondrait donc volume, propreté et déplacement de domaine ; le probe
74:    brut `data/corpus_fr_litt
… [1316 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/rapport-n2-large.md reports/n2-large.json 2>&1; true", "description": "Check target files do not already exist"}`

  ```
ls: cannot access 'reports/rapport-n2-large.md': No such file or directory
ls: cannot access 'reports/n2-large.json': No such file or directory
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche et du JSON N2 large

- **write** `{"file_path": "reports/rapport-n2-large.md", "content": "# N2 142 M sur corpus propre élargi — verdict négatif nommé\n\n> **Chiffre** : val 1 024 **3,0255**, test **3,0011** — aucun gain vs la référence 2,6835 / 2,7368 (**+0,3420** en val, +0,2643 en test).\n> **Mesure** : `tools/porte-n2.sh work/nu … [7383 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, math\n\ndata = {\n  \"schema\": \"n2-large/v1\",\n  \"ligne_roadmap\": \"N2\",\n  \"date_utc\": \"2026-12-19T04:31:08+00:00\",\n  \"verdict\": \"negatif_nomme\",\n  \"question\": \"Le levier nomme \\\"corpus propre plus large\\\" (29,06 Mo, 8,95x) abaisse- … [7055 caractères tronqués]`

  ```
JSON strict OK, cles: 19 octets: 5200
faits conformes aux sources OK
?? reports/n2-large.json
?? reports/rapport-n2-large.md
  103 reports/rapport-n2-large.md
  135 reports/n2-large.json
  238 total
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Fiche N2 142 M sur corpus propre élargi terminée (périmètre respecté : seuls reports/rapport-n2-large.md et reports/n2-large.json créés, aucun fichier existant modifié, pas de git add/commit, en-cours/roadmap/AGENTS/journal intacts).\n … [983 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final N2 large

1. fait — val 1 024 **3,0255**, test **3,0011** ; vs référence 2,6835 / 2,7368 : **+0,3420** / +0,2643 ; verdict **négatif nommé** (seuils non appliqués, mode mesure).
2. fichiers — créés : `reports/rapport-n2-large.md`, `reports/n2-large.json` (JSON strict, 5 200 o, schéma `n2-large/v1`).
3. mesure — `tools/porte-n2.sh work/nuit-1218/n2-large/142m_large_8k.pt --mode mesure --json work/nuit-1218/n2-large/mesure-large.json` ; courbe `eval_longueurs.py --rope` → L128 3,3908, L256 3,1792, L512 3,0976, L1024 3,0255.
4. contrôle négatif — permutation 257,6271 (> 100) sensible, déterminisme identique (3,0255 = 3,0255), contamination 0/2 814 val/test ; échoue : **test ≤ val** (alerte split à vérifier).
5. ce qui pourrait le rendre faux — split anormal test < val ; confusion volume / époques (~1,13 vs ~10,1) et volume / domaines (52,8 % litt., 36,1 % wiki, 11,2 % dépôt) ; un seul seed ; contamination exacte seulement.
6. limites — corpus_litt_propre non revérifié, un seed, un lr, PPL ≠ lecture, mètre CUDA-only, pas de preuve volume vs pas, autres probes OOD non testées.
7. prochaine action — vérifier le split val/test, tester le volume à époques égales ou sur sous-échantillon apparié, évaluer sur `corpus_litt_propre/val.txt`, répliquer avec un 2e seed.
8. diff d'état — « N2 large 142 M (29,06 Mo, 8 000 pas) : val 3,0255, test 3,0011 vs 2,6835/2,7368 → négatif nommé (+0,3420) ; alerte test ≤ val ; 1,13 époque et domaines mêlés confondus ; prochaine : époques égales + split. »
9. commit — aucun (aucun `git add`, fichiers laissés non suivis).
10. blocage — aucun.

