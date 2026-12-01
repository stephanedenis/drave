# Session b459ee3f — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `b459ee3f-4cc5-4589-a1a8-acffbf87f872` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 14:50 |
| Durée | 0.7 h |
| Tours | 1 |
| Messages | 84 |
| Appels d'outils | 97 |
| Fichiers touchés | 4 |
| Commandes | 85 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris dans reports/ et data/livres_paralleles/ (disques), et work/ pour les scripts.  MISSION : **D — les livres parallèles Wikisource/Gutenberg … [1748 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiff … [2028 caractères tronqués]

*97 appels d'outils.* Actions notables :

- bash — Locate Gutenberg backlog databases
- bash — Inspect Qtrinet repo structure and ingestion note
- bash — Inspect SQLite schemas of Gutenberg DBs
- bash — Search repo for the 11 books notion
- bash — Count rows, texts, words per DB
- bash — Count by language in each DB
- bash — List all works with metadata
- job_output
- bash — Look for related reports and work files
- bash — Targeted ripgrep for book references
- bash — Read available corpora report header
- bash — Search pilotage docs for the 11 books
- bash — Read Verne alignment and parallel work reports
- bash — Read en-cours around the 11 books line
- … et 79 autres

**Synthèse produite :**

⏵ Clôture : 5 paires extraites, 3 faux identifiés, rapport et JSON écrits

**Résultat D — livres parallèles**

**5 paires réelles** extraites, **10 volumes**, **7 330 954 octets**, **1 226 225 mots** (mots mesurés, regex déclarée) :

| œuvre | langues | octets | mots | état |
|---|---|---:|---:|---|
| Monte-Cristo | en/fr | 3 454 006 | 585 036 | **partielle** : FR = tome I, **31 ch. sur 117** ; ratio 1,0147 sur les ch. 1–31 |
| Roméo et Juliette | en/fr | 390 664 | 65 593 | complète ; préface FR **3 871 mots** à retirer (pièce à 1,28) |
| Crime et Châtiment | en/es | 2 304 669 | 385 136 | complète ; **40 ch. ES / 39 EN** |
| Alice | en/fr | 335 408 | 56 204 | complète, 12 ch. |
| Le Tour du monde | en/fr | 846 207 | 134 256 | complète, 37 ch. |

Les 3 paires de la note sont retrouvées ; **Monte-Cristo est la seule partielle** (« FIN DU TOME PREMIER », 86 chapitres sans contrepartie française).

**Négatif principal : le corpus « vérifié » de Panini ne l'est pas.** 3 de ses 11 fichiers sont faux : `dracula_fr` = *Vocations Explained* (Downing, anglais), `metamorphosis_de` = *Library Work with Children* (Hazeltine, anglais), `pride_de` = *Pride and Prejudice* **en anglais** (PG 42671, contenance 0,8717). Le corpus non vérifié en ajoute deux : `around_es` = anglais PG 103 (0,954) et `frankenstein_de` = *Bessie and Her Friends*. **5 textes faux, 6 copies**, tous marqués `download_success: true` sans contrôle de langue.

**Les 11 livres — deux listes, trois réponses**
- **Wikisource** : les 11 fichiers FR sont présents (8 756 698 o, 1 379 587 mots, 5 188 pages, UTF-8 11/11, artefacts wikitexte 0), **0 manquant**. Pour en faire des paires : 1 existe (Tour du monde), 1 candidat (Misérables IV+V vs ES PG 78068, 222 530 vs 265 146 mots, ratio 1,19), **8 traductions anglaises à prendre**.
- **Gutenberg « vérifié »** : 8 vrais / 3 faux ; **4 traductions manquent** (Dracula FR, Métamorphose DE, Orgueil DE, Frankenstein DE). Les IDs enregistrés sont faux (31311, 915, 42671, 46762). **Gutenberg répond 503** (`retry-after: 21600`) : aucun téléchargement possible. Sources de rechange : Gutenberg, Projekt Gutenberg-DE, zeno.org, fr.wikisource.
- **11 paires** : 5 maintenant → corriger les 4 → 9 → ajouter Les Misérables (à vérifier) et Vingt mille lieues → 11.

**Écrit** : `data/livres_paralleles/<œuvre>/{en,fr|es}.txt` (10 fichiers, 7,1 Mo, aucun > 2,7 Mo) + `README.md` ; `reports/rapport-livres-paralleles.md` ; `reports/livres-paralleles.json` (114 457 o, inventaire comple
… [588 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/extraire_livres_paralleles.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/analyser_onze.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/livres_paralleles/controler_bases.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-livres-paralleles.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Locate Gutenberg backlog databases
- **T1** Inspect Qtrinet repo structure and ingestion note
- **T1** Inspect SQLite schemas of Gutenberg DBs
- **T1** Search repo for the 11 books notion
- **T1** Count rows, texts, words per DB
- **T1** Count by language in each DB
- **T1** List all works with metadata
- **T1** Look for related reports and work files
- **T1** Targeted ripgrep for book references
- **T1** Read available corpora report header
- **T1** Search pilotage docs for the 11 books
- **T1** Read Verne alignment and parallel work reports
- **T1** Read en-cours around the 11 books line
- **T1** Read roadmap D line context
- **T1** Exact search for the 11 books phrase
- **T1** List backlog fiches mentioning Wikisource
- **T1** Read Wikisource 11 books report
- **T1** Search archives for parallel works list
- **T1** Inspect corpus-commun index and data inventory
- **T1** Inspect Panini multilingual Gutenberg corpus
- **T1** Read Panini corpus note parallel works section
- **T1** Read multilingual verified metadata
- **T1** Read validation report and results JSON
- **T1** Find Wikisource output paths and manifest
- **T1** Read Wikisource collector header
- **T1** List Wikisource files and manifest
- **T1** Check disk space and SQLite availability
- **T1** Peek at Monte-Cristo raw text headers
- **T1** Inspect heads and tails of verified texts
- **T1** Detect actual title, author and language of 11 files
- **T1** Inspect headers of English and fake German files
- **T1** Hash and encoding markers of verified files
- **T1** Extract PG ids and identity clues from suspicious files
- **T1** Query Gutendex for missing translations
- **T1** Run extraction and measurements
- **T1** Print structural and artifact metrics
- **T1** Inspect chapter and scene heading styles
- **T1** Inspect Tour du monde FR headings and Romeo tail
- **T1** Inspect fake German Pride file content
- **T1** Compare opening lines of two Pride editions
- … et 45 autres

## 4. Mesures et résultats marquants

- **T1** `2,2 Mo, téléchargé depuis l'Internet Archive (le chemin `unicode.org/udhr/…` du`
- **T1** `[still running after 60000ms; moved to background job bash-1212]`
- **T1** `**`data/corpus_wiki_fr_palier1/`** : `train.txt` **3,44 Go** + `val.txt` 73 Mo + `test.txt` 37 Mo.`
- **T1** `dialogues) manque. C'est le point du « ~98 % Wikipédia » déjà noté.`
- **T1** `docs/pilotage/roadmap.md:56:| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte `
- **T1** `**Verdict** : **VALIDE** — les ancres distinctives se retrouvent à 93,2 % à ±2, contre 0,3 % quand les chapitres sont permutés (×272) ; les 37 chapitres se correspondent par leur contenu (diagonale n°`
- **T1** `- **N2** : **< 2,5** ? → **oui par la fenêtre** : 2,4759 / 2,4373 au grand corpus (1 024, 30 k pas) ; la porte **propre** reste à 2,7856. **Listes** : à quelle densité la qualité tient-elle ? → la nui`
- **T1** `- **A5.4** : **P1 tranché** — GPU **29,37 G év/s** contre FPGA projeté (19,3) → le kernel GPU.`
- **T1** `| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : étude faite, M0/M1 hors rig, P1 tranché ; **A2.6 clos** ; **A6.2** : 17,3 Go lus `
- **T1** `| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** `
- **T1** `| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309`
- **T1** `| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81`
- **T1** `work/n4/bilan-notes.md:19:- Diversité : Wikisource par les Pages — 11 livres, 8,76 Mo, épinglés ; Gutenberg 503.`
- **T1** `work/n4/nuit-notes.md:28:  Wikisource (`work/vals/litterature_val_1m.txt`, 1 Mo, 11 livres).`
- **T1** `reports/rapport-nuit-palier1-110k.md:54:4. **Le val littérature** (11 livres Wikisource, 8,76 Mo, `work/vals/litterature_val_1m.txt`) donne`
- **T1** `# D — La diversité n'est plus bloquée : Wikisource par les Pages, 4 livres, 3,48 Mo`
- **T1** `Étendre (20-50 livres → 30-80 Mo), dédupliquer contre le corpus littérature, et s'en servir comme`
- **T1** `reports/rapport-donnees-inventaire.md:50:| parallèles FR-EN (TMX compressés) | 2,96 Go | 10 | 2,2 % |`
- **T1** `docs/archive/verification-kimi-k3.md:224:| passe à chaud, 8 couches, noyau MXFP4 parallèle | 24 078 ms (chargement 5,8 · attention 6,8 · FFN 8,7) |`
- **T1** `docs/archive/etat-cerveau.md:14:> **lecteurs parallèles** y entre avec le chiffre qui manquait (×3,8 entre 1 et 8 lecteurs sur`
- **T1** `docs/archive/etat-cerveau.md:514:placements : 7,41 / 7,42 / 7,47 Go/s) — mais il faut des lecteurs parallèles pour l'atteindre,`
- **T1** `docs/archive/note-lecteurs-paralleles.md:21:| dans le moteur, la passe réelle (8 jetons de Qwen3-30B) | ~350 Mo/s utiles ; le **calcul** paie les défauts de page : 7,70 s → **3,65 s** après la prélect`
- **T1** `docs/archive/strata-pour-drave.md:123:> plus est nommé — le **`pread` explicite en parallèle**, 3 995 Mo/s contre 1 126 (×3,5), qui`
- **T1** `docs/archive/strata-pour-drave.md:187:   le **`pread` explicite en parallèle** (×3,5 sur le mécanisme) demande des tampons — chantier`
- **T1** `114:| `data/corpus_pdf/train.txt` | 295 760 347 | 8 306 610 | **en ≈ 70 %, fr ≈ 8 %** | livres : droits réservés | Biblio_large + CEGEP |`
- **T1** `R² 0,19 après dix couches avec deux directions seulement, borne inférieure).`
- **T1** `**Objectif**: Restitution 100% parfaite texte → dhātu → texte`
- **T1** `**Score perfection global**: 55.36%`
- **T1** `**Taux de perfection atteint**: 0.00% (0/11)`
- **T1** `Le système de restitution texte → dhātu → texte a atteint un score de perfection global de **55.36%**.`
- **T1** `✅ **Cycle reconstruction validé**: Le processus texte → dhātu → texte préserve l'essence sémantique avec 13.6% de fidélité.`
- **T1** `/dev/mapper/system-root   11T  9,2T  1,8T  85% /home/stephane/Data13TB`
- **T1** `[still running after 60000ms; moved to background job bash-1350]`
- **T1** `journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:12184:`[00001/17535] … · ? · 0 ms · ⚠️ texte vide · reste ~18 h 50`. Le premier ETA (18 h 47) est **biaisé** par les livres d'informatiq`
- **T1** `journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:25722:56:| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), document`
- **T1** `journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:30342:  493 ms · Que disent les livres sur TCP et les réseaux ?`
- **T1** `journal/sessions/868aa6c8-7570-437a-a51a-c50d37c2e49c/digest.md:30357:== Que disent les livres sur TCP et les réseaux ? (493 ms)`
- **T1** `total 8756698 1379587 cohérent True utf8 ko []`
- **T1** `211:  **7 330 954 octets** n'est pas 7,33 Mo de contenu unique : Alice EN et Orgueil EN sont déjà dans la`
- **T1** `326:Total `data/livres_paralleles/` : **7 330 954 octets** (7,0 Mio), 10 fichiers. **Aucun fichier > 100 Mo.**`
- **T1** `-2.08% fr pg13951 Les trois mousquetaires`
- **T1** `-1.84% de pg34811 Buddenbrooks: Verfall einer Familie`
- **T1** `-1.74% de pg56156 Venus im Pelz`
- **T1** `+0.94% en pg2641 A Room with a View`
- **T1** `+1.75% en pg67979 The Blue Castle: a novel`
- **T1** `+3.35% fr pg18143 Roméo et Juliette: Tragédie`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : b102bis-corpus-jw.json corpus-commun.json corpus-epingle-clean.json corpus-epingle.json corpus-epingle-long.json corpus-epingle-palier1.json corpus-epingle-reflow.json corpus-epingle-v2.json corpus-ep
- **T1** : oeuvre/lang bytes words BOM CRLF repl mojibake ctrl pg_start pg_end header footer sha8 annonce [stderr] Traceback (most recent call last):   File "<stdin>", line 6, in <module> ValueError: Sign not al

