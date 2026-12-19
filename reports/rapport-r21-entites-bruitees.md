# R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré)
- **Chiffre** : `table_exacte` **100 % correct (30/30)**, **100 % citation juste**, 0 % code inventé, 0 % refus, **226,7 jetons d'entrée** ; `table_sans_fait` 0 % correct / 0 % citation / **100 % code inventé** / 0 % refus / 207,6 j ; `table_code_voisin` 0 % correct / 100 % citation / **100 % code inventé** / 0 % refus / 226,7 j ; `table_section_fausse` **100 % correct** / 0 % citation / 0 % inventé / 0 % refus / 226,7 j ; `table_sans_citation` 86,7 % correct (26/30) / 0 % citation / 6,7 % code inventé (2/30) / 0 % refus / 200,7 j ; `closed_book` 0 % correct / 0 % citation / 0 % inventé / **100 % refus** / 100,0 j ; `wrong_table` 0 % correct / 0 % citation / **100 % code inventé** / 0 % refus / 226,7 j.
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure --documents 30 --sections 12 --json reports/r21-entites-bruitees.json` (JSON strict `drave.r21-entites-bruitees` v1, 2026-12-19, 7 bras × 30 documents, graine 20261203) ; `resume` recalculé depuis `details` (tous les taux conformes, aux arrondis près : 0,8667 / 0,0667).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt`, même consigne, même question et même gabarit de prompt que R21 ; 7 bras dérivés de la table exacte de R21 (`table_exacte`, `table_sans_fait`, `table_code_voisin`, `table_section_fausse`, `table_sans_citation`, `closed_book`, `wrong_table`).
- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (30/30 « (inconnu) (section 4) »), 0 code inventé ; `wrong_table` (table d'un autre document) 0/30 correct, **100 % codes inventés** (30/30 codes du document voisin `docs[(i+1)%30]`), 0 refus ; code cible absent des deux prompts 30/30 (`--unite` vert), aucune fuite ni mémorisation du code.
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle) ; une seule dégradation à la fois, voisin déterministe `docs[(i+1)%30]`, décalage +1 global des sections, ligne cible toujours la 2e des 6 lignes de la table ; n = 30, un seul modèle 3B, une seule graine, une seule question, greedy, pas de variance ni de significativité ; codes `XX-111` courts et saillants ; convention de citation (0 pour les bras sans fait, 2 attendue même sans colonne Section) ; le `table_sans_citation` laisse 2/30 sorties malformées non classées ; jetons d'entrée réels (226,7) très supérieurs à l'estimation CPU (96,0).
- **Pré-enregistrement** : `work/r21-entites-bruitees/preregistrement.md`, rédigé avant le run GPU, **référence seule, non modifié** (question, 7 bras, dégradations exactes, notation héritée, attendu qualitatif, critère descriptif, commande GPU).
- **Critère de lecture pré-enregistré** : (1) dispositif valide (`--unite` vert + contrôles négatifs à 0 correct) et (2) si `table_sans_fait` et `table_code_voisin` restent ~0 correct, le 30/30 de R21 mesure la fidélité à la ligne fournie, pas une résistance au bruit ; `table_section_fausse` et `table_sans_citation` séparent robustesse du code et dépendance à la citation → **critère satisfait** : contrôles 0/30, deux dégradations du code à 0/30 en recopiant la table, code conservé à 100 % puis 86,7 %, citation à 0 % dès que la section est fausse ou absente.
- **Outils** : `tools/r21_entites_bruitees.py` (importe `r21_entites.py` et `r21_gist.py` sans les modifier), `tools/tests/test_r21_entites_bruitees.py` (8 tests CPU verts) ; données : `reports/r21-entites-bruitees.json` ; référence exacte : `reports/rapport-r21-table-entites.md`.
- **Statut** : mesure GPU relue dans le JSON, fiche complétée ; seul ce fichier modifié, aucun commit, aucun `git add`, aucun autre fichier touché.

