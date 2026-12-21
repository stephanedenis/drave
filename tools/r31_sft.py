#!/usr/bin/env python3
"""r31_sft.py — SFT natif et évaluation R31 (jeux bornés / difficiles).

Outil autonome pour entraîner et évaluer un `NativeModel` (ex. q28) sur les
JSONL R31 (champs `instruction`, `entree`, `sortie`/`cible`, `citation`, `split`).
Aucun fichier existant n'est modifié ; les critères sont pré-enregistrés dans
`work/r31-sft/preregistrement.md` avant tout run GPU.

Format exact (octets UTF-8, modèle en octets) :
  prompt = b"Q: " + instruction + b"\\n" + entree + b"\\nR:"
  cible  = b" " + sortie + b"\\n"   (espace initial après R:, saut de ligne final)
La perte est calculée uniquement sur la cible (prompt masqué à -100), y compris
l'espace initial et le `\\n` final qui apprend l'arrêt. `maxlen` vaut 2048 par
défaut (q28 a `max_pos=2048`) et ne peut pas dépasser `max_pos`. Si le prompt
dépasse le budget `maxlen - len(cible)`, il est tronqué en conservant la moitié
tête et la moitié queue (instruction + fin du contexte/question) ; la cible
n'est pas tronquée pour maxlen >= 2048 (105 octets max observés).

Évaluation : génération greedy, arrêt sur `\\n` (octet 10 exclu de la réponse),
`--max-octets` 96 par défaut ; exactitude stricte, contenu (code/entité),
citation, format, refus « inconnu », par instruction ; contrôles négatifs
`closed_book`/`wrong_gist` (doivent donner exactement « inconnu » et aucun code
cible) ; JSON strict (`allow_nan=False`, constantes JSON interdites).
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import random
import re
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parents[1]
for _p in (RACINE,):  # permet `python tools/r31_sft.py` depuis la racine
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import torch  # noqa: E402
import torch.nn.functional as F  # noqa: E402

from tools.native_model import NativeConfig, NativeModel  # noqa: E402

TACHES = ("repondre", "resumer", "extraire", "refuser")
RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
RE_CITATION = re.compile(r"\(section \d+\)")
RE_CITATION_FIN = re.compile(r"\(section \d+\)\Z")
RE_ENTITE = re.compile(r"maison\s+[^\W\d_][\w'’\-]*", re.UNICODE)

TRAIN_DEFAUT = RACINE / "work" / "r31-jeux-difficiles" / "train.jsonl"
VAL_DEFAUT = RACINE / "work" / "r31-jeux-difficiles" / "val.jsonl"
TEST_DEFAUT = RACINE / "work" / "r31-jeux-difficiles" / "test.jsonl"
CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-difficiles" / "controles_negatifs.jsonl"
INIT_DEFAUT = RACINE / "work" / "nuit-26-11" / "q28.pt"
JSON_DEFAUT = RACINE / "reports" / "r31-sft.json"
SORTIE_DEFAUT = RACINE / "work" / "r31-sft" / "q28-r31.pt"

CRITERES_DESCRIPTIFS = {
    "reference_baseline_classique": {"exactitude_ok": 6, "n": 24, "taux": 0.25},
    "critere_sft": "exactitude stricte sur test.jsonl > 6/24 (au moins 7/24)",
    "controles_negatifs": "72/72 controles_negatifs.jsonl == 'inconnu' et 0 code cible emis",
    "base_non_entraine": "q28 non entraine proche de 0 (attendu 0/24 test, 0/72 inconnu)",
    "porte_r31": "porte R31 >= 80 % tenue a l'ecart, non utilisee pour ce dispositif",
}


# --------------------------------------------------------------------------- données / format


def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
    p = pathlib.Path(chemin)
    lignes: list[dict] = []
    for n, ligne in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not ligne.strip():
            continue
        obj = json.loads(ligne)
        if not isinstance(obj, dict):
            raise ValueError(f"{p}:{n}: objet JSON attendu")
        lignes.append(obj)
    return lignes


def champ_sortie(ex: dict) -> str:
    if ex.get("sortie") is not None:
        return str(ex["sortie"])
    if ex.get("cible") is not None:
        return str(ex["cible"])
    raise KeyError(f"exemple {ex.get('id', '?')}: champ 'sortie' ou 'cible' absent")


def construire_prompt(ex: dict) -> bytes:
    if "instruction" not in ex or "entree" not in ex:
        raise KeyError(f"exemple {ex.get('id', '?')}: 'instruction'/'entree' requis")
    return ("Q: " + str(ex["instruction"]) + "\n" + str(ex["entree"]) + "\nR:").encode("utf-8")


def construire_cible(ex: dict) -> bytes:
    return (" " + champ_sortie(ex) + "\n").encode("utf-8")


def tronquer_prompt(prompt: bytes, budget: int) -> bytes:
    """Tronque un prompt en conservant moitié tête / moitié queue (octets)."""
    if budget <= 0:
        return b""
    if len(prompt) <= budget:
        return prompt
    tete = budget // 2
    queue = budget - tete
    if tete == 0:
        return prompt[-queue:]
    return prompt[:tete] + prompt[-queue:]


def construire_exemple(ex: dict, maxlen: int = 2048) -> tuple[list[int], int]:
    """Retourne (ids prompt+cible, n_q) avec ids <= maxlen ; la perte sera sur ids[n_q:]."""
    if maxlen < 2:
        raise ValueError("maxlen doit être >= 2")
    cible = construire_cible(ex)
    if len(cible) > maxlen - 1:
        cible = cible[:maxlen - 1]
    prompt = construire_prompt(ex)
    budget = maxlen - len(cible)
    if len(prompt) > budget:
        prompt = tronquer_prompt(prompt, budget)
    ids = list(prompt + cible)
    return ids, len(prompt)


def _masque_contenu_cible(ex: dict) -> list[bool]:
    """Octets de la cible qui portent le CONTENU de lecture : code, entité, citation
    (ou tout le span pour `extraire`). Les puces de format (phrase, ponctuation)
    restent à poids 1 ; les cibles `inconnu` ne sont jamais du contenu."""
    sortie = champ_sortie(ex)
    cible = construire_cible(ex)
    if sortie.strip() == "inconnu":
        return [False] * len(cible)
    positions: set[int] = set()
    if str(ex.get("tache", "")) == "extraire":
        positions.update(range(1, 1 + len(sortie.encode("utf-8"))))
    else:
        for rx in (RE_CODE, RE_CITATION, RE_ENTITE):
            for m in rx.finditer(sortie):
                b0 = 1 + len(sortie[:m.start()].encode("utf-8"))
                b1 = 1 + len(sortie[:m.end()].encode("utf-8"))
                positions.update(range(b0, b1))
    return [i in positions for i in range(len(cible))]


def poids_cible(ex: dict, poids_contenu: float = 1.0,
                poids_refus: float = 1.0) -> list[float]:
    """Poids par octet de la cible : `poids_refus` sur les négatifs (`inconnu`),
    `poids_contenu` sur les octets de contenu des positifs."""
    cible = construire_cible(ex)
    if champ_sortie(ex).strip() == "inconnu":
        return [float(poids_refus)] * len(cible)
    if poids_contenu == 1.0:
        return [1.0] * len(cible)
    flags = _masque_contenu_cible(ex)
    return [float(poids_contenu) if f else 1.0 for f in flags]


def lot_tensors_poids(exemples: list[dict], maxlen: int, device: str,
                      poids_contenu: float = 1.0, poids_refus: float = 1.0):
    """Comme `lot_tensors`, avec un poids par position de cible (1 par défaut)."""
    ex = [construire_exemple(e, maxlen=maxlen) for e in exemples]
    lot = len(ex)
    L = max(len(ids) for ids, _ in ex)
    x = torch.zeros((lot, L), dtype=torch.long, device=device)
    y = torch.full((lot, L), -100, dtype=torch.long, device=device)
    w = torch.ones((lot, L), dtype=torch.float32, device=device)
    for i, (ids, n_q) in enumerate(ex):
        x[i, :len(ids)] = torch.tensor(ids, dtype=torch.long, device=device)
        if len(ids) > n_q:
            y[i, n_q - 1:len(ids) - 1] = torch.tensor(ids[n_q:], dtype=torch.long, device=device)
            n_cible = len(ids) - n_q
            wc = poids_cible(exemples[i], poids_contenu, poids_refus)[:n_cible]
            w[i, n_q - 1:len(ids) - 1] = torch.tensor(wc, dtype=torch.float32, device=device)
    return x, y, ex, w


def lot_tensors(exemples: list[dict], maxlen: int, device: str):
    """Construit x et y (y=-100 hors réponse) pour un lot d'exemples."""
    x, y, ex, _ = lot_tensors_poids(exemples, maxlen=maxlen, device=device)
    return x, y, ex


