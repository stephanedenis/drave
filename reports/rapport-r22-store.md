# R2.2 — mémoire épisodique bornée et relecture : préparation et pré-enregistrement

> **Ligne de roadmap** : **R2.2** · **Date** : 2026-12-18 · **Statut** : préparation CPU verte,
> **mesure GPU non exécutée** (aucun chiffre modèle dans cette fiche ; elle précède le run).
> **Fiche amont** : `docs/pilotage/backlog/R22-memoire-episodique.md` · **Suite R21** :
> [`rapport-r21-gist.md`](rapport-r21-gist.md), `tools/r21_gist.py` importé **sans modification**.
> **Pré-enregistrement** : [`../work/r22-store/preregistrement.md`](../work/r22-store/preregistrement.md).
> **Outils** : [`../tools/r22_store.py`](../tools/r22_store.py),
> [`../tools/tests/test_r22_store.py`](../tools/tests/test_r22_store.py).
> **JSON de mesure** : `reports/r22-store.json` (réservé à `--mesure`, pas encore produit).
> **Fiche de résultat finale attendue par le backlog** : `rapport-r22-memoire-episodique.md` (à écrire
> après la mesure GPU) ; ce fichier est la **fiche de préparation**.

## 1. Ce qui est prêt

Un **magasin épisodique borné** (`MagasinR22`) et six bras comparatifs sur les **30 documents
synthétiques R21** (12 sections, fait en section 2, 5 distracteurs dont 2 quasi-appariements),
avec Qwen2.5-3B-Instruct bf16 greedy 64 jetons prévu en mesure (GPU1).

- **Régions** = phrases des sections (découpage R21 `(?<=[.!?])\s+`). Chaque région ne stocke que
  `doc_id`, `section`, `offset`, `longueur`, `empreinte` SHA-256, `etat`, `resume` (4 mots-clés) et
  nombre de jetons : **aucun texte de document dans le magasin**.
- **Index inversé** borné (`terme -> {region_id: tf}`), BM25 (k1=1,2 ; b=0,75 ; mots vides FR,
  codes `MA-279` en un jeton, apostrophes séparées), **scopé au `doc_id` courant** ; égalités
  départagées par l'ordre du document.
- **Bornes** : `capacite_docs = 4` ET `capacite_regions = 640` ; éviction **LRU** par défaut,
  **FIFO** aussi implémentée/testée ; **chaque accès est tracé** (journal borné à 4 096 entrées,
  compteur total conservé ; entrées : `ingerer`, `interroger`, `relire`, `eviction`,
  `empreinte_ko`).
- **Relecture** : résolution `offset`/`longueur` dans la source du lecteur puis **vérification de
  l'empreinte SHA-256** (une source altérée lève `ErreurEmpreinte`).
- **Bras** : `relecture` (magasin borné + région récupérée), `sans_store` (question seule),
  `store_aleatoire` (région aléatoire du document), `store_oracle` (section 2, section du fait),
  `closed_book` (question seule, prompt identique à `sans_store`), `full2` (document entier).
  Les prompts portent « Section N. » pour rendre la citation mesurable.
- **Notation** héritée de R21 : correct (code vrai dans la sortie), citation juste, code inventé,
  refus, jetons d'entrée ; citation attendue = section de la région fournie (`relecture`,
  `store_aleatoire`), section 2 (`full2`, `store_oracle`), `False` sans texte.
- **JSON strict** (`allow_nan=False`, constantes non finies refusées) en mesure ; `--unite --json`
  est un dry-run explicite vers un chemin fourni, jamais `reports/r22-store.json` par défaut.

## 2. Contrôles CPU déterministes (`--unite`, sans torch/transformers)

Résultats **réels** de `python3 tools/r22_store.py --unite` (2026-12-18 ; ce ne sont pas des
chiffres de modèle) :

- **30 documents** R21, 12 sections, fait en section 2 : 30/30 ; **3 910 phrases** régions,
  **disjointes**, couverture du texte complète, **empreintes SHA-256 valides** (30/30).
- **Magasin borné sur 50 documents simulés** : max **4 documents / 630 régions** (bornes 4/640),
  **46 évictions**, aucun dépassement, document courant relisible, premier document évincé
  injoignable, **aucun texte stocké**.
- **Éviction** : FIFO évince `doc0` après accès, LRU garde `doc0` et évince `doc1` ; borne N=200
  testée séparément (max ≤ 200, évictions > 0).
