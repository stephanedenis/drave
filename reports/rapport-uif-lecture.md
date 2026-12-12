# Lecture UIF : le statut est bit 6 (busy) / bit 7 (erreur), DATA = uif_readdata si !busy

> **Le chiffre.** Dans `alt_xreconf_uif.sv` (lignes 200-240) : la lecture **DATA** (`0x3C`) rend
> `uif_readdata` **seulement si `!uif_busy`** et si le mode est `READ_CH_ADD` ou `READ_PHY_CH`. La
> lecture **STATUS** (`0x3A`) rend `{{22{1'b0}}, status_reg, ...}` avec
> `status_reg = {int_status_error, uif_busy}` → **bit 6 = busy, bit 7 = erreur** (pas bit 8).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-lecture.json`](uif-lecture.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_uif.sv`.

## 1. La logique de lecture

| adresse | condition | valeur |
|---|---|---|
| `0x3C` (DATA) | `!busy` + mode `READ_CH_ADD`/`READ_PHY_CH` | `uif_readdata` |
| `0x3A` (STATUS) | toujours | `bit6 = busy`, `bit7 = erreur` |
| `0x38` (LCH) | toujours | `uif_logical_ch_addr` |
| `0x3B` (OFFSET) | toujours | `uif_addr_offset` |

## 2. L'erreur de notre FSM

- Nous vérifions le **bit 8** pour `done` — c'est le **bit 6** (`busy`), et l'erreur est le **bit 7**.
- Le statut lu valait **0** : `busy = 0` et `erreur = 0` — l'opération se termine **sans erreur**, mais
  `uif_readdata` vaut **0**.

## 3. Ce que cela dit

- Le **contrôle ne rend aucune donnée** à cet offset : soit l'offset n'est pas mappé (L2P), soit le
  canal logique 0 n'est pas le bon, soit le PMA ne fournit rien.
- La **table L2P** (`sv_xrbasic_l2p_addr`, `sv_xrbasic_l2p_rom`) mappe le canal logique vers une
  base physique (`PMA_CH1_BASE`/`PMA_CH2_BASE`) — c'est la carte des offsets à consulter.

## 4. La suite

1. **Corriger les bits** busy (6) / erreur (7) dans le FSM.
2. **Essayer les canaux 0-2** (les bases PMA).
3. **Chercher la table L2P** (offset → adresse physique).
