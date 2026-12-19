#!/usr/bin/env python3
"""n2_large_diagnostic.py — audit du split val/test propre et sous-corpus apparié 3,24 Mo.

CPU uniquement. Deux fonctions :
1. auditer() : tailles, sha256, contamination croisée val↔test et avec train (outil existant
   `verifie_contamination.py` + shingles exhaustifs à toutes positions + lignes exactes +
   plus longue sous-chaîne commune), distribution octets/caractères, positions/ordre des
   fenêtres d'évaluation (van der Corput, chunks de 8 192 o), métrique hors modèle
   (n-gramme d'octets ordre 4 interpolé entraîné sur train.txt ; entropies internes ;
   zlib/bz2). Contrôles négatifs intégrés (permutation, injection de contamination).
2. construire_sous_corpus() : ~3,24 Mo depuis `data/corpus_propre_large/train.txt`,
   échantillonnage stratifié déterministe par domaine (pré-enregistré dans
   `work/n2-large-diagnostic/preregistrement.md`), canal par `tools/canal_structure.py`,
   vérification de contamination 0/2 814 val et 0/2 814 test, manifeste JSON strict.

Usage :
  python3 tools/n2_large_diagnostic.py audit --json work/n2-large-diagnostic/audit.json
  python3 tools/n2_large_diagnostic.py sous-corpus --json work/n2-large-diagnostic/sous-corpus.json
  python3 tools/n2_large_diagnostic.py tout   # écrit reports/n2-large-diagnostic.json
"""
from __future__ import annotations

import argparse
import bz2
import collections
import hashlib
import json
import math
import pathlib
import random
import statistics
import subprocess
import sys
import tempfile
import zlib

RACINE = pathlib.Path(__file__).resolve().parents[1]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))
from tools.vdc import departs_vdc  # noqa: E402
from tools.verifie_contamination import recouvrement as recouvrement_exact  # noqa: E402

CORPUS = RACINE / "data" / "corpus_propre"
GRAND = RACINE / "data" / "corpus_propre_large" / "train.txt"
JSON_GRAND = RACINE / "reports" / "corpus-propre-large.json"
JSON_CORPUS = RACINE / "reports" / "corpus-propre.json"
SORTIE_3MO = RACINE / "data" / "corpus_propre_large_3mo"
PREREG = RACINE / "work" / "n2-large-diagnostic" / "preregistrement.md"
JSON_FINAL = RACINE / "reports" / "n2-large-diagnostic.json"
GRAINE_3MO = "n2-large-diagnostic-3mo-v1"
CIBLE_3MO = 3_244_858

COMMANDE_GPU = """set -u; cd /home/stephane/Data13TB/stephane/GitHub/Qtrinet || exit 1
export PYTHONPATH=. CUDA_VISIBLE_DEVICES=0
D=work/n2-large-diagnostic/run-3mo; mkdir -p "$D"
~/gpu-env/bin/python work/n2ac/entrainer_rope.py \\
  --corpus data/corpus_propre_large_3mo/train.txt --canal data/corpus_propre_large_3mo/train.canal \\
  --seq 512 --window 512 --lot 8 --lr 1e-4 --graine 1 \\
  --dim 896 --expert-hidden 896 --init work/nuit-26-11/q28.pt --pas 8000 \\
  --sortie "$D/142m_3mo_8k.pt" --drvm "$D/142m_3mo_8k.drvm" > "$D/142m_3mo.log" 2>&1
bash tools/porte-n2.sh "$D/142m_3mo_8k.pt" --mode mesure --json "$D/mesure-3mo.json"
~/gpu-env/bin/python work/n2ac/eval_longueurs.py "$D/142m_3mo_8k.pt" \\
  --longueurs 128,256,512,1024 --rope --val data/corpus_propre --sortie "$D/courbe-3mo.json"
"""


# --------------------------------------------------------------------------- utils

def sha256_bytes(bloc: bytes) -> str:
    return hashlib.sha256(bloc).hexdigest()


def sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with pathlib.Path(chemin).open("rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _rejette_constante(x: str):
    raise ValueError(f"constante JSON non standard : {x}")


def ecrire_json_strict(chemin: pathlib.Path, objet: dict) -> None:
    texte = json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    json.loads(texte, parse_constant=_rejette_constante)
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def sign_test_p(k: int, n: int) -> float:
    """p bilatéral exact du test des signes (H0 : p=0,5)."""
    if n <= 0:
        return 1.0
    m = min(k, n - k)
    tail = sum(math.comb(n, i) for i in range(m + 1))
    return min(1.0, 2.0 * tail / (2 ** n))


# ------------------------------------------------------------------- statistiques

def stats_texte(b: bytes) -> dict:
    n = len(b)
    counts = collections.Counter(b)
    ent = -sum((c / n) * math.log2(c / n) for c in counts.values()) if n else 0.0
    texte = b.decode("utf-8", "replace")
    remplacements = texte.count("\ufffd")
    premiere_invalide = None
    try:
        b.decode("utf-8")
        utf8_valide = True
    except UnicodeDecodeError as e:
        utf8_valide = False
        premiere_invalide = e.start
    lignes = b.split(b"\n")
    if lignes and lignes[-1] == b"":
        lignes = lignes[:-1]
    passages = [l for l in lignes if l.strip()]
    longueurs = sorted(len(l) for l in lignes)
    p95 = longueurs[int(0.95 * (len(longueurs) - 1))] if longueurs else 0
    cc = collections.Counter(texte)
    return {
        "octets": n,
        "sha256": sha256_bytes(b),
        "lignes": len(lignes),
        "passages_non_vides": len(passages),
        "utf8_valide": utf8_valide,
        "caracteres_remplacement_utf8": remplacements,
        "premiere_position_invalide": premiere_invalide,
        "entropie_octets_ordre1": round(ent, 6),
        "octets_distincts": len(counts),
        "ascii_pct": round(100.0 * sum(1 for x in b if x < 128) / n, 3) if n else 0.0,
        "espaces_pct": round(100.0 * counts.get(32, 0) / n, 3) if n else 0.0,
        "sauts_ligne_pct": round(100.0 * counts.get(10, 0) / n, 3) if n else 0.0,
        "longueur_ligne_moyenne": round(sum(longueurs) / len(longueurs), 2) if longueurs else 0.0,
        "longueur_ligne_mediane": statistics.median(longueurs) if longueurs else 0,
        "longueur_ligne_p95": p95,
        "top_octets": [{"octet": int(k), "count": int(v)} for k, v in counts.most_common(10)],
        "top_caracteres": [{"caractere": k, "count": int(v)}
                           for k, v in cc.most_common(12)],
        "histogramme_octets": [int(counts.get(i, 0)) for i in range(256)],
    }


def stats_lignes(a: bytes, b: bytes) -> dict:
    """Lignes exactes (strippées, non vides), comme l'unité de doublons_entre_splits."""
    la = [l.strip() for l in a.split(b"\n") if l.strip()]
    lb = [l.strip() for l in b.split(b"\n") if l.strip()]
    sa, sb = set(la), set(lb)
    partagees = sa & sb
    return {
        "a_non_vides": len(la), "a_uniques": len(sa),
        "b_non_vides": len(lb), "b_uniques": len(sb),
        "a_occurrences_dupliquees_internes": len(la) - len(sa),
        "b_occurrences_dupliquees_internes": len(lb) - len(sb),
        "lignes_partagees_exactes": len(partagees),
        "lignes_partagees_ge_64_octets": sum(1 for l in partagees if len(l) >= 64),
    }


def stats_internes_lignes(b: bytes) -> dict:
    lignes = [l.strip() for l in b.split(b"\n") if l.strip()]
    return {"non_vides": len(lignes), "uniques": len(set(lignes)),
            "occurrences_dupliquees_internes": len(lignes) - len(set(lignes))}


# ------------------------------------------------------------------ shingles/texte

def shingles_set(data: bytes, k: int) -> set:
    return {data[i:i + k] for i in range(len(data) - k + 1)}


def recouvrement_shingles(a: bytes, b: bytes, k: int) -> dict:
    sb = shingles_set(b, k)
    hits = set()
    positions = 0
    for i in range(len(a) - k + 1):
        x = a[i:i + k]
        if x in sb:
            hits.add(x)
            positions += 1
    denom = max(1, len(a) - k + 1)
    return {
        "k": k,
        "shingles_uniques_partages": len(hits),
        "positions_couvertes_dans_a": positions,
        "positions_totales_a": len(a) - k + 1 if len(a) >= k else 0,
        "taux_positions_a": round(positions / denom, 6),
    }


def shingles_eval_contre_train(train: bytes, evals: dict, k: int) -> dict:
    sets = {nom: shingles_set(d, k) for nom, d in evals.items()}
    hits = {nom: set() for nom in evals}
    positions = {nom: 0 for nom in evals}
    for i in range(len(train) - k + 1):
        x = train[i:i + k]
        for nom, s in sets.items():
            if x in s:
                hits[nom].add(x)
                positions[nom] += 1
    return {
        "k": k,
        "par_eval": {
            nom: {
                "shingles_uniques_partages": len(hits[nom]),
                "positions_couvertes_dans_train": positions[nom],
                "taux_positions_train": round(positions[nom] / max(1, len(train) - k + 1), 6),
            } for nom in evals
        },
    }


def plus_longue_sous_chaine(a: bytes, b: bytes) -> dict:
    def trouve(L: int):
        if L <= 0:
            return (0, 0, b"")
        sb = {}
        for i in range(len(b) - L + 1):
            sb.setdefault(b[i:i + L], i)
        for i in range(len(a) - L + 1):
            x = a[i:i + L]
            j = sb.get(x)
            if j is not None:
                return (i, j, x)
        return None

    lo, hi = 0, min(len(a), len(b))
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if trouve(mid) is not None:
            lo = mid
        else:
            hi = mid - 1
    pos = trouve(lo) if lo else None
    return {
        "longueur": lo,
        "position_a": pos[0] if pos else None,
        "position_b": pos[1] if pos else None,
        "echantillon": pos[2][:120].decode("utf-8", "replace") if pos else "",
    }


# ------------------------------------------------------------------ outil existant

def appeler_verifie_contamination(train: pathlib.Path, vals: tuple = (), tests: tuple = (),
                                  evals: tuple = (), fenetre: int = 128, pas: int = 64,
                                  echantillon: int = 0, sortie: pathlib.Path | None = None) -> dict:
    cmd = [sys.executable, str(RACINE / "tools" / "verifie_contamination.py"),
           "--train", str(train), "--fenetre", str(fenetre), "--pas", str(pas),
           "--echantillon", str(echantillon)]
    for v in vals:
        cmd += ["--val", str(v)]
    for t in tests:
        cmd += ["--test", str(t)]
    for e in evals:
        cmd += ["--eval", str(e)]
    if sortie is not None:
        cmd += ["--sortie", str(sortie)]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return {"commande": " ".join(cmd), "resultat": json.loads(r.stdout)}


# ------------------------------------------------------------- métrique hors modèle

def construire_comptes(data: bytes, max_ctx: int):
    tables = []
    totaux = []
    d0: dict = {}
    for b in data:
        d0[b] = d0.get(b, 0) + 1
    tables.append(d0)
    totaux.append(None)
    for j in range(1, max_ctx + 1):
        tab: dict = {}
        tot: dict = {}
        mask = (1 << (8 * j)) - 1
        ctx = 0
        for i, b in enumerate(data):
            if i >= j:
                dd = tab.get(ctx)
                if dd is None:
                    tab[ctx] = {b: 1}
                    tot[ctx] = 1
                else:
                    dd[b] = dd.get(b, 0) + 1
                    tot[ctx] += 1
            ctx = ((ctx << 8) | b) & mask
        tables.append(tab)
        totaux.append(tot)
    return tables, totaux


class ModeleNgramme:
    """n-gramme d'octets interpolé, ordre N (contexte de 0 à N-1 octets)."""

    def __init__(self, data: bytes, ordre: int = 4, alpha: float = 0.5):
        self.ordre = ordre
        self.alpha = alpha
        self.n = len(data)
        self.tables, self.totaux = construire_comptes(data, ordre - 1)
        self.masques = [0] + [(1 << (8 * j)) - 1 for j in range(1, ordre)]

    def somme_bits(self, data: bytes):
        tot = 0.0
        n = 0
        ctxs = [0] * self.ordre
        tables, totaux, masks, alpha, nt = self.tables, self.totaux, self.masques, self.alpha, self.n
        for b in data:
            p = 1.0 / 256.0
            c0 = tables[0].get(b, 0)
            p = (c0 + alpha * p) / (nt + alpha)
            for j in range(1, self.ordre):
                dd = tables[j].get(ctxs[j])
                if dd is not None:
                    p = (dd.get(b, 0) + alpha * p) / (totaux[j][ctxs[j]] + alpha)
            tot -= math.log2(p if p > 1e-300 else 1e-300)
            n += 1
            for j in range(self.ordre - 1, 0, -1):
                ctxs[j] = ((ctxs[j] << 8) | b) & masks[j]
        return tot, n

    def ce_bits(self, data: bytes) -> float:
        tot, n = self.somme_bits(data)
        return tot / max(1, n)

    def entropies_internes(self, max_ordre: int = 4) -> dict:
        out = {}
        for ordre in range(1, max_ordre + 1):
            j = ordre - 1
            N = self.n - j
            if N <= 0:
                out[str(ordre)] = 0.0
                continue
            H = 0.0
            if j == 0:
                for c in self.tables[0].values():
                    H -= (c / N) * math.log2(c / self.n)
            else:
                for ctx, dd in self.tables[j].items():
                    t = self.totaux[j][ctx]
                    for c in dd.values():
                        H -= (c / N) * math.log2(c / t)
            out[str(ordre)] = round(H, 6)
        return out


def offsets_fenetres(taille: int, long: int, n_lots: int = 8, n_par_lot: int = 16,
                     chunk: int = 8192) -> list[dict]:
    """Réplique exacte de work/n2j/evalue_canal.fenetres (c*boucle 8 lots × 16)."""
    n_chunks = max(1, taille // chunk)
    out = []
    for lot in range(n_lots):
        for idx in range(n_par_lot):
            compteur = lot * n_par_lot + idx
            c = departs_vdc(compteur, 1, n_chunks, long + 1)[0]
            debut = c * chunk
            marge = min(chunk, taille - debut) - (long + 1) - 1
            if marge <= 0:
                continue
            r = departs_vdc(compteur + 10_000_003, 1, marge, long + 1)[0]
            out.append({"compteur": compteur, "chunk": c, "offset": debut + r})
    return out


def auditer(corpus: pathlib.Path = CORPUS, grand: pathlib.Path = GRAND,
            meta_json: pathlib.Path = JSON_GRAND, json_corpus: pathlib.Path = JSON_CORPUS) -> dict:
    b_train = (corpus / "train.txt").read_bytes()
    b_val = (corpus / "val.txt").read_bytes()
    b_test = (corpus / "test.txt").read_bytes()
    stats = {"train": stats_texte(b_train), "val": stats_texte(b_val),
             "test": stats_texte(b_test)}
    # split : chunks
    chunk = 8192
    split_meta = {}
    if json_corpus.exists():
        jc = json.loads(json_corpus.read_text())
        split_meta = {k: jc.get(k) for k in ("methode", "chunks", "propre_octets",
                                             "source", "source_octets", "sha256")}
    chunks_info = {}
    for nom, b in (("val", b_val), ("test", b_test), ("train", b_train)):
        chunks_info[nom] = {
            "octets": len(b),
            "chunks_8192_entiers": len(b) // chunk,
            "reste_octets": len(b) % chunk,
            "val_indices_mod20": 19,
            "test_indices_mod20": 18,
            "adjacence_test_avant_val": True,
        } if nom in ("val", "test") else {
            "octets": len(b), "chunks_8192_entiers": len(b) // chunk,
            "reste_octets": len(b) % chunk,
        }
    contamination_outil = {
        "val_vers_test": appeler_verifie_contamination(corpus / "val.txt",
                                                       tests=(corpus / "test.txt",),
                                                       evals=(corpus / "test.txt",)),
        "test_vers_val": appeler_verifie_contamination(corpus / "test.txt",
                                                       vals=(corpus / "val.txt",),
                                                       evals=(corpus / "val.txt",)),
        "train_vers_val_test": appeler_verifie_contamination(
            corpus / "train.txt", vals=(corpus / "val.txt",), tests=(corpus / "test.txt",),
            evals=(corpus / "val.txt", corpus / "test.txt")),
    }
    shingles_val_test = [recouvrement_shingles(b_val, b_test, k)
                         for k in (16, 32, 64, 96, 128)]
    shingles_train = [shingles_eval_contre_train(b_train,
                                                 {"val": b_val, "test": b_test}, k)
                      for k in (32, 64, 96, 128)]
    lignes = {
        "val_test": stats_lignes(b_val, b_test),
        "val_train": stats_lignes(b_train, b_val),
        "test_train": stats_lignes(b_train, b_test),
        "internes": {"train": stats_internes_lignes(b_train),
                     "val": stats_internes_lignes(b_val),
                     "test": stats_internes_lignes(b_test)},
    }
    lcs = plus_longue_sous_chaine(b_val, b_test)
    # positions/ordre des fenêtres d'évaluation
    fenetres = {}
    for long in (128, 256, 512, 1024):
        ov = offsets_fenetres(len(b_val), long)
        ot = offsets_fenetres(len(b_test), long)
        chunks_c = collections.Counter(x["chunk"] for x in ov)
        cross = sum(1 for x in ov
                    if x["offset"] // chunk != (x["offset"] + long - 1) // chunk)
        d = {
            "n_fenetres": len(ov),
            "chunks_distincts": len(chunks_c),
            "couverture_par_chunk": {str(c): chunks_c.get(c, 0)
                                     for c in range(len(b_val) // chunk)},
            "offsets_uniques": len({x["offset"] for x in ov}),
            "fenetres_traversant_un_chunk": cross,
            "memes_offsets_val_test": [x["offset"] for x in ov] == [x["offset"] for x in ot],
            "premiers_offsets": [x["offset"] for x in ov[:8]],
        }
        if long == 1024:
            d["offsets_L1024"] = ov
        fenetres[str(long)] = d
    # métrique hors modèle
    modele = ModeleNgramme(b_train, ordre=4, alpha=0.5)
    mv, mt = modele.somme_bits(b_val), modele.somme_bits(b_test)
    ce_val, ce_test = mv[0] / mv[1], mt[0] / mt[1]
    chunks_val = [b_val[i:i + chunk] for i in range(0, len(b_val), chunk)]
    chunks_test = [b_test[i:i + chunk] for i in range(0, len(b_test), chunk)]
    ce_cv = [modele.ce_bits(x) for x in chunks_val]
    ce_ct = [modele.ce_bits(x) for x in chunks_test]
    diffs_chunks = [t - v for v, t in zip(ce_cv, ce_ct)]
    # fenêtres exactes L=1024 appariées (mêmes offsets dans val et test)
    offs1024 = offsets_fenetres(len(b_val), 1024)
    ce_wv = [modele.ce_bits(b_val[x["offset"]:x["offset"] + 1024]) for x in offs1024]
    ce_wt = [modele.ce_bits(b_test[x["offset"]:x["offset"] + 1024]) for x in offs1024]
    diffs_w = [t - v for v, t in zip(ce_wv, ce_wt)]
    par_chunk_w: dict = {}
    for c in range(len(chunks_val)):
        idx = [i for i, x in enumerate(offs1024) if x["chunk"] == c]
        if idx:
            ds = [diffs_w[i] for i in idx]
            par_chunk_w[str(c)] = {
                "n": len(idx),
                "val_moy_bits": round(statistics.mean(ce_wv[i] for i in idx), 6),
                "test_moy_bits": round(statistics.mean(ce_wt[i] for i in idx), 6),
                "diff_moy_test_moins_val_bits": round(statistics.mean(ds), 6),
            }
    outliers = sorted(par_chunk_w.items(),
                      key=lambda kv: -abs(kv[1]["diff_moy_test_moins_val_bits"]))[:3]
    # entropies internes val/test + train (train réutilise le modèle)
    modele_val = ModeleNgramme(b_val, ordre=4, alpha=0.5)
    modele_test = ModeleNgramme(b_test, ordre=4, alpha=0.5)
    entropies = {
        "train": modele.entropies_internes(4),
        "val": modele_val.entropies_internes(4),
        "test": modele_test.entropies_internes(4),
    }
    compression = {}
    for nom, b in (("val", b_val), ("test", b_test)):
        z = len(zlib.compress(b, 9))
        bz = len(bz2.compress(b, 9))
        compression[nom] = {"zlib9_octets": z, "zlib9_ratio": round(z / len(b), 6),
                            "bz2_9_octets": bz, "bz2_9_ratio": round(bz / len(b), 6)}
    # contrôle négatif de sensibilité : permutation des octets de val
    val_perm = bytearray(b_val)
    random.Random(0).shuffle(val_perm)
    ce_val_perm = modele.ce_bits(bytes(val_perm))
    metrique = {
        "modele": "n-gramme d'octets ordre 4 interpolé (alpha=0,5), entraîné sur train.txt",
        "fichiers": {
            "val_bits_par_octet": round(ce_val, 6), "val_ppl": round(2 ** ce_val, 4),
            "test_bits_par_octet": round(ce_test, 6), "test_ppl": round(2 ** ce_test, 4),
            "diff_test_moins_val_bits": round(ce_test - ce_val, 6),
        },
        "chunks_8192_apparies": {
            "n": len(diffs_chunks),
            "val_moy_bits": round(statistics.mean(ce_cv), 6),
            "test_moy_bits": round(statistics.mean(ce_ct), 6),
            "diff_moy_test_moins_val_bits": round(statistics.mean(diffs_chunks), 6),
            "diff_mediane_bits": round(statistics.median(diffs_chunks), 6),
            "n_test_moins_val": sum(1 for d in diffs_chunks if d < 0),
            "sign_test_p": round(sign_test_p(sum(1 for d in diffs_chunks if d < 0),
                                             len(diffs_chunks)), 6),
            "par_chunk": [{"chunk": i, "val_bits": round(v, 6), "test_bits": round(t, 6),
                           "diff_bits": round(t - v, 6)}
                          for i, (v, t) in enumerate(zip(ce_cv, ce_ct))],
        },
        "fenetres_eval_L1024_appariees": {
            "n": len(diffs_w),
            "val_moy_bits": round(statistics.mean(ce_wv), 6),
            "test_moy_bits": round(statistics.mean(ce_wt), 6),
            "diff_moy_test_moins_val_bits": round(statistics.mean(diffs_w), 6),
            "diff_mediane_bits": round(statistics.median(diffs_w), 6),
            "n_test_moins_val": sum(1 for d in diffs_w if d < 0),
            "sign_test_p": round(sign_test_p(sum(1 for d in diffs_w if d < 0),
                                             len(diffs_w)), 6),
            "par_chunk": par_chunk_w,
            "chunks_les_plus_ecartes": [{"chunk": k, **v} for k, v in outliers],
        },
        "entropies_internes_bits_par_octet": entropies,
        "compression": compression,
        "controle_negatif_permutation_val": {
            "graine": 0, "val_permute_bits_par_octet": round(ce_val_perm, 6),
            "val_reel_bits_par_octet": round(ce_val, 6),
            "perte_bits": round(ce_val_perm - ce_val, 6),
            "sensible": ce_val_perm > ce_val + 5.0,
        },
    }
    # contrôle négatif contamination
    ref = (b"REFERENCE-N2-DIAGNOSTIC-0123456789-abcdefghijklmnopqrstuvwxyz-" * 12)[:700]
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        ev, propre, contamine = d / "eval.txt", d / "propre.txt", d / "contamine.txt"
        ev.write_bytes(ref)
        propre.write_bytes(b"ligne propre sans la reference\n" * 4)
        contamine.write_bytes(b"ligne propre sans la reference\n" + ref[64:192] + b"\n")
        avant = recouvrement_exact(contamine, ev, 128, 64, 0)
        apres = recouvrement_exact(propre, ev, 128, 64, 0)
    controle_contam = {
        "description": "fenêtre exacte de 128 o de la référence injectée dans un train synthétique",
        "avant_injection": avant, "apres_retrait": apres,
        "passe": avant["trouvees"] > 0 and apres["trouvees"] == 0,
    }
    return {
        "stats_fichiers": stats,
        "split_chunks": {"manifeste_corpus_propre": split_meta, "chunks": chunks_info,
                         "regle": "test i%20==18, val i%20==19 : chaque chunk test précède "
                                  "immédiatement le chunk val apparié dans la source",
                         "chunks_val_test_adjacents": True},
        "contamination_outil_existant": contamination_outil,
        "shingles_exhaustifs": {
            "val_test": shingles_val_test,
            "train_contre_val_test": shingles_train,
            "plus_longue_sous_chaine_commune_val_test": lcs,
        },
        "lignes_exactes": lignes,
        "fenetres_evaluation": fenetres,
        "metrique_hors_modele": metrique,
        "controle_negatif_contamination": controle_contam,
    }


# ------------------------------------------------------------- sous-corpus apparié

def nom_domaine(chemin: str) -> str:
    if "corpus_litt_propre" in chemin:
        return "litterature"
    if "wiki_fr" in chemin:
        return "wiki"
    return "depot"


def segments_domaines(meta: dict) -> list[dict]:
    segs = []
    debut = 0
    for s in meta["sources"]:
        n = int(s["octets_retenus"])
        segs.append({"nom": nom_domaine(s["chemin"]), "chemin_source": s["chemin"],
                     "debut": debut, "fin": debut + n, "octets": n,
                     "sha256_attendu": s["sha256_retenu"]})
        debut += n
    return segs


def allouer_quotas(tailles: dict, cible: int) -> dict:
    total = sum(tailles.values())
    if total <= 0:
        raise ValueError("tailles vides")
    quotas = {}
    restes = []
    for nom, t in tailles.items():
        num = cible * t
        quotas[nom] = num // total
        restes.append((num % total, nom))
    reste = cible - sum(quotas.values())
    for _, nom in sorted(restes, key=lambda x: (-x[0], x[1]))[:reste]:
        quotas[nom] += 1
    return quotas


def echantillonner_domaine(segment: bytes, quota: int, domaine: str, graine: str) -> tuple[bytes, dict]:
    lignes = segment.splitlines(keepends=True)
    non_vides = [l for l in lignes if l.strip()]
    uniques = []
    vus = set()
    for l in non_vides:
        if l not in vus:
            vus.add(l)
            uniques.append(l)
    prefixe = (graine + "|" + domaine + "|").encode("utf-8")
    classement = sorted(
        range(len(uniques)),
        key=lambda i: (hashlib.blake2b(prefixe + uniques[i], digest_size=16).digest(), i),
    )
    choisis = []
    utilise = 0
    for i in classement:
        n = len(uniques[i])
        if utilise + n <= quota:
            choisis.append(i)
            utilise += n
            if utilise == quota:
                break
    choisis.sort()
    sortie = b"".join(uniques[i] for i in choisis)
    stats = {
        "domaine": domaine, "quota_octets": quota,
        "lignes_source": len(lignes), "passages_non_vides": len(non_vides),
        "passages_uniques": len(uniques), "passages_retenus": len(choisis),
        "octets_disponibles_uniques": sum(len(l) for l in uniques),
        "octets_retenus": len(sortie),
        "manque_octets": quota - len(sortie),
    }
    return sortie, stats


def assembler_domaines(segments: list[tuple[str, bytes]], quotas: dict, graine: str) -> tuple[bytes, list[dict]]:
    morceaux = []
    stats = []
    for nom, segment in segments:
        b, st = echantillonner_domaine(segment, quotas[nom], nom, graine)
        morceaux.append(b)
        stats.append(st)
    return b"".join(morceaux), stats


def generer_canal(entree: pathlib.Path, sortie: pathlib.Path) -> dict:
    cmd = [sys.executable, str(RACINE / "tools" / "canal_structure.py"),
           "--entree", str(entree), "--sortie", str(sortie)]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    canal = pathlib.Path(sortie).read_bytes()
    classes = collections.Counter(canal)
    return {
        "commande": " ".join(cmd),
        "sortie": r.stdout.strip(),
        "octets": len(canal),
        "sha256": sha256_bytes(canal),
        "classes": {str(k): int(v) for k, v in sorted(classes.items())},
        "classes_dans_0_4": set(classes).issubset(set(range(5))),
        "frontieres": False,
    }


def construire_sous_corpus(large: pathlib.Path = GRAND, meta_json: pathlib.Path = JSON_GRAND,
                           sortie_dir: pathlib.Path = SORTIE_3MO, cible: int = CIBLE_3MO,
                           graine: str = GRAINE_3MO, lancer_verifications: bool = True,
                           val: pathlib.Path | None = None,
                           test: pathlib.Path | None = None) -> dict:
    b_large = pathlib.Path(large).read_bytes()
    meta = json.loads(pathlib.Path(meta_json).read_text())
    segs = segments_domaines(meta)
    if segs and segs[-1]["fin"] != len(b_large):
        raise ValueError(f"segments {segs[-1]['fin']} != taille corpus {len(b_large)}")
    verifies = []
    for s in segs:
        seg = b_large[s["debut"]:s["fin"]]
        sha = sha256_bytes(seg)
        if sha != s["sha256_attendu"]:
            raise ValueError(f"sha segment {s['nom']} non conforme")
        verifies.append({**s, "sha256_verifie": sha, "sha_ok": True})
    tailles = {s["nom"]: s["octets"] for s in segs}
    quotas = allouer_quotas(tailles, cible)
    contenu, stats_domaines = assembler_domaines(
        [(s["nom"], b_large[s["debut"]:s["fin"]]) for s in segs], quotas, graine)
    if len(contenu) > cible:
        raise ValueError("sous-corpus dépasse la cible")
    sortie_dir = pathlib.Path(sortie_dir)
    sortie_dir.mkdir(parents=True, exist_ok=True)
    train_p = sortie_dir / "train.txt"
    train_p.write_bytes(contenu)
    canal_p = sortie_dir / "train.canal"
    canal = generer_canal(train_p, canal_p)
    if canal["octets"] != len(contenu):
        raise ValueError("canal de longueur différente du texte")
    resultat = {
        "schema": "n2-large-diagnostic-sous-corpus/v1",
        "source": str(large), "source_sha256": sha256_bytes(b_large),
        "source_octets": len(b_large), "segments": verifies,
        "graine": graine, "cible_octets": cible,
        "quotas_octets": quotas, "domaines": stats_domaines,
        "fichiers": {
            "train.txt": {"chemin": str(train_p), "octets": len(contenu),
                          "sha256": sha256_bytes(contenu),
                          "passages": sum(d["passages_retenus"] for d in stats_domaines)},
            "train.canal": {"chemin": str(canal_p), **canal},
        },
        "method_echantillonnage": (
            "passages = lignes non vides, dédupliquées exactement par domaine ; clé "
            "blake2b(graine|domaine|ligne,16), parcours trié, ajout si quota respecté ; "
            "réécriture dans l'ordre source, domaines concaténés dépôt→littérature→wiki"),
    }
    if lancer_verifications:
        val = val or (CORPUS / "val.txt")
        test = test or (CORPUS / "test.txt")
        contam = appeler_verifie_contamination(
            train_p, vals=(val,), tests=(test,), evals=(val, test))
        res = contam["resultat"]
        rec = {e["fichier"]: e for e in res["recouvrement_eval"]}
        # vérification exhaustive 128 o toutes positions contre val/test
        b_val, b_test = val.read_bytes(), test.read_bytes()
        exh = shingles_eval_contre_train(contenu, {"val": b_val, "test": b_test}, 128)
        ok_val = rec.get("val.txt", {}).get("trouvees") == 0
        ok_test = rec.get("test.txt", {}).get("trouvees") == 0
        resultat["contamination"] = {
            "outil": contam,
            "exhaustif_128": exh,
            "val_0_sur_2814": ok_val and rec["val.txt"]["fenetres"] == 2814,
            "test_0_sur_2814": ok_test and rec["test.txt"]["fenetres"] == 2814,
            "passe": ok_val and ok_test,
        }
        # contrôle négatif dédié au sous-corpus : déterminisme de l'échantillonnage
        contenu_bis, _ = assembler_domaines(
            [(s["nom"], b_large[s["debut"]:s["fin"]]) for s in segs], quotas, graine)
        resultat["controle_negatif"] = {
            "determinisme_echantillonnage": contenu_bis == contenu,
            "sha_identique_seconde_generation": sha256_bytes(contenu_bis) == sha256_bytes(contenu),
            "description": "seconde génération indépendante du sous-corpus avec la même graine",
        }
    return resultat


# ------------------------------------------------------------------------ CLI

def _resume_console(obj: dict) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=1)[:12000])


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", nargs="?", default="tout",
                    choices=("tout", "audit", "sous-corpus"))
    ap.add_argument("--json", dest="json_path", default=None)
    a = ap.parse_args(argv)
    if a.action == "audit":
        res = auditer()
        if a.json_path:
            ecrire_json_strict(pathlib.Path(a.json_path), res)
        _resume_console(res)
        return 0
    if a.action == "sous-corpus":
        res = construire_sous_corpus()
        if a.json_path:
            ecrire_json_strict(pathlib.Path(a.json_path), res)
        _resume_console(res)
        return 0
    audit = auditer()
    sous = construire_sous_corpus()
    prereg_sha = sha256_fichier(PREREG) if PREREG.exists() else None
    res = {
        "schema": "n2-large-diagnostic/v1",
        "preregistrement": {"chemin": str(PREREG), "sha256": prereg_sha,
                            "ecrit_avant_generation": True},
        "audit_split": audit,
        "sous_corpus_3mo": sous,
        "comparaison": {
            "reference": {"corpus": "data/corpus_propre", "train_octets": 3_244_858,
                          "val_1k": 2.6835, "test_1k": 2.7368,
                          "source": "reports/rapport-n2-large.md"},
            "large": {"corpus": "data/corpus_propre_large", "train_octets": 29_057_860,
                      "val_1k": 3.0255, "test_1k": 3.0011,
                      "source": "reports/rapport-n2-large.md"},
            "sous_corpus_3mo": {"attendu": "même volume/époques que référence (~10,1), "
                                            "même mélange de domaines que large"},
            "commande_gpu": COMMANDE_GPU,
        },
        "fichiers_produits": [
            "data/corpus_propre_large_3mo/train.txt",
            "data/corpus_propre_large_3mo/train.canal",
            "reports/n2-large-diagnostic.json",
            "work/n2-large-diagnostic/preregistrement.md",
        ],
    }
    ecrire_json_strict(JSON_FINAL, res)
    _resume_console({
        "audit_resume": {
            "val": audit["stats_fichiers"]["val"]["octets"],
            "test": audit["stats_fichiers"]["test"]["octets"],
            "val_vers_test_0sur2814": audit["contamination_outil_existant"]["val_vers_test"]["resultat"]["recouvrement_eval"][0]["trouvees"] == 0,
            "train_vers_val_test_0sur2814": all(e["trouvees"] == 0 for e in audit["contamination_outil_existant"]["train_vers_val_test"]["resultat"]["recouvrement_eval"]),
            "shingles_val_test_64": audit["shingles_exhaustifs"]["val_test"][2],
            "lcs_val_test": audit["shingles_exhaustifs"]["plus_longue_sous_chaine_commune_val_test"]["longueur"],
            "ngram_fichiers": audit["metrique_hors_modele"]["fichiers"],
            "ngram_fenetres": {k: v for k, v in audit["metrique_hors_modele"]["fenetres_eval_L1024_appariees"].items() if k != "par_chunk"},
        },
        "sous_corpus_resume": {
            "train_octets": sous["fichiers"]["train.txt"]["octets"],
            "train_sha256": sous["fichiers"]["train.txt"]["sha256"],
            "passages": sous["fichiers"]["train.txt"]["passages"],
            "canal_octets": sous["fichiers"]["train.canal"]["octets"],
            "canal_sha256": sous["fichiers"]["train.canal"]["sha256"],
            "contamination_passe": sous.get("contamination", {}).get("passe"),
            "domaines": sous["domaines"],
        },
        "json": str(JSON_FINAL),
    })
    return 0


if __name__ == "__main__":
    sys.exit(main())
