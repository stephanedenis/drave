# Roadmap — priorité T : traduction RSN du Gutenberg multilingue au paragraphe

> **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/interlingua**. Verdict d'audit : la RSN est **mature comme format/pivot/preuve**, pas comme moteur de traduction — aucun décodeur RSN au-dessus du plancher chrF, pas de banc Gutenberg au paragraphe, pas d'analyseur/réalisateur multilingue pour les langues du corpus ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)). **T0 fait 21/12** (banc 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite 0) ; **T1 fait 21/12 et négatif** (baseline RSN/interlingua : macro V1 15,87 contre plancher 23,33, −7,46, 0/30 directions positives ; interlingua fidèle 11 180/11 180 mais aucune réalisation en langue cible) → **T2 modules langue** prochaine ([T0](../../reports/rapport-traduction-rsn-t0.md), [T1](../../reports/rapport-traduction-rsn-t1.md)). **Ne pas charger** pour une autre tâche.

## 1. Pourquoi cette priorité

- **RSN v0** : format exact (14 atomes, sac/ordre, annotation, preuves 42/42, projection interlingua 300/300, porte `porte-interlingua` 128 tests) — c'est le **contrat** qui peut porter le sens neutre.
- **Traduction** : le protocole sémantique UDHR 10 langues mesure l'encodeur (`rappel 0,426` vs `0,167`, sonde langue `0,100`) mais le décodeur reste à **chrF 5,3–7,8** contre un **plancher 39,6** ; B10.2bis est négatif (11,2/16,4), B10.3 bloquée, R52 n'atteint pas sa porte. Le décodeur interlingua (360/360, hybride exact 0,7778) projette des formats sur corpus synthétique, pas des paragraphes Gutenberg ([détail](../../reports/rapport-rsn-traduction-gutenberg.md)).
- **Corpus** : `data/livres_paralleles` (13 œuvres : en 13, fr 12, es 1) et Panini verified (6 œuvres en/fr/de) documentent **en, fr, de, es** ; l'inventaire T0 a figé **17 œuvres / 39 fichiers / 16 paires** (12 en→fr, 1 en→es, 3 en→de) + **1 paire bloquée** (Dracula FR, fichier erroné) ; versions manquantes/partielles nommées (Monte-Cristo FR tome I, Crime ES 40 contre EN 41, préface Roméo FR, appareil Bovary, Vingt mille lieues EN abrégé) ([rapport T0](../../reports/rapport-traduction-rsn-t0.md), [JSON T0](../../reports/traduction-rsn-t0.json)).

## 2. Les chantiers T

| # | chantier | contrat / livrable | porte / critère |
|---|---|---|---|
| **T0** ✅ fait 21/12 | Inventaire et banc Gutenberg multilingue au paragraphe | 17 œuvres / 39 fichiers / 16 paires, **26 321 paires 1:1**, splits train/val/test par chapitre/bloc (17786/2711/5724), fuite exacte 0, plancher chrF macro test **23,01** (décalée 14,69, vide 0), 15 paires banc V1 + 1 exploratoire (Pride EN→DE) + Dracula FR bloquée | banc reproductible (même sha256 canonique sur 2 exécutions), 0 fuite, plancher par paire + contrôles, versions manquantes nommées → **fait** ([fiche](../../reports/rapport-traduction-rsn-t0.md), [JSON](../../reports/traduction-rsn-t0.json)) |
| **T1** ✅ fait 21/12 | Baseline RSN/interlingua | pipeline existant surface→RSN→interlingua→surface (n1_surface + interlingua + formats console-texte) sur le test T0, 16 paires ×2 sens (15 V1 + 1 exploratoire) ; pré-enregistrement `work/traduction-rsn/t1/prereg-t1.md` (SHA `ca2bd25e…`) | **négatif** : macro V1 **plancher 23,33 · RSN 15,42 · plein 15,87 (delta −7,46)**, 0/30 directions positives ; interlingua fidèle 11 180/11 180 ; langue cible permutée 0/30 changement ; allemand 1,61 préd./par et 31,45 % de sorties RSN vides → **fait** ([fiche](../../reports/rapport-traduction-rsn-t1.md), [JSON](../../reports/traduction-rsn-t1.json)) |
| **T2** (prochaine) | Modules langue (analyse + réalisation) | pour chaque langue du corpus : décomposeur/analyse vers RSN (atomes, rôles, V14/N6.3), lexique, morphologie, ordre, réalisation RSN→surface ; spécifier l'implantation dans `docs/implantation/` | couverture lexicale mesurée ; taux d'analyse et de réalisation ; parité Python/Rust ; pas de langue hors corpus prétendue |
| **T3** | Décodeur/générateur RSN conditionné | attention croisée ou unités sémantiques multiples, copie des noms/nombres, arrêt sur chrF, 3 graines, entraînement sur paires T0 | chrF > plancher sur test par paire ; sonde de langue basse ; pas de triche surface ; comparaison Qwen local comme plafond externe, pas comme RSN |
| **T4** | Évaluation et généralisation | test paragraphes tenus à l'écart, langues/paires non vues, contrôles de fuite, qualité humaine par échantillon | chrF > plancher sur chaque paire et **chrF moyen ≥ 39,6** (seuil R52) ; contrôle humain ; rejeu identique |
| **T5** | Intégration, porte et hors-ligne | commande/API RSN traduction, trace/rejeu, fiche de résultat, `porte-traduction-rsn` dans la passe complète, fonctionnement hors-ligne | porte ajoutée et verte ; aucun réseau ; rapport JSON strict ; documentation à jour |

