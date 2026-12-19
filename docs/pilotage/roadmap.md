# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — le plan unique

> **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur),
> **I** (interactions) et les lignes **S** (structures), **L** (langue), **D** (données). L'ordre
> se décide par la **valeur** et les **dépendances**, jamais par une date. Ce document est
> l'**index** : les chiffres et le détail vivent dans les fiches `reports/` et les pages de
> programme ; l'**état courant** est [`en-cours.md`](en-cours.md). **Charger** une section ou une
> page de programme, jamais tout le plan.

> **Détail par programme** : [A — moteur](roadmap-a-moteur.md) · [B — intelligence](roadmap-b-intelligence.md) ·
> [N — natif](roadmap-n-natif.md) · [R — lecteur](roadmap-r-lecteur.md) · [I — interactions](programme-i.md).
> **Backlog** : [`backlog/index.md`](backlog/index.md) · [graphe](backlog/dependances.md) ·
> **carte** : [`chantiers-decision.svg`](../schemas/chantiers-decision.svg).
> **Histoire** : [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md) ·
> [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
> [`roadmap-chronique-2026-11-16.md`](../archive/roadmap-chronique-2026-11-16.md).

## Comment lire cette roadmap

- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infrastructure absente.
- **Le carpe diem** : un chantier est **fait** quand il est **mesuré**, **écrit** (fiche + docs) et
  **committé** ; tant qu'il ne l'est pas, il reste dans la liste.
- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est
  bloquée, on prend la suivante — la **file « jamais en attente »** est plus bas.
- **Un seul plan, cinq programmes** : A et B sont l'existant ; N est la ligne native ; R donne une
  cible mesurable aux deux autres ; I étend la neutralité de la RSN aux formats, actions et
  interactions. On **charge un** chantier, pas le document entier.

### Lire les identifiants (nouveau lecteur)

| ce que vous lisez | ce que ça veut dire |
|---|---|
| **A, B, N, R, I** | les cinq **programmes** : A le moteur, B l'intelligence, N le natif, R le lecteur, I les interactions |
| **S, L, D** | les trois **lignes rattachées** : S les structures, L le bloc langue, D les données |
| **A6.2, B13, R0.7, I0.1** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** |
| **J4** | l'**or de rôles** (semaine 2) : référence annotée des rôles, second annotateur 0,71 (F1), **41 désaccords** à arbitrer |
| **W2, T132** | des **tâches de session** ; une fiche dans le backlog ou le journal, pas un chantier |
| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, 3–6 Go de données ; critère = **banc v4** (5 prompts × 5 graines, top-40/T=0,5, 200 o, R1–R4 ; [critère v4](../../reports/palier1-critere-v4.md)), pas la PPL ([plan natif](natif-plan.md)) |
| **liste-h** | format d'un tenseur rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([spécification](../implantation/format-liste-h.md)) |
| **frontière (graphe)** | les **items disponibles** du [graphe de dépendances](backlog/dependances.md) ; à ne pas confondre avec la frontière d'un compromis (fidélité / contenu) |
| **porte** | un script qui vérifie une affirmation et sort en erreur. Sauf « 183/183 » ou « porte B13 » : les **tâches internes du moteur de pensée**, pas les **portes du dépôt** |
| **DSH** | l'**agent** (DeepSeek Harness) ; le **professeur** et **Copilot** sont les deux autres usages de DeepSeek |
| **PPL, bpb** | perplexité (qualité du modèle, plus bas est mieux) ; bits par octet (qualité d'un codec, plus bas est mieux) |

**Le chemin court** : ce tableau (5 min) → [`en-cours.md`](en-cours.md) § « Ce qui est en cours »
(3 min) → la fiche de [`backlog/index.md`](backlog/index.md) de la ligne qui vous intéresse (5 min).
Les résultats sont dans [`reports/README.md`](../../reports/README.md).

## En un coup d'œil

| chantier | ce qu'il couvre | état (18/12) | prochaine action |
|---|---|---|---|
| **[A — le moteur](roadmap-a-moteur.md)** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : ring 5 nœuds 7/7 en simulation, PHY 40G émet mais **carrier 0**, NIC ne verrouille pas, **3/4 JTAG** (`1-3.2` HS), DAC/CDR manquants ; **A6.2** : flux 16,6 Mo = 3,12 %, experts 1,097 Go/jeton en RAM, HC 838,86 Mo/passe, routage appris **÷2 vs top-2 / ÷8 vs dense**, PPL 32,30 vs 35,99 ; **quant int8** ÷8 top-2 / ÷32 dense (PPL 32,0441), **int4 groupé G=32** ÷12,8 top-2 / ÷51,2 dense (PPL 32,4768 ≤ 32,6182) : **porte ÷10 vs top-2 atteinte sur le corpus de référence** (marge 0,43 %, **graine réelle 3/3**), **robustesse négative hors corpus** (FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 %), **30B non relancé** | **A6.2** : ÷10 et 30B (décision) ; **A5.4** : `ring_phy` + DAC/CDR ; **A3.4** bloqué ; **A8.3e** : décider le défaut ou garder opt-in |
| **[B — l'intelligence](roadmap-b-intelligence.md)** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5 bloquée** (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; décodeur sous le plancher chrF, **B10.3 bloqué** par l'encodeur ; **B13** : 183/183 portes internes, gold neuronal POS 0,9415, gold réel 432 0,9065/0,4598/0,5633/0,9954, T132/T133 2/5 | **B13** : le **gold de pensée** (T15) ; **T132/T133** ; **B10.3** bloqué ; **J4** (41 désaccords) |
| **[N — le natif](roadmap-n-natif.md)** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | N6.1/N6.2/N6.3/N6.6f mesurés (preuve Python+Rust **42/42**, `porte-rsn` 12 cas, cargo 174) ; **N2** : fenêtre 1 024 2,4759/2,4373 ; contexte 129 o **2,6998** ; porte propre **sous 2,5** (2,6835, manque 0,1835) ; palier 1 v4 **non validé** ; **N4.9** 9/20, **N4.10** 0/20 ; **N4.11** **73/80 exact (91,25 %)** sur mots tenus (8 règles), **N4.12 robuste** (34 M 66/80, 1 200 pas 70/80), **N4.13–15** 78/80, 5 seeds 75/80 ± 2,55, **N4.16 76/80, N4.17 72,20 ± 6,98 et N4.18 72/80 (négatifs)** ; zéro-shot 0/98 ; **N1 neural** 40k 3 graines **14,33 ± 1,53 (13–16/61)**, littérature 43,67 ; 48k 3 graines 12,67 ± 2,08, littérature 45,00 (positif pré-enregistré, seuil global non atteint) ; **N1 rôles** négatif (8/61 vs 9/61) ; N6.7 OCR FR 0,477, **N6.7 clos** (brut 75/76, pont 0,4753, refus PDF vectoriel) ; **N5 est gelé** | **N1 neural** : corpus + objectif contrastif ; **N2** : reste 0,1835 ; **N6.6f** v14 pièces 1–4 (sous lexique, non intégré) ; **N4** : R31 ou autre corpus |
| **[R — le lecteur](roadmap-r-lecteur.md)** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1 (**51 pages** découpées)–R0.3, R0.6, R0.7 (398 langues 0,9687) ; **R0.4/R0.5 clos négatifs** ; **R1.2-1024** 2,6256 ; **R4.1–R4.3** mesurés, **R4.4** simulé (réel ouvert) ; **paquets décisions 17/12** : J4 41/46 désaccords, Panini 26 signatures/21 langues, R4.4 30 pages/10 prêtes | **J4** : arbitrer 41 désaccords ; **Panini** : 26 signatures B1 0/26, 21 signatures langue 0/21 ; **R4.4** : 10 pages à transcrire ; R2/R3 attendent N5/N4 |
| **[I — les interactions](programme-i.md)** | formats, actions, interaction, socle neutre (Panini-FS), interfaces console/API/UI, interlingua | ✅ **I01–I13 mesurés/clos** ; **I13 Interlingua** : 6 chantiers, vagues 1–10, **713 tests**, `porte-interlingua` **128 tests**, gold de référence non humain 1 014 items ; limites : gold humain T15/B13, ACME/HSM, décodeur hybride non full neural, tête DRVM hors Rust | clôturé ; veille via le backlog et les décisions humaines |
| **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types, 56 tests ; 19/19 verdicts `/paragraphes` ; migration `/` faite (324/369 à profondeur) ; rétro-traduction 9/9 | les **référents** ; l'alignement de la rétro-traduction |
| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; contrat écrit ; quatre modes 0,9309/0,8226/0,8784, fusion 0,9954 ; UDHR 418/438 ; Panini 5/21, Glottolog 21/21 ; J7.1 famille 66,1 %, sœurs 0,619 vs 0,0445 ; pragmatique et r353 faits (04/11) | la **signature V14 des 21 langues** |
| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; 10 corpus texte intégral (20,53 M art., 81,2 Go, 8 Ko 0) ; PDF 1 927 doc./322 Mo ; documents 3 384 doc. (8 Ko 2,07 %) ; OCR (20 livres, CEGEP 91 scans/60 doc.) ; genres ; **3/3 traductions DE intégrées** dans Panini (`metamorphosis`, `pride_prejudice`, `frankenstein` ; Panini non committé) | **Dracula FR bloquée** (aucune source libre) ; **valider/commiter le diff Panini** ; Les Misérables et Vingt mille lieues |

**La vue d'ensemble (datée 02/11)** est dans [`chantiers.md`](chantiers.md) ;
[`chantiers-vision.svg`](../schemas/chantiers-vision.svg) ; [`plan-travail.md`](plan-travail.md).

## L'ordre du jour (18/12)

L'ordre est **la valeur / le coût**, pas la date. L'**état courant** est dans
[`en-cours.md`](en-cours.md) ; la file « jamais en attente » est plus bas.

1. **A — A6.2 et A5.4** : A6.2 a mesuré le flux, le HC et le routage appris **÷2** (÷8 vs dense) ;
   la quantification **int8** donne **÷8 vs top-2 / ÷32 vs dense**, et **int4 groupé G=32** donne
   **÷12,8 vs top-2 / ÷51,2 vs dense** (PPL 32,4768 ≤ 32,6182) : **porte ÷10 vs top-2 atteinte
   sur le corpus de référence** (marge 0,43 %, IC95 inclut 0 ; **graine réelle 3/3** en init aléatoire) ;
   **robustesse négative hors corpus** : FR +1,64 %, wikitext2 +1,58 %, corpus_en +1,75 % ; restent
   calibration/QAT, latence et la décision sur le **run 30B**. A5.4 : NIC 2 × 40G
   installée, câblage B, PHY 40G émet, mais **carrier 0**, 3/4 JTAG, refclk/calibration sans
   verrou → prochaine : `ring_phy` sur 2 cartes + DAC/CDR. A3.4 bloqué (Colab).
2. **N — le natif** : N1/N2/N3 fonctionnels (22/22, porte 99) ; N1 neural naturel 10× sous le
   seuil (13/61, F1 0,474), **rôles négatif** (8/61) ; N2 porte propre 2,6835 (reste 0,1835),
   palier 1 v4 non validé (34 M RoPE refusé R2) ; **N4.11 73/80 exact (91,25 %)** sur mots tenus,
   **N4.12 robuste** (34 M 66/80, 1 200 pas 70/80), zéro-shot règle 0/98 ; N6.6f preuve
   Python+Rust 42/42, v14 pièces 1–4 ; N6.7 OCR FR 0,477 et **clos** (brut 75/76, pont 0,4753) ; N5 gelé jusqu'au verdict de R11.
3. **B — B13** : le **gold de pensée** (à définir, T15) ; **T132/T133** (2/5) ; **B10.3 bloqué**
   par l'encodeur ; **J4** (l'or de rôles).
4. **R — J4 et R4.4** : arbitrer les **41 désaccords** de J4 ; **Panini** (26 signatures) ;
   R4.4 : **10 pages scannées** à transcrire (vérité humaine) ; R2/R3 attendent N5/N4.
5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; **L** : la signature
   V14 des 21 langues ; **D** : valider le diff Panini, Dracula FR bloquée, Les Misérables et
   Vingt mille lieues.
6. **Bloqués, nommés** : A3.4 (Colab), A5.4 (PHY 40G / rig+ring), B1.5 (corpus), **B10.3**
   (encodeur), **R4.4** (vérité humaine des scans) ; **N5 gelé** jusqu'au verdict de R11.

## Le Gantt indicatif

Le Gantt indicatif (25/11, durées en jours, aucune échéance) a été déplacé dans
[`docs/archive/roadmap-gantt-2026-11-25.md`](../archive/roadmap-gantt-2026-11-25.md) pour alléger
le plan courant.

## La file « jamais en attente »

Quand une ligne est bloquée (corpus, compte, matériel), on prend la suivante — et le travail ne
s'arrête pas :

- **non bloqué, à faire** : **A6.2** (÷10, 30B) ; **N** (N1 neural, palier 1, porte propre) ;
  **N4** (consigne courte) ; **A8.3** (défaut ou opt-in) ; **S** (référents, rétro-traduction) ;
  **L** (signature V14 21 langues) ; **I13** limites nommées ;
- **gelé** : **N5** (50–100 M) — après le verdict de R11 sur le schéma ;
- **bloqué, nommé** : B1.5 (corpus d'articles), A3.4 (compte Colab), A5.4 (rig/ring), B10.3
  (encodeur), R4.4 (vérité humaine des scans) ;
- **clos** : B2.6 (plan multi-tâches), B3 (plan résiste), B4 (opérateurs), B5/B6 (jeux),
  B7/B8 (langues et maîtres), C3.2 (familles), N0.3b (parité DRVM ↔ GGUF), B12.10 (négatif),
  I01–I13 (programme I et Interlingua).

## Ce qui est bloqué, et par quoi

| ligne | bloqué par | ce qu'il faudrait |
|---|---|---|
| B1.5 prose scientifique | aucun corpus parallèle humain d'articles FR/EN | un corpus (revue, actes, manuel) traduit par des humains |
| A3.4 Colab | le compte et le runtime Colab | un compte (recette dans `docs/archive/colab-reparti.md`) |
| A5.4 FPGA | ring matériel : **carrier 0**, NIC ne verrouille pas (modules sans CDR), **3/4 JTAG** (`1-3.2` HS), DAC/CDR | `ring_phy` (refclk 644,53125 MHz, 4 × 10,3125 Gbps) sur 2 cartes + DAC, puis ring et bus matériel ; NIC 2 × 40G x8 Gen3 installée (10/12), PHY 40G émet, horloge 125 MHz et refclk 644 MHz vivants, forwarding 9/9 et chaîne 4/4 en simulation ([fiches](../../reports/rapport-usb-4-liens.md) · [`40G`](../../reports/rapport-synthese-40g.md) · [`phy`](../../reports/rapport-ring-40g-phy.md)) |
| B10.3 raisonnement sur `z` | décodeur sous le plancher chrF (12,7 / 5,3 contre 39,6) ; encodeur sans `z` porteur | une attention croisée, 20–30 articles, 3 graines |
| R4.4 les scans | pas de **vérité humaine** sur les scans réels | 10 pages **scannées** avec vérité humaine ; le fax 1 bit reste une limite d'information |

## Les questions ouvertes

- **R0** : un contrôleur **classique** + un modèle externe atteint-il **90 %** de la compréhension
  à **30 %** du coût sur trois types de documents ?
- **R1** : quel schéma lit **1 000 octets** sans refaire les négatifs 130–256 ? **R1.1** (état de
  section) puis **R1.2** (curriculum) tranchent ; la hiérarchie portée par N2 est écartée deux fois.
- **R2** : un **gist** explicite bat-il le **closed-book** ? Oui en extractif (93,3 % contre 0 %,
  04/12) ; reste le **gist appris**, la table d'entités et 32 sections.
- **N2** : le student peut-il descendre sous **2,5** ? → oui par la fenêtre (2,4759 / 2,4373 au
  grand corpus, 1 024, 30 k pas) ; la porte **propre** reste à **2,6835** (142 M q28, manque
  0,1835) ; le palier 1 v4 est non validé.
- **B10.3** : un décodeur à attention croisée dépasse-t-il le plancher **39,6** de chrF ?

## Le détail et l'histoire

- **Pages de programme** : [A — moteur](roadmap-a-moteur.md) · [B — intelligence](roadmap-b-intelligence.md) ·
  [N — natif](roadmap-n-natif.md) · [R — lecteur](roadmap-r-lecteur.md) · [I — interactions](programme-i.md).
- **Détail historique** : [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md)
  · [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
  [`roadmap-gantt-2026-11-25.md`](../archive/roadmap-gantt-2026-11-25.md).
- **Les fiches** : [`reports/README.md`](../../reports/README.md) et [`reports/INDEX.md`](../../reports/INDEX.md).
- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — **50 fiches**,
  **68 arêtes dures**, 3 plafonds, **frontière 3** (`A6.2`, `N2`, `N4`).
- **Le récit daté** : [`journal/`](../../journal/README.md) ; décisions de la roadmap :
  [`journal/2026-10-27/decisions-roadmap.md`](../../journal/2026-10-27/decisions-roadmap.md).
- **Le concept du lecteur** : [`lecture-rapide.md`](../theorie/lecture-rapide.md) ; **théorie des
  deux entropies** : [`deux-entropies.md`](../theorie/deux-entropies.md) (détail des conséquences
  par programme au § 7).
- **Le backlog** : [`backlog/index.md`](backlog/index.md).
