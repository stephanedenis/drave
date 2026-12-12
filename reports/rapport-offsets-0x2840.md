# Les offsets `0x00`, `0x04`, `0x08` rendent la même valeur `0x2840`

> **Le chiffre.** Avec le busy corrigé (bit 8), les offsets **`0x00`**, **`0x04`**, **`0x08`**
> rendent **tous `0x00002840`** — comme les offsets précédents. Statut IP `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`offsets-0x2840.json`](offsets-0x2840.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| offset | valeur |
|---|---|
| `0x00` | `0x2840` |
| `0x04` | `0x2840` |
| `0x08` | `0x2840` |

## 2. Ce que cela dit

- Soit l'**offset n'atteint pas le registre DPRIO** (le basic renvoie un registre fixe),
- soit `0x2840` est un **statut global indépendant de l'offset**,
- soit le **canal logique** n'est pas le bon.

## 3. La suite

1. **Essayer d'autres canaux logiques** (`LCH 1`, `2`).
2. **Vérifier la valeur du registre de statut PMA** (`0x22` dans la doc).
