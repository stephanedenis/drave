# Session 7d0c7158 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-11-26/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `7d0c7158-6468-4100-9f31-f93490837464` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-26 17:47 |
| Durée | 0.4 h |
| Tours | 2 |
| Messages | 43 |
| Appels d'outils | 48 |
| Fichiers touchés | 1 |
| Commandes | 44 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu es chargé du NETTOYAGE du code GPU et de rien d'autre. Réponds en français.  CONTEXTE. La session f0a900f6 a laissé 4 fichiers modifiés non commités — drave-core/gpu/drave_gpu.cu, drave-core/gpu/drave_gpu.ptx, drave-core/src/gpu.rs, drave-core/src/main.rs — contenant un essai `dp4a` (noyaux tete_q8_lot_dp4a / proj_q8_lot_dp4a, option --gpu- … [2374 caractères tronqués]

**Tour 2** — Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message:  RETOURNEMENT : la mesure refaite prouve que `dp4a` N'EST PAS mort. La syntaxe `.s8.s8` était fausse ; ptxas 13 exige `.s32.s32` (ou `.u32.u32`, `.s32.u32`, `.u32.s32`) — vérifié : rc=0, JIT du driver rc=0, SASS `IDP.4A.S8.S8`, résultats numériques exacts. L'ancien rc=0 venait d'un `| head` qui mangeait le code retour.  TA TÂCHE (même péri … [1634 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu es chargé du NETTOYAGE du code GPU et de rien d'autre. Réponds … [2654 caractères tronqués]

*31 appels d'outils.* Actions notables :

- bash — Inspect git status and HEAD
- bash — Save current diff to patch file
- bash — Show diff stat overall and for drave-core
- bash — Check for non-dp4a changes in drave-core
- bash — Show gpu.rs diff
- bash — Show main.rs diff
- bash — Show drave_gpu.cu diff
- bash — Analyze PTX diff structure
- bash — Inspect PTX diff header and deletions
- bash — List PTX diff hunks
- bash — Prove PTX changes are only added dp4a kernels plus label renumbering
- bash — Re-run normalized PTX diff analysis
- bash — Count dp4a occurrences in the four files
- bash — Restore four files and verify
- … et 17 autres

**Synthèse produite :**

⏵ Rédaction du livrable final

Nettoyage terminé, sans commit. Voici le livrable.

\## 1. Preuve sauvée

```
/tmp/dp4a-avant.patch   123 065 octets, 2 943 lignes
```
`git diff --stat` : `drave_gpu.cu +75`, `drave_gpu.ptx +942/−365`, `src/gpu.rs +95/−3`, `src/main.rs +44/−4` ; les 5 fichiers `journal/` du patch appartiennent à d'autres agents et n'ont pas été touchés.

\## 2. Contrôle « tout est dp4a »

Le filtre naïf demandé (`grep -v dp4a`) attrape 1 439 lignes, mais l'analyse fine montre que c'est le **corps des noyaux** et la **renumérotation PTX** :

- `.cu` : +75 lignes seulement, les deux noyaux `tete_q8_lot_dp4a` / `proj_q8_lot_dp4a` ; **aucun noyau existant modifié**.
- `.ptx` : 1er hunk = +577 lignes (les deux entrées dp4a) ; les 233 autres hunks forment 365 paires `−/+` **strictement identiques** après normalisation `BB\d+` → uniquement la renumérotation des labels provoquée par l'insertion.
- `src/gpu.rs` et `src/main.rs` : uniquement champs/chargement/méthodes dp4a, option `--gpu-banc-lot-dp4a` et sa fonction de banc.

Aucune modification étrangère : restauration autorisée.

\## 3. Restauration vérifiée

`git checkout --` sur les 4 chemins depuis HEAD `a4882b240`.

```
grep -c dp4a drave-core/gpu/drave_gpu.cu → 0
grep -c dp4a drave-core/gpu/drave_gpu.ptx → 0
git status --short drave-core → (vide)
```
PTX restauré : sha256 `f62bc9e11c86…`. `gpu/compiler.sh` non relancé : inutile, `.cu` et `.ptx` restaurés ensemble du même commit et le PTX charge.

\## 4. Build

```
warning: `drave-core` (bin "drave") generated 70 warnings ...
    Finished `release` profile [optimized] target(s) in 51.10s
```

\## 5. GPU retrouvé (aucun CUDA_ERROR_INVALID_PTX, exit 0)

`--gpu-banc-lot --limit 8192` (8192 × 896) :

