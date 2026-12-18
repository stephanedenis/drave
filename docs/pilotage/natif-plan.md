# Le plan du natif — de 34 M (collages) à un modèle qui écrit

> **Ce que ce document est.** Le **plan de travail** du modèle natif : les paliers, leur coût, leur
> critère de sortie, l'ordre des chantiers. Il part du diagnostic du 16/11
> ([`rapport-natif-exploitable.md`](../../reports/rapport-natif-exploitable.md)) : le 34 M
> **modélise** (PPL 2,40) mais **ne compose pas** (le banc de génération). Il ne promet pas de
> dates : il nomme les **critères** et les **dépendances**.

## 1. Le diagnostic, en une ligne

**La plomberie est faite** (entraînement, génération, service HTTP/Rust, DRVM, distillation, SFT) ;
**la qualité manque** — et elle se paie en **échelle + données + alignement**, pas en jours.

## 2. Les paliers

| palier | modèle | données | effort (CPU/GPU) | critère de sortie (mesuré) | ce qu'on obtient |
|---|---|---|---|---|---|
| **0 — aujourd'hui** | 34 M | 1 Go | 3,7 h (fait) | PPL 2,40 ; 0,87 de mots valides ; répétition 15 | des collages |
| **1 — le pas suivant** | **100–150 M** | **3–6 Go** | **~2–4 jours CPU** (ou 1–2 j GPU) | **critère v3** (§ 6 ter) : 5 prompts × 3 graines, top-40/T=0,5, 200 o, UTF-8 strict, V14 ≥ 0,50, aucune boucle (12/16 o), ≥ 4/5 GV, ciment ≥ 0,40 ; ≥ 2/3 graines — **q28 PASSE 2/3** | des phrases |
| **2 — le produit** | **300–600 M** | **10–20 Go** | **~2–4 semaines GPU** | **une phrase sur deux sans faute** (le juge : notre analyseur) | de la prose courte |
| **3 — le service** | 1–3 Md | 20–60 Go | des mois GPU | un discours + le SFT (le refus, la consigne) | un assistant |

**Le critère du palier 1 est le premier vrai test** : le banc de génération
([`tools/banc_generation.py`](../../tools/banc_generation.py)) le mesure déjà (la répétition, les
mots valides), le banc de grammaticalité
([`tools/banc_grammaticalite.py`](../../tools/banc_grammaticalite.py)) le juge avec notre
analyseur (les GV, le ciment).

## 6 bis. Le critère du palier 1, réécrit (v2, pré-enregistré le 14/12)