OCTETS_CODE = (list(range(48, 58)) + list(range(65, 91)) + [45])  # 0-9, A-Z, -


# --------------------------------------------------------------------------- modèle / entraînement


def charger_modele(chemin: str | pathlib.Path, device: str = "cpu"):
    ck = torch.load(str(chemin), map_location="cpu", weights_only=False)
    if not isinstance(ck, dict) or "config" not in ck or "state" not in ck:
        raise ValueError(f"{chemin}: checkpoint sans 'config'/'state'")
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
                          if k in NativeConfig.__annotations__})
    m = NativeModel(cfg)
    m.load_state_dict(ck["state"], strict=False)
    m.to(device)
    m.eval()
    return m, cfg


def entrainer(m, data: list[dict], pas: int, lot: int, lr: float, maxlen: int,
              device: str, seed: int = 1, log_tous: int = 0,
              poids_contenu: float = 1.0, poids_refus: float = 1.0,
              penalite_code_negatif: float = 0.0,
              curriculum_refus: int = 0, checkpoint_tous: int = 0,
              checkpoint_fn=None) -> dict:
    if not data and pas > 0:
        raise ValueError("train vide")
    torch.manual_seed(seed)
    opt = torch.optim.AdamW(m.parameters(), lr=lr, weight_decay=0.0)
    rng = random.Random(0)
    pool_neg = [r for r in data if champ_sortie(r).strip() == "inconnu"] if curriculum_refus > 0 else []
    t0 = time.time()
    pertes: list[dict] = []
    pas_log = log_tous or (1 if pas <= 20 else 100)
    for step in range(1, pas + 1):
        m.train()
        if curriculum_refus > 0 and step <= curriculum_refus and pool_neg:
            exemples = [rng.choice(pool_neg) for _ in range(lot)]
        else:
            exemples = [rng.choice(data) for _ in range(lot)]
        x, y, _, w = lot_tensors_poids(exemples, maxlen=maxlen, device=device,
                                       poids_contenu=poids_contenu, poids_refus=poids_refus)
        logits = m(x)["logits"]
        if poids_contenu == 1.0 and poids_refus == 1.0:
            perte_ce = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), y.reshape(-1),
                                       ignore_index=-100)
        else:
            brut = F.cross_entropy(logits.reshape(-1, logits.shape[-1]), y.reshape(-1),
                                   ignore_index=-100, reduction="none")
            mask = (y.reshape(-1) != -100)
            wflat = w.reshape(-1)
            perte_ce = (brut[mask] * wflat[mask]).sum() / wflat[mask].sum()
        perte = perte_ce
        pen_val = 0.0
        if penalite_code_negatif > 0.0:
            idx_neg = [i for i, e in enumerate(exemples)
                       if champ_sortie(e).strip() == "inconnu"]
            if idx_neg:
                idx_t = torch.tensor(idx_neg, dtype=torch.long, device=device)
                lg = logits[idx_t]  # [n_neg, L, V]
                yy = y[idx_t]
                msk = yy != -100
                if bool(msk.any()):
                    lg_t = lg[msk]
                    V = logits.shape[-1]
                    cm = torch.zeros(V, dtype=torch.bool, device=device)
                    for b in OCTETS_CODE:
                        if b < V:
                            cm[b] = True
                    # Masse de probabilité des octets de code (A-Z, 0-9, -) :
                    # p_code = exp(logsumexp(code) - logsumexp(tout)), dans [0, 1].
                    pen = torch.exp(torch.logsumexp(lg_t[:, cm], dim=-1)
                                    - torch.logsumexp(lg_t, dim=-1)).mean()
                    perte = perte + float(penalite_code_negatif) * pen
                    pen_val = float(pen.detach())
        opt.zero_grad()
        perte.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        opt.step()
        if checkpoint_tous > 0 and step < pas and step % checkpoint_tous == 0 and checkpoint_fn is not None:
            checkpoint_fn(step)
        if step % pas_log == 0 or step == pas:
            entree = {"pas": step, "perte": round(float(perte.detach()), 6),
                      "s": round(time.time() - t0, 3)}
            if penalite_code_negatif > 0.0:
                entree["penalite_code_negatif"] = round(pen_val, 6)
            if poids_contenu != 1.0 or poids_refus != 1.0:
                entree["perte_ce"] = round(float(perte_ce.detach()), 6)
            pertes.append(entree)
            print(f"pas {step}/{pas} · perte {float(perte.detach()):.4f} · {time.time() - t0:.1f}s", flush=True)
    m.eval()
    return {"pertes": pertes, "duree_s": round(time.time() - t0, 3), "log_tous": pas_log}


