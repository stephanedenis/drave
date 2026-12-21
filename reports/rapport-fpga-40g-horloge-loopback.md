# Le lien 40G FPGA était bloqué par l'horloge MAC/PCS à 125 MHz — corrigé à 312,5 MHz

> **Le chiffre.** `clk_txmac`/`clk_rxmac` de l'IP `alt_e40` étaient câblées sur `CLK_125M` ; l'IP
> exige **≥ 312,5 MHz** (`MAC + PCS clock - at least 312.5Mhz` dans l'adaptateur, ~315 MHz dans
> l'exemple Intel). Après PLL **125 → 312,5 MHz** : **4/4 cartes** en loopback PMA à `0xA5A503E3`
> (`lanes_deskewed=1`, `local_fault=0`), **3 liens DAC carte↔carte** à `0xA5A503E3`, NIC toujours
> **0/2** malgré lumière dans les deux sens.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`fpga-40g-horloge-loopback.json`](fpga-40g-horloge-loopback.json) ·
> **Designs** : `~/fpga-work/e40clk`, `e40probe`, `e40probe2`, `e40q0`, `e40rx`, `e40rx22` (hors dépôt).

## 1. Ce que cela dit

- Le **bug logiciel** qui maintenait le lien down est l'**horloge MAC/PCS à 125 MHz** au lieu de
  ≥ 312,5 MHz ; le transceiver, la PCS 40GBASE-R et le MAC fonctionnent une fois l'horloge corrigée.
- Le **loopback série PMA** (CSR `0x61`) prouve la chaîne MAC/PCS/PMA sur les 4 cartes.
- Les **liens externes DAC** 40G fonctionnent après correction : la chaîne TX/RX, les broches, la
  polarité et la PCS sont bonnes ; le ring carte↔carte est identifiable.
- Le blocage restant est **côté NIC/AOC** : la NIC reste `phys_state Disabled`, carrier 0, alors que
  la lumière est présente dans les deux sens (OMA NIC 4/4 ; puissance reçue côté FPGA non nulle).

## 2. Dispositif et cause

- IP `alt_e40_e100` (Qsys `e40`), 4 × 10,3125 Gbps, QSFP1 (banque B2R, TX J4/G4/E4/C4, RX
  K2/H2/F2/D2, refclk T7/T6). L'adaptateur `e40.v` et l'exemple Intel donnent `clk_txmac` et
  `clk_rxmac` ≥ 312,5 MHz ; `ring_top` les avait reliées à `CLK_125M`.
- Copie `~/fpga-work/e40clk` : PLL Qsys `clkgen` **125 → 312,5 MHz** (`clk_312`), `rst` maintenu
  jusqu'à `pll_locked`, bit 9 du statut VJTAG = `pll_locked`, `.clk_txmac_clk_txmac(clk_312)` et
  `.clk_rxmac_clk_rxmac(clk_312)`.
- Compilation Quartus 21.1.1 : 0 erreur (avertissements de timing `clk_125` préexistants) ;
  SVF `8cf270a6297919b0359718930c1cfcb5`, 53 874 157 o ; programmation JTAG 4/4 en 43 s, rc=0.

## 3. Mesures après correction (4/4 cartes)

**Statut externe** : `0xA5A503E6` sur les 4 cartes (`pll_locked=1`, `tx_lanes_stable=1`,
`local_fault=1`, `lanes_deskewed=0`). Le bus status donne accès aux CSR PHY (`0x40–0x7F`) :

| CSR | rôle | lecture |
|---|---|---|
| `0x42` | reset control | `0x3` (tx_ready + rx_ready) |
| `0x61` | PMA serial loopback | `0xF` après écriture `0xF` |
| `0x66` | `rx_is_lockedtodata` | `0xF` en loopback |
| `0x67` | `rx_is_lockedtoref` | `0xF` en loopback |

**Loopback PMA** (`e40probe`, écriture `0x61=0xF`) : les 4 cartes passent à `0xA5A503E3`
(`lanes_deskewed=1`, `local_fault=0`, `tx_lanes_stable=1`, `pll_locked=1`), `0x66=0xF`, `0x61=0xF`,
`0x42=0x3` ; remettre `0x61=0` (`e40probe2`) ramène `0xA5A503E6`. **La chaîne 40G interne est valide.**

**Liens DAC carte↔carte** (`e40q0` = même IP, broches QSFP0 U4/R4/N4/L4 et V2/T2/P2/M2, refclk
T7/T6 ; une carte en QSFP0, les autres en QSFP1) :