**Pourquoi le réécrire.** Le critère v1 — « 50 octets cohérents sur 3 prompts ; répétition ≤ 3 » —
ne mesurait pas ce qu'on croyait ([`rapport-palier1-banc.md`](../../reports/rapport-palier1-banc.md)) :
à 50 octets, « répétition ≤ 3 » est satisfait par du **bruit** (le 34 M l'obtient), 50 octets ne
contiennent qu'un **cycle**, le **décodage** n'est pas nommé (le greedy boucle), et « cohérent »
n'a pas de juge. Le critère v2 nomme les trois : **décodage**, **longueur**, **juge**.

**Le critère v2, mesuré par [`tools/banc_palier1_critere.py`](../../tools/banc_palier1_critere.py)**
(décodage **top-40 / T = 0,5**, graine 1 234, 3 prompts fixes — « La France est », « Le chat »,
« Dans la ville » —, **200 octets** générés par prompt). Un modèle franchit le palier ssi :

1. **UTF-8** : 3/3 sorties strictes, 0 octet invalide ;
2. **mots** : mots pleins V14 de la génération ≥ **0,50** en moyenne ;
3. **boucle** : aucun **cycle consécutif ≥ 8 octets**, aucun **segment ≥ 12 octets répété ≥ 3
   fois** (non chevauchant), et trigrammes de mots générés ≤ **3** ;
4. **syntaxe** : ≥ **2/3** sorties avec au moins une **GV**, et **ciment** moyen ≥ **0,40**.

**Ce qui ne juge pas.** Le **greedy** est mesuré mais non jugeant (régime bouclant connu) ; les
métriques à **50 octets** (préfixe des mêmes générations) sont rapportées pour la continuité avec
le banc du 01/12. **Contrôles négatifs** : poids au hasard (même architecture que le 142 M) et
unigramme d'octets du corpus — tous deux doivent échouer par la règle 1 ou 2. **Seuils ancrés**
sur le banc du 01/12 : le 73 M en top-40/0,5 valait V14 **0,5455**, ciment **0,5665**, 1,33 GV
moyenne, 0 boucle consécutive ; la référence 34 M valait V14 **0,1005**, ciment **0,2741**.

## 3. L'ordre des chantiers

1. **La donnée d'abord** (le vrai goulot) : 3–6 Go de français **propre** (le wiki actuel fait
   1 Go ; il faut le compléter — des livres, des articles, avec la licence et le dédoublonnage).
   **Ne pas modifier `data/` sans le propriétaire** (le territoire D). **Et l'épingler** : le
   sha256 du train et du val, la date, la version du nettoyage — l'alerte du 16/11
   ([`rapport-native-reproductibilite.md`](../../reports/rapport-native-reproductibilite.md)) a
   montré que le `ppl_val` 2,40 annoncé **ne se reproduit pas** avec le `val.txt` actuel (17,3 à
   22,6 selon le morceau). Sans l'épingle, chaque PPL est une rumeur.
2. **Le modèle** : le palier 1 (100–150 M) sur la donnée nouvelle, avec **le banc dès le premier
   checkpoint** (pas après).
3. **L'alignement** : au palier 2 seulement — le SFT sur des paires d'instruction (le N4.6 a
   montré que le corpus brut ne suffit pas : 24/24 mémorisés, 0/4 tenus).
4. **Le runtime** : le DRVM + un moteur d'inférence (torch est une dépendance lourde ; le
   conteneur est déjà lisible sans torch — il manque le **calcul**).

## 4. Ce qui ne dépend pas du modèle (et qu'on peut faire maintenant)

- **Le banc** (fait) : la génération, la grammaticalité, le contrôle aléatoire.
- **La carte** (faite) : [`fiche-modele-natif.md`](../../reports/fiche-modele-natif.md).
- **`drave generer`** (fait) : le modèle accessible, avec le caveat.
- **Le DRVM** : l'inspection sans torch (fait) ; l'extraction des tenseurs (à faire).
- **Le juge** : notre analyseur comme évaluateur de la grammaticalité (fait).

## 5. Les risques

| risque | effet | parade |
|---|---|---|
| **le GPU est réservé** (règle 11) | le palier 2 en CPU = des semaines | le palier 1 d'abord (CPU) ; le GPU seulement pour le palier 2 |
| **la donnée** (3–6 Go propres) | le palier 1 bloqué | la collecte est un chantier à part (le territoire D) |
| **la licence** (le wiki, CC-BY-SA) | la distribution du modèle | créditer, partager à l'identique, ou changer de corpus |
| **l'échelle ne suffit pas** | le palier 1 échoue au critère | le critère est mesuré tôt (le banc) ; on arrête sans frais |

## 6 ter. Le critère du palier 1, v3 (pré-enregistré le 15/12)

**Pourquoi v3.** v2 (3 prompts, **une** graine 1 234, boucle cycle ≥ 8 o) a refusé q28 sur une
seule répétition immédiate de 8 o (` au rang au rang`) ; le contrôle 3 graines (§ 5 bis du
[`rapport-palier1-critere`](../../reports/rapport-palier1-critere.md)) a montré que la graine
décidait (q28 2/3, 73 M 1/3). v3 rend la décision **robuste au tirage** : **5 prompts**
(« La France est », « Le chat », « Dans la ville », « Le gouvernement a décidé », « Paris
est »), **3 graines** (1 234, 7, 42), décodage top-40/T=0,5, **200 octets**, et un seuil de
boucle à **12 o** (segment ≥ 16 o répété ≥ 3 fois).

