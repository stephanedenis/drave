# Registre des manques — état au 2026-12-19

> **Résumé.** Ce que Drave **ne sait pas encore faire**, un manque par ligne, avec la mesure qui l'établit et le lien vers la fiche ou le backlog. **Ne pas charger par défaut.** Ne contient pas les chantiers en cours (→ [`roadmap.md`](roadmap.md)), ni les capacités acquises (→ [`capacites.md`](capacites.md)), ni l'historique (→ [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md)).

## 1. Moteur (A)

- **A5.4 — lien 40G non établi** : 4/4 JTAG, 4/4 cartes, 8/8 cages, horloge MAC/PCS **312,5 MHz** corrigée, **loopback 4/4** (`0xA5A503E3`), **3 liens DAC** carte↔carte, mais **NIC 0/2 / 0/2 liens** (carrier 0 ; TX `1-3.1`/optique à fiabiliser ; DAC/CDR) → [horloge/loopback](../../reports/rapport-fpga-40g-horloge-loopback.md), [JTAG](../../reports/rapport-fpga-jtag-4-sur-4.md), [backlog A5.4](backlog/A5.4-fpga.md).
- **A5.4 — fit FPGA du natif non acquis** : le 11 M quantifié fenêtre 512 déborde (104 % M20K) ; seul le profil d'inférence 3,25 Mo tient (83 %) → [stratégies FPGA](../implantation/strategies-fpga.md).
- **A6.2 — robustesse et 30B** : int4 G=32 tient la porte ÷10 sur le corpus de référence (3/3 graines réelles), mais échoue hors corpus (FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 %) ; calibration/alpha sans compromis EN+FR naïf ; **politique réentraînée gagne seulement 0,006 PPL EN/FR dans le bruit** (IC vs f32 inclut 0) ; latence CPU ×1,045 malgré flux ×51,2 ; **30B non relancé** → [politique quantifiée](../../reports/rapport-a6.2-politique-quantifiee.md), [int6/int4](../../reports/rapport-a6.2-flux-int6.md), [latence](../../reports/rapport-a6.2-latence.md), [calibration](../../reports/rapport-a6.2-int4-calibration.md).
- **A3.4 — recette Colab non validée** : compte fourni le 19/12 ; l'accès/runtime et la recette restent à vérifier ([roadmap A](roadmap-a-moteur.md)).
- **A8.3e — défaut non tranché** : lot aligné sur le jeton fait, mais reste **opt-in** ; décider avec références unifiées ou garder opt-in → [backlog A8.3e](backlog/index.md).
- **P0 — noyau exécutable non branché** : `Bloc.bloc_fonctionnel` structuré, résumé inspect et garde `Native::open`/`en_gguf` en place (176 tests Rust) ; il manque un premier profil exécutable (matriciel surface, trace DRVF de surface/rejeu, refus des couches internes) → [rapport moteur](../../reports/rapport-bloc-fonctionnel-moteur.md).

## 2. Natif (N)

- **N1 neural sous le seuil global** : 40k 3 graines 14,33 ± 1,53, F1 0,4935 ; **corpus 20× 8k 2 graines : seed1 16/61 F1 0,5225 (litt. 48/300, ext. 43/500, gab. 99,0/96,5 %), seed2 14/61 F1 0,5165 (43/300, 38/500, 99,5/96,0 %)** ; **contrôle 16k (≈0,98 époque, seed1) : réel 19/61 F1 0,5358, nature 48/300, externe 51/500 F1 0,4058, gabarits 99,0/95,0 %** — positif sur le critère pré-enregistré (reel ≥14 et litt. >42, gabarits ≥90 %, parse 61/61) mais **50 % exact toujours loin** (31,1 % réel, 16 % nature, 10,2 % externe) ; un seul seed 16k, gabarits légèrement sous 8k, volume/époques confondus ; **N1 classique reste défaut** → [N1 16k](../../reports/rapport-n1-40k-20x-16k.md), [N1 seed2](../../reports/rapport-n1-40k-20x-seed2.md), [N1 20× seed1](../../reports/rapport-n1-40k-20x.md).
- **N2 — porte < 2,5 non atteinte** : 5 graines 2,6864 ± 0,0039 (manque 0,1835) ; large 8k 3,0255 ; **contrôle 1 époque** : large bat la référence à époque égale ; **large 16k : 2,8532/2,8355, val appariée 2,98/2,66/2,87** ; **large 24k (~3,4 époques) : val 2,7709 / test 2,7541, val appariée 2,90/2,66/2,82** — progrès vs 16k, **référence 10 époques 2,6835/2,7368** garde la val mais test proche (2,7541 vs 2,7368), large très supérieur hors dépôt (30,7/9,3/18,6) ; **porte 2,5 manque ~0,25**, test≤val → poursuivre 32k/curriculum ; 3mo 2 graines négatives (3,58/3,64) → ne pas relancer ; palier 1 v4 non validé → [large 24k](../../reports/rapport-n2-large-24k.md), [16k](../../reports/rapport-n2-large-16k.md), [1 époque](../../reports/rapport-n2-ref-1ep.md), [3mo s2](../../reports/rapport-n2-3mo-seed2.md).
- **N4 — règles inédites** : 73/80 sur 8 règles couvertes mais **0/98 zéro-shot** ; N4.16–N4.18 négatifs ; N4.15 75,00 ± 2,55 → [N4.11](../../reports/rapport-n4-11-couverture-regles.md), [N4.15](../../reports/rapport-n4-15-multiseed.md).
- **N6.6f v14 non intégré** : pièces 1–4 mesurées (checkpoint, adaptateur, calibration, proxy) ; restent rôles/tokenisation, `kind v14`, golden/parité, intégration ; chef sous le lexique → [v14 checkpoint](../../reports/rapport-chef-v14-checkpoint.md).
- **N5 gelé** ; **N6.3 signature V14 multilingue** à faire ; **mémoire à 8 pas** négative (ferme N5).

