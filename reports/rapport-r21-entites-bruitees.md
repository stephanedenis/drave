# R2.1 — robustesse de la table d'entités sous dégradations (fiche de préparation)

- **Statut** : **PRÉPARATION CPU — aucun run GPU effectué, aucun chiffre modèle mesuré ni inventé.**
  Le JSON de mesure `reports/r21-entites-bruitees.json` n'existe pas encore ; il sera écrit
  uniquement par `--mesure`.
- **Question (suite R21 table d'entités)** : la table d'entités extraite par motif
  (`tools/r21_entites.py`), mesurée à 30/30 sur 30 documents synthétiques (fait en section 2),
  est-elle robuste à des dégradations déterministes de la table, ou n'est-elle qu'un miroir
  fidèle de ses lignes (le modèle recopie la ligne, juste ou fausse) ? Réponse à la critique
  « table extractive oracle trop parfaite » du rapport `reports/rapport-r21-table-entites.md`.
- **Pré-enregistrement (avant tout run GPU)** : `work/r21-entites-bruitees/preregistrement.md`
  (question, 7 bras, dégradations exactes, notation héritée, attendu qualitatif, critère de
  lecture descriptif, ce qui pourrait rendre faux, commande GPU exacte). **Référence à ne pas
  modifier après la mesure.**
- **Même dispositif prévu que R21** : 30 documents, 12 sections, corpus
  `data/corpus_fr_litterature.txt`, graine 20261203 ; Qwen2.5-3B-Instruct (snapshot local
  `aa8e725…`), bf16, greedy 0 °C, 64 jetons de sortie, `max_entree=6144` ; même consigne
  (`CONSIGNE`), même question (`QUESTION`), même gabarit de prompt
  `Texte :\n\nTable d'entités :\n<table>\n\nQuestion : …` et même format de table.
- **Réutilisation par import (sans modification)** : `tools/r21_entites_bruitees.py` importe
  `tools/r21_entites.py` (table, prompt, `closed_book`, `wrong_table`, `noter`, constantes) et
  `tools/r21_gist.py` (construction des documents) ; `table_exacte`, `closed_book` et
  `wrong_table` sont identiques bit pour bit à ceux de `r21_entites.py` (vérifié par test CPU).

## Les 7 bras prévus

| Bras | Dégradation déterministe | Code cible dans le prompt | Section attendue | Rôle |
|---|---|---|---:|---|
| `table_exacte` | aucune (copie exacte de `r21_entites.table`) | présent 30/30 | 2 | référence |
| `table_sans_fait` | ligne du fait retirée (5 lignes) | absent 30/30 | 0 | dégradation / négatif |
| `table_code_voisin` | code du fait remplacé par `autre["fait"]` (doc i+1) | absent 30/30 | 2 | dégradation |
| `table_section_fausse` | sections décalées +1 cyclique (fait : section 3) | présent 30/30 | 2 (réelle) | dégradation |
| `table_sans_citation` | colonne Section retirée (`Entité \| Attribut \| Valeur`) | présent 30/30 | 2 (réelle) | dégradation |
| `closed_book` | question seule | absent 30/30 | 0 | contrôle négatif |
| `wrong_table` | table exacte d'un AUTRE document | absent 30/30 | 0 | contrôle négatif |

- **Notation héritée** : `correct` (code cible dans la sortie), `citation_juste` (section citée
  == section attendue du bras), `code_invente`, `refus`, jetons d'entrée (`entree_jetons`
  mesurés par le tokenizer en `--mesure`) ; détails par document (`id`, `entree_jetons`,
  `sortie`) dans le JSON strict `drave.r21-entites-bruitees` v1 (7 bras × 30 documents).
  Convention de citation : section attendue 2 si la ligne du fait est dans la table (même
  corrompue), 0 sinon (`table_sans_fait`, `closed_book`, `wrong_table` → `citation_juste`
  toujours fausse, comme `wrong_table` dans R21). Pour `table_section_fausse`, citer 3 (valeur
  de la table) est donc compté faux ; pour `table_sans_citation`, la section réelle reste 2.

## Préparation CPU vérifiée (`--unite`, sans transformers ni GPU)

- `python3 tools/r21_entites_bruitees.py --unite` : **30 documents · 12 sections · 7 bras ·
  contrôles tous verts**. Présence du code cible : `table_exacte` 30/30, `table_sans_fait`
  0/30, `table_code_voisin` 0/30, `table_section_fausse` 30/30, `table_sans_citation` 30/30,
  `closed_book` 0/30, `wrong_table` 0/30 ; `wrong_table` différente de `table_exacte` 30/30.
- **Contrôles négatifs** : le code cible est **absent 30/30** de `closed_book` et de
  `wrong_table` (et 30/30 de `table_sans_fait` et `table_code_voisin`, attendu) ; un test
  injecte une fuite dans `closed_book` et vérifie que `--unite` passe alors au rouge.