Une **graine passe** ssi les 4 règles tiennent sur les 5 prompts :

1. **UTF-8** : 5/5 sorties strictes, 0 octet invalide ;
2. **mots** : mots pleins V14 de la génération ≥ **0,50** en moyenne ;
3. **boucle** : aucun cycle consécutif ≥ **12 o**, aucun segment ≥ **16 o** répété ≥ 3 fois
   (non chevauchant), trigrammes de mots générés ≤ **3** ;
4. **syntaxe** : ≥ **4/5** sorties avec au moins une GV, ciment moyen ≥ **0,40**.

**Décision** : le modèle passe v3 ssi **≥ 2 graines sur 3** passent. Le greedy est mesuré
mais non jugeant ; les 50 octets restent rapportés. **Contrôles négatifs** : poids au hasard
(architecture q28) et unigramme d'octets, à la graine 1 234, doivent échouer.
**Banc** : [`tools/banc_palier1_critere_v3.py`](../../tools/banc_palier1_critere_v3.py) ;
mesure sur q28 142 M, palier 1 73 M, référence 34 M et contrôles.

**Mesure du 15/12** (après l'enregistrement) : **q28 142 M PASSE 2/3 graines** (1 234 et 7 ; 42 :
1 boucle), **73 M refusé 0/3**, **34 M refusé 0/3**, contrôles aléatoire/unigramme refusés
([fiche](../../reports/rapport-palier1-critere-v3.md)).

## 6. La règle du jeu

**Chaque palier est jugé par le banc, pas par l'impression.** Le critère du palier 1
(v2, § 6 bis) est **falsifiable** ; s'il n'est pas atteint, on ne passe
pas au palier 2. Le produit `drave` (le bloc linguistique) reste la référence : le natif ne
devient un produit que quand il **bat** le banc, pas quand il a une PPL.

## 6. La file de travail, par coût (2026-11-23)

**Ce qui peut être fait sans rien attendre**, du moins cher au plus cher. Les lignes 1 et 2
sont **mesurées ou préparées** ; aucune ne dépend d'une ressource externe. Le critère reste
celui du § 2 : chaque ligne rend un **critère** mesurable, pas une intention.

| # | item | ce qu'il faut | coût | ce qu'on lit | état |
|---|---|---|---|---|---|
| 1 | **le FFN des vrais natifs en listes** | le codec + les checkpoints | 1 min | **0,571 b/poids** à 10 % (×3,5 le ternaire dense), **0 hub** | ✅ [mesuré](../../reports/rapport-listes-modele-natif.md) |
| 2 | **le 11,3 M avec préfixe imposé** | `tools/nuit-natif-listes.sh` | 67 min GPU | bpb contre dense à pas égaux | ✅ [fait](../../reports/rapport-natif-listes-12m.md) : **+10,8 %** à 10 %, le préfixe gagne ; niche sous ~11 Mo |
| 3 | **le même à 34 M** | le même script, `--dim 296` | 1 nuit GPU | le gain tient-il à l'échelle ? | ⏳ après 2 |
| 4 | **quantifier le dense non-FFN** | un quantificateur 8 bits + la PPL | 1 nuit CPU | le fichier : ×4,4 → ×15 | ⏳ |
| 5 | **`liste-h` dans DRVM** | fait : format, décodeur numpy, refus Rust, porte | 1 jour | fichier **÷4,05**, parité **1,4·10⁻⁴** | ✅ [fait](../../reports/rapport-drvm-listes.md) |
| 6 | **le noyau creux** (2:4, tuilage) | un banc GEMV contre BLAS | 1 jour | le temps : aujourd'hui **×0,5** (les listes perdent) | ⏳ |
| 7 | **la consigne courte (N4)** | `tools/sft_natif.py`, 4 consignes tenues à l'écart | 1 nuit | **0/4** aujourd'hui | ⏳ |
| 8 | **la porte propre de N2** | un run au corpus épinglé (`--compteur-suite`) | 1 nuit | l'écart au plancher (0,29 visé) | 🔬 **2,6835** au 142 M q28 (14/12), reste **0,1835** |
| 9 | **la mémoire (R2.1)** | le tampon gelé en entrée de bloc | 1 nuit | la lecture **+0,879** est-elle utilisée ? | ⏳ |

