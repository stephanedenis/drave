# Le verrou est confirmé par `master_readdata & PHYS_LOCK_GRANTED` — bit 8 de `0x104`

> **Le chiffre.** Dans `ST_CONFIRM_RECONFIG_BASIC_CH_LOCK` (lignes 302-313) :
> `if (master_readdata & XR_DIRECT_STATUS_BITMASK_PHYS_LOCK_GRANTED)` → `ST_ACCESS_RECONFIG_BASIC_OFFSET_REG`,
> sinon **boucle d'attente**. Le **bit 8** de `0x104` (`0x100`) est donc le **verrou accordé** ; le
> bit 2 (`0x4`) est un autre indicateur.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lock-confirm.json`](lock-confirm.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. La logique

- **Verrou accordé** (`bit 8` = 1) → passage à l'**offset**.
- **Sinon** → **boucle d'attente**.
- `0x104` = `0x0104` : **bit 8 = verrou accordé**, **bit 2 = autre indicateur**.

## 2. Ce que cela dit

- Le **verrou est bien accordé** (bit 8 = 1).
- La valeur **`0x104`** lue par l'utilisateur provient donc peut-être de l'**état de verrou**, **pas de
  la donnée DPRIO** : le FSM lit le **control**, pas le **data**.

## 3. La suite

1. **Vérifier ce que le FSM lit** (control vs data).
2. **Décoder le bit 2** (`XR_DIRECT_STATUS_*`).
