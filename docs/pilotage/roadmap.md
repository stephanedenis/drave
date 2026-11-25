# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, quatre chantiers

> **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N) et le **lecteur** (R).
> L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
> contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
>
> **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
> [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
> [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
> dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
> [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).

## Comment lire cette roadmap

- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infra absente.
- **Le carpe diem** : un chantier est **[fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md)** quand il est **mesuré**, **écrit** (fiche + docs) et
  **committé** ; tant qu'il ne l'est pas, il reste dans la liste.
- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
  suivante. La file d'attente n'existe pas : il y a toujours un chantier non bloqué à faire avancer.
- **Un seul plan, quatre chantiers** : les **deux programmes de la vision** (moteur, intelligence) se découpent en
  **A** (moteur), **B** (intelligence), **N** (natif) et **R** (lecteur). A et B sont l'existant ; N est la ligne
  native ; R est la **nouvelle ligne lecteur**, qui donne une cible mesurable aux deux autres. On [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md) **un**
  chantier, pas le document entier.

## En un coup d'œil

| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** ; **A5.4 : étude faite, M0/M1 hors rig** ; **A6.2 mesuré** (MoE 18 Go : 17,3 Go lus = le **chargement**, pas les experts ; il manque le **flux**) ; **la coalescence** (24/11) : la **consolidation efférente** **÷886** adresses et **÷355** octets, exacte ([fiche](../../reports/rapport-consolidation-efferente.md)) ; le joint exact **÷2 sans perte**, les **adresses voisines ×5,73** à ÷2 ([fiche](../../reports/rapport-coalescence-flux.md)) ; **map-fold** (24/11) : pull si S<D, push si D<S, le FPGA est borné par les événements ([fiche](../../reports/rapport-map-fold-afferent.md)) ; **impulsions** (24/11) : 8 bits **26,86** contre **27,52**, une impulsion/cycle **2 412**, sans sync **13 M** — la LUT + AGC + reset ([fiche](../../reports/rapport-impulsions-activation.md)) ; **SpikeGPT-216M** (25/11) : 10,3 % de spikes, 2 841/jeton, 3,5 Ko, PPL 201 — le préentraîné spike tourne ([fiche](../../reports/rapport-spikegpt-216m.md)) ; **Nord** (25/11) : 1,088B **458**, 618M **266**, 140M **415** ; zones **23,6/11,3/13,4 %**, frames **33/21/4,3 Ko** ; le 7B **sans poids** ([fiche](../../reports/rapport-gros-modeles-spikes.md)) ; **lot GPU** (25/11) : la tête **2-3×** la série et **14×** le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **A2.6 clos** (experts 7,0 Go/s, **clusters comptés**, **décision branchée** : VRAM/RAM/refus) ; A3.2/A3.3, A8.3c/d mesurés ; le [lot](../theorie/glossaire/entrees/lot.md) ne divise pas les lectures denses (+27 %) ; **les listes** (24-25/11) : le signe dense/creux suit le **pas** (bascule ~5,5e-4 ; à 1e-3 le dense **diverge**, −1,91 à 34 M), l'écart de longueur **+0,27 bpb** ; le format se justifie par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) | **A6.2** (le MoE 18,56 Go ; **le joint réel du graphe** : experts, hyper-connexions, frontières) ; **A5.4** (M0/M1, puis rig+ring) ; le lot ≥ 2 assumé ; les listes : le **noyau structuré** |
| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5 [corpus](../theorie/glossaire/entrees/corpus.md)**, **B12.10, B10.2bis et B11.10 closes** ; le **décodeur** est levé (objectif mot : 32,5 ; JW 26,7), le `z` reste ; **B13** (moteur de pensée) : state store v0 + **AC-3/alpha-bêta** + **[DRVF](../theorie/glossaire/entrees/drvf.md) `thought`** + **[banc](../theorie/glossaire/entrees/banc.md) anytime** + **opérateurs hétérogènes** + **nécessaire** + **labyrinthe** + **[porte](../theorie/glossaire/entrees/porte.md)** + **apprise** + **courbe** + **seule** + **stochastique** + **sto seule** + **ferme** + **minute** + **minute apprise** + **minute seule** + **minute entraînée** + **shaping** + **réseau** + **MLP** + **[professeur](../theorie/glossaire/entrees/professeur.md)** + **sans None** + **correction** + **audit** + **ouverte** + **graines** + **mobile** + **mobile graines** + **bruit** + **bouge** + **bouge graines** + **période** + **phase** + **phase graines** + **aléatoire** + **hasard** + **partielle** + **croyance** + **curiosité** + **observatrice** + **bruitée** + **votante** + **trois looks** + **bayésien** + **bayésien 2** + **vraisemblance** + **dérive** + **adaptative** + **glisse** + **rupture** + **alternance** + **chaotique** + **fréquent** + **rapide** + **limite** + **hasard 2** + **intra** + **asym** + **rare** + **très rare** + **ultra-rare** + **un look** + **look tardif** + **oubli** + **oubli fort** + **oubli total** + **seuil** + **seuil fin** + **seuil graines** + **bord** + **seuil bas** + **courbe** + **vérité** + **concurrentes** + **phase dans l'état** + **phase devinée** + **vote** + **cycle** + **courbe20** + **bord fin** + **gold 200** + **sous-ensembles** + **complexes** + **20 complexes** + **50 complexes** + **100 complexes** + **discours** + **anaphore** + **pièges anaphore** + **anaphore corrigée** + **pronoms objets** + **chaînes longues** + **rôles** + **hybride** + **sémantique** + **[plafond](../theorie/glossaire/entrees/plafond.md)** + **kappa** + **méta** + **pondéré** + **CV** + **CV graines** + **bilan anaphore**, **183/183 portes** (6 S fixés ; T132/T133 2/5) | B10.3 attend un **encodeur qui porte** ; **B13** : **gold neuronal** (POS **0,9415** ; **cascade vrai modèle** : syntagmes **0,6130**, tête **0,7574**, acte **1,0** ; **gold réel 432 : 0,9065 / 0,4598 / 0,5633 / 0,9954**) ; **politique DRVM/native** (cadenas 3, minimal 0, labyrinthe 2, porte 27 (200 sans)) ; **pragmatique neuronale 130 : acte 1,0, négation 1,0, modalité 0,9846, double sens 0,9769** ; elle qualifie ; **[DRVM](../theorie/glossaire/entrees/drvm.md)/native** (poids et tagger présents) ; **gold 432 réel true** ; **T132/T133** ; **gold B13** ; **porte 183/183** ; **minute 26 nœuds** ; **sto 5/5** ; **fenêtre solvable (BFS 228) mais non discriminante** (oracle 228, aveugle 215, 7B 238) ; **T1–T6 produit exploitable** ([bilan](../../reports/rapport-bilan-exploitable.md)) ; **U1 — les deux O(k²) bornés** (α **1,08**, 10 000 mots **0,82 s**, sorties identiques, [fiche](../../reports/rapport-performance-fix.md)) ; **U2–U3 · V1–V2 · V3** — **86/82/4** → **84/2**, tag ([bilan 2](../../reports/rapport-bilan-exploitable-2.md)) |
| **N — le natif** | DRVM, `drave-n0`, [distillation](../theorie/glossaire/entrees/distillation.md), usage, échelle | 🔬 N0/N1 mesurés ; **N0.3b close** ; **N0.1 6/6** ; N2.h : 3,0904 domaine, 3,85 hors dépôt ; **N2.ac (1 Go) : 3,49 / 6,03 / 8,34 — production** ; **200 k pas : val_fr 3,16, littérature 5,61, anglais 7,28, wikitext2 8,00** ; **fenêtre 1 024 : 2,4759 / 2,4373 au grand corpus — sous 2,5** ; porte propre **2,7856** ; **N3 couvert** (22 portes, inventaire ; deux conditions) ; N4 partiel | **N2** : **clôturée** le 03/11 11 h 25, la **fenêtre est la recette de production** ; **paire propre de distillation** (04/11) ; **corpus épinglé** (18/11), **150 M** (19/11 : v1 **2,844** / v2 **3,038**), **sélection** (`wiki_big` seul **7,2237** bat le mélange et le plein texte) ; **le corpus du palier 1 (résumés, 3,69 Go) — le run à époques égales** ; la **porte propre (0,29)** ; **N4** |
| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 **mesurés** ; **R0.4 et R0.5 closes (négatifs nommés)** ; **R1.2-1024 mesuré** (2,6256 à 1 000 o) ; **R4.1–R4.4 mesurées** (4/5 familles ≥ 90 %) ; **R0.7 — bloc linguistique** (398 langues, 0,9687) ; **W2 — tagger 402/H50 : 402 0,9643 (+4,45), H50 0,8607 (+17,65), fermé 402 −1,55** ([fiche](../../reports/rapport-tagger-h50.md)) ; **W3 — matrice du tagger** ([fiche](../../reports/rapport-tagger-defaut.md)) ; **W5 — restitution v3 : gold S 144/144, cinq rôles 18/18, permutation 0/18 ; `--roles-v3` opt-in** ([fiche](../../reports/rapport-restitution-v3.md)) ; **T1–T6 — produit exploitable : installable, quickstart, JSON v2, performance, CLI 20/20** ([bilan](../../reports/rapport-bilan-exploitable.md)) ; **U1–U3, V1–V2, V3** ([bilan 2](../../reports/rapport-bilan-exploitable-2.md)) | **R4.4 close** ; **R1.1/R1.2 mesurées** (RoPE 3,2545, fenêtre −0,244) ; **`rope2048`** fini ; **J4 — l'or de rôles** (seconds cadres) ; **Panini** si les 26 signatures arrivent ; R2/R3 attendent N5/N4 |
| **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types, **56 tests** ; **19/19 verdicts `/paragraphes`** (11 acceptés, 8 exclus) **committés `389b99f`** ; le fait divers tranché (la tête du GN arrête le verbe) ; [fiche](../../reports/rapport-s-fait-divers.md). **v6** : h050/h053 et « si fort que » fermés, gold 60, **142/142** rôles, 55 tests ; **v5** : arbre parent/enfant, référents 294/371, page `/paragraphes`, gold 55 ; [les fiches](../../reports/rapport-s-fait-divers.md). | **la **migration `/` v7 faite** (324/369 à profondeur) ; la **rétro-traduction** (9/9, alignement à raffiner) ; les référents |
| **L — le bloc langue** | surface, heuristique CPU + neuronal, [contrat](../theorie/glossaire/entrees/contrat.md), cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0000 ; analyse heuristique (5 schémas) ; **contrat de substitution écrit** ([`contrat-bloc-langue.md`](../theorie/contrat-bloc-langue.md)) ; **frontière : script 1,0, langue 0,137 (libellés) / 0,9687 (texte long)** ; **porte des quatre modes : neuronal 0,9309/0,8226/0,8784 ; fusion 0,928/0,802/0,857** ; **fusion réparée par niveau : 0,9309/0,8226/0,8784/0,9954 (le max)** ([fiche](../../reports/rapport-pensee-fusion-reparee.md)) ; **corpus commun UDHR : 21 textes, 418/438 paires exactes (95,4 %), 20 écarts exclus** ([fiche](../../reports/rapport-corpus-commun.md)) ; **J3.1 retrieval à époque contrôlée : l'écriture domine (+0,609), l'époque ne pèse pas à écriture contrôlée (−0,034/siècle, p=0,19), le brut est un effet de composition (0,238 vs 0,427)** ([fiche](../../reports/rapport-retrieval-epoque.md)) ; **J3.2 généalogie à deux faces : Panini couvre 5/21 langues (200/210 paires « inconnues »), Glottolog 21/21 ; 154/154 paires hors script au hasard exact, le signal de famille vit dans 2-3 paires ; la face atomes n'est pas disponible (V14 3/21)** ([fiche](../../reports/rapport-genealogie-deux-faces.md)) ; **J7.1 retrieval par famille : 532 textes Panini (445 langues), top-1 famille 66,1 % (hasard 10,3 %) et sœur 26,1 % (hasard 2,5 %), hors écriture au hasard ; sœurs 0,619 vs familles différentes 0,0445 sur LANG_TREE 25 (13,9×, +0,448, p=0,002), nul sur l'échantillon 20 ; J3.1 reproduit** ([fiche](../../reports/rapport-retrieval-familles.md)) ; **J12.1 §334 : 655 lignes = 495 paires uniques (160 doublons, 7 auto-paires), 48 textes, 44 signatures ; H0 0,909139 / 0,906307 (488) ; date 0,258 seule, 0,0089 après topo (p=0,86) ; filiation à date fixe Δ=−0,166 (p=0,0005) mais Δ=−0,135 vs null −0,129 (p=0,335) à surface contrôlée ; 44 œuvres : filiation 61,4 % vs 50,0 % (Holm 0,128), époque 56,8 % vs 53,8 % (p=0,373), année intra-tradition R²=0,042 (Holm 0,034) ; v150 β date −0,006 ≠ +0,138** ([fiche](../../reports/rapport-panini-334.md)) | la **pragmatique neuronale** ; le **refus r353** ; la **signature V14 multilingue des 21 langues** (prochaine mesure de J3.2) |
| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** | **l'OCR est clos** ; **R1.1/R1.2** (N2), **A2.6** (A) |

**État au 15/11 (nuit).** Semaine 2 close ; tag `semaine-2-2026-11-20` sur `73edb3dd` ; [rapport](../../reports/rapport-semaine-2.md). **État au 14/11 07 h 10.** B13 : **POS 86,25 %**, **F1 0,7902**, attachement **238/239** (0,9958), **1 span (`g017`)** ; **183/183** ; contrat **v2** (v1 lue) ; restitution **v3** (gold S **144/144**) ; **84 portes, 81/3** (`indice`, `melange`, `sessions`) ; [fiche `s065`](../../reports/rapport-s065.md).
**N2** : la **loi de la fenêtre** à octets constants donne **3,2545 → 3,0107
→ 2,9950** (256/512/1 024 à 1 000 octets), **2,9449** à 2 000 pour 1 024, et la **2 048** s'arrête à
1 024 ; la **production** (N2.ac + RoPE 512) **bat les 200 k pas** (littérature 5,52, anglais 7,05,
wikitext2 7,90) ; le run **20 k** de la 2 048 finit à **2,6609** de PPL val ; la **fenêtre 1 024** passe **sous 2,5** au grand corpus (**2,4759 / 2,4373**), la porte **propre** reste **2,7856** ; **R1.1/R1.2** mesurées.
**S** : **54/55** types, **131/131** rôles, **47/47** compléments, gold **55**. **D/R/A** close (OCR
CEGEP **91 scans uniques**, 1 982 p).

**J3.2** : les deux faces ne mesurent pas le même objet — Panini §150 est une distance de tradition (3/655 paires inter-langues), sa fonction `lang_distance` couvre 5/21 langues (200/210 paires « inconnues »), Glottolog 21/21 ; 154/154 paires hors script au hasard exact, le signal de famille vit dans 2-3 paires ; la face atomes n'est pas disponible (V14 3/21) ([fiche](../../reports/rapport-genealogie-deux-faces.md)).

**J7.1** sépare la **sœur** de la **famille lointaine** : sur 532 textes Panini (445 langues, 1948), le top-1 est de la même famille **66,1 %** (hasard 10,3 %) et de la même branche **26,1 %** (hasard 2,5 %), mais **hors écriture tout est au hasard** ; sur les 25 langues LANG_TREE, les sœurs valent **0,619** contre **0,0445** pour les familles différentes (**13,9×**, coefficient **+0,448**, p=0,002, 11/11 langues positives), alors que l'échantillon 20 ne montre **aucun** contraste de sœur (0,058 vs 0,039, p=0,078). J3.1 est **reproduit à l'identique** (écart 0) ; son coefficient de famille (+0,056) était un **minorant** dilué. L'époque est mono-époque par construction (1948) ; le placebo de dates est nul et le seul bras daté (Bible) donne −0,034/siècle (p=0,19) contre +0,609 pour l'écriture ([fiche](../../reports/rapport-retrieval-familles.md)).

**J10.1 — le bilan du chantier.** **20 tâches sur 21** passent l'acceptation ; **5 timeouts**
(J1.2, J2.2, J3.1, J5.2, J8.1), dont **4 récupérés** par une acceptation verte ou le commit de la
tâche suivante, et **1 vrai échec** (J5.2, le tag absent). Le produit gagne **2 attachements**
(236 → 238 labels) et **+0,0369 de F1** (0,7533 → 0,7902), la POS ne bouge pas ; Panini est
**mesuré et borné** (table 14/14, corpus 418/438, retrieval J3.1, généalogie J3.2, familles
J7.1) ; la coordination N2/S/R/A est **datée**. La **clôture formelle** est faite en **J14.1** : sans refaire la passe, les trois rouges sont revérifiées et le tag `chantier-2026-11-14` est posé sur le dernier commit vert. Le détail — chiffres, décisions
D1–D20, rejets R1–R30, échecs, reste — est dans
[`rapport-bilan-chantier.md`](../../reports/rapport-bilan-chantier.md) + JSON.

**J11.1 — les exemples rejoués.** Les **5 blocs** de `docs/produit/exemples.md` sont reproduits
avec le code courant ; **4 sont corrigés** : la ponctuation finale entre dans le POS (`g001`,
`r241`), le refus sort en **3** et `r035` — l'ancien échec connu — rend exactement le gold
(`REL [9:24] « she talks about » → film`). Le seul bloc identique est `g011`. F1 **0,7902**,
attachement **238/238 labels** (238/239 cibles, 0,9958) ; le mandat 237/238 est l'état d'avant
`s065`. Le contrôle négatif (mutation d'un token dans une copie de la doc) est détecté 4/5.
[`fiche`](../../reports/rapport-exemples-rejoues.md) + JSON. **D1** ajoute **3** exemples
`--tagger` et **2** `--reel` à [`exemples.md`](../produit/exemples.md)
([`fiche`](../../reports/rapport-exemples-tagger.md)).

**J11.2 — la mesure par langue.** `evaluer --par-langue` expose le détail **fr/en** (POS,
syntagmes, attachement, pragmatique, contrôle négatif recalculé par langue) sans changer le
global. **fr** : 402 phrases, POS **0,8159**, F1 **0,7475**, attachement **151/151** ; **en** :
210 phrases, POS **0,9451**, F1 **0,8656**, attachement **87/88** (span 87/87). L'anglais est
devant, mais l'anglais est **100 % réel** quand le français ajoute **160 synthétiques** ; sur le
réel seul, l'écart tient (POS 0,9451 contre 0,8408 ; F1 0,8656 contre 0,7258) — il reste
**confondu avec la source**. Le test vérifie la non-régression (`--par-langue` ne change pas
`heuristique`) et la cohérence des comptes. [`fiche`](../../reports/rapport-evaluer-langue.md) +
JSON. La suite produit est **J11.3** (50 textes libres), **J11.4** (schéma v2 documenté).

**J11.3 — les 50 textes libres.** Les **50 phrases de l'audit A26** sont rejouées avec le
code du 14/11 : **0 plantage**, **50/50 JSON valide**, **50/50 portent les 8 champs** du
schéma v2 et passent la validation ; les **4 refus** sont des réponses JSON (code 3). En vue
**`alternative`**, **395 segments** et **115 chevauchements** dans **21/46** textes ; en vue
**`filtrer`**, **313 segments** et **0 chevauchement**. La restitution est **46/46
canonique**, le strict **5/46** ; temps CLI médian **159,2 ms**, API **2,7 ms**. Comparaison
A26 : **107 → 115 paires** (le code a changé, pas le compteur : `f50` 50 → 63, `f26`/`f29`
1+2 → 0), les 8 champs passent de **0/46 à 50/50**, les refus de **code 1 sans JSON** à
**code 3 avec JSON**. [`fiche`](../../reports/rapport-robustesse-semaine.md) + JSON. La suite
produit est **J11.4** (schéma v2 documenté).

**J11.4 — le schéma v2 documenté.** La notice produit
[`docs/produit/README.md`](../produit/README.md) § 3.3 bis documente les **quatre** champs de
`meta.partition` et les **dix** champs de `meta.alternative` (sept obligatoires, trois
optionnels), avec un exemple réel, et la **rétro-compatibilité v1** (sélection par `version`,
schéma v1 inchangé, contrôle négatif). Vérification : `verifier_schema_produit.py --json` lit
**les deux versions** (`versions_lues: [1, 2]`), **6 cas / 0 échec** ; `--gold 20` donne
**26 cas / 0 échec** ; les **612 phrases du gold** passent le schéma v2 (**612/612**) et les
**612 annotations dérivées v1** passent le schéma v1 (**612/612**) ; les contrôles négatifs
refusent la version adverse (612/612) et la mutation d'un champ obligatoire. Les **146 groupes /
437 porteurs / 930 alternatives** reproduisent le compte de B13 (contrôle de cohérence).
[`fiche`](../../reports/rapport-schema-v2-doc.md) + [`JSON`](../../reports/schema-v2-doc.json).
J11.4 **ferme la suite produit** ; la prochaine action B13 est **trancher `g017`**.

**J12.1 — le §334 et les 44 signatures.** La deuxième vague Panini est **mesurée et auditée** :
les **655 lignes** de paires ne contiennent que **495 paires uniques** (**160 doublons**, **7
auto-paires**) et **48 textes** distincts, dont **44** ont une signature V14 ; les **102/107**
sources acquises ne sont pas 102 URL (71 URL uniques). La loi H0 se reproduit (**R² = 0,909139** sur
655 lignes, **0,906307** sur 488 paires uniques non auto) ; la date seule explique **0,258**, mais
n'ajoute que **0,0089** après la topologie (p=0,86). Le plan est **colinéaire** : 180 paires de même
tradition à **28,7 ans** d'écart (max 230), 308 paires inter-traditions à **1 189 ans**. Le contraste
de filiation à date fixe (**Δ=−0,166**, p=0,0005) **disparaît à surface contrôlée** (**Δ=−0,135**
contre null **−0,129**, p=0,335). Sur les 44 signatures, le retrieval brut donne **61,4 %** de même
tradition et **56,8 %** de voisins à ≤50 ans, mais les contrôles croisés ramènent la filiation à
**50,0 %** (p=0,0492, Holm 0,128) et l'époque à **53,8 %** (p=0,373) ; seule une petite prédiction
d'année intra-tradition survit (**R²=0,042**, p=0,0086, Holm 0,034). Le β époque **+0,138** de la v150
n'est pas reproduit (**−0,006**, p=0,093). L'avertissement de Panini est **indexé à son corpus**.
[`fiche`](../../reports/rapport-panini-334.md) + [`JSON`](../../reports/panini-334.json).

**J12.2 — le corpus d'or CIC rejoué hors de Panini.** Le corpus portable (**3** defs, **21**
consts, **42** entrées : **36** `accepte`, **6** `rejette`) est rejoué par un noyau **CIC-lite
Drave** sans importer Panini : **42/42** verdicts, **42/42** empreintes, **42/42** sérialisations.
Altérer le dernier octet des **36** preuves les fait **36/36** rejeter ; les **1 020** mutations de
`eq(2,2)` sont rejetées ; accepte-tout et rejette-tout échouent (**6** / **36** désaccords). Copie
byte-identique (`3018f6f4…aaec`) ; **21** tests. **Verrou de portabilité**, pas une preuve de
correction (20/39 étiquettes exercées). [`fiche`](../../reports/rapport-cic-verificateur.md) +
[`JSON`](../../reports/cic-verificateur.json).

**B3 — CIC v2 : le contrat et l'empreinte vérifiés deux fois.** **42/42** types de Bruijn bien
formés (`[] ⊢ type : sort n`), **42/42** preuves closes ; sha256 rejoué par une **seconde
implémentation** (FIPS 180-4, sans `hashlib`) sur le fichier et les **42** couples.
Contrôles : **36/36** preuves et **42/42** types altérés rejetés, **1 020/1 020** mutations de
`eq(2,2)`. **21 + 17 = 38** tests. [`fiche`](../../reports/rapport-cic-v2.md) +
[`JSON`](../../reports/cic-verificateur-v2.json).

**B2 — atomes et niveaux : négatif.** **28 œuvres**, POS **R²_CV −0,092**,
syntagmes **−0,160**, attachement **−0,092** ; ρ POS (+0,176, p=0,029, Holm 0,088) ne survit pas à la
date (p_resid=1,0). Le style est absorbé par la date (graphèmes +0,811, mots +0,657, négation
+0,440, verbes +0,429). [`fiche`](../../reports/rapport-atomes-prediction.md) + [`JSON`](../../reports/atomes-prediction.json).

**J13.1 — la table des mesures.** Le chantier est **consolidé** en une table unique : **26 tâches**
de J1.1 à J12.2, **25 acceptations vertes**, **1 échec** (J5.2, le tag), **5 timeouts** dont **4
récupérés**. Chaque ligne porte sa **base** (612/602), son **avant**, son **après**, son **Δ**, un
**contrôle négatif**, son **commit** et sa **fiche** : produit (**F1 0,7533 → 0,7902**,
attachement **236/237 → 238/238 labels**, couverture **0,9916 → 0,9958**, spans **2 → 1**,
schéma v2, restitution v1, 50 textes, 5 exemples, fr/en), tagger (**0,9475, +8,49**), Panini
(table **14/14**, corpus **418/438**, retrieval, généalogie **154/154**, familles **0,619 vs
0,0445**, §334, CIC **42/42**), portes (**183/183**, passe **81/84**). La **base 612/602** est
re-mesurée au HEAD `b20a4c31` : **0,7902 / 0,7882** (F1), **238/239 / 234/239** (attachement).
[`tableau`](../../reports/rapport-tableau-mesures.md) + [`JSON`](../../reports/tableau-mesures.json).

**J14.1 — la clôture : 84 portes, 81 vertes, 3 rouges nommées, le tag `chantier-2026-11-14`.** La
passe du **14/11 00 h 30** (`work/portes/passe-1311-23h15.log`) n'est **pas refaite** : les trois
rouges sont **revérifiées**. `porte-sessions` passe **verte** après la mise en pause du hub
`1e7ef596` et le rafraîchissement du heartbeat `e181ce02` ; `porte-indice` et `porte-melange`
restent **rouges structurelles** (mêmes causes : écart au témoin nul pour l'indice ; état de A qui
ne rend pas son code pour le mélange). Le tag annoté `chantier-2026-11-14` est posé sur le dernier
commit vert `0e75f101` (J13.1) ; le tag de semaine `semaine-2026-11-14` (J5.2, resté en échec) est
posé sur le même commit. [`rapport`](../../reports/rapport-cloture-chantier.md) +
[`JSON`](../../reports/rapport-cloture-chantier.json).
**Prochaine mesure** : **B13 — trancher `g017`**, T132/T133 et le
gold B13 ; **E2** ([fiche](../../reports/rapport-tagger-erreurs.md)).

**T4 — la performance (15/11).** 10 000 mots : **4,01 s**, **2 493 mots/s**, **126 Mio**,
**14,8 Mo** JSON ; α = **1,55**, `_groupes_partition`/`_cible_proche` **O(k²)**.
[Fiche](../../reports/rapport-performance.md) · [JSON](../../reports/performance.json).

**U1 — les O(k²) bornés (16/11).** 10 000 mots : **3,99 → 0,82 s** (×4,9),
**12 259 mots/s**, **127,4 Mio** ; JSON identique. **α = 1,076** (1,530 avant), +0,00077 de R² ; sorties identiques (612/452). [Fiche](../../reports/rapport-performance-fix.md) ·
[JSON](../../reports/performance-fix.json) · [contrôle](../../tools/verifier_performance_fix.py).
**U2 — la roue (16/11)** : **1 727 201 o** ; sans gold, `evaluer` **4**
([fiche](../../reports/rapport-roue.md)).

**U3** : **398 profils UDHR** ; **20/20**, **433/447** ; ambigu **`und`**
([fiche](../../reports/rapport-profils.md)).

**V1 — `evaluer --strict` (16/11).** Quatre modes, cascade **0,8625** / **0,8891**, plancher
**0,70** ; négatif **0,0000** → **1**. [Fiche](../../reports/rapport-evaluer-strict.md) ·
[JSON](../../reports/evaluer-strict.json).

**V2 — exemples.** 3 corrigés ; 18 objets, 0 faux ; `verifie_exemples.py` 27/27 ; démarrage
3/3. [Fiche](../../reports/rapport-exemples-v2.md) · [JSON](../../reports/rapport-exemples-v2.json).

**T6 — le premier bilan (15/11).** Cinq briques ; trois limites.
[Fiche](../../reports/rapport-bilan-exploitable.md) · [JSON](../../reports/rapport-bilan-exploitable.json).

**V3 — clôture (16/11).** **T1–T6 · U1–U3 · V1–V2** ; **86 / 82 / 4** → **84 / 2** ;
tag `exploitable-2026-11-16` sur **`ae3c24f2`** ; **Z1 — la CI** : **3.10 / 3.13**, **10/10**.
[Fiche](../../reports/rapport-bilan-exploitable-2.md) · [CI](../../reports/rapport-ci.md).

**La vue d'ensemble** est dans [`chantiers.md`](chantiers.md) ; carte,
[`chantiers-vision.svg`](../schemas/chantiers-vision.svg) ; plan,
[`plan-travail.md`](plan-travail.md).

## L'ordre du jour (carpe diem)

L'ordre est **la valeur / le coût**, pas la date. La dernière mise à jour est le **2026-11-16**.

1. **R0 — le lecteur v0** : **R0.1, R0.2 et R0.3 sont mesurés** (51 pages ; récupération **1,000** à
   30 % sur 5 types et **249 questions**) ; **R0.4** ([tête](../theorie/glossaire/entrees/tete.md) de survol) et **R0.5** ([routeur](../theorie/glossaire/entrees/routeur.md)) sont
   **closes en négatif** — 0,540 contre BM25 0,720 sur le corpus gelé, et un signal qui prédit
   ([AUC](../theorie/glossaire/entrees/auc.md) 0,839) sans règle qui transfère.
   **R4.1 — le bloc tableaux** est **mesurée** (996 cellules, **802** exactes, texte plat **0/3**),
   **R4.2 — le bloc code** aussi (294 fichiers, 24/24 extraits, texte seul **0/3**) et **R4.3 —
   le bloc maths** (32 formules, 10/10 dérivées, surface **0/3**) ; **R4.4 est mesurée** sur
   **100 scans simulés** : la photo passe de **55,9 %** à **6,7 %** de [WER](../theorie/glossaire/entrees/wer.md) (test **5,7 %**) et la
   **préservation** du lecteur atteint **90–97 %** sur **4 familles sur 5** (propre **96,7 %** ;
   fax **56,7 %**, la limite d'information) ; les **colonnes** tombent de **89,4 %** à **0,5 %**,
   les **tableaux** donnent **92,6 %** de cellules exactes, et **trois vrais scans** s'accordent à
   **7,10 %** et **88,4 %** de mots, l'**ordre des colonnes** prouvé (**15,3 %** contre **98,0 %**
   en ordre inverse) — les **scans réels de bout en bout** restent ouverts.
2. **N2 — la fenêtre est la recette** (clôturée le 03/11) : **N2.ac** (1,02 Go, 60 k pas) donnait
   **3,49 / 6,03 / 8,34 / 9,05** ; **200 k pas** font **3,16 / 5,61 / 7,28 / 8,00**, sans 2,5. La
   **fenêtre 1 024** change la donne : **2,4759 / 2,4373** au grand corpus (**sous 2,5**), la porte
   **propre** reste à **2,7856** ; 512 paie hors domaine, **2 048 ne paie pas**. Suite : la porte
   propre, puis **N4** ; les **positions aléatoires** restent le levier à 256 octets (**14,11 → 3,25**).
3. ~~N0.3b — la parité de [perplexité](../theorie/glossaire/entrees/perplexite.md) DRVM ↔ [GGUF](../theorie/glossaire/entrees/gguf.md)~~ **close** : conversion **68,1917 / 92,1875**, natif **4,6585 / 18,6394**.
4. **N4 — l'usage** : la **consigne courte** tenue à l'[écart](../theorie/glossaire/entrees/ecart.md) ; [SFT](../theorie/glossaire/entrees/sft.md) **24/24 vus, 0/4 tenus** ; service 69 octets /
   611 ms. La restitution depuis un document lu est **R31**.
5. **R11/R12 — la fenêtre** : après N2 ; PPL à 1 000 octets et aiguille native.
6. **R21/R31 — la mémoire et la restitution** : après R0.3 ; la restitution attend le [gist](../theorie/glossaire/entrees/gist.md).
7. **N3** — les opérations natives restantes, qui remplissent la file « jamais en attente ».
8. **Les bloqués** : A3.4 ([Colab](../theorie/glossaire/entrees/colab-notebook-tunnel.md)), A5.4 ([FPGA](../theorie/glossaire/entrees/fpga.md)) ; A6.2 ([MoE](../theorie/glossaire/entrees/moe.md) local), B1.5 (corpus scientifique) — on prend la ligne
   suivante, jamais l'attente. **N5 est gelé** jusqu'au verdict de R11 sur le contexte ; B10.3 attend un **z qui porte** : l'objectif mot a levé le décodeur (32,5 ; **26,7 sur JW, au-dessus du plancher 17,1**), le contrôle `z` montre qu'il ne lit que ~7 % du sens.

## Le Gantt indicatif

> **Échelle.** Un Gantt se lit en **jours**, pas en heures : c'est un affichage **indicatif** du plan, pas une
> échéance. L'état courant, à l'heure, est dans [`en-cours.md`](en-cours.md) ; la source est **dans cette page**
> et docwatch la rend en SVG (hors docwatch, on voit le code).

```plantuml
@startgantt
scale 2
Title Les chantiers — ordre de dépendance (durées indicatives, aucune échéance)
Project starts 2026-10-29
[A1–A8] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32
[A2.6] lasts 2 days and is 30% complete and is colored in #b26a00
[A3.4/A5.4/A6.2] lasts 1 day and is colored in #b03a2e
[B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e
[B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32
[B12.10] lasts 1 day and is colored in #6a1b9a
[R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
[N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32
[N2] lasts 4 days and is 30% complete and is colored in #b26a00
[N4] lasts 2 days and is colored in #1565c0
[N5] lasts 1 day and is colored in #9e9e9e
[A8.0/A8.3a] starts at [A1–A8]'s end
[A8.3b/c] starts at [A8.0/A8.3a]'s end
[A2.6] starts at [A8.3b/c]'s end
[A3.4/A5.4/A6.2] starts at [A2.6]'s end
[B10.2bis] starts at [B1–B12]'s end
[B10.3] starts at [B10.2bis]'s end
[B11.10] starts at [B1–B12]'s end
[B12.10] starts at [B11.10]'s end
[R4.1–R4.3] starts at [R0.1–R0.3]'s end
[R0.4] starts at [R0.1–R0.3]'s end
[R0.5] starts at [R0.1–R0.3]'s end
[R4.4] starts at [R4.1–R4.3]'s end
[N2] starts at [N0/N1]'s end
[N4] starts at [N2]'s end
[N5] starts at [N4]'s end
@endgantt
```

*Lecture : vert = mesuré/close, orange = en cours/partiel, rouge = bloqué, violet = négatif, gris = gelé.
Les durées sont des ordres de grandeur ; les dépendances réelles sont dans le [graphe du backlog](backlog/dependances.md).*

---

## Programme A — Le moteur (la drave, les flux)

Le moteur est **mature** : les six axes de la vision ont leurs mesures. Les lignes restantes sont des **lignes
ouvertes**, des **bloqués nommés** ou des **opt-in** à passer par défaut. Le détail chiffré et les fiches sont dans l'archive A/B.

| # | chantier | état | prochaine action |
|---|---|---|---|
| **A1** | observer et régler : [trace](../theorie/glossaire/entrees/trace.md) v3, [diff par couche](../theorie/glossaire/entrees/diff-par-couche.md), profilage, décision par [couche](../theorie/glossaire/entrees/couche.md) | ✅ | aucune — la table est faite, la [quantification](../theorie/glossaire/entrees/quantification.md) testée |
| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/entrees/top-k.md), ordonnanceur | ✅ / ⚠️ | **partielle** — tête 4 bits refusée (+10 % PPL), experts bloqués par **A6.2** ; [`bilan`](../../reports/rapport-a26-bilan.md) |
| **A3** | répartir : [protocole v5](../theorie/glossaire/entrees/protocole-v5.md), granularité, seuil, Colab | ✅ / 🧱 | **A3.2/A3.3 mesurées** ; **A3.4 bloqué** (compte Colab) |
| **A4** | rejouer, comparer : portes, références indépendantes, diff | ✅ | aucune |
| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4 bloqué** (FPGA) ; le 8 bits tardif est gratuit (+0,03 %) ; **le ternaire 27B est clos** ([rapport final](../../reports/rapport-final-bonsai-ternaire.md)) : entropie au plancher, reste le masque à 40 % → PPL |
| **A6** | apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md) | ✅ / ⏳ | **A6.2 bloqué** (pas de MoE local) ; A6.1/A6.3 ont rendu leurs négatifs ; **A6 — l'élagage topologique démarre sur un modèle non quantifié** |
| **A7** | la [grappe](../theorie/glossaire/entrees/grappe.md) déportée : relais, grappe intra-couche, format sparse | ✅ | la suite (WAN) est **hors plan** |
| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées, A8.3 **échoue** (−5,9 % … +19,5 %) | **A8.3c/d** : le lot change la PPL, pas les threads ; réduire le lot ou l'assumer |

