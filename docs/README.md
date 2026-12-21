# La documentation de Drave — la carte

> **`docs/` dit ce qui reste vrai** (méthode, état, théorie, implantation) ; les **chiffres** sont dans
> [`reports/`](../reports/), le **récit daté** dans [`journal/`](../journal/). Un tableau de mesures dans `docs/`
> **déménage** dans `reports/`.

> [`AGENTS.md`](../AGENTS.md), [la vision](theorie/vision.md), la
> [roadmap](pilotage/roadmap.md) § « Lire les identifiants », l'**état** [`pilotage/en-cours.md`](pilotage/en-cours.md).
> **Chargement facultatif** : un par tâche.

## Méthode — comment on travaille

| document | pour quoi |
|---|---|
| [`methode/mission.md`](methode/mission.md) | la vision, les priorités |
| [`methode/echantillonnage-vdc.md`](methode/echantillonnage-vdc.md) | fenêtres déterministes (van der Corput) |
| [`methode/resultats.md`](methode/resultats.md) | le contrat d'un résultat |
| [`methode/rangement.md`](methode/rangement.md) | les dossiers et la revue |
| [`methode/organisation-du-depot.md`](methode/organisation-du-depot.md) | où écrire, nommer, horodater |
| [`methode/portes.md`](methode/portes.md) | lancer les portes, lire le registre |
| [`methode/illustrations.md`](methode/illustrations.md) | SVG obligatoire, vérification |
| [`methode/panini-nipada.md`](methode/panini-nipada.md) | Panini/Nipada, époque vs filiation |
| [`methode/miroir.md`](methode/miroir.md) | le miroir entrée/sortie, quatre règles |
| [`methode/ressources.md`](methode/ressources.md) | matériel, [GPU](theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), composition |
| [`methode/contexte.md`](methode/contexte.md) | le budget de [contexte](theorie/glossaire/entrees/contexte.md) : charger ou non |
| [`methode/chantier-autonome.md`](methode/chantier-autonome.md) | le chantier long |
| [`methode/continuite.md`](methode/continuite.md) | cycles DSH, sous-agents |
| [`methode/modularisation.md`](methode/modularisation.md) | diviser/paralléliser : la mesure |
| [`methode/relations-humaines.md`](methode/relations-humaines.md) | *carpe diem* |

## Pilotage — planification, état, suivi

| document | pour quoi |
|---|---|
| [`pilotage/README.md`](pilotage/README.md) | **carte du pilotage** : [lecture](theorie/glossaire/entrees/lecture.md), qui écrit quoi, outils |
| [`pilotage/en-cours.md`](pilotage/en-cours.md) | **état courant** : sessions, maintenant, chiffres, liens |
| [`pilotage/capacites.md`](pilotage/capacites.md) | les **capacités réelles** mesurées et utilisables |
| [`pilotage/manques.md`](pilotage/manques.md) | les **manques** mesurés *(daté 19/12)* |
| [`pilotage/roadmap.md`](pilotage/roadmap.md) | l'**ordre** : index du plan (A/B/N/R/I/T · S/L/D), prochaine action |
| [`pilotage/roadmap-a-moteur.md`](pilotage/roadmap-a-moteur.md) · [`roadmap-b-intelligence.md`](pilotage/roadmap-b-intelligence.md) · [`roadmap-n-natif.md`](pilotage/roadmap-n-natif.md) · [`roadmap-r-lecteur.md`](pilotage/roadmap-r-lecteur.md) · [`roadmap-t-traduction.md`](pilotage/roadmap-t-traduction.md) | pages A · B · N · R · T |
| [`pilotage/chantiers.md`](pilotage/chantiers.md) | relations, capacité |
| [`pilotage/plan-travail.md`](pilotage/plan-travail.md) | territoires, cadence |
| [`pilotage/programme-r.md`](pilotage/programme-r.md) · [`pilotage/programme-i.md`](pilotage/programme-i.md) · [`pilotage/plan-interactions.md`](pilotage/plan-interactions.md) | charte R · charte/plan I |
| [`pilotage/natif-plan.md`](pilotage/natif-plan.md) · [`pilotage/plans-tarif.md`](pilotage/plans-tarif.md) | plan natif · files par fenêtre tarifaire |
| [`pilotage/backlog/index.md`](pilotage/backlog/index.md) | le **backlog** : une fiche par fonctionnalité |
| [`pilotage/references-non-regression.md`](pilotage/references-non-regression.md) | **rouges tolérées**, repères d'une passe |
| [`pilotage/utilisation.md`](pilotage/utilisation.md) | ce qui marche aujourd'hui *(daté 29/11)* |
| [`pilotage/semaine-autonome.md`](pilotage/semaine-autonome.md) | chantier 7–14/11, Panini *(clos, daté)* |

