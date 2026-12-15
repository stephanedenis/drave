# N — le modèle natif à trois niveaux est **fonctionnel** : N1 surface 12/12 + miroir 12/12 & 20/20 + questions 24/24, N2 RSN 5/5 + noyau 18/18, N3 pensée 29/29 dont 4 chaînes multi-sauts, sans surface

> **Ligne de roadmap** : **N** (le modèle natif à trois niveaux : surface, RSN, pensée) · **Date** :
> 2026-12-15
> **Verdict** : ✅ **le modèle natif à trois niveaux fonctionne de bout en bout** sur le banc
> `tools/tests/trois_niveaux/gold.json` (**12 phrases, 36 faits, 29 requêtes RSN dont 4 chaînes
> multi-sauts, 24 questions naturelles**) :
> **N1 surface** — prédications exactes **12/12**, corps neutres **36/36**, variantes de surface
> **25/25**, **questions naturelles 24/24** (72/72 variantes, 6/6 refus), **miroir exact 12/12**
> sur la notation canonique et **20/20** sur 20 RSN synthétiques, refus **4/4** vides + **3/3**
> notations malformées ; sur les **64 phrases réelles**, le corps neutre encode **61/64**
> (3 refus nommés), avec **61/61** de miroir canonique et **61/61** de déterminisme ;
> **N2 RSN** — les **cinq adaptateurs** (`RSNBase`, `RSNFlou`, `RSNProvenance`, `RSNFormel`,
> `RSNNatif`) sont **conformes 5/5**, le **noyau** passe **18/18** contrôles (tri-état
> `prouve`/`refute`/`inconnu`, égalité réflexive/symétrique/transitive, ordre
> transitif/antisymétrique, modus ponens, **4 preuves invalides refusées**, **degré toujours
> `None` dans le noyau**), la composition floue donne **0,40 (ET) / 0,55 (OU)** sans jamais
> promouvoir, les **36/36** faits portent un falsificateur, les contextes sont structurés et
> validés (span hors bornes **refusé**) ;
> **N3 pensée** — **29/29** requêtes (25 réponses + 4 refus `inconnu`, dont **4 chaînes
> multi-sauts** : profondeur 2/3, degré = min des pas) et **24/24** questions naturelles bout en
> bout (surface → N1 requête RSN → N3 réponse), les **34/34** contextes vus par N3 sont **sans
> surface** (texte/langue retirés par la vue), **29/29** identiques avec contextes masqués,
> **déterminisme** (`trace_hash 8a9239d99e0463a5`), table vide **29/29** `inconnu`,
> **permutation des rôles → 3/29**, **retrait des prédicats → 18/29**, boucle qui termine
> (fixpoint, 54 pas, 54 nouveaux, 0 contradiction). **22/22 critères** ; la porte
> [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh) est **verte** (99ᵉ porte).
> **Dispositif** : [`../tools/modele_natif_3niveaux.py`](../tools/modele_natif_3niveaux.py) ;
> [`../tools/rsn_interface.py`](../tools/rsn_interface.py) (`Noyau`, `RSNFormel`, `RSNNatif`) ;
> [`../tools/n1_surface.py`](../tools/n1_surface.py) (N1 sur 64 phrases réelles) ; le moteur de
> pensée [`../tools/moteur_pensee.py`](../tools/moteur_pensee.py) (`MoteurRSN`) ; gold
> [`../tools/tests/trois_niveaux/gold.json`](../tools/tests/trois_niveaux/gold.json) ; tests
> `test_rsn_noyau.py` (5/5), `test_n1_surface.py` (7/7),
> `test_modele_natif_3_niveaux.py` (22/22), `test_modele_natif_3_niveaux_holdout.py` (20/20 + 3/3 chaînes),
> `test_rsn.py` (5/5), `test_moteur.py` (7/7).
> **Contrôles négatifs** : table vide → tous `inconnu` ; permutation des rôles → 3/29 ;
> retrait des prédicats → 18/29 ; preuves invalides / règles inconnues / prémisses non prouvées
> → `refuse` ; span hors bornes → `RSN_CONTEXTE` ; flottant dans le corps → refus ;
> texte vide / notation malformée → `RefusSurface` ; rôles permutés (N1) → miroir 0/61
> ([fiche N1](rapport-n1-surface.md)).
> **Ce qui pourrait le rendre faux** : l'or fait **12 phrases / 29 requêtes / 24 questions**
> (banc de démonstration, pas langue générale) ; N1 utilise la **notation canonique** pour le
> miroir exact (le miroir texte naturel est **28/64**, voir fiche N1) ; les questions
> naturelles sont parsées par **4 gabarits déterministes** (pas de NLU générale) ; N2/N3 sont
> **symboliques** (aucun plongement neural) ; le noyau est minimal (pas d'arithmétique ni de
> quantification) ; le regroupement par `source_id` est une annotation neutre.
> **JSON** : [`modele-natif-3-niveaux.json`](modele-natif-3-niveaux.json) · **N1 réel** :
> [`rapport-n1-surface.md`](rapport-n1-surface.md) · **Porte** :
> [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh).

