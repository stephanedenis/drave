# Session 346583c5 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-19/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `346583c5-dae2-454e-89a1-4a8382710b86` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-19 15:25 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 31 |
| Appels d'outils | 54 |
| Fichiers touchés | 4 |
| Commandes | 47 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, ne lis aucun fichier > 80 lignes d'un coup (`grep -n`, `sed -n`), pas de gros JSON. CPU uniquement, pas de GPU, pas de matériel FPGA.  OBJECTIF (P1 de la suite immédiate, cf. `docs/implantation/plan-blocs-fpga.md` et `docs/implantation/plan-4-fpga-40g.md` étage 3) : **ava … [3335 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3615 caractères tronqués]

*54 appels d'outils.* Actions notables :

- bash — List relevant files and git status
- bash — Check line counts of key files
- bash — Read FPGA block plan
- bash — Read list-h format first part
- bash — Read list-h format second part
- bash — Locate stage 3 and ring mentions
- bash — Read stage 3 bus description
- bash — Read flux format first block
- bash — Read flux format second block
- bash — Read flux codec first half
- bash — Read flux codec second half
- bash — List codec_listes API definitions
- bash — Read DRVM and model list helpers
- bash — Read liste-h encoder first block
- … et 40 autres

**Synthèse produite :**

⏵ Ring P1 livré — porte 0, 12/12 contrôles négatifs, 5 hops bit-exact

1. **Fait — chiffres** : charge réelle `test.drvf` 517 513 o → `liste-h` 180 711 o (×2,86 vs DRVF, −65,1 % ; ×3,81 vs f32) ; 5 hops, 5/5 CRC, 0 refus nominal ; deux générations + rejeu SHA `c16b5235…14b325` identique ; enc 0,0620 s, déc 0,0283 s, sim 0,3609 s, débit descriptif 3,44 Mo/s ring / 0,50 Mo/s utile.
2. **Fichiers** : `tools/ring_p1_sim.py`, `tools/tests/test_ring_p1_sim.py`, `reports/rapport-ring-p1-sim.md`, `reports/ring-p1-sim.json`, `work/ring-p1-sim/preregistrement.md`.
3. **Mesure** : `python3 tools/ring_p1_sim.py --porte --json reports/ring-p1-sim.json` → code 0, JSON strict ; `python3 -m unittest tools.tests.test_ring_p1_sim -q` → 8 tests OK en 3,15 s.
4. **Contrôle négatif** : 12/12 refus nommés et comptés (`LIEN_COUPE`, `CRC_INVALIDE`, `VERSION_INCONNUE`, `TTL_EPUISE` ×2, `DESTINATION_INCONNUE`, `DOULON`, `REORDONNANCE`, `CODEC_INCONNU`, `PROFIL_INCONNU`, `TYPE_INCONNU`) ; routage multi-hop OK.
5. **Ce qui pourrait le rendre faux** : ring émulé logiciel (pas de PHY/G5/G6), une seule charge dense (99,75 %), K1/K2 hôte symboliques, bit-exact limité aux octets du payload (quantification int8 avec perte, RMS rel 15,84 %), horloge/codec non déterministe exclue du SHA.
6. **Limites — non testé** : pas de matériel FPGA, pas de 40G, pas de modèle neuronal, pas de trace creuse, pas de multi-trames/16,6 Mo, pas de latence/énergie murale.
7. **Prochaine action** : G3 (PHY 40G) puis G5 (ring 4 cartes réel), branchement sur `ring_node.sv` via adaptateur de trame.
8. **Diff d'état — ligne en-cours (≤ 60 mots)** : P1 bus/ring mesuré sur banc hôte `tools/ring_p1_sim.py` : DRVF 517 513 o → liste-h 180 711 o (×2,86), 5 hops bit-exact, CRC 5/5, 12/12 négatifs, SHA deux générations identique, porte 0 ; prochaine action G3/G5 puis `ring_node` réel.
9. **Commit** : aucun (aucun `git add`, aucun fichier existant modifié).
10. **Blocage** : aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ring-p1-sim/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ring_p1_sim.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_ring_p1_sim.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ring-p1-sim.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List relevant files and git status
- **T1** Check line counts of key files
- **T1** Read FPGA block plan
- **T1** Read list-h format first part
- **T1** Read list-h format second part
- **T1** Locate stage 3 and ring mentions
- **T1** Read stage 3 bus description
- **T1** Read flux format first block
- **T1** Read flux format second block
- **T1** Read flux codec first half
- **T1** Read flux codec second half
- **T1** List codec_listes API definitions
- **T1** Read DRVM and model list helpers
- **T1** Read liste-h encoder first block
- **T1** Read liste-h encoder second block
- **T1** Read liste-h decoder block
- **T1** Read ring_node RTL header
- **T1** Find real trace or model files under work
- **T1** List tests and related reports
- **T1** Read DRVM format API beginning
- **T1** Locate DRVM functions and codec usage
- **T1** Inspect DRVF headers and hashes
- **T1** Inspect flux-a6.2 workspace and report
- **T1** Inspect test conventions and pytest config
- **T1** Decode and summarize real DRVF trace
- **T1** Inspect DRVM liste-h tensor metadata
- **T1** Read DRVM TensorSpec fields
- **T1** Find K1 K2 and RSN identity references
- **T1** Look for existing K1/K2 or identity utilities
- **T1** Inspect RSN codec module
- **T1** Check how DRVF scale is used in readers
- **T1** Read trace profiler header and reader
- **T1** Search for Bellman-Ford or K2 implementation
- **T1** Search K2 utility functions
- **T1** Check K1/K2 FPGA strategy notes
- **T1** List neighboring RTL and simulation benches
- **T1** Create work directory and get date
- **T1** Compile and run ring simulator gate
- **T1** Run ring simulator gate after header fix
- **T1** Run ring simulator gate
- … et 7 autres

