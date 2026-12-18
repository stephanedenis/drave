# La roadmap de [Drave](../theorie/glossaire/entrees/drave.md) — un seul plan, cinq programmes et trois lignes

> **Un seul document de plan.** Le **moteur** (A), l'**intelligence** (B), le **natif** (N), le **lecteur** (R), les
> **interactions** (I) — et les lignes **S** (structures), **L** (bloc langue), **D** (données).
> L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Les chiffres, les séries et les
> contrôles vivent dans [`reports/`](../../reports/) ; ici : l'[état](../theorie/glossaire/entrees/etat.md), la prochaine action, et ce qui bloque.
>
> **Détail et histoire** : l'ancien plan [A/B](../theorie/glossaire/entrees/a-b.md) est archivé dans
> [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md), le détail N dans
> [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md). Les **fiches de fonctionnalité** sont
> dans [`backlog/index.md`](backlog/index.md) ; le **graphe des dépendances** est dans
> [`backlog/dependances.md`](backlog/dependances.md). La **page vivante** est [`en-cours.md`](en-cours.md).

## Comment lire cette roadmap

- **Les états** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une infra absente.
- **Le carpe diem** : un chantier est **[fait](../theorie/glossaire/entrees/fait-mesure-projete-deduit.md)** quand il est **mesuré**, **écrit** (fiche + docs) et
  **committé** ; tant qu'il ne l'est pas, il reste dans la liste.
- **DSH ne reste jamais en attente** : chaque ligne a une **prochaine action** ; si elle est bloquée, on prend la
  suivante. La file d'attente n'existe pas : il y a toujours un chantier non bloqué à faire avancer.
- **Un seul plan, cinq programmes** : les **deux programmes de la vision** (moteur, intelligence) se découpent en
  **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur) et **I** (interactions : formats, actions,
  socle sémantique). A et B sont l'existant ; N est la ligne native ; R donne une cible mesurable aux deux autres ;
  I étend la neutralité de la RSN aux formats, actions et interactions. On [charge](../theorie/glossaire/entrees/charge-flux-chargeflux.md) **un**
  chantier, pas le document entier.

### Lire les identifiants (nouveau lecteur)

