# Carte du basic : mutex, LCH, PCH, status/control, offset, data

> **Le chiffre.** `alt_xreconf_basic_acq.sv` documente la carte du **basic** : registre **0** = mutex,
> **1** = `logical_ch_addr` (10 bits), **2** = `physical_chnl_map`, **3** = **status/control**
> (bit 0 busy, bit 1 read, bit 2 write, bit 3 absolute addressing), **4** = **`DPRIO addr_offset`**,
> **5** = **`DPRIO data`**. Les opcodes : `READ_CH_ADD`, `WRITE_CH_ADD`, `READ_PHY_CH`,
> `WRITE_INTERNAL_REGISTER`, `READ_INTERNAL_ROM_TABLE`, `READ_PHY_ADD`, `WRITE_PHY_ADD`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`basic-map.json`](basic-map.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. La carte

| registre | usage |
|---|---|
| 0 | mutex |
| 1 | canal logique (10 bits) |
| 2 | physical_chnl_map |
| **3** | **status/control** (busy/read/write/absolute) |
| **4** | **offset DPRIO** |
| **5** | **donnée DPRIO** |

## 2. Ce que cela ajoute

- Le **basic** a sa **propre séquence** : mutex → LCH → status/control → offset → data.
- La **valeur constante `0x104`** pour tous les offsets suggère que la lecture ne renvoie pas la
  **donnée DPRIO** mais un **statut du basic** — ou que l'offset n'atteint pas le registre 4.

## 3. La suite

1. **Vérifier l'écriture de l'offset** (registre 4) dans la séquence.
2. **Utiliser `READ_PHY_CH`** (opcode 2).
3. **Décoder `0x104`** (bits 8 et 2).
