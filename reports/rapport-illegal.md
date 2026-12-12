# `ILLEGAL_PHYSICAL_CHNL = 3'b111` (7) — le `0x2840 & 7 = 0`, pas de canal illégal

> **Le chiffre.** `ILLEGAL_PHYSICAL_CHNL = 3'b111` (7) : les 3 bits bas de l'adresse physique à **7**
> signalent un canal illégal. **`0x2840 & 0x7 = 0`** → le canal physique **n'est pas illégal**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`illegal.json`](illegal.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. Ce que cela dit

- **Le chemin est valide** : le PMA répond `0x2840` **sans signaler d'erreur de canal**.
- Le problème restant est la **valeur elle-même** (statut global) et le **verrouillage PLL**.

## 2. La suite

1. **Conclure** : le chemin est valide, le PMA répond, la **PLL ne verrouille pas** (`bits 2/3 = 0`).
2. **La calibration** reste à faire (côté matériel).
