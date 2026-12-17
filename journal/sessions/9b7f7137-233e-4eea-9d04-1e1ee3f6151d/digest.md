# Session DSH — relecture

- identifiant : `9b7f7137-233e-4eea-9d04-1e1ee3f6151d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 10:04:50
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~35 min : mettre à jour la documentation d'implémentation pour les résultats du 17/12 (preuve moteur Python+Rust, adaptateur N1Neural, surface neutre, et catalogue des nouvelles fiches) SANS dépasser les budgets.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas le code ni les autres rapports/docs. Fichiers autorisés UNIQUEMENT : docs/implantation/format-rsn.md, docs/implantation/modele-natif-3-niveaux.md, reports/README.md. Ne tue aucun processus.

À FAIRE :
1. Lire reports/rapport-rsn-preuve.md, reports/rapport-rsn-preuve-rust.md, reports/rsn-preuve.json, reports/rsn-preuve-rust.json, reports/rapport-n1-neural-adapter.md, reports/n1-neural-adapter.json, reports/rapport-n1-surface-v2.md, reports/n1-surface-v2.json, et docs/implantation/format-rsn.md + docs/implantation/modele-natif-3-niveaux.md.
2. Mettre à jour docs/implantation/format-rsn.md (§6–7 et tableau des kinds) : le bloc `preuve` est désormais exécuté par le moteur Python (`rsn_blocs.py`, `drvm_infere.py`, manifeste) et par le Rust (`drave-core --rsn-preuve`, `--rsn-entree --rsn-blocs preuve`, composition identite,flou,preuve) ; parité Python/Rust 42/42 verdict+code+preuve+trace, 36/36 altérées, 6/6 refus typés, 3/3 articles DUDH document identique octet pour octet, RSN lié par sha256 ; refus nommés (PREUVE_CLE, RSN_PREUVE_RUST retiré, RSN_ENTREE, RSN_HASH, RSN_BLOC) ; ce qui reste pour v14 (audit : chef sous le lexique, checkpoint sérialisé/adaptateur/calibration manquants ; ne pas dire que v14 est fait) ; mettre à jour la phrase « le moteur ne fait pas encore » en conséquence. Rester concis (respecter le budget docs ; pas de nouveaux gros blocs).
3. Mettre à jour docs/implantation/modele-natif-3-niveaux.md (guide) : ajouter une section courte « N1 neural : adaptateur et repli » (tools/n1_neural_adapter.py, N1Neural, 8/8, default inchangé, 9/61 exact 14,75 % F1 0,431 sur le checkpoint naturel gabarits+mix, 8/61 en décodage contraint, 2/28 naturel avec 2 replis, pas défaut) et « Surface neutre » (tools/n1_surface_neutre.py, 0 langue/span/surface dans le corps neutre, 171/171 prédications conservées, miroir sémantique 28/64 inchangé, annotation assistée 64/64 mais ce n'est pas sémantique) ; liens vers les fiches ; ne pas écraser les infos existantes.
4. reports/README.md : il est actuellement à ~2693 mots (budget 2800, ne pas dépasser 2795). Ajouter de façon très condensée (1 ligne de groupe ou quelques lignes) les nouvelles fiches du 17/12 : rapport-rsn-preuve.md, rapport-rsn-preuve-rust.md, rapport-n1-neural-adapter.md, rapport-n1-surface-v2.md, rapport-n1-neural-decode.md, rapport-n4-9-regles-analogues.md, rapport-porte-n2-repin.md, palier1-critere-v4.md, rapport-palier1-critere-v4-confirmation.md, rapport-n6-7-ocr-fr.md, rapport-n2-plongement.md, rapport-integration-traductions-de.md, dossier-decisions-2026-12-17.md — sans casser les liens ni les entrées récentes existantes ; si nécessaire condenser ailleurs pour rester sous budget. Ne pas ajouter de ligne pour des fiches qui n'existent pas.
5. Valider : `python3 tools/taille_documents.py` (reports/README ≤ 2800 ; Signale T0 sans modifier en-cours), `python3 tools/revue_documentation.py` (si compteurs en-cours rouge à cause de fiches ajoutées par d'autres, ne touche pas en-cours, signale), `bash tools/porte-document.sh`, `bash tools/porte-tableaux.sh`, `python3 tools/verifier_liens.py` si présent.

Livrable final : diff résumé, compteurs mots avant/après, validations, éventuels points non intégrés. Sois concis.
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

⏵ Reading the 17/12 reports and target docs before editing.

- **bash** `{"command": "wc -w reports/README.md docs/implantation/format-rsn.md docs/implantation/modele-natif-3-niveaux.md reports/rapport-rsn-preuve.md reports/rapport-rsn-preuve-rust.md reports/rsn-preuve.json reports/rsn-preuve-rust.json reports/rapport-n1-neural-adapter.md reports/n1-neural-adapter.json r … [235 caractères tronqués]`

  ```
2693 reports/README.md
  2145 docs/implantation/format-rsn.md
  1501 docs/implantation/modele-natif-3-niveaux.md
  2576 reports/rapport-rsn-preuve.md
  1701 reports/rapport-rsn-preuve-rust.md
   475 reports/rsn-preuve.json
   843 reports/rsn-preuve-rust.json
   367 reports/rapport-n1-neural-adapter.md
    99 reports/n1-neural-adapter.json
  1496 reports/rapport-n1-surface-v2.md
  2578 reports/n1-surface-v2.json
 16474 total
-rw-r--r--. 1 stephane stephane     238 22 nov 05:19 banc-612-palier1-3k.json
-rw-r--r--. 1 stephane stephane     236 22 nov 04:43 banc-612-palier1.json
-rw-r--r--. 1 stephane stephane     468 12 déc 17:54 consommation-n1.json
-rw-r--r--. 1 stephane stephane     965 20 nov 09:44 corpus-epingle-palier1.json
-rw-r--r--. 1 stephane stephane    2469 20 nov 23:04 corpus-wiki-fr-palier1.json
-rw-r--r--. 1 stephane stephane    2260 17 déc 09:14 dossier-decisions-2026-12-17.json
-rw-r--r--. 1 stephane stephane    5278 17 déc 09:14 dossier-decisions-2026-12-17.md
-rw-r--r--. 1 stephane stephane   16323 27 nov 15:58 format-rsn.json
-rw-r--r--. 1 stephane stephane    2702 17 déc 09:07 integration-traductions-de.json
-rw-r--r--. 1 stephane stephane     981 17 déc 09:29 n1-n
… [4090 caractères tronqués]
  ```

- **read** `{"file_path": "docs/implantation/format-rsn.md"}`
- **read** `{"file_path": "docs/implantation/modele-natif-3-niveaux.md"}`
- **read** `{"file_path": "reports/rapport-rsn-preuve.md", "limit": 220}`
- **read** `{"file_path": "reports/rapport-rsn-preuve-rust.md", "limit": 220}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md</path>
<type>file</type>
<content>
1: # Le format RSN v0 — le corps exact, l'annotation floue, deux identités
2: 
3: > **Ce que ce document est.** La **spécification** du format qui fait voyager le « sens » entre les
4: > blocs de Drave : un **corps exact** (comptes d'atomes, ordre, niveaux), une **annotation floue**
5: > (degrés, confiance, inconnu, langue), et **deux identités** (le produit de premiers du sac, le hash
6: > du corps). C'est le contrat de [`trois-mondes.md`](../theorie/trois-mondes.md) § 4–5, rendu
7: > **sérialisable, versionné, refusable et rejouable**. L'implémentation de référence est
8: > [`tools/rsn_codec.py`](../../tools/rsn_codec.py) ; la mesure est dans
9: > [`reports/rapport-format-rsn.md`](../../reports/rapport-format-rsn.md).
10: >
11: > **Statut** : **v0, implémenté et exécuté par les deux moteurs.** Le moteur DRVM refuse un
12: > `rsn` invalide (`--rsn`, N6.6c), **exécute les blocs `identite` et `flou`** sur un texte
13: > (`--rsn-texte`/`--rsn-fichier`, `--rsn-blocs`, N6.6f), **lit et valide la section optionnelle
14: > `rsn` du manifeste** (Python `tools/drvm.py` e
… [13520 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/modele-natif-3-niveaux.md</path>
<type>file</type>
<content>
1: # Le modèle natif à trois niveaux — guide d'utilisation
2: 
3: > **Ce que ce document est.** Le **guide d'utilisation** du modèle natif à trois niveaux
4: > (`tools/modele_natif_3niveaux.py`) : son contrat, son API, ses commandes, ses mesures et ses
5: > limites. La **théorie** est dans [`modele-natif.md`](../theorie/modele-natif.md) (surface,
6: > RSN, pensée) et [`rsn-3-niveaux.md`](../theorie/rsn-3-niveaux.md) (noyau, faits,
7: > affirmations) ; les **chiffres** sont dans
8: > [`reports/rapport-modele-natif-3-niveaux.md`](../../reports/rapport-modele-natif-3-niveaux.md)
9: > et [`reports/rapport-n1-surface.md`](../../reports/rapport-n1-surface.md).
10: 
11: ## 1. Ce que c'est
12: 
13: **Prérequis** : Python 3.10+ et le sous-module `tools/structures` (les rôles `agent`/`patient`/
14: `predicat` du bloc de langue viennent de ses règles ; sans lui, le bloc rend des rôles
15: génériques et le banc échoue — prérequis testé sur une archive à froid).
16: 
17: Un **modèle natif hybride** (blocs classiques déterministes, sans LLM, sans GPU, sans réseau)

… [10432 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-preuve.md</path>
<type>file</type>
<content>
1: # N6.6f — le bloc `preuve` dans le moteur Python, la parité 42/42 avec le bloc séparé, et le chef v14 audité
2: 
3: > **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
4: > **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Python** —
5: > `tools/rsn_blocs.py` (`--preuve`, `executer_preuve`) et `tools/drvm_infere.py`
6: > (`--rsn-preuve`, `--preuve-fichier`, `--rsn-blocs identite,flou,preuve`) — avec **42/42**
7: > accords (verdict **et** code) avec `tools/bloc_preuve.py`, **36/36** preuves altérées
8: > rejetées, **42/42** rejeux identiques, les **6** codes de refus du contrat à parité, une clé
9: > inconnue refusée **`PREUVE_CLE`** (code 3), et la composition **`identite,flou,preuve`** qui
10: > laisse le document RSN **inchangé** (`4cfe5c19…`, `47651c6e…`, `c3b41454…`) tout en liant le
11: > verdict au `sha256` du document. **18/18 contrôles**. Coût moyen du bloc : **4,38 ms**.
12: > **Ce qui n'est pas livré** : le noyau CIC n'est **pas porté en Rust** — le kind `preuve` est
13: > déclarable par le manifeste
… [17137 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-rsn-preuve-rust.md</path>
<type>file</type>
<content>
1: # N6.6f suite — le noyau CIC porté en Rust : le bloc `preuve` exécuté par `drave-core`
2: 
3: > **Ligne de roadmap** : **N6.6f** (les trois mondes) · **Date** : 2026-12-17
4: > **Verdict** : ✅ **le bloc `preuve` est exécuté de bout en bout par le moteur Rust** —
5: > le noyau CIC-lite de `tools/verificateur_cic.py` est porté dans `drave-core/src/cic.rs`
6: > (format de de Bruijn canonique, portée, noyau bidirectionnel, conversion, corpus d'or
7: > embarqué) et branché dans `rsn_blocs.rs` / `main.rs` (`--rsn-preuve`,
8: > `--rsn-entree --rsn-blocs preuve`, composition `identite,flou,preuve`). **Parité
9: > Python↔Rust** : **42/42** entrées du corpus (verdict, code, JSON `preuve`, trace,
10: > rejeux identiques), **36/36** preuves altérées rejetées (parité de code et de trace),
11: > **6/6** refus typés du contrat, **12/12** refus du codec RSN dans le bloc, **3/3**
12: > compositions sur les articles DUDH 1–3 (document canonique **identique octet pour
13: > octet** à Python et **inchangé** par `preuve`, verdict `accepte`, `rsn_sha256` lié).
14: > `RSN_PREUVE_
… [11674 caractères tronqués]
  ```

- **read** `{"file_path": "reports/rapport-n1-neural-adapter.md"}`
- **read** `{"file_path": "reports/rapport-n1-surface-v2.md", "limit": 200}`
- **read** `{"file_path": "reports/README.md", "limit": 220}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-neural-adapter.md</path>
<type>file</type>
<content>
1: # N1 neural — adaptateur `N1Neural` avec repli classique, défaut inchangé
2: 
3: **Ligne N** · **Verdict** : ✅ l'adaptateur [`../tools/n1_neural_adapter.py`](../tools/n1_neural_adapter.py)
4: branche un checkpoint q28 comme N1 avec **repli automatique** sur `N1Surface` classique ; le
5: modèle à trois niveaux par défaut reste strictement inchangé (22/22 critères, holdout 20/20 + 3/3
6: chaînes). Sur les 61 phrases réelles, le meilleur checkpoint naturel (`q28_nat_grand_continue_mix_16000`)
7: donne **9/61 exact (14,75 %)**, parse **61/61**, F1 **0,4308**, sans repli ; sur 30 phrases
8: naturelles, **28 voies neurales / 2 replis** (sorties tronquées en UTF-8) → exact neurale seule
9: **2/28**, F1 neurale seule **0,2887**.
10: 
11: - **API** : `N1Neural(chemin_modele=None, device="cpu", langue="fr", max_octets=160, lot=16,
12:   degre=0.5, classique=None)` ; chargement paresseux (aucun import torch sans usage réel),
13:   mode dégradé explicite si checkpoint absent/illisible ; `encoder_texte(texte, source_id="")`
14:   compatible `N1Surface`, `encoder_texte
… [2080 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface-v2.md</path>
<type>file</type>
<content>
1: # N1 — projection neutre de la RSN v1 : la fuite de surface tombe à 0 dans les corps, le miroir sémantique reste **28/64**
2: 
3: > **Ligne de roadmap** : **N** (modèle natif à trois niveaux, N1 surface) · **Date** : 2026-12-17
4: > **Verdict** : ✅ **la projection neutre est opérante et déterministe** — sur les **64 phrases
5: > réelles** (59 fr + 5 en) du banc N1, les **171 prédications** sont conservées à l'identique
6: > (`171/171`, `64/64` phrases), et tous les faits de surface disparaissent des **corps** :
7: > `langue` **2 438/2 438 → 0/171**, spans/offsets **2 438 → 0**, faits de surface (`graphème`,
8: > `mot`, `pos`, …) **2 267 → 0**, texte source dans un corps **64/64 → 0/64**, reconstruction
9: > exacte par faits **64/64 → 0/64**. La surface est **déplacée** dans l'annotation séparée
10: > (`annotation.source` / `EtatNeutre.annotation_source`), hors corps et hors empreinte RSN.
11: > Les **tokens source** restent à **360/400 = 0,9000** dans les formes/cibles des prédications :
12: > c'est le contenu lexical des prédications, pas une métadonnée ; le
… [9490 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md</path>
<type>file</type>
<content>
1: # Les rapports — données intermédiaires et références
2: 
3: > **Ce dossier porte les résultats et les données**, jamais la documentation de référence
4: > (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
5: > [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).
6: 
7: > **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
8: > [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
9: >
10: > **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
11: > **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
12: > jamais en entier. Index exhaustif des fiches : [`INDEX.md`](INDEX.md).
13: 
14: ## Les fiches courantes
15: 
16: | fichier | ce qu'il porte |
17: |---|---|
18: | [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; LoRA por
… [20598 caractères tronqués]
  ```

- **bash** `{"command": "python3 -c \"\nimport json\nfor f in ['reports/rsn-preuve.json','reports/rsn-preuve-rust.json','reports/n1-neural-adapter.json']:\n    d=json.load(open(f))\n    print('===',f, list(d.keys()))\n    print(json.dumps(d, ensure_ascii=False)[:1800])\n    print()\n\"", "description": "Inspect … [26 caractères tronqués]`

  ```
=== reports/rsn-preuve.json ['schema', 'version', 'date', 'ligne', 'dispositif', 'preuve_python', 'composition_articles', 'refus_cli', 'rust', 'controles', 'controles_vrais']
{"schema": "drave.rsn-preuve", "version": 1, "date": "2026-12-17", "ligne": "N6.6f", "dispositif": {"moteur_python": "tools/drvm_infere.py --rsn-preuve / --preuve-fichier / --rsn-blocs", "bloc": "tools/rsn_blocs.py (bloc_preuve) au-dessus de tools/bloc_preuve.py:juger", "verificateur": "tools/verificateur_cic.py + tools/tests/cic/corpus_dor_cic_v1.json", "moteur_rust": "drave-core --rsn-entree (refus nomme RSN_PREUVE_RUST ; noyau CIC non porte)", "corpus": "data/udhr/articles.jsonl (eng, articles 1..3) pour la composition"}, "preuve_python": {"entrees_corpus": 42, "accords_avec_bloc_separe": 42, "verdicts": {"accepte": 36, "rejette": 6, "refus": 0}, "preuves_alterees_rejetees": 36, "alterees_parite_code": 36, "rejeux_identiques": 42, "refus_typés": {"malforme": {"obtenu": "PREUVE_ENTREE", "attendu": "PREUVE_ENTREE", "parite": true, "verdict": "refus"}, "decode": {"obtenu": "PREUVE_DECODE", "attendu": "PREUVE_DECODE", "parite": true, "verdict": "refus"}, "empreinte": {"obtenu": "PREUVE_EMPREINTE", "attendu": "P
… [3847 caractères tronqués]
  ```

- **bash** `{"command": "ls reports/rapport-n1-neural-decode.md reports/rapport-n4-9-regles-analogues.md reports/rapport-porte-n2-repin.md reports/palier1-critere-v4.md reports/rapport-palier1-critere-v4-confirmation.md reports/rapport-n6-7-ocr-fr.md reports/rapport-n2-plongement.md reports/rapport-integration- … [190 caractères tronqués]`

  ```
reports/dossier-decisions-2026-12-17.md
reports/palier1-critere-v4.md
reports/rapport-integration-traductions-de.md
reports/rapport-n1-neural-decode.md
reports/rapport-n2-plongement.md
reports/rapport-n4-9-regles-analogues.md
reports/rapport-n6-7-ocr-fr.md
reports/rapport-palier1-critere-v4-confirmation.md
reports/rapport-porte-n2-repin.md
tools/verifier_liens.py
#!/usr/bin/env python3
"""taille_documents.py — le budget de contexte et la cohésion des documents.

Ce que l'outil vérifie :
  1. la taille des documents **chargeables** (T0/T1) en mots, avec un budget par catégorie ;
  2. la cohésion minimale : un titre, un résumé en tête, et pour les documents datés un
     « Résumé » + « ne pas charger par défaut » ;
  3. les fiches de résultats trop longues pour être lues d'un bloc (avertissement, pas échec) ;
  4. le classement des plus gros documents, pour voir où le contexte part.

Les fiches de `reports/` (sauf `reports/README.md`) et le `journal/` sont **hors budget** :
ils ne sont pas chargés automatiquement. Le budget est en **mots** ; l'estimation de tokens
est donnée à titre indicatif (≈ caractères / 4).

Les **sources de diagrammes** (` ```plantuml `, ` ```mermaid `) sont **
… [7171 caractères tronqués]
  ```

- **bash** `{"command": "git status --short; git diff --stat", "description": "Check current working tree status"}`

  ```
M AGENTS.md
 M docs/README.md
 M docs/methode/contexte.md
 M docs/methode/continuite.md
 M docs/methode/ressources.md
 M docs/theorie/carte.md
 M drave-core/src/drvm.rs
 M drave-core/src/main.rs
 M drave-core/src/rsn.rs
 M drave-core/src/rsn_blocs.rs
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md
 M reports/INDEX.md
 M reports/README.md
 M tools/drvm.py
 M tools/drvm_infere.py
 M tools/modele_natif_3niveaux.py
 M tools/porte-n2.sh
 M tools/porte-rsn.sh
 M tools/porte_n2.py
 M tools/rsn_blocs.py
?? drave-core/src/cic.rs
?? reports/dossier-decisions-2026-12-17.json
?? reports/dossier-decisions-2026-12-17.md
?? reports/integration-traductions-de.json
?? reports/j4-roles-desaccords.csv
?? reports/n1-neural-adapter.json
?? reports/n1-neural-decode.json
?? reports/n1-surface-v2.json
?? reports/n2-plongement.json
?? reports/n6-7-ocr-fr.json
?? reports/palier1-critere-v4-confirmation.json
?? reports/palier1-critere-v4.json
?? reports/palier1-critere-v4.md
?? reports/porte-n2-repin.json
?? reports/rapport-integration-traductions-de.md
?? reports/rapport-n1-neural-adapter.md
?? reports/rapport-n1-neural-decode.md
?? reports/rapport-n1-surface-v2.md
?? reports/rapport-n2-plo
… [2493 caractères tronqués]
  ```

- **bash** `{"command": "for f in reports/rapport-n1-neural-decode.md reports/rapport-n4-9-regles-analogues.md reports/rapport-porte-n2-repin.md reports/palier1-critere-v4.md reports/rapport-palier1-critere-v4-confirmation.md reports/rapport-n6-7-ocr-fr.md reports/rapport-n2-plongement.md reports/rapport-integr … [169 caractères tronqués]`

  ```
=== reports/rapport-n1-neural-decode.md
# N1 neural — décodage structuré RSN1 : la grammaire sécurise, ne gagne pas

**Ligne N** · **Verdict** : ⚠️ **négatif nommé** — le décodage contraint par la grammaire RSN1
(greedy masqué) et le beam largeur 2 gardent un **parse 100 %** mais **ne battent pas** le greedy
standard : **8/61 exact** (13,1 %) contre **9/61** (14,75 %), F1 **0,373 / 0,378** contre **0,431**,
pour un coût ~1,0× / ~1,9×. La grammaire empêche les sorties malformées (déjà 0/61 ici) ; elle ne
change pas le contenu sémantique choisi par le modèle.

## Dispositif

- **Automate** [`../tools/n1_neural_decode.py`](../tools/n1_neural_decode.py) : préfixe `RSN1|`
  forcé, champs `role=forme>cible`, séparateur `;`, fin `\n` ; masque des octets autorisés à chaque
  pas (champs non vides, séparateurs interdits dans les champs, newline seulement en fin) ;
  `greedy_contraint`, `beam` (largeur 2 ici), et `evaluer` (exact, parse, F1 des faits).
- **Modèle** : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (142 M q28, N1 gabarits +
  naturel) ; **jeu** : 61 phrases réelles (`test_reel_64.jsonl`) ; `max_octets=320`.
=== reports/rapport-n4-9-regles-analogues.md
# N4.9 — règle
… [11088 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/taille_documents.py; echo \"---\"; python3 tools/revue_documentation.py 2>&1 | tail -40", "description": "Baseline document size and review"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    7870    430   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2693    154   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2145    227   T1   2500  docs/implantation/format-rsn.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1994    159   T0   2000  docs/pil
… [693 caractères tronqués]
  ```

- **bash** `{"command": "grep -nE \"rsn-preuve|n1-neural-adapter|n1-surface-v2|n4-9-regles|porte-n2-repin|palier1-critere-v4|n6-7-ocr|n2-plongement|traductions-de|decisions-2026\" reports/README.md || true", "description": "Check README for existing new fiche entries"}`

  ```
(no output)
  ```

### 🤖 Assistant

⏵ Updating `format-rsn.md` for the executed `preuve` block and v14 audit.

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "> **Statut** : **v0, implémenté et exécuté par les deux moteurs.** Le moteur DRVM refuse un\n> `rsn` invalide (`--rsn`, N6.6c), **exécute les blocs `identite` et `flou`** sur un texte\n> (`--rsn-texte`/`--rsn-fichier`, `--rsn-blocs`, N6 … [1880 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "| entrée structurée invalide | clé inconnue/absente, type faux, atome/compte/ordre/niveaux invalide (`--rsn-entree`) | `RSN_ENTREE` (ou `RSN_ATOME`, `RSN_COMPTE`, `RSN_ORDRE`, `RSN_NIVEAUX`) |\n\nC'est la règle déjà écrite pour DRVM : * … [1121 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "est `{nom, type, bloc}` (chaînes non vides), chaque bloc `{id, kind}` ; kinds autorisés\n**`identite` et `flou` uniquement**. Sont refusés — et nommés — une clé inconnue (racine, `rsn`,\nport ou bloc), un `schema` différent de `\"RSN\"` … [2614 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **read** `{"file_path": "docs/implantation/format-rsn.md", "offset": 158, "limit": 90}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md</path>
<type>file</type>
<content>
158: 
159: **L'instrument et le texte restent Python.** L'entrée de `identite`/`flou` est la **même** : ce
160: que l'instrument rend de la surface (`tools/rsn_atomes.py:surface` — comptes, ordre, niveaux,
161: degrés bruts, couverture). Le moteur numpy (`tools/drvm_infere.py`) les exécute dans l'ordre
162: demandé :
163: 
164: ```bash
165: python3 tools/drvm_infere.py --rsn-fichier TEXTE.txt --rsn-blocs identite,flou --json
166: python3 tools/drvm_infere.py --rsn-texte "La France est un pays" --rsn-blocs identite,flou --json
167: ```
168: 
169: - sans `--rsn-blocs` explicite, quand le manifeste DRVM porte une section `rsn`, le moteur exécute
170:   les **blocs déclarés par le manifeste** ; sinon il retombe sur le défaut `identite,flou` ;
171:   `--rsn-blocs` explicite **prévaut** toujours et reste validé/refusé `RSN_BLOC` ;
172: - le document RSN est assemblé et **vérifié** par `rsn_codec.verifier` ;
173: - la **trace** est déterministe : `{blocs: [{id, kind, sortie}], hash, produit}` ;
174: - un `kind` inconnu, un bloc dupliqué ou une composition incomplète est
… [4600 caractères tronqués]
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "- Le coût des blocs est négligeable (0,1–0,2 ms par bloc sur 12–77 jetons) ; le coût du moteur\n  (≈ 1,2 s par article) est le chargement du décomposeur, pas les blocs.\n\n**L'exécution Rust sur ENTRÉE STRUCTURÉE (N6.6f suite).** Le Rus … [1105 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "- un `kind` inconnu (`--rsn-blocs`) est refusé `RSN_BLOC` (code 3) ; une entrée malformée\n  (clé inconnue/absente, type faux, JSON illisible) est refusée `RSN_ENTREE` (code 3), nommée.\n\n**Ce que le moteur ne fait pas encore** : branc … [1901 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "4. **Le sidecar reste explicite** : le moteur refuse un `rsn` invalide (N6.6c), exécute\n   `identite` et `flou` (N6.6f), et lit/valide la section optionnelle `rsn` du manifeste (§ 7,\n   Python et Rust) ; mais un DRVM sans `--rsn` n'es … [684 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Adding the N1 neural adapter and neutral surface sections to the guide.

- **edit** `{"file_path": "docs/implantation/modele-natif-3-niveaux.md", "old_string": "### N2 — RSN (`N2RSN`, `RSNNatif`, `Noyau`, `RSNFormel`)", "new_string": "### N1 neural — adaptateur et repli (17/12)\n\n- [`tools/n1_neural_adapter.py`](../../tools/n1_neural_adapter.py) expose **`N1Neural`**\n  (checkpoint … [1845 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/modele-natif-3-niveaux.md has been updated successfully.
  ```

- **edit** `{"file_path": "docs/implantation/modele-natif-3-niveaux.md", "old_string": "| [`../../reports/rapport-n1-neural.md`](../../reports/rapport-n1-neural.md) · [`../../reports/rapport-n1-neural-naturel.md`](../../reports/rapport-n1-neural-naturel.md) | la fiche N1 neural (gabarits) · la fiche N1 neural s … [1084 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/modele-natif-3-niveaux.md has been updated successfully.
  ```

- **bash** `{"command": "python3 - <<'EOF'\nline = \"- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (`N1Neural`, repli … [1035 caractères tronqués]`

  ```
77
  ```

### 🤖 Assistant

⏵ Adding the compact 17/12 group to `reports/README.md` within budget.

- **edit** `{"file_path": "reports/README.md", "old_string": "## Les autres fiches — par famille", "new_string": "## Les fiches du 17/12\n\n- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) … [1043 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/README.md has been updated successfully.
  ```

### 🤖 Assistant

⏵ Running the documentation gates and link checker for validation.

- **bash** `{"command": "python3 tools/taille_documents.py; echo \"EXIT_TAILLE=$?\"; echo \"---REVUE---\"; python3 tools/revue_documentation.py; echo \"EXIT_REVUE=$?\"", "description": "Run document size and review checks"}`

  ```
budget de contexte · documents chargeables
    mots lignes  cat budget  document
    7870    430   T1   9000  docs/pilotage/roadmap.md
    5999    597 DATÉ      0  docs/implantation/contexte-long.md
    5418    460 DATÉ      0  docs/pilotage/plan-travail.md
    4887    519   T1   5000  docs/theorie/glossaire/10-le-pont-linguistico-semantique-le-vocabu.md
    4372    250 DATÉ      0  docs/pilotage/chantiers.md
    4085    431 DATÉ      0  docs/implantation/numa-segregation.md
    3635    293 DATÉ      0  docs/pilotage/semaine-autonome.md
    3498    334   T1   3500  README.md
    3072    341 DATÉ      0  docs/implantation/convertisseur.md
    2962    364   T1   5000  docs/theorie/glossaire/02-modeles-et-architectures.md
    2896    352 DATÉ      0  docs/implantation/configuration-nvme-raid-amd.md
    2775    158   T1   2800  reports/README.md
    2500    219   T1   2500  docs/pilotage/utilisation.md
    2498    260   T1   2500  docs/implantation/format-rsn.md
    2154    234   T1   5000  docs/theorie/glossaire/01-le-projet-ses-noms-sa-methode.md
    2013    183   T1   2500  docs/theorie/jeux-symboliques.md
    2000    179   T1   2000  REPRISE.md
    1994    159   T0   2000  docs/pil
… [728 caractères tronqués]
  ```

- **bash** `{"command": "bash tools/porte-document.sh; echo \"EXIT_PORTE_DOC=$?\"; echo \"---TABLEAUX---\"; bash tools/porte-tableaux.sh; echo \"EXIT_TABLEAUX=$?\"; echo \"---LIENS---\"; python3 tools/verifier_liens.py; echo \"EXIT_LIENS=$?\"", "description": "Run document, table, and link gates"}`

  ```
=== PORTE R0.1 — LE GRAPHE DE DOCUMENT ===
=== PORTE R0.1 — LE GRAPHE DE DOCUMENT ===
  30 documents · 51 pages · 1482 régions
  types : {'blanc': 1452, 'code': 4, 'figure': 5, 'legende': 1, 'liste': 207, 'note': 120, 'paragraphe': 845, 'section': 233, 'tableau': 35, 'titre': 32}
  deux colonnes : 6 G puis 6 D, 0 retour(s)
  contrôle texte plat : échoue comme attendu
  notes hors corps : 120 région(s), 0 fuite(s)
    data/onu/pdf/A_RES_80_1-en.pdf                         85 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-es.pdf                         93 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-fr.pdf                         91 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-ru.pdf                         95 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_1-zh.pdf                         83 régions  fidélité 1.000
    data/onu/pdf/A_RES_80_10-en.pdf                       155 régions  fidélité 1.000
    … et 24 autres

✅ les 50 pages sont découpées, les partitions exactes, le rejeu identique,
   la fidélité ≥ 0,99 et les trois contrôles négatifs se comportent comme prévu.
✅ porte document verte
EXIT_PORTE_DOC=0
---TABLEAUX---
  ✅ 2405 fichier(s) : chaque tableau
… [426 caractères tronqués]
  ```

- **edit** `{"file_path": "docs/implantation/format-rsn.md", "old_string": "> `tools/rsn_blocs.py` ; le codec refuse ce qu'il ne comprend pas (11 codes + `RSN_BLOC`,\n> `RSN_ENTREE`, `PREUVE_CLE`). Le **texte** reste lu par l'**instrument Python** (décomposeur) ;", "new_string": "> `tools/rsn_blocs.py` ; codec  … [170 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-rsn.md has been updated successfully.
  ```

- **bash** `{"command": "python3 tools/taille_documents.py 2>&1 | grep -E \"reports/README|format-rsn|T0 max|violation|✅\"; echo \"EXIT_PIPE=${PIPESTATUS[0]}\"; git diff --stat -- docs/implantation/format-rsn.md docs/implantation/modele-natif-3-niveaux.md reports/README.md; git diff --numstat -- docs/implantati … [133 caractères tronqués]`

  ```
2775    158   T1   2800  reports/README.md
    2499    260   T1   2500  docs/implantation/format-rsn.md
  T0 max : 4119 mots (budget 4 000)
  ❌ 1 violation(s) :
EXIT_PIPE=1
 docs/implantation/format-rsn.md             |  81 ++++--
 docs/implantation/modele-natif-3-niveaux.md |  30 +++
 reports/README.md                           | 376 +++++++++-------------------
 3 files changed, 210 insertions(+), 277 deletions(-)
57	24	docs/implantation/format-rsn.md
30	0	docs/implantation/modele-natif-3-niveaux.md
123	253	reports/README.md
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport re, pathlib\nfor p in ['docs/implantation/format-rsn.md','docs/implantation/modele-natif-3-niveaux.md','reports/README.md']:\n    t=pathlib.Path(p).read_text()\n    print(p, len(re.findall(r'\\S+', t)))\nEOF\npython3 tools/verifier_liens.py >/tmp/liens.out 2>&1 … [220 caractères tronqués]`

  ```
docs/implantation/format-rsn.md 2499
docs/implantation/modele-natif-3-niveaux.md 1786
reports/README.md 2775
EXIT_LIENS=0
  ✅ 6569 lien(s) relatif(s) résolvent (docs + reports, hors blocs de code ; 60 ressource(s) externe(s) ignorée(s))
docs/implantation/format-rsn.md
docs/implantation/modele-natif-3-niveaux.md
reports/README.md
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Mission docs 17/12 terminée. Fichiers modifiés (uniquement les 3 autorisés, aucun git add/commit/push, aucun fichier interdit touché) :\n- docs/implantation/format-rsn.md (2145→2499 mots, budget 2500) : statut et refus mis à jour (PREU … [2418 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Mission documentation terminée et transmise au parent

**Diff résumé**
- `docs/implantation/format-rsn.md` (+57/−24 ; **2145→2499 mots**, budget 2500) : `preuve` exécuté Python et Rust, parité 42/42 / 36/36 / 6/6, 3/3 DUDH octet pour octet, RSN lié par `rsn_sha256`, refus nommés (`PREUVE_CLE`, `RSN_PREUVE_RUST` retiré, `RSN_ENTREE`, `RSN_HASH`, `RSN_BLOC`), audit v14 explicitement non intégré.
- `docs/implantation/modele-natif-3-niveaux.md` (+30 lignes ; **1501→1786 mots**) : sections « N1 neural — adaptateur et repli » et « Surface neutre », liens fiches et lignes §6 ; infos existantes intactes.
- `reports/README.md` (contribution propre **+82 mots**, **2693→2775 mots**) : section « Les fiches du 17/12 » avec les 13 fiches vérifiées, aucun lien cassé. `reports/README.md` portait déjà des modifications d’autres agents avant ma passe.

**Validations**
- `taille_documents.py` : format-rsn 2499/2500, README 2775/2800 ; seule violation T0 préexistante (4119/4000, `AGENTS`+`en-cours`+tâche, non touchés).
- `revue_documentation.py` : 2 anomalies de compteurs `en-cours` préexistantes (fichiers/JSON ajoutés par d’autres), non touché.
- `porte-document.sh` ✅, `porte-tableaux.sh` ✅, `verifier_liens.py` ✅ (6569 liens).

**Non intégré** : rien de demandé ; v14 reste explicitement à l’état d’audit (non fait). Aucun fichier interdit modifié, aucun git add/commit/push, aucun processus tué. Résultat envoyé au parent.