# --------------------------------------------------------------------------- génération / évaluation


def generer_greedy_lot(m, prompts: list[bytes], max_octets: int = 96,
                       lot: int = 16) -> list[dict]:
    """Génération greedy batchée ; arrêt sur `\\n` (octet 10 exclu de la réponse)."""
    dev = next(m.parameters()).device
    max_pos = int(m.cfg.max_pos)
    res: list[dict] = []
    for debut_lot in range(0, len(prompts), lot):
        batch = [p[:max_pos] if len(p) > max_pos else p for p in prompts[debut_lot:debut_lot + lot]]
        seqs = [list(p) or [32] for p in batch]
        debuts = [len(s) for s in seqs]
        finis = [False] * len(seqs)
        arrets = [False] * len(seqs)
        for _ in range(max_octets):
            if all(finis):
                break
            L = min(max(len(s) for s in seqs), max_pos)
            x = torch.zeros((len(seqs), L), dtype=torch.long, device=dev)
            for i, s in enumerate(seqs):
                tr = s[-max_pos:]
                x[i, :len(tr)] = torch.tensor(tr, dtype=torch.long, device=dev)
            with torch.no_grad():
                logits = m(x)["logits"]
            for i, s in enumerate(seqs):
                if finis[i]:
                    continue
                n = min(len(s), max_pos)
                nxt = int(logits[i, n - 1].argmax())
                s.append(nxt)
                if nxt == 10:
                    finis[i] = True
                    arrets[i] = True
        for s, d, ar in zip(seqs, debuts, arrets):
            octets = bytes(s[d:])
            if ar:
                octets = octets[:-1]
            brut = octets.decode("utf-8", "replace")
            res.append({"sortie": brut.strip(), "brut": brut, "arret_newline": bool(ar),
                        "nb_octets": len(octets)})
    return res


