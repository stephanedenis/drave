# Le rig est accessible — 3/4 cartes en JTAG, le port USB 2 ne s'énumère plus

> **Le chiffre.** **3 cartes sur 4** répondent en JTAG (`IDCODE 0x029070dd`) par les FT232H
> `1-3.1`, `1-3.3` et `1-3.4` ; le port **`1-3.2`** échoue à l'énumération USB
> (« Cannot enable. Maybe the USB cable is bad? »), **y compris après un `reboot -f`**. L'accès
> est `ssh rig` — **`lab@10.42.0.21`**, clé `equipment-rig/secrets/id_ed25519_rig` — et non
> `root`/`stephane`, qui étaient refusés.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`rig-acces-jtag.json`](rig-acces-jtag.json) ·
> **Plan** : [`plan-4-fpga-40g.md`](../docs/implantation/plan-4-fpga-40g.md).

## 1. Le dispositif

- **Hauru → rig** : `ssh rig` (alias ajouté à `~/.ssh/config`), `lab@10.42.0.21`, clé dédiée du
  dépôt `equipment-rig` ; `StrictHostKeyChecking=accept-new`, `known_hosts` du dépôt. La
  connexion prend **≈ 17 s** (Celeron, racine NFS).
- **Le rig** : `gw-b856d`, noyau 6.12.118, racine **NFS en lecture seule**
  (`10.42.0.1:/srv/rig/images/trixie/rootfs`) + `overlayroot=tmpfs`, 2 cœurs, 7,8 Go.
- **JTAG** : OpenOCD **0.12.0**, `interface/ftdi/um232h.cfg`, `adapter speed 2000`, IPLEN 10,
  IDCODE attendu `0x029070dd`. Une commande par FT232H, sans root (OpenOCD détache `ftdi_sio`).
- **L'image** : la clé publique est **déjà** dans le rootfs publié
  (`image/keys/authorized_keys`, empreinte
  `SHA256:O6BmyUSbujT0mEALxlZB6+4+CJcaH56RST+CIsziHYo`). Aucune reconstruction n'a été
  nécessaire : l'échec initial venait du **mauvais utilisateur**, pas de la clé.

## 2. Les chiffres

| fait | valeur | source |
|---|---|---|
| Connexion | **OK** en `lab`, clé ED25519 dédiée ; `sudo -n` autorisé | `ssh rig` |
| FT232H visibles | **3** : `1-3.1`, `1-3.3`, `1-3.4` (`0403:6014`) | `lsusb -t`, sysfs |
| IDCODE JTAG | **`0x029070dd`** sur les trois (Altera, part `0x2907`) | `scan_chain` |
| Port `1-3.2` | **absent** ; `Cannot enable… Maybe the USB cable is bad?` | `dmesg` |
| Après `reboot -f` | **3/4** — le port 2 ne revient pas | `lsusb` post-reboot |
| Racine | NFS **ro** + overlay `tmpfs` ; `/tmp` 3,9 Go | `/proc/cmdline`, `df` |
| OpenOCD | 0.12.0, `um232h.cfg`, 2 MHz | `openocd --version` |

**Pourquoi les trois essais précédents échouaient.** Le rig n'accepte que **`lab`** (clé
uniquement, `AllowUsers lab`) : `root@` et `stephane@` répondaient « Permission denied
(publickey) », ce qui ressemblait à une clé absente. La clé était bonne depuis le début.

## 3. Le contrôle négatif

- **Le port 1-3.2** : le noyau voit un dispositif qui ne s'énumère pas (`Cannot enable`, deux
  tentatives, `attempt power cycle`, puis `unable to enumerate USB device`). Un **reboot forcé**
  ne le rétablit pas : ce n'est pas un état transitoire de l'hôte.
- **Les trois autres** répondent au même moment, avec le même OpenOCD : la chaîne JTAG, le
  câble USB et l'outil ne sont pas en cause pour eux.
- **Le mauvais utilisateur** est un faux négatif reproductible : `root@` et `stephane@` sont
  refusés, `lab@` passe. Sans ce contrôle, on aurait conclu « clé absente » et reconstruit une
  image pour rien.

## 4. Ce qui pourrait le rendre faux

- **La correspondance `SP-1…SP-4` ↔ `1-3.1…1-3.4` n'est pas prouvée.** Le rig ne distingue pas
  les cartes par logiciel (même IDCODE, pas de serial FTDI) ; l'étiquette physique reste la
  seule source. Si `1-3.2` est une carte du milieu de l'anneau, G3 sur deux cartes adjacentes
  peut demander un autre choix que SP-3/SP-4.
- **Le scan JTAG ne prouve que le TAP**, pas l'état de la flash ni de la SRAM : une carte peut
  répondre et porter une image inattendue. Le contenu se lit par `USERCODE`/flash, pas ici.
- **Le port 2 peut être vide** aussi bien que muni d'un mauvais câble : le noyau dit « cable is
  bad » pour les deux. La vérification est physique (reseat, autre câble, autre port du hub).
- **La clé est dans l'image publiée**, pas dans une image reconstruite : si `make publish` est
  relancé avec un `authorized_keys` différent, l'accès change. La clé privée est hors git
  (`equipment-rig/secrets/`), sa perte impose `make keys` + reconstruction + republication.

## 5. La suite

1. **G3 sur les cartes accessibles** : deux cartes adjacentes (SP-3/SP-4 si la carte du port 2
   est SP-2), `ring_phy` PRBS 4 × 10,3125 Gbps, DAC de boucle. Le 4e FTDI n'est pas nécessaire
   pour G3.
2. **Le port 2** : vérifier le câble USB de la 4e carte (le port du hub ou le câble), puis
   relancer `scan_chain`. C'est le seul blocage matériel de G5 (ring 4 cartes).
3. **L'image** : elle se gère par `make image` (Docker, sans root) puis `make publish`
   (**root sur Hauru**, non disponible dans cette session) ; pour l'instant, aucune
   modification n'est nécessaire — OpenOCD et la clé y sont déjà.
