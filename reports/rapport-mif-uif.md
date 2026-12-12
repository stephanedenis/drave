# Le chemin MIF réel est l'UIF (offset 12 bits + mode), pas le stream (tiré à 0)

> **Le chiffre.** Dans `sv_xcvr_reconfig_mif.sv`, l'interface `mif_reconfig_*` (3 bits) passe par
> **`inst_xreconf_uif`** (`alt_xreconf_uif`) : `user_reconfig_address/read/write/readdata/
> waitrequest/done`, puis par l'**UIF** (`uif_addr_offset` **12 bits**, `uif_mode` 0=read,
> `uif_logical_ch_addr`, `uif_go`). Les signaux **`mif_stream_address`/`read` sont tirés à 0**
> (lignes 276-277) : le stream **n'est pas** le chemin utilisé.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-uif.json`](mif-uif.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_mif.sv`.

## 1. Le chemin

| niveau | signaux |
|---|---|
| utilisateur | `mif_reconfig_address` (3 bits), `read`, `write`, `readdata`, `waitrequest`, `done` |
| UIF | `uif_addr_offset` (**12 bits**), `uif_mode` (0=read), `uif_logical_ch_addr`, `uif_go`, `uif_readdata`, `uif_busy` |
| MIF ctrl | `sv_xcvr_reconfig_mif_ctrl` (uif + stream) |
| stream | `mif_stream_address`/`read` — **tirés à 0** |
| base | `mif_base_address`/`mif_base_addr` (32 bits) |

## 2. Ce que cela change

- La MIF utilisateur passe par l'**UIF** — un **offset de 12 bits** et un **mode read/write** — pas
  par le stream (tiré à 0).
- Nos lectures d'adresses 0-3 rendent 0 parce que le vrai chemin est l'UIF : l'adresse 3 bits ne
  suffit pas.
- La séquence MIF (les records) est **un autre niveau** (le `mif_stream_*`, inutilisé ici).

## 3. Le contrôle négatif

- **Les assign `mif_stream_address = 0`** sont explicites : le stream est inactif.
- **L'UIF est instancié** avec le `user_reconfig_*` : c'est bien le chemin utilisateur.
- **L'offset 12 bits** est cohérent avec le `mgmt_memory_map` (les adresses 0-0xFFF).

## 4. Ce qui pourrait le rendre faux

- **Le protocole UIF** n'est pas encore lu (`alt_xreconf_uif.sv`) : le `go`/le `mode`/le `readdata`.
- **L'offset 12 bits** peut couvrir plusieurs espaces (PMA/PCS/base).
- **Le mode séquence** (MIF) peut être sélectionné par un autre contrôle.

## 5. La suite

1. **Lire `alt_xreconf_uif.sv`** : le protocole `user_reconfig_*` (offset, mode, go, readdata).
2. **Construire un accès** avec l'offset 12 bits et le `go`.
3. **Tester** la lecture d'un registre PMA connu.
