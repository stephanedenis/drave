# Le 40G tient dans la Stratix V — 18 366 cellules, 4/4 cartes programmées, aucun lien

> **Le chiffre.** Le MAC/PCS 40GBASE-R (IP **`alt_e40_e100`**) **tient** dans la Stratix V GS D5 :
> **18 366 cellules**, 12 999 registres, **fit en 3 min 49**, 0 erreur. Le bitstream (25,1 Mo,
> évaluation limitée) se programme sur **4/4 cartes** (0 erreur). Le **lien**, lui, est **down** :
> **0/2** ports de la NIC, `physical_state Disabled`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-40g-phy.json`](ring-40g-phy.json) ·
> **Design** : `FPGA-Stratix-V/work/e40/` · **Plan** : [`plan-4-fpga-40g.md`](../docs/implantation/plan-4-fpga-40g.md).

## 1. Le dispositif

- **IP** : `alt_e40_e100` (Quartus 21.1 Standard), `MAC_CONFIG=40 Gbe`, `CORE_OPTION=MAC & PHY`,
  `PHY_CONFIG=1`, `PHY_REFCLK=1` : **4 voies × 10,3125 Gbps**, 64b/66b, refclk **644,53125 MHz**.
- **Port** : **QSFP1** (bank **B2R**), TX `J4/G4/E4/C4`, RX `K2/H2/F2/D2`, refclk **T7/T6**
  (`REFCLK1B2R`) — la même bank, donc la refclk documentée de la carte.
- **Build** : Quartus 21.1.1 Standard, device **`5SGSMD5K1F40C1`** ; ATX PLL `LCPLL_X202_Y72_N57`,
  644,53125 MHz → **5156,25 MHz** (×2 dans le CGB) → 10,3125 Gbps ; SDC : 1,551 ns / 8 ns.
- **Programmation** : OpenOCD 0.12.0, 6 MHz, `1-3.1`…`1-3.4`, SVF de **53 874 157 o**
  (md5 `54352b48…`), **20 commandes SVF, 0 erreur** par carte.
- **Réseau** : la NIC (ConnectX-3 Pro) est dans Hauru, les deux AOC vont aux extrémités de la
  boucle ; `p6p1` ↔ SP-1 P0, `p6p2` ↔ SP-4 P1 (câblage B supposé).

## 2. Les chiffres

| fait | valeur | source |
|---|---|---|
| Cellules / registres | **18 366** / **12 999** | `ring_top.map.rpt` |
| Broches | **27** / 864 (3 %) | `ring_top.fit.rpt` |
| Fit | **3 min 49**, 0 erreur | `ring_top.fit.rpt` |
| Bitstream / SVF | **25,1 Mo** / **53,9 Mo** | `ring_top_time_limited.sof`, `ring_top.svf` |
| Cartes programmées | **4/4**, 0 erreur, 20 commandes SVF | OpenOCD 6 MHz |
| Lien NIC | **0/2** : `carrier 0`, `physical_state Disabled`, `Link detected: no` | `ethtool`, `ibstat` |
| PLL | ATX, refclk **644,53125 MHz**, VCO **5156,25 MHz**, mode 40 | fit report |

**Le point qui compte.** Le 40G **n'est pas un mur de fit** : le MAC/PCS complet occupe **10,6 %**
des cellules de la D5 (18 366 / 172 600) et se place sur les broches QSFP1 de la carte, avec la
refclk de la carte. Ce qui manque n'est pas la place, c'est le **lien**.

## 3. Le contrôle négatif

- **Avant** la programmation : `p6p1` et `p6p2` sont **down** (`carrier 0`, `Disabled`).
- **Après** la programmation des quatre cartes : **identiques** — le design ne prouve pas le lien,
  et le lien ne prouve pas le design.
- **Aucun octet** n'a circulé ; aucun test de débit n'a été lancé.
- **Ce qui n'est pas mesuré** : les LEDs des cartes (non observées), le module AOC
  (`ethtool -m` demande root), les logs noyau (`dmesg` refusé). Sans ces trois lectures, la cause
  du `down` n'est pas isolée.

## 4. Ce qui pourrait le rendre faux

- **L'AOC côté NIC** : les deux ports restent `Disabled` avant **et** après ; si le module AOC n'est
  pas détecté (connecteur mal enfoncé, sens A/B, cage), le lien ne peut pas monter, même avec un
  design correct. C'est l'hypothèse la plus probable.
- **Le bitstream est en évaluation limitée** : l'IP 40G n'est pas dans la licence Quartus ; le
  SOF `_time_limited` peut cesser de fonctionner (ou être refusé) au-delà de la fenêtre
  d'évaluation. Un run de ring **durable** demandera la licence 40G ou une autre IP.
- **Le `status`/reconfig** : l'horloge `status` est désormais pilotée (125 MHz) mais l'Avalon-MM
  `status` est tiré à zéro ; si le contrôleur de reconfiguration l'exige, la calibration peut
  manquer. À vérifier avec un JTAG Avalon.
- **L'horloge client 125 MHz** : suffisante pour le lien (aucun trafic) mais **pas** pour 40 Gbps
  (256 bits × 125 MHz = 32 Gbps) ; le ring à pleine vitesse demandera 156,25 MHz.
- **Le câblage B est supposé** : `p6p2` ↔ SP-4 P1 n'est pas prouvé ; la carte programmée en P1 est
  peut-être reliée à l'autre port.

## 5. La suite

1. **Vérifier l'AOC côté NIC** : les deux connecteurs QSFP+ enfoncés (clic), le sens A/B s'il est
   marqué, et `sudo ethtool -m p6p2` (module) ; regarder les LEDs des cartes : LED0 = lanes
   deskewées, LED1 = TX stable.
2. **Ajouter le JTAG Avalon** (`altera_jtag_avalon_master`) au Qsys : lire les compteurs du MAC et
   l'état du PCS sans root, et distinguer « la carte n'émet pas » de « la NIC ne voit rien ».
3. **Puis le ring** : deux ports par carte (QSFP0 + QSFP1), forwarding P0→P1 et P1→P0, en-tête
   (TTL, src, dst), et la NIC en nœud 0. La place est là ; le lien est le verrou.

## 6. Mise à jour — deux ports et contrôleur de reconfiguration (11/12, 8 h 45)

Trois bitstreams ont été programmés sur les quatre cartes, **aucun** n'a donné de lien :

| essai | port(s) | fit | résultat |
|---|---|---|---|
| 1 | QSFP1 (B2R, T7/T6) | 3:49 | **0/2** liens |
| 2 | QSFP0 (B1R, Y7/Y6) + QSFP1 | 6:29 | **0/2** liens |
| 3 | les deux + **`alt_e40_e_reco`** | 4:13 | **0/2** liens |

Le troisième essai branche le **contrôleur de reconfiguration** constructeur sur le bus
`reconfig_to/from_xcvr` (560/368) que le Qsys laissait **ouvert** : avec les deux premiers designs, la
calibration des transceivers n'était pas pilotée. Le `reconfig_mgmt` est laissé à zéro : si le
contrôleur exige un maître Avalon-MM pour lancer l'offset cancellation, la calibration n'a pas eu
lieu. Ce point n'est pas prouvé.

**Ce qui n'est toujours pas isolé** : la NIC reste `physical_state Disabled` sur **ses deux ports**,
avant comme après les trois programmations. La lecture du module AOC (`ethtool -m`), les LEDs des
cartes et les logs noyau demandent root ou des yeux ; sans eux, « la carte n'émet pas » et « la NIC
ne voit rien » restent indiscernables. C'est le point de blocage du ring.

## 7. VJTAG — le registre d'état est en place, pas encore lisible (11/12, 9 h)

Pour lire l'état du PCS sans root, un registre d'état a été ajouté au design
(`sld_virtual_jtag`, 32 bits : marqueur `0xA5A5`, `lanes_deskewed`, `tx_lanes_stable`, fautes
locales/distantes, `reconfig_busy`). Il compile et fit (4/4 cartes).

Les lectures OpenOCD (`irscan auto0.tap 0x00C` puis `drscan` de 30 à 40 bits, et le protocole en
deux temps VIR + donnée) donnent des valeurs **partielles** — `0x5`, `0xE`, `0x6`, `0x1` — mais
**jamais le marqueur `0xA5A5`**. Un bitstream de contrôle avec la constante **`0xDEADBEEF`** ne la
retrouve pas non plus : c'est le **protocole du hub** (largeur/ordre du scan, index d'instance) qui
n'est pas maîtrisé, pas le registre. Le registre reste en place pour le prochain round.

**Ce que cela ne change pas** : la liaison 40G reste **down** (0/2 ports NIC, `Disabled`) ; les
cartes ont été laissées en deux ports (1-3.2..4) et en test VJTAG (1-3.1).

## 8. VJTAG : le protocole est craqué, la PHY 40G émet (11/12, 10 h 40)

**Le protocole.** Le hub VJTAG se lit avec l'instruction **USER1** (`0x00E`) et un DR de
**5 bits** = `(adresse << 3) | VIR`, suivi de **USER0** (`0x00C`) et d'un DR de **32 bits**. Le
registre d'identification du hub donne **m = 3, n = 2**, et le nœud VJTAG est à l'**adresse 1**
(le hub à 0). Un bitstream de contrôle `0xDEADBEEF` est relu **exactement** — le registre d'état
est donc lisible, sans root et sans yeux.

**Les états mesurés** (bits : 0 `lanes_deskewed`, 1 `tx_lanes_stable`, 2 `local_fault`,
3 `remote_fault`, 4 `reconfig_busy`) :

| carte / port | refclk | statut | lecture |
|---|---|---|---|
| 1-3.1, QSFP1 (B2R) | T7/T6 | `0xA5A50002` | **`tx_lanes_stable = 1`**, deskew 0 |
| 1-3.2, QSFP0 (B1R) | Y7/Y6 | `0xA5A50004` | TX **0**, faute locale |
| 1-3.2, QSFP0 (B1R) | AB6/AB5 | `0xA5A50004` | TX **0** |
| 1-3.2, QSFP0 (B1R) | **T7/T6** | `0xA5A50002` | **`tx_lanes_stable = 1`** |

**Ce que ça prouve.** La **PHY 40G émet sur les deux ports** (B2R avec T7/T6, B1R avec la
**refclk de la banque adjacente** T7/T6) : l'ATX PLL, le sérialiseur, les 4 voies et la refclk
644,53125 MHz fonctionnent. Les broches Y7/Y6 et AB6/AB5 ne sont **pas** alimentées par
l'oscillateur de la carte. C'est la première preuve matérielle que le 40G de la Stratix V émet.

**Ce qui manque encore** : `lanes_deskewed = 0` sur les deux cartes. La faute locale de 1-3.1 est
tombée de 1 à 0 quand le TX de 1-3.2 est monté — le RX voit donc un partenaire — mais les 4 voies
ne s'alignent pas. Pistes : ordre/polarité des voies, égalisation RX (le DAC), ou carte partenaire
mal identifiée (l'ordre des FTDI n'est pas prouvé). Le réglage `XCVR_TX_VOD 10` de l'exemple a été
ajouté, sans effet sur le deskew.

**Deux ports sur une carte** : le fit échoue — « channels with different reconfiguration
controllers cannot be placed in the same channel triplet ». Il faut **un seul contrôleur pour les
8 voies** ; le contrôleur constructeur `alt_e40_e_reco` en couvre 4, et la génération d'un
`alt_xcvr_reconfig` à 8 voies n'a pas encore donné le bon bus (le paramètre de découpage ne
s'applique pas en script).

## 9. Loopback série : la PCS ne s'aligne pas avec son propre TX (11/12, 11 h 30)

Trois tests négatifs de plus, puis le test décisif.

> **Correction (12 h 40).** Le rapport de fit du design de loopback indique
> **« Serializer Loopback : Off »** : le loopback PMA n'était **pas engagé**. Ce test est donc
> **invalide** ; il ne prouve pas que la PCS ne s'aligne pas avec son propre TX. L'hypothèse
> « la PCS n'est pas initialisée » reste une **hypothèse**, pas un fait.

- **Polarité RX inversée** (`pcs10g_rx_rx_polarity_inv = invert_enable`) : `local_fault = 1`,
  deskew 0 — la polarité d'origine est correcte.
- **Ordre des voies inversé** (TX/RX 0↔3, 1↔2) : `local_fault = 1` — l'ordre d'origine est correct.
- **`STATUS_CLK_KHZ` à 125 MHz** (la vraie horloge) : aucun changement.
- **Loopback série** : en forçant `rx_seriallpbken = {lanes{1'b1}}` dans le PMA (le TX est
  rebouclé sur le RX), le statut reste **`0xA5A50002`** : `tx_lanes_stable = 1`, mais
  **`lanes_deskewed = 0`**.

**Le verdict.** Même avec son **propre TX**, la PCS ne deskewe pas. Le câble, l'AOC et le partenaire
ne sont donc **pas la cause première** : la **PCS/MAC n'est pas initialisée**. Le bus `status`
(Avalon-MM, 16 bits d'adresse) est **tiré à zéro** dans notre design ; c'est lui qui porte la
configuration (enable RX/TX, mode PCS, resets logiciels) et les compteurs. L'exemple constructeur le
pilote par un **JTAG Avalon master** et un script. Piste suivante : un petit maître `status`
(séquence ROM) ou le JTAG Avalon constructeur, pour lire/écrire les registres de la PCS.

## 10. Le lecteur de registres `status` (11/12, 12 h 30)

Un **lecteur round-robin** a été ajouté : 8 adresses lues en boucle sur le bus `status`
(Avalon-MM, 125 MHz), et un **VJTAG à IR 3 bits** dont la valeur sélectionne le registre à lire.
La séquence hôte reste celle du VJTAG : `USER1` + DR 5 bits `(1<<3)|reg`, puis `USER0` + DR 32.

| adresse | valeur | lecture |
|---|---|---|
| `0x000` | **`0x00E01400`** | probablement le registre de version/ID |
| `0x004`, `0x100`, `0x104`, `0x400`, `0x404`, `0x800`, `0x804` | 0 | non implémentés, ou carte des registres différente |

Une **écriture de `0x3`** (bits TX/RX enable supposés) à `0x000` **ne change pas** la valeur :
le registre est probablement en **lecture seule**. Le mux **VIR=7** (statut direct
`lanes_deskewed`/`tx_lanes_stable`/fautes) lit 0 : un **bug de sélection** reste à corriger
(le VIR 7 ne sélectionne pas le statut direct). La carte des registres MAC/PCS du guide
constructeur n'est pas installée avec l'IP ; la prochaine étape est de la retrouver (ou de
balayer les adresses) pour trouver le registre d'activation.

## 11. Statut direct lu (VIR 0), version à `0x004` (11/12, 12 h 30)

Le mux VJTAG a été corrigé : le **statut direct** (`lanes_deskewed`, `tx_lanes_stable`, fautes,
`reconfig_busy`) est désormais sur le **VIR 0**, les registres du bus `status` sur les VIR 1–7.

- **VIR 0** : `0xA5A50002` — `tx_lanes_stable = 1`, `lanes_deskewed = 0`, fautes 0.
- **VIR 1** (bus `0x000`) : 0 ; **VIR 2** (bus `0x004`) : **`0x00E01400`** — le registre de
  version/ID est donc à **`0x004`**, pas `0x000` (la première lecture du round-robin semble
  perdue) ; les autres adresses lisent 0.

Le loopback série forcé (`rx_seriallpbken`) donne toujours `lanes_deskewed = 0`, mais son
**engagement n'est pas prouvé** (le rapport de fit affiche « Serializer Loopback: Off » pour le
réglage statique). La carte des registres MAC/PCS du guide constructeur n'est pas installée ; le
guide en ligne n'a pas pu être téléchargé (redirections). Prochaine étape : fixer la première
lecture du round-robin et retrouver le registre d'activation (ou balayer les adresses).

## 12. Salve d'écritures `status` : aucun lien (11/12, 12 h 50)

Deux designs d'écriture ont été testés sur le bus `status` :

1. `0x3` sur **8 adresses candidates** (`0x000`, `0x004`, `0x008`, `0x00C`, `0x010`, `0x100`,
   `0x104`, `0x108`) ;
2. `0x00E01403` (read-modify-write supposé : version + bits 0/1) sur `0x000` et `0x004`.

**Aucun lien** : les deux ports NIC restent down, `lanes_deskewed = 0`. Les statuts restent
`0xA5A50002` (une carte) ou `0xA5A50006` (les autres). La **`local_fault = 1`** observée quand les
**quatre** cartes sont en P1 s'explique par l'**absence de partenaire RX** — chaque P1 regarde le P0
du voisin, non piloté — et n'est pas attribuable aux écritures.

La **carte des registres MAC/PCS** reste inconnue : le guide constructeur n'a pas pu être
téléchargé (403 Intel, contrôle anti-robot Mouser) et n'est pas installé avec l'IP. Les écritures
n'ont donc pas de cible prouvée. Pistes : vérifier l'engagement du loopback, retrouver le guide par
une autre source, ou le contrôle physique de l'AOC côté NIC.

## 13. Pré-emphase TX + CTLE RX : toujours `ld=0` (11/12, 13 h 20)

Les assignments `XCVR_GT_TX_PRE_EMP_PRE_TAP 3` et `XCVR_GT_RX_CTLE 6` (avec `XCVR_TX_VOD 10`)
ont été ajoutés aux designs P1 et P0 ; le fit les accepte (aucune « ignored assignment »). Après
programmation de 1-3.1 (P1) et 1-3.2 (P0), le statut reste **`0xA5A50002`** : `tx_lanes_stable = 1`,
`lanes_deskewed = 0`, fautes 0. **L'égalisation ne débloque pas le deskew.**

**Le RTL des CSR de l'IP est chiffré** (`alt_e40_phy_csr.v` et d'autres modules sont des blobs
binaires) : la carte des registres MAC/PCS ne peut **pas** être extraite du RTL. Il reste le guide
constructeur (inaccessible en ligne) ou une capture du trafic de configuration d'un design de
référence. Sans elle, les écritures `status` n'ont pas de cible prouvée.

