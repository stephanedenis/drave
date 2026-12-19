# Modèle neuronal à poids fixe multicouche sur FPGA — faisabilité, budget et conditions

> **Verdict.** **Oui pour un MLP à poids fixés** (entraînés hors ligne, gelés à l'inférence)
> en **int8**, **résident sur une carte** Stratix V, tant que les poids tiennent en M20K
> (≈ **4,2 M poids int8 utiles**, 16,9 M en ternaire 2 bits dense). **Non** comme
> accélérateur de matrices dense généraliste face au GPU ; **non** pour le **ternaire
> post-entraînement** ; **non** pour des poids **aléatoires non entraînés** comme modèle
> général. Le blocage pratique n'est pas le datapath mais le **lien hôte** (PCIe non
> énuméré dans le rig, NIC 0/2) et le **RTL dense** encore à écrire.
>
> **Date** : 2026-12-19 · **Ligne de roadmap** : **P2** (bloc dense en profil matriciel)
> sous le contrat **P0** (bloc fonctionnel) — candidat préalable « P2-lite » : MLP fixe
> 224→2304→224 sur une carte.
> **Chiffre.** MLP réel 224→2304→224 = **1 032 192** poids ; int8 = **1 032 192 o** =
> **413 M20K** = **21,0 %** du total (**23,4 %** du M20K utile à 90 %) ; **3,25 µs**
> théoriques à 1 590 DSP × 200 MHz (6,5–13 µs à 50–25 % ; 5,9–23,6 µs à 110 MHz) ;
> quantification **int8** chemin entier : **1,26–1,33 %** d'erreur L2 médiane sur
> activations réelles ; **ternaire post-entraînement : 83,5 %**.
> **Mesure** : `python3 tools/modele_poids_fixe_fpga.py --sortie-json reports/poids-fixe-fpga.json`
> (CPU, numpy ; aucun RTL, aucune carte).
> **Dispositif** : FFN `up/down` du bloc `b0` de `work/n2h/base-propre.drvm`
> (SHA-256 `4577eb03…ffe880`, 224→2304→224, ReLU, convention de l'A/B P0) ; entrées
> gaussiennes et **1 024 activations `ln2` réelles** du même bloc extraites de
> `data/wiki_mix/propre/val.txt` (256 en étalonnage, 64 en test) ; graine 20261219.
> **Contrôles négatifs** : permutation des lignes → erreur L2 **1,33** (cos 0,043) ;
> mélange des poids → **1,05** (cos 0,050) ; entrée bruitée (+0,01) → **0,70 %** ;
> référence recalculée → écart **0** ; chemin entier vs flottant quantifié → **9e-16**.
> **Ce qui pourrait le rendre faux** : le débit DSP est une borne (1 MAC/DSP/cycle à
> 200 MHz, jamais synthétisée en tuile dense) ; la quantification est mesurée sur le MLP
> simplifié `up/down+ReLU`, pas sur la métrique de bout en bout ; le lien hôte et l'énergie
> ne sont pas mesurés ; voir § 6.

## 1. « Poids fixe » : trois lectures à ne pas mélanger

| lecture | ce que c'est | ce que cette fiche en dit |
|---|---|---|
| **poids fixés / gelés** | poids déterminés hors ligne, jamais mis à jour à l'inférence ; le FPGA ne fait que l'inférence (pas de STDP, pas de rétropropagation) | **cas évalué** : c'est le cas le plus simple et le plus favorable |
| **poids en virgule fixe** | représentation entière (int8, int4, ternaire) avec échelles et requantification | **mesuré** ici sur le MLP réel ; int8 tient, int4 discute, ternaire PTQ échoue |
| **poids aléatoires gelés** | poids tirés au hasard et non entraînés (features aléatoires, ELM, réservoir) | **autre question** : le dépôt a des résultats mitigés à négatifs ; pas une capacité acquise (§ 4.4) |

La suite évalue le cas principal : un **MLP multicouche entraîné hors ligne, figé à
l'inférence, en arithmétique entière**, sur une carte **Stratix V GS D5 (Storey Peak)**.
Le modèle natif complet (`drave-n0`, 11,8 M de paramètres) n'est **pas** un MLP : son
attention porte **84,4 %** de l'arithmétique et son FFN creux **5,7 %**
([strategies-fpga](../docs/implantation/strategies-fpga.md) § 3.3). Un MLP fixe est donc
un **bloc** faisable, pas une réponse au coût du modèle natif complet.

## 2. Le point de départ matériel et logiciel

| ressource | valeur | source |
|---|---|---|
| ALM | **172 600** | [stratégies](../docs/implantation/strategies-fpga.md) § 2.1 |
| M20K | **1 963** blocs = **4,91 Mo** (Quartus annonce 2 014 blocs) | idem ; `journal-bringup.md` (dépôt FPGA) |
| DSP 18×18 | **1 590** | `journal-bringup.md` ; `rapport-pe-evenementiel.md` |
| DDR3 | **9,66 Go/s** lecture, 4 Go | [carte-storey-peak.md](../docs/implantation/plan-4-fpga-40g.md) |
| PCIe / QSFP+ | 6,5 Go/s par endpoint x8 ; 4,8 Go/s utiles par lien 40G | idem |
| PE événementiel | **176 ALM**, 0 DSP, 5 M20K, **112,5 MHz** (synthèse) | `rapport-pe-evenementiel.md` |
| banc 32 PE | **6 498 ALM** (4 %), **384 M20K** (19 %), 0 DSP, **177 MHz**, 5,7 G évt/s | idem |
| lecteur DDR3 | 1 202 ALM, 4 M20K, **0,86 évt/cycle**, 109,9 MHz (simulation) | idem |

**Ce qui existe déjà** : 4 cartes programmables en JTAG (4/4), Quartus Prime Standard
21.1 avec licence d'évaluation valable **jusqu'au 2026-12-24**, PE événementiel et lecteur
DDR3 vérifiés et synthétisés, boucle 40G interne 4/4 à 312,5 MHz et 3 liens DAC
carte↔carte, contrat `bloc_fonctionnel` DRVM et A/B CPU du MLP réel
([rapport-bloc-fonctionnel-drvm](rapport-bloc-fonctionnel-drvm.md)).
**Ce qui manque pour un MLP fixe** : tuile DSP dense + bancs M20K, séquenceur de couches,
chemin retour (accumulateur → activation → couche suivante), ReLU/requantification,
chargement des poids et lecture des entrées/sorties. **Ce qui n'est pas nécessaire**
pour une première version résidente : contrôleur DDR3, KV, attention, softmax, RMSNorm,
routes, early exit, ring — c'est ce qui rend ce bloc **plus simple** que le modèle natif.

**Le lien hôte est le vrai point dur** : les 4 cartes sont dans le rig, dont le seul port
PCIe visible est occupé par la NIC et dont les root ports PCH ne sont pas énumérés ; Hauru
n'a pas de slot libre ; le ring carte↔carte fonctionne en DAC mais la **NIC est à 0/2
liens** ([horloge/loopback](rapport-fpga-40g-horloge-loopback.md),
[plan 4 cartes](../docs/implantation/plan-4-fpga-40g.md)). Aujourd'hui, un essai sur carte
se fait par **bitstream + JTAG** (auto-test avec entrées ROM/LFSR, sorties VJTAG), pas
comme un service hôte.

## 3. Budget d'un MLP fixe sur une carte

### 3.1 Poids et fit M20K (MLP réel 224→2304→224, 1 032 192 poids)

| format | octets de poids | blocs M20K | % du M20K total (4,91 Mo) | % du M20K utile (90 %) |
|---|---:|---:|---:|---:|
| f32 | 4 128 768 | 1 652 | 84,1 % | **93,5 %** (tendu, biais compris 4 138 880 o) |
| **int8** | **1 032 192** | **413** | **21,0 %** | **23,4 %** |
| int4 | 516 096 | 207 | 10,5 % | 11,7 % |
| ternaire 2 bits dense | 258 048 | 104 | 5,3 % | 5,8 % |
| binaire 1 bit | 129 024 | 52 | 2,6 % | 2,9 % |

Les biais et échelles ajoutent ~10 ko (négligeable). **Capacité sur puce** avec 90 % du
M20K moins 0,20 Mo de réserve (activations, échelles, contrôle) : **1,05 M** poids f32,
**4,22 M** int8, **8,43 M** int4, **16,87 M** ternaire 2 bits, **33,73 M** binaire.
Une carte suffit donc pour un MLP de quelques millions de poids int8 ; au-delà, il faut
la DDR3 (9,66 Go/s : 1,03 Mo de poids int8 lus une fois = **107 µs** par inférence, contre
3–13 µs sur puce) ou plusieurs cartes (non disponibles comme service aujourd'hui).

### 3.2 Calcul et bande passante

`t = MAC / (1 590 DSP × f × u)` pour **1 032 192 MAC**, 1 MAC/DSP/cycle (borne haute) :

| fréquence | débit DSP | u = 1 | u = 0,5 | u = 0,25 |
|---|---:|---:|---:|---:|
| 200 MHz | 318 GMAC/s | **3,25 µs** (308 k inf/s) | 6,49 µs | 12,98 µs |
| 110 MHz | 175 GMAC/s | 5,90 µs | 11,80 µs | 23,61 µs |

Bande passante requise pour lire 1,03 Mo de poids int8 en 3,25 µs : **318 Go/s**, soit
**16 %** de la bande passante M20K brute à 40 bits/cycle/bloc (1 963 Go/s à 200 MHz) ou
**32 %** à 20 bits/cycle/bloc (982 Go/s). Le budget est donc plausible, mais c'est le
**tuilage des bancs et le réseau d'accumulation** qui décidera (non synthétisé ici).

**Chemin événementiel** : le banc de 32 PE mesuré (177 MHz, 0,86 d'efficacité) donne
4,87 G évt/s ; le même MLP dense (1,03 M événements) prendrait **212 µs**, et **29,5 µs**
à 13,9 % d'événements réels. Le PE événementiel n'est donc pas le bon datapath pour un
MLP **dense** : il garde son sens pour un réseau creux ou si la contrainte « zéro DSP »
du cahier des charges d'origine est conservée.

### 3.3 Le concurrent : CPU et GPU

- **CPU** : l'A/B P0 mesure **0,991 ms** (numpy float64, Python) pour le même MLP
  ([rapport-bloc-fonctionnel-drvm](rapport-bloc-fonctionnel-drvm.md)). La borne FPGA
  théorique serait 300× plus rapide, mais un noyau C/Rust int8 ou GPU serait bien plus
  rapide que numpy : cette référence n'est **pas** un plancher honnête.
- **GPU** : à 380 Go/s de VRAM, lire 1,03 Mo int8 coûte **2,7 µs** et 4,14 Mo f32
  **10,9 µs** (bornes mémoire, hors lancement de noyau). Pour un petit modèle qui tient
  sur puce, le FPGA n'a donc **pas** de victoire garantie en latence brute ; il joue la
  **résidence** (pas de DDR3, pas de PCIe, pas de GPU), le **déterminisme** et une
  consommation potentiellement basse. Sur les gros modèles, le GPU reste devant
  (38× plus rapide sur les mêmes octets du 0,5 B, [bilan-multi-materiel](bilan-multi-materiel.md)).
- **Énergie** : non mesurée. À 50 W et 3–13 µs par inférence, l'ordre de grandeur est
  **0,16–0,65 mJ/inférence**, à vérifier en M5 (la carte peut consommer jusqu'à 75 W ;
  un slot x1 ne garantit que 25 W).

## 4. La qualité mesurée : int8 passe, int4 discute, ternaire PTQ échoue

### 4.1 Quantification du MLP réel (entrées réelles `ln2` du bloc b0)

Erreur relative L2 de la sortie contre la référence float64, médiane et maximum sur 64
entrées de test (gaussiennes entre parenthèses) :

| variante | rel L2 médian (réel) | rel L2 max (réel) | rel L2 médian (gaussien) | cos médian (réel) |
|---|---:|---:|---:|---:|
| int8 poids, par tenseur | 0,63 % | 0,72 % | 0,63 % | 0,99998 |
| int8 poids, par ligne | 0,46 % | 0,54 % | 0,46 % | 0,99999 |
| int4 poids, par ligne | 8,08 % | 10,30 % | 8,37 % | 0,99679 |
| ternaire TWN (post-entraînement) | **83,48 %** | 84,50 % | 83,20 % | 0,95333 |
| **chemin entier int8, par tenseur** | **1,33 %** | 2,08 % | 0,93 % | 0,99991 |
| **chemin entier int8, par ligne** | **1,26 %** | 1,73 % | 0,82 % | 0,99992 |
| chemin entier int4 poids + int8 activations | 8,12 % | 10,51 % | 8,43 % | 0,99673 |

Le **chemin entier** simule ce que ferait le FPGA : poids int8, activations int8,
accumulateur int32, échelles d'activation statiques étalonnées sur 256 activations,
ReLU entre les couches. L'écart avec le flottant déquantifié est **≤ 1,4e-14** (l'ordre
d'accumulation), donc l'arithmétique entière est exacte par rapport à son modèle.
L'écart par ligne (0,46 %) et par tenseur (0,63 %) est trop faible pour justifier
2304 multiplicateurs d'échelle : **une échelle par tenseur suffit** pour ce bloc (1,33 %
contre 1,26 % en chemin entier).
Accumulateurs : maximum mesuré **176 593** (couche 1) et **123 790** (couche 2) ;
le pire cas théorique est 224×127² = **3,61 M** (tient en 24 bits signés) pour la
couche 1 et 2304×127² = **37,16 M** (exige **27 bits**) pour la couche 2 → **int32**
partout (ou 24 bits en couche 1 et 32 bits en couche 2) ; le PE existant à 24 bits
déborderait en couche 2 dans le pire cas.
Contrôles : saturation **0** sur le test réel ; références recalculées = 0 ; poids
permutés = 1,33 d'erreur, poids mélangés = 1,05, entrée bruitée = 0,70 %.

### 4.2 Le MLP jouet confirme la forme

Sur le MLP 32→64→10 de 2 688 poids ([rapport-minimal](rapport-minimal.md)) :
float **76,07 %**, int8 **76,27 %**, int4 **74,12 %**, ternaire post-entraînement
**49,71 %**, 4 plans ternaires **75,98 %** ; le chemin entier (poids ternaires,
activations int8) rend **49,22 %** contre 49,71 % en flottant, avec une exactitude
arithmétique de 4,2e-7 / 1,9e-6. **Réserves** : 2 688 poids seulement ; le ternaire
**entraîné** (BitNet) n'est pas testé.

### 4.3 Ce que ça impose

- **int8** : c'est la voie par défaut (qualité mesurée 1,3 % d'erreur de fonction,
  poids 4× plus petits que f32, DSP 18×18 adaptés).
- **int4** : 8 % d'erreur sur ce bloc ; acceptable ou non selon la tolérance de la tâche,
  à mesurer sur la métrique finale ; le réentraînement ou les échelles par ligne aident.
- **ternaire** : après coup, **83,5 %** d'erreur sur ce bloc et 76→50 % sur le jouet ;
  **seul un modèle entraîné ternaire** est une option (stratégie S6), pas une
  quantification a posteriori.

### 4.4 Poids aléatoires gelés : pas une capacité acquise

Si « poids fixe » veut dire **non entraîné** : le dépôt a un résultat positif modeste
(ELM 2 couches, 64 cachés : fidélité test **0,5725** contre 0,5582 pour la constante,
meilleure invariance 0,8882, au-delà de 256 cachés la donnée plafonne,
[rapport-pont-semantique](rapport-pont-semantique.md) § 7–8) et surtout des **négatifs** :
le réservoir aléatoire gelé **coûte** en fidélité et en structure sur la transformation
contenu/langue (−0,041 de fidélité, −0,344 de rapport,
[toutes-langues § 70–72](toutes-langues/076-76-la-reserve-du-75-4-est-mesuree-et-elle-t.md)),
et le banc Diehl & Cook pré-enregistré prend les **poids aléatoires gelés comme témoin
négatif** de H1 ([diehl-cook](../docs/implantation/diehl-cook.md) § 6). Un MLP fixe
**sans entraînement** ne peut pas être présenté comme un modèle général ; il faut soit
des poids entraînés hors ligne, soit une tâche où les features aléatoires sont mesurées.

## 5. Ce que serait l'architecture (esquisse)

**Version recommandée (une carte, résidente)** :

1. **Poids int8 en M20K**, tuilés par lignes de sortie (par exemple des tuiles de
   destinations) ; chargés une fois (init M20K du bitstream ou chargement JTAG/hôte),
   **jamais modifiés à l'inférence**.
2. **Tuile DSP 18×18** : 1 590 DSP organisés en tuiles (chaque DSP accumule un produit
   int8×int8), activations diffusées aux tuiles, **accumulateurs int32** en registres
   ou M20K, réduction finale par tuile ; le banc M20K doit fournir un poids par cycle et
   par DSP (banking/duplication à régler par la synthèse).
3. **ReLU + requantification** : échelle par tenseur (une constante), décalage/multiplier
   fixe vers int8 ; pas de softmax, pas de LayerNorm dans un MLP nu.
4. **Séquenceur FSM** : parcourt les couches ; pas de KV, pas de routes, pas de ring.
5. **Contrat P0** : `bloc_fonctionnel` `matriciel` (surface entrée/sortie, couches
   internes déclarées, trace de surface, tolérance, contrôles négatifs : poids permutés,
   couche manquante, dimension fausse) ; le rejeu se juge à la surface.
6. **I/O de mise au point** : poids en M20K, vecteurs de test en ROM/LFSR, sortie par
   VJTAG — c'est faisable **sans** lien hôte. Le service hôte attendra un chemin PCIe
   (slot libre/riser) ou le lien 40G/NIC (A5.4).

**Si le modèle dépasse ~4,2 M poids int8** : int4 (8,4 M) si la qualité tient ;
ternaire seulement **entraîné** ; sinon DDR3 (9,66 Go/s, chemin S1 existant mais
contrôleur DDR3/séquenceur/retour à écrire) ; ou 4 cartes en répliques/pipeline **quand**
le ring et le lien hôte seront opérationnels. **Ne pas** compter sur les 4 cartes
aujourd'hui : le ring carte↔carte est en DAC mais la NIC est à 0/2 et le rig n'énumère
pas les cartes en PCIe.

## 6. Ce qui pourrait rendre cette évaluation fausse

| affirmation | ce qui la rendrait fausse | contrôle |
|---|---|---|
| 3,25 µs / 318 GMAC/s | la tuile DSP ne tient pas 1 MAC/DSP/cycle à 200 MHz ; le fmax réel est 110–177 MHz (mesuré sur PE/banc) ou 124 MHz (première synthèse) ; congestion du réseau d'accumulation | M2/M3 : simulation + Quartus de la tuile |
| 413 M20K / 21 % | les 2 014 blocs de Quartus (vs 1 963), le banking, les échelles, les accumulateurs et les activations ajoutent des blocs ; le fit réel n'est pas fait | export int8 + rapport de fit Quartus |
| 318 Go/s tenus | les conflits de bancs M20K ou le routage limitent à 20–40 b/cycle/bloc ; la bande passante utile n'est pas mesurée | M2 : simulateur de tuiles, conflits |
| int8 à 1,3 % | le MLP évalué est `up/down+ReLU` (convention P0), pas le FFN complet (`gate/up/SiLU/k-WTA/routeur`) ; la métrique de bout en bout (bpb/tâche) n'est pas mesurée ; les échelles d'activation sont statiques (dérive de distribution) | M1 : quantifier le FFN/modèle complet et mesurer la métrique |
| un MLP fixe « suffit » | le modèle natif 11 M est dominé par l'attention (84,4 %) ; un MLP fixe n'est qu'un bloc, pas le modèle | ne pas confondre bloc et modèle natif |
| le FPGA vaut le coup | le GPU fait aussi bien/mieux à énergie comparable ; le CPU/Rust int8 est plus rapide que numpy ; l'énergie n'est pas mesurée | M5 : même contrat, même modèle, CPU/GPU/FPGA mesurés |
| un service est possible | pas de PCIe énuméré dans le rig, NIC 0/2, pas de slot libre sur Hauru ; le JTAG seul ne fait pas un service | A5.4 (lien) ou slot PCIe |
| la licence tient | licence Quartus d'évaluation jusqu'au **2026-12-24** | renouveler avant tout chantier RTL |
| « poids fixe » = aléatoire | résultats négatifs du dépôt sur réservoir/poids gelés ; ELM positif modeste et dépendant de la donnée | mesurer la tâche visée, sinon poids entraînés |

## 7. Réponse et prochaine action

**Réponse** : la possibilité existe et elle est **raisonnable pour un premier bloc
fonctionnel** — un MLP multicouche à poids entraînés hors ligne, **int8**, résident sur
**une carte** (poids en M20K, MAC sur les DSP, accumulateur int32, ReLU/requantification),
avec le contrat P0. Elle ne demande **ni** attention, **ni** KV, **ni** DDR3, **ni** ring,
et se vérifie en simulation, synthèse et auto-test JTAG. Elle ne promet **pas** de battre
le GPU sur le débit dense, **pas** de faire du ternaire sans entraînement, **pas** de
remplacer le modèle natif 11 M, et **pas** un service hôte tant que A5.4 (ou un slot
PCIe) n'est pas débloqué.

**Prochaine action proposée** (jalon P0/P2-lite) : écrire la tuile DSP + bancs M20K
(paramétrée, 1 couche d'abord), la simuler contre une référence int8 CPU (M2), la
synthétiser sur `5SGSMD5K1F40C1` (M3 : fmax, ALM, M20K, DSP, fit du MLP complet), puis
auto-test carte par JTAG (M4) avant toute mesure de service. **Licence Quartus à
renouveler d'abord** (expire le 2026-12-24).

## 8. Reproductibilité

```bash
python3 tools/modele_poids_fixe_fpga.py --sortie-json reports/poids-fixe-fpga.json
```

Le JSON `reports/poids-fixe-fpga.json` porte le dispositif (SHA-256 du DRVM et du corpus),
les variantes, les contrôles négatifs, les entrées matérielles et les estimations.
Le MLP évalué est le `blocks.0.ffn.up/down` de `work/n2h/base-propre.drvm` (f32, hors
dépôt) ; les activations réelles sont les sorties `ln2` du bloc `b0` sur les 1 024
premiers octets de `data/wiki_mix/propre/val.txt`. Les chiffres matériels de référence
sont dans [stratégies FPGA](../docs/implantation/strategies-fpga.md),
[bilan multi-matériel](bilan-multi-materiel.md),
[rapport-bloc-fonctionnel-drvm](rapport-bloc-fonctionnel-drvm.md) et
[horloge/loopback 40G](rapport-fpga-40g-horloge-loopback.md).

## 9. Suite M2/M3

La tuile dense int8 qui implémente ce MLP est écrite, simulée bit-exacte et
synthétisée : [rapport-tuile-mlp-fpga](rapport-tuile-mlp-fpga.md) (up 224 et down
2304 : 0 divergence ; Quartus : 1 115/1 119 ALM, 40 DSP, 9/66 M20K, cœur ≈ 224/221 MHz).
