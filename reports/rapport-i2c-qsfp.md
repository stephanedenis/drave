# Les deux modules QSFP répondent en I2C — les AOC sont présents au bout FPGA

> **Le chiffre.** Un maître I2C lit l'adresse **0xA0** des deux cages QSFP : **les deux
> répondent (ACK)**. Les AOC sont donc **présents au bout FPGA**.
>
> **Correction (11/12, 15 h).** Le « décalage de 2 bits » n'était pas la lecture VJTAG : mon
> statut était une concaténation de **30 bits** (`{16'hA5A5, 12'd0, ack[1], ack[0]}`), le marqueur
> se retrouvait aux bits 29:14. Corrigé en 32 bits : le statut se lit `0xA50D0D03`. Les ACK étaient
> bons.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`i2c-qsfp.json`](i2c-qsfp.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/i2c_qsfp.sv` · **QSF** : `FPGA-Stratix-V/syn/i2c_qsfp.qsf`.

## 1. Le dispositif

- **RTL** `i2c_qsfp.sv` : maître I2C **bit-bang** (~50 kHz) sur les deux bus QSFP
  (`SCL/SDA` = **AB24/AC24** et **AA25/AB25**, 2,5 V, ouvert-collecteur), séquence
  START + `0xA0` (écriture) + ACK + STOP, sur QSFP0 puis QSFP1.
- **Statut** : un VJTAG 32 bits, `{16'hA5A5, 12'b0, ack1, ack0}` ; lu par OpenOCD
  (`USER1` + VIR, puis `USER0` + 32 bits).
- **Carte** : 1-3.1, programmée par le SVF (`ring_top.svf`, 53,9 Mo — la taille du device).
- **Horloge** : `CLK_125M` (M23), l'I2C à ~50 kHz (diviseur 625).

## 2. La mesure

| bus | ACK | lecture |
|---|---|---|
| QSFP0 (AB24/AC24) | **1** | bit 0 |
| QSFP1 (AA25/AB25) | **1** | bit 1 |

Valeur VJTAG : **`0x29694003`** — les bits 0-1 (`0x3`) sont les deux ACK ; le marqueur `0xA5A5`
est décalé de 2 bits (`0x2969`).

## 3. Le contrôle négatif (et ses limites)

- **Pas de bus sans module** disponible : les deux cages ont un AOC. Le cas « module absent »
  (ACK = 0, SDA haut) n'a pas été mesuré sur cette carte.
- **L'ACK seul ne prouve pas le contenu** : un SDA bloqué bas donnerait un faux ACK. La lecture de
  l'**octet d'ID** (0x0C = QSFP+, 0x0D = QSFP28, etc.) lèverait le doute — c'est le test suivant.
- **La présence n'est pas le lien** : le NIC reste `Disabled` alors que les modules répondent ; le
  verrou est donc **côté NIC** ou **PCS**, pas un module manquant au bout FPGA.
- **Le décalage VJTAG de 2 bits** : la lecture est cohérente (les ACK sont aux bons bits) mais le
  marqueur n'est pas à sa place ; à corriger avant de lire l'ID.

## 4. Ce qui pourrait le rendre faux

- **L'ACK seulement** : le module peut répondre et être un autre type (DAC au lieu d'AOC), ou le
  bus peut être bloqué bas.
- **Le décalage VJTAG** : si la lecture des bits 0-1 est elle aussi décalée, les ACK pourraient
  être faux — mais `0x3` avec deux bus indépendants est cohérent.
- **La séquence I2C** : pas de lecture d'octet, pas de vérification du checksum ; la séquence
  START/ADRESSE/ACK est minimale.
- **La carte 1-3.1** : le résultat est pour cette carte ; les autres n'ont pas été testées.

## 5. La suite

1. **Lire l'octet d'ID** (offset 0x00) et le byte 131 (la conformité 40GBASE) — confirmer le type
   d'AOC.
2. **Corriger le décalage VJTAG** (le marqueur) avant d'ajouter des champs.
3. **Le lien 40G** : la présence des AOC écarte l'hypothèse « module absent » au bout FPGA ; reste
   le NIC (module ? firmware ?) et la PCS.
