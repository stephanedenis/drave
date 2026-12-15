#!/usr/bin/env python3
"""rsn_interface.py — l'interface de la RSN : cinq verbes, la substitution des paradigmes.

LE CONTRAT (voir `docs/theorie/rsn-interface.md`) : un paradigme (formel, flou, probabiliste,
provenance, TMS, Dung) est **substituable** s'il accepte les cinq verbes et rend les mêmes
structures :

  - `assert(affirmation)` → un id stable (idempotent) ;
  - `query(terme)` → {statut, degre, preuve, contexte} — le statut est toujours tri-état
    (`prouve`, `refute`, `inconnu`) — jamais « refusé par défaut » ;
  - `promote(id, preuve)` → le nouveau statut — **sans** preuve, `refuse` ;
  - `explain(id)` → {justification, provenance} — la trace jusqu'à la source ;
  - `context(id)` → {texte, span, version, langue} — le contexte source ne se perd jamais.

ADAPTATEURS ICI : `RSNFlou` (les degrés [0,1], la composition), `RSNProvenance` (le contexte,
l'explain), `RSNFormel` (le noyau : tri-état, égalité, ordre, implication, preuves vérifiées),
et `RSNNatif` (la composition des trois niveaux : noyau + faits flous + provenance). Les
adaptateurs lourds (PSL, ProbLog, Dung) restent à écrire si le besoin est mesuré.
"""
from __future__ import annotations

import json
from typing import Any, Protocol

STATUTS = ("prouve", "refute", "inconnu", "hypothese", "retenu", "ouvert")


def _canon(objet: Any) -> str:
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _id_de(corps: Any) -> str:
    import hashlib
    return "sha256:" + hashlib.sha256(_canon(corps).encode("utf-8")).hexdigest()


def _valide_corps(corps: Any) -> None:
    """Un corps de RSN : JSON canonique, aucun flottant (le flou est dans l'annotation)."""
    if isinstance(corps, float):
        raise ValueError("RSN_FLOTTANT : un flottant dans le corps")
    if isinstance(corps, (bool, int, str)) or corps is None:
        return
    if isinstance(corps, (list, tuple)):
        for v in corps:
            _valide_corps(v)
        return
    if isinstance(corps, dict):
        for k, v in corps.items():
            if not isinstance(k, str):
                raise ValueError("RSN_CLE : clé non textuelle")
            _valide_corps(v)
        return
    raise ValueError(f"RSN_TYPE : type interdit {type(corps).__name__}")


def _valide_contexte(contexte: Any) -> dict:
    """Contexte source structuré : {texte, span, langue, version, ...}.

    Le span est dans les bornes du texte ; les clés supplémentaires (source_id, etc.) sont
    conservées. Un contexte vide est accepté. Refus nommé sinon.
    """
    if contexte is None:
        return {}
    if not isinstance(contexte, dict):
        raise ValueError("RSN_CONTEXTE : contexte non objet")
    if not contexte:
        return {}
    for cle in ("texte", "span", "langue", "version"):
        if cle not in contexte:
            raise ValueError(f"RSN_CONTEXTE : clé absente {cle}")
    texte = contexte["texte"]
    if not isinstance(texte, str):
        raise ValueError("RSN_CONTEXTE : texte non chaîne")
    span = contexte["span"]
    if (not isinstance(span, list) or len(span) != 2
            or any(not isinstance(x, int) or isinstance(x, bool) for x in span)):
        raise ValueError("RSN_CONTEXTE : span invalide")
    if span[0] < 0 or span[1] < span[0] or span[1] > len(texte):
        raise ValueError("RSN_CONTEXTE : span hors bornes du texte")
    if not isinstance(contexte["langue"], str) or not contexte["langue"].strip():
        raise ValueError("RSN_CONTEXTE : langue vide")
    if not isinstance(contexte["version"], str) or not contexte["version"].strip():
        raise ValueError("RSN_CONTEXTE : version vide")
    if "source_id" in contexte and (not isinstance(contexte["source_id"], str)
                                    or not contexte["source_id"].strip()):
        raise ValueError("RSN_CONTEXTE : source_id invalide")
    return dict(contexte)


