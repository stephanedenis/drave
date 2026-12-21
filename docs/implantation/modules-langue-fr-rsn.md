# Modules langue T2 `fr`/`en` portés par fr-RSN

> **Rôle** : spécifier l'intégration du modèle fr-RSN (F1b→F4-bis) dans les **modules
> langue T2** de la traduction RSN (priorité T, session 85de). **Périmètre** : `fr` et `en`
> seulement ; `de`/`es` sont refusés nommément (`FR_RSN_LANGUE`) et non prétendus.
> **Implémentation** : [`tools/traduction_rsn_t2_fr_rsn.py`](../../tools/traduction_rsn_t2_fr_rsn.py) ·
> **Banc** : [`reports/rapport-traduction-rsn-t2-fr-rsn.md`](../../reports/rapport-traduction-rsn-t2-fr-rsn.md) ·
> **JSON** : [`reports/fr-rsn-t2.json`](../../reports/fr-rsn-t2.json) ·
> **Modèle** : [`fr-rsn.md`](fr-rsn.md) · **RSN v0** : [`format-rsn.md`](format-rsn.md).

## 1. Interface publique

```python
from tools import traduction_rsn_t2_fr_rsn as t2

doc = t2.analyser(texte, "fr")                  # ou "en" ; "de"/"es"/autre -> FR_RSN_LANGUE
surface = t2.realiser(doc, "complet")            # exact par construction
surface = t2.realiser(doc, "semantique", table=table)  # ponctuation + morphosyntaxe fermée
surface = t2.realiser(doc, "sans_structure")     # ou sans_style, semantique_nu
table = t2.table_depuis_textes(texte_train, "fr")      # ou "en"
```

| fonction | contrat | refus |
|---|---|---|
| `analyser(texte, langue)` | `fr` → `analyser_fr`, `en` → `analyser_en` (morphologie anglaise par défaut, F4-bis) ; RSN fr-rsn/1 valide | `FR_RSN_LANGUE` si langue ∉ {fr, en} |
| `realiser(doc, mode, table=None)` | modes `complet`, `sans_style`, `sans_structure`, `semantique`, `semantique_nu` de `realiser_fr` | `FR_RSN_LANGUE` si document non fr/en ; `FR_RSN_MODE` si mode inconnu |
| `table_depuis_textes(texte, langue)` | table `(atome, POS, traits) → forme` apprise hors test | `FR_RSN_LANGUE` |
| `charger_t0(work)` | paragraphes uniques train/test `fr`/`en` du banc T0 + comptage `de`/`es` | `FR_RSN_CORPUS` si banc absent |
| `mesurer(work, limite=None)` | banc T2 complet, JSON strict `drave.fr-rsn-t2` | — |

## 2. Ce que porte le module

- **Analyse** : parseur documentaire universel, blocs flous (8 types), style (7 degrés),
  format RSN v0 (corps `atomes`/`ordre`/`niveaux`, identités), annotation `fr-rsn/1`
  (ponctuation, morphosyntaxe fermée et traits, langue, degrés Ł3, confiance, couverture,
  `inconnu`).
- **Pack français** : POS heuristique `fr`, lexique V14 français consolidé (22 999 mots),
  morphosyntaxe fermée française.
- **Pack anglais** : POS heuristique `en`, lexique V14 Panini (7 542 mots), morphologie
  par défaut (F4-bis, 174 entrées de table sur le train T0), traits anglais.
- **Réalisation** : modes fr-RSN ; la table de réalisation est apprise sur le **train T0**
  (hors test), jamais sur le test ; `plus haute fréquence` par clé.
- **Morphologie française dans T2 (F7-ter)** : `EXTENSION_LEX_FR_T2 = "morphologie"` —
  activée par défaut pour `fr` dans les modules T2 seulement (le défaut de `fr_rsn.py` et
  F1b reste `aucune`, car la morphologie y baisse le sémantique et perd le hash UDHR) ;
  CLI `--extension-lex-fr` pour `aucune`.

## 3. Protocole du banc T2

