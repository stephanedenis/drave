# La MIF est en lecture seule : deux interfaces distinctes (MIF et UIF)

> **Le chiffre.** Le top `alt_xcvr_reconfig.sv` expose **`reconfig_mif_address` (32 bits)**,
> `reconfig_mif_read`, `reconfig_mif_waitrequest`, `reconfig_mif_readdata` (16 bits) — et **aucun
> `reconfig_mif_write`**. Le flux MIF est **lu**, pas écrit. Les écritures passent par l'**UIF**
> (`mif_reconfig_*`, 3 bits + read/write).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-readonly.json`](mif-readonly.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xcvr_reconfig.sv`.

## 1. Les deux interfaces

| interface | adresse | read | write | usage |
|---|---|---|---|---|
| **MIF** (top) | 32 bits | oui | **non** | lire le flux de configuration |
| **UIF** (`mif_reconfig_*`) | 3 bits | oui | oui | accès registre (LCH/OFFSET/DATA) |

## 2. Ce que cela change

- Nos tests précédents utilisaient la **MIF (read only)** pour lire des adresses — alors que
  l'accès registre est l'**UIF** (qui a read ET write).
- La MIF sert à **relire une séquence de configuration** (les records), pas à écrire des registres.
- La séquence d'écriture (LCH → OFFSET → DATA) passe par l'**UIF**.

## 3. Le contrôle négatif

- **L'absence de `reconfig_mif_write`** est explicite dans le port list : la MIF est bien read-only.
- **L'UIF instancie `user_reconfig_write`** : c'est lui qui écrit.
- **Les deux chemins sont cohérents** avec les RTL lus (rounds 49-51).

## 4. Ce qui pourrait le rendre faux

- **La MIF** peut être suffisante pour **lire** l'état (les records de statut).
- **L'UIF** peut nécessiter des paramètres (offset 12 bits, canal logique).
- **Le mode** `READ_PHY_CH` vs `READ_CH_ADD` n'est pas encore choisi.

## 5. La suite

1. **Utiliser l'UIF** (`mif_reconfig_*`) pour la séquence LCH/OFFSET/DATA.
2. **Ou lire le flux MIF** à l'adresse 0 pour vérifier les opcodes (SOM/TYPE).
3. **Comparer** les deux chemins sur un registre connu.
