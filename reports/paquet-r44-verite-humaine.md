# R4.4 — Paquet de vérité humaine des scans réels

> **Date** : 2026-12-17 · **Ligne** : R4.4 (le lecteur, OCR des scans) · **Statut** : paquet
> **prêt pour annotation humaine** — aucune page n'est encore annotée, aucune question R0.3
> n'existe pour ces scans réels.
>
> **Livrables** : ce fichier · [`paquet-r44-verite-humaine.csv`](paquet-r44-verite-humaine.csv)
> (30 pages à annoter) · [`paquet-r44-verite-humaine.json`](paquet-r44-verite-humaine.json)
> (métadonnées, SHA-256, mesures existantes, contrôles). Le mode d'emploi court est au **§3**.

**En trois lignes.** (1) Trois vrais scans Internet Archive (Verne 1, Verne 2, Germinal) sont
présents dans `work/r44/reel/` avec 10 pages mesurées chacun, leurs PNG 300 dpi et leurs JSON de
mesure ; **les 30 pages sont accessibles et vérifiées**. (2) Ce qui est mesuré est un **accord
OCR-à-OCR** contre la couche texte du PDF (WER, rappel multiensemble, confiance, ordre des
colonnes) ; il manque la **vérité humaine** (transcription ou réponses humaines) pour mesurer le
WER contre une vérité et la **parité** du lecteur R0.2 sur le scan. (3) Le CSV liste les 30 pages
avec identifiant, œuvre, page PDF, chemins, nombre de mots et questions R0.3 (colonne `aucune`
partout) ; le mode d'emploi propose la **transcription fidèle** (mode T), et une **sélection
minimale de 10 pages** (colonne `priorite_minimale_10=oui`, 3 223 mots) pour rouvrir R4.4.

## 1. Ce qui existe et ce qui est déjà mesuré

Sources de la synthèse : [`rapport-r44-scans.md`](rapport-r44-scans.md) (§5 et « Ce qui reste »),
[`r44-reel.json`](r44-reel.json), [`r44-reel-second.json`](r44-reel-second.json),
[`r44-reel-third.json`](r44-reel-third.json). Les références actuelles sont les **couches OCR
Internet Archive** (`pdftotext -layout` et/ou XML DjVu) — **pas une vérité humaine**.

| œuvre | Internet Archive | langue | PDF (pages) | pages mesurées (index PDF 1-based) | mots réf. | WER couche OCR | rappel | confiance | SHA-256 PDF (16 premiers) |
|---|---|---|---:|---|---:|---:|---:|---:|---|
| *Voyage au centre de la terre* | `voyageaucentrede00vernuoft` | fra | 244 | 30, 50, 70, 90, 110, 130, 150, 170, 190, 210 | 4 494 | **7,10 %** | 93,72 % | 91,1 | `61f03031300dce97` |
| *Vingt mille lieues sous les mers* (1902) | `vingtmillelieu00vern` | fra | 216 | 40, 60, 80, 100, 120, 140, 160, 180, 200, 210 | 2 686 | **36,26 %** | 88,38 % | 89,2 | `7bae60887d833831` |
| *Germinal* (1900) | `germinal02zola` | fra | 274 | 40, 60, 80, 100, 120, 140, 160, 180, 200, 220 | 3 071 | **8,73 %** | 91,89 % | 90,9 | `290c419e4aee0519` |

- **Fichiers présents** : 3 PDF (`work/r44/reel/livre.pdf`, `verne2.pdf`, `germinal.pdf`), 3 XML
  DjVu (`*_djvu.xml`), **30 PNG 300 dpi** (`work/r44/reel/<stem>-p<page>.png`) et leurs versions
  nettoyées (`-net.png`). Les 30 images ont des dimensions vérifiées (par ex. Verne 1 : 1792×2988 ;
  Verne 2 : 1190×1834 ou 1205×1853 ; Germinal : 1152×1981). SHA-256, tailles et dimensions des
  30 pages sont dans le JSON.
