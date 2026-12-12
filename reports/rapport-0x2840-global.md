# `0x2840` est global : 6 lectures identiques (2 canaux × 3 offsets)

> **Le chiffre.** Six lectures (LCH 0 et 1 × offsets `0x00`, `0x04`, `0x08`) donnent **toutes
> `0x2840`**. La valeur est **indépendante du canal et de l'offset**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`0x2840-global.json`](0x2840-global.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Les mesures

| canal | offsets | valeur |
|---|---|---|
| 0 | 0x00, 0x04, 0x08 | `0x2840` |
| 1 | 0x00, 0x04, 0x08 | `0x2840` |

## 2. Ce que cela dit

- `0x2840` ne peut **pas** être la donnée d'un registre DPRIO (qui dépendrait de l'adresse) : c'est
  un **statut global** ou une **valeur par défaut** du PMA.
- Le **bit 2 (PLL_LOCKED) = 0** confirme que la **PLL ne verrouille pas**.

## 3. Les hypothèses

1. **Statut global du PMA** (bits 6/11/13 = états internes).
2. **Valeur par défaut** tant que la **calibration/refclk** n'est pas prête.
3. Le **registre cible** n'est pas atteignable en **5 bits** d'offset.

## 4. La suite

1. **Vérifier la calibration** du PMA (statut du contrôleur, `reconfig_busy`).
2. **Chercher la doc des registres de statut DPRIO.**
