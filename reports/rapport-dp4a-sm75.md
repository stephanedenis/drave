# dp4a sur sm_75 : la « mort » était une erreur de mesure, le gain est réel mais petit

> **Ligne de roadmap** : A5 (PTX, matériels) · A6.2 (le flux) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ `dp4a` **fonctionne** sur sm_75 avec CUDA 13 / PTX 9.0, à condition d'écrire
> `dp4a.s32.s32` — le qualifier porte sur les **octets**, pas sur les types source ; ✅ **exact**
> (écart 0,0e0 contre l'int32, même ordre de somme) ; ⚠️ le gain n'est que **×1,14 à ×1,31** sur
> la tête complète et le dp4a est **plus lent** sur la tête réduite à 8 192 lignes (×0,97, ×0,78,
> ×0,81 à B=16, 32, 64) ; la « mort » du dp4a annoncée le 25/11 était une **erreur de mesure**
> (le code retour affiché était celui de `head`, et la syntaxe testée était invalide).
>
> **Dispositif** : Quadro RTX 5000 (sm_75), driver 580.196.07, CUDA 13.0.88 (ptxas 13.0.88,
> PTX 9.0) ; tête Qwen2.5-0.5B-Q8_0, 151 936 × 896, 28 blocs de 32 ; noyaux
> `tete_q8_lot_dp4a` / `proj_q8_lot_dp4a` (tuile de 32 lignes, 256 fils), `asm("dp4a.s32.s32 …")`,
> q et xr en `signed char` ; référence = `tete_q8_lot` int32 ; banc `--gpu-banc-lot-dp4a`.
> **Données** : [`dp4a-sm75.json`](dp4a-sm75.json) ; fiche précédente : [`rapport-gpu-lot.md`](rapport-gpu-lot.md).

## Ce qui est mesuré

Chaque point est la **médiane de 5 passes** du rapport **dp4a / int32** : le même noyau lot, les
mêmes jetons, seule l'instruction de produit change ; l'écart est la différence des sorties contre
l'int32.

Tête complète (151 936 lignes) :

| B | dp4a / int32 | écart |
|---:|---:|---:|
| 8 | **×1,31** | 0,0e0 |
| 16 | **×1,14** | 0,0e0 |
| 32 | **×1,20** | 0,0e0 |
| 64 | **×1,26** | 0,0e0 |

Tête réduite à 8 192 lignes :

| B | dp4a / int32 | écart |
|---:|---:|---:|
| 8 | **×1,18** | 0,0e0 |
| 16 | **×0,97** | 0,0e0 |
| 32 | **×0,78** | 0,0e0 |
| 64 | **×0,81** | 0,0e0 |

**La passe 1 est un outlier** : ×1,26 / 1,31 / 1,35 / 1,18 sur la tête réduite et ×1,27 / 1,19 /
1,23 / 1,26 sur la complète ; les médianes portent sur les 5 passes, l'outlier se lit comme un effet
de chauffe ou d'horloge, pas comme le régime.

Référence int32 (lot / série), et écart des sorties contre la série :

| B | complète × | écart | 8 192 × | écart |
|---:|---:|---:|---:|---:|
| 8 | ×2,39 | 2,1e-7 | ×2,29 | 2,2e-7 |
| 16 | ×2,92 | 2,3e-7 | ×2,31 | 2,1e-7 |
| 32 | ×3,05 | 2,3e-7 | ×2,32 | 1,9e-7 |
| 64 | ×3,24 | 3,1e-7 | ×2,54 | 2,3e-7 |

Sur les 5 passes, la référence int32 oscille **×2,07–3,38** (complète) et **×2,19–2,54** (8 192).
En croisant les deux tableaux, le **dp4a / série** vaut ≈3,1 / 3,3 / 3,8 / 4,0 (complet) et
≈2,7 / 2,2 / 1,7 / 1,8 (8 192) — **approximatif**, les deux rapports venant de runs différents.

À B=64 la tête fait ~8,7 GMAC : le lot dp4a met 33,9 ms (rapatriement compris), dont ~27 ms de
calcul, soit ≈**320 GMAC/s**. C'est très loin du pic int8 du GPU.

## La cause du faux négatif

1. **Le tube mange le code retour.** Le test du 25/11 finissait par
   `ptxas … 2>&1 | head -1; echo rc=$?` : le `rc` affiché est celui de `head` (0), pas celui de
   `ptxas` (255). On ne mesure jamais un statut à travers un tube — `PIPESTATUS`, ou pas de tube.
2. **La syntaxe testée n'existe pas.** `.s8.s8` et `.u8.u8` sont invalides : le qualifier
   `dp4a.atype.btype` porte sur les **octets** et n'accepte que `{.u32, .s32}` (PTX ISA 9.0
   §9.7.1.23, sm_61+). Les en-têtes CUDA 13 (`sm_61_intrinsics.hpp`) exposent `dp4a.s32.s32` et
   `dp4a.u32.u32`. Avec `dp4a.s32.s32`, tout passe : le qualifier ne dit pas le type C de `q` et
   `xr` (des `signed char`), il dit comment lire les quatre octets empaquetés.