**Ce qui compte pour R** : le moteur sait déjà exécuter un modèle externe (Qwen 0,5 B à 12 288 jetons), tracer,
rejouer et payer le calcul au prorata de l'activité. C'est le support de R0.

---

## Programme B — L'intelligence (les deux étages)

L'étage 1 (langue) est mesuré ; l'étage 2 (pensée) est mesuré dans ses opérations, avec des négatifs nommés.
La ligne ouverte est **B10.3** (décodeur) ; **B12.10** et **B10.2bis** sont **closes** (négatif) ; **B1.5** est bloquée par le corpus.

| # | chantier | état | prochaine action |
|---|---|---|---|
| **B1** | l'entrée-sortie linguistique : juge, [chrF](../theorie/glossaire/entrees/chrf.md), registres, 24 langues, dialogue | ✅ | **B1.5 bloquée** (aucun corpus parallèle humain d'articles) |
| **B2** | représentation et raisonnement : RSN, composition, XNLI, 32 B | ✅ | aucune — l'échelle et la profondeur sont tracées |
| **B3** | le plan et la dynamique | ✅ **close** | aucune — le plan résiste (0,43), la ligne est close |
| **B4** | les opérateurs abstraits : négation, composition, [LoRA](../theorie/glossaire/entrees/lora.md) | ✅ **close** | aucune — six mesures, le LoRA **inverse** la lecture |
| **B5** | la sémantique des jeux : contrat [RSN-jeu](../theorie/glossaire/entrees/rsn-jeu.md), cinq niveaux, bruit | ✅ | aucune — 112 items, **100 %** au niveau 4 |
| **B6** | la logique dans la pensée : règles, recherche, cartes, invariance | ✅ | aucune — perft, **3/3** mats, dames **20/20**, cartes **79,7 %** |
| **B7** | les langues : 71 langues, 1 433 couples, 449 surfaces | ✅ | aucune — **449/449**, **11/11** paires invariantes |
| **B8** | les maîtres : 17 principes, 9 sources, livre, parties | ✅ | aucune — livre **10/10**, go 9×9 **10/10** contre 3/10, cartes **44,7 %** |
| **B9** | le banc externe et l'[élève](../theorie/glossaire/entrees/eleve.md) natif : DeepSeek, 610/910 prompts | ✅ | resserrer la transition **9,23–9,96 M** ; porter le masque dans le trainer |
| **B10** | le protocole sémantique : encodeur `z`, décodeur, raisonnement | ✅ / ❌ / ⏳ | **B10.3 bloqué** ; 5 leviers : l'**objectif mot** lève le décodeur (**32,5** UDHR, **26,7** JW > plancher 17,1) mais le `z` ne porte que **1,5–2,6** points ; le **contrastif** ne le fait pas lire — le verrou est l'encodeur |
| **B11** | la base d'universaux typés : schéma, [parseur](../theorie/glossaire/entrees/parseur.md), codec, contexte | ✅ | **B11.10 close** (cartes, ambiguïtés refusées) ; le codec lit **100 %** |
| **B12** | les modules cerveau-langage M1–M9 | ⚠️ / ❌ | **B12.10 close** (négatif : oracle = M8, M4 seul = 0) ; seul M1 est solide |
| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **state store v0** + moteur + **AC-3/alpha-bêta** + **DRVF `thought`** + **banc anytime** + **opérateurs hétérogènes** + **nécessaire** + **labyrinthe** + **porte** + **apprise** + **courbe** + **seule** + **stochastique** + **sto seule** + **ferme** + **minute** + **minute apprise** + **minute seule** + **minute entraînée** + **shaping** + **réseau** + **MLP** + **professeur** + **sans None** + **correction** + **audit** + **ouverte** + **graines** + **mobile** + **mobile graines** + **bruit** + **bouge** + **bouge graines** + **période** + **phase** + **phase graines** + **aléatoire** + **hasard** + **partielle** + **croyance** + **curiosité** + **observatrice** + **bruitée** + **votante** + **trois looks** + **bayésien** + **bayésien 2** + **vraisemblance** + **dérive** + **adaptative** + **glisse** + **rupture** + **alternance** + **chaotique** + **fréquent** + **rapide** + **limite** + **hasard 2** + **intra** + **asym** + **rare** + **très rare** + **ultra-rare** + **un look** + **look tardif** + **oubli** + **oubli fort** + **oubli total** + **seuil** + **seuil fin** + **seuil graines** + **bord** + **seuil bas** + **courbe** + **vérité** + **concurrentes** + **phase dans l'état** + **phase devinée** + **vote** + **cycle** + **courbe20** + **bord fin** + **gold 200** + **sous-ensembles** + **complexes** + **20 complexes** + **50 complexes** + **100 complexes** + **discours** + **anaphore** + **pièges anaphore** + **anaphore corrigée** + **pronoms objets** + **chaînes longues** + **rôles** + **hybride** + **sémantique** + **plafond** + **kappa** + **méta** + **pondéré** + **CV** + **CV graines** + **bilan anaphore**, **183/183 portes** T0–T178 (6 S fixés ; T132/T133 2/5) | ~~le **gold neuronal**~~ (fait : **cascade complète** — POS **0,9415**, syntagmes **0,7539**, acte **1,0** ; ablations exactes) ; **politique DRVM/native** (cadenas 3 nœuds avec règle ; porte **27 nœuds** avec la règle, 200 sans) ; **pragmatique 130 : 1,0 / 1,0 / 0,9846 / 0,9769** (elle qualifie) ; **gold 432 : acte 0,9954** (négation/modalité sous l'heuristique, la fusion la garde) ; **variance du sous-type : 0,9838 à 0,3 (le gain tient)** ; **tirages à 0,3 : 0,9838 ×3 (le cache était inactif : le modèle est déterministe sur ces invites ; variance non mesurable)** ; **attachement v2 : exact 0,9448, top-k strict 0,9724 (137/145, 141/145)** ; **cibles : 1863 segments, 1624 sans cible (87,2 %), couverture réelle 239/1863 = 0,1283** ; **cibles 500 : 294 GN / 206 GV** ; **relation GN → GV : 221/637 = 0,3469** ; **rôles par position : 301/322, relation 0,8195 (522/637) surévaluée (passifs 5/5 faux)** ; **correctif `par` → agent (partiel : le générateur S garde `moyen`)** ; **sans `par` : le chunker 3/3, le générateur S ignore** ; **cible par proximité : exact 0,0042 → 0,0544 (×13)** ; **candidats verbes : top-k 0,4686 → 0,9724 avec les têtes** ; **échecs v2 : 94 spans (48 REL/33 SUB/13 GP) + 8 cibles** ; **gold B13** ; **porte 183/183** ; **minute 26 nœuds** ; **sto 5/5** ; **fenêtre solvable (BFS 228) mais non discriminante** (oracle 228, aveugle 215, 7B 238) |
| **C3.2** | les modules par famille de langues | ✅ | aucune — **7/9 > 30 %**, moyenne **69,5 %**, contrôle **≤ 0,5 %** |

