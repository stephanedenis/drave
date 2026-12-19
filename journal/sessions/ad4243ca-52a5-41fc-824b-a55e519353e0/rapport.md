# Session ad4243ca — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ad4243ca-52a5-41fc-824b-a55e519353e0` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:43 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 33 |
| Appels d'outils | 48 |
| Fichiers touchés | 4 |
| Commandes | 42 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU/IO uniquement (GPU occupés ; pas d'entraînement).  OBJECTIF (suite N2 large : `reports/rapport-n2-large.md` — 29,06 Mo, 8 000 pas ≈1,13 époque, val 3,0255/test 3,00 … [2708 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2988 caractères tronqués]

*48 appels d'outils.* Actions notables :

- bash — List data dirs and tools
- bash — List work, n2 reports
- bash — Read first 60 lines of N2 report
- bash — Inspect tools structure and tests dir
- bash — Read report tail and canal_structure.py
- bash — Read verifie_contamination.py head
- bash — Locate large corpus builder and inspect samples
- bash — Grep structure of corpus_propre_large.py
- bash — Read corpus large report head
- bash — Sizes, hashes, newline counts of corpora
- bash — Read corpus_propre.py header
- bash — Inspect corpus JSON metadata
- bash — Inspect existing test and porte-n2 command
- bash — Dump corpus-propre.json fields
- … et 34 autres

**Synthèse produite :**

⏵ Rapport final N2 large — audit split et sous-corpus apparié 3,24 Mo
1. Fait — audit split : val=test=180 224 o (22 chunks de 8 192 o, paires adjacentes test→val), 0/2 814 contamination outil partout, LCS val↔test 94 o, 172 shingles partagés à 64 o mais 0 à 96/128 o ; métrique n-gramme hors modèle mixte (fichiers −0,0042 bit, fenêtres éval +0,0491 bit moyen, médiane −0,0112) → pas de preuve robuste de test intrinsèquement plus facile ; sous-corpus 3 244 855 o, 32 461 passages, proportions 11,16/52,77/36,07 %, 0/2 814 val et test.
2. Fichiers — `tools/n2_large_diagnostic.py`, `tools/tests/test_n2_large_diagnostic.py`, `reports/rapport-n2-large-diagnostic.md`, `reports/n2-large-diagnostic.json` (strict, 49 925 o), `data/corpus_propre_large_3mo/{train.txt,train.canal}`, `work/n2-large-diagnostic/preregistrement.md` (sha `22df0f8c…`).
3. Mesure — `python3 tools/n2_large_diagnostic.py tout` → exit 0 en 60 s CPU, JSON strict re-parsé sans NaN/Infinity ; `python3 -m pytest -q tools/tests/test_n2_large_diagnostic.py` → 9 passed (0,25 s) ; sous-corpus sha256 `d66aed6c…`, canal `6e7ac741…` (classes 0–4).
4. Contrôle négatif — permutation des octets de val : CE 15,1339 vs 2,2843 bits/o (+12,85) → sensible ; injection d'une fenêtre exacte de 128 o : 1/9 trouvée avant retrait, 0/9 après ; seconde génération du sous-corpus : sha256 identique ; si l'injection n'était pas trouvée ou si la permutation ne faisait pas exploser la CE, le contrôle échouerait.
5. Ce qui pourrait le rendre faux — n-gramme d'octets ≠ modèle neural (écarts minimes, signes opposés, chunk 13 outlier +1,279) ; contrôle exact seulement ≥96 o, fragments courts et paraphrases non couverts ; sous-corpus dédupliqué sans lignes vides, donc différent structurellement du large ; 8 000 pas n'isolent pas 29 Mo × 10 époques.
6. Limites — aucun entraînement exécuté ; un seul seed/lr ; 128 fenêtres d'évaluation seulement ; `corpus_litt_propre/val.txt` et probes OOD non testés ; PPL ≠ lecture ; canal vérifié en longueur/classes mais split source non régénéré.
7. Prochaine action — lancer la commande GPU pré-enregistrée (142 M q28, 8 000 pas, graine 1, `work/n2-large-diagnostic/run-3mo`), comparer val/test/courbe à la référence 2,6835/2,7368 et au large 3,0255/3,0011, appliquer les règles pré-enregistrées et voir si test ≤ val se reproduit.
8. Diff d'état — « N2 large diagnostic : split val/test 0 contamination ≥96 o mais 172 shingles 64 o val↔test ; métriques hors modèle mixtes, test≤val non expliqué ; sous-corpu
… [231 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/n2-large-diagnostic/preregistrement.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n2_large_diagnostic.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n2_large_diagnostic.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n2-large-diagnostic.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List data dirs and tools
- **T1** List work, n2 reports
- **T1** Read first 60 lines of N2 report
- **T1** Inspect tools structure and tests dir
- **T1** Read report tail and canal_structure.py
- **T1** Read verifie_contamination.py head
- **T1** Locate large corpus builder and inspect samples
- **T1** Grep structure of corpus_propre_large.py
- **T1** Read corpus large report head
- **T1** Sizes, hashes, newline counts of corpora
- **T1** Read corpus_propre.py header
- **T1** Inspect corpus JSON metadata
- **T1** Inspect existing test and porte-n2 command
- **T1** Dump corpus-propre.json fields
- **T1** Inspect nuit-1218 prereg and run files
- **T1** Inspect eval_longueurs window sampling
- **T1** Read training command and eval sampling code
- **T1** Read evalue_canal.py head
- **T1** Grep split logic in corpus_propre.py
- **T1** Read corpus_propre split section
- **T1** Verify domain segment boundaries in large train
- **T1** Check val/test endpoints and shingle overlap
- **T1** Read departs_vdc implementation
- **T1** Compute char/byte distributions of splits
- **T1** Byte/char distributions per split
- **T1** Read Van der Corput sampling helper
- **T1** Analyze lines and duplicates by domain in large train
- **T1** Read large report tail and JSON details
- **T1** Read rest of verifie_contamination.py
- **T1** Check environment and existing n2 tests
- **T1** Prototype byte n-gram cross-entropy val vs test
- **T1** Compute exact eval window offsets and chunk coverage
- **T1** Paired eval-window and chunk model-free comparison
- **T1** Inspect outlier eval windows and chunk content
- **T1** Exhaustive shingle overlap and line duplicate checks
- **T1** Run existing contamination tool on val/test/train pairs
- **T1** Check tools package init and sys.path usage
- **T1** Compile and run new tests
- **T1** Run full diagnostic tool and generate corpus
- **T1** Summarize JSON audit/subcorpus and check files
- … et 2 autres

## 4. Mesures et résultats marquants

- **T1** `> **Dispositif** : 142 M q28, RoPE 512, 8 000 pas, lr 1e-4, graine 1, init q28, sur `data/corpus_propre_large/train.txt` (29,06 Mo, 297 715 passages, canal, contamination 0 val/test) ; évaluation sur `
- **T1** `La question était : le levier « corpus propre plus large » (29,06 Mo, 8,95×) abaisse-t-il la porte N2 à budget`
- **T1** `de 8 000 pas égal ? La réponse mesurée est **non** : la val passe de 2,6835 à **3,0255** (+0,3420, soit +12,7 %)`
- **T1** `| grandeur | référence (`data/corpus_propre`, 3,24 Mo) | large (`data/corpus_propre_large`, 29,06 Mo) | écart |`
- **T1** `| train (octets) | 3 244 858 | 29 057 860 | ×8,95 |`
- **T1** `| passages | 35 732 | 297 715 | ×8,33 |`
- **T1** `| époques vues (32,77 Mo / train) | ~10,1 | ~1,13 | — |`
- **T1** `mélange 11,2 % dépôt / 52,8 % littérature / 36,1 % wiki, contamination exacte 0 val/test).`
- **T1** `conformes dans `mesure-large.json`), mètre `work/n2ac/eval_longueurs.py --rope` (8 lots × 16 fenêtres,`
- **T1** `vérifier le split`) ; `test_superieur_val: false`. À nommer : soit bruit d'échantillonnage (8 lots × 16 fenêtres),`
- **T1** `2. **Confusion volume / domaines** : le mélange déplace le domaine (52,8 % littérature, 36,1 % wiki,`
- **T1** `11,2 % dépôt) alors que val/test restent `data/corpus_propre` ; un effet de décalage de domaine`
- **T1** `1. **les doublons de tronçons entre splits** : chaque ligne des fichiers (tronçon de 8 Ko écrit`
- **T1** `(`corpus_wikipedia_texte.py`), l'unité est la **fenêtre** de 8 Ko coupée au mot`
- **T1** `ce dernier, l'unité de comparaison est la **fenêtre** de 8 Ko coupée au mot, pas la ligne —`
- **T1** `sinon les titres de sections répétés (« Biographie », etc.) font un faux taux de 5 %.`
- **T1** `5:propre plus large que `data/corpus_propre/train.txt` (3,24 Mo). Les sources propres locales`
- **T1** `# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test`
- **T1** `> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes non`
- **T1** `> **Dispositif** : `tools/corpus_propre_large.py` assemble 3 sources en flux (11,2 % dépôt, 52,8 % littérature propre, 36,1 % wiki FR échantillonné 10 Mio en 5 blocs) et retire toute ligne touchée par`
- **T1** `> **Ce qui pourrait le rendre faux** : contrôle exact seulement (paraphrase, fragment < 128 o hors ligne retirée) ; wiki échantillonné en 5 blocs de 2 Mio sur 186 Mo ; le probe brut `corpus_fr_littera`
- **T1** `corpus propre plus large que les 3,24 Mo de `data/corpus_propre/train.txt`. Aucun fichier existant n'a été`
- **T1** `2. **Échantillon wiki borné** : 10 Mio sur 186 Mo (5,6 %), en 5 blocs contigus répartis ; ces blocs`
- **T1** `POURQUOI. N2.d a mesuré que **32,8 %** des fenêtres du protocole de validation`
- **T1** `recopient (127 blocs contigus, jusqu'à 1,8 Ko). Toute PPL mesurée sur ce jeu est donc`
- **T1** `# Pré-enregistrement — N2 142 M sur le corpus propre élargi (29,06 Mo)`
- **T1** `Référence : 142 M q28, 8 000 pas sur `data/corpus_propre` 3,24 Mo (10 époques ≈ 33 Mo vus) :`
- **T1** `- **Limites** : 8 000 pas sur 29 Mo ≈ 1,1 époque (moins d'époques que la référence), un seul`
- **T1** `5:dans des chunks de 8192 octets, 8 lots × 16 fenêtres. On peut demander n'importe quelle`
- **T1** `4:POURQUOI. N2.d a mesuré que **32,8 %** des fenêtres du protocole de validation`
- **T1** `3. **Mélange de domaines** : 52,8 % littérature, 36,1 % wiki, 11,2 % dépôt. Un gain de PPL sur`
- **T1** `help="0 = lignes ; 8192 = fenêtres de 8 Ko (texte intégral)")`
- **T1** `val  b'\xe2\x88\x9260,9 %), les\n16: En une ligne : la trace DRVF v1 co\xc3\xbbte 6'`
- **T1** `aléatoire de 10 %, la cible 25 %.`
- **T1** `e dessin B paie : un modèle entraîné pour survivre à ~10 % de`
- **T1** `densité (E1 mesure le prix d'un connectome aléatoire à 12,9 % : +18,4 % de perplexité) — et`
- **T1** `même alors, le gain de temps du noyau creux sur ce modèle serait de ~7 %, pour un coût de`
- **T1** `qualité de 18 %. Le compte en paires, lui,`
- **T1** `6: > identique (perplexité 19,3885 dans les deux cas), et la relecture par`
- **T1** `.........                                                                [100%]`
- **T1** `sous {'chemin': '/home/stephane/Data13TB/stephane/GitHub/Qtrinet/data/corpus_propre_large_3mo/train.txt', 'octets': 3244855, 'sha256': 'd66aed6cf460cfc0c8adf1e4a9f7299497d115c9b5885da958ee69b3c85337e9`
- **T1** `json strict ok, keys ['schema', 'preregistrement', 'audit_split', 'sous_corpus_3mo', 'comparaison', 'fichiers_produits']`
- **T1** `d66aed6cf460cfc0c8adf1e4a9f7299497d115c9b5885da958ee69b3c85337e9  data/corpus_propre_large_3mo/train.txt`
- **T1** `6e7ac741e4979c380d864470ff98ad4b27ce249242e5cf12e76e9b53c8b6ebcb  data/corpus_propre_large_3mo/train.canal`
- **T1** `# N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo`
- **T1** `> **Ligne de roadmap** : N2 · **Date** : 2026-12-19 · **Verdict** : split exactement propre ≥ 96 o mais non « zéro » pour les fragments < 96 o (172 shingles de 64 o val↔test, 13/1 617 + 6/1 641 lignes`
- **T1** `> **Dispositif** : audit CPU hors modèle du split `data/corpus_propre` (outil existant + shingles exhaustifs toutes positions k=16..128 + lignes exactes + plus longue sous-chaîne commune + positions V`
- **T1** `> **Ce qui pourrait le rendre faux** : le n-gramme d'octets n'est pas le modèle neural (contexte court, pas de sémantique) et ses écarts val/test sont minuscules et de signes opposés (fichier −0,0042 `
- **T1** `> **Prochaine action** : lancer la commande GPU pré-enregistrée sur `data/corpus_propre_large_3mo/` (8 000 pas, 142 M q28, graine 1), comparer val/test/courbe à la référence 2,6835/2,7368 et au large `
- **T1** `data/corpus_propre_large_3mo/train.txt True 3244855`
- **T1** `data/corpus_propre_large_3mo/train.canal True 3244855`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 4, in <module> UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 1179648: invalid start byte [exit code: 1]

