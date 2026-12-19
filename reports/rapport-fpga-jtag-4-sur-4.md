# 4/4 JTAG, 4 cartes reprogrammées, 8 cages avec module — le lien NIC reste à 0/2

> **Le chiffre.** Avec le **nouveau hub USB** (Genesys Logic `05e3:0610`, bus `1-3`) et **4 câbles
> neufs**, les **4/4 liaisons JTAG** sont présentes (`1-3.1`…`1-3.4`, 4 FT232H `0403:6014`). Les
> **4/4 cartes** se programment avec le design courant (`ring_top.svf`, md5 `3912e270…`, 20
> commandes, 0 erreur, 43 s chacune) et lisent **`0xA5A501E6`** (`tx_lanes_stable = 1`,
> `local_fault = 1`, `lanes_deskewed = 0`). **`1-3.1` retombe** seule à `0xA5A501E0`
> (`tx_stable = 0`) après ~10 min, puis repasse à `0xA5A501E6` après reprogrammation. Les
> **8/8 cages** portent un module (`0x0D` en I2C, les deux cages des 4 cartes). Le lien NIC reste
> **0/2** (`carrier 0`, `Link detected: no`, `phys_state Disabled`) ; l'OMA du NIC **fluctue**
> (2/4 → 3/4 → 4/4) et vaut **4/4 sur les deux ports** à 12 h 38.
>
> **Ligne de roadmap** : A5.4 · **Date** : 2026-12-19 · **JSON** : [`fpga-jtag-4-sur-4.json`](fpga-jtag-4-sur-4.json).

## 1. Le dispositif

- **Rig** : `ssh rig` (`10.42.0.21`), redémarré vers 12 h 07 EST (`uptime` 8 min à 12 h 16).
- **USB** : nouveau hub Genesys Logic `05e3:0610` sur le bus `1-3`, ports `1-3.1` à `1-3.4` ;
  4 FT232H `0403:6014` (Devices 004–007), stables pendant la session.
- **Programmation** : `ring_top.svf` local (53 874 157 o, md5
  `3912e2703591b9a25a895db5eaf737ab`) copié sur le rig (`/tmp/p1_l4.svf`, md5 identique) ;
  OpenOCD 0.12, 6 MHz, 4 cartes en séquence, 20 commandes SVF par carte, 0 erreur.
- **VJTAG corrigé** : le hub SLD déclare **2 nœuds** (`0x08106E05`, 2 nœuds, `m+n = 5` →
  **USER1 DR = 7 bits** = `(adresse << 5) | VIR`, nœud adresse 1 = `0x20 | VIR`). Les VIR 1, 2, 3
  rendent respectivement le **statut**, `q0_data` et `q1_data` (I2C des cages QSFP0/QSFP1).
  Le scan 5 bits des mesures précédentes lisait le statut par alignement fortuit et ne pouvait
  pas lire les données.

## 2. Les mesures

**Statuts** (lecture 7 bits, 2 lectures par VIR, puis 3 lectures répétées) :

| carte | après programmation | à ~12 h 33 | après reprogrammation (12 h 36) |
|---|---|---|---|
| **1-3.1** | `0xA5A501E6` | **`0xA5A501E0`** (`tx_stable = 0`, `lf = 0`) | **`0xA5A501E6`** (stable) |
| **1-3.2** | `0xA5A501E6` | `0xA5A501E6` | `0xA5A501E6` |
| **1-3.3** | `0xA5A501E6` | `0xA5A501E6` | `0xA5A501E6` |
| **1-3.4** | `0xA5A501E6` | `0xA5A501E6` | `0xA5A501E6` |

Avant programmation, les quatre cartes lisaient **`0xFFFFFFFF`** (design non chargé) : la valeur
n'apparaît qu'après programmation.

**I2C des cages** (4 octets à l'offset `0x00` : ID `0x0D` = QSFP28/QSFP+, puis octets d'état) :

| carte | `q0_data` (QSFP0) | `q1_data` (QSFP1) |
|---|---|---|
| **1-3.1** | `0x0D0000F0` | `0x0D000600` |
| **1-3.2** | `0x0D000600` | `0x0D000600` |
| **1-3.3** | `0x0D000600` | `0x0D0000F0` |
| **1-3.4** | `0x0D000600` | `0x0D000600` |

