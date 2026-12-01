# Vérification croisée des six résultats du 2026-12-01

> **En une ligne** : les **six chiffres-clés** sont **concordants**. Sur **78 chiffres contrôlés**,
> **72 sont vérifiés** — **68 indépendamment**, **4 sur pièces** — dont **69 concordants**,
> **2 nuances de libellé** et **1 discordance interne** (facteur 48 dans la table dérivée du 30B,
> sans effet sur le chiffre mesuré). **5 ne sont pas vérifiés** et **1 n'est pas vérifiable**.
> Aucune des six mesures phares n'est fausse : les écarts trouvés portent sur des **libellés** ou
> des **colonnes**, pas sur des comptes.

**Date** : 2026-12-01 · **Périmètre** : les six fiches et leurs JSON · **Hors périmètre** :
`docs/pilotage/`, `AGENTS.md`, `journal/`, tout commit. **Détail complet** :
[`verification-croisee.json`](verification-croisee.json).

## 1. Méthode

| type de contrôle | ce qui a été fait | fiches |
|---|---|---|
| **ré-exécution** | porte N2 complète (26,7 s) ; passe C du flux avec trace ; dépouillement `depouille.py` ; sha256 des checkpoint, corpus, DRVM et livres | 1, 3, 4 |
| **recomptage depuis les artefacts bruts** | 1 029 496 blocs de 512 o ; 18 journaux de PPL ; 645 lignes de ré-OCR ; 25 questions RAG ; 32 fichiers de livres (10 volumes, 11 corpus vérifié, 11 Wikisource) | 1, 4, 5, 6 |
| **recalcul indépendant** | taux V14 des 4 bras depuis les 3 textes stockés, lexique V14 de 22 882 mots ; agrégats du flux ; sommes et ratios | 1, 2, 4, 5, 6 |
| **audit, pas refaire** | génération du palier 1 (367,86 s) : cohérence interne, sidecars, reproductibilité de la référence | 2 |
| **existence et fonctionnement** | `--help`, `py_compile`, `bash -n`, exécution des scripts légers | 1–6 |

Les mesures **lourdes** — génération du palier 1 (368 s), ré-OCR (457 s), run RAG complet — n'ont
**pas** été refaites ; elles sont auditées sur leurs sorties stockées. Les mesures **légères** ont
été refaites ou recomptées. Le détail des 78 contrôles est dans le JSON. Les **quatre contrôles
sur pièces** sont 2.6, 2.7, 2.12 et 3.11 : ils lisent un sidecar ou un JSON, sans ré-exécuter la
mesure.

## 2.1 A6.2 — le flux d'activations ([fiche](rapport-flux-a6.2.md))

