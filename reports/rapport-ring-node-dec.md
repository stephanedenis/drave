# Logique de décision de `ring_node` : champs et priorités

> **Le chiffre.** `ring_node.sv` (lignes 60-95) : `is_ring` = octets 12-13 `88 B5` ; **`dst =
> rx_data[135:132]`** (nibble haut de l'octet 16) ; **`ttl = [143:136]`** (octet 17) ; **`hop =
> [151:144]`** (octet 18). Décision : `!is_ring → FWD` ; `short_bad → BAD` ; `dst == 0xF → FWD` ;
> **`dst == NODE_ID → LOCAL`** ; `ttl == 0 → DROP` ; sinon FWD.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-node-dec.json`](ring-node-dec.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/ring_node.sv` (hors dépôt).

## 1. Ce que cela dit

- Le banc place `dst` en `(dst%16)*16` dans l'octet 16 → nibble **haut**, et `ring_node` lit bien le
  nibble **haut** `[135:132]` : **cohérent**.
- Mais **n5 (`dst=5`) ne consomme pas** : le bug est probablement dans la **stimulation** (séquence de
  beats ou `eop`), pas dans la décision.

## 2. La suite

1. **Tracer `dec_now` et `is_ring`** dans le banc ;
2. **Corriger la stimulation.**
