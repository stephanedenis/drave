# Plan de session — 3e90c861-2b12-456d-9251-4f26ed24fa46

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : en pause` (arrêt) ou `État : terminé` (retrait) quand elle s'arrête.

- **Session** : `3e90c861-2b12-456d-9251-4f26ed24fa46`
- **Rôle** : **modèle linguistique fr-RSN en logique floue pour CPU**
- **Périmètre** : modèle documentaire `fr → RSN` puis `RSN → fr`, couches universelles (structure, style) et couche linguistique française, logique floue, métrique d'aller-retour, contrôles, tests CPU.
- **Fichiers réservés** : `tools/fr_rsn.py`, `tools/tests/test_fr_rsn.py`, `reports/rapport-modele-fr-rsn.md`, `reports/fr-rsn*.json`, `docs/implantation/fr-rsn.md`, `docs/pilotage/roadmap-fr-rsn.md`, `work/fr-rsn/`, `journal/sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/`.
- **Heartbeat** : 2026-12-21 17:10 EST
- **Prochaine action** : **F7-bis** — re-mesurer la morphologie française sur la définition F8 ; **T2b** côté T.
- **État** : actif

## Avancement

- **F0 ✅ fait 21/12** : `tools/fr_rsn.py` (structure/style universels flous, pack `fr`, RSN v0 étendue en annotation, réalisation 4 modes, table hors banc, banc complet, CLI), 14 tests verts ; 4 documents complets (juridique, roman/vers, théâtre, technique Markdown) : RSN valide 4/4, aller-retour complet exact 4/4 (chrF 100,00), sans style 99,37, sans structure 85,93 (signature 0/4), sémantique 18,63 (atomes 1,000, lignes 4/4), miroir hash 4/4, déterminisme 4/4, sonde de style universelle 81,25 % (nul 26,16 % ± 16,97 %, p 0,005), portabilité structure/style sur deux documents anglais ; fiche [`rapport-modele-fr-rsn.md`](../../../reports/rapport-modele-fr-rsn.md), JSON [`fr-rsn.json`](../../../reports/fr-rsn.json), spec [`fr-rsn.md`](../../../docs/implantation/fr-rsn.md), roadmap [`roadmap-fr-rsn.md`](../../../docs/pilotage/roadmap-fr-rsn.md).
- **F1b ✅ fait 21/12** : fr-rsn/1 ajoute en annotation `ponctuation` (exacte), `morphosyntaxe.ferme` (déterminants, prépositions, pronoms, conjonctions, auxiliaires) et `morphosyntaxe.traits` (nombre/genre, mode) ; table `(atome,POS,traits)` 103 entrées hors banc ; mode `semantique` **40,82** de chrF macro contre **18,63** pour `semantique_nu` (ablation) ; 4/4 RSN valides, 4/4 complets exacts, 4/4 lignes, accord atomes 1,000, hash du corps identique à fr-rsn/0, 14 tests ; JSON 10,90 Mo (ratio 18,4–29,7×) ([fiche](../../../reports/rapport-modele-fr-rsn-v1.md), [JSON](../../../reports/fr-rsn-v1.json)).
- **F1c ✅ fait 21/12** : codec compact `FRRSNC1` (magie+version+sha256(JSON canonique)+LZMA preset 6) : 4 documents 10 903 474 o JSON → **651 580 o** (ratio 0,0598, ÷16,73, **1,456× la source**), décodage identique 4/4, RSN valide 4/4, déterministe 4/4, encodage 3,25 s / décodage 0,40 s (CPU), corruptions refusées nommées ; 15 tests ([fiche](../../../reports/rapport-rsn-compact.md), [JSON](../../../reports/fr-rsn-compact.json)).
- **F2 ✅ fait 21/12** : pack `en` seul sur 3 documents anglais complets (UDHR EN, Alice EN, Roméo EN) : RSN valide 3/3, complet exact 3/3 (chrF 100), structure lignes 3/3, miroir hash 3/3, codec compact 3/3, sémantique **48,75** (nu 25,03), atomes/POS 1,000, sonde style 100 % (p 0,005) ; lexique Panini 7 542 mots (couverture 33,4–48,3 %, inconnu 51,7–66,6 %), table EN 163 entrées (germinal/en.txt, 0 ligne partagée) ; `sans_style` casse la tokenisation des tirets cadratins sur Alice/Roméo EN ; 17 tests ([fiche](../../../reports/rapport-modele-fr-rsn-en.md), [JSON](../../../reports/fr-rsn-en.json)).
- **F3 porte ✅ faite 21/12** : `tools/porte-fr-rsn.sh` verte 8 cas / 17 tests en 7,3 s (tests, CLI FR déterministe + exact, pack EN exact, sémantique/semantique_nu, codec compact + corruptions, refus CLI code 3 `FR_RSN_DOC`, vide + CPU seul sans torch) ; disque **116 portes** ([fiche](../../../reports/rapport-porte-fr-rsn.md), [JSON](../../../reports/porte-fr-rsn.json)) ; reste F3/T2 intégration.
- **F1a ✅ fait 21/12** : gold d'agent déclaré (88 blocs : 15 aléatoires par doc Gutenberg + 43 de format-rsn.md ; 16 extraits de style) ; détecteur gelé avant annotation : structure **87,50 %** (majorité 52,27 %, hasard stratifié 29,84 %, macro F1 90,54 %, p 0,001), style **93,75 %** (macro F1 96,43 %, p 0,001) ; erreurs nommées : 8 paragraphes→dialogue (Alice), 2 listes→dialogue, 1 titre→paragraphe (couverture Roméo), 1 vers→exclamatif ; 2 tests gold ([fiche](../../../reports/rapport-fr-rsn-gold.md), [JSON](../../../reports/fr-rsn-gold-mesure.json), [gold](../../../reports/fr-rsn-gold.json)).
- **F1a-bis ✅ fait 21/12** : correctif ciblé `_features_ligne` (tiret double Gutenberg `--` reconnu comme dialogue ; priorité aux listes Markdown `md_list = md_list_brut`) ; gold2 tenu à l'écart (45 blocs, 3 nouveaux documents : Monte-Cristo, Tour du monde, Trois mondes) : **93,33 %** (42/45) contre 64,44 % avant, macro F1 **95,93 %** (p 0,001) ; gold1 : **89,77 %** (79/88), macro F1 **95,24 %** (p 0,001) ; style 93,75 % inchangé ; bancs F1b/F2 inchangés sur chrF/exact/sémantique/hash, probes inchangées ; blocs : format-rsn 2 listes+2 dialogues → 4 listes, Alice 2 paragraphes→dialogues, Roméo EN 1 paragraphe→dialogue ; codec 650 872 o (1,4547×, ÷16,75) ; 3 tests gold ([fiche](../../../reports/rapport-fr-rsn-gold-bis.md), [gold2](../../../reports/fr-rsn-gold2-mesure.json)).
- **F1a-ter ✅ fait 21/12** : suppression de `quote_court`, titre 1–2 lignes en majuscules, puces `•▪◦‣`, item multi-lignes, premier tiret = dialogue, locuteur en tête de bloc ; gold1/2/3/4 **98,86/100/97,78/97,22 %** (211/214), **gold5 aveugle 96,88 %** (31/32, macro F1 0,9761, p 0,001) ; 6 types hors titre/paragraphe à 100 % sur 246 blocs ; 4 erreurs restantes = frontières titre/paragraphe ; style 93,75 % ; bancs chrF/exact/sémantique/hash inchangés ; sondes FR **93,75 %** (p 0,005) / EN 100 % (p 0,045) ; codec **652 092 o** (÷16,72) ; 17 tests modèle + 4 tests gold ([fiche](../../../reports/rapport-fr-rsn-gold-ter.md), [JSON gold5](../../../reports/fr-rsn-gold5-final.json)).
- **F4 ✅ fait 21/12** : extension lexicale anglaise opt-in (morphologie exacte de lemmes + ridge de caractères 2–4, 1 024 dim, λ 10) ; morphologie : couverture 38,76→46,84 % (+8,08 pts), chrF sémantique 48,75→**49,73** (+0,98), sémantique_nu 25,03→26,11, complet exact 3/3, lignes 3/3, hash 3/3 ; ridge : top1 30,64 % vs 26,92 %, cos 0,7807 vs 0,7654, p 0,048 (20 perm., aléa ; groupé 29,97 %/0,7830 vs 0,7712) — faible, mode complet 48,70 et hash 1/3 → non retenu ; défaut F2 inchangé ; 3 tests ([fiche](../../../reports/rapport-fr-rsn-lex-en.md), [JSON](../../../reports/fr-rsn-lex-en.json)).
- **F4-bis ✅ fait 21/12** : morphologie EN activée par défaut (`EXTENSION_LEX_EN_DEFAUT = "morphologie"`, `aucune` désactive, ridge non retenu) ; F2 re-mesuré : chrF sémantique **48,75 → 49,73** (+0,98), sémantique_nu 25,03 → 26,11, couverture moyenne **38,76 → 46,84 %**, inconnu 61,24 → 53,16 %, confiance 0,1173 → 0,1419, complet exact 3/3, lignes 3/3, hash sém. 3/3, codec 3/3 ; table anglaise 163 → **174 entrées**, 0 ligne longue partagée ; contrôles : défaut == morphologie explicite, `aucune` redonne F4 baseline 48,7549/hash 3/3, ridge 48,7036/hash 1/3 non retenu ; 24 tests (17+4+3), porte verte ; changement de défaut = RSN anglais antérieurs différents ([fiche](../../../reports/rapport-fr-rsn-lex-en-bis.md), [JSON](../../../reports/fr-rsn-lex-en-bis.json)).
- **F3/T2 ✅ partiel fr/en fait 21/12** : `tools/traduction_rsn_t2_fr_rsn.py` (API analyser/realiser/table, refus `de`/`es` `FR_RSN_LANGUE`, banc test T0) ; test T0 4 739 par. FR + 5 721 par. EN (10 460 uniques, 2,41 Mo) : RSN valides 100 %, complet exact 100 %, sémantique **FR 44,09 / EN 49,11** contre nu 18,02 / 21,64 (+26,07 / +27,47), lignes 100 % / 94,49 %, miroir hash 100 %, accord atomes 1,000, déterminisme 50/50, fuite lignes longues train/test 0, tables 117/180 entrées apprises sur train T0 ; durée 93,1 s ; parité Python/Rust non faite ; 2 tests ([fiche](../../../reports/rapport-traduction-rsn-t2-fr-rsn.md), [JSON](../../../reports/fr-rsn-t2.json), [spec](../../../docs/implantation/modules-langue-fr-rsn.md)).
- **F1a-quater ✅ fait 21/12** : règles titre (`court` plateau 1 car., couverture Gutenberg, en-têtes numérotés 1–2 lignes, marqueurs `***` non titres) → **6 golds 100 %** (280/280, macro F1 1,000, p 0,001), **gold6 aveugle 34/34** (plus d'erreur résiduelle) ; style 93,75 % inchangé ; bancs chrF/exact/sémantique/hash/sondes/T2 inchangés hors temps (T2 88,5 s), blocs titres enrichis (Alice FR 60, Roméo FR 74, Alice EN 15, Roméo EN 32), codec **651 028 o** (1,455× source, ÷16,75), style écart F1b 0,012–0,237 ([fiche](../../../reports/rapport-fr-rsn-gold-quater.md), [JSON](../../../reports/fr-rsn-gold-quater.json)).
- **F6 ✅ fait 21/12** : dérivation morphologique EN contrôlée par POS (NOUN : -ness/-ity/-ment/-ation/-tion/-sion ; ADJ : -ful/-less/-able/-ible/-ous/-ive/-al/-er/-est) après flexions, vecteur V14 exact de la base ; F2 couverture **46,84 → 47,99 %**, sémantique **49,73 → 49,82**, nu 26,11 → 26,24, hash 3/3, exact 3/3, table 174 ; T2 EN couverture 43,14 → **43,58 %**, sémantique 49,11 → **49,14**, nu 21,67, table 181, hash 100 %, fuite 0 ; FR T2 inchangé ; contrôle sans POS rejeté (faux better→bet, master→mast, peter→pet, hatter→hat, dinner→din, mansion→mane) ; 4 tests extension ([fiche](../../../reports/rapport-fr-rsn-lex-en-derivation.md), [JSON](../../../reports/fr-rsn-lex-en-derivation.json)).
- **F5 ✅ fait 21/12** : gold de style élargi 28 extraits / 7 dimensions (4/classe ; 16 F1a + 4 exclamatifs + 4 interrogatifs + 4 narration choisis par contenu), labels acceptables co-actifs ; strict **78,57 %** (22/28), acceptable **100 %** (28/28), top-2 **100 %**, majorité 14,29 %, p 0,001 (nul strict 14,29 % ± 6,34 %, max 39,29 %) ; 6 erreurs strictes = co-activations (vers/exclamatif 1, dialogue/exclamatif 1, interrogatif/exclamatif 2, dialogue/interrogatif 2) ; interrogatif 0/4 strict mais 4/4 acceptable/top-2 ; modèle de style inchangé, sondes FR 93,75 % / EN 100 % ; 5 tests gold ([fiche](../../../reports/rapport-fr-rsn-gold-style.md), [JSON](../../../reports/fr-rsn-style-mesure.json)).
- **F7 ✅ fait 21/12 (opt-in, mixte)** : extension morphologique française POS-gatée (`tools/fr_rsn_lex_fr.py`, `extension_lexicale_fr`, `--extension-lex-fr`, défaut `aucune`) ; T2 FR (4 739 par.) couverture 0,5728 → **0,5868**, sémantique 44,0907 → **44,1386**, nu 18,0176 → 18,0269, table 117 → 122, hash/lignes 100 %, exact 100 % ; F1b (4 docs) couverture en hausse (UDHR 0,7185 → 0,7699) mais sémantique 40,8193 → **40,6656** (−0,1537), nu 18,6340 → 18,5731, hash sémantique 1/4 → **0/4** (UDHR perdu) → **non activée par défaut** ; faux positifs possibles (berline→berlin, sire→sir, subite→subit), `quelque`/`sans` exclus ; 2 tests ([fiche](../../../reports/rapport-fr-rsn-lex-fr.md), [JSON](../../../reports/fr-rsn-lex-fr.json)).
- **F8 ✅ fait 21/12** : mots fermés exclus du contenu FR par `_est_ferme` dans `_info_contenu_fr` (même filtre que le pack EN) ; F1b sémantique **40,82 → 41,31**, nu 18,59, couverture UDHR 0,7513, Alice 0,6116, Roméo 0,6350, format 0,5259, RSN 4/4, exact 4/4, hash sem 1/4 inchangé ; T2 FR couverture **0,5728 → 0,6774**, sémantique 44,0907 inchangé, nu 18,0176 → 17,5170, delta 26,57, table 117 → 115, hash/lignes 100 % ; EN T2 inchangé ; codec 651 028 → **647 100 o** (1,446× source, ÷16,85) ; test borne UDHR 0,73–0,78 ; 30 tests ([fiche](../../../reports/rapport-fr-rsn-fermes-fr.md), [JSON](../../../reports/fr-rsn-fermes-fr.json)).
- **Limites nommées** : 4 documents FR + 3 EN, golds d'agent pas humains, gold1–5 ont guidé une règle (gold6 seul aveugle, 34 blocs), 100 % sur 280 blocs ne garantit pas tout texte, gold style 28 extraits choisis par contenu et labels acceptables posés après lecture, découpage du modèle, règles dédiées aux conventions Gutenberg/sections, morphologie+dérivation EN limitées (faux positifs rares, sens dérivé approximé), morphologie FR opt-in aux règles régulières et faux positifs (non défaut, à re-mesurer après F8), définition du contenu FR modifiée par F8, ridge faible non retenu, changement de défaut EN, T2 fr/en seulement (de/es refusés), parité Rust absente, mode complet réversible par construction, morphosyntaxe fermée stockée en annotation, traits heuristiques, conteneur compact = stockage (pas sémantique, sha non signé), lexique EN Panini externe et partiel, porte non rejouée dans la passe complète.

## Mandat (2026-12-21)

Le modèle **fr-RSN** n'est pas un n-gramme : il analyse des **documents complets** vers une
RSN documentaire en logique floue, puis réalise `RSN → fr`. La métrique principale est
l'**aller-retour** (`fr → RSN → fr` comparé au document source) ; elle se double de la
fidélité de structure et de style (aspects **non propres au français**, réutilisables pour
d'autres langues) et de la couche linguistique française (POS, rôles, atomes V14 flous,
couverture/`inconnu`/Ł3). CPU seulement, déterministe, sans réseau.

## Architecture visée (v0)

1. **Couche structure (universelle)** : lignes, blocs, mise en page (espaces, retours, indentation),
   types de blocs flous (titre, paragraphe, vers, dialogue, liste, tableau, code, citation) par
   fonctions d'appartenance et opérateurs flous ; dérivation du type par maximum.
2. **Couche style (universelle)** : traits typographiques (apostrophe, guillemets, tiret) et
   degrés flous de style (vers, dialogue, technique, prose dense, exclamatif, interrogatif,
   narration) à partir de traits de mise en page, ponctuation et rythme ; mesures de séparation
   et contrôles.
3. **Couche linguistique française** : tokenisation et POS heuristiques existants
   (`bloc_linguistique`), mots de contenu, degrés V14 par le lexique consolidé
   (`calibration_v14`), agrégat annotation (`degres`, `confiance`, `inconnu`, `couverture`,
   `statut_l3`), atomes dominants et forme canonique des unités.
4. **Corps RSN v0 exact** : `atomes` (comptes), `ordre` (un symbole par unité, `·` sinon),
   `niveaux` (POS par unité), produit de premiers et hash SHA-256 via `rsn_codec.encoder`,
   validation `rsn_codec.verifier`.
5. **Réalisation `RSN → fr`** : rendu à partir des couches ; modes `complet`, `sans_style`,
   `sans_structure`, et `semantique` (sans formes lexicales, table de réalisation
   `(atome, POS) → forme` apprise sur un document d'entraînement hors banc).
6. **Banc** : documents français complets hétérogènes (juridique, roman/vers, théâtre, technique
   structuré) ; métriques : chrF, fidélité de structure, accord de style, identité RSN
   (sac/ordre/hash) après ré-analyse ; contrôles : copie source, sortie vide, blocs mélangés,
   motifs mélangés, style coupé, structure aplatie, table de réalisation entraînée sur un autre
   corpus ; CPU (ms, octets RSN/source, déterminisme).
7. **Portabilité** : la couche structure/style doit tourner sans pack français sur un document
   anglais (test + mesure) — preuve que les aspects universels ne sont pas français.

## Premiers pas

1. Prototype rapide de tokenisation/POS/POS alignement sur les 4 documents du banc ; vérifier
   que la structure et les traits de style se calculent sans le pack français.
2. Écrire `tools/fr_rsn.py` (analyse, réalisation, banc, CLI), `tools/tests/test_fr_rsn.py`.
3. Mesurer, ajuster les seuils flous **avant** de regarder le test s'il y a des décisions
   apprises (la table de réalisation est apprise sur un document séparé uniquement).
4. Fiche `reports/rapport-modele-fr-rsn.md`, JSON strict `reports/fr-rsn.json`,
   `docs/implantation/fr-rsn.md`, roadmap/en-cours/journal, revue docs, portes ciblées, commit.