**Chiffre-clé : 16 592 092 o** pour 128 jetons. Il est reproduit **à l'octet** par une nouvelle
passe avec `--trace-flux` (fichier `work/verification-croisee/verif.drvf`, 16 592 092 o), par la
taille de la trace `C.drvf`, et par la somme des 48 joints plus l'en-tête de 16 o. Les 502,7 Mio
sont 1 029 496 blocs × 512 o = 527 102 952 o, mesurés dans les 11 journaux `.temps` froids.


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 1.1 | 16 592 092 o pour 128 jetons | ré-exécution de la passe C avec trace (work/verification-croisee/verif.drvf) ; taille de C.drvf ; somme des 48 joints + en-tête de 16 o | concordant | 16 592 092 o exactement, trois mesures indépendantes |
| 1.2 | 502,7 Mio | 1 029 496 blocs de 512 o dans les 11 fichiers .temps froids | concordant | 527 102 952 o = 502,68 Mio |
| 1.3 | 22,7321 | 18 journaux de passe (A–E, G, 12 répétitions) + passe rejouée | concordant | 22,7321 partout (127 jetons notés) |
| 1.4 | 3,12 % | 16 592 092 / 531 068 480 | concordant | 3,1243 % |
| 1.5 | 6 144 listes ; 5 502 020 actifs ; 99,95 % | somme des 48 entrées par_couche du JSON | concordant | 6 144 ; 5 502 020 ; 99,9454 % |
| 1.6 | 691 337 o (689 117–691 613 ; 0,36 %) | somme des deux joints (base 0 et base 1000) pour chacune des 24 couches | concordant | 691 336,5 o ; 689 117–691 613 ; 0,362 % |
| 1.7 | 343 322 o | taille du fichier E.drvf | concordant | 343 322 o = 2,07 % du total (1/48 = 2,08 %) |
| 1.8 | 16 o | taille du fichier G.drvf | concordant | 16 o, 0 liste |
| 1.9 | PPL 26,5973 ; 502,7 Mio lus | journal F_froid_32 | concordant | identique |
| 1.10 | 43 experts distincts ; expert 14 choisi 7 fois | recompte des 8 lignes × 8 experts de routage30.txt | concordant | 64 choix, 43 distincts, expert 14 : 7 |
| 1.11 | 210,6 Go ; 11,35× le fichier | 2 857 000 × 8 × 48 × 192 = 210 640 896 000 o ; / 18 556 686 752 | concordant | 11,35× |
| 1.12 | 113,2 Mo ; 0,61 % | 12 288 × 48 × 192 = 113 246 208 o ; / 18 556 686 752 | concordant | 0,61 % |
| 1.13 | 12 288 o | 12 288 × 192 = 2 359 296 o, à comparer aux 113,2 Mo de la passe | **DISCORDANT** | facteur 48 : 12 288 o est par jeton ET par couche ; la colonne devrait dire 589 824 o par jeton (48 couches) ou « par couche » |
| 1.14 | 31 461 jetons (activations) ; 16 jetons (experts) | 18 556 686 752 / 48 / 12 288 ; 18 556 686 752 / 1 097 088 000 | concordant | 31 461 ; 16,91 → ~16 |

**Discordance interne et nuance JSON :** La ligne « activations » du tableau dérivé du 30B (§5) donne 12 288 o « par jeton » et 113,2 Mo « par passe de 192 jetons » : le premier est par couche, le second somme 48 couches (facteur 48). Le total de passe et le 0,61 % sont justes ; c'est la colonne qui est mal nommée. Le JSON porte par_couche_octets_min = 343 306 et max = 345 826 (par joint), alors que la moyenne 691 337 et les bornes de la fiche (689 117–691 613) sont par couche (deux joints) : mêmes données, deux granularités.

**Non couvert :** L'expert moyen de 2 857 000 o n'a pas été recalculé depuis la table des tenseurs GGUF (donnée dérivée). La passe experts du 30B (10,11 s) n'a pas été rejouée ; seuls les chiffres de routage du fichier ont été recomptés. Les temps par poste (projets-attn, rope, attention, proj+mlp) et le débit de 7 Go/s ne sont pas vérifiés.

## 2.2 Palier 1 — 50 octets sur trois prompts ([fiche](rapport-palier1-banc.md))

