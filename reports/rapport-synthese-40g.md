# Synthèse 40G : logiciel validé de bout en bout, verrou matériel identifié

> **Le chiffre.** 137 rounds de traçage : la **MIF** est activée, l'**UIF** décodé, le **slot 7**
> (`0x38`-`0x3C`) confirmé, le **GO** (`0x3A = 0x6`), le **busy au bit 8**, la **capture 6 → 2**, le
> **câblage** vérifié. Et une mesure : le PMA rend **`0x2840`** (global, indépendant du canal et de
> l'offset), **`PLL_LOCKED = 0`**.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`synthese-40g.json`](synthese-40g.json).

## 1. Ce qui est validé

| élément | état |
|---|---|
| MIF activée | ✅ |
| UIF (LCH/PCH/STATUS/OFFSET/DATA) | ✅ |
| adresse slot 7 = `0x38`-`0x3C` | ✅ |
| séquence GO `0x3A = 0x6` | ✅ |
| busy = bit 8 | ✅ |
| capture 6 → 2 | ✅ |
| offset 5 bits | ✅ |
| câblage IP ↔ contrôleur | ✅ |

## 2. Ce qui est éliminé

Standard IO, calibration logicielle, offset, canal, câblage, mode, capture, canal illégal.

## 3. La conclusion

**Le logiciel est valide de bout en bout.** Le PMA **répond** `0x2840` (statut global) et la **PLL ne
verrouille pas** (`bits 2/3 = 0`). **Le verrou est matériel.**

## 4. Le ring 5 nœuds (simulation)

Le banc `tb_ring_5b.sv` valide **7 tests** : forwarding, TTL, mauvaise destination,
**découverte `[1,2,3,4,5]`**, **anneau bouclé**, **lien coupé**, **consommation au n1** —
**reproductible** ([bilan](rapport-ring5-bilan.md), [consommation](rapport-consommation-n1.md)).

## 5. Le bus status (voie documentée)

- **Implémenté** : rend `0x00E01400` pour les adresses 0/6/7/33 — **valeur globale**, ni adresse ni
  timing.
- L'**exemple Intel** (`alt_e40_top_siv`) confirme le modèle `status_addr`/`read`/`readdata_valid`.
- **Deux voies indépendantes** (contrôleur : `0x2840`, PLL non verrouillée ; status : `0x00E01400`)
  **confirment que le PMA n'est pas prêt**.

## 6. La suite matérielle

1. **Vérifier physiquement le refclk 644 MHz** vers le PMA (AC-coupling, VCCR).
2. **Calibration PDN** (non atteignable via l'UIF).
3. **Essayer une autre carte.**
4. **Documenter `0x2840`** avec la doc des registres DPRIO.
