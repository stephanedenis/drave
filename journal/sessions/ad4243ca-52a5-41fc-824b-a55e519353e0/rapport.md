# Session ad4243ca — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ad4243ca-52a5-41fc-824b-a55e519353e0` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 23:43 |
| Durée | 0.0 h |
| Tours | 1 |
| Messages | 15 |
| Appels d'outils | 26 |
| Fichiers touchés | 0 |
| Commandes | 26 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU/IO uniquement (GPU occupés ; pas d'entraînement).  OBJECTIF (suite N2 large : `reports/rapport-n2-large.md` — 29,06 Mo, 8 000 pas ≈1,13 époque, val 3,0255/test 3,00 … [2708 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **40 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [2988 caractères tronqués]

*26 appels d'outils.* Actions notables :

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
- … et 12 autres

**Synthèse produite :**

⏵ Vérification UTF-8 et distributions des trois splits (octets)

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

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

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 4, in <module> UnicodeDecodeError: 'utf-8' codec can't decode byte 0x80 in position 1179648: invalid start byte [exit code: 1]