**Chiffres-clés : V14 génération 0,715 / 0,539** (palier 1) contre **0,188 / 0,067** (34 M).
Le recalcul depuis les 3 textes stockés, avec le même lexique et la même tokenisation, redonne
**0,7146 / 0,5386** et **0,1875 / 0,0667** : les arrondis de la fiche sont exacts. La génération
(367,86 s) n'a pas été rejouée ; l'audit porte sur les textes, les sidecars (PPL 3,0209 / 2,4038),
les 73 366 568 / 34 301 224 paramètres et la reproductibilité bit à bit des deux runs de référence.


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 2.1 | 0,715 | recomptage depuis les 3 textes stockés dans le JSON, lexique V14 (22 882 mots), même tokenisation (split, ponctuation retirée, minuscules), moyenne des 3 taux | concordant | 0,7146 → 0,715 |
| 2.2 | 0,539 | idem | concordant | 0,5386 → 0,539 |
| 2.3 | 0,188 | idem | concordant | 0,1875 → 0,188 |
| 2.4 | 0,067 | idem | concordant | 0,0667 → 0,067 |
| 2.5 | 0,000 | idem (3 textes du contrôle aléatoire) | concordant | 0,0000 |
| 2.6 | 3,0209 (73 M) ; 2,4038 (34 M) | lecture des sidecars .pt.json | concordant | 3,020858… ; 2,403826… |
| 2.7 | 73 366 568 ; 34 301 224 | lecture des sidecars | concordant | identiques |
| 2.8 | 3 691 727 067 o | stat du fichier data/corpus_wiki_fr_palier1/train.txt | concordant | identique |
| 2.9 | 2 / 1 / 2 / 1 ; max 2 | agrégats et textes du JSON | concordant | identique |
| 2.10 | 2 des 3 sorties bouclent | inspection des 3 textes : « Jean Bertrand » ×2 et « de Paris et de la commune » ×2 | concordant | 2 segments ≥ 12 o |
| 2.11 | 2 runs identiques au bit | comparaison de work/palier1-banc/mesures.json et mesures-reference.json | concordant | textes générés identiques pour greedy et top-40 |
| 2.12 | 64/64 octets identiques | le texte attendu est bien présent dans reports/banc-generation-34m-64o.json ; rejeu non ré-exécuté (python torch absent) | concordant | pièces cohérentes ; exécution non refaite |
| 2.13 | 0/3 au sens strict | jugement manuel, non reproductible par un script | non vérifiable | les textes sont présents et le jugement est cohérent, mais il reste subjectif |
| 2.14 | « esta dome… » (greedy) | comparaison du texte affiché avec texte_complet / texte_genere du JSON | concordant (nuance) | la colonne 34 M inclut le « est » du prompt ; le texte généré commence à « a dome… » ; aucune incidence sur les taux |

**Nuance de présentation :** dans le tableau §3, les lignes du 34 M incluent le « est » du prompt (« esta dome… ») alors que les lignes du palier 1 ne l'incluent pas. Le JSON stocke bien 50 octets générés ; les métriques sont calculées sur ces 50 octets.

**Non couvert :** La génération complète (367,86 s pour 3 sorties du 73 M) n'a pas été rejouée : l'audit porte sur les textes stockés, les sidecars et la cohérence interne. La parité numpy ↔ torch du 73 M reste non vérifiable (torch absent) ; seule celle du 34 M est enregistrée. Le jugement 0/3 est manuel ; aucun détecteur automatique de cohérence n'est fourni. La fenêtre 256 annoncée par la fiche n'a pas été relue dans le .pt (le sidecar ne porte pas window).

## 2.3 Porte N2 — la perplexité propre ([fiche](rapport-porte-n2.md))

**Chiffres-clés : 2,7856 deux fois, test 2,8566, permuté 1 636,1104**. La porte complète a été
**ré-exécutée** : 26,7 s, mêmes quatre valeurs, code 0, marge 0,0144 sous 2,80, manque 0,2856 sous
2,50. Le sha256 du checkpoint `propre512-8k.pt` (137 248 474 o) est identique, ainsi que ceux de
`val.txt`, `test.txt` et du DRVM `propre512-8k.drvm`.


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 3.1 | 2,7856 | ré-exécution complète de tools/porte-n2.sh (26,7 s) | concordant | 2,7856 |
| 3.2 | 2,7856 | même exécution, processus séparé | concordant | 2,7856 ; déterminisme |
| 3.3 | 2,8566 | même porte, split test | concordant | 2,8566 |
| 3.4 | 1 636,1104 | même porte, graine 0 | concordant | 1 636,1104 |
| 3.5 | 37c5673b…eefc | sha256sum work/n2ac/propre512-8k.pt (137 248 474 o) | concordant | identique |
| 3.6 | d9ffb0bb… ; 566d467e… | sha256sum data/corpus_propre/val.txt et test.txt | concordant | identiques |
| 3.7 | b2034de3…8bcf | sha256sum work/n2ac/propre512-8k.drvm | concordant | identique |
| 3.8 | 27 s | chronométrage de la ré-exécution | concordant | 26,7 s |
| 3.9 | 0,0144 | 2,80 − 2,7856 | concordant | 0,0144 |
| 3.10 | 0,2856 | 2,7856 − 2,50 | concordant | 0,2856 |
| 3.11 | 34,4472 (val, deux fois) ; 33,0432 (test) ; 194,9952 (permuté) | lecture de work/porte-n2/palier1-mesure.json ; non ré-exécutées | concordant | identiques au JSON ; exécution non refaite |
| 3.12 | 13,4683 (1 024 octets) | recherche de la valeur dans work/porte-n2/ et reports/porte-n2.json | non vérifié | valeur absente des artefacts de la porte ; non retrouvée, donc non contrôlée |