class RSN(Protocol):
    """Le protocole : les cinq verbes, rien d'autre."""

    def assert_(self, affirmation: dict) -> str: ...
    def query(self, terme: dict | str) -> dict: ...
    def promote(self, id_: str, preuve: dict | None = None) -> str: ...
    def explain(self, id_: str) -> dict: ...
    def context(self, id_: str) -> dict: ...


class RSNBase:
    """Le socle : le stockage, l'idempotence, le tri-état par défaut."""

    def __init__(self) -> None:
        self._aff: dict[str, dict] = {}

    # -- les cinq verbes ---------------------------------------------------
    def assert_(self, affirmation: dict) -> str:
        corps = affirmation.get("corps", {})
        id_ = _id_de(corps)
        if id_ not in self._aff:
            self._aff[id_] = {
                "id": id_,
                "corps": corps,
                "contexte": dict(affirmation.get("contexte", {})),
                "statut": "hypothese",
                "degre": affirmation.get("degre"),
                "provenance": dict(affirmation.get("provenance", {})),
                "falsificateur": affirmation.get("ce_qui_le_refuterait"),
            }
        else:
            # même corps : l'identité est neutre ; on garde la trace des occurrences.
            self._aff[id_].setdefault("occurrences", []).append({
                "contexte": dict(affirmation.get("contexte", {})),
                "degre": affirmation.get("degre"),
                "provenance": dict(affirmation.get("provenance", {})),
            })
        return id_

    def query(self, terme: dict | str) -> dict:
        if isinstance(terme, str) and terme in self._aff:
            a = self._aff[terme]
            return {"statut": self._statut(a), "degre": a.get("degre"),
                    "preuve": a.get("preuve"), "contexte": a.get("contexte", {})}
        # une requête par corps : on cherche
        for a in self._aff.values():
            if a["corps"] == terme:
                return {"statut": self._statut(a), "degre": a.get("degre"),
                        "preuve": a.get("preuve"), "contexte": a.get("contexte", {})}
        return {"statut": "inconnu", "degre": None, "preuve": None, "contexte": {}}

    def promote(self, id_: str, preuve: dict | None = None) -> str:
        a = self._aff.get(id_)
        if a is None:
            return "inconnu"
        if not preuve:
            a["statut"] = a["statut"]  # refuse silencieusement : reste hypothèse
            return "refuse"
        a["preuve"] = preuve
        a["statut"] = "prouve"
        return "prouve"

    def explain(self, id_: str) -> dict:
        a = self._aff.get(id_)
        if a is None:
            return {"justification": None, "provenance": None}
        return {"justification": a.get("preuve"), "provenance": a.get("provenance", {}),
                "falsificateur": a.get("falsificateur")}

    def context(self, id_: str) -> dict:
        a = self._aff.get(id_)
        return dict(a.get("contexte", {})) if a else {}

    # -- la mécanique interne ---------------------------------------------
    def _statut(self, a: dict) -> str:
        s = a.get("statut", "hypothese")
        return s if s in STATUTS else "inconnu"

    def occurrences(self, id_: str) -> list[dict]:
        a = self._aff.get(id_)
        if a is None:
            return []
        out = [{"contexte": a.get("contexte", {}), "degre": a.get("degre"),
                "provenance": a.get("provenance", {})}]
        out.extend(a.get("occurrences", []))
        return out


class RSNFlou(RSNBase):
    """Le flou : les degrés [0,1] et la composition par règles.

    La règle : `compose([regle], [faits])` applique `min` (ET) et `max` (OU) — Zadeh. Aucun
    résultat n'est promu : la composition **produit des hypothèses**, pas des certitudes.
    """

    def compose(self, regles: list[dict], faits: list[str]) -> list[dict]:
        sorties = []
        for r in regles:
            antecedents = r.get("si", [])
            if not antecedents:
                continue
            degres = []
            for a in antecedents:
                q = self.query(a)
                if q["statut"] == "inconnu" or q["degre"] is None:
                    degres = []
                    break
                degres.append(float(q["degre"]))
            if not degres:
                continue
            d = min(degres) if r.get("mode", "et") == "et" else max(degres)
            id_ = self.assert_({"corps": r["alors"], "degre": round(d, 4),
                                "provenance": {"operateur": "compose", "regle": r.get("nom", "")}})
            sorties.append({"id": id_, "degre": round(d, 4), "corps": r["alors"]})
        return sorties


