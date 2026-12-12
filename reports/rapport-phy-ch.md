# Le PCH (`0x39`) = `READ_PHY_CH` renvoie le mapping `{pif, pch}`, pas la donnée PMA

> **Le chiffre.** `alt_xreconf_uif.sv` (lignes 160-167) : la lecture du **PCH** (`0x39`) arme
> `uif_go` et `uif_mode = READ_PHY_CH` (opcode 2) ; la valeur rendue est `uif_phreaddata`.
> `alt_xreconf_basic_acq.sv` : `ph_readdata = master_readdata`, et le basic renvoie
> **`{pif_number, pch_number}`** pour `PHYSICAL_CHANNEL`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`phy-ch.json`](phy-ch.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv` + `alt_xreconf_basic_acq.sv`.

## 1. Ce que fait le PCH

- Il **lit le mapping physique** du canal (`pif`/`pch`), pas un registre PMA.
- Pour **lire un registre PMA**, il faut le mode **`READ_CH_ADD` (0)** avec l'**offset**, puis lire
  **DATA**.

## 2. Ce que cela dit

- Le PCH ne peut **pas** nous donner l'état du PMA : il ne sert qu'à **vérifier le canal**.
- Le mode `READ_CH_ADD` passe par le basic qui peut renvoyer **`0x104`** (le `uif_ctrl`).
- Le statut de l'UIF (`uif_ctrl_rd`) **pollue le STATUS** ; l'opération DPRIO peut échouer
  silencieusement.

## 3. La suite

1. **Vérifier `RECONFIG_USER_CTRL_WIDTH`**.
2. **Tenter une lecture DATA** en vérifiant le **bit busy** (bit 6) avant capture.
