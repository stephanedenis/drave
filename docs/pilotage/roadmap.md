# La roadmap de Drave — le plan unique

> **Résumé.** Un seul plan : **A** (moteur), **B** (intelligence), **N** (natif), **R** (lecteur), **I** (interactions) et les lignes **S** (structures), **L** (langue), **D** (données). L'ordre se décide par la **valeur** et les **dépendances**, jamais par une date. Cette page est un **index de pilotage** : les **capacités acquises** sont dans [`capacites.md`](capacites.md), les **manques** dans [`manques.md`](manques.md), l'**état courant** dans [`en-cours.md`](en-cours.md), les détails dans [`archive/etat-detail-2026-12-19.md`](../archive/etat-detail-2026-12-19.md) et [`reports/README.md`](../../reports/README.md).

## Comment lire

- **États** : ✅ mesuré et écrit · 🔬 en cours · ⏳ à faire · 🧱 bloqué par une ressource absente.
- **Carpe diem** : un chantier est **fait** quand il est mesuré, écrit (fiche + docs) et committé ; sinon il reste dans la liste.
- **Un seul plan, cinq programmes** : on charge **une** page de programme, jamais tout le plan.
- **Règle d'entretien** : une ligne par item ouvert, un lien vers la fiche ; les détails des parties complétées vont dans l'archive ou `reports/`.

## Les programmes en un tableau

| programme | acquis (détail → [`capacites.md`](capacites.md)) | reste / prochaine action | page |
|---|---|---|---|
| **A — le moteur** | bus, DRVM/DRVF, trace/rejeu, ordonnanceur opt-in, A1–A8 mesurés ; A5.4 4/4 JTAG, 4 cartes, 8/8 cages | **A5.4** lien 40G/optique/DAC-CDR ; **A6.2** robustesse, calibration, 30B ; **A3.4** runtime Colab (compte fourni) ; **A8.3e** défaut/opt-in ; **plan FPGA** | [A](roadmap-a-moteur.md) |
| **B — l'intelligence** | étage 1 : R0.7 398 langues 0,9687, B1–B12, I01–I13/Interlingua ; B13 : 183/183 portes internes, gold neuronal | **B10.3** encodeur ; **B13** T15/T132/T133 ; **B1.5** corpus ; **J4** 41 désaccords | [B](roadmap-b-intelligence.md) |
| **N — le natif** | DRVM N0, `drave-n0` 11,47 M, N3 couvert, N1 classique défaut, N6.6f preuve 42/42, N6.7 clos, N4 règles couvertes | **N1/N2/N4** seuils ; **R31** SFT ; **N6.6f** intégration ; **N6.3** V14 ; **N5** gelé | [N](roadmap-n-natif.md) |
| **R — le lecteur** | R0.1–R0.3/R0.6/R0.7 ; R1.2-1024 2,6256 ; R4.1–R4.3 ; R21/R22/R31 prototypes synthétiques | **R31** SFT ≥ 80 %/contrôles ; **R1/R2/R3/R5** ; **R4.4** vérité humaine | [R](roadmap-r-lecteur.md) |
| **I — les interactions** | I01–I13 mesurés/clos ; Interlingua 713 tests, `porte-interlingua` 128 tests | aucune — clôturé le 18/12 | [I](programme-i.md) |
| **S / L / D** | S v7 61/61 types ; L R0.7 398 langues ; D inventaire, 3/3 DE Panini | **S** référents/rétro-traduction ; **L** signature V14 21 langues ; **D** Dracula FR, diff Panini, Les Misérables/Vingt mille lieues | [backlog](backlog/index.md) |

## Priorités maintenant (19/12)

1. **P0 — blocs fonctionnels** : contrat surface native/intérieur multicouche natif ou matriciel, prototype et tests P1–P6 ([`blocs-fonctionnels.md`](../theorie/blocs-fonctionnels.md)).
2. **FPGA — P1 puis modèle** : fiabiliser le lien 40G (A5.4), puis bus/ring (`liste-h`, DRVF), ensuite bloc dense 11 M et FFN creux ([`plan-blocs-fpga.md`](../implantation/plan-blocs-fpga.md)).
3. **Qualité N/R** : N2 val appariée/second seed, N1 corpus/contrastif, R31 diagnostic des contrôles, R22/R21 sur corpus réel ; `porte-perturbation` comme définition du fini.
4. **Décisions humaines** : J4, Panini, R4.4, T15/B13, A3.4 Colab.
5. **Entretien** : `capacites.md` (acquis), `manques.md` (écarts), `en-cours.md` (maintenant) ; ne dupliquer aucun détail dans la roadmap.

## La file « jamais en attente »

Si une ligne est bloquée (lien, corpus, compte, humain), on prend la suivante : backlog et graphe dans [`backlog/index.md`](backlog/index.md) et [`backlog/dependances.md`](backlog/dependances.md). Les chantiers ouverts non bloqués sont **A6.2**, **N4**, **R21/R22/R31**, **B13** (hors T15), **P0** ; les bloqués sont dans [`manques.md`](manques.md).

## Ce qui est bloqué / opt-in

| ligne | blocage | lien |
|---|---|---|
| **A5.4** | lien 40G (carrier 0, TX `1-3.1`, optique) ; DAC/CDR | [manques](manques.md) · [backlog A5.4](backlog/A5.4-fpga.md) |
| **A3.4** | compte Colab fourni, accès/runtime à valider | [manques](manques.md) |
| **A8.3e** | défaut non tranché (reste opt-in) | [manques](manques.md) |
| **B1.5 / B10.3** | corpus humain absent / verrou encodeur | [manques](manques.md) |
| **B13 / J4 / R4.4** | décisions humaines (T15, 41 désaccords, 10 pages) | [manques](manques.md) |
| **D** | Dracula FR sans source ; diff Panini ; Windows | [manques](manques.md) |

## Questions ouvertes

Les questions et ce qui les débloque sont dans [`en-cours.md`](en-cours.md#les-questions-ouvertes) ; ne pas les dupliquer ici.

## Détail et histoire

[Capacités réelles](capacites.md) · [Manques](manques.md) · [Archive détaillée 19/12](../archive/etat-detail-2026-12-19.md) · [Backlog](backlog/index.md) · [Références de non-régression](references-non-regression.md) · [Résultats](../../reports/README.md) · [Journal](../../journal/README.md).
