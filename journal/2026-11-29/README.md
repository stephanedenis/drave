# 2026-11-29

**Le jour de l'usage.** La veille a posé le CLI (`tools/drave_quotidien.py`, la phase 0) ; ce jour
le met à l'échelle : **100 documents** signés et vérifiés (50 en / 50 fr), **5/5 corrompus refusés**,
la couverture mesurée par langue (0,41 en / 0,77 fr).

- **[usage](usage.md)** — le CLI, le lot de 100, et la leçon d'instrument.
- **Les fiches** : [lot-100.md](../../reports/rapport-lot-100.md) · [lot-100.json](../../reports/lot-100.json).
- **L'état** : [en-cours](../../docs/pilotage/en-cours.md).

## Le banc sémantique

**Les atomes traversent la langue.** Sur les **31 articles** de la DUDH (fra/eng), la signature
d'un article français retrouve son article anglais par les **14 atomes** : cosinus centré **MRR
0,3475**, **P@1 0,2581**, **p 0,0020**, **sans mots communs** (57 cognates retirés) ; le baseline
**lexical** tombe de **0,842** à **0,235**, **sous** les atomes. Le verdict « le sens ne classe
pas » valait pour les **titres** et le **reranking** ; au niveau de l'article, les atomes portent
un signal **indépendant des mots**. [Fiche](../../reports/rapport-banc-semantique.md) ·
[JSON](../../reports/banc-semantique.json).

## La bibliothèque interrogeable

**7 335 textes, 0,3 ms.** L'index de termes du dossier vivant (299 329 termes, 4,06 M paires,
29,8 Mo) et la recherche BM25 : **MRR@10 0,8917**, **P@5 0,95** sur 20 requêtes étiquetées ; le
**dédoublonnage par le hash** révèle **9 228 copies** derrière 16 563 fichiers — et il **améliore**
le MRR (0,8267 → 0,8917) quand les titres des copies sont fusionnés ; le **bonus de titre** vaut
**+0,098** de MRR ; le contrôle négatif rend **0** ; le passage autour du mot est rendu en
**0,93 s** ; les **285 OCR** passent de **0/5 à 5/5** (MRR 0,9). La veille de dossier est testée.
`drave search-livre`, `serve-recherche`. [Fiche](../../reports/rapport-recherche-quotidien.md) ·
[JSON](../../reports/recherche-quotidien.json).

## La campagne OCR

**1 232 « texte vide », 285 textes.** Lancée à 11 h 59, finie à 16 h 40 : **1 232/1 232**
documents, **285 succès** (23,1 %), **947 erreurs** nommées — **646** pages au texte < 50
caractères, **210** PDF sans pages, **91** pages minuscules (< 1 pouce). **285/285 RSN valides**,
**0 doublon**, **4 h 37**, couverture **0,4584**. La leçon : le « texte vide » n'est pas une
classe — et le « 794 vrais scans » de la fiche du dossier vivant était un **surcompte par le
nombre de pages**. Les échecs sont structurels (pages de 23 × 29 px, PDF corrompus, pages
vectorielles), pas un bug du run. [Fiche](../../reports/rapport-ocr-campagne.md) ·
[JSON](../../reports/ocr-campagne-etat.json).

## Le pont dhātu × V14

**Deux vocabulaires, une mesure.** Pendant que la campagne OCR tourne, le pont entre les **7 dhātu**
de Panini-FS et les **14 atomes** de Panini est mesuré : la table a priori 14 → 7 tient **mot par
mot** (Mandarin **0,447**, p **0,0003** ; *corpus_en* **0,313**, p **0,0127** ; *wikitext2*
**0,522**, p **0,0003** ; réunis **583** observables, **0,403** contre un nul de **0,143**,
**p 0,0008**), et le **mélange des atomes** effondre le taux (**p 0,0001**) — c'est la liaison
mot ↔ atome, pas la fréquence. Les négatifs sont nommés : l'UDHR anglais **0/40** (couverture), le
cosinus groupé **p 0,064**. Le pont est
**lexical** : il dit que les deux projections sont compatibles, pas que l'une dérive de l'autre.
[Fiche](../../reports/rapport-pont-dhatu-v14.md) · [JSON](../../reports/pont-dhatu-v14.json) ·
[outil](../../tools/dhatu_v14.py).

**Un incident d'instrument.** Un OCR de test lancé pendant la campagne a océrisé **les pages de la
campagne** : le dossier temporaire était partagé. Il est désormais **par processus** — la course est fermée.
Les documents dont le traitement a chevauché la fenêtre (lignes **19–27** de l'index) ont été
**ré-OCRés et comparés** (`tools/verifier_ocr.py`) : **7/7 identiques**, aucun corrigé — la
campagne était saine. [Preuve](../../reports/ocr-verification-19-27.json).

## Sessions DSH

L'index des sessions est dans le [journal](../README.md#sessions) ; les rapports et les digests sont
dans [`sessions/`](../sessions/).

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `868aa6c8-7570-437a-a51a-c50d37c2e49c` | Comparaison Drave natif et Panini-nipada (suite) | 2026-11-27 08:10 | 32.3 h | [rapport](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/rapport.md) · [digest](../sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md) |
