# `RECO_READ_CAPTURE_COUNT = 3'd2` — la capture au compte 2

> **Le chiffre.** `sv_xrbasic_lif_csr.sv` : `reco_read_length_cntr` (3 bits) part de
> `RECO_READ_START_COUNT`, **décrémente**, et à **`RECO_READ_CAPTURE_COUNT = 3'd2`**,
> `reg_rwdata <= reco_rdata`. Le **`waitrequest`** du DATA reste actif tant que le compteur ≠ 0.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reco-count.json`](reco-count.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xrbasic_lif_csr.sv`.

## 1. Le mécanisme

| étape | action |
|---|---|
| départ | `reco_read_length_cntr = RECO_READ_START_COUNT` |
| décrément | à chaque cycle |
| **à 2** | **`reg_rwdata <= reco_rdata`** |
| fin | compteur = 0 |

## 2. Ce que cela dit

- La **capture se fait à un compte précis** (2) après une **latence fixe** (3 + 2 cycles).
- Le **`waitrequest`** signale la fin.
- Si notre FSM lit DATA **sans respecter ce `waitrequest`**, `reg_rwdata` est encore l'**ancienne
  valeur** (0 ou statut) — mais le basic gère normalement ce timing (`lif_waitrequest`).

## 3. Les réserves

- Le basic gère normalement le `waitrequest` : la capture **devrait** être correcte.
- Le problème est peut-être **en amont** : l'opération DPRIO ne lit pas le bon registre.
- `0x104` reste inexpliqué.

## 4. La suite

1. **Vérifier que le `waitrequest` du basic est bien respecté** par notre FSM.
2. **Vérifier que `reco_rdata` change.**
