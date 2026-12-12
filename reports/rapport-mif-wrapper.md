# Le wrapper du contrôleur confirme : `enable_mif(0)` et ports MIF terminés

> **Le chiffre.** Le wrapper généré `alt_e40_e_reco.v` instancie `alt_xcvr_reconfig` avec
> **`enable_mif(0)`**, `enable_analog(1)`, `enable_offset(1)`, `enable_lc(1)`,
> `number_of_reconfig_interfaces(8)`. **`enable_direct` n'est pas surchargé** → il reste à **1**
> (défaut). Les ports `reconfig_mif_*` sont **terminés** (`address`/`read` non connectés,
> `readdata = 0`, `waitrequest = 0`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-wrapper.json`](mif-wrapper.json) ·
> **Source** : `intelFPGA/.../alt_e40_e_reco/alt_e40_e_reco.v`.

## 1. Les paramètres effectifs

| paramètre | valeur |
|---|---|
| `number_of_reconfig_interfaces` | 8 |
| `enable_offset` / `enable_lc` | 1 / 1 |
| `enable_analog` | 1 |
| **`enable_mif`** | **0** |
| `enable_pll` | 0 |
| `enable_direct` (non surchargé) | **1** |

## 2. Les ports MIF

```
.reconfig_mif_address      (),                          // terminé
.reconfig_mif_read         (),                          // terminé
.reconfig_mif_readdata     (16'b0000...),               // terminé à 0
.reconfig_mif_waitrequest  (1'b0)                        // terminé à 0
```

La MIF n'est pas seulement désactivée : elle est **hors du design** (les ports ne sont pas
connectés).

## 3. Ce que cela implique

- Pour utiliser la MIF, il faut **modifier le wrapper** (`enable_mif(1)`) **et connecter** les ports
  `reconfig_mif_*` (address **3 bits**, readdata **16 bits**) à un maître.
- L'**accès basic/direct** (`enable_direct = 1`) est déjà actif : c'est une alternative, avec son
  propre espace d'adresses (`width_bwa`).

## 4. Ce qui pourrait le rendre faux

- **La MIF modifiée** peut nécessiter d'autres paramètres (la PLL, les interfaces).
- **L'accès basic** n'a pas encore été exploré (l'espace `width_bwa`, les L2P).
- **Le nombre d'interfaces (8)** : la MIF doit adresser le bon canal.

## 5. La suite

1. **Modifier le wrapper** : `enable_mif(1)` + connecter les ports `reconfig_mif_*` à notre FSM.
2. **Ou attaquer l'accès basic** : lire le RTL `sv_xcvr_reconfig_basic`/`sv_xrbasic_l2p_addr`.
3. **Rejouer la séquence MIF** si l'accès direct ne suffit pas.
