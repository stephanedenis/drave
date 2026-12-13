# Le refclk de QSFP0 existe : `REFCLK2R` sur **R5/R6** (bank GXB_R1)

> **Le chiffre.** Base de broches du **5SGSMD5** : **GXB_R1** a ses propres refclk dédiés —
> **`REFCLK2R` (R5/R6)** et **`REFCLK3R` (N6/N7)** ; **GXB_R2** a **`REFCLK5R` (T7/T6)**. Les broches :
> **QSFP1** = GXB_R2 (J4/K2, refclk T7/T6) ; **QSFP0** = **GXB_R1** (U4/L4, V2/M2, refclk **R5/R6**).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-qsfp0.json`](refclk-qsfp0.json).

## 1. Ce que cela dit

- **QSFP0 a son propre refclk dédié** : `R5/R6` (ou `N6/N7`) ;
- le **fit précédent** a placé les canaux en **R2** (là où est T7/T6) alors que les **broches sont en
  R1** → c'est l'erreur `PMA buffer` ;
- le board ne documente qu'**un** 644 MHz (T7/T6) : reste à savoir si **R5/R6 est câblé** (peut-être
  par l'**IDT8NxQ001**).

## 2. La suite

1. **Rebuild** avec `CLK_QSFP0` sur **R5/R6** et un **second contrôleur de reconfig** ;
2. **Mesurer le verrouillage** de la PLL du second port.
