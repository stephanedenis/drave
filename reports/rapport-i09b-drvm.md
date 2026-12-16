# I09b (A2) — DRVM réel en features : A/B négatif (classique 1,0 vs 0,3333 / 0,5 / 0,5)

> **Ligne de roadmap** : I3.1 · **Date** : 2026-12-16 · **Verdict** : ⚠️ **le modèle natif
> DRVM réel est branché dans le banc A/B ; le classique reste** — modèle
> `work/n2h/base-propre.drvm` (**19 blocs, 126 tenseurs, 47 259 392 o**) lu par le binaire Rust
> `drave-core/target/release/drave` en mode `--drvm-forward` (top-5 logits) : **20 appels** ;
> N1 format **classique 1,0 vs DRVM 0,3333** (6 test), N2 classe **1,0 vs 0,5** (2 test),
> N3 politique **1,0 vs 0,5** (2 test) → **négatif écrit, classique conservé** ; φ invariant au
> format **2/2**.
>
> **Dispositif** : CPU seul, sans `torch`, sans GPU, sans réseau ; port
> [`PortDRVM`](../tools/interactions/natif_multisurface.py), mesure
> [`i09-drvm.json`](i09-drvm.json), test
> [`test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py), porte
> [`porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh). Contexte :
> [`rapport-i09-natifs-multisurfaces.md`](rapport-i09-natifs-multisurfaces.md) ; fiche
> [`I09-natifs-multisurfaces.md`](../docs/pilotage/backlog/I09-natifs-multisurfaces.md).

## Ce qui a été fait (A2)

- `torch` est absent de la machine ; le modèle natif ne peut pas être entraîné ni chargé par
  `tools/native_model.py`. Mais le dépôt contient le **moteur Rust** `drave-core` et des
  modèles **DRVM** dans `work/`.
- `PortDRVM` invoque `drave --drvm-forward MODELE PROMPT` (lecture seule, timeout 20 s) et
  extrait les **5 octets les plus probables et leurs logits** + la longueur du prompt ; ce sont
  les caractéristiques d'un **modèle natif réel**. Une petite tête **softmax numpy** est
  ajustée hors DRVM pour chaque tâche (N1, N2, N3).
- `drave --drvm-inspect` confirme le modèle : **DRVM v0, 19 blocs, 126 tenseurs, payload
  47 259 392 o** (47,3 Mo).
- `drave --drvm-ppl` **échoue** sur ce DRVM (`DRVM invalide : tenseur __gguf_kv absent`) : le
  mode perplexité GGUF n'est pas utilisable ; `--drvm-forward` l'est.

## Ce qui est mesuré

| tâche | classique | DRVM réel (tête softmax numpy sur top-5) | verdict |
|---|---:|---:|---|
| **N1 — surface → format** (6 test) | **1,0** | **0,3333** | négatif → classique |
| **N2 — corps → classe** (2 test) | **1,0** | **0,5** | négatif → classique |
| **N3 — état → coup** (2 test) | **1,0** | **0,5** | négatif → classique |
| **φ invariant au format** | — | **2/2** | même corps canonique → mêmes caractéristiques |
| appels DRVM | — | **20** | cache des prompts, ~2,7 s/appel (chargement du modèle) |

**Lecture.** Le modèle natif réel **sait** produire des caractéristiques (top-5 logits) sur un
prompt ; mais **sans tête entraînée dans le DRVM**, ces caractéristiques ne battent pas le
classique exact (détecteur de format, Naïve Bayes, minimax) sur ces petites tâches. C'est un
**négatif honnête** : le classique reste, et le banc A/B est prêt pour une vraie tête native.

## A18 — trois modèles DRVM réels comparés (16/12)

`tools/interactions/drvm_modeles.py` rejoue le même banc A/B (N1 format, N2 classe, N3
politique) sur trois modèles DRVM de `work/` (20 appels DRVM chacun, même corpus déterministe) :

| modèle | N1 format (classique vs DRVM) | N2 classe | N3 politique |
|---|---:|---:|---:|
| `n2h/base-propre.drvm` | 1,0 vs **0,3333** | 1,0 vs **0,5** | 1,0 vs **0,5** |
| `n2k/base-multi.drvm` | 1,0 vs **0,1667** | 1,0 vs **1,0** | 1,0 vs **0,5** |
| `n2j/base-nonambigu.drvm` | 1,0 vs **0,3333** | 1,0 vs **0,5** | 1,0 vs **1,0** |

