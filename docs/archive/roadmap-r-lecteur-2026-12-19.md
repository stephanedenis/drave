# Roadmap — programme R, le lecteur (la nouvelle cible)

> **Résumé.** R0 est **close** (lecteur v0, R0.1–R0.3, R0.6, R0.7 ; R0.4/R0.5 négatifs nommés) ;
> R4.1–R4.3 sont mesurés et R4.4 est mesurée sur scans simulés mais **ouverte sur les scans réels**
> (vérité humaine). R1/R2/R3 attendent N2/N4 ; R5 attend R3 et B10.3. Les décisions humaines du
> 17/12 (J4 41/46 désaccords, Panini 26 signatures/21 langues, R4.4 30 pages/10 prêtes) sont dans
> le [dossier](../../reports/dossier-decisions-2026-12-17.md). **Charger** pour une tâche R ;
> la charte longuement rédigée est [`programme-r.md`](../pilotage/programme-r.md).

## Programme R — Le lecteur (la nouvelle cible)

**Charte : [le programme R](../pilotage/programme-r.md)** — les six phases, ce qui tient, ce qui ne tient pas,
les trois lois. **La cible** : lire un document comme un humain lit vite — survoler, balayer, lire
sélectivement, revenir — en payant le calcul au prorata de ce qui est lu, et **prouver** la
compréhension par la restitution. **La métrique** est la compréhension par unité de calcul (une
courbe vitesse-compréhension avec contrôle négatif), pas le débit. Concept :
[`lecture-rapide.md`](../theorie/lecture-rapide.md).

### Les six phases

| phase | livrable | ce qui est mesuré | dépend de |
|---|---|---|---|
| **R0 — le lecteur v0** | [graphe de document](../theorie/glossaire/entrees/graphe-de-document.md), contrôleur classique, banc | exactitude, citation, événements, octets, secondes ; courbe par type | **rien** (modèle externe) |
| **R1 — la fenêtre native** | contexte hiérarchique, curriculum, tokenisation | PPL à 1 000 octets, aiguille native, stabilité | R0, N1 ; plafonné par N2 |
| **R2 — la mémoire** | gist, entités, store épisodique, [relecture](../theorie/glossaire/entrees/relecture.md) | réponse multi-sections, citation, relecture | R1, et le négatif de mémoire (acquis) |
| **R3 — la restitution** | SFT de lecture, réponse/résumé/extraction, citations | exactitude tenue à l'écart, [fidélité](../theorie/glossaire/entrees/fidelite.md) | R0, R2 ; plafonné par N4 |
| **R4 — les blocs structurels** | tableaux ✅, code ✅, maths ✅, vision/OCR 🧱 | extraction exacte, exécution, [layout](../theorie/glossaire/entrees/layout.md) | R0 |
| **R5 — la lecture croisée** | multi-documents, [retrieval](../theorie/glossaire/entrees/retrieval.md), multilingue | comparaison, provenance, traduction | R3 ; encodeur exécutable (manque M4) |

### R0 — le lecteur v0 (système, sans entraînement)

