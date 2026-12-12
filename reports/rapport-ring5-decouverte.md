# Découverte : le paquet de type 1 traverse les 5 nœuds

> **Le chiffre.** Test 4 du banc `tb_ring_5b.sv` (type 1, `dst=15`, `hop=0`) : **n1 fwd=4, n2 fwd=3,
> n3 fwd=3, n4 fwd=2, n5 fwd=1** — le paquet de **découverte** traverse les **5 nœuds**, chacun
> l'**inscrit** (`app_rew`) et le **forwarde**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring5-decouverte.json`](ring5-decouverte.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- La **découverte** fonctionne : le paquet de type 1 **traverse** les 5 nœuds et **s'accumule**.
- Le test vérifie la **traversée**, pas encore le **contenu** de la liste.

## 2. La suite

1. **Vérifier le contenu** de la liste des IDs ;
2. **Boucler l'anneau** (retour n5 → n1) ;
3. **Tester le lien coupé**.
