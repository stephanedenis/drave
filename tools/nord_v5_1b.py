#!/usr/bin/env python3
"""Nord v5.0 1,088B au banc : PPL, taux de spikes, frame.

Nécessite work/nord/v5/ (code + nord_v5_latest.pt) et work/nord/tokenizer.
    work/spikegpt/venv/bin/python tools/nord_v5_1b.py
"""
import sys, time, math, json
import torch
from transformers import AutoTokenizer
sys.path.insert(0, 'work/nord/v5')
from nord_core_700m import NordConfig, NordModel

torch.set_num_threads(8)
t0 = time.time()
ckpt = torch.load('work/nord/v5/nord_v5_latest.pt', map_location='cpu', weights_only=True)
print('load ckpt', round(time.time()-t0, 1), 's · clés', list(ckpt.keys())[:6])
cfg = NordConfig(device='cpu', dtype=torch.float32)
for k, v in ckpt.get('config', {}).items():
    if hasattr(cfg, k): setattr(cfg, k, v)
cfg.device = 'cpu'; cfg.dtype = torch.float32; cfg.tokenizer_id = 'work/nord/tokenizer'
print({k: getattr(cfg, k) for k in ('d_model','n_heads','n_layers','d_ff','vocab_size',
                                    'T','T_slow','sensory_layers','association_layers',
                                    'executive_layers','genesis_autogenic_v5')})
tok = AutoTokenizer.from_pretrained('work/nord/tokenizer')
t0 = time.time()
model = NordModel(cfg)
state = {k: v for k, v in ckpt['model_state_dict'].items()
         if '_v_mem_state' not in k and '_i_syn_state' not in k}
del ckpt
model.load_state_dict(state, strict=False)
del state
model = model.to('cpu').eval()
print('build', round(time.time()-t0, 1), 's ·', model.count_params())

ids = tok(open('data/wikitext2_test.txt').read()[:1200],
          return_tensors='pt', truncation=True, max_length=64).input_ids
print('ids', tuple(ids.shape))
t0 = time.time()
with torch.no_grad():
    logits, stats = model(ids)
dt = time.time() - t0
lp = torch.log_softmax(logits[0, :-1].float(), dim=-1)
nll = -lp[torch.arange(ids.shape[1]-1), ids[0, 1:]].mean().item()
ppl = math.exp(nll)
print(f'forward {dt:.1f} s · PPL {ppl:.2f} · sparsity {stats["sparsity"]:.4f} '
      f'· avg rate {stats["avg_spike_rate"]:.4f}')
print('stats keys', sorted(stats.keys())[:10])
avg = stats['avg_spike_rate']; sparsity = stats['sparsity']
n_ch = 1 + int(cfg.sensory_layers) + int(cfg.association_layers) + int(cfg.executive_layers)
S, D, Tt = int(ids.shape[1]), int(cfg.d_model), int(cfg.T_total)
tot = int(avg * n_ch * Tt * D * S)
frame = n_ch * Tt * D / 8
print(f'avg rate {avg:.4f} · sparsity (sortie) {sparsity:.4f} · canaux {n_ch} '
      f'· spikes ~{tot} · bitmap {frame:.0f} o/token')
res = {'modele': 'Nord v5.0 1.088B (checkpoint HF zerdovzad/Nord-AI)', 'n_jetons': int(ids.shape[1]),
       'temps_forward_s': dt, 'ppl': ppl, 'sparsity': float(stats['sparsity']),
       'avg_spike_rate': float(stats['avg_spike_rate']),
       'canaux': 1 + int(cfg.sensory_layers) + int(cfg.association_layers) + int(cfg.executive_layers), 'T_total': Tt, 'd_model': D,
       'spikes_approx': tot, 'frame_bitmap_octets': frame, 'params': 1088600000}
with open('reports/nord-v5-1b.json', 'w') as f:
    json.dump(res, f, indent=1)
