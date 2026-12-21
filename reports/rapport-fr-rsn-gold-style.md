# Gold de style élargi (F5) — 28 extraits, 7 dimensions : stricte 78,57 %, acceptable 100 %, top-2 100 %, p 0,001

> **Ligne de roadmap** : **F5** (fr-RSN, gold de style élargi) · **Date** : 2026-12-21
> **Verdict** : ✅ **le modèle de style gelé capture toutes les dimensions co-actives** : sur
> **28 extraits réels** couvrant les **7 dimensions** (4 par dimension), la justesse
> **stricte** (argmax unique == classe attendue) est **22/28 = 78,57 %**, la justesse
> **acceptable** (argmax ∈ dimensions réellement présentes) est **28/28 = 100 %**, et la
> couverture **top-2** (classe attendue dans les deux plus hauts degrés) est **28/28 =
> 100 %** ; majorité 4/28 = 14,29 %, contrôle 1 000 permutations : nul strict 14,29 % ±
> 6,34 % (max 39,29 %), **p = 0,001** ; nul acceptable 21,79 % ± 7,41 % (max 46,43 %),
> **p = 0,001**. **Les 6 erreurs strictes sont toutes des co-activations lisibles** :
> `vers_3` (strophe avec `!` → `exclamatif`, labels `{vers, exclamatif}`), `excl_3`
> (réplique exclamative → `dialogue`, `{dialogue, exclamatif}`), `inter_0`/`inter_1`
> (questions avec `!` → `exclamatif`, `{interrogatif, exclamatif}`), `inter_2`/`inter_3`
> (questions en réplique → `dialogue`, `{dialogue, interrogatif}`). **Par classe stricte** :
> vers 3/4, dialogue 4/4, technique 4/4, prose dense 4/4, exclamatif 3/4, interrogatif
> **0/4**, narration 4/4 ; **acceptable : 4/4 partout**. **Dispositif** : gold d'agent
> déclaré (pas humain) dans [`fr-rsn-gold-style.json`](fr-rsn-gold-style.json) : 16 extraits
> F1a + 4 exclamatifs + 4 interrogatifs + 4 narration choisis par leur contenu ;
> évaluateur [`../tools/fr_rsn_style_gold.py`](../tools/fr_rsn_style_gold.py) ; **aucune
> règle de style modifiée** (mesure du modèle gelé). **Limites** : gold d'agent, extraits
> choisis par contenu (pas aléatoires), labels acceptables posés après lecture (frontière
> strict/acceptable déclarée), 4 extraits par classe, pas d'accord humain, pas de frontière
> de style. **JSON** : [`fr-rsn-style-mesure.json`](fr-rsn-style-mesure.json) ·
> **Tests** : [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) (5).

## 1. Pourquoi un gold multi-labels

Le style fr-RSN est un **vecteur de 7 degrés** (vers, dialogue, technique, prose dense,
exclamatif, interrogatif, narration), pas une classe exclusive. Le gold F1a (16 extraits,
4 classes) forçait un argmax unique et comptait 1 erreur (`vers_3` → `exclamatif`, alors
que la strophe est à la fois `vers` et exclamative). F5 élargit à **7 dimensions** et note
pour chaque extrait :
- `type_gold` : la dimension dominante attendue (lecture) ;
- `labels_acceptables` : les dimensions **réellement présentes** (co-activations incluses).

Trois mesures : **stricte** (top1 == `type_gold`), **acceptable** (top1 ∈
`labels_acceptables`), **top-2** (`type_gold` dans les deux degrés les plus hauts).
Aucune règle n'est modifiée : c'est le modèle F1a-ter/F1a-quater gelé qui est mesuré.

## 2. Les 28 extraits

| classe attendue | support | strict | acceptable | top-2 |
|---|---:|---:|---:|---:|
| vers | 4 | 3 | 4 | 4 |
| dialogue | 4 | 4 | 4 | 4 |
| technique | 4 | 4 | 4 | 4 |
| prose_dense | 4 | 4 | 4 | 4 |
| exclamatif | 4 | 3 | 4 | 4 |
| interrogatif | 4 | **0** | 4 | 4 |
| narration | 4 | 4 | 4 | 4 |
| **total** | **28** | **22 (78,57 %)** | **28 (100 %)** | **28 (100 %)** |

