#!/usr/bin/env python3
"""sonde_atomes_qwen.py — l'état d'un modèle de 3B contient-il les 14 atomes V14 ?

POURQUOI. N6.2 a mesuré, sur le natif de 11 M (`mix1024-60k`), que `z` (moyenne des états cachés)
ne décode pas linéairement les atomes V14 : R² −0,045 (nul −0,115, p 0,067) sur le texte vu,
−0,099 (p 0,334) à travers la traduction. La question restait ouverte : est-ce le *modèle* (trop
petit, 34 M), la *lecture* (`z`), ou la *cible* ? On refait la même sonde sur un modèle de 3B,
en sondant **plusieurs couches** et **deux cibles** (14 atomes, 7 dhātu agrégés).

LE DISPOSITIF (identique à `tools/sonde_atomes.py`, dont tout le banc est importé) :
  - 30 articles de la DUDH (`data/udhr/articles.jsonl`) ;
  - **source** = texte français (sonde B) ou anglais (sonde A), fenêtre 192 octets ;
  - **cible** = signature V14 du texte **anglais** du même article, par le décomposeur à graphe
    de Panini (7 542 mots, défaut MWE contourné — voir `charger_decomposeur`) ;
  - **lecture** = `z`, moyenne des états cachés sur les positions hors padding, à chaque couche
    demandée (défaut 0 6 12 18 24 30 36) ; second reading = état du dernier token ;
  - **régression** = ridge LOO (λ = 10) sur les 6 premières ACP de `z` ;
  - **inférence** = 1 000 permutations des lignes de la cible (nul du banc, pas une formule).

DEUX CIBLES :
  - `14_atomes` : comme N6.2 ;
  - `7_dhatu`   : les 14 atomes agrégés par la table `MAPPING` de `tools/dhatu_v14.py` (cible plus
                  grossière, donc plus de puissance à n = 30).

DEUX SONDES :
  A. `z(EN) → v14(EN)` : le modèle lit-il les atomes du texte qu'il voit ? (contrôle lexical)
  B. `z(FR) → v14(EN)` : les atomes traversent-ils la traduction ? (la question d'universalité)

CONTRÔLES. Autotest du banc (signal synthétique ≈ +0,9 ; cible aléatoire p > 0,05), permutation
des cibles (dans chaque sonde), et **décalage** : la sonde A refaite avec la cible de l'article
i+1 (circulaire) — elle doit tomber au niveau du nul.

SORTIE. `reports/sonde-atomes-3b.json`, un tableau markdown sur stdout, et les matrices `z` en
`.npy` sous `work/sonde-3b/` pour réanalyse.

USAGE.
  CUDA_VISIBLE_DEVICES=1 python3 tools/sonde_atomes_qwen.py --autotest
  CUDA_VISIBLE_DEVICES=1 python3 tools/sonde_atomes_qwen.py \
      --modele /home/stephane/IA/cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1 \
      --articles 30 --fenetre 192 --couches 0 6 12 18 24 30 36 --permutations 1000 \
      --json reports/sonde-atomes-3b.json --sauver-etats work/sonde-3b/
"""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import pathlib
import sys
import time

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import DHATUS, MAPPING  # noqa: E402  (table du pont, déclarée a priori)
from tools.sonde_atomes import (  # noqa: E402  (banc importé, jamais modifié)
    ATOMES,
    autotest as autotest_banc,
    charger_decomposeur,
    fenetre,
    reduire,
    ridge_loo_r2,
    signature_v14,
    standardiser,
)

MODELE_DEFAUT = str(
    pathlib.Path("/home/stephane/IA/cache/huggingface/hub")
    / "models--Qwen--Qwen2.5-3B-Instruct"
    / "snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1"
)
COUCHES_DEFAUT = [0, 6, 12, 18, 24, 30, 36]
LECTURES = ["moyenne", "dernier_token"]


# --------------------------------------------------------------------------- cible 7 dhātu