## 4. Mesures et résultats marquants

- **T1** `> **Résumé.** Plan de candidature et d'ordre des **blocs fonctionnels** qui bénéficieront du FPGA quand l'infrastructure A5.4 sera fonctionnelle. Ce n'est pas un engagement RTL : chaque bloc doit d'ab`
- **T1** `| **P2** | **Bloc dense 11 M (attention/projections) en profil matriciel dans un bloc fonctionnel** | résidence 11 M sur connes M20K, énergie, service déterministe ; l'attention est **84,4 %** des évé`
- **T1** `**Lecture.** Le FPGA des 4 cartes n'est **pas** un accélérateur de matrices dense généraliste (le GPU garde le débit dense) ; sa valeur est la **résidence**, l'**énergie**, le **déterminisme**, la **d`
- **T1** `| **J2 — bus** | P1 : codec `liste-h`/DRVF, compactage, worker de service ; rejouer les 16,6 Mo/128 jetons à 40 k tok/s | débit cible, rejeu identique, 0 perte | J1, P0 |`
- **T1** `| **J3 — modèle** | M1 fit 11 M (3,61 Mo quantifié / profil 3,25 Mo) ; M2/M3 simulateur et synthèse | fit ≤ 90 %, 110–177 MHz, énergie mesurée | J1/J2, M1 |`
- **T1** `- **Décision M1** : le point 11 M à fenêtre 512 quantifié (3,61 Mo) ne tient pas (104 % M20K) ; le profil d'inférence (fenêtre 256/KV int4, 3,25 Mo) tient (83 %) : à mesurer, pas à supposer.`
- **T1** `- **Les hubs sont présents dans TOUTES les listes** (seuil 1,0, pas 0,95). À 95 %, une adresse`
- **T1** `| 11,3 M natif, FFN 10 % entraîné | `liste-h` int8 + dense non-FFN 8 bits | **3,61 Mo** (×12,5) | bpb **2,1304** contre 2,1307 (sans perte) |`
- **T1** `| 11,3 M natif, dense | int4 + non-FFN 8 bits | 7,12 Mo | bpb 1,8916 |`
- **T1** `| 11,3 M natif, dense | int8 + non-FFN 8 bits | 11,77 Mo | bpb 1,8704 |`
- **T1** `**Vitesse de chargement** (moteur numpy, décodeur à table) : dense int8 **149 ms** contre 173 ms`
- **T1** `pour le f32 (2,6× moins d'octets) ; creux 10 % 605 ms (le Huffman de la queue reste en Python).`
- **T1** `87:| **D — étoile 40G via switch** | 5+ | 4 DAC + 1 AOC + switch | 8/8 (switch 9+) ou 4/8 (switch 5) | 1/2 | oui, 1 × 40G | via le switch | repli si le ring ne tient pas ; switch ≥ 5 ports (12 idéal) `
- **T1** `137:![Trois panneaux de câblage — anneau fermé, anneau à cinq nœuds avec Hauru, étoile 4×10G — et les quatre rôles par étage ; la passerelle PCIe est conditionnelle (riser)](../schemas/fpga-ring-4-car`
- **T1** `156:| **3 — bus** | ingress + codec `liste-h` | K1 + identité RSN | K2 + dispersion | trace + rejeu + egress | source/puits, trace | 16,6 Mo/passe, rejeu |`
- **T1** `184:(`liste-h` est déjà **×2,10**) ou répartir sur les deux ports de l'hôte.`
- **T1** `205:| `otma_bringup.svf` | en SRAM | design **2 HIP x8** (référence) ; 52 Mo, md5 `a067f1ea…c4e490` ; le dossier `work/x1` est un nom de log |`
- **T1** `216:| `ring_phy` | XCVR 4 × 10,3125G, PRBS, compteurs | 2 | SRAM | **G3** |`
- **T1** `336:| **Débit de la trace** | 5,2 Go/s > 4,8 Go/s à 40 k tok/s | compresser (`liste-h` ×2,10) ou répartir sur 2 ports |`
- **T1** `380:le PCIe et le ring ; sa DDR3 (4 Go, 9,66 Go/s) absorbe l'écart 6,5 vs 4,8.`
- **T1** `| **3 — bus** | ingress + codec `liste-h` | K1 + identité RSN | K2 + dispersion | trace + rejeu + egress | source/puits, trace | 16,6 Mo/passe, rejeu |`
- **T1** `- si le fit du 11 M est **≤ 4,4 Mo** (marge prudente 3,7 Mo), **S3** : le modèle tient sur **une**`
- **T1** `**84 %** de l'arithmétique et **42 %** des octets, le FFN creux **6 %** et **15 %**. Un découpage`
- **T1** `écrit la trace, la rejoue et sort vers Hauru. Le flux A6.2 est le banc : **16,6 Mo par passe de 128`
- **T1** `jetons**. À 40 k tok/s, cela fait **5,2 Go/s**, au-dessus d'un lien 40G : il faut **compresser**`
- **T1** `(`liste-h` est déjà **×2,10**) ou répartir sur les deux ports de l'hôte.`
- **T1** `**Le GPU garde le débit dense** (29,37 contre 19,3 G év/s) ; les quatre cartes ne sont pas un`
- **T1** `trace creuse (39,9 % d'activité) : 6,04 et 3,04 — deux centièmes de plus, parce que`
- **T1** `99,9997 % des [cas](../theorie/glossaire/entrees/cas.md) (22 échappements sur 8 790 000 mesurés). Trois octets par`
- **T1** `| trace dense, 512 jetons | 132 396 736 o | **66 370 408 o (−49,87 %)** |`
- **T1** `| trace dense, 512 jetons | 66 370 408 o | **45 079 930 o (−32,1 %)** |`
- **T1** `| rejeu `--flux-forcer` | 19,3885 | **19,4029 (+0,074 %)** |`
- **T1** `| neurones actifs | 22 008 776 | 21 630 645 (−1,7 % : les valeurs qui s'arrondissent à zéro ne sont pas écrites) |`
- **T1** `| erreur par valeur | nulle | RMS **0,085 %** du max de la liste (max 0,394 %) |`
- **T1** `jetons, 16 par lot, seuil 0,01 : **1,5 ko par jeton au lieu de 3,5** (÷2,3) pour`
- **T1** `f32 dense (3,5 ko par jeton) ; le lot en LISTES est le mode 4 (1,5 ko par jeton,`
- **T1** `réelle de 512 jetons : 132 396 736 octets en v1, **66 370 408** en v2 (−49,87 %),`
- **T1** `rangé en listes (0,571 b/poids de support + signes à 10 %) et `reports/rapport-listes-huffman.md``
- **T1** `# Le DENSE non-FFN (attention, embeddings, têtes) : c'est 80 % du fichier restant.`
- **T1** ``seuil_hub` : 1,0 par DÉFAUT, et ce n'est pas un détail. Un hub à 95 % n'est pas`
- **T1** `« support + signes » mesuré à 0,571 b/poids à 10 %, celui qu'un modèle`
- **T1** `ENTRAÎNÉ avec le support peut tenir (le banc le dit : +0,0073 bpb à 10 %) ;`
- **T1** `docs/implantation/plan-4-fpga-40g.md:156:| **3 — bus** | ingress + codec `liste-h` | K1 + identité RSN | K2 + dispersion | trace + rejeu + egress | source/puits, trace | 16,6 Mo/passe, rejeu |`
- **T1** `docs/implantation/plan-4-fpga-40g.md:302:| **G9 — bus** | trace 16,6 Mo/passe | rejeu déterministe | liste corrompue → identité RSN refusée |`
- **T1** `print(f"{'couche':>9} {'densité':>9} {'top 10 % portent':>17} {'neurone le + fort':>18} {'part':>7}")`
- **T1** `docs/archive/roadmap-r-lecteur-2026-12-19.md:41:| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation `
- **T1** `depuis les dimensions et le support mesuré (0,900174). Le point **3,61 Mo** est mesuré dans`
- **T1** ``reports/listes-natif-12m.json` (`pareto_6000.hubs_10_liste`) ; le point **11,65 Mo** est le`
- **T1** `> référence** est prêt (SVF + JIC), le **fit M1** est calculé à **4,40 Mo** (89,7 % M20K) à fenêtre`
- **T1** `> 256 — 5,09 Mo à 512. **Hauru n'a pas de slot libre**, mais le **riser 2×NVMe x8x4x4** rouvre`
- **T1** ``safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et`
- **T1** `Celeron G1840 (2 cœurs), **8 Go DDR3 single-channel**, **aucun disque**, 1 GbE, 3 ports PEG ×16`
- **T1** `Gen3 + 5 slots PCH ×1 Gen2 — le **plan de contrôle**, pas un hôte de calcul. Une carte **40GbE**`
- **T1** `va être ajoutée à Hauru (le T7910) pour relier la machine à la chaîne : le Slot2_CPU2 (×16, node`
- **T1** `NUMA 1) est libre si les 4 cartes restent au rig ; le Slot3 est ×4 Gen2 (2 Go/s, **sous** le 40G).`
- **T1** `ring QSFP+ (4,8 Go/s par lien) et le 40G vers Hauru : les **listes valuées** (le format RSN)`
- **T1** `sont **validées à la ligne** — le codec **`liste-h`** (×2,10 et −38 % en logiciel), les`
- **T1** `**trace** (le flux A6.2 : **16,6 Mo par passe de 128 jetons**, soit 130 Ko/token) et le`
- **T1** `**rejeu déterministe**. Débit : 10–40 k tok/s × 130 Ko = **1,3–5,2 Go/s** ; le ring à 4,8 Go/s`
- **T1** `2. **Le natif 11 M en S3, puis le 34 M/73 M en S4.** **M1** (le fit ; **calcul 4,40 Mo à 256**,`
- **T1** `5,09 Mo à 512) reste la première`
- **T1** `exécutables. Le 73 M (293 Mo de DRVM, ~18 Mo à 2 bits) ne tient **pas** en M20K → DDR3 et S4.`
- **T1** `4. **Le bord / le quotidien.** Le natif 11 M (3,61 Mo) résident : latence **déterministe**,`
- **T1** `énergie ; le 3B Q4 (2,1 Go) tient en DDR3 mais à **~4,6 tok/s** (9,7 Go/s) — le GPU garde la`
- **T1** `PCIe ×8 (6,5 Go/s) : son rôle est le **ring externe** (les cartes déportées), le **banc`
- **T1** `**Ce que les 4 cartes ne changent pas.** Le GPU garde le **débit dense** (29,37 G év/s contre`
- **T1** `9,7 Go/s contre la HBM), l'entraînement, et la capacité au-delà de la DDR3. Le FPGA reste un`
- **T1** `charge work/flux-a6.2/test.drvf · 517513 o · sha 5824b19645cf6cb3 · 192 listes × 896 · 171603 actifs`
- **T1** `codec liste-h 517513 -> 180711 o · ×2.86 vs DRVF · ×3.81 vs f32`
- **T1** `debit simule (descriptif) · ring 3.2 Mo/s · utile 0.5 Mo/s`
- **T1** `debit simule (descriptif) · ring 3.4 Mo/s · utile 0.5 Mo/s`
- **T1** `au lieu de f32 dense — 1,5 ko par jeton contre 3,5 — au prix d'une quantification`
- **T1** `- **Chiffre** : quantification **int4 par groupes de 32** (échelle f32/groupe) sur les tenseurs d'experts, politique apprise top-1 k=1 : PPL test **32,4768** (référence f32 apprise top-1 **32,2952**, `
- **T1** `- **Contrôle négatif** : int2 groupé G=32 → PPL **35,4535** (+9,78 %, chute confirmée) ; poids d'experts aléatoires → PPL **62,6681** (+94,05 %) ; déterminisme quantification écart 0 ; référence f32 r`
- **T1** `- **Ce qui pourrait le rendre faux** : marge qualité de int4_g32 faible (32,4768 vs 32,618152, soit 0,43 % ; IC95 ΔNLL inclut 0) ; un seul corpus, une seule graine, 1 024 jetons de test ; PPL en boucl`
- **T1** `**Verdict** : **VALIDE** — les ancres distinctives se retrouvent à 93,2 % à ±2, contre 0,3 % quand les chapitres sont permutés (×272) ; les 37 chapitres se correspondent par leur contenu (diagonale n°`
- **T1** `5 - **Chiffre** : charge réelle `work/flux-a6.2/test.drvf` (517 513 o, SHA `5824b196…215554`, 192 listes × 896) encodée `l`

## 5. Erreurs rencontrées

3 sorties en erreur ou divergentes. Les premières :

- **T1** : drvm work/listes/p6000-hubs-lh.drvm manifest keys ['execution', 'format', 'graph', 'model', 'tensors', 'version'] [stderr] Traceback (most recent call last):   File "<stdin>", line 7, in <module> KeyE
- **T1** : [stderr] REFUS DESTINATION_INCONNUE: DESTINATION_INCONNUE Command exited with non-zero status 1 wall=0.88 cpu=0.90+0.05 [exit code: 1]
- **T1** : [stderr] Traceback (most recent call last):   File "/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/ring_p1_sim.py", line 1038, in <module>     sys.exit(principal())              ~~~~~~~~~^^   F