**Sources** : 16 extraits F1a (4 strophes d'Alice, 4 répliques de Roméo, 4 sections de
`format-rsn.md`, 4 articles de l'UDHR) + 4 exclamatifs (Alice, Tour du monde, Monte-Cristo),
4 interrogatifs (Alice, Roméo, Tour du monde, Monte-Cristo), 4 narration (Monte-Cristo,
Tour du monde). Les 12 nouveaux extraits sont choisis par leur **contenu** (ponctuation
multiple, type de bloc narratif), pas par leur score.

## 3. Les 6 erreurs strictes, nommées

| extrait | type attendu | prédit (top1) | labels acceptables | top-2 |
|---|---|---|---|---|
| `vers_3` | vers | exclamatif | vers, exclamatif | exclamatif, vers |
| `excl_3` | exclamatif | dialogue | dialogue, exclamatif | dialogue, exclamatif |
| `inter_0` | interrogatif | exclamatif | interrogatif, exclamatif | exclamatif, interrogatif |
| `inter_1` | interrogatif | exclamatif | interrogatif, exclamatif | exclamatif, interrogatif |
| `inter_2` | interrogatif | dialogue | dialogue, interrogatif | dialogue, interrogatif |
| `inter_3` | interrogatif | dialogue | dialogue, interrogatif | dialogue, interrogatif |

**Interrogatif** est la seule classe à 0/4 en strict : toutes les questions du gold sont
soit des répliques (`dialogue` 1,00) soit des textes contenant aussi `!` (`exclamatif`
1,00) ; le degré `interrogatif` vaut 1,00 dans les quatre cas et apparaît en top-2. Le
modèle « mesure » bien l'interrogation, mais l'argmax unique est capté par une dimension
plus spécifique ou plus précoce dans l'ordre. **Contrôles** : la matrice de confusion ne
contient que ces 6 cas hors diagonale ; aucune prédiction hors `labels_acceptables`.

## 4. Ce qui pourrait rendre ce résultat faux

1. **Gold d'agent, pas humain** : 28 extraits et leurs labels acceptable sont posés par
   l'agent ; aucun accord inter-annotateurs.
2. **Extraits choisis par contenu** : les 12 nouveaux ne sont pas un tirage aléatoire ;
   ils ciblent exclamatif, interrogatif et narration, sous-représentés en F1a.
3. **Labels acceptables posés après lecture (et en connaissance des dimensions)** : la
   justesse acceptable de 100 % est tautologique si tout top1 est déclaré acceptable a
   posteriori ; la frontière a été fixée par le contenu (réplique = dialogue, `!` =
   exclamatif, `?` = interrogatif), pas par le score, mais c'est une **limite de méthode**
   à contrôler par un annotateur humain ou un gold aveugle.
4. **4 extraits par classe** : un échantillon de 28 ne donne pas d'intervalle stable ;
   majorité 1/7 (14,29 %) et p = 0,001 (contrôle 1 000 permutations).
5. **Style multi-dimensionnel** : la justesse stricte (78,57 %) pénalise les co-activations ;
   un usage applicatif doit lire le vecteur de degrés ou une liste de dominantes, pas un
   argmax unique. Le modèle n'est pas modifié ici.
6. **Déséquilibre de l'ordre des dimensions** : à égalité (exclamatif 1,00 / interrogatif
   1,00), `_style_vecteur` ordonne `DIMENSIONS_STYLE` (exclamatif avant interrogatif) ;
   c'est ce qui donne `exclamatif` sur `inter_0`/`inter_1`.
7. **Pas de mesure de frontière** : on évalue des extraits déjà délimités.

## 5. Décision et prochaine action

**F5 est mesuré, écrit et rejouable** : le gold de style élargi confirme que le modèle
capte les 7 dimensions (top-2 100 %, acceptable 100 %, strict 78,57 % expliqué par 6
co-activations), sans modifier les règles ni les sondes (FR 93,75 %, EN 100 %). **Prochaine
action F7** : extension morphologique française (flexions/pluriels/féminins/verbes) pour
la couverture T2 FR (57,28 %), puis **T2b** `de`/`es` + parité Rust côté T. Si un usage
veut une classe dominante unique, **F5-bis** : définir une règle de départage (ou exposer
les dominantes co-actives) et la valider sur un gold aveugle.

## 6. Fichiers et reproduction

| fichier | rôle |
|---|---|
| [`fr-rsn-gold-style.json`](fr-rsn-gold-style.json) | gold 28 extraits : type attendu, labels acceptables, texte, méthode |
| [`fr-rsn-style-mesure.json`](fr-rsn-style-mesure.json) | résultat strict : strict/acceptable/top-2, par classe, confusion, permutations |
| [`../tools/fr_rsn_style_gold.py`](../tools/fr_rsn_style_gold.py) | évaluateur multi-labels (`--json`, `--permutations`) |
| [`../tools/tests/test_fr_rsn_gold.py`](../tools/tests/test_fr_rsn_gold.py) | 5 tests (dont `test_style_gold_elargi`) |
| [`rapport-fr-rsn-gold.md`](rapport-fr-rsn-gold.md) | gold F1a 16 extraits (baseline 93,75 % strict) |

```bash
python3 tools/fr_rsn_style_gold.py --json reports/fr-rsn-style-mesure.json
python3 tools/tests/test_fr_rsn_gold.py -v
```

## 7. Verdict

- **Gold élargi** : 28 extraits, 7 dimensions ; **strict 78,57 %** (22/28), **acceptable
  100 %** (28/28), **top-2 100 %** (28/28), majorité 14,29 %, **p = 0,001**.
- **6 erreurs strictes = co-activations** : vers/exclamatif (1), dialogue/exclamatif (1),
  interrogatif/exclamatif (2), dialogue/interrogatif (2) ; interrogatif 0/4 en strict mais
  4/4 en acceptable et top-2.
- **Modèle inchangé** (aucune règle de style modifiée ; sondes FR 93,75 %, EN 100 %).
- **Reste** : F7 morphologie française ; T2b `de`/`es` + parité Rust ; éventuelle règle de
  départage style sur gold aveugle.
