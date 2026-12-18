# N1 neural — restreindre le décodage aux rôles connus ne gagne pas

**Ligne N** · **Verdict** : ⚠️ **négatif nommé** — sur les 61 phrases réelles, le greedy
standard retrouve **9/61 exact** (14,75 %) et **F1 0,4308** ; le greedy contraint aux
**rôles connus** tombe à **8/61 exact** (13,11 %) et **F1 0,3730**. Ajouter la contrainte
« `forme`/`cible` en octets de l'entrée » ne change rien (mêmes 8/61, F1 0,3730 ; 0/61 sortie
différente). Le masque de rôles modifie pourtant 39/61 sorties par rapport au standard, mais
ne récupère jamais l'exact perdu et abîme le F1. La contrainte de rôles n'est donc pas retenue.

## Dispositif

- **Outil** [`../tools/n1_decodage_roles.py`](../tools/n1_decodage_roles.py) : automate RSN1
  (préfixe `RSN1|`, `role=forme>cible;…\n`) où le champ `role` n'accepte que les préfixes de
  25 rôles connus et `=` seulement sur un rôle complet ; `roles_octets` restreint en plus les
  octets de `forme`/`cible` à ceux de l'entrée (texte + minuscules). Sans réentraînement.
- **Vocabulaire de rôles** (25, `ROLES_N1_CONNUS`) : union des rôles du corpus d'entraînement
  brut du checkpoint (`work/n1-neural/corpus_naturel_grand/train_mix.jsonl`, 24, incluant
  `qualité`/`qualite`, `complément`/`complement`, `groupe nominal`), de la version normalisée
  (`work/n1-naturel-10x/train_norm_mix.jsonl`, 22, `groupe_nominal`) et de `ROLES_CONNUES` de
  [`../tools/modele_natif_3niveaux.py`](../tools/modele_natif_3niveaux.py) (déjà inclus).
- **Checkpoint** : `work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt`
  (sha256 `6db2a2a5a5743683807f30963d55c31d756c1cac7fb4d3c7864087f07e643252`), celui du
  rapport [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md).
- **Jeu** : `work/n1-neural/test_reel_64.jsonl` (61 phrases réelles, rôles bruts du rapport de
  décodage) ; `max_octets=320` ; `CUDA_VISIBLE_DEVICES=1`.
- **Tests** : [`../tools/tests/test_n1_decodage_roles.py`](../tools/tests/test_n1_decodage_roles.py)
  — 4 chaînes valides acceptées, 4 rôles hors vocabulaire et 12 chaînes malformées refusés,
  masque de préfixes, variante octets, JSON strict sans `NaN`/`Infinity`.
- **JSON** : [`n1-decodage-roles.json`](n1-decodage-roles.json) ; sorties par phrase dans
  `work/n1-roles/predictions_{standard,roles,roles_octets}.jsonl`.

## Résultats (61 phrases réelles, même checkpoint)

| mode | exact | parse | F1 faits | durée |
|---|---:|---:|---:|---:|
| greedy standard | **9/61 · 14,75 %** | 61/61 · 100 % | **0,4308** | 39,3 s |
| greedy rôles connus | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,2 s |
| rôles connus + octets entrée | 8/61 · 13,11 % | 61/61 · 100 % | 0,3730 | 34,3 s |

- Le greedy standard **reproduit exactement** le chiffre publié (9/61, F1 0,4308, parse 61/61) ;
  seules les durées diffèrent (39 s au lieu de 102 s, environnement GPU).
- **Contrôles négatifs** : rôles `sujet`, `objet`, `role_inconnu`, `agentx` refusés par
  l'automate et le masque ; 12 chaînes malformées (préfixe, champ vide, séparateur manquant,
  `;;`, `\r\n`, texte après fin, `;` final, rôle vide) refusées ; JSON strict refuse `NaN`,
  `Infinity`, `-Infinity` et la sortie n'en contient aucun.
- **Ce qui pourrait le rendre faux** : vocabulaire choisi large (25 rôles, avec variantes
  accentuées et normalisées) ; sur ce checkpoint le greedy standard parse déjà 61/61 et n'émet
  pas de rôle hors vocabulaire, donc le masque ne « répare » rien et dévie le choix greedy ;
  un vocabulaire strictement normalisé (22 rôles) ou un autre checkpoint pourrait donner un
  autre écart. `roles_octets` ne contraint que l'alphabet d'octets, pas des sous-chaînes
  exactes. Comparaison sur le seul jeu réel brut.
- **Limites** : un checkpoint, pas de beam/reranking, pas de réentraînement, pas d'autre jeu
  (littérature, externe), pas d'évaluation sémantique hors F1 des triplets, pas de variante
  normalisée 22 rôles ; le fichier normalisé `work/n1-naturel-10x/test_reel_64_norm.jsonl`
  n'a pas été rejoué (ses rôles sont normalisés, le baseline publié porte sur le fichier brut).
- **Suite** : ne pas imposer de masque de rôles par défaut ; si l'on veut explorer les slots,
  tester un reclassement par score ou une perte structurée, ou une contrainte de sous-chaînes
  exactes sur le checkpoint normalisé.
