# N — le modèle natif à trois niveaux est **fonctionnel** : N1 surface 5/5 + miroir 5/5 & 20/20 + questions 12/12, N2 RSN 5/5 + noyau 18/18, N3 pensée 12/12 sans surface

> **Ligne de roadmap** : **N** (le modèle natif à trois niveaux : surface, RSN, pensée) · **Date** :
> 2026-12-15
> **Verdict** : ✅ **le modèle natif à trois niveaux fonctionne de bout en bout** sur le banc
> `tools/tests/trois_niveaux/gold.json` (5 phrases, 12 requêtes RSN, 15 faits) :
> **N1 surface** — prédications exactes **5/5**, corps neutres **15/15**, variantes de surface
> **11/11**, **questions naturelles 12/12** (36/36 variantes, 6/6 refus), **miroir exact 5/5**
> sur la notation canonique et **20/20** sur 20 RSN synthétiques, refus **4/4** vides + **3/3**
> notations malformées ; **N2 RSN** — les **cinq
> adaptateurs** (`RSNBase`, `RSNFlou`, `RSNProvenance`, `RSNFormel`, `RSNNatif`) sont
> **conformes 5/5**, le **noyau** passe **18/18** contrôles (tri-état `prouve`/`refute`/`inconnu`,
> égalité réflexive/symétrique/transitive, ordre transitif/antisymétrique, modus ponens,
> **4 preuves invalides refusées**, **degré toujours `None` dans le noyau**), la composition
> floue donne **0,40 (ET) / 0,55 (OU)** sans jamais promouvoir, les **15/15** faits portent un
> falsificateur, les contextes sont structurés et validés (span hors bornes **refusé**) ;
> **N3 pensée** — **12/12** requêtes (10 réponses + 2 refus `inconnu`) et **12/12** questions
> naturelles bout en bout (surface → N1 requête RSN → N3 réponse), les **12/12** contextes
> vus par N3 sont **sans surface** (texte/langue retirés par la vue), **12/12** identiques avec
> contextes masqués, **déterminisme** (`trace_hash 999a6be1806f1441`), table vide **12/12**
> `inconnu`, **permutation des rôles → 1/12**, **retrait des prédicats → 7/12**, boucle qui
> termine (fixpoint, 22 pas, 0 contradiction). **20/20 critères** ; la porte
> [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh) est **verte** (99ᵉ porte).
> **Dispositif** : [`../tools/modele_natif_3niveaux.py`](../tools/modele_natif_3niveaux.py) ;
> [`../tools/rsn_interface.py`](../tools/rsn_interface.py) (`Noyau`, `RSNFormel`, `RSNNatif`) ;
> [`../tools/n1_surface.py`](../tools/n1_surface.py) (N1 sur 64 phrases réelles) ; le moteur de
> pensée [`../tools/moteur_pensee.py`](../tools/moteur_pensee.py) (`MoteurRSN`) ; gold
> [`../tools/tests/trois_niveaux/gold.json`](../tools/tests/trois_niveaux/gold.json) ; tests
> `test_rsn_noyau.py` (5/5), `test_n1_surface.py` (7/7),
> `test_modele_natif_3_niveaux.py` (20/20), `test_rsn.py` (5/5), `test_moteur.py` (7/7).
> **Contrôles négatifs** : table vide → tous `inconnu` ; permutation des rôles → 1/12 ;
> retrait des prédicats → 7/12 ; preuves invalides / règles inconnues / prémisses non prouvées
> → `refuse` ; span hors bornes → `RSN_CONTEXTE` ; flottant dans le corps → refus ;
> texte vide / notation malformée → `RefusSurface` ; rôles permutés (N1) → miroir 0/61
> ([fiche N1](rapport-n1-surface.md)).
> **Ce qui pourrait le rendre faux** : l'or fait **5 phrases / 12 requêtes** (banc de
> démonstration, pas langue générale) ; N1 utilise la **notation canonique** pour le miroir
> exact (le miroir texte naturel est **28/64**, voir fiche N1) ; les requêtes N3 sont des
> **structures RSN**, pas des questions en langue naturelle ; N2/N3 sont **symboliques**
> (aucun plongement neural) ; le noyau est minimal (pas d'arithmétique/quantification) ; le
> regroupement par `source_id` est une annotation neutre.
> **JSON** : [`modele-natif-3-niveaux.json`](modele-natif-3-niveaux.json) · **N1 réel** :
> [`rapport-n1-surface.md`](rapport-n1-surface.md) · **Porte** :
> [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh).

## 1. Le contrat des trois niveaux

| niveau | ce qu'il porte | ce qu'il a le droit de lire | ce qu'il rend | dans le modèle |
|---|---|---|---|---|
| **N1 — surface** | texte, notation | la surface | une RSN | `N1Surface` : encodeur `Heuristique` → prédications neutres ; décodeur → notation `RSN-PREDICATIONS v1` |
| **N2 — RSN** | unités de sens, noyau, faits, affirmations | une RSN | une RSN | `N2RSN` + `RSNNatif` : noyau formel, degrés, falsificateur, contexte source |
| **N3 — pensée** | requête, faits RSN, décision | une RSN **seulement** | décision / état | `N3Pensee` + `MoteurRSN` sur `VueSansSurface` |

**Ce que « fonctionnel » veut dire ici** : chaque niveau a une **entrée**, une **sortie**, un
**refus** et une **mesure** ; le passage N1→N2→N3 produit une réponse tracée, et les contrôles
négatifs effondrent la mesure (surface masquée → identique ; rôles permutés → 1/12 ; table vide
→ `inconnu`).

## 2. N1 — surface

| mesure | valeur | contrôle |
|---|---:|---|
| prédications exactes vs gold | **5/5** | formes normalisées (casse, espaces, ponctuation) |
| corps neutres (`type/role/forme/cible` seulement) | **15/15** | ni langue, ni span, ni texte dans le corps |
| variantes de surface (casse/ponctuation/espaces) | **11/11** | même empreinte de corps, contextes différents |
| miroir exact sur la notation canonique | **5/5** | décodeur → `lire_canonique` → même empreinte |
| miroir synthétique (20 RSN arbitraires) | **20/20** | rôles/entités aléatoires, graine 0 |
| refus | **4/4** vides, **3/3** malformés | en-tête absent, ligne incomplète, vide |
| questions naturelles → requête RSN | **12/12** | 10 réponses, 2 refus (`Qui vole ?`, `Que mange le chat ?`) |
| variantes de question (casse/ponctuation/espaces) | **36/36** | même requête RSN normalisée |
| refus de questions malformées | **6/6** | vide, « Bonjour », « Le chat dort. », « Qui ? », « Où ? » |

**La limite mesurée** : sur **64 phrases réelles**, le miroir texte naturel est **28/64**
(0,4375), l'invariance 5/11 et la fuite de surface persiste (langue 2 438/2 438, texte source
64/64) — c'est la fiche [`rapport-n1-surface.md`](rapport-n1-surface.md). Le modèle à trois
niveaux utilise donc un **corps neutre** (projection) et une **notation canonique** pour le
miroir exact ; il ne prétend pas reconstruire le texte naturel perdu par le quotient.

