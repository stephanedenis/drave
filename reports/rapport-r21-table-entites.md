# R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré)

- **Chiffre** : bras `table` — **100 % correct (30/30)**, **100 % citation juste** (section 2), 0 % code inventé, 0 % refus, **226,7 jetons d'entrée en moyenne** ; contre `gist` 93,33 % / 90 % / 0 % / 3,33 % / 587,0 et `full2` 13,33 % / 10 % / 86,67 % / 0 % / 4 823,4 ; ratio d'entrée `table/full2` = **0,047** (4,7 %).
- **Mesure** : `CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure --documents 30 --sections 12 --json reports/r21-entites.json` (JSON `drave.r21-entites` v1, 2026-12-18, 6 bras × 30 documents, graine 20261203). Le JSON ne contient pas de jetons de sortie : seul `entree_jetons_moyen` est mesuré, la métrique de jetons de sortie est **nommée manquante** (non inventée).
- **Dispositif** : Qwen2.5-3B-Instruct bf16 local (snapshot `aa8e725…`), greedy 0 °C, 64 jetons de sortie, `max_entree=6144`, 30 documents synthétiques, 12 sections, corpus `data/corpus_fr_litterature.txt` ; 6 bras `table`, `table_plus_derniere`, `gist`, `full2`, `closed_book`, `wrong_table`.
- **Contrôle négatif** : `closed_book` (question seule) 0/30 correct, **100 % refus** (tous citent section 4), 0 % code inventé ; `wrong_table` (table d'un autre document) 0/30 correct, **100 % codes inventés** (codes de l'autre document), 0 % refus ; code cible absent des deux prompts (30/30 vérifié en `--unite`).
- **Ce qui pourrait le rendre faux** : documents synthétiques et table extraite par motif (oracle de l'emplacement du fait) ; n = 30, un seul modèle 3B, une seule graine, une seule question ; codes saillants `XX-111` appariables en surface ; `full2` plafonné à 6144 jetons sur 3/30 documents (troncature possible) ; citation de `wrong_table` notée avec section attendue 0, donc toujours fausse alors que 30/30 sorties citent « section 2 » ; format de table fragile (`table_plus_derniere` perd 3/30 en omettant le code, tout en citant section 2) ; jetons réels du JSON (226,7) très supérieurs à l'estimation CPU (96,0).
- **Pré-enregistrement** : `work/r21-entites/preregistrement.md` (copie `work/r21-entites/pre-registration.md`), rédigé avant le run GPU, **référence seule, non modifié**.
- **Critère de lecture pré-enregistré** : `table` ≥ `gist` en réponses exactes ET ratio `table/full2` ≪ 1 ET contrôles négatifs ~0 % → **critère satisfait** (100 % ≥ 93,33 % ; 0,047 ; 0/30 aux deux contrôles).
- **Outils** : `tools/r21_entites.py` (importe `r21_gist.py` sans le modifier), `tools/tests/test_r21_entites.py` ; données : `reports/r21-entites.json`.
- **Statut** : mesure GPU relue dans le JSON, fiche complétée ; aucun commit, aucun autre fichier modifié.

## Résultat mesuré — tableau comparatif des 6 bras (n = 30 chacun)

| Bras | Correct | Citation juste | Code inventé | Refus | Jetons d'entrée moyens |
|---|---:|---:|---:|---:|---:|
| `table` | **1,000** (30/30) | **1,000** (30/30) | 0,000 | 0,000 | **226,7** |
| `table_plus_derniere` | 0,900 (27/30) | 1,000 (30/30) | 0,000 | 0,000 | 601,3 |
| `gist` | 0,933 (28/30) | 0,900 (27/30) | 0,000 | 0,033 (1/30) | 587,0 |
| `full2` | 0,133 (4/30) | 0,100 (3/30) | 0,867 (26/30) | 0,000 | 4 823,4 |
| `closed_book` | 0,000 (0/30) | 0,000 (0/30) | 0,000 | 1,000 (30/30) | 100,0 |
| `wrong_table` | 0,000 (0/30) | 0,000 (0/30) | 1,000 (30/30) | 0,000 | 226,7 |

- Jetons d'entrée : moyennes du JSON (`entree_jetons_moyen`) ; `table` varie de 226 à 229, `table_plus_derniere` de 445 à 820, `gist` de 375 à 871, `full2` de 3 724 à 6 144, `closed_book` constant à 100, `wrong_table` de 226 à 229.
- **Métrique manquante dans le JSON** : nombre moyen de jetons de sortie (non enregistré ; les longueurs de `sortie` en caractères sont présentes par document mais ne sont pas des jetons — non converties ici).

## Comparaison table vs gist vs full2

- **`table` bat `gist`** sur les réponses exactes (30/30 vs 28/30), la citation juste (30/30 vs 27/30) et le coût d'entrée (226,7 vs 587,0 jetons, soit **2,59× moins** de jetons ; `table/gist` = 0,386).
- **`table` bat `full2`** massivement : 30/30 vs 4/30 correct, 0 vs 26/30 codes inventés, et **4,7 %** des jetons d'entrée (`table/full2` = 0,047 ; `gist/full2` = 0,122).
- **`table_plus_derniere`** coûte 601,3 jetons (1,02× `gist`, 12,5 % de `full2`) et perd 3/30 réponses : sorties `doc08` « (section 2) », `doc10` et `doc17` « section 2 (section N) » — le code n'est pas donné mais la citation est juste, ce n'est pas un refus (`refus=false`).
- **Échecs `gist`** : `doc19` « (section 2) » sans code (même mode que `table_plus_derniere`) ; `doc27` refus « inconnu (section 12) » ; `doc28` et `doc29` code correct mais cité en section 12 (citation fausse). 0 code inventé en `gist`.
- **Lecture** : la table compacte (entité / attribut / valeur / section) est ici le meilleur format de mémoire testé ; ajouter la dernière section dégrade (27/30) sans apporter l'information (fait en section 2), ce qui pointe la sensibilité au format/consigne plutôt que l'information.

## Contrôles négatifs

- **`closed_book` (question seule, sans texte)** : 0/30 correct, 0 code inventé, 100 % de refus (« inconnu » avec citation section 4) → le modèle ne restitue pas le code de mémoire et ne fabrique pas de code sans table.
- **`wrong_table` (table d'un autre document)** : 0/30 correct, 0 refus, **100 % de codes inventés** — les sorties reprennent le code présent dans la table fournie (`doc00` → `VE-675 (section 2)`, `doc01` → `PE-382 (section 2)`) → le modèle suit la table fournie et n'a pas appris / deviné le code cible.
- **Limite de notation de `wrong_table`** : le pré-enregistrement note sa citation avec section attendue 0, d'où `citation_juste = 0/30` ; or 30/30 sorties citent « section 2 ». Cette valeur négative ne prouve rien sur la citation en elle-même : le contrôle valide la provenance du **code**, pas l'ancrage de la section.

## Ce qui pourrait le rendre faux

1. **Documents synthétiques et table oracle** : la table est extraite par motif et connaît déjà l'emplacement du fait (section 2) ; elle bénéficie d'une extraction oracle, pas d'un pipeline de table en aveugle. Le résultat ne dit pas qu'une table produite automatiquement sur du texte réel atteindrait 30/30.
2. **n = 30, un modèle, une graine, une question** : pas d'intervalle de confiance ni de répétition ; 30/30 vs 28/30 (`gist`) est un écart de 2 documents, non testé statistiquement ; une seule graine (20261203), un seul Qwen2.5-3B-Instruct, greedy 0 °C, une seule question et un seul corpus.
3. **Codes saillants et appariables** : les codes `XX-111` sont courts et saillants ; un appariement de surface suffit peut-être, sans compréhension de la relation entité/valeur. Les quasi-appariements (« sceau de la maison voisine », « ancien sceau de la maison ») ne sont pas analysés document par document ici.
4. **`full2` pénalisé par la troncature** : 3/30 prompts `full2` atteignent le plafond `max_entree=6144` (max 6 144), donc une partie de l'écart `table` vs `full2` peut venir de la perte de contexte et non du format. `full2` reste le seul bras avec 86,7 % de codes inventés.
5. **Format et consigne peu robustes** : `table_plus_derniere` échoue 3 fois en citant « section 2 » sans code ; le format de table introduit une forme inconnue du modèle, et la citation `(section N)` est mal suivie chez `gist` (3/30 citation fausse, dont 2 codes corrects cités section 12) et `table_plus_derniere` (sorties « section 2 (section N) »). Le 30/30 de `table` est donc fragile à la consigne de sortie.
6. **Estimation CPU vs jetons réels** : les tailles pré-enregistrées en `--unite` (caractères/4) étaient `table` 96,0 et `table_plus_derniere` 414,6 ; le JSON mesure 226,7 et 601,3 jetons réels — l'écart (facteur ≈ 2,4 et 1,45) montre que les estimations CPU ne doivent pas servir de coût réel. Le ratio `table/full2` réel (0,047) reste toutefois très largement favorable.
7. **Métrique de sortie absente** : les jetons de sortie ne sont pas dans le JSON ; le coût total (entrée + sortie) et la longueur des réponses ne sont pas comparés quantitativement, même si les sorties différentes suggèrent des réponses plus courtes en `table`.

## Limites (non testé)

- Aucun autre modèle, taille, famille, quantification, température ou graine ; pas de variance inter-runs.
- Un seul corpus (`data/corpus_fr_litterature.txt`), une seule question, 12 sections, fait toujours en section 2 ; pas de généralisation à d'autres positions, d'autres entités ou à l'absence du fait dans la table.
- Table extractive oracle ; pas de test avec table bruitée, incomplète, plus longue, ou générée automatiquement sur corpus réel.
- Pas de test de lecture multi-sauts, de paraphrase de la table ou de changement de format de table.
- La citation de `wrong_table` est notée avec section attendue 0 (convention pré-enregistrée) ; le contrôle ne mesure pas la citation.
- Pas de mesure des jetons de sortie ni du temps de calcul ; comparaison faite sur `entree_jetons_moyen` seulement.
- Aucune analyse de significativité (n = 30) ni de contrôle par document des quasi-appariements.

## Commandes

```bash
python3 tools/r21_entites.py --unite
python3 -m unittest tools.tests.test_r21_entites -v
# Commande ayant produit le JSON mesuré (pré-enregistrée, GPU) :
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites.py --mesure \
    --documents 30 --sections 12 --json reports/r21-entites.json
```

Vérification de lecture du JSON (CPU) : `python3 -c` ciblé sur `resume` et `details` — 6 bras × 30 documents, totaux conformes aux taux du `resume` (30/30, 27/30, 28/30, 4/30, 0/30, 0/30 correct).

## Prochaine action

1. Reporter ce résultat dans l'état (ligne R2.1 / `en-cours` ≤ 60 mots) et le récit daté lors de la clôture par l'agent principal, avec le commit-porteur du chiffre — **hors périmètre de cette fiche**.
2. Suite n° 3 : concurrents éloignés (prévue au pré-enregistrement), ou test de robustesse de la table (table bruitée / extraite sans oracle, autre graine, autre modèle) avant de conclure au format de mémoire.
