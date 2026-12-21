# Registre des manques — état au 2026-12-19

> **Résumé.** Ce que Drave **ne sait pas encore faire**, un manque par ligne, avec la mesure qui l'établit et le lien vers la fiche ou le backlog. **Ne pas charger par défaut.** Ne contient pas les chantiers en cours (→ [`roadmap.md`](roadmap.md)), ni les capacités acquises (→ [`capacites.md`](capacites.md)), ni l'historique (→ [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md)).

## 1. Moteur (A)

- **A5.4 — lien 40G non établi** : 4/4 JTAG, 4/4 cartes, 8/8 cages, horloge MAC/PCS **312,5 MHz** corrigée, **loopback 4/4** (`0xA5A503E3`), **3 liens DAC** carte↔carte, mais **NIC 0/2 / 0/2 liens** (carrier 0 ; TX `1-3.1`/optique à fiabiliser ; DAC/CDR) → [horloge/loopback](../../reports/rapport-fpga-40g-horloge-loopback.md), [JTAG](../../reports/rapport-fpga-jtag-4-sur-4.md), [backlog A5.4](backlog/A5.4-fpga.md).
- **A5.4 — fit FPGA du natif non acquis** : le 11 M quantifié fenêtre 512 déborde (104 % M20K) ; seul le profil d'inférence 3,25 Mo tient (83 %) → [stratégies FPGA](../implantation/strategies-fpga.md).
- **A6.2 — robustesse et 30B** : int4 G=32 tient la porte ÷10 sur le corpus de référence (3/3 graines réelles), mais échoue hors corpus (FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 %) ; calibration/alpha sans compromis EN+FR naïf ; **politique réentraînée gagne seulement 0,006 PPL EN/FR dans le bruit** (IC vs f32 inclut 0) ; latence CPU ×1,045 malgré flux ×51,2 ; **30B non relancé** → [politique quantifiée](../../reports/rapport-a6.2-politique-quantifiee.md), [int6/int4](../../reports/rapport-a6.2-flux-int6.md), [latence](../../reports/rapport-a6.2-latence.md), [calibration](../../reports/rapport-a6.2-int4-calibration.md).
- **A3.4 — recette Colab non validée** : compte fourni le 19/12 ; l'accès/runtime et la recette restent à vérifier ([roadmap A](roadmap-a-moteur.md)).
- **A8.3e — défaut non tranché** : lot aligné sur le jeton fait, mais reste **opt-in** ; décider avec références unifiées ou garder opt-in → [backlog A8.3e](backlog/index.md).
- **P0 — reste modèle complet** : `Native::open`/`Native::ffn` intégrés (variante b0 FFN dense, logits à 9,5e-6), porte shell verte, trace/rejeu DRVF v4, A/B réel écart 0,0 ; manquent la trace de surface au niveau modèle complet, GGUF (refus documenté) et un A/B sur corpus/GPU → [modèle complet](../../reports/rapport-bloc-fonctionnel-modele-complet.md).

## 2. Natif (N)

- **N1 neural sous le seuil global** : 40k 3 graines 14,33 ± 1,53, F1 0,4935 ; **20× 8k 2 graines : 16/61 F1 0,5225, 14/61 F1 0,5165** ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61 = 30,3 %, F1 0,548), nature 48/45 (46,5), externe 51/53 (52/500), gabarits 99,0–99,5/95,0–96,0 %** — positif pré-enregistré et répliqué 2 graines, **50 % exact toujours loin** (30,3 % réel, 15–16 % nature, 10,2–10,6 % externe) ; volume/époques confondus, PPL non mesurée ; **N1 classique reste défaut** → [N1 16k seed2](../../reports/rapport-n1-40k-20x-16k-seed2.md), [N1 16k seed1](../../reports/rapport-n1-40k-20x-16k.md), [N1 20× seed2](../../reports/rapport-n1-40k-20x-seed2.md).
- **N2 — porte < 2,5 non atteinte** : 5 graines 2,6864 ± 0,0039 (manque 0,1835) ; large 8k 3,0255 ; **contrôle 1 époque** ; **16k : 2,8532/2,8355** ; **24k : 2,7709/2,7541, val appariée 2,90/2,66/2,82** ; **32k (~4,5 époques) : val 2,7280 / test 2,7150, val appariée 2,86/2,68/2,80** — **le test bat la référence 10 époques (2,7368)**, la val reste au-dessus (2,6835), large très supérieur hors dépôt ; **porte 2,5 manque ~0,22**, test≤val → poursuivre 40k/curriculum ; 3mo 2 graines négatives (3,58/3,64) → ne pas relancer ; palier 1 v4 non validé → [large 32k](../../reports/rapport-n2-large-32k.md), [24k](../../reports/rapport-n2-large-24k.md), [16k](../../reports/rapport-n2-large-16k.md), [1 époque](../../reports/rapport-n2-ref-1ep.md).
- **N4 — règles inédites** : 73/80 sur 8 règles couvertes mais **0/98 zéro-shot** ; N4.16–N4.18 négatifs ; N4.15 75,00 ± 2,55 → [N4.11](../../reports/rapport-n4-11-couverture-regles.md), [N4.15](../../reports/rapport-n4-15-multiseed.md).
- **N6.6f v14 non intégré** : pièces 1–4 mesurées (checkpoint, adaptateur, calibration, proxy) ; restent rôles/tokenisation, `kind v14`, golden/parité, intégration ; chef sous le lexique → [v14 checkpoint](../../reports/rapport-chef-v14-checkpoint.md).
- **N5 gelé** ; **N6.3 signature V14 multilingue** à faire ; **mémoire à 8 pas** négative (ferme N5).

