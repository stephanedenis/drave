#!/usr/bin/env python3
"""mesure_cas_usage.py — I11 : mesure des trois cas d'usage pilotes et de leur parité.

Morpion (RSN-jeu + minimax existant, stateless), maths (bloc exact, refus nommés), traduction
(contrat honnête : natif refusé, professeur injecté, RSN source en observation). La parité
console/API est mesurée par de vrais appels (sous-processus CLI + serveur éphémère).
Usage : `python3 -m tools.cas_usage.mesure_cas_usage --mesure reports/i11-cas-usage.json`.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys
import threading
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.cas_usage import maths as MA  # noqa: E402
from tools.cas_usage import morpion as MO  # noqa: E402
from tools.cas_usage import traduction as TR  # noqa: E402
from tools.interfaces import serveur as S  # noqa: E402
from tools.interfaces.mesure_interfaces import _canon, cli, http_req  # noqa: E402


def _jeu_exact(graine: int, exact_symbole: str) -> dict:
    """Une partie exact (minimax) contre hasard ; rend le résultat et si l'exact a perdu."""
    r = MO.lire(".../.../...")
    if not r["ok"]:
        return {"ok": False, "erreur": r.get("refus")}
    etat = r["etat"]
    rng = random.Random(graine)
    while True:
        d = MO.decision(etat)
        if not d["ok"]:
            return {"ok": False, "erreur": d.get("refus")}
        if d["terminal"]:
            return {"ok": True, "resultat": d["resultat"], "perdu": d["resultat"] not in (exact_symbole, "N")}
        trait = etat["corps"]["trait"]
        if trait == exact_symbole:
            coup = d["decision"]["coup"]
        else:
            coups = d["coups_legaux"]
            coup = {"case": rng.choice(coups), "symbole": trait}
        r2 = MO.coup(etat, coup)
        if not r2["ok"]:
            return {"ok": False, "erreur": r2.get("refus")}
        etat = r2["etat"]


def _parite_interfaces() -> list[dict]:
    srv = S.creer_serveur("127.0.0.1", 0)
    srv.daemon_threads = True
    port = srv.server_address[1]
    fil = threading.Thread(target=srv.serve_forever, daemon=True)
    fil.start()
    time.sleep(0.05)
    try:
        cases = [
            ("morpion.lire", {"schema": "drave.commande", "version": 1, "commande": "morpion.lire",
                              "params": {"surface": "XOX/.../...", "niveau": 4}},
             ["--json", "morpion", "lire", "XOX/.../..."]),
            ("maths.calculer", {"schema": "drave.commande", "version": 1, "commande": "maths.calculer",
                                "params": {"formule": r"\frac{1}{3}+\frac{1}{6}"}},
             ["--json", "maths", "calculer", r"\frac{1}{3}+\frac{1}{6}"]),
            ("traduire", {"schema": "drave.commande", "version": 1, "commande": "traduire",
                          "params": {"texte": "Le chat dort.", "de": "fr", "vers": "en", "mode": "natif"}},
             ["--json", "traduire", "Le chat dort.", "--de", "fr", "--vers", "en", "--mode", "natif"]),
        ]
        out = []
        for nom, req, args in cases:
            rc, txt, err = cli(args)
            try:
                rep_cli = json.loads(txt)
            except json.JSONDecodeError:
                rep_cli = None
            # On compare via `exec --requete` pour la même requête que l'API (la console typée
            # et l'API appellent le même routeur ; ce contrôle vérifie aussi la console typée).
            req_json = json.dumps(req, ensure_ascii=False)
            rc2, txt2, err2 = cli(["--json", "exec", "--requete", req_json])
            try:
                rep_exec = json.loads(txt2)
            except json.JSONDecodeError:
                rep_exec = None
            st, hs, brut = http_req(port, "POST", "/api/v1/commande", req)
            try:
                rep_http = json.loads(brut)
            except json.JSONDecodeError:
                rep_http = None
            ok = (rep_cli is not None and rep_exec is not None and rep_http is not None
                  and _canon(rep_cli) == _canon(rep_exec) == _canon(rep_http))
            out.append({"cas": nom, "ok": ok, "cli_code": rc, "exec_code": rc2, "http": st})
        return out
    finally:
        srv.shutdown()
        srv.server_close()
        fil.join(timeout=5)


