Objet : exposer le champ optionnel `bloc_fonctionnel` dans la structure Rust `Bloc` et poser la première règle moteur/chargeur sur son contrat (surface seule).  
Question : le contrat `bloc_fonctionnel` est-il conservé structuré dans `Bloc` avec un résumé lisible, sans changer les anciens manifestes, et le moteur refuse-t-il nommément un bloc fonctionnel non encore branché ?  
Verdict : oui — champ structuré lu et exposé (`Bloc.bloc_fonctionnel: Option<BlocFonctionnel>`, 9 champs), résumé dans `resume()`/`--drvm-inspect`, 176 tests Rust verts, ancien DRVM réel inchangé (diff vide), moteur natif et conversion GGUF refusent nommément un bloc fonctionnel (code 3).  
Date : 2026-12-19  
Chiffre : 176 tests Rust verts (0 échec, +1 test et assertions ajoutées, contre 175 avant) ; 19 blocs / 126 tenseurs / 47 259 392 o relus avec un diff de 0 ligne ; DRVM synthétique de 800 o (manifeste 674 o) → 1 bloc fonctionnel exposé (`surface->rsn`, `profils [matriciel,natif]`, `actif=matriciel`, `couches [h0:relu,h1]`, `trace interne=false`, `tol=0.0001`) ; refus moteur et trace interne en code 3.  
Mesure : `cargo test --release` dans `drave-core` → `test result: ok. 176 passed; 0 failed` ; `cargo build --release` ; `drave --drvm-inspect work/n2h/base-propre.drvm` avant/après (diff vide) ; `drave --drvm-inspect` sur le DRVM synthétique ; `drave --drvm-generate` sur le DRVM synthétique (refus attendu).  
Dispositif : CPU uniquement, sans GPU ni FPGA ; dépôt Drave ; `drave-core/src/drvm.rs` et `drave-core/src/native.rs` ; fixture réelle `work/n2h/base-propre.drvm` ; DRVM synthétiques dans `work/bloc-fonctionnel-moteur/`.  
Contrôle négatif : `bloc_fonctionnel` invalide (`trace.interne=true`) → `DRVM invalide : bloc_fonctionnel du bloc b0.trace.interne doit être false (trace interne par défaut refusée)`, code 3 ; tentative d'exécution native du bloc fonctionnel valide → `bloc fonctionnel non exécuté par le moteur natif : b0 (...) : seul le contrat de surface est déclaré, l'exécution du bloc fonctionnel reste à brancher`, code 3 ; les 10 refus existants (clé inconnue, profil inconnu, hors profils, couche hors surface, trace interne, tolérance 0, listes vides, clé de surface, clé absente) restent verts ; manifeste sans champ → `Bloc.bloc_fonctionnel == None` et sortie `resume()` identique à l'ancienne.  
Ce qui pourrait le rendre faux : la garde moteur refuse tout `bloc_fonctionnel` parce que le noyau d'exécution du contrat (profils `matriciel`/`natif`, surface/rejeu DRVF) n'est pas branché ; elle ne prouve donc pas l'équivalence fonctionnelle, seulement l'absence de silence ; le résumé `resume()` est un format texte non versionné qu'un script pourrait vouloir parser ; les tests de refus moteur utilisent un manifeste synthétique sans architecture, pas un modèle complet exécutable.  
Tests/logs : `work/bloc-fonctionnel-moteur/{cargo-test.log,cargo-build.log,inspect-avant.log,inspect-apres.log,inspect-diff.log,inspect-synthetique.log,refus-moteur.log,refus-trace-interne.log}` ; JSON strict `allow_nan=False` dans `reports/bloc-fonctionnel-moteur.json`.

## 1. Champ exposé dans `Bloc`

- `drave-core/src/drvm.rs` : ajout de `CoucheBlocFonctionnel { nom, activation: Option<String> }` et `BlocFonctionnel { surface_entree, surface_sortie, profils, profil_actif, couches, surface_exposee, trace_surface, trace_interne, tolerance }`.
- `Bloc` porte désormais `pub bloc_fonctionnel: Option<BlocFonctionnel>` ; `None` pour un bloc ordinaire (`blocs.push` inchangé pour les anciens manifestes).
- `verifie_bloc_fonctionnel` devient `lit_bloc_fonctionnel(bf, id) -> Result<BlocFonctionnel, ErreurDrvm>` : mêmes clés fermées, mêmes 10 refus nommés, mêmes messages ; le parseur **remplit** le champ au lieu de seulement valider puis jeter.
- `BlocFonctionnel::resume()` rend une ligne lisible : `surface surface->rsn · profils [matriciel,natif] actif=matriciel · couches [h0:relu,h1] · exposee [surface_entree,surface_sortie] · trace surface=true interne=false · tol=0.0001`.
- `Drvm::resume()` ajoute `· N bloc(s) fonctionnel(s)` et la ligne `bloc_fonctionnel <id> : ...` **seulement** si un bloc porte le champ ; sans champ, la ligne est exactement celle d'avant. `drave --drvm-inspect` affiche donc le résumé sans changement de `main.rs`.

## 2. Première règle moteur/chargeur

- `drave-core/src/native.rs` (`Native::open`) : refus nommé si un bloc porte `bloc_fonctionnel` et satisfait la règle de surface (`BlocFonctionnel::surface_seule()` : `surface_exposee` ⊆ `{surface_entree, surface_sortie}`, `trace.surface=true`, `trace.interne=false`, `profil_actif` ∈ `profils`), avec le message `bloc fonctionnel non exécuté par le moteur natif : <id> (...) : seul le contrat de surface est déclaré, l'exécution du bloc fonctionnel reste à brancher`. Un bloc hors contrat de surface (déjà impossible au parseur) a son propre refus.
- `drave-core/src/drvm.rs` (`Drvm::en_gguf`) : même garde avant conversion, message `bloc fonctionnel non exécuté par la conversion GGUF : <id> (...)`.
- Raison : les profils du contrat (`matriciel`, `natif`) ne sont pas les profils du moteur (`defaut`, `bloque`, `flou`, `court`) ; le chargeur ne peut pas exécuter le contrat sans mentir. La règle est donc un refus explicite, pas une intégration partielle silencieuse.
- Aucune API existante retirée : `Bloc` gagne un champ public optionnel, `Drvm::open`, `Drvm::resume`, `Drvm::en_gguf` et `Native::open` gardent leurs signatures ; les manifestes sans champ gardent leur comportement exact.