## 14. La carte des registres reste introuvable (11/12, 13 h 40)

Sources explorées, toutes négatives :

| source | résultat |
|---|---|
| `.sopcinfo` Qsys | interface `status` déclarée, **aucun registre** |
| RTL des CSR (`alt_e40_mac_csr.v`, `alt_e40_phy_csr.v`) | **chiffrés** (blobs binaires) |
| exemples constructeur | `alt_e40_packet_client` ne couvre que les registres **utilisateur** `0x10xx` |
| `user_reconfig_access` | les constantes `ADDR_PHY_LOOPBACK_SERIAL`/`ADDR_PLL_LOCKED` ne sont **pas référencées** dans le RTL ; le mapping vit dans le **firmware Nios** (hex) |
| guide PDF `ug_40_100gbe` | **403** Intel, anti-robot Mouser, Wayback renvoie du HTML |

**Conclusion** : sans le guide ou une capture de la séquence de configuration d'un design de
référence, la carte des registres est **inaccessible** et les écritures `status` restent sans cible.
La suite utile, indépendante du lien : le **forwarding de ring en simulation** (le protocole, le TTL,
la destination), puis le retour au lien quand l'AOC sera vérifié ou le guide retrouvé.

## 15. Le forwarding de ring est écrit, la simulation est bloquée par la licence (11/12, 13 h 45)

