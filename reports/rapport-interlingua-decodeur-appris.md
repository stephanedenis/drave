# Rapport — T-3, décodeur/générateur sémantique appris (baseline PyTorch)

**Ligne** : C4 (limite actuelle : pas de générateur/décodeur neuronal) — mission T-3.
**Dispositif** : `tools/interactions/decodeur_appris_torch.py`, tests
`tools/tests/interactions/test_decodeur_appris_torch.py`, chiffres
`reports/interlingua-decodeur-appris.json`. Aucun fichier existant modifié, aucun commit.

## API et dispositif

- **API** : `serialiser_objet(corps)`, `valider_objet`, `valider_format`,
  `construire_jeu(n_c3, n_reels, seed, formats, longueur_max)`, `verifier_disjoint(jeu)`,
  `permuter_cibles`, `cible_aleatoire`, `DecoderAppris.entrainer(jeu, epochs, batch_size, lr,
  formats, exemples_entrainement, exemples_dev)`, `generer_lot`, `generer_entree`,
  `decoder(corps, format_id)`, `evaluer(jeu, split)`, `comparer_symbolique(jeu, split)`,
  `mesurer(...)` ; CLI `python3 -m tools.interactions.decodeur_appris_torch --mesure [chemin]`.
- **Entrée** : sérialisation canonique courte de l'objet neutre
  `type|titre|paragraphes|liste` (`¶` entre items, échappement `\`, `|`, `¶`).
- **Sortie** : surface cible du format, tronquée à 512 caractères ; un **modèle par format**
  (le format n'est pas dans l'entrée neutre).
- **Modèle** : GRU encodeur/décodeur char-level avec attention par produit scalaire,
  embedding 48, cache 128, 1 couche, dropout 0, teacher forcing, génération greedy ;
  175 181–175 791 paramètres/format, **1 053 526 paramètres au total**.
- **Entraînement** : Adam lr 0,003, batch 16, 15 époques, sélection du meilleur état sur dev
  loss, seed 0, device **CUDA** (`Quadro RTX 5000`, torch `2.16.0+cu132`).
- **Jeu** : 60 documents C3 (`corpus_semantique`) + 90 documents réels C3d
  (`corpus_reel_interlingua.corpus_reel`, sources disponibles) = **150 documents / 900 exemples**
  (6 formats). Split **par document**, stratifié par (source, classe), 60/20/20 :
  **train 90 docs / 540 ex** (10 docs C3 + 18 docs C3d par classe), **dev 30 docs / 180 ex**,
  **test 30 docs / 180 ex**. Cibles tronquées à 512 chars : **27/900** surfaces
  (html 11, xml 11, json-rsn 4, csv 1 ; console-texte 0, markdown 0). Entrée max observée 496 chars.

## Chiffres mesurés (test, n = 30 documents, 180 paires)

| Format | Exact (n/30) | Exact match | Char accuracy | Similarité | Tronquées |
|---|---:|---:|---:|---:|---:|
| console-texte | 0/30 | 0,0000 | 0,0762 | 0,1137 | 0 |
| markdown | 0/30 | 0,0000 | 0,0600 | 0,0942 | 0 |
| csv | 0/30 | 0,0000 | 0,1021 | 0,1443 | 0 |
| html | 0/30 | 0,0000 | 0,1676 | 0,2933 | 3 |
| json-rsn | 0/30 | 0,0000 | 0,0701 | 0,1121 | 2 |
| xml | 0/30 | 0,0000 | 0,1927 | 0,4099 | 3 |
| **Global** | **0/180** | **0,0000** | **0,1115** | **0,1946** | **9** |

- **Par document** : exact tous formats 0/30 (0,0000), exact moyen par doc 0,0000,
  char accuracy moyenne par doc 0,1115.
- **Dev** (30 docs, 180 paires) : exact 0,0000, char accuracy 0,1134, similarité 0,1943.
- **Référence symbolique `formats.rendre`** (même test, 180 paires) :
  exact match tronqué **180/180 = 1,0000**, exact complet **1,0000**, **0,0086 s**.
- **Écart** : le symbolique gagne (100 % vs 0 % exact, ~15 000× plus rapide pour le rendu).
  Aucun format simple (console-texte, markdown) n'est appris mieux : exact **0/30** pour chacun,
  char accuracy 7,62 % et 6,00 %. Les meilleurs char accuracy apprises sont xml (19,27 %) et
  html (16,76 %), portées par les motifs de balises/attributs, pas par une fidélité au contenu.
- **Temps** (total 56,0083 s, CUDA) : construction jeu 0,1729 s, entraînement 10,9961 s,
  évaluation test 7,0537 s, évaluation dev 7,0492 s, symbolique 0,0086 s, contrôles 30,7219 s.
- **Coût** : ~1,05 M paramètres et ~56 s GPU pour 0 exact ; symbolique : 0 paramètre, 8,6 ms.

## Contrôles négatifs

- **Split disjoint / fuite = 0** : `verifier_disjoint` ok ; fuite ids train/test 0,
  train/dev 0, dev/test 0 ; entrées/surfaces train∩test = 0/0 ; `test_dans_train` = 0 ;
  `docs_test_dans_train` = 0.
- **Aucune donnée test dans train** : vocabulaire construit sur le train seul
  (`chars_vocab_sortie_hors_train` = 0, vérifié aussi par test unitaire avec caractère unique
  dans une cible test) ; exemples test utilisés à l'entraînement = 0.
- **Surfaces cibles permutées** (dérangement global des 540 cibles train, test inchangé) :
  exact **0,0000**, char accuracy **0,0321** (chute 0,0794), similarité 0,0658.
- **Cible aléatoire** (540 cibles train remplacées par du pseudo-aléatoire, test inchangé) :
  exact **0,0000**, char accuracy **0,0051** (chute 0,1064), similarité 0,0182.
- **Modèle non entraîné** : `decoder` → `Refus PORT_NON_ENTRAINE` ; `evaluer` → idem.
- **Objet hors domaine** : type `tableau` → `Refus HORS_DOMAINE` ; **format inconnu** `pdf` →
  `Refus FORMAT_INCONNU`.
- **JSON strict** : `allow_nan=False` + relecture `parse_constant` ; aucun `NaN`/`Infinity`
  (le rapport `reports/interlingua-decodeur-appris.json` est vérifié par `porte-interlingua.sh`).

## Limites

Petit modèle char-level (embedding 48, cache 128, 1 couche GRU, ~0,2 M params/format), corpus
court (150 documents, 900 paires), génération greedy sans beam search ni post-traitement,
cibles tronquées à 512 chars (27/900 surfaces longues), un modèle distinct par format,
aucune tête B13/T15 ni DRVM, aucune sémantique profonde : c'est une simple copie formatée
apprise. Le décodeur symbolique `formats.rendre` reste la référence fidèle 100 %.

## Ce qui pourrait être faux

- Les gabarits répétitifs du corpus C3 peuvent être mémorisés sans compréhension.
- L'exact match sur cibles tronquées compare aux préfixes de 512 chars des surfaces longues.
- La char accuracy positionnelle est sensible à un décalage d'un caractère (sous-estime une
  sortie décalée) et la similarité `SequenceMatcher` est heuristique.
- Une seule seed et un seul split 60/20/20 : variance non estimée.
- Sélection du meilleur état sur dev loss, pas sur l'exact match dev.
- GPU/cuDNN peut introduire de légers non-déterminismes malgré les seeds.

## Tests et porte

- `python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v` :
  **6 tests OK en ~7,7 s** (< 25 s), skip nommé si torch absent ; modèles/époques réduits en
  test ; écriture uniquement en tmpdir (aucune écriture `reports/`).
- `bash tools/porte-interlingua.sh` : voir le compte rendu de session ; la porte n'est pas
  modifiée et vérifie la JSON strict de `reports/interlingua-*.json`.
