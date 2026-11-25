# 2026-11-24

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-11-24/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**53 commits** · **6 session(s)** · **8 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| attention | 1 | [attention.md](attention.md) |
| distribue | 11 | [distribue.md](distribue.md) |
| docs | 12 | [docs.md](docs.md) |
| memoire | 6 | [memoire.md](memoire.md) |
| mesures | 8 | [mesures.md](mesures.md) |
| modele | 8 | [modele.md](modele.md) |
| moteur | 4 | [moteur.md](moteur.md) |
| portes | 3 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `2abacbb9-10cb-4862-923d-18bf7068bef9` | Optimisation Drave natif par adressage Huffman | 2026-11-24 07:38 | 0.0 h | [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md) |
| `4586c3b7-b963-4483-8177-54150a075c38` | Stratégies DRave natif sur FPGA | 2026-11-24 19:12 | 0.7 h | [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md) |
| `a9775987-49a7-4c03-82b1-375e8f0c5e03` | Clôturer les sessions du workspace | 2026-11-22 09:31 | 47.5 h | [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md) |
| `b241c85d-2496-429c-b70e-fb63308fca7c` | Tu es le sous-agent « | 2026-11-24 08:25 | 0.3 h | [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md) |
| `f0a900f6-8039-4d1e-b9c5-c2526111472c` | Optimisation flux événements par coalescence | 2026-11-24 20:10 | 2.3 h | [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md) |
| `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` | Optimisation Drave natif par adressage Huffman | 2026-11-24 07:39 | 16.3 h | [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 08:06 | `87a86ead` | MOTEUR — LE DÉCODEUR RUST DE LISTE-H EST LÀ : MÊME PERPLEXITÉ QUE NUMPY (3,5843 SUR 180 OCTETS, 284,1022 SUR LE PETIT MODÈLE) ET REFUS D'UNE QUANT INCONNUE (CODE 3) ; DIAGNOSTIC — QUATRE HYPOTHÈSES TOMBENT (ROUTAGE, PAS, INIT, BUDGET), LE MASQUE CHANGE LA DYNAMIQUE ET PERSONNE NE LA REPRODUIT |
| 08:37 | `355498e3` | CAMPAGNE — LE 34 M TRANCHE (DENSE 2,0924, MASQUÉ 2,2207 : +0,128, LA PARCIMONIE PERD AU-DESSUS DE ~11 M) ; LA LOCALISATION MONTRE QUE L'ENTRÉE DU FFN PORTE L'EFFET (GATE+UP SEULS : 2,7726, MIEUX QUE LES TROIS) ET LE MIROIR À 6 000 PAS S'INVERSE (0,994 CONTRE 0,982 DE MOTS VALIDES) |
| 08:41 | `ceabf8c3` | ÉTAT — L'EN-TÊTE PASSE AU 24/11 : DÉCODEUR RUST, LE 34 M TRANCHE À ~11 M, LA LOCALISATION DIT QUE L'ENTRÉE DU FFN PORTE L'EFFET |
| 08:49 | `dc6270eb` | CORRECTION — LE BASCULEMENT N'EST PAS LA TAILLE, C'EST LA RECETTE : LE MÊME MODÈLE DE 2,76 M DONNE −0,754 (192/16/1e-3) ET +0,304 (256/32/5e-4), SOIT 1,06 BPB DE BASCULE ; LA COURBE DE CAPACITÉ ÉTAIT CONFONDUE, LE CODE D'ADRESSES N'EST PAS AFFECTÉ |
| 08:52 | `f8c49c95` | ÉTAT — LA PUCE RESPECTE LE BUDGET (3 999 MOTS) ET LE COMPTEUR DES JSON EST À JOUR |
| 08:57 | `53fb1a29` | VEILLE — INKLING 2 MINI : LA BOUCLE DU MILIEU AVEC PORTE NULLE (LE DEGRÉ DE LIBERTÉ QUI MANQUE À --recurrence-max), LA COMPTABILITÉ DES PASSES, LE NVFP4/ÉLAGAGE/TRANSITIF ; 3 EXPÉRIENCES POUR DRAVE |
| 09:05 | `7b57626d` | SYNTHÈSE — L'AVANTAGE DU MASQUE EST UN ARTEFACT DE PAS : LE PLAN 2×2 (1,85 / 2,76 / 11,3 M × DEUX RECETTES) MONTRE QUE LE SIGNE SUIT LE lr (1e-3 : MASQUÉ −0,45 À −1,32 BPB ; 5e-4 : DENSE +0,28 À +0,38) ; LE MASQUE AMORTIT UN PAS TROP GRAND, AU PAS JUSTE LE DENSE GAGNE PARTOUT |
| 09:11 | `329fc727` | SYNTHÈSE — LE CHANTIER LISTES SE CLOS SUR LA QUALITÉ : LA PARCIMONIE N'APPREND RIEN (LE SIGNE SUIT LE lr), CE QUI SURVIT EST LE CODE D'ADRESSES (−1,35 À −1,41), LE FORMAT (÷3,7 À ÷12,5, QUASI SANS PERTE) ET LES DEUX DÉCODEURS ; LA QUESTION PASSE À L'EXÉCUTION ET À LA DISTRIBUTION |
| 09:19 | `5b379db1` | EXÉCUTION — LE CREUX NE GAGNE QUE 10 % SUR GPU (×1,09 AU LOT 1, ×1,32 AU LOT 64) ET PERD AU-DELÀ (×0,52 À 25 %, ×0,32 À 40 %), SUR CPU IL PERD ×2 ; LE GAIN ROBUSTE EST LA DISTRIBUTION (BUS ÷5 À ÷6,7) — LE FORMAT SE JUSTIFIE PAR LE BUS, PAS PAR LA QUALITÉ |
| 09:22 | `d5e8c16f` | ÉTAT — LE BUDGET REPASSE SOUS 4 000 MOTS |
| 09:29 | `bf59865f` | EXÉCUTION — LA DISTRIBUTION EST MESURÉE SUR LES ACTIVATIONS : LE K-WTA GARDE 25 %, LA LISTE COÛTE ×2,67 MOINS D'OCTETS QUE LA RANGÉE DENSE, IDENTIQUE SUR LES SIX BLOCS ; LE RAPPORT SUIT LA DENSITÉ |
| 09:33 | `303eba5f` | JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI RESTENT SONT MESURÉS (EXÉCUTION ×1,3 SUR GPU, DISTRIBUTION ×2,67) |
| 09:39 | `44ca0bb6` | EXÉCUTION — LA MESURE EST REFAITE AU REPOS : LE CREUX GAGNE ×2,12 AU LOT 1 (ET NON ×1,09, PRIS PENDANT DEUX ENTRAÎNEMENTS) ET ×1,29 AU LOT 64 À 10 % ; LE BSR TRITON EST PIRE QUE LE DENSE (×0,5) |
| 11:54 | `0a32c0be` | A2.6 — LES EXPERTS EN CLUSTERS SONT COMPTÉS : LE SCAN PAR SUFFIXE SOMME LES CLUSTERS (144 OCTETS POUR DEUX, 72 PAR JETON À 2/4 EXPERTS), 149 TESTS VERTS, LA PORTE A2.6 RESTE VERTE ; LE DÉFAUT « SCAN VIDE » EST FERMÉ, RESTE LA DÉCISION |
| 12:01 | `7587e549` | ÉTAT — LA PUCE A2.6 SE RESSUERRE, T0 REVIENT À 4 000 |
| 12:18 | `d3e9258d` | A2.6 — LA DÉCISION EST BRANCHÉE : LA RÈGLE DIT LE SUPPORT ET LE CACHE SUIT (VRAM 1,10 Go/JETON → CACHE 29 Go ; BUDGET 0,05 s → REFUS NOMMÉ), VÉRIFIÉ SUR LE VRAI 30 B ; A2.6 EST CLOS (VOIT, COMPTE LES CLUSTERS, NOMME, DÉCIDE) |
| 12:24 | `0bca5c7a` | A2.6 — DRAVE_COUT_MAX_S ENTRE DANS VARS_LUES (LE TEST LE RÉCLAMAIT : TOUTE LECTURE DRAVE_* DOIT ÊTRE DÉCLARÉE), 149 TESTS VERTS |
| 12:28 | `3ed968d1` | A2.6 — CLOS : LA RÈGLE VOIT, COMPTE LES CLUSTERS ET DÉCIDE ; LA ROADMAP DÉSIGNE A6.2 (LE MOE 18,56 Go) ET LE NOYAU STRUCTURÉ DES LISTES |
| 14:38 | `11c5ac5d` | PORTES — PASSE DU 24/11 : 93 PORTES, 90/3 ; INDICE ET MELANGE STRUCTURELLES ; SESSIONS DE CIRCONSTANCE (UN MANDAT MORT PASSÉ EN PAUSE, LE COURANT RAFRAÎCHI) ET REPASSÉE VERTE ; DRVM-LISTES ET CODEC-LISTES VERTES |
| 16:06 | `e415b479` | A6.2 — LE MOE LIT SON MODÈLE ENTIER PAR PASSE : 17,3 Go À LOT 1 COMME À LOT 192, LE LOT ACCÉLÈRE LE CALCUL (+31 %) MAIS NE DIVISE PAS LES LECTURES, ET UN CACHE RAM DE 4 Go NE CHANGE RIEN ; LA LOI D'ACTIVITÉ, TELLE QUELLE |
| 16:10 | `622869fc` | ÉTAT — A6.2 ET A5 FUSIONNENT EN UNE PUCE (DIX PUÇES, BUDGET TENU) |
| 16:42 | `94c4949a` | A6.2 — CORRECTION : LES 17,3 Go SONT LE CHARGEMENT, PAS LES LECTURES D'EXPERTS ; LE LOT (1/8/192), LA LONGUEUR (192/1 024 JETONS), LE CACHE RAM (0/4/16 GO) ET MÊME DRAVE_PRELIRE=0 NE CHANGENT RIEN — LA MESURE D'ACTIVITÉ DEMANDE UN CHARGEMENT EN FLUX, QUI EST LE VRAI BLOCAGE DE LA RÉSIDENCE |
| 16:49 | `ab814c36` | A6.2 — LE CONTRÔLE D'UNE COUCHE : 1,96 Go LUS POUR 1 COUCHE CONTRE 17,3 POUR 48 (1/8,8, PAS 1/48) — LA LECTURE EST DU CHARGEMENT ; L'ÉTAT DÉSIGNE LA NUIT ET LE FLUX |
| 16:54 | `f535e30b` | NUIT — LE PROGRAMME EST PRÊT (LE PAS À 3 GRAINES AUX DEUX TAILLES, LES 6 000 ET 10 000 PAS), LA TABLE AUTOMATIQUE AUSSI ; A2.6 CLOS ET A6.2 CORRIGÉ AU JOURNAL |
| 16:59 | `55ce8895` | ROADMAP — A6.2 N'EST PLUS « LIBRE » MAIS « MESURÉ » : LES 17,3 GO SONT LE CHARGEMENT, LE FLUX EST LA PROCHAINE PIÈCE ; L'EN-TÊTE PASSE À 17 H 05 |
| 17:02 | `f8add58f` | ÉTAT — L'EN-TÊTE SE RESSUERRE (3 996 MOTS) |
| 17:14 | `845022eb` | NUIT — LE PROGRAMME COMPLET (11 RUNS PAR CHAÎNE : LE PAS À 3 GRAINES AUX DEUX TAILLES, 6 000 ET 10 000 PAS, PUIS LE 34 M À 10 000) ET SON LANCEUR ; TEST DE FUMÉE PASSÉ SUR LA COMMANDE EXACTE |
| 17:17 | `6aaec594` | ÉTAT — EN-TÊTE RESSERRÉ (3 996 MOTS) |
| 17:42 | `60b192c2` | BALAYAGE — LA BASCULE DENSE/MASQUÉ EST UNE BIFURCATION À lr ≈ 7e-4 : LE DENSE SE DÉGRADE AU-DELÀ (3,13 → 3,58 → 3,85) QUAND LE MASQUÉ RESTE STABLE (3,16 → 2,86 → 2,82) ; AU MEILLEUR PAS LE DENSE GAGNE DE 0,035 BPB — LE « GAIN DU MASQUE » EST UN GAIN DE STABILITÉ |
| 18:03 | `26431ec7` | BISECTION — LA BASCULE EST ENTRE 5e-4 (+0,035) ET 6e-4 (−0,327), LE SEUIL EST ~5,5e-4 ET NON 7e-4 ; LE DENSE CASSE AU-DELÀ, LE MASQUÉ CONTINUE DE S'AMÉLIORER (2,82 À 2e-3) |
| 18:18 | `2b66f38a` | PORTES — DEUX PASSES LE 24/11, 93 PORTES 90/3 CHACUNE ; INDICE ET MELANGE STRUCTURELLES, SESSIONS CIRCONSTANCIEL (HEARTBEAT DE LA SESSION COURANTE, RAFRAÎCHI, VERT APRÈS) |
| 18:21 | `8e5dac7d` | ÉTAT — EN-TÊTE RESSERRÉ (3 998 MOTS) |
| 18:27 | `7c1e3567` | A6.2 — LE CONTRÔLE À CHAUD : UNE SECONDE EXÉCUTION RELIT 16,1 Go (31 510 888 BLOCS) — CHAQUE DÉMARRAGE RELIT LE MODÈLE, C'EST BIEN LE CHARGEMENT |
| 18:30 | `2d5dac1f` | ÉTAT — EN-TÊTE RESSERRÉ (3 999 MOTS) |
| 18:49 | `3daef52c` | MIROIR AU PAS JUSTE — LE DENSE GAGNE À L'ENTRÉE (3,1280 CONTRE 3,1630) ET À LA SORTIE (0,951 CONTRE 0,868 DE MOTS VALIDES) : LE GAIN DU MASQUE À lr ÉLEVÉ ÉTAIT UN ARTEFACT DE STABILITÉ, LE MIROIR NE LE SAUVE PAS ; LA NUIT SAUVE SES POINTS DE CONTRÔLE |
| 19:47 | `ed902a66` | ÉTUDE FPGA — LE NATIF 11 M EST UNE MACHINE D'ATTENTION (84 % DE L'ARITHMÉTIQUE, 42 % DES OCTETS), PAS UN FFN CREUX (6 %, 15 %) : SIX STRATÉGIES, LE FIT À 4,09 MO AVEC LA FENÊTRE 256, ET M0/M1 AVANT LE RTL |
| 19:50 | `9537f909` | ÉTAT — LE RUN DE NUIT A ÉCRIT UN JSON DE PLUS ; LE COMPTEUR SUIT LE DISQUE |
| 20:15 | `50867348` | NUIT PHASE A — LE SIGNE SUIT LE PAS À 11,3 M AUSSI, 3 GRAINES : −1,25 BPB À 1e-3 (25 ÉCARTS-TYPES), +0,008 À 5e-4 (ÉGALITÉ) ; LA BIFURCATION N'EST PAS UNE AFFAIRE DE PETIT MODÈLE |
| 20:18 | `46911415` | ÉTAT — 3 999 MOTS |
| 20:22 | `4bfc6bd8` | ÉTAT — 3 997 MOTS |
| 20:46 | `ca135a6e` | COALESCENCE — L'ADDITION AVANT SORTIE NE PAIE QUE SI LES ADRESSES SONT LES MÊMES : LE JOINT EXACT DIVISE LE FLUX PAR 2 SANS PERTE (PPL 27,5080 CONTRE 27,5087), LES ADRESSES VOISINES COÛTENT ×5,73 À ÷2 (ET SANS ADDITION FAIT MIEUX : ×2,64) |
| 20:49 | `5583fbe0` | JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR |
| 21:52 | `36844f0c` | NUIT PHASE B — À 34,3 M, lr 1e-3 FAIT DIVERGER LE DENSE (4,21 CONTRE 2,13 À SON OPTIMUM, +2,09) QUAND LE MASQUÉ TIENT (2,31) : L'ÉCART DU MASQUE GRANDIT AVEC LA TAILLE AU PAS INSTABLE (−1,25 → −1,91) ET RESTE PETIT AU PAS JUSTE — SIGNATURE D'UN PROBLÈME DE STABILITÉ |
| 21:59 | `c18d9ed2` | CONSOLIDATION EFFÉRENTE — UNE LISTE PAR DESTINATION, SANS PERTE : ÷886 D'ADRESSES (793 958 → 896) ET ÷355 D'OCTETS SUR LE FRAME DE POIDS, 30/30 FRAMES EXACTES ; MAIS 1,7×/9× LE FRAME D'ACTIVATION QUAND LE DESTINATAIRE A LES POIDS |
| 22:02 | `98700a7c` | JOURNAL — LE 24/11 : LA CONSOLIDATION EFFÉRENTE EST MESURÉE (÷886 ADRESSES, ÷355 OCTETS, 30/30 EXACTE) ; LE FRAME CONSOLIDÉ RESTE 1,7×/9× L'ACTIVATION SI LE DESTINATAIRE A LES POIDS |
| 22:19 | `feecaa12` | NUIT — LA LONGUEUR, 3 GRAINES : LE CREUX NE RATTRAPE PAS, L'ÉCART PASSE DE 0,2272 (3 000 PAS) À 0,2797 (6 000 PAS), SOIT +0,052 BPB À 7,8 σ ; LE DENSE EST À 1,8912 ± 0,0063, LE HUBS À 2,1709 ± 0,0176 |
| 22:23 | `e972f793` | ÉTAT — COMPTEURS (854 FICHES, 1 227 JSON) |
| 22:27 | `51693212` | JOURNAL — MAP-FOLD : LA CONSOLIDATION EST DIRECTION-AGNOSTIQUE (MÊME FRAME, MÊMES PRÉ-ACTIVATIONS 30/30) ; LE MODE EST UN WORKING SET (PULL SI S<D, PUSH SI D<S), LE FPGA RESTE BORNÉ PAR LES ÉVÉNEMENTS |
| 22:43 | `9e28126e` | NUIT — LA LONGUEUR SE STABILISE : L'ÉCART DENSE/CREUX PASSE DE 0,227 (3 000) À 0,280 (6 000, 3 GRAINES) PUIS 0,268 (10 000) — UN COÛT FIXE D'ENVIRON +0,27 BPB, NI RETARD NI DIVERGENCE |
| 22:47 | `cc923a68` | ROADMAP — LES LISTES : LE SIGNE SUIT LE PAS, L'ÉCART EST UN COÛT FIXE (+0,27), LE FORMAT VIT PAR LE BUS ; LA LIGNE A PASSE AU 24-25/11 |
| 23:43 | `9cf0f7ff` | NUIT PHASE E — LE COÛT DE LA PARCIMONIE DÉCROÎT AVEC LA TAILLE : À 10 000 PAS, LE 34,3 M PAIE +0,118 BPB QUAND LE 11,3 M PAIE +0,268 ; LE « COÛT FIXE » EST FIXE À 11,3 M, PAS EN GÉNÉRAL — À L'INVERSE DE L'INSTABILITÉ DU PAS |
| 23:47 | `3cc8238a` | ÉTAT — LA PUCE LISTES SE COMPACTE (3 995 MOTS) |
| 23:51 | `a6286564` | JOURNAL — LA NUIT DU 24-25 : LE PAS TRANCHE À 3 GRAINES ET AUX DEUX TAILLES (À 1e-3 LE DENSE DIVERGE À 34 M, +2,09), LA LONGUEUR STABILISE (+0,27 À 11 M, +0,12 À 34 M), LE MIROIR CONFIRME |

