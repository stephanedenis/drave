# Base de mesure : statut + modules par cage sur les quatre cartes

> **Le chiffre.** Après restauration du design « statut + présence module » :
>
> | carte | statut | `tx_stable` | `local_fault` | module QSFP0 | module QSFP1 |
> |---|---|---|---|---|---|
> | **1-3.1** | `0xA5A501E4` | **0** | 1 | **oui** | oui |
> | **1-3.2** | `0xA5A501E6` | 1 | 1 | **oui** | oui |
> | **1-3.3** | `0xA5A50162` | 1 | **0** | non | oui |
> | **1-3.4** | `0xA5A50166` | 1 | 1 | non | oui |
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`base-mesure.json`](base-mesure.json).

## 1. Ce que cela dit

- **1-3.1 et 1-3.2 ont un module dans les deux cages** ; **1-3.3 et 1-3.4 seulement dans QSFP1** ;
- la **topologie physique est asymétrique** : deux cartes ont deux liens, deux n'en ont qu'un ;
- **1-3.1 a le TX arrêté** (`tx_stable = 0`) — à expliquer ;
- le design n'utilise que **QSFP1**.

## 2. La suite

1. **Vérifier la topologie physique** (quels cages vont où) avec l'utilisateur ;
2. **Expliquer le TX arrêté** de 1-3.1.