| lien | statut |
|---|---|
| `1-3.1 QSFP1 ↔ 1-3.2 QSFP0` | `0xA5A503E3` / `0xA5A503E3` |
| `1-3.2 QSFP1 ↔ 1-3.4 QSFP0` | `0xA5A503E3` / `0xA5A503E3` |
| `1-3.4 QSFP1 ↔ 1-3.3 QSFP0` | `1-3.4` observé `0xA5A503E3` |

**Cartographie du ring** (B) déduite : `NIC p6p1 ↔ 1-3.1 QSFP0` ; `1-3.1 QSFP1 ↔ 1-3.2 QSFP0` ;
`1-3.2 QSFP1 ↔ 1-3.4 QSFP0` ; `1-3.4 QSFP1 ↔ 1-3.3 QSFP0` ; `1-3.3 QSFP1 ↔ NIC p6p2`. Les deux
modules optiques aux extrémités NIC (`1-3.1 QSFP0`, `1-3.3 QSFP1`) sont confirmés par le **bias TX**
I2C `0x2A` non nul (`0x08180004`, `0x1123111D`), nul sur les cages DAC.

## 4. NIC et lumière (0/2 lien)

- `p6p1`/`p6p2` : admin UP, `carrier=0`, `phys_state=3 Disabled`, module `QSFP-40G-SR4` (MPO),
  `ethtool -m` : bias ~7 mA, puissance TX `0.0000 mW / -inf`.
- **Lumière FPGA → NIC** : OMA 4/4 sur `p6p2` (module 1-3.3 QSFP1) ; `p6p1` passe de 2/4 à 3/4
  quand 1-3.1 QSFP0 est piloté (canal 2 éteint).
- **Lumière NIC → FPGA** (RX power QSFP, offset `0x22`) : `1-3.1 QSFP0` `0x1FF11D3B`, `1-3.3 QSFP1`
  `0x1535099A`, cages DAC `0x00000000`.
- **Correction I2C** : offset `0x22` = puissance reçue (2 premiers canaux) ; offset `0x2A` =
  **bias TX**, pas puissance reçue (vérifié par corrélation dump module NIC / OMA : `0x22=0x0022`
  → −24,7 dBm, `0x24=0x0001` → −40 dBm, `0x26=0x0037` → −22,6 dBm, `0x28=0x00d4` → −16,9 dBm).
- **Test inversion d'ordre des voies** (QSFP1 TX/RX 0↔3, 1↔2, `e40rev`) sur `1-3.3` avec horloge
  corrigée : statut `0xA5A503E6`, carrier 0 — négatif.

## 5. Contrôles négatifs

- Sans écriture `0x61`, statut `0xA5A503E6` (`lanes_deskewed=0`, `local_fault=1`) ; avec
  `0x61=0xF`, `0xA5A503E3` ; relecture `0x61=0xF` et retour à `E6` après `0x61=0`.
- Même design en QSFP1 des deux côtés d'un lien DAC : `0xA5A503E6` ; avec QSFP1 d'un côté et QSFP0
  de l'autre : `0xA5A503E3`. Le lien n'est donc pas un artefact du statut.
- Lumière NIC reçue côté FPGA et lumière FPGA reçue côté NIC (OMA) **sans lien** : la lumière seule
  ne suffit pas ; le test d'inversion des voies ne débloque pas le lien.

## 6. Ce qui pourrait rendre faux

- Le correctif horloge ne prouve pas que **l'AOC/le module NIC** transporte le 40GBASE-R : la NIC
  reste `Disabled` et les modules AOC déclarent le 40G sans test de données.
- Le lien `1-3.3 QSFP0 ↔ 1-3.4 QSFP1` n'a été lu que côté `1-3.4` (`E3`) ; la lecture `1-3.3` a été
  faite trop tôt (`E6`).
- Les mesures de puissance reçue viennent d'un module FPGA dont la calibration n'est pas relue ; les
  valeurs brutes prouvent la lumière, pas sa qualité.
- L'IP `alt_e40` est en **OpenCore Plus** (limite 1 h après programmation) ; chaque test a été
  programmé et lu dans la fenêtre.
- La configuration NIC (firmware 2.43.7028, `port_type_array=0,0`, pilote `mlx4_en` 4.0-0) n'a pas
  été modifiée ; un rechargement du pilote n'a rien changé.

## 7. La suite

1. **Côté FPGA** : construire le design **deux ports QSFP0 + QSFP1** (nécessaire pour le ring B :
   `NIC p6p1` est sur `1-3.1 QSFP0` ; le design actuel ne pilote que QSFP1) ; garder les PLL 312,5 MHz.