**Non couvert :** Les mesures du palier 1 (13,4683 en absolu, 34,4472 en RoPE) n'ont pas été rejouées ; seules les traces JSON sont cohérentes. La porte n'a pas été testée sur une autre machine ; le JSON note déjà que work/ et data/ sont gitignorés.

## 2.4 Livres parallèles ([fiche](rapport-livres-paralleles.md))

**Chiffres-clés : 5 paires, 7 330 954 o, 1 226 225 mots**. Les 10 volumes ont été re-hachés et
recomptés : **10/10 sha256 identiques**, total **7 330 954 o** et **1 226 225 mots** exactement.
Les 11 fichiers du corpus « vérifié » de Panini donnent **11/11 sha256 identiques** ; les **3 faux**
sont confirmés par leur page de titre (*Vocations Explained*, *Library Work with Children*,
*Pride and Prejudice* en anglais).


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 4.1 | 5 | comptage des entrées de oeuvres | concordant | 5 |
| 4.2 | 7 330 954 o | somme des tailles des 10 fichiers data/livres_paralleles/*/*.txt | concordant | 7 330 954 o |
| 4.3 | 1 226 225 mots | recomptage avec la regex du JSON (apostrophes et traits d'union dans le mot) | concordant | 1 226 225 mots |
| 4.4 | 10 empreintes | sha256sum des 10 fichiers | concordant | 10/10 identiques |
| 4.5 | 11 empreintes | sha256sum des 11 fichiers Panini/data/gutenberg_multilingual_verified/ | concordant | 11/11 identiques |
| 4.6 | 3/11 | inspection des en-têtes : Vocations Explained (dracula_fr), Library Work with Children (metamorphosis_de), Pride and Prejudice anglais (pride_prejudice_de) | concordant | les 3 sont bien d'autres œuvres ou une autre langue |
| 4.7 | 0,262 ; 1,522 ; 0,858 ; 1,109 ; 1,115 | division des comptes de mots du JSON | concordant | 0,2624 ; 1,5217 ; 0,8581 ; 1,1093 ; 1,1145 |
| 4.8 | 8 756 698 o ; 1 379 587 mots ; 11 sha256 | recomptage des 11 fichiers et de leurs empreintes | concordant | totaux et 11 sha256 exacts |
| 4.9 | 3 368 531 o vrais ; 1 602 551 o faux | somme des tailles des 8 vrais et des 3 faux | concordant | identiques |
| 4.10 | 31 chapitres FR / 117 EN | comptage de chapitres non refait | non vérifié | seul le JSON l'affirme ; non contrôlé indépendamment |
| 4.11 | 5 textes faux distincts, 6 copies | non recompté | non vérifié | donnée du JSON |

**Non couvert :** Le comptage des chapitres et scènes (Monte-Cristo 31/117, Roméo 24/24, Crime 39/40) n'a pas été refait. La détection de langue n'a pas été rejouée ; les 3 faux du corpus vérifié sont établis par leur page de titre. Le réseau Gutenberg (503, retry-after 21600) n'a pas été retesté.

## 2.5 OCR — le seuil des textes courts ([fiche](rapport-ocr-seuil.md))

**Chiffres-clés : 645 documents, 0 ≥ 50 car., 520 à 0, 605 sources pdf**. Les 645 lignes de
`reocr-0.jsonl` + `reocr-1.jsonl` redonnent **1 909 caractères, maximum 48, 520 à zéro, aucun
au-dessus de 50** ; la distribution 44 / 55 / 7 / 19 est exacte. Les 947 sources existent, les
617 empreintes MD5 uniques et 28 doublons sont exacts. **605** est le nombre de documents de
**source `pdf`** ; **611** fichiers ont un basename `f*.pdf` (6 viennent de la bibliothèque).


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 5.1 | 645 | lignes de reocr-0.jsonl + reocr-1.jsonl | concordant | 645 |
| 5.2 | 0 | maximum des car_total | concordant | 0 ; maximum 48 |
| 5.3 | 520 | comptage des car_total == 0 | concordant | 520 |
| 5.4 | 44 / 55 / 7 / 19 | reclassement des car_total | concordant | 1–9 : 44 ; 10–19 : 55 ; 20–29 : 7 ; 30–49 : 19 |
| 5.5 | 1 909 car. ; max 48 | somme et maximum des car_total | concordant | 1 909 ; 48 |
| 5.6 | 605 | comptage de source == pdf dans classification.jsonl | concordant | 605 |
| 5.7 | 617 uniques ; 28 doublons | recomptage de work/ocr-seuil/dedup.json | concordant | 617 ; 28 |
| 5.8 | 947/947 fichiers présents | os.path.exists sur les 947 chemins de classification.jsonl | concordant | 947/947 |
| 5.9 | 1 266 pages ; 628 documents à 1 page | somme des pages de classification.jsonl | concordant | 1 266 ; 628 |
| 5.10 | 645 + 211 + 91 = 947 | comptage des trois classes | concordant | 645 + 211 + 91 = 947 |
| 5.11 | 28 documents, 51–148 car., 2 496 car., 18 ≤ 100 | recomptage de reocr-succes.jsonl | concordant | 28 ; 51–148 ; 2 496 ; 18 |
| 5.12 | 1 232 lignes | wc -l work/dossier-vivant/ocr-index.jsonl | concordant | 1 232 |
| 5.13 | 605 f*.pdf | comptage des basenames f*.pdf du lot | concordant (nuance) | 611 basenames f*.pdf : 605 de source pdf + 6 importés de la bibliothèque |
| 5.14 | 457,4 s ; 0,71 s/document | non refait ; 457,4 / 645 = 0,709 | non vérifié | arithmétique cohérente, exécution non refaite |

**Nuance de libellé :** « 605 f*.pdf » désigne 605 documents de source `pdf` ; 611 fichiers ont un basename f*.pdf (6 viennent de la bibliothèque, ce que la fiche dit par ailleurs §2). Aucun chiffre faux, mais la parenthèse « les f*.pdf » est ambiguë.

**Non couvert :** Le ré-OCR des 645 documents (457 s) n'a pas été refait ; les textes et les car_total viennent des JSONL produits le 01/12. La fidélité (WER) n'est pas mesurée, comme la fiche le dit déjà. Le classement pdfinfo parallèle (1 faux « sans pages ») n'a pas été rejoué.

## 2.6 Banc RAG à gold de contenu ([fiche](rapport-banc-rag-contenu.md))

**Chiffres-clés : retrieval@3 100 %, réponse@1 84 %, fidélité@1 96 %, 2/2 refus**. Le recomptage
des 25 questions redonne **25/25, 21/25, 24/25 et 2/2** ; BM25 96 %, titre 88 %, fusion auteur
92 %, passage-preuve 88 %, citation 84 % sont exacts. Les 3 répétitions donnent la même classe
pour les 25 questions. Le run LLM complet n'a pas été rejoué.


| # | chiffre annoncé | méthode de vérification | résultat | écart |
|---|---|---|---|---|
| 6.1 | 100 % (25/25) | recomptage des 25 questions : rangs.fusion ≤ 3 | concordant | 25/25 |
| 6.2 | 84 % (21/25) | classe == juste sur la première répétition | concordant | 21/25 |
| 6.3 | 96 % (24/25) | fidelite == true sur la première répétition | concordant | 24/25 |
| 6.4 | 2/2 refus | les deux négatifs refusés aux 3 répétitions | concordant | 2/2 |
| 6.5 | 25 questions sur 25 documents distincts | comptage des doc_id et relpath distincts | concordant | 25 et 25 |
| 6.6 | BM25 96 % ; titre 88 % ; fusion auteur 92 % | recomptage rangs ≤ 3 | concordant | 24/25 ; 22/25 ; 23/25 |
| 6.7 | passage@1 100 % ; passage-preuve 88 % ; preuve_top 88 % | recomptage des booléens | concordant | 25/25 ; 22/25 ; 22/25 |
| 6.8 | 84 % (21/25) | cite_gold sur la première répétition | concordant | 21/25 |
| 6.9 | 602 ms | moyenne des ms de la première répétition | concordant | 601,8 ms ; les 3 répétitions donnent 442,9 ms (les suivantes sont plus rapides) |
| 6.10 | même classe pour les 25 questions | aucune question à classes mixtes | concordant | 0 question mixte |
| 6.11 | 95,5 % (21/22) | 21 fidèles sur 22 non-refusés | concordant | 0,9545 |
| 6.12 | Q3, Q18, Q25 justes non citées | recomptage des justes avec cite_gold == false | concordant | Q3, Q18, Q25 |
| 6.13 | 46,8 s | non stocké dans le JSON | non vérifié | la somme des 75 temps de réponse est 33,2 s ; l'écart n'est pas documenté dans le JSON |

**Non couvert :** Le run LLM complet (25 × 3 + 2 × 3 appels, serveur 3 B) n'a pas été rejoué ; les métriques sont recalculées depuis les réponses stockées. La vérité externe des golds et la qualité du découpage de passage ne sont pas vérifiées. Le temps total de 46,8 s n'est pas dans le JSON et n'a pas été reproduit.

## 3. Les écarts, nommés

**Discordance interne (1).**

1. **A6.2, table dérivée du 30B — facteur 48.** La ligne « activations » donne **12 288 o par
   jeton** et **113,2 Mo par passe de 192 jetons**. Or 12 288 × 192 = **2,36 Mo**, pas 113,2 Mo :
   le premier chiffre est **par couche**, le second somme **48 couches**. Le total de passe
   (113 246 208 o, 0,61 % du fichier) et le seuil d'amortissement de 31 461 jetons sont justes ;
   c'est la colonne « par jeton » qui devrait dire **589 824 o** (ou « par couche »). La conclusion
   — les activations sont négligeables devant les experts — n'est pas affectée.

**Nuances de libellé (2).**

2. **OCR, « 605 `f*.pdf` ».** 605 est le nombre de documents de **source `pdf`** ; **611** fichiers
   ont un basename `f*.pdf` (6 importés de la bibliothèque, que la fiche mentionne §2). Le chiffre
   de 605 est juste pour la source ; la parenthèse « les `f*.pdf` » est ambiguë.
3. **Palier 1, verbatim du 34 M.** Le tableau §3 affiche « esta dome… » pour le greedy du 34 M :
   le « est » est le dernier mot du prompt, pas un octet généré. Les 50 octets générés commencent
   à « a dome… ». Aucune incidence sur les taux V14, calculés sur les 50 octets générés.

**Observation JSON (1).**

4. **A6.2, granularité des champs `par_couche`.** Le JSON donne `par_couche_octets_min` = 343 306
   et `max` = 345 826 (par **joint**), alors que la moyenne 691 337 et les bornes de la fiche
   (689 117–691 613) sont par **couche** (deux joints). Mêmes données, deux granularités : aucun
   compte faux, mais les noms de champs induisent en erreur.

## 4. Ce que la vérification ne couvre pas

- **Génération du palier 1 (368 s)** : non rejouée ; l'audit vérifie les textes, les comptes, les
  sidecars et la reproductibilité de la référence, pas la reproductibilité du 73 M lui-même.
- **Ré-OCR (457 s)** : non refait ; les 645 textes et leurs longueurs viennent des JSONL du 01/12.
  La fidélité (WER) n'est pas mesurée.
- **Run RAG complet (serveur 3 B)** : non rejoué ; les métriques sont recalculées depuis les
  réponses stockées. La vérité externe des golds et la qualité du découpage de passage ne sont pas
  vérifiées. Le temps total de 46,8 s n'est pas dans le JSON (la somme des 75 temps de réponse est
  33,2 s ; l'écart n'est pas documenté).
- **30B** : la table des tenseurs GGUF n'a pas été reparcourue (l'expert moyen de 2 857 000 o reste
  dérivé) ; la passe experts de 10,11 s n'a pas été rejouée ; le débit de 7 Go/s n'est pas vérifié.
- **Parité numpy ↔ torch du 73 M** : non vérifiable, `torch` absent ; seule celle du 34 M est
  enregistrée (64/64 octets identiques, sur pièces).
- **Chapitres et langues des livres** : le comptage des chapitres (Monte-Cristo 31/117, Roméo 24/24,
  Crime 39/40) n'a pas été refait ; la détection de langue n'a pas été rejouée, mais les 3 faux du
  corpus vérifié sont établis par leur page de titre.
- **Jugements manuels** : le **0/3 de cohérence** du palier 1 reste un jugement humain, non
  reproductible ; les textes sont présents et le jugement leur est cohérent.
- **Réseau** : le 503 de Gutenberg n'a pas été retesté.
- **Autre machine** : la porte N2 reste locale à Hauru (`work/` et `data/` gitignorés).

## 5. Commandes de reproduction contrôlées

| commande | état |
|---|---|
| `tools/porte-n2.sh --json …` | **exécutée** (26,7 s, code 0) ; `--help` OK |
| `work/flux-a6.2/depouille.py` | **exécutée** (7,3 s) ; `mesures.json` identique à l'octet |
| passe C `drave --trace-flux` | **exécutée** (9,6 s, 16 592 092 o) |
| `work/palier1-banc/banc.py --help` | OK ; génération non rejouée |
| `work/palier1-banc/merge.py` | exécuté par erreur sans `--help` : JSON réécrit **identique** (aucun diff git) |
| `work/livres_paralleles/{extraire,analyser,controler}… --help` | OK ; `sqlite3` présent |
| `work/ocr-seuil/reocr.py --help` | OK ; ré-OCR non rejoué ; autres scripts `py_compile` OK |
| `tools/banc_rag_contenu.py --help` | OK ; run complet non rejoué |
| `tools/drvm_infere.py --help` | OK |
| `bash -n` sur `mesure_flux.sh`, `repetitions.sh`, `porte-n2.sh` | OK |

## 6. Fichiers

- [`verification-croisee.json`](verification-croisee.json) — les 78 contrôles, les statuts, les
  écarts et les limites.
- `work/verification-croisee/` — traces et journaux de la vérification : `verif.drvf` (16 592 092 o),
  `porte-n2.json`, `porte-n2.log`, `flux.log`, `flux.temps`, `depouille.log`,
  `mesures-avant.json`.
- Aucun fichier de `docs/pilotage/`, `AGENTS.md` ou `journal/` n'a été touché ; aucun commit.
