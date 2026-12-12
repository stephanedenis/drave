# L'offset est transmis : `uif_addr_offset` → `uif_addr` → `ctrl_addr`

> **Le chiffre.** `sv_xcvr_reconfig_mif.sv` ligne 178 : **`.uif_addr(uif_addr_offset)`** (12 bits).
> `sv_xcvr_reconfig_mif_ctrl.sv` lignes 354-368 : **`ctrl_addr <= uif_addr`** quand
> `uif_mif_mode != MIF_STREAM_MODE` et `set_uif_ctrl_req`. L'offset écrit en `0x3B` est donc bien
> transmis au **basic** via `ctrl_addr`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`offset-transmis.json`](offset-transmis.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/`.

## 1. La chaîne

| étape | signal |
|---|---|
| écriture `0x3B` | `user_reconfig_writedata[11:0]` → `uif_addr_offset` |
| mif | `.uif_addr(uif_addr_offset)` |
| mif_ctrl | `ctrl_addr <= uif_addr` (mode manual) |
| basic | `ctrl_addr` → l'offset DPRIO |

## 2. Ce que cela dit

- L'**offset est transmis** : la valeur constante `0x104` pour `0x00`/`0x10`/`0x100` ne vient **pas**
  de l'adresse mais de la **donnée lue** (`ctrl_rdata`).
- Le basic renvoie probablement un **statut** (`0x104` = bits 8 et 2) au lieu de la donnée DPRIO, ou
  le registre physique lu est le même, ou la lecture échoue silencieusement.

## 3. Le contrôle négatif

- **Le chemin est explicite** dans le RTL (les deux fichiers).
- **Le mode manual** (notre correctif) est bien celui qui capture `uif_addr`.
- **L'offset varie** dans notre test (0x00/0x10/0x100) sans changer la valeur.

## 4. La suite

1. **Vérifier `set_uif_ctrl_req`** et la capture de `ctrl_addr`.
2. **Décoder `0x104`** (statut basic ?).
3. **Tester un offset très grand** (`0x258`, base du canal 1).
