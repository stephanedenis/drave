# Session DSH — relecture

- identifiant : `970d00a0-eeb5-47e7-b147-8a89ff8f0e44`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 23:45:52
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. **CPU uniquement** (GPU occupés ; ne charge pas de modèle).

OBJECTIF (R2.2, fiche `docs/pilotage/backlog/R22-memoire-episodique.md` et suite R21 : `reports/rapport-r21-gist.md`, `tools/r21_gist.py` à importer sans modifier) : écrire `tools/r22_store.py` qui teste la **mémoire épisodique et la relecture** sur les documents synthétiques R21 (12 sections, fait en §2) : un **magasin borné** de régions/sections (ex. sections ou passages avec offsets/empreintes, capacité bornée à K documents ou N régions, éviction FIFO/LRU documentée), une **relecture** déclenchée par la question ou l'entité (récupérer la région pertinente sans copie intégrale du document, ex. index inversé/BM25 ou correspondance d'entité), puis réponse par Qwen2.5-3B-Instruct bf16 greedy 64 jetons. Bras : `relecture` (store borné + région récupérée), `sans_store` (question seule), `store_aleatoire` (région aléatoire), `store_oracle` (section du fait), `closed_book`, `full2` ; mesure correct/citation/code inventé/refus/coût en jetons de contexte, contrôle que le store reste borné sur 50 documents simulés, contrôle négatif oracle vs récupération. Modes `--unite` (CPU sans torch/transformers : vérifie les 30 documents, bornes, éviction, récupération ≥ X ? sans inventer de résultat, régions disjointes, contrôles) et `--mesure --json reports/r22-store.json` (GPU1) **sans lancer le GPU ici** ; pré-enregistre question/attendu/critère descriptif dans `work/r22-store/preregistrement.md` avant tout run GPU ; JSON strict, test(s) CPU verts, fiche préparation/pré-enregistrement (aucun chiffre modèle inventé). Si le périmètre « 50 documents » est trop lourd à simuler, borne-le et nomme la limite. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/r22_store.py`, `tools/tests/test_r22_store.py`, `reports/rapport-r22-store.md` (préparation), `work/r22-store/preregistrement.md` + `work/r22-store/` ; JSON de mesure réservé à `--mesure`.

LIVRABLE : outil + tests CPU verts + fiche pré-enregistrement + commande GPU exacte prête. Termine par le rapport de 10 lignes (précédé de ⏵) :
1. fait — outil/mesure CPU ; 2. fichiers — chemins ; 3. mesure — commande + résultat ; 4. contrôle négatif — ce qui échoue ; 5. ce qui pourrait le rendre faux ; 6. limites — non testé ; 7. prochaine action ; 8. diff d'état — ligne pour en-cours (≤ 60 mots) ; 9. commit — aucun ; 10. blocage — nommé ou aucun.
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

⏵ Inspection de la fiche R22, du rapport R21 et de l'outil R21.

- **bash** `{"command": "ls -la tools/r21_gist.py reports/rapport-r21-gist.md docs/pilotage/backlog/R22-memoire-episodique.md work/ 2>&1 | head -30; wc -l tools/r21_gist.py reports/rapport-r21-gist.md docs/pilotage/backlog/R22-memoire-episodique.md", "description": "Check target files and sizes"}`

  ```
-rw-r--r--. 1 stephane stephane  2283 18 déc 11:03 docs/pilotage/backlog/R22-memoire-episodique.md
-rw-------. 1 stephane stephane 18883  4 déc 12:50 reports/rapport-r21-gist.md
-rw-------. 1 stephane stephane 13791  4 déc 02:07 tools/r21_gist.py

