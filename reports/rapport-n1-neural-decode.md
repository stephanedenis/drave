# N1 neural — décodage structuré RSN1 : la grammaire sécurise, ne gagne pas

**Ligne N** · **Verdict** : ⚠️ **négatif nommé** — le décodage contraint par la grammaire RSN1
(greedy masqué) et le beam largeur 2 gardent un **parse 100 %** mais **ne battent pas** le greedy
standard : **8/61 exact** (13,1 %) contre **9/61** (14,75 %), F1 **0,373 / 0,378** contre **0,431**,
pour un coût ~1,0× / ~1,9×. La grammaire empêche les sorties malformées (déjà 0/61 ici) ; elle ne
change pas le contenu sémantique choisi par le modèle.

## Dispositif

- **Automate** [`../tools/n1_neural_decode.py`](../tools/n1_neural_decode.py) : préfixe `RSN1|`
  forcé, champs `role=forme>cible`, séparateur `;`, fin `\n` ; masque des octets autorisés à chaque
  pas (champs non vides, séparateurs interdits dans les champs, newline seulement en fin) ;
  `greedy_contraint`, `beam` (largeur 2 ici), et `evaluer` (exact, parse, F1 des faits).
- **Modèle** : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt` (142 M q28, N1 gabarits +
  naturel) ; **jeu** : 61 phrases réelles (`test_reel_64.jsonl`) ; `max_octets=320`.
- **Tests** : [`../tools/tests/test_n1_neural_decode.py`](../tools/tests/test_n1_neural_decode.py)
  — 3 chaînes valides acceptées, 9 invalides refusées, masque du préfixe forcé ; JSON
  [`n1-neural-decode.json`](n1-neural-decode.json).

## Résultats (61 phrases réelles, même checkpoint)

| mode | exact | parse | F1 faits | durée |
|---|---:|---:|---:|---:|
| greedy standard | **9/61 · 14,75 %** | 61/61 · 100 % | **0,4308** | 102 s |
| greedy contraint (grammaire) | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 105 s |
| beam largeur 2 | 8/61 · 13,11 % | 61/61 · 100 % | 0,3779 | 193 s |

- **Contrôles négatifs** : la grammaire refuse 9/9 chaînes malformées (préfixe absent, champ vide,
  `>`/`=` manquant, double `;`, newline prématuré, texte après la fin) et force le préfixe
  (`masque(depart()) == ['R']`). Le greedy standard du modèle est déjà **parsable 61/61** : il n'y
  a donc rien à « réparer » syntaxiquement sur ce jeu.
- **Ce qui pourrait le rendre faux** : un modèle produisant des sorties malformées (jeux bruités,
  checkpoints moins entraînés) bénéficierait du masque ; ici le checkpoint est déjà propre. Le
  beam largeur 2 est peut-être trop étroit ; une largeur 4–8 ou un reranking par score normalisé
  pourrait changer le résultat, au prix du temps.
- **Suite** : ne pas imposer le décodeur contraint par défaut ; garder le greedy standard, le
  masque comme garde-fou si l'on branche un checkpoint moins fiable, et explorer un décodage par
  **rôles** (slots) ou un fine-tuning avec perte structurée plutôt qu'un simple masque.
