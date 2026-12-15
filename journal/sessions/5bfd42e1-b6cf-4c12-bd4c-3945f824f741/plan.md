# Plan de session — travaux non-FPGA (N6.6f, puis la nuit N2/N4)

> **Mandat demandé par l'humain le 2026-12-14** : « avance sur les travaux ne nécessitant pas de FPGA ».
> On prend la file non bloquée hors matériel : **N6.6f** (le moteur DRVM exécute les blocs
> `identite`/`flou`), puis on prépare la nuit (N2/N4) sans toucher A5.4.

- **Session** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`
- **Rôle** : **N6.6f + nuit non-FPGA** — l'exécution des blocs RSN par le moteur, puis la file N non matérielle.
- **Périmètre** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.
- **Fichiers réservés** : les mêmes ; aucun autre écrivain.
- **Heartbeat** : 2026-12-14 19:56 EST
- **Prochaine action** : N2 porte propre **2,6835** (142 M q28) écrit et committé ; suites : contrôle 142 M aléatoire, lr, corpus plus large ; clôture de session.
- **État** : actif

- **Fait — N6.6f** (`4b6242b09`) : le moteur exécute les blocs `identite`/`flou` ; document RSN valide, identique au codec (`4cfe5c19…`), **11/11** contrôles, `RSN_BLOC`/`RSN_HASH` (code 3), porte `porte-rsn` **8 cas**.
- **Fait — critère palier 1 v2** (`ae2998116`, robustesse `a644bc0ca`) : pré-enregistré (`3dd10e161`) ; q28 142 M **refusé d'une règle** (boucle 8 o) à la graine 1 234 ; **2/3 graines** en robustesse ; 73 M de deux (**1/3** graines) ; 34 M de trois ; contrôles refusés.
- **Fait — N4.9** (`f562e40ca`, correction `faa5df791`) : consignes courtes **35/40** mots tenus au 142 M (préfixe), **27–31/40** au 34 M pré-entraîné (base 0/40) ; **exact 0/40** (arrêt non appris) ; N4.8 (0/40) init absente.
- **En cours — nuit N2** : `work/n2-clean-nuit/` — GPU1 : 73 M (init palier 1), 73 M aléatoire, 34 M lr 1e-4 ; GPU0 : 142 M (init q28) après critère et N4 ; mesures `porte-n2.sh --mode mesure` + courbes.
- **Fait — N2 porte propre** (`N2` résultat) : 142 M q28 **2,6835** val / 2,7368 test (référence 2,7856 ; −0,1021 ; reste 0,1835) ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M init palier 1 2,9303 ; déterministe, permutation sensible (`reports/rapport-n2-porte-propre-142m.md`).
