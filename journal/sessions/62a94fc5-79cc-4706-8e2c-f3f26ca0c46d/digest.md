# Session DSH — relecture

- identifiant : `62a94fc5-79cc-4706-8e2c-f3f26ca0c46d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-19 00:48:02
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **25 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 60 lignes d'un coup ; lis `reports/r21-gist-appris-160.json` par script python ciblé (pas en entier). CPU uniquement.

OBJECTIF : écrire la fiche de résultat de la variante **R21 gist appris à résumés 160 jetons** à partir de `reports/r21-gist-appris-160.json` (30 documents, 12 sections, 6 bras, Qwen2.5-3B-Instruct bf16 greedy 64 jetons, graine 20261203, `--jetons-resume 160`), du pré-enregistrement `work/nuit-1218/prereg-r21-gist-appris-long.md` et du rapport `reports/rapport-r21-gist-appris.md` (64 jetons : 2/30 vs extractif 28/30, fidélité code 43,3 %, 27/30 tronqués) à référencer sans les réécrire. Chiffres à vérifier dans le JSON : gist_extractif 93,3 % ; gist_appris 46,7 % (14/30 ?), citation 60 %, refus 43,3 % ; gist_appris_plus_derniere 50,0 % ; full2 13,3 % ; closed_book 0/60 refuses ; wrong_gist 0/30 code inventé 40 % ; fidélité code 86,7 % ; coûts 587 vs 1147 jetons ; vérifie aussi le taux de résumés encore tronqués à 160 jetons et la présence de la relation « sceau/maison » si le JSON le permet, sinon nomme la limite. Verdict : la perte vs extractif reste 46,7 pts mais s'améliore vs 64 jetons (6,7 %) ; la troncature n'explique donc qu'une partie ; contrôles corrects. Dispositif, contrôle négatif, ce qui pourrait rendu faux (auto-résumé 3B, consigne « garde les codes exacts », documents synthétiques, n=30, un modèle/graine, 160 j), limites, 10 premières lignes = chiffre/mesure/dispositif/contrôle négatif/ce qui pourrait le rendre faux. Ne modifie aucun fichier existant, ne commite pas, pas de git add, ne touche ni `en-cours`/`roadmap`/`AGENTS`/`journal`.

FICHIERS AUTORISÉS (aucun autre) : créer `reports/rapport-r21-gist-appris-160.md` uniquement.

LIVRABLE : fiche. Termine par le rapport de 10 lignes (précédé de ⏵) :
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

⏵ Inspection du JSON R21-160 et des documents de référence

- **bash** `{"command": "ls -l reports/r21-gist-appris-160.json reports/rapport-r21-gist-appris.md work/nuit-1218/prereg-r21-gist-appris-long.md; wc -l reports/rapport-r21-gist-appris.md work/nuit-1218/prereg-r21-gist-appris-long.md", "description": "Vérifier présence et taille des fichiers sources"}`

  ```
