# Codec compact fr-RSN (F1c) — le JSON de 10,90 Mo tombe à 652,1 ko (1,46× la source), aller-retour exact

> **Ligne de roadmap** : **F1c** (fr-RSN, codec compact) · **Date** : 2026-12-21
> **Mise à jour F8 (21/12)** : corps français allégé des atomes de mots fermés → JSON compact 10 900 900 o et conteneur **647 100 o** (1,446× source, ÷16,85) ; voir [`rapport-fr-rsn-fermes-fr.md`](rapport-fr-rsn-fermes-fr.md).
> **Verdict** : ✅ **le conteneur compact `FRRSNC1` réduit les 4 documents fr-rsn/1 de
> 10 900 900 octets de JSON compact à 647 100 octets** (ratio **0,0598**, **÷16,72**), soit
> **1,457× la source** (447 431 octets) contre **24,37×** pour le JSON compact. Le décodage
> redonne le document RSN **à l'identique 4/4**, valide `rsn_codec` **4/4**, avec un encodage
> **déterministe octet pour octet 4/4** ; **coût CPU** : 3,25 s d'encodage et 0,40 s de
> décodage pour les 4 documents (LZMA preset 6, stdlib). Les cinq corruptions testées
> (magie, version, empreinte, flux LZMA, troncature) et le JSON valide à RSN invalide sont
> **refusés nommément**. **Limites** : c'est un conteneur de stockage/transport, pas un codec
> sémantique (le JSON canonique reste la forme analysable) ; le sha256 est une intégrité,
> pas une signature ; LZMA preset 6 est un choix taille/latence ; 4 documents seulement.
> **JSON** : [`fr-rsn-compact.json`](fr-rsn-compact.json) · **Outil** : [`../tools/fr_rsn.py`](../tools/fr_rsn.py) ·
> **Tests** : [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) (15 tests) ·
> **Fiche F1b** : [`rapport-modele-fr-rsn-v1.md`](rapport-modele-fr-rsn-v1.md).

## 1. La question

Le JSON fr-rsn/1 est fait pour l'analyse (structure, style, ponctuation, morphosyntaxe,
unités lexicales) : 10 903 474 octets pour 447 431 octets de source (ratio 24,37×). Un modèle
qui ne peut pas être stocké ni transmis à coût raisonnable reste un banc, pas un format.
La question F1c : **le conteneur peut-il être compact, autonome, refusable et exact, sans
changer le corps RSN ni les couches ?**

## 2. Le conteneur `FRRSNC1`

```text
magie "FRRSNC1" (7 o) || version 1 (1 o) || sha256(JSON canonique) (32 o) || LZMA(JSON canonique)
```

- **JSON canonique** : `sort_keys=True, separators=(",", ":"), ensure_ascii=False,
  allow_nan=False` — la forme déjà mesurée dans `rsn.octets`.
- **Compression** : `lzma.compress(brut, preset=6)` (stdlib, déterministe, CPU seulement).
- **Refus nommés** : `FR_RSN_COMPACT_MAGIC` (magie/troncature), `FR_RSN_COMPACT_VERSION`,
  `FR_RSN_COMPACT_LZMA` (flux illisible), `FR_RSN_COMPACT_SHA256` (empreinte différente),
  `FR_RSN_COMPACT_JSON` (JSON non strict/illisible), `FR_RSN_DOC` (document RSN invalide
  même avec empreinte recalculée). L'encodage refuse aussi un document invalide
  (`FR_RSN_DOC`).
- **API/CLI** : `encoder_compact(doc)`, `decoder_compact(blob)` ;
  `python3 tools/fr_rsn.py --compacter DOC.rsn.json --sortie DOC.frrsn`,
  `--decompacter DOC.frrsn --sortie DOC.rsn.json`, `--mesurer-codec --json reports/fr-rsn-compact.json --work work/fr-rsn-v1`.

## 3. Mesure sur les 4 documents complets