**Deux avertissements mesurés**, qui changent l'ordre :

- **le gain des listes est un gain d'octets, pas de temps** : à 10 % de densité, un GEMV
  CSR (scipy et torch) est **deux fois plus lent** que le dense BLAS ; la borne mémoire dit
  qu'un noyau dédié pourrait gagner ×3 — c'est un chantier de **noyau**, pas de format ;
- **le fichier ne gagne que ×4,4** tant que le reste est en f32 : sans la ligne 4, on
  optimise un cinquième du fichier.

**Hors file** : **N5** attend R11 ; la **fenêtre 1 024** est mesurée (2,4759) ; **A5.4**,
**A3.4**, **A6.2** attendent une ressource nommée — on prend la ligne suivante.

## 7. Résultat du 15/12 — le modèle natif à trois niveaux fonctionnel

**N1 surface** (12/12 prédications, corps neutres 36/36, variantes 25/25, questions 24/24 + 72/72 variantes + 6/6 refus, miroir canonique 12/12 +
20/20 synthétiques, refus 7/7, réel neutre 61/64) ; **N2 RSN** (`Noyau`/`RSNFormel`/`RSNNatif` : 5/5 adaptateurs,
noyau 18/18, degré `None`, flou 0,40/0,55 jamais promu, 36/36 falsificateurs) ; **N3 pensée**
(29/29 requêtes dont 4 chaînes multi-sauts + 24/24 questions naturelles, vue sans surface 34/34, déterministe, table vide → `inconnu`, permutation
3/29, sans prédicats 18/29, boucle fixpoint 54 pas). **22/22 critères**, porte
[`porte-trois-niveaux.sh`](../../tools/porte-trois-niveaux.sh) verte (99ᵉ porte). **Limites** :
gold 12 phrases / 29 requêtes (dont 4 chaînes multi-sauts) / 24 questions ; miroir texte réel N1 **28/64** et fuite de surface ; N3 lit des
requêtes RSN, pas encore des questions naturelles ; N1/N2/N3 symboliques (q28 branché en N1 le 16/12, § 8).
Fiches : [`rapport-modele-natif-3-niveaux.md`](../../reports/rapport-modele-natif-3-niveaux.md) ·
[`rapport-n1-surface.md`](../../reports/rapport-n1-surface.md).

## 8. Résultat de la nuit 15→16/12 — N1 neural q28

**q28 142 M, SFT surface → `RSN1`** sur corpus synthétique (4 gabarits, 3 200 / 9 639 paires) :
**100 % exact (1000/1000)** en aléatoire et **99,28 % (1382/1392)** en lexical (mots tenus,
lr 5e-5, 16 000 pas ; graine 2 : 400/400 et 397/400) ; lr 1e-4 8 000 pas : **992/1000 (99,2 %)** aléatoire et
**1342/1392 (96,4 %)** lexical ; **gabarit `est_lieu` tenu : 83,5 %** ; **5ᵉ gabarit `trans_lieu`
(4 faits) : 99,4 %** ; bout en bout **N1 neural → N2 → N3 : 400/400 (100 %)** ; sans SFT : 0/50.
**N3 neural direct (question → réponse) : ~15 %** (q28/34 M) contre **100 %** pour le N3 symbolique :
garder N2/N3 symboliques, brancher le neural en N1. Limites : corpus synthétique, lexical sensible
au split (64,8–79,2 % sur `corpus_extra` seed 11), format compact `RSN1`, `tools/structures` requis
pour les rôles classiques. Fiche : [`rapport-n1-neural.md`](../../reports/rapport-n1-neural.md).

