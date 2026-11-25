#!/usr/bin/env python3
"""Nord v4.2 618M au banc : PPL, taux de spikes, frame.

Nécessite work/nord/v42/ (code + nord_v4_700m.pt) et work/nord/tokenizer.
    work/spikegpt/venv/bin/python tools/nord_v42_618m.py
"""
import sys, time, math, json
import torch
from transformers import AutoTokenizer
sys.path.insert(0, 'work/nord/v42')
from nord_core_700m import NordConfig, NordModel

torch.set_num_threads(8)
t0 = time.time()
ckpt = torch.load('work/nord/v42/nord_v4_700m.pt', map_location='cpu', weights_only=True)
print('load ckpt', round(time.time() - t0, 1), 's · clés', list(ckpt.keys())[:6])
cfg = NordConfig(device='cpu', dtype=torch.float32)
for k, v in ckpt.get('config', {}).items():
    if hasattr(cfg, k):
        setattr(cfg, k, v)
cfg.device = 'cpu'; cfg.dtype = torch.float32; cfg.tokenizer_id = 'work/nord/tokenizer'
champs = ('d_model', 'n_heads', 'n_layers', 'd_ff', 'vocab_size', 'T', 'T_slow',
          'sensory_layers', 'association_layers', 'executive_layers')
print({k: getattr(cfg, k, '?') for k in champs})
tok = AutoTokenizer.from_pretrained('work/nord/tokenizer')
t0 = time.time()
model = NordModel(cfg)
state = {k: v for k, v in ckpt['model_state_dict'].items()
         if '_v_mem_state' not in k and '_i_syn_state' not in k}
del ckpt
model.load_state_dict(state, strict=False)
del state
model = model.to('cpu').eval()
print('build', round(time.time() - t0, 1), 's ·', model.count_params())
ids = tok(open('data/wikitext2_test.txt').read()[:1200],
          return_tensors='pt', truncation=True, max_length=64).input_ids
t0 = time.time()
with torch.no_grad():
    logits, stats = model(ids)
dt = time.time() - t0
lp = torch.log_softmax(logits[0, :-1].float(), dim=-1)
nll = -lp[torch.arange(ids.shape[1] - 1), ids[0, 1:]].mean().item()
ppl = math.exp(nll)
avg = float(stats['avg_spike_rate']); sp = float(stats['sparsity'])
rt = stats.get('spike_rates_tensor')
rates = [float(x) for x in rt.detach().tolist()] if rt is not None else []
n_ch = len(rates) if rates else 1 + int(cfg.sensory_layers) + int(cfg.association_layers) + int(cfg.executive_layers)
D, Tt, S = int(cfg.d_model), int(cfg.T_total), int(ids.shape[1])
tot = int(avg * n_ch * Tt * D * S)
frame = n_ch * Tt * D / 8
print(f'forward {dt:.1f} s · PPL {ppl:.2f} · sparsity {sp:.4f} · avg {avg:.4f} '
      f'· canaux {n_ch} · spikes ~{tot} · bitmap {frame:.0f} o/token')
if rates:
    print('rates', [round(x, 4) for x in rates])
res = {'modele': 'Nord v4.2 618M (checkpoint HF zerdovzad/Nord-AI)',
       'n_jetons': S, 'temps_forward_s': dt, 'ppl': ppl, 'sparsity': sp,
       'avg_spike_rate': avg, 'canaux': n_ch, 'T_total': Tt, 'd_model': D,
       'spikes_approx': tot, 'frame_bitmap_octets': frame,
       'params': int(sum(p.numel() for p in model.parameters()))}
with open('reports/nord-v42-618m.json', 'w') as f:
    json.dump(res, f, indent=1)