def cible_7_dhatu(Y14: np.ndarray) -> np.ndarray:
    """Agrège les 14 atomes en 7 dhātu par la table MAPPING de tools/dhatu_v14.py.

    L'agrégation est une somme : la partition est complète et chaque atome va à un seul dhātu
    (vérifié à l'import par `autotest` de dhatu_v14 ; on le revérifie dans `--autotest`).
    """
    assert set(MAPPING) == set(ATOMES), "MAPPING ne couvre pas les 14 atomes"
    M = np.zeros((len(ATOMES), len(DHATUS)), dtype=np.float64)
    for i, atome in enumerate(ATOMES):
        M[i, DHATUS.index(MAPPING[atome])] = 1.0
    return Y14 @ M


# --------------------------------------------------------------------------- la sonde

def sonde(X: np.ndarray, Y: np.ndarray, lam: float, permutations: int, graine: int,
          k: int, cle_r2: str, noms: list[str]) -> dict:
    """Ridge LOO sur les k premières ACP de X ; nul par permutation des lignes de Y.

    Même mathématique que `tools.sonde_atomes.sonde` (importée pièce à pièce), mais le nom des
    composantes de la cible est paramétré (atomes ou dhātu).
    """
    Xs, part = reduire(X, k)
    Xs = standardiser(Xs)
    Yc = Y - Y.mean(0)
    r2 = ridge_loo_r2(Xs, Yc, lam)
    valides = ~np.isnan(r2)
    observe = float(np.nanmean(r2))
    rng = np.random.default_rng(graine)
    nul = np.empty(permutations)
    for j in range(permutations):
        Yp = Yc[rng.permutation(len(Yc))]
        nul[j] = float(np.nanmean(ridge_loo_r2(Xs, Yp, lam)))
    p = (1 + int((nul >= observe).sum())) / (1 + permutations)
    return {
        "r2_moyen": round(observe, 4),
        # la moyenne est tirée vers le bas par les cibles de variance quasi nulle (≍, ≡, ↗, λ) ;
        # la médiane est le résumé robuste, et la cible 7 dhātu n'a pas ce défaut.
        "r2_median": round(float(np.nanmedian(r2)), 4),
        "nul_moyen": round(float(nul.mean()), 4),
        "nul_ecart": round(float(nul.std()), 4),
        "nul_q95": round(float(np.quantile(nul, 0.95)), 4),
        "p": round(p, 4),
        "composantes": int(Xs.shape[1]),
        "variance_expliquee": round(part, 4),
        "atomes_valides": int(valides.sum()),
        "permutations": permutations,
        "graine": graine,
        cle_r2: {nom: (round(float(v), 4) if not np.isnan(v) else None)
                 for nom, v in zip(noms, r2)},
    }


def sonde_compacte(X: np.ndarray, Y: np.ndarray, lam: float, permutations: int,
                   graine: int, k: int) -> dict:
    s = sonde(X, Y, lam, permutations, graine, k, "r2_par_cible", [])
    s.pop("r2_par_cible", None)
    return s


def sensibilite(Z: dict, cibles: dict, couches: list[int]) -> dict:
    """Le résultat survit-il au choix de k et de λ ? Estimations ponctuelles, sans permutation."""
    ks, lams = (4, 6, 8), (1.0, 10.0, 100.0)
    resultats = []
    for cible_nom, (Y, _, _) in cibles.items():
        Yc = Y - Y.mean(0)
        for c in couches:
            for nom, iso in (("A", "eng"), ("B", "fra")):
                for k in ks:
                    Xs, part = reduire(Z[iso][c]["moyenne"], k)
                    Xs = standardiser(Xs)
                    for lam in lams:
                        r2 = ridge_loo_r2(Xs, Yc, lam)
                        resultats.append({
                            "cible": cible_nom, "couche": c, "sonde": nom, "k": k,
                            "lambda": lam,
                            "r2_moyen": round(float(np.nanmean(r2)), 4),
                            "variance_expliquee": round(part, 4)})
    return {"lecture": "moyenne", "couches": couches, "k": list(ks), "lambda": list(lams),
            "note": "estimations ponctuelles, sans permutation ; λ de référence = 10",
            "resultats": resultats}


# --------------------------------------------------------------------------- le modèle

