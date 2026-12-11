# Après l'écriture, les registres de l'IDT n'ont pas bougé — NVM vide, écriture non prise

> **Correction (round 24).** Ce résultat est **invalidé** : le compteur sur `CLK_125M` tourne en
> réalité — la lecture à 0 venait d'une **erreur d'adresse VJTAG** (`drscan 5` au lieu de
> `drscan 4 8+vir` sur un hub mono-nœud). Voir
> [`rapport-correction-vjtag.md`](rapport-correction-vjtag.md).

> **Le chiffre.** Relus avec l'adresse VJTAG corrigée (nœud 0), les **24 registres** de
> l'IDT8NxQ001 donnent : `MINT = 0` (les octets 0-3), `N = 4` (l'octet 12), et un motif
> `5/4/5` aux octets 4, 12, 20. Les octets écrits (`0x32`, `0x14`) sont **absents** : la
> configuration **n'a pas pris**. L'IDT, lui, **répond en lecture** (0x6E).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idt-relecture.json`](idt-relecture.json) ·
> **Design** : `FPGA-Stratix-V/work/idtr` (hors dépôt).

## 1. Le dispositif

- Design `idtr` (lecteur des 24 registres, bus N7/P7, adresse 0x6E), VJTAG **adresse 0** corrigée
  (`drscan 4 <vir>` au lieu de `drscan 5 8+vir`).
- Lecture **après** l'écriture de la config 125 MHz par le design `idtw` (round 21) : l'IDT est
  resté alimenté, son contenu persiste.
- 7 lectures : le statut (VIR 0) et les 6 mots de 4 octets (VIR 1-6).

## 2. La mesure

| mot | registres | valeur | lecture |
|---|---|---|---|
| w0 | 0x00-0x03 | `0x00000000` | **MINT = 0** |
| w1 | 0x04-0x07 | `0x00000005` | reg 4 = 5 |
| w2 | 0x08-0x0B | `0x00000000` | — |
| w3 | 0x0C-0x0F | `0x00000004` | **N = 4** |
| w4 | 0x10-0x13 | `0x00000000` | — |
| w5 | 0x14-0x17 | `0x00000005` | reg 20 = 5 |
| statut | — | `0x00000004` | marqueur absent |

## 3. Le contrôle négatif

- **L'IDT répond** : les lectures ramènent un motif cohérent (`5/4/5`), pas des zéros de bus — le
  composant est vivant et l'I2C fonctionne.
- **L'écriture n'a pas pris** : les octets `0x32` (MINT 25) et `0x14` (N 20) écrits au round 21
  sont **absents** ; le MINT reste 0 et le N reste 4. La séquence avait pourtant atteint S_DONE.
- **Le MINT = 0** est la signature d'un **NVM vide** : un M=0 ne peut pas verrouiller la PLL, donc
  les sorties de l'IDT sont mortes — cohérent avec `CLK_125M = 0`.

## 4. Ce qui pourrait le rendre faux

- **Le statut VJTAG** lit toujours `0x4` au lieu du marqueur : l'ACK de l'écriture n'est pas
  confirmé ; l'IDT a pu **rejeter** la séquence.
- **Le protocole d'écriture** : l'IDT8N3Q001 a peut-être une **EEPROM** (NVM) et une **SRAM** avec
  des adresses/commandes différentes (EEWR, rechargement) ; écrire au 0x00 a pu viser la mauvaise.
- **Les valeurs `5/4/5`** peuvent être des défauts d'usine, pas une config partielle.
- **Le décalage VJTAG** (le marqueur absent) peut aussi décaler les mots lus.

## 5. La suite

1. **Trouver la séquence de programmation** de l'IDT8N3Q001 (datasheet : EEPROM vs SRAM, EEWR,
   délais) et l'implémenter dans le FSM I2C.
2. **Corriger le statut VJTAG** pour lire l'ACK et le DONE.
3. **Vérifier l'entrée/le canal** de l'IDT (schéma de la carte) avant d'écrire la bonne config.
