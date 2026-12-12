# L'UIF est piloté par `reconfig_mgmt_address[2:0]` — le `reconfig_mif_*` est le stream

> **Le chiffre.** Dans `alt_xcvr_reconfig.sv` (lignes 720-762, `generate if(enable_mif == 1)`), l'UIF
> est connecté à **`reconfig_mgmt_address[2:0]`** (canal/offset/statut/data), avec
> `reconfig_mgmt_write & r_decode[arb_mif]` et `reconfig_mgmt_read & r_decode[arb_mif]`. Le
> **`reconfig_mif_*`** du top est connecté au **`mif_stream_*`** (le stockage du flux), et le
> `mif_base_*` au **basic**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-interne.json`](mif-interne.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xcvr_reconfig.sv`.

## 1. Les connexions internes

| port interne | connecté à |
|---|---|
| `mif_reconfig_address` | **`reconfig_mgmt_address[2:0]`** |
| `mif_reconfig_write` | `reconfig_mgmt_write & r_decode[arb_mif]` |
| `mif_reconfig_read` | `reconfig_mgmt_read & r_decode[arb_mif]` |
| `mif_reconfig_readdata` | `blk2mgmt_readdata[arb_mif]` |
| `mif_stream_*` | **`reconfig_mif_*`** (le stream du top) |
| `mif_base_*` | le basic |

## 2. Ce que cela change

- L'**UIF** (LCH/PCH/STATUS/OFFSET/DATA) se pilote par les **3 bits bas de `reconfig_mgmt_address`**,
  avec le slot d'arbitre **`arb_mif`** (les bits hauts de l'adresse 7 bits).
- Le **`reconfig_mif_*`** du top est le **stream** (le stockage du flux de configuration) — nos lectures
  MIF lisaient donc le **stockage**, qui rend 0 sans flux initialisé.
- L'**accès registre** est le **`reconfig_mgmt`** — un chemin que nous n'avons jamais utilisé pour la
  MIF (nos accès `reconfig_mgmt` 0x61/0x63/0x22 visaient d'autres slots).

## 3. Le contrôle négatif

- **Les connexions sont explicites** dans le `generate if(enable_mif == 1)` : l'UIF est bien sur
  `reconfig_mgmt_address[2:0]`.
- **Le `reconfig_mif_*` = `mif_stream_*`** : ce n'est pas l'accès registre.
- **Les deux chemins** (UIF via `reconfig_mgmt`, stream via `reconfig_mif`) expliquent les 0 observés.

## 4. Ce qui pourrait le rendre faux

- **`width_awa`** et `r_decode[arb_mif]` : la valeur exacte du slot MIF dans l'adresse 7 bits reste à
  extraire.
- **Le mode** (READ_CH_ADD vs READ_PHY_CH) n'est pas encore choisi.
- **Le canal logique** (10 bits) doit être écrit avant l'offset.

## 5. La suite

1. **Extraire `width_awa`** et la valeur de `arb_mif` (l'indice du slot MIF).
2. **Piloter le FSM** sur `reconfig_mgmt` : écrire LCH, OFFSET, lire DATA.
3. **Tester** la lecture d'un registre PMA connu.