| ce que vous lisez | ce que ça veut dire |
|---|---|
| **A, B, N, R, I** | les cinq **programmes** : A le moteur, B l'intelligence, N le natif, R le lecteur, I les interactions (formats, actions, socle sémantique) |
| **S, L, D** | les trois **lignes rattachées** : S les structures, L le bloc langue, D les données |
| **A6.2, B13, R0.7, I0.1** | `x.y` = sous-item y du chantier x : A6.2 = le sous-item 2 de A6 ; B13 = le **moteur de pensée** (la **chaîne sémantique** M1→M8 en est un sous-projet) ; R0.7 = l'item 7 de la phase R0 ; I0.1 = l'item 1 de la phase I0 |
| **J4** | l'**or de rôles** (semaine 2) : la référence annotée des rôles, second annotateur **0,71 (F1)**, **arbitrage des désaccords** à faire ; les identifiants `J…` sont des **tâches de session**, propres à une semaine |
| **W2, T132** | des **tâches de session** (tagger, pensée) ; une fiche dans le backlog ou le journal, pas un chantier |
| **palier 1** | le premier barreau d'échelle du natif : un modèle de **100–150 M**, **3–6 Go** de données ; le critère est le **banc** (« 50 octets cohérents sur 3 prompts », répétition ≤ 3), pas la PPL ([le plan natif](natif-plan.md)) |
| **liste-h** | le format d'un **tenseur** rangé en listes d'adresses (hubs + queue Huffman) et valeurs quantifiées ([la spécification](../implantation/format-liste-h.md)) |
| **frontière (graphe)** | les **items disponibles** du [graphe de dépendances](backlog/dependances.md) (la première ligne non close) ; à ne pas confondre avec la frontière d'un compromis (fidélité / contenu) |
| **porte** | un script qui vérifie une affirmation et sort en erreur. Sauf « 183/183 » ou « porte B13 » : les **tâches internes du moteur de pensée**, pas les **portes du dépôt** |
| **DSH** | l'**agent** (DeepSeek Harness) ; le **professeur** et **Copilot** sont les deux autres usages de DeepSeek |
| **PPL, bpb** | perplexité (qualité du modèle, plus bas est mieux) ; bits par octet (qualité d'un codec, plus bas est mieux) |

**Le chemin court** : ce tableau (5 min) → [`en-cours.md`](en-cours.md) § « Ce qui est en cours » (3 min) →
la fiche de [`backlog/index.md`](backlog/index.md) de la ligne qui vous intéresse (5 min). Les résultats sont
dans [`reports/README.md`](../../reports/README.md).

## En un coup d'œil

| chantier | ce qu'il couvre | état | prochaine action |
|---|---|---|---|
| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL, mauvaise destination, anneau bouclé, lien coupé, consommation n1), optique **OK** (4/4 voies reçues par la NIC, ch1 -4,7 dBm) mais **la NIC ne verrouille pas** (modules sans CDR) ; **ring 2 ports impossible** (canaux QSFP0/QSFP1 dans le même triplet, refclk QSFP0 non HSSI) ; **A2.6 clos** ; **A6.2** : le **flux mesuré** (16,6 Mo = 3,12 % du fichier, 5 400 o/bloc/jeton, trace sans effet), le joint experts 30B **1,097 Go/jeton** (11,4× le fichier) **en RAM** — le disque ne voit que le chargement ([A6.2](../../reports/rapport-flux-a6.2.md)) ; le **chronomètre par couche** (23/24 à ±2 %, MLP **84,6 %** ; MoE : **le cache d'abord**, puis le routage à 32 jetons, r 0,84), le **compteur d'octets** (1,097 Go/jeton, 0,773 au lot 4) la **coupe** (12+12 à +0,4 %), la **trace v3** (2,12 % pour +0,12 %) et le **lot 32** (×1,64 de temps, ÷4,4 de flux, −0,03 % de PPL) ([chrono](../../reports/rapport-chrono-couches.md) · [experts](../../reports/rapport-compteur-experts.md) · [coupe](../../reports/rapport-frontiere-coupe.md) · [trace](../../reports/rapport-trace-v3.md) · [placement](../../reports/rapport-placement-lot.md)) ; **coalescence, map-fold, impulsions** mesurés ([fiche](../../reports/rapport-consolidation-efferente.md)) ; **SpikeGPT-216M** (PPL 201), **Nord** 1,088B (458), **lot GPU** tête 2–3× la série et 14× le CPU ([fiche](../../reports/rapport-gpu-lot.md)) ; **`dp4a` vivant** (`.s32.s32`, ×1,2–1,3, exact) après un faux négatif de mesure ([fiche](../../reports/rapport-dp4a-sm75.md)) ; **listes** : le signe suit le **pas** (bascule ~5,5e-4), le format vit par le **bus** (÷2,67) et le **code d'adresses** (−38 %) ([fiche](../../reports/rapport-campagne-w2048.md)) ; **session Listes close le 13/12** (`1fb7c4cb`, portes `codec-listes` et `drvm-listes` vertes) | **A6.2** : chronomètre par couche **fait**, **compteur d'octets des experts fait** (1,097 Go/jeton mesuré, 0,773 au lot 4) ; **frontières pesées** (12+12 = 24 à +0,4 %, 3 584 o/jeton) , **trace v3** (2,12 %, +0,12 %) et **lot 32** (×1,64, ÷4,4, −0,03 %) ; HC compté le 17/12 : 1 638 400 val/jeton (6,55 Mo f32), 838,86 Mo/passe de 128, borne haute 3,36 Go ([rapport](../../reports/rapport-a6.2-hc.md)) ; **18/12 routage appris avec flux** : top-1 0,993, k=1 ÷2 vs top-2 / ÷8 vs dense, PPL 32,30 vs 35,99, ÷10 non atteinte, 30B non relancé ([rapport](../../reports/rapport-a6.2-routage-appris.md)) ; **A5.4** : M0/M1 puis rig+ring ; le **chemin de données** de la tête (ni mémoire ni calcul) ; le lot ≥ 2 **chiffré** (×1,64, ÷4,4, −0,03 %) |
| **B — l'intelligence** | langue, pensée, jeux, maîtres, [banc externe](../theorie/glossaire/entrees/banc-externe.md), sémantique, modules | ✅ B1–B12 ; **B1.5** bloquée (corpus) ; **B12.10, B10.2bis, B11.10 closes** ; le **décodeur** est levé (32,5 ; JW 26,7) mais le `z` ne porte que 1,5–2,6 points ; **B13** : **183/183 portes** (T0–T178 ; T132/T133 2/5), gold neuronal POS **0,9415**, cascade **0,6130/0,7574/1,0**, gold réel 432 **0,9065/0,4598/0,5633/0,9954** ([en-cours](en-cours.md)) | **B13** : le **gold de pensée** (à définir, T15) ; **T132/T133** ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or de rôles : 41 désaccords, dossier 17/12) |
| **N — le natif** | DRVM, `drave-n0`, distillation, usage, échelle, **les trois mondes (N6)** | **N6.1** corps deux identités (sac 8/8, ordre 8/8, inconnu WER ρ 1,0) ; **N2** fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5), porte propre **2,6835** re-pinnée 142 M RoPE (test 2,7368, manque **0,1835**), N2.ac 3,49/6,03/8,34 ; **palier 1 v4** : **aucun candidat ne passe A** (q28 R1/R3, 142m R2/R3), B échoue → non validé ; **N4** : 35/40, **N4.9 inédites 9/20 exact** (10/20 préf ; 0/10 crochets + 9/10 trois_fois ; tenues 15/20), **N4.10** tenues 0/20, analogie casse 0/20 ; **N6.6f preuve** Python+Rust **42/42**, 36/36 altérées, 6/6 refus, 3/3 DUDH, `porte-rsn` **12 cas**, cargo **174** ; **3 niveaux** 22/22 porte 99 ; N1 réel 28/64, surface neutre fuite 0/171 ; **N1 neural** gabarits 100 %/99,28 %, **naturel 10× 13/61 (21,31 %) F1 0,474** ; 32k 11/61 F1 0,505, littérature 32/300 10,67 %, externe 33/500 6,6 %, norm 16k 9/61/F1 0,425 (sous brut), gabarits 96–99 % (critère non atteint), repli 8/8, décodage négatif ; **N6.7 OCR FR** 186 docs/76 uniques 0,477 p 0,0001 ; **N2 plongement** sonde ridge .74 texte→RSN / .57 question→fait ; **N5 est gelé** | **N1 neural naturel** : corpus plus grand, objectif contrastif/décodage rôles (seuil 50 %/0,5 non atteint) ; **N2** reste 0,1835 ; **palier 1 v4** non validé ; **N6.6f** v14 audit non intégré ; **N6.7** texte brut OCR ; **N4.10** 0/20 ; N1 classique reste défaut |
| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024** (2,6256 à 1 000 o) ; **R4.1–R4.4** (4/5 familles ≥ 90 %) ; **R0.7** : 398 langues, 0,9687 ; **W2** tagger 402 **0,9643**, H50 **0,8607** ; **W5** restitution v3 : gold S 144/144, rôles 18/18 ([fiche](../../reports/rapport-restitution-v3.md)) ; **T1–T6** produit exploitable ([bilan](../../reports/rapport-bilan-exploitable.md)) ; **paquets décisions 17/12** : J4 41/46 désaccords (CSV), Panini 26 signatures/21 langues inventoriées, R4.4 30 pages/10 prêtes ([dossier](../../reports/dossier-decisions-2026-12-17.md)) | **J4 — l'or de rôles** (41 désaccords à arbitrer, F1 0,71) ; **Panini** (26 signatures B1 0/26, 21 signatures langue 0/21) ; **R4.4** : 10 pages à transcrire (vérité humaine), R2/R3 attendent N5/N4 |
| **I — les interactions** | formats, actions, interaction, socle neutre (Panini-FS), interfaces console/API/UI | ✅ **I01–I12 mesurés/clos (17/12)** : formats 144/144 miroir, 24/24 invariance, sonde 0,1667 ([I01](../../reports/rapport-i01-formats.md)) ; 12 actions, parité 12/12, 8/8 refus ([I02](../../reports/rapport-i02-actions.md)) ; 36 demandes, 12 confirmations, invariance 12/12, clarification/annulation/rejeu ([I03](../../reports/rapport-i03-interaction.md)) ; 10/10 exécutions, effets 10/10, annulations 4/4 ([I04](../../reports/rapport-i04-executeur.md)) ; 9 modules, routage 9/9, substitution 18/18 ([I05](../../reports/rapport-i05-modules.md)) ; socle 10/10, 2 candidats, refus 7/7 ([I06](../../reports/rapport-i06-socle.md)) ; **A14** persistance durcie (flock/fsync/0600, 2 processus 32 ids) ; invariance 12/12, sonde format 0,1667, classe 1,0, actions 36/36 ([I07](../../reports/rapport-i07-corpus-interactions.md)) ; promotion patchs 4→1, 6/6 fidèle, 8/8 refus ([I08](../../reports/rapport-i08-promotion.md)) ; ports et A/B négatif, φ 12/12 ([I09 clos — drave-n0 négatif](../../reports/rapport-i09-drave-n0.md)) ; **A18** 3 modèles DRVM négatifs ; parité 12/12, refus 4/4, sécurité 15/15 ([I10](../../reports/rapport-i10-interfaces.md)) ; **A19** p50 0,005–0,490 ms / HTTP 1,15/1,39 ms ; A15 validation, A16 UI, A23 intégration ; morpion 12/12, maths 6/6, traduction honnête, parité 3/3 ([I11](../../reports/rapport-i11-cas-usage.md)) ; charte [programme I](programme-i.md) | clôturé 17/12 : I09 négatif écrit (`drave-n0` MLP numpy ; `torch` absent pour tête DRVM) ; I12 adaptateurs livrés (FUSE, OntoWave-vue, comptes, mTLS/CRL, file, verrou, fichiers) |
| **S — les structures** | coloration, rôles, validation, banque | ✅ **v7** : 61/61 types, 56 tests ; **19/19 verdicts `/paragraphes`** (11 acceptés, 8 exclus) ; **migration `/` faite** (324/369 à profondeur) ; **rétro-traduction** 9/9 | les **référents** ; l'alignement de la rétro-traduction |
| **L — le bloc langue** | surface, heuristique CPU + neuronal, contrat, cascade, pragmatique | 🔬 **R0.7** : 9 niveaux, **398 langues à 0,9687**, script 1,0 ; **contrat écrit** ; quatre modes **0,9309/0,8226/0,8784**, fusion réparée **0,9954** ; **UDHR 418/438** ; **J3.2** Panini 5/21 langues, Glottolog 21/21 ; **J7.1** famille 66,1 %, sœurs 0,619 vs 0,0445 ([fiche](../../reports/rapport-retrieval-familles.md)) ; pragmatique neuronale et r353 **faits** (04/11) | la **signature V14 des 21 langues** |
| **D — les données** | inventaire, corpus 10 langues, texte intégral, PDF/[OCR](../theorie/glossaire/entrees/ocr.md), documents, genres | ✅ inventaire ; **10 corpus texte intégral** (20,53 M art., 81,2 Go, **8 Ko 0**) ; **PDF** (1 927 doc., 322 Mo) ; **documents** (3 384 doc., 8 Ko 2,07 %) ; **OCR** (20 livres, 8 Ko 0 ; [CEGEP](../theorie/glossaire/entrees/cegep.md) 91 scans, 60 doc.) ; **genres** ; **3/3 traductions DE intégrées** dans Panini (`metamorphosis`, `pride_prejudice`, `frankenstein` ; sauvegardes Qtrinet, métadonnées et sha256 vérifiés ; Panini non committé) ([fiche](../../reports/rapport-integration-traductions-de.md)) ; budgets docs réduits (6 fichiers) | **Dracula FR bloquée** (aucune source libre) ; **valider/commiter le diff Panini** (propriétaire) ; Les Misérables et Vingt mille lieues ; T0 `en-cours` à réduire |

