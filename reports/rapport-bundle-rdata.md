# Le bundle confirme : `native_reconfig_readdata` = `reconfig_from_xcvr[16 bits]`

> **Le chiffre.** `sv_reconfig_bundle_to_basic.sv` (lignes 84-87) :
> `native_reconfig_readdata[pi*16 +: 16] = reconfig_from_xcvr[pi*w_bundle_from_xcvr +: 16]` — le
> readdata natif de chaque interface (**16 bits**) est **directement extrait** du bundle
> `reconfig_from_xcvr`. **Rien n'est fabriqué.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`bundle-rdata.json`](bundle-rdata.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_reconfig_bundle_to_basic.sv`.

## 1. Le mapping

| signal | source |
|---|---|
| `native_reconfig_readdata[pi*16 +: 16]` | `reconfig_from_xcvr[pi*w +: 16]` |
| `pif_testbus` | `reconfig_from_xcvr[pi*w+16 +: 24]` |

## 2. Ce que cela dit

- **`reco_rdata` = 16 bits venant du PMA/transceiver** ; si `0x104` revient, c'est que le **PMA
  renvoie `0x0104`** sur son port reconfig readdata.
- Le problème est donc **côté PMA** : registre cible, calibration/refclk, ou bus
  `reconfig_from_xcvr` mal connecté.

## 3. La suite

1. **Vérifier le registre cible du PMA** (offset 5 bits).
2. **L'état de calibration.**
3. **Ou utiliser l'accès direct** (`0x20`).
