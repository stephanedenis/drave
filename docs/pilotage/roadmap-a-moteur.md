# Roadmap — programme A, le moteur (la drave, les flux)

> **Résumé.** Le moteur est **mature** : A1–A8 ont leurs mesures. Les lignes ouvertes sont **A3.4**
> (Colab bloqué), **A5.4** (ring matériel, 3/4 JTAG, carrier 0, DAC/CDR) et **A6.2** (flux et
> routage appris mesurés jusqu'à ÷2 ; porte ÷10 non atteinte, 30B non relancé). **A8.3e** est fait
> mais la règle reste opt-in. **Charger** pour une tâche A ; l'état courant est dans
> [`en-cours.md`](en-cours.md), l'index du plan dans [`roadmap.md`](roadmap.md).

## Programme A — Le moteur (la drave, les flux)

Le moteur est **mature** : les six axes de la vision ont leurs mesures. Les lignes restantes sont
des **lignes ouvertes**, des **bloqués nommés** ou des **opt-in** à passer par défaut. Le détail
chiffré complet est dans les fiches [`reports/`](../../reports/).

| # | chantier | état | prochaine action |
|---|---|---|---|
| **A1** | observer et régler : [trace](../theorie/glossaire/entrees/trace.md) v3, [diff par couche](../theorie/glossaire/entrees/diff-par-couche.md), profilage, décision par [couche](../theorie/glossaire/entrees/couche.md) | ✅ | aucune — la table est faite, la [quantification](../theorie/glossaire/entrees/quantification.md) testée |
| **A2** | placer sur une machine : [KV](../theorie/glossaire/entrees/kv.md) paginé, [GPU](../theorie/glossaire/entrees/gpu-quadro-rtx-5000-miroir-vram-deport.md), [top-k](../theorie/glossaire/entrees/top-k.md), ordonnanceur | ✅ / ⚠️ | **A2.6 clos** (experts 7,0 Go/s, décision VRAM/RAM/refus) ; tête 4 bits refusée (+10 % PPL) ; [`bilan`](../../reports/rapport-a26-bilan.md) |
| **A3** | répartir : [protocole v5](../theorie/glossaire/entrees/protocole-v5.md), granularité, seuil, Colab | ✅ / 🧱 | **A3.2/A3.3 mesurées** ; **A3.4 bloqué** (compte Colab) |
| **A4** | rejouer, comparer : portes, références indépendantes, diff | ✅ | aucune |
| **A5** | formats, matériels, énergie : SIMD, PTX, FPGA, KV | ✅ / 🧱 | **A5.4** : M0/M1 faits ; **NIC 2 × 40G** installée (10/12, x8 Gen3, NUMA 1, 2/2 liens down) ; câblage B ; **PHY 40G émet** (`tx_lanes_stable=1`, refclk T7/T6), VJTAG lu, horloge 125 MHz et refclk 644 MHz vivants, `tls=0` ; diagnostic logiciel sans ID ni verrou — **blocage matériel** (refclk/calibration) ; écritures/égalisation sans lien ; forwarding 9/9 et chaîne 4/4 en simulation ; AOC 40GBASE-CR4 présents, NIC sans lien (`phys_state Disabled`) ; **3/4 JTAG** (`1-3.2` ne s'énumère pas) ; prochaine : **`ring_phy`** + DAC/CDR, puis le ring et le bus matériel (fiches [`nic`](../../reports/rapport-nic-40g-hauru.md) · [`usb`](../../reports/rapport-usb-4-liens.md) · [`40G`](../../reports/rapport-synthese-40g.md) · [`phy`](../../reports/rapport-ring-40g-phy.md)) ; **`dp4a` vivant** (`.s32.s32`, ×1,2–1,3, exact) ; 8 bits tardif gratuit (+0,03 %) ; ternaire 27B clos ; listes closes (portes `codec-listes` et `drvm-listes` vertes) |
| **A6** | apprendre des flux : capteur hebbien, routage MoE, [élagage](../theorie/glossaire/entrees/elagage.md) | ✅ / ⏳ | **A6.2** : flux **16,6 Mo = 3,12 %** du fichier, **5 400 o/bloc/jeton** ; experts **1,097 Go/jeton** en RAM (11,4× le fichier), le disque ne voit que le chargement ; chrono 23/24 à ±2 %, MLP 84,6 % ; cache d'abord, routage à 32 jetons r 0,84 ; compteur 1,097 Go/jeton (0,773 au lot 4) ; coupe 12+12 à +0,4 % (3 584 o/jeton) ; trace v3 2,12 % pour +0,12 % de PPL ; lot 32 ×1,64 de temps, ÷4,4 de flux, −0,03 % PPL ; **HC 17/12** : 1 638 400 val/jeton = 6,55 Mo f32, 838,86 Mo/passe de 128, borne haute 3,36 Go ; **routage appris 18/12** : top-1 0,993, top-2 0,996, k=1 4 658 688 o/jeton = **÷2 vs top-2 et ÷8 vs dense**, PPL 32,30 vs 35,99 (oracle top-1 32,39 ; dense 51,09), contrôles permuté 0,1815 / random 0,117 / surface seule 0,381 ; **porte « qualité égale, coût ÷10 » non atteinte** (÷2), **30B non relancé** (fiches [`flux`](../../reports/rapport-flux-a6.2.md) · [`chrono`](../../reports/rapport-chrono-couches.md) · [`experts`](../../reports/rapport-compteur-experts.md) · [`coupe`](../../reports/rapport-frontiere-coupe.md) · [`trace`](../../reports/rapport-trace-v3.md) · [`lot`](../../reports/rapport-placement-lot.md) · [`HC`](../../reports/rapport-a6.2-hc.md) · [`routage`](../../reports/rapport-a6.2-routage-appris.md) · [`quant`](../../reports/rapport-a6.2-flux-quant.md)) ; **18/12 quantification int8 par tenseur** (politique apprise top-1) : PPL test **32,0441** vs **32,2952** f32 (−0,78 %), flux **1 164 792 o/jeton = ÷8 vs top-2 f32 / ÷32 vs dense f32** ; **÷10 vs dense atteint** ; **int4 groupé G=32** (échelle f32/groupe) : PPL test **32,4768** ≤ 32,6182, flux **727 920 o/jeton = ÷12,8 vs top-2 f32 / ÷51,2 vs dense** → **porte ÷10 vs top-2 ATTEINTE** (marge 0,43 %, IC95 ΔNLL inclut 0 ; `int6` G=64 946 320 = ÷9,85 manque la cible ; int2 chute 35,4535) ([int6/int4](../../reports/rapport-a6.2-flux-int6.md)) ; **robustesse** : seed 7 identique (graine inopérante), **corpus FR PPL 3,9899 > 3,9647 (+1,64 %) → qualité non tenue** ([robustesse FR](../../reports/rapport-a6.2-int4-robustesse.md)) ; **EN2 négatif** : wikitext2 29,0286 > 28,8625 (+1,58 %), corpus_en 24,3462 > 24,1677 (+1,75 %) ([EN2](../../reports/rapport-a6.2-int4-robustesse-en2.md)) ; **la porte n'est pas robuste hors corpus de référence** ; **vraie graine** (init aléatoire, seeds 0/1/2) : **3/3 sur le corpus de référence** ([graine](../../reports/rapport-a6.2-int4-graine-reelle.md)) ; A6.1/A6.3 ont rendu leurs négatifs ; l'élagage topologique démarre sur un modèle non quantifié |
| **A7** | la [grappe](../theorie/glossaire/entrees/grappe.md) déportée : relais, grappe intra-couche, format sparse | ✅ | la suite (WAN) est **hors plan** |
| **A8** | l'ordonnanceur place **et** perte : `choisir_avec_perte` | ✅ **opt-in** ; 6 portes épinglées ; **A8.3e** : lot aligné sur le jeton (**0,00 %**, 61,9920 unique, 47,3769 Q4_0) | **A8.3e fait** ; décider le défaut avec références unifiées ou garder opt-in |

**Ce qui compte pour R** : le moteur sait déjà exécuter un modèle externe (Qwen 0,5 B à 12 288
jetons), tracer, rejouer et payer le calcul au prorata de l'activité. C'est le support de R0.

## Voir aussi

- [La roadmap — index](roadmap.md) · [L'état courant](en-cours.md) · [Le backlog](backlog/index.md)
- Les fiches des lignes ouvertes : [`A6.2`](backlog/A6.2-moe-local.md) · [`A5.4`](backlog/A5.4-fpga.md) · [`A3.4`](backlog/A3.4-colab.md) · [`A8.3`](backlog/A8.3-defaut.md)