**Le RTL** `FPGA-Stratix-V/rtl/ring_node.sv` : deux canaux (P0→P1, P1→P0), store-and-forward,
en-tête **EtherType `0x88B5`** (version, src, dst, ttl, hop, seq), décision sur le premier beat
(`dst == NODE_ID` → local, `ttl == 0` → jeté, `0xF` → diffusion, sinon forward avec `ttl-1` et
`hop+1`), compteurs `fwd/drop/local/bad`.

**Le testbench** `tb/tb_ring_node.sv` : 8 cas (forward, local, ttl=0, diffusion, sens inverse,
non-ring transparent, ttl=1, trame ring trop courte). Il **compile sans erreur** avec `vlog -sv`
(Questa 2025.3).

**La simulation ne peut pas tourner** : le checkout de `intelqsimstarter` échoue. La licence Questa
Starter est **host-locked sur la MAC `b8:ca:3a:84:0e:66`**, absente de la machine (hostids actuels :
`506b4b5723b0`, `506b4b5723b1`, `64006a551b60`, `64006a551b97`). Le fichier `questa_lic.dat` avait
été renommé en `.old-…` ; le remettre en place donne « Invalid host ». Le Quartus, lui, compile
normalement (licence `6AF7_*`). **Il faut re-héberger la licence** (compte Altera) sur un hostid
actuel, ou rebrancher l'adaptateur d'origine — une action humaine.
