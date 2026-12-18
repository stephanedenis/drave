# Roadmap — programme N, le natif (DRVM, `drave-n0`, distillation)

> **Résumé.** On garde le moteur, le bus, DRVF, les portes et l'outillage ; on remplace la base
> (GGUF, Qwen3-MoE, le modèle monolithique) par un format (**DRVM**) et un modèle (`drave-n0`)
> conçus pour Drave. **N6.6f** preuve Python+Rust **42/42** et **N6.7** OCR FR 0,477 sont mesurés ;
> restent **N1 neural** (13/61, F1 0,474 ; seuil non atteint), **N2** (porte propre 2,6835 ; palier 1
> v4 non validé), **N4** (N4.9 9/20, N4.10 0/20), **N6.6f** v14 audit et **N6.7** texte brut ;
> **N5 est gelé**. **Charger** pour une tâche N ; l'état courant est dans [`en-cours.md`](en-cours.md).

## Programme N — Le natif (DRVM, `drave-n0`, distillation)

**Repartir à neuf, pas à zéro.** Détail historique : [`roadmap-native-2026-10-29.md`](../archive/roadmap-native-2026-10-29.md) ·
plan : [`natif-plan.md`](natif-plan.md) · théorie : [`trois-mondes.md`](../theorie/trois-mondes.md).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **N0** | le format DRVM : [manifeste](../theorie/glossaire/entrees/manifeste.md), payload, lecture, convertisseurs, trace/rejeu, refus | ✅ | aucune — N0.3b close (conversion et natif) ; N0.1 6/6 (lecture vérifiée, payload corrompu refusé) |
| **N1** | `drave-n0` : 11,47 M, 6 blocs, octets, attention locale, FFN creux | ✅ / 🔬 **Classique = défaut** : 3 niveaux 22/22, porte 99, miroir réel **28/64**, surface neutre fuite **0/171** (2 438 → 0), adaptateur + repli 8/8, décodage négatif 8/61 vs 9/61. **N1 neural** : gabarits 100 %/99,28 % ; **naturel 10×** 24k **13/61 (21,31 %), F1 0,474** ; 32k 11/61, **F1 0,505**, littérature 32/300 (10,67 %), externe 33/500 (6,6 %), gabarits 96–99 % ; **critère 50 %/F1 0,5 non atteint** (fiches [`neural`](../../reports/rapport-n1-neural.md) · [`naturel`](../../reports/rapport-n1-neural-naturel-10x.md) · [`surface`](../../reports/rapport-n1-surface-v2.md) · [`adapter`](../../reports/rapport-n1-neural-adapter.md) · [`decode`](../../reports/rapport-n1-neural-decode.md)) | **corpus plus grand + objectif contrastif/décodage par rôles** ; N1 classique reste défaut |
| **N2** | la distillation : corpus, professeur, [curriculum](../theorie/glossaire/entrees/curriculum.md) | 🔬 **porte propre ouverte** : fenêtre **1 024** à **2,4759 / 2,4373** (sous 2,5) ; porte propre **2,6835** re-pinnée 142 M RoPE (test 2,7368, manque **0,1835** ; archive 2,7856) ; contrôle aléatoire 2,9612, lr 2e-4 2,8170 ; N2.ac 3,49/6,03/8,34 ; anglais seul et capacité paient, multilingue dilue ; canal revit à 34,3 M (3,53 sur 2 graines) ; erratum 04/11 : la distillation ne gagne rien à parité stricte ; plongement : sonde ridge .74 texte→RSN / .57 question→fait, contrôles au hasard, pas d'intégration | **palier 1 v4** : **aucun candidat ne passe A** (q28 R1/R3, 142m R2/R3), B échoue → **non validé** ; reste **0,1835** ; **34 M RoPE à recharger correctement** (fiches [`repin`](../../reports/rapport-porte-n2-repin.md) · [`v4`](../../reports/palier1-critere-v4.md) · [`confirmation`](../../reports/rapport-palier1-critere-v4-confirmation.md) · [`plongement`](../../reports/rapport-n2-plongement.md) · [`sonde`](../../reports/rapport-n2-plongement-probe.md)) |
| **N3** | les opérations natives : [k-WTA](../theorie/glossaire/entrees/k-wta.md), routes, sortie précoce, pont, rejeu, placement | ✅ **couvert** (22 portes vertes ; `porte-n3-inventaire`) | N3.2–N3.10 mesurés (pont actif, placement métadonnée, saut de calcul conditionnel) |
| **N4** | l'usage : génération, service, SFT, sûreté | ✅ / ⚠️ | **N4.9** analogues : 10/20 préfixe, **9/20 exact** (0/10 crochets + 9/10 trois_fois), tenues 15/20 ; **N4.10** analogie casse **0/20** (négatif) ; consigne courte : 24/24 vus, 0/4 tenus ; la lecture est **R31** (fiche [`N4.9`](../../reports/rapport-n4-9-regles-analogues.md)) |
| **N5** | l'échelle : 50–100 M, corpus élargi | ⏸ **gelé** | après le verdict de **R11** sur le contexte ; R13 close — **octets**, le BPE n'est pas un prérequis |
| **N6** | **les trois mondes** : corps RSN à deux identités, ports `v14`/`niveaux`/`langue`, bloc `preuve`, banc à trois colonnes | 🔬 **N6.1** sac exact/invariant 8/8, ordre 8/8, `inconnu` WER ρ 1,0 ; **N6.2** 7 dhātu décodables dans `z` (R² +0,239, couche 30), 14→7 bat 400 hasards dès couche 12 ; 14 atomes partiels ; sonde natif 11 M négative (p 0,067/0,334) ; **N6.2c** degré calibré τ 0,01, 0/2 922 basculements > 0,02 ; absence non certifiable ; **N6.3a** cible V14 FR consolidée (0,86 Mo float16, sha256, 5 folds corr 0,342, ridge 0,0141, transfert Verne 0,220, porte-lexique 5/5) ; **N6.3** chef V14 7 dhātu EN→FR +0,390 ; **N6.3b** chef 14 atomes natif négatif (0,0169 vs 0,0219) ; **N6.3b3** MLP torch 0,0209 / corr +0,088, lecture token négative ; **N6.4** bloc `preuve` 42/42, 36/36 altérées, rejeu 42/42, 4,27 ms ; **N6.6d** parité Rust close (codec 12/12, porte 6/6, `--rsn`) ; **N6.6f** preuve Python+Rust **42/42** verdict+code+preuve+trace, 36/36 altérées, 6/6 refus typés, 3/3 DUDH identiques, RSN lié sha256, 22/22 contrôles, `porte-rsn` **12 cas**, `cargo test` **174** ; **N6.7** OCR français 186 docs / 76 uniques / 3 798 pages, 11 690 observables, **0,4770 vs 0,1529** (p 0,0001), anglais 0,511 | **N6.3** signature V14 multilingue ; **N6.6f** v14 : **audit seulement** (chef sous lexique, checkpoint/adaptateur/calibration manquants) ; **N6.7** texte brut OCR de campagne non conservé ; **N4.10** 0/20 (fiches [`preuve`](../../reports/rapport-rsn-preuve.md) · [`preuve Rust`](../../reports/rapport-rsn-preuve-rust.md) · [`OCR`](../../reports/rapport-n6-7-ocr-fr.md) · [`lexique`](../../reports/rapport-lexique-consolide.md) · [`bloc preuve`](../../reports/rapport-bloc-preuve.md)) |