## Le récit de la journée (écrit à la main)

<!-- notes -->
### La nuit du 24 au 25 : le pas tranche, à 3 graines et aux deux tailles (19 h 30 → 23 h 35)

**Phase A — 11,3 M, 3 graines** : à `lr` 1e-3 le masqué gagne **−1,25 bpb** (25 écarts-types),
à 5e-4 le dense reprend **+0,008** (égalité). **Phase B — 34,3 M, 3 graines** : à 1e-3 le dense
**diverge** (4,21 bpb, +2,09 par rapport à son propre optimum) quand le masqué tient (2,31) ; à
5e-4 le dense gagne **+0,093**. L'écart du masqué **grandit avec la taille au pas instable**
(−1,25 → −1,91) et **reste petit au pas juste** : c'est la signature d'un **problème de
stabilité**, dont l'ampleur croît avec le modèle.

**La longueur** : à 11,3 M, l'écart passe de 0,227 (3 000 pas) à 0,280 (6 000, 3 graines) puis
0,268 (10 000) — un **coût stable**, pas un retard qu'on rattrape. **Mais il dépend de la taille** :
à 10 000 pas, le **34,3 M paie +0,118** quand le 11,3 M paie +0,268 — le coût de la parcimonie
**décroît avec la taille**, à l'inverse de l'instabilité du pas.

