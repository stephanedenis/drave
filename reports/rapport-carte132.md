# Carte 1-3.2 : même `0x2840` (statut `0xA5A50006`)

> **Le chiffre.** Le **même design** programmé sur la carte **1-3.2** donne : statut **`0xA5A50006`**
> (`ld=0`, `tls=0`, `lf=1`, **`rf=1`**), valeurs **`0x2840`** pour les offsets `0x00`/`0x04`/`0x08` —
> **exactement comme la 1-3.1** (dont le statut est `0xA5A50004`, `rf=0`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`carte132.json`](carte132.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La comparaison

| carte | statut | valeurs |
|---|---|---|
| 1-3.1 | `0xA5A50004` (`rf=0`) | `0x2840` |
| **1-3.2** | **`0xA5A50006`** (`rf=1`) | **`0x2840`** |

## 2. Ce que cela dit

- **`0x2840` est identique sur deux cartes et deux canaux** : c'est une valeur du **design/
  contrôleur**, pas une spécificité de la carte 1-3.1.
- **La PLL ne verrouille sur aucune des deux.**
- Seul le **statut diffère** : `remote_fault = 1` sur 1-3.2.

## 3. La suite

Les deux cartes étant identiques, le problème est **commun** (design ou condition matérielle globale :
refclk, alimentation, calibration).
