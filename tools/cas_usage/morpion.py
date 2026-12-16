#!/usr/bin/env python3
"""morpion.py — I11 : la façade du morpion (codec, règles et minimax existants).

Le noyau réutilise `tools/jeux/codecs/morpion.py`, `tools/jeux/regles/morpion.py` et
`tools/jeux/pensee.py` : surface → RSN-jeu, validation des règles, minimax exact mémoïsé.
L'état est **stateless** : le client porte l'état RSN et le serveur le revalide à chaque coup.
Fiche : [`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).

Usage :
  python3 -m tools.cas_usage.morpion --demo
"""
from __future__ import annotations

import argparse
import json
import pathlib
import random
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus, valide_corps  # noqa: E402
from tools.jeux import pensee as P  # noqa: E402
from tools.jeux.codecs.morpion import CodecMorpion  # noqa: E402
from tools.jeux.regles import morpion as M  # noqa: E402
from tools.jeux.rsn import Annotation, RSN  # noqa: E402

_CODEC = CodecMorpion()


def _enveloppe(operation: str, ok: bool, **champs: Any) -> dict:
    out = {"schema": "drave.morpion", "version": 1, "operation": operation,
           "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
    out.update(champs)
    return out


def _refus(operation: str, code: str, message: str) -> dict:
    return _enveloppe(operation, False, refus={"code": code, "message": message})


def _etat_de(etat: Any) -> RSN:
    """Reconstruit et revalide un état RSN-jeu morpion (refuse l'incohérence)."""
    if not isinstance(etat, dict):
        raise Refus("ETAT_INVALIDE", "état : objet RSN-jeu attendu")
    if etat.get("jeu") != "morpion" or etat.get("nature") != "etat":
        raise Refus("ETAT_INVALIDE", "état : RSN de jeu morpion, nature etat attendue")
    corps = etat.get("corps")
    if not isinstance(corps, dict):
        raise Refus("ETAT_INVALIDE", "état : corps absent")
    valide_corps(corps)
    try:
        rsn = RSN.depuis_dict(etat)
    except (KeyError, TypeError, ValueError) as exc:
        raise Refus("ETAT_INVALIDE", f"état illisible : {exc}") from exc
    # Revalide par le codec (comptes, trait dérivé, cases) : un état falsifié est refusé.
    try:
        surface = _CODEC.rend(rsn, "canonique")
    except ValueError as exc:
        raise Refus("ETAT_INVALIDE", f"état non rendable : {exc}") from exc
    lect = _CODEC.lit(surface, 4)
    if not lect.ok or lect.rsn is None:
        raise Refus("ETAT_INVALIDE", "; ".join(lect.erreurs) or "état incohérent")
    if (lect.rsn.corps.get("cases") != rsn.corps.get("cases")
            or lect.rsn.corps.get("trait") != rsn.corps.get("trait")):
        raise Refus("ETAT_INVALIDE", "état incohérent (cases ou trait)")
    return lect.rsn


def _resultat_dict(rsn: RSN) -> dict:
    return {"etat": rsn.vers_dict(), "resultat": M.resultat(rsn),
            "terminal": bool(M.terminal(rsn)),
            "coups_legaux": [int(c.corps["case"]) for c in M.coups_legaux(rsn)],
            "empreinte": rsn.empreinte()}


def lire(surface: Any, niveau: int = 4, langue: str | None = None) -> dict:
    """Lit une surface (grille, A1, phrase) en état RSN morpion."""
    try:
        if not isinstance(surface, str) or not surface.strip():
            raise Refus("ETAT_INVALIDE", "surface vide ou non textuelle")
        lect = _CODEC.lit(surface, int(niveau), langue=langue)
        if not lect.ok or lect.rsn is None:
            raise Refus("ETAT_INVALIDE", "; ".join(lect.erreurs) or "surface illisible")
        if lect.rsn.nature != "etat":
            raise Refus("ETAT_INVALIDE", f"surface de nature {lect.rsn.nature!r}, état attendu")
        etat = _etat_de(lect.rsn.vers_dict())
        d = _resultat_dict(etat)
        return _enveloppe("lire", True, **d,
                          trace=[{"etape": "codec", "niveau": int(niveau)}],
                          cout={"octets": len(surface.encode("utf-8"))})
    except Refus as exc:
        return _refus("lire", exc.code, exc.message)


def _coup_de(surface: Any, etat: RSN) -> RSN:
    if isinstance(surface, str):
        lect = _CODEC.lit(surface, 4)
        if not lect.ok or lect.rsn is None:
            raise Refus("COUP_INVALIDE", "; ".join(lect.erreurs) or "coup illisible")
        if lect.rsn.nature != "coup":
            raise Refus("COUP_INVALIDE", "la surface n'est pas un coup")
        coup = lect.rsn
    elif isinstance(surface, dict):
        if "surface" in surface and len(surface) == 1:
            return _coup_de(surface["surface"], etat)
        if set(surface) <= {"case", "symbole"} and isinstance(surface.get("case"), int) \
                and not isinstance(surface.get("case"), bool):
            coup = RSN("morpion", "coup", {"case": surface["case"],
                                           "symbole": surface.get("symbole")})
        else:
            raise Refus("COUP_INVALIDE", "coup : {surface} ou {case, symbole?} attendu")
    else:
        raise Refus("COUP_INVALIDE", "coup : surface ou objet attendu")
    # revalide l'état avant d'appliquer : coup_valide dépend du trait et de la case
    if M.terminal(etat):
        raise Refus("COUP_INVALIDE", "la partie est terminée")
    ok, pourquoi = M.coup_valide(etat, coup)
    if not ok:
        raise Refus("COUP_INVALIDE", pourquoi)
    return coup


def coup(etat: Any, coup_surface: Any) -> dict:
    """Applique un coup validé à un état RSN ; rend le nouvel état et le résultat."""
    try:
        rsn = _etat_de(etat)
        coup_rsn = _coup_de(coup_surface, rsn)
        nouveau = M.applique(rsn, coup_rsn)
        # le nouvel état est revalidé par le même chemin
        nouveau = _etat_de(nouveau.vers_dict())
        d = _resultat_dict(nouveau)
        return _enveloppe("coup", True, **d,
                          coup={"case": int(coup_rsn.corps["case"]),
                                "symbole": coup_rsn.corps.get("symbole")},
                          trace=[{"etape": "coup", "case": int(coup_rsn.corps["case"])}])
    except Refus as exc:
        return _refus("coup", exc.code, exc.message)


def decision(etat: Any, mode: str = "exact", graine: int = 0) -> dict:
    """Décide un coup sur l'état RSN : `exact` (minimax), `heuristique` ou `hasard`."""
    try:
        rsn = _etat_de(etat)
        if M.terminal(rsn):
            d = _resultat_dict(rsn)
            return _enveloppe("decision", True, **d,
                              decision={"coup": None, "methode": "terminal",
                                        "score": None, "profondeur": 0, "noeuds": 0})
        if mode == "exact":
            dec = P.decide_morpion(rsn)
            corps_coup = dec.coup.corps if dec.coup else None
            info = {"coup": corps_coup, "methode": dec.methode,
                    "score": float(dec.score), "profondeur": int(dec.profondeur),
                    "noeuds": int(dec.noeuds)}
        elif mode == "hasard":
            if not isinstance(graine, int) or isinstance(graine, bool):
                raise Refus("MODE_INCONNU", "graine entière attendue")
            coups = M.coups_legaux(rsn)
            choisi = random.Random(int(graine)).choice(coups)
            info = {"coup": {"case": int(choisi.corps["case"]),
                             "symbole": choisi.corps.get("symbole")},
                    "methode": f"hasard (graine {int(graine)})",
                    "score": None, "profondeur": 0, "noeuds": 0}
        elif mode == "heuristique":
            choisi = P.coup_morpion_sans_recherche(rsn)
            info = {"coup": {"case": int(choisi.corps["case"]),
                             "symbole": choisi.corps.get("symbole")},
                    "methode": "heuristique (sans recherche, mode dégradé)",
                    "score": None, "profondeur": 0, "noeuds": 0}
        else:
            raise Refus("MODE_INCONNU", f"mode inconnu : {mode!r} (exact, hasard, heuristique)")
        rsn_coup = RSN("morpion", "coup", dict(info["coup"]))
        apres = _etat_de(M.applique(rsn, rsn_coup).vers_dict())
        d = _resultat_dict(apres)
        return _enveloppe("decision", True, **d, decision=info,
                          trace=[{"etape": "decision", "mode": mode}])
    except Refus as exc:
        return _refus("decision", exc.code, exc.message)


def demo() -> None:
    etat = M.etat_initial().vers_dict()
    r = decision(etat, "exact")
    print(json.dumps({"etat": r.get("etat"), "decision": r.get("decision"),
                      "resultat": r.get("resultat")}, ensure_ascii=False))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args(argv)
    if a.demo:
        demo()
        return 0
    print("usage : --demo (ou via tools.interfaces.console / tools.interfaces.serveur)")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
