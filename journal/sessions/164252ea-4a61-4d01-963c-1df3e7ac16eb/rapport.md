# Session 164252ea — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-17/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `164252ea-4a61-4d01-963c-1df3e7ac16eb` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-17 09:08 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 20 |
| Appels d'outils | 27 |
| Fichiers touchés | 1 |
| Commandes | 19 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée à ~50 min : réduire la fuite de surface du format RSN v1 pour N1 et tenter d'améliorer le miroir réel (actuellement 28/64), en livrant une mesure et une fiche.  CONTRAINTES ABSOLUES : ne touche jamais docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/, back … [3950 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du dépôt Drave, working dir /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Mission autonome bornée … [4230 caractères tronqués]

*27 appels d'outils.* Actions notables :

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
- … et 8 autres

**Synthèse produite :**

⏵ Écriture du module de projection neutre et de sa mesure

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/n1_surface_neutre.py` | 1 | 0 |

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

