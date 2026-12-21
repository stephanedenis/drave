# Modules langue T2 fr/en portés par fr-RSN (F3/T2) — 10 460 paragraphes test T0 : RSN valides 100 %, complet exact 100 %, sémantique FR 44,14 / EN 49,14 contre nu 17,53 / 21,67

> **Lignes de roadmap** : **F3/T2** (fr-RSN → modules langue de traduction) et **T2** (partiel) · **Date** : 2026-12-21
> **Mise à jour F8 (21/12)** : mots fermés exclus du contenu FR (couverture 0,6774, nu 17,52, table 115) ; voir [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md).
> **Mise à jour F7-ter (21/12)** : morphologie FR par défaut dans T2 FR → couverture **0,6948**, sémantique **44,14**, nu 17,53, delta 26,61, table 120 entrées ; EN inchangé ; voir [`rapport-fr-rsn-lex-fr-ter.md`](rapport-fr-rsn-lex-fr-ter.md).
> **Verdict** : ✅ **les modules T2 `fr` et `en` existent et passent le contrat d'analyse et de
> réalisation sur le test T0** : **4 739 paragraphes français** et **5 721 paragraphes anglais
> uniques** du split test T0 (10 460 au total, 2,41 Mo) → **RSN valides 100 %**
> (4 739/4 739 et 5 721/5 721), **réalisation complète exacte 100 %** (chrF 100,00) ; en
> réalisation **sémantique** (sans formes de contenu, table apprise sur le **train T0**
> seulement, fuite de lignes longues **0**), chrF moyen **FR 44,14** contre **17,53** en
> `semantique_nu` (**+26,61**) et **EN 49,14** contre **21,67** (**+27,46**) ; lignes de
> structure identiques 4 739/4 739 (FR) et 5 406/5 721 (EN, 94,49 %), miroir hash 100 %,
> accord d'atomes 1,000, déterminisme 50/50 sur échantillon. **Langues non couvertes** :
> `de` et `es` sont **refusées** nommément (`FR_RSN_LANGUE`) — 1 425 exemples `de` et 2 023
> `es` du test T0 ne sont pas prétendus. **Parité Python/Rust : non faite** (aucun port Rust
> de fr-RSN) — critère T2 encore ouvert. **Dispositif** : module
> [`../tools/traduction_rsn_t2_fr_rsn.py`](../tools/traduction_rsn_t2_fr_rsn.py) ;
> tables `(atome, POS, traits) → forme` apprises sur le train T0 (3,42 Mo FR, 3,95 Mo EN ;
> 120 et 181 entrées), évaluation sur texte source en langue (pas traduction) ;
> **contrôles** : ablation `semantique_nu`, langues refusées, fuite train/test 0,
> déterminisme. **Limites** : `fr`/`en` seulement ; pas de Rust ; `complet` exact par
> construction ; couverture lexicale 69,48 % FR / 43,58 % EN ; la table T0 est une
> réalisation, pas un décodeur de traduction ; 3 documents du banc fr-RSN ne sont pas T0.
> **JSON** : [`fr-rsn-t2.json`](fr-rsn-t2.json) ·
> **Spécification** : [`../docs/implantation/modules-langue-fr-rsn.md`](../docs/implantation/modules-langue-fr-rsn.md) ·
> **Tests** : [`../tools/tests/test_traduction_rsn_t2_fr_rsn.py`](../tools/tests/test_traduction_rsn_t2_fr_rsn.py) (2).

## 1. Le module T2 fr-RSN

```python
from tools import traduction_rsn_t2_fr_rsn as t2
doc = t2.analyser(texte, "fr")                # ou "en" ; "de"/"es" -> RefusFrRSN(FR_RSN_LANGUE)
sortie = t2.realiser(doc, "complet")           # exact par construction
sortie = t2.realiser(doc, "semantique", table=table)  # table apprise sur train T0
table = t2.table_depuis_textes(texte_train, "fr")      # ou "en"
```

