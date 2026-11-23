"""Hadamard de Sylvester normalisée par blocs — l'inverse exact du format ternaire Prism.

Convention du runtime (lue dans `ggml-cuda` et `src/llama-graph.cpp`) : la rotation
appliquée aux activations est `D H` (Hadamard d'abord, signes ensuite), donc les
poids stockés sont `W_s = (W H) D` et le dé-tournement est `W = (W_s D) H`.

Validé sur matrice plantée : la bonne convention recouvre à corr **+1,0000**, la
mauvaise à **-0,0001** (voir reports/rapport-localite-poids-27b.md).

`fwht` ne modifie pas son entrée (un premier jet l'écrasait : l'aller-retour était
silencieusement faux — vérifier H² = I avant d'y croire).
"""
import numpy as np

def fwht(a):
    """Hadamard normalisée (Sylvester) le long du dernier axe (longueur puissance de 2). NE MODIFIE PAS l'entrée."""
    a = np.array(a, dtype=np.float32, copy=True)
    n = a.shape[-1]; h = 1
    while h < n:
        b = a.reshape(-1, n//(2*h), 2, h)
        x = b[:, :, 0, :].copy(); y = b[:, :, 1, :].copy()
        b[:, :, 0, :] = x + y; b[:, :, 1, :] = x - y
        a = b.reshape(a.shape); h *= 2
    return a / np.sqrt(n)

def rotate(W, sign, B=1024):
    """W_s = (W H_B) D : Hadamard par blocs de B le long de l'axe d'entrée, puis signes."""
    n = W.shape[1]
    return fwht(np.ascontiguousarray(W.reshape(-1, B))).reshape(-1, n) * sign

def unrotate(Ws, sign, B=1024):
    """W = (W_s D) H_B : signes d'abord, puis Hadamard par blocs — l'inverse de `rotate`."""
    n = Ws.shape[1]
    return fwht(np.ascontiguousarray((Ws * sign).reshape(-1, B))).reshape(-1, n)
