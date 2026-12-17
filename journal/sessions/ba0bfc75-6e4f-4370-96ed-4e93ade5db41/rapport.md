# Session ba0bfc75 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `ba0bfc75-6e4f-4370-96ed-4e93ade5db41` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:59 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 34 |
| Appels d'outils | 64 |
| Fichiers touchés | 2 |
| Commandes | 56 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~40 min : préparer deux paquets concrets pour les décisions humaines — (1) l'inventaire des signatures V14 côté Panini (26 signatures et 21 langues pour L) et (2) la liste des pages/scans à vérité humaine pour R4.4.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cou … [3001 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [3281 caractères tronqués]

*64 appels d'outils.* Actions notables :

- bash — List workspace, reports, and Panini directories
- bash — List R4.4 reports, work, and data directories
- read
- bash — List Panini docs and research directories
- bash — Summarize keys of r44 JSON files
- bash — Dump real-scan R4.4 JSON files
- bash — List Panini research dirs and search V14 references
- bash — Find Panini files mentioning V14 or signatures/languages
- bash — Find Panini/protocol reports and references in Qtrinet
- bash — Inspect Panini author profiles and V14/signature/lexicon files
- bash — Read B1 protocol, Panini manifest, two-face genealogy reports
- bash — Inspect key protocol/manifest/genealogy JSON structures
- bash — Inspect Panini V14 data files metadata and coverage
- bash — Locate R4.4 real scan files and relevant tools
- … et 47 autres

**Synthèse produite :**

⏵ Livraison finale des deux paquets de décision et synthèse

\## Fichiers livrés

| fichier | SHA-256 |
|---|---|
| `reports/inventaire-panini-v14.md` | `da1118ca1399ad7b44a0f9d6780069b270e0a4116e512a110ece66a63ea896da` |
| `reports/inventaire-panini-v14.json` | `4a45dcc1aadd22982051bcc94abe66e0006cee1a374341ce6314779821ac9d78` |
| `reports/paquet-r44-verite-humaine.md` | `8b32e284c4950c1ea78d094f7bdc0ae915da7f4ff350e848c43fbbfb0b146c52` |
| `reports/paquet-r44-verite-humaine.csv` | `da781692ed25cefc2f9e2b2392daa5495f5f151a8e69158f7959c6f8d1aad79f` |
| `reports/paquet-r44-verite-humaine.json` | `9225f6005ebb6bdfe6f0f87eaa7660cda56c3dfab83ca25401f4a9a32d9d8734` |
| `work/decisions-2026-12-17/README.md` | `2c8ab1f63f96837c8481a6ba292b6798ec60542f592d90c4a85a6c77307eb17a` |
| `work/decisions-2026-12-17/annotations/GABARIT_page.txt` | `78a604f07890c26069856eeede5acdf55325b253ea1b34e36af139558dcf4b23` |
| `work/decisions-2026-12-17/annotations/GABARIT_questions.tsv` | `d7a4e7796c4f3dda5bf4cb43dad28da10488f7af742aaba09c1e7e7c4e81cada` |

Récapitulatif dans `work/decisions-2026-12-17/CHECKSUMS.sha256`. Aucun fichier interdit modifié ; Panini est resté en lecture seule (SHA-256 de `git status` identique avant/après).

\## 1. Panini V14 — 26 signatures et 21 langues

