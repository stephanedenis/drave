# Les plus gros modèles spike publics — le Nord 1,088B tourne (PPL 458), le 618M fait 266, le 140M 415 ; le SpikeGPT 216M reste le meilleur (201) et le 7B n'a pas de poids

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-25 ·
> **Verdict** : ✅ **le plus gros modèle spike public tourne** — Nord v5.0, **1,0886 Md** de
> paramètres, checkpoint HF Apache-2.0, **2,3 s pour 64 jetons** sur CPU, **sparsité de sortie
> 0,929** mais **zones à 23,6 %** et **62 793 spikes par jeton** (frame **33,3 Ko**) ; ❌ **le plus
> gros n'est pas le meilleur** : PPL **457,9** sur 64 jetons, contre **265,7** pour le 618M et
> **201,1** pour le SpikeGPT 216M (1 023 jetons) ; le **SpikeLLM 7–70B** n'a **pas de poids
> public** (le dépôt GitHub est un stub, le papier seulement).
>
> **Dispositif** : checkpoints HF `zerdovzad/Nord-AI` (v5 1,088B : 13,07 Go ; v4.2 618M :
> 7,43 Go ; v4 140M : 1,68 Go), code des auteurs, tokenizer LLaMA-3 public
> (`NousResearch/Meta-Llama-3-8B`), **CPU seulement** (torch 2.15 CPU, 8 threads), 64 jetons de
> `data/wikitext2_test.txt`, `weights_only=True`, PPL sur les 63 transitions ; comparaison avec
> le SpikeGPT-216M déjà mesuré (`rapport-spikegpt-216m.md`).
> **Données** : [`nord-v5-1b.json`](nord-v5-1b.json), [`nord-v42-618m.json`](nord-v42-618m.json),
> [`nord-v4-140m.json`](nord-v4-140m.json), [`spikegpt-216m.json`](spikegpt-216m.json).
> **Outils** : [`tools/nord_v5_1b.py`](../tools/nord_v5_1b.py),
> [`tools/nord_v42_618m.py`](../tools/nord_v42_618m.py),
> [`tools/nord_v4_140m.py`](../tools/nord_v4_140m.py).

## Ce qui existe vraiment

| modèle | taille | poids publics | exécuté ici |
|---|---:|---|---|
| **Nord v5.0** (Genesis) | **1,0886 Md** | ✅ HF `zerdovzad/Nord-AI`, Apache-2.0 | ✅ |
| **Nord v4.2** | **618,8 M** | ✅ HF (`nord_v4_700m.pt`, 7,43 Go) | ✅ |
| **Nord v4** (le fichier « latest ») | **139,9 M** | ✅ HF (`nord_v4_latest.pt`, 1,68 Go) | ✅ |
| **SpikeGPT** | 216 M / 45 M | ✅ HF, Apache-2.0 | ✅ (fiche précédente) |
| **SpikeLLM** (ICLR 2025) | 7–70 Md | ❌ dépôt GitHub stub, pas de checkpoint | ❌ |
| **SpikeLM** (ICML 2024) | BERT-base | ❌ code seulement, pas de poids | ❌ |
| **Spikformer V2** (vision) | ~173 M | ⚠️ Google Drive (non exécuté) | ❌ |
| **URCHIN** (BabyLM 2026) | 4,23 M | ? (papier) | ❌ |
| **BrainChip Akida** | 0,2–23,6 M | ✅ .h5, 8/4/4, énergie mesurée | ❌ (converti) |

**Le plus gros « orienté spikes » annoncé** (SpikeLLM 7–70B) n'est **pas téléchargeable** : le
dépôt ne contient qu'un README d'une ligne. Le plus gros **exécutable** est le Nord 1,088B.
Attention à l'étiquette « v4 » : le fichier `nord_v4_latest.pt` est un **140M**, pas le 618M
(qui est `nord_v4_700mm/nord_v4_700m.pt`).

## Ce qui est mesuré

| modèle | params | PPL (jetons) | zones actives | sortie | spikes/jeton | frame/jeton | forward |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Nord v5 1,088B** | 1 088,6 M | **457,9** (64) | **23,6 %** | 7,1 % | **62 793** | **33 280 o** | 2,3 s / 64 |
| **Nord v4.2 618M** | 618,8 M | **265,7** (64) | **11,3 %** | 20,0 % | **19 062** | **21 120 o** | 1,2 s / 64 |
| **Nord v4 140M** | 139,9 M | **415,1** (64) | **13,4 %** | 10,0 % | **4 661** | **4 340 o** | 0,4 s / 64 |
| **SpikeGPT 216M** | 216 M | **201,1** (1 023) | **10,3 %** | — | **2 841** | **3 456 o** | 34 ms/jeton |
| Qwen2.5-0.5B 8 bits | 500 M | **26,86** (64) | 8 bits | — | 666 | 129 613 o (trace) | — |

Le **1,088B** est le plus gros, mais **le moins bon** des Nord (457,9) ; le **618M** est le
meilleur de la famille (265,7) ; le **216M SpikeGPT** reste le meilleur **langage spike public**
mesuré (201,1, sur 1 023 jetons — la comparaison de PPL n'est pas contrôlée : tailles, données,
domaines et longueurs diffèrent). Le Nord v5 est **sous-entraîné** (27 000 pas, perte 4,4) et
son README est un texte de promotion ; le 618M (perte 3,65) est plus mûr.

## La sparsité qui compte est celle du frame, pas celle du README

