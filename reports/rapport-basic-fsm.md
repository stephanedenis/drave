# La machine d'états du basic_acq : 16 états (verrou → LCH → offset → data)

> **Le chiffre.** `alt_xreconf_basic_acq.sv` (lignes 131-147) : **16 états** — `ST_IDLE`,
> `ST_REQ_MUTEX`, `ST_WRITE_RECONFIG_BASIC_LCH`, `ST_READ_PHY_ADDRESS`, `ST_CHECK_PHY_ADD_LEGAL`,
> `ST_SET_RECONFIG_BASIC_PADDR_MODE`, **`ST_CONFIRM_RECONFIG_BASIC_CH_LOCK`**,
> `ST_ACCESS_RECONFIG_BASIC_OFFSET_REG`, `ST_WRITE_DATA_TO_RECONFIG_BASIC`,
> `ST_SET_RECONFIG_BASIC_WRITE`, `ST_SET_RECONFIG_BASIC_READ`,
> **`ST_READ_RECONFIG_BASIC_DATA`**, `ST_CHECK_CTRLLOCK`, `ST_START_AGAIN`, `ST_RELEASE_REQ`,
> `ST_CLR_RECONFIG_BASIC_PADDR_MODE`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`basic-fsm.json`](basic-fsm.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. La séquence

`mutex` → `LCH` → lecture adresse physique → vérification → mode paddr → **confirmation du verrou** →
offset → (donnée) → write/read → **lecture de la donnée** → relâchement.

## 2. Ce que cela dit

- La **séquence est entièrement automatisée** dans le RTL : le FSM utilisateur n'a qu'à fournir
  l'**opcode**, l'**offset** et la **donnée**.
- La valeur **`0x104`** pourrait venir d'un **état** ou d'une **erreur** de cette séquence.

## 3. La suite

1. **Vérifier la confirmation du verrou** (`ST_CONFIRM`).
2. **La lecture** (`ST_READ_RECONFIG_BASIC_DATA`).
3. **L'erreur de canal physique.**
