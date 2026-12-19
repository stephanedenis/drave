# Session DSH — relecture

- identifiant : `ede36cb6-e63b-47a4-beb0-aca22731e915`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 19:17:28
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU/IO uniquement (GPU occupés) ; attention à la RAM : ne lance pas un dédoublonnage quadratique sur 17 Mo si l'outil garde tout en mémoire, utilise les outils bornés ou limite le corpus cible (~10–30 Mo max).

OBJECTIF (suite N2, next action de `reports/rapport-n2-porte-propre-142m.md` § 5 : « le levier suivant nommé est un corpus propre plus large (3,24 Mo ≈ 10 époques) — pas plus de pas sur le même corpus ») : construire un **corpus propre élargi** pour entraîner N2 sans fuite dans la validation/test de référence `data/corpus_propre/{val,test}.{txt,canal}` (ne pas modifier `data/corpus_propre/`). Inspecte `tools/corpus_propre.py`, `tools/dedup_blocs.py`, `tools/nettoyer_corpus.py`, `tools/verifie_contamination.py` (`grep -n 'def \\|add_argument'`, extraits ciblés) et les sources locales (`data/corpus_fr_litterature.txt` 17 Mo, `data/wiki_fr/propre/train.txt`, `data/corpus_fr.txt`) ; construis `data/corpus_propre_large/train.txt` (cible ~10–30 Mo ou borne justifiée), avec **exclusion des passages/contaminations de val/test** vérifiée par l'outil existant (`verifie_contamination.py` ou équivalent) et un manifeste JSON (source, sha256, octets, nb passages, contamination 0, split) ; si le canal (`train.canal`) peut être généré par un outil existant (ex. `tools/vdc.py` ou script de `corpus_propre.py` — vérifie), génère-le ; sinon nomme le blocage/commande. Écris un petit script `tools/corpus_propre_large.py` réutilisable, un test léger, un JSON strict `reports/corpus-propre-large.json` et une fiche courte. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/corpus_propre_large.py`, `tools/tests/test_corpus_propre_large.py`, `reports/rapport-corpus-propre-large.md`, `reports/corpus-propre-large.json`, `data/corpus_propre_large/` (et `work/corpus-propre-large/` si cache).

LIVRABLE : outil + test(s) verts + fiche (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspecting existing corpus tools and local data sources

- **bash** `{"command": "ls -la tools/corpus_propre.py tools/dedup_blocs.py tools/nettoyer_corpus.py tools/verifie_contamination.py tools/vdc.py 2>&1; echo ---; ls -la data/ | head -40; echo ---; ls -la data/corpus_propre/ 2>&1 | head -20; echo ---; ls -la data/wiki_fr/propre/ 2>&1 | head -20", "description": " … [36 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane  8990 31 oct 22:53 tools/corpus_propre.py
-rw-------. 1 stephane stephane 38680 18 nov 11:18 tools/dedup_blocs.py
-rw-r--r--. 1 stephane stephane  4922 19 nov 07:43 tools/nettoyer_corpus.py
-rw-r--r--. 1 stephane stephane  1145 28 oct 13:24 tools/vdc.py
-rw-r--r--. 1 stephane stephane  6117  1 nov 18:41 tools/verifie_contamination.py
---
total 961812
drwxr-xr-x. 1 stephane stephane      2784  1 déc 15:02 .
drwxr-xr-x. 1 stephane stephane       786 18 déc 12:50 ..
drwxr-xr-x. 1 stephane stephane       220 22 oct 22:05 adaptateurs
drwxr-xr-x. 1 stephane stephane        32 19 oct 14:30 alignement
-rw-r--r--. 1 stephane stephane  59784525 21 oct 01:02 composition-etats.npz
-rw-r--r--. 1 stephane stephane  30539912 21 oct 03:44 composition-verne-14b-etats.npz
-rw-r--r--. 1 stephane stephane  21144969 21 oct 01:38 composition-verne-7b-etats.npz
-rw-r--r--. 1 stephane stephane  12037642 21 oct 01:30 composition-verne-etats.npz
-rw-r--r--. 1 stephane stephane 151064111 21 oct 23:31 composition-verne-large-etats.npz
-rw-r--r--. 1 stephane stephane 147255554 21 oct 23:47 composition-verne-plan-etats.npz
-rw-r--r--. 1 stephane stephane     97900 29 oct 14:19 co
… [3325 caractères tronqués]
  ```

- **bash** `{"command": "for f in tools/corpus_propre.py tools/dedup_blocs.py tools/nettoyer_corpus.py tools/verifie_contamination.py tools/vdc.py; do echo \"=== $f ===\"; grep -n 'def \\|add_argument\\|__main__' \"$f\" 2>/dev/null | head -40; done", "description": "Grep function and argument definitions in cor … [11 caractères tronqués]`

  ```
=== tools/corpus_propre.py ===
42:def hachages(data: bytes, fenetre: int) -> list[int]:
59:def couverture(hs: list[int], fenetre: int) -> list[bool]:
82:def deduit(data: bytes, fenetre: int, min_run: int = 64) -> tuple[bytes, dict]:
109:def decoupe(texte: bytes, chunk: int) -> list[bytes]:
113:def split(chunks: list[bytes], val_un_sur: int, test_un_sur: int):
125:def taux_contamination(train: bytes, val: bytes, fenetre: int = 128, pas: int = 64,
136:def plus_longue_repetition(train: bytes, val: bytes, essais: int = 40, graine: int = 0) -> int:
161:def main() -> int:
163:    ap.add_argument("--source", default="data/corpus_fr.txt")
164:    ap.add_argument("--sortie", default="data/corpus_propre")
165:    ap.add_argument("--manifeste", default="reports/corpus-propre.json")
166:    ap.add_argument("--fenetre", type=int, default=96)
167:    ap.add_argument("--chunk", type=int, default=8192)
168:    ap.add_argument("--val", type=int, default=20)
169:    ap.add_argument("--test", type=int, default=20)
170:    ap.add_argument("--verif-max", type=int, default=None,
220:if __name__ == "__main__":
=== tools/dedup_blocs.py ===
119:    def __init__(self, nom: str, message: str):
126:def normal
… [3864 caractères tronqués]
  ```

- **bash** `{"command": "ls -la reports/rapport-n2-porte-propre-142m.md 2>&1; echo ---; grep -n \"levier\\|corpus propre\\|3,24\\|§ 5\\|## 5\" reports/rapport-n2-porte-propre-142m.md | head -20; echo ---; ls -la data/corpus_fr_litterature.txt data/wiki_fr/propre/train.txt data/corpus_fr.txt 2>&1; echo ---; ls t … [117 caractères tronqués]`

  ```
-rw-------. 1 stephane stephane 10471 15 déc 11:05 reports/rapport-n2-porte-propre-142m.md
---
23:> **confondus** ; `corpus_propre` est **3,24 Mo** (8 000 pas = 33 Mo vus ≈ 10 époques) ; le seuil
84:sortent **code 0**, sans anomalie. Le corpus propre est intact (sha256 val `d9ffb0bb…`, test
102:## 5. Ce que ça change
108:   levier suivant nommé est un **corpus propre plus large** (3,24 Mo ≈ 10 époques) — pas plus de
121:4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : la val est
157:- **Prochain levier nommé** : corpus propre plus large ; la porte reste ouverte à **0,1835**.
---
-rw-r--r--. 1 stephane stephane  17031747 17 oct 18:26 data/corpus_fr_litterature.txt
-rw-r--r--. 1 stephane stephane   4633889 17 oct 15:01 data/corpus_fr.txt
-rw-r--r--. 1 stephane stephane 186089472  1 nov 11:54 data/wiki_fr/propre/train.txt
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
test_a62_flux_int6_graine.
… [935 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading corpus_propre.py and finding the canal generator

- **bash** `{"command": "sed -n '1,120p' tools/corpus_propre.py", "description": "Read first 120 lines of corpus_propre.py"}`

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
… [3225 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"\\.canal\" tools/*.py | head -30; echo ---; ls tools/ | grep -i \"canal\\|propre\" ; echo ---; cat reports/corpus-propre.json 2>/dev/null | head -60", "description": "Find canal generation tool and corpus_propre manifest"}`

  ```
tools/banc_perplexite_gold.py:32:from tools.canal_structure import canal as canal_de  # noqa: E402
tools/canal_structure.py:9:    python3 tools/canal_structure.py --entree data/wiki_fr/propre/train.txt --sortie data/wiki_fr/propre/train.canal
tools/distiller_budget.py:191:    canal_train = charger(a.canal) if a.canal else None
tools/distiller_budget.py:192:    canal_val = charger(a.canal_val) if a.canal_val else None
tools/entrainer_native.py:94:    canal_data = charger_canal(a.canal) if a.canal else None
tools/epingle_corpus.py:28:MOTIFS = ("*.txt", "*.canal")
tools/memoire_travail.py:199:        delta[0, :, a.canal] = a.gain * torch.tensor(v, device=dev)
tools/memoire_travail.py:202:            delta[0, :, a.canal + k] = a.gain * torch.tensor(decale, device=dev)
tools/memoire_travail.py:385:             "retard": k, "canal": a.canal, "gain": a.gain, "tampon": a.tampon,
tools/porte_n2.py:149:    """Le split test, sous les noms que le mètre attend (val.txt / val.canal)."""
tools/porte_n2.py:152:    for src, dst in (("test.txt", "val.txt"), ("test.canal", "val.canal")):
tools/porte_n2.py:174:    (d / "val.canal").write_bytes((RACINE / CORPUS / "val.canal").read_bytes())
tools/porte_
… [1580 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,140p' tools/verifie_contamination.py", "description": "Read verifie_contamination.py"}`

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
… [4830 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,125p' tools/nettoyer_corpus.py", "description": "Read nettoyer_corpus.py"}`

  ```
#!/usr/bin/env python3
"""nettoyer_corpus.py — le nettoyage du plein texte Wikipédia (balisage, titres, tables).

POURQUOI CE FICHIER EXISTE. Le 19/11, le val tiers (wikitext2) a montré que le corpus
v2 (6,90 Go, plein texte dédupliqué) perd 3,2 % face à v1 (1 Go propre) : v2 garde
`]]` 2 631 fois par 20 Mo (légendes, liens), des titres `==` isolés et des résidus
de tableaux. Le volume ne paie pas s'il est sale. Ce nettoyage est **en flux** (ligne
à ligne) : il tient en mémoire bornée, contrairement au `corpus_propre.py` des bancs.

Usage :
  python3 tools/nettoyer_corpus.py --entree data/wiki_mix_v2/train.txt \\
      --sortie work/clean/train.txt --json work/clean/nettoyage.json
  python3 tools/nettoyer_corpus.py --autotest
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

# Le balisage Wikipédia qui survit à l'extraction.
LIEN = re.compile(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]")     # [[cible|libellé]] → libellé
MODELE = re.compile(r"\{\{[^{}]*\}\}")                    # {{modèle}} (une passe)
TABLE = re.compile(r"\{\|.*?\|\}", re.S)                  # {| ... |} (tableaux)
REF = re.compile(r"<ref[^>]*>.*?</ref>", re.S)           
… [3676 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Reading canal_structure.py and the rest of corpus_propre.py

- **bash** `{"command": "sed -n '120,221p' tools/corpus_propre.py", "description": "Read remainder of corpus_propre.py"}`

  ```
