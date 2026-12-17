# Session DSH — relecture

- identifiant : `888a6c33-526c-445d-ad15-5435374dc2a4`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-17 17:06:13
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7, session e860c41f). Mission compacte **C6b — finir la boucle de vérification** : un sous-agent précédent a écrit `tools/interactions/boucle_verification.py` (≈52 Ko, non testé) puis a épuisé son contexte. **Écris vite (≤12 min), pas de longue exploration.** Tu écris UNIQUEMENT : `tools/tests/interactions/test_boucle_verification.py`, `reports/rapport-interlingua-verification.md`, `reports/interlingua-verification.json` ; tu peux **réparer/remplacer** `tools/interactions/boucle_verification.py` seulement s'il est cassé (mieux : le garder s'il fonctionne, le compacter si nécessaire). Ne touche AUCUN autre fichier ; ne commit pas ; pas docs/journal/en-cours/roadmap/AGENTS ; pas fichiers 5bfd42e1.
Procède ainsi : (1) `python3 -m py_compile tools/interactions/boucle_verification.py` ; (2) `grep -n "^class \|^def " tools/interactions/boucle_verification.py` et lis seulement les signatures + docstrings/courtes sections pour comprendre l'API ; (3) écris un test unittest rapide (<10 s) qui exerce : proposition sans exécution, qualification acceptée/refusée nommée (`ACTION_INCONNUE`/`PARAMS_INVALIDE`/`HORS_DOMAINE`/`PERMISSION_REFUSEE`/proposition non qualifiée ou altérée après qualification → jamais exécutée), exécution via `Executeur` sur les 3 surfaces/échantillon des 12 actions/3 capacités, audit+empreinte, rejeu identique, rejeu altéré diffère, proposition « neural » à confiance faible refusée/abstenue ; si l'API existante est trop lourde ou incohérente, remplace le module par une version compacte (~250-350 lignes) respectant ces exigences, en utilisant `tools/interactions/actions.py` (`_actions_mesure`, `_surfaces`, `interpreter`), `executeur.Executeur`, `interaction.Session`/`rejouer`, `commun.Refus` ; (4) lance `python3 -m unittest tools.tests.interactions.test_boucle_verification -v` ; (5) rédige rapport/JSON courts (contrat, couverture 12 actions/3 surfaces, refus, audit/rejeu, temps, limites : qualification symbolique pas preuve formelle, proposeur factice non modèle natif, audit local ; ce qui pourrait être faux ; JSON strict).
Compte rendu ≤7 lignes : API, couverture/refus, tests/temps, limites, fichiers. Ne commit pas.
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

⏵ Compiling boucle_verification.py and listing its top-level API