**Chronique 14–16/11.** Les résultats datés (J1.1–J14.2, T4–T6, U1–U3, V1–V3) sont dans
[la chronique archivée](../archive/roadmap-chronique-2026-11-16.md) ; le récit du jour est dans
[le journal](../../journal/). Ici : l'**état** et la **prochaine action**.

**La vue d'ensemble (datée 02/11)** est dans [`chantiers.md`](chantiers.md) ; carte,
[`chantiers-vision.svg`](../schemas/chantiers-vision.svg) ; plan,
[`plan-travail.md`](plan-travail.md).

## L'ordre du jour (25/11)

L'ordre est **la valeur / le coût**, pas la date. L'**état courant** est dans [`en-cours.md`](en-cours.md) ;
la file « jamais en attente » est plus bas.

- **I — les interactions (17/12)** : **I01–I13 sont mesurés** — I13 **mesurée 17/12** (6 chantiers, 701 tests, porte 124, limites humaines/ACME/HSM nommées) ; I09 **clos 17/12** par le
  négatif (`drave-n0` MLP numpy entraîné, N1/N2 égalité, N3 0,17 vs minimax 1,0 ; `torch` absent
  pour une tête DRVM ; N5 gelé) ; I12 **clos 17/12** (FUSE noyau, OntoWave-vue, comptes, mTLS/CRL,
  file durable, verrou sessions, adaptateurs fichiers). Charte : [`programme-i.md`](programme-i.md).

1. **A — A6.2 : clos pour le matériel actuel** — le flux (**16,6 Mo**), le **chronomètre par couche**, le **compteur d'octets** (**1,097 Go/jeton**), les **frontières** (**3 584 o/jeton**) et la **trace v3** (**2,12 %**, +0,12 % de PPL) sont mesurés ; le **HC** est compté le 17/12 sur le V4.1 local (**1 638 400 val/jeton**, **838,86 Mo/passe de 128**, borne haute 3,36 Go ; [rapport](../../reports/rapport-a6.2-hc.md)) ; **routage appris** mesuré le 18/12 (état+position top-1 0,993 ; k=1 ÷2 vs top-2, ÷8 vs dense ; PPL 32,30 vs 35,99 ; porte ÷10 non atteinte ; 30B non relancé ; [rapport](../../reports/rapport-a6.2-routage-appris.md)) ; **A5.4** :
   M0/M1 faits, **NIC installée (10/12, x8, 2 × 40G)** ; **G3 (PHY 40G)** puis le ring. **Listes** : clos — le pas décide, le format vit par le bus.
2. **N — le modèle natif à 3 niveaux** : **N1 surface / N2 RSN / N3 pensée fonctionnels** (22/22, porte 99 ; N1 réel miroir 28/64, neutre 61/64) ; **critère v3** q28 **PASSE 2/3** ; porte propre **2,6835** (reste 0,1835) ; **N4.9** arrêt **35/40 exact** ; **N6.6f numpy+Rust** (16/16, 11 cas).
3. **B — B13** : le **gold de pensée** (à définir, T15) ; **T132/T133** (2/5 nommés) ; **B10.3 bloqué** par l'encodeur ; **J4** (l'or de rôles).
4. **R — J4** : l'**or de rôles** (second annotateur 0,71, adjudication) ; **Panini** si les 26 signatures arrivent ;
   R2/R3 attendent N5/N4.
5. **S / L / D** : les **référents** et l'alignement de la rétro-traduction ; **L** : la **signature V14 des 21 langues** (pragmatique et r353 faits le 04/11) ; **D** : intégrer les **3 candidats DE**, **Dracula FR bloquée**.
6. **Bloqués, nommés** : A3.4 (Colab), A5.4 (PHY 40G), B1.5 (corpus), **B10.3** (encodeur),
   **R4.4** (vérité humaine des scans) ; **N5 gelé** jusqu'au verdict de R11.

## Le Gantt indicatif

> **Échelle.** Un Gantt se lit en **jours**, pas en heures : c'est un affichage **indicatif** du plan, pas une
> échéance. L'état courant, à l'heure, est dans [`en-cours.md`](en-cours.md) ; la source est **dans cette page**
> et docwatch la rend en SVG (hors docwatch, on voit le code).

```plantuml
@startgantt
scale 2
Title Les chantiers — ordre de dépendance (durées indicatives, aucune échéance)
Project starts 2026-10-29
[A1–A8] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.0/A8.3a] lasts 1 day and is 100% complete and is colored in #2e7d32
[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32
[A2.6] lasts 2 days and is 100% complete and is colored in #2e7d32
[A3.4/A5.4] lasts 1 day and is colored in #b03a2e
[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00
[B1–B12] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.2bis] lasts 1 day and is 100% complete and is colored in #2e7d32
[B10.3] lasts 2 days and is 15% complete and is colored in #b03a2e
[B11.10] lasts 1 day and is 100% complete and is colored in #2e7d32
[B12.10] lasts 1 day and is colored in #6a1b9a
[R0.1–R0.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R4.1–R4.3] lasts 1 day and is 100% complete and is colored in #2e7d32
[R0.4] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R0.5] lasts 2 days and is 100% complete and is colored in #6a1b9a
[R4.4] lasts 1 day and is 60% complete and is colored in #b26a00
[N0/N1] lasts 1 day and is 100% complete and is colored in #2e7d32
[N2] lasts 4 days and is 80% complete and is colored in #b26a00
[N4] lasts 2 days and is 50% complete and is colored in #b26a00
[N5] lasts 1 day and is colored in #9e9e9e
[A8.0/A8.3a] starts at [A1–A8]'s end
[A8.3b/c] starts at [A8.0/A8.3a]'s end
[A2.6] starts at [A8.3b/c]'s end
[A3.4/A5.4] starts at [A2.6]'s end
[A6.2] starts at [A2.6]'s end
[B10.2bis] starts at [B1–B12]'s end
[B10.3] starts at [B10.2bis]'s end
[B11.10] starts at [B1–B12]'s end
[B12.10] starts at [B11.10]'s end
[R4.1–R4.3] starts at [R0.1–R0.3]'s end
[R0.4] starts at [R0.1–R0.3]'s end
[R0.5] starts at [R0.1–R0.3]'s end
[R4.4] starts at [R4.1–R4.3]'s end
[N2] starts at [N0/N1]'s end
[N5] starts at [N4]'s end
@endgantt
```

*Lecture (état au 25/11) : vert = mesuré/close, orange = en cours/partiel, rouge = bloqué, violet = négatif, gris = gelé.
Les durées sont des ordres de grandeur ; les dépendances réelles sont dans le [graphe du backlog](backlog/dependances.md).*

---

## Programme A — Le moteur (la drave, les flux)

Le moteur est **mature** : les six axes de la vision ont leurs mesures. Les lignes restantes sont des **lignes
ouvertes**, des **bloqués nommés** ou des **opt-in** à passer par défaut. Le détail chiffré et les fiches sont dans l'archive A/B.

