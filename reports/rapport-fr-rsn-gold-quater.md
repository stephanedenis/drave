# Titres, couvertures et numéraux (F1a-quater) — les 6 golds à 100 % (280/280), gold6 aveugle 34/34, style 93,75 %

> **Ligne de roadmap** : **F1a-quater** (fr-RSN, structure : titres/couvertures/numéraux) · **Date** : 2026-12-21
> **Verdict** : ✅ **les règles de structure gelées classent 100 % des blocs des 6 golds** —
> gold1 88/88, gold2 45/45, gold3 45/45, gold4 36/36, gold5 32/32, **gold6 aveugle 34/34** —
> soit **280/280 blocs (100 %)**, **macro F1 1,000** sur chaque gold, **p = 0,001**
> (1 000 permutations) partout ; le gold6 (34 blocs inédits, code **gelé avant** l'évaluation,
> évalué **une seule fois**) fait **100 %** (majorité 41,18 %, hasard stratifié 30,97 %).
> Le **style** reste **93,75 %** (macro F1 96,43 %, p = 0,001 ; une co-activation
> `vers/exclamatif`). **Les 4 erreurs résiduelles de F1a-ter sont nommées et corrigées** :
> couverture Gutenberg mixte (« The Project Gutenberg eBook of… »), titre de section
> numéroté sur 2 lignes (« Section 1. General Terms… »), marqueur `*** START… ***` (ne
> doit pas être un titre), numéral de chapitre d'une lettre (`I`). **Bancs** : chrF,
> exactitude, sémantique et hash **inchangés** ; blocs titres corrigés (FR Alice 55→60,
> Roméo 70→74 ; EN Alice 5→15, Roméo 13→32), codec compact **651 028 o** (1,455× source,
> ÷16,75), style écart F1b 0,012–0,237 ; T2 rejoué identique hors temps (88,5 s).
> **Limites** : golds d'agent déclarés (pas humains) ; gold1–5 ont guidé les règles, seul
> gold6 est aveugle (34 blocs) ; 100 % sur 280 blocs ne garantit pas 100 % sur tout texte ;
> règles dédiées aux conventions Gutenberg/sections numérotées ; découpage du modèle non
> mesuré ; style inchangé.
> **JSON** : [`fr-rsn-gold-quater.json`](fr-rsn-gold-quater.json) ·
> [`fr-rsn-gold6.json`](fr-rsn-gold6.json) ·
> [`fr-rsn-gold6-final.json`](fr-rsn-gold6-final.json) ·
> **Outil** : [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) (4).

## 1. Les correctifs de F1a-quater

Tous dans `_construire_blocs` de [`../tools/fr_rsn.py`](../tools/fr_rsn.py) (seules les
règles de `titre` changent ; dialogue, liste, tableau, code, citation, vers, style,
ponctuation, morphosyntaxe, codec et packs sont inchangés) :

| correctif | règle | erreur corrigée |
|---|---|---|
| **numéral d'une lettre** | `court = appartenance(mean_len, 0, 1, 60, 95)` (plateau bas dès 1 caractère) | `I` (gold5) |
| **couverture Gutenberg** | `^The Project Gutenberg eBook of\b` → `titre = 1` (bloc 1–2 lignes) | couverture Roméo (gold1) |
| **titre de section numéroté** | `^(section∣chapter∣chapitre∣part∣partie∣livre∣acte∣scene∣scène)\s+<num>\s+\S` sur 1–2 lignes → `titre = 1` | `Section 1. General Terms…` (gold3) |
| **marqueur Gutenberg** | `^\*{2,}\s*(START∣END)\b` → `titre = 0` (le bloc reste `paragraphe`) | `*** START OF THE PROJECT GUTENBERG EBOOK 17989 ***` (gold4) |

Ces règles sont des **conventions de document** (numéraux, en-têtes numérotés, marqueurs
et couverture Gutenberg), pas des règles de langue ; elles ne lisent ni le français ni
l'anglais.

## 2. Les 6 golds (structure)