**Le miroir au pas juste** : le dense gagne aussi à la sortie (0,951 contre 0,868 de mots valides).

**La bascule, à la bisection** : entre 5e-4 (+0,035) et 6e-4 (−0,327) à 2,76 M — le seuil est
**~5,5e-4**, pas 7e-4.

Fiche : [campagne](../../reports/rapport-campagne-w2048.md).

### A2.6 clos, A6.2 mesuré — et corrigé (15 h → 17 h)

**A2.6 est clos.** Les experts en **clusters** sont comptés (le scan cherchait le nom exact, le
Gguf fusionné préfixe : il rendait 0), et la **décision** est branchée — la règle dit le support,
le cache suit. Vérifié sur le vrai 30B : `1.10 Go/jeton · 156.9 ms → VRAM`, cache de 29 Go ;
budget 0,05 s → refus nommé. Le test `les_vars_lues_sont_completes` a attrapé `DRAVE_COUT_MAX_S`
avant qu'il ne pourrisse la liste des variables.

**A6.2, première lecture** : 17,3 Go lus par passe de 192 jetons, que le lot soit 1, 8 ou 192 ; le
lot accélère le calcul (+31 % de tok/s) mais ne divise pas les lectures ; un cache RAM de 4 Go
ne change rien.

**Puis la correction, qui est le vrai résultat** : ces 17,3 Go sont **le chargement**, pas les
experts. Trois contrôles le disent : la longueur (1 024 jetons → 17,6 Go), le cache (16 Go →
17,37), et `DRAVE_PRELIRE=0` (17,37). Le contrôle d'une seule couche (1,96 Go pour 1 couche
contre 17,3 pour 48) confirme que la lecture est du chargement. **La mesure d'activité demande un
chargement en flux** — c'est le vrai blocage de la résidence 16 GiB.

