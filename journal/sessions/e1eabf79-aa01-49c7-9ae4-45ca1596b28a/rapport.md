# Session e1eabf79 — Le FPGA fonctionne-t-il maintenant ?

> **Journaux :** [le jour](../../2026-12-21/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `e1eabf79-aa01-49c7-9ae4-45ca1596b28a` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-21 18:19 |
| Durée | 40.0 h |
| Tours | 24 |
| Messages | 231 |
| Appels d'outils | 380 |
| Fichiers touchés | 7 |
| Commandes | 275 |
| Sous-agents | 0 |
| Commits | 5 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — est-ce que le fpga fonctionne bien maintenant

**Tour 2** — go pour 1 HIP x8

**Tour 3** — l'ordinateur a été redémarré plusieurs fois. j'ai du forcer un reset manuel car le redémarrage ne fonctionne pas du premier coup

**Tour 4** — background job bash-11 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && zstdcat journal/sessions/b046e3ea-f5b2-45d2-b9d2-7f008f8131c6/session.v4.jsonl.zstd 2>/dev/null | grep -a -o '.\{0,400\}pcie status.\{0,600\}' | tail -8) finished [status: completed, exit code: 0]. Read its output with job_output.

**Tour 5** — vérifie sur internet les particularités de cette machine (note tes trouvailles danss le repo equipment-hauru, que tu peut consulter au préalable)

**Tour 6** — l'ordinateur a été redémarré plusieurs fois. j'ai du forcer un reset manuel car le redémarrage ne fonctionne pas du premier coup. Ça fait plusieurs essais avec redémarrage. Toujours le même comportement : écran noir au redémarrage, rien ne se passe, même aprèes plusieurs heures. Je force un power-off et rallume, là c'Est long, mais on arrive à l'os et je reviens à notre session dsh. Des idées sur  … [19 caractères tronqués]

**Tour 7** — go

**Tour 8** — exactement le même comportement. j'ai dû éteindre de force la machine pour re-redémarrer

**Tour 9** — ça bloque au bios. que peux-tu vérifier sans redémarer?

**Tour 10** — quelle touche pour le bios au démarrage

**Tour 11** — ok, la config bios est passé de pcie3 à auto, la carte graphique est configuré dans le bios sur cpu1 maintenant.

**Tour 12** — le reboot a chaud a fonctionné

**Tour 13** — diagnostic vjtag

**Tour 14** — le reboot a chaud n'a pas fonctionné. après 1h j'ai éteint et redémarré

**Tour 15** — Leds 0,5,6 clignotent à la fréquence spécifiée. Led7 correspond soit à la led orange avant led0, doit après led6. dans les deux cas elle est allumé encontinu comme les leds 1,2,3 et 4

**Tour 16** — entrée de boot temporaire

**Tour 17** — le redémarrage à chaud sur reboot=pci réussi

**Tour 18** — aspm était activé. maintenant désactivé et j'ai forcé pcie gen2

**Tour 19** — j'ai échangé la carte fpga et le raid ssd afin de voir si c'est le connecteur

**Tour 20** — Restaurer le firmware d'usine

**Tour 21** — SP-1

**Tour 22** — ça n'a pas fonctionné. en fait, c'est pire car même des redémarrages à froid ne fonctionnaient pas. J'ai retiré la carte de l'ordi et l'ai alimenté par un raiser. elle est toujours accessible par usb pour la programmation

**Tour 23** — Gen2 forcé=oui, above 4GB=oui, pour les 2 autres, ne je vois pas les options

**Tour 24** — CPU2_SLOT2 et l'écran reste noir. les ports usb ne sont pas alimentés ou initialisés (pas de lumière sur clavier et souris)

## 2. Déroulé, étape par étape

### Tour 1 — est-ce que le fpga fonctionne bien maintenant

*26 appels d'outils.* Actions notables :

- bash — Show git status and recent commits
- grep
- glob
- read
- bash — List recent FPGA session and report files
- bash — Test SSH access to FPGA rig
- bash — Search today's journal for FPGA updates
- bash — Check FPGA session report and rig network
- bash — Show FPGA mentions and ARP neighbors on rig network
- bash — Inspect recent FPGA sessions' plans
- bash — Search USB/PCIe FPGA session report for results
- bash — Search failed direct FPGA connection report
- bash — Check FTDI device and MLP test result file
- bash — Check FPGA builds and PCIe enumeration
- … et 8 autres

**Synthèse produite :**

⏵ Réponse : carte vivante en JTAG, MLP validé, PCIe et 40G encore à débloquer

**Oui pour la carte et le premier module Drave ; non pour le lien PCIe et le 40G.** Voici l'état vérifié à l'instant :

**Ce qui fonctionne**
- **Carte vivante en USB/JTAG** : FT232H `3-14` présent, `IDCODE = 0x029070dd`, `USERCODE = 0x064370fb` (c'est `otma_bringup` **2 HIP**, chargé depuis la flash au dernier démarrage).
- **Premier test matériel Drave réussi** : la tuile MLP dense `mlp_tile` (couche up, P=40, NIN=224) a tourné sur la carte — 2 210 ALM, 40 DSP, 14 M20K, compilation 3 min, programmation USB 42 s, statut `0xA55A0803` (DONE), 228 cycles, **40/40 accumulateurs int32 bit-exact** vs `expect.hex`, et le contrôle négatif diffère bien sur 1/40.
- Côté 40G (mesures du 21/12) : **4/4 cartes en loopback PMA** à `0xA5A503E3` et **3 liens DAC carte↔carte** à `0xA5A503E3` après correction d'horloge MAC/PCS à 312,5 MHz.

**Ce qui ne fonctionne pas encore**
- **PCIe : toujours pas énuméré.** Aucun endpoint `1172:00a7` dans `lspci`, le root port `a0:02.0` est absent. La machine a redémarré vers 18 h 18 et la carte a rechargé depuis la flash le bitstream **2 HIP**, que le BIOS A34 ne sait pas voir (pas de bifurcation x8x8). Le design **1 HIP x8** est prêt (`~/fpga-work/otma1hip/otma1hip.jic`, usercode `0x05D03083`) mais **pas encore gravé en flash** — c'est l'action manquante pour le PCIe.
- **Lien NIC/AOC 40G : 0/2**, toujours bloqué par le **rail QSFP à 2,68 V** côté cartes contre 3,25 V côté NIC (hors spec 3,135–3,465 V). Les AOC en boucle NIC↔NIC montent bien à 40G 2/2.
- Le rig (`10.42.0.21`) est actuellement **injoignable** depuis cette machine (`No route to host`), donc pas de mesure 40G en direct.

**Prochaine étape logique** : graver `otma1hip.jic` en flash (~24 min via SFL/JTAG) puis redémarrer pour que le BIOS voie l'endpoint x8. Veux-tu que je lance la gravure maintenant ?

### Tour 2 — go pour 1 HIP x8

*23 appels d'outils.* Actions notables :

- bash — Find previous flash procedure for 1-HIP JIC
- bash — Find SFL and quartus_pgm flash commands
- bash — Verify 1-HIP JIC and build artifacts
- bash — Locate flash commands in previous session digest
- bash — Read successful flash command and result
- bash — Read final successful flash invocation details
- bash — Check JTAG processes and SFL file availability
- bash — Verify Quartus detects the JTAG cable
- bash — Flash 1-HIP JIC via SFL JTAG programming
- bash — Check flash log after startup
- job_output
- bash — Check SFL completion and flash write progress
- bash — Check flash programming progress
- bash — Check final flash programming status
- … et 6 autres

**Synthèse produite :**

⏵ Gravure réussie : redémarrage nécessaire pour énumérer le 1-HIP

**C'est gravé : la flash contient maintenant le design 1 HIP x8 (`0x05D03083`).**

- **SFL chargé** en SRAM : 3 min 51 s, `Configuration succeeded`, 0 erreur.
- **Effacement + programme + vérification CRC** de `otma1hip.jic` : 22 min 57 s, **0 erreur / 0 warning**, `CRC verification` OK, checksum `0x6E2E40CC`, silicon ID `0x19` (5SGSMD5K1).
- Le user-code relu juste après la gravure est `0xffffffff` : normal, la carte est encore dans le design SFL et n'a pas reconfiguré le design utilisateur.
- Note mise à jour : `~/fpga-work/otma1hip/STATE.md` (log : `/tmp/flash-otma1hip-20261221-182251.log`).

**Il reste le redémarrage** pour que le BIOS configure la carte depuis la flash et énumère l'endpoint PCIe (je ne l'ai pas lancé pour ne pas couper cette session). Une fois redémarré, dis-le-moi et je vérifie :
- `lspci -Dnn | grep 1172` → doit montrer `1172:00a7` ;
- présence du root port `a0:02.0` et lien **x8 Gen2** ;
- puis test du module Drave via PCIe/USB.

### Tour 3 — l'ordinateur a été redémarré plusieurs fois. j'ai du forcer un reset manuel car le redémarrage ne fonctionne pas du prem … [8 caractères tronqués]

*94 appels d'outils.* Actions notables :

- bash — Check PCIe enumeration after reboot
- bash — Check kernel logs and CPU2 PCIe devices
- bash — Read FPGA USERCODE after reboots
- bash — Find how HIP status was read previously
- bash — Locate Nios tools and status read scripts
- bash — Inspect CPU2 PCIe root ports
- bash — Read previous successful Nios console interaction
- bash — Check sudo and CPU2 root port inventory
- bash — Find final PCIe status output in digest
- bash — Read Nios PCIe status reading method and output
- bash — Extract exact Nios console command from session logs
- bash — Parse session JSONL for working Nios command
- bash — Decompress session and extract Nios command
- bash — Read PCIe HIP status via Nios console
- … et 79 autres

**Synthèse produite :**

⏵ Bilan après redémarrages : 1-HIP chargé depuis la flash, mais lien PCIe toujours non entraîné

J'ai vérifié après tes redémarrages :

**Ce qui est bon**
- La carte démarre bien sur le **1-HIP depuis la flash** : `USERCODE = 0x05d03083` (donc la gravure est valide et la configuration à froid fonctionne ; la machine était éteinte de 20 h 42 à 23 h 14).
- USB/JTAG OK, console Nios OK, horloges présentes : `125`, `644,534`, **`CLK_PCIE1 = 99,768 MHz`**, `CLK_PCIE2 = 99,768 MHz`.
- Le fit place bien `pcie1` sur le HIP `X202_Y12` (côté droit, banques `B0R/B1R`, **voies 0-7**) — ce n'est donc pas le mauvais HIP.

**Ce qui bloque toujours**
- Aucun endpoint `1172:00a7`, et le **root port `a0:02.0` est absent** de `lspci`.
- Côté FPGA, le HIP reste à **`LTSSM = 3` (Polling.Compliance)**, `lane_act = 0`, `DL up = 0`, y compris après rechargement SRAM du 1-HIP. Le lien ne s'entraîne donc pas au POST, même avec le bon bitstream en flash.

**Trois points pour trancher** :
1. La carte est-elle toujours **directement dans `Slot1_CPU2`**, bien enfoncée, sans riser ni adaptateur ? Une refclk à 99,768 MHz arrive, mais un mauvais contact sur les voies reste possible — un ré-insertion à froid vaut le test.
2. Que veut dire « le redémarrage ne fonctionne pas du premier coup » : la machine **se bloque au reboot/POST** (écran noir), ou elle redémarre mais sans voir la carte ? Un blocage au POST avec la carte est un indice fort.
3. As-tu touché aux réglages BIOS depuis le 25/09 (date où une carte d'usine s'énumérait bien dans ce slot en x8 Gen3) : **Above 4G Decoding**, **Slot1_CPU2 activé**, **bifurcation x16** (pas x8x8), **PEG link speed Auto/Gen2** ?

