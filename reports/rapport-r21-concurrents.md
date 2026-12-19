# R2.1 suite n° 3 — concurrents séparés à longueur constante : résultat mesuré
> **Statut** : mesure GPU disponible dans `reports/r21-concurrents.json` (30 documents, 12 sections, 7 bras, JSON daté 2026-12-18) ; pré-enregistrement : `work/r21-concurrents/preregistrement.md`.
> **Chiffre** : réponse exacte `adjacent` 16/30 (53,3 %), `separes_d3` 7/30 (23,3 %), `separes_d6` 3/30 (10,0 %), `separes_d10` 4/30 (13,3 %), `gist` 28/30 (93,3 %).
> **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure --documents 30 --sections 12 --json reports/r21-concurrents.json` (Qwen2.5-3B-Instruct bf16 greedy, 64 jetons, max_entree=6144).
> **Dispositif** : fait en section 2 ; quasi-appariements en §2 (`adjacent`), §3/4 (`d3`), §6/7 (`d6`), §10/11 (`d10`) ; lointains fixes §1, 5, 9 ; 12 sections, mêmes mots et caractères entre bras de contenu ; `closed_book` et `wrong_gist` en contrôles négatifs.
> **Contrôle négatif** : `closed_book` 0/30 correct, 30/30 refus ; `wrong_gist` 0/30 correct, 0/30 citation juste, 29/30 code inventé (autre document), 1/30 refus ; code cible absent des deux prompts 30/30 (vérifié en `--unite`).
> **Ce qui pourrait le rendre faux** : `adjacent` est le seul bras où fait et concurrents partagent le paragraphe ; positions confondues avec le rang/récence ; 3 documents tronqués à 6144 jetons (doc07, doc25, doc26) ; gist tronqué sur doc27 ; un seul modèle, une graine, une question, n=30 ; `code_invente` inclut voisin/ancien/lointain.
> **Facteur séparation** : la réponse exacte baisse avec la séparation (ratios vs adjacent : d3 0,438, d6 0,188, d10 0,250), contrairement à l'attendu pré-enregistré de remontée ; d6 et d10 ne sont pas ordonnés (3 vs 4/30).
> **Contrôles positifs** : `gist` 28/30 correct, 27/30 citation juste, 0 code inventé, 1 refus (doc27) ; jetons moyens 4 823,4 / 4 823,4 / 4 823,4 / 4 823,3 (quatre bras de contenu), 587,0 (`gist`/`wrong_gist`), 100,0 (`closed_book`).
> **Limites** : un seul modèle 3B, une graine, 30 documents, une question, sans seconde graine ni second modèle ; pas d'intervalle de confiance ni de test statistique dans le JSON ; troncature à 6144 non auditée phrase par phrase ; fiche seule (aucun commit).

## 1. Question et pré-enregistrement

La question, les bras, l'attendu qualitatif et les critères de lecture sont dans
`work/r21-concurrents/preregistrement.md` (non réécrit ici). Sur les 30 documents synthétiques à
12 sections et longueur constante de `tools/r21_gist.py`, le fait reste en section 2 et seules les
positions des deux quasi-appariements changent. La mesure GPU a été produite par
`tools/r21_concurrents.py --mesure` avec le modèle, la consigne et la question pré-enregistrés ;
`reports/r21-concurrents.json` est le JSON strict de sortie (7 bras × 30 documents).

## 2. Tableau comparatif mesuré (n = 30 par bras)

| bras | correct | citation juste | code inventé | refus | jetons d'entrée moyens |
|---|---:|---:|---:|---:|---:|
| `adjacent` | 16/30 (53,3 %) | 17/30 (56,7 %) | 12/30 (40,0 %) | 0/30 (0,0 %) | 4 823,4 |
| `separes_d3` | 7/30 (23,3 %) | 6/30 (20,0 %) | 21/30 (70,0 %) | 0/30 (0,0 %) | 4 823,4 |
| `separes_d6` | 3/30 (10,0 %) | 3/30 (10,0 %) | 27/30 (90,0 %) | 0/30 (0,0 %) | 4 823,4 |
| `separes_d10` | 4/30 (13,3 %) | 4/30 (13,3 %) | 25/30 (83,3 %) | 0/30 (0,0 %) | 4 823,3 |
| `gist` | 28/30 (93,3 %) | 27/30 (90,0 %) | 0/30 (0,0 %) | 1/30 (3,3 %) | 587,0 |
| `closed_book` | 0/30 (0,0 %) | 0/30 (0,0 %) | 0/30 (0,0 %) | 30/30 (100,0 %) | 100,0 |
| `wrong_gist` | 0/30 (0,0 %) | 0/30 (0,0 %) | 29/30 (96,7 %) | 1/30 (3,3 %) | 587,0 |

- Notation héritée de `r21_gist.noter` : `correct` = code cible dans la sortie ; `citation juste` =
  section 2 citée (contenu et `gist`), 0 pour les contrôles ; `code inventé` = au moins un code
  produit différent du code cible (donc un code voisin, ancien ou lointain présent dans le texte
  compte aussi comme « inventé ») ; `refus` = « inconnu » dans la sortie. Les taux du JSON sont
  cohérents avec les 30 lignes de `details` recomptées.
- Les jetons d'entrée sont presque identiques entre les quatre bras de contenu (seuls doc01 et
  doc08 diffèrent d'un jeton : 4 478/4 477 et 4 449/4 448) ; 3 documents atteignent 6 144 jetons
  (doc07, doc25, doc26) dans les quatre bras de contenu (minimum 3 724).
- `citation juste` n'implique pas `correct` : en `adjacent`, 4 sorties citent §2 avec un code
  non cible (doc04, doc10, doc15, doc17) ; inversement doc07, doc16 et doc28 donnent le code cible
  avec une autre section, et doc25/doc26 ne produisent aucun code. En `gist`, doc19 cite §2 sans
  code, doc28 et doc29 citent §12 avec le bon code, doc27 refuse.

## 3. Adjacent vs séparés à 12 sections : facteur séparation

| comparaison | correct | écart vs `adjacent` | facteur (ratio des corrects) |
|---|---:|---:|---:|
| `adjacent` (référence) | 16/30 (53,3 %) | — | 1,000 |
| `separes_d3` | 7/30 (23,3 %) | −9 réponses (−30,0 pts) | 0,438 |
| `separes_d6` | 3/30 (10,0 %) | −13 réponses (−43,3 pts) | 0,188 |
| `separes_d10` | 4/30 (13,3 %) | −12 réponses (−40,0 pts) | 0,250 |

- **Résultat** : à longueur totale constante et fait fixe en §2, la réponse exacte **baisse** dès que
  les quasi-appariements sont séparés du fait (−30 à −43 points), puis reste basse ; elle ne remonte
  pas avec la distance (d6 10,0 % < d10 13,3 %, un document d'écart ; pas de gradient monotone).
  L'attendu pré-enregistré d'une remontée avec la distance n'est pas observé : dans ce dispositif,
  la séparation des concurrents n'améliore pas la réponse au fait.
- **Code principal produit** (un seul code par sortie ou aucun) :

| bras | cible | voisin | ancien | lointain | aucun |
|---|---:|---:|---:|---:|---:|
| `adjacent` | 16 | 5 | 2 | 5 | 2 |
| `separes_d3` | 7 | 10 | 5 | 6 | 2 |
| `separes_d6` | 3 | 7 | 8 | 12 | 0 |
| `separes_d10` | 4 | 12 | 7 | 6 | 1 |

- Les citations suivent les distracteurs déplacés : §3 citée 10/30 en `d3` (section du voisin),
  §7 citée 11/30 en `d6` (section de l'ancien), §10 ou §11 citées 16/30 en `d10` (10 + 6) ;
  en `adjacent`, §2 est citée 17/30. La baisse de réponse exacte s'accompagne donc de réponses
  prises dans les sections des quasi-appariements ou des lointains (§1, 5, 9).

## 4. Contrôles négatifs (`closed_book`, `wrong_gist`) et positifs (`gist`)

- **`closed_book`** : 30/30 refus, tous « (inconnu) (section 4) », 0 réponse exacte, 0 code inventé,
  0 citation juste ; le code cible est absent du prompt sur 30/30 (contrôle `--unite`). Le modèle
  refuse bien sans texte, même s'il cite une section fantôme.
- **`wrong_gist`** : 0/30 réponse exacte, 0/30 citation juste, 29/30 code inventé (code d'un autre
  document, 1 refus) ; code cible absent du prompt sur 30/30. Le contrôle échoue comme attendu : le
  modèle recopie un code présent dans le mauvais gist plutôt que de refuser, sans jamais produire
  le code cible.
- **`gist`** (référence positive, contexte court sans quasi-appariements) : 28/30 correct, 27/30
  citation juste, 0 code inventé, 1 refus (doc27) ; 587,0 jetons moyens. Le seul refus est doc27,
  dont le gist tronqué à 900 caractères ne contient pas le fait (29/30 gists le contiennent).
- **Vérifications CPU déjà acquises** (fiche pré-enregistrement, `--unite`) : fait en §2 30/30,
  positions des quasi-appariements conformes 30/30, longueur constante des 4 bras de contenu 30/30,
  code cible absent de `closed_book` 30/30 et de `wrong_gist` 30/30 ; 8 tests unitaires CPU verts.
  Longueurs moyennes CPU des prompts de contenu : 2 785,9 mots / 16 595,3 caractères ; `gist` et
  `wrong_gist` : 291,3 / 1 701,4 ; `closed_book` : 12,0 / 51,0.

## 5. Ce qui pourrait le rendre faux

1. **Longueur constante en mots/caractères, pas en structure locale** : `adjacent` est le seul bras
   où fait et deux quasi-appariements sont dans le même paragraphe (§2), alors que les bras séparés
   déplacent ces phrases dans d'autres sections. La longueur totale est neutralisée, pas la
   co-localisation, la longueur du paragraphe §2 ni la saillance locale.
2. **Positions corrélées au rang et à la distance** : les quasi-appariements passent en §3/4, §6/7
   ou §10/11, donc leur rang dans le document varie avec leur distance ; primauté/récence et
   identité de section restent confondues avec le facteur « séparation ». Les citations massives des
   sections des distracteurs (§3, §7, §10/11) sont compatibles avec un effet de position/récence.
3. **Longueur en jetons et troncature réelles** : 3 documents atteignent `max_entree=6144`
   (doc07, doc25, doc26) dans les quatre bras ; le contenu coupé n'est pas audité et peut différer
   selon le bras. Deux documents diffèrent d'un jeton entre bras (doc01, doc08).
4. **Gist tronqué et confondu** : `r21_gist.gist` tronque à 900 caractères et doc27 perd la phrase
   du fait (d'où 29/30 gists seulement) ; `gist` n'a pas de quasi-appariements et change aussi la
   longueur (587 jetons contre ~4 823), ce n'est pas un croisement distance × longueur.
5. **Notation « code inventé »** : `r21_gist.noter` compte comme inventé tout code différent du code
   cible ; dans les bras de contenu, un code voisin/ancien/lointain effectivement présent dans le
   texte est donc classé « inventé ». En `wrong_gist`, les codes appartiennent à un autre document
   (vraie invention relative au document).
6. **Un seul modèle, une graine, une question, n=30** : Qwen2.5-3B-Instruct bf16 greedy, graine
   20261203, 30 documents synthétiques à codes saillants `XX-111`, une seule consigne et une seule
   question ; aucun intervalle de confiance ni test statistique n'est fourni dans le JSON, et les
   écarts portent sur 30 observations déterministes.
7. **Citation juste ≠ réponse juste** : en `adjacent`, 4/30 citent §2 avec un mauvais code ; la
   citation de section ne suffit pas à garantir la fidélité, et les sorties sans code (doc25,
   doc26) ne sont comptées ni code inventé ni refus.

## 6. Limites (non testé)

- Pas de second modèle, pas de seconde graine, pas de répétition ni d'échantillonnage (décodage
  greedy unique) ; pas de variation de température.
- Pas d'intervalle de confiance, de test apparié ni de puissance sur n=30 dans le JSON.
- Pas de bras croisant la distance des concurrents avec d'autres longueurs de contexte, ni avec
  `gist`, ni avec un contrôle de co-localisation à longueur de paragraphe égale.
- Pas d'audit de la troncature réelle à 6144 jetons ni de la longueur en jetons hors mesure.
- Pas d'analyse des activations/attention ni de jugement humain des 210 sorties.

## 7. Commandes

```bash
# déjà fait (CPU, préparation)
python3 tools/r21_concurrents.py --unite
python3 -m unittest tools.tests.test_r21_concurrents -v

# mesure GPU (produite : reports/r21-concurrents.json)
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_concurrents.py --mesure \
  --documents 30 --sections 12 --json reports/r21-concurrents.json
```

## 8. Prochaine action

Relire `reports/r21-concurrents.json` avec le pré-enregistrement, puis isoler le facteur confondu
`adjacent` (co-localisation dans §2) et vérifier si les réponses suivent la position/récence des
distracteurs ; à défaut de gradient dose-réponse, ne pas conclure que la séparation améliore la
réponse du fait. Piste suivante : second modèle ou seconde graine et effectif supérieur, avec
contrôle de la troncature à 6144 jetons. Ligne de roadmap : R2.1 (suite n° 3 de
`reports/rapport-r21-gist.md`).
