#!/usr/bin/env python3
"""maths.py — I11 : la façade du solveur mathématique (bloc `tools/bloc_maths.py`).

Surface LaTeX sous-ensemble → AST exact (rationnels en `{num, den}`, aucun flottant dans le
corps), évaluation, dérivation, résolution linéaire ; refus nommés. **Jamais d'`eval`** ;
sympy reste un oracle de test, pas une dépendance d'exécution. Limites : pas d'intégrale, de
somme, de matrice, d'équation non linéaire. Fiche :
[`I11-cas-usage-pilotes.md`](../../docs/pilotage/backlog/I11-cas-usage-pilotes.md).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from fractions import Fraction
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import tools.bloc_maths as BM  # noqa: E402

LONGUEUR_MAX = 4096
TYPES_AST = (tuple, list)


def _enveloppe(operation: str, ok: bool, **champs: Any) -> dict:
    out = {"schema": "drave.maths", "version": 1, "operation": operation,
           "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
    out.update(champs)
    return out


def _refus(operation: str, code: str, message: str) -> dict:
    return _enveloppe(operation, False, refus={"code": code, "message": message})


def _ast_json(noeud: Any) -> Any:
    """AST interne (tuples, Fraction) → arbre JSON sans flottant."""
    if isinstance(noeud, tuple):
        return [_ast_json(x) for x in noeud]
    if isinstance(noeud, Fraction):
        return {"num": noeud.numerator, "den": noeud.denominator}
    if isinstance(noeud, (int, str, bool)) or noeud is None:
        return noeud
    return str(noeud)


def _valeur(v: Any) -> dict:
    if isinstance(v, Fraction):
        texte = str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
        return {"regime": "exact", "valeur": texte}
    if isinstance(v, int) and not isinstance(v, bool):
        return {"regime": "exact", "valeur": str(v)}
    if isinstance(v, float):
        return {"regime": "flottant", "valeur": repr(v)}
    return {"regime": "inconnu", "valeur": str(v)}


def _parse(operation: str, formule: Any, variable: str | None = None,
           variables: dict | None = None) -> tuple[Any, dict | None]:
    if not isinstance(formule, str) or not formule.strip():
        return None, _refus(operation, "FORMULE_REFUSEE", "formule vide ou non textuelle")
    if len(formule) > LONGUEUR_MAX:
        return None, _refus(operation, "FORMULE_TROP_LONGUE",
                            f"formule > {LONGUEUR_MAX} caractères")
    if variable is not None and (not isinstance(variable, str) or len(variable) != 1):
        return None, _refus(operation, "VARIABLE_INVALIDE", "variable : une lettre attendue")
    if variables is not None and not isinstance(variables, dict):
        return None, _refus(operation, "VARIABLES_INVALIDES", "variables : objet attendu")
    try:
        return BM.analyse_latex(formule), None
    except BM.Refus as exc:
        return None, _refus(operation, "FORMULE_REFUSEE", str(exc))
    except (BM.ErreurCalcul, RecursionError) as exc:
        return None, _refus(operation, "ERREUR_CALCUL", str(exc))


def calculer(formule: Any, variables: dict | None = None) -> dict:
    """Évalue une formule ; `variables` est un objet `{nom: entier ou chaîne rationnelle}`."""
    try:
        ast, err = _parse("calculer", formule, variables=variables)
        if err is not None:
            return err
        env: dict[str, Fraction] = {}
        if variables:
            for nom, val in variables.items():
                if not isinstance(nom, str) or len(nom) != 1:
                    return _refus("calculer", "VARIABLE_INVALIDE", f"variable invalide : {nom!r}")
                if isinstance(val, bool) or isinstance(val, float):
                    return _refus("calculer", "VARIABLES_INVALIDES",
                                  "les variables sont exactes (entier ou chaîne rationnelle)")
                try:
                    env[nom] = Fraction(str(val))
                except (ValueError, ZeroDivisionError) as exc:
                    return _refus("calculer", "VARIABLES_INVALIDES",
                                  f"valeur de {nom} invalide : {val!r}")
        valeur = BM.evaluer(ast, env)
        val = _valeur(valeur)
        return _enveloppe("calculer", True, formule=formule, ast=_ast_json(ast),
                          ast_latex=BM.vers_latex(ast), resultat=val,
                          regime=val["regime"], empreinte=BM.empreinte(ast),
                          trace=[{"etape": "analyse"}, {"etape": "evaluation"}],
                          cout={"octets": len(formule.encode("utf-8"))})
    except (BM.Refus, BM.ErreurCalcul, ZeroDivisionError) as exc:
        code = "FORMULE_REFUSEE" if isinstance(exc, BM.Refus) else "ERREUR_CALCUL"
        return _refus("calculer", code, str(exc))
    except RecursionError as exc:
        return _refus("calculer", "ERREUR_CALCUL", f"formule trop profonde : {exc}")


def deriver(formule: Any, variable: str = "x") -> dict:
    """Dérive une formule par rapport à une variable (une lettre)."""
    try:
        ast, err = _parse("deriver", formule, variable=variable)
        if err is not None:
            return err
        derivee = BM.derive(ast, variable)
        return _enveloppe("deriver", True, formule=formule, variable=variable,
                          ast=_ast_json(ast), derivee=_ast_json(derivee),
                          derivee_latex=BM.vers_latex(derivee), empreinte=BM.empreinte(derivee),
                          trace=[{"etape": "analyse"}, {"etape": "derivation"}],
                          cout={"octets": len(formule.encode("utf-8"))})
    except (BM.Refus, BM.ErreurCalcul, ZeroDivisionError) as exc:
        code = "FORMULE_REFUSEE" if isinstance(exc, BM.Refus) else "ERREUR_CALCUL"
        return _refus("deriver", code, str(exc))
    except RecursionError as exc:
        return _refus("deriver", "ERREUR_CALCUL", f"formule trop profonde : {exc}")


def resoudre(equation: Any, variable: str = "x") -> dict:
    """Résout une équation **linéaire** exactement ; refuse le reste en le nommant."""
    try:
        ast, err = _parse("resoudre", equation, variable=variable)
        if err is not None:
            return err
        solution = BM.resous(ast, variable)
        val = _valeur(solution)
        try:
            latex = (f"{BM.vers_latex(ast[1])} = {BM.vers_latex(ast[2])}"
                     if isinstance(ast, tuple) and ast and ast[0] == "eq"
                     else BM.vers_latex(ast))
        except BM.Refus:
            latex = None
        return _enveloppe("resoudre", True, equation=equation, variable=variable,
                          ast=_ast_json(ast), solution=val, regime=val["regime"],
                          ast_latex=latex, empreinte=BM.empreinte(ast),
                          trace=[{"etape": "analyse"}, {"etape": "resolution"}],
                          cout={"octets": len(equation.encode("utf-8"))})
    except (BM.Refus, BM.ErreurCalcul, ZeroDivisionError) as exc:
        code = "FORMULE_REFUSEE" if isinstance(exc, BM.Refus) else "ERREUR_CALCUL"
        return _refus("resoudre", code, str(exc))
    except RecursionError as exc:
        return _refus("resoudre", "ERREUR_CALCUL", f"équation trop profonde : {exc}")


def demo() -> None:
    for op, f in (("calculer", r"\frac{1}{3}+\frac{1}{6}"), ("deriver", "x^2+3x"),
                  ("resoudre", "2x+3=7")):
        fn = {"calculer": calculer, "deriver": deriver, "resoudre": resoudre}[op]
        r = fn(f)
        print(op, f, "->", r.get("resultat") or r.get("derivee_latex") or r.get("solution")
              or r.get("refus"))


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