## 3. Résultats mesurés

| contrôle | commande | résultat |
|---|---|---|
| tests Rust | `cargo test --release` (dans `drave-core`) | 176 passed, 0 failed, 0 ignored (0,34 s) ; `le_champ_bloc_fonctionnel_est_optionnel_et_valide` et nouveau `le_moteur_refuse_un_bloc_fonctionnel_non_branche` verts |
| ancien DRVM réel | `drave --drvm-inspect work/n2h/base-propre.drvm` avant/après | code 0 ; 146 lignes ; diff vide ; `DRVM v0 · 19 blocs · 126 tenseurs · payload 47259392 o` |
| DRVM synthétique | `drave --drvm-inspect work/bloc-fonctionnel-moteur/bloc-fonctionnel-synthetique.drvm` | code 0 ; ligne `1 bloc(s) fonctionnel(s)` + détail `bloc_fonctionnel b0 : surface surface->rsn · profils [matriciel,natif] actif=matriciel · couches [h0:relu,h1] · exposee [surface_entree,surface_sortie] · trace surface=true interne=false · tol=0.0001` |
| refus moteur | `drave --drvm-generate work/.../bloc-fonctionnel-synthetique.drvm abc 4` | code 3 ; `bloc fonctionnel non exécuté par le moteur natif : b0 ...` |
| refus trace interne | `drave --drvm-inspect work/.../bloc-fonctionnel-invalide-trace-interne.drvm.invalide` | code 3 ; `bloc_fonctionnel du bloc b0.trace.interne doit être false (trace interne par défaut refusée)` |
| test unitaire ancien manifeste | assertion dans `drvm.rs` | `bloc_fonctionnel.is_none()` et `resume()` == `DRVM v0 · 1 blocs · 1 tenseurs · payload 4 o` |

## 4. Limites et prochaine action

- **Limites** : aucun noyau natif complet du contrat n'est branché (pas de profil `matriciel` Rust, pas de trace/rejeu DRVF de surface, pas de chargement des couches internes) ; la règle livrée est un refus de surface, pas une exécution ; un seul DRVM synthétique porte le champ (le fichier réel n'en porte pas) ; pas de porte shell `porte-bloc-fonctionnel.sh` créée à ce stade ; pas de modification de `tools/drvm.py` (hors périmètre).
- **Prochaine action** : brancher un premier profil exécutable du contrat dans le moteur (profil `matriciel` sur la surface, trace DRVF de surface, refus des couches internes), puis étendre l'A/B au modèle complet et le test DRVM synthétique avec architecture exécutable.
- **Diff d'état pour `en-cours`** : `bloc_fonctionnel` exposé structuré dans `Bloc` (drvm.rs) ; résumé dans `resume()`/`--drvm-inspect` ; règle moteur/GGUF : refus nommé d'exécuter un bloc fonctionnel (surface seule) non branché ; 176 tests Rust verts ; DRVM réel inchangé.
- **Commit** : aucun.
