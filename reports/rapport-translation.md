# Traduction mgmt → UIF confirmée : `ADDR_XR_MIF_BASE = 0x38`

> **Le chiffre.** `alt_xcvr_reconfig_h.sv` (lignes 50, 179-183) :
> **`ADDR_XR_MIF_BASE = INDEX_XR_MIF << W_XR_FEATURE_LADDR = 7 << 3 = 0x38`**, puis
> **LCH `0x38`**, **PCH `0x39`**, **STATUS `0x3A`**, **OFFSET `0x3B`**, **DATA `0x3C`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`translation.json`](translation.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xcvr_reconfig_h.sv`.

## 1. La traduction

| adresse MIF | valeur |
|---|---|
| LCH | `0x38` |
| PCH | `0x39` |
| STATUS | `0x3A` |
| OFFSET | `0x3B` |
| DATA | `0x3C` |

## 2. Ce que cela dit

- Les adresses **mgmt** du MIF (`LOCAL_ADDR_XR_MIF_*`) sont **exactement** les adresses
  **`0x38`-`0x3C`** de l'UIF : la **traduction est directe**.
- Les adresses **0-7** et **32+** du `mgmt_memory_map` (PHY/PMA) sont un **autre espace** (Nios),
  **pas l'UIF** : mon FSM utilise déjà le **bon espace** `0x38`-`0x3C`.
- La **calibration PDN (33)** n'est pas accessible par cette voie.

## 3. La suite

La traduction étant directe, le problème restant est la **valeur `0x2840`** (statut global) et la
**calibration du PMA**.
