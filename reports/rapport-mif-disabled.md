# `enable_mif = 0` : la MIF du contrôleur est désactivée par défaut

> **Le chiffre.** Dans le RTL en clair du contrôleur (`alt_xcvr_reconfig.sv`), le paramètre
> **`enable_mif = 0`** : le service **MIF streaming est désactivé**. En revanche **`enable_direct = 1`**
> (accès *basic* direct), `enable_offset = 1`, `enable_lc = 1`. Le décodeur est
> `r_decode[i] = reconfig_mgmt_address[6:width_awa] == i`, avec `XR_STATUS_OFST` sur les bits bas.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-disabled.json`](mif-disabled.json) ·
> **Source** : `intelFPGA/.../alt_e40_e_reco/` (RTL en clair).

## 1. Les paramètres du contrôleur

| paramètre | valeur | sens |
|---|---|---|
| `enable_offset` | 1 | offset cancellation |
| `enable_lc` | 1 | LC tuning |
| **`enable_mif`** | **0** | **MIF streaming — désactivé** |
| `enable_pll` | 0 | PLL reconfig |
| `enable_direct` | 1 | **accès basic direct — actif** |
| `enable_analog`/`dfe`/`adce`/`eyemon`/`ber` | 0 | services optionnels |

## 2. La conséquence

- Nos accès **MIF** (`0x61`, `0x63`, `0x22`) tombent dans un **esclave absent/désactivé** : d'où les
  **0** constants, **quel que soit le maître** (notre FSM ou le module de l'exemple).
- L'**accès direct** (`enable_direct = 1`) est, lui, actif — c'est peut-être la voie pour lire/écrire
  le PMA sans activer la MIF.

## 3. Le contrôle négatif

- **Le paramètre est explicite** dans le RTL (ligne 39) : ce n'est pas une hypothèse.
- **Le décodeur** sélectionne les esclaves par les **bits hauts** de l'adresse : une adresse MIF non
  décodée ne peut pas répondre.
- **Le `enable_direct = 1`** montre qu'un autre chemin est ouvert.

## 4. Ce qui pourrait le rendre faux

- **Le composant du Qsys** peut avoir ses propres paramètres (pas forcément les défauts du RTL).
- **L'accès direct** a un espace d'adresses différent (`width_bwa`) — pas encore extrait.
- **`XR_STATUS_OFST`** et `width_awa` restent à déterminer.

## 5. La suite

1. **Vérifier les paramètres du composant reco** dans le Qsys (le `e40.sopcinfo` ou la génération).
2. **Activer `enable_mif`** si c'est le chemin voulu, ou **utiliser l'accès direct** (`enable_direct`).
3. **Extraire `width_awa`/`XR_STATUS_OFST`** pour construire l'adresse correcte.
