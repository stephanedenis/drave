# Session 74cd6664 — Modèle neuronal multicouche sur FPGA

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `74cd6664-694b-4447-a079-0a2995824089` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 15:52 |
| Durée | 1.6 h |
| Tours | 3 |
| Messages | 139 |
| Appels d'outils | 187 |
| Fichiers touchés | 15 |
| Commandes | 131 |
| Sous-agents | 0 |
| Commits | 6 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Évalue la possibilité de faire un modèle neuronal à poids fixe multicouche sur fpga

**Tour 2** — go

**Tour 3** — continue

## 2. Déroulé, étape par étape

### Tour 1 — Évalue la possibilité de faire un modèle neuronal à poids fixe multicouche sur fpga

*74 appels d'outils.* Actions notables :

- bash — Lister la racine et les dossiers principaux
- grep
- read
- bash — Chercher les mentions de poids fixe ou virgule fixe
- bash — Lister journaux récents et état git
- bash — Lister implantation, sessions et dépôt FPGA voisin
- bash — Lister work et tailles des documents clés
- bash — Chercher fixed-weight / poids gelés dans docs et reports
- bash — Lire le modèle natif et le README
- bash — Vérifier le DRVM réel et inspecter le manifeste
- bash — Lire le banc A/B du bloc fonctionnel
- bash — Lire la fiche carte et le PE événementiel
- bash — Lire le script de coût FPGA et le JSON des listes
- bash — Vérifier le nombre de DSP et le rapport PE
- … et 45 autres

**Synthèse produite :**

⏵ Évaluation terminée et commitée : MLP fixe int8 faisable sur une carte, conditions posées

