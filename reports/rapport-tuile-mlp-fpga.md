# Tuile MLP dense int8 sur Stratix V — M2 bit-exact, M3 synthèse (ALM, DSP, M20K, fmax)

> **Verdict.** ✅ **M2 et M3 passent** : la tuile `mlp_tile` (P=40 voies, 8 bancs
> M20K de 40 bits, 40 DSP 18×18, accumulateur int32) calcule les deux couches du MLP
> réel **bit-exactement** contre la référence int32 CPU (up 224 entrées, down 2304
> entrées, 2 passages, 0 divergence ; contrôle négatif en échec attendu) et **tient
> dans Quartus 21.1** : **1 115 ALM**, **40 DSP**, **9 M20K** (up) ; **1 119 ALM**,
> **40 DSP**, **66 M20K** (down) ; cœur **≈ 224 / 221 MHz** (registre→registre,
> 5 ns passé), Fmax global **138 / 125 MHz** avec E/S non brochées.
>
> **Date** : 2026-12-19 · **Ligne de roadmap** : **P2 / P0** (candidat P2-lite, suite
> de [rapport-modele-poids-fixe-fpga](rapport-modele-poids-fixe-fpga.md))
> **Chiffre.** 2 couches, 4 simulations (2 valides + 2 négatives), 0 divergence sur
> 2 × 80 comparaisons ; up : 227 cycles/passage, down : 2 307 cycles/passage ;
> 9 M20K (up), 66 M20K (down), 40 DSP, 1 115–1 119 ALM ; extrapolation MLP complet :
> **851 M20K (42,3 %)** au layout mesuré, **707 M20K (35,1 %)** avec bancs de 512 mots,
> minimum brut 404 M20K (20,1 %) ; 39 tuiles = 1 560 DSP (98,1 %) et 43 641 ALM (25,3 %).
> **Mesure** : `bash ../FPGA-Stratix-V/tools/run_mlp_tile.sh` (iverilog 13.0),
> `quartus_sh --flow compile mlp_tile` et `mlp_tile_down` (Quartus Prime Standard
> 21.1.1, device 5SGSMD5K1F40C1).
> **Dispositif** : FFN `up/down` du bloc `b0` de `work/n2h/base-propre.drvm` (SHA-256
> `4577eb03…ffe880`, 224→2304→224, convention P0) ; poids int8 par tenseur,
> activations int8 issues des activations `ln2` réelles du bloc `b0`
> (`data/wiki_mix/propre/val.txt`, SHA-256 `fbddef91…22ef5`), échelles statiques ;
> première tranche de 40 sorties ; simulateur iverilog ; synthèse Quartus sans carte.
> **Contrôle négatif** : `expect_negatif.hex` (acc[0] + 1) → **2 divergences** sur 80
> comparaisons, code retour 1 sur les deux couches ; le passage valide est code 0.
> **Ce qui pourrait le rendre faux** : la tuile v0 ne fait ni biais, ni ReLU, ni
> requantification, ni réduction multi-tuiles ; l'extrapolation du MLP complet est
> calculée, pas synthétisée ; le fmax global est pénalisé par des E/S non brochées
> (registre de sortie dans DDIO) ; pas de carte, pas d'énergie ; voir § 6.

## 1. La tuile : ce qui est calculé

`mlp_tile` calcule `acc[o] = Σ_i W[o,i] · x[i]` pour `P` sorties (multiple de 5) et
`NIN` entrées, en arithmétique entière stricte (int8 × int8 → int32) :

- **poids** : 8 bancs M20K, un mot de **40 bits = 5 poids int8** de 5 voies
  adjacentes pour le même indice `i` ; un banc par groupe de 5 voies ;
- **activation** : un `int8` signé partagé, lu dans une petite mémoire `xmem` ;
- **calcul** : 1 DSP 18×18 par voie (`prod = x · w`), 1 accumulateur **int32** par
  voie ; pipeline lecture RAM → produit → accumulation, **1 entrée/cycle** ;
- **contrôle** : `start`, `busy`, `done`, chargement des poids/activations (`w_*`,
  `x_*`), lecture d'un accumulateur (`out_addr` → `out_data`, 1 cycle de latence) ;
- **hors v0** : biais, ReLU, requantification, réduction multi-tuiles, séquenceur de
  couches. La tuile est le bloc de calcul pur ; le reste se fait en aval.

