# Plan de session — 85de8da3-77bb-49c2-b528-794d39c04040

> **Mandat vivant.** Écris ce fichier **avant** `en-cours`, mets-le à jour à chaque cycle,
> et passe `État : en pause` (arrêt) ou `État : terminé` (retrait) quand elle s'arrête.

- **Session** : `85de8da3-77bb-49c2-b528-794d39c04040`
- **Rôle** : **priorité T — traduction RSN du Gutenberg multilingue au paragraphe**
- **Périmètre** : R53, T0–T5, R52/B10.2bis (décodeur), I13 (interlingua), N6.3 (V14 multilingue), D (inventaire Gutenberg) ; priorité nouvelle du 21/12
- **Fichiers réservés** : `reports/rapport-traduction-rsn-*.md`, `reports/traduction-rsn-*.json`, `reports/rsn-traduction-gutenberg.md`, `reports/rsn-traduction-gutenberg.json`, `docs/pilotage/roadmap-t-traduction.md`, `docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md`, `docs/implantation/traduction-rsn.md`, `tools/traduction_rsn*.py`, `tools/tests/test_traduction_rsn*.py`, `work/traduction-rsn/`, `journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/`
- **Heartbeat** : 2026-12-23 10:40 EST
- **Prochaine action** : **T2b** — modules langue **de/es** et **parité Python/Rust** ; T2 fr/en fait via fr-RSN (10 460 par., RSN 100 %, sémantique FR 44,14 / EN 49,14, couverture FR 69,48 %, hash 100 %, fuite 0, `de`/`es` refusés).
- **État** : actif

## Mandat (préparé le 2026-12-21)

**Nouvelle priorité décidée par l'humain** après l'audit [`rapport-rsn-traduction-gutenberg.md`](../../../reports/rapport-rsn-traduction-gutenberg.md) : notre RSN **n'est pas encore** un moteur de traduction au paragraphe sur les langues du corpus Gutenberg multilingue. Elle est mature comme **format pivot/contrat/preuve** (RSN v0, preuves 42/42, projection interlingua 300/300, 128 tests) mais le décodeur sémantique mesuré est **sous le plancher chrF** (5,3–7,8 contre 39,6), l'interlingua ne fait que des projections de formats sur corpus synthétique, et il n'existe **aucun banc Gutenberg au paragraphe**. Objectif : construire le banc, mesurer la baseline RSN, ajouter les modules langue et le décodeur/générateur, puis une porte de traduction RSN mesurée, d'abord sur les langues réellement documentées (**en, fr, de, es**), sans prétendre à « toutes les langues » avant l'inventaire T0.

**Documents à lire au démarrage** : [`AGENTS.md`](../../../AGENTS.md) · [`en-cours.md`](../../../docs/pilotage/en-cours.md) · [`roadmap-t-traduction.md`](../../../docs/pilotage/roadmap-t-traduction.md) · [`R53`](../../../docs/pilotage/backlog/R53-traduction-rsn-paragraphe.md) · [`audit`](../../../reports/rapport-rsn-traduction-gutenberg.md) · [`protocole sémantique`](../../../docs/theorie/protocole-semantique.md).

## Premiers pas (T0, dans l'ordre)

