# `0x2840` = bits 6, 11, 13 — la PLL n'est pas verrouillée (bits 2/3 = 0)

> **Le chiffre.** `0x2840` = `0b0010_1000_0100_0000` → **bits 6, 11, 13**. Les masques de statut PMA
> sont `TX_DIGITAL_RESET = 0x1`, `RX_DIGITAL_RESET = 0x2`, **`PLL_LOCKED = 0x4`**, `PLL_LOCKED_FLAG = 0x8`.
> **Aucun bit 2/3** : la PLL **n'est pas verrouillée**, ce qui **confirme `tls = 0`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`0x2840.json`](0x2840.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Le décodage

| bit | valeur |
|---|---|
| 6, 11, 13 | 1 |
| **2 (PLL_LOCKED)** | **0** |
| **3 (PLL_LOCKED_FLAG)** | **0** |

## 2. Ce que cela dit

- **La lecture PMA fonctionne** (vraie valeur, pas 0x104).
- **La PLL reste non verrouillée** (`tls = 0` confirmé).
- Les bits 6/11/13 appartiennent à d'**autres champs** (donnée DPRIO ou statut non documenté
  localement).

## 3. La suite

1. **Chercher les registres DPRIO PMA/PCS** (0x00-0x1F).
2. **Lire `PLL_LOCKED` (bit 2)** sur le bon registre.