Fichiers (dépôt `FPGA-Stratix-V`) : `rtl/mlp_tile.sv`, `tb/tb_mlp_tile.sv`,
`tools/run_mlp_tile.sh`, `syn/mlp_tile.{qpf,qsf,sdc}`,
`syn/mlp_tile_down.{qpf,qsf}`, vecteurs `sim/mlp_tile/{up,down}/`.
Générateur (dépôt Qtrinet) : `tools/gen_tuile_mlp_fpga.py`.

## 2. M2 — simulation bit-exacte (iverilog 13.0)

| couche | NIN | voies | passages | cycles/passage | divergences | contrôle négatif |
|---|---:|---:|---:|---:|---:|---|
| up | 224 | 40 | 2 | **227** | **0** sur 80 | 2 divergences attendues, rc=1 ✅ |
| down | 2 304 | 40 | 2 | **2 307** | **0** sur 80 | 2 divergences attendues, rc=1 ✅ |

Les vecteurs sont **réels** : première tranche de 40 sorties de `up` (poids int8 par
tenseur, entrée `ln2` réelle quantifiée int8) et de `down` (entrée = sortie ReLU de
`up` requantifiée int8, 2 304 valeurs). La référence est le produit int64 CPU, vérifié
dans la plage int32 (`max |acc|` = **29 679** pour up, **84 512** pour down). Le second
passage de chaque test vérifie la remise à zéro des accumulateurs et le redémarrage.
Le contrôle négatif décale `acc[0]` de +1 dans le fichier attendu : le banc doit et
doit échouer (détecté aux deux passages).

## 3. M3 — synthèse Quartus (Stratix V GS D5, `5SGSMD5K1F40C1`)

| configuration | ALM | registres | DSP 18×18 | M20K | bits mémoire | Fmax cœur (reg→reg) | Fmax global (E/S) | hold |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **up** (P=40, NIN=224) | **1 115** / 172 600 | 1 329 | **40** / 1 590 | **9** / 2 014 | 73 472 | **≈ 224,5 MHz** (slack +0,546 ns à 5 ns) | 138,22 MHz | +0,187 ns |
| **down** (P=40, NIN=2304) | **1 119** / 172 600 | 1 336 | **40** / 1 590 | **66** / 2 014 | 755 712 | **≈ 220,8 MHz** (slack +0,471 ns à 5 ns) | 124,53 MHz | +0,178 ns |

- **M20K** : up = 8 bancs de 224×40 (1 M20K chacun) + 1 `xmem` ; down = 8 bancs de
  2304×40 que Quartus arrondit à 4 096 mots (8 M20K chacun) + 2 `xmem` → 66.
- **DSP** : 40 blocs, un par voie (640 registres packés dans les DSP).
- **Timing** : le cœur passe 200 MHz avec marge (+0,55/+0,47 ns sur reg→reg ; +0,48 ns
  sur les entrées). Le Fmax global du rapport STA (138/125 MHz) est fixé par le chemin
  **registre de sortie → broche** (registre packé dans un DDIO, broches non affectées,
  délai de broche 2,5 ns) : ce n'est pas la limite du datapath ; le cœur registre→registre
  est à ≈ 224/221 MHz.