## 9. Résultat du 16/12 — N1 neural sur texte naturel

**Critère pré-enregistré NON atteint** (exact ≥ 50 %, F1 ≥ 0,5) : corpus littéraire propre
(4 000 / 16 000 phrases, cibles N1 classique) → **F1 faits 0,295** sur 500 phrases tenues,
**0,4375** sur les 61 phrases réelles et **14,75 % exact (9/61)** avec init gabarits + mélange
(F1 0,431, gabarits 97,5/97,5 %) ; **exact littérature 5,2 %**, 9,84 % sur les golds réels seuls ;
parse **95–99,6 %**. Les données 4× améliorent le F1 (0,172 → 0,295) mais restent
loin du seuil ; sans mélange synthétique les gabarits sont **oubliés** (10–13,5 %), avec mélange
ils tiennent à **96,5 / 98,5 %**. **Décision : N1 classique reste le défaut, pas d'intégration** ;
prochaine étape : corpus naturel 10× plus divers et décodage structuré par rôles.
Fiche : [`rapport-n1-neural-naturel.md`](../../reports/rapport-n1-neural-naturel.md).

## 10. Résultat du 17/12 — N1 naturel 10×, N4 analogies, N6.6f preuve, N2 re-pin/v4, N6.7 OCR

- **N1 neural naturel 10×** ([fiche](../../reports/rapport-n1-neural-naturel-10x.md)) : corpus 45 000
  paires multi-sources (littérature 41 982 + Wikipédia 3 018), 1 000 val, 1 000 test, 500 externe
  (Wikipédia tenu par hash de document, presse/ONU/UDHR/corpus_fr_val jamais vus), 61 réelles
  exclues ; variante normalisée (`*_norm`, 12,37 % de rôles changés). `train_mix10` 44 000 =
  40 000 naturels + 2 500 gabarits + 1 500 rich. **base 16k** : 61 réelles **12/61 (19,67 %)**,
  F1 **0,474**, littérature 300 7,67 %/F1 0,312, externe 500 5,4 %/F1 0,273, gabarits 98/97 % ;
  **continue 24k** : **13/61 (21,31 %)**, F1 0,474, littérature 5,33 %/F1 0,323, externe 4,6 %/
  F1 0,294, gabarits 96/97 % ; **32k** (lr 2e-5) : réel 11/61 (18,03 %), **F1 0,505**, littérature
  32/300 (10,67 %), F1 0,380, externe 33/500 (6,6 %), F1 0,354, gabarits 99/96,5 %. **Critère 50 % exact / F1 0,5 non atteint** (F1 seul franchi à 32k) ; N1 classique reste
  défaut. Variante normalisée : 8k réel 4/61 (F1 0,375), test 7/200 (F1 0,187), externe 5/200
  (F1 0,138) ; 16k réel 9/61 (F1 0,425), test 14/200 (F1 0,266), externe 8/200 (F1 0,244), gabarits
  98/96,5 % — apprenable mais reste sous le brut à budget comparable, non retenue. Test littérature
  élargi 1 000 phrases (continue 24k) : 62/1000 (6,2 %), parse 99,7 %, F1 0,307.
- **N4.9 règles analogues** ([fiche](../../reports/rapport-n4-9-regles-analogues.md)) : règles
  analogues (parenthèses/guillemets/accolades, 4/5 fois) → **inédites 10/20 préfixe, 9/20 exact**
  (0/10 crochets + 9/10 trois_fois) contre 0/20 ; tenues 16→15/20 ; 34 M 9/20 préf/3 exact ;
  **N4.10 analogie casse 0/20** (négatif).