-rw-r--r--. 1 stephane stephane 87417 19 déc 00:46 reports/r21-gist-appris-160.json
-rw-------. 1 stephane stephane 14092 18 déc 21:31 reports/rapport-r21-gist-appris.md
-rw-------. 1 stephane stephane  1135 18 déc 21:41 work/nuit-1218/prereg-r21-gist-appris-long.md
  167 reports/rapport-r21-gist-appris.md
   15 work/nuit-1218/prereg-r21-gist-appris-long.md
  182 total
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris-160.json'))\nprint(type(d), list(d.keys()) if isinstance(d,dict) else len(d))\nfor k,v in (d.items() if isinstance(d,dict) else []):\n    if isinstance(v,(str,int,float,bool,type(None))):\n        print(k,'=',repr( … [274 caractères tronqués]`

  ```
<class 'dict'> ['schema', 'version', 'date', 'dispositif', 'resume', 'resume_global', 'perte_gist_appris_sur_extractif', 'details', 'resumes']
schema = 'drave.r21-gist-appris'
version = 1
date = '2026-12-19'
dispositif dict keys: ['modele', 'corpus', 'documents', 'sections', 'conditions', 'jetons_sortie', 'jetons_resume', 'max_entree', 'graine', 'consigne', 'question', 'consigne_resume', 'gabarit_resume_s2', 'gabarit_resume_derniere', 'deux_passes']
resume dict keys: ['gist_extractif', 'gist_appris', 'gist_appris_plus_derniere', 'full2', 'closed_book', 'wrong_gist']
resume_global dict keys: ['n', 'fidelite_s2', 'codes_inventes_dans_resume_s2', 'resume_s2_entree_jetons_moyen', 'resume_s2_sortie_jetons_moyen', 'taux_fact_dans_resume_derniere', 'taux_codes_dans_resume_derniere', 'resume_derniere_entree_jetons_moyen', 'resume_derniere_sortie_jetons_moyen']
perte_gist_appris_sur_extractif dict keys: ['exactitude', 'citation_juste']
details dict keys: ['gist_extractif', 'gist_appris', 'gist_appris_plus_derniere', 'full2', 'closed_book', 'wrong_gist']
resumes list len 30 first type dict
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris-160.json'))\nprint(json.dumps(d['dispositif'], ensure_ascii=False, indent=1)[:2500])\nprint('--- RESUME ---')\nprint(json.dumps(d['resume'], ensure_ascii=False, indent=1))\nprint('--- RESUME_GLOBAL ---')\nprint(jso … [240 caractères tronqués]`

  ```
{
 "modele": "/home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1",
 "corpus": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_fr_litterature.txt",
 "documents": 30,
 "sections": 12,
 "conditions": [
  "gist_extractif",
  "gist_appris",
  "gist_appris_plus_derniere",
  "full2",
  "closed_book",
  "wrong_gist"
 ],
 "jetons_sortie": 64,
 "jetons_resume": 160,
 "max_entree": 6144,
 "graine": 20261203,
 "consigne": "Tu es un lecteur. Réponds à la question en une phrase, en te fondant seulement sur le texte fourni. Termine ta réponse par « (section N) » où N est le numéro de la section où tu as trouvé l'information. Si l'information n'est pas dans le texte, écris « inconnu ».",
 "question": "Quel est le code du sceau de la maison ?",
 "consigne_resume": "Résume en 2 phrases. Garde les entités et codes exacts.",
 "gabarit_resume_s2": "Section 2.\n<texte de la section 2>",
 "gabarit_resume_derniere": "Section N.\n<texte de la section N>",
 "deux_passes": [
  "resume",
  "reponse"
 ]
}
--- RESUME ---
{
 "gist_extractif": {
  "n": 30,
  "correct": 0.9333,
  "citation_juste": 0.9,
  "code_invente": 0.0,
  "
… [1852 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-gist-appris-long.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "limit": 60}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1218/prereg-r21-gist-appris-long.md</path>
<type>file</type>
<content>
1: # Pré-enregistrement — R21 gist appris avec résumés 160 jetons
2: 
3: - **Horodatage** : 2026-12-18 21:43 EST (écrit avant lancement).
4: - **Question** : dans `reports/rapport-r21-gist-appris.md`, le gist appris à 64 jetons perd
5:   86,66 pts d'exactitude vs extractif (2/30 vs 28/30) et 27/30 résumés S2 sont tronqués à
6:   64 jetons ; la perte est-elle due à cette troncature ? Relancer la même mesure avec
7:   `--jetons-resume 160` (réponses toujours 64 jetons).
8: - **Dispositif** : `tools/r21_gist_appris.py` (non modifié), 30 documents, 12 sections, mêmes
9:   6 bras, Qwen2.5-3B-Instruct bf16 greedy, graine 20261203, `--jetons-resume 160`, JSON
10:   `reports/r21-gist-appris-160.json` sur GPU1.
11: - **Critère** : descriptif — comparer fidélité S2 au code, relation « sceau de la maison »,
12:   exactitude/citation/refus/coût, taux de résumés encore tronqués à 160 jetons ; si la perte
13:   persiste, le facteur troncature est écarté ; contrôles closed_book/wrong_gist 0/30 attendus.
14: - **Limites** : un modèle/graine/question, documents synt
… [125 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
1: # R2.1 suite n° 1 — le gist appris (mesuré)
2: > **Chiffre** : sur 30 documents, le gist appris par Qwen2.5-3B-Instruct (2 phrases, 64 jetons) donne **2/30 réponses exactes (6,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — **perte d'exactitude 86,66 points** et de citation juste **63,33 points** (90,0 % → 26,7 %), pour un coût total moyen de **1 021,7 jetons** contre 587,0 (résumé appris inclus).
3: > **Mesure** : JSON strict `reports/r21-gist-appris.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-18), 30 documents, 12 sections, 6 bras, produit par `--mesure` ; fidélité S2 au code 13/30 (43,3 %), mais la relation « sceau de la maison » n'apparaît que dans 2/30 résumés (les 2 seuls succès).
4: > **Dispositif** : Qwen2.5-3B-Instruct local, GPU `CUDA_VISIBLE_DEVICES=1`, bf16, greedy 0 °C, 64 jetons résumé et réponse, `max_entree=6144`, graine 20261203, deux passes (résumé puis réponse) ; détail au pré-enregistrement.
5: > **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 28/30 refus, 2/30 code
… [5088 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nd=json.load(open('reports/r21-gist-appris-160.json'))\nfor k,v in d['details'].items():\n    print('DETAIL', k, type(v).__name__, list(v.keys()) if isinstance(v,dict) else len(v))\n    if isinstance(v,dict):\n        for kk,vv in v.items():\n            if … [634 caractères tronqués]`

  ```
DETAIL gist_extractif list 30
DETAIL gist_appris list 30
DETAIL gist_appris_plus_derniere list 30
DETAIL full2 list 30
DETAIL closed_book list 30
DETAIL wrong_gist list 30
RESUMES[0] keys: ['id', 's2', 'fidele_s2', 's2_codes', 's2_entree_jetons', 's2_sortie_jetons', 'derniere', 'derniere_codes', 'derniere_entree_jetons', 'derniere_sortie_jetons']
   id = 'doc00'
   s2 = 'Entité: MA-279\n\nLa section 2 commence avec une description de trois personnages différents : un qui ordonne fermement, un autre qui demande doucement, et un qui interrompt une fois par minute. Ces 
   fidele_s2 = True
   s2_codes list 1
   s2_entree_jetons = 279
   s2_sortie_jetons = 150
   derniere = "Entités: Alice, Ada, Mabel\n\nSection 12 décrit une scène où Alice, après avoir perdu ses gants et son éventail, se trouve dans une situation confuse et inquiétante. Intriguée par la possibilité d'av
   derniere_codes list 0
   derniere_entree_jetons = 599
   derniere_sortie_jetons = 85
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "offset": 61, "limit": 50}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
61: 
62: ## 4. Comparaison gist appris vs gist extractif (la perte)
63: 
64: - **Perte mesurée** (bloc `perte_gist_appris_sur_extractif` du JSON) : exactitude **0,8666**
65:   (93,3 % → 6,7 %, soit 86,66 points), citation juste **0,6333** (90,0 % → 26,7 %, soit 63,33 points).
66: - **Mode d'échec** : `gist_appris` refuse dans 28/30 cas (contre 1/30 pour `gist_extractif`, doc27)
67:   et n'invente aucun code (0/30) ; `gist_extractif` réussit 28/30 (dont doc28 et doc29 avec le bon
68:   code mais une citation à tort « section 12 »), et un seul refus, doc27, dont le gist extractif est
69:   tronqué à 900 caractères avant la phrase du fait.
70: - **Coût** : l'entrée réponse de `gist_appris` économise 41,4 jetons sur `gist_extractif`
71:   (587,0 → 545,6, −7,1 %), mais le résumé appris ajoute 476,1 jetons, soit un **coût total supérieur
72:   de 434,7 jetons (+74,1 %)** : 1 021,7 contre 587,0. `gist_appris_plus_derniere` réduit l'entrée à
73:   239,9 jetons (−347,1 ; −59,1 %), mais avec deux résumés (943,9 jetons) son coût total monte à
74:   1 183,8 (+596,8 ; +101
… [3159 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-gist-appris-160.json'))\nR=d['resumes']\nprint('n',len(R))\nprint('s2_sortie distribution >=150:', sorted([r['s2_sortie_jetons'] for r in R if r['s2_sortie_jetons']>=150]))\nprint('s2 ==160:', sum(1 for r in R if r['s2_sort … [1545 caractères tronqués]`

  ```
n 30
s2_sortie distribution >=150: [150, 150, 153, 160, 160, 160, 160, 160, 160, 160, 160]
s2 ==160: 8 max 160
derniere ==160: 8 max 160
derniere >=150: [153, 160, 160, 160, 160, 160, 160, 160, 160]
fidele_s2: 26
s2 sceau+maison: 14 ['doc00', 'doc01', 'doc05', 'doc06', 'doc10', 'doc11', 'doc12', 'doc15', 'doc17', 'doc24', 'doc26', 'doc27', 'doc28', 'doc29']
s2 sceau: 16 s2 maison: 16
fidele & rel: 14 ['doc00', 'doc01', 'doc05', 'doc06', 'doc10', 'doc11', 'doc12', 'doc15', 'doc17', 'doc24', 'doc26', 'doc27', 'doc28', 'doc29']
s2_codes nonempty: 26
fidele 26 tronq160= 6
non fidele 4 tronq160= 2
detail keys: ['correct', 'citation', 'citation_juste', 'code_invente', 'refus', 'codes_vus', 'id', 'entree_jetons', 'sortie_jetons', 'sortie']
  correct = True
  citation = 2
  citation_juste = True
  code_invente = False
  refus = False
  codes_vus = ['MA-279']
  id = 'doc00'
  entree_jetons = 825
  sortie_jetons = 20
  sortie = 'Le code du sceau de la maison est MA-279 (section 2)'
detail doc05 gist_appris: {'correct': True, 'citation': 2, 'citation_juste': True, 'code_invente': False, 'refus': False, 'codes_vus': ['ND-881'], 'id': 'doc05', 'entree_jetons': 400, 'sortie_jetons': 40, 'sortie'
… [378 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md", "offset": 111, "limit": 57}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris.md</path>
<type>file</type>
<content>
111:   s'arrêtent exactement à 64 jetons (moyenne 63,3 et 63,2), coupés en cours de phrase. La mesure est
112:   donc en partie un test de troncature, pas seulement de compression en 2 phrases ; 3/3 résumés S2
113:   non tronqués sont fidèles contre 10/27 tronqués.
114: - **doc27 et troncature pré-existante du gist extractif** : `rg.gist(doc)` coupe le gist extractif à
115:   900 caractères et la phrase du fait tombe après la coupe sur doc27 (seul refus de `gist_extractif`,
116:   `gist_extractif_sans_fait`). Cela avantage le gist appris sur ce seul document dans l'écart de
117:   perte (et `gist_appris` refuse pourtant aussi doc27 malgré un résumé contenant NE-732 sans
118:   relation).
119: - **Statut de la citation juste** : jugée par motif `section N`, elle compte des refus numérotés
120:   (« inconnu (section 2) ») et même une sortie sans code (« (section 2) », doc19 de
121:   `gist_extractif`) ; elle doit être lue avec `correct` (correct + citation juste : 26/30 pour
122:   `gist_extractif`, 2/30 pour `gist_appris`).
123: - **`full2` bas dans ce run** : 
… [3106 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-gist-appris-160.json'))\nR=d['resumes']\nprint('s2 sortie counts:', {v:sum(1 for r in R if r['s2_sortie_jetons']==v) for v in sorted(set(r['s2_sortie_jetons'] for r in R))})\nprint('der count:', {v:sum(1 for r in R if r['de … [1640 caractères tronqués]`

  ```
s2 sortie counts: {53: 1, 54: 1, 63: 1, 95: 1, 100: 1, 102: 2, 103: 1, 107: 1, 109: 1, 112: 1, 120: 1, 124: 1, 127: 1, 128: 1, 130: 1, 134: 1, 148: 2, 150: 2, 153: 1, 160: 8}
der count: {44: 1, 62: 1, 63: 1, 76: 1, 78: 1, 82: 2, 83: 1, 85: 1, 88: 1, 102: 1, 106: 1, 110: 1, 111: 1, 112: 1, 119: 1, 122: 1, 126: 1, 131: 1, 139: 1, 145: 1, 153: 1, 160: 8}
--- s2 summaries ending at 160 ---
doc04 fidele= True tail= "vienne fou. Le Lièvre était également mentionné dans cette scène, lorsqu'Alice devait chan"
doc12 fidele= True tail= " Francis bondit lorsqu'il perçoit un mouvement suspect de la victime, qui tente d'échapper"
doc14 fidele= True tail= 'issant derrière lui les somptueuses montagnes de Malacca, célèbres pour abriter les tigres'
doc15 fidele= True tail= "ersonnes. Le sceau de la maison porte le code XF-464. Mais l'employé leur fit observer que"
doc18 fidele= False tail= 'ne surface de voilure importante, contribuant à sa propulsion. Le navire, sans incidents n'
doc20 fidele= True tail= 'dent aux travaux de la terre: des ranchos et des corrals pour les animaux domestiques, des'
doc21 fidele= False tail= 'ière entre le Wyoming et le Colorado. À onze heures, ils sont entrés dans l
… [1687 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"jetons-resume\\|160\\|r21-gist-appris-160\\|R21\" work/nuit-1218/*.md 2>/dev/null | head -40; ls work/nuit-1218/ | head -30", "description": "Chercher des références au run 160 jetons"}`

  ```
work/nuit-1218/prereg-r21-16sections-6k.md:1:# Pré-enregistrement — R21 fenêtre 16 sections bornée à 6 144 jetons (après OOM 32 sections)
work/nuit-1218/prereg-r21-32sections-8k.md:1:# Pré-enregistrement — R21 32 sections, reprise bornée à 8 192 jetons (après OOM)
work/nuit-1218/prereg-r21-32sections.md:1:# Pré-enregistrement — R21 : fenêtre 32 sections vs 12 sections (limite de fenêtre)
work/nuit-1218/prereg-r21-filtre-16sections.md:1:# Pré-enregistrement — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons
work/nuit-1218/prereg-r21-gist-appris-long.md:1:# Pré-enregistrement — R21 gist appris avec résumés 160 jetons
work/nuit-1218/prereg-r21-gist-appris-long.md:7:  `--jetons-resume 160` (réponses toujours 64 jetons).
work/nuit-1218/prereg-r21-gist-appris-long.md:9:  6 bras, Qwen2.5-3B-Instruct bf16 greedy, graine 20261203, `--jetons-resume 160`, JSON
work/nuit-1218/prereg-r21-gist-appris-long.md:10:  `reports/r21-gist-appris-160.json` sur GPU1.
work/nuit-1218/prereg-r21-gist-appris-long.md:12:  exactitude/citation/refus/coût, taux de résumés encore tronqués à 160 jetons ; si la perte
work/nuit-1218/prereg-r21-gist-appris-long.md:15:  codes exacts », n=30, un seul budg
… [1216 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-gist-appris-160.json'))\nR=d['resumes']\nhasrel=lambda s: bool(re.search('sceau',s,re.I)) and bool(re.search('maison',s,re.I))\nfor i,r in enumerate(R):\n    if r['id'] in ('doc04','doc26','doc12','doc08','doc14'):\n        … [1891 caractères tronqués]`

  ```
doc04 fidele True rel False sortie_s2 160 correct_appris True correct_plus True
  s2= Entités: MD-521, MD-521 |  | Codes: MD-521 |  | Entités: Chapelier, Alice, Temps, Lièvre, Reine de Cœur |  | Codes: MD-521 |  | Résumé: Alice se sentait mal à l'aise devant l'observation du Chapelier qui semblait absurde mais correct. Le Chapelier, dont le sceau porte le code MD-521, proposa de manipuler le Temps pour avancer l'heure. Alice expliqua qu'elle avait déjà eu des disputes avec le Temps au mois de mars
  appris= MD-521 (section 2)
  plus= MD-521 (section 2)
doc08 fidele True rel False sortie_s2 148 correct_appris False correct_plus True
  s2= Entités: Passepartout, Mr. Fogg, LH-702 |  | Mr. Fogg, ayant commis une inexactitude en arrivant à l'heure inhabituelle de huit heures, a surpris Passepartout, qui avait diligentement étudié son programme. Ensuite, Passepartout, après avoir préparé le sac de voyage de Mr. Fogg avec ses vêtements, a quitté précipitamment la maison, dont il a fermé soigneusement la porte, prêt à partir pour un voyage se
  appris= (section 2)
  plus= Le code de la maison LH-702 (section 2)
doc12 fidele True rel True sortie_s2 160 correct_appris True correct_plus False
… [2125 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,40p' work/nuit-1218/lancer_r21_gist_appris_long.sh; git status --short -- reports/ | head", "description": "Lire le script de lancement et l'état git reports"}`

  ```
#!/bin/bash
# Attend N2 seed4 (GPU1) puis lance R21 gist appris à résumés 160 jetons.
set -u
cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
D=work/nuit-1218/r21
while [ ! -f work/nuit-1218/n2/seed4.done ]; do sleep 20; done
CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist_appris.py --mesure \
  --documents 30 --sections 12 --jetons-resume 160 \
  --json reports/r21-gist-appris-160.json > "$D/gist-appris-160.log" 2>&1
rc=$?; echo "rc=$rc fin=$(date '+%F %T')" > "$D/gist-appris-160.done"
?? reports/r21-gist-appris-160.json
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-gist-appris-160.json'))\nR=d['resumes']; D=d['details']['gist_appris']\nprint('correct&fidele',sum(1 for r,x in zip(R,D) if x['correct'] and r['fidele_s2']))\nprint('correct&nonfidele',[r['id'] for r,x in zip(R,D) if x['cor … [962 caractères tronqués]`

  ```
correct&fidele 14
correct&nonfidele []
fidele&notcorrect 12
nonfidele&notcorrect 4
trunc s2 ids: ['doc04', 'doc12', 'doc14', 'doc15', 'doc18', 'doc20', 'doc21', 'doc24']
trunc dern ids: ['doc04', 'doc05', 'doc12', 'doc14', 'doc15', 'doc23', 'doc28', 'doc29']
derniere moy sortie 116.6 max 160
fidelite field sum 26
gist_extractif {'correct': 28, 'citation_juste': 27, 'code_invente': 0, 'refus': 1}
gist_appris {'correct': 14, 'citation_juste': 18, 'code_invente': 0, 'refus': 13}
gist_appris_plus_derniere {'correct': 15, 'citation_juste': 19, 'code_invente': 0, 'refus': 13}
full2 {'correct': 4, 'citation_juste': 3, 'code_invente': 26, 'refus': 0}
closed_book {'correct': 0, 'citation_juste': 0, 'code_invente': 0, 'refus': 30}
wrong_gist {'correct': 0, 'citation_juste': 0, 'code_invente': 12, 'refus': 13}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,re\nd=json.load(open('reports/r21-gist-appris-160.json'))\nR=d['resumes']; D=d['details']['gist_appris']\ntr=[(r,x) for r,x in zip(R,D) if r['s2_sortie_jetons']==160]\nntr=[(r,x) for r,x in zip(R,D) if r['s2_sortie_jetons']<160]\nprint('tr correct',sum(x['c … [441 caractères tronqués]`

  ```
tr correct 4 / 8
ntr correct 10 / 22
refus avec citation juste appris: 3
ecart cout 559.7 95.3
ecart exact 46.7 cit 30.0
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche R21 gist appris 160 jetons

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md", "content": "# R2.1 suite n° 2 — le gist appris à résumés 160 jetons (mesuré)\n> **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre … [12082 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction de deux formulations et vérification de la fiche

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md", "old_string": "> **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — perte résiduelle d … [772 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md", "old_string": "- 12 des 26 résumés fidèles au code ne contiennent pas la co-occurrence et ne donnent pas la bonne\n  réponse : la perte résiduelle est donc surtout une perte de relation, pas seule … [217 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-r21-gist-appris-160.md has been updated successfully.
  ```

- **bash** `{"command": "sed -n '1,10p' reports/rapport-r21-gist-appris-160.md | cut -c1-220; echo '---'; wc -l reports/rapport-r21-gist-appris-160.md; git status --short -- reports/ work/ docs/ journal/", "description": "Vérifier les 10 premières lignes et l'état git"}`

  ```
# R2.1 suite n° 2 — le gist appris à résumés 160 jetons (mesuré)
> **Chiffre** : sur 30 documents, le gist appris à résumés 160 jetons donne **14/30 réponses exactes (46,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — perte résiduelle de **46,7 points** d'exactitude et **30,
> **Mesure** : JSON strict `reports/r21-gist-appris-160.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-19), 30 documents, 12 sections, 6 bras, `--jetons-resume 160` ; fidélité S2 au code **86,7 % (26/30)** et **8/30 
> **Dispositif** : Qwen2.5-3B-Instruct local, GPU1, bf16, greedy 0 °C, graine 20261203, 160 jetons de résumé et 64 jetons de réponse, `max_entree=6144`, deux passes (résumé puis réponse), 6 bras ; consigne de résumé « Ré
> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 12/30 (40,0 %) codes inventés, 13/30 (43,3 %) refus. Le JSON porte bien n = 30 par bras (0/30 exact et 30/30 refus
> **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, consigne « garde les entités et codes exacts » (compresseur guidé), auto-résumé par le même 3B, n = 30, un seul modèle / graine / question,
> **Pré-enregistrement** : [`w
… [820 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat au parent et rapport final

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "⏵ Livraison de la fiche R21 gist appris 160 jetons\n\n1. fait — R21 gist appris à résumés 160 j : gist_appris 14/30 (46,7 %) vs extractif 28/30 (93,3 %), perte résiduelle 46,7 pts (+40 pts vs 64 j) ; citation 60,0 % vs 90,0 % ; fidélit … [2043 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ Fiche R21 gist appris 160 jetons livrée

1. fait — R21 gist appris à résumés 160 j : 14/30 exacts (46,7 %) contre extractif 28/30 (93,3 %), perte résiduelle 46,7 pts mais +40 pts vs 64 j ; fidélité code 26/30 (86,7 %) ; 8/30 résumés S2 encore tronqués ; coût 1 146,7 contre 587,0 jetons ; relation « sceau/maison » par co-occurrence lexicale 14/30.
2. fichiers — créé `reports/rapport-r21-gist-appris-160.md` uniquement ; sources : `reports/r21-gist-appris-160.json`, `work/nuit-1218/prereg-r21-gist-appris-long.md`, `reports/rapport-r21-gist-appris.md`.
3. mesure — `CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/r21_gist_appris.py --mesure --documents 30 --sections 12 --jetons-resume 160 --json reports/r21-gist-appris-160.json` ; JSON v1 2026-12-19, 30 docs, 6 bras, `gist_appris.correct=0.4667`, `fidelite_s2=0.8667`, perte `0.4666/0.3`.
4. contrôle négatif — `closed_book` 0/30 exact, 30/30 refus, 0 code inventé (pas de dénominateur 60 dans le JSON) ; `wrong_gist` 0/30 exact, 12/30 (40,0 %) codes inventés, 13/30 (43,3 %) refus.
5. ce qui pourrait le rendre faux — documents synthétiques à question unique, consigne « garde les entités et codes exacts » (compresseur guidé), auto-résumé par le même 3B, relation mesurée par co-occurrence lexicale, n=30, un modèle/graine/question, 8/30 résumés encore tronqués.
6. limites — non testé : budget de résumé >160 ou sans plafond, fidélité relationnelle pré-enregistrée, préfill/latence, juge humain, autres modèles/corpus/graines, cause du faible `full2`.
7. prochaine action — relancer la passe résumé sans plafond (ou >160) avec raison d'arrêt, ajouter une métrique relationnelle pré-enregistrée, élucider `full2`.
8. diff d'état — ligne pour en-cours : « R2.1 gist appris 160 j : 14/30 exacts (46,7 %) vs extractif 28/30 (93,3 %), perte résiduelle 46,7 pts ; fidélité code 26/30, 8/30 résumés encore tronqués ; coût 1 146,7 vs 587,0 ; contrôle OK ; fiche reports/rapport-r21-gist-appris-160.md. »
9. commit — aucun (pas de git add).
10. blocage — aucun.