- **Budget** : le fit complet compile en ~3,5 min (licence Quartus d'évaluation valable
  jusqu'au 2026-12-24).
- **Piège Quartus corrigé** : un tableau mémoire déclaré **dans un bloc `generate`** n'a
  pas été inféré en M20K (première synthèse : **99 989 cellules logiques**, 71 680 bits
  en registres, fanout d'horloge 73 943). Le déplacement des bancs dans le sous-module
  `mlp_weight_bank` rétablit l'inférence : **9 M20K**, 2 459 cellules après map,
  1 115 ALM au fit. C'est le contrôle qui rend le chiffre de ressource crédible.

## 4. Extrapolation au MLP complet (calculée, non synthétisée)

| grandeur | valeur | base |
|---|---:|---|
| tuiles pour les deux couches | 58 (up) + 6 (down) = 64 | 2304 et 224 sorties / 40 voies |
| M20K poids, layout mesuré | **848** (464 + 384) | 58×8 + 6×64 |
| M20K activations partagées | 3 (1 + 2) | xmem up + down |
| **total M20K layout mesuré** | **851 / 2 014 = 42,3 %** | marge sous 90 % (1 813 blocs) |
| total M20K avec bancs down compactés à 512 mots | **707 / 2 014 = 35,1 %** | 48 bancs × 5 M20K au lieu de 8 |
| minimum brut des poids | 404 / 2 014 = 20,1 % | 8 257 536 bits / 20 480 |
| 39 tuiles (1 560 DSP, 98,1 %) | **43 641 ALM = 25,3 %** | 39 × 1 119 ALM |
| latence simple (2 passages up + down) | 2 752 cycles → **13,8 µs à 200 MHz** (12,3 µs à 224 MHz) | 2×224 + 2304 |

**Lecture.** Le fit du MLP complet est **plausible avec marge** : ≤ 42,3 % du M20K,
~25 % des ALM, 98 % des DSP si l'on instancie 39 tuiles (il faut alors partager les
bancs de poids et le `xmem` entre tuiles et faire deux passages en couche 1 ; le
découpage en 1 560 DSP est serré, on peut descendre à 20–30 tuiles pour respirer).
Le layout mesuré gaspille la profondeur M20K (224/512 en couche 1 ; Quartus arrondit
2304 à 4 096 en couche 2) ; le compactage manuel des bancs de la couche 2 ramène le
total à 35,1 %, et le minimum théorique est 20,1 %. La latence simple reste dominée par
la couche 2 (2 304 cycles, 224 sorties) : répartir l'entrée sur plusieurs tuiles avec
réduction ramènerait vers les ~3–4 µs théoriques de la note de faisabilité, au prix
d'un chemin de réduction à écrire.

## 5. Ce que M2/M3 établissent (et ce qu'ils n'établissent pas)

**Établi** : l'arithmétique entière bit-exacte sur des poids/activations réels ; le
mapping 40 bits → 5 voies → 1 DSP par voie ; l'inférence M20K des bancs (9/66 blocs,
pas des registres) ; le fit ALM/DSP/M20K d'une tuile ; un cœur ≥ 200 MHz avec
marge ; un contrôle négatif qui échoue.

**Pas établi** : le MLP complet en RTL (pas de synthèse des 64 tuiles) ; la latence
murale, l'énergie, la carte ; le lien hôte (toujours PCIe non énuméré dans le rig,
NIC 0/2) ; les biais/ReLU/requantification et la réduction multi-tuiles ; le FFN
complet (`gate/up/SiLU/k-WTA/routeur`) et le modèle natif 11 M.

## 6. Ce qui pourrait rendre cette fiche fausse

| affirmation | ce qui la rendrait fausse | contrôle |
|---|---|---|
| bit-exact sur les 2 couches | un bug latent hors des 40 premières sorties / du premier vecteur ; le MLP est `up/down+ReLU` (convention P0), pas le FFN complet | M2 sur d'autres tranches/vecteurs + FFN complet |
| 1 115 ALM / 40 DSP / 9 M20K | les paramètres par défaut sont `P=40, NIN=224` ; le design complet avec partage de bancs/xmem a plus de mux et de contrôle | synthèse d'un étage complet |
| ≈ 224/221 MHz | mesure sur un netlist sans affectation de broches, coin lent 900 mV 85 °C ; le chemin critique est interne | synthèse avec contraintes de broches réelles |
| 851 M20K (42,3 %) | l'extrapolation suppose 58+6 tuiles et 8 M20K/banc down ; le partage réel des bancs peut ajouter des mux ou dupliquer | synthèse du MLP complet |
| 13,8 µs/inférence | ordonnancement simple sans réduction ni partage d'entrée ; la latence réelle dépend du séquenceur | M4/M5 sur carte |
| le FPGA vaut le coup | l'énergie et la comparaison GPU/CPU ne sont pas mesurées ici | M5 |

## 7. Reproductibilité

```bash
cd ../FPGA-Stratix-V
bash tools/run_mlp_tile.sh                 # génère les vecteurs, 4 simulations, vérifie
source tools/quartus_env.sh
cd syn
quartus_sh --flow compile mlp_tile          # up (P=40, NIN=224)
quartus_sh --flow compile mlp_tile_down     # down (P=40, NIN=2304)
```

Résultats bruts : `reports/tuile-mlp-fpga.json` ; RTL, banc, vecteurs et projets
Quartus dans `../FPGA-Stratix-V/` ; journaux et rapports Quartus dans
`../FPGA-Stratix-V/work/` (hors dépôt). Suite de
[rapport-modele-poids-fixe-fpga](rapport-modele-poids-fixe-fpga.md) ; contrat de bloc
[blocs-fonctionnels](../docs/theorie/blocs-fonctionnels.md) ; plan
[P2/P0](../docs/implantation/plan-blocs-fpga.md).
