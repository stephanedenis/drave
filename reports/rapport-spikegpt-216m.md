# SpikeGPT-216M au banc — 10,3 % de spikes, 2 841 impulsions et 3,5 Ko par jeton, PPL 201 sur wikitext2 : le préentraîné spike tourne, le réfractaire est dans le modèle

> **Ligne de roadmap** : A6.2 (le flux) · A5.4 (le matériel) · **Date** : 2026-11-25 ·
> **Verdict** : ✅ **le premier modèle de langage préentraîné en spikes tourne** sur CPU (34 ms/jeton,
> 216M, checkpoint public Apache-2.0) et ses 36 LIF sont instrumentables : **10,3 % de spikes**
> en moyenne, **2 841 impulsions par jeton**, **3 456 o** de frame (bitmap 36 × 768 bits). ✅ **le
> réfractaire est dans le modèle** (`v_reset=0`, une impulsion par canal et par pas) — c'est le
> régime « une impulsion par cycle » que la conversion analogique ne supportait pas. ❌ **la
> qualité est loin** : PPL **201,1** sur 1 023 jetons de wikitext2, contre 27,5 pour le 0,5B
> analogique — comparaison non contrôlée (taille, données, domaine), mais l'écart est réel.
>
> **Dispositif** : `ridger/SpikeGPT-OpenWebText-216M` (L18-D768, ctx 1 024, OpenWebText, 5B
> jetons, Apache-2.0), code `ridgerchu/SpikeGPT`, tokenizer NeoX 20B, **CPU seulement**
> (torch 2.15 CPU, 4 threads), 1 024 jetons de `data/wikitext2_test.txt`, hooks sur les 36
> `LIFNode` (`tau=2`, `v_threshold=1`, `v_reset=0`).
> **Données** : [`spikegpt-216m.json`](spikegpt-216m.json).
> **Outil** : [`tools/spikegpt_216m.py`](../tools/spikegpt_216m.py).

## Ce qui est mesuré

| grandeur | valeur |
|---|---:|
| PPL (1 023 jetons, wikitext2) | **201,1** |
| temps de forward (CPU) | **34 ms/jeton** |
| taux de spikes global | **10,27 %** (2 841 / 27 648 canaux) |
| taux attention / FFN | **7,6 %** (3,7–19,2) / **13,0 %** (1,9–46,3) |
| spikes par jeton | **2 841** |
| frame bitmap (36 × 768 bits) | **3 456 o** |
| frame par indices actifs (10 bits) | **3 551 o** |
| ops « spikes × fan-out 768 » / MAC denses 216 M | **×99** (projection) |

Le taux **FFN est presque le double de l'attention** (13,0 % contre 7,6 %), et il varie d'un
facteur **24** entre la couche la plus creuse (1,9 %) et la plus active (46,3 %) : la sparsité
n'est pas uniforme, elle se lit couche par couche — c'est exactement ce que le bus doit exposer.
Le LIF tire **au plus une fois par canal et par pas** (`v_reset=0`) : le modèle est entraîné
avec le réfractaire, il n'a pas besoin qu'on le lui ajoute.

## Ce que ça vaut face aux mesures précédentes

| | SpikeGPT-216M | Qwen2.5-0.5B (8 bits) |
|---|---:|---:|
| PPL | **201,1** (1 023 j.) | **26,86** (64 j.) |
| impulsions / jeton | **2 841** | **666** (13,87 × 48) |
| frame / jeton | **3,5 Ko** | **129,6 Ko** (trace DRVF) |
| réfractaire | **dans le modèle** (LIF) | à ajouter → ×87,7 à N=64 |

Le **frame de spikes est 37× plus petit que la trace d'activations du 0,5B** (3,5 Ko contre
129,6 Ko par jeton) — mais les modèles, les largeurs et les architectures diffèrent : c'est un
ordre de grandeur, pas une comparaison contrôlée. Le SpikeGPT émet **4,3× plus d'impulsions**
que la LUT 8 bits (2 841 contre 666), pour un modèle **2,3× plus petit** : l'activité par
paramètre est ~10× plus élevée.

