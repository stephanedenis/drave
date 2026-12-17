#!/usr/bin/env python3
"""n1_neural_decode.py — décodage structuré du N1 neural (grammaire RSN1).

La sortie attendue est `RSN1|role=forme>cible;...\\n` (voir tools/n1_neural_rsn.py).
Ici :
  - un automate d'états valide les préfixes et fournit le masque des octets autorisés ;
  - `greedy_contraint` force la grammaire à chaque pas ;
  - `beam` explore plusieurs sorties valides et choisit la meilleure score log-prob ;
  - `evaluer` compare greedy standard / contraint / beam (exact, parse, F1 des faits).
La grammaire impose la SYNTAXE, pas le contenu sémantique : elle garantit une sortie
parsable et évite les sorties tronquées/malformées ; l'exact ne peut progresser que si
le modèle préfère une meilleure suite valide.

CLI :
  ~/gpu-env/bin/python tools/n1_neural_decode.py --modele M.pt --data D.jsonl \\
      --mode contraint --limite 61 --json out.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

PREFIXE = b"RSN1|"
# états : ("prefixe", i) | ("role", n) | ("forme", n) | ("cible", n) | ("fin", None)
# n = nombre d'octets déjà lus dans le champ (pour interdire les champs vides)
INTERDITS = {ord(c) for c in "=;>|\n\r"}
CTRL = set(range(0, 32)) | {127}


def depart() -> tuple:
    return ("prefixe", 0)


def transition(etat: tuple, octet: int):
    """Rend le nouvel état, ou None si l'octet viole la grammaire."""
    phase, n = etat
    if phase == "prefixe":
        i = n
        if i < len(PREFIXE):
            if octet != PREFIXE[i]:
                return None
            return ("role", 0) if i + 1 == len(PREFIXE) else ("prefixe", i + 1)
        phase, n = "role", 0
    if phase == "fin":
        return None
    if phase == "role":
        if octet in CTRL:
            return None
        if octet == ord("="):
            return ("forme", 0) if n > 0 else None
        if octet in (ord(";"), ord(">"), ord("|")):
            return None
        return ("role", n + 1)
    if phase == "forme":
        if octet in CTRL:
            return None
        if octet == ord(">"):
            return ("cible", 0) if n > 0 else None
        if octet in (ord("="), ord(";"), ord("|")):
            return None
        return ("forme", n + 1)
    if phase == "cible":
        if octet == ord("\n"):
            return ("fin", None) if n > 0 else None
        if octet in CTRL:
            return None
        if octet == ord(";"):
            return ("role", 0) if n > 0 else None
        if octet in (ord("="), ord(">"), ord("|")):
            return None
        return ("cible", n + 1)
    return None


def alimenter(etat: tuple, octets: bytes):
    for b in octets:
        etat = transition(etat, b)
        if etat is None:
            return None
    return etat


def masque(etat: tuple) -> list[int]:
    """Octets autorisés depuis cet état."""
    out = []
    for b in range(256):
        if transition(etat, b) is not None:
            out.append(b)
    return out


def valide(octets: bytes) -> bool:
    etat = alimenter(depart(), octets)
    return etat == ("fin", None)