**Les 8 cages des 4 cartes portent un module** (auparavant 1-3.3/1-3.4 n'en avaient qu'un) :
cohérent avec le câblage **B** complet (8 cages FPGA + 2 ports NIC). À noter : le FSM I2C lit
toujours l'**offset `0x00`** (`sh <= 8'h00` dans `S_TXACK`, `wdata` `0x2A` inutilisé) ; ces
octets sont l'ID et l'état, **pas la puissance RX**.

**NIC et optique** :

- `p6p1` et `p6p2` : **`carrier 0`**, `Link detected: no`, `phys_state 3: Disabled`.
- OMA par voie (dBm), instantanés successifs :
  - 12 h 25 : `p6p1` **2/4** (`-40, -40, -22,60, -16,27`), `p6p2` **3/4** (`-12,66, -40, -22,60, -17,67`) ;
  - 12 h 33 : **4/4** sur les deux ports ;
  - 12 h 35 : la ch1/ch2 alterne `-40` / `-23` d'un échantillon à l'autre ;
  - 12 h 38 : **4/4** sur les deux ports — `p6p1` `-24,69, -24,69, -23,01, -36,99` ;
    `p6p2` `-24,20, -24,69, -23,37, -18,42` (ch4 de `p6p1` faible).

## 3. Le contrôle négatif

- **Avant** programmation : `0xFFFFFFFF` sur les 4 cartes, aucune valeur `0xA5A5` ; après les 4
  programmations (0 erreur), `0xA5A501E6` sur les 4 : la lecture dépend bien de l'état chargé.
- **`1-3.1` change seule** entre deux lectures sans reprogrammation (`0xA5A501E6` →
  `0xA5A501E0`), puis revient après reprogrammation : le statut est vivant, ce n'est pas une
  constante de banque.
- **Le lien ne suit pas le JTAG** : les 4 cartes sont joignables et programmées, les 8 cages
  répondent en I2C, et le carrier reste **0** sur les deux ports.
- **Le lien ne suit pas une voie fixe** : l'OMA manquante change (ch1/ch2 puis 4/4), alors que
  le design et les cartes sont les mêmes.

## 4. Ce qui pourrait rendre cela faux

- **L'instabilité de `1-3.1`** (`0xE6` → `0xE0` en ~10 min, restaurée par reprogrammation) peut
  venir du TX/thermal/alimentation de la carte, de son câble optique ou du connecteur : non
  isolée.
- **L'OMA du NIC fluctue par secondes** : un instantané 4/4 ne prouve pas une liaison stable ;
  une mesure prise avant reprogrammation (cartes non configurées) donnait aussi 4/4 avec une
  voie aberrante (`-0,71 dBm`), signe que le DDM n'est pas une mesure de liaison.
- **L'ID `0x0D`** est déclaratif (QSFP28/QSFP+) : il ne prouve ni le type exact (AOC, DAC, SR4)
  ni la conformité 40G.
- **La correspondance carte ↔ port NIC** n'est pas établie (les deux ports sont lus, mais on ne
  sait pas quelle carte est au bout de chaque AOC).

## 5. La suite

1. **Fiabiliser la connectique optique** (réenfoncer/nettoyer les QSFP et les MPO, vérifier le
   maintien des câbles) et **surveiller `1-3.1`** (température, alimentation, câble) ;
2. **Re-mesurer** le lien quand les 4 voies tiennent plusieurs minutes ; si 4/4 stable et
   `carrier 0`, passer au **sens NIC → FPGA** (recompiler l'I2C à l'offset `0x2A` : le FSM
   actuel force `0x00`) et au **DAC/CDR** ;
3. **Brancher le client Avalon-ST** (`ring_node` → `l4_tx`/`l4_rx`) pour que le MAC émette des
   trames, puis rejouer la porte du ring.

## Fichiers

- **Fiche** : `reports/rapport-fpga-jtag-4-sur-4.md` · **JSON** : `reports/fpga-jtag-4-sur-4.json`
- **Fiches liées** : [`rapport-usb-4-liens.md`](rapport-usb-4-liens.md) ·
  [`rapport-reprogrammation-jtag.md`](rapport-reprogrammation-jtag.md) ·
  [`rapport-ring-40g-phy.md`](rapport-ring-40g-phy.md).