```
B=8   série  1.0 ms · lot 0.5 ms · ×2.24 · écart 2.2e-7
B=16  série  1.9 ms · lot 0.9 ms · ×2.27 · écart 2.1e-7
B=32  série  3.6 ms · lot 1.5 ms · ×2.34 · écart 1.9e-7
B=64  série  7.2 ms · lot 3.2 ms · ×2.28 · écart 2.3e-7
```

`--gpu-banc-lot` sans limite (151 936 × 896) :

```
B=8   série  15.7 ms · lot  5.6 ms · ×2.82 · écart 2.1e-7
B=16  série  28.1 ms · lot 10.4 ms · ×2.69 · écart 2.3e-7
B=32  série  55.9 ms · lot 17.6 ms · ×3.18 · écart 2.3e-7
B=64  série 104.4 ms · lot 30.9 ms · ×3.38 · écart 3.1e-7
```
Deux passes supplémentaires : limite 8192 ×2.19–2.39 ; complet ×2.07–3.21.

\## 6. Écarts avec `reports/gpu-lot.json` — franchement

- **Les écarts numériques sont identiques** au JSON (2.2/2.1/1.9/2.3·10⁻⁷ et 2.1/2.3/2.3/3.1·10⁻⁷) : même noyau, mê
… [1030 caractères tronqués]

### Tour 2 — Agent 757b47b5-f578-4090-a0a9-84794bf7e342 sent a message:  RETOURNEMENT : la mesure refaite prouve que `dp4a` N'EST PAS … [1914 caractères tronqués]

*17 appels d'outils.* Actions notables :

- bash — Check tree status and patch stat
- bash — Read GPU compiler script
- bash — Apply patch to drave-core only and inspect
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu`
- bash — Regenerate PTX and inspect dp4a syntax
- bash — Build release with regenerated PTX
- bash — Run dp4a bench with limit 8192
- bash — Run dp4a bench without limit
- bash — Run int32 reference benches
- bash — Second pass of four benches
- bash — Check PTX kernels and git state
- bash — Assemble PTX and inspect dp4a SASS
- bash — Three more full dp4a passes
- … et 3 autres

**Synthèse produite :**

⏵ Livrable final : dp4a réintroduit, mesuré, arbre modifié

\## Résultat

`dp4a` **n'est pas mort** : avec `.s32.s32` (le qualifier porte sur les **octets**, pas le registre), le PTX compile, le driver le charge, et le résultat est **exact**. Mais le gain est **modeste (~1,2×)**, pas ×4.

\## Commandes et compilation

```
git apply --include='drave-core/*' /tmp/dp4a-avant.patch   → exit 0
\# 2× : dp4a.s8.s8 → dp4a.s32.s32 (lignes 698, 734 de drave_gpu.cu)
bash gpu/compiler.sh → exit 0 : « drave_gpu.ptx régénéré (9634 lignes) »
                                « noyaux exportés : 19 »