work/:
total 7120
drwxr-xr-x. 1 stephane stephane    9142 18 déc 23:46 .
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
-rwxr-xr-x. 1 stephane stephane    2133  2 nov 16:46 attente_po
… [852 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R22-memoire-episodique.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/backlog/R22-memoire-episodique.md</path>
<type>file</type>
<content>
1: # R22 — Mémoire épisodique et relecture
2: 
3: > **Statut** : spécifiée · **Priorité** : P2 · **Programme** : R · **Dépend de** : R01, R21
4: > **Ligne de roadmap** : R2.2 · **Fiche de résultat attendue** : rapport-r22-memoire-episodique.md (à créer dans `reports/`)
5: > **Résumé** : Stocker les régions, les offsets et les états pour pouvoir revenir sur un passage.
6: > **Glossaire** : [gist](../../theorie/glossaire/entrees/gist.md) · [KV](../../theorie/glossaire/entrees/kv.md) · [retrieval](../../theorie/glossaire/entrees/retrieval.md).
7: 
8: ## Le besoin
9: 
10: La relecture humaine n'est possible que si le texte et son état sont encore là. Le KV cache est un cache, pas une mémoire de document ; il faut un store de régions et un déclencheur de retour.
11: 
12: ## Le contrat
13: 
14: | élément | contenu |
15: |---|---|
16: | **entrée** | la trajectoire de lecture (R02) et les régions (R01) |
17: | **sortie** | un store interrogeable (région, offset, état, résumé) et une politique d'éviction |
18: | **coût** | le store est borné ; la relecture
… [1406 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist.md</path>
<type>file</type>
<content>
1: # R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait
2: 
3: > **Ligne de roadmap** : **R2.1** (la mémoire de travail / le gist) · **Date** : 2026-12-04
4: > **Verdict** : ✅ **la désambiguïsation est le levier, et un filtre classique la fait.** Le modèle
5: > **résout** l'entité quand les concurrents sont **adjacents** (les trois mentions se suivent :
6: > **98,3 %**) ou **absents** (le fait seul : **94,4 %**), et **échoue** quand du texte les **sépare**
7: > (fait proche + deux quasi-appariements : **4,4 %** ; document entier : **10,0 %**). La distance au
8: > fait coûte 11 points, la **séparation** des concurrents **90**. Un **filtre d'entités** classique
9: > (lexique de modificateurs, **sans oracle**) retrouve **30/30** la phrase exacte et rend **88,3 %** à
10: > **118 jetons** (60 documents), contre **10,0 %** pour le document entier (4 823). Le gist oracle
11: > (93,3 %, citation 90,0 %) fait un peu mieux ; le filtre, lui, ne sait pas où est le fait.
12: > Closed-book **0 %** (100 % de refus) ; wrong-gist **0 
… [18690 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* *=\\|^if __name__' tools/r21_gist.py | head -80", "description": "List functions and constants in r21_gist.py"}`

  ```
46:RACINE = pathlib.Path(__file__).resolve().parent.parent
47:MODELE_DEFAUT = ("/home/stephane/IA/cache/huggingface/hub/"
51:CONSIGNE = ("Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le "
56:QUESTION = "Quel est le code du sceau de la maison ?"
59:def paragraphes(chemin: pathlib.Path, minimum: int = 200) -> list[str]:
79:def code(rng: random.Random) -> str:
83:def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
91:def construire_document(paras: list[str], i: int, rng: random.Random,
118:def deplacer(doc: dict, cible: int) -> list[str]:
127:def gist(doc: dict) -> str:
137:def prompt_document(sections: list[str]) -> str:
142:def phrase_voisine(doc: dict, mot: str) -> str:
151:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
178:def section_du_fait(nom: str, n: int) -> int:
183:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
199:def main() -> int:
284:if __name__ == "__main__":
  ```

- **bash** `{"command": "ls tools/tests/ | head -40; ls tools/ | grep -i 'r22\\|r21\\|store' ; git status --porcelain | head -20", "description": "Inspect tests and existing tools"}`

  ```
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
test_a62_flux_int6_graine.py
test_a62_flux_int6.py
test_a62_flux_quant.py
test_a62_int4_alpha.py
test_a62_int4_calibration.py
test_a62_latence.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance.py
test_calibration_v14.py
test_chef_v14_serialiser.py
test_compteur_flux_hc.py
test_consignes_analogie.py
test_consignes_couverture.py
test_corpus_propre_large.py
test_empaquetage.py
test_evaluer_strict.py
test_integrer_traductions_de.py
test_modele_natif_3_niveaux_holdout.py
test_modele_natif_3_niveaux.py
test_moteur.py
test_n1_decodage_beam.py
test_n1_decodage_roles.py
r21_analyse.py
r21_concurrents.py
r21_entites_bruitees.py
r21_entites.py
r21_filtre.py
r21_gist_appris.py
r21_gist.py
M  docs/pilotage/backlog/N2-distillation.md
M  docs/pilotage/en-cours.md
M  docs/pilotage/manques.md
M  docs/pilotage/roadmap-n-natif.md
 M journal/sessi
… [563 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/r21_gist.py", "description": "Read r21_gist.py lines 1-80"}`

  ```
#!/usr/bin/env python3
"""r21_gist.py — R2.1 : une mémoire de travail (gist) bat-elle le contexte long ?

LA QUESTION. La porte de R2.1 est : « réponse dont l'indice est en section 2 après lecture de la
section N, avec citation ; closed-book échoue ». Autrement dit : un document long garde-t-il
l'information assez loin, et une **mémoire de travail** compressée (le gist de la section qui porte
l'indice) la garde-t-elle **mieux ou aussi bien à moindre coût** ?

LE DISPOSITIF (synthétique, déclaré). Des documents français de N sections (~5 500 jetons),
construits par juxtaposition de paragraphes réels du corpus. Un **fait planté** est posé dans la
section 2 : « Le sceau de la maison porte le code KX-482. » Cinq **distracteurs** portent d'autres
codes, dont deux **quasi-appariements** (« le sceau de la maison voisine », « l'ancien sceau de la
maison ») : une lecture de surface peut se tromper d'entité. La question ne dit pas la section.

LES BRAS.
  · `full2`      : le document entier, le fait en section 2 (la porte) ;
  · `full6`      : le fait déplacé en section 6 (contrôle de distance) ;
  · `full_last`  : le fait déplacé dans la dernière section (contrôle de position) ;
  · `gist` 
… [2734 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '81,160p' tools/r21_gist.py", "description": "Read r21_gist.py lines 81-160"}`

  ```
def inserer_au_milieu(paragraphe: str, phrase: str) -> str:
    phrases = paragraphe.split(". ")
    milieu = max(1, len(phrases) // 2)
    phrases.insert(milieu, phrase.rstrip("."))
    p = ". ".join(phrases)
    return p if p.endswith(".") else p + "."


def construire_document(paras: list[str], i: int, rng: random.Random,
                        n_sections: int = 12) -> dict:
    """`n_sections` sections de 3 paragraphes ; le fait est au milieu de la section 2."""
    besoin = 3 * n_sections
    debut = (i * besoin) % max(1, len(paras) - besoin)
    blocs = paras[debut:debut + besoin]
    while len(blocs) < besoin:
        blocs.append(paras[0])
    fait = code(rng)
    phrase_fait = f"Le sceau de la maison porte le code {fait}."
    blocs[4] = inserer_au_milieu(blocs[4], phrase_fait)
    # cinq distracteurs : trois loin, deux quasi-appariements (l'entité est presque la bonne)
    lointains = [code(rng) for _ in range(3)]
    voisin = code(rng)
    ancien = code(rng)
    for section, d in zip((0, 6, 9), lointains):
        blocs[section] = blocs[section].rstrip() + f" Le registre porte le code {d}."
    blocs[min(3 * 4, besoin - 1)] = (blocs[min(3 * 4, besoin - 1)].rstrip()
    
… [2314 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '161,240p' tools/r21_gist.py", "description": "Read r21_gist.py lines 161-240"}`

  ```
# dernière section seule (loin d'environ une section, sans distracteurs).
        "court": f"Texte :\n\nSection 2. {s2}\n\nQuestion : {QUESTION}",
        "court_distract": (f"Texte :\n\nSection 2. {s2}\n\nSection 5. {voisin}\n\n"
                           f"Section 7. {ancien}\n\nQuestion : {QUESTION}"),
        "loin_sans": (f"Texte :\n\nSection 2. {s2}\n\nSection {n}. " + doc["sections"][-1]
                      + f"\n\nQuestion : {QUESTION}"),
        "full6": prompt_document(deplacer(doc, min(5, n - 1))),
        "full_last": prompt_document(deplacer(doc, n - 1)),
        "gist": ("Texte :\n\nSection 2. " + gist(doc) + f"\n\nSection {n}. " + doc["sections"][-1]
                 + f"\n\nQuestion : {QUESTION}"),
        "closed_book": f"Question : {QUESTION}",
        "wrong_gist": ("Texte :\n\nSection 2. " + gist(autre) + f"\n\nSection {n}. "
                       + doc["sections"][-1] + f"\n\nQuestion : {QUESTION}"),
    }
    return {k: bras[k] for k in noms}


def section_du_fait(nom: str, n: int) -> int:
    return {"full2": 2, "full6": min(6, n), "full_last": n, "gist": 2,
            "court": 2, "court_distract": 2, "loin_sans": 2}.get(nom, 0)


def noter(sortie: str, 
… [2758 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '241,285p' tools/r21_gist.py", "description": "Read r21_gist.py lines 241-285"}`

  ```
sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
                                         do_sample=False,
                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
            texte_sortie = tok.decode(sortie[0, ids.shape[1]:], skip_special_tokens=True).strip()
            note = noter(texte_sortie, doc, nom, a.sections)
            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
                         "sortie": texte_sortie})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }

    res = {"schem
… [1057 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/tests/test_r21_entites_bruitees.py 2>/dev/null || sed -n '1,60p' tools/tests/test_r21_entites.py 2>/dev/null || ls tools/tests/*.py | tail -20", "description": "Check test conventions in tools/tests"}`

  ```
"""Tests CPU (< 20 s) de R2.1 — robustesse de la table d'entités (r21_entites_bruitees.py).

Couvre : table exacte, 4 dégradations déterministes, présence/absence du code cible par bras,
contrôles négatifs (closed_book, wrong_table), notation héritée, --unite et JSON strict, CLI
sans torch. Aucun modèle n'est chargé, aucun GPU touché, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import random
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_entites as re_  # noqa: E402
import r21_entites_bruitees as rb  # noqa: E402
import r21_gist as rg  # noqa: E402

BRAS = ["table_exacte", "table_sans_fait", "table_code_voisin", "table_section_fausse",
        "table_sans_citation", "closed_book", "wrong_table"]


def _strict(txt: str):
    return json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))


class TestR21EntitesBruitees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = random.Random(20261203)

… [1195 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'bm25\\|def \\|tokenis\\|retriev' tools/r21_filtre.py | head -40; wc -l tools/r21_filtre.py", "description": "Inspect r21_filtre.py BM25 helpers"}`

  ```
17:  · `bm25`          : la phrase la mieux classée par BM25 (lexical, sans entité) + la question ;
57:def phrases(texte: str) -> list[str]:
61:def mots(s: str) -> list[str]:
65:def mentions(phrase: str) -> list[tuple[int, bool]]:
82:def filtre(doc: dict) -> tuple[str, bool]:
97:def bm25_scores(doc: dict, question: str):
99:    tokenises = [mots(p) for p in corpus]
102:    for t in tokenises:
105:    avg = sum(len(t) for t in tokenises) / max(1, N)
108:    for t in tokenises:
120:def bm25(doc: dict, question: str) -> str:
121:    corpus, scores = bm25_scores(doc, question)
125:def bm25_top(doc: dict, question: str, n: int = 3) -> str:
127:    corpus, scores = bm25_scores(doc, question)
132:def noter(sortie: str, doc: dict) -> dict:
141:def main() -> int:
147:    ap.add_argument("--conditions", default="filtre,filtre_section,bm25,bm25_top3,full,closed_book")
170:        top_bm25 = bm25(doc, QUESTION)
175:            "bm25": f"Texte :\n\n{top_bm25}\n\nQuestion : {QUESTION}",
176:            "bm25_top3": f"Texte :\n\n{bm25_top(doc, QUESTION)}\n\nQuestion : {QUESTION}",
241 tools/r21_filtre.py
  ```

- **bash** `{"command": "ls -d work/r22* 2>/dev/null; ls reports/ | grep r22; ls tools/tests/ | grep r22; python3 --version; ls -la data/corpus_fr_litterature.txt", "description": "Check for existing R22 files and corpus"}`

  ```
Python 3.13.18
-rw-r--r--. 1 stephane stephane 17031747 17 oct 18:26 data/corpus_fr_litterature.txt
  ```

- **bash** `{"command": "sed -n '1,80p' tools/r21_filtre.py", "description": "Read r21_filtre.py lines 1-80"}`

  ```
#!/usr/bin/env python3
"""r21_filtre.py — R2.1 : un filtre d'entités CLASSIQUE bat-il le contexte long, sans oracle ?

LA QUESTION. La fiche R2.1 a montré que le gist gagne parce qu'il **retire les entités
concurrentes** — mais son gist est **extractif et sait où est le fait** (l'oracle). La question de ce
script : un filtre **classique**, qui ne connaît pas la réponse, peut-il faire le même travail ?

LE FILTRE. Il prend l'entité de la question (« sceau de la maison »), trouve ses occurrences dans le
document, et **écarte** celles qui sont modifiées : un modificateur **avant** (« ancien sceau de la
maison ») ou **après** (« le sceau de la maison voisine ») change l'entité. Il garde la phrase de
l'entité exacte. C'est de la **résolution d'entité** par lexique de modificateurs — pas de la
sémantique apprise, et c'est le point : le levier est la désambiguïsation, pas la mémoire.

LES BRAS.
  · `filtre`        : la phrase de l'entité exacte + la question (~100 jetons) ;
  · `filtre_section`: la phrase exacte + la dernière section + la question (~600) ;
  · `bm25`          : la phrase la mieux classée par BM25 (lexical, sans entité) + la question ;
  · `full`          : le document ent
… [2473 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '81,150p' tools/r21_filtre.py", "description": "Read r21_filtre.py lines 81-150"}`

  ```
def filtre(doc: dict) -> tuple[str, bool]:
    """La phrase de l'entité EXACTE, ou la première phrase qui la contient. Rend (phrase, exacte)."""
    for section in doc["sections"]:
        for p in phrases(section):
            for _, exact in mentions(p):
                if exact:
                    return p, True
    # repli : la première phrase qui contient l'entité (même modifiée)
    for section in doc["sections"]:
        for p in phrases(section):
            if mentions(p):
                return p, False
    return doc["sections"][1][:600], False


def bm25_scores(doc: dict, question: str):
    corpus = [p for section in doc["sections"] for p in phrases(section)]
    tokenises = [mots(p) for p in corpus]
    N = len(corpus)
    df = {}
    for t in tokenises:
        for w in set(t):
            df[w] = df.get(w, 0) + 1
    avg = sum(len(t) for t in tokenises) / max(1, N)
    q = [w for w in mots(question) if len(w) > 2]
    scores = []
    for t in tokenises:
        s = 0.0
        for w in q:
            if w not in df:
                continue
            tf = t.count(w)
            idf = math.log((N - df[w] + 0.5) / (df[w] + 0.5) + 1)
            s += idf * (tf * 2.2
… [1558 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys, re\nsys.path.insert(0, 'tools')\nimport r21_gist as rg\nrng = random.Random(20261203)\nparas = rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs = [rg.construire_document(paras, i, rng, 12) for i in range(5)]\nfor d in d … [275 caractères tronqués]`

  ```
doc00 sentences 134 sections lens [925, 756, 817, 1272, 1908, 2492, 2218, 1800, 1588, 1447, 1324, 1896]
doc01 sentences 118 sections lens [1745, 1312, 1915, 1374, 1149, 977, 908, 1057, 840, 954, 1169, 1257]
docs 5
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys, re, math\nsys.path.insert(0, 'tools')\nimport r21_gist as rg\nrng = random.Random(20261203)\nparas = rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs = [rg.construire_document(paras, i, rng, 12) for i in range(30)]\nSTO … [2344 caractères tronqués]`

  ```
all [(7, 11), (5, 9), (2, 8), (1, 1), (4, 1)]
content [(2, 13), (7, 11), (5, 6)]
doc00 [(2, 14.69, 'Le sceau de la maison porte le code MA-279.'), (7, 14.13, "L'ancien sceau de la maison porte le code SE-279."), (5, 13.6, 'Le sceau de la maison voisine porte le code ZC-867.')]
doc01 [(2, 12.31, 'Le sceau de la maison porte le code VE-675.'), (5, 12.31, 'Le sceau de la maison voisine porte le code TA-689.'), (7, 11.82, "L'ancien sceau de la maison porte le code TC-405.")]
sentence top section [(2, 30)]
  ```

- **bash** `{"command": "grep -n 'def \\|add_argument\\|--unite\\|json' tools/r21_entites_bruitees.py | head -60; sed -n '1,55p' tools/tests/test_r21_entites_bruitees.py | tail -5", "description": "Check --unite conventions in recent R21 tool"}`

  ```
28:MODE --unite (CPU, sans transformers ni GPU). Construit les 30 documents, vérifie la table
36:  python3 tools/r21_entites_bruitees.py --unite
38:      --documents 30 --sections 12 --json reports/r21-entites-bruitees.json
44:import json
74:def _formater(lignes: list[dict], avec_section: bool = True) -> str:
86:def table_sans_fait(doc: dict) -> str:
93:def table_code_voisin(doc: dict, autre: dict) -> str:
104:def table_section_fausse(doc: dict, n: int) -> str:
116:def table_sans_citation(doc: dict) -> str:
121:def prompt_table(tbl: str) -> str:
126:def section_du_fait(nom: str, n: int) -> int:
136:def noter(sortie: str, doc: dict, nom: str, n: int) -> dict:
144:def construire_docs(a) -> tuple[list[dict], list[str]]:
157:def construire_bras(doc: dict, autre: dict, noms: list[str]) -> dict:
172:def _verifier_degradations(doc: dict, autre: dict, faits: list[dict], exacte: str,
225:def verifier_unite(docs: list[dict], noms: list[str]) -> dict:
302:def afficher_unite(res: dict) -> None:
328:def mode_unite(a) -> int:
332:    if a.json:
333:        p = pathlib.Path(a.json)
335:        p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
337:        print(f"\nJSON 
… [1222 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'unite\\|json\\|strict' tools/tests/test_r21_entites_bruitees.py | head -40; sed -n '55,130p' tools/tests/test_r21_entites_bruitees.py", "description": "Read R21 test patterns for --unite and strict JSON"}`

  ```
4:contrôles négatifs (closed_book, wrong_table), notation héritée, --unite et JSON strict, CLI
9:import json
30:def _strict(txt: str):
31:    return json.loads(txt, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
40:        cls.unite = rb.verifier_unite(cls.docs, BRAS)
146:    def test_unite_verte_et_json_strict(self):
147:        u = self.unite
152:        self.assertEqual(u["schema"], "drave.r21-entites-bruitees-unite")
170:        texte = json.dumps(u, ensure_ascii=False, allow_nan=False)
171:        self.assertEqual(_strict(texte)["schema"], u["schema"])
178:            res = rb.verifier_unite(self.docs[:1], BRAS)
184:    def test_cli_unite_json_strict_sans_torch(self):
186:            sortie = pathlib.Path(d) / "unite.json"
188:                [sys.executable, str(RACINE / "tools/r21_entites_bruitees.py"), "--unite",
189:                 "--json", str(sortie)],
193:            self.assertIn("[unite] 30 documents · 12 sections · 7 bras", r.stdout)
194:            res = _strict(sortie.read_text(encoding="utf-8"))
196:            self.assertEqual(res["schema"], "drave.r21-entites-bruitees-unite")
209:                               "--unite", "--mesure"], capture_ou
… [4590 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '328,410p' tools/r21_entites_bruitees.py", "description": "Read mode_unite and mode_mesure conventions"}`

  ```
def mode_unite(a) -> int:
    docs, noms = construire_docs(a)
    res = verifier_unite(docs, noms)
    afficher_unite(res)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                     encoding="utf-8")
        print(f"\nJSON (dry-run) : {a.json}")
    return 0 if res["controles_verts"] else 1


def mode_mesure(a) -> int:
    docs, noms = construire_docs(a)
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
    modele = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
    print(f"modèle chargé · {len(docs)} documents · {a.sections} sections · bras {noms}",
          flush=True)

    resultats = {c: [] for c in noms}
    for i, doc in enumerate(docs):
        autre = docs[(i + 1) % len(docs)]
        bras = construire_bras(doc, autre, noms)
        for nom, texte in bras.items():
            messages = [{"role": "system", "content": CONSIGNE},
                
… [3008 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '411,450p' tools/r21_entites_bruitees.py; sed -n '195,230p' tools/tests/test_r21_entites_bruitees.py", "description": "Read CLI main and CLI tests"}`

  ```
f"| {r['code_invente']:.3f} | {r['refus']:.3f} "
              f"| {r['entree_jetons_moyen']:.0f} |")
    print(f"\nJSON : {p}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--unite", action="store_true",
                      help="dry-run CPU sans transformers : dégradations, contrôles, tailles")
    mode.add_argument("--mesure", action="store_true",
                      help="mesure GPU (Qwen2.5-3B-Instruct, bf16, greedy 64 jetons)")
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default=BRAS_DEFAUT)
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144)
    ap.add_argument("--graine", type=int, default=20261203)
    ap.add_argument("--json", default=None,
                    help="chemin JSON (mesure ; dry-run pour --unite si fourni)")
    a = ap.parse_args()
    if a.unite:

… [1588 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys, re, math\nsys.path.insert(0, 'tools')\nimport r21_gist as rg\nrng = random.Random(20261203)\nparas = rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs = [rg.construire_document(paras, i, rng, 12) for i in range(30)]\nSTO … [1548 caractères tronqués]`

  ```
ok 30 ties 8 margins min 0.0 [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys, re, math\nsys.path.insert(0, 'tools')\nimport r21_gist as rg\nrng = random.Random(20261203)\nparas = rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs = [rg.construire_document(paras, i, rng, 12) for i in range(30)]\nSTO … [770 caractères tronqués]`

  ```
doc00 2 4 ['sceau', 'maison', 'porte', 'code'] Le sceau de la maison porte le code MA-279.
doc00 5 6 ['sceau', 'maison', 'voisine', 'porte', 'code', 'zc'] Le sceau de la maison voisine porte le code ZC-867.
doc00 7 5 ["l'ancien", 'sceau', 'maison', 'porte', 'code'] L'ancien sceau de la maison porte le code SE-279.
doc01 2 5 ['sceau', 'maison', 'porte', 'code', 've'] Le sceau de la maison porte le code VE-675.
doc01 5 5 ['sceau', 'maison', 'voisine', 'porte', 'code'] Le sceau de la maison voisine porte le code TA-689.
doc01 7 6 ["l'ancien", 'sceau', 'maison', 'porte', 'code', 'tc'] L'ancien sceau de la maison porte le code TC-405.
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport random, pathlib, sys, re, math\nsys.path.insert(0, 'tools')\nimport r21_gist as rg\nrng = random.Random(20261203)\nparas = rg.paragraphes(pathlib.Path('data/corpus_fr_litterature.txt'))\ndocs = [rg.construire_document(paras, i, rng, 12) for i in range(30)]\nSTO … [1620 caractères tronqués]`

  ```
ok 30 ties 0 margins min 0.2344 [0.2344, 0.2491, 0.305, 0.3414, 0.3533, 0.4534] wrong []
query tokens ['code', 'sceau', 'maison']
  ```

### 🤖 Assistant

⏵ Rédaction du pré-enregistrement R22 et du magasin borné CPU.

- **bash** `{"command": "date +%F; mkdir -p work/r22-store; ls work/r22-store", "description": "Create r22 store work directory and get date"}`

  ```
2026-12-18
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md", "content": "# R2.2 — pré-enregistrement du banc « mémoire épisodique et relecture »\n\n> **Date** : 2026-12-18 · **Ligne** : R2.2 · **Fiche** : `docs/pilotage/backlog/R22-memoire-episodique.md`\n> **St … [8392 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "content": "#!/usr/bin/env python3\n\"\"\"r22_store.py — R2.2 : mémoire épisodique bornée et relecture (préparation + mesure).\n\nLA QUESTION (fiche docs/pilotage/backlog/R22-memoire-episodique.md). Le KV cache est u … [12326 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "old_string": "        entree = self.docs.pop(doc_id)\n        for rid in entree[\"region_ids\"]:\n            reg = self.regions.pop(rid)\n            for w, tf in mots_region.items() if False else []:\n             … [363 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py has been updated successfully.
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n    def interroger(self, question: str, doc_id: str | None = None) -> dict:\n        \"\"\"Déclencheur BM25 (k1=1,2 ; b=0,75) sur l'index ; renvoie la meilleure région résidente.\"\"\"\n        q = []\n        for w in mots(question):\n             … [4838 caractères tronqués]`

  ```
337 tools/r22_store.py
ok
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n\ndef sources_documents(docs: list[dict]) -> dict[str, str]:\n    \"\"\"Source du lecteur : texte intégral des documents (hors magasin), résolu par offsets.\"\"\"\n    return {d[\"id\"]: \"\\n\\n\".join(d[\"sections\"]) for d in docs}\n\n\ndef prom … [5524 caractères tronqués]`

  ```
ok
446 tools/r22_store.py
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n\ndef controler_regions(docs: list[dict]) -> dict:\n    \"\"\"Vérifie que les régions sont disjointes, couvrent le texte et portent la bonne empreinte.\"\"\"\n    total, disjointes, empreintes_ok, couvertes, fait_section2 = 0, True, True, True, 0\n … [5900 caractères tronqués]`

  ```
ok
554 tools/r22_store.py
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "old_string": "        precedent = 0\n        aires = 0\n        for r in regions:\n            if r[\"offset\"] < precedent:\n                disjointes = False\n            precedent = r[\"offset\"] + r[\"longueur\ … [1142 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py": file changed since it was read — re-read the file, then retry
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "old_string": "        self._toucher(reg[\"doc_id\"])\n        self._tracer(\"relire\", region_id=region_id, doc_id=reg[\"doc_id\"], ok=True)", "new_string": "        reg[\"etat\"] = \"indexee\"\n        self._touche … [108 caractères tronqués]`

  ```
Error: cannot edit "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py": file changed since it was read — re-read the file, then retry
  ```

- **bash** `{"command": "grep -n 'precedent = 0\\|_toucher(reg\\[\"doc_id\"\\])' tools/r22_store.py", "description": "Locate edit targets line numbers"}`

  ```
298:        self._toucher(reg["doc_id"])
322:        self._toucher(reg["doc_id"])
455:        precedent = 0
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "offset": 290, "limit": 40}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "offset": 448, "limit": 30}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py</path>
<type>file</type>
<content>
290:         retenus = [rid for rid, s in scores.items() if s > 0.0]
291:         if not retenus:
292:             self._tracer("interroger", doc_id=doc_id, ok=False, raison="aucun_terme")
293:             return {"ok": False, "raison": "aucun_terme", "region_id": None,
294:                     "score": 0.0, "candidats": len(candidats)}
295:         meilleur = min(retenus, key=lambda rid: (
296:             -scores[rid], self.regions[rid]["offset"], rid))
297:         reg = self.regions[meilleur]
298:         self._toucher(reg["doc_id"])
299:         self._tracer("interroger", doc_id=doc_id, region_id=meilleur, ok=True,
300:                      score=round(scores[meilleur], 6))
301:         return {"ok": True, "region_id": meilleur, "doc_id": reg["doc_id"],
302:                 "section": reg["section"], "score": round(scores[meilleur], 6),
303:                 "candidats": len(candidats)}
304: 
305:     def relire(self, region_id: str, source: dict[str, str]) -> dict:
306:         """Résout le texte d'une région par offset dans `source` et vérifie l'empreinte SHA-256."""
30
… [1658 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py</path>
<type>file</type>
<content>
448: 
449: def controler_regions(docs: list[dict]) -> dict:
450:     """Vérifie que les régions sont disjointes, couvrent le texte et portent la bonne empreinte."""
451:     total, disjointes, empreintes_ok, couvertes, fait_section2 = 0, True, True, True, 0
452:     for doc in docs:
453:         source = "\n\n".join(doc["sections"])
454:         regions, _ = regions_du_document(doc["id"], doc["sections"])
455:         precedent = 0
456:         aires = 0
457:         for r in regions:
458:             if r["offset"] < precedent:
459:                 disjointes = False
460:             precedent = r["offset"] + r["longueur"]
461:             extrait = source[r["offset"]:precedent]
462:             if len(extrait) != r["longueur"] or empreinte(extrait) != r["empreinte"]:
463:                 empreintes_ok = False
464:             aires += r["longueur"]
465:         if "".join(source[i] for i in range(len(source))
466:                    if not any(r["offset"] <= i < r["offset"] + r["longueur"] for r in regions)
467:                    ).strip():
468:             couvertes = Fal
… [521 caractères tronqués]
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "old_string": "        self._toucher(reg[\"doc_id\"])\n        self._tracer(\"relire\", region_id=region_id, doc_id=reg[\"doc_id\"], ok=True)", "new_string": "        reg[\"etat\"] = \"indexee\"\n        self._touche … [108 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py", "old_string": "        precedent = 0\n        aires = 0\n        for r in regions:\n            if r[\"offset\"] < precedent:\n                disjointes = False\n            precedent = r[\"offset\"] + r[\"longueur\ … [1142 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/r22_store.py has been updated successfully.
  ```

- **bash** `{"command": "sed -n '140,195p' tools/tests/test_r21_entites_bruitees.py", "description": "Check how tests call verifier_unite with small docs"}`

  ```
self.assertFalse(refus["correct"] or refus["citation_juste"])
        self.assertTrue(refus["refus"])
        faux = rb.noter("Le code est ZZ-999 (section 5).", doc, "wrong_table", 12)
        self.assertFalse(faux["correct"] or faux["citation_juste"])
        self.assertTrue(faux["code_invente"])

    def test_unite_verte_et_json_strict(self):
        u = self.unite
        self.assertTrue(u["controles_verts"], u["echecs"])
        self.assertEqual(u["echecs"], [])
        self.assertEqual(u["documents"], 30)
        self.assertEqual(u["sections"], 12)
        self.assertEqual(u["schema"], "drave.r21-entites-bruitees-unite")
        self.assertEqual(u["bras"], BRAS)
        self.assertEqual(u["lignes_par_document"],
                         {"table_sans_fait": [5], "table_sans_citation": [6]})
        attendu = {"table_exacte": 30, "table_sans_fait": 0, "table_code_voisin": 0,
                   "table_section_fausse": 30, "table_sans_citation": 30,
                   "closed_book": 0, "wrong_table": 0}
        for nom, p in u["presence_code_cible"].items():
            self.assertEqual(p["present"], attendu[nom], nom)
            self.assertTrue(p["conforme"], nom)
        self.a
… [1994 caractères tronqués]
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n\ndef verifier_unite(docs: list[dict], noms: list[str],\n                   docs_borne: list[dict] | None = None,\n                   seuil: float = SEUIL_RECUPERATION,\n                   graine: int = GRAINE_DEFAUT) -> dict:\n    \"\"\"Contrôles  … [4401 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n    def _verif(condition: bool, message: str) -> None:\n        if not condition:\n            echecs.append(message)\n\n    _verif(regions_ctrl[\"disjointes\"], \"régions disjointes : échec\")\n    _verif(regions_ctrl[\"empreintes_ok\"], \"emprein … [5240 caractères tronqués]`

  ```
ok
723 tools/r22_store.py
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n\ndef afficher_unite(res: dict) -> None:\n    print(f\"[unite] {res['documents']} documents · {res['sections']} sections · \"\n          f\"{len(res['bras'])} bras\")\n    r = res[\"regions\"]\n    print(f\"régions : {r['regions_total']} phrases ·  … [3200 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cat >> tools/r22_store.py <<'PYEOF'\n\n\ndef mode_mesure(a) -> int:\n    tous, noms = construire_docs(a, nombre=max(a.documents, DOCUMENTS_BORNE))\n    docs = tous[:a.documents]\n    docs_borne = tous[:max(a.documents, DOCUMENTS_BORNE)]\n    sources = sources_documents(docs)\n    mag =  … [7026 caractères tronqués]`

  ```
ok
923 tools/r22_store.py
  ```

- **bash** `{"command": "time python3 tools/r22_store.py --unite 2>&1 | tail -30", "description": "Run CPU --unite on full default config", "timeoutMs": 120000}`

  ```
[unite] 30 documents · 12 sections · 6 bras
régions : 3910 phrases · disjointes=True · empreintes=True · couverture=True · fait en §2=30/30
magasin : 50 docs simulés · max 4 docs / 630 régions (bornes 4/640) · évictions=46 · bornes_ok=True · sans_texte=True
éviction : FIFO évince doc0=True · LRU garde doc0 et évince doc1=True · borne N régions=True
récupération : 30/30 = 1.000 (seuil 0.80) · ok=True
coûts caractères moyens : relecture=116 · sans_store=51 · store_aleatoire=234 · store_oracle=1364 · closed_book=51 · full2=16595
contrôles négatifs : sans_store_prompt_sans_code=True · closed_book_prompt_sans_code=True · sans_store_closed_book_identiques=True · store_aleatoire_regions_contenant_fait=0 · store_oracle_contient_fait=30 · full2_contient_fait=30 · relecture_contient_fait=30 · oracle_plus_long_et_distinct=True · magasin_vide_refuse=True · empreinte_alteree_refusee=True · meme_region_relue_identique=True · document_evince_injoignable=True · sans_texte_stocke=True · bornes_50_documents=True
contrôles : tous verts
[stderr]

real	0m2,774s
user	0m2,721s
sys	0m0,055s
  ```

- **bash** `{"command": "cat > tools/tests/test_r22_store.py <<'PYEOF'\n\"\"\"Tests CPU (< 30 s) de R2.2 — mémoire épisodique bornée et relecture (tools/r22_store.py).\n\nCouvre : import sans torch/transformers, documents R21 (30 × 12 sections), régions phrases\ndisjointes + empreintes, magasin borné (K docs /  … [5656 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cat >> tools/tests/test_r22_store.py <<'PYEOF'\n\n    def test_magasin_borne_50_et_eviction_fifo_lru(self):\n        b = r22.controler_borne_50(self.docs50)\n        self.assertTrue(b[\"bornes_ok\"])\n        self.assertEqual(b[\"depassements\"], 0)\n        self.assertLessEqual(b[\"max … [6408 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "cat >> tools/tests/test_r22_store.py <<'PYEOF'\n\n    def test_notation_heritee_et_sections_attendues(self):\n        doc0 = self.docs[0]\n        bon = f\"Le code est {doc0['fait']} (section 2).\"\n        n = r22.noter(bon, doc0, \"relecture\", 12, {\"section_attendue\": 2,\n          … [5939 caractères tronqués]`

  ```
ok
  ```

- **bash** `{"command": "time python3 -m unittest tools.tests.test_r22_store -v 2>&1 | tail -40", "description": "Run R22 CPU test suite", "timeoutMs": 180000}`

  ```
test_cli_modes_et_bras_invalide (tools.tests.test_r22_store.TestR22Store.test_cli_modes_et_bras_invalide) ... ok
test_cli_unite_json_strict_sans_torch (tools.tests.test_r22_store.TestR22Store.test_cli_unite_json_strict_sans_torch) ... ok
test_controle_negatif_fuite_detecte (tools.tests.test_r22_store.TestR22Store.test_controle_negatif_fuite_detecte) ... ok
test_documents_r21_et_regions_disjointes (tools.tests.test_r22_store.TestR22Store.test_documents_r21_et_regions_disjointes) ... ok
test_import_sans_torch_ni_transformers (tools.tests.test_r22_store.TestR22Store.test_import_sans_torch_ni_transformers) ... ok
test_magasin_borne_50_et_eviction_fifo_lru (tools.tests.test_r22_store.TestR22Store.test_magasin_borne_50_et_eviction_fifo_lru) ... ok
test_magasin_sans_texte_empreintes_et_negatifs (tools.tests.test_r22_store.TestR22Store.test_magasin_sans_texte_empreintes_et_negatifs) ... ok
test_notation_heritee_et_sections_attendues (tools.tests.test_r22_store.TestR22Store.test_notation_heritee_et_sections_attendues) ... ok
test_parametres_invalides (tools.tests.test_r22_store.TestR22Store.test_parametres_invalides) ... ok
test_recuperation_prompts_et_couts (tools.tests.test_r22_store.Test
… [314 caractères tronqués]
  ```

- **bash** `{"command": "cat > reports/rapport-r22-store.md <<'MDEOF'\n# R2.2 — mémoire épisodique bornée et relecture : préparation et pré-enregistrement\n\n> **Ligne de roadmap** : **R2.2** · **Date** : 2026-12-18 · **Statut** : préparation CPU verte,\n> **mesure GPU non exécutée** (aucun chiffre modèle dans  … [7599 caractères tronqués]`

  ```
115 reports/rapport-r22-store.md
  ```

- **bash** `{"command": "grep -n 'Changeraient' work/r22-store/preregistrement.md; git status --porcelain | grep -E 'r22|rapport-r22'", "description": "Locate typo and verify only authorized files created"}`

  ```
107:   le BM25 par longueur ; un autre corpus ou des distracteurs de même longueur Changeraient le
?? reports/rapport-r22-store.md
?? tools/r22_store.py
?? tools/tests/test_r22_store.py
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md", "offset": 103, "limit": 10}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md</path>
<type>file</type>
<content>
103: ## 6. Ce qui pourrait le rendre faux (déclaré avant run)
104: 
105: 1. **Documents synthétiques** et une seule question : la phrase du fait est la plus courte des trois
106:    mentions de l'entité (les quasi-appariements ajoutent « voisine » ou « ancien »), ce qui avantage
107:    le BM25 par longueur ; un autre corpus ou des distracteurs de même longueur Changeraient le
108:    résultat.
109: 2. **Retrieval lexical** : BM25 sans modèle sémantique ; pas de paraphrase ni de question
110:    multi-sections. Le déclencheur est **scopé au `doc_id`** courant ; en interrogation globale, les
111:    épisodes partagent la même entité et le même code de surface.
112: 3. **Région = phrase** : la relecture coûte peu parce que la région est petite ; une région = section

(Showing lines 103-112 of 141. Use offset=113 to continue.)
</content>
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md", "old_string": "longueur Changeraient le", "new_string": "longueur changeraient le"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/r22-store/preregistrement.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/r22_store.py --unite >/tmp/r22_unite_last.log 2>&1; echo rc=$?; tail -3 /tmp/r22_unite_last.log; ls reports/r22-store.json 2>&1; git status --porcelain | grep -E 'r22_store|rapport-r22|preregistrement'", "description": "Final CPU unit check and file verification"}`

  ```
rc=0
coûts caractères moyens : relecture=116 · sans_store=51 · store_aleatoire=234 · store_oracle=1364 · closed_book=51 · full2=16595
contrôles négatifs : sans_store_prompt_sans_code=True · closed_book_prompt_sans_code=True · sans_store_closed_book_identiques=True · store_aleatoire_regions_contenant_fait=0 · store_oracle_contient_fait=30 · full2_contient_fait=30 · relecture_contient_fait=30 · oracle_plus_long_et_distinct=True · magasin_vide_refuse=True · empreinte_alteree_refusee=True · meme_region_relue_identique=True · document_evince_injoignable=True · sans_texte_stocke=True · bornes_50_documents=True
contrôles : tous verts
ls: cannot access 'reports/r22-store.json': No such file or directory
?? reports/rapport-r22-store.md
?? tools/r22_store.py
?? tools/tests/test_r22_store.py
  ```

- **bash** `{"command": "python3 -m unittest tools.tests.test_r22_store 2>&1 | tail -5", "description": "Final test suite run", "timeoutMs": 120000}`

  ```
...........
----------------------------------------------------------------------
Ran 11 tests in 8.566s

OK
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "R2.2 livré (préparation + pré-enregistrement, AUCUN run GPU, aucun commit, aucun fichier existant modifié).\n\nFICHIERS CRÉÉS\n- tools/r22_store.py (magasin épisodique borné MagasinR22, mode --unite CPU sans torch/transformers, mode -- … [2948 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Livrables R22 prêts, tests CPU verts, mesure GPU non lancée.

1. **Fait** — outil `tools/r22_store.py` (magasin borné K=4/N=640, LRU/FIFO, index BM25 sans texte stocké, offsets+SHA-256, 6 bras), mode `--unite` CPU vert, `--mesure` GPU1 prêt ; 11 tests CPU OK (~8,6 s).
2. **Fichiers** — `tools/r22_store.py`, `tools/tests/test_r22_store.py`, `reports/rapport-r22-store.md`, `work/r22-store/preregistrement.md`.
3. **Mesure** — `python3 tools/r22_store.py --unite` : 30 docs R21, 3910 régions disjointes, 50 docs simulés bornés (max 4 docs/630 régions, 46 évictions), récupération 30/30=1,000 (seuil 0,80), coûts caractères relecture 116 vs oracle 1364 vs full2 16595.
4. **Contrôle négatif** — `sans_store`/`closed_book` sans code (prompts identiques), `store_aleatoire` 0/30, magasin vide refusé, empreinte altérée refusée, fuite injectée détectée.
5. **Ce qui pourrait le rendre faux** — documents synthétiques, avantage de longueur BM25 sur la phrase exacte, retrieval lexical scopé `doc_id`, région=phrase, une graine/un modèle, codes saillants.
6. **Limites** — aucune mesure GPU ni chiffre modèle ; 50 documents = simulation CPU synthétique ; `sans_store` et `closed_book` identiques ; fiche finale `rapport-r22-memoire-episodique.md` post-GPU.
7. **Prochaine action** — lancer `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json`, puis fiche de résultat.
8. **Diff d'état (en-cours)** — « R2.2 : magasin épisodique borné + relecture implémentés (`tools/r22_store.py`), `--unite` CPU vert (30/30 récupération, bornes 50 docs OK, éviction FIFO/LRU, 11 tests CPU OK), pré-enregistrement et fiche de préparation écrits ; mesure GPU1 prête, non lancée. »
9. **Commit** — aucun.
10. **Blocage** — aucun.