Test pas cher à faire maintenant : le 1-HIP est actuellement **rechargé en SRAM** (je viens de le reprogrammer). Si tu fais un **reboot à chaud** (`sudo reboot`, sans coupure d'alimentation), la carte restera configurée avant le POST : si le root port apparaît cette fois, c'est un problème de timing de configuration ; si rien ne change ou si ça bloque encore, on regarde le slot/BIOS/la carte (et on pourra remettre une image d'usine comme contrôle, ~24 min).

### Tour 4 — background job bash-11 (bash: cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet && zstdcat journal/sessions/b046e3ea-f5 … [194 caractères tronqués]

*1 appels d'outils.* Actions notables :

- job_output

**Synthèse produite :**

⏵ Job terminé : sortie cohérente avec le constat actuel

Le job `bash-11` (recherche dans l'ancienne session) a fini. Sa sortie ne change rien au bilan : elle confirme le même état du 1-HIP (`pcie 0` : `LTSSM=3`, `lane_act=0`, `DL up=0`, pas d'endpoint `1172:00a7`) et les mêmes horloges (`125 / 644,534 / 99,768 / 99,768 MHz`).

En résumé : **la flash 1-HIP et la configuration à froid fonctionnent, mais le lien PCIe ne s'entraîne toujours pas au POST** (root port `a0:02.0` absent). J'attends tes réponses sur le slot physique, le comportement exact du reboot bloqué et les réglages BIOS pour continuer — ou tu peux tenter le reboot à chaud maintenant, le 1-HIP étant rechargé en SRAM.

### Tour 5 — vérifie sur internet les particularités de cette machine (note tes trouvailles danss le repo equipment-hauru, que tu peu … [25 caractères tronqués]

*82 appels d'outils.* Actions notables :

- bash — Locate equipment-hauru repository
- glob
- read
- bash — Inspect hardware/docs directories and git state
- bash — List hardware submodules and PH4235 migration docs
- bash — Find PCIe/BIOS docs in equipment-hauru
- bash — Read PH4235 bifurcation migration journal and script
- bash — Read motherboard hardware documentation
- bash — Read hardware index and motherboard files
- web_search
- web_fetch
- bash — Extract PCIe and BIOS settings from T7910 manual
- bash — Extract PCIe host card setup guide details
- bash — Locate system setup options in T7910 manual
- … et 20 autres

**Synthèse produite :**

⏵ Recherche web consignée dans equipment-hauru (commit `d102ed3`)

J'ai consulté le dépôt `equipment-hauru` puis fait la recherche web. La note est dans `system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`, committée localement (`d102ed3`, pas poussée). Aucune modification de la machine.

**Ce que j'ai retenu de pertinent pour le lien PCIe du FPGA**

- **Slots CPU 2** : `CPU2_SLOT1` et `CPU2_SLOT2` sont bien des PCIe 3.0 **x16 pleine largeur**, utilisables seulement avec le 2ᵉ CPU ([manuel Dell](https://dl.dell.com/topicspdf/precision-t7910-workstation_owners-manual_en-us.pdf), Table 22 ; [Dell Community](https://www.dell.com/community/en/conversations/locked-topics-desktops-general/precision-tower-7910-questions/647f7630f4ccf8a8de439ddf)). Dans ta config, `CPU2_SLOT1` = root port `a0:02.0` (donc pas besoin de bifurcation pour un endpoint x8), tandis que `CPU2_SLOT2` porte la carte 4× M.2 en **x4x4x4x4** (`a0:03.0`…`.3`).
- **Root ports cachés** : Dell documente `BIOS.IntegratedDevices.PCIRootDeviceUnhide` : « *If set to Enabled, root ports of all the empty slots will be accessible to the BIOS and OS* » ([référence iDRAC Dell](https://dl.dell.com/topics/idrac_3.36.36.36_racadm_ar_referenceguide/en-us/guid-3476edcc-451b-4f5d-bbf3-4e430fbd1ac4.html)). Donc l'absence de `a0:02.0` signifie que le BIOS considère le slot comme vide faute d'endpoint entraîné au POST — ce n'est pas une preuve que le slot ou la carte est mort. Le T7910 n'a pas d'iDRAC, mais ça confirme la logique des BIOS Dell.
- **Options BIOS à vérifier (F2)** documentées dans le manuel T7910 :
  - `Memory Map IO above 4GB` : **Disabled par défaut** → à passer **Enabled** ;
  - `PCI MMIO Space Size` : **Small par défaut** → essayer **Large** (le BAR0 du design 1-HIP fait encore 256 Mo) ;
  - `Fastboot` : **Thorough par défaut** → ne pas laisser en Minimal, qui saute des étapes de compatibilité ;
  - `Engineering Configurations` : `ASPM` (**Disabled** pour un essai) et `Pcie LinkSpeed` (**Gen2** ou Auto) ;
  - `Primary Video Slot` : Auto par défaut ; `SERR Messages` ; `Miscellaneous devices → Enable PCI Slot` ;
  - `System Information → PCI Information` : à regarder au POST pour voir si le FPGA y apparaît.
- **Bugs connus du BIOS A34** : la dernière version date de novembre 2020 et ne corrige que BitLocker ([page A34 archivée](http://web.archive.org/web/20250829031426/https://www.dell.com/support/home/en-us/drivers/driversdetails?driverid=x06mw)). Des utilisateurs Dell rapporte
… [1137 caractères tronqués]

### Tour 6 — l'ordinateur a été redémarré plusieurs fois. j'ai du forcer un reset manuel car le redémarrage ne fonctionne pas du prem … [299 caractères tronqués]

*6 appels d'outils.* Actions notables :

- bash — Check boot history and PCIe state after cold boot
- bash — Read FPGA USERCODE after cold boot
- bash — Cross-check T7910 BIOS notes and current firmware
- bash — Check boot durations and safe_idle bitstream availability
- bash — Inspect current boot log timing clues
- bash — Locate safe_idle or other test bitstreams for SRAM test

**Synthèse produite :**

⏵ Analyse du blocage au reboot à chaud et pistes BIOS

Oui — et `wtmp` confirme le schéma : arrêt propre à **09:10**, puis **aucun boot enregistré avant 11:53** (ton power-on), soit 2 h 43 de « rien ». À l'instant, après le boot à froid : `USERCODE = 0x05D03083` (le 1-HIP se charge bien de la flash), toujours aucun endpoint `1172:00a7` ni root port `a0:02.0`.

**Hypothèse principale : le FPGA déjà configuré au reboot à chaud bloque le POST**
- Au reboot à chaud, la carte garde sa configuration **SRAM** (le 1-HIP) et présente son Hard IP PCIe — mais le lien ne s'entraîne pas (`LTSSM=3 Polling.Compliance`). Le BIOS A34 peut alors rester bloqué sur l'initialisation/l'entraînement de ce root port (écran noir).
- Au boot à froid, la carte se reconfigure depuis la flash ; le BIOS « passe » (quitte à attendre longtemps) et l'OS démarre — mais sans root port, ce qui est cohérent avec un BIOS qui ne voit pas d'endpoint valide.
- C'est aussi ce qui expliquerait pourquoi **avant l'installation de la carte** les redémarrages passaient en ~2 min (ex. 9/12).

**Deux autres pistes connues du T7910/A34**
1. **Bug d'auto-détection vidéo du BIOS A34** : plusieurs fils Dell décrivent un écran noir au reboot avec certains GPU, contourné en forçant `Primary Video Slot` (au lieu d'`Auto`). Sur ta machine, la Quadro d'affichage `03:00.0` est sur `SLOT 2` → régler `Video → Primary Video Slot = SLOT 2: VGA Compatible`.
2. **Ressources PCIe/MMIO ou NVRAM coincé** : le BIOS A34 a par défaut `Memory Map IO above 4GB = Disabled`, `PCI MMIO Space Size = Small`, et le design 1-HIP a un **BAR0 de 256 Mo** ; des fils Dell montrent aussi qu'un reset CMOS par jumper débloque un POST coincé après changement de carte.

**À faire au prochain boot à froid (power-off/on puis F2 pendant le long POST)**
- `System Information → PCI Information` : voir si le FPGA y apparaît au POST.
- `Video → Primary Video Slot` = **SLOT 2** (pas Auto).
- `System Configuration` : `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, vérifier `Enable PCI Slot`.
- `POST Behavior` : `Fastboot = Thorough`.
- `Engineering Configurations` : `ASPM = Disabled`, `Pcie LinkSpeed = Gen2` (le design est Gen2).
- `System Logs → BIOS events` : voir s'il y a des erreurs PCIe.
- Sauvegarder et quitter (ça déclenche le reboot-test). Si le reboot passe, on regarde `lspci` ; s'il bloque encore, power-on comme d'habitude.

**Test décisif pour distinguer « FPGA » de « BIOS/NVRAM »**
Je peux charger en SRAM un bitstream **
… [487 caractères tronqués]

### Tour 7 — go

*1 appels d'outils.* Actions notables :

- bash — Program no-PCIe test bitstream into FPGA SRAM

**Synthèse produite :**

⏵ Bitstream sans PCIe chargé en SRAM (USERCODE `0x02b75fef`)

C'est fait : la carte tourne maintenant en SRAM sur **`mlp_tile_test`** (aucun Hard IP PCIe), programmé en 42 s, `USERCODE = 0x02b75fef`.

**À faire maintenant** : un **seul reboot à chaud** (`sudo reboot`, sans coupure d'alimentation).

- **Si le reboot va au bout** → c'était bien la présence du Hard IP PCIe du 1-HIP (configuré en SRAM) qui bloquait le BIOS au POST. La carte reste sur le design sans PCIe après le reboot ; je pourrai recharger le 1-HIP par JTAG sans coupure.
- **Si l'écran reste noir** → force un power-off/on comme avant (la flash rechargera le 1-HIP) et dis-le-moi : le problème sera côté BIOS A34/NVRAM/vidéo, et on passera par `Primary Video Slot = SLOT 2` puis, si besoin, le reset CMOS par jumper.

Dis-moi ce que donne ce reboot.

### Tour 8 — exactement le même comportement. j'ai dû éteindre de force la machine pour re-redémarrer

*20 appels d'outils.* Actions notables :

- bash — Check boot history and FPGA state after forced power cycle
- bash — Check user journal around previous shutdown/reboot
- bash — Inspect readable logs and failed services
- bash — Check kernel command line and reboot configuration
- bash — Inspect prior user session shutdown messages
- bash — Check log freshness and dmesg permissions
- bash — Read previous boot journal end via sudo popup
- bash — List system boots and inspect last timestamps
- bash — Search FPGA board docs for configuration/reconfiguration behavior
- bash — Inspect configuration scheme and safe_idle notes
- bash — Search board documentation for CPLD and configuration details
- bash — Search Storey Peak docs/BOM for CPLD and configuration reset logic
- bash — Search reference design for nCONFIG/CPLD mentions
- bash — Inspect QSF configuration scheme and nCONFIG pin usage
- … et 6 autres

**Synthèse produite :**

⏵ Bilan du test sans PCIe : piste BIOS/arrêt système, pas le Hard IP FPGA

Le test est concluant sur un point : **ce n'est pas le Hard IP PCIe du FPGA qui bloque le reboot à chaud.** La carte tournait bien sur le design sans PCIe (SRAM conservée au reboot, comme le documente `safe_idle`), et le redémarrage a quand même tourné au noir.

J'ai aussi lu le journal système du boot précédent (popup sudo) et `wtmp` :
- la session KDE s'arrête proprement à **13:08:18** (`Reached target Shutdown`) ;
- systemd enchaîne l'arrêt des services et le démontage (`Unmounting /boot/efi, FastNVMe, /var/lib/docker…`) jusqu'à **13:08:21**, puis le journal s'arrête (journald est coupé avant le démontage — c'est normal, donc ça ne prouve pas où ça bloque) ;
- **aucun nouveau boot n'est enregistré avant ton power-on de 13:16:35**. La machine n'atteint donc jamais le noyau suivant : le blocage est entre la fin de l'arrêt OS et le POST, pas dans l'OS utilisateur.

**Trois causes restantes, par ordre de probabilité**

1. **Bug BIOS A34 / état NVRAM ou auto-détection vidéo** : écran noir au reboot, sans nouveau boot ; c'est le symptôme décrit sur les forums Dell pour A34 (contournement : forcer `Primary Video Slot`, ou reset CMOS par jumper). Le test sans PCIe ne l'exclut pas.
2. **Blocage systemd pendant le démontage / `systemd-shutdown`** (btrfs/HDD/Docker/NFS) : invisible dans le journal puisque journald s'arrête avant. Un `reboot -ff` (sans arrêt ordonné) le distinguerait.
3. **Méthode de reset noyau (ACPI/EFI) ou présence physique de la carte** (et non son PCIe) : moins probable, mais non éliminé.

**Prochain test décisif, le plus utile : passer par le BIOS**
Au prochain boot à froid : power-on, marteler **F2** pendant le long POST, puis :
- vérifier `System Information → PCI Information` (le FPGA y apparaît-il ?) ;
- régler `Video → Primary Video Slot = SLOT 2` (la Quadro `03:00.0`, en `SLOT 2: VGA Compatible`), pas `Auto` ;
- `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough` ;
- `Engineering Configurations` : `ASPM = Disabled`, `Pcie LinkSpeed = Gen2` ;
- regarder `System Logs → BIOS events`;
- puis **Save & Exit** (ça fait un reboot depuis le BIOS).
  - **S'il redémarre jusqu'à l'OS** → le BIOS et le POST fonctionnent ; le blocage est dans l'arrêt systemd/noyau. On teste alors `sync; sudo systemctl reboot -ff` pour sauter l'arrêt ordonné.
  - **S'il reste noir après Save & Exit** → c'est bien le BIOS/la carte mère au warm reset ; on pas
… [280 caractères tronqués]

### Tour 9 — ça bloque au bios. que peux-tu vérifier sans redémarer?

*15 appels d'outils.* Actions notables :

- bash — Check current boot, PCIe, and FPGA state
- bash — Check firmware-attributes, WMI, EFI variables, boot entries
- bash — Check firmware, EDAC, pstore and thermal logs
- bash — Inspect EFI boot variables without root
- bash — Check AER error counters and RTC/time state
- bash — Check running containers, VMs, failed units
- bash — List all EFI variable names without root
- bash — Collect root-only dmesg, pstore, and DMI diagnostics
- bash — Check boot entries and filesystem layout
- bash — Inspect Dell/AMI EFI state variables
- bash — Inspect systemd-boot and ePSA diagnostic EFI variables
- bash — Check loader EFI variables and ESP mount options
- bash — Check network, services, GPU and sensors state
- bash — Check failed service reasons
- … et 1 autres

**Synthèse produite :**

⏵ Bilan de ce qui a été vérifié sans redémarrer

J'ai fait le tour de tout ce que la machine expose depuis l'OS. **Rien ne pointe vers un problème logiciel côté Linux**, et plusieurs pistes sont éliminées.

**Vérifié**
- **Carte FPGA** : JTAG OK, `USERCODE = 0x05D03083` (le 1-HIP est bien rechargé depuis la flash après le power-cycle), toujours aucun endpoint `1172:00a7` ni root port `a0:02.0`.
- **État EFI/boot** : `BootCurrent = Boot0000` (openSUSE Boot Manager), `BootOrder` normal, **pas de `BootNext`**, `OsIndications = 0`, `SecureBoot = 0`; `LoaderEntrySelected` et `LoaderEntryDefault` pointent sur `openSUSE-Tumbleweed-7.3.0-1-default-18.conf`; `BootAfterBiosUpdate = 0`, `LastModeState = 0`. Aucun drapeau UEFI résiduel n'envoie au BIOS ou sur une mauvaise entrée.
- **Mémoire / matériel** : ECC **0 erreur** (CE et UE) sur les 4 MC, **aucun compteur AER** non nul, `/sys/fs/pstore` vide (aucun panic/oops enregistré), RTC à l'heure, pas de VM ni conteneur Docker en cours, `exportfs` vide.
- **Logs** : `dmesg` du boot courant propre côté PCIe/ACPI (seulement `LNXCPU:14` non défini et `iTCO_wdt` désactivé par le BIOS, anodin). Dernier boot `13:16:35`; arrêt précédent : session arrêtée proprement à `13:08:18`, systemd jusqu'aux démontages à `13:08:21`, puis **aucun boot enregistré avant ton power-on de 13:16:35**. Les journaux s'arrêtent au moment où journald est coupé avant les démontages (normal, y compris sur les boots réussis) — donc ils ne permettent pas de voir où ça bloque après `13:08:21`.
- **ePSA** (`DIAGEEPROM_VAR`) : uniquement de vieux messages (« ePSA quick test pass », ventilateurs HDD 2/3 trop rapides, « No Hard Drive detected »), rien sur le PCIe ou le BIOS.
- **Services en échec au boot** : `smartd` (timeout au démarrage ~2 min 25) et `drkonqi-coredump-processor` (timeout ~5 min) — cela peut expliquer une partie de la lenteur du boot à froid, mais pas le blocage au BIOS.

**Ce que je ne peux pas vérifier sans redémarrer**
- **Les valeurs actuelles du BIOS** : `Primary Video Slot`, `Memory Map IO above 4GB`, `PCI MMIO Space Size`, `Fastboot`, `ASPM`, `Pcie LinkSpeed`. Le T7910 n'a **pas d'iDRAC**, pas de `dell-wmi-sysman` ni de `/sys/class/firmware-attributes`, et `fwupd` indique que les capsules UEFI ne sont pas disponibles — ces réglages ne sont lisibles que dans l'écran F2.
- La présence du FPGA dans `System Information → PCI Information` et le journal `BIOS events`.
- Le comportement du warm reset lui-même, et l'effet de la **présence ph
… [998 caractères tronqués]

### Tour 10 — quelle touche pour le bios au démarrage

**Synthèse produite :**

⏵ Réponse : touche d'accès au BIOS du T7910

**F2** pendant le POST (logo Dell), en martelant la touche dès la mise sous tension — comme le démarrage à froid est long, tu as normalement le temps de la presser plusieurs fois.

Pour mémoire : **F12** ouvre le menu de démarrage / les diagnostics ePSA (le manuel Dell T7910 donne F2 pour le System Setup).

### Tour 11 — ok, la config bios est passé de pcie3 à auto, la carte graphique est configuré dans le bios sur cpu1 maintenant.

*3 appels d'outils.* Actions notables :

- bash — Check boot history and PCIe enumeration after BIOS change
- bash — Read FPGA USERCODE and CPU2 root ports
- bash — Check display GPU and DRM state

**Synthèse produite :**

⏵ Contrôle après les changements BIOS : FPGA toujours non énuméré

J'ai vérifié après ton passage dans le BIOS :
- Boot à **14:47:22**, `USERCODE = 0x05D03083` (le 1-HIP est bien chargé depuis la flash), JTAG/USB OK.
- **Toujours aucun endpoint `1172:00a7` ni root port `a0:02.0`** dans `lspci` : les deux changements BIOS n'ont pas (encore) débloqué le lien PCIe du FPGA.
- `nvidia-smi` voit toujours les deux Quadro normalement.

**Effet attendu de tes changements**
- `Pcie LinkSpeed = Auto` est le bon réglage : forcer Gen3 face à un endpoint Gen2 n'est pas idéal, Auto laisse la négociation se faire.
- `Primary Video Slot` sur CPU1 (`SLOT 2`, la Quadro `03:00.0`) est exactement le contournement connu du bug d'auto-détection vidéo du BIOS A34 : c'est probablement ce qui règle l'écran noir au reboot.

**Question importante** : après ces changements, **est-ce que le reboot à chaud passe maintenant**, ou as-tu encore dû forcer un power-off ? `wtmp` montre un arrêt à `14:37:56` et le boot à `14:47:22` (9 min d'écart) : ça peut être le temps passé dans le BIOS puis un Save & Exit réussi, ou un blocage de plus suivi d'un power-cycle.

S'il faut encore avancer côté FPGA, les réglages BIOS restants à vérifier sont :
- `Memory Map IO above 4GB = Enabled`
- `PCI MMIO Space Size = Large`
- `Fastboot = Thorough`
- `Engineering Configurations → ASPM = Disabled`
- et surtout `System Information → PCI Information` : **le FPGA y apparaît-il pendant le POST ?** (s'il n'y apparaît pas, le BIOS ne voit toujours pas d'endpoint au POST ; si oui, on regarde la ressource/BAR).

### Tour 12 — le reboot a chaud a fonctionné

*6 appels d'outils.* Actions notables :

- bash — Confirm successful warm reboot and check PCIe state
- bash — Read FPGA USERCODE after warm reboot
- bash — Read end of T7910 research note before update
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/equipment-hauru/system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`
- bash — Commit the BIOS reboot fix addendum

**Synthèse produite :**

⏵ Reboot à chaud réglé : correctif consigné dans equipment-hauru

Parfait — cela confirme le diagnostic : le blocage n'était **pas le Hard IP PCIe du FPGA**, mais le **BIOS A34** (auto-détection vidéo + `Pcie LinkSpeed` forcé en Gen3). Le passage à `Primary Video Slot = CPU1` et `Pcie LinkSpeed = Auto` a levé l'écran noir au reboot à chaud.

J'ai ajouté la conclusion à la note `equipment-hauru` et committé (`a7f5484`) : `system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`.

**État FPGA actuel (vérifié à 14:57)** : toujours aucun endpoint `1172:00a7` ni root port `a0:02.0` ; la carte est en `USERCODE = 0x05D03083` (1-HIP chargé depuis la flash), USB/JTAG OK.

Maintenant que le reboot à chaud fonctionne, on peut itérer proprement (chargement SRAM → reboot → observation, sans power-off). Pour le lien FPGA, prochaines pistes dans l'ordre :
1. **Vérifier les réglages BIOS restants** et surtout `System Information → PCI Information` : le FPGA y apparaît-il au POST ? (`Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough`, `ASPM = Disabled`).
2. **Réduire le BAR0** du 1-HIP de 256 Mo à 64 Ko et recompiler (le BIOS T7910 a des limites MMIO ; c'est aussi la recommandation déjà notée dans `projet-pcie-x1.md`).
3. **Test matériel de contrôle** : essayer la carte dans un autre slot électrique (par ex. `SLOT3`, x4 électrique, libre côté CPU1) — si elle s'énumère en x4 Gen2 là, le problème est propre à `CPU2_SLOT1`/BIOS ; sinon c'est le design ou la carte (contacts/lanes).
4. Vérifier éventuellement la présence/le niveau de `PERST#` et le verrouillage de la PLL du HIP via un petit design de diagnostic VJTAG si le lien ne s'entraîne toujours pas.

Dis-moi si tu veux que je prépare la réduction du BAR0 ou le design de diagnostic VJTAG.

### Tour 13 — diagnostic vjtag

*31 appels d'outils.* Actions notables :

- bash — Find existing VJTAG RTL in FPGA repo
- bash — List FPGA repo structure and diagnostic designs
- bash — List local FPGA work directories and tests
- bash — Read mlp_tile_test VJTAG design and config
- bash — Read existing VJTAG RTL examples
- bash — Inspect other VJTAG project files and testbench
- bash — Find VJTAG protocol commands in FPGA session digest
- bash — Inspect mlp test artifacts and SLD info
- bash — Search earlier VJTAG command examples in bringup session
- bash — Read VJTAG calibration details from session digest
- bash — Inspect 1-HIP project and Qsys system module ports
- bash — Read system.v port list and pcie1 instantiation
- bash — Check project file references and preload hack location
- bash — Inspect VJTAG multi-node scan commands from FPGA session
- … et 17 autres

**Synthèse produite :**

⏵ Diagnostic VJTAG chargé en SRAM : prêt pour un reboot à chaud

Le design `pcie_vjdiag` est compilé (359 ALM, 0 HSSI, 0 PCIe), programmé en SRAM en 42 s et la sonde VJTAG répond (hub DR 5 bits, `VIR2 = 0xCAFEBABE`). `USERCODE = 0x025c57be`, la flash reste sur le 1-HIP (`0x05D03083`).

**Mesure de base (avant reboot)**
- `PCIE1_PERSTN` et `PCIE2_PERSTN` sont **hauts** (bits 0 et 1 = 1), aucun front ni passage bas depuis la configuration.
- `CLK_PCIE1` et `CLK_PCIE2` sont **actives** : compteurs de transitions `0x0019c95e` / `0x0019c9aa` (≈ 1,69 M, cohérent avec ~781 k transitions/s × 2,2 s).
- Heartbeat 125 MHz : `clk125_ticks = 0x0001027c`.

**À faire maintenant : un seul reboot à chaud** (`sudo reboot`), **sans coupure d'alimentation** — sinon la flash rechargerait le 1-HIP et le diagnostic SRAM serait perdu.

Au retour, je relis le banc VJTAG pour voir :
- quelles broches `PERSTN` ont réellement togglé (AB28 vs AC28) et la durée du reset ;
- si les refclk PCIe restent actives pendant le reset ;
- si la SRAM du FPGA a bien survécu au reboot à chaud (heartbeat + `USERCODE`).

Dis-moi quand c'est redémarré.

### Tour 14 — le reboot a chaud n'a pas fonctionné. après 1h j'ai éteint et redémarré

*17 appels d'outils.* Actions notables :

- bash — Check boot history and FPGA state after failed warm reboot
- bash — Inspect previous session end and failed units
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/equipment-hauru/system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`
- bash — Commit correction that warm reboot is not fixed
- bash — Read LED pin and IO standard assignments
- edit `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sv`
- edit `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sv`
- bash — Add LEDs to diagnostic and recompile
- job_kill
- edit `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sv`
- edit `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sv`
- bash — Recompile diagnostic with LED outputs
- job_output
- … et 1 autres

**Synthèse produite :**

⏵ Ajout des LEDs au diagnostic et correction de la note equipment-hauru

Tu as raison — et je me suis trompé sur « le reboot à chaud a fonctionné » : `wtmp` le confirme, il n'y a **aucun boot réussi entre 14:47 et 17:44**. Le boot de 14:47 suivait tes changements dans le BIOS (Save & Exit), **pas un reboot lancé depuis l'OS**. Le vrai test OS de **17:44:47** (avec le design VJTAG **sans PCIe** en SRAM) a bloqué 51 min jusqu'au power-off/on de **18:36:34**, qui a rechargé le 1-HIP de la flash (`USERCODE 0x05D03083`). J'ai corrigé la note `equipment-hauru` (commit `8300da2`).

Comme l'OS ne revient pas pendant le blocage, le banc VJTAG n'a pas pu être relu et la SRAM a été perdue au power-off. J'ai donc ajouté **8 LEDs** au diagnostic (toujours sans PCIe : 359 ALM, 0 HSSI, flash inchangée) et je viens de le charger en SRAM (`USERCODE 0x025cb554`).

**Mapping des LEDs de la carte pendant le blocage :**

| LED | Signification |
|---|---|
| **LED7** | fixe allumée = diagnostic actif |
| **LED0** | clignote ~1,9 Hz = heartbeat 125 MHz (le FPGA tourne toujours) |
| **LED1** | `PCIE1_PERSTN` (AB28) **vu bas** depuis la config |
| **LED2** | `PCIE2_PERSTN` (AC28) **vu bas** depuis la config |
| **LED3** | niveau courant `PCIE1_PERSTN` (allumée = haut) |
| **LED4** | niveau courant `PCIE2_PERSTN` (allumée = haut) |
| **LED5** | clignote ~1,5 Hz = `CLK_PCIE1` active |
| **LED6** | clignote ~1,5 Hz = `CLK_PCIE2` active |

**Prochaine manipulation** : un `sudo reboot` à chaud, puis pendant l'écran noir regarde les LEDs de la carte (capot ouvert). Pas besoin d'attendre 1 h : au bout de 1–2 min, note ce qui est allumé/clignotant, puis power-off et dis-moi ce que tu as vu (ou si les LEDs ne sont pas visibles).

Ça dira :
- si la SRAM/le design a survécu au warm reset (LED7 + LED0 clignotante) ;
- si le reset PCIe a été déclenché, et sur quelle broche (`LED1/2` + niveau `LED3/4`) ;
- si les refclk restent actives (`LED5/6`) ;
- et donc si le blocage se produit **avant** le reset PCIe (arrêt OS/noyau) ou **après** (reset/BIOS).

### Tour 15 — Leds 0,5,6 clignotent à la fréquence spécifiée. Led7 correspond soit à la led orange avant led0, doit après led6. dans l … [63 caractères tronqués]

*5 appels d'outils.* Actions notables :

- bash — Check boot history and FPGA state after LED test
- bash — Check last boot and session shutdown time
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/equipment-hauru/system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`
- bash — Commit LED diagnostic result in equipment-hauru

**Synthèse produite :**

⏵ Décodage des LEDs : le reset PCIe a bien eu lieu, le blocage est après

Les LEDs confirment précisément ceci :

- **LED0, LED5, LED6 clignotent** : le heartbeat 125 MHz et les deux refclk `CLK_PCIE1`/`CLK_PCIE2` sont restés actifs pendant tout le blocage, et le **design FPGA a survécu au warm reset** (SRAM conservée).
- **LED1 et LED2 allumées** : `PCIE1_PERSTN` et `PCIE2_PERSTN` ont **été vus bas** pendant la tentative → le reset PCIe a bien été asserté (sur les deux broches).
- **LED3 et LED4 allumées** : les deux PERST# sont **actuellement hauts** → le reset a bien été relâché.
- **LED7 continue** (orange avant LED0 ou après LED6, peu importe) : c'est le `LEDS[7]=1` fixe du diagnostic, cohérent avec « diagnostic actif ».

**Conclusion** : le reset matériel a eu lieu, le FPGA n'a tenu ni le reset ni les horloges, et la carte ne bloque pas le reset. Le blocage se produit **après** ce reset : côté POST/BIOS ou chargeur/noyau, pas au niveau de l'arrêt de l'OS ni du lien PCIe du FPGA. Après ton power-off/on, la flash a rechargé le 1-HIP (`USERCODE 0x05D03083`), toujours pas d'endpoint PCIe.

C'est consigné dans `equipment-hauru` (commit `4785658`).

**Prochains tests pour isoler la cause**
1. **Retirer la carte FPGA** (hors tension), booter à froid, puis faire un `sudo reboot` :
   - s'il **fonctionne sans la carte** → c'est la présence physique de la carte (et non son PCIe) qui perturbe le warm reset ;
   - s'il **bloque encore sans la carte** → la carte est innocentée, il faut regarder le reset OS/BIOS (GPU/NVIDIA ou méthode de reset EFI).
2. Avant de rebrancher, vérifier au prochain F2 que les réglages ont bien persisté : `Primary Video Slot = CPU1`, `Pcie LinkSpeed = Auto`, mais aussi `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough`, `ASPM = Disabled`.
3. Si la carte est innocentée, on peut tester la piste **méthode de reset noyau** avec une entrée de boot temporaire `reboot=pci` (ou `reboot=acpi`/`bios`), ou tester un reboot après arrêt de l'affichage/NVIDIA. Je peux préparer l'entrée BLS si tu veux.

Tu peux faire l'essai sans carte, ou tu préfères qu'on commence par `reboot=pci` sans ouvrir la tour ?

### Tour 16 — entrée de boot temporaire

*12 appels d'outils.* Actions notables :

- bash — Inspect kernel, boot tools and ESP mount
- bash — Read BLS entries and ESP layout via sudo popup
- bash — Inspect current boot entry selection and boot tools
- bash — Check boot config and kernel reboot parameter docs
- bash — Inspect sdbootutil commands and documentation
- bash — Check whether GRUB supports LoaderEntryOneShot
- bash — Confirm valid reboot= kernel parameter values
- bash — List sdbootutil entries and current default
- bash — Check sdbootutil status and kernel cmdline source
- bash — Inspect current default and BLS entries via sudo
- bash — Create temporary BLS boot entry with reboot=pci
- bash — Confirm EFI default boot entry points to test entry

**Synthèse produite :**

⏵ Entrée de boot temporaire `reboot=pci` créée et sélectionnée pour le prochain boot

C'est en place :
- Nouvelle entrée BLS : `/boot/efi/loader/entries/opensuse-tumbleweed-7.3.0-1-default-18-rebootpci.conf`, copiée de l'entrée par défaut active avec **`reboot=pci`** ajouté aux options.
- Elle est définie comme **défaut** (`LoaderEntryDefault = opensuse-tumbleweed-7.3.0-1-default-18-rebootpci.conf`), et l'entrée d'origine (`opensuse-tumbleweed-7.3.0-1-default-18.conf`) est intacte.
- Aucun autre réglage n'a été modifié.

**À faire : un `sudo reboot` à chaud**, puis :
- **s'il revient à l'OS** : vérifie juste que `cat /proc/cmdline` contient bien `reboot=pci` ; on aura notre réponse (la méthode de reset EFI par défaut était en cause) et je supprimerai/remettrai l'entrée par défaut d'origine ;
- **s'il reste noir** : pas besoin d'attendre 1 h, au bout de 2–3 min tu peux couper/rallumer ; au retour, vérifie aussi `cat /proc/cmdline | grep reboot=pci` (pour confirmer que l'entrée a bien été utilisée), puis dis-le-moi : on essaiera `reboot=acpi` ou `reboot=bios`, ou le test sans carte.

Pour restaurer l'entrée par défaut à tout moment : `sudo sdbootutil set-default opensuse-tumbleweed-7.3.0-1-default-18.conf`.

### Tour 17 — le redémarrage à chaud sur reboot=pci réussi

*6 appels d'outils.* Actions notables :

- bash — Check PCIe enumeration after warm reboot with reboot=pci
- bash — Check CPU2 root ports and FPGA USERCODE
- bash — Persist reboot=pci in kernel cmdline and remove test entry
- read
- edit `/home/stephane/Data13TB/stephane/GitHub/equipment-hauru/system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md`
- bash — Commit root-cause fix for warm reboot hang

**Synthèse produite :**

⏵ `reboot=pci` confirmé : cause trouvée, réglage rendu permanent

Excellent — c'est la cause : la **méthode de reset EFI par défaut du noyau** ne repartait pas correctement sur ce T7910. Avec `reboot=pci`, le warm reboot passe (shutdown 19:19:52 → boot 19:22:26, 2 min 34).

J'ai rendu ça propre et permanent :
- `reboot=pci` ajouté à `/etc/kernel/cmdline` (donc conservé aux futures mises à jour de noyau) ;
- propagé aux 4 entrées openSUSE par `sdbootutil update-all-entries` (vérifié dans chaque ligne `options`) ;
- entrée temporaire supprimée et défaut remis sur `opensuse-tumbleweed-7.3.0-1-default-18.conf` (sauvegarde dans `/root/backup-t7910-rebootpci-20261222-192832/`).

C'est consigné dans `equipment-hauru` (commit `66fb7f6`).

**Point important pour le FPGA** : ce warm reboot a été fait avec le 1-HIP déjà configuré en SRAM, et pourtant on a toujours **aucun endpoint `1172:00a7` ni root port `a0:02.0`**. Le problème du lien PCIe est donc bien un problème d'entraînement du lien, pas un problème de timing de configuration au POST.

Maintenant qu'on peut rebooter à chaud de façon fiable, on peut avancer vite sur le lien. Prochaine étape : au prochain passage F2 (tu peux marteler F2 pendant un `sudo reboot` maintenant), vérifier :
- `Memory Map IO above 4GB = Enabled`
- `PCI MMIO Space Size = Large`
- `Fastboot = Thorough`
- `ASPM = Disabled`
- `Pcie LinkSpeed = Gen2` (forcé, plutôt qu'Auto)
- et surtout `System Information → PCI Information` : le FPGA y apparaît-il ?

Si le FPGA n'apparaît toujours pas, je peux préparer le test suivant : un design **1-HIP sur `pcie2` (voies 8-15)** ou un essai de la carte dans un autre slot (ex. `SLOT3`, x4 électrique) pour vérifier le mappage/les contacts. Dis-moi ce que donne `PCI Information`.

### Tour 18 — aspm était activé. maintenant désactivé et j'ai forcé pcie gen2

*7 appels d'outils.* Actions notables :

- bash — Check boot state and PCIe enumeration after BIOS changes
- bash — Read FPGA USERCODE and AER state
- bash — Inspect 1-HIP top-level PCIe and Qsys connections
- bash — Check Qsys PCIe1 port wiring and QSF pin constraints
- bash — Compare 1-HIP top to reference design wiring
- bash — Generate coarse color map of blog HIP placement images
- bash — Locate highlighted HIP regions by color in blog images

**Synthèse produite :**

⏵ ASPM/Gen2 modifiés : toujours pas de lien PCIe FPGA

J'ai vérifié après ton passage BIOS :
- boot à **20:08:40**, `reboot=pci` bien présent dans `/proc/cmdline` ;
- **toujours aucun endpoint `1172:00a7` ni root port `a0:02.0`** ; le FPGA est bien en `USERCODE 0x05d03083` (1-HIP depuis la flash).
Donc `ASPM=Désactivé` et `Pcie LinkSpeed=Gen2` n'ont pas suffi à débloquer l'entraînement du lien.

**Points à vérifier au prochain F2**
- `System Information → PCI Information` : le FPGA y apparaît-il, oui ou non ? C'est l'information qui manque le plus.
- Les réglages restants : `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough`, `Enable PCI Slot` activé, `Primary Video Slot = CPU1`.
- Note aussi si `Pcie LinkSpeed = Gen2` a bien été conservé après un power-off/on (pour écarter une pile CMOS faible qui remettrait Auto/Gen3).

**Si le FPGA n'apparaît pas dans `PCI Information`, les causes restantes sont matérielles ou de mappage** :
1. **Ré-asseoir la carte** dans `CPU2_SLOT1` (hors tension) — un mauvais contact sur les voies PCIe est possible même si la refclk et le PERST# passent.
2. **Test croisé** : remettre une carte connue (l'ancienne CX314A ou la Radeon si tu l'as encore) dans `CPU2_SLOT1` pour confirmer que le slot fonctionne toujours, ou essayer la carte FPGA dans un autre slot.
3. **Restaurer le firmware d'usine** de cette carte (ça nécessite de savoir quelle carte `SP-1…SP-4` elle est ; sauvegardes dans `FPGA-Stratix-V/backups/`). Si le firmware d'usine s'énumère en x8 dans ce slot, notre design 1-HIP est en cause ; sinon c'est la carte ou le slot.
4. On peut aussi tester un design **1-HIP sur `pcie2` (voies 8-15)** pour vérifier le mappage HIP/voies, mais c'est un recompilation (~15 min).

Que donne `PCI Information` au prochain passage BIOS ? Selon la réponse, je te propose soit le ré-insertion, soit le test croisé de slot, soit la restauration d'usine.

### Tour 19 — j'ai échangé la carte fpga et le raid ssd afin de voir si c'est le connecteur

*8 appels d'outils.* Actions notables :

- bash — Check PCIe topology after swapping FPGA and M.2 cards
- bash — Check FPGA JTAG visibility, MD0 RAID and block devices
- bash — Inspect slot addresses and CPU2 PCIe tree
- bash — Inspect factory JIC and raw flash image headers
- bash — Check Quartus cpf supported conversion formats
- bash — Check factory backup hashes and slot references
- bash — Test whether Quartus can convert factory JIC to RBF
- bash — Inspect JIC binary layout for bitstream extraction

**Synthèse produite :**

⏵ Bilan de l'échange : les deux slots CPU2 fonctionnent, le problème suit la carte FPGA

Le test croisé est très parlant :

- **Carte 4× M.2 dans `CPU2_SLOT1`** : les **4 NVMe sont détectés** (`a1:00.0`…`a4:00.0` derrière `a0:02.0`…`a0:02.3`), et **`md0` RAID0 est actif avec ses 4 membres** (données accessibles). Donc le connecteur `CPU2_SLOT1`, ses 16 voies et la bifurcation fonctionnent.
- Avant l'échange, la même carte 4× M.2 fonctionnait déjà dans `CPU2_SLOT2` (`a0:03.0`…`a0:03.3`) : **les deux slots CPU2 sont donc fonctionnels**.
- **Carte FPGA dans `CPU2_SLOT2`** : toujours **aucun endpoint `1172:00a7` ni root port `a0:03.x`**, alors que la carte est vivante en JTAG et que `USERCODE = 0x05d03083` (1-HIP chargé depuis la flash).

**Conclusion** : ce n'est pas le connecteur d'un des deux slots. Le problème suit la **carte FPGA ou son bitstream 1-HIP** (ou le mappage/la configuration de son HIP). À noter quand même : le BIOS bifurque le slot en x4x4x4x4 quand la carte Dell Ultra-Speed Drive y est présente ; je ne sais pas dans quel mode il est avec la carte FPGA dans `CPU2_SLOT2`, donc l'essai dans Slot2 n'est pas un contrôle parfait du lien x8. Mais Slot1 étant prouvé bon avec les 4 NVMe, on peut se concentrer sur la carte/le design.

**Pistes suivantes**
1. Remettre les cartes dans leur position d'origine (FPGA dans `CPU2_SLOT1`, M.2 dans `CPU2_SLOT2`) pour retrouver la configuration de référence.
2. **Restaurer le firmware d'usine** sur la carte FPGA comme contrôle décisif : s'il s'énumère en x8 dans Slot1, c'est notre design 1-HIP qui est en cause ; s'il ne s'énumère pas non plus, c'est le matériel PCIe de la carte. Il faut identifier la carte (`SP-1`…`SP-4`, étiquette sur le support) pour prendre la bonne sauvegarde dans `FPGA-Stratix-V/backups/` ; c'est réversible (on remet le JIC 1-HIP après).
3. Avant ça, essai BIOS rapide : `Pcie LinkSpeed = Gen1` (ou Auto) au lieu de Gen2, et vérifier `PCI Information`, `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough`, `Enable PCI Slot`.
4. En parallèle, je peux préparer un design **1-HIP sur `pcie2`** (voies 8-15) ou un design plus minimal pour vérifier le mappage, mais le firmware d'usine est le meilleur contrôle.

Peux-tu me dire quelle étiquette `SP-?` porte la carte FPGA (ou si tu préfères tenter d'abord `Gen1` + tour BIOS) ?

### Tour 20 — Restaurer le firmware d'usine

*3 appels d'outils.* Actions notables :

- bash — Search records for which SP card is on Hauru
- bash — Review factory backup hashes and restore procedure
- bash — Find documented SFL/JIC restore commands

**Synthèse produite :**

⏵ Restauration d'usine : il me faut l'étiquette `SP-?` de la carte

Pour restaurer la **bonne** image d'usine, il faut identifier la carte physiquement — les images ne sont pas interchangeables :
- `SP-1`, `SP-2`, `SP-3` → image identique `d309759d…` (`backups/storey-peak-factory-20261201-1521.jic`, `…carte2…`, `…carte3…`) ;
- `SP-4` → image différente `327f099e…` (`backups/storey-peak-factory-carte4-20261201-2224.jic`).

Peux-tu me dire quelle **étiquette `SP-?`** porte la carte FPGA (sur le support métallique) ?

Ensuite je lance la procédure :
1. chargement du *flash loader* SFL via JTAG (~4 min) ;
2. effacement + programme + CRC de l'image d'usine correspondante (~24 min) ;
3. tu éteins, tu remets la carte FPGA dans `CPU2_SLOT1` et la carte 4× M.2 dans `CPU2_SLOT2` (position d'origine), puis tu rallumes ;
4. on vérifie si le firmware d'usine s'énumère en x8 (`1414:b101`) dans Slot1 — si oui, c'est notre design 1-HIP qui est en cause ; si non, c'est le matériel PCIe de la carte ;
5. on remettra ensuite le JIC 1-HIP (`~/fpga-work/otma1hip/otma1hip.jic`) pour continuer.

La carte peut rester dans son emplacement actuel pendant la gravure ; on ne la déplacera qu'après, hors tension.

### Tour 21 — SP-1

*8 appels d'outils.* Actions notables :

- bash — Verify factory JIC hash and JTAG cable availability
- bash — Flash SP-1 factory JIC via SFL JTAG programming
- bash — Check factory flash job startup
- job_output
- bash — Check SFL completion and flash write progress
- bash — Verify factory firmware flash log and CRC

**Synthèse produite :**

⏵ Firmware d'usine SP-1 gravé avec succès

C'est fait :
- **SFL** chargé en SRAM : 4 min 07 s, 0 erreur.
- **Effacement + programme + vérification CRC** de `backups/storey-peak-factory-20261201-1521.jic` (SP-1, sha256 `d309759d…`) : **18 min 49 s, 0 erreur / 0 warning**, `CRC verification` OK, `Successfully performed operation(s)`.
- La carte tourne encore le SFL en SRAM : il faut une **coupure d'alimentation** pour qu'elle démarre sur le firmware d'usine.

**À faire maintenant, hors tension**
1. Éteins la machine et coupe l'alimentation.
2. Remets les cartes dans leur position d'origine : **carte FPGA SP-1 dans `CPU2_SLOT1`**, **carte 4× M.2 dans `CPU2_SLOT2`**.
3. Rallume à froid (le boot à froid est lent, c'est normal).
4. Au retour dans l'OS, dis-moi-moi : je vérifie `lspci` et le root port `a0:02.0`. Le firmware d'usine devrait présenter `1414:b101` en x8 (ou au moins en Gen2 si le BIOS force Gen2).

Selon le résultat :
- **s'il s'énumère** → le matériel PCIe de la carte et le slot sont bons ; c'est notre design 1-HIP/configuration du HIP qui est en cause ;
- **s'il ne s'énumère pas** → problématique côté carte (lanes/connecteur) ou BIOS, et on saura qu'il ne faut plus chercher dans le RTL.

On remettra ensuite le JIC 1-HIP (`~/fpga-work/otma1hip/otma1hip.jic`) pour reprendre les tests.

### Tour 22 — ça n'a pas fonctionné. en fait, c'est pire car même des redémarrages à froid ne fonctionnaient pas. J'ai retiré la carte … [101 caractères tronqués]

*6 appels d'outils.* Actions notables :

- bash — Check current system state and FPGA USB visibility
- bash — Read FPGA IDCODE and USERCODE on riser
- bash — Confirm flash log and current kernel cmdline
- bash — Check PCIe/NVMe state of PC with FPGA removed
- bash — Inspect JTAG device nodes on factory firmware card
- bash — Confirm persistent reboot=pci entry state

**Synthèse produite :**

⏵ Bilan après le test d'usine : carte vivante sur riser, mais suspect matériel/BIOS renforcé

J'ai vérifié la carte sur le riser :
- JTAG OK : `IDCODE = 0x029070dd`, `USERCODE = 0xffffffff` (firmware d'usine, sans nœud SLD/Nios visible) — la carte est donc **programmée et accessible**, pas brickée.
- Côté PC : la carte 4× M.2 est dans `CPU2_SLOT1` (`a0:02.0–.3`, 4 NVMe présents, `md0` actif) ; le FPGA est retiré ; `reboot=pci` est toujours en place dans le cmdline.

**Ce que dit l'échec du firmware d'usine** : c'est un point important. Le firmware d'usine est un endpoint PCIe x8 Gen3 connu comme fonctionnel sur ce type de carte (et déjà énuméré sur Hauru le 25/09). S'il ne s'énumère pas non plus — et qu'en plus les démarrages à froid bloquent —, la suspicion se déplace fortement vers :
- **le côté PCIe matériel de cette carte SP-1** (connecteur/doigts, pistes/condensateurs de couplage, lanes abîmées) — d'autant que l'inventaire la place côté **rig**, donc peut-être jamais validée en PCIe sur Hauru ;
- ou une **incompatibilité de configuration BIOS** avec l'endpoint d'usine (forçage Gen2, Above 4G/MMIO, bifurcation du slot).

Deux précisions utiles :
1. Lors du test d'usine, la carte FPGA était dans **quel slot** (`CPU2_SLOT1` ou `SLOT2`), et la 4× M.2 dans l'autre ? Et « les démarrages à froid ne fonctionnaient pas » = **écran noir/POST bloqué**, ou le PC démarrait mais sans voir le FPGA ? (`wtmp` ne montre aucun boot entre 21:00 et 09:12, donc les tentatives avant 09:12 n'ont probablement jamais atteint l'OS.)
2. Est-ce que `Pcie LinkSpeed` était encore **Gen2 forcé**, et avais-tu mis `Memory Map IO above 4GB = Enabled`, `PCI MMIO Space Size = Large`, `Fastboot = Thorough` ? Le firmware d'usine est **Gen3 x8, BAR0 256 Mo** ; un essai avec `Pcie LinkSpeed = Auto` + Above 4G + MMIO Large est le contrôle le plus propre.

**Suites possibles**
- Si tu veux retenter l'usine : remettre la 4× M.2 dans `SLOT2`, le FPGA en `SLOT1`, et au BIOS `Pcie LinkSpeed=Auto`, `Above 4G=Enabled`, `MMIO Space Size=Large`, `Fastboot=Thorough`, `ASPM=Disabled`. Si ça bloque encore à froid, l'hypothèse matérielle carte devient très forte.
- Inspecter visuellement les doigts PCIe et les composants de couplage de SP-1 (voire les nettoyer), ou tester une **autre carte** (les autres sont au rig, actuellement injoignable en réseau) ou cette carte dans une autre machine.
- Je peux reprogrammer la carte via USB à tout moment : soit remettre le JIC 1-HIP en flash (~28 min avec SFL), soit 
… [129 caractères tronqués]

### Tour 23 — Gen2 forcé=oui, above 4GB=oui, pour les 2 autres, ne je vois pas les options

**Synthèse produite :**

⏵ Options BIOS manquantes : ce n'est pas bloquant, on garde Above 4GB et Gen2 forcé

Pas grave pour `PCI MMIO Space Size` et `Fastboot` : sur ce T7910/BIOS A34, le manuel indique lui-même que certaines entrées peuvent ne pas apparaître selon la configuration ; on retient donc **`Memory Map IO above 4GB = Enabled`** et **`Pcie LinkSpeed = Gen2`**.

Pour interpréter l'essai d'usine, il me manque deux précisions :
1. Quand tu dis « même les redémarrages à froid ne fonctionnaient pas » : c'était **écran noir / POST bloqué** (le PC ne démarrait pas du tout), ou le PC démarrait mais le FPGA n'était toujours pas vu ?
2. Lors de cet essai d'usine, la carte FPGA était dans **`CPU2_SLOT1`** ou dans **`CPU2_SLOT2`** ?

S'il te reste un essai à faire côté BIOS, c'est **`Pcie LinkSpeed = Auto`** plutôt que Gen2 forcé, car le firmware d'usine est un endpoint **Gen3 x8** (et non Gen2). Configuration du test propre : M.2 dans `SLOT2`, FPGA SP-1 en `SLOT1`, `Pcie LinkSpeed = Auto`, `Above 4GB = Enabled`, `ASPM = Disabled`. Si même comme ça le POST se bloque à froid, l'hypothèse **matériel PCIe de la carte SP-1** (connecteur/doigts, couplage, lanes) devient très forte.

En attendant, la carte est sur le riser et répond en JTAG (`IDCODE 0x029070dd`, `USERCODE 0xffffffff`). Dis-moi si tu veux que je remette le **JIC 1-HIP** dessus (flash ~28 min avec SFL) ou que je la laisse en firmware d'usine pour un dernier essai en `Auto`. On peut aussi inspecter les doigts PCIe de SP-1 — d'après l'inventaire elle venait du rig, donc son PCIe n'a peut-être jamais été validé sur Hauru.

### Tour 24 — CPU2_SLOT2 et l'écran reste noir. les ports usb ne sont pas alimentés ou initialisés (pas de lumière sur clavier et sour … [3 caractères tronqués]

**Synthèse produite :**

⏵ Test d'usine en Slot2 : à refaire en `CPU2_SLOT1` (le slot de référence)

Deux points importants :

1. **`CPU2_SLOT2` n'est pas le slot de référence** : c'est le slot que le BIOS configure en **x4x4x4x4** pour la carte Dell Ultra-Speed Drive (les 4× M.2). Un endpoint x8 seul comme le firmware d'usine peut perturber le POST dans ce slot — et l'écran noir + USB non alimentés indiquent un blocage **très tôt dans le POST**, pendant l'init PCIe, pas un problème de vidéo ou d'OS.
2. Il faut donc refaire le test d'usine dans **`CPU2_SLOT1`**, là où le firmware d'usine `1414:b101` s'était bien énuméré en x8 le 25/09, et où la carte 4× M.2 fonctionne aussi.

**Manipulation (hors tension)**
- Sortir la carte SP-1 du riser.
- Placer **SP-1 dans `CPU2_SLOT1`**.
- Remettre la **carte 4× M.2 dans `CPU2_SLOT2`** (elle est actuellement dans Slot1).
- Rallumer à froid ; au prochain passage F2 :
  - `Pcie LinkSpeed = Auto` (le firmware d'usine est Gen3 x8 ; on ne force plus Gen2 pour ce test) ;
  - `Memory Map IO above 4GB = Enabled` (déjà fait) ;
  - `ASPM = Disabled` (déjà fait) ;
  - `Primary Video Slot = CPU1` (déjà fait).

Le firmware d'usine est toujours dans la flash (pas besoin de reprogrammer). Après le boot, je vérifie `lspci` : on doit voir `1414:b101` et le root port `a0:02.0` en x8.

- **Si ça s'énumère en Slot1** → le blocage en Slot2 était lié à la bifurcation du Slot2, et il faudra revoir notre design 1-HIP pour Slot1.
- **Si ça bloque encore à froid en Slot1** (écran noir, clavier non éclairé) → on pourra conclure à un problème matériel PCIe de la carte SP-1 (ou une incompatibilité BIOS/carte) ; on avisera ensuite (inspection des doigts/condensateurs, autre carte, ou retour au 1-HIP).

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/fpga-work/otma1hip/STATE.md` | 0 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-hauru/system/migrations-2026/2026-12-22-particularites-t7910-pcie/JOURNAL.md` | 1 | 7 |
| `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.qpf` | 1 | 0 |
| `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.qsf` | 1 | 0 |
| `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sdc` | 1 | 0 |
| `/home/stephane/fpga-work/pcie_vjdiag/pcie_vjdiag.sv` | 1 | 4 |
| `/home/stephane/fpga-work/pcie_vjdiag/read_bank.cfg` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Show git status and recent commits
- **T1** List recent FPGA session and report files
- **T1** Test SSH access to FPGA rig
- **T1** Search today's journal for FPGA updates
- **T1** Check FPGA session report and rig network
- **T1** Show FPGA mentions and ARP neighbors on rig network
- **T1** Inspect recent FPGA sessions' plans
- **T1** Search USB/PCIe FPGA session report for results
- **T1** Search failed direct FPGA connection report
- **T1** Check FTDI device and MLP test result file
- **T1** Check FPGA builds and PCIe enumeration
- **T1** Inspect PCIe topology after reboot
- **T1** Check USB and kernel PCIe logs
- **T1** Read design state notes and VJTAG config
- **T1** Locate OpenOCD helper configs
- **T1** Check JTAG config and FPGA tools
- **T1** Read existing JTAG read helper scripts
- **T1** Find OpenOCD commands used in FPGA session
- **T1** Read FPGA IDCODE and USERCODE over JTAG
- **T2** Find previous flash procedure for 1-HIP JIC
- **T2** Find SFL and quartus_pgm flash commands
- **T2** Verify 1-HIP JIC and build artifacts
- **T2** Locate flash commands in previous session digest
- **T2** Read successful flash command and result
- **T2** Read final successful flash invocation details
- **T2** Check JTAG processes and SFL file availability
- **T2** Verify Quartus detects the JTAG cable
- **T2** Flash 1-HIP JIC via SFL JTAG programming
- **T2** Check flash log after startup
- **T2** Check SFL completion and flash write progress
- **T2** Check flash programming progress
- **T2** Check final flash programming status
- **T2** Verify flash log success and CRC checksum
- **T2** Read current FPGA USERCODE after flash
- **T3** Check PCIe enumeration after reboot
- **T3** Check kernel logs and CPU2 PCIe devices
- **T3** Read FPGA USERCODE after reboots
- **T3** Find how HIP status was read previously
- **T3** Locate Nios tools and status read scripts
- **T3** Inspect CPU2 PCIe root ports
- … et 235 autres

## 4. Mesures et résultats marquants

- **T1** `cb4e27694 FR-RSN F9-ter — CACHE TABLES V2 FIABLE : INVALIDATION AUTOMATIQUE PAR SHA-256 DU CODE, ÉCRITURE ATOMIQUE, TOTAL À CHAUD 4,11 s POUR 10 460 PARAGRAPHES (×22,3 vs 91,6 s FROID), ÉGALITÉ STRICT`
- **T1** `d69c85d5b FR-RSN F7-ter — MORPHOLOGIE FRANÇAISE ACTIVÉE DANS T2 FR SEULEMENT : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 ET T2 EN INCHANGÉS ; 2 TESTS ; 1 269 FI`
- **T1** `9a5eb655e FR-RSN F9-bis — CACHE DISQUE DES TABLES : 3,1–4,2 Ko, LECTURE < 1 ms, TABLES ÉQUIVALENTES ; TOTAL À CHAUD 4,12 s POUR 10 460 PARAGRAPHES (×22,5 vs 92,8 s SÉQUENTIEL FROID, ×7,9 vs 32,4 s PAR`
- **T1** `9c513dc27 FR-RSN F9 — RENDEMENT T2 PARALLÈLE : ÉVALUATION ×11,64–15,40 FR / ×12,06–15,45 EN SUR 40 THREADS (16–32 JOBS), ÉGALITÉ STRICTE DES MÉTRIQUES T2, TABLES 28,03 s RESTANTES (TOTAL À FROID 92,8 `
- **T1** `a29b2f5c7 FR-RSN F7-bis — MORPHOLOGIE FRANÇAISE RE-MESURÉE APRÈS F8 : T2 FR COUVERTURE 67,74 → 69,48 %, SÉMANTIQUE 44,09 → 44,14, TABLE 120 ; F1b 41,31 → 41,21 ET HASH UDHR 1/4 → 0/4 → OPT-IN MAINTENU`
- **T1** `eadbda59a FR-RSN F8 — MOTS FERMÉS EXCLUS DU CONTENU FRANÇAIS : F1b SÉMANTIQUE 40,82 → 41,31, COUVERTURE UDHR 71,85 → 75,13 %, T2 FR COUVERTURE 57,28 → 67,74 %, NU 17,52, CODEC 647 100 o ; EN INCHANGÉ `
- **T1** `d365e079a FR-RSN F7 — MORPHOLOGIE FRANÇAISE OPT-IN : T2 FR COUVERTURE 57,28 → 58,68 %, SÉMANTIQUE 44,09 → 44,14 ; F1b SÉMANTIQUE 40,82 → 40,67 ET HASH UDHR PERDU (1/4 → 0/4) → NON ACTIVÉE PAR DÉFAUT ;`
- **T1** `7942ebb6e FR-RSN F5 — GOLD DE STYLE ÉLARGI MULTI-LABELS : 28 EXTRAITS, 7 DIMENSIONS, STRICT 78,57 %, ACCEPTABLE 100 %, TOP-2 100 %, p 0,001 ; 6 ERREURS STRICTES = CO-ACTIVATIONS ; MODÈLE INCHANGÉ ; 28`
- **T1** `21ab62471 FR-RSN F6 — DÉRIVATION MORPHOLOGIQUE ANGLAISE POS-GATÉE : F2 COUVERTURE 46,84 → 47,99 %, SÉMANTIQUE 49,73 → 49,82, NU 26,24, HASH 3/3 ; T2 EN COUVERTURE 43,14 → 43,58 %, SÉMANTIQUE 49,11 → 4`
- **T1** `1ab89b319 FR-RSN F1a-quater — TITRES/COUVERTURES/NUMÉRAUX : 6 GOLDS À 100 % (280/280 BLOCS), GOLD6 AVEUGLE 34/34, MACRO F1 1,000, p 0,001 ; STYLE 93,75 % ; BANCS SÉMANTIQUES/HASH/T2 INCHANGÉS, CODEC 6`
- **T1** `73145bbed FR-RSN F3/T2 — MODULES LANGUE T2 fr/en SUR LE TEST T0 : 10 460 PARAGRAPHES, RSN VALIDES 100 %, COMPLET EXACT 100 %, SÉMANTIQUE FR 44,09 / EN 49,11 vs NU 18,02 / 21,64 (+26,07 / +27,47), MIRO`
- **T1** `75bfa45d5 FR-RSN F4-bis — MORPHOLOGIE ANGLAISE PAR DÉFAUT : F2 SÉMANTIQUE 48,75 → 49,73 (+0,98), NU 25,03 → 26,11, COUVERTURE 38,76 → 46,84 %, HASH 3/3, TABLE 174 ENTRÉES ; RIDGE NON RETENU ; 24 TESTS`
- **T1** `ad3dff5bf FR-RSN F4 — EXTENSION LEXICALE ANGLAISE OPT-IN : MORPHOLOGIE COUVERTURE 38,76 → 46,84 %, chrF SÉMANTIQUE 48,75 → 49,73 (+0,98), HASH 3/3 ; RIDGE CARACTÈRES FAIBLE (top1 30,64 % vs 26,92 %, c`
- **T1** `a094cb625 FR-RSN F1a-ter — STRUCTURE : GOLDS 98,86 / 100 / 97,78 / 97,22 %, GOLD5 AVEUGLE 96,88 % (MACRO F1 0,9761, p 0,001), 6 TYPES HORS TITRE/PARAGRAPHE À 100 %, STYLE 93,75 %, SONDES FR 93,75 % / `
- **T1** `c45ecc2fe FR-RSN F1a-bis — GOLD TENU À L'ÉCART + CORRECTIF --/LISTES : GOLD2 93,33 % (64,44 → 93,33 ; MACRO F1 95,93 %, p 0,001), GOLD1 89,77 % (MACRO F1 95,24 %), STYLE 93,75 % ; BANCS SÉMANTIQUES IN`
- **T1** `1 packets transmitted, 0 received, 100% packet loss, time 0ms`
- **T1** `journal/2026-12-21/modele.md:11:| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/`
- **T1** `journal/2026-12-21/modele.md:18:`78,57 %` · `100 %` · `-2100 %` · `0,001` · `81,25 %` · `1,000` · `0,005` · `25 %` · `2,6898` · `2,6904` · `0,0063``
- **T1** `journal/2026-12-21/README.md:42:| 06:19 | `41c741d9c` | BILAN NUIT AUTONOME 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet (9,5e-6) ; R31 curriculum 11/24+9/24 et copie 11/24+10/24 (72/`
- **T1** `56:- Console Nios opérationnelle (après rechargement SRAM) ; horloges lues : **125 MHz**, **644,53 MHz**, **`CLK_PCIE1` = 99,77 MHz**, **`CLK_PCIE2` = 99,77 MHz**.`
- **T1** `101:- **Programmé en SRAM par USB** à 14:42 (SVF 42 s, 0 erreur, USERCODE relu `0x05d03083`) ; la console Nios répond ; les refclks 100 MHz sont présents (`clks`). Le HIP `pcie1` lit encore LTSSM=3 / `
- **T1** `61:- SVF : `work/x1/otma_bringup.svf` (md5 `a067f1ea…c4e490`), programmé en SRAM par OpenOCD à 6 MHz : **42,1 s, 20 commandes, 0 erreur**. USERCODE passé de `0x0253038f` à `0x064370fb`.`
- **T1** `- Quartus 21.1.1, 5SGSMD5K1F40C1 : 2 210 ALM, 3 588 regs, 40 DSP, 14 M20K,`
- **T2** `Info: Command: quartus_cpf -c -q 6MHz -g 2.5 -n p output_files/otma_bringup.sof /home/stephane/fpga-work/otma1hip/otma1hip.svf`
- **T3** `5098:- **Programmé en SRAM par USB** à 14:42 (SVF 42 s, 0 erreur, USERCODE relu `0x05d03083`) ; la console Nios répond ; les refclks 100 MHz sont présents (`clks`). Le HIP `pcie1` lit encore LTSSM=3 /`
- **T3** `Status: Cap+ 66MHz- UDF- FastB2B- ParErr- DEVSEL=fast >TAbort- <TAbort- <MAbort- >SERR- <PERR- INTx-`
- **T3** `Secondary status: 66MHz- FastB2B- ParErr- DEVSEL=fast >TAbort- <TAbort- <MAbort- <SERR- <PERR-`
- **T3** `[still running after 60000ms; moved to background job bash-68]`
- **T3** `Clock frequency [0] =  124.999 MHz`
- **T3** `Clock frequency [1] =  644.534 MHz`
- **T3** `Clock frequency [2] =   99.768 MHz`
- **T3** `[still running after 60000ms; moved to background job bash-11]`
- **T3** `ters directly if we know how to issue Avalon reads over the JTAG master? The design has `system_ddr3_mem_dmaster:if_csr_m0` — a JTAG-to-Avalon master, only connected to the DDR3 memory controller CSR?`
- **T3** `{"type":"assistant/message","seq":382,"time":1797879169296,"data":{"turn":1,"step":49,"message":{"role":"assistant","content":[{"type":"reasoning","text":"`clks` command reports clock frequencies for `
- **T3** `citly ask for a commit/report. I think we should first report findings and coordinate with the user, since the hardware state needs user action (module, reboot/slot).\n\nWait, maybe there is more we c`
- **T3** `{"type":"tool/result","seq":820,"time":1797882185575,"data":{"turn":2,"step":49,"message":{"role":"tool","source":{"kind":"tool","callId":"call_00_Gwfc1RYN6wIILjpGjaUu2585"},"toolCallId":"call_00_Gwfc`
- **T3** `Time used: 0m42s449ms`
- **T3** `Clock frequency [3] =   99.768 MHz`
- **T3** `Clock frequency [4] =    0.000 MHz`
- **T3** `Clock frequency [5] =    0.000 MHz`
- **T3** `Clock frequency [6] =    0.000 MHz`
- **T3** `Clock frequency [7] =    0.000 MHz`
- **T3** `_SUPPORT 1 HAS_FUNCTIONAL_SIMULATION_SUPPORT 0 HAS_FUNCTIONAL_VERILOG_SIMULATION_SUPPORT 1 HAS_FUNCTIONAL_VHDL_SIMULATION_SUPPORT 1 HAS_GLITCH_FILTERING_SUPPORT 1 HAS_HARDCOPYII_SUPPORT 0 HAS_HC_READY`
- **T3** `references/pp-sp-reference-design/qsys/system.xml:11118:     value="COMPILER_SUPPORT 1 CELL_LEVEL_BACK_ANNOTATION_DISABLED 0 ANY_QFP 0 ADDRESS_STALL 1 ADVANCED_INFO 0 ALLOWS_COMPILING_OTHER_FAMILY_IP `
- **T3** `references/pp-sp-reference-design/qsys/system.xml:12367:   parameterizationKey="altera_avalon_onchip_memory2:21.1:allowInSystemMemoryContentEditor=false,autoInitializationFileName=system_prog_mem,bloc`
- **T3** `=&apos;address_span_extender_0.windowed_slave&apos; start=&apos;0x70000000&apos; end=&apos;0x80000000&apos; type=&apos;altera_address_span_extender.windowed_slave&apos; /&gt;&lt;/address-map&gt;,data_`
- **T3** `references/pp-sp-reference-design/qsys/system.xml:21065:     value="COMPILER_SUPPORT 1 CELL_LEVEL_BACK_ANNOTATION_DISABLED 0 ANY_QFP 0 ADDRESS_STALL 1 ADVANCED_INFO 0 ALLOWS_COMPILING_OTHER_FAMILY_IP `
- **T3** `docs/carte-storey-peak.md:58:| `CLK_PCIE1` | `PIN_AF6/AF5` | 100 MHz (période 10 ns) | refclk Hard IP PCIe n°1 |`
- **T3** `docs/carte-storey-peak.md:59:| `CLK_PCIE2` | `PIN_AF34/AF35` | 100 MHz | refclk Hard IP PCIe n°2 |`
- **T3** `docs/multicartes.md:36:- Sans bifurcation : **1 endpoint x8 par carte = 6,5 Go/s par carte** (mesuré).`
- **T3** `docs/journal-bringup.md:25:- Port amont `a0:02.0` : `LnkCap Width x16`, `LnkSta Width x8` → **le ×8 vient de`
- **T3** `README.md:88:| Carte installée | `a1:00.0` Microsoft `1414:b101`, firmware d'usine, **Gen3 ×8**, NUMA 1 |`
- **T3** `- Port amont `a0:02.0` : `LnkCap Width x16`, `LnkSta Width x8` → **le ×8 vient de`
- **T3** `- **NVLink bien présent** : 1 lien par GPU à **25,781 Go/s** (le lien est monté, mais`
- **T3** `- Une programmation SRAM prend **~4 min** : le `.sof` est décompressé en 25 Mo et poussé`
- **T3** `à 2 MHz. Prévoir le temps, ne pas interrompre.`
- **T3** `- L'écriture flash (32 Mo) est plus longue encore : la lancer en arrière-plan et`
- **T3** `- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T3** `« Configuration succeeded — 1 device(s) configured », **3 min 52 s** (25 Mo à 2 MHz).`
- **T3** `**17 min** pour 32 Mo (`Device 1 silicon ID is 0x19`). Fichier obtenu :`
- **T3** `set_pld_clk_x1_625MHz_hwtcl = 0`
- **T3** `pll_refclk_freq_hwtcl = 100 MHz`
- **T3** `| DDR3 | **4 Go**, DIMM 240 broches, **72 bits avec ECC**, 1600 MT/s | **9 662 Mo/s lecture / 7 816 Mo/s écriture** (mesuré, [blog part 6](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-`
- **T3** `| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-car`
- **T3** `| Réseau | **2 × QSFP+ 40GbE** (SFF-8436) | 40GBASE-CR4/SR4 = **4 voies × 10,3125 Gbps** par port, ≈ 5 Go/s brut, ≈ 4,8 Go/s utiles |`
- **T3** `| `CLK_125M` | `PIN_M23` | 125 MHz | horloge générale |`
- **T3** `| `CLK_PCIE1` | `PIN_AF6/AF5` | 100 MHz (période 10 ns) | refclk Hard IP PCIe n°1 |`
- **T3** `| `CLK_PCIE2` | `PIN_AF34/AF35` | 100 MHz | refclk Hard IP PCIe n°2 |`
- **T3** `| `CLK_QSFP_OSC` | `PIN_T7/T6` | **644,53125 MHz** (période 1,551 ns) | **refclk des transceivers 40G** |`
- **T3** `> Le 644,53125 MHz est la refclk standard du 10,3125 Gbps : la chaîne QSFP+ dispose donc`
- **T3** `- **Flash de configuration** : Micron **N25Q256A83E40**, 256 Mbit (32 Mo), SOIC-16,`
- **T3** `1496-  <parameter name="deviceFeatures">ADDRESS_STALL 1 ADVANCED_INFO 0 ALLOWS_COMPILING_OTHER_FAMILY_IP 1 ANY_QFP 0 CELL_LEVEL_BACK_ANNOTATION_DISABLED 0 COMPILER_SUPPORT 1 DSP 1 DSP_SHIFTER_BLOCK 0 `
- **T3** `120:| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T3** `Logic utilization (in ALMs) : 20,406 / 172,600 ( 12 % )`
- **T3** `Total pins : 184 / 864 ( 21 % )`
- **T3** `Total block memory bits : 3,203,420 / 41,246,720 ( 8 % )`
- **T3** `Total RAM Blocks : 206 / 2,014 ( 10 % )`
- **T3** `Total DSP Blocks : 0 / 1,590 ( 0 % )`
- **T3** `Total HSSI STD RX PCSs : 9 / 36 ( 25 % )`
- **T3** `Total HSSI 10G RX PCSs : 0 / 36 ( 0 % )`
- **T3** `Total HSSI GEN3 RX PCSs : 0 / 36 ( 0 % )`
- **T3** `Total HSSI PMA RX Deserializers : 8 / 36 ( 22 % )`
- **T3** `Total HSSI STD TX PCSs : 9 / 36 ( 25 % )`
- **T3** `Total HSSI 10G TX PCSs : 0 / 36 ( 0 % )`
- **T3** `Total HSSI GEN3 TX PCSs : 0 / 36 ( 0 % )`
- **T3** `Total HSSI PMA TX Serializers : 9 / 36 ( 25 % )`
- **T3** `Total HSSI PIPE GEN1_2s : 9 / 36 ( 25 % )`
- **T3** `Total HSSI GEN3s : 9 / 36 ( 25 % )`
- **T3** `Total PLLs : 10 / 72 ( 14 % )`
- **T3** `Total DLLs : 1 / 4 ( 25 % )`
- **T3** `docs/journal-bringup.md:159:Repère : à 2 bits/poids, la DDR3 ne peut nourrir que **~193 voies de MAC à 200 MHz**.`
- **T3** `docs/journal-bringup.md:343:- **4/4 programmées** (SVF `work/x1/otma_bringup.svf`, 53 874 245 o, md5 `a067f1ea…c4e490`, OpenOCD 6 MHz,`
- **T3** `d'usine se configure en **endpoint PCIe x8** (BAR0 256 Mo) : ce n'est pas ce qu'un`
- **T3** `| Setup / hold | **+6,891 ns / +0,054 ns** (125 MHz) |`
- **T3** `| Images | `safe_idle.sof` (25 Mo), `safe_idle.jic` (32 Mo + en-tête, EPCQ256) |`
- **T3** `docs/carte-storey-peak.md:120:| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T3** `docs/multicartes.md:21:- **CPU2** (bus `9f`–`ff`, NUMA node 1) : les 2 slots ×16 pour les cartes FPGA.`
- **T3** `docs/multicartes.md:32:- La carte consomme **x8** (un Hard IP) — le port amont du slot est ×16.`
- **T3** `docs/multicartes.md:42:| 1 carte | Slot1_CPU2 | 6,5 Go/s | état actuel |`
- **T3** `docs/multicartes.md:43:| **2 cartes** | Slot1_CPU2 + Slot2_CPU2 | **13 Go/s** | recommandé, aucun compromis |`
- **T3** `docs/multicartes.md:44:| 3 cartes | + Slot3 (x4 Gen2) | 13 + 2 Go/s | la 3ᵉ carte est bridée à ×4 |`
- **T3** `docs/multicartes.md:48:> slot ×16. Vérifier que ses slots aval sont **câblés ×16** (beaucoup ne le sont qu'en ×8),`
- **T3** `(BAR0 256 Mo) : dans un slot PCH x1, c'est ce qui bloque le POST. Le bitstream`
- **T3** `| JTAG | 4 FT232H sur le hub (ports `2-1.3.1..4`), IDCODE `0x029070dd` ×4 | `openocd` |`
- **T3** `(V4L2 + PNG en Python stdlib ; testé le 2026-12-04 : 1920×1080 YUYV, 3,9 Mo.)`
- **T3** `| [`captures/bios-main-800x600.png`](captures/bios-main-800x600.png) | Page **Main** de l'Aptio, 800×600, **noir sur gris** (palette réduite à 2 niveaux) |`
- **T3** `| [`captures/bios-main-2x.png`](captures/bios-main-2x.png) | Même image ×2 (nearest), pour la lisibilité en documentation |`
- **T3** `**Méthode.** Capture VGA-USB en **800×600 YUYV** (12 trames de chauffe, mmap correct), puis **median cut 4 couleurs sans dithering** et remappage : le boîtier décale le noir du BIOS vers un **bleu som`
- **T3** `docs/projet-pcie-x1.md:279:- accepter la bande passante x1 (~**500 Mo/s** en Gen2 sur le PCH B85 ; ~1 Go/s en Gen3 sur PEG0) ;`
- **T5** `7644887 docs(hauru): docwatch limité aux montages de documentation (84 % → 1 %)`
- **T5** `> la carte AMD est retirée pour installer une **Mellanox CX314A** (2× 40 GbE),`
- **T5** `| CPU 1, slot 2 | Quadro RTX 5000 n° 0 | `03:00.0` | ×16 Gen3 |`
- **T5** `| CPU 1, slot 4 | Quadro RTX 5000 n° 1 | `04:00.0` | ×16 Gen3 |`
- **T5** `| CPU 2, slot 1 | Radeon HD 7750 (affichage) | `a1:00.0` | ×16 Gen3 |`
- **T5** `| CPU 2, slot 2 | Carte 4× M.2 des Patriot | `a2:00.0`…`a5:00.0` | ×4 chacun |`
- **T5** `- **deux emplacements M.2 NVMe** en ×4 chacun.`
- **T5** `a0:03.0 ── a2:00.0  NVMe Patriot ×4`
- **T5** `a0:03.1 ── a3:00.0  NVMe Patriot ×4`
- **T5** `a0:03.2 ── a4:00.0  NVMe Patriot ×4`
- **T5** `a0:03.3 ── a5:00.0  NVMe Patriot ×4`
- … (tronqué)

## 5. Erreurs rencontrées

20 sorties en erreur ou divergentes. Les premières :

- **T1** : journal/sessions/b046e3ea-f5b2-45d2-b9d2-7f008f8131c6/: total 1948 drwxr-xr-x. 1 stephane stephane      80 21 déc 14:11 . drwxr-xr-x. 1 stephane stephane   39328 21 déc 14:11 .. -rw-r--r--. 1 stephane
- **T2** : XDG_SEAT_PATH=/org/freedesktop/DisplayManager/Seat0 QUARTUS_ORIG_LIBPATH=/home/stephane/fpga-compat/lib64:/home/stephane/fpga-compat/usr/lib64 MOZ_GMP_PATH=/usr/lib64/mozilla/plugins/gmp-gmpopenh264/s
- **T3** : ### 🤖 Assistant  ⏵ Envoi lent de `pcie status` à la console Nios et lecture des registres  - **bash** `{"command": "cd ../FPGA-Stratix-V && source tools/quartus_env.sh >/dev/null 2>&1 || true; export 
- **T3** : 2972:2038://      altpcietb_ltssm_mon ltssm_mon ( .dummy_out (ltssm_dummy_out), .ep_ltssm (5'h0), .rp_clk (sim_pipe_pclk_out), .rp_ltssm (ltssmstate), .rstn (npor)); 2977:⏵ Vérification du design de r
- **T3** : [stderr] Traceback (most recent call last):   File "<stdin>", line 5, in <module> io.UnsupportedOperation [exit code: 1]
- **T3** : # Journal de bring-up — 2026-09-25 → 2026-12-01  > Trace datée des constats faits sur `Hauru` (Dell Precision Tower 7910, openSUSE > Tumbleweed, 2× Xeon E5-2687W v3, 2× Quadro RTX 5000, 1 carte Strati
- **T3** : total 83924 drwxr-xr-x. 1 stephane stephane      592  2 déc 13:29 . drwxr-xr-x. 1 stephane stephane      304  2 déc 19:37 .. -rw-r--r--. 1 stephane stephane    10620  2 déc 13:27 otma_bringup.asm.rpt 
- **T3** : 2975:        Warning (14320): Synthesized away node "system:inst_system|altpcie_sv_hip_avmm_hwtcl:pcie1|altpciexpav128_app:avalon_bridge|altpciexpav128_rx:rx|altpciexpav128_rx_cntrl:rx_pcie_cntrl|scfi
- **T3** : gspca main driver HD WebCam 2MP HD WebCam 2MP USB3. 0 capture: USB3. 0 captur USB3. 0 capture: USB3. 0 captur SPCA2100 PC Camera: PC Camera SPCA2100 PC Camera: PC Camera --- total 80 drwxr-xr-x. 1 ste
- **T6** : stephane tty2         :0               Tue Dec 22 11:56:15 2026 - still logged in           reboot   system boot  7.3.0-1-default  Tue Dec 22 11:53:29 2026 - still running             stephane tty2   
- **T9** : BootAfterBiosUpdate len 1 ascii: . DIAGEEPROM_VAR len 2048 ascii: 3...%.W\.k6B... ...ePSA quick test pass..Q.bS.i6B... ...Fan - The (Hard Drive Fan 3) fan is running faster than expected..Q.8R.i6B... 
- **T13** : -rw-r--r--. 1 stephane stephane      691 21 déc 15:22 mlp_tile_test.map.summary -rw-r--r--. 1 stephane stephane   174446 21 déc 15:24 mlp_tile_test.pin -rw-r--r--. 1 stephane stephane      374 21 déc 
- **T13** : 2972:2038://      altpcietb_ltssm_mon ltssm_mon ( .dummy_out (ltssm_dummy_out), .ep_ltssm (5'h0), .rp_clk (sim_pipe_pclk_out), .rp_ltssm (ltssmstate), .rstn (npor)); 2977:⏵ Vérification du design de r
- **T13** : # Journal de bring-up — 2026-09-25 → 2026-12-01  > Trace datée des constats faits sur `Hauru` (Dell Precision Tower 7910, openSUSE > Tumbleweed, 2× Xeon E5-2687W v3, 2× Quadro RTX 5000, 1 carte Strati
- **T13** : #!/usr/bin/env bash # ============================================================================= # quartus_env.sh — environnement Quartus Prime Standard 21.1 pour la carte #                  Storey

## 6. Commits

- docs(hauru): particularités PCIe/BIOS du T7910 (recherche web)" && git log --oneline -2
- docs(hauru): reboot à chaud T7910 réglé par Primary Video Slot CPU1 et Pcie LinkSpeed Auto" && git log --oneline -2
- docs(hauru): corrige — le reboot à chaud OS du T7910 n'est pas réglé" && git log --oneline -3
- docs(hauru): test LEDs — PERST# bien asserté/relâché, blocage après le reset" && git log --oneline -2
- docs(hauru): reboot à chaud T7910 — cause méthode reset EFI, corrigé par reboot=pci" && git log --oneline -2

