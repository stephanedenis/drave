# Tuile MLP dense int8 sur Stratix V — M2/M2b bit-exact, M3/M3b synthèse (tuile et bloc post-traité)

> **Verdict.** ✅ **M2, M2b, M3 et M3b passent** : la tuile `mlp_tile` (P=40 voies,
> 8 bancs M20K de 40 bits, 40 DSP 18×18, accumulateur int32) et le bloc `mlp_block`
> (tuile + biais + ReLU + requantification int8 M/S pipeline) calculent le MLP réel
> **bit-exactement**, y compris la **chaîne complète 224→2304→224** ; Quartus 21.1 :
> **1 115 ALM / 40 DSP / 9 M20K** (tuile up), **1 119 / 40 / 66** (tuile down),
> **1 469 ALM / 41 DSP / 10 M20K** (bloc up post-traité) ; cœurs **≈ 224 / 221 / 214 MHz**
> (registre→registre, 5 ns passé), Fmax global **138 / 125 / 136 MHz** (E/S non brochées).
>
> **Date** : 2026-12-19 · **Ligne de roadmap** : **P2 / P0** (candidat P2-lite, suite
> de [rapport-modele-poids-fixe-fpga](rapport-modele-poids-fixe-fpga.md))
> **Chiffre.** M2 : 4 simulations (2 valides + 2 négatives), 0 divergence sur 2 × 80
> comparaisons ; up 227 cycles/passage, down 2 307. M2b : **2 560** comparaisons
> (2 320 sorties int8 up + 240 accumulateurs int32 down), **0 divergence**, contrôle
> négatif **2 divergences** (rc=1), requantification **M=793, S=20** ; erreur bout en
> bout **1,10 %** L2 vs float sur ce vecteur. M3/M3b : 1 115–1 469 ALM, 40–41 DSP,
> 9–66 M20K, cœurs ≈ 214–224 MHz. Extrapolation MLP complet avec bloc post :
> **855 M20K (42,5 %)** si xmem/biais partagés, **982 (48,8 %)** si par bloc,
> **711 (35,3 %)** avec bancs down compactés partagés ; minimum brut 404 (20,1 %) ;
> 38 blocs = 1 558 DSP (98,0 %) et 55 822 ALM (32,3 %).
> **Mesure** : `bash ../FPGA-Stratix-V/tools/run_mlp_tile.sh` et
> `bash ../FPGA-Stratix-V/tools/run_mlp_full.sh` (iverilog 13.0),
> `quartus_sh --flow compile mlp_tile`, `mlp_tile_down`, `mlp_block` (Quartus Prime
> Standard 21.1.1, device 5SGSMD5K1F40C1).
> **Dispositif** : FFN `up/down` du bloc `b0` de `work/n2h/base-propre.drvm` (SHA-256
> `4577eb03…ffe880`, 224→2304→224, convention P0) ; poids int8 par tenseur,
> activations int8 issues des activations `ln2` réelles du bloc `b0`
> (`data/wiki_mix/propre/val.txt`, SHA-256 `fbddef91…22ef5`), échelles statiques ;
> M2b réutilise un bloc de 40 voies sur 58 groupes up puis 6 groupes down ; synthèse
> Quartus sans carte.
> **Contrôle négatif** : M2 `expect_negatif.hex` (acc[0] + 1) → 2 divergences sur 80,
> rc=1 sur les deux couches ; M2b `hidden_attendu_negatif.hex` / `down_expect_negatif.hex`
> (`hidden[0] ±1`, `down_expect[0] +1`) → **2 divergences**, rc=1 ; les passages valides
> sont rc=0.
> **Ce qui pourrait le rendre faux** : la simulation ne fait pas le **stockage
> résident** (poids rechargés par groupe) ni la **réduction multi-tuiles** ;
> l'extrapolation du MLP complet est calculée, pas synthétisée ; le fmax global est
> pénalisé par des E/S non brochées (registre de sortie dans DDIO) ; pas de carte,
> pas d'énergie ; voir § 6.

## 1. La tuile et le bloc : ce qui est calculé

`mlp_tile` calcule `acc[o] = Σ_i W[o,i] · x[i]` pour `P` sorties (multiple de 5) et
`NIN` entrées, en arithmétique entière stricte (int8 × int8 → int32) :

