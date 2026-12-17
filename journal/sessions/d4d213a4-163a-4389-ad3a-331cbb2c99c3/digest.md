# Session DSH — relecture

- identifiant : `d4d213a4-163a-4389-ad3a-331cbb2c99c3`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:23:18
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **I-7 — parcours intégral des 6 chantiers Interlingua**, **écris vite (≤15 min), pas de longue exploration**. Tu écris UNIQUEMENT ces NOUVEAUX fichiers : `tools/interactions/parcours_interlingua.py`, `tools/tests/interactions/test_parcours_interlingua.py`, `reports/rapport-interlingua-parcours.md`, `reports/interlingua-parcours.json`. Ne modifie aucun fichier existant ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Modules existants à intégrer (lis seulement signatures/docstrings via grep + sed court) : `tools/interactions/interlingua.py` (C1 : `creer_objet`, `valider_objet`, `projeter_rsn`, `deprojet_rsn`, `equivalents`, `ajouter_annotation`, `vers_socle`, `depuis_socle`), `corpus_interlingua.py` (C3 : `corpus_semantique`, `corpus_actions`, `traces_interaction`), `contrats_modules.py` (C2 : `registre_modules`, `conformite`, `vers_objet_neutre`/`depuis_objet_neutre`, `verifier_contrat`), `modele_interlingua.py` (C4 : `EncodeurSemantique`, `InterpreteurAction`, `PolitiqueInteraction`, `projeter`/`decoder`, `mesurer`), `panini_hub.py` (C5 : `construire_index`, `verifier_index`, `requeter`, `annoter`, `projeter`, `exporter_importer`, `vue_neutre`), `boucle_verification.py` (C6 : `BoucleVerification`, `ProposeurNeuralFactice`, `rejouer`/`verifier_rejeu`), `socle.py` (`Socle`), `formats.py`.
Livre un module compact (~200-350 lignes) `parcours_integral()` / `mesurer()` / CLI `--mesure` :
- Scénario de bout en bout : crée ≥2 objets neutres typés (C1) avec annotations multiples ; les projette dans les 6 formats (contrat C2 + `formats`) et vérifie fidélité/invariance ; entraîne/évalue ou charge un petit encodeur C4 (1 seed rapide) sur corpus C3 et vérifie prédiction/refus ; introduis un socle avec ces objets + annotations, vérifie index/requête/projection/export-import exact/OntoWave (C5) ; prends une action canonique neutre (3 surfaces), passe par proposition→qualification→exécution→audit→rejeu (C6) et vérifie que le résultat/audit/rejeu sont identiques ; vérifie qu'aucune proposition non qualifiée/altérée ne s'exécute.
- Contrôles négatifs intégrés : format inconnu, annotation invalide, action hors domaine/params invalides, objet altéré/index corrompu, proposition modifiée, export/import altéré, rejeu altéré ; refus nommés attendus, aucune exception non gérée.
- `mesurer()` JSON strict sans NaN : étapes, nb objets/surfaces/actions/refus, fidélités, déterminisme (2 runs identiques), temps ; tests rapides (<12 s) vérifiant le parcours complet, déterminisme et refus.
- Rapport/JSON courts : dispositif, chiffres, contrôles négatifs, limites (corpus jouet, pas de torch/B13-T15, décodeur symbolique), ce qui pourrait être faux.
Lance `python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v`. Compte rendu ≤7 lignes : API, étapes/chiffres, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Inspection rapide des signatures des modules Interlingua existants.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git branch --show-current && ls tools/interactions/ | head -50 && ls reports/ | head -20", "description": "Check branch and list interaction modules"}`

  ```
s/v7
actions.py
adaptateur_fichiers.py
adaptateur_fuse.py
adaptateur_ontowave.py
boucle_verification.py
capacites.json
commun.py
contrats_modules.py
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
modele_interlingua.py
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
[stderr]
ls: write error: Broken pipe
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && for f in interlingua corpus_interlingua contrats_modules modele_interlingua panini_hub boucle_verification socle formats; do echo \"=== $f ===\"; grep -nE '^(class |def |    def |[A-Z_]+ *=)' tools/interactions/$f.py 2>/dev/null | he … [55 caractères tronqués]`

  ```
=== interlingua ===
22:SCHEMA = "drave.interlingua.objet"
23:SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
24:VERSION_DICTIONNAIRE = 1
26:TYPES_SEMANTIQUES = (
29:ROLES_ANNOTATION = (
34:CLES_OBJET = frozenset({
38:CLES_ANNOTATION = frozenset({"role", "valeur", "source", "confiance"})
39:CLES_PROVENANCE = frozenset({"source", "date"})
40:CLES_DICTIONNAIRE = frozenset({"schema", "version", "types", "roles"})
41:CLES_SOCLE = frozenset({
45:CLES_RSB = frozenset({"type", "codec", "unites", "patchs"})
46:CLES_PATCH = frozenset({"position", "ecart", "raison", "contenu"})
47:CLES_PAYLOAD = frozenset({
53:def dictionnaire_interlingua() -> dict:
63:def _texte(valeur: Any, code: str, message: str) -> str:
73:def _valeur_neutre(valeur: Any, chemin: str = "corps", code: str = "CORPS_INVALIDE") -> Any:
99:def _canon_json(valeur: Any) -> str:
107:def _valide_dictionnaire(dico: Any) -> dict:
138:def _valide_provenance(prov: Any) -> dict:
150:def _valide_annotation(annotation: Any, dico: dict) -> dict:
176:def _cle_annotation(a: dict) -> tuple:
180:def _valide_annotations(annotations: Any, dico: dict) -> list[dict]:
205:def _charge_semantique(obj: dict) -> dict:
215:def _sha_semantique(obj: dict) 
… [15942 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des fonctions clés à intégrer.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '250,470p' tools/interactions/interlingua.py", "description": "Read interlingua key functions"}`

  ```
def creer_objet(type_semantique: str, corps: Any, annotations: Any = (),
                provenance: Any = None, dictionnaire: Any = None,
                version: int = 1) -> dict:
    """Crée un objet interlingua canonique avec id/sha256 calculés."""
    return _construire(type_semantique, corps, annotations, provenance,
                       dictionnaire, version)


def valider_objet(obj: Any) -> dict:
    """Valide un objet et rend sa copie canonique ; refuse tout écart nommément."""
    if not isinstance(obj, dict) or set(obj) != CLES_OBJET:
        raise Refus("INTERLINGUA_INVALIDE", "objet : clés fermées attendues")
    if obj.get("schema") != SCHEMA:
        raise Refus("INTERLINGUA_INVALIDE", "objet : schema inconnu")
    dico = _valide_dictionnaire(obj.get("dictionnaire"))
    type_semantique = obj.get("type_semantique")
    if (not isinstance(type_semantique, str)
            or type_semantique not in TYPES_SEMANTIQUES
            or type_semantique not in dico["types"]):
        raise Refus("TYPE_INCONNU", f"type sémantique inconnu : {type_semantique!r}")
    version = obj.get("version")
    if not isinstance(version, int) or isinstance(version, bool) or version < 1:
 
… [8740 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '270,400p' tools/interactions/contrats_modules.py && sed -n '500,570p' tools/interactions/contrats_modules.py", "description": "Read contrats_modules registre and neutral conversion"}`

  ```
]
    return tuple({"de": d, "acte": a, "vers": v} for d, a, cibles in aretes for v in cibles)


def registre_modules() -> dict:
    """Construit le registre fermé : 6 surfaces, 12 actions / 3 capacités, 1 interaction."""
    surfaces = []
    for f in F.charger_registre()["formats"]:
        fid = f["id"]

        def _decoder(texte: str, fid: str = fid) -> dict:
            return F.lire(texte, fid)

        def _encoder(corps: dict, fid: str = fid) -> dict:
            return F.rendre(corps, fid)

        surfaces.append(ModuleSurface(
            id=fid, domaine="document", schema=dict(SCHEMA_DOCUMENT),
            version=f["version"], decoder=_decoder, encoder=_encoder,
            refus=tuple(f["refus"])))
    actions = []
    for i, act in enumerate(A._actions_mesure()):
        cap = A.resoudre_capacite(act["verbe"], act["cible"], act["domaine"])
        actions.append(ModuleAction(
            id=f"action-{i:02d}:{cap['id']}", capacite=cap["id"],
            action=dict(act), domaine=cap["domaine"], params=dict(cap["parametres"]),
            preconditions=tuple(cap["preconditions"]),
            postconditions=tuple(cap["effets"]),
            permissions=tuple(cap["perm
… [6361 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '99,145p' tools/interactions/corpus_interlingua.py && sed -n '219,255p' tools/interactions/corpus_interlingua.py && sed -n '357,380p' tools/interactions/corpus_interlingua.py", "description": "Read corpus functions"}`

  ```
def corpus_semantique(n: int = 60, seed: int = 0) -> dict:
    """Corpus sémantique : n documents × 6 formats, bruités, étiquetés, 5 folds."""
    docs = CI.documents_formats_robustes(n)
    folds = _folds_par_seed(docs, seed)
    rng = random.Random(seed * 7919 + 13)
    formats = F.formats_ids()
    documents = []
    octets_total = 0
    for i, d in enumerate(docs):
        corps = CI._corps(d)
        bruite = _bruiter_corps(corps, rng)
        surfaces: dict[str, str] = {}
        for fid in formats:
            r = F.rendre(bruite, fid, langue="fr")
            if not r["ok"]:
                raise RuntimeError(f"rendu impossible {fid} doc {i} : {r.get('refus')}")
            surfaces[fid] = r["surface"]
            octets_total += len(r["surface"].encode("utf-8"))
        documents.append({
            "id": f"doc-{i:03d}",
            "classe": d["_classe"],
            "label": {"type": "document", "classe": d["_classe"]},
            "fold": folds[i],
            "bruit": True,
            "corps": bruite,
            "surfaces": surfaces,
        })
    return {
        "schema": "drave.corpus.interlingua.semantique",
        "version": 1,
        "n_docs": len(documents
… [3607 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '199,315p' tools/interactions/modele_interlingua.py && sed -n '450,530p' tools/interactions/modele_interlingua.py", "description": "Read modele_interlingua key parts"}`

  ```
class EncodeurSemantique:
    def __init__(self, classes: tuple[str, ...] = CLASSES, seed: int = 0,
                 seuil_abstention: float = SEUIL_ABSTENTION,
                 couverture_min: float = COUVERTURE_MIN) -> None:
        self.classes = list(classes)
        self.seuil_abstention = float(seuil_abstention)
        self.couverture_min = float(couverture_min)
        self.modele = ModeleLineaire(len(self.classes), seed=seed)

    def fit(self, features: list[dict[str, int]], labels: list[str],
            dev_features: list[dict[str, int]] | None = None,
            dev_labels: list[str] | None = None) -> "EncodeurSemantique":
        self.modele.fit(features, labels, dev_features, dev_labels)
        return self

    def predire_features(self, features: dict[str, int]) -> dict:
        return _predire_abstention(self.modele, self.classes, features,
                                   self.seuil_abstention, self.couverture_min)

    def encode(self, surface: str, format_id: str | None = None) -> dict:
        self.modele._exige()
        features = features_surface(surface, format_id)
        return self.predire_features(features)


# --------------------------------------
… [7557 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '175,220p' tools/interactions/socle.py && sed -n '340,380p' tools/interactions/socle.py && sed -n '111,170p' tools/interactions/panini_hub.py && sed -n '242,280p' tools/interactions/panini_hub.py", "description": "Read socle a … [25 caractères tronqués]`

  ```
class Socle:
    """Registre d'objets neutres + dictionnaire versionné + patchs (en mémoire ou fichier).

    Persistance JSONL (une ligne = un objet JSON, `id = sha256 du corps`) : l'ajout se fait
    sous verrou inter-processus `fcntl.flock` exclusif, après relecture du fichier sous le
    même verrou pour dédupliquer ; la ligne complète est écrite en un seul `os.write` (mode
    `0600`), suivie d'un `os.fsync` avant retour. En cas d'échec d'écriture, le fichier est
    tronqué à sa taille antérieure pour ne jamais laisser de ligne partielle. Une ligne
    illisible ou corrompue (JSON invalide, objet sans id, UTF-8 invalide) donne un **refus
    nommé** `SOCLE_CORROMPU` (jamais d'ignorance silencieuse) ; un échec d'E/S d'écriture donne
    `SOCLE_ECRITURE`. La lecture initiale se fait sous verrou partagé.
    """

    def __init__(self, dictionnaire: dict | None = None,
                 chemin: pathlib.Path | str | None = None) -> None:
        self.dictionnaire = valide_dictionnaire(copy.deepcopy(
            dictionnaire if dictionnaire is not None else charger_dictionnaire()))
        self.version = version_dictionnaire(self.dictionnaire)
        self.chemin = pathlib.Path(che
… [7915 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '347,375p' tools/interactions/panini_hub.py && sed -n '501,620p' tools/interactions/panini_hub.py", "description": "Read panini annoter/projeter/exporter"}`

  ```
def annoter(socle: Any, id_: Any, annotation: Any) -> dict:
    """Ajoute une annotation hors empreinte sans toucher corps/id/sha/provenance."""
    socle = _valide_socle(socle)
    orig = _objectif(socle, id_)
    ajouts = _normalise_ajouts(annotation, "panini_hub.annoter")
    obj = copy.deepcopy(orig)
    ann = copy.deepcopy(obj.get("annotation") or {})
    recs = copy.deepcopy(_records(ann))
    existants = {canon_json(r) for r in recs}
    for a in ajouts:
        if canon_json(a) not in existants:
            recs.append(a)
            existants.add(canon_json(a))
    ann["annotations"] = recs
    obj["annotation"] = ann
    if obj.get("sha256") != orig.get("sha256") or obj.get("id") != orig.get("id"):
        raise _refus("HASH_INVALIDE", "annoter ne doit pas changer id/sha")
    _valide_objet(obj, socle)
    _poser(socle, obj)
    return _env(True, operation="annoter", id=obj["id"], version=obj.get("version", 1),
                version_dictionnaire=socle.version, objet=copy.deepcopy(obj))


def patcher(socle: Any, id_: Any, patch: Any) -> dict:
    """Patch de métadonnées (annotations/provenance) tracé, sans changer id/sha."""
    socle = _valide_socle(socle)
    orig = _o
… [5026 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '152,320p' tools/interactions/boucle_verification.py && sed -n '319,420p' tools/interactions/boucle_verification.py", "description": "Read boucle_verification proposer/qualifier"}`

  ```
class BoucleVerification:
    """Boucle de vérification : proposition typée, qualification scellée, exécution auditée."""

    def __init__(self, domaines_autorises: set[str] | list[str] | None = None,
                 seuil_confiance: float = 0.5,
                 executeur: E.Executeur | None = None) -> None:
        if domaines_autorises is None:
            self._domaines = {c["domaine"] for c in A.charger_capacites()}
        else:
            self._domaines = set(domaines_autorises)
        self.seuil_confiance = float(seuil_confiance)
        self._executeur = executeur if executeur is not None else E.Executeur()
        self._journal: list[dict] = []
        self._seq = 0
        self._qualifications: dict[str, dict] = {}

    def _enregistrer(self, type_: str, rejeu: dict, resultat: dict) -> None:
        self._seq += 1
        self._journal.append({"seq": self._seq, "type": type_,
                              "rejeu": _json_safe(rejeu),
                              "resultat": _json_safe(resultat)})

    # ------------------------------------------------------------------ proposer
    def proposer(self, surface: str, format_id: str, domaine: str | None = None) -> dict:

… [14102 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '520,740p' tools/interactions/boucle_verification.py && sed -n '744,900p' tools/interactions/boucle_verification.py", "description": "Read boucle_verification executer/replay/parcours"}`

  ```
def executer(self, proposition_qualifiee: Any, etat: dict | None = None,
                 contexte: dict | None = None, session: Any = None) -> dict:
        """Exécute une proposition qualifiée via Executeur ; barrière de qualification."""
        if session is not None:
            if isinstance(session, dict):
                if etat is None and isinstance(session.get("etat"), dict):
                    etat = session["etat"]
                if contexte is None:
                    contexte = {k: v for k, v in session.items()
                                if k in ("permissions", "confirmation", "client", "budget")}
            elif contexte is not None and isinstance(contexte, dict):
                contexte = dict(contexte)
                contexte.setdefault("session", str(type(session).__name__))
        etat = copy.deepcopy(etat) if isinstance(etat, dict) else {}
        if contexte is None:
            contexte = {}
        rejeu_exec = {"op": "executer", "proposition_qualifiee": proposition_qualifiee,
                      "etat": etat, "contexte": _sanitize_contexte(contexte)}

        def refuser(code: str, message: str, capacite: str | None = None) -> dict:
          
… [18871 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification des formats d'objets et méthodes du Socle.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,60p' tools/interactions/interlingua.py && sed -n '138,205p' tools/interactions/interlingua.py && sed -n '405,500p' tools/interactions/interlingua.py", "description": "Read interlingua constants, annotation, socle conversion … [2 caractères tronqués]`

  ```
"""interlingua.py — modèle interlingua neutre typé (C1b).

Un objet interlingua (`drave.interlingua.objet` v1) porte un **type sémantique** fermé,
un **corps neutre** (JSON restreint, flottants finis admis, NaN/Inf interdits), des
**annotations multiples** typées, une provenance, une version sémantique et une
référence de dictionnaire (`drave.dictionnaire_ig` v1). Aucun flottant non fini, aucune
réparation silencieuse : toute entorse donne un `Refus` nommé de `tools.interactions.commun`.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any

from tools.interactions.commun import (
    Refus,
    empreinte as empreinte_socle,
    valide_annotation as valide_annotation_socle,
)

SCHEMA = "drave.interlingua.objet"
SCHEMA_DICTIONNAIRE = "drave.dictionnaire_ig"
VERSION_DICTIONNAIRE = 1

TYPES_SEMANTIQUES = (
    "document", "requete", "action", "etape_interaction", "annotation", "etiquette",
)
ROLES_ANNOTATION = (
    "titre", "classe", "intention", "capacite", "parametre",
    "action", "etat", "note", "provenance",
)

CLES_OBJET = frozenset({
    "schema", "version", "id", "sha256", "type_semantique", "corps",
    "annotations", "provena
… [8335 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '60,112p' tools/interactions/panini_hub.py && sed -n '305,340p' tools/interactions/socle.py && sed -n '370,410p' tools/interactions/socle.py && sed -n '40,80p' tools/interactions/adaptateur_fichiers.py 2>/dev/null", "descripti … [55 caractères tronqués]`

  ```
raise _refus("INDEX_INVALIDE", "Socle attendu")
    try:
        valide_dictionnaire(copy.deepcopy(socle.dictionnaire))
    except Refus as exc:
        raise _refus("INDEX_INVALIDE", exc.message) from exc
    return socle


def _objets(socle: Socle) -> dict[str, dict]:
    return {o["id"]: o for o in socle.objets()}


def _valide_objet(obj: Any, socle: Socle) -> dict:
    if not isinstance(obj, dict) or obj.get("schema") != "drave.objet":
        raise _refus("OBJET_INVALIDE", "objet invalide")
    d = socle.decoder(obj)
    if not isinstance(d, dict) or not d.get("ok"):
        ref = (d.get("refus") or {}) if isinstance(d, dict) else {}
        raise _refus(ref.get("code", "OBJET_INVALIDE"), ref.get("message", "objet invalide"))
    corps = obj.get("corps")
    if not isinstance(corps, dict):
        raise _refus("OBJET_INVALIDE", "corps invalide")
    sha = empreinte(corps)
    if obj.get("sha256") != sha or obj.get("id") != "sha256:" + sha:
        raise _refus("HASH_INVALIDE", "sha256/id incohérents")
    return obj


def _records(annotation: Any) -> list[dict]:
    if not isinstance(annotation, dict):
        return []
    recs = annotation.get("annotations")
    if not isins
… [5998 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -n \"def vers_objet_neutre\\|def depuis_objet_neutre\\|def verifier_contrat\\|def valider_module\\|def conformite\" tools/interactions/contrats_modules.py && sed -n '201,215p' tools/interactions/contrats_modules.py && sed -n '38 … [457 caractères tronqués]`

  ```
125:def valider_module(module: Any, genre: str | None = None) -> dict:
201:def verifier_contrat(module: Any, genre: str | None = None,
312:def vers_objet_neutre(surface: ModuleSurface, texte: str, type_semantique: str = "document",
325:def depuis_objet_neutre(surface: ModuleSurface, corps_rsn: dict) -> str:
380:def conformite() -> dict:
def verifier_contrat(module: Any, genre: str | None = None,
                     id_attendu: str | None = None) -> dict:
    """Vérifie un module ; refuse si son id ne correspond pas à `id_attendu`."""
    res = valider_module(module, genre)
    if id_attendu is not None and res["id"] != id_attendu:
        raise Refus("CONTRAT_INVALIDE",
                    f"id attendu {id_attendu!r}, reçu {res['id']!r}")
    return res


def valider_registre(registre: Any) -> dict:
    """Valide le registre fermé des modules : doublons et incohérences refusés."""
    if not isinstance(registre, dict) or set(registre) != {
            "schema", "version", "surfaces", "actions", "capacites", "interaction"}:
        raise Refus("MODULE_INVALIDE", "registre : clés fermées attendues")
def conformite() -> dict:
    """Vérifie contrats, allers-retours, actions multi-sur
… [6923 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Recherche de l'usage existant de panini_hub et des formats.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rn \"panini_hub\\|construire_index\" tools/tests/ | head -20; python3 -c \"\nimport sys; sys.path.insert(0,'.')\nfrom tools.interactions import formats as F\nprint(F.formats_ids())\n\"", "description": "Find panini_hub tests an … [14 caractères tronqués]`

  ```
tools/tests/interactions/test_panini_hub.py:1:"""Tests de tools.interactions.panini_hub (C5b) — rapides, sans FUSE."""
tools/tests/interactions/test_panini_hub.py:10:from tools.interactions import panini_hub as H
tools/tests/interactions/test_panini_hub.py:38:        i1 = H.construire_index(s)
tools/tests/interactions/test_panini_hub.py:39:        i2 = H.construire_index(s)
tools/tests/interactions/test_panini_hub.py:58:            i3 = H.construire_index(s2)
tools/tests/interactions/test_panini_hub.py:61:            self.assertEqual(H.construire_index(s3), i1)
tools/tests/interactions/test_panini_hub.py:70:        idx = H.construire_index(s)
tools/tests/interactions/test_panini_hub.py:97:            H.construire_index(s)
tools/tests/interactions/test_panini_hub.py:140:        idx = H.construire_index(s)
tools/tests/interactions/test_panini_hub.py:297:        idx = H.construire_index(s)
['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
[stderr]
grep: tools/tests/interactions/__pycache__/test_panini_hub.cpython-313.pyc: binary file matches
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && grep -rln \"panini_hub\" tools/ | head; grep -rn \"Socle(\" tools/interactions/panini_hub.py tools/tests/interactions/ 2>/dev/null | head -20; sed -n '313,347p' tools/interactions/panini_hub.py; sed -n '430,505p' tools/interactions/c … [91 caractères tronqués]`

  ```
tools/tests/interactions/__pycache__/test_panini_hub.cpython-313.pyc
tools/tests/interactions/test_panini_hub.py
tools/interactions/__pycache__/panini_hub.cpython-313.pyc
tools/interactions/panini_hub.py
tools/interactions/panini_hub.py:432:    encodeur = Socle(dictionnaire=copy.deepcopy(dico_apres))
tools/tests/interactions/test_socle.py:18:class TestSocle(unittest.TestCase):
tools/tests/interactions/test_socle.py:20:        self.socle = S.Socle()
tools/tests/interactions/test_promotion.py:55:        socle2 = Socle(d_apres)
tools/tests/interactions/test_schemas_json.py:85:        soc = SOC.Socle()
tools/tests/interactions/test_validation_schemas.py:77:        r = S.Socle().enregistrer("Le chat dort.", langue="fr")
tools/tests/interactions/test_integration_bout_en_bout.py:72:        soc = SOC.Socle()
tools/tests/interactions/test_integration_bout_en_bout.py:84:        soc2 = SOC.Socle(r["dictionnaire"])
tools/tests/interactions/test_socle_persistance.py:41:        s1 = S.Socle(chemin=self.chemin)
tools/tests/interactions/test_socle_persistance.py:47:        # nouveau Socle(chemin) : les objets, lire, decoder et candidats sont exacts
tools/tests/interactions/test_socle_persistance.p
… [5596 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture du test panini_hub pour le motif de socle.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '1,75p' tools/tests/interactions/test_panini_hub.py && sed -n '75,160p' tools/tests/interactions/test_panini_hub.py", "description": "Read panini_hub test setup"}`

  ```
"""Tests de tools.interactions.panini_hub (C5b) — rapides, sans FUSE."""
import copy
import json
import pathlib
import tempfile
import time
import unittest

from tools.interactions import formats as F
from tools.interactions import panini_hub as H
from tools.interactions.commun import Refus
from tools.interactions.socle import Socle

TEXTES = ["Le chat dort.", "Le chien mange la souris.", "Le dragon dort.",
          "Le chat mange la souris."]


def _id_de(s, texte):
    for o in s.objets():
        if s.decoder(o)["texte"] == texte:
            return o["id"]
    raise AssertionError(texte)


def _socle():
    s = Socle()
    for t in TEXTES:
        r = s.enregistrer(t, langue="fr")
        assert r["ok"], r
    return s


class TestPaniniHub(unittest.TestCase):
    def test_index_deterministe_et_reconstruit(self):
        s = _socle()
        ids = [o["id"] for o in s.objets()]
        H.annoter(s, ids[0], {"role": "theme", "valeur": "chat"})
        i1 = H.construire_index(s)
        i2 = H.construire_index(s)
        self.assertEqual(i1, i2)
        self.assertEqual(i1["schema"], "drave.panini.index")
        self.assertEqual(i1["version"], 1)
        self.assertEqual(set(i1)
… [5515 caractères tronqués]
  ```

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '120,165p' tools/interactions/modele_interlingua.py && sed -n '320,410p' tools/interactions/modele_interlingua.py && sed -n '399,458p' tools/interactions/corpus_interlingua.py && sed -n '300,360p' tools/interactions/boucle_ver … [188 caractères tronqués]`

  ```
