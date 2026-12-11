# Les MIF de reconfiguration du Qsys : séquence d'opcodes, pas accès registre

> **Le chiffre.** Le projet e40 contient trois fichiers de reconfiguration générés :
> **`reconfig_mif/alt_e40_e4x10_channel.mif`** (164 mots de 16 bits), **`alt_e40_e4x10_atxpll0.mif`**
> (12 mots) et **`db/reconfig_map_0.mif`** (128 mots de 32 bits). Ce sont des **séquences
> d'opcodes MIF** (famille, type, sections PMA-TX/RX, ATX PLL) et une **carte** de registres — pas
> des registres PMA adressables un par un.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reconfig-mif.json`](reconfig-mif.json).

## 1. Les fichiers

| fichier | taille | contenu |
|---|---|---|
| `reconfig_mif/alt_e40_e4x10_channel.mif` | 164 × 16 | **séquence MIF** du canal : `FAMILY Stratix V`, type, refclk switch, CGB PLL switch, `PMA - TX`, puis RX… |
| `reconfig_mif/alt_e40_e4x10_atxpll0.mif` | 12 × 16 | séquence MIF de l'**ATX PLL** |
| `db/reconfig_map_0.mif` | 128 × 32 | **carte** des registres de reconfiguration (groupes de 4 mots) |

## 2. Ce que cela change

- Le **flux réel** de reconfiguration est une **séquence d'opcodes** appliquée par le contrôleur,
  pas une lecture/écriture de registre PMA adressé (`0x61`, `0x63`, `0x22`).
- Nos accès `reconfig_mgmt` (adresse 7 bits) supposent un accès registre direct — c'est peut-être
  pourquoi ils rendent **0**.
- La carte (`reconfig_map_0.mif`) montre des groupes `{adresse, masque, valeur, 0}` — un mécanisme
  de configuration par masque, pas un registre simple.

## 3. Le contrôle négatif

- **Les fichiers existent et sont générés** : le Qsys a bien produit la configuration ; le
  contrôleur sait quoi appliquer.
- **Nos lectures MIF rendent 0** (rounds 18-19, 29, 33, 34, 36) : le chemin registre ne suit pas ce
  protocole.
- **Le `tls=0`** reste la mesure directe valide.

## 4. Ce qui pourrait le rendre faux

- **Le format MIF** n'est pas décodé (les opcodes, la sémantique des sections).
- **Le contrôleur** peut accepter les deux modes (registre et séquence) selon sa configuration.
- **Les adresses** `0x61/0x63` viennent du `mgmt_memory_map` (niveau Nios), pas du MIF brut.

## 5. La suite

1. **Décoder le format MIF** (les opcodes, la séquence) pour comprendre ce que le contrôleur attend.
2. **Comparer** avec un accès registre documenté du `alt_xcvr_reconfig`.
3. **Si le mode registre existe**, trouver la configuration qui l'active ; sinon, passer par la
   séquence générée.
