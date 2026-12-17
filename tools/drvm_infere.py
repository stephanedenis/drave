#!/usr/bin/env python3
"""drvm_infere.py — l'inférence numpy du modèle natif, sans torch.

POURQUOI. Le modèle natif vit dans un DRVM (un conteneur lisible sans torch), mais
son **calcul** était torch. Ce module fait la passe avant en **numpy seul** : le
DRVM fournit les tenseurs, numpy les multiplie — le produit reste « 0 dépendance
lourde ». La parité se juge sur le **greedy** : les mêmes octets que torch.

LE CONTRAT. `charger(drvm)` rend un dict de tenseurs numpy (`f32`) ; `logits(t,
ids)` rend les logits de la **dernière** position ; `greedy(t, prompt, n)` rend le
texte généré (et les ids). `--parite` compare à torch (si torch est là).

Usage :
  python3 tools/drvm_infere.py --drvm work/n2ac/mix1024-60k.drvm \
      --prompt "La France est un pays" --n 16
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from tools.drvm import DRVMError, IMPLS_MOTEUR_NUMPY, read_drvm  # noqa: E402

F32 = np.float32


def charger(chemin: str) -> tuple[dict[str, np.ndarray], dict]:
    """Les tenseurs du DRVM en numpy (f32, les formes du manifeste) + la config.

    REFUS EXPLICITE. Ce moteur n'implémente qu'un profil (`defaut`). Un manifeste
    qui demande `bloque` ou `flou` est REFUSÉ, pas exécuté autrement : un moteur
    qui ignore le profil demandé rendrait des logits qui ne sont ceux d'aucune
    implémentation déclarée.
    """
    with read_drvm(chemin) as d:
        impls = [b.get("impl", "defaut")
                 for b in d.manifest["graph"]["blocks"] if b["kind"] == "local_mixer"]
        routes = d.manifest["graph"].get("routes", [])
        if routes:
            raise NotImplementedError(
                f"routes non exécutées par le moteur numpy : {len(routes)} route(s) "
                "(le moteur Rust les exécute ; celui-ci refuse au lieu de les ignorer)")
        refusees = sorted({v for v in impls if v not in IMPLS_MOTEUR_NUMPY})
        if refusees:
            raise NotImplementedError(
                "impl non exécutée par le moteur numpy : " + ", ".join(refusees)
                + " (le moteur numpy exécute « defaut » et « bloque »)")
        tenseurs = {}
        from tools.codec_listes import decoder_matrice  # format des listes (numpy seul)
        quant_vus = set()
        for t in d.manifest["tensors"]:
            brut = bytes(d.tensor(t["name"]))  # la copie libère la vue (le mmap doit se fermer)
            q = t.get("quant")
            quant_vus.add(q)
            if q == "liste-h":
                # Le tenseur n'est PAS des f32 : le lire quand même donnerait des logits
                # qui ne sont ceux d'aucune implémentation déclarée (le défaut du DRVM
                # d'avant le 17/11, appliqué au payload).
                arr = decoder_matrice(brut)
                if tuple(arr.shape) != tuple(t["shape"]):
                    raise ValueError(f"{t['name']} : forme décodée {arr.shape} != {t['shape']}")
            elif q in (None, ""):
                arr = np.frombuffer(brut, dtype=np.float32).reshape(tuple(t["shape"])).copy()
            else:
                raise NotImplementedError(f"quant non exécutée par le moteur numpy : {q!r} "
                                          f"(tenseur {t['name']})")
            tenseurs[t["name"]] = arr
        cfg = dict(d.manifest["model"]["architecture"])
    return tenseurs, cfg, impls


def _ln(x: np.ndarray, w: np.ndarray, b: np.ndarray, eps: float = 1e-5) -> np.ndarray:
    m = x.mean(-1, keepdims=True)
    v = x.var(-1, keepdims=True)
    return ((x - m) / np.sqrt(v + eps)) * w + b


def _linear(x: np.ndarray, w: np.ndarray, b: np.ndarray | None,
            impl: str = "defaut") -> np.ndarray:
    y = _linear_tuile(x, w) if impl == "bloque" else x @ w.T
    return y + b if b is not None else y


def _linear_tuile(x: np.ndarray, w: np.ndarray) -> np.ndarray:
    """MÊME produit, tuilé sur quatre accumulateurs — autre ordre de somme.

    C'est le profil `bloque` du moteur Rust, vectorisé : le résultat diffère de
    `x @ w.T` à l'arrondi f32 près, ce que le contrat du manifeste déclare.
    """
    n, i = x.shape
    g = (i // 4) * 4
    acc = np.zeros((n, w.shape[0]), dtype=F32)
    for q in range(4):
        acc += x[:, q:g:4] @ w[:, q:g:4].T
    if g < i:
        acc += x[:, g:] @ w[:, g:].T
    return acc


def _silu(x: np.ndarray) -> np.ndarray:
    return x / (1.0 + np.exp(-x))


def _ffn(x: np.ndarray, t: dict, cfg: dict, prefix: str,
         impl: str = "defaut") -> np.ndarray:
    router = _linear(x, t[prefix + ".router.weight"], t[prefix + ".router.bias"], impl)
    idx = np.argsort(-router, axis=-1)[..., : cfg["top_k"]]
    poids = np.take_along_axis(router, idx, -1)
    poids = np.exp(poids - poids.max(-1, keepdims=True))
    poids = poids / poids.sum(-1, keepdims=True)
    g = _linear(x, t[prefix + ".gate.weight"], t[prefix + ".gate.bias"], impl)
    u = _linear(x, t[prefix + ".up.weight"], t[prefix + ".up.bias"], impl)
    h = _silu(g) * u
    ne, eh = cfg["n_experts"], cfg["expert_hidden"]
    h = h.reshape(h.shape[0], ne, eh)
    k = max(1, int(eh * cfg["kwta"]))
    seuil = -np.partition(-h, k - 1, axis=-1)[..., k - 1:k]
    h = np.where(h >= seuil, h, 0.0)
    masque = np.zeros((h.shape[0], ne), dtype=bool)
    np.put_along_axis(masque, idx, True, axis=-1)
    h = h * masque[:, :, None]
    return _linear(h.reshape(h.shape[0], ne * eh), t[prefix + ".down.weight"],
                   t[prefix + ".down.bias"], impl)


def _bloc(x: np.ndarray, t: dict, cfg: dict, i: int,
          impl: str = "defaut") -> np.ndarray:
    p = f"blocks.{i}"
    h = _ln(x, t[p + ".ln1.weight"], t[p + ".ln1.bias"])
    qkv = _linear(h, t[p + ".qkv.weight"], t[p + ".qkv.bias"], impl)
    q, k, v = np.split(qkv, 3, axis=-1)
    n, d = x.shape
    nh = cfg["n_heads"]
    dh = d // nh
    q = q.reshape(n, nh, dh)
    k = k.reshape(n, nh, dh)
    v = v.reshape(n, nh, dh)
    scores = np.einsum("ihd,jhd->hij", q, k) / np.sqrt(F32(dh))
    # causal + fenêtre : celle du modèle, ou la fenêtre courte du profil `court`.
    fen = max(1, cfg["window"] // 4) if impl == "court" else cfg["window"]
    pos = np.arange(n)
    masque = (pos[:, None] >= pos[None, :]) & ((pos[:, None] - pos[None, :]) < fen)
    scores = np.where(masque[None, :, :], scores, -np.inf)
    scores = scores - scores.max(-1, keepdims=True)
    probs = np.exp(scores)
    probs = probs / probs.sum(-1, keepdims=True)
    y = np.einsum("hij,jhd->ihd", probs, v).reshape(n, d)
    x = x + _linear(y, t[p + ".out.weight"], t[p + ".out.bias"], impl)
    return x + _ffn(_ln(x, t[p + ".ln2.weight"], t[p + ".ln2.bias"]), t, cfg,
                    p + ".ffn", impl)


def logits(t: dict, cfg: dict, ids: list[int], pos_debut: int = 0,
           impls: list[str] | None = None) -> np.ndarray:
    n = len(ids)
    x = t["embed.weight"][ids] + t["pos.weight"][pos_debut:pos_debut + n]
    for i in range(cfg["n_blocks"]):
        x = _bloc(x, t, cfg, i, impls[i] if impls else "defaut")
        if i == cfg["n_blocks"] // 2 - 1:
            x = x + _linear(x, t["bridge.weight"], t["bridge.bias"])
    # la pensée : `tanh(thought(x) + thought_in(h0))`, h0 = la sortie des blocs
    h0 = x.copy()
    for _ in range(cfg["thought_steps"]):
        x = np.tanh(_linear(x, t["thought.weight"], t["thought.bias"])
                    + _linear(h0, t["thought_in.weight"], t["thought_in.bias"]))
    return _linear(x, t["head_byte.weight"], t["head_byte.bias"])


def greedy(t: dict, cfg: dict, prompt: str, n: int, fenetre: int,
           impls: list[str] | None = None) -> str:
    ids = list(prompt.encode("utf-8")) or [32]
    for _ in range(n):
        contexte = ids[-fenetre:]
        lg = logits(t, cfg, contexte, pos_debut=max(0, len(ids) - fenetre), impls=impls)
        ids.append(int(np.argmax(lg[-1])))
    return bytes(ids).decode("utf-8", "replace")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--drvm", default="work/n2ac/mix1024-60k.drvm")
    ap.add_argument("--prompt", default="La France est un pays")
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--rsn", default=None, help="un document RSN à vérifier AVANT de calculer")
    ap.add_argument("--rsn-texte", default=None,
                    help="N6.6f : un texte dont le moteur EXÉCUTE les blocs RSN (identite, flou)")
    ap.add_argument("--rsn-fichier", default=None,
                    help="N6.6f : un fichier texte dont le moteur EXÉCUTE les blocs RSN")
    ap.add_argument("--rsn-blocs", default=None,
                    help="les blocs RSN à exécuter, séparés par des virgules "
                         "(défaut : ceux du manifeste DRVM, sinon identite,flou)")
    ap.add_argument("--rsn-preuve", default=None,
                    help="N6.6f : exécute le bloc preuve seul sur une entrée JSON "
                         "{preuve_hex, type_hex, empreinte[, rsn]}")
    ap.add_argument("--preuve-fichier", default=None,
                    help="N6.6f : contrat de preuve JSON pour le bloc preuve en composition")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    # LA PORTE DU SENS (N6.6c). Si le moteur doit émettre un RSN, il le VÉRIFIE d'abord :
    # un document invalide est refusé, nommé, et rien n'est calculé. L'inconnu est une
    # erreur, pas une extension — la règle du format, appliquée par le moteur.
    rsn_info = None
    if a.rsn:
        import json as _json
        from tools.rsn_codec import verifier as _verifier_rsn
        try:
            doc = _json.load(open(a.rsn, encoding="utf-8"))
        except Exception as exc:
            print(f"REFUS RSN : RSN_LISIBLE ({exc})", file=sys.stderr)
            sys.exit(3)
        refus = _verifier_rsn(doc)
        if refus:
            print("REFUS RSN : " + ",".join(refus), file=sys.stderr)
            sys.exit(3)
        rsn_info = {"valide": True, "sha256": doc.get("sha256"), "produit": doc.get("identites", {}).get("produit")}
    # N6.6f — LE MOTEUR EXÉCUTE LES BLOCS `identite` ET `flou`. L'entrée est la surface lue
    # par l'instrument ; M (corps exact, produit, hash) et F (degrés, inconnu, statut Ł3)
    # sont exécutés dans l'ordre demandé, le document est vérifié par le codec et l'identité
    # (hash) est tracée. Un kind inconnu ou une composition incomplète est refusé, jamais ignoré.
    if a.rsn_preuve is not None:
        import json as _json
        from tools.rsn_blocs import RefusBloc, executer_preuve
        try:
            entree_preuve = _json.loads(pathlib.Path(a.rsn_preuve).read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"REFUS RSN : RSN_LISIBLE ({exc})", file=sys.stderr)
            sys.exit(3)
        try:
            r = executer_preuve(entree_preuve,
                                a.rsn_blocs if a.rsn_blocs is not None else "preuve")
        except RefusBloc as exc:
            print(f"REFUS RSN : {exc.code} ({exc.message})", file=sys.stderr)
            sys.exit(3)
        sortie = {"schema": "drave.rsn-execution", "version": 1, "moteur": "numpy",
                  "blocs": r["config"], "preuve": r["sorties"]["preuve"],
                  "trace": r["trace"], "durees_ms": r["durees_ms"]}
        if rsn_info:
            sortie["rsn_entree"] = rsn_info
        if a.json:
            print(_json.dumps(sortie, ensure_ascii=False))
        else:
            print(_json.dumps(sortie["preuve"], ensure_ascii=False, indent=1))
        return
    if a.rsn_texte is not None or a.rsn_fichier is not None:
        import json as _json
        from tools.rsn_blocs import RefusBloc, executer_blocs
        if a.rsn_texte is not None and a.rsn_fichier is not None:
            print("REFUS RSN : RSN_BLOC (donner --rsn-texte ou --rsn-fichier, pas les deux)",
                  file=sys.stderr)
            sys.exit(3)
        preuve_obj = None
        if a.preuve_fichier is not None:
            try:
                preuve_obj = _json.loads(pathlib.Path(a.preuve_fichier).read_text(encoding="utf-8"))
            except Exception as exc:
                print(f"REFUS RSN : RSN_LISIBLE ({exc})", file=sys.stderr)
                sys.exit(3)
        if a.rsn_fichier is not None:
            try:
                texte_rsn = pathlib.Path(a.rsn_fichier).read_text(encoding="utf-8")
            except Exception as exc:
                print(f"REFUS RSN : RSN_LISIBLE ({exc})", file=sys.stderr)
                sys.exit(3)
        else:
            texte_rsn = a.rsn_texte
        # N6.6f suite : sans `--rsn-blocs` explicite, les blocs déclarés par la section
        # OPTIONNELLE `rsn` du manifeste DRVM prévalent sur le défaut `identite,flou`.
        # Un `--rsn-blocs` explicite reste prioritaire et validé (RSN_BLOC).
        blocs_rsn = a.rsn_blocs
        if blocs_rsn is None:
            section_rsn = None
            try:
                with read_drvm(a.drvm) as d:
                    section_rsn = d.manifest.get("rsn")
            except FileNotFoundError:
                section_rsn = None
            except DRVMError as exc:
                print(f"REFUS RSN : RSN_MANIFESTE ({exc})", file=sys.stderr)
                sys.exit(3)
            blocs_rsn = section_rsn["blocs"] if section_rsn is not None else "identite,flou"
        try:
            r = executer_blocs(texte_rsn, blocs_rsn, preuve=preuve_obj)
        except RefusBloc as exc:
            print(f"REFUS RSN : {exc.code} ({exc.message})", file=sys.stderr)
            sys.exit(3)
        doc = r["doc"]
        sortie = {"schema": "drave.rsn-execution", "version": 1, "moteur": "numpy",
                  "blocs": r["config"],
                  "rsn": {"valide": True, "sha256": doc["sha256"],
                          "produit": doc["identites"]["produit"],
                          "statut_l3": doc["annotation"]["statut_l3"],
                          "inconnu": doc["annotation"]["inconnu"],
                          "couverture": doc["annotation"]["couverture"]},
                  "trace": r["trace"], "durees_ms": r["durees_ms"], "document": doc}
        if "preuve" in r["sorties"]:
            sortie["preuve"] = r["sorties"]["preuve"]
        if rsn_info:
            sortie["rsn_entree"] = rsn_info
        if a.json:
            print(_json.dumps(sortie, ensure_ascii=False))
        else:
            print(_json.dumps(doc, ensure_ascii=False, indent=1))
        return
    t, cfg, impls = charger(a.drvm)
    texte = greedy(t, cfg, a.prompt, a.n, min(cfg["window"], 1024), impls)
    if a.json:
        sortie = {"schema": "drave.generation", "version": 1, "moteur": "numpy",
                  "drvm": a.drvm, "prompt": a.prompt, "n": a.n, "texte": texte}
        if rsn_info:
            sortie["rsn"] = rsn_info
        print(json.dumps(sortie, ensure_ascii=False))
    else:
        print(texte)


if __name__ == "__main__":
    main()