## 3. N2 — la RSN à trois niveaux

- **Niveau 1 — noyau formel (`Noyau` / `RSNFormel`)** : tri-état strict, `degre=None` ; preuves
  vérifiées (règles connues + prémisses prouvées) ; égalité réflexive/symétrique/transitive,
  ordre transitif/antisymétrique, différence, implication, modus ponens, négation ; une preuve
  sans règle, sans prémisse prouvée ou avec une mauvaise conclusion est **refusée**.
- **Niveau 2 — faits (`RSNFlou` / `RSNNatif`)** : degrés [0,1], **falsificateur**
  `ce_qui_le_refuterait` conservé et rendu par `explain`, composition de Zadeh **min/max**
  (0,40 / 0,55) qui **ne promeut jamais** en `prouve`.
- **Niveau 3 — affirmations** : contexte source structuré `{texte, span, langue, version,
  source_id}` validé (span dans les bornes, langue/version non vides), provenance et chaîne
  d'explication ; l'**id ne dépend que du corps** (deux contextes ou degrés différents → même id,
  occurrences conservées).

**Conformité** : `RSNBase`, `RSNFlou`, `RSNProvenance`, `RSNFormel`, `RSNNatif` → **5/5**
`CONFORME` (`python3 tools/rsn_interface.py`). **Noyau** : **18/18** contrôles ; **15/15** faits
avec falsificateur ; **15 occurrences / 13 ids** (2 corps partagés par s0/s1).

## 4. N3 — la pensée sur la RSN seule

| requête (RSN) | réponse | source | degré |
|---|---|---|---:|
| `agent` de `dort` | le chat | s0/s1 | 0,55 |
| `lieu` de `dort` + `agent` le chat | sur le toit | s1 | 0,40 |
| `predicat` de `agent` le chat | dort | s0/s1 | 0,55 |
| `patient` de `agent` le chien | la souris | s2 | 0,55 |
| `patient` de `agent` la fille | une pomme | s3 | 0,55 |
| `agent` de `patient` la souris | le chien | s2 | 0,55 |
| `lieu` de `agent` le train | à 14 h | s4 | 0,40 |
| `predicat` de `patient` la souris | mange | s2 | 0,55 |
| `agent` de `lieu` sur le toit | le chat | s1 | 0,40 |
| `lieu` de `predicat` part | à 14 h | s4 | 0,40 |
| `agent` de `vole` | **inconnu** (refus) | — | — |
| `patient` de `dort` | **inconnu** (refus) | — | — |

