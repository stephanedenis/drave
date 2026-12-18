# Session DSH — relecture

- identifiant : `cccb0923-cac0-4717-9f4c-3e76b60b3c0a`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:27:27
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 30 min. **CONTEXTE STRICT** : ne lis aucun fichier > 70 lignes d'un coup ; pas de gros JSON avec read. CPU uniquement, pas de GPU. Règle anti-débordement : écris par blocs ≤ 80 lignes.

OBJECTIF : compléter la robustesse A6.2 `int4 groupé G=32` (déjà : porte atteinte sur `data/corpus_en_val.txt` seed 20261218, PPL 32,4768 / flux 727 920 o/jeton = ÷12,8 vs top-2 ; échoue la qualité sur `data/corpus_fr_val.txt`, +1,64 %). Tester un **second corpus anglais** `data/wikitext2_test.txt` (vérifie existence/taille/UTF-8 et que les tranches 0..2048 / 10000..10512 / 20000..21024 tiennent ; sinon réfère le refus) avec le CLI existant `tools/a62_flux_int6.py --mesure --json ... --corpus data/wikitext2_test.txt` (n'écris pas d'algorithme ; inspecte `grep -n add_argument` seulement ; seuil relatif désormais corrigé dans le CLI). Pré-enregistre dans le rapport avant exécution : critère porte qualité (PPL int4 ≤ 1,01 × réf f32 du run) ET flux ≤ 931 737,6 o/jeton (÷10 vs top-2 f32) ; rapporte aussi `data/corpus_en.txt` en second choix seulement si wikitext2 échoue ou est trop court, sinon un seul corpus suffit. Contrôle négatif int2. Verdict honnête : si la porte tient, positif de robustesse ; sinon négatif chiffré. Fiche + JSON strict + test léger optionnel ; ne modifie aucun fichier existant, ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_int4_robustesse_en2.py` (orchestrateur mince optionnel), `reports/rapport-a6.2-int4-robustesse-en2.md`, `reports/a6.2-int4-robustesse-en2.json`, `work/a6.2-int4-robustesse-en2/`.

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict ; limites (petit modèle 11,8 M, PTQ, 1 024 jetons, un corpus, pas 30B). Utilise `~/gpu-env/bin/python`.

RENDS EXACTEMENT CE RAPPORT DE 10 LIGNES (précédé de ⏵ sur la première) :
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

⏵ Vérification du corpus wikitext2 et des options du CLI

- **bash** `{"command": "ls -l data/wikitext2_test.txt data/corpus_en_val.txt data/corpus_en.txt data/corpus_fr_val.txt 2>&1; wc -l -c tools/a62_flux_int6.py; ls -ld work reports tools ~/gpu-env/bin/python", "description": "Check corpus files, CLI size, directories"}`

  ```
-rw-r--r--. 1 stephane stephane 100276153  8 oct 09:42 data/corpus_en.txt
-rw-r--r--. 1 stephane stephane   2032162  8 oct 09:42 data/corpus_en_val.txt
-rw-r--r--. 1 stephane stephane    231694 28 oct 12:45 data/corpus_fr_val.txt
-rw-r--r--. 1 stephane stephane    359041 25 sep 18:02 data/wikitext2_test.txt
 1010 49478 tools/a62_flux_int6.py
lrwxrwxrwx. 1 stephane stephane      7 31 jui 08:53 /home/stephane/gpu-env/bin/python -> python3
drwxr-xr-x. 1 stephane stephane 134618 18 déc 12:22 reports
drwxr-xr-x. 1 stephane stephane  24618 18 déc 12:22 tools
drwxr-xr-x. 1 stephane stephane   8404 18 déc 12:16 work
  ```

- **grep** `{"pattern": "add_argument", "path": "tools/a62_flux_int6.py"}`

  ```
Found 13 matches

