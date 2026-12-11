# La carte des registres 40G est retrouvée ; les lectures MIF rendent 0

> **Le chiffre.** Le package **`mgmt_memory_map.sv`** de l'exemple donne la carte complète des
> registres PHY/PMA/PCS : **loopback série 6** (PHY) et **97** (PMA canal), **PLL locked 34**,
> **signal detect 99**, **lock to data/ref 100-103**, **PCS status 130** (block lock, hi BER, RX data
> ready), reset 64-68 avec les bits TX/RX digital. Deux tentatives de lecture — via le **bus status**
> (préfixe `0x080 + raw`) et via le **`reconfig_mgmt` du contrôleur** — rendent **0** ; le statut
> direct reste `0xA5A50002`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`registers-reconfig.json`](registers-reconfig.json) ·
> **RTL** : `FPGA-Stratix-V/work/e40rg` (hors dépôt).

## 1. La carte (la vraie trouvaille)

| registre | adresse | sens |
|---|---|---|
| loopback série (PHY) | 6 | boucle TX→RX (haut niveau) |
| calibration PDN | 33 | power-down de la calibration |
| **PLL locked** | 34 | verrou de la PLL TX |
| reset ctrl stat | 66 | bits TX/RX digital reset |
| **loopback série (PMA canal)** | **97** | boucle au niveau PMA |
| **RX signal detect** | **99** | le RX voit-il un signal ? |
| lock to data / ref | 100-101 | forcer le CDR |
| is locked to data / ref | 102-103 | le CDR est-il verrouillé ? |
| lane group | 128 | groupement des voies |
| PCS10G count control | 129 | compteurs |
| **PCS10G status** | **130** | bit 0 PCS_STATUS, 1 HI_BER, 2 **BLOCK_LOCK**, 3 TX_FIFO_FULL, 4 RX_FIFO_FULL, 5 RX_SYNC_HEAD_ERROR, 6 RX_SCRAMBLER_ERROR, 7 **RX_DATA_READY** |
| PCS10G count status | 131 | compteurs |

Source : `intelFPGA/21.1/ip/altera/alt_eth_40g_100g/40gbe/example/common/com_design_ex/mgmt_memory_map.sv`.

## 2. Les tentatives de lecture

1. **Via le bus status** : le bridge `alt_e40_pma_sv_bridge` décode `status_addr[15:7] == RECO_ADDR_PREFIX`
   (9'h001) et route `status_addr[6:0]` vers le reconfig. Adresses testées : `0x0E1` (loopback),
   `0x0E3` (signal detect), `0x0A2` (PLL locked), `0x0A1`, `0x0E4`, `0x0E6`, `0x0E7`, `0x0E5`.
   **Toutes rendent 0.**
2. **Via le `reconfig_mgmt` du contrôleur** (`alt_e40_e_reco`) : FSM de lecture MIF sur les adresses
   `0x61`, `0x63`, `0x22`, `0x21`, `0x64`, `0x66`, `0x67`, `0x65`. **Toutes rendent 0.**
3. **Le statut direct** : `0xA5A50002` — le VJTAG fonctionne, les lectures 0 ne sont pas un problème
   de scan.

## 3. Le contrôle négatif

- **Le VJTAG lit bien** : le statut direct `0xA5A50002` (marqueur + `tx_lanes_stable`) prouve que le
  chemin de lecture est bon ; les zéros viennent du reconfig, pas du scan.
- **Deux chemins indépendants** donnent le même zéro : le bus status (le bridge) et le
  `reconfig_mgmt` (le contrôleur) — soit les deux sont mal adressés/protocolés, soit le reconfig du
  PHY n'est pas actif.
- **Le `reconfig_busy`** est à 0 dans le statut direct (bit 4), donc le contrôleur n'est pas occupé.

## 4. Ce qui pourrait le rendre faux

- **Le chemin du bridge** : dans `alt_e40_phy_pma_sv.v`, l'instance low-latency PHY a son
  `reconfig_mgmt_address()` **terminé** — le bridge n'est peut-être pas relié au PHY, et les lectures
  status tombent dans le vide.
- **Le protocole du `reconfig_mgmt`** : le `waitrequest` / `readdata` du contrôleur n'est peut-être
  pas respecté (le FSM lit peut-être trop tôt, ou le contrôleur attend un `readdatavalid`).
- **L'adressage** : le MIF fait 9 bits ; le PCS 128+ dépasse les 7 bits du port — la carte
  « utilisateur » n'est pas la carte « raw ».
- **Le PCS 130 n'a pas été lu** (hors de portée du bridge 7 bits) : c'est pourtant lui qui dirait
  block lock / data ready.

## 5. La suite

1. **Exposer `ridx`/`wrq`/`rst_rc`** dans le VJTAG pour voir où le FSM bloque.
2. **Brancher le bridge sur le contrôleur** (ou lire le MIF 9 bits) pour le PCS 130.
3. **Le loopback 97** : l'écrire, puis relire le statut direct — `lanes_deskewed` doit passer à 1 si
   la PCS est saine.
