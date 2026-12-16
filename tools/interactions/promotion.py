#!/usr/bin/env python3
"""promotion.py — I08 : la promotion par le fait, l'extension conservatrice et les versions.

La boucle est celle de Panini-FS, vue depuis Drave : un **patch** est une trace d'échec
(token absent du dictionnaire) ; détecter les contenus porteurs ; un candidat n'entre dans
`D_{i+1}` que s'il réduit **plusieurs contenus indépendants** et qu'un **fait mesuré** (porte +
contrôle négatif) le justifie. L'extension est **conservatrice** : les listes du dictionnaire
sont des préfixes de la nouvelle version, aucun objet ne grossit, chaque objet se ré-encode et
se décode à l'identique. La **version** est le SHA-256 du dictionnaire ; la **référence git**
(commit/tag) peut être attachée par l'appelant. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) § 4 ;
fiche [`I08-promotion.md`](../../docs/pilotage/backlog/I08-promotion.md).

Usage :
  python3 -m tools.interactions.promotion --porte
  python3 -m tools.interactions.promotion --mesure reports/i08-promotion.json
"""
from __future__ import annotations

import argparse
import copy
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import canon_json, empreinte  # noqa: E402
from tools.interactions.socle import (  # noqa: E402
    Socle, valide_dictionnaire, version_dictionnaire,
)

NOM_SCHEMA = "drave.promotion"
CLES_FAIT = {"porte", "controle_negatif"}


def _env(operation: str, ok: bool, **champs: Any) -> dict:
    out = {"schema": NOM_SCHEMA, "version": 1, "operation": operation, "ok": bool(ok),
           "refus": None, "trace": [], "cout": {}}
    out.update(champs)
    return out


def _refus(operation: str, code: str, message: str, **champs: Any) -> dict:
    return _env(operation, False, refus={"code": code, "message": message}, **champs)


def _taille(corps: dict) -> int:
    return len(canon_json(corps).encode("utf-8"))


def detecter_candidats(socle: Socle, min_contenus: int = 2) -> dict:
    """Détecte les candidats à partir des patchs des objets enregistrés."""
    if not isinstance(min_contenus, int) or isinstance(min_contenus, bool) or min_contenus < 1:
        return _refus("detecter", "SEUIL_INVALIDE", "min_contenus doit être un entier >= 1")
    par_ecart: dict[str, dict] = {}
    for obj in socle.objets():
        for p in obj["corps"]["patchs"]:
            ecart = p.get("ecart")
            if not isinstance(ecart, str):
                continue
            e = par_ecart.setdefault(ecart, {"ecart": ecart, "contenus": set(), "patchs": 0})
            e["contenus"].add(obj["id"])
            e["patchs"] += 1
    candidats = []
    for ecart in sorted(par_ecart):
        e = par_ecart[ecart]
        candidats.append({"ecart": ecart, "n_contenus": len(e["contenus"]),
                          "n_patchs": e["patchs"],
                          "contenus": sorted(e["contenus"]),
                          "statut": "candidat",
                          "eligible": len(e["contenus"]) >= min_contenus})
    candidats.sort(key=lambda x: (-x["n_contenus"], x["ecart"]))
    eligibles = [c["ecart"] for c in candidats if c["eligible"]]
    return _env("detecter", True, candidats=candidats, eligibles=eligibles,
                seuil_contenus=min_contenus,
                trace=[{"etape": "detecter", "n": len(candidats),
                        "eligibles": len(eligibles)}])


def _valide_fait(fait: Any) -> dict:
    if not isinstance(fait, dict):
        raise ValueError("FAIT_ABSENT")
    if "porte" not in fait or "controle_negatif" not in fait:
        raise ValueError("FAIT_INSUFFISANT")
    if fait.get("porte") is not True:
        raise ValueError("FAIT_INSUFFISANT")
    cn = fait.get("controle_negatif")
    if cn is False or cn is None or cn == "" or cn == {} or cn == []:
        raise ValueError("FAIT_INSUFFISANT")
    return fait


