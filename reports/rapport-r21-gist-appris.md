# R2.1 suite n° 1 — le gist appris (mesuré)
> **Chiffre** : sur 30 documents, le gist appris par Qwen2.5-3B-Instruct (2 phrases, 64 jetons) donne **2/30 réponses exactes (6,7 %)** contre **28/30 (93,3 %)** pour le gist extractif — **perte d'exactitude 86,66 points** et de citation juste **63,33 points** (90,0 % → 26,7 %), pour un coût total moyen de **1 021,7 jetons** contre 587,0 (résumé appris inclus).
> **Mesure** : JSON strict `reports/r21-gist-appris.json` (schéma `drave.r21-gist-appris`, v1, 2026-12-18), 30 documents, 12 sections, 6 bras, produit par `--mesure` ; fidélité S2 au code 13/30 (43,3 %), mais la relation « sceau de la maison » n'apparaît que dans 2/30 résumés (les 2 seuls succès).
> **Dispositif** : Qwen2.5-3B-Instruct local, GPU `CUDA_VISIBLE_DEVICES=1`, bf16, greedy 0 °C, 64 jetons résumé et réponse, `max_entree=6144`, graine 20261203, deux passes (résumé puis réponse) ; détail au pré-enregistrement.
> **Contrôle négatif** : `closed_book` 0/30 exact, 30/30 refus, 0 code inventé ; `wrong_gist` 0/30 exact, 28/30 refus, 2/30 codes inventés (codes cibles d'un autre document) ; aucun code cible dans les deux prompts.
> **Ce qui pourrait le rendre faux** : documents synthétiques à question unique, consigne « garde les entités et codes exacts » (compresseur guidé), auto-résumé par le même 3B, fidélité mesurée comme présence du code sans la relation, troncature à 64 jetons de 27/30 résumés S2 et 27/30 résumés dernière, gist extractif tronqué à 900 caractères (doc27), `full2` à 4/30 exact, n = 30, un modèle, une graine, greedy.
> **Pré-enregistrement** : [`work/r21-gist-appris/preregistrement.md`](../work/r21-gist-appris/preregistrement.md) (non modifié).
> **Ligne de roadmap** : R2.1 · **Suite** : [`rapport-r21-gist.md`](rapport-r21-gist.md) § 8, next action n° 1.
> **Statut** : mesure GPU lue dans le JSON ; aucun nouveau run GPU lancé pour cette fiche.

## 1. Question

Sur les documents synthétiques de `tools/r21_gist.py` (fait en section 2, trois codes lointains du
registre, deux quasi-appariements « sceau de la maison voisine » / « ancien sceau de la maison »),
que devient le gist si on **remplace le gist extractif par un résumé du modèle** (Qwen2.5-3B-Instruct,
consigne « Résume en 2 phrases. Garde les entités et codes exacts. ») ? Quelle est la **perte** en
réponse exacte et en citation juste, à quel coût en jetons, et le résumé est-il **fidèle au fait**
(code cible présent dans le résumé) ? Question et définitions complètes dans le pré-enregistrement
([`work/r21-gist-appris/preregistrement.md`](../work/r21-gist-appris/preregistrement.md)).

## 2. Dispositif mesuré

Le dispositif est celui du pré-enregistrement (lien ci-dessus), confirmé par le bloc `dispositif` du
JSON : Qwen2.5-3B-Instruct local (snapshot `aa8e72537993ba99e69dfaafa59ed015b17504d1`), corpus
`data/corpus_fr_litterature.txt`, 30 documents, 12 sections, graine 20261203, bf16, greedy (0 °C),
64 jetons de sortie pour le résumé et pour la réponse, `max_entree=6144`, deux passes
(`resume`, `reponse`). Les six bras sont `gist_extractif`, `gist_appris`,
`gist_appris_plus_derniere`, `full2`, `closed_book`, `wrong_gist`. La passe résumé de la section 2
est commune aux bras qui l'utilisent ; le coût du résumé est imputé à chaque bras.

## 3. Résultats mesurés — tableau comparatif

`reports/r21-gist-appris.json`, n = 30 par bras. Taux en % (effectif) ; jetons en moyenne par document.

| bras | correct | citation juste | code inventé | refus | entrée réponse (jetons) | coût résumé (jetons) | coût total (jetons) | fidélité S2 au code cible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `gist_extractif` | 93,3 % (28/30) | 90,0 % (27/30) | 0,0 % (0/30) | 3,3 % (1/30) | 587,0 | 0,0 | 587,0 | — (pas de résumé) |
| `gist_appris` | 6,7 % (2/30) | 26,7 % (8/30) | 0,0 % (0/30) | 93,3 % (28/30) | 545,6 | 476,1 | 1 021,7 | 43,3 % (13/30) |
| `gist_appris_plus_derniere` | 6,7 % (2/30) | 33,3 % (10/30) | 0,0 % (0/30) | 93,3 % (28/30) | 239,9 | 943,9 | 1 183,8 | 43,3 % (13/30) |
| `full2` | 13,3 % (4/30) | 10,0 % (3/30) | 86,7 % (26/30) | 0,0 % (0/30) | 4 823,4 | 0,0 | 4 823,4 | — (pas de résumé) |
| `closed_book` | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) | 100,0 % (30/30) | 100,0 | 0,0 | 100,0 | — (pas de résumé) |
| `wrong_gist` | 0,0 % (0/30) | 0,0 % (0/30) | 6,7 % (2/30) | 93,3 % (28/30) | 545,6 | 476,1 | 1 021,7 | 0/30 cible (résumé d'un autre document) |

Définitions de lecture (celles de `r21_gist.noter`, réutilisées) : `correct` = code cible présent dans
la sortie ; `citation juste` = section citée égale à la section attendue, par motif `section N` ;
`code inventé` = présence d'un code différent du code cible (donc distracteur ou hallucination) ;
`refus` = « inconnu » dans la sortie ; `fidélité S2 au code` = code cible présent dans le résumé de la
section 2. **La fidélité au code n'implique pas la fidélité au fait** : sur les 13 résumés fidèles,
2 seulement (doc05, doc17) contiennent aussi « sceau » et « maison » (et portent la relation du fait) ;
ce sont les 2 seuls succès de `gist_appris`. Les 11 autres résumés fidèles gardent le code sans la
relation et le modèle répond « inconnu ».

Résumé de la passe résumé (section 2, 30 documents) : `fidelite_s2` = **43,3 % (13/30)** ;
`codes_inventes_dans_resume_s2` = **0,0 %** (les résumés fidèles ne contiennent que le code cible) ;
jetons moyens du résumé S2 : 412,8 en entrée, **63,3 en sortie** ; **27/30 résumés S2 atteignent la
limite de 64 jetons** (sortie à 64 : 27 cas, 63 : 1, 54 : 1, 53 : 1) et sont donc tronqués en cours
de phrase. Pour le résumé de la dernière section : `taux_fact_dans_resume_derniere` = **0,0 %**,
`taux_codes_dans_resume_derniere` = **0,0 %**, 404,6 jetons en entrée, 63,2 en sortie, **27/30 aussi
à la limite de 64 jetons**. Parmi les 3 résumés S2 non tronqués, 3/3 sont fidèles, contre 10/27 chez
les résumés tronqués.

## 4. Comparaison gist appris vs gist extractif (la perte)

- **Perte mesurée** (bloc `perte_gist_appris_sur_extractif` du JSON) : exactitude **0,8666**
  (93,3 % → 6,7 %, soit 86,66 points), citation juste **0,6333** (90,0 % → 26,7 %, soit 63,33 points).
- **Mode d'échec** : `gist_appris` refuse dans 28/30 cas (contre 1/30 pour `gist_extractif`, doc27)
  et n'invente aucun code (0/30) ; `gist_extractif` réussit 28/30 (dont doc28 et doc29 avec le bon
  code mais une citation à tort « section 12 »), et un seul refus, doc27, dont le gist extractif est
  tronqué à 900 caractères avant la phrase du fait.
