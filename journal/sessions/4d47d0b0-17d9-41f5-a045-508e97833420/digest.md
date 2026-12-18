# Session DSH — relecture

- identifiant : `4d47d0b0-17d9-41f5-a045-508e97833420`
- dossier : `/home/stephane/Data13TB/stephane/GitHub/Qtrinet`
- créée : 2026-12-18 11:40:02
- agent : standard


## Tour 1

### 👤 Utilisateur

Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance 45 min. **RÈGLE ANTI-DÉBORDEMENT** : écris par blocs ≤ 80 lignes, exécute tôt ; ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n 'a,bp'`), n'ouvre aucun gros JSON/npz avec read (python -c pour clés). CPU uniquement.

OBJECTIF (N6.6f/v14, suite des pièces 1–3 déjà livrées : `reports/rapport-chef-v14-checkpoint.md`, `reports/rapport-adaptateur-v14-mots.md`, `reports/rapport-calibration-v14.md` — lis seulement leurs 20 premières lignes) : mesurer un **proxy de bout en bout** sur les 3 articles DUDH français (art. 1–3 de `data/udhr/_fra.txt`) : états natifs fins-de-mots (déjà dans `work/adaptateur-v14/etats-fins-mots-dudh.npz`, ou recalcule via `tools/adaptateur_v14_mots.py`) → **chef MLP torch sérialisé** `reports/chef-v14-mlp-torch.npz` + `.meta.json` (5 folds ; applique les 5 folds et moyenne les prédictions normalisées, ou documente le choix) → **tête de calibration** `tools/calibration_v14.py` (degrés normalisés, couverture, inconnu, confiance, statut_l3 à τ=0,01) → comparaison au **lexique** `reports/lexique-v14-30k.npz` sur les mêmes mots/paires (couverture, inconnu, concentration/confiance, statut_l3, corrélation/MRR si paires alignées disponibles) ; donne aussi les limites (n≈53 paires couvertes, 3 articles). Contrôles négatifs : poids/checkpoint aléatoires ou permutés (prédictions non triviales), texte mélangé → couverture 0/inconnu, sha256 altéré refusé, déterminisme, JSON strict. Ne prétends pas que le chef bat le lexique (il est sous) ni que l'intégration est faite ; mesure et nomme l'écart.

FICHIERS AUTORISÉS (aucun autre) : créer `tools/proxy_v14.py`, `tools/tests/test_proxy_v14.py`, `reports/rapport-proxy-v14-chef.md`, `reports/proxy-v14-chef.json`, `work/proxy-v14/`. Ne modifie aucun fichier existant, ne commite pas, pas de git add. Utilise `python3` ou `work/venv-torch/bin/python` (numpy/CPU ; pas besoin de torch si tu recharges le npz en numpy).

LIVRABLE : outil + tests verts + fiche verdict (10 premières lignes : chiffre, mesure, dispositif, contrôle négatif, ce qui pourrait le rendre faux) + JSON strict.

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

⏵ Inspection des pièces 1–3 et des artefacts existants

- **bash** `{"command": "for f in reports/rapport-chef-v14-checkpoint.md reports/rapport-adaptateur-v14-mots.md reports/rapport-calibration-v14.md; do echo \"=== $f ===\"; head -20 \"$f\"; done", "description": "Lire les 20 premières lignes des rapports"}`

  ```
=== reports/rapport-chef-v14-checkpoint.md ===
# Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé

Date : 2026-12-18 · pièce **N6.6f/v14 pièce 1** · statut : **sous le lexique, non intégré**.

## Verdict

Le chef v14 MLP torch (384→64→14, ReLU, dropout 0,2, arrêt précoce, 5 folds, graine 0) est sérialisé dans un `.npz` compact avec `.meta.json` (sha256, hyperparamètres, scalers, métriques par fold). Le rechargement sans torch reproduit les prédictions d'entraînement (écart max absolu 1.509e-07 ≤ tolérance 1.0e-05 ; moyenne 8.264e-09 ≤ 1.0e-06) et les métriques par fold et agrégées (égalité exacte après arrondi à 4 décimales).

**Le chef reste sous le lexique et n'est pas intégré** : MRR MLP torch 0,0209 (corr. +0.0878) < lexique 0,0262 (corr. +0.1617), écart MRR 0,0053. Le MLP bat le ridge (0,0183) et le nul (0,0168) mais pas l'instrument lexique.

## Chiffres et dispositif

| lecture | MRR moyen | écart | corr. moyenne |
|---|---:|---:|---:|
| lexique | 0,0262 | 0,0027 | +0.1617 |
| ridge | 0,0183 | 0,0009 | +0.1046 |
| mlp_torch | 0,0209 | 0,0029 | +0.0878 |
| mlp_torch_nul | 0,0168 | 0,0015 | — |

