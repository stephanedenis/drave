# La MIF est un flux d'enregistrements (SOM/type/data/EOM), pas un espace de registres

> **Le chiffre.** Dans `sv_xcvr_reconfig_mif_avmm.sv`, la MIF est une machine à états Avalon :
> `AV_IDLE` → **`AV_RD_HDR`** (lit l'en-tête depuis le stream) → **`AV_DEC_HDR`** (décode l'opcode)
> → **`AV_RD_DATA`** (lit la donnée) → `AV_WF_DONE`. Les **opcodes** sont `SOM=0x1`, `TYPE=0x2`,
> `EOM=0x1F`, `RC=0x3`, `CGB=0x4` ; les **types** : DUPLEX, TXPLL, RX_CHN, TX_CHN, ATX_PLL. Les
> enregistrements portent `len`, `addr` (11 bits), `data` (16 bits), `op_data`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-protocole.json`](mif-protocole.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xcvr_reconfig_mif_avmm.sv`.

## 1. La structure

| état Avalon | rôle |
|---|---|
| `AV_IDLE` | attente |
| **`AV_RD_HDR`** | lecture de l'**en-tête** depuis le stream |
| **`AV_DEC_HDR`** | décodage de l'**opcode** (SOM/TYPE/EOM/RC/CGB) |
| **`AV_RD_DATA`** | lecture de la **donnée** |
| `AV_WF_DONE` | attente de la fin |
| `AV_REC_ERR` | erreur de record |

## 2. Ce que cela change

- La MIF **n'est pas un espace de registres adressés** : c'est un **flux d'enregistrements** que le
  contrôleur lit via `stream_address`/`stream_readdata`/`stream_waitrequest`.
- Nos lectures d'adresses (0-3) rendent **0** parce que l'interface attend **un flux** (la séquence
  des fichiers `channel.mif`/`atxpll.mif`), pas des adresses de registres.
- L'**opcode `SOM`** (0x1) et **`EOM`** (0x1F) encadrent chaque enregistrement — exactement ce que
  contiennent les MIF décodées aux rounds 37-38.

## 3. Le contrôle négatif

- **Les opcodes sont explicites** dans le RTL (`OP_SOM`, `OP_EOM`…) : la structure est certaine.
- **La FSM lit l'en-tête puis la donnée** : ce n'est pas un accès aléatoire.
- **Les fichiers MIF contiennent déjà ces opcodes** (round 37 : « Start of MIF opcode », « End »).

## 4. Ce qui pourrait le rendre faux

- **Le chemin exact** entre `reconfig_mif_*` (32 bits) et `stream_*` (11 bits d'adresse) n'est pas
  encore tracé.
- **La séquence complète** (les 164 mots) doit être rejouée dans l'ordre, avec les types.
- **L'accès basic/direct** reste une alternative non explorée.

## 5. La suite

1. **Rejouer la séquence** du `channel.mif` (164 mots) via l'interface stream.
2. **Tracer** le chemin `reconfig_mif_*` → `stream_*` dans le RTL.
3. **Ou** attaquer l'accès basic/direct (`enable_direct=1`).
