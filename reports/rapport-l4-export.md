# Les ports `l4_tx`/`l4_rx` du MAC sont exportés (data path du ring disponible)

> **Le chiffre.** L'IP expose `l4_tx`/`l4_rx` (l'Avalon-ST du MAC), **non exportés** dans le QSys.
> Après export : **`l4_tx`** (data/valid/sop/eop/empty + `ready`) et **`l4_rx`** (data/valid/sop/eop/
> empty/error/fcs). **Point important : `l4_rx` n'a pas de `ready`** — le MAC ne met **pas** de
> backpressure sur la réception, donc **l'hypothèse d'overflow/local fault tombe**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`l4-export.json`](l4-export.json).

## 1. Ce que cela dit

- Le **client MAC (`l4`) n'est pas la cause du lien** : le TX reste à l'**idle** (`valid = 0`) comme
  avant ;
- le design est maintenant **prêt pour le data path du ring** ;
- `l4_rx` sans `ready` **simplifie** l'intégration.

## 2. La suite

1. **Connecter `ring_node`** au `l4_tx`/`l4_rx` (data path) ;
2. **Résoudre le lien** (DAC/module).
