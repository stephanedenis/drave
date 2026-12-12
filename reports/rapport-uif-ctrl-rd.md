# Le STATUS renvoie `uif_ctrl_rd` — le `0x104` reflète notre propre contrôle, pas le PMA

> **Le chiffre.** `alt_xreconf_uif.sv` (ligne 216) : la lecture STATUS rend
> `{{22{1'b0}}, status_reg, {4{1'b0}}, uif_ctrl_rd, {2{1'b0}}}`. `status_reg` = bits 7:6
> (`{int_status_error, uif_busy}`), **`uif_ctrl_rd` = bits 1:0** (= `uif_ctrl`, écrit par
> `writedata[3:2]`). Notre GO `0x3A = 0x6` → `writedata[3:2] = 1` → **`uif_ctrl = 1`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-ctrl-rd.json`](uif-ctrl-rd.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. La formule

| champ | bits |
|---|---|
| `status_reg` | 7:6 (`int_status_error`, `uif_busy`) |
| `uif_ctrl_rd` | **1:0** → **notre `0x6` y met 1** |

## 2. Ce que cela dit

- **`0x104` n'est PAS la lecture du registre PMA** : c'est le **reflet du registre de
  contrôle/statut de l'UIF** (`uif_ctrl`), auquel **notre GO `0x6` contribue**.
- La lecture DATA renvoie **le même mot** car l'opération **n'a pas produit de donnée**.
- Il faut **distinguer le mot de statut de l'UIF** du **registre DPRIO**.

## 3. Les réserves

- Le **décalage exact** de `uif_ctrl_rd` (bits 1:0) ne colle pas au bit 2 : il faut vérifier
  `RECONFIG_USER_CTRL_WIDTH`.
- Les **deux lectures** (STATUS et DATA) passent par `uif_rdata`.

## 4. La suite

1. **Vérifier `RECONFIG_USER_CTRL_WIDTH`** et la formule exacte.
2. **Lire un registre PMA en mode PHYS** (`READ_PHY_CH`) pour éviter le statut de l'UIF.
