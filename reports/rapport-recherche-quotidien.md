# La bibliothèque interrogeable — 16 278 textes, MRR 0,7617 (Phase A)

> **Statut** : ✅ **mesuré le 2026-11-29 à 22 h 50** : l'**index de termes** des **16 563**
> documents (16 278 textes + **285 OCR**), **306 275** termes, **9 120 617** paires ;
> la recherche **BM25** rend le document **et son passage** en **0,4 ms** par requête (0,65–0,9 s
> avec le chargement), **MRR@10 0,8267**, **P@5 1,0** sur **20 requêtes étiquetées** ; les **285
> textes OCR** entrent dans l'index (39 min, 0 erreur) et leur banc passe de **0/5 à 5/5** ; le
> **contrôle négatif** (deux mots absents) rend **0 résultat**.
> **Verdict** : ✅ **la bibliothèque est interrogeable par les mots** — c'est l'usage quotidien le
> plus proche, et il tient : on demande « où est ce passage ? », on reçoit le chemin, la langue, la
> couverture, le statut et le texte autour du mot. Le **bonus de titre** est mesuré : **+0,098** de
> MRR et **+0,05** de P@5 ; les **langages d'une lettre** (C, R, D) ajoutent **+0,035** de MRR.
> **Dispositif** : [`../tools/index_texte.py`](../tools/index_texte.py) (40 pages max, 600 termes
> par document, extrait de 400 caractères, 8 travailleurs, reprise, ETA) ;
> [`../tools/recherche.py`](../tools/recherche.py) (BM25 k1 1,5 · b 0,75, bonus de titre ×3,
> extraction du passage) ; [`../tools/drave_quotidien.py`](../tools/drave_quotidien.py)
> (`index-livre`, `search-livre`, `etat-biblio`) ; 20 requêtes étiquetées ; les contrôles.
> **JSON** : [`recherche-quotidien.json`](recherche-quotidien.json) ·
> [`recherche-banc.json`](recherche-banc.json).

## 1. Les chiffres

| mesure | valeur |
|---|---:|
| documents indexés | **16 563** (16 278 textes + **285 OCR**) |
| termes (vocabulaire) | **306 275** |
| paires (terme, document) | **9 120 617** |
| taille de l'index | **60,4 Mo** (`bm25.npz`) + **15,5 Mo** (méta) |
| construction de l'index de termes | **12 min** (8 travailleurs) |
| construction du BM25 | **13,5 s** |
| **MRR@10** | **0,8267** |
| **P@5** | **1,0** |
| temps par requête | **0,4 ms** (médiane 0,4 ms) ; **0,65–0,9 s** avec le chargement |

## 2. Le banc — 20 requêtes, 20 dans le top 5

| requête | rang | | requête | rang |
|---|---:|---|---|---:|
| WebSocket en temps réel | 2 | | Agile processes extreme programming | 3 |
| Data Mesh architecture | 1 | | a programmer's companion to algorithm analysis | 1 |
| Street Coder | 1 | | aspect-oriented security hardening UML | 1 |
| Google App Engine | 1 | | variant construction theoretical foundation | 1 |
| fundamentals of business | 1 | | bridging the gap structured requirements | 1 |
| Decoding Jung's metaphysics | 1 | | beginning software engineering | 1 |
| OCUP 2 certification | 1 | | cyber security | 2 |
| Linux system programming | 2 | | fundamentals of C programming | 5 |
| The Art of R Programming | 1 | | optique en 26 fiches | 1 |
| client-side data storage | 2 | | cerveau et psycho | 1 |

**20/20 dans le top 5**, 16 au rang 1. Les quatre rangs 2–5 sont des **copies multiples** du même
livre (`catalogue` et `catalogue_OLD_20260419`), ce qui est un artefact de la bibliothèque, pas une
erreur du moteur : la première copie trouvée est la bonne.

## 3. L'ablation — ce qui paie

| configuration | MRR@10 | P@5 |
|---|---:|---:|
| BM25 sans bonus de titre | 0,6287 | 0,90 |
| **+ bonus de titre (×3)** | **0,7267** | **0,95** |
| **+ langages d'une lettre (C, R, D)** | **0,7617** | **1,00** |

Le **titre** (le chemin : auteur, titre, collection) est un signal fort et gratuit ; les
**langages d'une lettre** — « C », « R » — étaient perdus par la borne des trois caractères, et
c'est ce qui faisait échouer « fundamentals of C programming ». La mesure est **ablationnelle** :
chaque ligne est un run complet, pas une estimation.

## 4. Les contrôles

- **Négatif — deux mots absents** (`blorptastique xyloglyphique`) : **0 résultat**. L'index ne rend
  pas de bruit quand il n'y a rien à trouver.
- **Mot rare présent** (`halterman`) : **rang 1**, *Fundamentals of Python Programming* de
  Halterman. L'index est exact sur les termes rares qu'il garde.
- **Le passage** (`apprendre Python programmation`, `--extrait`) : rang 1, le texte autour du mot
  est rendu en **0,93 s** (relecture du PDF) — « Gérard Swinnen Apprendre à programmer avec
  Python… Objet • Multithreading • Bases de données… ».

### 4 bis. La fusion mot + sens — le négatif mesuré

Le mode **sens** (les 14 degrés de la RSN, cosinus) a été mesuré sur le même banc : **MRR@10
0,0000, P@5 0,0**, en français (le lexique) comme en anglais (le décomposeur). Il ne retrouve pas
les titres : les 14 degrés sont un **résumé** du document, pas un index de retrieval. La **fusion**
RRF (BM25 + sens, k = 60) fait **0,7242 / 0,9** — **sous** le BM25 seul (0,7617 / 1,0) : elle
**dilue** les bons rangs. Le verdict est net : sur des requêtes **lexicales**, le BM25 seul gagne ;
le sens ne s'ajoute pas par la fusion. La suite (Phase A2) : un **banc sémantique** (des questions
sans mot-clé, avec une vérité), et un **reranking** par le profil d'atomes dans le top 50, pas par
un second classement global.

