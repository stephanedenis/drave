# Le refclk est correctement câblé et contraint : `clk_ref_clk` = `CLK_QSFP` (644,53125 MHz)

> **Le chiffre.** `ring_top.v` : `clk_ref_clk` = **`CLK_QSFP`** (644,53125 MHz, REFCLK1B2R T7/T6).
> `ring_top.sdc` : `create_clock -name clk_qsfp -period 1.551` — soit **644,53125 MHz** (1,551 ns).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-wiring.json`](refclk-wiring.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Le **câblage** et la **contrainte temporelle** du refclk sont **corrects**.
- Si la PLL ne verrouille pas, c'est le **signal physique** (AC-coupling/niveau) ou la
  **calibration**, **pas** le câblage ni la contrainte.

## 2. La suite

1. **Vérification physique du refclk** (AC-coupling, VCCR, niveau).
2. **La calibration.**