| # | chantier | état | prochaine action |
|---|---|---|---|
| **A1** | observer et régler : [trace](../theorie/glossaire/entrees/trace.md) v3, [diff par couche](../theorie/glossaire/entrees/diff-par-couche.md), profilage, décision par [couche](../theorie/glossaire/entrees/couche.md) | ✅ | aucune — la table est faite, la [quantification](../theorie/glossaire/entrees/quantification.md) testée |
| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/entrees/top-k.md), ordonnanceur | ✅ / ⚠️ | **A2.6 clos** (experts 7,0 Go/s, décision VRAM/RAM/refus) ; la tête 4 bits reste refusée (+10 % PPL) ; [`bilan`](../../reports/rapport-a26-bilan.md) |
| **A3** | répartir : [protocole v5](../theorie/glossaire/entrees/protocole-v5.md), granularité, seuil, Colab | ✅ / 🧱 | **A3.2/A3.3 mesurées** ; **A3.4 bloqué** (compte Colab) |
| **A4** | rejouer, comparer : portes, références indépendantes, diff | ✅ | aucune |
| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 hors rig, puis rig+ring ; **`dp4a`** : `.s32.s32` **fonctionne** (×1,2–1,3, exact ; `.s8.s8` était le faux négatif) ([fiche](../../reports/rapport-dp4a-sm75.md)) ; le 8 bits tardif est gratuit (+0,03 %) ; **le ternaire 27B est clos** ([rapport final](../../reports/rapport-final-bonsai-ternaire.md)) : entropie au plancher, reste le masque à 40 % → PPL |
| **A6** | apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md) | ✅ / ⏳ | **A6.2** : 17,3 Go lus = le chargement, pas les experts — il manque le **flux** ; A6.1/A6.3 ont rendu leurs négatifs ; l'élagage topologique démarre sur un modèle non quantifié |
| **A7** | la [grappe](../theorie/glossaire/entrees/grappe.md) déportée : relais, grappe intra-couche, format sparse | ✅ | la suite (WAN) est **hors plan** |
| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées ; **A8.3e** : le lot est aligné sur le jeton (**0,00 %**, 61,9920 unique, 47,3769 Q4_0) | **A8.3e fait** ; décider le défaut avec références unifiées ou garder opt-in |

**Ce qui compte pour R** : le moteur sait déjà exécuter un modèle externe (Qwen 0,5 B à 12 288 jetons), tracer,
rejouer et payer le calcul au prorata de l'activité. C'est le support de R0.

---

## Programme B — L'intelligence (les deux étages)

L'étage 1 (langue) est mesuré ; l'étage 2 (pensée) est mesuré dans ses opérations, avec des négatifs nommés.
Les lignes ouvertes sont **B10.3** (décodeur) et **B13** (**gold de pensée** à définir ; politique DRVM/native et pragmatique neuronale mesurées le 02–04/11) ; **B12.10** et
**B10.2bis** sont **closes** (négatif) ; **B1.5** est bloquée par le corpus.

| # | chantier | état | prochaine action |
|---|---|---|---|
| **B1** | l'entrée-sortie linguistique : juge, [chrF](../theorie/glossaire/entrees/chrf.md), registres, 24 langues, dialogue | ✅ | **B1.5 bloquée** (aucun corpus parallèle humain d'articles) |
| **B2** | représentation et raisonnement : RSN, composition, XNLI, 32 B | ✅ | aucune — l'échelle et la profondeur sont tracées |
| **B3** | le plan et la dynamique | ✅ **close** | aucune — le plan résiste (0,43), la ligne est close |
| **B4** | les opérateurs abstraits : négation, composition, [LoRA](../theorie/glossaire/entrees/lora.md) | ✅ **close** | aucune — six mesures, le LoRA **inverse** la lecture |
| **B5** | la sémantique des jeux : contrat [RSN-jeu](../theorie/glossaire/entrees/rsn-jeu.md), cinq niveaux, bruit | ✅ | aucune — 112 items, **100 %** au niveau 4 |
| **B6** | la logique dans la pensée : règles, recherche, cartes, invariance | ✅ | aucune — perft, **3/3** mats, dames **20/20**, cartes **79,7 %** |
| **B7** | les langues : 71 langues, 1 433 couples, 449 surfaces | ✅ | aucune — **449/449**, **11/11** paires invariantes |
| **B8** | les maîtres : 17 principes, 9 sources, livre, parties | ✅ | aucune — livre **10/10**, go 9×9 **10/10** contre 3/10, cartes **44,7 %** |
| **B9** | le banc externe et l'[élève](../theorie/glossaire/entrees/eleve.md) natif : DeepSeek, 610/910 prompts | ✅ | resserrer la transition **9,23–9,96 M** ; porter le masque dans le trainer |
| **B10** | le protocole sémantique : encodeur `z`, décodeur, raisonnement | ✅ / ❌ / ⏳ | **B10.3 bloqué** ; 5 leviers : l'**objectif mot** lève le décodeur (**32,5** UDHR, **26,7** JW > plancher 17,1) mais le `z` ne porte que **1,5–2,6** points ; le **contrastif** ne le fait pas lire — le verrou est l'encodeur |
| **B11** | la base d'universaux typés : schéma, [parseur](../theorie/glossaire/entrees/parseur.md), codec, contexte | ✅ | **B11.10 close** (cartes, ambiguïtés refusées) ; le codec lit **100 %** |
| **B12** | les modules cerveau-langage M1–M9 | ⚠️ / ❌ | **B12.10 close** (négatif : oracle = M8, M4 seul = 0) ; seul M1 est solide |
| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **183/183 portes** T0–T178 (6 S fixés ; T132/T133 2/5) ; state store v0, AC-3/alpha-bêta, DRVF `thought`, banc anytime, opérateurs hétérogènes ; **gold neuronal** POS **0,9415**, cascade **0,6130/0,7574/1,0**, gold réel 432 **0,9065/0,4598/0,5633/0,9954** ; **pragmatique 130** 1,0/1,0/0,9846/0,9769 ; **attachement v2** exact 0,9448, top-k 0,9724 ; **cibles** 1863 segments, couverture 0,1283 ; fenêtre solvable (BFS 228) mais non discriminante ; **politique DRVM/native** mesurée (cadenas 3 nœuds, labyrinthe 2 sondes, porte négatif 27) | **le gold de pensée** (à définir, T15) ; **T132/T133** (2/5) |
| **C3.2** | les modules par famille de langues | ✅ | aucune — **7/9 > 30 %**, moyenne **69,5 %**, contrôle **≤ 0,5 %** |

**Ce qui compte pour R** : le **codec classique** lit **100 %** des surfaces ; c'est la preuve qu'un bloc
classique peut être le meilleur lecteur d'un domaine. Le décodeur neuronal, lui, reste **sous le plancher** :
la restitution n'est pas acquise.

---

## Programme N — Le natif (DRVM, `drave-n0`, distillation)

