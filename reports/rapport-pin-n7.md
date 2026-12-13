# N7 est bondé et utilisable en **single-ended** (le refclk de QSFP0)

> **Le chiffre.** Trois tests sur les refclk de `GXB_R1` :
> - **R6/R5** (`REFCLK2R`, différentiel) : **illégal** en horloge **et** en donnée → **non bondé** ;
> - **N7/N6** (`REFCLK3R`, différentiel) : `N7 (PAD_622)` **ne supporte pas le différentiel** ;
> - **N7 seul** (single-ended, `2.5 V`) : **fit OK** → **N7 est bondé et utilisable**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`pin-n7.json`](pin-n7.json).

## 1. Ce que cela dit

- **N7 est un pin réel** et utilisable en **single-ended** ;
- **N6/N7 en différentiel** est refusé ;
- **R5/R6 n'est pas bondé** ;
- le refclk de **QSFP0** pourrait passer par **N7 single-ended**, **si** l'IP `alt_e40` accepte un
  refclk single-ended (à tester).

## 2. La suite

1. **Tenter le design 2 ports** avec `CLK_QSFP0` sur **N7 single-ended**.
