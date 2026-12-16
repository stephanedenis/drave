#!/usr/bin/env python3
"""commandes.py — I10 : le routeur unique de commandes du programme I.

Une requête JSON `{schema:"drave.commande", version:1, commande, params, trace}` est validée,
routée vers un noyau (I01, I02, I03, I05, I11) et transformée en **réponse canonique**
`schema:"drave.reponse"` : `statut` (`ok`, `refus`, `indisponible`, `erreur`), `resultat`, `rsn`,
`refus`, `trace`, `cout`. La console et l'API HTTP appellent **cette** fonction ; aucune logique
métier ne vit dans les adaptateurs. Contrat :
[`docs/theorie/interactions-modules.md`](../../docs/theorie/interactions-modules.md) ;
fiche [`I10-interfaces.md`](../../docs/pilotage/backlog/I10-interfaces.md).

Usage :
  python3 -m tools.interfaces.commandes --porte
  python3 -m tools.interfaces.commandes --requete '{"commande":"sante","params":{}}'
"""
from __future__ import annotations

import argparse
import fcntl
import json
import os
import pathlib
import sys
import threading
from contextlib import contextmanager
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions import modules as M  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.cas_usage import maths as MATH  # noqa: E402
from tools.cas_usage import morpion as MOR  # noqa: E402
from tools.cas_usage import traduction as TRAD  # noqa: E402
from tools.interactions import executeur as EX  # noqa: E402
from tools.interactions import promotion as PRO  # noqa: E402
from tools.interactions import sessions as SES  # noqa: E402
from tools.interactions import socle as SOC  # noqa: E402

VERSION = "0.1.0"
SCHEMA_REQUETE = "drave.commande"
SCHEMA_REPONSE = "drave.reponse"
CLES_REQUETE = {"schema", "version", "commande", "params", "trace"}
CODES_USAGE = {"REQUETE_INVALIDE", "COMMANDE_INCONNUE", "PARAMS_INVALIDE"}
CODES_DEPENDANCE = {"DEPENDANCE_ABSENTE", "PROFESSEUR_INDISPONIBLE", "CLE_ABSENTE"}
STATUTS = ("ok", "refus", "indisponible", "erreur")

_SOCLE_PATH: str | None = os.environ.get("DRAVE_SOCLE") or None
_STORE: SES.SessionStore = SES.SessionStore(chemin=os.environ.get("DRAVE_SESSIONS") or None)
_SOCLE_MEMOIRE: SOC.Socle | None = None
_VERROU_SOCLE = threading.Lock()


@contextmanager
def _verrou_processus_socle():
    """Sérialise les mutations du socle entre processus (fichier .lock, 0600)."""
    if not _SOCLE_PATH:
        yield
        return
    chemin = pathlib.Path(_SOCLE_PATH)
    try:
        chemin.parent.mkdir(parents=True, exist_ok=True)
        verrou = chemin.with_name(chemin.name + ".lock")
        fd = os.open(verrou, os.O_CREAT | os.O_RDWR, 0o600)
    except OSError as exc:
        raise Refus("SOCLE_ECRITURE", f"verrou du socle impossible : {exc}") from exc
    try:
        try:
            os.fchmod(fd, 0o600)
        except OSError:
            pass
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        try:
            fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            os.close(fd)


def configurer(*, socle_path: str | None = None, store: SES.SessionStore | None = None,
               sessions_path: str | None = None, reinitialiser_store: bool = False) -> None:
    """Configure le socle persisté et le magasin de sessions (serveur, tests)."""
    global _SOCLE_PATH, _STORE, _SOCLE_MEMOIRE
    _SOCLE_MEMOIRE = None
    if socle_path is not None:
        _SOCLE_PATH = str(socle_path) if str(socle_path) else None
    if store is not None:
        _STORE = store
    elif sessions_path is not None:
        _STORE = SES.SessionStore(chemin=sessions_path or None)
    elif reinitialiser_store:
        _STORE = SES.SessionStore()


def _chemin_dictionnaire_actif() -> pathlib.Path | None:
    if not _SOCLE_PATH:
        return None
    p = pathlib.Path(_SOCLE_PATH)
    return p.with_name(p.name + ".dico.json")


