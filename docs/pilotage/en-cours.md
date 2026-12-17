# En ce moment

**Mis à jour : 2026-12-17, 15 h 50 HNE (**N1 neural naturel 10×** 13/61 exact 21,31 %, F1 0,474 ; **N4.9** inédites 9/20 ; **N2** porte 2,6835 re-pinnée, palier 1 v4 non validé ; **N6.6f preuve** Python+Rust 42/42 ; **D** 3/3 DE intégrées ; N6.7 OCR FR 0,477 ; **1 127 f. / 1 604 JSON**)**

> **État courant, pas histoire** : une sous-section par session active ; preuves et plan plus bas (**La carte**).
> **Comment lire** : identifiants (`A6.2`, `B13`, `J4`) et sigles : [roadmap](roadmap.md) § « Lire les identifiants ».
> **Qui écrit ici** : **une** session à la fois ; `python3 tools/sessions.py --status` avant d'écrire.

## Sessions en cours

### Session `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — Travaux non-FPGA *(active)*

- **Id** : `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` — [`plan.md`](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/plan.md).
- **Rôle** : **N6.6f + natif non-FPGA** — blocs RSN, N1 neural, N2/N4, D.
- **Plan** : N6.6f (preuve Python+Rust fait) ; journée 17/12 : N1 naturel 10×, N4, N2, surface/adapter/décodage, N6.7, D.
- **Ambition** : que le moteur exécute le contrat RSN et que le natif soit mesuré sans illusion.
- **Objectif final** : cibles du 17/12 mesurées, écrites, committées avant 17 h.
- **Stratégie** : sous-agents 2–4 par vague, mesures, fiches, portes.
- **Ce qu'elle fait** : N1 neural naturel 10× (13/61, F1 0,474) ; N4.9 analogues 9/20 ; N2 re-pin 2,6835 + v4 ; N6.6f preuve Python+Rust 42/42 ; surface neutre, adaptateur, décodage ; N6.7 OCR FR ; N2 plongement + sonde ; D ; budgets docs.
- **Ce que font les autres** : Programme I clôturée 17/12 ; Coût en pause (Windows).
- **Prochaine action** : N1 neural naturel (corpus encore plus grand, objectif contrastif/décodage rôles) ; intégration avec repli seulement si seuil tenu.
- **Bloquants** : aucun.
- **Journal** : [la session](../../journal/sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/).

### Session `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — Programme I *(active — reprise 17/12 après-midi)*

- **Id** : `e860c41f-001c-405e-9c7f-5fa3ae4d492b` — [`plan.md`](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/plan.md).
- **Rôle** : **Programme I** — formats, actions, interactions, socle sémantique neutre (Panini-FS).
- **Plan** : [`programme-i.md`](programme-i.md) · [`plan-interactions.md`](plan-interactions.md).
- **Ambition** : formats et actions = surfaces comme les langues.
- **Stratégie** : classique, zéro dépendance ; Panini-FS = socle neutre ; natif après corpus/A-B.
- **Objectif final** : I0–I3 livrés et mesurés.
- **Ce qu'elle fait** : I01–I12 clos/mesurés (I09 négatif drave-n0, I12 adaptateurs/FUSE) ; A301b–A312 ; finitions I12 (bail worker, PBKDF2 50k, FUSE env/multi-chemins) ; A6.2 HC compté (1,638 M val/jeton, 838,9 Mo/passe 128) ; [journée 17/12](../../reports/rapport-journee-17-12.md).
- **Ce que font les autres** : `5bfd42e1` poursuit N/natif.
- **Prochaine action** : consolidation/push `s/v7` ; optionnel : routage appris A6.2 avec le flux, tête DRVM (`torch`/B13-T15), ACME.
- **Bloquants** : B13 gold de pensée T15 pour I09, Panini-FS Q9 pour I12.
- **Journal** : [la session](../../journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/).

### Session `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Coût & agent local *(en pause)*