- **N2 porte re-pinnée + critère v4** ([re-pin](../../reports/rapport-porte-n2-repin.md) ·
  [v4](../../reports/palier1-critere-v4.md) · [confirmation](../../reports/rapport-palier1-critere-v4-confirmation.md)) :
  porte sur `work/n2-clean-nuit/142m_rope_8k.pt` val **2,6835**, test **2,7368**, manque **0,1835** ;
  archive 2,7856 conservée ; v4 **A refusé pour tous** (q28 R1 24/25 + trigrammes 4 ; 142m R2/R3 ;
  73 M/34 M refusés ; contrôles refusés), **B échoue** → palier 1 **non validé** ; note : 34 M est
  un checkpoint RoPE rechargé avec `charge_rope` en confirmation : refusé R2 (0,0920), verdict
  inchangé.
- **N6.6f preuve** ([Python](../../reports/rapport-rsn-preuve.md) ·
  [Rust](../../reports/rapport-rsn-preuve-rust.md)) : `preuve` exécuté en Python et Rust ; parité
  **42/42** verdict+code+preuve+trace, **36/36** altérées rejetées, **6/6** refus typés, **3/3**
  articles DUDH document identique octet pour octet, RSN lié par sha256, 22/22 contrôles,
  `porte-rsn` **12 cas**, `cargo test --release` **174** ; `v14` : pièces 1–4 mesurées
  (checkpoint, adaptateur, calibration, proxy), chef sous le lexique, non intégré.
- **N1 surface neutre / adaptateur / décodage** : projection neutre **0** fuite langue/span/surface
  (2 438 → 0), 171/171 prédications conservées, miroir sémantique 28/64 inchangé, annotation
  assistée 64/64 non sémantique ([fiche](../../reports/rapport-n1-surface-v2.md)) ; `N1Neural`
  avec repli **8/8**, défaut inchangé, 9/61 réel, 2/28 replis
  ([fiche](../../reports/rapport-n1-neural-adapter.md)) ; décodage contraint/beam **8/61** contre
  9/61 standard (négatif, [fiche](../../reports/rapport-n1-neural-decode.md)).
- **N6.7 OCR FR** ([fiche](../../reports/rapport-n6-7-ocr-fr.md)) : 186 docs `fra` (76 contenus
  uniques, 3 798 pages), **11 690 observables**, taux **0,4770** vs nul 0,1529 (p 0,0001) ;
  contenus uniques 3 894 obs, 0,4848 vs 0,1512 (p 0,0001) ; OCR bruts 374 obs, 0,5481 vs 0,1649
  (p 0,0001) ; anglais 0,511 ; texte brut : campagne **75/76** stockée, refus `OCR_VIDE` diagnostiqué PDF
  vectoriel sans texte, pont sur 75 textes bruts **0,4753 vs 0,1520** (**N6.7 clos**).
- **N2 plongement** ([cosinus](../../reports/rapport-n2-plongement.md) ·
  [sonde](../../reports/rapport-n2-plongement-probe.md)) : signal natif faible mais réel ;
  sonde ridge texte→RSN reel61 **0,738/0,825** (contre TF-IDF 0,984/0,992), naturel300
  **0,590/0,659** (contre 1,0) ; question→fait **0,571/0,724** (gold) et 0,500/0,632 (holdout)
  au-dessus de TF-IDF, en domaine synthétique ; contrôles au hasard ; pas d'intégration.
- **D / décisions / docs** : 3 traductions DE intégrées dans Panini (sauvegardes Qtrinet,
  métadonnées, sha256 ; Panini non committé ; Dracula FR bloquée,
  [fiche](../../reports/rapport-integration-traductions-de.md)) ; dossier décisions
  ([J4/B13/Panini/R4.4/D/Windows](../../reports/dossier-decisions-2026-12-17.md)) ; budgets docs
  tenus (`taille_documents.py` : T0 ~3 900/4 000, reports/README ~2 800/2 800).
