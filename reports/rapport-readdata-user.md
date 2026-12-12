# `readdata_for_user <= master_readdata` : le `0x104` vient directement du basic

> **Le chiffre.** Dans `alt_xreconf_basic_acq.sv` (ligne 559), `readdata_for_user <= master_readdata` :
> la valeur rendue à l'utilisateur est **directement** le `master_readdata` du basic (le reset la met
> à 0). Le **`0x104`** est donc la **réponse du basic**, pas un artefact du chemin utilisateur.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`readdata-user.json`](readdata-user.json) ·
> **Source** : `alt_e40_e_reco/alt_e40_e_reco/alt_xreconf_basic_acq.sv`.

## 1. Ce que cela dit

- Le **`0x104`** est la valeur que le **basic** renvoie pour ces lectures.
- Soit un **statut** (bit 8), soit une **donnée par défaut** quand le registre DPRIO n'est pas
  accessible.
- Le **DPRIO** n'est peut-être pas initialisé/calibré.

## 2. Le contrôle négatif

- **L'assignation est explicite** (ligne 559) : ce n'est pas une supposition.
- **Le reset met à 0**, donc `0x104` est bien une valeur lue, pas un défaut du registre.
- **Trois offsets différents** donnent la même valeur : c'est la réponse du basic.

## 3. La suite

1. **Inspecter `alt_xcvr_reconfig_basic`** (ce que `master_readdata` renvoie).
2. **Décoder `0x104`** (bits 8 et 2).
3. **Comparer** avec la documentation des registres PMA.