- Dispositif : 2000 paires, features `Z_mots` (384), 5 folds, grain
… [6815 caractères tronqués]
  ```

- **bash** `{"command": "ls -la work/adaptateur-v14/ reports/chef-v14-mlp-torch.npz reports/chef-v14-mlp-torch.meta.json reports/lexique-v14-30k.npz tools/calibration_v14.py tools/adaptateur_v14_mots.py data/udhr/_fra.txt 2>&1; ls tools/tests/ | head -30; echo \"--- python\"; python3 -c \"import numpy; print(nu … [124 caractères tronqués]`

  ```
-rw-r--r--. 1 stephane stephane   9734 17 oct 23:49 data/udhr/_fra.txt
-rw-r--r--. 1 stephane stephane 122593 18 déc 11:28 reports/chef-v14-mlp-torch.meta.json
-rw-r--r--. 1 stephane stephane 509505 18 déc 11:28 reports/chef-v14-mlp-torch.npz
-rw-r--r--. 1 stephane stephane 856713 28 nov 13:07 reports/lexique-v14-30k.npz
-rw-------. 1 stephane stephane  37476 18 déc 11:35 tools/adaptateur_v14_mots.py
-rw-------. 1 stephane stephane  38956 18 déc 11:37 tools/calibration_v14.py

work/adaptateur-v14/:
total 512
drwxr-xr-x. 1 stephane stephane     82 18 déc 11:34 .
drwxr-xr-x. 1 stephane stephane   8154 18 déc 11:37 ..
-rw-r--r--. 1 stephane stephane 482028 18 déc 11:37 etats-fins-mots-dudh.npz
-rw-r--r--. 1 stephane stephane  37381 18 déc 11:37 mesure-copie.json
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
test_a62_flux_quant.py
test_a62_routage_appris.py
test_adaptateur_v14_mots.py
test_banc_palier1_v4.py
test_banc_performance
… [294 caractères tronqués]
  ```

- **bash** `{"command": "for f in work/adaptateur-v14/etats-fins-mots-dudh.npz reports/lexique-v14-30k.npz reports/chef-v14-mlp-torch.npz; do echo \"=== $f ===\"; python3 -c \"\nimport numpy as np,sys\nd=np.load('$f',allow_pickle=True)\nfor k in d.files:\n    a=d[k]\n    print(k, a.shape, a.dtype)\n\" 2>&1 | he … [59 caractères tronqués]`

  ```
=== work/adaptateur-v14/etats-fins-mots-dudh.npz ===
X (150, 384) float64
spans_octets (150, 2) int32
indices_etats (150,) int32
article (150,) int16
mots (150,) <U14
apparie_decomp (150,) bool
lexique_couvert (150,) bool
Y_lexique (150, 14) float32
=== reports/lexique-v14-30k.npz ===
poids (22999, 14) float16
mots (212237,) uint8
=== reports/chef-v14-mlp-torch.npz ===
f0_w1 (64, 384) float32
f0_b1 (64,) float32
f0_w2 (14, 64) float32
f0_b2 (14,) float32
f0_x_mean (384,) float64
f0_x_std (384,) float64
f1_w1 (64, 384) float32
f1_b1 (64,) float32
f1_w2 (14, 64) float32
f1_b2 (14,) float32
f1_x_mean (384,) float64
f1_x_std (384,) float64
f2_w1 (64, 384) float32
f2_b1 (64,) float32
f2_w2 (14, 64) float32
f2_b2 (14,) float32
f2_x_mean (384,) float64
f2_x_std (384,) float64
f3_w1 (64, 384) float32
f3_b1 (64,) float32
f3_w2 (14, 64) float32
f3_b2 (14,) float32
f3_x_mean (384,) float64
f3_x_std (384,) float64
f4_w1 (64, 384) float32
f4_b1 (64,) float32
f4_w2 (14, 64) float32
f4_b2 (14,) float32
f4_x_mean (384,) float64
f4_x_std (384,) float64
  ```

- **bash** `{"command": "cat reports/chef-v14-mlp-torch.meta.json 2>&1 | head -80; echo \"=== fra head ===\"; head -c 800 data/udhr/_fra.txt; echo; wc -l data/udhr/_fra.txt", "description": "Lire méta du chef et début du texte DUDH"}`

  ```
{
 "schema": "drave.chef-v14-mlp-torch.meta",
 "version": 1,
 "date": "2026-12-18",
 "chef": "v14-mlp-torch",
 "statut": "sous_le_lexique_non_integre",
 "sous_lexique": true,
 "integre": false,
 "fichier_npz": "reports/chef-v14-mlp-torch.npz",
 "sha256": "330c22d7baa9a59a1fb2f0074c1a6759d6e0f31f8047859997897e3655b37b3e",
 "npz_taille_octets": 509505,
 "dispositif": {
  "paires": 2000,
  "features": "Z_mots",
  "etats": "work/nuit-27-11/etats-2k.npz",
  "source": "work/nuit-27-11/paires-30k.json",
  "torch": "2.15.0+cpu",
  "graine": 0,
  "folds": 5,
  "cpu_uniquement": true
 },
 "hyperparametres": {
  "architecture": "384->64->14",
  "entree": 384,
  "cache": 64,
  "sortie": 14,
  "activation": "ReLU",
  "dropout": 0.2,
  "optimiseur": "Adam",
  "lr": 0.001,
  "weight_decay": 0.0001,
  "epoques_max": 300,
  "patience": 20,
  "fraction_validation": 0.1,
  "perte": "MSE sur distribution normalisee (clamp >= 0, somme = 1)",
  "arret_precoce": "perte de validation, patience 20, delta 1e-6, poids finaux conserves (pas de restauration du meilleur poids)",
  "restauration_meilleur_poids": false,
  "graine_par_fold": "graine + fold",
  "decoupage": "random.Random(graine).shuffle(range(2000
… [1877 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Cartographie des API utiles (adaptateur, calibration, recharge du chef)

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/adaptateur_v14_mots.py | head -60; echo ===; grep -n '^def \\|^class \\|^[A-Z_]* =' tools/calibration_v14.py | head -80", "description": "Lister les fonctions et constantes des outils 2 et 3"}`

  ```
48:RACINE = pathlib.Path(__file__).resolve().parent.parent
56:GRAPHE_REL = pathlib.Path("nipada/encyclopedia/v2/ontowave_graph_sprint1_v13.json")
59:MOT_RE = re.compile(r"[^\W\d_](?:[^\W\d_]|[\u0300-\u036f])*", re.UNICODE)
60:MARQUEURS = " .,;:!?\n\t-'\"()"  # doit rester identique à etats_mots.SEPARATEURS
65:class RefusAdaptateur(RuntimeError):
74:def _sha256_texte(texte: str) -> str:
78:def _prefixes_octets(texte: str) -> list[int]:
86:def spans_mots(texte: str) -> list[dict]:
109:def tokens_separateurs(texte: str) -> dict:
149:def charger_decomposeur(racine_panini=None, graphe=None):
187:def charger_natif(chemin) -> object:
196:def charger_lexique(meta_chemin):
208:def etats_fins_de_mots(texte: str, natif) -> tuple[list[dict], np.ndarray]:
229:def aligner_tokens(tokens_natifs: list[dict], tokens_decomp: list[str]) -> dict:
262:def metriques_alignement(texte: str, tokens_natifs: list[dict], tokens_decomp: list[str]) -> dict:
318:def _resultat_lexique_article(texte: str, tokens_adapter: list[dict],
364:def mesurer_article(identifiant: str, texte: str, decomp, natif=None,
437:def _sans_etats(obj):
452:def charger_articles_dudh(chemin=None, n=3) -> list[dict]:
464:def controles_nega
… [2336 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nm=json.load(open('reports/chef-v14-mlp-torch.meta.json'))\nprint(\"keys:\", list(m.keys()))\nfor k in ['metriques','resultats','folds','metriques_par_fold','agrege','verification','sha256_npz']:\n    if k in m:\n        v=m[k]\n        print(\"==\",k, typ … [253 caractères tronqués]`

  ```
keys: ['schema', 'version', 'date', 'chef', 'statut', 'sous_lexique', 'integre', 'fichier_npz', 'sha256', 'npz_taille_octets', 'dispositif', 'hyperparametres', 'scalers', 'par_fold', 'metriques', 'comparaison', 'reference_json', 'reference_json_identique', 'predictions_entrainement', 'tolerance_rechargement', 'nb_flottants_poids', 'nb_flottants_scalers']
== metriques <class 'dict'>
['lexique', 'ridge', 'mlp_torch', 'mlp_torch_nul']
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/tests/test_chef_v14_serialiser.py | head -60; echo ===; sed -n '1,60p' tools/tests/test_chef_v14_serialiser.py", "description": "Lire début des tests de sérialisation chef"}`

  ```
26:RACINE = pathlib.Path(__file__).resolve().parents[2]
31:NPZ = RACINE / "reports/chef-v14-mlp-torch.npz"
32:META = RACINE / "reports/chef-v14-mlp-torch.meta.json"
33:CHECKPOINT = RACINE / "reports/chef-v14-checkpoint.json"
34:RAPPORT = RACINE / "reports/rapport-chef-v14-checkpoint.md"
35:PREDICTIONS = RACINE / "work/chef-v14/predictions-entrainement.npz"
36:REFERENCE = RACINE / "reports/chef-v14-mlp-torch.json"
37:ETATS = RACINE / "work/nuit-27-11/etats-2k.npz"
40:def _rejet_constante(x):
44:def _meta_copie(meta: dict, dest: pathlib.Path, sha: str) -> pathlib.Path:
51:def _npz_copie(src: pathlib.Path, dest: pathlib.Path, modifier) -> pathlib.Path:
59:class TestChefV14Serialiser(unittest.TestCase):
===
#!/usr/bin/env python3
"""test_chef_v14_serialiser.py — N6.6f/v14 pièce 1 : garde du checkpoint MLP torch.

Tests CPU sans torch (numpy + stdlib uniquement pour le chargement et l'inférence) :
- présence, taille compacte, schéma, sha256, scalers et métriques par fold ;
- rechargement identique aux prédictions d'entraînement (tolérance documentée)
  et métriques agrégées identiques au JSON de référence ;
- contrôles négatifs nommés : sha256 altéré, tenseur manquant, mauvaise forme,
 
… [1540 caractères tronqués]
  ```

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/tests/test_calibration_v14.py tools/tests/test_adaptateur_v14_mots.py | head -80; echo ===; sed -n '1,50p' tools/tests/test_calibration_v14.py", "description": "Lister tests calibration et adaptateur"}`

  ```
tools/tests/test_calibration_v14.py:31:RACINE = pathlib.Path(__file__).resolve().parents[2]
tools/tests/test_calibration_v14.py:38:class TestCalibrationV14(unittest.TestCase):
tools/tests/test_adaptateur_v14_mots.py:19:RACINE = pathlib.Path(__file__).resolve().parents[2]
tools/tests/test_adaptateur_v14_mots.py:29:DRVM = RACINE / "work/n2ac/mix1024-60k.drvm"
tools/tests/test_adaptateur_v14_mots.py:30:META = RACINE / "reports/lexique-v14-30k.meta.json"
tools/tests/test_adaptateur_v14_mots.py:31:DECOMPOSEUR_OK = (
tools/tests/test_adaptateur_v14_mots.py:37:class TestTokenisation(unittest.TestCase):
tools/tests/test_adaptateur_v14_mots.py:112:class TestAlignement(unittest.TestCase):
tools/tests/test_adaptateur_v14_mots.py:145:class TestRefus(unittest.TestCase):
tools/tests/test_adaptateur_v14_mots.py:176:class TestIntegration(unittest.TestCase):
===
#!/usr/bin/env python3
"""test_calibration_v14.py — N6.6f pièce n°3 : la tête de calibration V14 sur le lexique.

Verrouille :
  1. le lexique consolidé est chargé par `lexique_v14.charger` avec sha256 vérifié (22 999
     mots, 14 atomes) et un sha256 altéré est refusé (`CALIB_LEX_SHA256`) ;
  2. les degrés rendus sont 14 atomes, non négat
… [1771 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture ciblée des API chef_v14_serialiser, calibration et lexique

- **bash** `{"command": "grep -n '^def \\|^class \\|^[A-Z_]* =' tools/chef_v14_serialiser.py | head -60; wc -l tools/chef_v14_serialiser.py tools/lexique_v14.py", "description": "Lister API de chef_v14_serialiser"}`

  ```
38:RACINE = pathlib.Path(__file__).resolve().parent.parent
44:SCHEMA_META = "drave.chef-v14-mlp-torch.meta"
45:SCHEMA_CHECKPOINT = "drave.chef-v14-checkpoint"
46:VERSION = 1
47:TOLERANCE_MAX_ABS = 1e-5
48:TOLERANCE_MOYENNE_ABS = 1e-6
50:DEFAUTS = {
62:class RefusCheckpoint(Exception):
71:def sha256_fichier(chemin: pathlib.Path) -> str:
79:def ecrire_json_strict(chemin: pathlib.Path, obj) -> None:
86:def chemin_relatif(p: pathlib.Path) -> str:
94:def _cle(d, nom: str, ctx: str = ""):
100:def _entier_positif(v, nom: str) -> int:
106:def _nombre_fini(v, nom: str) -> float:
112:def valider_meta(meta) -> None:
173:def charger_meta(meta_path: pathlib.Path) -> dict:
185:def charger_checkpoint(npz_path: pathlib.Path, meta_path: pathlib.Path) -> dict:
257:def inferer_fold(checkpoint: dict, fold: int, Z: np.ndarray) -> np.ndarray:
279:def _agreger(resultats: dict) -> dict:
292:def comparer_avec_reference(agregat: dict, reference: dict) -> list[str]:
317:def verifier_rechargement(
422:def _reconstruire_npz(src: pathlib.Path, dest: pathlib.Path, supprimer=None, forme=None, perturbation=None) -> None:
436:def _ecrire_meta_copie(meta: dict, dest: pathlib.Path, sha: str) -> None:
442:def _attendr
… [323 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '300,400p' tools/calibration_v14.py; echo \"=== calibrer_texte 382-470 ===\"; sed -n '382,470p' tools/calibration_v14.py", "description": "Lire tokenisation et entrée de calibrer_texte"}`

  ```
return {
        "meta": meta,
        "meta_chemin": str(meta_chemin),
        "npz_chemin": str(npz),
        "sha256_attendu": sha_attendu,
        "sha256_calcule": sha_calcule,
        "sha256_verifie": sha_calcule == sha_attendu,
        "lexique": lexique,
        "ybar": [float(x) for x in ybar],
        "degres_par_mot": degres,
    }


# --------------------------------------------------------------------------- tête de calibration


def tokeniser_texte(texte: str) -> list[str]:
    """Tokenisation minimale : NFC, lettres Unicode uniquement, minuscules.

    Les élisions sont coupées (« l'homme » → `l`, `homme`). Ce n'est pas la tokenisation
    du décomposeur (limite déclarée).
    """
    if not isinstance(texte, str):
        raise RefusCalibration("CALIB_TEXTE", f"texte doit être une chaîne, reçu {type(texte).__name__}")
    return [m.group(0).lower() for m in RE_MOT.finditer(unicodedata.normalize("NFC", texte))]


def est_mot_contenu(mot: str) -> bool:
    return len(mot) >= 2 and mot not in STOPWORDS_FR


def _entropie_normalisee(vec: tuple[float, ...] | list[float]) -> float:
    s = float(sum(vec))
    if s <= 0.0:
        return 0.0
    p = [x / s for x in vec if
… [6961 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '540,620p' tools/calibration_v14.py", "description": "Lire chargement articles et mesurer"}`

  ```
def charger_articles_fra(chemin=CORPUS_DUDH, iso3: str = "fra", arts=(1, 2, 3)) -> dict[int, dict]:
    chemin = pathlib.Path(chemin)
    if not chemin.exists():
        raise RefusCalibration("CALIB_CORPUS", f"corpus introuvable : {chemin}")
    voulus = set(int(a) for a in arts)
    trouves: dict[int, dict] = {}
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if not ligne.strip():
            continue
        try:
            o = json.loads(ligne)
        except json.JSONDecodeError as e:
            raise RefusCalibration("CALIB_CORPUS", f"ligne JSONL illisible : {e}") from e
        if o.get("iso3") == iso3 and o.get("art") in voulus:
            art = int(o["art"])
            if art in trouves:
                raise RefusCalibration("CALIB_CORPUS", f"article {iso3}/{art} dupliqué")
            trouves[art] = o
    manquants = sorted(voulus - set(trouves))
    if manquants:
        raise RefusCalibration("CALIB_CORPUS", f"articles {iso3} manquants : {manquants}")
    return dict(sorted(trouves.items()))


def _sous_ensemble_annotation(r: dict) -> dict:
    return {k: r[k] for k in ("degres", "confiance", "inconnu", "couverture", "statut_l3",
         
… [2667 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,90p' tools/lexique_v14.py 2>/dev/null || grep -n '^def \\|^class ' tools/lexique_v14.py", "description": "Lire l'API du chargeur de lexique"}`

  ```
#!/usr/bin/env python3
"""lexique_v14.py — l'artefact du lexique V14 français : compact, empreinté, refusable.

POURQUOI. Le lexique de 30 000 paires pesait 6 Mo de JSON (22 999 mots × 14 flottants) et vivait
dans `work/`, non versionné. Un lexique qui n'est ni **compact**, ni **empreinté**, ni **refusable**
n'est pas un instrument : c'est un fichier. Ce module le range :

  FORMAT  un `.npz` (la matrice `poids` en **float16**, les `mots`) + un `.meta.json`
          (format, version, sha256 du npz, provenance, évaluation).
  REFUS   format inconnu, version inconnue, sha256 faux, forme incohérente (mots × 14).
  CHARGE  `charger()` vérifie l'empreinte, puis rend `{mot: {atome: float}}`.

SORTIE de `--construire` : `reports/lexique-v14-30k.npz` + `.meta.json`.

USAGE.
  python3 tools/lexique_v14.py --construire --source work/nuit-27-11/v14-lexique-fr-30k.json
  python3 tools/lexique_v14.py --verifier reports/lexique-v14-30k.meta.json
  python3 tools/lexique_v14.py --autotest
"""
from __future__ import annotations

import argparse, base64, hashlib, json, pathlib, sys
import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
ATOMES = ["∃", "∆", "∼", "↗", "⊙", "⧖", "◇
… [2822 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Lecture des fonctions clés : inférence chef, sortie calibration, degrés lexique

- **bash** `{"command": "sed -n '185,285p' tools/chef_v14_serialiser.py", "description": "Lire chargement et inférence des folds du chef"}`

  ```
def charger_checkpoint(npz_path: pathlib.Path, meta_path: pathlib.Path) -> dict:
    """Charge et valide le checkpoint : sha256, tenseurs requis, formes, finitude, scalers."""
    npz_path, meta_path = pathlib.Path(npz_path), pathlib.Path(meta_path)
    meta = charger_meta(meta_path)
    if not npz_path.is_file():
        raise RefusCheckpoint("npz_absent", f"fichier npz introuvable : {npz_path}")
    sha_observe = sha256_fichier(npz_path)
    if sha_observe != meta["sha256"].lower():
        raise RefusCheckpoint(
            "sha256_altere",
            f"sha256 du npz {sha_observe} != sha256 du meta {meta['sha256'].lower()}",
        )
    hyper = meta["hyperparametres"]
    entree, cache, sortie = hyper["entree"], hyper["cache"], hyper["sortie"]
    folds = meta["dispositif"]["folds"]
    attendus = [
        ("w1", (cache, entree)),
        ("b1", (cache,)),
        ("w2", (sortie, cache)),
        ("b2", (sortie,)),
        ("x_mean", (entree,)),
        ("x_std", (entree,)),
    ]
    resultat_folds = []
    nb_tenseurs = 0
    try:
        with np.load(npz_path, allow_pickle=False) as z:
            fichiers = list(z.files)
            for f in range(folds):
               
… [3509 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '470,540p' tools/calibration_v14.py", "description": "Lire fin de calibrer_texte et statut L3"}`

  ```
inconnu_declare = bool(
        n_contenus == 0 or couv_brute < float(seuil_couverture) or nb_hors > 0 or nb_sans_degres > 0
    )
    couverture_sous_seuil = bool(n_contenus == 0 or couv_brute < float(seuil_couverture))

    total = sum(somme)
    if total > 0.0:
        raw = [x / total for x in somme]
    else:
        raw = [0.0] * len(ATOMES)
    degres = _arrondir_degres(raw)

    statut_l3 = {}
    for i, a in enumerate(ATOMES):
        v = raw[i]
        if v >= float(tau):
            statut_l3[a] = "vrai"
        elif v > 0.0 or inconnu_declare:
            statut_l3[a] = "inconnu"
        else:
            statut_l3[a] = "faux"
    compte = {"vrai": 0, "inconnu": 0, "faux": 0}
    for s in statut_l3.values():
        compte[s] += 1

    confiance = None
    if confiances_tokens:
        confiance = round(sum(confiances_tokens) / len(confiances_tokens), 4)
    confiance_avec_degres = None
    if confiances_avec_degres:
        confiance_avec_degres = round(sum(confiances_avec_degres) / len(confiances_avec_degres), 4)

    resultat = {
        "degres": degres,
        "confiance": confiance,
        "inconnu": inconnu_arrondi,
        "couverture": couverture_arrondie,
  
… [1287 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '245,300p' tools/calibration_v14.py; echo \"=== 186-245\"; sed -n '186,245p' tools/calibration_v14.py", "description": "Lire degres lexique et chargement instrument"}`

  ```
def degres_depuis_lexique(lexique: dict, ybar) -> dict[str, tuple[float, ...]]:
    """Convertit les lignes centrées du lexique en degrés par mot non négatifs, somme 1.

    `p_mot = clip(Ȳ + ligne, 0) / somme` : c'est la prédiction documentée du lexique
    (`Ȳ + moyenne des vecteurs`). Les lignes du lexique étant centrées (négatives
    possibles), Ȳ est indispensable.
    """
    if not isinstance(ybar, (list, tuple)) or len(ybar) != len(ATOMES):
        raise RefusCalibration("CALIB_LEXIQUE", f"ybar doit avoir {len(ATOMES)} valeurs")
    y = [_nombre_fini(v, f"ybar[{i}]") for i, v in enumerate(ybar)]
    if sum(y) <= 0.0:
        raise RefusCalibration("CALIB_LEXIQUE", "ybar de somme nulle")
    out: dict[str, tuple[float, ...]] = {}
    for mot, d in lexique.items():
        if not isinstance(d, dict):
            raise RefusCalibration("CALIB_LEXIQUE", f"vecteur lexique invalide pour {mot!r}")
        vec = list(y)
        for a, v in d.items():
            if a not in IDX:
                raise RefusCalibration("CALIB_ATOME", f"lexique {mot!r} : atome inconnu {a!r}")
            f = float(v)
            if not math.isfinite(f):
                raise RefusCalibration("CALIB_L
… [4718 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport numpy as np, json\nd=np.load('work/adaptateur-v14/etats-fins-mots-dudh.npz')\nfor k in d.files:\n    a=d[k]\n    print(k, a.shape, a.dtype, 'sample:', a[:3])\nprint(\"mots all:\", list(d['mots']))\nprint(\"articles counts:\", {int(a):int((d['article']==a).sum() … [442 caractères tronqués]`

  ```
X (150, 384) float64 sample: [[ 0.74194348 -0.72511917 -0.90928572 ... -0.91854817 -0.53180867
  -0.99988675]
 [ 0.89771158 -0.80625302 -0.99999905 ... -0.99549675 -0.2100997
  -0.97175068]
 [ 0.77015901  0.43003216 -0.97604632 ... -0.99984187  0.96710068
  -0.99717754]]
spans_octets (150, 2) int32 sample: [[ 0  4]
 [ 5  8]
 [ 9 15]]
indices_etats (150,) int32 sample: [ 3  7 14]
article (150,) int16 sample: [1 1 1]
mots (150,) <U14 sample: ['Tous' 'les' 'êtres']
apparie_decomp (150,) bool sample: [ True  True  True]
lexique_couvert (150,) bool sample: [False False  True]
Y_lexique (150, 14) float32 sample: [[ 0.          0.          0.          0.          0.          0.
   0.          0.          0.          0.          0.          0.
   0.          0.        ]
 [ 0.          0.          0.          0.          0.          0.
   0.          0.          0.          0.          0.          0.
   0.          0.        ]
 [-0.03149414  0.00972748  0.00774765 -0.00085592 -0.02046204  0.0141983
   0.02357483  0.00932312  0.00732803 -0.01029205 -0.01095581  0.01689148
  -0.00013196 -0.00098801]]
mots all: [np.str_('Tous'), np.str_('les'), np.str_('êtres'), np.str_('humains'), np.str_('na
… [2966 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Compréhension de l'alignement 150 mots / 55 couverts / 53 paires

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('work/adaptateur-v14/mesure-copie.json'))\nprint(\"keys:\", list(d.keys()))\nfor k,v in d.items():\n    if isinstance(v,dict): print(k,\"dict keys\",list(v.keys())[:20])\n    elif isinstance(v,list): print(k,\"list len\",len(v), str(v[:1] … [111 caractères tronqués]`

  ```
keys: ['articles', 'controles_negatifs', 'date', 'determinisme', 'dispositif', 'ligne_roadmap', 'limites', 'non_integration', 'projection_natif_vers_14', 'reproduction', 'schema', 'sorties_work', 'statut', 'version']
articles list len 3 [{'adapter': {'apparies': 34, 'couverture_caracteres': 0.811828, 'couverture_lettres': 1.0, 'couverture_octets': 0.816754, 'en_trop_natif': 0, 'exemples_en_trop_natif': [], 'exemples_manquants_decomp'
controles_negatifs dict keys ['decomposeur_absent', 'determinisme', 'texte_melange', 'texte_vide', 'utf8_multi_octets']
date 2026-12-18
determinisme dict keys ['articles_rejoues', 'note', 'ok', 'rejeu_identique', 'sha256_etats_run1', 'sha256_etats_run2']
dispositif dict keys ['articles', 'decomposeur', 'definitions', 'lexique', 'modele_natif', 'outil']
ligne_roadmap N6.6f (pièce n°2 — adaptateur fins-de-mots natif → 14 degrés)
limites list len 6 ['Fenêtre native 1024 octets : au-delà refus TEXTE_TROP_LONG, pas de découpage.']
non_integration Pièce mesurée, non intégrée : l'instrument reste le décomposeur Panini ; aucune prétention que le chef bat le lexique.
projection_natif_vers_14 dict keys ['code', 'detail', 'etats_natifs_dim', 'mots_adaptateur_couv
… [416 caractères tronqués]
  ```

- **bash** `{"command": "grep -n 'Y_lexique\\|lexique_couvert\\|apparie_decomp\\|53\\|paires' tools/adaptateur_v14_mots.py | head -50; echo ===; sed -n '318,436p' tools/adaptateur_v14_mots.py", "description": "Lire la construction Y_lexique et métriques article"}`

  ```
234:    paires, en_trop, manquants = [], [], []
238:                paires.append({
255:        "apparies": len(paires),
256:        "paires": paires,
290:    matched_natifs = {p["natif"] for p in al["paires"]}
384:    apparies_natifs = {p["natif"] for p in al["paires"]}
574:                  "mots": [], "apparie": [], "lexique_couvert": [], "Y_lexique": []}
578:        apparies = {p["natif"] for p in al["paires"]}
592:        npz_arrays["lexique_couvert"].append(np.asarray([t["mot_norm"] in lex for t in res["tokens_adapter"]], dtype=bool))
593:        npz_arrays["Y_lexique"].append(Ylex)
673:                "pièce. L'adaptateur fournit les paires alignées (état natif fin de mot, vecteur "
677:            "paires_alignees_couvertes_total": int(total_apparies_lex),
680:            "paires_alignees_couvertes_par_article": {
712:    lex_couvert = np.concatenate(arrays["lexique_couvert"]) if arrays["lexique_couvert"] else np.zeros((0,), dtype=bool)
713:    Ylex = np.vstack(arrays["Y_lexique"]) if arrays["Y_lexique"] else np.zeros((0, len(ATOMES)), dtype=np.float32)
716:             mots=mots, apparie_decomp=apparie, lexique_couvert=lex_couvert, Y_lexique=Ylex)
720:                     
… [5509 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport numpy as np, json\nd=np.load('work/adaptateur-v14/etats-fins-mots-dudh.npz')\nmots=[str(x) for x in d['mots']]\ncov=d['lexique_couvert']; ap=d['apparie_decomp']; art=d['article']\nprint(\"cov true:\", sum(cov))\nfor i in range(len(mots)):\n    if cov[i]:\n      … [190 caractères tronqués]`

  ```
cov true: 55
2 1 'êtres' apparie True Ysum 0.16397082805633545
3 1 'humains' apparie True Ysum 0.2320331335067749
4 1 'naissent' apparie True Ysum 0.3369520902633667
5 1 'libres' apparie True Ysum 0.37296903133392334
7 1 'égaux' apparie True Ysum 0.21318471431732178
9 1 'dignité' apparie True Ysum 0.1601271629333496
12 1 'droits' apparie True Ysum 0.1994202733039856
15 1 'doués' apparie True Ysum 0.37329041957855225
17 1 'raison' apparie True Ysum 0.08952486515045166
20 1 'conscience' apparie True Ysum 0.13104712963104248
22 1 'doivent' apparie True Ysum 0.09280049800872803
23 1 'agir' apparie True Ysum 0.2280583381652832
25 1 'uns' apparie True Ysum 0.19996345043182373
26 1 'envers' apparie True Ysum 0.19670426845550537
31 1 'esprit' apparie True Ysum 0.1419517993927002
33 1 'fraternité' apparie True Ysum 0.2008512020111084
34 2 'Chacun' apparie True Ysum 0.07744812965393066
41 2 'droits' apparie True Ysum 0.1994202733039856
50 2 'présente' apparie True Ysum 0.07862842082977295
51 2 'Déclaration' apparie True Ysum 0.26509416103363037
53 2 'distinction' apparie True Ysum 0.41856706142425537
54 2 'aucune' apparie True Ysum 0.07395750284194946
57 2 'race' apparie True Ysum 0.23046052
… [1724 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '560,700p' tools/adaptateur_v14_mots.py | grep -n 'lexique\\|Y_lexique\\|couvert\\|paire\\|align' | head -40", "description": "Chercher le traitement lexique dans executer_mesure"}`

  ```
1:def executer_mesure(drvm=None, meta_lexique=None, articles_chemin=None,
3:    """Dispositif complet : 3 articles DUDH français + contrôles + lexique."""
6:    if meta_lexique is None:
7:        meta_lexique = RACINE / "reports/lexique-v14-30k.meta.json"
10:    lex, ybar = charger_lexique(meta_lexique)
11:    meta = json.loads(pathlib.Path(meta_lexique).read_text(encoding="utf-8"))
15:                  "mots": [], "apparie": [], "lexique_couvert": [], "Y_lexique": []}
18:        al = aligner_tokens(spans_mots(art["texte"]), res["tokens_decomp"])
19:        apparies = {p["natif"] for p in al["paires"]}
33:        npz_arrays["lexique_couvert"].append(np.asarray([t["mot_norm"] in lex for t in res["tokens_adapter"]], dtype=bool))
34:        npz_arrays["Y_lexique"].append(Ylex)
56:    total_apparies_lex = sum(r["lexique"]["apparies_natif_lexique"] for r in resultats)
57:    total_mots_adapt = sum(r["lexique"]["mots_adaptateur"] for r in resultats)
58:    total_mots_couverts = sum(r["lexique"]["mots_couverts_lexique"] for r in resultats)
67:            "aucune prétention que le chef bat le lexique."),
82:            "lexique": {
83:                "meta": str(pathlib.Path(meta_lexique))
… [1106 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Inspection de Y_lexique et du pipeline d'alignement des paires

- **bash** `{"command": "sed -n '565,600p' tools/adaptateur_v14_mots.py; python3 - <<'EOF'\nimport numpy as np\nd=np.load('work/adaptateur-v14/etats-fins-mots-dudh.npz')\nmots=[str(x) for x in d['mots']]\ncov=d['lexique_couvert']; Y=d['Y_lexique']\nfor i in range(len(mots)):\n    if cov[i] and np.abs(Y[i]).sum( … [193 caractères tronqués]`

  ```
if meta_lexique is None:
        meta_lexique = RACINE / "reports/lexique-v14-30k.meta.json"
    decomp = charger_decomposeur(racine_panini=racine_panini, graphe=graphe)
    natif = charger_natif(drvm)
    lex, ybar = charger_lexique(meta_lexique)
    meta = json.loads(pathlib.Path(meta_lexique).read_text(encoding="utf-8"))
    articles = charger_articles_dudh(articles_chemin, n=n_articles)
    resultats = []
    npz_arrays = {"X": [], "spans": [], "indices": [], "article": [],
                  "mots": [], "apparie": [], "lexique_couvert": [], "Y_lexique": []}
    for k, art in enumerate(articles, start=1):
        res = mesurer_article(art["id"], art["texte"], decomp, natif, lex, ybar, source=art["source"])
        al = aligner_tokens(spans_mots(art["texte"]), res["tokens_decomp"])
        apparies = {p["natif"] for p in al["paires"]}
        X = res.pop("_etats")
        Ylex = np.zeros((len(res["tokens_adapter"]), len(ATOMES)), dtype=np.float32)
        for i, t in enumerate(res["tokens_adapter"]):
            if t["mot_norm"] in lex:
                for sym, val in lex[t["mot_norm"]].items():
                    if sym in ATOMES:
                        Ylex[i, ATOMES.index(sy
… [1132 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('work/adaptateur-v14/mesure-copie.json'))\nprint(json.dumps(d['projection_natif_vers_14'], ensure_ascii=False, indent=1)[:1200])\nfor a in d['articles']:\n    print(a['id'], a['lexique'])\nEOF", "description": "Voir projection lexicale et … [20 caractères tronqués]`

  ```
{
 "code": "CHECKPOINT_CALIBRATION_ABSENTS",
 "detail": "Aucune tête apprise sérialisée 384→14 (poids, scaler/ACP, vocabulaire) ni calibration (inconnu/couverture/confiance/statut_l3) n'est fournie dans cette pièce. L'adaptateur fournit les paires alignées (état natif fin de mot, vecteur lexique) et les états natifs, mais la projection directe état natif → 14 degrés reste la pièce checkpoint/calibration.",
 "etats_natifs_dim": 384,
 "mots_adaptateur_couverts_lexique_total": 55,
 "mots_adaptateur_total": 150,
 "paires_alignees_couvertes_par_article": {
  "DUDH_fr_art_1": 16,
  "DUDH_fr_art_2": 32,
  "DUDH_fr_art_3": 5
 },
 "paires_alignees_couvertes_total": 53,
 "projection_lexique_sur_mots": "disponible (couverture et vecteurs par article, champ lexique)",
 "statut": "indisponible"
}
DUDH_fr_art_1 {'apparies_natif_decomp': 34, 'apparies_natif_lexique': 16, 'couverture_caracteres_mots': 0.668874, 'couverture_mots_fr': 1.0, 'couverture_tokens': 0.470588, 'mots_adaptateur': 34, 'mots_couverts_lexique': 16, 'mots_fr': 16, 'mots_fr_couverts': 16, 'part_texte_en_mots_couverts': 0.543011, 'projection_lexique_14': {'λ': 0.020847, '№': 0.0279, '↗': 0.00527, '∃': 0.402443, '∆': 0.033773, '∼'
… [1211 caractères tronqués]
  ```

- **bash** `{"command": "sed -n '1,70p' tools/adaptateur_v14_mots.py; echo ===; sed -n '196,230p' tools/adaptateur_v14_mots.py", "description": "Lire en-tête et chargement lexique adaptateur"}`

  ```
#!/usr/bin/env python3
"""adaptateur_v14_mots.py — N6.6f pièce n°2 : fins-de-mots natif → 14 degrés V14.

POURQUOI. Le décomposeur Panini tokenise en **mots** (`rsn_atomes.surface` →
`MultiLevelDecomposer.decompose`, tokens = mots minuscules privés de `.` et `,`, filtrés
par `isalpha()`), tandis que le natif est un modèle d'**octets** (`ecart_natif_nipada.Natif`,
384 dimensions, fenêtre 1024). `etats_mots.py` approxime les fins de mots par les octets de
`SEPARATEURS` ; ce banc mesure le désalignement réel et fournit l'adaptateur manquant :

  - `spans_mots(texte)` : bornes de mots **en octets** (demi-ouvertes `[debut, fin)`),
    découpées sur les runs de lettres Unicode (clitiques séparés : `d’opinion` → `d`,
    `opinion`), sans normaliser le texte (les offsets restent ceux des octets d'origine) ;
  - `etats_fins_de_mots(texte, natif)` : une passe avant `Natif.etats(ids)` puis l'état
    natif au **dernier octet** de chaque mot (`index_etat = fin - 1`) ;
  - `aligner_tokens(...)` : appariement ordonné (SequenceMatcher) des fins de mots avec
    les tokens du décomposeur ; mesure tokens des deux côtés, appariés, manquants/en trop,
    taux de désalignement, couverture des caractèr
… [3855 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nm=json.load(open('reports/chef-v14-mlp-torch.meta.json'))\nprint(json.dumps(m['metriques'], ensure_ascii=False, indent=1)[:1500])\nprint(\"comparaison:\", json.dumps(m['comparaison'], ensure_ascii=False)[:500])\nprint(\"predictions_entrainement keys:\", l … [206 caractères tronqués]`

  ```
{
 "lexique": {
  "mrr_moyen": 0.0262,
  "mrr_ecart": 0.0027,
  "mrr_par_fold": [
   0.0219,
   0.0275,
   0.0301,
   0.0262,
   0.0251
  ],
  "corr_moyenne": 0.1617,
  "corr_par_fold": [
   0.1521,
   0.175,
   0.1729,
   0.1572,
   0.1514
  ]
 },
 "ridge": {
  "mrr_moyen": 0.0183,
  "mrr_ecart": 0.0009,
  "mrr_par_fold": [
   0.019,
   0.0178,
   0.0169,
   0.0195,
   0.0181
  ],
  "corr_moyenne": 0.1046,
  "corr_par_fold": [
   0.1219,
   0.1262,
   0.109,
   0.0906,
   0.0752
  ]
 },
 "mlp_torch": {
  "mrr_moyen": 0.0209,
  "mrr_ecart": 0.0029,
  "mrr_par_fold": [
   0.0203,
   0.0248,
   0.0203,
   0.0228,
   0.0163
  ],
  "corr_moyenne": 0.0878,
  "corr_par_fold": [
   0.0782,
   0.0902,
   0.0868,
   0.0991,
   0.0845
  ]
 },
 "mlp_torch_nul": {
  "mrr_moyen": 0.0168,
  "mrr_ecart": 0.0015,
  "mrr_par_fold": [
   0.0142,
   0.0185,
   0.0177,
   0.0162,
   0.0172
  ]
 }
}
comparaison: {"torch_bat_ridge": true, "torch_bat_lexique": false, "sous_lexique": true, "integre": false, "verdict": "sous_le_lexique_non_integre", "ecart_mrr_lexique_moins_torch": 0.0053}
predictions_entrainement keys: work/chef-v14/predictions-entrainement.npz
  ```

### 🤖 Assistant

⏵ Vérification des ensembles de tokens et test d'inférence chef

- **bash** `{"command": "sed -n '94,106p' tools/calibration_v14.py; python3 - <<'EOF'\nimport sys, pathlib, numpy as np\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\nfrom tools import chef_v14_serialiser as ser\ninst=calib.charger_instrument()\narts=calib … [2955 caractères tronqués]`

  ```
RE_MOT = re.compile(r"[^\W\d_]+", re.UNICODE)
# Proxy de mots de contenu : reprise de `tools/dhatu_v14_fr.py` (STOPWORDS), sans le
# décomposeur ni ses rôles. Il ne sert qu'à exclure les mots fonctionnels du dénominateur.
STOPWORDS_FR = frozenset("""
    le la les de des du un une et en a à au aux que qui quoi dont ou où pour par sur dans avec
    est sont ce cet cette ces il elle ils elles on se sa son ses leur leurs ne pas plus moins
    comme mais si tout tous toute toutes quel quelle quels quelles combien quand comment pourquoi
    l d c j m n s t y qu
""".split())


class RefusCalibration(ValueError):
    """Refus nommé : le code est dans `.code`, le message détaillé dans `.message`."""
--- sets per article
1 calib tokens 34 content 17 adapter 34 content 17 known_calib 16 known_adapter 16
  diffs calib-adapter [] []
  known content in both? []
2 calib tokens 99 content 53 adapter 99 content 53 known_calib 34 known_adapter 34
  diffs calib-adapter [] []
  known content in both? []
3 calib tokens 17 content 6 adapter 17 content 6 known_calib 5 known_adapter 5
  diffs calib-adapter [] []
  known content in both? []
covered adapter content? 55 of 55
fold preds shape (5, 150, 14) s
… [433 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, json, numpy as np\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\ninst=calib.charger_instrument(); arts=calib.charger_articles_fra()\nfor a,o in arts.items():\n    r=calib.calibrer_texte(o['te … [298 caractères tronqués]`

  ```
1 couv 0.9412 inc 0.0588 conf 0.2451 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0} ncontent 17 connus 16 sansdeg 0
2 couv 0.6415 inc 0.3585 conf 0.1638 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0} ncontent 53 connus 34 sansdeg 0
3 couv 0.8333 inc 0.1667 conf 0.249 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0} ncontent 6 connus 5 sansdeg 0
  ```

### 🤖 Assistant

⏵ Prototypage des métriques chef vs lexique et contrôles négatifs

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, numpy as np, random\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\nfrom tools import chef_v14_serialiser as ser\ninst=calib.charger_instrument(); arts=calib.charger_articles_fra()\nd=np.load( … [3698 caractères tronqués]`

  ```
[stderr]
Traceback (most recent call last):
  File "<stdin>", line 17, in <module>
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", line 411, in calibrer_texte
    degres_mots = charger_degres(degres_mots)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", line 203, in charger_degres
    vec = _vecteur_mapping(d, mot)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/calibration_v14.py", line 169, in _vecteur_mapping
    raise RefusCalibration("CALIB_ENTREE", f"degrés du mot {mot!r} : objet attendu, reçu {type(d).__name__}")
tools.calibration_v14.RefusCalibration: CALIB_ENTREE: degrés du mot 'êtres' : objet attendu, reçu tuple
[exit code: 1]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, numpy as np, random\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\ninst=calib.charger_instrument(); arts=calib.charger_articles_fra()\n# garbled text deterministic\nfor seed in range(10):\n   … [626 caractères tronqués]`

  ```
seed 0 tok 137 content 111 connus 1 couv 0.009
seed 1 tok 137 content 101 connus 1 couv 0.0099
seed 2 tok 137 content 110 connus 1 couv 0.0091
seed 3 tok 140 content 102 connus 0 couv 0.0
seed 4 tok 141 content 112 connus 0 couv 0.0
seed 5 tok 134 content 104 connus 3 couv 0.0288
seed 6 tok 141 content 114 connus 0 couv 0.0
seed 7 tok 132 content 103 connus 0 couv 0.0
seed 8 tok 137 content 109 connus 0 couv 0.0
seed 9 tok 136 content 114 connus 4 couv 0.0351
  ```

### 🤖 Assistant

⏵ Correction du format mapping et calcul complet des métriques

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, numpy as np\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\nfrom tools import chef_v14_serialiser as ser\ninst=calib.charger_instrument(); arts=calib.charger_articles_fra()\nd=np.load('work/ad … [3476 caractères tronqués]`

  ```
art 1 chef couv 0.9412 inc 0.0588 conf 0.2645 n_deg 16 l3 {'vrai': 10, 'inconnu': 4, 'faux': 0}
   lex couv 0.9412 inc 0.0588 conf 0.2451 n_deg 16 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0}
   l3 diff {'№': ('inconnu', 'vrai')}
   deg chef {'∃': 0.4001, '∆': 0.0227, '∼': 0.0703, '↗': 0.0003, '⊙': 0.1373, '⧖': 0.0729, '◇': 0.0337, '№': 0.0059, '⊕': 0.0874, '⊗': 0.1051, 'λ': 0.0218, '⊞': 0.0425, '≍': 0.0, '≡': 0.0}
   deg lex  {'∃': 0.4024, '∆': 0.0338, '∼': 0.0606, '↗': 0.0053, '⊙': 0.1397, '⧖': 0.0618, '◇': 0.0445, '№': 0.0279, '⊕': 0.0675, '⊗': 0.0887, 'λ': 0.0208, '⊞': 0.0447, '≍': 0.0, '≡': 0.0022}
art 2 chef couv 0.6415 inc 0.3585 conf 0.1808 n_deg 34 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0}
   lex couv 0.6415 inc 0.3585 conf 0.1638 n_deg 34 l3 {'vrai': 11, 'inconnu': 3, 'faux': 0}
   l3 diff {}
   deg chef {'∃': 0.4122, '∆': 0.0271, '∼': 0.061, '↗': 0.0, '⊙': 0.1469, '⧖': 0.063, '◇': 0.0334, '№': 0.0104, '⊕': 0.0901, '⊗': 0.0844, 'λ': 0.026, '⊞': 0.0453, '≍': 0.0001, '≡': 0.0}
   deg lex  {'∃': 0.3953, '∆': 0.0273, '∼': 0.0657, '↗': 0.0061, '⊙': 0.1446, '⧖': 0.0571, '◇': 0.0379, '№': 0.0273, '⊕': 0.0713, '⊗': 0.0907, 'λ': 0.0247, '⊞': 0.0499, '≍': 0.0, '≡': 0.0023}
art 3 chef co
… [1002 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Calcul des contrôles de poids (correction d'une clé de fold)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, numpy as np\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\nfrom tools import chef_v14_serialiser as ser\ninst=calib.charger_instrument()\nd=np.load('work/adaptateur-v14/etats-fins-mots-dudh.n … [3000 caractères tronqués]`

  ```
perm sum 0.9999999999999997 1.0000000000000002 nz 10 13 argmax 1 conf 0.2756 corr -0.0945 diff 0.546 MRR 0.0901
rand sum 0.9999999999999997 1.0000000000000002 nz 10 14 argmax 13 conf 0.0944 corr -0.0352 diff 0.5427 MRR 0.0848
orig sum 0.9999999999999997 1.0000000000000002 nz 10 13 argmax 1 conf 0.2842 corr 0.9777 diff 0.0 MRR 0.1262
states_permuted diff max 0.1597 corr vs lex 0.9793 argmax 1
expected random MRR 47 0.0944
  ```

### 🤖 Assistant

⏵ Pré-calcul des métriques finales (statuts par paires, texte mélangé, confiance)

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, numpy as np, random\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\nfrom tools import chef_v14_serialiser as ser\ninst=calib.charger_instrument(); arts=calib.charger_articles_fra()\nd=np.load( … [2445 caractères tronqués]`

  ```
pair status chef {'vrai': 539, 'inconnu': 41, 'faux': 162} lex {'vrai': 580, 'inconnu': 160, 'faux': 2}
pair status agreement cells 539 / 742 0.7264
pair conf chef 0.2842 lex 0.2584
pair mean max atom chef 0.41 lex 0.4005
pair cos mean 0.983
garbled chef-empty: couv 0.0 inc 1.0 conf 0.0 l3 {'vrai': 0, 'inconnu': 14, 'faux': 0} ncontent 102 connus 0
garbled lexique: couv 0.0 inc 1.0 conf 0.0 l3 {'vrai': 0, 'inconnu': 14, 'faux': 0}
infer twice sec 0.039
  ```

### 🤖 Assistant

⏵ Vérification de la correspondance `_fra.txt` ↔ articles_propres

- **bash** `{"command": "python3 - <<'EOF'\nimport sys, pathlib, hashlib\nR=pathlib.Path('.').resolve(); sys.path.insert(0,str(R))\nfrom tools import calibration_v14 as calib\narts=calib.charger_articles_fra()\nlines=[l for l in (R/'data/udhr/_fra.txt').read_text(encoding='utf-8').splitlines() if l.strip()]\nfo … [255 caractères tronqués]`

  ```
1 186 45bd2c4d3b45b252 True ' dans un esprit de fraternité.' ' dans un esprit de fraternité.'
2 623 3a56d6335a0e8eb7 True 'on quelconque de souveraineté.' 'on quelconque de souveraineté.'
3 75 350bee53d9f17eee True 'et à la sûreté de sa personne.' 'et à la sûreté de sa personne.'
  ```

### 🤖 Assistant

⏵ Inspection du format JSON de calibration et préparation de l'écriture

- **bash** `{"command": "sed -n '117,154p' tools/calibration_v14.py; head -c 500 reports/calibration-v14.json; echo; wc -l reports/calibration-v14.json", "description": "Voir format d'écriture JSON strict existant"}`

  ```
def canonique(objet) -> str:
    """JSON canonique pour les empreintes (clés triées, sans NaN/Infini)."""
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)


def sha_texte(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha_fichier(chemin) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def dumps_strict(objet) -> str:
    """JSON strict : indenté, UTF-8 lisible, `allow_nan=False` (aucun NaN/Infinity)."""
    return json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False)


def relire_strict(texte: str):
    """Relit un JSON en refusant les constantes non standard NaN/Infinity."""
    def _interdit(x):
        raise ValueError(f"JSON non strict : constante {x!r} refusée")
    return json.loads(texte, parse_constant=_interdit)


def ecrire_strict(chemin, objet) -> str:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = dumps_strict(objet) + "\n"
    chemin.write_text(texte, encoding="utf-8")
    return texte


# ---------------------------------------------------------------------
… [592 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture de `tools/proxy_v14.py` par blocs (1/6)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "content": "#!/usr/bin/env python3\n\"\"\"proxy_v14.py — N6.6f/v14 pièce 4 : proxy bout-en-bout sur les 3 articles DUDH français.\n\nPOURQUOI. Les pièces 1–3 ont livré séparément le chef MLP torch sérialisé (5 folds) … [3365 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des utilitaires JSON stricts et chargeurs (2/6)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        self.code = code\n        self.message = message", "new_string": "        self.code = code\n        self.message = message\n\n\n# --------------------------------------------------------------- … [4211 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Inférence chef 5 folds et poids de contrôle (3/6)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "    return {\"articles\": articles, \"source\": str(chemin), \"sha256_source\": sha256_fichier(chemin),\n            \"identique_articles_propres_jsonl\": identique_jsonl}", "new_string": "    return { … [3738 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout des métriques statistiques et similarité (4/6)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "    e = -sum(x * math.log(x) for x in p)\n    return max(0.0, min(1.0, 1.0 - e / math.log(len(calib.ATOMES))))", "new_string": "    e = -sum(x * math.log(x) for x in p)\n    return max(0.0, min(1.0, 1. … [2383 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout MRR, métriques par paires et calibration (5/6)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        out[\"differente_de_reference\"] = bool(float(ecarts.max()) > 1e-3)\n        out[\"non_trivial_et_divergente\"] = bool(non_trivial and out[\"differente_de_reference\"])\n    return out", "new_s … [4227 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du mapping chef et de l'agrégation de calibration (6/6a)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        \"statut_l3_accord_taux\": round(accord / total, 6) if total else 0.0,\n        \"mrr\": mrr_paires(Q, T, mots_paires),\n    }", "new_string": "        \"statut_l3_accord_taux\": round(accord / … [4234 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Correction d'une clé d'agrégation (dict literal)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "    total_atomes = len(cal) * len(calib.ATOMES)\n    return {\n        \"chef\": {side: {champ: _moyen(\"chef\", champ) for champ in\n                        (\"couverture\", \"inconnu\", \"confiance\" … [831 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

- **bash** `{"command": "grep -n 'def agreger_calibration\\|def _resume\\|total_atomes\\|def ' tools/proxy_v14.py | tail -25; sed -n '/^def agreger_calibration/,/^    return/p' tools/proxy_v14.py | tail -45", "description": "Vérifier la structure d'agreger_calibration"}`

  ```
184:def charger_lexique(meta=META_LEXIQUE) -> dict:
192:def _normaliser_lignes(P) -> np.ndarray:
203:def predire_chef(checkpoint: dict, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
216:def _copie_poids_modifies(checkpoint: dict, transformer) -> dict:
225:def poids_permutes(checkpoint: dict, X: np.ndarray,
231:    def _tr(f, d):
239:def poids_aleatoires(checkpoint: dict, X: np.ndarray,
245:    def _tr(f, d):
254:def confiance_vecteur(vec) -> float:
264:def _cos_matrice(A, B) -> np.ndarray:
274:def _statuts_matrice(A) -> dict:
280:def _statuts_cellules(A) -> np.ndarray:
285:def stats_predictions(P, reference=None) -> dict:
316:def _mrr_brut(Q, cibles, index_mots, mots_paires) -> dict:
330:def mrr_paires(Q, T, mots_paires) -> dict:
354:def metriques_paires(Q, T, mots_paires) -> dict:
390:def construire_degres_chef(etats: dict, preds: np.ndarray) -> dict[int, dict]:
406:def _champs_calibration(r: dict) -> dict:
415:def calibrer_articles(articles: dict, instrument: dict, mappings_chef: dict) -> dict:
437:def agreger_calibration(cal: dict) -> dict:
440:    def _moyen(side, champ):
450:    def _resume(side):
458:    total_atomes = len(cal) * len(calib.ATOMES)
464:        "statut_l3_ac
… [1049 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Ajout des contrôles négatifs (poids, texte mélangé, sha altéré)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        \"note\": (\"couverture/inconnu mesurés contre le lexique sur les mêmes 76 mots de contenu \"\n                 \"(55 connus) : identiques par construction ; le chef n'a pas de vocabulaire prop … [4634 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout du chargement des entrées et de la construction du résultat

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "    out[\"sha256_altere_chef\"] = _refus_sha_chef()\n    out[\"sha256_altere_lexique\"] = _refus_sha_lexique()\n    return out", "new_string": "    out[\"sha256_altere_chef\"] = _refus_sha_chef()\n     … [7195 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Ajout dispositif, limites et exécution/déterminisme (final)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        \"reproduction\": (\"python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json \"\n                         \"--work work/proxy-v14\"),\n    }", "new_string": "        \"reproduction\": (\" … [7508 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Exécution initiale du proxy et vérification des sorties

- **bash** `{"command": "python3 -m py_compile tools/proxy_v14.py && time python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14", "description": "Compiler et exécuter le proxy v14"}`

  ```
[stderr]
Traceback (most recent call last):
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 821, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 808, in main
    res = executer_mesure(json_path=args.json, work_dir=args.work,
                          etats_chemin=args.etats, corpus_chemin=args.corpus)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 771, in executer_mesure
    corps1 = _corps_resultat(entrees, json_path, work_dir)
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 613, in _corps_resultat
    "sha256_moyenne": sha256_texte(np.ascontiguousarray(preds).tobytes()),
                      ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", line 92, in sha256_texte
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()
                          ^^^^^^^^^^^^
AttributeError: 'bytes' object has no attribute 'encode'. Did you mean: 'decode'?

real	0m0,623s
user	0m0,554s
sys	0m0,068s
[exit code: 1]
  ```

- **bash** `{"command": "wc -l tools/proxy_v14.py; grep -n '^def \\|^class ' tools/proxy_v14.py | head -60", "description": "Vérifier la taille et les fonctions du proxy"}`

  ```
821 tools/proxy_v14.py
75:class RefusProxy(RuntimeError):
87:def sha256_fichier(chemin) -> str:
91:def sha256_texte(texte: str) -> str:
95:def canonique(objet) -> str:
100:def dumps_strict(objet) -> str:
104:def relire_strict(texte: str):
111:def ecrire_strict(chemin, objet) -> str:
122:def charger_etats(chemin=ETATS_DEFAUT) -> dict:
156:def charger_articles_dudh(chemin=TXT_DUDH, n=3, verifier_jsonl=True) -> dict:
179:def charger_chef(npz=CHEF_NPZ, meta=CHEF_META) -> dict:
184:def charger_lexique(meta=META_LEXIQUE) -> dict:
192:def _normaliser_lignes(P) -> np.ndarray:
203:def predire_chef(checkpoint: dict, X: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
216:def _copie_poids_modifies(checkpoint: dict, transformer) -> dict:
225:def poids_permutes(checkpoint: dict, X: np.ndarray,
239:def poids_aleatoires(checkpoint: dict, X: np.ndarray,
254:def confiance_vecteur(vec) -> float:
264:def _cos_matrice(A, B) -> np.ndarray:
274:def _statuts_matrice(A) -> dict:
280:def _statuts_cellules(A) -> np.ndarray:
285:def stats_predictions(P, reference=None) -> dict:
316:def _mrr_brut(Q, cibles, index_mots, mots_paires) -> dict:
330:def mrr_paires(Q, T, mots_paires) -> dict:
354:def metriques_paires(
… [978 caractères tronqués]
  ```

### 👤 Utilisateur

Agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8 sent a message: 
Point de cadrage : écris immédiatement un noyau minimal de `tools/proxy_v14.py` (≤80 lignes, chargement du npz d'états par adapter + checkpoint npz numpy + calibration) et exécute-le ; n'ouvre aucun gros fichier avec read. Si une pièce manque, écris le négatif nommé dans le rapport et termine dans les 20 min.

### 🤖 Assistant

⏵ Correction du hachage binaire et nouvelle exécution

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "def sha256_texte(texte: str) -> str:\n    return hashlib.sha256(texte.encode(\"utf-8\")).hexdigest()", "new_string": "def sha256_texte(texte: str) -> str:\n    return hashlib.sha256(texte.encode(\"utf- … [112 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py", "old_string": "        \"sha256_moyenne\": sha256_texte(np.ascontiguousarray(preds).tobytes()),\n        \"sha256_par_fold\": [sha256_texte(np.ascontiguousarray(par_fold[f]).tobytes())\n                            fo … [289 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/proxy_v14.py has been updated successfully.
  ```

- **bash** `{"command": "python3 -m py_compile tools/proxy_v14.py && time python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14", "description": "Exécuter le proxy après correction"}`

  ```
{"schema": "drave.proxy-v14-chef", "statut": "proxy_bout_en_bout_mesure_non_integre", "sous_lexique": true, "integre": false, "json": "reports/proxy-v14-chef.json", "chiffre": "3 articles DUDH, 150 états × 5 folds moyennisés : calibration chef couverture 0.8053 / inconnu 0.1947 / confiance 0.2340 (lexique 0.2193) ; statut Ł3 31 vrai/11 inconnu/0 faux vs lexique 33/9/0 ; 53 paires : corr. centrée 0.0745, MRR 0.1262 (aléatoire 0.0944, identité lexique 1.0000) ; chef sous le lexique, non intégré."}
[stderr]

real	0m0,841s
user	0m0,767s
sys	0m0,074s
  ```

### 🤖 Assistant

⏵ Vérification des chiffres et contrôles du JSON produit

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/proxy-v14-chef.json'))\nprint(\"top keys\", list(d.keys()))\nprint(\"pred\", {k:d['predictions_chef'][k] for k in ('n_lignes','normalisees','atomes_non_nuls_min','atomes_non_nuls_max','argmax_distincts','confiance_moyenne','folds … [1106 caractères tronqués]`

  ```
top keys ['schema', 'version', 'date', 'ligne_roadmap', 'statut', 'sous_lexique', 'integre', 'verdict', 'dispositif', 'predictions_chef', 'calibration', 'comparaison_paires', 'ecart_au_lexique', 'controles_negatifs', 'limites', 'non_integration', 'sorties_work', 'reproduction']
pred {'n_lignes': 150, 'normalisees': True, 'atomes_non_nuls_min': 10, 'atomes_non_nuls_max': 13, 'argmax_distincts': 1, 'confiance_moyenne': 0.285733, 'folds_appliques': 5}
agg {"chef": {"couverture_moyenne": 0.805333, "inconnu_moyen": 0.194667, "confiance_moyenne": 0.234, "statut_l3_total": {"vrai": 31, "inconnu": 11, "faux": 0}}, "lexique": {"couverture_moyenne": 0.805333, "inconnu_moyen": 0.194667, "confiance_moyenne": 0.2193, "statut_l3_total": {"vrai": 33, "inconnu": 9, "faux": 0}}, "statut_l3_divergences_total": 2, "statut_l3_divergences": [{"art": 1, "atome": "№", "chef": "inconnu", "lexique": "vrai"}, {"art": 3, "atome": "№", "chef": "inconnu", "lexique": "vrai"}], "statut_l3_accord_atomes": 40, "statut_l3_total_atomes": 42, "couverture_inconnu_identiques_par
paires {'n_paires': 53, 'n_mots_uniques': 47, 'par_article': {'1': 16, '2': 32, '3': 5}, 'correlation_profil_moyenne': 0.977651, 'correlation_
… [3946 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Écriture des tests `test_proxy_v14.py` (1/4)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "content": "#!/usr/bin/env python3\n\"\"\"test_proxy_v14.py — N6.6f/v14 pièce 4 : proxy bout-en-bout états → chef → calibration.\n\nVerrouille :\n  1. chargement sha256 vérifié des états, du chef sérialisé … [4645 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Ajout des tests de calibration, paires et contrôles (2/4)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "old_string": "        self.assertEqual(self.res[\"controles_negatifs\"][\"determinisme\"][\"sha256_run1\"],\n                         self.res[\"controles_negatifs\"][\"determinisme\"][\"sha256_run2\"])", … [9914 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Nettoyage des tests (fusion de classe, test sha simplifié)

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "old_string": "        self.assertEqual(c[\"poids_permutes\"][\"graine\"], 0)\n        self.assertEqual(len(c[\"poids_permutes\"][\"permutation_atomes\"]), 14)\n\n\nclass TestProxyControlesEtRefus(TestProx … [440 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "old_string": "            dst = tmp / \"chef.npz\"\n            data = bytearray(ser.CHEF_CHECKPOINT_DEFAUT.read_bytes()) \\\n                if hasattr(ser, \"CHEF_CHECKPOINT_DEFAUT\") else bytearray((RA … [301 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Extraction des valeurs par article pour la fiche

- **bash** `{"command": "python3 - <<'EOF'\nimport json\nd=json.load(open('reports/proxy-v14-chef.json'))\nfor a in ('1','2','3'):\n    x=d['calibration']['articles'][a]\n    print(a, 'chef', {k:x['chef'][k] for k in ('couverture','inconnu','confiance','statut_l3_compte','n_mots_avec_degres','mots_contenu','mot … [683 caractères tronqués]`

  ```
1 chef {'couverture': 0.9412, 'inconnu': 0.0588, 'confiance': 0.2645, 'statut_l3_compte': {'vrai': 10, 'inconnu': 4, 'faux': 0}, 'n_mots_avec_degres': 16, 'mots_contenu': 17, 'mots_connus': 16}
1 lex  {'couverture': 0.9412, 'inconnu': 0.0588, 'confiance': 0.2451, 'statut_l3_compte': {'vrai': 11, 'inconnu': 3, 'faux': 0}, 'n_mots_avec_degres': 16, 'mots_contenu': 17, 'mots_connus': 16} div {'№': ['inconnu', 'vrai']}
2 chef {'couverture': 0.6415, 'inconnu': 0.3585, 'confiance': 0.1808, 'statut_l3_compte': {'vrai': 11, 'inconnu': 3, 'faux': 0}, 'n_mots_avec_degres': 34, 'mots_contenu': 53, 'mots_connus': 34}
2 lex  {'couverture': 0.6415, 'inconnu': 0.3585, 'confiance': 0.1638, 'statut_l3_compte': {'vrai': 11, 'inconnu': 3, 'faux': 0}, 'n_mots_avec_degres': 34, 'mots_contenu': 53, 'mots_connus': 34} div {}
3 chef {'couverture': 0.8333, 'inconnu': 0.1667, 'confiance': 0.2567, 'statut_l3_compte': {'vrai': 10, 'inconnu': 4, 'faux': 0}, 'n_mots_avec_degres': 5, 'mots_contenu': 6, 'mots_connus': 5}
3 lex  {'couverture': 0.8333, 'inconnu': 0.1667, 'confiance': 0.249, 'statut_l3_compte': {'vrai': 11, 'inconnu': 3, 'faux': 0}, 'n_mots_avec_degres': 5, 'mots_contenu': 6, 'mots_connus': 5} div {
… [2437 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Rédaction de la fiche `rapport-proxy-v14-chef.md` (1/2)

- **write** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-proxy-v14-chef.md", "content": "# Rapport — proxy bout-en-bout v14 : états natifs fins-de-mots → chef MLP torch → calibration → lexique\n\n> **Ligne de roadmap** : **N6.6f/v14 pièce 4** (proxy bout-en-bout, suite des pièc … [8458 caractères tronqués]`

  ```
<path>/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-proxy-v14-chef.md</path>
<type>file</type>
<content>
Created file
</content>
  ```

### 🤖 Assistant

⏵ Exécution des tests du proxy v14

- **bash** `{"command": "python3 tools/tests/test_proxy_v14.py -v 2>&1 | tail -60", "description": "Lancer test_proxy_v14.py en mode verbose"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py:73: ResourceWarning: unclosed file <_io.TextIOWrapper name='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/lexique-v14-30k.meta.json' mode='r' encoding='utf-8'>
  meta = json.load(open(meta_chemin, encoding="utf-8"))
ResourceWarning: Enable tracemalloc to get the object allocation traceback
test_calibration_head_directe (__main__.TestProxyV14.test_calibration_head_directe) ... ok
test_calibration_tete_et_memes_mots (__main__.TestProxyV14.test_calibration_tete_et_memes_mots) ... ok
test_chargements_et_sha (__main__.TestProxyV14.test_chargements_et_sha) ... ok
test_cli_rc_et_json (__main__.TestProxyV14.test_cli_rc_et_json) ... ok
test_controles_poids_non_triviaux (__main__.TestProxyV14.test_controles_poids_non_triviaux) ... ok
test_json_strict_et_determinisme (__main__.TestProxyV14.test_json_strict_et_determinisme) ... FAIL
test_livrables (__main__.TestProxyV14.test_livrables) ... ok
test_paires_alignees_et_ecart (__main__.TestProxyV14.test_paires_alignees_et_ecart) ... ok
test_predictions_chef_5_folds (__main__.TestProxyV14.test_predictions_chef_5_folds) ... ok
test_predictions_deterministes (__main__.Test
… [24138 caractères tronqués]
  ```

### 🤖 Assistant

⏵ Correction de l'assertion JSON strict dans le test

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "old_string": "        texte = (self.tmp / \"out.json\").read_text(encoding=\"utf-8\")\n        self.assertNotIn(\"NaN\", texte)\n        self.assertNotIn(\"Infinity\", texte)\n        relu = proxy.relire_ … [240 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py has been updated successfully.
  ```

- **edit** `{"file_path": "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py", "old_string": "import json\nimport pathlib\nimport shutil\nimport sys\nimport tempfile\nimport unittest\nimport subprocess", "new_string": "import json\nimport pathlib\nimport sys\nimport tempfile\nimport  … [29 caractères tronqués]`

  ```
The file /home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_proxy_v14.py has been updated successfully.
  ```

### 🤖 Assistant

⏵ Relance des tests après correction

- **bash** `{"command": "python3 tools/tests/test_proxy_v14.py -v 2>&1 | tail -30", "description": "Relancer test_proxy_v14.py"}`

  ```
/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lexique_v14.py:73: ResourceWarning: unclosed file <_io.TextIOWrapper name='/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/lexique-v14-30k.meta.json' mode='r' encoding='utf-8'>
  meta = json.load(open(meta_chemin, encoding="utf-8"))
ResourceWarning: Enable tracemalloc to get the object allocation traceback
test_calibration_head_directe (__main__.TestProxyV14.test_calibration_head_directe) ... ok
test_calibration_tete_et_memes_mots (__main__.TestProxyV14.test_calibration_tete_et_memes_mots) ... ok
test_chargements_et_sha (__main__.TestProxyV14.test_chargements_et_sha) ... ok
test_cli_rc_et_json (__main__.TestProxyV14.test_cli_rc_et_json) ... ok
test_controles_poids_non_triviaux (__main__.TestProxyV14.test_controles_poids_non_triviaux) ... ok
test_json_strict_et_determinisme (__main__.TestProxyV14.test_json_strict_et_determinisme) ... ok
test_livrables (__main__.TestProxyV14.test_livrables) ... ok
test_paires_alignees_et_ecart (__main__.TestProxyV14.test_paires_alignees_et_ecart) ... ok
test_predictions_chef_5_folds (__main__.TestProxyV14.test_predictions_chef_5_folds) ... ok
test_predictions_deterministes (__main__.TestPr
… [476 caractères tronqués]
  ```

- **bash** `{"command": "python3 -m pytest tools/tests/test_proxy_v14.py -q 2>&1 | tail -15", "description": "Relancer avec pytest si disponible"}`

  ```
..............                                                           [100%]
14 passed in 2.17s
  ```

### 🤖 Assistant

⏵ Vérification finale de l'état git et des livrables

- **bash** `{"command": "git status --porcelain -uall | grep -E 'proxy-v14|proxy_v14|__pycache__' | head -40; echo \"--- all status count\"; git status --porcelain -uall | wc -l; echo \"--- head report\"; head -10 reports/rapport-proxy-v14-chef.md | cut -c1-160", "description": "Vérifier fichiers créés et non-m … [14 caractères tronqués]`

  ```
?? reports/proxy-v14-chef.json
?? reports/rapport-proxy-v14-chef.md
?? tools/proxy_v14.py
?? tools/tests/test_proxy_v14.py
--- all status count
88
--- head report
# Rapport — proxy bout-en-bout v14 : états natifs fins-de-mots → chef MLP torch → calibration → lexique

> **Ligne de roadmap** : **N6.6f/v14 pièce 4** (proxy bout-en-bout, suite des pièces 1–3) · **Date** : 2026-12-18
> **Verdict (chiffre)** : ✅ **proxy mesuré sur 3 articles DUDH français (150 états × 5 folds moyennisés)** — calibration chef : couverture **0,8053**, inconnu *
> **Mesure** : `python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14` → `reports/proxy-v14-chef.json` strict relu, `work/proxy-v1
> **Dispositif** : états natifs fins-de-mots `work/adaptateur-v14/etats-fins-mots-dudh.npz` (150×384, sha256 vérifié) → chef `reports/chef-v14-mlp-torch.npz` + 
> **Contrôles négatifs** : poids permutés (atomes) et poids aléatoires (graine fixe) → prédictions **non triviales et divergentes** (normalisées, 10–13 atomes n
> **Ce qui pourrait le rendre faux** : corpus minuscule (3 articles, 53 paires, 47 mots uniques) ; couverture/inconnu sont ceux du lexique sur les mêmes mots (i
> **Limites**
… [308 caractères tronqués]
  ```

- **bash** `{"command": "python3 - <<'EOF'\nimport json, pathlib, hashlib\np=pathlib.Path('reports/proxy-v14-chef.json')\ndef interdit(x): raise ValueError(x)\nd=json.loads(p.read_text(encoding='utf-8'), parse_constant=interdit)\nprint(\"schema\", d['schema'], \"sous_lexique\", d['sous_lexique'], \"integre\", d … [503 caractères tronqués]`

  ```
schema drave.proxy-v14-chef sous_lexique True integre False
det a9f4e82f74ce7772d0305cb70729729f73690f41145eed7545ba58f923c87673
json_strict {'allow_nan': False, 'relecture_stricte': True, 'constantes_refusees': ['NaN', 'Infinity', '-Infinity'], 'sha256_mesure': 'a9f4e82f74ce7772d0305cb70729729f73690f41145eed7545ba58f923c87673'}
sha json 3a00068b078ca9eb1f1f053a6a5fbffb8c5ee9aeccc16475f00b49cfe35a356d
filesizes {'reports/proxy-v14-chef.json': 22602, 'reports/rapport-proxy-v14-chef.md': 8858, 'tools/proxy_v14.py': 39044, 'tools/tests/test_proxy_v14.py': 13696}
total 96
drwxr-xr-x. 1 stephane stephane    84 18 déc 11:48 .
drwxr-xr-x. 1 stephane stephane  8254 18 déc 11:48 ..
-rw-r--r--. 1 stephane stephane 22602 18 déc 11:48 mesure-copie.json
-rw-r--r--. 1 stephane stephane 73521 18 déc 11:48 predictions-chef-dudh.npz
  ```

### 🤖 Assistant

⏵ Envoi du résultat autoporteur à l'agent parent

- **send_message** `{"agent_id": "40e0ebff-e131-4bc9-8561-8c483e28d8b8", "message": "N6.6f/v14 pièce 4 livrée (proxy bout-en-bout, sans toucher aux fichiers existants, aucun commit/git add).\nFICHIERS : tools/proxy_v14.py (821 l.), tools/tests/test_proxy_v14.py (14 tests verts, pytest et unittest), reports/rapport-prox … [1987 caractères tronqués]`

  ```
message delivered to agent 40e0ebff-e131-4bc9-8561-8c483e28d8b8
  ```

### 🤖 Assistant

⏵ 1. Fait — chiffre : proxy bout-en-bout mesuré (chef sous le lexique, non intégré) : couverture 0,8053, inconnu 0,1947, confiance chef 0,2340 vs lexique 0,2193, statut Ł3 31 vrai/11 inconnu/0 faux vs 33/9/0 (2 divergences №) ; 53 paires : corr. centrée 0,0745, MRR 0,1262 (aléatoire 0,0944, identité lexique 1,0 triviale).
2. Fichiers — tools/proxy_v14.py, tools/tests/test_proxy_v14.py, reports/rapport-proxy-v14-chef.md, reports/proxy-v14-chef.json, work/proxy-v14/{predictions-chef-dudh.npz,mesure-copie.json} ; aucun fichier existant modifié.
3. Mesure — python3 tools/proxy_v14.py --json reports/proxy-v14-chef.json --work work/proxy-v14 → 3 articles DUDH, 150 états, 5 folds moyennisés, 76 mots de contenu dont 55 connus ; 14 tests verts (pytest 14 passed).
4. Contrôle négatif — poids permutés/aléatoires non triviaux et divergents (écart max 0,546/0,515, MRR 0,091/0,104) ; texte mélangé → couverture 0/inconnu 1/14 inconnu ; sha256 altéré refusé (sha256_altere, CALIB_LEX_SHA256) ; déterminisme identique ; JSON strict.
5. Ce qui pourrait le rendre faux — 3 articles/53 paires/47 mots ; couverture-inconnu partagés avec le lexique ; corr. profil 0,9777 portée par le profil moyen (corr. centrée 0,0745) ; confiance non validée ; moyenne 5 folds = choix ; MRR non comparable au checkpoint.
6. Limites — non testé : rôles/ordre/identité, intégration moteur, golden 3 articles, au-delà des 3 articles DUDH, torch/réentraînement ; texte mélangé sans états natifs précalculés.
7. Prochaine action — accepter la mesure du proxy ou entraîner une tête 384→14 sur paires DUDH pour réduire l'écart de structure par mot.
8. Diff d'état (en-cours) — Proxy v14 pièce 4 mesuré : 3 articles DUDH, 150 états, chef 5 folds, calibration couverture 0,8053, confiance 0,2340 vs lexique 0,2193, statut Ł3 31/11/0 vs 33/9/0, 53 paires corr. centrée 0,0745, MRR 0,1262 vs 0,0944 ; chef sous lexique, non intégré ; 14 tests verts.
9. Commit — aucun (pas de git add, aucun fichier existant modifié).
10. Blocage — aucun.

