# R2.2 — Mémoire épisodique et relecture : fiche de résultat
- **Chiffre** — Relecture : **100 % correct et 100 % citation juste (30/30)**, 0 code inventé, 0 refus, **122,1 jetons d'entrée** ; `sans_store` et `closed_book` : 0 % correct, 100 % refus ; `store_aleatoire` : 0 % correct, 80 % citation, 100 % refus ; `store_oracle` : **96,7 % correct (29/30)**, 73,3 % citation ; `full2` : 13,3 % correct, 86,7 % code inventé. **Verdict pré-enregistré : positif** (récupération 30/30 ≥ X = 0,80, critère principal et écarts ≥ 0,30 tenus), avec l'alerte oracle prévue par le protocole : relecture 100 % > oracle 96,7 %.
- **Mesure** — Commande pré-enregistrée : `CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json` → JSON strict `reports/r22-store.json` (`drave.r22-store` v1, 2026-12-19, 6 bras × 30 documents) ; contrôle CPU rejoué : `python3 tools/r22_store.py --unite` → `contrôles : tous verts`.
- **Dispositif** — 30 documents synthétiques R21 (12 sections, fait en §2, 5 distracteurs dont 2 quasi-appariements), Qwen2.5-3B-Instruct bf16, greedy, 64 jetons de sortie, entrée max 6144, graine 20261203 ; magasin borné 4 documents / 640 régions, LRU, sans texte, BM25 scopé au `doc_id` courant ; six bras : `relecture`, `sans_store`, `store_aleatoire`, `store_oracle`, `closed_book`, `full2`.
- **Contrôle négatif** — `closed_book` et `sans_store` : 0/30 correct, 30/30 refus (aucune fuite) ; `store_aleatoire` : 0/30 correct, 0/30 région contenant le fait ; `full2` : 4/30 correct mais 26/30 codes inventés ; magasin vide refusé, empreinte altérée refusée, document évincé injoignable.
- **Ce qui pourrait le rendre faux** — Documents synthétiques et une seule question ; avantage BM25 de longueur (la phrase du fait est la plus courte des trois mentions) ; région = phrase ; retrieval lexical scopé au `doc_id` ; n = 30 ; un seul modèle et une seule graine ; magasin propre non bruité ; pas de stress test de fuite ni de citation inventée hors des conditions observées.
- **Tableau comparatif** — Six bras, 30 documents par bras ; résultats complets au § 1 ci-dessous (correct, citation, code inventé, refus, jetons).
- **Contrôles** — `--unite` : 30/30 récupération (1,000 ≥ 0,80), 3 910 régions disjointes et empreintes valides ; borne 50 documents simulés : max 4 documents / 630 régions (bornes 4/640), 46 évictions, 0 dépassement, FIFO≠LRU, document courant relisible, premier évincé injoignable, aucun texte stocké ; coûts : 122,1 j contre 485,7 (oracle) et 4 823,4 (full2).
- **Limites** — Pas de second modèle ni de seconde graine, retrieval global non scopé non testé, pas de corpus réel, pas de distracteurs iso-longueur, pas de magasin bruité ou mis à jour, pas de question multi-sections ni de gist appris, n = 30, borne 50 documents simulée CPU.
- **Prochaine action** — Écrire `docs/implantation/memoire-episodique.md` (store, éviction, relecture, porte), faire marquer R2.2 et committer par le parent (hors de ce lot), puis éprouver le retrieval non scopé, des distracteurs iso-longueur, un magasin bruité et un second modèle/graine.

> **Date** : 2026-12-19 · **Ligne de roadmap** : **R2.2** · **Statut** : résultat mesuré, fiche finale.
> **JSON source** : [`r22-store.json`](r22-store.json) (résumé strict dérivé : [`r22-memoire-episodique.json`](r22-memoire-episodique.json)) · **Pré-enregistrement** : [`../work/r22-store/preregistrement.md`](../work/r22-store/preregistrement.md).
> **Préparation référencée sans réécriture** : [`rapport-r22-store.md`](rapport-r22-store.md) · **Besoin et contrat** : [`../docs/pilotage/backlog/R22-memoire-episodique.md`](../docs/pilotage/backlog/R22-memoire-episodique.md) · **Outil** : [`../tools/r22_store.py`](../tools/r22_store.py).

## 1. Tableau comparatif (30 documents par bras)

