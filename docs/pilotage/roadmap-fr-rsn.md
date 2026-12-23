# Roadmap — programme F : fr-RSN, modèle linguistique en logique floue (CPU)

> **Session `3e90c861` archivée le 2026-12-23** : F0→F9-ter/F7-ter livrés, 32 tests, 10 portes ciblées vertes ; voir [`cloture.md`](../../journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/cloture.md) et [`etat-transfere.md`](../../journal/2026-12-21/etat-transfere.md).
>
> **Résumé.** Programme F (21/12/2026) : modèle **fr-RSN** flou CPU qui analyse des
> documents complets `fr→RSN` (structure/style universels + pack linguistique) puis réalise
> `RSN→fr`, sans n-gramme. **F0→F7, F3/T2 et F1a→F1a-quater faits** : 4 documents FR,
> complet exact 4/4 (chrF 100), sémantique FR **41,31** vs nu 18,59 (F8 fermés exclus), codec compact
> **647 100 o** (1,45× source), **6 golds structure 100 %** (280/280, gold6 aveugle 34/34),
> style élargi strict 78,57 % / acceptable 100 %, pack EN sémantique **49,82** (couverture
> 47,99 %, morphologie + dérivation), modules T2 fr/en sur test T0 10 460 par. (RSN 100 %, FR couverture 67,74 %, sémantique FR 44,09 / EN 49,14, hash 100 %, fuite 0, `de`/`es` refusés), porte
> `porte-fr-rsn` verte 8 cas / 17 tests (116 portes) ; F7 morphologie FR opt-in (T2 FR
> 58,68 %, F1b 40,67 / hash perdu → non défaut). **Prochain : F7-bis** (faux positifs
> morphologie FR) et **T2b** `de`/`es` + Rust côté T. **Ne pas charger** pour une autre
> tâche : état courant [`en-cours.md`](en-cours.md).

## 1. Pourquoi cette ligne

La demande du 21/12 : *« travaille sur un modèle linguistique fr-rsn en logique floue pour
cpu »*, précisée par l'humain : **pas n-gram**, **analyse des documents complets fr-rsn puis
rsn-fr comme métrique**, avec les aspects **non propres au français** (structure du document,
style) en plus des aspects plus purement linguistiques. Cette ligne n'est pas la priorité T
(traduction) ni N6 (natif) : elle fournit un **analyseur/réalisateur documentaire** réutilisable
pour T2 (modules langue) et les trois mondes.

## 2. Les chantiers F

