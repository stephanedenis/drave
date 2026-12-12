# Le bus status répond : `0x00E01400` (adresses 0, 6, 7)

> **Le chiffre.** En connectant le **bus status** du e40 (adresses **0**, **6**, **7**, **33**), la
> lecture rend **`0x00E01400`** — une valeur **différente** de `0x2840` et `0x104` ! Le bus est
> **fonctionnel**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-read.json`](status-read.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| adresse | valeur |
|---|---|
| 0 (reserved) | `0x00E01400` |
| 6 (loopback serial) | `0x00E01400` |
| 7 (reverse serial) | `0x00E01400` |

## 2. Ce que cela dit

- **Le status bus est fonctionnel** : il rend une valeur, différente du contrôleur de reconfiguration.
- Les **3 adresses rendent la même valeur** : soit un **registre global**, soit un **timing de
  capture** (`readdatavalid`) mal géré.

## 3. La suite

1. **Exposer l'adresse 33** (calibration PDN).
2. **Décoder `0x00E01400`** (bits 22/21/20/18/10/9).
3. **Vérifier le `readdatavalid`.**
