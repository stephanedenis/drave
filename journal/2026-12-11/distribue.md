# 2026-12-11 — Régions, flux, protocoles, budgets, pannes

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (23)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 08:18 | `dce793b20` | A5.4 — le MAC/PCS 40G tient dans la Stratix V (18 366 cellules, fit 3:49) et se programme sur 4/4 cartes ; le lien reste down (0/2), l'AOC côté NIC est à vérifier | `plan-4-fpga-40g.md`, `A5.4-fpga.md`, `en-cours.md` (+9) |
| 08:54 | `092f26e89` | A5.4 — trois bitstreams 40G (un port, deux ports, reconfig) programmés sur 4/4 cartes, toujours 0/2 liens : la NIC reste Disabled, l'AOC est à vérifier | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 09:25 | `dbc43bc02` | A5.4 — le registre d'état VJTAG est en place (marqueur 0xA5A5) mais le protocole du hub n'est pas lu ; la liaison 40G reste down (0/2) | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+7) |
| 11:42 | `d7051dbfa` | A5.4 — loopback série : la PCS ne s'aligne pas même avec son propre TX ; c'est l'initialisation par le bus `status` qui manque | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 12:16 | `43d481537` | A5.4 — un lecteur de registres `status` (VJTAG IR=3) : 0x000 = 0x00E01400, écriture sans effet ; le mux VIR=7 reste à corriger | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 13:00 | `a3a6439aa` | A5.4 — écritures `status` (0x3 sur 8 adresses, 0x00E01403) : aucun lien ; la faute locale s'explique par l'absence de partenaire RX | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 13:31 | `4b57a518d` | A5.4 — la carte des registres est introuvable des sources locales (sopcinfo, CSR chiffrés, exemples, guide 403) ; bascule vers le forwarding simulé | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+8) |
| 13:37 | `d4f5840d5` | A5.4 — le nœud de ring (forwarding, TTL, destination) est écrit et compile ; la simulation est bloquée par la licence Questa host-locked | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 13:43 | `476331cdc` | A5.4 — le nœud de ring passe 8/8 en simulation (Icarus 13) : forwarding, TTL, destination, diffusion, transparence, trame courte ; un bug de nibble trouvé et corrigé | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 13:47 | `c3e192ffc` | A5.4 — trois nœuds en chaîne : découverte [1,2,3], routage par destination et lien coupé, 4/4 en simulation | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 13:52 | `cc8bbcb7e` | A5.4 — FIFO et congestion : le nœud de ring passe 9/9 en simulation | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 14:22 | `bcdbbc5aa` | A5.4 — le NIC ne voit pas le lien : ports admin UP, sans carrier, phys_state Disabled | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 14:50 | `e9b14a7dd` | A5.4 — la carte des registres 40G est retrouvée (mgmt_memory_map) ; les lectures MIF via le status et via le reco rendent 0 | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 15:31 | `b02752065` | A5.4 — l'horloge 125 MHz est morte : la PCS/MAC tenue en reset, cause racine du lien | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+10) |
| 16:02 | `bc72fcbe1` | A5.4 — après écriture, les registres de l'IDT n'ont pas bougé : NVM vide (MINT=0), config non prise | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 17:03 | `3e50dbdbd` | A5.4 — statut e40 lu (0xA5A50004, tls=0, lf=1) : les deux cartes sans PLL TX ; le VJTAG alterne les registres | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:41 | `125ade9a7` | A5.4 — les MIF de reconfiguration du Qsys : sequences d'opcodes, pas registres adressables | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+13) |
| 18:48 | `1108b4e9a` | A5.4 — sections du MIF canal : PMA et PCS (dont PCS10G), une sequence complete pas des registres | `A5.4-fpga.md`, `en-cours.md`, `roadmap.md` (+9) |
| 20:03 | `774370eaf` | A5.4 — les quatre premieres adresses MIF rendent 0 : protocole a inspecter | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:06 | `59029ccc5` | A5.4 — la MIF est un flux d'enregistrements (SOM/type/data/EOM), pas un espace de registres | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 20:17 | `4af491c8e` | A5.4 — protocole UIF decode : 5 registres (LCH/PCH/STATUS/OFFSET/DATA), sequence d'acces | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 21:22 | `d81c7bf70` | A5.4 — PROTOCOLE COMPLET : le STATUS (0x3A) est le GO, jamais ecrit jusqu'ici | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |
| 22:40 | `2ffd2b1aa` | A5.4 — lecture UIF : statut bit6=busy/bit7=erreur, DATA=uif_readdata si !busy et mode READ | `A5.4-fpga.md`, `en-cours.md`, `README.md` (+12) |

## Sessions actives ce jour

- `7a735ad3-cc0e-41e1-b91f-478c2ac09952` — Ajout carte 2x 40Gbps boucle FPGA (début 2026-12-10 12:35, 34.1 h) → [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md)

## Mesures et rapports touchés

- [reports/INDEX.md](../../reports/INDEX.md)
- [reports/rapport-horloge-125m.md](../../reports/rapport-horloge-125m.md)
- [reports/rapport-idt-relecture.md](../../reports/rapport-idt-relecture.md)
- [reports/rapport-mif-4addr.md](../../reports/rapport-mif-4addr.md)
- [reports/rapport-mif-protocole.md](../../reports/rapport-mif-protocole.md)
- [reports/rapport-mif-sections.md](../../reports/rapport-mif-sections.md)
- [reports/rapport-nic-etat-ports.md](../../reports/rapport-nic-etat-ports.md)
- [reports/rapport-reconfig-mif.md](../../reports/rapport-reconfig-mif.md)
- [reports/rapport-registres-reconfig.md](../../reports/rapport-registres-reconfig.md)
- [reports/rapport-ring-40g-phy.md](../../reports/rapport-ring-40g-phy.md)
- [reports/rapport-ring-chain-sim.md](../../reports/rapport-ring-chain-sim.md)
- [reports/rapport-ring-forwarding-sim.md](../../reports/rapport-ring-forwarding-sim.md)
- [reports/rapport-statut-stable.md](../../reports/rapport-statut-stable.md)
- [reports/rapport-uif-go.md](../../reports/rapport-uif-go.md)
- [reports/rapport-uif-lecture.md](../../reports/rapport-uif-lecture.md)
- [reports/rapport-uif-protocole.md](../../reports/rapport-uif-protocole.md)

<!-- notes -->

<!-- /notes -->
