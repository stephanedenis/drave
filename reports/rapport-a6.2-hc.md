# A6.2 — le flux HC de DeepSeek-V4.1 : **1 638 400 valeurs par jeton**, 800 Mio par passe de 128 (dérivé, sans trace moteur)

> **En une ligne** : le modèle V4.1 est local (`DeepSeek-V4.1-Flash-Q2.gguf`, 365,7 Go),
> le `drave --config` et la sonde GGUF lisent **40 couches × 2 raccords × 4 copies ×
> 5 120 cachés = 1 638 400 valeurs f32 par jeton** (6 553 600 o), soit **800 Mio
> (838 860 800 o) par passe de 128 jetons** en borne basse ; la borne haute, qui compte
> les accès du buffer d'état (4× plus) et les coefficients, est à **3 201 Mio
> (3 356 590 080 o)**. C'est **dérivé** : aucun compteur moteur ne trace les copies HC.
>
> **Ligne de roadmap** : A6.2 (le flux HC, §7 #3) · **Date** : 2026-12-17 · Données :
> [`a6.2-hc.json`](a6.2-hc.json) · Outil : [`tools/compteur_flux_hc.py`](../tools/compteur_flux_hc.py) ·
> Tests : [`tools/tests/test_compteur_flux_hc.py`](../tools/tests/test_compteur_flux_hc.py).

## 1. Le dispositif

- **Sonde GGUF** : `python3 tools/compteur_flux_hc.py probe` lit **l'en-tête seul**
  (métadonnées + table des 1 046 tenseurs), jamais les 341 Go de poids.
  Présence locale prouvée : `os.path.exists/isfile/access(R_OK)` vrais, taille
  **365 713 686 528 o** (365,7 Go), `general.name = DeepSeek V4.1 Flash`.
  Config lue : `architecture = deepseek41`, `hidden = 5 120`, `couches = 40`,
  `hc_mult = 4`, `hc_sinkhorn_iters = 20`, `hc_eps = 1e-6`, `24` mélanges
  (`2·hc + hc²`) par raccord, **240 tenseurs `hc_*`** = 40 couches × 2 raccords
  (`attn`, `ffn`) × 3 (`fn`, `base`, `scale`).
- **Recoupement moteur** : `drave ... --config` (≈ 74 ms, sans passe complète) annonce
  la même chose : « `40` couches, cachés `5120`, hyper-connexions `4` copies ·
  `24` mélanges par couche · Sinkhorn `20` itérations · eps `1e-6` ».
- **Témoin synthétique** : `python3 tools/compteur_flux_hc.py temoin` rejoue
  `tools/mhc_v41_synthetique.py` (HC=4, H=2, 2 raccords) et vérifie les formes :
  état `x0/x1/x2 = 8` valeurs (4×2), `pre/post = 4`, `comb = 16`, mélanges `24`,
  formule basse `16` val/jeton, haute `120` val/jeton ; chaîne retardée ≠ directe
  (écart tête **0,669**).
- **Tests rapides** : `python3 -m unittest tools.tests.test_compteur_flux_hc -v` →
  **7 tests OK en 0,67 s**, sans le modèle 341 Go (GGUF factices de quelques centaines
  d'octets + configs injectées).

## 2. La convention et les chiffres

Ce qui est **compté** : l'**état HC** (les `hc` copies du résidu, `hc × hidden`
valeurs) **lu/écrit par raccord** — attention puis FFN à chaque couche, chaîne
mHC **retardée** de V4.1 (`pre` portée d'un raccord au suivant). Ce qui **n'est pas
compté** : sorties d'experts/FFN, poids et tenseurs, cache KV, compresseur, indexeur,
engram, normes. Le résidu du moteur est en **`f32`** (`model.rs` : `x: Vec<f32>`,
`Hc` en `Vec<f32>`, `Hc::melanger/retro` en `&[f32]`) → **4 o/valeur** (le GGUF
déclare `dtype=bfloat16` pour le modèle source, mais le moteur ne l'utilise pas
comme résidu).

| grandeur | par raccord | par jeton | par passe de 128 |
|---|---:|---:|---:|
| **borne basse** — 1 état HC par raccord (`hc×hidden`) | 20 480 val (81 920 o) | **1 638 400 val — 6 553 600 o** | **209 715 200 val — 838 860 800 o (800,00 Mio)** |
| état + coefficients (24 mélanges + 4 `pre` portée = 28) | 20 508 val (82 032 o) | 1 640 640 val — 6 562 560 o | 210 001 920 val — 840 007 680 o (801,09 Mio) |
| **borne haute** — accès buffer : sortie lit C + mélanger lit C + retro lit C et écrit C (4C) + 28 coeffs | 81 948 val (327 792 o) | 6 555 840 val — 26 223 360 o | **839 147 520 val — 3 356 590 080 o (3 201,09 Mio)** |

- **80 raccords** = 40 couches × 2 (attention + FFN) ; `1 638 400 = 80 × 4 × 5 120`.
- Ratios au fichier (365,7 Go) : borne basse **0,229 %** (838,9 Mo), borne haute **0,918 %**
  (3,36 Go). Les tenseurs de poids HC valent **78 651 840 o** (F16/F32, exclus) :
  le flux basse d'une passe de 128 en est **0,094×**, soit ~1 365 passes pour égaler
  les seuls poids HC.
- **Hors raccords** (exclus de la formule, comptés à part) : amorçage de l'embarquement
  en `hc` copies (C écrit) + repliement de tête sans poids appris (C lu) =
  `2C = 40 960 val = 163 840 o/jeton`, soit 20 Mio par passe de 128.

## 3. Les contrôles négatifs

| contrôle | résultat |
|---|---|
| **modèle absent** (`probe /tmp/modele-absent-a62-hc.gguf`) | code **2**, `MODELE_ABSENT: modèle local introuvable : …`, stdout vide — aucune dimension inventée |
| **GGUF sans `hc_*`** (config factice `raccords_par_couche=0`) | statut `SANS_HC`, flux **nul** (0 val, 0 o par jeton et par passe) |
| **`hc_mult=1`** avec tenseurs HC cohérents | statut `HC_REDUIT`, flux **réduit** (1 copie) et non nul : `16 hidden × 2 raccords × 2 couches = 64 val/jeton` sur le factice |
| **incohérences** | `hc_mult>1` sans tenseur `hc_*` → `CONFIG_INCOHERENTE` ; tenseurs `hc_*` sans `hc_mult` → `CONFIG_INCOHERENTE` ; dims `hc_fn` ≠ `[hc×hidden, 24]` → `CONFIG_INCOHERENTE` ; `hc_mult=3` avec 0 raccord → `CONFIG_INCOHERENTE` ; en-tête non GGUF → `FORMAT_NON_GGUF` |
| **constante arbitraire** | formule paramétrée, aucun défaut V4.1 : config `hidden=7, couches=3, hc=2, raccords=2, 5 jetons` → 84 val/jeton, 420 val/passe (f32 1 680 o, f16 840 o) ; champ manquant → `CONFIG_INCOMPLETE` |
| **témoin synthétique** | 12 contrôles de formes/tailles exacts, `ecarts = {}`, statut `OK` |

## 4. Ce qui pourrait être faux, et limites

- **Compteur dérivé, pas tracé** : le moteur ne journalise pas les octets HC lus/écrits ;
  aucun compteur Rust n'a été ajouté (mission : ne pas modifier le moteur). Le chiffre
  vient de la config GGUF + de la lecture de `model.rs`.
- **dtype supposé `f32`** : lu dans `model.rs` (`Vec<f32>`), non mesuré par un compteur ;
  un changement de backend en f16/bf16 diviserait par 2 (`--dtype` paramètre ce cas).
- **Borne haute = majorant uniforme** : le premier raccord (`pre_mix=None`) lit `h` au
  lieu de `C` pour le mélange et n'a pas de `pre` portée lue ; les 24 produits scalaires
  des mélanges lisent le flux aplati 24 fois en calcul, comptés comme 1 état lu par
  raccord (pas le trafic mémoire arithmétique).
- **Poids exclus** : 78,65 Mo de tenseurs `hc_*` et tous les experts/FFN hors flux ;
  le flux HC n'est pas un coût mémoire total.
- **Un seul modèle, aucune passe lourde** : pas de mesure de temps ni de bande passante,
  pas de passe complète sur le 341 Go ; valable pour ce fichier V4.1 (40 couches,
  4 copies, hidden 5120), et la lecture GGUF des modèles découpés n'est pas testée sur
  un vrai fichier découpé.

## 5. Fichiers et commandes

```sh
python3 tools/compteur_flux_hc.py probe          # présence, taille, config, raccords (JSON)
python3 tools/compteur_flux_hc.py config         # config HC lisible
python3 tools/compteur_flux_hc.py flux --texte   # bornes basse / intermédiaire / haute
python3 tools/compteur_flux_hc.py temoin         # validation sur mhc_v41_synthetique.py
python3 -m unittest tools.tests.test_compteur_flux_hc -v   # 7 tests, 0,67 s
```

- [`tools/compteur_flux_hc.py`](../tools/compteur_flux_hc.py) — compteur dérivé + sonde GGUF + témoin.
- [`tools/tests/test_compteur_flux_hc.py`](../tools/tests/test_compteur_flux_hc.py) — tests rapides et contrôles négatifs.
- [`reports/a6.2-hc.json`](a6.2-hc.json) — chiffres, convention, contrôles, limites.