**Repartir à neuf, pas à zéro.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base
(GGUF, Qwen3-MoE, le modèle monolithique) par un **format** (DRVM) et un **modèle** (`drave-n0`) conçus pour les
mécanismes Drave. Détail complet : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifeste.md), payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b est **close** (conversion et natif) ; **N0.1 6/6** (lecture vérifiée, payload corrompu refusé) |
| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ | aucune — PPL **3,465** avec [pont](../theorie/glossaire/entrees/pont.md) (**4,080** sans) ; têtes **57,6 / 61,6 / 62,1 %** contre **62,7 %** ; réflexe **−24,05 %** de temps pour **−1,61** point ; pensée **λ = 0,709** ; cache **19,25×** |
| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **campagne mesurée ; porte propre ouverte** : la **fenêtre 1 024** est la recette (**2,4759 / 2,4373**, sous 2,5 ; porte propre **2,6835** au 142 M q28, contrôles 15/12 : aléatoire 2,9612, lr 2e-4 2,8170) ; **production N2.ac** (mélange 1 Go, 200 k pas) **3,49 / 6,03 / 8,34 / 9,05** ; l'**anglais seul** et la **capacité** paient, le **multilingue dilue** ; le **canal** revit à 34,3 M (**3,53** sur deux graines) ; l'**erratum 04/11** : la distillation ne gagne rien à parité stricte | la **porte propre (0,1835)** : corpus plus large ; la **fenêtre (R1.1/R1.2)** et la **restitution R31** ; le **palier 1** (corpus à époques égales) |
| **N3** | les opérations natives : [k-WTA](../theorie/glossaire/entrees/k-wta.md), routes, sortie précoce, pont, rejeu, placement | ✅ **couvert** (22 portes vertes, 04/11 + variantes/routes/moteurs/coût 17/11 ; `porte-n3-inventaire`) | **N3.2a/b0/b1/b2 · N3.3a/b/c · N3.4a/b/c · N3.4d · N3.5a/b/c/d/e/f · N3.6 service ✅ · N3.7 variantes ✅ · N3.8 routes ✅ · N3.9 moteurs ✅ · N3.10 coût ✅** (pont actif, placement métadonnée ; saut de calcul conditionnel) |
| **N4** | l'usage : génération, service, SFT, sûreté | ✅ / ⚠️ | **N4** — la **consigne courte** tenue à l'écart (**24/24 vus, 0/4 tenus**) ; la lecture est **R31** |
| **N5** | l'échelle : 50–100 M, corpus élargi | ⏸ **gelé** | après le verdict de **R11** sur le contexte ; R13 close — **octets**, le [BPE](../theorie/glossaire/entrees/bpe.md) n'est pas un prérequis |
| **N6** | **les trois mondes** : le corps RSN à deux identités, les ports `v14`/`niveaux`/`langue`, le bloc `preuve`, le banc à trois colonnes ([théorie](../theorie/trois-mondes.md)) | 🔬 **N6.1 mesuré** : le sac est exact et invariant (**8/8**), le hash de l'ordre change (**8/8**), l'annotation est un sac (**8/8**), l'`inconnu` prédit le WER (ρ **1,0** sur 5 articles) ([fiche](../../reports/rapport-rsn-atomes.md)) ; **N6.2 (3B, 03/12)** : les **7 dhātu** sont décodables dans `z` (R² **+0,239**, p 0,001, couche 30, FR→EN) et la table **14 → 7** bat 400 regroupements au hasard dès la couche 12 (p 0,0025–0,055), pas à la couche 0 — la structure est **construite par la profondeur** ; les **14 atomes** restent partiels (+0,110 au mieux) ([fiche](../../reports/rapport-sonde-atomes-3b.md)) ; **N6.7 (FR, 03/12)** : le pont tient **sans décomposeur anglais**, avec l'artefact de lexique (0,4671 contre 0,1557, p 0,0012, 319 observables) ([fiche](../../reports/rapport-pont-dhatu-v14-fr.md)) ; **N6.2 (natif 11 M)** : la sonde des atomes est **négative** (p **0,067 / 0,334**) ([fiche](../../reports/rapport-sonde-atomes.md)) ; **N6.1a** : le **format RSN** (12/12 refus, 8/8 documents valides, encodeur 0,036 ms) ([fiche](../../reports/rapport-format-rsn.md)) ; **N6.2c** : le degré **calibré** — τ_haut **0,01**, 0/2 922 basculements au-dessus de 0,02 ; l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité (ρ 0,19, p 0,29) ([fiche](../../reports/rapport-flou-calibration.md)) ; **N6.3a** : la cible V14 **française** **consolidée** — artefact 0,86 Mo (float16, sha256), 5 folds corr **0,342**, ridge **0,0141** (84× le hasard), transfert Verne **0,220**, **porte-lexique** 5/5 ([fiche](../../reports/rapport-lexique-consolide.md)) ; **N6.4** : le **bloc `preuve`** — **42/42**, **36/36** altérées, rejeu **42/42**, **4,27 ms** ([fiche](../../reports/rapport-bloc-preuve.md)) | **N6.3 mesuré (04/12)** : le chef `v14` à **7 dhātu** transfère — EN→FR **+0,390** (p 0,005 ; 14 atomes **+0,357**) et rend la cible **de l'article** (appariement mélangé −0,116) ([fiche](../../reports/rapport-chef-v14-3b.md)) ; **N6.3b** le chef `v14` (14 atomes, natif) — **négatif** (MRR 0,0169 contre 0,0219 au lexique, p 0,317) ([fiche](../../reports/rapport-chef-v14.md)) ; **N6.3b2** la lecture **`mots`** est la meilleure mais dans le bruit (0,0183 sur 5 folds) ([fiche](../../reports/rapport-chef-v14-lectures.md)) ; **N6.3b3** le MLP numpy est **négatif** (corr −0,006) mais le MLP **torch** (arrêt précoce+dropout) fait **0,0209, corr +0,088** ([fiche](../../reports/rapport-chef-v14-mlp.md)) → **N6.3b4** la lecture par token est **négative** (corr +0,078, sous le ridge +0,111 ; le nul 0,0285 invalide le MRR) ([fiche](../../reports/rapport-chef-v14-mots.md)) : le plafond est l'information, pas la lecture ; **N6.5** le port `langue` + généalogie ; **N6.6** le banc à trois colonnes est **assemblé** ([fiche](../../reports/rapport-banc-trois-mondes.md)) ; **N6.6c** : la **porte RSN** est **tenue** (4/4, code 3) ([fiche](../../reports/rapport-porte-rsn.md)) ; **N6.6e** : la **composition est exécutée** (M → F → N, **8/8** contrôles) ([fiche](../../reports/rapport-composition-sens.md)) → **N6.6d** la parité Rust ; **N6.6f** l'exécution par le moteur ; **N6.3e2** le filtre de noms est **négatif** ([fiche](../../reports/rapport-v14-filtre.md)) ; **N6.3e3** le ridge est **contrôlé** (p 0,032) ([fiche](../../reports/rapport-ridge-permutation.md)) ; **N6.6d** la parité Rust est **close** : codec **12/12**, porte **6/6**, option `--rsn` du moteur (validation avant chargement) ([fiche](../../reports/rapport-parite-rust.md)) ; **N6.6f** : le moteur **exécute** les blocs `identite`/`flou` — document RSN valide, identique au codec (`4cfe5c19…`), **11/11** contrôles, `RSN_BLOC`/`RSN_HASH` refusés (code 3), `porte-rsn` **8 cas** ([fiche](../../reports/rapport-rsn-blocs.md)) ; **N6.6f suite** : section `rsn` lue/validée Python+Rust, Rust `--rsn-entree` = Python octet pour octet (3 entrées, **16/16**), `porte-rsn` **11 cas** ([fiche](../../reports/rapport-rsn-manifeste-rust.md)) |

**Les trois leçons N qui contraignent R** :

1. **Le contexte est le verrou.** 129 octets est le meilleur point (**PPL 2,6998**, mesurée sur un
   jeu **contaminé à 32,8 %** — voir [N2.d](../../reports/rapport-n2-budget.md)) ; **N2.h3** montre que le
   verrou est la **position apprise** jusqu'à 256 octets (PPL de 256 : **14,11 → 3,25** avec des
   positions aléatoires) et la **fenêtre locale** au-delà (**5,93** à 512) ; **130** est négatif
   (**2,7149**), **136** (**2,974**), **160** (**3,804**), **256** (**5,675**). À **2 000 octets**, la PPL native
   est **54,04**. Le modèle **surapprend sa longueur** : allonger le contexte demande un **autre schéma**, pas un
   curriculum de plus.
2. **Le saut de calcul existe, le saut de contenu n'existe pas.** La sortie précoce gagne **24,05 %** de temps en
   perdant **1,61 point** ; c'est une décision sur la **confiance du prochain octet**, pas sur la **pertinence**.
3. **La mémoire manque.** Le signal courant est lisible (R² **0,992**), celui d'il y a 8 pas ne l'est pas
   (**−0,681**), et l'entraînement l'aggrave (**−1,091 → −2,773**). Le tampon gelé lit **+0,879**, mais le réseau
   ne s'en sert pas.

---

## Programme R — Le lecteur (la nouvelle cible)

**Charte : [le programme R](programme-r.md)** — les six phases, ce qui tient, ce qui ne tient pas, les trois lois.

**La cible** : lire un document **comme un humain lit vite** — survoler, balayer, lire sélectivement, revenir — en
payant le calcul au prorata de ce qui est lu, et **prouver** la compréhension par la restitution. Le concept, les
14 techniques et les six couches manquantes sont dans [`lecture-rapide.md`](../theorie/lecture-rapide.md).