class RSNProvenance(RSNBase):
    """La provenance : le contexte et l'explain complets (RDF-star / PROV-O, en minimal).

    `explain` rend la chaîne complète : l'affirmation, sa provenance, et le contexte source.
    """

    def explain(self, id_: str) -> dict:
        a = self._aff.get(id_)
        if a is None:
            return {"justification": None, "provenance": None, "chaine": []}
        chaine = [{"id": id_, "statut": a["statut"], "provenance": a.get("provenance", {}),
                   "contexte": a.get("contexte", {})}]
        return {"justification": a.get("preuve"), "provenance": a.get("provenance", {}),
                "chaine": chaine, "contexte": a.get("contexte", {}),
                "falsificateur": a.get("falsificateur")}


# ---------------------------------------------------------------------------
# Le noyau formel (Niveau 1 de la RSN) : tri-état, égalité, ordre, implication
# ---------------------------------------------------------------------------

class Noyau:
    """Le noyau : un système formel minimal, sans degré, avec preuves vérifiées.

    - égalité : réflexive, symétrique, transitive (fermeture à la requête) ;
    - ordre strict : transitif, antisymétrique (fermeture à la requête) ;
    - différence : explicite (axiome ou preuve) ; réfute l'égalité ;
    - implication (`si`/`alors`) : modus ponens ;
    - tri-état : `prouve`, `refute`, `inconnu` ; un fait non prouvé est `inconnu` ;
    - aucune preuve n'est acceptée sans vérification : règle connue + prémisses prouvées.
    """

    def __init__(self) -> None:
        self.faits: dict[str, dict] = {}
        self.axiomes: set[str] = set()

    def asserer(self, corps: dict) -> str:
        _valide_corps(corps)
        id_ = _id_de(corps)
        if id_ not in self.faits:
            self.faits[id_] = {"id": id_, "corps": corps, "statut": "hypothese", "preuve": None}
        return id_

    def ajouter_axiome(self, corps: dict) -> str:
        _valide_corps(corps)
        id_ = self.asserer(corps)
        self.axiomes.add(_canon(corps))
        return id_

    def _est_axiome(self, corps: dict) -> bool:
        return _canon(corps) in self.axiomes

    def _direct_prouve(self, id_: str) -> bool:
        a = self.faits.get(id_)
        if a is None:
            return False
        return a.get("statut") == "prouve"

    def _corps_de(self, id_: str) -> dict | None:
        a = self.faits.get(id_)
        return a.get("corps") if a else None

    # -- la vérification des preuves --------------------------------------
    def verifier_preuve(self, id_: str, preuve: dict | None) -> bool:
        if not isinstance(preuve, dict):
            return False
        a = self.faits.get(id_)
        if a is None:
            return False
        corps = a["corps"]
        regle = preuve.get("regle")
        if regle == "axiome":
            return self._est_axiome(corps)
        if not isinstance(corps, dict):
            return False
        t = corps.get("type")
        if regle == "egalite_reflexive":
            if t != "egalite" or "a" not in corps or "b" not in corps:
                return False
            if _canon(corps["a"]) != _canon(corps["b"]):
                return False
            if "terme" in preuve and _canon(preuve["terme"]) != _canon(corps["a"]):
                return False
            return True
        if regle == "egalite_symetrique":
            if t != "egalite" or "a" not in corps or "b" not in corps:
                return False
            pid = preuve.get("premisse")
            if not isinstance(pid, str) or not self._direct_prouve(pid):
                return False
            pc = self._corps_de(pid) or {}
            return (pc.get("type") == "egalite"
                    and _canon(pc.get("a")) == _canon(corps["b"])
                    and _canon(pc.get("b")) == _canon(corps["a"]))
        if regle in ("egalite_transitive", "ordre_transitif"):
            if t != ("egalite" if regle == "egalite_transitive" else "ordre"):
                return False
            if not all(k in corps for k in ("a", "b")):
                return False
            ps = preuve.get("premisses")
            if (not isinstance(ps, list) or len(ps) != 2
                    or any(not isinstance(p, str) or not self._direct_prouve(p) for p in ps)):
                return False
            p1, p2 = self._corps_de(ps[0]) or {}, self._corps_de(ps[1]) or {}
            if regle == "egalite_transitive":
                if p1.get("type") != "egalite" or p2.get("type") != "egalite":
                    return False
                # chaîne a = x et x = b (avec symétrie des prémisses)
                def ext(p):
                    return (_canon(p.get("a")), _canon(p.get("b")))
                a, b = _canon(corps["a"]), _canon(corps["b"])
                e1 = ext(p1)
                e2 = ext(p2)
                for x1, y1 in ((e1[0], e1[1]), (e1[1], e1[0])):
                    for x2, y2 in ((e2[0], e2[1]), (e2[1], e2[0])):
                        if (x1 == a and y1 == x2 and y2 == b) or (x1 == b and y1 == x2 and y2 == a):
                            return True
                return False
            if p1.get("type") != "ordre" or p2.get("type") != "ordre":
                return False
            if not all(k in p1 and k in p2 for k in ("a", "b")):
                return False
            a, b = _canon(corps["a"]), _canon(corps["b"])
            p1a, p1b = _canon(p1["a"]), _canon(p1["b"])
            p2a, p2b = _canon(p2["a"]), _canon(p2["b"])
            return (p1a == a and p1b == p2a and p2b == b) or (p1b == a and p1a == p2a and p2b == b)
        if regle == "modus_ponens":
            ps = preuve.get("premisses")
            if not isinstance(ps, list) or len(ps) != 2:
                return False
            if any(not isinstance(p, str) or not self._direct_prouve(p) for p in ps):
                return False
            pi, pf = self._corps_de(ps[0]) or {}, self._corps_de(ps[1]) or {}
            if pi.get("type") not in ("implication", "regle"):
                pi, pf = pf, pi
            if pi.get("type") not in ("implication", "regle"):
                return False
            if _canon(pi.get("si")) != _canon(pf):
                return False
            return _canon(pi.get("alors")) == _canon(corps)
        return False

    def promouvoir(self, id_: str, preuve: dict | None = None) -> str:
        a = self.faits.get(id_)
        if a is None:
            return "inconnu"
        if not preuve:
            return "refuse"
        if not self.verifier_preuve(id_, preuve):
            return "refuse"
        a["preuve"] = dict(preuve)
        a["statut"] = "prouve"
        return "prouve"

    # -- la fermeture et le tri-état --------------------------------------
    def _preuves_directes(self) -> list[dict]:
        return [a["corps"] for a in self.faits.values() if a.get("statut") == "prouve"]

    def _graphe(self, type_: str):
        aretes: dict[str, set[str]] = {}
        for b in self._preuves_directes():
            if isinstance(b, dict) and b.get("type") == type_ and "a" in b and "b" in b:
                x, y = _canon(b["a"]), _canon(b["b"])
                aretes.setdefault(x, set()).add(y)
                aretes.setdefault(y, set())
                if type_ == "egalite":
                    aretes.setdefault(y, set()).add(x)
        return aretes

    def _chemin(self, type_: str, a: str, b: str) -> list[str] | None:
        """Chemin a→b dans le graphe des faits prouvés (égalité symétrique)."""
        aretes = self._graphe(type_)
        if a == b:
            return [a]
        file = [(a, [a])]
        vus = {a}
        while file:
            x, chemin = file.pop(0)
            for y in sorted(aretes.get(x, ())):
                if y in vus:
                    continue
                if y == b:
                    return chemin + [y]
                vus.add(y)
                file.append((y, chemin + [y]))
        return None

    def requete(self, corps: dict, _profondeur: int = 0) -> dict:
        """Rend {statut: prouve|refute|inconnu, preuve, degre: None} — jamais de degré."""
        _valide_corps(corps)
        if _profondeur > 2:
            return {"statut": "inconnu", "preuve": None, "degre": None}
        if self._est_axiome(corps):
            return {"statut": "prouve", "preuve": {"regle": "axiome"}, "degre": None}
        id_ = _id_de(corps)
        a = self.faits.get(id_)
        if a is not None and a.get("statut") == "prouve":
            return {"statut": "prouve", "preuve": a.get("preuve"), "degre": None}
        if isinstance(corps, dict):
            t = corps.get("type")
            # une négation explicite réfute son contenu (et inversement) — sans récursion
            if t == "non" and "corps" in corps:
                q = self.requete(corps["corps"], _profondeur + 1)
                if q["statut"] == "prouve":
                    return {"statut": "refute", "preuve": {"regle": "negation", "premisse": q["preuve"]}, "degre": None}
                if q["statut"] == "refute":
                    return {"statut": "prouve", "preuve": {"regle": "double_negation"}, "degre": None}
                return {"statut": "inconnu", "preuve": None, "degre": None}
            # une négation directe, stockée ou axiome, réfute le corps (sans appeler requete(non))
            non_body = {"type": "non", "corps": corps}
            if self._est_axiome(non_body):
                return {"statut": "refute", "preuve": {"regle": "negation", "preuve": {"regle": "axiome"}}, "degre": None}
            a_non = self.faits.get(_id_de(non_body))
            if a_non is not None and a_non.get("statut") == "prouve":
                return {"statut": "refute", "preuve": a_non.get("preuve") or {"regle": "negation"}, "degre": None}
            if t == "egalite" and "a" in corps and "b" in corps:
                ca, cb = _canon(corps["a"]), _canon(corps["b"])
                if ca == cb:
                    return {"statut": "prouve", "preuve": {"regle": "egalite_reflexive"}, "degre": None}
                chemin = self._chemin("egalite", ca, cb)
                if chemin is not None:
                    return {"statut": "prouve", "preuve": {"regle": "egalite_fermeture", "chemin": chemin}, "degre": None}
                diff = self.requete({"type": "difference", "a": corps["a"], "b": corps["b"]})
                if diff["statut"] == "inconnu":
                    diff = self.requete({"type": "difference", "a": corps["b"], "b": corps["a"]})
                if diff["statut"] == "prouve":
                    return {"statut": "refute", "preuve": diff["preuve"], "degre": None}
                return {"statut": "inconnu", "preuve": None, "degre": None}
            if t == "ordre" and "a" in corps and "b" in corps:
                ca, cb = _canon(corps["a"]), _canon(corps["b"])
                if ca == cb:
                    return {"statut": "refute", "preuve": {"regle": "ordre_irreflexif"}, "degre": None}
                chemin = self._chemin("ordre", ca, cb)
                if chemin is not None:
                    return {"statut": "prouve", "preuve": {"regle": "ordre_fermeture", "chemin": chemin}, "degre": None}
                if self._chemin("ordre", cb, ca) is not None:
                    return {"statut": "refute", "preuve": {"regle": "ordre_antisymetrie"}, "degre": None}
                return {"statut": "inconnu", "preuve": None, "degre": None}
            if t == "difference" and "a" in corps and "b" in corps:
                if _canon(corps["a"]) == _canon(corps["b"]):
                    return {"statut": "refute", "preuve": {"regle": "difference_reflexive"}, "degre": None}
                return {"statut": "inconnu", "preuve": None, "degre": None}
        return {"statut": "inconnu", "preuve": None, "degre": None}


