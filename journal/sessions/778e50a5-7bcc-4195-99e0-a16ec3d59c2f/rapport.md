# Session 778e50a5 — Tu es un sous-agent du

> **Journaux :** [le jour](../../2026-12-01/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `778e50a5-7bcc-4195-99e0-a16ec3d59c2f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-01 14:50 |
| Durée | 0.4 h |
| Tours | 1 |
| Messages | 69 |
| Appels d'outils | 86 |
| Fichiers touchés | 5 |
| Commandes | 72 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiffres mesurés, négatifs écrits. Ne committe pas ; ne touche pas docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, AGENTS.md, journal/. Écris uniquement dans reports/ et work/.  MISSION : **A6.2 — le flux** du moteur (le joint réel du graphe : experts, hyper-connexions, frontière … [1843 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Tu es un sous-agent du projet Drave. Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Français, ton sobre, chiff … [2123 caractères tronqués]

*86 appels d'outils.* Actions notables :

- bash — Lister reports et structure moteur
- read
- bash — Trouver le vrai chemin du moteur
- bash — Lire JSON residence et trouver petits modèles
- bash — Taille des fichiers moteur et arborescence Rust
- bash — Repérer fonctions et options du moteur Python
- bash — Localiser le moteur MoE utilisé par A6.2
- bash — Poids des modules Rust et README
- bash — Lire le harnais de mesure A6.2
- bash — Chercher les options dans main.rs
- job_output
- bash — Lire les sondes de flux existantes
- bash — Repérer trace-flux et la porte flux
- bash — Lister fiches flux existantes
- … et 68 autres

**Synthèse produite :**

⏵ Clôture : mission A6.2 flux terminée, livrables écrits et parent notifié

**A6.2 — le flux : mesuré, distinct du chargement.** Rien commité ; écritures limitées à `reports/` et `work/`.

\## Ce qui est mesuré

Dispositif : `Qwen2.5-0.5B-Q8_0` (531 Mo, 24 couches, hidden 896), 128 jetons, froid/chaud × sans/avec `--trace-flux`, 3 répétitions par cellule.

- **Flux d'activations** : `16 592 092 o` écrits = **3,12 %** du fichier ; 6 144 listes = 128 × 24 × **2 joints** (entrée de bloc, entrée de FFN) ; **691 337 o/couche** (0,36 % d'écart) ; **5 400 o/bloc/jeton** ; densité **99,95 %** (895,5/896) — la trace 8 bits est dense.
- **Chargement** : **502,7 Mio** lus, **2,28 s** (froid−chaud), **220,5 Mio/s**. Froid 9,73 s vs chaud 7,45 s. Une couche pèse 22,13 Mo, soit **~4 100 jetons** de flux pour l'amortir.
- **Coût de la trace** : +0,17 s à chaud, +0,03 s à froid, dans le bruit.
- **Contrôles** : PPL **22,7321 sur 18 passes** ; octets lus identiques (1 029 496 blocs froids, 0 chauds) ; couche 0 seule = 343 322 o (2,07 %, attendu 2,08 %) ; couche 99 = 16 o ; 32 jetons = même chargement, calcul 1,8 s vs 5,2 s.
- **Joint experts (30B, dérivé + run 1 couche)** : expert moyen 2,857 Mo → **1,097 Go/jeton** ; **210,6 Go par passe de 192 jetons = 11,4× le fichier = 12,0× les poids experts**, entièrement en RAM (18,5 Go tient dans 125 Go). `/proc/self/io` ne voit que les 17,3 Go du chargement — c'est la correction d'A6.2. Run réel : 64 sélections, **43 experts distincts**, 195,8 Mo touchés, 1,70 GiB lus.

\## Négatifs nommés

1. **Hyper-connexions non mesurées** : aucun V4.1 local, aucun compteur de flux HC.
2. **Frontières non pesées** : seule la taille d'état est dérivée (8 192 o/jeton/coupe).
3. Le **1,097 Go/jeton experts** reste dérivé, pas un compteur de run.

\## Fichiers et commandes

- `reports/rapport-flux-a6.2.md`, `reports/flux-a6.2.json`
- `work/flux-a6.2/{mesure_flux.sh, repetitions.sh, depouille.py, fabrique_json.py, mesures.json, *.drvf, routage30.txt}`
- `bash work/flux-a6.2/mesure_flux.sh` · `bash work/flux-a6.2/repetitions.sh` · `python3 work/flux-a6.2/depouille.py`

\## Prochaine action

Chronomètre **par couche** dans `forward` + compteur d'octets dans `Vue4`/`CacheExpertsRam` (remplacer le 1,097 Go/jeton dérivé) ; puis trace v3 (`DRAVE_TRACE_BLOCS=1`) pour comparer 2 o/activation à 3 o.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/flux-a6.2/mesure_flux.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/flux-a6.2/repetitions.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/flux-a6.2/depouille.py` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-flux-a6.2.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/flux-a6.2/fabrique_json.py` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Lister reports et structure moteur
- **T1** Trouver le vrai chemin du moteur
- **T1** Lire JSON residence et trouver petits modèles
- **T1** Taille des fichiers moteur et arborescence Rust
- **T1** Repérer fonctions et options du moteur Python
- **T1** Localiser le moteur MoE utilisé par A6.2
- **T1** Poids des modules Rust et README
- **T1** Lire le harnais de mesure A6.2
- **T1** Chercher les options dans main.rs
- **T1** Lire les sondes de flux existantes
- **T1** Repérer trace-flux et la porte flux
- **T1** Lister fiches flux existantes
- **T1** Lire fiches analyse-flux et a83a-flux
- **T1** Chercher hyper-connexions et frontières
- **T1** Chargement chronométré et cache experts
- **T1** Messages de chargement du moteur
- **T1** Options de profilage par bloc
- **T1** Options de profil perplexité et neurones
- **T1** Lire le cache RAM des experts
- **T1** Lister les GGUF disponibles
- **T1** Où la trace de flux est écrite et résumée
- **T1** Support DRVM du moteur Rust et modèles 34M
- **T1** Résumé de fin de trace et profil
- **T1** Lire stats_experts
- **T1** Chercher compteurs experts dans model.rs
- **T1** Profil par expert : activation et sortie
- **T1** Champs de comptage experts
- **T1** Liste complète des variables de mesure
- **T1** Trace de routage experts et compteurs GPU
- **T1** Occupation des poids et profil experts
- **T1** Vérifier binaire compilé et ids
- **T1** Quand le profil experts s'active
- **T1** Test rapide du moteur sur le petit modèle
- **T1** Trouver le calcul des paires et des postes
- **T1** Chronométrage interne du moteur
- **T1** Lire le bloc de comptabilité paires/postes
- **T1** Chercher traces existantes exploitables
- **T1** Lire la mesure experts A2.6
- **T1** Contexte d'écriture de la trace
- **T1** Format de trace et lecteur existant
- … et 32 autres

## 4. Mesures et résultats marquants

- **T1** `"lot": "accelere le calcul (+31 % de tok/s), ne divise pas les lectures",`
- **T1** `[still running after 60000ms; moved to background job bash-1222]`
- **T1** `### Tailles d'encodage (bits/poids, densité 99,2 %)`
- **T1** `qui perd la magnitude. Les listes ne gagnent que sous ~20 % de densité : c'est la`
- **T1** `| 0 % | 0 | — | — | **0,049** | **×10** |`
- **T1** `| 1 % | 43 560 | 0,11 G év/s | **0,84** | 0,052 | ×7,5 |`
- **T1** `| 5 % | 217 851 | 0,54 | **2,95** | 0,074 | ×5,5 |`
- **T1** `| 10 % | 433 035 | 1,07 | **4,02** | 0,108 | ×3,8 |`
- **T1** `| 25 % | 1 082 120 | 2,31 | **4,91** | 0,220 | ×2,1 |`
- **T1** `| 50 % | 2 163 317 | 3,76 | **5,51** | 0,392 | ×1,5 |`
- **T1** `| 100 % | 4 325 087 | 5,77 | **5,80** | 0,746 | ×1,0 |`
- **T1** `- **Coût fixe : 0,484 ms → 0,049 ms** grâce au pool persistant (threads et`
- **T1** `**×8,5 en régime creux**, précisément le régime qui nous intéresse.`
- **T1** `- **Le débit varie de ×15** entre densité nulle (0,049 ms) et pleine (0,746 ms) —`
- **T1** `- **Pic : 5,80 G événements/s** (contre 4,66 avant), soit 75 % du banc C de`
- **T1** `croisement mesuré est à ~22 % de densité) — mais elle se prend PAR COUCHE, pas`
- **T1** `"controle": "décalage de 10 % de la référence refusé par la même expression",`
- **T1** `Le croisement push/pull du projet est mesuré à **~22 % de densité** — corrigé le 27/09 dans`
- **T1** `[`rapport-croisement-push-pull.md`](rapport-croisement-push-pull.md) §1 (ce rapport disait 10 %, c'était`
- **T1** `| **9** | **20,1 %** | 6 | 40,5 % |`
- **T1** `| 0 | 25,9 % | 5 | 45,6 % |`
- **T1** `| 4 | 26,7 % | **1** | **56,3 %** |`
- **T1** `| 3 | 28,8 % | 8 | 29,2 % |`
- **T1** `Neurones actifs dans au moins 90 % des jetons, par couche : **0,89 % à 1,90 %**`
- **T1** `et c'est cohérent avec la mesure d'activation du projet (0,08 % « chauds » plus`
- **T1** `de 90 % du temps sur un autre modèle et un autre seuil).`
- **T1** `Par couche, les **10 % de neurones les plus forts portent 26 % à 67 %** de la`
- **T1** `magnitude, et le 1 % le plus fort en porte 5 % à 16 %. La couche 9 est la plus`
- **T1** `concentrée (67 % pour 10 %), la couche 1 la moins (26 %) — et c'est aussi la plus`
- **T1** `**28 % à 86 %**. Les couches 5 à 8 se partagent 84-86 % de leurs neurones`
- **T1** `partage que 28 %.`
- **T1** `# A8.3a — `porte-flux` : le régime 1 % a ses propres références`
- **T1** `> **Ligne de roadmap** : A8.3a · **Date** : 2026-10-29 · **Verdict** : ✅ **le régime 1 % est`
- **T1** `> références f32 **61,9920 / 60,8135** et 1 % **58,3200 / 62,7357** ; données`
- **T1** `| mode | f32 réf / écart | 1 % réf / écart | 1 % plafond | état |`
- **T1** `Le plafond du régime 1 % est nommé, pas hérité du f32.`
- **T1** `- **1 %** : 58,3200 / 62,7357, plafonds 1 % → ✅.`
- **T1** `- **Sans le mode dual**, le gate 1 % échouait sur la référence (111,8003 dans A8.3) ; c’est le`
- **T1** `- `tools/porte-flux.sh` — mode dual f32 / 1 %.`
- **T1** `drave-core/src/materiel.rs:15://! | RAM, 10 cœurs + leurs hyperthreads | 18,7 Go/s (+27 % sur 10 cœurs secs) |`
- **T1** `drave-core/src/materiel.rs:16://! | RAM, 20 cœurs + hyperthreads | 18,9 Go/s — **rien de plus** |`
- **T1** `drave-core/src/materiel.rs:319:        // leurs hyperthreads (+27 %, la latence mémoire est masquée et le L2`
- **T1** `drave-core/src/materiel.rs:324:bande passante mémoire sature : 20 cœurs = 22,5 Go/s, 20 cœurs + hyperthreads = 18,9",`
- **T1** `drave-core/src/placement.rs:335:/// **+2,28 %** sur les premières, **+0,03 %** sur les dernières. La frontière mesurée`
- **T1** `// perplexité 19,143 contre 19,172, argmax identique sur 191/191 positions,`
- **T1** `/// experts distincts, 50 % des lectures dans 394 experts, 31,9 % de réutilisation`
- **T1** `/// (31 jetons) : **145,1 s sans cache, 151,2 s à 4 Go (+4 %), 175,5 s à 32 Go`
- **T1** `/// (+21 %)** — plus le cache est grand, plus il coûte. Le drapeau reste, éteint`
- **T1** `// ~1 152 allocations de 0,88 Mo par jeton (et leurs défauts de page).`
- **T1** `// tous les cœurs physiques : mesuré, 10 threads rendent 14,3 Go/s contre`
- **T1** `// 22,5 à 20 — le `cpu / 2` laissait 36 % sur la table.`
- **T1** `// trace triée — 0,006 %, assez pour fausser une mesure d'échange). Avec`
- **T1** `out.push_str(&format!("  selon la couche : tirs de {:.0} à {:.0} par jeton ;                               part des 10 % les plus lourds de {:.1} à {:.1} %\n",`
- **T1** `/// (mesuré : densité de 51 104 %, tous les neurones « chauds »). PowerInfer`
- **T1** `3 tokens notés — perplexité cumulée 6677.810  (5.7 tok/s)`
- **T1** `=== perplexité 6677.8102 sur 3 tokens (0 événements, 0.5 s) ===`
- **T1** `5.7 tok/s effectifs (avant + tête)`
- **T1** `occupation des poids : 99.2 % de non-nuls (489995762 sur 493961216) — attention 99.1 % · experts 0.0 %`
- **T1** `part de l'attention dans le flux total : 9.6 %`
- **T1** `2459:/// le poste d'attention valait **7 283 ms par jeton** avec un seul fil alors que`
- **T1** `2951:    /// plus grosse matrice du modèle — 151 936 × 896 — donc le poste où le`
- **T1** `6297:                // les relisait `rep` fois — mesuré ×2,2 sur ce poste.`
- **T1** `// l'aveugle. Le poste non compté contient la tête de sortie (151 936 × 896`
- **T1** `# A2.6 — la bande des experts : 7,0 Go/s à 8 fils, saturation à 8, PPL 37,2013 invariante`
- **T1** `> **156,95 ms/jeton à 8 fils** (bande implicite **6,99 Go/s**), **165,40 à 16** (aucun gain),`
- **T1** `| 4 fils | 222,45 | 4,93 Go/s |`
- **T1** `| **8 fils** | **156,95** | **6,99 Go/s** |`
- **T1** `| 16 fils | 165,40 | 6,63 Go/s |`
- **T1** `| `DRAVE_EXPERTS_RAM=4096`, 8 fils | 314,36 | 3,49 Go/s |`
- **T1** `| `DRAVE_TAMPONS=1`, 8 fils | 231,32 | 4,74 Go/s |`
- **T1** `*Perplexité : 37,2013 partout. Première passe plus lente (lecture froide) — non citée.*`
- **T1** `1. **L'opérateur experts est borné par UN lecteur, ~7 Go/s** : ni la RAM (22,5 Go/s), ni le NVMe`
- **T1** `(3,5), ni les 31 Go/s des 16 lecteurs séquentiels. C'est la mesure de lecteur unique`
- **T1** `3. **Les chemins « optimisés » perdent** : cache RAM 314 ms, tampons 231 ms, contre 157 ms pour le`
- **T1** `4. **Conséquence pour `placement.rs`** : la bande à porter est **~7 Go/s pour les experts** (pas`
- **T1** `- **La machine est dédiée aujourd'hui** : la reconnaissance avait mesuré 194,8 ms à 8 fils sous`
- **T1** ``model.rs`, `materiel.rs`) qui porte le coût « experts » (un lecteur, ~7 Go/s, réutilisation),`
- **T1** `3 tokens notés — perplexité cumulée 6677.810  (19.0 tok/s)`
- **T1** `[trace] 192 listes · 171603 neurones actifs · 1 Mo`
- **T1** `=== perplexité 6677.8102 sur 3 tokens (0 événements, 0.2 s) ===`
- **T1** `/// **+2,28 %** sur les premières, **+0,03 %** sur les dernières. La frontière mesurée`
- **T1** `/// la tête (le 4 bits « qui tient » coûte +10 % de PPL) appliquée au KV.`
- **T1** `work/flux-a6.2/A_froid_128.log:     127 tokens notés — perplexité cumulée 22.732  (24.4 tok/s)`
- **T1** `work/flux-a6.2/A_froid_128.log:=== perplexité 22.7321 sur 127 tokens (0 événements, 5.2 s) ===`
- **T1** `work/flux-a6.2/C_froid_128_trace.log:     127 tokens notés — perplexité cumulée 22.732  (23.9 tok/s)`
- **T1** `work/flux-a6.2/C_froid_128_trace.log:[trace] 6144 listes · 5502020 neurones actifs · 17 Mo`
- **T1** `work/flux-a6.2/C_froid_128_trace.log:=== perplexité 22.7321 sur 127 tokens (0 événements, 5.3 s) ===`
- **T1** `=== perplexité 22.7321 sur 127 tokens (0 événements, 5.2 s) ===`
- **T1** `=== perplexité 22.7321 sur 127 tokens (0 événements, 4.3 s) ===`
- **T1** `[trace] 6144 listes · 5502020 neurones actifs · 17 Mo`
- **T1** `=== perplexité 22.7321 sur 127 tokens (0 événements, 5.3 s) ===`
- **T1** `=== perplexité 22.7321 sur 127 tokens (0 événements, 4.8 s) ===`
- **T1** `[trace] 128 listes · 113838 neurones actifs · 0 Mo`
- **T1** `=== perplexité 26.5973 sur 31 tokens (0 événements, 1.8 s) ===`
- **T1** `[trace] 0 listes · 0 neurones actifs · 0 Mo`
- **T1** `=== perplexité 22.7321 sur 127 tokens (0 événements, 5.4 s) ===`
- **T1** `/// il transforme les 24 rangées lues (24 × 256 = 6 144) en `hc` clés plus`
- **T1** `/// **une valeur partagée** (5 × 5120 = 25 600).`
- **T1** `blk.0.ffn_down_exps.weight       [768, 2048, 128] type=14   165.15 Mo total,  1.290 Mo/expert`
- **T1** `blk.0.ffn_gate_exps.weight       [2048, 768, 128] type=12   113.25 Mo total,  0.885 Mo/expert`
- **T1** `blk.0.ffn_up_exps.weight         [2048, 768, 128] type=12   113.25 Mo total,  0.885 Mo/expert`
- **T1** `un expert routé = 3.060 Mo (3059712 o)`
- **T1** `FFN partagé = 0.000 Mo par couche`
- **T1** `routé par jeton = 8 × 48 × 3059712 = 1.175 Go`
- **T1** `partagé par jeton = 48 × 0 = 0.000 Go`
- **T1** `total experts 17.553 Go · moyenne/expert 2.8570 Mo · par jeton 1.097 Go`
- **T1** `62:  **99,95 %** : à 8 bits, le vecteur d'activation est **dense** ; la trace ne montre pas la`
- **T1** `97:| **flux d'activations** | 16,59 Mo / 128 jetons ; 691 337 o par couche ; 99,94 % dense | `TraceFlux::nouveau` `model.rs:2542`, `ecrire` `:2584`, compteur `:2664`, résumé `main.rs:8756` ; deux join`
- **T1** `130:- **Un seul modèle, une seule quantification** (Q8_0) : la densité de 99,94 % est celle de`
- **T1** `# A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas`
- **T1** `> **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**`
- **T1** `- **La couche 0 seule écrit 343 322 o** = 2,07 % du total (1/48 attendu : 2,08 %) ;`
- **T1** `- **Le compteur du moteur recoupe le fichier** : `[trace] … 17 Mo` (décimal) et`

## 5. Erreurs rencontrées

2 sorties en erreur ou divergentes. Les premières :

- **T1** : drave-core/src/engine.rs:286:/// 20 cœurs 22,6. Les hyperthreads n'apportent rien et se partagent un L2 de drave-core/src/materiel.rs:15://! | RAM, 10 cœurs + leurs hyperthreads | 18,7 Go/s (+27 % sur
- **T1** : -rwxr-xr-x. 2 stephane stephane 3364688 28 nov 09:16 drave-core/target/release/drave  thread 'main' (223348) panicked at src/main.rs:795:35: ouverture du GGUF: Os { code: 2, kind: NotFound, message: "

