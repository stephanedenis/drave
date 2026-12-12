# La capture de la donnée se fait dans `ST_CHECK_CTRLLOCK` — le chemin de lecture est correct

> **Le chiffre.** Dans `alt_xreconf_basic_acq.sv` (lignes 537-560) : `ST_READ_RECONFIG_BASIC_DATA`
> lit `ADDR_XCVR_RECONFIG_BASIC_DATA` avec `master_read <= 1` ; la ligne
> `readdata_for_user <= master_readdata` y est **commentée** (c'est normal) : la capture réelle se
> fait dans **`ST_CHECK_CTRLLOCK`**, quand `state == ST_READ_RECONFIG_BASIC_DATA`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`read-capture.json`](read-capture.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. La séquence de lecture

| état | action |
|---|---|
| `ST_SET_RECONFIG_BASIC_READ` | write `RECONF_READ` au **control** (3) |
| `ST_READ_RECONFIG_BASIC_DATA` | read du **data** (5), `master_read <= 1` |
| `ST_CHECK_CTRLLOCK` | **`readdata_for_user <= master_readdata`** (capture) |

## 2. Ce que cela dit

- Le **chemin est correctement câblé** : si `0x104` revient, c'est la **valeur du registre DATA du
  basic** à cet offset.
- Donc soit le **registre DPRIO contient `0x104`**, soit le **DPRIO ne répond pas** et le basic
  renvoie un **statut/défaut**.
- `0x104` = `0x0104` : bit 8 (lock) + bit 2.

## 3. La suite

1. **Comparer `0x104`** à un registre DPRIO documenté.
2. **Vérifier que l'opération DPRIO se termine** (waitrequest) avant la capture.
