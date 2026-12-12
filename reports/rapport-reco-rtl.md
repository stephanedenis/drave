# Le RTL du contrôleur de reconfiguration est en clair — le protocole `reconfig_mgmt` décodé

> **Le chiffre.** Le répertoire `alt_e40_e_reco/alt_e40_e_reco/` contient le **RTL en clair** du
> contrôleur : `alt_xcvr_reconfig.sv` (top), `sv_xcvr_reconfig_mif.sv` (MIF),
> `alt_xcvr_reconfig_pll.sv`, `alt_xcvr_reconfig_analog.sv`, `alt_xcvr_reconfig_cal_seq.sv`,
> `alt_xreconf_uif.sv`… Le `reconfig_mgmt` est un **bus 7 bits décodé par les bits hauts**
> (`r_decode[i] = address[6:width_awa] == i`), avec un **arbitre** et un `waitrequest` ; la **MIF**
> est un **slave Avalon 3 bits**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reco-rtl.json`](reco-rtl.json) ·
> **Source** : `intelFPGA/.../alt_e40_e_reco/` (RTL en clair).

## 1. Le protocole

| élément | détail |
|---|---|
| `reconfig_mgmt` | adresse **7 bits**, read/write, readdata 32, waitrequest |
| décodage | `r_decode[i] = reconfig_mgmt_address[6:width_awa] == i` — les **bits hauts** sélectionnent l'esclave |
| `waitrequest` | `wmgmt_waitrequest[arb_count-1]` — issu de l'**arbitre** |
| `XR_STATUS_OFST` | offset de statut comparé aux bits bas |
| MIF | `sv_xcvr_reconfig_mif` : slave **3 bits**, readdata, waitrequest, done ; interface PLL (busy/err/go/type/lch/data) |

## 2. Ce que cela change

- Le contrôleur n'est **pas une boîte noire** : son RTL est en clair et montre un **bus décodé** avec
  plusieurs esclaves et un arbitre.
- Nos accès `0x61`/`0x63`/`0x22` visent peut-être un **esclave qui n'est pas celui attendu** (le
  décodage se fait sur les bits hauts, pas sur l'adresse brute).
- La **MIF** (3 bits) est un espace **distinct** — ce n'est pas là que nos adresses tombent.

## 3. Le contrôle négatif

- **Le RTL est présent et lisible** (`plain_files.txt` liste les fichiers non chiffrés) : ce n'est
  pas une supposition.
- **Le décodage par bits hauts** est explicite dans le code (`r_decode[i]`).
- **Le `waitrequest` vient de l'arbitre** : notre FSM ne vérifie pas l'arbitrage.

## 4. Ce qui pourrait le rendre faux

- **`width_awa`** n'est pas encore lu : la frontière exacte entre « sélection d'esclave » et
  « adresse interne » reste à déterminer.
- **`XR_STATUS_OFST`** et la table des esclaves ne sont pas extraits.
- **La MIF 3 bits** n'est pas encore reliée aux adresses du `mgmt_memory_map`.

## 5. La suite

1. **Lire le décodeur** (`width_awa`, `XR_STATUS_OFST`, la table des esclaves) dans
   `alt_xcvr_reconfig.sv`.
2. **Lire la MIF** (`sv_xcvr_reconfig_mif.sv`) : les 8 adresses (3 bits) et leur sémantique.
3. **Construire un accès correct** sur cette base, puis relire `tls`/`PLL locked`.
