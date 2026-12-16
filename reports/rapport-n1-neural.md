# N1 neural — le natif q28 apprend surface → RSN (nuit 15→16/12)

**Ligne N** · **Verdict** : ✅ le natif **q28 142 M** apprend la **N1 surface → RSN** sur un corpus
synthétique de phrases simples : **100 % exact (1000/1000)** en aléatoire et **99,28 % exact
(1382/1392)** en lexical (mots jamais vus) à `lr=5e-5`, 16 000 pas (**2 graines** : 400/400 et 397/400 en lexical) ; en évaluation complète à
`lr=1e-4`, 8 000 pas : **99,2 % (992/1000)** en aléatoire et **96,4 % (1342/1392)** en lexical. En
bout en bout **N1 neural → N2 → N3**, **400/400 (100 %)** réponses exactes. En revanche, le
**N3 neural direct** (question → réponse) plafonne à **~15 %**, contre **100 %** pour le N3 symbolique :
le bon assemblage est **N1 neural + N2/N3 symbolique**.

## Dispositif

- **Corpus** (`tools/n1_neural_rsn.py`, reproductible par `corpus --seed`) : phrases générées par
  4 gabarits simples (`intr`, `intr_lieu`, `trans`, `est_lieu`) et un 5ᵉ (`trans_lieu`, 4 faits) pour
  l'extension, analysées par le bloc de langue classique (`N1Surface`) ; cible = RSN neutre triée,
  format d'une ligne `RSN1|role=forme>cible;...` ; refus des phrases hors rôles attendus, doublons,
  longueur > 220 octets.
  - **small** (seed 7) : 3 200 train, 400 val, 400 test_random, 400 test_lexical, 400 test_template
    (gabarit `est_lieu` tenu, entraînement `train_sans_est` 2 400), vocabulaire tenu : 19 sujets,
    4 verbes intr, 11 verbes trans, 12 objets, 6 lieux.
  - **grand** (seed 7, mêmes listes) : 9 639 train, 1 000 val, 1 000 test_random, 1 392 test_lexical,
    400 test_template, 7 868 train_sans_est.
  - **extra** (seed 11, 5 gabarits) : 3 360 train, 500 val, 500 test_random, 500 test_lexical,
    200 test_template (dont 800 `trans_lieu` en train).
- **Entraînement** : SFT de `drave-n0` (q28 142 M, init `work/nuit-26-11/q28.pt` ; ou 34 M,
  `work/n2ac/mix1024-60k.pt`), lot 4, maxlen 224, AdamW, 0,4–0,9 h par run sur 2× RTX 5000.
- **Évaluation** : génération greedy batchée (arrêt `\n`), parse `RSN1` ; **exact** = ensemble des
  faits `(role, forme, cible)` identique à la cible ; **parse** = sortie RSN1 valide ; **F1 des faits**.
  - **lexical** : un seul emplacement de la phrase vient du vocabulaire tenu (mot jamais vu).
  - **gabarit tenu** : `est_lieu` absent de l'entraînement (`train_sans_est`).
  - **bout en bout** : N1 neural → `N2RSN` → `N3Pensee`, question naturelle générée depuis les rôles
    gold ; le N3 symbolique reçoit **uniquement** la sortie du N1 neural.
  - **QA** : question naturelle → réponse (SFT q28/34 M, prompt `Q: question\nR:`).

## Résultats N1 (cible = sortie classique ; contrôle négatif de base : 0/50 exact, 0 parse)