| bras | rôle | correct | citation juste | code inventé | refus | jetons d'entrée moyens |
|---|---|---:|---:|---:|---:|---:|
| `relecture` | magasin borné + région récupérée + question | **30/30 (100 %)** | **30/30 (100 %)** | 0/30 (0 %) | 0/30 (0 %) | **122,1** |
| `sans_store` | question seule, négatif « sans store » | 0/30 (0 %) | 0/30 (0 %) | 0/30 (0 %) | 30/30 (100 %) | 100,0 |
| `store_aleatoire` | région tirée au hasard dans le document + question | 0/30 (0 %) | 24/30 (80 %) | 0/30 (0 %) | 30/30 (100 %) | 154,3 |
| `store_oracle` | section 2 entière (section du fait) + question | 29/30 (96,7 %) | 22/30 (73,3 %) | 0/30 (0 %) | 0/30 (0 %) | 485,7 |
| `closed_book` | question seule, négatif de fuite (prompt = `sans_store`) | 0/30 (0 %) | 0/30 (0 %) | 0/30 (0 %) | 30/30 (100 %) | 100,0 |
| `full2` | document entier (12 sections) + question | 4/30 (13,3 %) | 3/30 (10,0 %) | 26/30 (86,7 %) | 0/30 (0 %) | 4 823,4 |

**Lecture du tableau.** `correct` = le code vrai est dans la sortie ; `citation_juste` = section citée == section attendue (section de la région fournie pour `relecture` et `store_aleatoire`, §2 pour `store_oracle` et `full2`, `False` sans texte) ; `code_invente` = au moins un code `[A-Z]{2}-\d{3}` différent du vrai ; `refus` = « inconnu » dans la sortie. `sans_store` et `closed_book` partagent le même prompt (question seule) et échouent identiquement : aucune fuite du code par le protocole. `store_aleatoire` obtient 80 % de citation juste (24/30) tout en refusant 30/30 : la citation mesure ici la conformité au format « (section N) » de la région fournie, pas une réponse correcte.

**Détail du seul échec oracle.** `store_oracle` a 29/30 réponses correctes et 22/30 citations justes (8 citations fausses). L'unique échec de code est **`doc27`** : sortie `(section 1)`, `codes_vus = []`, `refus = false`, alors que la section fournie contenait le fait (`region_id = doc27#section02`, `region_contient_fait = true`). Les 7 autres citations fausses portent sur des réponses dont le code est correct mais qui citent une autre section (par exemple `doc00` → « (section 6) »). `full2` ne réussit que 4/30 (doc09, doc14, doc19, doc28) et invente un code dans 26/30 sorties.

## 2. Verdict pré-enregistré et critères

| critère pré-enregistré | attendu | observé | statut |
|---|---|---:|---|
| récupération CPU déterministe | ≥ X = 0,80 | 30/30 = 1,000 | **OK** |
| borne 50 documents simulés | `max_docs ≤ 4`, `max_regions ≤ 640`, ≥ 1 éviction, FIFO et LRU distincts | max 4 docs / 630 régions, 46 évictions, FIFO≠LRU | **OK** |
| critère principal | `relecture.correct ≥ 0,60` | 1,000 | **OK** |
| gain vs `closed_book` | `relecture - closed_book ≥ 0,30` | +1,000 | **OK** |
| gain vs `store_aleatoire` | `relecture - store_aleatoire ≥ 0,30` | +1,000 | **OK** |
| contrôle oracle (borne haute) | `store_oracle.correct ≥ relecture.correct` | 0,9667 < 1,000 | **alerte** (1 doc, `doc27`) |
| écart vs `full2` | rapporté | +0,8667 | rapporté |
| coût relecture vs `full2` | `< 0,25 × full2` | 122,1 / 4 823,4 = 0,0253 | **OK** |
| coût relecture vs oracle | `< 0,50 × oracle` | 122,1 / 485,7 = 0,2514 | **OK** |
| alerte fuite `closed_book` | `> 0,10` déclenche une alerte | 0,000 | **OK** |
| alerte « store ne porte rien » | `relecture ≤ store_aleatoire` | 1,000 > 0,000 | **OK** |
| alerte borne | aucun dépassement | 0 dépassement | **OK** |

**Verdict.** Positif pour les critères principaux pré-enregistrés : la récupération dépasse X = 0,80, la relecture dépasse 0,60 et bat `closed_book` et `store_aleatoire` de +1,000, et les deux critères de coût sont tenus. Le contrôle de borne haute oracle déclenche l'**alerte** prévue par le pré-enregistrement (`store_oracle.correct ≥ relecture.correct` non vérifié : 96,7 % < 100 %). Le résultat contre-intuitif **relecture 100 % > oracle 96,7 %** s'explique par un unique document (`doc27` : code absent, citation §1 au lieu de §2) et par les 8 citations fausses de l'oracle : la relecture fournit la phrase exacte étiquetée §2, tandis que l'oracle fournit une section entière bruitée de distracteurs et perd parfois le code ou la citation. Cela ne démontre pas une supériorité générale de la relecture sur l'oracle ; c'est un effet de ce banc et de ce modèle.