## Le contrôle négatif

- **32/32 refusées, 32/32 acceptées.** 2 architectures (sm_75, sm_80) × 2 versions PTX (9.0, 8.5)
  × 2 déclarations de registres (`.b32`, `.s32`) × 4 anciennes formes (`.s8.s8`, `.u8.u8`, `.s8.u8`,
  `.s32.s32.s32`) = 32 refus, rc=255, même erreur « Unexpected instruction types specified for
  'dp4a' » ; les 4 formes `.s32.s32`, `.u32.u32`, `.s32.u32`, `.u32.s32` passent 32/32, rc=0, stderr
  vide. sm_80 ne discrimine rien : c'est la **syntaxe**, pas l'architecture.
- **Contrôles négatifs** : même PTX sans dp4a rc=0 (`.b32`, `.s32`), `mad.lo.s32` rc=0 (`.b32`, `.s32`), PTX vide rc=0.
- **Exactitude** : écart dp4a / int32 = **0,0e0 partout** — produit entier exact, même ordre de
  somme. L'écart de la fiche précédente était int32 contre série, pas dp4a contre int32.
- **JIT du driver** : `cuModuleLoadDataEx` rc=0, `cuLaunchKernel` + `cuCtxSynchronize` rc=0,
  résultats exacts pour les 4 variantes (768, 33 536, −31 744, 512) ; l'ancienne syntaxe `.s8.s8`
  via JIT donne rc=218 (`CUDA_ERROR_INVALID_PTX`).
- **SASS** : `IDP.4A.S8.S8` (et `U8.U8`, `S8.U8`, `U8.S8`) — la vraie instruction est émise, pas
  une émulation. Le PTX du moteur porte 16 `dp4a.s32.s32` (8 par noyau), `ptxas -arch=sm_75` rc=0.
- **La petite tête perd** : à 8 192 lignes, dp4a est plus lent à B≥16 (×0,97, ×0,78, ×0,81) — le gain n'est pas un artefact.

## Ce que ça change

- Le chemin dp4a reste **opt-in** (`--gpu-banc-lot-dp4a`) ; le défaut reste le noyau lot int32.
- Le prochain levier n'est **pas dp4a** mais le **chemin de données de la tête** : le noyau dp4a
  paie l'emballage des 4 octets (4 loads + shifts + ors) que l'int32 ne paie pas. Remplacer 4 IMAD
  par 1 IDP4A ne peut pas donner ×4 si la tête n'est pas bornée par le calcul entier.
- Un chemin qui recevrait les poids **déjà empaquetés** (ou des activations déjà en mots de
  32 bits) supprimerait ce coût : c'est là qu'est le gain suivant, pas dans l'instruction.
- Reste acquis : dp4a existe, est exact, et émet `IDP.4A` sur sm_75 ; le 170 GMAC/s de la fiche
  précédente est périmé (voir l'erratum en fin de [`rapport-gpu-lot.md`](rapport-gpu-lot.md)).

## Ce qui pourrait la rendre fausse

- **Horloge et occupancy non consignées** : la référence int32 oscille ×2,07–3,38 sur 5 passes ;
  les × portent ce bruit et ne se reproduiront pas à l'identique.
- **Activations du banc en 0/1** : seuls les octets 0 et 1 sont exercés ; les signes des activations
  et les octets non signés ne sont pas testés — `.u32.s32` serait requis pour des activations non
  signées.
- **dp4a / série** est dérivé de runs différents : approximatif, à ne pas citer comme une mesure.
- **Un seul modèle, une seule tête** : Qwen2.5-0.5B-Q8_0, 151 936 × 896 ; les têtes spike, de formes
  différentes, ne sont pas mesurées.
- **La passe 1 était un outlier** : si elle représentait le régime, les médianes bougeraient.

## Pour refaire

```bash
cd drave-core && bash gpu/compiler.sh && cargo build --release
DRAVE_GPU=1 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a --limit 8192
DRAVE_GPU=1 ./target/release/drave ../models/Qwen2.5-0.5B-Q8_0.gguf --gpu-banc-lot-dp4a
```

Fichiers : `drave-core/gpu/drave_gpu.cu` (noyaux), `drave-core/src/main.rs` (banc `run_gpu_banc_lot_dp4a`), `reports/dp4a-sm75.json` (mesures).
