# Session 164252ea — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `164252ea-4a61-4d01-963c-1df3e7ac16eb` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:08 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 29 |
| Appels d'outils | 35 |
| Fichiers touchés | 3 |
| Commandes | 24 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : réduire la fuite de surface du format RSN v1 pour N1 et tenter d'améliorer le miroir réel (actuellement 28/64), en livrant une mesure et une fiche.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, back … [3950 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4230 caractères tronqués]

*35 appels d'outils.* Actions notables :

- read
- bash — Lister fichiers pertinents et état git
- grep
- bash — Exécuter banc et tests N1 de référence
- bash — Chercher format neutre dans rsn_interface
- bash — Chercher usages de n1_surface et format preds
- bash — Lire la suite du modèle natif
- bash — Inspecter structure RSN produite sur le corpus
- bash — Lire canonisation et vocabulaire des rôles
- bash — Analyser les échecs du miroir
- bash — Lire validation contexte RSNNatif et interface
- bash — Analyser tokens restants dans le canon
- bash — Vérifier doublons, idempotence canonisation, phrases sans prédication
- bash — Catégoriser les 36 échecs du miroir
- … et 16 autres

**Synthèse produite :**

⏵ Mission terminée et résultat transmis au parent

**Livrables créés (aucun fichier interdit modifié, aucun git add/commit)**
- `tools/n1_surface_neutre.py` — projection neutre `projeter_neutre`, contrat strict, décodeur neutre, décodeur assisté par annotation source, banc v2.
- `tools/tests/test_n1_surface_neutre.py` — **7/7** tests (~3 s CPU) ; `tools/tests/test_n1_surface.py` reste **7/7**.
- `reports/n1-surface-v2.json` et `work/n1-surface-v2/resultats.json` (identiques).
- `reports/rapport-n1-surface-v2.md`.

**Chiffres clés (64 phrases)**
| mesure | avant RSN v1 | après projection neutre |
|---|---:|---:|
| langue dans les corps | 2 438/2 438 | **0/171** |
| spans/offsets | 2 438 | **0** |
| faits de surface | 2 267 | **0** |
| texte source dans un corps | 64/64 | **0/64** |
| reconstruction exacte par faits | 64/64 | **0/64** |
| tokens source dans les corps | 400/400 (1,0) | 360/400 (0,9000 formes/cibles) |
| prédications conservées | 171 | **171/171**, 64/64 phrases |
| annotation source séparée | — | **64/64** phrases |
| décodeur naturel / miroir sémantique | 61/64 / 28/64 | **inchangés** |
| miroir assisté annotation N1 | — | **64/64** (restitution de surface, pas sémantique) |

Les 36 échecs naturels sont catégorisés : 21 `cible_absente_formes`, 11 `chevauchement_spans`, 3 `non_rendu_sans_predication`, 1 `jetons_hors_predication`. Contrôles : vide 4/4 (+`None`), RSN corrompue 7/7, rôles permutés 61/61 corps modifiés et miroir 0/61, nettoyage RSN sale 0 champ interdit, idempotence 64/64, deux exécutions identiques. Limites et « ce qui pourrait le rendre faux » détaillés dans la fiche.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface_neutre.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/tests/test_n1_surface_neutre.py` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-n1-surface-v2.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister fichiers pertinents et état git
- **T1** Exécuter banc et tests N1 de référence
- **T1** Chercher format neutre dans rsn_interface
- **T1** Chercher usages de n1_surface et format preds
- **T1** Lire la suite du modèle natif
- **T1** Inspecter structure RSN produite sur le corpus
- **T1** Lire canonisation et vocabulaire des rôles
- **T1** Analyser les échecs du miroir
- **T1** Lire validation contexte RSNNatif et interface
- **T1** Analyser tokens restants dans le canon
- **T1** Vérifier doublons, idempotence canonisation, phrases sans prédication
- **T1** Catégoriser les 36 échecs du miroir
- **T1** Lire en-tête notation canonique N1Surface
- **T1** Vérifier import du modèle natif
- **T1** Exécuter le banc v2 et mesurer le temps
- **T1** Corriger comparaisons et vérifier JSON du banc
- **T1** Afficher mesures avant/après détaillées
- **T1** Corriger la preuve exemple tokens absents
- **T1** Tester la compatibilité avec N2RSN
- **T1** Exécuter les tests neutre et existants
- **T1** Écrire les résultats JSON et inspecter les contrôles
- **T1** Vérifier date et fichiers modifiés
- **T1** Relancer tests, CLI et vérifier livrables
- **T1** Regénérer les JSON finaux et vérifier identité

## 4. Mesures et résultats marquants

- **T1** `OK non-fuite : langue brute (100 %), normalisation langue=0, surface encore fuitée`
- **T1** `p002 KO "J'ai vu l'homme avec le télescope." -> "J'ai l'homme avec le télescope."`
- **T1** `p004 KO 'Il a couru pour attraper le bus.' -> 'Il pour attraper le bus.'`
- **T1** `p005 KO 'Il a parlé à Marie de son projet.' -> 'Il à Marie de son projet.'`
- **T1** `p006 KO "Elle a dit qu'elle viendrait hier." -> "Elle qu'elle viendrait hier."`
- **T1** `g009 KO 'Je pense que le chat dort.' -> 'Je que le chat dort.'`
- **T1** `g010 KO 'Quand il pleut, je reste à la maison.' -> 'Quand il pleut je à la maison.'`
- **T1** `g011 KO "Elle part parce qu'elle est fatiguée." -> "Elle parce qu'elle est fatiguée."`
- **T1** `g012 KO "Bien qu'il soit tard, il travaille." -> "Bien qu'il soit tard il."`
- **T1** `g013 KO "S'il vient, nous partirons." -> "S'il vient nous."`
- **T1** `g014 KO "Nous partirons dès qu'il arrivera." -> "Nous dès qu'il arrivera."`
- **T1** `g017 KO 'Il a offert un livre à Marie.' -> 'Il un livre à Marie.'`
- **T1** `g019 KO 'Il a parlé de son projet à Marie.' -> 'Il de son projet à Marie.'`
- **T1** `g020 KO "Je crois qu'il viendra demain." -> "Je qu'il viendra demain."`
- **T1** `g021 KO "Il travaille afin qu'elle réussisse." -> "Il afin qu'elle réussisse."`
- **T1** `g022 KO "Puisqu'il pleut, nous restons." -> "Puisqu'il pleut nous."`

