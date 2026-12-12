# Le e40 inclut le QIP de l'IP ; `reconfig_mif_read` est tiré à 0 dans le RTL

> **Le chiffre.** Le QSF du e40 inclut le **`alt_e40_e_reco.qip`** de l'IP : c'est le wrapper de
> l'IP qui est synthétisé. Dans `alt_xcvr_reconfig.sv`, les ports MIF sont
> **`reconfig_mif_address` (32 bits)**, `read`, `waitrequest`, **`readdata` (16 bits)**, et la
> ligne **781** fait **`assign reconfig_mif_read = 1'b0`** — le flux MIF est **explicitement
> inhibé**. Une copie locale du contrôleur (124 fichiers) est prête pour l'édition.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-tie.json`](mif-tie.json) ·
> **Copie** : `~/fpga-work/e40/reco/` (hors dépôt).

## 1. Les constats

| élément | détail |
|---|---|
| inclusion | le QSF pointe le `QIP_FILE` de l'IP (`alt_e40_e_reco.qip`) |
| ports MIF | `reconfig_mif_address` **32 bits**, `read`, `waitrequest`, `readdata` **16 bits** |
| ligne 781 | `assign reconfig_mif_read = 1'b0` — MIF **inhibée** |
| MIF interne | `alt_xcvr_reconfig_mif` : `mif_stream_address/read/waitrequest/readdata` |

## 2. Le plan

1. **Éditer le wrapper local** : `enable_mif(1)` + exposer les ports `reconfig_mif_*`.
2. **Connecter** ces ports à un FSM (address/read/readdata/waitrequest).
3. **Pointer le QSF** vers le QIP local (au lieu de l'IP).
4. **Builder et tester** le loopback `0x61`.

## 3. Le contrôle négatif

- **L'assign `reconfig_mif_read = 1'b0`** est explicite dans le RTL : le flux est bien inhibé, pas
  seulement désactivé par un paramètre.
- **Le `enable_mif(0)`** du wrapper (round 44) est cohérent avec cette inhibition.
- **La copie locale** permet d'éditer sans toucher à l'installation.

## 4. Ce qui pourrait le rendre faux

- **L'assign** peut être conditionné par `enable_mif` (généré) : avec `enable_mif(1)`, il disparaît
  peut-être.
- **L'adresse MIF** fait 32 bits dans le top (pas 3) : l'espace est plus large que supposé.
- **Le flux MIF** attend peut-être une **séquence** (comme les MIF du round 37), pas un accès
  registre.

## 5. La suite

1. **Éditer le wrapper local** (`enable_mif(1)`, ports MIF exposés) et pointer le QSF dessus.
2. **Connecter** un FSM MIF et tester la lecture d'un registre PMA.
3. **Si le flux MIF exige une séquence**, rejouer la séquence générée (rounds 37-38).
