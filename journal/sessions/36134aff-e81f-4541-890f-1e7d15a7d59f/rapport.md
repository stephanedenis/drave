# Session 36134aff — Tu travailles depuis le poste

> **Journaux :** [le jour](../../2026-12-05/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `36134aff-e81f-4541-890f-1e7d15a7d59f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-05 15:07 |
| Durée | 1.0 h |
| Tours | 1 |
| Messages | 46 |
| Appels d'outils | 58 |
| Fichiers touchés | 0 |
| Commandes | 54 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles depuis le poste de contrôle « hauru » (la machine où tu es). Le banc « rig » est une machine sans disque à l'adresse 10.42.0.21, accessible uniquement par SSH via cette commande (elle charge la config, la clé et le known_hosts) :   bash /home/stephane/Data13TB/stephane/GitHub/equipment-rig/scripts/rigctl.sh ssh '<commande>' Le dépôt du banc est /home/stephane/Data13TB/stephane/GitHub … [4369 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles depuis le poste de contrôle « hauru » (la machine où tu es). Le banc « rig » est une machine sans disque à … [4649 caractères tronqués]

*58 appels d'outils.* Actions notables :

- bash — Vérifier existence SVF et fichiers rigctl
- bash — Lire le script rigctl
- todo_write
- bash — Tester la connexion SSH au rig
- bash — Lister les root ports PCIe visibles
- bash — Lister les chemins USB des FTDI
- bash — Lire les ftdi_location sysfs
- bash — Arbre PCIe complet du rig
- bash — Lister les entrées ftdi_sio et locations
- bash — Lire LnkCap/LnkSta des ponts visibles
- bash — Vérifier espace /tmp et OpenOCD sur le rig
- bash — Copier le SVF de 52 Mo sur le rig
- bash — Comparer les md5 du SVF local et distant
- bash — Décharger ftdi_sio sur le rig
- … et 43 autres

**Synthèse produite :**

⏵ Rapport final — synthèse des 4 programmations et diagnostic des slots

\# Rapport — programmation SRAM des 4 Storey Peak et énumération PCIe

**Rig** `gw-b856d` (noyau 6.12.118), **2026-12-05 15:08–15:35**. Aucun commit, aucun document modifié.

\## Verdict

| | Résultat |
|---|---|
| Programmation SVF | **4/4 OK** — 20 commandes, **0 erreur**, 42,84–42,88 s chacune |
| Énumération PCIe | **0/4** — aucun endpoint `1414`/Altera après rescan |
| Largeur réelle lue | **aucune** — pas de root port, donc pas de `LnkCap`/`LnkSta` d'endpoint |
| Cause | **plateforme** : les 4 root ports des slots FPGA sont absents de l'espace de configuration ; seule exception `00:01.0` (PEG x16), occupée par la NIC |

\## 1. État initial

**Ports PCIe visibles (5 seulement, sur 22 devices) :**

| Pont | Origine | LnkCap | LnkSta | Derrière |
|---|---|---|---|---|
| `00:01.0` | PEG CPU | Port #2, **8 GT/s, x16** | 2,5 GT/s **x1** | NIC Realtek `01:00.0` |
| `00:1c.0` | PCH RP1 | 5 GT/s, **x1** | 2,5 GT/s x1 | GTX 750 Ti `02:00.0` (+audio) |
| `00:1c.1` | PCH RP2 | 5 GT/s, x1 | 2,5 GT/s x1 | Quadro 2000 `03:00.0` (+audio) |
| `00:1c.2` | PCH RP3 | 5 GT/s, x1 | 2,5 GT/s x1 | GT 430 `04:00.0` (+audio) |
| `00:1c.3` | PCH RP4 | 5 GT/s, x1 | 2,5 GT/s x1 | Pericom PCIe→PCI-X `05:00.0` → RAID SiI 3124 `06:00.0` |

**Absents de l'espace de configuration** (`setpci` → « No devices selected ») : `00:01.1`, `00:01.2` (PEG1/PEG2) et `00:1c.4`, `1c.5`, `1c.6`, `1c.7` (RP05–RP08).
Le DMI déclare 5 slots (`J6B2`=PEG0, `J6B1`=1c.3, `J6D1`=1c.4, `J7B1`=1c.5, `J8B4`=1c.6), tous « In Use » — **champ statique et faux**, documenté comme tel : les fonctions `1c.4`–`1c.6` n'existent pas.

**FTDI** : 4 × FT232H `0403:6014` (dev 004–007) sur le hub Terminus `1a40:0101` (bus 1, port 3) → **`1-3.1`, `1-3.2`, `1-3.3`, `1-3.4`**. Les chemins ont changé depuis la dernière session (`2-1.3.x` → `1-3.x`) : à re-lire après tout rebranchement. Au boot, `ftdi_sio` était lié (4 `ttyUSB`).

\## 2. Préparation

- SVF : `FPGA-Stratix-V/work/x1/otma_bringup.svf` — **53 874 245 o**, md5 `a067f1ea…c4e490` ; copié sur le rig en 25,9 s, **md5 identique** (`/tmp`, tmpfs 3,9 Go).
- `sudo -n modprobe -r ftdi_sio` : OK, 4 `ttyUSB` → 0, modules `ftdi_sio`+`usbserial` restés déchargés pendant les 4 programmations.
- OpenOCD **0.12.0** sur le rig, `interface/ftdi/um232h.cfg` présent.

\## 3. Programmation (commande exacte, 6 MHz)

```
openocd -f interface/ftdi/um232h.cfg -c "ftdi_location <loc>" -c "adapter speed 6000" \
  -c "transp
… [5676 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** Vérifier existence SVF et fichiers rigctl
- **T1** Lire le script rigctl
- **T1** Tester la connexion SSH au rig
- **T1** Lister les root ports PCIe visibles
- **T1** Lister les chemins USB des FTDI
- **T1** Lire les ftdi_location sysfs
- **T1** Arbre PCIe complet du rig
- **T1** Lister les entrées ftdi_sio et locations
- **T1** Lire LnkCap/LnkSta des ponts visibles
- **T1** Vérifier espace /tmp et OpenOCD sur le rig
- **T1** Copier le SVF de 52 Mo sur le rig
- **T1** Comparer les md5 du SVF local et distant
- **T1** Décharger ftdi_sio sur le rig
- **T1** Programmer la carte 1 (1-3.1)
- **T1** Rescan PCI et recherche Altera après carte 1
- **T1** Sonder les root ports PCH masqués 1c.4-1c.7
- **T1** Programmer la carte 2 (1-3.2)
- **T1** Rescan PCI et recherche Altera après carte 2
- **T1** Programmer la carte 3 (1-3.3)
- **T1** Rescan PCI après carte 3
- **T1** Programmer la carte 4 (1-3.4)
- **T1** Rescan PCI final après carte 4
- **T1** Lire le modèle de carte mère et les slots DMI
- **T1** Détails des ponts PEG et PCH
- **T1** Table DMI des slots complète
- **T1** Explorer work/x1 et l'état du dépôt FPGA
- **T1** Lister la racine du dépôt FPGA
- **T1** Lister docs FPGA et lire build_x8.sh
- **T1** Lister docs du rig et chercher l'inventaire des slots
- **T1** Lire la section slots de hardware.md
- **T1** Lire le plan du design PCIe adaptatif
- **T1** Lire pcie-slots.md (occupation et largeurs)
- **T1** Lire stratix-pcie.md
- **T1** Lire l'inventaire des cartes (slots actuels)
- **T1** Lire les artefacts de build du SVF
- **T1** Commits récents et occupation des slots
- **T1** Journal PCIe x1 récent
- **T1** Sonder PEG1/PEG2 et RP08
- **T1** Chercher la reconstitution BIOS
- **T1** Extraire les items BIOS PCIe
- … et 14 autres

## 4. Mesures et résultats marquants

- **T1** `tmpfs           3.9G     0  3.9G   0% /tmp`
- **T1** `Time used: 0m42s880ms`
- **T1** `Time used: 0m42s840ms`
- **T1** `Time used: 0m42s839ms`
- **T1** `Time used: 0m42s836ms`
- **T1** `771b599 docs — renvois croisés rig, valeurs SVF testées (6 MHz/2,5 V), hack 2e HIP documenté — 11 fichiers`
- **T1** `(BAR0 256 Mo) : dans un slot PCH x1, c'est ce qui bloque le POST. Le bitstream`
- **T1** `| JTAG | 4 FT232H sur le hub (ports `2-1.3.1..4`), IDCODE `0x029070dd` ×4 | `openocd` |`
- **T1** `**165 écrans** capturés automatiquement (convertisseur VGA-USB, `/dev/video5`, 800×600),`
- **T1** `15:| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |`
- **T1** `37:> `device/5SGSKF40I3LNAC.md`) ne correspondent **pas** au D5. Le D5 = 172 600 ALM, 1 963 M20K.`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : -rw-r--r--. 1 stephane stephane 25070748 2026-12-02 13:27 references/pp-sp-reference-design/project/output_files/otma_bringup.sof -rw-r--r--. 1 stephane stephane 53874245 2026-12-03 08:33 work/x1/otma