2. **Côté NIC/AOC** : isoler le couple NIC + modules/AOC — vérifier la compatibilité réelle 40G des
   AOC (type, débit, CDR/retimer), tester une boucle NIC `p6p1↔p6p2` ou un module 40G connu, puis
   comprendre `phys_state Disabled` malgré admin UP et lumière présente.
3. Une fois le lien NIC mesuré : `ring_node`/`l4` sur les 4 cartes, forwarding P0↔P1.

## 8. Diagnostic AOC (21/12) — rail QSFP à 2,68 V côté cartes, 3,25 V côté NIC

> **Le chiffre.** Les deux modules AOC (`OEM QSFP-40G-SR4`) lisent leur **tension d'alimentation**
> SFF-8636 (octets 26–27, 100 µV/lsb) à **0x68c1/0x68b4/0x68b5 = 2,680–2,683 V** dans les cages FPGA,
> contre **0x7f00 = 3,251 V** sur `p6p1`/`p6p2`. La spec QSFP+ exige 3,135–3,465 V : les modules
> sont **hors spec de 0,45 V** côté cartes. Le même AOC en boucle NIC↔NIC monte à 40G 2/2
> (`carrier=1`, `speed=40000`, full duplex) ; les DAC passifs carte↔carte restent `0xA5A503E3`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`fpga-40g-horloge-loopback.json`](fpga-40g-horloge-loopback.json).

- **Mesure carte** : `i2cr1A` (pointeur I2C `0x1A`, 4 octets lus sur chaque cage) sur 1-3.2 puis
  1-3.1, une ou quatre cartes alimentées, slots du rig puis riser 12 V avec DC-DC : toujours
  `0x68b4`/`0x68c1` (2,680–2,683 V). Températures lues `0x12f4`/`0x13d5` = 18,95/19,83 °C.
- **Mesure NIC** : `ethtool -m p6p1/p6p2 hex on` : octets 26–27 = `7f 00` = 3,251 V (p6p1/p6p2,
  modules OEM QSFP-40G-SR4). Le même module alimenté par la NIC fonctionne à 40G.
- **Conséquence module** : byte 3 (Tx LOS) = `0xF0`/`0xFF` sur les cages cartes (Tx LOS 4/4) ;
  byte 194 = `0x00` (pas de CDR, pas de Rx squelch disable / Tx squelch disable / Rx output disable) ;
  byte 195 = `0xDE` (Tx LOS implémenté). Le bias TX (octets 42–45) reste non nul (~8,2–8,8 mA),
  et passe à ~11,2–11,4 mA après écriture vérifiée de `byte86=0x0F` (TxDisable) sans changement de Vcc.
- **Côté FPGA** : statut `0xA5A503E6` ; CSR PCS `0x12` (WORD_LOCKS) = 0, `0x13` (AM_LOCKS) = 0,
  `0x14` = `0x08`, `0x66` (CDR locked to data) intermittent `0x01`/`0x09` ; OMA NIC côté AOC
  connecté ~−24 à −16 dBm, contre −2,09/−1,26/−1,71/−1,29 dBm en boucle NIC↔NIC.
- **Éliminé en logiciel** : VOD 10/50/63 ; RX EQ 1/7/16 ; inversion de polarité et inversion d'ordre
  des voies (deux côtés) ; réglages transceiver d'usine (VCCR/VCCT 1,0 V, refclk DC, EQ 7, BW full,
  pre-tap inv) ; common mode TX 0,80 V ; power override `byte93=0x03` ; reset logiciel
  `byte93=0x80` puis `0x03` ; tentative Page 03h squelch ; scans GPIO banques 3C et 7B bas/haut
  (aucun changement de Vcc) ; changement de carte (1-3.1/1-3.2/1-3.3), de cage, de câble,
  d'alimentation (slot puis riser) et carte seule alimentée.
- **Contrôles positifs** : boucle NIC↔NIC par AOC 40G 2/2 ; 3 liens DAC carte↔carte `0xA5A503E3` ;
  EEPROM/identité AOC lue dans les deux cages ; le même module fonctionne côté NIC à 3,25 V.
- **Interprétation** : le rail 3,3 V arrive à **2,68 V** sur la carte (ou sur la distribution du
  riser/rig) ; les modules actifs AOC ne fonctionnent pas sous cette tension, tandis que les DAC
  passifs (EEPROM + cuivre) restent fonctionnels. Piste à confirmer en alimentant la carte
  directement dans un slot PCIe de PC (hors rig) ou en mesurant le rail 3,3 V / le DC-DC du riser.
  Ce n'est pas corrigeable par le RTL/QSF tel quel.