else:
            train.append(c)
    return b"".join(train), b"".join(val), b"".join(test)


def taux_contamination(train: bytes, val: bytes, fenetre: int = 128, pas: int = 64,
                       maxi: int | None = None) -> dict:
    n = len(val) - fenetre - 1
    positions = list(range(0, max(0, n), pas))
    if maxi:
        positions = positions[:maxi]
    touchees = sum(1 for j in positions if val[j:j + fenetre + 1] in train)
    return {"fenetres": len(positions), "contaminees": touchees,
            "taux": round(touchees / max(1, len(positions)), 4)}


def plus_longue_repetition(train: bytes, val: bytes, essais: int = 40, graine: int = 0) -> int:
    """Plus longue extension d'une fenêtre de validation retrouvée dans l'entraînement."""
    import random
    rng = random.Random(graine)
    n = len(val) - 129
    if n <= 0:
        return 0
    pire = 0
    for _ in range(essais):
        j = rng.randrange(0, n)
        w = val[j:j + 129]
        p = train.find(w)
        if p < 0:
            continue
        g = 0
        while j - g > 0 and p - g > 0 and val[j - g - 1] == train[p - g - 1]:
            g += 1
        d = 0
        while (j + 129 + d < len(val) and p + 1
… [3287 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/canal_structure.py", "description": "Read canal_structure.py start"}`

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

- **bash** `{"command": "git status --short | head -20; echo ---; ls -la data/corpus_litt_propre/ data/corpus_propre_large work/corpus-propre-large 2>&1; echo ---; head -c 400 data/corpus_fr_litterature.txt; echo; echo ---; head -c 300 data/corpus_fr.txt; echo; echo ---; head -c 300 data/corpus_fr_litterature.t … [73 caractères tronqués]`

  ```
M journal/sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md
 M journal/sessions/MANIFEST.md
?? journal/sessions/29e7ccdd-8f25-4ccd-8dde-663579064504/digest.md
?? journal/sessions/341a4f95-b88c-4a2a-9913-cca324a3d27b/
?? journal/sessions/d330a428-21cc-4b69-90f9-c4c9ee34e9fd/digest.md
?? reports/a62-latence.json
?? reports/r31-jeux.json
?? reports/rapport-a6.2-latence.md
?? reports/rapport-n4-17-multiseed.md
?? reports/rapport-r31-jeux.md
?? reports/resultats-n4-17-multiseed.json
?? tools/a62_latence.py
?? tools/n4_16_multiseed.py
?? tools/r31_jeux.py
?? tools/tests/test_a62_latence.py
?? tools/tests/test_n4_16_multiseed.py
?? tools/tests/test_r31_jeux.py
---
ls: cannot access 'data/corpus_propre_large': No such file or directory
ls: cannot access 'work/corpus-propre-large': No such file or directory
data/corpus_litt_propre/:
total 16624
drwxr-xr-x. 1 stephane stephane       48 31 oct 22:24 .
drwxr-xr-x. 1 stephane stephane     2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane   843776 31 oct 22:24 test.txt
-rw-r--r--. 1 stephane stephane 15332926 31 oct 22:24 train.txt
-rw-r--r--. 1 stephane stephane   843776 31 oct 22:24 val.txt
---
Au lecteur

  Cette version électronique
… [650 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"canal_structure\\|canal\" tools/corpus_propre.py tools/eval_n2_propre.py tools/porte_n2.py | head -30; echo ---; grep -n \"def \\|add_argument\" tools/canal_structure.py | head -30", "description": "Find how canal is produced and used"}`

  ```
tools/porte_n2.py:72:N_LOTS, FENETRES = 8, 16       # ce que fait evalue_canal.ppl
tools/porte_n2.py:82:    "Le mètre est CUDA-only (evalue_canal.fenetres fait .cuda()) : sans GPU, la porte sort 2.",
tools/porte_n2.py:149:    """Le split test, sous les noms que le mètre attend (val.txt / val.canal)."""
tools/porte_n2.py:152:    for src, dst in (("test.txt", "val.txt"), ("test.canal", "val.canal")):
tools/porte_n2.py:158:    """Les mêmes octets de validation permutés (graine fixe), le canal inchangé.
tools/porte_n2.py:174:    (d / "val.canal").write_bytes((RACINE / CORPUS / "val.canal").read_bytes())
tools/porte_n2.py:215:    val_pt, canal_pt = RACINE / CORPUS / "val.txt", RACINE / CORPUS / "val.canal"
tools/porte_n2.py:216:    test_pt, test_canal = RACINE / CORPUS / "test.txt", RACINE / CORPUS / "test.canal"
tools/porte_n2.py:217:    for p in (val_pt, canal_pt, test_pt, test_canal):
tools/porte_n2.py:256:        print(f"  mètre        : {METER} --rope ({N_LOTS} lots × {FENETRES} fenêtres, canal fourni)")
tools/porte_n2.py:274:                  f"   ({durees['permute']:.1f} s, graine {PERM_GRAINE}, même canal)")
tools/porte_n2.py:436:                      "n_lots": N_LOTS, "fenetres
… [308 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking corpus_litt_propre origin and dedup_blocs bounded mode

- **bash** `{"command": "grep -rln \"corpus_litt_propre\\|corpus_propre\" reports/*.json reports/*.md tools/*.py 2>/dev/null | head -20; echo ---; ls reports/ | grep -i \"litt\\|propre\\|dedup\" | head -20", "description": "Find reports and tools referencing corpus_litt_propre"}`

  ```
reports/inventaire-donnees-entrainement.json
reports/n1-neural-naturel-10x.json
reports/n1-neural-naturel.json
reports/n2-200k.json
reports/n2-fenetre.json
reports/n2-porte-propre-142m.json
reports/n2-porte-propre.json
reports/n2-production-fenetre.json
reports/n2-r12-2048.json
reports/palier1-critere-v4-confirmation.json
reports/palier1-critere-v4.json
reports/pensee-etat-n2.json
reports/pensee-etat-r.json
reports/porte-n2.json
reports/porte-n2-repin.json
reports/rapport-coordination-n2.json
reports/rapport-coordination-n2-v2.json
reports/recensement-francais.json
reports/verification-croisee.json
reports/inventaire-donnees-entrainement.md
---
analyse-litteraire.json
contamination-7b-litteral.json
corpus-litt-propre.json
corpus-multi-propre.json
corpus-propre.json
corpus-repo-propre.json
corpus-wiki-big-propre.json
corpus-wiki-en-propre.json
corpus-wiki-propre.json
dedup-blocs-7.5go.json
dedup-lignes-7.5go.json
n2-porte-propre-142m.json
n2-porte-propre.json
n2-propre.json
rapport-dedup-blocs.md
rapport-dedup-lignes.md
rapport-n2-porte-propre-142m.md
rapport-n2-porte-propre.md
rapport-n2-propre.md
recherche-banc-dedup.json
  ```

- **bash** `{"command": "sed -n '1,118p' tools/dedup_blocs.py", "description": "Read dedup_blocs header docstring"}`

  ```
#!/usr/bin/env python3
"""dedup_blocs.py — dédoublonner du texte par blocs, à mémoire bornée.

POURQUOI. `tools/corpus_propre.py` garde **tous** les shingles en mémoire (≈ 80 Go par Go
de texte, cf. `reports/rapport-n2-corpus-1go.md`) : dédupliquer les 7,50 Go de
`data/corpus_wiki_fr_texte/train.txt` demanderait ≈ 600 Go de RAM pour 125 Go installés.
Ici, la mémoire est **bornée par construction** : on lit le fichier en blocs, on décide
bloc par bloc, et le jeu des shingles « déjà vus » est **échantillonné** à un taux dérivé
du budget (`--memoire-mo`).

MÉTHODE.

1. **Découpe.** Blocs de `--bloc-mo` Mio, coupés au dernier saut de ligne (aucune ligne
   n'est coupée), plus une marge de contexte **après** le bloc (2 % du bloc, au plus
   1 Mio, ou `--recouvrement-mo`) : elle sert à terminer les fenêtres qui commencent dans
   les derniers octets du bloc. Le **cœur** est ce qui sera écrit.
2. **Normalisation.** Minuscules ASCII (`bytes.lower`) et espaces horizontaux réduits
   (`[ \\t\\r\\f\\v]+` → un espace). Les **sauts de ligne sont conservés** : c'est ce qui
   permet l'ancrage ci-dessous.
3. **Ancrage des shingles (le point clé).** Un shingle est une fenêtre de `--shingle`
   oct
… [5148 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '215,330p' tools/dedup_blocs.py", "description": "Read dedup_blocs execute start"}`

  ```
def execute(a, rapport: dict) -> None:
    t0 = time.perf_counter()
    entree = pathlib.Path(a.entree).resolve()
    sortie = pathlib.Path(a.sortie).resolve()

    if not entree.is_file():
        raise ErreurNommee("entree_invalide", f"{entree} n'est pas un fichier lisible")
    if entree == sortie:
        raise ErreurNommee("sortie_invalide", "l'entrée et la sortie sont le même fichier")
    if est_sous(sortie, RACINE / "data"):
        raise ErreurNommee("sortie_interdite", f"{sortie} est sous data/ (lecture seule)")
    if sortie.parent.exists() and not sortie.parent.is_dir():
        raise ErreurNommee("sortie_invalide", f"{sortie.parent} n'est pas un répertoire")
    sortie.parent.mkdir(parents=True, exist_ok=True)

    taille = entree.stat().st_size
    bloc_o = max(int(a.bloc_mo * MIB), a.shingle * LONGUEUR_MIN_BLOC, 4096)
    if a.recouvrement_mo is None:
        rec_o = max(a.shingle, min(MIB, int(0.02 * bloc_o)))
        rec_origine = "2 % du bloc, plafonné à 1 Mio"
    else:
        rec_o = max(a.shingle, int(a.recouvrement_mo * MIB))
        rec_origine = "--recouvrement-mo"

    budget_o = int(a.memoire_mo * MIB)
    cal = cout_entree()
    besoin_bloc = FACTEUR_BLO
… [3161 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/eval_n2_propre.py; echo ===; sed -n '100,160p' reports/rapport-n2-porte-propre-142m.md", "description": "Read eval_n2_propre and N2 report section 5"}`

  ```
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
                      sur un texte propre.

Usage :
  PYTHONPATH=. ~/gpu-env/bin/python tools/eval_n2_pr
… [5654 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting corpus manifests and contamination helpers

- **bash** `{"command": "cat reports/corpus-litt-propre.json 2>/dev/null | head -80; echo ===; cat reports/corpus-wiki-prepro.json 2>/dev/null | head -60", "description": "Read corpus_litt_propre and wiki propre manifests"}`

  ```
{
 "source": "data/corpus_fr_litterature.txt",
 "source_octets": 17031747,
 "source_sha256": "392f6c6274daaedfcb2957aa92b489cd28de6fcd7e92c7ae9eb4d8f14e9ed2df",
 "methode": {
  "deduplication": "shingles de Rabin-Karp (base 257, mod 2^61−1), première occurrence gardée, runs gardés ≥ 64 octets, joints par \\n",
  "fenetre_shingle": 96,
  "chunk_octets": 8192,
  "split": "un chunk sur 20 en validation, le suivant sur 20 en test"
 },
 "propre_octets": 17020478,
 "deduplication": {
  "retires": 11337,
  "runs": 69,
  "plus_long_run": 1816753,
  "retires_pct": 0.07
 },
 "train_octets": 15332926,
 "val_octets": 843776,
 "test_octets": 843776,
 "chunks": {
  "train": -1685474,
  "val": 843776,
  "test": 843776
 },
 "sha256": {
  "train": "739111aa83251c0bcf528f110651b04422d2f56c5da552115e4ae55933619a9a",
  "val": "9767655b28ce442db8377c8b02a18df2a659bb4fa99923400443e6f9fde5e6f2",
  "test": "67229c86b6e8333aafc2f14f88febf14a9b8edd38be439de1e292b261f4ffffc"
 },
 "contamination": {
  "validation": {
   "fenetres": 3000,
   "contaminees": 0,
   "taux": 0.0
  },
  "test": {
   "fenetres": 3000,
   "contaminees": 0,
   "taux": 0.0
  }
 },
 "plus_longue_repetition_val_train": 0,
 "licence": "cor
… [145 caractères tronqués]
  ```

- **bash** `{"command": "grep -rln \"exclu\\|contamin\" tools/*.py | head -20; echo ---; grep -rn \"corpus_litt_propre\" tools/*.py reports/*.md | head -20; echo ---; grep -rn \"wiki_fr/propre\" tools/*.py tools/*.sh | head -20", "description": "Search for contamination exclusion tooling and corpus origins"}`

  ```
tools/a62_routage_appris.py
tools/aligneur_litteraire.py
tools/bloc_linguistique.py
tools/bpb_natif.py
tools/calibration_v14.py
tools/catalogue_corpus.py
tools/compare_logits.py
tools/compteur_flux_hc.py
tools/corpus_commun.py
tools/corpus_eurlex.py
tools/corpus_pidgin_bible.py
tools/corpus_pidgin.py
tools/corpus_propre.py
tools/corpus_wikipedia_texte.py
tools/dhatu_v14_fr.py
tools/drave.py
tools/engram_reference.py
tools/entrainer_moteur.py
tools/essai_decharge.py
tools/eval_n2_budget.py
---
tools/eval_n2_propre.py:125:    litt_propre = charger_bytes(RACINE / "data/corpus_litt_propre/val.txt")
tools/n1_neural_naturel.py:21:  - data/corpus_litt_propre/{train,val,test}.txt (littérature propre, split par fichier)
tools/n1_neural_naturel.py:641:    p_val = _lire_paragraphes(RACINE / "data/corpus_litt_propre/val.txt")
tools/n1_neural_naturel.py:642:    p_test = _lire_paragraphes(RACINE / "data/corpus_litt_propre/test.txt")
tools/n1_neural_naturel.py:650:        RACINE / "data/corpus_litt_propre/val.txt", "val", ctx, rng, paras=p_val,
tools/n1_neural_naturel.py:653:        RACINE / "data/corpus_litt_propre/test.txt", "test", ctx, rng, paras=p_test,
tools/n1_neural_naturel.py:658:       
… [1536 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,140p' reports/rapport-dedup-blocs.md", "description": "Read dedup_blocs report summary"}`

  ```
# N — dédoublonner 7,50 Go par blocs : 954 Mio de RSS, 0 bloc écarté, 5,2 % de shingles déjà vus

> **Ligne de roadmap** : N (le palier 1, « la donnée d'abord ») · **Date** : 2026-11-18 ·
> **Verdict** : [`tools/dedup_blocs.py`](../tools/dedup_blocs.py) passe les **7 504 078 589
> octets** de `data/corpus_wiki_fr_texte/train.txt` en **7 min 11 s**, avec **954,3 Mio de RSS
> max** pour un budget de **2 048 Mio** (marge 1 094 Mio), et écrit **7 504 078 589 octets** :
> **112 blocs sur 112 gardés, aucun écarté**. La duplication n'est pourtant pas nulle —
> **4,18 %** des shingles échantillonnés étaient déjà vus avant leur bloc, **5,17 %** en
> comptant les répétitions internes au bloc — mais elle est **courte et diffuse** : 54,0 % des
> lignes sont des répétitions exactes, pour **8,28 % des octets**, surtout des lignes vides et
> du boilerplate. Aucun bloc de 64 Mio n'atteint le seuil de 80 % (le plus chargé est à
> **48,9 %**). Le dédoublonnage **par blocs ne ferme donc pas l'écart du palier 1** : il le
> **chiffre**, et montre que la masse retirable est **par ligne**, pas par bloc.

Aucun fichier de `data/` n'a été modifié ; la sortie est dans `work/dedup/` (ignoré par git).
Aucun a
… [7282 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\nfor p in ['data/corpus_litt_propre/train.txt','data/wiki_fr/propre/train.txt','data/corpus_propre/val.txt','data/corpus_propre/test.txt','data/corpus_propre/train.txt']:\n    b=pathlib.Path(p).read_bytes()\n    nl=b.count(b'\\n')\n    print(p, len(b),  … [142 caractères tronqués]`

  ```
data/corpus_litt_propre/train.txt 15332926 lignes 315528 maxlen 135 repr b'Au lecteur\n\n  Cette version \xc3\xa9lectronique reproduit dans son int\xc3\xa9gralit\xc3\xa9\n  la version originale.\n\n'
data/wiki_fr/propre/train.txt 186089472 lignes 440708 maxlen 4065 repr b'Antoine Meillet\n\nAntoine Meillet, n\xc3\xa9 le  \xc3\xa0 Moulins (Allier) et mort le  \xc3\xa0 Ch\xc3\xa2teaumeillant (Cher)'
data/corpus_propre/val.txt 180224 lignes 1966 maxlen 557 repr b", la lecture n'en transf\xc3\xa8re que 0,638, et l'\xc3\xa9cart ne se r\xc3\xa9duit ni par plus\nde langues, ni par nor"
data/corpus_propre/test.txt 180224 lignes 1973 maxlen 938 repr b'guistique \xc2\xbb. Ce niveau existe, il est\nmesurable, il tient en 157 canaux sur 896, et il est nettemen'
data/corpus_propre/train.txt 3244858 lignes 36291 maxlen 1114 repr b"L'architecture du cerveau \xe2\x80\x94 et ce qui manque \xc3\xa0 Drave pour la porter\n9 octobre 2026. docs/biologie"
  ```

### 🤖 Assistant

⏵ Testing contamination of candidate sources against reference val/test

- **bash** `{"command": "ls -la data/wiki_fr/ | head -20; echo ---; find data/wiki_fr -maxdepth 2 -name \"*.json\" -o -maxdepth 2 -name \"*manifest*\" | head; echo ---; grep -rn \"wiki_fr/propre\\|wiki_fr/prepro\" reports/*.json reports/*.md tools/*.py | head -20", "description": "Inspect wiki_fr propre origin  … [15 caractères tronqués]`

  ```
total 231928
drwxr-xr-x. 1 stephane stephane        36  1 nov 11:54 .
drwxr-xr-x. 1 stephane stephane      2784  1 déc 15:02 ..
-rw-r--r--. 1 stephane stephane 237491315  1 nov 11:41 articles.txt
drwxr-xr-x. 1 stephane stephane       160  1 nov 18:42 propre
---
---
reports/corpus-epingle-wikifr.json:5: "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/wiki_fr/propre",
reports/n2-200k.json:44:  "val": "data/wiki_fr/propre",
reports/n2-200k.json:53:  "val": "data/wiki_fr/propre",
reports/n2-capacite-fenetre.json:4:  "val": "data/wiki_fr/propre",
reports/n2-capacite-fenetre.json:12:  "val": "data/wiki_fr/propre",
reports/n2-capacite-fenetre.json:20:  "val": "data/wiki_fr/propre",
reports/n2-capacite-fenetre.json:28:  "val": "data/wiki_fr/propre",
reports/n2-distillation-native.json:15:  "corpus": "data/wiki_fr/propre/train.txt"
reports/n2-distillation-native.json:30:  "corpus": "data/wiki_fr/propre/train.txt"
reports/n2-distillation-native.json:34:  "val": "data/wiki_fr/propre",
reports/n2-distillation-native.json:42:  "val": "data/wiki_fr/propre",
reports/n2-distillation-native.json:50:  "val": "data/wiki_fr/propre",
reports/n2-distillation-native.json:60:  "budget": "8
… [559 caractères tronqués]
  ```

- **bash** `{"command": "time python3 tools/verifie_contamination.py --train data/corpus_litt_propre/train.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 2>&1 | tail -40", "description": "Check literature train contamination vs corpus_propre val/t … [5 caractères tronqués]`

  ```
{
 "train": "data/corpus_litt_propre/train.txt",
 "doublons_entre_splits": {
  "train_troncons": 166853,
  "par_split": {}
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
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
[stderr]

real	0m19,085s
user	0m19,045s
sys	0m0,040s
  ```

- **bash** `{"command": "time python3 tools/verifie_contamination.py --train data/corpus_propre/train.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 2>&1 | tail -40", "description": "Baseline contamination check on existing corpus_propre train"}`

  ```
{
 "train": "data/corpus_propre/train.txt",
 "doublons_entre_splits": {
  "train_troncons": 29371,
  "par_split": {}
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
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
[stderr]

real	0m3,488s
user	0m3,458s
sys	0m0,015s
  ```

- **bash** `{"command": "head -n 1500 data/wiki_fr/propre/train.txt | wc -c; echo ---; python3 - <<'EOF'\nimport pathlib, hashlib\np=pathlib.Path('data/wiki_fr/propre/train.txt')\n# sample first 20 MiB to temp under work/corpus-propre-large? create work dir\nw=pathlib.Path('work/corpus-propre-large'); w.mkdir(p … [292 caractères tronqués]`

  ```
721803
---
20971091
  ```

### 🤖 Assistant

⏵ Sampling spread wiki slice and testing contamination + canal classes

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\np=pathlib.Path('data/wiki_fr/propre/train.txt')\nsize=p.stat().st_size\nn=12; chunk=2*1024*1024\n# 12 evenly spaced 2 MiB blocks cut at line boundaries\nimport math\noffs=[(i*(size-chunk))//(n-1) for i in range(n)]\nw=pathlib.Path('work/corpus-propre-l … [530 caractères tronqués]`

  ```
work/corpus-propre-large/wiki_spread_24m.txt 25154584
-rw-r--r--. 1 stephane stephane 25154584 18 déc 19:20 work/corpus-propre-large/wiki_spread_24m.txt
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, collections\nb=pathlib.Path('data/corpus_propre/train.canal').read_bytes()\nprint('taille', len(b), 'hist', collections.Counter(b))\nt=pathlib.Path('data/corpus_propre/train.txt').read_bytes()\nprint('txt len', len(t))\nfor i in range(10):\n    print(i … [106 caractères tronqués]`

  ```
taille 3244858 hist Counter({0: 1839854, 1: 607803, 2: 557770, 3: 124772, 4: 114659})
txt len 3244858
0 b"L'architecture du cerveau \xe2\x80\x94 et ce qui " 01010101010101010101010101010201010200000000000000020000000201010201010201010102
1 b"'architecture du cerveau \xe2\x80\x94 et ce qui m" 01010101010101010101010101020101020000000000000002000000020101020101020101010200
2 b'architecture du cerveau \xe2\x80\x94 et ce qui ma' 01010101010101010101010102010102000000000000000200000002010102010102010101020000
3 b'rchitecture du cerveau \xe2\x80\x94 et ce qui man' 01010101010101010101010201010200000000000000020000000201010201010201010102000000
4 b'chitecture du cerveau \xe2\x80\x94 et ce qui manq' 01010101010101010101020101020000000000000002000000020101020101020101010200000000
5 b'hitecture du cerveau \xe2\x80\x94 et ce qui manqu' 01010101010101010102010102000000000000000200000002010102010102010101020000000000
6 b'itecture du cerveau \xe2\x80\x94 et ce qui manque' 01010101010101010201010200000000000000020000000201010201010201010102000000000000
7 b'tecture du cerveau \xe2\x80\x94 et ce qui manque ' 01010101010101020101020000000000000002000000020101020101020101010200000000000002
8 b'ecture
… [270 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, time, sys\nsys.path.insert(0,'tools')\nimport canal_structure\nb=pathlib.Path('data/wiki_fr/propre/train.txt').read_bytes()[:1024*1024]\nt=b[:b.rfind(b'\\n')+1].decode('utf-8','surrogateescape')\nt0=time.perf_counter()\nc=canal_structure.canal(t)\nt1=t … [285 caractères tronqués]`

  ```
1013813 1047971 canal 0.94 s front 0.09 s
hist Counter({0: 626796, 1: 211591, 2: 161517, 3: 27861, 4: 12447, 5: 7759})
  ```

- **bash** `{"command": "grep -rn \"frontieres\\|canal_structure\" reports/*.json reports/*.md tools/*.sh 2>/dev/null | head -20; echo ---; grep -rn \"train.canal\\|val.canal\\|test.canal\" reports/corpus-propre.json reports/n2-porte-propre-142m.json 2>/dev/null | head -20", "description": "Find how corpus_prop … [26 caractères tronqués]`

  ```
reports/passe-honnetete.json:108:   "fichier": "reports/rapport-frontieres-integrees.md",
reports/passe-honnetete.json:379:     "fichier": "reports/rapport-frontieres-phrase.md",
reports/pensee-fiabilite-produit.json:160:   "frontieres_phrase": {
reports/pensee-frontieres-integrees.json:7:  "frontieres_fausses": "32/40",
reports/pensee-frontieres-integrees.json:17:  "frontieres_fausses": "0/40",
reports/pensee-frontieres-phrase.json:2: "schema": "pensee-frontieres-phrase/v1",
reports/pensee-frontieres-phrase.json:20:  "frontieres": "40/40 textes exacts après patch (2/40 avant), 32/40 frontières fausses avant, 0 après",
reports/pensee-frontieres-phrase.json:4880:  "a_frontieres": {
reports/INDEX.md:313:| [rapport-frontieres-integrees.md](rapport-frontieres-integrees.md) | B13 — les frontières de phrase : 32/40 textes faux → 0, et le gold ne bouge pas |
reports/INDEX.md:314:| [rapport-frontieres-phrase.md](rapport-frontieres-phrase.md) | Frontières de phrase — P0-4 du bloc linguistique |
reports/rapport-coordination-n2.md:392:  (`tools/canal_structure.py`) et le fournir, ou passer par un mètre dédié.
reports/rapport-frontieres-integrees.md:15:> `_phrases`), fiche A28 [`rapport-fronti
… [1062 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Verifying contamination of the spread wiki sample

- **bash** `{"command": "time python3 tools/verifie_contamination.py --train work/corpus-propre-large/wiki_spread_24m.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 2>&1 | tail -40", "description": "Check wiki sample contamination vs corpus_propre … [11 caractères tronqués]`

  ```
{
 "train": "work/corpus-propre-large/wiki_spread_24m.txt",
 "doublons_entre_splits": {
  "train_troncons": 18060,
  "par_split": {}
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
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
[stderr]

real	0m35,208s
user	0m35,192s
sys	0m0,016s
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib,re\nb=pathlib.Path('work/corpus-propre-large/wiki_spread_24m.txt').read_bytes()\nprint('bytes',len(b),'lines',b.count(b'\\n'),'vides',b.count(b'\\n\\n'))\nfor pat in [b'[[', b']]', b'{{', b'}}', b'==', b'<ref', b\"'''\", b'{|']:\n    print(pat, b.count( … [334 caractères tronqués]`

  ```
bytes 25154584 lines 59549 vides 26362
b'[[' 12
b']]' 11
b'{{' 51
b'}}' 44
b'==' 8
b'<ref' 29
b"'''" 19
b'{|' 8
lignes>=64 18061 uniques 18061 dup 0 top [(b"Antoine Meillet, n\xc3\xa9 le  \xc3\xa0 Moulins (Allier) et mort le  \xc3\xa0 Ch\xc3\xa2teaumeillant (Cher), est un philologue fran\xc3\xa7ais, le principal linguiste fran\xc3\xa7ais des premi\xc3\xa8res d\xc3\xa9cennies du . Biographie Enfance et formation Paul Jules Antoine Meillet est d'origine bourbonnaiseSa famille paternelle est une famille de notables de Saint-D\xc3\xa9sir\xc3\xa9, commune de l'Allier limitrophe du Cher ; la famille de sa m\xc3\xa8re, Louise Poirier, qu'il perd \xc3\xa0 l'\xc3\xa2ge de 11 ans, est de Moulins., fils d'un notaire de Ch\xc3\xa2teaumeillant (Cher). Il na\xc3\xaet \xc3\xa0 Moulins le Son acte de naissance pr\xc3\xa9cise qu'il est \xc2\xab n\xc3\xa9 le 11 novembre courant [1866] \xc3\xa0 quatre heures et demie du matin, au domicile de Monsieur Poirier ayeul maternel situ\xc3\xa9 en cette ville rue de Bourgogne \xc2\xbb. Acte de naissance.Encyclop\xc3\xa6dia Britannica.N\xc3\xa9crologie par Alfred Merlin dans les Comptes rendus des s\xc3\xa9ances de l'Acad\xc3\xa9mie des Inscriptions et Belles-
… [1460 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/tests/test_adaptateur_v14_mots.py 2>/dev/null || ls tools/tests | tail -30", "description": "Look at an existing light test style"}`

  ```
#!/usr/bin/env python3
"""test_adaptateur_v14_mots.py — tests de l'adaptateur fins-de-mots natif → 14 degrés.

Couvre : spans en octets (UTF-8 multi-octets), texte vide/mélangé, règle SEPARATEURS,
alignement/désalignement, refus nommé DECOMPOSEUR_ABSENT (fonction + CLI), états natifs
aux fins de mots, déterminisme, projection lexicale V14 et JSON strict.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.adaptateur_v14_mots import (  # noqa: E402
    ATOMES, MARQUEURS, SEPARATEURS, RefusAdaptateur, aligner_tokens, charger_articles_dudh,
    charger_decomposeur, charger_lexique, charger_natif, etats_fins_de_mots,
    mesurer_article, metriques_alignement, spans_mots, tokens_separateurs,
)

DRVM = RACINE / "work/n2ac/mix1024-60k.drvm"
META = RACINE / "reports/lexique-v14-30k.meta.json"
DECOMPOSEUR_OK = (
    (RACINE.parent / "Panini-Research" / "src").exists()
    or (RACINE.parent / "Panini" / "research" / "src").exists()
)


class TestTokenisation(unittes
… [2135 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Checking how eval_n2_propre uses literature as a probe

- **bash** `{"command": "sed -n '100,190p' tools/eval_n2_propre.py", "description": "Read eval_n2_propre OOD probe definitions"}`

  ```
res[f"apres_{m.cfg.early_blocks[i] + 1}_blocs"] = round(math.exp(float(
                F.cross_entropy(e.reshape(-1, 256), y.reshape(-1)))), 4)
    ancien = m.cfg.thought_steps
    m.cfg.thought_steps = 0
    res["sans_pensee"] = round(ppl_sur_fenetres(m, x), 4)
    m.cfg.thought_steps = ancien
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("point")
    ap.add_argument("--chunk", type=int, default=8192)
    ap.add_argument("--corpus-dir", default="data/corpus_propre",
                    help="répertoire du corpus propre (train/val/test)")
    ap.add_argument("--longueurs", action="store_true")
    ap.add_argument("--decomposition", action="store_true")
    ap.add_argument("--sortie", default=None)
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()

    corpus = RACINE / a.corpus_dir
    val = charger_bytes(corpus / "val.txt")
    test = charger_bytes(corpus / "test.txt")
    lit = charger_bytes(RACINE / "data/corpus_fr_litterature.txt")
    litt_propre = charger_bytes(RACINE / "data/corpus_litt_propre/val.txt")
    ang = charger_bytes(RACINE / "data/corpus_en.txt")
    wt = charger_bytes(RACINE / "data/wikitext2_te
… [1608 caractères tronqués]
  ```

- **bash** `{"command": "head -n 60 reports/rapport-n2-diversite.md", "description": "Read diversity report for corpus choice context"}`

  ```
# N2.h2 — La diversité française : un modèle de français plutôt qu'un modèle du dépôt

> **Ligne de roadmap** : N2 · **Date** : 2026-11-01 · **Verdict** : entraîné **moitié dépôt,
> moitié littérature**, le même élève passe de **16,70** à **3,85** sur de la littérature
> jamais vue (**÷ 4,33**) et de **57,58** à **25,68** en anglais (**÷ 2,24**),
> pour **+0,17** de PPL en domaine (**3,0904 → 3,2625**).

## La question

Sur le mètre propre, l'élève de N2 vaut **3,0904** en domaine mais **16,70** sur de la
littérature française jamais vue — un **spécialiste du dépôt**. La question : la **diversité
française** répare-t-elle cela, et à quel prix en domaine ? C'est la question que la ligne R
(« le lecteur ») posera de toute façon : un lecteur qui ne sait lire que le dépôt n'est pas un
lecteur.

## Le dispositif

Même recette que [`n2-propre`](rapport-n2-propre.md), même budget (20 000 pas × 16 × 128 = 41 Mo
vus, lr 1e-4 puis 3e-5, trois graines), à un seul changement près : le corpus d'entraînement est
**moitié dépôt, moitié littérature**, entrelacé chunk par chunk (6,14 Mo, 50/50 exact).

- dépôt : `data/corpus_propre/train.txt` (3,24 Mo, dédupliqué, 0 % de fuite) ;
- littérature : `d
… [2091 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Benchmarking bounded contamination exclusion and checking wiki provenance

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib, time\nref = pathlib.Path('data/corpus_propre/val.txt').read_bytes()\nsrc = pathlib.Path('work/corpus-propre-large/wiki_spread_24m.txt').read_bytes()[:2*1024*1024]\nW=128\nt0=time.perf_counter()\nh=set()\n# hash all 128-byte windows of ref\nfor i in ran … [383 caractères tronqués]`

  ```
ref windows 180097 build 0.1 s scan 2MiB 1.11 s hits 0
  ```

- **bash** `{"command": "cat reports/corpus-epingle-wikifr.json | head -60; echo ---; sed -n '1,70p' tools/corpus_wikipedia_texte.py; echo ---; grep -rn \"wiki_fr/propre\\|wiki_fr_texte\\|wiki_big\" reports/rapport-*.md | head -20", "description": "Inspect wiki_fr propre provenance"}`

  ```
{
 "schema": "drave.corpus-epingle",
 "version": 1,
 "date": "2026-11-19T12:17:19",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/wiki_fr/propre",
 "note": "sha256 du train, du val et des canaux ; --verifie recalcule et compare l'empreinte de chaque fichier et l'empreinte du manifeste",
 "fichiers": {
  "dev.txt": {
   "sha256": "69f4285427dd576e96759cb8a66c610b078d9a9fffd0c204b55eb64d822ab1a9",
   "octets": 18604032,
   "lignes": 44316,
   "mtime": "2026-11-01T18:30:08"
  },
  "test.txt": {
   "sha256": "9423104631e4f318c222b26f93e216ea943d88b2c01410ac130f1a6210e69b1a",
   "octets": 10330245,
   "lignes": 24349,
   "mtime": "2026-11-01T11:54:17"
  },
  "train.txt": {
   "sha256": "29d1e432960bc6d477d0dd824e7d507f7565f85badc8e45612a4d2cdcfbbceb7",
   "octets": 186089472,
   "lignes": 440708,
   "mtime": "2026-11-01T11:54:17"
  },
  "val.txt": {
   "sha256": "fbddef918166f1d659b6647a8d45aa8e88528ee7808d388990a88bce52b22ef5",
   "octets": 10330112,
   "lignes": 24498,
   "mtime": "2026-11-01T11:54:17"
  },
  "test.canal": {
   "sha256": "a0b6aa9ba6469684212faaf3727c8ffa47b02bacc14925178701fa3d295f1808",
   "octets": 10330245,
   "lignes": 0,
   "mtime": "2026-11-01
… [6038 caractères tronqués]
  ```

- **bash** `{"command": "date; echo ---; python3 - <<'EOF'\nimport pathlib, collections\npaths=['data/corpus_propre/train.txt','data/corpus_litt_propre/train.txt','work/corpus-propre-large/wiki_spread_24m.txt']\nseen={}\ndups=0\nfor p in paths:\n    b=pathlib.Path(p).read_bytes()\n    for l in set(x for x in b. … [432 caractères tronqués]`

  ```
ven 18 déc 2026 19:22:46 EST
---
lignes uniques total 218477 collisions inter-sources 0
data/corpus_propre/train.txt lignes non vides 35753 blocs 8192 397
data/corpus_litt_propre/train.txt lignes non vides 249513 blocs 8192 1872
work/corpus-propre-large/wiki_spread_24m.txt lignes non vides 32858 blocs 8192 3071
  ```

- **bash** `{"command": "git status --short | head -30; echo ---; ls -la reports/corpus-propre-large.json reports/rapport-corpus-propre-large.md tools/corpus_propre_large.py 2>&1", "description": "Verify no accidental changes and target files absent"}`

  ```
?? tools/n4_diacritiques3.py
---
ls: cannot access 'reports/corpus-propre-large.json': No such file or directory
ls: cannot access 'reports/rapport-corpus-propre-large.md': No such file or directory
ls: cannot access 'tools/corpus_propre_large.py': No such file or directory
[exit code: 2]
  ```

### 🤖 Assistant

⏵ Verifying canal tool reproduces existing corpus_propre/train.canal

- **bash** `{"command": "python3 tools/canal_structure.py --entree data/corpus_propre/train.txt --sortie work/corpus-propre-large/test_canal_propre.canal >/dev/null && sha256sum data/corpus_propre/train.canal work/corpus-propre-large/test_canal_propre.canal; cmp data/corpus_propre/train.canal work/corpus-propre … [124 caractères tronqués]`

  ```
a7ecc8437af66ee904903df7d96c26ab137c17907affa449928f9b94bf241430  data/corpus_propre/train.canal
a7ecc8437af66ee904903df7d96c26ab137c17907affa449928f9b94bf241430  work/corpus-propre-large/test_canal_propre.canal
IDENTIQUE
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\nfor p in ['data/corpus_propre/train.txt','data/corpus_litt_propre/train.txt','data/wiki_fr/propre/train.txt']:\n    b=pathlib.Path(p).read_bytes()\n    print(p, len(b), 'fin', repr(b[-20:]))\nEOF", "description": "Check source file endings"}`

  ```
data/corpus_propre/train.txt 3244858 fin b' pair, 300 jetons th'
data/corpus_litt_propre/train.txt 15332926 fin b't ses enfants.\n\n\nFIN'
data/wiki_fr/propre/train.txt 186089472 fin b"lorsqu'il gagne la m"
  ```

### 🤖 Assistant

⏵ Writing bounded corpus builder script

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "content": "#!/usr/bin/env python3\n\"\"\"corpus_propre_large.py — assembler un corpus propre élargi, sans fuite dans la référence.\n\nPOURQUOI. `reports/rapport-n2-porte-propre-142m.md` § 5 nomme le levier … [19152 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Writing light tests for the builder and negative control

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py", "content": "#!/usr/bin/env python3\n\"\"\"test_corpus_propre_large.py — tests légers de l'assemblage sans fuite.\n\nCouvre : filtre en flux (fenêtre à cheval sur un saut de ligne, lignes propres  … [6238 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Running unit tests

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_corpus_propre_large.py 2>&1 | tail -30", "description": "Run new unit tests with pytest"}`

  ```
E           b'ligne 0029 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0176 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0113 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0165 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0086 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0181 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0136 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0049 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0127 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0155 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0087 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0050 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0025 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0168 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0072 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0035 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0019 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0014 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0040 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 0043 xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n'
E           b'ligne 
… [555 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Fixing the sampling test assertion

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py", "old_string": "            self.assertTrue(all(x.endswith(b\"\\n\") for x in l1))\n            self.assertEqual(set(l1), set(lignes))  # lignes entières seulement", "new_string": "            sel … [192 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Re-running unit tests

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_corpus_propre_large.py 2>&1 | tail -15; echo ---; python3 -m py_compile tools/corpus_propre_large.py tools/tests/test_corpus_propre_large.py && echo compile-ok", "description": "Run tests and compile check"}`

  ```
.....                                                                    [100%]
5 passed in 0.24s
---
compile-ok
  ```

### 🤖 Assistant

⏵ Building the enlarged clean corpus, canal, and manifest

- **bash** `{"command": "time python3 tools/corpus_propre_large.py --source data/corpus_propre/train.txt --source data/corpus_litt_propre/train.txt --source data/wiki_fr/propre/train.txt:10485760 --sortie data/corpus_propre_large/train.txt --canal --manifeste reports/corpus-propre-large.json --verification-json … [156 caractères tronqués]`

  ```
"sortie": "data/corpus_propre_large/train.txt",
 "octets": 29059552,
 "passages": 297736,
 "sha256": "474f7c2f99eaeb96fd2d57af70a3818b36f96ac8001c31bc41fed931e157cff2",
 "contamination": {
  "outil": "tools/verifie_contamination.py",
  "commande": "/usr/bin/python3 tools/verifie_contamination.py --train /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large/train.txt --val /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --test /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/corpus-propre-large/verification.json",
  "fenetre": 128,
  "pas": 64,
  "echantillon": 0,
  "val": {
   "fenetre": 128,
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "test": {
   "fenetre": 128,
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "doublons_lignes_entre_splits": {
   "train_troncons": 202789,
   "par_split": {
    "val.txt": {
     "
… [236 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecting the 13+6 line-level matches with reference val/test

- **bash** `{"command": "python3 - <<'EOF'\nimport pathlib\nval=pathlib.Path('data/corpus_propre/val.txt').read_bytes()\ntest=pathlib.Path('data/corpus_propre/test.txt').read_bytes()\nsrc=pathlib.Path('data/corpus_propre_large/train.txt').read_bytes()\ntr=pathlib.Path('data/corpus_propre/train.txt').read_bytes( … [673 caractères tronqués]`

  ```
=== val dans large 11 dans corpus_propre/train 11
77 ['data/corpus_propre/train.txt'] b'2. la sensibilit\xc3\xa9 au format \xe2\x80\x94 gpt-oss est entra\xc3\xaen\xc3\xa9 sur son propre format'
70 ['data/corpus_propre/train.txt'] b"20: \xc3\xa9chelle f32 \xc2\xb7 et le contrat d'activation (niveaux, seuil, top-k,"
92 ['data/corpus_propre/train.txt'] b"25c42c3 Deux silences de plus, relev\xc3\xa9s par l'audit : trace en inf\xc3\xa9rence, modes concurrents"
91 ['data/corpus_propre/train.txt'] b'4c15570 V4-Flash tourne en ENTIER \xc2\xb7 glossaire de r\xc3\xa9f\xc3\xa9rence \xc2\xb7 trois points doc corrig\xc3\xa9s'
81 ['data/corpus_propre/train.txt'] b'Engagement de fin : d\xc3\xa9p\xc3\xb4t vert (tests + portes), machine rendue, tout commit\xc3\xa9.'
86 ['data/corpus_propre/train.txt'] b"ae2e9ac P2/P3 : le harnais de comparaison \xc3\xa9tage par \xc3\xa9tage, et le bug qu'il a trouv\xc3\xa9"
73 ['data/corpus_propre/train.txt'] b'ae85043 DRVF v3 : \xe2\x88\x9266 % de trace au total, pour +0,074 % de perplexit\xc3\xa9'
75 ['data/corpus_propre/train.txt'] b'bit pr\xc3\xa8s, et le relais qui circule entre deux n\xc5\x93uds fait 142 ko par saut.'
76 ['data/corpus_propre/train.txt'] b'pri
… [1270 caractères tronqués]
  ```

- **bash** `{"command": "cat reports/corpus-propre-large.json | head -120", "description": "Inspect manifest first part"}`

  ```
{
 "schema": "corpus-propre-large/v1",
 "sortie": "data/corpus_propre_large/train.txt",
 "split": {
  "train": "data/corpus_propre_large/train.txt",
  "val": "data/corpus_propre/val.txt (référence, non copiée)",
  "test": "data/corpus_propre/test.txt (référence, non copiée)",
  "note": "val/test de référence inchangés ; seule la partition train est écrite"
 },
 "octets": 29059552,
 "sha256": "474f7c2f99eaeb96fd2d57af70a3818b36f96ac8001c31bc41fed931e157cff2",
 "passages": 297736,
 "unite_passage": "ligne non vide (texte hors séparateurs)",
 "lignes_vides": 77560,
 "sources": [
  {
   "chemin": "data/corpus_propre/train.txt",
   "sha256_source": "8a1856022ed5eb58e773652fb2fcba827cb9d30958a39c3f2cf05c69efb73a71",
   "octets_source": 3244858,
   "plafond_octets": null,
   "echantillonnage": "fichier entier",
   "blocs_echantillonnes": [
    {
     "offset": 0,
     "octets": 3244858
    }
   ],
   "sha256_retenu": "cdac1adab81b0ea7caa4d6ba689dfab0f26fcde32ac64a9dcebde09b77951043",
   "octets_retenus": 3244859,
   "passages": 35753,
   "lignes_vides": 539,
   "lignes_exclues": 0,
   "octets_exclus": 0,
   "fenetres_reference_detectees": 0,
   "octets_separateur_ajoute": 1
  },
  {
   "c
… [2948 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/verifie_contamination.py --train data/corpus_propre/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 2>&1 | tail -40", "description": "B … [53 caractères tronqués]`

  ```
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
   "trouvees": 0,
   "taux": 0.0
  }
 ]
}
  ```

- **bash** `{"command": "ls -la data/corpus_propre_large/; sha256sum data/corpus_propre_large/train.txt data/corpus_propre_large/train.canal; wc -c data/corpus_propre_large/train.txt data/corpus_propre_large/train.canal; python3 - <<'EOF'\nimport pathlib, collections\nc=pathlib.Path('data/corpus_propre_large/tr … [172 caractères tronqués]`

  ```
total 56760
drwxr-xr-x. 1 stephane stephane       40 18 déc 19:30 .
drwxr-xr-x. 1 stephane stephane     2822 18 déc 19:30 ..
-rw-r--r--. 1 stephane stephane 29059552 18 déc 19:30 train.canal
-rw-r--r--. 1 stephane stephane 29059552 18 déc 19:30 train.txt
474f7c2f99eaeb96fd2d57af70a3818b36f96ac8001c31bc41fed931e157cff2  data/corpus_propre_large/train.txt
56f3ba9a275f72a4ec98d0aa6d9b93a0e15a4093d1193da944267d6401a5e9e9  data/corpus_propre_large/train.canal
29059552 data/corpus_propre_large/train.txt
29059552 data/corpus_propre_large/train.canal
58119104 total
canal hist Counter({0: 16855749, 1: 6090943, 2: 4913346, 3: 858208, 4: 341306})
classes [0, 1, 2, 3, 4]
  ```

### 🤖 Assistant

⏵ Adding exact line-level exclusion to eliminate residual 13+6 matches

- **bash** `{"command": "grep -n \"def filtre_contamination\\|for cle in\\|ref_lignes\\|doublons\\|exclusion_contamination\\|contamination\" tools/corpus_propre_large.py | head -40", "description": "Locate script sections to edit"}`

  ```
20:- Vérification finale par l'outil existant `tools/verifie_contamination.py` (CLI, fenêtre 128,
93:def filtre_contamination(lignes, blobs: list[bytes], fenetre: int = FENETRE,
102:    for cle in ("fenetres_trouvees", "lignes_exclues", "octets_exclus"):
211:    sortie = b"".join(filtre_contamination(source.splitlines(keepends=True), [ref],
270:            for ligne in filtre_contamination(lignes, blobs, W, vus, stats):
332:    commande = [sys.executable, "tools/verifie_contamination.py",
352:            raise RuntimeError(f"contamination résiduelle {nom} : {r['trouvees']}/{r['fenetres']}")
381:        "exclusion_contamination": {
389:        "contamination": {
390:            "outil": "tools/verifie_contamination.py",
397:            "doublons_lignes_entre_splits": verif["doublons_entre_splits"],
404:            "contamination plus courte passe",
434:                      ("sortie", "octets", "passages", "sha256", "contamination")},
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "- Filtre en flux avec contexte des `fenetre - 1` derniers octets : une fenêtre coupée par un\n  saut de ligne ou par un bloc est vue ; toute ligne touchée par une fenêtre de référence est\n   … [586 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "def filtre_contamination(lignes, blobs: list[bytes], fenetre: int = FENETRE,\n                         vus: set[int] | None = None, stats: dict | None = None):\n    \"\"\"Générateur : rend le … [2288 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "    blobs = [val_b, test_b]\n    W = args.fenetre\n    vus, n_fenetres_ref = index_reference(blobs, W)", "new_string": "    blobs = [val_b, test_b]\n    W = args.fenetre\n    vus, n_fenetres_ … [148 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "            stats = {\"fenetres_trouvees\": 0, \"lignes_exclues\": 0, \"octets_exclus\": 0}", "new_string": "            stats = {\"fenetres_trouvees\": 0, \"lignes_exclues\": 0, \"octets_exc … [81 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "            for ligne in filtre_contamination(lignes, blobs, W, vus, stats):", "new_string": "            for ligne in filtre_contamination(lignes, blobs, W, vus, stats, ref_lignes):"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "                \"lignes_exclues\": stats[\"lignes_exclues\"],\n                \"octets_exclus\": stats[\"octets_exclus\"],\n                \"fenetres_reference_detectees\": stats[\"fenetre … [387 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **bash** `{"command": "sed -n '300,430p' tools/corpus_propre_large.py", "description": "Read script manifest and verification section"}`

  ```
f_out.write(b"\n")
                h_contrib.update(b"\n")
                h_sortie.update(b"\n")
                octets_contrib += 1
                octets_sortie += 1
                separateur = 1
            sources.append({
                "chemin": rel(chemin),
                "sha256_source": sha256_fichier(chemin),
                "octets_source": meta.get("octets_source", 0),
                "plafond_octets": cap,
                "echantillonnage": meta.get("echantillonnage"),
                "blocs_echantillonnes": meta.get("blocs", []),
                "sha256_retenu": h_contrib.hexdigest(),
                "octets_retenus": octets_contrib,
                "passages": passages_gardes,
                "lignes_vides": lignes_vides,
                "lignes_exclues": stats["lignes_exclues"],
                "octets_exclus": stats["octets_exclus"],
                "lignes_doublons_exactes": stats["lignes_doublons"],
                "octets_doublons_exactes": stats["octets_doublons"],
                "fenetres_reference_detectees": stats["fenetres_trouvees"],
                "octets_separateur_ajoute": separateur,
            })
    if tmp.stat().st_size != octets_sortie:
    
… [4877 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "    exclus_total = sum(s[\"lignes_exclues\"] for s in sources)\n    octets_exclus_total = sum(s[\"octets_exclus\"] for s in sources)\n    fenetres_detectees = sum(s[\"fenetres_reference_detec … [418 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "        if r[\"trouvees\"] != 0:\n            raise RuntimeError(f\"contamination résiduelle {nom} : {r['trouvees']}/{r['fenetres']}\")\n\n    controle = autocontrole(W)", "new_string": "     … [384 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py", "old_string": "        \"exclusion_contamination\": {\n            \"methode\": \"fenêtres exactes de 128 o (toutes positions) de val+test ; \"\n                       \"toute ligne touchée est retirée ; co … [1033 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py", "old_string": "    def test_controle_negatif_outil_existant(self):", "new_string": "    def test_ligne_courte_exacte_de_reference_exclue(self):\n        ref = b\"phrase de reference assez longue  … [573 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Running tests after adding line-level exclusion

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_corpus_propre_large.py 2>&1 | tail -15; python3 -m py_compile tools/corpus_propre_large.py && echo compile-ok", "description": "Run unit tests after line-level filter update"}`

  ```
......                                                                   [100%]
6 passed in 0.28s
compile-ok
  ```

### 🤖 Assistant

⏵ Rebuilding corpus with strict zero on both tool metrics

- **bash** `{"command": "time python3 tools/corpus_propre_large.py --source data/corpus_propre/train.txt --source data/corpus_litt_propre/train.txt --source data/wiki_fr/propre/train.txt:10485760 --sortie data/corpus_propre_large/train.txt --canal --manifeste reports/corpus-propre-large.json --verification-json … [163 caractères tronqués]`

  ```
{
 "sortie": "data/corpus_propre_large/train.txt",
 "octets": 29057860,
 "passages": 297715,
 "sha256": "45385a22f6da2000bb85b8233fc5af577594ceaba9c1c4abd348d75178121d51",
 "contamination": {
  "outil": "tools/verifie_contamination.py",
  "commande": "/usr/bin/python3 tools/verifie_contamination.py --train /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large/train.txt --val /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --test /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/val.txt --eval /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0 --sortie /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/corpus-propre-large/verification.json",
  "fenetre": 128,
  "pas": 64,
  "echantillon": 0,
  "val": {
   "fenetre": 128,
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "test": {
   "fenetre": 128,
   "fenetres": 2814,
   "contaminees": 0,
   "taux": 0.0
  },
  "doublons_lignes_entre_splits": {
   "train_troncons": 202768,
   "par_split": {
    "val.txt": {
   
… [229 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Verifying manifest, hashes, canal parity, and reference integrity

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib, hashlib\np=pathlib.Path('reports/corpus-propre-large.json')\nm=json.loads(p.read_text(), parse_constant=lambda s:(_ for _ in ()).throw(ValueError(s)))\nprint('CLES', list(m.keys()))\nprint('octets', m['octets'], 'passages', m['passages'], 'lignes … [1154 caractères tronqués]`

  ```
CLES ['schema', 'sortie', 'split', 'octets', 'sha256', 'passages', 'unite_passage', 'lignes_vides', 'sources', 'reference', 'exclusion_contamination', 'contamination', 'canal', 'controle_negatif', 'limites']
octets 29057860 passages 297715 lignes_vides 77560
sha 45385a22f6da2000bb85b8233fc5af577594ceaba9c1c4abd348d75178121d51
sources:
  data/corpus_propre/train.txt retenus 3243167 passages 35732 exclus 21 dont_doublons 21 fen 0
  data/corpus_litt_propre/train.txt retenus 15332927 passages 249513 exclus 0 dont_doublons 0 fen 0
  data/wiki_fr/propre/train.txt retenus 10481766 passages 12470 exclus 0 dont_doublons 0 fen 0
exclusion {'methode': 'fenêtres exactes de 128 o (toutes positions) de val+test ; toute ligne touchée est retirée ; toute ligne exacte ≥ 64 o (.strip()) de val+test est aussi retirée (unité de doublons_entre_splits) ; contexte fenetre-1 en flux', 'fenetres_reference': 360194, 'fenetres_detectees_dans_sources': 0, 'lignes_doublons_exactes_exclues': 21, 'octets_doublons_exactes_exclus': 1692, 'lignes_exclues': 21, 'octets_exclus': 1692}
contam val/test {'fenetre': 128, 'fenetres': 2814, 'contaminees': 0, 'taux': 0.0} {'fenetre': 128, 'fenetres': 2814, 'contaminees': 0,
… [863 caractères tronqués]
  ```

- **bash** `{"command": "ls -la data/corpus_propre_large/ work/corpus-propre-large/; echo ---; cat work/corpus-propre-large/verification.json | head -80; echo ---; git status --short | grep -v \"journal/sessions\" | head -30", "description": "List deliverables and check git status"}`

  ```
data/corpus_propre_large/:
total 56760
drwxr-xr-x. 1 stephane stephane       40 18 déc 19:33 .
drwxr-xr-x. 1 stephane stephane     2822 18 déc 19:30 ..
-rw-r--r--. 1 stephane stephane 29057860 18 déc 19:34 train.canal
-rw-r--r--. 1 stephane stephane 29057860 18 déc 19:33 train.txt

work/corpus-propre-large/:
total 48224
drwxr-xr-x. 1 stephane stephane      146 18 déc 19:31 .
drwxr-xr-x. 1 stephane stephane     8866 18 déc 19:24 ..
-rw-r--r--. 1 stephane stephane  3244858 18 déc 19:24 test_canal_propre.canal
-rw-r--r--. 1 stephane stephane      580 18 déc 19:35 verification.json
-rw-r--r--. 1 stephane stephane 20971091 18 déc 19:19 wiki_slice.txt
-rw-r--r--. 1 stephane stephane 25154584 18 déc 19:20 wiki_spread_24m.txt
---
{
 "train": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large/train.txt",
 "doublons_entre_splits": {
  "train_troncons": 202768,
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

… [250 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Cleaning cache and computing final figures for the report

- **bash** `{"command": "rm -f /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/corpus-propre-large/wiki_slice.txt /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/corpus-propre-large/wiki_spread_24m.txt /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/corpus-propre-large/test_canal_propre.canal\nls … [764 caractères tronqués]`

  ```
total 4
drwxr-xr-x. 1 stephane stephane   34 18 déc 19:36 .
drwxr-xr-x. 1 stephane stephane 8866 18 déc 19:24 ..
-rw-r--r--. 1 stephane stephane  580 18 déc 19:35 verification.json
---
Mo decimal 29.06 Mio 27.71
lignes totales 375275
part chaque source [11.2, 52.8, 36.1]
canal hist {0: 16854760, 1: 6090687, 2: 4913042, 3: 858143, 4: 341228}
---
......                                                                   [100%]
6 passed in 0.23s
  ```

### 🤖 Assistant

⏵ Writing the short report fiche

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md", "content": "# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test\n\n> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `dat … [7927 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Checking exact retained source hashes for the report table

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib\nm=json.loads(pathlib.Path('reports/corpus-propre-large.json').read_text())\nfor s in m['sources']:\n    print(s['chemin'], s['sha256_retenu'], s['octets_retenus'], s['passages'], s['lignes_exclues'])\nEOF\nhead -n 10 reports/rapport-corpus-propre … [93 caractères tronqués]`

  ```
data/corpus_propre/train.txt 618708de74f6474a1ae15af77ea3eb6977e723a72877f2099c21c49d467caa11 3243167 35732 21
data/corpus_litt_propre/train.txt 303e5f1a91d9c046f84a2a227fbd465e07858b2ad51ec27ea00988c02d76d42a 15332927 249513 0
data/wiki_fr/propre/train.txt eca7a45a62fba6088bbfd244aca3b1b5ce592112d26cdce8be62ddef1f615152 10481766 12470 0
     1	# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test
     2	
     3	> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes non vides), soit **8,95×** les 3,24 Mo de `data/corpus_propre/train.txt`.
     4	> **Chiffre** : 29 057 860 o · 297 715 passages · 375 275 lignes · canal 29 057 860 o · 21 lignes exclues (1 692 o) · **0** contamination.
     5	> **Mesure** : `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval data/corpus_propre/val.txt --eval data/corpus_propre/test.txt --fenetre 128 --pas 64 --echantillon 0` → val **0/2 814**, test **0/2 814**, doublons de lignes **0
… [1377 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correcting report hash and running final checks

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md", "old_string": "| `data/corpus_propre/train.txt` | 3 244 858 | 3 243 167 | 35 732 | 21 (1 692 o) | `cdac1ada…` |", "new_string": "| `data/corpus_propre/train.txt` | 3 244 858 | 3 243 167 | 35 732 | … [31 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md has been updated successfully.
  ```

- **bash** `{"command": "python3 -m pytest -q tools/tests/test_corpus_propre_large.py 2>&1 | tail -3; echo ---; python3 - <<'EOF'\nimport json, pathlib, hashlib\np=pathlib.Path('reports/corpus-propre-large.json')\nm=json.loads(p.read_text(), parse_constant=lambda s:(_ for _ in ()).throw(ValueError(s)))\nassert  … [909 caractères tronqués]`

  ```
......                                                                   [100%]
6 passed in 0.25s
---
manifest-ok 29057860 297715 45385a22f6da2000
---
?? reports/corpus-propre-large.json
?? reports/rapport-corpus-propre-large.md
?? tools/corpus_propre_large.py
?? tools/r21_entites.py
?? tools/r31_baseline.py
?? tools/tests/test_corpus_propre_large.py
?? tools/tests/test_r21_entites.py
---
-rw-r--r--. 1 stephane stephane  6124 18 déc 19:35 reports/corpus-propre-large.json
-rw-------. 1 stephane stephane  8204 18 déc 19:37 reports/rapport-corpus-propre-large.md
-rw-------. 1 stephane stephane 20314 18 déc 19:33 tools/corpus_propre_large.py
-rw-------. 1 stephane stephane  6775 18 déc 19:33 tools/tests/test_corpus_propre_large.py

data/corpus_propre_large/:
total 56760
drwxr-xr-x. 1 stephane stephane       40 18 déc 19:33 .
drwxr-xr-x. 1 stephane stephane     2822 18 déc 19:30 ..
-rw-r--r--. 1 stephane stephane 29057860 18 déc 19:34 train.canal
-rw-r--r--. 1 stephane stephane 29057860 18 déc 19:33 train.txt

work/corpus-propre-large/:
total 4
drwxr-xr-x. 1 stephane stephane   34 18 déc 19:36 .
drwxr-xr-x. 1 stephane stephane 8888 18 déc 19:37 ..
-rw-r--r--. 1 stephane stephane  580 18
… [28 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Sending the final report to the parent agent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "Rapport corpus propre élargi (N2) — auto-porteur :\n1. fait — data/corpus_propre_large/train.txt = 29 057 860 o (29,06 Mo), 297 715 passages (lignes non vides), 375 275 lignes, 8,95× les 3,24 Mo de corpus_propre ; 21 lignes exclues (1  … [2782 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — `data/corpus_propre_large/train.txt` 29 057 860 o (29,06 Mo), 297 715 passages (8,95× les 3,24 Mo), 21 lignes exclues (1 692 o), contamination 0/2 814 val et 0/2 814 test ; `train.canal` 29 057 860 o, sha train `45385a22…`, canal `d80bc6ae…`.
2. fichiers — `tools/corpus_propre_large.py`, `tools/tests/test_corpus_propre_large.py`, `data/corpus_propre_large/{train.txt,train.canal}`, `reports/corpus-propre-large.json`, `reports/rapport-corpus-propre-large.md`, `work/corpus-propre-large/verification.json` ; aucun fichier existant modifié.
3. mesure — `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval …val.txt --eval …test.txt --fenetre 128 --pas 64 --echantillon 0` → val 0/2 814, test 0/2 814, doublons lignes 0/1 617 et 0/1 641 ; `pytest -q tools/tests/test_corpus_propre_large.py` → 6 passed.
4. contrôle négatif — 220 o de la référence injectés dans une source synthétique → 93 fenêtres détectées, 1 ligne exclue, fenêtre absente après ; `recouvrement` brut > 0 / filtré 0 ; le script échoue si contamination ou doublon de ligne résiduel.
5. ce qui pourrait le rendre faux — contrôle exact seulement (paraphrase ou fragment < 128 o hors ligne retirée) ; wiki échantillonné 10 Mio en 5 blocs de 2 Mio sur 186 Mo ; probe brut `corpus_fr_litterature.txt` largement vu (probe tenu à l'écart : `corpus_litt_propre/val.txt`, non revérifié ici) ; mélange 52,8 % littérature / 36,1 % wiki / 11,2 % dépôt confond volume, propreté et domaine.
6. limites — non testé : entraînement N2 (CPU uniquement), probes OOD anglais/wikitext2, contamination de `corpus_litt_propre/val.txt` par l'ajout wiki ; canal reproduit celui de `corpus_propre/train` à l'octet près.
7. prochaine action — entraîner N2 (142m_rope, 8 000 pas, prior q28) sur `data/corpus_propre_large/train.txt` + `train.canal`, évaluer sur `data/corpus_propre/{val,test}` et `data/corpus_litt_propre/val.txt` inchangés, comparer au 2,6835.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N2 : corpus propre élargi `data/corpus_propre_large/` construit (29,06 Mo, 297 715 passages, canal), contamination 0/2 814 val et 0/2 814 test, doublons lignes 0 ; outil `tools/corpus_propre_large.py`, fiche et JSON ; prochaine action : entraîner N2 dessus contre le 2,6835. »
9. commit — aucun ; pas de git add.
10. blocage — aucun.

