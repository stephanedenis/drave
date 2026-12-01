# Le seuil des textes courts — 645 documents, 1 909 caractères, aucun au-delà de 48 : garder 50

> **Ligne** : **R4.4** (vision/OCR, scans réels) · **D** (données du dossier vivant) · **Date** :
> 2026-12-01 · **Statut** : ✅ **décision mesurée** — le seuil de la campagne reste **50
> caractères** ; le lot « pages présentes, texte < 50 car. » est **du bruit à 80,6 %**, pas des
> textes courts.
> **Dispositif** : l'index de campagne `work/dossier-vivant/ocr-index.jsonl` (1 232 lignes) ;
> `pdfinfo` (pages, taille de page) ; la **même** fonction d'OCR que la campagne
> (`tools.ocr_scans.ocr_pdf`, 150 dpi, `fra+eng`, plafond 40 pages) ré-exécutée sur **645/645**
> documents du lot ; les empreintes **MD5** (doublons exacts) ; le contrôle à **300 dpi** ; le
> banc de recherche `recherche-banc-ocr-*` (n = 5). **Travaux** :
> `work/ocr-seuil/` (scripts et sorties). **JSON** : [`ocr-seuil.json`](ocr-seuil.json).
> **Temps** : ~20 min de calcul (dont 457 s de ré-OCR), 3,7 min de mur pour le ré-OCR (2 processus).

## 1. Le seuil de 50 n'est pas un seuil de récupération — c'est un seuil de rejet

La campagne rejette un document quand `len(texte) < 50` **sur tout le document** (jusqu'à 40
pages, texte normalisé). Les 645 documents du lot ne sont donc **pas** des documents « au texte
un peu court » : ce sont des documents **vides**. La mesure le dit sans ambiguïté.

| caractères rendus (total du document) | documents | part |
|---|---:|---:|
| **0** | **520** | **80,6 %** |
| 1–9 | 44 | 6,8 % |
| 10–19 | 55 | 8,5 % |
| 20–29 | 7 | 1,1 % |
| 30–49 | 19 | 2,9 % |
| **≥ 50** | **0** | **0 %** |

**1 909 caractères pour 645 documents** (moyenne **3,0** ; médiane **0** ; maximum **48**). Le
seuil de 50 n'écarte donc **aucun texte** : il écarte 645 pages blanches dont 125 portent un
fragment de 1 à 48 caractères.

La réconciliation avec l'état du 29/11 est exacte : **646 / 210 / 91** (séquentiel, `pdfinfo`
20 s) devient **645 / 211 / 91** ici (`pdfinfo` 8 s, 8 fils). Un seul document bascule —
`f305637664.pdf`, **1 page**, que `pdfinfo` met 6,0 s à ouvrir en isolation (il dépassait 8 s
sous charge). C'est un défaut de **mon** classement parallèle, pas de la campagne.

## 2. Ce que contient le lot : 94 % de corpus d'épreuves, 12 documents de bibliothèque

| grandeur | valeur |
|---|---:|
| documents (lignes) | **645** |
| dont source `pdf` (**605** documents ; **611** fichiers ont un basename `f*.pdf`, 6 de la bibliothèque) | **605** (93,8 %) |
| dont source `Biblio` / `Bibliotheque` | 37 / 3 |
| empreintes MD5 distinctes | **617** (28 doublons exacts) |
| pages (somme) | **1 266** |
| documents à **1 page** | **628** (97,4 %) |
| documents de plus d'une page | 17 (dont **5** à 96 p) |
| octets (somme) | 0,96 Go |

**Les 605 documents de source `pdf` sont un corpus d'épreuves PDF, pas des livres** : `f303900480_foo.pdf`,
`f159643472_the_toksE.pdf`, `f97221608 EEtitleEEtitleend.pdf`, `f193129520_testps_fig1_dvi.pdf`,
`f159755768_basem3-1.eps.pdf`, `f25264176_pdfoutlinetext.pdf`. Les **17 documents multi-pages**
sont 5 copies de l'Arduino (96 p), 3 de Mathematica (31 p) et **9 `f*.pdf`** (2 à 29 p) qui
rendent **1 à 34 caractères** : le plus long, `f393610040.pdf` (29 p), dit « CCI TT ».

