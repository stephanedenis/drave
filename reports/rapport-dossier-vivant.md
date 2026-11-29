# Le dossier vivant — les trois bibliothèques (en cours)

> **Statut** : 🔬 **lancé le 2026-11-29 à 08 h 58** ; au **29/11 09 h 37**, **4 083** documents traités
> sur **17 535** (le run continue, ~0,55 doc/s, ETA 8–9 h) ; l'index (la reprise) et l'ETA par document
> sont dans `work/dossier-vivant/`.
> **Verdict partiel** : les **2** premiers livres signés (l'anglais, la couverture **0,35/0,36**), les
> **3** erreurs nommées (2 **scans** sans texte, 1 livre dont l'extraction dépasse **300 s**), les
> **4 738** AZW/KFX **non supportés** et les **1 136** liens cassés recensés. L'**ETA** (18 h 47 au
> premier document) est biaisé par les livres d'informatique lourds du début ; il se stabilise sur la
> moyenne mobile des 200 derniers.
> **Dispositif** : `tools/observateur.py` ; les trois sources (Documents/Bibliotheque, Documents/pdf,
> GitHub/Biblio) liées par **17 537** liens symboliques ; l'extraction **parallèle** (8 travailleurs :
> `pdftotext` 300 s max, EPUB en zip, MD/TXT) ; la langue (fr/en/?, les mots vides) ; la signature
> (le lexique pour le français, le décomposeur pour l'anglais **sur les 20 000 premiers caractères** — l'échantillon, déclaré dans l'annotation) ; l'index JSONL ; l'état tous les 50.
> **Contrôles** : les 2 documents signés **valides** (le codec) ; les erreurs **nommées** ; la
> reprise (l'index) ; et le test de 5 documents avant le lancement.
> **Ce qui pourrait le rendre faux** : le débit réel (les livres lourds, les scans) ; l'ETA initial ;
> la détection de langue (les mots vides, les textes bilingues) ; les conversions AZW/KFX (calibre,
> pas faites) ; et les 1 136 liens cassés (le corpus est plus petit que le disque).
> **Fichiers** : [`dossier-vivant-etat.json`](dossier-vivant-etat.json) (l'état au lancement) ·
> [`../tools/observateur.py`](../tools/observateur.py) · l'index et les 17 537 liens dans
> `work/dossier-vivant/` (local, non versionné).

## 1. Le dispositif

| étape | ce qui est fait |
|---|---|
| **lier** | les trois sources → `work/dossier-vivant/liens/` (le miroir, 17 537 liens) |
| **extraire** | les PDF par `pdftotext` (300 s max), les EPUB par zip, les MD/TXT en lecture ; **8 en parallèle** |
| **langue** | les mots vides (fr/en) sur les 4 000 premiers caractères ; `?` sinon |
| **signer** | le français par le lexique consolidé (0,86 Mo), l'anglais par le décomposeur, le `?` par le lexique |
| **indexer** | `work/dossier-vivant/index.jsonl` (un document par ligne) et `rsn/<id>.rsn.json` |
| **estimer** | `[i/N] chemin · langue · ms · couverture · reste ~X` à chaque document |
| **reprendre** | l'index : les succès sont sautés, les erreurs retentées |

## 2. Les premiers chiffres

| mesure | valeur |
|---|---:|
| documents à traiter | **17 535** |
| AZW/KFX non supportés | **4 738** |
| liens cassés | **1 136** |
| signés (au lancement) | **2** |
| erreurs nommées | **3** (2 scans, 1 timeout) |
| ETA au 1er document | 18 h 47 (biaisé) |

## 2 bis. La recherche et la vérification (à 95 documents)

**Vérifiés** (2 documents au hasard) : `VALIDE (codec Python)` + `VALIDE (codec Rust)` — les deux
codecs d'accord. **La recherche** du dossier vivant, sur la requête « la théorie des fractales et le
chaos » : les trois premiers voisins à **0,658 / 0,646 / 0,636** de cosinus des degrés — et le
premier est précisément le livre *Fractals and Chaos* (signé 40 documents plus tôt). La recherche par
le sens fonctionne sur les documents signés.

## 2 ter. L'OCR et le jumelage Panini-FS (09 h 37)

**L'OCR** : `tesseract 5.5.4` installé **sans root** (les RPM extraits dans `work/ocr/root`). Le test sur le
seul vrai scan de la file, *Mandarin Grammar* (6 pages) : `pdftotext` rend **0** caractère, l'OCR en rend
**38 029**. Sur les **960 « texte vide »** du 29/11 09 h 45 : **794 sont de vrais scans valides** (le `pdfinfo`
rend leurs pages, dont **34 de plus de 100 pages**) et **166 sont corrompus** (pas d'entrée `Pages`, des
téléchargements z-lib cassés, à re-télécharger). L'OCR des **794 scans** demanderait **15–25 h** ; le
test du Mandarin (6 pages, 38 029 caractères) prouve la faisabilité, il reste à le passer en campagne.

**Le jumelage** : les **7 dhātu** de Panini-FS (`COMM`, `ITER`, `TRANS`, `DECIDE`, `LOCATE`, `GROUP`,
`SEQ` — `docs/dhatu-framework.md`) sont des **opérateurs** ; les **14 atomes V14** sont des
**catégories**. Sur le texte OCR du Mandarin : `LOCATE` 130, `GROUP` 114, `SEQ` 41, `DECIDE` 16,
`ITER` 15, `COMM` 13, `TRANS` 5 ; côté V14 : 13 atomes, couverture 0,305. **Deux points de vue sur le
même texte**, à croiser — le pont `tools/dhatu_v14.py` reste à écrire (le code des dhātu de Panini-FS
est vide : seuls les `docs/` et le chunker existent).

## 3. La lecture

**Le dossier vivant est une chaîne, pas un lot** : les liens rendent les fichiers visibles sans les
copier, l'extraction parallèle absorbe les livres, la signature est locale (le lexique, le
décomposeur), l'index permet la reprise et la recherche (`drave search`), et l'ETA dit à chaque
document combien de temps reste. **Les scans** (le texte absent) et les **AZW/KFX** (le calibre
absent) sont **nommés**, pas ignorés — l'OCR est le prochain étage.

## 4. Ce qui pourrait rendre cette fiche fausse

1. **L'ETA initial** (18 h 47) : biaisé par les livres lourds du début ; la moyenne mobile le corrige.
2. **Le débit réel** : les 8 travailleurs sur une machine chargée ; le disque (84 + 21 + 120 Go).
3. **La langue** : la détection par mots vides rate les textes bilingues et les titres.
4. **Les scans** : 2 sur 5 au début ; leur proportion réelle décidera de l'OCR.
5. **La reprise** : les erreurs sont retentées à chaque passe (les scans échouent vite, le livre
   lent coûte 300 s).

## 5. Verdict

- **La chaîne tourne** : 17 537 documents recensés, 17 535 à traiter, l'ETA à chaque document.
- **Les premiers signés sont valides** ; les erreurs sont **nommées** (scans, timeout, AZW/KFX) ; l'anglais est signé sur un **échantillon** de 20 000 caractères (déclaré), sinon l'ETA initial était de 18 h 47.
- **La fiche est « en cours »** : elle sera close quand l'index aura fini (ou à la prochaine session,
  la reprise est automatique).
