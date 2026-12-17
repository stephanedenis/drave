#!/usr/bin/env python3
"""rsn_blocs.py — N6.6f : le moteur exécute les blocs `identite` et `flou` sur un texte.

POURQUOI. La composition des trois mondes (N6.6e) était **outillée** par `compose_sens.py`,
pas **exécutée par le moteur** : un script lisait la surface, calculait le corps et les
degrés, et le moteur ne connaissait que le refus d'un `rsn` invalide (`--rsn`, N6.6c).
Ce module porte les deux blocs classiques du contrat (`docs/implantation/format-rsn.md` § 7) :

  - **`identite`** (M, mathématique, déterministe) : `atomes`, `ordre`, `niveaux` → le corps
    exact, le produit de premiers (`produit`) et le hash (`SHA-256` du corps canonique) ;
  - **`flou`** (F, degrés, déterministe) : les degrés V14 et la couverture du lexique →
    `statut_l3` (τ_haut mesuré, 0,01), `inconnu`, `couverture` — l'absence n'est certifiée
    que si la couverture est complète.

L'entrée des deux blocs est **la même** : ce que l'instrument rend de la surface
(`rsn_atomes.surface`). Le moteur (`tools/drvm_infere.py --rsn-texte/--rsn-fichier`)
exécute la configuration de blocs demandée, assemble le document RSN, le **vérifie** avec le
codec et **trace** l'identité dans le rejeu. Un `kind` inconnu, un bloc dupliqué ou une
composition incomplète sont **refusés** (`RSN_BLOC`, code 3) — jamais ignorés.

LE CONTRÔLE NÉGATIF. Un kind inconnu est refusé ; un document corrompu reste refusé ; le
mélange de mots garde le produit et change le hash ; deux exécutions rendent le même
document et la même trace.

USAGE.
  python3 tools/rsn_blocs.py --texte "La France est un pays"
  python3 tools/rsn_blocs.py --mesure --articles 3 --json reports/rsn-blocs.json
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import io
import json
import math
import pathlib
import subprocess
import sys
import tempfile
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
from tools.rsn_codec import (  # noqa: E402
    PREMIER, SYMBOLES, canonique, encoder, produit as produit_codec, sha, verifier,
)
from tools.rsn_atomes import charger_decomposeur, melange_mots, surface  # noqa: E402

TAU_HAUT = 0.01          # seuil Ł3 mesuré (flou-calibration, N6.2c)
BLOCS_CONNUS = ("identite", "flou", "preuve")
BLOCS_REQUIS = ("identite", "flou")
# Entrée STRUCTURÉE (N6.6f suite) : ce que le moteur Rust reçoit par `--rsn-entree`,
# et que `executer_sur_entree` accepte telle quelle pour la parité octet pour octet.
CLES_ENTREE = frozenset({"atomes", "ordre", "niveaux", "degres", "inconnus", "contenus",
                         "confiance", "fonction", "langue", "jetons"})
# Bloc `preuve` (N6.6f, suite) : le contrat typé de `bloc_preuve.py` — une preuve CIC,
# son type en de Bruijn et l'empreinte sha256(preuve || type). Le document RSN (optionnel
# ou produit par identite/flou) est vérifié et son identité est liée au verdict.
CLES_PREUVE = frozenset({"preuve_hex", "type_hex", "empreinte"})
_NOYAU_PREUVE = None


class RefusBloc(ValueError):
    """Un refus nommé du moteur de blocs — `code` suit la table de `format-rsn.md` § 6."""

    def __init__(self, code: str, message: str = ""):
        self.code = code
        self.message = message
        super().__init__(f"{code}{(' : ' + message) if message else ''}")


def charger_instrument():
    """Charge le décomposeur sans polluer la sortie du moteur (il imprime son chargement)."""
    with contextlib.redirect_stdout(io.StringIO()):
        return charger_decomposeur()


def instrumenter(decomp, texte: str) -> dict:
    """L'instrument : ce que la surface rend, avant les mondes M et F.

    Une seule lecture du texte pour les deux blocs — identite ne relit pas les degrés,
    flou ne relit pas l'ordre.
    """
    with contextlib.redirect_stdout(io.StringIO()):
        s = surface(decomp, texte)
    return {
        "texte": texte,
        "jetons": s["jetons"], "contenus": s["contenus"],
        "comptes": dict(s["comptes"]), "sequence": "".join(s["sequence"]),
        "roles": list(s["roles"]), "degres": dict(s["degres"]),
        "inconnus": s["inconnus"], "confiances": list(s["confiances"]),
    }


def normaliser_blocs(blocs=None, requis=BLOCS_REQUIS) -> list[dict]:
    """Accepte `"identite,flou"`, `["identite", "flou"]` ou `[{"id","kind"}, ...]`."""
    if blocs is None:
        blocs = list(BLOCS_REQUIS if requis is None else requis)
    if isinstance(blocs, str):
        blocs = [x.strip() for x in blocs.split(",") if x.strip()]
    if not isinstance(blocs, list) or not blocs:
        raise RefusBloc("RSN_BLOC", "aucun bloc à exécuter")
    config = []
    for b in blocs:
        if isinstance(b, str):
            id_, kind = b, b
        elif isinstance(b, dict):
            id_, kind = b.get("id"), b.get("kind")
            if not isinstance(id_, str) or not id_ or not isinstance(kind, str):
                raise RefusBloc("RSN_BLOC", f"bloc mal formé : {b!r}")
        else:
            raise RefusBloc("RSN_BLOC", f"bloc mal formé : {b!r}")
        if not isinstance(id_, str) or not id_:
            raise RefusBloc("RSN_BLOC", f"identifiant de bloc invalide : {id_!r}")
        if kind not in BLOCS_CONNUS:
            raise RefusBloc("RSN_BLOC", f"kind de bloc inconnu : {kind}")
        config.append({"id": id_, "kind": kind})
    ids = [b["id"] for b in config]
    if len(set(ids)) != len(ids):
        raise RefusBloc("RSN_BLOC", "bloc dupliqué : " + ", ".join(sorted({x for x in ids if ids.count(x) > 1})))
    kinds = [b["kind"] for b in config]
    if len(set(kinds)) != len(kinds):
        raise RefusBloc("RSN_BLOC", "kind dupliqué : " + ", ".join(sorted({x for x in kinds if kinds.count(x) > 1})))
    manque = [k for k in requis if k not in kinds]
    if manque:
        raise RefusBloc("RSN_BLOC", "composition incomplète, blocs manquants : " + ", ".join(manque))
    return config


def _normaliser_entree(entree: dict) -> dict:
    """Normalise l'entrée interne du décomposeur OU l'entrée structurée `--rsn-entree`.

    L'entrée structurée porte `{atomes, ordre, niveaux, degres, inconnus, contenus}`
    et, en option, `confiance`, `fonction`, `langue` (et `jetons`). Elle est refusée
    si une clé est inconnue, absente ou mal typée — jamais lue à moitié.
    """
    if not isinstance(entree, dict):
        raise RefusBloc("RSN_ENTREE", "l'entrée doit être un objet")
    if "comptes" in entree or "sequence" in entree or "roles" in entree:
        # entrée INTERNE de l'instrument (rsn_atomes.surface) : comportement inchangé.
        for cle in ("comptes", "sequence", "roles", "degres", "inconnus", "contenus"):
            if cle not in entree:
                raise RefusBloc("RSN_ENTREE", f"clé absente : {cle}")
        jetons = int(entree.get("jetons", len(str(entree["sequence"]))))
        contenus = int(entree["contenus"])
        confiances = [float(x) for x in entree.get("confiances", [])]
        confiance = round(sum(confiances) / len(confiances), 4) if confiances else None
        fonction = round((jetons - contenus) / max(jetons, 1), 4)
        return {
            "comptes": dict(entree["comptes"]), "sequence": str(entree["sequence"]),
            "roles": list(entree["roles"]), "degres": dict(entree["degres"]),
            "inconnus": int(entree["inconnus"]), "contenus": contenus, "jetons": jetons,
            "confiance": confiance, "fonction": fonction,
            "langue": str(entree.get("langue", "eng")),
        }
    inconnues = sorted(set(entree) - CLES_ENTREE)
    if inconnues:
        raise RefusBloc("RSN_ENTREE", "clé inconnue dans l'entrée : " + ", ".join(inconnues))
    for cle in ("atomes", "ordre", "niveaux", "degres", "inconnus", "contenus"):
        if cle not in entree:
            raise RefusBloc("RSN_ENTREE", f"clé absente : {cle}")
    atomes = entree["atomes"]
    if not isinstance(atomes, dict):
        raise RefusBloc("RSN_ENTREE", "atomes doit être un objet")
    for s, n in atomes.items():
        if s not in PREMIER:
            raise RefusBloc("RSN_ATOME", f"atome inconnu : {s}")
        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise RefusBloc("RSN_COMPTE", f"compte invalide pour {s} : {n!r}")
    ordre = entree["ordre"]
    if not isinstance(ordre, str):
        raise RefusBloc("RSN_ENTREE", "ordre doit être une chaîne")
    niveaux = entree["niveaux"]
    if not isinstance(niveaux, list) or any(not isinstance(x, str) for x in niveaux):
        raise RefusBloc("RSN_NIVEAUX", "niveaux doit être une liste de chaînes")
    degres = entree["degres"]
    if not isinstance(degres, dict):
        raise RefusBloc("RSN_ENTREE", "degres doit être un objet")
    for s, v in degres.items():
        if s not in PREMIER:
            raise RefusBloc("RSN_ATOME", f"atome inconnu dans degres : {s}")
        if (not isinstance(v, (int, float)) or isinstance(v, bool)
                or not math.isfinite(float(v))):
            raise RefusBloc("RSN_ENTREE", f"degré invalide pour {s} : {v!r}")
    inconnus, contenus = entree["inconnus"], entree["contenus"]
    for ou, v in (("inconnus", inconnus), ("contenus", contenus)):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            raise RefusBloc("RSN_ENTREE", f"{ou} invalide : {v!r}")
    jetons = entree.get("jetons", len(ordre))
    if not isinstance(jetons, int) or isinstance(jetons, bool) or jetons < 0:
        raise RefusBloc("RSN_ENTREE", f"jetons invalide : {jetons!r}")
    confiance = entree.get("confiance")
    if confiance is not None:
        if (not isinstance(confiance, (int, float)) or isinstance(confiance, bool)
                or not math.isfinite(float(confiance))):
            raise RefusBloc("RSN_ENTREE", f"confiance invalide : {confiance!r}")
        confiance = float(confiance)
    if entree.get("fonction") is not None:
        fonction = entree["fonction"]
        if (not isinstance(fonction, (int, float)) or isinstance(fonction, bool)
                or not math.isfinite(float(fonction))):
            raise RefusBloc("RSN_ENTREE", f"fonction invalide : {fonction!r}")
        fonction = float(fonction)
    else:
        fonction = round((jetons - contenus) / max(jetons, 1), 4)
    langue = entree.get("langue", "eng")
    if not isinstance(langue, str):
        raise RefusBloc("RSN_ENTREE", "langue doit être une chaîne")
    return {
        "comptes": dict(atomes), "sequence": ordre, "roles": list(niveaux),
        "degres": {s: float(v) for s, v in degres.items()},
        "inconnus": inconnus, "contenus": contenus, "jetons": jetons,
        "confiance": confiance, "fonction": fonction, "langue": langue,
    }


def bloc_identite(entree: dict) -> dict:
    """M — le corps exact, le produit de premiers, le hash du corps canonique."""
    corps = {
        "atomes": {a: int(n) for a, n in entree["comptes"].items() if int(n) > 0},
        "ordre": str(entree["sequence"]),
        "niveaux": list(entree["roles"]),
    }
    p = produit_codec(corps["atomes"])
    h = sha(canonique(corps))
    return {"corps": corps, "identites": {"produit": str(p), "hash": h}, "sha256": h}


def bloc_flou(entree: dict, tau: float = TAU_HAUT) -> dict:
    """F — les degrés, l'inconnu, la couverture et le statut Ł3 (règle mesurée, N6.2c)."""
    inconnus, contenus = int(entree["inconnus"]), int(entree["contenus"])
    inconnu = round(inconnus / max(contenus, 1), 4)
    couverture = round(1.0 - inconnus / max(contenus, 1), 4)
    # le seuil compare le degré de l'instrument (non arrondi) ; l'annotation est arrondie à 6.
    statut_l3 = {
        a: ("vrai" if v >= tau else ("inconnu" if v > 0 or inconnus else "faux"))
        for a, v in entree["degres"].items()
    }
    if "confiance" in entree:
        confiance = entree["confiance"]
    else:  # appel direct avec l'ancienne entrée interne
        confiances = entree.get("confiances", [])
        confiance = round(sum(confiances) / len(confiances), 4) if confiances else None
    if entree.get("fonction") is not None:
        fonction = entree["fonction"]
    else:
        jetons = int(entree["jetons"])
        fonction = round((jetons - contenus) / max(jetons, 1), 4)
    return {
        "degres": {a: round(v, 6) for a, v in entree["degres"].items()},
        "statut_l3": statut_l3, "inconnu": inconnu, "couverture": couverture,
        "tau_haut": tau, "confiance": confiance, "fonction": fonction,
        "langue": entree.get("langue", "eng"),
    }


