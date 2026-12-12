# `0x2840` : bit 8 = 0 (lecture valide), bits 2/3 = 0 (PLL non verrouillée)

> **Le chiffre.** `0x2840` : **bit 8 = 0** (`uif_busy` clear, la lecture DATA est **valide**),
> **bits 2/3 = 0** (PLL **non verrouillée**), **bits 6/11/13 = 1** (non identifiés).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lock-bits.json`](lock-bits.json).

## 1. Le décodage

| bit | valeur | sens |
|---|---|---|
| 8 | 0 | busy clear → lecture valide |
| 2 | 0 | PLL non verrouillée |
| 3 | 0 | PLL locked flag = 0 |
| 6, 11, 13 | 1 | non identifiés |

## 2. Ce que cela dit

- **La lecture est valide** (`busy = 0`) et le **PMA ne verrouille pas sa PLL**.
- Les **bits 6/11/13** restent à identifier (registre DPRIO non documenté localement).

## 3. La suite

1. **Documenter `0x2840`** (bits 6/11/13) avec la doc DPRIO.
2. **Vérifier le refclk physique / la calibration.**
