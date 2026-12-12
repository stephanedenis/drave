# Le canal logique 1 rend aussi `0x2840` — ni offset ni canal ne changent la valeur

> **Le chiffre.** Avec **LCH = 1** et les offsets `0x00`, `0x04`, `0x08`, la lecture rend **`0x00002840`**
> — exactement comme avec LCH = 0. **Ni l'offset ni le canal logique ne changent la valeur.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lch1.json`](lch1.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. Ce que cela dit

- **`0x2840` est une valeur globale**, indépendante du **canal** et de l'**offset**.
- Soit un **registre de statut du contrôleur**, soit la **valeur par défaut du PMA** quand la lecture
  DPRIO n'aboutit pas.
- Le PMA peut renvoyer une valeur fixe **tant que la calibration n'est pas faite**.

## 2. La suite

1. **Chercher la signification de `0x2840`** dans le RTL (registres de statut).
2. **Vérifier la calibration/refclk.**