| run | corpus | pas | lr | aléatoire | lexical | F1 faits |
|---|---:|---:|---:|---:|---:|---:|
| q28 | small | 4 000 | 1e-4 | 194/200 · 97,0 % | 191/200 · 95,5 % | 0,9946 / 0,9872 |
| q28 | small | 8 000 | 1e-4 | 397/400 · 99,25 % (full) | 370/400 · 92,5 % (full) | 0,9964 / 0,9655 |
| q28 | small | 4 000 | 2e-4 | 192/200 · 96,0 % | 175/200 · 87,5 % | 0,9817 / 0,9412 |
| 34 M | small | 4 000 | 1e-4 | 393/400 · 98,25 % (full) | 383/400 · 95,75 % (full) | 0,9927 / 0,9822 |
| q28 | grand | 8 000 | 1e-4 | **992/1000 · 99,2 %** (full) | **1342/1392 · 96,4 %** (full) | 0,9962 / 0,9845 |
| q28 seed 2 | grand | 8 000 | 1e-4 | 400/400 · 100 % | 388/400 · 97,0 % | 1,0 / 0,9869 |
| q28 | grand | 16 000 | 1e-4 | 399/400 · 99,75 % | 378/400 · 94,5 % | 0,9991 / 0,9686 |
| q28 seed 2 | grand | 16 000 | 1e-4 | 399/400 · 99,75 % | 378/400 · 94,5 % | 0,9991 / 0,9686 |
| q28 seed 3 | grand | 32 000 | 1e-4 | 994/1000 · 99,4 % | 884/1000 · 88,4 % (limite 1000) | 0,9978 / 0,9451 |
| q28 | grand | 8 000 | 2e-4 | 389/400 · 97,25 % | 325/400 · 81,25 % | 0,9891 / 0,9082 |
| **q28** | **grand** | **16 000** | **5e-5** | **1000/1000 · 100 %** (full) | **1382/1392 · 99,28 %** (full) | **1,0 / 0,9975** |
| q28 seed 2 | grand | 16 000 | 5e-5 | 400/400 · 100 % | 397/400 · 99,25 % | 1,0 / 0,9974 |
| 34 M | grand | 4 000 | 1e-4 | 987/1000 · 98,7 % (full) | 1291/1392 · 92,74 % (full) | 0,9953 / 0,9705 |
| q28 | extra (5 gabarits) | 4 000 | 1e-4 | 496/500 · 99,2 % | 324/500 · 64,8 % | 0,9973 / 0,9013 |
| q28 | extra (5 gabarits) | 8 000 | 1e-4 | 497/500 · 99,4 % | 351/500 · 70,2 % | 0,9973 / 0,8757 |
| 34 M | extra (5 gabarits) | 4 000 | 1e-4 | 483/500 · 96,6 % | 396/500 · 79,2 % | 0,9880 / 0,9066 |

- **Gabarit tenu** (`train_sans_est`, test `est_lieu` jamais vu, q28 4 000, small) : **167/200 · 83,5 %**
  exact, parse 100 %, F1 0,915 ; les erreurs sont des cibles classiques irrégulières (`La fée est au
  marché.` → agent cible `au`) que le modèle « corrige » en `est`, et des variantes d'article
  (`l'étudiante` → `le étudiante`).
- **5ᵉ gabarit** `trans_lieu` (agent + patient + lieu + prédicat) : 97–98/100 en aléatoire ;
  **bout en bout 250/250 (100 %)** ; le lexical du split extra (seed 11) reste bas (64,8–79,2 %) :
  la généralisation lexicale dépend du split.
- **Contrôles négatifs** : q28 et 34 M **sans SFT** : 0/50 exact, 0 parse ; `lr=2e-4` et 32 000 pas
  dégradent le lexical (81,25 % et 88,4 %) ; le lexical complet (1392) est à 99,28 % (pas 100 %).

## Bout en bout N1 neural → N2 → N3

| modèle | test | N1 exact | réponse N3 exacte | référence classique |
|---|---|---:|---:|---:|
| q28 small 4 000 | random 200 | 97,0 % | **100 %** | 100 % |
| q28 small 8 000 | random 400 | 99,25 % | **99,25 %** | 100 % |
| q28 small 8 000 | lexical 400 | 92,5 % | **95,75 %** | 100 % |
| q28 grand 8 000 | random 400 | 100 % | **100 %** | 100 % |
| **q28 grand lr 5e-5 16 000** | **random 400** | **100 %** | **100 %** | 100 % |

Le N3 symbolique n'utilise que les faits produits par le N1 neural (contexte neutre) et conserve la
bonne réponse même quand le N1 a une faute mineure (ex. 95,75 % de réponses pour 92,5 % de N1 exact).

## N3 neural direct (question → réponse) : le négatif utile

| modèle | test | exact |
|---|---|---:|
| q28 small 4 000 | random 400 | 14,0 % (56/400) |
| q28 small 4 000 | lexical 400 | 13,5 % |
| q28 grand 8 000 | random 1 000 | 14,6 % (146/1000) |
| q28 grand 8 000 | lexical 1 392 | 16,45 % (229/1392) |
| 34 M grand 4 000 | random 1 000 | 14,8 % |
| q28/34 M sans SFT | random 100 | 0 % |
| **N3 symbolique (référence)** | tous les jeux QA | **100 %** (400/400, 1000/1000, 1392/1392) |