C'est la **priorité** : un lecteur au niveau **système**, avec le moteur existant et un modèle
externe, pour établir la cible avant de la porter dans le natif.

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R0.1** | **graphe de document** : régions typées (titre, section, paragraphe, [tableau](../theorie/glossaire/entrees/tableau.md), code, maths, figure), offsets, provenance ; parseurs PDF/HTML/DOCX/Markdown ; sans modèle | ✅ **51 pages**, fidélité **1,000** | 50 pages découpées, provenance exacte, rejeu identique |
| **R0.2** | **[contrôleur de lecture](../theorie/glossaire/entrees/controleur-de-lecture.md)** : `survol`, `balayage`, `lecture`, `relecture`, `arrêt` ; budget en octets ; classique d'abord (TOC, titres, premières/dernières phrases, BM25/regex) | ✅ **1,000** à 30 % sur **5 types** | à 30 % du budget, **≥ 90 %** de la réponse de la lecture intégrale sur **3 types** |
| **R0.3** | **[banc de lecture rapide](../theorie/glossaire/entrees/banc-de-lecture-rapide.md)** : 30 documents, 5 types, 10 questions/spans gold, modes intégral/écrémage/balayage/sélectif, contrôles [closed-book](../theorie/glossaire/entrees/closed-book.md), régions aléatoires, sections mélangées | ✅ **249 questions** : extractif **1,000** à 30 % ; modèle **0,231** contre début **0,042**. **Durci** (84 paraphrases) : modèle **0,375**, lexical **0,269** | une courbe vitesse-compréhension par type ; le contrôle négatif **échoue** |
| **R0.6** | **[pipeline](../theorie/glossaire/entrees/pipeline.md) de lecture** : l'assemblage R0.1–R0.3 — budget, provenance, refus, rejeu ; extractif par défaut, modèle sur demande | ✅ **12/20** au pilote, **9/10** refusés, **7/8** au modèle, porte 7/7 ; **voie auto** : +0,109 sur les valeurs, −0,150 sur le mixte | — (livré) |
| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues** à **0,9687** ; **gold 360** : POS **0,765**, syntagmes exacts **0,190**/**tête 0,510**, attachement **1,0/0,966/0,932**, pragmatique **1,0/1,0/0,994/0,889** ; le neuronal réel est **qualifié** (tagger 7B POS **0,9440**, syntagmes **0,7606**, cascade **0,9415/0,7539/1,0**) ; **UDHR 418/438** ; **J3.2** Panini 5/21, Glottolog 21/21 ; **J7.1** famille 66,1 %, sœurs **0,619 vs 0,0445** ; **J12.1 §334** : H0 0,909139, la date ne survit pas à la surface ; **B2 atomes** négatif contrôlé | — (livré ; la prochaine mesure est la **signature V14 multilingue**) |
| **R0.5** | **routeur extractif / génératif** : choisir le lecteur selon la question (signal BM25), parce qu'aucun des deux ne gagne partout | ❌ **close (négatif)** : signal AUC **0,839** (331 questions, corpus gelé) ; z-score transfère **0,819 / 0,313**, sous le choix fixe (**0,871 / 0,373**) | non atteinte — condition nommée : calibration apprise par document, banc de plusieurs centaines de paraphrases |
| **R0.4** | **têtes de lecture** : `survol` (pertinence d'une région), `balayage` (requête → spans), `relecture` (confiance/contradiction), greffées sur les têtes précoces | ❌ **survol** : v1 0,601/0,836, v2 0,448/0,811, v3 0,575/0,745, **v4 (corpus gelé) 0,540/0,720** ; **balayage** : classique ✅ rappel@10 0,984/0,702 ; **relecture** : relire plus ne change rien (0/249), mais la **cascade à confiance calibrée = oracle** (0,894, publiée) | la tête bat le contrôle classique à budget égal : **non atteinte** pour le survol ; le balayage et le déclencheur sont livrés |

**Ordre arrêté** : **R0.1**, puis **R0.2**, puis **R0.3** (la courbe de R0.3 est la mesure jointe
de R0.2) ; **R0.4** seulement après la ligne de base. **Contrôles négatifs** : régions aléatoires
au même budget, sections mélangées, questions dont la réponse est dans le titre, **closed-book**.
**Ce qui pourrait le rendre faux** : spans gold dans les titres, contrôleur réglé sur le test,
modèle qui répond de mémoire, petit N, temps mesuré à chaud.

### R1 — la fenêtre native

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R1.1** | **contexte hiérarchique** : [span](../theorie/glossaire/entrees/span.md) → paragraphe → section → document, avec un **état de section** ; le modèle n'a pas besoin de voir toute la page | ⏳ | PPL à 1 000 octets dans un facteur **1,5** de celle à 129 ; aiguille **native** ≥ 15/18 à 4 000 octets |
| **R1.2** | **curriculum de contexte** : une recette qui ne refait pas les négatifs 130/136/160/256 ; piste : états de résumé, pas seulement des positions | ⏳ (R1.2-1024 : 2,6256 à 1 000 o, point isolé) | 1 000 octets **stable**, pas un point isolé |
| **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 graines BPE512 **+0,39 %** (bruit), BPE1024 **+4,09 %** ; anglais **+4,22 / +6,59 %** ; réouverture conditionnée à un modèle 50–100 M ou à un contexte égal |

**Ce qui bloque** : les 130–256 sont **tous négatifs** — mais N2.h3 en donne le mécanisme : la
**position apprise** verrouille jusqu'à 256 octets (la randomiser fait tomber la PPL de 256 de
**14,11** à **3,25**), et au-delà c'est l'**entraînement** qui verrouille, pas le masque (élargir
la fenêtre à l'inférence ne récupère rien : 6,13 → 6,37 à 512). R1.1 doit être tenté **avant**
R1.2, sur un jeu **décontaminé** (N2.h1).

### R2 — la mémoire

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R2.1** | **mémoire de travail / gist** : état de résumé par section, table d'entités et de faits, tampon en entrée | 🔬 **mesuré (04/12)** : le gist retrouve le fait en section 2 à **93,3 %** (citation **90,0 %**) avec **587** jetons, contre **13,3 %** (citation 10,0 %) pour le document entier (4 823 jetons) ; concurrents **adjacents** **100 %**, **absents** **94,4 %**, **séparés** **4,4 %** ; filtre d'entités classique **88,3 %** à **118 jetons** ; closed-book **0 %**, wrong-gist **0 %** ([fiche](../../reports/rapport-r21-gist.md)) ; **la taille n'achète pas la mémoire** (3B k=2 0,663 comme 0,5B 0,618) | le **gist appris** (pas extractif), la **table d'entités**, 32 sections |
| **R2.2** | **mémoire épisodique / relecture** : store de régions (offsets), KV avec éviction, déclencheur de relecture | ✅ relecture 30/30 puis 29/30 (122 j) ; oracle 96,7 % puis 93,3 % | la relecture récupère une information que le gist a perdue ; contrôle : sans le store, échec |

**Ce qui bloque** : le négatif de mémoire est établi — le réseau ne retient pas le signal à 8 pas.
R2.1 doit donc commencer par le **tampon en entrée** (qui lit déjà **+0,879**), pas par un
entraînement de mémoire.

### R3 — la restitution

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R3.1** | **SFT de lecture** : réponse, résumé, extraction, refus ; jeux tenus à l'écart | 🔬 jeux étape 1, baseline 6/24 ; SFT court 8/24 (contrôles 62–70/72) | **≥ 80 %** des instructions tenues à l'écart ; le contrôle 24/24 vus ne compte pas |
| **R3.2** | **citations et provenance** : chaque réponse cite la région et l'offset | ⏳ | exactitude de citation ; le contrôle sans citation est plus bas |

**Ce qui bloque** : N4.6 est **24/24 vus, 0/4 tenus** ; le décodeur sémantique est **sous le
plancher chrF** (12,7 / 5,3 contre 39,6). La restitution est le **chantier le plus dur** après le
contexte.

### R4 — les blocs structurels

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R4.1** | **tableaux** : parseur 2D, en-têtes, cellules, opérations classiques (filtre, jointure, agrégat) | ✅ **996 cellules**, **802** exactes, texte plat **0/3** | extraction exacte sur 100 cellules ; contrôle : texte plat |
| **R4.2** | **code** : [AST](../theorie/glossaire/entrees/ast.md), portée, flux de données, exécuteur/interpréteur bloc | ✅ **294 fichiers**, **24/24** extraits, texte seul **0/3** | réponse par exécution exacte ; contrôle : lecture du texte seul |
| **R4.3** | **maths** : LaTeX/MathML, définitions, preuve ; [CAS](../theorie/glossaire/entrees/cas.md) bloc | ✅ **32 formules**, **10/10** dérivées, surface **0/3** | évaluation symbolique exacte ; contrôle : surface |
| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 %**), **préservation 90–97 %** (4 familles, propre 96,7), **colonnes 89,4 → 0,5 %**, **tableaux 92,6 %** de cellules, **trois vrais scans** (7,10 % ; ordre des colonnes prouvé : 15,3 % contre 98,0 % inverse) ; OCR de masse : 1 232 traités, **285 textes**, 947 sans couche ([fiche](../../reports/rapport-ocr-campagne.md)) | 10 pages **scannées réelles** avec vérité humaine — **non atteinte** ; le fax 1 bit et l'exposant fusionné restent des limites nommées |

**Principe** : ces blocs sont **classiques d'abord**. Le bus les accepte comme les blocs
neuronaux ; un parseur de tableaux n'a pas besoin d'être appris.

### R5 — la lecture croisée et le multilingue

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R5.1** | **multi-documents** : index, retrieval, comparaison, provenance, contradictions | ⏳ après R3 | réponse comparative avec deux sources citées ; contrôle : une seule source |
| **R5.2** | **lecture en traduction** : décodeur au-dessus du plancher chrF, puis lecture multilingue | ⏳ après B10.3 | chrF > **39,6** ; la réponse ne dépend pas de la langue source |

### Ce que R ne fait pas

- **Ce n'est pas « lire à 1 000 mots/minute »** : le levier est l'**allocation**, pas le débit.
- **Ce n'est pas « ajouter des paramètres »** : la structure d'abord (le prior domine).
- **Ce n'est pas « la vision avant le texte »** : les parseurs classiques sont moins chers et
  mesurables ; R4.4 vient après R4.1–R4.3.
- **Ce n'est pas « un résumeur avant un lecteur »** : le décodeur est sous le plancher.

**Les fiches de fonctionnalité** : [`backlog/index.md`](../pilotage/backlog/index.md) — une fiche par
fonctionnalité R. **Les termes** : [glossaire, famille 12](../theorie/glossaire/12-la-lecture-le-document-et-ses-mesures.md).

## Voir aussi

- [La roadmap — index](../pilotage/roadmap.md) · [L'état courant](../pilotage/en-cours.md) · [La charte R](../pilotage/programme-r.md)
- [Le backlog R](../pilotage/backlog/index.md) · [Les décisions humaines du 17/12](../../reports/dossier-decisions-2026-12-17.md)
