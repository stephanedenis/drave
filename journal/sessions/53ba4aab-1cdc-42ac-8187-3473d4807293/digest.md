# Session DSH — relecture

- identifiant : `53ba4aab-1cdc-42ac-8187-3473d4807293`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-15 14:50:41
- agent : standard


## Tour 1

### 👤 Utilisateur

Tu travailles dans le dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Tâche : construire et mesurer le niveau N1 « surface » d'un modèle natif à 3 niveaux : encodeur surface→RSN et décodeur RSN→surface avec miroir, sur des phrases françaises/anglaises réelles, sans LLM/API/GPU. Respecte AGENTS.md : ne touche PAS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, backlog, reports/ ; ne commite pas. Périmètre autorisé : tools/n1_surface.py (nouveau), tools/tests/test_n1_surface.py (nouveau), work/n1_surface/ (résultats). Timebox 50 min.

Contexte à lire : docs/theorie/modele-natif.md §2 (niveaux surface/RSN/pensée, miroir, neutralité/informativité), docs/methode/miroir.md, tools/bloc_linguistique.py (Heuristique().analyser ; Etiquette ; Annotation.texte/langue/etiquettes/meta), tools/rsn.py (depuis_annotation, State/Candidate), tools/restitution_v2.py et tools/restitution_v3.py (rendre_roles / relire_roles, preparer_annotation, gold), tools/tests/linguistique/gold_restitution_v2.json, tools/structures/donnees/gold-analyseur.json (si présents), tools/tests/test_rsn.py, tools/tests/test_restitution_v3.py.

Livrable exigé :
1. tools/n1_surface.py : module déterministe, stdlib seulement.
   - encoder(texte, langue=None) -> un état RSN (Candidate/State de tools/rsn.py) à partir de l'annotation du bloc de langue natif (Heuristique), sans réseau.
   - decoder(rsn) -> surface canonique : rendre une surface textuelle À PARTIR DE LA RSN (candidats/prédications), sans recopier le texte source stocké dans l'annotation ; documenter clairement ce que le décodeur peut/ne peut pas reconstruire (la RSN v1 est un quotient avec spans/forms ; si la reconstruction du texte exact est impossible, rendre la forme canonique lisible des rôles/prédications et mesurer honnêtement le miroir RSN→surface→RSN). Tu peux t'appuyer sur restitution_v2.rendre_roles/relire_roles ou écrire un rendu canonique minimal à partir des bodies de candidats.
   - Un drapeau ou fonction --bench qui mesure sur au moins 20 phrases (gold existant ou petit corpus) : (a) déterminisme de l'encodeur (2 runs = même empreinte) ; (b) nombre de phrases rendues par le décodeur ; (c) miroir : RSN(surface) -> surface canonique -> RSN relu, taux d'égalité des corps/empreintes (ou des rôles) ; (d) invariance : si tu disposes de plusieurs surfaces du même sens (gold v2/v3 variantes ou 5-10 paraphrases que tu construis et documentes), taux de même RSN canonique / même décision ; (e) contrôles négatifs : texte vide -> refus/0 candidat ; RSN corrompue/altérée -> le décodeur ou le relire la détecte (ou le miroir échoue) ; étiquettes/roles permutés -> le taux d'invariance/roundtrip s'effondre ; (f) non-fuite : le corps canonique de la RSN ne contient ni texte source ni langue ? (mesure ce qui est vrai aujourd'hui : tools/rsn.py met 'langue' dans le corps des faits ; signale-le comme limite ou mesure une normalisation qui l'enlève sans casser les tests existants).
   - Écris les résultats dans work/n1_surface/resultats.json (schéma simple) et imprime un tableau lisible.
2. tools/tests/test_n1_surface.py : tests verts (déterminisme, refus vide, miroir minimum, contrôle négatif), exit 0. Ne casse aucun test existant (tset_rsn, test_moteur, test_restitution_v3).
3. Commandes à exécuter et sorties clés : python3 tools/n1_surface.py --bench ; python3 tools/tests/test_n1_surface.py ; python3 tools/tests/test_rsn.py ; python3 tools/tests/test_restitution_v3.py.

