# La roadmap de Drave — le plan unique

> **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur), **I** (interactions), **T** (traduction RSN, priorité) et les lignes **F** (fr-RSN flou CPU), **S** (structures), **L** (langue), **D** (données). L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Cette page est un **index de pilotage** : les **capacités acquises** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), l'**état courant** dans [`en-cours.md`](en-cours.md), les détails dans [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) et [`reports/README.md`](../../reports/README.md).

## Comment lire

- **États** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une ressource absente.
- **Carpe diem** : un chantier est **fait** quand il est mesuré, écrit (fiche + docs) et committé ; sinon il reste dans la liste.
- **Un seul plan, une page par programme** : on charge **une** page, jamais tout le plan.
- **Règle d'entretien** : une ligne par item ouvert, un lien vers la fiche ; les détails des parties complétées vont dans l'archive ou `reports/`.

## Les programmes en un tableau

| programme | acquis (détail → [`capacites.md`](capacites.md)) | reste / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | bus, DRVM/DRVF, trace/rejeu, ordonnanceur opt-in, A1–A8 mesurés ; P0 DRVM/bloc fonctionnel + `Bloc`/garde + **profils `matriciel` et `natif` Rust** + **porte shell P1–P6** + **intégration `Native::open` modèle complet** (variante `b0` FFN dense, logits à 9,5e-6, 181 tests, 115 portes), A/B MLP réel ×6,24 ; P1 ring simulé 5 hops bit-exact ; A5.4 horloge 312,5 MHz, loopback 4/4, 3 liens DAC, P2-lite MLP int8 413 M20K (21 %) | **P0** trace/rejeu surface au niveau modèle + A/B corpus/GPU (GGUF refusé documenté) ; **A5.4 reporté** (NIC/AOC/optique, 0/2 liens, intervention matérielle) ; **A6.2** robustesse, 30B (+0,006 PPL dans le bruit) ; **A3.4** runtime Colab ; **A8.3e** | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7 398 langues 0,9687, B1–B12, I01–I13/Interlingua ; B13 : 183/183 portes internes, gold neuronal | **B10.3** encodeur ; **B13** T15/T132/T133 ; **B1.5** corpus ; **J4** 41 désaccords | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM N0, `drave-n0` 11,47 M, N3 couvert, N1 classique défaut, **N1 neural 20× 16/61 F1 0,5225**, N6.6f preuve 42/42, N6.7 clos, N4 règles couvertes | **N1** second seed/16k ; **N2** 3mo 2 graines négatives + val appariée pire que large → dette de domaine, ne pas relancer 3mo ; **N4** zéro-shot ; **N6.6f** intégration ; **N6.3** V14 ; **N5** gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R1.2-1024 2,6256 ; R4.1–R4.3 ; R21/R22/R31 prototypes synthétiques ; R31 diagnostic fait | **R31** éval `max_octets` 112/variante gelée, ≥ 80 %/contrôles ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |
| **I — les interactions** | I01–I13 mesurés/clos ; Interlingua 713 tests, `porte-interlingua` 128 tests | aucune — clôturé le 18/12 | [I](programme-i.md) |
| **T — traduction RSN** | RSN v0/interlingua matures en format/preuve (42/42, projection 300/300, 128 tests) ; **T0 fait 21/12** : banc Gutenberg au paragraphe, 16 paires, 26 321 paires 1:1, plancher chrF macro test 23,01, fuite 0, 15 paires V1 + 1 exploratoire, Dracula FR bloquée ; **T1 fait 21/12 — négatif** : baseline RSN/interlingua macro test 15,87 contre plancher 23,33 (0/30 directions positives), interlingua fidèle 11 180/11 180, aucune réalisation en langue cible | **T2** modules langue (prochaine) ; **T3** décodeur ; **T4/T5** portes/intégration | [T](roadmap-t-traduction.md) |
| **F — fr-RSN** | **F0 fait 21/12** : modèle fr→RSN→fr documentaire en logique floue CPU (structure/style universels + pack français, RSN v0 étendue en annotation, réalisation 4 modes, table hors banc) ; **4 documents complets**, RSN valide 4/4, aller-retour complet exact 4/4 (chrF 100,00), sans structure 85,93 (signature 0/4), sonde style 81,25 % (p 0,005), portabilité EN ; **F1b fait 21/12** : fr-rsn/1 ponctuation + morphosyntaxe fermée + traits, sémantique **40,82** (contre 18,63 ; ablation nu 18,63), corps/hash inchangés, 4/4 exacts, 14 tests | **F1a** gold structure/style ; **F1c** codec compact ; **F2** pack `en` ; **F3** intégration T2/porte | [F](roadmap-fr-rsn.md) |
| **S / L / D** | S v7 61/61 types ; L R0.7 398 langues ; D inventaire, 3/3 DE Panini | **S** référents/rétro-traduction ; **L** signature V14 21 langues ; **D** Dracula FR, diff Panini, Les Misérables/Vingt mille lieues | [backlog](backlog/index.md) |