## Théorie — ce qui reste vrai

| document | pour quoi |
|---|---|
| [`theorie/vision.md`](theorie/vision.md) | flots, cinq axes, ce qu'elle n'est pas |
| [`theorie/parcours.md`](theorie/parcours.md) | les **six parcours** |
| [`theorie/carte.md`](theorie/carte.md) | la carte des sujets |
| [`theorie/deux-entropies.md`](theorie/deux-entropies.md) | l'ordre n'est pas apprenable, la géométrie si |
| [`theorie/histoire.md`](theorie/histoire.md) | [Qtrinet](theorie/glossaire/entrees/qtrinet.md) → Drave, les trois âges |
| [`theorie/protocole-semantique.md`](theorie/protocole-semantique.md) | rejouer, converger, sens → texte |
| [`theorie/semantique-universaux.md`](theorie/semantique-universaux.md) | base typée : 15 champs, 502 classes |
| [`theorie/modules-cerveau-langage.md`](theorie/modules-cerveau-langage.md) | modules M1–M9, bus, négatifs |
| [`theorie/jeux-symboliques.md`](theorie/jeux-symboliques.md) | surface → [RSN-jeu](theorie/glossaire/entrees/rsn-jeu.md) → pensée, 71 langues, maîtres |
| [`theorie/interactions-modules.md`](theorie/interactions-modules.md) | **programme I** — formats, actions, socle neutre (Panini-FS) |
| [`theorie/genealogie-des-langues.md`](theorie/genealogie-des-langues.md) | [généalogie](theorie/glossaire/entrees/genealogie.md), avertissement époque/filiation |
| [`theorie/rsn-3-niveaux.md`](theorie/rsn-3-niveaux.md) · [`theorie/rsn-interface.md`](theorie/rsn-interface.md) · [`theorie/contrat-bloc-langue.md`](theorie/contrat-bloc-langue.md) | RSN à trois niveaux · interface · contrat du bloc langue |
| [`theorie/synthese/index.md`](theorie/synthese/index.md) | la synthèse en 8 chapitres |
| [`theorie/glossaire.md`](theorie/glossaire.md) | vocabulaire : [couche](theorie/glossaire/entrees/couche.md) vs étage, [unité](theorie/glossaire/entrees/unite.md) de sens, RSN |
| [`theorie/glossaire/README.md`](theorie/glossaire/README.md) | **336 fiches** du glossaire |
| [`theorie/architecture-native.md`](theorie/architecture-native.md) · [`theorie/modele-natif.md`](theorie/modele-natif.md) · [`theorie/blocs-fonctionnels.md`](theorie/blocs-fonctionnels.md) | format natif · modèle natif · blocs fonctionnels surface/matriciel |
| [`theorie/trois-mondes.md`](theorie/trois-mondes.md) | **N6** — neuronal, flou, mathématique : contrat RSN, deux identités, ports du natif |
| [`theorie/pensee-iterative.md`](theorie/pensee-iterative.md) | la RSN plurielle et les stratégies |
| [`theorie/lecture-rapide.md`](theorie/lecture-rapide.md) | la [lecture rapide](theorie/glossaire/entrees/lecture-rapide.md) humaine, 14 techniques |
| [`theorie/memoire-de-travail.md`](theorie/memoire-de-travail.md) | **R2.1** — écho, structure, filtre |
| [`theorie/pre-traitement-linguistique.md`](theorie/pre-traitement-linguistique.md) | couche heuristique : niveaux, cascade, coût |

## Implantation — comment c'est construit