- **Récupération CPU** : **30/30 = 1,000** (seuil pré-enregistré **X = 0,80**) — la région
  récupérée contient le code vrai.
- **Contrôles négatifs** : `sans_store` et `closed_book` sans code (prompts identiques) ;
  `store_aleatoire` 0/30 région contenant le fait ; `store_oracle` et `full2` 30/30 ; oracle plus
  long et distinct de la relecture ; magasin vide refuse ; empreinte altérée refusée ; même région
  relue deux fois identique.
- **Coûts proxy (caractères moyens du prompt)** : `relecture` **116**, `sans_store`/`closed_book`
  **51**, `store_aleatoire` **234**, `store_oracle` **1 364**, `full2` **16 595** — la relecture
  coûte environ le prix d'une phrase, pas d'une section ni du document.
- **Tests CPU** : `python3 -m unittest tools.tests.test_r22_store -v` → **11 tests OK** (~8,6 s),
  aucun import de torch/transformers (vérifié en sous-processus).

## 3. Critères pré-enregistrés (dans `work/r22-store/preregistrement.md`, avant run GPU)

- Récupération CPU (déterministe) ≥ **0,80** ; bornes `max_docs ≤ 4`, `max_regions ≤ 640`,
  évictions, FIFO/LRU distincts, régions disjointes et empreintes valides.
- Critère principal (GPU) : `relecture.correct ≥ 0,60`, et `relecture - closed_book ≥ 0,30`,
  `relecture - store_aleatoire ≥ 0,30`.
- Contrôle oracle : `store_oracle.correct ≥ relecture.correct` (borne haute ; sinon alerte) ;
  `relecture - full2` rapporté.
- Coût : `relecture.entree_jetons_moyen < 0,25 × full2` et `< 0,50 × store_oracle`.
- Alerte : `closed_book.correct > 0,10` (fuite), `relecture ≤ store_aleatoire`, récupération
  < 0,80, borne dépassée. Tous les documents et toutes les sorties sont écrits dans le JSON.

## 4. Commande GPU exacte (prête, non lancée ici)

```bash
CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json
```

## 5. Ce qui pourrait le rendre faux

1. Documents synthétiques, une seule question : la phrase du fait est la plus courte des trois
   mentions de l'entité (les quasi-appariements ajoutent « voisine » ou « ancien »), ce qui
   avantage BM25 par longueur ; un corpus ou des distracteurs de même longueur changeraient le
   résultat.
2. Retrieval purement lexical (BM25), sans sémantique, scopé au `doc_id` courant ; en interrogation
   globale les 30 épisodes partagent la même entité et le même type de code.
3. Région = phrase : coût faible et désambiguïsation facile ; une région = section entière
   changerait coût et réponse.
4. Une seule graine, greedy 64 jetons, un seul modèle (3B) : citation et refus sont des effets du
   modèle ; `store_oracle` peut plafonner et masquer l'écart avec `relecture`.
5. Le magasin ne garde aucun texte : il dépend des offsets et de l'empreinte SHA-256 de la
   source ; une source modifiée est refusée, pas corrigée.
6. n = 30, codes saillants `[A-Z]{2}-\d{3}` : la tâche reste un appariement de motif ; les
   quasi-appariements limitent la fuite de surface sans garantir une lecture sémantique.

## 6. Limites (non testé)

- **Aucune mesure GPU exécutée** : pas de chiffre modèle, pas de conclusion sur Qwen2.5-3B.
- Pas de store multi-questions, pas de mise à jour d'état entre lectures (R06), pas de gist appris.
- « 50 documents bornés » = simulation CPU de 50 documents **synthétiques R21**, pas 50 documents
  réels ; cap `capacite_docs=4` effectif, cap `capacite_regions=640` testé séparément à 200.
- `sans_store` et `closed_book` ont un prompt identique (conservés tous deux pour la liste de bras
  demandée) ; la citation n'est mesurée que quand le prompt porte « Section N. ».

## 7. Prochaine action

Lancer la commande GPU exacte du § 4 (GPU1), lire le JSON strict, puis écrire la fiche de résultat
finale `reports/rapport-r22-memoire-episodique.md` avec chiffres mesurés, contrôle négatif et
limites, et mettre à jour la ligne R2.2 (hors de ce lot : aucun fichier existant modifié, aucun
commit).