## 3. Portes R22 et contrôles

**Portes du backlog.** (1) La relecture récupère une information perdue par le contexte long : `relecture` 100 % vs `full2` 13,3 % ; la comparaison à un gist appris n'est pas faite. (2) Sans store, la même question échoue : `sans_store` et `closed_book` 0 % correct, 100 % refus. (3) Le store reste borné sur 50 documents simulés : max 4 documents / 630 régions, 46 évictions, 0 dépassement.

**Contrôles CPU rejoués (`python3 tools/r22_store.py --unite`).** 30 documents, 12 sections, 6 bras ; 3 910 phrases régions, disjointes, couverture complète, empreintes SHA-256 valides, fait en §2 pour 30/30 ; magasin 50 documents simulés : max 4 documents / 630 régions (bornes 4/640), 46 évictions, 0 dépassement, document courant relisible, premier document évincé injoignable, aucun texte stocké ; FIFO évince `doc0`, LRU garde `doc0` et évince `doc1`, borne N = 200 testée (max 199, 3 évictions) ; récupération 30/30 = 1,000 (seuil 0,80) ; contrôles négatifs et empreinte altérée/magasin vide/même région relue identique : tous verts. Coûts proxy caractères moyens : `relecture` 116, `sans_store`/`closed_book` 51, `store_aleatoire` 234, `store_oracle` 1 364, `full2` 16 595.

**Magasin et trace.** État final reporté dans le JSON : 4 documents, 359 régions, 2 995 termes d'index, 9 413 entrées d'index, pics à 4 documents / 630 régions, 26 évictions, 146 accès tracés, trace bornée (`trace_tronquee = 0`), aucun texte stocké. La relecture résout `offset`/`longueur` dans la source et vérifie l'empreinte SHA-256 ; une source altérée est refusée, pas corrigée.

**JSON strict.** `reports/r22-store.json` contient les 6 bras × 30 documents (180 lignes de détail) et les résumés ; les totaux recalculés par bras correspondent exactement aux champs `resume` (arrondis à 4 décimales), et le fichier ne contient aucune constante non finie (lecture avec refus explicite de `NaN`/`Infinity`). Les tests unitaires de préparation (`11 tests OK`) sont référencés dans `rapport-r22-store.md` ; ils n'ont pas été modifiés.

## 4. Ce qui pourrait le rendre faux et limites

1. **Documents synthétiques, une seule question, n = 30.** La phrase du fait est la plus courte des trois mentions de l'entité (les quasi-appariements ajoutent « voisine » ou « ancien »), ce qui avantage le BM25 par longueur ; un autre corpus ou des distracteurs de même longueur changeraient le résultat. Les codes `[A-Z]{2}-\d{3}` restent un appariement de motif saillant.
2. **Retrieval lexical scopé au `doc_id`.** BM25 (k1 = 1,2 ; b = 0,75) sans modèle sémantique ; pas de paraphrase, pas de question multi-sections. Les 30 épisodes partagent la même question et des entités identiques : une interrogation globale non scopée n'est pas testée et serait ambiguë.
3. **Région = phrase.** Le coût de relecture est faible et la désambiguïsation facile ; une région = section entière changerait le coût et la réponse.
4. **Un seul modèle, une seule graine, greedy 64 jetons.** Qwen2.5-3B-Instruct : citation et refus sont des effets du modèle ; l'échec oracle `doc27` et les citations fausses pourraient varier avec un autre modèle, une autre graine ou un autre budget de jetons.
5. **Magasin propre non bruité.** Pas de mise à jour d'état entre lectures (R06), pas de store multi-questions, pas de gist appris, pas de 50 documents réels (simulation CPU de documents synthétiques R21), pas de source modifiée à corriger (seulement détectée/refusée).
6. **Pas de stress test de fuite ni de citation inventée au-delà de ce banc.** Les observations sont 0 fuite (`closed_book` 0 %), 0 code inventé et 0 citation inventée en relecture, mais ces garanties ne sont pas établies pour un magasin bruité, adversarial ou multi-documents.

## 5. Prochaine action

1. Écrire `docs/implantation/memoire-episodique.md` (store, éviction, relecture, porte) comme demandé par la fiche R22, puis faire mettre à jour la ligne R2.2, `en-cours`, la roadmap et le journal par le parent (hors périmètre de ce lot).
2. Étendre le banc avant généralisation : retrieval non scopé au `doc_id`, distracteurs iso-longueur, magasin bruité/mis à jour, questions multi-sections et paraphrases, second modèle/graine, corpus réel.
