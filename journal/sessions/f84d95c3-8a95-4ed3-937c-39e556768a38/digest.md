# Session DSH — relecture

- identifiant : `f84d95c3-8a95-4ed3-937c-39e556768a38`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 12:41:59
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`). CPU uniquement, pas de GPU.

OBJECTIF (suite A6.2 robustesse) : la robustesse A6.2 `int4 G=32` a montré que `--seed` n'influence pas la politique (initialisation zéro + Adam pleine passe déterministe) et que la porte ne tient que sur le corpus anglais de référence (`data/corpus_en_val.txt`), échouant qualité sur FR et wikitext2/corpus_en. Tester la **vraie variabilité de graine** : réentraîner la politique linéaire `etat` top-1 avec une **initialisation aléatoire** de `W,b` (ex. `0.01 * torch.randn(..., generator=g)` avec `torch.manual_seed(seed)`) pour **3 seeds (0, 1, 2)** sur le corpus de référence, mêmes hyperparamètres (250 époques, lr 0.05, L2 choix dev, splits 0/2048, 10000/512, 20000/1024, seq 128), puis évaluer la qualité f32 et **int4 groupé G=32** (PPL test en boucle fermée) et le flux 727 920 o/jeton. Réutilise par import `tools/a62_routage_appris.py` et `tools/a62_flux_quant.py`/`tools/a62_flux_int6.py` (inspecte `grep -n 'def '\\|entrainer_lineaire\\|PolitiqueApprise\\|eval_perplexite` et extraits ciblés ; ne modifie aucun fichier existant). Pré-enregistre : critère = pour chaque seed, qualité int4 ≤ 1,01× réf f32 du même seed ET flux ≤ 931 737,6 o/jeton ; positif si 3/3, sinon négatif nommé. Rapporte fidélité top-1 de la politique, PPL f32/int4 par seed, écart, stabilité, contrôle négatif int2/étiquettes permutées, déterminisme (même seed => même résultat), JSON strict. Test léger ; ne prétends pas de généralisation au 30B. Ne modifie aucun fichier existant, ne commite pas, pas de git add.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/a62_flux_int6_graine.py`, `tools/tests/test_a62_flux_int6_graine.py`, `reports/rapport-a6.2-int4-graine-reelle.md`, `reports/a6.2-int4-graine-reelle.json`, `work/a62-graine-reelle/`. Utilise `~/gpu-env/bin/python`, CPU (`torch.set_num_threads(1)`).

LIVRABLE : fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict + tests verts.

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

⏵ Inspecting the routing and quantization tools before writing the seed experiment.

- **bash** `{"command": "ls -la tools/a62_*.py reports/a6.2* 2>/dev/null; wc -l tools/a62_routage_appris.py tools/a62_flux_int6.py tools/a62_flux_quant.py 2>/dev/null; ls ~/gpu-env/bin/python; ls data/corpus_en_val.txt", "description": "List A6.2 tools, reports, and corpus files"}`

  ```
-rw-r--r--. 1 stephane stephane 32400 18 déc 11:48 reports/a6.2-flux-int6.json
-rw-r--r--. 1 stephane stephane 29493 18 déc 11:24 reports/a6.2-flux-quant.json
-rw-r--r--. 1 stephane stephane 11404 17 déc 15:37 reports/a6.2-hc.json
-rw-r--r--. 1 stephane stephane  9331 18 déc 12:31 reports/a6.2-int4-robustesse-en2.json
-rw-r--r--. 1 stephane stephane  8216 18 déc 11:57 reports/a6.2-int4-robustesse.json
-rw-r--r--. 1 stephane stephane  2766 25 nov 00:05 reports/a6.2-residence.json
-rw-r--r--. 1 stephane stephane 20669 18 déc 08:46 reports/a6.2-routage-appris.json
-rw-r--r--. 1 stephane stephane 49478 18 déc 12:12 tools/a62_flux_int6.py
-rw-------. 1 stephane stephane 44698 18 déc 11:24 tools/a62_flux_quant.py
-rw-------. 1 stephane stephane 18438 18 déc 12:31 tools/a62_int4_robustesse_en2.py
-rw-r--r--. 1 stephane stephane 16622 18 déc 11:56 tools/a62_int4_robustesse.py
-rw-------. 1 stephane stephane 58942 18 déc 08:42 tools/a62_routage_appris.py
  1222 tools/a62_routage_appris.py
  1010 tools/a62_flux_int6.py
   939 tools/a62_flux_quant.py
  3171 total
/home/stephane/gpu-env/bin/python
data/corpus_en_val.txt
  ```

- **grep** `{"pattern": "^def |^class |entrainer_lineaire|PolitiqueApprise|eval_perplexite", "path": "tools/a62_routage_appris.py"}`

  ```
Found 42 matches

tools/a62_routage_appris.py
Line 80: class RefusRouteur(Exception):
Line 91: def octets_experts_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
Line 126: def octets_partages_par_bloc(manifest: dict[str, Any], cfg: dict[str, Any]) -> list[int]:
Line 141: def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
Line 148: def verifier_budget(k: int, budget: int) -> dict[str, Any]:
Line 159: def _verifie_fini(v: Any, chemin: str = "racine") -> None:
Line 171: def json_strict(donnees: dict[str, Any]) -> str:
Line 177: def ecrire_json_strict(chemin: pathlib.Path, donnees: dict[str, Any]) -> None:
Line 184: class ModeleDRVM:
Line 333: def collecter(modele: ModeleDRVM, region: bytes, seq: int) -> dict[str, np.ndarray]:
Line 356: def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
Line 388: def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
Line 392: def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
Line 398: def entrainer_lineaire(X: torch.Tensor, cibles: torch.Tensor, l2: float,
Line 417: def _positions(seq: int, device: torch.device) -> torch.Tensor:
Line 422: class PolitiqueApprise:
Li
… [1870 caractères tronqués]
  ```

