# L'IDT8NxQ001 lit quasi nul : il n'est pas configuré — cohérent avec l'horloge morte

> **Correction (round 24).** Ce résultat est **invalidé** : le compteur sur `CLK_125M` tourne en
> réalité — la lecture à 0 venait d'une **erreur d'adresse VJTAG** (`drscan 5` au lieu de
> `drscan 4 8+vir` sur un hub mono-nœud). Voir
> [`rapport-correction-vjtag.md`](rapport-correction-vjtag.md).

> **Le chiffre.** Un lecteur I2C (bus N7/P7, adresse **0x6E**) lit les **24 registres** de
> l'IDT8NxQ001 : **cinq mots nuls** et un seul non nul, `w3 = 0x00000005` (le registre 0x0C = 5).
> Le statut VJTAG (ACK/DONE) lit `0x00000004` au lieu du marqueur — à corriger. L'IDT apparaît
> **non configuré**, ce qui explique l'horloge `CLK_125M` morte du round précédent.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idt-config.json`](idt-config.json) ·
> **Design** : `FPGA-Stratix-V/work/idtr` (hors dépôt).

## 1. Le dispositif

- Design `idtr` : maître I2C bit-bang sur `I2C_IDT` (SCL **N7**, SDA **P7**, 2,5 V), horloge
  `CLK_QSFP` (T7/T6, 644,53125 MHz), diviseur 3222 (~5 µs).
- Séquence : START, `0xDC` (0x6E + écriture), offset `0x00`, repeated START, `0xDD`, **24 octets**
  (ACK pour les 23 premiers, NACK au dernier), STOP.
- Résultat dans le VJTAG : le statut (VIR 0) et les 6 mots de 4 octets (VIR 1-6).

## 2. La mesure

| mot | registres | valeur |
|---|---|---|
| w0 | 0x00-0x03 | `0x00000000` |
| w1 | 0x04-0x07 | `0x00000000` |
| w2 | 0x08-0x0B | `0x00000000` |
| w3 | 0x0C-0x0F | **`0x00000005`** |
| w4 | 0x10-0x13 | `0x00000000` |
| w5 | 0x14-0x17 | `0x00000000` |
| statut | — | `0x00000004` (marqueur absent) |

## 3. Le contrôle négatif

- **Le bus répond** (au moins partiellement) : un mot non nul (`0x5`) prouve que la lecture I2C
  ramène des données, pas seulement des zéros de bus.
- **Le compteur `CLK_125M`** était à 0 (round précédent) : l'absence de configuration de l'IDT est
  **cohérente** avec l'horloge morte — les sorties d'un générateur non configuré sont désactivées.
- **Ce qui manque** : le statut ACK/DONE (le mux VJTAG lit `0x4`, pas le marqueur) — la présence de
  l'IDT sur le bus n'est pas encore **confirmée** par un ACK ; et les zéros peuvent être un artefact.

## 4. Ce qui pourrait le rendre faux

- **Le mux VJTAG du statut** : `0x00000004` au lieu de `0xA5A5…` — soit le VIR, soit la
  concaténation ; tant qu'il n'est pas corrigé, l'ACK n'est pas lisible.
- **Les zéros** : un IDT non configuré peut aussi avoir des registres par défaut non nuls ; les
  zéros peuvent venir d'un décalage de lecture (offset, ACK) plutôt que d'un NVM vide.
- **Le registre 0x0C = 5** n'a pas été décodé (le format IDT8NxQ001 : MINT/MFRAC/N/P/CP/DSM) : il
  peut être un défaut d'usine, pas un début de configuration.
- **La config 125M** dépend de l'horloge d'entrée de l'IDT (inconnue) : sans elle, on ne peut pas
  calculer MINT/MFRAC/N.

## 5. La suite

1. **Corriger le statut VJTAG** (le mux/la concaténation) pour lire l'ACK et le DONE.
2. **Décoder le registre 0x0C = 5** avec le format IDT8NxQ001 (`IDT8NxQ001.h` du design de
   référence).
3. **Écrire une configuration** (les 24 octets) et relire le compteur `CLK_125M` : s'il tourne, la
   PCS sort de reset.
