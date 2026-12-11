# 2026-12-10

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-10/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**4 commits** · **1 session(s)** · **2 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| docs | 2 | [docs.md](docs.md) |
| memoire | 2 | [memoire.md](memoire.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 10.3 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 12:55 | `eaa19930b` | A5.4 — la NIC 2×40G est installée : x8 Gen3 natif, deux ports 40G, NUMA 1 ; le câblage B ferme la boucle, 2/2 liens down en attendant la PHY 40G |
| 12:59 | `fb40f9dba` | Journal — le récit du 10/12 : la NIC 2×40G installée, le câblage B et G6a ; G6b attend la PHY 40G |
| 13:43 | `c21ba967c` | Rig — l'accès est opérationnel par la clé dédiée (`ssh rig`) et 3/4 cartes répondent en JTAG ; le port USB 1-3.2 ne s'énumère pas |
| 13:47 | `e03109b13` | Plan — le 40G a une IP constructeur 40GBASE-R pour Stratix V : le PCS, le deskew et le JTAG Avalon sont fournis ; il reste les broches QSFP et les deux cages |

## Le récit de la journée (écrit à la main)

<!-- notes -->
**La NIC 2×40G est installée.** Mellanox ConnectX-3 Pro MCX314A-BCCT en **Slot1_CPU2** (la Radeon
retirée), **x8 Gen3** natif, **NUMA 1**, deux ports 40G ; les deux liens sont **down** — la PHY 40G
des cartes n'émet pas encore. Le câblage **B** (2 AOC + 3 DAC) est en place ; **G6a** est fait,
**G6b** attend **G3**. Fiche : [rapport-nic-40g-hauru.md](../../reports/rapport-nic-40g-hauru.md).
<!-- /notes -->
