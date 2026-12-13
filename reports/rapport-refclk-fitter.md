# `0x2840` hors statut documenté ; le refclk est bien routé ; `tx_lanes_stable` diffère

> **Le chiffre.** Trois faits nouveaux :
> 1. **`0x2840` (bits 6/11/13) tombe dans les bits `UNUSED`** (`LEN 12`, soit 4-15) du statut
>    documenté : ce **n'est pas un mot de statut**.
> 2. Le fitter **reconnaît `CLK_QSFP` comme refclk de transceiver** (warning 12283) et le route aux
>    **4 canaux** (`CDR REFCLK mux 4/36`, `divider 1/48`).
> 3. Le **reset** (`rst = ~rst_cnt[19]`) est relâché après **4,19 ms** ; et **`tx_lanes_stable`
>    vaut 0 sur 1-3.1 mais 1 sur 1-3.2**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`refclk-fitter.json`](refclk-fitter.json).

## 1. Ce que cela dit

- Le **chemin du refclk est structurellement présent** et le **reset est relâché** ;
- mais le **TX ne démarre pas** sur 1-3.1 (`tx_lanes_stable = 0`) ;
- la **différence avec 1-3.2** (`tx_lanes_stable = 1`) est le **seul signe logiciel restant**.

## 2. La suite

1. **Re-tester 1-3.2** (stable) avec le design courant ;
2. **Vérifier câble/cage** avec l'aide humaine.
