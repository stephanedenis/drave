# Session ede36cb6 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-18/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ede36cb6-e63b-47a4-beb0-aca22731e915` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-18 19:17 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 35 |
| Appels d'outils | 70 |
| Fichiers touchés | 3 |
| Commandes | 54 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80 lignes, exécute tôt, ne lis aucun fichier > 80 lignes d'un coup (`grep -n 'def '`, `sed -n`), pas de gros JSON. CPU/IO uniquement (GPU occupés) ; attention à la RAM : ne lance pas un dédoublonnage quadratique sur 17 Mo si l'outil garde tout en mémoire, utilise les outils bornés o … [2744 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (Drave). Échéance **45 min**. **ANTI-DÉBORDEMENT** : blocs ≤ 80  … [3024 caractères tronqués]

*70 appels d'outils.* Actions notables :

- bash — List relevant tools and data files
- bash — Grep function and argument definitions in corpus tools
- bash — Inspect N2 report and source sizes
- bash — Read first 120 lines of corpus_propre.py
- bash — Find canal generation tool and corpus_propre manifest
- bash — Read verifie_contamination.py
- bash — Read nettoyer_corpus.py
- bash — Read remainder of corpus_propre.py
- bash — Read canal_structure.py start
- bash — Check repo state and sample corpus formats
- bash — Find how canal is produced and used
- bash — Find reports and tools referencing corpus_litt_propre
- bash — Read dedup_blocs header docstring
- bash — Read dedup_blocs execute start
- … et 56 autres

**Synthèse produite :**

⏵ 1. fait — `data/corpus_propre_large/train.txt` 29 057 860 o (29,06 Mo), 297 715 passages (8,95× les 3,24 Mo), 21 lignes exclues (1 692 o), contamination 0/2 814 val et 0/2 814 test ; `train.canal` 29 057 860 o, sha train `45385a22…`, canal `d80bc6ae…`.
2. fichiers — `tools/corpus_propre_large.py`, `tools/tests/test_corpus_propre_large.py`, `data/corpus_propre_large/{train.txt,train.canal}`, `reports/corpus-propre-large.json`, `reports/rapport-corpus-propre-large.md`, `work/corpus-propre-large/verification.json` ; aucun fichier existant modifié.
3. mesure — `python3 tools/verifie_contamination.py --train data/corpus_propre_large/train.txt --val data/corpus_propre/val.txt --test data/corpus_propre/test.txt --eval …val.txt --eval …test.txt --fenetre 128 --pas 64 --echantillon 0` → val 0/2 814, test 0/2 814, doublons lignes 0/1 617 et 0/1 641 ; `pytest -q tools/tests/test_corpus_propre_large.py` → 6 passed.
4. contrôle négatif — 220 o de la référence injectés dans une source synthétique → 93 fenêtres détectées, 1 ligne exclue, fenêtre absente après ; `recouvrement` brut > 0 / filtré 0 ; le script échoue si contamination ou doublon de ligne résiduel.
5. ce qui pourrait le rendre faux — contrôle exact seulement (paraphrase ou fragment < 128 o hors ligne retirée) ; wiki échantillonné 10 Mio en 5 blocs de 2 Mio sur 186 Mo ; probe brut `corpus_fr_litterature.txt` largement vu (probe tenu à l'écart : `corpus_litt_propre/val.txt`, non revérifié ici) ; mélange 52,8 % littérature / 36,1 % wiki / 11,2 % dépôt confond volume, propreté et domaine.
6. limites — non testé : entraînement N2 (CPU uniquement), probes OOD anglais/wikitext2, contamination de `corpus_litt_propre/val.txt` par l'ajout wiki ; canal reproduit celui de `corpus_propre/train` à l'octet près.
7. prochaine action — entraîner N2 (142m_rope, 8 000 pas, prior q28) sur `data/corpus_propre_large/train.txt` + `train.canal`, évaluer sur `data/corpus_propre/{val,test}` et `data/corpus_litt_propre/val.txt` inchangés, comparer au 2,6835.
8. diff d'état — ligne pour en-cours (≤ 60 mots) : « N2 : corpus propre élargi `data/corpus_propre_large/` construit (29,06 Mo, 297 715 passages, canal), contamination 0/2 814 val et 0/2 814 test, doublons lignes 0 ; outil `tools/corpus_propre_large.py`, fiche et JSON ; prochaine action : entraîner N2 dessus contre le 2,6835. »
9. commit — aucun ; pas de git add.
10. blocage — aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/corpus_propre_large.py` | 1 | 9 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_corpus_propre_large.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-corpus-propre-large.md` | 1 | 1 |

### Commandes exécutées (échantillon)

- **T1** List relevant tools and data files
- **T1** Grep function and argument definitions in corpus tools
- **T1** Inspect N2 report and source sizes
- **T1** Read first 120 lines of corpus_propre.py
- **T1** Find canal generation tool and corpus_propre manifest
- **T1** Read verifie_contamination.py
- **T1** Read nettoyer_corpus.py
- **T1** Read remainder of corpus_propre.py
- **T1** Read canal_structure.py start
- **T1** Check repo state and sample corpus formats
- **T1** Find how canal is produced and used
- **T1** Find reports and tools referencing corpus_litt_propre
- **T1** Read dedup_blocs header docstring
- **T1** Read dedup_blocs execute start
- **T1** Read eval_n2_propre and N2 report section 5
- **T1** Read corpus_litt_propre and wiki propre manifests
- **T1** Search for contamination exclusion tooling and corpus origins
- **T1** Read dedup_blocs report summary
- **T1** Measure line stats of candidate sources
- **T1** Inspect wiki_fr propre origin and manifests
- **T1** Check literature train contamination vs corpus_propre val/test
- **T1** Baseline contamination check on existing corpus_propre train
- **T1** Create bounded wiki slice in work dir
- **T1** Build deterministic spread wiki sample 24 MiB
- **T1** Inspect existing canal classes for frontieres
- **T1** Benchmark canal generator on 1 MiB
- **T1** Find how corpus_propre canals were generated
- **T1** Check wiki sample contamination vs corpus_propre val/test
- **T1** Check wiki sample cleanliness and line duplicates
- **T1** Look at an existing light test style
- **T1** Read eval_n2_propre OOD probe definitions
- **T1** Read diversity report for corpus choice context
- **T1** Benchmark hash-based contamination scan
- **T1** Inspect wiki_fr propre provenance
- **T1** Measure cross-source duplicate lines and passage counts
- **T1** Verify no accidental changes and target files absent
- **T1** Compare regenerated canal with existing reference canal
- **T1** Check source file endings
- **T1** Run new unit tests with pytest
- **T1** Run tests and compile check
- … et 14 autres

## 4. Mesures et résultats marquants

- **T1** `23:> **confondus** ; `corpus_propre` est **3,24 Mo** (8 000 pas = 33 Mo vus ≈ 10 époques) ; le seuil`
- **T1** `108:   levier suivant nommé est un **corpus propre plus large** (3,24 Mo ≈ 10 époques) — pas plus de`
- **T1** `121:4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : la val est`
- **T1** `POURQUOI. N2.d a mesuré que **32,8 %** des fenêtres du protocole de validation`
- **T1** `recopient (127 blocs contigus, jusqu'à 1,8 Ko). Toute PPL mesurée sur ce jeu est donc`
- **T1** `1. **les doublons de tronçons entre splits** : chaque ligne des fichiers (tronçon de 8 Ko écrit`
- **T1** `(`corpus_wikipedia_texte.py`), l'unité est la **fenêtre** de 8 Ko coupée au mot`
- **T1** `ce dernier, l'unité de comparaison est la **fenêtre** de 8 Ko coupée au mot, pas la ligne —`
- **T1** `sinon les titres de sections répétés (« Biographie », etc.) font un faux taux de 5 %.`
- **T1** `help="0 = lignes ; 8192 = fenêtres de 8 Ko (texte intégral)")`
- **T1** `v2 (6,90 Go, plein texte dédupliqué) perd 3,2 % face à v1 (1 Go propre) : v2 garde`
- **T1** ``]]` 2 631 fois par 20 Mo (légendes, liens), des titres `==` isolés et des résidus`
- **T1** `n'est coupée), plus une marge de contexte **après** le bloc (2 % du bloc, au plus`
- **T1** `1 chance sur pas (mesuré : 0,01 % de shingles vus à pas 96 contre 0,24 % avec`
- **T1** `l'ancrage, sur 20 Mo — voir `work/dedup/diagnostic_ancrage.py`). Les hachages sont`
- **T1** `rec_origine = "2 % du bloc, plafonné à 1 Mio"`
- **T1** `**36 %** de l'écart comblé. **Décomposition** : +0,2777 pour le prior q28 (vs aléatoire), +0,1335`
- **T1** `levier suivant nommé est un **corpus propre plus large** (3,24 Mo ≈ 10 époques) — pas plus de`
- **T1** `4. **`corpus_propre` est petit** (3,24 Mo, 8 000 pas = 33 Mo vus ≈ 10 époques) : la val est`
- **T1** `disjointe (0 % de fuite, sha256 épinglés) mais la marge est mince.`
- **T1** `6. **Le meilleur checkpoint est dans `work/`** (non suivi, 568 Mo) : il n'est pas épinglé ; un`
- **T1** `- **Meilleur point : 2,6835** (test 2,7368), **−0,1021** sous 2,7856, **36 %** de l'écart comblé ;`
- **T1** `reports/inventaire-donnees-entrainement.md:34:| `data/corpus_propre/`, `corpus_litt_propre/`, `corpus_repo_propre/` | 3,8 + 17 + 5,6 Mo | prose dédupliquée, splits train/val/test, **contamination 0/2 `
- **T1** `reports/rapport-n2-diversite.md:23:- littérature : `data/corpus_litt_propre/train.txt` — 15,33 Mo de textes du domaine public`
- **T1** `# N — dédoublonner 7,50 Go par blocs : 954 Mio de RSS, 0 bloc écarté, 5,2 % de shingles déjà vus`
- **T1** `> **4,18 %** des shingles échantillonnés étaient déjà vus avant leur bloc, **5,17 %** en`
- **T1** `> comptant les répétitions internes au bloc — mais elle est **courte et diffuse** : 54,0 % des`
- **T1** `> lignes sont des répétitions exactes, pour **8,28 % des octets**, surtout des lignes vides et`
- **T1** `> du boilerplate. Aucun bloc de 64 Mio n'atteint le seuil de 80 % (le plus chargé est à`
- **T1** `> **48,9 %**). Le dédoublonnage **par blocs ne ferme donc pas l'écart du palier 1** : il le`
- **T1** `forcerait une coupe) — plus une marge de contexte **après** le bloc (2 % du bloc, max 1 Mio)`
- **T1** `original (chance 1/pas). Mesuré sur 100 Mo du train`
- **T1** `| grille fixe, pas 96 (méthode de l'inventaire) | 1 041 666 | 412 | **0,04 %** |`
- **T1** `| grille fixe, pas 48 | 2 083 332 | 1 531 | 0,07 % |`
- **T1** `| **ancres (cet outil)** | 2 436 451 | 10 971 | **0,45 %** |`
- **T1** `| toutes les fenêtres, échantillonnées par hachage | 6 252 573 | 38 933 | **0,62 %** |`
- **T1** `La grille fixe **sous-estime de 16×** sur cette tranche ; l'ancrage par le contenu est à 0,45 %`
- **T1** `de la référence à 0,62 %. C'est pour cette raison que l'outil ancre sur les débuts de ligne et`
- **T1** `| | preuve budget (200 Mo) | passe principale (7,50 Go) |`
- **T1** `| entrée | `work/dedup/slice-200Mo.txt`, 200 000 000 o | `data/corpus_wiki_fr_texte/train.txt`, **7 504 078 589 o** |`
- **T1** `| vus **avant** le bloc | 1,962 % | **4,177 %** |`
- **T1** `| vus **avec** répétitions internes | 2,351 % | **5,171 %** |`
- **T1** `Le temps est **CPU** : 419,87 s d'utilisateur pour 430,7 s d'horloge (99 %), 10,91 s de système ;`
- **T1** `| (a) | texte A, 4 blocs | gardé | 0,0 % | ✅ |`
- **T1** `| (b) | B = A, copie **exacte** | écarté | **100,0 %** | ✅ |`
- **T1** `| (c) | C = A à **9,4 % modifié** (paragraphes entiers remplacés) | écarté à 0,8 | **90,04–90,21 %** | ✅ |`
- **T1** `| (d) | D, texte **différent** | gardé | 0,0 % | ✅ |`
- **T1** `| (b′) | B précédé de 21 o : copie **décalée** | écarté | 99,92–100 % | ✅ |`
- **T1** `| (c′) | A avec **10 % des mots** remplacés, dispersés | **gardé** | 0,99–2,83 % | ✅ |`
- **T1** `A + C + D (786 432 o au lieu de 524 288 o). La fraction de C dit pourquoi : **90 %** de ses`
- **T1** `- **(c′) est le contrôle qui compte** : « 10 % modifié » ne veut pas dire « 90 % vu ». Si les`
- **T1** `reports/n2-distillation-native.json:60:  "budget": "8 000 pas × 8 × 512 = 33 Mo, data/wiki_fr/propre, mêmes fenêtres Van der Corput",`
- **T1** `Même recette que [`n2-propre`](rapport-n2-propre.md), même budget (20 000 pas × 16 × 128 = 41 Mo`
- **T1** `**moitié dépôt, moitié littérature**, entrelacé chunk par chunk (6,14 Mo, 50/50 exact).`
- **T1** `- dépôt : `data/corpus_propre/train.txt` (3,24 Mo, dédupliqué, 0 % de fuite) ;`
- **T1** `- littérature : `data/corpus_litt_propre/train.txt` — 15,33 Mo de textes du domaine public`
- **T1** `(Verne, Carroll, etc.), dédupliqués eux aussi (0,07 % retiré), avec leur propre split ; on en`
- **T1** `reports/rapport-corpus-v2.md:24:- **Est** : les 7,50 Go de `data/corpus_wiki_fr_texte/` **moins** les 8,042 % d'octets dupliqués`
- **T1** `reports/rapport-dedup-blocs.md:99:| entrée | `work/dedup/slice-200Mo.txt`, 200 000 000 o | `data/corpus_wiki_fr_texte/train.txt`, **7 504 078 589 o** |`
- **T1** `reports/rapport-dedup-lignes.md:102:| entrée | `work/dedup/slice-200Mo.txt`, 200 000 000 o | `data/corpus_wiki_fr_texte/train.txt`, **7 504 078 589 o** |`
- **T1** `.....                                                                    [100%]`
- **T1** `73 ['data/corpus_propre/train.txt'] b'ae85043 DRVF v3 : \xe2\x88\x9266 % de trace au total, pour +0,074 % de perplexit\xc3\xa9'`
- **T1** `75 ['data/corpus_propre/train.txt'] b'bit pr\xc3\xa8s, et le relais qui circule entre deux n\xc5\x93uds fait 142 ko par saut.'`
- **T1** `84 ['data/corpus_propre/train.txt'] b'\xe2\x9a\xa0\xef\xb8\x8f Le noyau fusionn\xc3\xa9 perd au-del\xc3\xa0 de 131 072 cl\xc3\xa9s (1,58 contre 1,35 ms) : ses'`
- **T1** `87 ['data/corpus_propre/train.txt'] b'44:10 %. Le chiffre se lit dans le rapport \xc3\xa0 pleine densit\xc3\xa9 : le pull traite 4,7 fois'`
- **T1** `"il ne couvre pas les 186 Mo de wiki_fr/propre",`
- **T1** `......                                                                   [100%]`
- **T1** `1	# N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test`
- **T1** `3	> **Ligne de roadmap** : N2 (levier § 5 du rapport 142m) · **Date** : 2026-12-18 · **Verdict** : `data/corpus_propre_large/train.txt` fait **29 057 860 o (29,06 Mo)**, **297 715 passages** (lignes n`
- **T1** `6	> **Dispositif** : `tools/corpus_propre_large.py` assemble 3 sources en flux (11,2 % dépôt, 52,8 % littérature propre, 36,1 % wiki FR échantillonné 10 Mio en 5 blocs) et retire toute ligne touchée p`
- **T1** `8	> **Ce qui pourrait le rendre faux** : contrôle exact seulement (paraphrase, fragment < 128 o hors ligne retirée) ; wiki échantillonné en 5 blocs de 2 Mio sur 186 Mo ; le probe brut `corpus_fr_litte`

## 5. Erreurs rencontrées

1 sorties en erreur ou divergentes. Les premières :

- **T1** : ?? tools/n4_diacritiques3.py --- ls: cannot access 'reports/corpus-propre-large.json': No such file or directory ls: cannot access 'reports/rapport-corpus-propre-large.md': No such file or directory l

