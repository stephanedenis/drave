# La chaîne de capture complète : compteur de 6 → capture à 2, `waitrequest` sur DATA

> **Le chiffre.** `sv_xrbasic_lif_csr.sv` : **`RECO_READ_START_COUNT = 3'd6`**, décrément à chaque
> cycle, **`RECO_READ_CAPTURE_COUNT = 3'd2`** (capture de `reco_rdata` dans `reg_rwdata`), et
> `lif_waitrequest` actif pour les reads et pour le **DATA tant que le compteur ≠ 0**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reco-full.json`](reco-full.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/sv_xrbasic_lif_csr.sv`.

## 1. La chaîne

| étape | valeur |
|---|---|
| départ | compteur = **6** |
| décrément | chaque cycle |
| **capture** | à **2** → `reg_rwdata <= reco_rdata` |
| waitrequest DATA | actif tant que compteur ≠ 0 |

## 2. Ce que cela dit

- La lecture d'une donnée native dure **4 cycles** (6 → 2), puis la donnée est dans `reg_rwdata`.
- Le **`waitrequest` du DATA couvre la durée** : le basic génère correctement le timing.
- Si notre FSM **respecte le `waitrequest`**, la capture **devrait être bonne**. Le problème restant
  est donc la **valeur de `reco_rdata`** (PMA) ou le **registre cible**.

## 3. La suite

1. **Vérifier la valeur de `reco_rdata`** (PMA).
2. **Le registre cible.**
3. **Ou passer par l'accès direct.**