1. **Inventorier et figer** : lire `data/livres_paralleles/README.md`, `reports/livres-paralleles.json` et les métadonnées Panini vérifiées ; écrire un manifeste `work/traduction-rsn/inventaire.json` avec œuvres × langues × paires, hashes, versions manquantes/partielles, et la décision de langues initiales (commencer en/fr, puis de/es).
2. **Nettoyer et aligner** : retirer les en-têtes/pieds Project Gutenberg, découper par chapitre puis paragraphe, aligner les paragraphes (règles + vérification d'un échantillon), documenter les cas partiels (Monte-Cristo FR tome I, Crime ES 40 vs 39, Roméo FR préface, Dracula FR bloquée).
3. **Figer le banc** : splits train/val/test disjoints par œuvre/chapitre/paragraphe, plancher `chrF(surface source, référence)` par paire, contrôle « copie source », contrôle de fuite (hashes/paragraphes de test absents du train) ; écrire la fiche de résultat T0 dans `reports/` + JSON strict.
4. **T1 baseline** : mesurer le pipeline RSN/interlingua existant sur une première paire (en→fr puis fr→en) même si le résultat est négatif ; pré-enregistrer le protocole avant de lancer ; comparer au plancher et à la copie source ; écrire le rapport honnête et la prochaine action.

## Avancement

- **T0 ✅ fait 21/12** : inventaire 17 œuvres / 39 fichiers / 16 paires + Dracula FR bloquée ; banc 26 321 paires 1:1 (15 paires V1 + 1 exploratoire Pride EN→DE) ; splits 17 886/2 711/5 724 ; plancher chrF macro test **23,01** (décalée 14,69, vide 0) ; fuite exacte 0 ; deux exécutions → même sha256 canonique ; 17 tests ([fiche](../../../reports/rapport-traduction-rsn-t0.md), [JSON](../../../reports/traduction-rsn-t0.json), [outils](../../../tools/traduction_rsn_t0.py)).
- **T1 ✅ fait 21/12 — NÉGATIF** : pré-enregistrement `work/traduction-rsn/t1/prereg-t1.md` (`T1-RSN-PREREG-V1`, SHA `ca2bd25e…`) ; baseline RSN/interlingua sur le test T0, 16 paires ×2 sens : macro V1 **plancher 23,33 · RSN 15,42 · plein 15,87** (delta −7,46, 0/30 directions positives) ; interlingua fidèle 11 180/11 180, langue cible permutée 0/30 changement ; allemand 1,61 préd./par et 31,45 % de sorties RSN vides ; 8 tests ([fiche](../../../reports/rapport-traduction-rsn-t1.md), [JSON](../../../reports/traduction-rsn-t1.json), [outil](../../../tools/traduction_rsn_t1.py)).

- **T2 partiel fr/en ✅ fait 21/12 via fr-RSN (F3/T2, F7-ter)** : modules `fr`/`en` portés par fr-RSN sur le test T0, 4 739 paragraphes FR + 5 721 EN uniques (10 460) : RSN valides 100 %, complet exact 100 %, sémantique **FR 44,14 / EN 49,14** contre `semantique_nu` 17,53 / 21,67, lignes FR 100 % / EN 94,49 %, miroir hash 100 %, accord atomes 1,000, déterminisme 50/50, fuite lignes longues train/test 0 ; tables train T0 (120 FR / 181 EN) ; `de`/`es` refusés (`FR_RSN_LANGUE`), **parité Python/Rust absente** ; morphologie FR activée dans T2 FR seulement (F7-ter) ; **rendement** F9/F9-bis/F9-ter : éval parallèle ×11,6–15,6, cache tables v2 (invalidation SHA-256 code, écriture atomique), **4,11 s à chaud** pour 10 460 paragraphes ([T2](../../../reports/rapport-traduction-rsn-t2-fr-rsn.md), [JSON T2](../../../reports/fr-rsn-t2.json), [spec modules](../../../docs/implantation/modules-langue-fr-rsn.md), [F7-ter](../../../reports/rapport-fr-rsn-lex-fr-ter.md), [F9-ter](../../../reports/rapport-fr-rsn-rendement-ter.md)). **Reste T2b** : `de`/`es` + parité Rust.

## Portes et critères d'acceptation

- T0 : manifeste reproductible, splits sans fuite, plancher par paire calculé, versions manquantes nommées.
- T1 : chrF par paire comparé au plancher, contrôles négatifs obligatoires (surface source, langue cible permutée, paragraphes mélangés, sortie vide).
- T3/T4 : chrF test > plancher sur chaque paire et moyenne macro ≥ 39,6 (seuil R52), sonde de langue basse, rejeu identique, aucune sélection sur test.
- T5 : intégration trace/rejeu, `porte-traduction-rsn` dans la passe complète, fonctionnement hors-ligne sous `unshare -rn`.

## Décisions humaines à consolider (en-cours, questions ouvertes)

- Définir « simple » : phrase déclarative courte ou paragraphe littéraire complet.
- Langues cibles initiales : proposer **en/fr d'abord**, puis de/es selon l'alignement disponible.
- Élargir le corpus ou s'en tenir aux sources locales vérifiées (pas de téléchargement à l'inférence).
- Autoriser un professeur local Qwen pour générer des données d'entraînement (jamais comme moteur RSN cible).

## Règles de session

- Un seul écrivain pour `en-cours`, `roadmap`, `AGENTS.md`, `journal/` et les commits : la session principale ; les sous-agents ne les touchent pas.
- Pré-enregistrer avant chaque entraînement/évaluation ; contrôle négatif et « ce qui pourrait le rendre faux » dans chaque fiche ; JSON strict ; `git add` explicite ; pas de réseau à l'inférence.
- Ne pas attendre : si une paire ou un alignement bloque, le nommer, prendre la suivante, et ne jamais bloquer plus de 30 min sans résultat.
- Ne pas mélanger la priorité T avec les seuils N1/N2/R31 ni le harnais : ils continuent séparément.

## Journal

[la session](../../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/) · [roadmap T](../../../docs/pilotage/roadmap-t-traduction.md) · [audit](../../../reports/rapport-rsn-traduction-gutenberg.md)
