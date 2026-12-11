# Même le module de l'exemple donne 0 : le chemin MIF est mort au niveau du contrôleur

> **Le chiffre.** Avec **`user_reconfig_access` + `user_avmm_if_sm`** (le module et le state machine
> Avalon de l'exemple) intégrés dans le design e40, l'écriture du **loopback PMA** (`0x61 = 1`) puis
> la relecture donnent **`0`**. Le statut reste `0xA5A50004`. Le chemin MIF est mort **au niveau du
> contrôleur**, pas de notre FSM.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ura.json`](ura.json) ·
> **Design** : `FPGA-Stratix-V/work/e40ura` (hors dépôt).

## 1. Le dispositif

- Design `e40ura` : IP `alt_e40` P1 + contrôleur `alt_e40_e_reco` + **`user_reconfig_access`** (le
  module de l'exemple) + **`user_avmm_if_sm`** (son state machine Avalon).
- Notre FSM pilote l'`avmm` 8 bits ; le module arbitre et pilote le `reconfig_mgmt` 7 bits du
  contrôleur.
- Séquence : écrire `0x61 = 1` (loopback PMA), puis relire.

## 2. La mesure

| lecture | valeur |
|---|---|
| statut | `0xA5A50004` |
| lecture retour `0x61` | **`0x00000000`** |

## 3. Le contrôle négatif

- **Le protocole Avalon est correct** : c'est le module de l'exemple (le `user_avmm_if_sm` gère le
  waitrequest/readdata). Le zéro n'est donc pas un problème de timing de notre FSM.
- **Le même zéro** qu'avec notre FSM directe : la cause est **le contrôleur** (`alt_e40_e_reco`),
  pas le maître.
- **Ce qui reste valide** : `tls = 0` (sortie directe de l'IP) et le refclk 644 MHz vivant
  (compteur LVDS) — indépendants du MIF.

## 4. Ce qui pourrait le rendre faux

- **Le `alt_xcvr_reconfig`** : le MIF n'est peut-être pas activé ou configuré pour ces adresses
  (paramètres du Qsys).
- **L'adresse brute** du loopback n'est peut-être pas `0x61`.
- **Le contrôleur** attend peut-être un groupe de reconfig ou un canal spécifique.
- **Le bundle `reconfig_to_xcvr`** peut être mal connecté.

## 5. La suite

1. **Inspecter les paramètres du `alt_e40_e_reco`** dans le `e40.qsys`/`e40.sopcinfo` : le MIF, les
   groupes, les adresses de canaux.
2. **Tester une adresse connue** du MIF (par exemple un registre de statut du contrôleur).
3. **Si le MIF reste muet**, le PMA restera aveugle : la prochaine étape est la configuration du
   contrôleur, pas une nouvelle mesure.
