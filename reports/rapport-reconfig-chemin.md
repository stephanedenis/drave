# Le `user_reconfig_access` est un passe-plat + arbitre — le chemin MIF reste à corriger

> **Le chiffre.** Le module `user_reconfig_access.sv` de l'exemple (en clair) expose un Avalon-MM
> 8 bits (`avmm_*`), un second maître (`from_reconfig_master_*`), et un maître vers le contrôleur
> (`to_reconfig_mgmt_*`, 7 bits) — avec l'**arbitrage** (`rc_mgmt_busy_*`), le `busy` du
> contrôleur, et la gestion KR4/DFE. C'est un **passe-plat + arbitre**, pas un traducteur
> d'adresses.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reconfig-chemin.json`](reconfig-chemin.json).

## 1. Ce que le module fait (et ne fait pas)

- **Passe-plat** : l'adresse utilisateur (8 bits) est ramenée aux **7 bits** du MIF
  (`avmm_address[6:0]`), sans traduction.
- **Arbitre** : il gère le `busy` du contrôleur et le `grant` entre l'utilisateur et le second
  maître (`from_reconfig_master_*`).
- **Ne fait pas** : la traduction des adresses `6`/`34`/`97` du `mgmt_memory_map` — ce sont les
  adresses du **Nios**, pas du MIF brut.
- Les sorties `ctrain_*`, `dfe_*`, `user_request` concernent le KR4/l'égalisation, pas notre usage.

## 2. Ce que notre FSM fait

- Elle attaque **directement** le `reconfig_mgmt` du contrôleur (`alt_e40_e_reco`), sans arbitrage
  ni vérification du `busy`, avec un timing `waitrequest` simple.
- Les lectures et écritures rendent **0** (rounds 18-19, 29, 33, 34).

## 3. Le contrôle négatif

- **Le `reconfig_busy` du statut e40 est à 0** (bits du statut `0xA5A50004`) : le contrôleur ne
  signale pas d'occupation.
- **La sortie directe `tls = 0`** reste une mesure valide : le PMA ne verrouille pas.
- **Le module de l'exemple** montre que l'accès au MIF passe par un **arbitre** — notre accès
  direct est peut-être rejeté pour cette raison.

## 4. Ce qui pourrait le rendre faux

- **Le timing `readdata`** : le contrôleur peut exiger un `readdatavalid` ou un décalage que notre
  FSM ne respecte pas.
- **L'adresse brute** du loopback n'est peut-être pas `0x61` (le `97` du `mgmt_memory_map` est le
  niveau Nios).
- **Le `busy` du MIF** peut différer du `reconfig_busy` du statut.
- **L'arbitrage** : sans le module, l'accès peut être ignoré.

## 5. La suite

1. **Intégrer `user_reconfig_access`** dans le design e40 (l'`avmm` piloté par notre FSM, le
   `to_reconfig_mgmt` vers le contrôleur, le `busy` connecté).
2. **Comparer** les valeurs lues avec le module et sans lui.
3. **Si le MIF reste muet**, passer par le `status` bridge ou un autre chemin de reconfig.