## 3. Intelligence et lecteur (B, R)

- **B1.5 bloquée** : aucun corpus parallèle humain d'articles FR/EN.
- **B10.3 bloqué** : décodeur sous le plancher chrF (12,7/5,3 contre 39,6) ; l'objectif mot lève le décodeur (32,5/26,7) mais le `z` ne porte que 1,5–2,6 points — verrou = encodeur.
- **B13** : 183/183 portes internes, mais **gold de pensée T15** absent (décision humaine) et **T132/T133 2/5** ; B12.10 négatif (M4 seul = 0).
- **R31 — lecture sous le seuil, refus résolu par ablation (2 graines)** : baseline 6/24 ; **ablation neg seule 2 graines : 8/24+8/24, 72/72, 0 code** ; **112 o : resumer format 6/6 contenu 0/6** ; **early400 : contenu 0/6** ; **+57 docs : 9/24+9/24, 72/72, 0 code, resumer contenu 0/6 citations 3/5** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code émis, seed2 9/24 72/72 0 code** ; **lr 1e-4 sur extra57 : 9/24+9/24 (aucun gain), seed2 69/72 + 1 code émis → négatif, garder 5e-5** ; **positifs seuls : 1/72, 66 codes** ; **supervision contenu 2x + refus conditionné : seed1 10/24 72/72 0 code, seed2 8/24 71/72 (typo), resumer 0/6 → mitigé** ; **curriculum 200 négatifs + checkpoints : seed1 11/24, seed2 9/24, 72/72 sur 2 graines, 0 code cible, resumer 0/6 → primaire réussi** ; **copie/lecture 508 exemples : seed1 11/24, seed2 10/24, 72/72, 0 code, resumer 0/6 → léger +1 test, pas de gain contenu** ; reste **test 10–11/24 (≤46 %) loin de ≥ 80 %**, `resumer` 0/6 → **lecture ciblée distracteurs/contrastif**, pas volume ni lr → [diagnostic](../../reports/rapport-r31-diagnostic-sft.md), [ablation](../../reports/rapport-r31-ablation.md), [extra57](../../reports/rapport-r31-extra-docs.md), [extra120](../../reports/rapport-r31-extra120.md), [lr1e-4](../../reports/rapport-r31-extra57-lr1e4.md), [supervision](../../reports/rapport-r31-supervision.md), [curriculum](../../reports/rapport-r31-curriculum.md), [copie](../../reports/rapport-r31-copie.md).
- **R21/R22 — seulement synthétique** : table 30/30 et relecture 29–30/30 sur 30 documents, gist160 46,7 %, 32 sections OOM ; **pas de corpus réel, retrieval non scopé, magasin bruité/mis à jour ni second modèle** → [R21 table](../../reports/rapport-r21-table-entites-seed2.md), [R22](../../reports/rapport-r22-memoire-episodique.md).
- **R1/R2/R3/R5** : R1.2-1024 = 2,6256 (point isolé, pas stable) ; R2/R3 attendent N4/N5 ; R5 attend R3 et B10.3 ; R0.4/R0.5 sont des négatifs clos → [roadmap R](roadmap-r-lecteur.md).
- **R4.4** : mesuré sur scans simulés ; **10 pages scannées réelles avec vérité humaine** manquent → [roadmap R](roadmap-r-lecteur.md).
- **Décisions humaines ouvertes** : **J4** 41/46 désaccords ; **Panini** 26 signatures B1 (0/26) et 21 signatures langue (0/21) ; **R4.4** 30 pages/10 prêtes → [dossier 17/12](../../reports/dossier-decisions-2026-12-17.md).

## 4. Données et coût (D, agent)

- **D** : Dracula FR bloquée (aucune source libre) ; diff Panini à valider/commiter ; Les Misérables et Vingt mille lieues à intégrer.
- **Coût / agent local** : session en pause faute de machine **Windows** (test, ufw, BYOK 4.1, session longue, routeur, préemption).

## 5. Ce qui n'est pas un manque

Les blocs mesurés et tenus sont dans [`capacites.md`](capacites.md) ; les portes et rouges tolérées dans [`references-non-regression.md`](references-non-regression.md) ; les mesures dans [`reports/README.md`](../../reports/README.md).
