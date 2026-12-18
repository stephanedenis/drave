# Session DSH — relecture

- identifiant : `7dde7bc7-f4fe-4f24-a241-76cf21dcc90d`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:30:47
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **CONTEXTE STRICT** : ne lis jamais un fichier de plus de 80 lignes d'un coup ; utilise `grep -n 'def '` et `sed -n 'a,bp'` ; n'ouvre pas les gros JSON avec read. Écris l'outil tôt.

OBJECTIF (suite A6.2) : après `reports/rapport-a6.2-flux-quant.md` (lis 25 premières lignes via `sed -n '1,25p'`), où **int8 par tenseur** à k=1 donne PPL test **32,0441** vs référence f32 **32,2952** et flux **1 164 792 o/jeton = ÷8 vs top-2 f32 (9 317 376)** — la porte ÷10 vs top-2 exige **≤ 6,4 bits/paramètre** (cible flux ≤ **931 737,6 o/jeton**). Teste la quantification **int6 (et int4 en second) groupée** (échelle par groupe de G poids, G = 16, 32 ou 64 ; documente le format) des tenseurs d'experts, avec la même politique apprise top-1 k=1, sur le même dispositif `work/n2h/base-propre.drvm` + `data/corpus_en_val.txt` (tranches 0/2048, 10000/512, 20000/1024, seq 128). Réutilise par import `tools/a62_routage_appris.py` (comme `tools/a62_flux_quant.py` : inspecte ses signatures via grep/sed borné, et importe ses fonctions ; ne modifie aucun fichier existant). Mesure : PPL test des régimes int6/int4 (groupes), **coût réel incluant les octets d'échelles** (gradient), comparaison aux références top-2 f32 et dense f32 ; **dis clairement si la porte « qualité égale (PPL ≤ 1,01× référence 32,2952), coût ÷10 vs top-2 f32 » est atteinte** (et vs dense). Contrôles négatifs : int2 (doit dégrader), poids aléatoires, déterminisme, original intact bit-à-bit, refus nommés (schéma/bits/groupe invalide, NaN), JSON strict sans NaN/Inf ; tests unitaires rapides (format d'octets, échelles, déterminisme, refus). Si la qualité chute sous le seuil ou si le coût dépasse la cible, écris le négatif chiffré honnêtement.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_flux_int6.py`, `tools/tests/test_a62_flux_int6.py`, `reports/rapport-a6.2-flux-int6.md`, `reports/a6.2-flux-int6.json`, `work/a62-flux-int6/`. Ne modifie aucun fichier existant, ne commite pas, pas de git add. Utilise `~/gpu-env/bin/python`, **CPU uniquement** (pas de GPU ; l'autre bras N4 utilise GPU 1).

LIVRABLE : outil + tests verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict. Limites : petit modèle 11,8 M, un corpus, 1 024 jetons de test, PTQ sans calibration/réentraînement, pas de run 30B.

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

⏵ Inspection du contexte A6.2 et des signatures de routage/quantification

