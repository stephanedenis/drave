# Le basic renvoie le readdata des interfaces natives (DPRIO, 16 bits)

> **Le chiffre.** `sv_xcvr_reconfig_basic.sv` (266 lignes) : `basic_reconfig_readdata` (32 bits par
> interface) reçoit `native_reconfig_readdata` (`native_ifs*16` bits, DPRIO). Le `0x104` est donc la
> **valeur DPRIO/statut** de l'interface 0, sur 16 bits.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`basic-readdata.json`](basic-readdata.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_basic.sv`.

## 1. La hiérarchie

| niveau | largeur |
|---|---|
| `basic_reconfig_readdata` | `basic_ifs*32` |
| `native_reconfig_readdata` | `native_ifs*16` (DPRIO) |
| interface 0 | 16 bits → étendus à 32 |

## 2. Ce que cela dit

- Le **`0x104`** est la **valeur DPRIO/statut** de l'interface 0, sur 16 bits.
- Soit le **statut DPRIO** (bit 8 = lock ?), soit une **donnée par défaut**.
- Le **DPRIO** n'est peut-être **pas prêt** (calibration/refclk).
- **`0x104` identique pour tous les offsets** est cohérent avec un **statut**.

## 3. La suite

1. **Décoder `0x104`** avec le format DPRIO (statut bit 8 ?).
2. **Vérifier la calibration** du PMA.
3. **Tester l'offset `0x258`** (base du canal 1).