**La nuit est programmée** (19 h 30 → 0 h) : le pas d'apprentissage à **3 graines** aux deux
tailles (11,3 M et 34,3 M) et aux deux pas (1e-3, 5e-4), plus les 6 000 et 10 000 pas du chantier
listes ; la **passe de portes** est programmée à 5 h, pour finir avant 8 h.

Fiches : [A2.6](../../reports/rapport-a2.6-branchement.md), [A6.2](../../reports/rapport-a6.2-residence.md).

### A2.6 clos : la règle voit, compte les clusters et décide (12 h)

**Les clusters.** `octets_experts_par_jeton` cherchait les tenseurs d'experts au nom exact ;
dans un Gguf fusionné ils sont préfixés (`cl2/blk.7.ffn_gate_exps.weight`), donc le scan rendait
**0** et la règle refusait de trancher. Elle cherche par **suffixe** et **somme** : le test
synthétique (deux clusters, 144 octets, 72 par jeton à 2/4 experts) le prouve, 149 tests verts.

**La décision.** La règle ne dit plus « refuse ou passe », elle dit le **support**, et le cache
suit : `Vram` crée le cache, `Ram` le refuse (« le support est la mémoire, pas la carte »), `Err`
ne crée rien. Vérifié sur le vrai 30B : budget 1,0 s → `1.10 Go/jeton · 156.9 ms → **VRAM**` et
un cache de 29,0 Go ; budget 0,05 s → **refus nommé**. La branche `Ram` reste couverte par la
règle, pas par une exécution (la VRAM libre dépasse toujours les 1,10 Go/jeton ici).