def promouvoir(socle: Socle, ecart: str, fait: dict, cible: str = "nipada",
               reference_git: str | None = None, min_contenus: int = 2) -> dict:
    """Promeut un candidat dans `D_{i+1}` si le fait et l'extension conservatrice le permettent."""
    try:
        if not isinstance(min_contenus, int) or isinstance(min_contenus, bool) or min_contenus < 2:
            return _refus("promouvoir", "SEUIL_INVALIDE",
                          "min_contenus doit être un entier >= 2 pour promouvoir")
        if not isinstance(ecart, str) or not ecart:
            return _refus("promouvoir", "CANDIDAT_INCONNU", "écart vide ou non textuel")
        try:
            fait_valide = _valide_fait(fait)
        except ValueError as exc:
            code = str(exc)
            det = detecter_candidats(socle, min_contenus=min_contenus)
            cand = next((c for c in det.get("candidats", []) if c["ecart"] == ecart), None)
            return _refus("promouvoir", code,
                          "fait mesuré (porte + contrôle négatif) requis pour promouvoir",
                          candidat=cand)
        if reference_git is not None and not isinstance(reference_git, str):
            return _refus("promouvoir", "PARAMS_INVALIDE",
                          "reference_git doit être une chaîne de caractères ou null")
        if cible not in ("noyau", "nipada"):
            return _refus("promouvoir", "CIBLE_INVALIDE", f"cible inconnue : {cible!r}")
        dico_avant = copy.deepcopy(socle.dictionnaire)
        if ecart in dico_avant["noyau"]["structures"] or ecart in dico_avant["nipada"]["contenus"]:
            return _refus("promouvoir", "DEJA_PRESENT", f"{ecart!r} est déjà dans le dictionnaire")
        det = detecter_candidats(socle, min_contenus=min_contenus)
        cand = next((c for c in det.get("candidats", []) if c["ecart"] == ecart), None)
        if cand is None:
            return _refus("promouvoir", "CANDIDAT_INCONNU",
                          f"aucun patch de ce token dans les objets : {ecart!r}")
        if cand["n_contenus"] < min_contenus:
            return _refus("promouvoir", "CANDIDAT_UNIQUE",
                          f"{ecart!r} ne réduit qu'un contenu ({cand['n_contenus']}) : "
                          "patch déguisé, pas une fonction de dictionnaire",
                          candidat=cand)
        version_avant = version_dictionnaire(dico_avant)
        dico_apres = copy.deepcopy(dico_avant)
        if cible == "noyau":
            dico_apres["noyau"]["structures"] = list(dico_apres["noyau"]["structures"]) + [ecart]
        else:
            dico_apres["nipada"]["contenus"] = list(dico_apres["nipada"]["contenus"]) + [ecart]
        valide_dictionnaire(dico_apres)
        # extension conservatrice : chaque liste ancienne est un préfixe de la nouvelle
        for cle in ("structures", "contenus"):
            bloc = "noyau" if cle == "structures" else "nipada"
            ancienne, nouvelle = dico_avant[bloc][cle], dico_apres[bloc][cle]
            if nouvelle[:len(ancienne)] != ancienne:
                return _refus("promouvoir", "EXTENSION_NON_CONSERVATRICE",
                              f"{bloc}.{cle} n'est pas une extension par suffixe")
        version_apres = version_dictionnaire(dico_apres)
        if version_apres == version_avant:
            return _refus("promouvoir", "VERSION_INCHANGEE", "la version du dictionnaire n'a pas changé")
        # ré-encodage vérifié de tous les objets
        socle_apres = Socle(dico_apres)
        reencodage = []
        patchs_avant_total = patchs_apres_total = 0
        for obj in socle.objets():
            d_avant = socle.decoder(obj)
            if not d_avant["ok"]:
                return _refus("promouvoir", "REENCODAGE_NON_VERIFIE",
                              f"décodage avant impossible pour {obj['id']}")
            texte = d_avant["texte"]
            avant_p = len(obj["corps"]["patchs"])
            avant_t = _taille(obj["corps"])
            r = socle_apres.enregistrer(texte, langue=obj["annotation"].get("langue"))
            if not r["ok"]:
                return _refus("promouvoir", "REENCODAGE_NON_VERIFIE",
                              f"ré-encodage impossible : {r.get('refus')}")
            obj2 = r["objet"]
            d2 = socle_apres.decoder(obj2)
            apres_p = len(obj2["corps"]["patchs"])
            apres_t = _taille(obj2["corps"])
            fidele = bool(d2["ok"] and d2["texte"] == texte)
            if not fidele:
                return _refus("promouvoir", "REENCODAGE_NON_VERIFIE",
                              f"fidélité perdue pour {obj['id']}")
            if apres_p > avant_p or apres_t > avant_t:
                return _refus("promouvoir", "EXTENSION_NON_CONSERVATRICE",
                              f"l'objet {obj['id']} grossit ou regagne des patchs "
                              f"({avant_p}→{apres_p}, {avant_t}→{apres_t} octets)")
            if ecart in {p["ecart"] for p in obj["corps"]["patchs"]} and apres_p >= avant_p:
                return _refus("promouvoir", "EXTENSION_NON_CONSERVATRICE",
                              f"le patch {ecart!r} n'est pas résorbé pour {obj['id']}")
            patchs_avant_total += avant_p
            patchs_apres_total += apres_p
            reencodage.append({"id_avant": obj["id"], "id_apres": obj2["id"],
                               "patchs_avant": avant_p, "patchs_apres": apres_p,
                               "taille_avant": avant_t, "taille_apres": apres_t,
                               "fidele": fidele})
        return _env("promouvoir", True,
                    dictionnaire_avant={"nom": dico_avant["nom"], "version": version_avant},
                    dictionnaire_apres={"nom": dico_apres["nom"], "version": version_apres},
                    dictionnaire=dico_apres,
                    candidat=cand, fait=fait_valide, reencodage=reencodage,
                    patchs_avant=patchs_avant_total, patchs_apres=patchs_apres_total,
                    patchs_resorbes=patchs_avant_total - patchs_apres_total,
                    reference_git=reference_git,
                    trace=[{"etape": "detecter", "n_contenus": cand["n_contenus"]},
                           {"etape": "fait", "porte": True, "controle_negatif": "present"},
                           {"etape": "extension", "cible": cible, "ajout": ecart},
                           {"etape": "reencodage", "objets": len(reencodage)}])
    except Exception as exc:  # noqa: BLE001 — un refus nommé, jamais une exception
        if isinstance(exc, ValueError) and str(exc) in ("FAIT_ABSENT", "FAIT_INSUFFISANT"):
            return _refus("promouvoir", str(exc), "fait invalide")
        return _refus("promouvoir", "ERREUR_PROMOTION", f"{type(exc).__name__}: {exc}")