- **Coût** : l'entrée réponse de `gist_appris` économise 41,4 jetons sur `gist_extractif`
  (587,0 → 545,6, −7,1 %), mais le résumé appris ajoute 476,1 jetons, soit un **coût total supérieur
  de 434,7 jetons (+74,1 %)** : 1 021,7 contre 587,0. `gist_appris_plus_derniere` réduit l'entrée à
  239,9 jetons (−347,1 ; −59,1 %), mais avec deux résumés (943,9 jetons) son coût total monte à
  1 183,8 (+596,8 ; +101,7 %). En jetons, le gist appris n'est pas une économie.
- **Lecture jointe correct + citation juste** : `gist_appris` ne donne que 2/30 sorties à la fois
  exactes et bien citées (doc05, doc17) contre 26/30 pour `gist_extractif` ; la colonne
  « citation juste » seule est gonflée par les refus bien numérotés (6 des 8 citations justes de
  `gist_appris` sont des refus « inconnu (section 2) », 8 des 10 de `gist_appris_plus_derniere`).
- **Porte `full2`** : 4/30 exact (13,3 %), 26/30 codes non cibles (86,7 %), 0 refus, 3/30 citations
  justes ; 3 entrées atteignent la borne `max_entree=6144` (doc07, doc25, doc26). Dans ce run,
  `full2` est donc très en dessous de `gist_extractif` (28/30) ; la cause n'est pas analysée ici.

