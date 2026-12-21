# FR-RSN/1 — ponctuation et morphosyntaxe fermée : la réalisation sémantique double (chrF 18,63 → 41,31)

> **Ligne de roadmap** : **F1b** (fr-RSN, réalisation sémantique enrichie) · **Date** : 2026-12-21
> **Mise à jour F8 (21/12)** : les mots fermés sont exclus du contenu par POS (`_est_ferme`) ; couverture UDHR 71,85 → 75,13 %, Alice 53,36 → 61,16 %, Roméo 54,36 → 63,50 %, sémantique **40,82 → 41,31** ; voir [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md).
> **Verdict** : ✅ **le mode sémantique sans formes de contenu passe de chrF macro 18,63 à 41,31**
> (+22,68) sur les 4 documents complets, avec les **mêmes 4/4 RSN valides**, **4/4 complets exacts**
> (chrF 100,00), **4/4 lignes de structure**, et un **accord d'atomes de 1,000** (POS
> 99,2–100 %). Les couches ajoutées en **annotation** — `ponctuation` exacte, `morphosyntaxe`
> fermée (déterminants, prépositions, pronoms, conjonctions, auxiliaires) et `traits`
> abstraits (nombre/genre pour NOM/ADJ, mode pour VERBE) — ne touchent **ni le corps RSN v0**
> ni son hash : le hash est **identique à fr-rsn/0** sur le même texte. L'ablation
> `semantique_nu` (squelette `atome|POS` + structure/style seuls, sans ponctuation ni
> morphosyntaxe) reste à **18,59** de chrF, ce qui attribue le gain aux nouvelles couches.
> **Limites** : 4 documents, pas de gold humain ; la morphosyntaxe fermée est stockée en
> annotation (ce n'est pas une reconstruction depuis le corps seul) ; le JSON grossit
> (**10,90 Mo**, ratio **18,4–29,7×** la source contre 14,4–23,6× en v0) — un codec compact
> reste à faire ; les traits morphologiques sont des heuristiques déclarées.
> **JSON** : [`fr-rsn-v1.json`](fr-rsn-v1.json) · **Outil** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (14 tests) ·
> **Spécification** : [`../docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md) ·
> **Baseline F0** : [`rapport-modele-fr-rsn.md`](rapport-modele-fr-rsn.md).

## 1. La question

En F0, le mode `semantique` ne lisait que le corps RSN (`atome`, POS), la structure et le
style : chaque `(atome, POS)` était réalisé par la forme la plus fréquente de la table
(`atome|POS → forme`). Il perdait donc **tous les mots grammaticaux** (déterminants,
prépositions, pronoms, conjonctions, auxiliaires) et **toute la ponctuation** : chrF macro
**18,63** (13,66–21,67) ; l'ablation F1b `semantique_nu` reste à **18,59** (14,06–21,95). La question F1b : *si la RSN porte en annotation la ponctuation et
la morphosyntaxe fermée — sans aucune forme de mot de contenu —, quelle part de la surface
revient, et à quel coût de taille ?*

## 2. Ce qui est ajouté dans fr-rsn/1

Trois couches dans l'**annotation** (le corps RSN v0 — comptes, ordre, niveaux, produit,
hash — est inchangé) :

| couche | contenu | portée |
|---|---|---|
| **`ponctuation`** | jetons de ponctuation exacts par indice (`i`, forme canonique `f`, marque de style `st`/`or` pour guillemets et tirets) | universelle |
| **`morphosyntaxe.ferme`** | mots grammaticaux fermés (DET, PREP, PRON, CONJ, AUX, et mots de la liste fermée française) : forme canonique + marque d'apostrophe de style | française |
| **`morphosyntaxe.traits`** | traits abstraits des mots de contenu : `n=p/s`, `g=f/m` pour NOM/ADJ ; `m=inf/part/ppres/imp/pres/autre` pour VERBE | française, heuristique déclarée |

La **table de réalisation** est passée de 49 à **103 entrées** : elle garde les clés de base
`(atome, POS)` et ajoute des clés à traits `(atome, POS, n=…;g=… ou m=…)`, avec repli sur la
clé de base. Elle est toujours apprise sur `germinal/fr.txt` (1 054 417 o, sha256
`12a90967…`, **0 ligne longue partagée** avec les 4 documents du banc) ; les formes restent
auto-tokenisables et à POS stable.

**Modes de réalisation** : `complet`, `sans_style`, `sans_structure`, `semantique` (lit
structure + style + ponctuation + morphosyntaxe fermée + table à traits, **aucune** forme de
mot de contenu), `semantique_nu` (ablation : corps + structure + style + table de base
seuls, comme le mode sémantique F0). Le mode `complet` et ses deux ablations sont inchangés
et restent exacts.

## 3. Résultat sur les 4 documents complets

| document | F0 sémantique | **F1b `semantique`** | ablation `semantique_nu` | gain vs F0 | jetons | ponctuation / fermé / traits |
|---|---:|---:|---:|---:|---:|---|
| `udhr_fr` | 21,67 | **38,42** | 21,95 | +16,75 | 1 746 | 160 / 793 / 758 |
| `alice_fr` | 20,49 | **46,54** | 19,96 | +26,05 | 38 475 | 7 841 / 14 794 / 15 321 |
| `romeo_fr` | 18,71 | **43,38** | 18,37 | +24,67 | 52 451 | 11 402 / 18 973 / 21 075 |
| `format_rsn_md` | 13,66 | **36,90** | 14,06 | +23,24 | 4 757 | 2 401 / 782 / 1 413 |
| **macro** | **18,63** | **41,31** | **18,59** | **+22,68** | **97 429** | — |

- **Le gain est net et partout** : +16,75 à +26,05 par document ; le mode `semantique` **double**
  le chrF macro de F0 sans lire une seule forme de mot de contenu.
- **Ce qui reste** : la structure de lignes est **4/4** dans les deux modes sémantiques
  (`semantique` et `semantique_nu`), mais la **signature de blocs** passe de 0/4 à **1/4**
  (UDHR) : la ponctuation restaurée rend les fins de phrase et les Markdown plus lisibles,
  sans encore retrouver tous les types de blocs (les mots de contenu changent les longueurs
  et les ratios de majuscules). Le **hash du corps** est identique pour UDHR (1/4, comme en
  F0) ; pour les trois autres, l'accord d'atomes est **1,000** et l'accord de POS
  **99,2–100 %**, mais le hash diffère par quelques POS (la table ne couvre pas toutes les
  combinaisons traits × POS).
- **Le miroir RSN** après ré-analyse : `semantique` conserve l'accord d'atomes **1,000** partout
  (les formes réalisées gardent le même atome dominant), les POS 99,2–100 %, et l'écart de
  style maximal est plus faible qu'en `semantique_nu` (0,012–0,223 contre 0,689–1,000).
- **Coût** : analyse **1,49 s** et réalisation **0,13 s** pour les 4 documents (total, CPU),
  contre 1,42 s + 0,13 s en F0 ; l'ajout des couches coûte **+5 %** d'analyse.

## 4. Ce qui est inchangé (contrôles de non-régression)

| mesure | fr-rsn/0 | **fr-rsn/1** |
|---|---:|---:|
| RSN valide | 4/4 | **4/4** |
| complet exact (chrF 100) | 4/4 | **4/4** |
| déterminisme (document ré-analysé identique) | 4/4 | **4/4** |
| `sans_style` chrF macro | 99,37 | **99,37** |
| `sans_structure` chrF macro | 85,93 | **85,93** |
| structure lignes complet | 4/4 | **4/4** |
| hash miroir complet / sans_style | 4/4 / 4/4 | **4/4 / 4/4** |
| sonde de style (LOO, p) | 81,25 % (0,005) | **93,75 % (0,005)** |
| blocs mélangés : auto-identique / hash différent | 4/4 / 4/4 | **4/4 / 4/4** |
| blocs mélangés : chrF vs original | 99,56–99,85 | **99,56–99,85** |
| blocs mélangés : lignes exactes vs original | 2,7–6,7 % | **2,7–6,7 %** |

Le **contrôle « blocs mélangés »** reste le même : chrF ne voit pas l'ordre des blocs ; ce
sont les lignes exactes, la signature de structure et le hash du corps qui le voient.

## 5. Ce qui pourrait rendre ce résultat faux

1. **Le mode `semantique` lit de nouvelles couches d'annotation** (`ponctuation`,
   `morphosyntaxe.ferme`, `morphosyntaxe.traits`) : ce n'est pas une reconstruction depuis le
   corps seul. L'ablation `semantique_nu` (sans ces couches) est mesurée au même protocole
   et reste à **18,59** ; le gain de 22,7 points est attribué à ces couches, pas à une
   meilleure génération depuis le corps.
2. **La morphosyntaxe fermée est stockée, pas générée** : les déterminants, prépositions,
   pronoms, conjonctions et auxiliaires sont recopiés en annotation (forme canonique + marque
   d'apostrophe) ; il n'y a pas de grammaire de flexion. C'est un choix de représentation
   (la grammaire est dans la couche linguistique, pas dans le corps), à discuter avant T2.
3. **Les traits morphologiques sont des heuristiques déclarées** : le nombre par suffixe ou
   déterminant pluriel, le genre par suffixe/déterminant, le mode verbal par terminaison.
   Aucun gold morphologique n'est mesuré ; ils servent seulement à choisir une entrée de
   table.
4. **La table de réalisation reste petite** : 103 entrées, apprises sur **un** document
   (`germinal/fr.txt`) ; 0 ligne longue partagée avec le banc, mais le lexique V14 vient
   d'OpenSubtitles. Les formes de contenu choisies restent souvent fausses (chrF 41,31 et non
   100) ; le squelette RSN ne prétend pas reconstruire le lexique.
5. **Le JSON grossit** : les couches ajoutent 27 % d'octets (8,57 → 10,90 Mo pour le banc,
   ratio 18,4–29,7× la source). La fiche F1c devra mesurer un codec compact ; la taille
   actuelle n'est pas un format de stockage.
6. **Quatre documents, un par genre** ; pas de gold humain structure/style ; la sonde de
   style reste fermée sur les mêmes documents. Les chiffres décrivent ce banc.

## 6. Décision et prochaine action

**F1b est mesuré, écrit et rejouable** : fr-rsn/1 ajoute les couches ponctuation et
morphosyntaxe fermée, double le chrF sémantique (18,63 → 41,31) sans toucher au corps RSN,
et conserve tous les contrôles de F0. **Prochaine action F1c** : réduire le JSON par un
codec compact (sans changer le corps ni les couches) puis **F1a** : gold structure/style
déclaré et mesure de l'accord des 8 types de blocs ; ensuite **F2** : pack `en`.

## 7. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | modèle fr-rsn/1 : couches `ponctuation`, `morphosyntaxe`, table à traits, modes sémantiques |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | 14 tests (dont les deux modes sémantiques et les couches) |
| [`fr-rsn-v1.json`](fr-rsn-v1.json) | résultat strict F1b : documents, ablations, contrôles, sonde, portabilité |
| [`rapport-modele-fr-rsn.md`](rapport-modele-fr-rsn.md) | baseline F0 (conservée) |
| [`../docs/implantation/fr-rsn.md`](../docs/implantation/fr-rsn.md) | spécification mise à jour |
| `work/fr-rsn-v1/` (hors dépôt) | documents RSN complets et table de réalisation |

```bash
python3 tools/fr_rsn.py --mesurer --json reports/fr-rsn-v1.json --work work/fr-rsn-v1
python3 tools/tests/test_fr_rsn.py -v
python3 tools/fr_rsn.py --analyser data/udhr/_fra.txt --sortie /tmp/udhr.rsn.json
python3 tools/fr_rsn.py --realiser /tmp/udhr.rsn.json --mode semantique --table work/fr-rsn-v1/table-realisation.json
```

## 8. Verdict

- **Le mode sémantique double** : chrF macro **18,63 → 41,31** (+22,68), sans aucune forme de
  mot de contenu ; gains +15,85 à +25,68 sur les quatre documents ; accord d'atomes 1,000.
- **Le corps RSN est intact** : même corps/hash qu'en fr-rsn/0 sur le même texte, RSN valide
  4/4, complet exact 4/4, déterminisme 4/4, tous les contrôles F0 inchangés.
- **Le prix est nommé** : ponctuation et morphosyntaxe fermée en annotation (+27 % de JSON),
  traits heuristiques, table de 103 entrées sur un seul document, pas de gold humain.
- **Prochaine action** : F1c (codec compact), F1a (gold structure/style), F2 (pack `en`).
