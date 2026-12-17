# Le modèle natif à trois niveaux — guide d'utilisation

> **Ce que ce document est.** Le **guide d'utilisation** du modèle natif à trois niveaux
> (`tools/modele_natif_3niveaux.py`) : son contrat, son API, ses commandes, ses mesures et ses
> limites. La **théorie** est dans [`modele-natif.md`](../theorie/modele-natif.md) (surface,
> RSN, pensée) et [`rsn-3-niveaux.md`](../theorie/rsn-3-niveaux.md) (noyau, faits,
> affirmations) ; les **chiffres** sont dans
> [`reports/rapport-modele-natif-3-niveaux.md`](../../reports/rapport-modele-natif-3-niveaux.md)
> et [`reports/rapport-n1-surface.md`](../../reports/rapport-n1-surface.md).

## 1. Ce que c'est

**Prérequis** : Python 3.10+ et le sous-module `tools/structures` (les rôles `agent`/`patient`/
`predicat` du bloc de langue viennent de ses règles ; sans lui, le bloc rend des rôles
génériques et le banc échoue — prérequis testé sur une archive à froid).

Un **modèle natif hybride** (blocs classiques déterministes, sans LLM, sans GPU, sans réseau)
qui exécute les **trois niveaux** du contrat Drave de bout en bout :

| niveau | rôle | dans le code | entrée → sortie |
|---|---|---|---|
| **N1 — surface** | lire la surface, rendre la surface | `N1Surface` (`encoder_texte`, `decoder`, `lire_canonique`, `requete_texte`) | surface → RSN (prédications ou requête) ; RSN → notation canonique |
| **N2 — RSN** | porter le sens, les preuves et le bruit | `N2RSN` + `RSNNatif` (`Noyau`, `RSNFormel`) | RSN → RSN (affirmations, noyau, faits flous, contexte) |
| **N3 — pensée** | décider sur la RSN seule | `N3Pensee` + `MoteurRSN` sur `VueSansSurface` | requête RSN + faits RSN → décision tracée ou `inconnu` |

Le modèle ne lit **jamais** la surface en N3 : `VueSansSurface` retire `texte` et `langue` du
contexte avant toute requête ; l'id d'une affirmation ne dépend que de son corps canonique.

## 2. Démarrage rapide

```bash
# le banc complet (21 critères, contrôles négatifs) et son JSON
python3 tools/modele_natif_3niveaux.py --bench --json work/modele_3_niveaux/resultats.json

# l'autotest (code 0 si le modèle est fonctionnel)
python3 tools/modele_natif_3niveaux.py --autotest

# le manifeste déclaratif (trois niveaux, ports, invariants, limites)
python3 tools/modele_natif_3niveaux.py --manifeste

# la porte dédiée (l'interface RSN, les tests N1/N2/N3 et les invariants JSON)
bash tools/porte-trois-niveaux.sh
```

Exemple Python — **surface → RSN → pensée → réponse** :

```python
from tools.modele_natif_3niveaux import ModeleNatif3Niveaux

m = ModeleNatif3Niveaux()
m.ingerer("Le chat dort sur le toit.", "s0")
m.ingerer("Le chien mange la souris.", "s1")

requete = m.n1.requete_texte("Où dort le chat ?")   # N1 : surface → requête RSN
r = m.repondre(requete)                             # N3 : RSN seule → décision
assert r["statut"] == "settled" and r["reponse"] == "sur le toit"
```

Résultat : `{"statut": "settled", "reponse": "sur le toit", "source_id": "s0",
"degre": 0.4, "circularite": {...}, "explain": {...}}`. Une question sans réponse dans la
RSN rend `statut="inconnu"` (refus), jamais une invention.

## 3. Les trois niveaux en détail

### N1 — surface (`N1Surface`)

- `encoder_texte(texte, source_id)` : `Heuristique().analyser` (bloc de langue natif) →
  **prédications neutres** `{type, role, forme, cible}` (formes normalisées : casse, espaces,
  ponctuation) + contexte `{texte, span, langue, version, source_id}` + degré (confiance).
  Textes vides ou sans prédication → `RefusSurface`.
- `decoder(corps_list)` / `lire_canonique(surface)` : notation `RSN-PREDICATIONS v1`
  (en-tête + lignes `role<TAB>forme<TAB>cible`). Le miroir `RSN → surface → RSN` est **exact**
  sur cette notation (10/10 sur le gold, 20/20 sur 20 RSN synthétiques) ; le texte naturel
  perdu par le quotient n'est **pas** reconstruit (miroir texte réel : 28/64, voir la fiche N1).