| document | pour quoi |
|---|---|
| [`implantation/format-flux.md`](implantation/format-flux.md) | spécification [DRVF](theorie/glossaire/entrees/drvf.md) : [trace](theorie/glossaire/entrees/trace.md), [rejeu](theorie/glossaire/entrees/rejeu.md), transport |
| [`implantation/format-clusters.md`](implantation/format-clusters.md) · [`implantation/format-liste-h.md`](implantation/format-liste-h.md) | modèle éclaté en clusters · listes Huffman |
| [`implantation/format-rsn.md`](implantation/format-rsn.md) | **N6** — format du sens : corps, annotation floue, deux identités, refus |
| [`implantation/convertisseur.md`](implantation/convertisseur.md) · [`implantation/tokenisation.md`](implantation/tokenisation.md) | convertisseur, chargement · tokenisation native |
| [`implantation/contexte-long.md`](implantation/contexte-long.md) | 1 M de contexte : ce que ça veut dire, où ça casse |
| [`implantation/encodeur-visuel.md`](implantation/encodeur-visuel.md) | l'[OCR](theorie/glossaire/entrees/ocr.md) comme bloc classique : contrat, confiance, parité |
| [`implantation/bloc-linguistique.md`](implantation/bloc-linguistique.md) | bloc linguistique : niveaux, modes, substitution |
| [`implantation/bloc-tableaux.md`](implantation/bloc-tableaux.md) · [`implantation/bloc-code.md`](implantation/bloc-code.md) · [`implantation/bloc-maths.md`](implantation/bloc-maths.md) | blocs structurels : tableaux, code, maths |
| [`implantation/document-graph.md`](implantation/document-graph.md) · [`implantation/lecteur-controleur.md`](implantation/lecteur-controleur.md) · [`implantation/pipeline-lecture.md`](implantation/pipeline-lecture.md) | graphe de document · contrôleur · pipeline de lecture |
| [`implantation/banc-lecture.md`](implantation/banc-lecture.md) · [`implantation/tete-balayage.md`](implantation/tete-balayage.md) · [`implantation/corpus-gele.md`](implantation/corpus-gele.md) | banc · tête de balayage · corpus gelé |
| [`implantation/diehl-cook.md`](implantation/diehl-cook.md) | équations, contrat DRVM, RSN |
| [`implantation/moteur-de-pensee.md`](implantation/moteur-de-pensee.md) · [`implantation/modele-natif-3-niveaux.md`](implantation/modele-natif-3-niveaux.md) | state store, arbre d'états, stratégies, portes · guide du modèle natif à trois niveaux |
| [`implantation/llm-externe.md`](implantation/llm-externe.md) | [banc externe](theorie/glossaire/entrees/banc-externe.md), [professeur](theorie/glossaire/entrees/professeur.md), [élève](theorie/glossaire/entrees/eleve.md) |
| [`implantation/numa-segregation.md`](implantation/numa-segregation.md) · [`implantation/configuration-nvme-raid-amd.md`](implantation/configuration-nvme-raid-amd.md) | ségrégation [NUMA](theorie/glossaire/entrees/numa.md) mesurée · array [NVMe](theorie/glossaire/entrees/nvme-ssd-odirect-pread.md) |
| [`implantation/strategies-fpga.md`](implantation/strategies-fpga.md) | stratégies [FPGA](theorie/glossaire/entrees/fpga.md) : P0/P1/P2, M0/M1, RTL |
| [`implantation/plan-4-fpga-40g.md`](implantation/plan-4-fpga-40g.md) | quatre cartes : câblages 40G, rôles, images, portes |
| [`implantation/plan-blocs-fpga.md`](implantation/plan-blocs-fpga.md) | plan des blocs fonctionnels candidats au FPGA (P0–P5, J0–J5) |

## Produit — ce qui s'utilise aujourd'hui

| document | pour quoi |
|---|---|
| [`produit/demarrage.md`](produit/demarrage.md) | **quickstart** : trois commandes |
| [`produit/README.md`](produit/README.md) | **premier produit** : texte |
| [`produit/README.md` § 8](produit/README.md#8-faq--dix-questions) | **FAQ** : dix questions |
| [`produit/exemples.md`](produit/exemples.md) | cinq exemples |
| [`produit/ci.md`](produit/ci.md) | **intégration continue** |
| [`produit/interactions.md`](produit/interactions.md) | **programme I** : console, API, UI |
| [`produit/hors-ligne.md`](produit/hors-ligne.md) | hors-ligne : porte, harnais |

## Transversal et archive

| document | pour quoi |
|---|---|
| [`schemas/README.md`](schemas/README.md) | l'index des schémas et la convention SVG |
| [`archive/README.md`](archive/README.md) | plans, notes, études et états datés, hors chargement |
| [`REPRISE.md`](../REPRISE.md) | la **check-list de début de session** |

## La règle de rangement

`docs/` = **méthode, pilotage, théorie, implantation** ; `reports/` = **résultats** ; `journal/` = **récit daté** ;
`data/` = **[corpus](theorie/glossaire/entrees/corpus.md)**. Un tableau de mesures dans `docs/` **déménage** dans
`reports/`. Les **plans datés** sont dans [`archive/`](archive/README.md) ; l'ordre est dans
[`pilotage/roadmap.md`](pilotage/roadmap.md).
