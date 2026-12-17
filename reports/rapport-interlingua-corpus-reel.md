# Rapport — C3d : corpus de contenu réel pour l'interlingua

**Ligne** : C3d · **Module** : `tools/interactions/corpus_reel_interlingua.py` · **Mesure** :
`reports/interlingua-corpus-reel.json` · **Tests** :
`tools/tests/interactions/test_corpus_reel_interlingua.py` · **Porte** : test ajouté
seulement au lancement manuel (non modifié dans `tools/porte-interlingua.sh`).

## Dispositif

Corpus **réel** de 3 classes équilibrées, construit **à la demande** depuis les sources
locales en lecture seule et **bornée** (aucune donnée lourde embarquée) :

- `litterature` : `data/corpus_fr_litterature.txt`, lignes 170–369 (200 lignes lues) ;
- `theorie-methode` : `docs/theorie/*.md` et `docs/methode/*.md` (8 premiers fichiers
  triés par motif, 150 lignes lues par fichier) ;
- `technique-implantation` : `docs/implantation/*.md` (8 premiers fichiers triés,
  150 lignes lues par fichier).

Les fichiers de contexte plus massifs (`data/corpus_fr.txt`, `data/corpus_fr_val.txt`,
`data/udhr/articles.jsonl`) ont été inspectés par `head`/`wc -l` mais ne sont pas
échantillonnés ici : les trois classes retenues couvrent déjà littérature, théorie/méthode
et implémentation avec des extraits français bornés et traçables.

Chaque document (20–80 mots, moyenne 45,69) porte sa **provenance**
`{source, ligne, offset, mots}` et son corps neutre `{type: document, titre: Extrait,
paragraphes: [texte], liste: []}` est rendu dans les **6 formats** (`formats.rendre` :
console-texte, html, json-rsn, markdown, xml, csv). Une variante **bruitée légère**
(casse/espaces/ponctuation, rendue par `formats.rendre`) conserve le gold. Le tirage
par classe est seedé ; `corpus_reel(90, 0)` est identique sur deux appels.

## Sources et échantillonnage

| Classe | Candidats extraits | Fichiers lus | Documents retenus |
|---|---:|---:|---:|
| `litterature` | 39 | 1 | 30 |
| `theorie-methode` | 190 | 16 | 30 |
| `technique-implantation` | 109 | 8 | 30 |
| **Total** | **338** | **25** | **90** |

## Chiffres (seeds 0, 1, 2)

| Mesure | Valeur |
|---|---|
| Documents | 90 (30/classe, 30/fold, folds 3) |
| Mots par document | min 20, max 79, moyenne 45,69 ; total 4 112 |
| Surfaces rendues | 90 × 6 = 540 (188 465 octets ; moyenne 349,01 o) |
| Surfaces bruitées | 540 (198 925 octets), gold conservé 100 %, distinctes 90/90 |
| Vocabulaire unique réel | **1 519** tokens uniques surfaces (moyenne 3 seeds ; 1 516 au seed 0), **1 503** textes |
| Vocabulaire unique jouet C3c | 133 tokens uniques surfaces, 109 textes (ratio surfaces 11,42×) |
| Sonde classe (Naïve Bayes, 3 folds) | moyenne 0,8512 ; min 0,7333 ; bruit 0,8512 (chute 0,0) |
| Fuite train/test | **0** identifiants et **0** surfaces (tous folds, tous seeds) |
| Étiquettes permutées (rotation) | moyenne 0,0883 (max 0,1389) — chute moyenne 0,763 |
| Corpus permuté | moyenne 0,0685 (max 0,1167) — chute moyenne 0,7827 |
| Neutre (feature constante) | 0,3333 — chute moyenne 0,5179 |
| Jouet C3c (mêmes contrôles) | classe 1,0 ; permutées 0,0 ; corpus permuté 0,0 ; neutre 0,3333 ; fuite 0 |
| Temps mesure (3 seeds) | ≈ 2,80 s |

## Contrôles négatifs

- **Fuite** : 0 intersection d'identifiants et de surfaces entre train et test sur les
  3 folds × 3 seeds ; splits disjoints équilibrés par classe (10 docs/classe/fold).
- **Étiquettes permutées** : rotation cyclique des classes côté train → 0,0883 moyen
  (chute 0,763 ≥ 0,20).
- **Corpus permuté** : dérangement seedé **équilibré par document** (chaque document
  reçoit une étiquette d'une autre classe, répartie à parts égales entre les deux autres,
  et la conserve sur ses 6 formats) → 0,0685 moyen (chute 0,7827 ≥ 0,20). Un mélange
  i.i.d. au niveau des surfaces avait produit un faux alignement de majorité sur le
  vocabulaire fermé du jouet (fold à 0,944) ; le dérangement équilibré garde un contrôle
  net et stable.
- **Neutre** : feature constante `{"neutre": 1}` → 0,3333 (hasard à 3 classes, chute
  0,5179).
- **Bruit léger** : 540 variantes bruitées, gold conservé, surfaces toutes distinctes des
  bases, exactitude de sonde maintenue (chute moyenne 0,0 ≤ 0,05) ; 6/6 formats relus par
  `formats.lire` sur les surfaces de base.
- **Déterminisme** : `corpus_reel(90, 0)` strictement identique sur deux appels ; seeds
  différents → provenances différentes ; JSON strict vérifié (`allow_nan=False`, rejet de
  `NaN`/`Infinity` par le parseur de test et par la porte).
- **Absences** : `SourcesIndisponibles` nommé si une classe manque ou fournit moins de
  candidats que demandé ; tests `skipUnless(sources_disponibles())` pour ne pas dépendre
  des données lourdes.

## Limites (ce qui pourrait être faux)

- **Extraits locaux courts** (20–80 mots) et **bornés** : la littérature ne lit que
  200 lignes d'un seul fichier (39 candidats pour 30 tirés), les docs 150 lignes × 8
  fichiers par motif ; le corpus n'est pas représentatif de la langue réelle.
- **3 classes seulement**, séparabilité dépendante du style des sources (littérature
  narrative vs procédé technique) ; la sonde atteint 0,85, pas 1,0, mais la frontière
  entre théorie/méthode et implémentation est poreuse.
- **Surfaces rendues par `formats.rendre`** : la sonde lit la surface du format, pas le
  corps ; aucun test B13/T15, aucune validation humaine, aucun gold sémantique fin.
- **Vocabulaire** : les tokens uniques sont comptés après normalisation `mots_texte`
  (minuscules, accents retirés) sur les surfaces, qui incluent les clés/marqueurs de
  format ; la comparaison au jouet C3c est donc surtout un ordre de grandeur (15× environ).
- **Bruit synthétique** (casse/espaces/ponctuation) : `features_texte` passe en minuscules
  et ignore les espaces, donc la chute nulle mesure la cohérence du pipeline, pas la
  robustesse sémantique ou morphologique réelle.
- **Provenance** : ligne = début du paragraphe source ; un extrait peut être une
  sous-fenêtre ou un découpage en mots d'un paragraphe plus long (ponctuation simplifiée
  lors d'un découpage long).
- **Filtre PII/secret** : regex de prudence (courriels, clés, téléphones, hash longs),
  sans garantie exhaustive sur des sources futures ; le choix des motifs de sources et
  des bornes est manuel et pourrait déséquilibrer les classes si les docs changent.
- **Porte** : le test n'est pas ajouté à `tools/porte-interlingua.sh` (consigne) ; la
  porte vérifie néanmoins la stricte JSON des `reports/interlingua-*.json` dont ce rapport.
