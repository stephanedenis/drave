# Session DSH — relecture

- identifiant : `5d2f8d8e-d0dc-4bc2-bba6-129ec442ddf3`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:06:13
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C5b — Panini-FS hub**, **écris les fichiers d'abord, vite (≤12 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/panini_hub.py`, `tools/tests/interactions/test_panini_hub.py`, `reports/rapport-interlingua-panini-hub.md`, `reports/interlingua-panini-hub.json`. Ne modifie aucun fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Ne lis PAS socle.py en entier : `grep -n "def \|class "` + `sed` ciblé ≤100 lignes sur `Socle` (`enregistrer`, `lire`, `lister`, `annoter`, `patcher`, `promouvoir`/API voisine), et regarde `tools/interactions/adaptateur_fichiers.py` signatures via grep (`exporter`, `importer`), `formats.py` (`formats_ids`, `rendre`, `lire`), `adaptateur_ontowave.py` (`vue_ontowave`, `verifier_vue`).
Livre un module compact (~200-300 lignes) :
- `construire_index(socle)` → index sémantique déterministe `{schema:"drave.panini.index",version:1,objets:{id:{type,codec,sha256,annotations:[roles],provenance,dictionnaire}}, par_type, par_role, par_hash}` ; `verifier_index(socle,index)` (intégrité, refus `INDEX_INVALIDE`, `OBJET_INCONNU`) ; reconstruction depuis socle existant.
- `requeter(socle, requete)` : filtres fermés (type/codec/role/valeur/annotation/sha/id/texte neutre/dictionnaire) ; refus `REQUETE_INVALIDE` pour clé inconnue/valeur invalide ; résultats triés par id ; `compter` ; requêtes négatives testées.
- `annoter(socle, id, annotation)`, `patcher(...)`, `promouvoir(...)`/`versionner` via l'API `Socle` existante (adaptation si noms diffèrent), retour objet/id/version ; refus nommés ; aucune perte d'annotation/provenance.
- `projeter(socle, ids, formats=None)` : rend chaque objet neutre dans les 6 formats via `formats.rendre` fidèlement (ou `lire` pour l'inverse) ; `exporter_importer(socle, dossier)` via `adaptateur_fichiers` exacte ; `vue_neutre(socle)` via `adaptateur_ontowave` vérifiée ; **preuve non-compression** : hash/id/annotations/provenance conservés exactement, dédup par contenu (2 fois même contenu → même hash sans perte), mesurer tailles avant/après export (peut être plus gros), fidélité 100 %.
- Tests rapides (<10 s) : index/requêtes/refus, annotation/patch/version, projection 6 formats fidèle, export/import exact, ontowave vue valide, dédup, déterminisme, contrôles négatifs (index corrompu, requête invalide, hash/objet altéré) ; pas de FUSE obligatoire.
- Rapport/JSON courts : contrat, chiffres (objets, index, requêtes, octets/fidélité, temps), contrôles négatifs, limites (pas de compression perdue, pas d'inférence, adaptateurs existants), ce qui pourrait être faux. JSON strict sans NaN.
Lance `python3 -m unittest tools.tests.interactions.test_panini_hub -v`. Compte rendu ≤7 lignes : API, chiffres, tests/temps, limites, fichiers. Ne commit pas.
Your parent agent id is "e860c41f-001c-405e-9c7f-5fa3ae4d492b". Before you finish, send your result to that agent with send_message({ agent_id: "e860c41f-001c-405e-9c7f-5fa3ae4d492b", message: "<self-contained result>" }). The parent shares your workspace but does not automatically receive your transcript, tool output, or reasoning. Send earlier messages as well when a finding changes what the parent should do next; sending a message does not end your turn.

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

⏵ Inspection rapide des signatures Socle et adaptateurs existants

- **bash** `{"command": "grep -rn \"class Socle\\|def enregistrer\\|def lire\\|def lister\\|def annoter\\|def patcher\\|def promouvoir\" tools/ --include=*.py | head -50", "description": "Find Socle class and methods", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/diff_flux.py:14:def lire(chemin):
tools/profil_flux.py:14:def lire(chemin):
tools/flux_codec.py:114:def lire_rust(chemin):
tools/analyse_flux.py:57:def lire(chemin):
tools/pair_factice.py:21:def lire_tout(sock, n):
tools/clusters_moe.py:32:def lire(chemin):
tools/convertir_clusters.py:77:    def lire(self, n):
tools/convertir_clusters.py:115:def lire_entete(chemin):
tools/convertir_clusters.py:177:def lire_entetes(chemin):
tools/convertir_clusters.py:248:def lire_valeur(f, ttype):
tools/convertir_clusters.py:277:        def lire(self, n):
tools/convertir_clusters.py:306:        def lire(self, n):
tools/convertir_clusters.py:346:def lire_trace(chemin):
tools/lire_meta_gguf.py:53:def lire(chemin, motifs):
tools/lire_meta_gguf.py:77:def lire_tenseur_f32(chemin, motif, index):
tools/compare_etats.py:25:def lire_drave(chemin):
tools/compare_etats.py:31:def lire_ref(chemin):
tools/analyse_engram.py:25:def lire(chemin):
tools/verifier_v41_mhc.py:111:    def lire(self, nom, lignes=None):
tools/compare_logits.py:63:def lire(chemin):
tools/analyse_octets_par_jeton.py:47:    def lire(self, n):
tools/analyse_octets_par_jeton.py:73:def lire_entete(chemin):
tools/granularite_flux.py:31:def
… [1527 caractères tronqués]
  ```

- **bash** `{"command": "grep -rn \"def exporter\\|def importer\\|def formats_ids\\|def rendre\\|def lire\\|def vue_ontowave\\|def verifier_vue\" tools/ --include=*.py | head -60", "description": "Find adaptor and formats signatures", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/diff_flux.py:14:def lire(chemin):
tools/profil_flux.py:14:def lire(chemin):
tools/flux_codec.py:114:def lire_rust(chemin):
tools/analyse_flux.py:57:def lire(chemin):
tools/pair_factice.py:21:def lire_tout(sock, n):
tools/clusters_moe.py:32:def lire(chemin):
tools/convertir_clusters.py:77:    def lire(self, n):
tools/convertir_clusters.py:115:def lire_entete(chemin):
tools/convertir_clusters.py:177:def lire_entetes(chemin):
tools/convertir_clusters.py:248:def lire_valeur(f, ttype):
tools/convertir_clusters.py:277:        def lire(self, n):
tools/convertir_clusters.py:306:        def lire(self, n):
tools/convertir_clusters.py:346:def lire_trace(chemin):
tools/lire_meta_gguf.py:53:def lire(chemin, motifs):
tools/lire_meta_gguf.py:77:def lire_tenseur_f32(chemin, motif, index):
tools/compare_etats.py:25:def lire_drave(chemin):
tools/compare_etats.py:31:def lire_ref(chemin):
tools/analyse_engram.py:25:def lire(chemin):
tools/verifier_v41_mhc.py:111:    def lire(self, nom, lignes=None):
tools/compare_logits.py:63:def lire(chemin):
tools/analyse_octets_par_jeton.py:47:    def lire(self, n):
tools/analyse_octets_par_jeton.py:73:def lire_entete(chemin):
tools/granularite_flux.py:31:def
… [2350 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/ tools/tests/interactions/ reports/ 2>&1 | head -60", "description": "List relevant directories", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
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
a6.2-hc.json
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
alignement-3b.json
alignement-7b.json
alignement-verne.md
analyse-litteraire.json
anneau.json
archive
archive-429.json
atomes-niveaux.json
atomes-prediction.json
  ```

- **bash** `{"command": "ls tools/interactions/ tools/tests/interactions/ 2>&1; find tools -name \"socle*.py\" -o -name \"adaptateur_fichiers.py\" -o -name \"formats.py\" -o -name \"adaptateur_ontowave.py\" 2>/dev/null", "description": "List interactions dirs and find files", "workdir": "/home/stephane/Data13TB … [26 caractères tronqués]`

  ```
tools/interactions/:
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
boucle_verification.py
capacites.json
commun.py
corpus_interactions.py
corpus_interlingua.py
diagnostic.py
dictionnaire.json
drave_n0.py
drvm_modeles.py
executeur.py
file_execution.py
formats.json
formats.py
__init__.py
interaction.py
interlingua.py
modules.json
modules.py
natif_multisurface.py
panini_hub.py
promotion.py
__pycache__
sessions.py
socle.py
sondes.py
validation.py

tools/tests/interactions/:
__init__.py
__pycache__
test_actions.py
test_adaptateur_fichiers.py
test_adaptateur_fuse.py
test_adaptateur_ontowave.py
test_api_contrats.py
test_api_diagnostic.py
test_api_enveloppes_valides.py
test_api_executeur.py
test_api_socle_corrompu.py
test_api_socle_promotion.py
test_api_tls_reseau.py
test_api_ttl_quota.py
test_artefacts_socle.py
test_audit_securite.py
test_cas_usage.py
test_catalogue.py
test_chaines_promotion.py
test_charge_http_finale.py
test_charge_tls_roles.py
test_cli_persistance.py
test_cli_promotion_sidecar.py
test_cli_serveur.py
test_cli_serveur_tls_roles.py
test_cli_sessions_typed.py
test_coherence_catalogue_diagnostic.py
test_comptes_console.py
test_comptes_magasin.py
… [2274 caractères tronqués]
  ```

- **bash** `{"command": "ls -d tools/*/ 2>/dev/null | head -40", "description": "List tool subdirectories", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/agent-local/
tools/cas_usage/
tools/cerveau/
tools/chantier/
tools/docwatch/
tools/hooks/
tools/interactions/
tools/interfaces/
tools/jeux/
tools/llm/
tools/pensee/
tools/__pycache__/
tools/schemas/
tools/semantique/
tools/structures/
tools/tests/
tools/tokenizer_kimi/
tools/windows/
  ```

- **bash** `{"command": "git status --short tools/interactions/panini_hub.py tools/tests/interactions/test_panini_hub.py reports/rapport-interlingua-panini-hub.md reports/interlingua-panini-hub.json; wc -l tools/interactions/panini_hub.py tools/tests/interactions/test_panini_hub.py 2>&1; head -40 tools/interact … [137 caractères tronqués]`

  ```
?? tools/interactions/panini_hub.py
 1770 tools/interactions/panini_hub.py
wc: tools/tests/interactions/test_panini_hub.py: No such file or directory
 1770 total
#!/usr/bin/env python3
"""panini_hub.py — C5 : Panini-FS/RSN comme plaque tournante sémantique neutre.

Hub au-dessus de [`Socle`](socle.py), **pas un compresseur** : registre/index sémantique
reconstructible, requêtes neutres, transformations (annoter, patcher, promouvoir,
versionner), projections fidèles vers les 6 formats et projection inverse sans perte des
annotations/provenance, export/import via les adaptateurs I12 (fichiers, OntoWave, FUSE).
Aucune logique de format ou de métier n'est réimplémentée ici : les codecs et adaptateurs
existants sont appelés. Refus nommés en enveloppes `drave.panini_hub` (sauf exceptions des
adaptateurs converties en refus nommés).

Usage :
  python3 -m tools.interactions.panini_hub --porte
  python3 -m tools.interactions.panini_hub --mesure reports/interlingua-panini-hub.json
  python3 -m tools.interactions.panini_hub --demo
"""
from __future__ import annotations

import argparse
import copy
import errno
import json
import os
import pathlib
import sys
import tempfile
import time
import 
… [539 caractères tronqués]
  ```

- **bash** `{"command": "grep -n \"class Socle\\|def enregistrer\\|def lire\\|def lister\\|def annoter\\|def patcher\\|def promouvoir\\|def versionner\\|def exporter\\|def importer\\|def retirer\\|def supprimer\" tools/interactions/socle.py | head -40", "description": "Grep Socle API signatures", "workdir": "/h … [47 caractères tronqués]`

  ```
175:class Socle:
295:    def versionner(self, dictionnaire: dict | None = None) -> dict:
347:    def enregistrer(self, texte: Any, langue: str | None = None,
372:    def lire(self, id_: Any) -> dict:
  ```

- **bash** `{"command": "grep -n \"^def \\|^class \" tools/interactions/adaptateur_fichiers.py tools/interactions/formats.py tools/interactions/adaptateur_ontowave.py | head -80", "description": "Grep adaptor and format APIs", "workdir": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet"}`

  ```
tools/interactions/adaptateur_fichiers.py:77:def _sha256_hex(texte: str) -> str:
tools/interactions/adaptateur_fichiers.py:81:def _est_sha_hex(valeur: Any) -> bool:
tools/interactions/adaptateur_fichiers.py:86:def _ecrire_fichier(chemin: pathlib.Path, donnees: bytes) -> int:
tools/interactions/adaptateur_fichiers.py:112:def _json_octets(valeur: Any, code: str) -> bytes:
tools/interactions/adaptateur_fichiers.py:119:def _json_octets_annotation(valeur: Any) -> bytes:
tools/interactions/adaptateur_fichiers.py:130:def _lire_json(chemin: pathlib.Path, code: str) -> Any:
tools/interactions/adaptateur_fichiers.py:137:def _lire_texte(chemin: pathlib.Path, code: str) -> str:
tools/interactions/adaptateur_fichiers.py:144:def _verifier_mode(chemin: pathlib.Path, attendu: int) -> None:
tools/interactions/adaptateur_fichiers.py:158:def exporter(socle: Any, dossier: pathlib.Path | str) -> dict:
tools/interactions/adaptateur_fichiers.py:276:def importer(dossier: pathlib.Path | str) -> dict:
tools/interactions/adaptateur_fichiers.py:430:def mesurer() -> dict:
tools/interactions/adaptateur_fichiers.py:470:def main(argv: list[str] | None = None) -> int:
tools/interactions/formats.py:45:def valide_do
… [2349 caractères tronqués]
  ```

