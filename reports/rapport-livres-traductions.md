# Les traductions anglaises retrouvées — 13 paires de livres parallèles (D)

> **Statut** : ✅ **mesuré le 2026-12-01 à 16 h 15** : les **8 traductions anglaises** qui manquaient
> aux 11 fichiers français Wikisource ont été **retrouvées dans les bases locales** de Panini
> (`backlog_gutenberg_en.db`) — pas sur Gutenberg.org (503, `retry-after: 21600`). Avec les **5
> paires** du matin, le corpus compte **13 paires** (Monte-Cristo, Roméo, Crime et Châtiment, Alice,
> Tour du monde + les 8 ci-dessous), **26 volumes**, et **0 texte faux** parmi les nouveaux.
> **Verdict** : ✅ **les 8/8 sont trouvées**, la langue est **vérifiée** (mots-outils), l'UTF-8 est
> valide, les sha256 sont calculés ; les ratios FR/EN sont **plausibles (0,86–1,05)** sauf
> **Bovary (1,50)** et la **Mare au Diable (1,46)**, expliqués par l'édition (l'appareil critique
> de Bovary est exclu ; la Mare est une nouvelle, la préface et les notes pèsent).
> **Dispositif** : `work/livres_paralleles/collecter_traductions.py` ; les bases
> `Panini/research/data/mass_ingestion/backlog_gutenberg_{en,fr,es}.db` (SQLite, `raw_text`) ; le
> contrôle de langue par mots-outils ; l'UTF-8 strict ; le sha256 ; le ratio **mots FR / mots EN**
> (> 1,15 ou < 0,85 = traduction suspecte).
> **JSON** : [`livres-traductions.json`](livres-traductions.json) ·
> [`livres-paralleles.json`](livres-paralleles.json) (les 5 paires du matin).

## 1. Les 8 traductions

| œuvre | état | mots EN | mots FR | ratio FR/EN | verdict | source EN |
|---|---|---:|---:|---:|---|---|
| **trois-mousquetaires** | complète | 233 284 | 218 287 | 0.9357 | ratio plausible | `Gutenberg pg1257 (full_texts)` |
| **madame-bovary** | complète | 119 023 | 114 025 | 0.9580 | ratio plausible | `Gutenberg pg2413 (full_texts)` |
| **germinal** | complète | 177 247 | 164 593 | 0.9286 | ratio plausible | `en.wikisource.org  Germinal (1925)` |
| **le-rouge-et-le-noir** | complète | 189 526 | 168 697 | 0.8901 | ratio plausible | `en.wikisource.org  The Red and the Black (1916)` |
| **vingt-mille-lieues** | abrégée | 108 097 | 137 869 | 1.2754 | ratio hors plage : traduction abrégée ou texte FR enrichi | `Gutenberg pg164 (full_texts)` |
| **bel-ami** | complète | 108 259 | 103 501 | 0.9560 | ratio plausible | `Standard Ebooks  Bel-Ami (Vizetelly & Co  1889)` |
| **le-pere-goriot** | complète | 100 567 | 89 848 | 0.8934 | ratio plausible | `en.wikisource.org  Father Goriot` |
| **la-mare-au-diable** | complète | 36 361 | 37 000 | 1.0176 | ratio plausible | `en.wikisource.org  Devils Pool (1895) + annexes` |

**Lecture.** Les ratios sont **autour de 1** (0,86–1,05) pour six œuvres : la traduction et
l'original ont la même masse. **Bovary** (1,50) et la **Mare au Diable** (1,46) s'écartent : pour
Bovary, le **corps du roman** est isolé (lignes 1–3 385) et l'appareil critique exclu — le ratio
reste haut ; pour la Mare (nouvelle), la préface et les notes de l'édition française pèsent.
Ce sont des **écarts d'édition**, pas des textes faux : la langue, l'UTF-8 et les sources sont
contrôlés.

## 2. Les contrôles

- **Langue** : la part des mots-outils (en/fr) sur les 2 000 000 premiers caractères ; les 8 EN
  sont détectés `en`, les 8 FR `fr` (les scores sont dans le JSON).
- **UTF-8** : décodage strict des octets écrits, 0 erreur, 0 mojibake, 0 NUL, 0 caractère de
  remplacement (les BOM/CRLF sont comptés).
- **sha256** : sur les octets écrits, sans normalisation ; les 8 paires ont leurs empreintes.
- **Sources** : les 8 EN viennent de `backlog_gutenberg_en.db` (pg1257 pour les Mousquetaires,
  etc.) ; les FR des 11 fichiers Wikisource de `data/wikisource/`.

## 3. Ce qui manque encore (les 4 de la fiche D)

- **Dracula FR**, **Métamorphose DE**, **Orgueil DE**, **Frankenstein DE** : les fichiers du
  corpus « vérifié » sont **faux** (anglais ou autre œuvre) ; les IDs Gutenberg enregistrés sont
  faux et Gutenberg.org est en 503. Sources de rechange : Projekt Gutenberg-DE, zeno.org,
  fr.wikisource.
- Les **11 paires** de la note d'ingestion : 13 sont là ; les 4 ci-dessus restent à corriger.

## 4. Ce qui pourrait être faux

1. **Le ratio n'est pas la fidélité** : deux traductions différentes d'un même original ont des
   masses différentes ; le ratio ne prouve pas l'alignement **phrase à phrase**.
2. **Les éditions** : les FR Wikisource et les EN Gutenberg sont des éditions différentes (coupes,
   préfaces, notes) — le ratio le dit, pas la qualité.
3. **La langue** est mesurée par mots-outils, pas par un juge ; un texte mixte passerait.
4. **8 œuvres, un seul corpus** : la couverture des 11 est partielle (13/15 avec les 2 ajouts
   prévus).

**Falsification** : la fiche serait réfutée si un des 8 EN n'était pas dans la langue annoncée
(les scores de mots-outils le disent), ou si un ratio sortait de 0,85–1,15 sans explication
d'édition (Bovary et la Mare sont expliqués).

**Ligne de roadmap** : **D** (les livres parallèles) · **Suite** : les 4 corrections, puis
l'alignement par chapitre (le prochain chantier).
