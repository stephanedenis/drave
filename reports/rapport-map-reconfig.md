# La carte de reconfiguration : des groupes `{adresse, masque, donnée, 0}`

> **Le chiffre.** Le fichier `reconfig_map_0.mif` (128 mots de 32 bits) se lit en **groupes de 4** :
> `{adresse/opcode, masque, donnée, 0}`. Les opcodes observés sont `0x2`, `0x8`, `0x9`, `0xA`,
> `0xB` (répété 4 fois) et `0x3F` (répété 8 fois), avec les masques `0x1FFFFE0/0x1FFFFE1` et les
> données `0x3FFF3`, puis `0x418820` et `0x10C210`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`map-reconfig.json`](map-reconfig.json) ·
> **Fichier** : `FPGA-Stratix-V/work/.../e40/db/reconfig_map_0.mif` (hors dépôt).

## 1. La structure

| mots | opcode | masque | donnée |
|---|---|---|---|
| 0-3 | `0x2` | `0x1FFFFE1` | `0x3FFF3` |
| 4-7 | `0x8` | `0x1FFFFE0` | `0x3FFF3` |
| 8-11 | `0x9` | `0x1FFFFE0` | `0x3FFF3` |
| 12-15 | `0xA` | `0x1FFFFE0` | `0x3FFF3` |
| 16-31 | `0xB` | `0x418820` | `0x10C210` (×4) |
| 32-63 | `0x3F` | `0x418820` | `0x10C210` (×8) |


## 2. Ce que cela dit

- C'est une **carte de configuration par masque**, pas une table de registres à lire.
- Les **opcodes** `0x2`-`0xB` et `0x3F` correspondent probablement aux **canaux/DPRIO** du
  contrôleur.
- Le mot 3 de chaque groupe est **toujours 0** : une constante de structure.
- Le `0x3F` (63) pourrait être un **canal global/spécial** (répété 8 fois).

## 3. Le contrôle négatif

- **La structure est régulière** (4 mots, mot 3 nul) : ce n'est pas du bruit.
- **Les opcodes sont distincts** (0x2, 0x8, 0x9, 0xA, 0xB, 0x3F) : une progression, pas une
  répétition.
- **Le lien avec les adresses MIF** `0x61/0x63` n'est pas établi : c'est la prochaine question.

## 4. Ce qui pourrait le rendre faux

- **La sémantique** des mots masque/donnée n'est pas décodée (quel champ, quelle action).
- **L'opcode 0x3F** pourrait être autre chose qu'un canal.
- **Le fichier** est une sortie d'outil (le Qsys) : sa structure peut varier avec la version.

## 5. La fin de la carte (mots 32-127)

Les **24 derniers groupes** sont **tous identiques** : opcode **`0x3F`** (63), masque `0x418820`,
donnée `0x10C210`, zéro. La carte complète compte donc **32 groupes** : un `0x2`, un `0x8`, un
`0x9`, un `0xA`, **quatre `0xB`** et **vingt-quatre `0x3F`**. Le `0x3F` (63 = 0b111111) est
probablement un **canal global** ou un **broadcast** appliqué à tous les canaux.

## 6. La suite

1. **Relier** ces opcodes/groupes au flux MIF (les sections PMA/PCS du channel.mif).
2. **Chercher le mode registre** du `alt_xcvr_reconfig` : s'il existe, la carte donne peut-être la
   correspondance.
3. **Si aucun mode registre**, rejouer la séquence MIF générée est la seule voie sans Nios.
