# Plan des blocs fonctionnels pour le FPGA (19/12/2026)

> **Résumé.** Plan de candidature et d'ordre des **blocs fonctionnels** qui bénéficieront du FPGA quand l'infrastructure A5.4 sera fonctionnelle. Ce n'est pas un engagement RTL : chaque bloc doit d'abord passer le contrat [`blocs-fonctionnels.md`](../theorie/blocs-fonctionnels.md), un A/B CPU/GPU, puis les portes du ring. L'infra est en cours : **horloge MAC/PCS 312,5 MHz corrigée**, 4/4 loopback, 3 liens DAC carte↔carte, **NIC 0/2** (`Disabled`) → design deux ports QSFP0+QSFP1 puis isoler NIC/AOC ([fiche](../../reports/rapport-fpga-40g-horloge-loopback.md)). **Ne pas charger** pour une autre tâche ; les stratégies matérielles détaillées sont dans [`strategies-fpga.md`](strategies-fpga.md) et [`plan-4-fpga-40g.md`](plan-4-fpga-40g.md).

## 1. Critères de sélection

Un bloc est candidat FPGA seulement si les **quatre conditions** sont réunies :

1. **Gain mesuré** contre CPU/GPU sur le même contrat : débit (événements/s, jetons/s, octets/s), latence, énergie par événement ou par jeton, ou résidence/déterminisme.
2. **Profil matériel** : flux d'événements creux, codec/routeur de faits, matrice dense à DSP, ou service résident à faible consommation ; pas « parce que FPGA ».
3. **Contrat Drave** : surface native + intérieur multicouche (natif ou matriciel), trace DRVF de surface, rejeu, tolérance, porte-perturbation et contrôles négatifs.
4. **Bénéfice après intégration** : le gain reste vrai quand on ajoute le lien 40G, le ring et le protocole ; sinon, le bloc reste CPU/GPU.

Chaque candidat doit fournir : une **baseline CPU/GPU**, un **négatif** (poids aléatoires/permutés, module absent, entrée aléatoire), une **porte** et une fiche `reports/`.

## 2. Candidats, par priorité

| priorité | bloc fonctionnel | pourquoi le FPGA | prérequis | mesure / porte |
|---|---|---|---|---|
| **P0** | **Contrat de bloc fonctionnel + backend matriciel de référence (CPU/GPU)** | pas FPGA-spécifique : rend les autres substituables et mesurables | **fait 20/12** : champ DRVM validé Rust/Python, `Bloc`/garde moteur, **profils exécutables `matriciel` dense + `natif` événementiel creux**, **porte shell `porte-bloc-fonctionnel.sh` verte (P1–P6, 4,1 s)** ; A/B réel MLP 224→2304→224 écart max **0,0** vs Python pour les deux profils (même SHA de trace, rejeu identique, 14,5 ms processus compris) ; **intégration `Native::open` modèle complet faite** (variante b0 FFN dense, logits à 9,5e-6) ; reste GGUF/trace modèle/A/B corpus/GPU | équivalence, surface seule, trace/rejeu, A/B natif vs matriciel |
| **P1** | **Workers de bus / ring : codec DRVF `liste-h`, compactage, répartition d'événements, nœud de service** | flux déterministes, sans matrice ; exerce le ring et la distribution avant tout modèle | **banc hôte 19/12** : 517 513 o DRVF → 180 711 o `liste-h` (×2,86), 5 hops bit-exact, 12/12 négatifs, porte 0 ; reste lien 0/2 → 2/2, G3/G5 et `ring_node` réel | débit (év/s, octets/s), latence, rejeu bit-exact, contrôle négatif ring sans lien |
| **P2** | **Bloc dense 11 M (attention/projections) en profil matriciel dans un bloc fonctionnel** | résidence 11 M sur connes M20K, énergie, service déterministe ; l'attention est **84,4 %** des événements du natif | **P2-lite 19/12** : MLP 224→2304→224 int8 tient en **413 M20K (21 %)**, 3,25 µs théoriques, erreur 1,26–1,33 %, ternaire PTQ 83,5 % ([rapport](../../reports/rapport-modele-poids-fixe-fpga.md)) ; reste lien NIC 0/2, RTL dense et M1 fit (3,25 Mo, fenêtre 256/KV int4), backend P0 | jetons/s, latence, mJ/jeton, exactitude vs GPU ; contrôle : poids aléatoires, sortie tronquée |
| **P3** | **FFN creux / k-WTA / sortie précoce (bloc natif événementiel)** | le seul vrai flux creux événementiel ; profil natif du bloc fonctionnel | fit M1, granularité événementielle, routage appris, P0 | événements/jeton, énergie/événement, PPL/qualité vs dense GPU ; contrôle : support permuté |
| **P4** | **Routeur R0.7 / filtre classique R21 / relecture R22 (blocs classiques)** | débit déterministe, filtrage streaming, éventuellement embarqué ; **seulement si** la mesure montre un goulet CPU | corpus réel, contrat de bloc fonctionnel, débit mesuré sur hôte | requêtes/s, latence, exactitude/citation ; contrôle : requête aléatoire, store vide |
| **P5** | **Blocs de preuve/OCR/vision spécialisés** | parallélisme de flux ou énergie ; **non prioritaire** tant que P1–P3 ne sont pas mesurés | M1, état de l'art OCR/vision, budget énergie | WER/exactitude, débit, énergie ; contrôles négatifs existants |

