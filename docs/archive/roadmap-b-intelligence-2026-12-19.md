# Roadmap — programme B, l'intelligence (les deux étages)

> **Résumé.** L'étage 1 (langue) et l'étage 2 (pensée) sont mesurés avec leurs négatifs. Les lignes
> ouvertes sont **B1.5** (corpus humain, bloquée), **B10.3** (décodeur/encodeur sous le plancher
> chrF) et **B13** (gold de pensée T15 absent, T132/T133 2/5) ; **B12.10, B10.2bis, B11.10** sont
> closes. **Charger** pour une tâche B ; l'état courant est dans [`en-cours.md`](../pilotage/en-cours.md),
> l'index du plan dans [`roadmap.md`](../pilotage/roadmap.md).

## Programme B — L'intelligence (les deux étages)

L'étage 1 (langue) est mesuré ; l'étage 2 (pensée) est mesuré dans ses opérations, avec des
négatifs nommés. Les lignes ouvertes sont **B10.3** (décodeur) et **B13** (**gold de pensée** à
définir, T15) ; **B12.10** et **B10.2bis** sont **closes** (négatif) ; **B1.5** est bloquée par le
corpus. Détail philosophique : [`vision.md`](../theorie/vision.md) · [`protocole-semantique.md`](../theorie/protocole-semantique.md).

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
| **B10** | le protocole sémantique : encodeur `z`, décodeur, raisonnement | ✅ / ❌ / ⏳ | **B10.3 bloqué** ; 5 leviers : l'**objectif mot** lève le décodeur (**32,5** UDHR, **26,7** JW > plancher 17,1) mais le `z` ne porte que **1,5–2,6** points ; le contrastif ne le fait pas lire — le verrou est l'encodeur ; décodeur sous le plancher chrF (12,7 / 5,3 contre 39,6) |
| **B11** | la base d'universaux typés : schéma, [parseur](../theorie/glossaire/entrees/parseur.md), codec, contexte | ✅ | **B11.10 close** (cartes, ambiguïtés refusées) ; le codec lit **100 %** |
| **B12** | les modules cerveau-langage M1–M9 | ⚠️ / ❌ | **B12.10 close** (négatif : oracle = M8, M4 seul = 0) ; seul M1 est solide |
| **B13** | le **moteur de pensée** : RSN plurielle, arbre d'états, anytime | ✅ **183/183 portes** T0–T178 (6 S fixés ; T132/T133 2/5) ; state store v0, AC-3/alpha-bêta, DRVF `thought`, banc anytime, opérateurs hétérogènes ; **gold neuronal** POS **0,9415** ; cascade complète **0,9415/0,6088/0,7539/1,0** (gold) et **0,9415/0,6130/0,7574/1,0** (180 phrases) ; gold réel 432 **0,9065/0,4598/0,5633/0,9954** ; pragmatique 130 **1,0/1,0/0,9846/0,9769** ; attachement v2 exact **0,9448**, top-k **0,9724** ; cibles 1 863 segments, couverture 0,1283 ; fenêtre solvable (BFS 228) mais non discriminante ; politique DRVM/native mesurée | **le gold de pensée** (à définir, T15) ; **T132/T133** (2/5) |
| **C3.2** | les modules par famille de langues | ✅ | aucune — **7/9 > 30 %**, moyenne **69,5 %**, contrôle **≤ 0,5 %** |

**Ce qui compte pour R** : le **codec classique** lit **100 %** des surfaces ; c'est la preuve qu'un
bloc classique peut être le meilleur lecteur d'un domaine. Le décodeur neuronal, lui, reste **sous
le plancher** : la restitution n'est pas acquise.

## Voir aussi

- [La roadmap — index](../pilotage/roadmap.md) · [L'état courant](../pilotage/en-cours.md) · [Le backlog](../pilotage/backlog/index.md)
- Les fiches : [`B1.5`](../pilotage/backlog/B1.5-prose-scientifique.md) · [`B10.3`](../pilotage/backlog/B10.3-raisonnement-z.md) · [`B11.10`](../pilotage/backlog/B11.10-cartes-ambiguites.md) · [`B12.10`](../pilotage/backlog/B12.10-pipeline-m1-m4-m8.md)
- [Le banc externe](../theorie/glossaire/entrees/banc-externe.md) · [Le protocole sémantique](../theorie/protocole-semantique.md)
