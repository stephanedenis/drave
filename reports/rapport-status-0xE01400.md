# `0x00E01400` décodé : bits 10, 12, 21, 22, 23 (octets `E0 14 00`)

> **Le chiffre.** `0x00E01400` = bits **10, 12, 21, 22, 23** ; octets `[23:16] = 0xE0`, `[15:8] = 0x14`,
> `[7:0] = 0x00`. Les adresses **0**, **6**, **7** du status bus rendent **la même valeur**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-0xE01400.json`](status-0xE01400.json).

## 1. Ce que cela dit

- La valeur **ne dépend pas de l'adresse** : soit un **registre global** du status bus, soit une
  **capture trop tôt** (`readdatavalid` non géré).

## 2. La suite

1. **Exposer `st_val[3]`** (adresse **33 = calibration PDN**).
2. **Vérifier le `readdatavalid`.**
