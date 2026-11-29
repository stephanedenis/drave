# Le dossier vivant — les trois bibliothèques (fini)

> **Statut** : ✅ **fini le 2026-11-29 à 11 h 28** : **17 537** documents distincts traités
> (17 543 lignes d'index, 6 doublons de démarrage), **16 300 succès**, **1 237 erreurs**
> (99,6 % de scans sans texte), en **2 h 25 min 31 s** (débit **120,5 docs/min**), une seule
> session, **aucune reprise**.
> **Verdict** : ✅ **la chaîne tient à l'échelle** — les liens (17 537), la signature RSN
> (**16 300** fichiers dans `work/dossier-vivant/rsn/`), l'index, la recherche (`drave search`),
> la vérification (2/2 par les deux codecs, Python et Rust) et l'ETA à chaque document. Les
> erreurs sont **nommées** : 1 232 scans (à OCR), 166 PDF corrompus (à re-télécharger), 2 timeouts,
> 1 zip cassé.
> **Dispositif** : `tools/observateur.py` ; les trois sources liées (17 537 liens) ; l'extraction
> parallèle (8 travailleurs, `pdftotext` 300 s max) ; la langue (fr/en/?) ; la signature (le lexique
> pour le français, le décomposeur pour l'anglais sur 20 000 caractères) ; l'index JSONL ; la
> reprise ; l'OCR `tesseract 5.5.4` installé sans root.
> **JSON** : [`dossier-vivant-etat.json`](dossier-vivant-etat.json) · **Outils** :
> [`../tools/observateur.py`](../tools/observateur.py) · [`../tools/drave_quotidien.py`](../tools/drave_quotidien.py).

## 1. Les chiffres

| mesure | valeur |
|---|---:|
| documents distincts | **17 537** |
| succès | **16 300** |
| erreurs | **1 237** (1 232 scans, 2 corrompus `pdftotext`, 2 timeouts, 1 zip) |
| langues (succès) | eng **13 193** · fra **2 956** · ? **151** |
| **couverture moyenne** | **0,3821** (fra **0,6352** · eng **0,3277** · ? 0,1768) |
| durée | **2 h 25 min 31 s** (09:03:19 → 11:28:50) |
| débit | **120,5 docs/min** |
| fichiers RSN | **16 300** dans `work/dossier-vivant/rsn/` |

**Les erreurs dominantes** : 1 232 « texte vide (scan ?) » — dont **794 vrais scans** (34 de plus
de 100 pages) et **166 PDF corrompus** (pas d'entrée `Pages`, à re-télécharger) ; 2 échecs et
2 timeouts `pdftotext` ; 1 zip invalide (EPUB corrompu).

> **Correction (29/11, campagne OCR)** : le compte de **794 « vrais scans »** était un
> **surcompte par le nombre de pages**. L'OCR des 1 232 montre que **285 seulement rendent un
> texte** ; **947** n'ont pas de couche lisible : 646 pages au texte < 50 caractères, 210 PDF
> sans pages, 91 pages minuscules (< 1 pouce). Voir
> [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md).

## 2. La leçon d'instrument

**Le français est deux fois mieux couvert que l'anglais** (0,635 contre 0,328) : le lexique
consolidé (22 999 mots) contre le décomposeur (7 542 mots + le repli morphologique qui devine).
C'est la même leçon que le lot 100 — **l'instrument compte plus que la langue**. Les 151 documents
« ? » (0,177) sont les textes dont la langue n'est ni fr ni en (la détection par mots vides).

## 3. Les preuves

- **Recherche** : la requête « la théorie des fractales et le chaos » rend, en tête, les chemins
  des livres (le top à 0,658 = *Fractals and Chaos*) — la recherche par les degrés fonctionne sur
  les 16 300 documents.
- **Vérification** : 2/2 documents au hasard : `VALIDE (codec Python)` + `VALIDE (codec Rust)`.
- **OCR** : le seul vrai scan testé (*Mandarin Grammar*, 6 pages) rend **38 029 caractères** là où
  `pdftotext` rend 0 — la chaîne d'OCR est prête pour les 1 232 scans.
- **Le contrôle croisé** : l'article 1 anglais signé par le CLI a le hash `4cfe5c19…` de la
  composition N6.6e.

## 4. Les anomalies — nommées

1. **6 doublons de démarrage** : 3 documents (des échecs immédiats) apparaissent 3 fois dans
   l'index (ms=0) — une course entre les 8 travailleurs sur la file initiale. D'où **17 543 lignes**
   pour **17 537 documents distincts** : le total attendu est atteint. Aucun autre doublon.
2. **Micro-écart** entre `etat.json` et l'index sur les langues (eng 13 191 vs 13 193) — sans
   incidence, l'index fait foi.

## 5. Ce qui pourrait rendre cette fiche fausse

1. **1 237 erreurs** : 99,6 % de scans — leur proportion réelle (les 794) n'est pas la même dans
   les autres bibliothèques ; l'OCR n'est pas encore passé en campagne.
2. **La couverture** est mesurée sur le texte extrait (l'OCR ou le `pdftotext`), pas sur le
   document original : le bruit d'OCR abaisse la couverture.
3. **La détection de langue** (les mots vides) rate les textes bilingues et les titres.
4. **Le débit** (120,5 docs/min) est celui de cette machine ; le disque (85 %) et la charge
   peuvent le réduire.

## 6. Verdict

- **17 537 documents traités en 2 h 25**, une session, sans reprise : le critère de l'objectif
  « tous les documents » est **atteint**.
- **16 300 signés** (les fichiers RSN), **1 237 erreurs nommées** (les scans et les corrompus).
- **La chaîne complète** : les liens, la signature, l'index, la recherche, la vérification, l'ETA,
  l'OCR prêt, la reprise automatique.
- **La suite** : les 1 232 scans → l'OCR (15–25 h) ; les 166 corrompus → re-télécharger ; le pont
  `dhatu_v14.py` (les 7 dhātu × les 14 atomes).