- **Ce qui est déjà mesuré** : pour chaque page, WER, WER brut, rappel, précision, confiance,
  trace de prétraitement ; pour Verne 2 pages 180, 200, 210 (lexique à deux colonnes), WER contre
  l'ordre des colonnes (15,32 %, 7,09 %, 12,80 %) et contrôle d'ordre inverse (97,98 %, 96,06 %,
  99,20 %). La page 160 de Verne 2 est une **planche illustrée** (WER 30,34 %, rappel 71,16 %).
- **Ce qui n'est pas mesuré** : l'exactitude contre une vérité humaine, et la parité des réponses
  du lecteur R0.2 (texte natif contre OCR du scan). Le rapport le dit : « la parité exige des
  questions humaines sur le scan ; sans elles, le WER est la mesure, et la parité n'est pas
  mesurable ».

### Questions R0.3 concernées

**Aucune** pour ces 30 pages. Vérifié : les bancs `reports/r03-*.json` sont des agrégats de bancs
R0.3 (champ `questions` entier, détails sans ces livres) et le pilote
[`r44-ocr-pilote.json`](r44-ocr-pilote.json) porte ses 30 questions sur des rendus
`A_RES_80_*.pdf` (français/anglais/espagnol), pas sur les trois scans Internet Archive. La
colonne `questions_r03` du CSV vaut donc `aucune` pour les 30 lignes. Il n'existe pas non plus de
banque de questions humaines pré-déclarée pour ces scans.

### Hors paquet

`work/r44/reel/proces.pdf` (1 159 994 octets) et ses PNG existent, mais `work/r44/reel4.json` a
`pages = []` (agrégat 0 page, 0 mot) et aucun rapport final `r44-reel*` ne l'utilise : il est
**exclu** du paquet (détail et SHA-256 dans le JSON). Ne pas l'utiliser sans une mesure
préalable.

## 2. Ce qui manque (blocages)

1. **Aucune transcription humaine** des 30 pages (ou des 10 prioritaires) : aucun fichier de
   vérité humaine n'existe.
2. **Aucune question humaine** pour mesurer la parité R0.2 sur ces scans : la colonne
   `questions_r03` est vide, et le banc R0.3 ne s'applique pas à ces livres.
3. **Conséquence** : les chiffres actuels (7,10 %, 36,26 %, 8,73 %) sont des accords entre
   moteurs OCR ; ni le WER contre vérité humaine ni la parité ne sont calculables sans (1) ou (2).
4. **Risque de conservation** : `work/` n'est pas versionné. Les PDF/PNG doivent être conservés
   ou re-téléchargés ; les SHA-256 du JSON permettent de vérifier l'identité.

Rien ne manque côté **accès aux pages** : les 30 images et les 3 PDF sont présents et
identifiables. Le blocage est humain, pas matériel.

## 3. Paquet d'annotation minimal et mode d'emploi

### 3.1 Le CSV (30 lignes, une par page)

[`paquet-r44-verite-humaine.csv`](paquet-r44-verite-humaine.csv), UTF-8, séparateur virgule :