**Questions naturelles (bout en bout surface → N3)** : « Qui dort ? » → `le chat` ; « Qui dort
sur le toit ? » → `le chat` ; « Qui mange la souris ? » → `le chien` ; « Qui mange une pomme ? »
→ `la fille` ; « Où dort le chat ? » et « Où le chat dort ? » → `sur le toit` ; « Où part le
train ? » → `à 14 h` ; « Que fait le chat ? » → `dort` ; « Que mange le chien ? » → `la souris` ;
« Que mange la fille ? » → `une pomme` ; « Qui vole ? » et « Que mange le chat ? » → **inconnu**.
Le parseur N1 est **quatre gabarits déterministes** (pas de NLU générale) ; 12/12 + 36/36
variantes + 6/6 refus.

- **Vue sans surface** : N3 ne reçoit qu'une `VueSansSurface` (texte/langue retirés) et des
  faits neutres (`corps`, `source_id`, `degre`) ; **12/12** contextes vus sont sans surface ;
  avec des **contextes masqués** (texte remplacé par des `x`, langue `xx`), les **12/12**
  réponses sont identiques.
- **Boucle de pensée** : `MoteurRSN` termine en `fixpoint (frontière vide)` sur les 12 requêtes
  (22 pas, 22 nouveaux, 0 répétition, 0 contradiction), trace **déterministe**
  (`999a6be1806f1441`).
- **Contrôles négatifs** : table vide → **12/12** `inconnu` ; rôles permutés (agent↔patient,
  lieu→predicat, etc.) → **1/12** ; retrait des faits `predicat` → **7/12**.

## 5. Ce que ça ne prouve pas

1. **Le banc est petit** : 5 phrases, 15 faits, 12 requêtes structurées — démonstration des
   trois niveaux, pas une mesure de langue générale.
2. **N1 naturel reste lossy** : le miroir exact est sur la **notation canonique** ; le miroir
   texte réel est **28/64** et le format RSN v1 fuit la surface (fiche N1).
3. **Questions naturelles** : le parseur N1 couvre 4 gabarits (12/12, 36/36 variantes, 6/6 refus) — pas une NLU générale.
4. **Pas de modèle neural dans la boucle** : N1 est le bloc de langue heuristique, N2/N3 sont
   symboliques ; le natif `drave-n0` q28 reste mesuré à part (porte propre **2,6835**, N4.9
   exact **35/40**). Le prochain pas est de brancher q28 en N1 (ou un plongement en N2).
5. **N3 lit des requêtes RSN** (ou des questions naturelles parsées par N1) ; l'égalité/ordre du noyau est minimal (pas d'arithmétique ni de quantification).
6. **`source_id`** est une annotation neutre de regroupement : elle vient de N1, pas de la
   surface lue par N3.

## 6. Fichiers et reproduction

```bash
python3 tools/modele_natif_3niveaux.py --bench --json work/modele_3_niveaux/resultats.json
python3 tools/tests/test_rsn_noyau.py      # RSN 3 niveaux : 5/5
python3 tools/tests/test_n1_surface.py     # N1 surface réelle : 7/7
python3 tools/tests/test_modele_natif_3_niveaux.py  # modèle : 20/20
bash tools/porte-trois-niveaux.sh          # porte complète (99ᵉ porte)
```

| fichier | rôle |
|---|---|
| [`../tools/modele_natif_3niveaux.py`](../tools/modele_natif_3niveaux.py) | N1/N2/N3 + banc + autotest |
| [`../tools/rsn_interface.py`](../tools/rsn_interface.py) | `Noyau`, `RSNFormel`, `RSNNatif`, vue sans surface dans le modèle |
| [`../tools/n1_surface.py`](../tools/n1_surface.py) · [`rapport-n1-surface.md`](rapport-n1-surface.md) | N1 sur 64 phrases réelles (limites) |
| [`../tools/tests/trois_niveaux/gold.json`](../tools/tests/trois_niveaux/gold.json) | gold 5 phrases / 12 requêtes |
| [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh) | la porte du modèle à trois niveaux |
| [`modele-natif-3-niveaux.json`](modele-natif-3-niveaux.json) | les 16 critères et toutes les mesures |

## 7. Verdict

- **N1** : encodeur/décodeur fonctionnels sur le gold (5/5, 11/11 variantes, questions 12/12 + 36/36 variantes + 6/6 refus, miroir canonique 5/5 + 20/20 synthétique, 7/7 refus) ; **limite** : texte naturel lossy 28/64.
- **N2** : noyau formel (18/18, tri-état, preuves vérifiées, `degre=None`), faits flous
  (0,40/0,55, jamais promus), affirmations (contexte validé, 15/15 falsificateurs), **5/5**
  adaptateurs conformes.
- **N3** : **12/12** requêtes et **12/12** questions naturelles bout en bout, sans surface (12/12 + masqué 12/12), déterministe, refus sur table vide, **1/12** sous permutation, **7/12** sans prédicats, boucle qui termine.
- **Le modèle natif à trois niveaux est fonctionnel ; il reste symbolique et petit** — la
  suite : questions naturelles en surface, branchement du natif q28 en N1 et gold plus large.