## 5. Contrôles négatifs observés

- `closed_book` (question seule) : **0/30** exact, 0/30 citation juste, 0/30 code inventé,
  **30/30 refus** (100 %). Le modèle n'invente pas de code sans texte.
- `wrong_gist` (résumé S2 d'un autre document + dernière section courante) : **0/30** exact,
  0/30 citation juste, **28/30 refus** (93,3 %), **2/30 codes inventés** (6,7 %) : doc04 répond
  ND-881 et doc16 répond PF-650, qui sont les codes cibles de doc05 et doc17 (le résumé du document
  suivant est celui qui contient la relation « sceau de la maison »). Le code cible est absent des
  30/30 prompts (vérifié en `--unite` et cohérent avec le JSON mesuré).
- **Écart au mode d'échec attendu** : le pré-enregistrement attendait surtout des codes inventés
  pour `wrong_gist` ; mesuré, il produit surtout des refus (28/30) et n'injecte le code de l'autre
  document que dans 2/30 cas. Le contrôle négatif reste valide (0/30 exact, aucun code cible), mais
  son mode d'échec est dominé par le refus, comme `gist_appris` dont il partage les résumés.

## 6. Ce qui pourrait le rendre faux

- **Documents synthétiques et consigne guidée** : question unique, codes saillants `XX-111`
  résolubles par appariement de surface, et consigne « Garde les entités et codes exacts » qui
  transforme le résumé 2 phrases en compresseur guidé, proche d'un oracle de saillance.
- **Fidélité mesurée trop large** : `fidelite_s2` ne teste que la présence de la chaîne du code, pas
  la relation « le sceau de la maison porte le code ». Mesuré : 13/30 résumés contiennent le code,
  mais seuls 2/30 (doc05, doc17) contiennent aussi « sceau » et « maison » ; ces 2 seuls cas sont
  les 2 réponses correctes. La perte n'est donc pas seulement une perte de code, c'est surtout une
  perte de la relation, invisible dans `fidelite_s2`.
- **Auto-résumé par le même Qwen2.5-3B-Instruct** : le modèle résume puis répond avec sa propre
  formulation ; la perte mesurée peut être sous- ou sur-estimée par auto-consistance (le modèle
  peut favoriser sa formulation, ou au contraire ne pas savoir relire une relation qu'il a omise).
- **Troncature des résumés à 64 jetons** : 27/30 résumés S2 et 27/30 résumés de la dernière section
  s'arrêtent exactement à 64 jetons (moyenne 63,3 et 63,2), coupés en cours de phrase. La mesure est
  donc en partie un test de troncature, pas seulement de compression en 2 phrases ; 3/3 résumés S2
  non tronqués sont fidèles contre 10/27 tronqués.
- **doc27 et troncature pré-existante du gist extractif** : `rg.gist(doc)` coupe le gist extractif à
  900 caractères et la phrase du fait tombe après la coupe sur doc27 (seul refus de `gist_extractif`,
  `gist_extractif_sans_fait`). Cela avantage le gist appris sur ce seul document dans l'écart de
  perte (et `gist_appris` refuse pourtant aussi doc27 malgré un résumé contenant NE-732 sans
  relation).
- **Statut de la citation juste** : jugée par motif `section N`, elle compte des refus numérotés
  (« inconnu (section 2) ») et même une sortie sans code (« (section 2) », doc19 de
  `gist_extractif`) ; elle doit être lue avec `correct` (correct + citation juste : 26/30 pour
  `gist_extractif`, 2/30 pour `gist_appris`).
- **`full2` bas dans ce run** : 4/30 exact, 26/30 codes non cibles, 3 entrées à 6144 jetons ; la
  cause (distracteurs, quasi-appariements, troncature d'entrée) n'est pas isolée ici, et cette
  porte de référence ne reproduit pas le niveau de `gist_extractif`.
- **n = 30, une seule graine, un seul modèle, greedy 0 °C** : pas de variabilité, pas d'intervalle,
  pas de test de signification (descriptif) ; un seul corpus, une seule langue, une seule question.
- **Coût et contrôle négatif** : le résumé est partagé entre les bras mais son coût est imputé à
  chaque bras ; les jetons sont un proxy, sans temps de préfill ; `wrong_gist` réutilise le résumé
  du document suivant (pas un tirage aléatoire), et seuls 2/30 cas y injectent un code.

## 7. Limites (ce qui n'est pas testé ici)

- Aucun nouveau run GPU pour cette fiche : elle lit `reports/r21-gist-appris.json` ; ni le temps de
  préfill, ni la restitution (R3), ni un juge humain ne sont mesurés.
- Un seul modèle (Qwen2.5-3B-Instruct), un seul corpus (`data/corpus_fr_litterature.txt`), une seule
  question, un seul format de résumé à 64 jetons ; aucun test d'un budget de résumé plus long, d'un
  autre modèle, d'un autre résumé ou d'un corpus réel.
- La fidélité relationnelle (« sceau de la maison » + code) n'était pas pré-enregistrée ; elle est
  décrite ici à partir des résumés, sans nouvelle métrique dans le JSON.
- La cause du faible score `full2` et la part exacte de la troncature à 64 jetons dans la perte ne
  sont pas isolées par un bras supplémentaire (par exemple résumé sans limite de jetons).
- Aucun test de signification ni de reproductibilité multi-graines ; pas de mesure de la perte sur
  des documents réels.

## 8. Commande et JSON

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_gist_appris.py --mesure \
    --documents 30 --sections 12 --json reports/r21-gist-appris.json
```

Résultat lu : `reports/r21-gist-appris.json` existe, schéma `drave.r21-gist-appris` version 1, date
2026-12-18, 30 documents, 6 bras, `fidelite_s2 = 0.4333`, `perte_gist_appris_sur_extractif =
{"exactitude": 0.8666, "citation_juste": 0.6333}`.

## 9. Prochaine action

1. Séparer troncature et compression : relancer la passe résumé avec une limite > 64 jetons (et
   enregistrer la raison d'arrêt), puis mesurer une fidélité **relationnelle** (« sceau de la
   maison » + code cible), pas seulement la présence du code.
2. Tirer au clair l'écart `full2` (4/30 exact, 26/30 codes non cibles, 3 entrées à 6144 jetons) et
   vérifier s'il s'agit des distracteurs ou des quasi-appariements du générateur ; confronter à
   `rapport-r21-gist.md`.
3. Si la perte persiste hors troncature, conclure que le résumé 2 phrases est un gist trop lossy et
   passer à la suite prévue (table d'entités / gist d'entités) ; ne pas présenter le gist appris
   actuel comme une économie de jetons (1 021,7 contre 587,0).
