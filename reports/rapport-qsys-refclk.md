# `PHY_REFCLK = 1` confirmé dans le Qsys (644,53125 MHz)

> **Le chiffre.** `build_qsys.tcl` (ligne 10) : **`set_instance_parameter_value e40 PHY_REFCLK 1`** —
> soit, d'après `fileset.tcl`, le **644,53125 MHz** (40G, `phy_refclk == 1` → `10312.5`). La
> configuration du refclk est **correcte**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`qsys-refclk.json`](qsys-refclk.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- La piste « **mauvaise configuration du refclk** » est **éliminée**.
- La **condition commune** aux deux cartes est **ailleurs** : calibration, alimentation, ou **refclk
  physique** (absent/dégradé).

## 2. La suite

1. **Vérification physique du refclk** (AC-coupling/VCCR).
2. **La calibration.**
3. **Autre carte / design de référence.**
