# Plan de session — a1801d4d-74cf-44ec-a409-c240e11ff56c

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : terminé` quand la session se retire.

- **Session** : `a1801d4d-74cf-44ec-a409-c240e11ff56c`
- **Rôle** : reprise des chantiers FPGA (A5.4), bring-up 40G / ring
- **Périmètre** : A5.4
- **Fichiers réservés** : `reports/rapport-fpga-jtag-4-sur-4.md`, `reports/fpga-jtag-4-sur-4.json`, `reports/rapport-fpga-40g-horloge-loopback.md`, `reports/fpga-40g-horloge-loopback.json`, `docs/pilotage/backlog/A5.4-fpga.md`, `docs/pilotage/roadmap-a-moteur.md`, `docs/pilotage/en-cours.md`, `journal/sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/`
- **Heartbeat** : 2026-12-21 11:30 EST
- **Prochaine action** : confirmer le rail 3,3 V en alimentant une carte directement dans un slot PCIe de PC (hors rig), puis retester le lien AOC/NIC 2/2 ; ensuite design deux ports QSFP0+QSFP1
- **État** : actif (reprise 21/12)

## Récit 21/12 — diagnostic AOC sous tension

- Les AOC 10Gtek 40G OEM (`BCSA40OC0809`/`0842`) fonctionnent en boucle NIC↔NIC (40G 2/2,
  carrier=1, speed=40000) et les DAC passifs carte↔carte donnent 3 liens `0xA5A503E3`.
- Les modules AOC dans les cages FPGA lisent leur alimentation à **2,68 V** (octets SFF-8636
  26–27 : `0x68b4`/`0x68c1`, soit 2,680–2,682 V) contre **3,25 V** côté NIC (`0x7f00`) ; hors spec
  QSFP+ (3,135–3,465 V). L'écart persiste : une ou quatre cartes, slots ou riser 12 V avec DC-DC,
  cage QSFP0 ou QSFP1, carte 1-3.1 ou 1-3.2.
- Côté FPGA : statut `0xA5A503E6`, `WORD_LOCKS=0`, `AM_LOCKS=0`, CDR intermittent, Tx LOS `0xF0`/`0xFF`.
  Éliminé : VOD 10/50/63, RX EQ 1/7/16, polarités/ordre des voies, réglages transceiver usine,
  common mode 0,80 V, power override `byte93=0x03`, reset `byte93=0x80` puis `0x03`, Page 03h
  squelch (non supporté, `byte194=0x00`), scans GPIO banques 3C et 7B, changements carte/cage/câble.
- Conclusion : le rail 3,3 V des cages est à 2,68 V dans le montage testé ; les modules actifs AOC
  sont inopérants sous cette tension, les DAC passifs restent OK. Prochain test : une carte
  directement dans un slot PCIe de PC (hors rig), relever à nouveau la Vcc du module et retester
  le lien AOC/NIC 2/2.