**Les trois leçons N qui contraignent R** :

1. **Le contexte est le verrou.** 129 octets est le meilleur point (PPL 2,6998, jeu contaminé à
   32,8 %) ; N2.h3 : la **position apprise** verrouille jusqu'à 256 (PPL 256 : 14,11 → 3,25 avec
   positions aléatoires), la fenêtre locale au-delà (5,93 à 512) ; 130/136/160/256 sont négatifs
   (2,7149 / 2,974 / 3,804 / 5,675), 2 000 octets = 54,04. Allonger demande **un autre schéma**.
2. **Le saut de calcul existe, le saut de contenu n'existe pas.** Sortie précoce : −24,05 % de
   temps pour −1,61 point ; décision sur la confiance du prochain octet, pas la pertinence.
3. **La mémoire manque.** Signal courant R² 0,992, il y a 8 pas −0,681, l'entraînement l'aggrave
   (−1,091 → −2,773) ; le tampon gelé lit +0,879, le réseau ne s'en sert pas.

## Voir aussi

- [La roadmap — index](roadmap.md) · [L'état courant](en-cours.md) · [Le backlog](backlog/index.md)
- Fiches : [`N2`](backlog/N2-distillation.md) · [`N4`](backlog/N4-usage-sft.md) · [`N0.3b`](backlog/N0.3b-parite-ppl.md) · [`N3`](backlog/N3-operations-natives.md)
- [Modèle natif à 3 niveaux](../implantation/modele-natif-3-niveaux.md) · [Format RSN](../implantation/format-rsn.md) · [Trois mondes](../theorie/trois-mondes.md)