- **bash** `{"command": "sed -n '1,25p' reports/rapport-a6.2-flux-quant.md; echo '---'; ls tools/a62* tools/tests/ 2>/dev/null | head -40; echo '---'; ls work/n2h/ 2>/dev/null | head; ls work/ | head -20", "description": "Read A6.2 report head and list related tools"}`

  ```
# A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint)
- **Chiffre** : int8 symétrique par tenseur à k=1, PPL test **32,0441** (référence f32 apprise top-1 **32,2952**, ΔNLL −0,00781 [IC95 −0,01947 ; +0,00283]), flux **1 164 792 o/jeton** = **÷7,9992** vs top-2 f32 (**9 317 376**) et **÷31,9967** vs dense f32 (**37 269 504**). **La porte « qualité égale, coût ÷10 » vs le routeur existant top-2 n'est PAS atteinte** ; elle l'est vs dense.
- **Chiffre (f16)** : k=1, PPL test **32,2533** (ΔNLL −0,00130 [−0,00535 ; +0,00209]), flux **2 329 344 o/jeton** = **÷4** vs top-2, **÷16** vs dense.
- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json` → 15,281 s, JSON strict sans NaN/Inf ; 11 tests verts : `~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_quant -v` (7,019 s).
- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M paramètres, 6 blocs, 8 experts, top-2), corpus `data/corpus_en_val.txt`, tranches disjointes 0/2048, 10000/512, 20000/1024, seq 128, politique `etat` apprise top-1, PPL test en boucle fermée sur copie du modèle (30 tenseurs d'experts quantifiés ; routeur et `dow
… [3697 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/a62_routage_appris.py | head -60; echo '---'; wc -l tools/a62_routage_appris.py tools/a62_flux_quant.py; echo '---'; grep -n '^def \\|^class \\|^[A-Z_]* =' tools/a62_flux_quant.py | head -60", "description": "Inspect signatures of A6.2 tools" … [1 caractères tronqués]`

  ```
58:RACINE = pathlib.Path(__file__).resolve().parent.parent
72:MODELE_DEFAUT = RACINE / "work/n2h/base-propre.drvm"
73:CORPUS_DEFAUT = RACINE / "data/corpus_en_val.txt"
74:CORPUS_FR_DEFAUT = RACINE / "data/corpus_fr_val.txt"
76:SCHEMA = "drave.a6.2-routage-appris"
77:VERSION = 1
80:class RefusRouteur(Exception):
91:def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
126:def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
141:def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
148:def verifier_budget(k: int, budget: int) -> dict[str, Any]:
159:def _verifie_fini(v: Any, chemin: str = "racine") -> None:
171:def json_strict(donnees: dict[str, Any]) -> str:
177:def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
184:class ModeleDRVM:
333:def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
356:def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
388:def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
392:def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
398:def entrainer_lineaire(X: torch.Te
… [3034 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture bornée du gabarit `a62_flux_quant.py` et de ses tests

- **bash** `{"command": "sed -n '1,100p' tools/a62_flux_quant.py; echo '===='; sed -n '101,200p' tools/a62_flux_quant.py", "description": "Read first 200 lines of flux_quant template"}`

  ```
#!/usr/bin/env python3
"""a62_flux_quant.py — A6.2 : payload d'experts quantifié (f16 / int8 / int2).

Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
6 blocs, 8 experts, top-2), la quantification du payload d'experts (gate/up/down
par bloc, f16 ou int8 symétrique par tenseur/expert, éventuellement int2 comme
contrôle négatif) permet-elle d'atteindre la porte « qualité égale, coût ÷10 » ?
Référence : A6.2 (`reports/rapport-a6.2-routage-appris.md`) définit ÷10 contre
le routeur existant top-2 f32 ; on rapporte aussi ÷10 contre le dense f32.

Dispositif identique à A6.2 :
  * modèle `work/n2h/base-propre.drvm` (47,28 Mo, f32, DRVM v0) ;
  * corpus `data/corpus_en_val.txt`, fenêtres de 128 octets, tranches disjointes
    train 0..2048, dev 10000..10512, test 20000..21024 (fuite = 0) ;
  * politique linéaire apprise `etat` (état d'entrée routeur + position), entraînée
    par `a62_routage_appris.entrainer_jeu` (mêmes graines/hyperparamètres) ;
  * perplexité test en boucle fermée (`a62_routage_appris.eval_perplexite`) avec
    routage appris top-1 sur une COPIE du modèle aux tenseurs d'experts quantifiés ;
    le routeur et `down.bias` (partagés, hors 
… [6693 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '201,330p' tools/a62_flux_quant.py; echo '===='; wc -l tools/tests/test_a62_flux_quant.py; grep -n 'def \\|^class ' tools/tests/test_a62_flux_quant.py", "description": "Read quantization functions and test names"}`

  ```
"schema": schema,
        "bits_par_parametre": bits,
        "echelle": spec["echelle"],
        "k_experts_par_jeton_par_bloc": k,
        "experts_par_jeton_total": int(k * modele.nb),
        "octets_donnees_par_expert_par_bloc": donnees_expert_bloc,
        "octets_donnees_par_jeton": octets_donnees,
        "octets_echelles_partagees_par_jeton": octets_echelles_partagees,
        "octets_echelles_experts_par_jeton": octets_echelles_experts,
        "octets_experts_par_jeton": flux,
        "octets_experts_par_passe_128": int(flux * 128),
        "reference_top2_f32_par_jeton": octets_top2,
        "reference_dense_f32_par_jeton": octets_dense,
        "reference_top1_f32_par_jeton": int(octets_top1),
        "reduction_flux_vs_top2_f32": round(float(octets_top2) / float(flux), 4),
        "reduction_flux_vs_dense_f32": round(float(octets_dense) / float(flux), 4),
        "reduction_flux_vs_top1_f32": round(float(octets_top1) / float(flux), 4),
        "formule": (
            "flux = k * somme_blocs(octets_donnees_expert) "
            "+ somme_blocs(octets_echelles_partagees) "
            "+ k * somme_blocs(octets_echelles_expert)"
        ),
    }


# ---------------------
… [5373 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '401,520p' tools/a62_flux_quant.py", "description": "Read measure section of flux_quant template"}`

  ```
def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
            n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
            seq: int = 128, epochs: int = 250, lr: float = 0.05,
            l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
            offsets: tuple[int, int, int] = (0, 10_000, 20_000),
            device: str = "cpu", seed: int = 20261218,
            n_boot: int = 1000) -> dict[str, Any]:
    t0 = time.perf_counter()
    try:
        torch.set_num_threads(1)
    except Exception:
        pass
    for chemin, code in ((modele_chemin, "MODELE_ABSENT"), (corpus_chemin, "CORPUS_ABSENT")):
        if not pathlib.Path(chemin).exists():
            raise RefusQuant(code, str(chemin))
    if n_train % seq or n_dev % seq or n_test % seq:
        raise RefusQuant("TAILLE_NON_MULTIPLE_SEQ",
                         f"{n_train}/{n_dev}/{n_test} seq={seq}")
    if n_train <= 0 or n_dev <= 0 or n_test <= 0 or seq < 2:
        raise RefusQuant("TAILLE_INVALIDE", f"{n_train}/{n_dev}/{n_test}/{seq}")

    modele = a62.ModeleDRVM.charger(modele_chemin, device=device, verifier=False)
    corpus = pathlib.Path(cor
… [5782 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture bornée de la suite de `a62_flux_quant.py` (JSON, CLI, mesures)

- **bash** `{"command": "sed -n '320,400p' tools/a62_flux_quant.py; echo '===='; sed -n '520,600p' tools/a62_flux_quant.py", "description": "Read model quantization and measure continuation"}`

  ```
def quantifier_modele(modele: a62.ModeleDRVM, schema: str) -> tuple[a62.ModeleDRVM, dict[str, Any]]:
    """Copie le modèle et quantifie ses tenseurs d'experts (payload routé)."""
    _spec_schema(schema)
    m = copier_modele(modele)
    erreurs: list[float] = []
    erreurs_rel: list[float] = []
    echelles_toutes: list[float] = []
    n_tenseurs = 0
    for b, noms in enumerate(tenseurs_experts_par_bloc(modele)):
        for nom in noms:
            orig = modele.t[nom]
            deq, echelles = quantifier_tenseur(orig, schema, nom=nom, ne=modele.ne)
            m.t[nom] = deq.to(device=m.device)
            diff = (deq.cpu().float() - orig.detach().cpu().float()).abs()
            erreurs.append(float(diff.max().item()) if diff.numel() else 0.0)
            denom = float(orig.detach().abs().max().item())
            erreurs_rel.append(float(diff.max().item()) / denom if denom > 0 else 0.0)
            echelles_toutes.extend(float(x) for x in echelles)
            n_tenseurs += 1
    stats = {
        "schema": schema,
        "n_tenseurs_experts": n_tenseurs,
        "n_echelles": len(echelles_toutes),
        "echelle_min": round(min(echelles_toutes), 8) if echelles_toutes 
… [7138 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '680,780p' tools/a62_flux_quant.py", "description": "Read JSON assembly section"}`

  ```
abs(ref_ppl - attendus["ppl_f32_appris_top1_attendue"]) < 1e-4
            and int(resultats[ref_nom]["octets_experts_par_jeton"]) == attendus["flux_f32_top1_attendu"]
            and int(resultats["controle_f32_oracle_top2"]["octets_experts_par_jeton"]) == attendus["flux_f32_top2_attendu"]
            and int(flux_dense_f32) == attendus["flux_f32_dense_attendu"]
        ),
        "calcule_sur_taille_reduite": bool(n_train != 2048 or n_dev != 512 or n_test != 1024
                                           or seq != 128 or epochs != 250),
    }

    controles = {
        "split": {
            "offsets_octets": slices["offsets_octets"],
            "tailles_octets": slices["tailles_octets"],
            "fuite_octets": int(fuite),
            "sha256": slices["sha256"],
        },
        "reference_f32": controle_reference,
        "determinisme": {
            "ecart_max_reentrainement_politique_bloc0": ecart_det_politique,
            "ecart_max_quantification_repetee": ecart_det_quant,
            "deterministe": bool(ecart_det_politique == 0.0 and deterministe_quant),
            "l2_choisi": l2_ref,
            "score_dev_politique": p_etat["score_dev"],
        },
        "
… [3805 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '780,939p' tools/a62_flux_quant.py", "description": "Read report formatting and CLI"}`

  ```
"note": "routeur, down.bias et activations hors flux experts routés",
        },
        "formats_quantifies": {
            s: {
                "bits_par_parametre": int(SCHEMAS_QUANT[s]["bits"]),
                "echelle": SCHEMAS_QUANT[s]["echelle"],
                "octets_echelle": OCTETS_ECHELLE if SCHEMAS_QUANT[s]["echelle"] else 0,
                "description": SCHEMAS_QUANT[s]["description"],
                "flux_k1_par_jeton": int(flux_ref[s]),
            } for s in SCHEMAS_QUANT
        },
        "appareil": {
            "device": str(device),
            "torch": str(torch.__version__),
            "numpy": str(np.__version__),
            "nb_threads_torch": int(torch.get_num_threads()),
            "n_boot": int(n_boot),
        },
    }

    limites = [
        "petit modèle local 11,8 M paramètres (6 blocs, 8 experts, top-2), pas le 30B",
        "un seul corpus (data/corpus_en_val.txt), 1 024 jetons de test (8 séquences de 128)",
        "aucun run 30B : les conclusions 30B restent dérivées des fiches A6.2",
        "politique apprise entraînée sur le modèle f32, évaluée en boucle fermée sur modèle quantifié",
        "quantification post-entraînement sans ca
… [6635 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,120p' tools/tests/test_a62_flux_quant.py", "description": "Read test template first part"}`

  ```
"""Tests rapides (<20 s) de A6.2 — flux d'experts quantifié (f16/int8/int2).

Couvre :
  * formule d'octets quantifiés (f16, int8 par tenseur/expert, int2, échelles),
    sur un modèle synthétique paramétré et sur le petit modèle local ;
  * cast f16 et quantification int8/int2 : échelles, erreurs, déterminisme ;
  * copie de modèle : l'original n'est jamais modifié ;
  * refus nommés (schéma, NaN/Inf, divisibilité, axe) et JSON strict ;
  * CLI borné sur le petit modèle local (échantillon réduit, tmpdir).
Aucun gros GGUF n'est lu, rien n'est écrit dans reports/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import torch

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import a62_flux_quant as fq  # noqa: E402
import a62_routage_appris as a62  # noqa: E402


def _manifest_et_tenseurs(ne: int, eh: int, d: int, nb: int,
                          graine: int = 0) -> tuple[dict, dict[str, torch.Tensor], dict]:
    """Petit manifeste complet (architecture + nbytes) et tenseurs FFN synthétiques.
… [4620 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture bornée des tests existants et signatures clés A6.2

- **bash** `{"command": "sed -n '120,240p' tools/tests/test_a62_flux_quant.py", "description": "Read test template middle"}`

  ```
self.assertEqual(fe2["octets_echelles_experts_par_jeton"],
                         2 * fe1["octets_echelles_experts_par_jeton"])
        self.assertGreater(fe2["octets_experts_par_jeton"], fx2["octets_experts_par_jeton"])
        # ordre des coûts : f32 > f16 > int8 > int2
        flux = [fq.flux_quantifie(m, s, 1)["octets_experts_par_jeton"]
                for s in ("f32", "f16", "int8_par_tenseur", "int2_par_tenseur")]
        self.assertEqual(flux, sorted(flux, reverse=True))
        with self.assertRaises(fq.RefusQuant) as ctx:
            fq.flux_quantifie(m, "f32", 0)
        self.assertEqual(ctx.exception.code, "K_INVALIDE")

    def test_flux_modele_reel(self) -> None:
        modele = RACINE / "work/n2h/base-propre.drvm"
        if not modele.exists():
            self.skipTest("base-propre.drvm absent")
        m = a62.ModeleDRVM.charger(modele)
        self.assertEqual(fq.flux_quantifie(m, "f32", 1)["octets_experts_par_jeton"], 4_658_688)
        self.assertEqual(fq.flux_quantifie(m, "f32", 2)["octets_experts_par_jeton"], 9_317_376)
        self.assertEqual(fq.flux_quantifie(m, "f32", 8)["octets_experts_par_jeton"], 37_269_504)
        self.assertEqual(fq.flux_quantifi
… [5378 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '240,347p' tools/tests/test_a62_flux_quant.py; echo '===='; sed -n '159,185p' tools/a62_routage_appris.py; sed -n '570,607p' tools/a62_routage_appris.py", "description": "Read test template end and a62 helpers"}`

  ```
avant = {k: v.detach().clone() for k, v in m.t.items()}
        for schema, n_ech_attendu in (("f16", 0), ("int8_par_tenseur", 10),
                                      ("int8_par_expert", 40),
                                      ("int2_par_tenseur", 10)):
            mq, stats = fq.quantifier_modele(m, schema)
            self.assertIsNot(mq, m)
            self.assertEqual(stats["schema"], schema)
            self.assertEqual(stats["n_tenseurs_experts"], 10)
            self.assertEqual(stats["n_echelles"], n_ech_attendu)
            if schema == "f16":
                self.assertGreater(stats["erreur_abs_max"], 0.0)
                self.assertLess(stats["erreur_rel_max"], 1.0e-2)
            else:
                self.assertGreater(stats["erreur_abs_max"], 0.0)
            for k, orig in avant.items():
                self.assertTrue(torch.equal(m.t[k], orig), f"original modifié : {k}")
            for nom in ("blocks.0.ffn.gate.weight", "blocks.1.ffn.down.weight"):
                self.assertFalse(torch.equal(mq.t[nom], m.t[nom]))
                self.assertEqual(tuple(mq.t[nom].shape), tuple(m.t[nom].shape))
        # déterminisme de la copie quantifiée
        q1, s1 = fq.
… [7459 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '600,680p' tools/a62_flux_quant.py", "description": "Read controls/refus construction in template"}`

  ```
# --- contrôles négatifs et refus ---
    ppl_int2 = resultats["int2_par_tenseur_appris_top1"]["perplexite_test"]
    ppl_rand = resultats["poids_aleatoires_appris_top1"]["perplexite_test"]
    chute_int2 = bool(ppl_int2 is not None and ppl_int2 > ref_ppl * (1.0 + seuil_qualite))
    chute_rand = bool(ppl_rand is not None and ppl_rand > ref_ppl * (1.0 + seuil_qualite))
    refus: dict[str, Any] = {}
    try:
        flux_quantifie(modele, "int3_inconnu", 1)
        refus["schema_inconnu"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["schema_inconnu"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.tensor([1.0, float("nan")]), "int8_par_tenseur", nom="nan")
        refus["tenseur_nan"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["tenseur_nan"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.tensor([float("inf")]), "f16", nom="inf")
        refus["tenseur_inf"] = {"statut": "ACCEPTE"}
    except RefusQuant as e:
        refus["tenseur_inf"] = {"statut": e.code}
    try:
        quantifier_tenseur(torch.zeros((2, 2)), "int8_par_expert", nom="blocks.0.ffn.down.weight", ne=3)
        refus["divisibilite_expert"] = 
… [2392 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection des dimensions/tailles des tenseurs d'experts (calcul CPU borné)

- **bash** `{"command": "~/gpu-env/bin/python - <<'PY'\nimport sys, pathlib\nsys.path.insert(0, 'tools')\nimport a62_routage_appris as a62\nm = a62.ModeleDRVM.charger(pathlib.Path('work/n2h/base-propre.drvm'), device='cpu', verifier=False)\nprint('nb',m.nb,'ne',m.ne,'d',m.d_model,'eh',m.expert_hidden,'top',m.k_ … [469 caractères tronqués]`

  ```
nb 6 ne 8 d 224 eh 288 top 2
blocks.0.ffn.gate.weight (2304, 224) 516096 par_expert 64512 mod64 0
blocks.0.ffn.gate.bias (2304,) 2304 par_expert 288 mod64 32
blocks.0.ffn.up.weight (2304, 224) 516096 par_expert 64512 mod64 0
blocks.0.ffn.up.bias (2304,) 2304 par_expert 288 mod64 32
blocks.0.ffn.down.weight (224, 2304) 516096 par_expert 64512 mod64 0
octets par bloc [776448, 776448, 776448, 776448, 776448, 776448]
flux 4658688 9317376
  ```

### 🤖 Assistant

⏵ Écriture de l'outil `tools/a62_flux_int6.py` (format groupé int6/int4)

