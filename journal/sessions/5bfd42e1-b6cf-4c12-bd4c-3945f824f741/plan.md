# Plan de session — travaux non-FPGA (N6.6f, puis la nuit N2/N4)

> **Mandat demandé par l'humain le 2026-12-14** : « avance sur les travaux ne nécessitant pas de FPGA ».
> On prend la file non bloquée hors matériel : **N6.6f** (le moteur DRVM exécute les blocs
> `identite`/`flou`), puis on prépare la nuit (N2/N4) sans toucher A5.4.

- **Session** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`
- **Rôle** : **N6.6f + nuit non-FPGA** — l'exécution des blocs RSN par le moteur, puis la file N non matérielle.
- **Périmètre** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.
- **Fichiers réservés** : les mêmes ; aucun autre écrivain.
- **Heartbeat** : 2026-12-14 17:50 EST
- **Prochaine action** : N6.6f **fait** (commit 4b6242b09) ; nuit préparée (banc critère palier 1 v2 pré-enregistré ; chaîne porte propre 73M/142M prête) — lancer à 19 h 30.
- **État** : actif
