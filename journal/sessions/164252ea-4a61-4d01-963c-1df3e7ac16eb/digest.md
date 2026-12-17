# Session DSH — relecture

- identifiant : `164252ea-4a61-4d01-963c-1df3e7ac16eb`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 09:08:29
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : réduire la fuite de surface du format RSN v1 pour N1 et tenter d'améliorer le miroir réel (actuellement 28/64), en livrant une mesure et une fiche.

CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog/ ; aucun git add/commit/push. Ne modifie pas tools/n1_neural_*.py, tools/modele_natif_3niveaux.py (d'autres y travaillent), ni reports/README.md/INDEX. Tu peux modifier tools/n1_surface.py de façon additive/rétrocompatible (option neutre), créer tools/n1_surface_neutre.py, tools/tests/test_n1_surface_neutre.py, et écrire dans work/n1-surface-v2/ + créer reports/rapport-n1-surface-v2.md et reports/n1-surface-v2.json. Ne tue aucun processus ; pas besoin de GPU (tout est CPU). Contexte : reports/rapport-n1-surface.md, tools/n1_surface.py, tools/tests/test_n1_surface.py, tools/rsn.py.

OBJECTIF :
1. Lire tools/n1_surface.py, reports/rapport-n1-surface.md, tools/tests/test_n1_surface.py, tools/rsn.py. Comprendre le banc 64 phrases (59 fr + 5 en), le format RSN v1 et la fuite : langue 2438/2438, texte source 64/64, faits de surface (graphème/mot/pos/spans) dans le corps, tokens source 0.9000 restants dans le corps canonique ; miroir exact 28/64.
2. Implémenter dans tools/n1_surface_neutre.py (ou fonction additive de n1_surface.py) une **projection neutre** `projeter_neutre(rsn)` qui retire du corps : `langue`, tout span/offset, les faits de surface (`graphème`, `mot`, `pos`, tout ce qui reconstruit le texte source), les métadonnées de surface, et ne conserve que les prédications neutres `role/forme/cible` (normalisées) sous forme de corps canonique/neutre ; déplacer les informations de source dans une annotation séparée (`annotation.source` / contexte), jamais dans le corps. Documenter précisément ce qui est retiré/conservé. Vérifier que le corps neutre est stable/déterministe et compatible avec N2RSN (les corps neutres de tools/modele_natif_3niveaux.py ou rsn_interface).
3. Mesurer sur les 64 phrases réelles :
   - fuite avant/après : langue dans le corps (nb), texte source reconstruit par le corps (nb), faits de surface restants, tokens source retrouvés dans le corps ; montrer que la projection neutre fait tomber langue/spans/faits de surface à 0 ; dire honnêtement ce qui reste dans les formes/cibles des prédications (contenu sémantique vs fuite) et pourquoi 0.9000 tokens n'est pas forcément 0.
   - miroir/décodeur : conserver les mesures 61/64 décodeur, 28/64 miroir ; tenter au moins une amélioration ciblée du décodeur (p.ex. préserver les tokens hors prédication dans une annotation de surface utilisée seulement par N1, pas par le corps neutre) et mesurer si le miroir monte (0–64) sans fuite dans le corps neutre. Si l'amélioration n'est pas possible proprement, rapporter le négatif et les catégories de perte (analyse des 36 échecs).
   - contrôles négatifs : rôles permutés, textes vides, RSN corrompue, et un corpus/RS que la projection doit refuser ou nettoyer (ex. corps avec graphème/langue/span) ; deux exécutions identiques.
4. Écrire un test tools/tests/test_n1_surface_neutre.py (pure CPU, <30 s) : projection neutre idempotente, 0 langue/span/graphème dans le corps neutre, conservation des prédications, réfutation des contrôles ; vérifier que les 7/7 tests existants `tools/tests/test_n1_surface.py` passent toujours.
5. Rédiger reports/rapport-n1-surface-v2.md (verdict chiffré, dispositif, tableau avant/après, contrôles, limites, ce qui pourrait le rendre faux, fichiers/commandes) + reports/n1-surface-v2.json. Ne pas toucher en-cours/roadmap/journal/backlog/README/INDEX.

Livrable final : fichiers créés/modifiés, tableau avant/après (langue, texte source, surface, miroir), tests, limites, blocages. Sois concis et factuel.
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

⏵ Lecture des fichiers du banc surface RSN v1

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface.md"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """n1_surface.py — le niveau N1 « surface » du modèle natif : surface → RSN et RSN → surface.
3: 
4: Ce module est **déterministe, stdlib seulement, sans réseau ni LLM**. Il matérialise le
5: contrat N1 de `docs/theorie/modele-natif.md` § 2 :
6: 
7:   - `encoder(texte, langue=None)` : la surface → la RSN. Il appelle le bloc de langue natif
8:     `Heuristique().analyser`, prépare les rôles de GP avec la v3
9:     (`restitution_v3.preparer_annotation`, déterministe, local), puis produit un `State`
10:     de `tools/rsn.py` par `depuis_annotation`. Un texte vide (ou refusé par le bloc) rend
11:     un état `refus` à **zéro candidat**, pas une RSN inventée.
12: 
13:   - `decoder(rsn)` : la RSN → une **surface canonique**. Il ne lit **jamais**
14:     `Annotation.texte` : il ne reçoit qu'un `State` (candidats `predication`). Il prend les
15:     prédications (rôle, forme, span), résout les chevauchements par « le plus large au
16:     même début », garde les formes non chevauchantes dans l'ordre de la surface, joint par
17:     une espace et ajoute u
… [42295 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface.md</path>
<type>file</type>
<content>
1: # N1 — la surface réelle : encodeur 64/64 déterministe, décodeur 61/64, miroir exact **28/64** (négatif nommé) ; la fuite de surface reste
2: 
3: > **Ligne de roadmap** : **N** (modèle natif à trois niveaux, N1 surface) · **Date** : 2026-12-15
4: > **Verdict** : ⚠️ **N1 est fonctionnel en entrée (encodeur + refus), partiel en sortie** —
5: > sur **64 phrases réelles** (59 fr + 5 en : gold-analyseur 61 dédupliqué + 5 en du gold v2), le
6: > **déterminisme est 64/64** (même empreinte `29a82cd1271a0c6f…` aux deux exécutions), le décodeur
7: > rend **61/64** phrases (0,9531), mais le **miroir exact du texte naturel échoue : 28/64**
8: > (0,4375) des corps canoniques et **27/64** (0,4219) des empreintes brutes. L'**invariance**
9: > sur 11 groupes de paraphrases est **5/11** (0,4545) pour le corps canonique et **8/11**
10: > (0,7273) pour la décision (cadre + rôles). Les **contrôles négatifs** tombent : rôles permutés
11: > → **0/61** de miroir et **0/11** d'invariance ; textes vides **4/4** refusés ; RSN corrompue
12: > **7/7** détectée. **La non-fuite n'est pas acq
… [4814 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_n1_surface.py — le niveau N1 surface : encodeur, décodeur, miroir, contrôles.
3: 
4: Ce que le test verrouille :
5:   1. le **déterminisme** de l'encodeur (deux appels → même empreinte RSN) ;
6:   2. l'**encodeur** produit un State de tools/rsn.py avec faits et prédications ;
7:   3. le **refus du vide** : texte vide (ou sans lettre/chiffre) → 0 candidat, statut refus ;
8:   4. le **décodeur** ne lit que les corps de candidats (aucun Annotation.texte) et rend
9:      une surface canonique lisible ;
10:   5. le **miroir minimum** : RSN(surface) → surface canonique → RSN relue, même corps
11:      canonique et même empreinte sur les phrases témoins couvertes ;
12:   6. les **contrôles négatifs** : RSN corrompue (forme manquante, rôle inconnu, flottant)
13:      détectée par l'inspection et refusée par le décodeur ; rôles permutés → le miroir
14:      échoue ;
15:   7. la **non-fuite** : le corps brut contient `langue` et la surface exacte est
16:      reconstituable par les faits `graphème` ; `normaliser_rsn` retire `langue` sans
… [6986 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """rsn.py — la représentation sémantique neutre : les candidats, l'état, l'empreinte.
3: 
4: LA FONDATION. Le produit lit un texte et rend une `Annotation` (le POS, les syntagmes, les
5: attachements). Ce module en tire la **RSN** : un **état** fait de **candidats**, chacun avec un
6: **corps canonique**, une **annotation** (confiance, provenance), un **statut**, un **coût** et un
7: **score**. C'est le matériau que le moteur de pensée manipule (`moteur-de-pensee.md`) : sans RSN, il
8: n'a rien à faire tourner.
9: 
10: LE CONTRAT (repris de `docs/implantation/moteur-de-pensee.md`) :
11:   - `corps` : un dict canonique — clés triées, pas de flottants, UTF-8. `H(corps)` est stable.
12:   - `empreinte` : le Merkle des empreintes des candidats, **triées** — deux états identiques ont la
13:     même empreinte quel que soit l'ordre d'insertion.
14:   - `statut` : `hypothese` · `retenu` · `refute` · `ouvert`.
15:   - `confiance` : la confiance **déclarée** du candidat (celle de l'étiquette source), pas une
16:     précision mesurée.
17: 
18: LA SURFACE → LA RS
… [8368 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection du modèle natif et des interfaces N2RSN

- **bash** `{"command": "ls tools/modele_natif_3niveaux.py tools/rsn_interface.py 2>/dev/null; ls work/ reports/ | head -50; git status --short | head -20", "description": "Lister fichiers pertinents et état git"}`

  ```
tools/modele_natif_3niveaux.py
tools/rsn_interface.py
reports/:
07
07-mesures-couche-commune.md
0x2840-global.json
0x2840-introuvable.json
0x2840.json
100g.json
732147.json
a2.6-bande-experts.json
a26-bilan.json
a26-lot-disque.json
a6.2-residence.json
a80-audit-final.json
a80-indice-qualifie.json
a80-melange-qualifie.json
a80-pannes-ppl.json
a80-porte-adaptateur.json
a80-porte-budget.json
a80-porte-bus.json
a80-porte-bus-socket.json
a80-porte-c4-retard.json
a80-porte-consolidation.json
a80-porte-cycle-c2.json
a80-porte-delais.json
a80-porte-flux.json
a80-porte-fusion.json
a80-porte-gain.json
a80-porte-pont.json
a80-porte-profondeur.json
a80-porte-reflexe.json
a80-porte-reparti.json
a80-portes-ppl.json
a80-porte-topologie.json
a80-porte-trace.json
a83a-coupe.json
a83a-flux.json
a83a-pont.json
a83b-decision.json
a83b-lot.json
a83b-regimes.json
a83c-ctx.json
a83c-lot.json
a83-defaut.json
a83d-lot-threads.json
a83e-lot.json
address-map-doc.json
adresse-mif.json
aiguille-30b.md
aiguille-gpt-oss.md
alerte-ppl-73m.json
 M AGENTS.md
M  docs/pilotage/en-cours.md
 M journal/sessions/117e3ac4-aada-4e6f-b352-977bfcd1b463/digest.md
 M journal/sessions/156d7dd6-3c5a-4342-9437-d37d338a0883/digest
… [726 caractères tronqués]
  ```

- **grep** `{"pattern": "n1_surface|corps_canonique|projeter|N2RSN|annotation.*source", "path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py"}`

  ```
Found 7 matches

tools/modele_natif_3niveaux.py
Line 230: class N2RSN:
Line 509:         self.n2 = N2RSN()
Line 728:     n2_vide = N2RSN()
Line 735:     n2_perm = N2RSN()
Line 746:     n2_alt = N2RSN()
Line 754:     n2_masque = N2RSN()
Line 851:             "n1_reel": "tools/n1_surface.py (banc N1 sur 64 phrases réelles)",
  ```

- **bash** `{"command": "python3 tools/n1_surface.py --bench --sortie /tmp/n1_surface_baseline.json 2>&1 | tail -40; python3 tools/tests/test_n1_surface.py", "description": "Exécuter banc et tests N1 de référence"}`

  ```
N1 surface — encodeur surface→RSN et décodeur RSN→surface (déterministe, sans LLM)
corpus : 64 phrases réelles · langues {'en': 5, 'fr': 59}
  sources : tools/structures/donnees/gold-analyseur.json (61 phrases fr); tools/tests/linguistique/gold_restitution_v2.json (5 phrases en hors doublon)

(a) déterminisme de l'encodeur (2 runs, même empreinte)
    64/64 identiques  (1.0000)  run1=29a82cd1271a0c6f run2=29a82cd1271a0c6f

(b) phrases rendues par le décodeur (dans dét. : candidats/prédications)
    61/64 rendues  (0.9531) · non rendues : 3

(c) miroir RSN(surface) → surface canonique → RSN relue
    corps canonique égal : 28/64  (0.4375)
    empreinte brute égale : 27/64  (0.4219)

(d) invariance sur paraphrases (11 groupes construits à la main)
    même corps canonique : 5/11  (0.4545)
    même décision (cadre+rôles) : 8/11  (0.7273)
    groupes : fr_chat_lieu=KO · fr_ponctuation_casse=OK · fr_espaces=OK · fr_paraphrase_lexicale=KO · fr_actif_passif=KO · fr_ordre_arguments=OK · fr_preposition_temps=KO · fr_politesse=KO · en_aspect_lexical=KO · en_politesse=OK · en_ponctuation_casse=OK

(e) contrôles négatifs
    texte vide refusé : 4/4
    RSN corrompue détectée : 7/7
    rôles pe
… [1068 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", "offset": 200, "limit": 300}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py</path>
<type>file</type>
<content>
200:     INTERDITS = ("texte", "langue", "surface")
201: 
202:     def __init__(self, rsn) -> None:
203:         self._rsn = rsn
204: 
205:     def _sans_surface(self, ctx: dict | None) -> dict:
206:         return {k: v for k, v in (ctx or {}).items() if k not in self.INTERDITS}
207: 
208:     def assert_(self, affirmation):
209:         # N3 n'écrit que des états de recherche (racine, réponses) dans la RSN ;
210:         # le contexte transmis est neutre (source_id), jamais une surface lue.
211:         return self._rsn.assert_(affirmation)
212: 
213:     def query(self, terme):
214:         q = self._rsn.query(terme)
215:         return {**q, "contexte": self._sans_surface(q.get("contexte"))}
216: 
217:     def context(self, id_):
218:         return self._sans_surface(self._rsn.context(id_))
219: 
220:     def explain(self, id_):
221:         e = self._rsn.explain(id_)
222:         return {**e, "contexte": self._sans_surface(e.get("contexte")),
223:                 "chaine": [{**c, "contexte": self._sans_surface(c.get("contexte"))}
224:                        
… [15563 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"neutre\\|corps\\|predication\\|source\\|n1\" tools/rsn_interface.py | head -80", "description": "Chercher format neutre dans rsn_interface"}`

  ```
12:  - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
13:  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.
32:def _id_de(corps: Any) -> str:
34:    return "sha256:" + hashlib.sha256(_canon(corps).encode("utf-8")).hexdigest()
37:def _valide_corps(corps: Any) -> None:
38:    """Un corps de RSN : JSON canonique, aucun flottant (le flou est dans l'annotation)."""
39:    if isinstance(corps, float):
40:        raise ValueError("RSN_FLOTTANT : un flottant dans le corps")
41:    if isinstance(corps, (bool, int, str)) or corps is None:
43:    if isinstance(corps, (list, tuple)):
44:        for v in corps:
45:            _valide_corps(v)
47:    if isinstance(corps, dict):
48:        for k, v in corps.items():
51:            _valide_corps(v)
53:    raise ValueError(f"RSN_TYPE : type interdit {type(corps).__name__}")
57:    """Contexte source structuré : {texte, span, langue, version, ...}.
59:    Le span est dans les bornes du texte ; les clés supplémentaires (source_id, etc.) sont
84:    if "source_id" in contexte and (not isinstance(contexte["source_id"], str)
85:                                    or not contexte["source
… [3600 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"n1_surface\" tools/ --include=\"*.py\" | grep -v \"tools/n1_surface.py\" | head -40; grep -n \"predication\\|contexte\\|surface\\|n1\" tools/modele_natif_3niveaux.py | sed -n '1,120p'", "description": "Chercher usages de n1_surface et format preds"}`

  ```
tools/tests/test_n1_surface.py:2:"""test_n1_surface.py — le niveau N1 surface : encodeur, décodeur, miroir, contrôles.
tools/tests/test_n1_surface.py:25:import tools.n1_surface as n1  # noqa: E402
2:"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).
5:  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
6:    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
9:    (contexte source structuré et validé, provenance) ;
10:  - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
14:aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
16:contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
68:    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
76:            raise RefusSurface("surface vide")
86:            corps = {"type": "predication",
99:            preds.append({"corps": corps, "contexte": ctx, "degre": round(float(e.confiance), 4)})
116:    def lire_canonique(self, surface: str) -> list[dict]:
117:        lignes = 
… [7666 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '500,760p' tools/modele_natif_3niveaux.py", "description": "Lire la suite du modèle natif"}`

  ```
"circularite": circ, "explain": decision.get("explain")}


class ModeleNatif3Niveaux:
    """Le modèle : N1 surface + N2 RSN à trois niveaux + N3 pensée sur RSN seule."""

    def __init__(self, n1=None) -> None:
        # N1 injectable (ex. N1Neural avec repli) ; par défaut N1Surface, comportement inchangé.
        self.n1 = n1 if n1 is not None else N1Surface()
        self.n2 = N2RSN()
        self.vues_n3 = []

    def ingerer(self, texte: str, source_id: str) -> list[dict]:
        preds = self.n1.encoder_texte(texte, source_id)
        self.n2.asserer_predications(preds)
        return preds

    def repondre(self, requete: dict) -> dict:
        n3 = N3Pensee(self.n2.vue_sans_surface(), self.n2.occurrences)
        r = n3.repondre(requete)
        self.vues_n3.extend(n3.derniere_vue_contexte)
        return r


def manifeste() -> dict:
    """Le manifeste déclaratif du modèle : trois niveaux, ports, opérations, invariants."""
    return {
        "schema": "drave.modele-natif-3-niveaux.manifeste", "version": 1,
        "modele": "modele-natif-3-niveaux",
        "niveaux": [
            {"id": "N1", "nom": "surface", "entree": "surface", "sortie": "rsn",
             "operat
… [11202 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py", "offset": 55, "limit": 145}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_natif_3niveaux.py</path>
<type>file</type>
<content>
55:     return s
56: 
57: 
58: def empreinte(obj) -> str:
59:     c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
60:     return hashlib.sha256(c.encode("utf-8")).hexdigest()
61: 
62: 
63: class RefusSurface(ValueError):
64:     pass
65: 
66: 
67: class N1Surface:
68:     """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
69:     rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""
70: 
71:     def __init__(self) -> None:
72:         self._analyseur = bl.Heuristique()
73: 
74:     def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
75:         if not isinstance(texte, str) or not texte.strip():
76:             raise RefusSurface("surface vide")
77:         a = self._analyseur.analyser(texte)
78:         vus, preds = set(), []
79:         for e in a.etiquettes:
80:             if e.niveau != "syntagme":
81:                 continue
82:             meta = e.meta or {}
83:             att = meta.get("attachement") or {}
84:             if not att:
85
… [6122 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json, pathlib, sys\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\ncorpus, sources = n1._charger_corpus()\nprint(len(corpus), sources)\nfor item in corpus[:2]:\n    e = n1.encoder(item['texte'])\n    print(item['id'], repr(item['texte']), len(e.candidats … [158 caractères tronqués]`

  ```
64 ['tools/structures/donnees/gold-analyseur.json (61 phrases fr)', 'tools/tests/linguistique/gold_restitution_v2.json (5 phrases en hors doublon)']
p001 'Le chat de la voisine qui dort sur le toit se réveille.' 65
   {'type': 'fait', 'niveau': 'graphème', 'classe': 'lettres', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'} | ann= {'confiance': 0.99, 'source': 'heuristique', 'candidats': []}
   {'type': 'fait', 'niveau': 'mot', 'classe': 'mot', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'} | ann= {'confiance': 0.98, 'source': 'heuristique', 'candidats': []}
   {'type': 'fait', 'niveau': 'pos', 'classe': 'DET', 'forme': 'Le', 'debut': 0, 'fin': 2, 'langue': 'fr'} | ann= {'confiance': 0.92, 'source': 'heuristique', 'candidats': []}
   {'type': 'fait', 'niveau': 'syntagme', 'classe': 'GN', 'forme': 'Le chat', 'debut': 0, 'fin': 7, 'langue': 'fr'} | ann= {'confiance': 0.4, 'source': 'heuristique', 'candidats': ['« qui dort sur le toit » → voisine', '« qui dort sur le toit » → Le chat', 'réveille', 'voisine', 'chat']}
   {'type': 'predication', 'role': 'agent', 'forme': 'Le chat', 'debut': 0, 'fin': 7, 'cible': {'forme': 'réveille'}, 'niveau': 1, 'langue': 'fr'} | ann= {'con
… [1077 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"def canoniser\" -A25 tools/restitution.py; sed -n '1,120p' tools/roles_vocabulaire.py", "description": "Lire canonisation et vocabulaire des rôles"}`

  ```
384:def canoniser(texte: str) -> str:
385-    """La forme canonique d'une surface : ses jetons joints par une espace."""
386-    return " ".join(jetons_canoniques(texte))
387-
388-
389-def _canonique_valeur(valeur: str) -> str:
390-    return canoniser(valeur)
391-
392-
393-def _preference_segment(e: bl.Etiquette) -> tuple:
394-    """L'ordre de préférence d'une linéarisation : chunker, puis le plus large, le plus sûr.
395-
396-    C'est la clé de `bloc_linguistique._cle_preferee`, recopiée ici pour que la forme
397-    canonique dépende d'une règle **publiée** et non d'un ordre d'insertion. Le segment
398-    du chunker (`union`) passe avant le générateur S ; à défaut, le plus large gagne.
399-    """
400-    meta = e.meta or {}
401-    return (0 if meta.get("union") else 1, -(e.fin - e.debut), -e.confiance,
402-            e.debut, e.fin, e.type)
403-
404-
405-def segments_lineaires(a: bl.Annotation) -> list[bl.Etiquette]:
406-    """Une vue **sans chevauchement** des syntagmes, choisie par `_preference_segment`.
407-
408-    Les autres segments restent dans la forme canonique (avec `lineaire: false`) : c'est
409-    une vue de lecture, pas une suppression. L'ordre rendu est celu
… [4518 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,sys,collections\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\ncorpus,_=n1._charger_corpus()\nrows=[]\nmotifs=collections.Counter()\nfor it in corpus:\n    e=n1.encoder(it['texte'])\n    s=n1.decoder(e)\n    if not s:\n        rows.append((it['id'] … [562 caractères tronqués]`

  ```
total KO/non rendu: 36
p002 KO "J'ai vu l'homme avec le télescope." -> "J'ai l'homme avec le télescope."
   orig: [{'role': 'agent', 'forme': 'j ai', 'cible': 'vu'}, {'role': 'objet', 'forme': 'avec le télescope', 'cible': 'vu'}, {'role': 'objet', 'forme': 'l homme', 'cible': 'vu'}]
   relu: [{'role': 'objet', 'forme': 'avec le télescope', 'cible': 'l homme'}]
p004 KO 'Il a couru pour attraper le bus.' -> 'Il pour attraper le bus.'
   orig: [{'role': 'agent', 'forme': 'il', 'cible': 'couru'}, {'role': 'destinataire', 'forme': 'pour attraper le bus', 'cible': 'couru'}]
   relu: [{'role': 'destinataire', 'forme': 'pour attraper le bus', 'cible': 'il'}]
p005 KO 'Il a parlé à Marie de son projet.' -> 'Il à Marie de son projet.'
   orig: [{'role': 'agent', 'forme': 'il', 'cible': 'parlé'}, {'role': 'destinataire', 'forme': 'à marie', 'cible': 'parlé'}, {'role': 'objet', 'forme': 'de son projet', 'cible': 'parlé'}]
   relu: [{'role': 'destinataire', 'forme': 'à marie', 'cible': 'il'}, {'role': 'objet', 'forme': 'de son projet', 'cible': 'marie'}]
p006 KO "Elle a dit qu'elle viendrait hier." -> "Elle qu'elle viendrait hier."
   orig: [{'role': 'agent', 'forme': 'elle', 'cible': 'dit'}, {'
… [4645 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,130p' tools/rsn_interface.py; grep -n \"class RSNNatif\\|def _valide_contexte\\|def assert_\\|def context\" -A35 tools/modele_natif_3niveaux.py | head -120", "description": "Lire validation contexte RSNNatif et interface"}`

  ```
#!/usr/bin/env python3
"""rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.

LE CONTRAT (voir `docs/theorie/rsn-interface.md`) : un paradigme (formel, flou, probabiliste,
provenance, TMS, Dung) est **substituable** s'il accepte les cinq verbes et rend les mêmes
structures :

  - `assert(affirmation)` → un id stable (idempotent) ;
  - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
    (`prouve`, `refute`, `inconnu`) — jamais « refusé par défaut » ;
  - `promote(id, preuve)` → le nouveau statut — **sans** preuve, `refuse` ;
  - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.

ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition), `RSNProvenance` (le contexte,
l'explain), `RSNFormel` (le noyau : tri-état, égalité, ordre, implication, preuves vérifiées),
et `RSNNatif` (la composition des trois niveaux : noyau + faits flous + provenance). Les
adaptateurs lourds (PSL, ProbLog, Dung) restent à écrire si le besoin est mesuré.
"""
from __future__ import annotations

import json
from typing i
… [6328 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,sys,collections\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\ncorpus,_=n1._charger_corpus()\n# verify cible forms and neutral key stats; also token overlap breakdown: which tokens remain in canon\nsources_restants=collections.Counter()\nfor it in  … [727 caractères tronqués]`

  ```
ok all cible nonempty
top tokens restants [('le', 26), ('il', 22), ('elle', 14), ('la', 13), ('est', 12), ('je', 10), ('qu', 9), ('à', 7), ('que', 6), ('fait', 6), ('chat', 5), ('the', 5), ('dort', 4), ('marie', 4), ('nous', 4), ('de', 3), ('ai', 3), ('vu', 3), ('l', 3), ('homme', 3), ('a', 3), ('parlé', 3), ('son', 3), ('livre', 3), ('quand', 3), ('pleut', 3), ('parle', 3), ('par', 3), ('vieille', 3), ('voisine', 2)]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json,sys,collections\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\ncorpus,_=n1._charger_corpus()\ndups=0; total_pred=0; sentences_dup=[]\nfor it in corpus:\n    e=n1.encoder(it['texte'])\n    preds=[c for c in e.candidats if c.corps.get('type')=='predi … [1295 caractères tronqués]`

  ```
total preds 171 dups 1 sentences 1
('h031', 1, [('agent', 'il', 'court'), ('agent', 'il', 'court')])
non idempotent canoniser 0
no pred h043 'Une belle maison.' 19 ['graphème', 'mot', 'pos', 'syntagme', 'discours']
no pred h052 'La ferme.' 15 ['graphème', 'mot', 'pos', 'syntagme', 'discours']
no pred f09 "Don't forget to bring your passport." 34 ['graphème', 'mot', 'pos', 'discours', 'discours']
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys,collections\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\ncorpus,_=n1._charger_corpus()\n# categoriser les 36 echecs\ncats=collections.Counter(); ex=collections.defaultdict(list)\nfor it in corpus:\n    e=n1.encoder(it['texte'])\n    s=n1.decoder(e … [1286 caractères tronqués]`

  ```
Counter({'cible_absente_formes': 21, 'chevauchement_spans': 11, 'non_rendu': 3, 'jetons_hors_predication': 1})

## cible_absente_formes 21
('p002', "J'ai vu l'homme avec le télescope.", "J'ai l'homme avec le télescope.", ['vu'])
('p004', 'Il a couru pour attraper le bus.', 'Il pour attraper le bus.', ['a', 'couru'])
('p005', 'Il a parlé à Marie de son projet.', 'Il à Marie de son projet.', ['a', 'parlé'])
('g009', 'Je pense que le chat dort.', 'Je que le chat dort.', ['pense'])
('g010', 'Quand il pleut, je reste à la maison.', 'Quand il pleut je à la maison.', ['reste'])
('g011', "Elle part parce qu'elle est fatiguée.", "Elle parce qu'elle est fatiguée.", ['part'])

## chevauchement_spans 11
('p006', "Elle a dit qu'elle viendrait hier.", "Elle qu'elle viendrait hier.", ['a', 'dit'])
('g012', "Bien qu'il soit tard, il travaille.", "Bien qu'il soit tard il.", ['travaille'])
('g013', "S'il vient, nous partirons.", "S'il vient nous.", ['partirons'])
('g014', "Nous partirons dès qu'il arrivera.", "Nous dès qu'il arrivera.", ['partirons'])
('g020', "Je crois qu'il viendra demain.", "Je qu'il viendra demain.", ['crois'])
('g021', "Il travaille afin qu'elle réussisse.", "Il afin qu'elle ré
… [227 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,60p' tools/modele_natif_3niveaux.py; grep -n \"HEADER\" tools/modele_natif_3niveaux.py", "description": "Lire en-tête notation canonique N1Surface"}`

  ```
#!/usr/bin/env python3
"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).

LE CONTRAT (docs/theorie/modele-natif.md § 2) :
  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
  - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
    degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
    (contexte source structuré et validé, provenance) ;
  - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
    requête RSN + faits RSN → décision tracée, refus `inconnu` sinon.

CE QUI EST MESURÉ (banc `--bench`) : N1 (prédications exactes, miroir canonique, invariance
aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
tri-état, degré None dans le noyau, composition floue min/max non promue, falsificateur,
contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
sous permutation/altération, boucle qui termine) ; contrôles négatifs compris.

USAGE.
… [1497 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module de projection neutre et de sa mesure

- **bash** `{"command": "python3 -c \"import tools.modele_natif_3niveaux as m; print('import ok', m.HEADER)\"", "description": "Vérifier import du modèle natif"}`

  ```
import ok RSN-PREDICATIONS v1
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface_neutre.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_surface_neutre.py — projection neutre de la RSN v1 pour N1 et mesure de la fuite.\n\nLa RSN v1 (`tools/rsn.py`) est un **quotient avec spans et formes** : ses corp … [64912 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface_neutre.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "time python3 tools/n1_surface_neutre.py --bench --sortie /tmp/n1_v2_test.json --sans-rapport 2>&1 | tail -60", "description": "Exécuter le banc v2 et mesurer le temps"}`

  ```
N1 surface v2 — projection neutre, fuite avant/après, miroir (64 phrases)
corpus : 64 phrases · {'en': 5, 'fr': 59}

(a) déterminisme / idempotence
    projection 2 exécutions identiques : 64/64 (1.0000) · digest 3c457f1e10581f90 = 3c457f1e10581f90
    idempotence : 64/64 (1.0000)

(b) fuite avant / après projection neutre
    langue dans les corps : 2438/2438 (1.0000) → 0/171 (0.0000)
    spans/offsets dans les corps : 2438 → 0
    faits de surface dans les corps : 2267 → 0
    texte source dans un corps : 64/64 → 0/64
    reconstruction exacte par faits : 64/64 → 0/64
    tokens source dans les corps : 400/400 (1.0000) → 360/400 formes/cibles (0.9000)
    annotation source séparée : 64/64 phrases

(c) prédications conservées
    171/171 occurrences (1.0000) · 64/64 phrases

(d) décodeur / miroir
    décodeur naturel : 61/64 rendues (0.9531)
    miroir sémantique naturel : 28/64 (0.4375) · empreinte brute 27/64
    décodeur neutre (corps seuls) : 61/64 · miroir canonique 0/64
    miroir assisté annotation source : 64/64 (restitution exacte source 64/64, annotation N1 seule — pas sémantique)
    échecs naturels : 36 {'non_rendu_sans_predication': 3, 'non_rendu': 0, 'chevauchement_s
… [652 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/n1_surface_neutre.py')\ns=p.read_text()\ns=s.replace('''def _liste_preds(etat: rsn.State) -> list[dict]:\n    out = []\n    for c in etat.candidats:\n        b = c.corps if isinstance(c.corps, dict) else {}\n        if b.get(\"type … [4382 caractères tronqués]`

  ```
échecs naturels : 36 {'non_rendu_sans_predication': 3, 'non_rendu': 0, 'chevauchement_spans': 11, 'cible_absente_formes': 21, 'jetons_hors_predication': 1, 'reanalyse_roles_cibles': 0}

(e) contrôles négatifs
    texte vide refusé : 4/4
    RSN corrompue refusée : 7/7
    rôles permutés : projection différente 61/61 · miroir sémantique 0/61 · miroir annoté 0/61
    nettoyage corps surface : 2 faits → 0, champs interdits après = 0

limites : le corps neutre conserve les formes lexicales des prédications (0,9000 des tokens = contenu, pas métadonnées) ; le miroir 64/64 assisté vient de l'annotation de source N1, le miroir sémantique reste 28/64.
résultats JSON : /tmp/n1_v2_test.json
== verdict
{
 "fuite_langue_corps": {
  "avant": 1.0,
  "apres": 0.0
 },
 "fuite_spans_corps": {
  "avant": 2438,
  "apres": 0
 },
 "fuite_faits_surface": {
  "avant": 2267,
  "apres": 0
 },
 "texte_source_reconstruit_corps": {
  "avant": 64,
  "apres": 0
 },
 "tokens_source_corps": {
  "avant_taux": 1.0,
  "apres_taux": 0.9
 },
 "miroir_semantique_naturel": {
  "avant": 28,
  "apres": 28,
  "total": 64
 },
 "miroir_assiste_annotation": {
  "avant": 0,
  "apres": 64,
  "total": 64,
  "note": "restauration 
… [6118 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport json\nr=json.load(open('/tmp/n1_v2_test.json'))\nprint(json.dumps(r['avant_apres'],ensure_ascii=False,indent=1))\nprint(json.dumps(r['determinisme'],ensure_ascii=False,indent=1))\nPY", "description": "Afficher mesures avant/après détaillées"}`

  ```
{
 "brut": {
  "phrases": 64,
  "candidats": 2438,
  "candidats_avec_langue": 2438,
  "taux_candidats_avec_langue": 1.0,
  "candidats_avec_span": 2438,
  "candidats_faits": 2267,
  "candidats_faits_surface": 2267,
  "candidats_metadonnees_surface": 2438,
  "phrases_texte_source_dans_un_corps": 64,
  "taux_phrases_texte_source_dans_un_corps": 1.0,
  "phrases_reconstruction_faits_exacte": 64,
  "taux_reconstruction_faits_exacte": 1.0,
  "phrases_reconstruction_formes_exacte": 0,
  "tokens_source": 400,
  "tokens_source_dans_corps": 400,
  "taux_tokens_source_dans_corps": 1.0,
  "tokens_source_dans_formes_cibles": 360,
  "taux_tokens_source_dans_formes_cibles": 0.9
 },
 "neutre": {
  "phrases": 64,
  "candidats": 171,
  "candidats_avec_langue": 0,
  "taux_candidats_avec_langue": 0.0,
  "candidats_avec_span": 0,
  "candidats_faits": 0,
  "candidats_faits_surface": 0,
  "candidats_metadonnees_surface": 0,
  "phrases_texte_source_dans_un_corps": 0,
  "taux_phrases_texte_source_dans_un_corps": 0.0,
  "phrases_reconstruction_faits_exacte": 0,
  "taux_reconstruction_faits_exacte": 0.0,
  "phrases_reconstruction_formes_exacte": 0,
  "tokens_source": 400,
  "tokens_source_dans_corps": 360,
  
… [1749 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/n1_surface_neutre.py')\ns=p.read_text()\nold='''        absents = collections.Counter(tokens_source) - collections.Counter(\n            n1._tokens_mots(\" \".join(_tokens_formes_cibles(p1))))\n        tokens_absents.update(absents … [1402 caractères tronqués]`

  ```
{
 "id": "p002",
 "texte": "J'ai vu l'homme avec le télescope.",
 "corps_neutres": [
  {
   "type": "predication",
   "role": "agent",
   "forme": "j ai",
   "cible": "vu"
  },
  {
   "type": "predication",
   "role": "objet",
   "forme": "avec le télescope",
   "cible": "vu"
  },
  {
   "type": "predication",
   "role": "objet",
   "forme": "l homme",
   "cible": "vu"
  }
 ],
 "annotation_source_extrait": {
  "langue": "fr",
  "tokens_hors_predication": [
   {
    "debut": 5,
    "fin": 7,
    "texte": "vu"
   }
  ]
 },
 "tokens_absents_du_corps_neutre": [],
 "tokens_absents_des_formes": [
  "vu"
 ],
 "note": "p002 : « vu » reste dans le corps neutre comme cible de prédication mais n'est pas une forme ; le décodeur naturel n'émet que les formes et perd donc « vu »."
}
  ```

- **bash** `{"command": "python3 - <<'PY'\nimport sys\nsys.path.insert(0,'.')\nimport tools.n1_surface as n1\nimport tools.n1_surface_neutre as v2\nfrom tools.modele_natif_3niveaux import N2RSN\nraw=n1.encoder(\"Le chat dort sur le toit.\")\np=v2.projeter_neutre(raw, source_id=\"t\")\nprint(p.annotation_source) … [577 caractères tronqués]`

  ```
{'texte': 'Le chat dort sur le toit.', 'langue': 'fr', 'source_id': 't', 'version': 'n1-surface-v2', 'tokens_hors_predication': [], 'spans_predications': [[0, 7], [8, 12], [13, 24]]}
ids 3 occ 3
ctx {'span': [0, 7], 'version': 'n1-surface-v2', 'source_id': 't'}
ctx {'span': [13, 24], 'version': 'n1-surface-v2', 'source_id': 't'}
ctx {'span': [8, 12], 'version': 'n1-surface-v2', 'source_id': 't'}
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface_neutre.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_surface_neutre.py — projection neutre N1, non-fuite, contrôles.\n\nVerrouille :\n  1. la projection neutre est déterministe et idempotente (corps,  … [12405 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface_neutre.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests nouveaux et existants

- **bash** `{"command": "time python3 tools/tests/test_n1_surface_neutre.py; echo \"---\"; time python3 tools/tests/test_n1_surface.py", "description": "Exécuter les tests neutre et existants"}`

  ```
OK projection neutre : déterministe, idempotente, contrat respecté
OK non-fuite : 0 langue/span/graphème/faits dans les 171 corps neutres
OK prédications : 171/171 conservées, source dans l'annotation seule
OK nettoyage : faits/langue/span retirés des corps, source en annotation
OK contrôles négatifs : vide 4/4+None, RSN corrompue 7/7, rôles permutés 61/61
OK compatibilité N2RSN (corps neutres admis, VueSansSurface) et décodeur neutre
OK banc : deux exécutions identiques (digest stable), chiffres clés
N1 surface neutre : 7/7 tests
---
OK déterminisme (2 runs = même empreinte RSN et canonique)
OK encodeur : 36 candidats, 3 prédications canoniques
OK refus du vide (0 candidat, statut refus, décodeur vide)
OK décodeur : surface canonique depuis les seuls corps de candidats
OK miroir minimum : RSN → surface canonique → RSN relue
OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée
OK contrôle négatif : RSN corrompue détectée, rôles permutés → miroir échoue
N1 surface : 7/7 tests
[stderr]

real	0m2,914s
user	0m2,890s
sys	0m0,023s

real	0m0,199s
user	0m0,180s
sys	0m0,018s
  ```

### 🤖 Assistant

⏵ Génération des résultats JSON et rédaction de la fiche

- **bash** `{"command": "python3 tools/n1_surface_neutre.py --bench > /tmp/n1_v2_bench.out && cat /tmp/n1_v2_bench.out && ls -l work/n1-surface-v2/resultats.json reports/n1-surface-v2.json && python3 - <<'PY'\nimport json\nr=json.load(open('reports/n1-surface-v2.json'))\nprint('\\n-- categories/exemples --')\np … [378 caractères tronqués]`

  ```
N1 surface v2 — projection neutre, fuite avant/après, miroir (64 phrases)
corpus : 64 phrases · {'en': 5, 'fr': 59}

(a) déterminisme / idempotence
    projection 2 exécutions identiques : 64/64 (1.0000) · digest 3c457f1e10581f90 = 3c457f1e10581f90
    idempotence : 64/64 (1.0000)

(b) fuite avant / après projection neutre
    langue dans les corps : 2438/2438 (1.0000) → 0/171 (0.0000)
    spans/offsets dans les corps : 2438 → 0
    faits de surface dans les corps : 2267 → 0
    texte source dans un corps : 64/64 → 0/64
    reconstruction exacte par faits : 64/64 → 0/64
    tokens source dans les corps : 400/400 (1.0000) → 360/400 formes/cibles (0.9000)
    annotation source séparée : 64/64 phrases

(c) prédications conservées
    171/171 occurrences (1.0000) · 64/64 phrases

(d) décodeur / miroir
    décodeur naturel : 61/64 rendues (0.9531)
    miroir sémantique naturel : 28/64 (0.4375) · empreinte brute 27/64
    décodeur neutre (corps seuls) : 61/64 · miroir canonique 61/64
    miroir assisté annotation source : 64/64 (restitution exacte source 64/64, annotation N1 seule — pas sémantique)
    échecs naturels : 36 {'non_rendu_sans_predication': 3, 'non_rendu': 0, 'chevauchement_
… [3758 caractères tronqués]
  ```

- **bash** `{"command": "date +%F; git status --short -- tools/n1_surface.py tools/n1_surface_neutre.py tools/tests/test_n1_surface_neutre.py tools/tests/test_n1_surface.py reports/n1-surface-v2.json reports/rapport-n1-surface-v2.md work/n1-surface-v2 docs/pilotage/en-cours.md docs/pilotage/roadmap.md AGENTS.md … [134 caractères tronqués]`

  ```
2026-12-17
 M AGENTS.md
M  docs/pilotage/en-cours.md
 M journal/README.md
 M journal/sessions/164252ea-4a61-4d01-963c-1df3e7ac16eb/rapport.md
 M journal/sessions/21d7e728-e57e-4409-b078-eb6cff2243cf/rapport.md
 M journal/sessions/2468e2d5-6f62-431c-996f-09b0e1e24108/digest.md
 M journal/sessions/2468e2d5-6f62-431c-996f-09b0e1e24108/rapport.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/977989e2-c2f7-4e05-b77e-11e6678e8d35/digest.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/c60e5e33-08b7-4694-a05b-66ab729c03ce/digest.md
 M journal/sessions/c60e5e33-08b7-4694-a05b-66ab729c03ce/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-autonome-3.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
 M journal/sessions/ece498cf-8e90-4e30-945c-a81260470467/digest.md
?? journal/sessions/164252ea-4a61-4d01-963c-1df3e7ac16eb/digest.md
?? journal/sessions/166a1428-4482-475e-9e2f-c648415348d1/
?? journal/session
… [265 caractères tronqués]
  ```

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface-v2.md", "content": "# N1 — projection neutre de la RSN v1 : la fuite de surface tombe à 0 dans les corps, le miroir sémantique reste **28/64**\n\n> **Ligne de roadmap** : **N** (modèle natif à trois niveaux, N1 … [9910 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface-v2.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale des tests et des fichiers livrés

- **bash** `{"command": "python3 - <<'PY'\nimport pathlib\np=pathlib.Path('tools/tests/test_n1_surface_neutre.py')\ns=p.read_text()\ns=s.replace('import pathlib\\nimport sys\\n','import json\\nimport pathlib\\nimport sys\\n')\ns=s.replace('''        assert item[\"texte\"] not in __import__(\"json\").dumps(\n    … [970 caractères tronqués]`

  ```
OK projection neutre : déterministe, idempotente, contrat respecté
OK non-fuite : 0 langue/span/graphème/faits dans les 171 corps neutres
OK prédications : 171/171 conservées, source dans l'annotation seule
OK nettoyage : faits/langue/span retirés des corps, source en annotation
OK contrôles négatifs : vide 4/4+None, RSN corrompue 7/7, rôles permutés 61/61
OK compatibilité N2RSN (corps neutres admis, VueSansSurface) et décodeur neutre
OK banc : deux exécutions identiques (digest stable), chiffres clés
N1 surface neutre : 7/7 tests
OK déterminisme (2 runs = même empreinte RSN et canonique)
OK encodeur : 36 candidats, 3 prédications canoniques
OK refus du vide (0 candidat, statut refus, décodeur vide)
OK décodeur : surface canonique depuis les seuls corps de candidats
OK miroir minimum : RSN → surface canonique → RSN relue
OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée
OK contrôle négatif : RSN corrompue détectée, rôles permutés → miroir échoue
N1 surface : 7/7 tests
neutre n1.neutre:363c855fa7e10e6e · statut ouvert · 3 prédications · empreinte 6076dbd91e6c37ff
corps neutres : [{"type": "predication", "role": "agent", "forme": "le chat", "cible": "
… [941 caractères tronqués]
  ```

- **bash** `{"command": "python3 tools/n1_surface_neutre.py --bench >/tmp/n1_v2_final.out && sha256sum reports/n1-surface-v2.json work/n1-surface-v2/resultats.json && head -5 /tmp/n1_v2_final.out", "description": "Regénérer les JSON finaux et vérifier identité"}`

  ```
d8935b049c09f39f41d9e5580aca9228945a8b728fe66618abd302c2dea4b954  reports/n1-surface-v2.json
d8935b049c09f39f41d9e5580aca9228945a8b728fe66618abd302c2dea4b954  work/n1-surface-v2/resultats.json
N1 surface v2 — projection neutre, fuite avant/après, miroir (64 phrases)
corpus : 64 phrases · {'en': 5, 'fr': 59}

(a) déterminisme / idempotence
    projection 2 exécutions identiques : 64/64 (1.0000) · digest 3c457f1e10581f90 = 3c457f1e10581f90
  ```

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "Mission N1-surface-v2 terminée (~7 min, CPU, aucun fichier interdit touché, aucun git add/commit).\n\nFichiers créés (non suivis, rien d'autre modifié par moi) :\n- tools/n1_surface_neutre.py (projeter_neutre, inspecter_neutre, decoder … [2535 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

⏵ Mission terminée et résultat transmis au parent

**Livrables créés (aucun fichier interdit modifié, aucun git add/commit)**
- `tools/n1_surface_neutre.py` — projection neutre `projeter_neutre`, contrat strict, décodeur neutre, décodeur assisté par annotation source, banc v2.
- `tools/tests/test_n1_surface_neutre.py` — **7/7** tests (~3 s CPU) ; `tools/tests/test_n1_surface.py` reste **7/7**.
- `reports/n1-surface-v2.json` et `work/n1-surface-v2/resultats.json` (identiques).
- `reports/rapport-n1-surface-v2.md`.

**Chiffres clés (64 phrases)**
| mesure | avant RSN v1 | après projection neutre |
|---|---:|---:|
| langue dans les corps | 2 438/2 438 | **0/171** |
| spans/offsets | 2 438 | **0** |
| faits de surface | 2 267 | **0** |
| texte source dans un corps | 64/64 | **0/64** |
| reconstruction exacte par faits | 64/64 | **0/64** |
| tokens source dans les corps | 400/400 (1,0) | 360/400 (0,9000 formes/cibles) |
| prédications conservées | 171 | **171/171**, 64/64 phrases |
| annotation source séparée | — | **64/64** phrases |
| décodeur naturel / miroir sémantique | 61/64 / 28/64 | **inchangés** |
| miroir assisté annotation N1 | — | **64/64** (restitution de surface, pas sémantique) |

Les 36 échecs naturels sont catégorisés : 21 `cible_absente_formes`, 11 `chevauchement_spans`, 3 `non_rendu_sans_predication`, 1 `jetons_hors_predication`. Contrôles : vide 4/4 (+`None`), RSN corrompue 7/7, rôles permutés 61/61 corps modifiés et miroir 0/61, nettoyage RSN sale 0 champ interdit, idempotence 64/64, deux exécutions identiques. Limites et « ce qui pourrait le rendre faux » détaillés dans la fiche.