m[j] = 0.9 * m[j] + 0.1 * g
                v[j] = 0.999 * v[j] + 0.001 * (g * g)
                mh = m[j] / (1.0 - 0.9 ** ep)
                vh = v[j] / (1.0 - 0.999 ** ep)
                p -= self.lr * mh / (np.sqrt(vh) + 1e-8)
            self.epochs_effectifs = ep
            if Xd is not None and yd is not None:
                Pd = self._softmax(Xd @ params[0] + params[1])
                perte = float(-np.mean(np.log(np.maximum(Pd[np.arange(len(yd)), yd], 1e-12))))
                if perte < meilleure_perte - 1e-6:
                    meilleure_perte = perte
                    sans_amelioration = 0
                    meilleur = [p.copy() for p in params]
                else:
                    sans_amelioration += 1
                    if sans_amelioration >= self.patience:
                        break
        if meilleur is not None:
            params = meilleur
        self.W, self.b = params[0], params[1]
        return self

    def _exige(self) -> None:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "modèle numpy non entraîné")

    def proba(self, features: list[dict[str, int]]) -> np.ndarray:
        self._exige()
        return se
… [8200 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Test rapide des API clés avant écriture du module.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '165,199p' tools/interactions/modele_interlingua.py && sed -n '40,70p' tools/interactions/commun.py && python3 - <<'EOF'\nimport sys, copy, tempfile, json\nsys.path.insert(0,'.')\nfrom tools.interactions import interlingua as  … [2823 caractères tronqués]`

  ```
def _predire_abstention(modele: ModeleLineaire, classes: list[str],
                        features: dict[str, int], seuil: float,
                        couverture_min: float) -> dict:
    """Prédit avec refus hors domaine (couverture) et seuil d'abstention (confiance)."""
    modele._exige()
    cov = _couverture(features, set(modele.vocab))
    if cov < couverture_min:
        raise Refus("HORS_DOMAINE",
                    f"couverture vocabulaire {cov:.3f} < {couverture_min:.3f}")
    p = modele.proba([features])[0]
    i = int(np.argmax(p))
    conf = float(p[i])
    if conf < seuil:
        raise Refus("HORS_DOMAINE", f"confiance {conf:.3f} < seuil {seuil:.3f} (abstention)")
    return {"classe": classes[i], "confiance": round(conf, 4),
            "couverture": round(cov, 4)}


# --------------------------------------------------------------------------- 1. encodeur

def features_neutres(corps: dict) -> dict[str, int]:
    """Sac de mots du corps neutre seul : aucune méta-format, aucun label."""
    return features_texte(aplatir(corps))


def features_surface(surface: str, format_id: str | None = None) -> dict[str, int]:
    """Lit la surface via formats.lire puis extrait
… [1717 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Diagnostic du décodage Socle sur objet interlingua.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '408,480p' tools/interactions/socle.py && python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.interactions import interlingua as IL\nfrom tools.interactions.socle import Socle\no1 = IL.creer_objet(\"document\", { … [326 caractères tronqués]`

  ```
def decoder(self, objet_ou_id: Any, dictionnaire: dict | None = None) -> dict:
        try:
            if isinstance(objet_ou_id, str):
                obj = self._objets.get(objet_ou_id)
                if obj is None:
                    raise Refus("OBJET_INCONNU", f"objet inconnu : {objet_ou_id!r}")
            elif isinstance(objet_ou_id, dict):
                obj = objet_ou_id
            else:
                raise Refus("OBJET_INCONNU", "objet ou id attendu")
            obj = self._valide_objet(obj)
            if dictionnaire is None:
                dico, version = self.dictionnaire, self.version
            else:
                dico = valide_dictionnaire(copy.deepcopy(dictionnaire))
                version = version_dictionnaire(dico)
            dref = obj["dictionnaire"]
            if dref["nom"] != dico["nom"] or dref["version"] != version:
                raise Refus("VERSION_DICTIONNAIRE",
                            f"objet décodé avec {dref['nom']}@{dref['version'][:12]} ; "
                            f"fourni {dico['nom']}@{version[:12]}")
            structures = dico["noyau"]["structures"]
            contenus = dico["nipada"]["contenus"]
            corp
… [3479 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification de l'annotation panini et du motif Socle.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && sed -n '281,313p' tools/interactions/panini_hub.py && python3 - <<'EOF'\nimport sys, tempfile\nsys.path.insert(0,'.')\nfrom tools.interactions import interlingua as IL, formats as F, panini_hub as H, contrats_modules as CM, corpus_in … [1818 caractères tronqués]`

  ```
def _normalise_ajouts(annotation: Any, source: str | None = None) -> list[dict]:
    if isinstance(annotation, str):
        bruts = [annotation]
    elif isinstance(annotation, dict):
        bruts = [annotation]
    elif isinstance(annotation, list) and annotation:
        bruts = annotation
    else:
        raise _refus("ANNOTATION_INVALIDE", "annotation : rôle, objet ou liste attendue")
    out = []
    for b in bruts:
        if isinstance(b, str):
            if not b:
                raise _refus("ANNOTATION_INVALIDE", "rôle vide")
            rec = {"role": b, "valeur": None, "source": source or "panini_hub"}
        elif isinstance(b, dict):
            if set(b) - {"role", "valeur", "source"}:
                raise _refus("ANNOTATION_INVALIDE", "annotation : clés fermées attendues")
            role = b.get("role")
            if not isinstance(role, str) or not role:
                raise _refus("ANNOTATION_INVALIDE", "role non vide attendu")
            if not _json_ok(b):
                raise _refus("ANNOTATION_INVALIDE", "annotation non JSON")
            rec = {"role": role, "valeur": copy.deepcopy(b.get("valeur")),
                   "source": b.get("source") if i
… [843 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Nouvel essai sans le champ confiance dans panini.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, tempfile, time\nsys.path.insert(0,'.')\nfrom tools.interactions import interlingua as IL, formats as F, panini_hub as H, contrats_modules as CM, corpus_interlingua as C, modele_interlingua as M, boucle_ … [1990 caractères tronqués]`

  ```
annot True
idx True 1
proj True
exp True
vue True
panini t 0.01
surfaces ['console-texte', 'html', 'json-rsn', 'markdown', 'xml', 'csv']
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 18, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interlingua.py", line 101, in corpus_semantique
    docs = CI.documents_formats_robustes(n)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/corpus_interactions.py", line 86, in documents_formats_robustes
    raise ValueError("n doit être un multiple de 3 classes × 5 folds (ex. 60)")
ValueError: n doit être un multiple de 3 classes × 5 folds (ex. 60)
[exit code: 1]
  ```

### 🤖 Assistant

⏵ Test du corpus n=15 et mesure du temps.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, time\nsys.path.insert(0,'.')\nfrom tools.interactions import contrats_modules as CM, corpus_interlingua as C, modele_interlingua as M, boucle_verification as B\nt0=time.perf_counter()\ncs = C.corpus_sem … [1240 caractères tronqués]`

  ```
corpus t 0.004
pred {'classe': 'classe-a', 'confiance': 0.9864, 'couverture': 1.0} classe-a
refus Refus HORS_DOMAINE
model t 0.036
commande-console False None
requete-http False None
evenement-ui False None
audit 9 True t 0.01
conformite True 0.037
  ```

### 🤖 Assistant

⏵ Test de l'exécution C6 avec état et contexte.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys\nsys.path.insert(0,'.')\nfrom tools.interactions import boucle_verification as B\nact = B.A._actions_mesure()[0]\netat = B._etat_pour(act); ctx = B._contexte_pour(act)\nb = B.BoucleVerification()\nfor fi … [851 caractères tronqués]`

  ```
commande-console True c68c8a442af0 True True None af1ef0e1fdc3e5ed9dc6f7ab77b40af14626a18f7111f6c6941ca837a7852239
requete-http True c68c8a442af0 True True None af1ef0e1fdc3e5ed9dc6f7ab77b40af14626a18f7111f6c6941ca837a7852239
evenement-ui True c68c8a442af0 True True None af1ef0e1fdc3e5ed9dc6f7ab77b40af14626a18f7111f6c6941ca837a7852239
audit 9 True
alt detect True
nonqual False {'code': 'NON_QUALIFIEE', 'message': 'proposition non qualifiée : refus par défaut'}
  ```

### 🤖 Assistant

⏵ Test du refus d'import altéré et du rejeu de traces.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, tempfile, pathlib, time\nsys.path.insert(0,'.')\nfrom tools.interactions import adaptateur_fichiers as AF, corpus_interlingua as C\nfrom tools.interactions.socle import Socle\nfrom tools.interactions.co … [909 caractères tronqués]`

  ```
exp fichiers 6
corps [PosixPath('/tmp/tmp9sux5jmg/objets/0ec1054ed6c8aeee50062b04ba87c7564f7fca0ddfd8353d83d298d5c7b74390/corps.json')]
refus ADAPTATEUR_ILLISIBLE corps.json illisible : Expecting property name enclosed in d
traces t 0.004 True True
actions 12 36 {'action_inconnue': True, 'parametre_manquant': True, 'parametre_inconnu': True, 'parametre_enum_invalide': True, 'parametre_type_invalide': True, 'format_inconnu': True, 'json_illisible': True, 'cible_invalide': True, 'surface_alteree': True}
AF fns ['Any', 'CLES_ENTREE', 'CLES_INDEX', 'CLES_OBJET', 'FICHIERS_OBJET', 'RACINE', 'Refus', 'SCHEMA', 'SCHEMA_INDEX', 'Socle', 'TEXTES_MESURE', 'VERSION', 'annotations', 'argparse', 'canon_json', 'empreinte', 'exporter', 'hashlib', 'importer', 'json', 'main', 'mesurer', 'os', 'pathlib', 'relire', 'stat', 'sys', 'tempfile', 'time', 'valide_annotation', 'valide_corps', 'valide_dictionnaire', 'version_dictionnaire']
  ```

### 🤖 Assistant

⏵ Vérification rapide de l'InterpréteurAction et de la PolitiqueInteraction.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 - <<'EOF'\nimport sys, time\nsys.path.insert(0,'.')\nfrom tools.interactions import corpus_interlingua as C, modele_interlingua as M\nt=time.perf_counter()\nca=C.corpus_actions(); ex=ca[\"exemples\"]\ntr=[e for e in ex if e[\ … [729 caractères tronqués]`

  ```
ia {'capacite': 'morpion.jouer', 'confiance': 0.9925, 'couverture': 1.0} morpion.jouer
trace0 {'type': 'demande', 'surface': 'jouer case:0', 'format': 'commande-console'}
pol {'acte': 'execution', 'confiance': 0.952, 'couverture': 1.0} execution
t 0.044
  ```

### 🤖 Assistant

⏵ Écriture du module compact parcours_interlingua.py.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py", "content": "\"\"\"parcours_interlingua.py — I-7 : parcours intégral des 6 chantiers Interlingua.\n\nEnchaîne C1 (objets neutres typés + annotations multiples), C2 (contrat des 6 surfaces),\nC3 … [18416 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Test d'exécution du module et du CLI --mesure.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/interactions/parcours_interlingua.py --mesure | python3 -m json.tool | head -80", "description": "Run module CLI and inspect JSON"}`

  ```
{
    "chiffres": {
        "nb_actions_corpus": 12,
        "nb_actions_executees": 3,
        "nb_annotations": 5,
        "nb_docs_corpus": 15,
        "nb_evenements_audit": 9,
        "nb_exemples_encodeur": 90,
        "nb_formats": 6,
        "nb_noeuds_ontowave": 74,
        "nb_objets": 2,
        "nb_objets_socle": 2,
        "nb_projections_c2": 12,
        "nb_refus_attendus": 13,
        "nb_refus_obtenus": 13,
        "nb_surfaces_action": 3,
        "nb_surfaces_action_corpus": 36,
        "nb_traces": 5
    },
    "controles_negatifs": [
        {
            "attendu": "HORS_DOMAINE",
            "nom": "encodeur_hors_domaine",
            "obtenu": "HORS_DOMAINE",
            "refuse": true
        },
        {
            "attendu": "FORMAT_INCONNU",
            "nom": "format_inconnu",
            "obtenu": "FORMAT_INCONNU",
            "refuse": true
        },
        {
            "attendu": "ANNOTATION_INVALIDE",
            "nom": "annotation_invalide",
            "obtenu": "ANNOTATION_INVALIDE",
            "refuse": true
        },
        {
            "attendu": "ANNOTATION_CONFLIT",
            "nom": "annotation_conflit",
            "obtenu": "ANNOT
… [1088 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Vérification du verdict global et du temps.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && python3 tools/interactions/parcours_interlingua.py --mesure | python3 -c \"\nimport sys,json; d=json.load(sys.stdin)\nprint('ok',d['ok'],'det',d['determinisme'],'temps',d['temps_s'],'run',d['temps_run_s'])\nprint('etapes',[(e['nom'], … [210 caractères tronqués]`

  ```
ok True det {'identiques': True, 'runs': 2} temps 0.3466 run 0.1799
etapes [('C3_corpus', True), ('C1_objets_annotations_rsn', True), ('C2_contrats_6_formats', True), ('C4_encodeur_interpreteur_politique', True), ('C5_socle_index_projection_export_ontowave', True), ('C6_boucle_3_surfaces_audit_rejeu', True)]
fidelites {'action_parite_surfaces': 1.0, 'c2_formats': 1.0, 'c2_invariance': 1.0, 'encodeur_prediction': 1.0, 'export_import': 1.0, 'interlingua_rsn': 1.0, 'socle_projection': 1.0}
refus 13 13
  ```

### 🤖 Assistant

⏵ Correction du suivi d'invariance multi-objets.

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py", "old_string": "    objs_c2: list[dict] = []\n    for o in objets:", "new_string": "    objs_c2: list[dict] = []\n    invariance = True\n    for o in objets:"}`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py", "old_string": "        fidelite_c2[o[\"id\"]] = round(ok_par_fmt / max(1, len(reg[\"surfaces\"])), 4)\n        invariance = len(shas) == 1", "new_string": "        fidelite_c2[o[\"id\"]] = rou … [104 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/interactions/parcours_interlingua.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Écriture des tests du parcours intégral.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_parcours_interlingua.py", "content": "\"\"\"Tests rapides de tools.interactions.parcours_interlingua (I-7).\"\"\"\nimport json\nimport unittest\n\nfrom tools.interactions import parcours_interlingua as P\n\n … [3226 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/interactions/test_parcours_interlingua.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Lancement des tests unittest et génération du JSON de mesure.

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && time python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v && python3 tools/interactions/parcours_interlingua.py --mesure > reports/interlingua-parcours.json && python3 -c \"\nimport json; d=json.load(open('report … [175 caractères tronqués]`

  ```
json ok True 0.3481
{'nb_actions_corpus': 12, 'nb_actions_executees': 3, 'nb_annotations': 5, 'nb_docs_corpus': 15, 'nb_evenements_audit': 9, 'nb_exemples_encodeur': 90, 'nb_formats': 6, 'nb_noeuds_ontowave': 74, 'nb_objets': 2, 'nb_objets_socle': 2, 'nb_projections_c2': 12, 'nb_refus_attendus': 13, 'nb_refus_obtenus': 13, 'nb_surfaces_action': 3, 'nb_surfaces_action_corpus': 36, 'nb_traces': 5}
{'identiques': True, 'runs': 2}
[stderr]
test_controles_negatifs_nommes (tools.tests.interactions.test_parcours_interlingua.TestParcoursInterlingua.test_controles_negatifs_nommes) ... ok
test_determinisme_et_temps (tools.tests.interactions.test_parcours_interlingua.TestParcoursInterlingua.test_determinisme_et_temps) ... ok
test_parcours_complet_6_chantiers (tools.tests.interactions.test_parcours_interlingua.TestParcoursInterlingua.test_parcours_complet_6_chantiers) ... ok

----------------------------------------------------------------------
Ran 3 tests in 1.026s

OK

real	0m1,279s
user	0m1,237s
sys	0m0,042s
  ```

### 🤖 Assistant

⏵ Rédaction du rapport court et vérification finale des fichiers.

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-parcours.md", "content": "# I-7 — Parcours intégral des 6 chantiers Interlingua\n\n**Date** : session e860c41f (branche `s/v7`) — mesure reproductible, non committée.\n**Dispositif** : `tools/interactions/parc … [3474 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-interlingua-parcours.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Vérification finale (statut git, lignes, tests).

- **bash** `{"command": "cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git status --short && wc -l tools/interactions/parcours_interlingua.py tools/tests/interactions/test_parcours_interlingua.py && python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v 2>&1 | tail -6", "description": … [46 caractères tronqués]`

  ```
M  docs/pilotage/en-cours.md
M  docs/pilotage/interlingua-6-chantiers.md
M  docs/pilotage/roadmap.md
 M journal/sessions/MANIFEST.md
 M journal/sessions/b96f8619-b805-4cf6-9620-b967a29d37a1/rapport.md
 M journal/sessions/d4d213a4-163a-4389-ad3a-331cbb2c99c3/rapport.md
 M journal/sessions/e00180d0-7a7e-4760-bc6a-d7679efb196e/rapport.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/digest.md
M  journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan-interlingua-6-chantiers.md
 M journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/rapport.md
A  reports/interlingua-porte.json
A  reports/interlingua-synthese.json
A  reports/rapport-interlingua-porte.md
A  reports/rapport-interlingua-synthese.md
A  tools/porte-interlingua.sh
M  tools/tests/interactions/test_contrats_modules.py
?? journal/sessions/b96f8619-b805-4cf6-9620-b967a29d37a1/digest.md
?? journal/sessions/d4d213a4-163a-4389-ad3a-331cbb2c99c3/digest.md
?? journal/sessions/e00180d0-7a7e-4760-bc6a-d7679efb196e/digest.md
?? reports/interlingua-parcours.json
?? reports/rapport-interlingua-parcours.md
?? tools/interactions/parcours_interlingua.py
?? tools/tests/interactions/test_interlingua_proprietes.py
?? tools/tests/i
… [411 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Envoi du compte rendu au parent.

- **send_message** `{"agent_id": "e860c41f-001c-405e-9c7f-5fa3ae4d492b", "message": "I-7 terminé, non commité (4 nouveaux fichiers uniquement, aucun fichier existant modifié).\nAPI : `parcours_integral()` / `mesurer()` / CLI `--mesure` dans `tools/interactions/parcours_interlingua.py` ; JSON strict sans NaN.\nParcours  … [964 caractères tronqués]`

  ```
message delivered to agent e860c41f-001c-405e-9c7f-5fa3ae4d492b
  ```

### 🤖 Assistant

I-7 terminé, non commité.

- **API** : `parcours_integral()`, `mesurer()`, CLI `--mesure` dans `tools/interactions/parcours_interlingua.py`.
- **Étapes/chiffres** : 6 étapes OK ; 2 objets, 5 annotations, 6 formats, 12 projections fidélité 1.0 ; encodeur 1 seed + refus ; socle/index/requête/projection/export-import/OntoWave ; boucle 3 surfaces, audit 9 événements, rejeu identique.
- **Contrôles négatifs** : 13/13 refus nommés ; déterminisme 2 runs identiques ; ≈0,35 s.
- **Tests** : 3 tests OK en 1,06 s via `python3 -m unittest tools.tests.interactions.test_parcours_interlingua -v`.
- **Limites** : corpus jouet, pas de torch/B13-T15, décodeur symbolique.
- **Fichiers** : `tools/interactions/parcours_interlingua.py`, `tools/tests/interactions/test_parcours_interlingua.py`, `reports/rapport-interlingua-parcours.md`, `reports/interlingua-parcours.json`.

