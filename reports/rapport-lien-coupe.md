# Contrôle négatif « lien coupé » : PASS

> **Le chiffre.** Test 6 du banc `tb_ring_5b.sv` : `link_en = 0` coupe le retour **n5 → n1**
> (`lk_data = 0`, `lk_valid = 0`). Avec cette coupure, un paquet `dst=1` **ne revient pas** ;
> **n5 ne transmet plus** (`fwd` reste à 1, le paquet de découverte précédent). **PASS.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lien-coupe.json`](lien-coupe.json) ·
> **Banc** : `FPGA-Stratix-V/tb/tb_ring_5b.sv` (hors dépôt).

## 1. Ce que cela dit

- Le **lien coupé** est bien un **contrôle négatif** : sans le retour, le paquet **se perd** et le
  nœud **ne transmet plus**.
- La coupure est **simulée** par `link_en` (pas une coupure physique).

## 2. La suite

1. **Boucler l'anneau complet** (n5 P1 → n1 P1) ;
2. **Couvrir le lien coupé en anneau**.