| gold | blocs | documents | F1a-ter avant | **F1a-quater** | macro F1 | majorité | hasard strat. | p |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| gold1 | 88 | UDHR/Alice/Roméo + 43 format-rsn | 98,86 % | **100 %** (88/88) | 1,0000 | 0,5227 | 0,3259 | 0,001 |
| gold2 | 45 | Monte-Cristo, Tour du monde, Trois mondes | 100 % | **100 %** (45/45) | 1,0000 | 0,4889 | 0,3235 | 0,001 |
| gold3 | 45 | Monte-Cristo, Tour du monde, Vision | 97,78 % | **100 %** (45/45) | 1,0000 | 0,4222 | 0,2879 | 0,001 |
| gold4 | 36 | Monte-Cristo, Tour du monde, Résultats | 97,22 % | **100 %** (36/36) | 1,0000 | 0,5000 | 0,3318 | 0,001 |
| gold5 | 32 | Monte-Cristo, Tour du monde, Carte | 96,88 % | **100 %** (32/32) | 1,0000 | 0,3750 | 0,2500 | 0,001 |
| **gold6 aveugle** | 34 | Monte-Cristo, Tour du monde, Miroir | — | **100 %** (34/34) | **1,0000** | 0,4118 | 0,3097 | 0,001 |
| **tous** | **280** | — | — | **100 %** (280/280) | — | — | — | — |

**Gold6** : 12 blocs aléatoires (graine 20261226) de Monte-Cristo, 12 du Tour du monde et
les 10 blocs de `docs/methode/miroir.md`, lus sans voir les prédictions ; règles **gelées**
avant son évaluation, évalué **une seule fois**, aucune règle modifiée après.

**Par classe sur les 280 blocs** : les 8 types sont à précision = rappel = F1 = **1,000** —
paragraphe **126**, dialogue **66**, titre **47**, liste **17**, tableau **12**, citation
**7**, code **4**, vers **1** (total 280 ; matrices de confusion diagonales dans les JSON
individuels).

**Style** : inchangé à **93,75 %** (15/16, macro F1 96,43 %, p = 0,001) ; l'erreur unique
reste la co-activation `vers_3` (`vers` 0,36 / `exclamatif` 1,00).

## 3. Impact sur les bancs (re-mesuré)

| grandeur | avant F1a-quater | après F1a-quater |
|---|---:|---:|
| F1b chrF complet / `semantique` / `semantique_nu` | 100,00 / 40,82 / 18,63 | **inchangés** |
| F2 chrF complet / `semantique` / `semantique_nu` | 100,00 / 49,73 / 26,11 | **inchangés** |
| FR miroir hash complet / sans_style | 4/4 / 4/4 | **4/4 / 4/4** |
| sonde de style FR / EN | 93,75 % / 100 % | **93,75 % (p 0,005) / 100 % (p 0,045)** |
| blocs `alice_fr` | 55 titres, 849 paragraphes | **60 titres, 844 paragraphes** |
| blocs `romeo_fr` | 70 titres, 337 paragraphes | **74 titres, 333 paragraphes** |
| blocs `alice_en` | 5 titres, 14 dialogues, 768 paragraphes | **15 titres, 2 dialogues, 770 paragraphes** |
| blocs `romeo_en` | 13 titres, 241 paragraphes | **32 titres, 222 paragraphes** |
| codec compact total (4 docs FR) | 652 092 o (1,4574× source) | **651 028 o** (1,4550× source, ÷16,75) |
| T2 fr-RSN (test T0) | 10 460 par., RSN 100 %, sémantique 44,09 / 49,11 | **identique hors temps** (88,5 s) |

Les JSON `fr-rsn-v1.json`, `fr-rsn-en.json`, `fr-rsn-compact.json` et `fr-rsn-t2.json` sont
régénérés ; les fiches F1b/F1c/F2 portent les valeurs mises à jour ; les fiches F0/F1a/
F1a-bis/F1a-ter/F4/F4-bis restent les résultats historiques de leurs commits.

## 4. Ce qui pourrait rendre ce résultat faux

1. **Golds d'agent, pas humains** : 280 étiquettes posées par l'agent ; aucun accord
   inter-annotateurs ni relecture humaine.