def _lire_dictionnaire_actif() -> dict | None:
    chemin = _chemin_dictionnaire_actif()
    if chemin is None or not chemin.exists():
        return None
    try:
        d = json.loads(chemin.read_text(encoding="utf-8"))
        SOC.valide_dictionnaire(d)
        return d
    except (OSError, json.JSONDecodeError, ValueError, SOC.Refus) as exc:
        raise Refus("DICTIONNAIRE_ACTIF_INVALIDE",
                    f"sidecar du dictionnaire illisible ou invalide : {exc}") from exc


def _ecrire_dictionnaire_actif(dictionnaire: dict) -> None:
    chemin = _chemin_dictionnaire_actif()
    if chemin is None or not isinstance(dictionnaire, dict):
        return
    SOC.valide_dictionnaire(dictionnaire)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tmp = chemin.with_name(chemin.name + f".tmp.{os.getpid()}")
    texte = json.dumps(dictionnaire, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":")) + "\n"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(texte)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o600)
    os.replace(tmp, chemin)


def _reecrire_objets_promus(ancien: SOC.Socle, dictionnaire: dict) -> None:
    """Ré-encode tous les objets avec le nouveau dictionnaire et remplace le JSONL atomiquement."""
    if not _SOCLE_PATH:
        return
    nouveau = SOC.Socle(dictionnaire=dictionnaire)
    for obj in ancien.objets():
        d = ancien.decoder(obj)
        if not d.get("ok"):
            raise Refus("REENCODAGE_NON_VERIFIE", f"décodage impossible pour {obj['id']}")
        r = nouveau.enregistrer(d["texte"], langue=obj.get("annotation", {}).get("langue"))
        if not r.get("ok"):
            raise Refus("REENCODAGE_NON_VERIFIE", f"ré-encodage impossible pour {obj['id']}")
    chemin = pathlib.Path(_SOCLE_PATH)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tmp = chemin.with_name(chemin.name + f".tmp.{os.getpid()}")
    with open(tmp, "w", encoding="utf-8") as f:
        for obj in nouveau.objets():
            f.write(json.dumps(obj, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")) + "\n")
        f.flush()
        os.fsync(f.fileno())
    os.chmod(tmp, 0o600)
    os.replace(tmp, chemin)


def _reecrire_objets_memoire(ancien: SOC.Socle, dictionnaire: dict) -> None:
    """Ré-encode les objets du socle en mémoire sous le nouveau dictionnaire."""
    global _SOCLE_MEMOIRE
    nouveau = SOC.Socle(dictionnaire=dictionnaire)
    for obj in ancien.objets():
        d = ancien.decoder(obj)
        if not d.get("ok"):
            raise Refus("REENCODAGE_NON_VERIFIE", f"décodage impossible pour {obj['id']}")
        r = nouveau.enregistrer(d["texte"], langue=obj.get("annotation", {}).get("langue"))
        if not r.get("ok"):
            raise Refus("REENCODAGE_NON_VERIFIE", f"ré-encodage impossible pour {obj['id']}")
    _SOCLE_MEMOIRE = nouveau


def _socle() -> SOC.Socle:
    global _SOCLE_MEMOIRE
    if not _SOCLE_PATH:
        if _SOCLE_MEMOIRE is None:
            _SOCLE_MEMOIRE = SOC.Socle()
        return _SOCLE_MEMOIRE
    dico = _lire_dictionnaire_actif()
    if dico is not None:
        return SOC.Socle(dictionnaire=dico, chemin=_SOCLE_PATH)
    return SOC.Socle(chemin=_SOCLE_PATH)


def _params(params: Any, requis: tuple[str, ...] = (), optionnels: tuple[str, ...] = ()) -> dict:
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise Refus("PARAMS_INVALIDE", "params doit être un objet")
    inconnues = set(params) - set(requis) - set(optionnels)
    if inconnues:
        raise Refus("PARAMS_INVALIDE", f"paramètre(s) inconnu(s) : {sorted(inconnues)}")
    manquants = [k for k in requis if k not in params]
    if manquants:
        raise Refus("PARAMS_INVALIDE", f"paramètre(s) manquant(s) : {manquants}")
    return params


def _info(operation: str, **champs: Any) -> dict:
    return {"schema": "drave.info", "version": 1, "operation": operation, "ok": True, **champs}


# --------------------------------------------------------------------------- les commandes

def _cmd_sante(p: dict) -> dict:
    _params(p)
    return _info("sante", sante="ok", formats=F.formats_ids(),
                 capacites=A.capacites_ids(), modules=M.ids())


def _cmd_version(p: dict) -> dict:
    _params(p)
    return _info("version", version=VERSION, programme="I")


def _cmd_capacites(p: dict) -> dict:
    _params(p)
    return _info("capacites", formats=F.formats_ids(), capacites=A.capacites_ids(),
                 modules=M.ids())


def _cmd_format_lire(p: dict) -> dict:
    _params(p, requis=("surface",), optionnels=("format", "niveau", "langue"))
    return F.lire(p["surface"], p.get("format"), niveau=p.get("niveau", 4),
                  langue=p.get("langue"))


def _cmd_format_rendre(p: dict) -> dict:
    _params(p, requis=("corps", "format"), optionnels=("langue", "annotation"))
    return F.rendre(p["corps"], p["format"], langue=p.get("langue", "fr"),
                    annotation=p.get("annotation"))


def _cmd_format_miroir(p: dict) -> dict:
    _params(p, requis=("surface",), optionnels=("format", "langue"))
    return F.miroir(p["surface"], p.get("format"), langue=p.get("langue"))


def _cmd_format_detecte(p: dict) -> dict:
    _params(p, requis=("surface",))
    return F.detecte(p["surface"])


def _cmd_action_interpreter(p: dict) -> dict:
    _params(p, requis=("surface", "format"), optionnels=("domaine",))
    return A.interpreter(p["surface"], p["format"], domaine=p.get("domaine"))


def _cmd_module_route(p: dict) -> dict:
    _params(p, optionnels=("format", "action", "domaine", "regime"))
    return M.route(dict(p))


def _cmd_module_substituer(p: dict) -> dict:
    _params(p, requis=("a", "b"))
    return M.substituer(p["a"], p["b"])


def _cmd_interaction_rejouer(p: dict) -> dict:
    _params(p, requis=("evenements",), optionnels=("max_noeuds",))
    evts = p["evenements"]
    if not isinstance(evts, list):
        raise Refus("PARAMS_INVALIDE", "evenements doit être une liste")
    res = I.rejouer(evts, max_noeuds=p.get("max_noeuds", 50))
    return {"schema": "drave.interaction.rejeu", "version": 1, "operation": "rejouer",
            "ok": True, "resultats": res}


def _cmd_morpion_lire(p: dict) -> dict:
    _params(p, requis=("surface",), optionnels=("niveau", "langue"))
    return MOR.lire(p["surface"], niveau=p.get("niveau", 4), langue=p.get("langue"))


def _cmd_morpion_coup(p: dict) -> dict:
    _params(p, requis=("etat", "coup"))
    return MOR.coup(p["etat"], p["coup"])


def _cmd_morpion_decision(p: dict) -> dict:
    _params(p, requis=("etat",), optionnels=("mode", "graine"))
    return MOR.decision(p["etat"], mode=p.get("mode", "exact"), graine=p.get("graine", 0))


def _cmd_maths_calculer(p: dict) -> dict:
    _params(p, requis=("formule",), optionnels=("variables",))
    return MATH.calculer(p["formule"], variables=p.get("variables"))


def _cmd_maths_deriver(p: dict) -> dict:
    _params(p, requis=("formule",), optionnels=("variable",))
    return MATH.deriver(p["formule"], variable=p.get("variable", "x"))


def _cmd_maths_resoudre(p: dict) -> dict:
    _params(p, requis=("equation",), optionnels=("variable",))
    return MATH.resoudre(p["equation"], variable=p.get("variable", "x"))


def _cmd_traduire(p: dict) -> dict:
    _params(p, requis=("texte", "de", "vers"), optionnels=("mode",))
    return TRAD.traduire(p["texte"], p["de"], p["vers"], mode=p.get("mode", "auto"))


def _cmd_executeur_executer(p: dict) -> dict:
    _params(p, requis=("action",), optionnels=("etat", "permissions", "confirmation", "budget"))
    ctx = {"permissions": p.get("permissions", []),
           "confirmation": bool(p.get("confirmation", False)),
           "budget": p.get("budget", 1)}
    return EX.Executeur().executer(p["action"], p.get("etat") or {}, ctx)


def _cmd_socle_enregistrer(p: dict) -> dict:
    _params(p, requis=("texte",), optionnels=("langue", "source"))
    with _verrou_processus_socle(), _VERROU_SOCLE:
        return _socle().enregistrer(p["texte"], langue=p.get("langue"), source=p.get("source"))


def _cmd_socle_decoder(p: dict) -> dict:
    _params(p, requis=("objet",))
    with _VERROU_SOCLE:
        return _socle().decoder(p["objet"])


def _cmd_socle_diff(p: dict) -> dict:
    _params(p, requis=("a", "b"))
    with _VERROU_SOCLE:
        return _socle().diff(p["a"], p["b"])


def _cmd_socle_version(p: dict) -> dict:
    _params(p, optionnels=("dictionnaire",))
    s = _socle()
    return s.versionner(p.get("dictionnaire")) if p.get("dictionnaire") is not None else s.versionner()


def _cmd_socle_candidats(p: dict) -> dict:
    _params(p, requis=("textes",))
    if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
        raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
    with _verrou_processus_socle(), _VERROU_SOCLE:
        s = _socle()
        for t in p["textes"]:
            r = s.enregistrer(t)
            if not r["ok"]:
                return r
        return s.candidats()


def _cmd_promotion_detecter(p: dict) -> dict:
    _params(p, requis=("textes",), optionnels=("min_contenus",))
    if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
        raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
    with _verrou_processus_socle(), _VERROU_SOCLE:
        s = _socle()
        for t in p["textes"]:
            r = s.enregistrer(t)
            if not r["ok"]:
                return r
        return PRO.detecter_candidats(s, min_contenus=p.get("min_contenus", 2))


def _cmd_promotion_promouvoir(p: dict) -> dict:
    _params(p, requis=("textes", "ecart", "fait"), optionnels=("cible", "reference_git", "min_contenus"))
    if not isinstance(p["textes"], list) or any(not isinstance(t, str) for t in p["textes"]):
        raise Refus("PARAMS_INVALIDE", "textes doit être une liste de chaînes")
    with _verrou_processus_socle(), _VERROU_SOCLE:
        s = _socle()
        for t in p["textes"]:
            r = s.enregistrer(t)
            if not r["ok"]:
                return r
        res = PRO.promouvoir(s, p["ecart"], p["fait"], cible=p.get("cible", "nipada"),
                             reference_git=p.get("reference_git"),
                             min_contenus=p.get("min_contenus", 2))
        if res.get("ok") and isinstance(res.get("dictionnaire"), dict):
            if _SOCLE_PATH:
                _reecrire_objets_promus(s, res["dictionnaire"])
                _ecrire_dictionnaire_actif(res["dictionnaire"])
            else:
                _reecrire_objets_memoire(s, res["dictionnaire"])
        return res


def _cmd_socle_lire(p: dict) -> dict:
    _params(p, requis=("id",))
    with _VERROU_SOCLE:
        return _socle().lire(p["id"])


def _cmd_session_creer(p: dict) -> dict:
    _params(p, optionnels=("genre", "permissions", "max_noeuds", "ttl_s", "etat"))
    return _STORE.creer(genre=p.get("genre", "interaction"),
                        permissions=p.get("permissions", []),
                        max_noeuds=p.get("max_noeuds", 50),
                        ttl_s=p.get("ttl_s"),
                        etat_initial=p.get("etat"))


def _cmd_session_lister(p: dict) -> dict:
    _params(p)
    return _STORE.lister()


def _cmd_session_evenement(p: dict) -> dict:
    _params(p, requis=("session_id", "evenement"))
    return _STORE.evenement(p["session_id"], p["evenement"])


def _cmd_session_executer(p: dict) -> dict:
    _params(p, requis=("session_id", "action"), optionnels=("contexte",))
    return _STORE.executer(p["session_id"], p["action"], p.get("contexte"))


def _cmd_session_annuler(p: dict) -> dict:
    _params(p, requis=("session_id", "execution_id"))
    return _STORE.annuler(p["session_id"], p["execution_id"])


def _cmd_session_audit(p: dict) -> dict:
    _params(p, requis=("session_id",))
    return _STORE.audit(p["session_id"])


def _cmd_session_fermer(p: dict) -> dict:
    _params(p, requis=("session_id",))
    return _STORE.fermer(p["session_id"])


COMMANDES: dict[str, Callable[[dict], dict]] = {
    "sante": _cmd_sante,
    "version": _cmd_version,
    "capacites": _cmd_capacites,
    "format.lire": _cmd_format_lire,
    "format.rendre": _cmd_format_rendre,
    "format.miroir": _cmd_format_miroir,
    "format.detecte": _cmd_format_detecte,
    "action.interpreter": _cmd_action_interpreter,
    "module.route": _cmd_module_route,
    "module.substituer": _cmd_module_substituer,
    "interaction.rejouer": _cmd_interaction_rejouer,
    "morpion.lire": _cmd_morpion_lire,
    "morpion.coup": _cmd_morpion_coup,
    "morpion.decision": _cmd_morpion_decision,
    "maths.calculer": _cmd_maths_calculer,
    "maths.deriver": _cmd_maths_deriver,
    "maths.resoudre": _cmd_maths_resoudre,
    "traduire": _cmd_traduire,
    "executeur.executer": _cmd_executeur_executer,
    "socle.enregistrer": _cmd_socle_enregistrer,
    "socle.decoder": _cmd_socle_decoder,
    "socle.diff": _cmd_socle_diff,
    "socle.version": _cmd_socle_version,
    "socle.candidats": _cmd_socle_candidats,
    "promotion.detecter": _cmd_promotion_detecter,
    "promotion.promouvoir": _cmd_promotion_promouvoir,
    "socle.lire": _cmd_socle_lire,
    "session.creer": _cmd_session_creer,
    "session.lister": _cmd_session_lister,
    "session.evenement": _cmd_session_evenement,
    "session.executer": _cmd_session_executer,
    "session.annuler": _cmd_session_annuler,
    "session.audit": _cmd_session_audit,
    "session.fermer": _cmd_session_fermer,
}


def _extrait_rsn(inner: dict) -> dict | None:
    if isinstance(inner, dict) and isinstance(inner.get("corps"), dict):
        return {"corps": inner["corps"], "annotation": inner.get("annotation", {}),
                "empreinte": inner.get("empreinte")}
    if isinstance(inner, dict) and isinstance(inner.get("etat"), dict):
        etat = inner["etat"]
        if isinstance(etat.get("corps"), dict):
            return {"jeu": etat.get("jeu"), "nature": etat.get("nature"),
                    "corps": etat["corps"], "annotation": etat.get("annotation", {}),
                    "empreinte": inner.get("empreinte") or etat.get("empreinte")}
    return None


def _court(valeur: Any, limite: int = 80) -> str:
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001 — repr d'un entier géant, etc.
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def _reponse(commande: str, statut: str, *, resultat: dict | None = None,
             rsn: dict | None = None, refus: dict | None = None,
             trace: list | None = None, cout: dict | None = None) -> dict:
    return {"schema": SCHEMA_REPONSE, "version": 1, "commande": commande,
            "statut": statut, "resultat": resultat, "rsn": rsn,
            "refus": refus, "trace": trace or [], "cout": cout or {}}


def executer(requete: Any) -> dict:
    """Exécute une requête de commande ; ne lève jamais, rend toujours une réponse."""
    try:
        if not isinstance(requete, dict):
            raise Refus("REQUETE_INVALIDE", "requête : objet JSON attendu")
        inconnues = set(requete) - CLES_REQUETE
        if inconnues:
            raise Refus("REQUETE_INVALIDE", f"clé(s) inconnue(s) : {sorted(inconnues)}")
        if "schema" in requete and requete["schema"] != SCHEMA_REQUETE:
            raise Refus("REQUETE_INVALIDE", f"schema inattendu : {_court(requete['schema'])}")
        if "version" in requete and requete["version"] != 1:
            raise Refus("REQUETE_INVALIDE", f"version inattendue : {_court(requete['version'])}")
        commande = requete.get("commande")
        if not isinstance(commande, str) or not commande:
            raise Refus("REQUETE_INVALIDE", "commande manquante")
        if commande not in COMMANDES:
            raise Refus("COMMANDE_INCONNUE", f"commande inconnue : {commande!r}")
        params = requete.get("params", {})
        if not isinstance(params, dict):
            raise Refus("PARAMS_INVALIDE", "params doit être un objet")
        inner = COMMANDES[commande](params)
        if not isinstance(inner, dict):
            raise Refus("ERREUR_INTERNE", "le noyau n'a pas rendu d'objet")
        trace = inner.get("trace", []) if isinstance(inner.get("trace"), list) else []
        cout = inner.get("cout", {}) if isinstance(inner.get("cout"), dict) else {}
        if inner.get("ok"):
            return _reponse(commande, "ok", resultat=inner, rsn=_extrait_rsn(inner),
                            trace=trace, cout=cout)
        refus = inner.get("refus") or {"code": "REFUS", "message": "refus sans code"}
        statut = "indisponible" if refus.get("code") in CODES_DEPENDANCE else "refus"
        return _reponse(commande, statut, resultat=inner, refus=refus,
                        trace=trace, cout=cout)
    except Refus as exc:
        commande = requete.get("commande") if isinstance(requete, dict) and isinstance(requete.get("commande"), str) else None
        return _reponse(commande or "", "refus", refus=exc.vers_dict())
    except Exception as exc:  # noqa: BLE001 — la commande rend une erreur, pas une trace
        commande = requete.get("commande") if isinstance(requete, dict) and isinstance(requete.get("commande"), str) else None
        return _reponse(commande or "", "erreur",
                        refus={"code": "ERREUR_INTERNE",
                               "message": f"{type(exc).__name__}: {exc}"})


def code_http(reponse: dict) -> int:
    """Le code HTTP d'une réponse de commande (200, 400, 422, 503, 500)."""
    statut = reponse.get("statut")
    if statut == "ok":
        return 200
    if statut == "indisponible":
        return 503
    if statut == "erreur":
        return 500
    refus = reponse.get("refus") or {}
    if refus.get("code") in CODES_USAGE:
        return 400
    return 422


def code_console(reponse: dict) -> int:
    """Le code de sortie console : 0 ok, 3 refus, 4 dépendance, 5 usage, 1 autre."""
    statut = reponse.get("statut")
    if statut == "ok":
        return 0
    if statut == "indisponible":
        return 4
    if statut == "erreur":
        return 1
    refus = reponse.get("refus") or {}
    return 5 if refus.get("code") in CODES_USAGE else 3


def porte() -> int:
    erreurs: list[str] = []
    r = executer({"schema": SCHEMA_REQUETE, "version": 1, "commande": "sante", "params": {}})
    if r["statut"] != "ok" or not r["resultat"].get("formats"):
        erreurs.append(f"sante : {r}")
    r = executer({"commande": "format.lire", "params": {"surface": "<html><body><h1>T</h1><p>x</p></body></html>", "format": "html"}})
    if r["statut"] != "ok" or not r.get("rsn"):
        erreurs.append(f"format.lire : {r}")
    r = executer({"commande": "action.interpreter", "params": {"surface": "jouer case:4", "format": "commande-console"}})
    if r["statut"] != "ok" or not r.get("rsn"):
        erreurs.append(f"action.interpreter : {r}")
    r = executer({"commande": "format.lire", "params": {"surface": "TITRE: x\n", "format": "inconnu"}})
    if r["statut"] != "refus" or code_console(r) != 3 or code_http(r) != 422:
        erreurs.append(f"refus métier : {r}")
    r = executer({"commande": "inconnue", "params": {}})
    if r["statut"] != "refus" or code_console(r) != 5 or code_http(r) != 400:
        erreurs.append(f"commande inconnue : {r}")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print(f"  ✅ porte commandes verte : {len(COMMANDES)} commandes, enveloppe et codes")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    ap.add_argument("--requete", default=None, help="requête JSON à exécuter")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    if a.requete:
        try:
            req = json.loads(a.requete)
        except (json.JSONDecodeError, ValueError) as exc:
            print(f"requête JSON illisible : {exc}", file=sys.stderr)
            return 5
        rep = executer(req)
        print(json.dumps(rep, ensure_ascii=False, indent=1))
        return code_console(rep)
    print("usage : --porte | --requete JSON")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