def charger_noyau_preuve():
    """Charge le noyau CIC (corpus d'or) une seule fois, sans polluer la sortie."""
    global _NOYAU_PREUVE
    if _NOYAU_PREUVE is None:
        from tools.bloc_preuve import charger as _charger_preuve
        with contextlib.redirect_stdout(io.StringIO()):
            env = _charger_preuve()
        _NOYAU_PREUVE = env["noyau"]
    return _NOYAU_PREUVE


def _extraire_preuve(entree) -> tuple[dict, dict | None]:
    """Sépare le contrat de preuve `{preuve_hex, type_hex, empreinte}` du document RSN.

    Formes acceptées : plate (`{preuve_hex, type_hex, empreinte[, rsn]}`) ou
    enveloppée (`{preuve: {...}, rsn: {...}}`). Clés fermées : une clé inconnue
    est un refus nommé (`PREUVE_CLE`), jamais un champ ignoré.
    """
    if not isinstance(entree, dict):
        raise RefusBloc("PREUVE_ENTREE", "la preuve doit être un objet")
    if "preuve" in entree:
        plates = sorted(set(entree) - {"preuve", "rsn"})
        if plates:
            raise RefusBloc("PREUVE_CLE", "clé inconnue dans la preuve : " + ", ".join(plates))
        payload = entree["preuve"]
        if not isinstance(payload, dict):
            raise RefusBloc("PREUVE_ENTREE", "preuve doit être un objet")
        inconnues = sorted(set(payload) - CLES_PREUVE)
        if inconnues:
            raise RefusBloc("PREUVE_CLE", "clé inconnue dans la preuve : " + ", ".join(inconnues))
        doc_rsn = entree.get("rsn")
        if "rsn" in entree and not isinstance(doc_rsn, dict):
            raise RefusBloc("RSN_FORMAT", "document RSN de la preuve refusé")
        return dict(payload), doc_rsn
    inconnues = sorted(set(entree) - CLES_PREUVE - {"rsn"})
    if inconnues:
        raise RefusBloc("PREUVE_CLE", "clé inconnue dans la preuve : " + ", ".join(inconnues))
    payload = {k: entree[k] for k in CLES_PREUVE if k in entree}
    doc_rsn = entree.get("rsn")
    if "rsn" in entree and not isinstance(doc_rsn, dict):
        raise RefusBloc("RSN_FORMAT", "document RSN de la preuve refusé")
    return payload, doc_rsn


