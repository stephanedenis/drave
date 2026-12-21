Objet : brancher le premier profil exécutable du contrat `bloc_fonctionnel` dans le moteur Rust — profil `matriciel` dense, surface native, trace/rejeu DRVF v4 de surface et refus nommés.  
Question : le contrat `bloc_fonctionnel` est-il exécuté par un premier profil Rust réel sur le MLP 224→2304→224, avec une trace de surface identique au rejeu et des couches internes refusées ?  
Verdict : oui — le profil `matriciel` Rust exécute le MLP réel avec un **écart max 0,0** contre la référence Python f64 (tolérance 1e-4), la trace/rejeu DRVF v4 de surface a un **SHA identique** (`993ec1cd…e7d9`), la couche interne `ffn_up` est refusée en code 3 et le profil `natif` est refusé nommément ; **181 tests Rust** et **18 tests Python P0** verts.  
Date : 2026-12-20  
Chiffre : **181 tests Rust** (176 avant, +5) et **18 tests Python P0** (4 nouveaux) ; MLP réel 224→2304→224, 1 034 720 paramètres ; **écart max Rust vs Python f64 = 0,0** ; trace DRVF v4 de **3 620 o**, SHA `993ec1cd3431d6b7282ff0295f167f3e3910798568654f4aaaeaf6cda3d7e7d9` identique au rejeu (écart 0) ; exécution CLI mesurée **14,523 ms** processus et chargement DRVM compris ; fixture persistante `work/bloc-fonctionnel-moteur/base-propre-bf.drvm` (SHA `ccb22490…75db`, payload 4 138 880 o).  
Mesure : `cargo test --release` dans `drave-core` → `test result: ok. 181 passed; 0 failed; 0 ignored` (0,35 s) ; `cargo build --release` ; `python3 -m unittest tools.tests.test_bloc_fonctionnel tools.tests.test_drvm_bloc_fonctionnel tools.tests.test_bloc_fonctionnel_executable` → 18 tests ; `python3 tools/bloc_fonctionnel_exec.py --ab-reel --json reports/bloc-fonctionnel-executable.json` ; `drave --drvm-bloc-executer` avec `--trace`, puis `--drvm-bloc-rejouer --trace-sortie` ; `drave --drvm-inspect` sur la fixture réelle.  
Dispositif : CPU seul, sans GPU ni FPGA ; `drave-core/src/bloc_fonctionnel.rs` + CLI `drave-core/src/main.rs` (`--drvm-bloc-executer`, `--drvm-bloc-rejouer`) ; `tools/bloc_fonctionnel_exec.py` ; `tools/tests/test_bloc_fonctionnel_executable.py` ; source `work/n2h/base-propre.drvm`, MLP `blocks.0.ffn.up/down` du bloc `b0` ; fixture persistante `work/bloc-fonctionnel-moteur/base-propre-bf.drvm` ; JSON strict `reports/bloc-fonctionnel-executable.json`.  
Contrôle négatif : couche interne `--couche ffn_up` → code 3, `DRVM invalide : couche non exposée à la surface du bloc fonctionnel b0 : ffn_up (surface_exposee [surface_entree,surface_sortie]) ; les couches internes ne sont pas adressables` ; profil actif `natif` → `profil non exécuté par le premier profil du bloc fonctionnel b0 : natif (seul matriciel est branché)`, code 3 ; entrée non finie (`nan,1`) → `entrée non finie`, code 3 ; dimension d'entrée fausse → `dimension d'entrée invalide`, code 3 ; tenseur absent, activation `tanh`, dimension incohérente entre couches, trace en version 99, trace tronquée et sortie altérée hors tolérance au rejeu → refus nommés (tests Rust) ; sans le champ `bloc_fonctionnel`, les 176 tests et le DRVM réel restent inchangés.  
Ce qui pourrait le rendre faux : le profil `matriciel` n'est branché que pour une **surface autonome** (CLI dédié) ; `Native::open` et `Drvm::en_gguf` refusent encore nommément un bloc fonctionnel dans un modèle complet ; seuls matmul dense + biais + `relu`/`identite` sont exécutés, avec poids f32 et accumulation f64 ; le DRVF v4 de surface (f64 exact) n'est pas lu par les lecteurs de flux v1–v3 ; une seule entrée déterministe sur le MLP du bloc b0, pas le modèle complet ni un corpus ; le temps de 14,5 ms inclut le démarrage du processus et le chargement DRVM ; pas encore de porte shell `porte-bloc-fonctionnel.sh`.  
Tests/logs : `work/bloc-fonctionnel-moteur/{base-propre-bf.drvm,ab-reel.json}` ; `reports/bloc-fonctionnel-executable.json` ; tests `tools/tests/test_bloc_fonctionnel_executable.py` et module Rust `bloc_fonctionnel::tests` (5 tests).

## 1. Premier profil exécutable

- `drave-core/src/bloc_fonctionnel.rs` : `charger(d, bloc_id)` lit le contrat `bloc_fonctionnel`, vérifie la surface seule et le profil actif, charge les couches internes depuis le payload DRVM : `bf.<bloc>.<couche>.weight` (shape `[sortie, entree]`, f32 brut) et `bf.<bloc>.<couche>.bias` (shape `[sortie]`, f32 brut), puis valide dimensions, biais, dtype, quant et valeurs finies.
- `BlocFonctionnelMatriciel::executer(entree)` : matmul dense f64, biais, `relu` ou `identite` ; refuse profil non exécuté, dimension fausse, entrée/sortie non finie. Aucune méthode n'expose un état interne : `verifier_couche` n'accepte que `surface_exposee` et refuse une couche interne en la nommant.
- CLI : `drave --drvm-bloc-executer MODELE.drvm BLOC --entree a,b,c [--trace TRACE.drvf] [--couche surface_sortie]` imprime un JSON strict (profil, surface, entrée, sortie, tolérance, SHA de trace) ; `drave --drvm-bloc-rejouer MODELE.drvm BLOC TRACE.drvf [--trace-sortie F]` revérifie la tolérance et le SHA identique.
- Le champ DRVM n'a pas changé : aucun nouveau champ de manifeste, convention de tenseurs uniquement ; les anciens DRVM restent lisibles et sans effet.

## 2. Trace/rejeu DRVF v4 de surface

- Format additif **DRVF v4** (`docs/implantation/format-flux.md`) : en-tête `DRVF` + version 4 + `n_ports=2` + réservé 0 (14 o), puis un enregistrement par port (`port u16`, `position u32=0`, `n u32`, `n × f64 LE`) et sentinelle `0xFFFF`. Port 0 = `surface_entree`, port 1 = `surface_sortie` ; aucune couche interne n'est écrite.
- `ecrire_trace_surface` / `lire_trace_surface` refusent magie, version, port inconnu ou dupliqué, position non nulle, troncature, octets après sentinelle et valeurs non finies. Les lecteurs de flux v1–v3 refusent v4 nommément ; `FluxRelecteur` reste inchangé.
- `rejouer` relit l'entrée de surface, ré-exécute le même profil et compare la sortie à la tolérance déclarée ; il refuse `rejeu hors tolérance` au-delà.

## 3. Résultats mesurés

| contrôle | commande | résultat |
|---|---|---|
| tests Rust | `cargo test --release` (dans `drave-core`) | 181 passed, 0 failed, 0 ignored (0,35 s) ; 5 nouveaux tests `bloc_fonctionnel::tests` |
| tests Python P0 | `python3 -m unittest ...` | 18 tests verts (4 nouveaux CLI/A-B réel) |
| A/B réel | `python3 tools/bloc_fonctionnel_exec.py --ab-reel --json ...` | 224→2304→224 ; écart max Rust vs Python f64 **0,0** ; tolérance 1e-4 ; 14,523 ms (processus compris) |
| trace/rejeu | `--drvm-bloc-executer … --trace`, puis `--drvm-bloc-rejouer … --trace-sortie` | v4, 3 620 o ; SHA original = rejeu `993ec1cd…e7d9` ; écart rejeu 0 ; identique `true` |
| refus interne | `--drvm-bloc-executer … --couche ffn_up` | code 3, `couche non exposée à la surface … ffn_up …` |
| refus profil | fixture `profil_actif=natif` | code 3, `profil non exécuté … natif (seul matriciel est branché)` |
| fixture réelle | `drave --drvm-inspect work/bloc-fonctionnel-moteur/base-propre-bf.drvm` | 1 bloc fonctionnel, 4 tenseurs `bf.b0.*`, actif `matriciel`, couches `ffn_up:relu,ffn_down:identite` |

## 4. Limites et prochaine action

- **Limites** : surface autonome par CLI, pas encore intégrée à `Native::open`/GGUF d'un modèle complet ; seul le profil `matriciel` est branché ; noyaux limités à matmul dense + biais + `relu`/`identite` ; poids f32, calcul f64 ; DRVF v4 de surface non lu par les flux v1–v3 ; trace à position 0 ; une seule entrée réelle mesurée ; pas de porte shell dédiée.
- **Prochaine action** : intégrer le profil `matriciel` dans `Native::open`/GGUF pour un modèle complet, brancher le profil `natif`, créer `tools/porte-bloc-fonctionnel.sh` (P1–P6 sur la fixture réelle + contrôles négatifs), puis étendre l'A/B à un corpus et aux noyaux GPU/FPGA.
- **Diff d'état pour `en-cours`** : P0 premier profil exécutable livré — `bloc_fonctionnel.rs` + CLI exécution/rejeu, tenseurs `bf.<bloc>.<couche>`, trace DRVF v4 de surface, refus couches internes/profil natif ; A/B réel écart 0,0 ; 181 tests Rust, 18 Python P0 ; 1 235 fiches / 1 712 JSON.