def verifier_version(dico: Any, version: Any, reference_git: str | None = None) -> dict:
    """Vérifie qu'une version de dictionnaire est déclarée, calculable et exacte."""
    if version is None or version == "":
        return _refus("version", "VERSION_ABSENTE", "version absente")
    try:
        d = valide_dictionnaire(dico)
        v = version_dictionnaire(d)
    except Exception as exc:  # noqa: BLE001
        return _refus("version", "DICTIONNAIRE_INVALIDE", str(exc))
    if version != v:
        return _refus("version", "VERSION_INVALIDE",
                      f"version déclarée {version!r} ≠ SHA-256 du dictionnaire {v[:16]}…")
    return _env("version", True, version_dictionnaire=v, nom=d["nom"],
                reference_git=reference_git, trace=[{"etape": "version", "ok": True}])


TEXTES_MESURE = ("Le dragon dort.", "Le dragon mange.", "Le dragon et le chat.",
                 "Le chat dort à Paris.", "Le chat mange.", "La maison est sur le toit.")


def _socle_mesure() -> Socle:
    socle = Socle()
    for t in TEXTES_MESURE:
        socle.enregistrer(t, langue="fr")
    return socle


def mesurer() -> dict:
    socle = _socle_mesure()
    det = detecter_candidats(socle)
    n_contenus = {c["ecart"]: c["n_contenus"] for c in det["candidats"]}
    eligibles = det["eligibles"]
    # fait mesuré (fictif mais typé : porte + contrôle négatif)
    fait = {"porte": True, "controle_negatif": {"temoin": "hash_random", "attendu": "refus"},
            "dispositif": "promotion-test"}
    refus_cas = {
        "sans_fait": lambda: promouvoir(socle, "dragon", None),
        "fait_incomplet": lambda: promouvoir(socle, "dragon", {"porte": True}),
        "porte_fausse": lambda: promouvoir(socle, "dragon",
                                           {"porte": False, "controle_negatif": "ok"}),
        "candidat_unique": lambda: promouvoir(socle, "à", fait),
        "candidat_inconnu": lambda: promouvoir(socle, "zzz", fait),
        "version_absente": lambda: verifier_version(socle.dictionnaire, None),
        "version_invalide": lambda: verifier_version(socle.dictionnaire, "0" * 64),
    }
    attendus = {"sans_fait": "FAIT_ABSENT", "fait_incomplet": "FAIT_INSUFFISANT",
                "porte_fausse": "FAIT_INSUFFISANT", "candidat_unique": "CANDIDAT_UNIQUE",
                "candidat_inconnu": "CANDIDAT_INCONNU", "version_absente": "VERSION_ABSENTE",
                "version_invalide": "VERSION_INVALIDE"}
    refus = {}
    for nom, fn in refus_cas.items():
        r = fn()
        refus[nom] = bool(not r["ok"] and r.get("refus", {}).get("code") == attendus[nom])
    r = promouvoir(socle, "dragon", fait, cible="nipada", reference_git="ref-test")
    promu = bool(r["ok"])
    reencodage_ok = bool(promu and r["reencodage"]
                         and all(x["fidele"] for x in r["reencodage"]))
    conservateur = bool(promu and all(
        x["patchs_apres"] <= x["patchs_avant"] and x["taille_apres"] <= x["taille_avant"]
        for x in r["reencodage"]))
    version_changee = bool(promu and r["dictionnaire_avant"]["version"]
                           != r["dictionnaire_apres"]["version"])
    # le patch dragon est résorbé partout ; à reste un patch (1 contenu)
    socle_apres = None
    if promu:
        socle_apres = Socle(r["dictionnaire"])
        for t in TEXTES_MESURE:
            socle_apres.enregistrer(t, langue="fr")
    dragon_resorbe = bool(promu and all(
        "dragon" not in {p["ecart"] for p in o["corps"]["patchs"]}
        for o in socle_apres.objets()))
    a_restant = bool(promu and sum(
        1 for o in socle_apres.objets()
        if "à" in {p["ecart"] for p in o["corps"]["patchs"]}) == 1)
    # version valide après ; déjà présent refusé
    v_ok = bool(promu and verifier_version(r["dictionnaire"],
                                           r["dictionnaire_apres"]["version"],
                                           reference_git="ref-test")["ok"])
    deja = promouvoir(socle_apres, "dragon", fait) if promu else {"ok": True, "refus": {}}
    refus["deja_present"] = bool(not deja["ok"]
                                 and deja.get("refus", {}).get("code") == "DEJA_PRESENT")
    return {
        "schema": "drave.mesure.promotion",
        "version": 1,
        "candidats": n_contenus,
        "eligibles": eligibles,
        "promu": promu,
        "reencodage_objets": len(r.get("reencodage", [])) if promu else 0,
        "reencodage_fidele": reencodage_ok,
        "extension_conservatrice": conservateur,
        "version_changee": version_changee,
        "patchs_avant": r.get("patchs_avant") if promu else None,
        "patchs_apres": r.get("patchs_apres") if promu else None,
        "patchs_resorbes": r.get("patchs_resorbes") if promu else None,
        "dragon_resorbe": dragon_resorbe,
        "a_restant_unique": a_restant,
        "version_valide": v_ok,
        "reference_git": r.get("reference_git") if promu else None,
        "refus": refus,
    }