def bloc_preuve(preuve: dict, noyau, rsn_doc: dict | None = None) -> dict:
    """Le bloc `preuve` dans le moteur : même juge que `tools/bloc_preuve.py` (parité).

    Le document RSN, s'il est fourni, est vérifié par le codec et son identité est
    liée au verdict. Le verdict et le code sont exactement ceux du bloc séparé.
    """
    if not isinstance(preuve, dict):
        raise RefusBloc("PREUVE_ENTREE", "la preuve doit être un objet")
    inconnues = sorted(set(preuve) - CLES_PREUVE)
    if inconnues:
        raise RefusBloc("PREUVE_CLE", "clé inconnue dans la preuve : " + ", ".join(inconnues))
    rsn_sha = None
    if rsn_doc is not None:
        refus = verifier(rsn_doc)
        if refus:
            raise RefusBloc(",".join(refus), "document RSN de la preuve refusé")
        rsn_sha = rsn_doc.get("sha256")
    from tools.bloc_preuve import juger as _juger_preuve
    r = _juger_preuve(preuve, noyau)
    out = {"verdict": r["verdict"], "code": r["code"], "rsn_valide": rsn_doc is not None}
    if rsn_sha is not None:
        out["rsn_sha256"] = rsn_sha
    return out


def _composer_doc(ident: dict, flou: dict) -> dict:
    """Assemble et vérifie le document RSN depuis les sorties des blocs identite/flou."""
    annotation = {
        "degres": flou["degres"], "confiance": flou["confiance"],
        "inconnu": flou["inconnu"], "couverture": flou["couverture"],
        "fonction": flou["fonction"], "langue": flou["langue"],
        "statut_l3": flou["statut_l3"],
    }
    doc = encoder(ident["corps"], annotation)
    if doc["identites"] != ident["identites"] or doc["sha256"] != ident["sha256"]:
        raise RefusBloc("RSN_HASH", "l'identité du bloc identite diffère du codec")
    refus = verifier(doc)
    if refus:
        raise RefusBloc(",".join(refus), "le document composé est refusé")
    return doc


