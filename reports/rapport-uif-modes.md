# `uif_mif_mode` : 00 auto-stream, 01 manual, 1x raw — notre correctif = 01 (bon mode)

> **Le chiffre.** `sv_xcvr_reconfig_mif_ctrl.sv` (ligne 40) : `uif_mif_mode` **`00b` = Auto-stream**
> (`MIF_STREAM_MODE`), **`01b` = manual reconfig** (accès registre réel), **`1xb` = Raw access**.
> Notre correctif `GO 0x3A = 0x6` → `uif_ctrl = 1` → **`01b` = manual** : c'est le **bon mode**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-modes.json`](uif-modes.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_mif_ctrl.sv`.

## 1. Les modes

| `uif_mif_mode` | sens |
|---|---|
| `00b` | **Auto-stream** (lit le stream) |
| **`01b`** | **manual reconfig** (accès registre) |
| `1xb` | Raw access |

## 2. Ce que cela confirme

- **Avant** (`0x2` → `uif_ctrl = 0`) : mode **auto-stream** → lecture du **stream** (0).
- **Après** (`0x6` → `uif_ctrl = 1`) : mode **manual** → lecture des **registres** (`ctrl_rdata`) —
  c'est bien le mode correct.
- La chaîne : `uif_go`/`uif_mode`/`uif_mif_mode` → `mif_ctrl` (`ctrl_go`/`ctrl_opcode`/`ctrl_addr`/
  `ctrl_wdata`) → basic (mutex/LCH/status/offset/data) → `ctrl_rdata`.

## 3. Ce qui reste

- La valeur **`0x104`** est identique pour tous les offsets : le problème restant est
  l'**acheminement de l'offset** (`ctrl_addr`) ou la **valeur lue**.

## 4. La suite

1. **Vérifier `ctrl_addr`** (offset 12 bits) dans `mif_ctrl` → basic.
2. **Décoder `0x104`**.