- **Analyse** : `analyser_fr` / `analyser_en` (même moteur universel structure/style,
  pack français ou anglais ; morphologie anglaise par défaut depuis F4-bis).
- **Réalisation** : modes fr-RSN `complet`, `sans_style`, `sans_structure`, `semantique`,
  `semantique_nu` ; la réalisation sémantique lit ponctuation + morphosyntaxe fermée et la
  table `(atome, POS, traits) → forme`.
- **Langues** : `fr` et `en` couvertes (langues du corpus T0) ; `de`/`es` refusées
  explicitement ; aucune langue hors corpus n'est prétendue.
- **Parité Python/Rust** : absente (aucun port Rust de `fr_rsn.py`) ; c'est un critère T2
  **non satisfait**, nommé dans le JSON et la roadmap.

La spécification d'implantation est dans
[`../docs/implantation/modules-langue-fr-rsn.md`](../docs/implantation/modules-langue-fr-rsn.md).

## 2. Banc T2 sur le test T0

**Protocole** : lecture des 16 fichiers `work/traduction-rsn/bench/*.jsonl` (26 321
exemples) ; paragraphes uniques du split **test** : texte source `en` (tous les fichiers)
et texte cible `fr` (12 paires en→fr) ; **tables apprises sur le split train T0**
uniquement (3 418 152 o FR, 3 948 132 o EN), jamais sur le test ; contrôle de fuite par
lignes longues (≥ 40 car.) **0** dans les deux langues ; durée totale **~92 s** CPU
(dont construction des tables ~12,4 s + ~15,2 s).

| métrique | **FR** (4 739 paragraphes) | **EN** (5 721 paragraphes) |
|---|---:|---:|
| octets test | 1 106 487 | 1 308 551 |
| RSN valides | **4 739 / 4 739 (100 %)** | **5 721 / 5 721 (100 %)** |
| jetons du corps | 221 214 | 282 342 |
| **couverture lexicale moyenne** | **0,6948** | **0,4358** |
| inconnu / confiance moyens | 0,3052 / 0,2030 | 0,5642 / 0,1372 |
| déterminisme (50 par.) | 50 / 50 | 50 / 50 |
| **réalisation complète exacte** | **4 739 / 4 739 (100 %)** | **5 721 / 5 721 (100 %)** |
| chrF complet moyen | 100,00 | 100,00 |
| **réalisation sémantique chrF moyen** | **44,14** | **49,14** |
| lignes de structure identiques (sém.) | 4 739 / 4 739 (100 %) | 5 406 / 5 721 (94,49 %) |
| miroir hash identique (sém.) | 4 739 / 4 739 (100 %) | 5 721 / 5 721 (100 %) |
| accord d'atomes moyen (sém.) | 1,000 | 1,000 |
| **`semantique_nu` chrF moyen** | **17,53** | **21,67** |
| **delta sémantique − nu** | **+26,61** | **+27,46** |
| table (entrées) | 120 | 181 |

## 3. Contrôles

| contrôle | résultat |
|---|---|
| langues `de` / `es` | refusées **`FR_RSN_LANGUE`** (test) ; 1 425 ex. `de` + 2 023 ex. `es` du test T0 **non prétendus** |
| fuite lignes longues table train ↔ test | **0** FR, **0** EN |
| ablation `semantique_nu` | **−26,61** FR, **−27,46** EN : la ponctuation + morphosyntaxe fermée portent le sémantique |
| déterminisme de l'analyse | 50/50 FR, 50/50 EN |
| réalisation complète | exacte 100 % : vérifie le contrat d'aller-retour, pas la qualité linguistique |
| `de`/`es` non couverts | aucun score calculé pour eux ; pas de langue hors corpus |

## 4. Ce qui pourrait rendre ce résultat faux

1. **Pas de traduction** : T2 mesure l'analyse et la réalisation **dans la même langue**
   (source → RSN → surface source) ; ce n'est pas le pipeline T1/T3 interlingua. Le chrF
   sémantique de 44–49 est une **reconstruction** à partir du squelette, pas une traduction.