| # | chantier | contrat / livrable | porte / critère | état |
|---|---|---|---|---|
| **F0** ✅ | Le modèle fr-RSN et le banc d'aller-retour | `tools/fr_rsn.py` : structure/style universels flous + pack français (POS, atomes V14, Ł3), RSN v0 étendue en annotation, réalisation 4 modes, table de réalisation hors banc ; banc 4 documents complets ; contrôles copie/vide/blocs mélangés/ablations/refus/déterminisme ; 14 tests | RSN valide 4/4, aller-retour complet exact 4/4 (chrF 100), structure/style mesurés, JSON strict, test verts | ✅ **fait 21/12** ([fiche](../../reports/rapport-modele-fr-rsn.md)) |
| **F1b** ✅ | Réalisation sémantique enrichie (fr-rsn/1) | couches `ponctuation`, `morphosyntaxe` fermée et traits abstraits en annotation ; table `(atome, POS, traits)` de 103 entrées ; modes `semantique` et `semantique_nu` | chrF sémantique 18,63 → **40,82** ; 4/4 complets exacts, 4/4 RSN valides ; 14 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-modele-fr-rsn-v1.md)) |
| **F1a** ✅ | Gold structure/style déclaré | 88 blocs (15 aléatoires par document Gutenberg + 43 de format-rsn) et 16 extraits de style ; détecteur gelé avant annotation ; outils d'évaluation et tests | structure **87,50 %** (majorité 52,27 %, hasard 29,84 %, macro F1 90,54 %, p 0,001) ; style **93,75 %** (macro F1 96,43 %, p 0,001) ; erreurs nommées | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-gold.md)) |
| **F1a-bis** ✅ | Correction dialogue/liste + gold tenu à l'écart | tiret `--` Gutenberg reconnu, priorité liste Markdown, gold2 de 45 blocs sur 3 nouveaux documents (Monte-Cristo, Tour du monde, Trois mondes) | gold2 64,44 → **93,33 %** (macro F1 69,16 → **95,93 %**, p 0,001), gold1 87,50 → **89,77 %** (macro F1 95,24 %), bancs F1b/F2 inchangés (hors comptes de blocs/650 872 o codec), 3 tests gold | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-gold-bis.md)) |
| **F1a-ter** ✅ | Prose citée, titres 2 lignes, listes/dialogues | suppression de `quote_court` ; titre 1–2 lignes en majuscules ; puces `•▪◦‣` ; item multi-lignes ; premier tiret = dialogue ; locuteur en tête de bloc | gold1/2/3/4 **98,86/100/97,78/97,22 %** (211/214), gold5 aveugle **96,88 %** (31/32, macro F1 0,9761, p 0,001) ; 6 types hors titre/paragraphe à 100 % ; style 93,75 % | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-gold-ter.md)) |
| **F1a-quater** ✅ | Titres/couvertures et numéraux | `court` plateau bas 1 car., couverture Gutenberg, en-têtes numérotés 1–2 lignes, marqueurs `***` non titres ; gold6 aveugle 34 blocs | **6 golds 100 %** (280/280, macro F1 1,000, p 0,001), gold6 aveugle **34/34**, style 93,75 % ; bancs sémantiques/hash inchangés, titres EN/FR enrichis, codec **651 028 o**, T2 identique hors temps | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-gold-quater.md)) |
| **F7** ✅ | Extension morphologique française (opt-in) | règles POS-gatées (pluriel/féminin NOUN/ADJ, `-ment` ADV, conjugaisons VERB, `-é/-ant` ADJ/VERB), fermés exclus, base `qu` refusée ; F1b et T2 FR avant/après | T2 FR couverture **57,28 → 58,68 %**, sémantique **44,09 → 44,14**, hash 100 % ; F1b sémantique **40,82 → 40,67**, hash UDHR 1/4 → 0/4 → **non retenu par défaut** ; 2 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-fr.md)) |
| **F6** ✅ | Dérivation morphologique anglaise | dérivations POS-gatées (NOUN : `-ness/-ity/-ment/-ation/-tion/-sion` ; ADJ : `-ful/-less/-able/-ible/-ous/-ive/-al/-er/-est`) après flexions ; vecteur V14 exact de la base | F2 couverture **46,84 → 47,99 %**, sémantique **49,73 → 49,82**, nu 26,24, hash 3/3 ; T2 EN couverture 43,14 → **43,58 %**, sémantique 49,11 → **49,14**, table 181 ; contrôle sans POS rejeté ; 4 tests extension | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-en-derivation.md)) |
| **F5** ✅ | Gold de style élargi | 28 extraits (7 dimensions, 4/classe ; 16 F1a + 12 choisis par contenu), évaluation stricte/acceptable/top-2, 1 000 permutations | strict **78,57 %** (22/28), acceptable **100 %** (28/28), top-2 **100 %**, majorité 14,29 %, p 0,001 ; 6 erreurs = co-activations ; modèle inchangé ; 5 tests gold | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-gold-style.md)) |
| **F8** ✅ | Mots fermés exclus du contenu FR | `_est_ferme` dans `_info_contenu_fr` (même filtre que le pack EN) ; F1b/T2 FR/codec/EN re-mesurés | F1b sémantique **40,82 → 41,31**, nu 18,59, hash 1/4 inchangé ; couverture UDHR 75,13 %, Alice 61,16 %, Roméo 63,50 %, format 52,59 % ; T2 FR couverture **57,28 → 67,74 %**, sémantique 44,09, nu 17,52, delta 26,57, table 115 ; codec **647 100 o** (÷16,85) ; EN inchangé ; 30 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-fermes-fr.md)) |
| **F7-bis** ✅ | Re-mesurer la morphologie FR après F8 | F7 opt-in re-mesuré sur contenu fermé exclu (F8), F1b et T2 FR avant/après | T2 FR couverture **67,74 → 69,48 %**, sémantique **44,09 → 44,14**, table 115 → 120, hash 100 % ; F1b sémantique **41,31 → 41,21**, hash UDHR 1/4 → 0/4 → **opt-in maintenu** | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-fr-bis.md)) |
| **F7-ter** ✅ | Morphologie FR dans T2 FR seulement | `EXTENSION_LEX_FR_T2="morphologie"` dans `traduction_rsn_t2_fr_rsn.py` ; F1b/fr_rsn gardent `aucune` ; CLI `--extension-lex-fr` | T2 FR couverture **67,74 → 69,48 %**, sémantique **44,0907 → 44,1386**, nu 17,5253, delta 26,6133, table 115 → **120**, RSN/exact/lignes/hash 100 % ; T2 EN inchangé ; F1b 41,31 inchangé ; 2 tests T2 | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-fr-ter.md)) |
| **F7-quater** (prochaine) | Faux positifs morphologie FR | réduire `berline→berlin`, `sire→sir`, `subite→subit`, re-mesurer T2 FR | couverture maintenue, faux positifs réduits | ⏳ à faire |
| **F9** ✅ | Rendement : banc T2 parallèle | pool `fork` par blocs de 64 paragraphes, tables/lexiques en copy-on-write, agrégation ordonnée, jobs 1/8/16/32 | évaluation FR ×11,64–15,40 (29,33 → 1,90–2,52 s), EN ×12,06–15,45 (35,42 → 2,29–2,94 s), `cpu/wall` 26,5–27,0 ; **égalité stricte** T2 et entre jobs ; total à froid 92,8 → 32,4 s (×2,86), tables 28,03 s non parallélisées ; 1 test | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-rendement.md)) |
| **F9-bis** ✅ | Cache disque des tables | `table-fr/en-<sha>.json` (version + langue + sha256 train), écriture/relecture, équivalence, jobs 1/32 ; total à chaud | tables 3,1–4,2 Ko, lecture < 1 ms, équivalentes ; total chaud **4,12 s** (FR 1,86 + EN 2,26) vs 92,8 s séquentiel froid (**×22,5**) et 32,4 s parallèle froid (**×7,9**) ; égalité stricte T2 ; 2 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-rendement-bis.md)) |
| **F9-ter** ✅ | Cache fiable + rendement | clé `v2` version+langue+**sha256(code 4 sources)**+sha256(train), écriture atomique temporaire+`os.replace`, `sha256_code` contrôlé ; jobs 1/32 sur T2 F7-ter | tables 120/181 (3 293/4 269 o), froides 27,392 s ; éval FR 1,901 s (×15,58), EN 2,211 s (×15,63) ; total à chaud **4,11 s** (×22,3 vs 91,6 s froid) ; égalité stricte T2 ; 2 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-rendement-ter.md)) |
| **F9-quater** (prochaine) | Cache d'analyses / Rust | cache par `(sha256(texte), options)`, port Rust ciblé | analyses répétées accélérées, parité Rust | ⏳ à faire |
| **F4** ✅ | Extension du lexique anglais (opt-in) | repli morphologique exact (suffixes réguliers) + ridge de caractères 2–4 (1 024 dim, λ 10) évalué sur 2 découpes 80/20 (aléa/groupée), baselines constante/majorité, 20 permutations des cibles ; aval 3 documents × 3 modes | morphologie **couverture 38,76 → 46,84 %**, chrF sém. **48,75 → 49,73**, hash 3/3 ; ridge **faible** (top1 30,64 vs 26,92 %, cos 0,7807 vs 0,7654, p 0,048), mode complet 48,70 et hash 1/3 → non retenu ; défaut F2 inchangé ; 3 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-en.md)) |
| **F4-bis** ✅ | Morphologie par défaut | `EXTENSION_LEX_EN_DEFAUT = "morphologie"` ; `aucune` désactive ; F2/JSON/fiche mis à jour ; ridge non retenu | F2 **49,73** (+0,98), couverture **46,84 %** (+8,08 pts), nu 26,11, hash 3/3, table 174 entrées ; 24 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-fr-rsn-lex-en-bis.md)) |
| **F1c** ✅ | Codec compact RSN (`FRRSNC1`) | enveloppe LZMA + sha256 du JSON canonique, API/CLI, refus nommés, banc 4 documents | 10,90 Mo → **651,6 ko** (1,46× source, ÷16,73), décodage exact 4/4, déterministe 4/4, 15 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-rsn-compact.md)) |
| **F2** ✅ | Portabilité linguistique : pack `en` | même moteur universel + POS `en`, lexique V14 Panini 7 542 mots, morphologie par défaut (F4-bis), table anglaise 174 entrées (`germinal/en.txt`, 0 ligne partagée) ; 3 documents anglais | RSN valide 3/3, complet exact 3/3 (chrF 100), structure lignes 3/3, miroir hash 3/3, codec compact 3/3, sémantique **49,82** vs nu 26,24, sonde style 100 % (p 0,045) ; 17 tests | ✅ **fait 21/12** ([fiche](../../reports/rapport-modele-fr-rsn-en.md)) |
| **F3** ✅ | Porte et intégration T2 | **porte `porte-fr-rsn.sh`** (8 cas, 17 tests, CPU seul) + **modules T2 `fr`/`en`** (`traduction_rsn_t2_fr_rsn.py`) : contrat, tables T0 train, banc test T0, refus `de`/`es` | porte verte (116 portes) ; T0 test 10 460 par. : RSN 100 %, complet 100 %, sémantique FR 44,09 / EN 49,14 vs nu 17,52 / 21,67, hash 100 %, fuite 0 ; parité Rust non faite | ✅ **fait 21/12** ([porte](../../reports/rapport-porte-fr-rsn.md), [T2](../../reports/rapport-traduction-rsn-t2-fr-rsn.md)) |

