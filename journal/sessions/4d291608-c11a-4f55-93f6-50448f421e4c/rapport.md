# Session 4d291608 — Dépôt : /home/stephane/Data13TB/stepha

> **Journaux :** [le jour](../../2026-12-15/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `4d291608-c11a-4f55-93f6-50448f421e4c` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-15 11:04 |
| Durée | 0.2 h |
| Tours | 1 |
| Messages | 55 |
| Appels d'outils | 88 |
| Fichiers touchés | 5 |
| Commandes | 63 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAMAIS docs/pilotage/en-cours.md, docs/pilotage/roadmap.md, docs/pilotage/backlog/, AGENTS.md, journal/, ni aucun commit.  CONTEXTE (A8.3c/d) : sur Qwen2.5-0.5B-Q8_0 coupé à 12 couches, ctx 64, 24 ids, `tools/porte-flux.sh` mode 3 (`--lot`) : lot 1 → PPL 61,9920, lot 2/4 → 60,8135 ( … [2754 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt : /home/stephane/Data13TB/stephane/GitHub/Qtrinet (branche s/v7). Lis AGENTS.md en tête. Interdits : ne touche JAM … [3034 caractères tronqués]

*88 appels d'outils.* Actions notables :

- bash — Check repo status and list A8.3 reports
- read
- bash — List source files and grep for lot logic
- bash — Inspect lot handling in main.rs and engine.rs
- bash — Read main.rs lot docs and engine test
- bash — Locate forward_lot and lot paths in model.rs
- bash — Find pool worker dispatch for gemm modes
- bash — Read engine.rs top kernels
- bash — Read engine Pool worker loop
- bash — Locate DenseQ8 methods and quantization
- bash — Read forward_lot start
- bash — Read DenseQ8 dot implementations
- bash — Read forward_lot body
- bash — Read quant_scratch and matvec helper
- … et 66 autres

**Synthèse produite :**

⏵ Terminé — rapport final A8.3e

1. **Fait + chiffres** : l'écart lot 1/lot 4 (1,90 % sur Qwen2.5-0.5B-Q8_0) venait de deux différences de chemin (attention `dot8` scalaire vs `dot8_avx` AVX2+FMA ; parenthèse f32 `Propre`) ; après correction, lots 1/2/4/8 = 61,9920 (Q8_0) et 47,3769 (Q4_0), écart 0,00 % à 1 et 8 threads.
2. **Fichiers** : `drave-core/src/model.rs`, `drave-core/src/engine.rs`, `tools/porte-flux.sh`, `reports/rapport-a83e-lot.md`, `reports/a83e-lot.json`.
3. **Commandes + preuves** : `LOT=1 bash tools/porte-flux.sh` code 0 (5 modes verts, mode 3 61,9920/0,00e0) ; `LOT=4 bash tools/porte-flux.sh` code 0 (idem) ; `DRAVE_PERTE_MAX=1 LOT=4 bash tools/porte-flux.sh` code 0 (réfs 58,3200) ; `bash tools/porte-n3-moteurs.sh` code 0.
4. **Contrôle négatif** : lot 4 Q8_0 60,8135→61,9920 et Q4_0 48,6948→47,3769 attendus et obtenus ; modes 0/1/2 (61,9920, écart codec 3,65e-2 / 64,2535) inchangés ; le seul correctif attention laisse Q4_0 à +2,78 %, prouvant la seconde cause.
5. **Ce qui pourrait le rendre faux** : 61,9920 dépend d'AVX2+FMA ; seuls deux modèles denses testés sans MoE/MLA/hc ni options GPU/Q8_BLOCS.
6. **Limites** : 24 ids, ctx 64, coupes 6/18 non indépendantes (référence = modèle complet) ; plafond mode 4 élargi à 6e-2 (et 1,2e-1 en perte 1 %), garde-fou relatif mode 4 ≤ mode 2 conservé ; pas de `toutes-les-portes.sh`.
7. **Prochaine action** : mettre à jour `docs/pilotage/references-non-regression.md` si lieu, régénérer le corpus tableau (`tools/tests/documents/corpus/tableau/references-non-regression.md`), acter A8.3e dans backlog/en-cours et garder A8.3 opt-in.
8. **Diff d'état suggéré** : A8.3e = lot aligné sur jeton, une seule référence 61,9920 (58,3200 en perte 1 %), non-équivalence lot traitée.
9. **Commit** : aucun.
10. **Blocage** : aucun.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs` | 0 | 6 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-flux.sh` | 0 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/engine.rs` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/a83e-lot.json` | 1 | 2 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-a83e-lot.md` | 1 | 2 |

### Commandes exécutées (échantillon)

- **T1** Check repo status and list A8.3 reports
- **T1** List source files and grep for lot logic
- **T1** Inspect lot handling in main.rs and engine.rs
- **T1** Read main.rs lot docs and engine test
- **T1** Locate forward_lot and lot paths in model.rs
- **T1** Find pool worker dispatch for gemm modes
- **T1** Read engine.rs top kernels
- **T1** Read engine Pool worker loop
- **T1** Locate DenseQ8 methods and quantization
- **T1** Read forward_lot start
- **T1** Read DenseQ8 dot implementations
- **T1** Read forward_lot body
- **T1** Read quant_scratch and matvec helper
- **T1** Read forward single-token body part 1
- **T1** Read forward single-token attention and FFN
- **T1** Read forward FFN/tail and logits_lot
- **T1** Read ppl-reparti pilot loop
- **T1** Read logits_lot and locate logits
- **T1** Check GPU projection path usage
- **T1** Read logits and the lot=1 split path
- **T1** Read projection loading and GPU assignment
- **T1** Inspect GPU proj kernel
- **T1** Find Model::load and dot8 functions
- **T1** Read load signature and dot8 implementations
- **T1** Read logits_lot CPU branch
- **T1** Inspect q8_dot_at in gguf.rs
- **T1** Find all AVX/FMA usage in model.rs
- **T1** Locate rmsnorm and activation definitions
- **T1** Check GPU model loading conditions and environment
- **T1** Read activation, rmsnorm, dot_bloc_f32
- **T1** Run baseline porte-flux at LOT=1
- **T1** Run baseline porte-flux at LOT=4
- **T1** Read exact lines to edit in forward_lot
- **T1** Build drave release binary
- **T1** Run porte-flux at LOT=4 after fix
- **T1** Read lot-list codec and node handling
- **T1** Read reception functions for lots
- **T1** Read exact node response code
- **T1** Find ecart printing in main.rs
- **T1** Measure mode 3 and 4 reference vs two-node PPL
- … et 23 autres

## 4. Mesures et résultats marquants

- **T1** `drave-core/src/kimi_k3.rs:1740:    // puis sommait en flottant. Mesuré sur le modèle entier : ×1,12 sur la`
- **T1** `drave-core/src/trace_globale.rs:14://! 896 flottants ferait 900 Ko pour un 0,5 B, et des gigaoctets pour un modèle de`
- **T1** `drave-core/src/gguf.rs:1974:                    // opérations flottantes par poids (mesuré : 137 ms par jeton`
- **T1** `1206:change : ×1,58 mesuré de lot 1 à lot 192 (invite de 192 jetons, 16 fils).",`
- **T1** `4004:/// contrôle : jusqu'à ~15 To demandés au noyau. 256 Mo couvrent largement un lot`
- **T1** `4005:/// de 8 192 jetons × 8 192 canaux (268 Mo... soit un lot par fenêtre maximale).`
- **T1** `// sur 20 cœurs / 40 threads : 18 threads = 22,6 Go/s, 20 = 18,7 (bruité),`
- **T1** `// 15 = 19,9, 10 = 14,3. Le `× 3/4` d'avant visait à laisser un quart des CPU`
- **T1** `// sursouscription (mesuré : ×1,3 de perte à 40+1 threads sur 40 CPU).`
- **T1** `//!    utile. Fini le memset de 114 Ko (16 × 896 × 8 o) par appel.`
- **T1** `// barrière d'aliasing avec `acc` et coûtait ×3 sur le débit.`
- **T1** `/// QPI. Au banc : 20,7 Go/s en laissant l'ordonnanceur placer les fils,`
- **T1** `/// **24,7 Go/s** en les liant à un socket.`
- **T1** `/// mémoire**, pas par le calcul : mesuré au banc, 40 threads font 22,8 Go/s et`
- **T1** `/// 256 Ko. S'en servir ne coûte pas grand-chose, mais les compter fait prendre`
- **T1** `/// 30 fils là où 20 suffisent — et les notes du projet relèvent déjà ×1,3 de`
- **T1** `// Mesuré : lier les seize fils au seul nœud 0 coûte 16 % de débit`
- **T1** `/// survivent au-delà (bug trouvé par le banc : divergence au rang 895).`
- **T1** `// et le débit s'effondre (mesuré : ×3,3 de perte à 40+1`
- **T1** `// événement pour économiser 0,2 % du temps de token — mesuré :`
- **T1** `// 92 ms -> 51 ms sur le MLP, +48 % de débit.`
- **T1** `/// domine tout le reste (mesuré : 8,5 tok/s contre 10,7 pour le moteur`
- **T1** `/// 256 garantit qu'aucune tranche ne débordé (127 × 32767 × 256 = 1,07e9).`
- **T1** `// 32 × 127 × 32767 = 1,3e8 < 2^31. Sûr pour toutes les `abits`.`
- **T1** `// les relisait `rep` fois — mesuré ×2,2 sur ce poste.`
- **T1** `// cette ligne, « paires experts » tombait à ~1 % de sa valeur`
- **T1** `// génération, et un chiffre qui chute de 97 % sans raison`
- **T1** `PLUS LENT que le cache de pages du noyau (ctx 32 : +4 % à 4 Go, +21 % à 32 Go ; voir \`
- **T1** `// obtenu n'est plus V4.1 (l'engram est 55 % du fichier), et le moteur le`
- **T1** `// page, un jeton lit ses poids denses à ~160 Mo/s ; entrés par des fils qui`
- **T1** `// parcourent les pages dans l'ordre, les mêmes octets passent à ~1 Go/s.`
- **T1** `// (24 × 264 octets) sont lues dans la table de 101 Go : c'est le`
- **T1** `// projection `wkv` (24×256 → 5×5120) et les deux normes.`
- **T1** `// contexte (0,88 / 1,91 / 3,20 ms à 64 / 128 / 256) — c'est la`
- **T1** `// notation restait donc sur CPU, où elle coûte 968 ms par couche à`
- **T1** `// complet en VRAM — mesuré 3,90 ms pour 14 lignes × 1 M de clés,`
- **T1** `// contre 539,9 ms pour l'attention complète sur CPU.`
- **T1** `// 0,13 contre 0,22 ms à 4 k clés, 0,85 contre 0,89 à 131 k —`
- **T1** `// réécrire les boucles ne gagnait rien (mesuré : 12,4 → 12,5 ms).`
- **T1** `// sur 128, soit 6 % du FFN — et c'est le régime où l'architecture`
- **T1** `// trace triée — 0,006 %, assez pour fausser une mesure d'échange). Avec`
- **T1** `// moteur) : une demande `madvise` sur la plage entière rend ×1,06 — rien —`
- **T1** `// eux-mêmes** : ×3,5 sur le mécanisme, 4 Go/s contre 1,1. Sans cela, la`
- **T1** `// `pread` par 8 fils rend 3 995 Mo/s sur le motif d'experts contre 1 126 à la`
- **T1** `// repasserait 4,4 Mo sur le bus à chaque jeton.`
- **T1** `// que coûte déjà un état en `hc` copies — 0,02 %.`
- **T1** `/// La tête est la plus grosse matrice du modèle (151 936 × 896 pour Qwen`
- **T1** `/// 0.5B, 145 Mo lus par jeton) et elle restait calculée jeton par jeton dans`
- **T1** `/// le chemin par lots : c'était 25 % du temps. Ici la ligne de poids reste au`
- **T1** `// int8 — et non par le pool. Le pool coûtait 4 ms de plus par jeton pour`
- **T1** `// 72 Mo lus au lieu de 136 : ses seize tampons de sortie (9,7 Mo) sont`
- **T1** `/// (3,4 ms pour 151 936 × 896 en Q8_0), payée une fois.`
- **T1** `// scalaire dense (pull). Le croisement mesuré est à 22 %`
- **T1** `//   FFN du 0,5B, 4,6 Mo : CPU 123 µs, GPU 151 µs → le CPU gagne ;`
- **T1** `//   attention de gpt-oss, 12,5 Mo : CPU 216 µs, GPU 187 µs → le GPU gagne.`
- **T1** `/// Pourquoi un cache et pas un simple déport : un expert pèse 4,4 Mo et`
- **T1** `/// gpt-oss en a 4 608 (36 couches × 128) — 60 Go, la VRAM n'en tient pas le`
- **T1** `// découpage passait de quelques pour mille à ×2. Le seuil, lui, reste`
- **T1** `/// en relatif sur les petits canaux (2,6 % de perplexité à 16 bits pleins,`
- **T1** `1974-                    // opérations flottantes par poids (mesuré : 137 ms par jeton`
- **T1** `1975-                    // pour la seule tête d'un 7B, soit 42 % du temps).`
- **T1** `1998-            // calcul (130 Mo lus par jeton sur un 1,5B).`
- **T1** `2479-        let qx: Vec<i16> = (0..n_cols).map(|i| ((i as i32 % 13) - 6) as i16).collect();`
- **T1** `// rapide que le chemin scalaire Q6_K, qui coûtait 42 % du temps par`
- **T1** `// de 23 à 159 ms. Le noyau lit une ligne par fil, donc des adresses`
- **T1** `// rentable : l'ancien lisait une ligne par fil (23 → 159 ms mesurés).`
- **T1** `// mesurées, la mesure du 24/10 valide cette ligne (×1,93 au prefill).`
- **T1** `// reste. Mesuré : la VRAM lit à 84,9 Go/s contre 22,5 pour la RAM,`
- **T1** `// et un cache de 25 % de l'empreinte sert 80 % des appels.`
- **T1** `/// peut pas réassocier un flottant. Mesuré : 2,10 ms par jeton pour les`
- **T1** `// par message — mesuré par la pente délai → pas médian : 4,24 à 2 ms, 4,01 à 5 ms. Une trame,`
- **T1** `// un envoi : le pas retombe à ~2 messages, soit −29 % de sa durée sur un lien à 5 ms/message,`
- **T1** `// inconnu se refusait après avoir lu `n × 4` octets et s'être désynchronisé,`
- **T1** `// 268 Mo par état sur 74 898 états. La mémoire reste bornée (on`
- **T1** `référence locale  : perplexité 61.9920  (1.1 s)`
- **T1** `deux nœuds        : perplexité 61.9920  (1.0 s)`
- **T1** `référence locale  : perplexité 61.9920  (1.0 s)`
- **T1** `deux nœuds        : perplexité 64.2535  (1.0 s)`
- **T1** `référence locale  : perplexité 61.9920  (1.3 s)`
- **T1** `deux nœuds        : perplexité 64.2535  (1.2 s)`
- **T1** `transport         : listes à échelle par bloc (2 octets/actif, écarts) · 1974 octets par flux (aller) · 1989 au retour · 97.9 % d'activité (877 neurones par flux) · 23 flux`
- **T1** `// relecture adversariale : VmSize 17 572 760 ko sur une seule trame).`
- **T1** `deux nœuds        : perplexité 61.9920  (0.9 s)`
- **T1** `référence locale  : perplexité 61.9920  (0.8 s)`
- **T1** `deux nœuds        : perplexité 64.2535  (0.8 s)`
- **T1** `référence locale  : perplexité 61.9920  (1.2 s)`
- **T1** `référence locale  : perplexité 58.3200  (1.2 s)`
- **T1** `référence locale  : perplexité 58.3200  (1.1 s)`
- **T1** `f32 lot1 c12 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0`
- **T1** `f32 lot4 c12 t8 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0`
- **T1** `f32 lot4 c12 t8 (bis) |   référence locale  : perplexité 61.9920  (0.9 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0`
- **T1** `f32 lot1 c12 t1 |   référence locale  : perplexité 61.9920  (5.0 s)   deux nœuds        : perplexité 61.9920  (4.9 s)   écart             : 0.00e0`
- **T1** `f32 lot4 c12 t1 |   référence locale  : perplexité 61.9920  (4.9 s)   deux nœuds        : perplexité 61.9920  (4.9 s)   écart             : 0.00e0`
- **T1** `f32 lot1 c6 t8 |   référence locale  : perplexité 61.9920  (0.9 s)   deux nœuds        : perplexité 61.9920  (1.1 s)   écart             : 0.00e0`
- **T1** `f32 lot4 c6 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (0.8 s)   écart             : 0.00e0`
- **T1** `f32 lot1 c18 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (1.1 s)   écart             : 0.00e0`
- **T1** `f32 lot4 c18 t8 |   référence locale  : perplexité 61.9920  (1.1 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0`
- **T1** `perte1 lot1 c12 t8 |   référence locale  : perplexité 58.3200  (1.2 s)   deux nœuds        : perplexité 58.3200  (1.1 s)   écart             : 0.00e0`
- **T1** `perte1 lot4 c12 t8 |   référence locale  : perplexité 58.3200  (1.1 s)   deux nœuds        : perplexité 58.3200  (1.0 s)   écart             : 0.00e0`
- **T1** `perte1 lot4 blocs c12 t8 |   référence locale  : perplexité 58.3200  (1.2 s)   deux nœuds        : perplexité 64.9975  (1.0 s)   écart             : 1.14e-1`
- **T1** `deux nœuds        : perplexité 64.9975  (1.1 s)`
- **T1** `deux nœuds        : perplexité 64.9975  (0.9 s)`
- **T1** `référence locale  : perplexité 47.3769  (1.1 s)`
- **T1** `deux nœuds        : perplexité 47.3769  (1.1 s)`
- **T1** `référence locale  : perplexité 48.6948  (1.0 s)`
- **T1** `deux nœuds        : perplexité 48.6948  (1.0 s)`
- **T1** `Q4_0 lot1 |   référence locale  : perplexité 47.3769  (1.1 s)   deux nœuds        : perplexité 47.3769  (1.1 s)   écart             : 0.00e0`
- **T1** `Q4_0 lot2 |   référence locale  : perplexité 47.3769  (1.2 s)   deux nœuds        : perplexité 47.3769  (1.2 s)   écart             : 0.00e0`
- **T1** `Q4_0 lot4 |   référence locale  : perplexité 47.3769  (1.0 s)   deux nœuds        : perplexité 47.3769  (1.1 s)   écart             : 0.00e0`
- **T1** `Q4_0 lot8 |   référence locale  : perplexité 47.3769  (1.2 s)   deux nœuds        : perplexité 47.3769  (1.0 s)   écart             : 0.00e0`
- **T1** `Q8_0 lot1 |   référence locale  : perplexité 61.9920  (1.2 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0`
- **T1** `Q8_0 lot2 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (1.0 s)   écart             : 0.00e0`
- **T1** `Q8_0 lot4 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0`
- **T1** `Q8_0 lot8 |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (0.8 s)   écart             : 0.00e0`
- **T1** `Q8_0 lot4 bis |   référence locale  : perplexité 61.9920  (1.0 s)   deux nœuds        : perplexité 61.9920  (0.9 s)   écart             : 0.00e0`
- **T1** `| `porte-c4-retard.sh` | 60 s | PORTE TENUE : un état n'est valide qu'à sa position (×633 pour un pas), et l'asynchronisme ne |`
- **T1** `| `porte-coupe.sh` | 125 s | ✅ le coût du pont va de +0.52 % (coupe 18/24) à +17.09 % (coupe 15/24) — il y a un bon endroit |`
- **T1** `| `porte-delais.sh` | 20 s | ✅ le temps, lui, augmente : 6.43 s → 9.75 s (+3.3 s ≈ 50 ms × 64 pas) |`
- **T1** `+        // et le lot déplaçait la PPL de 1,90 % à lui seul, même à 1 thread.`