| colonne | sens |
|---|---|
| `id_page` | identifiant stable (`verne1-p030`, `verne2-p180`, `germinal-p040`, …) |
| `oeuvre` | titre de l'œuvre |
| `source_internet_archive` | identifiant Internet Archive |
| `langue` | `fra` pour les 30 pages |
| `page_pdf` | **index PDF 1-based** (pas le numéro imprimé) |
| `chemin_pdf` / `chemin_image` | chemins relatifs à la racine Qtrinet ; l'image est le rendu 300 dpi |
| `nb_mots_reference` | mots de la couche OCR de référence (approximatif, sert à dimensionner l'effort) |
| `type_page` | `prose`, `lexique_2_colonnes` (Verne 2 p180/200/210) ou `planche_illustree` (Verne 2 p160) |
| `questions_r03` | `aucune` pour les 30 pages |
| `priorite_minimale_10` | `oui` pour 10 pages stratifiées (3 Verne 1 / 4 Verne 2 / 3 Germinal), `non` sinon |

**Sélection minimale de 10 pages** (seuil « une vérité humaine sur dix pages » du rapport) :
`verne1-p030`, `verne1-p090`, `verne1-p210`, `verne2-p040`, `verne2-p160`,
`verne2-p180`, `verne2-p200`, `germinal-p080`, `germinal-p140`, `germinal-p180` — **10 pages,
3 223 mots** (contre 30 pages / 10 251 mots). Elle couvre les 3 œuvres, la prose, la planche
illustrée et les 3 pages de lexique à deux colonnes ; c'est une proposition, l'humain peut en
choisir une autre.

### 3.2 Mode T — transcription fidèle (mode principal recommandé)

1. Ouvrir **l'image d'origine** `work/r44/reel/<stem>-p<page>.png` (300 dpi) — pas la version
   `-net.png` — et **ne pas consulter** la couche OCR (`pdftotext`, XML DjVu, JSON de mesure).
2. Transcrire **tout le texte imprimé visible**, dans l'ordre de lecture : pour une page à deux
   colonnes (`lexique_2_colonnes`), colonne gauche de haut en bas, puis colonne droite de haut
   en bas.
3. Conserver l'orthographe, les accents, la ponctuation et les césures de l'édition ; ne pas
   corriger. Signaler une illustration par `[ILLUSTRATION]` et un passage illisible par
   `[ILLISIBLE]` (sans inventer).
4. Écrire un fichier par page, **texte seul, sans en-tête ni métadonnées** :
   `work/decisions-2026-12-17/annotations/<id_page>.txt` (UTF-8, NFC, fins de ligne LF). Les
   retours à la ligne sont libres (ils sont normalisés en espaces pour la comparaison).
5. Rendre les fichiers (ou dire quelles pages sont faites) ; le CSV n'est pas à modifier.

Gabarit de rendu (placeholders à remplacer, aucun texte inventé) :

```text
<ici le texte fidèle de la page, dans l'ordre de lecture ; [ILLUSTRATION] et [ILLISIBLE] si besoin>
```

### 3.3 Mode Q — répondre aux questions (non disponible ici)

Aucune question n'existe pour ces scans : **le mode Q ne peut pas être rempli en l'état**.
S'il est décidé d'ajouter un banc de questions (par ex. 3 questions par page, pré-déclarées avant
lecture de l'OCR ou dérivées de la transcription), le format de rendu est
`work/decisions-2026-12-17/annotations/<id_page>.qa.tsv` (UTF-8, tabulations) :

```text
question_id	question	reponse
Q1	<question posée>	<réponse verbatim, ou introuvable>
```

Ne pas réutiliser les questions `A_RES_80_*` du pilote : elles ne portent pas sur ces livres.

## 4. Après annotation

- **WER contre vérité humaine** : comparer la transcription normalisée (NFC, espaces) à la sortie
  OCR de la chaîne sur la même page ; le WER actuel contre la couche OCR reste un contrôle.
- **Parité R0.2** : poser les mêmes questions (ou utiliser la transcription pour en dériver) sur
  le texte natif de référence et sur la sortie OCR du scan ; comparer réponses et régions.
- Les outils existants (`tools/mesurer_reel.py`, `tools/mesurer_scans.py`) mesurent contre la
  couche OCR ; aucune modification d'outil n'est faite dans ce paquet. Une fois les
  transcriptions disponibles, une mesure dédiée pourra lire
  `work/decisions-2026-12-17/annotations/<id_page>.txt` et publier WER-vérité + parité.

## 5. Fichiers

- [`paquet-r44-verite-humaine.csv`](paquet-r44-verite-humaine.csv) — 30 pages à annoter.
- [`paquet-r44-verite-humaine.json`](paquet-r44-verite-humaine.json) — 30 pages détaillées
  (chemins, dimensions, SHA-256 image/PDF/DjVu, mots, mesures, contrôles, mode d'emploi).
- `work/decisions-2026-12-17/README.md` — index des deux paquets et questions humaines.
- `work/r44/reel/` — PDF, XML DjVu, PNG 300 dpi (source, non versionnés).
- Mesures : [`rapport-r44-scans.md`](rapport-r44-scans.md) · [`r44-reel.json`](r44-reel.json) ·
  [`r44-reel-second.json`](r44-reel-second.json) · [`r44-reel-third.json`](r44-reel-third.json).