- **bash** `{"command": "python3 -m py_compile tools/interactions/boucle_verification.py && echo OK; grep -n \"^class \\|^def \" tools/interactions/boucle_verification.py; wc -l tools/interactions/boucle_verification.py", "description": "Compile module and list top-level definitions"}`

  ```
OK
43:def client_faux(texte: str, de: str, vers: str) -> dict:
51:def _canon_ann(obj: Any) -> str:
55:def _sha(obj: Any) -> str:
59:def _json_safe(v: Any) -> Any:
66:def _empreinte_proposition(prop: dict) -> str:
70:def _format_canonique(format_id: Any) -> Any:
76:def _surface_label(format_id: Any) -> Any:
85:def _code_refus(r: Any) -> str | None:
92:def _sanitize_contexte(ctx: Any) -> Any:
104:def _restore_contexte(ctx: Any) -> Any:
118:def _resume_proposition(p: dict) -> dict:
126:def _resume_qualification(v: dict) -> dict:
135:def _resume_execution(r: dict) -> dict:
146:def _resume_annulation(r: dict) -> dict:
152:class BoucleVerification:
679:def p_de_dict(obj: Any) -> bool:
683:def rejouer(evenements: list[dict]) -> dict:
687:def verifier_rejeu(evenements: list[dict], empreinte_attendue: str | None = None) -> dict:
692:class ProposeurNeuralFactice:
715:def _requires(spec: dict) -> list[str]:
721:def _etat_pour(spec: dict) -> dict:
736:def _contexte_pour(spec: dict, permissions: list[str] | None = None) -> dict:
744:def _parcours_surfaces() -> tuple[dict, dict]:
798:def _controles_negatifs() -> dict[str, bool]:
899:def mesurer() -> dict:
958:def porte() -> int:
979:def main(arg
… [82 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/ tools/tests/interactions/ reports/ 2>/dev/null | head -60; grep -n \"^class \\|^def \\|^    def \" tools/interactions/actions.py | head -80", "description": "List interaction files and actions API"}`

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
44:def _norm(s: str) -> str:
53:def charger_capacit
… [897 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lis l'API de BoucleVerification et des modules executeur/interaction/commun

- **bash** `{"command": "grep -n \"^    def \\|^        \\\"\\\"\\\"\" tools/interactions/boucle_verification.py | head -120; sed -n '1,50p' tools/interactions/boucle_verification.py", "description": "List class methods and module header"}`

  ```
155:    def __init__(self, domaines_autorises: set[str] | list[str] | None = None,
168:    def _enregistrer(self, type_: str, rejeu: dict, resultat: dict) -> None:
175:    def proposer(self, surface: str, format_id: str, domaine: str | None = None) -> dict:
176:        """Interprète une surface → proposition typée, sans exécuter."""
213:    def proposer_depuis_neutre(self, intention: Any, domaine: str | None = None,
216:        """Proposition depuis une intention neutre ou un proposeur « neural » factice."""
319:    def qualifier(self, proposition: Any, permissions: Any = None,
322:        """Qualifie une proposition : verdict accepté/refusé nommé, jeton scellé."""
520:    def executer(self, proposition_qualifiee: Any, etat: dict | None = None,
522:        """Exécute une proposition qualifiée via Executeur ; barrière de qualification."""
604:    def annuler(self, execution_id: str) -> dict:
611:    def auditer(self) -> dict:
618:    def rejouer(self, evenements: list[dict] | None = None) -> dict:
619:        """Rejoue une liste d'événements sur une boucle neuve ; empreinte du journal rejoué."""
662:    def verifier_rejeu(self, evenements: list[dict] | None = None,
697:    def __ini
… [2194 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/interactions/; grep -n \"^class \\|^def \\|^    def \" tools/interactions/executeur.py tools/interactions/interaction.py tools/interactions/commun.py 2>/dev/null | head -120", "description": "List APIs of executeur, interaction, commun"}`

  ```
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
tools/interactions/executeur.py:41:def _canon_json_ann(obj: Any) -> str:
tools/interactions/executeur.py:46:def _empreinte_etat(etat: Any) -> str:
tools/interactions/executeur.py:51:def _court(valeur: Any, limite: int = 80) -> str:
tools/interactions/executeur.py:59:def _capacite_sure(action: Any) -> str | None:
tools/interactions/executeur.py:65:def _empreinte_execution(action: dict, etat: dict) -> str:
tools/interactions/executeur.py:73:def _handler_morpion(action: dict, etat: dict, contexte: dict) -> dict:
tools/interactions/executeur.py:99:def _handler_maths(action: dict, etat: dict, contexte: dict) -> dict:
tools/interactions/executeur.py:120:def _handler_traduction(action: dict, etat: dict, contexte: dict) -> dict:
tools/interac
… [3497 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lis les signatures et exemples internes de BoucleVerification

- **bash** `{"command": "sed -n '152,240p' tools/interactions/boucle_verification.py; echo ====; sed -n '315,360p' tools/interactions/boucle_verification.py; echo ====; sed -n '515,710p' tools/interactions/boucle_verification.py", "description": "Read key methods of BoucleVerification"}`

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

… [16772 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/interactions/ 2>/dev/null; sed -n '790,820p' tools/interactions/boucle_verification.py; echo ====; sed -n '335,375p' tools/interactions/actions.py; echo ====; sed -n '690,720p' tools/interactions/boucle_verification.py", "description": "Inspect existing tests and helpers" … [1 caractères tronqués]`

  ```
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
test_comptes_pbkdf2.py
test_comptes_serveur.py
test_concurrence_promotion_processus.py
test_concurrence_promotion.py
test_concurrence.py
test_concurrence_sessions.py
test_console_etendue.py
test_corpus_interactions.py
test_corpus_interlingua.py
test_diagnostic.py
test_doc_exemples.py
test_drvm_erreurs.py
test_drvm_modeles.py
test_executeur_12_actions.py
test_executeur.py
test_file_execution.py
test_format_csv.py
test_formats.py
test_format_xml.py
test_format_xml_securite.py
test_fuzz_actions_detecti
… [6783 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspecte la logique de qualification et un test existant pour le style

- **bash** `{"command": "sed -n '360,520p' tools/interactions/boucle_verification.py", "description": "Read qualifier implementation"}`

  ```
return fin("PROPOSITION_INVALIDE", "proposition : objet attendu")
        if proposition.get("abstention") is True:
            return fin("NON_QUALIFIEE", "proposition en abstention (aucune action)")
        dom_prop = proposition.get("domaine")
        if dom_prop is not None and not isinstance(dom_prop, str):
            return fin("PROPOSITION_INVALIDE", "domaine de proposition non textuel")
        if isinstance(dom_prop, str) and dom_prop not in self._domaines:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} hors domaines autorisés",
                       dom=dom_prop)
        if isinstance(dom_prop, str) and domaine is not None and dom_prop != domaine:
            return fin("HORS_DOMAINE", f"domaine {dom_prop!r} != domaine demandé {domaine!r}",
                       dom=dom_prop)
        if proposition.get("ok") is False or proposition.get("refus"):
            code_in = _code_refus(proposition) or "PROPOSITION_INVALIDE"
            mapping = {"ACTION_INCONNUE": "ACTION_INCONNUE",
                       "CIBLE_INVALIDE": "PARAMS_INVALIDE",
                       "ACTION_AMBIGUE": "PARAMS_INVALIDE",
                       "PARAMETRE_INVALIDE": "PARAMS_INVALID
… [8556 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/tests/interactions/test_executeur_12_actions.py; echo ====; sed -n '194,270p' tools/interactions/executeur.py; echo ====; python3 -c \"from tools.interactions import actions as A; import json; print(json.dumps(A.charger_capacites(), ensure_ascii=False, indent=1)[:15 … [71 caractères tronqués]`

  ```
#!/usr/bin/env python3
"""test_executeur_12_actions.py — A263 : les 12 actions canoniques dans l'exécuteur (I04).

Pour chacune des 12 actions canoniques de ``actions._actions_mesure()`` (4 morpion, 4 maths,
4 traduction), construit l'action RSN et un état RSN adapté, puis vérifie l'exécution ou le
refus nommé, les refus de permission/confirmation/effet/budget, l'idempotence et les contrôles
négatifs d'action invalide.

L'API réelle de l'exécuteur est ``Executeur().executer(action, etat, contexte)`` : les permissions,
la confirmation, le budget et le client de traduction sont portés par le dictionnaire ``contexte``.
"""
from __future__ import annotations

import json
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import executeur as E  # noqa: E402

CODES_REFUS_NOMMES = {
    "ACTION_INVALIDE",
    "ACTION_INCONNUE",
    "ACTION_AMBIGUE",
    "CIBLE_INVALIDE",
    "BUDGET_DEPASSE",
    "BUDGET_INVALIDE",
    "PERMISSION_REFUSEE",
    "CONFIRMATION_REQUISE",
    "EFFET_NON_VERIFIABLE",

… [7396 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lis les helpers _etat_pour/_contexte_pour/_parcours_surfaces

- **bash** `{"command": "sed -n '715,800p' tools/interactions/boucle_verification.py; echo ====; sed -n '240,320p' tools/interactions/boucle_verification.py", "description": "Read measurement helpers and neutral proposer"}`

  ```
def _requires(spec: dict) -> list[str]:
    cap = next(c for c in A.charger_capacites()
               if c["domaine"] == spec["domaine"])
    return list(cap.get("permissions") or [])


def _etat_pour(spec: dict) -> dict:
    d = spec["domaine"]
    if d == "morpion":
        return {"jeu": "morpion", "nature": "etat",
                "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"}}
    if d == "maths":
        cible = str(spec.get("cible") or "")
        formule = cible[len("formule:"):] if cible.startswith("formule:") else cible
        return {"domaine": "maths", "nature": "etat", "corps": {"formule": formule},
                "maths": {"formule": formule}}
    p = dict(spec.get("parametres") or {})
    return {"domaine": "traduction", "nature": "etat",
            "corps": {"texte": p.get("texte"), "de": p.get("de"), "vers": p.get("vers")}}


def _contexte_pour(spec: dict, permissions: list[str] | None = None) -> dict:
    ctx: dict = {"permissions": list(permissions or _requires(spec)),
                 "confirmation": True, "budget": 10}
    if spec["domaine"] == "traduction":
        ctx["client"] = client_faux
    return ctx


def _parcours_surfaces() -> tuple[di
… [7294 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '80,180p' tools/tests/interactions/test_executeur_12_actions.py", "description": "Read state construction in executor test"}`

  ```
"maths": {"formule": formule},
    }


def _etat_traduction(spec: dict) -> dict:
    params = dict(spec.get("parametres") or {})
    return {
        "domaine": "traduction",
        "nature": "etat",
        "corps": {
            "texte": params.get("texte"),
            "de": params.get("de"),
            "vers": params.get("vers"),
        },
    }


def _etat_pour(spec: dict) -> dict:
    domaine = spec["domaine"]
    if domaine == "morpion":
        return _etat_morpion()
    if domaine == "maths":
        return _etat_maths(spec)
    if domaine == "traduction":
        return _etat_traduction(spec)
    raise AssertionError(f"domaine canonique inconnu : {domaine!r}")


def _contexte(act: dict, *, confirmation: bool = True, budget: int = 10,
              permissions: list[str] | None = None,
              avec_client: bool = True) -> dict:
    ctx: dict = {
        "permissions": (_permissions_capacite(act) if permissions is None
                        else list(permissions)),
        "budget": budget,
    }
    if confirmation:
        ctx["confirmation"] = True
    if avec_client and act["corps"]["domaine"] == "traduction":
        ctx["client"] = _client_faux
    return c
… [2827 caractères tronqués]
  ```