def porte() -> int:
    erreurs: list[str] = []
    socle = _socle_mesure()
    det = detecter_candidats(socle)
    if "dragon" not in det["eligibles"] or "à" in det["eligibles"]:
        erreurs.append(f"candidats : {det['candidats']}")
    fait = {"porte": True, "controle_negatif": "temoin"}
    if promouvoir(socle, "dragon", None).get("refus", {}).get("code") != "FAIT_ABSENT":
        erreurs.append("promotion sans fait acceptée")
    if promouvoir(socle, "à", fait).get("refus", {}).get("code") != "CANDIDAT_UNIQUE":
        erreurs.append("patch unique accepté")
    r = promouvoir(socle, "dragon", fait, reference_git="test")
    if not (r["ok"] and r["patchs_resorbes"] == 3 and r["reencodage"]):
        erreurs.append(f"promotion dragon : {r.get('refus') or r.get('patchs_resorbes')}")
    else:
        if not all(x["fidele"] and x["patchs_apres"] <= x["patchs_avant"]
                   and x["taille_apres"] <= x["taille_avant"] for x in r["reencodage"]):
            erreurs.append("extension non conservatrice")
        if verifier_version(r["dictionnaire"], None).get("refus", {}).get("code") != "VERSION_ABSENTE":
            erreurs.append("version absente acceptée")
        if verifier_version(r["dictionnaire"], "0" * 64).get("refus", {}).get("code") != "VERSION_INVALIDE":
            erreurs.append("version invalide acceptée")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte promotion verte : candidats {det['eligibles']}, dragon résorbé "
          f"{r['patchs_resorbes']} patchs, extension conservatrice, versions")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--mesure", metavar="JSON", default=None)
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.mesure:
        m = mesurer()
        p = pathlib.Path(a.mesure)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"  mesure promotion : candidats {m['candidats']} · éligibles {m['eligibles']}")
        print(f"  promotion {m['promu']} · ré-encodage {m['reencodage_objets']} objets fidèles {m['reencodage_fidele']}"
              f" · conservatrice {m['extension_conservatrice']}"
              f" · patchs {m['patchs_avant']}→{m['patchs_apres']} ({m['patchs_resorbes']} résorbés)")
        print(f"  dragon résorbé {m['dragon_resorbe']} · à reste unique {m['a_restant_unique']}"
              f" · version valide {m['version_valide']} · refus {sum(1 for v in m['refus'].values() if v)}/{len(m['refus'])}")
        print(f"  écrit : {p}")
        ok = (m["promu"] and m["reencodage_fidele"] and m["extension_conservatrice"]
              and m["version_changee"] and m["dragon_resorbe"] and m["a_restant_unique"]
              and m["version_valide"] and all(m["refus"].values()))
        return 0 if ok else 1
    print("usage : --porte | --mesure JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