## 3. Ordre et dépendances

1. **F0 fait le 21/12** : le contrat de couches et le banc sont figés ; il n'y a plus de
   n-gramme, la métrique est l'aller-retour sur documents complets, et les aspects universels
   (structure, style) sont mesurés séparément de la couche française.
2. **F1a→F1a-quater, F1b et F1c faits le 21/12** : le mode sémantique double son chrF
   (18,63 → 40,82), le conteneur compact divise le JSON par 16,75 (1,46× source), les six
   golds de structure atteignent **100 %** (280/280 blocs, gold6 aveugle 34/34), style
   93,75 % ; **F5** (gold de style élargi) ou **F6** (dérivation EN) restent avant d'élargir.
3. **F2 fait le 21/12** : le pack `en` remplace seul le pack linguistique (POS, lexique,
   mots fermés, traits, table) et tient le même contrat RSN sur 3 documents anglais complets ;
   la séparation universel/spécifique tient, avec un lexique anglais encore petit (33–48 %
   de couverture des mots de contenu).
4. **F3 faite le 21/12** : le contrat fr-RSN est verrouillé par `porte-fr-rsn` (8 cas,
   17 tests) et les modules T2 `fr`/`en` sont branchés et mesurés sur le test T0 (tables
   train T0, `de`/`es` refusés, parité Rust non faite).