cargo build --release → exit 0 (56,84 s)
```
PTX : 16 instructions `dp4a.s32.s32` (8 par noyau), 2 entrées dp4a, 0 `s8.s8`. `ptxas -arch=sm_75` → exit 0, et `cuobjdump -sass` montre bien **`IDP.4A.S8.S8`** dans les deux noyaux.

\## Les 4 runs (passe 1, aucune erreur `CUDA_ERROR_INVALID_PTX`)

`--gpu-banc-lot-dp4a --limit 8192` :
```
B=8   int32  0.4 ms · dp4a  0.3 ms · ×1.26 · écart 0.0e0
B=16  int32  0.7 ms · dp4a  0.5 ms · ×1.31 · écart 0.0e0
B=32  int32  1.2 ms · dp4a  0.9 ms · ×1.35 · écart 0.0e0
B=64  int32  2.0 ms · dp4a  1.7 ms · ×1.18 · écart 0.0e0
```
`--gpu-banc-lot-dp4a` complet :
```
B=8   int32  6.4 ms · dp4a  5.0 ms · ×1.27 · écart 0.0e0
B=16  int32  9.3 ms · dp4a  7.9 ms · ×1.19 · écart 0.0e0
B=32  int32 17.9 ms · dp4a 14.5 ms · ×1.23 · écart 0.0e0
B=64  int32 34.5 ms · dp4a 27.3 ms · ×1.26 · écart 0.0e0
```
`--gpu-banc-lot --limit 8192` (référence int32/série) : 1.1/0.5 ×2.29 ; 1.9/0.8 ×2.31 ; 3.6/1.6 ×2.32 ; 7.2/2.8 ×2.54 ; écarts 2.2/2.1/1.9/2.3e-7.
`--gpu-banc-lot` complet : 15.7/6.6 ×2.39 ; 28.9/9.9 ×2.92 ; 56.8/18.6 ×3.05 ; 110.0/33.9 ×3.24 ; écarts 2.1/2.3/2.3/3.1e-7.

La référence int32 **n'a pas bougé** (×2,19–2,54 et ×2,07–3,38 selon les passes, contre 2,24–2,39 et 2,07–3,38 avant dp4a).

\## Répétitions (5 passes) — honnêtement

La passe 1 à 8192 était un **outlier**. Médianes :
- **Complet, dp4a/int32** : ×1,31 (B=8), ×1,14 (B=16), ×1,20 (B=32), ×1,26 (B=64) → **≈1,2–1,3×**.
- **Limite 8192** : ×1,18, ×0,97, ×0,78, ×0,81 → sur la petite tête dp4a est **plus lent** à B≥16.
- **dp4a vs série** (dérivé, produits de ratios de runs différents) : complet ≈3,1 / 3,3 / 3,8 / 4,0 ; 8192 ≈2,7 / 2,2 / 1,7 / 1,8.

Hypothèse du faible gain : l'emballage des 4 octets (loads + shifts + ors) que l'int32 ne paie pas, et une tête qui reste à ~320 GMAC/s (8,7 GMAC en ~27 ms), très loin du pic int8 → elle n'est pas bornée par le calcul, donc `IDP4A` ne peut pas donner ×4.

\#
… [571 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/gpu/drave_gpu.cu` | 0 | 1 |

### Commandes exécutées (échantillon)

- **T1** Inspect git status and HEAD
- **T1** Save current diff to patch file
- **T1** Show diff stat overall and for drave-core
- **T1** Check for non-dp4a changes in drave-core
- **T1** Show gpu.rs diff
- **T1** Show main.rs diff
- **T1** Show drave_gpu.cu diff
- **T1** Analyze PTX diff structure
- **T1** Inspect PTX diff header and deletions
- **T1** List PTX diff hunks
- **T1** Prove PTX changes are only added dp4a kernels plus label renumbering
- **T1** Re-run normalized PTX diff analysis
- **T1** Count dp4a occurrences in the four files
- **T1** Restore four files and verify
- **T1** Check worktree status and PTX inclusion
- **T1** Build release binary
- **T1** Run GPU lot bench limit 8192
- **T1** Run full GPU lot bench without limit
- **T1** Read gpu-lot report JSON
- **T1** Check GPU state and running compute apps
- **T1** Check commit dates and report history
- **T1** Repeat both benches twice
- **T1** Compare GPU files at measurement commit and HEAD
- **T1** Hash restored files and confirm saved patch
- **T1** List GPUs and device selection code
- **T1** Sample GPU clocks during three full benches
- **T1** Read GPU device selection code
- **T1** Look for companion GPU lot report fiche
- **T1** Read GPU lot report fiche
- **T1** Summarize saved patch and final state
- **T2** Check tree status and patch stat
- **T2** Read GPU compiler script
- **T2** Apply patch to drave-core only and inspect
- **T2** Regenerate PTX and inspect dp4a syntax
- **T2** Build release with regenerated PTX
- **T2** Run dp4a bench with limit 8192
- **T2** Run dp4a bench without limit
- **T2** Run int32 reference benches
- **T2** Second pass of four benches
- **T2** Check PTX kernels and git state
- … et 4 autres

## 4. Mesures et résultats marquants

