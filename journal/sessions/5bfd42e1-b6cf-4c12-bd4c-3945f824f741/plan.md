# Plan de session — travaux non-FPGA (N6.6f, puis la nuit N2/N4)

> **Mandat demandé par l'humain le 2026-12-14** : « avance sur les travaux ne nécessitant pas de FPGA ».
> On prend la file non bloquée hors matériel : **N6.6f** (le moteur DRVM exécute les blocs
> `identite`/`flou`), puis on prépare la nuit (N2/N4) sans toucher A5.4.

- **Session** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741`
- **Rôle** : **N6.6f + nuit non-FPGA** — l'exécution des blocs RSN par le moteur, puis la file N non matérielle.
- **Périmètre** : `tools/rsn_blocs.py`, `tools/drvm_infere.py`, `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`, `reports/rapport-rsn-blocs.md`, `reports/rsn-blocs.json`, `reports/README.md`, `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`.
- **Fichiers réservés** : les mêmes ; aucun autre écrivain.
- **Heartbeat** : 2026-12-17 16:44 EST
- **Prochaine action** : clôturée le 2026-12-18 — aucune ; limites et suite dans [`cloture.md`](cloture.md).
- **État** : terminé

- **Fait — N6.6f** (`4b6242b09`) : le moteur exécute les blocs `identite`/`flou` ; document RSN valide, identique au codec (`4cfe5c19…`), **11/11** contrôles, `RSN_BLOC`/`RSN_HASH` (code 3), porte `porte-rsn` **8 cas**.
- **Fait — critère palier 1 v2** (`ae2998116`, robustesse `a644bc0ca`) : pré-enregistré (`3dd10e161`) ; q28 142 M **refusé d'une règle** (boucle 8 o) à la graine 1 234 ; **2/3 graines** en robustesse ; 73 M de deux (**1/3** graines) ; 34 M de trois ; contrôles refusés.
- **Fait — N4.9** (`f562e40ca`, correction `faa5df791`) : consignes courtes **35/40** mots tenus au 142 M (préfixe), **27–31/40** au 34 M pré-entraîné (base 0/40) ; **exact 0/40** (arrêt non appris) ; N4.8 (0/40) init absente.
- **En cours — nuit N2** : `work/n2-clean-nuit/` — GPU1 : 73 M (init palier 1), 73 M aléatoire, 34 M lr 1e-4 ; GPU0 : 142 M (init q28) après critère et N4 ; mesures `porte-n2.sh --mode mesure` + courbes.
- **Fait — N2 porte propre** (`N2` résultat) : 142 M q28 **2,6835** val / 2,7368 test (référence 2,7856 ; −0,1021 ; reste 0,1835) ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M init palier 1 2,9303 ; déterministe, permutation sensible (`reports/rapport-n2-porte-propre-142m.md`).

## Plan de la journée du mardi 2026-12-15 — plus gros chantiers hors FPGA

**Objectif de la journée.** Faire baisser la porte propre N2 (ou nommer le levier restant),
apprendre l'**arrêt** à N4.9, fermer N6.6f côté **manifeste/Rust**, pré-enregistrer le critère
palier 1 **v3** ; en second rideau A8.3c/d (lot) et D (4 traductions). Ne pas toucher A5.4/FPGA.

**Constat au soir du 14/12.** N2 porte propre **2,6835** (142 M q28 ; reste **0,1835**) ; contrôles
142 M aléatoire et lr non faits. N4.9 **35/40** mots tenus (préfixe), **exact 0/40** (pas de jeton
de fin). Critère palier 1 v2 : q28 **2/3 graines**, 73 M 1/3. N6.6f : blocs exécutés par le moteur
**numpy**, pas encore le manifeste `rsn` ni le moteur **Rust**. Gates ciblées vertes ; passe
complète à refaire.

### Priorités

| # | chantier | action du jour | livrable | contrôle |
|---|---|---|---|---|
| **P0** | **N2 — porte propre** | GPU : `142m_random` (même recette, init aléatoire) et `142m_lr2` (lr 2e-4, init q28) ; si ≤ 2,65 : 12 k pas ; sinon nommer le levier « corpus plus large » | `reports/rapport-n2-142m-controles.md` + JSON ; décision sur le checkpoint épinglé dans `porte-n2.sh` (2,7856 reste la référence de non-régression ou on ré-épingle 2,6835) | déterministe, permutation > 100, test > val ; contrôle 142 M aléatoire sépare taille et prior |
| **P0** | **N4.9 — arrêt** | `tools/sft_natif.py --terminateur` (newline/EOS) ; réentraîner q28 et 34 M pré-entraîné (800 pas, lot 4, lr 1e-4) ; évaluer **exact** sur 40 tenus + 40 vus ; puis une consigne **inédite** | fiche + JSON ; `N4` backlog mis à jour | base 0/40, 0 overlap, rejeu identique ; si exact reste 0, négatif nommé |
| **P1** | **Palier 1 — critère v3** | **pré-enregistrer** avant mesure : 5 prompts, 3 graines (passe si ≥ 2/3 graines), boucle cycle ≥ 12 o ou segment ≥ 16 o ×≥ 3, trigrammes ≤ 3, V14 ≥ 0,50, ciment ≥ 0,40 ; mesurer q28/73 M/34 M + contrôles | § 6 ter dans `natif-plan.md` + fiche/JSON | aléatoire et unigramme refusés ; v2 conservé dans l'historique |
| **P1** | **N6.6f suite — manifeste + Rust** | section `rsn` du manifeste DRVM (lecture/validation fermée Python **et** Rust : schema, version, ports, blocs) ; faire exécuter `identite`/`flou` par le moteur Rust ; étendre `porte-rsn` aux deux moteurs | fiche + JSON + `porte-rsn` | clé ou kind inconnu → refus nommé (code 3), pas d'ignorance ; JSON canonique identique au codec ; `drvm*`/`n3*` vertes |
| **P2** | **A8.3c/d — non-équivalence du lot** | isoler le mécanisme du lot (A8.3c : 1,90 % seul) : lot 1/2/4 × chemin lot/dense sur les modèles épinglés ; réduire ou expliquer par chemin | fiche + JSON ; `A8.3-defaut.md` à jour ; porte si corrigé | références A8.0 inchangées dans leur tolérance |
| **P2** | **D — 4 traductions** | retrouver Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE (bases Panini, Projekt Gutenberg-DE, fr.wikisource) ; langue/UTF-8/sha/ratio | `rapport-livres-traductions.md` + JSON | 0 texte faux, langue détectée, ratio expliqué ; si 503, nommer et prendre la ligne suivante |
| **P2** | **S / L / B13** | S : alignement rétro-traduction (sous-module propre) ; L/B13 : vérifier les lignes périmées (`pragmatique`, `r353` mesurés le 04/11) et préparer les **décisions humaines** (J4, gold de pensée, Panini 26 signatures) | notes/état | aucune décision humaine prise à la place de l'humain |
| **P1** | **Portes + clôture** | passe complète `tools/toutes-les-portes.sh` (≈ 5 h) après les runs GPU ; corriger toute rouge hors tolérées ; `references-non-regression.md` | registre + état | `awk '$1 ~ /^porte-/ && $2'` ; revue doc, en-cours, backlog, sessions verts |

### Fenêtres (règle 12)

- **08:00–11:30 (pleine, local)** — GPU0 : N4.9 arrêt (≈ 2 min) puis `142m_random` (≈ 1,5 h) ;
  GPU1 : critère v3 (≈ 1–2 min) puis `142m_lr2` (≈ 1,5 h) ; CPU : D traductions, préparation
  N6.6f. L'agent lance, vérifie, note — pas d'exploration.
- **11:30–19:30 (remisée, API)** — dépouillement et fiches des runs du matin ; sous-agent
  **N6.6f suite** (manifeste + Rust) ; sous-agent **A8.3 lot** ; mises à jour état/roadmap ;
  préparation des scripts de la nuit 15→16 (12 k pas N2, 5 prompts palier 1, consignes inédites).
- **19:30–11:30 (pleine, local)** — runs préparés (12 k pas N2 si décidé, N4 consignes inédites,
  **passe complète des portes**) ; agent au minimum.
- **Clôture** — chaque résultat porte chiffre, mesure, contrôle négatif, fiche, JSON, ligne
  d'état, commit et push ; `en-cours` ≤ 2 000 mots ; préparer la reprise.

### Décisions humaines en attente (non bloquantes)

J4 (adjudication des rôles), Panini (26 signatures V14), gold de pensée B13 (définir l'objet),
R4.4 (vérité humaine des scans), ré-épinglage éventuel de `porte-n2.sh` sur 2,6835.
- **15/12 — N2 contrôles** : 142 M aléatoire **2,9612**, 142 M lr 2e-4 **2,8170** ; le 142 M q28 lr 1e-4 **2,6835** reste le meilleur (reste 0,1835) — le **prior q28 + lr 1e-4** porte le gain, pas la taille seule (`reports/rapport-n2-porte-propre-142m.md`).
- **15/12 — N4.9 arrêt** : terminateur `\n` → **exact 35/40** au 142 M q28 (0/40 sans), **28/40** au 34 M, 40/40 vus, rejeu identique ; **règles inédites 0/20** (`reports/rapport-n4-9-terminateur.md`).
- **15/12 — critère palier 1 v3** : pré-enregistré (`61b8a2c44`) ; **q28 PASSE 2/3 graines** (1234, 7 ; 42 : 1 boucle), 73 M/34 M refusés 0/3, contrôles refusés (`reports/rapport-palier1-critere-v3.md`).
- **15/12 — sous-agents lancés** : N6.6f manifeste/Rust, A8.3 lot, D 4 traductions (remisée).
- **15/12 — N6.6f suite** : section `rsn` manifeste lue/validée Python+Rust ; Rust `--rsn-entree` = Python octet pour octet (3 articles, 16/16) ; `porte-rsn` 11 cas ; `cargo test` 167 verts (`reports/rapport-rsn-manifeste-rust.md`).
- **15/12 — A8.3e** : lot aligné sur le jeton (deux causes : `dot8`/`dot8_avx`, parenthèse f32 `Propre`) ; lots 1/2/4/8 = 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % ; `porte-flux` unifié (`reports/rapport-a83e-lot.md`).
- **15/12 — D** : 3/4 traductions restantes vérifiées (Métamorphose DE, Orgueil DE, Frankenstein DE) ; Dracula FR bloquée ; candidates sous `work/` (`reports/rapport-livres-traductions-restantes.md`).
- **15/12 — N4.10** : split par règle, 2 règles vues 20/20 et 98/98, règles tenues 0/20 et 0/98 zéro-shot (`reports/rapport-n4-10-split-regles.md`).
- **15/12 — passe complète** : **98 portes, 95 vertes, 3 rouges** — `indice` (850 s) et `melange` (103 s) tolérées ; `porte-tableaux` rouge de circonstance (tableau D à 7 séparateurs) corrigé et rejoué vert. `cargo test --release` 167 verts (`work/portes/jour-1215/registre.txt`).
- **15/12 — modèle natif 3 niveaux** : N1 surface 5/5 + miroir canonique 5/5 & 20/20 + variantes 11/11 ; N2 RSN 5/5 adaptateurs + noyau 18/18 + flou 0,40/0,55 + 15/15 falsificateurs ; N3 pensée 12/12 sans surface, permutation 1/12, sans prédicats 7/12 ; porte `porte-trois-niveaux` (99ᵉ) verte ; 16/16 critères (`reports/rapport-modele-natif-3-niveaux.md`).
- **15/12 — N1 surface réelle** : 64 phrases, déterminisme 64/64, décodeur 61/64, miroir 28/64 (négatif), invariance 5/11, rôles permutés 0/61, fuite langue 100 %/texte 64/64 (`reports/rapport-n1-surface.md`).
- **15/12 — modèle 3 niveaux, extension** : questions naturelles surface→requête RSN 24/24, variantes 72/72, refus 6/6 ; bout en bout N1→N2→N3 24/24 ; gold 10 phrases/24 requêtes/24 questions ; N1 réel neutre 61/64 ; banc 21/21 critères, porte verte.
- **15/12 — passe complète soir** : **99 portes, 96 vertes, 3 rouges** — `indice` (856 s) et `melange` (106 s) tolérées ; `porte-lecteur` rouge de circonstance (ligne N de roadmap trop longue) corrigée et rejouée verte ; `porte-trois-niveaux` (99ᵉ) verte dans la passe.
- **15/12 — validation hors gold** : 10 phrases / 20 questions / 3 requêtes chaînées nouvelles → 20/20 + 3/3 (`tools/tests/test_modele_natif_3_niveaux_holdout.py`, dans la porte).
- **15/12 — multi-saut N3** : chaîne toit→maison→colline, 4 requêtes profondeur 2/3/5 (3 réponses + 1 refus), degré min ; banc 22/22 critères, porte verte.
- **15/12 — archive à froid** : sans le sous-module `tools/structures`, le bloc de langue rend des rôles génériques (groupe nominal/prédicat) et le banc échoue — prérequis documenté (guide + fiche), erreur claire dans `composer_flou`.
- **15/12 — manifeste déclaratif** : `--manifeste` (N1 surface → N2 RSN → N3 pensée, invariants, prérequis, limites), vérifié par la porte ; sous-ensemble RSN/N3 final 23/23 vertes.

## Campagne de nuit 15→16/12 (jusqu'à 8 h) — N1 neural q28

- **But** : brancher le natif neural q28 dans N1 (surface → RSN1 compact) et mesurer la
  généralisation (aléatoire, lexical, gabarit tenu, grand corpus), puis N3 neural (QA).
- **Préparé** : `tools/n1_neural_rsn.py` (format compact, corpus, SFT, éval exacte/lexicale/
  gabarit/bout-en-bout/QA), test `test_n1_neural_rsn.py` ; corpus `work/n1-neural/corpus`
  (3 200 train, 400/400/400 test) et `corpus_grand` (9 639 train, 1 000/1 392 test) ;
  QA `qa_small`/`qa_grand` (référence classique N3 : 400/400 et 1 000/1 392).
- **Scripts de nuit** : `work/n1-neural/chaine-nuit.sh` (2 GPU : q28 lr 1e-4/2e-4 4k/8k/16k,
  34 M, sans-est, grand corpus) puis `chaine-qa.sh` (q28 QA 4k/8k, 34 M QA) ; synthèse
  `work/n1-neural/synthese.py`.
- **Étapes** : 19 h 30 lancement GPU ; contrôle des logs ; résultats → fiche/JSON/état/commit ;
  validation ciblée ; passe complète si le temps le permet avant 8 h.

## N1 neural q28 — résultat (nuit 15→16/12)

- **q28** SFT surface → `RSN1` : **100 % (1000/1000)** aléatoire, **99,28 % (1382/1392)** lexical (lr 5e-5 16k ; graine 2 : 400/400, 397/400) ; lr 1e-4 8k **992/1000** / **1342/1392** ; gabarit tenu **83,5 %** ; 5ᵉ gabarit **99,4 %** ; bout en bout N1 neural→N2/N3 **400/400** ; base sans SFT **0/50** ; hors gabarits **2/61** ; corpus riche (adjectifs, passé, relatives, pluriel, négation, adverbes) : 99,17 % en gabarit, **1–3/61** hors gabarits (parse 88–95 %). **N3 neural direct ~15 %** vs N3 symbolique 100 % → garder N2/N3 symboliques.
- Fiche `reports/rapport-n1-neural.md`, JSON `reports/n1-neural.json` ; docs/état/roadmap/plan natif/guide mis à jour ; test 3/3 dans `porte-trois-niveaux`.
- **16/12 02 h 27 — passe complète** : **99 portes, 96 vertes, 3 rouges** (`indice` 851 s, `melange` 104 s tolérées ; `porte-tableaux` date corrigée au 16/12 et rejouée verte) ; porte 99 verte (test N1 neural 4/4).

## N1 neural naturel — résultat (16/12)

- **Critère non atteint** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99,6 % ; gabarits préservés 96,5/98,5 % seulement avec mélange synthétique (sans mélange : oubli 10–13,5 %) ; données 4× améliorent F1 (.172→.295) mais loin du seuil 50 % / F1 0,5. **Décision : N1 classique reste défaut ; pas d'intégration.**
- Fiche `reports/rapport-n1-neural-naturel.md`, JSON `reports/n1-neural-naturel.json` ; outil `tools/n1_neural_rsn.py` (`corpus-naturel`, `corpus-reel`), test 6/6.
- **16/12 — sous-ensemble `rsn n3`** : **23/23 vertes** après le N1 neural naturel ; `porte-trois-niveaux` verte (test N1 neural 6/6), docs/état/tableaux/sessions verts.
- **16/12 — variantes finales naturelles** : init gabarits + mélange = **9/61 exact (14,75 %)**, F1 0,431, gabarits **97,5/97,5 %** ; lr 1e-4 base mix : F1 0,4375, exact 9,84 %, gabarits 94,5/94,5 % ; littérature max F1 0,295/0,252 ; **critère 50 %/0,5 toujours non atteint, N1 classique reste défaut**.

## Journée du 2026-12-17 — autonomie jusqu'à 17 h (résultats)

- **N1 neural naturel 10×** (45 000 paires multi-sources, 500 externes, mix 44k) : base 16k **12/61 (19,67 %)**, F1 0,474, gabarits 98/97 % ; continue 24k **13/61 (21,31 %)**, F1 0,474, littérature F1 0,323, externe F1 0,294, gabarits 96/97 % ; critère 50 %/F1 0,5 non atteint ; N1 classique reste défaut ; variante normalisée en cours.
- **N1 surface neutre** : fuite langue/span/surface 2 438 → 0, prédications 171/171, miroir sémantique 28/64 inchangé, annotation assistée 64/64 non sémantique. **Adaptateur N1Neural** 8/8, défaut inchangé, repli. **Décodage contraint/beam** 8/61 vs 9/61 (négatif).
- **N4.9 analogues** : inédites 10/20 préfixe, 9/20 exact (0/10 crochets + 9/10 trois_fois) ; tenues 15/20 ; 34 M 9/20/3 ; N4.10 analogie casse 0/20.
- **N2** : porte re-pinnée 142m_rope_8k 2,6835/2,7368 (manque 0,1835 ; archive 2,7856) ; critère palier 1 v4 : aucun candidat ne passe A, B échoue → non validé.
- **N6.6f preuve** : Python+Rust 42/42 verdict+code+preuve+trace, 36/36 altérées, 6/6 refus typés, 3/3 DUDH identiques, porte-rsn 12 cas, cargo 174 ; v14 audit non intégré.
- **N6.7 OCR FR** : 186 docs/76 uniques, 0,4770 vs 0,1529 p 0,0001 ; bruts 0,5481 vs 0,1649 ; anglais 0,511 ; texte brut manquant.
- **N2 plongement** : cosinus natif faible ; sonde ridge texte→RSN 0,738/0,825 (TF-IDF 0,984/0,992), question→fait 0,571/0,724 (domaine synthétique) ; contrôles au hasard ; pas d'intégration.
- **D / décisions / docs** : 3 DE intégrées dans Panini (Panini non committé, Dracula FR bloquée) ; dossier J4/B13/Panini/R4.4/D/Windows ; inventaire Panini 26 signatures/21 langues ; paquet R4.4 30 pages/10 ; budgets docs (reports/README 2 776, T0 3 959).

## Passe complète du 17/12

- **Passe 11 h 36 → 13 h 36** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et `melange` (105 s) tolérées ; `porte-sessions` rouge de circonstance (plan `e860c41f` clôturée dont la ligne État était du texte libre), corrigée (`État : terminé`, bilan renommé) et rejouée verte ; `porte-trois-niveaux` verte (nouveaux tests N1), `porte-rsn` 12 cas, `porte-n2` 2,6835, `cargo test --release` 174 verts. Journal `work/portes/jour-1217/registre.txt`.
- **Suite normalisée 16k** lancée à 13 h 37 (continuation 8k→16k) après la passe.

## Clôture 17/12 — résultats finaux

- **N1 naturel 10×** : meilleur continue 24k **13/61 (21,31 %), F1 0,474** ; littérature 1 000 **62/1000 (6,2 %), F1 0,307** ; externe 500 F1 0,294 ; gabarits 96–98 % ; **critère 50 %/F1 0,5 non atteint**, N1 classique reste défaut. **Normalisation** : 8k→16k réel 4→9/61, F1 0,375→0,425 ; test F1 0,187→0,266 ; externe F1 0,138→0,244 ; apprenable mais sous le brut, non retenue. **Adaptateur** sur meilleur checkpoint : 61/61 neural, 0 repli, 13/61 exact, F1 0,4742 ; naturel 30/30, F1 0,347 ; défaut inchangé.
- **Synthèse** : `reports/rapport-journee-17-12-autonomie.md` + JSON ; commits `aed66be91`, `19fd1278c` puis celui-ci ; passe 112 portes 109 vertes / 2 tolérées / sessions corrigée-rejouée verte ; tous tests/portes documentés.

## Dernier résultat 17/12 — variante 32k

- **q28_nat10_continue_mix_32000** (24k → 32k, lr 2e-5, 8k pas) : réel 61 **11/61 exact (18,03 %), F1 0,5046** ; littérature 300 **32/300 (10,67 %), F1 0,3796** ; externe 500 **33/500 (6,6 %), F1 0,3544** ; gabarits 99,0/96,5 % (F1 0,9973/0,9790). **Le F1 réel franchit 0,5** mais l'exact réel baisse (13→11/61) et reste loin du seuil 50 % : **critère global non atteint**, N1 classique reste défaut ; 24k garde le meilleur exact réel. Fiche/JSON `rapport-n1-neural-naturel-10x.md` mises à jour ; 1 126 fiches / 1 603 JSON ; T0 3 999.

## Clôture de la session — 2026-12-18 09 h 15 HAE

- **Demande humaine** : « est-on prêt à clore cette session ? » ; arbre propre, `s/v7` synchronisée avec `origin/s/v7` avant le commit de clôture.
- **Bilan** : voir [`cloture.md`](cloture.md) et [`reports/rapport-journee-17-12-autonomie.md`](../../../reports/rapport-journee-17-12-autonomie.md) ; commits `aed66be91`, `19fd1278c`, `6e5eb9c90`, `5c76a7fe0` (32k dans `20f7a66e3`).
- **Vérifications** : état, revue, sessions, tableaux, document, journal, schémas, T0 4 000 verts ; sous-ensemble final `rsn n2 n3` 24/24.
