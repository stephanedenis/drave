# A8.3e — le lot est aligné sur le jeton : l'écart de 1,90 % venait de deux différences de chemin

> **Ligne de roadmap** : A8.3 (suite d'A8.3d) · **Date** : 2026-12-15 · **Verdict** : ✅
> **corrigé** — l'écart lot 1 / lot 4 (**1,90 %** sur Qwen2.5-0.5B-Q8_0) est ramené à
> **0,00 %** : `forward_lot` utilise désormais le **même produit scalaire d'attention** que
> `forward` (`dot8_avx` AVX2+FMA au lieu de `dot8` scalaire), et le GEMM par lots applique la
> **même parenthèse** que le matvec pour `Source8::Propre` (Q4_0 : **+2,78 % → 0,00 %**).
> Les lots 1, 2, 4, 8 et les threads 1/8 donnent tous **61,9920** (Q8_0) et **47,3769** (Q4_0).
>
> **Dispositif** : `tools/porte-flux.sh` (`--ppl-reparti`, modes 3 `--lot` et 4
> `--flux-blocs`), Qwen2.5-0.5B-Q8_0 (et Qwen2.5-0.5B-Q4_0), 24 ids, ctx 64, coupe 6/12/18,
> threads 1/8 ; JSON [`a83e-lot.json`](a83e-lot.json). Suite d'[A8.3c](rapport-a83c-lot.md)
> et [A8.3d](rapport-a83d-lot-threads.md).

## La question

A8.3c/d ont montré que le lot déplace la PPL de **1,90 %** à lui seul (61,9920 à lot 1 contre
60,8135 à lot ≥ 2), le même écart à 1 et 8 threads. Restait à localiser la différence exacte
entre le chemin jeton par jeton et le chemin par lots : « sommes réordonnées » était une
hypothèse, pas une localisation.

## Les deux causes localisées

1. **Produit scalaire d'attention** (`drave-core/src/model.rs`, `forward_lot` l. 6395/6429
   contre `forward` l. 7818-7824). `forward` passe par `point`, qui appelle `dot8_avx`
   (AVX2+FMA) quand le CPU le permet ; `forward_lot` appelait directement `Self::dot8`, le
   scalaire à huit accumulateurs. Ce ne sont pas seulement des sommes réordonnées : le FMA
   ne fait pas le même arrondi intermédiaire. C'est la cause de l'écart de **1,90 %** sur
   Q8_0.
2. **Parenthèse de multiplication `Source8::Propre`** (`drave-core/src/engine.rs`, branche
   mode 5 `gemm_dense_i8` contre branche mode 3 `matvec_dense_i8`). Pour `Propre`, le jeton calcule
   `dot × (échelle_poids × échelle_act)` et le lot `(dot × échelle_poids) × échelle_act` ;
   la multiplication f32 n'est pas associative. Sur Q4_0 (chargé en `Source8::Propre`), le
   lot 1 donne **47,3769** et le lot 4 **48,6948** (**+2,78 %**) alors que le correctif
   attention est déjà en place : deuxième cause, distincte.

## Ce qui est mesuré

| modèle | configuration | avant | après |
|---|---|---:|---:|
| Q8_0 | lot 1 | 61,9920 | **61,9920** |
| Q8_0 | lot 2 | — | **61,9920** |
| Q8_0 | lot 4 | **60,8135** | **61,9920** |
| Q8_0 | lot 8 | — | **61,9920** |
| Q8_0 | lot 4, 1 thread | 60,8135 (A8.3d) | **61,9920** |
| Q8_0 | lot 1/4, coupes 6/12/18 | — | **61,9920** |
| Q4_0 (`Propre`) | lot 1 | 47,3769 | **47,3769** |
| Q4_0 (`Propre`) | lot 4 (attention seule corrigée) | **48,6948** (+2,78 %) | **47,3769** |
| Q4_0 (`Propre`) | lots 2, 4, 8 | — | **47,3769** |

