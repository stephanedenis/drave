# Le canal physique (PCH) ne débloque pas la lecture — toujours 0

> **Le chiffre.** La séquence UIF inclut maintenant le **canal physique** : `0x38` (LCH) = 0,
> **`0x39` (PCH) = 1**, `0x3B` (OFFSET) = `0x22`, `0x3C` (DATA) → **`0`**. Statut `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-pch.json`](uif-pch.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| lecture | valeur |
|---|---|
| statut | `0xA5A50004` |
| DATA après LCH=0, PCH=1, OFFSET=0x22 | **`0x00000000`** |

## 2. Ce que cela élimine

- **Le canal logique 0** et le **canal physique 1** ont été essayés : ni l'un ni l'autre ne débloque.
- Le problème n'est donc pas (seulement) le canal.

## 3. Les pistes restantes

- **L'offset** : `0x22` est une adresse du `mgmt_memory_map` (niveau Nios), pas forcément l'offset UIF.
- **Le mode** (`READ_CH_ADD` vs `READ_PHY_CH`) n'est pas explicitement écrit.
- **Le `done`** (statut `0x3A`) n'est pas vérifié entre les étapes.
- **Le PMA** peut ne pas répondre tant que la calibration/le refclk n'est pas prêt.

## 4. La suite

1. **Balayer des offsets simples** (`0x00`, `0x01`, `0x08`) et voir si une lecture rend non-zéro.
2. **Vérifier le statut** (`0x3A`) entre les étapes.
3. **Sinon**, passer à l'**accès direct** (slot 4 = `0x20`), qui a son propre espace.