class Modele:
    """Qwen2.5-3B-Instruct : états cachés de plusieurs couches, en bf16, sur cuda:0."""

    def __init__(self, chemin: str, couches: list[int]):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        self.torch = torch
        self.chemin = chemin
        self.couches = couches
        self.tok = AutoTokenizer.from_pretrained(chemin, local_files_only=True)
        self.mod = AutoModelForCausalLM.from_pretrained(
            chemin, local_files_only=True, torch_dtype=torch.bfloat16, device_map="cuda:0")
        self.mod.eval()
        cfg = self.mod.config
        self.config = {
            "nom": "Qwen2.5-3B-Instruct",
            "chemin": chemin,
            "couches_totales": int(cfg.num_hidden_layers),
            "hidden": int(cfg.hidden_size),
            "vocabulaire": int(cfg.vocab_size),
            "dtype": "bfloat16",
            "device": str(next(self.mod.parameters()).device),
            "parametres_milliards": round(
                sum(p.numel() for p in self.mod.parameters()) / 1e9, 3),
        }
        self.config["etats_caches_rendus_par_forward"] = int(cfg.num_hidden_layers) + 1

    def etats(self, texte: str) -> tuple[dict, dict]:
        """Rend {couche: {'moyenne', 'dernier_token'}} et les longueurs (tokens, octets)."""
        torch = self.torch
        b = self.tok(texte, return_tensors="pt", truncation=True, max_length=512)
        b = {k: v.to("cuda:0") for k, v in b.items()}
        with torch.no_grad():
            o = self.mod(**b, output_hidden_states=True)
        masque = b["attention_mask"][0].float()
        n = int(masque.sum())
        assert o.hidden_states[0].shape[1] == n and len(o.hidden_states) == self.config[
            "etats_caches_rendus_par_forward"], "états cachés inattendus"
        res = {}
        for couche in self.couches:
            h = o.hidden_states[couche][0].float()  # [T, hidden]
            moyenne = (h * masque[:, None]).sum(0) / n
            res[couche] = {
                "moyenne": moyenne.cpu().numpy().astype(np.float32),
                "dernier_token": h[n - 1].cpu().numpy().astype(np.float32),
            }
        return res, {"tokens": n, "octets": len(texte.encode("utf-8"))}


# --------------------------------------------------------------------------- contrôles

def controle_banc(permutations: int) -> dict:
    """L'autotest de tools/sonde_atomes.py : signal synthétique placé dans le sous-espace sondé."""
    tampon = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(tampon):
        code = autotest_banc(permutations)
    # mêmes nombres, en structuré (même construction, mêmes graines que l'autotest importé)
    rng = np.random.default_rng(0)
    X = rng.normal(size=(30, 384))
    _, _, Vt = np.linalg.svd(standardiser(X), full_matrices=False)
    C = rng.normal(size=(6, 14))
    Y_signal = (standardiser(X) @ Vt[:6].T) @ C + 0.1 * rng.normal(size=(30, 14))
    Y_bruit = rng.normal(size=(30, 14))
    signal = sonde_compacte(X, Y_signal, 10.0, permutations, 0, 6)
    bruit = sonde_compacte(X, Y_bruit, 10.0, permutations, 1, 6)
    return {
        "code": int(code),
        "ligne": tampon.getvalue().strip(),
        "signal": signal,
        "bruit": bruit,
        "attendu": {"signal_r2_min": 0.8, "signal_p_max": 0.05, "bruit_p_min": 0.05},
        "ok": bool(code == 0 and signal["r2_moyen"] >= 0.8 and signal["p"] <= 0.05
                   and bruit["p"] > 0.05),
        "duree_s": round(time.time() - t0, 2),
    }


def verifier_agregation() -> dict:
    """La cible 7 dhātu est-elle une partition complète et exacte des 14 atomes ?"""
    rng = np.random.default_rng(7)
    Y14 = rng.random((3, 14))
    Y7 = cible_7_dhatu(Y14)
    ok_partition = bool((Y7.sum(1) - Y14.sum(1) < 1e-12).all())
    ok_forme = Y7.shape == (3, len(DHATUS))
    return {"ok": bool(ok_partition and ok_forme),
            "partition_complete": ok_partition, "forme": list(Y7.shape),
            "groupes": {d: [a for a in ATOMES if MAPPING[a] == d] for d in DHATUS}}


# --------------------------------------------------------------------------- principal

