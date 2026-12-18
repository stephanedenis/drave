#!/usr/bin/env python3
"""n1_decodage_beam.py — décodage beam search RSN1 du N1 neural (sans réentraînement).

Suite N1 rôles/sous-chaînes (tous négatifs). Teste, sans modifier le checkpoint ni les
outils existants, un décodage par beam search de largeur 4 avec :
  - la grammaire RSN1 de `tools/n1_neural_decode.py` (même automate que le décodeur
    greedy contraint : préfixe `RSN1|`, items `role=forme>cible`, `;` ou `\\n` final) ;
  - un score de log-probabilité cumulé : somme des log-softmax (256 octets) des octets
    générés, le masque de grammaire ne servant qu'à l'éligibilité des candidats ;
  - réutilisation par import de `tools/n1_neural_decode.py` et
    `tools/n1_decodage_roles.py` (métriques, JSON strict, évaluation des sorties).

Baseline de référence : greedy standard (`generer_standard`), 9/61 exact, F1 0,4308.
Critère pré-enregistré : positif seulement si exact > 9/61 ou F1 > 0,4308, avec parse
61/61, baseline reproduite et aucun contrôle négatif cassé ; sinon négatif nommé honnête.

CLI (GPU 1 uniquement) :
  CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_beam.py \\
      --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt \\
      --data work/n1-neural/test_reel_64.jsonl --limite 61 --largeur 4 \\
      --json reports/n1-decodage-beam.json --sorties-dir work/n1-beam
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.n1_decodage_roles import (  # noqa: E402
    _evaluer_sortie,
    charger_json_strict,
    dumps_strict,
    evaluer_mode,
    sha256_fichier,
)
from tools.n1_neural_decode import (  # noqa: E402
    _charger,
    _prompt,
    depart,
    masque,
    transition,
    valide,
)

BASELINE_REFERENCE = {"n": 61, "exact": 9, "parse": 61, "f1_faits": 0.4308}
LARGEUR_DEFAUT = 4
MAX_OCTETS_DEFAUT = 320
CRITERE_POSITIF = (
    "exact > 9/61 OU f1_faits > 0.4308, avec parse = 61/61, baseline reproduite "
    "(9/61, F1 0,4308, parse 61/61) et aucun contrôle négatif cassé ; sinon NÉGATIF"
)
LIMITES = [
    "1 checkpoint (q28_nat_grand_continue_mix_16000.pt)",
    "61 phrases réelles (test_reel_64.jsonl)",
    "une largeur de beam (4)",
    "sans réentraînement",
]
MALFORMES = [
    b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
    b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
    b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n",
    b"RSN1|agent=chat>dort\r\n",
]
VALIDES = [
    b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
    "RSN1|qualité=qui dort>réveille\n".encode("utf-8"),
    b"RSN1|groupe nominal=le chat>dort\n",
]


def controles_grammaire() -> dict:
    """Contrôles négatifs indépendants de torch : refus des malformés, masque, JSON."""
    refus_malformes = all(not valide(s) for s in MALFORMES)
    accept_valides = all(valide(s) for s in VALIDES)
    prefixe_force = masque(depart()) == [ord("R")]
    # Toute chaîne refusée doit aussi être bloquée par le masque au premier écart.
    blocage_masque = True
    for s in MALFORMES:
        etat = depart()
        for b in s:
            if b not in masque(etat):
                etat = None
                break
            etat = transition(etat, b)
            if etat is None:
                break
        if etat == ("fin", None):
            blocage_masque = False
    json_nan_refuse = False
    try:
        charger_json_strict('{"x": NaN}')
    except ValueError:
        json_nan_refuse = True
    json_inf_refuse = False
    try:
        charger_json_strict('{"x": Infinity}')
    except ValueError:
        json_inf_refuse = True
    try:
        dumps_strict({"x": float("nan")})
        json_ecriture_nan_refusee = False
    except ValueError:
        json_ecriture_nan_refusee = True
    json_strict_ok = charger_json_strict('{"a": 1, "b": 0.5}') == {"a": 1, "b": 0.5}
    tout_ok = bool(
        refus_malformes and accept_valides and prefixe_force and blocage_masque
        and json_nan_refuse and json_inf_refuse and json_ecriture_nan_refusee
        and json_strict_ok
    )
    return {
        "malformes_n": len(MALFORMES),
        "malformes_refusees": refus_malformes,
        "valides_n": len(VALIDES),
        "valides_acceptees": accept_valides,
        "prefixe_force_R": prefixe_force,
        "malformes_bloquees_par_masque": blocage_masque,
        "json_nan_refuse": json_nan_refuse,
        "json_infinity_refuse": json_inf_refuse,
        "json_ecriture_nan_refusee": json_ecriture_nan_refusee,
        "json_strict_ok": json_strict_ok,
        "tout_ok": tout_ok,
    }
def top_octets(row, etat, largeur: int) -> list[int]:
    """Top `largeur` octets autorisés par la grammaire, tri déterministe (-logp, octet)."""
    autorises = masque(etat)
    return sorted(autorises, key=lambda b: (-float(row[b]), b))[:largeur]


def etendre_faisceaux(logprobs, actifs, finis, largeur: int):
    """Étend les faisceaux actifs avec des lignes log-prob (256) et garde `largeur`.

    `actifs` : liste de (score, octets_generes, etat) ; `finis` : idem mais état final.
    Les faisceaux finis sont conservés à part pour ne jamais perdre une sortie valide.
    """
    if len(logprobs) != len(actifs):
        raise ValueError("logprobs et faisceaux actifs de tailles différentes")
    nouveaux_actifs = []
    nouveaux_finis = list(finis)
    for (score, gen, etat), row in zip(actifs, logprobs):
        for b in top_octets(row, etat, largeur):
            ne = transition(etat, b)
            if ne is None:
                continue
            cand = (score + float(row[b]), gen + bytes([b]), ne)
            if ne == ("fin", None):
                nouveaux_finis.append(cand)
            else:
                nouveaux_actifs.append(cand)
    nouveaux_actifs.sort(key=lambda t: (-t[0], t[1]))
    nouveaux_finis.sort(key=lambda t: (-t[0], t[1]))
    vus = set()
    finis_dedup = []
    for c in nouveaux_finis:
        if c[1] not in vus:
            vus.add(c[1])
            finis_dedup.append(c)
    return nouveaux_actifs[:largeur], finis_dedup


def beam_avec_logprobs(fonction_logprobs, prompt: bytes, largeur: int = LARGEUR_DEFAUT,
                       max_octets: int = MAX_OCTETS_DEFAUT) -> dict:
    """Beam search générique : `fonction_logprobs(prefixes)` rend une ligne 256 par préfixe.

    Score cumulé = somme des log P(octet | préfixe) ; le masque RSN1 filtre les candidats.
    """
    actifs = [(0.0, b"", depart())]
    finis = []
    etapes = 0
    for etapes in range(max_octets):
        if not actifs:
            break
        prefixes = [prompt + gen for (_, gen, _) in actifs]
        rows = fonction_logprobs(prefixes)
        actifs, finis = etendre_faisceaux(rows, actifs, finis, largeur)
    meilleur_actif = sorted(actifs, key=lambda t: (-t[0], t[1]))[0] if actifs else None
    choisi = finis[0] if finis else meilleur_actif
    if choisi is None:
        return {"octets": b"", "score": 0.0, "fini": False, "etapes": etapes,
                "largeur": largeur}
    return {
        "octets": choisi[1], "score": float(choisi[0]),
        "fini": choisi[2] == ("fin", None), "etapes": etapes + 1, "largeur": largeur,
    }


def logprobs_piege(prefixes, prompt: bytes):
    """LM synthétique : préfère des octets interdits (masqués) et un chemin greedy sous-optimal."""
    bonne = b"RSN1|agent=chat>dort\n"
    piegee = b"RSN1|z=chat>dort\n"
    rows = []
    for p in prefixes:
        gen = p[len(prompt):] if p.startswith(prompt) else b""
        row = [-20.0] * 256
        i = len(gen)
        if i == 0:
            # Piège malformé : 'X' (hors préfixe RSN1|) très probant mais masqué.
            row[ord("X")] = 10.0
            row[bonne[0]] = 0.0
        elif i == 5:
            # À la divergence, 'z' (chemin greedy valide) préféré à 'a' (bon chemin) ;
            # '=' sur un rôle vide est malformé et très probant mais masqué.
            row[ord("z")] = 0.0
            row[ord("a")] = -0.05
            row[ord("=")] = 10.0
        elif bonne.startswith(gen) and i < len(bonne):
            row[bonne[i]] = 0.0
        elif piegee.startswith(gen) and i < len(piegee):
            row[piegee[i]] = -10.0
        rows.append(row)
    return rows


def controle_piege_beam(largeur: int = LARGEUR_DEFAUT) -> dict:
    """Contrôle négatif : les candidats malformés (même très probants) sont refusés."""
    prompt = b"Q: test\nR:"
    res = beam_avec_logprobs(lambda ps: logprobs_piege(ps, prompt), prompt,
                             largeur=largeur, max_octets=64)
    attendu = b"RSN1|agent=chat>dort\n"
    res2 = beam_avec_logprobs(lambda ps: logprobs_piege(ps, prompt), prompt,
                              largeur=largeur, max_octets=64)
    return {
        "sortie_attendue": attendu.decode("utf-8").strip(),
        "sortie_obtenue": res["octets"].decode("utf-8", "replace").strip(),
        "valide": valide(res["octets"]),
        "fini": res["fini"],
        "score": round(res["score"], 6),
        "optimal_attendu": res["octets"] == attendu,
        "deterministe_unitaire": res == res2,
        "candidat_malforme_refuse": not valide(b"RSN1|=chat>dort\n"),
        "chemin_greedy_piege_valide": valide(b"RSN1|z=chat>dort\n"),
        "tout_ok": bool(res["octets"] == attendu and valide(res["octets"])
                        and res["fini"] and res == res2),
    }
def _fonction_logprobs_modele(m, prompt: bytes, device: str):
    """Adapte le modèle natif en fonction `prefixes -> lignes log-prob (256)`."""
    import torch
    dev = next(m.parameters()).device
    max_pos = m.cfg.max_pos

    def fonction(prefixes):
        coupes = [p[-max_pos:] for p in prefixes]
        long_max = max(len(p) for p in coupes)
        x = torch.zeros((len(coupes), long_max), dtype=torch.long, device=dev)
        for i, p in enumerate(coupes):
            x[i, :len(p)] = torch.tensor(list(p), dtype=torch.long, device=dev)
        with torch.inference_mode():
            logits = m(x)["logits"]
            rows = []
            for i, p in enumerate(coupes):
                lp = torch.log_softmax(logits[i, len(p) - 1].float(), dim=-1)
                rows.append(lp.tolist())
        return rows

    return fonction


def beam_contraint(m, prompt: bytes, largeur: int = LARGEUR_DEFAUT,
                   max_octets: int = MAX_OCTETS_DEFAUT, device: str = "cuda") -> dict:
    """Beam search RSN1 sur le modèle natif (score log-prob cumulé, sans réentraînement)."""
    import torch
    fonction = _fonction_logprobs_modele(m, prompt, device)
    with torch.inference_mode():
        return beam_avec_logprobs(fonction, prompt, largeur=largeur,
                                  max_octets=max_octets)


def evaluer_beam(m, rows: list[dict], largeur: int = LARGEUR_DEFAUT,
                 max_octets: int = MAX_OCTETS_DEFAUT, device: str = "cuda"):
    """Évalue le beam sur les lignes ; mêmes métriques que les décodeurs existants."""
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    n_finis = n_valide = 0
    echecs = []
    predictions = []
    for r in rows:
        prompt = _prompt(r)
        res = beam_contraint(m, prompt, largeur=largeur, max_octets=max_octets,
                             device=device)
        octets = res["octets"]
        sortie, okp, oke, sp, sa = _evaluer_sortie(r, octets)
        okg = valide(octets)
        n_valide += int(okg)
        n_finis += int(res["fini"])
        parse += int(okp)
        exact += int(oke)
        tp += len(sp & sa)
        fp += len(sp - sa)
        fn += len(sa - sp)
        predictions.append({
            "id": r.get("id"), "mode": f"beam_l{largeur}", "largeur": largeur,
            "sortie": sortie, "score": round(res["score"], 6), "fini": res["fini"],
            "etapes": res["etapes"], "grammaire_valide": okg, "parse": okp,
            "exact": oke, "octets_hex": octets.hex(),
        })
        if len(echecs) < 8 and not oke:
            echecs.append({
                "id": r.get("id"), "texte": r["texte"][:100],
                "attendu": r["compact"][:180], "obtenu": sortie[:180], "parse": okp,
            })
    n = len(rows)
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    res = {
        "mode": f"beam_l{largeur}", "largeur": largeur, "n": n, "exact": exact,
        "exact_taux": round(exact / max(1, n), 4), "parse": parse,
        "parse_taux": round(parse / max(1, n), 4), "f1_faits": round(f1, 4),
        "tp": tp, "fp": fp, "fn": fn, "finis": n_finis, "grammaire_valide": n_valide,
        "duree_s": round(time.time() - t0, 1), "echecs": echecs,
    }
    return res, predictions


def determinisme_reel(m, rows, predictions, largeur: int, max_octets: int,
                      device: str = "cuda", n: int = 3) -> dict:
    """Rejoue le beam sur les n premières phrases et compare les octets produits."""
    details = []
    for i in range(min(n, len(rows))):
        res = beam_contraint(m, _prompt(rows[i]), largeur=largeur,
                             max_octets=max_octets, device=device)
        ok = res["octets"].hex() == predictions[i]["octets_hex"]
        details.append({"id": rows[i].get("id"), "identiques": ok})
    identiques = sum(int(d["identiques"]) for d in details)
    return {"n": len(details), "identiques": identiques,
            "tout_ok": identiques == len(details) and len(details) > 0,
            "details": details}
def calculer_verdict(baseline: dict, beam: dict, controles: dict) -> dict:
    """Applique le critère pré-enregistré (positif strict, sinon négatif nommé)."""
    baseline_ok = bool(
        baseline.get("n") == 61 and baseline.get("exact") == 9
        and baseline.get("parse") == 61
        and abs(float(baseline.get("f1_faits", 0.0)) - 0.4308) < 1e-9
    )
    critere = bool(beam.get("exact", 0) > 9 or float(beam.get("f1_faits", 0.0)) > 0.4308)
    positif = bool(critere and beam.get("parse") == 61
                   and controles.get("tout_ok") and baseline_ok)
    if positif:
        verdict = (
            f"POSITIF — beam RSN1 largeur {beam.get('largeur')} : exact {beam.get('exact')}/61, "
            f"F1 {float(beam.get('f1_faits', 0.0)):.4f}, parse {beam.get('parse')}/61 "
            "vs baseline 9/61, F1 0,4308 ; critère pré-enregistré atteint, contrôles OK."
        )
    else:
        raisons = []
        if not baseline_ok:
            raisons.append("baseline non reproduite")
        if not critere:
            raisons.append("ni exact > 9/61 ni F1 > 0,4308")
        if beam.get("parse") != 61:
            raisons.append(f"parse {beam.get('parse')}/61 != 61/61")
        if not controles.get("tout_ok"):
            raisons.append("contrôle négatif cassé")
        verdict = (
            f"NÉGATIF — beam RSN1 largeur {beam.get('largeur')} : exact {beam.get('exact')}/61, "
            f"F1 {float(beam.get('f1_faits', 0.0)):.4f}, parse {beam.get('parse')}/61 "
            "vs baseline 9/61, F1 0,4308 ; critère pré-enregistré non atteint "
            f"({'; '.join(raisons) or 'critère non atteint'})."
        )
    return {
        "baseline_reproduite": baseline_ok,
        "critere_chiffre_atteint": critere,
        "parse_61": beam.get("parse") == 61,
        "controles_tout_ok": bool(controles.get("tout_ok")),
        "positif": positif,
        "verdict": verdict,
    }


def construire_preregistrement(largeur: int, max_octets: int) -> dict:
    """Contenu du pré-enregistrement écrit avant tout appel au modèle."""
    return {
        "schema": "drave.n1-decodage-beam.preregistrement",
        "horodatage_utc": datetime.datetime.now(datetime.timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "baseline_reference": dict(BASELINE_REFERENCE),
        "decodeur": (
            f"beam search RSN1 largeur {largeur}, score log-prob cumulé "
            f"(log_softmax 256 octets, masque grammaire RSN1), max_octets={max_octets}, "
            "sans réentraînement"
        ),
        "critere_positif": CRITERE_POSITIF,
        "sinon": "NÉGATIF nommé honnête",
        "limites": list(LIMITES),
    }


def ecrire_prediction_jsonl(chemin: pathlib.Path, predictions: list[dict]) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        for p in predictions:
            f.write(dumps_strict(p).replace("\n", " ") + "\n")
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--modele",
                    default="work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt")
    ap.add_argument("--data", default="work/n1-neural/test_reel_64.jsonl")
    ap.add_argument("--limite", type=int, default=61)
    ap.add_argument("--largeur", type=int, default=LARGEUR_DEFAUT)
    ap.add_argument("--max-octets", type=int, default=MAX_OCTETS_DEFAUT)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--json", default="reports/n1-decodage-beam.json")
    ap.add_argument("--sorties-dir", default="work/n1-beam")
    ap.add_argument("--determinisme-n", type=int, default=3)
    a = ap.parse_args()

    sorties = pathlib.Path(a.sorties_dir)
    sorties.mkdir(parents=True, exist_ok=True)
    rows = [json.loads(l) for l in pathlib.Path(a.data).read_text(encoding="utf-8")
            .splitlines() if l.strip()]
    if a.limite:
        rows = rows[:a.limite]

    # 1. Pré-enregistrement AVANT tout chargement du modèle.
    pre = construire_preregistrement(a.largeur, a.max_octets)
    pre_texte = dumps_strict(pre)
    pre_chemin = sorties / "preregistrement.json"
    pre_chemin.write_text(pre_texte + "\n", encoding="utf-8")
    pre_sha = hashlib.sha256((pre_texte + "\n").encode("utf-8")).hexdigest()
    print(json.dumps({"preregistrement": str(pre_chemin), "sha256": pre_sha,
                      "horodatage_utc": pre["horodatage_utc"]}, ensure_ascii=False),
          flush=True)

    # 2. Contrôles négatifs indépendants du modèle.
    cg = controles_grammaire()
    cp = controle_piege_beam(a.largeur)
    if not cg["tout_ok"] or not cp["tout_ok"]:
        raise SystemExit(f"controle negatif en echec: grammaire={cg} piege={cp}")
    print(json.dumps({"controles_grammaire_ok": cg["tout_ok"],
                      "controle_piege_ok": cp["tout_ok"]}, ensure_ascii=False), flush=True)

    # 3. Chargement, baseline standard, beam.
    sha_modele = sha256_fichier(a.modele)
    m, cfg = _charger(a.modele, a.device)
    print(json.dumps({"modele": a.modele, "sha256": sha_modele, "device": a.device,
                      "n": len(rows), "largeur": a.largeur}, ensure_ascii=False), flush=True)
    baseline, pred_standard = evaluer_mode(m, rows, "standard", max_octets=a.max_octets)
    ecrire_prediction_jsonl(sorties / "predictions_standard.jsonl", pred_standard)
    print(json.dumps({k: baseline[k] for k in ("mode", "n", "exact", "exact_taux",
                                                "parse", "parse_taux", "f1_faits",
                                                "duree_s")}, ensure_ascii=False), flush=True)
    beam_res, pred_beam = evaluer_beam(m, rows, largeur=a.largeur,
                                       max_octets=a.max_octets, device=a.device)
    ecrire_prediction_jsonl(sorties / f"predictions_beam_l{a.largeur}.jsonl", pred_beam)
    print(json.dumps({k: beam_res[k] for k in ("mode", "largeur", "n", "exact",
                                                "exact_taux", "parse", "parse_taux",
                                                "f1_faits", "finis", "grammaire_valide",
                                                "duree_s")}, ensure_ascii=False), flush=True)

    # 4. Déterminisme réel (rejeu des n premières phrases) et contrôles.
    det = determinisme_reel(m, rows, pred_beam, a.largeur, a.max_octets,
                            device=a.device, n=a.determinisme_n)
    sorties_valides = bool(beam_res["grammaire_valide"] == beam_res["n"]
                           and beam_res["parse"] == beam_res["n"])
    controles = {
        "grammaire": cg,
        "piege_beam": cp,
        "determinisme_reel": det,
        "sorties_beam_valides_et_parsables": {
            "n": beam_res["n"], "grammaire_valide": beam_res["grammaire_valide"],
            "parse": beam_res["parse"], "tout_ok": sorties_valides,
        },
    }
    controles["tout_ok"] = bool(cg["tout_ok"] and cp["tout_ok"] and det["tout_ok"]
                                and sorties_valides)
    comparaison = {
        "baseline_standard": {k: baseline[k] for k in (
            "n", "exact", "exact_taux", "parse", "parse_taux", "f1_faits", "duree_s")},
        "beam": {k: beam_res[k] for k in (
            "n", "exact", "exact_taux", "parse", "parse_taux", "f1_faits",
            "finis", "grammaire_valide", "duree_s")},
        "delta_exact": beam_res["exact"] - baseline["exact"],
        "delta_f1_faits": round(beam_res["f1_faits"] - baseline["f1_faits"], 4),
        "duree_ratio_beam_sur_baseline": round(
            beam_res["duree_s"] / max(0.1, baseline["duree_s"]), 2),
        "seuils_pre_enregistres": {"exact": 9, "f1_faits": 0.4308, "parse_requis": 61},
    }
    verdict = calculer_verdict(baseline, beam_res, controles)
    rapport = {
        "schema": "drave.n1-decodage-beam",
        "version": 1,
        "date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"),
        "ligne": "N — N1 neural, décodage par beam search RSN1",
        "modele": a.modele,
        "modele_sha256": sha_modele,
        "data": a.data,
        "data_sha256": sha256_fichier(a.data),
        "dispositif": (
            f"beam search RSN1 largeur {a.largeur}, score log-prob cumulé "
            "(log_softmax 256 octets, masque grammaire RSN1 de tools/n1_neural_decode.py) "
            "vs greedy standard (baseline) ; 61 phrases réelles ; sans réentraînement"
        ),
        "pre_enregistrement": pre,
        "pre_enregistrement_sha256": pre_sha,
        "resultats": {"standard": baseline, f"beam_l{a.largeur}": beam_res},
        "comparaison": comparaison,
        "controles_negatifs": controles,
        "verdict": verdict,
        "limites": list(LIMITES),
    }
    texte = dumps_strict(rapport)
    charger_json_strict(texte)
    cible = pathlib.Path(a.json)
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text(texte + "\n", encoding="utf-8")
    print(json.dumps({"verdict": verdict["verdict"], "json": str(cible),
                      "controles_tout_ok": controles["tout_ok"]}, ensure_ascii=False),
          flush=True)


if __name__ == "__main__":
    main()