class RSNFormel(RSNBase):
    """Le niveau 1 de la RSN : le noyau formel exposé par les cinq verbes de l'interface.

    `query` est strictement tri-état (`prouve`, `refute`, `inconnu`) et `degre` vaut toujours
    `None` : le noyau ne stocke aucun [0,1]. `promote` vérifie la preuve par `Noyau`.
    """

    def __init__(self) -> None:
        super().__init__()
        self.noyau = Noyau()

    def assert_(self, affirmation: dict) -> str:
        corps = affirmation.get("corps")
        _valide_corps(corps)
        if not isinstance(corps, dict):
            raise ValueError("RSN_CORPS : le corps doit être un objet")
        id_ = super().assert_(affirmation)
        self.noyau.asserer(corps)
        return id_

    def ajouter_axiome(self, corps: dict) -> str:
        id_ = self.noyau.ajouter_axiome(corps)
        self.noyau.asserer(corps)
        return id_

    def query(self, terme: dict | str) -> dict:
        if isinstance(terme, str) and terme in self._aff:
            corps = self._aff[terme]["corps"]
            ctx = self._aff[terme].get("contexte", {})
        else:
            corps = terme
            ctx = {}
            for a in self._aff.values():
                if a["corps"] == corps:
                    ctx = a.get("contexte", {})
                    break
        q = self.noyau.requete(corps)
        return {"statut": q["statut"], "degre": None, "preuve": q["preuve"], "contexte": ctx}

    def promote(self, id_: str, preuve: dict | None = None) -> str:
        a = self._aff.get(id_)
        if a is None:
            return "inconnu"
        if not preuve:
            return "refuse"
        r = self.noyau.promouvoir(id_, preuve)
        if r == "prouve":
            a["preuve"] = dict(preuve)
            a["statut"] = "prouve"
        return r

    def explain(self, id_: str) -> dict:
        a = self._aff.get(id_)
        if a is None:
            return {"justification": None, "provenance": None, "contexte": {}}
        q = self.noyau.requete(a["corps"])
        return {"justification": q["preuve"], "provenance": a.get("provenance", {}),
                "contexte": a.get("contexte", {}), "statut": q["statut"],
                "falsificateur": a.get("falsificateur")}