- `requete_texte(texte)` : quatre gabarits déterministes de question → requête RSN :
  `Qui <verbe> [complément] ?`, `Où <verbe> <agent> ?` / `Où <agent> <verbe> ?`,
  `Que fait <agent> ?`, `Que <verbe> <agent> ?` (un complément prépositionnel spatial va dans
  `lieu`, sinon dans `patient`). Toute autre forme → `RefusSurface`.
- Sur les **64 phrases réelles** (gold-analyseur + 5 en) : corps neutre **61/64** (3 refus),
  miroir canonique **61/61**, déterminisme **61/61** ; la fuite de surface du format RSN v1 est
  mesurée dans [`rapport-n1-surface.md`](../../reports/rapport-n1-surface.md) (langue 100 %,
  texte source 64/64 dans le RSN v1 brut ; le corps neutre du modèle n'a aucune de ces clés).

### N1 neural — adaptateur et repli (17/12)

- [`tools/n1_neural_adapter.py`](../../tools/n1_neural_adapter.py) expose **`N1Neural`**
  (checkpoint q28, `encoder_texte` compatible `N1Surface`, chargement paresseux de torch) avec
  **repli automatique** sur `N1Surface` si sortie vide, erreur, échec de lecture ou aucune
  prédication valide ; contextes N2 valides `{texte, span, langue, version:"n1-neural", source_id}`.
  Tests **8/8** sans GPU ; **défaut inchangé** (`ModeleNatif3Niveaux()` = 22/22, holdout 20/20 + 3/3).
- Checkpoint naturel gabarits+mix (`q28_nat_grand_continue_mix_16000`) sur 61 phrases réelles :
  **9/61 exact (14,75 %)**, parse 61/61, **F1 0,431** ; sur 30 phrases naturelles :
  **28 voies neurales / 2 replis**, **2/28** exact neurale seule (F1 0,289).
- **Meilleur checkpoint naturel 10×** (`q28_nat10_continue_mix_24000`) : 61/61 voies neurales,
  0 repli, **13/61 exact (21,31 %)**, F1 **0,474** ; 30 naturelles : 30/0 repli, 2/30 exact, F1
  **0,347** ; non défaut (seuil 50 % / F1 0,5 non atteint).
- Décodage contraint par la grammaire RSN1 (greedy masqué, beam 2) : parse 100 %, **8/61 exact**
  (13,1 %), F1 0,373 / 0,378 — **négatif nommé**, ne bat pas le greedy standard. L'adaptateur
  **n'est pas le défaut** ; fiches
  [`rapport-n1-neural-adapter.md`](../../reports/rapport-n1-neural-adapter.md) et
  [`rapport-n1-neural-decode.md`](../../reports/rapport-n1-neural-decode.md).

### Surface neutre (17/12)

[`tools/n1_surface_neutre.py`](../../tools/n1_surface_neutre.py) projette la RSN vers un corps
neutre `{type, role, forme, cible}` : sur les 64 phrases réelles, **0 langue / 0 span / 0 fait de
surface** dans les corps, **171/171 prédications conservées** (64/64), surface déplacée dans
l'annotation séparée (hors corps et hors empreinte). Les formes lexicales restent du contenu
(360/400 tokens source). Le **miroir sémantique reste 28/64** (inchangé), le décodeur naturel
61/64 ; l'annotation assistée restaure **64/64** le texte et l'état, mais c'est une
**restitution de surface**, pas une reconstruction sémantique. Test **7/7** ; fiche
[`rapport-n1-surface-v2.md`](../../reports/rapport-n1-surface-v2.md).

### N2 — RSN (`N2RSN`, `RSNNatif`, `Noyau`, `RSNFormel`)

- **Noyau formel** : `assert_`, `query` (tri-état strict `prouve`/`refute`/`inconnu`,
  `degre=None`), `promote` (preuve **vérifiée** : `egalite_reflexive`, `egalite_symetrique`,
  `egalite_transitive`, `ordre_transitif`, `modus_ponens`, `axiome` enregistré ; une preuve
  sans règle, sans prémisse prouvée ou avec une mauvaise conclusion est **refusée**).
- **Faits flous** : degrés [0,1], falsificateur `ce_qui_le_refuterait` rendu par `explain`,
  `compose(regles)` en Zadeh (`et` = min, `ou` = max) — une composition reste une hypothèse,
  elle **ne promeut jamais** en `prouve`.
- **Affirmations** : contexte source structuré validé
  `{texte, span, langue, version, source_id}` (span dans les bornes du texte, langue/version
  non vides), provenance, chaîne `explain`. L'id est le SHA-256 du corps canonique seul.
- `N2RSN.asserer_predications(preds)` ingère les prédications N1 ; `N2RSN.rsn` expose les cinq
  verbes de l'interface (`assert_`, `query`, `promote`, `explain`, `context`).

### N3 — pensée (`N3Pensee`, `MoteurRSN`)

- Reçoit une `VueSansSurface` (les cinq verbes, `texte` et `langue` retirés) et les faits
  neutres (`corps`, `source_id`, `degre`).
- Une requête est un objet RSN `{demande: rôle, filtres: {rôle: valeur, ...}}`. Les filtres
  désignent les sources (grâce à `source_id`) où ils apparaissent ; la réponse est la forme
  du rôle demandé, départagée par le degré puis par l'ordre de source ; sinon `inconnu`.
- `MoteurRSN` déroule la boucle anytime (garde anti-boucle, trace, circularité) et rend la
  décision avec `explain` ; la terminaison est tracée (`fixpoint`, `budget`, `contradiction`).
- **Multi-saut** : une requête `lieu` avec `"profondeur": N` compose N pas de proche en proche
  (entité extraite du lieu, puis source de cette entité), degré = min des degrés (ET flou) ;
  au-delà de la chaîne disponible, la réponse est `inconnu` (refus).

## 4. Mesures du 15/12

| niveau | mesure | chiffre |
|---|---|---:|
| **N1** | prédications exactes / corps neutres / variantes | 12/12 · 36/36 · 25/25 |
| **N1** | questions naturelles / variantes / refus | 24/24 · 72/72 · 6/6 |
| **N1** | miroir canonique / synthétique / refus | 12/12 · 20/20 · 7/7 |
| **N1** | 64 phrases réelles : corps neutre / miroir canonique / déterminisme | 61/64 · 61/61 · 61/61 |
| **N2** | adaptateurs conformes / noyau / falsificateurs | 5/5 · 18/18 · 36/36 |
| **N2** | flou ET / OU (jamais promus) | 0,40 · 0,55 |
| **N3** | requêtes (dont 4 chaînes) / questions naturelles | 29/29 · 24/24 |
| **N3** | vue sans surface / contextes masqués / déterminisme | 34/34 · 29/29 · oui |
| **N3** | table vide / permutation des rôles / sans prédicats | 29/29 inconnu · 3/29 · 18/29 |
| **total** | critères du banc | **22/22** (`porte-trois-niveaux` verte, 99ᵉ porte) |
| **hors gold** | 10 phrases / 20 questions / 3 chaînes nouvelles, sans réglage | **20/20 · 3/3** |

## 5. Limites et suite

- **Banc petit** : 12 phrases, 36 faits, 29 requêtes (dont 4 chaînes), 24 questions — démonstration des trois
  niveaux, pas une mesure de langue générale.
- **N1 naturel lossy** : le miroir exact est sur la notation canonique ; le texte source n'est
  pas reconstruit (28/64) et le format RSN v1 fuit la surface (fiche N1).
- **N1 neural mesuré à côté (16–17/12)** : le SFT q28 apprend surface → `RSN1` (100 % aléatoire 1000/1000 /
  99,28 % lexical 1382/1392 à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; bout en bout N1 neural → N2/N3 400/400) ;
  le N3 neural direct reste à ~15 % ; sur **texte naturel** enrichi 10× (45 000 paires multi-sources, 500 externes,
  mélange synthétique), le N1 neural atteint **13/61 exact (21,31 %), F1 0,474**, littérature 1 000
  phrases 6,2 % / F1 0,307, externe F1 0,294, gabarits 96–98 % — **critère 50 % / F1 0,5 non atteint,
  N1 classique reste défaut** ; à **32k** (lr 2e-5) F1 réel **0,505**, littérature 32/300 (10,67 %), externe 33/500
  (6,6 %), exact réel 11/61 (18,03 %) — le F1 seul franchit 0,5, le critère non ; variante normalisée
  (16k : 9/61, F1 0,425, sous le brut) et sonde N2 dans les fiches ; le **corpus riche** (adjectifs, passé composé, relatives, pluriel,
  négation, adverbes) donne 99,17 % en gabarit mais seulement **1–3/61** exact hors gabarits (parse 88–95 %) ; voir
  [`rapport-n1-neural-naturel-10x.md`](../../reports/rapport-n1-neural-naturel-10x.md) ;
  [`n1_neural_rsn.py`](../../tools/n1_neural_rsn.py) et la fiche [`rapport-n1-neural.md`](../../reports/rapport-n1-neural.md).
  N1 classique reste le bloc par défaut ; le natif `drave-n0` q28 garde sa porte propre 2,6835.
- **Questions naturelles** : quatre gabarits déterministes, pas une NLU générale.
- **Noyau minimal** : égalité, ordre, différence, implication, modus ponens, négation ; pas
  d'arithmétique ni de quantification.
- **Sous-module `tools/structures` requis** pour les rôles du bloc de langue : sur une archive
  sans lui, les phrases sont lues avec des rôles génériques (`groupe nominal`, `prédicat`) et
  le banc échoue ; les questions N1 (`requete_texte`) et la RSN (N2) ne dépendent pas de lui.

## 6. Fichiers

| fichier | rôle |
|---|---|
| [`../../tools/modele_natif_3niveaux.py`](../../tools/modele_natif_3niveaux.py) | le modèle N1/N2/N3, le banc et l'autotest |
| [`../../tools/rsn_interface.py`](../../tools/rsn_interface.py) | `Noyau`, `RSNFormel`, `RSNNatif` (interface à cinq verbes) |
| [`../../tools/n1_surface.py`](../../tools/n1_surface.py) | le banc N1 sur 64 phrases réelles (miroir, invariance, non-fuite) |
| [`../../tools/tests/trois_niveaux/gold.json`](../../tools/tests/trois_niveaux/gold.json) | le gold (12 phrases, 29 requêtes, 24 questions) |
| [`../../tools/porte-trois-niveaux.sh`](../../tools/porte-trois-niveaux.sh) | la porte (99ᵉ) |
| [`../../tools/tests/test_modele_natif_3_niveaux_holdout.py`](../../tools/tests/test_modele_natif_3_niveaux_holdout.py) · [`holdout.json`](../../tools/tests/trois_niveaux/holdout.json) | la validation hors gold (20/20 + 3/3 chaînes) |
| [`../../reports/rapport-modele-natif-3-niveaux.md`](../../reports/rapport-modele-natif-3-niveaux.md) | la fiche de résultat et ses limites |
| [`../../tools/n1_neural_rsn.py`](../../tools/n1_neural_rsn.py) · [`../../tools/tests/test_n1_neural_rsn.py`](../../tools/tests/test_n1_neural_rsn.py) | N1 neural (corpus `RSN1`, SFT, éval, bout en bout, QA) ; test 3/3 |
| [`../../reports/rapport-n1-neural.md`](../../reports/rapport-n1-neural.md) · [`../../reports/rapport-n1-neural-naturel.md`](../../reports/rapport-n1-neural-naturel.md) · [`../../reports/rapport-n1-neural-naturel-10x.md`](../../reports/rapport-n1-neural-naturel-10x.md) | fiches N1 neural (gabarits, naturel 16/12, naturel 10× 45k 17/12 : 13/61, F1 0,474) |
| [`../../tools/n1_neural_adapter.py`](../../tools/n1_neural_adapter.py) · [`../../tools/n1_neural_decode.py`](../../tools/n1_neural_decode.py) | adaptateur `N1Neural` avec repli classique · décodage contraint RSN1 (greedy masqué, beam) |
| [`../../reports/rapport-n1-neural-adapter.md`](../../reports/rapport-n1-neural-adapter.md) · [`../../reports/rapport-n1-neural-decode.md`](../../reports/rapport-n1-neural-decode.md) | fiches adaptateur N1 neural (9/61, défaut inchangé) · décodage contraint (8/61, négatif) |
| [`../../tools/n1_surface_neutre.py`](../../tools/n1_surface_neutre.py) · [`../../reports/rapport-n1-surface-v2.md`](../../reports/rapport-n1-surface-v2.md) | projection neutre N1 (0 fuite dans les corps, 171/171 prédications) · sa fiche |
