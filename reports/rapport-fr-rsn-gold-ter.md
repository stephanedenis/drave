# Gold structure final (F1a-ter) — 98,86 / 100 / 97,78 / 97,22 % sur 4 golds, 96,88 % sur gold5 aveugle

> **Ligne de roadmap** : **F1a-ter** (fr-RSN, structure : prose citée, titres, listes, dialogues) · **Date** : 2026-12-21
> **Suite** : les règles de titres/couvertures/numéraux finales et le gold6 aveugle sont dans [`rapport-fr-rsn-gold-quater.md`](rapport-fr-rsn-gold-quater.md) (6 golds à 100 %, 280 blocs) ; cette fiche reste le résultat F1a-ter.
> **Verdict** : ✅ **les règles structure corrigées placent les 4 golds à 97,22–100 %** —
> gold1 **98,86 %** (87/88), gold2 **100 %** (45/45), gold3 **97,78 %** (44/45), gold4
> **97,22 %** (35/36) — soit **211/214 blocs (98,60 %)** au total, avec **macro F1 0,982–1,000**
> et **p = 0,001** (1 000 permutations) pour chacun ; et sur le **gold5 aveugle** (32 blocs
> inédits, code gelé, évalué **une seule fois**), **96,88 % (31/32)**, **macro F1 0,9761**,
> p = 0,001. Les **4 erreurs restantes** sont toutes des **frontières titre/paragraphe**
> (couverture mixte « The Project Gutenberg eBook… », « Section 1… » sur 2 lignes, marqueur
> `*** START… ***`, numéral de chapitre `I`) ; **dialogue, liste, tableau, code, citation et
> vers sont à 100 %** sur les 246 blocs des cinq golds (43/43 dialogues, 13/13 listes,
> 9/9 tableaux, 4/4 codes, 5/5 citations, 1/1 vers). Le **style** reste **93,75 %**
> (macro F1 96,43 %, p = 0,001 ; 1 co-activation `vers/exclamatif`). Les bancs F1b/F2
> gardent chrF, exactitude, sémantique et hash **inchangés** ; les sondes de style passent à
> **93,75 %** (FR, p = 0,005) et **100 %** (EN, p = 0,045), le codec compact à **652 092 o**
> (1,4574× la source, ÷16,72). **Limites** : golds d'agent (pas humains), découpage du modèle,
> chaque gold1–4 a guidé une règle (le gold5 aveugle est le seul chiffre hors conception),
> échantillons petits, titres mixtes non couverts, style inchangé.
> **JSON** : [`fr-rsn-gold5-final.json`](fr-rsn-gold5-final.json) ·
> [`fr-rsn-gold1-final.json`](fr-rsn-gold1-final.json) ·
> [`fr-rsn-gold2-final.json`](fr-rsn-gold2-final.json) ·
> [`fr-rsn-gold3-final.json`](fr-rsn-gold3-final.json) ·
> [`fr-rsn-gold4-final.json`](fr-rsn-gold4-final.json) ·
> **Gold5** : [`fr-rsn-gold5.json`](fr-rsn-gold5.json) ·
> **Outil** : [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (17) ·
> [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) (4).

## 1. Les correctifs de F1a-ter

Tous dans les règles de structure de [`../tools/fr_rsn.py`](../tools/fr_rsn.py) (le style,
la ponctuation, la morphosyntaxe, la table, le codec et le pack `en` sont inchangés) :

| correctif | règle | erreur corrigée |
|---|---|---|
| **prose citée** | suppression de `quote_court` : une prose à citations (`«… dit-il`) est un `paragraphe` ; le dialogue exige un tiret de réplique ou une marque de locuteur | 8 `paragraphe→dialogue` (Alice, gold1), 2 (gold2), 4 (gold3), 2 (gold4) |
| **titre 2 lignes** | `une = trap(nl, 0, 1, 2, 3.5)` : un bloc de 1–2 lignes en majuscules est un `titre` | `XXXIV QUI PROCURE…` (gold2) |
| **puces** | `md_list` reconnaît `• • ▪ ◦ ‣` | `• You pay…` (gold3) |
| **item multi-lignes** | première ligne à puce + continuations indentées → `liste` | liste Gutenberg `1.F.2…` / `•` (gold3) |
| **dialogue long** | premier tiret `--`/`—`/`–` d'un bloc → `dialogue` même si une seule ligne sur N porte le tiret | `--Dame!…` (gold4, 5 lignes) |
| **locuteur** | marque de locuteur seulement si elle est en **première** ligne d'un bloc multi-lignes ou inline `--` | `DAMAGE.` en fin de bloc légal (gold4) |

## 2. Les cinq golds

| gold | blocs | documents | avant F1a-ter | **final** | macro F1 final | majorité | hasard strat. | p |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| gold1 | 88 | UDHR/Alice/Roméo + 43 format-rsn | 89,77 % | **98,86 %** (87/88) | 0,9937 | 0,5227 | 0,3302 | 0,001 |
| gold2 | 45 | Monte-Cristo, Tour du monde, Trois mondes | 93,33 % | **100 %** (45/45) | 1,0000 | 0,4889 | 0,3235 | 0,001 |
| gold3 | 45 | Monte-Cristo, Tour du monde, Vision | 86,67 % | **97,78 %** (44/45) | 0,9831 | 0,4222 | 0,2928 | 0,001 |
| gold4 | 36 | Monte-Cristo, Tour du monde, Résultats | 88,89 % | **97,22 %** (35/36) | 0,9824 | 0,5000 | 0,3225 | 0,001 |
| **gold5 aveugle** | 32 | Monte-Cristo, Tour du monde, Carte | — | **96,88 %** (31/32) | **0,9761** | 0,3750 | 0,2500 | 0,001 |
| **tous** | **246** | — | — | **98,37 %** (242/246) | — | — | — | — |

**Golds 1–4** : 211/214 (98,60 %), **gold5** : 31/32 (96,88 %) — code **gelé avant** le gold5,
évalué une seule fois, aucune règle modifiée après.

**Par classe sur les 5 golds (246 blocs)** :

| classe | support | corrects | précision | rappel | F1 |
|---|---:|---:|---:|---:|---:|
| dialogue | 43 | 43 | 1,000 | 1,000 | **1,000** |
| liste | 13 | 13 | 1,000 | 1,000 | **1,000** |
| tableau | 9 | 9 | 1,000 | 1,000 | **1,000** |
| code | 4 | 4 | 1,000 | 1,000 | **1,000** |
| citation | 5 | 5 | 1,000 | 1,000 | **1,000** |
| vers | 1 | 1 | 1,000 | 1,000 | **1,000** |
| paragraphe | 105 | 104 | 0,981 | 0,990 | 0,986 |
| titre | 34 | 32 | 0,970 | 0,941 | 0,955 |

**Les 4 erreurs, nommées** : gold1 `The Project Gutenberg eBook of Roméo et Juliette`
(couverture mixte → `paragraphe`) ; gold3 `Section 1. General Terms…` (titre mixte sur
2 lignes → `paragraphe`) ; gold4 `*** START OF THE PROJECT GUTENBERG EBOOK 17989 ***`
(marqueur tout-en-majuscules → `titre`) ; gold5 `I` (numéral de chapitre d'une lettre →
`paragraphe`). Aucune erreur de dialogue, liste, tableau, code, citation ou vers.

**Style** : inchangé à **93,75 %** (15/16, macro F1 96,43 %, p = 0,001) ; l'erreur unique
reste la co-activation `vers_3` (`vers` 0,36 / `exclamatif` 1,00).

## 3. Impact sur les bancs et les sondes (re-mesuré)

| grandeur | avant F1a-ter | après F1a-ter |
|---|---:|---:|
| F1b chrF complet / `semantique` / `semantique_nu` | 100,00 / 40,82 / 18,63 | **inchangés** |
| F2 chrF complet / `semantique` / `semantique_nu` | 100,00 / 48,75 / 25,03 | **inchangés** |
| FR miroir hash complet / sans_style | 4/4 / 4/4 | **4/4 / 4/4** |
| **sonde de style FR** | 81,25 % (p 0,005) | **93,75 %** (30/32, p 0,005 ; nul 26,98 % ± 18,09 %, max 81,25 %) |
| **sonde de style EN** | 100 % (p 0,005) | **100 %** (24/24, p **0,045** ; nul 33,6 % ± 28,9 %, max 100 %) |
| `format_rsn_md` blocs | 4 listes | **4 listes, 0 dialogue** |
| `alice_fr` blocs | 539 dialogues, 322 paragraphes | **12 dialogues, 14 listes, 849 paragraphes, 26 vers** |
| `romeo_fr` blocs | 865 dialogues, 340 paragraphes, 70 titres | **864 dialogues, 4 listes, 337 paragraphes, 70 titres, 8 vers** |
| `alice_en` blocs | 14 dialogues, 768 paragraphes, 23 vers | **14 dialogues, 768 paragraphes, 23 vers, 9 listes, 5 titres** |
| `romeo_en` blocs | 842 dialogues, 239 paragraphes | **840 dialogues, 241 paragraphes** |
| codec compact total (4 docs FR) | 650 872 o (1,455× source) | **652 092 o** (1,4574× source, ÷16,72) |

Les JSON `fr-rsn-v1.json`, `fr-rsn-en.json` et `fr-rsn-compact.json` sont régénérés ; les
fiches F1b/F1c/F2 portent les valeurs mises à jour. Les fiches F0/F1a/F1a-bis restent les
baselines historiques de leurs commits.

## 4. Ce qui pourrait rendre ce résultat faux

1. **Golds d'agent, pas humains** : les 246 étiquettes sont posées par l'agent ; pas
   d'accord inter-annotateurs ni de relecture humaine.
2. **Chaque gold1–4 a guidé une règle** : gold1 a motivé `quote_court`/listes (`F1a-bis`),
   gold2 le titre 2 lignes, gold3 les puces/items multi-lignes, gold4 le dialogue long et le
   locuteur en tête. Seul le **gold5 aveugle** (31/32, 96,88 %) est un chiffre hors
   conception — et il ne porte que 32 blocs.
3. **Frontières titre/paragraphe non résolues** : couvertures mixtes, titres mixtes sur
   2 lignes, marqueurs Gutenberg, numéraux d'un caractère. Les traiter demande des règles
   typographiques supplémentaires (ou un petit lexique de marqueurs) à valider sur un
   **sixième** échantillon aveugle.
4. **Découpage du modèle** : on mesure le type d'un bloc déjà découpé par le parseur, pas
   la qualité de la segmentation ; les livres Gutenberg sans ligne vide (Bel-Ami, Germinal,
   Vingt mille lieues, Les Trois Mousquetaires) ne sont toujours PAS découpés en blocs
   (1 bloc par document, limite de segmentation nommée).
5. **Sonde de style anglaise** : 100 % mais **p = 0,045** (3 classes, 24 chunks, le contrôle
   permuté atteint parfois 100 %) ; la sonde française monte à 93,75 % (p = 0,005). Les
   profils de style changent (Alice FR : dialogue 0,02 au lieu de 0,40 ; prose dense 0,39,
   narration 0,76) : c'est le prix de la correction de `quote_court` (les citations en prose
   ne sont plus des blocs `dialogue`), et le rapport F1b/F2 a été mis à jour.
