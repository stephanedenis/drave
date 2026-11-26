# Le lot Q8 sur GPU — la tête 2–3× le noyau warp et 14× le CPU ; le noyau reste borné par le calcul

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-25 ·
> **Verdict** : ✅ le noyau **lot** (`tete_q8_lot`) fait **2,0–3,1×** le noyau warp série et
> **~14×** le CPU sur la tête 151 936 × 896 du Qwen 0,5B ; ✅ exact (écart 2–3·10⁻⁷, l'ordre de
> la somme flottante) ; ⚠️ le gain reste **loin** du 64× de la bande passante — le noyau est
> **borné par le calcul** (170 GMAC/s), la suite est le `__dp4a` / les tenseurs INT8, le lot du
> modèle complet et la tuile LIF.
>
> **Dispositif** : GPU 1 = Quadro RTX 5000 (16 Go, sm_75) ; moteur `drave-core` (Rust,
> `drave_gpu.ptx` clang) ; tête Qwen2.5-0.5B-Q8_0, 151 936 × 896, 28 blocs de 32 ; noyau série
> `tete_q8_warp` (une warp par ligne) ; noyau lot `tete_q8_lot` (tuile de 32 lignes en mémoire
> partagée, 256 fils, B jetons) ; CPU 20 fils ; contrôle = sorties série (le même produit
> entier, seul l'ordre de la somme flottante change).
> **Données** : [`gpu-lot.json`](gpu-lot.json).

## Ce qui est mesuré

Tête complète (151 936 lignes, 144,6 Mo) :

| B | série (ms) | lot (ms) | × | écart |
|---:|---:|---:|---:|---:|
| 8 | 15,6 | 5,6 | **2,77** | 2,1e-7 |
| 16 | 28,7 | 10,0 | **2,88** | 2,3e-7 |
| 32 | 55,5 | 23,8 | **2,33** | 2,3e-7 |
| 64 | 104,3 | 51,3 | **2,03** | 3,1e-7 |

Tête limitée à 8 192 lignes (7,8 Mo, tient dans le L2) : ×2,38 (B=8), ×2,84 (B=16), ×3,12
(B=32), ×2,91 (B=64).

Avec le CPU (20 fils, tête complète) : **11,0 ms** pour 64 jetons de tête, soit **704 ms**
pour 64 jetons ; le lot GPU fait **51,3 ms** pour les 64 (0,8 ms/jeton), **13,7×** le CPU ; la
série GPU (104,3 ms) fait **6,7×** le CPU.

## Pourquoi seulement 2–3× et pas 64×

Le lot lit les poids **une fois** pour B jetons (144,6 Mo au lieu de B×144,6 Mo) ; c'est bien le
gain de trafic. Mais le noyau est **borné par le calcul**, pas par la mémoire : 8,7 G de MAC
entiers pour 64 jetons, et 51,3 ms → **170 GMAC/s**, alors que le GPU peut faire ~1 TMAC/s en
int32 et ~130 TOPS en int8. Le noyau fait un `int` par fil et par produit (un fil par (jeton,
ligne), la boucle sur les 28 blocs) sans `__dp4a` ni tenseurs. Le plafond mémoire (144,6 Mo /
448 Go/s = 0,32 ms) est 160× sous le mesuré : c'est le calcul qui bloque.

## Ce que ça change pour les modèles spike

Les têtes des modèles spike sont du même genre : SpikeGPT 216M = 50 277 × 768 ; Nord 618M =
128 256 × 1 536 ; Nord 1,088B = 128 256 × 2 048. Le même noyau lot s'y applique (Q8) et le
même plafond (le calcul) ; les activations binaires (0/1) rendent le `__dp4a` et les tenseurs
INT8 **exacts** (le produit entier est le même que le CPU) — c'est la suite naturelle : le
`__dp4a` (×4) puis le `mma.sync` s8 (×10–30), et la tuile LIF pour les 10 pas.

## Ce qui pourrait le rendre faux

- Le contrôle est la **série GPU** (le même produit entier) ; l'écart 2–3·10⁻⁷ est l'ordre de
  la somme flottante, pas une erreur de quantisation.
- Le CPU 11,0 ms est mesuré sur 20 fils avec la tête complète ; le lot GPU 51,3 ms inclut le
  transfert des 64 sorties (39 Mo, ~6,5 ms) — le noyau seul est plus rapide.
- Un seul modèle (Qwen 0,5B), une seule tête ; les têtes spike n'ont pas été exécutées (mêmes
  formes, même noyau, non mesurées ici).
- Le B=64 paie le rapatriement des 39 Mo ; le B=16 est le meilleur compromis (×2,88).
- La machine (RTX 5000, 448 Go/s) et le PTX sm_75 ; un autre GPU change les chiffres.

## Ce que ça change dans le moteur

- `tete_q8_lot`/`proj_q8_lot` (Rust `gpu.rs` : `charger_lot`, `tete_lot`, `proj_lot`) ;
  `--gpu-banc-lot` pour rejouer.
- La prochaine action : le `__dp4a` (le produit 4×8 bits par instruction) dans le noyau lot,
  puis le lot du **modèle complet** (projections + attention + tête) et la tuile LIF des
  modèles spike.

## Pour refaire

```bash
cd drave-core && bash gpu/compiler.sh && cargo build --release
DRAVE_GPU=1 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot --limit 8192
DRAVE_GPU=1 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot
```

## Fichiers

- `drave-core/gpu/drave_gpu.cu` — `tete_q8_lot`, `proj_q8_lot`.
- `drave-core/src/gpu.rs` — `charger_lot`, `tete_lot`, `proj_lot`.
- `drave-core/src/main.rs` — `run_gpu_banc_lot`, `--gpu-banc-lot`.
- `reports/gpu-lot.json` — les mesures.

## Erratum (2026-11-26)

Les × de cette fiche ne se reproduisent pas à l'identique : l'horloge du GPU et l'occupancy n'étaient
pas consignées, et la référence int32 oscille ×2,07–3,38 sur 5 passes. Le « 170 GMAC/s, borné par
le calcul » est périmé : aujourd'hui ≈320 GMAC/s en ~27 ms pour le lot dp4a (33,9 ms pour l'int32), donc le goulot
est ailleurs — emballage des octets, accès, occupation. Voir [`rapport-dp4a-sm75.md`](rapport-dp4a-sm75.md).
