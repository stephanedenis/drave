#!/usr/bin/env python3
"""bloc_fonctionnel_exec.py — fixtures DRVM et A/B pour le premier profil exécutable P0.

Le moteur Rust exécute le profil `matriciel` d'un bloc fonctionnel
(`drave --drvm-bloc-executer`), avec les poids dans le payload DRVM :
`bf.<bloc>.<couche>.weight` de shape [sortie, entree] et `bf.<bloc>.<couche>.bias`
de shape [sortie], dtype f32 brut. Ce script construit ces DRVM (petit exemple ou
MLP réel du bloc b0), calcule la référence dense f64 en Python, lance le binaire,
compare, vérifie la trace/rejeu DRVF v4 de surface et les refus nommés.

CLI :
  python3 tools/bloc_fonctionnel_exec.py --fixture-reelle sortie.drvm
  python3 tools/bloc_fonctionnel_exec.py --ab-reel [--json resultat.json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
BINAIRE = RACINE / "drave-core/target/release/drave"
SOURCE_MLP = RACINE / "work/n2h/base-propre.drvm"


def _sha_fichier(chemin: Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _activation(nom: str | None, x: float) -> float:
    if nom in (None, "identite", "identity"):
        return x
    if nom == "relu":
        return x if x > 0.0 else 0.0
    raise ValueError(f"activation inconnue : {nom}")


def _verifie_couche(c: dict[str, Any]) -> tuple[list[list[float]], list[float], str | None, str]:
    nom = str(c.get("nom", ""))
    if not nom:
        raise ValueError("couche sans nom")
    w = c.get("poids")
    b = c.get("biais")
    if not isinstance(w, list) or not w:
        raise ValueError(f"poids vides : {nom}")
    n_in = len(w[0])
    if n_in == 0 or any(len(row) != n_in for row in w):
        raise ValueError(f"poids non rectangulaires : {nom}")
    if not isinstance(b, list) or len(b) != len(w):
        raise ValueError(f"biais de longueur != sortie : {nom}")
    act = c.get("activation")
    if act not in (None, "identite", "identity", "relu"):
        raise ValueError(f"activation inconnue : {act}")
    return [[float(v) for v in row] for row in w], [float(v) for v in b], act, nom


def manifeste_executable(couches: list[dict[str, Any]], bloc: str = "b0",
                         profil: str = "matriciel", tolerance: float = 1e-4,
                         modele: str = "bloc-fonctionnel-p0") -> dict[str, Any]:
    bf_couches = []
    for c in couches:
        nom = str(c["nom"])
        if c.get("activation") is None:
            bf_couches.append({"nom": nom})
        else:
            bf_couches.append({"nom": nom, "activation": str(c["activation"])})
    return {
        "format": "DRVM", "version": 0, "model": {"name": modele},
        "graph": {
            "blocks": [{
                "id": bloc, "kind": "local_mixer", "inputs": [], "outputs": [],
                "bloc_fonctionnel": {
                    "surface": {"entree": "surface", "sortie": "rsn"},
                    "profils": ["matriciel", "natif"], "profil_actif": profil,
                    "couches": bf_couches,
                    "surface_exposee": ["surface_entree", "surface_sortie"],
                    "trace": {"surface": True, "interne": False},
                    "tolerance": float(tolerance),
                },
            }],
            "regions": [{"id": "r0", "blocks": [bloc]}],
            "routes": [], "heads": [], "thought": None, "bridge": None,
        },
        "execution": {"activation": "DRVF", "placement": "local"},
    }


def _tensor_f32(nom: str, valeurs: list[float], shape: tuple[int, ...], bloc: str):
    from tools import drvm
    data = struct.pack(f"<{len(valeurs)}f", *[float(v) for v in valeurs])
    return drvm.TensorSpec(name=nom, data=data, dtype="f32", shape=shape, bloc=bloc)


def ecrire_drvm_executable(chemin: str | Path, couches: list[dict[str, Any]],
                           bloc: str = "b0", profil: str = "matriciel",
                           tolerance: float = 1e-4) -> dict[str, Any]:
    from tools import drvm
    specs = []
    meta_couches = []
    for c in couches:
        w, b, act, nom = _verifie_couche(c)
        specs.append(_tensor_f32(f"bf.{bloc}.{nom}.weight",
                                 [v for row in w for v in row], (len(w), len(w[0])), bloc))
        specs.append(_tensor_f32(f"bf.{bloc}.{nom}.bias", b, (len(b),), bloc))
        meta_couches.append({"nom": nom, "activation": act,
                             "shape_poids": [len(w), len(w[0])], "biais": len(b)})
    man = manifeste_executable(couches, bloc=bloc, profil=profil, tolerance=tolerance)
    sha = drvm.write_drvm(chemin, man, specs)
    return {"chemin": str(chemin), "sha256": sha, "bloc": bloc,
            "profil": profil, "tolerance": float(tolerance), "couches": meta_couches,
            "tension": [meta_couches[0]["shape_poids"][1] if meta_couches else 0]}


def executer_reference(couches: list[dict[str, Any]], entree: list[float]) -> list[float]:
    x = [float(v) for v in entree]
    for c in couches:
        w, b, act, nom = _verifie_couche(c)
        if len(x) != len(w[0]):
            raise ValueError(f"dimension d'entrée invalide pour {nom} : "
                             f"{len(x)} != {len(w[0])}")
        y = []
        for o, row in enumerate(w):
            acc = b[o]
            for i in range(len(x)):
                acc += row[i] * x[i]
            y.append(_activation(act, acc))
        x = y
    return x


def charger_mlp_reel(source: str | Path = SOURCE_MLP, bloc: str = "b0",
                     prefixe: str = "blocks.0.ffn") -> dict[str, Any]:
    from tools import drvm
    source = Path(source)
    noms = [f"{prefixe}.up.weight", f"{prefixe}.up.bias",
            f"{prefixe}.down.weight", f"{prefixe}.down.bias"]
    with drvm.read_drvm(source) as d:
        specs = {n: d.tensors[n] for n in noms}
        bruts = {n: bytes(d.tensor(n)) for n in noms}
        modele = d.manifest.get("model", {}).get("name", "")
    def lire(n: str) -> tuple[list[list[float]] | list[float], tuple[int, ...]]:
        shape = tuple(int(x) for x in specs[n]["shape"])
        nb = len(bruts[n]) // 4
        vals = list(struct.unpack(f"<{nb}f", bruts[n]))
        if len(shape) == 2:
            return [vals[r * shape[1]:(r + 1) * shape[1]] for r in range(shape[0])], shape
        return vals, shape
    up_w, up_shape = lire(noms[0])
    up_b, _ = lire(noms[1])
    dn_w, dn_shape = lire(noms[2])
    dn_b, _ = lire(noms[3])
    couches = [
        {"nom": "ffn_up", "poids": up_w, "biais": up_b, "activation": "relu"},
        {"nom": "ffn_down", "poids": dn_w, "biais": dn_b, "activation": "identite"},
    ]
    return {"source": str(source), "sha256": _sha_fichier(source), "modele": modele,
            "bloc": bloc, "prefixe": prefixe, "couches": couches,
            "shapes": {"ffn_up.weight": list(up_shape), "ffn_down.weight": list(dn_shape)},
            "bruts": {noms[i]: bruts[noms[i]] for i in range(4)},
            "noms": noms}


def ecrire_drvm_reel(chemin: str | Path, source: str | Path = SOURCE_MLP,
                     bloc: str = "b0", tolerance: float = 1e-4) -> dict[str, Any]:
    from tools import drvm
    mlp = charger_mlp_reel(source, bloc=bloc)
    man = manifeste_executable(mlp["couches"], bloc=bloc, tolerance=tolerance,
                               modele=f"bloc-fonctionnel-reel-{mlp['modele']}")
    specs = []
    for nom_court in ("ffn_up", "ffn_down"):
        w_name = f"bf.{bloc}.{nom_court}.weight"
        b_name = f"bf.{bloc}.{nom_court}.bias"
        if nom_court == "ffn_up":
            up_w = mlp["bruts"]["blocks.0.ffn.up.weight"]
            up_b = mlp["bruts"]["blocks.0.ffn.up.bias"]
            dn_w = mlp["bruts"]["blocks.0.ffn.down.weight"]
            dn_b = mlp["bruts"]["blocks.0.ffn.down.bias"]
            specs.append(drvm.TensorSpec(name=w_name, data=up_w, dtype="f32",
                                         shape=tuple(mlp["shapes"]["ffn_up.weight"]), bloc=bloc))
            specs.append(drvm.TensorSpec(name=b_name, data=up_b, dtype="f32",
                                         shape=(mlp["shapes"]["ffn_up.weight"][0],), bloc=bloc))
        else:
            specs.append(drvm.TensorSpec(name=w_name, data=dn_w, dtype="f32",
                                         shape=tuple(mlp["shapes"]["ffn_down.weight"]), bloc=bloc))
            specs.append(drvm.TensorSpec(name=b_name, data=dn_b, dtype="f32",
                                         shape=(mlp["shapes"]["ffn_down.weight"][0],), bloc=bloc))
    sha = drvm.write_drvm(chemin, man, specs)
    return {"chemin": str(chemin), "sha256": sha, "source": mlp["source"],
            "source_sha256": mlp["sha256"], "modele": mlp["modele"],
            "dimensions": [mlp["shapes"]["ffn_up.weight"][1],
                           mlp["shapes"]["ffn_up.weight"][0],
                           mlp["shapes"]["ffn_down.weight"][0]]}


def lancer(binaire: str | Path, args: list[str]) -> tuple[int, str, str]:
    p = subprocess.run([str(binaire), *args], capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout, p.stderr


def ab_reel(binaire: str | Path = BINAIRE, source: str | Path = SOURCE_MLP,
            tolerance: float = 1e-4) -> dict[str, Any]:
    if not Path(binaire).exists():
        raise FileNotFoundError(f"binaire Rust absent : {binaire}")
    if not Path(source).exists():
        raise FileNotFoundError(f"DRVM réel absent : {source}")
    with tempfile.TemporaryDirectory(prefix="drave-bf-ab-") as td:
        td = Path(td)
        modele = td / "mlp.drvm"
        fixture = ecrire_drvm_reel(modele, source=source, tolerance=tolerance)
        mlp = charger_mlp_reel(source)
        entree = [math.sin((i + 1) * 0.017) * 0.5 + 0.05 for i in range(224)]
        reference = executer_reference(mlp["couches"], entree)
        trace = td / "surface.drvf"
        trace2 = td / "surface-rejeu.drvf"
        t0 = time.perf_counter()
        rc, out, err = lancer(binaire, ["--drvm-bloc-executer", str(modele), "b0",
                                        "--entree", ",".join(repr(v) for v in entree),
                                        "--trace", str(trace)])
        duree_ms = (time.perf_counter() - t0) * 1000.0
        if rc != 0:
            raise RuntimeError(f"exécution Rust code {rc} : {err.strip()}")
        res = json.loads(out)
        sortie = [float(v) for v in res["sortie"]]
        ecart = max(abs(a - b) for a, b in zip(reference, sortie))
        rc_int, _, err_int = lancer(binaire, ["--drvm-bloc-executer", str(modele), "b0",
                                              "--entree", ",".join(repr(v) for v in entree),
                                              "--couche", "ffn_up"])
        rc_rep, out_rep, err_rep = lancer(binaire, ["--drvm-bloc-rejouer", str(modele), "b0",
                                                    str(trace), "--trace-sortie", str(trace2)])
        if rc_rep != 0:
            raise RuntimeError(f"rejeu Rust code {rc_rep} : {err_rep.strip()}")
        rep = json.loads(out_rep)
        # Profil natif événementiel sur le même MLP réel (profils déclarés : matriciel,natif).
        trace_nat = td / "surface-natif.drvf"
        trace_nat2 = td / "surface-natif-rejeu.drvf"
        rc_nat, out_nat, err_nat = lancer(binaire, [
            "--drvm-bloc-executer", str(modele), "b0", "--profil", "natif",
            "--entree", ",".join(repr(v) for v in entree), "--trace", str(trace_nat)])
        if rc_nat != 0:
            raise RuntimeError(f"exécution natif Rust code {rc_nat} : {err_nat.strip()}")
        res_nat = json.loads(out_nat)
        sortie_nat = [float(v) for v in res_nat["sortie"]]
        ecart_nat = max(abs(a - b) for a, b in zip(reference, sortie_nat))
        rc_rep_nat, out_rep_nat, err_rep_nat = lancer(binaire, [
            "--drvm-bloc-rejouer", str(modele), "b0", str(trace_nat),
            "--profil", "natif", "--trace-sortie", str(trace_nat2)])
        if rc_rep_nat != 0:
            raise RuntimeError(f"rejeu natif Rust code {rc_rep_nat} : {err_rep_nat.strip()}")
        rep_nat = json.loads(out_rep_nat)
        brut = trace.read_bytes()
        trace_v4 = len(brut) >= 6 and brut[:4] == b"DRVF" and struct.unpack("<H", brut[4:6])[0] == 4
        resultat = {
            "schema": "drave.bloc-fonctionnel-executable-ab", "version": 1,
            "ok": bool(ecart <= tolerance and rep.get("trace_sha256_identique")
                       and rep.get("ecart_max", 1.0) <= tolerance and trace_v4
                       and rc_int == 3 and "couche non exposée" in err_int
                       and ecart_nat <= tolerance and rep_nat.get("trace_sha256_identique")
                       and res_nat.get("profil") == "natif"),
            "binaire": str(binaire), "source": fixture["source"],
            "source_sha256": fixture["source_sha256"], "modele_drvm_sha256": fixture["sha256"],
            "profil": res.get("profil"), "dimensions": fixture["dimensions"],
            "couches": [c["nom"] for c in mlp["couches"]],
            "tolerance": tolerance,
            "ecart_max_rust_vs_python": ecart,
            "ecart_max_rejeu": rep.get("ecart_max"),
            "trace_version": 4 if trace_v4 else brut[4] if len(brut) > 5 else None,
            "trace_sha256_original": res.get("trace_sha256"),
            "trace_sha256_rejeu": rep.get("trace_sha256_rejeu"),
            "trace_sha256_identique": bool(rep.get("trace_sha256_identique")),
            "trace_octets": len(brut),
            "duree_exec_millisecondes": round(duree_ms, 3),
            "refus_couche_interne": {"code": rc_int, "nomme": "couche non exposée" in err_int,
                                     "message": err_int.strip()[:200]},
            "profil_natif": {
                "ecart_max_rust_vs_python": ecart_nat,
                "ecart_max_rejeu": rep_nat.get("ecart_max"),
                "trace_sha256": res_nat.get("trace_sha256"),
                "trace_sha256_rejeu": rep_nat.get("trace_sha256_rejeu"),
                "trace_sha256_identique": bool(rep_nat.get("trace_sha256_identique")),
                "sha_identique_au_matriciel": bool(
                    res_nat.get("trace_sha256") == res.get("trace_sha256")),
            },
            "extrait_sortie_reference": reference[:4],
            "extrait_sortie_rust": sortie[:4],
            "extrait_sortie_natif": sortie_nat[:4],
            "date": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        }
        return resultat


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Bloc fonctionnel P0 — fixtures et A/B réel")
    ap.add_argument("--fixture-reelle", type=Path, help="écrit un DRVM exécutable depuis le MLP réel")
    ap.add_argument("--source", type=Path, default=SOURCE_MLP)
    ap.add_argument("--ab-reel", action="store_true")
    ap.add_argument("--binaire", type=Path, default=BINAIRE)
    ap.add_argument("--tolerance", type=float, default=1e-4)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    if a.fixture_reelle:
        r = ecrire_drvm_reel(a.fixture_reelle, source=a.source, tolerance=a.tolerance)
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0
    if a.ab_reel:
        r = ab_reel(binaire=a.binaire, source=a.source, tolerance=a.tolerance)
        js = json.dumps(r, ensure_ascii=False, indent=1, allow_nan=False)
        json.loads(js, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
        if a.json:
            a.json.parent.mkdir(parents=True, exist_ok=True)
            a.json.write_text(js + "\n", encoding="utf-8")
        print(js)
        return 0 if r["ok"] else 1
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
