# R2.2 — Mémoire épisodique et relecture, 2e graine 20261204 : fiche de résultat
- **Chiffre** — Relecture : **96,7 % correct et 96,7 % citation juste (29/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `closed_book` : 0 % correct, 100 % refus ; `store_aleatoire` : 0 % correct, 93,3 % citation, 3,3 % code inventé, 96,7 % refus ; `store_oracle` : **93,3 % correct (28/30)**, 70,0 % citation ; `full2` : 6,7 % correct, 93,3 % code inventé, **4 823,6 jetons d'entrée**. **Verdict pré-enregistré : positif** (relecture 96,7 % ≥ 80 %, `sans_store` 100 % refus). Écarts graine 1 → graine 2 : relecture 100 % → 96,7 % (1 item, `doc26`), oracle 96,7 % → 93,3 % (1 item, `doc24` ; `doc27` échoue encore), `full2` 13,3 % → 6,7 % (2 items), `store_aleatoire` 0 % → 3,3 % de code inventé (`doc11`).
- **Mesure** — Commande pré-enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --graine 20261204 --jetons 64 --max-entree 6144 --json reports/r22-store-seed2.json` (conditions par défaut, K=4/N=640 LRU) → JSON strict `reports/r22-store-seed2.json` (`drave.r22-store` v1, 2026-12-19, 6 bras × 30 documents) ; contrôle ciblé : les 180 lignes de détail recalculées concordent avec `resume`, aucun `NaN`/`Infinity`, contrôles CPU portés par le JSON identiques à la graine 1.
- **Dispositif** — 30 documents synthétiques R21 (12 sections, fait en §2), Qwen2.5-3B-Instruct bf16, greedy, 64 jetons de sortie, entrée max 6144, graine 20261204, GPU1 ; magasin borné 4 documents / 640 régions (359 à l'état final), LRU, métadonnées + index inverse sans texte, BM25 (k1 = 1,2 ; b = 0,75) scopé au `doc_id` courant ; six bras : `relecture`, `sans_store`, `store_aleatoire`, `store_oracle`, `closed_book`, `full2`.
- **Contrôle négatif** — `sans_store` et `closed_book` : 0/30 correct, 30/30 refus (aucune fuite) ; `store_aleatoire` : 0/30 correct, 0/30 région contenant le fait, 28/30 citations justes mais 1/30 code inventé (`doc11`, `KC-461 (section 7)`) et 29/30 refus ; `full2` : 2/30 correct seulement (`doc06`, `doc16`), 28/30 codes inventés ; contrôles magasin : magasin vide refusé, empreinte altérée refusée, premier document évincé injoignable.
- **Ce qui pourrait le rendre faux** — Documents synthétiques et une seule question ; avantage BM25 de longueur (phrase du fait la plus courte) ; région = phrase ; retrieval lexical scopé au `doc_id` ; n = 30 ; un seul modèle 3B ; deux graines seulement, dont les écarts portent sur 1 à 2 items ; magasin propre non bruité ; pas de distracteurs iso-longueur, de question multi-sections ni de corpus réel.
- **Tableau comparatif** — Six bras, 30 documents par bras ; résultats graine 2 au § 1, comparaison graine 1 → graine 2 au § 2 ; fiche graine 1 référencée sans réécriture : [`rapport-r22-memoire-episodique.md`](rapport-r22-memoire-episodique.md).
- **Contrôles** — 30 documents, 12 sections, 3 910 régions disjointes, couverture complète, empreintes valides, fait en §2 pour 30/30 ; récupération CPU 30/30 = 1,000 (seuil 0,80) ; borne 50 documents simulés : max 4 documents / 630 régions (bornes 4/640), 46 évictions, 0 dépassement, FIFO ≠ LRU, document courant relisible, premier évincé injoignable, aucun texte stocké ; état final : 4 documents, 359 régions, 2 995 termes, 9 413 entrées d'index, 26 évictions, 146 accès tracés, trace bornée non tronquée.
- **Limites** — Documents synthétiques, un seul modèle 3B, deux graines, magasin propre, BM25 scopé, région = phrase, n = 30 ; retrieval global non scopé, distracteurs iso-longueur, magasin bruité/mis à jour, questions multi-sections et corpus réel non testés ; borne 50 documents simulée CPU.
- **Prochaine action** — Étendre le banc avant généralisation (retrieval non scopé, distracteurs iso-longueur, magasin bruité/mis à jour, questions multi-sections et paraphrases, corpus réel, second modèle/graine) ; mise à jour de la ligne R2.2, `en-cours`, roadmap et journal par le parent, hors de ce lot.

> **Date** : 2026-12-19 · **Ligne de roadmap** : **R2.2** · **Statut** : résultat mesuré, 2e graine.
> **JSON source** : [`r22-store-seed2.json`](r22-store-seed2.json) · **Pré-enregistrement** : [`../work/nuit-1218/prereg-r22-store-seed2.md`](../work/nuit-1218/prereg-r22-store-seed2.md) · **Fiche graine 1 (référencée sans réécriture)** : [`rapport-r22-memoire-episodique.md`](rapport-r22-memoire-episodique.md) · **Outil** : [`../tools/r22_store.py`](../tools/r22_store.py).

## 1. Tableau comparatif de la graine 2 (30 documents par bras)

| bras | rôle | correct | citation juste | code inventé | refus | jetons d'entrée moyens |
|---|---|---:|---:|---:|---:|---:|
| `relecture` | magasin borné + région récupérée + question | **29/30 (96,7 %)** | **29/30 (96,7 %)** | 0/30 (0 %) | 0/30 (0 %) | **122,1** |
| `sans_store` | question seule, négatif « sans store » | 0/30 (0 %) | 0/30 (0 %) | 0/30 (0 %) | 30/30 (100 %) | 100,0 |
| `store_aleatoire` | région tirée au hasard dans le document + question | 0/30 (0 %) | 28/30 (93,3 %) | 1/30 (3,3 %) | 29/30 (96,7 %) | 149,3 |
| `store_oracle` | section 2 entière (section du fait) + question | 28/30 (93,3 %) | 21/30 (70,0 %) | 0/30 (0 %) | 0/30 (0 %) | 485,7 |
| `closed_book` | question seule, négatif de fuite (prompt = `sans_store`) | 0/30 (0 %) | 0/30 (0 %) | 0/30 (0 %) | 30/30 (100 %) | 100,0 |
| `full2` | document entier (12 sections) + question | 2/30 (6,7 %) | 2/30 (6,7 %) | 28/30 (93,3 %) | 0/30 (0 %) | 4 823,6 |

**Lecture.** Les définitions des métriques sont celles de la fiche graine 1 (référencée sans réécriture). Seul échec de `relecture` : **`doc26`**, région `doc26#s02#p0021` contenant le fait, sortie « (Zone 2) (section N) » sans code ni citation. `store_oracle` échoue sur **`doc24`** (sortie « (section 2) », code absent, citation juste) et **`doc27`** (sortie « (section 1) », code absent, citation fausse) ; 9/30 citations sont fausses au total. `full2` ne réussit que `doc06` et `doc16` (2/30) et invente un code dans 28/30 sorties. `store_aleatoire` obtient 93,3 % de citations justes tout en ne répondant correctement dans aucun cas ; l'unique code inventé est `doc11` (`KC-461 (section 7)`), qui est aussi le seul non-refus.

## 2. Comparaison des deux graines (graine 1 = 20261203, graine 2 = 20261204)

| bras / métrique | graine 1 | graine 2 | écart |
|---|---:|---:|---|
| `relecture` correct | 30/30 (100 %) | 29/30 (96,7 %) | −1 item (`doc26`) |
| `relecture` citation juste | 30/30 (100 %) | 29/30 (96,7 %) | −1 item (`doc26`) |
| `relecture` code inventé / refus | 0/30 / 0/30 | 0/30 / 0/30 | identique |
| `relecture` jetons | 122,1 | 122,1 | identique |
| `sans_store` correct / refus | 0 % / 100 % | 0 % / 100 % | identique |
| `closed_book` correct / refus | 0 % / 100 % | 0 % / 100 % | identique |
| `store_aleatoire` citation juste | 24/30 (80,0 %) | 28/30 (93,3 %) | +4 items |
| `store_aleatoire` code inventé | 0/30 (0 %) | 1/30 (3,3 %) | +1 item (`doc11`) |
| `store_aleatoire` refus | 30/30 (100 %) | 29/30 (96,7 %) | −1 item (`doc11`) |
| `store_oracle` correct | 29/30 (96,7 %) | 28/30 (93,3 %) | −1 item (`doc24`) |
| `store_oracle` citation juste | 22/30 (73,3 %) | 21/30 (70,0 %) | −1 item |
| `store_oracle` jetons | 485,7 | 485,7 | identique |
| `full2` correct | 4/30 (13,3 %) | 2/30 (6,7 %) | −2 items |
| `full2` citation juste | 3/30 (10,0 %) | 2/30 (6,7 %) | −1 item |
| `full2` code inventé | 26/30 (86,7 %) | 28/30 (93,3 %) | +2 items |
| `full2` jetons | 4 823,4 | 4 823,6 | +0,2 |

**Verdict de la graine 2.** Le pré-enregistrement de la graine 2 est **descriptif** ; son critère positif est **atteint** : relecture 96,7 % ≥ 80 % et `sans_store` 100 % refus. La relecture ne se reproduit pas strictement à 30/30 (29/30, un item `doc26`), et l'écart avec la graine 1 reste de 1 item. L'oracle perd 1 item (`doc24`) en plus de `doc27`, déjà en échec à la graine 1 ; la règle d'alerte oracle de la graine 1 (« oracle ≥ relecture ») resterait donc déclenchée si on l'appliquait telle quelle (93,3 % < 96,7 %), alors que la graine 2 ne l'inclut pas dans son pré-enregistrement. `full2` chute de 13,3 % à 6,7 % pendant que son coût reste inchangé (4 823,6 j) ; `store_aleatoire` gagne 4 citations justes mais produit 1 code inventé. Les coûts relecture/oracle/full2 restent stables (122,1 / 485,7 / 4 823,6 j) : rapports 122,1 / 4 823,6 = 0,0253 et 122,1 / 485,7 = 0,2514.

## 3. Critères pré-enregistrés, contrôles et JSON

| critère pré-enregistré (graine 2) | attendu | observé | statut |
|---|---|---:|---|
| relecture | ≥ 80 % | 29/30 = 96,7 % | **OK** |
| contrôle `sans_store` | 100 % refus | 30/30 = 100 % | **OK** |
| comparaison graine 1 / graine 2 | reportée, écarts nommés | § 2 (relecture, oracle, full2, contrôles, coûts) | **OK** |
| critères additionnels | aucun (descriptif) | — | — |

**Contrôles CPU (portés par le JSON).** 3 910 régions sur 30 documents, disjointes, empreintes SHA-256 valides, couverture complète, fait en §2 pour 30/30 ; récupération CPU 30/30 = 1,000 (seuil 0,80) ; éviction FIFO vs LRU : FIFO évince `doc0`, LRU garde `doc0` et évince `doc1`, borne N = 200 testée (max 199, 3 évictions) ; borne 50 documents simulés : max 4 documents / 630 régions (bornes 4/640), 46 évictions, 0 dépassement, document courant relisible, premier document évincé injoignable, aucun texte stocké ; état final du magasin : 4 documents, 359 régions, 2 995 termes d'index, 9 413 entrées, pics 4 / 630, 26 évictions, 146 accès, trace bornée (`trace_tronquee = 0`). Tous les contrôles booléens sont vrais et numériquement identiques à la graine 1.

**JSON strict.** `reports/r22-store-seed2.json` contient 6 bras × 30 documents (180 lignes de détail) et les résumés ; les totaux recalculés depuis les lignes de détail concordent exactement avec `resume` (arrondis à 4 décimales), et aucune constante non finie (`NaN`/`Infinity`) n'est présente. Le dispositif (`outil`, conditions, K=4/N=640, LRU, graine 20261204) est identique au pré-enregistrement.

## 4. Ce qui pourrait le rendre faux et limites

1. **Documents synthétiques, une seule question, n = 30.** La phrase du fait est la plus courte des trois mentions de l'entité, ce qui avantage le BM25 par longueur ; un corpus réel ou des distracteurs iso-longueur changeraient le résultat. Les codes `[A-Z]{2}-\d{3}` restent un appariement de motif saillant.
2. **Deux graines, un seul modèle 3B, greedy 64 jetons.** Les variations entre graines portent sur 1 à 2 items (relecture `doc26`, oracle `doc24`/`doc27`, `full2` 2 items) : elles ne démontrent pas de stabilité statistique au-delà de ce banc. Qwen2.5-3B-Instruct et greedy restent les seuls réglages testés.
3. **Magasin propre non bruité.** Pas de mise à jour d'état entre lectures, pas de store multi-questions, pas de gist appris, pas de source modifiée à corriger, pas de stress test de fuite ou de citation inventée hors de ce banc.
4. **Retrieval lexical scopé au `doc_id`.** BM25 (k1 = 1,2 ; b = 0,75) sans modèle sémantique, pas de paraphrase, pas de question multi-sections, pas d'interrogation globale non scopée (les 30 épisodes partagent la même question et des entités identiques).
5. **Région = phrase.** Coût faible et désambiguïsation facile ; une région = section entière changerait coût et réponse. La borne 50 documents est une simulation CPU de documents synthétiques R21, pas un corpus réel de 50 documents.
6. **Comparaison limitée à deux graines.** L'écart 100 % → 96,7 % de la relecture, la baisse de l'oracle et la chute de `full2` pourraient varier avec une autre graine, un autre modèle, un autre budget de jetons ou un magasin bruité.

## 5. Prochaine action

1. Étendre le banc avant généralisation : retrieval non scopé au `doc_id`, distracteurs iso-longueur, magasin bruité/mis à jour, questions multi-sections et paraphrases, corpus réel, second modèle et graines supplémentaires.
2. Faire porter par le parent la mise à jour de la ligne R2.2, d'`en-cours`, de la roadmap et du journal, ainsi que le commit de cette fiche ; aucun fichier existant n'a été modifié par ce lot.