**Verdict.** Oui pour un **MLP multicouche à poids fixés** (entraînés hors ligne, gelés à l'inférence), en **int8 résident sur une carte** Stratix V GS D5, avec le contrat P0/P2. Non pour le **ternaire post-entraînement**, non pour des **poids aléatoires non entraînés** comme modèle général, et non comme concurrent du GPU sur le débit dense. Ce n'est pas non plus une réponse au coût du modèle natif 11 M, dont l'attention porte 84,4 % de l'arithmétique.

**Chiffres mesurés** sur le MLP réel 224→2304→224 (FFN `up/down` du bloc `b0`, 1 032 192 poids) :
- **Fit M20K** : int8 = 1,03 Mo = **413 M20K**, soit **21,0 %** du total (23,4 % du M20K utile) ; int4 10,5 % ; ternaire 2 bits dense 5,3 % ; f32 84,1 % du total (93,5 % de l'utile, tendu). Capacité sur puce : ≈ **4,22 M poids int8** (8,43 M int4, 16,87 M ternaire).
- **Calcul** : **3,25 µs** théoriques à 1 590 DSP × 200 MHz (1 MAC/DSP/cycle), 6,5–13 µs à 50–25 % d'utilisation, 5,9–23,6 µs à 110 MHz ; bande passante requise 318 Go/s, soit 16–32 % de la bande M20K brute.
- **Qualité** : chemin entier int8 (activations int8, accumulateur int32) sur vraies activations `ln2` : **1,26–1,33 %** d'erreur L2 médiane (max 2,08 %) ; int4 **8,1 %** ; ternaire TWN **83,5 %**. Contrôles négatifs : poids permutés 1,33, mélangés 1,05, entrée bruitée 0,70 %, entier/flottant 9e-16.
- **Concurrent** : à 380 Go/s VRAM, le GPU lit ces 1,03 Mo int8 en ≈ 2,7 µs (hors lancement) : pas de victoire brute garantie. L'avantage FPGA est la **résidence**, le **déterminisme** et l'énergie potentielle (non mesurée).

**Conditions et bloquants.** Il manque la tuile DSP dense + bancs M20K, le séquenceur, la ReLU/requantification et le chemin de chargement/lecture. Le PE événementiel et le lecteur DDR3 existent, mais le lien hôte est le vrai point dur : **PCIe non énuméré dans le rig, NIC 0/2**, seuls 3 liens DAC carte↔carte ; un premier essai est possible par bitstream + JTAG (auto-test), pas comme service. **Licence Quartus d'évaluation à renouveler avant le 2026-12-24.** Un excédent > 4,2 M poids int8 bascule vers DDR3 (9,66 Go/s, ≈ 107 µs par Mo) ou 4 cartes quand le ring/la NIC seront opérationnels.

**Prochaine action** : jalon P2-lite sous P0 — tuile DSP + bancs M20K, simulation bit-exacte puis synthèse Quartus (M2/M3), avant l'auto-test carte et toute mesure de service.

**Artefacts** : fiche [reports/rapport-modele-poids-fixe-fpga.md](reports/r
… [395 caractères tronqués]

### Tour 2 — go

*76 appels d'outils.* Actions notables :

- bash — Inspecter le dépôt FPGA voisin
- bash — Vérifier Quartus, iverilog, licence et machine
- bash — Lire le rapport PE et les fichiers de projet Quartus
- bash — Lire les bancs de test et l'environnement Quartus
- bash — Tester l'environnement Quartus et iverilog
- bash — Lire les fichiers de projet, contraintes et générateur d'événements
- todo_write
- bash — Inspecter l'état git et conventions du dépôt FPGA
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/rtl/mlp_tile.sv`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/gen_tuile_mlp_fpga.py`
- bash — Voir le format des fichiers .qpf existants
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tb/tb_mlp_tile.sv`
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/syn/mlp_tile.sdc`
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/syn/mlp_tile.qpf`
- … et 55 autres

**Synthèse produite :**

⏵ Tuile MLP FPGA implémentée, simulée bit-exacte et synthétisée : M2/M3 validés et commités

**Fait** — la tuile dense int8 `mlp_tile` (P=40 voies, 8 bancs M20K de 40 bits = 5 poids/mot, 1 DSP 18×18 par voie, accumulateur int32, pipeline 1 entrée/cycle) est écrite, vérifiée et synthétisée.

**M2 — simulation iverilog 13.0**

| couche | NIN | cycles/passage | divergences | contrôle négatif |
|---|---:|---:|---:|---|
| up | 224 | 227 | **0** / 80 | `acc[0]+1` → 2 divergences, rc=1 ✅ |
| down | 2 304 | 2 307 | **0** / 80 | `acc[0]+1` → 2 divergences, rc=1 ✅ |

2 passages par couche (redémarrage/remise à zéro vérifiés), poids int8 par tenseur, activations `ln2` réelles, `max |acc|` = 29 679 / 84 512 (int32 OK).

**M3 — Quartus 21.1.1, 5SGSMD5K1F40C1**

| config | ALM | regs | DSP | M20K | fmax cœur (reg→reg) | fmax global (E/S) | hold |
|---|---:|---:|---:|---:|---:|---:|---:|
| up (NIN=224) | **1 115** | 1 329 | **40** | **9** | **≈ 224,5 MHz** | 138,22 MHz | +0,187 ns |
| down (NIN=2304) | **1 119** | 1 336 | **40** | **66** | **≈ 220,8 MHz** | 124,53 MHz | +0,178 ns |

Le fmax global est bridé par le chemin registre de sortie → broche (DDIO, broches non affectées) ; le cœur passe 200 MHz avec ~0,5 ns de marge. Piège Quartus corrigé au passage : un tableau mémoire dans un bloc `generate` n'était pas inféré en M20K (99 989 cellules logiques) ; le sous-module `mlp_weight_bank` rétablit les 9 M20K.

**Extrapolation MLP complet (calculée, non synthétisée)** : 58+6 tuiles → **851 M20K (42,3 % de 2 014)** au layout mesuré, **707 M20K (35,1 %)** avec bancs down compactés, minimum brut 404 M20K (20,1 %) ; 39 tuiles = 1 560 DSP (98,1 %) et 43 641 ALM (25,3 %) ; latence simple 2 752 cycles ≈ 13,8 µs à 200 MHz (12,3 µs à 224 MHz).

**Artefacts et commits**
- Dépôt `FPGA-Stratix-V` : commit **`0b84cb5`** — `rtl/mlp_tile.sv`, `tb/tb_mlp_tile.sv`, `tools/run_mlp_tile.sh`, `sim/mlp_tile/{up,down}/`, `syn/mlp_tile*`, `docs/rapport-tuile-mlp-fpga.md`.
- Dépôt `Qtrinet` : commit **`f1e6c3e3f`** — `tools/gen_tuile_mlp_fpga.py`, [rapport-tuile-mlp-fpga.md](reports/rapport-tuile-mlp-fpga.md), [tuile-mlp-fpga.json](reports/tuile-mlp-fpga.json), mise à jour de [rapport-modele-poids-fixe-fpga.md](reports/rapport-modele-poids-fixe-fpga.md) et d'`en-cours`.

**Reste / suites** : v0 sans biais, ReLU, requantification ni réduction multi-tuiles ; pas de carte ni d'énergie mesurées ; licence Quartus à renouveler avant le 2026-12-24 ; le lien hôte reste bloqué (PCIe rig non énuméré, NIC 0
… [349 caractères tronqués]

### Tour 3 — continue

*37 appels d'outils.* Actions notables :

- bash — Choisir M/S et vérifier la requantification fixe
- bash — Vérifier l'erreur de bout en bout du chemin fixe
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/rtl/mlp_block.sv`
- write `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/gen_mlp_complet_fpga.py`
- write `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tb/tb_mlp_full.sv`
- bash — Générer les vecteurs et compiler le banc complet
- bash — Simuler la chaîne MLP complète (valide)
- bash — Exécuter le contrôle négatif de la chaîne complète
- bash — Créer le script M2b et compiler mlp_block dans Quartus
- bash — Vérifier l'avancement de la compilation de mlp_block
- bash — Tester le script de rejeu M2b complet
- job_output
- bash — Lire les résultats Quartus de mlp_block
- bash — Rapports de timing internes et E/S du bloc
- … et 19 autres

**Synthèse produite :**

⏵ Chaîne MLP complète et bloc post-traité validés en simulation et synthèse : M2b/M3b commités

**Fait** — j'ai poursuivi jusqu'à l'étage complet (biais + ReLU + requantification int8) et la **chaîne 224→2304→224 de bout en bout**.

**M2b — chaîne complète en simulation (iverilog)**
- `mlp_block` = tuile + biais `B[i]` + requantification fixe `q = clamp((acc*M + B + 2^(S-1)) >>> S, 0, 127)` avec **M=793, S=20** (B max absolu 2 902 951, int32 OK), pipeline 5 états.
- Un bloc de 40 voies réutilisé sur **58 groupes up** (2 320 sorties int8 avec 16 de padding) puis **6 groupes down** (240 accumulateurs int32 avec 16 de padding) : **2 560 comparaisons, 0 divergence**.
- Contrôle négatif (`hidden[0] ±1`, `down[0] +1`) : **2 divergences**, rc=1 ✅.
- Erreur bout en bout de ce vecteur vs float : **1,10 %** L2 ; `max |acc|` = 92 564 (up) / 84 810 (down).

**M3b — synthèse Quartus du bloc (`5SGSMD5K1F40C1`)**

| configuration | ALM | regs | DSP | M20K | fmax cœur | fmax global (E/S) | hold |
|---|---:|---:|---:|---:|---:|---:|---:|
| tuile up | 1 115 | 1 329 | 40 | 9 | ≈ 224,5 MHz | 138,22 MHz | +0,187 ns |
| tuile down | 1 119 | 1 336 | 40 | 66 | ≈ 220,8 MHz | 124,53 MHz | +0,178 ns |
| **bloc up + post** | **1 469** | 1 896 | **41** | **10** | **≈ 214,5 MHz** | 135,76 MHz | +0,128 ns |

Surcoût du post-traitement : +354 ALM, +1 DSP, +1 M20K, 5 cycles/voie. Le premier jet combinatoire avait 8,3 ns de chemin interne ; le pipeline en 5 états le fait passer sous 5 ns. Extrapolation MLP complet mise à jour : **855 M20K (42,5 %)** avec xmem/biais partagés, 982 (48,8 %) par bloc, 711 (35,3 %) avec bancs down compactés ; **38 blocs = 1 558 DSP (98,0 %) et 55 822 ALM (32,3 %)**.

**Scripts et artefacts**
- Dépôt `FPGA-Stratix-V`, commit **`1b640b3`** : `rtl/mlp_block.sv`, `tb/tb_mlp_full.sv`, `tools/run_mlp_full.sh`, `syn/mlp_block.{qpf,qsf}`, fiche `docs/rapport-tuile-mlp-fpga.md` mise à jour.
- Dépôt `Qtrinet`, commit **`e27a60d4c`** : `tools/gen_mlp_complet_fpga.py`, fiche [rapport-tuile-mlp-fpga.md](reports/rapport-tuile-mlp-fpga.md) et [tuile-mlp-fpga.json](reports/tuile-mlp-fpga.json) mis à jour, ligne d'état dans `en-cours`.
- `revue_documentation.py`, `porte-tableaux.sh`, `verifie_en_cours.py` : verts.

**Reste** : stockage résident des 64 groupes + réduction multi-tuiles (la simulation recharge les poids par groupe), synthèse du MLP complet, puis M4 carte JTAG et M5 latence/énergie ; licence Quartus à renouveler avant le 2026-12-24.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/modele_poids_fixe_fpga.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-modele-poids-fixe-fpga.md` | 1 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/docs/pilotage/en-cours.md` | 0 | 4 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/rtl/mlp_tile.sv` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/gen_tuile_mlp_fpga.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tb/tb_mlp_tile.sv` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/syn/mlp_tile.sdc` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/syn/mlp_tile.qpf` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/syn/mlp_tile.qsf` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tools/run_mlp_tile.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-tuile-mlp-fpga.md` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/docs/rapport-tuile-mlp-fpga.md` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/rtl/mlp_block.sv` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/gen_mlp_complet_fpga.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/FPGA-Stratix-V/tb/tb_mlp_full.sv` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister la racine et les dossiers principaux
- **T1** Chercher les mentions de poids fixe ou virgule fixe
- **T1** Lister journaux récents et état git
- **T1** Lister implantation, sessions et dépôt FPGA voisin
- **T1** Lister work et tailles des documents clés
- **T1** Chercher fixed-weight / poids gelés dans docs et reports
- **T1** Lire le modèle natif et le README
- **T1** Vérifier le DRVM réel et inspecter le manifeste
- **T1** Lire le banc A/B du bloc fonctionnel
- **T1** Lire la fiche carte et le PE événementiel
- **T1** Lire le script de coût FPGA et le JSON des listes
- **T1** Vérifier le nombre de DSP et le rapport PE
- **T1** Lire les rapports de précision, éparsité, encodage
- **T1** Lire les résultats ELM/réservoir/poids gelés
- **T1** Inspecter l'API de lecture DRVM
- **T1** Vérifier gitignore, ressources Quartus et résultat réservoir
- **T1** Lister les tenseurs du MLP réel et leurs formes
- **T1** Mesurer la quantification du MLP réel et ses contrôles
- **T1** Exécuter la mesure de quantification du MLP réel
- **T1** Corriger et exécuter la mesure de quantification
- **T1** Corriger le contrôle flottant et relire H1
- **T1** Lire l'état du lien hôte et du rig
- **T1** Lire capacités et manques actuels
- **T1** Lire les derniers rapports FPGA
- **T1** Lire rangement et index des rapports
- **T1** Inspecter la revue de documentation
- **T1** Lire les plans des sessions actives
- **T1** Lire les contrôles de navigation et compteurs
- **T1** Lancer la revue de documentation
- **T1** Comparer compteurs disque et en-cours
- **T1** Vérifier budget de reports/README et règles de taille
- **T1** Chercher un forward ou script d'évaluation du modèle natif
- **T1** Chercher un forward moteur natif en Python/Rust
- **T1** Lire drvm_infere et le forward de a62_routage_appris
- **T1** Chercher le forward natif Rust et les scripts FFN
- **T1** Vérifier torch et lire la suite du forward numpy
- **T1** Extraire les activations LN2 réelles du bloc b0
- **T1** Vérifier la date système et le corpus de validation
- **T1** Corriger et exécuter l'outil de mesure
- **T1** Relancer l'outil et inspecter les estimations
- … et 91 autres

## 4. Mesures et résultats marquants

- **T1** `journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md:13408:> **Objectif** (create) : Poursuivre en autonomie le programme R pendant plusieurs heures, en trois phases : (1) **La courbe de ca`
- **T1** `journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md:13412:{"goal":{"id":"goal-bfb8e6c0-949b-404d-bbe0-3ba820d30d3f","revision":1,"objective":"Poursuivre en autonomie le programme R pendant`
- **T1** `journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md:13632:> **Objectif** (complete) : Poursuivre en autonomie le programme R pendant plusieurs heures, en trois phases : (1) **La courbe de `
- **T1** `journal/sessions/8156fdcb-5033-4ba4-a5f3-f8a078e6e57e/digest.md:13636:{"goal":{"id":"goal-bfb8e6c0-949b-404d-bbe0-3ba820d30d3f","revision":2,"objective":"Poursuivre en autonomie le programme R pendant`
- **T1** `journal/sessions/fc167f70-be8b-4c63-be5e-3c0d3c0ba1c3/digest.md:33884:- Prior-night results (ch.5/6 + `reports/rapport-modele-drave.md`): alignment cos 0.14→0.70, scale 648→1.015, LM improves (4.30 vs`
- **T1** `2e8f720af A5.4 — horloge MAC/PCS 312,5 MHz : loopback 4/4 (0xA5A503E3), 3 liens DAC, NIC 0/2`
- **T1** `eb329ecd7 Matin 19/12 vague 18 — réplications : R31 court s2 8/24 (70/72), R21 table s2 30/30, R22 store s2 96,7 % ; 1 201 fiches / 1 678 JSON`
- **T1** `90c6cdd69 Nuit 19/12 vague 16 — N1 40k seed3 16/61 (3 graines 14,33 ± 1,53), filtre 16 s seed2 83,3 % ; 1 197 fiches / 1 674 JSON`
- **T1** `5a8025695 Nuit 19/12 vague 15 — N1 48k s2 (12/61, litt. 47/300), N2 3mo négatif 3,5783, R22 relecture 100 % (122 j), filtre 12 s reconstitué ; 1 195 fiches / 1 673 JSON`
- **T1** `docs/archive/etat-cerveau.md:107:| **E6** | poids log-normaux | ⚠️ **chiffres RÉTRACTÉS, puis corrigés** | le plan 2×2 refait proprement (occupation identique dans les quatre cases) : à **25 %** gardé`
- **T1** `docs/implantation/strategies-fpga.md:573:| **M0** | combien d'événements par token ? | instrumenter le forward natif (ou compter les masques) sur le corpus épinglé | E = 1,68 M ± 20 % ; attention > 70`
- **T1** `reports/archive/rapport-campagne-benefices.md:606:| **`m12` structure innée 25 %** (aléatoire, figée) | poids seuls, **imposés** | **5,0472** (+1,0 %) | **5,2 M** | ÷4,1 |`
- **T1** `reports/campagne-benefices/008-05-les-modeles-entraines-ici-mesures-dans-l.md:237:| **`m12` structure innée 25 %** (aléatoire, figée) | poids seuls, **imposés** | **5,0472** (+1,0 %) | **5,2 M** | ÷4,`
- **T1** `reports/rapport-dessin-B-poids-creux.md:10:> proprement, le meilleur point du plan 2×2 d'E6 (**signes figés + magnitudes libres**) vaut`
- **T1** `reports/rapport-dessin-B-poids-creux.md:23:| **encaisser** l'élagage | le témoin dense est multiplié par **6,7** à 25 % gardés | la recette **signes figés** : **×1,09**, pour un coût nul avant élagage`
- **T1** `reports/rapport-e6-poids-lognormaux.md:10:> **signes figés + magnitudes libres** : 41,67 à 25 % gardés contre 49,43 au témoin dense (×1,19).`
- **T1** `reports/rapport-e6-poids-lognormaux.md:22:| « signes figés : **7,9467** à 25 % gardés, **×1,09** » | un modèle quasi insensible à l'élagage | l'**attention n'était pas élaguée** pour les variantes rep`
- **T1** `reports/rapport-n2-seeds-n5.md:7:> **Ce qui pourrait le rendre faux** : n=5 et une seule recette (init q28, lr 1e-4, archi 142 M, corpus 3,24 Mo) ; entraînements CUDA (noyaux variables, pas de rejeu b`
- **T1** `reports/rapport-n2-3mo.md:8:> **Limites** : 3mo ne teste pas « 29 Mo × 10 époques » ; un seul seed/lr ; pas de val hors dépôt ; contamination exacte seulement ; PPL ≠ lecture (miroir) ; mètre CUDA-onl`
- **T1** `reports/rapport-n2-3mo.md:83:CUDA-only ; configuration lue dans le sidecar non épinglée par le sha256 des poids ;`
- **T1** `**Mesuré au 20/11 (dépôt de développement)** : POS **86,25 %** en français (**95,75 %** avec l'option `--tagger`),`
- **T1** `syntagmes F1 **0,7902**, attachement **238/239** (couverture **99,58 %**), 183/183 portes B13.`
- **T1** `Sur les **452 phrases réelles** (hors synthétique) : POS 88,91 %, F1 79,06 %, attachement`
- **T1** `99,46 %. Les limites sont dites : **1 span inatteignable** (`g017`), la génération du modèle`
- **T1** `~22 %), **plus rapide** que le calcul classique.`
- **T1** `*Ce que la mesure impose de dire tout de suite* : la sparsité ne gagne pas toujours. En dessous d'environ **22 % de`
- **T1** `même perplexité à **+0,074 %** près.`
- **T1** `Les mesures ont déjà appris des choses invisibles autrement : le **top 10 %** des neurones portent **33,1 %** de la`
- **T1** `magnitude, et seuls **0,08 %** sont « chauds » plus de 90 % du temps — donc un préchargement statique ne paie pas,`
- **T1** `| cache KV d'une couche | VRAM (paginée, deux cartes) | attention à 1 M de clés : 968 → **13,2 ms** |`
- **T1** `| attention complète | noyau GPU (décodage et préremplissage) | 22,16 → **3,29 ms/jeton** (÷6,7) |`
- **T1** `| projections Q8_0 (> 8 Mo) | GPU, opt-in | tête : 15,6 → 6,2 ms/jeton |`
- **T1** `| tête Q6_K | GPU | 7,58 → **3,60 ms/jeton** |`
- **T1** `| Die de référence | `5SGSMD5` (D5), boîtier F40 (1517-FBGA, 40×40 mm), température industrielle |`
- **T1** `| Format | 111 mm × 168 mm, hauteur pleine, demi-longueur, **refroidissement actif obligatoire** |`
- **T1** `| Blocs M20K | **1 963** | 20 Kb chacun → **39,9 Mb ≈ 4,9 Mo** de RAM embarquée |`
- **T1** `| DSP 18×18 | **[à vérifier]** (ordre de 1 000+) | non utilisé par les kernels « zéro DSP » |`
- **T1** `> ⚠️ **Correction d'une erreur fréquente** : les chiffres « ~622 000 ALM / 2 567 M20K / 66`
- **T1** `> `device/5SGSKF40I3LNAC.md`) ne correspondent **pas** au D5. Le D5 = 172 600 ALM, 1 963 M20K.`
- **T1** `**Conséquence directe** : 4,9 Mo de RAM embarquée = ~19,6 M poids en 2 bits. Tout modèle ou`
- **T1** `| DDR3 | **4 Go**, DIMM 240 broches, **72 bits avec ECC**, 1600 MT/s | **9 662 Mo/s lecture / 7 816 Mo/s écriture** (mesuré, [blog part 6](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-`
- **T1** `| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-car`
- **T1** `| Réseau | **2 × QSFP+ 40GbE** (SFF-8436) | 40GBASE-CR4/SR4 = **4 voies × 10,3125 Gbps** par port, ≈ 5 Go/s brut, ≈ 4,8 Go/s utiles |`
- **T1** `| `CLK_125M` | `PIN_M23` | 125 MHz | horloge générale |`
- **T1** `| `CLK_PCIE1` | `PIN_AF6/AF5` | 100 MHz (période 10 ns) | refclk Hard IP PCIe n°1 |`
- **T1** `| `CLK_PCIE2` | `PIN_AF34/AF35` | 100 MHz | refclk Hard IP PCIe n°2 |`
- **T1** `| `CLK_QSFP_OSC` | `PIN_T7/T6` | **644,53125 MHz** (période 1,551 ns) | **refclk des transceivers 40G** |`
- **T1** `> Le 644,53125 MHz est la refclk standard du 10,3125 Gbps : la chaîne QSFP+ dispose donc`
- **T1** `- **Flash de configuration** : Micron **N25Q256A83E40**, 256 Mbit (32 Mo), SOIC-16,`
- **T1** `| BAR | Region 0 = **256 Mo**, Region 2 = 1 Ko |`
- **T1** `| Lien | **Gen3 8 GT/s, largeur ×8** ; le port amont du slot est **×16** → c'est l'endpoint d'usine qui ne présente qu'un x8 |`
- **T1** `ev['ffn gate+up (top-2, 10%)'] = L * TOP * 2 * D * EH * DENS`
- **T1** `ev['ffn down (top-2, k-WTA 25%, 10%)'] = L * TOP * (KWTA*EH) * D * DENS`
- **T1** `print(f'  événements {evb} o + KV : {b/1e6:.2f} Mo/token → DDR3 9,66 Go/s : {9.66e9/b:,.0f} tok/s')`
- **T1** `../FPGA-Stratix-V/docs/rapport-pe-evenementiel.md:77:le chemin critique n'est pas le multiplieur. Sur 1 590 DSP et 172 600 ALMs, cela`
- **T1** `../FPGA-Stratix-V/docs/carte-storey-peak.md:30:| DSP 18×18 | **[à vérifier]** (ordre de 1 000+) | non utilisé par les kernels « zéro DSP » |`
- **T1** `../FPGA-Stratix-V/docs/journal-bringup.md:193:   annonce **2 014 M20K** et **1 590 DSP** pour ce part.`
- **T1** `../FPGA-Stratix-V/rtl/v14_l2_distance.sv:17:// Ressources     : 14 DSP blocks (multiplieurs 18×18 Stratix V)`
- **T1** `../FPGA-Stratix-V/syn/db/event_pe_dsp1.map.qmsg:17:{ "Info" "ICUT_CUT_TM_SUMMARY" "477 " "Implemented 477 device resources after synthesis - the final resource count might be different" { { "Info" "IC`
- **T1** `../FPGA-Stratix-V/syn/db/event_pe_dsp1.fit.qmsg:26:{ "Info" "IFSAC_FSAC_REGISTER_PACKING_FINISH_REGPACKING_INFO" "" "Finished register packing" { { "Extra Info" "IFSAC_NUM_REGISTERS_PACKED_INTO_ATOM_T`
- **T1** `../FPGA-Stratix-V/syn/output_files_dsp1/event_pe_dsp1.fit.rpt:552:; DSP block                                                   ; 1 / 1590 ( < 1 % )     ; 0 / 1590 ( 0 % )               ;`
- **T1** `courant — 99,2 % des événements d'un modèle dense ont un écart de 1 — se décode`
- **T1** `| PE, **décalages + additions** | **176** | 220 | **0** | 5 | **112,5 MHz** |`
- **T1** `| PE, avec multiplieur | 115 | 220 | 1 | 5 | 112,2 MHz |`
- **T1** `➡️ La contrainte du CDC coûte **+61 ALMs par PE (×1,53)** et **pas un hertz** :`
- **T1** `le chemin critique n'est pas le multiplieur. Sur 1 590 DSP et 172 600 ALMs, cela`
- **T1** `| ALMs | **6 498** (4 % de la puce), soit ~203 par PE |`
- **T1** `| Mémoire | **384 M20K** (19 %), 12 par PE — banc de 8192 × 24 bits |`
- **T1** `| **fmax** | **177 MHz** |`
- **T1** `| Débit | 1 événement/cycle/PE → **5,7 G événements/s** pour 32 PE |`
- **T1** `> virtuelles** donnait 1 841 ALMs pour 32 PE — Quartus traite les broches`
- **T1** `| **DDR3 : 9,66 Go/s ÷ 2 octets/événement** | **27 PE** |`
- **T1** `➡️ **La carte sature sa propre mémoire DDR3 avec 27 PE** — soit 3 % de la`
- **T1** `logique et 16 % de la mémoire embarquée. Au-delà, ajouter des PE ne sert à rien :`
- **T1** `| 27 PE à 177 MHz | **4,8 G événements/s** (limité par la DDR3) |`
- **T1** `| 32 PE (mesuré en synthèse) | 5,7 G événements/s si le flux suivait |`
- **T1** `Modèle minimal (MLP 32→64→10, 2688 poids), référence float **76.07 %**.`
- **T1** `| creux 1 bits d=0.125 | 1 | 8.4 % | 1.08 | 60.06 % | 10.2 **◀** |`
- **T1** `| creux 1 bits d=0.250 | 1 | 16.8 % | 1.17 | 64.84 % | 9.5 **◀** |`
- **T1** `| creux 2 bits d=0.125 | 2 | 11.8 % | 1.24 | 65.04 % | 8.9 **◀** |`
- **T1** `| creux 1 bits d=0.500 | 1 | 26.6 % | 1.27 | 48.63 % | 8.7 |`
- **T1** `| creux 3 bits d=0.125 | 3 | 12.3 % | 1.37 | 67.29 % | 8.1 **◀** |`
- **T1** `| creux 2 bits d=0.250 | 2 | 24.0 % | 1.48 | 70.41 % | 7.5 **◀** |`
- **T1** `| creux 4 bits d=0.125 | 4 | 12.4 % | 1.50 | 67.48 % | 7.4 |`
- **T1** `| creux 3 bits d=0.250 | 3 | 24.8 % | 1.74 | 71.09 % | 6.3 **◀** |`
- **T1** `| creux 2 bits d=0.500 | 2 | 49.3 % | 1.99 | 72.17 % | 5.6 **◀** |`
- **T1** `| creux 4 bits d=0.250 | 4 | 24.9 % | 2.00 | 71.09 % | 5.5 |`
- **T1** `| creux 8 bits d=0.125 | 8 | 12.5 % | 2.00 | 67.87 % | 5.5 |`
- **T1** `| dense 1 bits (ternaire) | 1 | 100.0 % | 2.00 | 49.71 % | 5.5 |`
- **T1** `| dense 2 bits | 2 | 100.0 % | 2.00 | 73.44 % | 5.5 **◀** |`
- **T1** `| creux 3 bits d=0.500 | 3 | 50.0 % | 2.50 | 74.22 % | 4.4 **◀** |`
- **T1** `| creux 4 bits d=0.500 | 4 | 50.0 % | 3.00 | 76.07 % | 3.7 **◀** |`
- **T1** `| dense 3 bits | 3 | 100.0 % | 3.00 | 74.12 % | 3.7 |`
- **T1** `| creux 8 bits d=0.250 | 8 | 25.0 % | 3.00 | 71.68 % | 3.7 |`
- **T1** `| dense 4 bits | 4 | 100.0 % | 4.00 | 75.98 % | 2.8 |`
- **T1** `| creux 8 bits d=0.500 | 8 | 50.0 % | 5.00 | 76.27 % | 2.2 **◀** |`
- **T1** `| dense 8 bits | 8 | 100.0 % | 8.00 | 76.37 % | 1.4 **◀** |`
- **T1** `| 1.08 | creux 1 bits d=0.125 | 60.06 % | 10.2 |`
- **T1** `| 1.17 | creux 1 bits d=0.250 | 64.84 % | 9.5 |`
- **T1** `| 1.24 | creux 2 bits d=0.125 | 65.04 % | 8.9 |`
- **T1** `| 1.37 | creux 3 bits d=0.125 | 67.29 % | 8.1 |`
- **T1** `| 1.48 | creux 2 bits d=0.250 | 70.41 % | 7.5 |`
- **T1** `| 1.74 | creux 3 bits d=0.250 | 71.09 % | 6.3 |`
- **T1** `| 1.99 | creux 2 bits d=0.500 | 72.17 % | 5.6 |`
- **T1** `| 2.00 | dense 2 bits | 73.44 % | 5.5 |`
- **T1** `| 2.50 | creux 3 bits d=0.500 | 74.22 % | 4.4 |`
- **T1** `| 3.00 | creux 4 bits d=0.500 | 76.07 % | 3.7 |`
- **T1** `| 5.00 | creux 8 bits d=0.500 | 76.27 % | 2.2 |`
- **T1** `| 8.00 | dense 8 bits | 76.37 % | 1.4 |`
- **T1** `passante. Le débit est fixé par la DDR3 (9,66 Go/s) ; 312 voies suffisent à la`
- **T1** `(mux + add/sub). Pour 312 voies : ~11 000 ALM, soit **6 % du FPGA** au lieu`
- **T1** `de 4 %. Le surcoût est négligeable — et **aucun DSP n'est requis**, la`
- **T1** `Modèle minimal (MLP 32→64→10), accuracy float **76.07 %**, ternaire (non élagué) **49.71 %**.`
- **T1** `- poids non nuls : **26.3 %** (densité d = 0.263)`
- **T1** `- activations non nulles après ReLU : **52.8 %**`
- **T1** `- événements réels (poids ∧ activation) : **13.9 %**`
- **T1** `| Encodage | Coût | À d = 50 % | À d = 25 % |`
- **T1** `| 100.0 % | 26.3 % | 49.71 % | 2.00 | 1.26 | 4.48 | 8.69 | ×1.58 |`
- **T1** `| 75.0 % | 19.8 % | 49.41 % | 2.00 | 1.20 | 3.36 | 6.52 | ×1.67 |`
- **T1** `| 50.0 % | 13.2 % | 45.31 % | 2.00 | 1.13 | 2.24 | 4.35 | ×1.77 |`
- … (tronqué)

## 5. Erreurs rencontrées

13 sorties en erreur ou divergentes. Les premières :

- **T1** : __pycache__/ *.pyc .venv/ *.egg-info/ /build/ /dist/ reports/*.tmp models/ data/ qtrinet-core/target/  # Traces de session : la copie brute reste sur disque (volumineuse, binaire), # le digest markdow
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/poids-fixe-fpga/mesure_quant.py", line 8, in <module>     from tools import drvm ModuleNotFound
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/poids-fixe-fpga/mesure_quant.py", line 202, in <module>     res = chemin_entier(8, per_row, et)
- **T1** : A  reports/poids-fixe-fpga.json A  reports/rapport-modele-poids-fixe-fpga.md A  tools/modele_poids_fixe_fpga.py [stderr]   ❌ commit refusé : 2 fait(s) stagé(s) sans docs/pilotage/en-cours.md      · re
- **T2** : --- /home/stephane/intelFPGA/21.1/quartus/bin/quartus_sh /home/stephane/.altera.quartus/license.dat ﻿# Altera Corporation Software and/or Intellectual Property License File - PROD # Issued 25 Septemb
- **T2** : ddr3_model.sv Makefile qrun.log sim_build_k1 sim_build_k2 tb_event_engine.sv tb_event_pe.sv tb_event_reader_dbg.sv tb_event_reader.sv tb_ring_5b.sv tb_ring_5.sv tb_ring_chain.sv tb_ring_node.sv tb_v14
- **T2** : 50	        .clk(clk), .rst_n(rst_n),     51	        .start(start), .busy(busy), .done(done),     52	        .w_we(w_we), .w_bank(w_bank), .w_addr(w_addr), .w_data(w_data),     53	        .x_we(x_we), 
- **T2** : 59:    logic [31:0]        attendu [0:P-1]; 61:    string fweights, fx, fexpect; 120:            if (got !== attendu[k]) begin 122:                    $display("  DIVERGENT acc[%0d] = %0d (0x%08x), at
- **T2** : valid rc=0 tuile : P=40 NIN=224 NB=8 AW=8 fichiers : sim/mlp_tile/up/weights.hex | sim/mlp_tile/up/x.hex | sim/mlp_tile/up/expect.hex cycles cumulés (2 passages) : 454 RESULTAT : OK — P=40 NIN=224, 2 
- **T2** : valid rc=0 tuile : P=40 NIN=2304 NB=8 AW=12 fichiers : sim/mlp_tile/down/weights.hex | sim/mlp_tile/down/x.hex | sim/mlp_tile/down/expect.hex cycles cumulés (2 passages) : 4614 RESULTAT : OK — P=40 NI
- **T3** : sx 0.02220876385846476 sh 0.04871063658669719 s_up 0.0016578309179291011 ratio 0.0007558590475001989 M 793 S 20 B max abs 2902951 int32 max 2147483647 acc1 max 92564 qh diff count 9 of 2304 max diff 1
- **T3** : rc=1   DIVERGENT hidden[0] = 17, attendu 18   DIVERGENT acc_down[0] = 12180 (0x00002f94), attendu 12181 (0x00002f95) cycles up : 17864 (58 groupes), down : 14328 (6 groupes) comparaisons : 2320 sortie
- **T3** : neg rc=1 cycles up : 24824 (58 groupes), down : 15048 (6 groupes) comparaisons : 2320 sorties up + 240 accumulateurs down RESULTAT : ECHEC — 2 divergence(s) FATAL: tb/tb_mlp_full.sv:284: divergence ML

## 6. Commits

- POIDS FIXE FPGA — MLP 224→2304→224 int8 : 413 M20K (21 %), 3,25 µs théoriques, erreur 1,26–1,33 % ; ternaire PTQ 83,5 %" -m "Dispositif : FFN up/down du bloc b0
- POIDS FIXE FPGA — MLP 224→2304→224 int8 : 413 M20K (21 %), 3,25 µs théoriques, erreur 1,26–1,33 % ; ternaire PTQ 83,5 %" -m "Dispositif : FFN up/down du bloc b0
- MLP tuile dense int8 — M2 bit-exact (up 224, down 2304), M3 Quartus : 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur 224/221 MHz" -m "RTL mlp_tile (P=40, bancs M20K 4
- TUILE MLP FPGA M2/M3 — bit-exact up 224 / down 2304 ; Quartus 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur 224/221 MHz" -m "RTL mlp_tile (P=40, bancs M20K 40 bits, 
- MLP bloc + chaîne complète — M2b bit-exact 224→2304→224 (2560 comparaisons, 0 divergence), M3b Quartus : 1 469 ALM, 41 DSP, 10 M20K, cœur 214 MHz" -m "mlp_block
- MLP FPGA M2b/M3b — chaîne complète 224→2304→224 bit-exacte (2 560 comparaisons, 0 divergence) ; bloc post 1 469 ALM, 41 DSP, 10 M20K, cœur 214 MHz" -m "mlp_bloc

