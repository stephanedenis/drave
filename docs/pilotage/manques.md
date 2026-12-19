# Registre des manques — état au 18/12/2026

> **Document daté — dernière vérification : 2026-12-18. Résumé —** ce que le dépôt **ne sait pas
> encore faire**, par programme, avec la mesure qui l'établit et le lien vers la fiche. **ne pas charger par défaut** : lire le résumé puis la section utile. L'état courant est dans
> [`en-cours.md`](en-cours.md), l'ordre dans [`roadmap.md`](roadmap.md), les contrats dans
> [`backlog/index.md`](backlog/index.md).

> **Note.** Le registre historique **M1–M9 / N1–N5** du 27/10 (moteur, modèle, architecture) a été
> remplacé : plusieurs de ses entrées sont closes ou ont changé de nom depuis (M8 corrigé, M9 livré
> partiellement, N3/N6 mesurés, portes 49 → 113). Il reste lisible dans l'historique git de ce
> fichier ; ci-dessous, seuls les **manques vérifiés au 18/12** sont consignés.

## 1. Moteur (A)

- **A5.4 — ring matériel non établi.** La NIC 2 × 40G est installée (x8 Gen3, NUMA 1, 2/2 liens
  down), la PHY 40G émet, les horloges 125/644 MHz vivent, mais **carrier 0** : le NIC ne verrouille
  pas (modules sans CDR), le diagnostic logiciel ne lit ni ID ni verrou (refclk/calibration),
  **3/4 JTAG** (`1-3.2` HS) et les **DAC/CDR** manquent. Mesures : [`usb-4-liens`](../../reports/rapport-usb-4-liens.md),
  [`synthèse 40G`](../../reports/rapport-synthese-40g.md), [`ring-40g-phy`](../../reports/rapport-ring-40g-phy.md).
- **A6.2 — 30B non relancé, marge int4 faible.** Le flux est mesuré (16,6 Mo = 3,12 %, experts
  1,097 Go/jeton en RAM, HC 838,86 Mo/passe de 128) ; routage appris ÷2 vs top-2 ; int8 ÷8 vs
  top-2 ; **int4 groupé G=32 : PPL 32,4768 ≤ 32,6182, flux 727 920 o/jeton = ÷12,8 vs top-2 /
  ÷51,2 vs dense → porte ÷10 vs top-2 atteinte localement sur l'anglais** (marge qualité 0,43 %, IC95 ΔNLL
  inclut 0 ; int6 G=64 946 320 manque la cible de 6,50 bits/param). **Négatifs robustesse** : le
  corpus français (+1,64 %), `wikitext2_test.txt` (+1,58 %) et `corpus_en.txt` (+1,75 %) échouent
  la qualité ; seed 7 identique (graine inopérante) ; **vraie graine** (init aléatoire 0/1/2) :
  **3/3 sur le corpus de référence** ; **latence** : flux ×51,2 mais temps ×1,045 seulement en CPU (flux
  non corrélé au temps) ; **calibration** : clipping MSE gagne EN (31,82) mais dégrade FR, asymétrique
  gagne FR mais perd EN ; **alpha fixe** 0,80–1,00 : aucun ne gagne les deux (α=0,95 EN 32,05/FR 4,015). Restent : calibration/QAT, seuil relatif du CLI corrigé le 18/12 et
  transposition au 30B. Mesures :
  [`routage`](../../reports/rapport-a6.2-routage-appris.md) · [`quant`](../../reports/rapport-a6.2-flux-quant.md) · [`int6/int4`](../../reports/rapport-a6.2-flux-int6.md).
- **A3.4 — Colab bloqué** par l'absence de compte/runtime ; **A8.3** reste opt-in (défaut non
  tranché : [`A8.3`](../../reports/rapport-a83-defaut.md)).
- **Capacité au-delà de la RAM / encodeurs / apprentissage embarqué** : les manques historiques
  M4/M6 et M7 ne sont pas rouverts par une mesure nouvelle ; voir les fiches M4 dans
  [`lecture-rapide.md`](../theorie/lecture-rapide.md) et les fiches A/R du backlog.

## 2. Natif (N)

- **N1 neural sous le seuil.** Naturel 10× : 40k **14/61 (22,95 %)** F1 0,4909, littérature 42/300 ; 40k 3 graines 14,33 ± 1,53 (13–16), F1 0,4935, littérature 43,67, externe 35,67 ± 3,51 ; 48k 3 graines 12,67 ± 2,08, F1 0,4903, littérature 45,00, externe 31,00 ± 5,29 ; 24k **13/61** ; 32k F1 0,505,
  littérature 10,67 %, externe 6,6 %) ; critère 50 % / F1 0,5 non atteint ; **N1 classique reste
  défaut** ; décodages par rôles, sous-chaînes et beam l4 **négatifs** (8/61 F1 0,3730 / 0,3718 / 0,3733 vs standard 9/61 F1 0,4308) ([naturel](../../reports/rapport-n1-neural-naturel-10x.md) · [rôles](../../reports/rapport-n1-decodage-roles.md) · [sous-chaînes](../../reports/rapport-n1-decodage-souschaines.md) · [beam](../../reports/rapport-n1-decodage-beam.md)).