**Manifeste déclaratif** : `python3 tools/modele_natif_3niveaux.py --manifeste` rend les trois
niveaux (N1 surface → N2 RSN → N3 pensée), leurs ports, opérations, invariants, prérequis et
limites ; la porte vérifie que N3 ne lit pas la surface et que le noyau n'a pas de degré.

## 1. Le contrat des trois niveaux

| niveau | ce qu'il porte | ce qu'il a le droit de lire | ce qu'il rend | dans le modèle |
|---|---|---|---|---|
| **N1 — surface** | texte, notation, question | la surface | une RSN (prédications ou requête) | `N1Surface` : encodeur `Heuristique` → prédications neutres ; décodeur → notation `RSN-PREDICATIONS v1` ; `requete_texte` → requête RSN |
| **N2 — RSN** | unités de sens, noyau, faits, affirmations | une RSN | une RSN | `N2RSN` + `RSNNatif` : noyau formel, degrés, falsificateur, contexte source |
| **N3 — pensée** | requête, faits RSN, décision | une RSN **seulement** | décision / état | `N3Pensee` + `MoteurRSN` sur `VueSansSurface` |

**Ce que « fonctionnel » veut dire ici** : chaque niveau a une **entrée**, une **sortie**, un
**refus** et une **mesure** ; le passage N1→N2→N3 produit une réponse tracée, et les contrôles
négatifs effondrent la mesure (surface masquée → identique ; rôles permutés → 2/24 ; table vide
→ `inconnu`).

## 2. N1 — surface

| mesure | valeur | contrôle |
|---|---:|---|
| prédications exactes vs gold | **12/12** | formes normalisées (casse, espaces, ponctuation) |
| corps neutres (`type/role/forme/cible` seulement) | **36/36** | ni langue, ni span, ni texte dans le corps |
| variantes de surface (casse/ponctuation/espaces) | **25/25** | même empreinte de corps, contextes différents |
| miroir exact sur la notation canonique | **12/12** | décodeur → `lire_canonique` → même empreinte |
| miroir synthétique (20 RSN arbitraires) | **20/20** | rôles/entités aléatoires, graine 0 |
| refus | **4/4** vides, **3/3** malformés | en-tête absent, ligne incomplète, vide |
| questions naturelles → requête RSN | **24/24** | 21 réponses, 3 refus |
| variantes de question (casse/ponctuation/espaces) | **72/72** | même requête RSN normalisée |
| refus de questions malformées | **6/6** | vide, « Bonjour », « Le chat dort. », « Qui ? », « Où ? » |
| **64 phrases réelles** : corps neutre encodé | **61/64** | 3 refus nommés ; **61/61** miroir canonique ; **61/61** déterministe ; **61/61** sans clé de surface |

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
`CONFORME` (`python3 tools/rsn_interface.py`). **Noyau** : **18/18** contrôles ; **36/36** faits
avec falsificateur ; **36 occurrences / 34 ids** (2 corps partagés).

## 4. N3 — la pensée sur la RSN seule

Les 29 requêtes RSN du gold (**25 réponses + 4 refus**, dont **4 chaînes multi-sauts**) : les
24 premières portent sur les 10 phrases précédentes, les 5 nouvelles sur la chaîne
`toit → maison → colline` (2 phrases chaînées, 3 réponses de profondeur 2/3 + 1 refus de
profondeur 5). Exemples :

