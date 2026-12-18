# T-5 — Gold de référence interlingua **non humain** et protocole T15/B13

> **En une ligne** : un gold de **référence non humain** (`humain=false`,
> `revue_humaine="absente"`) construit à partir de C3/C3d, déterministe et traçable, avec
> contrôles négatifs et un **protocole** prêt pour le futur gold humain T15/B13 — qui reste
> **absent**. Ce rapport ne prétend jamais fournir un gold humain ni valider B13/T15.
>
> **Données** : [`interlingua-gold-reference.json`](interlingua-gold-reference.json)
> · **Module** : [`gold_reference.py`](../tools/interactions/gold_reference.py)
> · **Tests** : [`test_gold_reference.py`](../tools/tests/interactions/test_gold_reference.py)
> · **Date** : 2026-12-17 · **Aucun commit de sous-agent**.

## Dispositif

- **Source C3** (`corpus_interlingua.py`, seed 0) : `corpus_semantique(60)` (60 documents ×
  6 formats, 5 folds), `exemples_actions_stratifies()` (84 exemples, 28/28/28, 12 actions),
  `traces_interaction(30)` (30 traces, 5 familles, 6 actes).
- **Source C3d** (`corpus_reel_interlingua.py`, seed 0, si disponible) : `corpus_reel(90)`
  (90 documents réels, 3 classes équilibrées, provenance `{source, ligne, offset, mots}`,
  3 folds). Disponible ici : `true`.
- **Construction** : pure, sans réseau, sans écriture hors CLI ; chaque item porte `schema`,
  `version`, `humain=false`, `source`, `provenance`, `tache`, `entree`, `cible`, `split`,
  `licence`, `usage`, `revue_humaine="absente"`, `id`, `groupe`.
- **Splits déterministes et disjoints** : C3 fold 0→test, 1→dev, 2–4→train ; C3d fold 0→test,
  1→dev, 2→train ; actions selon le split stratifié existant ; dialogue stratifié par famille
  (1 test, 1 dev, le reste train).
- **API** : `gold_reference()`, `echantillon_annotation_humaine(n=30)`, `valider_gold(g)`,
  `mesurer()` ; CLI `python3 -m tools.interactions.gold_reference --mesure [JSON]`.

## Tailles par tâche et par split

| tâche | total | train | dev | test | sources |
|---|---:|---:|---:|---:|---|
| `classe_document` | 900 | 396 | 252 | 252 | C3 synthétique 360 + C3d réel 540 |
| `action_stratifiee` | 84 | 28 | 28 | 28 | C3 actions stratifiées |
| `dialogue` | 30 | 20 | 5 | 5 | C3 traces d'interaction |
| **total** | **1 014** | **444** | **285** | **285** | |

## Sources et provenance

- C3 synthétique : `tools/interactions/corpus_interlingua.py::corpus_semantique` (seed 0,
  `document_id`, `fold`, `format`, `deterministe=true`).
- C3 actions : `…::exemples_actions_stratifies` (`exemple_id`, `index_action`, `variante`,
  `format`).
- C3 dialogue : `…::traces_interaction` (`trace_id`, `famille`, `format`, `n_evenements`,
  `rejeu_identique`).
