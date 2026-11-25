# Session f782eaac — Optimisation Drave natif par adressage Huffman

> **Journaux :** [le jour](../../2026-11-24/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-24 07:39 |
| Durée | 24.2 h |
| Tours | 15 |
| Messages | 955 |
| Appels d'outils | 923 |
| Fichiers touchés | 25 |
| Commandes | 729 |
| Sous-agents | 0 |
| Commits | 98 |
| Compactages de contexte | 1 |

## Objectifs déclarés

- **create** — Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 grain
… [411 caractères tronqués]
- **complete** — Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 grain
… [411 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)

**Tour 2** — on est sur le tarif économique, profites-en pour voir tout ce qui peut être fait pour le modèle natif et le moteur drave

**Tour 3** — fait les améliorations au moteur, ensuite au natif

**Tour 4** — continue en autonomie jusqu'à l'heure de fin du tarif réduit DeepSeek

**Tour 5** — c'est trop tranquille, fais un suivi périodique pour t'assurer que les tâches avancent

**Tour 6** — où en est-on

**Tour 7** — où en est-on

**Tour 8** — continue "Ce qui tourne, et après", il reste un GPU des des coeurs de libres

**Tour 9** — go

**Tour 10** — continue en mode autonome jusqu'à demain 8h

**Tour 11** — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et é … [881 caractères tronqués]

**Tour 12** — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et é … [881 caractères tronqués]

**Tour 13** — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et é … [881 caractères tronqués]

**Tour 14** — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et é … [881 caractères tronqués]

**Tour 15** — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résidence du MoE 18,56 Go (débit avec et sans cache d'experts, PPL, RAM/VRAM), écrire la fiche et le JSON, committer ; (2) la campagne de nuit du chantier listes — le pas d'apprentissage est l'artefact, à 3 graines sur deux tailles, plus la passe de portes de fin de nuit — exécutée et é … [881 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif  … [122 caractères tronqués]

*165 appels d'outils.* Actions notables :

- bash — List root and check doc sizes
- bash — Show recent commits and status
- read
- bash — Find Huffman references across repo
- bash — List recent journal dirs and reports
- bash — Find address-related reports
- bash — Inspect source tree
- bash — List source files and native tools
- bash — Check native tool sizes and gates
- bash — Read DRVM format head
- bash — Check time, GPU, CPU, disk
- bash — Grep docs for adressage/Huffman
- bash — Read glossary family section, find 2.17 case
- bash — Read gap-coding and unary glossary entries
- … et 138 autres

**Synthèse produite :**

⏵ Clôture du cycle Listes : résultat mesuré, fiche, porte, état et commits

\## 1. La révision demandée (roadmap + état + derniers essais)

**Ce que l'état disait** : le chantier A5 est clos — le support des poids est **au plancher d'entropie** (0,3 % près), l'**ordre des adresses ne gagne que 0–2,5 %**, la localité est nulle, et le ternaire est à son plancher. La théorie [`deux-entropies.md`](docs/theorie/deux-entropies.md) en tire : *la structure s'impose à l'init, elle ne se découvre pas*. Le natif (N) est la ligne qui doit en hériter.

**La question qui restait** : l'**adressage Huffman** (codes courts aux adresses fréquentes) pouvait-il battre le code d'ensemble ? La réponse a été tranchée, en négatif **et** en positif.

\## 2. Ce qui a été construit

| pièce | rôle |
|---|---|
| [`tools/codec_listes.py`](tools/codec_listes.py) | Huffman canonique **Kraft vérifié** + aller-retour, bitmap, Elias gamma, **écarts entropiques**, blocs, **préfixe partagé + queue**, et les **planchers** (`log₂ C(N,k)`, `k·H(π)`, `log₂ C(N−h,k−h)`), codebook **compté** |
| [`tools/bench_listes.py`](tools/bench_listes.py) | le **tout petit `drave-n0`** : 575 540 paramètres, octets, 3 blocs, FFN lu comme **432 listes de 1 024 adresses** ; 5 variantes, mêmes fenêtres/graines, export DRVM, checkpoints |
| [`tools/porte-codec-listes.sh`](tools/porte-codec-listes.sh) | la porte : invariants, refus d'un code indécodable, cohérence des chiffres publiés |
| [`tools/nuit-listes.sh`](tools/nuit-listes.sh) | la campagne préparée (W = 2 048, 5/10/25 %, 3 graines, 2 500 pas, GPU) |
| [`reports/rapport-listes-huffman.md`](reports/rapport-listes-huffman.md) + [JSON](reports/listes-huffman-rodage.json) | la fiche (chiffres, dispositif, contrôles, ce qui pourrait la rendre fausse) |

\## 3. Le verdict mesuré (10 % de densité, 3 graines)

| variante | bpb | Δ | support (bits/liste) |
|---|---:|---:|---:|
| dense (référence) | 3,6514 | — | — |
| prune → réentraînement | 3,6788 | +0,0274 | 480,2 |
| masque uniforme imposé | 3,6639 | +0,0125 | 479,9 |
| **préfixe partagé imposé** | **3,6623** | **+0,0109** | **293,7 (−38,4 %)** |
| **préfixe + queue Zipf** | **3,6587** | **+0,0073** | **250,1 (−45,5 %)** |

- **Huffman sur adresses absolues : dominé** — 1 008 bits/liste, soit **×2,10** le code d'ensemble et **0,985 b/poids** (le bitmap). Il est **invariant par permutation** (0,0000 bit, vérifié) : ni l'ordre, ni la localité, ni un préfixe ne peuvent le nourrir.
- **Ce qui gagne** : le préfixe partag
… [1256 caractères tronqués]

### Tour 2 — on est sur le tarif économique, profites-en pour voir tout ce qui peut être fait pour le modèle natif et le moteur drave

*52 appels d'outils.* Actions notables :

- bash — Check gate pass status
- bash — Inventory native checkpoints and DRVMs
- bash — Read native plan doc
- bash — Check Rust engine tensor/quant support
- bash — Inspect native checkpoints config
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/listes_modele.py`
- bash — Measure list cost on the 11.8M native model
- bash — Launch 73M list measurement in background
- bash — Read backlog dependency frontier
- bash — Check backlog frontier
- bash — Read frontier section
- bash — Check plan doc and 73M progress
- bash — Check DRVM validation of dtype/quant
- bash — Wait for 73M measurement
- … et 35 autres

**Synthèse produite :**

⏵ Bilan de la fenêtre économique : deux mesures neuves, deux scripts de nuit, la file du natif

\## Ce que la fenêtre a produit (mesuré, pas supposé)

**1. Le prix d'un FFN natif en listes** ([fiche](reports/rapport-listes-modele-natif.md)) — sur les **deux vrais** `drave-n0` (11,8 M, W = 2 304 et 73,4 M, W = 5 120) :

| densité | 11,8 M | 73,4 M | vs ternaire dense |
|---|---:|---:|---:|
| 10 % | **0,571 b/poids** | **0,571** | ×3,50 |
| 20 % | 0,927 | 0,927 | ×2,16 |
| 40 % | 1,399 | 1,399 | ×1,43 |

Le coût ne dépend **que de la densité** (même chiffre au millième sur deux largeurs) — et les deux modèles ont **zéro hub** : le 0,571 est le plancher du régime « découvrir ».
**Le fichier, lui, ne gagne que ×4,4** (11,8 M) et ×4,8 (73,4 M) : le FFN devient ×56 plus petit, mais les 10 Mo de tenseurs non-FFN en f32 deviennent le poste dominant. À 8 bits pour le dense : **×15 à ×16**.

**2. Le négatif de vitesse** — à 10 % de densité, un GEMV CSR est **deux fois plus lent** que le dense BLAS (scipy ×0,51, torch ×0,49) ; le dense est borné par la bande passante (91 Go/s). Un noyau dédié pourrait gagner ×3 : **c'est un problème de noyau, pas d'information**. Le format gagne des octets, pas du temps — pour l'instant.

**3. Le rodage à l'échelle** — le script de nuit tourne sur la config 11,8 M : **−39,4 %** de support (656 contre 1 082 bits/liste), **17 s les 100 pas**, donc **≈ 51 min** pour la campagne complète : le dispositif est validé.

\## Le natif : ce qui peut être fait

| # | item | ce qui manque | coût | critère |
|---|---|---|---|---|
| 1 | **11,8 M en listes imposées** | rien — `tools/nuit-natif-listes.sh` | ~51 min GPU | bpb contre dense à pas égaux |
| 2 | **le même à 34 M** | `--dim 296` | 1 nuit | le gain tient-il à l'échelle ? |
| 3 | **quantifier le dense non-FFN (8 bits)** | un quantificateur + PPL | 1 nuit | le fichier : ×4,4 → ×15 |
| 4 | **la consigne courte (N4)** | `tools/sft_natif.py`, 4 consignes tenues à l'écart | 1 nuit | 0/4 → ? |
| 5 | **la porte propre de N2 (écart 0,29)** | un run au corpus épinglé, `--compteur-suite` | 1 nuit | l'écart au plancher |
| 6 | **la mémoire (R2.1)** | le tampon gelé en entrée de bloc | 1 nuit | le **+0,879** lu est-il utilisé ? |
| 7 | **R1.1 — l'état de section à 1 000 o** | un schéma hiérarchique | 1–2 j + nuit | PPL stable, pas un point isolé |
| 8 | **la sortie précoce réglée** | le seuil par l'amplitude, pas par la longueur | 1 j | −24 % de temps pour < 1,6 point |
| — | *N5 (50–100 M)* | le verdict 
… [1582 caractères tronqués]

### Tour 3 — fait les améliorations au moteur, ensuite au natif

*156 appels d'outils.* Actions notables :

- bash — Inspect Rust DRVM tensor reading
- bash — Read Rust tensor accessor
- bash — Find where tensors become f32
- bash — Read Rust native tensor conversion
- bash — Read Rust Tenseur struct and parsing
- bash — Check Rust binary and Tenseur literals
- bash — Add liste-h matrix codec
- bash — Factor canonical codes and re-run autotest
- bash — Round-trip test of the liste-h codec
- bash — Fix zero-rounding and re-test
- bash — Refactor manifest helper and smoke test export
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_listes.py`
- bash — Fix nnz and patch numpy reader
- bash — End-to-end test: f32 DRVM vs liste-h DRVM
- … et 135 autres

**Synthèse produite :**

⏵ Clôture : moteur livré, natif entraîné et mesuré

\## 1. Le moteur — `liste-h` entre dans DRVM

**Ce qui est construit et vérifié :**

| pièce | ce qu'elle fait |
|---|---|
| `codec_listes.py` | format v1 : **préfixe partagé** (hubs à 100 %), **écarts entropiques** (Huffman canonique, Kraft vérifié, codebook compté), valeurs **int8 ou ternaires**, une échelle f32 par liste, **version de payload** |
| `drvm_listes.py` | convertit un point de contrôle en DRVM dont les **3 matrices FFN** sont `quant="liste-h"` (même manifeste que l'export de référence) |
| `drvm_infere.py` | décode le payload ; refuse une `quant` inconnue |
| `native.rs` / `drvm.rs` | **refus explicite** (code 3, format nommé) — et la `quant` du manifeste est enfin **lue**, `max_pos` **déclaré** |
| `porte-drvm-listes` | support exact, parité de logits, refus Rust, manifeste |

**Les chiffres qui décident** (mêmes poids, même validation) :

| rangement | bpb | Δ | fichier |
|---|---:|---:|---:|
| f32 | 3,61833 | — | 2,302 Mo |
| **structure entraînée 10 % + `liste-h`** | **3,62369** | **+0,0054** | **0,618 Mo** |
| même format, **compressé après coup** | 4,29187 | **+0,6735** | 0,627 Mo |

**×62 entre « imposer » et « compresser après coup »**, à taille identique.

Et le décodeur est le goulot : 147 ms (f32) contre **1 287 ms** (liste-h) — le Huffman bit à bit en Python. Nommé, chiffré, à vectoriser.

\## 2. Le natif — 11,3 M, 3 000 pas, 8 courses (67 min GPU)

| variante | bpb | Δ vs dense | adresses |
|---|---:|---:|---:|
| dense | 2,1137 | — | 1 085,6 bits/liste |
| **préfixe imposé** | **2,3409** | **+10,8 %** | **656,1 (−39,4 %)** |
| prune → réentraînement | 2,3576 | +11,5 % | 1 085,5 |
| masque aléatoire | 2,3963 | +13,4 % | 1 085,6 |

- **Le préfixe gagne** (−0,017 contre le prune, −0,055 contre le hasard) et coûte **1,65× moins d'adresses**.
- **Mais 10 % de FFN coûtent +10,8 %** : le « gratuit » du banc de 575 k ne tient pas à cette échelle.
- Encodé, le modèle entraîné est **sans perte mesurable** : **45,20 → 9,40 Mo (×4,81)**.
- **Pareto à taille égale** : à 9,4 Mo, il bat le dense 2 bits de **0,41 bpb** et le ternaire de **0,51** ; au-dessus de ~11 Mo, le **dense 4 bits** reprend la main. **La niche du format est la compression forte.**

\## 3. Ce qui a changé dans le plan

Le format n'est **pas** un gain universel : il gagne quand on descend très bas (≤ ~11 Mo pour un 11,3 M), et il perd face au 4 bits au-dessus. La prochaine mesure décisive est donc **la courbe de densité (5/25 
… [991 caractères tronqués]

### Tour 4 — continue en autonomie jusqu'à l'heure de fin du tarif réduit DeepSeek

*45 appels d'outils.* Actions notables :

- bash — Check clock and state
- bash — Add int4 value mode
- bash — Inspect the values section
- bash — Clean int4 branch and test
- bash — Exact Pareto with int4
- bash — Replace the estimated Pareto with exact numbers
- bash — Update JSON and state
- bash — Trim state and commit exact Pareto
- job_output
- bash — Implement table-based Huffman decoder
- bash — Measure load time after the table decoder
- bash — Dense shortcut and re-measure load
- bash — Record decoder improvement and commit
- bash — Update state and commit decoder improvement
- … et 24 autres

**Synthèse produite :**

⏵ Fin de la remisée : bilan du bloc autonome (18 h 20 → 19 h 30) et suite lancée

\## Ce que le bloc autonome a ajouté

**1. Le Pareto n'est plus estimé, il est mesuré** — ajout du mode **`int4`** au format (deux valeurs par octet) et du **dense formaté** :

| format | bpb | Δ vs f32 | fichier |
|---|---:|---:|---:|
| f32 | 2,0906 | — | 45,20 Mo |
| dense int8 (formaté) | 2,0906 | +0,0001 | 17,55 Mo |
| **dense int4 (formaté)** | **2,1049** | **+0,0143** | **12,90 Mo** |
| **`hubs` 10 % + `liste-h` int8** | **2,3186** | **+0,2280** | **9,40 Mo** |
| `hubs` 10 % + int4 / ternaire | 2,3421 / 2,5246 | +0,25 / +0,43 | 8,93 / 8,58 Mo |
| dense 2 bits (en mémoire) | 2,7294 | +0,6388 | 10,36 Mo |

Le listé **bat le 2 bits de 0,41 bpb** et le ternaire de 0,51 ; le **dense int4 reprend la main au-dessus de ~11 Mo**. Niche étroite, réelle, chiffrée.

**2. Le décodeur à table** (préfixe λ bits) + raccourci dense :
- creux 10 % : **1 287 → 605 ms** ;
- **dense int8 : 1 697 → 149 ms, plus rapide que le f32** (173 ms) avec 2,6× moins d'octets.

**3. La courbe de densité** (4 courses, 34 min GPU) : le préfixe imposé **gagne aux trois points** — −0,093 (5 %), −0,055 (10 %), −0,071 (25 %) — et le coût de la parcimonie **décroît** : **+14,7 % → +10,8 % → +5,0 %**.

**4. Le miroir (règle 6)** : la **sortie perd moins que l'entrée** — 0,952 de mots valides contre 0,971 pour +10,8 % de bpb ; le contrôle aléatoire tombe à **0,345**, le banc discrimine.

**5. L'alerte de reproductibilité** : `mix1024-100m-30k.pt` ne reproduit pas son `ppl_val` (2,9406 annoncé, **38,72** par la même fonction, **45,25** par le moteur Rust), fichier et corpus vérifiés — trois corrections proposées au trainer.

\## État

- Commits : `c93baa9f` (Pareto), `85632970` (décodeur), `dd106831` (alerte), `3b39a472` (miroir), `d67d0810` (densités), `c4c19748`, `7d6cc3c7` (journal). Arbre propre.
- **T0 3 997/4 000**, revue de documentation ✅, portes `etat`, `tableaux`, `codec-listes`, `drvm-listes` vertes ; `ressources` réparée (règle 11) ; `reflexe` conditionnelle (GPU occupé) ; `indice`/`melange` structurelles tolérées.
- Deux dépassements **antérieurs** restent : `docs/README` (1 022/1 000) et `roadmap` (9 3xx/9 000).

\## Lancé pour la nuit

**`reports/listes-natif-6000.json`** — le modèle creux **rattrape-t-il** avec plus de pas ? (dense contre `hubs`, 6 000 pas, ~34 min GPU, lancé à 19 h 37).
Suivi : `tail -f work/listes/natif-6000.log`. Ensuite : `bash tools/nuit-listes.sh` pour la courbe W = 2 048, puis
… [109 caractères tronqués]

### Tour 5 — c'est trop tranquille, fais un suivi périodique pour t'assurer que les tâches avancent

*65 appels d'outils.* Actions notables :

- bash — Poll the 6000-step campaign
- bash — Read the 6000-step results
- bash — Add non-FFN 8-bit quantization and measure
- bash — Fix checkpoint collision and launch the 6000-step Pareto
- bash — Poll the Pareto run
- bash — Measure the 6000-step Pareto points
- bash — Complete the 6000-step Pareto with dense 2-bit
- bash — Write up the 6000-step result and the new Pareto
- bash — Update the state with the 6000-step result
- bash — Trim and commit the 6000-step findings
- job_output
- bash — Launch the W=2048 bench curve
- bash — Check implantation docs style
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-liste-h.md`
- … et 38 autres

**Synthèse produite :**

⏵ Bilan du suivi périodique (19 h 37 → 23 h 27) : 4 campagnes, 62 courses, 3 contrôles, tout est écrit et committé

\## Le journal du suivi

| heure | vérification | action prise | résultat |
|---|---|---|---|
| 19 h 37 | lancement 6 000 pas | — | dense contre `hubs`, 2 courses |
| 20 h 46 | **terminé** (je l'avais perdu de vue) | collecte + fiche | dense **1,8948**, hubs **2,1645** : l'écart **s'élargit** (+0,2272 → +0,2697) |
| 21 h 06 | GPU libre | lance la campagne **W = 2 048** | 45 courses, 70 min |
| 21 h 15 → 22 h 15 | 5 polls (le moniteur donne 12/45, 24/45, 35/45, 43/45) | corrige 2 fois le moniteur (ETA faux, faux « processus mort ») | — |
| 22 h 18 | **45/45** | `table_campagne.py` + fiche | préfixe **−41/−39/−35 %**, Huffman **×1,7-3,3** ; mais **la qualité s'inverse** : à 1,85 M le masque bat le dense de **0,37 à 0,54 bpb** |
| 22 h 29 | fiche : « confondant d'init non levé » | lance le **contrôle d'init** (6 courses) | `libre_echelle` **3,6327** contre `libre` **3,5759** : **l'init n'explique rien** |
| 22 h 45 | l'écart 1,85 M / 11,3 M intrigue | lance le **point 2,76 M** (9 courses) | parcimonie **−0,754** ; le dense **ne bouge pas** (+0,014 quand la capacité +50 %) |
| 23 h 07 | « plateau du dense ? » | lance le **contrôle 5 000 pas** (2 courses) | dense 3,4485, masqué 2,5605 : **pas un plateau**, l'écart **s'élargit** (−0,888) |
| 23 h 27 | `git status` vide, GPU au repos, aucun `bench_listes` | clôture | **arbre propre**, T0 **3 976/4 000** |

**62 courses, 4 campagnes, 3 contrôles, 8 commits** — aucun run perdu, aucun OOM, aucune attente.

\## Ce que le suivi a produit

**1. Deux outils** (le suivi lui-même) :
- [`tools/suivi_campagne.sh`](tools/suivi_campagne.sh) — courses faites/total, course en cours et son pas, ETA sur la durée moyenne du processus, **code 1** sur OOM/traceback/processus mort ;
- [`tools/table_campagne.py`](tools/table_campagne.py) — la table markdown d'une campagne (bpb ± écart-type, coût des adresses, gain du préfixe par densité).

**2. Trois résultats qui changent la lecture** :
- **le code d'adresses tient** : le préfixe partagé donne **−35 à −41 %** sur trois largeurs (1 024, 2 048, 2 304) et quatre campagnes ; Huffman reste dominé (×1,7 à ×3,3) ;
- **la qualité, elle, n'est pas universelle** : à **1,85-2,76 M** la parcimonie **aide** (−0,45 à −0,75 bpb), à **11,3 M** elle **ampute** (+0,23) ; le dense ne profite pas de la capacité dans le petit régime, et le masqué converge plus vite et plus bas ;
- **le contrô
… [852 caractères tronqués]

### Tour 6 — où en est-on

### Tour 7 — où en est-on

*4 appels d'outils.* Actions notables :

- bash — Relever l'état courant
- bash — Vérifier budgets et nombre de commits du jour
- bash — Inspect the 34M config
- bash — Lancer le point 34 M (prochaine action désignée)

**Synthèse produite :**

⏵ Point d'état

\## Le moment

Mardi 24/11, **7 h 40**. La fenêtre GPU est encore ouverte (jusqu'à 11 h 30) : je viens de lancer le **point 34 M** (3 courses, ~60 min, GPU à 15,8/16 Go). Entre 23 h 27 et maintenant, **rien n'a tourné** — la nuit est passée sans script programmé, c'est le seul trou du cycle.

\## Le chantier Listes — où en est le savoir

**Le moteur (fait, mesuré, spécifié)**

| pièce | état |
|---|---|
| format `liste-h` v1 dans DRVM | hubs (100 %), écarts entropiques (Kraft), valeurs int8/int4/ternaire, échelle par liste, **version de payload** |
| décodeur numpy | parité **1,4·10⁻⁴** des logits de référence ; **à table** : dense int8 **149 ms** contre 173 au f32 (2,6× moins d'octets) |
| moteur Rust | **refuse** explicitement (code 3, format nommé) — il ne lit pas des f32 qui n'en sont pas |
| spec | [`docs/implantation/format-liste-h.md`](docs/implantation/format-liste-h.md) — octet-à-octet, décodage, règles de l'encodeur |
| portes | `codec-listes` et `drvm-listes` vertes |

**Les chiffres (11,3 M, 6 000 pas, tout mesuré par le décodeur)**

| format | bpb | fichier |
|---|---:|---:|
| f32 | **1,8698** | 45,20 Mo |
| dense int8 + non-FFN 8 bits | 1,8704 | 11,77 Mo |
| **dense int4 + non-FFN 8 bits** | **1,8916** | **7,12 Mo** |
| **`hubs` 10 % + `liste-h` + non-FFN 8 bits** | **2,1304** | **3,61 Mo (×12,5)** |
| dense 2 bits + non-FFN 8 bits | 2,8248 | 4,33 Mo |

**La niche du format est étroite et réelle : sous ~6 Mo**, il bat le 2 bits de 0,69 bpb ; au-dessus, le 4 bits gagne.

**Le code d'adresses est stable, la qualité non**

- préfixe partagé : **−41 % / −39 % / −35 %** d'adresses à 5/10/25 %, sur **trois largeurs** (1 024, 2 048, 2 304) et quatre campagnes ; Huffman **×1,7 à ×3,3** (toujours dominé) ;
- **l'énigme** : à 1,85-2,76 M la parcimonie **aide** (−0,45 à −0,75 bpb), à 11,3 M elle **ampute** (+0,23) et l'écart **s'élargit** avec les pas (−0,888 à 5 000 pas). Les contrôles **écartent** l'init et le manque de pas ; le mécanisme reste non identifié (dynamique du FFN dense, échelle d'activation, routage des experts).

**Une alerte ouverte** : `mix1024-100m-30k.pt` ne reproduit pas son `ppl_val` (2,9406 annoncé, **38,72** remesuré, **45,25** par le Rust) — trois corrections proposées au trainer.

\## Le reste du dépôt

**93 portes** : à la dernière passe **87/5** — `indice` et `melange` structurelles (tolérées), `tableaux` et `ressources` **réparées**, `reflexe` **conditionnelle** (elle a besoin du GPU que l'agent occupe). **T0 3 
… [724 caractères tronqués]

### Tour 8 — continue "Ce qui tourne, et après", il reste un GPU des des coeurs de libres

*71 appels d'outils.* Actions notables :

- bash — Lancer le diagnostic sur le GPU 1
- bash — Corriger top_k et relancer le diagnostic
- bash — Diagnostiquer l'échec du run 1 expert
- bash — Corriger top_k (regex) et relancer
- bash — Voir les modules Rust
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/liste_h.rs`
- bash — Brancher le décodeur Rust et compiler
- bash — Tester le décodage Rust
- bash — Parité numpy / Rust sur le payload
- bash — Parité sur 2000 octets
- bash — Parité sur 250 octets (max_pos 257)
- bash — Voir le panic Rust
- bash — Parité sur un texte UTF-8 propre
- bash — Mettre la porte à jour (parité + refus d'une quant inconnue)
- … et 46 autres

**Synthèse produite :**

⏵ Bilan du bloc « ce qui tourne, et après » — tout est terminé, écrit et committé

\## Ce qui a tourné (et ce qu'il en reste)

| chantier | dispositif | résultat |
|---|---|---|
| **34 M** (GPU 0) | dense / masqué, 2 500 pas | dense **2,0924** · masqué **2,2207** → la parcimonie perd |
| **routage** (GPU 1) | 1 expert de 2 048, sans routeur | dense 3,6112 · masqué **2,7192** → **hypothèse écartée** |
| **pas d'apprentissage** | dense à `lr` 3e-3 / 1e-2 | 3,8895 / 4,7856 → **écartée** (plus grand = pire) |
| **localisation** | masquer une seule moitié du FFN | **entrée 2,7726** < sortie 2,8002 < les trois 2,8364 |
| **plan 2×2** | 3 tailles × 2 recettes | **le signe suit le `lr`, pas la taille** |
| **décodeur Rust** (CPU) | `liste_h.rs`, table + codes canoniques | **même perplexité que numpy** (3,5843 / 284,1022), refuse une `quant` inconnue |
| **exécution creuse** | CSR vs cuBLAS, GPU au repos | **×2,12** (lot 1) et **×1,29** (lot 64) à 10 % ; ×0,5 au-delà ; CPU ×0,5 ; BSR ×0,5 |
| **distribution** | activations réelles, k-WTA | **×2,67** d'octets en moins (25 % de densité, identique sur les 6 blocs) |

**La conclusion du chantier** : l'avantage du masque est un **artefact de pas** — à `lr` 1e-3 il
gagne jusqu'à −1,32 bpb, à 5e-4 le dense gagne partout (+0,13 à +0,38). Le masque **amortit un
pas trop grand** ; il n'apprend rien de plus. Ce qui survit : le **code d'adresses** (préfixe
−1,35 à −1,41), le **format** (÷3,7 à ÷12,5, quasi sans perte), et les **deux autres axes**, qui
sont maintenant **mesurés** : exécution ×1,3 à ×2,1 sur GPU à 10 %, distribution ×2,67.

\## Deux corrections assumées

1. **La courbe de capacité était confondue** avec la recette : le plan 2×2 le prouve (même modèle
   de 2,76 M, −0,754 ou +0,304 selon le `lr`).
2. **La mesure d'exécution était prise pendant deux entraînements** : au repos, le lot 1 passe de
   **×1,09 à ×2,12**. Un noyau irrégulier souffre plus de la contention que cuBLAS.

\## État

Arbre **propre**, **aucun job**, GPU **libres** (1 MiB — le serveur local n'occupe plus les
cartes), T0 **4 000/4 000**, revue de documentation verte, 12 commits sur le bloc.

\## Et après

1. **A2.6 — les clusters et les bandes** (`materiel.rs`) : le GPU est libre, c'est la prochaine
   ligne du chantier A.
2. **Le noyau structuré** (CUDA, 2:4 ou tuilage) : le seul chemin qui peut donner un ordre de
   grandeur sur l'exécution — le BSR de PyTorch n'y arrive pas (×0,5).
3. **Le bus réel** entre deux processus (`--flux-serveur`) : fair
… [58 caractères tronqués]

### Tour 9 — go

*97 appels d'outils.* Actions notables :

- bash — Lire la fiche du branchement A2.6
- bash — Voir la ligne A2.6 de la roadmap
- bash — Voir les modèles et les clusters disponibles
- bash — Lire le helper et le support des clusters
- bash — Lire clusters.rs
- bash — Chercher l'outillage des clusters
- bash — Voir le chargement cluster dans main.rs
- bash — Vérifier les API et le site de la trace
- bash — Voir la structure Gguf et le listage des clusters
- bash — Chercher un constructeur de GGUF de test
- bash — Lire le constructeur de clusters de test
- bash — Rendre le scan des experts cluster-aware
- bash — Ajouter le test des clusters et le lancer
- bash — Suite de tests Rust et rebuild
- … et 72 autres

**Synthèse produite :**

⏵ A2.6 est clos et la passe de portes rend son verdict — je clôture

\## A2.6 — clos (les trois pièces qui manquaient)

**1. Les clusters sont comptés.** `octets_experts_par_jeton` cherchait les tenseurs d'experts au
nom exact ; dans un Gguf fusionné ils sont préfixés (`cl2/blk.7.ffn_gate_exps.weight`), donc le
scan rendait **0** et la règle refusait de trancher. Elle cherche par **suffixe** et **somme**.
Le test le prouve : deux clusters d'un tenseur 2×3×3 f32 → **144 octets**, et **72 par jeton**
(2 experts lus sur 4). **149 tests verts.**

**2. La décision est branchée.** La règle ne dit plus « refuse ou passe », elle dit le **support** :
`Vram` crée le cache, `Ram` le refuse (« le support est la mémoire, pas la carte »), `Err` ne crée
rien. Vérifié sur le vrai 30B :

| réglage | trace |
|---|---|
| budget 1,0 s | `1.10 Go/jeton · 8 lecteurs · 6.99 Go/s · 156.9 ms/jeton → **VRAM**` · cache **29,0 Go** |
| budget 0,05 s | `cache d'experts **REFUSÉ** par la règle de placement` |

`DRAVE_COUT_MAX_S` rend le budget réglable — et le test `les_vars_lues_sont_completes` m'a
attrapé : toute lecture `DRAVE_*` doit être déclarée dans `VARS_LUES`, la liste ne pourrit pas
en silence.

**3. La roadmap suit** : A2.6 clos, la prochaine action désignée est **A6.2** (le MoE 18,56 Go).

\## La passe de portes

**93 portes, 90/3** (journal `work/portes-1124-12h33/`) :

- `indice` (874 s) et `melange` (107 s) — **structurelles**, tolérées de référence ;
- `sessions` — **de circonstance** : deux mandats au heartbeat périmé (un mandat mort depuis
  5 h 30, passé `en pause` ; le mien, rafraîchi). **Repassée verte** après la passe.

`codec-listes`, `drvm-listes`, `a2.6-experts`, `etat`, `tableaux` : vertes. La référence de
non-régression porte la passe du 24/11.

\## État

Arbre **propre**, T0 **4 000/4 000**, revue de documentation verte, journal à jour, aucun run.

\## La suite

**A6.2 — le MoE local** (18,56 Go pour 16 Go de carte, PPL 37,2013, résidence 16 GiB) : la
question est le **débit de résidence** — combien de jetons par seconde quand les experts sont
streamés, et ce que le cache VRAM y change. Le dispositif est prêt (`DRAVE_GPU_EXPERTS`,
`DRAVE_PREILIRE*`, la trace des experts à 1,10 Go/jeton) ; il manque la mesure comparative
avec/sans cache sur une génération, et elle est bornée (~20 min sur le 30B).

### Tour 10 — continue en mode autonome jusqu'à demain 8h

*57 appels d'outils.* Actions notables :

- create_goal
- todo_write
- bash — Trouver la fiche A6.2
- bash — Voir ce que dit la roadmap sur A6.2
- bash — Lire le protocole A6.2
- bash — Chercher le harnais A6.2/A8.3b2
- bash — Lire le harnais de mesure du lot
- bash — Lire le corps du harnais
- bash — Voir l'offload des experts
- bash — Lancer la mesure A6.2 (lot et offload)
- bash — Suivre la mesure A6.2
- bash — Voir la série B (cache RAM)
- bash — État du job A6.2
- bash — Corriger le harnais et relancer la série B
- … et 37 autres

**Synthèse produite :**

⏵ A2.6 clos, A6.2 mesuré et corrigé, la nuit programmée — je laisse tourner et je reprendrai aux résultats

\## Ce qui est fait dans cette première moitié de la session autonome

| heure | chantier | résultat |
|---|---|---|
| 14 h 45 | **A2.6 — les clusters** | le scan cherchait le nom exact, le Gguf fusionné préfixe (`cl2/…`) : il rendait **0**. Par suffixe, il **somme** les clusters — test synthétique **144 octets**, **72 par jeton** (2 experts lus sur 4), 149 tests verts |
| 15 h 20 | **A2.6 — la décision** | la règle dit le **support** et le cache suit : `Vram` → cache (29,0 Go), `Ram` → refus nommé, `Err` → refus. Vérifié sur le vrai 30B : `1.10 Go/jeton · 156.9 ms → VRAM` ; budget 0,05 s → **refus nommé**. `DRAVE_COUT_MAX_S` déclaré dans `VARS_LUES` (le test l'a exigé) |
| 15 h 50 | **A6.2 — la résidence** | **17,3 Go lus** par passe de 192 jetons ; le lot accélère le calcul (**+31 %** de tok/s) mais ne divise pas les lectures |
| 16 h 30 | **A6.2 — la correction** | ces 17,3 Go sont **le chargement**, pas les experts : 1 024 jetons → 17,6 Go, cache RAM 0/4/**16** Go → 17,37, `DRAVE_PRELIRE=0` → 17,37, et une seule couche → 1,96 Go (1/8,8, pas 1/48). **La mesure d'activité demande un chargement en flux** — le vrai blocage de la résidence 16 GiB |
| 16 h 45 | **la passe de portes** | lancée (elle tourne, 35/93, aucune rouge inattendue) |
| 17 h 00 | **la nuit** | programmée à **19 h 30** : le pas d'apprentissage à **3 graines** (11,3 M et 34,3 M × 1e-3 et 5e-4), puis les **6 000** et **10 000** pas du chantier listes ; la **passe de portes** à **5 h**, pour finir avant 8 h |

Tout est committé (T0 **3 993/4 000**, revue verte, arbre propre à deux fichiers de session près).

\## Ce qui tourne pendant la nuit

- **19 h 30 → ~0 h** : `tools/nuit-24-11.sh`, deux chaînes (GPU 0 et 1), 20 runs, JSON par run,
  journal horodaté ;
- **05 h 00 → ~7 h** : `tools/toutes-les-portes.sh` ;
- **la table** : `tools/table_nuit.py` (le signe par taille et par pas, avec les écart-types).

Je reprendrai aux résultats : la fiche du pas à 3 graines, puis la passe du matin et la clôture.

### Tour 11 — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résiden … [1161 caractères tronqués]

*40 appels d'outils.* Actions notables :

- bash — État réel du round 1
- bash — Trouver la recette du 73 M
- bash — Lire la recette du 73 M
- bash — Lire l'alerte 73 M
- bash — Voir le trainer natif
- bash — Lire les arguments du trainer
- bash — Test de fumée de la commande de nuit
- bash — Ajouter la phase E (34 M à 10 000 pas)
- bash — Committer les scripts de nuit et vérifier
- job_output
- bash — Vérifier les lanceurs et resserrer l'état
- bash — Balayage du pas d'apprentissage à 2,76 M
- bash — Suivi du balayage et des portes
- bash — Résultats du balayage du pas
- … et 16 autres

**Synthèse produite :**

⏵ Round 1 bouclé : deux résultats de plus, la nuit et les portes programmées, l'arbre propre

\## Ce que ce round a produit

**1. La bascule du pas est une bifurcation, et elle est nette.** Le balayage à 2,76 M (5 pas, puis
une bisection) :

| `lr` | dense | masqué | écart |
|---|---:|---:|---:|
| 2e-4 | 3,5447 | 3,6191 | +0,074 |
| 3e-4 | 3,4902 | 3,5466 | +0,056 |
| **5e-4** | **3,1280** | 3,1630 | **+0,035** |
| **6e-4** | 3,4062 | 3,0793 | **−0,327** |
| 8e-4 | 3,3329 | 2,9364 | −0,397 |
| 2e-3 | 3,8504 | 2,8214 | −1,029 |

**Le seuil est ~5,5e-4**, pas 7e-4 : au-delà, le **dense casse** (3,13 → 3,41 → 3,58 → 3,85) quand
le **masqué continue de s'améliorer** (3,16 → 2,82). Le « gain du masque » est un **gain de
stabilité** ; au meilleur pas, le dense gagne de 0,035 bpb.

**2. A6.2, le contrôle à chaud.** Une **seconde** exécution relit **16,1 Go** (31 510 888 blocs) —
presque la passe froide (17,3). Ce n'est donc pas le cache de pages : **chaque démarrage relit le
modèle**. Le contrôle d'une couche (1,96 Go pour 1 couche) ferme le dossier : les 17,3 Go sont le
**chargement**, pas les experts. La mesure d'activité demande un **chargement en flux**.

**3. Les portes.** Deux passes le 24/11 : **93 portes, 90/3** chacune — `indice` (874 s) et
`melange` (107 s) structurelles ; `sessions` circonstanciel (le heartbeat de la session courante,
rafraîchi → vert après).

\## L'état, et la nuit

Arbre **propre**, T0 **3 995/4 000**, revue verte, **la nuit est programmée** (19 h 30, 11 runs par
chaîne : le pas à 3 graines aux deux tailles, 6 000 et 10 000 pas, puis le 34 M à 10 000) et **la
passe de portes à 5 h**. Journal et fiches à jour ; chaque chiffre est committé.

Prochain round : vérifier le démarrage de la campagne (19 h 35), puis relever les JSON au fur et à
mesure et écrire la fiche du pas à 3 graines.

### Tour 12 — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résiden … [1161 caractères tronqués]

*40 appels d'outils.* Actions notables :

- bash — Vérifier le démarrage de la nuit
- bash — Voir --sauver du banc
- bash — Le miroir au pas optimal (dense et masqué)
- bash — Résultats du miroir au pas optimal
- job_output
- bash — Confirmer l'ordre des deux modèles
- bash — Écrire le miroir au pas optimal
- bash — Committer le miroir
- bash — Attendre 19 h 30 et vérifier le démarrage
- bash — Vérifier le démarrage effectif
- bash — Relever la fin de la phase A
- bash — Table de la phase A (11,3 M, 3 graines)
- bash — Écrire la phase A de la nuit
- bash — Committer la phase A
- … et 8 autres

**Synthèse produite :**

⏵ Round 2 : la nuit a livré ses deux premières phases — le pas tranche, à 3 graines et aux deux tailles

\## Les résultats du round (tous committés)

**Phase A — 11,3 M, 3 graines** :

| pas | dense | masqué | écart |
|---|---:|---:|---:|
| 1e-3 | 3,7872 ± 0,0457 | **2,5370 ± 0,0136** | **−1,2502** (25 σ) |
| 5e-4 | **2,5533 ± 0,0647** | 2,5619 ± 0,0177 | **+0,0085** (égalité) |

**Phase B — 34,3 M, 3 graines** :

| pas | dense | masqué | écart |
|---|---:|---:|---:|
| 1e-3 | **4,2149 ± 0,0325** | **2,3071 ± 0,0086** | **−1,9078** |
| 5e-4 | **2,1269 ± 0,0327** | 2,2201 ± 0,0270 | **+0,0933** |

**Le dense à 1e-3 n'est pas « moins bon » : il a divergé** — 4,21 bpb, soit **+2,09** par rapport à
son propre optimum (2,13 à 5e-4), avec σ = 0,03 : un effondrement reproductible, pas du bruit.

**La signature est celle d'un problème de stabilité** : l'écart du masqué **grandit avec la taille**
au pas instable (−1,25 → −1,91) et **reste petit** au pas juste (+0,009 → +0,093).

**Le miroir au pas juste** (règle 6) : au meilleur pas, le dense gagne aussi **à la sortie** —
0,951 de mots valides contre 0,868. Le gain du masque ne survit pas au miroir.

\## L'état

Arbre : 2 fichiers de session non committés (une **autre session** travaille en parallèle sur la
coalescence — ses commits `ca135a6e` et `5583fbe0` sont passés). T0 **4 000/4 000**, revue verte.

**La nuit continue** : phases C (6 000 pas), D (10 000 pas) et E (34 M à 10 000) jusqu'à ~1 h 15 ;
la **passe de portes** à 5 h. Prochains rounds : relever C/D/E, écrire la fiche de longueur, puis
la passe du matin et la clôture avant 8 h.

### Tour 13 — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résiden … [1161 caractères tronqués]

*38 appels d'outils.* Actions notables :

- bash — État de la nuit au round 3
- bash — Fichiers de nuit et table
- bash — Voir le JSON 6k-hubs
- bash — Relever le 6k dense
- job_output
- bash — Résultats 6 000 pas
- bash — Écrire la longueur (6 000 pas, 3 graines)
- bash — Committer la longueur
- bash — Compteurs et état de la nuit
- bash — Relever les 10 000 pas
- bash — Résultats des 10 000 pas
- bash — Écrire et committer la longueur 10k
- bash — Voir la ligne exacte
- bash — Voir la puce listes actuelle
- … et 11 autres

**Synthèse produite :**

⏵ Round 3 : la nuit est allée au bout — cinq phases, quatorze JSON, tout écrit et committé

\## Les résultats de la nuit (3 graines, deux tailles)

| taille | `lr` | dense | masqué | écart |
|---|---|---:|---:|---:|
| 11,3 M | 1e-3 | 3,7872 | **2,5370** | **−1,2502** |
| 11,3 M | 5e-4 | **2,5533** | 2,5619 | **+0,0085** |
| 34,3 M | 1e-3 | **4,2149** | **2,3071** | **−1,9078** |
| 34,3 M | 5e-4 | **2,1269** | 2,2201 | **+0,0933** |

**À 34 M et `lr` 1e-3, le dense a divergé** (4,21 bpb, **+2,09** par rapport à son propre optimum)
quand le masqué tenait (2,31). L'écart du masqué **grandit avec la taille au pas instable**
(−1,25 → −1,91) et **reste petit au pas juste** : c'est un problème de **stabilité**, dont
l'ampleur croît avec le modèle.

**La longueur** (11,3 M) : 0,227 (3 k) → **0,280** (6 k, 3 graines) → 0,268 (10 k) — un coût
stable, pas un retard. **Mais il dépend de la taille** : à 10 000 pas, le **34,3 M paie +0,118**
quand le 11,3 M paie **+0,268** — le coût de la parcimonie **décroît avec la taille**, à l'inverse
de l'instabilité du pas.

**Le miroir** (règle 6) : au pas juste, le dense gagne aussi à la sortie — **0,951** contre
**0,868** de mots valides.

**La bisection** : la bascule est entre 5e-4 (+0,035) et 6e-4 (−0,327) à 2,76 M — le seuil est
**~5,5e-4**.

\## L'état

Arbre **propre**, T0 **3 996/4 000**, journal et fiches à jour, **la passe de portes est programmée
à 5 h** (dernier événement avant la clôture de 8 h).

Prochains rounds : relever la passe du matin, écrire la synthèse de clôture, et fermer le goal si
tout est vert.

### Tour 14 — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résiden … [1161 caractères tronqués]

*40 appels d'outils.* Actions notables :

- bash — 10 000 pas avec 3 graines, sur les deux GPU
- bash — Balayage du nombre de couches chargées
- bash — Fin du balayage des couches
- bash — Ajouter le balayage des couches
- job_output
- bash — Attendre les 10k à 3 graines
- bash — Voir l'avancement des 10k
- bash — Vérifier que les runs tournent
- bash — Relever les 10k à 3 graines
- bash — État des runs 10k
- bash — Résultats hubs 10k et attente du dense
- bash — Résultats dense 10k
- bash — Écrire les 10k à 3 graines
- bash — Prolonger la courbe à 20 000 pas
- … et 10 autres

**Synthèse produite :**

⏵ Round 4 : la courbe de longueur est complète, avec une auto-correction au point 20 000

\## Ce que ce round a ajouté

**Les 10 000 pas, 3 graines** : dense **1,7901 ± 0,0062**, `hubs` **2,0682 ± 0,0114** → **+0,2781**
(21 σ). Le coût est stable de 6 000 à 10 000.

**Les 20 000 pas — et la correction** : dense **1,7053**, `hubs` **1,9152** → **+0,2099**. L'écart
ne monte plus, il **redescend** :

| pas | 3 000 | 6 000 | 10 000 | 20 000 |
|---|---:|---:|---:|---:|
| écart | +0,227 | +0,280 | +0,278 | **+0,210** |

**Le creux rattrape lentement** : la courbe de l'écart monte, plafonne, puis se referme. Ce n'est
donc ni un coût fixe (« ni retard qu'on rattrape », écrit plus tôt) ni une divergence — **un retard
long qui se résorbe**. Le fiche porte la correction.

**Le coût dépend aussi de la taille** : à 10 000 pas, le 34,3 M paie **+0,118** quand le 11,3 M
paie **+0,278** (−58 %) — le coût décroît avec la taille, à l'inverse de l'instabilité du pas.

**A6.2 — le balayage des couches** ferme la démonstration : les octets lus sont **linéaires en N**
(257 Mio par couche, 1 480 Mio de base), donc le coût suit les **couches chargées**, pas les jetons.

\## L'état

Arbre : 4 fichiers non suivis (l'autre session), mes commits sont passés. T0 **3 999/4 000**,
revue verte.

**La passe de portes démarre à 5 h** (1 h 30) ; la clôture est prévue à 8 h. Prochain round : relever
la passe, écrire la synthèse, et fermer le goal si tout est vert.

### Tour 15 — <goal_round> Objective: "Mener le programme Drave en autonomie jusqu'au 25/11 2026 à 8 h : (1) A6.2 — mesurer la résiden … [1161 caractères tronqués]

*53 appels d'outils.* Actions notables :

- bash — Heure et état de la passe
- bash — Écrire la synthèse finale du chantier
- job_output
- bash — Trim et compteurs
- bash — Journal du 25 et état
- bash — Trim puis attente de la passe de 5 h
- bash — Point à 4 h 05
- bash — Début de la passe de 5 h
- bash — Heure courante
- bash — La passe de 5 h doit avoir démarré
- bash — Vérifier la passe
- bash — Point à 5 h 38
- bash — État de la passe
- bash — Point à 6 h 15
- … et 21 autres

**Synthèse produite :**

⏵ Clôture du programme autonome (24/11 18 h 33 → 25/11 7 h 50) — objectif atteint, tout est vérifié

\## Le résultat en une phrase

Les deux questions posées ont des réponses nettes : **l'avantage du masque est un artefact de pas**
(le dense *diverge* au-delà de ~5,5e-4, le masqué suit le pas — la parcimonie n'apprend rien), et
**A6.2 mesurait le chargement, pas l'activité** (17,3 Go relus à chaque démarrage, linéaires en
couches : 257 Mio par couche + 1,5 Go de base).

\## A6.2 — la résidence du MoE 18,56 Go

- Le MoE lit **17,3 Go par passe de 192 jetons**, que le lot soit 1, 8 ou 192 ; le lot accélère le
  calcul (**+31 %** de tok/s) sans diviser les lectures.
- Un cache RAM de **4 puis 16 Go** ne change rien (17,36 Go), et **`DRAVE_PRELIRE=0` non plus**.
- **La correction** : ces 17,3 Go sont le **chargement** (une seule couche : 1,96 Go ; une passe à
  chaud : 16,1 Go ; le balayage : 257 Mio/couche). Il faut un **chargement en flux** pour mesurer
  les lectures d'experts par jeton — c'est le vrai blocage de la résidence 16 GiB.
- Fiche : [`reports/rapport-a6.2-residence.md`](reports/rapport-a6.2-residence.md) · JSON :
  [`reports/a6.2-residence.json`](reports/a6.2-residence.json).

\## La campagne de nuit — le pas est la variable

Cinq phases, 3 graines, deux tailles :

| taille | `lr` 1e-3 | `lr` 5e-4 |
|---|---:|---:|
| 11,3 M | **−1,2502** | **+0,0085** |
| 34,3 M | **−1,9078** (dense **divergent** : 4,21) | **+0,0933** |

- La bascule est une **bifurcation à ~5,5e-4** (bisection : 5e-4 → +0,035, 6e-4 → −0,327).
- Le miroir (règle 6) confirme à la sortie : au pas juste, **0,951** contre **0,868** de mots valides.
- La longueur : l'écart monte (+0,227 à 3 k → +0,280 à 6 k), plafonne (+0,278 à 10 k), puis
  **se résorbe** (+0,210 à 20 k) — mais **seulement au grand modèle** : à 2,76 M il **grandit**
  (+0,315 à 20 k). Le coût **décroît avec la taille** : +0,315 (2,76 M) → +0,210 (11,3 M) → +0,118
  (34,3 M à 10 k).
- Fiche : [`reports/rapport-campagne-w2048.md`](reports/rapport-campagne-w2048.md) (§ 5 bis à § 8) ·
  JSON : `reports/nuit-phase-a.json`, `nuit-phase-b.json`, `nuit-longueur.json`, `balayage-lr.json`,
  `mirroir-optimum.json`, plus 18 JSON de campagne.

\## A2.6 — clos dans la même session

Les experts en **clusters** sont comptés (le scan par suffixe somme les clusters ; test synthétique
144 → 72 octets), et la **décision** est branchée (la règle dit le support, le cache suit ; vérifié
sur le vrai 30B : `1.10 Go/jeton · 156.9 ms → VRAM`, bud
… [1516 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bench_listes.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-codec-listes.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-listes.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-huffman.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/listes_modele.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-listes-modele-natif.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-natif-listes.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/drvm_listes.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-drvm-listes.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/bpb_natif.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-drvm-listes.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-natif-listes-12m.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-alerte-ppl-73m.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/implantation/format-liste-h.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/suivi_campagne.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/table_campagne.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-campagne-w2048.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/liste_h.rs` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-execution-creuse.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/nuit-24-11.sh` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a6.2-residence.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/lance-nuit-24-11.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/table_nuit.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List root and check doc sizes
- **T1** Show recent commits and status
- **T1** Find Huffman references across repo
- **T1** List recent journal dirs and reports
- **T1** Find address-related reports
- **T1** Inspect source tree
- **T1** List source files and native tools
- **T1** Check native tool sizes and gates
- **T1** Read DRVM format head
- **T1** Check time, GPU, CPU, disk
- **T1** Grep docs for adressage/Huffman
- **T1** Read glossary family section, find 2.17 case
- **T1** Read gap-coding and unary glossary entries
- **T1** Read list-mode and unary reports
- **T1** Read 8bits Kraft context
- **T1** Check gates runner and env
- **T1** Inspect a gate script and registry format
- **T1** Inspect DRVM quant support
- **T1** Read encoding module
- **T1** Check torch, data, pinned corpus
- **T1** Check corpora sizes
- **T1** Locate python venv with torch
- **T1** Find how native training is invoked
- **T1** Search for torch installation
- **T1** Test gpu-env torch
- **T1** Read DRVM inference
- **T1** Read DRVM writer and GPU guard
- **T1** Read pinned corpus manifest
- **T1** Read val split report
- **T1** Check pinned corpus files
- **T1** Read split report
- **T1** Run codec autotest
- **T1** Measure Huffman domination ratio
- **T1** Add codebook cost and entropy-gap codec
- **T1** Wire new codecs into resume and rerun autotest
- **T1** Check domination numbers with codebook cost
- **T1** Check hub vs uniform codec numbers
- **T1** Print full codec table for three regimes
- **T1** Debug plancher_marginal
- **T1** Rewrite autotest with measured thresholds
- … et 689 autres

## 4. Mesures et résultats marquants

- **T1** `643f479c A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS PRIVÉ`
- **T1** `ad9906a0 A5 CLOS — RAPPORT FINAL DU TERNAIRE : L'ENTROPIE EST AU PLANCHER (1,585 B/P, JACCARD = I.I.D. À LA 4ᵉ DÉCIMALE), LA LOCALITÉ EST NULLE ; RESTENT LE SEUIL (−9 À −13 %) ET LE MASQUE À 40 % (−12`
- **T1** `015472d9 ÉTAT — LA PUCE A5 RAMENÉE À 55 MOTS : LE VERDICT SUR L'ORDRE (0-2,5 %) ET SUR LE MASQUE (−12,5 %) CONSERVÉ, LES LIENS AUSSI`
- **T1** `2685cf58 A5 — L'ORDRE SIGNIFIANT DES ADRESSES NE GAGNE QUE 0 À 2,5 % (LES LISTES SONT AU PLANCHER D'ENTROPIE À 0,3 % PRÈS) ; LE LEVIER EST LA REPRÉSENTATION : MASQUE À 40 % + SIGNES + ÉCHELLES = 7 663`
- **T1** `e894ab02 A5 — LA MÉTRIQUE NON BIAISÉE DIVISE LE SIGNAL SÉMANTIQUE PAR CINQ : 12 % DES CONCEPTS ONT UNE TRADUCTION DANS LE TOP-10 (0 % AU HASARD) ET 4,9 % DE RAPPEL MORPHOLOGIQUE (0 %), PAS LES « CINQ `
- **T1** `3db1ee1e A5 — LES COUCHES DU MILIEU NE SONT PAS MOINS DIFFUSES (FENÊTRE IDENTIQUE À B=32 ET B=128 SUR 0/15/23/31/39/47/63) ; SEULE LA DERNIÈRE DIFFÈRE : RANG 77 % CONTRE 86-89 %, LIGNES 3,82× CONTRE 1`
- **T1** `e0870191 A5 — LA LOCALITÉ DES POIDS EST NULLE SUR LE 27B (DROITE 45° AU BF16 COMME AU TERNAIRE) ; LE SEUL GAIN EST LE SEUIL : 1,55 B/P CONTRE 1,71 À ERREUR ÉGALE, −9 À −13 %`
- **T1** `e50c2cfc COÛT — L'AGENT DSH COÛTE 1 005× LE PROFESSEUR (149,03 $ CONTRE 0,148 $ SUR 54 JOURS) ; 60 % AU PLEIN TARIF, 56 % EN LECTURE DE CACHE — LA NUIT N'EST PAS « ZÉRO API »`
- **T1** `7690c5f9 README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `Quadro RTX 5000, 16384 MiB, 10732 MiB, 0 %`
- **T1** `/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB`
- **T1** `docs/theorie/glossaire/entrees/entropie-huffman-inegalite-de-kraft.md:4:> **TL;DR — Entropie · Huffman · inégalité de Kraft.** L'*entropie* d'une source est le nombre minimal de bits par symbole qu'on`
- **T1** `(l'« échappement »). Mesuré : 99,9997 % des écarts tiennent sur un octet, et la`
- **T1** `qu'un code préfixe doit respecter. Le dépôt a **retiré** un gain annoncé de ×2,17`
- **T1** `reports/bilan-multi-materiel.md:92:| « Encodage hybride ×2,17 » | **Retirée** — le code proposé viole l'inégalité de Kraft (Σ2^−l = 1,992 > 1) |`
- **T1** `reports/rapport-8bits.md:56:   s'exprimer — c'est là que les gains mesurés (×2,17) se trouvent.`
- **T1** `reports/rapport-a83a-coupe.md:30:- **f32** : 113,0068 ; variance **8,9 %** ; coûts 0,52–17,09 → ✅.`
- **T1** `Mesures sur **qwen2 Q8_0** (494.0 M poids, densité 99.2 %).`
- **T1** `| 1 carte FPGA (9,66 Go/s) | 1.4 tok/s | 0.26 tok/s |`
- **T1** `| 4 cartes FPGA | 5.5 tok/s | 1.04 tok/s |`
- **T1** `| CPU (28,7 Go/s) | 4.1 tok/s | 0.77 tok/s |`
- **T1** `taille, on paie 3,13× en opérations — largement abordable sur un FPGA où 95 %`
- **T1** `**Le ×2,17 annoncé ci-dessous est FAUX.** Le modèle de coût omettait :`
- **T1** `**3,731 b/poids** pour ce Q4_0 (gain maximal ×1,07).`
- **T1** `vaut 7.65 b/poids et un vrai code de Huffman atteint 7.67 b/poids, soit **×1.04**.`
- **T1** `s'exprimer — c'est là que les gains mesurés (×2,17) se trouvent.`
- **T1** `| « Encodage hybride ×2,17 » | **Retirée** — le code proposé viole l'inégalité de Kraft (Σ2^−l = 1,992 > 1) |`
- **T1** `| « Fusion divergente au rang 0 » et « 7,53 G évts/s » | **Fausses** — un état partagé à deux contrats de nettoyage ; valeurs réelles 3,66 / 4,99 G |`
- **T1** `| Perplexité 20,29 (harnais Python) | **Invalidée** — `bpe_np.py` s'écarte du vrai pré-tokenizer Qwen2 sur 5 points (5,2 % d'identifiants). Le tokenizer Rust est conforme 737/737 ; la mesure est à rep`
- **T1** `| « 27 PE suffisent, 3 % de la logique » | **Corrigée** — en comptant le lecteur : 51 voies, 41 % de la logique et 41 % de la M20K |`
- **T1** `> validation vaut **4,0139** sur la **fin du train** (5 %) et **4,6792** sur le **`val.txt` épinglé** —`
- **T1** `> **+16,57 %**. Le chiffre dépend du découpage, pas du modèle.`
- **T1** `| **fin du train (5 %)** | **4,0139** | `work/n2ac/mix1024-100m.pt.json` (course du 17/11) |`
- **T1** `| **écart** | **+16,57 %** | mêmes poids, mêmes jetons |`
- **T1** `validation déplace la PPL de 16,6 %**, sans qu'une ligne du modèle change.`
- **T1** `# NUMA : +47 % de décodage quand les experts sont en RAM (mesuré).`
- **T1** `| `12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6` | Combien font 17 × 23 | 2026-11-23 11:35 | 0.0 h | [rapport](../sessions/12a9cd5a-0c8f-40ac-bf03-7ff35ab38cf6/rapport.md) · [digest](../sessions/12a9cd5a-0c8f`
- **T1** `| 08:00 | `ad9906a0` | A5 CLOS — RAPPORT FINAL DU TERNAIRE : L'ENTROPIE EST AU PLANCHER (1,585 B/P, JACCARD = I.I.D. À LA 4ᵉ DÉCIMALE), LA LOCALITÉ EST NULLE ; RESTENT LE SEUIL (−9 À −13 %) ET LE MASQ`
- **T1** `| 11:24 | `643f479c` | A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS `
- **T1** `[still running after 60000ms; moved to background job bash-63]`
- **T1** `uniforme_2%  (densité 2.0%, hubs 0, H(π) 10.38 bits)`
- **T1** `uniforme_10%  (densité 10.0%, hubs 0, H(π) 10.90 bits)`
- **T1** `hubs_2%_h64  (densité 2.0%, hubs 16, H(π) 8.60 bits)`
- **T1** `hubs_10%_h256  (densité 10.0%, hubs 128, H(π) 9.31 bits)`
- **T1** `55:64 listes de 2 048 adresses, 2 % et 10 % de densité, hubs partagés ou non`
- **T1** `86:Sans lui, un code paraît moins cher qu'il n'est — c'est exactement l'erreur du ×2,17.`
- **T1** `248:niveaux (préfixe connu + queue entropique) — **2 ms de décodage par liste**, un `bitmap` de`
- **T1** `156:différence à 3 graines) et meilleur que `taille` de 0,0202 bpb (**32 σ**), tout en coûtant 45 %`
- **T1** `AssertionError: libre : 432 listes pour un modèle à 3 blocs × 48`
- **T1** `- **N2 — 100 M mesuré · corpus épinglé** : banc apparié — greedy **0,882** vs **0,884** (34 M), répétition **6** vs **9** ; [fiche](../../reports/rapport-banc-generation-100m.md) ; **corpus épinglé** `
- **T1** `- **N4 — grammaticalité et données** (18/11) : GV **6,90 → 1,45** (34 → 73 M) ; **135,5 Go**, **7,5 Go** exploitable ; dédup **par ligne** **8,042 %** — corpus v2 **6,90 Go** épinglé (`9861fb39…`) ; [`
- **T1** `- **A2.6 — la règle des experts** (18-19/11) : bande **7,0 Go/s** (16 : aucun gain), chemins optimisés lents, PPL **37,2013** ; **branchée** en trace sous opt-in sur le vrai 30B (**1,10 Go/jeton · 156`
- **T1** `- **A5 — localité des poids, 27B** (22/11) : fenêtre **nulle** (droite 45° au bf16 comme au ternaire, couche 63 exceptée), lignes **gaussiennes** ; **seul gain, le seuil 0,75× : 1,55 b/p contre 1,71**`
- **T1** `29:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4/A5.4 bloqués** ; **A6.2 libre** (MoE 18 Go) ; **A2.6 mesuré** (experts 7,0 Go/s, tête Q8_0/Q6_K dans la règl`
- **T1** `**Mis à jour : 2026-11-23, 14 h 25 HNE (listes : Huffman dominé ×2,10 ; préfixe partagé imposé −38 % à qualité égale)**`
- **T1** `porte-a2.6-experts     ✅                           1 s    ✅ bande 4,93/6,99 Go/s · coût 156,9 ms pour 1,097 Go/jeton · refus nommé · trace`
- **T1** `A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS PRIVÉ`
- **T1** `A5 CLOS — RAPPORT FINAL DU TERNAIRE : L'ENTROPIE EST AU PLANCHER (1,585 B/P, JACCARD = I.I.D. À LA 4ᵉ DÉCIMALE), LA LOCALITÉ EST NULLE ; RESTENT LE SEUIL (−9 À −13 %) ET LE MASQUE À 40 % (−12,5 %, À V`
- **T1** `ne gagne que 0-2,4 % (plancher d'entropie), pas d'espace d'indices global (corps`
- **T1** `r >= 0,90, tête r ≈ 0). Deux gains réels : seuil ternaire −9 à −13 % à erreur`
- **T1** `égale, masque à 40 % −12,5 % à erreur de reconstruction égale (PPL à faire).`
- **T1** `ÉTAT — LA PUCE A5 RAMENÉE À 55 MOTS : LE VERDICT SUR L'ORDRE (0-2,5 %) ET SUR LE MASQUE (−12,5 %) CONSERVÉ, LES LIENS AUSSI`
- **T1** `[still running after 60000ms; moved to background job bash-127]`
- **T1** `15fc7526 LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE`
- **T1** `| 14:16 | `15fc7526` | LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMPOSÉ DIVISE LE SUPPORT PAR 1,62 À 1,83 À QUALITÉ ÉGALE |`
- **T1** `[still running after 60000ms; moved to background job bash-133]`
- **T1** `d8f53e8e JOURNAL — LE 23/11 : L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ET LE PRÉFIXE PARTAGÉ IMPOSÉ EST GRATUIT EN QUALITÉ ; LES DEUX PIÈGES DE MESURE CONSIGNÉS (HUBS DILUÉS PAR L'UNION DES BLOCS, TOP-K`
- **T2** `densité 10% · 4032 listes · 927360 non-nuls (9.98%) · hubs 0`
- **T2** `→ support 4.38 Mbit + signes 0.93 Mbit = 5.30 Mbit (0.571 b/poids) · ×3.5 le ternaire dense · ×56.04 le f32`
- **T2** `densité 20% · 4032 listes · 1858752 non-nuls (20.01%) · hubs 0`
- **T2** `→ support 6.76 Mbit + signes 1.86 Mbit = 8.62 Mbit (0.927 b/poids) · ×2.16 le ternaire dense · ×34.5 le f32`
- **T2** `densité 40% · 4032 listes · 3717504 non-nuls (40.02%) · hubs 0`
- **T2** `→ support 9.28 Mbit + signes 3.72 Mbit = 13.00 Mbit (1.399 b/poids) · ×1.43 le ternaire dense · ×22.87 le f32`
- **T2** `→ support 27.78 Mbit + signes 5.90 Mbit = 33.68 Mbit (0.571 b/poids) · ×3.5 le ternaire dense · ×56.04 le f32`
- **T2** `densité 20% · 11520 listes · 11796480 non-nuls (20.00%) · hubs 0`
- **T2** `→ support 42.87 Mbit + signes 11.80 Mbit = 54.66 Mbit (0.927 b/poids) · ×2.16 le ternaire dense · ×34.53 le f32`
- **T2** `→ support 58.93 Mbit + signes 23.59 Mbit = 82.52 Mbit (1.399 b/poids) · ×1.43 le ternaire dense · ×22.87 le f32`
- **T2** `57:Le gain sur le FFN est de **×56** (10 % de listes, valeurs ternaires), mais le fichier ne`
- **T2** `densité 10% lot  1 : dense   3030.3 µs · CSR     69.2 µs · dense/CSR 43.76×`
- **T2** `densité 10% lot 32 : dense   5561.6 µs · CSR   1439.8 µs · dense/CSR  3.86×`
- **T2** `densité 20% lot  1 : dense   4344.9 µs · CSR    134.5 µs · dense/CSR 32.29×`
- **T2** `densité 20% lot 32 : dense   5286.7 µs · CSR   2837.9 µs · dense/CSR  1.86×`
- **T2** `densité 40% lot  1 : dense   3157.5 µs · CSR    473.2 µs · dense/CSR  6.67×`
- **T2** `densité 40% lot 32 : dense   8974.9 µs · CSR   4466.8 µs · dense/CSR  2.01×`
- **T2** `10% · jeton : dense   22.6 µs · CSR   44.7 µs · × 0.5  | lot 32 : dense   137.1 · CSR   449.8 · ×0.30`
- **T2** `20% · jeton : dense   19.2 µs · CSR   88.2 µs · × 0.2  | lot 32 : dense   143.9 · CSR   894.1 · ×0.16`
- **T2** `40% · jeton : dense   19.4 µs · CSR  191.6 µs · × 0.1  | lot 32 : dense   139.8 · CSR  1698.5 · ×0.08`
- **T2** `10% torch : dense   38.0 µs · CSR   78.3 µs · ×0.49`
- **T2** `40% torch : dense   29.6 µs · CSR   80.1 µs · ×0.37`
- **T2** `[still running after 60000ms; moved to background job bash-169]`
- **T2** `[still running after 60000ms; moved to background job bash-172]`
- **T2** `[still running after 60000ms; moved to background job bash-182]`
- **T2** `[still running after 60000ms; moved to background job bash-183]`
- **T2** `dc50f6db JOURNAL — LE 23/11 RÉGÉNÉRÉ APRÈS LE RODAGE DU NATIF (11,8 M, −39,4 %, 51 MIN DE CAMPAGNE)`
- **T2** `d07d5d39 RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE NUIT TIENT EN 51 MINUTES, LE DISPOSITIF EST VALIDÉ À L'ÉCHELLE`
- **T2** `fef6742b JOURNAL — LE 23/11 : LE TOURNAMENT « TARIF ÉCONOMIQUE » CONSIGNE LE COÛT DES LISTES SUR LES VRAIS NATIFS (0,571 B/POIDS, ZÉRO HUB) ET LE NÉGATIF DE VITESSE (CSR ×0,5 LE DENSE), AVEC LA FILE D`
- **T2** `e58032e9 LISTES — SUR LES VRAIS NATIFS, LE COÛT NE DÉPEND QUE DE LA DENSITÉ (0,571 B/POIDS À 10 %, ZÉRO HUB) ; ET LE FORMAT NE GAGNE QUE LES OCTETS (CSR ×0,5 LE DENSE)`
- **T3** `[still running after 60000ms; moved to background job bash-212]`
- **T3** `[drvm-generate] 53 octets en 7.073149ms`
- **T3** `20648db7 N3.7 — LES VARIANTES SONT UN CONTRAT : SUBSTITUTION 4,768e-07 ≤ 1e-4 · CONTRÔLE NÉGATIF 5,790e-03 > 1e-4 · COÛT 87,0/86,4 ms (0,99×)`
- **T3** `c25fa31d N — LE REJEU DES FENÊTRES : CHAQUE TRANCHE RÉPÉTAIT LE MÊME ÉCHANTILLON — 110 000 PAS NE VALENT PAS 900 Mo DE DONNÉES NEUVES`
- **T3** `df6b9495 N — LA VALIDATION CHANGE TOUT : 4,0139 OU 4,6792 SELON LE DÉCOUPAGE, MÊMES POIDS (+16,57 %)`
- **T3** `4db5aac0 N2.j2 — POSITIONS ALÉATOIRES SUR 186 Mo : LE VERROU DE LONGUEUR TOMBE ENCORE (÷2,4 À 512)`
- **T3** `f32 5.52637 liste-h 6.72644 delta 1.2001 % 21.72`
- **T3** `blocks.0.ffn.gate.weight d=1.0 · 3.30 Mo (f32 13.11) · err max 0.00263 (rel 7.87e-03)`
- **T3** `blocks.0.ffn.gate.weight d=0.1 · 0.53 Mo · support 327680`
- **T3** `blocks.0.ffn.down.weight d=1.0 · 3.30 Mo (f32 13.11) · err max 0.00627 (rel 7.84e-03)`
- **T3** `blocks.0.ffn.down.weight d=0.1 · 0.53 Mo · support 327680`
- **T3** `73m-dense-i8.drvm 117.0 Mo`
- **T3** `73m-lh-10-tern.drvm 61.95 Mo`
- **T3** `73m-lh-10.drvm 67.11 Mo`
- **T3** `int8      bpb 4.29187 (Δ +0.67354, +18.61%) · 0.63 Mo contre 2.30 · FFN x21.32`
- **T3** `ternaire  bpb 4.29085 (Δ +0.67252, +18.59%) · 0.59 Mo contre 2.30 · FFN x39.81`
- **T3** `[still running after 60000ms; moved to background job bash-277]`
- **T3** `0, 13580 MiB, 99 %`
- **T3** `1, 10730 MiB, 0 %`
- **T3** `✅ 2. un adaptateur NUL ne change RIEN : « perplexité 11163272.0495 sur » = « perplexité 11163272.0495 sur »`
- **T3** `(2 638 contre 5 088 à 20 %) : choisir des positions regroupées dans l'ordre par norme paie à masse égale.`
- **T3** `Le bon cadre (restructurer, pas compresser) : profils ternaires par neurone (top-q % positif, bas-20 % négatif),`
- **T3** `groupement par accord de profils, balayage des seuils, **8 couches × 3 matrices sur GPU** (torch, 2 × RTX 5000).`
- … (tronqué)

## 5. Erreurs rencontrées

24 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<string>", line 1, in <module>     import torch,numpy;print(torch.__version__, numpy.__version__, torch.cuda.is_available())     ^^^^^^^^^^^^^^^^^^ 
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 540, in <module>     main()     ~~~~^^   File "/home/stephane/Data13TB/
- **T1** : ok [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/codec_listes.py", line 583, in <module>     main()     ~~~~^^   File "/home/stephane/Data13
- **T1** : train 16000000 o · val 1500000 o · pin fae5bb7389c6c0a93d3d4400886d7912fe4afdb1788fe2df34eb1b3d01acb52f · cpu   libre d=0.1 graine=1     pas     1 · bpb 8.0236 · 0 s     pas   200 · bpb 3.9678 · 17 s 
- **T1** : bpb 3.6601 · hubs 0 · hub_bitmap 1024.0 · huffman 1018.0 bits/liste   hubs d=0.1 graine=1     bpb 3.6616 · hubs 0 · hub_bitmap 1024.0 · huffman 949.8 bits/liste   hubs d=0.1 graine=2     bpb 3.6604 · 
- **T1** : 0 [exit code: 1]
- **T1** : -rw-r--r--. 1 stephane stephane 80448 23 nov 14:08 reports/listes-huffman-rodage.json 0 [exit code: 1]
- **T2** : 1609 docs/pilotage/en-cours.md [stderr] Traceback (most recent call last):   File "<stdin>", line 2, in <module> ImportError: cannot import name 'specifiques' from 'tools.taille_documents' (/home/step
- **T3** : {  "octets": 421724,  "octets_f32": 692016,  "rapport_ffn": 18.57,  "densite": 0.1 } f32 700252 lh 421724 FFN x 18.57 tenses 51 51 mêmes clés True FFN gate max |Δ| entre f32 et liste-h : 0.13305781781
- **T3** : {  "octets": 421724,  "octets_f32": 692016,  "rapport_ffn": 18.57,  "densite": 0.1 } [stderr] Traceback (most recent call last):   File "<stdin>", line 13, in <module> AttributeError: 'Tensor' object 
- **T3** : [stderr] Traceback (most recent call last):   File "<stdin>", line 9, in <module> TypeError: ecrire() missing 1 required positional argument: 'seuil_hub' [exit code: 1]
- **T3** : [stderr] tail: cannot open 'work/listes/73m-pareto2.log' for reading: No such file or directory [exit code: 1]
- **T3** : hubs-d0.1-g1.pt hubs-d0.1-g2.pt hubs-d0.1-g3.pt hubs_zipf-d0.1-g1.pt hubs_zipf-d0.1-g2.pt hubs_zipf-d0.1-g3.pt libre-d0.1-g1.pt libre-d0.1-g2.pt libre-d0.1-g3.pt taille-d0.1-g1.pt taille-d0.1-g2.pt ta
- **T3** : libre      f32 bpb 3.61833{  "octets": 1027100,  "octets_f32": 2302160,  "rapport_ffn": 3.66,  "densite": 0.0 }  · int8 3.61830 (1.027 Mo){  "octets": 639964,  "octets_f32": 2302160,  "rapport_ffn": 1
- **T8** : thread 'main' (2099169) panicked at src/main.rs:186:48: fichier de texte illisible: Error { kind: InvalidData, message: "stream did not contain valid UTF-8" } note: run with `RUST_BACKTRACE=1` environ

## 6. Commits

- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/commit-msg.txt <<'EOF' LISTES — L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ; LE PRÉFIXE PARTAGÉ IMP
- JOURNAL — LE 23/11 : L'ADRESSAGE HUFFMAN EST DOMINÉ (×2,10) ET LE PRÉFIXE PARTAGÉ IMPOSÉ EST GRATUIT EN QUALITÉ ; LES DEUX PIÈGES DE MESURE CONSIGNÉS (HUBS DILU
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && git add tools/listes_modele.py tools/nuit-natif-listes.sh reports/rapport-listes-modele-natif.md reports/l
- JOURNAL — LE 23/11 : LE TOURNAMENT « TARIF ÉCONOMIQUE » CONSIGNE LE COÛT DES LISTES SUR LES VRAIS NATIFS (0,571 B/POIDS, ZÉRO HUB) ET LE NÉGATIF DE VITESSE (CSR
- RODAGE — LE 11,8 M REPRODUIT LE −39,4 % DU BANC (656 CONTRE 1 082 BITS/LISTE, 17 S LES 100 PAS) : LA CAMPAGNE DE NUIT TIENT EN 51 MINUTES, LE DISPOSITIF EST VAL
- JOURNAL — LE 23/11 RÉGÉNÉRÉ APRÈS LE RODAGE DU NATIF (11,8 M, −39,4 %, 51 MIN DE CAMPAGNE)" 2>&1 | tail -2; python3 tools/verifie_journal.py 2>&1 | tail -1
- cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && cat > /tmp/msg3.txt <<'EOF' MOTEUR — LE FFN NATIF ENTRE DANS DRVM EN LISTES : FICHIER ÷4,05, PARITÉ 1,4·10
- PORTES — LA PORTE RESSOURCES SUIT LA RÈGLE 11 (L'AGENT DÉSIGNÉ EST TOLÉRÉ, L'ALLOWLIST EST LUE) ET LE JOURNAL DU 22/11 PERD SA LIGNE DE TABLEAU ORPHELINE (|UNIO
- MOTEUR — LA STRUCTURE ENTRAÎNÉE REND LE FORMAT QUASI SANS PERTE (+0,0054 BPB POUR ÷3,72) LÀ OÙ LA COMPRESSION APRÈS COUP COÛTE +0,6735 ; LE HUB SE DÉTECTE À 100
- NATIF — À 11,3 M LE PRÉFIXE IMPOSÉ GAGNE (2,3409 CONTRE 2,3576 APRÈS COUP ET 2,3963 AU HASARD) MAIS 10 % DE FFN COÛTENT +10,8 % DE BPB ; ENCODÉ EN LISTE-H LE FI
- PORTES — LA PASSE DU 23/11 EST CONSIGNÉE (93 PORTES, 87/5) : TABLEAUX ET RESSOURCES RÉPARÉES, REFLEXE NOMMÉE CONDITIONNELLE (LE GPU EST À L'AGENT DÉSIGNÉ), LES 
- JOURNAL — LE 23/11 : LE FORMAT ENTRE DANS DRVM (÷3,72 QUASI SANS PERTE QUAND LA STRUCTURE EST ENTRAÎNÉE, +18,6 % QUAND ELLE EST COMPRESSÉE APRÈS COUP) ET LE NAT
- PORTES — LA PASSE DU 23/11 RESPECTE LE BUDGET : LE TITRE RESTE EN TÊTE, LES VIEILLES PASSES SONT RESSERRÉES, LES DEUX PORTES DES LISTES ET LA CONDITION DE REFLE
- NATIF — LE PARETO EST MESURÉ, PLUS ESTIMÉ : LE DENSE INT4 FORMATÉ DONNE 2,1049 À 12,90 MO, LE LISTÉ ENTRAÎNÉ 2,3186 À 9,40 MO ; INT8 EST LE BON CHOIX POUR LE FO
- MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2,6× MOINS D'OCTETS) ET DEUX FOIS PLUS RAPIDE EN CREUX (605 
- MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2,6× MOINS D'OCTETS) ET DEUX FOIS PLUS RAPIDE EN CREUX (605 
- MOTEUR — LE DÉCODEUR À TABLE REND LE FORMAT PLUS RAPIDE QUE LE F32 EN DENSE (149 MS CONTRE 173 POUR 2,6× MOINS D'OCTETS) ET DEUX FOIS PLUS RAPIDE EN CREUX (605 
- ALERTE — LE 73 M NE REPRODUIT PAS SON PPL_VAL : 2,9406 ANNONCÉ, 38,72 REMESURÉ PAR LA MÊME FONCTION, 45,25 PAR LE MOTEUR RUST ; FICHIER ET CORPUS VÉRIFIÉS, TÊTE
- NATIF — LE MIROIR : LA SORTIE PERD MOINS QUE L'ENTRÉE (0,952 CONTRE 0,971 DE MOTS VALIDES POUR +10,8 % DE BPB, ALÉATOIRE 0,345) ; LE BANC DISCRIMINE, LA RÉPÉTIT
- ÉTAT — COMPTEURS APRÈS LA FICHE D'ALERTE ET LES TROIS BANCS DE GÉNÉRATION (848 FICHES, 1168 JSON)" 2>&1 | tail -2; grep -E "^  (uniforme|hubs) d=" work/listes/d
- NATIF — LA COURBE DE DENSITÉ : LE PRÉFIXE GAGNE AUX TROIS POINTS (5 % −0,093, 10 % −0,055, 25 % −0,071 BPB) ET LE COÛT DE LA PARCIMONIE DÉCROÎT (+14,7 %, +10,8 
- JOURNAL — LE 23/11 EN FIN DE REMISÉE : LE PARETO EXACT (LE LISTÉ BAT LE 2 BITS DE 0,41 BPB SOUS ~11 Mo, LE DENSE INT4 REPREND AU-DESSUS), LE DÉCODEUR À TABLE PL
- NATIF — 6 000 PAS NE REFERMENT PAS L'ÉCART (2,1645 CONTRE 1,8948, +14,2 % AU LIEU DE +10,8 %) ; QUANTIFIER LE DENSE NON-FFN DONNE 3,61 Mo À BPB ÉGAL (×12,51) ET
- DOCS — LA SPÉCIFICATION DU PAYLOAD LISTE-H ENTRE DANS docs/implantation : OCTET-À-OCTET, DÉCODAGE EN CINQ ÉTAPES, RÈGLES DE L'ENCODEUR (HUBS À 100 %, KRAFT, NON
- OUTILS — LE SUIVI DE CAMPAGNE EN UNE LIGNE : COURSES TERMINÉES SUR LE TOTAL, COURSE EN COURS ET SON PAS, ESTIMATION DE FIN, ET CODE 1 SUR OOM/TRACEBACK/PROCESSU
- OUTILS — LA TABLE DE CAMPAGNE EN MARKDOWN (BPB, ÉCART-TYPE, COÛT DES ADRESSES, GAIN DU PRÉFIXE PAR DENSITÉ) ; LE GAIN D'ADRESSES EST −41,8 % À 5 %, −39,4 % À 10
- OUTILS — LA TABLE DE CAMPAGNE EN MARKDOWN (BPB, ÉCART-TYPE, COÛT DES ADRESSES, GAIN DU PRÉFIXE PAR DENSITÉ) ; LE GAIN D'ADRESSES EST −41,8 % À 5 %, −39,4 % À 10
- OUTILS — LE SUIVI DE CAMPAGNE ESTIME LA FIN SUR LA DURÉE MOYENNE DU PROCESSUS (ET NON SUR LE DERNIER PAS IMPRIMÉ, QUI VAUT 0 AU DÉBUT D'UNE COURSE)" 2>&1 | tail
- CAMPAGNE W = 2 048 — LE CODE D'ADRESSES TIENT (PRÉFIXE −41/−39/−35 %, HUFFMAN ×1,7 À 3,3) MAIS LA QUALITÉ S'INVERSE : À 1,85 M LA PARCIMONIE BAT LE DENSE DE 0,3
- CAMPAGNE W = 2 048 — LE CONFONDANT D'INIT EST LEVÉ : LE DENSE À L'ÉCHELLE DES MASQUES FAIT 3,6327 (PIRE DE 0,057), DONC L'AVANTAGE DE LA PARCIMONIE (−0,454 BPB 
- CAMPAGNE — LE POINT 2,76 M AGGRAVE L'ÉNIGME : LE DENSE NE BOUGE PAS (3,5759 → 3,5899 QUAND LA CAPACITÉ +50 %) ALORS QUE LE MASQUÉ S'AMÉLIORE (−0,454 → −0,754) ;
- CAMPAGNE — LE PLATEAU DU DENSE N'EXISTE PAS : À 5 000 PAS IL DESCEND À 3,4485 ET LE MASQUÉ À 2,5605, L'ÉCART S'ÉLARGIT (−0,754 → −0,888) ; NI CAPACITÉ NI PAS, L
- ÉTAT — LA PUCE DES LISTES RESPECTE LE BUDGET (3 995 MOTS) APRÈS LE CONTRÔLE DU PLATEAU" 2>&1 | tail -2
- ÉTAT — LA PUCE DES LISTES SE SÉPARE EN DEUX (A5/A6 D'UN CÔTÉ, LE FAIT DE SESSION DE L'AUTRE) : 1 576 MOTS, T0 3 976/4 000, AUCUNE PUCE AU-DESSUS DE 80 MOTS" 2>&
- MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (COD
- CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DESSUS DE ~11 M) ; LA LOCALISATION MONTRE QUE L'ENTRÉE DU FFN PORTE L'EF
- ÉTAT — L'EN-TÊTE PASSE AU 24/11 : DÉCODEUR RUST, LE 34 M TRANCHE À ~11 M, LA LOCALISATION DIT QUE L'ENTRÉE DU FFN PORTE L'EFFET" 2>&1 | tail -1
- CORRECTION — LE BASCULEMENT N'EST PAS LA TAILLE, C'EST LA RECETTE : LE MÊME MODÈLE DE 2,76 M DONNE −0,754 (192/16/1e-3) ET +0,304 (256/32/5e-4), SOIT 1,06 BPB D
- ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR" 2>&1 | tail -1
- SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 
- SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIGNE SUIT LE lr), CE QUI SURVIT EST LE CODE D'ADRESSES (−1,35 À −1,41),
- SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIGNE SUIT LE lr), CE QUI SURVIT EST LE CODE D'ADRESSES (−1,35 À −1,41),
- EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBU
- ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS" 2>&1 | tail -1; date; git log --oneline -6 | cut -c1-100
- EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE COÛTE ×2,67 MOINS D'OCTETS QUE LA RANGÉE DENSE, IDENTIQUE SUR LES SI
- JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI
- EXÉCUTION — LA MESURE EST REFAITE AU REPOS : LE CREUX GAGNE ×2,12 AU LOT 1 (ET NON ×1,09, PRIS PENDANT DEUX ENTRAÎNEMENTS) ET ×1,29 AU LOT 64 À 10 % ; LE BSR TR
- A2.6 — LES EXPERTS EN CLUSTERS SONT COMPTÉS : LE SCAN PAR SUFFIXE SOMME LES CLUSTERS (144 OCTETS POUR DEUX, 72 PAR JETON À 2/4 EXPERTS), 149 TESTS VERTS, LA POR
- ÉTAT — LA PUCE A2.6 SE RESSUERRE, T0 REVIENT À 4 000" 2>&1 | tail -1
- A2.6 — LA DÉCISION EST BRANCHÉE : LA RÈGLE DIT LE SUPPORT ET LE CACHE SUIT (VRAM 1,10 Go/JETON → CACHE 29 Go ; BUDGET 0,05 s → REFUS NOMMÉ), VÉRIFIÉ SUR LE VRAI
- A2.6 — DRAVE_COUT_MAX_S ENTRE DANS VARS_LUES (LE TEST LE RÉCLAMAIT : TOUTE LECTURE DRAVE_* DOIT ÊTRE DÉCLARÉE), 149 TESTS VERTS" 2>&1 | tail -1
- A2.6 — CLOS : LA RÈGLE VOIT, COMPTE LES CLUSTERS ET DÉCIDE ; LA ROADMAP DÉSIGNE A6.2 (LE MOE 18,56 Go) ET LE NOYAU STRUCTURÉ DES LISTES" 2>&1 | tail -1
- PORTES — PASSE DU 24/11 : 93 PORTES, 90/3 ; INDICE ET MELANGE STRUCTURELLES ; SESSIONS DE CIRCONSTANCE (UN MANDAT MORT PASSÉ EN PAUSE, LE COURANT RAFRAÎCHI) ET 
- A6.2 — LE MOE LIT SON MODÈLE ENTIER PAR PASSE : 17,3 Go À LOT 1 COMME À LOT 192, LE LOT ACCÉLÈRE LE CALCUL (+31 %) MAIS NE DIVISE PAS LES LECTURES, ET UN CACHE 
- ÉTAT — A6.2 ET A5 FUSIONNENT EN UNE PUCE (DIX PUÇES, BUDGET TENU)" 2>&1 | tail -1
- A6.2 — CORRECTION : LES 17,3 Go SONT LE CHARGEMENT, PAS LES LECTURES D'EXPERTS ; LE LOT (1/8/192), LA LONGUEUR (192/1 024 JETONS), LE CACHE RAM (0/4/16 GO) ET M
- A6.2 — CORRECTION : LES 17,3 Go SONT LE CHARGEMENT, PAS LES LECTURES D'EXPERTS ; LE LOT (1/8/192), LA LONGUEUR (192/1 024 JETONS), LE CACHE RAM (0/4/16 GO) ET M
- A6.2 — LE CONTRÔLE D'UNE COUCHE : 1,96 Go LUS POUR 1 COUCHE CONTRE 17,3 POUR 48 (1/8,8, PAS 1/48) — LA LECTURE N'EST PAS PROPORTIONNELLE À LA PART, ELLE EST DU 
- A6.2 — LE CONTRÔLE D'UNE COUCHE : 1,96 Go LUS POUR 1 COUCHE CONTRE 17,3 POUR 48 (1/8,8, PAS 1/48) — LA LECTURE EST DU CHARGEMENT ; L'ÉTAT DÉSIGNE LA NUIT ET LE 
- NUIT — LE PROGRAMME EST PRÊT (LE PAS À 3 GRAINES AUX DEUX TAILLES, LES 6 000 ET 10 000 PAS), LA TABLE AUTOMATIQUE AUSSI ; A2.6 CLOS ET A6.2 CORRIGÉ AU JOURNAL" 
- ROADMAP — A6.2 N'EST PLUS « LIBRE » MAIS « MESURÉ » : LES 17,3 GO SONT LE CHARGEMENT, LE FLUX EST LA PROCHAINE PIÈCE" 2>&1 | tail -1
- ROADMAP — A6.2 N'EST PLUS « LIBRE » MAIS « MESURÉ » : LES 17,3 GO SONT LE CHARGEMENT, LE FLUX EST LA PROCHAINE PIÈCE ; L'EN-TÊTE PASSE À 17 H 05" 2>&1 | tail -1
- ÉTAT — L'EN-TÊTE SE RESSUERRE (3 996 MOTS)" 2>&1 | tail -1
- NUIT — LE PROGRAMME COMPLET (11 RUNS PAR CHAÎNE : LE PAS À 3 GRAINES AUX DEUX TAILLES, 6 000 ET 10 000 PAS, PUIS LE 34 M À 10 000) ET SON LANCEUR ; TEST DE FUMÉ
- ÉTAT — EN-TÊTE RESSERRÉ (3 996 MOTS)" 2>&1 | tail -1
- BALAYAGE — LA BASCULE DENSE/MASQUÉ EST UNE BIFURCATION À lr ≈ 7e-4 : LE DENSE SE DÉGRADE AU-DELÀ (3,13 → 3,58 → 3,85) QUAND LE MASQUÉ RESTE STABLE (3,16 → 2,86 
- BISECTION — LA BASCULE EST ENTRE 5e-4 (+0,035) ET 6e-4 (−0,327), LE SEUIL EST ~5,5e-4 ET NON 7e-4 ; LE DENSE CASSE AU-DELÀ, LE MASQUÉ CONTINUE DE S'AMÉLIORER (2
- BISECTION — LA BASCULE EST ENTRE 5e-4 (+0,035) ET 6e-4 (−0,327), LE SEUIL EST ~5,5e-4 ET NON 7e-4 ; LE DENSE CASSE AU-DELÀ, LE MASQUÉ CONTINUE DE S'AMÉLIORER (2
- PORTES — DEUX PASSES LE 24/11, 93 PORTES 90/3 CHACUNE ; INDICE ET MELANGE STRUCTURELLES, SESSIONS CIRCONSTANCIEL (HEARTBEAT DE LA SESSION COURANTE, RAFRAÎCHI, V
- ÉTAT — EN-TÊTE RESSERRÉ (3 998 MOTS)" 2>&1 | tail -1; date; pgrep -c "bash -c sleep 11652" 2>/dev/null; pgrep -fa "bash -c sleep" | grep -v pgrep | head -3
- A6.2 — LE CONTRÔLE À CHAUD : UNE SECONDE EXÉCUTION RELIT 16,1 Go (31 510 888 BLOCS) — CHAQUE DÉMARRAGE RELIT LE MODÈLE, C'EST BIEN LE CHARGEMENT" 2>&1 | tail -1
- ÉTAT — EN-TÊTE RESSERRÉ (3 999 MOTS)" 2>&1 | tail -1; date
- MIROIR AU PAS JUSTE — LE DENSE GAGNE À L'ENTRÉE (3,1280 CONTRE 3,1630) ET À LA SORTIE (0,951 CONTRE 0,868 DE MOTS VALIDES) : LE GAIN DU MASQUE À lr ÉLEVÉ ÉTAIT 
- NUIT PHASE A — LE SIGNE SUIT LE PAS À 11,3 M AUSSI, 3 GRAINES : −1,25 BPB À 1e-3 (25 ÉCARTS-TYPES), +0,008 À 5e-4 (ÉGALITÉ) ; LA BIFURCATION N'EST PAS UNE AFFAI
- ÉTAT — 3 999 MOTS" 2>&1 | tail -1; date; tail -1 work/listes/nuit-24-11.log
- ÉTAT — 3 997 MOTS" 2>&1 | tail -1
- NUIT PHASE B — À 34,3 M, lr 1e-3 FAIT DIVERGER LE DENSE (4,21 CONTRE 2,13 À SON OPTIMUM, +2,09) QUAND LE MASQUÉ TIENT (2,31) : L'ÉCART DU MASQUE GRANDIT AVEC LA
- NUIT — LA LONGUEUR, 3 GRAINES : LE CREUX NE RATTRAPE PAS, L'ÉCART PASSE DE 0,2272 (3 000 PAS) À 0,2797 (6 000 PAS), SOIT +0,052 BPB À 7,8 σ ; LE DENSE EST À 1,8
- ÉTAT — COMPTEURS (854 FICHES, 1 227 JSON)" 2>&1 | tail -1; date; tail -1 work/listes/nuit-24-11.log
- NUIT — LA LONGUEUR SE STABILISE : L'ÉCART DENSE/CREUX PASSE DE 0,227 (3 000) À 0,280 (6 000, 3 GRAINES) PUIS 0,268 (10 000) — UN COÛT FIXE D'ENVIRON +0,27 BPB, 
- NUIT — LA LONGUEUR SE STABILISE : L'ÉCART DENSE/CREUX PASSE DE 0,227 (3 000) À 0,280 (6 000, 3 GRAINES) PUIS 0,268 (10 000) — UN COÛT FIXE D'ENVIRON +0,27 BPB, 
- ROADMAP — LES LISTES : LE SIGNE SUIT LE PAS, L'ÉCART EST UN COÛT FIXE (+0,27), LE FORMAT VIT PAR LE BUS ; LA LIGNE A PASSE AU 24-25/11" 2>&1 | tail -1
- NUIT PHASE E — LE COÛT DE LA PARCIMONIE DÉCROÎT AVEC LA TAILLE : À 10 000 PAS, LE 34,3 M PAIE +0,118 BPB QUAND LE 11,3 M PAIE +0,268 ; LE « COÛT FIXE » EST FIXE
- ÉTAT — LA PUCE LISTES SE COMPACTE (3 995 MOTS)" 2>&1 | tail -1; date
- JOURNAL — LA NUIT DU 24-25 : LE PAS TRANCHE À 3 GRAINES ET AUX DEUX TAILLES (À 1e-3 LE DENSE DIVERGE À 34 M, +2,09), LA LONGUEUR STABILISE (+0,27 À 11 M, +0,12 
- ÉTAT — EN-TÊTE AU 25/11, 3 995 MOTS" 2>&1 | tail -1; date; pgrep -f "bash -c sleep 45756" >/dev/null && echo "portes 5 h ✓" || echo "portes absentes"
- A6.2 — LE BALAYAGE DES COUCHES FERME LA DÉMONSTRATION : LES OCTETS LUS SONT LINÉAIRES EN N (257 MIO PAR COUCHE + 1 480 MIO DE BASE), DONC LE COÛT SUIT LES COUCH
- NUIT — LES 10 000 PAS À 3 GRAINES : DENSE 1,7901 ± 0,0062 CONTRE HUBS 2,0682 ± 0,0114, ÉCART +0,2781 (21 σ) — STABLE DEPUIS 6 000 PAS ; ET LE COÛT DÉCROÎT AVEC 
- NUIT — À 20 000 PAS L'ÉCART SE REFERME À +0,210 (CONTRE +0,278 À 6-10 000) : LE CREUX RATTRAPE LENTEMENT, LA COURBE MONTE, PLAFONNE PUIS REDESCEND — UN RETARD L
- ÉTAT — 3 999 MOTS" 2>&1 | tail -1; date
- ÉTAT — 4 000 MOTS" 2>&1 | tail -1; sleep 7200; date; tail -2 work/portes-1125-05h.log 2>/dev/null; pgrep -fc "toutes-les-portes"
- SYNTHÈSE — LE VERDICT DU CHANTIER LISTES APRÈS LA NUIT : LE PAS DÉCIDE (BIFURCATION ~5,5e-4, LE DENSE DIVERGE À 1e-3), LE RETARD EST LONG MAIS SE RÉSORBE (0,28 
- ÉTAT — LA PUCE LISTES SE CLOS, COMPTEURS À JOUR (3 999 MOTS)" 2>&1 | tail -1
- JOURNAL — LE 25/11 AVANT L'AUBE : LA NUIT A TOUT TRANCHÉ (LE PAS DÉCIDE, LA LONGUEUR SE RÉSORBE, A6.2 EST LE CHARGEMENT)" 2>&1 | tail -1
- ÉTAT — 3 998 MOTS" 2>&1 | tail -1; sleep 4200; date; tail -2 work/portes-1125-05h.log 2>/dev/null; pgrep -fc "toutes-les-portes"
- PORTES — LA PASSE DE FIN DE NUIT (5 H) : 93 PORTES, 90/3 ; INDICE ET MELANGE STRUCTURELLES, SESSIONS DE CIRCONSTANCE (HEARTBEAT RAFRAÎCHI, VERT APRÈS) ; LES POR
- INDEX — LES FICHES DE LA NUIT (CAMPAGNE, A6.2, LONGUEUR) ENTRENT DANS L'INDEX" 2>&1 | tail -1
- NUIT — LE COÛT DE LA PARCIMONIE DÉCROÎT AVEC LA TAILLE ET LE RATTRAPAGE N'EXISTE QU'AU GRAND MODÈLE : +0,315 (2,76 M À 20 000), +0,210 (11,3 M), +0,118 (34,3 M 