## 3. Ordre et dépendances

1. **T0 fait le 21/12** — inventaire/alignement/banc figés : 16 paires (en→fr 12, en→es 1, en→de 3), 26 321 paires 1:1, splits sans fuite exacte, plancher chrF macro **23,01** sur le test, 15 paires banc V1 + 1 exploratoire (Pride EN→DE) ; Dracula FR bloquée. Le corpus local documente 4 langues (en/fr/de/es), pas « toutes les langues » ([rapport](../../reports/rapport-traduction-rsn-t0.md)).
2. **T1 fait le 21/12 — négatif** : la baseline RSN/interlingua existante (pré-enregistrée) donne, sur le test T0 en 16 paires ×2 sens, **macro V1 plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87 (delta −7,46)**, **0/30 directions positives** ; le pivot interlingua est fidèle (11 180/11 180) mais **aucune sortie ne réalise la langue cible** (permutation 0/30 changement) ; l'allemand s'effondre à l'analyse (1,61 préd./par, 31,45 % de sorties vides). Le verrou est **T2 — modules langue** ([fiche](../../reports/rapport-traduction-rsn-t1.md), [JSON](../../reports/traduction-rsn-t1.json)).
3. **T2 puis T3** — modules langue (analyse + réalisation) d'abord, pour en/fr puis de/es ; T3 s'appuie sur la fiche R52 et sur B10.2bis (attention croisée) sans attendre B10.3 (raisonnement sur z).
4. **T4/T5** — portes par paire, seuil chrF ≥ 39,6 et intégration hors-ligne.

**Décisions humaines à consolider** : sens exact de « simple » (phrase déclarative courte ou paragraphe littéraire complet) ; langues cibles initiales (le banc T0 commence par en→fr, puis en→de et en→es ; élargir au-delà demande un corpus vérifié) ; corpus de référence (local vérifié vs élargissement Panini) ; autorisation d'un professeur local Qwen pour générer des données d'entraînement (jamais à l'inférence cible).

## 4. Ce qui n'est pas dans cette priorité

- La traduction par Qwen local hors RSN reste la **béquille** de comparaison, pas la cible RSN.
- Le raisonnement sur `z` (B10.3), le harnais natif hors-ligne et les seuils N1/N2/R31 continuent en parallèle mais ne bloquent pas T0/T1.
- A5.4 (FPGA) et R4.4 (vérité humaine OCR) restent hors chemin critique.

## Voir aussi

- [Audit de maturité RSN/traduction](../../reports/rapport-rsn-traduction-gutenberg.md) · [T0 — banc au paragraphe](../../reports/rapport-traduction-rsn-t0.md) · [T1 — baseline RSN/interlingua](../../reports/rapport-traduction-rsn-t1.md) · [JSON T1](../../reports/traduction-rsn-t1.json) · [R53 — fiche backlog](backlog/R53-traduction-rsn-paragraphe.md)
- [Roadmap maître](roadmap.md) · [Programme R](roadmap-r-lecteur.md) · [R52](backlog/R52-multilingue-decodeur.md) · [Protocole sémantique](../../docs/theorie/protocole-semantique.md) · [RSN](../../docs/implantation/format-rsn.md) · [Interlingua](interlingua-6-chantiers.md)
- [En-cours](en-cours.md) · [Session DSH dédiée](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md)