def _charger(chemin: str, device: str = "cuda"):
    import torch
    from tools.native_model import NativeConfig, NativeModel
    ck = torch.load(chemin, map_location="cpu", weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = NativeModel(cfg)
    m.load_state_dict(ck["state"], strict=False)
    m.to(device).eval()
    return m, cfg


def _prompt(pair: dict) -> bytes:
    return ("Q: " + pair["texte"] + "\nR:").encode("utf-8")


def greedy_contraint(m, prompt: bytes, max_octets: int = 320) -> bytes:
    import torch
    dev = next(m.parameters()).device
    ids = list(prompt)
    debut = len(ids)
    etat = depart()
    with torch.no_grad():
        for _ in range(max_octets):
            if etat == ("fin", None):
                break
            x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
            logits = m(x)["logits"][0, -1].clone()
            autorises = masque(etat)
            if not autorises:
                break
            masque_t = torch.full((256,), float("-inf"), device=dev)
            masque_t[torch.tensor(autorises, device=dev)] = 0.0
            suivant = int((logits + masque_t).argmax())
            ids.append(suivant)
            etat = transition(etat, suivant)
            if etat is None:
                break
    return bytes(ids[debut:])


def beam(m, prompt: bytes, largeur: int = 3, max_octets: int = 320) -> bytes:
    import torch
    dev = next(m.parameters()).device
    # chaque faisceau : (score, octets générés, état, fini)
    faisceaux = [(0.0, b"", depart(), False)]
    with torch.no_grad():
        for _ in range(max_octets):
            if all(f[3] for f in faisceaux):
                break
            prompts = [prompt + f[1] for f in faisceaux]
            coupes = [p[-m.cfg.max_pos:] for p in prompts]
            L = max(len(p) for p in coupes)
            x = torch.zeros((len(prompts), L), dtype=torch.long, device=dev)
            for i, p in enumerate(coupes):
                x[i, :len(p)] = torch.tensor(list(p), dtype=torch.long, device=dev)
            logits = m(x)["logits"]
            candidats = []
            for i, (score, gen, etat, fini) in enumerate(faisceaux):
                if fini:
                    candidats.append((score, gen, etat, True))
                    continue
                logp = torch.log_softmax(logits[i, len(coupes[i]) - 1], dim=-1)
                autorises = masque(etat)
                top = sorted(autorises, key=lambda b: float(logp[b]), reverse=True)[:largeur]
                for b in top:
                    ne = transition(etat, b)
                    if ne is None:
                        continue
                    candidats.append((score + float(logp[b]), gen + bytes([b]), ne,
                                      ne == ("fin", None)))
            candidats.sort(key=lambda t: t[0], reverse=True)
            faisceaux = candidats[:largeur]
            if not faisceaux:
                break
    finis = [f for f in faisceaux if f[3]]
    choisi = max(finis, key=lambda t: t[0]) if finis else max(faisceaux, key=lambda t: t[0])
    return choisi[1]


def generer_standard(m, prompt: bytes, max_octets: int = 320) -> bytes:
    import torch
    dev = next(m.parameters()).device
    ids = list(prompt); debut = len(ids)
    with torch.no_grad():
        for _ in range(max_octets):
            x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
            s = int(m(x)["logits"][0, -1].argmax())
            ids.append(s)
            if s == 10:
                break
    return bytes(ids[debut:])


def evaluer(m, data_path: str, mode: str = "contraint", limite: int | None = None,
            max_octets: int = 320, largeur: int = 3) -> dict:
    from tools.n1_neural_rsn import lire_compact
    from tools.modele_natif_3niveaux import RefusSurface
    rows = [json.loads(l) for l in pathlib.Path(data_path).read_text(encoding="utf-8").splitlines() if l.strip()]
    if limite:
        rows = rows[:limite]
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    echecs = []
    for i, r in enumerate(rows):
        p = _prompt(r)
        if mode == "standard":
            octets = generer_standard(m, p, max_octets=max_octets)
        elif mode == "contraint":
            octets = greedy_contraint(m, p, max_octets=max_octets)
        elif mode == "beam":
            octets = beam(m, p, largeur=largeur, max_octets=max_octets)
        else:
            raise ValueError(mode)
        sortie = octets.decode("utf-8", "replace").strip()
        try:
            preds = lire_compact(sortie)
            okp = True
        except RefusSurface:
            preds = []; okp = False
        sa = {(x["role"], x["forme"], x["cible"]) for x in r["corps"]}
        sp = {(x["role"], x["forme"], x["cible"]) for x in preds}
        oke = okp and sp == sa
        parse += okp; exact += oke
        tp += len(sp & sa); fp += len(sp - sa); fn += len(sa - sp)
        if len(echecs) < 8 and not oke:
            echecs.append({"texte": r["texte"][:100], "attendu": r["compact"][:180],
                           "obtenu": sortie[:180], "parse": okp})
    n = len(rows)
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    return {"mode": mode, "data": data_path, "n": n, "exact": exact,
            "exact_taux": round(exact / max(1, n), 4), "parse": parse,
            "parse_taux": round(parse / max(1, n), 4), "f1_faits": round(f1, 4),
            "duree_s": round(time.time() - t0, 1), "echecs": echecs}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--modele", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--mode", choices=("standard", "contraint", "beam"), default="contraint")
    ap.add_argument("--largeur", type=int, default=3)
    ap.add_argument("--limite", type=int, default=None)
    ap.add_argument("--max-octets", type=int, default=320)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    m, _ = _charger(a.modele, a.device)
    r = evaluer(m, a.data, a.mode, a.limite, a.max_octets, a.largeur)
    r["modele"] = a.modele
    if a.json:
        p = pathlib.Path(a.json); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: r[k] for k in ("modele", "mode", "data", "n", "exact", "exact_taux",
                                        "parse", "parse_taux", "f1_faits", "duree_s")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