2. **Pas de test aveugle large** : gold1–5 ont guidé les règles ; **gold6** est le seul
   échantillon aveugle, et il ne fait que **34 blocs** (dont 14 paragraphes, 11 dialogues,
   6 titres, 2 listes, 1 citation). 280/280 ne prouve pas 100 % sur des documents réels
   hors de ces six échantillons.
3. **Règles dédiées aux conventions Gutenberg et aux en-têtes numérotés** : `The Project Gutenberg eBook of…`, `Section∣Chapter∣Chapitre∣Part∣Partie∣Livre∣Acte∣Scene∣Scène <n>`,
   `*** START/END ***` ; des documents hors Gutenberg ou avec d'autres conventions peuvent
   produire d'autres erreurs de titres/couvertures.
4. **Découpage du modèle** : on mesure le type d'un bloc déjà découpé par le parseur, pas la
   qualité des frontières ; les livres Gutenberg sans ligne vide (Bel-Ami, Germinal, Vingt
   mille lieues, Les Trois Mousquetaires) ne sont toujours pas découpés en blocs (1 bloc
   par document, limite nommée de segmentation).
5. **Style non retravaillé** : 16 extraits ciblés, 1 erreur de co-activation ; le style
   n'est pas mesuré sur un gold aléatoire.
6. **Effets de bord des titres** : les blocs titres ont changé dans les documents du banc
   (titres de chapitres/sections reconnus) ; le chrF, le sémantique et le hash ne changent
   pas, mais le codec compact bouge de 652 092 à 651 028 o et le style écart F1b passe de
   0,012–0,238 à 0,012–0,237.
7. **T2** : seuls les temps changent (88,5 s) ; les métriques T2 restent identiques.

## 5. Décision et prochaine action

**F1a-quater est mesuré, écrit et rejouable** : les 6 golds sont à **100 %** (280/280),
gold6 aveugle **34/34**, style 93,75 %, bancs sémantiques/hash inchangés. **Prochaine
action F5** : gold de style élargi (échantillon aléatoire, co-activation
`vers/exclamatif`) ou **F6** : extension morphologique anglaise par dérivation
(`-er/-est/-ness/-ment/-ful/-less/-able`) pour relever la couverture EN (46,84 %) et la
couverture T2 EN (43,14 %).

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-gold-quater.json`](fr-rsn-gold-quater.json) | synthèse des 6 golds (280/280, 100 %) |
| [`fr-rsn-gold6.json`](fr-rsn-gold6.json) · [`fr-rsn-gold6-final.json`](fr-rsn-gold6-final.json) | gold6 aveugle et son évaluation unique |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | règles `titre` finales (`_construire_blocs`) |
| [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) | évaluateur (4 golds testés dans `test_fr_rsn_gold.py`) |
| [`fr-rsn-v1.json`](fr-rsn-v1.json) · [`fr-rsn-en.json`](fr-rsn-en.json) · [`fr-rsn-compact.json`](fr-rsn-compact.json) · [`fr-rsn-t2.json`](fr-rsn-t2.json) | bancs régénérés |
| [`rapport-fr-rsn-gold-ter.md`](rapport-fr-rsn-gold-ter.md) | fiche F1a-ter (baseline 98,86/100/97,78/97,22/96,88 %) |

```bash
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold6.json --json reports/fr-rsn-gold6-final.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold.json  --json /tmp/gold1-q.json
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn-v1.json --work work/fr-rsn-v1
python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en
```

## 7. Verdict

- **6 golds** : **100 %** sur 280 blocs (macro F1 1,000, p = 0,001), dont **gold6 aveugle
  34/34** ; les 4 erreurs de F1a-ter sont corrigées.
- **Style** : **93,75 %** inchangé (une co-activation).
- **Bancs** : chrF, exactitude, sémantique, hash, sondes et T2 inchangés hors temps ;
  titres enrichis, codec **651 028 o** (÷16,75).
- **Reste** : F5 gold de style élargi ou F6 dérivation morphologique anglaise ; limites
  nommées (golds d'agent, gold6 34 blocs, conventions Gutenberg, segmentation).
