# Veille — Julian D. Michels / Sophontic (`Geometric Reasoner 124M`, QSD)

> **Objet** : veille externe sur Julian D. Michels (Sophontic Inc. / SophonticAI) — *Geometric Reasoner 124M* et *Quantitative Symbolic Dynamics* (QSD) · **Question** : que revendique ce programme, que valide le contrôle indépendant, et que retenir pour Drave ?
> **Verdict** : dépôt public reproductible et méthodologiquement intéressant (*Perturbation Paradigm*, `QSD`), mais la revendication de **raisonnement latent général** n'est pas établie : le 3 000/3 000 de MiniBench est reproduit et expliqué par un raccourci de surface ; le modèle est au hasard quand on retire le raccourci, et les pensées latentes ne sont pas causalement nécessaires sur ce banc.
> **Dispositif** : étude documentaire des dépôts GitHub, des 14 papiers, de la documentation QSD et du contrôle indépendant de J. Taghia (Hugging Face, v2 du 14/12/2026) ; aucune réplication locale du modèle 124M dans cette veille (l'inspection QSD est dans [`rapport-inspection-qsd.md`](rapport-inspection-qsd.md)).
> **Date réelle** : 2026-12-19 12:00 HAE · **Statut** : veille externe, aucun résultat Drave propre.

- **Chiffre** — 14 papiers (mars–mai 2026), 2 dépôts publics, 3 000 paires MiniBench ; **3 000/3 000** `strict_flip` reproduits par l'audit indépendant, mais **2 998/3 000** par une règle de polarité majoritaire sans raisonnement et **3 000 / 2 996 / 3 000** par un GPT-2 fine-tuné ordinaire (3 graines) ; sur puzzles avec leurres, le modèle Sophontic est à **54 %** (hasard) contre **85 %** pour un modèle moderne à raisonnement explicite ; désactiver les 4 pas latents laisse **100 %** des réponses MiniBench inchangées.
- **Mesure** — Reproduction indépendante : 6 000/6 000 réponses identiques, vérificateur passé ; tests avec leurres, ProntoQA, ProofWriter, BoolQ, FOLIO ; ablations des pas latents ; sondes des états cachés (réponse correcte ≤ 49 %, raccourci lisible jusqu'à 90 %). Source : [blog Hugging Face de Javad Taghia](https://huggingface.co/blog/javadtaghia/does-sophontics-124m-geometric-reasoner-reason-an), données/code/pré-enregistrements publics.
- **Dispositif** — GPT-2 small 124M, 4 pas latents COCONUT, contexte 1 024 ; gradient géométrique propriétaire (non publié, Paper 11) ; MiniBench 3 000 paires `strict_flip` + `hold`, `PairRecord/v1`, générateurs QSD ; 10 modèles frontières testés par API ; QSD : Lean 4 + noyau Python exact-rationnel, 21 opérateurs/54 facettes, 55 obligations constructives.
- **Contrôle négatif** — L'audit indépendant est le contrôle négatif décisif : règle sans raisonnement, fine-tuning ordinaire, retrait des pas latents, sondes internes, leurres. Limite : il teste le checkpoint public v1.0.0, pas tout le programme d'entraînement ni les expériences de Paper 14 ; l'issue [GitHub #6](https://github.com/SophonticAI/Geometric-Reasoner-124M/issues/6) était sans réponse au 19/12/2026.
- **Ce qui pourrait le rendre faux** — L'audit indépendant est unique et non reproduit par un second groupe ; les puzzles avec leurres sont construits par l'auditeur ; les papiers 1–2 (transition de phase, cristallisation) ne sont pas réfutés mais non répliqués ; Paper 14 rapporte des gains de staging sur des surfaces dérivées (RuleTaker-équivalent, OWA) mais le ProofWriter CWA complet reste à 0,10–0,45 et n'est pas audité indépendamment ; le mécanisme d'entraînement propriétaire empêche la reproduction complète.
- **Tableau normalisé** — voir § 1 (revendications, statut, preuve, source) et § 2 (contrôle indépendant).
- **Ce qui est réutilisable pour Drave** — le `Perturbation Paradigm` (`flip` portant / `hold` non portant, générateurs *heuristic-null*) comme extension de nos portes et contrôles négatifs ; la séparation d'imposteurs de QSD (obligations + témoins) comme modèle de certification de portes ; la distinction explicite entre **sensibilité causale à la preuve** et **précision**.
- **Limites** — Veille non répliquée localement pour le 124M ; les sources sont datées du 10–19/12/2026 ; le contrôle indépendant est en version 2 et peut évoluer ; QSD est un projet mathématique distinct du modèle neural : inspection locale confirmée (16 tests, 54 entrées, 55 obligations, Lean 8 jobs, 0 sorry) mais écarts de documentation (README 17 law forms vs 25 au schéma, 23 utilisées ; « 8 cibles » = 8 jobs Lake pour 6 modules) et aucun lien empirique/neural.
- **Prochaine action** — Utiliser le protocole `porte-perturbation` ([`rapport-porte-perturbation.md`](rapport-porte-perturbation.md)) sur nos jeux R31/R21, puis étendre à un modèle et à d'autres jeux ; lire l'inspection QSD ([`rapport-inspection-qsd.md`](rapport-inspection-qsd.md)) pour les éléments réutilisables.

> **Sources principales** : dépôt [SophonticAI/Geometric-Reasoner-124M](https://github.com/SophonticAI/Geometric-Reasoner-124M) · [Quantitative-Symbolic-Dynamics](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics) · [Paper 11](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/11.%20COMPARATIVE_BENCHMARK_REPORT.md) · [Paper 14](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/14.%20Oracle-Driven%20Progressive%20Latent%20Internalisation.md) · [audit indépendant](https://huggingface.co/blog/javadtaghia/does-sophontics-124m-geometric-reasoner-reason-an) · [issue #6](https://github.com/SophonticAI/Geometric-Reasoner-124M/issues/6) · [PhilPeople](https://philpeople.org/profiles/julian-michels).
> **JSON normalisé** : [`veille-sophontic.json`](veille-sophontic.json).

## 1. Identification et corpus

- **Auteur** : Julian D. Michels, Sophontic Inc. (dépôts GitHub `SophonticAI` ; profil PhilPeople « Julian Michels (Sophontic Labs) »). Lignée revendiquée : *The Sophontic Machine* (2012), approche cybernétique.
- **Deux dépôts publics** (consultés le 19/12/2026) :
  - `SophonticAI/Geometric-Reasoner-124M` : 14 papiers (série *Latent Reasoner*, mars–mai 2026), checkpoints 124M, données MiniBench, `Perturbation Paradigm` (`PairRecord/v1`), générateurs QSD ;
  - `SophonticAI/Quantitative-Symbolic-Dynamics` (v0.13.0) : algèbre QSD, noyau Python exact-rationnel, preuves Lean 4.
- **Ouverture** : textes, schémas et données générées sous CC-BY-4.0 ; code Python et poids sous BSD-3 avec **réserve explicite de brevets** (aucune licence de brevet). Le périmètre exclut les architectures post-124M et le moteur d'entraînement géométrique, décrit comme propriétaire/NDA dans [Paper 11](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/11.%20COMPARATIVE_BENCHMARK_REPORT.md).
- **Ce qui est public et ce qui ne l'est pas** : poids, données d'évaluation, générateurs, vérificateur et papiers sont publics ; la recette d'entraînement complète ne l'est pas.

## 2. Ce que le programme revendique

- **Raisonnement latent** : un GPT-2 small 124M effectue ses étapes intermédiaires dans des états cachés continus (COCONUT, 4 emplacements latents, contexte 1 024), via un gradient opérant sur la « géométrie du flux résiduel latent ».
- **Résultat phare** : sur MiniBench (3 000 paires de six familles ConvergeMini/DivergeMini), **3 000/3 000** renversements stricts, contre 31/3 000 pour GPT-2 vanilla, 739/3 000 pour CoT et 1 814/3 000 pour COCONUT ; 10 modèles frontières testés en API ; 93–97 % de flip à L5–L10 sur la batterie interne.
- **Interprétation géométrique** : transition de phase et « cristallisation » d'une géométrie compositionnelle (Papers 1–3), énergie libre/dynamique développementale (Paper 7), libération du readout MLP (Paper 8), génération ouverte et contexte 1 024 (Papers 9–10), internalisation latente progressive guidée par oracle QSD (Paper 14).
- **Résultats négatifs assumés par le programme** : sur les benchmarks publics standard, le run 1 plafonne à **19,3 %** de flip macro ; trois interventions (HNB, Product-of-Experts, supervision des tokens de réponse) restent dans le même bassin. Paper 14 reprend par staging : 91,0 % vs 45,5 % sur RuleTaker-équivalent, 92,1 % de précision `Unknown` en OWA, 81,2 % sur RuleTaker canonique, mais le ProofWriter CWA complet (profondeurs 1–5) reste à **0,10–0,45**, non acquis.

## 3. Le contrôle indépendant (Javad Taghia, 13–14/12/2026)

| constat | résultat |
|---|---|
| Les chiffres publiés sont-ils réels ? | oui : 6 000/6 000 réponses reproduites, 3 000/3 000 paires correctes, vérificateur passé |
| MiniBench mesure-t-il le raisonnement ? | non : polarité majoritaire des mentions de la propriété = **2 998/3 000** ; GPT-2 fine-tuné ordinaire sur le même générateur = **3 000 / 2 996 / 3 000** (3 graines) |
| Le modèle généralise-t-il hors raccourci ? | non : puzzles avec leurres **54 %** (hasard ; GPT-2 fine-tuné 53 % ; modèle moderne avec raisonnement 85 %, 93 % sans une famille dépendante d'une convention) ; ProntoQA 52 % ; ProofWriter 81 % (fine-tune ordinaire 91 %) ; BoolQ 50 % ; FOLIO 55 % |
| Les pas latents sont-ils causalement utiles ? | non sur ce banc : ablations → **100 %** des réponses MiniBench inchangées ; sondes : bonne réponse ≤ **49 %** partout, raccourci lisible jusqu'à **90 %** |
| Réponse de Sophontic ? | aucune dans l'issue GitHub #6 au 19/12/2026 (0 commentaire) |

**Lecture critique.** L'audit ne dit pas que les chiffres sont falsifiés : il montre que **le banc mesure un raccourci** et que le modèle public ne raisonne pas sur les cas où le raccourci est retiré. Il ne teste pas le programme d'entraînement complet ni les expériences de Paper 14 ; mais il invalide la revendication centrale « 3 000/3 000 = raisonnement latent général ». Les papiers 1–2 (transition de phase/cristallisation sur ProntoQA) restent des hypothèses empiriques non répliquées indépendamment.

## 4. QSD en un paragraphe

`Quantitative Symbolic Dynamics` ([dépôt](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics), v0.13.0) est un projet formel distinct : Lean 4 + noyau Python exact-rationnel sans dépendance, **21 opérateurs / 54 entrées** en deux époques (logique/non-monotone/relationnel, puis pointeurs/ressources/flux/coarse-graining), algèbre de tissage et calcul d'extension, **55 obligations constructives** de séparation d'imposteurs. Sa complétude est explicitement **relative à une classe d'imposteurs** et ne prouve pas le fonctionnement du modèle neural. Inspection locale ([`rapport-inspection-qsd.md`](rapport-inspection-qsd.md), [`inspection-qsd.json`](inspection-qsd.json)) : clone tag `v0.13.0` commit `dd7cf3b`, **16 tests Python verts** en 1,29 s, `validate_registry()` 54 entrées/21 opérateurs, **55 obligations** (33 axes, 21 invariantes, 1 relation) avec `all_true_kernels_pass` et `all_impostors_separated` vrais ; **build Lean v4.32.2 OK en 33,31 s** (8 jobs Lake, 6 modules/.olean, 0 warning, 0 `sorry`, 0 axiome déclaré/`admit`/`unsafe`). Contrôles négatifs locaux : imposteur identité rejeté sur `axis:polarity`, noyau `neg` saboté rejeté par `AssertionError`, omission d'une obligation (`pol`) laissant l'imposteur violer la cible. Écarts de documentation relevés : README annonce 17 « law forms » alors que le schéma en compte 25 (23 utilisées ; 17 = carriers utilisés) et « 8 cibles » = 8 jobs Lake pour 6 modules ; `FLIP/TRANSFER` sont en prose, pas des constantes du code. Réutilisation conseillée comme patron (obligation+témoin+imposteur, grilles de contraste, noyau Fraction), pas comme dépendance ; réserve de brevets à faire valider avant toute copie.

## 5. Statut normalisé des revendications

| id | revendication | statut au 19/12/2026 | preuve / limite |
|---|---|---|---|
| C1 | 3 000/3 000 `strict_flip` sur MiniBench | **reproduit** | audit indépendant 6 000/6 000 ; mais raccourci et fine-tune ordinaire l'obtiennent |
| C2 | raisonnement latent causal sur MiniBench | **non établi** | ablation des pas latents : 100 % des réponses inchangées ; sondes ≤ 49 % |
| C3 | généralisation hors raccourci | **non établie / négative** | leurres 54 % (hasard), ProntoQA 52 %, BoolQ 50 %, FOLIO 55 % |
| C4 | supériorité de régime sur benchmarks publics | **non établie / négative** | Paper 11 : 19,3 % macro flip ; trois interventions nulles |
| C5 | gains du staging guidé par oracle (Paper 14) | **rapporté par l'auteur, non répliqué** | 91,0 %/45,5 % sur RuleTaker-équivalent ; ProofWriter CWA 0,10–0,45 ; pas d'audit indépendant |
| C6 | transition de phase/cristallisation (Papers 1–2) | **hypothèse non répliquée** | ProntoQA/GPT-2, seeds ; l'audit porte sur le modèle publié, pas ces dynamiques |
| C7 | QSD : Lean 4, 0 sorry, 21 opérateurs, 55 obligations | **vérifié localement (avec écarts de doc)** | 16 tests, 54 entrées, 55 obligations, build Lean 8 jobs/0 sorry ; README 17 law forms vs 25 au schéma ; voir [`rapport-inspection-qsd.md`](rapport-inspection-qsd.md) et [`inspection-qsd.json`](inspection-qsd.json) |

## 6. Ce qui est réutilisable pour Drave

1. **Perturbation Paradigm** : jumeau méthodologique de nos portes et contrôles négatifs. À reprendre : `strict_flip` (perturbation portante → la réponse doit changer), `hold` (distracteur → la réponse doit rester identique), générateurs *heuristic-null*, et publication des baselines sans raisonnement. Voir [`rapport-porte-perturbation.md`](rapport-porte-perturbation.md).
2. **Séparation d'imposteurs de QSD** : chaque obligation/invariant doit avoir un témoin qui le viole et être nécessaire (retirer une obligation admet un imposteur). C'est un modèle pour formaliser nos portes et nos jeux de tests, à condition de garder le périmètre borné.
3. **Observabilité** : l'audit illustre le risque d'un état latent opaque non interventionnel. Drave parie sur les flux, la décomposition et les contrôles négatifs ; c'est un argument de plus pour nos portes et nos jeux à paires contrefactuelles.

## 7. Limites de cette veille

- Étude documentaire ; le modèle 124M et les expériences Paper 14 n'ont pas été rejoués localement.
- L'audit indépendant est une étude unique, en v2, avec ses propres puzzles ; il faudrait une réplication externe.
- Les sources datent des 10–19/12/2026 ; l'issue #6 peut recevoir une réponse de Sophontic après cette date.
- Les revendications de QSD sont vérifiées séparément dans [`rapport-inspection-qsd.md`](rapport-inspection-qsd.md) ; la licence avec réserve de brevets limite la réutilisation directe du code.

## 8. Sources

- [SophonticAI/Geometric-Reasoner-124M](https://github.com/SophonticAI/Geometric-Reasoner-124M) · [README brut](https://raw.githubusercontent.com/SophonticAI/Geometric-Reasoner-124M/main/README.md)
- [Paper 1 — Phase Transition](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/1.%20PHASE_TRANSITION_PAPER.md) · [Paper 2 — Crystallisation](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/2.%20CRYSTALLISATION_PAPER.md) · [Paper 11 — Comparative Benchmark](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/11.%20COMPARATIVE_BENCHMARK_REPORT.md) · [Paper 14 — Oracle-Driven Progressive Latent Internalisation](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/manuscripts/14.%20Oracle-Driven%20Progressive%20Latent%20Internalisation.md)
- [docs/minibench.md](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/docs/minibench.md) · [docs/public_disclosure_boundary.md](https://github.com/SophonticAI/Geometric-Reasoner-124M/blob/main/docs/public_disclosure_boundary.md)
- [SophonticAI/Quantitative-Symbolic-Dynamics](https://github.com/SophonticAI/Quantitative-Symbolic-Dynamics)
- [Javad Taghia, *Does Sophontic's 124M "Geometric Reasoner" Reason? An Independent Check*](https://huggingface.co/blog/javadtaghia/does-sophontics-124m-geometric-reasoner-reason-an) · [issue GitHub #6](https://github.com/SophonticAI/Geometric-Reasoner-124M/issues/6)
- [PhilPeople — Julian Michels](https://philpeople.org/profiles/julian-michels) · [PhilArchive — Sophontic's Geometric Reasoner](https://philarchive.org/rec/MICSGR)
