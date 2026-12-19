Objet : intégrer le champ optionnel `bloc_fonctionnel` dans DRVM (Rust et Python) et mesurer un A/B réel matriciel dense vs natif événementiel sur un MLP réel.  
Question : le contrat DRVM est-il validé strictement sans casser les anciens manifestes, et les deux profils d'exécution sont-ils équivalents sur un MLP réel avec quels coûts mesurés ?  
Verdict : oui — validation stricte Rust/Python verte, ancien manifeste inchangé, A/B réel équivalent (écart max 3,11e-15 ≤ tolérance 1e-4), matriciel 0,991 ms médian vs natif 6,189 ms (×6,24).  
Date : 2026-12-19  
Chiffre : écart max matriciel/natif 3,1086e-15 (tolérance 1e-4) ; temps médian 0,9914 ms (matriciel) contre 6,1891 ms (natif), rapport 6,24× ; 1 539 événements (12 312 o à 8 o/événement) contre 2 752 valeurs denses (11 008 o à 4 o/valeur).  
Mesure : `python3 tools/bloc_fonctionnel_ab.py --repetitions 30 --tolerance 1e-4 --sortie-json reports/bloc-fonctionnel-drvm.json` ; Rust `cargo test --release` 175 tests verts ; Python `pytest` 14 tests + 30 sous-tests verts ; `bloc_fonctionnel.py --porte` code 0.  
Dispositif : CPU uniquement, sans GPU ; MLP réel 224→2304→224 = `blocks.0.ffn.up/down` du bloc `b0` de `work/n2h/base-propre.drvm` (SHA-256 `4577eb03fd3b8db7138f4b6ebe62fd2772b1109d4dd27d2a0bb7f47b34ffe880`, poids f32 4 138 880 o) ; entrée déterministe graine 20261219 ; 1 échauffement + 30 répétitions ; pré-registrement dans `work/bloc-fonctionnel-drvm/preregistrement.md` écrit avant mesure.  
Contrôle négatif : poids modifiés → écart 0,01337 > 1e-4 (matriciel et natif) ; entrée modifiée → écart 0,3171 > 1e-4 ; dimension dense 225≠224 refusée (`ENTREE_DIMENSION:225!=224`) ; événement d'indice 224 refusé (`EVENEMENT_HORS_BORNE:224`) ; profil inconnu refusé (`PROFIL_INCONNU:inconnu`) ; DRVM refuse `profil_actif` hors profils et `trace.interne=true`.  
Ce qui pourrait le rendre faux : un seul MLP (FFN d'un bloc) et non le modèle complet ; profil natif implémenté en Python/numpy événement par événement, pas un noyau natif Drave Rust/C ; même précision float64 et mêmes poids f32 dans les deux profils (l'écart 3e-15 ne mesure que l'ordre d'accumulation) ; mesure CPU ponctuelle sans contrôle de charge ; le champ DRVM est validé mais pas encore consommé par le moteur d'exécution.  
Tests/logs : `work/bloc-fonctionnel-drvm/{cargo-test.log,pytest.log,porte.log,ab.log,rust-inspect-reel.log}` ; JSON strict `allow_nan=False` dans `reports/bloc-fonctionnel-drvm.json`.

## 1. Champ DRVM `bloc_fonctionnel`

- **Python** (`tools/drvm.py`) : `bloc_fonctionnel` ajouté aux clés fermées de `blocks[]` (`CLES_BLOC`), validateur `valide_bloc_fonctionnel` appelé seulement si le champ est présent. Schéma validé : `surface` fermée `{entree, sortie}`, `profils` non vide ⊆ `{matriciel, natif}` sans doublon, `profil_actif` ∈ `profils`, `couches` non vide d'objets fermés `{nom, activation?}`, `surface_exposee` ⊆ `{surface_entree, surface_sortie}`, `trace` fermée `{surface: true, interne: false}`, `tolerance` nombre fini > 0. Clé inconnue, profil inconnu, couche exposée hors surface, trace interne par défaut, champ `null` ou mal typé : refus `DRVMError`.
- **Rust** (`drave-core/src/drvm.rs`) : mêmes constantes/fermetures et `verifie_bloc_fonctionnel` appelé dans `Drvm::open` si `bloc_fonctionnel` est présent. Tests : manifeste valide accepté, ancien manifeste sans champ accepté, 10 refus nommés (clé inconnue, profil inconnu, `profil_actif` hors profils, couche exposée hors surface, `trace.interne` vrai, tolérance 0, listes vides, clé de surface, clé absente).
- **Ancien manifeste inchangé** : un manifeste sans champ reste valide et le graphe relu est identique (test Python) ; le modèle réel `base-propre.drvm` (19 blocs, aucun `bloc_fonctionnel`) est lu par Python (`read_drvm(verifier=True)`) et par le chargeur Rust (`drave --drvm-inspect` : `DRVM v0 · 19 blocs · 126 tenseurs · payload 47259392 o`).
- **Compatibilité POC** : `BlocFonctionnel.manifeste_drvm()` produit le champ conforme (validé par `drvm.valide_bloc_fonctionnel`), sans modifier le `manifeste()` existant.

## 2. A/B réel (`tools/bloc_fonctionnel_ab.py`)

| grandeur | matriciel dense | natif événementiel |
|---|---|---|
| profil | `numpy.matmul` float64 sur poids f32 | listes valuées `[indice, valeur]` accumulées par événement |
| sortie | 224 valeurs | 224 valeurs (écart max 3,1086e-15 ≤ 1e-4) |
| temps médian (30 rép., 1 éch.) | 0,9914 ms (min 0,9832 ; p90 0,9933) | 6,1891 ms (min 5,8493 ; p90 6,2788) |
| rapport de temps | 1× | 6,24× |
| activations | 2 752 valeurs × 4 o = 11 008 o | 1 539 événements × 8 o = 12 312 o |
| détail événements | entrée 224 ; ffn_up 1 091 / 2 304 ; ffn_down 224 / 224 | |

Le JSON complet est dans `reports/bloc-fonctionnel-drvm.json` (écrit avec `json.dumps(..., allow_nan=False)`).

## 3. Limites et prochaine action

- **Limites** : CPU uniquement ; un seul MLP réel (FFN 224→2304→224 du bloc `b0`, pas le modèle complet) ; profil natif mesuré en Python/numpy par événement, pas un noyau natif Rust/C ; poids identiques f32 et accumulation float64 dans les deux profils ; pas de mesure d'énergie ni de charge multi-utilisateurs ; le champ `bloc_fonctionnel` est validé au chargement mais n'est pas encore lu/exécuté structuré par le moteur ; la validation du champ sur le fichier réel n'est pas testée (le fichier réel ne porte pas le champ), elle est testée sur manifestes synthétiques Rust et Python plus le validateur Python sur le champ du MLP réel.
- **Prochaine action** : exposer `bloc_fonctionnel` dans `Bloc` (Rust) et brancher le moteur sur ce contrat (surface seule, trace DRVF de surface/rejeu, refus des couches internes), puis étendre l'A/B à l'attention ou au modèle complet et à un noyau natif Rust/C.
