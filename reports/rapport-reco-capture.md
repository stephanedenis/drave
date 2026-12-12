# `reg_rwdata <= reco_rdata` seulement au compte de capture `RECO_READ_CAPTURE_COUNT`

> **Le chiffre.** `sv_xrbasic_lif_csr.sv` (lignes 170-190) : `reg_rwdata <= {16'd0, reco_rdata}`
> **seulement** quand **`reco_read_length_cntr == RECO_READ_CAPTURE_COUNT`** ; sinon `reg_rwdata`
> garde sa valeur (0 au reset, ou la dernière écriture).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reco-capture.json`](reco-capture.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xrbasic_lif_csr.sv`.

## 1. La logique

| condition | action |
|---|---|
| écriture DATA | `reg_rwdata <= writedata` |
| `reco_read_length_cntr == RECO_READ_CAPTURE_COUNT` | **`reg_rwdata <= reco_rdata`** |
| sinon | garde la valeur |

## 2. Ce que cela dit

- **`0x104` n'est pas `reco_rdata`** : soit le compteur **n'atteint jamais**
  `RECO_READ_CAPTURE_COUNT` (opération DPRIO pas finie), soit la valeur vient d'ailleurs.
- Le compteur `reco_read_length_cntr` dépend de la **longueur de l'opération DPRIO**.

## 3. La suite

1. **Trouver `RECO_READ_CAPTURE_COUNT`** et la longueur de lecture.
2. **Vérifier que l'opération DPRIO se termine.**
