# 2026-12-10

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-10/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**1 commits** · **1 session(s)** · **1 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| memoire | 1 | [memoire.md](memoire.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 0.4 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 12:55 | `eaa19930b` | A5.4 — la NIC 2×40G est installée : x8 Gen3 natif, deux ports 40G, NUMA 1 ; le câblage B ferme la boucle, 2/2 liens down en attendant la PHY 40G |

## Le récit de la journée (écrit à la main)

<!-- notes -->
**La NIC 2×40G est installée.** Mellanox ConnectX-3 Pro MCX314A-BCCT en **Slot1_CPU2** (la Radeon
retirée), **x8 Gen3** natif, **NUMA 1**, deux ports 40G ; les deux liens sont **down** — la PHY 40G
des cartes n'émet pas encore. Le câblage **B** (2 AOC + 3 DAC) est en place ; **G6a** est fait,
**G6b** attend **G3**. Fiche : [rapport-nic-40g-hauru.md](../../reports/rapport-nic-40g-hauru.md).
<!-- /notes -->