**La qualité est le prix.** 201,1 contre 26,86 : le 216M entraîné 5B jetons sur OpenWebText
n'est pas le 0,5B analogique ; le wikitext2 est hors domaine ; les 1 023 jetons ne sont pas un
banc. Mais l'ordre de grandeur est là : **les modèles de langage spike préentraînés sont
encore petits et en retrait**, et leur intérêt est l'énergie/l'événementiel, pas la PPL à
taille égale.

## La projection d'opérations, et ce qu'elle ne dit pas

`2 841 spikes × 768 fan-out = 2,18 M` contre `216 M` MAC denses → **×99**. C'est une
**projection naïve** : elle suppose que chaque spike remplace un MAC dense, alors que le
résidu `x + spike` et la tête restent denses, et que le matériel doit être mappé
événementiellement. Le papier revendique **×20 sur matériel neuromorphique** ; notre ×99 est
plus optimiste, pas plus vrai. L'énergie réelle n'est pas mesurée ici.

## Ce que ça change

- **A6.2** : le bus peut porter les **listes de spikes** du SpikeGPT (36 × 768 bits par jeton,
  3,5 Ko, 10,3 % actifs) ; le pas RNN est l'horloge de conversion, le LIF est le réfractaire,
  et l'adressage relatif peut se faire par couche/canal. C'est le premier modèle **fait pour**
  le régime « une impulsion par cycle » — l'inverse de la conversion analogique mesurée.
- **A5.4** : la projection ×99 (ou ×20 du papier) donne l'ordre de grandeur de l'intérêt
  matériel ; elle ne remplace pas un mapping Loihi/Akida, qui reste à faire.
- **La veille** : le 216M est le plus gros checkpoint langage public trouvé ; SpikeLM
  (BERT-base) publie le code, SpikeLLM (7–70B) est un papier. La prochaine marche est le
  **45M** et le modèle **fine-tuné wikitext-103**, puis le passage des listes de spikes dans
  le bus.

## Ce qui pourrait le rendre faux

- **PPL non contrôlée** : 201,1 sur 1 023 jetons hors domaine (OpenWebText → wikitext2), 216M
  et 5B jetons, contre 26,86 sur 64 jetons in-domain pour le 0,5B ; le chiffre n'est pas un
  banc de qualité, seulement un ordre de grandeur.
- **Un seul checkpoint, une seule fenêtre** : le 45M, le fine-tuné wikitext-103 et d'autres
  prompts ne sont pas mesurés.
- **CPU, torch 2.15** : le temps (34 ms/jeton) est celui de cette machine, pas du matériel
  neuromorphique ; l'énergie n'est pas mesurée.
- **Hooks** : les taux portent sur les 36 LIF, pas sur les activations denses du résidu ; le
  frame est le bitmap des spikes, pas le frame de bus complet (adresses, horloge, sync).
- **La projection ×99** est naïve (résidu/tête denses) ; le ×20 du papier est sur matériel.

## Pour refaire

```bash
git clone --depth 1 https://github.com/ridgerchu/SpikeGPT work/spikegpt/code
curl -L -o work/spikegpt/SpikeGPT-216M.pth \
  https://huggingface.co/ridger/SpikeGPT-OpenWebText-216M/resolve/main/SpikeGPT-216M.pth
python3 -m venv work/spikegpt/venv
work/spikegpt/venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu \
  tokenizers numpy
work/spikegpt/venv/bin/python tools/spikegpt_216m.py
```

## Fichiers

- `tools/spikegpt_216m.py` — le banc (PPL, hooks LIF, frame, projection).
- `reports/spikegpt-216m.json` — les 36 couches, les taux, le frame.
- `reports/rapport-impulsions-activation.md` — la conversion analogique (8 bits, réfractaire,
  désync) que ce modèle évite.
