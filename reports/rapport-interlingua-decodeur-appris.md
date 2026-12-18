# Rapport — T-3, décodeur sémantique appris v2 (hybride gabarit appris + COPY)

**Ligne** : C4 (limite : pas de générateur/décodeur neuronal) — mission T-3.
**Dispositif** : `tools/interactions/decodeur_appris_torch.py` (v2, schéma
`drave.interlingua.decodeur_appris`, version 2), tests
`tools/tests/interactions/test_decodeur_appris_torch.py`, chiffres
`reports/interlingua-decodeur-appris.json`. Aucun autre module modifié, aucun commit.

## Architecture hybride (copie/pointeur + gabarit appris)

- **Part apprise** : un petit réseau MLP (7 traits de structure lus dans la sérialisation
  neutre : nombre de paragraphes/liste, présence de liste) apprend, par format, à prédire le
  **gabarit** = suite d'opérations `L(littéral)` (marqueurs/balises/séparateurs) et
  `C(champ, codec)` (opérations COPY). 3 gabarits appris par format (1 paragraphe, 2
  paragraphes, 2 paragraphes + 1 item), 1 411 paramètres/format, **8 466 au total**.
  Le codec d'échappement/citation est choisi sur le train seul parmi
  `console`, `html`, `xml`, `csv`, `json`, `raw` (console/markdown → console, html/xml → html,
  json-rsn → json, csv → csv).
- **Part symbolique** : le **contenu** (titre, paragraphes, items) est recopié depuis l'objet
  neutre par COPY/pointeur (jamais généré caractère par caractère) ; sérialisation/désérialisation
  canonique, application du codec d'échappement/citation.
- **Ce n'est pas « full neural »** : le réseau apprend la structure/le gabarit et le choix du
  codec ; la copie du contenu et le transport des échappements sont explicites.
  **Ablation sans copie** : mêmes gabarits prédits, opérations COPY vidées → exact **0,0000**,
  char **0,1080** (marqueurs seuls) ; avec copie → exact **1,0000**.
- **API** : `serialiser_objet`, `deserialiser_objet`, `extraire_programme`,
  `DecoderApprisHybride.entrainer/generer_lot/generer_entree/decoder/evaluer`,
  `mesurer`, CLI `python3 -m tools.interactions.decodeur_appris_torch --mesure [chemin]`
  (`--sans-controles`, `--sans-baseline-libre`) ; l'ancien modèle GRU libre reste `DecoderAppris`.

## Résultats (test, même jeu : 60 C3 + 90 C3d, split par doc 90/30/30, 6 formats, 30 docs / 180 paires)

| Format | Hybride exact | Hybride char | Hybride sim. | T-3 libre exact | T-3 libre char | Symbolique exact |
|---|---:|---:|---:|---:|---:|---:|
| console-texte | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,0727 | 30/30 = 1,0000 |
| markdown | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,0577 | 30/30 = 1,0000 |
| csv | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,0960 | 30/30 = 1,0000 |
| html | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,1629 | 30/30 = 1,0000 |
| json-rsn | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,0667 | 30/30 = 1,0000 |
| xml | 30/30 = 1,0000 | 1,0000 | 1,0000 | 0/30 = 0,0000 | 0,2003 | 30/30 = 1,0000 |
| **Global** | **180/180 = 1,0000** | **1,0000** | **1,0000** | **0/180 = 0,0000** | **0,1094** | **180/180 = 1,0000** |

- **Dev** (30 docs, 180 paires) : hybride exact 1,0000, char 1,0000, similarité 1,0000.
- **Par document** : hybride exact tous formats 30/30 = 1,0000 ; T-3 libre 0/30.
- **Référence symbolique `formats.rendre`** (même test) : exact tronqué **180/180 = 1,0000**,
  exact complet 1,0000, **0,0094 s**, 0 paramètre.
- **T-3 libre remesuré** (GRU char+attention, sans copie, même jeu/hyperparamètres/seed) :
  exact **0/180**, char **0,1094**, similarité 0,2233, **1 053 526 paramètres**, 15,50 s.
  L'ancien rapport T-3 donnait exact 0/180, char 11,15 % (même ordre ; écart léger GPU/seed).
  L'hybride passe donc de 0 à 180/180 exact tout en apprenant la structure, et ne fait que
  **recopier** le contenu via pointeur ; le symbolique reste 100 % fidèle et ~27× plus rapide
  que l'entraînement hybride (0,0094 s vs 6,35 s).

## Coût / temps (CUDA Quadro RTX 5000, torch 2.16.0+cu132)

