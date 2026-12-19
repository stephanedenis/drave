# Registre des manques — état au 2026-12-19

> **Résumé.** Ce que Drave **ne sait pas encore faire**, un manque par ligne, avec la mesure qui l'établit et le lien vers la fiche ou le backlog. **Ne pas charger par défaut.** Ne contient pas les chantiers en cours (→ [`roadmap.md`](roadmap.md)), ni les capacités acquises (→ [`capacites.md`](capacites.md)), ni l'historique (→ [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md)).

## 1. Moteur (A)

- **A5.4 — lien 40G non établi** : 4/4 JTAG, 4/4 cartes programmées, 8/8 cages, mais **0/2 liens**, carrier 0, TX `1-3.1` instable, optique fluctuante ; DAC/CDR manquants → [fiche JTAG](../../reports/rapport-fpga-jtag-4-sur-4.md), [backlog A5.4](backlog/A5.4-fpga.md).
- **A5.4 — fit FPGA du natif non acquis** : le 11 M quantifié fenêtre 512 déborde (104 % M20K) ; seul le profil d'inférence 3,25 Mo tient (83 %) → [stratégies FPGA](../implantation/strategies-fpga.md).
- **A6.2 — robustesse et 30B** : int4 G=32 tient la porte ÷10 sur le corpus de référence (3/3 graines réelles), mais échoue hors corpus (FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 %) ; calibration/alpha sans compromis EN+FR ; latence CPU ×1,045 malgré flux ×51,2 ; **30B non relancé** → [int6/int4](../../reports/rapport-a6.2-flux-int6.md), [latence](../../reports/rapport-a6.2-latence.md), [calibration](../../reports/rapport-a6.2-int4-calibration.md).
- **A3.4 — recette Colab non validée** : compte fourni le 19/12 ; l'accès/runtime et la recette restent à vérifier ([roadmap A](roadmap-a-moteur.md)).
- **A8.3e — défaut non tranché** : lot aligné sur le jeton fait, mais reste **opt-in** ; décider avec références unifiées ou garder opt-in → [backlog A8.3e](backlog/index.md).

## 2. Natif (N)

- **N1 neural sous le seuil** : 40k 3 graines 14,33 ± 1,53 exact (13–16/61), F1 0,4935 ; 48k 12,67 ± 2,08 ; critère 50 %/F1 0,5 non atteint ; **N1 classique reste défaut** → [40k s3](../../reports/rapport-n1-40k-seed3.md), [48k s3](../../reports/rapport-n1-48k-seed3.md).
- **N2 — porte < 2,5 non atteinte** : 5 graines 2,6864 ± 0,0039 (manque 0,1835) ; corpus large 29,06 Mo négatif 3,0255 ; sous-corpus apparié 3,24 Mo négatif 3,5783 ; palier 1 v4 non validé → [seeds n=5](../../reports/rapport-n2-seeds-n5.md), [3mo](../../reports/rapport-n2-3mo.md).
- **N4 — règles inédites** : 73/80 sur 8 règles couvertes mais **0/98 zéro-shot** ; N4.16–N4.18 négatifs ; N4.15 75,00 ± 2,55 → [N4.11](../../reports/rapport-n4-11-couverture-regles.md), [N4.15](../../reports/rapport-n4-15-multiseed.md).
- **N6.6f v14 non intégré** : pièces 1–4 mesurées (checkpoint, adaptateur, calibration, proxy) ; restent rôles/tokenisation, `kind v14`, golden/parité, intégration ; chef sous le lexique → [v14 checkpoint](../../reports/rapport-chef-v14-checkpoint.md).
- **N5 gelé** ; **N6.3 signature V14 multilingue** à faire ; **mémoire à 8 pas** négative (ferme N5).

## 3. Intelligence et lecteur (B, R)

- **B1.5 bloquée** : aucun corpus parallèle humain d'articles FR/EN.
- **B10.3 bloqué** : décodeur sous le plancher chrF (12,7/5,3 contre 39,6) ; l'objectif mot lève le décodeur (32,5/26,7) mais le `z` ne porte que 1,5–2,6 points — verrou = encodeur.
- **B13** : 183/183 portes internes, mais **gold de pensée T15** absent (décision humaine) et **T132/T133 2/5** ; B12.10 négatif (M4 seul = 0).
- **R31 — SFT de lecture sous le seuil** : baseline 6/24 difficile, SFT court 8/24 mais contrôles inconnu 62–70/72 et 1 code cible émis ; critère ≥ 80 % tenu à l'écart non atteint → [SFT court s2](../../reports/rapport-r31-sft-court-seed2.md).
- **R21/R22 — seulement synthétique** : table 30/30 et relecture 29–30/30 sur 30 documents, gist160 46,7 %, 32 sections OOM ; **pas de corpus réel, retrieval non scopé, magasin bruité/mis à jour ni second modèle** → [R21 table](../../reports/rapport-r21-table-entites-seed2.md), [R22](../../reports/rapport-r22-memoire-episodique.md).
- **R1/R2/R3/R5** : R1.2-1024 = 2,6256 (point isolé, pas stable) ; R2/R3 attendent N4/N5 ; R5 attend R3 et B10.3 ; R0.4/R0.5 sont des négatifs clos → [roadmap R](roadmap-r-lecteur.md).
- **R4.4** : mesuré sur scans simulés ; **10 pages scannées réelles avec vérité humaine** manquent → [roadmap R](roadmap-r-lecteur.md).
- **Décisions humaines ouvertes** : **J4** 41/46 désaccords ; **Panini** 26 signatures B1 (0/26) et 21 signatures langue (0/21) ; **R4.4** 30 pages/10 prêtes → [dossier 17/12](../../reports/dossier-decisions-2026-12-17.md).

## 4. Données et coût (D, agent)

- **D** : Dracula FR bloquée (aucune source libre) ; diff Panini à valider/commiter ; Les Misérables et Vingt mille lieues à intégrer.
- **Coût / agent local** : session en pause faute de machine **Windows** (test, ufw, BYOK 4.1, session longue, routeur, préemption).

## 5. Ce qui n'est pas un manque

Les blocs mesurés et tenus sont dans [`capacites.md`](capacites.md) ; les portes et rouges tolérées dans [`references-non-regression.md`](references-non-regression.md) ; les mesures dans [`reports/README.md`](../../reports/README.md).