def lire_articles(n: int) -> tuple[list[int], dict, dict]:
    textes = {"fra": {}, "eng": {}}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") in textes and isinstance(d.get("art"), int) and 1 <= d["art"] <= n:
            textes[d["iso3"]][d["art"]] = d["texte"]
    arts = sorted(set(textes["fra"]) & set(textes["eng"]))
    return arts, textes["fra"], textes["eng"]


def principal(a) -> int:
    import torch
    import transformers

    t0 = time.time()
    arts, fr, en = lire_articles(a.articles)
    if len(arts) < a.articles:
        print(f"[sonde-3b] attention : {len(arts)} articles appariés sur {a.articles} demandés",
              file=sys.stderr)
    decomp = charger_decomposeur()

    Y14, Y7, textes_mesures = [], [], []
    for art in arts:
        ef = fenetre(en[art], a.fenetre)
        ff = fenetre(fr[art], a.fenetre)
        Y14.append(signature_v14(decomp, ef))
        Y7.append(cible_7_dhatu(Y14[-1]))
        textes_mesures.append({"art": art, "en": ef, "fr": ff})
    Y14, Y7 = np.array(Y14), np.array(Y7)
    cibles = {"14_atomes": (Y14, ATOMES, "r2_par_atome"),
              "7_dhatu": (Y7, DHATUS, "r2_par_dhatu")}

    print(f"[sonde-3b] {len(arts)} articles · {a.fenetre} octets · cible EN · "
          f"{a.permutations} permutations · couches {a.couches}", file=sys.stderr, flush=True)
    modele = Modele(a.modele, a.couches)
    print(f"[sonde-3b] modèle chargé en {time.time() - t0:.1f}s · "
          f"{modele.config['parametres_milliards']} G · {modele.config['device']}",
          file=sys.stderr, flush=True)

    z = {"eng": {c: {lec: [] for lec in LECTURES} for c in a.couches},
         "fra": {c: {lec: [] for lec in LECTURES} for c in a.couches}}
    longueurs = {iso: [] for iso in ("eng", "fra")}
    for i, art in enumerate(arts):
        for iso, texte in (("eng", textes_mesures[i]["en"]), ("fra", textes_mesures[i]["fr"])):
            etats, lon = modele.etats(texte)
            longueurs[iso].append(lon)
            for c in a.couches:
                for lec in LECTURES:
                    z[iso][c][lec].append(etats[c][lec])
        print(f"[sonde-3b] art {art:2d} · EN {longueurs['eng'][-1]['tokens']:3d} tok · "
              f"FR {longueurs['fra'][-1]['tokens']:3d} tok", file=sys.stderr, flush=True)

    Z = {iso: {c: {lec: np.array(z[iso][c][lec], dtype=np.float32) for lec in LECTURES}
               for c in a.couches} for iso in ("eng", "fra")}
    duree_inference = time.time() - t0

    # ---- les sondes, couche par couche
    courbe, decalages = [], {}
    for cible_nom, (Y, noms, cle_r2) in cibles.items():
        for lec in LECTURES:
            for c in a.couches:
                i0 = 10 * c
                A = sonde(Z["eng"][c][lec], Y, a.lam, a.permutations, i0, a.composantes,
                          cle_r2, noms)
                B = sonde(Z["fra"][c][lec], Y, a.lam, a.permutations, i0 + 1, a.composantes,
                          cle_r2, noms)
                # contrôle de décalage : la cible de l'article i+1 pour l'état de l'article i
                Yd = np.roll(Y, -1, axis=0)
                Ad = sonde_compacte(Z["eng"][c][lec], Yd, a.lam, a.permutations, i0 + 2,
                                    a.composantes)
                Bd = sonde_compacte(Z["fra"][c][lec], Yd, a.lam, a.permutations, i0 + 3,
                                    a.composantes)
                for nom, s in (("A", A), ("B", B)):
                    courbe.append({"couche": c, "lecture": lec, "cible": cible_nom,
                                   "sonde": nom, **s})
                decalages.setdefault(cible_nom, []).append(
                    {"couche": c, "lecture": lec,
                     "A_decale": Ad, "B_decale": Bd})
                print(f"[sonde-3b] {cible_nom:9s} {lec:13s} couche {c:2d} · "
                      f"A R² {A['r2_moyen']:+.3f} p {A['p']:.3f} | "
                      f"B R² {B['r2_moyen']:+.3f} p {B['p']:.3f}",
                      file=sys.stderr, flush=True)

    # ---- résumé : meilleure couche de chaque sonde (sélection déclarée, non corrigée)
    resume = {}
    for cible_nom in cibles:
        for lec in LECTURES:
            for nom in ("A", "B"):
                recs = [r for r in courbe if r["cible"] == cible_nom
                        and r["lecture"] == lec and r["sonde"] == nom]
                meilleur = max(recs, key=lambda r: r["r2_moyen"])
                resume[f"{cible_nom}|{lec}|{nom}"] = {
                    "couche": meilleur["couche"], "r2_moyen": meilleur["r2_moyen"],
                    "nul_moyen": meilleur["nul_moyen"], "p": meilleur["p"]}

    # ---- contrôles
    print("[sonde-3b] autotest du banc…", file=sys.stderr, flush=True)
    banc = controle_banc(a.permutations)
    agregation = verifier_agregation()
    couches_sens = [c for c in (12, 30) if c in a.couches] or a.couches[:2]
    sens = sensibilite(Z, cibles, couches_sens)

    # ---- sauvegarde des états
    if a.sauver_etats:
        dossier = pathlib.Path(a.sauver_etats)
        dossier.mkdir(parents=True, exist_ok=True)
        np.save(dossier / "Y14_atomes.npy", Y14)
        np.save(dossier / "Y7_dhatu.npy", Y7)
        for iso in ("eng", "fra"):
            for c in a.couches:
                for lec in LECTURES:
                    np.save(dossier / f"z_{iso}_{lec}_couche{c:02d}.npy", Z[iso][c][lec])
        manifeste = {
            "modele": modele.config, "couches": a.couches, "lectures": LECTURES,
            "articles": arts, "fenetre_octets": a.fenetre,
            "longueurs": longueurs,
            "fichiers": sorted(p.name for p in dossier.glob("*.npy")),
            "textes_mesures": textes_mesures,
        }
        (dossier / "manifeste.json").write_text(
            json.dumps(manifeste, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- JSON
    res = {
        "schema": "drave.sonde-atomes-3b", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": modele.config,
        "logiciel": {"python": sys.version.split()[0], "torch": torch.__version__,
                     "transformers": transformers.__version__,
                     "numpy": np.__version__},
        "dispositif": {
            "source_modele": "fra (B), eng (A)", "cible": "v14 du texte eng (décomposeur à graphe)",
            "lecture": "moyenne des états cachés hors padding ; second reading = dernier token",
            "fenetre_octets": a.fenetre, "articles": arts, "n_articles": len(arts),
            "couches": a.couches, "lectures": LECTURES,
            "lambda_ridge": a.lam, "composantes_acp": a.composantes,
            "permutations": a.permutations,
            "graines": "10*couche + {0:A, 1:B, 2:A_decale, 3:B_decale}",
            "decoupage": f"fenêtre = {a.fenetre} premiers octets, coupée au dernier espace",
            "tokenisation": "texte brut, sans gabarit de conversation, add_special_tokens par défaut",
            "cible_decalee": "cible de l'article i+1 (circulaire : le dernier reçoit le premier)",
            "table_7_dhatu": "MAPPING de tools/dhatu_v14.py (a priori, jamais ajustée)",
            "sauver_etats": a.sauver_etats or None,
        },
        "cible": {
            "articles_cibles_non_nulles": int((Y14.sum(1) > 0).sum()),
            "moyenne_14_atomes": {s: round(float(v), 4) for s, v in zip(ATOMES, Y14.mean(0))},
            "moyenne_7_dhatu": {d: round(float(v), 4) for d, v in zip(DHATUS, Y7.mean(0))},
            "variance_14_atomes": {s: round(float(v), 8) for s, v in zip(ATOMES, Y14.var(0))},
            "variance_7_dhatu": {d: round(float(v), 8) for d, v in zip(DHATUS, Y7.var(0))},
            "atomes_quasi_constants": [s for s, v in zip(ATOMES, Y14.var(0)) if v < 1e-5],
            "dhatu_groupes": agregation["groupes"],
        },
        "resume": resume,
        "courbe": courbe,
        "sensibilite": sens,
        "controles": {"autotest_banc": banc, "agregation": agregation,
                      "decale": decalages},
        "duree_s": {"inference": round(duree_inference, 1),
                    "total": round(time.time() - t0, 1)},
    }
    chemin_json = pathlib.Path(a.json)
    chemin_json.parent.mkdir(parents=True, exist_ok=True)
    chemin_json.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- tableau markdown
    print("\n### Sonde A — z(EN) → v14(EN)\n")
    print("| couche | lecture | cible | R² moyen | nul moyen | p | ACP | var. expl. | valides |")
    print("|---:|---|---|---:|---:|---:|---:|---:|---:|")
    for r in courbe:
        if r["sonde"] != "A":
            continue
        print(f"| {r['couche']} | {r['lecture']} | {r['cible']} | {r['r2_moyen']:+.4f} | "
              f"{r['nul_moyen']:+.4f} | {r['p']:.3f} | {r['composantes']} | "
              f"{r['variance_expliquee']:.2f} | {r['atomes_valides']} |")
    print("\n### Sonde B — z(FR) → v14(EN)\n")
    print("| couche | lecture | cible | R² moyen | nul moyen | p | ACP | var. expl. | valides |")
    print("|---:|---|---|---:|---:|---:|---:|---:|---:|")
    for r in courbe:
        if r["sonde"] != "B":
            continue
        print(f"| {r['couche']} | {r['lecture']} | {r['cible']} | {r['r2_moyen']:+.4f} | "
              f"{r['nul_moyen']:+.4f} | {r['p']:.3f} | {r['composantes']} | "
              f"{r['variance_expliquee']:.2f} | {r['atomes_valides']} |")
    print("\n### Décalage (contrôle négatif, cible de l'article i+1)\n")
    print("| couche | lecture | cible | A déc. R² | A déc. p | B déc. R² | B déc. p |")
    print("|---:|---|---|---:|---:|---:|---:|")
    for cible_nom, recs in decalages.items():
        for d in recs:
            print(f"| {d['couche']} | {d['lecture']} | {cible_nom} | "
                  f"{d['A_decale']['r2_moyen']:+.4f} | {d['A_decale']['p']:.3f} | "
                  f"{d['B_decale']['r2_moyen']:+.4f} | {d['B_decale']['p']:.3f} |")
    print(f"\nAutotest du banc : {banc['ligne']}")
    print(f"\nJSON : {a.json}" + (f" · états : {a.sauver_etats}" if a.sauver_etats else ""))
    return 0 if banc["ok"] and agregation["ok"] else 1


def autotest() -> int:
    """Contrôle du banc (importé) + contrôle de l'agrégation 14 → 7."""
    code = autotest_banc(1000)
    agr = verifier_agregation()
    print(f"agrégation 14 atomes → 7 dhātu : {'✅' if agr['ok'] else '❌'} "
          f"(partition complète : {agr['partition_complete']}, forme {agr['forme']})")
    print("groupes : " + ", ".join(f"{d}:{len(v)}" for d, v in agr["groupes"].items()))
    return 0 if (code == 0 and agr["ok"]) else 1


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Les 14 atomes V14 sont-ils dans l'état caché de Qwen2.5-3B-Instruct ?")
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--articles", type=int, default=30)
    ap.add_argument("--fenetre", type=int, default=192)
    ap.add_argument("--couches", type=int, nargs="+", default=COUCHES_DEFAUT)
    ap.add_argument("--permutations", type=int, default=1000)
    ap.add_argument("--composantes", type=int, default=6)
    ap.add_argument("--lam", type=float, default=10.0)
    ap.add_argument("--json", default=str(RACINE / "reports/sonde-atomes-3b.json"))
    ap.add_argument("--sauver-etats", default="",
                    help="dossier des matrices z en .npy (ex. work/sonde-3b/)")
    ap.add_argument("--autotest", action="store_true",
                    help="contrôle positif et négatif du banc, puis sortie")
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    return principal(a)


if __name__ == "__main__":
    sys.exit(main())