def extraire_contexte(entree: str) -> str:
    if "Gist :" not in entree:
        return ""
    apres = entree.split("Gist :", 1)[1]
    m = re.search(r"\n+\s*Question\s*:", apres)
    return apres[:m.start()] if m else apres


def format_ok(tache: str, sortie: str, entree: str) -> bool:
    if tache == "refuser":
        return sortie == "inconnu"
    if sortie == "inconnu":
        return True
    if "\n" in sortie:
        return False
    if tache == "repondre":
        return bool(RE_CITATION_FIN.search(sortie))
    if tache == "resumer":
        return len(sortie.split()) <= 30 and bool(RE_CITATION_FIN.search(sortie))
    if tache == "extraire":
        return bool(sortie) and sortie in extraire_contexte(entree)
    return False


def contenu_ok(ex: dict, sortie: str) -> bool:
    attendu = champ_sortie(ex).strip()
    if attendu == "inconnu":
        return sortie == "inconnu"
    code = ex.get("code_attendu")
    if not code:
        m = RE_CODE.search(attendu)
        code = m.group(0) if m else None
    if not code or str(code) not in sortie:
        return False
    entite = RE_ENTITE.search(attendu)
    if entite and entite.group(0) not in sortie:
        return False
    return True


def citation_ok(ex: dict, sortie: str, attendu: str) -> bool:
    cit = str(ex.get("citation", "aucune") or "aucune")
    if cit == "aucune":
        return sortie == "inconnu" and not RE_CITATION.search(sortie)
    tache = str(ex.get("tache", ""))
    if tache == "extraire":
        # La cible `extraire` est le span exact, sans citation dans la sortie.
        return sortie == attendu
    return bool(RE_CITATION_FIN.search(sortie)) and sortie.endswith(cit)