Sois honnête : si le miroir exact échoue, dis-le avec le chiffre et explique la cause (RSN quotient/pertes) ; ne maquille pas un décodeur qui recopie le contexte source en prétendant reconstruire. Ne crée ni rapport ni JSON dans reports/. Ne commite pas. Réponds en 10 lignes max : 1) fait+chiffres 2) fichiers 3) commandes+preuves 4) contrôle négatif 5) ce qui pourrait le rendre faux 6) limites 7) prochaine action 8) diff d'état suggéré 9) commit (aucun) 10) blocage.
Your parent agent id is "5bfd42e1-b6cf-4c12-bd4c-3945f824f741". Before you finish, send your result to that agent with send_message({ agent_id: "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Lecture du contexte et des modules requis (modèle natif, miroir, rsn, restitution)

- **bash** `{"command": "git -C /home/stephane/Data13TB/stephane/GitHub/Qtrinet branch --show-current && git -C /home/stephane/Data13TB/stephane/GitHub/Qtrinet status --short | head -20 && ls tools/ | head -50 && ls work/ 2>/dev/null | head", "description": "Check branch, status and directory listing"}`

  ```
s/v7
 M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
 M reports/composition-sens.json
adaptateur_langue.py
agent-local
aiguille.py
aligneur_litteraire.py
amplification.py
analyse_alignement.py
analyse_empreinte.py
analyse_engram.py
analyse_experts_statique.py
analyse_flux.py
analyse_hc.py
analyse_litteraire.py
analyse_octets_par_jeton.py
analyse_reutilisation_experts.py
analyse_union_experts.py
ancre_professeur.py
applique_pont.py
approximabilite_bloc.py
apres-telechargement-k3.sh
archive_sessions.py
atomes_prediction.py
audit_drapeaux_harnais.py
audit_sessions.py
banc_612.py
banc_cli_robuste.py
banc_complet.py
banc_durci.py
banc-experts.py
banc_generation.py
banc_grammaticalite.py
banc_lecteur.py
banc_lecture.py
banc_modele.py
banc_palier1_critere.py
banc_palier1_critere_v3.py
banc_performance.py
banc_perplexite_gold.py
banc-prelire.py
banc_rag_contenu.py
banc_rag.py
banc_semantique.py
banc_trois_mondes.py
bench_listes.py
blanchiment_entree.py
bloc_code.py
bloc_linguistique.py
bloc_maths.py
bloc_preuve.py
bloc_tableaux.py
boucle-cerveau.sh
age
… [231 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md", "limit": 220}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/miroir.md", "limit": 150}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/rsn.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/theorie/modele-natif.md</path>
<type>file</type>
<content>
1: # Le modèle Drave natif — un graphe, un flux, trois niveaux
2: 
3: > **Ce que ce document est.** La **théorie** du modèle natif : ce qu'il est (un **graphe de blocs** exécuté sur un
4: > **bus de faits**), ce qui le distingue d'un transformeur monolithique, et le **principe de séparation à trois
5: > niveaux** — surface, RSN, pensée — qui rend la neutralité **mesurable** au lieu de la promettre. Les **chiffres**
6: > de `drave-n0` et des campagnes N sont dans [`reports/`](../../reports/) ; le **format** dans
7: > [`architecture-native.md`](architecture-native.md) et [`format-flux.md`](../implantation/format-flux.md) ;
8: > l'**implémentation d'un bloc impulsionnel** dans [`diehl-cook.md`](../implantation/diehl-cook.md).
9: 
10: > **Fiche concept — le modèle natif.**
11: > Un modèle Drave n'est pas un fichier de tenseurs : c'est un **graphe de blocs** dont les arêtes portent des
12: > **contrats typés**, exécuté par un **bus de listes valuées**, et **rejouable** à l'octet. `drave-n0` en est la
13: > première instance : 6 blocs, des octets, une attention locale, un
… [13573 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/methode/miroir.md</path>
<type>file</type>
<content>
1: # Le miroir de sortie renforce le modèle d'entrée
2: 
3: > Document de tâche, chargé depuis [`AGENTS.md`](../../AGENTS.md). À lire **avant de concevoir un test d'entrée**,
4: > une correction, ou une interface post-linguistique.
5: 
6: ## Le principe
7: 
8: Notre **sens → texte** (la sortie) sera toujours **plus léger et plus fiable** que notre **texte → sens** (l'entrée)
9: ✓✓ — parce que l'entrée doit gérer les **imperfections** du réel (bruit, orthographes multiples, langues mêlées,
10: coquilles), alors que la sortie part d'un sens **propre** ✓. On s'en sert donc comme d'un **miroir**.
11: 
12: ## Les quatre règles
13: 
14: 1. **Valider l'entrée par la sortie** ✓✓ : ce que l'entrée a compris doit pouvoir être **reproduit** par la sortie
15:    (restitution à l'identique, ou **boucle** entrée → sortie → entrée). *Si la sortie ne peut pas le redire, l'entrée
16:    a inventé ou perdu quelque chose* ✗✓.
17: 2. **Découpler le signal du bruit** ✓✓ : la sortie, plus fiable, sert de **référence** pour juger l'entrée — on
18:    mesure l'écart entre ce que l'entrée a extra
… [1803 caractères tronqués]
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

⏵ Inspection des modules de linguistique, restitution et des golds

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && wc -l tools/bloc_linguistique.py tools/restitution_v2.py tools/restitution_v3.py tools/tests/test_rsn.py tools/tests/test_restitution_v3.py tools/tests/linguistique/gold_restitution_v2.json tools/structures/donnees/gold-analyseur.jso … [187 caractères tronqués]`

  ```
3224 tools/bloc_linguistique.py
   806 tools/restitution_v2.py
   552 tools/restitution_v3.py
    74 tools/tests/test_rsn.py
   346 tools/tests/test_restitution_v3.py
   657 tools/tests/linguistique/gold_restitution_v2.json
  1158 tools/structures/donnees/gold-analyseur.json
  6817 total
cic
code
documents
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
test_moteur.py
test_panini_334.py
test_pensee_politique.py
test_pensee_store.py
test_produit_libre.py
test_produit.py
test_profils.py
test_restitution.py
test_restitution_v2.py
test_restitution_v3.py
test_rsn.py
test_schema_produit.py
test_tagger_api.py
test_verificateur_cic.py
test_verificateur_cic_v2.py
test_verifier_performance_fix.py
anaphore.py
classement_cible.py
classer_gv.py
evaluer_gold.py
gold_gele.json
gold.json
gold.py
gold_reel_50.py
gold_reel.json
gold_reel.py
gold-analyseur.json
llm.jsonl
mesure-analyseur.json
mesure-arbre.json

… [129 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bloc_linguistique.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/restitution_v3.py"}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bloc_linguistique.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """bloc_linguistique.py — le bloc d'étiquetage linguistique, du graphème à la pragmatique.
3: 
4: Un seul contrat (`BlocLinguistique.analyser`) et **plusieurs implémentations** :
5: 
6:   - `Heuristique` : CPU, déterministe, ultra-rapide ; elle étiquette la surface et produit des
7:     **candidats** pour l'ambigu ; elle déclare sa couverture et sa confiance ;
8:   - `MockNeuronal` : une implémentation neuronale **de contrat**, déterministe, pour tester la
9:     substitution et le parallèle sans GPU ;
10:   - `NeuronalLLM` : l'adaptateur réel, qui interroge un modèle local (`llama-cli`) et rend le
11:     même type d'annotation ;
12:   - `NeuronalLLMPOS` : le **tagger** neuronal réel — un modèle local, une liste de tokens, des
13:     POS alignés par grammaire GBNF ; c'est l'implémentation qualifiée sur le gold ;
14:   - `Parallele` et `Cascade` : les deux modes de composition. Le parallèle fusionne les
15:     étiquettes par confiance ; la cascade n'envoie au neuronal que le **résidu** des niveaux
16:     que l'heuristique ne couvre pas.
… [55077 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/restitution_v3.py</path>
<type>file</type>
<content>
1: """restitution_v3.py — la restitution v3 : les rôles des groupes prépositionnels.
2: 
3: La v2 lisait la préposition seule. La v3 ajoute le **contexte** et sépare les cinq rôles
4: nommés par la tâche : `lieu`, `temps`, `destinataire`, `possession`, `complement`
5: (plus `theme`, `moyen`, `but`, `agent`, `maniere`, `concession`, `source`).
6: 
7: Deux mesures, deux ors :
8: 
9: - le **gold v2** (46 textes) n'annote que `agent / prédicat / lieu` : on y mesure la
10:   précision et le rappel de ces trois rôles, avant (v2) et après (v3) ;
11: - le **gold S** (61 phrases, 144 rôles) annote les cinq catégories : on y mesure la
12:   précision et le rappel **par rôle**, avec les effectifs. Les cinq rôles n'y ont que
13:   18 occurrences — un `complement` zéro — et c'est une limite nommée, pas un résultat
14:   triomphal.
15: 
16: Le **contrôle négatif** permute les rôles prédits (les cinq, puis tous) : la mesure doit
17: s'effondrer. Le contrôle « rôle constant » et le contrôle « règles coupées » donnent les
18: planchers. Le codec `relire_roles(rendre_roles(a)) == principa
… [24975 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture de restitution_v2, des tests existants et des golds

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"^def \\|^class \\|^GOLD\\|^ROLE\" tools/restitution_v2.py | head -80 && echo ---- && head -60 tools/tests/linguistique/gold_restitution_v2.json && echo ---- && python3 -c \"import json;d=json.load(open('tools/structures/don … [216 caractères tronqués]`

  ```
42:ROLES = ("agent", "predicat", "lieu")
45:GOLD_DEFAUT = RACINE / "tools" / "tests" / "linguistique" / "gold_restitution_v2.json"
52:def normaliser_role(role: str) -> str:
61:def _valeur_lisible(valeur: str) -> str:
66:def _valeur_ou_vide(valeur: str) -> str:
71:def _segments_syntagmes(a: bl.Annotation) -> list[dict]:
96:def _cadre_vide() -> dict:
105:def _span(segment: dict | None) -> list[int] | None:
109:def _plus_proche(segments: list[dict], avant: bool, position: int,
124:def _cadre_de(predicat: dict, agents: list[dict], lieux: list[dict],
161:def cadres(a: bl.Annotation) -> list[dict]:
189:def cadre_principal(a: bl.Annotation, tous: list[dict] | None = None) -> dict:
200:def rendre_roles(a: bl.Annotation) -> dict:
245:def relire_roles(texte_lisible: str) -> dict:
262:def _canonique(valeur: str) -> str:
266:def comparer_cadre(predit: dict, variantes: list[dict]) -> dict:
310:def _cadre_constant_par_type(a: bl.Annotation) -> dict:
323:def melanger_roles(cadre: dict) -> dict:
330:def _lignes_rendu(rendu: dict) -> list[str]:
334:def controler_negatif_rendu(rendu: dict) -> dict:
379:def _dans_source(a: bl.Annotation, source: str) -> dict:
393:def mesurer_annotation_v2(a: bl.Annot
… [2498 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_rsn.py"}`
- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_restitution_v3.py", "limit": 120}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_rsn.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_rsn.py — les invariants de la RSN (la fondation de la pensée).
3: 
4: Ce que le test verrouille :
5:   1. la **canonicalisation** : clés triées, aucun flottant dans le corps ;
6:   2. l'**empreinte Merkle** : l'ordre des candidats ne change pas l'empreinte ;
7:   3. le **déterminisme** : deux analyses du même texte → la même empreinte ;
8:   4. la **surface → RSN** : un syntagme à rôle et cible devient une prédication ;
9:   5. le **contrôle négatif** : un texte vide ne produit aucun candidat (refus).
10: """
11: import json
12: import pathlib
13: import sys
14: 
15: sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
16: 
17: import tools.bloc_linguistique as bl  # noqa: E402
18: from tools.rsn import (Candidate, State, canonicaliser, depuis_annotation,  # noqa: E402
19:                        empreinte, h)
20: 
21: 
22: def test_canonicalisation():
23:     a = canonicaliser({"b": 1, "a": [3, 2]})
24:     b = canonicaliser({"a": [3, 2], "b": 1})
25:     assert a == b, "l'ordre des clés change le canonique"
26:     tr
… [1876 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_restitution_v3.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """test_restitution_v3.py — la restitution v3 (W5) : les rôles des GP.
3: 
4: Ce que le test fige :
5: - `role_gp` sépare `lieu / temps / destinataire / possession / complement` avec le
6:   contexte (`à` + lieu/temps/destinataire, `de` + GN/GV, `avec` + moyen, `par` +
7:   passif/moyen, `en` + temps/lieu/moyen/manière, anglais) : 24/24 cas ;
8: - la préparation dédoublonne les GP de même début sans avaler le verbe ;
9: - le gold v2 (46) passe de **19/46** cadres exacts (F1 0,5270) à **20/46** (F1 0,5406),
10:   avec `lieu` 3/6 (P 0,75, R 0,50, F1 0,60) ; le codec 46/46 n'est pas la fidélité ;
11: - le gold S (61/144) donne **144/144** (cinq rôles 18/18) ; le découpage montre +4 rôles
12:   et +1 appariement — les deux leviers ne sont pas confondus ;
13: - le contrôle négatif permute les rôles : les cinq tombent à **0/18**, la permutation de
14:   tous les rôles tombe à **0,4028** global, le rôle constant `lieu` à **0,0208** ;
15: - `--roles` (v2) reste inchangé ; `--roles-v3` est le mode v3.
16: """
17: from __future__ import anno
… [4805 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def analyser\\|refus\\|def _analyser\" tools/bloc_linguistique.py | head -60", "description": "Locate analyser and refus logic in bloc_linguistique"}`

  ```
132:    refus: str = ""
159:            "source": self.source, "refus": self.refus,
170:    def analyser(self, texte: str, langue: str | None = None,
175:    """Le modèle n'a pas rendu une annotation exploitable — le contrat refuse, il n'invente pas."""
1749:    def analyser(self, texte: str, langue: str | None = None,
1753:            # une entrée non textuelle est **refusée** proprement (le produit ne plante pas)
1754:            return Annotation(texte=str(texte)[:200], refus="non_texte", source=self.nom,
1755:                              trace=[{"etape": "refus", "raison": "non_texte",
1761:            return Annotation(texte=texte, refus="vide", source=self.nom,
1762:                              trace=[{"etape": "refus", "raison": "vide"}],
2148:    def analyser(self, texte: str, langue: str | None = None,
2219:    def analyser(self, texte: str, langue: str | None = None,
2329:    def analyser(self, texte: str, langue: str | None = None,
2335:            return Annotation(texte=texte, langue=lg, script=script, refus="vide", source=self.nom)
2341:            return Annotation(texte=texte, langue=lg, script=script, refus="vide", source=self.nom)
2370:                          
… [1574 caractères tronqués]
  ```

- **read** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/restitution_v2.py", "limit": 450}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/restitution_v2.py</path>
<type>file</type>
<content>
1: """restitution_v2.py — la restitution v2 : les rôles (agent, prédicat, lieu).
2: 
3: La v0 restitue la **surface** (graphème → texte) ; la v1 restitue la **forme canonique**
4: (segments + rôles + cibles). La v2 ajoute une lecture **lisible des rôles** : un cadre
5: principal `agent / prédicat / lieu`, les cadres de chaque prédicat, et les segments de rôle.
6: 
7: La fidélité des rôles ne se mesure pas contre l'annotation qui les produit (ce serait une
8: tautologie) : elle se mesure contre un **or de rôles écrit à la main** sur les 46 textes
9: annotables du banc v0 (`tools/tests/linguistique/gold_restitution_v2.json`). L'or ne porte
10: que le **cadre principal** et quelques variantes d'ambiguïté ; il ne prétend pas annoter
11: toutes les propositions.
12: 
13: Deux mesures sont séparées :
14: 
15: - la **restitution** du rôle (le rôle est-il lisible et relu à l'identique ?) — un codec ;
16: - la **fidélité** du rôle (le rôle est-il celui de l'or ?) — une exactitude sémantique.
17: 
18: Le contrôle négatif retire ou permute les rôles du rendu : le lecteur doit le vo
… [19219 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1740,1830p' tools/bloc_linguistique.py && echo ===== && python3 - <<'EOF'\nimport sys, json\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nh=bl.Heuristique()\nfor t in [\"Le chat dort.\", \"Le chat de la voisi … [479 caractères tronqués]`

  ```
segments.append({"type": "GP", "role": _role_gp(t), "niveau": 1,
                                 "debut": d, "fin": mots[j - 1][1],
                                 "texte": texte[d:mots[j - 1][1]], "candidats": []})
                i = j
                continue
            i += 1
        return segments

    # -- analyse ------------------------------------------------------------
    def analyser(self, texte: str, langue: str | None = None,
                 contexte: str | None = None) -> Annotation:
        t0 = time.perf_counter()
        if not isinstance(texte, str):
            # une entrée non textuelle est **refusée** proprement (le produit ne plante pas)
            return Annotation(texte=str(texte)[:200], refus="non_texte", source=self.nom,
                              trace=[{"etape": "refus", "raison": "non_texte",
                                      "type": type(texte).__name__}],
                              cout={"octets": 0, "duree_s": round(time.perf_counter() - t0, 6)})
        texte = texte or ""
        trace: list[dict] = []
        if not texte.strip() or not any(ch.isalpha() or ch.isdigit() for ch in texte):
            return Annotation(texte=texte, 
… [13564 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Exploration des prédications RSN et du roundtrip possible

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nfrom tools.rsn import depuis_annotation\nh=bl.Heuristique()\ngold=json.load(open('tools/tests/linguistique/gold_restitution_v2.json')) … [510 caractères tronqués]`

  ```
ID f01 'Le chat dort.' lang fr ncand 22 npred 2
    agent 'Le chat' -> 'dort' niv 1 span 0 7
    predicat 'dort' -> 'chat' niv 0 span 8 12
ID f02 'Le chat de la voisine qui dort sur le toit se réveille.' lang fr ncand 65 npred 5
    agent 'Le chat' -> 'réveille' niv 1 span 0 7
    possession 'de la voisine' -> 'réveille' niv 2 span 8 21
    qualite 'qui dort sur le toit' -> 'voisine' niv 2 span 22 42
    qualité 'qui dort sur le toit se réveille' -> 'réveille' niv 1 span 22 54
    predicat 'se réveille' -> 'voisine' niv 0 span 43 54
ID f03 "Bonjour ! Comment allez-vous aujourd'hui ?" lang fr ncand 42 npred 2
    agent 'Comment' -> 'allez' niv 0 span 10 17
    temps "aujourd'hui" -> 'allez' niv 1 span 29 40
ID f04 "Ferme la porte, s'il te plaît." lang fr ncand 42 npred 2
    patient 'la porte' -> 'Ferme' niv 1 span 6 14
    hypothese "s'il te plaît" -> 'porte' niv 2 span 16 29
ID f05 'Ne touche pas à ça !' lang fr ncand 33 npred 2
    destinataire 'à ça' -> 'pas' niv 1 span 14 18
    patient 'ça' -> 'pas' niv 1 span 16 18
ID f06 "Je ne pense pas qu'il viendra demain, mais nous verrons bien." lang fr ncand 70 npred 5
    agent 'Je' -> 'pense' niv 0 span 0 2
    contenu "qu'il viendra
… [1462 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nh=bl.Heuristique()\ngold=json.load(open('tools/tests/linguistique/gold_restitution_v2.json'))\ng2=json.load(open('tools/structures/don … [653 caractères tronqués]`

  ```
gold v2 textes: 46
langues: ['en', 'fr', 'it', 'und']
gold analyseur phrases: 61 dev/test {'dev': 7, 'test': 16, 'holdout': 38}
exemples: ['Le chat de la voisine qui dort sur le toit se réveille.', "J'ai vu l'homme avec le télescope.", "La femme a vu l'homme dans le parc.", 'Il a couru pour attraper le bus.', 'Il a parlé à Marie de son projet.', "Elle a dit qu'elle viendrait hier.", 'Le canard est prêt à manger.', "Le livre que j'ai lu est passionnant."]
exemples gold v2: ['Le chat dort.', 'Le chat de la voisine qui dort sur le toit se réveille.', "Bonjour ! Comment allez-vous aujourd'hui ?", "Ferme la porte, s'il te plaît.", 'Ne touche pas à ça !', "Je ne pense pas qu'il viendra demain, mais nous verrons bien.", 'The cat sleeps on the roof.', 'Where is the nearest train station, please?', "Don't forget to bring your passport.", 'Le prix est de 1 234,56 € pour 3 articles.']
refus sur gold v2: []
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,120p' tools/roles_vocabulaire.py && echo ==== && sed -n '1,80p' tools/roles_gp.py && echo ==== && grep -n \"def segments_lineaires\\|def canoniser\" -A30 tools/restitution.py | head -80", "description": "Inspect role vocabu … [32 caractères tronqués]`

  ```
"""roles_vocabulaire.py — le vocabulaire **fermé** des rôles de l'annotation.

Le produit publie un rôle par syntagme (`meta.role`). Les règles internes en produisent
plusieurs orthographes et plusieurs granularités : `prédicat`/`predicat`, `qualité`/
`qualite`, `patient`/`complément`/`groupe nominal` pour un GN, `possession` pour le
possesseur, etc. Un consommateur qui filtre `role == "predicat"` ne doit pas dépendre de
la règle qui a produit le segment.

Ce module est la **seule** table de passage. Il est pur (aucun import du bloc) pour que
les tests puissent le charger seul et pour que le schéma JSON puisse publier la même
liste (`tools/schemas/drave-annotation-v2.json`).

    from tools.roles_vocabulaire import ROLES, normaliser_role
    normaliser_role("prédicat")        # "predicat"
    normaliser_role("groupe nominal")  # "objet"
    normaliser_role("inventé")         # lève RoleHorsVocabulaire

Le vocabulaire est volontairement **petit** : huit rôles. Ce n'est pas une annotation
sémantique plus fine ; c'est une **normalisation** de ce que les règles publient déjà.
La table est exhaustive pour les rôles produits par `bloc_linguistique.py` et le
générateur S ; un rôle inconnu
… [10630 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '120,260p' tools/tests/test_restitution_v3.py && echo ==== && ls work | head -5 && git check-ignore work/n1_surface/x.json 2>/dev/null || echo \"not-ignored\"", "description": "Check test v3 contents and work dir ignore state" … [1 caractères tronqués]`

  ```
class TestBancV3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.banc = json.loads(BANC.read_text(encoding="utf-8"))
        cls.gold = json.loads(GOLD.read_text(encoding="utf-8"))
        cls.items = restitution.items_banc(cls.banc)
        cls.rapport = v3.mesurer_banc_v3(cls.items, cls.gold)

    def test_synthese(self):
        s = self.rapport["synthese"]
        self.assertEqual(s["n"], 50)
        self.assertEqual(s["annotations"], 46)
        self.assertEqual(s["refus"], 4)
        self.assertEqual(s["or_textes"], 46)
        c = s["cadre"]
        self.assertEqual(c["exacts"], 20)
        self.assertEqual(c["exacts_non_vides"], 17)
        self.assertEqual(c["exacts_vides"], 3)
        self.assertEqual(c["partiels"], 43)
        self.assertEqual(c["exacts_stricts"], 17)
        r = s["roles"]
        self.assertEqual(r["exacts"], 93)
        self.assertEqual(r["total"], 138)
        self.assertEqual(r["justes"], 40)
        self.assertEqual(r["attendus"], 77)
        self.assertEqual(r["predits"], 71)
        self.assertEqual(r["faux_positifs"], 31)
        self.assertEqual(r["faux_negatifs"], 37)
        self.assertAlmostEqual(r["precision"], 0.5
… [5792 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test exploratoire de stratégies de décodage et de miroir sur les golds

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json, collections, re\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nimport tools.restitution_v3 as v3\nfrom tools.rsn import depuis_annotation, h\nfrom tools.roles_vocabulaire import no … [966 caractères tronqués]`

  ```
goldv2 n 46 zero-pred 6 langues {'fr': 35, 'en': 5, 'und': 5, 'it': 1} pred counts [(0, 6), (1, 7), (2, 8), (3, 8), (4, 1), (5, 9), (6, 4), (9, 1)]
goldS n 61 zero-pred 2 langues {'fr': 61} pred counts [(0, 2), (2, 20), (3, 27), (4, 10), (5, 2)]
goldv2 prep n 46 zero-pred 6 langues {'fr': 35, 'en': 5, 'und': 5, 'it': 1} pred counts [(0, 6), (1, 7), (2, 9), (3, 7), (4, 6), (5, 5), (6, 3), (8, 1)]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, json, collections\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nimport tools.restitution_v3 as v3\nimport tools.restitution as rest\nfrom tools.rsn import depuis_annotation\nfrom tools. … [2400 caractères tronqués]`

  ```
goldS prep False total 61 rendu 59 miroir_predset 29 rawfp 29 text_exact 29
  EX "J'ai vu l'homme avec le télescope." -> "J'ai l'homme avec le télescope."
    avant (('agent', 'j ai', 'vu'), ('objet', 'l homme', 'vu'), ('qualite', 'avec le télescope', 'vu'))
    apres (('qualite', 'avec le télescope', 'l homme'),)
  EX 'Il a couru pour attraper le bus.' -> 'Il pour attraper le bus.'
    avant (('agent', 'il', 'couru'), ('destinataire', 'pour attraper le bus', 'couru'))
    apres (('destinataire', 'pour attraper le bus', 'il'),)
goldS prep True total 61 rendu 59 miroir_predset 29 rawfp 29 text_exact 29
  EX "J'ai vu l'homme avec le télescope." -> "J'ai l'homme avec le télescope."
    avant (('agent', 'j ai', 'vu'), ('objet', 'avec le télescope', 'vu'), ('objet', 'l homme', 'vu'))
    apres (('objet', 'avec le télescope', 'l homme'),)
  EX 'Il a couru pour attraper le bus.' -> 'Il pour attraper le bus.'
    avant (('agent', 'il', 'couru'), ('destinataire', 'pour attraper le bus', 'couru'))
    apres (('destinataire', 'pour attraper le bus', 'il'),)
goldv2 prep False total 46 rendu 40 miroir_predset 5 rawfp 2 text_exact 2
  EX "Bonjour ! Comment allez-vous aujourd'hui ?" -> "Comment a
… [665 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du corpus réuni et de la reconstruction exacte par les faits

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys,json\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl\nfrom tools.rsn import depuis_annotation\ngS=[p['texte'] for p in json.load(open('tools/structures/donnees/gold-analyseur.json'))['phras … [1402 caractères tronqués]`

  ```
goldS 61 goldV2 46 overlap 1
v2 not in S 45
v2 langues par item: {'f07': 'en', 'f08': 'en', 'f09': 'en', 'f13': 'und', 'f18': 'und', 'f27': 'und', 'f33': 'it', 'f35': 'en', 'f36': 'en', 'f37': 'und', 'f48': 'und'}
corpus 66
tot 66 recon graph exact 66 doc_in 66 lang_c 2498 / 2498 1.0
  ```

### 🤖 Assistant

⏵ Calibrage des paraphrases et du miroir canonique

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys,json,collections\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl, tools.restitution_v3 as v3, tools.restitution as rest\nfrom tools.rsn import depuis_annotation, h\nfrom tools.roles_vocabul … [4083 caractères tronqués]`

  ```
corpus 66 rendu 63 miroir canon 30 raw 29
perm controle elig 63 match 0
fr_chat_lieu samebody False samesurf False decoded ['Le chat dort sur le toit.', 'Sur le toit le chat dort.']
    'Le chat dort sur le toit.' -> (('agent', 'le chat', 'dort'), ('lieu', 'sur le toit', 'dort'), ('predicat', 'dort', 'chat'))
    'Sur le toit, le chat dort.' -> (('agent', 'le chat', 'toit'), ('lieu', 'sur le toit', 'dort'), ('predicat', 'dort', 'toit'))
fr_ponct_casse samebody True samesurf False decoded ['Le chat dort.', 'le chat dort.', 'Le chat dort.']
    'Le chat dort.' -> (('agent', 'le chat', 'dort'), ('predicat', 'dort', 'chat'))
    'le chat dort' -> (('agent', 'le chat', 'dort'), ('predicat', 'dort', 'chat'))
    'Le chat dort !' -> (('agent', 'le chat', 'dort'), ('predicat', 'dort', 'chat'))
fr_espace samebody True samesurf True decoded ['Le chat dort sur le toit.', 'Le chat dort sur le toit.']
    'Le chat dort sur le toit.' -> (('agent', 'le chat', 'dort'), ('lieu', 'sur le toit', 'dort'), ('predicat', 'dort', 'chat'))
    'Le chat  dort  sur le toit .' -> (('agent', 'le chat', 'dort'), ('lieu', 'sur le toit', 'dort'), ('predicat', 'dort', 'chat'))
fr_paraphrase_repos samebody False sa
… [2764 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys,json,collections\nsys.path.insert(0,'.')\nimport tools.bloc_linguistique as bl, tools.restitution_v3 as v3\nfrom tools.rsn import depuis_annotation\nfrom tools.roles_vocabulaire import normaliser_role, R … [864 caractères tronqués]`

  ```
roles raw {'agent': 65, 'possession': 1, 'qualite': 7, 'qualité': 7, 'predicat': 27, 'patient': 5, 'moyen': 1, 'lieu': 5, 'but': 3, 'destinataire': 5, 'theme': 4, 'contenu': 5, 'complément': 6, 'temps': 10, 'cause': 4, 'concession': 1, 'hypothese': 2, 'groupe nominal': 14, 'maniere': 2, 'consequence': 1}
hors vocab {}
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '330,388p' tools/restitution.py", "description": "Inspect restitution token normalization helpers"}`

  ```
def mesurer_banc(items: list[dict], langue: str | None = None, graine: int = 0) -> dict:
    """Mesure la restitution sur une liste de textes (`id`, `texte`, `langue` optionnelle).

    `langue=None` laisse le bloc détecter, comme le CLI sans `--langue` — c'est la
    condition du banc des 50 textes libres.
    """
    h = bl.Heuristique()
    resultats: list[dict] = []
    for item in items:
        texte = item.get("texte", "")
        ident = item.get("id", f"t{len(resultats) + 1:02d}")
        a = h.analyser(texte, langue)
        if a.refus:
            resultats.append({
                "id": ident,
                "refus": a.refus,
                "caracteres": len(texte),
                "langue": a.langue,
            })
            continue
        m = mesurer_annotation(a, texte, graine)
        resultats.append({
            "id": ident,
            "refus": "",
            "langue": a.langue,
            "caracteres": len(texte),
            "etiquettes": len(a.etiquettes),
            "surface": m["surface"],
            "surface_sans_controle": m["surface_sans_controle"],
            "mots": m["niveaux"]["mot"],
            "pos": m["niveaux"]["pos"],
            "mi
… [795 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture du module tools/n1_surface.py (encodeur, décodeur, normalisation, banc)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py", "content": "#!/usr/bin/env python3\n\"\"\"n1_surface.py — le niveau N1 « surface » du modèle natif : surface → RSN et RSN → surface.\n\nCe module est **déterministe, stdlib seulement, sans réseau ni LLM**. Il matéri … [41064 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Correction des f-strings et nettoyage, puis premier lancement du banc

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py", "old_string": "import copy\nimport json\nimport pathlib\nimport re\nimport sys", "new_string": "import copy\nimport hashlib\nimport json\nimport pathlib\nimport re\nimport sys"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py", "old_string": "def _altérations(etat: rsn.State) -> list[tuple[str, rsn.State]]:\n    \"\"\"Les RSN corrompues du contrôle négatif (structurellement invalides).\"\"\"\n    def _premiere_pred(corps: dict) -> dict | N … [284 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py", "old_string": "            \"empreinte_globale_run1\": __import__(\"hashlib\").sha256(\n                \"\".join(empreintes_1).encode()).hexdigest(),\n            \"empreinte_globale_run2\": __import__(\"hashlib\") … [332 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py", "old_string": "        \"(a) déterminisme de l'encodeur (2 runs, même empreinte)\",\n        f\"    {det['identiques']}/{det['phrases']} identiques  ({\n            det['taux']:.4f})  run1={det['empreinte_globale_ru … [361 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface.py has been updated successfully.
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/n1_surface.py --bench", "description": "Run the N1 surface benchmark"}`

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
… [638 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du miroir sur phrases témoins avant d'écrire les tests

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys;sys.path.insert(0,'.')\nimport tools.n1_surface as n1\nfor t in [\"Le chat dort.\", \"Le chat dort sur le toit.\", \"Il a parlé à Marie de son projet.\"]:\n    st=n1.encoder(t); s=n1.decoder(st); st2=n1. … [640 caractères tronqués]`

  ```
'Le chat dort.' -> 'Le chat dort.' corps True brut True
'Le chat dort sur le toit.' -> 'Le chat dort sur le toit.' corps True brut True
'Il a parlé à Marie de son projet.' -> 'Il à Marie de son projet.' corps False brut False
perm 'Le chat dort sur le toit.' False {'agent': 'dort', 'predicat': '', 'lieu': '', 'roles': ['agent', 'objet', 'temps']} {'agent': 'le chat', 'predicat': 'dort', 'lieu': 'sur le toit', 'roles': ['agent', 'lieu', 'predicat']}
langue raw True norm False
recon True
  ```

### 🤖 Assistant

⏵ Écriture de tools/tests/test_n1_surface.py

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface.py", "content": "#!/usr/bin/env python3\n\"\"\"test_n1_surface.py — le niveau N1 surface : encodeur, décodeur, miroir, contrôles.\n\nCe que le test verrouille :\n  1. le **déterminisme** de l'encodeur (deux ap … [7493 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des commandes exigées et des tests de non-régression

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && echo \"=== bench ===\" && python3 tools/n1_surface.py --bench && echo \"=== test_n1_surface ===\" && python3 tools/tests/test_n1_surface.py && echo \"=== test_rsn ===\" && python3 tools/tests/test_rsn.py && echo \"=== test_restitutio … [203 caractères tronqués]`

  ```
=== bench ===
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
    RSN corrompue détectée : 7/
… [4099 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification finale des fichiers, du JSON et de l'état git

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && echo \"---\" && ls -l tools/n1_surface.py tools/tests/test_n1_surface.py work/n1_surface/resultats.json && echo \"---\" && python3 - <<'EOF'\nimport json\nr=json.load(open('work/n1_surface/resultats.json'))\npri … [702 caractères tronqués]`

  ```
M journal/README.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md
 M journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md
 M journal/sessions/MANIFEST.md
?? tools/n1_surface.py
?? tools/tests/test_n1_surface.py
?? tools/tests/trois_niveaux/
---
-rw-------. 1 stephane stephane 39534 15 déc 14:56 tools/n1_surface.py
-rw-------. 1 stephane stephane  7400 15 déc 14:57 tools/tests/test_n1_surface.py
-rw-r--r--. 1 stephane stephane 28184 15 déc 14:57 work/n1_surface/resultats.json
---
schema drave.n1.surface.bench corpus 64 {'en': 5, 'fr': 59}
non rendues [{'id': 'h043', 'texte': 'Une belle maison.'}, {'id': 'h052', 'texte': 'La ferme.'}, {'id': 'f09', 'texte': "Don't forget to bring your passport."}]
doublons goldS [('Le petit chat noir dort.', 2), ('Le roi Louis parle.', 2)]
paraphrase details same_decision but not same_corps: ['fr_chat_lieu', 'fr_preposition_temps', 'en_aspect_lexical']
--- CLI texte ---
état s0 · statut ouvert · 36 candidats · empreinte b1fbeba5805e7d19
corps canonique : {"type": "n1.corps_canonique", "predications": [{"role": "agent", "forme": "le chat", "cible": "dort"}, {"role": "lieu", "forme": "sur le toit", "cible": "dort"}, {"r
… [101 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoportant à l'agent parent

- **send_message** `{"agent_id": "5bfd42e1-b6cf-4c12-bd4c-3945f824f741", "message": "1) Fait+chiffres : N1 surface construit (encodeur Heuristique+rôles v3→rsn.depuis_annotation, décodeur canonique prédications sans Annotation.texte). Banc 64 phrases réelles (59 fr + 5 en ; gold-analyseur 61 dédupliqué à 59 + 5 en gold … [2705 caractères tronqués]`

  ```
message delivered to agent 5bfd42e1-b6cf-4c12-bd4c-3945f824f741
  ```

### 🤖 Assistant

1) Fait+chiffres : N1 surface construit ; banc 64 phrases (59 fr, 5 en) : déterminisme 64/64, décodeur 61/64 (0,9531), miroir corps canonique 28/64 (0,4375) et empreinte brute 27/64 (0,4219), invariance 5/11 corps / 8/11 décision, non-fuite langue brute 2438/2438 → 0/2438 normalisée mais reconstruction exacte par faits graphème 64/64 et 0,9000 tokens source dans le corps canonique.
2) Fichiers : `tools/n1_surface.py`, `tools/tests/test_n1_surface.py`, `work/n1_surface/resultats.json` (aucun fichier interdit touché).
3) Commandes+preuves : `python3 tools/n1_surface.py --bench` OK ; `test_n1_surface.py` 7/7 OK ; `test_rsn.py` 5/5 OK ; `test_restitution_v3.py` 29 tests OK ; `test_moteur.py` 7/7 OK.
4) Contrôle négatif : vide 4/4 refusé (0 candidat), RSN corrompue 7/7 détectée (décodeur lève `RSNInvalide`), rôles permutés → miroir 0/61 et invariance 0/11 (effondrement).
5) Ce qui pourrait le rendre faux : paraphrases construites à la main non gold, dépendance aux règles Heuristique/v3, décision = proxy cadre+rôles (8/11 dont 3 corps différents), 2 doublons goldS dédupliqués.
6) Limites : miroir exact échoue (RSN v1 quotient avec spans/forms/langue, décodeur lossy : jetons hors prédication, verbes sans attachement, ponctuation absents, 3/64 non rendues) ; la fuite de surface persiste après retrait de `langue`.
7) Prochaine action : réduire la fuite de surface (retirer langue/spans/faits de surface du corps canonique) ou enrichir le décodeur avec les GV sans attachement, puis passer à N2.
8) Diff d'état suggéré : marquer N1 mesuré dans `en-cours`/`roadmap` avec ces chiffres et créer la fiche `reports/` côté parent (hors périmètre).
9) Commit : aucun.
10) Blocage : aucun.