**Le test qui a attrapé mon oubli** : `les_vars_lues_sont_completes` a refusé `DRAVE_COUT_MAX_S`
tant qu'il n'était pas dans `VARS_LUES` — la liste des variables lues ne pourrit pas en silence.

Fiche : [A2.6](../../reports/rapport-a2.6-branchement.md).

### Le moteur, puis la nuit, puis le matin (23 h 27 → 9 h 30)

**Le décodeur Rust.** `liste-h` est maintenant décodé par les **deux** moteurs : même table de
préfixes, mêmes codes canoniques, et la **même perplexité** (3,5843 sur 180 octets du val,
284,1022 sur le petit modèle de la porte). Le moteur refuse toujours une `quant` inconnue (code 3,
nommée). Le format est donc exécutable, pas seulement lisible.

**La nuit.** Le 34 M est lancé à 7 h 40 : dense **2,0924**, masqué **2,2207** — la parcimonie
perd. Et la localisation montre que c'est l'**entrée** du FFN qui portait l'effet au petit régime
(gate+up seuls : 2,7726, mieux que les trois masqués).

**Le matin, la correction.** Le plan **2×2** (trois tailles × deux recettes) tranche : le signe
de l'écart **suit le pas d'apprentissage**, pas la taille. À `lr` 1e-3 le masqué gagne de 0,45 à
1,32 bpb ; à `lr` 5e-4 le dense gagne de 0,28 à 0,38 **partout**. Le masque **amortit un pas trop
grand** (à 11,3 M le dense à 1e-3 donne 3,84 contre 2,11 à 5e-4) : il n'apprend rien de plus.