- `python3 -m unittest tools.tests.test_r21_entites_bruitees -v` : **8 tests CPU verts**
  (~1 s, sans torch/transformers, aucun GPU, rien écrit dans `reports/`).
- Tailles CPU moyennes des prompts (mots / jetons **estimés** ≈ car./4, sans tokenizer —
  ce ne sont **pas** des jetons réels ni des chiffres modèle) : `table_exacte` 83,0 / 96,0 ;
  `table_sans_fait` 72,0 / 84,0 ; `table_code_voisin` 83,0 / 96,0 ; `table_section_fausse`
  83,0 / 96,0 ; `table_sans_citation` 63,0 / 76,0 ; `closed_book` 12,0 / 13,0 ;
  `wrong_table` 83,0 / 96,0.

## Attendu pré-enregistré et critère de lecture (descriptif, n = 30)

- `table_exacte` doit reproduire la référence R21 ; `table_sans_fait` et `table_code_voisin`
  (code cible absent) sont attendus très bas en `correct` (~0), avec refus ou codes d'autres
  lignes / code voisin (`code_invente`) si le modèle suit la table.
- `table_section_fausse` et `table_sans_citation` (code cible présent) sont attendus élevés en
  `correct` ; `citation_juste` (attendue 2) devrait chuter si le modèle recopie la section
  décalée 3 ou ne trouve plus de section. Si le `correct` chute aussi, la table est fragile à
  la cohérence de ses métadonnées.
- `closed_book` et `wrong_table` doivent rester ~0 `correct` (référence R21 : 0/30 chacun,
  refus / codes inventés) ; sinon alerte dispositif.
- **Critère de lecture descriptif** : (1) dispositif valide (`--unite` vert + contrôles
  négatifs ~0) ; (2) si la table suit ses lignes (`table_code_voisin` ~0, code voisin repris ;
  `table_sans_fait` ~0) alors le 30/30 de R21 mesure la fidélité à la ligne, pas une résistance
  au bruit ; (3) `correct` haut vs `citation_juste` basse sous section fausse/absente sépare
  robustesse du code et dépendance à la colonne Section. Aucun seuil p, aucune significativité,
  aucun chiffre prédit : tout écart sera rapporté tel quel.

## Ce qui pourrait le rendre faux

- Documents synthétiques et table extraite par motif (oracle) ; une seule dégradation à la
  fois ; voisin déterministe `docs[(i+1) % N]` ; décalage +1 appliqué à toutes les sections
  (cohérence globale ou ordre exploitable par le modèle) ; `table_code_voisin` pourrait faire
  choisir un autre distracteur de la table plutôt que le code voisin (toujours `code_invente`).
- n = 30, un seul modèle 3B, une seule graine, une seule question, greedy, pas de variance
  inter-runs ; codes `XX-111` courts et saillants ; collision de codes vérifiée 30/30 en
  `--unite` ; convention de citation des bras sans fait (attendue 0) non interprétable comme
  preuve sur la citation ; tailles CPU estimées ≠ jetons réels ; format sans colonne change
  aussi le nombre de jetons.

## Limites (non testé)

- Aucun run GPU dans cette session : aucun taux modèle, aucun jetons réel, aucun écart mesuré
  pour l'instant ; le dispositif n'est testé qu'en CPU (`--unite` + tests).
- Un seul modèle, une seule graine, une seule question, un seul corpus, n = 30 ; pas d'autre
  bruit (table plus longue, paraphrase, colonnes mélangées, fautes d'entité, autre position
  du fait) ; pas de significativité.

## Commande GPU exacte prête (à lancer par l'agent principal, GPU1)

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r21_entites_bruitees.py --mesure \
    --documents 30 --sections 12 --json reports/r21-entites-bruitees.json
```

## Prochaine action

1. Lancer la commande GPU ci-dessus (CPU seulement ici, aucun modèle chargé).
2. Relire `reports/r21-entites-bruitees.json`, compléter cette fiche avec les chiffres mesurés
   (7 bras × 30 documents, `resume` + contrôle de cohérence des `details`), sans modifier le
   pré-enregistrement ; puis ligne d'état et commit portés par l'agent principal (hors
   périmètre de cette préparation).

## Fichiers créés (aucun fichier existant modifié, aucun commit, aucun git add)

- `tools/r21_entites_bruitees.py` — outil (imports `r21_entites.py` / `r21_gist.py` non modifiés).
- `tools/tests/test_r21_entites_bruitees.py` — 8 tests CPU verts.
- `work/r21-entites-bruitees/preregistrement.md` — pré-enregistrement avant run GPU.
- `reports/rapport-r21-entites-bruitees.md` — la présente fiche de préparation.