| requête (RSN) | réponse | source | degré |
|---|---|---|---:|
| `agent` de `dort` | le chat | s0/s1 | 0,55 |
| `lieu` de `dort` + `agent` le chat | sur le toit | s1 | 0,40 |
| `patient` de `agent` le chien | la souris | s2 | 0,55 |
| `agent` de `patient` la souris | le chien | s2 | 0,55 |
| `lieu` de `agent` le train | à 14 h | s4 | 0,40 |
| `agent` de `predicat` `lit` + `patient` un livre | le garçon | s5 | 0,55 |
| `patient` de `agent` le boulanger | le pain | s7 | 0,55 |
| `agent` de `patient` la poule | le renard | s9 | 0,55 |
| `predicat` de `agent` la femme | regarde | s6 | 0,55 |
| `agent` de `vole` / `danse` | **inconnu** (refus) | — | — |
| `lieu` de `agent` le toit, `profondeur: 2` | **sur la colline** (chaîne : sur la maison → sur la colline) | s10→s11 | 0,40 (min) |
| `lieu` de `agent` le chat, `profondeur: 3` | **sur la colline** (chaîne : sur le toit → sur la maison → sur la colline) | s1→s10→s11 | 0,40 (min) |
| `lieu` de `agent` le chat, `profondeur: 5` | **inconnu** (refus : chaîne trop courte) | — | — |

**Questions naturelles (bout en bout surface → N3, 24/24)** : « Qui dort ? » → `le chat` ;
« Qui dort sur le toit ? » → `le chat` ; « Où dort le chat ? » et « Où le chat dort ? » →
`sur le toit` ; « Où part le train ? » → `à 14 h` ; « Que fait le chat ? » → `dort` ;
« Qui mange la souris ? » → `le chien` ; « Qui lit un livre ? » → `le garçon` ; « Qui lit le
livre ? » → `le professeur` ; « Que vend le boulanger ? » → `le pain` ; « Que mange le
renard ? » → `la poule` ; « Que regarde la femme ? » → `le chat` ; « Qui vole ? », « Qui
danse ? » et « Que mange le chat ? » → **inconnu**. Le parseur N1 est **quatre gabarits
déterministes** (pas de NLU générale) ; 24/24 + 72/72 variantes + 6/6 refus.

- **Vue sans surface** : N3 ne reçoit qu'une `VueSansSurface` (texte/langue retirés) et des
  faits neutres (`corps`, `source_id`, `degre`) ; **34/34** contextes vus sont sans surface ;
  avec des **contextes masqués** (texte remplacé par des `x`, langue `xx`), les **29/29**
  réponses sont identiques.
- **Boucle de pensée** : `MoteurRSN` termine en `fixpoint (frontière vide)` sur les 29 requêtes
  (54 pas, 54 nouveaux, 0 répétition, 0 contradiction), trace **déterministe**
  (`8a9239d99e0463a5`).
- **Multi-saut** : `profondeur: N` sur une requête `lieu` compose N pas de proche en proche
  (entité extraite du lieu, source de cette entité) avec un degré = **min** des degrés des pas
  (composition floue ET) ; `q26`/`q27`/`q28` → 3 réponses justes, `q29` (profondeur 5) →
  **inconnu** (refus).
- **Contrôles négatifs** : table vide → **29/29** `inconnu` ; rôles permutés (agent↔patient,
  lieu→predicat, etc.) → **3/29** ; retrait des faits `predicat` → **18/29**.
- **Validation hors gold** : **10 phrases, 20 questions** et une chaîne de 2 pas sur des entités
  nouvelles (souris/table/tapis), sans réglage et sans recoupement du gold → **20/20** et
  **3/3 chaînes** (`tools/tests/test_modele_natif_3_niveaux_holdout.py`, test dans la porte).

## 5. Ce que ça ne prouve pas

1. **Le banc reste petit** : 12 phrases, 36 faits, 29 requêtes et 24 questions — démonstration
   des trois niveaux, pas une mesure de langue générale.
2. **N1 naturel reste lossy** : le miroir exact est sur la **notation canonique** ; le miroir
   texte réel est **28/64** et le format RSN v1 fuit la surface (fiche N1) ; le corps neutre
   encode **61/64** phrases réelles.