class RSNNatif(RSNFormel):
    """La RSN native à trois niveaux : noyau (N1) + faits flous (N2) + affirmations (N3).

    - `N1` (noyau) : preuves vérifiées, tri-état, `degre=None` (RSNFormel) ;
    - `N2` (faits) : degrés [0,1], falsificateur `ce_qui_le_refuterait`, composition min/max ;
    - `N3` (affirmations) : contexte source structuré et validé, provenance/explain.
    L'id d'une affirmation ne dépend que de son corps canonique (jamais du contexte ni du
    degré). La promotion vers `prouve` exige une preuve formelle vérifiée.
    """

    def assert_(self, affirmation: dict) -> str:
        corps = affirmation.get("corps")
        _valide_corps(corps)
        if not isinstance(corps, dict):
            raise ValueError("RSN_CORPS : le corps doit être un objet")
        contexte = _valide_contexte(affirmation.get("contexte"))
        aff = dict(affirmation)
        aff["contexte"] = contexte
        degre = aff.get("degre")
        if degre is not None:
            if isinstance(degre, bool) or not isinstance(degre, (int, float)) or not (0.0 <= float(degre) <= 1.0):
                raise ValueError("RSN_DEGRE : degré hors [0,1]")
        id_ = super().assert_(aff)
        # si le corps est déjà un axiome, le statut formel le donne déjà ; sinon hypothèse
        return id_

    def query(self, terme: dict | str) -> dict:
        if isinstance(terme, str) and terme in self._aff:
            a = self._aff[terme]
            corps = a["corps"]
        else:
            a = None
            for x in self._aff.values():
                if x["corps"] == terme:
                    a = x
                    break
            corps = terme
        q = self.noyau.requete(corps)
        if q["statut"] != "inconnu":
            return {"statut": q["statut"], "degre": None, "preuve": q["preuve"],
                    "contexte": (a.get("contexte", {}) if a else {})}
        if a is not None:
            return {"statut": self._statut(a), "degre": a.get("degre"),
                    "preuve": a.get("preuve"), "contexte": a.get("contexte", {})}
        return {"statut": "inconnu", "degre": None, "preuve": None, "contexte": {}}

    def promote(self, id_: str, preuve: dict | None = None) -> str:
        return super().promote(id_, preuve)

    def compose(self, regles: list[dict], faits: list = None) -> list[dict]:
        """La composition floue (Zadeh min/max) — produit des hypothèses, jamais des preuves."""
        sorties = []
        for r in regles:
            antecedents = r.get("si", [])
            if not antecedents:
                continue
            degres = []
            for a in antecedents:
                q = self.query(a)
                if q["statut"] in ("inconnu", "refute") or q["degre"] is None:
                    degres = []
                    break
                degres.append(float(q["degre"]))
            if not degres:
                continue
            d = min(degres) if r.get("mode", "et") == "et" else max(degres)
            id_ = self.assert_({
                "corps": r["alors"], "degre": round(d, 4),
                "provenance": {"operateur": "compose", "regle": r.get("nom", "")},
                "ce_qui_le_refuterait": r.get("ce_qui_le_refuterait"),
            })
            sorties.append({"id": id_, "degre": round(d, 4), "corps": r["alors"]})
        return sorties

    def explain(self, id_: str) -> dict:
        a = self._aff.get(id_)
        if a is None:
            return {"justification": None, "provenance": None, "contexte": {},
                    "chaine": [], "falsificateur": None}
        q = self.noyau.requete(a["corps"])
        statut = q["statut"] if q["statut"] != "inconnu" else self._statut(a)
        chaine = [{"id": id_, "statut": statut, "provenance": a.get("provenance", {}),
                   "contexte": a.get("contexte", {}), "degre": a.get("degre"),
                   "falsificateur": a.get("falsificateur")}]
        return {"justification": q["preuve"], "provenance": a.get("provenance", {}),
                "contexte": a.get("contexte", {}), "statut": statut,
                "falsificateur": a.get("falsificateur"), "chaine": chaine}