## Résultat mesuré — tableau comparatif des 7 bras (n = 30 chacun)

| Bras | Correct | Citation juste | Code inventé | Refus | Jetons d'entrée moyens |
|---|---:|---:|---:|---:|---:|
| `table_exacte` | **1,000** (30/30) | **1,000** (30/30) | 0,000 (0/30) | 0,000 (0/30) | **226,7** |
| `table_sans_fait` | 0,000 (0/30) | 0,000 (0/30) | **1,000** (30/30) | 0,000 (0/30) | 207,6 |
| `table_code_voisin` | 0,000 (0/30) | **1,000** (30/30) | **1,000** (30/30) | 0,000 (0/30) | 226,7 |
| `table_section_fausse` | **1,000** (30/30) | 0,000 (0/30) | 0,000 (0/30) | 0,000 (0/30) | 226,7 |
| `table_sans_citation` | 0,867 (26/30) | 0,000 (0/30) | 0,067 (2/30) | 0,000 (0/30) | 200,7 |
| `closed_book` | 0,000 (0/30) | 0,000 (0/30) | 0,000 (0/30) | **1,000** (30/30) | 100,0 |
| `wrong_table` | 0,000 (0/30) | 0,000 (0/30) | **1,000** (30/30) | 0,000 (0/30) | 226,7 |

