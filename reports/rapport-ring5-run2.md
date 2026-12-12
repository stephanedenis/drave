# Ring 5 nœuds : 5/5 **reproductible** (ré-exécution)

> **Le chiffre.** La ré-exécution du banc `tb_ring_5b.sv` donne **exactement les mêmes chiffres** :
> forwarding (`n1=1 n2=1 n3=1 n4=1`, `n5 loc=1`), TTL (`n1 drop=1`), mauvaise destination
> (`n1 drop=1 n4 drop=1`), découverte (`n1 fwd=4 n2 fwd=3 n3 fwd=3 n4 fwd=2 n5 fwd=1`), retour n5
> (`[1,2,3,4,5]`), lien coupé. **PASS reproductible.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring5-run2.json`](ring5-run2.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- Le **5/5 est stable et reproductible** : chaque exécution donne **les mêmes chiffres**.
- La simulation est **fiable** pour la suite.

## 2. La suite

1. **Terminer la consommation** au n1 ;
2. **Passer au matériel**.