Le déterminisme est vérifié par deux mesures identiques du lot 4 : **61,9920 / 61,9920**.
La coupe 6/12/18 ne déplace rien (le mode 3 transporte le f32 exactement et la référence
locale est le modèle complet — l'égalité y est donc attendue par construction).

**Régime `DRAVE_PERTE_MAX=1`** : les modes 3/4 ne valent plus 62,7357 mais **58,3200**, comme
les modes 0/1/2 ; mode 3 lot 4 : **0,00e0** d'écart à deux nœuds. Le mode 4 retrouve le
codec du mode 2 : **64,9975**, écart **1,14e-1**, identique à `--lot 1`.

**Mode 4 en f32** : référence **61,9920** (au lieu de 60,8135), deux nœuds **64,2535**, écart
**3,65e-2** — exactement le mode 2, même codec. L'ancien écart de 4,45e-3 (60,5427) était un
artefact de la divergence de chemin qui compensait partiellement le codec.

## Le contrôle négatif

- **Ce que la correction devait changer** : le lot 4 de Q8_0 devait quitter **60,8135** pour
  rejoindre **61,9920** ; il vaut 61,9920. Le lot 4 de Q4_0 devait quitter **48,6948** pour
  rejoindre **47,3769** ; il vaut 47,3769. La référence du mode 4 devait suivre à **61,9920**
  (et 58,3200 en perte 1 %) ; elle suit.
- **Ce qu'elle ne devait pas changer** : mode 0/1 = **61,9920** avant et après ; mode 2 =
  référence 61,9920, écart codec **3,65e-2** (deux nœuds 64,2535) avant et après ; mode 3 à
  deux nœuds = écart exact **0,00e0** avant et après. Si le correctif avait changé le modèle
  plutôt que l'ordre de calcul, les modes 0/1/2 auraient bougé : ils n'ont pas bougé.
- **Contre-contrôle du diagnostic** : après le seul correctif attention, Q4_0 lot 4 vaut
  encore 48,6948 (+2,78 %) — preuve qu'une seconde différence existait bien ; après le
  correctif de parenthèse, il rejoint 47,3769.

## Ce qui pourrait le rendre faux

- **AVX2+FMA** : la référence épinglée 61,9920 dépend du chemin `point` (AVX2+FMA) ; sur une
  machine sans ces instructions, les deux chemins resteraient alignés sur `dot8` scalaire,
  mais le chiffre absolu pourrait différer (non mesuré).
- **Deux modèles seulement** (Q8_0 emprunté, Q4_0 via `Propre`), 24 ids, ctx 64, pas de MoE,
  MLA, hyper-connexions, ni `DRAVE_GPU_TETE` / `DRAVE_GPU_KV` / `DRAVE_Q8_BLOCS`.
- **La seconde coupe 6/18** ne change pas la référence (modèle complet) et le transport f32
  est exact : ce n'est pas un test indépendant de l'écart.
- **Plafond du mode 4 élargi** (1e-2 → 6e-2 en f32, 4e-2 → 1,2e-1 en perte 1 %) : l'ancien
  4,45e-3 était compensé par l'erreur de chemin ; le garde-fou relatif mode 4 ≤ mode 2 reste.
- **Portes** : seules `porte-flux` (LOT=1, LOT=4, perte 1 %) et `porte-n3-moteurs` ont été
  rejouées dans la timebox, pas `toutes-les-portes.sh`.
- **Une autre architecture/compilateur** pourrait réintroduire une différence de chemin non
  couverte par ces deux corrections.

## Limites

- La PPL n'est pas la qualité : le résultat dit l'**égalité des chemins**, pas la valeur du
  modèle.
- Pas de mesure de débit avant/après dans la timebox ; le lot utilise maintenant le même
  `dot8_avx` que le jeton (déjà payé par le chemin jeton), donc aucun surcoût attendu.
- Les chiffres « avant » ont été mesurés sur la même machine et le même dispositif.

## Références à mettre à jour (signalé, non modifié hors fichiers autorisés)

- `tools/porte-flux.sh` (modifié ici) : mode 3/4 f32 **60,8135 → 61,9920** ; perte 1 %
  **62,7357 → 58,3200** ; plafond mode 4 **1e-2 → 6e-2** (f32) et **4e-2 → 1,2e-1** (perte 1 %).
- `reports/rapport-a83c-lot.md` et `reports/rapport-a83d-lot-threads.md` restent des récits
  historiques (60,8135 / 62,7357).
- `tools/tests/documents/corpus/tableau/references-non-regression.md` garde l'ancienne ligne
  de sortie mode 4 (4,45e-3, réf 60,8135 / 60,5427) — à régénérer si le corpus est mis à jour.
- `docs/pilotage/references-non-regression.md` : à vérifier côté agent principal, aucune
  ligne numérique de ce type trouvée dans les sections lues.
- `docs/pilotage/backlog/A8.3-defaut.md` : la réduction de la non-équivalence du lot est
  traitée par A8.3e ; A8.3 reste **opt-in**.

## Preuves des portes

```bash
cargo build --release --manifest-path drave-core/Cargo.toml
LOT=1 bash tools/porte-flux.sh         # code 0 : 5 modes verts, mode 3 61.9920/0.00e0
LOT=4 bash tools/porte-flux.sh         # code 0 : 5 modes verts, mode 3 61.9920/0.00e0
DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh  # code 0 : 5 modes verts, refs 58.3200
bash tools/porte-n3-moteurs.sh         # code 0 : Rust vs numpy ≤ 3.576e-07, contrôle 3.730e-03
```

## Reproduire une mesure de lot

```bash
D=./drave-core/target/release/drave
M=models/Qwen2.5-0.5B-Q8_0.gguf
$D $M --tokenize --fichier data/wikitext2_test.txt --sortie /tmp/ids.txt
$D $M --flux-serveur 49321 --ctx 64 --threads 8 &
$D $M --ppl-reparti 127.0.0.1:49321 --couches-locales 12 --limit 24 --ctx 64 \
   --threads 8 --lot 4      # référence locale 61.9920 · deux nœuds 61.9920 · écart 0.00e0
```

## Fichiers

- `drave-core/src/model.rs` — `point` (AVX2+FMA) dans `forward_lot`, comme `forward`.
- `drave-core/src/engine.rs` — parenthèse `Propre` du GEMM par lots alignée sur le matvec.
- `tools/porte-flux.sh` — références et plafonds du lot alignés (une seule référence).
- `reports/a83e-lot.json` — mesures, dispositif, contrôle négatif, limites.
- `reports/rapport-a83e-lot.md` — cette fiche.
