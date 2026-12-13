# Diagnostic physique : la fibre passe dans un sens, pas dans l'autre

> **La chaîne mesurée** : carte FPGA `QSFP1` (module **`0x06`, fibre attachée**) → **fibre** → NIC
> **SR4** (module **`0x0C`, port MPO**).
>
> | mesure | résultat |
> |---|---|
> | **FPGA → NIC** | lumière sur **2/4** (`p6p1`) et **3/4** (`p6p2`) voies |
> | **NIC → FPGA** | **0/4** voie (RX brut = 0) |
> | TX du NIC | biais laser **6–8 mA** (lasers alimentés), puissance rapportée `-inf` |
> | DDM du module FPGA | **non exposé** (biais/TX = 0) |
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`diagnostic-physique.json`](diagnostic-physique.json).

## 1. Ce que cela dit

- La fibre **transporte de la lumière dans un sens** (2–3 voies) mais **pas dans l'autre** (0 voie) ;
- les deux modules sont de **types différents** (`0x06` vs `0x0C`) ;
- le port NIC reste `Disabled` — normal en mode Ethernet sans lien.

## 2. Les actions, par ordre de coût

1. **Nettoyer et rebrancher** les connecteurs MPO des deux côtés ;
2. **Remplacer la fibre** par une **MPO-12 Type B** (croisée) connue bonne ;
3. **Aligner les types** : **AOC des deux côtés** ou **SR4 des deux côtés**.