Le « 93 % de sparsité » du Nord v5 est le taux de la **sortie** (le readout : 7,1 % actif). Les
**zones intermédiaires** sont à **23,6 %**, et c'est elles qui font le **trafic** : 13 canaux
(entrée + 4 sensory + 4 association + 4 executive) × 10 pas × 2 048 canaux = **33,3 Ko** de
bitmap par jeton, **62 793 spikes**. Le 618M : 11 canaux × 10 × 1 536 = 21,1 Ko, 19 062 spikes ;
le 140M : 7 × 10 × 496 = 4,3 Ko, 4 661 spikes ; le SpikeGPT 216M : 3,5 Ko, 2 841 spikes.

Autrement dit, **le plus gros modèle a 22× plus de spikes par jeton que le 216M** (62 793
contre 2 841) et **9,6× plus de frame** (33,3 Ko contre 3,5 Ko), pour un modèle 5× plus gros et
une qualité **inférieure** sur l'échantillon. La « sparsité » d'un SNN se lit **par zone et par
pas**, jamais au seul taux de sortie.

## Ce que ça vaut face au 8 bits et au 216M

- Face au **216M SpikeGPT** : le Nord 1,088B a 5× plus de paramètres, 22× plus de spikes, 9,6×
  plus de frame, et une PPL 2,3× plus mauvaise sur 64 jetons (457,9 contre 201,1 sur 1 023 —
  non contrôlé). **Le 216M reste le meilleur compromis qualité/frame.**
- Face au **Qwen 0,5B 8 bits** : la PPL du 216M (201) reste 7,5× celle du 0,5B (26,86) ; les
  62 793 spikes du Nord v5 sont **94×** les 666 impulsions 8 bits par jeton ; le frame 33,3 Ko
  est 3,9× plus petit que la trace DRVF (129,6 Ko) mais 9,6× plus gros que le 216M.
- **L'énergie** : les 62 793 spikes × le fan-out, la projection naïve, et le « 10–100× » du
  README ne sont pas reproduits ; le MoE et le résidu restent denses ; la mesure matérielle
  manque.

## Ce qui pourrait le rendre faux

- **PPL sur 64 jetons** pour les Nord (63 transitions), hors domaine (FineWeb-Edu → wikitext2),
  tokenizer LLaMA-3 ; le 216M est sur 1 023 jetons : les PPL ne sont pas comparables entre elles.
- **Checkpoints d'entraînement** (13 Go, 7,4 Go, 1,7 Go) chargés en `weights_only=True` ; le
  `config` vient du checkpoint ; les buffers `_v_mem_state` sont filtrés ; `strict=False`.
- **Un seul échantillon, un seul prompt** : pas de génération évaluée ici ; le README du Nord
  revendique des exemples que nous ne reproduisons pas.
- **CPU** : les temps (2,3 s / 64 jetons pour le 1,088B, 1,2 s pour le 618M) sont ceux de cette
  machine ; aucune énergie mesurée.
- **Le 7B n'existe pas publiquement** : le « plus gros » annoncé n'est pas testable ; le
  Spikformer V2 (vision, ~173M) n'a pas été exécuté (Google Drive, ImageNet).
- **Le Nord est un projet solo** (README promotionnel, perte 4,4, 27 k pas) : les chiffres sont
  ceux du checkpoint, pas d'un modèle publié/évalué.

## Ce que ça change

- **A6.2** : le plus gros frame spike public mesuré est **33,3 Ko/jeton** (Nord 1,088B), le
  meilleur compromis est le **216M SpikeGPT (3,5 Ko, PPL 201)** ; la sparsité utile est celle des
  zones (23,6 % / 11,3 % / 13,4 %), pas le taux de sortie.
- **A5.4** : les 62 793 spikes/jeton du 1,088B sont 94× le 8 bits (666) ; le « 10–100× » du
  README n'est pas une mesure ; le matériel doit être évalué sur le **frame**, pas sur la
  sparsité de sortie.
- **La veille** : le plus gros **téléchargeable** est le Nord 1,088B (Apache-2.0) ; le plus gros
  **crédible** est le SpikeGPT 216M ; le 7–70B (SpikeLLM) est un papier sans poids ; le
  Spikformer V2 (vision) est sur Drive.

## Pour refaire

```bash
# Nord v5 1,088B (13,07 Go), v4.2 618M (7,43 Go), v4 140M (1,68 Go)
for f in NORD-V5/nord_v5_latest.pt nord_v4_700mm/nord_v4_700m.pt nord_v4_model/nord_v4_latest.pt; do
  curl -L -o work/nord/$(basename $f) https://huggingface.co/zerdovzad/Nord-AI/resolve/main/$f
done
# tokenizer LLaMA-3 public (NousResearch/Meta-Llama-3-8B) dans work/nord/tokenizer
work/spikegpt/venv/bin/python tools/nord_v5_1b.py
work/spikegpt/venv/bin/python tools/nord_v42_618m.py
work/spikegpt/venv/bin/python tools/nord_v4_140m.py
```

## Fichiers

- `tools/nord_v5_1b.py`, `tools/nord_v42_618m.py`, `tools/nord_v4_140m.py` — les trois bancs.
- `reports/nord-v5-1b.json`, `nord-v42-618m.json`, `nord-v4-140m.json` — les mesures.
- `reports/rapport-spikegpt-216m.md` — le 216M, le meilleur compromis mesuré.
- `reports/rapport-impulsions-activation.md` — la conversion analogique (8 bits, réfractaire).
