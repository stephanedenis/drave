# Les AOC sont des QSFP28 qui déclarent le 40GBASE-CR4

> **Le chiffre.** Les deux modules répondent à l'adresse `0xA0` (ACK) et leur EEPROM donne :
> **octet 0 = `0x0D`** (QSFP28) et **octet 131 = `0x08`** = bit 3 = **40GBASE-CR4** (SFF-8636
> Table 6-17). Les AOC sont donc **compatibles 40G**. Le « décalage VJTAG » du tour précédent était
> une **concaténation de 30 bits** dans mon statut (corrigée) : les ACK étaient bons.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`qsfp-id.json`](qsfp-id.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/i2c_qsfp.sv`.

## 1. Le dispositif

- Maître I2C bit-bang (~50 kHz) sur QSFP0/QSFP1 ; séquence START, `0xA0`, offset, repeated START,
  `0xA1`, lecture d'un octet, NACK, STOP.
- Deux passes : offset `0x00` (l'identifiant), offset `0x83` = 131 (la conformité 10/40G).
- Statut VJTAG 32 bits : `{8'hA5, id1, id0, 6'd0, ack1, ack0}`.
- **Correction** : le statut précédent était `{16'hA5A5, 12'd0, ack[1], ack[0]}` = **30 bits**,
  donc le marqueur se retrouvait aux bits 29:14 (lu `0x2969`) et non 31:24. Le statut est
  maintenant sur 32 bits ; lu `0xA5…`, les ACK et les ID sont en place.

## 2. Les mesures

| lecture | QSFP0 | QSFP1 | sens |
|---|---|---|---|
| ACK 0xA0 | 1 | 1 | module présent |
| octet 0 (ID) | `0x0D` | `0x0D` | **QSFP28** |
| octet 131 | `0x08` | `0x08` | **40GBASE-CR4** |

Statuts lus : `0xA50D0D03` (ID) et `0xA5080803` (conformité).

## 3. Le contrôle négatif

- **ACK** : les deux bus répondent ; le marqueur `0xA5` est en place (la lecture est cohérente).
- **La conformité** : l'octet 131 est **non nul** et son bit 3 est le **40GBASE-CR4** — pas le bit 0
  (40G Active Cable) ni les bits 10G. Le module **déclare** le 40G.
- **Les deux modules** donnent les **mêmes** valeurs (0x0D, 0x08) : cohérent avec un lot unique.
- **Ce qui manque** : un test de **données** à 40G — la déclaration ne prouve pas que l'AOC
  transmet. Le NIC reste `Disabled`.

## 4. Ce qui pourrait le rendre faux

- **La conformité est déclarative** : un module peut déclarer le 40GBASE-CR4 et échouer
  (optique, électrique, CDR).
- **La lecture d'un seul octet** : pas de checksum, pas de lecture de la longueur ni du
  fabricant ; une erreur I2C ponctuelle donnerait un octet faux — mais les deux modules et les deux
  passes concordent.
- **L'AOC est un QSFP28 (100G)** : le 40G est un mode dégradé ; la compatibilité réelle dépend du
  CDR de l'AOC.
- **Le NIC** : son port `Disabled` n'est pas expliqué par cette mesure ; il faut le vérifier côté
  Hauru (root : `ip link set up`, `ethtool -m`, `dmesg`).

## 5. La suite

1. **Le NIC** : vérifier le port (admin up, état physique, module vu par le firmware) — action root
   côté Hauru, la seule lecture qui manque.
2. **La PCS** : si le NIC voit le module et que le lien reste down, la configuration PCS/MAC.
3. **Le ring** : 4 cartes + la NIC, une fois le lien.
