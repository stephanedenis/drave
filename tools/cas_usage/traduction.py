#!/usr/bin/env python3
"""traduction.py — I11 : le contrat `BlocTraduction` honnête (mode déclaré, refus nommé).

Trois modes, **jamais implicites** :

- `natif-rsn` : la cible ; le décodeur RSN est aujourd'hui sous le plancher chrF 39,6 →
  **refus nommé** `TRADUCTION_NON_FIDELE` (jamais une sortie fausse) ;
- `professeur-api` : **opt-in**, clé côté serveur, client injecté (`client(texte, de, vers)`)
  ou refus `PROFESSEUR_INDISPONIBLE` / `CLE_ABSENTE` ; la RSN source est publiée en
  observation (`rsn_utilisee: false`) ;
- `auto` : natif s'il est fidèle (non), sinon professeur s'il y a un client/clé, sinon refus ;
- `cascade` : pas implémenté → `MODE_NON_IMPLEMENTE`.

Fiche : [`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.commun import Refus  # noqa: E402

MODES = ("auto", "natif", "professeur", "cascade")
LANGUES = ("fr", "en", "de", "es")
PLANCHER_CHRF = 39.6
VERSION = "0.1.0"


def _enveloppe(operation: str, ok: bool, **champs: Any) -> dict:
    out = {"schema": "drave.traduction", "version": 1, "operation": operation,
           "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
    out.update(champs)
    return out


def _refus(operation: str, mode: str, code: str, message: str, **champs: Any) -> dict:
    return _enveloppe(operation, False, mode=mode, refus={"code": code, "message": message},
                      **champs)


def _rsn_source(texte: str, langue: str) -> dict | None:
    """RSN source en observation (annotation hors empreinte) ; None si indisponible."""
    try:
        import tools.bloc_linguistique as bl
        return bl.Heuristique().analyser(texte, langue).json()
    except Exception:  # noqa: BLE001 — l'observation ne doit pas casser le contrat
        return None


def _cle_presente() -> bool:
    return bool(os.environ.get("DEEPSEEK_API_KEY")) or os.path.exists(
        os.path.expanduser("~/.config/drave/deepseek.key"))


def traduire(texte: Any, de: Any, vers: Any, mode: str = "auto",
             client: Callable[[str, str, str], Any] | None = None,
             cache: dict | None = None) -> dict:
    """Traduit (ou refuse) selon un mode déclaré ; la RSN source est une observation."""
    if not isinstance(texte, str) or not texte.strip():
        return _refus("traduire", str(mode), "TEXTE_VIDE", "texte vide ou non textuel")
    if not isinstance(de, str) or not isinstance(vers, str) or de not in LANGUES or vers not in LANGUES:
        return _refus("traduire", str(mode), "LANGUE_NON_SUPPORTEE",
                      f"langues pilotes : {', '.join(LANGUES)}")
    if mode not in MODES:
        return _refus("traduire", str(mode), "MODE_INCONNU",
                      f"mode inconnu : {mode!r} ({', '.join(MODES)})")
    rsn = _rsn_source(texte, de)
    trace: list[dict] = [{"etape": "rsn_source", "disponible": rsn is not None}]
    fidelite = {"miroir": None, "chrf": None, "plancher": PLANCHER_CHRF}
    base = {"texte_source": texte, "de": de, "vers": vers, "rsn_source": rsn,
            "rsn_utilisee": False, "fidelite": fidelite,
            "cout": {"octets_source": len(texte.encode("utf-8"))}}
    modele_natif = {"nom": "drave-n1-rsn", "version": VERSION}
    if mode in ("natif", "auto", "cascade"):
        if mode == "cascade":
            return _refus("traduire", mode, "MODE_NON_IMPLEMENTE",
                          "mode cascade : non implémenté", **base, trace=trace)
        if mode == "natif":
            return _refus("traduire", mode, "TRADUCTION_NON_FIDELE",
                          "le décodeur natif RSN est sous le plancher chrF 39,6 : refus honnête",
                          modele=modele_natif, **base, trace=trace)
        # auto : le natif n'est pas fidèle ; on tente le professeur si un client existe
        if client is None:
            code = "PROFESSEUR_INDISPONIBLE" if _cle_presente() else "CLE_ABSENTE"
            return _refus("traduire", "auto", code,
                          "aucun décodeur natif fidèle ; le mode professeur exige un client/clé",
                          modele=modele_natif, **base, trace=trace)
    if mode in ("professeur", "auto"):
        if client is None:
            code = "PROFESSEUR_INDISPONIBLE" if _cle_presente() else "CLE_ABSENTE"
            return _refus("traduire", mode, code,
                          "mode professeur : client indisponible (clé/cache côté serveur)",
                          modele={"nom": "professeur-api", "version": "injecte"}, **base,
                          trace=trace)
        cle_cache = None
        if cache is not None:
            import hashlib
            cle_cache = hashlib.sha256(f"{de}|{vers}|{texte}".encode("utf-8")).hexdigest()
            if cle_cache in cache:
                entree = cache[cle_cache]
                trace.append({"etape": "professeur", "cache": True})
                return _enveloppe("traduire", True, mode="professeur-api",
                                  texte_cible=entree["texte_cible"],
                                  modele=entree.get("modele", {"nom": "professeur-api",
                                                              "version": "cache"}),
                                  **base, trace=trace)
        try:
            sortie = client(texte, de, vers)
        except Exception as exc:  # noqa: BLE001 — l'erreur du professeur est un refus nommé
            return _refus("traduire", mode, "PROFESSEUR_ERREUR",
                          f"appel du professeur en échec : {type(exc).__name__}",
                          modele={"nom": "professeur-api", "version": "injecte"},
                          **base, trace=trace + [{"etape": "professeur", "erreur": True}])
        if isinstance(sortie, str):
            cible, modele = sortie, {"nom": "professeur-api", "version": "injecte"}
        elif isinstance(sortie, dict) and isinstance(sortie.get("texte"), str):
            cible = sortie["texte"]
            modele = sortie.get("modele") or {"nom": "professeur-api", "version": "injecte"}
        else:
            return _refus("traduire", mode, "PROFESSEUR_ERREUR",
                          "réponse du professeur inexploitable",
                          modele={"nom": "professeur-api", "version": "injecte"},
                          **base, trace=trace)
        trace.append({"etape": "professeur", "cache": False})
        if cache is not None and cle_cache is not None:
            cache[cle_cache] = {"texte_cible": cible, "modele": modele}
        return _enveloppe("traduire", True, mode="professeur-api", texte_cible=cible,
                          modele=modele, **base, trace=trace)
    return _refus("traduire", mode, "MODE_INCONNU", f"mode inconnu : {mode!r}")


def demo() -> None:
    for mode in ("natif", "auto", "professeur"):
        r = traduire("Le chat dort.", "fr", "en", mode)
        print(mode, "->", "ok" if r["ok"] else r["refus"]["code"])
    r = traduire("Le chat dort.", "fr", "en", "professeur",
                 client=lambda t, de, v: {"texte": "The cat sleeps.", "modele": {"nom": "faux"}})
    print("professeur (client simulé) ->", r.get("texte_cible"), "rsn_utilisee=", r.get("rsn_utilisee"))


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