**La métrique** n'est pas le [débit](../theorie/glossaire/entrees/debit-latence-aller-retour-ttft.md) : c'est **la compréhension par [unité](../theorie/glossaire/entrees/unite.md) de calcul** — une courbe
vitesse-compréhension, avec un **contrôle négatif** (ce qu'on perd quand on saute). Un « lecteur rapide » qui ne
sait pas dire ce qu'il a sauté n'est pas un lecteur, c'est un filtre.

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

C'est la **priorité** : un lecteur au niveau **système**, avec le moteur existant et un modèle externe, pour
établir la cible avant de la porter dans le natif.

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R0.1** | **graphe de document** : régions typées (titre, section, paragraphe, [tableau](../theorie/glossaire/entrees/tableau.md), code, maths, figure), offsets, provenance ; parseurs PDF/HTML/DOCX/Markdown ; sans modèle | ✅ **51 pages**, fidélité **1,000** | 50 pages découpées, provenance exacte, rejeu identique |
| **R0.2** | **[contrôleur de lecture](../theorie/glossaire/entrees/controleur-de-lecture.md)** : `survol`, `balayage`, `lecture`, `relecture`, `arrêt` ; budget en octets ; classique d'abord (TOC, titres, premières/dernières phrases, BM25/regex) | ✅ **1,000** à 30 % sur **5 types** | à 30 % du budget, **≥ 90 %** de la réponse de la lecture intégrale sur **3 types** |
| **R0.3** | **[banc de lecture rapide](../theorie/glossaire/entrees/banc-de-lecture-rapide.md)** : 30 documents, 5 types, 10 questions/spans gold, modes intégral/écrémage/balayage/sélectif, contrôles [closed-book](../theorie/glossaire/entrees/closed-book.md), régions aléatoires, sections mélangées | ✅ **249 questions** : extractif **1,000** à 30 % ; modèle **0,231** contre début **0,042**. **Durci** (84 paraphrases) : modèle **0,375**, lexical **0,269** | une courbe vitesse-compréhension par type ; le contrôle négatif **échoue** |
| **R0.6** | **[pipeline](../theorie/glossaire/entrees/pipeline.md) de lecture** : l'assemblage R0.1–R0.3 — budget, provenance, refus, rejeu ; extractif par défaut, modèle sur demande | ✅ **12/20** au pilote, **9/10** refusés, **7/8** au modèle, porte 7/7 ; **voie auto** : +0,109 sur les valeurs, −0,150 sur le mixte | — (livré) |
| **R0.7** | **la couche linguistique** : neuf niveaux (graphème → pragmatique), heuristique CPU + neuronal, substitution/parallèle/cascade, activation sémantique 51–76 % | ✅ **398 langues** à **0,9687** ; **gold 360** : POS **0,765**, syntagmes exacts **0,190**/**tête 0,510**, attachement **1,0/0,966/0,932**, pragmatique **1,0/1,0/0,994/0,889** ; le neuronal réel est **qualifié** (tagger 7B POS **0,9440**, syntagmes **0,7606**, cascade **0,9415/0,7539/1,0**) ; **UDHR 418/438** ; **J3.2** Panini 5/21, Glottolog 21/21 ; **J7.1** famille 66,1 %, sœurs **0,619 vs 0,0445** ; **J12.1 §334** : H0 0,909139, la date ne survit pas à la surface ; **B2 atomes** négatif contrôlé | — (livré ; la prochaine mesure est la **signature V14 multilingue**) |
| **R0.5** | **routeur extractif / génératif** : choisir le lecteur selon la question (signal BM25), parce qu'aucun des deux ne gagne partout | ❌ **close (négatif)** : signal AUC **0,839** (331 questions, corpus gelé) ; z-score transfère **0,819 / 0,313**, sous le choix fixe (**0,871 / 0,373**) | non atteinte — condition nommée : calibration apprise par document, banc de plusieurs centaines de paraphrases |
| **R0.4** | **têtes de lecture** : `survol` (pertinence d'une région), `balayage` (requête → spans), `relecture` (confiance/contradiction), greffées sur les têtes précoces | ❌ **survol** : v1 0,601/0,836, v2 0,448/0,811, v3 0,575/0,745, **v4 (corpus gelé) 0,540/0,720** ; **balayage** : classique ✅ rappel@10 0,984/0,702 ; **relecture** : [relire](../theorie/glossaire/entrees/relire-relecture-adverse-relecture-deleguee.md) plus ne change rien (0/249), mais la **cascade à confiance calibrée = oracle** (0,894, publiée) | la tête bat le contrôle classique à budget égal : **non atteinte** pour le survol ; le balayage et le déclencheur sont livrés |

**Ordre arrêté** : **R0.1**, puis **R0.2**, puis **R0.3** (la courbe de R0.3 est la mesure jointe de R0.2) ; R0.4
seulement après la ligne de base.
**Contrôles négatifs** : régions aléatoires au même budget, sections mélangées, questions dont la réponse est dans le
titre, **closed-book**. **Ce qui pourrait le rendre faux** : spans gold dans les titres, contrôleur réglé sur le
test, modèle qui répond de mémoire, petit N, temps mesuré à chaud.

### R1 — la fenêtre native

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R1.1** | **contexte hiérarchique** : [span](../theorie/glossaire/entrees/span.md) → paragraphe → section → document, avec un **état de section** ; le modèle n'a pas besoin de voir toute la page | ⏳ | PPL à 1 000 octets dans un facteur **1,5** de celle à 129 ; aiguille **native** ≥ 15/18 à 4 000 octets |
| **R1.2** | **curriculum de contexte** : une recette qui ne refait pas les négatifs 130/136/160/256 ; piste : états de résumé, pas seulement des positions | ⏳ | 1 000 octets **stable**, pas un point isolé |
| **R1.3** | **tokenisation** : octets ou BPE ; la décision est **mesurée**, pas doctrinale | ✅ **décidée : octets** (R13 close) | à octets égaux, français 2 graines BPE512 **+0,39 %** (bruit), BPE1024 **+4,09 %** ; anglais **+4,22 / +6,59 %** ; réouverture conditionnée à un modèle 50–100 M ou à un contexte égal |

**Ce qui bloque** : les 130–256 sont **tous négatifs** — mais N2.h3 en donne le mécanisme : la
**position apprise** verrouille jusqu'à 256 octets (la randomiser fait tomber la PPL de 256 de
**14,11** à **3,25**), et au-delà c'est l'**entraînement** qui verrouille, pas le masque (élargir
la fenêtre à l'inférence ne récupère rien : 6,13 → 6,37 à 512). R1.1 doit être tenté **avant**
R1.2, sur un jeu **décontaminé** (N2.h1).

### R2 — la mémoire

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R2.1** | **mémoire de travail / gist** : état de résumé par section, table d'entités et de faits, tampon en entrée | 🔬 **mesuré (04/12)** : le gist retrouve le fait en section 2 à **93,3 %** (citation **90,0 %**) avec **587** jetons, contre **13,3 %** (citation 10,0 %) pour le document entier (4 823 jetons) ; concurrents **adjacents** **100 %**, **absents** **94,4 %**, **séparés** **4,4 %** ; un **filtre d'entités** classique fait **88,3 %** à **118 jetons** sans oracle (deux graines ; document entier **10,0 %**) : c'est la **séparation des concurrents** ; closed-book **0 %**, wrong-gist **0 %** ([fiche](../../reports/rapport-r21-gist.md)) ; **la taille n'achète pas la mémoire** : à gain calibré, le 3B lit k=2 à **0,663** comme le 0,5B (0,618) ([scala](../../reports/rapport-memoire-scala.md)) | le **gist appris** (pas extractif), la **table d'entités**, 32 sections |
| **R2.2** | **mémoire épisodique / relecture** : store de régions (offsets), KV avec éviction, déclencheur de relecture | ⏳ | la relecture récupère une information que le gist a perdue ; contrôle : sans le store, échec |

**Ce qui bloque** : le négatif de mémoire est établi — le réseau ne retient pas le signal à 8 pas. R2.1 doit donc commencer par
le **tampon en entrée** (qui lit déjà **+0,879**), pas par un entraînement de mémoire.

### R3 — la restitution

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R3.1** | **SFT de lecture** : réponse, résumé, extraction, refus ; jeux tenus à l'écart | ⏳ | **≥ 80 %** des instructions tenues à l'écart ; le contrôle 24/24 vus ne compte pas |
| **R3.2** | **citations et provenance** : chaque réponse cite la région et l'offset | ⏳ | exactitude de citation ; le contrôle sans citation est plus bas |

**Ce qui bloque** : N4.6 est **24/24 vus, 0/4 tenus** ; le décodeur sémantique est **sous le plancher chrF**
(12,7 / 5,3 contre 39,6). La restitution est le **chantier le plus dur** après le contexte.

### R4 — les blocs structurels

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R4.1** | **tableaux** : parseur 2D, en-têtes, cellules, opérations classiques (filtre, jointure, agrégat) | ✅ **996 cellules**, **802** exactes, texte plat **0/3** | extraction exacte sur 100 cellules ; contrôle : texte plat |
| **R4.2** | **code** : [AST](../theorie/glossaire/entrees/ast.md), portée, flux de données, exécuteur/interpréteur bloc | ✅ **294 fichiers**, **24/24** extraits, texte seul **0/3** | réponse par exécution exacte ; contrôle : lecture du texte seul |
| **R4.3** | **maths** : LaTeX/MathML, définitions, preuve ; [CAS](../theorie/glossaire/entrees/cas.md) bloc | ✅ **32 formules**, **10/10** dérivées, surface **0/3** | évaluation symbolique exacte ; contrôle : surface |
| **R4.4** | **vision/OCR** : scans, figures, layout | 🔬 **mesuré sur scans simulés ; ouvert sur les scans réels** : 5 familles (photo **55,9 → 6,7 %** de WER, test **5,7 %**), **préservation 90–97 %** (4 familles, propre 96,7), **colonnes 89,4 → 0,5 %**, **tableaux 92,6 %** de cellules, **trois vrais scans** (7,10 % ; et l'**ordre des colonnes** prouvé : 15,3 % contre 98,0 % en ordre inverse) ; **l'OCR de masse du dossier vivant** : 1 232 traités, **285 textes**, 947 sans couche ([fiche](../../reports/rapport-ocr-campagne.md)) | 10 pages **scannées réelles** avec vérité humaine — **non atteinte** ; le fax 1 bit et l'exposant fusionné restent des limites nommées |

**Principe** : ces blocs sont **classiques d'abord**. Le bus les accepte comme les blocs neuronaux ; un parseur
de tableaux n'a pas besoin d'être appris.

### R5 — la lecture croisée et le multilingue

| # | fonctionnalité | état | porte |
|---|---|---|---|
| **R5.1** | **multi-documents** : index, retrieval, comparaison, provenance, contradictions | ⏳ après R3 | réponse comparative avec deux sources citées ; contrôle : une seule source |
| **R5.2** | **lecture en traduction** : décodeur au-dessus du plancher chrF, puis lecture multilingue | ⏳ après B10.3 | chrF > **39,6** ; la réponse ne dépend pas de la langue source |

### Ce que R ne fait pas

- **Ce n'est pas « lire à 1 000 mots/minute »** : la revue de Rayner et al. (2016) montre que la vitesse élevée
  avec compréhension pleine n'est pas au rendez-vous ; le levier est l'**allocation**, pas le débit.
- **Ce n'est pas « ajouter des paramètres »** : à 20 000 pas, le student 21,63 M fait **3,381** contre **3,123**
  pour 11,47 M ; la capacité à budget égal donne **−8,1 %**, mais le prior domine. La structure d'abord.
- **Ce n'est pas « la vision avant le texte »** : la plupart des documents sont du texte structuré ; les parseurs
  classiques sont moins chers et mesurables. R4.4 vient après R4.1–R4.3.
- **Ce n'est pas « un résumeur avant un lecteur »** : le décodeur est sous le plancher ; on mesurerait le plancher.

**Les fiches de fonctionnalité** : [`backlog/index.md`](backlog/index.md) — une fiche par fonctionnalité R, avec le
contrat, la porte, les contrôles négatifs et ce qui pourrait la rendre fausse.
**Les termes** : [glossaire, famille 12](../theorie/glossaire/12-la-lecture-le-document-et-ses-mesures.md) — lecture
rapide, graphe de document, gist, mesures et blocs structurels.

---

## Programme I — Les interactions (formats, actions, socle sémantique)

**Charte : [le programme I](programme-i.md)** — phases I0–I4, lois, dépendances, risques ; **théorie :
[`interactions-modules.md`](../theorie/interactions-modules.md)** ; **plan détaillé :
[`plan-interactions.md`](plan-interactions.md)** ; **contrats : [`backlog/index.md`](backlog/index.md)
§ programme I**.

**La cible** : étendre la neutralité déjà acquise par la RSN (langues, jeux) aux **formats de
présentation**, aux **actions** et à l'**interaction**, et brancher le **socle sémantique neutre**
(Panini-FS : noyau + NIPADA + patchs, **sans** objectif de compression) sur l'hôte Drave. I ne
remplace ni A, ni B, ni N, ni R : il les compose.

| # | chantier | état | prochaine action |
|---|---|---|---|
| **I0** | les contrats : I01 format · I02 action · I03 interaction · I05 manifeste/routage · I10 interfaces/parité | ✅ **clos (16/12)** : I01, I02, I03, I05, I10 mesurés ; **A4** parité étendue 27/27, refus/dépendances 9/9, sécurité 15/15 | — (I1–I4 clos) |
| **I1** | les premiers modules : I11 cas d'usage pilotes (morpion, maths, traduction honnête) · I04 exécuteur · I07 corpus et sondes | ✅ **clos (16/12)** : I11, I04, I07 (12 docs, sonde format 0,1667, classe 1,0) ; **A3** robustesse I07 : 60 docs, 3 classes, 5 folds, format 0,1667 partout, classe 1,0, mélangée 0,0, invariance 60/60 | — (I2–I4 clos) |
| **I2** | le socle Panini-FS : I06 registre d'objets neutres, dictionnaire versionné, patchs · I08 promotion par le fait et versions | ✅ **clos (16/12)** : I06 (fidélité/déterminisme/traçabilité 10/10, candidats 2, refus 7/7) et I08 (patchs 4→1, ré-encodage 6/6 fidèle, conservatrice, 8/8 refus) | — (I3/I4 clos) |
| **I3** | le natif multi-surfaces : I09 ports N1/N2/N3 par format et action, A/B classique vs neuronal | ✅ **clos (17/12, négatif écrit)** : `drave-n0` MLP numpy entraîné (split disjoint 8/2/2) ; N1 1,0=1,0, N2 1,0=1,0, N3 1,0 vs 0,1667, φ 12/12, contrôles négatifs, refus 5/5 ; **A2** DRVM réel négatif (0,3333/0,5/0,5) | — (négatif écrit ; tête DRVM bloquée par `torch`/B13-T15 ; N5 gelé) |
| **I4** | les adaptateurs lourds : I12 FUSE, OntoWave, réseau, multi-utilisateur | ✅ **clos (17/12)** : réseau/sessions/persistance + comptes persistants/admin (14 tests), verrou inter-processus sessions, adaptateurs fichiers/OntoWave (24 tests), **FUSE noyau réel** (5 tests), file d'exécution durable (4 tests), mTLS/CRL (5 tests), parcours intégral (1 test) | — (limites nommées : FUSE ABI x86_64 via ctypes, OntoWave cible externe, ACME non géré) |

**Ce que I ne fait pas** : pas de modèle monolithique, pas de course au taux de compression, pas de
logique dans l'UI, aucun GPU avant I09. Les cinq lois (format = surface ; action jamais exécutée
sans vérification ; refus nommé ; rejeu ; la compression n'est pas le critère) sont dans la charte.

---

## Ce que les deux entropies changent (22-23/11)

> Théorie : [`docs/theorie/deux-entropies.md`](../theorie/deux-entropies.md). L'entropie **alignée** (support, blocs,
> adresses) est un artefact de la symétrie de permutation, de l'init et de la base ; l'entropie **spectrale** est la
> fonction, forcée par la donnée. Trois régimes : **exploiter** la géométrie existante (coût nul), **imposer** une
> structure alignée (coût de qualité à mesurer), **chercher** dans un modèle entraîné (mesuré : nul, clos).

| programme | ce qui change |
|---|---|
| **A — le moteur** | plus de recherche de structure alignée dans les poids ; le levier est le **choix de représentation** et la **géométrie réelle** : préfixe de hubs, profil de colonnes préservé, plans de bits comme précision progressive, ordonnancement group-aware seulement, parcimonie d'**activation** comme vrai levier d'activité ; partition par **lignes** gratuite, par colonnes non |
| **N — le natif** | **la structure s'impose dès l'init** : pénalité de localité ou quantification structurée entraînée, distillation vers un élève **structuré** (groupes, spans, listes tronquables) — plus de compression après coup. **23/11** : un préfixe imposé divise le coût du support par **1,62 à 1,83** ; à **11,3 M**, 10 % de FFN coûtent **+10,8 %** de bpb et le préfixe gagne quand même (2,3409 contre 2,3576/2,3963) — la niche du format est **sous ~11 Mo** ([natif](../../reports/rapport-natif-listes-12m.md)) |
| **B — l'intelligence** | l'étage se construit sur la **géométrie sans coordonnées** (Gram, similarités) ; les groupes viennent des **activations**, jamais de la topologie des poids |
| **R — le lecteur** | la troncature et la sortie précoce se pilotent par l'**amplitude d'activation**, pas par la longueur des listes de poids ; le miroir entrée/sortie reste la règle |

**Les erreurs interdites** : croire qu'un réordonnancement révélera des groupes ; croire que le support porte le sens ;
lire la platitude d'un fichier quantifié comme celle du modèle ; attendre une géométrie variable par événement sur les
poids ; confondre coût d'exécution et coût de stockage.

## La file « jamais en attente »

Quand une ligne est bloquée (corpus, compte, matériel), on prend la suivante — et le travail ne s'arrête pas :

- **non bloqué, à faire** : **A6.2** (routage appris mesuré ÷2 ; reste porte ÷10 et run 30B) ; **N** (le palier 1, la porte propre) ;
  **N4** (consigne courte) ; **A8.3b** (mode de lot) ; **S** (les référents, la rétro-traduction) ;
  **L** (la pragmatique, r353) ;
- **gelé** : **N5** (50–100 M) — après le verdict de R11 sur le schéma ;
- **bloqué, nommé** : B1.5 (corpus d'articles), A3.4 (compte Colab), A5.4 (rig/ring), B10.3 (encodeur),
  R4.4 (vérité humaine des scans) ;
- **clos** : B2.6 (le plan multi-tâches), B3 (le plan résiste), B4 (les opérateurs), B5/B6
  (les jeux), B7/B8 (langues et maîtres), C3.2 (familles), N0.3b (parité DRVM ↔ GGUF), B12.10 (négatif).

## Ce qui est bloqué, et par quoi

| ligne | bloqué par | ce qu'il faudrait |
|---|---|---|
| B1.5 prose scientifique | aucun corpus parallèle humain d'articles FR/EN | un corpus (revue, actes, manuel) traduit par des humains |
| A3.4 Colab | le compte et le runtime Colab | un compte (la recette est dans `docs/archive/colab-reparti.md`) |
| A5.4 FPGA | le programme RTL (**PHY 40G `ring_phy`**, `ring_gateway`) et le fit M1 réel | **NIC installée (10/12)** : ConnectX-3 Pro **x8 Gen3** (la carte plafonne), **2 × 40G**, **NUMA 1**, **2/2 liens down** ([fiche](../../reports/rapport-nic-40g-hauru.md)) ; câblage **B** en place ; **G6a fait**, **G6b** attend **G3** ; **accès rig opérationnel** (`ssh rig`) et **4/4 cartes** en JTAG ; **PHY 40G émet** (`tx_lanes_stable=1` sur QSFP0 et QSFP1, refclk T7/T6) ; **VJTAG lu** ; **l'horloge 125 MHz est vivante** (125 MHz, compteur) ; **le refclk 644 MHz est vivant** (compteur LVDS) ; **tls=0** sur les deux cartes ; **diagnostic logiciel complet** : contrôleur `0x2840` et bus status `0x00E01400`, tous deux sans ID ni verrou — **blocage matériel** (refclk/calibration) ([synthèse](../../reports/rapport-synthese-40g.md)) ; les écritures et l'égalisation ne donnent **aucun lien** ; la carte des registres est introuvable des sources locales — le **forwarding passe 9/9** et la **chaîne 4/4** en simulation ; les **AOC sont présents et 40G** (ID 0x0D, 40GBASE-CR4) ; le NIC ne voit pas le lien (`phys_state Disabled`, admin up) ([fiche](../../reports/rapport-ring-40g-phy.md)) ; **P1 tranché** (GPU 29,37 G > 19,3) ; S3 si fit ≤ 4,4 Mo ; prochaine : **`ring_phy`** (refclk 644,53125 MHz, 4 × 10,3125 Gbps) sur 2 cartes + DAC, puis le ring et le bus matériel ; le PE et le lecteur existent |
| B10.3 raisonnement sur `z` | le décodeur est sous le plancher chrF | une attention croisée, 20–30 articles, 3 graines |
| R4.4 les scans | pas de **vérité humaine** sur les scans réels : trois vrais scans (Internet Archive) donnent des **accords**, pas des vérités | 10 pages **scannées** avec vérité humaine ; le fax 1 bit reste une limite d'information |

## Les questions ouvertes

- **R0** : un contrôleur **classique** + un modèle externe atteint-il **90 %** de la compréhension à **30 %** du
  coût sur trois types de documents ?
- **R1** : quel schéma lit **1 000 octets** sans refaire les négatifs 130–256 ? **R1.1** (état de section)
  puis **R1.2** (curriculum) tranchent ; la hiérarchie portée par N2 est écartée deux fois.
- **R2** : un **gist** explicite bat-il le **closed-book** sur une question dont l'indice est loin ?
- **N2** : le student peut-il descendre sous **2,5** ? → **oui par la fenêtre** : **2,4759 / 2,4373** au grand
  corpus (1 024, 30 k pas) ; la porte **propre** reste à **2,6835** (142 M q28 ; manque **0,1835**). Le **palier 1** tranche sur le corpus épinglé.
- **B10.3** : un décodeur à attention croisée dépasse-t-il le plancher **39,6** de chrF ?

## Le détail et l'histoire

- **A/B — détail mesuré** : [`roadmap-detail-2026-10-29.md`](../archive/roadmap-detail-2026-10-29.md) (473 lignes,
  archive).
- **N — détail mesuré** : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) (176 lignes,
  archive).
- **Les fiches** : [`reports/README.md`](../../reports/README.md) et [`reports/INDEX.md`](../../reports/INDEX.md).
- **Le graphe des dépendances** : [`backlog/dependances.md`](backlog/dependances.md) — 65 arêtes dures,
  3 plafonds, la [frontière](../theorie/glossaire/entrees/frontiere.md) et les sous-items.
- **Le récit daté** : [`journal/`](../../journal/README.md) ; le journal des décisions de la roadmap est dans
  [`journal/2026-10-27/decisions-roadmap.md`](../../journal/2026-10-27/decisions-roadmap.md).
- **Le concept du lecteur** : [`lecture-rapide.md`](../theorie/lecture-rapide.md) ; le **backlog** :
  [`backlog/index.md`](backlog/index.md).