- **T1** `+                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `+	.reg .b16 	%rs<2>;`
- **T1** `+	.reg .b32 	%r<167>;`
- **T1** `+	.reg .b64 	%rd<27>;`
- **T1** `+	ld.param.b32 	%r16, [tete_q8_lot_dp4a_param_6];`
- **T1** `+	ld.param.b32 	%r15, [tete_q8_lot_dp4a_param_5];`
- **T1** `+	ld.param.b32 	%r14, [tete_q8_lot_dp4a_param_4];`
- **T1** `+	ld.param.b64 	%rd10, [tete_q8_lot_dp4a_param_0];`
- **T1** `+	cvta.to.global.u64 	%rd1, %rd10;`
- **T1** `+	ld.param.b64 	%rd11, [tete_q8_lot_dp4a_param_1];`
- **T1** `+	cvta.to.global.u64 	%rd2, %rd11;`
- **T1** `tête token_embd.weight : 8192 × 896 · lot Q8_0`
- **T1** `B=8   série      1.0 ms · lot      0.5 ms · ×2.24 · écart 2.2e-7`
- **T1** `B=16  série      1.9 ms · lot      0.9 ms · ×2.27 · écart 2.1e-7`
- **T1** `B=32  série      3.6 ms · lot      1.5 ms · ×2.34 · écart 1.9e-7`
- **T1** `B=64  série      7.2 ms · lot      3.2 ms · ×2.28 · écart 2.3e-7`
- **T1** `tête token_embd.weight : 151936 × 896 · lot Q8_0`
- **T1** `B=8   série     15.7 ms · lot      5.6 ms · ×2.82 · écart 2.1e-7`
- **T1** `B=16  série     28.1 ms · lot     10.4 ms · ×2.69 · écart 2.3e-7`
- **T1** `B=32  série     55.9 ms · lot     17.6 ms · ×3.18 · écart 2.3e-7`
- **T1** `B=64  série    104.4 ms · lot     30.9 ms · ×3.38 · écart 3.1e-7`
- **T1** `Quadro RTX 5000, 0 %, 1 MiB, 16384 MiB, 300 MHz, 2100 MHz, 30, 20.18 W`
- **T1** `Quadro RTX 5000, 0 %, 1 MiB, 16384 MiB, 300 MHz, 2100 MHz, 28, 16.48 W`
- **T1** `B=8   série      1.1 ms · lot      0.5 ms · ×2.19 · écart 2.2e-7`
- **T1** `B=16  série      2.0 ms · lot      0.9 ms · ×2.27 · écart 2.1e-7`
- **T1** `B=32  série      3.8 ms · lot      1.7 ms · ×2.26 · écart 1.9e-7`
- **T1** `B=64  série      7.5 ms · lot      3.1 ms · ×2.39 · écart 2.3e-7`
- **T1** `B=8   série     15.3 ms · lot      5.4 ms · ×2.82 · écart 2.1e-7`
- **T1** `B=16  série     27.5 ms · lot      9.3 ms · ×2.95 · écart 2.3e-7`
- **T1** `B=32  série     54.3 ms · lot     18.4 ms · ×2.96 · écart 2.3e-7`
- **T1** `B=64  série     96.2 ms · lot     30.2 ms · ×3.19 · écart 3.1e-7`
- **T1** `B=8   série      1.0 ms · lot      0.4 ms · ×2.26 · écart 2.2e-7`
- **T1** `B=16  série      1.7 ms · lot      0.8 ms · ×2.15 · écart 2.1e-7`
- **T1** `B=32  série      3.2 ms · lot      1.5 ms · ×2.18 · écart 1.9e-7`
- **T1** `B=64  série      6.3 ms · lot      2.8 ms · ×2.29 · écart 2.3e-7`
- **T1** `B=8   série     13.2 ms · lot      6.4 ms · ×2.07 · écart 2.1e-7`
- **T1** `B=16  série     24.5 ms · lot      9.9 ms · ×2.48 · écart 2.3e-7`
- **T1** `B=32  série     49.1 ms · lot     17.1 ms · ×2.88 · écart 2.3e-7`
- **T1** `B=64  série     96.6 ms · lot     30.1 ms · ×3.21 · écart 3.1e-7`
- **T1** `1 0, 300 MHz, 0 %, 19.08 W 1, 1935 MHz, 3 %, 58.53 W`
- **T1** `1 0, 300 MHz, 0 %, 19.74 W 1, 1935 MHz, 50 %, 58.01 W`
- **T1** `1 0, 300 MHz, 0 %, 20.07 W 1, 300 MHz, 0 %, 16.56 W`
- **T1** `1 0, 300 MHz, 0 %, 20.12 W 1, 300 MHz, 0 %, 16.41 W`
- **T1** `1 0, 600 MHz, 0 %, 19.09 W 1, 1935 MHz, 0 %, 79.30 W`
- **T1** `1 0, 600 MHz, 0 %, 19.18 W 1, 1935 MHz, 0 %, 61.77 W`
- **T1** `1 0, 600 MHz, 0 %, 19.18 W 1, 1935 MHz, 3 %, 58.36 W`
- **T1** `1 0, 600 MHz, 0 %, 19.19 W 1, 1935 MHz, 53 %, 85.33 W`
- **T1** `1 0, 600 MHz, 0 %, 19.20 W 1, 1935 MHz, 53 %, 128.17 W`
- **T1** `1 0, 600 MHz, 0 %, 19.28 W 1, 1935 MHz, 53 %, 110.42 W`
- **T1** `15 720 MHz`
- **T1** `13 600 MHz`
- **T1** `4 300 MHz`
- **T1** `> **~14×** le CPU sur la tête 151 936 × 896 du Qwen 0,5B ; ✅ exact (écart 2–3·10⁻⁷, l'ordre de`
- **T1** `> `drave_gpu.ptx` clang) ; tête Qwen2.5-0.5B-Q8_0, 151 936 × 896, 28 blocs de 32 ; noyau série`
- **T1** `Tête complète (151 936 lignes, 144,6 Mo) :`
- **T1** `Tête limitée à 8 192 lignes (7,8 Mo, tient dans le L2) : ×2,38 (B=8), ×2,84 (B=16), ×3,12`
- **T1** `(B=32), ×2,91 (B=64).`
- **T1** `Avec le CPU (20 fils, tête complète) : **11,0 ms** pour 64 jetons de tête, soit **704 ms**`
- **T1** `pour 64 jetons ; le lot GPU fait **51,3 ms** pour les 64 (0,8 ms/jeton), **13,7×** le CPU ; la`
- **T1** `série GPU (104,3 ms) fait **6,7×** le CPU.`
- **T1** `Le lot lit les poids **une fois** pour B jetons (144,6 Mo au lieu de B×144,6 Mo) ; c'est bien le`
- **T1** `entiers pour 64 jetons, et 51,3 ms → **170 GMAC/s**, alors que le GPU peut faire ~1 TMAC/s en`
- **T1** `ligne), la boucle sur les 28 blocs) sans `__dp4a` ni tenseurs. Le plafond mémoire (144,6 Mo /`
- **T1** `448 Go/s = 0,32 ms) est 160× sous le mesuré : c'est le calcul qui bloque.`
- **T1** `Les têtes des modèles spike sont du même genre : SpikeGPT 216M = 50 277 × 768 ; Nord 618M =`
- **T1** `128 256 × 1 536 ; Nord 1,088B = 128 256 × 2 048. Le même noyau lot s'y applique (Q8) et le`
- **T1** ``__dp4a` (×4) puis le `mma.sync` s8 (×10–30), et la tuile LIF pour les 10 pas.`
- **T1** `- Le CPU 11,0 ms est mesuré sur 20 fils avec la tête complète ; le lot GPU 51,3 ms inclut le`
- **T1** `transfert des 64 sorties (39 Mo, ~6,5 ms) — le noyau seul est plus rapide.`
- **T1** `- Le B=64 paie le rapatriement des 39 Mo ; le B=16 est le meilleur compromis (×2,88).`
- **T1** `- La machine (RTX 5000, 448 Go/s) et le PTX sm_75 ; un autre GPU change les chiffres.`
- **T1** `- La prochaine action : le `__dp4a` (le produit 4×8 bits par instruction) dans le noyau lot,`
- **T2** `698:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T2** `734:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T2** `7022:	dp4a.s32.s32 %r38, %r39, %r40, %r41;`
- **T2** `7039:	dp4a.s32.s32 %r42, %r43, %r44, %r38;`
- **T2** `7056:	dp4a.s32.s32 %r45, %r46, %r47, %r42;`
- **T2** `7073:	dp4a.s32.s32 %r48, %r49, %r50, %r45;`
- **T2** `7090:	dp4a.s32.s32 %r51, %r52, %r53, %r48;`
- **T2** `7107:	dp4a.s32.s32 %r54, %r55, %r56, %r51;`
- **T2** `7124:	dp4a.s32.s32 %r57, %r58, %r59, %r54;`
- **T2** `7141:	dp4a.s32.s32 %r60, %r61, %r62, %r57;`
- **T2** `7312:	dp4a.s32.s32 %r39, %r40, %r41, %r42;`
- **T2** `7329:	dp4a.s32.s32 %r43, %r44, %r45, %r39;`
- **T2** `tête token_embd.weight : 8192 × 896 · lot dp4a (int8)`
- **T2** `B=8   lot int32      0.4 ms · lot dp4a      0.3 ms · ×1.26 · écart 0.0e0`
- **T2** `B=16  lot int32      0.7 ms · lot dp4a      0.5 ms · ×1.31 · écart 0.0e0`
- **T2** `B=32  lot int32      1.2 ms · lot dp4a      0.9 ms · ×1.35 · écart 0.0e0`
- **T2** `B=64  lot int32      2.0 ms · lot dp4a      1.7 ms · ×1.18 · écart 0.0e0`
- **T2** `tête token_embd.weight : 151936 × 896 · lot dp4a (int8)`
- **T2** `B=8   lot int32      6.4 ms · lot dp4a      5.0 ms · ×1.27 · écart 0.0e0`
- **T2** `B=16  lot int32      9.3 ms · lot dp4a      7.9 ms · ×1.19 · écart 0.0e0`
- **T2** `B=32  lot int32     17.9 ms · lot dp4a     14.5 ms · ×1.23 · écart 0.0e0`
- **T2** `B=64  lot int32     34.5 ms · lot dp4a     27.3 ms · ×1.26 · écart 0.0e0`
- **T2** `B=8   série      1.1 ms · lot      0.5 ms · ×2.29 · écart 2.2e-7`
- **T2** `B=16  série      1.9 ms · lot      0.8 ms · ×2.31 · écart 2.1e-7`
- **T2** `B=32  série      3.6 ms · lot      1.6 ms · ×2.32 · écart 1.9e-7`
- **T2** `B=64  série      7.2 ms · lot      2.8 ms · ×2.54 · écart 2.3e-7`
- **T2** `B=8   série     15.7 ms · lot      6.6 ms · ×2.39 · écart 2.1e-7`
- **T2** `B=16  série     28.9 ms · lot      9.9 ms · ×2.92 · écart 2.3e-7`
- **T2** `B=32  série     56.8 ms · lot     18.6 ms · ×3.05 · écart 2.3e-7`
- **T2** `B=64  série    110.0 ms · lot     33.9 ms · ×3.24 · écart 3.1e-7`
- **T2** `B=8   lot int32      0.5 ms · lot dp4a      0.4 ms · ×1.23 · écart 0.0e0`
- **T2** `B=16  lot int32      0.7 ms · lot dp4a      0.8 ms · ×0.92 · écart 0.0e0`
- **T2** `B=32  lot int32      1.1 ms · lot dp4a      1.4 ms · ×0.77 · écart 0.0e0`
- **T2** `B=64  lot int32      2.0 ms · lot dp4a      2.5 ms · ×0.81 · écart 0.0e0`
- **T2** `B=8   lot int32      5.5 ms · lot dp4a      5.6 ms · ×0.98 · écart 0.0e0`
- **T2** `B=16  lot int32      9.3 ms · lot dp4a      7.8 ms · ×1.19 · écart 0.0e0`
- **T2** `B=32  lot int32     16.1 ms · lot dp4a     14.3 ms · ×1.12 · écart 0.0e0`
- **T2** `B=64  lot int32     34.3 ms · lot dp4a     27.5 ms · ×1.25 · écart 0.0e0`
- **T2** `B=16  série      2.0 ms · lot      0.8 ms · ×2.31 · écart 2.1e-7`
- **T2** `B=32  série      3.6 ms · lot      1.7 ms · ×2.16 · écart 1.9e-7`
- **T2** `B=64  série      7.2 ms · lot      3.2 ms · ×2.25 · écart 2.3e-7`
- **T2** `B=8   série     14.9 ms · lot      6.1 ms · ×2.44 · écart 2.1e-7`
- **T2** `B=16  série     27.3 ms · lot      9.5 ms · ×2.86 · écart 2.3e-7`
- **T2** `B=32  série     53.6 ms · lot     16.9 ms · ×3.17 · écart 2.3e-7`
- **T2** `B=64  série     98.1 ms · lot     31.0 ms · ×3.16 · écart 3.1e-7`
- **T2** `698:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T2** `734:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T2** `B=8   lot int32      6.5 ms · lot dp4a      4.9 ms · ×1.32 · écart 0.0e0`
- … (tronqué)

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : execution-creuse-gpu.json gpu-lot.json gpu-scatter-grille.json gpu-scatter.json rapport-gpu-lot.md rapport-gpu-scatter-grille.md rapport-gpu-scatter.md rapport-gpu-scores.md rapport-gpu-tandem.md rapp
- **T1** : 9 diff --git a/drave-core/gpu/drave_gpu.cu b/drave-core/gpu/drave_gpu.cu diff --git a/drave-core/gpu/drave_gpu.ptx b/drave-core/gpu/drave_gpu.ptx diff --git a/drave-core/src/gpu.rs b/drave-core/src/gp