**Ce qui compte pour R** : le **codec classique** lit **100 %** des surfaces ; c'est la preuve qu'un bloc
classique peut être le meilleur lecteur d'un domaine. Le décodeur neuronal, lui, reste **sous le plancher** :
la restitution n'est pas acquise.

---

## Programme N — Le natif (DRVM, `drave-n0`, distillation)

**Repartir à neuf, pas à zéro.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base
(GGUF, Qwen3-MoE, le modèle monolithique) par un **format** (DRVM) et un **modèle** (`drave-n0`) conçus pour les
mécanismes Drave. Détail complet : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifeste.md), payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b est **close** (conversion et natif) ; **N0.1 6/6** (lecture vérifiée, payload corrompu refusé) |
| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ | aucune — PPL **3,465** avec [pont](../theorie/glossaire/entrees/pont.md) (**4,080** sans) ; têtes **57,6 / 61,6 / 62,1 %** contre **62,7 %** ; réflexe **−24,05 %** de temps pour **−1,61** point ; pensée **λ = 0,709** ; cache **19,25×** |
| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 | **N2.h** — corpus dédupliqué (**0 %** de fuite) : la chaîne propre vaut **3,0904**, pas 2,85 ; **la diversité française divise la PPL hors dépôt par 4,3** (16,70 → 3,85) pour **+0,17** en domaine ; **positions aléatoires : 14,11 → 3,25** à 256 octets ; les deux leviers **se composent** (DR : 3,47 / 4,10 / 3,49 à 256) ; la **capacité** (21,65 M) paie **−0,06** en domaine mais ne couvre pas. le **corpus élargi** (N2.i, 4,84 Mo) **généralise** (littérature −22 %, anglais −40 %) ; le **corpus réel** (N2.j, 186 Mo de Wikipédia) donne **7,42** en littérature et **12,41** en anglais (×1,7 à ×2,6) ; le **multilingue** (N2.k, 10 langues, 237 Mo) paie **+57 %** en français et gagne **−42 à −91 %** ailleurs ; les **positions aléatoires** (N2.j2) font tomber le verrou de longueur sur le corpus réel (256 octets 9,28 → 4,49, 512 13,37 → 5,67) ; la **capacité** sur 186 Mo (N2.j3, 21,65 M) paie **−0,19** (contre **−0,06** sur 3,24 Mo) : **données × capacité** ; le **canal de structure** (N2.l) donne **4,17** contre **4,39** (placebo **4,52**) sans rendre le modèle robuste au mélange ; la **distillation sur le corpus réel** (N2.j4) donne **3,88** en domaine (base 4,39), **7,18** en littérature et **12,30** en anglais ; l'**anglais seul** (N2.m, 204,6 Mo) donne **4,42** contre **6,12** pour les 10 langues (−1,7 PPL) ; la **distillation anglaise** (N2.n) suit la française : 4,42 → **3,94** ; la **distillation multilingue** (N2.o) améliore les dix langues de −0,25 mais **ne récupère pas la dilution** (fr 5,41 contre 3,88 en français seul) ; la **capacité** continue de payer en français (N2.p, 34,3 M : **4,00**, 512 octets **4,19** contre 5,67) et en multilingue (N2.q, 21,65 M : **5,89** contre 6,68 à recette égale ; N2.t, 34,3 M : **5,58**, le rendement décroît). La note de passage [N2 → R1](../../reports/rapport-n2-fenetre-r1.md) fixe ce que R1.1/R1.2 doivent tester (position relative, fenêtre entraînée, capacité) ; le **34,3 M distillé** (N2.r) donne **3,69** en domaine, **6,78** en littérature, **4,10** à 512 octets. Prochaine action : la **fenêtre** (R1.1/R1.2, note de passage écrite), la **loi d'échelle multilingue à 21,65 M**, et la **restitution R31** ; le canal est tranché à 11,47 M (N2.x) mais **revit à 34,3 M** (N2.z : **3,53** sur deux graines, **3,66** à 512, le meilleur modèle de la nuit) ; l'**anglais 34,3 M distillé** (N2.w) suit : **3,77** en domaine, **4,18** à 512 ; le **multilingue 34,3 M distillé** (N2.v) : **4,79** ; canal + KD **ne s'additionnent pas** (N2.y : +0,12 à 512) ; le **corpus de 831 Mo** à compute constant (N2.aa) ne fait pas mieux que 186 Mo — **un autre domaine, pas plus de savoir** (3,70 contre 3,53 sur la validation de N2.z, 3,46 sur la sienne) : la donnée demande **plus de pas**, pas plus de texte. le **mélange** des deux corpus (N2.ac, 1,02 Go) donne le meilleur compromis : **3,49** en domaine, **6,03** en littérature, **8,34** en anglais, **9,05** sur wikitext2 — c'est le modèle de production. Prochaine action : **200 000 pas sur le mélange**, puis la **fenêtre (R1.1/R1.2)**. **Erratum 04/11** : la distillation native ne gagne rien à parité stricte (−0,03/−0,01/−0,004 ; le +0,14–0,18 était une repondération) ; la §4 de la production est sous contrôle. |
| **N3** | les opérations natives : [k-WTA](../theorie/glossaire/entrees/k-wta.md), routes, sortie précoce, pont, rejeu, placement | ✅ **couvert** (22 portes vertes, 04/11 + variantes/routes/moteurs/coût 17/11 ; `porte-n3-inventaire`) | **N3.2a/b0/b1/b2 · N3.3a/b/c · N3.4a/b/c · N3.4d · N3.5a/b/c/d/e/f · N3.6 service ✅ · N3.7 variantes ✅ · N3.8 routes ✅ · N3.9 moteurs ✅ · N3.10 coût ✅** (pont actif, placement métadonnée ; saut de calcul conditionnel) |
| **N4** | l'usage : génération, service, SFT, sûreté | ✅ / ⚠️ | **N4** — la **consigne courte** tenue à l'écart (**24/24 vus, 0/4 tenus**) ; la lecture est **R31** |
| **N5** | l'échelle : 50–100 M, corpus élargi | ⏸ **gelé** | après le verdict de **R11** sur le contexte ; R13 close — **octets**, le [BPE](../theorie/glossaire/entrees/bpe.md) n'est pas un prérequis |