- **26 signatures** : sources **26/26** présentes avec SHA-256 conforme ; **0/26** avec l’instrument B1 `analytic_sigs_v1.json` / `sign_analytic`. Cependant **26/26** ont une signature dans d’autres artefacts Panini : **23/26** dans `signed_corpus_v271_merged.json` (`lexicon_version=v14`, 2026-05-07) et **3/26** dans `nipada_v334_graph_v35.json` — instruments non interchangeables (cosinus `0,290–0,837` sur 30 œuvres communes avec `analytic_sigs_v1`). Doublons : 5 groupes, `daodejing`/`zhuangzi` dérivables de `qiwulun` ; 3 textes < 300 mots ; calibration W4 **42/44** (`bengio_2003`, `mengzi`). La liste canonique des 26 n’est pas dans Panini (elle vit dans `reports/panini-manifeste.json`).
- **21 langues** : liste canonique absente de Panini (elle vit dans `reports/corpus-commun.json`). Texte UDHR **21/21** dans `udhr_corpus.json` ; famille Panini **15/21** ; `LANG_TREE` **5/21** ; **signature V14 de langue : 0/21**. Artefacts partiels : `udhr_decomposed_v14` 3/21 (couverture de mots seulement), `udhr_convergence_v14` 1/21 (sigs par mot), lexique canonique **1 langue `en`** (203 632 mots), lexique réduit `en/fr/de` 2/21, `multilingual_lexicon.py` 7 langues intégrées, graphe `ontowave_graph_udhr_v14.json` s
… [1490 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/paquet-r44-verite-humaine.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/inventaire-panini-v14.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** List workspace, reports, and Panini directories
- **T1** List R4.4 reports, work, and data directories
- **T1** List Panini docs and research directories
- **T1** Summarize keys of r44 JSON files
- **T1** Dump real-scan R4.4 JSON files
- **T1** List Panini research dirs and search V14 references
- **T1** Find Panini files mentioning V14 or signatures/languages
- **T1** Find Panini/protocol reports and references in Qtrinet
- **T1** Inspect Panini author profiles and V14/signature/lexicon files
- **T1** Read B1 protocol, Panini manifest, two-face genealogy reports
- **T1** Inspect key protocol/manifest/genealogy JSON structures
- **T1** Inspect Panini V14 data files metadata and coverage
- **T1** Locate R4.4 real scan files and relevant tools
- **T1** Read real-scan measurement tool
- **T1** Check Panini recent commits, journals, and modified files
- **T1** List work/r44/reel real scan files and manifests
- **T1** Inspect Panini V14 artifacts, counts, and UDHR V14 coverage
- **T1** Inspect Panini docs and canonical V14 atoms/language registry
- **T1** Inspect real-scan JSON history and references to PDFs
- **T1** Inspect Panini author profiles and candidate language/V14 files
- **T1** Search Panini docs and research for V14 signature/language references
- **T1** Analyze Panini author V14 profiles and virtual authors
- **T1** List Panini signature files and analytic extraction scripts
- **T1** Sample schemas of Panini signature/corpus artifacts
- **T1** Extract exact list of 26 texts and 21 corpus languages
- **T1** Read Panini 26-signature command script
- **T1** Inspect multilingual signed corpus structure and language coverage
- **T1** Count V14 signatures and language distribution in Panini graphs
- **T1** Summarize all Panini signed_corpus files and languages
- **T1** Check availability and status of the 26 manifest sources
- **T1** Inspect Panini multilingual gap analysis and corpus coverage
- **T1** Search for 26 texts and 21-language references across Panini
- **T1** Inspect v271/v270 merged corpora and 26-text signature presence
- **T1** Compare v271 signatures to analytic_sigs and graph v35 instruments
- **T1** Inspect UDHR corpus language indexing and 21-language matching
- **T1** Match 21 Drave UDHR languages against Panini UDHR corpus
- **T1** Inspect V14 analytics projection, lexicon files, and multilingual signing
- **T1** Verify 30 R4.4 pages, PDFs, images, and R0.3 question files
- **T1** Inspect Panini multilingual V14 lexicons and UDHR lexicon expansion scripts
- **T1** Trace how multilingual V14 signatures were generated and what lexicons exist
- … et 16 autres

## 4. Mesures et résultats marquants

- **T1** `docs/pilotage/semaine-autonome.md:74:| 2 | **atomes V14 ↔ niveaux** (44 œuvres × 14 flottants, JSON pur) | table + 20 exemples mesurés | permuter les colonnes doit tuer le prédictif | signature lexica`
- **T1** `docs/pilotage/roadmap.md:54:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (`
- **T1** `docs/pilotage/roadmap.md:57:| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écr`
- **T1** `docs/pilotage/roadmap.md:206:| **N6** | **les trois mondes** : le corps RSN à deux identités, les ports `v14`/`niveaux`/`langue`, le bloc `preuve`, le banc à trois colonnes ([théorie](../theorie/trois`
- **T1** `docs/pilotage/roadmap.md:259:| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % `
- **T1** `docs/pilotage/natif-plan.md:19:| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 `
- **T1** `docs/implantation/strategies-fpga.md:649:`safe_idle` évite le blocage du POST, et les noyaux **K1** (distance L2 V14, 14 DSP, 2 cycles) et`
- **T1** `reports/rapport-inventaire-panini.md:393:| Lexiques V14 | `data/v14_lexicon_enriched.json` (3,9 Mo) | `{lang: {ATOME: [mots]}}` | aucune | haute (qualité à vérifier) |`
- **T1** `reports/rapport-inventaire-panini.md:407:2. **Signatures 14 atomes** : **44 œuvres** × 14 flottants (somme 1), en JSON pur. Livrable : table`
- **T1** `reports/rapport-inventaire-panini.md:437:V14 ; Drave apporte 456 langues × 30 articles et Glottolog.`
- **T1** `reports/r03-banc-modele.json:2017:    "reponse": "Le document associe la valeur \"manifeste\" à \"entrée\" à 100% du budget."`
- **T1** `reports/rapport-corpus-gele.md:4:> des bancs est gelé et vérifié** — 30 documents, 1,4 Mo, manifeste sha256, **0 problème** ;`
- **T1** `| loi H0 de Panini (`d_lex ~ d_topo^0,67`) | **R² = 0,909139** (655 lignes) / **0,906307** (488) | la loi se reproduit |`
- **T1** `| retrieval même tradition (44 signatures) | **61,4 %** contre un nul de **50,0 %** (p = 0,0492, Holm 0,128) | marginal |`
- **T1** `| retrieval époque (≤ 50 ans) | **56,8 %** contre **53,8 %** (p = 0,373) | non significatif |`
- **T1** `| prédiction d'année intra-tradition | **R² = 0,042** (p = 0,0086, Holm 0,034) | seule trace qui survit |`
- **T1** `| **famille, brut** | **13/15** (86,7 %) | `kin`, `ibo` : Panini dit « Niger-Congo », Glottolog « Atlantic-Congo » — nomenclature, pas désaccord substantiel |`
- **T1** `| **famille, apparié** | **15/15** (100 %) | en traitant Niger-Congo comme la famille large d'Atlantic-Congo |`
- **T1** `| **branche, nœud exact** | **14/15** (93,3 %) | `mya` : « Tibeto-Burman » n'a pas de nœud exact dans le chemin Glottolog (`tibe1272` absent) ; `burm1265` est le descendant le plus proche |`
- **T1** `| **branche, nœud proche** | **15/15** (100 %) | avec l'allowance ci-dessus |`
- **T1** `(p = 2,8 × 10⁻¹⁴), **Pearson r = 0,918** (p = 3,3 × 10⁻⁴³). Sur les **10 paires** des 5 langues de`
- **T1** ``LANG_TREE`, P1 et P2 donnent des **valeurs identiques** (6 × 0,40, 4 × 0,75). L'accord est donc excellent`
- **T1** `| même famille + même script | **8** | **0,3853** | 0,2004 | **7/8** (87,5 %) | 0,4216 |`
- **T1** `| famille différente + même script | **48** | **0,1691** | 0,1483 | 37/48 (77,1 %) | 0,1827 |`
- **T1** `(77,1 %) pour les paires de familles différentes ; la moyenne au-dessus du hasard est 0,422 contre 0,183.`
- **T1** `| script + P1 | 210 | 0,1821 | +0,0698 | −0,1961 | 1,4 × 10⁻⁴ |`
- **T1** `| script + P2 | 210 | 0,1980 | +0,0652 | −0,1184 | 1,7 × 10⁻⁵ |`
- **T1** `| script + G | 210 | 0,1638 | +0,0651 | −0,1161 | 1,7 × 10⁻³ |`
- **T1** `| script + P1 | 105 | 0,2310 | +0,1137 | −0,1948 | 5,9 × 10⁻³ |`
- **T1** `| **script + P2** | 105 | **0,2564** | +0,1020 | **−0,2120** | **9,2 × 10⁻⁴** |`
- **T1** `| **script + G** | 105 | **0,2297** | +0,1005 | **−0,2259** | **6,5 × 10⁻³** |`
- **T1** `R² 0,256 (P2) contre 0,230 (G), et les intervalles du leave-one-language-out se recouvrent (P2 : R²`
- **T1** `distribution nulle (p = 0,006 ; nul moyen −0,003 ; IC 2,5–97,5 % [−0,147 ; +0,087]).`
- **T1** `| 1 | 6,967 | 49,76 % | 49,76 % |`
- **T1** `| 2 | 2,845 | 20,32 % | 70,08 % |`
- **T1** `| 3 | 1,491 | 10,65 % | **80,73 %** |`
- **T1** `| 4 | 1,260 | 9,00 % | 89,73 % |`
- **T1** `| 5 | 0,528 | 3,77 % | 93,51 % |`
- **T1** `| 6 | 0,381 | 2,72 % | 96,23 % |`
- **T1** `> appariables (**95,4 %**). **20 écarts de surface** sont **exclus, pas corrigés**. Les **8 contrôles**`
- **T1** `| fichiers communs | **453** | **99,3 %** de Drave ; **85,2 %** de Panini | l'intersection des identifiants de fichier |`
- **T1** `| article 1 côté Drave | 440 | 96,5 % de Drave | 16 fichiers Drave n'ont pas d'article 1 |`
- **T1** `| appariables article 1 | **438** | 96,7 % de l'intersection | 15 communs sans article 1, 2 Drave hors Panini |`
- **T1** `| **paires exactes** | **418** | **95,4 %** des appariables ; **78,6 %** de Panini | le corpus disponible |`
- **T1** `| écarts de surface | 20 | 4,6 % des appariables | exclus, pas corrigés |`
- **T1** `| Indo-European | 120 | 28,7 % | 5 |`
- **T1** `| Atlantic-Congo | 81 | 19,4 % | 4 |`
- **T1** `| Austronesian | 37 | 8,9 % | 4 |`
- **T1** `| Sino-Tibetan | 17 | 4,1 % | 4 |`
- **T1** `| Turkic | 17 | 4,1 % | 0 (écarté : écritures déjà couvertes) |`
- **T1** `| Afro-Asiatic | 12 | 2,9 % | 4 |`
- **T1** `| 45 autres étiquettes | 134 | 32,1 % | 0 |`
- **T1** `| **total** | **418** | **100 %** | **21** |`
- **T1** `Les cinq familles retenues couvrent **267/418 = 63,9 %** du pool exact ; le turcique (**17**,`
- **T1** `4,1 %) et les **45 autres** étiquettes (**134**, 32,1 %, dont les 10 `(inconnue)`) ne sont pas`
- **T1** `retenues sont **sur-représentées** (19,0 % chacune contre 8,9 % pour l'austronésien, 4,1 % pour le`
- **T1** `sino-tibétain et 2,9 % pour l'afro-asiatique), l'**atlantic-congo** est à parité (19,0 % contre`
- **T1** `19,4 %) et l'**indo-européen** est **sous-représenté** (23,8 % contre 28,7 %). C'est un choix`
- **T1** `**Répartition** : 20 strates (5 × 4) + 1 pivot ; **10 écritures** — latin 11 textes, arabe 2,`
- **T1** `print(f"  page {page:3d} · WER {ligne['wer']:6.2%} (brut {ligne['wer_brut']:6.2%}) "`
- **T1** `f"· rappel {ligne['rappel']:6.2%} · conf {ligne['confiance']:5.1f} "`
- **T1** `+ (f" · colonnes {ligne['wer_colonnes']:6.2%} (inverse {ligne['wer_colonnes_inverse']:6.2%})"`
- **T1** `print(f"\n  {a['pages']} pages · WER {a['wer']:.2%} nettoyé · {a['wer_brut']:.2%} brut "`
- **T1** `f"· rappel multiensemble {a['rappel']:.2%} · confiance {a['confiance']:.1f} "`
- **T1** `183:  l'identique » redevient le « WER 0 % » de 2026 : un test d'intégrité qui valide le patch, pas la`
- **T1** `(mesuré sur la page entière : 13→42 %)`
- **T1** `- prochain : parité (pourquoi 48 % à 6,6 % de WER) ; exposants ; run complet dev+test`
- **T1** `- les appels de note sont lus `!`, `!!`, `!?` (petits mots, hauteur < 80 % de la ligne) ;`
- **T1** `- recadrage + ×4 + whitelist chiffres : `!!`→11, `!?`→12, `!l`→11 (conf ≥ 30 requise) ;`
- **T1** `- pages propres dev : exactitude OCR 83,3 → 90,0 %, préservation 83,3 → 90,0 % ;`
- **T1** `- RapidOCR (venv work/rapidocr) : propre 14,9 %, photocopie 23,8 %, photo 26,3 %, fax 66,7 %`
- **T1** `- seuil d'éclairage 1,5 → **1,25** : la page papier qui tombait à 62,8 % passe à **5,7 %** ;`
- **T1** `de 0,75° la détruit (62,8 → 84,8 %) ;`
- **T1** `- le plafond propre est 90 % : les 3 échecs sont un exposant fusionné ("10") et deux en-têtes`
- **T1** `- fax : psm 3 meilleur que 4/6/11 ; médian/ouverture/CC avant upscale = 95 % (destruction) ;`
- **T1** `reports/rapport-r44-scans.md:187:| *Voyage au centre de la terre* (`voyageaucentrede00vernuoft`) | 10 | **7,10 %** | **93,72 %** | 91,1 |`
- **T1** `reports/rapport-r44-scans.md:188:| *Vingt mille lieues sous les mers*, 1902 (`vingtmillelieu00vern`) | 10 | **36,26 %** | **88,38 %** | 89,2 |`
- **T1** `reports/rapport-r44-scans.md:189:| *Germinal*, 1900 (`germinal02zola`) | 10 | **8,73 %** | **91,89 %** | 90,9 |`
- **T1** `[still running after 60000ms; moved to background job bash-1590]`
- **T1** `benchmark -> str §85 UDHR 30 articles × 5 langues`
- **T1** `docs/journal-de-bord/2026-04-23.md:165:3. **H1 — Corpus plus large** : le test avec 21 langues × 16 concepts donne R²=0.575. Passer à 50 langues × 50 concepts pour avoir un résultat plus robuste. Envi`
- **T1** `docs/journal-de-bord/2026-04-26.md:72:**§136 : ✓ avec bémol honnête.** Recall=81% prouve que la signature V14`
- **T1** `docs/journal-de-bord/2026-04-26.md:308:- **§150** : Go/no-go avant Phase religieuse (§151+) — critère : signature V14 stable cross-lingual avec écart-type < 15% sur les 14 atomes.`
- **T1** `docs/journal-de-bord/2026-04-26.md:327:- **Echec prédictif §146** : sep_ratio = 0.89 (< 1) et acc LOOCV 14% < baseline 30%. **Falsification réelle** : la signature V14 **binaire** ne discrimine pas le`
- **T1** `docs/journal-de-bord/2026-04-26.md:576:- **Hypothèse principale falsifiée** : sur le corpus actuel (10 œuvres × 5 fragments = 50 fragments, 29 paires), AUCUNE signature V14 (lex, dense, mix, bigram) n`
- **T1** `p 30 mots= 482 wer=7.68% rappel=92.53% conf=89.9 colonnes_wer=0.9212 inv=0.9274`
- **T1** `p 50 mots= 383 wer=7.31% rappel=92.69% conf=92.4 colonnes_wer=0.8433 inv=0.8799`
- **T1** `p 70 mots= 550 wer=8.00% rappel=92.18% conf=90.6 colonnes_wer=0.9145 inv=0.9164`
- **T1** `p 90 mots= 463 wer=8.21% rappel=92.01% conf=91.1 colonnes_wer=0.8834 inv=0.9352`
- **T1** `p110 mots= 413 wer=7.99% rappel=92.74% conf=90.2 colonnes_wer=0.9419 inv=0.9201`
- **T1** `p130 mots= 465 wer=4.52% rappel=96.13% conf=92.0 colonnes_wer=0.8473 inv=0.8753`
- **T1** `p150 mots= 414 wer=7.25% rappel=94.20% conf=90.0 colonnes_wer=0.9034 inv=0.9034`
- **T1** `p170 mots= 471 wer=4.25% rappel=95.75% conf=91.6 colonnes_wer=0.8854 inv=0.9427`
- **T1** `p190 mots= 408 wer=9.31% rappel=94.61% conf=91.9 colonnes_wer=0.9142 inv=0.8897`
- **T1** `p210 mots= 445 wer=6.74% rappel=94.61% conf=91.1 colonnes_wer=0.9371 inv=0.9011`
- **T1** `p 40 mots= 303 wer=12.87% rappel=90.10% conf=91.1 colonnes_wer=0.9112 inv=0.9243`
- **T1** `p 60 mots= 246 wer=9.35% rappel=90.65% conf=90.7 colonnes_wer=0.9431 inv=0.8821`
- **T1** `p 80 mots= 278 wer=12.23% rappel=89.21% conf=92.2 colonnes_wer=0.9137 inv=0.9173`
- **T1** `p100 mots= 255 wer=9.80% rappel=90.98% conf=91.6 colonnes_wer=0.898 inv=0.902`
- **T1** `p120 mots= 279 wer=11.83% rappel=89.61% conf=92.3 colonnes_wer=0.9032 inv=0.9211`
- **T1** `p140 mots= 306 wer=14.05% rappel=89.87% conf=91.1 colonnes_wer=0.8795 inv=0.9446`
- **T1** `p160 mots= 267 wer=30.34% rappel=71.16% conf=80.9 colonnes_wer=0.8689 inv=0.8539`
- **T1** `p180 mots= 248 wer=93.15% rappel=88.71% conf=86.1 colonnes_wer=0.1532 inv=0.9798`
- **T1** `p200 mots= 254 wer=92.52% rappel=94.49% conf=87.5 colonnes_wer=0.0709 inv=0.9606`
- **T1** `p210 mots= 250 wer=92.00% rappel=89.20% conf=87.7 colonnes_wer=0.128 inv=0.992`
- **T1** `p 40 mots= 317 wer=6.31% rappel=93.69% conf=92.1 colonnes_wer=0.918 inv=0.9022`
- **T1** `p 60 mots= 324 wer=9.57% rappel=90.74% conf=90.2 colonnes_wer=0.88 inv=0.8892`
- **T1** `p 80 mots= 218 wer=4.13% rappel=95.87% conf=91.8 colonnes_wer=0.8807 inv=0.8991`
- **T1** `p100 mots= 325 wer=6.46% rappel=93.85% conf=89.9 colonnes_wer=0.9108 inv=0.9354`
- **T1** `p120 mots= 343 wer=10.50% rappel=90.38% conf=91.8 colonnes_wer=0.9271 inv=0.9359`
- **T1** `p140 mots= 210 wer=8.57% rappel=92.86% conf=92.0 colonnes_wer=0.8905 inv=0.8952`
- **T1** `p160 mots= 332 wer=5.42% rappel=94.58% conf=91.9 colonnes_wer=0.8765 inv=0.9307`
- **T1** `p180 mots= 333 wer=14.11% rappel=88.89% conf=88.5 colonnes_wer=0.9399 inv=0.9129`
- **T1** `p200 mots= 325 wer=8.31% rappel=91.69% conf=91.9 colonnes_wer=0.9108 inv=0.9262`
- **T1** `p220 mots= 344 wer=11.92% rappel=88.37% conf=90.1 colonnes_wer=0.9419 inv=0.9215`
- **T1** `research/docs/journal-de-bord/2026-04-23.md:165:3. **H1 — Corpus plus large** : le test avec 21 langues × 16 concepts donne R²=0.575. Passer à 50 langues × 50 concepts pour avoir un résultat plus robu`

## 5. Erreurs rencontrées

4 sorties en erreur ou divergentes. Les premières :

- **T1** : --- work/r44 d 2344 work/r44 d 854 work/r44/colonnes f 5803 work/r44/colonnes/colonnes-deux-p10.pdf f 5889 work/r44/colonnes/colonnes-deux-p1.pdf f 5804 work/r44/colonnes/colonnes-deux-p2.pdf f 5774 w
- **T1** : === r03-banc-durci-extractif.json questions type int   keys ['date', 'ligne', 'graine', 'critere', 'questions', 'types', 'agregats', 'details']  === r03-banc-durci-modele.json questions type int   key
- **T1** : v271 langs: Counter({'eng': 101, None: 39, 'grc': 3, 'fra': 3, 'en': 2, 'ara': 1}) v271 samples keys: ['local_id', 'graph_node_id', 'catalog', 'tradition_label', 'lang', 'n_chars', 'n_words', 'v14_sig
- **T1** : calibration keys: ['reference', 'mesure'] calibration summary: {'reference': {'2_esdras': {'ÊTRE': 0.07446500282604852, 'DIFFÉRENCE': 0.013816044014481109, 'RAPPORT': 0.10099345547363615, 'ORIENTATION

