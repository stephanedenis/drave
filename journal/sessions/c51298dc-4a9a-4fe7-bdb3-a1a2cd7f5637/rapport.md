# Session c51298dc — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c51298dc-4a9a-4fe7-bdb3-a1a2cd7f5637` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 15:03 |
| Durée | 0.5 h |
| Tours | 1 |
| Messages | 75 |
| Appels d'outils | 101 |
| Fichiers touchés | 6 |
| Commandes | 65 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.  MISSION : **décider, avec les données, le seuil des textes courts de la campagne OCR** — et mesurer ce … [2280 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiff … [2560 caractères tronqués]

*101 appels d'outils.* Actions notables :

- bash — List reports and work directories
- bash — Inspect RSN OCR directory and index
- bash — Read campaign state and report
- bash — Read state, errors, tool
- bash — Analyze ocr-index structure and success stats
- bash — Read etat_ocr.py
- bash — Read ocr_scans.py first part
- bash — Find campaign logs
- bash — Read prior echantillon script and log
- bash — Check reports for OCR artifacts and git status
- bash — Read seuil sample log
- bash — Check error docs paths exist
- bash — Read echantillon_seuil script
- bash — Read first lines of sample log
- … et 73 autres

**Synthèse produite :**

⏵ Mission terminée — synthèse et fichiers livrés

\## Seuil recommandé : **50 caractères, inchangé**

Le lot « pages au texte < 50 car. » n'est pas un lot de textes courts : c'est un lot **vide**. La campagne rejette sur le texte **total du document** (jusqu'à 40 pages), et **aucun des 645 documents n'atteint 50 caractères** — maximum 48, 80,6 % à 0. Baisser le seuil ne récupère que des miettes ; le monter ne récupère rien.

\### Les chiffres

| mesure | valeur |
|---|---:|
| documents ré-OCRés (même pipeline que la campagne) | **645** |
| 0 caractère / ≥ 50 caractères | **520 (80,6 %)** / **0** |
| caractères totaux du lot | **1 909** (moyenne 3,0 ; max 48) |
| doublons exacts (MD5) | 28 → **617 uniques** |
| pages / documents à 1 page | 1 266 / **628** |
| composition | **605/645 = `f*.pdf`** (corpus d'épreuves) ; 40 lignes de bibliothèque = **12 documents uniques** |
| coût du ré-OCR | **457 s** (0,71 s/doc ; 3,7 min de mur à 2 processus) |

**Seuils** (documents repris / uniques / caractères) : 1 → 125/109/1 909 · 10 → 81/67/1 658 (20,5 car./doc, **37 mots-types hors chemin, 51/125 textes sans aucun mot nouveau**) · 20 → 26/16/898 · 50 → 0 · 100 et 200 → 0 récupéré, ≥ 18 et ≥ 28 artefacts déjà acceptés exclus (0,06 % des jetons). Signables techniquement, mais à **couverture 0,0**.

**Échantillon** (10 textes distincts les plus longs, le meilleur cas) : **1 page de garde, 9 bruit, 0 utile**. Seul cas : `CI.pdf` « Android Continuous Integration And Deployment » (45 car.). Trois textes recopient littéralement le nom de fichier. **Contrôle négatif 300 dpi** : 0 caractère sur l'Arduino 96 p et Mathematica 31 p — le vide est dans le PDF.

\### Actions séparées (pas des seuils)
1. Sauver nommément `CI.pdf` (1 doc) si utile.
2. Porter `car_total` dans l'index OCR et, si la pureté prime, filtrer l'**index** à 150 car. (retire 28 artefacts, coût nul).
3. **Re-télécharger ?** Oui, mais **les 63 lignes de bibliothèque (51 noms distincts)**, pas les 148 `f*.pdf` (9,3 Go de corpus d'épreuves). Les 14 délais `pdfinfo` vérifiés à 120 s + `gs` : 13/14 sans pages, 1 avec 1 page.

\### Fichiers
- `reports/rapport-ocr-seuil.md` — la fiche (distribution, seuils, échantillon, risques, suite)
- `reports/ocr-seuil.json` — les mêmes chiffres + le bloc `decision`
- `work/ocr-seuil/` — scripts et sorties brutes (gitignoré)

**Ce qui manque** : WER non mesuré (R4.4) ; banc de recherche n = 5, trop petit pour mesurer l'apport de 37 mots ; 96 pages des Arduino non lues au-delà de 40 ; 
… [92 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/classer.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/reocr.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/reocr_succes.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/verifier_delais.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/ocr-seuil/analyser.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-ocr-seuil.md` | 1 | 13 |

### Commandes exécutées (échantillon)

- **T1** List reports and work directories
- **T1** Inspect RSN OCR directory and index
- **T1** Read campaign state and report
- **T1** Read state, errors, tool
- **T1** Analyze ocr-index structure and success stats
- **T1** Read etat_ocr.py
- **T1** Read ocr_scans.py first part
- **T1** Find campaign logs
- **T1** Read prior echantillon script and log
- **T1** Check reports for OCR artifacts and git status
- **T1** Read seuil sample log
- **T1** Check error docs paths exist
- **T1** Read echantillon_seuil script
- **T1** Read first lines of sample log
- **T1** Check PDF tools and PIL availability
- **T1** Success token distribution and low-token docs
- **T1** Check load, processes, tesseract
- **T1** List tesseract languages
- **T1** Run classification of 947 failures
- **T1** Error paths by source, extension, folder
- **T1** Re-OCR shard 0
- **T1** Re-OCR shard 1
- **T1** Analyze pages_sans_texte class
- **T1** Analyze sans_pages and tiny pages
- **T1** Read prior OCR pdf report
- **T1** Check re-OCR progress
- **T1** List real library docs in short-text lot
- **T1** List books without pages and inspect OCR terms index
- **T1** Read search bench OCR files
- **T1** Check re-OCR partial distribution
- **T1** Check multi-page real docs re-OCR
- **T1** Total bytes of 645 lot
- **T1** Find search code using OCR terms
- **T1** List low-token successes and save ids
- **T1** Launch MD5 dedup of short-text lot
- **T1** Re-OCR short accepted successes
- **T1** Read search index construction
- **T1** Fix import and run short-success re-OCR
- **T1** Final distribution of short-text lot
- **T1** Verify timeout docs with long pdfinfo and gs
- … et 25 autres

## 4. Mesures et résultats marquants

- **T1** `> traités, **285 succès** (23,1 %), **947 erreurs** (76,9 %), **4 h 37** au script`
- **T1** `> 1 232 « texte vide » ne sont **pas** 1 232 scans : **23,1 % seulement rendent un texte**. Les`
- **T1** `| succès | **285** (23,1 %) |`
- **T1** `| erreurs | **947** (76,9 %) |`
- **T1** `| langues (succès) | fra **186** (65,3 %) · eng **99** (34,7 %) |`
- **T1** `| `Bibliotheque` | 49 | 17 | 25,8 % |`
- **T1** `| `Biblio` (dont `catalogue`) | 194 | 92 | 32,2 % |`
- **T1** `| `pdf` (les `f*.pdf`) | 42 | 838 | **95,2 %** |`
- **T1** `| page minuscule (< 1 pouce) | **91** | 10,96 × 13,95 pts → 23 × 29 px à 150 dpi : illisible par construction |`
- **T1** `n'atteint 50. La perte du seuil est donc **marginale** (~10 % de textes de 13 caractères), pas`
- **T1** `minuscules (23 × 29 px), bandes (288,5 × 23,6 pts), PDF corrompus (xref, « Illegal character »,`
- **T1** `3. **Le seuil de 50 caractères** écarte ~10 % de textes très courts (13 caractères mesurés) ;`
- **T1** `3 j · 1 p · couv 0.0 · 1479 ms · Linux/004.0 CS General/004.0 Inconnu(e) 2025, CarreMaison template.pdf`
- **T1** `3 j · 1 p · couv 0.0 · 1579 ms · ate (1046)/004.0 Inconnu(e) 2025, CarreMaison templat - Inconnu(e).pdf`
- **T1** `3 j · 1 p · couv 0.0 · 1452 ms · ate (5837)/004.0 Inconnu(e) 2025, CarreMaison templat - Inconnu(e).pdf`
- **T1** `4 j · 1 p · couv 0.25 · 2460 ms · Divers/Biblio/My Kindle Content/4586-2.pdf`
- **T1** `4 j · 40 p · couv 0.5 · 8523 ms · formatique/001 Connaissance/001.0 Import General/001.0 f1556658616.pdf`
- **T1** `4 j · 1 p · couv 0.25 · 2651 ms · ormatique/001 Connaissance/001.0 Import General/001.0 User, 4586-2.pdf`
- **T1** `4 j · 40 p · couv 0.5 · 8699 ms · OLD_20260419/Inconnu(e)/f1556658616 (350)/f1556658616 - Inconnu(e).pdf`
- **T1** `4 j · 1 p · couv 0.25 · 2472 ms · _2000_XP User/No Title (427)/No Title - Windows 9x_NT_2000_XP User.pdf`
- **T1** `4 j · 1 p · couv 0.25 · 2537 ms · catalogue/Inconnu(e)/4586-2 (169)/4586-2 - Inconnu(e).pdf`
- **T1** `4 j · 40 p · couv 0.5 · 8497 ms · catalogue/Inconnu(e)/f1556658616 (4448)/f1556658616 - Inconnu(e).pdf`
- **T1** `4 j · 40 p · couv 0.5 · 8420 ms · Inconnu(e)/001.0 f1556658616 (5348)/001.0 f1556658616 - Inconnu(e).pdf`
- **T1** `4 j · 40 p · couv 0.5 · 8285 ms · gue/Document sans titre 2/2026 (4574)/2026 - Document sans titre 2.pdf`
- **T1** `6 j · 1 p · couv 0.8333 · 1846 ms · e/004 CS Linux/004.0 CS General/004.0 Inconnu(e) 2025, CarreMaison.pdf`
- **T1** `6 j · 1 p · couv 0.8333 · 1955 ms · CarreMaison (1048)/004.0 Inconnu(e) 2025, CarreMaison - Inconnu(e).pdf`
- **T1** `6 j · 1 p · couv 0.8333 · 1888 ms · CarreMaison (5749)/004.0 Inconnu(e) 2025, CarreMaison - Inconnu(e).pdf`
- **T1** `octets: med 74.1 ko · max 128.44 Mo`
- **T1** `octets: 0: 0 · <1ko: 7 · med 2236257 · max Mo 2018.81`
- **T1** `5ed8bf62c18e6cd8 644.0 Mo e_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf`
- **T1** `9412db21dff2ae7d 1319.0 Mo Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf`
- **T1** `82d76515d11b94f3 1319.0 Mo Ian_Sommerville_-_Software_Engineering.pdf`
- **T1** `72eb7137a66fa98b 644.0 Mo f314172880_Application_Security_in_NET_Succinctly.pdf`
- **T1** `144bd1e938197f37 220.0 Mo f726053912_Communication_lectronique.pdf`
- **T1** `295da89cd9c715ce 307.0 Mo f862557184_Evernote.pdf`
- **T1** `7ef15282c1abc2bb 192.0 Mo f25264176_pdfoutlinetext.pdf`
- **T1** `e16e5d7484a052e9 20.0 Mo f476011088_Íå_î÷åíü_êðàòêîå.pdf`
- **T1** `ca8b0d970fec873d 170.0 Mo f477118168_Valgrind_Documentation.pdf`
- **T1** `453d41d070917d10 234.0 Mo f338519000_y¤·–_U_ÓÒ__MZ[QWV.pdf`
- **T1** `6bc1dac9fa54a7f3 296.0 Mo f392711592_Release_Notes_for_the_DocBook_XSL_Stylesheets.pdf`
- **T1** `c602d40ab23e8d79 258.0 Mo _t_r_o_d_u_c_t_i_o_n_-_n_e_u_t_r_a_l_-_s_h_a_r_i_n_g_f_o_r_p_a_r_t.pdf`
- **T1** `41c00313f1cad09a 304.0 Mo f305637664.pdf`
- **T1** `cb48c1b408315b19 2018.0 Mo f1419804984.pdf`
- **T1** `exemples octets<1ko:`
- **T1** `| tronçons 8 Ko (manifeste) | 1 885 |`
- **T1** `| fenêtres 8 Ko (contrôle) | **1 784** train (113 060 lignes) · **115** val · 0 test |`
- **T1** `| doublons entre splits (8 Ko) | **0** (val) · **0** (test) |`
- **T1** ``verifie_contamination.py --taille-troncon 8192` : **1784 fenêtres de 8 Ko** en train, **115** en val, **0 duplication** entre splits (le val porte un livre, le test aucun). Recouvrement avec les éval`
- **T1** `- `reports/ocr-pdf-contamination.json` — le contrôle 8 Ko`
- **T1** `> 9 tronçons de 8 Ko) : **6 fichiers uniques**, **5 textes distincts**, **3 copies** et **1`
- **T1** `1p  791pts     5.4Mo · Divers/Biblio/My Kindle Content/Taxonomie de Bloom_cmap.pdf`
- **T1** `1p  791pts     5.4Mo · nformatique/001 Connaissance/001.0 Import General/001.0 Inconnu(e), Taxonomie de Bloom cmap.pdf`
- **T1** `1p  791pts     5.4Mo · nu(e), Taxonomie de Bloom cmap (687)/001.0 Inconnu(e), Taxonomie de Bloom cmap - Inconnu(e).pdf`
- **T1** `1p  791pts     5.4Mo · catalogue/Inconnu(e)/Taxonomie de Bloom cmap (1260)/Taxonomie de Bloom cmap - Inconnu(e).pdf`
- **T1** `1p  791pts     5.4Mo · u(e), Taxonomie de Bloom cmap (4863)/001.0 Inconnu(e), Taxonomie de Bloom cmap - Inconnu(e).pdf`
- **T1** `96p  612pts     2.1Mo · Divers/Biblio/My Kindle Content/Make a Mind-Controlled Arduino Robot.pdf`
- **T1** `96p  612pts     2.1Mo · ique/621.381 Karvinen 2012, Make a Mind-Controlled Arduino Robot Use Your Brain as a Remote.pdf`
- **T1** `96p  612pts     2.1Mo · ind-Controlled Arduino Robot (2627)/621.381 Inconnu(e), Make a Mind-Controlled - Inconnu(e).pdf`
- **T1** `96p  612pts     2.1Mo · ake a Mind-Controlled Arduino Robot (979)/Make a Mind-Controlled Arduino Robot - Inconnu(e).pdf`
- **T1** `96p  612pts     2.1Mo · t Use Your Brain as a Remote (6869)/621.381 Karvinen 2012, Make a Mind-Control - Inconnu(e).pdf`
- **T1** `1p  950pts     1.3Mo · Divers/Biblio/My Kindle Content/CI.pdf`
- **T1** `1p  950pts     1.3Mo · collection/000 Informatique/005 Logiciels/005.276 Tests DevOps/005.276 Inconnu(e), CI.pdf`
- **T1** `1p  950pts     1.3Mo · catalogue_OLD_20260419/Inconnu(e)/[Inconnu(e)] CI (1827)/[Inconnu(e)] CI - Inconnu(e).pdf`
- **T1** `1p  950pts     1.3Mo · catalogue/Inconnu(e)/CI (336)/CI - Inconnu(e).pdf`
- **T1** `1p  950pts     1.3Mo · catalogue/Inconnu(e)/005.276 Inconnu(e), CI (6299)/005.276 Inconnu(e), CI - Inconnu(e).pdf`
- **T1** `1p 1404pts     0.2Mo · llection/000 Informatique/004 CS Linux/004.0 CS General/004.0 Inconnu(e) 2026, perspectives.pdf`
- **T1** `1p 1404pts     0.2Mo · 004.0 Inconnu(e) 2026, perspectives (1050)/004.0 Inconnu(e) 2026, perspectives - Inconnu(e).pdf`
- **T1** `1p 1404pts     0.2Mo · 004.0 Inconnu(e) 2026, perspectives (5816)/004.0 Inconnu(e) 2026, perspectives - Inconnu(e).pdf`
- **T1** `1p  792pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f172265256.pdf`
- **T1** `1p  359pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f97509176.pdf`
- **T1** `1p  359pts     0.0Mo · catalogue_OLD_20260419/Inconnu(e)/f97509176 (398)/f97509176 - Inconnu(e).pdf`
- **T1** `1p  359pts     0.0Mo · catalogue/Inconnu(e)/001.0 f97509176 (5446)/001.0 f97509176 - Inconnu(e).pdf`
- **T1** `31p  594pts     0.0Mo · collection/500 Sciences/510 Mathematiques/510 Inconnu(e) 2026, Mathematica David Bessis.pdf`
- **T1** `31p  594pts     0.0Mo · 26, Mathematica David Bessis (2557)/510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf`
- **T1** `31p  594pts     0.0Mo · 26, Mathematica David Bessis (6785)/510 Inconnu(e) 2026, Mathematica David Bes - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f97440688.pdf`
- **T1** `1p  432pts     0.0Mo · catalogue_OLD_20260419/Inconnu(e)/f97440688 (395)/f97440688 - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · catalogue/Inconnu(e)/001.0 f97440688 (5445)/001.0 f97440688 - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · on/000 Informatique/001 Connaissance/001.0 Import General/001.0 f97221608 EEtitleEEtitleend.pdf`
- **T1** `1p  432pts     0.0Mo · 60419/Inconnu(e)/f97221608 EEtitleEEtitleend (394)/f97221608 EEtitleEEtitleend - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · (e)/001.0 f97221608 EEtitleEEtitleend (5444)/001.0 f97221608 EEtitleEEtitleend - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f97503672.pdf`
- **T1** `1p  432pts     0.0Mo · catalogue_OLD_20260419/Inconnu(e)/f97503672 (397)/f97503672 - Inconnu(e).pdf`
- **T1** `1p  432pts     0.0Mo · catalogue/Inconnu(e)/001.0 f97503672 (5443)/001.0 f97503672 - Inconnu(e).pdf`
- **T1** `1p   75pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f172267808.pdf`
- **T1** `1p   75pts     0.0Mo · catalogue_OLD_20260419/Inconnu(e)/f172267808 (410)/f172267808 - Inconnu(e).pdf`
- **T1** `1p   75pts     0.0Mo · catalogue/Inconnu(e)/001.0 f172267808 (5442)/001.0 f172267808 - Inconnu(e).pdf`
- **T1** `1p   74pts     0.0Mo · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f28090400.pdf`
- **T1** `1p   74pts     0.0Mo · catalogue_OLD_20260419/Inconnu(e)/f28090400 (417)/f28090400 - Inconnu(e).pdf`
- **T1** `1p   74pts     0.0Mo · catalogue/Inconnu(e)/001.0 f28090400 (5440)/001.0 f28090400 - Inconnu(e).pdf`
- **T1** `1319Mo TIMEOUT · Dewey/000_Informatique_et_Généralités/Ian_Sommerville_-_Software_Engineering.pdf`
- **T1** `645Mo TIMEOUT · ewey/000_Informatique_et_Généralités/f314172880_Application_Security_in_NET_Succinctly.pdf`
- **T1** `107Mo         · ffloaded_From_Biblio/005.3_Software_Architecture_UML/Homer2014 - Cloud Design Patterns.pdf`
- **T1** `36Mo         · ibre_20260320/Inconnu(e)/TDD on Android, mini (1264)/TDD on Android, mini - Inconnu(e).pdf`
- **T1** `11Mo         · ontent/OReilly.Resource-Oriented.Computing.with.NetKernel.May.2012.RETAIL.eBook-ELOHiM.pdf`
- **T1** `6Mo         · Content/Addison-Wesley - Software Engineering with Microsoft Visual Studio Team System.pdf`
- **T1** `6Mo         ·  Architecture/005.3 Software Engineering & Microsoft Visual Studio Tea, Addison-Wesley.pdf`
- **T1** `6Mo         · dio Tea] Addison-Wesley (2007)/[Software Engineering & Microsoft Visual S - Inconnu(e).pdf`
- **T1** `6Mo         · dio Tea, Addison-Wesley (6416)/005.3 Software Engineering & Microsoft Vis - Inconnu(e).pdf`
- **T1** `6Mo         · alogue/Software Engineering/Addison-Wesley (243)/Addison-Wesley - Software Engineering.pdf`
- **T1** `5Mo         · Divers/Biblio/My Kindle Content/Raspberry Pi Cookbook.pdf`
- **T1** `5Mo         · es/621 Genie Electrique/621.381 Electronique/621.381 Inconnu(e), Raspberry Pi Cookbook.pdf`
- **T1** `5Mo         · ), Raspberry Pi Cookbook (2630)/621.381 Inconnu(e), Raspberry Pi Cookbook - Inconnu(e).pdf`
- **T1** `5Mo         · catalogue/Inconnu(e)/Raspberry Pi Cookbook (1138)/Raspberry Pi Cookbook - Inconnu(e).pdf`
- **T1** `5Mo         · ), Raspberry Pi Cookbook (6814)/621.381 Inconnu(e), Raspberry Pi Cookbook - Inconnu(e).pdf`
- **T1** `5Mo         · catalogue/Inconnu(e)/B08P1Y4GKX EBOK (3627)/B08P1Y4GKX EBOK - Inconnu(e).epub`
- **T1** `2Mo         · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f167322840.pdf`
- **T1** `2Mo         · catalogue_OLD_20260419/Inconnu(e)/f167322840 (405)/f167322840 - Inconnu(e).pdf`
- **T1** `2Mo         · catalogue/Inconnu(e)/001.0 f167322840 (5456)/001.0 f167322840 - Inconnu(e).pdf`
- **T1** `2Mo         · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f167343608.pdf`
- **T1** `2Mo         · catalogue_OLD_20260419/Inconnu(e)/f167343608 (409)/f167343608 - Inconnu(e).pdf`
- **T1** `2Mo         · catalogue/Inconnu(e)/001.0 f167343608 (5455)/001.0 f167343608 - Inconnu(e).pdf`
- **T1** `2Mo         · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f167326744.pdf`
- **T1** `2Mo         · catalogue_OLD_20260419/Inconnu(e)/f167326744 (406)/f167326744 - Inconnu(e).pdf`
- **T1** `2Mo         · catalogue/Inconnu(e)/001.0 f167326744 (5454)/001.0 f167326744 - Inconnu(e).pdf`
- **T1** `2Mo         · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f167319384.pdf`
- **T1** `2Mo         · catalogue_OLD_20260419/Inconnu(e)/f167319384 (404)/f167319384 - Inconnu(e).pdf`
- **T1** `2Mo         · catalogue/Inconnu(e)/001.0 f167319384 (5453)/001.0 f167319384 - Inconnu(e).pdf`
- **T1** `2Mo         · collection/000 Informatique/001 Connaissance/001.0 Import General/001.0 f167315992.pdf`
- **T1** `2Mo         · catalogue_OLD_20260419/Inconnu(e)/f167315992 (403)/f167315992 - Inconnu(e).pdf`
- … (tronqué)