2. **`complet` exact par construction** : 100 % est un test de contrat (l'analyse porte
   les formes), pas une performance de génération ; le mode sémantique est la mesure utile.
3. **Couverture lexicale** : 69,48 % FR et 43,58 % EN (test T0, paragraphes uniques) ;
   l'anglais utilise la morphologie par défaut (F4-bis), le français le lexique V14 ; les
   mots inconnus restent hors des atomes de contenu.
4. **Table T0** : 120 entrées FR / 181 EN apprises sur 3,4/3,9 Mo de train ; elles ne
   contiennent que des formes vues, avec une seule forme par `(atome, POS, traits)`. La
   fuite est contrôlée par lignes longues exactes, pas par similarité sémantique.
5. **Lignes de structure EN** : 94,49 % (315 paragraphes sur 5 721 différents) alors que
   le miroir hash est 100 % — la signature de lignes dépend du découpage des jetons après
   réalisation sémantique ; ce n'est pas une perte de structure complète.
6. **Pas de parité Rust** : le critère T2 « parité Python/Rust » n'est pas rempli ; aucun
   port Rust de fr-RSN n'existe, la porte de parité n'est pas testée.
7. **Déduplication par texte** : les paragraphes uniques sont dédupliqués par sha de
   source/cible ; 4 739 cibles FR et 5 721 sources EN vs 5 724 exemples test T0 (certaines
   paires partagent le même texte source, notamment les paires en→fr et exploratoires).
8. **Pas de gold humain** : les scores de reconstruction sémantique ne sont pas validés
   par une lecture humaine ; T2 reste un banc de couverture et de contrat.

## 5. Décision et prochaine action

**F3/T2 est mesuré, écrit et rejouable pour `fr` et `en`** : les modules T2 fr-RSN passent
le contrat d'analyse et de réalisation sur 10 460 paragraphes test T0, avec tables T0
hors test et contrôles négatifs ; **T2 est partiel** : `de`/`es` restent à faire et la
parité Rust est absente. **Prochaine action T2/T3** : modules `de`/`es` (session T) et
parité Python/Rust ; **F1a-quater** : titres/couvertures/numéraux sur un 6e gold aveugle.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-t2.json`](fr-rsn-t2.json) | résultat strict T2 : dispositif, résultats FR/EN, contrôles, limites |
| [`../tools/traduction_rsn_t2_fr_rsn.py`](../tools/traduction_rsn_t2_fr_rsn.py) | module T2 fr-RSN (API, tables T0, banc, CLI `--mesurer`) |
| [`../tools/tests/test_traduction_rsn_t2_fr_rsn.py`](../tools/tests/test_traduction_rsn_t2_fr_rsn.py) | 2 tests (aller-retour FR/EN, sémantique + refus langues/mode) |
| [`../docs/implantation/modules-langue-fr-rsn.md`](../docs/implantation/modules-langue-fr-rsn.md) | spécification d'implantation des modules T2 fr-RSN |
| `work/traduction-rsn/bench/*.jsonl` | banc T0 (hors dépôt, 16 fichiers, split train/test) |

```bash
python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json
python3 tools/tests/test_traduction_rsn_t2_fr_rsn.py -v
```

## 7. Verdict

- **Modules T2 `fr`/`en`** : RSN valides **10 460/10 460 (100 %)**, réalisation complète
  exacte **100 %**, sémantique **FR 44,14** / **EN 49,14** contre `semantique_nu`
  **17,53** / **21,67** (delta **+26,61 / +27,46**), miroir hash 100 %, déterminisme 50/50.
- **Contrôles** : `de`/`es` refusés (`FR_RSN_LANGUE`), fuite train/test 0, ablation
  `semantique_nu` négative ; **pas de parité Rust**.
- **T2 partiel** : `fr`/`en` faits ; `de`/`es` et parité Rust restent ouverts.
