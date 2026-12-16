"""commun.py — le socle partagé des modules du programme I.

Le contrat de base est celui de la RSN ([`format-rsn.md`](../../docs/implantation/format-rsn.md)) :
un **corps** canonique, typé, **sans flottant** ; une **annotation** hors empreinte ; une
empreinte SHA-256 du corps canonique ; des **refus nommés**. Aucune dépendance externe.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

TYPES_CORPS = (type(None), bool, int, str, list, dict)
SCHEMA_FORMAT = "drave.format"
SCHEMA_FORMATS = "drave.formats"
VERSION_FORMAT = 1


class Refus(Exception):
    """Un refus nommé : le code dit *pourquoi*, le message nomme le contexte."""

    def __init__(self, code: str, message: str = "") -> None:
        self.code = str(code)
        self.message = message or self.code
        super().__init__(f"{self.code}: {self.message}")

    def vers_dict(self) -> dict:
        return {"code": self.code, "message": self.message}


def canon(valeur: Any) -> Any:
    """Canonicalise récursivement : clés triées, tuples en listes, aucun flottant."""
    if isinstance(valeur, float):
        raise Refus("CORPS_FLOTTANT", "un flottant est interdit dans le corps")
    if isinstance(valeur, dict):
        return {str(k): canon(x) for k, x in sorted(valeur.items(), key=lambda kv: str(kv[0]))}
    if isinstance(valeur, (list, tuple)):
        return [canon(x) for x in valeur]
    return valeur


def canon_json(valeur: Any) -> str:
    """Le JSON canonique : clés triées, séparateurs compacts, UTF-8."""
    return json.dumps(canon(valeur), ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def empreinte(valeur: Any) -> str:
    """L'empreinte SHA-256 du corps canonique."""
    return hashlib.sha256(canon_json(valeur).encode("utf-8")).hexdigest()


def valide_corps(valeur: Any, chemin: str = "corps") -> None:
    """Vérifie le contrat de type d'un corps : JSON restreint, sans flottant."""
    if isinstance(valeur, float):
        raise Refus("CORPS_FLOTTANT", f"flottant interdit dans {chemin}")
    if isinstance(valeur, bool) or valeur is None or isinstance(valeur, (int, str)):
        return
    if isinstance(valeur, (list, tuple)):
        for i, x in enumerate(valeur):
            valide_corps(x, f"{chemin}[{i}]")
        return
    if isinstance(valeur, dict):
        for k, x in valeur.items():
            if not isinstance(k, str):
                raise Refus("CORPS_CLE", f"clé non textuelle dans {chemin}")
            valide_corps(x, f"{chemin}.{k}")
        return
    raise Refus("CORPS_TYPE", f"type interdit dans {chemin} : {type(valeur).__name__}")


def valide_annotation(annotation: Any) -> dict:
    """L'annotation est un objet JSON ; les flottants y sont permis (le bruit, pas le sens)."""
    if annotation is None:
        return {}
    if not isinstance(annotation, dict):
        raise Refus("ANNOTATION_INVALIDE", "l'annotation doit être un objet")
    for k in annotation:
        if not isinstance(k, str):
            raise Refus("ANNOTATION_INVALIDE", "clé d'annotation non textuelle")
    return dict(annotation)


def enveloppe(schema: str, version: int, operation: str, format_id: str | None,
              ok: bool, *, corps: Any = None, annotation: dict | None = None,
              empreinte_: str | None = None, surface: Any = None,
              candidats: list | None = None, refus: dict | None = None,
              trace: list | None = None, cout: dict | None = None, **extra: Any) -> dict:
    """L'enveloppe commune d'une réponse de module : schema, version, opération, refus."""
    out = {
        "schema": schema,
        "version": version,
        "operation": operation,
        "ok": bool(ok),
        "format": format_id,
        "surface": surface,
        "corps": corps,
        "annotation": annotation or {},
        "empreinte": empreinte_,
        "candidats": candidats or [],
        "refus": refus,
        "trace": trace or [],
        "cout": cout or {},
    }
    out.update(extra)
    return out


def enveloppe_refus(schema: str, version: int, operation: str, format_id: str | None,
                    refus: dict, *, trace: list | None = None, cout: dict | None = None,
                    **extra: Any) -> dict:
    return enveloppe(schema, version, operation, format_id, False,
                     refus=refus, trace=trace, cout=cout, **extra)
