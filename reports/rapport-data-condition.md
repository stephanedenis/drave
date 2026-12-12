# La DATA n'est rendue que si `!busy` **et** mode `READ` — le `0x104` est le statut qui persiste

> **Le chiffre.** `alt_xreconf_uif.sv` (lignes 211-235) : `LADDR_XR_DATA` ne rend `uif_readdata` que
> si **`!uif_busy`** **et** si le mode est `READ_CH_ADD` (0) ou `READ_PHY_CH` (2). Sinon
> `user_reconfig_readdata` **garde sa valeur précédente** (le mot de statut `0x104`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`data-condition.json`](data-condition.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. La condition

```
if (!uif_busy) begin
  if (mode == WRITE_CH_ADD) readdata <= uif_writedata;
  else if (mode == READ_CH_ADD || mode == READ_PHY_CH) readdata <= uif_readdata;
end
```

## 2. Ce que cela dit

- Notre FSM lit DATA alors que le **mode n'est pas READ au bon moment** (ou `busy`), donc le
  `readdata` **garde le mot de statut** (`0x104`).
- **La lecture DPRIO ne se fait pas** : c'est un problème de **séquencement**, pas d'adresse.

## 3. La suite

1. **Attendre explicitement la fin** (`busy = 0` stable) avant de lire DATA.
2. **Relire le STATUS** après le GO.
