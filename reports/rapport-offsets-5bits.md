# Les offsets 5 bits valides (0x00, 0x08, 0x10) rendent aussi `0x104`

> **Le chiffre.** Même avec les **offsets 5 bits valides** (`0x00`, `0x08`, `0x10`), la valeur reste
> **`0x00000104`** pour tous. Statut IP `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`offsets-5bits.json`](offsets-5bits.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| offset (5 bits) | valeur |
|---|---|
| `0x00` | `0x104` |
| `0x08` | `0x104` |
| `0x10` | `0x104` |

## 2. Ce que cela dit

- **L'offset n'est pas la cause** de l'invariance : `0x104` est bien le **mot de statut de l'UIF**
  (`uif_ctrl_rd` + `status_reg`) qui **pollue la lecture**, ou la **lecture DPRIO n'est pas
  déclenchée correctement**.

## 3. Les réserves

- Le 4e offset (`0x1F`) n'est pas exposé.
- Le mode `READ_CH_ADD` passe par le basic.
- Il faudrait peut-être **écrire l'offset puis lire le DATA sans relancer le GO** à chaque fois.

## 4. La suite

1. **Vérifier le séquencement exact** du basic (offset puis control READ).
2. **La valeur du statut de l'UIF.**
