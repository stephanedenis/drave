# Roadmap — priorité T : traduction RSN du Gutenberg multilingue au paragraphe

> **Résumé.** Nouvelle priorité au 21/12/2026 : **traduire des paragraphes simples entre les langues du corpus Gutenberg multilingue via la RSN/interlingua**. Verdict d'audit : la RSN est **mature comme format/pivot/preuve**, pas comme moteur de traduction — aucun décodeur RSN au-dessus du plancher chrF, pas de banc Gutenberg au paragraphe, pas d'analyseur/réalisateur multilingue pour les langues du corpus ([audit](../../reports/rapport-rsn-traduction-gutenberg.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)). **Ne pas charger** pour une autre tâche.

## 1. Pourquoi cette priorité

- **RSN v0** : format exact (14 atomes, sac/ordre, annotation, preuves 42/42, projection interlingua 300/300, porte `porte-interlingua` 128 tests) — c'est le **contrat** qui peut porter le sens neutre.
- **Traduction** : le protocole sémantique UDHR 10 langues mesure l'encodeur (`rappel 0,426` vs `0,167`, sonde langue `0,100`) mais le décodeur reste à **chrF 5,3–7,8** contre un **plancher 39,6** ; B10.2bis est négatif (11,2/16,4), B10.3 bloquée, R52 n'atteint pas sa porte. Le décodeur interlingua (360/360, hybride exact 0,7778) projette des formats sur corpus synthétique, pas des paragraphes Gutenberg ([détail](../../reports/rapport-rsn-traduction-gutenberg.md)).
- **Corpus** : `data/livres_paralleles` (13 œuvres : en 13, fr 12, es 1) et Panini verified (6 œuvres en/fr/de) documentent **en, fr, de, es** ; versions manquantes/partielles (Dracula FR, Monte-Cristo FR tome I, Crime ES 40 vs 39, préface Roméo FR). Aucun alignement au paragraphe ni split figé.

## 2. Les chantiers T

| # | chantier | contrat / livrable | porte / critère |
|---|---|---|---|
| **T0** | Inventaire et banc Gutenberg multilingue au paragraphe | figer œuvres × langues × paires, texte propre (sans en-têtes PG), alignement par paragraphe/chapitre, splits train/val/test disjoints, hashes, manifeste JSON | banc reproductible ; splits sans fuite ; plancher chrF(source→cible) calculé par paire ; contrôle « copie source » ; versions manquantes nommées |
| **T1** | Baseline RSN/interlingua | pipeline surface→RSN/interlingua→surface sur T0, avec les modules existants ; mesurer même si négatif | chrF par paire comparé au plancher ; contrôle négatif surface source et langue mélangée ; rapport honnête |
| **T2** | Modules langue (analyse + réalisation) | pour chaque langue du corpus : décomposeur/analyse vers RSN (atomes, rôles, V14/N6.3), lexique, morphologie, ordre, réalisation RSN→surface | couverture lexicale mesurée ; taux d'analyse et de réalisation ; parité Python/Rust ; pas de langue hors corpus prétendue |
| **T3** | Décodeur/générateur RSN conditionné | attention croisée ou unités sémantiques multiples, copie des noms/nombres, arrêt sur chrF, 3 graines, entraînement sur paires T0 | chrF > plancher sur test par paire ; sonde de langue basse ; pas de triche surface ; comparaison Qwen local comme plafond externe, pas comme RSN |
| **T4** | Évaluation et généralisation | test paragraphes tenus à l'écart, langues/paires non vues, contrôles de fuite, qualité humaine par échantillon | chrF > plancher sur chaque paire et **chrF moyen ≥ 39,6** (seuil R52) ; contrôle humain ; rejeu identique |
| **T5** | Intégration, porte et hors-ligne | commande/API RSN traduction, trace/rejeu, fiche de résultat, `porte-traduction-rsn` dans la passe complète, fonctionnement hors-ligne | porte ajoutée et verte ; aucun réseau ; rapport JSON strict ; documentation à jour |

## 3. Ordre et dépendances

1. **T0 d'abord** — sans inventaire/alignement/banc, toute mesure est incomparable ; c'est aussi la réponse à « toutes les langues » (le corpus local en documente 4 : en/fr/de/es).
2. **T1 baseline** — mesurer RSN/interlingua tel quel, probablement sous le plancher ; le négatif est un résultat qui fixe le verrou.
3. **T2 et T3 en parallèle** — modules langue par langue et décodeur/générateur ; T3 s'appuie sur la fiche R52 et sur B10.2bis (attention croisée) sans attendre B10.3 (raisonnement sur z).
4. **T4/T5** — portes par paire, seuil chrF ≥ 39,6 et intégration hors-ligne.

**Décisions humaines à consolider** : sens exact de « simple » (phrase déclarative courte ou paragraphe littéraire complet) ; langues cibles initiales (commencer en/fr puis de/es) ; corpus de référence (local vérifié vs élargissement Panini) ; autorisation d'un professeur local Qwen pour générer des données d'entraînement (jamais à l'inférence cible).

## 4. Ce qui n'est pas dans cette priorité

- La traduction par Qwen local hors RSN reste la **béquille** de comparaison, pas la cible RSN.
- Le raisonnement sur `z` (B10.3), le harnais natif hors-ligne et les seuils N1/N2/R31 continuent en parallèle mais ne bloquent pas T0/T1.
- A5.4 (FPGA) et R4.4 (vérité humaine OCR) restent hors chemin critique.

## Voir aussi

- [Audit de maturité RSN/traduction](../../reports/rapport-rsn-traduction-gutenberg.md) · [R53 — fiche backlog](backlog/R53-traduction-rsn-paragraphe.md)
- [Roadmap maître](roadmap.md) · [Programme R](roadmap-r-lecteur.md) · [R52](backlog/R52-multilingue-decodeur.md) · [Protocole sémantique](../../docs/theorie/protocole-semantique.md) · [RSN](../../docs/implantation/format-rsn.md) · [Interlingua](interlingua-6-chantiers.md)
- [En-cours](en-cours.md) · [Session DSH dédiée](../../journal/sessions/85de8da3-77bb-49c2-b528-794d39c04040/plan.md)