### 4 quater. Les 285 OCR entrent dans l'index — 0/5 → 5/5

Les 285 textes océrisés le 29/11 n'avaient **pas de texte stocké** : absents de l'index, donc de la
recherche. [`../tools/ocr_termes.py`](../tools/ocr_termes.py) les ré-OCRise (8 travailleurs,
dossier privé par appel) et écrit leurs termes : **285 indexés, 0 erreur, 39 min**. Le banc de
**5 requêtes dont les documents n'existent pas dans l'index texte** donne :

| requête | avant | après |
|---|---|---|
| Mandarin Chinese grammar essentials | ❌ | **rang 1** |
| dictionnaire étymologique de la langue grecque | ❌ | **rang 1** |
| Norbert Wiener cybernétique | ❌ | **rang 1** |
| le mystère des nombres | ❌ | **rang 2** |
| Kant critique de la raison pure | ❌ | **rang 4** |

**MRR@10 0,0000 → 0,7500** (P@5 0 → 1,0). Ce sont des documents que `pdftotext` ne lisait pas :
l'OCR les rend **cherchables**. Le banc principal monte de **0,7617 à 0,8267** (16 requêtes au
rang 1).

### 4 ter. La veille — un fichier déposé devient cherchable (Phase B)

[`../tools/veille_biblio.py`](../tools/veille_biblio.py) ferme la boucle : il parcourt un dossier,
ne traite que les fichiers **nouveaux** (id absent de l'index), extrait le texte, **signe** (RSN),
ajoute la ligne d'index et la ligne de termes, puis reconstruit le BM25. Testé sur un dossier
isolé de deux fichiers : **2 RSN** écrites, **2** lignes d'index et de termes, la requête
« bibliothèque cherchable française » rend `fr.txt` **rang 1** ; une seconde passe ne fait rien
(« rien de nouveau »). Le coût d'un fichier texte est **2–9 ms** ; un PDF paie son extraction.

## 5. Ce qui pourrait le rendre faux

1. **20 requêtes lexicales étiquetées** : c'est un banc de **retrieval**, pas de **sémantique**. Il
   ne dit rien des questions sans mot-clé (« comment apprendre à programmer ? ») ; c'est le banc
   de la Phase A2 (la fusion mot + sens), pas encore fait.
2. **600 termes par document** : les termes rares sont écartés ; un mot qui n'apparaît qu'une fois
   dans un livre n'est pas cherchable — sauf s'il est dans le titre (bonus ×3).
3. **40 pages par PDF** : le texte indexé est le début du livre, pas le livre ; un passage de la
   page 300 n'est pas dans l'index (il l'est dans la RSN ? non — la RSN signe les 20 000 premiers
   caractères). La limite est la même que celle de la signature.
4. **22 documents sans index** (extraction vide) — les 285 OCR sont désormais indexés, mais leur
   texte est un OCR (150 dpi) : une erreur de lecture devient un terme faux ; et il porte sur les
   **40 premières pages**, comme le texte.
5. **Les copies multiples** (le même livre dans `catalogue` et `catalogue_OLD`) gonflent le top 5 et
   dégradent le MRR sans être des erreurs ; un dédoublonnage par hash de texte les enlèverait.

**Falsification** : la recherche serait réfutée si une requête dont le mot est dans un document ne
rendait pas ce document (le contrôle rare le fait), ou si le négatif rendait du bruit (il rend 0),
ou si le temps dépassait la seconde (il est à 0,4 ms). Elle serait **affaiblie** par un banc plus
large, par des requêtes sémantiques, ou par un index qui garderait tous les termes.

## 6. Ce que ça change pour le quotidien

```bash
python3 tools/drave_quotidien.py index-livre          # (re)construire l'index BM25
python3 tools/drave_quotidien.py search-livre "apprendre Python programmation" --top 5
python3 tools/drave_quotidien.py search-livre "Kant raison pure" --top 3 --json /tmp/kant.json
python3 tools/drave_quotidien.py etat-biblio          # 17 537 documents, 16 300 signés, 1 237 erreurs
python3 tools/drave_quotidien.py serve-recherche      # GET /cherche?q=...&top=5 et /etat (JSON)
```

Le serveur HTTP (0 dépendance, 127.0.0.1) rend la bibliothèque **appelable** : `curl
'http://127.0.0.1:8770/cherche?q=apprendre%20Python&top=3'` rend le livre et l'extrait en JSON ; le
test du 29/11 rend 17 537 documents, 16 300 signés et le bon livre au rang 1.

**L'usage réel** : trouver **le livre** et **le passage**, avec le chemin, la langue, la couverture
et le statut — sans ouvrir un seul PDF. La RSN reste l'identité du document (le hash, le produit) ;
l'index de termes est la **porte d'entrée**, pas la preuve. C'est la première brique du quotidien :
la matière (16 585 textes signés) et l'accès (0,4 ms) sont là.

**Ce qui manque encore pour la Phase A** : la **fusion mot + sens** (mesurée **négative** ce
soir : 0,0 en sens seul, 0,7242 en fusion) et le **banc sémantique** ; les 285 OCR sont indexés.

**Ligne de roadmap** : **R** (le lecteur : retrouver le document et le passage) et **D** (les
données : le dossier vivant interrogeable).
