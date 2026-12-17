# N1 — projection neutre de la RSN v1 : la fuite de surface tombe à 0 dans les corps, le miroir sémantique reste **28/64**

> **Ligne de roadmap** : **N** (modèle natif à trois niveaux, N1 surface) · **Date** : 2026-12-17
> **Verdict** : ✅ **la projection neutre est opérante et déterministe** — sur les **64 phrases
> réelles** (59 fr + 5 en) du banc N1, les **171 prédications** sont conservées à l'identique
> (`171/171`, `64/64` phrases), et tous les faits de surface disparaissent des **corps** :
> `langue` **2 438/2 438 → 0/171**, spans/offsets **2 438 → 0**, faits de surface (`graphème`,
> `mot`, `pos`, …) **2 267 → 0**, texte source dans un corps **64/64 → 0/64**, reconstruction
> exacte par faits **64/64 → 0/64**. La surface est **déplacée** dans l'annotation séparée
> (`annotation.source` / `EtatNeutre.annotation_source`), hors corps et hors empreinte RSN.
> Les **tokens source** restent à **360/400 = 0,9000** dans les formes/cibles des prédications :
> c'est le contenu lexical des prédications, pas une métadonnée ; le brut en portait
> **400/400 = 1,0000** dans ses corps via les faits `graphème`. Le **décodeur naturel** reste
> **61/64** et le **miroir sémantique 28/64** (inchangé). L'amélioration ciblée par annotation
> de surface ramène la **restitution exacte à 64/64** et le **miroir d'état RSN à 64/64**, mais
> c'est une **restauration de surface lue dans l'annotation N1**, pas une reconstruction
> sémantique du corps neutre — les **36 échecs** du miroir sémantique sont catégorisés
> (21 `cible_absente_formes`, 11 `chevauchement_spans`, 3 `non_rendu_sans_predication`,
> 1 `jetons_hors_predication`).
> **Dispositif** : [`../tools/n1_surface_neutre.py`](../tools/n1_surface_neutre.py)
> (`projeter_neutre`, `inspecter_neutre`, `decoder_neutre`, `decoder_surface_annote`,
> `mesurer_bench`) ; banc 64 phrases de `tools/n1_surface.py` réutilisé sans le modifier ;
> test [`../tools/tests/test_n1_surface_neutre.py`](../tools/tests/test_n1_surface_neutre.py)
> (**7/7**) ; les **7/7** tests existants `tools/tests/test_n1_surface.py` passent toujours ;
> résultats [`n1-surface-v2.json`](n1-surface-v2.json) et
> `work/n1-surface-v2/resultats.json`.
> **Contrôles négatifs** : textes vides **4/4** (+ `None`) refusés ; RSN corrompue **7/7**
> refusée ; rôles permutés **61/61** corps neutres modifiés, miroir sémantique **0/61**,
> miroir annoté d'état **0/61** ; RSN sale (2 faits `graphème`/`mot` avec `langue`/`span`/
> `offset`) nettoyée en 2 prédications, 0 champ interdit restant ; deux exécutions du banc :
> même digest `3c457f1e10581f90…`, idempotence **64/64**.
> **Ce qui pourrait le rendre faux** : banc de 64 phrases (gold d'analyseur, 59 fr + 5 en),
> pas un échantillon représentatif ; la mesure de tokens est un recouvrement lexical
> `[^\W_]+` sensible à la tokenisation/canonisation ; les 3 phrases sans prédication sont
> projetées en état vide `refus` (leur source n'est que dans le contexte d'annotation) ;
> le miroir 64/64 assisté est trivialement exact dès que la source est dans l'annotation et
> ne prouve pas la fidélité sémantique ; les rôles sont normalisés via
> `tools/roles_vocabulaire.py` (`patient → objet`), ce qui peut différer du gold historique
> de `N1Surface`.
> **Limites** : la projection conserve les **formes lexicales** des prédications
> (`role/forme/cible`) — 0,9000 des tokens source restent présents comme contenu
> sémantique, pas comme métadonnées ; sans lemmatisation/identifiants opaques ce taux ne
> peut pas tomber à 0. L'annotation de source porte encore la surface par construction
> (texte, spans, tokens hors prédication), hors corps mais lisible par N1/debug. Le miroir
> naturel du corps neutre n'est pas amélioré (28/64 inchangé).

## 1. Tableau avant / après (64 phrases)

| mesure | avant : RSN v1 brute | après : projection neutre |
|---|---:|---:|
| candidats (corps) | 2 438 | 171 (faits retirés) |
| langue dans un corps | 2 438 / 2 438 (**1,0000**) | **0 / 171 (0,0000)** |
| spans/offsets dans un corps | 2 438 | **0** |
| faits de surface (`graphème`, `mot`, `pos`, …) | 2 267 | **0** |
| métadonnées de surface (corps non neutre) | 2 438 | **0** |
| texte source contenu dans un corps | 64 / 64 | **0 / 64** |
| reconstruction exacte par faits `graphème` | 64 / 64 | **0 / 64** |
| reconstruction exacte par formes concaténées | 0 / 64 | 0 / 64 |
| tokens source dans les corps | 400 / 400 (**1,0000**) | 360 / 400 (**0,9000**) |
| tokens source dans les prédications (formes + cibles) | 360 / 400 (0,9000) | 360 / 400 (0,9000) |
| prédications conservées | 171 | **171 / 171**, 64/64 phrases |
| annotation de source séparée | — | **64 / 64** phrases, 171 candidats |

**Pourquoi 0,9000 n'est pas 0.** Le corps neutre est exactement
`{"type": "predication", "role", "forme", "cible"}` : les formes et cibles sont le
contenu sémantique des prédications (sujets, compléments, verbes attachés), et portent
360 des 400 tokens source (dont `a` 9, `est` 4, `été` 2, `t` 2, puis `mais`, `ne`, `rit`,
`pas`, `une`, `belle`, `maison`, `la`, `ferme`, `please`, `don`… une fois chacun). Les 40
tokens absents sont des verbes non attachés, copules et fragments hors prédication.
Exemple `p002` « J'ai vu l'homme avec le télescope. » : le corps neutre garde
`agent: j ai → vu`, `objet: avec le télescope → vu`, `objet: l homme → vu` — `vu` est une
**cible**, pas une forme ; le décodeur naturel n'émet que les formes et le perd. Ce taux
est un **recouvrement lexical**, pas une reconstruction (0/64) ; il ne peut pas tomber à 0
sans lemmatisation ou identifiants opaques. Ce qui a disparu, ce sont les métadonnées de
surface ; ce qui reste est le sens lexical des prédications.

## 2. Miroir, décodeur et tentative d'amélioration

| mesure | valeur | total |
|---|---:|---:|
| décodeur naturel N1 (inchangé) | 61 | 64 (0,9531) |
| miroir sémantique naturel : corps canonique égal | **28** | **64** (0,4375) |
| miroir naturel : empreinte brute égale | 27 | 64 (0,4219) |
| surface naturelle strictement égale à la source | 27 | 64 |
| décodeur neutre (corps seuls, notation canonique) | 61 | 64 (0,9531) |
| miroir canonique neutre (aller-retour des corps) | **61** | 64 (61/61 non vides) |
| **amélioration** : restitution exacte par annotation N1 | **64** | 64 (1,0000) |
| **amélioration** : miroir d'état neutre après restitution | **64** | 64 (1,0000) |
| fuite résiduelle dans le corps neutre sous cette amélioration | 0 langue, 0 span, 0 fait, 0 source | — |

La tentative ciblée (« préserver la source/tokens hors prédication dans une annotation de
surface utilisée seulement par N1 ») fonctionne **chiffrement** : `annotation_source` porte
le texte source, la langue, les spans et les tokens hors prédication ; `decoder_surface_annote`
les relit et restitue les 64 phrases exactement, sans qu'aucun corps neutre ne fuie. Mais
c'est une **restauration de surface**, pas un gain sémantique : le corps neutre seul ne
reconstruit ni l'ordre naturel ni les tokens hors prédication (miroir sémantique 28/64
inchangé, miroir canonique neutre limité à la notation `RSN-PREDICATIONS v1`). Le contrôle
« rôles permutés » le confirme : le miroir d'état assisté retombe à **0/61** (la source
restituée ne porte pas les rôles permutés), même si la restitution du texte fait 64/64.

