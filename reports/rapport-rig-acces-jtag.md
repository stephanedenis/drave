# Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2

> **Le chiffre.** **4 cartes sur 4** répondent en JTAG (`IDCODE 0x029070dd`) par les FT232H
> `1-3.1`, `1-3.2`, `1-3.3`, `1-3.4`. Le port **`1-3.2`** est resté **9 h hors service**
> (« Cannot enable. Maybe the USB cable is bad? », y compris après `reboot -f`) ; il est **revenu
> après un rebranchement physique**, sans redémarrage. L'accès est `ssh rig` —
> **`lab@10.42.0.21`**, clé `equipment-rig/secrets/id_ed25519_rig` — et non `root`/`stephane`,
> qui étaient refusés.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`rig-acces-jtag.json`](rig-acces-jtag.json) ·
> **Plan** : [`plan-4-fpga-40g.md`](../docs/implantation/plan-4-fpga-40g.md).

## 1. Le dispositif

- **Hauru → rig** : `ssh rig` (alias ajouté à `~/.ssh/config`), `lab@10.42.0.21`, clé dédiée du
  dépôt `equipment-rig` ; `StrictHostKeyChecking=accept-new`, `known_hosts` du dépôt. La
  connexion prend **≈ 17 s** (Celeron, racine NFS).
- **Le rig** : `gw-b856d`, noyau 6.12.118, racine **NFS en lecture seule**
  (`10.42.0.1:/srv/rig/images/trixie/rootfs`) + `overlayroot=tmpfs`, 2 cœurs, 7,8 Go.
- **JTAG** : OpenOCD **0.12.0**, `interface/ftdi/um232h.cfg`, `adapter speed 2000`, IRLEN 10,
  IDCODE attendu `0x029070dd`. Une commande par FT232H, sans root (OpenOCD détache `ftdi_sio`).
- **L'image** : la clé publique est **déjà** dans le rootfs publié
  (`image/keys/authorized_keys`, empreinte
  `SHA256:O6BmyUSbujT0mEALxlZB6+4+CJcaH56RST+CIsziHYo`). Aucune reconstruction n'a été
  nécessaire : l'échec initial venait du **mauvais utilisateur**, pas de la clé.

## 2. Les chiffres

| fait | valeur | source |
|---|---|---|
| Connexion | **OK** en `lab`, clé ED25519 dédiée ; `sudo -n` autorisé | `ssh rig` |
| FT232H visibles | **4** : `1-3.1`, `1-3.2`, `1-3.3`, `1-3.4` (`0403:6014`) | `lsusb -t`, sysfs |
| IDCODE JTAG | **`0x029070dd`** sur les quatre (Altera, part `0x2907`) | `scan_chain` |
| Port `1-3.2` | **HS de 13 h 30 à 22 h 49** ; revenu après rebranchement | `dmesg`, `lsusb` |
| Après `reboot -f` | **3/4** — le port 2 ne revient pas par le logiciel | `lsusb` post-reboot |
| Racine | NFS **ro** + overlay `tmpfs` ; `/tmp` 3,9 Go | `/proc/cmdline`, `df` |
| OpenOCD | 0.12.0, `um232h.cfg`, 2 MHz | `openocd --version` |

**Pourquoi les trois essais précédents échouaient.** Le rig n'accepte que **`lab`** (clé
uniquement, `AllowUsers lab`) : `root@` et `stephane@` répondaient « Permission denied
(publickey) », ce qui ressemblait à une clé absente. La clé était bonne depuis le début.

## 3. Le contrôle négatif

- **Le port 1-3.2** : le noyau voyait un dispositif qui ne s'énumérait pas (`Cannot enable`, deux
  tentatives, `attempt power cycle`, puis `unable to enumerate USB device`). Un **reboot forcé** ne
  l'a pas rétabli : ce n'était pas un état transitoire de l'hôte.
- **Le rebranchement** l'a rétabli **sans redémarrage** : c'était donc le **câble ou le contact**,
  pas le noyau ni l'image. Le contrôle négatif (3/4 pendant 9 h, reboot compris) est ce qui a
  orienté vers le matériel.
- **Les quatre autres** répondent avec le même OpenOCD et le même câble USB : la chaîne JTAG et
  l'outil ne sont pas en cause.

## 4. Ce qui pourrait le rendre faux

- **La correspondance `SP-1…SP-4` ↔ `1-3.1…1-3.4` n'est pas prouvée.** Le rig ne distingue pas
  les cartes par logiciel (même IDCODE, pas de serial FTDI) ; l'étiquette physique reste la
  seule source. « Carte 2 » désigne ici le **port USB `1-3.2`**, pas forcément l'étiquette `SP-2`.
- **Le scan JTAG ne prouve que le TAP**, pas l'état de la flash ni de la SRAM : une carte peut
  répondre et porter une image inattendue. Le contenu se lit par `USERCODE`/flash, pas ici.
- **La cause exacte (câble ou port) n'est pas isolée** : le rebranchement a suffi, mais on ne sait
  pas si le connecteur était mal enfoncé ou si le câble est marginal. Une récidive le dira.
- **La clé est dans l'image publiée**, pas dans une image reconstruite : si `make publish` est
  relancé avec un `authorized_keys` différent, l'accès change. La clé privée est hors git
  (`equipment-rig/secrets/`), sa perte impose `make keys` + reconstruction + republication.

## 5. La suite

1. **G3/G4 — le 40G** : adapter l'exemple **`alt_eth_40g_100g/40gbe`** de Quartus 21.1
   (`alt_e40_avalon_top_sv`, JTAG-to-Avalon) aux broches QSFP de la carte ; lien avec la NIC en
   observateur. Les 4 cartes sont désormais programmables.
2. **G5 — le ring 4 cartes** n'est plus bloqué par l'USB : il reste la PHY 40G et le protocole.
3. **L'image** : elle se gère par `make image` (Docker, sans root) puis `make publish`
   (**root sur Hauru**, non disponible dans cette session) ; OpenOCD et la clé y sont déjà.
