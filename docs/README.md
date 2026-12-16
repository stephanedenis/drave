# La documentation de Drave — la carte

> **`docs/` dit ce qui reste vrai** : la méthode, l'état, la théorie, l'implantation. Les **chiffres** vivent dans
> [`reports/`](../reports/) ; le **récit daté** dans [`journal/`](../journal/). Une page de `docs/` qui se remplit de
> tableaux de mesures **déménage** dans `reports/`.

> **Nouveau ?** [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), puis la
> [roadmap](pilotage/roadmap.md) § « Lire les identifiants ». L'**état courant** est
> [`pilotage/en-cours.md`](pilotage/en-cours.md). **Chargement facultatif** : un document par tâche.

## Méthode — comment on travaille

| document | pour quoi |
|---|---|
| [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
| [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
| [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
| [`methode/rangement.md`](methode/rangement.md) | les quatre dossiers et la revue |
| [`methode/organisation-du-depot.md`](methode/organisation-du-depot.md) | où écrire quoi, comment nommer et horodater |
| [`methode/portes.md`](methode/portes.md) | lancer les portes, lire le registre, les rouges connues |
| [`methode/illustrations.md`](methode/illustrations.md) | SVG obligatoire, conversion, vérification |
| [`methode/panini-nipada.md`](methode/panini-nipada.md) | Panini/Nipada, l'avertissement époque/filiation |
| [`methode/miroir.md`](methode/miroir.md) | le miroir entrée/sortie et ses quatre règles |
| [`methode/ressources.md`](methode/ressources.md) | le matériel, les [GPU](theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), la composition mesurée |
| [`methode/contexte.md`](methode/contexte.md) | le budget de [contexte](theorie/glossaire/entrees/contexte.md) : ce qu'on charge, ce qu'on ne charge pas |
| [`methode/chantier-autonome.md`](methode/chantier-autonome.md) | le chantier long |
| [`methode/continuite.md`](methode/continuite.md) | les cycles DSH, les sous-agents |
| [`methode/modularisation.md`](methode/modularisation.md) | diviser ou paralléliser : ce que la mesure dit |
| [`methode/relations-humaines.md`](methode/relations-humaines.md) | *carpe diem* |

## Pilotage — planification, état, suivi

| document | pour quoi |
|---|---|
| [`pilotage/README.md`](pilotage/README.md) | la **carte du pilotage** : [lecture](theorie/glossaire/entrees/lecture.md), qui écrit quoi, outils |
| [`pilotage/en-cours.md`](pilotage/en-cours.md) | l'**état courant** : synthèse, chantiers, sessions actives |
| [`pilotage/roadmap.md`](pilotage/roadmap.md) | l'**ordre** : A/B/N/R/I · S/L/D, état et prochaine action |
| [`pilotage/chantiers.md`](pilotage/chantiers.md) | relations, capacité *(daté 02/11)* |
| [`pilotage/plan-travail.md`](pilotage/plan-travail.md) | territoires, cadence *(daté 02/11)* |
| [`pilotage/programme-r.md`](pilotage/programme-r.md) · [`pilotage/programme-i.md`](pilotage/programme-i.md) · [`pilotage/plan-interactions.md`](pilotage/plan-interactions.md) | charte du programme R · charte et plan du programme I (interactions) |
| [`pilotage/natif-plan.md`](pilotage/natif-plan.md) · [`pilotage/plans-tarif.md`](pilotage/plans-tarif.md) | le plan natif · les files par fenêtre tarifaire |
| [`pilotage/backlog/index.md`](pilotage/backlog/index.md) | le **backlog** : une fiche par fonctionnalité (R, A/B/N, programme I) |
| [`pilotage/references-non-regression.md`](pilotage/references-non-regression.md) | les **rouges tolérées** et les repères d'une passe |
| [`pilotage/utilisation.md`](pilotage/utilisation.md) | ce qui marche aujourd'hui *(daté 27/10)* |
| [`pilotage/manques.md`](pilotage/manques.md) | les manques mesurés *(daté 27/10)* |
| [`pilotage/semaine-autonome.md`](pilotage/semaine-autonome.md) | le chantier 7–14/11, Panini *(clos, daté)* |

## Théorie — ce qui reste vrai

| document | pour quoi |
|---|---|
| [`theorie/vision.md`](theorie/vision.md) | les flots, les cinq axes, ce qu'elle n'est pas |
| [`theorie/parcours.md`](theorie/parcours.md) | les **six parcours** |
| [`theorie/carte.md`](theorie/carte.md) | la carte des sujets, bloc par bloc |
| [`theorie/deux-entropies.md`](theorie/deux-entropies.md) | l'ordre n'est pas apprenable, la géométrie l'est |
| [`theorie/histoire.md`](theorie/histoire.md) | [Qtrinet](theorie/glossaire/entrees/qtrinet.md) → Drave, les trois âges |
| [`theorie/protocole-semantique.md`](theorie/protocole-semantique.md) | rejouer, converger, sens → texte |
| [`theorie/semantique-universaux.md`](theorie/semantique-universaux.md) | la base typée : 15 champs, 502 classes |
| [`theorie/modules-cerveau-langage.md`](theorie/modules-cerveau-langage.md) | les modules M1–M9, le bus et les négatifs |
| [`theorie/jeux-symboliques.md`](theorie/jeux-symboliques.md) | surface → [RSN-jeu](theorie/glossaire/entrees/rsn-jeu.md) → pensée, 71 langues, maîtres |
| [`theorie/interactions-modules.md`](theorie/interactions-modules.md) | **programme I** — formats, actions, interaction, socle neutre (Panini-FS) |
| [`theorie/genealogie-des-langues.md`](theorie/genealogie-des-langues.md) | la [généalogie](theorie/glossaire/entrees/genealogie.md) et l'avertissement époque/filiation |
| [`theorie/rsn-3-niveaux.md`](theorie/rsn-3-niveaux.md) · [`theorie/rsn-interface.md`](theorie/rsn-interface.md) · [`theorie/contrat-bloc-langue.md`](theorie/contrat-bloc-langue.md) | le RSN à trois niveaux · son interface · le contrat du bloc langue |
| [`theorie/synthese/index.md`](theorie/synthese/index.md) | la synthèse en 8 chapitres |
| [`theorie/glossaire.md`](theorie/glossaire.md) | le vocabulaire : [couche](theorie/glossaire/entrees/couche.md) vs étage, [unité](theorie/glossaire/entrees/unite.md) de sens, RSN |
| [`theorie/glossaire/README.md`](theorie/glossaire/README.md) | les **336 fiches** du glossaire |
| [`theorie/architecture-native.md`](theorie/architecture-native.md) · [`theorie/modele-natif.md`](theorie/modele-natif.md) | le format natif · le modèle natif, le bus, les blocs |
| [`theorie/trois-mondes.md`](theorie/trois-mondes.md) | **N6** — le neuronal, le flou et le mathématique : le contrat RSN qui les compose, deux identités, les ports du natif |
| [`theorie/pensee-iterative.md`](theorie/pensee-iterative.md) | la RSN plurielle et les stratégies |
| [`theorie/lecture-rapide.md`](theorie/lecture-rapide.md) | la [lecture rapide](theorie/glossaire/entrees/lecture-rapide.md) humaine, les 14 techniques |
| [`theorie/memoire-de-travail.md`](theorie/memoire-de-travail.md) | **R2.1** — écho, structure, filtre |
| [`theorie/pre-traitement-linguistique.md`](theorie/pre-traitement-linguistique.md) | la couche heuristique : niveaux, cascade, coloration, coût |

## Implantation — comment c'est construit

| document | pour quoi |
|---|---|
| [`implantation/format-flux.md`](implantation/format-flux.md) | la spécification [DRVF](theorie/glossaire/entrees/drvf.md) : [trace](theorie/glossaire/entrees/trace.md), [rejeu](theorie/glossaire/entrees/rejeu.md), transport |
| [`implantation/format-clusters.md`](implantation/format-clusters.md) · [`implantation/format-liste-h.md`](implantation/format-liste-h.md) | le modèle éclaté en clusters · le format des listes Huffman |
| [`implantation/format-rsn.md`](implantation/format-rsn.md) | **N6** — le format du sens : corps exact, annotation floue, deux identités, refus |
| [`implantation/convertisseur.md`](implantation/convertisseur.md) · [`implantation/tokenisation.md`](implantation/tokenisation.md) | le convertisseur et le chargement · la tokenisation native |
| [`implantation/contexte-long.md`](implantation/contexte-long.md) | ce que 1 M de contexte veut dire, et par où ça casse |
| [`implantation/encodeur-visuel.md`](implantation/encodeur-visuel.md) | l'[OCR](theorie/glossaire/entrees/ocr.md) comme bloc classique : contrat, confiance, parité, porte |
| [`implantation/bloc-linguistique.md`](implantation/bloc-linguistique.md) | le bloc linguistique : niveaux, modes, substitution |
| [`implantation/bloc-tableaux.md`](implantation/bloc-tableaux.md) · [`implantation/bloc-code.md`](implantation/bloc-code.md) · [`implantation/bloc-maths.md`](implantation/bloc-maths.md) | les blocs structurels : tableaux, code, maths |
| [`implantation/document-graph.md`](implantation/document-graph.md) · [`implantation/lecteur-controleur.md`](implantation/lecteur-controleur.md) · [`implantation/pipeline-lecture.md`](implantation/pipeline-lecture.md) | le graphe de document · le contrôleur · le pipeline de lecture |
| [`implantation/banc-lecture.md`](implantation/banc-lecture.md) · [`implantation/tete-balayage.md`](implantation/tete-balayage.md) · [`implantation/corpus-gele.md`](implantation/corpus-gele.md) | le banc · la tête de balayage · le corpus gelé |
| [`implantation/diehl-cook.md`](implantation/diehl-cook.md) | équations, contrat DRVM, RSN |
| [`implantation/moteur-de-pensee.md`](implantation/moteur-de-pensee.md) · [`implantation/modele-natif-3-niveaux.md`](implantation/modele-natif-3-niveaux.md) | state store, arbre d'états, stratégies, portes · le guide du modèle natif à trois niveaux (surface, RSN, pensée) |
| [`implantation/llm-externe.md`](implantation/llm-externe.md) | le [banc externe](theorie/glossaire/entrees/banc-externe.md), le [professeur](theorie/glossaire/entrees/professeur.md) et l'[élève](theorie/glossaire/entrees/eleve.md) |
| [`implantation/numa-segregation.md`](implantation/numa-segregation.md) · [`implantation/configuration-nvme-raid-amd.md`](implantation/configuration-nvme-raid-amd.md) | la ségrégation [NUMA](theorie/glossaire/entrees/numa.md) mesurée · l'array [NVMe](theorie/glossaire/entrees/nvme-ssd-odirect-pread.md) |
| [`implantation/strategies-fpga.md`](implantation/strategies-fpga.md) | les stratégies [FPGA](theorie/glossaire/entrees/fpga.md) : P0/P1/P2, M0/M1, RTL |
| [`implantation/plan-4-fpga-40g.md`](implantation/plan-4-fpga-40g.md) | le plan des quatre cartes : les câblages 40G, les rôles, les images et les portes |

## Produit — ce qui s'utilise aujourd'hui

| document | pour quoi |
|---|---|
| [`produit/demarrage.md`](produit/demarrage.md) | le **quickstart** : trois commandes |
| [`produit/README.md`](produit/README.md) | le **premier produit** : analyser un texte |
| [`produit/README.md` § 8](produit/README.md#8-faq--dix-questions) | la **FAQ** : dix questions vérifiées |
| [`produit/exemples.md`](produit/exemples.md) | cinq exemples réels |
| [`produit/ci.md`](produit/ci.md) | l'**intégration continue** |
| [`produit/interactions.md`](produit/interactions.md) | le **programme I** : console, API, UI (formats, actions, interaction, socle) |

## Transversal et archive

| document | pour quoi |
|---|---|
| [`schemas/README.md`](schemas/README.md) | l'index des schémas et la convention SVG |
| [`archive/README.md`](archive/README.md) | les plans, notes et études de 2026-09/10, hors chargement |
| [`REPRISE.md`](../REPRISE.md) | la **check-list de début de session** |

## La règle de rangement

`docs/` = **méthode, pilotage, théorie, implantation** ; `reports/` = **résultats** ; `journal/` = **récit daté** ;
`data/` = **[corpus](theorie/glossaire/entrees/corpus.md)**. Un tableau de mesures dans `docs/` **déménage** dans
`reports/`. Les **plans datés** sont dans [`archive/`](archive/README.md) ; l'ordre est dans
[`pilotage/roadmap.md`](pilotage/roadmap.md).
