# Le `native_reconfig_readdata` vient du bundle `reconfig_from_xcvr` (PMA)

> **Le chiffre.** `sv_xcvr_reconfig_basic.sv` (lignes 246-266) : `native_reconfig_readdata` est fourni
> par **`sv_reconfig_bundle_to_basic`**, qui extrait les readdata du bundle **`reconfig_from_xcvr`**
> (368 bits) — donc directement du **PMA/transceiver**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`native-readdata.json`](native-readdata.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_basic.sv`.

## 1. La chaîne

`reconfig_from_xcvr` (368 bits) → `sv_reconfig_bundle_to_basic` → `native_reconfig_readdata` →
`basic_reconfig_readdata` → `master_readdata` → `readdata_for_user` → `ctrl_rdata` → `uif_readdata`.

## 2. Ce que cela dit

- **`0x104` remonte du PMA** : c'est une valeur du transceiver (registre ou statut), pas une
  fabrication du contrôleur.
- Sur 16 bits : **bit 8 + bit 2** — cohérent avec un **statut de verrou/état** ou une **donnée DPRIO
  par défaut**.

## 3. La suite

1. **Comparer `0x104`** au registre PMA documenté (`0x22` ?).
2. **Vérifier la calibration** du PMA.