**Contrôles** : `aucun_ne_bat_classique = true`, `blocages_nommes = true` ; les trois modèles
sont chargés par `--drvm-forward` (top-5 logits), aucun ne bat le classique sur ces tâches
(égalités N2/N3 comptées classique). Limites : le corpus reste minuscule (même 1+1 doc / 2+2
docs / 3+2 états), les features sont les top-5 logits seulement, et aucune tête n'est entraînée
dans le DRVM ; `torch` absent. Les modèles plus gros/plus récents ne changent pas le verdict
sur ce banc ; le fichier JSON [`i09-drvm.json`](i09-drvm.json) porte la section `modeles`.

## A54 — robustesse du port DRVM (16/12)

`test_drvm_erreurs.py` (**4 tests, 0,24 s**) avec binaires factices en répertoire temporaire :
port absent (`MOTEUR_DRVM_ABSENT`, `inspecter()` None), code non nul (`MOTEUR_DRVM_ERREUR`),
sortie illisible (`MOTEUR_DRVM_ERREUR`), timeout (`MOTEUR_DRVM_TIMEOUT`), prompt non textuel
(`PROMPT_INVALIDE`), sortie valide parsée + **cache** (2ᵉ appel = 1 seul appel sous-processus),
`_ab` égalité → classique, neuronal > classique → neuronal, inférieur → classique.

## Les contrôles négatifs

- **binaire ou modèle absent** → `MOTEUR_DRVM_ABSENT` nommé dans le JSON (la porte reste verte
  si le blocage est nommé et aucun résultat n'est prétendu) ;
- **sortie illisible** → `MOTEUR_DRVM_ERREUR` ;
- **timeout** → `MOTEUR_DRVM_TIMEOUT` ;
- **DRVM déclaré entraîné** : `port_natif_reel.entraine = false` ; la porte échoue si on le
  déclare entraîné ;
- **égalité** (classique 1,0 = neuronal 1,0) → `gagnant = classique`, jamais `neuronal` ;
- **φ** : le prompt du corps est le JSON canonique du corps seul (sans annotation/format) ;
  2/2 identiques.

## Ce qui pourrait le rendre faux

- **tête hors DRVM** : les poids du softmax sont ajustés par numpy, pas dans le modèle natif ;
  ce n'est pas « `drave-n0` a appris le format/la classe/l'action ». C'est un test d'interface
  et de features du modèle natif réel.
- **petits N** : 1 document train/1 test pour N1 (3+3 surfaces), 2+2 documents pour N2, 3+2
  états pour N3 ; les chiffres ne généralisent pas.
- **features pauvres** : `--drvm-forward` n'imprime que le **top-5** ; les 256 logits complets
  (ou les états cachés) donneraient peut-être plus, non mesuré ici.
- **coût** : ~2,7 s/appel (chargement du DRVM à chaque sous-processus) ; 20 appels ≈ 55 s ;
  une tête native dans le moteur éviterait ce coût.
- **`--drvm-ppl`** n'est pas utilisable sur ce DRVM (tenseur `__gguf_kv` absent) ; la mesure
  repose sur `--drvm-forward`.

## Limites nommées

- **dépendance numpy implicite** : `natif_multisurface.py` importe `numpy` (présent dans
  l'environnement, non déclaré dans `[project].dependencies = []`) ; signalé par
  `test_paquet_programme_i` (A127).

- **I09 reste partiel** : pas de tête native entraînée dans le DRVM, pas de `torch` ; N1/N2/N3
  restent servis par les blocs classiques. Le branchement d'une tête native (N1 par format,
  N2 plongement `φ`, N3 politique) est la suite quand l'entraînement natif sera possible.
- Pas de plongement dense entraîné sur RSN ; φ DRVM = features top-5 du prompt corps.

## Reproduire

```bash
bash tools/porte-natif-multisurface.sh
python3 -m tools.interactions.natif_multisurface --mesure reports/i09-drvm.json
```

## Fichiers

- [`tools/interactions/natif_multisurface.py`](../tools/interactions/natif_multisurface.py) — `PortDRVM` + banc A/B.
- [`tools/tests/interactions/test_natif_multisurface.py`](../tools/tests/interactions/test_natif_multisurface.py) — tests DRVM (port, déterminisme, inspection).
- [`tools/porte-natif-multisurface.sh`](../tools/porte-natif-multisurface.sh) — porte I09 (partielle).
- [`reports/i09-drvm.json`](i09-drvm.json) — JSON brut (20 appels DRVM + section `modeles` A18).
