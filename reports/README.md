# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`]). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko : la lire **par partie**,
> jamais en entier. Index exhaustif des fiches : [`INDEX.md`].

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — écho : r 0,891, 0,593, 0,125, 0,084 ; LoRA k=2 0,791 |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — mémoire : 0,725/0,156/0,075 à 0,5B (hasard 0,0625), tampon 0,392 ; 3B 0,977/0,281 |
| [`rapport-memoire-scala.md`](rapport-memoire-scala.md) | **N5-k-scala** — la taille n’achète pas la mémoire : 3B 0,317 vs 0,5B 0,618 à gain 1,0 ; gain calibré 0,663 |
| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — **7 dhātu** dans `z` (R² +0,239, p 0,001, L30) ; table 14→7 bat 400 hasards dès L12 ; 14 atomes partiels |
| [`rapport-chef-v14-3b.md`](rapport-chef-v14-3b.md) | **N6.3** — chef `v14` 7 dhātu : prédit la signature V14 depuis les états FR (**+0,390**, p 0,005) ; mélangé −0,116 |
| [`rapport-pont-dhatu-v14-fr.md`](rapport-pont-dhatu-v14-fr.md) | **N6.7 ** — pont sans décomposeur anglais : **0,4671** vs 0,1557 (p 0,0012) ; clés réparées 0,3539 |
| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — séparation des concurrents : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jetons** sans oracle (1,000 au 0,5B) vs **10,0 %** document entier |
| [`rapport-gpu-tandem.md`](rapport-gpu-tandem.md) | **N** — 2 GPU vs CPU |
| [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) | **N4** — 2,40 invérifiable |
| [`rapport-natif-numpy.md`](rapport-natif-numpy.md) | **N4** — inférence numpy |
| [`rapport-bilan-natif.md`](rapport-bilan-natif.md) | **Bilan** — le natif |
| [`fiche-modele-natif.md`](fiche-modele-natif.md) | **N4** — carte du modèle : identité, données, mesures, limites, usage |
| [`rapport-natif-exploitable.md`](rapport-natif-exploitable.md) | **N4** — le natif |
| [`rapport-banc-generation.md`](rapport-banc-generation.md) | **N4** — les mots, pas la phrase |
| [`rapport-bilan-jour-1115.md`](rapport-bilan-jour-1115.md) | **Bilan** — 15/11 |
| [`rapport-bilan-semaine.md`](rapport-bilan-semaine.md) | **Bilan** — semaine 07→15/11 : produit, Panini, coordination, harnais |
| [`rapport-bilan-nuit.md`](rapport-bilan-nuit.md) | **Bilan** — nuit 14→15/11 : tagger, base honnête, phase C/B |
| [`rapport-gold-reel-50.md`](rapport-gold-reel-50.md) | **R0.7** — gold réel : 452 phrases, 50 ratées, « 200+ » obsolète |
| [`rapport-gold-452.md`](rapport-gold-452.md) | **W1** — gold 452, split 402/H50, 10 candidats GP/SUB |
| [`rapport-tagger-h50.md`](rapport-tagger-h50.md) | **W2** — tagger : 402 **0,9643**, H50 **0,8607** ; fermé 402 −1,55 |
| [`rapport-tagger-defaut.md`](rapport-tagger-defaut.md) | **W3/R0.7** — défaut hors ligne code 0, `--tagger` code 4 sans clé ; 1 000 phrases ≈ 0,031 $ ; opt-in |
| [`rapport-tagger-lot.md`](rapport-tagger-lot.md) | **X3/R0.7** — lot : 1 000 items, 672 appels, 685,2 s, 0,0218 $ |
| [`rapport-protocole-date.md`](rapport-protocole-date.md) | **Panini** — protocole à date contrôlée : 60 paires, trois strates |
| [`rapport-panini-manifeste.md`](rapport-panini-manifeste.md) | **W4/Panini** — manifeste 26 signatures V14 : 27/60 paires, calibration 42/44 |
| [`rapport-cic-v2.md`](rapport-cic-v2.md) | **Panini** — CIC v2 : 42/42, types clos, sha256 sans hashlib |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) | **Natif × Panini-Nipada** — sac V14 0,000 vs `z` 0,94–1,05 ; DTP codec de positions ; 0 vs 34,3 M paramètres |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) | **N6.1** — corps RSN deux identités : sac **8/8**, ordre **8/8**, annotation 8/8 ; l’`inconnu` prédit le WER (ρ **1,0**) |
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | **N6.2** — sonde des atomes **négative** (p 0,067/0,334) : `z` ne décode pas les atomes ; cible V14 française requise |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — format RSN v0 : 12/12 refus, 8/8 documents, encodeur 0,036 ms |
| [`rapport-flou-calibration.md`](rapport-flou-calibration.md) | **N6.2c** — degré = confiance de **présence** (τ_haut **0,01**, 0/2 922 > 0,02) ; absence non certifiable ; l'`inconnu` n'est pas la stabilité (ρ 0,19) |
| [`rapport-v14-francais.md`](rapport-v14-francais.md) | **N6.3a** — cible V14 **française** : 2 265 mots par projection, corr. 0,21, MRR 0,044 vs 0,029, p 0,013 ; ⧖ a appris le temps |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — lexique élargi : 22 999 mots, couverture 90,4 % (vs 57,4 %), corr. 0,346 (vs 0,209), MRR 2,3× hasard, p 0,010 ; ridge MRR 0,0288 (3×) ; noms dominent |
| [`rapport-chef-v14.md`](rapport-chef-v14.md) | **N6.3b** — chef `v14` négatif : `z→v14(EN)` MRR 0,0169 vs 0,0219 lexique et 0,0164 hasard, p 0,317 ; `z` est pauvre |
| [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md) | **N6.3b2** — lecture `mots` : 0,0190 sur un split, 0,0183 ± 0,0009 sur 5 folds (avantage sur `z` dans le bruit) ; lexique devant (0,0262 ± 0,0027) |
| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — banc trois colonnes : N 2,40 ; F τ 0,01/couv. 90,4 % ; M sac 8/8, preuve 42/42 |
| [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | **N6.6c** — porte RSN : refuse un document invalide (`RSN_HASH`, `RSN_LISIBLE`, code 3), rend l'identité d'un valide ; 4/4 |
| [`rapport-composition-sens.md`](rapport-composition-sens.md) | **N6.6e** — composition exécutée : texte → M (produit, hash) → F (degrés, statut Ł3, inconnu) → N (porte) ; 8/8 contrôles (mélange, corruption, non-sens) |
| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — lot aligné jeton : 61,9920 (Q8_0), 47,3769 (Q4_0), écart 0,00 % |
| [`rapport-livres-traductions-restantes.md`](rapport-livres-traductions-restantes.md) | **D** — 3/4 traductions DE vérifiées ; Dracula FR bloquée ; candidates sous `work/` |
| [`rapport-rsn-manifeste-rust.md`](rapport-rsn-manifeste-rust.md) | **N6.6f suite** — section `rsn` lue/validée Python et Rust ; parité octet pour octet (3 articles, 16/16), `porte-rsn` 11 cas, cargo 167 |
| [`rapport-rsn-blocs.md`](rapport-rsn-blocs.md) | **N6.6f** — moteur exécute identite/flou : document valide, trace déterministe, hash identique au codec (`4cfe5c19…`), 11/11 contrôles ; `RSN_BLOC`/`RSN_HASH` refusés (code 3), porte 8 cas |
| [`rapport-modele-natif-3-niveaux.md`](rapport-modele-natif-3-niveaux.md) | **N** — modèle natif à trois niveaux fonctionnel : N1 surface 12/12 + miroir 12/12 & 20/20 + questions 24/24 + réel neutre 61/64, N2 RSN 5/5 + noyau 18/18 + 36/36 falsificateurs, N3 pensée 29/29 dont 4 chaînes multi-sauts sans surface, permutation 3/29 ; 22/22 critères, porte 99 |
| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fuite langue 100 %, texte 64/64 |
| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit 99,4 % ; gabarit tenu 83,5 % ; bout en bout 400/400 ; hors gabarits 2/61 ; QA neural ~15 % vs N3 symbolique 100 % |
| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99,6 % ; gabarits 96,5/98,5 % avec mélange, oubli 10–13,5 % sans ; **critère 50 % / F1 0,5 non atteint, N1 classique reste défaut** |
| [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) | **N2** — porte propre au **142 M q28** : 2,6835 val (test 2,7368), reste 0,1835 ; contrôles 15/12 : aléatoire 2,9612, lr 2e-4 2,8170, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M palier 1 2,9303 |
| [`rapport-n4-10-split-regles.md`](rapport-n4-10-split-regles.md) | **N4.10** — split par règle : 2 règles vues → 20/20 et 98/98 exacts ; 2 règles tenues → 0/20 et 0/98 (zéro-shot) ; toutes règles 16/20, 19/20, 98/98 |
| [`rapport-n4-9-terminateur.md`](rapport-n4-9-terminateur.md) | **N4.9** — arrêt : terminateur `\n` → exact 35/40 au 142 M q28 (0/40 sans), 28/40 au 34 M, 40/40 vus ; règles inédites 0/20 ; échecs accentués |
| [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) | **N** — critère palier 1 v3 pré-enregistré : q28 PASSE 2/3 graines, 73 M/34 M refusés 0/3, contrôles refusés |
| [`rapport-n4-consignes-142m.md`](rapport-n4-consignes-142m.md) | **N4.9** — consignes courtes : 35/40 mots tenus au 142 M q28, 27–31/40 au 34 M (0/40 avant SFT ; N4.8 0/40), 0 overlap ; exact 0/40 (arrêt non appris) |
| [`rapport-palier1-critere.md`](rapport-palier1-critere.md) | **N** — critère palier 1 v2 : q28 142 M refusé d'une règle, 73 M de deux, 34 M de trois ; robustesse 3 graines : q28 2/3, 73 M 1/3 ; q28 V14 0,681, ciment 0,595 |
| [`rapport-v14-filtre.md`](rapport-v14-filtre.md) | **N6.3e2** — filtre de noms ne paie pas : 0,0243 vs 0,0262 (4/4 folds) ; longueur marginale (0,0275) ; noms 6/84 des top-6 |
| [`rapport-ridge-permutation.md`](rapport-ridge-permutation.md) | **N6.3e3** — contrôle ridge : MRR 0,0256 vs nul 0,0158 ± 0,0021 (hasard 0,0164), p 0,032 ; nul plat, appariement porte le signal |
| [`rapport-chef-v14-mlp.md`](rapport-chef-v14-mlp.md) | **N6.3b3** — MLP numpy ne paie pas (0,0193, corr −0,006) ; MLP torch (arrêt précoce + dropout) 0,0209, corr +0,088, au-dessus du ridge (0,0183) et du nul (0,0168) ; lexique devant (0,0262) |
| [`rapport-chef-v14-mots.md`](rapport-chef-v14-mots.md) | **N6.3b4** — lecture par token n'ajoute pas : somme 0,0384 (+0,078), attention 0,0375 (+0,068), sous le ridge (+0,111) ; nul 0,0285 invalide le MRR ; lexique devant (0,0451) |
| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | **N6.3a** — lexique consolidé : artefact 0,86 Mo refusable (float16, sha256, Ȳ), jeu 30 k caché, 5 folds (corr 0,342 ; ridge λ=1 MRR 0,0141 = 84× hasard), transfert Verne (0,220 vs 0,067 ; 68 %) ; fuite JSON corrigée |
| [`rapport-ridge-permutation-30k.md`](rapport-ridge-permutation-30k.md) | **N6.3e3** — contrôle ridge sur 30 k : 0,01486 vs nul 0,00136 ± 0,00016, p 0,032 ; observé 8,7× max du nul |
| [`rapport-parite-rust.md`](rapport-parite-rust.md) | **N6.6d** — codec Rust à parité 12/12 avec Python (11 codes, parseur JSON std, hash/produit identiques) ; restent intégration moteur et porte |
| [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) | **N6.4** — bloc `preuve` : 42/42, 36/36 altérées, rejeu 42/42, refus nommés, 4,27 ms/preuve |
| [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md) | **R4.4** — OCR de masse : 1 232/1 232 traités, 285 succès (23,1 %), 947 erreurs nommées (646 pages < 50 car., 210 sans pages, 91 minuscules), 285/285 RSN valides, 0 doublon, 4 h 37, couverture 0,4584 ; « 794 vrais scans » = surcompte |
| [`rapport-rag-local.md`](rapport-rag-local.md) | **R / Phase D** — RAG local : 5 questions → bibliothèque (BM25, 3 textes) → 3 B ; 2 réponses sourcées, 3 refus justes, 0 hallucination, 0,6–1,9 s ; sans passages 0/5 ; maillon faible : retrieval |
| [`rapport-banc-rag.md`](rapport-banc-rag.md) | **R / Phase D** — banc RAG à gold : 50 questions « qui a écrit X ? », 3 répétitions 0 °C, 3 B — retrieval@3 70 %, réponse@1 60 %, citation@1 58 %, fidélité@1 98 %, 199 ms ; 7 B top 3 66 %, citation 70 % ; fusion BM25+titre : retrieval 100 %, réponses 86 % |
| [`rapport-lexique-de.md`](rapport-lexique-de.md) | **N6.8** — lexique FR/DE : transfert bge-m3 bloqué (serveur instable), co-occurrence négative (MRR 0,1199 vs nul 0,1299, p 0,63) ; allemand non acquis |
| [`rapport-modele-local.md`](rapport-modele-local.md) | **B / Phase C** — modèle local 3–7 B : Qwen2.5-3B-Instruct 23/24 (95,8 %) et 10/10 au banc dur à 126 tok/s, 7B 23/24 et 10/10 à 71 tok/s, 0,5B 17/24 (5/10), 1,5B distill 10/24 (8/10) ; 3B recommandé |
| [`rapport-banc-semantique.md`](rapport-banc-semantique.md) | **N6.8** — banc sémantique : 14 atomes apparient les traductions des 31 articles DUDH (fra/eng) — cosinus centré MRR 0,3475, P@1 0,2581, p 0,0001 sans mots communs ; lexical 0,842 (cognates) → 0,235 |
| [`rapport-recherche-quotidien.md`](rapport-recherche-quotidien.md) | **R/D — Phase A** : bibliothèque interrogeable — 7 335 textes distincts / 16 563 fichiers (9 228 copies, hash), 299 329 termes, BM25 MRR@10 0,8917 · P@5 0,95 en 0,3 ms ; dédoublonnage 0,8267→0,8917 ; OCR 0/5→5/5 ; négatif 0 ; passage 0,93 s |
| [`rapport-pont-dhatu-v14.md`](rapport-pont-dhatu-v14.md) | **N6.7** — pont dhātu × V14 : table 14→7 tient mot par mot (Mandarin 0,447, p 0,0003 ; corpus_en 0,313, p 0,0127 ; wikitext2 0,522, p 0,0003 ; réunis 583, 0,403 vs 0,143, p 0,0008) ; mélange des atomes l'effondre (p 0,0001) ; UDHR 0/40, cosinus groupé p 0,064 |
| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |
| [`rapport-bilan-exploitable.md`](rapport-bilan-exploitable.md) | **T6/B13** — installable, quickstart 3/3, JSON v2 (2 139 objets, 8 rôles), 10 000 mots 4,01 s, CLI 20/20 ; trois limites |
| [`rapport-profils.md`](rapport-profils.md) | **U3/B13** — `drave profils` : 398 profils UDHR, 20/20, ambigu `und`, artefact 802 110 o |
| [`rapport-evaluer-strict.md`](rapport-evaluer-strict.md) | **V1** — `--strict` : cascade 0,8625/0,8891, plancher 0,70 |
| [`rapport-bilan-exploitable-2.md`](rapport-bilan-exploitable-2.md) | **V3** — 86/82/4 → 84/2 |
| [`rapport-coordination-n2-v2.md`](rapport-coordination-n2-v2.md) | **N2** — commande validée : `--rope --val` 2,7856, `--rope` seul 40,0658, témoin 3,09 |
| [`rapport-coordination-r.md`](rapport-coordination-r.md) | **R** — tagger POS 612 : 0,9475 (+8,49) |
| [`rapport-tagger-option.md`](rapport-tagger-option.md) | **R0.7 / 1A** — tagger POS en option : +8,57 sur 20 phrases, +9,5 sur 612, défaut hors ligne |
| [`rapport-coordination-s-v2.md`](rapport-coordination-s-v2.md) | **S** — la page `/` ne sert pas la v7 : 369 stockés, 0 `profondeur`, 41 verdicts à re-juger |
| [`rapport-atomes-prediction.md`](rapport-atomes-prediction.md) | **Panini B2** — les atomes ne prédisent pas POS/syntagmes/attachement sur 28 œuvres propres ; le style est prédit, la date l'absorbe |
| [`note-panini-334.md`](note-panini-334.md) | **Panini** — la note à envoyer : H0 reproduite, β époque non, collinéarité |
| [`rapport-exemples-tagger.md`](rapport-exemples-tagger.md) | **D1** — 3 exemples `--tagger` (coût affiché), 2 `--reel` (base honnête) |
| [`rapport-exemples-v2.md`](rapport-exemples-v2.md) | **V2/B13** — 5 exemples rejoués, rôles normalisés, 27/27 |
| [`rapport-native-ctx129.md`](rapport-native-ctx129.md) | **N2.33** — contexte 129 : PPL 2,6998, nouveau |
| [`rapport-native-prof20k-5.md`](rapport-native-prof20k-5.md) | **N2.19** — 30 000 pas : PPL 2,708 |
| [`rapport-native-prof20k-8.md`](rapport-native-prof20k-8.md) | **N2.25** — lr 1e-6 : PPL 2,758, arrêté |
| [`rapport-native-plafond.md`](rapport-native-plafond.md) | **N2 synthèse** — plafond 2,708, six essais, porte 2,5 |
| [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) | hub des 168 mesures de la couche commune (10 parties) |
| [`fiche-nuit-17-10.md`](fiche-nuit-17-10.md) | synthèse de la nuit du 17–18/10 (couche commune) |
| [`alignement-verne.md`](alignement-verne.md) | alignement phrase à phrase du *Tour du monde*, validé aux ancres |
| [`INDEX.md`](INDEX.md) | index exhaustif généré : une ligne par fiche |

## Fiches du 17/12

- **17/12** — `preuve` Python 42/42 et CIC Rust parité 42/42 : [`rapport-rsn-preuve.md`](rapport-rsn-preuve.md) · [`rapport-rsn-preuve-rust.md`](rapport-rsn-preuve-rust.md) ; N1 [`rapport-n1-neural-adapter.md`](rapport-n1-neural-adapter.md) (9/61) · [`rapport-n1-neural-decode.md`](rapport-n1-neural-decode.md)  · [`rapport-n1-surface-v2.md`](rapport-n1-surface-v2.md) (miroir 28/64) ; N4.9 [`rapport-n4-9-regles-analogues.md`](rapport-n4-9-regles-analogues.md)  ; palier 1 non validé [`palier1-critere-v4.md`](palier1-critere-v4.md) · [`rapport-palier1-critere-v4-confirmation.md`](rapport-palier1-critere-v4-confirmation.md) · [`rapport-porte-n2-repin.md`](rapport-porte-n2-repin.md) (2,6835) ; N6.7 [`rapport-n6-7-ocr-fr.md`](rapport-n6-7-ocr-fr.md) ; N2 [`rapport-n2-plongement.md`](rapport-n2-plongement.md) · [`rapport-n2-plongement-probe.md`](rapport-n2-plongement-probe.md) · [`rapport-corpus-propre-large.md`](rapport-corpus-propre-large.md)  · [`rapport-n2-large.md`](rapport-n2-large.md) (3,0255, nég.) · [`rapport-n2-large-diagnostic.md`](rapport-n2-large-diagnostic.md) (split/3mo) · [`rapport-n2-seeds-n5.md`](rapport-n2-seeds-n5.md)  · [`rapport-n2-3mo.md`](rapport-n2-3mo.md)  ; D [`rapport-integration-traductions-de.md`](rapport-integration-traductions-de.md) ; décisions [`dossier-decisions-2026-12-17.md`](dossier-decisions-2026-12-17.md) · [`inventaire-panini-v14.md`](inventaire-panini-v14.md) · [`paquet-r44-verite-humaine.md`](paquet-r44-verite-humaine.md) ; **naturel 10×** [`rapport-n1-neural-naturel-10x.md`](rapport-n1-neural-naturel-10x.md) (13/61, F1 0,474) · **synthèse** [`rapport-journee-17-12-autonomie.md`](rapport-journee-17-12-autonomie.md) → [`INDEX.md`](INDEX.md).

## Fiches du 18/12

- **18/12** — N4.11 [`rapport-n4-11-couverture-regles.md`](rapport-n4-11-couverture-regles.md)  ; N4.12 [`rapport-n4-12-robustesse.md`](rapport-n4-12-robustesse.md)  · [`rapport-n4-13-diacritiques.md`](rapport-n4-13-diacritiques.md)  · [`rapport-n4-14-seed2.md`](rapport-n4-14-seed2.md)  · [`rapport-n4-15-multiseed.md`](rapport-n4-15-multiseed.md)  · [`rapport-n4-16-diacritiques-ile.md`](rapport-n4-16-diacritiques-ile.md)  · [`rapport-n4-17-multiseed.md`](rapport-n4-17-multiseed.md)  · [`rapport-n4-18-variante-1354.md`](rapport-n4-18-variante-1354.md)  · [`rapport-n1-decodage-beam.md`](rapport-n1-decodage-beam.md)  · [`rapport-n1-40k-48k.md`](rapport-n1-40k-48k.md)  · [`rapport-n1-40k-seed2.md`](rapport-n1-40k-seed2.md) · [`rapport-n1-48k-seed2.md`](rapport-n1-48k-seed2.md) · [`rapport-n1-40k-seed3.md`](rapport-n1-40k-seed3.md) · [`rapport-n1-48k-seed3.md`](rapport-n1-48k-seed3.md)   ; N1 rôles [`rapport-n1-decodage-roles.md`](rapport-n1-decodage-roles.md)  · [`rapport-n1-decodage-souschaines.md`](rapport-n1-decodage-souschaines.md)  ; A6.2 [`rapport-a6.2-routage-appris.md`](rapport-a6.2-routage-appris.md)  ; A6.2 quant [`rapport-a6.2-flux-quant.md`](rapport-a6.2-flux-quant.md)  · [`rapport-a6.2-flux-int6.md`](rapport-a6.2-flux-int6.md)  · [`rapport-a6.2-int4-graine-reelle.md`](rapport-a6.2-int4-graine-reelle.md)  · [`rapport-a6.2-int4-robustesse.md`](rapport-a6.2-int4-robustesse.md)  · [`rapport-a6.2-int4-robustesse-en2.md`](rapport-a6.2-int4-robustesse-en2.md)  · [`rapport-a6.2-latence.md`](rapport-a6.2-latence.md)  · [`rapport-a6.2-int4-calibration.md`](rapport-a6.2-int4-calibration.md)  · [`rapport-a6.2-int4-alpha.md`](rapport-a6.2-int4-alpha.md)  ; v14 [`rapport-chef-v14-checkpoint.md`](rapport-chef-v14-checkpoint.md)  · [`rapport-adaptateur-v14-mots.md`](rapport-adaptateur-v14-mots.md)  · [`rapport-calibration-v14.md`](rapport-calibration-v14.md)  · [`rapport-proxy-v14-chef.md`](rapport-proxy-v14-chef.md)  ; OCR brut [`rapport-n6-7-ocr-brut.md`](rapport-n6-7-ocr-brut.md)  · [`rapport-n6-7-ocr-brut-campagne.md`](rapport-n6-7-ocr-brut-campagne.md)  · [`rapport-n6-7-pont-campagne-brut.md`](rapport-n6-7-pont-campagne-brut.md)  · [`rapport-n6-7-ocr-vide-diagnostic.md`](rapport-n6-7-ocr-vide-diagnostic.md) ; R21 [`rapport-r21-gist-appris-160.md`](rapport-r21-gist-appris-160.md)  · [`rapport-r21-gist-16sections.md`](rapport-r21-gist-16sections.md)  · [`rapport-r21-filtre-16sections.md`](rapport-r21-filtre-16sections.md) · [`rapport-r21-filtre-16sections-seed2.md`](rapport-r21-filtre-16sections-seed2.md)  · [`rapport-r21-filtre.md`](rapport-r21-filtre.md)  · [`rapport-r21-entites-bruitees.md`](rapport-r21-entites-bruitees.md)  ; R31 [`rapport-r31-jeux.md`](rapport-r31-jeux.md) [`rapport-r31-jeux-bornes.md`](rapport-r31-jeux-bornes.md) · [`rapport-r31-baseline.md`](rapport-r31-baseline.md)  · [`rapport-r31-jeux-difficiles.md`](rapport-r31-jeux-difficiles.md)  · [`rapport-r31-jeux-courts.md`](rapport-r31-jeux-courts.md)  · [`rapport-r31-sft.md`](rapport-r31-sft.md)  · [`rapport-r31-sft-court.md`](rapport-r31-sft-court.md) · [`rapport-r31-sft-court-seed2.md`](rapport-r31-sft-court-seed2.md)  · [`rapport-r21-table-entites.md`](rapport-r21-table-entites.md) · [`rapport-r21-table-entites-seed2.md`](rapport-r21-table-entites-seed2.md)  · [`rapport-r21-concurrents.md`](rapport-r21-concurrents.md)  · [`rapport-r21-gist-appris.md`](rapport-r21-gist-appris.md) · [`rapport-r21-entites-bruitees.md`](rapport-r21-entites-bruitees.md) · [`rapport-r22-store.md`](rapport-r22-store.md) · [`rapport-r22-memoire-episodique.md`](rapport-r22-memoire-episodique.md) · [`rapport-r22-store-seed2.md`](rapport-r22-store-seed2.md)  ; I13 [`rapport-interlingua-synthese.md`](rapport-interlingua-synthese.md)  → [`INDEX.md`](INDEX.md).
- **19/12** — [`veille`](rapport-veille-sophontic.md) · [`porte-perturbation`](rapport-porte-perturbation.md) · [`QSD`](rapport-inspection-qsd.md).
- **19/12** — [`rapport-fpga-jtag-4-sur-4.md`](rapport-fpga-jtag-4-sur-4.md) · [`rapport-fpga-40g-horloge-loopback.md`](rapport-fpga-40g-horloge-loopback.md) · [`poids fixe`](rapport-modele-poids-fixe-fpga.md) · [`tuile`](rapport-tuile-mlp-fpga.md).
- **19/12** [`DRVM`](rapport-bloc-fonctionnel-drvm.md), [`moteur`](rapport-bloc-fonctionnel-moteur.md), [`P1`](rapport-ring-p1-sim.md), [`A6.2`](rapport-a6.2-politique-quantifiee.md), [`R31`](rapport-r31-diagnostic-sft.md), [`R31b`](rapport-r31-eval-maxoctets.md), [`R31v`](rapport-r31-variante.md), [`R31c`](rapport-r31-contraste.md), [`R31a`](rapport-r31-ablation.md), [`R31a112`](rapport-r31-ablation-112.md), [`R31e4`](rapport-r31-early400.md), [`R31x`](rapport-r31-extra-docs.md), [`R31x2`](rapport-r31-extra120.md), [`R31lr`](rapport-r31-extra57-lr1e4.md), [`N1`](rapport-n1-40k-20x.md), [`N1s2`](rapport-n1-40k-20x-seed2.md), [`N1 16k`](rapport-n1-40k-20x-16k.md), [`N1 16k s2`](rapport-n1-40k-20x-16k-seed2.md), [`N2`](rapport-n2-3mo-seed2.md), [`N2r`](rapport-n2-ref-1ep.md), [`N2 16k`](rapport-n2-large-16k.md), [`N2 24k`](rapport-n2-large-24k.md), [`N2 32k`](rapport-n2-large-32k.md), [`H-porte`](rapport-hors-ligne-porte.md), [`H-harnais`](rapport-harnais-local.md), [`H-8h`](rapport-hors-ligne-8h.md), [`P0 exec`](rapport-bloc-fonctionnel-executable.md), [`P0 natif`](rapport-bloc-fonctionnel-porte-natif.md), [`P0modele`](rapport-bloc-fonctionnel-modele-complet.md), [`R31sup`](rapport-r31-supervision.md), [`N2 40k`](rapport-n2-large-40k.md), [`N1 24k`](rapport-n1-40k-20x-24k.md), [`R31cur`](rapport-r31-curriculum.md), [`N1 lr`](rapport-n1-40k-20x-24k-lr5e6.md), [`R31copie`](rapport-r31-copie.md), [`N2 48k`](rapport-n2-large-48k.md), [`N1 lr s2`](rapport-n1-40k-20x-24k-lr5e6-seed2.md), [`Nuit`](rapport-nuit-autonome-1221.md) · [`T-RSN`](rapport-rsn-traduction-gutenberg.md).

## Autres fiches 

[`INDEX.md`](INDEX.md) . Hors fiches courantes :
campagnes, mesures, histoire ; on les ouvre par leur **verdict**, pas en entier.

- **Bilans, semaines et clôtures** — `rapport-bilan-*`, `rapport-semaine*`, `rapport-cloture-chantier`,
  `rapport-tableau-mesures`, `rapport-bilan-chantier`, `rapport-passe-honnetete` → [`INDEX.md`](INDEX.md).
- **Produit B13 — POS, morphologie, gold, schémas, partition, frontières, restitution** — `rapport-pos-*`,
  `rapport-gold-*`, `rapport-schema-*`, `rapport-restitution-v0..v3`, `rapport-partition-*`,
  `rapport-frontieres-*`, `rapport-r035`, `rapport-gn-pronom-sujet`, `rapport-r264-elision`,
  `rapport-composition-sans-perte`, `rapport-morphologie-verbes`, `rapport-convention-gv`,
  `rapport-exemples-rejoues`, `rapport-schema-v2-doc`, `rapport-evaluer-langue`, `rapport-robustesse-semaine` →
  [`INDEX.md`](INDEX.md).
- **Pensée et bloc L (B13)** — `rapport-pensee-*` (attachement, couverture, échecs, gold 342/360, politiques et
  Q-tables), `rapport-bloc-linguistique`, `rapport-pensee-gold-linguistique`, `rapport-pensee-r1r3` (exact
  **212/212**) → [`INDEX.md`](INDEX.md).
- **Audits, cache et outillage B13** — `rapport-audit-*`, `rapport-cache-*`, `rapport-topk-*`, `rapport-spans-*`,
  `rapport-echecs-*`, `rapport-classement-appris`, `rapport-multicibles`, `rapport-replis-cible`,
  `rapport-contrat-s`, `rapport-cout-chunker`, `rapport-outillage-index`, `rapport-file-taches`,
  `rapport-fiabilite-produit`, `rapport-robustesse-produit`, `rapport-produit-*`, `rapport-autotest-parallele`,
  `rapport-dev-test-*`, `rapport-coherence-fiches*`, `rapport-re-test-produit` → [`INDEX.md`](INDEX.md).
- **Coordination N2/S/R et états** — `rapport-coordination-*`, `rapport-etat-*`, `rapport-n2-fenetre`,
  `rapport-n2-distillation-native`, `rapport-n2-propre`, `rapport-n2-diversite`, `rapport-n2-longueur`,
  `rapport-n2-capacite`, `rapport-n2-combine`, `rapport-n2-budget` → [`INDEX.md`](INDEX.md).
- **N2 — fenêtre, professeur, PPL** — `rapport-native-*` (prof10k/20k/30k, 8b, ctx*, local, plafond **2,708**) ;
  synthèse [`rapport-native-plafond.md`](rapport-native-plafond.md) → [`INDEX.md`](INDEX.md).
- **Panini, atomes, CIC, généalogie** — `rapport-atomes-*`, `rapport-corpus-commun`, `rapport-retrieval-*`,
  `rapport-genealogie-deux-faces`, `rapport-cic-verificateur`, `rapport-panini-334` → [`INDEX.md`](INDEX.md).
- **OCR, corpus, DRVM** — `rapport-ocr-cegep-64`, `rapport-ocr-pdf-restants`, `rapport-s-corpus-reel`,
  `rapport-pensee-fusion-reparee`, `rapport-drvm-n01` → [`INDEX.md`](INDEX.md).

## Les données brutes

Index exhaustif des fiches : [`INDEX.md`](INDEX.md) ; principaux agrégats (JSON) :

- [`jeux-mesures.json`](jeux-mesures.json) — 112 surfaces, couverture par niveau, contrôles, pensée ;
- [`jeux-langues-mesures.json`](jeux-langues-mesures.json) — 71 langues, invariance, permutation, notation ;
- [`jeux-maitres-mesures.json`](jeux-maitres-mesures.json) — 17 principes, échecs, dames, go, cartes ;
- [`deepseek-mesures.json`](deepseek-mesures.json) · [`deepseek-mesures-300.json`](deepseek-mesures-300.json) ·
  [`deepseek-natif-300.json`](deepseek-natif-300.json) — banc externe et distillation à l'échelle ;
- [`cerveau-mesures.json`](cerveau-mesures.json) — batterie M1–M9 ;
- [`restitution-mesures.json`](restitution-mesures.json) · [`hybride-mesures.json`](hybride-mesures.json) ·
  [`universaux-mesures.json`](universaux-mesures.json) · [`semantique-mesures.json`](semantique-mesures.json) —
  B10–B12.