**Les 40 lignes de bibliothèque se réduisent à 12 documents uniques** (MD5) : *Taxonomie de
Bloom* (×5 copies, 1 p), *Make a Mind-Controlled Arduino Robot* (×5, 96 p), *CI* (×5, 1 p),
*Mathematica David Bessis* (×3, 31 p), plus des `f*` importés (×3 chacun). L'essentiel du lot
est donc de la **duplication de catalogue**, pas un fonds caché.

**Types observés**, sur les textes lisibles : mires d'imprimante et de couleur (« Printer Test
Page UNIX PRINTING SYSTEM », « Full Color … Converted to grayscale »), captures d'écran de
grille TV (« Ntm 09:40 | Darwin 09:44 | Views », « Pie Sam 21:02 | Pyramide proximite »),
photos légendées (« HALTE Gaz» GENDARMERIE »), templates de CAO (« CarreMaison »), schémas
électroniques (« MMA7361 Breakout v11.sch »), planches de gamut. **Une seule page de garde
utile** : `CI.pdf`, « Android Continuous Integration And Deployment » (45 car.).

**Langue** : non mesurable document par document (l'index ne porte la langue que pour les
succès, et 50 caractères ne suffisent pas à un détecteur). Sur les textes distincts : surtout de
l'anglais technique (mires, captures, titres), quelques fragments français (« PAR DUNKERQUE »,
« Joël et la crise », « HALTE Gaz »), et des blancs ou sigles indéterminés. Aucun document n'a
assez de texte pour une détection fiable.

## 3. Les seuils, chiffrés

Les **sources existent encore** : 947/947 fichiers présents (0,96 Go pour le lot), tous
ré-OCRés depuis la bibliothèque ; aucun document n'est jugé sur pièce manquante.

**Signables ?** Techniquement oui — le signataire accepte 13 caractères : la campagne a déjà
signé 12 documents de 2 à 5 jetons avec une **couverture 0,0** (des templates « CarreMaison »).
Mais un RSN à couverture 0 n'est pas une signature utile : c'est un document vide avec un
numéro. La question n'est donc pas « peut-on signer ? » mais « qu'ajoute-t-il ? ».

Coût mesuré : le ré-OCR complet des 645 a pris **457,4 s** (0,71 s/document ; **3,7 min de mur**
à 2 processus), contre **791,4 s** pour les 947 échecs de la campagne (0,84 s/doc) et
**15 885 s** pour les 285 succès. Le coût d'un seuil bas est donc **déjà payé** : il ne s'agit
que de décider ce qu'on **garde**.

| seuil | documents repris (lignes) | uniques (MD5) | caractères | car./doc | mots **hors nom de fichier** | RSN à signer | coût OCR |
|---|---:|---:|---:|---:|---:|---:|---:|
| **1** (tout accepter) | 125 | 109 | 1 909 | 15,3 | 83 | 125 | 457 s |
| **5** | 109 | 93 | 1 869 | 17,1 | 77 | 109 | 457 s |
| **10** | 81 | 67 | 1 658 | 20,5 | 74 | 81 | 457 s |
| **20** | 26 | 16 | 898 | 34,5 | 51 | 26 | 457 s |
| **30** | 19 | 9 | 727 | 38,3 | 40 | 19 | 457 s |
| **50 (actuel)** | **0** | **0** | **0** | — | **0** | **0** | **0** |
| **100** | 0 | 0 | 0 | — | 0 | 0 | 0 (+18 mesurés) |
| **200** | 0 | 0 | 0 | — | 0 | 0 | 0 (+28 mesurés) |

