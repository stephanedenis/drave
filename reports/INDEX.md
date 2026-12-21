# Index des fiches de reports/

> **Généré** par `tools/index_reports.py` — **1267 fiches**. Les fichiers
> d'infrastructure (`README.md`, `INDEX.md`, `historique-*`) sont exclus du tableau ;
> la page d'état, elle, compte tous les `.md` de `reports/`.

| fiche | titre |
|---|---|
| [07-mesures-couche-commune.md](07-mesures-couche-commune.md) | 7. Les modèles alternatifs pour l'entrée et la sortie — vers une couche commune |
| [aiguille-30b.md](aiguille-30b.md) | aiguille v2 — /home/stephane/Data13TB/stephane/modeles/gguf/Qwen3-30B-A3B-Instruct-2507-Q4_K_M.gguf |
| [aiguille-gpt-oss.md](aiguille-gpt-oss.md) | aiguille v2 — /home/stephane/Data13TB/stephane/modeles/gguf/gpt-oss-120b-MXFP4.gguf |
| [alignement-verne.md](alignement-verne.md) | Alignement phrase à phrase — *Le Tour du monde en quatre-vingts jours* (français → anglais) |
| [bilan-b11.md](bilan-b11.md) | Bilan B11 — ce qui tient, ce qui ne tient pas |
| [bilan-multi-materiel.md](bilan-multi-materiel.md) | Bilan multi-matériel — CPU, FPGA, GPU |
| [campagne-benefices.md](campagne-benefices.md) | Campagne 24 h — où Drave est à son meilleur, tâche par tâche |
| [dossier-decisions-2026-12-17.md](dossier-decisions-2026-12-17.md) | Dossier de décisions humaines — point du 2026-12-17 17 h |
| [fiche-modele-natif.md](fiche-modele-natif.md) | Fiche du modèle natif — `drave-n0-rope` (34,3 M) |
| [fiche-nuit-17-10.md](fiche-nuit-17-10.md) | La nuit du 17 au 18 octobre : la couche commune entrée-sortie, de 2 langues à 448 |
| [inventaire-donnees-entrainement.md](inventaire-donnees-entrainement.md) | L'inventaire local des données pour l'entraînement |
| [inventaire-panini-v14.md](inventaire-panini-v14.md) | Inventaire Panini V14 — 26 signatures B1 et 21 langues du corpus commun |
| [note-panini-334.md](note-panini-334.md) | Note pour Panini/NIPADA — le §334 : votre loi reproduite, votre β époque non, et pourquoi |
| [palier1-critere-v4.md](palier1-critere-v4.md) | N — critère du palier 1 **v4** (proposition pré-enregistrée) : génération q28 conforme sur les données v3, porte N2 non atteinte (2,6835 vs 2,5, manque 0,1835) |
| [paquet-r44-verite-humaine.md](paquet-r44-verite-humaine.md) | R4.4 — Paquet de vérité humaine des scans réels |
| [rapport-0x2840-global.md](rapport-0x2840-global.md) | `0x2840` est global : 6 lectures identiques (2 canaux × 3 offsets) |
| [rapport-0x2840-introuvable.md](rapport-0x2840-introuvable.md) | `0x2840` introuvable dans le RTL (valeur interne du PMA) |
| [rapport-0x2840.md](rapport-0x2840.md) | `0x2840` = bits 6, 11, 13 — la PLL n'est pas verrouillée (bits 2/3 = 0) |
| [rapport-100g.md](rapport-100g.md) | Le contrôleur du 100G est identique — `0x104` n'est pas un bug du 40G |
| [rapport-100m-30k.md](rapport-100m-30k.md) | Le 100 M à 30 000 pas — le run de nuit |
| [rapport-100m-palier1.md](rapport-100m-palier1.md) | Le 100 M sur le palier 1 (3,44 Go) — le test de la donnée |
| [rapport-150m-lr.md](rapport-150m-lr.md) | Le 150 M : à lr 3e-4 le palier ne casse pas, à 1e-4 il casse vers 1 550 pas |
| [rapport-150m-nuit.md](rapport-150m-nuit.md) | Le palier 1 : deux 142 M, deux corpus, 110 000 pas — v1 garde la PPL, v2 gagne l'échantillonnage |
| [rapport-32b-couche-confondant.md](rapport-32b-couche-confondant.md) | Le 32 B : le pont à 0,49 — et le confondant de la couche relative |
| [rapport-732147.md](rapport-732147.md) | La page 732147 redirige vers `corpredirect` (anti-bot Intel) |
| [rapport-8bits.md](rapport-8bits.md) | Drave — 8 bits : la perfection est-elle atteignable ? |
| [rapport-a2.6-bande-experts.md](rapport-a2.6-bande-experts.md) | A2.6 — la bande des experts : 7,0 Go/s à 8 fils, saturation à 8, PPL 37,2013 invariante |
| [rapport-a2.6-branchement.md](rapport-a2.6-branchement.md) | A2.6 — la règle des experts est branchée (trace sous opt-in) : 1,10 Go/jeton, 6,99 Go/s, 156,9 ms → VRAM |
| [rapport-a2.6-reconnaissance.md](rapport-a2.6-reconnaissance.md) | A2.6 — reconnaissance : les experts et la tête du moteur |
| [rapport-a2.6-tete-q8.md](rapport-a2.6-tete-q8.md) | A2.6 — la tête Q8_0/Q6_K entre dans la règle, à perte nulle |
| [rapport-a26-bilan.md](rapport-a26-bilan.md) | A2.6 — l'ordonnanceur est partiel : le générique et le KV sont faits, la tête est refusée, les experts bloqués |
| [rapport-a26-lot-disque.md](rapport-a26-lot-disque.md) | A2.6 / A8.3 — le lot sur le disque : il accélère le calcul, il ne divise pas les lectures |
| [rapport-a6.2-flux-int6.md](rapport-a6.2-flux-int6.md) | A6.2 — flux d'experts quantifié par groupes (int6/int4) : porte ÷10 vs top-2 **ATTEINTE** par int4 G=32 |
| [rapport-a6.2-flux-quant.md](rapport-a6.2-flux-quant.md) | A6.2 — flux d'experts quantifié (f16/int8/int2) : ÷8 vs top-2 (non ÷10), ÷32 vs dense (÷10 atteint) |
| [rapport-a6.2-hc.md](rapport-a6.2-hc.md) | A6.2 — le flux HC de DeepSeek-V4.1 : **1 638 400 valeurs par jeton**, 800 Mio par passe de 128 (dérivé, sans trace moteur) |
| [rapport-a6.2-int4-alpha.md](rapport-a6.2-int4-alpha.md) | A6.2 — Compromis par alpha fixe de clipping int4 groupé G=32 : négatif (trade-off EN/FR) |
| [rapport-a6.2-int4-calibration.md](rapport-a6.2-int4-calibration.md) | A6.2 — Calibration des échelles int4 groupé G=32 : gain EN, perte FR (croisement de corpus) |
| [rapport-a6.2-int4-graine-reelle.md](rapport-a6.2-int4-graine-reelle.md) | A6.2 — int4 groupé G=32 à la graine réelle (politique à init aléatoire, seeds 0/1/2) : porte **ATTEINTE 3/3** |
| [rapport-a6.2-int4-robustesse-en2.md](rapport-a6.2-int4-robustesse-en2.md) | A6.2 — robustesse int4 groupé G=32 : NÉGATIF qualité sur `wikitext2_test.txt` et `corpus_en.txt` |
| [rapport-a6.2-int4-robustesse.md](rapport-a6.2-int4-robustesse.md) | A6.2 — robustesse de int4 groupé G=32 : porte tenue sur A (graine 7), négatif nommé sur B (corpus FR) |
| [rapport-a6.2-latence.md](rapport-a6.2-latence.md) | A6.2 — latence réelle des régimes de flux (petit MoE, CPU) : le flux d'octets n'est pas corrélé au temps ici |
| [rapport-a6.2-politique-quantifiee.md](rapport-a6.2-politique-quantifiee.md) | A6.2 — Politique apprise top-1 réentraînée sur modèle quantifié int4 G=32 : positif conjoint EN+FR (gain faible) |
| [rapport-a6.2-residence.md](rapport-a6.2-residence.md) | A6.2 — le MoE lit son modèle entier par passe, et ni le lot ni un cache RAM de 4 Go ne divisent ces lectures |
| [rapport-a6.2-routage-appris.md](rapport-a6.2-routage-appris.md) | A6.2 — routage appris avec le coût de flux : ÷2 d'experts routés au mieux sur le petit MoE local, pas de run 30B |
| [rapport-a80-audit-final.md](rapport-a80-audit-final.md) | A8.0 — audit final : 19/33, les 14 restantes classées |
| [rapport-a80-indice-qualifie.md](rapport-a80-indice-qualifie.md) | A8.0 — `porte-indice` : rouge structurelle qualifiée |
| [rapport-a80-melange-qualifie.md](rapport-a80-melange-qualifie.md) | A8.0 — `porte-melange` : la rouge est qualifiée, pas maquillée |
| [rapport-a80-pannes-ppl.md](rapport-a80-pannes-ppl.md) | A8.0 — `porte-pannes` épingle la PPL nominale : 33,0156 |
| [rapport-a80-porte-adaptateur.md](rapport-a80-porte-adaptateur.md) | A8.0 — `porte-adaptateur-sortie` épingle ses PPL : 17,4315 / 2 687 292,8165 |
| [rapport-a80-porte-budget.md](rapport-a80-porte-budget.md) | A8.0 — `porte-budget` épingle sa PPL : 111,9225 |
| [rapport-a80-porte-bus-socket.md](rapport-a80-porte-bus-socket.md) | A8.0 — `porte-bus-socket` épingle la référence et les trois régimes : 113,0068 / 148,7080 / 42,3176 / 148,9144 |
| [rapport-a80-porte-bus.md](rapport-a80-porte-bus.md) | A8.0 — `porte-bus` épingle le bus et le relais : 64,1160 / 59,0790 / 66,0379 |
| [rapport-a80-porte-c4-retard.md](rapport-a80-porte-c4-retard.md) | A8.0 — `porte-c4-retard` épingle la PPL du retard : 14,6496 → 9 277,9771 |
| [rapport-a80-porte-consolidation.md](rapport-a80-porte-consolidation.md) | A8.0 — `porte-consolidation` épingle la PPL de base : 17,4268 |
| [rapport-a80-porte-cycle-c2.md](rapport-a80-porte-cycle-c2.md) | A8.0 — `porte-cycle-c2` épingle la PPL de référence : 14,6496 |
| [rapport-a80-porte-delais.md](rapport-a80-porte-delais.md) | A8.0 — `porte-delais` épingle la PPL : 59,0790 à 0 et 50 ms |
| [rapport-a80-porte-flux.md](rapport-a80-porte-flux.md) | A8.0 — `porte-flux` épingle ses PPL : 61,9920 / 60,8135 |
| [rapport-a80-porte-fusion.md](rapport-a80-porte-fusion.md) | A8.0 — `porte-fusion` épingle sa PPL répartie : 113,0068 |
| [rapport-a80-porte-gain.md](rapport-a80-porte-gain.md) | A8.0 — `porte-gain` épingle la courbe du gain FFN |
| [rapport-a80-porte-pont.md](rapport-a80-porte-pont.md) | A8.0 — `porte-pont` épingle sa PPL et sa falaise : 113,0068 / 111,9225, +2,81 % / +25,35 % |
| [rapport-a80-porte-profondeur.md](rapport-a80-porte-profondeur.md) | A8.0 — `porte-profondeur-routee` épingle la PPL pleine profondeur : 14,6496 |
| [rapport-a80-porte-reflexe.md](rapport-a80-porte-reflexe.md) | A8.0 — `porte-reflexe` épingle la PPL du chemin tronqué : 11 163 272,0495 |
| [rapport-a80-porte-reparti.md](rapport-a80-porte-reparti.md) | A8.0 — `porte-reparti-moteur` épingle sa PPL : 9,1748 |
| [rapport-a80-porte-topologie.md](rapport-a80-porte-topologie.md) | A8.0 — `porte-topologie` épingle ses PPL : 17,4702 / 30,4363 / 42,5477 |
| [rapport-a80-porte-trace.md](rapport-a80-porte-trace.md) | A8.0 — `porte-trace` épingle sa PPL répartie : 59,0790 |
| [rapport-a80-portes-ppl.md](rapport-a80-portes-ppl.md) | A8.0 — 0 porte sur 33 n'épingle une PPL |
| [rapport-a83-defaut.md](rapport-a83-defaut.md) | A8.3 — le défaut place+perte n'est pas neutre : les portes épinglées bougent de −5,9 % à +19,5 % |
| [rapport-a83a-coupe.md](rapport-a83a-coupe.md) | A8.3a — `porte-coupe` : le régime 1 % écrase la variance du point de coupe |
| [rapport-a83a-flux.md](rapport-a83a-flux.md) | A8.3a — `porte-flux` : le régime 1 % a ses propres références |
| [rapport-a83a-pont.md](rapport-a83a-pont.md) | A8.3a — `porte-pont` : le régime 1 % change la falaise |
| [rapport-a83b-decision.md](rapport-a83b-decision.md) | A8.3b/c — décision : le défaut reste opt-in, la cause est le chemin lot |
| [rapport-a83b-lot.md](rapport-a83b-lot.md) | A8.3b.1 — le signe du mélange vient du **chemin lot**, pas de la taille de lot |
| [rapport-a83b-regimes.md](rapport-a83b-regimes.md) | A8.3b — les trois régimes de KV : le mélange tardif est meilleur que le f32, l'int8 partout est pire |
| [rapport-a83c-ctx.md](rapport-a83c-ctx.md) | A8.3c.1 — le signe du mélange ne dépend pas de la taille du contexte |
| [rapport-a83c-lot.md](rapport-a83c-lot.md) | A8.3c — le lot n'est pas neutre : la « non-monotonie » du KV était un effet de chemin |
| [rapport-a83d-lot-threads.md](rapport-a83d-lot-threads.md) | A8.3d — le lot n'est pas les threads : l'écart de 1,90 % survit à 1 thread |
| [rapport-a83e-lot.md](rapport-a83e-lot.md) | A8.3e — le lot est aligné sur le jeton : l'écart de 1,90 % venait de deux différences de chemin |
| [rapport-adaptateur-v14-mots.md](rapport-adaptateur-v14-mots.md) | N6.6f — Adaptateur fins-de-mots natif → 14 degrés (pièce n°2) |
| [rapport-address-map-doc.md](rapport-address-map-doc.md) | Documentation externe : « TX PHY Address Map » (Intel 732147) |
| [rapport-adresse-mif.md](rapport-adresse-mif.md) | Carte d'adresses du contrôleur : le MIF est le slot 7 (0x38) |
| [rapport-agent-local-qwen3.md](rapport-agent-local-qwen3.md) | L'agent local — Qwen3-30B-A3B pilote DSH : 5/5 outils, 3,2× plus vite que la frontière |
| [rapport-agent-local-windows.md](rapport-agent-local-windows.md) | Le client Windows — le TUI DSH sur la LAN, le modèle sur Hauru |
| [rapport-aiguille-topk.md](rapport-aiguille-topk.md) | Rapport — l'attention creuse perd-elle l'information ? (aiguille × `--attn-topk`) |
| [rapport-aiguille.md](rapport-aiguille.md) | L'aiguille dans la botte de foin : où en est la mesure de qualité |
| [rapport-alerte-ppl-73m.md](rapport-alerte-ppl-73m.md) | Alerte — le point de contrôle 30 k du 73 M ne reproduit pas son `ppl_val` (2,9406 annoncé, 38,72 remesuré, deux moteurs) |
| [rapport-analyse-flux.md](rapport-analyse-flux.md) | Analyse du flux, couche par couche |
| [rapport-anneau.md](rapport-anneau.md) | L'anneau est bouclé : n5 P1 → n1 P1 |
| [rapport-annotation-independante.md](rapport-annotation-independante.md) | Contrôle indépendant de la convention d'attachement — 20 segments annotés à la main |
| [rapport-anti-boucle.md](rapport-anti-boucle.md) | L'anti-boucle du moteur de pensée — mesurée, pas promise |
| [rapport-architecture-memoire.md](rapport-architecture-memoire.md) | Rapport — architecture mémoire : ce qui va en VRAM, en RAM, et sur le disque |
| [rapport-archive.md](rapport-archive.md) | L'archive web renvoie 429 (Too Many Requests) — la doc externe est bloquée partout |
| [rapport-atomes-niveaux.md](rapport-atomes-niveaux.md) | Table de correspondance — 14 atomes de Panini et 8 niveaux de Drave |
| [rapport-atomes-prediction.md](rapport-atomes-prediction.md) | B2 — Les 14 atomes prédisent-ils les niveaux de Drave ? Le style de surface, oui ; POS, syntagmes et attachement, non |
| [rapport-attention-creuse.md](rapport-attention-creuse.md) | Attention creuse — le trou se referme, et par le haut |
| [rapport-attribution-kv.md](rapport-attribution-kv.md) | Phase 1.4 — l'écart du cache KV int8 est ENTIÈREMENT dû aux clés |
| [rapport-audit-attachement.md](rapport-audit-attachement.md) | Audit de reproductibilité — l'attachement du bloc linguistique (B13) |
| [rapport-audit-r1r3.md](rapport-audit-r1r3.md) | Audit R1/R2/R3 — les chiffres rejouent, l'attribution des règles ne rejoue pas |
| [rapport-audit-v10.md](rapport-audit-v10.md) | Audit v10 — les chiffres rejouent, l'attribution des corrections ne rejoue pas |
| [rapport-audit-v2.md](rapport-audit-v2.md) | Audit B13 — l'attachement v2 : 43 valeurs rejouées, 2 arrondis, 1 erreur de prose (46 → 45), 8 docstrings de portes périmées |
| [rapport-audit-v7.md](rapport-audit-v7.md) | Audit v7 — 195/196 sur les deux golds, mais cinq valeurs de qualité sont gelées |
| [rapport-autotest-parallele.md](rapport-autotest-parallele.md) | B13 — la vérification parallèle : 183/183 en 1 min 54 (×2,4) |
| [rapport-b10-contraste.md](rapport-b10-contraste.md) | B10 — le terme contrastif ne fait pas lire `z` : 32,6 de chrF (inchangé), écart `z` 1,5 (contre 2,6) |
| [rapport-b10-decodeur-mots.md](rapport-b10-decodeur-mots.md) | B10 — le décodeur au niveau du mot : 32,5 de chrF (plancher 33,7), mais le `z` ne porte que 2,6 points |
| [rapport-b10-mots-jw.md](rapport-b10-mots-jw.md) | B10 — le décodeur mot sur JW : 26,7 contre un plancher de 17,1 (+9,5), mais le `z` ne porte que 1,9 point |
| [rapport-b102bis-capacite.md](rapport-b102bis-capacite.md) | B10.2bis — la capacité : 31,77 M contre 9,29 M, le décodeur ne bouge pas |
| [rapport-b102bis-corpus-jw.md](rapport-b102bis-corpus-jw.md) | B10.2bis — le corpus : 139 unités parallèles, 12 langues, et le décodeur ne décolle pas |
| [rapport-b102bis-decodeur.md](rapport-b102bis-decodeur.md) | B10.2bis — l'attention croisée ne décolle pas le décodeur : 16,5 / 11,2 contre un plancher de 38,5 |
| [rapport-b1110-audit.md](rapport-b1110-audit.md) | B11.10a — audit : 4/4 routées, 3/4 lues |
| [rapport-b1110-cartes.md](rapport-b1110-cartes.md) | B11.10 — Cartes et ambiguïtés : le codec lit, le dispatcher devinait |
| [rapport-b1110b-hybride.md](rapport-b1110b-hybride.md) | B11.10b — l’indice de jeu strippé route les quatre ambiguës |
| [rapport-b1110c-case.md](rapport-b1110c-case.md) | B11.10c — `E4` lu comme requête de case : l’hybride passe à 4/4 |
| [rapport-b13-porte-134.md](rapport-b13-porte-134.md) | B13 — la porte est à 134/140 : le 140/140 de 702b368c ne se rejoue pas ; quatre rouges viennent du sous-module S |
| [rapport-b13-porte-138.md](rapport-b13-porte-138.md) | B13 — la porte est à 138/140 : les six attendus du sous-module S 00d2a01 sont fixés ; T132/T133 restent |
| [rapport-b13-porte-140.md](rapport-b13-porte-140.md) | B13 — la porte est à 140/140 : les six attendus du sous-module S 00d2a01 sont fixés ; T132/T133 alignés sur 2/5 (distracteurs r428–r432) |
| [rapport-banc-612.md](rapport-banc-612.md) | Le banc du modèle natif sur le gold gelé (602 phrases) |
| [rapport-banc-generation-100m.md](rapport-banc-generation-100m.md) | N4 — le banc de génération du 100 M : la répétition tombe de 9 à 6, la composition ne vient pas |
| [rapport-banc-generation.md](rapport-banc-generation.md) | Le banc de génération du natif — le modèle a appris les mots, pas la phrase |
| [rapport-banc-rag-contenu.md](rapport-banc-rag-contenu.md) | Le banc RAG à gold de contenu — 25 questions, 3 répétitions, le fait dans le texte (Phase D) |
| [rapport-banc-rag.md](rapport-banc-rag.md) | Le banc RAG à gold — 50 questions, 3 répétitions, la citation contrôlée (Phase D) |
| [rapport-banc-semantique.md](rapport-banc-semantique.md) | Le banc sémantique — les 14 atomes apparient les traductions (N6.8) |
| [rapport-banc-trois-mondes.md](rapport-banc-trois-mondes.md) | Le banc à trois colonnes — les trois mondes mesurés, la composition spécifiée |
| [rapport-base-mesure.md](rapport-base-mesure.md) | Base de mesure : statut + modules par cage sur les quatre cartes |
| [rapport-base-reelle.md](rapport-base-reelle.md) | B13 — la base honnête : `evaluer --reel`, 452 phrases réelles, et ce que le synthétique cachait |
| [rapport-basic-fsm.md](rapport-basic-fsm.md) | La machine d'états du basic_acq : 16 états (verrou → LCH → offset → data) |
| [rapport-basic-map.md](rapport-basic-map.md) | Carte du basic : mutex, LCH, PCH, status/control, offset, data |
| [rapport-basic-readdata.md](rapport-basic-readdata.md) | Le basic renvoie le readdata des interfaces natives (DPRIO, 16 bits) |
| [rapport-bilan-chantier.md](rapport-bilan-chantier.md) | J10.1 — le bilan du chantier : F1 0,7533 → 0,7902, attachement 236 → 238, Panini mesuré et borné |
| [rapport-bilan-exploitable-2.md](rapport-bilan-exploitable-2.md) | V3 — la clôture de la nuit exploitable : les neuf tâches T1–T6 · U1–U3, deux vérifications, 86 portes, le tag `exploitable-2026-11-16` |
| [rapport-bilan-exploitable.md](rapport-bilan-exploitable.md) | T6 — le bilan exploitable : installable, rejouable, mesuré, mais pas encore général |
| [rapport-bilan-final.md](rapport-bilan-final.md) | Bilan final — Drave 0.1.0, 16 novembre 2026 |
| [rapport-bilan-jour-1115.md](rapport-bilan-jour-1115.md) | Le bilan du 15/11 — la semaine 2 en un jour : le tagger décidé, le gold nommé, les rôles séparés |
| [rapport-bilan-natif.md](rapport-bilan-natif.md) | Le bilan du 16/11 — le natif : le diagnostic est tranché |
| [rapport-bilan-nuit.md](rapport-bilan-nuit.md) | Le bilan de la nuit du 14 au 15/11 — le tagger, la base honnête, la phase C/B |
| [rapport-bilan-semaine.md](rapport-bilan-semaine.md) | Le bilan de la semaine (07 → 15/11) — le produit gagne 3,7 points, Panini est borné, le harnais tient |
| [rapport-bloc-fonctionnel-drvm.md](rapport-bloc-fonctionnel-drvm.md) | rapport bloc fonctionnel drvm |
| [rapport-bloc-fonctionnel-executable.md](rapport-bloc-fonctionnel-executable.md) | rapport bloc fonctionnel executable |
| [rapport-bloc-fonctionnel-modele-complet.md](rapport-bloc-fonctionnel-modele-complet.md) | P0 — intégration `Native::open` au modèle complet : variante `b0` à FFN fonctionnel dense, logits Rust vs Python à 9,5e-6 |
| [rapport-bloc-fonctionnel-moteur.md](rapport-bloc-fonctionnel-moteur.md) | rapport bloc fonctionnel moteur |
| [rapport-bloc-fonctionnel-porte-natif.md](rapport-bloc-fonctionnel-porte-natif.md) | P0 — profil `natif` événementiel et porte shell `porte-bloc-fonctionnel` (P1–P6) : équivalence bit à bit, 115 portes |
| [rapport-bloc-linguistique.md](rapport-bloc-linguistique.md) | Le bloc linguistique — 398 langues au niveau langue, un contrat pour l'heuristique et le neuronal |
| [rapport-bloc-preuve.md](rapport-bloc-preuve.md) | Le bloc `preuve` — le monde mathématique a son contrat |
| [rapport-boucle-raisonnement.md](rapport-boucle-raisonnement.md) | 27 h dans deux pas de raisonnement — la boucle se paie en délai, pas en jetons |
| [rapport-budget-attention-allocation.md](rapport-budget-attention-allocation.md) | Où dépenser le budget d'attention — uniforme ou sur la moitié des couches ? (second ordre) |
| [rapport-budget-decision.md](rapport-budget-decision.md) | Le budget d'une DÉCISION — deux monnaies, et la métrique du plan n'en voit qu'une |
| [rapport-budget-kimi-k3.md](rapport-budget-kimi-k3.md) | Kimi-K3 Q4 : ce qu'un jeton lit vraiment, et ce que ça impose |
| [rapport-bundle-rdata.md](rapport-bundle-rdata.md) | Le bundle confirme : `native_reconfig_readdata` = `reconfig_from_xcvr[16 bits]` |
| [rapport-busy-fix.md](rapport-busy-fix.md) | DÉBLOCAGE TOTAL : le bit busy est le **bit 8** — le PMA rend enfin `0x2840` ! |
| [rapport-c2-recurrence.md](rapport-c2-recurrence.md) | C2 — la récurrence (boucle sur soi) : la boucle existe, elle est bornée… et elle DÉGRADE la lisibilité |
| [rapport-c4-retard.md](rapport-c4-retard.md) | C4 — le prix d'un état en retard : **×633 pour UN pas**, et ce que ça impose à un ordonnanceur |
| [rapport-c8-echelle.md](rapport-c8-echelle.md) | C8 à l'échelle : la courbe monte encore, mais plus de capacité NUIT — la limite est la donnée |
| [rapport-c8-generalisation.md](rapport-c8-generalisation.md) | C8 — la tête réflexe sur des textes JAMAIS VUS : jusqu'à ×5,7 du modèle complet |
| [rapport-c8-inter-langue.md](rapport-c8-inter-langue.md) | C8 — transfert inter-langue : ce que le corpus multilingue dit vraiment (et le piège du corpus PARALLÈLE) |
| [rapport-c8-peripherie.md](rapport-c8-peripherie.md) | C8 — la périphérie : l'entrée entre, la sortie sort, le délai est exact — mais le modèle ne GARDE pas le signal |
| [rapport-c8-sonde-profondeur.md](rapport-c8-sonde-profondeur.md) | C8 — le réflexe : l'état intermédiaire CONTIENT le prochain jeton, c'est la TÊTE qui ne sait pas le lire |
| [rapport-c8-tete-entrainee.md](rapport-c8-tete-entrainee.md) | C8 — une TÊTE ENTRAÎNÉE pour sa profondeur : ×540 sur la tête empruntée |
| [rapport-c8-transfert-corpus.md](rapport-c8-transfert-corpus.md) | C8 — transfert d'un corpus à un AUTRE : la tête lit quand même l'état (÷1 730) |
| [rapport-c9-echange-experts.md](rapport-c9-echange-experts.md) | C9 sur un modèle routé : échanger les choix d'experts ne transfère RIEN d'utilisable |
| [rapport-c9-lateralite.md](rapport-c9-lateralite.md) | C9 — latéralité : l'échange est exact, il ne crée pas de gain, et il récupère un jumeau dégradé à hauteur de sa moyenne |
| [rapport-cablage-corrige.md](rapport-cablage-corrige.md) | Câblage corrigé : `p6p2` reçoit maintenant **4 voies sur 4** |
| [rapport-cablage-v2.md](rapport-cablage-v2.md) | Câblage v2 : 3/4 voies des deux côtés, même voie 1 éteinte ; 2 JTAG débranchés |
| [rapport-cache-chunker-applique.md](rapport-cache-chunker-applique.md) | B13 — le cache du chunker appliqué : ×139 en chunker, ×1 en défaut (S domine) |
| [rapport-cache-chunker.md](rapport-cache-chunker.md) | Cache du chunker — validation indépendante : ×11,0 à 160 tokens, égalité 612/612 |
| [rapport-cache-experts-vram.md](rapport-cache-experts-vram.md) | Rapport — un cache d'experts en VRAM pour Kimi-K3 : mesuré, et pourquoi c'est non |
| [rapport-calibration-v14.md](rapport-calibration-v14.md) | La tête de calibration V14 — le lexique rend le contrat RSN (degrés, couverture, inconnu, confiance, statut Ł3) |
| [rapport-campagne-parcimonie.md](rapport-campagne-parcimonie.md) | Campagne « parcimonie imposée » — synthèse |
| [rapport-campagne-w2048.md](rapport-campagne-w2048.md) | Campagne W = 2 048 — le code d'adresses tient, la qualité de la parcimonie dépend du régime (et un confondant reste ouvert) |
| [rapport-canaux.md](rapport-canaux.md) | Les bases des canaux physiques (0x258, 0x300, 0x4B0) rendent aussi 0x104 |
| [rapport-capteur-hebbien.md](rapport-capteur-hebbien.md) | Capteur hebbien — apprendre des logs d'activation |
| [rapport-carte-raisonnement-naturel.md](rapport-carte-raisonnement-naturel.md) | La carte du raisonnement naturel : quatre mesures, trois courbes, deux axes |
| [rapport-carte132.md](rapport-carte132.md) | Carte 1-3.2 : même `0x2840` (statut `0xA5A50006`) |
| [rapport-cartes-133-134.md](rapport-cartes-133-134.md) | Cartes 1-3.3 et 1-3.4 : `0x00E01400` (et non `0xA5A5…`) |
| [rapport-cerveau-corrections.md](rapport-cerveau-corrections.md) | Corrections B12 — ce que le stress des sous-agents a changé |
| [rapport-cerveau-modules.md](rapport-cerveau-modules.md) | Rapport — modules cerveau-langage M1–M9 |
| [rapport-chargement-paresseux.md](rapport-chargement-paresseux.md) | Le chargement construisait 2,7 Go de « listes » que personne ne lisait |
| [rapport-chef-v14-3b.md](rapport-chef-v14-3b.md) | N6.3 — le chef `v14` à 7 dhātu : le transfert de langue tient, et il est propre à l'article |
| [rapport-chef-v14-checkpoint.md](rapport-chef-v14-checkpoint.md) | Rapport — chef v14 MLP torch : checkpoint sérialisé et rechargé |
| [rapport-chef-v14-lectures.md](rapport-chef-v14-lectures.md) | La lecture par mots — `z` est la pire des quatre, la fin de mot est la seule significative |
| [rapport-chef-v14-mlp.md](rapport-chef-v14-mlp.md) | Le chef non linéaire — le MLP n'ajoute rien, et sa corrélation est nulle |
| [rapport-chef-v14-mots.md](rapport-chef-v14-mots.md) | Le chef par token — la lecture locale n'ajoute pas, et le MRR ment |
| [rapport-chef-v14.md](rapport-chef-v14.md) | Le chef `v14` — l'état du natif ne bat pas le lexique |
| [rapport-chrono-couches.md](rapport-chrono-couches.md) | A6.2 — le chronomètre par couche : le profil dense est reproductible et plat ; le MoE, le cache d'abord, puis les experts |
| [rapport-ci.md](rapport-ci.md) | Z1 — L'intégration continue : le workflow, la matrice et le contrôle négatif |
| [rapport-cic-v2.md](rapport-cic-v2.md) | B3 — Corpus d'or CIC v2 : le type de Bruijn vérifié, le sha256 rejoué deux fois |
| [rapport-cic-verificateur.md](rapport-cic-verificateur.md) | J12.2 — Le corpus d'or CIC : 42/42 verdicts rejoués par un vérificateur indépendant |
| [rapport-classement-appris.md](rapport-classement-appris.md) | B13 — classement appris des candidats d'attachement : 142/145, mais la règle live est déjà à 137 |
| [rapport-cli-robuste.md](rapport-cli-robuste.md) | T5 — la robustesse de la CLI : `--duree`, cinq codes de sortie, aide des quatre sous-commandes, `--fichier` sans trace |
| [rapport-cloture-chantier.md](rapport-cloture-chantier.md) | J14.1 — la clôture : 84 portes, 81 vertes, 3 rouges nommées, le tag `chantier-2026-11-14` |
| [rapport-cloture-sessions.md](rapport-cloture-sessions.md) | Les sessions — l'audit du 2026-11-22 : 5 mandats clos sur 5, 0 abandonné |
| [rapport-coalescence-flux.md](rapport-coalescence-flux.md) | Coalescence des flux — l'addition avant sortie ne paie que si les adresses sont les mêmes : ÷2 sans perte sur le joint exact, ×5,7 de PPL sur les adresses voisines |
| [rapport-coherence-docs-2.md](rapport-coherence-docs-2.md) | Cohérence des documents avec le code — second passage |
| [rapport-coherence-docs-3.md](rapport-coherence-docs-3.md) | Rapport — cohérence de la documentation, troisième passage |
| [rapport-coherence-docs.md](rapport-coherence-docs.md) | Cohérence des documents avec le code — audit |
| [rapport-coherence-fiches-v7.md](rapport-coherence-fiches-v7.md) | Cohérence des fiches B13 du 2026-11-05 — v2 → v7 |
| [rapport-coherence-fiches-v8.md](rapport-coherence-fiches-v8.md) | Cohérence des fiches B13 du 2026-11-05 — v2 → v8 (état `f908d7b0`) |
| [rapport-coherence-fiches.md](rapport-coherence-fiches.md) | Cohérence des fiches B13 du 2026-11-05 — vérification |
| [rapport-coherence-vision.md](rapport-coherence-vision.md) | Cohérence des `docs/` avec la vision Drave — révision du 02/10 |
| [rapport-coherence.md](rapport-coherence.md) | Cohérence de l'état : les trois sources disent la même chose |
| [rapport-compacite-trace.md](rapport-compacite-trace.md) | Compacité de la trace — le disque paie trois fois le câble |
| [rapport-comparaison.md](rapport-comparaison.md) | Comparaison `0x2840` (reconfig) vs `0x00E01400` (status) : ni ID ni verrou |
| [rapport-composition-sans-perte.md](rapport-composition-sans-perte.md) | B13 — les compositions ne perdent plus : cascade = heuristique (0,8383, 235/236) |
| [rapport-composition-sens.md](rapport-composition-sens.md) | La composition exécutée — un texte traverse les trois mondes |
| [rapport-compteur-experts.md](rapport-compteur-experts.md) | A6.2 — le compteur d'octets des experts : 1,097 Go/jeton **mesuré** (et 0,773 au lot 4) |
| [rapport-connecteur-fpga.md](rapport-connecteur-fpga.md) | Le module du FPGA est de type **fibre attachée** (0x06) ; la NIC a des **SR4 à port MPO** |
| [rapport-connecteurs-carte.md](rapport-connecteurs-carte.md) | Les connecteurs de la carte : **J5 = JTAG**, **J3/CN1 = USB interne/externe**, **U75 = aiguillage** |
| [rapport-consolidation-balayage.md](rapport-consolidation-balayage.md) | Le balayage de la consolidation — un optimum INTÉRIEUR de capacité (rang 4) et de pas (3e-4), qui ne composent PAS |
| [rapport-consolidation-c7.md](rapport-consolidation-c7.md) | C7 — la consolidation : le rejeu met bien l'expérience dans les poids (−16,4 % en domaine, **+1,3 % hors domaine**) |
| [rapport-consolidation-efferente.md](rapport-consolidation-efferente.md) | Consolidation efférente — une liste par destination, sans perte : ÷886 d'adresses (793 958 → 896) et ÷355 d'octets sur le frame de poids, mais 1,7×/9× le frame d'activation quand le destinataire a les poids |
| [rapport-consolidation-structure-partagee.md](rapport-consolidation-structure-partagee.md) | Ce qui se consolide, c'est la STRUCTURE PARTAGÉE — même mémorisation (−22,5 %), transfert −7,4 % ou +1,2 % |
| [rapport-consommation-n1.md](rapport-consommation-n1.md) | Consommation au n1 : `loc=1` — PASS |
| [rapport-contrat-json.md](rapport-contrat-json.md) | T2 — l'API du JSON : candidats d'attachement en objets, rôles normalisés |
| [rapport-contrat-s.md](rapport-contrat-s.md) | B13 — Contrat d'interface L ↔ S : les subordonnées REL/SUB |
| [rapport-convention-gv.md](rapport-convention-gv.md) | B13 — la convention des GV : le sujet hors du GV, F1 0,7549 → 0,7902 |
| [rapport-coordination-a.md](rapport-coordination-a.md) | A — coordination : A6.2 est libre, A8.3b2 est nommée mais hors du graphe |
| [rapport-coordination-n2-v2.md](rapport-coordination-n2-v2.md) | N2 — la commande validée : le canal avec RoPE, et le témoin 3,09 qui ne doit pas bouger |
| [rapport-coordination-n2.md](rapport-coordination-n2.md) | N2 — la coordination du mètre : `--rope` ne suffit pas, il faut le canal |
| [rapport-coordination-r.md](rapport-coordination-r.md) | R — le tagger POS sur le gold 612 : **+8,49 pts**, la règle dit **intégrer** |
| [rapport-coordination-s-v2.md](rapport-coordination-s-v2.md) | S — la page `/` ne sert pas la v7, le service ne tourne pas, et les 11 verdicts sont committés |
| [rapport-coordination-s.md](rapport-coordination-s.md) | S — les 11 verdicts de `/paragraphes` ne sont pas dans git |
| [rapport-corpus-commun.md](rapport-corpus-commun.md) | Corpus commun Panini/NIPADA ↔ Drave — UDHR, article 1 |
| [rapport-corpus-disponibles.md](rapport-corpus-disponibles.md) | Les corpus disponibles — l'inventaire (le 22/11) |
| [rapport-corpus-documents.md](rapport-corpus-documents.md) | Le corpus Documents — 7 496 PDF locaux, 2 992 documents, 845,7 M caractères |
| [rapport-corpus-epingle.md](rapport-corpus-epingle.md) | N — le corpus d'entraînement est épinglé |
| [rapport-corpus-gele.md](rapport-corpus-gele.md) | Le corpus gelé — la dérive des bancs est close |
| [rapport-corpus-palier1.md](rapport-corpus-palier1.md) | Le corpus du palier 1 : les résumés Wikipédia, 3,69 Go à 753 o/ligne |
| [rapport-corpus-pdf.md](rapport-corpus-pdf.md) | Le corpus PDF local — les livres et les cours |
| [rapport-corpus-propre-large.md](rapport-corpus-propre-large.md) | N2 — corpus propre élargi : 29,06 Mo, contamination 0/2 814 en val et en test |
| [rapport-corpus-v2.md](rapport-corpus-v2.md) | Le corpus v2 est promu et épinglé : 6,90 Go dans `data/`, manifeste `9861fb39…` |
| [rapport-corpus-wiki-texte.md](rapport-corpus-wiki-texte.md) | Le texte intégral de Wikipédia — les dix langues |
| [rapport-corpus-wikipedia.md](rapport-corpus-wikipedia.md) | Les corpus Wikipédia par langue |
| [rapport-correction-vjtag.md](rapport-correction-vjtag.md) | Correction : l'horloge 125 MHz est vivante — le « compteur mort » était une erreur de lecture VJTAG |
| [rapport-couche-distante.md](rapport-couche-distante.md) | A7.6 — une couche exécutée à distance : logits identiques au bit près |
| [rapport-couche-int8-canal.md](rapport-couche-int8-canal.md) | A7.8 — int8 par canal : l'argmax tient, le bit non |
| [rapport-couche-int8.md](rapport-couche-int8.md) | A7.7 — int8 sur le hidden : le volume baisse, la fidélité casse |
| [rapport-courbe-r1-r3.md](rapport-courbe-r1-r3.md) | La courbe 3 000 → 53 000 pas : la PPL baisse encore, l'échantillonnage repart au 5e tour, le greedy reste cassé |
| [rapport-cout-chunker.md](rapport-cout-chunker.md) | Coût des règles d'attachement du chunker — O(n²) réel, cache ×12 à 160 tokens |
| [rapport-cout-deux-usages.md](rapport-cout-deux-usages.md) | Le coût des deux usages de DeepSeek — l'agent coûte 1 005× le professeur |
| [rapport-cpu-aer.md](rapport-cpu-aer.md) | Drave — l'architecture « push » (AER) sur CPU |
| [rapport-croisement-push-pull.md](rapport-croisement-push-pull.md) | Croisement push / pull — quand l'architecture événementielle est-elle justifiée ? |
| [rapport-cycle-c2.md](rapport-cycle-c2.md) | C2 — le cycle à deux régions : exact au premier pas, **divergent** ensuite (14,65 → 2 988 en 4 pas) |
| [rapport-cycle-entraine.md](rapport-cycle-entraine.md) | C2 bis — le cycle ENTRAÎNÉ : ×228 au pas 4, mais il dégrade encore (et le moteur le confirme) |
| [rapport-cycle-rapide.md](rapport-cycle-rapide.md) | Le cycle rapide : l'article 1 de l'UDHR dans 399 langues |
| [rapport-data-condition.md](rapport-data-condition.md) | La DATA n'est rendue que si `!busy` **et** mode `READ` — le `0x104` est le statut qui persiste |
| [rapport-decision-par-couche.md](rapport-decision-par-couche.md) | La décision par couche : à 20-56 % de densité, le dense gagne (2 %) ; le push est pour les couches creuses |
| [rapport-decodage-r1.md](rapport-decodage-r1.md) | Le décodage du 73 M à 13 000 pas : top-40 à T=0,5 bat le greedy sur tous les axes |
| [rapport-decoupage-moe.md](rapport-decoupage-moe.md) | Rapport — découpage des MoE en clusters, pour notre mode d'opération |
| [rapport-decoupage-v41.md](rapport-decoupage-v41.md) | Rapport — Le découpage de V4.1 : la couture exacte, et l'instrument innocenté |
| [rapport-decouverte-liste.md](rapport-decouverte-liste.md) | Découverte : la liste `[1,2,3,4,5]` au retour du n5 |
| [rapport-dedup-blocs.md](rapport-dedup-blocs.md) | N — dédoublonner 7,50 Go par blocs : 954 Mio de RSS, 0 bloc écarté, 5,2 % de shingles déjà vus |
| [rapport-dedup-lignes.md](rapport-dedup-lignes.md) | N — dédoublonner 7,50 Go par ligne : 24,7 M lignes retirées, 603 Mo (8,04 %), 1 054 Mio de RSS |
| [rapport-deepseek-v41.md](rapport-deepseek-v41.md) | DeepSeek — tout est passé à V4.1 (`deepseek-flash`), le V4 Pro sorti des configs |
| [rapport-deepseek.md](rapport-deepseek.md) | B9 — DeepSeek pour le langage, GPU pour le modèle natif |
| [rapport-design-H-carte-sorties.md](rapport-design-H-carte-sorties.md) | Dessin H — la carte des points de sortie : la borne monte quand on sort tard, mais le gain atteignable s'effondre |
| [rapport-design-H-profondeur-routee.md](rapport-design-H-profondeur-routee.md) | Dessin H — profondeur routée : la borne de l'oracle vaut ≈ 31 % des jetons, et le chemin court reste derrière le chemin long même là où il est le plus sûr |
| [rapport-design-H-sorties-precoces.md](rapport-design-H-sorties-precoces.md) | Dessin H — les sorties précoces (8 et 4) : la question ouverte est tranchée, et le verdict ne change pas |
| [rapport-dessin-B-poids-creux.md](rapport-dessin-B-poids-creux.md) | Dessin B (poids creux) — le levier reste à trouver : élaguer coûte toujours cher |
| [rapport-deux-ports-2.md](rapport-deux-ports-2.md) | 2 ports, essai 2 : le refclk R5/R6 **fonctionne** ; il manque le contrôleur de reconfig |
| [rapport-deux-ports-3.md](rapport-deux-ports-3.md) | Design 2 ports : **bloqué par l'horloge** — R5/R6 illégaux comme entrée fabric |
| [rapport-deux-ports.md](rapport-deux-ports.md) | Design 2 ports : la génération passe, le fit échoue (refclk B1R + reconfig) |
| [rapport-dev-test-v10.md](rapport-dev-test-v10.md) | B13 — dev/test en v10 : dev 152/152, test 68/68, l'exact est saturé et le split ne bouge plus que par la couverture |
| [rapport-dev-test-v7.md](rapport-dev-test-v7.md) | B13 — dev/test en v7 : dev 133/134, test 62/62, le split tient sur trois découpages |
| [rapport-diagnostic-physique.md](rapport-diagnostic-physique.md) | Diagnostic physique : la fibre passe dans un sens, pas dans l'autre |
| [rapport-dialogue-diabla.md](rapport-dialogue-diabla.md) | Le dialogue réel (DiaBLa) : +40,3 / +44,2 au 1,5 B — mais la référence est une **post-édition**, pas une traduction |
| [rapport-diversite-sources.md](rapport-diversite-sources.md) | La diversité du corpus : les sources ne se laissent pas moissonner (503 Gutenberg, Wikisource à transclusions) |
| [rapport-diversite-wikisource.md](rapport-diversite-wikisource.md) | D — La diversité n'est plus bloquée : Wikisource par les Pages, 4 livres, 3,48 Mo |
| [rapport-donnees-inventaire.md](rapport-donnees-inventaire.md) | L'inventaire des données pour le palier 1 : 1,02 Go épinglés sur 3–6 Go demandés |
| [rapport-dossier-vivant.md](rapport-dossier-vivant.md) | Le dossier vivant — les trois bibliothèques (fini) |
| [rapport-dp4a-sm75.md](rapport-dp4a-sm75.md) | dp4a sur sm_75 : la « mort » était une erreur de mesure, le gain est réel mais petit |
| [rapport-drapeaux-ignores.md](rapport-drapeaux-ignores.md) | Drapeaux et variables « analysés mais jamais appliqués » — audit systématique |
| [rapport-drvm-listes.md](rapport-drvm-listes.md) | Moteur — le FFN natif entre dans DRVM en listes (fichier ÷ 4,05) ; le Rust refuse plutôt que de lire, et la compression après coup coûte +18,6 % de bpb là où la contrainte entraînée coûte +0,30 % |
| [rapport-drvm-n01.md](rapport-drvm-n01.md) | N0.1 — DRVM se lit-il ? Oui, et le payload est enfin vérifié |
| [rapport-drvm-parite.md](rapport-drvm-parite.md) | N0.3b — DRVM ↔ checkpoint : 114/114 tenseurs identiques |
| [rapport-drvm-ppl.md](rapport-drvm-ppl.md) | N0.3b — PPL DRVM ↔ GGUF : 28,7355, puis 59 / 1 076 octets ; close |
| [rapport-drvm-trace.md](rapport-drvm-trace.md) | N0.5 — trace et rejeu DRVM : contenu, logits et rejeu exacts |
| [rapport-e1-e2-connectome-croissance.md](rapport-e1-e2-connectome-croissance.md) | E1 et E2, re-mesurés : le connectome aléatoire coûte 9 % (pas 1 %), et la croissance n'est PAS pire que le hasard |
| [rapport-e2-croissance.md](rapport-e2-croissance.md) | E2 — la croissance locale ne bat pas la structure tirée au hasard (2,3431 contre 2,3215) |
| [rapport-e4-ratio-signes.md](rapport-e4-ratio-signes.md) | E4 (côté ENTRAÎNEMENT) — le ratio de signes cortical ne paie pas : 2,2729 → 2,3838 → 2,5188 |
| [rapport-e40-counter-rate.md](rapport-e40-counter-rate.md) | Le compteur e40 tourne à 125 MHz — le VJTAG alterne statut et compteur |
| [rapport-e40-horloge.md](rapport-e40-horloge.md) | Le compteur du e40 tourne : l'horloge 125 MHz est confirmée vivante dans l'IP |
| [rapport-e5-distillation.md](rapport-e5-distillation.md) | E5 — distiller le cerveau dans le réflexe : l'accord double (28 % → 51 %), et le texte ne suit toujours pas |
| [rapport-e6-poids-lognormaux.md](rapport-e6-poids-lognormaux.md) | E6 — poids log-normaux : les chiffres corrigés, et les trois chiffres RÉTRACTÉS |
| [rapport-e9-homeostasie.md](rapport-e9-homeostasie.md) | E9 — L'HOMÉOSTASIE SYNAPTIQUE : amortir le changement plastique rend la consolidation MEILLEURE des deux côtés |
| [rapport-ecart-natif-nipada.md](rapport-ecart-natif-nipada.md) | L'écart entre le modèle natif Drave et Panini-Nipada — mesuré |
| [rapport-echecs-v2.md](rapport-echecs-v2.md) | B13 — les 8 échecs restants de l'attachement v2 : qualifiés, chiffrés, 5 règles pour 145/145 |
| [rapport-elagage-logs.md](rapport-elagage-logs.md) | A6.3 — l'élagage guidé par les logs : aucun neurone ne s'allume jamais, mais 63 % s'allument à peine |
| [rapport-empaquetage.md](rapport-empaquetage.md) | T1 — l'empaquetage : `pip install -e .`, `drave` hors du dépôt, chemin historique intact |
| [rapport-empreinte-memoire.md](rapport-empreinte-memoire.md) | Rapport — l'empreinte mémoire : ce qui réduit vraiment ce qu'il faut charger |
| [rapport-encodage.md](rapport-encodage.md) | Drave — encodage de structure : éliminer la valeur |
| [rapport-engram-etat.md](rapport-engram-etat.md) | Engram de DeepSeek-V4.1 : ce qui est établi, ce qui manque, et pourquoi on s'arrête là |
| [rapport-eparsite.md](rapport-eparsite.md) | Drave — élagage et approche par événement |
| [rapport-etat-a.md](rapport-etat-a.md) | État du chantier A — le moteur : deux bloqués réels, un faux bloqué, une frontière à requalifier |
| [rapport-etat-final.md](rapport-etat-final.md) | État final : ring 5 validé, lien 40G bloqué, documentation à jour |
| [rapport-etat-n2.md](rapport-etat-n2.md) | N2 — l'état du chantier et de sa porte : inventaire, vérification, proposition |
| [rapport-etat-r.md](rapport-etat-r.md) | État du chantier R — le lecteur : le tagger n'est pas à 0,944 contre 0,85, R1.2-1024 est mesuré, R4.4 attend la vérité humaine |
| [rapport-etat-repo.md](rapport-etat-repo.md) | Le dépôt est propre (hors fichiers pré-modifiés) |
| [rapport-etat-s.md](rapport-etat-s.md) | S — 9/9 paragraphes jugés (19/19), 150 verdicts de banque ; la page `/` sert encore l'ancien arbre plat et la rétro-traduction n'existe pas |
| [rapport-evaluer-langue.md](rapport-evaluer-langue.md) | J11.2 — la mesure par langue : l'anglais devant, mais le gold n'est pas le même |
| [rapport-evaluer-strict.md](rapport-evaluer-strict.md) | V1 — `evaluer --strict` : les quatre modes locaux, la cascade à 86,25 % / 88,91 %, le plancher 0,70 qui mord |
| [rapport-execution-creuse.md](rapport-execution-creuse.md) | Exécution creuse — sur GPU le listé gagne 9 à 32 % à 10 %, sur CPU il perd 2× ; la distribution, elle, divise les octets par 5 |
| [rapport-execution-v41.md](rapport-execution-v41.md) | Rapport — test d'exécution locale de DeepSeek-V4.1-Flash, avec toutes les optimisations |
| [rapport-exemples-rejoues.md](rapport-exemples-rejoues.md) | J11.1 — les cinq exemples rejoués : 4 blocs sur 5 ont bougé, `r035` n'est plus un échec |
| [rapport-exemples-tagger.md](rapport-exemples-tagger.md) | D1 — les exemples `--tagger` et `--reel` : le coût affiché, la base honnête, cinq blocs rejoués |
| [rapport-exemples-v2.md](rapport-exemples-v2.md) | V2 — les cinq exemples rejoués : 3 blocs corrigés par les rôles normalisés, 27/27 cas conformes |
| [rapport-familles-9.md](rapport-familles-9.md) | C3.2c — les 9 familles : 7 sur 9 au-dessus de 30 % |
| [rapport-faq-sommaire.md](rapport-faq-sommaire.md) | E1 — la FAQ dans le sommaire et les liens : 9 ancres, 5 liens, 0 mort |
| [rapport-faq.md](rapport-faq.md) | B13 / D3 — la FAQ du produit : dix questions, dix réponses vérifiées |
| [rapport-fenetre-puits-attention.md](rapport-fenetre-puits-attention.md) | Fenêtre d'attention × puits : jusqu'où la fenêtre est-elle gratuite ? |
| [rapport-fiabilite-produit.md](rapport-fiabilite-produit.md) | Fiabilité du produit hors gold — 0 plantage sur 50 phrases, 4 refus sans JSON, 23/46 textes à chevauchement de syntagmes |
| [rapport-file-taches.md](rapport-file-taches.md) | La file des tâches — inventaire, trois files et ordre pour 09 h 30 → 12 h |
| [rapport-final-bonsai-ternaire.md](rapport-final-bonsai-ternaire.md) | Bonsai ternaire — rapport final : l'entropie est au plancher, le gain est ailleurs |
| [rapport-flou-calibration.md](rapport-flou-calibration.md) | La calibration floue — le degré est une confiance pour la présence, pas pour l'absence |
| [rapport-flux-a6.2.md](rapport-flux-a6.2.md) | A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas |
| [rapport-format-rsn.md](rapport-format-rsn.md) | Le format RSN v0 — le sens devient un fichier qu'on refuse |
| [rapport-fpga-40g-horloge-loopback.md](rapport-fpga-40g-horloge-loopback.md) | Le lien 40G FPGA était bloqué par l'horloge MAC/PCS à 125 MHz — corrigé à 312,5 MHz |
| [rapport-fpga-jtag-4-sur-4.md](rapport-fpga-jtag-4-sur-4.md) | 4/4 JTAG, 4 cartes reprogrammées, 8 cages avec module — le lien NIC reste à 0/2 |
| [rapport-fr-rsn-fermes-fr.md](rapport-fr-rsn-fermes-fr.md) | Mots fermés exclus du contenu français (F8) — F1b sémantique 40,82 → 41,31, T2 FR couverture 57,28 → 67,74 %, hash 3/3 conservé (F1b 1/4 inchangé) |
| [rapport-fr-rsn-gold-bis.md](rapport-fr-rsn-gold-bis.md) | Gold tenu à l'écart et correctif dialogue/liste (F1a-bis) — gold1 89,77 %, gold2 93,33 %, macro F1 95,24–95,93 % |
| [rapport-fr-rsn-gold-quater.md](rapport-fr-rsn-gold-quater.md) | Titres, couvertures et numéraux (F1a-quater) — les 6 golds à 100 % (280/280), gold6 aveugle 34/34, style 93,75 % |
| [rapport-fr-rsn-gold-style.md](rapport-fr-rsn-gold-style.md) | Gold de style élargi (F5) — 28 extraits, 7 dimensions : stricte 78,57 %, acceptable 100 %, top-2 100 %, p 0,001 |
| [rapport-fr-rsn-gold-ter.md](rapport-fr-rsn-gold-ter.md) | Gold structure final (F1a-ter) — 98,86 / 100 / 97,78 / 97,22 % sur 4 golds, 96,88 % sur gold5 aveugle |
| [rapport-fr-rsn-gold.md](rapport-fr-rsn-gold.md) | Gold structure/style fr-RSN (F1a) — structure 87,50 % (macro F1 90,54 %, p 0,001), style 93,75 % (macro F1 96,43 %, p 0,001) |
| [rapport-fr-rsn-lex-en-bis.md](rapport-fr-rsn-lex-en-bis.md) | Morphologie anglaise par défaut (F4-bis) — F2 re-mesuré : sémantique 49,73 (+0,98), couverture 46,84 % (+8,08), hash 3/3 |
| [rapport-fr-rsn-lex-en-derivation.md](rapport-fr-rsn-lex-en-derivation.md) | Dérivation morphologique anglaise (F6) — couverture F2 46,84 → 47,99 %, sémantique 49,73 → 49,82, hash 3/3 ; T2 EN couverture 43,14 → 43,58 %, sémantique 49,11 → 49,14 |
| [rapport-fr-rsn-lex-en.md](rapport-fr-rsn-lex-en.md) | Extension lexicale anglaise (F4) — morphologie : couverture 38,8 → 46,8 %, chrF sémantique +0,98, hash 3/3 ; ridge de caractères : signal faible, non retenu |
| [rapport-fr-rsn-lex-fr-bis.md](rapport-fr-rsn-lex-fr-bis.md) | Morphologie française après F8 (F7-bis) — T2 FR couverture 67,74 → 69,48 %, sémantique 44,09 → 44,14 ; F1b 41,31 → 41,21 et hash UDHR 1/4 → 0/4 → toujours non activée par défaut |
| [rapport-fr-rsn-lex-fr-ter.md](rapport-fr-rsn-lex-fr-ter.md) | Activation de la morphologie française dans T2 FR (F7-ter) — T2 FR couverture 67,74 → 69,48 %, sémantique 44,09 → 44,14, table 120 ; F1b reste à 41,31 |
| [rapport-fr-rsn-lex-fr.md](rapport-fr-rsn-lex-fr.md) | Extension morphologique française opt-in (F7) — T2 FR couverture 57,28 → 58,68 %, sémantique 44,09 → 44,14 ; F1b sémantique 40,82 → 40,67 et hash UDHR perdu → non activée par défaut |
| [rapport-fr-rsn-rendement-bis.md](rapport-fr-rsn-rendement-bis.md) | Cache disque des tables (F9-bis) — total à chaud 4,12 s pour 10 460 paragraphes (×22,5 vs 92,8 s séquentiel à froid), tables 3–4 Ko, égalité stricte conservée |
| [rapport-fr-rsn-rendement-ter.md](rapport-fr-rsn-rendement-ter.md) | Invalidation automatique du cache des tables (F9-ter) — clé version+langue+sha256(code)+sha256(train), écriture atomique ; total à chaud 4,11 s pour 10 460 paragraphes (×22,3 vs séquentiel froid) |
| [rapport-fr-rsn-rendement.md](rapport-fr-rsn-rendement.md) | Rendement T2 parallèle (F9) — évaluation ×11,64–15,45 sur 40 threads, métriques strictement identiques ; construction des tables = 12,8–15,3 s restants |
| [rapport-frontiere-coupe.md](rapport-frontiere-coupe.md) | A6.2 — la coupe coûte ce que coûtent ses couches : 12 + 12 = 24 à 0,4 %, et 3 584 octets de frontière par jeton |
| [rapport-frontieres-integrees.md](rapport-frontieres-integrees.md) | B13 — les frontières de phrase : 32/40 textes faux → 0, et le gold ne bouge pas |
| [rapport-frontieres-phrase.md](rapport-frontieres-phrase.md) | Frontières de phrase — P0-4 du bloc linguistique |
| [rapport-g017.md](rapport-g017.md) | B13 — g017 : l'adverbe final hors de la SUB est rejeté (g017 gagné, r264 et r288 perdus) |
| [rapport-genealogie-deux-faces.md](rapport-genealogie-deux-faces.md) | J3.2 — La généalogie à deux faces : Panini et Glottolog sur le corpus commun |
| [rapport-genres.md](rapport-genres.md) | Le genre se mesure — encyclopédie, livres, documents, cours |
| [rapport-gguf-drvm.md](rapport-gguf-drvm.md) | N0.4 — GGUF ↔ DRVM : aller-retour identique au bit près |
| [rapport-gn-pronom-sujet.md](rapport-gn-pronom-sujet.md) | B13 — le pronom sujet est un GN : F1 0,6519 → 0,7013, attachement préservé |
| [rapport-gold-452.md](rapport-gold-452.md) | W1 — le gold réel 452 : composition, split 402 / H50, sha256 et 10 candidats GP/SUB |
| [rapport-gold-anglais.md](rapport-gold-anglais.md) | B13 — audit du gold anglais : 25 phrases portent une anomalie, 60/94 spans perdus, et la segmentation est la cause |
| [rapport-gold-gp-corrige.md](rapport-gold-gp-corrige.md) | B13 — le gold corrigé : 4 GP retrouvés, exact 226/226, couverture 0,9456 |
| [rapport-gold-reel-50.md](rapport-gold-reel-50.md) | R0.7 / B13 — le gold réel étendu : 50 phrases que l'heuristique rate, et ce qu'elles disent |
| [rapport-gold-split.md](rapport-gold-split.md) | B13 — le gold coupé en dev/test : les gains généralisent (test 0,9815, dev 0,9811) |
| [rapport-gpt-oss-perplexite.md](rapport-gpt-oss-perplexite.md) | Perplexité de gpt-oss : deux bugs réels, une prémisse fausse |
| [rapport-gpu-lot.md](rapport-gpu-lot.md) | Le lot Q8 sur GPU — la tête 2–3× le noyau warp et 14× le CPU ; le noyau reste borné par le calcul |
| [rapport-gpu-scatter-grille.md](rapport-gpu-scatter-grille.md) | P1b — la grille : la banque est un remède à la contention, pas un accélérateur |
| [rapport-gpu-scatter.md](rapport-gpu-scatter.md) | P1 — la dispersion GPU optimisée bat la projection FPGA |
| [rapport-gpu-scores.md](rapport-gpu-scores.md) | Noyau GPU de scores d'attention — le premier des trois du top-k |
| [rapport-gpu-tandem-nvlink.md](rapport-gpu-tandem-nvlink.md) | Le tandem GPU (2 × Quadro RTX 5000, NVLink) : ce qu'il fait, ce qu'il pourrait faire |
| [rapport-gpu-tandem.md](rapport-gpu-tandem.md) | Les deux GPU en tandem NVLink contre le CPU — ce qui se décharge, et à quel prix |
| [rapport-gpu-topk-selection.md](rapport-gpu-topk-selection.md) | Rapport — la sélection top-k et la somme sur GPU (noyaux 2 et 3 du plan) |
| [rapport-gpu-topk-tout.md](rapport-gpu-topk-tout.md) | Le top-k GPU : le noyau fusionné gagne jusqu'à ~64 k clés, la chaîne séparée au-delà |
| [rapport-grammaticalite-100m.md](rapport-grammaticalite-100m.md) | N4 — la grammaticalité du « 100 M » : moins de GV, plus de ciment, un banc piégé par la boucle |
| [rapport-granularite-flux.md](rapport-granularite-flux.md) | Granularité des listes et volume des flux entre unités — mesuré |
| [rapport-grappe-deportee.md](rapport-grappe-deportee.md) | A7.4 — la grappe déportée : le flux ne transporte plus les zéros |
| [rapport-grappe-intra-couche.md](rapport-grappe-intra-couche.md) | A7.3 — la grappe intra-couche : le top-1024 (21 %) rend la même perplexité |
| [rapport-grappe-reseau.md](rapport-grappe-reseau.md) | A7.5 — la grappe sur le réseau : fidélité exacte, 4,44× moins d'octets |
| [rapport-grappes.md](rapport-grappes.md) | Drave — grappes afférentes/efférentes et découpage en sous-modèles |
| [rapport-greffon.md](rapport-greffon.md) | Greffon : plomberie d'apprentissage |
| [rapport-gros-modeles-spikes.md](rapport-gros-modeles-spikes.md) | Les plus gros modèles spike publics — le Nord 1,088B tourne (PPL 458), le 618M fait 266, le 140M 415 ; le SpikeGPT 216M reste le meilleur (201) et le 7B n'a pas de poids |
| [rapport-habituation.md](rapport-habituation.md) | L'habituation (soustraire le passé) n'apporte RIEN — le réseau calcule déjà la différence |
| [rapport-harnais-local.md](rapport-harnais-local.md) | Harnais local hors-ligne — 12 tâches (dont 2 réelles) : oracle 12/12, sans-outil 0/12, Qwen3-0.6B 4/12, Qwen3-30B-A3B 11/12 |
| [rapport-harnais.md](rapport-harnais.md) | Drave — harnais de test : qualité et débit variable |
| [rapport-hauru-local.md](rapport-hauru-local.md) | Je suis sur Hauru : la NIC est locale, `phys_state: Disabled` sur les deux ports |
| [rapport-hc-permutation.md](rapport-hc-permutation.md) | Hyper-connexions de V4-Flash : les 16 connexions sont une PERMUTATION |
| [rapport-hebbien-produits.md](rapport-hebbien-produits.md) | A6.1 — les produits hebbiens n'ajoutent presque rien : +0,0045 de R² |
| [rapport-horloge-125m.md](rapport-horloge-125m.md) | L'horloge 125 MHz est morte : la PCS/MAC est tenue en reset |
| [rapport-hors-ligne-8h.md](rapport-hors-ligne-8h.md) | Fenêtre 8 h — Drave hors-ligne (10:10 → 18:10 EST) : porte + harnais + 30B sous `unshare`, natif R31/N1/N2 en progrès |
| [rapport-hors-ligne-porte.md](rapport-hors-ligne-porte.md) | Porte hors-ligne — preuve sans Internet : sockets interdites, réseau externe bloqué, CLI/Drave/harnais local + Qwen3-0.6B |
| [rapport-hub-vjtag.md](rapport-hub-vjtag.md) | Le hub VJTAG est identique sur 1-3.3 et 1-3.1 (VIR 0-3 = `00/01/04/08`) |
| [rapport-hybride.md](rapport-hybride.md) | Rapport — hybride codec + mémoire, et le contexte |
| [rapport-hypothese-e01400.md](rapport-hypothese-e01400.md) | Hypothèse : `0x00E01400` = la valeur du bus status sur 1-3.3/1-3.4 |
| [rapport-i01-formats.md](rapport-i01-formats.md) | I01 — BlocFormat : 6 formats, miroir 144/144, invariance 24/24, sonde de format au hasard |
| [rapport-i02-actions.md](rapport-i02-actions.md) | I02 — RSN-action : 12 actions, 3 surfaces, parité 12/12, refus 8/8 |
| [rapport-i03-interaction.md](rapport-i03-interaction.md) | I03 — Interaction : 36 demandes, 12 confirmations, clarification et rejeu |
| [rapport-i04-executeur.md](rapport-i04-executeur.md) | I04 — Exécuteur : 10/10 exécutions, effets vérifiés 10/10, idempotence 10/10, annulations 4/4 |
| [rapport-i05-modules.md](rapport-i05-modules.md) | I05 — Modules : 9 modules, routage 9/9, domaines 9/9, substitution 18/18 |
| [rapport-i06-socle.md](rapport-i06-socle.md) | I06 — Socle neutre : fidélité 10/10, déterminisme 10/10, traçabilité 10/10, refus 7/7 |
| [rapport-i07-corpus-interactions.md](rapport-i07-corpus-interactions.md) | I07 — Corpus et sondes : invariance 12/12, sonde format 0,1667 (fuite attrapée 1,0), classe 1,0 → mélangée 0,0 |
| [rapport-i07-robustesse.md](rapport-i07-robustesse.md) | I07 robustesse (A3) — 60 documents, 3 classes, 5 folds : sonde format 0,1667, classe 1,0 → mélangée 0,0 |
| [rapport-i08-promotion.md](rapport-i08-promotion.md) | I08 — Promotion par le fait : `dragon` résorbe 3 patchs, 6/6 ré-encodages fidèles, extension conservatrice, 8/8 refus |
| [rapport-i09-drave-n0.md](rapport-i09-drave-n0.md) | I09 / A301b — `drave-n0` : petit modèle numpy entraîné (MLP 1 couche cachée) |
| [rapport-i09-natifs-multisurfaces.md](rapport-i09-natifs-multisurfaces.md) | I09 — Ports natifs multi-surfaces (partiel) : A/B négatif écrit, classique conservé, φ invariant 12/12 |
| [rapport-i09b-drvm.md](rapport-i09b-drvm.md) | I09b (A2) — DRVM réel en features : A/B négatif (classique 1,0 vs 0,3333 / 0,5 / 0,5) |
| [rapport-i10-interfaces.md](rapport-i10-interfaces.md) | I10 — Interfaces : parité console/API 12/12, refus 4/4, sécurité 15/15, UI sans CDN |
| [rapport-i10b-parite-etendue.md](rapport-i10b-parite-etendue.md) | I10b (A4) — Parité étendue console/API : 27/27 commandes, refus/dépendances 9/9, sécurité 15/15 |
| [rapport-i10c-performance.md](rapport-i10c-performance.md) | I10c — Performance des interfaces du programme I : p50 de 0,005 à 0,490 ms en processus, 1,147/1,392 ms en HTTP local |
| [rapport-i10d-concurrence.md](rapport-i10d-concurrence.md) | I10d — Concurrence HTTP locale : 160/160 commandes, 40 sessions uniques, 40/40 refus, pics max ~1 s |
| [rapport-i10e-securite.md](rapport-i10e-securite.md) | Rapport I10e — audit sécurité (A39) |
| [rapport-i11-cas-usage.md](rapport-i11-cas-usage.md) | I11 — Cas d'usage pilotes : morpion 12/12 sans perte, maths 6/6 + refus 4/4, traduction honnête |
| [rapport-i12-adaptateurs-fichiers.md](rapport-i12-adaptateurs-fichiers.md) | I12 (partiel) — Adaptateurs fichiers et OntoWave : 24 tests, 10/10 objets fidèles, 42 fichiers / 9 304 octets |
| [rapport-i12-adaptateurs.md](rapport-i12-adaptateurs.md) | I12 (partiel) — Réseau, sessions, rôles et persistance : jeton 5/5, quota 4/4, sessions 11/11, multi-utilisateurs 8/8, TLS 3/3, persistance 5/5, sessions persistées 8/8 |
| [rapport-i12-comptes.md](rapport-i12-comptes.md) | Rapport I12 — comptes persistants + administration |
| [rapport-i12-file-execution.md](rapport-i12-file-execution.md) | I12 — File d'exécution durable (A305) |
| [rapport-i12-fuse.md](rapport-i12-fuse.md) | Rapport I12 — adaptateur FUSE noyau minimal (lecture seule) |
| [rapport-i12-parcours.md](rapport-i12-parcours.md) | Rapport I12 — parcours d'intégration de bout en bout (A309) |
| [rapport-i12-tls-mtls.md](rapport-i12-tls-mtls.md) | I12 — TLS : mTLS (CA clients) et révocation CRL (A306) |
| [rapport-i12-verrou-sessions.md](rapport-i12-verrou-sessions.md) | I12/A302 — Verrou inter-processus du magasin de sessions |
| [rapport-i2c-qsfp.md](rapport-i2c-qsfp.md) | Les deux modules QSFP répondent en I2C — les AOC sont présents au bout FPGA |
| [rapport-id-registre.md](rapport-id-registre.md) | `0x2840 & 0x1F = 0` — ce n'est pas un registre ID |
| [rapport-idcode-cartes.md](rapport-idcode-cartes.md) | Les trois cartes répondent le même IDCODE (`0x029070dd`) |
| [rapport-idt-config.md](rapport-idt-config.md) | L'IDT8NxQ001 lit quasi nul : il n'est pas configuré — cohérent avec l'horloge morte |
| [rapport-idt-datasheet.md](rapport-idt-datasheet.md) | La séquence de programmation de l'IDT reste introuvable ; le compteur 125M ne tourne pas |
| [rapport-idt-outils.md](rapport-idt-outils.md) | Aucun outil local pour l'IDT8NxQ001 (seulement le cache Quartus) |
| [rapport-idt-relecture.md](rapport-idt-relecture.md) | Après l'écriture, les registres de l'IDT n'ont pas bougé — NVM vide, écriture non prise |
| [rapport-idt-write.md](rapport-idt-write.md) | Écriture de la config 125 MHz dans l'IDT8NxQ001 : la séquence passe, l'horloge reste morte |
| [rapport-ie-sous-familles.md](rapport-ie-sous-familles.md) | C3.2d — l'indo-européen à 14,7 % est un effet de composition |
| [rapport-illegal.md](rapport-illegal.md) | `ILLEGAL_PHYSICAL_CHNL = 3'b111` (7) — le `0x2840 & 7 = 0`, pas de canal illégal |
| [rapport-impulsions-activation.md](rapport-impulsions-activation.md) | Impulsions d'activation — le taux 8 bits par vecteur passe (26,86 contre 27,52), l'impulsion unique par cycle ne passe pas (N=64 : 2 412), et la désynchronisation est fatale (13 M) |
| [rapport-indices-semantiques-27b.md](rapport-indices-semantiques-27b.md) | Indices sémantiques — la liste afférente est une empreinte de sens, mais elle ne compacte rien |
| [rapport-inference.md](rapport-inference.md) | Inférence complète en Rust — Qwen2.5-0.5B sans GPU, sans BLAS, sans dépendance |
| [rapport-inkling-2-mini.md](rapport-inkling-2-mini.md) | Inkling 2 Mini (Thinking Machines, 20/11/2026) — la boucle, la précision native, et ce que Drave peut en tirer |
| [rapport-inspection-qsd.md](rapport-inspection-qsd.md) | rapport inspection qsd |
| [rapport-integration-traductions-de.md](rapport-integration-traductions-de.md) | D — intégration des 3 traductions allemandes vérifiées dans le corpus Panini |
| [rapport-interlingua-audit.md](rapport-interlingua-audit.md) | Audit I-9 — propriétés des modules Interlingua |
| [rapport-interlingua-contrats.md](rapport-interlingua-contrats.md) | Rapport interlingua — contrats de modules (C2) |
| [rapport-interlingua-corpus-reel.md](rapport-interlingua-corpus-reel.md) | Rapport — C3d : corpus de contenu réel pour l'interlingua |
| [rapport-interlingua-corpus.md](rapport-interlingua-corpus.md) | Rapport — C3c : corpus/gold interlingua enrichi |
| [rapport-interlingua-decodeur-appris.md](rapport-interlingua-decodeur-appris.md) | Rapport — T-3, décodeur sémantique appris v2 (hybride gabarit appris + COPY) |
| [rapport-interlingua-drvm-torch.md](rapport-interlingua-drvm-torch.md) | T-2 — DRVM réel en torch : parité, features natives renforcées, fine-tuning et tête entraînée |
| [rapport-interlingua-gold-reference.md](rapport-interlingua-gold-reference.md) | T-5 — Gold de référence interlingua **non humain** et protocole T15/B13 |
| [rapport-interlingua-modele-natif.md](rapport-interlingua-modele-natif.md) | C4c — baseline modèle natif Interlingua enrichie |
| [rapport-interlingua-modele.md](rapport-interlingua-modele.md) | Rapport — C1b, modèle interlingua neutre typé |
| [rapport-interlingua-panini-hub.md](rapport-interlingua-panini-hub.md) | Rapport — Interlingua C5b/C5c, Panini-FS hub (FUSE + persistance verrouillée) |
| [rapport-interlingua-parcours.md](rapport-interlingua-parcours.md) | I-7 — Parcours intégral des 6 chantiers Interlingua |
| [rapport-interlingua-porte.md](rapport-interlingua-porte.md) | Rapport — porte de conformité Interlingua (I-8) |
| [rapport-interlingua-synthese.md](rapport-interlingua-synthese.md) | Interlingua sémantique Drave/Panini-FS — synthèse des 6 chantiers (vagues 1–10) |
| [rapport-interlingua-torch.md](rapport-interlingua-torch.md) | T-1 — baseline PyTorch GPU pour C4 Interlingua |
| [rapport-interlingua-verification.md](rapport-interlingua-verification.md) | Rapport — C6d/T-4 audit persistant/signé (HMAC, ancre externe, Ed25519 + rotation) et rejeu de la boucle de vérification |
| [rapport-inventaire-panini.md](rapport-inventaire-panini.md) | Inventaire Panini — état daté du 7 novembre 2026 |
| [rapport-inversion-voies.md](rapport-inversion-voies.md) | Inversion des voies : aucun changement ; le driver NIC est propre |
| [rapport-j4-seconds-cadres.md](rapport-j4-seconds-cadres.md) | J4 — les seconds cadres : un second annotateur ne confirme pas l'or de rôles (F1 0,71), et certains désaccords sont les erreurs de l'or |
| [rapport-jeux-symboliques.md](rapport-jeux-symboliques.md) | B5/B6 — les jeux symboliques : 112 surfaces, 100 % au niveau 4, 33/33 paires invariantes |
| [rapport-journee-17-12-autonomie.md](rapport-journee-17-12-autonomie.md) | Journée du 17/12 — synthèse autonome (N, R, D, docs) |
| [rapport-journee-17-12.md](rapport-journee-17-12.md) | Journée du 2026-12-17 — clôture du programme I (I09/I12) et durcissements |
| [rapport-kv-attention.md](rapport-kv-attention.md) | A7.11 — le KV int8 change 2,3 % des argmax d'attention |
| [rapport-kv-cache-fenetre.md](rapport-kv-cache-fenetre.md) | A7.22 — fenêtre f32 glissante : pire que le cache mixte |
| [rapport-kv-cache-int8-128.md](rapport-kv-cache-int8-128.md) | A7.18 — cache KV int8 sur 128 jetons : la divergence commence à 77 |
| [rapport-kv-cache-int8-64.md](rapport-kv-cache-int8-64.md) | A7.17 — cache KV int8 stocké sur 64 jetons : 64/64 identiques |
| [rapport-kv-cache-int8-bloc.md](rapport-kv-cache-int8-bloc.md) | A7.19 — quantification par bloc : pire que par canal |
| [rapport-kv-cache-int8.md](rapport-kv-cache-int8.md) | A7.16 — cache KV int8 réellement stocké : 32/32 jetons identiques |
| [rapport-kv-cache-mixte-128.md](rapport-kv-cache-mixte-128.md) | A7.23 — seuil f32 à 128 : moins bon qu'à 64 |
| [rapport-kv-cache-mixte-256.md](rapport-kv-cache-mixte-256.md) | A7.21 — cache mixte sur 256 jetons : divergence au 237ᵉ |
| [rapport-kv-cache-mixte-32.md](rapport-kv-cache-mixte-32.md) | A7.24 — seuil f32 à 32 : le plus mauvais des trois |
| [rapport-kv-cache-mixte.md](rapport-kv-cache-mixte.md) | A7.20 — cache mixte f32 + int8 : 128/128 jetons identiques |
| [rapport-kv-cache-multi.md](rapport-kv-cache-multi.md) | A7.26 — cache mixte sur 3 prompts : un décrochage à 75 |
| [rapport-kv-cache-seuils.md](rapport-kv-cache-seuils.md) | A7.25 — balayage des seuils f32 : 64 reste le meilleur |
| [rapport-kv-gen-64.md](rapport-kv-gen-64.md) | A7.15 — 64 jetons greedy identiques avec K/V int8 |
| [rapport-kv-gen.md](rapport-kv-gen.md) | A7.14 — génération greedy identique avec K/V int8 |
| [rapport-kv-int8.md](rapport-kv-int8.md) | A7.10 — cache KV en int8 : 4× moins d'octets, erreur 1,5e-2 |
| [rapport-kv-par-couche.md](rapport-kv-par-couche.md) | La quantification du KV par couche : le coût de l'int8 est dans les **premières** couches |
| [rapport-kv-ppl-long.md](rapport-kv-ppl-long.md) | A7.13 — K/V int8 sur 512 jetons : ΔPPL exactement 0 |
| [rapport-kv-ppl.md](rapport-kv-ppl.md) | A7.12 — K/V int8 dans un vrai modèle : ΔPPL −1,2e-6 |
| [rapport-kv-reseau.md](rapport-kv-reseau.md) | A7.9 — le cache KV à distance coûte 24,6 ko par jeton |
| [rapport-l2p.md](rapport-l2p.md) | Bases PMA et table L2P : l'offset `0x22` est une adresse valide du canal 0 |
| [rapport-l4-export.md](rapport-l4-export.md) | Les ports `l4_tx`/`l4_rx` du MAC sont exportés (data path du ring disponible) |
| [rapport-lanes-nic.md](rapport-lanes-nic.md) | La fibre est branchée : le NIC reçoit de la lumière sur 2–3 voies sur 4 |
| [rapport-langues-maitres.md](rapport-langues-maitres.md) | B7/B8 — 71 langues pour les jeux, et les livres des maîtres mesurés |
| [rapport-lch1.md](rapport-lch1.md) | Le canal logique 1 rend aussi `0x2840` — ni offset ni canal ne changent la valeur |
| [rapport-lecteur-multifichiers.md](rapport-lecteur-multifichiers.md) | Rapport — un modèle éclaté se lit comme un seul |
| [rapport-lexique-consolide.md](rapport-lexique-consolide.md) | Le lexique V14 français consolidé — artefact, jeu caché, 5 folds, transfert |
| [rapport-lexique-de.md](rapport-lexique-de.md) | Le lexique FR/DE — deux tentatives, un blocage et un négatif (N6.8) |
| [rapport-lien-coupe.md](rapport-lien-coupe.md) | Contrôle négatif « lien coupé » : PASS |
| [rapport-listes-huffman.md](rapport-listes-huffman.md) | Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale) |
| [rapport-listes-modele-natif.md](rapport-listes-modele-natif.md) | Listes — sur les vrais modèles natifs, le prix ne dépend que de la densité (0,571 b/poids à 10 %) |
| [rapport-livres-paralleles.md](rapport-livres-paralleles.md) | D — Les livres parallèles Wikisource/Gutenberg : inventaire et extraction |
| [rapport-livres-traductions-restantes.md](rapport-livres-traductions-restantes.md) | Traductions restantes de D — 3 œuvres allemandes retrouvées, Dracula FR bloqué |
| [rapport-livres-traductions.md](rapport-livres-traductions.md) | Les traductions anglaises retrouvées — 13 paires de livres parallèles (D) |
| [rapport-localite-activation.md](rapport-localite-activation.md) | Localité d'activation : ce que PowerInfer apporte, et ce qu'on en garde |
| [rapport-localite-poids-27b.md](rapport-localite-poids-27b.md) | Localité et structure des poids — rien dans le bf16, rien à compacter dans le ternaire |
| [rapport-lock-bits.md](rapport-lock-bits.md) | `0x2840` : bit 8 = 0 (lecture valide), bits 2/3 = 0 (PLL non verrouillée) |
| [rapport-lock-confirm.md](rapport-lock-confirm.md) | Le verrou est confirmé par `master_readdata & PHYS_LOCK_GRANTED` — bit 8 de `0x104` |
| [rapport-lock.md](rapport-lock.md) | Séquence du direct/basic : verrou (arbitre + canal) avant offset/data |
| [rapport-logits-gpu-vs-cpu.md](rapport-logits-gpu-vs-cpu.md) | Rapport — pourquoi le déport des projections change (ou non) la perplexité |
| [rapport-loi-frontiere-fenetre.md](rapport-loi-frontiere-fenetre.md) | La frontière de la fenêtre : pas de loi en N, un régime sûr (la moitié des clés) et un régime imprévisible en dessous |
| [rapport-lot-100.md](rapport-lot-100.md) | Le lot de 100 documents — la phase 0 est faite |
| [rapport-m2-secours.md](rapport-m2-secours.md) | B19 — M2 comme secours hors codec : les typos, pas les phrases |
| [rapport-m2-typo.md](rapport-m2-typo.md) | B22 — M2 et les typos : quatre types, un avantage net |
| [rapport-m6-conflit2.md](rapport-m6-conflit2.md) | B26 — le conflit M6 reste à zéro |
| [rapport-m6-moteur.md](rapport-m6-moteur.md) | B27 — un Stroop à réponse motrice reste sans conflit |
| [rapport-m7-frequence.md](rapport-m7-frequence.md) | B16 — M7-bis : la fréquence, pas la neuromodulation |
| [rapport-m8-log-normal.md](rapport-m8-log-normal.md) | M8 — le variant log-normal : CAUSE TROUVÉE (le partage des poids), CORRIGÉE, et le moteur innocenté |
| [rapport-m8-rejeu.md](rapport-m8-rejeu.md) | B25 — le rejeu ne sauve pas M8 |
| [rapport-m9-dose.md](rapport-m9-dose.md) | B21 — M9 par dose : M3 tautologique, M5 +4,25 pts, sham nul |
| [rapport-mac-client-vide.md](rapport-mac-client-vide.md) | Le client **Avalon-ST du MAC** n'est pas connecté (vide de design) |
| [rapport-map-fold-afferent.md](rapport-map-fold-afferent.md) | Map-fold afférent — la consolidation est direction-agnostique (même frame à 0,18 % près) ; le mode est un choix de working set : pull quand S < D, push quand D < S |
| [rapport-map-reconfig.md](rapport-map-reconfig.md) | La carte de reconfiguration : des groupes `{adresse, masque, donnée, 0}` |
| [rapport-materiel-disque-ou-cpu.md](rapport-materiel-disque-ou-cpu.md) | Disque ou CPU ? — ce que la mesure dit d'un deuxième NVMe |
| [rapport-matvec-f32-parallele.md](rapport-matvec-f32-parallele.md) | Rapport — Le produit matrice-vecteur f32 de V4.1 : ×9,34 sur l'attention, sans changer un bit |
| [rapport-memoire-contenu.md](rapport-memoire-contenu.md) | N5-contenu — la mémoire d'un jeton : fragile à 0,5B, portée par la taille à 3B |
| [rapport-memoire-horizon.md](rapport-memoire-horizon.md) | N5-k — l'écho de la mémoire : r 0,89 à un pas, 0,59 à deux, et le LoRA apprend à lire plus loin |
| [rapport-memoire-scala.md](rapport-memoire-scala.md) | N5-k-scala — la taille n'achète pas la mémoire : le gain explique l'horizon gelé, l'horizon appris ne tranche pas |
| [rapport-memoire-travail-n5.md](rapport-memoire-travail-n5.md) | N5 — la mémoire de travail : le réseau ne l'APPREND pas, la structure la donne (+0,96 contre −2,77) |
| [rapport-mgmt-map.md](rapport-mgmt-map.md) | Carte `mgmt_memory_map` : 0-7 = PHY, 32+ = PMA, calibration PDN = 33 |
| [rapport-mif-4addr.md](rapport-mif-4addr.md) | Les quatre premières adresses MIF rendent 0 — le protocole reste à inspecter |
| [rapport-mif-active.md](rapport-mif-active.md) | La MIF est activée (build OK) : lecture de l'adresse 0 → 0 |
| [rapport-mif-disabled.md](rapport-mif-disabled.md) | `enable_mif = 0` : la MIF du contrôleur est désactivée par défaut |
| [rapport-mif-interne.md](rapport-mif-interne.md) | L'UIF est piloté par `reconfig_mgmt_address[2:0]` — le `reconfig_mif_*` est le stream |
| [rapport-mif-path.md](rapport-mif-path.md) | Le chemin MIF est mort : l'écriture du loopback 0x61 n'est pas relue |
| [rapport-mif-protocole.md](rapport-mif-protocole.md) | La MIF est un flux d'enregistrements (SOM/type/data/EOM), pas un espace de registres |
| [rapport-mif-readonly.md](rapport-mif-readonly.md) | La MIF est en lecture seule : deux interfaces distinctes (MIF et UIF) |
| [rapport-mif-sections.md](rapport-mif-sections.md) | Le MIF canal couvre PMA et PCS (dont PCS10G) — une séquence, pas des registres |
| [rapport-mif-tie.md](rapport-mif-tie.md) | Le e40 inclut le QIP de l'IP ; `reconfig_mif_read` est tiré à 0 dans le RTL |
| [rapport-mif-uif.md](rapport-mif-uif.md) | Le chemin MIF réel est l'UIF (offset 12 bits + mode), pas le stream (tiré à 0) |
| [rapport-mif-wrapper.md](rapport-mif-wrapper.md) | Le wrapper du contrôleur confirme : `enable_mif(0)` et ports MIF terminés |
| [rapport-mif-zero.md](rapport-mif-zero.md) | MIF du contrôleur : PLL locked 0, signal detect 0 — le PMA ne verrouille pas |
| [rapport-minimal.md](rapport-minimal.md) | Drave — test de principe : modèle minimal en ternaire / multi-bits |
| [rapport-miroir-blocs.md](rapport-miroir-blocs.md) | Le miroir des trois blocs : 34/34 tableaux, 296/296 modules, 42/42 formules |
| [rapport-mla-experts.md](rapport-mla-experts.md) | Rapport — MLA à rang faible et formats sans noyau : GLM-5.3 et Kimi deviennent calculables |
| [rapport-mode-listes.md](rapport-mode-listes.md) | Drave — « mode listes » : exécuter sans GPU |
| [rapport-mode4-lot-listes.md](rapport-mode4-lot-listes.md) | Mode 4 — le lot en listes : ÷2,3 sur les octets, et ce qu'il coûte |
| [rapport-modele-drave.md](rapport-modele-drave.md) | DÉVELOPPER UN MODÈLE **NATIF DRAVE** — étude, et le plan pour le mesurer |
| [rapport-modele-fr-rsn-en.md](rapport-modele-fr-rsn-en.md) | FR-RSN pack anglais (F2) — même moteur universel, 3 documents complets, complet exact 3/3, sémantique 49,82 |
| [rapport-modele-fr-rsn-v1.md](rapport-modele-fr-rsn-v1.md) | FR-RSN/1 — ponctuation et morphosyntaxe fermée : la réalisation sémantique double (chrF 18,63 → 41,31) |
| [rapport-modele-fr-rsn.md](rapport-modele-fr-rsn.md) | FR-RSN — le modèle linguistique français en logique floue (CPU) : analyse fr→RSN→fr de documents complets |
| [rapport-modele-local.md](rapport-modele-local.md) | Le modèle local 3–7 B — 23/24 pour le 3 B, 123 tok/s (Phase C) |
| [rapport-modele-moteur.md](rapport-modele-moteur.md) | Le modèle produit ici tourne dans Drave — et se découpe |
| [rapport-modele-natif-3-niveaux.md](rapport-modele-natif-3-niveaux.md) | N — le modèle natif à trois niveaux est **fonctionnel** : N1 surface 12/12 + miroir 12/12 & 20/20 + questions 24/24, N2 RSN 5/5 + noyau 18/18, N3 pensée 29/29 dont 4 chaînes multi-sauts, sans surface |
| [rapport-modele-poids-fixe-fpga.md](rapport-modele-poids-fixe-fpga.md) | Modèle neuronal à poids fixe multicouche sur FPGA — faisabilité, budget et conditions |
| [rapport-modele-reel.md](rapport-modele-reel.md) | Drave — le modèle réel expose-t-il ses grappes ? |
| [rapport-module-fpga.md](rapport-module-fpga.md) | Cage QSFP1 du FPGA : un module présent, mais pas un module 40G optique |
| [rapport-module-nic.md](rapport-module-nic.md) | Les modules NIC sont des **QSFP-40G-SR4** : ils émettent, mais ne reçoivent rien |
| [rapport-modules-famille.md](rapport-modules-famille.md) | C3.2b — un module de restitution par famille : l'indo-européen recopie à 100 % |
| [rapport-morcellement-experts.md](rapport-morcellement-experts.md) | Rapport — peut-on « morceler » un modèle ? L'élagage par fréquence, mesuré |
| [rapport-morphologie-verbes.md](rapport-morphologie-verbes.md) | B13 — la morphologie du 1er groupe : `nage` → `nager`, 10 spans retrouvés, couverture 0,9874 |
| [rapport-multicibles.md](rapport-multicibles.md) | Multi-cibles du gold et mesure d'attachement — 43 GP, +2 exact en V2 et V3 |
| [rapport-multilingue.md](rapport-multilingue.md) | B15 — M1 sur 66 langues : invariance et exactitude |
| [rapport-mur-memoire-4bits.md](rapport-mur-memoire-4bits.md) | Le mur mémoire, et ce que les 4 bits achètent vraiment |
| [rapport-n1-40k-20x-16k-seed2.md](rapport-n1-40k-20x-16k-seed2.md) | N1 16k seed2 — 18/61 réel (F1 0,560), externe 53/500 (F1 0,417), nature 45/300 : réplication positive 2 graines |
| [rapport-n1-40k-20x-16k.md](rapport-n1-40k-20x-16k.md) | N1 20× contrôle 16k — réel 19/61 (F1 0,5358), externe 51/500 (F1 0,4058), nature 48/300 : positif, 50 % exact toujours loin |
| [rapport-n1-40k-20x-24k-lr5e6-seed2.md](rapport-n1-40k-20x-24k-lr5e6-seed2.md) | N1 20× 24 000 pas lr 5e-6 seed2 — réel 17/61 F1 0,5671, nature 47/300, externe 58/500, gabarits 199/193 : positif partiel répliqué |
| [rapport-n1-40k-20x-24k-lr5e6.md](rapport-n1-40k-20x-24k-lr5e6.md) | N1 20× 24 000 pas lr 5e-6 — réel 16/61 F1 0,5394, nature 57/300 (19 %, F1 0,4757), externe 59/500, gabarits 199/192 : positif partiel nature/externe/gabarits |
| [rapport-n1-40k-20x-24k.md](rapport-n1-40k-20x-24k.md) | N1 20× 24 000 pas — réel 16/61 (F1 0,5366), nature 48/300 F1 0,4673, externe 55/500 : plateau/négatif sur l'exact réel |
| [rapport-n1-40k-20x-seed2.md](rapport-n1-40k-20x-seed2.md) | N1 20× graine 2 — réplication positive du critère pré-enregistré (14/61, F1 0,5165) |
| [rapport-n1-40k-20x.md](rapport-n1-40k-20x.md) | N1 neural 40k sur corpus naturel plus grand (60 948) — positif pré-enregistré, seuil global non atteint |
| [rapport-n1-40k-48k.md](rapport-n1-40k-48k.md) | N1 neural nat10 — continuation 40k/48k : 14/61 exact réel à 40k, 45/300 littérature à 48k |
| [rapport-n1-40k-seed2.md](rapport-n1-40k-seed2.md) | N1 nat10 40k graine 2 — réplication : 13/61 exact réel, 44/300 littérature, 36/500 externe |
| [rapport-n1-40k-seed3.md](rapport-n1-40k-seed3.md) | N1 nat10 40k graine 3 — réplication à 3 graines : 16/61 exact réel, 45/300 littérature, 39/500 externe |
| [rapport-n1-48k-seed2.md](rapport-n1-48k-seed2.md) | N1 nat10 48k graine 2 — réplication : 12/61 exact réel, 47/300 littérature, 29/500 externe |
| [rapport-n1-48k-seed3.md](rapport-n1-48k-seed3.md) | N1 nat10 48k graine 3 — réplication à 3 graines : 15/61 exact réel, 43/300 littérature, 37/500 externe |
| [rapport-n1-decodage-beam.md](rapport-n1-decodage-beam.md) | Rapport — N1 neural : décodage par beam search RSN1 (largeur 4) |
| [rapport-n1-decodage-roles.md](rapport-n1-decodage-roles.md) | N1 neural — restreindre le décodage aux rôles connus ne gagne pas |
| [rapport-n1-decodage-souschaines.md](rapport-n1-decodage-souschaines.md) | N1 neural — décodage contraint par les sous-chaînes exactes de l'entrée : négatif nommé |
| [rapport-n1-neural-adapter.md](rapport-n1-neural-adapter.md) | N1 neural — adaptateur `N1Neural` avec repli classique, défaut inchangé |
| [rapport-n1-neural-decode.md](rapport-n1-neural-decode.md) | N1 neural — décodage structuré RSN1 : la grammaire sécurise, ne gagne pas |
| [rapport-n1-neural-naturel-10x.md](rapport-n1-neural-naturel-10x.md) | N1 neural sur texte naturel 10× — corpus multi-sources, mélange synthétique et 13/61 réelles |
| [rapport-n1-neural-naturel.md](rapport-n1-neural-naturel.md) | N1 neural sur texte naturel — corpus littéraire, golds réels et critère non atteint |
| [rapport-n1-neural.md](rapport-n1-neural.md) | N1 neural — le natif q28 apprend surface → RSN (nuit 15→16/12) |
| [rapport-n1-surface-v2.md](rapport-n1-surface-v2.md) | N1 — projection neutre de la RSN v1 : la fuite de surface tombe à 0 dans les corps, le miroir sémantique reste **28/64** |
| [rapport-n1-surface.md](rapport-n1-surface.md) | N1 — la surface réelle : encodeur 64/64 déterministe, décodeur 61/64, miroir exact **28/64** (négatif nommé) ; la fuite de surface reste |
| [rapport-n2-200k.md](rapport-n2-200k.md) | N2.ae — 200 000 pas sur le mélange 1 Go : −0,33 en domaine, −1,06 en largeur, et la porte 2,5 à un million de pas |
| [rapport-n2-34m-distille.md](rapport-n2-34m-distille.md) | N2.r — Le 34,3 M distillé : **3,69**, le meilleur modèle de la nuit, et la courbe plate |
| [rapport-n2-3mo-seed2.md](rapport-n2-3mo-seed2.md) | N2 3mo graine 2 + validation appariée — le négatif se reproduit, le split n'explique pas tout |
| [rapport-n2-3mo.md](rapport-n2-3mo.md) | N2 142 M sur sous-corpus apparié 3,24 Mo — négatif nommé, encore plus mauvais |
| [rapport-n2-anglais-34m.md](rapport-n2-anglais-34m.md) | N2.w — L'anglais à 34,3 M distillé : 3,77, et 4,18 à 512 octets |
| [rapport-n2-anglais-distille.md](rapport-n2-anglais-distille.md) | N2.n — La distillation anglaise : 4,42 → 3,94, la chaîne complète sur 204 Mo |
| [rapport-n2-anglais.md](rapport-n2-anglais.md) | N2.m — L'anglais seul : 4,42 sur 204 Mo, et ce que le multilingue coûte (1,6 PPL) |
| [rapport-n2-budget.md](rapport-n2-budget.md) | N2 — le budget paie, les quatre sources coûtent, et la validation n'est pas tenue à l'écart |
| [rapport-n2-canal-34m.md](rapport-n2-canal-34m.md) | N2.z — Le canal à 34,3 M : 4,00 → 3,51, le meilleur modèle de la nuit |
| [rapport-n2-canal-distille.md](rapport-n2-canal-distille.md) | N2.x — La distillation du canal : −0,03 en domaine, +0,24 à 512 octets |
| [rapport-n2-canal-kd-34m.md](rapport-n2-canal-kd-34m.md) | N2.y — Le canal et la distillation ne s'additionnent pas, même à 34,3 M |
| [rapport-n2-canal.md](rapport-n2-canal.md) | N2.l — Le canal de structure : +5 % de PPL, et le même alphabet |
| [rapport-n2-capacite-34m.md](rapport-n2-capacite-34m.md) | N2.p — La capacité à 34,3 M : −0,19 par palier, et le verrou de longueur s'efface |
| [rapport-n2-capacite-reelle.md](rapport-n2-capacite-reelle.md) | N2.j3 — La capacité sur 186 Mo : 21,65 M paie (4,39 → 4,20, et mieux partout) |
| [rapport-n2-capacite.md](rapport-n2-capacite.md) | N2.h5 — La capacité sur le mètre propre : 21,65 M contre 11,47 M |
| [rapport-n2-combine.md](rapport-n2-combine.md) | N2.h4 — Les deux leviers ensemble : lire du français **et** 256 octets |
| [rapport-n2-corpus-1go.md](rapport-n2-corpus-1go.md) | N2.aa — Le corpus de 831 Mo à compute constant : un autre domaine, pas plus de savoir |
| [rapport-n2-corpus-elargi.md](rapport-n2-corpus-elargi.md) | N2.i — Le corpus élargi : 4,84 Mo uniques au lieu de 3,24 |
| [rapport-n2-corpus-reel.md](rapport-n2-corpus-reel.md) | N2.j — Du vrai français : 186 Mo de Wikipédia, et ce que vaut le filtre « non ambigu » |
| [rapport-n2-distillation-native.md](rapport-n2-distillation-native.md) | N2 — La distillation native : le professeur long dans un élève à fenêtre courte |
| [rapport-n2-distillation-reelle.md](rapport-n2-distillation-reelle.md) | N2.j4 — La distillation sur le corpus réel : 4,39 → 3,88, et tout le reste baisse |
| [rapport-n2-distillation.md](rapport-n2-distillation.md) | N2 — la hiérarchie ne paie pas non plus sur le dispositif de distillation |
| [rapport-n2-diversite.md](rapport-n2-diversite.md) | N2.h2 — La diversité française : un modèle de français plutôt qu'un modèle du dépôt |
| [rapport-n2-echantillon.md](rapport-n2-echantillon.md) | N2.s — Ce que le meilleur modèle écrit : du français grammatical, des boucles et des collages |
| [rapport-n2-fenetre-r1.md](rapport-n2-fenetre-r1.md) | N2 → R1 — Ce que la nuit dit à la ligne « fenêtre » |
| [rapport-n2-fenetre.md](rapport-n2-fenetre.md) | N2/R1 — La fenêtre entraînée, de 128 à 1 024 : elle gagne où elle sert, et elle bat 200 000 pas |
| [rapport-n2-hierarchie.md](rapport-n2-hierarchie.md) | N2 — l'état de section ne paie pas : le contrôle étranger fait aussi bien |
| [rapport-n2-large-16k.md](rapport-n2-large-16k.md) | N2 large 16k — net progrès vs 8k, meilleur hors dépôt que la référence, porte 2,5 non atteinte |
| [rapport-n2-large-24k.md](rapport-n2-large-24k.md) | N2 large 24k — val 2,7709 / test 2,7541, progrès vs 16k, test proche de la référence 10 époques, porte 2,5 non atteinte |
| [rapport-n2-large-32k.md](rapport-n2-large-32k.md) | N2 large 32k — val 2,7280 / test 2,7150 : le test bat la référence 10 époques, la val reste au-dessus, porte 2,5 non atteinte |
| [rapport-n2-large-40k.md](rapport-n2-large-40k.md) | N2 large 40k — val 2,7087 / test 2,7068 : progrès vers la référence 10 époques, porte 2,5 manque ~0,21 |
| [rapport-n2-large-48k.md](rapport-n2-large-48k.md) | N2 large 48k — val 2,6898 / test 2,6904 : progrès et split test > val rétabli, référence 10 époques à 0,0063, porte 2,5 manque ~0,19 |
| [rapport-n2-large-diagnostic.md](rapport-n2-large-diagnostic.md) | N2 large — audit du split val/test et sous-corpus apparié 3,24 Mo |
| [rapport-n2-large.md](rapport-n2-large.md) | N2 142 M sur corpus propre élargi — verdict négatif nommé |
| [rapport-n2-longueur-reelle.md](rapport-n2-longueur-reelle.md) | N2.j2 — Positions aléatoires sur 186 Mo : le verrou de longueur tombe encore (÷2,4 à 512) |
| [rapport-n2-longueur.md](rapport-n2-longueur.md) | N2.h3 — Le verrou de longueur : les positions absolues, pas le contexte |
| [rapport-n2-melange.md](rapport-n2-melange.md) | N2.ac — Le mélange des deux corpus : la largeur sans perdre le français |
| [rapport-n2-multilingue-34m-distille.md](rapport-n2-multilingue-34m-distille.md) | N2.v — Le multilingue 34,3 M distillé : 5,58 → 4,79, la distillation paie avec la capacité |
| [rapport-n2-multilingue-34m.md](rapport-n2-multilingue-34m.md) | N2.t — Le multilingue à 34,3 M : 6,68 → 5,89 → 5,58, le rendement décroît |
| [rapport-n2-multilingue-capacite.md](rapport-n2-multilingue-capacite.md) | N2.q — La capacité multilingue : à recette égale, 21,65 M gagne 0,79 |
| [rapport-n2-multilingue-distille.md](rapport-n2-multilingue-distille.md) | N2.o — La distillation multilingue : dix langues s'améliorent, la dilution reste |
| [rapport-n2-multilingue.md](rapport-n2-multilingue.md) | N2.k — Dix langues : la base multilingue paie **0,60 bit/octet** en français et en gagne **0,8 à 3,2** ailleurs |
| [rapport-n2-pas-vs-texte.md](rapport-n2-pas-vs-texte.md) | N2.ab — Plus de pas paie ; plus de texte paie en largeur, pas en français |
| [rapport-n2-plongement-probe.md](rapport-n2-plongement-probe.md) | N2 plongement — probe légère sur les états poolés q28 |
| [rapport-n2-plongement.md](rapport-n2-plongement.md) | N2 plongement neuronal — première mesure bornée (retrieval RSN ↔ espace q28) |
| [rapport-n2-porte-propre-142m.md](rapport-n2-porte-propre-142m.md) | N2 — la porte propre : **2,6835** au 142 M q28, le prior pré-entraîné porte le gain (aléatoire 2,9612, lr 2e-4 2,8170) ; le seuil 2,5 manque de **0,1835** |
| [rapport-n2-porte-propre.md](rapport-n2-porte-propre.md) | N2 — La porte < 2,5 sur le corpus propre, attaquée avec la fenêtre |
| [rapport-n2-production-fenetre.md](rapport-n2-production-fenetre.md) | N2 — La production à fenêtre entraînée (512 / 1 024 / 2 048) et le compute qui va avec |
| [rapport-n2-professeur.md](rapport-n2-professeur.md) | N2.u — Le professeur plus gros ne change presque rien en domaine, mais gagne 0,3 hors domaine |
| [rapport-n2-propre.md](rapport-n2-propre.md) | N2.h1 — Le corpus propre : la validation n'était pas tenue à l'écart, et la porte honnête vaut 3,09 |
| [rapport-n2-r11.md](rapport-n2-r11.md) | R1.1/R1.2 — Les positions relatives ôtent l'explosion, la fenêtre entraînée donne la lecture |
| [rapport-n2-r12-2048.md](rapport-n2-r12-2048.md) | R1.2 — La fenêtre 2 048 et le point d'équilibre : à octets constants, 1 024 gagne ; à pas constants, plus de données gagnent |
| [rapport-n2-ref-1ep.md](rapport-n2-ref-1ep.md) | N2 contrôle volume vs époques — référence ~1 époque : le large bat la référence à époque égale, la référence 10 époques reste devant |
| [rapport-n2-seeds-n5.md](rapport-n2-seeds-n5.md) | N2 142 M, graines 1–5 (n=5) : val **2,6864 ± 0,0039**, test **2,7346 ± 0,0092** — seuil < 2,5 non atteint (manque 0,1864 en val) |
| [rapport-n3-court.md](rapport-n3-court.md) | N3.10 — `court` : le premier profil qui change le coût |
| [rapport-n3-inventaire.md](rapport-n3-inventaire.md) | N3 — l'inventaire exécutable : 17 portes vertes, la fiche de backlog était périmée |
| [rapport-n3-moteurs.md](rapport-n3-moteurs.md) | N3.9 — les deux moteurs rendent le même corps |
| [rapport-n3-route.md](rapport-n3-route.md) | N3.8 — les routes sont exécutées, et leur sémantique est mesurée |
| [rapport-n3-variante.md](rapport-n3-variante.md) | N3.7 — les variantes d'implémentation sont un contrat |
| [rapport-n3.1-etat.md](rapport-n3.1-etat.md) | N3.1 — l’état des opérations natives : une porte composée serait prématurée |
| [rapport-n3.2a-service.md](rapport-n3.2a-service.md) | N3.2a — le service natif répond, et il est déterministe |
| [rapport-n3.2b0-profondeur.md](rapport-n3.2b0-profondeur.md) | N3.2b0 — la profondeur de service est branchée, et le service lisait mal les requêtes |
| [rapport-n3.2b1-seuil.md](rapport-n3.2b1-seuil.md) | N3.2b1 — le service décide par seuil de confiance |
| [rapport-n3.2b2-cache.md](rapport-n3.2b2-cache.md) | N3.2b2 — le saut de calcul est réel, mais il n’est pas gratuit |
| [rapport-n3.3a-routes.md](rapport-n3.3a-routes.md) | N3.3a — le routage/k-WTA du natif est vivant |
| [rapport-n3.3b-sparsite.md](rapport-n3.3b-sparsite.md) | N3.3b — `kwta` et `top_k` agissent séparément |
| [rapport-n3.3c-sparsite-compte.md](rapport-n3.3c-sparsite-compte.md) | N3.3c — le moteur compte les experts et les canaux actifs |
| [rapport-n3.4a-composition.md](rapport-n3.4a-composition.md) | N3.4a — service, profondeur, routage et comptage composés sur les mêmes modèles |
| [rapport-n3.4b-pont.md](rapport-n3.4b-pont.md) | N3.4b — le pont natif agit dans la génération |
| [rapport-n3.4c-placement.md](rapport-n3.4c-placement.md) | N3.4c — le placement natif est une métadonnée, pas un chemin distribué |
| [rapport-n3.4d-couverture.md](rapport-n3.4d-couverture.md) | N3.4d — la couverture N3 par brique est complète, la composition native reste conditionnelle |
| [rapport-n3.5a-deux-regions.md](rapport-n3.5a-deux-regions.md) | N3.5a — le modèle natif coupé en deux régions est bit-exact |
| [rapport-n3.5b-deux-processus.md](rapport-n3.5b-deux-processus.md) | N3.5b — deux processus, frontière par fichier, logits identiques |
| [rapport-n3.5c-reseau.md](rapport-n3.5c-reseau.md) | N3.5c — deux processus, frontière TCP, logits identiques |
| [rapport-n3.5d-refus.md](rapport-n3.5d-refus.md) | N3.5d — l’empreinte du modèle refuse un aval divergent |
| [rapport-n3.5e-generation.md](rapport-n3.5e-generation.md) | N3.5e — la génération est répartie sur deux processus TCP |
| [rapport-n3.5f-positions.md](rapport-n3.5f-positions.md) | N3.5f — la position est vérifiée à chaque pas |
| [rapport-n3.6-service-briques.md](rapport-n3.6-service-briques.md) | N3.6 — le pont, le placement et le seuil composent dans le service |
| [rapport-n4-10-split-regles.md](rapport-n4-10-split-regles.md) | N4.10 — split par règle : **0 transfert zéro-shot** — 2 règles vues → 20/20 et 98/98 sur elles, **0/20 et 0/98** sur les 2 règles tenues |
| [rapport-n4-11-couverture-regles.md](rapport-n4-11-couverture-regles.md) | N4.11 — split par donnée à règles couvertes : 73/80 exact (91,25 %) sur mots tenus |
| [rapport-n4-12-robustesse.md](rapport-n4-12-robustesse.md) | N4.12 — Robustesse de N4.11 : capacité 34 M et stabilité 142 M à 1 200 pas |
| [rapport-n4-13-diacritiques.md](rapport-n4-13-diacritiques.md) | N4.13 — 30 mots accentués ajoutés au train N4.11 : 78/80 exact (97,50 %) sur E80 |
| [rapport-n4-14-seed2.md](rapport-n4-14-seed2.md) | N4.14 — Stabilité au second seed (seed=2) du train N4.13 |
| [rapport-n4-15-multiseed.md](rapport-n4-15-multiseed.md) | N4.15 — Stabilité multi-seed (5 seeds) de N4.13/N4.14 |
| [rapport-n4-16-diacritiques-ile.md](rapport-n4-16-diacritiques-ile.md) | N4.16 — 30 mots accentués variés dont `î` ajoutés au train N4.11 : 76/80 exact (95,00 %), négatif nommé vs N4.13 |
| [rapport-n4-17-multiseed.md](rapport-n4-17-multiseed.md) | N4.17 — Stabilité multi-seed (5 seeds) de N4.16 : NEGATIF_N4_17_SEED_SOUS_64 |
| [rapport-n4-18-variante-1354.md](rapport-n4-18-variante-1354.md) | N4.18 — Variante 1354 paires (+3 formes par mot) : 72/80 exact E80, négatif nommé |
| [rapport-n4-9-regles-analogues.md](rapport-n4-9-regles-analogues.md) | N4.9 — règles analogues : **9/20 exact sur règles inédites** (0/10 crochets, 9/10 trois_fois) contre 0/20 avant ; N4.10 analogie de casse : **0/20** (négatif) |
| [rapport-n4-9-terminateur.md](rapport-n4-9-terminateur.md) | N4.9 — l'arrêt s'apprend : jeton de fin `\n` → **exact 35/40** au 142 M q28 (0/40 sans), 28/40 au 34 M ; les règles inédites restent 0/20 |
| [rapport-n4-consignes-142m.md](rapport-n4-consignes-142m.md) | N4.9 — consignes courtes : 35/40 sur mots tenus au 142 M q28, mais un 34 M pré-entraîné en fait 27–31/40 — le 0/40 de N4.8 venait de l'init (absente) |
| [rapport-n4-dessin-b.md](rapport-n4-dessin-b.md) | N4 — le chemin court entraîné (dessin B) : ÷1,2 à ÷1,9 selon la profondeur, et deux corrections de mesure |
| [rapport-n4-porte-execution.md](rapport-n4-porte-execution.md) | N4 — la porte d'exécution : le chemin court entraîné est mesuré par le MOTEUR (÷1,47 et ÷1,24) |
| [rapport-n6-7-ocr-brut-campagne.md](rapport-n6-7-ocr-brut-campagne.md) | Campagne OCR brut N6.7 — 76 contenus uniques `fra` : 75/76 ok, 1 refus nommé `OCR_VIDE` |
| [rapport-n6-7-ocr-brut.md](rapport-n6-7-ocr-brut.md) | OCR brut de l'échantillon N6.7 — 3 documents fra, 9 pages (limite « texte brut non stocké ») |
| [rapport-n6-7-ocr-fr.md](rapport-n6-7-ocr-fr.md) | Le pont dhātu × V14 sur les textes OCR français — mesuré sur les termes de la campagne et sur les OCR bruts CEGEP (N6.7) |
| [rapport-n6-7-ocr-vide-diagnostic.md](rapport-n6-7-ocr-vide-diagnostic.md) | Diagnostic N6.7 du refus `OCR_VIDE` — id `4167db004ad76d13` : PDF vectoriel sans texte, refus confirmé |
| [rapport-n6-7-pont-campagne-brut.md](rapport-n6-7-pont-campagne-brut.md) | Pont dhātu × V14 sur les 75 textes OCR bruts de la campagne — 0,4753 contre 0,1520 (N6.7) |
| [rapport-natif-exploitable.md](rapport-natif-exploitable.md) | Le modèle natif, que manque-t-il ? — la synthèse honnête (16/11) |
| [rapport-natif-listes-12m.md](rapport-natif-listes-12m.md) | Natif — le préfixe imposé gagne à l'échelle (2,3409 contre 2,3576 après coup et 2,3963 au hasard), mais 10 % de FFN coûte +10,8 % de bpb ; le format ne paie qu'en dessous de ~11 Mo |
| [rapport-natif-numpy.md](rapport-natif-numpy.md) | L'inférence numpy du natif — 4/4 de parité, sans torch |
| [rapport-natif-val-deux-decoupages.md](rapport-natif-val-deux-decoupages.md) | N — la validation change tout : 4,01 ou 4,68 selon le découpage, mêmes poids |
| [rapport-native-21m-20k.md](rapport-native-21m-20k.md) | N2.9 — student 21,63 M sur 20 000 pas : 3,381, toujours derrière 11,47 M |
| [rapport-native-8b-warm.md](rapport-native-8b-warm.md) | N2.29 — 8 blocs réchauffés : 2,866, toujours derrière 2,708 |
| [rapport-native-8b.md](rapport-native-8b.md) | N2.28 — 8 blocs : PPL 4,84, négatif |
| [rapport-native-best-2.md](rapport-native-best-2.md) | N0.15/N4.7 — le meilleur 2,6998, servi par le moteur natif |
| [rapport-native-best-service.md](rapport-native-best-service.md) | N4.5 — le meilleur student derrière le service natif |
| [rapport-native-cache-gain.md](rapport-native-cache-gain.md) | N0.10 — cache KV : 19,25× plus rapide que le forward complet |
| [rapport-native-cache.md](rapport-native-cache.md) | N0.9 — cache KV natif : même sortie, 0,59 s |
| [rapport-native-capacite-egal.md](rapport-native-capacite-egal.md) | N2.5b — capacité à budget égal : 21,63 M bat 11,47 M de 4,1 % |
| [rapport-native-consignes.md](rapport-native-consignes.md) | N4.8 — consignes courtes : 0/40 sur des mots tenus |
| [rapport-native-corpus-multi.md](rapport-native-corpus-multi.md) | N2.6 — corpus diversifié : 49 999 fenêtres, quatre sources |
| [rapport-native-corpus.md](rapport-native-corpus.md) | N2.1 — 50 000 fenêtres pour `drave-n0` |
| [rapport-native-ctx129-2.md](rapport-native-ctx129-2.md) | N2.34 — 129, 10 000 pas de plus : 2,712, pas de gain |
| [rapport-native-ctx129.md](rapport-native-ctx129.md) | N2.33 — contexte 129 : PPL 2,700, nouveau meilleur |
| [rapport-native-ctx130-2.md](rapport-native-ctx130-2.md) | N2.35 — contexte 130 après 129 : PPL 2,715, négatif |
| [rapport-native-ctx130.md](rapport-native-ctx130.md) | N2.32 — contexte 130 : PPL 2,78, encore au-dessus |
| [rapport-native-ctx136.md](rapport-native-ctx136.md) | N2.31 — contexte 136 : PPL 2,974, négatif |
| [rapport-native-ctx160.md](rapport-native-ctx160.md) | N2.30 — curriculum 160 : PPL 3,8, négatif |
| [rapport-native-ctx256.md](rapport-native-ctx256.md) | N2.27 — contexte 256 : chute à 5,7 |
| [rapport-native-distillation-20k.md](rapport-native-distillation-20k.md) | N2.8 — distillation longue : PPL 3,123, encore loin de 2,5 |
| [rapport-native-distillation-20m.md](rapport-native-distillation-20m.md) | N2.5 — un student de 21,6 M distillé : 4,294, pire que 11,5 M |
| [rapport-native-distillation-50k.md](rapport-native-distillation-50k.md) | N2.11 — distillation 50 000 pas : PPL 3,082, plateau |
| [rapport-native-distillation-multi.md](rapport-native-distillation-multi.md) | N2.7 — distillation multi-sources : 9,517, au niveau du professeur |
| [rapport-native-distillation-tetes.md](rapport-native-distillation-tetes.md) | N2.4 — têtes précoces dans la distillation : pas de gain de PPL |
| [rapport-native-distillation.md](rapport-native-distillation.md) | N2.3 — distillation : PPL 3,297 contre 3,465 |
| [rapport-native-forward.md](rapport-native-forward.md) | N0.7 — exécution native DRVM : logits identiques, sans GGUF |
| [rapport-native-generation.md](rapport-native-generation.md) | N4.1 — génération avec `drave-n0` : cohérente 12 octets, puis du bruit |
| [rapport-native-local.md](rapport-native-local.md) | N2.26 — têtes locales : encore une dégradation |
| [rapport-native-n0.md](rapport-native-n0.md) | N1.2 — `drave-n0` : PPL 3,35 sur le corpus français |
| [rapport-native-parite.md](rapport-native-parite.md) | N0.8 — parité native automatisée : 5/5 prompts, écart < 0,0001 |
| [rapport-native-pensee.md](rapport-native-pensee.md) | N1.5 — la pensée contractante de `drave-n0` : λ = 0,709 |
| [rapport-native-plafond.md](rapport-native-plafond.md) | N2 — synthèse : le plafond de 2,708 |
| [rapport-native-pont.md](rapport-native-pont.md) | N1.6 — le pont de région de `drave-n0` : il paie |
| [rapport-native-ppl-2k.md](rapport-native-ppl-2k.md) | N0.14 — PPL native sur 1 996 octets : 54,0379, Python 54,0343 |
| [rapport-native-ppl-corpus.md](rapport-native-ppl-corpus.md) | N0.13 — PPL native sur 1 076 octets : 18,6394, identique à Python |
| [rapport-native-ppl.md](rapport-native-ppl.md) | N0.12 — PPL native de bout en bout : 4,6585, identique à Python |
| [rapport-native-prof10k-2.md](rapport-native-prof10k-2.md) | N2.13 — 20 000 pas de plus avec le professeur 10k : PPL 2,876 |
| [rapport-native-prof10k.md](rapport-native-prof10k.md) | N2.12 — distillation avec le professeur 10k : PPL 2,910 |
| [rapport-native-prof20k-2.md](rapport-native-prof20k-2.md) | N2.16 — 20 000 pas de plus : PPL 2,755, plateau |
| [rapport-native-prof20k-3.md](rapport-native-prof20k-3.md) | N2.17 — 30 000 pas de plus : PPL 2,726 |
| [rapport-native-prof20k-4.md](rapport-native-prof20k-4.md) | N2.18 — 30 000 pas de plus : PPL 2,714 |
| [rapport-native-prof20k-5.md](rapport-native-prof20k-5.md) | N2.19 — 30 000 pas de plus : PPL 2,708 |
| [rapport-native-prof20k-7.md](rapport-native-prof20k-7.md) | N2.24 — professeur 20k, température 4 : encore une dégradation |
| [rapport-native-prof20k-8.md](rapport-native-prof20k-8.md) | N2.25 — lr 1e-6 : encore une dégradation |
| [rapport-native-prof20k.md](rapport-native-prof20k.md) | N2.14 — distillation avec le professeur 20k : PPL 2,787 |
| [rapport-native-prof30k.md](rapport-native-prof30k.md) | N2.21 — professeur 30k, lr 3e-6 : dégradation, arrêté |
| [rapport-native-professeur-10k.md](rapport-native-professeur-10k.md) | N2.10 — professeur français 10 000 pas : 1,073 bit/octet, PPL 2.104 |
| [rapport-native-professeur-20k.md](rapport-native-professeur-20k.md) | N2.15 — professeur 20 000 pas : 0,904 bit/octet, PPL 1.871 |
| [rapport-native-professeur-30k.md](rapport-native-professeur-30k.md) | N2.20 — professeur 30 000 pas : 0,794 bit/octet, PPL 1.734 |
| [rapport-native-professeur.md](rapport-native-professeur.md) | N2.2 — le professeur local : 23,76 M, 1,236 bit/octet |
| [rapport-native-readdata.md](rapport-native-readdata.md) | Le `native_reconfig_readdata` vient du bundle `reconfig_from_xcvr` (PMA) |
| [rapport-native-reflexe.md](rapport-native-reflexe.md) | N1.7 — le réflexe de `drave-n0` : 24 % plus rapide |
| [rapport-native-reproductibilite.md](rapport-native-reproductibilite.md) | La PPL du natif n'est pas reproductible — le 2,40 annoncé ne se retrouve pas |
| [rapport-native-service-auth.md](rapport-native-service-auth.md) | N4.4 — service durci : jeton, taille, n borné |
| [rapport-native-service-rust.md](rapport-native-service-rust.md) | N4.3 — service Rust natif avec cache KV : 611 ms |
| [rapport-native-service.md](rapport-native-service.md) | N4.2 — service local : `drave-n0` derrière HTTP |
| [rapport-native-sft.md](rapport-native-sft.md) | N4.6 — SFT minimal : 24/24 vus, 0/4 tenus |
| [rapport-native-test.md](rapport-native-test.md) | N0.11 — test Rust de la passe avant native |
| [rapport-native-tetes.md](rapport-native-tetes.md) | N1.4 — les têtes précoces de `drave-n0` : 55,2 / 60,9 / 62,1 % |
| [rapport-nettoyage-corpus.md](rapport-nettoyage-corpus.md) | Le corpus nettoyé : 6,874 Go, `]]` à zéro, 40,4 M lignes de contenu — le test à 30 000 pas est lancé |
| [rapport-niah-fragilite.md](rapport-niah-fragilite.md) | Le critère de `porte-indice` ne survit pas à une reconstruction de son entrée |
| [rapport-nic-40g-hauru.md](rapport-nic-40g-hauru.md) | La NIC 2×40G est en place — x8 Gen3, deux ports 40G, aucun lien |
| [rapport-nic-etat-ports.md](rapport-nic-etat-ports.md) | Le NIC ne voit pas le lien : ports admin UP, sans carrier, `phys_state Disabled` |
| [rapport-nli-francais-dur.md](rapport-nli-francais-dur.md) | Le NLI français plus dur que XNLI : DACCORD +26,9, GQNLI +56,7 — et le 1,5 B bat le 3 B |
| [rapport-nuit-21-22.md](rapport-nuit-21-22.md) | La nuit du 21 au 22 novembre — ce qui a été mesuré, écrit, committé |
| [rapport-nuit-autonome-1221.md](rapport-nuit-autonome-1221.md) | Nuit autonome 20/12 19:45 → 21/12 08:00 — P0 natif/porte 115/modèle complet, R31 curriculum/copie, N2 48k (test>val), N1 lr 5e-6 répliqué, 2 passes 115 → 113/2 effectif |
| [rapport-nuit-palier1-110k.md](rapport-nuit-palier1-110k.md) | La nuit du 20-21/11 : le palier 1 à 110 000 pas, et ce que les vals disent vraiment |
| [rapport-nuit-wikibig.md](rapport-nuit-wikibig.md) | La nuit du 19-20/11 : `wiki_big` seul, 110 000 pas — le corpus de 1 Go qui bat le mélange |
| [rapport-ocr-campagne.md](rapport-ocr-campagne.md) | La campagne OCR du dossier vivant — 285 textes sur 1 232 « sans texte » (fini) |
| [rapport-ocr-cegep-64.md](rapport-ocr-cegep-64.md) | D — le corpus CEGEP à 64 documents est contaminé : DOC2 (val) est un quasi-doublon du train |
| [rapport-ocr-cegep.md](rapport-ocr-cegep.md) | Le corpus OCR du CEGEP — 147 scans détectés, 91 uniques, 1 982 pages océrisées |
| [rapport-ocr-pdf-restants.md](rapport-ocr-pdf-restants.md) | D — les 8 `.PDF` restants : 4 documents, 49 pages, 3 doublons — la limite est mesurée |
| [rapport-ocr-pdf.md](rapport-ocr-pdf.md) | Le corpus OCR — les livres scannés, 20 livres, 15,4 M caractères |
| [rapport-ocr-seuil.md](rapport-ocr-seuil.md) | Le seuil des textes courts — 645 documents, 1 909 caractères, aucun au-delà de 48 : garder 50 |
| [rapport-offset-transmis.md](rapport-offset-transmis.md) | L'offset est transmis : `uif_addr_offset` → `uif_addr` → `ctrl_addr` |
| [rapport-offset-width.md](rapport-offset-width.md) | DÉCOUVERTE : `RECONFIG_USER_OFFSET_WIDTH = 5` — l'offset UIF est sur 5 bits ! |
| [rapport-offsets-0x2840.md](rapport-offsets-0x2840.md) | Les offsets `0x00`, `0x04`, `0x08` rendent la même valeur `0x2840` |
| [rapport-offsets-5bits.md](rapport-offsets-5bits.md) | Les offsets 5 bits valides (0x00, 0x08, 0x10) rendent aussi `0x104` |
| [rapport-offsets-same.md](rapport-offsets-same.md) | Offsets distincts (0x00, 0x10, 0x100) → même valeur `0x104` |
| [rapport-operateur-negation.md](rapport-operateur-negation.md) | B4.1 — la négation n'est pas une opération portée par l'état |
| [rapport-optimisations-auto.md](rapport-optimisations-auto.md) | Rapport — détection matérielle et configuration automatique |
| [rapport-optimisations.md](rapport-optimisations.md) | Moteur d'événements Rust — les 4 optimisations, et les 3 pièges |
| [rapport-or-roles-protocole.md](rapport-or-roles-protocole.md) | J4 — L'or de rôles : sept champs, deux codeurs, 144 rôles S, un or permuté |
| [rapport-outillage-index.md](rapport-outillage-index.md) | B13 — l'outillage repris : `index_reports` a une aide, et l'index passe de 625 à 677 fiches |
| [rapport-p0-flux.md](rapport-p0-flux.md) | P0 — Le harnais de flux : compter ce qu'on paie, par provenance |
| [rapport-page-s-mesure.md](rapport-page-s-mesure.md) | La page `/` de S : 369/0 contre 359/99 — la recette, et pourquoi « 0 » n'est pas « zéro verdict » |
| [rapport-palier1-banc.md](rapport-palier1-banc.md) | Le banc du palier 1 — 50 octets sur trois prompts |
| [rapport-palier1-critere-v3.md](rapport-palier1-critere-v3.md) | N — critère palier 1 v3 : **q28 142 M PASSE (2/3 graines)**, 73 M et 34 M refusés (0/3), contrôles refusés |
| [rapport-palier1-critere-v4-confirmation.md](rapport-palier1-critere-v4-confirmation.md) | N — confirmation du critère palier 1 v4 : q28 et 142 M RoPE **refusés en A**, B échoue (2,6835 > 2,5), palier 1 **NON validé** |
| [rapport-palier1-critere.md](rapport-palier1-critere.md) | N — le critère du palier 1 réécrit (v2) : le 142 M q28 échoue d'une seule règle (une boucle de 8 octets), le 73 M de deux, la référence 34 M sur les mots |
| [rapport-palier1-resumes.md](rapport-palier1-resumes.md) | Le palier 1 : les résumés Wikipédia, 3,69 Go — à 20 000 pas, il mène `wiki_big` |
| [rapport-panini-334.md](rapport-panini-334.md) | J12.1 — Le §334 et les 44 œuvres : le retrieval et la prédiction de l'époque vs la filiation |
| [rapport-panini-manifeste.md](rapport-panini-manifeste.md) | W4 — Panini : le manifeste des 26 signatures V14 et le rejeu disponible |
| [rapport-pannes-nommees.md](rapport-pannes-nommees.md) | C11 — la panne du pair est nommée au pas et en octets |
| [rapport-parcimonie-entrainee.md](rapport-parcimonie-entrainee.md) | La parcimonie entraînée — premier banc, et la loi du coût par événement |
| [rapport-parcimonie-imposee.md](rapport-parcimonie-imposee.md) | Parcimonie imposée à l'inférence — la frontière mesurée |
| [rapport-parite-rust.md](rapport-parite-rust.md) | La parité Rust de la porte RSN — les trois briques sont bit-exactes |
| [rapport-partition-integree.md](rapport-partition-integree.md) | B13 — la partition des syntagmes : les alternatives sont étiquetées, les mesures ne bougent pas |
| [rapport-partition-syntagmes.md](rapport-partition-syntagmes.md) | Partition des syntagmes — cartographie, deux options mesurées, recommandation |
| [rapport-passage-a-l-echelle.md](rapport-passage-a-l-echelle.md) | Passer aux gros modèles : ce qui bloque, chiffré |
| [rapport-passe-1611.md](rapport-passe-1611.md) | La passe complète du 16/11 (nuit exploitable) — 84 portes, 81 vertes, 3 rouges nommées |
| [rapport-passe-complete-13-octobre.md](rapport-passe-complete-13-octobre.md) | Deux passes complètes dans la même nuit — et ce qu'elles ont attrapé |
| [rapport-passe-complete-portes.md](rapport-passe-complete-portes.md) | Passe COMPLÈTE des portes : de 22 à 47 portes — et une porte qui était verte en ne mesurant RIEN |
| [rapport-passe-honnetete.md](rapport-passe-honnetete.md) | Passe d'honnêteté — 19 fiches portent « instantané historique », les quatre chiffres dépassés ne se lisent plus comme l'état courant |
| [rapport-passe-k3-disque.md](rapport-passe-k3-disque.md) | Où passe le temps d'une passe Kimi-K3 : le disque, et rien d'autre |
| [rapport-pcml-25.md](rapport-pcml-25.md) | Le 2.5-V PCML ne change rien : `tls = 0` persiste |
| [rapport-pdn.md](rapport-pdn.md) | Adresse 33 (calibration PDN) : aussi `0x00E01400` — le status bus ignore l'adresse |
| [rapport-pensee-absents.md](rapport-pensee-absents.md) | B13 — les absents : 0, les quatre étaient des faux |
| [rapport-pensee-ac3-alphabeta.md](rapport-pensee-ac3-alphabeta.md) | B13 — AC-3 et alpha-bêta : la contrainte propage, le jeu coupe |
| [rapport-pensee-adaptive.md](rapport-pensee-adaptive.md) | B13 — la fenêtre adaptative : v = 0,8, le régime courant |
| [rapport-pensee-aleatoire.md](rapport-pensee-aleatoire.md) | B13 — la porte aléatoire : elle saute à 20 % par pas, la politique réussit 20/20 |
| [rapport-pensee-alternance.md](rapport-pensee-alternance.md) | B13 — les ruptures répétées : 20/20, v = 0,14 |
| [rapport-pensee-anaphore-103.md](rapport-pensee-anaphore-103.md) | B13 — la coréférence à 103 liens : la cible est atteinte |
| [rapport-pensee-anaphore-68.md](rapport-pensee-anaphore-68.md) | B13 — la coréférence à 68 liens : le rôle passe devant |
| [rapport-pensee-anaphore-bilan.md](rapport-pensee-anaphore-bilan.md) | B13 — le bilan de l'anaphore : 27/30, CV 0,847, huit mesures |
| [rapport-pensee-anaphore-chaines.md](rapport-pensee-anaphore-chaines.md) | B13 — les chaînes anaphoriques longues : 7/10, le rôle manque |
| [rapport-pensee-anaphore-corrige.md](rapport-pensee-anaphore-corrige.md) | B13 — l'anaphore corrigée : 12/12 en ignorant les noms des PP |
| [rapport-pensee-anaphore-cv-graines.md](rapport-pensee-anaphore-cv-graines.md) | B13 — la CV sur 20 graines : 0,8467 ± 0,051 |
| [rapport-pensee-anaphore-cv.md](rapport-pensee-anaphore-cv.md) | B13 — la validation croisée : 25/30, le dernier nom généralise |
| [rapport-pensee-anaphore-hybride.md](rapport-pensee-anaphore-hybride.md) | B13 — l'hybride : 24/30, aucune règle simple n'atteint 30/30 |
| [rapport-pensee-anaphore-kappa.md](rapport-pensee-anaphore-kappa.md) | B13 — l'accord entre règles : kappa de −0,16 à 1,0 |
| [rapport-pensee-anaphore-limite.md](rapport-pensee-anaphore-limite.md) | B13 — le plafond du gold : 27/30, quatre règles divergent |
| [rapport-pensee-anaphore-meta.md](rapport-pensee-anaphore-meta.md) | B13 — la méta-règle : 25/30, le vote ne bat pas le dernier nom |
| [rapport-pensee-anaphore-objets.md](rapport-pensee-anaphore-objets.md) | B13 — les pronoms objets : 8/8 |
| [rapport-pensee-anaphore-pieges.md](rapport-pensee-anaphore-pieges.md) | B13 — les pièges d'anaphore : 10/12, la règle naïve échoue sur 2 cas |
| [rapport-pensee-anaphore-pondere.md](rapport-pensee-anaphore-pondere.md) | B13 — le vote pondéré : poids (1,0,0,0), test 7/10 |
| [rapport-pensee-anaphore-roles.md](rapport-pensee-anaphore-roles.md) | B13 — la résolution par rôle : 23/30, complémentaire du dernier nom |
| [rapport-pensee-anaphore-semantique.md](rapport-pensee-anaphore-semantique.md) | B13 — la sémantique des verbes : 23/30, la table ne bat pas le dernier nom |
| [rapport-pensee-anaphore.md](rapport-pensee-anaphore.md) | B13 — l'anaphore : 4/4 liens justes |
| [rapport-pensee-asym.md](rapport-pensee-asym.md) | B13 — la fiabilité asymétrique : 0,9 / 0,5, 20/20 |
| [rapport-pensee-attachement-cible.md](rapport-pensee-attachement-cible.md) | B13 — l'attachement ciblé : l'exact passe de 0,6438 à 0,8082 |
| [rapport-pensee-attachement-parfait.md](rapport-pensee-attachement-parfait.md) | B13 — l'attachement parfait sur les spans prédits : 187/187 (1,0000) |
| [rapport-pensee-attachement-v2.md](rapport-pensee-attachement-v2.md) | B13 — l'attachement v2 : exact 0,8483 → 0,9448, top-k strict 0,6069 → 0,9724 |
| [rapport-pensee-attachement-v3.md](rapport-pensee-attachement-v3.md) | B13 — l'attachement v3 : exact 0,9448 → 0,9724, les noms à 1,0 |
| [rapport-pensee-attachement.md](rapport-pensee-attachement.md) | B13 — l'attachement sur le gold 432 : top1 0,3431, exact 0,0042 |
| [rapport-pensee-audit.md](rapport-pensee-audit.md) | B13 — l'audit des mesures « seule » : 15/15 cohérentes, et un transfert qui manque |
| [rapport-pensee-banc.md](rapport-pensee-banc.md) | B13 — le banc anytime : l'A* atteint le but en 32 nœuds, l'aléatoire n'y arrive pas |
| [rapport-pensee-bayes-appris.md](rapport-pensee-bayes-appris.md) | B13 — la vraisemblance apprise : v = 0,899, 20/20 |
| [rapport-pensee-bayes.md](rapport-pensee-bayes.md) | B13 — la croyance bayésienne : un seul look, 20/20 |
| [rapport-pensee-bayes2.md](rapport-pensee-bayes2.md) | B13 — le bayésien à deux looks : 8,0 pas, 0,99 de confiance |
| [rapport-pensee-bonne-reponse-voisin.md](rapport-pensee-bonne-reponse-voisin.md) | B13 — la bonne réponse, pas le voisin : lien auto 2/5, contextuel 5/5 (distracteurs r428–r432) |
| [rapport-pensee-bord-fin.md](rapport-pensee-bord-fin.md) | B13 — le bord fin : 0,41 est le seuil robuste |
| [rapport-pensee-bouge-graines.md](rapport-pensee-bouge-graines.md) | B13 — la porte qui bouge sur 5 graines : 5/5 buts en 10 pas |
| [rapport-pensee-bouge.md](rapport-pensee-bouge.md) | B13 — la porte qui bouge : l'horloge dans l'état |
| [rapport-pensee-bruit.md](rapport-pensee-bruit.md) | B13 — le bruit variable : la politique tient de 50 % à 95 % |
| [rapport-pensee-bruitee.md](rapport-pensee-bruitee.md) | B13 — l'observation bruitée : 10 % d'erreur casse la politique |
| [rapport-pensee-candidats-verbes.md](rapport-pensee-candidats-verbes.md) | B13 — les candidats verbes : le top-k passe de 0,3264 à 0,4686 |
| [rapport-pensee-cascade-reel-432.md](rapport-pensee-cascade-reel-432.md) | B13 — le gold réel 432 : la cascade tient (POS 0,9065 ; syntagmes 0,4598 ; tête 0,5633 ; acte 0,9954), le verdict est true (seuils du contrat) |
| [rapport-pensee-cascade-tete.md](rapport-pensee-cascade-tete.md) | B13 — la tête de la cascade : la correction dégrade (0,419 contre 0,441) |
| [rapport-pensee-cascade-union.md](rapport-pensee-cascade-union.md) | B13 — la cascade avec l'union : F1 0,2170, tête 0,4410, 1 601 appels |
| [rapport-pensee-cascade-vrai-modele.md](rapport-pensee-cascade-vrai-modele.md) | B13 — la cascade complète avec le vrai modèle : POS 0,9415 / syntagmes 0,6130 / tête 0,7574 / acte 1,0 sur 180 phrases |
| [rapport-pensee-chaotique.md](rapport-pensee-chaotique.md) | B13 — l'alternance aléatoire : 20/20, v = 0,12 |
| [rapport-pensee-cible-proximite.md](rapport-pensee-cible-proximite.md) | B13 — la cible par proximité : l'exact passe de 0,0042 à 0,0544 (×13) |
| [rapport-pensee-cibles-500.md](rapport-pensee-cibles-500.md) | B13 — les 500 premiers segments : 294 GN et 206 GV sans cible |
| [rapport-pensee-cibles.md](rapport-pensee-cibles.md) | B13 — les cibles de l'attachement : 1624 segments sans cible sur 1863 |
| [rapport-pensee-classement.md](rapport-pensee-classement.md) | B13 — le classement : l'exact passe de 0,2260 à 0,6438 — et le gold mélange deux conventions |
| [rapport-pensee-concurrentes.md](rapport-pensee-concurrentes.md) | B13 — les routes concurrentes : 0/20 au but 0, 20/20 au but 1 |
| [rapport-pensee-contexte.md](rapport-pensee-contexte.md) | B13 — la réponse contextuelle : 5/5, la phrase précédente tranche |
| [rapport-pensee-convention-doc.md](rapport-pensee-convention-doc.md) | B13 — la convention des cibles est documentée dans le gold |
| [rapport-pensee-conventions.md](rapport-pensee-conventions.md) | B13 — les deux conventions du gold : verbes 0,7255, noms 0,6000 |
| [rapport-pensee-correction.md](rapport-pensee-correction.md) | B13 — la mesure corrigée : `seule_minute` rendait de faux échecs |
| [rapport-pensee-courbe-seuil.md](rapport-pensee-courbe-seuil.md) | B13 — la courbe complète du seuil : 0 → 80 % → 100 % (un creux à 0,45) |
| [rapport-pensee-courbe.md](rapport-pensee-courbe.md) | B13 — la courbe d'apprentissage : la porte est apprise dès 50 épisodes |
| [rapport-pensee-courbe20.md](rapport-pensee-courbe20.md) | B13 — la courbe sur 20 graines : le seuil est ~0,41 |
| [rapport-pensee-couverture-v5.md](rapport-pensee-couverture-v5.md) | B13 — la couverture : 187 labels, exact 186/187 (0,9947), F1 0,5164 |
| [rapport-pensee-couverture-v7.md](rapport-pensee-couverture-v7.md) | B13 — la couverture à 0,8201 : POS contextuel, GV avant GP, prépositions ambiguës |
| [rapport-pensee-croyance.md](rapport-pensee-croyance.md) | B13 — la croyance : 0/20, la distribution seule ne suffit pas |
| [rapport-pensee-curieuse.md](rapport-pensee-curieuse.md) | B13 — la curiosité : 0/20, le bonus de certitude ne suffit pas |
| [rapport-pensee-cycle.md](rapport-pensee-cycle.md) | B13 — la pénalité -1 ne casse pas le cycle : 0/20 |
| [rapport-pensee-defaut-conditionnel.md](rapport-pensee-defaut-conditionnel.md) | B13 — le défaut conditionnel : le niveau si le réel est là |
| [rapport-pensee-defaut-niveau.md](rapport-pensee-defaut-niveau.md) | B13 — le défaut de la fusion : la confiance, pas le niveau |
| [rapport-pensee-denominateur.md](rapport-pensee-denominateur.md) | B13 — le dénominateur de l'attachement : 239 cibles, 146 segments |
| [rapport-pensee-derive.md](rapport-pensee-derive.md) | B13 — la fiabilité qui dérive : v = 0,56, 20/20 |
| [rapport-pensee-drvf.md](rapport-pensee-drvf.md) | B13 — DRVF `thought` : la trace se relit, la corruption se voit |
| [rapport-pensee-echecs-attachement.md](rapport-pensee-echecs-attachement.md) | B13 — les 127 échecs qualifiés : 94 de span, 33 de cible |
| [rapport-pensee-echecs-cible.md](rapport-pensee-echecs-cible.md) | B13 — les 22 échecs de l'attachement ciblé : 11 hors candidats, 11 mal classés |
| [rapport-pensee-elision.md](rapport-pensee-elision.md) | B13 — l'élision : le bloc coupe `l'écoutent`, le refus tombe |
| [rapport-pensee-ferme.md](rapport-pensee-ferme.md) | B13 — la porte qui se referme : le moteur repasse |
| [rapport-pensee-frequent.md](rapport-pensee-frequent.md) | B13 — la bascule fréquente : 1/50, 20/20 |
| [rapport-pensee-frontiere-71.md](rapport-pensee-frontiere-71.md) | L — la frontière sur les 71 langues : le script est tenu (71/71), la langue sur libellés courts ne l'est pas (0,137 contre 0,032) |
| [rapport-pensee-fusion-reparee.md](rapport-pensee-fusion-reparee.md) | L — la fusion réparée : par niveau (neuronal POS/syntagmes, heuristique pragmatique) — 0,9309 / 0,8226 / 0,8784 / 0,9954, le maximum des deux |
| [rapport-pensee-fusion-soustype.md](rapport-pensee-fusion-soustype.md) | B13 — la fusion par sous-type : le double sens gagne 0,0208 |
| [rapport-pensee-glisse.md](rapport-pensee-glisse.md) | B13 — la dérive continue : v = 0,5, 20/20 |
| [rapport-pensee-gold-200-subsets.md](rapport-pensee-gold-200-subsets.md) | B13 — les sous-ensembles du gold : POS 0,8214 sur les 20 nouvelles |
| [rapport-pensee-gold-200.md](rapport-pensee-gold-200.md) | B13 — le gold à 200 phrases réelles : POS 0,7738 |
| [rapport-pensee-gold-342.md](rapport-pensee-gold-342.md) | B13 — le gold complet : 522 phrases, POS 0,7586 |
| [rapport-pensee-gold-api.md](rapport-pensee-gold-api.md) | Le gold neuronal sur l'API DeepSeek — mêmes verdicts, trente-cinq fois plus vite |
| [rapport-pensee-gold-cascade.md](rapport-pensee-gold-cascade.md) | B13 — la cascade complète : POS 0,9415, syntagmes 0,7539, acte 1,0 |
| [rapport-pensee-gold-complexes.md](rapport-pensee-gold-complexes.md) | B13 — les phrases complexes : POS 0,6471, syntagme 0,4828 |
| [rapport-pensee-gold-complexes100.md](rapport-pensee-gold-complexes100.md) | B13 — les 100 phrases complexes : POS 0,6984, syntagme 0,2677 |
| [rapport-pensee-gold-complexes20.md](rapport-pensee-gold-complexes20.md) | B13 — les 20 phrases complexes : POS 0,6829, syntagme 0,2963 |
| [rapport-pensee-gold-complexes50.md](rapport-pensee-gold-complexes50.md) | B13 — les 50 phrases complexes : POS 0,7013, syntagme 0,3060 |
| [rapport-pensee-gold-discours.md](rapport-pensee-gold-discours.md) | B13 — le discours : acte 0,9, négation 1,0, modalité 0,9 |
| [rapport-pensee-gold-gele.md](rapport-pensee-gold-gele.md) | B13 — le gold gelé : les portes ne cassent plus quand le gold grandit |
| [rapport-pensee-gold-linguistique.md](rapport-pensee-gold-linguistique.md) | L — le gold 360 : 200 réels + 160 synthétiques, POS 0,772, tête 0,966 |
| [rapport-pensee-gold-neuronal.md](rapport-pensee-gold-neuronal.md) | L — le gold neuronal : un tagger 7B local, la cascade POS à 0,944 |
| [rapport-pensee-gold-syntagmes.md](rapport-pensee-gold-syntagmes.md) | B13 — les syntagmes neuronaux : BIO, tête 0,7606, et la politique de fusion |
| [rapport-pensee-graines.md](rapport-pensee-graines.md) | B13 — la robustesse sur 5 graines : le curriculum `open` tient |
| [rapport-pensee-hasard.md](rapport-pensee-hasard.md) | B13 — le hasard variable : 20–60 %, 20/20 à chaque taux |
| [rapport-pensee-hasard2.md](rapport-pensee-hasard2.md) | B13 — le régime aléatoire : 1/2, 20/20 |
| [rapport-pensee-intra.md](rapport-pensee-intra.md) | B13 — le régime intra-épisode : 20/20, v = 0,48 |
| [rapport-pensee-juge-bloc.md](rapport-pensee-juge-bloc.md) | B13 — le juge contre le bloc : 0/19, la première mesure de correction |
| [rapport-pensee-juge.md](rapport-pensee-juge.md) | B13 — le juge des réponses : sa couverture est 0/19 |
| [rapport-pensee-labyrinthe.md](rapport-pensee-labyrinthe.md) | B13 — le labyrinthe non linéaire : la bonne politique utilise la sonde, l'aveugle l'ignore |
| [rapport-pensee-lexique-elargi.md](rapport-pensee-lexique-elargi.md) | B13 — le lexique élargi : l'exact passe de 0,8082 à 0,8483 |
| [rapport-pensee-lexique-verbal.md](rapport-pensee-lexique-verbal.md) | B13 — le lexique verbal : l'exact passe de 0,0962 à 0,1381 |
| [rapport-pensee-lien-10-paires.md](rapport-pensee-lien-10-paires.md) | B13 — les 10 paires : 5/10, la forme inversée est la limite (r408–r412) |
| [rapport-pensee-lien-acte.md](rapport-pensee-lien-acte.md) | B13 — le critère acte : les 10 paires restent 5/10, la normalisation du sujet inversé manque |
| [rapport-pensee-lien-appris.md](rapport-pensee-lien-appris.md) | B13 — le lien appris : perceptron de rang, LOO 9/9, le hasard 0,1 et la surface seule 2/9 |
| [rapport-pensee-lien-auto-fixe.md](rapport-pensee-lien-auto-fixe.md) | B13 — le lien automatique réparé : 5/5 après le réordonnancement |
| [rapport-pensee-lien-auto.md](rapport-pensee-lien-auto.md) | B13 — le lien automatique : 0/5, le sujet ne suffit pas |
| [rapport-pensee-lien-coref.md](rapport-pensee-lien-coref.md) | B13 — la coréférence comme lien : 62/116, la moitié des antécédents retrouvés |
| [rapport-pensee-lien-deux-sens.md](rapport-pensee-lien-deux-sens.md) | B13 — contre-fiche : le « plafond 5/10 » était un artefact — 5/5 en arrière, 4/5 en avant (9/10) |
| [rapport-pensee-lien-gv.md](rapport-pensee-lien-gv.md) | B13 — un seul GV : les juxtapositions tombent, les paires restent 5/10 |
| [rapport-pensee-lien-inverse.md](rapport-pensee-lien-inverse.md) | B13 — la forme inversée : `_sujet` réparé, `_verbe` reste aveugle, les 10 paires restent 5/10 |
| [rapport-pensee-lien-repare.md](rapport-pensee-lien-repare.md) | B13 — le lien réparé : la paire (sujet + verbe) avant la proximité, auto 2/5 → 5/5 |
| [rapport-pensee-lien-simple.md](rapport-pensee-lien-simple.md) | B13 — la phrase simple : r222 écarté, les paires restent 5/10 |
| [rapport-pensee-lien-sujet.md](rapport-pensee-lien-sujet.md) | B13 — le sujet inversé normalisé : les paires restent 5/10, le lien choisit hors paire |
| [rapport-pensee-lien-thematique.md](rapport-pensee-lien-thematique.md) | B13 — la contrainte thématique : cinq contraintes de forme, toujours 5/10 |
| [rapport-pensee-lien-verbe.md](rapport-pensee-lien-verbe.md) | B13 — `_verbe` réparé pour l'inversion : les paires restent 5/10, le repli sujet-seul trompe |
| [rapport-pensee-liens-classes.md](rapport-pensee-liens-classes.md) | B13 — les liens classés : 50 intra, 62 inter, 4 absents |
| [rapport-pensee-limite.md](rapport-pensee-limite.md) | B13 — la bascule limite : 1/5, 20/20 |
| [rapport-pensee-look-tardif.md](rapport-pensee-look-tardif.md) | B13 — le look tardif : 20/20 |
| [rapport-pensee-minute-apprise.md](rapport-pensee-minute-apprise.md) | B13 — la Q-table sur la porte minute : elle apprend l'ouverture-passage |
| [rapport-pensee-minute-entrainee.md](rapport-pensee-minute-entrainee.md) | B13 — la Q-table entraînée sur la minute : la politique seule échoue encore |
| [rapport-pensee-minute-seule.md](rapport-pensee-minute-seule.md) | B13 — la politique seule sur la porte minute : elle échoue, l'A* était nécessaire |
| [rapport-pensee-minute.md](rapport-pensee-minute.md) | B13 — la porte à un tour : la sonde ouvre et passe dans le même pas |
| [rapport-pensee-miroir-espaces.md](rapport-pensee-miroir-espaces.md) | B13 — la restitution avec les intervalles : 1,0, la perte était le rendu |
| [rapport-pensee-miroir-pos.md](rapport-pensee-miroir-pos.md) | B13 — la sortie POS : 0,201, la restitution sémantique ne restitue pas |
| [rapport-pensee-miroir-reponse.md](rapport-pensee-miroir-reponse.md) | B13 — la réponse : 19/19, l'acte commande la sortie |
| [rapport-pensee-miroir-resume.md](rapport-pensee-miroir-resume.md) | B13 — la restitution sémantique : le résumé rappelle 78 % |
| [rapport-pensee-miroir.md](rapport-pensee-miroir.md) | B13 — le miroir entrée/sortie : surface 1,0, mots 0,2095 |
| [rapport-pensee-mlp.md](rapport-pensee-mlp.md) | B13 — le MLP : 60 poids, l'imitation échoue encore seule |
| [rapport-pensee-mobile-graines.md](rapport-pensee-mobile-graines.md) | B13 — la porte mobile sur 5 graines : 5/5 aux deux positions |
| [rapport-pensee-mobile.md](rapport-pensee-mobile.md) | B13 — la porte mobile : deux positions, une seule politique |
| [rapport-pensee-necessaire.md](rapport-pensee-necessaire.md) | B13 — le neuronal nécessaire : le cadenas, la sonde seule, l'aveugle échoue |
| [rapport-pensee-negatives.md](rapport-pensee-negatives.md) | B13 — les questions négatives : 19/29, la règle ne s'inverse pas |
| [rapport-pensee-observatrice.md](rapport-pensee-observatrice.md) | B13 — l'action observer : 20/20, le geste qui révèle la porte |
| [rapport-pensee-operateurs.md](rapport-pensee-operateurs.md) | B13 — les opérateurs hétérogènes : trois genres, un coût, des appels |
| [rapport-pensee-oubli-fort.md](rapport-pensee-oubli-fort.md) | B13 — la mémoire très courte : 20/20, 8,0 pas |
| [rapport-pensee-oubli-total.md](rapport-pensee-oubli-total.md) | B13 — l'oubli total : 0/20, la mémoire est nécessaire |
| [rapport-pensee-oubli.md](rapport-pensee-oubli.md) | B13 — la mémoire courte : 20/20, 10,0 pas |
| [rapport-pensee-ouverte.md](rapport-pensee-ouverte.md) | B13 — le curriculum des états `open` : le trou de transfert est comblé |
| [rapport-pensee-par-langue.md](rapport-pensee-par-langue.md) | B13 — la mesure par langue : l'exact tient, la couverture anglaise non |
| [rapport-pensee-parite-drvm-native-rejoue.md](rapport-pensee-parite-drvm-native-rejoue.md) | B13 — la parité DRVM/native **rejouée** : checkpoint régénéré en CPU, 5/5 prompts, écart 0,00005 |
| [rapport-pensee-parite-drvm-native.md](rapport-pensee-parite-drvm-native.md) | B13 — la parité DRVM/native : 114/114 poids, 5/5 prompts, rejouable mais checkpoint volatil |
| [rapport-pensee-partielle.md](rapport-pensee-partielle.md) | B13 — l'observation partielle : 0/20, la mémoire ne suffit pas |
| [rapport-pensee-passifs-corriges.md](rapport-pensee-passifs-corriges.md) | B13 — le correctif des passifs : `par` → agent, mais le generateur S court-circuite |
| [rapport-pensee-passifs-sans-par.md](rapport-pensee-passifs-sans-par.md) | B13 — les passifs sans `par` : le chunker les détecte, le générateur S les ignore |
| [rapport-pensee-passifs.md](rapport-pensee-passifs.md) | B13 — les passifs : la règle de position se trompe (5/5 faux) |
| [rapport-pensee-periode.md](rapport-pensee-periode.md) | B13 — la période variable : 2–5 pas, la même politique |
| [rapport-pensee-phase-devine.md](rapport-pensee-phase-devine.md) | B13 — la phase devinée : 10 % de bruit, 0/20 au but 0 |
| [rapport-pensee-phase-etat.md](rapport-pensee-phase-etat.md) | B13 — la phase dans l'état : le correctif, 20/20 aux deux buts |
| [rapport-pensee-phase-graines.md](rapport-pensee-phase-graines.md) | B13 — la phase sur 5 graines : 5/5 buts, 10–14 pas |
| [rapport-pensee-phase.md](rapport-pensee-phase.md) | B13 — la période qui change : 3 pas puis 2 pas |
| [rapport-pensee-pieges.md](rapport-pensee-pieges.md) | B13 — les questions pièges : 0/5, la règle du `si` est cassée |
| [rapport-pensee-politique-llm.md](rapport-pensee-politique-llm.md) | B13 — la politique DRVM/native : le 7B ouvre le cadenas avec la règle, pas sans |
| [rapport-pensee-porte-apprise.md](rapport-pensee-porte-apprise.md) | B13 — la porte apprise : la Q-table trouve la porte seule |
| [rapport-pensee-porte-bouge.md](rapport-pensee-porte-bouge.md) | B13 — la porte qui bouge : le 7B la passe (25 nœuds, 2 sonde) comme l'aveugle (25/2) et le labyrinthe (28/5) ; test non discriminant |
| [rapport-pensee-porte-fenetre.md](rapport-pensee-porte-fenetre.md) | B13 — la fenêtre : contre-fiche — le BFS atteint le but en 331 nœuds ; l'oracle Manhattan et le Greedy échouent par fitness, pas la fenêtre |
| [rapport-pensee-porte-llm.md](rapport-pensee-porte-llm.md) | B13 — la porte DRVM : la règle dans le prompt l'ouvre (27 nœuds, 4 sonde) |
| [rapport-pensee-porte-minute.md](rapport-pensee-porte-minute.md) | B13 — la porte minute : la règle l'ouvre (26 nœuds, 4 sonde, 6,4 s) ; le prompt labyrinthe échoue (200, 3, 101,6 s) |
| [rapport-pensee-porte-mobile.md](rapport-pensee-porte-mobile.md) | B13 — la porte mobile : le 7B échoue à (3,3) (200 nœuds, 3 sonde) et passe à (1,3) comme l'aveugle (26/2) et le labyrinthe (29/5) ; test non discriminant |
| [rapport-pensee-porte-sto-graines.md](rapport-pensee-porte-sto-graines.md) | B13 — la porte stochastique, cinq graines : le 7B passe 5/5 (28–34 nœuds, 5–7 sonde) ; le labyrinthe 0/1, l'aveugle 0/1 |
| [rapport-pensee-porte-sto.md](rapport-pensee-porte-sto.md) | B13 — la porte stochastique : le 7B l'ouvre (31 nœuds, 6 sonde, 13,0 s) ; sans la règle, 200/3/182,6 s ; le hasard par chance |
| [rapport-pensee-porte.md](rapport-pensee-porte.md) | B13 — la porte neuronale : la bonne politique ouvre, l'aveugle échoue |
| [rapport-pensee-pragmatique-full.md](rapport-pensee-pragmatique-full.md) | B13 — la pragmatique sur le gold 432 : acte 0,9954, la fusion garde l'heuristique |
| [rapport-pensee-pragmatique-neuronale.md](rapport-pensee-pragmatique-neuronale.md) | B13 — la pragmatique neuronale : 1,0 / 1,0 / 0,98 / 0,98 sur 130 phrases |
| [rapport-pensee-professeur.md](rapport-pensee-professeur.md) | B13 — le professeur complet : 56 états-Q, il échoue encore seul |
| [rapport-pensee-quatre-modes-432.md](rapport-pensee-quatre-modes-432.md) | B13 — les quatre modes sur le gold 432 : le niveau gagne avec le réel |
| [rapport-pensee-quatre-modes-run2.md](rapport-pensee-quatre-modes-run2.md) | B13 — la confirmation (run 2) : refus 0, le niveau gagne encore |
| [rapport-pensee-quatre-modes.md](rapport-pensee-quatre-modes.md) | L — la porte des quatre modes sur le gold 432 : le neuronal API domine (0,9309 / 0,8226 / 0,8784), la fusion dégrade (0,928 / 0,802 / 0,857) |
| [rapport-pensee-r1r3.md](rapport-pensee-r1r3.md) | B13 — R1/R2/R3 : exact 212/212 (1,0000), mais **+17 net** (24 gains, 7 régressions) |
| [rapport-pensee-rapide.md](rapport-pensee-rapide.md) | B13 — la bascule très fréquente : 1/10, 20/20 |
| [rapport-pensee-rare.md](rapport-pensee-rare.md) | B13 — l'information rare : utile 10 % du temps, 20/20 |
| [rapport-pensee-relation.md](rapport-pensee-relation.md) | B13 — la relation GN → GV : 221 sur 637 (0,3469) |
| [rapport-pensee-reponse-contenu.md](rapport-pensee-reponse-contenu.md) | B13 — la réponse au contenu : 0/19, la frontière du modèle |
| [rapport-pensee-reponse-dirigee.md](rapport-pensee-reponse-dirigee.md) | B13 — la réponse dirigée : 19/19, la première réponse juste |
| [rapport-pensee-reponse-extraction.md](rapport-pensee-reponse-extraction.md) | B13 — la réponse par extraction : 19/19, mais ce n'est pas une réponse |
| [rapport-pensee-reponses.md](rapport-pensee-reponses.md) | B13 — les 19 réponses de référence : le juge a une couverture de 1,0 |
| [rapport-pensee-reseau.md](rapport-pensee-reseau.md) | B13 — le réseau linéaire : l'imitation échoue, il ne généralise pas seul |
| [rapport-pensee-roles.md](rapport-pensee-roles.md) | B13 — les 322 GN sans rôle : 129 avant le GV, 172 après |
| [rapport-pensee-rupture.md](rapport-pensee-rupture.md) | B13 — la rupture : 90 % d'erreur, v = 0,12, 20/20 |
| [rapport-pensee-sans-none.md](rapport-pensee-sans-none.md) | B13 — la politique sans None : elle tourne, sans but |
| [rapport-pensee-sans-verbaliser.md](rapport-pensee-sans-verbaliser.md) | Rapport — la pensée sans verbaliser : le journal des mesures 77–168 |
| [rapport-pensee-segmentation-v4.md](rapport-pensee-segmentation-v4.md) | B13 — la segmentation d'abord : F1 0,2862 → 0,4539, exact 157/160 (0,9812), couverture 160/239 |
| [rapport-pensee-segmenteur-defaut.md](rapport-pensee-segmenteur-defaut.md) | B13 — l'union par défaut : F1 0,2005, tête 0,4662 |
| [rapport-pensee-segmenteur-hybride.md](rapport-pensee-segmenteur-hybride.md) | B13 — l'hybride frontières/têtes : 0,3732, le chunker garde les têtes |
| [rapport-pensee-segmenteur-union.md](rapport-pensee-segmenteur-union.md) | B13 — l'union des segmenteurs : F1 0,2005, le rappel paie |
| [rapport-pensee-segmenteur.md](rapport-pensee-segmenteur.md) | B13 — le segmenteur : deux chunkers complémentaires, F1 0,1722 contre 0,1425 |
| [rapport-pensee-seuil-bas.md](rapport-pensee-seuil-bas.md) | B13 — le seuil bas : un seuil gradué (~0,40) |
| [rapport-pensee-seuil-bord.md](rapport-pensee-seuil-bord.md) | B13 — le bord du seuil : × 0,42 et × 0,44 réussissent (50/50) |
| [rapport-pensee-seuil-fin.md](rapport-pensee-seuil-fin.md) | B13 — le seuil fin : × 0,4 réussit, × 0,45 échoue (non monotone) |
| [rapport-pensee-seuil-graines.md](rapport-pensee-seuil-graines.md) | B13 — le seuil sur 5 graines : le seuil est ~0,4 |
| [rapport-pensee-seuil-parallele.md](rapport-pensee-seuil-parallele.md) | B13 — le seuil du parallèle : il ne peut pas battre le max |
| [rapport-pensee-seuil.md](rapport-pensee-seuil.md) | B13 — le seuil d'oubli : dans (0,2 ; 0,5] |
| [rapport-pensee-seuils-gold-reel.md](rapport-pensee-seuils-gold-reel.md) | B13 — les seuils du gold réel : 0,90 / 0,45 / 0,55 / 0,50, le verdict passe à true |
| [rapport-pensee-seule.md](rapport-pensee-seule.md) | B13 — la politique seule : 8 pas, 15/15 buts, sans A* |
| [rapport-pensee-shaping.md](rapport-pensee-shaping.md) | B13 — le reward shaping : il ne suffit pas, la politique seule échoue encore |
| [rapport-pensee-si.md](rapport-pensee-si.md) | B13 — la règle du `si` : 29/29, la dernière règle de surface |
| [rapport-pensee-silencieuse.md](rapport-pensee-silencieuse.md) | PENSER SANS VERBALISER — la boucle d'état naïve détruit la prédiction, et verbaliser n'est PAS du gaspillage |
| [rapport-pensee-soustype-variance.md](rapport-pensee-soustype-variance.md) | B13 — la variance du sous-type : 0,9838 à 0,3, le gain tient |
| [rapport-pensee-spans.md](rapport-pensee-spans.md) | B13 — les 94 spans : 48 REL, 33 SUB, 13 GP (état courant ; 93/12 après le correctif GP, avant le lexique élargi) |
| [rapport-pensee-sto-seule.md](rapport-pensee-sto-seule.md) | B13 — la politique seule sur le bruit : elle réessaie et atteint le but |
| [rapport-pensee-stochastique.md](rapport-pensee-stochastique.md) | B13 — la porte stochastique : 80 % d'ouverture, la politique réessaie |
| [rapport-pensee-tirages.md](rapport-pensee-tirages.md) | B13 — les trois tirages à 0,3 : 0,9838 exactement, le cache était inactif — le modèle est déterministe |
| [rapport-pensee-topk-strict.md](rapport-pensee-topk-strict.md) | B13 — le top-k strict : 0,6069, pas 0,9241 |
| [rapport-pensee-tres-rare.md](rapport-pensee-tres-rare.md) | B13 — l'information très rare : utile 1 %, 20/20 |
| [rapport-pensee-troisieme-passe.md](rapport-pensee-troisieme-passe.md) | B13 — la troisième passe : variance nulle, tous les seuils verts |
| [rapport-pensee-ultra-rare.md](rapport-pensee-ultra-rare.md) | B13 — l'information ultra-rare : utile 0,1 %, 20/20 |
| [rapport-pensee-un-look.md](rapport-pensee-un-look.md) | B13 — un seul look : 20/20 |
| [rapport-pensee-v0.md](rapport-pensee-v0.md) | Pensée v0 — le state store, l'arbre hashé et six portes |
| [rapport-pensee-v10.md](rapport-pensee-v10.md) | B13 — 220/220 (1,0000), couverture 0,9205 : le féminin `-ée` et la garde déterminant du GP |
| [rapport-pensee-v11.md](rapport-pensee-v11.md) | B13 — les deux dernières régressions : exact 221/221 (1,0000), couverture 0,9247, 18 spans |
| [rapport-pensee-v12.md](rapport-pensee-v12.md) | B13 — 222/222 (1,0000) : le dernier marqueur ambigu, et 17 spans inatteignables |
| [rapport-pensee-v9.md](rapport-pensee-v9.md) | B13 — la garde PRON : exact 219/219 (1,0000), couverture 0,9163, F1 0,5822 |
| [rapport-pensee-variance.md](rapport-pensee-variance.md) | B13 — la variance à température 0,3 : ±0,007 au pire |
| [rapport-pensee-verbe-gv.md](rapport-pensee-verbe-gv.md) | B13 — le verbe du GV-phrase : l'exact passe de 0,0586 à 0,0962 |
| [rapport-pensee-verite.md](rapport-pensee-verite.md) | B13 — la vérité qui change : porte cachée, 20/20 aux deux phases |
| [rapport-pensee-votante.md](rapport-pensee-votante.md) | B13 — l'observation votante : deux looks, 20/20, 1 % d'erreur |
| [rapport-pensee-votante3.md](rapport-pensee-votante3.md) | B13 — l'observation à trois looks : 20/20, mais 4000 épisodes |
| [rapport-pensee-vote.md](rapport-pensee-vote.md) | B13 — le vote de signaux : 5 looks, toujours 0/20 |
| [rapport-pensee-vrais-absents.md](rapport-pensee-vrais-absents.md) | B13 — les vrais absents : 5 phrases sans antécédent, 0 lien |
| [rapport-performance-fix.md](rapport-performance-fix.md) | U1 — les deux O(k²) sont bornés : 10 000 mots de **4,0 s à 0,82 s** (×4,9), α de **1,53 à 1,08**, sorties **identiques au bit près** |
| [rapport-performance.md](rapport-performance.md) | T4 — la performance de `drave analyser` : 10 000 mots en 4,0 s, 126 Mio, 14,8 Mo de JSON ; le contrôle de linéarité **échoue** (α = 1,55) |
| [rapport-phase3-reparti.md](rapport-phase3-reparti.md) | Phase 3 — le calcul réparti redevient fidèle |
| [rapport-phy-ch.md](rapport-phy-ch.md) | Le PCH (`0x39`) = `READ_PHY_CH` renvoie le mapping `{pif, pch}`, pas la donnée PMA |
| [rapport-pin-n7.md](rapport-pin-n7.md) | N7 est bondé et utilisable en **single-ended** (le refclk de QSFP0) |
| [rapport-pipeline-m2.md](rapport-pipeline-m2.md) | B14 — M2 dans la chaîne : un rameau, pas un étage |
| [rapport-pipeline-memoire.md](rapport-pipeline-memoire.md) | B17 — M7-bis dans la chaîne : LFU aide la mémoire, pas M8 |
| [rapport-pipeline-semantique.md](rapport-pipeline-semantique.md) | B13 — chaîne sémantique M1 → M5 → M6 → M8 |
| [rapport-placement-bits-kv.md](rapport-placement-bits-kv.md) | Où mettre les bits du cache KV : la courbe complète |
| [rapport-placement-kv-8k.md](rapport-placement-kv-8k.md) | Le placement du KV à 8 k : ×1,93 sur le préremplissage, ×5,8 sur l'attention |
| [rapport-placement-lot.md](rapport-placement-lot.md) | A6.2 — le lot 32 sur le 30B : ×1,64 de temps et ÷4,4 de flux d'experts, pour −0,03 % de PPL |
| [rapport-plan-40g-ring.md](rapport-plan-40g-ring.md) | Plan 40G / ring : ce qui est mesuré, les verrous, les étapes |
| [rapport-plateau-semantique.md](rapport-plateau-semantique.md) | Rapport — le plateau sémantique, mesuré sur un corpus multilingue réel |
| [rapport-pma-4reg.md](rapport-pma-4reg.md) | Quatre registres PMA (0x22, 0x61, 0x63, 0x64) rendent tous 0 |
| [rapport-politique-budget-attention.md](rapport-politique-budget-attention.md) | Le budget d'attention a-t-il une bonne taille par texte ? — le coût de la moitié varie de ×180 |
| [rapport-pont-dhatu-v14-fr.md](rapport-pont-dhatu-v14-fr.md) | Le pont dhātu × V14 sur le français — l'artefact de lexique comme source d'atomes (N6.7) |
| [rapport-pont-dhatu-v14.md](rapport-pont-dhatu-v14.md) | Le pont dhātu × V14 — la table 14 → 7, mot par mot (N6.7) |
| [rapport-pont-generatif.md](rapport-pont-generatif.md) | Le pont GÉNÉRATIF : le réseau naît, l'attrition le RÉDUIT |
| [rapport-pont-semantique.md](rapport-pont-semantique.md) | Rapport — le pont linguistique-sémantique, mesuré |
| [rapport-pool-tampons.md](rapport-pool-tampons.md) | Le pool de tampons : neutre en temps — et l'hypothèse qui l'avait motivé est réfutée |
| [rapport-porte-fr-rsn.md](rapport-porte-fr-rsn.md) | Porte fr-RSN (F3) — 8 cas verts en CPU : RSN, réalisation exacte, sémantique fermée, codec, refus + pack en |
| [rapport-porte-n2-repin.md](rapport-porte-n2-repin.md) | N2 — re-pin de la porte propre sur **2,6835** (142 M q28) : val 2,6835 / test 2,7368 reproduits, seuil 2,5 manqué de **0,1835**, archive 2,7856 conservée |
| [rapport-porte-n2.md](rapport-porte-n2.md) | N2 — la porte propre outillée : 2,7856 reproduit, `tools/porte-n2.sh` verte en non-régression, seuil 2,5 manqué de 0,2856 |
| [rapport-porte-perturbation.md](rapport-porte-perturbation.md) | rapport porte perturbation |
| [rapport-porte-rsn.md](rapport-porte-rsn.md) | La porte RSN — le moteur refuse un sens invalide |
| [rapport-portes-p0-p9.md](rapport-portes-p0-p9.md) | Les deux portes, phase par phase (P0 → P9) |
| [rapport-portes-rouges.md](rapport-portes-rouges.md) | Les deux portes rouges — le diagnostic (structurelles, tolérées, comprises) |
| [rapport-pos-anglais-v2.md](rapport-pos-anglais-v2.md) | B13 — la POS passe à 83,83 % : la position du sujet tranche (R2a + R3 + R2b) |
| [rapport-pos-anglais.md](rapport-pos-anglais.md) | POS anglaise — les 176 VERB gold tagués NOUN viennent du défaut nominal, pas de la règle de contexte |
| [rapport-pos-nombres.md](rapport-pos-nombres.md) | B13 — les nombres ont une POS : 45 tokens réparés, zéro perte |
| [rapport-pos-ponctuation.md](rapport-pos-ponctuation.md) | B13 — la ponctuation a une POS (PONCT) : POS 85,75 %, miroir 0,2276 |
| [rapport-pos-r4-integre.md](rapport-pos-r4-integre.md) | B13 — le paquet POS sûr : classes fermées anglaises + R4-en, POS 84,96 % |
| [rapport-pos-r4.md](rapport-pos-r4.md) | POS — R4 + classes fermées : +1,19 pt dev / +1,11 test en paquet sûr, +1,51/+1,51 en paquet max |
| [rapport-precision.md](rapport-precision.md) | Drave — la sparsité peut-elle acheter de la précision ? |
| [rapport-prefill-par-experts.md](rapport-prefill-par-experts.md) | Rapport — le préremplissage par experts : ce que le regroupement rapporte, mesuré |
| [rapport-prefill-par-lots.md](rapport-prefill-par-lots.md) | Préremplissage par lots : ce que le GEMM apporte vraiment |
| [rapport-prefill-reparti.md](rapport-prefill-reparti.md) | Phase 3.4 — le préremplissage par LOTS sur le fil |
| [rapport-prelire-grappe.md](rapport-prelire-grappe.md) | S4 — le préchargement par grappe : la lecture à la demande rend 29 Mo/s là où la grappe rend 1 230 |
| [rapport-produit-bloc-l.md](rapport-produit-bloc-l.md) | Audit produit du bloc linguistique — 0 plantage sur 50 phrases, 34/50 avec une anomalie de contrat |
| [rapport-produit-v0.md](rapport-produit-v0.md) | B13 — le premier produit : `drave` v0, une CLI qui analyse, mesure et rejoue |
| [rapport-profils-5-modeles.md](rapport-profils-5-modeles.md) | Les profils sur cinq modèles entraînés — ce qui est stable, ce qui dépend du modèle |
| [rapport-profils-modele.md](rapport-profils-modele.md) | Les profils sur un modèle entraîné — ce que le contrat garantit, et ce qu'il ne garantit pas |
| [rapport-profils.md](rapport-profils.md) | U3 — `drave profils` : la détection de langue des 398 profils UDHR, exposée |
| [rapport-programme-evolutif.md](rapport-programme-evolutif.md) | Programme « journaliser, faire évoluer » — ce que la mesure autorise |
| [rapport-protocole-date.md](rapport-protocole-date.md) | B1 — le protocole Panini à date contrôlée : 60 paires, trois strates, et les 26 signatures qui manquent |
| [rapport-provenance-v41.md](rapport-provenance-v41.md) | DeepSeek-V4.1 : ce que le fichier dit, et ce qu'il ne dit pas |
| [rapport-proxy-v14-chef.md](rapport-proxy-v14-chef.md) | Rapport — proxy bout-en-bout v14 : états natifs fins-de-mots → chef MLP torch → calibration → lexique |
| [rapport-qsfp-id.md](rapport-qsfp-id.md) | Les AOC sont des QSFP28 qui déclarent le 40GBASE-CR4 |
| [rapport-qsys-refclk.md](rapport-qsys-refclk.md) | `PHY_REFCLK = 1` confirmé dans le Qsys (644,53125 MHz) |
| [rapport-quickstart.md](rapport-quickstart.md) | T3 — le démarrage en 5 minutes : clone public, installation, trois commandes, JSON, tagger, erreurs |
| [rapport-r0.7-decision.md](rapport-r0.7-decision.md) | R0.7 — la décision de routage du tagger : les options, les chiffres, la recommandation |
| [rapport-r01-graphe-document.md](rapport-r01-graphe-document.md) | R0.1 — le graphe de document : 51 pages, partitions exactes, fidélité 1,000 |
| [rapport-r02-controleur.md](rapport-r02-controleur.md) | R0.2 — le contrôleur de lecture : 100 % de récupération à 30 % du budget |
| [rapport-r03-banc-complet.md](rapport-r03-banc-complet.md) | R0.3 — le banc complet : 249 questions, 30 documents, et le modèle sur GPU |
| [rapport-r03-banc-durci.md](rapport-r03-banc-durci.md) | R0.3 durci — 19 puis 84 paraphrases : le lexique tombe, le modèle prend la tête (de moins en moins) |
| [rapport-r03-lecteur-modele.md](rapport-r03-lecteur-modele.md) | R0.3 (première tranche) — le lecteur modèle : 0,500 contre 0,400, et le GPU |
| [rapport-r035.md](rapport-r035.md) | B13 — la relative zéro (r035) : exact 236 → 237, POS inchangée |
| [rapport-r04-tete-survol.md](rapport-r04-tete-survol.md) | R0.4 — la tête de survol perd contre BM25 (0,540 contre 0,720 sur le corpus gelé) |
| [rapport-r05-balayage.md](rapport-r05-balayage.md) | R05 — le balayage : 0,984 de rappel@10 sur le lexical, 0,702 sur les paraphrases |
| [rapport-r06-calibration.md](rapport-r06-calibration.md) | R06 v5 — la courbe de calibration : ~50 golds suffisent, les poids appris n'ajoutent rien |
| [rapport-r06-cascade-confiance.md](rapport-r06-cascade-confiance.md) | R06 v4 — la cascade à confiance calibrée égale l'oracle, hors échantillon |
| [rapport-r06-cascade.md](rapport-r06-cascade.md) | R06 v2 — la cascade des lecteurs : +1,2 point, pour 9 appels de modèle |
| [rapport-r06-declencheur.md](rapport-r06-declencheur.md) | R06 v3 — le déclencheur sans échelle : il classe (0,89–1,00), il faut le calibrer |
| [rapport-r06-pipeline.md](rapport-r06-pipeline.md) | R0.6 — le pipeline de lecture : 12/20 au pilote, 10/10 refusés, 7/8 au modèle |
| [rapport-r06-publication.md](rapport-r06-publication.md) | R06 v6 — la cascade à confiance est publiée : deux fichiers, un seuil, une recette |
| [rapport-r06-relecture.md](rapport-r06-relecture.md) | R06 — la relecture : relire plus ne sert à rien, changer de lecteur ne s'aiguille pas |
| [rapport-r07-routeur.md](rapport-r07-routeur.md) | R0.5 — le routeur : le signal prédit (0,839), la règle ne transfère pas |
| [rapport-r1-13000-pas.md](rapport-r1-13000-pas.md) | Le 73 M à 13 000 pas — l'échantillonnage décolle, le greedy se dégrade |
| [rapport-r1-preparation.md](rapport-r1-preparation.md) | La préparation de R1.1/R1.2 — ce qui est prêt, ce qui bloque |
| [rapport-r13-decision.md](rapport-r13-decision.md) | R13 — la décision : rester en octets, parce que le BPE ne gagne pas à octets égaux |
| [rapport-r13-tokenisation.md](rapport-r13-tokenisation.md) | R13.0 — BPE : 3,4 à 5,2 octets par jeton, réversible ; la PPL reste à mesurer |
| [rapport-r13.1-bpe.md](rapport-r13.1-bpe.md) | R13.1 — pilote : le BPE gagne 11,9 % à 200/400 pas (corrigé 11,0 %) |
| [rapport-r13.1-campagne.md](rapport-r13.1-campagne.md) | R13.1c — à octets égaux, le BPE ne gagne plus |
| [rapport-r13.1-condition.md](rapport-r13.1-condition.md) | R13.1 — la PPL BPE-native n’est pas mesurable sans un modèle BPE natif |
| [rapport-r13.2-vocab1024.md](rapport-r13.2-vocab1024.md) | R13.2 — vocab 1024 : le BPE perd encore plus à octets égaux |
| [rapport-r13.3-anglais.md](rapport-r13.3-anglais.md) | R13.3 — anglais 100 Mo : le BPE perd encore à octets égaux |
| [rapport-r13.4-graines.md](rapport-r13.4-graines.md) | R13.4 — deux graines : le BPE 512 est dans le bruit, le 1024 perd |
| [rapport-r21-concurrents.md](rapport-r21-concurrents.md) | R2.1 suite n° 3 — concurrents séparés à longueur constante : résultat mesuré |
| [rapport-r21-entites-bruitees.md](rapport-r21-entites-bruitees.md) | R2.1 suite n° 3 — robustesse de la table d'entités sous dégradations (résultat mesuré) |
| [rapport-r21-filtre-16sections-seed2.md](rapport-r21-filtre-16sections-seed2.md) | R2.1 — R21 filtre classique, 16 sections, graine 20261204 : filtre 83,3 %, bm25_top3 96,7 %, full 16,7 % et 20/30 entrées tronquées |
| [rapport-r21-filtre-16sections.md](rapport-r21-filtre-16sections.md) | R2.1 — R21 filtre classique, fenêtre 16 sections bornée à 6 144 jetons : filtre 93,3 %, bm25_top3 100 %, full 16,7 % et 20/30 entrées tronquées |
| [rapport-r21-filtre.md](rapport-r21-filtre.md) | R2.1 — R21 filtre classique, 12 sections : filtre 93,3 %, bm25_top3 100 %, full 13,3 % et 3/30 entrées tronquées |
| [rapport-r21-gist-16sections.md](rapport-r21-gist-16sections.md) | R2.1 — R21 fenêtre 16 sections, entrée bornée à 6 144 jetons : gist extractif stable, plein bas, 32 sections non mesuré (OOM CUDA) |
| [rapport-r21-gist-appris-160.md](rapport-r21-gist-appris-160.md) | R2.1 suite n° 2 — le gist appris à résumés 160 jetons (mesuré) |
| [rapport-r21-gist-appris.md](rapport-r21-gist-appris.md) | R2.1 suite n° 1 — le gist appris (mesuré) |
| [rapport-r21-gist.md](rapport-r21-gist.md) | R2.1 — la désambiguïsation se joue sur la séparation des concurrents, et un filtre classique la fait |
| [rapport-r21-table-entites-seed2.md](rapport-r21-table-entites-seed2.md) | R2.1 suite n° 2 — table d'entités, graine 20261204 (2e graine) |
| [rapport-r21-table-entites.md](rapport-r21-table-entites.md) | R2.1 suite n° 2 — table d'entités et de faits (résultat mesuré) |
| [rapport-r22-memoire-episodique.md](rapport-r22-memoire-episodique.md) | R2.2 — Mémoire épisodique et relecture : fiche de résultat |
| [rapport-r22-store-seed2.md](rapport-r22-store-seed2.md) | R2.2 — Mémoire épisodique et relecture, 2e graine 20261204 : fiche de résultat |
| [rapport-r22-store.md](rapport-r22-store.md) | R2.2 — mémoire épisodique bornée et relecture : préparation et pré-enregistrement |
| [rapport-r264-elision.md](rapport-r264-elision.md) | B13 — `r264` réglé : le GV s'arrête au marqueur élidé (`qu'il`), couverture 0,9916 |
| [rapport-r31-ablation-112.md](rapport-r31-ablation-112.md) | R31 — ablation neg seule à `max_octets=112` : critère primaire maintenu 2 graines, `resumer` format 6/6 mais contenu 0/6 |
| [rapport-r31-ablation.md](rapport-r31-ablation.md) | R31 — ablation positives/négatifs : les négatifs seuls portent les contrôles à 72/72 (8/24 test, 0 code cible, répliqué 2 graines) |
| [rapport-r31-baseline.md](rapport-r31-baseline.md) | R31 — Baseline classique sans modèle sur les jeux bornés (étape 1b) |
| [rapport-r31-contraste.md](rapport-r31-contraste.md) | R31 — jeu contrastif apparié (lr 5e-5) : mitigé, contrôles encore sous l'ablation |
| [rapport-r31-copie.md](rapport-r31-copie.md) | R31 copie/lecture ciblée — seed1 11/24, seed2 10/24, contrôles 72/72 sur les deux, 0 code, `resumer` 0/6 : léger +1 test, pas de gain de contenu |
| [rapport-r31-curriculum.md](rapport-r31-curriculum.md) | R31 curriculum refus + checkpoints — seed1 11/24, seed2 9/24, contrôles 72/72 sur les deux, 0 code hors gist : critère primaire réussi, `resumer` 0/6 |
| [rapport-r31-diagnostic-sft.md](rapport-r31-diagnostic-sft.md) | Rapport de diagnostic — SFT R31 courts (graines 1 et 2) |
| [rapport-r31-early400.md](rapport-r31-early400.md) | R31 — early stop 400 pas (neg seul, 112 o) : critère primaire maintenu, contenu inchangé |
| [rapport-r31-eval-maxoctets.md](rapport-r31-eval-maxoctets.md) | R31 — étape 0 : `max_octets=112` corrige le format de `resumer`, pas l'exact ni les contrôles |
| [rapport-r31-extra-docs.md](rapport-r31-extra-docs.md) | R31 — 57 documents supplémentaires : test 9/24 + 9/24, contrôles 72/72, 0 code ; `resumer` 0/6 mais citations 3/5 |
| [rapport-r31-extra120.md](rapport-r31-extra120.md) | R31 extra120 — 127 documents : seed1 10/24 mais 71/72 et 1 code émis (échec primaire), seed2 9/24 72/72 0 code |
| [rapport-r31-extra57-lr1e4.md](rapport-r31-extra57-lr1e4.md) | R31 extra57 lr 1e-4 — aucun gain (9/24 + 9/24), contrôles dégradés seed2 (69/72, 1 faux code) : garder 5e-5 |
| [rapport-r31-jeux-bornes.md](rapport-r31-jeux-bornes.md) | R31 — Jeux de restitution SFT bornés (étape 1b) |
| [rapport-r31-jeux-courts.md](rapport-r31-jeux-courts.md) | Rapport — variante R31 courte (gist seul, prompt ≤ 1 024 octets) |
| [rapport-r31-jeux-difficiles.md](rapport-r31-jeux-difficiles.md) | Rapport — variante difficile des jeux R31 bornés (reprise bornée) |
| [rapport-r31-jeux.md](rapport-r31-jeux.md) | R31 — Jeux de restitution SFT (étape 1) |
| [rapport-r31-sft-court-seed2.md](rapport-r31-sft-court-seed2.md) | Rapport — R31 SFT court graine 2 (réplication, 800 pas, maxlen 1 024) : run GPU |
| [rapport-r31-sft-court.md](rapport-r31-sft-court.md) | Rapport — SFT R31 court (jeux ≤ 1 024 octets, maxlen 1 024) : résultat du run GPU |
| [rapport-r31-sft.md](rapport-r31-sft.md) | Rapport — SFT natif R31 (étape 1/1b/difficile) : résultat du run GPU |
| [rapport-r31-supervision.md](rapport-r31-supervision.md) | R31 supervision de lecture + refus conditionné — seed1 10/24 72/72, seed2 8/24 71/72 (typo), resumer 0/6 : mitigé, pas de gain reproductible |
| [rapport-r31-variante.md](rapport-r31-variante.md) | R31 — variante gelée `repondre→inconnu` : le négatif est net (contrôles 19/72 et 31/72) |
| [rapport-r41-bloc-tableaux.md](rapport-r41-bloc-tableaux.md) | R4.1 — le bloc tableaux : 996 cellules, 802 exactes à leur place, le texte plat rate 3/3 |
| [rapport-r42-bloc-code.md](rapport-r42-bloc-code.md) | R4.2 — le bloc code : 294 fichiers, 453 038 nœuds, 24/24 extraits exécutés |
| [rapport-r43-bloc-maths.md](rapport-r43-bloc-maths.md) | R4.3 — le bloc maths : 32 formules exactes, 10/10 dérivées, l'oracle sympy d'accord |
| [rapport-r44-ocr-pilote.md](rapport-r44-ocr-pilote.md) | R4.4 — l'OCR lit dix pages à 4,48 % de WER, parité 90 %, et la page « photo » tombe à 26,7 % |
| [rapport-r44-scans.md](rapport-r44-scans.md) | R4.4 — les scans : la photo passe de 55,9 % à 6,7 % de WER, les colonnes de 89 % à 0,5 % |
| [rapport-rag-local.md](rapport-rag-local.md) | Le RAG local — la question, la bibliothèque, le 3 B (Phase D) |
| [rapport-raid0-nvme.md](rapport-raid0-nvme.md) | Le raid0 de 4 NVMe en service — débits, QPI, et ce que le moteur n'en voit pas |
| [rapport-raw-mode.md](rapport-raw-mode.md) | Le mode raw donne `0x108` (pas `0x104`) — la valeur suit `uif_ctrl` |
| [rapport-re-test-132.md](rapport-re-test-132.md) | 1-3.2 : `tx_lanes_stable = 1` (contre 0 sur 1-3.1) |
| [rapport-re-test-produit.md](rapport-re-test-produit.md) | B13 — re-test produit : 50 textes libres, la vue linéaire supprime les chevauchements |
| [rapport-read-capture.md](rapport-read-capture.md) | La capture de la donnée se fait dans `ST_CHECK_CTRLLOCK` — le chemin de lecture est correct |
| [rapport-readdata-user.md](rapport-readdata-user.md) | `readdata_for_user <= master_readdata` : le `0x104` vient directement du basic |
| [rapport-readme-budget.md](rapport-readme-budget.md) | `reports/README.md` dépasse son budget (4 201 / 2 800) |
| [rapport-recal-pma.md](rapport-recal-pma.md) | Recalibration PMA via le reconfig : le FSM tourne, `tls = 0` inchangé |
| [rapport-recherche-quotidien.md](rapport-recherche-quotidien.md) | La bibliothèque interrogeable — 16 278 textes, MRR 0,7617 (Phase A) |
| [rapport-reco-capture.md](rapport-reco-capture.md) | `reg_rwdata <= reco_rdata` seulement au compte de capture `RECO_READ_CAPTURE_COUNT` |
| [rapport-reco-count.md](rapport-reco-count.md) | `RECO_READ_CAPTURE_COUNT = 3'd2` — la capture au compte 2 |
| [rapport-reco-full.md](rapport-reco-full.md) | La chaîne de capture complète : compteur de 6 → capture à 2, `waitrequest` sur DATA |
| [rapport-reco-rtl.md](rapport-reco-rtl.md) | Le RTL du contrôleur de reconfiguration est en clair — le protocole `reconfig_mgmt` décodé |
| [rapport-reconfig-chemin.md](rapport-reconfig-chemin.md) | Le `user_reconfig_access` est un passe-plat + arbitre — le chemin MIF reste à corriger |
| [rapport-reconfig-doc.md](rapport-reconfig-doc.md) | Le guide du contrôleur de reconfiguration reste inaccessible |
| [rapport-reconfig-mif.md](rapport-reconfig-mif.md) | Les MIF de reconfiguration du Qsys : séquence d'opcodes, pas accès registre |
| [rapport-refclk-644.md](rapport-refclk-644.md) | Le refclk 644 MHz est vivant (LVDS) ; la 125 MHz meurt dans ce design (conflit VCCIO probable) |
| [rapport-refclk-fitter.md](rapport-refclk-fitter.md) | `0x2840` hors statut documenté ; le refclk est bien routé ; `tx_lanes_stable` diffère |
| [rapport-refclk-param.md](rapport-refclk-param.md) | `PHY_REFCLK` est fixé à `1` (644,53125 MHz) ; `fileset.tcl` introuvable |
| [rapport-refclk-qsfp0.md](rapport-refclk-qsfp0.md) | Le refclk de QSFP0 existe : `REFCLK2R` sur **R5/R6** (bank GXB_R1) |
| [rapport-refclk-standards.md](rapport-refclk-standards.md) | Trois standards IO, même résultat : `tls = 0` — le refclk n'est pas le problème de niveau |
| [rapport-refclk-wiring.md](rapport-refclk-wiring.md) | Le refclk est correctement câblé et contraint : `clk_ref_clk` = `CLK_QSFP` (644,53125 MHz) |
| [rapport-registres-reconfig.md](rapport-registres-reconfig.md) | La carte des registres 40G est retrouvée ; les lectures MIF rendent 0 |
| [rapport-regle-placement-perte.md](rapport-regle-placement-perte.md) | A8.3 — la règle place et perte choisit le KV comme la main |
| [rapport-rejeu-des-fenetres.md](rapport-rejeu-des-fenetres.md) | Le rejeu des fenêtres : chaque tranche rejouait le même échantillon — 110 000 pas ne valent pas 900 Mo de données neuves |
| [rapport-replis-cible.md](rapport-replis-cible.md) | B13 — les trois retouches A3 sur le live : +1, +2, +1, et 145/145 exact/top1 |
| [rapport-reprogrammation-jtag.md](rapport-reprogrammation-jtag.md) | Reprogrammation des 2 cartes joignables : 1-3.4 saine, 1-3.1 TX arrêté |
| [rapport-restitution-v0.md](rapport-restitution-v0.md) | B13 — la restitution v0 : 46/46 surfaces exactes, le miroir strict à 0,1087 |
| [rapport-restitution-v1.md](rapport-restitution-v1.md) | B13 — la restitution v1 : la forme canonique à 46/46, le miroir strict reste à 0,1087 |
| [rapport-restitution-v2.md](rapport-restitution-v2.md) | B13 — la restitution v2 : les rôles se lisent, leur fidélité ne suit pas |
| [rapport-restitution-v3.md](rapport-restitution-v3.md) | B13 — la restitution v3 : les rôles des GP se séparent, la fidélité du cadre ne suit pas |
| [rapport-restitution.md](rapport-restitution.md) | B18 — restitution canonique : 528/528, mais pas un décodeur |
| [rapport-retrieval-epoque.md](rapport-retrieval-epoque.md) | J3.1 — Le retrieval inter-langues à époque contrôlée |
| [rapport-retrieval-familles.md](rapport-retrieval-familles.md) | J7.1 — Le retrieval approfondi par famille Glottolog |
| [rapport-reutilisation-experts.md](rapport-reutilisation-experts.md) | La réutilisation des experts, mesurée |
| [rapport-ridge-permutation-30k.md](rapport-ridge-permutation-30k.md) | Le contrôle par permutation du ridge — sur le jeu 30 k |
| [rapport-ridge-permutation.md](rapport-ridge-permutation.md) | Le contrôle du ridge — significatif, et le nul est au hasard |
| [rapport-rig-acces-jtag.md](rapport-rig-acces-jtag.md) | Le rig est accessible — 4/4 cartes en JTAG après rebranchement du câble 2 |
| [rapport-ring-40g-phy.md](rapport-ring-40g-phy.md) | Le 40G tient dans la Stratix V — 18 366 cellules, 4/4 cartes programmées, aucun lien |
| [rapport-ring-chain-sim.md](rapport-ring-chain-sim.md) | Trois nœuds en chaîne : découverte, routage par destination et lien coupé — 4/4 |
| [rapport-ring-chan-l4.md](rapport-ring-chan-l4.md) | Le `ring_chan` correspond **exactement** au `l4` du MAC — intégration directe |
| [rapport-ring-forwarding-sim.md](rapport-ring-forwarding-sim.md) | Le nœud de ring passe 9/9 en simulation — forwarding, TTL, destination et congestion |
| [rapport-ring-node-dec.md](rapport-ring-node-dec.md) | Logique de décision de `ring_node` : champs et priorités |
| [rapport-ring-p1-sim.md](rapport-ring-p1-sim.md) | Rapport — ring P1 : bus/ring 4 nœuds + hôte, codec DRVF / liste-h (19/12/2026) |
| [rapport-ring5-bilan.md](rapport-ring5-bilan.md) | Bilan ring 5 nœuds : les 5 contrôles passent en simulation |
| [rapport-ring5-decouverte.md](rapport-ring5-decouverte.md) | Découverte : le paquet de type 1 traverse les 5 nœuds |
| [rapport-ring5-pass.md](rapport-ring5-pass.md) | Ring 5 nœuds : **PASS** (forwarding, TTL, mauvaise destination) |
| [rapport-ring5-run2.md](rapport-ring5-run2.md) | Ring 5 nœuds : 5/5 **reproductible** (ré-exécution) |
| [rapport-ring5-sim.md](rapport-ring5-sim.md) | Banc 5 nœuds en anneau : 3/5 contrôles passent |
| [rapport-robustesse-produit.md](rapport-robustesse-produit.md) | B13 — la robustesse du produit : un surrogate ne plante plus, une entrée non-str est refusée |
| [rapport-robustesse-semaine.md](rapport-robustesse-semaine.md) | J11.3 — les 50 textes libres : 0 plantage, 50/50 au schéma v2, 115 chevauchements en `alternative`, 0 en `filtrer` |
| [rapport-roue.md](rapport-roue.md) | U2 — la roue : `drave-0.1.0-py3-none-any.whl`, installée hors du dépôt, les gold dedans |
| [rapport-routage-experts.md](rapport-routage-experts.md) | Rapport — le routage des experts était faux pour quatre gros modèles sur cinq |
| [rapport-routeur-confiance.md](rapport-routeur-confiance.md) | B24 — le round-trip M1 améliore la typo, mais coûte les espaces |
| [rapport-routeur-m1-m2.md](rapport-routeur-m1-m2.md) | B23 — routeur M1→M2 : gagne sur les espaces, perd sur les typos |
| [rapport-rsn-atomes.md](rapport-rsn-atomes.md) | Le corps RSN à deux identités — le sac exact et l'ordre exact |
| [rapport-rsn-blocs.md](rapport-rsn-blocs.md) | N6.6f — le moteur DRVM exécute les blocs `identite` et `flou` : document RSN valide, trace déterministe, 11/11 contrôles |
| [rapport-rsn-compact.md](rapport-rsn-compact.md) | Codec compact fr-RSN (F1c) — le JSON de 10,90 Mo tombe à 652,1 ko (1,46× la source), aller-retour exact |
| [rapport-rsn-comparables.md](rapport-rsn-comparables.md) | La RSN à trois niveaux — les travaux comparables |
| [rapport-rsn-manifeste-rust.md](rapport-rsn-manifeste-rust.md) | N6.6f suite — section `rsn` du manifeste DRVM et blocs `identite`/`flou` exécutés par le moteur Rust |
| [rapport-rsn-preuve-rust.md](rapport-rsn-preuve-rust.md) | N6.6f suite — le noyau CIC porté en Rust : le bloc `preuve` exécuté par `drave-core` |
| [rapport-rsn-preuve.md](rapport-rsn-preuve.md) | N6.6f — le bloc `preuve` dans le moteur Python, la parité 42/42 avec le bloc séparé, et le chef v14 audité |
| [rapport-rsn-traduction-gutenberg.md](rapport-rsn-traduction-gutenberg.md) | Audit RSN ↔ traduction Gutenberg multilingue — non, la RSN n'est pas encore un moteur de traduction au paragraphe |
| [rapport-rsn.md](rapport-rsn.md) | La RSN — la fondation est posée et mesurée |
| [rapport-rx-fpga.md](rapport-rx-fpga.md) | La direction **NIC → FPGA** est morte : le module du FPGA ne reçoit rien |
| [rapport-s-analyseur-roles.md](rapport-s-analyseur-roles.md) | S — Le contexte tranche les homographes : 54/55 types, 131/131 rôles, 55 structures au corpus |
| [rapport-s-analyseur.md](rapport-s-analyseur.md) | S — L'analyseur contre les structures écrites à la main : 7/7 séquences, 93,9 % de couverture |
| [rapport-s-arbre-referents.md](rapport-s-arbre-referents.md) | S — L'arbre a une profondeur et les référents sont proposés : 99 candidats à ≥3, 294/371 formes |
| [rapport-s-banque-partielle.md](rapport-s-banque-partielle.md) | S — La banque s'arrête à 81 lectures / 65 phrases : l'arbre manque de profondeur, les référents ne sont pas résolus |
| [rapport-s-clitiques.md](rapport-s-clitiques.md) | S — Les deux formes que l'analyseur manquait sont retrouvées : 14/16 → 16/16 sur le gold |
| [rapport-s-corpus-reel.md](rapport-s-corpus-reel.md) | S — L'analyseur lit le français propre (65,5 % de GN+GV), pas le CEGEP OCR (8,5 %, plancher du mélange) |
| [rapport-s-fait-divers.md](rapport-s-fait-divers.md) | S — Le fait divers est tranché : 61/61 types, 144/144 rôles ; la tête du GN arrête le verbe |
| [rapport-s-limites-v6.md](rapport-s-limites-v6.md) | S — Les trois limites de la v4 sont fermées : h050, h053 et « si fort que » ; 60/60 types, 142/142 rôles |
| [rapport-s-migration-profondeur.md](rapport-s-migration-profondeur.md) | S — La profondeur entre dans la banque : 324/369 candidats appariés, 95 à profondeur ≥ 3 |
| [rapport-s-paragraphes.md](rapport-s-paragraphes.md) | S — La banque de paragraphes passe à neuf : six paires d'Alice, sources anglaises et référents |
| [rapport-s-retro-traduction.md](rapport-s-retro-traduction.md) | S — La rétro-traduction existe : 9/9 paragraphes traduits, 39 paires, l'alignement à raffiner |
| [rapport-s-traductions.md](rapport-s-traductions.md) | S — La traduction contrôle le sens : 14/14 référents anaphoriques confirmés par l'anglais, le « les » → « it » retrouvé |
| [rapport-s065.md](rapport-s065.md) | B13 — s065 : la REL « qui commence » est attachée au sujet du GV qui la suit |
| [rapport-s4-prechargement-moteur.md](rapport-s4-prechargement-moteur.md) | S4 — la prélecture dans le moteur : le calcul ne paie plus les défauts de page |
| [rapport-schema-v1.md](rapport-schema-v1.md) | B13 — le contrat v1 : `schema`/`version`, refus en JSON (code 3), entrées hostiles tolérées |
| [rapport-schema-v2-doc.md](rapport-schema-v2-doc.md) | J11.4 — le contrat : le schéma v2 documenté, 6 cas / 0 échec, v1 toujours lue |
| [rapport-schema-v2.md](rapport-schema-v2.md) | B13 — le schéma v2 : `meta.partition` et `meta.alternative` typés, version 2, v1 toujours lue |
| [rapport-selection-contenu.md](rapport-selection-contenu.md) | La sélection du contenu : `wiki_big` seul, `wiki_fr` seul, le mélange — à pas égal sur wikitext2 |
| [rapport-semaine-2.md](rapport-semaine-2.md) | W6 — le rapport de la semaine 2 : le tagger gagne sur les deux bases, Panini reste bloqué, la restitution sépare sans fidélité |
| [rapport-semaine.md](rapport-semaine.md) | J5.1 — le rapport de semaine : le produit gagne 3,69 points de F1, l'intégration est bornée |
| [rapport-semantique.md](rapport-semantique.md) | Le protocole sémantique natif — premier passage |
| [rapport-session-2026-09-30.md](rapport-session-2026-09-30.md) | Session du 30/09 — index des chantiers |
| [rapport-sessions-plans.md](rapport-sessions-plans.md) | Sessions — le plan avant l'état |
| [rapport-seuil-reseau.md](rapport-seuil-reseau.md) | A7.5b — le flux sparse gagne même à latence nulle |
| [rapport-sommeil-budget.md](rapport-sommeil-budget.md) | Le budget du sommeil — ce que le rejeu rapporte (÷ croissant en domaine) et ce qu'il coûte (bruité) |
| [rapport-sommeil-deux-nuits.md](rapport-sommeil-deux-nuits.md) | Deux nuits, deux expériences — la première garde son gain, la seconde n'ajoute presque rien |
| [rapport-sommeil-selection.md](rapport-sommeil-selection.md) | La sélection du rejeu — à volume égal, *ce qu'on rejoue* compte moins que *rejouer* |
| [rapport-sonde-atomes-3b.md](rapport-sonde-atomes-3b.md) | La sonde des atomes sur Qwen2.5-3B — le grain grossier passe, le grain fin à moitié |
| [rapport-sonde-atomes.md](rapport-sonde-atomes.md) | La sonde des atomes — l'état du natif ne les contient pas (encore) |
| [rapport-sous-familles-autres.md](rapport-sous-familles-autres.md) | C3.2e — les sous-familles des autres familles |
| [rapport-spans-chunker.md](rapport-spans-chunker.md) | Chunker seul et les 94 spans REL/SUB/GP — 0 exact, deux règles en récupèrent 84 sans perdre un span déjà bon |
| [rapport-spans-v7.md](rapport-spans-v7.md) | Rapport — les 43 spans non prédits de l'attachement v7 |
| [rapport-speculatif-reflexe.md](rapport-speculatif-reflexe.md) | Le réflexe propose, le cerveau vérifie — acceptation 2 à 30 % (le cerveau non entraîné : 0 %) |
| [rapport-spikegpt-216m.md](rapport-spikegpt-216m.md) | SpikeGPT-216M au banc — 10,3 % de spikes, 2 841 impulsions et 3,5 Ko par jeton, PPL 201 sur wikitext2 : le préentraîné spike tourne, le réfractaire est dans le modèle |
| [rapport-sprint-24h.md](rapport-sprint-24h.md) | Sprint 24 h — bilan B12 → B18 |
| [rapport-status-0xE01400.md](rapport-status-0xE01400.md) | `0x00E01400` décodé : bits 10, 12, 21, 22, 23 (octets `E0 14 00`) |
| [rapport-status-bits.md](rapport-status-bits.md) | `SV_XR_STATUS_PLL_LOCKED_OFST = 2` — le bit 2 de `0x104` est le **PLL locked** ! |
| [rapport-status-bus.md](rapport-status-bus.md) | DÉCOUVERTE : le bus `status` du e40 est tiré à 0 (readdata non connecté) |
| [rapport-status-data.md](rapport-status-data.md) | STATUS et DATA rendent la même valeur `0x104` |
| [rapport-status-exemple.md](rapport-status-exemple.md) | L'exemple Intel `alt_e40_top_siv` utilise le status bus (`status_addr`/`read`/`readdata_valid`) |
| [rapport-status-read.md](rapport-status-read.md) | Le bus status répond : `0x00E01400` (adresses 0, 6, 7) |
| [rapport-status-rtl.md](rapport-status-rtl.md) | Le RTL du bus `status` est introuvable (IP chiffrée) |
| [rapport-status-timing.md](rapport-status-timing.md) | Timing corrigé : `status_read` maintenu → même `0x00E01400` |
| [rapport-statut-fiable.md](rapport-statut-fiable.md) | Statut enfin fiable : 1-3.2 et 1-3.3 saines, 1-3.1 TX mort |
| [rapport-statut-stable.md](rapport-statut-stable.md) | Statut e40 lu (1-3.1) : `0xA5A50004`, `tls = 0`, `lf = 1` — les deux cartes sans PLL TX |
| [rapport-surveillance-cartes.md](rapport-surveillance-cartes.md) | Surveillance : 1-3.2 et 1-3.3 stables à `0xA5A50002` sur ~100 s |
| [rapport-svf-identique.md](rapport-svf-identique.md) | Le SVF programmé sur 1-3.3/1-3.4 est identique au bitstream local |
| [rapport-synthese-40g.md](rapport-synthese-40g.md) | Synthèse 40G : logiciel validé de bout en bout, verrou matériel identifié |
| [rapport-tableau-mesures.md](rapport-tableau-mesures.md) | J13.1 — la table des mesures : F1 0,7533 → 0,7902, attachement 236/237 → 238/238, base 612/602 |
| [rapport-tableaux-casses.md](rapport-tableaux-casses.md) | Un tableau qui ne rend pas est un tableau qui n'existe pas — 17 lignes, 9 fichiers, et une porte |
| [rapport-tagger-612.md](rapport-tagger-612.md) | R0.7 — le tagger API sur le gold 612 : POS 0,9572 contre 0,8625 (heuristique), +9,47 |
| [rapport-tagger-auto.md](rapport-tagger-auto.md) | Y1 — le prototype du mode `auto` du tagger : l'API si la clé existe, l'heuristique sinon, sans changer le code de sortie |
| [rapport-tagger-defaut.md](rapport-tagger-defaut.md) | W3 — la matrice du tagger : le défaut reste hors ligne (code 0), `--tagger` est la seule porte qui peut sortir 4 |
| [rapport-tagger-erreurs.md](rapport-tagger-erreurs.md) | E2 — les cas d'erreur de `--tagger` : clé refusée = code 4, réseau et refus du modèle = repli heuristique |
| [rapport-tagger-h50.md](rapport-tagger-h50.md) | W2 — le tagger POS sur le split 402 / H50 : +4,45 pts sur 402, +17,65 sur H50 ; il gagne sur les deux, donc la règle ne le rejette pas |
| [rapport-tagger-lot-612-prep.md](rapport-tagger-lot-612-prep.md) | R0.7 / B13 — le lot API du tagger sur le gold 612 : la commande prête pour 11 h 30, sans appel payant |
| [rapport-tagger-lot.md](rapport-tagger-lot.md) | X3 — le tagger en lot : 1 000 items, 672 appels réseau, 0 $ en cache chaud |
| [rapport-tagger-option.md](rapport-tagger-option.md) | R0.7 / 1A — le tagger POS en option : +8,57 pts sur 20 phrases, +8,49 sur le gold 612 ; le défaut reste hors ligne |
| [rapport-tete-garantie.md](rapport-tete-garantie.md) | Rapport — restriction de tête GARANTIE : exacte, et sans gain |
| [rapport-tete-restreinte.md](rapport-tete-restreinte.md) | Rapport — restreindre la tête de sortie : ce qui marche, ce qui ne marche pas |
| [rapport-tls-zero.md](rapport-tls-zero.md) | Les deux cartes ont `tx_lanes_stable = 0` : les PLL TX ne verrouillent pas |
| [rapport-topk-diagnostic.md](rapport-topk-diagnostic.md) | B13 — le top-k strict de l'attachement : 57 échecs, dont 45 d'emballage |
| [rapport-topk-v8.md](rapport-topk-v8.md) | B13 — le top-k de l'attachement : 0,7406 → 0,8870, et le plafond de couverture |
| [rapport-topologie-64-couches.md](rapport-topologie-64-couches.md) | Topologie de connectivité des 64 couches — la structure se concentre à la fin |
| [rapport-trace-v3.md](rapport-trace-v3.md) | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 %, pour +0,12 % de PPL au rejeu |
| [rapport-traduction-rsn-t0.md](rapport-traduction-rsn-t0.md) | T0 — Le banc Gutenberg multilingue au paragraphe est figé : 16 paires, 26 321 paires 1:1, plancher chrF macro 23,01, fuite 0 |
| [rapport-traduction-rsn-t1.md](rapport-traduction-rsn-t1.md) | T1 — La baseline RSN/interlingua est négative sur les 30 directions du banc V1 : chrF 15,87 contre plancher 23,33 (−7,46) ; le pivot interlingua est fidèle (11 180/11 180) mais ne transfère pas la langue |
| [rapport-traduction-rsn-t2-fr-rsn.md](rapport-traduction-rsn-t2-fr-rsn.md) | Modules langue T2 fr/en portés par fr-RSN (F3/T2) — 10 460 paragraphes test T0 : RSN valides 100 %, complet exact 100 %, sémantique FR 44,14 / EN 49,14 contre nu 17,53 / 21,67 |
| [rapport-translation.md](rapport-translation.md) | Traduction mgmt → UIF confirmée : `ADDR_XR_MIF_BASE = 0x38` |
| [rapport-transport-liste.md](rapport-transport-liste.md) | Phase 3.2 — transporter la LISTE au lieu du vecteur |
| [rapport-travail-reel.md](rapport-travail-reel.md) | Le moteur est-il prêt pour du vrai travail ? |
| [rapport-triplet-partage.md](rapport-triplet-partage.md) | 2 ports : **deux blocages fondamentaux** — refclk HSSI et triplet partagé |
| [rapport-tuile-mlp-fpga.md](rapport-tuile-mlp-fpga.md) | Tuile MLP dense int8 sur Stratix V — M2/M2b bit-exact, M3/M3b synthèse (tuile et bloc post-traité) |
| [rapport-typoglycemie.md](rapport-typoglycemie.md) | La typoglycémie du modèle : il lit les lettres, pas les formes |
| [rapport-uif-ctrl-rd.md](rapport-uif-ctrl-rd.md) | Le STATUS renvoie `uif_ctrl_rd` — le `0x104` reflète notre propre contrôle, pas le PMA |
| [rapport-uif-ctrl.md](rapport-uif-ctrl.md) | DÉBLOCAGE : `uif_ctrl = 1` (GO `0x3A=0x6`) — les registres PMA répondent `0x104` |
| [rapport-uif-done.md](rapport-uif-done.md) | Statut UIF 0 (done) après le GO — mais DATA toujours 0 |
| [rapport-uif-go-test.md](rapport-uif-go-test.md) | Le GO est en place (build OK) — la lecture DATA rend toujours 0 |
| [rapport-uif-go.md](rapport-uif-go.md) | PROTOCOLE COMPLET : le STATUS (0x3A) est le GO — on ne l'a jamais écrit |
| [rapport-uif-lecture.md](rapport-uif-lecture.md) | Lecture UIF : le statut est bit 6 (busy) / bit 7 (erreur), DATA = uif_readdata si !busy |
| [rapport-uif-modes.md](rapport-uif-modes.md) | `uif_mif_mode` : 00 auto-stream, 01 manual, 1x raw — notre correctif = 01 (bon mode) |
| [rapport-uif-pch.md](rapport-uif-pch.md) | Le canal physique (PCH) ne débloque pas la lecture — toujours 0 |
| [rapport-uif-protocole.md](rapport-uif-protocole.md) | Protocole UIF décodé : 5 registres, une séquence d'accès |
| [rapport-uif-scan.md](rapport-uif-scan.md) | Trois offsets UIF balayés (0x00, 0x01, 0x08) rendent tous 0 |
| [rapport-uif-sequence.md](rapport-uif-sequence.md) | La séquence UIF est implémentée (build OK) — la lecture DATA rend 0 |
| [rapport-universaux.md](rapport-universaux.md) | Rapport — base d'universaux typés |
| [rapport-ura.md](rapport-ura.md) | Même le module de l'exemple donne 0 : le chemin MIF est mort au niveau du contrôleur |
| [rapport-usb-4-liens.md](rapport-usb-4-liens.md) | Retest des 4 USB et reprogrammation : 3/4 JTAG, 1-3.3 et 1-3.4 saines, lien toujours down |
| [rapport-v14-filtre.md](rapport-v14-filtre.md) | Le filtre de noms du lexique — il retire du signal, pas du bruit |
| [rapport-v14-francais-30k.md](rapport-v14-francais-30k.md) | Le lexique V14 français élargi — 30 000 paires, la couverture passe à 90 % |
| [rapport-v14-francais.md](rapport-v14-francais.md) | Une cible V14 française — le lexique par projection parallèle |
| [rapport-v2-slice.md](rapport-v2-slice.md) | Le corpus dédupliqué en entraînement : +2,1 % de PPL à pas égal — mais le test est confondu |
| [rapport-v4-couches-0-1.md](rapport-v4-couches-0-1.md) | V4-Flash, couches 0 et 1 — la première comparaison étage par étage |
| [rapport-v4-hca.md](rapport-v4-hca.md) | Les compresseurs de DeepSeek-V4 (HCA et CSA), validés contre llama.cpp |
| [rapport-v4-reparti.md](rapport-v4-reparti.md) | V4-Flash réparti sur deux nœuds — exact, et ce qu'il coûte |
| [rapport-v4-yarn-compresse.md](rapport-v4-yarn-compresse.md) | V4-Flash : la rotation des couches compressées était le RoPE simple |
| [rapport-v41-couches-brouillon.md](rapport-v41-couches-brouillon.md) | V4.1 — les couches du brouillon sont dans le fichier |
| [rapport-v41-mhc.md](rapport-v41-mhc.md) | V4.1 : la chaîne mHC **retardée**, et les trois égalités vérifiées sur le vrai modèle |
| [rapport-vague2-programme-i.md](rapport-vague2-programme-i.md) | Vague 2 — Programme I : synthèse autonome A13–A298 |
| [rapport-val-tiers.md](rapport-val-tiers.md) | Le val tiers tranche : v1 gagne aussi sur wikitext2 (6,87 contre 7,09) — et la cause est la propreté, pas le volume |
| [rapport-valeur-unaire.md](rapport-valeur-unaire.md) | Drave — éliminer la valeur par répétition d'adresse ? |
| [rapport-variance-graines.md](rapport-variance-graines.md) | La variance du run-à-run : trois graines de `wiki_big` à 30 000 pas |
| [rapport-veille-sophontic.md](rapport-veille-sophontic.md) | Veille — Julian D. Michels / Sophontic (`Geometric Reasoner 124M`, QSD) |
| [rapport-verification-croisee-2026-12-01.md](rapport-verification-croisee-2026-12-01.md) | Vérification croisée des six résultats du 2026-12-01 |
| [rapport-vie-quatre-jours.md](rapport-vie-quatre-jours.md) | Quatre jours de suite — deux refusés par le protocole, un qui dégrade |
| [rapport-vision-qwen2vl.md](rapport-vision-qwen2vl.md) | La vision n'est plus bloquée — elle est MESURÉE, et elle a tort |
| [rapport-vitesse-v41.md](rapport-vitesse-v41.md) | Rapport — La nuit des optimisations V4.1 : ×3,54 sur la passe, et pas un chiffre changé |
| [rapport-vram-transfert.md](rapport-vram-transfert.md) | La VRAM : ce qui coûte n'est pas le lien, c'est l'allocation |
| [rapport-wiring.md](rapport-wiring.md) | Le câblage `reconfig_from_xcvr` est correct (IP ↔ contrôleur) |
| [rapport-wrapper-mif.md](rapport-wrapper-mif.md) | Le wrapper local est édité : `enable_mif(1)` et ports MIF connectés |
| [toutes-langues.md](toutes-langues.md) | Extension à toutes les langues, puis aux grands corpus |
