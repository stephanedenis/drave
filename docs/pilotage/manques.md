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
- **A6.2 — coût ÷10 non atteint, run 30B non relancé.** Le flux est mesuré (16,6 Mo = 3,12 %,
  experts 1,097 Go/jeton en RAM, HC 838,86 Mo/passe de 128) et le routage appris donne **÷2 vs
  top-2 / ÷8 vs dense** (PPL 32,30 vs 35,99) ; la porte « qualité égale, coût ÷10 » reste ouverte.
  Mesure : [`a6.2-routage-appris`](../../reports/rapport-a6.2-routage-appris.md).
- **A3.4 — Colab bloqué** par l'absence de compte/runtime ; **A8.3** reste opt-in (défaut non
  tranché : [`A8.3`](../../reports/rapport-a83-defaut.md)).
- **Capacité au-delà de la RAM / encodeurs / apprentissage embarqué** : les manques historiques
  M4/M6 et M7 ne sont pas rouverts par une mesure nouvelle ; voir les fiches M4 dans
  [`lecture-rapide.md`](../theorie/lecture-rapide.md) et les fiches A/R du backlog.

## 2. Natif (N)

- **N1 neural sous le seuil.** Naturel 10× : **13/61 (21,31 %), F1 0,474** (32k : F1 0,505,
  littérature 10,67 %, externe 6,6 %) ; critère 50 % / F1 0,5 non atteint ; **N1 classique reste
  défaut** ([fiche](../../reports/rapport-n1-neural-naturel-10x.md)).
- **N2 — porte propre à 2,6835** (manque 0,1835) et **palier 1 v4 non validé** (aucun candidat ne
  passe A, B échoue ; 34 M RoPE à recharger) ([repin](../../reports/rapport-porte-n2-repin.md) ·
  [v4](../../reports/palier1-critere-v4.md)).
- **N4.9/N4.10** : inédites 9/20 exact (0/10 crochets), analogie casse 0/20 ; **N4.6** 0/4 tenus
  hors échantillon.
- **N6.6f** : preuve Python+Rust 42/42 faite, mais **v14 seulement audité** (chef sous le lexique,
  checkpoint/adaptateur/calibration manquants) ; **N6.7** OCR FR 0,477 mesuré, **texte brut de la
  campagne non conservé** ; **N6.3** signature V14 multilingue à faire.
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