3. **Questions naturelles** : le parseur N1 couvre 4 gabarits (24/24, 72/72 variantes, 6/6
   refus) — pas une NLU générale ; le multi-saut suit le lieu par extraction d'entité
   (« sur le toit » → « le toit »), limité à la chaîne présente dans les faits.
4. **Pas de modèle neural dans la boucle** : N1 est le bloc de langue heuristique, N2/N3 sont
   symboliques ; le natif `drave-n0` q28 reste mesuré à part (porte propre **2,6835**, N4.9
   exact **35/40**). Le prochain pas est de brancher q28 en N1 (ou un plongement en N2).
5. **N3 lit des requêtes RSN** (ou des questions naturelles parsées par N1) ; l'égalité/ordre du
   noyau est minimal (pas d'arithmétique ni de quantification).
6. **`source_id`** est une annotation neutre de regroupement : elle vient de N1, pas de la
   surface lue par N3.
7. **Prérequis `tools/structures`** : les rôles `agent`/`patient`/`predicat` viennent des règles
   de ce sous-module ; sur une archive à froid sans lui, le bloc de langue rend des rôles
   génériques (`groupe nominal`, `prédicat`) et le banc échoue (erreur claire).

## 6. Fichiers et reproduction

```bash
python3 tools/modele_natif_3niveaux.py --bench --json work/modele_3_niveaux/resultats.json
python3 tools/tests/test_rsn_noyau.py      # RSN 3 niveaux : 5/5
python3 tools/tests/test_n1_surface.py     # N1 surface réelle : 7/7
python3 tools/tests/test_modele_natif_3_niveaux.py  # modèle : 22/22
python3 tools/tests/test_modele_natif_3_niveaux_holdout.py  # hors gold : 10/10
bash tools/porte-trois-niveaux.sh          # porte complète (99ᵉ porte)
```

| fichier | rôle |
|---|---|
| [`../tools/modele_natif_3niveaux.py`](../tools/modele_natif_3niveaux.py) | N1/N2/N3 + banc + autotest |
| [`../tools/rsn_interface.py`](../tools/rsn_interface.py) | `Noyau`, `RSNFormel`, `RSNNatif`, vue sans surface dans le modèle |
| [`../tools/n1_surface.py`](../tools/n1_surface.py) · [`rapport-n1-surface.md`](rapport-n1-surface.md) | N1 sur 64 phrases réelles (limites) |
| [`../tools/tests/trois_niveaux/gold.json`](../tools/tests/trois_niveaux/gold.json) | gold 12 phrases / 36 faits / 29 requêtes / 24 questions |
| [`../tools/tests/trois_niveaux/holdout.json`](../tools/tests/trois_niveaux/holdout.json) | validation hors gold : 10 phrases / 20 questions / 3 chaînes |
| [`../tools/porte-trois-niveaux.sh`](../tools/porte-trois-niveaux.sh) | la porte du modèle à trois niveaux |
| [`../docs/implantation/modele-natif-3-niveaux.md`](../docs/implantation/modele-natif-3-niveaux.md) | le guide d'utilisation (contrat, API, commandes, limites) |
| [`modele-natif-3-niveaux.json`](modele-natif-3-niveaux.json) | les 22 critères et toutes les mesures |

## 7. Verdict

- **N1** : encodeur/décodeur fonctionnels sur le gold (12/12, 25/25 variantes, questions 24/24
  + 72/72 variantes + 6/6 refus, miroir canonique 10/10 + 20/20 synthétique, 7/7 refus, corps
  neutre 61/64 sur 64 phrases réelles) ; **limite** : texte naturel lossy 28/64.
- **N2** : noyau formel (18/18, tri-état, preuves vérifiées, `degre=None`), faits flous
  (0,40/0,55, jamais promus), affirmations (contexte validé, 36/36 falsificateurs), **5/5**
  adaptateurs conformes.
- **N3** : **24/24** requêtes et **24/24** questions naturelles bout en bout, sans surface
  (23/23 + masqué 24/24), déterministe, refus sur table vide, **2/24** sous permutation,
  **13/24** sans prédicats, boucle qui termine.
- **Le modèle natif à trois niveaux est fonctionnel ; il reste symbolique et petit** — la
  suite : branchement du natif q28 en N1, plongement neural en N2, gold plus large.
