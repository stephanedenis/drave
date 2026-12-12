# Le GO est en place (build OK) — la lecture DATA rend toujours 0

> **Le chiffre.** Séquence : `0x38` (LCH) = 0, `0x3B` (OFFSET) = `0x22`, **`0x3A` (STATUS) = `0x2`
> (GO lecture)**, `0x3C` (DATA) → **`0`**. Statut `0xA5A50004`. Build OK.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-go-test.json`](uif-go-test.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| lecture | valeur |
|---|---|
| statut | `0xA5A50004` |
| DATA après le GO | **`0x00000000`** |

## 2. Ce que cela élimine

- **Le GO seul** ne suffit pas : l'opération est peut-être rejetée (offset/canal illégal), ou il
  faut **attendre `done`** avant de lire DATA.

## 3. Les pistes restantes

- **Le `done`** (statut `0x3A` bit 8) n'est pas lu avant DATA : l'opération peut ne pas être finie.
- **L'offset `0x22`** peut être illégal (le UIF le signale via `uif_illegal_offset_error`).
- **Le canal** peut être illégal.
- **Le PMA** peut ne pas répondre sans calibration/refclk.

## 4. La suite

1. **Lire le statut** (`0x3A`) après le GO et attendre `done` (`!busy`) avant DATA.
2. **Essayer `READ_PHY_CH`** (lire `0x39`).
3. **Vérifier l'offset** (un offset simple `0x00`).
