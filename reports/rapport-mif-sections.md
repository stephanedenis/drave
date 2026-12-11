# Le MIF canal couvre PMA et PCS (dont PCS10G) — une séquence, pas des registres

> **Le chiffre.** Le fichier `alt_e40_e4x10_channel.mif` (164 mots de 16 bits) est une **séquence
> d'opcodes** structurée en sections : `0-3` (famille/type/refclk/CGB PLL), `4/11/17/26`
> (**PMA-TX/RX/COM**), `28/30` (PCS PLD IF), `36/41` (PCS8G), `75/78` (PCSGEN3), **`93/118`
> (PCS10G TX/RX)**, `156/158/160` (PCS PMA IF). C'est la configuration **complète** du canal.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-sections.json`](mif-sections.json) ·
> **Fichier** : `FPGA-Stratix-V/work/.../e40/reconfig_mif/` (hors dépôt).

## 1. Les sections

| mots | section |
|---|---|
| 0-3 | Start of MIF opcode (FAMILY Stratix V), type, refclk switch, CGB PLL switch |
| 4 | **PMA - TX** |
| 11 | PMA - RX (PLL section) |
| 17 | PMA - RX |
| 26 | PMA - COM |
| 28/30 | PCS PLD IF - TX/RX |
| 36/41 | PCS8G - TX/RX |
| 75/78 | PCSGEN3 - TX/RX |
| **93/118** | **PCS10G - TX/RX** |
| 156/158/160 | PCS PMA IF - TX/RX/COM |

## 2. Ce que cela confirme

- Le **flux réel** de configuration est une **séquence** section par section (PMA puis PCS, dont le
  **PCS10G** — le PCS des 4 voies à 10,3125 Gbps).
- Nos accès **registre** (`0x61`, `0x63`, `0x22`) ne correspondent pas à ce modèle : ils rendent
  **0** depuis le début, quel que soit le maître (notre FSM ou le module de l'exemple).
- La séquence est **générée par le Qsys** : le contrôleur sait l'appliquer.

## 3. Le contrôle négatif

- **Les sections sont explicites** (les commentaires du fichier le disent) : on ne spécule pas sur
  le contenu.
- **Le PCS10G est inclus** : la configuration du PCS 40G est bien dans la séquence — un point
  d'entrée pour comprendre les réglages.
- **Le `tls=0`** reste la mesure directe valide : le PMA ne verrouille pas.

## 4. Ce qui pourrait le rendre faux

- **Le format des opcodes** au-delà des marqueurs n'est pas décodé (comment les valeurs
  s'appliquent, dans quel ordre).
- **Le mode registre** du `alt_xcvr_reconfig` peut exister sans être documenté localement.
- **La carte `reconfig_map_0.mif`** (128 mots) reste à décoder : elle contient peut-être la
  correspondance adresses/valeurs.

## 5. La suite

1. **Décoder `reconfig_map_0.mif`** (les 128 mots) — la carte des registres.
2. **Chercher le mode registre documenté** du `alt_xcvr_reconfig` (UG, ou le code de
   `user_reconfig_access`/`user_avmm_if_sm`).
3. **Si aucun mode registre** : rejouer la séquence MIF générée est la seule voie pour configurer
   le PMA/PCS sans le Nios.