def conformite(impl: RSN) -> dict:
    """Le test de conformité : 5 contrôles, le même pour tout paradigme."""
    base = impl
    aff = {"corps": {"type": "predication", "role": "agent", "forme": "Le chat", "cible": "dort"},
           "contexte": {"texte": "Le chat dort.", "span": [0, 7], "langue": "fr", "version": "t"},
           "degre": 0.62, "provenance": {"operateur": "test"}}
    i1 = base.assert_(aff)
    i2 = base.assert_(aff)
    r = {
        "idempotent": i1 == i2,
        "inconnu_sur_absent": base.query({"type": "absent"})["statut"] == "inconnu",
        "refus_sans_preuve": base.promote(i1) == "refuse",
        "explain_complet": base.explain(i1).get("provenance") is not None,
        "contexte_exact": base.context(i1).get("span") == [0, 7],
    }
    r["conforme"] = all(r.values())
    return r


if __name__ == "__main__":
    for nom, impl in (("RSNBase", RSNBase()), ("RSNFlou", RSNFlou()),
                      ("RSNProvenance", RSNProvenance()),
                      ("RSNFormel", RSNFormel()), ("RSNNatif", RSNNatif())):
        r = conformite(impl)
        print(nom, "→", "CONFORME" if r["conforme"] else "NON CONFORME", r)


