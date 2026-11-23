"""Lecteur `safetensors` par **requêtes HTTP partielles** (aucun téléchargement complet).

Né du chantier A5 (Bonsai ternaire) : le modèle de base `Qwen/Qwen3.8-27B` pèse
55,6 Go, mais une analyse de structure n'a besoin que de quelques matrices. On lit
l'en-tête du fragment (8 octets de longueur + JSON `data_offsets`), puis la plage
exacte du tenseur demandé.

Usage :
    from safetensors_plages import tensor, header
    W = tensor("model.language_model.layers.0.mlp.up_proj.weight", wmap)

`wmap` est le `weight_map` de `model.safetensors.index.json`.
Les tenseurs sont rendus en float32 (bf16 décodé exactement).
"""

def get_range(url, a, b, retries=3):
    for k in range(retries):
        try:
            req=urllib.request.Request(url, headers={"Range":f"bytes={a}-{b}"})
            with urllib.request.urlopen(req, timeout=120) as r: return r.read()
        except Exception as e:
            if k==retries-1: raise
def header(shard):
    p=os.path.join(CACHE, shard+".json")
    if os.path.exists(p): return json.load(open(p))
    n=int.from_bytes(get_range(BASE+shard,0,7),"little")
    h=json.loads(get_range(BASE+shard,8,8+n-1))
    json.dump(h,open(p,"w")); return h
def tensor(name, wmap):
    shard=wmap[name]; h=header(shard)
    s,e=h[name]["data_offsets"]; N=int.from_bytes(get_range(BASE+shard,0,7),"little")
    raw=get_range(BASE+shard, 8+N+s, 8+N+e-1)
    a=np.frombuffer(raw,dtype=np.uint16).astype(np.uint32)<<16
    shape=h[name]["shape"]
    return a.view(np.float32).reshape(shape)
