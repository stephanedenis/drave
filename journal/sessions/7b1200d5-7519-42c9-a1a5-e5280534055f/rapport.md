# Session 7b1200d5 — Dépôt /home/stephane/Data13TB/stephane

> **Journaux :** [le jour](../../2026-11-26/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `7b1200d5-7519-42c9-a1a5-e5280534055f` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-26 18:13 |
| Durée | 0.3 h |
| Tours | 1 |
| Messages | 50 |
| Appels d'outils | 63 |
| Fichiers touchés | 3 |
| Commandes | 56 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris DEUX nouveaux fichiers et tu ajoutes un erratum à un troisième, aucun commit. Réponds en français.  FICHIERS : `reports/rapport-dp4a-sm75.md` (la fiche), `reports/dp4a-sm75.json` (les mesures), et un ajout de ≤ 6 lignes en fin de `reports/rapport-gpu-lot.md` (section « Erratum (2026-11-26) »). Ne touche à rien d'autre : ni en-cours, n … [6169 caractères tronqués]

## 2. Déroulé, étape par étape

### Tour 1 — Dépôt /home/stephane/Data13TB/stephane/GitHub/Qtrinet. Tu écris DEUX nouveaux fichiers et tu ajoutes un erratum à un tro … [6449 caractères tronqués]

*63 appels d'outils.* Actions notables :

- bash — List repo root and reports directory
- read
- bash — Find files mentioning dp4a
- bash — Read prior session report
- bash — Grep dp4a in journal and CUDA source
- bash — Check git status and recent files
- bash — Read dp4a kernels in CUDA source
- bash — Check date and search dp4a logs
- bash — Search for measured dp4a figures
- bash — Read gpu-lot.json and CUDA versions
- bash — List recent JSON and sample fiche header
- bash — Reproduce 64-case ptxas dp4a matrix
- bash — Check engine PTX dp4a count and SASS
- bash — Check CLI flag and GPU bindings
- … et 48 autres

**Synthèse produite :**

⏵ Fiche, JSON et erratum livrés ; vérifications finales ci-dessous

Fichiers écrits **sans commit** : `reports/rapport-dp4a-sm75.md` (120 lignes), `reports/dp4a-sm75.json` (JSON valide, 18 clés), et l'erratum (6 lignes) en fin de `reports/rapport-gpu-lot.md`. Rien d'autre n'a été touché : ni `en-cours`, ni `roadmap`, ni `AGENTS.md`, ni `journal/`, ni `reports/INDEX.md`.

\## Les 10 premières lignes de la fiche

```markdown
\# dp4a sur sm_75 : la « mort » était une erreur de mesure, le gain est réel mais petit

> **Ligne de roadmap** : A5 (PTX, matériels) · A6.2 (le flux) · **Date** : 2026-11-26 ·
> **Verdict** : ✅ `dp4a` **fonctionne** sur sm_75 avec CUDA 13 / PTX 9.0, à condition d'écrire
> `dp4a.s32.s32` — le qualifier porte sur les **octets**, pas sur les types source ; ✅ **exact**
> (écart 0,0e0 contre l'int32, même ordre de somme) ; ⚠️ le gain n'est que **×1,14 à ×1,31** sur
> la tête complète et le dp4a est **plus lent** sur la tête réduite à 8 192 lignes (×0,97, ×0,78,
> ×0,81 à B=16, 32, 64) ; la « mort » du dp4a annoncée le 25/11 était une **erreur de mesure**
> (le code retour affiché était celui de `head`, et la syntaxe testée était invalide).
>
```

\## Le JSON complet (`reports/dp4a-sm75.json`)

```json
{
 "date": "2026-11-26",
 "ligne": "A5 / A6.2",
 "question": "Le dp4a existe-t-il sur sm_75 avec CUDA 13 / PTX 9.0, et que rapporte-t-il sur la tête Q8 du Qwen2.5-0.5B ?",
 "dispositif": {
  "ptxas": "13.0.88",
  "cuda": "13.0.88",
  "driver": "580.196.07",
  "gpu": "Quadro RTX 5000",
  "arch": "sm_75",
  "modele": "Qwen2.5-0.5B-Q8_0",
  "tete": [151936, 896],
  "limite_lignes": 8192,
  "blocs": 28,
  "bloc_taille": 32,
  "noyaux": ["tete_q8_lot_dp4a", "proj_q8_lot_dp4a"],
  "tuile_lignes": 32,
  "fils": 256,
  "reference": "tete_q8_lot (int32)",
  "banc": "--gpu-banc-lot-dp4a"
 },
 "matrice_ptxas": {
  "architectures": ["sm_75", "sm_80"],
  "versions_ptx": ["9.0", "8.5"],
  "declarations_registres": [".b32", ".s32"],
  "formes_refusees": ["dp4a.s8.s8", "dp4a.u8.u8", "dp4a.s8.u8", "dp4a.s32.s32.s32"],
  "formes_acceptees": ["dp4a.s32.s32", "dp4a.u32.u32", "dp4a.s32.u32", "dp4a.u32.s32"],
  "refusees": 32,
  "acceptees": 32,
  "rc_refus": 255,
  "rc_accepte": 0,
  "erreur": "Unexpected instruction types specified for 'dp4a'"
 },
 "jit": {
  "rc_module": 0,
  "rc_lancement": 0,
  "rc_synchronisation": 0,
  "variantes": 4,
  "resultats": [768, 33536, -31744, 512],
  "resultats_exacts": true,
  "rc_ancienne_syntaxe": 218,
  "erreur_ancienne_syntaxe": 
… [4952 caractères tronqués]

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-dp4a-sm75.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/dp4a-sm75.json` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-gpu-lot.md` | 0 | 2 |

### Commandes exécutées (échantillon)

- **T1** List repo root and reports directory
- **T1** Find files mentioning dp4a
- **T1** Read prior session report
- **T1** Grep dp4a in journal and CUDA source
- **T1** Check git status and recent files
- **T1** Read dp4a kernels in CUDA source
- **T1** Check date and search dp4a logs
- **T1** Search for measured dp4a figures
- **T1** Read gpu-lot.json and CUDA versions
- **T1** List recent JSON and sample fiche header
- **T1** Reproduce 64-case ptxas dp4a matrix
- **T1** Check engine PTX dp4a count and SASS
- **T1** Check CLI flag and GPU bindings
- **T1** Search parent digest for timing figures
- **T1** Search parent report for dp4a results
- **T1** Check target files do not exist
- **T1** Check relative link conventions and tools
- **T1** Inspect table gate and link checker
- **T1** Check temp artifacts and per-kernel dp4a count
- **T1** Inspect uncommitted benchmark harness changes
- **T1** Inspect parent temp artifacts from today
- **T1** Read leftover dp4a helper files
- **T1** Read parent matrix test results
- **T1** Read parent JIT and SASS test outputs
- **T1** Find benchmark output logs
- **T1** List all parent test artifacts
- **T1** Read clock log and gate outputs
- **T1** Search all temp logs for benchmark runs
- **T1** Read parent message with dp4a measurements
- **T1** Read parent digest around dp4a benchmark
- **T1** Check built binary and GPU idle state
- **T1** Run one dp4a bench pass on 8192-row head
- **T1** Run one dp4a bench pass on full head
- **T1** Run five full-head passes, B=64 lines
- **T1** Check JSON formatting conventions
- **T1** Validate JSON and count lines
- **T1** Run markdown table gate on new fiche
- **T1** Number lines of the fiche for trimming
- **T1** Trim fiche to 120 lines or fewer
- **T1** Inspect trimmed fiche sections
- … et 16 autres

## 4. Mesures et résultats marquants

- **T1** `| `base` (somme à `w·⌊i/w⌋`) | 0,867 | 10 949,37 | ×398 |`
- **T1** `| `max` (somme à l'adresse du plus fort) | 0,403 | 157,5589 | **×5,73** |`
- **T1** `| `sans-addition` (jette le reste) | 0,285 | 72,4847 | **×2,64** |`
- **T1** `Le contrôle négatif est décisif : **additionner au mauvais canal est pire que jeter** (×5,73 contre ×2,64), et `hasard` vaut `max` — la localité ne compte pas. Mécanisme mesuré : les lignes de poids a`
- **T1** `| `drop` — `q(o)` seul, même taille | 1 375 980 | 4 149 444 | 247 156 (×8 982) |`
- **T1** `| `bucket` — adresses voisines, moitié des événements | 688 128 | 2 085 888 | 12 166 (×442) |`
- **T1** `**÷2,00 en événements et en octets, PPL inchangée.** Le banc numpy reproduit le moteur à 0,05 % près (27,5087 contre 27,4964 ; 8 299 146 contre 8 295 241 o). Le gain tient quand le flux s'éclaircit : `
- **T1** `drave-core/gpu/drave_gpu.cu:698:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `drave-core/gpu/drave_gpu.cu:734:                int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md:708:698:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `journal/sessions/757b47b5-f578-4090-a0a9-84794bf7e342/digest.md:710:734:                int sd; asm("dp4a.s8.s8 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `int sd; asm("dp4a.s32.s32 %0, %1, %2, %3;" : "=r"(sd) : "r"(a), "r"(b4), "r"(s)); s = sd;`
- **T1** `./reports/archive/rapport-toutes-langues.md:5275:| es/it/pt | **de/en/fr** | 0,4652 | 0,301 | 1,316 | **22,9 %** |`
- **T1** `./reports/archive/rapport-toutes-langues.md:5276:| de/en/fr | de/en/fr *(in-sample pour nous)* | 0,5067 | 0,193 | 1,316 | 14,6 % |`
- **T1** `./reports/archive/rapport-toutes-langues.md:5353:| **2** | es/it/pt | **de/en/fr** *(transfert)* | 0,193 | **0,411** | 1,316 | **31,2 %** |`
- **T1** `./reports/archive/rapport-toutes-langues.md:5354:| **3** | de/en/fr | de/en/fr *(dans-panel)* | 0,193 | **2,783** | 1,316 | **211,5 %** |`
- **T1** `./reports/archive/rapport-toutes-langues.md:5823:| es/it/pt | de/en/fr (hors vivier) | 0,4652 | 0,301 | 1,316 | **22,9 %** |`
- **T1** `./reports/archive/rapport-campagne-benefices.md:1755:   | 560 | 114,2250 | 1 319 | +2,06 % |`
- **T1** `Quadro RTX 5000, 580.196.07, 300 MHz, 2100 MHz, 0 %`
- **T1** `120:- **T1** `seq 2098 11-25 13:04:09 tool/result                              === dp4a 8192 === ⏎ tête token_embd.weight : 8192 × 896 · lot dp4a (int8) ⏎ CUDA chargement du PTX : CUDA_ERROR_INVALID_P`
- **T1** `126:- **T1** `seq 2137 11-25 22:49:22 tool/result                            	dp4a.s8.s8 %r38, %r39, %r40, %r41; ⏎ s32.s32.s32 : ptxas t.ptx, line 7; error   : Unexpected instruction types specified f`
- **T1** `-rw-r--r--.   1 stephane stephane     135 26 nov 17:57 ko.err`
- **T1** `-rw-r--r--.   1 stephane stephane       0 26 nov 17:57 ko.out`
- **T1** `asm("dp4a.s32.s32.s32 %0, %1, %2, %0;" : "+r"(s) : "r"(a), "r"(b4));`
- **T1** `0, 300 MHz, 0 %, 20.12 W|1, 300 MHz, 0 %, 16.41 W|`
- **T1** `0, 300 MHz, 0 %, 20.07 W|1, 300 MHz, 0 %, 16.56 W|`
- **T1** `0, 600 MHz, 0 %, 20.37 W|1, 300 MHz, 0 %, 16.58 W|`
- **T1** `0, 600 MHz, 0 %, 20.09 W|1, 1620 MHz, 0 %, 46.06 W|`
- **T1** `0, 600 MHz, 0 %, 19.95 W|1, 1620 MHz, 1 %, 48.77 W|`
- **T1** `0, 600 MHz, 0 %, 19.69 W|1, 1620 MHz, 1 %, 55.79 W|`
- **T1** `0, 600 MHz, 0 %, 19.19 W|1, 1935 MHz, 53 %, 85.33 W|`
- **T1** `0, 600 MHz, 0 %, 19.28 W|1, 1935 MHz, 53 %, 110.42 W|`
- **T1** `0, 600 MHz, 0 %, 19.38 W|1, 1935 MHz, 58 %, 83.90 W|`
- **T1** `0, 600 MHz, 0 %, 19.18 W|1, 1935 MHz, 3 %, 58.36 W|`
- **T1** `0, 600 MHz, 0 %, 19.39 W|1, 1935 MHz, 0 %, 55.53 W|`
- **T1** `0, 600 MHz, 0 %, 19.18 W|1, 1935 MHz, 0 %, 61.77 W|`
- **T1** `0, 600 MHz, 0 %, 19.09 W|1, 1935 MHz, 0 %, 79.30 W|`
- **T1** `0, 600 MHz, 0 %, 19.41 W|1, 1935 MHz, 53 %, 114.10 W|`
- **T1** `0, 600 MHz, 0 %, 19.20 W|1, 1935 MHz, 53 %, 128.17 W|`
- **T1** `0, 300 MHz, 0 %, 19.74 W|1, 1935 MHz, 50 %, 58.01 W|`
- **T1** `0, 300 MHz, 0 %, 19.08 W|1, 1935 MHz, 3 %, 58.53 W|`
- **T1** `0, 720 MHz, 0 %, 23.57 W|1, 1935 MHz, 0 %, 55.00 W|`
- **T1** `0, 720 MHz, 0 %, 25.56 W|1, 1935 MHz, 1 %, 61.93 W|`
- **T1** `0, 720 MHz, 0 %, 25.55 W|1, 1935 MHz, 1 %, 88.09 W|`
- **T1** `0, 720 MHz, 0 %, 25.65 W|1, 1935 MHz, 57 %, 115.60 W|`
- **T1** `0, 720 MHz, 0 %, 25.61 W|1, 1935 MHz, 57 %, 116.62 W|`
- **T1** `0, 720 MHz, 0 %, 25.64 W|1, 1935 MHz, 3 %, 59.50 W|`
- **T1** `0, 720 MHz, 0 %, 25.70 W|1, 1935 MHz, 3 %, 56.15 W|`
- **T1** `0, 720 MHz, 0 %, 25.70 W|1, 1935 MHz, 3 %, 55.73 W|`
- **T1** `0, 720 MHz, 0 %, 25.69 W|1, 1935 MHz, 0 %, 56.26 W|`
- **T1** `0, 720 MHz, 0 %, 25.66 W|1, 1935 MHz, 0 %, 57.20 W|`
- **T1** `0, 720 MHz, 0 %, 25.66 W|1, 1935 MHz, 0 %, 55.97 W|`
- **T1** `0, 720 MHz, 0 %, 25.65 W|1, 1935 MHz, 0 %, 55.85 W|`
- **T1** `0, 720 MHz, 0 %, 25.61 W|1, 1935 MHz, 0 %, 55.82 W|`
- **T1** `0, 720 MHz, 0 %, 25.65 W|1, 1935 MHz, 0 %, 55.75 W|`
- **T1** `0, 720 MHz, 0 %, 25.68 W|1, 1935 MHz, 0 %, 55.87 W|`
- **T1** `0, 720 MHz, 0 %, 25.68 W|1, 1935 MHz, 0 %, 55.85 W|`
- **T1** `0, 300 MHz, 0 %, 25.67 W|1, 1935 MHz, 0 %, 55.92 W|`
- **T1** `0, 300 MHz, 0 %, 21.52 W|1, 1935 MHz, 0 %, 55.91 W|`
- **T1** `0, 300 MHz, 0 %, 19.06 W|1, 1935 MHz, 0 %, 55.87 W|`
- **T1** `0, 300 MHz, 0 %, 19.08 W|1, 1935 MHz, 0 %, 55.93 W|`
- **T1** `0, 300 MHz, 0 %, 19.06 W|1, 1935 MHz, 0 %, 56.20 W|`
- **T1** `0, 300 MHz, 0 %, 19.01 W|1, 1935 MHz, 0 %, 56.37 W|`
- **T1** `0, 300 MHz, 0 %, 18.99 W|1, 1620 MHz, 0 %, 54.64 W|`
- **T1** `garde-boucle · f0a900f6 · seuils : durée > 100000 s · rép. > 99,0 % · délai moyen > 2 000 ms`
- **T1** `2     1  24/11 21:46   2 min 00 s    9 887    82,3    0,4 %  ok`
- **T1** `2     2  24/11 21:48   4 min 04 s   10 129    41,5    0,3 %  ok`
- **T1** `3     1  24/11 22:10   1 min 14 s    5 925    79,8    0,5 %  ok`
- **T1** `4     1  24/11 22:16   1 min 47 s    8 420    78,3    0,3 %  ok`
- **T1** `5     2  25/11 08:09   4 min 53 s   13 944    47,5    0,3 %  ok`
- **T1** `6     1  25/11 08:28   4 min 38 s   23 850    85,9    0,5 %  ok`
- **T1** `6     8  25/11 08:42   1 min 40 s    8 389    83,6    0,6 %  ok`
- **T1** `8     6  25/11 10:13   2 min 09 s    5 062    39,3    0,6 %  ok`
- **T1** `10     2  25/11 11:43   1 min 45 s    5 471    52,1    0,4 %  ok`
- **T1** `10     3  25/11 11:45   3 min 13 s    9 308    48,3    0,6 %  ok`
- **T1** `10     4  25/11 11:48   1 min 56 s    5 350    46,2    0,6 %  ok`
- **T1** `10     5  25/11 11:50   1 min 48 s    6 563    60,5    0,5 %  ok`
- **T1** `10     7  25/11 11:54   1 min 58 s    7 611    64,3    0,9 %  ok`
- **T1** `10     9  25/11 11:57   1 min 33 s    8 123    86,9    1,5 %  ok`
- **T1** `10    10  25/11 11:58   1 min 23 s    7 995    96,6    1,7 %  ok`
- **T1** `10    15  25/11 12:04   2 min 18 s   16 222   117,5    6,6 %  ok`
- **T1** `11     5  25/11 13:05       8,79 h   18 189     0,6   89,0 %  ok`
- **T1** `12     1  25/11 21:54   2 min 39 s    3 750    23,6    6,1 %  ok`
- **T1** `12     3  25/11 21:58  50 min 53 s   10 494     3,4   71,5 %  ok`
- **T1** `12     4  25/11 22:49      18,30 h   25 245     0,4   97,4 %  ⚠ délai`
- **T1** `pire pas : tour 12 pas 4 — 18,30 h · 25 245 tokens · rép. 97,4 %`
- **T1** `garde-boucle · f0a900f6 · seuils : durée > 300 s · rép. > 30,0 % · délai moyen > 2 000 ms`
- **T1** `11     5  25/11 13:05       8,79 h   18 189     0,6   89,0 %  ⚠ durée+répétition`
- **T1** `12     3  25/11 21:58  50 min 53 s   10 494     3,4   71,5 %  ⚠ durée+répétition`
- **T1** `12     4  25/11 22:49      18,30 h   25 245     0,4   97,4 %  ⚠ durée+répétition+délai`
- **T1** `réutilisent pour B jetons, au lieu de relire 144,6 Mo par jeton.`
- **T1** `Mesuré sur la tête 151 936 × 896 du Qwen 0,5B (RTX 5000, sm_75) :`
- **T1** `- B=8 : série 15,6 ms → lot 5,6 ms (×2,77) ;`
- **T1** `- B=16 : 28,7 → 10,0 (×2,88) ;`
- **T1** `- B=32 : 55,5 → 23,8 (×2,33) ;`
- **T1** `- B=64 : 104,3 → 51,3 (×2,03), dont 6,5 ms de rapatriement (39 Mo).`
- **T1** `CPU (20 fils) : 11,0 ms par tête complète, 704 ms pour 64 jetons ; le lot`
- **T1** `GPU fait 51,3 ms (13,7× le CPU). Écart aux sorties série : 2–3·10⁻⁷, l'ordre`
- **T1** `Le gain reste 30× sous le plafond mémoire (144,6 Mo / 448 Go/s = 0,32 ms) :`
- **T1** `tenseurs. La suite : `__dp4a` (×4), `mma.sync` s8 (×10–30) — exact pour les`
- **T1** `activations binaires des modèles spike (SpikeGPT 50 277 × 768, Nord 128 256`
- **T1** `× 1 536/2 048) —, le lot du modèle complet et la tuile LIF des 10 pas.`
- **T1** `décile 0:   1818 tok  mean     11.3 ms  max     307 ms   11-25 13:05:40 → 11-25 13:06:00`
- **T1** `décile 1:   1818 tok  mean     37.3 ms  max     720 ms   11-25 13:06:00 → 11-25 13:07:08`
- **T1** `décile 2:   1818 tok  mean    201.6 ms  max    3172 ms   11-25 13:07:08 → 11-25 13:13:15`
- **T1** `décile 3:   1818 tok  mean    507.3 ms  max    7891 ms   11-25 13:13:15 → 11-25 13:28:37`
- **T1** `décile 4:   1818 tok  mean    949.1 ms  max   11510 ms   11-25 13:28:37 → 11-25 13:57:22`
- **T1** `décile 5:   1818 tok  mean   1455.3 ms  max   11490 ms   11-25 13:57:22 → 11-25 14:41:28`
- **T1** `décile 6:   1818 tok  mean   2334.8 ms  max   16395 ms   11-25 14:41:28 → 11-25 15:52:13`
- **T1** `décile 7:   1818 tok  mean   3238.6 ms  max   43422 ms   11-25 15:52:13 → 11-25 17:30:21`
- **T1** `décile 8:   1818 tok  mean   3566.6 ms  max   57238 ms   11-25 17:30:21 → 11-25 19:18:25`
- **T1** `décile 9:   1818 tok  mean   5080.8 ms  max   38015 ms   11-25 19:18:25 → 11-25 21:52:22`
- **T1** `reste  :      9 tok  mean   4186.3 ms  max   37676 ms`
- **T1** `décile 0:   1049 tok  mean     11.4 ms  max     289 ms   11-25 21:58:28 → 11-25 21:`
- **T1** `20 11-24 20:15    1    1277      0%     275    0.00h`
- **T1** `28 11-24 20:15    1     480      0%     121    0.00h`
- **T1** `36 11-24 20:15    1     152      0%      42    0.00h`
- **T1** `44 11-24 20:15    1     353      0%      92    0.00h`
- **T1** `52 11-24 20:15    1     635      0%     126    0.00h`
- **T1** `58 11-24 20:15    1     932      0%     220    0.00h`
- … (tronqué)