1. Lire `work/traduction-rsn/bench/*.jsonl` (16 paires, 26 321 exemples T0).
2. Dédupliquer par texte les paragraphes `fr` (cibles) et `en` (sources) du split **test**.
3. Construire les tables sur le split **train** uniquement (concaténation `\n\n`).
4. Vérifier la fuite par lignes longues (≥ 40 caractères) entre train (table) et test : **0**.
5. Pour chaque paragraphe test : analyser → RSN valide (`rsn_codec.verifier`), mesurer
   couverture/inconnu/confiance ; réaliser `complet` (exact, chrF) ; réaliser `semantique`
   et `semantique_nu` (chrF, lignes de structure après ré-analyse, miroir hash, accord
   d'atomes) ; déterminisme sur 50 paragraphes.
6. Refuser `de` et `es` (`FR_RSN_LANGUE`) et compter les exemples T0 non couverts.

**Critères T2** : couverture lexicale mesurée ; taux d'analyse (RSN valides) et de
réalisation (complet exact / sémantique) mesurés ; **parité Python/Rust non faite** (aucun
port Rust de fr-RSN) — critère ouvert ; aucune langue hors corpus prétendue.

## 4. Résultats de référence (2026-12-21)

| métrique | FR (4 739 par.) | EN (5 721 par.) |
|---|---:|---:|
| RSN valides | 100 % | 100 % |
| couverture lexicale moyenne | 0,6948 | 0,4358 |
| réalisation complète exacte | 100 % | 100 % |
| réalisation sémantique chrF moyen | 44,09 | 49,14 |
| `semantique_nu` chrF moyen | 17,53 | 21,67 |
| lignes identiques (sém.) | 100 % | 94,49 % |
| miroir hash (sém.) | 100 % | 100 % |
| table (entrées) | 120 | 181 |
| fuite lignes longues train/test | 0 | 0 |

Durée totale : ~92 s CPU. **Limites** : `fr`/`en` seulement ; pas de Rust ; `complet` exact
par construction ; table T0 = réalisation, pas traduction ; pas de gold humain.

## 4 bis. Rendement (F9)

Le banc T2 séquentiel reste la référence ; `tools/fr_rsn_parallele.py --mesurer --jobs 1,8,16,32`
parallélise l'évaluation par processus `fork` (blocs de 64 paragraphes, tables héritées en
copy-on-write) avec agrégation ordonnée et **égalité stricte** des métriques hors temps :
évaluation FR 29,33 → 1,90 s (×15,40 à 32 jobs ; ×11,64 à 16), EN 35,42 → 2,29 s (×15,45 ;
×12,06 à 16), `cpu/wall` 26,5–27,0 ; construction des tables 12,76 + 15,27 = 28,03 s non
parallélisée (85 % du total à froid à 32 jobs ; total 92,8 → 32,4 s, ×2,86). **Cache disque
des tables (F9-bis)** : 115/181 entrées sérialisées en JSON (3,1–4,2 Ko), lecture < 1 ms,
tables strictement équivalentes ; total à chaud 32 jobs **4,12 s** pour 10 460 paragraphes
(FR 1,86 s + EN 2,26 s), ×22,5 vs séquentiel froid. Détails :
[`rapport-fr-rsn-rendement.md`](../../reports/rapport-fr-rsn-rendement.md) et
[`rapport-fr-rsn-rendement-bis.md`](../../reports/rapport-fr-rsn-rendement-bis.md). **F9-ter** : clé v2 avec empreinte SHA-256 des sources de table (`fr_rsn.py`, `fr_rsn_lex_en.py`, `fr_rsn_lex_fr.py`, `traduction_rsn_t2_fr_rsn.py`), écriture temporaire + `os.replace` ; T2 courant F7-ter, total à chaud 4,11 s (×22,3 vs 91,6 s froid) ; [`rapport-fr-rsn-rendement-ter.md`](../../reports/rapport-fr-rsn-rendement-ter.md).

## 5. Hors périmètre / prochaines actions

- `de` et `es` : non couverts (1 425 et 2 023 exemples test T0 non prétendus) → modules
  langue à construire (session T, T2b).
- Parité Python/Rust : aucune pour fr-RSN → à décider (port Rust ou dérogation nommée).
- Traduction interlingua (T1/T3/T4) : distincte de ces modules ; le pipeline T1 reste
  négatif (macro 15,87 contre plancher 23,33).