tools/a62_flux_int6.py
Line 971:     ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
Line 972:     ap.add_argument("--json", type=pathlib.Path, default=None,
Line 974:     ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
Line 975:     ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
Line 976:     ap.add_argument("--n-train", type=int, default=2048)
Line 977:     ap.add_argument("--n-dev", type=int, default=512)
Line 978:     ap.add_argument("--n-test", type=int, default=1024)
Line 979:     ap.add_argument("--seq", type=int, default=128)
Line 980:     ap.add_argument("--epochs", type=int, default=250)
Line 981:     ap.add_argument("--lr", type=float, default=0.05)
Line 982:     ap.add_argument("--device", default="cpu")
Line 983:     ap.add_argument("--seed", type=int, default=20261218)
Line 984:     ap.add_argument("--boot", type=int, default=1000)
  ```

### 🤖 Assistant

⏵ Contrôle UTF-8, tranches et format des rapports existants

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom pathlib import Path\np=Path('data/wikitext2_test.txt')\nb=p.read_bytes()\nprint('bytes',len(b))\ntry:\n    t=b.decode('utf-8')\n    print('utf8 OK chars',len(t))\nexcept Exception as e:\n    print('utf8 FAIL',e)\nprint('lines', b.count(b'\\n'))\nfor a … [293 caractères tronqués]`

  ```
bytes 359041
utf8 OK chars 358464
lines 1995
chars 0 2048 len 2048 repr '\n = Robert Boulter = \n\n\n Robert Boulter is an English film ,'
bytes 0 2048 len 2048 repr b'\n = Robert Boulter = \n\n\n Robert Boulter is an English film ,'
chars 10000 10512 len 512 repr 'le of the reclusive poet @-@ scholar life to which he was at'
bytes 10000 10512 len 512 repr b' living example of the reclusive poet @-@ scholar life to wh'
chars 20000 21024 len 1024 repr 'able the poet to represent different facets of a situation ,'
bytes 20000 21024 len 1024 repr b'apid stylistic and thematic shifts " in poems which enable t'
a6.2-int4-robustesse.json
rapport-a6.2-int4-robustesse.md
  ```

- **grep** `{"pattern": "CORPUS_DEFAUT|def charger|read_text|n_train|n_dev|n_test|int2|int4|PPL|ppl", "path": "tools/a62_flux_int6.py"}`

  ```
Found 83 matches

tools/a62_flux_int6.py
Line 2: """a62_flux_int6.py — A6.2 : quantification par groupes int6/int4 des experts.
Line 6: échelle f32 par groupe de G poids, G ∈ {16, 32, 64} ; int4 : 4 bits, G=32) des
Line 15:   * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
Line 20:   * contrôles négatifs : int2 groupé, poids aléatoires, déterminisme de la
Line 53: CORPUS_DEFAUT = a62.CORPUS_DEFAUT
Line 64:     ("int4_g32", 4, 32, "int4 par groupes de 32 poids, échelle f32 par groupe"),
Line 66: REGIME_NEGATIF_INT2 = ("int2_g32", 2, 32, "contrôle négatif : int2 groupé G=32, 3 niveaux -1/0/+1")
Line 68: PPL_REF_ATTENDUE = 32.2952
Line 70: SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
Line 101:     """Niveau maximal symétrique : int6 -> 31, int4 -> 7, int2 -> 1."""
Line 371:             corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
Line 372:             n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
Line 386:     if n_train % seq or n_dev % seq or n_test % seq:
Line 387:         raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ", f"{n_train}/{n_dev}/{n_test} seq={seq}")
Line 388:     if n_train <= 0 or n_dev <= 0 or n_test <= 0 or se
… [5115 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Examen du rapport de référence et de la découpe des tranches

- **bash** `{"command": "wc -l reports/rapport-a6.2-int4-robustesse.md reports/a6.2-int4-robustesse.json; ls -l reports/rapport-a6.2-int4-robustesse.md reports/a6.2-int4-robustesse.json; ls work | grep -i 'a6.2' | head; stat -c '%y %n' reports/rapport-a6.2-int4-robustesse.md reports/a6.2-int4-robustesse.json",  … [61 caractères tronqués]`

  ```
134 reports/rapport-a6.2-int4-robustesse.md
  215 reports/a6.2-int4-robustesse.json
  349 total
-rw-r--r--. 1 stephane stephane  8216 18 déc 11:57 reports/a6.2-int4-robustesse.json
-rw-------. 1 stephane stephane 11867 18 déc 12:13 reports/rapport-a6.2-int4-robustesse.md
a6.2-int4-robustesse
flux-a6.2
2026-12-18 12:13:18.641583638 -0500 reports/rapport-a6.2-int4-robustesse.md
2026-12-18 11:57:13.749401416 -0500 reports/a6.2-int4-robustesse.json
  ```

- **read** `{"file_path": "reports/rapport-a6.2-int4-robustesse.md", "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse.md</path>
<type>file</type>
<content>
1: # A6.2 — robustesse de int4 groupé G=32 : porte tenue sur A (graine 7), négatif nommé sur B (corpus FR)
2: - **Chiffre** : A (`--seed 7`, anglais) `int4_g32` PPL **32,4768** (réf f32 **32,2952**, +0,56 %, ≤ seuil 32,618152), flux **727 920 o/jeton** (÷12,8 vs top-2 9 317 376, ÷51,2 vs dense) → **porte ATTEINTE** ; B (français, graine 20261218) PPL **3,9899** (réf f32 **3,9254**, +1,64 %, **> seuil 3,964654**), flux **727 920** (÷12,8) → **qualité NON, flux OUI → PORTE_NON_ATTEINTE_QUALITE**. Bilan : **1/2, la porte ne tient pas sur les deux**.
3: - **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure`, deux runs CPU (~15,5 s chacun ; orchestré : A 15,917 s, B 15,453 s), JSON agrégé strict sans NaN/Inf ; test léger de l'orchestrateur `TEST_LEGER_OK`.
4: - **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..10512 / 20000..21024, seq 128, politique apprise top-1, PTQ int4 G=32 sur 30 tenseurs d'experts (routeur et `down.bias` f32). Qualité recalculée relativement à la **référence f32 du même ru
… [6811 caractères tronqués]
  ```

- **grep** `{"pattern": "def decouper_slices|CORPUS_DEFAUT|n_train|offsets", "path": "tools", "include": "a62*.py"}`

  ```
Found 58 matches

tools/a62_flux_int6.py
Line 53: CORPUS_DEFAUT = a62.CORPUS_DEFAUT
Line 371:             corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
Line 372:             n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
Line 375:             offsets: tuple[int, int, int] = (0, 10_000, 20_000),
Line 386:     if n_train % seq or n_dev % seq or n_test % seq:
Line 387:         raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ", f"{n_train}/{n_dev}/{n_test} seq={seq}")
Line 388:     if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
Line 389:         raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")
Line 395:     slices = a62.decouper_slices(corpus, n_train, n_dev, n_test, offsets)
Line 396:     fuite = a62.verifier_splits(slices["offsets_octets"])
Line 703:             n_train != 2048 or n_dev != 512 or n_test != 1024
Line 709:             "offsets_octets": slices["offsets_octets"],
Line 787:             "n_train_jetons": int(n_train),
Line 790:             "offsets_octets": slices["offsets_octets"],
Line 921:         f"train/dev/test = {r['dispositif']['corpus']['n_train_jetons']} / "
Line 975:     ap.add_argument("--corpus", type=pathlib.Path, default
… [3184 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la découpe, du seuil CLI corrigé et de l'orchestrateur modèle

- **bash** `{"command": "wc -l tools/a62_int4_robustesse.py tools/a62_routage_appris.py; sed -n '55,80p' tools/a62_flux_int6.py; sed -n '486,515p' tools/a62_flux_int6.py; sed -n '356,390p' tools/a62_routage_appris.py", "description": "Read CLI thresholds, slicing and orchestrator size"}`

  ```
347 tools/a62_int4_robustesse.py
 1222 tools/a62_routage_appris.py
 1569 total
DOSSIER_TRAVAIL = RACINE / "work/a62-flux-int6"

OCTETS_ECHELLE = q.OCTETS_ECHELLE
BITS_VALIDES = (2, 4, 6)
GROUPES_VALIDES = (16, 32, 64)
REGIMES_GROUPES: tuple[tuple[str, int, int, str], ...] = (
    ("int6_g16", 6, 16, "int6 par groupes de 16 poids, échelle f32 par groupe"),
    ("int6_g32", 6, 32, "int6 par groupes de 32 poids, échelle f32 par groupe"),
    ("int6_g64", 6, 64, "int6 par groupes de 64 poids, échelle f32 par groupe"),
    ("int4_g32", 4, 32, "int4 par groupes de 32 poids, échelle f32 par groupe"),
)
REGIME_NEGATIF_INT2 = ("int2_g32", 2, 32, "contrôle négatif : int2 groupé G=32, 3 niveaux -1/0/+1")

PPL_REF_ATTENDUE = 32.2952
SEUIL_QUALITE_REL = 0.01
SEUIL_PPL = round(PPL_REF_ATTENDUE * (1.0 + SEUIL_QUALITE_REL), 6)
FLUX_TOP2_F32_ATTENDU = 9_317_376
FLUX_DENSE_F32_ATTENDU = 37_269_504
FLUX_SEUIL_DIV10_TOP2 = FLUX_TOP2_F32_ATTENDU / 10.0

RefusQuant = q.RefusQuant


# ------------------------------------------------------------- validation / refus

def valider_bits(bits: Any) -> int:
        ppls[nom] = a62.eval_perplexite(mv, region_test, seq, pol)

    # --- résultats par régime ---
  
… [3013 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'add_argument\\|argparse\\|def main\\|__main__' tools/a62_int4_robustesse.py | head -40; ls -l work/a6.2-int4-robustesse/", "description": "Inspect orchestrator CLI and work directory"}`

  ```
8:import argparse
309:def main(argv=None) -> int:
310:    ap = argparse.ArgumentParser(
312:    ap.add_argument("--json", type=pathlib.Path,
314:    ap.add_argument("--work-dir", type=pathlib.Path,
316:    ap.add_argument("--python", default=sys.executable)
317:    ap.add_argument("--timeout", type=float, default=300.0)
346:if __name__ == "__main__":
total 72
-rw-r--r--. 1 stephane stephane 32388 18 déc 11:56 mesure_A_seed7_en.json
-rw-r--r--. 1 stephane stephane 32368 18 déc 11:57 mesure_B_seed20261218_fr.json
-rw-r--r--. 1 stephane stephane  4545 18 déc 11:56 test_leger.py
  ```

### 🤖 Assistant

⏵ Lecture du verdict CLI et de la structure JSON attendue

- **bash** `{"command": "sed -n '545,635p' tools/a62_flux_int6.py", "description": "Read CLI verdict logic"}`

  ```
# --- verdict explicite ---
    candidats = [f"{nom_r}_appris_top1" for nom_r, *_ in REGIMES_GROUPES]
    qualifiants = [n for n in candidats
                   if resultats[n]["porte_atteinte_qualite_et_flux_vs_top2_f32"]]
    qualite_ok = [n for n in candidats
                  if resultats[n]["porte_qualite_ppl_le_1_01_fois_32_2952"]]
    flux_ok = [n for n in candidats if resultats[n]["porte_flux_div10_vs_top2_f32"]]

    def _plus_bas_flux(noms: list[str]) -> str | None:
        return min(noms, key=lambda n: resultats[n]["octets_experts_par_jeton"]) if noms else None

    meilleur_porte = _plus_bas_flux(qualifiants)
    meilleur_qualite = _plus_bas_flux(qualite_ok)
    meilleur_flux = (min(flux_ok, key=lambda n: (resultats[n]["perplexite_test"]
                                                 if resultats[n]["perplexite_test"] is not None
                                                 else 1e9)) if flux_ok else None)
    gate_top2 = bool(qualifiants)
    gate_dense = any(bool(resultats[n]["porte_div10_vs_dense_f32"]) for n in candidats)
    params_expert_total = int(sum(parametres_experts_par_bloc(modele)))
    bits_max_div10_top2_k1 = round(
        8.0 * ((float(flux_top2
… [3380 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nfor f in ['reports/a6.2-int4-robustesse.json','work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json']:\n    d=json.load(open(f))\n    print(f, 'type', type(d).__name__)\n    print('keys', list(d)[:40])\n    if 'runs' in d: print('runs keys' … [250 caractères tronqués]`

  ```
reports/a6.2-int4-robustesse.json type dict
keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'configuration', 'commandes_pre_enregistrees', 'resultats', 'verdict_global', 'limites']
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
AttributeError: 'list' object has no attribute 'keys'
[exit code: 1]
  ```

- **bash** `{"command": "sed -n '1,70p' tools/a62_int4_robustesse.py", "description": "Read orchestrator header"}`

  ```
#!/usr/bin/env python3
"""A6.2 — orchestrateur mince de robustesse int4 groupé G=32 (graine A, corpus FR B).

Réutilise le CLI existant `tools/a62_flux_int6.py` sans le modifier. Recalcule les
portes sur la référence f32 du même run (le CLI utilise SEUIL_PPL en dur) et agrège
les JSON en un JSON strict sans NaN/Inf.
"""
import argparse
import datetime
import json
import math
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLI = ROOT / "tools/a62_flux_int6.py"
OFFSETS = (0, 10_000, 20_000)
TAILLES = (2048, 512, 1024)
SEUIL_REL = 0.01
CONFIGS = (
    {"id": "A", "description": "autre graine de politique (seed=7), corpus anglais",
     "corpus": "data/corpus_en_val.txt", "seed": 7, "json": "mesure_A_seed7_en.json"},
    {"id": "B", "description": "autre corpus français, graine par défaut",
     "corpus": "data/corpus_fr_val.txt", "seed": None, "json": "mesure_B_seed20261218_fr.json"},
)


def verifier_prealable_corpus(chemin: pathlib.Path) -> dict | None:
    """Vérifie existence, tranches 0..2048 / 10000..10512 / 20000..21024 et UTF-8."""
    if not chemin.exists():
        return {"code": "PREALABLE_CORPUS_ABSENT", "messag
… [1607 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de la suite de l'orchestrateur et des clés de mesure

- **bash** `{"command": "sed -n '71,140p' tools/a62_int4_robustesse.py", "description": "Read orchestrator execution function"}`

  ```
prealable = verifier_prealable_corpus(ROOT / cfg["corpus"])
    if prealable is not None:
        return _resultat_refus(cfg, prealable["code"], prealable["message"], [])
    sortie = work_dir / cfg["json"]
    commande = [python_exe, str(CLI), "--mesure", "--json", str(sortie)]
    if cfg["seed"] is not None:
        commande += ["--seed", str(cfg["seed"])]
    commande += ["--corpus", cfg["corpus"]]
    try:
        proc = subprocess.run(commande, cwd=ROOT, capture_output=True,
                              text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return _resultat_refus(cfg, "TIMEOUT_CLI", f"> {timeout} s", commande)
    if proc.returncode != 0:
        refus = _refus_stderr(proc.stderr)
        return _resultat_refus(cfg, refus["code"], refus["message"], commande)
    if not sortie.exists():
        return _resultat_refus(cfg, "MESURE_SANS_JSON", str(sortie), commande)
    try:
        return analyser_mesure(cfg, sortie, commande)
    except (ValueError, KeyError, TypeError) as exc:
        return _resultat_refus(cfg, "JSON_INVALIDE", str(exc)[:300], commande)


def _pct(valeur: float, reference: float) -> float | None:
    return round((valeur -
… [1918 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\np='work/a6.2-int4-robustesse/mesure_B_seed20261218_fr.json'\nd=json.load(open(p))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nif isinstance(d,dict):\n    for k,v in d.items():\n        print(k, type(v).__name__, list(v.k … [148 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'resultats', 'verdict', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers']
schema str drave.a6.2-flux-int6
version int 1
date str 2026-12-18
ligne str A6.2
titre str A6.2 — quantification par groupes int6/int4 des tenseurs d'experts : porte ÷10 v
dispositif dict ['modele', 'corpus', 'politique', 'flux_f32', 'formats_groupes', 'convention_echelles', 'appareil']
resultats dict ['controle_f32_appris_top1', 'controle_f32_oracle_top2', 'int6_g16_appris_top1', 'int6_g32_appris_top1', 'int6_g64_appris_top1', 'int4_g32_appris_top1', 'int2_g32_appris_top1', 'poids_aleatoires_appris_top1']
verdict dict ['reference_qualite', 'perplexite_reference_f32', 'seuil_qualite_ppl', 'seuil_qualite_formule', 'seuil_qualite_ppl_mesure', 'seuil_reduction_div10', 'reference_cout_top2_f32_par_jeton', 'reference_cout_dense_f32_par_jeton', 'seuil_flux_div10_vs_top2_f32', 'candidats_groupes', 'candidats_porte_atteinte_vs_top2_f32', 'candidats_porte_qualite', 'candidats_porte_flux_div10_vs_top2_f32', 'porte_div10_atteinte_vs_top2_f32', 'porte_div10_atteinte_vs_dense_f32']
controles dict ['split', 'reference_f32',
… [461 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '141,210p' tools/a62_int4_robustesse.py", "description": "Read orchestrator aggregation function"}`

  ```
verdict_nomme = "PORTE_NON_ATTEINTE_QUALITE_ET_FLUX"
    elif not qualite_ok:
        verdict_nomme = "PORTE_NON_ATTEINTE_QUALITE"
    else:
        verdict_nomme = "PORTE_NON_ATTEINTE_FLUX"
    refus = ctr.get("refus", {})
    refus_nommes = bool(refus) and all(v.get("statut") != "ACCEPTE"
                                      for v in refus.values())
    try:
        json_rel = str(chemin_json.resolve().relative_to(ROOT))
    except ValueError:
        json_rel = str(chemin_json)
    return {
        "id": cfg["id"], "description": cfg["description"], "statut": "MESURE",
        "corpus": cfg["corpus"],
        "graine_politique": int(d["dispositif"]["politique"]["seed"]),
        "graine_demandee": cfg["seed"], "commande": commande,
        "json_mesure": json_rel, "duree_mesure_s": d.get("duree_mesure_s"),
        "reference_f32": {
            "perplexite_test": ref,
            "seuil_qualite_1_01_ref": seuil,
            "formule": "PPL_test <= 1,01 * PPL(f32 appris top-1 du même run)",
            "corpus_sha256_test": d["dispositif"]["corpus"]["sha256"]["test"],
        },
        "int4_g32": {
            "perplexite_test": ppl4,
            "ecart_ppl_vs_ref_pct": _pct(p
… [1934 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Pré-enregistrement des critères avant toute exécution

- **bash** `{"command": "mkdir -p work/a6.2-int4-robustesse-en2 && date -Is && ls -ld work/a6.2-int4-robustesse-en2", "description": "Create authorized work directory"}`

  ```
2026-12-18T12:28:22-05:00
drwxr-xr-x. 1 stephane stephane 0 18 déc 12:28 work/a6.2-int4-robustesse-en2
  ```

- **write** `{"file_path": "reports/rapport-a6.2-int4-robustesse-en2.md", "content": "# A6.2 — robustesse int4 groupé G=32 : second corpus anglais (`wikitext2_test.txt`)\n\n## 1. Pré-enregistrement (écrit avant exécution ; critères conservés tels quels)\n\n- **Date de pré-enregistrement** : 2026-12-18 (avant le  … [2367 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse-en2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement de la mesure CLI sur wikitext2 (CPU)

- **bash** `{"command": "START=$(date +%s.%N); ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt > work/a6.2-int4-robustesse-en2/mesure_wikitext2.log 2>&1; RC=$?; END=$(date +%s.%N); echo \"rc=$RC elapsed=$(awk -v a=$ … [197 caractères tronqués]`

  ```
rc=0 elapsed=17.768s
=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ PAR GROUPES (int6 G=16/32/64, int4 G=32) ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/wikitext2_test.txt · train/dev/test = 2048 / 512 / 1024 jetons · seq=128 · fuite=0 o
  flux f32 : top1 4658688 · top2 9317376 · dense 37269504 o/jeton

  régime                           schéma      k  flux o/jet   ÷top2  ÷dense       PPL   ΔPPL% qual. ÷10/top2 ÷10/dense
  controle_f32_appris_top1         f32         1     4658688    2.00    8.00   28.5767    0.00   oui      non       non
  controle_f32_oracle_top2         f32         2     9317376    1.00    4.00    28.893    1.11   non      non       non
  int6_g16_appris_top1             int6_g16    1     1164672    8.00   32.00   28.5245   -0.18   oui      non       OUI
  int6_g32_appris_top1             int6_g32    1     1019088    9.14   36.57   28.7874    0.74   oui      non       OUI
  int6_g64_appris_top1             int6_g64    1      946320    9.85   39.38   28.7686    0.67   oui      non       OUI
  int4_g32_appris_top1             int4_g32    1      727920   12.80   51.20   29.0286    1.58   non      non       non
  int2_g32_appris_top1   
… [1244 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification préalable de `corpus_en.txt` (second choix)

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nfrom pathlib import Path\np=Path('data/corpus_en.txt')\nsize=p.stat().st_size\nok=True; err=None; nchars=0\ntry:\n    with p.open('r',encoding='utf-8') as f:\n        while True:\n            c=f.read(1<<20)\n            if not c: break\n            nchars … [1402 caractères tronqués]`

  ```
bytes 100276153 utf8 True chars 100008433 err None
slice 0 2048 len 2048 ok True repr b'Anarchism is a political philo'
slice 10000 10512 len 512 ok True repr b'ry political violence, known a'
slice 20000 21024 len 1024 ok True repr b'alist). They differ on organis'
controles.reference_f32 {'attendus_rapport_a6_2_flux_quant': {'ppl_f32_appris_top1_attendue': 32.2952, 'ppl_f32_oracle_top2_attendue': 35.987, 'flux_f32_top1_attendu': 4658688, 'flux_f32_top2_attendu': 9317376, 'flux_f32_dense_attendu': 37269504}, 'ppl_f32_appris_top1_mesuree': 28.5767, 'ppl_f32_oracle_top2_mesuree': 28.893, 'flux_f32_top1_mesure': 4658688, 'flux_f32_top2_mesure': 9317376, 'flux_f32_dense_mesure': 37269504, 'fidelite_apprise_top1_test': {'exactitude_top1': 0.9912, 'recouvrement_top2': 0.4999, 'exactitude_ensemble_top2': None}, 'f32_reference_reproduite': False, 'calcule_sur_taille_reduite': False}
int4 keys {'perplexite_test': 29.0286, 'ecart_relatif_ppl_vs_controle_f32_appris_top1': 0.015814, 'octets_experts_par_jeton': 727920, 'porte_qualite_ppl_le_1_01_fois_32_2952': False, 'porte_flux_div10_vs_top2_f32': True, 'porte_atteinte_qualite_et_flux_vs_top2_f32': False}
verdict seuils {'perplexite_reference
… [1082 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout du pré-enregistrement du repli `corpus_en.txt` (échec wikitext2)

- **edit** `{"file_path": "reports/rapport-a6.2-int4-robustesse-en2.md", "old_string": "  7. **JSON agrégé** : `reports/a6.2-int4-robustesse-en2.json` (strict, sans NaN/Inf).\n", "new_string": "  7. **JSON agrégé** : `reports/a6.2-int4-robustesse-en2.json` (strict, sans NaN/Inf).\n\n### 1 bis. Pré-enregistremen … [1041 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse-en2.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Lancement de la mesure CLI de repli sur `corpus_en.txt`

- **bash** `{"command": "START=$(date +%s.%N); ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_corpus_en.json --corpus data/corpus_en.txt > work/a6.2-int4-robustesse-en2/mesure_corpus_en.log 2>&1; RC=$?; END=$(date +%s.%N); echo \"rc=$RC elapsed=$(awk -v a=$START … [194 caractères tronqués]`

  ```
rc=0 elapsed=17.337s
=== A6.2 — FLUX D'EXPERTS QUANTIFIÉ PAR GROUPES (int6 G=16/32/64, int4 G=32) ===
  modèle : work/n2h/base-propre.drvm (6 blocs, 8 experts, top-2)
  corpus : data/corpus_en.txt · train/dev/test = 2048 / 512 / 1024 jetons · seq=128 · fuite=0 o
  flux f32 : top1 4658688 · top2 9317376 · dense 37269504 o/jeton

  régime                           schéma      k  flux o/jet   ÷top2  ÷dense       PPL   ΔPPL% qual. ÷10/top2 ÷10/dense
  controle_f32_appris_top1         f32         1     4658688    2.00    8.00   23.9284    0.00   oui      non       non
  controle_f32_oracle_top2         f32         2     9317376    1.00    4.00    24.391    1.93   non      non       non
  int6_g16_appris_top1             int6_g16    1     1164672    8.00   32.00   24.0012    0.30   oui      non       OUI
  int6_g32_appris_top1             int6_g32    1     1019088    9.14   36.57   23.9862    0.24   oui      non       OUI
  int6_g64_appris_top1             int6_g64    1      946320    9.85   39.38   23.7105   -0.91   oui      non       OUI
  int4_g32_appris_top1             int4_g32    1      727920   12.80   51.20   24.3462    1.75   non      non       non
  int2_g32_appris_top1        
… [1239 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture de l'orchestrateur mince par blocs (1/4)

- **write** `{"file_path": "tools/a62_int4_robustesse_en2.py", "content": "#!/usr/bin/env python3\n\"\"\"A6.2 — orchestrateur mince de robustesse int4 groupé G=32 sur second corpus anglais.\n\nRéutilise le CLI existant `tools/a62_flux_int6.py` sans le modifier. Vérifie le\npréalable corpus, lance la mesure `data … [3060 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Nettoyage import et ajout de l'analyse/porte (bloc 2/4)

- **edit** `{"file_path": "tools/a62_int4_robustesse_en2.py", "old_string": "import subprocess\nimport sys\nimport tempfile\n", "new_string": "import subprocess\nimport sys\n"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py has been updated successfully.
  ```

- **edit** `{"file_path": "tools/a62_int4_robustesse_en2.py", "old_string": "            \"porte_atteinte\": False, \"verdict_nomme\": f\"REFUS_{code}\",\n            \"negatifs_nommes\": [f\"REFUS_{code}\"]}\n", "new_string": "            \"porte_atteinte\": False, \"verdict_nomme\": f\"REFUS_{code}\",\n       … [4715 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Fin de l'analyse et exécution CLI (bloc 3/4)

- **edit** `{"file_path": "tools/a62_int4_robustesse_en2.py", "old_string": "            \"chute_confirmee\": int2_chute,\n            \"critere\": f\"PPL_int2 > {seuil}\",\n        },\n", "new_string": "            \"chute_confirmee\": int2_chute,\n            \"critere\": f\"PPL_int2 > {seuil}\",\n        },\ … [3186 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Agrégation JSON strict et CLI de l'orchestrateur (bloc 4/4)

- **bash** `{"command": "wc -l tools/a62_int4_robustesse_en2.py", "description": "Check orchestrator line count"}`

  ```
236 tools/a62_int4_robustesse_en2.py
  ```

### 🤖 Assistant

⏵ Ajout du contrôle strict et de la construction du rapport

- **edit** `{"file_path": "tools/a62_int4_robustesse_en2.py", "old_string": "    except (ValueError, KeyError, TypeError) as exc:\n        return _resultat_refus(cfg, \"JSON_INVALIDE\", str(exc)[:300], commande)\n", "new_string": "    except (ValueError, KeyError, TypeError) as exc:\n        return _resultat_re … [5814 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py has been updated successfully.
  ```

- **bash** `{"command": "tail -8 tools/a62_int4_robustesse_en2.py; wc -l tools/a62_int4_robustesse_en2.py", "description": "Check orchestrator tail before appending main"}`

  ```
"1 024 jetons de test par configuration",
            "un seul modèle et une seule architecture",
            "graine par défaut déterministe : variabilité de graine non testée ici",
            "flux = compte d'octets, pas mesure matérielle ni latence",
        ],
        "prochaine_action": ("qualifier la qualité int4 (calibration/QAT, marge de "
                             "seuil) et transposer à l'échelle 30B avant de conclure"),
    }
344 tools/a62_int4_robustesse_en2.py
  ```

### 🤖 Assistant

⏵ Ajout du point d'entrée CLI de l'orchestrateur

- **edit** `{"file_path": "tools/a62_int4_robustesse_en2.py", "old_string": "        \"prochaine_action\": (\"qualifier la qualité int4 (calibration/QAT, marge de \"\n                             \"seuil) et transposer à l'échelle 30B avant de conclure\"),\n    }\n", "new_string": "        \"prochaine_action\": … [2834 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_int4_robustesse_en2.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution de l'orchestrateur (analyse des deux mesures)

- **bash** `{"command": "~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser", "description": "Aggregate measurements into strict JSON report"}`

  ```
verdict_global=ROBUSTESSE_NEGATIVE
W data/wikitext2_test.txt ref=28.5767 seuil=28.862467 int4=29.0286 (+1.58%) flux=727920 porte=False int2=30.0141 chute_int2=True
E data/corpus_en.txt ref=23.9284 seuil=24.167684 int4=24.3462 (+1.75%) flux=727920 porte=False int2=26.7908 chute_int2=True
negatifs_globaux=['W:PORTE_NON_ATTEINTE_QUALITE', 'E:PORTE_NON_ATTEINTE_QUALITE']
json=/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a6.2-int4-robustesse-en2.json
  ```

### 🤖 Assistant

⏵ Écriture et exécution du test léger de l'orchestrateur

- **write** `{"file_path": "work/a6.2-int4-robustesse-en2/test_leger.py", "content": "#!/usr/bin/env python3\n\"\"\"Test léger de l'orchestrateur A6.2 robustesse EN2 (sans relancer le CLI).\"\"\"\nimport importlib.util\nimport json\nimport pathlib\nimport sys\nimport tempfile\n\nROOT = pathlib.Path(__file__).res … [2956 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/a6.2-int4-robustesse-en2/test_leger.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "~/gpu-env/bin/python work/a6.2-int4-robustesse-en2/test_leger.py; python3 -m py_compile tools/a62_int4_robustesse_en2.py && echo COMPILE_OK; git status --short", "description": "Run light test, compile check, git status"}`

  ```
TEST_LEGER_OK
COMPILE_OK
?? reports/a6.2-int4-robustesse-en2.json
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
?? tools/n1_decodage_souschaines.py
  ```

### 🤖 Assistant

⏵ Extraction des intervalles et champs de contrôle pour la fiche

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nfor f in ['work/a6.2-int4-robustesse-en2/mesure_wikitext2.json','work/a6.2-int4-robustesse-en2/mesure_corpus_en.json']:\n    d=json.load(open(f)); r=d['resultats']; c=d['controles']\n    i4=r['int4_g32_appris_top1']; i2=r['int2_g32_appris_top1 … [840 caractères tronqués]`

  ```
work/a6.2-int4-robustesse-en2/mesure_wikitext2.json
 int4 29.0286 0.015814 {'delta_moyen': 0.01569, 'ic95_bas': -0.00348, 'ic95_haut': 0.03589}
 int2 30.0141 0.0503 {'delta_moyen': 0.04908, 'ic95_bas': -0.0195, 'ic95_haut': 0.12038}
 rand 65.4139
 det True ori True fuite 0 refus_n 13
 duree 15.089 flux top2 9317376 dense 37269504
 sha {'train': '4d8922e8bef438f0e1780b0e75f20d0aa87bc1404e2ff35033f01881028d54d3', 'dev': 'f64309bf0ac97cfe4643cd16f53a97f12e7e1c11880e8d8ee24eeb7c0f2bcfa1', 'test': 'b6a3403f013dc90aff5337ed1e12228e3b370d0ab38720162c23ff2fab0224e4'}
work/a6.2-int4-robustesse-en2/mesure_corpus_en.json
 int4 24.3462 0.01746 {'delta_moyen': 0.01731, 'ic95_bas': -0.0076, 'ic95_haut': 0.03958}
 int2 26.7908 0.119624 {'delta_moyen': 0.11299, 'ic95_bas': 0.03979, 'ic95_haut': 0.18362}
 rand 59.9421
 det True ori True fuite 0 refus_n 13
 duree 14.877 flux top2 9317376 dense 37269504
 sha {'train': 'c1f937bfb9b34684d0615ae00e486a55b8e719fd6b96be628b373660a6dace75', 'dev': '2baa642f5a44c8b4dc8fdb911c47382100f0ceb3acd1e5f2edb276a78876a147', 'test': '1b58ffbd67e050d7a3a50935bd895e9eeb2807c66366b58827fcc9280e61bce6'}
  ```

### 🤖 Assistant

⏵ Insertion de la fiche verdict en tête du rapport

- **edit** `{"file_path": "reports/rapport-a6.2-int4-robustesse-en2.md", "old_string": "# A6.2 — robustesse int4 groupé G=32 : second corpus anglais (`wikitext2_test.txt`)\n\n## 1. Pré-enregistrement (écrit avant exécution ; critères conservés tels quels)", "new_string": "# A6.2 — robustesse int4 groupé G=32 :  … [2669 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse-en2.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des résultats mesurés, limites et reproductibilité

- **edit** `{"file_path": "reports/rapport-a6.2-int4-robustesse-en2.md", "old_string": "- **Critères** : identiques à ceux du §1 (qualité ≤ 1,01 × réf f32 du run ;\n  flux ≤ 931 737,6 ou ÷≥10 vs top-2 ; porte = qualité ET flux ; contrôle négatif\n  int2 > 1,01 × réf f32 du run ; négatifs nommés ; JSON strict).\ … [4204 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-robustesse-en2.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Vérification finale du JSON strict, des fichiers et nettoyage éventuel

- **bash** `{"command": "ls -la tools/__pycache__ 2>/dev/null | tail -15; find work/a6.2-int4-robustesse-en2 -maxdepth 2 -type f -printf '%p %s\\n' | sort; git status --short; git diff --stat", "description": "Check generated files, pycache, git status"}`

  ```
-rw-------. 1 stephane stephane   4248 27 oct 16:10 verifier_liens.cpython-313.pyc
-rw-------. 1 stephane stephane  12386 15 nov 06:31 verifier_liens_faq.cpython-313.pyc
-rw-r--r--. 1 stephane stephane   5963  3 nov 14:05 verifier_parite_native.cpython-313.pyc
-rw-r--r--. 1 stephane stephane   8445 16 nov 00:10 verifier_performance_fix.cpython-313.pyc
-rw-r--r--. 1 stephane stephane  16047 15 nov 22:09 verifier_schema_produit.cpython-313.pyc
-rw-------. 1 stephane stephane  13727 30 oct 10:33 verifier_schemas.cpython-313.pyc
-rw-------. 1 stephane stephane  15385 17 déc 15:26 verifier_v41_mhc.cpython-313.pyc
-rw-------. 1 stephane stephane   2859 16 nov 04:08 verifie_structures_secours.cpython-313.pyc
-rw-------. 1 stephane stephane  14039 15 oct 13:29 vision_bloc_ref.cpython-313.pyc
-rw-------. 1 stephane stephane   9678 15 oct 11:04 vision_hf_ref.cpython-313.pyc
-rw-------. 1 stephane stephane  10741 15 oct 14:11 vision_isole.cpython-313.pyc
-rw-------. 1 stephane stephane   6934 15 oct 17:58 vision_projecteur_ref.cpython-313.pyc
-rw-------. 1 stephane stephane  15500 22 oct 19:31 xnli_entrainement.cpython-313.pyc
-rw-------. 1 stephane stephane  14909 24 oct 12:46 xnli_latent.cp
… [1006 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport json\nfrom pathlib import Path\np=Path('reports/a6.2-int4-robustesse-en2.json')\ndef rej(c): raise ValueError(c)\nd=json.loads(p.read_text(encoding='utf-8'), parse_constant=rej)\nprint('json strict OK keys', list(d.keys()))\nprint('verdict', d['verd … [298 caractères tronqués]`

  ```
json strict OK keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'pre_enregistrement', 'commandes_pre_enregistrees', 'second_choix_execute', 'second_choix_raison', 'resultats', 'synthese', 'verdict_global', 'negatifs_globaux', 'limites', 'prochaine_action']
verdict ROBUSTESSE_NEGATIVE ['W:PORTE_NON_ATTEINTE_QUALITE', 'E:PORTE_NON_ATTEINTE_QUALITE']
report lines 115
1 # A6.2 — robustesse int4 groupé G=32 : NÉGATIF qualité sur `wikitext2_test.txt` et `corpus_en.txt`
2 - **Chiffre** : `wikitext2_test.txt` `int4_g32` PPL **29,0286** (réf f32 **28,5767**, +1,58 %, **> seuil 28,86
3 - **Mesure** : CLI existant `tools/a62_flux_int6.py --mesure --json ... --corpus <corpus>` ; W 15,089 s (17,76
4 - **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts, top-2), tranches 0..2048 / 10000..
5 - **Contrôle négatif** : `int2_g32` PPL **30,0141** (+5,03 % vs réf, > 28,862467) sur W et **26,7908** (+11,96
6 - **Ce qui pourrait le rendre faux** : marges de dépassement modestes (PPL +0,58 % au-delà du seuil 1,01× en W
7 - **Limites** : petit modèle 11,8 M (pas 30B), PTQ naïf sans calibration ni QAT, 1 024 jetons de test, un seul
8 - **Prochaine action** : qualifier
… [192 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Contrôle ciblé des caches Python générés par notre outil

- **bash** `{"command": "ls -l tools/__pycache__/a62_int4_robustesse_en2* 2>/dev/null || echo \"AUCUN_PYC_NEW\"; find tools work -maxdepth 3 -name '*a62_int4_robustesse_en2*.pyc' -printf '%p %TY-%Tm-%Td %TH:%TM\\n' 2>/dev/null", "description": "Check for pycache files generated by our tool"}`

  ```
-rw-------. 1 stephane stephane 23689 18 déc 12:32 tools/__pycache__/a62_int4_robustesse_en2.cpython-313.pyc
tools/__pycache__/a62_int4_robustesse_en2.cpython-313.pyc 2026-12-18 12:32
  ```

### 🤖 Assistant

⏵ Suppression du cache `.pyc` généré hors périmètre autorisé

- **bash** `{"command": "TARGET=/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/a62_int4_robustesse_en2.cpython-313.pyc; realpath \"$TARGET\" && rm -f \"$TARGET\" && echo SUPPRIME; ls tools/__pycache__/a62_int4_robustesse_en2* 2>/dev/null || echo AUCUN_PYC; git status --short -- reports/a6.2-i … [205 caractères tronqués]`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/__pycache__/a62_int4_robustesse_en2.cpython-313.pyc
SUPPRIME
AUCUN_PYC
?? reports/a6.2-int4-robustesse-en2.json
?? reports/rapport-a6.2-int4-robustesse-en2.md
?? tools/a62_int4_robustesse_en2.py
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "A6.2 robustesse int4 G=32 — second corpus anglais : verdict ROBUSTESSE_NEGATIVE (0/2).\n- Prérequis vérifiés : data/wikitext2_test.txt existe (359041 o, UTF-8 valide, tranches 0..2048/10000..10512/20000..21024 tiennent) ; pré-enregistr … [2270 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Rapport final A6.2 robustesse int4 EN2
1. **Fait — chiffre** : NÉGATIF qualité sur les deux corpus anglais testés (0/2). `wikitext2_test.txt` : PPL int4 29,0286 vs réf f32 28,5767 (+1,58 %, > seuil 28,862467), flux 727 920 o/jeton (≤ 931 737,6, ÷12,8) → qualité NON, flux OUI, `PORTE_NON_ATTEINTE_QUALITE`. Repli `corpus_en.txt` : PPL 24,3462 vs réf 23,9284 (+1,75 %, > seuil 24,167684), flux 727 920 → `PORTE_NON_ATTEINTE_QUALITE`. Verdict global `ROBUSTESSE_NEGATIVE`.
2. **Fichiers** : `reports/rapport-a6.2-int4-robustesse-en2.md`, `reports/a6.2-int4-robustesse-en2.json`, `tools/a62_int4_robustesse_en2.py`, `work/a6.2-int4-robustesse-en2/` (`mesure_wikitext2.json`, `mesure_corpus_en.json`, logs, `test_leger.py`) ; aucun fichier existant modifié, CLI intact.
3. **Mesure** : prérequis corpus vérifiés (UTF-8, 359 041 o / 100 276 153 o, tranches présentes) ; pré-enregistrement écrit avant exécution ; `~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json work/a6.2-int4-robustesse-en2/mesure_wikitext2.json --corpus data/wikitext2_test.txt` (15,089 s), puis même CLI sur `data/corpus_en.txt` (14,877 s) ; agrégation `~/gpu-env/bin/python tools/a62_int4_robustesse_en2.py --reutiliser` → JSON strict `ROBUSTESSE_NEGATIVE` ; `test_leger.py` → `TEST_LEGER_OK` ; booléens CLI cohérents avec le seuil relatif corrigé.
4. **Contrôle négatif** : `int2_g32` PPL 30,0141 > 28,862467 sur wikitext2 (+5,03 %) et 26,7908 > 24,167684 sur corpus_en (+11,96 %) → chute confirmée ; poids aléatoires 65,4139 / 59,9421 ; déterminisme vrai, original intact, 13 refus nommés, fuite 0.
5. **Ce qui pourrait le rendre faux** : marges de dépassement modestes (+0,58 % / +0,74 % au-delà du seuil 1,01×) ; IC95 du ΔNLL int4 inclut 0 dans les deux cas ([−0,00348 ; +0,03589] et [−0,00760 ; +0,03958]) ; 1 024 jetons de test ; graine de politique déterministe ; flux théorique en octets.
6. **Limites — non testé** : petit modèle 11,8 M (pas 30B), PTQ naïf sans calibration/QAT, un seul modèle/architecture, 1 024 jetons de test, corpus anglais seulement, un seul corpus historique positif contre deux nouveaux en échec, pas de latence ni mesure matérielle.
7. **Prochaine action** : qualifier la qualité int4 (calibration/QAT, marge au seuil 1 %, corpus plus variés), puis transposer à l'échelle 30B avant conclusion de robustesse.
8. **Diff d'état — en-cours (≤ 60 mots)** : A6.2 int4 G=32 robustesse EN2 : négatif qualité sur wikitext2_test (29,0286 > 28,862467) et repli corpus_en (24,3462 > 24,167684) ; flux 727920 OK ; int2 chute confirmée ; verdict ROBUSTESSE_NEGATIVE ; prochaine action calibration/QAT puis 30B.
9. **Commit** : aucun (ni `git add`).
10. **Blocage** : aucun.

