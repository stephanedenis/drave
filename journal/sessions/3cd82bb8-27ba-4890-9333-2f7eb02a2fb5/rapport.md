# Session 3cd82bb8 — Tu travailles sur deux dépôts

> **Journaux :** [le jour](../../2026-12-05/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `3cd82bb8-27ba-4890-9333-2f7eb02a2fb5` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-05 10:44 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 83 |
| Appels d'outils | 148 |
| Fichiers touchés | 23 |
| Commandes | 60 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu travailles sur deux dépôts locaux : `/home/stephane/Data13TB/stephane/GitHub/equipment-rig` (le banc FPGA « rig ») et `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V` (les cartes FPGA Stratix V Storey Peak). Ta tâche : vérifier et compléter les renvois croisés entre les deux, pour qu'un lecteur puisse reproduire les expériences sans doublon ni référence manquante. Tu ne commites rien ;  … [2873 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu travailles sur deux dépôts locaux : `/home/stephane/Data13TB/stephane/GitHub/equipment-rig` (le banc FPGA « rig ») et … [3153 caractères tronqués]

*148 appels d'outils.* Actions notables :

- bash — Liste racine des deux dépôts
- bash — Statut git du dépôt rig
- bash — Statut git du dépôt FPGA
- bash — Liste docs du rig
- bash — Liste docs du dépôt FPGA
- read
- bash — Compte les renvois croisés dans le rig
- bash — Repère les renvois au rig dans le dépôt FPGA
- bash — Cherche les procédures SVF et hack 2e HIP
- bash — Cherche options SVF précises et ftdi_location
- bash — Liste captures et inventaire du rig
- bash — Cherche options SVF dans Qtrinet
- bash — Vérifie dossiers de captures
- bash — Vérifie existence jtag-rig.md
- … et 102 autres

**Synthèse produite :**

⏵ Bilan final des renvois croisés

\## Périmètre

Deux dépôts, **aucun commit** : 23 fichiers Markdown modifiés (12 dans `equipment-rig`, 11 dans `FPGA-Stratix-V`). Contrôle automatique des liens relatifs : **0 cassé** ; le seul signal restant (`references/storey-peak/README.md` → `eBay-storey-peak.png?raw=true`) est un faux positif, la query `?raw=true` étant valide sur GitHub.

\## Fichiers modifiés — `equipment-rig`

1. **`README.md`** — URL `github.com/stephanedenis/FPGA-Stratix-V` (dépôt sans remote) remplacée par lien local + mention « pas de remote public » ; ajout de `bios-rig.md` et `docs/bios/README.md` à l'index.
2. **`docs/adr/0002-dedicated-lab-nic.md`** — références vers `pcie-slots.md` (NIC sur `PEG0`/`J6B2`, en x1) et `stratix-pcie.md` (libérer `PEG0`).
3. **`docs/bios-rig.md`** — lien fantôme `docs/jtag-rig.md` remplacé par `stratix-pcie.md` + `FPGA-Stratix-V/docs/toolchain.md` §4 ; renvoi à `bios-menu-capture` ; section « Voir aussi ».
4. **`docs/bios/README.md`** — URL de `bios-menu-capture` ; « Voir aussi » (bios-rig, pcie-slots, inventaire des cartes).
5. **`docs/boot-flow.md`** — « Voir aussi » (bios-rig, captures BIOS, `bios-menu-capture`, troubleshooting).
6. **`docs/fpga-workflow.md`** — nouvelle section « Carte Stratix V (Storey Peak) » : où sont designs/builds, build Quartus sur Hauru (pas sur le rig), scripts de programmation, `safe_idle`, hack 2ᵉ HIP ; « Voir aussi ».
7. **`docs/hardware.md`** — « Voir aussi » (inventaire des cartes, stratix-pcie, pcie-slots, `bios-menu-capture`).
8. **`docs/network.md`** — « Voir aussi » (NIC sur `PEG0`, déplacement vers PCH x1 pour libérer `PEG0`).
9. **`docs/pcie-slots.md`** — « Voir aussi » (projet-pcie-auto, inventaire-cartes, safe_idle) et renvoi à la négociation LTSSM.
10. **`docs/runbook.md`** — §7 « Ajouter une carte PCIe » : renvois pcie-slots, safe_idle/stratix-pcie, registre des cartes.
11. **`docs/stratix-pcie.md`** — procédure `safe_idle` dupliquée (compilation + SRAM + flash) remplacée par un lien vers `safe_idle/README.md` ; références FPGA + `bios-menu-capture` ; lien `projet-pcie-x1.md` rendu cliquable.
12. **`docs/troubleshooting.md`** — § « FPGA non détecté » : chaîne Stratix V (FT232H, `jtag_scan.sh`, `jtag_read_id.sh`, `jtag_program_svf.sh`, `quartus_pgm_otma.sh`) + renvois.

\## Fichiers modifiés — `FPGA-Stratix-V`

13. **`README.md`** — phrase fausse corrigée : les procédures de programmation (SVF, OpenOCD, 2ᵉ HIP) sont ici, pas dans `equipment-rig` ; l'inventaire des slots
… [3290 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/README.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/hardware.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/pcie-slots.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/stratix-pcie.md` | 0 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/fpga-workflow.md` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios-rig.md` | 0 | 5 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/bios/README.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/runbook.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/troubleshooting.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/boot-flow.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/network.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/equipment-rig/docs/adr/0002-dedicated-lab-nic.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/README.md` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/toolchain.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-auto.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/leds-lien.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/inventaire-cartes.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/carte-storey-peak.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/multicartes.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/projet-pcie-x1.md` | 0 | 3 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/journal-bringup.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/pcie_x1/README.md` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/safe_idle/README.md` | 0 | 2 |

### Commandes exécutées (échantillon)

- **T1** Liste racine des deux dépôts
- **T1** Statut git du dépôt rig
- **T1** Statut git du dépôt FPGA
- **T1** Liste docs du rig
- **T1** Liste docs du dépôt FPGA
- **T1** Compte les renvois croisés dans le rig
- **T1** Repère les renvois au rig dans le dépôt FPGA
- **T1** Cherche les procédures SVF et hack 2e HIP
- **T1** Cherche options SVF précises et ftdi_location
- **T1** Liste captures et inventaire du rig
- **T1** Cherche options SVF dans Qtrinet
- **T1** Vérifie dossiers de captures
- **T1** Vérifie existence jtag-rig.md
- **T1** Structure de hardware.md
- **T1** Structure des autres docs du rig
- **T1** Détecte les liens Markdown cassés
- **T1** Inspecte lien image eBay
- **T1** Cherche références jtag-rig et dépôts voisins
- **T1** Lit README bios-menu-capture
- **T1** Repère renvois et structure docs FPGA
- **T1** Lit section PCIe de hardware.md
- **T1** Lit références pcie_x1 et projet
- **T1** Vérifie les remotes git
- **T1** Lit sections FPGA du runbook et troubleshooting
- **T1** Lit scripts build et JTAG
- **T1** Vérifie si references est versionné
- **T1** Lit journal-bringup extraits
- **T1** Lit fetch_reference_design.sh
- **T1** Cherche chemins .md cités en backticks
- **T1** Vérifie script capture et dossier captures
- **T1** Lit ADR 0002
- **T1** Lit fins de network, boot-flow, troubleshooting
- **T1** Vérifie les branches par défaut
- **T1** Lit fin de hardware.md
- **T1** Lit journal-pcie-x1 et fin multicartes
- **T1** Lit sections programmation projet x1
- **T1** Vérifie remote du clone storey-peak
- **T1** Vérifie fin du runbook
- **T1** Vérifie le diff du rig
- **T1** Relit les diffs principaux du rig
- … et 20 autres

## 4. Mesures et résultats marquants

- **T1** `FPGA-Stratix-V/device/5SGSKF40I3LNAC.md:98:  Kernel 1 : batch V14 L2 distance (timing à corriger : 129 → 200 MHz)`
- **T1** `[still running after 60000ms; moved to background job bash-2074]`
- **T1** `1. **Capture V4L2** en YUYV (résolution choisie, 800×600 par défaut), avec **trames de chauffe**`
- **T1** `2. **Empreinte perceptuelle** (image réduite 80×60, seuil) : elle est stable malgré le bruit`
- **T1** `docs/multicartes.md:21:- **CPU2** (bus `9f`–`ff`, NUMA node 1) : les 2 slots ×16 pour les cartes FPGA.`
- **T1** `docs/multicartes.md:32:- La carte consomme **x8** (un Hard IP) — le port amont du slot est ×16.`
- **T1** `docs/multicartes.md:48:> slot ×16. Vérifier que ses slots aval sont **câblés ×16** (beaucoup ne le sont qu'en ×8),`
- **T1** `docs/carte-storey-peak.md:120:| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T1** `Les 5 slots éloignés du CPU sont des **x1 Gen2** (une lane PCH chacun, ~500 Mo/s`
- **T1** `- Port amont `a0:02.0` : `LnkCap Width x16`, `LnkSta Width x8` → **le ×8 vient de`
- **T1** `d'usine se configure en **endpoint PCIe x8** (BAR0 256 Mo) : ce n'est pas ce qu'un`
- **T1** `- Une programmation SRAM prend **~4 min** : le `.sof` est décompressé en 25 Mo et poussé`
- **T1** `à 2 MHz. Prévoir le temps, ne pas interrompre.`
- **T1** `- L'écriture flash (32 Mo) est plus longue encore : la lancer en arrière-plan et`
- **T1** `# --depth 1 : le ref design contient un .stp de 22 Mo`
- **T1** `pp-sp-reference-design/constraints/timing.sdc    horloges (dont CLK_QSFP_OSC 644,53 MHz)`
- **T1** `compilation ; passer à 2×8 Go pour le dual-channel.`
- **T1** `- Dimensionnement indicatif du ring à 4 nœuds : 4,8 Go/s utiles par lien ; le trafic`
- **T1** `débit — **le ring n'est quasi jamais le goulot**, c'est la DDR3 (9,7 Go/s) qui l'est.`
- **T1** `lecture (`-o "e;fichier.jic;EPCQ256"`, 17 min pour 32 Mo) et l'écriture`
- **T1** `| [`captures/bios-main-2x.png`](captures/bios-main-2x.png) | Même image ×2 (nearest), pour la lisibilité en documentation |`
- **T1** `**Méthode.** Capture VGA-USB en **800×600 YUYV** (12 trames de chauffe, mmap correct), puis **median cut 4 couleurs sans dithering** et remappage : le boîtier décale le noir du BIOS vers un **bleu som`
- **T1** `(BAR0 256 Mo) : dans un slot PCH x1, c'est ce qui bloque le POST. Le bitstream`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : (no output) [exit code: 1]

