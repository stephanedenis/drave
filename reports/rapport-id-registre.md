# `0x2840 & 0x1F = 0` — ce n'est pas un registre ID

> **Le chiffre.** Les masques du registre ID sont `TX_CHANNEL = 0x1`, `RX_CHANNEL = 0x2`,
> `ATT_CHANNEL = 0x4`, **`PLL_TYPE = 0x18`** (bits 3:4). Or **`0x2840 & 0x1F = 0`** : TX/RX/ATT et
> **PLL type tous à 0**. Ce n'est donc **pas un ID**, ni le **statut PMA** (bits 2/3 = 0).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`id-registre.json`](id-registre.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_h.sv`.

## 1. Le décodage

| champ | bits | valeur dans `0x2840` |
|---|---|---|
| TX_CHANNEL | 0 | 0 |
| RX_CHANNEL | 1 | 0 |
| ATT_CHANNEL | 2 | 0 |
| PLL_TYPE | 3:4 | 0 |

## 2. Ce que cela dit

- `0x2840` est une valeur d'un **autre registre** (donnée DPRIO quelconque ou statut interne),
  **pas un ID** ni le **statut PLL**.

## 3. La suite

1. **Conclure la cartographie** et documenter l'état : le PMA répond mais la **PLL ne verrouille
   pas** (`bits 2/3 = 0`).
