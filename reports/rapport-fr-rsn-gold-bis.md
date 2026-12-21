# Gold tenu à l'écart et correctif dialogue/liste (F1a-bis) — gold1 89,77 %, gold2 93,33 %, macro F1 95,24–95,93 %

> **Suite** : la version finale (règles `quote_court`/titres 2 lignes/`•`) et le gold aveugle sont dans [`rapport-fr-rsn-gold-ter.md`](rapport-fr-rsn-gold-ter.md) ; cette fiche reste le résultat F1a-bis.
> **Ligne de roadmap** : **F1a-bis** (fr-RSN, correction structure sur gold tenu à l'écart) · **Date** : 2026-12-21
> **Verdict** : ✅ **le correctif ciblé — reconnaître le tiret double Gutenberg `--` comme
> dialogue et rendre la priorité aux listes Markdown — améliore le gold1 de 87,50 à 89,77 %
> (macro F1 90,54 → 95,24 %, p = 0,001) et le **gold tenu à l'écart** de **64,44 % (29/45) à
> 93,33 % (42/45)** (macro F1 69,16 → **95,93 %**, p = 0,001)**. Le style reste à **93,75 %**
> (macro F1 96,43 %, p = 0,001). Les **3 erreurs résiduelles** de gold2 sont nommées :
> 2 paragraphes à citations classés `dialogue` et 1 titre en majuscules sur 2 lignes classé
> `paragraphe` ; le correctif n'a **pas** été étendu pour les corriger (pas de sur-ajustement
> sur le gold tenu à l'écart). Les bancs F1b/F2 sont **inchangés** sur chrF, exactitude,
> sémantique et hash ; seuls les comptes de blocs et quelques décimales de style changent
> (listes Markdown 2→4 dans `format-rsn.md`, 2 paragraphes d'Alice → dialogue, 1 paragraphe
> de Roméo EN → dialogue), et le codec compact passe de 651 580 à **650 872 o** (1,4547× la
> source, ÷16,75). **Dispositif** : gold2 = 45 blocs (15 aléatoires par nouveau document,
> graine 20261222 : Monte-Cristo, Tour du monde en 80 jours, `docs/theorie/trois-mondes.md`),
> lus sans voir les prédictions ; gold1 = 88 blocs de F1a ; règles évaluées avant/après.
> **Limites** : gold d'agent, pas humain ; découpage du modèle ; gold2 évalué une fois après
> un correctif conçu sur gold1 ; erreurs résiduelles non corrigées ; classes rares.
> **JSON** : [`fr-rsn-gold2-mesure.json`](fr-rsn-gold2-mesure.json) ·
> [`fr-rsn-gold-v2-mesure.json`](fr-rsn-gold-v2-mesure.json) ·
> **Gold2** : [`fr-rsn-gold2.json`](fr-rsn-gold2.json) ·
> **Outil** : [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py).

## 1. Le correctif

Deux changements **ciblés** dans `_features_ligne` / `_construire_blocs` de
[`../tools/fr_rsn.py`](../tools/fr_rsn.py), sans toucher aux autres règles :

1. **Dialogue** : un tiret double en tête de ligne (`--Oh!`, convention Gutenberg française)
   est reconnu comme tiret de dialogue, au même titre que `—`/`–` et que la marque de
   locuteur `NAME.--` ; le **simple** tiret de liste Markdown (`- item`) n'est plus un tiret
   de dialogue.
2. **Liste** : `md_list` n'est plus désactivé par un tiret de dialogue (`md_list = md_list_brut`) ;
   les listes Markdown à tirets longs (qui finissaient par un point) ne basculent plus en
   `dialogue`.

**Ce qui n'a pas changé** : la règle `quote_court` (prose citée → dialogue), la règle de
titre (ligne unique courte en majuscules), les seuils flous, la ponctuation, le style, la
morphosyntaxe, la table de réalisation, le codec compact, le pack anglais.

## 2. Gold tenu à l'écart (gold2) : avant / après

**Gold2** : **45 blocs** dans **3 nouveaux documents** absents de gold1 et du banc des
règles — 15 blocs aléatoires (graine 20261222) de `monte-cristo/fr.txt`, 15 de
`tour-du-monde-80-jours/fr.txt`, 15 de `docs/theorie/trois-mondes.md` ; mêmes 8 types.

| mesure | avant correctif | **après correctif** | majorité | hasard stratifié |
|---|---:|---:|---:|---:|
| justesse | 0,6444 (29/45) | **0,9333** (42/45) | 0,4889 | 0,3205 |
| macro F1 | 0,6916 | **0,9593** | — | — |
| contrôle 1 000 permutations | p = 0,001 | **p = 0,001** | — | — |

**Erreurs avant** : 11 `dialogue` → `paragraphe` (les blocs `--…` de Monte-Cristo et du Tour
du monde n'étaient pas reconnus), 2 `liste` → `dialogue` (listes Markdown à tirets longs),
2 `paragraphe` → `dialogue` (prose à citations), 1 `titre` → `paragraphe` (titre sur 2 lignes).
**Erreurs après** : **2 `paragraphe` → `dialogue`** (`«Ah! si Votre Excellence…` et
`«Votre Honneur veut rire?…`) et **1 `titre` → `paragraphe`** (`XXXIV QUI PROCURE…`, titre
en majuscules sur 2 lignes). Les 42 autres blocs sont corrects, dont **11/11 dialogues**
(`--`) et **3/3 listes**.

## 3. Gold1 (88 blocs) : avant / après

| mesure | F1a avant | **F1a-bis après** |
|---|---:|---:|
| justesse | 0,8750 (77/88) | **0,8977** (79/88) |
| macro F1 | 0,9054 | **0,9524** |
| `liste` rappel | 0,500 (2/4) | **1,000** (4/4) |
| `dialogue` précision | 0,565 | **0,619** |
| style (16 extraits) | 0,9375 (macro F1 0,9643) | **0,9375** (inchangé) |
| contrôle permuté | p = 0,001 | **p = 0,001** |

**Erreurs résiduelles gold1** : **8 `paragraphe` → `dialogue`** (prose citée d'Alice) et
**1 `titre` → `paragraphe`** (ligne de couverture mixte « The Project Gutenberg eBook of
Roméo et Juliette »). Elles sont laissées pour **F1a-ter** : corriger `quote_court` et les
titres sur 2 lignes demanderait un **troisième** gold tenu à l'écart, pour ne pas sur-ajuster.

## 4. Impact sur les bancs F1b/F2 (re-mesuré après correctif)

| grandeur | avant | après | statut |
|---|---:|---:|---|
| F1b chrF complet / `semantique` / `semantique_nu` | 100,00 / 40,82 / 18,63 | **inchangés** | identique |
| F2 chrF complet / `semantique` / `semantique_nu` | 100,00 / 48,75 / 25,03 | **inchangés** | identique |
| FR miroir hash complet / sans_style | 4/4 / 4/4 | **4/4 / 4/4** | identique |
| FR sonde de style | 81,25 % (p 0,005) | **81,25 % (p 0,005)** | identique |
| EN sonde de style | 100 % (p 0,005) | **100 % (p 0,005)** | identique |
| `format_rsn_md` blocs | 2 listes, 2 dialogues | **4 listes, 0 dialogue** | changé (attendu) |
| `alice_fr` blocs | 537 dialogues, 324 paragraphes | **539 dialogues, 322 paragraphes** | changé (2 lignes `--`) |
| `romeo_en` blocs | 841 dialogues, 240 paragraphes | **842 dialogues, 239 paragraphes** | changé (1 ligne `--`) |
| codec compact total (4 docs FR) | 651 580 o (1,456× source) | **650 872 o (1,4547× source, ÷16,75)** | mis à jour |

Les JSON `fr-rsn-v1.json`, `fr-rsn-en.json` et `fr-rsn-compact.json` ont été **régénérés**
avec le correctif ; les fiches F1b/F1c/F2 portent les valeurs mises à jour. Les résultats F0
et F1a restent les baselines historiques de leurs commits.

## 5. Ce qui pourrait rendre ce résultat faux

1. **Gold d'agent déclaré, pas humain** : les 45 étiquettes de gold2 et les 88 de gold1
   sont posées par l'agent ; pas d'accord inter-annotateurs.
2. **Gold2 n'est pas vierge pour tout** : le correctif (tiret `--` + liste) a été conçu
   après l'analyse de gold1 et de la convention Gutenberg, puis évalué **une fois** sur
   gold2 (64,44 % → 93,33 %). Les erreurs résiduelles de gold2 ont été nommées mais **non**
   utilisées pour modifier les règles ; c'est pourquoi la règle de titre sur 2 lignes et
   `quote_court` n'ont pas été touchées.
3. **Découpage du modèle** : les blocs gold2 sont ceux du parseur ; on mesure le type, pas
   la frontière.
4. **Échantillon petit** : 45 blocs (11 dialogues, 3 listes, 1 citation, 0 vers dans gold2) ;
   `trois-mondes.md` pèse un tiers du gold2 ; les classes rares n'ont pas de support.
5. **Les documents Gutenberg sans ligne vide** (Bel-Ami, Germinal, Vingt mille lieues,
   Les Trois Mousquetaires, etc.) ne sont **pas** découpés en blocs par le parseur
   (1 bloc par document) : gold2 a dû être pris sur Monte-Cristo, le Tour du monde et un
   Markdown. C'est une limite de segmentation nommée, hors du périmètre F1a-bis.
6. **Le style n'est pas corrigé** : l'erreur `vers_3` → `exclamatif` reste ; le gold de style
   n'a pas changé.

## 6. Décision et prochaine action

**F1a-bis est mesuré, écrit et rejouable** : le correctif ciblé fait passer gold2 de
64,44 % à **93,33 %** (macro F1 95,93 %, p = 0,001) et gold1 à **89,77 %** (macro F1
95,24 %) sans toucher aux bancs sémantiques, ni au hash, ni aux sondes de style.
**Prochaine action F1a-ter** : `quote_court` (prose citée) et titres sur 2 lignes, évalués
sur un **troisième** gold tenu à l'écart ; puis **F3/T2** : brancher le pack `fr-RSN` dans
les modules langue de traduction.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-gold2.json`](fr-rsn-gold2.json) | gold tenu à l'écart : 45 blocs, 3 nouveaux documents, labels et extraits |
| [`fr-rsn-gold2-mesure.json`](fr-rsn-gold2-mesure.json) | évaluation gold2 après correctif (93,33 %, macro F1 95,93 %, p 0,001) |
| [`fr-rsn-gold-v2-mesure.json`](fr-rsn-gold-v2-mesure.json) | évaluation gold1 après correctif (89,77 %, macro F1 95,24 %) |
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | correctif ciblé `_features_ligne` (tiret `--`, priorité liste) |
| [`../tools/fr_rsn_gold.py`](../tools/fr_rsn_gold.py) | évaluateur acceptant les documents externes de gold2 |
| [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) | tests gold (dont gold2) |
| [`rapport-fr-rsn-gold.md`](rapport-fr-rsn-gold.md) | fiche F1a (baseline 87,50 %) conservée |

```bash
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold.json --json reports/fr-rsn-gold-v2-mesure.json
python3 tools/fr_rsn_gold.py --gold reports/fr-rsn-gold2.json --json reports/fr-rsn-gold2-mesure.json
python3 tools/tests/test_fr_rsn_gold.py -v
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn-v1.json --work work/fr-rsn-v1
python3 tools/fr_rsn.py --mesurer-en --json reports/fr-rsn-en.json --work work/fr-rsn-en
```

## 8. Verdict

- **Gold tenu à l'écart** : **93,33 %** (42/45), macro F1 **95,93 %**, p = 0,001 — contre
  64,44 % avant le correctif ; 11/11 dialogues `--` et 3/3 listes retrouvés.
- **Gold1** : **89,77 %** (79/88), macro F1 **95,24 %**, p = 0,001 ; style inchangé
  **93,75 %** (macro F1 96,43 %).
- **Bancs intacts** : chrF, exactitude, sémantique, hash, sondes de style inchangés ; seuls
  les comptes de blocs et 650 872 o de codec (au lieu de 651 580) changent.
- **Reste F1a-ter** : prose citée (`quote_court`), titres sur 2 lignes ; puis F3/T2.