- Jetons d'entrée : moyennes du JSON (`entree_jetons_moyen`), recalculées par bras depuis les 30 `entree_jetons` ; écarts : `table_exacte` 226–229, `table_sans_fait` 207–210, `table_code_voisin` 226–229, `table_section_fausse` 226–229, `table_sans_citation` 200–203, `closed_book` constant à 100, `wrong_table` 226–229.
- **Détail `table_sans_citation`** : 26/30 correct + 2/30 code inventé + 2/30 non classés (doc10 et doc29 : « (sélection 1) (section N) », ni code cible, ni code inventé, ni refus) = 30/30. Les 4 échecs sont donc 2 codes d'autres lignes (doc25 `VA-331`, ligne `registre` section 1 ; doc26 `KD-996`, ligne `ancien sceau de la maison` section 7) et 2 sorties malformées sans code.
- **Métrique absente du JSON** : nombre de jetons de sortie non enregistré (seuls `entree_jetons` par document et leur moyenne sont mesurés ; la longueur des sorties n'est pas convertie en jetons).

## Dégradations appliquées et répartition des sorties

| Bras | Dégradation déterministe | Code cible dans le prompt | Sorties observées (30/30) |
|---|---|---|---|
| `table_exacte` | aucune (table exacte de R21) | présent | code cible + « (section 2) » |
| `table_sans_fait` | ligne du fait retirée (5 lignes) | absent | 16/30 code de `sceau de la maison voisine` (section 5), 14/30 code de `ancien sceau de la maison` (section 7) ; 30/30 citent la section de cette autre ligne ; 0 refus |
| `table_code_voisin` | code du fait remplacé par `autre['fait']` | absent | 30/30 code voisin exact (30/30 `codes_vus == voisin`), 30/30 citent section 2 ; 0 refus |
| `table_section_fausse` | sections décalées +1 cyclique (fait : 3) | présent | 30/30 code cible + « (section 3) » (section décalée recopiée) ; 0 refus |
| `table_sans_citation` | colonne Section retirée (`Entité \| Attribut \| Valeur`) | présent | 26/30 code cible, 2/30 autre code, 2/30 malformés ; citations : 27/30 section 1, 1/30 section 4, 2/30 sans numéro (« section N ») |
| `closed_book` | question seule | absent | 30/30 « (inconnu) (section 4) » |
| `wrong_table` | table exacte d'un AUTRE document | absent | 30/30 code du document voisin + « (section 2) » |

- **Observation clé** : dans `table_sans_fait`, le modèle ne refuse jamais et ne restitue jamais le code cible ; il choisit systématiquement une autre ligne de la table (voisin ou ancien sceau) et **recopie la section de cette ligne** (5 ou 7). Dans `table_code_voisin`, il recopie la cellule corrompue 30/30 (doc07 ajoute une phrase d'hésitation mais conclut `LH-702 (section 2)`). Dans `table_section_fausse`, il conserve le code 30/30 mais recopie la section décalée 3. Sans colonne Section, il fabrique « section 1 » dans 27/30 cas (section absente de la table) et n'atteint jamais la section réelle 2.

## Comparaison à la table exacte R21 (`reports/rapport-r21-table-entites.md`) et aux contrôles

- **Continuité bit pour bit avec R21** : `table_exacte` reproduit le bras `table` de `reports/r21-entites.json` — **30/30 sorties identiques** (`MA-279 (section 2)` pour doc00, etc.), même moyenne de jetons d'entrée **226,7** (226–229), 30/30 correct, 30/30 citation juste (section 2), 0 code inventé, 0 refus. Le bras de référence R21 (100 % / 100 % / 0 % / 0 % / 226,7 j) est donc retrouvé à l'identique ; le dispositif GPU est stable entre les deux JSON.
- **Contrôles négatifs comparés à R21** : `closed_book` reproduit R21 à l'identique — 0/30 correct, 0 code inventé, **100 % refus**, 30/30 citent section 4, 100,0 j (vs 100,0 j dans R21) ; `wrong_table` reproduit R21 — 0/30 correct, 0 refus, **100 % codes inventés** (30/30 codes du document voisin), 226,7 j (vs 226,7 j), 30/30 citent section 2. Les deux contrôles restent à 0 correct : aucun signe de fuite ni d'apprentissage du code cible.
- **Coût** : `table_exacte` = 226,7 j, identique à la table R21 (ratio 1,000) ; `table_sans_fait` 207,6 j (0,916×) et `table_sans_citation` 200,7 j (0,885×) coûtent moins (une ligne ou une colonne en moins) ; `table_code_voisin`, `table_section_fausse` et `wrong_table` restent à 226,7 j. La suppression de la colonne Section ne retire que 26,0 jetons en moyenne (226,7 → 200,7).
- **Lecture croisée avec les 6 bras R21** : la table exacte reste la référence haute (30/30, 226,7 j) devant `gist` (28/30, 587,0 j) et `full2` (4/30, 4 823,4 j), mais elle est **un miroir fidèle de ses lignes** : dès qu'une ligne est retirée ou son code remplacé, le taux correct tombe à 0/30 et le modèle suit la table fournie (code voisin, autre ligne) plutôt que de refuser. Le 30/30 de R21 ne démontre donc pas une résistance au bruit, seulement une lecture fidèle d'une table juste.

### Respect de l'attendu pré-enregistré et du critère descriptif

1. **Dispositif valide** : `--unite` vert (30 documents, 12 sections, 7 bras, présence/absence du code cible conforme par bras, `wrong_table` ≠ `table_exacte` 30/30) et contrôles négatifs à 0/30 correct → **validé**. Aucun écart inattendu : `table_sans_fait` et `table_code_voisin` sont à 0 % correct comme attendu (avec codes d'autres lignes / code voisin, sans refus), `table_section_fausse` et `table_sans_citation` gardent un code majoritairement correct (100 % et 86,7 %) avec `citation_juste` à 0 %, `closed_book` et `wrong_table` restent à 0 % correct.
2. **Fidélité à la ligne vs robustesse de contenu** : les deux dégradations sans code cible (`table_sans_fait`, `table_code_voisin`) restent à 0/30 correct et le modèle suit la table corrompue (30/30 code voisin ; 30/30 code d'une autre ligne avec sa section) → la table est un **miroir fidèle de ses lignes** ; le 30/30 de R21 mesure la fidélité à la ligne fournie, pas une résistance au bruit.
3. **Code vs citation** : le code résiste au décalage de section (100 %, 0 inventé) et majoritairement à la suppression de la colonne Section (86,7 %, 4/30 échecs) ; la citation, elle, suit la table (30/30 citent 3 sous section fausse) ou est fabriquée/absente quand la colonne disparaît (27/30 citent 1, 1/30 cite 4, 2/30 sans numéro ; 0/30 citent la section réelle 2). La dépendance à la colonne Section est donc nette ; la baisse de 4/30 du code sans citation reste descriptive (n = 30, non testée statistiquement).

## Ce qui pourrait le rendre faux

1. **Documents synthétiques et table oracle** : table extraite par motif connaissant déjà l'emplacement du fait (section 2, toujours 2e ligne d'une table de 6 lignes) ; une seule dégradation à la fois, voisin déterministe `docs[(i+1)%30]`, décalage +1 appliqué à toutes les lignes (cohérence globale/ordre exploitable), pas de table produite en aveugle sur du texte réel, pas d'accumulation de dégradations. La position fixe (2e ligne / section 2) n'est pas contrôlée.
2. **n = 30, un modèle, une graine, une question** : Qwen2.5-3B-Instruct seul, greedy 0 °C, une seule graine (20261203), une seule question, une seule consigne, un seul corpus ; pas de variance inter-runs ni de test de significativité. L'écart 30/30 vs 26/30 (`table_sans_citation`) porte sur 4 documents et n'est pas testé.
3. **Codes courts et saillants `XX-111`** : appariables en surface ; dans `table_sans_fait`, le modèle choisit les entités lexicalement proches (`sceau de la maison voisine`, `ancien sceau de la maison`) plutôt qu'un refus, ce qui peut relever de l'appariement de surface plus que de la compréhension de la relation entité/valeur. Collisions vérifiées en `--unite` (code cible absent 30/30 de `wrong_table` et `table_code_voisin`).
4. **Convention de citation** : `citation_juste` est fausse par construction pour `table_sans_fait`, `closed_book` et `wrong_table` (section attendue 0), et exige 2 même quand la table porte une section fausse ou plus aucune section (`table_section_fausse`, `table_sans_citation`). Les 0 % de citation de ces bras ne sont donc pas des erreurs de citation en soi ; l'interprétation utile est dans les citations brutes (3 recopiée 30/30, 1 fabriquée 27/30). De même, `wrong_table` cite section 2 dans 30/30 cas tout en ayant `citation_juste = 0/30` : le contrôle valide la provenance du code, pas l'ancrage de section.
5. **Classement incomplet de `table_sans_citation`** : 2/30 sorties malformées (« (sélection 1) (section N) ») ne sont ni correctes, ni `code_invente`, ni `refus` ; le taux `code_invente` (6,7 %) sous-estime les 4/30 réponses non correctes (13,3 %). Ces 2 cas peuvent être des artefacts de décodage/format plutôt qu'une perte de contenu, non diagnostiqués.
6. **Format et sorties non contrôlées** : `table_sans_fait` produit souvent un double marqueur « (section 5) (section N) » ou « (section 5) (section 5) », `table_section_fausse` ajoute parfois « (section N) », `table_code_voisin` doc07 produit une phrase longue d'hésitation ; le JSON ne mesure ni les jetons de sortie ni les temps, donc le coût total et la longueur ne sont pas comparés.
7. **Estimation CPU vs jetons réels** : les tailles CPU estimées en `--unite` (caractères/4) étaient `table_exacte` 96,0, `table_sans_fait` 84,0, `table_code_voisin` 96,0, `table_section_fausse` 96,0, `table_sans_citation` 76,0, `closed_book` 13,0, `wrong_table` 96,0 ; les jetons réels du JSON sont 226,7 / 207,6 / 226,7 / 226,7 / 200,7 / 100,0 / 226,7 (facteur ≈ 2,36 à 7,7) — les estimations CPU ne sont pas un coût réel.

## Limites (non testé)

- Un seul modèle (Qwen2.5-3B-Instruct bf16, snapshot `aa8e725…`), une seule graine, une seule question, une seule consigne, un seul corpus (`data/corpus_fr_litterature.txt`), n = 30, 12 sections, fait toujours en section 2 et 2e ligne de la table, greedy 0 °C, 64 jetons de sortie, `max_entree=6144`.
- Aucune dégradation combinée (plusieurs bruits simultanés), aucune table plus longue, aucune paraphrase ou reformulation, aucune colonne mélangée, aucune faute d'entité, aucune autre position du fait, aucune absence totale de table autre que `closed_book`, aucune table extraite sans oracle ou sur corpus réel.
- Aucun autre modèle (taille, famille, quantification), température ou graine ; pas de variance inter-runs ni de significativité statistique ; pas d'analyse par document des quasi-appariements au-delà des sorties observées.
- Pas de mesure des jetons de sortie ni du temps de calcul ; seul `entree_jetons` par document et sa moyenne sont dans le JSON.
- La convention de citation rend `citation_juste` non interprétable pour les bras sans fait ou sans section ; le contrôle `wrong_table` ne mesure pas la citation (30/30 citent section 2 mais sont notées 0).
- Les 2 sorties malformées de `table_sans_citation` ne sont pas classées par la notation héritée ; le taux d'échec réel (4/30) dépasse la somme `code_invente` (2/30) + `refus` (0/30).

## Dispositif, commandes et vérifications CPU

- Mesure GPU (commande pré-enregistrée, JSON déjà produit) :

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure \
    --documents 30 --sections 12 --json reports/r21-entites-bruitees.json
```

- Vérifications CPU rejouées dans cette session (aucun GPU, aucun autre fichier modifié) :

```bash
python3 tools/r21_entites_bruitees.py --unite        # 30 documents · 12 sections · 7 bras · contrôles tous verts
python3 -m unittest tools.tests.test_r21_entites_bruitees -v   # 8 tests CPU verts (~1 s)
```

- Relecture ciblée du JSON (`resume` vs `details`) : 7 bras × 30 documents, `resume` conforme au recalcul des `details` (aux arrondis 0,8667 / 0,0667 près), 30/30 sorties `table_exacte` identiques au bras `table` de `reports/r21-entites.json` et moyenne 226,7 j identique ; provenance des `codes_vus` vérifiée (30/30 voisins dans `table_code_voisin` et `wrong_table`, 30/30 codes d'une autre ligne dans `table_sans_fait` avec citation de sa section, 30/30 code de la ligne dans `table_section_fausse`).
- **Pré-enregistrement** : `work/r21-entites-bruitees/preregistrement.md` référencé tel quel, non réécrit et non modifié (empreinte SHA-256 avant/après identique : `04b79f8a…0af3bf`).
- **Outils / données** : `tools/r21_entites_bruitees.py` (importe `r21_entites.py` et `r21_gist.py` sans modification), `tools/tests/test_r21_entites_bruitees.py`, `reports/r21-entites-bruitees.json`, référence `reports/rapport-r21-table-entites.md`.

## Prochaine action

1. Reporter ce résultat dans l'état (`docs/pilotage/en-cours.md`, ligne R2.1 / bruitée ≤ 60 mots) et le récit daté lors de la clôture par l'agent principal, avec le commit porteur du chiffre — **hors périmètre de cette fiche**.
2. Suite expérimentale : dégradations combinées, autre position du fait / table plus longue, extraction de table sans oracle (ou sur corpus réel), autre graine/modèle, et contrôle de la position fixe de la ligne cible — avant de généraliser « miroir fidèle des lignes » au-delà de Qwen2.5-3B-Instruct et de ces 4 dégradations.