*Les deux dernières lignes sont des **minimums** : les 28 succès de ≤ 20 jetons sont mesurés
(51–148 car.) ; au-delà de 20 jetons, la longueur réelle n'est pas connue.*

**La valeur est plus faible que les caractères ne le suggèrent.** Sur les 125 textes non vides,
**51 n'ajoutent aucun mot** au nom de fichier (le titre est déjà dans le chemin, que l'index
BM25 pondère ×3). Les 1 909 caractères ne portent que **198 mots-types**, et **83 occurrences**
seulement ne sont pas déjà dans le chemin — dont **3 variantes OCR** d'un mot du chemin
(`curveb` pour `curves`). Restent **37 mots-types**, qui se réduisent à : le titre
« Android Continuous Integration And Deployment » (5 mots, **1 document**), des légendes de
photos (« HALTE Gaz GENDARMERIE », « PAR DUNKERQUE »), des mires (« UNIX PRINTING SYSTEM »,
déjà dans `Printer_Test_Page`), des fragments de grille TV (« Ntm », « Pie Sam », « Views »), et
des variantes d'accents ou de bruit OCR (`hypothèses`/`hypotheses`, `joël`/`joël`, `amma`,
`venant`). **Le lot ajoute un titre, pas un texte.**

Le tableau ci-dessus retourne la question : **100 et 200 ne récupèrent rien**. Ce ne sont pas
des seuils de récupération, ce sont des seuils d'exclusion. Ils coûteraient 18 et 28 documents
**déjà acceptés**.

## 4. L'échantillon de 10 (le meilleur cas, pas un tirage au hasard)

