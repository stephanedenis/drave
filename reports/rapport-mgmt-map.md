# Carte `mgmt_memory_map` : 0-7 = PHY, 32+ = PMA, calibration PDN = 33

> **Le chiffre.** `mgmt_memory_map.sv` : adresses **0-7** pour le **PHY** (dont `PHY_LOOPBACK_SERIAL = 6`,
> `PHY_LOOBPACK_REVERSE_SERIAL = 7`), **32+** pour le **PMA** (dont `ADDR_PMA_RESEERVED = 32`,
> **`ADDR_CALIBRATION_PDN = 33`**).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mgmt-map.json`](mgmt-map.json) ·
> **Source** : `com_design_ex/mgmt_memory_map.sv`.

## 1. La carte

| adresses | domaine |
|---|---|
| 0-7 | **PHY** (loopback 6, reverse 7) |
| 32+ | **PMA** (reserved 32, **calibration PDN 33**) |

## 2. Ce que cela dit

- Les adresses **mgmt** (niveau Nios) sont **0-7** et **32+**.
- **`ADDR_CALIBRATION_PDN = 33`** (`0x21`) — tient sur 5 bits, comme `0x22` (34).
- **Ces adresses ne sont PAS forcément les offsets UIF** : il faut la **correspondance exacte**
  entre l'adresse mgmt et l'offset UIF.

## 3. La suite

1. **Chercher la traduction mgmt → UIF** (fonction de conversion).
2. **Tester `0x21` (33) comme offset.**