- **Id** : `a9775987-49a7-4c03-82b1-375e8f0c5e03` — [`plan.md`](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/plan.md).
- **Rôle** : **Coût** — les deux usages de DeepSeek, la fenêtre, l'agent local.
- **Plan** : règle 12, deux compteurs, agent local (Windows, session longue, routeur, préemption).
- **Ambition** : le prix d'une tâche en deux lignes ; la nuit n'est plus « gratuite » par convention.
- **Stratégie** : mesurer, corriger la règle, porter l'agent local sur Windows.
- **Objectif final** : deux compteurs, une règle de nuit explicite, une fiche chiffrée avec contrôle.
- **Ce qu'elle fait** : rien — **en pause** (Windows manque).
- **Ce que font les autres** : N (palier 1) ; R (J4).
- **Prochaine action** : **Windows** (test, ufw, BYOK 4.1) ; session longue, routeur, préemption.
- **Bloquants** : une machine Windows.
- **Journal** : [la session](../../journal/sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/).

## Ce qui est en cours

**Programme I — les interactions (17/12).** 12 mesurées : I01 [144/144](../../reports/rapport-i01-formats.md) · I02 [12/12, 8/8](../../reports/rapport-i02-actions.md) · I03 [36](../../reports/rapport-i03-interaction.md) · I05 [9/9](../../reports/rapport-i05-modules.md) · I10 [12/12, 15/15](../../reports/rapport-i10-interfaces.md) · I11 [12/12](../../reports/rapport-i11-cas-usage.md) · I04 [10/10](../../reports/rapport-i04-executeur.md) · I06 [10/10](../../reports/rapport-i06-socle.md) · I07 [12/12](../../reports/rapport-i07-corpus-interactions.md) · I08 [4→1, 8/8](../../reports/rapport-i08-promotion.md) · I09/I12 [clos 17/12](../../reports/rapport-journee-17-12.md) · A3 60/5, A4 27/27.

**Modèle natif à 3 niveaux (15/12).** N1/N2/N3 fonctionnels : 22/22, porte 99, miroir réel 28/64 ([fiche](../../reports/rapport-modele-natif-3-niveaux.md)).

**N1 neural — gabarits (15/12).** **100 %** aléatoire (1000/1000), **99,28 %** lexical (1382/1392), bout en bout 400/400, gabarit tenu 83,5 %, hors gabarits 1–3/61 ; QA neural 15 % vs N3 100 % ([fiche](../../reports/rapport-n1-neural.md)).

**N1 neural — naturel 10× (17/12).** 45 000 paires multi-sources, 1 000 val/test, **500 externe**, 61 réelles exclues, mélange 44k (40k nat + 4k synthétique), normalisation 12,37 % rôles / 14,82 % faits. **base 16k** : réel 12/61 (19,67 %), F1 0,474 ; littérature 7,67 %/F1 0,312 ; externe 5,4 %/F1 0,273. **24k** : réel **13/61 (21,31 %)**, F1 0,474 ; littérature 5,33 %/F1 0,323 ; externe 4,6 %/F1 0,294. **32k** : réel 11/61 (18,03 %), **F1 0,505** ; littérature **32/300 (10,67 %), F1 0,380** ; externe **33/500 (6,6 %), F1 0,354** ; gabarits 96–99 % — **critère 50 %/F1 0,5 non atteint** (F1 seul franchi à 32k), N1 classique reste défaut. Normalisée 8k→16k : réel 4→9/61 (F1 0,375→0,425), externe F1 0,138→0,244, non retenue ; littérature 1000 : 62/1000 (6,2 %), F1 0,307.

**N1 — surface neutre, adaptateur, décodage (17/12).** Projection neutre : **0** langue/span/surface dans les corps (2 438 → 0), 171/171 prédications, miroir sémantique **28/64** inchangé, annotation assistée 64/64 non sémantique ([fiche](../../reports/rapport-n1-surface-v2.md)) ; `N1Neural` + repli **8/8**, défaut inchangé, 9/61 réel, 2/28 replis ([fiche](../../reports/rapport-n1-neural-adapter.md)) ; décodage contraint/beam **8/61** vs 9/61 standard (négatif, [fiche](../../reports/rapport-n1-neural-decode.md)).

**N6.6f — manifeste + Rust + preuve (15–17/12).** `--rsn-entree` = document Python octet pour octet (3 articles, 16/16) ; **bloc `preuve`** exécuté Python **et** Rust (noyau CIC `cic.rs`) : parité **42/42** verdict+code+preuve+trace, 36/36 altérées, 6/6 refus typés, 3/3 DUDH identiques, RSN lié par sha256, 22/22 contrôles, `porte-rsn` **12 cas**, `cargo test` **174** ([Python](../../reports/rapport-rsn-preuve.md) · [Rust](../../reports/rapport-rsn-preuve-rust.md)) ; `v14` : audit seulement (chef sous le lexique, checkpoint/adaptateur/calibration manquants).