- Hybride : **8 466 paramètres**, entraînement **6,35 s** (extraction des gabarits + MLP),
  évaluation test 0,25 s, dev 0,25 s, ablation sans copie 0,10 s.
- T-3 libre : 1 053 526 paramètres, 15,50 s (entraînement + évaluation test).
- Symbolique : 0 paramètre, 0,0094 s. Contrôles : 9,38 s. **Total mesure : 32,04 s**.
- Jeu : 150 documents / 900 exemples ; train 90 docs / 540 ex, dev 30/180, test 30/180 ;
  cibles tronquées à 512 : 27/900 (html 11, xml 11, json-rsn 4, csv 1).

## Contrôles négatifs et ablations

- **Disjoint / fuite = 0** : `verifier_disjoint` ok ; ids train/test, train/dev, dev/test = 0 ;
  entrées train∩test = 0 ; surfaces train∩test = 0 ; `test_dans_train` = 0 ; aucun exemple test
  utilisé à l'entraînement.
- **Vocabulaire train seul** : vocabulaire des marqueurs littéraux/gabarits construit sur le
  train seul (`chars_vocab_sortie_hors_train` = 0 ; test unitaire avec caractère `Ω` unique
  dans une cible test → absent du vocabulaire). Les contenus sont copiés depuis l'entrée neutre
  par COPY/pointeur (un caractère d'entrée test peut donc être recopié sans être dans le
  vocabulaire appris ; c'est le principe du pointeur, pas une fuite de cible).
- **Cibles/structures permutées** (dérangement des 540 cibles train, test inchangé) :
  exact **0,0000**, char 0,0470, similarité 0,1955 (chute exact 1,0).
- **Cible aléatoire** (540 cibles train pseudo-aléatoires, test inchangé) :
  exact **0,0000**, char 0,0082, similarité 0,0604 (chute exact 1,0).
- **Ablation sans copie** : exact **0,0000**, char 0,1080, similarité 0,3596 (chute exact 1,0).
- **Modèle non entraîné** : `decoder` → `Refus PORT_NON_ENTRAINE` ; `evaluer` → idem.
- **Objet hors domaine** (type `tableau`) → `Refus HORS_DOMAINE` ; **format inconnu** `pdf` →
  `Refus FORMAT_INCONNU`.
- **JSON strict** : `allow_nan=False` + relecture `parse_constant` ; aucun `NaN`/`Infinity` ;
  écriture des tests uniquement en tmpdir (aucune écriture `reports/`).

## Limites

Tâche conditionnée par l'objet neutre ; hybride et non full neural (gabarit appris + copie
pointeur + codec symbolique ; le contenu n'est pas généré). Le classifieur apprend un ensemble
discret de gabarits par format : une structure (nombre de paragraphes/items) jamais vue au
train ne peut pas être inventée. Corpus court (150 documents, 900 paires), 3 structures
seulement, présentes dans chaque split. Cibles tronquées à 512 caractères (27/900). Pas de tête
DRVM, pas de B13/T15, pas de sémantique profonde ; un modèle distinct par format (le format
n'est pas encodé dans l'entrée neutre). Le décodeur symbolique `formats.rendre` reste la
référence fidèle 100 %.

## Ce qui pourrait être faux

- Le classifieur de gabarits réussit surtout parce que le corpus n'a que 3 structures
  (1 para, 2 paras, 2 paras+1 item), toutes présentes dans chaque split : la généralisation à
  des structures nouvelles n'est pas testée.
- La copie par pointeur garantit le contenu : l'exact match mesure surtout le choix de
  gabarit et le codec, pas une génération libre du texte.
- Surfaces courtes/répétitives du corpus C3 : mémorisation possible de marqueurs.
- Exact match sur cibles tronquées : comparaison au préfixe de 512 caractères des surfaces
  longues.
- Char accuracy positionnelle sensible aux décalages d'un caractère ; similarité
  `SequenceMatcher` heuristique.
- Une seule seed et un seul split 60/20/20 : variance non estimée ; sélection du meilleur état
  sur dev loss, pas sur l'exact match dev ; légers non-déterminismes GPU/cuDNN.

## Tests et porte

- `python3 -m unittest tools.tests.interactions.test_decodeur_appris_torch -v` :
  **7 tests OK en ~7 s** (< 25 s), skip nommé si torch absent, modèles/époques réduits en test,
  écritures en tmpdir uniquement.
- `bash tools/porte-interlingua.sh` : voir compte rendu de session ; la porte vérifie aussi la
  JSON stricte de `reports/interlingua-*.json`.