**Les trois leçons N qui contraignent R** :

1. **Le contexte est le verrou.** 129 octets est le meilleur point (**PPL 2,6998**, mesurée sur un
   jeu **contaminé à 32,8 %** — voir [N2.d](../../reports/rapport-n2-budget.md)) ; **N2.h3** montre que le
   verrou est la **position apprise** jusqu'à 256 octets (PPL de 256 : **14,11 → 3,25** avec des
   positions aléatoires) et la **fenêtre locale** au-delà (**5,93** à 512) ; **130** est négatif
   (**2,7149**), **136** (**2,974**), **160** (**3,804**), **256** (**5,675**). À **2 000 octets**, la PPL native
   est **54,04**. Le modèle **surapprend sa longueur** : allonger le contexte demande un **autre schéma**, pas un
   curriculum de plus.
2. **Le saut de calcul existe, le saut de contenu n'existe pas.** La sortie précoce gagne **24,05 %** de temps en
   perdant **1,61 point** ; c'est une décision sur la **confiance du prochain octet**, pas sur la **pertinence**.
3. **La mémoire manque.** Le signal courant est lisible (R² **0,992**), celui d'il y a 8 pas ne l'est pas
   (**−0,681**), et l'entraînement l'aggrave (**−1,091 → −2,773**). Le tampon gelé lit **+0,879**, mais le réseau
   ne s'en sert pas.