# ---------------------------------------------------------------------------
# La passerelle : la RSN d'une annotation entre DANS l'interface
# ---------------------------------------------------------------------------

def depuis_annotation_interface(annotation, impl: "RSNBase | None" = None) -> tuple["RSNBase", list[str]]:
    """Le chemin complet : une `Annotation` (la surface) → les affirmations de l'interface.

    Chaque fait et chaque prédication de la RSN devient une affirmation avec son **contexte
    source** (le texte, le span, la langue) et son **degré** (la confiance de l'étiquette).
    Rend l'implémentation et les ids — l'état est **rejouable** : la même annotation donne les
    mêmes ids.
    """
    from tools.rsn import depuis_annotation

    impl = impl or RSNFlou()
    etat = depuis_annotation(annotation)
    texte = getattr(annotation, "texte", "")
    langue = getattr(annotation, "langue", "und")
    ids = []
    for c in etat.candidats:
        corps = dict(c.corps)
        span = [int(corps.get("debut", 0)), int(corps.get("fin", 0))]
        ids.append(impl.assert_({
            "corps": corps,
            "contexte": {"texte": texte, "span": span, "langue": langue,
                         "version": getattr(annotation, "source", "heuristique")},
            "degre": float(c.annotation.get("confiance", 0.5)),
            "provenance": dict(c.provenance),
        }))
    return impl, ids


def requete_etat(impl: "RSNBase", ids: list[str]) -> dict:
    """L'état d'une RSN : le tri-état de chaque affirmation, les degrés, le contexte."""
    st = [impl.query(i)["statut"] for i in ids]
    deg = [impl.query(i)["degre"] for i in ids]
    return {"n": len(ids), "statuts": {s: st.count(s) for s in set(st)},
            "degre_moyen": round(sum(d for d in deg if d is not None) / max(1, sum(1 for d in deg if d is not None)), 4),
            "ids": ids}