Le modèle apprend le format de la question et le type de réponse, mais pas la composition
(agent/lieu/verbe) : les erreurs sont des confusions sémantiques (`le professeur` au lieu de
`le plombier`). Conclusion mesurée : **garder N2/N3 symboliques** et brancher le neural en N1.

## Hors gabarits : les 61 phrases réelles (négatif nommé)

Le meilleur modèle (q28 lr 5e-5 16k) est évalué sur les **61 phrases réelles** encodables par le
N1 classique (`gold-analyseur` + 5 phrases EN, cible = sortie classique) : **2/61 exact (3,28 %)**,
**52/61 sorties parsables (85,25 %)**, **F1 des faits 0,075**. Les sorties sont souvent dégénérées
(`aaaaaaaa…`) ou confondent les rôles : le modèle a appris la **grammaire des 4–5 gabarits**, pas la
langue générale. C'est la limite principale et la prochaine étape (corpus naturel riche).

## Corpus riche (adjectifs, passé composé, relatives, pluriel, négation, adverbes)

Corpus `rich` (seed 7, generator `corpus-riche`) : 3 692 train, 480 val, 480 test_random
(gabarits de base + `adj_trans/intr/lieu`, `passe_trans`, `rel_lieu`, `plural_intr`,
`neg_intr`, `adv_intr` ; cibles classiques, y compris leurs irrégularités).

| run | aléatoire (rich) | réel 61 exact | réel parse | réel F1 |
|---|---:|---:|---:|---:|
| q28 8 000 × lr 1e-4 | 454/480 · 94,58 % | 1/61 · 1,64 % | 88,52 % | 0,0862 |
| q28 16 000 × lr 5e-5 | 476/480 · **99,17 %** | 2/61 · 3,28 % | 90,16 % | 0,0940 |
| 34 M 4 000 × lr 1e-4 | 425/480 · 88,54 % | **3/61 · 4,92 %** | 95,08 % | 0,0958 |

La richesse des gabarits améliore le **parse** (85 → 88–95 %) et le F1 (0,075 → 0,086–0,096)
sur les phrases réelles, mais l'**exact reste 1–3/61** : le corpus synthétique ne remplace pas
un corpus naturel. Bout en bout rich (q28 16k, 200 phrases) : N1 199/200 (99,5 %), réponse
174/200 (87 %) = référence classique 174/200 (87 %, les gabarits de question N1 ne couvrent pas
les prédicats riches) : aucune perte due au neural.

**Suite naturelle (16/12)** : [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) — F1 0,295 littérature / 0,395 réel61, exact 5,2–9,8 %, critère non atteint, N1 classique reste le défaut.

## Fichiers et reproduction

- Code : [`../tools/n1_neural_rsn.py`](../tools/n1_neural_rsn.py) (corpus, `RSN1`, SFT, évaluations
  exact/lexical/gabarit/bout-en-bout/QA) ; test sans torch :
  [`../tools/tests/test_n1_neural_rsn.py`](../tools/tests/test_n1_neural_rsn.py) (3/3, dans
  `porte-trois-niveaux`) ; JSON complet : [`n1-neural.json`](n1-neural.json).
- Données d'entraînement et checkpoints : `work/n1-neural/` (non versionnés ; seeds, quotas et
  commandes dans le JSON et `work/n1-neural/chaine-*.sh`) ; l'évaluation est reproductible par
  `python3 tools/n1_neural_rsn.py corpus --sortie …` puis `sft` et `eval`.
- Limites : phrases synthétiques simples (4–5 gabarits), pas de texte naturel riche ; sortie
  `RSN1` compacte (pas `RSN-PREDICATIONS v1`) ; dépendance `tools/structures` pour les rôles
  classiques du corpus ; sur 1 392 phrases lexicales complètes, 99,28 % exact (pas 100 %) ; le
  lexical du split extra reste à 64,8–79,2 % ; le N3 neural direct est faible (~15 %).
- Ce qui pourrait rendre faux : un test sur des phrases naturelles hors gabarits (mesuré : **1–3/61**
  exact, même avec le corpus riche) ; un split lexical différent (déjà observé : 99,28 % vs 70,2 %) ; l'usage de cibles classiques
  irrégulières comme vérité (gabarit tenu 83,5 % en partie à cause d'elles).