**Ce qui reste, et qui n'est pas rien** : le code d'adresses (préfixe −1,35 à −1,41), le format
(÷3,7 à ÷12,5, quasi sans perte), et les deux autres axes — mesurés : **exécution creuse ×1,09 à
×1,32 sur GPU à 10 %** (et ×0,5 sur CPU), **distribution ×2,67 sur les activations réelles**
(k-WTA à 25 %), **×5 à ×6,7** sur les poids à 10 %.

Fiches : [moteur](../../reports/rapport-drvm-listes.md), [campagne](../../reports/rapport-campagne-w2048.md),
[exécution](../../reports/rapport-execution-creuse.md), [natif](../../reports/rapport-natif-listes-12m.md).

### Inkling 2 Mini → Drave (8 h 30 → 8 h 55)

Le sous-agent a rendu [`reports/rapport-inkling-2-mini.md`](../../reports/rapport-inkling-2-mini.md)
(249 lignes) : la boucle du **milieu** avec une **porte nulle à l'init** (le degré de liberté qui
manque à `--recurrence-max`), la comptabilité des passes, le NVFP4 (pas de FP4 sur Turing), l'élagage
(empreinte, pas lectures), le transitif natif. Trois expériences : comptabilité (1 s), boucle du
milieu (≈ 8 min GPU), transitif (≈ 6 min GPU). Vérifié : flags `--partage`/`--enseignant`/`--alpha-distill`/`--recurrence-max`/`--elagage` ; 82,9/88,4 et 354,88 M dans les fiches ; `--elagage 0.625`.
<!-- /notes -->