def executer_preuve(entree: dict, blocs=None) -> dict:
    """Exécute le bloc `preuve` seul sur une entrée `{preuve, rsn}` (ou plate)."""
    config = normaliser_blocs(blocs if blocs is not None else ["preuve"], requis=("preuve",))
    if [b["kind"] for b in config] != ["preuve"]:
        raise RefusBloc("RSN_BLOC", "le mode preuve exécute le bloc preuve seul")
    return executer_sur_entree(entree, config, requis=("preuve",))


def executer_sur_entree(entree: dict, blocs=None, tau: float = TAU_HAUT,
                        preuve: dict | None = None, requis=BLOCS_REQUIS) -> dict:
    """Exécute les blocs sur une entrée déjà lue, assemble et vérifie le document RSN.

    Le bloc `preuve` (optionnel en composition, seul en mode `executer_preuve`)
    reçoit le contrat de preuve et le document RSN produit (ou fourni dans `rsn`).
    """
    config = normaliser_blocs(blocs, requis=requis)
    kinds = [b["kind"] for b in config]
    besoin_surface = any(k in ("identite", "flou") for k in kinds)
    if not besoin_surface and kinds != ["preuve"]:
        raise RefusBloc("RSN_BLOC", "composition de blocs non exécutable")
    payload_preuve, rsn_preuve = None, None
    if "preuve" in kinds:
        if preuve is not None:
            source = preuve
        elif besoin_surface and "preuve" in entree:
            source = {"preuve": entree["preuve"]}
        elif not besoin_surface:
            source = entree
        else:
            raise RefusBloc("RSN_ENTREE", "clé absente : preuve")
        payload_preuve, rsn_preuve = _extraire_preuve(source)
    if besoin_surface:
        if "preuve" in entree:
            if "preuve" not in kinds:
                raise RefusBloc("RSN_ENTREE", "clé inconnue dans l'entrée : preuve")
            entree = {k: v for k, v in entree.items() if k != "preuve"}
        entree = _normaliser_entree(entree)
    doc = None
    if "preuve" in kinds and besoin_surface and rsn_preuve is None:
        # le bloc preuve reçoit le document RSN que identite+flou composent, quel que
        # soit l'ordre déclaré des blocs : on l'assemble ici (déterministe, même codec).
        ident_p, flou_p = bloc_identite(entree), bloc_flou(entree, tau)
        rsn_preuve = _composer_doc(ident_p, flou_p)
    sorties, trace, durees = {}, [], {}
    noyau = None
    for b in config:
        t0 = time.perf_counter()
        if b["kind"] == "identite":
            out = bloc_identite(entree)
            synthese = {"hash": out["sha256"], "produit_chiffres": len(out["identites"]["produit"])}
        elif b["kind"] == "flou":
            out = bloc_flou(entree, tau)
            synthese = {
                "statut_l3": {k: sum(1 for v in out["statut_l3"].values() if v == k)
                              for k in ("vrai", "inconnu", "faux")},
                "inconnu": out["inconnu"], "couverture": out["couverture"],
            }
        else:
            if noyau is None:
                noyau = charger_noyau_preuve()
            out = bloc_preuve(payload_preuve, noyau, rsn_preuve)
            synthese = {"verdict": out["verdict"], "code": out["code"],
                        "rsn_valide": out["rsn_valide"]}
            if "rsn_sha256" in out:
                synthese["rsn_sha256"] = out["rsn_sha256"]
        durees[b["kind"]] = round((time.perf_counter() - t0) * 1000.0, 3)
        sorties[b["kind"]] = out
        trace.append({"id": b["id"], "kind": b["kind"], "sortie": synthese})
    if besoin_surface:
        doc = _composer_doc(sorties["identite"], sorties["flou"])
    trace_totale = {
        "blocs": trace,
        "hash": doc["sha256"] if doc is not None else None,
        "produit": doc["identites"]["produit"] if doc is not None else None,
    }
    return {
        "doc": doc,
        "trace": trace_totale,
        "sorties": sorties, "durees_ms": durees, "config": config,
        "entree": {k: v for k, v in entree.items() if k != "texte"} if besoin_surface else {},
    }


