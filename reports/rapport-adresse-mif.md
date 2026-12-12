# Carte d'adresses du contrôleur : le MIF est le slot 7 (0x38)

> **Le chiffre.** Dans `alt_xcvr_reconfig_h.sv` : `W_XR_FEATURE_LADDR = 3`, `INDEX_XR_OFFSET = 0`,
> `INDEX_XR_ANALOG = 1`, `INDEX_XR_DIRECT = 4`, **`INDEX_XR_MIF = 7`**, `INDEX_XR_END = 10`. Les bases
> sont les `index << 3` : OFFSET `0x00`, ANALOG `0x08`, DIRECT `0x20`, **MIF `0x38`**. La séquence
> d'accès est donc **0x38** (LCH), **0x3B** (OFFSET), **0x3C** (DATA).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`adresse-mif.json`](adresse-mif.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xcvr_reconfig_h.sv`.

## 1. La carte des slots

| slot | base | usage |
|---|---|---|
| `INDEX_XR_OFFSET` = 0 | `0x00` | offset cancellation |
| `INDEX_XR_ANALOG` = 1 | `0x08` | analog |
| `INDEX_XR_DIRECT` = 4 | `0x20` | accès direct/basic |
| **`INDEX_XR_MIF` = 7** | **`0x38`** | **MIF (UIF)** |

## 2. La séquence MIF

| adresse | registre UIF | action |
|---|---|---|
| **`0x38`** | LCH (0) | écrire le canal logique |
| **`0x3B`** | OFFSET (3) | écrire l'offset |
| **`0x3C`** | DATA (4) | lire la donnée |
| `0x3A` | STATUS (2) | statut/busy |

## 3. Ce que cela explique

- Nos accès `0x61`/`0x63`/`0x22` visaient les slots **10-12** (au-delà de `INDEX_XR_END` = 10) ou des
  adresses hors MIF : **jamais le slot MIF (7)**.
- L'accès MIF correct est **`0x38`-`0x3C`**, avec les 3 bits bas = le registre UIF.

## 4. Ce qui pourrait le rendre faux

- **Le canal logique** (10 bits) et l'offset (12 bits) restent à choisir.
- **Le mode** (`READ_CH_ADD` vs `READ_PHY_CH`) n'est pas encore fixé.
- **Le `done`** doit être attendu (statut `0x3A`).

## 5. La suite

1. **Piloter le FSM** sur `0x38`/`0x3B`/`0x3C` (LCH, OFFSET, DATA).
2. **Lire un registre PMA** (offset PMA connu).
3. **Comparer** avec l'état attendu (PLL locked, signal detect).