def mesurer() -> dict:
    # --- morpion
    parites_grilles = []
    for a, b in (("XOX/.../...", "X O X | . . . | . . ."),
                 ("XOX/XO./...", "XOX/XO./...")):
        ra, rb = MO.lire(a), MO.lire(b)
        parites_grilles.append({"ok": bool(ra["ok"] and rb["ok"]
                                           and ra.get("empreinte") == rb.get("empreinte"))})
    r_ill = MO.lire("XOX/XOX/...")
    r_lire = MO.lire("XOX/.../...")
    r_coup = MO.coup(r_lire["etat"], "A1") if r_lire["ok"] else {"ok": False, "refus": {}}
    r_coup_ok = MO.coup(r_lire["etat"], "B2") if r_lire["ok"] else {"ok": False, "refus": {}}
    parties = []
    for graine in range(6):
        for symbole in ("X", "O"):
            j = _jeu_exact(graine, symbole)
            parties.append(j)
    parties_ok = sum(1 for j in parties if j.get("ok"))
    perdues = sum(1 for j in parties if j.get("ok") and j.get("perdu"))
    morpion = {
        "grilles_invariantes": sum(1 for p in parites_grilles if p["ok"]),
        "grilles_total": len(parites_grilles),
        "grille_impossible_refusee": bool(not r_ill["ok"] and r_ill.get("refus", {}).get("code") == "ETAT_INVALIDE"),
        "coup_illegal_refuse": bool(not r_coup["ok"] and r_coup.get("refus", {}).get("code") == "COUP_INVALIDE"),
        "coup_legal_ok": bool(r_coup_ok["ok"]),
        "parties_exact_hasard": parties_ok,
        "parties_total": len(parties),
        "pertes_exact": perdues,
    }
    # --- maths
    cal = []
    for f, attendu in ((r"\frac{1}{3}+\frac{1}{6}", "1/2"), ("2^{-3}", "1/8"),
                       (r"\sqrt{144}", "12"), (r"\pi", None), (r"\sqrt{2}", None)):
        r = MA.calculer(f)
        cal.append(bool(r["ok"] and (attendu is None or r["resultat"]["valeur"] == attendu)))
    r_var = MA.calculer("2x+3", {"x": 4})
    cal.append(bool(r_var["ok"] and r_var["resultat"]["valeur"] == "11"))
    der = [bool(MA.deriver("x^2+3x")["ok"]), bool(MA.deriver(r"\sin{x}")["ok"])]
    sol = [MA.resoudre(eq).get("solution", {}).get("valeur") for eq in
           ("2x+3=7", "3x-1=8", "5(x-1)=10")]
    res_lin = sum(1 for s in sol if s is not None)
    res_nonlin = MA.resoudre("x^2=4")
    maths_refus = {
        "non_lineaire": bool(not res_nonlin["ok"] and res_nonlin["refus"]["code"] == "FORMULE_REFUSEE"),
        "macro_inconnue": bool(not MA.calculer(r"\int x dx")["ok"]),
        "formule_vide": bool(not MA.calculer("")["ok"]),
        "formule_trop_longue": bool(not MA.calculer("1+" * 2100 + "1")["ok"]),
    }
    maths = {
        "calculs_ok": sum(cal), "calculs_total": len(cal),
        "derivations_ok": sum(der), "derivations_total": len(der),
        "solutions_lineaires_ok": res_lin, "solutions_total": len(sol),
        "refus": maths_refus,
    }
    # --- traduction
    paires = [("Le chat dort.", "fr", "en"), ("The cat sleeps.", "en", "fr"),
              ("Le chat dort.", "fr", "de"), ("Hola mundo.", "es", "en")]
    natifs = [TR.traduire(t, de, v, "natif") for t, de, v in paires]
    natifs_refus = sum(1 for r in natifs if not r["ok"]
                       and r.get("refus", {}).get("code") == "TRADUCTION_NON_FIDELE"
                       and r.get("rsn_utilisee") is False)
    faux = lambda t, de, v: {"texte": f"[{de}>{v}] {t}", "modele": {"nom": "faux", "version": "1"}}
    cache: dict = {}
    profs = []
    for t, de, v in paires:
        profs.append(TR.traduire(t, de, v, "professeur", client=faux, cache=cache))
    prof_ok = sum(1 for r in profs if r["ok"] and r["mode"] == "professeur-api"
                  and r.get("rsn_utilisee") is False and r.get("texte_cible"))
    # deuxième passage : cache
    cache_hit = TR.traduire(paires[0][0], paires[0][1], paires[0][2], "professeur",
                            client=faux, cache=cache)
    auto_sans = TR.traduire("Le chat dort.", "fr", "en", "auto")
    cascade = TR.traduire("Le chat dort.", "fr", "en", "cascade")
    langue = TR.traduire("Le chat dort.", "fr", "xx", "natif")
    vide = TR.traduire("", "fr", "en", "natif")
    traduction = {
        "natif_refus": natifs_refus, "natif_total": len(natifs),
        "professeur_ok": prof_ok, "professeur_total": len(paires),
        "cache_hit": bool(cache_hit["ok"] and any(
            e.get("etape") == "professeur" and e.get("cache") for e in cache_hit.get("trace", []))),
        "auto_sans_client": bool(not auto_sans["ok"] and auto_sans["refus"]["code"] in
                                 ("PROFESSEUR_INDISPONIBLE", "CLE_ABSENTE")),
        "cascade_refus": bool(not cascade["ok"] and cascade["refus"]["code"] == "MODE_NON_IMPLEMENTE"),
        "langue_non_supportee": bool(not langue["ok"] and langue["refus"]["code"] == "LANGUE_NON_SUPPORTEE"),
        "texte_vide": bool(not vide["ok"] and vide["refus"]["code"] == "TEXTE_VIDE"),
    }
    parite = _parite_interfaces()
    return {
        "schema": "drave.mesure.cas_usage",
        "version": 1,
        "morpion": morpion,
        "maths": maths,
        "traduction": traduction,
        "parite_interfaces": parite,
        "parite_ok": sum(1 for p in parite if p["ok"]),
        "parite_total": len(parite),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if not a.mesure:
        print("usage : --mesure JSON")
        return 5
    m = mesurer()
    p = pathlib.Path(a.mesure)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    mo, ma, tr = m["morpion"], m["maths"], m["traduction"]
    print(f"  morpion : grilles {mo['grilles_invariantes']}/{mo['grilles_total']} · "
          f"impossible {mo['grille_impossible_refusee']} · illégal {mo['coup_illegal_refuse']} · "
          f"exact/hasard {mo['parties_exact_hasard']}/{mo['parties_total']} · pertes {mo['pertes_exact']}")
    print(f"  maths : calculs {ma['calculs_ok']}/{ma['calculs_total']} · dérivées {ma['derivations_ok']}/{ma['derivations_total']}"
          f" · solutions {ma['solutions_lineaires_ok']}/{ma['solutions_total']} · "
          f"refus {sum(1 for v in ma['refus'].values() if v)}/{len(ma['refus'])}")
    print(f"  traduction : natif refus {tr['natif_refus']}/{tr['natif_total']} · "
          f"professeur {tr['professeur_ok']}/{tr['professeur_total']} · cache {tr['cache_hit']} · "
          f"auto/cascade/langue/vide {tr['auto_sans_client']}/{tr['cascade_refus']}/"
          f"{tr['langue_non_supportee']}/{tr['texte_vide']}")
    print(f"  parité interfaces {m['parite_ok']}/{m['parite_total']}")
    print(f"  écrit : {p}")
    ok = (mo["grilles_invariantes"] == mo["grilles_total"] and mo["grille_impossible_refusee"]
          and mo["coup_illegal_refuse"] and mo["coup_legal_ok"]
          and mo["parties_exact_hasard"] == mo["parties_total"] and mo["pertes_exact"] == 0
          and ma["calculs_ok"] == ma["calculs_total"]
          and ma["derivations_ok"] == ma["derivations_total"]
          and ma["solutions_lineaires_ok"] == ma["solutions_total"]
          and all(ma["refus"].values())
          and tr["natif_refus"] == tr["natif_total"]
          and tr["professeur_ok"] == tr["professeur_total"]
          and tr["cache_hit"] and tr["auto_sans_client"] and tr["cascade_refus"]
          and tr["langue_non_supportee"] and tr["texte_vide"]
          and m["parite_ok"] == m["parite_total"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