def executer_blocs(texte: str, blocs=None, decomp=None, entree: dict | None = None,
                   preuve: dict | None = None) -> dict:
    """Le point d'entrée du moteur : un texte (ou une entrée) → un document RSN exécuté."""
    if entree is None:
        if decomp is None:
            decomp, _ = charger_instrument()
        entree = instrumenter(decomp, texte)
    res = executer_sur_entree(entree, blocs, preuve=preuve)
    res["texte"] = texte
    return res


def composer(decomp, texte: str) -> dict:
    """La composition M → F → N (N6.6e) par les mêmes blocs que le moteur (N6.6f).

    Rend la forme attendue par `compose_sens.py` et `drave_quotidien.py compose` : les
    identités, les degrés, les statuts, la cohérence et le document.
    """
    r = executer_blocs(texte, ["identite", "flou"], decomp=decomp)
    doc = r["doc"]
    atomes_corps = set(doc["corps"]["atomes"])
    atomes_degres = {a for a, v in doc["annotation"]["degres"].items() if v > 0}
    statuts = doc["annotation"]["statut_l3"]
    n_vrai = sum(1 for s in statuts.values() if s == "vrai")
    n_inconnu = sum(1 for s in statuts.values() if s == "inconnu")
    n_faux = sum(1 for s in statuts.values() if s == "faux")
    refus = verifier(doc)
    coherence = {
        "atomes_corps_inclus_degres": atomes_corps <= atomes_degres,
        "produit_recalcule": str(produit_codec(doc["corps"]["atomes"])) == doc["identites"]["produit"],
        "hash_recalcule": sha(canonique(doc["corps"])) == doc["identites"]["hash"] == doc["sha256"],
        "statuts_coherents": all(statuts[a] == "vrai" for a in atomes_corps
                                 if doc["annotation"]["degres"][a] >= TAU_HAUT),
        "doc_valide": refus == [],
    }
    e = r["entree"]
    return {
        "texte": texte, "jetons": e["jetons"], "contenus": e["contenus"],
        "atomes_corps": sorted(atomes_corps), "produit": doc["identites"]["produit"],
        "produit_chiffres": len(doc["identites"]["produit"]), "hash": doc["identites"]["hash"],
        "degres": doc["annotation"]["degres"], "inconnu": doc["annotation"]["inconnu"],
        "statuts": statuts,
        "statuts_compte": {"vrai": n_vrai, "inconnu": n_inconnu, "faux": n_faux},
        "refus": refus, "coherence": coherence, "coherent": all(coherence.values()),
        "doc": doc, "trace": r["trace"], "durees_ms": r["durees_ms"],
    }


