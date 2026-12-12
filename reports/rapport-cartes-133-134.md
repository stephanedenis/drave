# Cartes 1-3.3 et 1-3.4 : `0x00E01400` (et non `0xA5A5…`)

> **Le chiffre.** Le même design programmé sur **1-3.3** et **1-3.4** rend **`0x00E01400`** (VIR 8 et
> VIR 9) — et non le statut **`0xA5A5…`** ni le DATA **`0x2840`** observés sur 1-3.1/1-3.2.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`cartes-133-134.json`](cartes-133-134.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- Les **deux autres cartes** rendent **`0x00E01400`** au lieu du statut IP et du DATA ;
- soit le **design n'est pas correctement chargé** sur ces cartes (bitstream/ID),
- soit le **VJTAG** y répond **différemment** ;
- `0x00E01400` est la **même valeur** que le bus status.

## 2. La suite

1. **Vérifier le chargement** (`sof`) sur 1-3.3/1-3.4 ;
2. **Ou le hub VJTAG** de ces cartes.