---

## Programme R

**Charte : [le programme R](programme-r.md)** — les six phases, ce qui tient, ce qui ne tient pas, les trois lois. — Le lecteur (la nouvelle cible)

**La cible** : lire un document **comme un humain lit vite** — survoler, balayer, lire sélectivement, revenir — en
payant le calcul au prorata de ce qui est lu, et **prouver** la compréhension par la restitution. Le concept, les
14 techniques et les six couches manquantes sont dans [`lecture-rapide.md`](../theorie/lecture-rapide.md).

**La métrique** n'est pas le [débit](../theorie/glossaire/entrees/debit-latence-aller-retour-ttft.md) : c'est **la compréhension par [unité](../theorie/glossaire/entrees/unite.md) de calcul** — une courbe
vitesse-compréhension, avec un **contrôle négatif** (ce qu'on perd quand on saute). Un « lecteur rapide » qui ne
sait pas dire ce qu'il a sauté n'est pas un lecteur, c'est un filtre.

### Les six phases

| phase | livrable | ce qui est mesuré | dépend de |
|---|---|---|---|
| **R0 — le lecteur v0** | [graphe de document](../theorie/glossaire/entrees/graphe-de-document.md), contrôleur classique, banc | exactitude, citation, événements, octets, secondes ; courbe par type | **rien** (modèle externe) |
| **R1 — la fenêtre native** | contexte hiérarchique, curriculum, tokenisation | PPL à 1 000 octets, aiguille native, stabilité | R0, N1 ; plafonné par N2 |
| **R2 — la mémoire** | gist, entités, store épisodique, [relecture](../theorie/glossaire/entrees/relecture.md) | réponse multi-sections, citation, relecture | R1, et le négatif de mémoire (acquis) |
| **R3 — la restitution** | SFT de lecture, réponse/résumé/extraction, citations | exactitude tenue à l'écart, [fidélité](../theorie/glossaire/entrees/fidelite.md) | R0, R2 ; plafonné par N4 |
| **R4 — les blocs structurels** | tableaux ✅, code ✅, maths ✅, vision/OCR 🧱 | extraction exacte, exécution, [layout](../theorie/glossaire/entrees/layout.md) | R0 |
| **R5 — la lecture croisée** | multi-documents, [retrieval](../theorie/glossaire/entrees/retrieval.md), multilingue | comparaison, provenance, traduction | R3 ; encodeur exécutable (manque M4) |

### R0 — le lecteur v0 (système, sans entraînement)

C'est la **priorité** : un lecteur au niveau **système**, avec le moteur existant et un modèle externe, pour
établir la cible avant de la porter dans le natif.

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R0.1** | **graphe de document** : régions typées (titre, section, paragraphe, [tableau](../theorie/glossaire/entrees/tableau.md), code, maths, figure), offsets, provenance ; parseurs PDF/HTML/DOCX/Markdown ; sans modèle | ✅ **51 pages**, fidélité **1,000** | 50 pages découpées, provenance exacte, rejeu identique |
| **R0.2** | **[contrôleur de lecture](../theorie/glossaire/entrees/controleur-de-lecture.md)** : `survol`, `balayage`, `lecture`, `relecture`, `arrêt` ; budget en octets ; classique d'abord (TOC, titres, premières/dernières phrases, BM25/regex) | ✅ **1,000** à 30 % sur **5 types** | à 30 % du budget, **≥ 90 %** de la réponse de la lecture intégrale sur **3 types** |
| **R0.3** | **[banc de lecture rapide](../theorie/glossaire/entrees/banc-de-lecture-rapide.md)** : 30 documents, 5 types, 10 questions/spans gold, modes intégral/écrémage/balayage/sélectif, contrôles [closed-book](../theorie/glossaire/entrees/closed-book.md), régions aléatoires, sections mélangées | ✅ **249 questions** : extractif **1,000** à 30 % ; modèle **0,231** contre début **0,042**. **Durci** (84 paraphrases) : modèle **0,375**, lexical **0,269** | une courbe vitesse-compréhension par type ; le contrôle négatif **échoue** |
| **R0.6** | **[pipeline](../theorie/glossaire/entrees/pipeline.md) de lecture** : l'assemblage R0.1–R0.3 — budget, provenance, refus, rejeu ; extractif par défaut, modèle sur demande | ✅ **12/20** au pilote, **9/10** refusés, **7/8** au modèle, porte 7/7 ; **voie auto** : +0,109 sur les valeurs, −0,150 sur le mixte | — (livré) |
| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal de contrat, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues** à **0,9687** ; **gold 360** : POS **0,765**, syntagmes exacts **0,190**/**tête 0,510**, **attachement tête 1,0/0,966/0,932** (59 ambiguës), pragmatique **1,0/1,0/0,994/0,889** ; le neuronal réel est **qualifié** (tagger 7B, POS **0,9440** ; **syntagmes 0,7606** ; **cascade complète 0,9415/0,7539/1,0**) ; **corpus commun UDHR** (21 textes, 418/438 paires exactes, 8/8 contrôles) ([fiche](../../reports/rapport-corpus-commun.md)) ; **J3.2 généalogie à deux faces : Panini 3/655 paires inter-langues, 5/21 langues ; Glottolog 21/21 ; 154/154 paires hors script au hasard, famille dans 2-3 paires** ([fiche](../../reports/rapport-genealogie-deux-faces.md)) ; **J7.1 retrieval par famille : 66,1 % famille / 26,1 % sœur (hasard 10,3 / 2,5), hors écriture au hasard ; sœurs 0,619 vs 0,0445 sur LANG_TREE 25 (13,9×, +0,448, p=0,002), nul sur l'échantillon 20 ; J3.1 reproduit** ([fiche](../../reports/rapport-retrieval-familles.md)) ; **J12.1 §334 : 655 lignes = 495 paires uniques (160 doublons, 7 auto-paires), 48 textes, 44 signatures ; H0 0,909139 / 0,906307 (488) ; date 0,258 seule, 0,0089 après topo (p=0,86) ; filiation à date fixe Δ=−0,166 (p=0,0005) mais Δ=−0,135 vs null −0,129 (p=0,335) à surface contrôlée ; 44 œuvres : filiation 61,4 % vs 50,0 % (Holm 0,128), époque 56,8 % vs 53,8 % (p=0,373), année intra-tradition R²=0,042 (Holm 0,034) ; v150 β date −0,006 ≠ +0,138** ([fiche](../../reports/rapport-panini-334.md)) ; **B2 atomes → niveaux : négatif contrôlé** (POS −0,092, syntagmes −0,160, attachement −0,092 ; style absorbé par la date) ([fiche](../../reports/rapport-atomes-prediction.md)) | — (livré ; B13 neuronal : POS, syntagmes, cascade complète ; J3.2 fait, prochaine mesure : V14 multilingue) |
| **R0.5** | **routeur extractif / génératif** : choisir le lecteur selon la question (signal BM25), parce qu'aucun des deux ne gagne partout | ❌ **close (négatif)** : signal AUC **0,839** (331 questions, corpus gelé) ; z-score transfère **0,819 / 0,313**, sous le choix fixe (**0,871 / 0,373**) | non atteinte — condition nommée : calibration apprise par document, banc de plusieurs centaines de paraphrases |
| **R0.4** | **têtes de lecture** : `survol` (pertinence d'une région), `balayage` (requête → spans), `relecture` (confiance/contradiction), greffées sur les têtes précoces | ❌ **survol** : v1 0,601/0,836, v2 0,448/0,811, v3 0,575/0,745, **v4 (corpus gelé) 0,540/0,720** ; **balayage** : classique ✅ rappel@10 0,984/0,702 ; **relecture** : [relire](../theorie/glossaire/entrees/relire-relecture-adverse-relecture-deleguee.md) plus ne change rien (0/249), mais la **cascade à confiance calibrée = oracle** (0,894, publiée) | la tête bat le contrôle classique à budget égal : **non atteinte** pour le survol ; le balayage et le déclencheur sont livrés |

**Ordre arrêté** : **R0.1**, puis **R0.2**, puis **R0.3** (la courbe de R0.3 est la mesure jointe de R0.2) ; R0.4
seulement après la ligne de base.
**Contrôles négatifs** : régions aléatoires au même budget, sections mélangées, questions dont la réponse est dans le
titre, **closed-book**. **Ce qui pourrait le rendre faux** : spans gold dans les titres, contrôleur réglé sur le
test, modèle qui répond de mémoire, petit N, temps mesuré à chaud.

### R1 — la fenêtre native

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R1.1** | **contexte hiérarchique** : [span](../theorie/glossaire/entrees/span.md) → paragraphe → section → document, avec un **état de section** ; le modèle n'a pas besoin de voir toute la page | ⏳ | PPL à 1 000 octets dans un facteur **1,5** de celle à 129 ; aiguille **native** ≥ 15/18 à 4 000 octets |
| **R1.2** | **curriculum de contexte** : une recette qui ne refait pas les négatifs 130/136/160/256 ; piste : états de résumé, pas seulement des positions | ⏳ | 1 000 octets **stable**, pas un point isolé |
| **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 graines BPE512 **+0,39 %** (bruit), BPE1024 **+4,09 %** ; anglais **+4,22 / +6,59 %** ; réouverture conditionnée à un modèle 50–100 M ou à un contexte égal |

**Ce qui bloque** : les 130–256 sont **tous négatifs** — mais N2.h3 en donne le mécanisme : la
**position apprise** verrouille jusqu'à 256 octets (la randomiser fait tomber la PPL de 256 de
**14,11** à **3,25**), et au-delà c'est l'**entraînement** qui verrouille, pas le masque (élargir
la fenêtre à l'inférence ne récupère rien : 6,13 → 6,37 à 512). R1.1 doit être tenté **avant**
R1.2, sur un jeu **décontaminé** (N2.h1).

### R2 — la mémoire

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R2.1** | **mémoire de travail / gist** : état de résumé par section, table d'entités et de faits, tampon en entrée | ⏳ | réponse dont l'indice est en section 2 après lecture de la section 5, **avec citation** ; closed-book échoue |
| **R2.2** | **mémoire épisodique / relecture** : store de régions (offsets), KV avec éviction, déclencheur de relecture | ⏳ | la relecture récupère une information que le gist a perdue ; contrôle : sans le store, échec |

**Ce qui bloque** : le négatif de mémoire est établi — le réseau ne retient pas le signal à 8 pas. R2.1 doit donc commencer par
le **tampon en entrée** (qui lit déjà **+0,879**), pas par un entraînement de mémoire.

### R3 — la restitution

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R3.1** | **SFT de lecture** : réponse, résumé, extraction, refus ; jeux tenus à l'écart | ⏳ | **≥ 80 %** des instructions tenues à l'écart ; le contrôle 24/24 vus ne compte pas |
| **R3.2** | **citations et provenance** : chaque réponse cite la région et l'offset | ⏳ | exactitude de citation ; le contrôle sans citation est plus bas |

**Ce qui bloque** : N4.6 est **24/24 vus, 0/4 tenus** ; le décodeur sémantique est **sous le plancher chrF**
(12,7 / 5,3 contre 39,6). La restitution est le **chantier le plus dur** après le contexte.

### R4 — les blocs structurels

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R4.1** | **tableaux** : parseur 2D, en-têtes, cellules, opérations classiques (filtre, jointure, agrégat) | ✅ **996 cellules**, **802** exactes, texte plat **0/3** | extraction exacte sur 100 cellules ; contrôle : texte plat |
| **R4.2** | **code** : [AST](../theorie/glossaire/entrees/ast.md), portée, flux de données, exécuteur/interpréteur bloc | ✅ **294 fichiers**, **24/24** extraits, texte seul **0/3** | réponse par exécution exacte ; contrôle : lecture du texte seul |
| **R4.3** | **maths** : LaTeX/MathML, définitions, preuve ; [CAS](../theorie/glossaire/entrees/cas.md) bloc | ✅ **32 formules**, **10/10** dérivées, surface **0/3** | évaluation symbolique exacte ; contrôle : surface |
| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 %**), **préservation 90–97 %** (4 familles, propre 96,7), **colonnes 89,4 → 0,5 %**, **tableaux 92,6 %** de cellules, **trois vrais scans** (7,10 % ; et l'**ordre des colonnes** prouvé : 15,3 % contre 98,0 % en ordre inverse) | 10 pages **scannées réelles** avec vérité humaine — **non atteinte** ; le fax 1 bit et l'exposant fusionné restent des limites nommées |

**Principe** : ces blocs sont **classiques d'abord**. Le bus les accepte comme les blocs neuronaux ; un parseur
de tableaux n'a pas besoin d'être appris.

### R5 — la lecture croisée et le multilingue

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R5.1** | **multi-documents** : index, retrieval, comparaison, provenance, contradictions | ⏳ après R3 | réponse comparative avec deux sources citées ; contrôle : une seule source |
| **R5.2** | **lecture en traduction** : décodeur au-dessus du plancher chrF, puis lecture multilingue | ⏳ après B10.3 | chrF > **39,6** ; la réponse ne dépend pas de la langue source |

### Ce que R ne fait pas

- **Ce n'est pas « lire à 1 000 mots/minute »** : la revue de Rayner et al. (2016) montre que la vitesse élevée
  avec compréhension pleine n'est pas au rendez-vous ; le levier est l'**allocation**, pas le débit.
- **Ce n'est pas « ajouter des paramètres »** : à 20 000 pas, le student 21,63 M fait **3,381** contre **3,123**
  pour 11,47 M ; la capacité à budget égal donne **−8,1 %**, mais le prior domine. La structure d'abord.
- **Ce n'est pas « la vision avant le texte »** : la plupart des documents sont du texte structuré ; les parseurs
  classiques sont moins chers et mesurables. R4.4 vient après R4.1–R4.3.
- **Ce n'est pas « un résumeur avant un lecteur »** : le décodeur est sous le plancher ; on mesurerait le plancher.

**Les fiches de fonctionnalité** : [`backlog/index.md`](backlog/index.md) — une fiche par fonctionnalité R, avec le
contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse.
**Les termes** : [glossaire, famille 12](../theorie/glossaire/12-la-lecture-le-document-et-ses-mesures.md) — lecture
rapide, graphe de document, gist, mesures et blocs structurels.

---

## Ce que les deux entropies changent (22-23/11)

> Théorie : [`docs/theorie/deux-entropies.md`](../theorie/deux-entropies.md). L'entropie **alignée** (support, blocs,
> adresses) est un artefact de la symétrie de permutation, de l'init et de la base ; l'entropie **spectrale** est la
> fonction, forcée par la donnée. Trois régimes : **exploiter** la géométrie existante (coût nul), **imposer** une
> structure alignée (coût de qualité à mesurer), **chercher** dans un modèle entraîné (mesuré : nul, clos).

| programme | ce qui change |
|---|---|
| **A — le moteur** | plus de recherche de structure alignée dans les poids ; le levier est le **choix de représentation** et la **géométrie réelle** : préfixe de hubs, profil de colonnes préservé, plans de bits comme précision progressive, ordonnancement group-aware seulement, parcimonie d'**activation** comme vrai levier d'activité ; partition par **lignes** gratuite, par colonnes non |
| **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) — plus de compression après coup. **23/11** : un préfixe imposé divise le coût du support par **1,62 à 1,83** ; à **11,3 M**, 10 % de FFN coûtent **+10,8 %** de bpb et le préfixe gagne quand même (2,3409 contre 2,3576/2,3963) — la niche du format est **sous ~11 Mo** ([natif](../../reports/rapport-natif-listes-12m.md)) |
| **B — l'intelligence** | l'étage se construit sur la **géométrie sans coordonnées** (Gram, similarités) ; les groupes viennent des **activations**, jamais de la topologie des poids |
| **R — le lecteur** | la troncature et la sortie précoce se pilotent par l'**amplitude d'activation**, pas par la longueur des listes de poids ; le miroir entrée/sortie reste la règle |

**Les erreurs interdites** : croire qu'un réordonnancement révélera des groupes ; croire que le support porte le sens ;
lire la platitude d'un fichier quantifié comme celle du modèle ; attendre une géométrie variable par événement sur les
poids ; confondre coût d'exécution et coût de stockage.

## La file « jamais en attente »

Quand une ligne est bloquée (corpus, compte, matériel), on prend la suivante — et le travail ne s'arrête pas :

- **non bloqué, à faire** : **N2** (200 k pas sur le mélange 1 Go, puis R1) ; **N4** (consigne courte) ;
  **N3** (opérations natives) ; **A8.3b** (mode de lot) ; **R4.4** (les scans réels) ;
  **S** (frontière du GN, gold plus large) ;
- **gelé** : **N5** (50–100 M) — après le verdict de R11 sur le schéma ;
- **bloqué, nommé** : B1.5 (corpus d'articles), A3.4 (compte Colab), A5.4 (FPGA), A6.2 (pas de MoE local),
  B10.3 (B10.2bis mesurée, fiche au backlog) ;
- **clos** : B2.6 (le plan multi-tâches), B3 (le plan résiste), B4 (les opérateurs), B5/B6 (les jeux), B7/B8
  (langues et maîtres), C3.2 (familles), N0.3b (parité DRVM ↔ GGUF), B12.10 (intégration, négatif).

## Ce qui est bloqué, et par quoi

| ligne | bloqué par | ce qu'il faudrait |
|---|---|---|
| B1.5 prose scientifique | aucun corpus parallèle humain d'articles FR/EN | un corpus (revue, actes, manuel) traduit par des humains |
| A3.4 Colab | le compte et le runtime Colab | un compte (la recette est dans `docs/archive/colab-reparti.md`) |
| A5.4 FPGA | l'accès au rig (4 cartes + ring 40G + Ethernet, à bringup) et le programme RTL | **P1 tranché** (GPU 29,37 G > 19,3 G projetés : le débit ne justifie pas le ring) ; **l'étude des stratégies (24/11)** : le natif 11 M est dominé par l'attention (84 %), **M0/M1 hors rig avant le RTL** ; S3 si le fit (≤ 4,4 Mo), sinon S4 ; reste P0 (diagnostic du rig), P2 (ring 4,8 Go/s) et le RTL ; le PE et le lecteur existent |
| A6.2 MoE local | aucun MoE local ne tient dans 16 Go de VRAM | un MoE qui tient, ou une machine plus grande |
| B10.3 raisonnement sur `z` | le décodeur est sous le plancher chrF | une attention croisée, 20–30 articles, 3 graines |
| R4.4 les scans | pas de **vérité humaine** sur les scans réels : trois vrais scans (Internet Archive) donnent des **accords**, pas des vérités | 10 pages **scannées** avec vérité humaine ; le fax 1 bit reste une limite d'information |
| S — la banque validée | **`/paragraphes` fini** : 9/9 paragraphes, 19/19 candidats, 11 acceptés, 8 exclus, **11 verdicts committés (`389b99f`)** ; **banque 150 verdicts / 74 des 207 phrases** (35,7 %), mais la page sert les **369 candidats du 02/11** sans `profondeur` ; **rétro-traduction absente** ; **71 langues = lexique B7**, pas l'UDHR, **0/71 testée** | **migrer `/` vers la v7** (106 paires sauvées, **41** à re-juger), décider la rétro-traduction |

## Les questions ouvertes

- **R0** : un contrôleur **classique** + un modèle externe atteint-il **90 %** de la compréhension à **30 %** du
  coût sur trois types de documents ?
- **R1** : quel schéma lit **1 000 octets** sans refaire les négatifs 130–256 ? **R1.1** (état de section)
  puis **R1.2** (curriculum) tranchent ; la hiérarchie portée par N2 est écartée deux fois.
- **R2** : un **gist** explicite bat-il le **closed-book** sur une question dont l'indice est loin ?
- **N2** : le student peut-il descendre sous **2,5** de PPL — et **sur quel jeu** ? Sur le mélange
  **N2.ac** il est à **3,49** en domaine et **6,03** en littérature : le levier est **200 k pas** sur
  le 1 Go, pas le budget.
- **B10.3** : un décodeur à attention croisée dépasse-t-il le plancher **39,6** de chrF ?

## Le détail et l'histoire

- **A/B — détail mesuré** : [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md) (473 lignes,
  archive).
- **N — détail mesuré** : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) (176 lignes,
  archive).
- **Les fiches** : [`reports/README.md`](../../reports/README.md) et [`reports/INDEX.md`](../../reports/INDEX.md).
- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — 43 arêtes dures,
  3 plafonds, la [frontière](../theorie/glossaire/entrees/frontiere.md) et les sous-items.
- **Le récit daté** : [`journal/`](../../journal/README.md) ; le journal des décisions de la roadmap est dans
  [`journal/2026-10-27/decisions-roadmap.md`](../../journal/2026-10-27/decisions-roadmap.md).
- **Le concept du lecteur** : [`lecture-rapide.md`](../theorie/lecture-rapide.md) ; le **backlog** :
  [`backlog/index.md`](backlog/index.md).
