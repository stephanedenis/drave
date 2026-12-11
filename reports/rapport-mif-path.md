# Le chemin MIF est mort : l'écriture du loopback 0x61 n'est pas relue

> **Le chiffre.** Le design `e40mif` écrit le **loopback PMA** (`0x61 = 1`) via le
> `reconfig_mgmt` du contrôleur, puis le relit : la valeur lue est **`0`**. Le statut reste
> `0xA5A50004` (`tls = 0`, `lf = 1`, `ld = 0`). **Le chemin MIF ne fonctionne pas.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mif-path.json`](mif-path.json) ·
> **Design** : `FPGA-Stratix-V/work/e40mif` (hors dépôt).

## 1. Le dispositif

- `e40mif` : IP `alt_e40` P1 + FSM qui écrit `0x61 = 1` (loopback PMA) via `reconfig_mgmt`, attend,
  puis lit `0x61` et stocke la valeur (`rc_val`, exposée au VIR 9).
- Statut lu en première lecture (VIR 8).

## 2. La mesure

| lecture | valeur |
|---|---|
| statut | `0xA5A50004` |
| **lecture retour de `0x61`** | **`0x00000000`** |

## 3. Le contrôle négatif

- **L'écriture est exécutée** (le FSM tourne, round 33) mais **rien n'est relu** : le 0 n'est pas
  la valeur du loopback (qui devrait être 1), c'est **l'absence de chemin**.
- **Conséquence majeure** : toutes les lectures MIF des rounds précédents (`PLL locked = 0`,
  `signal detect = 0`, `lock to data/ref = 0`) sont **invalidées** — c'était le chemin, pas les
  valeurs.
- **Ce qui reste valide** : le `tls = 0` (sortie directe de l'IP) et le refclk 644 MHz vivant
  (compteur LVDS) — deux mesures indépendantes du MIF.

## 4. Ce qui pourrait le rendre faux

- **Le protocole MIF** : le contrôleur attend peut-être un `readdatavalid` ou un timing différent ;
  notre FSM peut lire trop tôt.
- **L'adresse** : `0x61` est l'adresse du `mgmt_memory_map` (niveau utilisateur) ; le MIF brut
  pourrait différer.
- **Le contrôleur** : le `alt_e40_e_reco` est peut-être mal configuré (le groupe de reconfig, le
  clock).
- **Le loopback** : même écrit, il ne prouverait pas la PLL TX (le TX doit être stable).

## 5. La suite

1. **Corriger le protocole MIF** : vérifier le timing `waitrequest`/`readdata` du
   `alt_xcvr_reconfig`, ou utiliser le `user_reconfig_access` (le module de l'exemple).
2. **Brancher le bridge du status** sur le contrôleur (le chemin `0x080 + raw` du status).
3. **Sans MIF fiable**, le PMA reste aveugle : la prochaine étape est le chemin de reconfig, pas
   une nouvelle mesure du PMA.