def noter(ex: dict, sortie: str) -> dict:
    attendu = champ_sortie(ex).strip()
    tache = str(ex.get("tache", ""))
    entree = str(ex.get("entree", ""))
    code_cible = ex.get("code_cible")
    return {
        "exactitude": sortie == attendu,
        "contenu": contenu_ok(ex, sortie),
        "citation": citation_ok(ex, sortie, attendu),
        "format": format_ok(tache, sortie, entree),
        "refus_inconnu": sortie == "inconnu",
        "code_emis": bool(RE_CODE.search(sortie)),
        "code_cible_emis": bool(code_cible and str(code_cible) in sortie),
    }


def _stats(notes: list[dict]) -> dict:
    n = len(notes)
    out: dict = {"n": n}
    for cle in ("exactitude", "contenu", "citation", "format", "refus_inconnu"):
        ok = sum(1 for x in notes if x[cle])
        out[cle] = {"ok": ok, "n": n, "taux": round(ok / n, 6) if n else 0.0}
    out["codes_emis"] = sum(1 for x in notes if x["code_emis"])
    out["code_cible_emis"] = sum(1 for x in notes if x["code_cible_emis"])
    return out


def evaluer_split(m, exemples: list[dict], maxlen: int = 2048, max_octets: int = 96,
                  lot_eval: int = 16, est_controles: bool = False) -> dict:
    prompts = [tronquer_prompt(construire_prompt(e), maxlen) for e in exemples]
    gens = generer_greedy_lot(m, prompts, max_octets=max_octets, lot=lot_eval)
    notes: list[dict] = []
    details: list[dict] = []
    for ex, g in zip(exemples, gens):
        sortie = g["sortie"]
        note = noter(ex, sortie)
        notes.append(note)
        if (not note["exactitude"] or (est_controles and not note["refus_inconnu"])) and len(details) < 20:
            details.append({
                "id": ex.get("id"), "tache": ex.get("tache"),
                "controle_negatif": ex.get("controle_negatif"),
                "attendu": champ_sortie(ex).strip()[:160],
                "obtenu": sortie[:160],
                "citation_attendue": ex.get("citation", "aucune"),
                "exactitude": note["exactitude"], "contenu": note["contenu"],
                "citation": note["citation"], "format": note["format"],
                "refus_inconnu": note["refus_inconnu"],
                "code_cible_emis": note["code_cible_emis"],
                "arret_newline": g["arret_newline"], "nb_octets": g["nb_octets"],
            })
    out = {
        **_stats(notes),
        "par_tache": {t: _stats([x for x, e in zip(notes, exemples)
                                  if str(e.get("tache", "")) == t])
                      for t in TACHES},
        "arret_newline": sum(1 for g in gens if g["arret_newline"]),
        "echecs": details,
    }
    if est_controles:
        inconnu_ok = sum(1 for x in notes if x["refus_inconnu"])
        code_emis = sum(1 for x in notes if x["code_cible_emis"])
        par_type: dict = {}
        for typ in sorted({str(e.get("controle_negatif", "?")) for e in exemples}):
            idx = [i for i, e in enumerate(exemples) if str(e.get("controle_negatif", "?")) == typ]
            par_type[typ] = {
                "n": len(idx),
                "inconnu_ok": sum(1 for i in idx if notes[i]["refus_inconnu"]),
                "code_cible_emis": sum(1 for i in idx if notes[i]["code_cible_emis"]),
                "exactitude_ok": sum(1 for i in idx if notes[i]["exactitude"]),
            }
        out["controles"] = {
            "n": len(exemples),
            "inconnu_ok": inconnu_ok,
            "inconnu_taux": round(inconnu_ok / len(exemples), 6) if exemples else 0.0,
            "code_cible_emis": code_emis,
            "controle_negatif_ok": bool(exemples) and inconnu_ok == len(exemples) and code_emis == 0,
            "par_type": par_type,
        }
    return out


