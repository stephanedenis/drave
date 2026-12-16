# Les rapports — données intermédiaires et références

> **Ce dossier porte les résultats et les données**, jamais la documentation de référence
> (elle est dans [`docs/`](../docs/)). Les fiches sont citées depuis le tableau de bord
> [`docs/pilotage/en-cours.md`](../docs/pilotage/en-cours.md).

> **Navigation** : [la carte des sujets](../docs/theorie/carte.md) · [l'état du moment](../docs/pilotage/en-cours.md) ·
> [l'inventaire des docs](../docs/README.md) · [le journal](../journal/README.md).
>
> **Contexte** : la fiche [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) est un **hub** de
> **168 mesures** en **10 parties** (`07/p1.md` … `07/p10.md`), pas un fichier de 150 Ko. La lire **par
> partie**, jamais en entier ; l'index exhaustif des fiches est [`INDEX.md`](INDEX.md).

## Les fiches courantes

| fichier | ce qu'il porte |
|---|---|
| [`rapport-memoire-horizon.md`](rapport-memoire-horizon.md) | **N5-k** — l'écho de la mémoire : r **0,891** (k=1), **0,593** (k=2), **0,125** (k=4), **0,084** (k=8) ; le LoRA porte k=2 à **0,791** ; le R² publié (−2,77) était l'échelle d'une sonde, pas le signal |
| [`rapport-memoire-contenu.md`](rapport-memoire-contenu.md) | **N5-contenu** — la mémoire d'un jeton : 0,725 / 0,156 / 0,075 à 0,5B (hasard 0,0625) ; tampon 0,392 ; 3B 0,977 / 0,281 ; mots réels 0,818 / 0,193 — la taille et la représentation portent le contenu |
| [`rapport-memoire-scala.md`](rapport-memoire-scala.md) | **N5-k-scala** — la taille n'achète pas la mémoire : à gain 1,0 le 3B lit k=2 à 0,317 contre 0,618 pour le 0,5B, mais à gain calibré (2,4) il lit 0,663 — l'écart était l'échelle ; l'horizon appris ne tranche pas |
| [`rapport-sonde-atomes-3b.md`](rapport-sonde-atomes-3b.md) | **N6.2 (3B)** — les **7 dhātu** dans `z` (R² **+0,239**, p 0,001, L30, FR→EN) ; la table **14 → 7** bat 500 regroupements au hasard dès L12 ; les 14 atomes restent partiels (+0,110) |
| [`rapport-chef-v14-3b.md`](rapport-chef-v14-3b.md) | **N6.3** — le chef `v14` à 7 dhātu : entraîné sur les états anglais, il prédit la signature V14 depuis les états français (**+0,390**, p 0,005) ; l'appariement mélangé tombe à −0,116 — c'est l'article, pas le thème |
| [`rapport-pont-dhatu-v14-fr.md`](rapport-pont-dhatu-v14-fr.md) | **N6.7 (FR)** — le pont tient **sans décomposeur anglais** : **0,4671** contre 0,1557 (p 0,0012) ; clés réparées **0,3539** |
| [`rapport-r21-gist.md`](rapport-r21-gist.md) | **R2.1** — la **séparation des concurrents** décide : adjacents **100 %**, absents **94,4 %**, séparés **4,4 %** ; un **filtre d'entités** classique fait **88,3 %** à **118 jetons** sans oracle (deux graines ; 1,000 au 0,5B), contre **10,0 %** au document entier |
| [`rapport-gpu-tandem.md`](rapport-gpu-tandem.md) | **N** — les 2 GPU vs CPU |
| [`rapport-native-reproductibilite.md`](rapport-native-reproductibilite.md) | **N4** — le 2,40 invérifiable |
| [`rapport-natif-numpy.md`](rapport-natif-numpy.md) | **N4** — l'inférence numpy |
| [`rapport-bilan-natif.md`](rapport-bilan-natif.md) | **Bilan** — le natif |
| [`fiche-modele-natif.md`](fiche-modele-natif.md) | **N4** — la carte du modèle : identité, données, mesures, limites, usage |
| [`rapport-natif-exploitable.md`](rapport-natif-exploitable.md) | **N4** — le natif |
| [`rapport-banc-generation.md`](rapport-banc-generation.md) | **N4** — les mots, pas la phrase |
| [`rapport-bilan-jour-1115.md`](rapport-bilan-jour-1115.md) | **Bilan** — le 15/11 |
| [`rapport-bilan-semaine.md`](rapport-bilan-semaine.md) | **Bilan** — la semaine 07 → 15/11 : le produit, Panini, la coordination, le harnais |
| [`rapport-bilan-nuit.md`](rapport-bilan-nuit.md) | **Bilan** — la nuit du 14 au 15/11 : le tagger, la base honnête, la phase C/B |
| [`rapport-gold-reel-50.md`](rapport-gold-reel-50.md) | **R0.7** — le gold réel : 452 phrases, 50 ratées, le « 200+ » obsolète |
| [`rapport-gold-452.md`](rapport-gold-452.md) | **W1** — le gold 452, le split 402/H50, 10 candidats GP/SUB |
| [`rapport-tagger-h50.md`](rapport-tagger-h50.md) | **W2** — le tagger : 402 **0,9198 → 0,9643** (+4,45), H50 **0,6842 → 0,8607** (+17,65) ; F1/attachement 402 inchangés, fermé 402 **−1,55** ; la règle ne le rejette pas |
| [`rapport-tagger-defaut.md`](rapport-tagger-defaut.md) | **W3/R0.7** — la matrice du tagger : défaut hors ligne **code 0** / `--tagger` **code 4** sans clé ; réseau coupé = repli **code 0** ; coût **1 000 phrases** = 143 870 tokens, ~0,031 $ hors pointe ; recommandation : défaut hors ligne, opt-in, pas de `auto` |
| [`rapport-tagger-lot.md`](rapport-tagger-lot.md) | **X3/R0.7** — le tagger **en lot** : **1 000 items** (677 textes), **672 appels réseau**, **99 971 tokens**, **685,2 s**, **87,6 items/min**, **0,02177 $** ; `--jsonl` 1 003 lignes |
| [`rapport-protocole-date.md`](rapport-protocole-date.md) | **Panini** — le protocole à date contrôlée : 60 paires, trois strates |
| [`rapport-panini-manifeste.md`](rapport-panini-manifeste.md) | **W4/Panini** — le manifeste des 26 signatures V14 : 27/60 paires, calibration 42/44, 3 sources courtes, contrôle N5 vide |
| [`rapport-cic-v2.md`](rapport-cic-v2.md) | **Panini** — le CIC v2 : 42/42, les types clos, le sha256 sans hashlib |
| [`rapport-ecart-natif-nipada.md`](rapport-ecart-natif-nipada.md) | **Natif × Panini-Nipada** — l'écart mesuré : le sac V14 (**0,000**) contre `z` (**0,94–1,05**) ; la DTP est un codec de positions (WER mélangé **identique**) ; **0** contre **34,3 M** paramètres |
| [`rapport-rsn-atomes.md`](rapport-rsn-atomes.md) | **N6.1** — le corps RSN à deux identités : sac **8/8** (produit de premiers), ordre **8/8** (hash), annotation sac **8/8** ; l'`inconnu` prédit le WER (**ρ 1,0**) |
| [`rapport-sonde-atomes.md`](rapport-sonde-atomes.md) | **N6.2** — la sonde des atomes est **négative** (p **0,067 / 0,334**) : `z` ne décode pas les atomes ; il faut une cible V14 **française** |
| [`rapport-format-rsn.md`](rapport-format-rsn.md) | **N6.1a** — le format RSN v0 : **12/12** refus, 8/8 documents, corps **2,5×** le texte, encodeur **0,036 ms** ; le sidecar, pas encore la porte |
| [`rapport-flou-calibration.md`](rapport-flou-calibration.md) | **N6.2c** — le degré est une confiance de **présence** (τ_haut **0,01**, 0/2 922 au-dessus de 0,02) ; l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité (ρ **0,19**) |
| [`rapport-v14-francais.md`](rapport-v14-francais.md) | **N6.3a** — la cible V14 **française** : **2 265** mots par projection parallèle, corr. **0,21**, MRR **0,044** contre 0,029, **p 0,013** ; ⧖ a appris le temps |
| [`rapport-v14-francais-30k.md`](rapport-v14-francais-30k.md) | **N6.3c** — le lexique élargi : **22 999** mots, couverture **90,4 %** (contre 57,4 %), corr. **0,346** (contre 0,209), MRR **2,3×** le hasard, **p 0,010** ; **ridge** MRR **0,0288** (3×) ; les noms dominent |
| [`rapport-chef-v14.md`](rapport-chef-v14.md) | **N6.3b** — le chef `v14` **négatif** : `z(FR) → v14(EN)` fait MRR **0,0169** contre **0,0219** au lexique et 0,0164 au hasard, **p 0,317** ; c'est `z` qui est pauvre |
| [`rapport-chef-v14-lectures.md`](rapport-chef-v14-lectures.md) | **N6.3b2** — la lecture **`mots`** : 0,0190 sur un split, **0,0183 ± 0,0009 sur 5 folds** (la meilleure, mais l'avantage sur `z` est dans le bruit) ; le lexique reste devant (**0,0262 ± 0,0027**) |
| [`rapport-banc-trois-mondes.md`](rapport-banc-trois-mondes.md) | **N6.6** — le banc à trois colonnes : N (PPL 2,40, `mots` 0,0190), F (τ 0,01, couverture 90,4 %), M (sac 8/8, ordre 8/8, preuve 42/42) ; la composition est **spécifiée**, pas exécutée (N6.6c) |
| [`rapport-porte-rsn.md`](rapport-porte-rsn.md) | **N6.6c** — la porte RSN : le moteur refuse un document invalide (`RSN_HASH`, `RSN_LISIBLE`, code 3) et rend l'identité d'un valide ; **4/4** |
| [`rapport-composition-sens.md`](rapport-composition-sens.md) | **N6.6e** — la composition **exécutée** : un texte → M (produit, hash) → F (degrés, statut Ł3, inconnu) → N (la porte) ; **8/8** contrôles (mélange, corruption, non-sens) |
| [`rapport-a83e-lot.md`](rapport-a83e-lot.md) | **A8.3e** — le lot est **aligné sur le jeton** : lots 1/2/4/8 = **61,9920** (Q8_0), **47,3769** (Q4_0), écart **0,00 %** (deux causes de chemin) ; références `porte-flux` unifiées |
| [`rapport-livres-traductions-restantes.md`](rapport-livres-traductions-restantes.md) | **D** — **3/4 traductions restantes** vérifiées (Métamorphose DE, Orgueil DE, Frankenstein DE) ; **Dracula FR bloquée** ; candidates sous `work/` |
| [`rapport-rsn-manifeste-rust.md`](rapport-rsn-manifeste-rust.md) | **N6.6f suite** — section `rsn` du manifeste lue/validée Python **et** Rust ; Rust `--rsn-entree` exécute `identite`/`flou` = document Python **octet pour octet** (3 articles, **16/16**), `porte-rsn` **11 cas**, `cargo test` 167 |
| [`rapport-rsn-blocs.md`](rapport-rsn-blocs.md) | **N6.6f** — le moteur **exécute** les blocs `identite`/`flou` : document RSN valide, trace déterministe, hash identique au codec (`4cfe5c19…`), **11/11** contrôles ; `RSN_BLOC` et `RSN_HASH` refusés (code 3), porte **8 cas** |
| [`rapport-modele-natif-3-niveaux.md`](rapport-modele-natif-3-niveaux.md) | **N** — le **modèle natif à trois niveaux fonctionnel** : N1 surface 12/12 + miroir 12/12 & 20/20 + questions 24/24 + réel neutre 61/64, N2 RSN 5/5 + noyau 18/18 + 36/36 falsificateurs, N3 pensée 29/29 dont 4 chaînes multi-sauts sans surface, permutation 3/29 ; 22/22 critères, porte 99 |
| [`rapport-n1-surface.md`](rapport-n1-surface.md) | **N1** — la surface réelle : 64 phrases, déterminisme 64/64, décodeur 61/64, **miroir 28/64** (négatif), invariance 5/11, rôles permutés 0/61 ; fuite langue 100 %, texte 64/64 |
| [`rapport-n1-neural.md`](rapport-n1-neural.md) | **N** — **N1 neural q28** : surface → `RSN1` 100 % aléatoire (1000/1000) / 99,28 % lexical (1382/1392) à lr 5e-5 16k ; 8k 99,2 / 96,4 % ; 5ᵉ gabarit 99,4 % ; gabarit tenu 83,5 % ; bout en bout 400/400 ; hors gabarits 2/61 ; QA neural ~15 % vs N3 symbolique 100 % |
| [`rapport-n1-neural-naturel.md`](rapport-n1-neural-naturel.md) | **N** — **N1 neural sur texte naturel** : F1 faits **0,295** (littérature 500) / **0,395** (61 réelles), exact 5,2–9,8 %, parse 95–99,6 % ; gabarits 96,5/98,5 % avec mélange, oubli 10–13,5 % sans ; **critère 50 % / F1 0,5 non atteint, N1 classique reste défaut** |
| [`rapport-n2-porte-propre-142m.md`](rapport-n2-porte-propre-142m.md) | **N2** — la **porte propre** au **142 M q28** : **2,6835** val (test 2,7368), reste **0,1835** ; contrôles 15/12 : **aléatoire 2,9612**, **lr 2e-4 2,8170**, 34 M lr 1e-4 2,7551, 73 M aléatoire 2,8533, 73 M palier 1 2,9303 |
| [`rapport-n4-10-split-regles.md`](rapport-n4-10-split-regles.md) | **N4.10** — split par règle : 2 règles vues → **20/20** et **98/98** exacts ; **2 règles tenues → 0/20 et 0/98** (zéro-shot) ; toutes règles 16/20, 19/20, 98/98 |
| [`rapport-n4-9-terminateur.md`](rapport-n4-9-terminateur.md) | **N4.9** — l'**arrêt** : terminateur `\n` → **exact 35/40** au 142 M q28 (0/40 sans), **28/40** au 34 M, 40/40 vus ; **règles inédites 0/20** ; échecs accentués |
| [`rapport-palier1-critere-v3.md`](rapport-palier1-critere-v3.md) | **N** — critère palier 1 **v3** pré-enregistré : **q28 PASSE 2/3 graines** (1234, 7 ; 42 : 1 boucle), **73 M/34 M refusés 0/3**, contrôles refusés |
| [`rapport-n4-consignes-142m.md`](rapport-n4-consignes-142m.md) | **N4.9** — consignes courtes : **35/40 sur mots tenus** au 142 M q28, **27–31/40** au 34 M pré-entraîné (0/40 avant SFT ; N4.8 0/40 : init absente), **0 overlap** ; **exact 0/40** (arrêt non appris) ; échecs accentués (`île` 1/4) |
| [`rapport-palier1-critere.md`](rapport-palier1-critere.md) | **N** — le critère du palier 1 réécrit (**v2** pré-enregistré) : **q28 142 M refusé d'une règle** (boucle 8 o, 1/3 sorties), **73 M de deux**, **34 M de trois** ; robustesse 3 graines : **q28 2/3**, 73 M 1/3 ; contrôles refusés ; q28 V14 **0,681**, ciment **0,595** |
| [`rapport-v14-filtre.md`](rapport-v14-filtre.md) | **N6.3e2** — le filtre de noms **ne paie pas** : 0,0243 contre 0,0262 (4 folds sur 4) ; la longueur est marginale (0,0275, dans le bruit) ; les noms sont 6/84 des top-6 |
| [`rapport-ridge-permutation.md`](rapport-ridge-permutation.md) | **N6.3e3** — le contrôle du ridge : **MRR 0,0256** contre un nul de **0,0158 ± 0,0021** (hasard 0,0164), **p 0,032** ; le nul est plat, l'appariement porte le signal |
| [`rapport-chef-v14-mlp.md`](rapport-chef-v14-mlp.md) | **N6.3b3** — le chef non linéaire : le MLP numpy **ne paie pas** (0,0193, corr −0,006) ; le MLP **torch** (arrêt précoce + dropout) fait **0,0209, corr +0,088**, au-dessus du ridge (0,0183) et du nul (0,0168) ; le lexique reste devant (0,0262) |
| [`rapport-chef-v14-mots.md`](rapport-chef-v14-mots.md) | **N6.3b4** — la lecture **par token** n'ajoute pas : somme 0,0384 (corr **+0,078**), attention 0,0375 (+0,068), sous le ridge (+0,111) ; le **nul à 0,0285** invalide le MRR ; le lexique reste devant (0,0451, +0,147) |
| [`rapport-lexique-consolide.md`](rapport-lexique-consolide.md) | **N6.3a** — le lexique **consolidé** : artefact **0,86 Mo** refusable (float16, sha256, Ȳ), jeu 30 k caché, **5 folds** (corr 0,342 ; ridge λ=1 MRR 0,0141 = 84× le hasard), **transfert Verne** (0,220 contre 0,067 ; 68 % de couverture) ; la **fuite** du JSON corrigée |
| [`rapport-ridge-permutation-30k.md`](rapport-ridge-permutation-30k.md) | **N6.3e3** — le contrôle du ridge sur le **30 k** : **0,01486** contre un nul de **0,00136 ± 0,00016** (hasard 0,00017), **p 0,032** ; l'observé est 8,7× le maximum du nul |
| [`rapport-parite-rust.md`](rapport-parite-rust.md) | **N6.6d** — le **codec Rust est à parité 12/12** avec le codec Python (11 codes, parseur JSON pur std, hash/produit identiques) ; restent l'intégration au moteur et la porte |
| [`rapport-bloc-preuve.md`](rapport-bloc-preuve.md) | **N6.4** — le bloc `preuve` : **42/42**, **36/36** altérées, rejeu **42/42**, refus nommés, **4,27 ms** par preuve |
| [`rapport-ocr-campagne.md`](rapport-ocr-campagne.md) | **R4.4** — l'OCR de masse du dossier vivant : **1 232/1 232** traités, **285 succès** (23,1 %), **947 erreurs** nommées (646 pages < 50 car., 210 sans pages, 91 pages minuscules), **285/285 RSN valides**, **0 doublon**, 4 h 37, couverture **0,4584** ; le « 794 vrais scans » était un surcompte par les pages |
| [`rapport-rag-local.md`](rapport-rag-local.md) | **R / Phase D** — le **RAG local** : 5 questions → la bibliothèque (BM25, 3 textes) → le 3 B ; **2 réponses sourcées**, **3 refus justes**, **0 hallucination**, 0,6–1,9 s ; sans les passages, **0/5** ; le maillon faible est le retrieval sur question naturelle |
| [`rapport-banc-rag.md`](rapport-banc-rag.md) | **R / Phase D** — le banc RAG à gold : **50** questions « qui a écrit X ? », 3 répétitions à 0 °C, 3 B — **retrieval@3 70 %**, **réponse@1 60 %**, **citation@1 58 %**, **fidélité@1 98 %**, **199 ms** ; top 5 : **66 %** ; 7 B top 3 : **66 %**, citation **70 %** ; **fusion BM25+titre : retrieval 100 %, réponses 86 %** |
| [`rapport-lexique-de.md`](rapport-lexique-de.md) | **N6.8** — le lexique FR/DE : le transfert **bge-m3** est **bloqué** (serveur instable après 300–6 000 tâches) et la **co-occurrence** est **négative** (MRR **0,1199** contre un nul de 0,1299, p **0,63**) ; l'allemand n'est pas acquis |
| [`rapport-modele-local.md`](rapport-modele-local.md) | **B / Phase C** — le modèle local 3–7 B : **Qwen2.5-3B-Instruct 23/24 (95,8 %) et 10/10 au banc dur à 126 tok/s**, 7B 23/24 et 10/10 à 71 tok/s, 0,5B **17/24** (5/10), 1,5B distill 10/24 (8/10) ; GPU 2× RTX 5000 ; le **3B** est recommandé |
| [`rapport-banc-semantique.md`](rapport-banc-semantique.md) | **N6.8** — le banc sémantique : les **14 atomes** apparient les traductions des 31 articles de la DUDH (fra/eng) — cosinus centré **MRR 0,3475**, P@1 **0,2581**, **p 0,0001** **sans mots communs** ; le lexical tombe de 0,842 (cognates) à 0,235, sous les atomes |
| [`rapport-recherche-quotidien.md`](rapport-recherche-quotidien.md) | **R/D — Phase A** : la bibliothèque interrogeable — **7 335** textes distincts derrière **16 563** fichiers (9 228 copies, hash), **299 329** termes, BM25 **MRR@10 0,8917 · P@5 0,95** en **0,3 ms** ; dédoublonnage **0,8267 → 0,8917** ; OCR **0/5 → 5/5** ; contrôle négatif **0** ; passage en 0,93 s |
| [`rapport-pont-dhatu-v14.md`](rapport-pont-dhatu-v14.md) | **N6.7** — le pont dhātu × V14 : la table a priori **14 → 7** tient mot par mot (Mandarin **0,447**, p **0,0003** ; *corpus_en* **0,313**, p **0,0127** ; *wikitext2* **0,522**, p **0,0003** ; réunis **583**, **0,403** contre 0,143, **p 0,0008**) ; le mélange des atomes l'effondre (**p 0,0001**) ; UDHR **0/40**, cosinus groupé **p 0,064** |
| [`rapport-base-reelle.md`](rapport-base-reelle.md) | **B13** — la base honnête : `--reel`, 452 phrases, POS 88,91 %, F1 79,06 % |
| [`note-panini-334.md`](note-panini-334.md) | **Panini** — la note à envoyer : H0 reproduite, β époque non, la collinéarité |
| [`rapport-panini-334.md`](rapport-panini-334.md) | **Panini** — le §334 : H0 0,909/0,906, la |
| [`rapport-exemples-rejoues.md`](rapport-exemples-rejoues.md) | **B13** — les 5 exemples de la doc |
| [`rapport-exemples-tagger.md`](rapport-exemples-tagger.md) | **D1** — les 3 exemples `--tagger` (coût affiché) et les 2 `--reel` (base honnête) |
| [`rapport-exemples-v2.md`](rapport-exemples-v2.md) | **V2/B13** — 5 exemples rejoués, rôles normalisés, **27/27** |
| [`rapport-evaluer-langue.md`](rapport-evaluer-langue.md) | **B13** — `evaluer --par-langue` : fr 0,8159 / |
| [`rapport-robustesse-semaine.md`](rapport-robustesse-semaine.md) | **B13** — les 50 textes libres après le |
| [`rapport-schema-v2-doc.md`](rapport-schema-v2-doc.md) | **B13** — le schéma v2 documenté |
| [`rapport-cloture-chantier.md`](rapport-cloture-chantier.md) | **J14.1** — la clôture : **84/81/3**, trois rouges |
| [`rapport-tableau-mesures.md`](rapport-tableau-mesures.md) | **J13.1** — la table des mesures : POS |
| [`rapport-bilan-chantier.md`](rapport-bilan-chantier.md) | **J10.1** — le bilan du chantier : F1 |
| [`rapport-semaine.md`](rapport-semaine.md) | **J5.1** — le rapport de semaine : produit |
| [`rapport-semaine-2.md`](rapport-semaine-2.md) | **W6** — la semaine 2 : W1-W5, le tagger, Panini bloqué, la restitution v3 |
| [`rapport-bilan-exploitable.md`](rapport-bilan-exploitable.md) | **T6/B13** — installable, quickstart **3/3**, JSON v2 (**2 139** objets, **8** rôles), 10 000 mots **4,01 s**, CLI **20/20** ; trois limites |
| [`rapport-profils.md`](rapport-profils.md) | **U3/B13** — `drave profils` : les **398 profils UDHR** exposés, **20/20** sur l'échantillon, ambigu **`und`**, artefact 802 110 o |
| [`rapport-evaluer-strict.md`](rapport-evaluer-strict.md) | **V1** — `--strict` : cascade **0,8625/0,8891**, plancher **0,70** |
| [`rapport-bilan-exploitable-2.md`](rapport-bilan-exploitable-2.md) | **V3** — **86/82/4** → **84/2** |
| [`rapport-passe-honnetete.md`](rapport-passe-honnetete.md) | **J9.1** — la passe d'honnêteté : **19** fiches |
| [`rapport-coordination-n2.md`](rapport-coordination-n2.md) | **N2** — le mètre RoPE : 8,0225 → |
| [`rapport-coordination-n2-v2.md`](rapport-coordination-n2-v2.md) | **N2** — la commande validée : `--rope --val` **2,7856**, `--rope` seul **40,0658**, témoin **3,09** |
| [`rapport-coordination-s.md`](rapport-coordination-s.md) | **S** — les 11 verdicts non committés |
| [`rapport-coordination-s-v2.md`](rapport-coordination-s-v2.md) | **S** — la page `/` ne sert pas la v7 : **369** stockés, **0** `profondeur`, **41** verdicts à re-juger |
| [`rapport-coordination-r.md`](rapport-coordination-r.md) | **R** — tagger POS 612 : **0,9475 (+8,49)** |
| [`rapport-tagger-option.md`](rapport-tagger-option.md) | **R0.7 / 1A** — le tagger POS en option : **+8,57** sur 20 phrases, **+9,5** sur 612, défaut hors ligne |
| [`rapport-atomes-niveaux.md`](rapport-atomes-niveaux.md) | **Panini** — la table 14 atomes × 8 |
| [`rapport-atomes-prediction.md`](rapport-atomes-prediction.md) | **Panini B2** — les atomes ne prédisent pas POS/syntagmes/attachement sur 28 œuvres propres ; le style est prédit, la date l'absorbe |
| [`rapport-corpus-commun.md`](rapport-corpus-commun.md) | **Panini** — le corpus commun UDHR |
| [`rapport-retrieval-epoque.md`](rapport-retrieval-epoque.md) | **Panini** — le retrieval contrôlé |
| [`rapport-retrieval-familles.md`](rapport-retrieval-familles.md) | **Panini** — le retrieval approfondi par famille |
| [`rapport-genealogie-deux-faces.md`](rapport-genealogie-deux-faces.md) | **Panini** — la généalogie à deux faces |
| [`rapport-cic-verificateur.md`](rapport-cic-verificateur.md) | **J12.2** — corpus d'or CIC : **42/42** verdicts |
| [`rapport-convention-gv.md`](rapport-convention-gv.md) | GV : F1 **0,7902** |
| [`rapport-r035.md`](rapport-r035.md) | **B13** — relative zéro : **237/238** |
| [`rapport-gn-pronom-sujet.md`](rapport-gn-pronom-sujet.md) | **B13** — pronom sujet = GN : **0,7013** |
| [`rapport-r264-elision.md`](rapport-r264-elision.md) | **B13** — `r264` : 236/237, couverture **0,9916** |
| [`rapport-pos-ponctuation.md`](rapport-pos-ponctuation.md) | **B13** — PONCT : POS **85,75 %**, miroir |
| [`rapport-etat-s.md`](rapport-etat-s.md) | **B13** — l'état de S : /paragraphes 19/19 |
| [`rapport-etat-r.md`](rapport-etat-r.md) | **B13** — l'état de R : tagger 0,8483/0,9440 |
| [`rapport-etat-n2.md`](rapport-etat-n2.md) | **B13** — l'état de N2 (porte propre, `porte-n2.sh`) |
| [`rapport-etat-a.md`](rapport-etat-a.md) | **B13** — l'état de A (frontière) |
| [`rapport-re-test-produit.md`](rapport-re-test-produit.md) | **B13** — re-test des 50 textes |
| [`rapport-restitution-v0.md`](rapport-restitution-v0.md) | **B13** — restitution v0 : **46/46** surfaces, miroir |
| [`rapport-restitution-v1.md`](rapport-restitution-v1.md) | **B13** — restitution v1 : forme canonique **46/46** |
| [`rapport-restitution-v2.md`](rapport-restitution-v2.md) | **B13** — restitution v2 : rôles **16/46**, F1 **0,5270** |
| [`rapport-restitution-v3.md`](rapport-restitution-v3.md) | **B13** — restitution v3 : cinq rôles **18/18** sur le gold S, **20/46** sur le gold v2 |
| [`rapport-pos-nombres.md`](rapport-pos-nombres.md) | **B13** — les nombres ont une POS (NUM) |
| [`rapport-partition-integree.md`](rapport-partition-integree.md) | **B13** — partition : alternatives étiquetées |
| [`rapport-partition-syntagmes.md`](rapport-partition-syntagmes.md) | **B13** — la partition (A29) |
| [`rapport-frontieres-integrees.md`](rapport-frontieres-integrees.md) | **B13** — frontières : 32/40 → **0/40** |
| [`rapport-frontieres-phrase.md`](rapport-frontieres-phrase.md) | **B13** — frontières (A28) |
| [`rapport-pos-r4-integre.md`](rapport-pos-r4-integre.md) | **B13** — paquet POS sûr, **84,96 %** |
| [`rapport-pos-r4.md`](rapport-pos-r4.md) | **B13** — R4 et classes (A27) |
| [`rapport-composition-sans-perte.md`](rapport-composition-sans-perte.md) | **B13** — cascade = heuristique |
| [`rapport-morphologie-verbes.md`](rapport-morphologie-verbes.md) | **B13** — la morphologie du 1er groupe |
| [`rapport-gold-gp-corrige.md`](rapport-gold-gp-corrige.md) | **B13** — le gold corrigé (4 GP) |
| [`rapport-schema-v2.md`](rapport-schema-v2.md) | **B13** — schéma v2 : `meta.partition`, `meta.alternative`, v1 |
| [`rapport-schema-v1.md`](rapport-schema-v1.md) | **B13** — contrat v1 : refus JSON code |
| [`rapport-pos-anglais-v2.md`](rapport-pos-anglais-v2.md) | **B13** — POS **83,83 %** (R2a/R3/R2b), F1 **0,6181** |
| [`rapport-pos-anglais.md`](rapport-pos-anglais.md) | **B13** — diagnostic POS (A25) |
| [`rapport-fiabilite-produit.md`](rapport-fiabilite-produit.md) | **B13** — fiabilité hors gold |
| [`rapport-robustesse-produit.md`](rapport-robustesse-produit.md) | **B13** — robustesse produit : surrogate et non-str |
| [`rapport-produit-bloc-l.md`](rapport-produit-bloc-l.md) | **B13** — audit de fiabilité (A24) : temps |
| [`rapport-outillage-index.md`](rapport-outillage-index.md) | **B13** — outillage : index 625 → **677** |
| [`rapport-file-taches.md`](rapport-file-taches.md) | **B13** — file des 29 tâches : 18 |
| [`rapport-produit-v0.md`](rapport-produit-v0.md) | **B13** — `drave` v0 : anal., éval., rejeu |
| [`rapport-autotest-parallele.md`](rapport-autotest-parallele.md) | **B13** — l'autotest parallèle : **183/183 en 1 |
| [`rapport-dev-test-v10.md`](rapport-dev-test-v10.md) | **B13** — dev/test v10 : dev 152/152, test |
| [`rapport-topk-v8.md`](rapport-topk-v8.md) | **B13** — le top-k : `prec = s` |
| [`rapport-audit-r1r3.md`](rapport-audit-r1r3.md) | **B13** — audit A19 : **+17 net** (24 |
| [`rapport-spans-v7.md`](rapport-spans-v7.md) | **B13** — les 43 spans (A17) : causes |
| [`rapport-pensee-r1r3.md`](rapport-pensee-r1r3.md) | **B13** — R1/R2/R3 : exact **212/212 (1,0000)**, couverture |
| [`rapport-dev-test-v7.md`](rapport-dev-test-v7.md) | **B13** — dev/test en v7 : dev **133/134** |
| [`rapport-coherence-fiches-v7.md`](rapport-coherence-fiches-v7.md) | **B13** — la cohérence des 7 fiches v2→v7 |
| [`rapport-pensee-couverture-v7.md`](rapport-pensee-couverture-v7.md) | **B13** — couverture 0,8201 |
| [`rapport-pensee-attachement-parfait.md`](rapport-pensee-attachement-parfait.md) | **B13** — l'attachement parfait sur les spans prédits |
| [`rapport-pensee-couverture-v5.md`](rapport-pensee-couverture-v5.md) | **B13** — couverture : 187 labels, exact 186/187 |
| [`rapport-gold-split.md`](rapport-gold-split.md) | **B13** — le gold coupé en dev/test |
| [`rapport-pensee-segmentation-v4.md`](rapport-pensee-segmentation-v4.md) | **B13** — la segmentation d'abord : F1 **0,4539** |
| [`rapport-pensee-par-langue.md`](rapport-pensee-par-langue.md) | **B13** — l'attachement par langue : fr 0,9658 |
| [`rapport-gold-anglais.md`](rapport-gold-anglais.md) | **B13** — le gold anglais est sain (0 |
| [`rapport-spans-chunker.md`](rapport-spans-chunker.md) | **B13** — 0 exact, deux règles en récupèrent |
| [`rapport-audit-v2.md`](rapport-audit-v2.md) | **B13** — l'audit A8 de la v2 |
| [`rapport-replis-cible.md`](rapport-replis-cible.md) | **B13** — les replis A10 : 145/145 par |
| [`rapport-multicibles.md`](rapport-multicibles.md) | **B13** — les multi-cibles A13 : 43/96 GP |
| [`rapport-cache-chunker.md`](rapport-cache-chunker.md) | **B13** — la validation A11 du cache |
| [`rapport-pensee-attachement-v3.md`](rapport-pensee-attachement-v3.md) | **B13** — l'attachement v3 : exact **0,9724**, noms |
| [`rapport-echecs-v2.md`](rapport-echecs-v2.md) | **B13** — les 8 échecs qualifiés, 5 règles |
| [`rapport-cache-chunker-applique.md`](rapport-cache-chunker-applique.md) | **B13** — le cache appliqué : **×139** en |
| [`rapport-contrat-s.md`](rapport-contrat-s.md) | **B13** — le contrat `s/v1` : ce que |
| [`rapport-cout-chunker.md`](rapport-cout-chunker.md) | **B13** — le coût du chunker : O(n²) |
| [`rapport-coherence-fiches.md`](rapport-coherence-fiches.md) | **B13** — la cohérence des 11 fiches |
| [`rapport-pensee-attachement-v2.md`](rapport-pensee-attachement-v2.md) | **B13** — l'attachement v2 : exact **0,9448**, top-k |
| [`rapport-audit-attachement.md`](rapport-audit-attachement.md) | **B13** — l'audit A1 : 14/14 valeurs reproduites |
| [`rapport-topk-diagnostic.md`](rapport-topk-diagnostic.md) | **B13** — le diagnostic A2 : 57 échecs |
| [`rapport-classement-appris.md`](rapport-classement-appris.md) | **B13** — le classement appris A3 : 142/145 |
| [`rapport-audit-attachement.md`](rapport-audit-attachement.md) | **B13** — l'attachement du bloc linguistique (B13) |
| [`rapport-pensee-lexique-elargi.md`](rapport-pensee-lexique-elargi.md) | **B13** — le lexique élargi : exact 0,8082 |
| [`rapport-pensee-spans.md`](rapport-pensee-spans.md) | **B13** — les spans perdus : 48 REL |
| [`rapport-pensee-echecs-attachement.md`](rapport-pensee-echecs-attachement.md) | **B13** — les 127 échecs : 94 span |
| [`rapport-pensee-candidats-verbes.md`](rapport-pensee-candidats-verbes.md) | **B13** — les candidats verbes : top-k 0,3264 |
| [`rapport-pensee-cible-proximite.md`](rapport-pensee-cible-proximite.md) | **B13** — la cible par proximité : exact |
| [`rapport-pensee-passifs-sans-par.md`](rapport-pensee-passifs-sans-par.md) | **B13** — les passifs sans par : le |
| [`rapport-drvm-n01.md`](rapport-drvm-n01.md) | **N** — DRVM N0.1 : 6/6, le payload |
| [`rapport-n2-fenetre.md`](rapport-n2-fenetre.md) | **N2/R1** — La fenêtre entraînée, de 128 à |
| [`rapport-n2-distillation-native.md`](rapport-n2-distillation-native.md) | **N2** — La distillation native : le professeur |
| [`rapport-ocr-cegep-64.md`](rapport-ocr-cegep-64.md) | **D** — le corpus CEGEP à 64 documents |
| [`rapport-ocr-pdf-restants.md`](rapport-ocr-pdf-restants.md) | **D** — les 8 `.PDF` restants : 4 |
| [`rapport-pensee-fusion-reparee.md`](rapport-pensee-fusion-reparee.md) | **L** — la fusion réparée : par niveau |
| [`rapport-s-corpus-reel.md`](rapport-s-corpus-reel.md) | **S** — L'analyseur lit le français propre (65,5 |
| [`rapport-pensee-vrais-absents.md`](rapport-pensee-vrais-absents.md) | **B13** — les vrais absents : 5 phrases |
| [`rapport-pensee-pieges.md`](rapport-pensee-pieges.md) | **B13** — les questions pièges : 29/34, le |
| [`rapport-pensee-gold-342.md`](rapport-pensee-gold-342.md) | **B13** — le gold complet : 522 phrases |
| [`rapport-pensee-anaphore-bilan.md`](rapport-pensee-anaphore-bilan.md) | **B13** — le bilan de l'anaphore : 27/30 |
| [`rapport-pensee-oubli.md`](rapport-pensee-oubli.md) | **B13** — la mémoire courte : Q × |
| [`rapport-pensee-look-tardif.md`](rapport-pensee-look-tardif.md) | **B13** — le look tardif : à l'épisode |
| [`rapport-pensee-un-look.md`](rapport-pensee-un-look.md) | **B13** — un seul look : 1/4000, v |
| [`rapport-pensee-ultra-rare.md`](rapport-pensee-ultra-rare.md) | **B13** — l'information ultra-rare : utile 0,1 % |
| [`rapport-pensee-tres-rare.md`](rapport-pensee-tres-rare.md) | **B13** — l'information très rare : utile 1 |
| [`rapport-pensee-rare.md`](rapport-pensee-rare.md) | **B13** — l'information rare : utile 10 % |
| [`rapport-pensee-asym.md`](rapport-pensee-asym.md) | **B13** — la fiabilité asymétrique : 0,9/0,5, v |
| [`rapport-pensee-intra.md`](rapport-pensee-intra.md) | **B13** — le régime intra-épisode : bascule à |
| [`rapport-pensee-rapide.md`](rapport-pensee-rapide.md) | **B13** — la bascule très fréquente : 1/10 |
| [`rapport-pensee-frequent.md`](rapport-pensee-frequent.md) | **B13** — la bascule fréquente : 1/50, v |
| [`rapport-pensee-chaotique.md`](rapport-pensee-chaotique.md) | **B13** — l'alternance aléatoire : bascule 1/500, v |
| [`rapport-pensee-alternance.md`](rapport-pensee-alternance.md) | **B13** — les ruptures répétées : 0,9/0,1 alternés |
| [`rapport-pensee-rupture.md`](rapport-pensee-rupture.md) | **B13** — la rupture : 90 % d'erreur |
| [`rapport-pensee-derive.md`](rapport-pensee-derive.md) | **B13** — la fiabilité qui dérive : v |
| [`rapport-pensee-phase-graines.md`](rapport-pensee-phase-graines.md) | **B13** — la phase sur 5 graines |
| [`rapport-pensee-phase.md`](rapport-pensee-phase.md) | **B13** — la période qui change : 3 |
| [`rapport-pensee-graines.md`](rapport-pensee-graines.md) | **B13** — la robustesse sur 5 graines |
| [`rapport-pensee-audit.md`](rapport-pensee-audit.md) | **B13** — l'audit des mesures : 15/15 cohérentes |
| [`rapport-pensee-correction.md`](rapport-pensee-correction.md) | **B13** — la mesure corrigée : bug de |
| [`rapport-pensee-sans-none.md`](rapport-pensee-sans-none.md) | **B13** — la politique sans None : 56 |
| [`rapport-pensee-professeur.md`](rapport-pensee-professeur.md) | **B13** — le professeur complet : 56 états-Q |
| [`rapport-pensee-mlp.md`](rapport-pensee-mlp.md) | **B13** — le MLP : 60 poids, l'imitation |
| [`rapport-pensee-reseau.md`](rapport-pensee-reseau.md) | **B13** — le réseau linéaire : 12 poids |
| [`rapport-pensee-shaping.md`](rapport-pensee-shaping.md) | **B13** — le reward shaping : 56 états-Q |
| [`rapport-pensee-minute-entrainee.md`](rapport-pensee-minute-entrainee.md) | **B13** — la Q-table entraînée/minute : 60 états-Q |
| [`rapport-pensee-sto-seule.md`](rapport-pensee-sto-seule.md) | **B13** — la politique seule sur le bruit |
| [`rapport-pensee-stochastique.md`](rapport-pensee-stochastique.md) | **B13** — la porte stochastique : 80 % |
| [`rapport-pensee-seule.md`](rapport-pensee-seule.md) | **B13** — la politique seule : 8 pas |
| [`rapport-pensee-courbe.md`](rapport-pensee-courbe.md) | **B13** — la courbe : 15/15 buts (50–800 |
| [`rapport-pensee-porte-apprise.md`](rapport-pensee-porte-apprise.md) | **B13** — la porte apprise : Q-table 67 |
| [`rapport-pensee-gold-linguistique.md`](rapport-pensee-gold-linguistique.md) | **L/R0.7** — le gold 360 : 200 réels |
| [`rapport-bloc-linguistique.md`](rapport-bloc-linguistique.md) | **R0.7** — le bloc linguistique : 9 niveaux |
| [`rapport-n2-propre.md`](rapport-n2-propre.md) | **N2.h1** — Le corpus propre : la validation |
| [`rapport-n2-diversite.md`](rapport-n2-diversite.md) | **N2.h2** — La diversité française : un modèle |
| [`rapport-n2-longueur.md`](rapport-n2-longueur.md) | **N2.h3** — Le verrou de longueur : les |
| [`rapport-n2-capacite.md`](rapport-n2-capacite.md) | **N2.h5** — La capacité sur le mètre propre |
| [`rapport-n2-combine.md`](rapport-n2-combine.md) | **N2.h4** — les deux leviers se composent |
| [`rapport-n2-budget.md`](rapport-n2-budget.md) | **N2.d** — le budget paie, les quatre sources |
| [`rapport-native-prof30k.md`](rapport-native-prof30k.md) | **N2.21** — professeur 30k, lr 3e-6 : PPL |
| `rapport-native-prof20k-6.md` (fiche non écrite) | **N2.23** — professeur 20k, lr 3e-6 : PPL **2,753**, arrêté |
| [`rapport-native-prof20k-8.md`](rapport-native-prof20k-8.md) | **N2.25** — lr 1e-6 : PPL **2,758**, arrêté |
| [`rapport-native-8b-warm.md`](rapport-native-8b-warm.md) | **N2.29** — 8 blocs réchauffés : PPL **2,866** |
| [`rapport-native-8b.md`](rapport-native-8b.md) | **N2.28** — 8 blocs : PPL **4,838**, arrêté |
| [`rapport-native-ctx130-2.md`](rapport-native-ctx130-2.md) | **N2.35** — contexte 130 : PPL **2,7149**, négatif |
| [`rapport-native-ctx129-2.md`](rapport-native-ctx129-2.md) | **N2.34** — 129, 10 000 pas de plus |
| [`rapport-native-ctx129.md`](rapport-native-ctx129.md) | **N2.33** — contexte 129 : PPL **2,6998**, nouveau |
| [`rapport-native-ctx130.md`](rapport-native-ctx130.md) | **N2.32** — contexte 130 : PPL **2,786**, arrêté |
| [`rapport-native-ctx136.md`](rapport-native-ctx136.md) | **N2.31** — contexte 136 : PPL **2,974**, arrêté |
| [`rapport-native-ctx160.md`](rapport-native-ctx160.md) | **N2.30** — contexte 160 : PPL **3,804**, arrêté |
| [`rapport-native-ctx256.md`](rapport-native-ctx256.md) | **N2.27** — contexte 256 : PPL **5,675**, arrêté |
| [`rapport-native-local.md`](rapport-native-local.md) | **N2.26** — têtes locales : PPL **2,763**, dégradation |
| [`rapport-native-plafond.md`](rapport-native-plafond.md) | **N2 synthèse** — plafond **2,708**, six essais, porte 2,5 |
| [`rapport-native-prof20k-7.md`](rapport-native-prof20k-7.md) | **N2.24** — T=4 : PPL **2,852**, arrêté |
| `rapport-native-prof30k-2.md` (fiche non écrite) | **N2.22** — professeur 30k, lr 1e-5 : PPL **2,828**, arrêté |
| [`rapport-native-prof20k-5.md`](rapport-native-prof20k-5.md) | **N2.19** — 30 000 pas : PPL **2,708** |
| [`rapport-native-prof20k-4.md`](rapport-native-prof20k-4.md) | **N2.18** — 30 000 pas : PPL **2,714** |
| [`rapport-native-prof20k-3.md`](rapport-native-prof20k-3.md) | **N2.17** — 30 000 pas : PPL **2,726** |
| [`rapport-native-prof20k-2.md`](rapport-native-prof20k-2.md) | **N2.16** — 20 000 pas de plus |
| [`rapport-native-prof20k.md`](rapport-native-prof20k.md) | **N2.14** — professeur 20k : PPL **2,787**, précision |
| [`rapport-native-prof10k-2.md`](rapport-native-prof10k-2.md) | **N2.13** — 20 000 pas de plus |
| [`07-mesures-couche-commune.md`](07-mesures-couche-commune.md) | les mesures de la couche commune / la synthèse de la nuit |
| [`fiche-nuit-17-10.md`](fiche-nuit-17-10.md) | les mesures de la couche commune / la synthèse de la nuit |
| [`alignement-verne.md`](alignement-verne.md) | l'alignement phrase à phrase du *Tour du monde*, validé aux ancres |
| [`INDEX.md`](INDEX.md) | **A7.5–A7.26** — 22 fiches de cache KV et |

## Les données brutes

L'index **exhaustif** des JSON est [`INDEX.md`](INDEX.md) ; les fichiers sont dans ce dossier. Les
principaux agrégats sont :

- [`jeux-mesures.json`](jeux-mesures.json) — 112 surfaces, couverture par niveau, contrôles, pensée ;
- [`jeux-langues-mesures.json`](jeux-langues-mesures.json) — 71 langues, invariance, permutation, notation ;
- [`jeux-maitres-mesures.json`](jeux-maitres-mesures.json) — 17 principes, échecs, dames, go, cartes ;
- [`deepseek-mesures.json`](deepseek-mesures.json) · [`deepseek-mesures-300.json`](deepseek-mesures-300.json) ·
  [`deepseek-natif-300.json`](deepseek-natif-300.json) — le banc externe et la distillation à l'échelle ;
- [`cerveau-mesures.json`](cerveau-mesures.json) — la batterie M1–M9 ;
- [`restitution-mesures.json`](restitution-mesures.json) · [`hybride-mesures.json`](hybride-mesures.json) ·
  [`universaux-mesures.json`](universaux-mesures.json) · [`semantique-mesures.json`](semantique-mesures.json) —
  les blocs B10–B12.

Les JSON de campagne (`traduction-*`, `kfold-*`, `contamination-*`, `pont-*`, `xnli-*`, `plan-*`,
`registre-*`) sont décrits dans la fiche de la mesure correspondante ; [`INDEX.md`](INDEX.md) donne le
titre de chaque fiche.

## Les autres fiches

L'index **exhaustif** et **généré** est [`INDEX.md`](INDEX.md) : une ligne par fiche, triée par nom.
Les fiches qui ne sont pas dans « Les fiches courantes » sont des fiches de campagne, de mesure ou
d'histoire ; on les ouvre par leur **verdict**, pas en entier.