- **N2 — porte propre à 2,6835** (manque 0,1835), **palier 1 v4 non validé**, **corpus propre large 29,06 Mo** (0 contamination), **run 8k négatif** (val 3,0255, test≤val, ~1,1 époque) ; **5 graines** val 2,6864 ± 0,0039, test 2,7346 ± 0,0092, 0/5 < 2,5 ; **3mo négatif 3,5783** (sur-apprentissage) (aucun candidat ne
  passe A, B échoue ; 34 M RoPE rechargé en confirmation : refusé R2 0,0920, verdict inchangé) ([repin](../../reports/rapport-porte-n2-repin.md) ·
  [v4](../../reports/palier1-critere-v4.md)).
- **N4** : split par donnée à 8 règles couvertes **73/80 exact (91,25 %)** (N4.11 ; robuste :
  34 M 66/80, 1 200 pas 70/80, N4.12 ; 5 seeds moyenne **75,00/80 ± 2,55**, N4.15) ; mais **règle inédite zéro-shot 0/20 / 0/98** (N4.10) et
  N4.13 a corrigé 5/7 échecs accentués (reste 2 sur `île`) ; N4.16 (sélection avec `î`) 76/80, N4.17 multi-seed 72,20 ± 6,98 et N4.18 variante 1354 72/80 (négatifs) ; **N4.6** 0/4 tenus hors échantillon.
- **N6.6f** : preuve Python+Rust 42/42 faite ; v14 **non intégré** — pièces 1–4 mesurées
  (checkpoint MLP torch sérialisé/rejoué, sous le lexique 0,0209 vs 0,0262 ; adaptateur fins-de-mots
  150 vs 146 tokens, 4 en trop, 1,351 % ; calibration couverture 0,8053, inconnu 0,1947 ;
  proxy 3 articles/53 paires, corr. centrée 0,0745, MRR 0,1262) ; restent rôles/tokenisation, kind `v14`, golden/parité et
  intégration ; **N6.7 clos** : OCR FR 0,477, pont sur 75 textes bruts 0,4753 vs 0,1520, campagne brute 75/76 stockée ; refus `OCR_VIDE` `4167db004ad76d13` diagnostiqué PDF vectoriel sans texte (3 689 p., 27×27 pt, 0 police/texte) et classé non textuel. **N6.3** signature V14 multilingue à faire.
- **N5 gelé** (échelle 50–100 M) jusqu'au verdict de R11 ; négatif de mémoire à 8 pas acquis.

## 3. Intelligence et lecteur (B, R)

- **B1.5 bloquée** : aucun corpus parallèle humain d'articles FR/EN.
- **B10.3 bloqué** : le décodeur est sous le plancher chrF (12,7 / 5,3 contre 39,6) ; l'objectif
  mot lève le décodeur (32,5 ; JW 26,7) mais le `z` ne porte que 1,5–2,6 points — verrou =
  l'encodeur.
- **B13** : 183/183 portes internes, mais **gold de pensée T15** absent (décision humaine) et
  T132/T133 2/5 ; **B12.10** négatif (M4 seul = 0).
- **R1/R2/R3/R5** : R1.1/R1.2 attendent un contexte natif qui tienne (R1.2-1024 = 2,6256, point
  isolé) ; R3 restitution attend N4 ; R5 attend R3 et B10.3. **R0.4/R0.5** sont des négatifs clos.
- **R4.4** : mesuré sur scans simulés, **10 pages scannées réelles avec vérité humaine** manquent.
- **Décisions humaines ouvertes (17/12)** : J4 41/46 désaccords à arbitrer ; Panini 26 signatures
  B1 (0/26) et 21 signatures langue (0/21) ; R4.4 30 pages/10 prêtes à transcrire
  ([dossier](../../reports/dossier-decisions-2026-12-17.md)).

## 4. Données et ressources (D, coût)

- **D** : Dracula FR bloquée (aucune source libre) ; diff Panini à valider/commiter par son
  propriétaire ; Les Misérables et Vingt mille lieues restent à intégrer.
- **Coût** : session en pause faute de machine **Windows** (test, ufw, BYOK 4.1, session longue,
  routeur, préemption).

## 5. Ce qui n'est pas un manque

- Les blocs mesurés qui **tiennent** (R0.1–R0.3, R0.6, R0.7, R4.1–R4.3, N6.1/N6.6f, I01–I13,
  B2–B9, B11, B12.10, A1–A8) ne sont pas des manques : leurs chiffres et limites sont dans
  [`reports/README.md`](../../reports/README.md) et [`en-cours.md`](en-cours.md).
- Les **portes** : 113 scripts sur disque ; les rouges tolérées et le registre sont dans
  [`references-non-regression.md`](references-non-regression.md).