## Priorités maintenant (21/12)

1. **Priorité T — traduction RSN/Gutenberg (nouvelle priorité 21/12)** : l'audit [`rapport-rsn-traduction-gutenberg`](../../reports/rapport-rsn-traduction-gutenberg.md) conclut **non mature** pour la traduction au paragraphe (format RSN mature ; décodeur chrF 5,3–7,8 contre plancher 39,6 ; pas de banc Gutenberg) ; **T0 fait 21/12** : banc figé, 17 œuvres / 39 fichiers / 16 paires, **26 321 paires 1:1**, splits train/val/test 17786/2711/5724, **plancher chrF macro test 23,01** (décalée 14,69, vide 0), fuite exacte 0, 15 paires V1 + 1 exploratoire (Pride EN→DE) + Dracula FR bloquée ([fiche T0](../../reports/rapport-traduction-rsn-t0.md), [JSON](../../reports/traduction-rsn-t0.json)) ; **T1 fait 21/12 — négatif** : baseline RSN/interlingua sur test T0, 16 paires ×2 sens, macro V1 plancher 23,33 · RSN 15,42 · RSN+interlingua 15,87 (delta −7,46, 0/30 directions positives), interlingua fidèle 11 180/11 180, langue cible permutée 0/30 changement ([fiche T1](../../reports/rapport-traduction-rsn-t1.md), [JSON](../../reports/traduction-rsn-t1.json)) ; **T2** modules langue (prochaine), **T3** décodeur/générateur, **T4/T5** portes et intégration hors-ligne ; session DSH dédiée `85de8da3` ([roadmap T](roadmap-t-traduction.md), [R53](backlog/R53-traduction-rsn-paragraphe.md)).
2. **F — fr-RSN (nouvelle ligne 21/12)** : modèle linguistique **fr-RSN** en logique floue **CPU**, sans n-gramme : analyse de **documents complets** `fr→RSN` (structure et style universels flous + couche linguistique française V14/Ł3), réalisation `RSN→fr`, métrique d'aller-retour + miroir RSN ; **F0 fait 21/12** : 4 documents (juridique, roman/vers, théâtre, technique Markdown), RSN valide 4/4, complet exact 4/4 (chrF 100,00), sans structure 85,93 (structure 0/4), sonde de style 81,25 % (p 0,005), portabilité EN ; **F1b fait 21/12** : fr-rsn/1 (ponctuation + morphosyntaxe fermée + traits) porte le sémantique sans formes de contenu à **40,82** contre **18,63** (ablation `semantique_nu`), corps/hash inchangés, 4/4 exacts ([fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md), [JSON F1b](../../reports/fr-rsn-v1.json)) ; **F1a** gold structure/style, **F1c** codec compact, **F2** pack `en`, **F3** intégration T2/porte ([roadmap F](roadmap-fr-rsn.md)).
3. **P0 — blocs fonctionnels, fait 20/12** : champ DRVM validé Rust/Python, `Bloc.bloc_fonctionnel`, garde `Native::open`/`en_gguf`, **profils exécutables `matriciel` dense + `natif` événementiel creux** (CLI exécuter/rejouer, `--profil`, trace DRVF v4 de surface, refus couches internes/profil inconnu), **A/B réel MLP 224→2304→224 écart max 0,0 pour les deux profils**, **porte shell `porte-bloc-fonctionnel.sh` verte 4,1 s (P1–P6)**, 181 tests Rust + 18 Python P0, **115 portes** ([`rapport exécutable`](../../reports/rapport-bloc-fonctionnel-executable.md), [`porte/natif`](../../reports/rapport-bloc-fonctionnel-porte-natif.md)) ; intégration `Native::open` au modèle complet faite (variante b0 FFN dense, logits à 9,5e-6, [rapport](../../reports/rapport-bloc-fonctionnel-modele-complet.md)) ; reste GGUF (refus documenté), trace de surface modèle, A/B corpus/GPU/FPGA.
4. **A5.4 — reporté (décision humaine 19/12)** : acquis horloge 312,5 MHz, loopback 4/4, 3 liens DAC, NIC 0/2, P2-lite/M2/M2b ; **ne pas attendre le lien 40G** (NIC/AOC/optique, intervention matérielle) ; P1 hôte (DRVF→`liste-h` ×2,86, 5 hops bit-exact, 12/12 négatifs) et P2-lite MLP int8 413 M20K (21 %) restent référencés ([`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md)).
5. **Qualité N/R** : N1 20× **8k 2 graines** (16/61 F1 0,5225 ; 14/61 F1 0,5165) ; **16k 2 graines : reel 19/61 F1 0,5358 et 18/61 F1 0,560 (moyenne 18,5/61, F1 0,548), nature 48/45, externe 51/53, gabarits 99,0–99,5/95,0–96,0 %** — **réplication positive** mais 50 % exact loin (30,3 %) → lr/contrastif ou 24k ; N2 **contrôle 1 époque** ; **large 16k 2,8532/2,8355** ; **large 24k 2,7709/2,7541** ; **large 32k : 2,7280/2,7150, val appariée 2,86/2,68/2,80** — **test bat la référence 10 époques (2,7368)**, val reste au-dessus (2,6835), porte 2,5 manque ~0,22, test≤val → 40k/curriculum, 3mo épuisé ; R31 **ablation neg seule 2 graines : 8/24, 72/72, 0 code** ; **+57 docs : 9/24+9/24, 72/72, 0 code** ; **+127 docs : seed1 10/24 mais 71/72 + 1 code, seed2 9/24 72/72** ; **lr 1e-4 : 9/24+9/24, seed2 69/72 + 1 code → négatif, garder 5e-5** → **pas le lr ni le volume**, supervision lecture + refus conditionné ; A6.2 politique quantifiée +0,006 PPL dans le bruit, 30B non relancé ; R22/R21 sur corpus réel.
6. **Décisions humaines** : J4, Panini, R4.4, T15/B13, A3.4 Colab.
7. **Entretien** : `capacites.md` (acquis), `manques.md` (écarts), `en-cours.md` (maintenant) ; ne dupliquer aucun détail dans la roadmap.

## La file « jamais en attente »

Si une ligne est bloquée (lien, corpus, compte, humain), on prend la suivante : backlog et graphe dans [`backlog/index.md`](backlog/index.md) et [`backlog/dependances.md`](backlog/dependances.md). Les chantiers ouverts non bloqués sont **R53/T** (priorité), **F** (F1a/F1c), **A6.2**, **N4**, **R21/R22/R31**, **B13** (hors T15), **P0** ; les bloqués sont dans [`manques.md`](manques.md).

## Ce qui est bloqué / opt-in

| ligne | blocage | lien |
|---|---|---|
| **A5.4** | lien 40G (carrier 0, TX `1-3.1`, optique) ; DAC/CDR | [manques](manques.md) · [backlog A5.4](backlog/A5.4-fpga.md) |
| **A3.4** | compte Colab fourni, accès/runtime à valider | [manques](manques.md) |
| **A8.3e** | défaut non tranché (reste opt-in) | [manques](manques.md) |
| **B1.5 / B10.3** | corpus humain absent / verrou encodeur | [manques](manques.md) |
| **T / R53** | aucun (T0 et T1 faits 21/12 ; Dracula FR bloquée, banc V1 sur 15 paires + 1 exploratoire ; T2 prochaine) | [roadmap T](roadmap-t-traduction.md) · [T1](../../reports/rapport-traduction-rsn-t1.md) |
| **F / fr-RSN** | aucun (F0 et F1b faits 21/12 ; F1a gold structure/style, F1c codec compact, F2 pack `en`) | [roadmap F](roadmap-fr-rsn.md) · [fiche F1b](../../reports/rapport-modele-fr-rsn-v1.md) · [F0](../../reports/rapport-modele-fr-rsn.md) |
| **B13 / J4 / R4.4** | décisions humaines (T15, 41 désaccords, 10 pages) | [manques](manques.md) |
| **D** | Dracula FR sans source ; diff Panini ; Windows | [manques](manques.md) |

## Questions ouvertes

Les questions et ce qui les débloque sont dans [`en-cours.md`](en-cours.md#les-questions-ouvertes) ; ne pas les dupliquer ici.

## Détail et histoire

[Capacités réelles](capacites.md) · [Manques](manques.md) · [Archive détaillée 19/12](../archive/etat-detail-2026-12-19.md) · [Backlog](backlog/index.md) · [Références de non-régression](references-non-regression.md) · [Résultats](../../reports/README.md) · [Journal](../../journal/README.md).
