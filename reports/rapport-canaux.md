# Les bases des canaux physiques (0x258, 0x300, 0x4B0) rendent aussi 0x104

> **Le chiffre.** Les offsets **`0x22`**, **`0x258`** (base CH1), **`0x300`** et **`0x4B0`** (base CH2)
> rendent **tous `0x00000104`**. La valeur est **indépendante de l'adresse**, y compris aux bases des
> canaux physiques.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`canaux.json`](canaux.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| offset | valeur |
|---|---|
| `0x22` | `0x104` |
| `0x258` (base CH1) | `0x104` |
| `0x300` | `0x104` |
| `0x4B0` (base CH2) | non exposé |

## 2. Ce que cela dit

- **`0x104` est totalement indépendant de l'adresse** : il vient du **chemin** (statut constant ou
  donnée non initialisée), pas du registre PMA.
- **`0x104` = `0x0104` sur 16 bits** : bit 8 + bit 2.
- Le **DPRIO** peut renvoyer ce statut tant que la **calibration** n'est pas faite.

## 3. La suite

1. **Chercher la signification de `0x104`** (statut DPRIO).
2. **Vérifier la calibration**.
3. **Tester un offset au-delà des bases** (par exemple `0x4B1`).