- **poids** : 8 bancs M20K, un mot de **40 bits = 5 poids int8** de 5 voies
  adjacentes pour le même indice `i` ; un banc par groupe de 5 voies ;
- **activation** : un `int8` signé partagé, lu dans une petite mémoire `xmem` ;
- **calcul** : 1 DSP 18×18 par voie (`prod = x · w`), 1 accumulateur **int32** par
  voie ; pipeline lecture RAM → produit → accumulation, **1 entrée/cycle** ;
- **lecture** : `out_addr` → `out_data`, 1 cycle de latence (mux enregistré).

`mlp_block` ajoute le **post-traitement** (5 cycles par voie, REQ → CAP → MUL → ADD →
WRITE) :

```
z = acc * M + B[i]                                  B[i] = round(biais[i]/s_sortie * 2^S)
q = clamp( (z + 2^(S-1)) >>> S , 0, 127 )           arrondi demi-supérieur + ReLU
```

`M` (16 bits signé) et `S` (6 bits) sont capturés au démarrage, `B[i]` est un int32
par voie (40 mots, inféré en 1 M20K), `y_data` est enregistré (1 cycle). Les
accumulateurs bruts restent lisibles après `done` par `acc_addr/acc_data`.
**Hors v0** : réduction multi-tuiles, séquenceur de couches, stockage résident des
64 groupes.

Fichiers (dépôt `FPGA-Stratix-V`) : `rtl/mlp_tile.sv`, `rtl/mlp_block.sv`,
`tb/tb_mlp_tile.sv`, `tb/tb_mlp_full.sv`, `tools/run_mlp_tile.sh`,
`tools/run_mlp_full.sh`, `syn/mlp_tile.{qpf,qsf,sdc}`,
`syn/mlp_tile_down.{qpf,qsf}`, `syn/mlp_block.{qpf,qsf}`, vecteurs
`sim/mlp_tile/{up,down}/`. Générateurs (dépôt Qtrinet) :
`tools/gen_tuile_mlp_fpga.py` et `tools/gen_mlp_complet_fpga.py`.

## 2. M2 — simulation bit-exacte de la tuile (iverilog 13.0)

| couche | NIN | voies | passages | cycles/passage | divergences | contrôle négatif |
|---|---:|---:|---:|---:|---:|---|
| up | 224 | 40 | 2 | **227** | **0** sur 80 | 2 divergences attendues, rc=1 ✅ |
| down | 2 304 | 40 | 2 | **2 307** | **0** sur 80 | 2 divergences attendues, rc=1 ✅ |

Les vecteurs sont **réels** : première tranche de 40 sorties de `up` (poids int8 par
tenseur, entrée `ln2` réelle quantifiée int8) et de `down` (entrée = sortie ReLU de
`up` requantifiée int8, 2 304 valeurs). La référence est le produit int64 CPU, vérifié
dans la plage int32 (`max |acc|` = **29 679** pour up, **84 512** pour down). Le second
passage de chaque test vérifie la remise à zéro des accumulateurs et le redémarrage.

## 2 bis. M2b — chaîne complète 224→2304→224 (bit-exacte)

`tb_mlp_full.sv` instancie un `mlp_block` up (NIN=224, M=793, S=20) et un
`mlp_block` down (NIN=2304, post ignoré : on lit les accumulateurs). La même tuile
de 40 voies est réutilisée sur les **58 groupes up** (2 320 sorties, 16 de padding)
puis les **6 groupes down** (240 accumulateurs, 16 de padding), avec rechargement des
poids et biais par groupe (stockage résident non testé ici) :

| grandeur | valeur |
|---|---:|
| sorties int8 up comparées | 2 320 (2 304 réelles + 16 pad) |
| accumulateurs int32 down comparés | 240 (224 + 16 pad) |
| **comparaisons totales / divergences** | **2 560 / 0** |
| contrôle négatif (hidden[0] ±1, down[0] +1) | 2 divergences, rc=1 ✅ |
| requantification | M=793, S=20, B max absolu = 2 902 951 (< int32) |
| acc max absolu up / down | 92 564 / 84 810 |
| cycles simulés (séquentiel, 1 bloc) | up 24 824 ; down 15 048 |
| erreur bout en bout de ce vecteur vs float | **1,10 %** L2 |