# ───────────────────────────────────────────────────────────── mesures N6.6f
def _lancer_engine(texte_fichier: str, blocs: str = "identite,flou",
                   rsn: str | None = None,
                   drvm: str = "work/n2ac/mix1024-60k.drvm") -> tuple[int, dict | None, str, float]:
    cmd = [sys.executable, str(RACINE / "tools/drvm_infere.py"),
           "--drvm", str(RACINE / drvm)]
    if rsn is not None:
        cmd += ["--rsn", rsn]
    else:
        cmd += ["--rsn-fichier", texte_fichier, "--rsn-blocs", blocs]
    cmd += ["--json"]
    t0 = time.perf_counter()
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(RACINE))
    ms = (time.perf_counter() - t0) * 1000.0
    out = None
    if p.returncode == 0 and p.stdout.strip():
        try:
            out = json.loads(p.stdout)
        except json.JSONDecodeError:
            out = None
    return p.returncode, out, p.stderr, ms


def mesurer(json_path: pathlib.Path, articles: int = 3) -> dict:
    """Exécute le moteur (CLI) sur des articles de la DUDH, mesure et contrôle."""
    decomp, _ = charger_instrument()
    textes = {}
    for ligne in open(RACINE / "data/udhr/articles.jsonl", encoding="utf-8"):
        d = json.loads(ligne)
        if d.get("iso3") == "eng" and isinstance(d.get("art"), int) and 1 <= d["art"] <= articles:
            textes[d["art"]] = d["texte"]
    frm = json.loads((RACINE / "reports/format-rsn.json").read_text(encoding="utf-8"))
    comp = json.loads((RACINE / "reports/composition-sens.json").read_text(encoding="utf-8"))
    comp_par_art = {x["article"]: x for x in comp.get("textes", [])}
    lignes = []
    refus = {}
    cout_engine_ms = None
    with tempfile.TemporaryDirectory(prefix="rsn-blocs-") as tmp:
        tmp = pathlib.Path(tmp)
        for art, texte in sorted(textes.items()):
            f_txt = tmp / f"art{art}.txt"
            f_txt.write_text(texte, encoding="utf-8")
            code1, out1, err1, ms1 = _lancer_engine(str(f_txt))
            code2, out2, err2, _ = _lancer_engine(str(f_txt))
            if code1 != 0 or code2 != 0 or out1 is None or out2 is None:
                raise RuntimeError(f"article {art} : le moteur a échoué ({code1}/{code2}) : {err1} {err2}")
            doc1, doc2 = out1["document"], out2["document"]
            deterministe = (doc1 == doc2 and out1["trace"] == out2["trace"])
            # l'entrée de référence : les blocs exécutés en processus (coût des blocs seul)
            r_in = executer_blocs(texte, ["identite", "flou"], decomp=decomp)
            # croisement avec le codec/format RSN déjà committé (27/11)
            ref = frm["documents"].get(str(art))
            egale_format = bool(ref and ref["corps"] == doc1["corps"]
                                and ref["identites"] == doc1["identites"] and ref["sha256"] == doc1["sha256"])
            # croisement avec la composition N6.6e committée
            c = comp_par_art.get(art)
            egale_comp = bool(c and c["hash"][:16] == doc1["sha256"][:16]
                              and c["produit_chiffres"] == len(doc1["identites"]["produit"])
                              and c["atomes"] == len(doc1["corps"]["atomes"]))
            # contrôle : le mélange de mots (le sac tient, l'ordre change)
            f_mel = tmp / f"art{art}-melange.txt"
            f_mel.write_text(melange_mots(texte, 0), encoding="utf-8")
            cm, outm, errm, _ = _lancer_engine(str(f_mel))
            if cm != 0 or outm is None:
                raise RuntimeError(f"article {art} mélangé : le moteur a échoué ({cm}) : {errm}")
            docm = outm["document"]
            melange_meme_produit = docm["identites"]["produit"] == doc1["identites"]["produit"]
            melange_hash_different = docm["sha256"] != doc1["sha256"]
            melange_memes_degres = docm["annotation"]["degres"] == doc1["annotation"]["degres"]
            statuts = {k: sum(1 for v in doc1["annotation"]["statut_l3"].values() if v == k)
                       for k in ("vrai", "inconnu", "faux")}
            lignes.append({
                "article": art, "jetons": r_in["entree"]["jetons"],
                "contenus": r_in["entree"]["contenus"],
                "atomes": len(doc1["corps"]["atomes"]),
                "produit_chiffres": len(doc1["identites"]["produit"]),
                "hash": doc1["sha256"], "statuts": statuts,
                "inconnu": doc1["annotation"]["inconnu"],
                "couverture": doc1["annotation"]["couverture"],
                "valide": out1["rsn"]["valide"], "trace": out1["trace"],
                "deterministe": deterministe, "egale_format_rsn": egale_format,
                "egale_composition_sens": egale_comp,
                "melange_meme_produit": melange_meme_produit,
                "melange_hash_different": melange_hash_different,
                "melange_memes_degres": melange_memes_degres,
                "ms_blocs": r_in["durees_ms"],
                "ms_engine": round(ms1, 1),
            })
            doc1_corrompu = json.loads(json.dumps(doc1))
            doc1_corrompu["sha256"] = "0" * 64
            doc1_corrompu["identites"]["hash"] = "0" * 64
            f_cor = tmp / f"art{art}-corrompu.json"
            f_cor.write_text(json.dumps(doc1_corrompu, ensure_ascii=False), encoding="utf-8")
            if art == 1:
                # contrôles de refus sur l'article 1
                c_inconnu, _, e_inconnu, _ = _lancer_engine(str(f_txt), blocs="identite,inconnu")
                c_manque, _, e_manque, _ = _lancer_engine(str(f_txt), blocs="identite")
                c_cor, _, e_cor, _ = _lancer_engine(str(f_txt), rsn=str(f_cor))
                refus = {
                    "kind_inconnu": {"code": c_inconnu, "nomme": "RSN_BLOC" in e_inconnu,
                                     "stderr": e_inconnu.strip()},
                    "bloc_manquant": {"code": c_manque, "nomme": "RSN_BLOC" in e_manque,
                                      "stderr": e_manque.strip()},
                    "doc_corrompu": {"code": c_cor, "nomme": "RSN_HASH" in e_cor,
                                     "stderr": e_cor.strip()},
                }
                cout_engine_ms = round(ms1, 1)
    controles = {
        "deterministe": all(l["deterministe"] for l in lignes),
        "egale_format_rsn": all(l["egale_format_rsn"] for l in lignes),
        "egale_composition_sens": all(l["egale_composition_sens"] for l in lignes),
        "document_valide": all(l["valide"] for l in lignes),
        "trace_identite": all(l["trace"]["hash"] == l["hash"] for l in lignes),
        "melange_meme_produit": all(l["melange_meme_produit"] for l in lignes),
        "melange_hash_different": all(l["melange_hash_different"] for l in lignes),
        "melange_memes_degres": all(l["melange_memes_degres"] for l in lignes),
        "kind_inconnu_refuse": refus["kind_inconnu"]["code"] == 3 and refus["kind_inconnu"]["nomme"],
        "bloc_manquant_refuse": refus["bloc_manquant"]["code"] == 3 and refus["bloc_manquant"]["nomme"],
        "doc_corrompu_refuse": refus["doc_corrompu"]["code"] == 3 and refus["doc_corrompu"]["nomme"],
    }
    res = {
        "schema": "drave.rsn-blocs", "version": 1,
        "date": datetime.date.today().isoformat(),
        "ligne": "N6.6f",
        "dispositif": {
            "outil": "tools/rsn_blocs.py",
            "moteur": "tools/drvm_infere.py --rsn-texte/--rsn-fichier --rsn-blocs",
            "blocs": list(BLOCS_CONNUS), "tau_haut": TAU_HAUT,
            "instrument": "décomposeur Panini à graphe (7 542 mots EN, anglais)",
            "corpus": "data/udhr/articles.jsonl (eng, articles 1..%d)" % articles,
        },
        "articles": lignes,
        "refus": refus,
        "cout_moteur_ms": cout_engine_ms,
        "controles": controles,
        "controles_vrais": "%d/%d" % (sum(1 for v in controles.values() if v), len(controles)),
    }
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--texte", default=None, help="un texte à composer par le moteur de blocs")
    ap.add_argument("--entree", default=None,
                    help="entrée structurée JSON {atomes, ordre, niveaux, degres, inconnus, contenus}")
    ap.add_argument("--preuve", default=None,
                    help="entrée du bloc preuve JSON {preuve_hex, type_hex, empreinte[, rsn]}")
    ap.add_argument("--canonique", action="store_true",
                    help="avec --entree : n'imprime que le document canonique (octets de parité Rust)")
    ap.add_argument("--blocs", default=None,
                    help="blocs à exécuter (défaut : identite,flou ; preuve seul avec --preuve)")
    ap.add_argument("--mesure", action="store_true", help="mesure N6.6f sur la DUDH")
    ap.add_argument("--articles", type=int, default=3)
    ap.add_argument("--json", default=str(RACINE / "reports/rsn-blocs.json"))
    a = ap.parse_args()
    if a.mesure:
        res = mesurer(pathlib.Path(a.json), a.articles)
        print("\n| article | jetons | atomes | produit (ch.) | hash | statuts (v/i/f) | valide | déterm. | = format-rsn | mélange : sac = / hash ≠ |")
        print("|---:|---:|---:|---:|---|---|:---:|:---:|:---:|:---:|")
        for l in res["articles"]:
            s = l["statuts"]
            print(f"| {l['article']} | {l['jetons']} | {l['atomes']} | {l['produit_chiffres']} | `{l['hash'][:16]}` | "
                  f"{s['vrai']}/{s['inconnu']}/{s['faux']} | {'oui' if l['valide'] else 'NON'} | "
                  f"{'oui' if l['deterministe'] else 'NON'} | {'oui' if l['egale_format_rsn'] else 'NON'} | "
                  f"{'oui' if l['melange_meme_produit'] else 'NON'} / {'oui' if l['melange_hash_different'] else 'NON'} |")
        print(f"\ncontrôles : {res['controles_vrais']} · refus : {json.dumps(res['refus'], ensure_ascii=False)}")
        print(f"JSON : {a.json}")
        sys.exit(0 if all(res["controles"].values()) else 1)
    try:
        blocs = a.blocs if a.blocs is not None else "identite,flou"
        if a.preuve is not None:
            entree = json.loads(pathlib.Path(a.preuve).read_text(encoding="utf-8"))
            r = executer_preuve(entree, a.blocs if a.blocs is not None else "preuve")
            sortie = {"schema": "drave.rsn-execution", "version": 1,
                      "blocs": r["config"], "preuve": r["sorties"]["preuve"],
                      "trace": r["trace"], "durees_ms": r["durees_ms"]}
            print(json.dumps(sortie, ensure_ascii=False, indent=1))
        elif a.entree is not None:
            entree = json.loads(pathlib.Path(a.entree).read_text(encoding="utf-8"))
            r = executer_sur_entree(entree, blocs)
            if a.canonique:
                print(canonique(r["doc"]))
            else:
                sortie = {"schema": "drave.rsn-execution", "version": 1,
                          "blocs": r["config"],
                          "rsn": {"valide": True, "sha256": r["doc"]["sha256"],
                                  "produit": r["doc"]["identites"]["produit"]},
                          "trace": r["trace"], "durees_ms": r["durees_ms"],
                          "document": r["doc"]}
                if "preuve" in r["sorties"]:
                    sortie["preuve"] = r["sorties"]["preuve"]
                print(json.dumps(sortie, ensure_ascii=False, indent=1))
        elif a.texte is not None:
            r = executer_blocs(a.texte, blocs)
            sortie = {"schema": "drave.rsn-execution", "version": 1,
                      "blocs": r["config"], "rsn": {"valide": True, "sha256": r["doc"]["sha256"],
                                                     "produit": r["doc"]["identites"]["produit"]},
                      "trace": r["trace"], "durees_ms": r["durees_ms"], "document": r["doc"]}
            if "preuve" in r["sorties"]:
                sortie["preuve"] = r["sorties"]["preuve"]
            print(json.dumps(sortie, ensure_ascii=False, indent=1))
        else:
            ap.print_help()
    except (RefusBloc, OSError, ValueError) as exc:
        code = exc.code if isinstance(exc, RefusBloc) else "RSN_ENTREE"
        message = exc.message if isinstance(exc, RefusBloc) else str(exc)
        print(f"REFUS RSN : {code} ({message})", file=sys.stderr)
        sys.exit(3)


if __name__ == "__main__":
    main()