## 4. Décisions humaines / questions ouvertes

- **Gold structure/style** : un échantillon annoté par l'humain (ou une validation d'un
  tirage) est-il disponible ? Sinon, un gold semi-automatique déclaré (règles de mise en
  page) serait un contrôle plus faible — à trancher en F1.
- **Langue suivante** : `en` est fait (F2) avec un lexique Panini de 7 542 mots ; faut-il un
  lexique anglais appris comme le V14 français (couverture 33–48 % à relever), ou passer à
  `de`/`es` selon le corpus T0 ?
- **Compression** : F1c a mesuré le conteneur `FRRSNC1` (1,46× la source) ; reste à décider
  s'il faut le brancher dans T2/le stockage versionné ou garder le JSON canonique comme
  source d'analyse.

## 5. Voir aussi

- [La fiche F0](../../reports/rapport-modele-fr-rsn.md) · [JSON F0](../../reports/fr-rsn.json)
- [La fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md) · [JSON F1b](../../reports/fr-rsn-v1.json)
- [La fiche F1c](../../reports/rapport-rsn-compact.md) · [JSON F1c](../../reports/fr-rsn-compact.json)
- [La fiche F2](../../reports/rapport-modele-fr-rsn-en.md) · [JSON F2](../../reports/fr-rsn-en.json)
- [La fiche F3 porte](../../reports/rapport-porte-fr-rsn.md) · [JSON porte](../../reports/porte-fr-rsn.json)
- [La fiche F1a gold](../../reports/rapport-fr-rsn-gold.md) · [JSON gold](../../reports/fr-rsn-gold-mesure.json)
- [La fiche F1a-bis](../../reports/rapport-fr-rsn-gold-bis.md) · [JSON gold2](../../reports/fr-rsn-gold2-mesure.json) · [JSON gold1 v2](../../reports/fr-rsn-gold-v2-mesure.json)
- [La fiche F1a-ter](../../reports/rapport-fr-rsn-gold-ter.md) · [JSON gold5 aveugle](../../reports/fr-rsn-gold5-final.json) · [JSON gold3](../../reports/fr-rsn-gold3-final.json) · [JSON gold4](../../reports/fr-rsn-gold4-final.json)
- [La fiche F4](../../reports/rapport-fr-rsn-lex-en.md) · [JSON F4](../../reports/fr-rsn-lex-en.json)
- [La fiche F4-bis](../../reports/rapport-fr-rsn-lex-en-bis.md) · [JSON F4-bis](../../reports/fr-rsn-lex-en-bis.json)
- [La fiche F3/T2](../../reports/rapport-traduction-rsn-t2-fr-rsn.md) · [JSON T2](../../reports/fr-rsn-t2.json) · [spec T2](../../docs/implantation/modules-langue-fr-rsn.md)
- [La fiche F1a-quater](../../reports/rapport-fr-rsn-gold-quater.md) · [JSON 6 golds](../../reports/fr-rsn-gold-quater.json) · [gold6](../../reports/fr-rsn-gold6-final.json)
- [La fiche F6](../../reports/rapport-fr-rsn-lex-en-derivation.md) · [JSON F6](../../reports/fr-rsn-lex-en-derivation.json)
- [La fiche F5](../../reports/rapport-fr-rsn-gold-style.md) · [JSON F5](../../reports/fr-rsn-style-mesure.json) · [gold style](../../reports/fr-rsn-gold-style.json)
- [La fiche F7](../../reports/rapport-fr-rsn-lex-fr.md) · [JSON F7](../../reports/fr-rsn-lex-fr.json)
- [La fiche F8](../../reports/rapport-fr-rsn-fermes-fr.md) · [JSON F8](../../reports/fr-rsn-fermes-fr.json)
- [La fiche F7-bis](../../reports/rapport-fr-rsn-lex-fr-bis.md) · [JSON F7-bis](../../reports/fr-rsn-lex-fr-bis.json)
- [La fiche F9](../../reports/rapport-fr-rsn-rendement.md) · [JSON F9](../../reports/fr-rsn-rendement.json)
- [La fiche F9-bis](../../reports/rapport-fr-rsn-rendement-bis.md) · [JSON F9-bis](../../reports/fr-rsn-rendement-bis.json)
- [La fiche F7-ter](../../reports/rapport-fr-rsn-lex-fr-ter.md) · [JSON F7-ter](../../reports/fr-rsn-lex-fr-ter.json)
- [La fiche F9-ter](../../reports/rapport-fr-rsn-rendement-ter.md) · [JSON F9-ter](../../reports/fr-rsn-rendement-ter.json)
- [Spécification fr-RSN](../implantation/fr-rsn.md) · [Format RSN v0](../implantation/format-rsn.md)
- [Roadmap maître](roadmap.md) · [En-cours](en-cours.md) · [Session F](../../journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/plan.md)
- [Programme T](roadmap-t-traduction.md) · [Trois mondes](../theorie/trois-mondes.md)