La requantification fixe diffère du `np.round` flottant de la note de faisabilité sur
**9 valeurs sur 2 304** (écart 1), d'où l'erreur bout en bout de 1,10 % (contre 1,26 %
pour l'arrondi flottant). Le déplacement par le RTL et la référence CPU sont
identiques au bit près sur les 2 560 sorties.

## 3. M3 / M3b — synthèse Quartus (Stratix V GS D5, `5SGSMD5K1F40C1`)

| configuration | ALM | registres | DSP 18×18 | M20K | bits mémoire | Fmax cœur (reg→reg) | Fmax global (E/S) | hold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **tuile up** (P=40, NIN=224) | **1 115** | 1 329 | **40** | **9** | 73 472 | **≈ 224,5 MHz** (+0,546 ns) | 138,22 MHz | +0,187 ns |
| **tuile down** (P=40, NIN=2304) | **1 119** | 1 336 | **40** | **66** | 755 712 | **≈ 220,8 MHz** (+0,471 ns) | 124,53 MHz | +0,178 ns |
| **bloc up + post** (P=40, NIN=224) | **1 469** | 1 896 | **41** | **10** | 74 752 | **≈ 214,5 MHz** (+0,337 ns) | 135,76 MHz | +0,128 ns |

- **M20K** : up = 8 bancs de 224×40 (1 M20K chacun) + 1 `xmem` ; down = 8 bancs de
  2304×40 arrondis à 4 096 mots (8 M20K chacun) + 2 `xmem` → 66 ; le bloc ajoute
  `bmem` 40×32 (1 M20K).
- **Surcoût du post-traitement** : **+354 ALM**, +567 registres, **+1 DSP** (multiplieur
  32×16), +1 M20K, cœur 224,5 → 214,5 MHz ; 5 cycles/voie (200 cycles par groupe de
  40 voies). Le premier jet combinatoire (64 bits, zéro pipeline) avait 8,3 ns de
  chemin interne et -3,4 ns de slack : le pipeline en 5 états est ce qui le rend
  utilisable.
- **Timing** : le cœur passe 200 MHz avec marge (+0,34/+0,47/+0,55 ns sur reg→reg ;
  +0,41 ns sur les entrées). Le Fmax global du rapport STA (136–138 MHz) est fixé par
  le chemin **registre de sortie → broche** (DDIO, broches non affectées, délai de
  broche 2,5 ns) : ce n'est pas la limite du datapath.
- **Piège Quartus corrigé** : un tableau mémoire déclaré **dans un bloc `generate`** n'a
  pas été inféré en M20K (première synthèse : 99 989 cellules logiques, 71 680 bits en
  registres, fanout d'horloge 73 943). Le sous-module `mlp_weight_bank` rétablit
  l'inférence : 9 M20K, 2 459 cellules après map, 1 115 ALM au fit.

## 4. Extrapolation au MLP complet (calculée, non synthétisée)

| grandeur | valeur | base |
|---|---:|---|
| blocs pour les deux couches | 58 (up) + 6 (down) = 64 | 2304 et 224 sorties / 40 voies |
| M20K poids, layout mesuré | **848** (464 + 384) | 58×8 + 6×64 |
| M20K xmem / biais si partagés | 3 + 4 | xmem up+down ; 2 560 int32 de biais |
| **total M20K partagé** | **855 / 2 014 = 42,5 %** | 42,5 % < 90 % (1 813 blocs) |
| total M20K si xmem/biais par bloc | **982 / 2 014 = 48,8 %** | 848 + 70 + 64 |
| total avec bancs down compactés (512 mots) et partagé | **711 / 2 014 = 35,3 %** | 704 + 3 + 4 |
| minimum brut des poids | 404 / 2 014 = 20,1 % | 8 257 536 bits / 20 480 |
| 38 blocs `mlp_block` | **1 558 DSP (98,0 %)**, **55 822 ALM (32,3 %)** | 38 × (41 DSP, 1 469 ALM) |
| latence simple (2 passages up + down) | 2 752 cycles → **13,8 µs à 200 MHz** (12,3 µs à 224 MHz) | 2×224 + 2304 |

**Lecture.** Le fit du MLP complet est **plausible avec marge** : ≤ 48,8 % du M20K
(même en gardant xmem et biais par bloc), ~32 % des ALM, 98 % des DSP avec 38 blocs
(un post-traitement partagé unique laisserait 39 tuiles × 40 DSP + 1 = 1 561 DSP et
~25 % des ALM). Il faut partager les bancs de poids et faire deux passages en
couche 1 ; un découpage en 20–30 blocs laisse plus de marge. Le layout mesuré
gaspille la profondeur M20K (224/512 en couche 1 ; Quartus arrondit 2304 à 4 096 en
couche 2) ; le compactage des bancs de la couche 2 ramène le total à 35,3 %. La
latence simple reste dominée par la couche 2 (2 304 cycles, 224 sorties) : répartir
l'entrée sur plusieurs tuiles avec réduction ramènerait vers les ~3–4 µs théoriques,
au prix d'un chemin de réduction à écrire.

## 5. Ce que M2/M2b/M3/M3b établissent (et ce qu'ils n'établissent pas)

**Établi** : l'arithmétique entière bit-exacte sur des poids/activations réels, y
compris **biais + ReLU + requantification int8** sur la chaîne complète 224→2304→224 ;
le mapping 40 bits → 5 voies → 1 DSP par voie ; l'inférence M20K des bancs et du
biais (9/66/10 blocs, pas des registres) ; le fit ALM/DSP/M20K de la tuile et du
bloc post-traité ; un cœur ≥ 200 MHz avec marge ; des contrôles négatifs qui échouent.

**Pas établi** : le **stockage résident** des 64 groupes (la simulation M2b recharge
les poids par groupe) ; la **réduction multi-tuiles** et le séquenceur parallèle ; la
synthèse du MLP complet (64 blocs) ; la latence murale, l'énergie, la carte ; le lien
hôte (toujours PCIe non énuméré dans le rig, NIC 0/2) ; le FFN complet
(`gate/up/SiLU/k-WTA/routeur`) et le modèle natif 11 M.

## 6. Ce qui pourrait rendre cette fiche fausse

| affirmation | ce qui la rendrait fausse | contrôle |
|---|---|---|
| bit-exact sur la chaîne complète | un bug latent hors du premier vecteur ; le MLP est `up/down+ReLU` (convention P0), pas le FFN complet ; le vecteur est unique | M2b sur d'autres vecteurs + FFN complet |
| M2b = stockage résident | la simulation recharge les poids par groupe ; le layout résident et le partage de bancs ne sont pas exercés | synthèse/simulation du séquenceur résident |
| 1 115–1 469 ALM / 40–41 DSP / 9–66 M20K | les mesures sont sur P=40, NIN=224/2304 ; le design complet avec partage de bancs/xmem/biais ajoute mux et contrôle | synthèse d'un étage complet |
| ≈ 214–224 MHz | netlist sans affectation de broches, coin lent 900 mV 85 °C ; le chemin critique est interne | synthèse avec contraintes de broches réelles |
| 855–982 M20K | l'extrapolation suppose 58+6 blocs et 8 M20K/banc down ; le partage réel des bancs peut dupliquer | synthèse du MLP complet |
| 13,8 µs/inférence | ordonnancement simple sans réduction ni partage d'entrée ; la latence réelle dépend du séquenceur | M4/M5 sur carte |
| le FPGA vaut le coup | l'énergie et la comparaison GPU/CPU ne sont pas mesurées ici | M5 |

## 7. Reproductibilité

```bash
cd ../FPGA-Stratix-V
bash tools/run_mlp_tile.sh                 # M2 : tuile up 224 + down 2304 (4 simulations)
bash tools/run_mlp_full.sh                 # M2b : chaîne complète (2 × ~50 s) + négatif
source tools/quartus_env.sh
cd syn
quartus_sh --flow compile mlp_tile          # tuile up (P=40, NIN=224)
quartus_sh --flow compile mlp_tile_down     # tuile down (P=40, NIN=2304)
quartus_sh --flow compile mlp_block         # bloc up + post (biais/ReLU/requantification)
```

Résultats bruts : `reports/tuile-mlp-fpga.json` ; RTL, bancs, vecteurs et projets
Quartus dans `../FPGA-Stratix-V/` ; journaux et rapports Quartus dans
`../FPGA-Stratix-V/work/` (hors dépôt). Suite de
[rapport-modele-poids-fixe-fpga](rapport-modele-poids-fixe-fpga.md) ; contrat de bloc
[blocs-fonctionnels](../docs/theorie/blocs-fonctionnels.md) ; plan
[P2/P0](../docs/implantation/plan-blocs-fpga.md).
