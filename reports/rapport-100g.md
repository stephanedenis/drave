# Le contrôleur du 100G est identique — `0x104` n'est pas un bug du 40G

> **Le chiffre.** Le 100G (`alt_e100_e_reco/`) utilise **le même contrôleur** : `sv_xrbasic_lif_csr.sv`,
> `alt_xreconf_basic_acq.sv`, `alt_xcvr_reconfig_h.sv` avec **les mêmes constantes** de statut/verrou.
> `0x104` n'est donc **pas spécifique au 40G** ni un bug de notre design.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`100g.json`](100g.json) ·
> **Source** : `intelFPGA/.../alt_e100_e_reco/`.

## 1. Ce que cela dit

- `0x104` est le **comportement du contrôleur commun** aux deux IP.
- La valeur est produite par le **même chemin** (basic → bundle → PMA) : elle reflète soit un **statut
  du PMA**, soit le fait que l'**opération DPRIO n'a pas encore abouti**.

## 2. La suite

1. **Utiliser l'accès direct** (slot 4 = `0x20`) pour comparer.
2. **Vérifier la calibration/refclk** du PMA.