## 3. Intelligence et lecteur (B, R)

- **B1.5 bloquée** : aucun corpus parallèle humain d'articles FR/EN.
- **B10.3 bloqué** : décodeur sous le plancher chrF (12,7/5,3 contre 39,6) ; l'objectif mot lève le décodeur (32,5/26,7) mais le `z` ne porte que 1,5–2,6 points — verrou = encodeur.
- **B13** : 183/183 portes internes, mais **gold de pensée T15** absent (décision humaine) et **T132/T133 2/5** ; B12.10 négatif (M4 seul = 0).
- **R31 — lecture sous le seuil, refus résolu par ablation (2 graines)** : baseline 6/24 ; **ablation négatifs seuls 2 graines : 8/24+8/24, 72/72, 0 code/cible** ; **112 o : critère maintenu, `resumer` format 6/6 contenu 0/6** ; **early400 : contenu 0/6** ; **+57 docs neufs : 9/24+9/24, 72/72, 0 code, resumer contenu 0/6 citations 3/5** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code émis (échec primaire), seed2 9/24 72/72 0 code** → **mitigé/négatif sur la réplication, plus de volume ne suffit pas** ; **positifs seuls : 1/72, 66 codes** ; reste **test 9–10/24 (≤42 %) loin de ≥ 80 %**, `resumer` 0/6 → travailler la **supervision de lecture et le refus conditionné** (pénaliser codes hors gist, curriculum, checkpoints val+contrôles), pas empiler les documents → [diagnostic](../../reports/rapport-r31-diagnostic-sft.md), [ablation](../../reports/rapport-r31-ablation.md), [112 neg](../../reports/rapport-r31-ablation-112.md), [early400](../../reports/rapport-r31-early400.md), [extra57](../../reports/rapport-r31-extra-docs.md), [extra120](../../reports/rapport-r31-extra120.md).
- **R21/R22 — seulement synthétique** : table 30/30 et relecture 29–30/30 sur 30 documents, gist160 46,7 %, 32 sections OOM ; **pas de corpus réel, retrieval non scopé, magasin bruité/mis à jour ni second modèle** → [R21 table](../../reports/rapport-r21-table-entites-seed2.md), [R22](../../reports/rapport-r22-memoire-episodique.md).
- **R1/R2/R3/R5** : R1.2-1024 = 2,6256 (point isolé, pas stable) ; R2/R3 attendent N4/N5 ; R5 attend R3 et B10.3 ; R0.4/R0.5 sont des négatifs clos → [roadmap R](roadmap-r-lecteur.md).
- **R4.4** : mesuré sur scans simulés ; **10 pages scannées réelles avec vérité humaine** manquent → [roadmap R](roadmap-r-lecteur.md).
- **Décisions humaines ouvertes** : **J4** 41/46 désaccords ; **Panini** 26 signatures B1 (0/26) et 21 signatures langue (0/21) ; **R4.4** 30 pages/10 prêtes → [dossier 17/12](../../reports/dossier-decisions-2026-12-17.md).

## 4. Données et coût (D, agent)

- **D** : Dracula FR bloquée (aucune source libre) ; diff Panini à valider/commiter ; Les Misérables et Vingt mille lieues à intégrer.
- **Coût / agent local** : session en pause faute de machine **Windows** (test, ufw, BYOK 4.1, session longue, routeur, préemption).

## 5. Ce qui n'est pas un manque

Les blocs mesurés et tenus sont dans [`capacites.md`](capacites.md) ; les portes et rouges tolérées dans [`references-non-regression.md`](references-non-regression.md) ; les mesures dans [`reports/README.md`](../../reports/README.md).