**N2 — porte re-pinnée et palier 1 v4 (17/12).** Porte sur `142m_rope_8k.pt` : val **2,6835**, test **2,7368**, manque **0,1835** ; archive 2,7856 conservée ([re-pin](../../reports/rapport-porte-n2-repin.md)). Critère v4 pré-enregistré : **aucun candidat ne passe A** sur 25 sorties (q28 R1 24/25 + trigramme 4 ; 142m R2/R3 ; 73 M/34 M refusés ; aléatoire/unigramme refusés), **B échoue** (2,6835 > 2,5) → **palier 1 non validé** ([v4](../../reports/palier1-critere-v4.md) · [confirmation](../../reports/rapport-palier1-critere-v4-confirmation.md)) ; note : 34 M est un checkpoint RoPE.

**N4 — règles analogues (17/12).** N4.9 : analogues parenthèses/guillemets/accolades, 4/5 fois → **inédites 10/20 préfixe, 9/20 exact** (0/10 crochets + 9/10 trois_fois) contre 0/20 ; tenues 16→15/20 ; 34 M 9/20 préf/3 exact ; **N4.10** analogie casse **0/20** (négatif) ([fiche](../../reports/rapport-n4-9-regles-analogues.md)).

**N6.7 — OCR français (17/12).** 186 docs `fra` (76 contenus uniques, 3 798 pages), **11 690 observables**, taux **0,4770** vs nul 0,1529 (p 0,0001) ; uniques 3 894 obs, 0,4848 vs 0,1512 ; OCR bruts 374 obs, 0,5481 vs 0,1649 ; anglais 0,511 ; blocage : texte brut de la campagne non conservé ([fiche](../../reports/rapport-n6-7-ocr-fr.md)).

**N2 — plongement neuronal (17/12).** Signal natif faible mais réel ; sonde ridge texte→RSN reel61 **0,738/0,825** (TF-IDF 0,984/0,992), naturel300 **0,590/0,659** (TF-IDF 1,0) ; question→fait **0,571/0,724** (gold) et 0,500/0,632 (holdout) au-dessus de TF-IDF en domaine synthétique ; contrôles au hasard ; pas d'intégration ([cosinus](../../reports/rapport-n2-plongement.md) · [sonde](../../reports/rapport-n2-plongement-probe.md)).

**D — traductions DE (17/12).** 3/3 intégrées dans `../Panini/data/gutenberg_multilingual_verified/` (`metamorphosis`, `pride_prejudice`, `frankenstein`), sauvegardes des faux dans Qtrinet, métadonnées et sha256 vérifiés ; Panini **non committé** ; Dracula FR bloquée ([fiche](../../reports/rapport-integration-traductions-de.md)).

**Décisions humaines (17/12).** Dossier [J4/B13/Panini/R4.4/D/Windows](../../reports/dossier-decisions-2026-12-17.md) ; J4 41/46 désaccords ([CSV](../../reports/j4-roles-desaccords.csv)) ; Panini inventaire 26 signatures/21 langues ([fiche](../../reports/inventaire-panini-v14.md)) ; R4.4 paquet 30 pages/10 prêtes ([fiche](../../reports/paquet-r44-verite-humaine.md)).

**Docs budgets (17/12).** reports/README 2 775, docs/README 956, carte 1 060, ressources 946, continuité 947, contexte 934, format-rsn 2 499 ; **T0 vert**.

## Les chiffres de l'état

| invariant | valeur | contrôle |
|---|---|---|
| portes | **112** | `tools/porte-*.sh` |
| chapitres de la synthèse | **8** | `docs/theorie/synthese/0*.md` |
| fichiers / JSON de résultats | **1127** / **1604** | `reports/*.md` / `reports/*.json` |
| documents de `docs/` | **156** (hors archive et README) | `docs/**/*.md` |
| coût API (54 j) | **149,03 $** DSH · **0,148 $** professeur (**1 005×**) | `python3 tools/cout_api.py` |
| dernière passe | **17/12 13 h 36** : **112 portes, 109 vertes, 3 rouges** — `indice` (859 s) et `melange` (105 s) tolérées ; `sessions` rouge de circonstance corrigée et rejouée verte ; `porte-trois-niveaux`/`porte-rsn` 12 cas/`cargo` 174 verts | `work/portes/jour-1217/registre.txt` (local) |

