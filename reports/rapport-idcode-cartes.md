# Les trois cartes répondent le même IDCODE (`0x029070dd`)

> **Le chiffre.** `1-3.3`, `1-3.4` et `1-3.1` répondent **`0x029070dd`** (Altera, part `0x2907`) — le
> **même IDCODE**. Le **JTAG et le tap sont sains** sur toutes.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idcode-cartes.json`](idcode-cartes.json).

## 1. Ce que cela dit

- Le **`0x00E01400`** de 1-3.3/1-3.4 **ne vient pas du tap** ;
- il vient du **hub VJTAG** ou du **design qui n'y démarre pas** ;
- le design est **le même** sur les trois cartes.

## 2. La suite

1. **Vérifier le hub VJTAG** (`scan_ir_hub`) ;
2. **Ou le démarrage du design** sur 1-3.3/1-3.4.
