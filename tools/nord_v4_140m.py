#!/usr/bin/env python3
"""Nord v4 140M au banc : PPL, taux de spikes, frame.

Attention : le fichier `nord_v4_latest.pt` (HF zerdovzad/Nord-AI) est un **140M**,
pas le 618M (qui est `nord_v4_700mm/nord_v4_700m.pt`).
Nécessite work/nord/v4/ (code + nord_v4_latest.pt) et work/nord/tokenizer.
    work/spikegpt/venv/bin/python tools/nord_v4_140m.py
"""
import sys, time, math, json
import torch
from transformers import AutoTokenizer
sys.path.insert(0, 'work/nord/v4')
from nord_core_v4 import NordConfig, NordModel

torch.set_num_threads(8)
t0 = time.time()
ckpt = torch.load('work/nord/v4/nord_v4_latest.pt', map_location='cpu', weights_only=True)
print('load ckpt', round(time.time() - t0, 1), 's')
cfg = NordConfig(device='cpu', dtype=torch.float32)
for k, v in ckpt.get('config', {}).items():
    if hasattr(cfg, k):
        setattr(cfg, k, v)
cfg.device = 'cpu'; cfg.dtype = torch.float32; cfg.tokenizer_id = 'work/nord/tokenizer'
tok = AutoTokenizer.from_pretrained('work/nord/tokenizer')
model = NordModel(cfg)
state = {k: v for k, v in ckpt['model_state_dict'].items()
         if '_v_mem_state' not in k and '_i_syn_state' not in k}
del ckpt
model.load_state_dict(state, strict=False)
del state
model = model.to('cpu').eval()
ids = tok(open('data/wikitext2_test.txt').read()[:1200],
          return_tensors='pt', truncation=True, max_length=64).input_ids
t0 = time.time()
with torch.no_grad():
    logits, stats = model(ids)
dt = time.time() - t0
lp = torch.log_softmax(logits[0, :-1].float(), dim=-1)
nll = -lp[torch.arange(ids.shape[1] - 1), ids[0, 1:]].mean().item()
ppl = math.exp(nll)
sr = [float(x) for x in stats['spike_rates']]
D, Tt, S = int(cfg.d_model), int(cfg.T_total), int(ids.shape[1])
tot = int(sum(r * Tt * D * S for r in sr))
frame = len(sr) * Tt * D / 8
print(f'forward {dt:.1f} s · PPL {ppl:.2f} · canaux {len(sr)} · spikes ~{tot} '
      f'· bitmap {frame:.0f} o/token')
res = {'modele': 'Nord v4 140M (checkpoint HF zerdovzad/Nord-AI, nord_v4_latest.pt)',
       'n_jetons': S, 'temps_forward_s': dt, 'ppl': ppl,
       'sparsity': float(stats['sparsity']), 'avg_spike_rate': float(stats['avg_spike_rate']),
       'canaux': len(sr), 'T_total': Tt, 'd_model': D, 'spikes_approx': tot,
       'frame_bitmap_octets': frame,
       'params': int(sum(p.numel() for p in model.parameters())),
       'spike_rates': sr}
with open('reports/nord-v4-140m.json', 'w') as f:
    json.dump(res, f, indent=1)
