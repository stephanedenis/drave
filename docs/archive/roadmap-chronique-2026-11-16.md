# Chronique de la roadmap — 2026-11-14 au 2026-11-16

> **Document daté — dernière vérification : 2026-11-25.** Chronique extraite de
> [`roadmap.md`](../pilotage/roadmap.md) le 2026-11-25 : les résultats datés des journées J1.1–J14.2,
> T4–T6, U1–U3 et V1–V3 (produit, Panini, portes, clôture du chantier). Elle reste **vraie comme
> récit daté**, pas comme état courant — l'état est dans [`en-cours.md`](../pilotage/en-cours.md).

> **Résumé —** les mesures et les décisions du 14 au 16/11, avec leurs fiches et leurs commits ; à lire
> pour retrouver une décision, jamais pour connaître l'état du jour. **Ne pas charger par défaut.**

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