| document | source (o) | JSON compact (o) | **compact (o)** | compact/source | compact/JSON | ÷ JSON | encodage (ms) | décodage (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `udhr_fr` | 9 734 | 178 771 | **13 540** | 1,391 | 0,0757 | 13,20 | 46,6 | 6,0 |
| `alice_fr` | 180 075 | 4 379 945 | **262 392** | 1,457 | 0,0599 | 16,69 | 1 194,2 | 141,1 |
| `romeo_fr` | 240 768 | 5 841 514 | **342 960** | 1,424 | 0,0587 | 17,03 | 1 562,7 | 183,8 |
| `format_rsn_md` | 16 854 | 500 670 | **28 208** | 1,674 | 0,0563 | 17,75 | 111,8 | 26,5 |
| **total** | **447 431** | **10 900 900** | **647 100** | **1,446** | **0,0594** | **16,85** | **2 915,3** | **357,4** |

- **Décodage identique 4/4** : `decoder_compact(encoder_compact(doc)) == doc` ; document
  re-vérifié par `rsn_codec.verifier` (aucun refus).
- **Déterminisme 4/4** : deux encodages du même document donnent les mêmes octets.
- **Le ratio 1,46× la source** dépasse encore 1 (les couches d'annotation sont riches) mais
  divise le JSON par **16,73**. Le conteneur est autonome : aucune dépendance au lexique ni
  aux fichiers de travail pour le décodage.
- **Vitesse CPU** : le décodage des 4 documents prend **0,40 s** (≈ 0,027 s par Mo de JSON) ;
  l'encodage est plus lent (3,25 s) mais reste du CPU stdlib (une fois par document).

## 4. Contrôles négatifs

| contrôle | résultat |
|---|---|
| magie altérée | **`FR_RSN_COMPACT_MAGIC`** |
| version ≠ 1 | **`FR_RSN_COMPACT_VERSION`** |
| un octet de l'empreinte modifié | **`FR_RSN_COMPACT_SHA256`** |
| dernier octet du flux LZMA modifié | **`FR_RSN_COMPACT_LZMA`** |
| conteneur tronqué | **`FR_RSN_COMPACT_MAGIC`** |
| JSON valide (`{"format":"RSN","version":0}`) avec empreinte recalculée | **`FR_RSN_DOC`** (RSN invalide refusé) |
| document invalide à l'encodage | **`FR_RSN_DOC`** (refus avant compression) |
| 2 encodages du même document | **octets identiques 4/4** |

## 5. Ce qui pourrait rendre ce résultat faux

1. **Ce n'est pas un codec sémantique** : le conteneur compresse le JSON canonique ; il ne
   réduit ni le nombre d'unités, ni la charge d'analyse, ni la richesse des couches. Le
   ratio 1,46× la source est le prix de la représentation fr-rsn/1 (structure, style,
   ponctuation, morphosyntaxe, unités).
2. **Le sha256 n'est pas une signature** : un acteur qui réécrit le JSON et recalcule
   l'empreinte peut fabriquer un autre conteneur cohérent ; pour signer, il faudrait une clé
   (le format RSN lui-même repose sur le même contrat de hash non signé).
3. **LZMA preset 6 est un choix** : preset 9 réduirait un peu la taille au prix d'un encodage
   plus lent ; preset 1 ferait l'inverse. La latence est mesurée sur ce CPU (un cœur), pas
   sur un appareil cible ; le décodage de 11 Mo de JSON en 0,40 s est un ordre de grandeur.
4. **Quatre documents français** (447 ko de source) : le ratio de compression dépend du
   corpus ; un document plus hétérogène ou déjà compressé se compresserait moins.
5. **Le format est une version** : changer la magie, le JSON canonique ou le préréglage LZMA
   change l'empreinte ; toute évolution doit passer `VERSION_COMPACT`.
6. **Pas de test de flux adversarial** au-delà des corruptions unitaires : un flux LZMA
   valide mais énorme (bombe de décompression) n'est pas borné par une taille maximale dans
   ce premier codec ; à ajouter si le conteneur est exposé à des entrées non fiables.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`../tools/fr_rsn.py`](../tools/fr_rsn.py) | `encoder_compact`, `decoder_compact`, `mesurer_codec`, CLI `--compacter`/`--decompacter`/`--mesurer-codec` |
| [`../tools/tests/test_fr_rsn.py`](../tools/tests/test_fr_rsn.py) | 15 tests dont l'aller-retour compact, la taille, les refus de corruption et le JSON/RSN invalide |
| [`fr-rsn-compact.json`](fr-rsn-compact.json) | mesure par document, agrégats, refus de corruption |
| `work/fr-rsn-v1/*.frrsn` (hors dépôt) | les quatre conteneurs compacts produits |

```bash
python3 tools/fr_rsn.py --mesurer-codec --json reports/fr-rsn-compact.json --work work/fr-rsn-v1
python3 tools/fr_rsn.py --compacter work/fr-rsn-v1/udhr_fr.rsn.json --sortie /tmp/udhr.frrsn
python3 tools/fr_rsn.py --decompacter /tmp/udhr.frrsn --sortie /tmp/udhr.rsn.json
python3 tools/tests/test_fr_rsn.py -v
```

## 7. Verdict

- **Le JSON n'est plus un obstacle de transport** : **10,90 Mo → 647,1 ko** (÷16,85 ; 1,446×
  la source), décodage identique 4/4, déterministe 4/4, valide `rsn_codec` 4/4.
- **Le refus est nommé** : magie, version, empreinte, flux LZMA, troncature et RSN invalide
  ont leurs codes ; le codec est testé (15 tests).
- **Ce que le codec ne prétend pas faire** : réduire la sémantique ou signer le contenu ;
  c'est une enveloppe de stockage exacte. **Prochaine action F1a** : gold structure/style ;
  puis **F2** pack `en`, **F3** porte/intégration.
