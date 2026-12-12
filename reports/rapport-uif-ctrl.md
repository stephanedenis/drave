# DÉBLOCAGE : `uif_ctrl = 1` (GO `0x3A=0x6`) — les registres PMA répondent `0x104`

> **Le chiffre.** La cause racine est dans `sv_xcvr_reconfig_mif_ctrl.sv` : **`MIF_STREAM_MODE = 2'b00`**,
> et `uif_mif_mode` = `uif_ctrl` (écrit par `writedata[3:2]` lors du STATUS `0x3A`). Notre GO `0x2`
> laissait `uif_ctrl = 0` = **mode stream** → `uif_rdata` lisait `mif_base_addr`/`mif_err_reg` au lieu
> de `ctrl_rdata` → **0**. Avec **`0x3A = 0x6`** (`uif_ctrl = 1`), les lectures rendent **`0x104`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-ctrl.json`](uif-ctrl.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_mif_ctrl.sv` + test 1-3.1.

## 1. La cause racine

| élément | valeur |
|---|---|
| `MIF_STREAM_MODE` | **`2'b00`** |
| `uif_mif_mode` | = `uif_ctrl` (2 bits, `writedata[3:2]`) |
| notre GO | `0x3A = 0x2` → `uif_ctrl = 0` = **mode stream** |
| conséquence | `uif_rdata <= mif_base_addr`/`mif_err_reg` → **0** |

## 2. Le correctif et la mesure

| lecture | avant (`0x2`) | après (`0x6`) |
|---|---|---|
| `0x22` | `0x00000000` | **`0x00000104`** |
| `0x61` | `0x00000000` | **`0x00000104`** |
| `0x63` | `0x00000000` | **`0x00000104`** |

**Le PMA répond enfin.**

## 3. Le contrôle négatif

- **Le même design, seule la valeur du GO change** : `0x2` → 0, `0x6` → `0x104`. La cause est bien
  `uif_ctrl`.
- **Le statut IP reste `0xA5A50004`** : le PMA ne verrouille toujours pas, mais on peut enfin le lire.
- **Le build passe** dans les deux cas.

## 4. Ce qui pourrait le rendre faux

- **Les trois registres rendent la même valeur `0x104`** : l'offset n'est peut-être pas transmis —
  à vérifier avec deux offsets distincts.
- **`0x104`** = bits 8 et 2 : signification à décoder.
- **Le 4e registre** (`0x64`) n'est pas exposé.

## 5. La suite

1. **Vérifier que l'offset change la valeur** (deux offsets très différents).
2. **Décoder `0x104`**.
3. **Lire PLL locked / signal detect** et comparer à `tls=0`.