6. **Le style n'est pas corrigé** : une seule erreur (`vers_3` → `exclamatif`) et un gold de
   16 extraits ciblés.
7. **Aucun réglage sur les seuils flous** : seules les règles discrètes de structure ont
   changé ; le flou (défuzzification max, trapèzes, produit/max) est inchangé.

## 5. Décision et prochaine action

**F1a-ter est mesuré, écrit et rejouable** : la structure passe de 87,50/93,33/86,67/88,89 %
(4 golds) à **98,86/100/97,78/97,22 %**, et **96,88 %** sur le gold5 aveugle ; tous les
types hors titre/paragraphe sont à 100 % sur 246 blocs. **Prochaine action F3/T2** :
brancher le pack `fr-RSN` dans les modules langue de traduction (session T) ; puis
**F1a-quater** : marqueurs de titres/couvertures et numéraux sur un 6e gold aveugle, et
**F4** : extension du lexique anglais (couverture 33–48 %).

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-gold3.json`](fr-rsn-gold3.json) · [`fr-rsn-gold4.json`](fr-rsn-gold4.json) · [`fr-rsn-gold5.json`](fr-rsn-gold5.json) | golds 3, 4 et aveugle 5 (labels, extraits, documents) |
| [`fr-rsn-gold1-final.json`](fr-rsn-gold1-final.json) · [`fr-rsn-gold2-final.json`](fr-rsn-gold2-final.json) · [`fr-rsn-gold3-final.json`](fr-rsn-gold3-final.json) · [`fr-rsn-gold4-final.json`](fr-rsn-gold4-final.json) · [`fr-rsn-gold5-final.json`](fr-rsn-gold5-final.json) | évaluations finales |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | règles structure finales (prose citée, titres 2 lignes, puces, item multi-lignes, dialogue long, locuteur) |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) · [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) | 17 tests modèle + 4 tests gold |
| [`rapport-fr-rsn-gold.md`](rapport-fr-rsn-gold.md) · [`rapport-fr-rsn-gold-bis.md`](rapport-fr-rsn-gold-bis.md) | baselines F1a (87,50 %) et F1a-bis (89,77/93,33 %) conservées |

```bash
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold.json  --json reports/fr-rsn-gold1-final.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold2.json --json reports/fr-rsn-gold2-final.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold3.json --json reports/fr-rsn-gold3-final.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold4.json --json reports/fr-rsn-gold4-final.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold5.json --json reports/fr-rsn-gold5-final.json
python3 tools/tests/test_fr_rsn_gold.py -v
```

## 7. Verdict

- **4 golds** : 98,86 / 100 / 97,78 / 97,22 % (211/214 = 98,60 %), macro F1 0,982–1,000,
  p = 0,001 ; **gold5 aveugle** : **96,88 %** (31/32), macro F1 0,9761, p = 0,001.
- **246 blocs, 6 types hors titre/paragraphe à 100 %** ; 4 erreurs restantes = frontières
  titre/paragraphe.
- **Bancs intacts** : chrF, exactitude, sémantique, hash inchangés ; sondes FR 93,75 % /
  EN 100 % (p EN 0,045) ; codec **652 092 o** (÷16,72).
- **Reste** : F3/T2 intégration, F1a-quater (titres/couvertures), F4 (lexique anglais).