- **grep** `{"pattern": "^def |^class |quant|group|eval_perplexite|flux", "path": "tools/a62_flux_int6.py"}`

  ```
Found 210 matches

tools/a62_flux_int6.py
Line 2: """a62_flux_int6.py — A6.2 : quantification par groupes int6/int4 des experts.
Line 5: 6 blocs, 8 experts, top-2), la quantification **par groupes** (int6 : 6 bits/paramètre,
Line 6: échelle f32 par groupe de G poids, G ∈ {16, 32, 64} ; int4 : 4 bits, G=32) des
Line 11: Dispositif identique à A6.2 / A6.2-flux-quant :
Line 15:   * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
Line 16:     tenseurs d'experts quantifiés (routeur et `down.bias` restent f32) ;
Line 20:   * contrôles négatifs : int2 groupé, poids aléatoires, déterminisme de la
Line 21:     quantification, original intact bit-à-bit, refus nommés, JSON strict.
Line 27:   ~/gpu-env/bin/python tools/a62_flux_int6.py --mesure --json reports/a6.2-flux-int6.json
Line 48: import tools.a62_flux_quant as q  # noqa: E402
Line 50: SCHEMA = "drave.a6.2-flux-int6"
Line 54: JSON_DEFAUT = RACINE / "reports/a6.2-flux-int6.json"
Line 55: DOSSIER_TRAVAIL = RACINE / "work/a62-flux-int6"
Line 61:     ("int6_g16", 6, 16, "int6 par groupes de 16 poids, échelle f32 par groupe"),
Line 62:     ("int6_g32", 6, 32, "int6 par groupes de 32 poids, échelle f32 par groupe"),

… [15415 caractères tronqués]
  ```

- **grep** `{"pattern": "^def |^class |quant|group|eval_perplexite|flux", "path": "tools/a62_flux_quant.py"}`

  ```
Found 131 matches

tools/a62_flux_quant.py
Line 2: """a62_flux_quant.py — A6.2 : payload d'experts quantifié (f16 / int8 / int2).
Line 5: 6 blocs, 8 experts, top-2), la quantification du payload d'experts (gate/up/down
Line 17:   * perplexité test en boucle fermée (`a62_routage_appris.eval_perplexite`) avec
Line 18:     routage appris top-1 sur une COPIE du modèle aux tenseurs d'experts quantifiés ;
Line 19:     le routeur et `down.bias` (partagés, hors flux experts) restent en f32 ;
Line 20:   * flux = k × données d'experts routés + échelles du format quantifié ; l'octet
Line 21:     de flux est comparé au top-2 f32 (9 317 376 o/jeton) et au dense f32
Line 23:   * contrôles négatifs : référence f32 exacte, déterminisme, quantification
Line 31:   python3 tools/a62_flux_quant.py --mesure --json reports/a6.2-flux-quant.json
Line 55: SCHEMA = "drave.a6.2-flux-quant"
Line 59: JSON_DEFAUT = RACINE / "reports/a6.2-flux-quant.json"
Line 60: DOSSIER_TRAVAIL = RACINE / "work/a62-flux-quant"
Line 75:         "description": "référence non quantifiée (f32)",
Line 96: class RefusQuant(Exception):
Line 97:     """Refus nommé d'une entrée / schéma de quantification invalide."""
Line 107: def tens
… [9067 caractères tronqués]
  ```

- **read** `{"file_path": "tools/a62_routage_appris.py", "offset": 388, "limit": 75}`
- **read** `{"file_path": "tools/a62_routage_appris.py", "offset": 621, "limit": 70}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py</path>
<type>file</type>
<content>
388: def features_etat(h: torch.Tensor, pos_norm: torch.Tensor) -> torch.Tensor:
389:     return torch.cat([h, pos_norm.unsqueeze(-1)], dim=-1)
390: 
391: 
392: def features_surface(ids: torch.Tensor, pos_norm: torch.Tensor,
393:                      n_vocab: int = 256) -> torch.Tensor:
394:     oh = F.one_hot(ids.long(), num_classes=n_vocab).to(torch.float32)
395:     return torch.cat([oh, pos_norm.unsqueeze(-1)], dim=-1)
396: 
397: 
398: def entrainer_lineaire(X: torch.Tensor, cibles: torch.Tensor, l2: float,
399:                        epochs: int, lr: float, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
400:     """Régression softmax linéaire par Adam pleine passe (déterministe CPU)."""
401:     torch.manual_seed(int(seed))
402:     n_feat = int(X.shape[1])
403:     n_cls = int(cibles.shape[1])
404:     W = torch.zeros((n_feat, n_cls), dtype=torch.float32, requires_grad=True)
405:     b = torch.zeros((n_cls,), dtype=torch.float32, requires_grad=True)
406:     opt = torch.optim.Adam([W, b], lr=float(lr))
407:     for _ in range(int(epochs)):
408:         logits
… [2837 caractères tronqués]
  ```


  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_routage_appris.py</path>
