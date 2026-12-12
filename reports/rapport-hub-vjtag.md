# Le hub VJTAG est identique sur 1-3.3 et 1-3.1 (VIR 0-3 = `00/01/04/08`)

> **Le chiffre.** Les VIR **0-3** du hub VJTAG rendent **`0x00`, `0x01`, `0x04`, `0x08`** sur **1-3.3**
> **et** sur **1-3.1** — **identiques**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`hub-vjtag.json`](hub-vjtag.json).

## 1. Ce que cela dit

- Le **hub est identique** ;
- la différence **`0x00E01400`** vient donc du **contenu des VIR ≥ 8** (ou de la capture),
  **pas du hub**.

## 2. La suite

1. **Lire le VIR 8** sur 1-3.3 (déjà fait : `0x00E01400`) et le comparer au `0xA5A5` de 1-3.1.