Les 10 lignes les plus riches ne sont que **3 textes distincts** (5 copies de `CI.pdf`, 5 de
l'Arduino blanc, 1 mire). Pour que l'échantillon apprenne quelque chose, voici les **10 textes
distincts les plus longs** — le meilleur cas du lot. (Un tirage aléatoire, graine 7, donne
8 documents à 0 caractère, 1 à 5, 1 à 38.)

| # | car. | texte | document | classe |
|---:|---:|---|---|---|
| 1 | 48 | `Full Color 08 06 04 02 00 Converted to grayscale` | `f159485104_Color2Gray_eps.pdf` | **bruit** (mire ; le chemin dit déjà Color2Gray) |
| 2 | 45 | `Android Continuous Integration And Deployment` | `CI.pdf` **×5 copies** | **page de garde** (seul titre utile ; chemin « CI » muet) |
| 3 | 38 | `Printer Test Page UNIX PRINTING SYSTEM` | `f10274688_Printer_Test_Page.pdf` | **bruit** (mire ; le chemin le dit) |
| 4 | 34 | `Pie Sam 21:02 ∣ Pyramide proximite` | `f160872672_Pyramide_proximite.pdf` | **bruit** (capture TV ; chemin déjà « Pyramide ») |
| 5 | 32 | `Ntm 09:40 ∣ Darwin 09:44 ∣ Views` | `f160292280_Darwin.pdf` | **bruit** (grille TV) |
| 6 | 31 | `\ » f € PAR DUNKERQUE. ~ “ENER®` | `f167557800__logoiut.eps.pdf` | **bruit** (légende de photo, OCR brut) |
| 7 | 29 | `curveb-hyperbola-construction` | `f159425072_curves-hyperbola-construction.pdf` | **bruit** (copie du chemin, faute OCR) |
| 8 | 28 | `Exchange & study away part 2` | `f159454232_Exchange_&_study_away_part_2.pdf` | **bruit** (copie littérale du chemin) |
| 9 | 27 | `Joël et la crise. De samedi` | `f159454760_Joël_et_la_crise._De_Samedi.pdf` | **bruit** (copie littérale du chemin) |
| 10 | 22 | `HALTE Gaz» GENDARMERIE` | `f159692736.pdf` **×3** | **bruit** (légende de photo) |

**Bilan : 1 page de garde, 9 bruit, 0 utile.** Trois des dix textes sont des **copies littérales
du nom de fichier** et un en est une faute OCR ; les autres sont des mires, des légendes de
photo et des captures d'écran. Aucune planche ni tableau à texte cherchable : les pages d'images
sont des mires, des photos et des schémas, pas des planches documentaires.

**Hors texte** : *Make a Mind-Controlled Arduino Robot* (96 p, ×5) rend 39 « caractères » qui
sont des **blancs** — un PDF dégénéré, pas un scan : 0 caractère à 300 dpi.

**Contrôle négatif (300 dpi).** Les deux documents « prometteurs » (Arduino 96 p ; Mathematica
31 p) ré-OCRés à **300 dpi** rendent **0 caractère** sur 3 pages chacun, contre 39 et 0 à
150 dpi. Le vide est dans le PDF, pas dans la résolution. Contrôle positif : la campagne
lit 38 030 caractères sur le *Mandarin Grammar* à 150 dpi — le pipeline lit quand il y a à lire.

## 5. Les 28 succès courts : le seuil de 50 laisse déjà passer des artefacts

Les 285 succès ne sont pas tous des livres. Les **28 documents de ≤ 20 jetons** ont été
ré-OCRés pour connaître leur longueur réelle : **51 à 148 caractères** (médiane 79,5 ;
2 496 car. au total), soit **18 à ≤ 100 car.** et **28 à ≤ 150 car.** — **0,06 % des jetons**
du corpus OCR. Leurs textes sont sans ambiguïté : netlist de schéma
(« XOUT YOUT ZOUT … TITLE: MMA7361 »), mires de gamut, template de CAO (« CarreMaison »),
sortie d'imprimante (« COOL FREE NEW sos »), page de copyright IEEE (113 car.).

Un seuil haut à **150** les exclurait tous les 28, coût nul (ils sont déjà océrisés). C'est un
**filtre d'index**, pas un seuil de campagne : il ne faut pas re-OCRer pour l'appliquer, il faut
seulement que l'index porte `car_total`.

## 6. Ce qui pourrait être faux

1. **Le classement parallèle.** `pdfinfo` à 8 s sous 8 fils a produit **1 faux « sans pages »**
   (`f305637664.pdf`, 1 page). Le lot mesuré est 645, la campagne en comptait 646 ; l'écart est
   ce document, non mesuré en texte (impact ≤ 1/645).
2. **Le plafond de 40 pages** s'applique aux 5 documents de 96 p ; mais l'Arduino rend 39 car.
   sur 40 pages, et 0 à 300 dpi : le plafond n'explique pas son vide.
3. **Le « texte » mesuré est normalisé** (`" ".join(split())`) : des « blancs » (39 car.) sont
   comptés comme du texte. Cela **surestime** légèrement les caractères du lot, pas la
   conclusion (aucun n'atteint 50).
4. **La nouveauté lexicale vs chemin est un proxy**, pas une mesure de recherche : un mot
   présent dans le chemin peut manquer à l'index (le chemin est tokenisé, pas le contenu).
5. **Le banc de recherche est n = 5** (MRR@10 0,0 → 0,75 après OCR → 0,9 après dédoublonnage).
   Il ne permet **pas** de mesurer l'effet marginal de 50 mots sur 17 537 documents : ce chiffre
   n'existe pas, et je ne l'invente pas.
6. **Les 211 « sans pages »** : 14 étaient des délais `pdfinfo`. Vérifiés à 120 s + `gs` :
   **13/14 sans pages, 1 avec 1 page** (`f305637664.pdf`). Donc la classe est solide, mais « sans
   pages » n'est pas synonyme de « corrompu » — un PDF peut être lisible et lent.
7. **Le corpus `f*.pdf` est jugé « épreuves » sur ses noms** (`foo`, `EEtitleEEtitleend`,
   `testps_fig1_dvi`) : c'est une inférence forte, pas une preuve d'origine.

## 7. Décision : garder 50 — et deux actions qui ne sont pas des seuils

**Seuil recommandé : 50 caractères, inchangé.** Pourquoi :
- **Descendre ne rapporte presque rien** : à 10, 81 documents (67 uniques) pour **1 658
  caractères** (20,5 par document) et **37 mots-types** hors chemin, dont **5 seulement** portent
  un titre de document ; 51 des 125 textes non vides n'ajoutent **aucun** mot au chemin. Le
  corpus gagnerait 81 documents quasi vides (0,5 % des documents) et un risque de faux positifs
  BM25 sur des mots génériques (« template », « color », « test »).
- **Monter ne récupère rien** : 0 document au-delà de 48 ; 100 et 200 n'excluent que des
  artefacts déjà acceptés. Le gain de pureté est réel mais **cosmétique** (11 documents uniques,
  0,06 % des jetons).
- **Le seuil de 50 fait son travail** : il a séparé 285 documents lisibles (402 952 jetons,
  6 546 pages) de 645 vides. Le changer, c'est confondre le **diagnostic OCR** (« a-t-on lu ? »)
  et le **filtre de corpus** (« que garde-t-on ? »).

Deux actions **séparées**, qui ne touchent pas le seuil :
1. **Sauver nommément `CI.pdf`** (45 car., « Android Continuous Integration And Deployment ») si
   le hub veut ce titre : une exception d'un document, pas une règle de masse.
2. **Porter `car_total` dans l'index OCR** (un champ, pas de re-OCR) et, si la pureté prime,
   filtrer l'**index** à **150 caractères** : cela retire les 28 artefacts mesurés (dont 11
   uniques) sans perdre un document lisible.

**Re-télécharger les 211 « sans pages » ? Oui, mais pas tous.** 148 sont des `f*.pdf` (corpus
d'épreuves, **9,3 Go** de fichiers cassés) : les re-télécharger n'a pas de sens. **63 lignes sont
des livres de bibliothèque** — **51 noms de fichiers distincts** : *Software Engineering* de
Sommerville ×2, *Application Security in .NET* ×2, *Cloud Design Patterns*, *TDD on Android*,
*Raspberry Pi Cookbook* ×4, *Software Engineering with MS VSTS* ×4… C'est **ce lot-là** qu'il
faut re-télécharger — et non les 210.

## 8. Ce qui manque

- **La fidélité (WER)** n'est toujours pas mesurée (R4.4) : on sait combien de caractères, pas
  s'ils sont justes.
- **L'effet du seuil sur la recherche** n'est pas mesurable avec n = 5 : il faudrait un banc
  d'au moins 50 requêtes pour mesurer l'apport de 37 mots-types.
- **Les 5 documents de 96 p** ne sont pas lus au-delà de 40 pages ; leur vide à 300 dpi sur
  3 pages suffit à les classer, pas à prouver que les 96 pages sont vides.

## 9. Fichiers

- [`ocr-seuil.json`](ocr-seuil.json) — la distribution, les seuils, l'échantillon, les coûts.
- `work/ocr-seuil/classer.py` — la classification refaite (pdfinfo 8 s, 8 fils).
- `work/ocr-seuil/reocr.py` — le ré-OCR du lot (2 shards, 645 documents, 457 s).
- `work/ocr-seuil/reocr_succes.py` — les 28 succès courts (51–148 car.).
- `work/ocr-seuil/dedup.py` — les empreintes MD5 (617 uniques / 645).
- `work/ocr-seuil/verifier_delais.py` — les 14 délais `pdfinfo`, à 120 s + `gs`.
- `work/ocr-seuil/controle_300dpi.py` — le contrôle négatif (0 car. à 300 dpi).
- `work/ocr-seuil/analyser.py` — la synthèse et l'écriture du JSON.