- C3d réel : `tools/interactions/corpus_reel_interlingua.py::corpus_reel` (seed 0,
  `document_id`, `fold`, `format`, et provenance d'origine `source`/`ligne`/`offset`/`mots`) ;
  sources lues bornées : `data/corpus_fr_litterature.txt`, 16 fichiers `docs/theorie/*.md` et
  `docs/methode/*.md`, 8 fichiers `docs/implantation/*.md`.
- **Empreinte SHA-256 du gold** : `0ee216126f0e5061ee7ca6a41020db49bedab3ae57e54eadfc73a94c505d8ac4`.
- **Licence/usage** : usage interne Drave (recherche/reproductibilité), redistribution externe
  à établir ; **ne jamais présenter comme gold humain T15/B13**.

## Protocole T15/B13 (gold humain — à exécuter plus tard)

1. **Tâches de pensée/action** : `classe_document` (classer un document rendu), 
   `action_stratifiee` (capacité, action canonique, paramètres), `dialogue` (issue/famille
   d'une trace) ; `t15_b13_pensee` nomme la tâche de pensée visée, **toujours non fournie**.
2. **Unités d'annotation** : un document formaté ; une surface d'action ; une trace
   d'interaction rejouable.
3. **Échantillon minimal prêt à annoter** : `echantillon_annotation_humaine(n=30)` —
   **30 items** (10 par tâche, split test prioritaire, équilibre des sources), exporté en
   JSON (`items`) et **JSONL** (`jsonl`), champs `annotateur_1`, `annotateur_2`,
   `adjudication`, `desaccord` vides ; aucune annotation humaine n'est fournie.
4. **Double codage** : 2 annotateurs indépendants, sans voir le codage de l'autre ni la cible
   de référence ; 100 % des items ; accord attendu **brut ≥ 0,85** et **kappa de Cohen ≥ 0,70**
   par tâche (consignés avec macro/micro).
5. **Adjudication et désaccords** : un troisième annotateur tranche chaque désaccord avant gel
   de version ; **tous les désaccords sont conservés** (annotateur 1, annotateur 2,
   adjudication, désaccord non résolu), jamais supprimés.
6. **Split tenu à l'écart** : le split `test` est gelé par empreinte, hors développement du
   prompt/modèle/règles.
7. **Provenance** : source, identifiant, ligne/offset si réel, version, date, annotateur
   pseudonyme, licence, empreinte ; aucune PII.
8. **Embargo/version** : version incrémentale + changelog + SHA-256 ; codages bruts archivés
   sous embargo jusqu'à publication.
9. **Critères de remplacement du gold de référence** : ≥ 200 items double-codés couvrant les
   3 tâches et le test gelé, accord brut ≥ 0,85 et kappa ≥ 0,70 par tâche après adjudication,
   100 % des désaccords adjudiqués ou marqués non résolus, provenance et licence complètes,
   rapport humain publié et gelé par empreinte. Le gold de référence non humain reste archivé
   et étiqueté `humain=false`.

## Contrôles (tous verts, `controles_tous_verts=true`)

- **`humain=true` refusé** (`GOLD_HUMAIN_NON_FOURNI`), en tête et sur un item.
- **Gold vide refusé** (`GOLD_VIDE`), **gold invalide/schéma** refusé
  (`GOLD_SCHEMA_INVALIDE`), **tâche/split** refusés (`GOLD_TACHE_INCONNUE`,
  `GOLD_SPLIT_INVALIDE`), **entrée/cible vide** refusées.
- **Provenance manquante refusée** (`GOLD_PROVENANCE_MANQUANTE`).
- **Revue humaine affirmée refusée** (`GOLD_REVUE_HUMAINE_NON_FOURNIE`).
- **Fuite train/test = 0** (et train/dev, dev/test = 0, par `id` et `groupe`) ; une fuite
  fabriquée est refusée (`GOLD_FUITE`).
- **Labels permutés → chute mesurée** (sonde Naïve Bayes, train/test) :

| tâche | référence | permutées | chute |
|---|---:|---:|---:|
| `classe_document` (C3 synthétique) | 1,0000 | 0,0000 | 1,0000 |
| `classe_document` (C3d réel) | 0,7111 | 0,1000 | 0,6111 |
| `classe_document` (pondéré) | 0,7936 | 0,0714 | 0,7222 |
| `action_stratifiee` | 1,0000 | 0,0000 | 1,0000 |
| `dialogue` | 0,8000 | 0,0000 | 0,8000 |

- **Déterminisme** : 2 appels identiques (même empreinte SHA-256).
- **JSON strict** : sans NaN/Infinity, aller-retour `parse_constant` refusé ; JSONL strict.
- **Échantillon** : 30 items, 10/10/10, `humain=false`, `revue_humaine="absente"`.

## Limites

- **Gold non humain** : aucune validation humaine, aucune annotation humaine ; **B13/T15
  humain reste absent**.
- Corpus synthétique C3 + corpus réel C3d **borné** (lecture locale limitée, 3 classes,
  6 formats) ; pas de langage libre.
- Gold dérivé mécaniquement des registres/sondes existants : **circularité possible** sur
  les actions (les surfaces et cibles viennent du même registre).
- **Dérive possible** si les sources C3/C3d ou les formats changent sans versionner le gold.
- Les traces de dialogue sont issues d'actions canoniques du registre, pas d'un dialogue libre.
- L'échantillon de 30 items ne garantit pas statistiquement le futur gold humain.

## Ce qui pourrait être faux

- Un accord élevé des sondes sur le gold de référence **ne prouve pas** une qualité humaine.
- La sonde Naïve Bayes mesure la **séparabilité lexicale**, pas la pensée ni la sémantique
  profonde.
- Les classes réelles sont **thématiques et bornées** : généralisation hors corpus non établie.
- Les labels permutés cycliquement ne testent qu'un type de désaccord ; un contrôle aléatoire
  reste à faire.
- Les chiffres du corpus réel (0,7111) peuvent varier si les fichiers locaux changent.

## Reproductibilité

```bash
python3 -m tools.interactions.gold_reference --mesure reports/interlingua-gold-reference.json
python3 -m unittest tools.tests.interactions.test_gold_reference -v
bash tools/porte-interlingua.sh
```