**Lecture.** Le FPGA des 4 cartes n'est **pas** un accélérateur de matrices dense généraliste (le GPU garde le débit dense) ; sa valeur est la **résidence**, l'**énergie**, le **déterminisme**, la **distribution** et le **bus**. C'est pourquoi **P1 (bus/ring) précède P2/P3** : même si le modèle reste au GPU, le ring doit d'abord être fonctionnel et utile. Le FFN creux n'est que 5,7 % de l'arithmétique du natif ; **l'attention domine** (84,4 %) : ne pas commencer par le PE événementiel en croyant qu'il portera tout le modèle.

## 3. Ordre de travail (jalons)

| jalon | contenu | critère de sortie | dépendances |
|---|---|---|---|
| **J0 — fait 20/12** | simplifier docs ; P0 champ DRVM validé Rust/Python, POC, A/B réel, **profil exécutable `matriciel` Rust + trace/rejeu DRVF v4 de surface** ([rapport](../../reports/rapport-bloc-fonctionnel-executable.md)) ; P1 banc hôte livré : ring 4 workers + hôte, DRVF/`liste-h`, 5 hops bit-exact, 12/12 négatifs ([rapport](../../reports/rapport-ring-p1-sim.md)) | tests verts, portes P0/P1 code 0, fiches | cette refonte |
| **J1 — infra** | design 2 ports QSFP0+QSFP1 ; isoler NIC/AOC ; obtenir **2/2 liens** ; valider PHY/DAC/CDR et le ring | lien mesuré, ring 4 nœuds, protocole v5 | A5.4 |
| **J2 — bus** | banc hôte P1 **fait** (codec, 4 workers, 5 hops bit-exact) ; reste brancher `ring_node` réel et rejouer 16,6 Mo/128 jetons à 40 k tok/s | débit cible, rejeu identique, 0 perte | J1, P0, P1 |
| **J3 — modèle** | M1 fit 11 M (3,61 Mo quantifié / profil 3,25 Mo) ; M2/M3 simulateur et synthèse | fit ≤ 90 %, 110–177 MHz, énergie mesurée | J1/J2, M1 |
| **J4 — P2/P3** | bloc dense 11 M en profil matriciel FPGA, puis FFN créux natif | A/B GPU vs FPGA, gain énergie/latence ou résidence | J3 |
| **J5 — ouverture** | P4/P5 seulement si la mesure le justifie ; modèle 142 M/300 M non planifié avant N2/N1 | fiche + porte + décision | J4, seuils N |

## 4. Contrôles négatifs et décisions à ne pas rater

- **Négatif de lien** : sans lien 40G, aucune mesure FPGA n'est un résultat (le module local peut être testé, pas le ring).
- **Négatif de fit** : un poids quantifié qui déborde la M20K sans profil d'inférence est un refus, pas un « presque ».
- **Négatif de gain** : si le GPU fait aussi bien/mieux à énergie comparable, le bloc reste GPU ; le FPGA ne se justifie pas par l'existence du matériel.
- **Décision M1** : le point 11 M à fenêtre 512 quantifié (3,61 Mo) ne tient pas (104 % M20K) ; le profil d'inférence (fenêtre 256/KV int4, 3,25 Mo) tient (83 %) : à mesurer, pas à supposer.
- **Ne pas mélanger** : contrat de bloc fonctionnel (sémantique, docs/theorie) et optimisation matérielle (implantation, ce plan). Le premier doit être stable avant le second.

## Voir aussi

- [Blocs fonctionnels](../theorie/blocs-fonctionnels.md) · [Architecture native](../theorie/architecture-native.md)
- [Stratégies FPGA](strategies-fpga.md) · [Plan 4 cartes FPGA/40G](plan-4-fpga-40g.md)
- [A5.4 — fiche FPGA](../pilotage/backlog/A5.4-fpga.md) · [Rapport JTAG 4/4](../../reports/rapport-fpga-jtag-4-sur-4.md) · [Rapport PHY 40G](../../reports/rapport-ring-40g-phy.md)
- [Roadmap A](../pilotage/roadmap-a-moteur.md) · [Capacités réelles](../pilotage/capacites.md)