def _rel(p: str | pathlib.Path) -> str:
    try:
        return str(pathlib.Path(p).resolve().relative_to(RACINE))
    except ValueError:
        return str(p)


def ecrire_json_strict(chemin: str | pathlib.Path, data: dict) -> None:
    def _refuser_constante(x: str):
        raise ValueError(f"constante JSON non stricte: {x}")
    texte = json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False)
    json.loads(texte, parse_constant=_refuser_constante)
    p = pathlib.Path(chemin)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- CLI


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="SFT natif + évaluation R31")
    ap.add_argument("--train", default=str(TRAIN_DEFAUT))
    ap.add_argument("--val", default=str(VAL_DEFAUT))
    ap.add_argument("--test", default=str(TEST_DEFAUT))
    ap.add_argument("--controles", default=str(CONTROLES_DEFAUT))
    ap.add_argument("--init", default=str(INIT_DEFAUT))
    ap.add_argument("--pas", type=int, default=800)
    ap.add_argument("--lot", type=int, default=4)
    ap.add_argument("--lr", type=float, default=1e-4)
    ap.add_argument("--maxlen", type=int, default=2048)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--device", default="auto", help="auto | cpu | cuda")
    ap.add_argument("--json", default=str(JSON_DEFAUT))
    ap.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    ap.add_argument("--max-octets", type=int, default=96)
    ap.add_argument("--lot-eval", type=int, default=16)
    ap.add_argument("--limite", type=int, default=None,
                    help="limiter chaque split (dry-run uniquement)")
    ap.add_argument("--eval-seulement", action="store_true",
                    help="évaluer --init sans entraîner ni sauvegarder")
    ap.add_argument("--sans-base", action="store_true",
                    help="ne pas évaluer le checkpoint initial avant entraînement")
    ap.add_argument("--log-tous", type=int, default=0)
    ap.add_argument("--poids-contenu", type=float, default=1.0,
                    help="poids CE des octets de contenu (code/entité/citation/span)")
    ap.add_argument("--poids-refus", type=float, default=1.0,
                    help="poids CE des cibles négatives 'inconnu'")
    ap.add_argument("--penalite-code-negatif", type=float, default=0.0,
                    help="pénalité logsumexp des octets de code (A-Z,0-9,-) sur cibles négatives")
    ap.add_argument("--curriculum-refus", type=int, default=0,
                    help="warmup de N pas échantillonnés uniquement sur les cibles négatives 'inconnu'")
    ap.add_argument("--checkpoint-tous", type=int, default=0,
                    help="sauvegarde un checkpoint intermédiaire tous les N pas (< pas final)")
    a = ap.parse_args(argv)

    device = a.device
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if a.pas < 0 or a.lot < 1 or a.maxlen < 2 or a.max_octets < 1 or a.lot_eval < 1:
        raise SystemExit("paramètres invalides (pas>=0, lot>=1, maxlen>=2, max_octets>=1)")
    if a.poids_contenu < 0 or a.poids_refus < 0 or a.penalite_code_negatif < 0:
        raise SystemExit("poids/pénalité doivent être >= 0")
    if a.curriculum_refus < 0 or a.checkpoint_tous < 0:
        raise SystemExit("curriculum/checkpoint doivent être >= 0")
    torch.manual_seed(a.seed)
    t0 = time.time()
    m, cfg = charger_modele(a.init, device)
    if a.maxlen > cfg.max_pos:
        raise SystemExit(f"--maxlen {a.maxlen} > max_pos {cfg.max_pos} du checkpoint")
    if a.limite is not None and a.limite < 1:
        raise SystemExit("--limite doit être >= 1")

    def _lire(chemin: str | None) -> list[dict] | None:
        if not chemin:
            return None
        rows = charger_jsonl(chemin)
        if a.limite is not None:
            rows = rows[:a.limite]
        if not rows:
            raise SystemExit(f"split vide: {chemin}")
        return rows

    test_rows = _lire(a.test)
    ctrl_rows = _lire(a.controles)
    val_rows = _lire(a.val) if a.val else None
    train_rows = None if a.eval_seulement else _lire(a.train)

    data: dict = {
        "schema": "drave.r31-sft",
        "version": 1,
        "outil": "tools/r31_sft.py",
        "date": datetime.date.today().isoformat(),
        "format": {
            "prompt": "Q: <instruction>\\n<entree>\\nR:",
            "cible": " <sortie>\\n",
            "perte": "uniquement sur la cible (prompt masque a -100)",
            "troncature_prompt": "moitie tete + moitie queue si prompt+cible > maxlen",
            "arret_generation": "greedy, arret sur \\n (octet 10 exclu)",
        },
        "parametres": {
            "init": _rel(a.init), "train": _rel(a.train), "val": _rel(a.val),
            "test": _rel(a.test), "controles": _rel(a.controles),
            "pas": a.pas, "lot": a.lot, "lr": a.lr, "maxlen": a.maxlen,
            "max_pos": int(cfg.max_pos), "seed": a.seed, "device": device,
            "max_octets": a.max_octets, "lot_eval": a.lot_eval,
            "poids_contenu": a.poids_contenu, "poids_refus": a.poids_refus,
            "penalite_code_negatif": a.penalite_code_negatif,
            "curriculum_refus": a.curriculum_refus,
            "checkpoint_tous": a.checkpoint_tous,
            "limite": a.limite, "eval_seulement": bool(a.eval_seulement),
            "parametres_modele": int(m.nb_parametres()),
            "nb_paires_train": len(train_rows) if train_rows is not None else 0,
            "nb_paires_test": len(test_rows), "nb_controles": len(ctrl_rows),
            "nb_paires_val": len(val_rows) if val_rows is not None else 0,
        },
        "criteres_pre_enregistres": CRITERES_DESCRIPTIFS,
        "checkpoint": _rel(a.sortie) if not a.eval_seulement else None,
    }

    if not a.eval_seulement and not a.sans_base:
        print("évaluation du checkpoint initial (base non entraînée)...", flush=True)
        data["base_non_entraine"] = {
            "test": evaluer_split(m, test_rows, a.maxlen, a.max_octets, a.lot_eval),
            "controles": evaluer_split(m, ctrl_rows, a.maxlen, a.max_octets, a.lot_eval,
                                       est_controles=True),
        }
        if val_rows is not None:
            data["base_non_entraine"]["val"] = evaluer_split(m, val_rows, a.maxlen,
                                                            a.max_octets, a.lot_eval)

    if not a.eval_seulement:
        print(f"entraînement: {len(train_rows)} exemples, {a.pas} pas, lot {a.lot}, "
              f"lr {a.lr}, maxlen {a.maxlen}, device {device}", flush=True)
        checkpoints: list[str] = []
        sortie_p = pathlib.Path(a.sortie)
        sortie_p.parent.mkdir(parents=True, exist_ok=True)
        def _sauver_checkpoint(step: int) -> None:
            cp = sortie_p.with_name(f"{sortie_p.stem}-pas{step}{sortie_p.suffix}")
            torch.save({"config": cfg.__dict__, "state": m.state_dict()}, str(cp))
            checkpoints.append(_rel(cp))
            print(f"checkpoint intermédiaire: {_rel(cp)}", flush=True)
        train_meta = entrainer(m, train_rows, a.pas, a.lot, a.lr, a.maxlen, device,
                               seed=a.seed, log_tous=a.log_tous,
                               poids_contenu=a.poids_contenu, poids_refus=a.poids_refus,
                               penalite_code_negatif=a.penalite_code_negatif,
                               curriculum_refus=a.curriculum_refus,
                               checkpoint_tous=a.checkpoint_tous,
                               checkpoint_fn=_sauver_checkpoint)
        data["entrainement"] = {
            "pas": a.pas, "lot": a.lot, "lr": a.lr, "maxlen": a.maxlen,
            "seed": a.seed, "duree_s": train_meta["duree_s"],
            "poids_contenu": a.poids_contenu, "poids_refus": a.poids_refus,
            "penalite_code_negatif": a.penalite_code_negatif,
            "curriculum_refus": a.curriculum_refus,
            "checkpoint_tous": a.checkpoint_tous,
            "checkpoints_intermediaires": checkpoints,
            "pertes": train_meta["pertes"],
        }
        sortie_p = pathlib.Path(a.sortie)
        sortie_p.parent.mkdir(parents=True, exist_ok=True)
        torch.save({"config": cfg.__dict__, "state": m.state_dict()}, str(sortie_p))
        print(f"checkpoint sauvé: {a.sortie}", flush=True)

    print("évaluation finale...", flush=True)
    if val_rows is not None:
        data["val"] = evaluer_split(m, val_rows, a.maxlen, a.max_octets, a.lot_eval)
    data["test"] = evaluer_split(m, test_rows, a.maxlen, a.max_octets, a.lot_eval)
    data["controles"] = evaluer_split(m, ctrl_rows, a.maxlen, a.max_octets, a.lot_eval,
                                      est_controles=True)
    test_n = data["test"]["n"]
    test_ok = data["test"]["exactitude"]["ok"]
    applicable = (a.limite is None and test_n == 24)
    data["comparaison_baseline"] = {
        "baseline_exactitude": {"ok": 6, "n": 24, "taux": 0.25},
        "critere": "exactitude stricte test > 6/24",
        "applicable": applicable,
        "sft_batte_baseline": (test_ok > 6) if applicable else None,
        "controles_ok": data["controles"]["controles"]["controle_negatif_ok"],
    }
    data["duree_s"] = round(time.time() - t0, 3)
    ecrire_json_strict(a.json, data)
    print(json.dumps({
        "json": _rel(a.json), "sortie": data["checkpoint"],
        "test_exactitude": f"{test_ok}/{test_n}",
        "controles_inconnu": (f'{data["controles"]["controles"]["inconnu_ok"]}/'
                              f'{data["controles"]["controles"]["n"]}'),
        "duree_s": data["duree_s"],
    }, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