<type>file</type>
<content>
621: def entrainer_jeu(modele: ModeleDRVM, donnees: dict[str, Any],
622:                   type_features: str, k_selection: int = 2,
623:                   epochs: int = 250, lr: float = 0.05,
624:                   l2_candidats: tuple[float, ...] = (1e-4, 1e-2),
625:                   seed: int = 20261218) -> dict[str, Any]:
626:     """Entraîne une politique linéaire par bloc sur un jeu de features.
627: 
628:     Sélection de la régularisation L2 sur le dev ; le test n'est jamais lu ici.
629:     """
630:     ne = modele.ne
631:     Htr, Ltr = donnees["Htr"], donnees["Ltr"]
632:     Hdv, Ldv = donnees["Hdv"], donnees["Ldv"]
633:     Btr, Ptr = donnees["Btr"], donnees["Ptr"]
634:     Bdv, Pdv = donnees["Bdv"], donnees["Pdv"]
635:     Odv = donnees["Odv"]
636:     meilleur: dict[str, Any] = {"l2": None, "score_dev": -1.0, "Ws": None, "Bs": None}
637:     for l2 in l2_candidats:
638:         Ws, Bs = [], []
639:         for b in range(modele.nb):
640:             h = torch.from_numpy(Htr[:, b, :])
641:             if type_features == "etat":
642:                 X = 
… [2614 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|SCHEMA\\|SEEDS\\|seed\\|graine\\|perplexite\\|entrainer\\|PolitiqueApprise\\|eval_perplexite\\|FLUX\\|SEUIL' tools/a62_int4_robustesse_en2.py | head -90", "description": "Inspect prior A6.2 robustness script structure"}`

  ```
23:SEUIL_REL = 0.01
24:SEUIL_FLUX = 931_737.6
35:def verifier_prealable_corpus(chemin: pathlib.Path) -> dict | None:
53:def sha256_fichier(chemin: pathlib.Path) -> str:
61:def _charger_json_strict(chemin: pathlib.Path) -> dict:
67:def _refus_stderr(stderr: str) -> dict:
74:def _resultat_refus(cfg: dict, code: str, message: str, commande: list[str]) -> dict:
82:def _pct(valeur: float, reference: float) -> float | None:
86:def analyser_mesure(cfg: dict, chemin_json: pathlib.Path,
91:    ref = float(res["controle_f32_appris_top1"]["perplexite_test"])
92:    seuil = round(ref * (1.0 + SEUIL_REL), 6)
95:    ppl4 = float(r4["perplexite_test"])
102:    ppl2 = float(r2["perplexite_test"])
117:        negatifs.append("PORTE_NON_ATTEINTE_FLUX")
121:        negatifs.append("INCOHERENCE_SEUIL_QUALITE_CLI")
127:        negatifs.append("INCOHERENCE_SEUIL_RELATIF_CLI")
131:        verdict_nomme = "PORTE_NON_ATTEINTE_QUALITE_ET_FLUX"
135:        verdict_nomme = "PORTE_NON_ATTEINTE_FLUX"
144:    ppl_rand = r_rand.get("perplexite_test")
152:            "perplexite_test": ref,
158:            "perplexite_test": ppl4,
172:            "perplexite_test": ppl2,
178:            "perplexite_test": ppl_rand
… [629 caractères tronqués]
  ```

- **read** `{"file_path": "tools/a62_flux_int6.py", "offset": 354, "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_int6.py</path>
<type>file</type>
<content>
354: 
355: def _fidelite_apprise_test(modele: a62.ModeleDRVM, donnees_test: dict[str, np.ndarray],
356:                            pol: a62.PolitiqueApprise, k: int) -> dict[str, Any]:
357:     choix_blocs = []
358:     for b in range(modele.nb):
359:         h = torch.from_numpy(donnees_test["H"][:, b, :])
360:         feat = a62.features_etat(h, torch.from_numpy(donnees_test["P"]))
361:         ch = torch.topk(feat @ pol.Ws[b] + pol.Bs[b], int(k), dim=-1).indices.numpy()
362:         choix_blocs.append(ch.astype(np.int64))
363:     choix = np.concatenate(choix_blocs, axis=0)
364:     oracle = np.concatenate([donnees_test["O"][:, b, :] for b in range(modele.nb)], axis=0)
365:     return a62.fidelite(choix, oracle, int(k), modele.ne)
366: 
367: 
368: # --------------------------------------------------------------------- mesure
369: 
370: def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
371:             corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
372:             n_train: int = 2048, n_dev: int = 512, n_test: int = 1024,
373:             seq: int = 128, epochs: i
… [3852 caractères tronqués]
  ```

- **read** `{"file_path": "tools/a62_flux_int6.py", "limit": 80}`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_int6.py</path>
<type>file</type>
<content>
1: #!/usr/bin/env python3
2: """a62_flux_int6.py — A6.2 : quantification par groupes int6/int4 des experts.
3: 
4: Question : sur le petit MoE local `work/n2h/base-propre.drvm` (11,8 M paramètres,
5: 6 blocs, 8 experts, top-2), la quantification **par groupes** (int6 : 6 bits/paramètre,
6: échelle f32 par groupe de G poids, G ∈ {16, 32, 64} ; int4 : 4 bits, G=32) des
7: tenseurs d'experts (gate.weight/bias, up.weight/bias, down.weight par bloc) permet-elle
8: d'atteindre la porte « qualité égale, coût ÷10 » vs le routeur top-2 f32 (9 317 376 o/jeton,
9: seuil 931 737,6) ?
10: 
11: Dispositif identique à A6.2 / A6.2-flux-quant :
12:   * modèle `work/n2h/base-propre.drvm`, corpus `data/corpus_en_val.txt`, seq 128,
13:     tranches disjointes train 0..2048, dev 10000..10512, test 20000..21024 ;
14:   * politique linéaire apprise `etat` top-1 k=1, mêmes graines/hyperparamètres ;
15:   * PPL test en boucle fermée (`a62.eval_perplexite`) sur copie du modèle aux
16:     tenseurs d'experts quantifiés (routeur et `down.bias` restent f32) ;
17:   * coût : par tenseur et par expert,
… [2546 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,80p' tools/a62_int4_robustesse_en2.py; echo '---'; sed -n '430,570p' tools/a62_flux_int6.py", "description": "Read prior robustness script and flux_int6 evaluation block"}`

  ```
#!/usr/bin/env python3
"""A6.2 — orchestrateur mince de robustesse int4 groupé G=32 sur second corpus anglais.

Réutilise le CLI existant `tools/a62_flux_int6.py` sans le modifier. Vérifie le
préalable corpus, lance la mesure `data/wikitext2_test.txt`, puis le repli
`data/corpus_en.txt` seulement si le premier échoue ou est trop court. Recalcule
les portes sur la référence f32 du même run et agrège un JSON strict sans NaN/Inf.
"""
import argparse
import datetime
import hashlib
import json
import math
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLI = ROOT / "tools/a62_flux_int6.py"
OFFSETS = (0, 10_000, 20_000)
TAILLES = (2048, 512, 1024)
SEUIL_REL = 0.01
SEUIL_FLUX = 931_737.6
CONFIGS = (
    {"id": "W", "role": "principal", "corpus": "data/wikitext2_test.txt",
     "mesure": "mesure_wikitext2.json",
     "description": "second corpus anglais wikitext2_test.txt"},
    {"id": "E", "role": "second_choix", "corpus": "data/corpus_en.txt",
     "mesure": "mesure_corpus_en.json",
     "description": "repli corpus_en.txt (si le principal échoue ou est trop court)"},
)


def verifier_prealable_corpus(chemin: pathlib.Path) -> 
… [9720 caractères tronqués]
  ```

- **bash** `{"command": "ls tools/tests/test_a62_flux* 2>/dev/null; grep -n '^def \\|^class \\|subprocess\\|argparse\\|json_strict\\|ecrire_json' tools/tests/test_a62_flux_int6.py 2>/dev/null | head -60; echo '---json---'; ~/gpu-env/bin/python - <<'EOF'\nimport json\nfor f in ['reports/a6.2-int4-robustesse-en2. … [167 caractères tronqués]`

  ```
tools/tests/test_a62_flux_int6.py
tools/tests/test_a62_flux_quant.py
17:import subprocess
35:def _modele_synthetique(ne: int = 4, eh: int = 3, d: int = 5, nb: int = 2,
69:def _modele_reel():
76:class TestFormuleOctets(unittest.TestCase):
162:class TestQuantificationGroupes(unittest.TestCase):
243:class TestRefusJson(unittest.TestCase):
285:    def test_json_strict(self) -> None:
287:            a62.json_strict({"x": float("nan")})
289:            a62.json_strict({"x": [float("inf")]})
290:        texte = a62.json_strict({"ok": True, "x": 1.25})
296:            a62.ecrire_json_strict(chem, {"x": 1.0})
300:class TestCliMesure(unittest.TestCase):
313:            r = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
331:            self.assertTrue(c["json_strict"]["nan_rejete"])
332:            self.assertTrue(c["json_strict"]["inf_rejete"])
333:            self.assertTrue(c["json_strict"]["serialisation_stricte"])
---json---
reports/a6.2-int4-robustesse-en2.json ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'pre_enregistrement', 'commandes_pre_enregistrees', 'second_choix_execute', 'second_choix_raison', 'resultats', 'synthese', 'verdict_global', 'negatif
… [230 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'EOF'\nimport json\nd=json.load(open('reports/a6.2-flux-int6.json'))\nr=d['resultats']\nfor k in ['controle_f32_appris_top1','int4_g32_appris_top1','int2_g32_appris_top1','poids_aleatoires_appris_top1','controle_f32_oracle_top2']:\n    x=r[k]; print(k, x['perple … [589 caractères tronqués]`

  ```
controle_f32_appris_top1 32.2952 4658688 None False
int4_g32_appris_top1 32.4768 727920 None True
int2_g32_appris_top1 35.4535 436752 None False
poids_aleatoires_appris_top1 62.6681 4658688 None False
controle_f32_oracle_top2 35.987 9317376 None False
verdict {'reference_qualite': 'controle_f32_appris_top1', 'perplexite_reference_f32': 32.2952, 'seuil_qualite_ppl': 32.618152, 'seuil_qualite_formule': 'PPL_test <= 1.01 * 32.2952 = 32.618152', 'seuil_qualite_ppl_mesure': 32.618152, 'seuil_reduction_div10': 10.0, 'reference_cout_top2_f32_par_jeton': 9317376, 'reference_cout_dense_f32_par_jeton': 37269504, 'seuil_flux_div10_vs_top2_f32': 931737.6, 'candidats_groupes': ['int6_g16_appris_top1', 'int6_g32_appris_top1', 'int6_g64_appris_top1', 'int4_g32_appris_top1'], 'candidats_porte_atteinte_vs_top2_f32': ['int4_g32_appris_top1'], 'candidats_porte_qualite': ['int6_g16_appris_top1', 'int6_g32_appris_top1', 'int6_g64_appris_top1', 'int4_g32_appris_top1'], 'candidats_porte_flux_div10_vs_top2_f32': ['int4_g32_appris_top1'], 'porte_div10_atteinte_vs_top2_f32': True, 'porte_div10_atteinte_vs_dense_f32': True, 'meilleur_regime_porte_atteinte': 'int4_g32_appris_top1', 'meilleur_regime_qualite_eg
… [5800 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '463,500p' tools/a62_routage_appris.py; echo '--- eval ---'; sed -n '537,620p' tools/a62_routage_appris.py; echo '--- files ---'; head -c 400 reports/a6.2-int4-robustesse-en2.json", "description": "Read policy oracle, fidelity, perplexity functions"}`

  ```
inconnus = sorted({int(v) for v in vus if int(v) not in self.octets_train})
            if inconnus:
                raise RefusRouteur("HORS_DOMAINE_BYTE_INCONNU",
                                   f"octet(s) jamais vus en train : {inconnus[:5]}")
        else:
            normes = feat[:, :self.d_model].norm(dim=-1)
            if float(normes.max()) > self.seuil_norme:
                raise RefusRouteur("HORS_DOMAINE_NORME",
                                   f"norme max {float(normes.max()):.3f} > seuil {self.seuil_norme:.3f}")

    def logits(self, bloc: int, h: torch.Tensor, ids: torch.Tensor,
               pos_norm: torch.Tensor) -> torch.Tensor:
        feat = self._features(h, ids, pos_norm)
        # En évaluation, seuls les refus numériques sont bloquants : un octet
        # inconnu du train donne un vecteur one-hot nul (poids jamais entraînés),
        # et le refus hors domaine reste disponible via verifier_entree().
        self.verifier_numerique(feat)
        return feat @ self.Ws[int(bloc)] + self.Bs[int(bloc)]

    def choisir(self, bloc: int, h: torch.Tensor, ids: torch.Tensor,
                router: torch.Tensor, k: int) -> torch.Tensor:
        del router
 
… [4613 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '968,1010p' tools/a62_flux_int6.py; echo '--- flux_groupe ---'; sed -n '216,300p' tools/a62_flux_int6.py", "description": "Read CLI and grouped flux functions"}`

  ```
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="A6.2 — flux d'experts quantifié par groupes (int6/int4)")
    ap.add_argument("--mesure", action="store_true", help="lance la mesure complète")
    ap.add_argument("--json", type=pathlib.Path, default=None,
                    help="écrit le JSON strict (ex. reports/a6.2-flux-int6.json)")
    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
    ap.add_argument("--n-train", type=int, default=2048)
    ap.add_argument("--n-dev", type=int, default=512)
    ap.add_argument("--n-test", type=int, default=1024)
    ap.add_argument("--seq", type=int, default=128)
    ap.add_argument("--epochs", type=int, default=250)
    ap.add_argument("--lr", type=float, default=0.05)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--seed", type=int, default=20261218)
    ap.add_argument("--boot", type=int, default=1000)
    args = ap.parse_args(argv)
    if not args.mesure and args.json is None:
        ap.print_help()
        return 0
    try:
        r = mesurer(modele_chemin=args.modele
… [5267 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'MODELE_DEFAUT\\|CORPUS_DEFAUT' tools/a62_routage_appris.py | head; sed -n '356,388p' tools/a62_routage_appris.py; sed -n '500,516p' tools/a62_routage_appris.py; echo '--- rapport head ---'; sed -n '1,55p' reports/rapport-a6.2-flux-int6.md", "description": "Read constants, split … [39 caractères tronqués]`

  ```
72:MODELE_DEFAUT = RACINE / "work/n2h/base-propre.drvm"
73:CORPUS_DEFAUT = RACINE / "data/corpus_en_val.txt"
206:    def charger(cls, chemin: str | pathlib.Path = MODELE_DEFAUT,
700:def mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,
701:            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,
1191:    ap.add_argument("--modele", type=pathlib.Path, default=MODELE_DEFAUT)
1192:    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAUT)
def decouper_slices(corpus: bytes, n_train: int, n_dev: int, n_test: int,
                    offsets: tuple[int, int, int] = (0, 10_000, 20_000)) -> dict[str, Any]:
    """Découpe trois tranches disjointes et vérifie la fuite = 0."""
    specs = {
        "train": (int(offsets[0]), int(offsets[0]) + int(n_train)),
        "dev": (int(offsets[1]), int(offsets[1]) + int(n_dev)),
        "test": (int(offsets[2]), int(offsets[2]) + int(n_test)),
    }
    fuite = 0
    noms = list(specs)
    for i in range(len(noms)):
        for j in range(i + 1, len(noms)):
            a0, a1 = specs[noms[i]]
            b0, b1 = specs[noms[j]]
            fuite += max(0, min(a1, b1) - max(a0, b0))
    if fuite:
        raise ValueError(f"tranches qu
… [6984 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'EOF'\nimport json\nd=json.load(open('reports/a6.2-flux-int6.json'))\nr=d['resultats']['int4_g32_appris_top1']\nprint('fidelite', r['fidelite_apprise_test'])\nprint('flux', r['flux']['octets_experts_par_jeton'], r['reduction_flux_vs_top2_f32'])\nprint('dispositi … [130 caractères tronqués]`

  ```
fidelite {'exactitude_top1': 0.993, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None}
flux 727920 12.8
dispositif {"modele": {"chemin": "work/n2h/base-propre.drvm", "octets_fichier": 47278428, "sha256": "4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880", "n_blocks": 6, "n_experts": 8, "top_k_oracle": 2, "d_model": 224, "expert_hidden": 288, "n_heads": 4, "kwta": 0.25, "fenetre": 256, "parametres_experts_par_expert_et_par_bloc": [194112, 194112, 194112, 194112, 194112, 194112], "parametres_par_expert_total": 1164672, "tenseurs_experts_quantifies": ["ffn.gate.weight", "ffn.gate.bias", "ffn.up.weight", "ffn.up.bias", "ffn.down.weight"], "tenseurs_partages_non_quantifies": ["router.weight", "router.bias", "down.bias"]}, "corpus": {"chemin": "data/corpus_en_val.txt", "octets_fichier": 2032162, "seq": 128, "n_train_jetons": 2048, "n_dev_jetons": 512, "n_test_jetons": 1024, "offsets_octets": {"train": [0, 2048], "dev": [10000, 10512], "test": [20000, 21024]}, "tailles_octets": {"train": 2048, "dev": 512, "test": 1024}, "fuite_octets": 0, "sha256": {"train": "9082ddb265ced407a3e45b5b70fb66
  ```

- **bash** `{"command": "sed -n '141,184p' tools/a62_routage_appris.py; date -I", "description": "Check strict JSON helper and current date"}`

  ```
def flux_par_jeton(octets_bloc: list[int], k: int) -> int:
    """Octets d'experts routés par jeton : k experts par bloc × E_bloc."""
    if k < 1:
        raise ValueError("k doit être >= 1")
    return int(k) * int(sum(int(x) for x in octets_bloc))


def verifier_budget(k: int, budget: int) -> dict[str, Any]:
    """Statut de respect d'un budget en experts par jeton et par bloc."""
    return {
        "budget_experts_par_jeton_par_bloc": int(budget),
        "k": int(k),
        "statut": "RESPECTE" if int(k) <= int(budget) else "NON_RESPECTE",
    }


# --------------------------------------------------------------------------- JSON strict

def _verifie_fini(v: Any, chemin: str = "racine") -> None:
    if isinstance(v, float):
        if not math.isfinite(v):
            raise ValueError(f"valeur non finie interdite dans le JSON strict : {chemin}={v!r}")
    elif isinstance(v, dict):
        for k, x in v.items():
            _verifie_fini(x, f"{chemin}.{k}")
    elif isinstance(v, (list, tuple)):
        for i, x in enumerate(v):
            _verifie_fini(x, f"{chemin}[{i}]")


def json_strict(donnees: dict[str, Any]) -> str:
    """Sérialise en JSON strict : aucun NaN/Inf, er
… [454 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'def charger\\|def __init__\\|self.nb\\|self.ne\\|self.d_model' tools/a62_routage_appris.py | head -20; ls work/n2h/base-propre.drvm", "description": "Check model attributes and existence"}`

  ```
83:    def __init__(self, code: str, message: str = "") -> None:
187:    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
197:        self.ne = int(self.cfg["n_experts"])
198:        self.nb = int(self.cfg["n_blocks"])
200:        self.d_model = int(self.cfg["d_model"])
202:        if int(self.t["blocks.0.ffn.router.weight"].shape[0]) != self.ne:
206:    def charger(cls, chemin: str | pathlib.Path = MODELE_DEFAUT,
269:        ne, eh = self.ne, self.expert_hidden
304:            for i in range(self.nb):
425:    def __init__(self, type_features: str, Ws: list[torch.Tensor], Bs: list[torch.Tensor],
432:        self.ne = int(ne)
433:        self.d_model = int(d_model)
451:        attendu = (self.d_model + 1) if self.type_features == "etat" else (256 + 1)
468:            normes = feat[:, :self.d_model].norm(dim=-1)
work/n2h/base-propre.drvm
  ```

- **bash** `{"command": "sed -n '96,110p' tools/a62_flux_quant.py; grep -n 'SUFFIXES_EXPERTS' tools/a62_flux_quant.py | head -3; sed -n '187,205p' tools/a62_routage_appris.py", "description": "Verify refus attributes, expert suffixes, model attributes"}`

  ```
class RefusQuant(Exception):
    """Refus nommé d'une entrée / schéma de quantification invalide."""

    def __init__(self, code: str, message: str = "") -> None:
        super().__init__(f"{code}{(': ' + message) if message else ''}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------- formules

def tenseurs_experts_par_bloc(modele: a62.ModeleDRVM) -> list[list[str]]:
    return [[f"blocks.{b}.{s}" for s in SUFFIXES_EXPERTS] for b in range(modele.nb)]


62:SUFFIXES_EXPERTS = (
108:    return [[f"blocks.{b}.{s}" for s in SUFFIXES_EXPERTS] for b in range(modele.nb)]
454:    nom_det = f"blocks.0.{SUFFIXES_EXPERTS[0]}"
    def __init__(self, manifest: dict[str, Any], tenseurs: dict[str, np.ndarray],
                 device: str = "cpu") -> None:
        self.manifest = manifest
        self.cfg = dict(manifest["model"]["architecture"])
        self.device = torch.device(device)
        self.t = {k: torch.from_numpy(np.ascontiguousarray(v)).to(
                      device=self.device, dtype=torch.float32)
                  for k, v in tenseurs.items()}
        self.octets_experts_bloc = octets_experts_par_b
… [540 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing the experiment script in small chunks, then running the full measurement.

- **write** `{"file_path": "tools/a62_flux_int6_graine.py", "content": "#!/usr/bin/env python3\n\"\"\"a62_flux_int6_graine.py — A6.2 : robustesse int4 G=32 à la graine réelle.\n\nQuestion : la porte « qualité égale (PPL test int4 <= 1,01 x PPL f32 du même\nseed), coût ÷10 (flux <= 931 737,6 o/jeton) » tient-elle … [2128 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/a62_flux_int6_graine.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n# --------------------------------------------------------- validation / refus\n\ndef valider_seeds(seeds: Any) -> tuple[int, ...]:\n    if not isinstance(seeds, (list, tuple)) or len(seeds) == 0:\n        raise RefusGraine(\"SEEDS_VIDES\", \ … [2995 caractères tronqués]`

  ```
137 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\ndef entrainer_jeu_graine(modele: a62.ModeleDRVM, donnees: dict[str, Any],\n                         epochs: int = EPOCHS_DEFAUT, lr: float = LR_DEFAUT,\n                         l2_candidats: tuple[float, ...] = L2_CANDIDATS,\n                … [2870 caractères tronqués]`

  ```
194 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\ndef fidelite_test(donnees_test: dict[str, np.ndarray], pol: a62.PolitiqueApprise,\n                  k: int, ne: int) -> dict[str, Any]:\n    choix_blocs = []\n    for b in range(len(pol.Ws)):\n        h = torch.from_numpy(donnees_test[\"H\"] … [2613 caractères tronqués]`

  ```
253 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n# ------------------------------------------------------------ contrôles\n\ndef controler_refus() -> dict[str, Any]:\n    essais = [\n        (\"seeds_vides\", lambda: valider_seeds([])),\n        (\"seeds_dupliques\", lambda: valider_seeds([ … [2948 caractères tronqués]`

  ```
319 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n# --------------------------------------------------------------------- mesure\n\ndef mesurer(modele_chemin: pathlib.Path = MODELE_DEFAUT,\n            corpus_chemin: pathlib.Path = CORPUS_DEFAUT,\n            n_train: int = TAILLES_DEFAUT[0] … [3236 caractères tronqués]`

  ```
380 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    graines: list[dict[str, Any]] = []\n    poids: dict[int, tuple[list[torch.Tensor], list[torch.Tensor]]] = {}\n    for seed in seeds_t:\n        ent = entrainer_jeu_graine(modele, donnees, ep, lrf, tuple(l2_candidats),\n                    … [2255 caractères tronqués]`

  ```
424 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    seed_det = int(seeds_t[0])\n    ent_det = entrainer_jeu_graine(modele, donnees, ep, lrf, tuple(l2_candidats),\n                                   seed_det, ech)\n    ev_det = evaluer_politique(ctx, ent_det[\"Ws\"], ent_det[\"Bs\"])\n    W … [2614 caractères tronqués]`

  ```
476 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    l2_perm = float(g0[\"l2_selectionnee\"])\n    ent_perm = entrainer_permute_graine(modele, donnees, l2_perm, ep, lrf,\n                                        seed_det, ech)\n    ev_perm = evaluer_politique(ctx, ent_perm[\"Ws\"], ent_perm[ … [1670 caractères tronqués]`

  ```
510 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    n = len(graines)\n    gagnantes = [g[\"seed\"] for g in graines if g[\"porte_atteinte_qualite_et_flux\"]]\n    qualite_ok = [g[\"seed\"] for g in graines\n                  if g[\"qualite_int4_ok_vs_f32_meme_seed\"]]\n    flux_ok_all = al … [2866 caractères tronqués]`

  ```
566 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    sha_apres = hashlib.sha256(modele_p.read_bytes()).hexdigest()\n    empreinte_apres = empreinte_modele(modele)\n    controle_refus = controler_refus()\n    controle_strict = controler_json_strict()\n    taille_reduite = bool(\n        (int … [3295 caractères tronqués]`

  ```
629 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\n    if len(gagnantes) == n:\n        prochaine_action = (\n            \"Tester la robustesse de graine sur d'autres corpus (wikitext2, FR) et avec \"\n            \"calibration/QAT, mesurer latence/coût réel, puis transposer au 30B.\")\n     … [2652 caractères tronqués]`

  ```
685 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\ndef _resume_texte(r: dict[str, Any]) -> str:\n    s = r[\"synthese\"]\n    disp = r[\"dispositif\"]\n    controles = r[\"controles\"]\n    lignes = [\n        f\"A6.2 int4 G=32 graine réelle — {s['verdict_nomme']} ({s['taux_reussite']})\",\n  … [2579 caractères tronqués]`

  ```
727 tools/a62_flux_int6_graine.py
  ```

- **bash** `{"command": "cat >> tools/a62_flux_int6_graine.py <<'PY'\ndef main(argv: list[str] | None = None) -> int:\n    ap = argparse.ArgumentParser(\n        description=\"A6.2 — int4 G=32 avec graine réelle (politique à init aléatoire)\")\n    ap.add_argument(\"--mesure\", action=\"store_true\", help=\"lan … [2575 caractères tronqués]`

  ```
777 tools/a62_flux_int6_graine.py
COMPILE_OK
  ```

### 🤖 Assistant

⏵ Running the full 3-seed experiment on CPU.

- **bash** `{"command": "time ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json", "description": "Run full seed-variability measurement", "timeoutMs": 300000}`

  ```
A6.2 int4 G=32 graine réelle — POSITIF_GRAINE_3_SUR_3 (3/3)
  modèle /home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2h/base-propre.drvm · corpus /home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_en_val.txt · seq 128
  politique etat top-1 init aléatoire 0.01 · seeds [0, 1, 2] · epochs 250 · lr 0.05
  flux int4_g32 = 727920 o/jeton (seuil 931737.6)
  seed      L2  fid_t1   PPL f32  PPL int4   écart%  PPL int2  porte
     0   1e-04  0.9930   32.2777   32.3338   +0.174   35.3948    OUI
     1   1e-04  0.9928   32.3484   32.3643   +0.049   35.5061    OUI
     2   1e-04  0.9774   31.8656   31.9996   +0.421   35.3325    OUI
  stabilité PPL f32 [31.8656 ; 32.3484] étendue 0.4828 · PPL int4 [31.9996 ; 32.3643] étendue 0.3647
  fidélité top-1 [0.9774 ; 0.993] · poids distincts 3/3 · L2 {'0': 0.0001, '1': 0.0001, '2': 0.0001}
  déterminisme (seed 0) : True (écart poids 0.0, écart PPL 0.0)
  contrôle int2 toutes graines chute=True · étiquettes permutées : PPL f32 34.4075 (fid 0.1896), échec confirmé=True
  original intact=True · refus nommés=True · JSON strict=True · durée 29.614 s
  JSON strict : reports/a6.2-int4-graine-reelle.json
[stderr]

real	0m32,249s
user	0m33,975s
sy
… [10 caractères tronqués]
  ```

- **bash** `{"command": "~/gpu-env/bin/python - <<'EOF'\nimport json\nd=json.load(open('reports/a6.2-int4-graine-reelle.json'))\nprint('keys', list(d.keys()))\nprint('date', d['date'], 'duree', d['duree_mesure_s'])\nfor g in d['resultats_par_graine']:\n    print(g['seed'], g['l2_selectionnee'], g['score_dev'],  … [979 caractères tronqués]`

  ```
keys ['schema', 'version', 'date', 'ligne', 'titre', 'dispositif', 'pre_enregistrement', 'resultats_par_graine', 'synthese', 'controles', 'limites', 'prochaine_action', 'duree_mesure_s', 'fichiers']
date 2026-12-18 duree 29.614
0 0.0001 0.9954 {'0.0001': 0.9954, '0.01': 0.8678} {'exactitude_top1': 0.993, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None} 32.2777 32.3338 35.3948 32.600477 0.174 0.00173 True
1 0.0001 0.9961 {'0.0001': 0.9961, '0.01': 0.861} {'exactitude_top1': 0.9928, 'recouvrement_top2': 0.4998, 'exactitude_ensemble_top2': None} 32.3484 32.3643 35.5061 32.671884 0.049 0.00049 True
2 0.0001 0.9821 {'0.0001': 0.9821, '0.01': 0.8714} {'exactitude_top1': 0.9774, 'recouvrement_top2': 0.4992, 'exactitude_ensemble_top2': None} 31.8656 31.9996 35.3325 32.184256 0.421 0.00419 True
synthese {
 "verdict_nomme": "POSITIF_GRAINE_3_SUR_3",
 "porte_atteinte_globalement": true,
 "graines_porte_atteinte": [
  0,
  1,
  2
 ],
 "graines_qualite_ok": [
  0,
  1,
  2
 ],
 "taux_reussite": "3/3",
 "stabilite": {
  "ppl_f32_min": 31.8656,
  "ppl_f32_max": 32.3484,
  "ppl_f32_etendue": 0.4828,
  "ppl_int4_min": 31.9996,
  "ppl_int4_max": 32.3643,
  "ppl_int4_etendue": 0.3647,
 
… [3556 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Writing lightweight unit and CLI tests for the seed experiment.

- **write** `{"file_path": "tools/tests/test_a62_flux_int6_graine.py", "content": "\"\"\"Tests rapides (<30 s) de A6.2 — int4 G=32 à la graine réelle.\n\nCouvre :\n  * initialisation aléatoire de la politique linéaire : déterminisme par graine,\n    variabilité entre graines, différence avec l'init zéro de a62,  … [4325 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_a62_flux_int6_graine.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

- **bash** `{"command": "cat >> tools/tests/test_a62_flux_int6_graine.py <<'PY'\n\n    def test_cli_mesure_bornee_tmpdir(self) -> None:\n        modele = RACINE / \"work/n2h/base-propre.drvm\"\n        corpus = RACINE / \"data/corpus_en_val.txt\"\n        if not modele.exists() or not corpus.exists():\n         … [3954 caractères tronqués]`

  ```
168 tools/tests/test_a62_flux_int6_graine.py
COMPILE_OK
  ```

- **bash** `{"command": "time ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v", "description": "Run the new unit and CLI tests", "timeoutMs": 180000}`

  ```
[stderr]
test_init_aleatoire_determinisme_et_variabilite (tools.tests.test_a62_flux_int6_graine.TestEntrainementGraine.test_init_aleatoire_determinisme_et_variabilite) ... ok
test_pre_enregistrement_et_controles (tools.tests.test_a62_flux_int6_graine.TestEntrainementGraine.test_pre_enregistrement_et_controles) ... ok
test_refus_hors_plan (tools.tests.test_a62_flux_int6_graine.TestEntrainementGraine.test_refus_hors_plan) ... ok
test_cli_mesure_bornee_tmpdir (tools.tests.test_a62_flux_int6_graine.TestFluxEtCli.test_cli_mesure_bornee_tmpdir) ... ok
test_flux_int4_g32_modele_reel (tools.tests.test_a62_flux_int6_graine.TestFluxEtCli.test_flux_int4_g32_modele_reel) ... ok

----------------------------------------------------------------------
Ran 5 tests in 7.251s

OK

real	0m9,552s
user	0m16,344s
sys	0m1,309s
  ```

### 🤖 Assistant

⏵ Checking the workspace diff is limited to the authorized files.

- **bash** `{"command": "git status --short; ls -la reports/a6.2-int4-graine-reelle.json work/a62-graine-reelle/", "description": "Verify only authorized files changed"}`

  ```
M AGENTS.md
 M docs/pilotage/backlog/R21-memoire-travail-gist.md
 M docs/pilotage/backlog/R44-encodeur-visuel.md
 M reports/README.md
?? reports/a6.2-int4-graine-reelle.json
?? tools/a62_flux_int6_graine.py
?? tools/tests/test_a62_flux_int6_graine.py
-rw-r--r--. 1 stephane stephane 12614 18 déc 12:49 reports/a6.2-int4-graine-reelle.json

work/a62-graine-reelle/:
total 8
drwxr-xr-x. 1 stephane stephane   66 18 déc 12:49 .
drwxr-xr-x. 1 stephane stephane 8514 18 déc 12:48 ..
-rw-r--r--. 1 stephane stephane  798 18 déc 12:48 pre_enregistrement.json
-rw-r--r--. 1 stephane stephane 1138 18 déc 12:49 resume.txt
[stderr]
warning: could not open directory '.AGENTS.md.1408358.ca37cf75-698f-47bc-8008-e7b318293f2a.tmpdir/': No such file or directory
  ```

### 👤 Utilisateur

<system-reminder>
Updated instructions from: AGENTS.md

This file changed after it was loaded. Use the following content instead of the previously loaded instructions from this file.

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

### 🤖 Assistant

⏵ Writing the verdict report with the pre-registered figures and controls.

- **write** `{"file_path": "reports/rapport-a6.2-int4-graine-reelle.md", "content": "# A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3**\n- **Chiffre** : pour les 3 graines (0, 1, 2), la qualité int4 G=32 reste **≤ 1,01 × la PPL f32 du même seed** et le … [7508 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-int4-graine-reelle.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Final validation of the report, strict JSON, and tests.

- **bash** `{"command": "sed -n '1,10p' reports/rapport-a6.2-int4-graine-reelle.md | nl -ba; echo '--- json strict ---'; ~/gpu-env/bin/python - <<'EOF'\nimport json\ndef rej(x): raise ValueError(x)\nd=json.load(open('reports/a6.2-int4-graine-reelle.json'), parse_constant=rej)\nprint(d['schema'], d['synthese'][' … [561 caractères tronqués]`

  ```
1	# A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3**
     2	- **Chiffre** : pour les 3 graines (0, 1, 2), la qualité int4 G=32 reste **≤ 1,01 × la PPL f32 du même seed** et le flux vaut **727 920 o/jeton ≤ 931 737,6** → **verdict pré-enregistré POSITIF_GRAINE_3_SUR_3** ; aucun négatif nommé.
     3	- **Chiffre par seed** : seed 0 PPL f32 **32,2777** / int4 **32,3338** (écart **+0,174 %**, seuil 32,600477) ; seed 1 **32,3484** / **32,3643** (+0,049 %, seuil 32,671884) ; seed 2 **31,8656** / **31,9996** (+0,421 %, seuil 32,184256).
     4	- **Mesure** : `~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json` → **29,614 s** (CPU, 1 thread), JSON strict sans NaN/Inf ; tests **5 verts** en **7,251 s** (`~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v`).
     5	- **Dispositif** : `work/n2h/base-propre.drvm` (11,8 M, 6 blocs, 8 experts), corpus `data/corpus_en_val.txt`, splits disjoints 0..2048 / 10000..10512 / 20000..21024 (fuite 0), seq 128, politique linéaire `etat` top-1, **init aléatoire `0.01 * torch.randn(..., generator=g)`**, 250 époques, lr 0,05
… [2593 caractères tronqués]
  ```

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "A6.2 int4 G=32 graine réelle terminé : POSITIF_GRAINE_3_SUR_3 (critère pré-enregistré).\n- Politique linéaire `etat` top-1 réentraînée avec init aléatoire W,b = 0.01*randn(generator=g), torch.manual_seed(seed), seeds 0/1/2, mêmes hyper … [2095 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. fait — POSITIF_GRAINE_3_SUR_3 : int4 G=32 tient sur les 3 seeds (0,1,2) avec politique à init aléatoire 0,01 ; PPL f32/int4 : 32,2777/32,3338 (+0,174 %), 32,3484/32,3643 (+0,049 %), 31,8656/31,9996 (+0,421 %) ; flux 727 920 ≤ 931 737,6 o/jeton.
2. fichiers — tools/a62_flux_int6_graine.py ; tools/tests/test_a62_flux_int6_graine.py ; reports/rapport-a6.2-int4-graine-reelle.md ; reports/a6.2-int4-graine-reelle.json ; work/a62-graine-reelle/ (pre_enregistrement.json, resume.txt).
3. mesure — ~/gpu-env/bin/python tools/a62_flux_int6_graine.py --mesure --json reports/a6.2-int4-graine-reelle.json → 29,614 s, JSON strict OK ; tests : ~/gpu-env/bin/python -m unittest tools.tests.test_a62_flux_int6_graine -v → 5 tests OK en 7,251 s.
4. contrôle négatif — int2 G=32 : PPL 35,3948/35,5061/35,3325 (chute confirmée 3/3) ; étiquettes permutées : fidélité 0,1896, PPL f32 34,4075 (+6,598 % vs seuil 32,600477), échec confirmé ; déterminisme seed 0 : écart poids 0,0, PPL 32,2777 deux fois.
5. ce qui pourrait le rendre faux — 3 seeds seulement, init faible 0,01 (politiques proches), un corpus anglais, 1 024 jetons test, PTQ sans calibration, flux compté en octets.
6. limites — petit modèle local 11,8 M uniquement, pas de FR/wikitext2 ni 30B, pas de latence matérielle.
7. prochaine action — tester la robustesse de graine sur wikitext2/FR, avec calibration/QAT, puis transposer au 30B.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : A6.2 int4 G=32 : graine réelle testée (init aléatoire 0,01, seeds 0/1/2) — porte tenue 3/3 (PPL int4 31,9996–32,3643 vs f32 31,8656–32,3484, écart ≤0,42 %, flux 727 920 ≤ 931 737,6) ; contrôles int2/étiquettes permutées et déterminisme OK ; JSON+rapport créés, aucun commit.
9. commit — aucun (aucun git add, aucun fichier existant modifié).
10. blocage — aucun.