## Les chantiers et leurs bloquants

| chantier | ligne ouverte | bloquant (ressource) | prochaine action |
|---|---|---|---|
| **A — le moteur** | **A6.2** | A3.4 (Colab) ; A5.4 (rig+ring) | **A5.4** : 3/4 JTAG (`1-3.2`), **carrier 0**, reste voie 1, sens NIC→FPGA, DAC/CDR |
| **B — l'intelligence** | **B13** | B1.5 (corpus) ; B10.3 (encodeur) ; J4 (humain) | **gold B13** (absence), politique DRVM/native, **J4** |
| **N — le natif** | **N2, N4** | aucun (N5 gelé par choix) | **N1 neural naturel** : seuil 50 %/F1 0,5 non atteint (13/61, F1 0,474) ; **N2** reste 0,1835 ; **palier 1 v4** non validé ; **N6.6f** v14 audit ; **N6.7** texte brut OCR ; N4.10 0/20; N1 classique reste défaut |
| **R — le lecteur** | **J4** | J4 (humain) ; Panini (26 signatures) ; R4.4 (vérité humaine) | **J4** 41 désaccords ; Panini inventaire ; R4.4 10 pages |
| **I — les interactions** | **I09, I12** | `torch` absent tête DRVM ; FUSE/OntoWave/TLS différés | clôturée 17/12 (13/13 portes I) |
| **C1** **C2** **C3** **C4** **C5** **C6** **C7** | hors graphe (transférés au journal) | aucun (hors plan) | — |
| **Backlog — graphe** | **49 fiches, 65 arêtes, 5 à la frontière** | — (1 ligne sans fiche) | `verifie_backlog.py` |

## Ce qui reste

**N** : N1 neural naturel 10× : 13/61 exact (21,31 %) / F1 0,474, gabarits 96–98 %, **critère non atteint** ; prochaine : corpus plus grand + objectif contrastif/décodage par rôles ; N1 classique reste défaut. N2 porte propre : reste **0,1835** (2,6835); palier 1 v4 non validé (A refusé, B échoue). N4.9 inédites 9/20 ; N4.10 0/20. N6.6f preuve Python+Rust faite ; v14 non intégré (audit). N6.7 OCR FR mesuré ; texte brut OCR à conserver. N1 réel 28/64.
**D** : 3 DE intégrées dans Panini (non committé là-bas) ; **Dracula FR bloquée** ; valider le diff Panini ; Les Misérables / Vingt mille lieues.
**R** : J4 41/46 désaccords ; Panini 26 signatures/21 langues (0/26 B1, 0/21 signatures langue) ; R4.4 10 pages à transcrire.
**B** : B13 gold de pensée (absence), T132/T133, B10.3.
**A** : A2.6, A3.4, A5.4 (voie 1 + DAC/CDR), A8.3e défaut à trancher.
**Publication** : `s/v7` poussé après le commit du 17/12 (vérifier `origin`).
**Coût / agent local** : Windows manque (en pause).

## Les questions ouvertes

- **R1** : 1 024 octets ? → R1.2 (3,0107 à octets constants).
- **N2/palier 1** : < 2,5 ? → porte propre 2,6835 (manque 0,1835) ; critère v4 : A refusé, B échoue ; palier 1 non validé ; 34 M RoPE à recharger correctement.
- **A5.4** : 3/4 JTAG ; voie 1 et sens NIC→FPGA → DAC/CDR.
- **Coût** : remise week-end réelle ? → sinon borne 169,41 $.
- **Pensée / J4** : l'absence est-elle annotable ? → le v0 suivant tranche ; gold v2 20/46 ; J4 41 désaccords à arbitrer.

## La carte

- Méthode : [contexte](../methode/contexte.md) · [continuité](../methode/continuite.md) ·
  [résultats](../methode/resultats.md) · [portes](../methode/portes.md) · plan : [roadmap](roadmap.md) ·
  [semaine 2](semaine-2.md) · [backlog](backlog/index.md) · preuves : [reports/](../../reports/) ·
  [journal/](../../journal/).