**Catégories des 36 échecs du miroir sémantique naturel** :
`cible_absente_formes` **21** (verbe/copule en cible absent des formes, ex. `p002` `vu`,
`p004` `couru`, `g009` `pense`), `chevauchement_spans` **11** (le plus large gagne et
l'autre prédication/verbe disparaît, ex. `p006` `dit`, `g012` `travaille`),
`non_rendu_sans_predication` **3** (`Une belle maison.`, `La ferme.`,
`Don't forget to bring your passport.`), `jetons_hors_predication` **1** (`h032` `est`),
`reanalyse_roles_cibles` **0**.

## 3. Contrôles négatifs et compatibilité

| contrôle | résultat |
|---|---|
| textes vides `""`, `"   "`, `"..."`, `"\n\t"` (+ `None`) | **4/4** (+ `None`) → 0 candidat, statut `refus`, décodeur vide |
| RSN corrompue (7 cas du banc N1) | **7/7** refusée (`RSNInvalide`) : forme manquante, rôle inconnu, cible non dict, type inconnu, flottant, span inversé, corps non dict |
| rôles permutés | corps neutres différents **61/61** ; miroir sémantique **0/61** ; miroir annoté d'état **0/61** |
| RSN sale à nettoyer (2 faits `graphème`/`mot` + 2 prédications avec `langue`/`span`/`offset`) | 4 → 2 candidats, 2 faits → 0, 4 champs de surface → 0, 0 champ interdit, 0 anomalie ; source en annotation |
| deux exécutions du banc | 64/64 projections identiques, digest `3c457f1e10581f90e0fe2b39ca044e3b43d3f3d4e636e57e155c841293b93235` identique |
| idempotence | **64/64** (corps, annotations, empreinte, `annotation_source`) |
| compatibilité N2RSN | corps `{type, role, forme, cible}` exacts admis par `N2RSN.asserer_predications` ; `VueSansSurface` masque `texte`/`langue` ; notation neutre relue par `lire_notation_canonique` |
| tests | `test_n1_surface_neutre.py` **7/7** (~3 s CPU) · `test_n1_surface.py` **7/7** inchangé |

## 4. Fichiers et reproduction

```bash
python3 tools/n1_surface_neutre.py --bench
python3 tools/tests/test_n1_surface_neutre.py
python3 tools/tests/test_n1_surface.py
```

| fichier | rôle |
|---|---|
| [`../tools/n1_surface_neutre.py`](../tools/n1_surface_neutre.py) | projection neutre, validation, décodeurs, banc v2 |
| [`../tools/tests/test_n1_surface_neutre.py`](../tools/tests/test_n1_surface_neutre.py) | 7 tests (idempotence, 0 fuite, conservation, contrôles, N2RSN, banc ×2) |
| [`n1-surface-v2.json`](n1-surface-v2.json) | toutes les mesures, catégories d'échecs, contrôles |
| `work/n1-surface-v2/resultats.json` | copie de travail du JSON de banc |

Aucun fichier `docs/pilotage/en-cours.md`, `docs/pilotage/roadmap.md`, `AGENTS.md`,
`journal/`, `backlog/`, `reports/README.md`, `reports/INDEX*`, `tools/n1_neural_*.py` ni
`tools/modele_natif_3niveaux.py` n'a été modifié par cette mission ; aucun `git add/commit/push`.
