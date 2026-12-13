# Statut enfin fiable : 1-3.2 et 1-3.3 saines, 1-3.1 TX mort

> **Le chiffre.** J'ai déplacé le statut du **VIR 8** (shadowé) au **VIR 9** (non shadowé) : la **1re
> lecture est invalide**, les **suivantes sont stables**. Cartographie fiable :
>
> | carte | statut | `tx_lanes_stable` | `local_fault` | `deskewed` |
> |---|---|---|---|---|
> | 1-3.1 | `0xA5A50004` | **0** | 1 | 0 |
> | 1-3.2 | `0xA5A50002` | 1 | **0** | 0 |
> | 1-3.3 | `0xA5A50002` | 1 | **0** | 0 |
> | 1-3.4 | `0xA5A50006` | 1 | 1 | 0 |
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`statut-fiable.json`](statut-fiable.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- **1-3.2 et 1-3.3 sont saines** : TX stable, **pas de local fault** ;
- **1-3.1** a le **TX mort** ;
- **1-3.4** a un **local fault** ;
- `lanes_deskewed = 0` partout : **pas encore d'alignement RX**, donc **pas de lien**.

## 2. La suite

1. **Mettre le câble sur 1-3.2 ou 1-3.3** (QSFP1) ;
2. **Mesurer `lanes_deskewed`**.
