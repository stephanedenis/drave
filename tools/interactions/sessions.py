#!/usr/bin/env python3
"""sessions.py — A1/I12 : sessions multi-utilisateur (interaction et exécution).

Un **magasin de sessions** isole les états par utilisateur : une session d'interaction porte
un `Session` de I03 ; une session d'exécution porte un `Executeur` de I04 et son état courant.
Les **permissions** sont accordées à la création de la session ; une requête ne peut pas les
élargir. Chaque session a un TTL (horloge injectable pour les tests), le magasin a une borne
(`max_sessions`) et un compteur d'événements. Une session expirée ou fermée est refusée
(`SESSION_EXPIREE`, `SESSION_INCONNUE`). Contrat :
[`docs/produit/interactions.md`](../../docs/produit/interactions.md) ; fiche
[`I12-adaptateurs-lourds.md`](../../docs/pilotage/backlog/I12-adaptateurs-lourds.md).

Usage :
  python3 -m tools.interactions.sessions --porte
"""
from __future__ import annotations

import argparse
import copy
import fcntl
import json
import math
import os
import pathlib
import sys
import threading
import time
from contextlib import contextmanager
from typing import Any, Callable

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import executeur as E  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402
from tools.interactions.commun import Refus, enveloppe, enveloppe_refus  # noqa: E402

GENRES = ("interaction", "executeur")
OPERATIONS = ("creer", "lister", "evenement", "executer", "annuler", "audit", "fermer")


def _court(valeur: Any, limite: int = 80) -> str:
    try:
        texte = repr(valeur)
    except Exception:  # noqa: BLE001 — entier géant
        return f"<{type(valeur).__name__}>"
    return texte if len(texte) <= limite else texte[:limite - 3] + "..."


def _json_sur(valeur: Any, code: str, message: str) -> None:
    try:
        json.dumps(valeur, ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError, OverflowError) as exc:
        raise Refus(code, message) from exc


def _verrouille(fn):
    """Sérialise thread puis processus ; relit le disque avant toute opération.

    Sans chemin (magasin mémoire), seul le `RLock` intra-processus s'applique. Avec un
    chemin, le verrou fichier `<sessions>.lock` est pris avant de recharger le snapshot,
    ce qui garantit un read-modify-write inter-processus sans mise à jour perdue.
    """
    def enveloppe(self, *args, **kwargs):
        with self._verrou:
            if self.chemin is None:
                return fn(self, *args, **kwargs)
            try:
                with self._verrou_fichier():
                    self._recharger()
                    return fn(self, *args, **kwargs)
            except Refus as exc:
                return self._refus(fn.__name__, exc.code, exc.message)
    enveloppe.__name__ = fn.__name__
    enveloppe.__doc__ = fn.__doc__
    return enveloppe


class SessionStore:
    """Magasin borné de sessions isolées, avec TTL logique (horloge injectable)."""

    def __init__(self, horloge: Callable[[], float] | None = None,
                 ttl_s: float = 3600.0, max_sessions: int = 32,
                 chemin: pathlib.Path | str | None = None) -> None:
        if not isinstance(max_sessions, int) or max_sessions < 1:
            raise Refus("CONFIG_INVALIDE", "max_sessions doit être un entier >= 1")
        if not isinstance(ttl_s, (int, float)) or isinstance(ttl_s, bool):
            raise Refus("CONFIG_INVALIDE", "ttl_s doit être un nombre > 0")
        try:
            ttl_val = float(ttl_s)
        except (OverflowError, ValueError) as exc:
            raise Refus("CONFIG_INVALIDE", "ttl_s hors bornes") from exc
        if not math.isfinite(ttl_val) or ttl_val <= 0:
            raise Refus("CONFIG_INVALIDE", "ttl_s doit être fini et > 0")
        self.horloge = horloge or time.time
        self.ttl_s = ttl_val
        self.max_sessions = int(max_sessions)
        self.chemin = pathlib.Path(chemin) if chemin else None
        self._verrou = threading.RLock()
        self._seq = 0
        self._sessions: dict[str, dict] = {}
        self._charger()

    # -- persistance (snapshot JSON atomique) -------------------------------
    def _serialiser(self) -> dict:
        sessions = []
        for sid in sorted(self._sessions):
            s = self._sessions[sid]
            if s["genre"] == "interaction":
                etat_data = copy.deepcopy(vars(s["etat"]))
                etat_courant = None
            else:
                ex = s["etat"]["executeur"]
                etat_data = {"journal": copy.deepcopy(ex._journal),
                             "audit": copy.deepcopy(ex._audit)}
                etat_courant = copy.deepcopy(s["etat"]["etat"])
            sessions.append({
                "id": sid, "genre": s["genre"], "cree": s["cree"],
                "dernier": s["dernier"], "ttl_s": s["ttl_s"],
                "permissions": list(s["permissions"]), "max_noeuds": s["max_noeuds"],
                "etat": etat_data, "etat_courant": etat_courant,
                "evenements": copy.deepcopy(s["evenements"]), "executions": s["executions"],
            })
        return {"schema": "drave.sessions", "version": 1, "seq": self._seq,
                "sessions": sessions}

    @contextmanager
    def _verrou_fichier(self):
        """Verrou exclusif inter-processus `<sessions>.lock` (mode 0600)."""
        assert self.chemin is not None
        verrou = self.chemin.with_name(self.chemin.name + ".lock")
        try:
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(verrou, os.O_CREAT | os.O_RDWR, 0o600)
        except OSError as exc:
            raise Refus("SESSIONS_ILLISIBLE",
                        f"verrou des sessions impossible : {exc}") from exc
        try:
            try:
                os.fchmod(fd, 0o600)
            except OSError:
                pass
            try:
                fcntl.flock(fd, fcntl.LOCK_EX)
            except OSError as exc:
                raise Refus("SESSIONS_ILLISIBLE",
                            f"verrou des sessions impossible : {exc}") from exc
            try:
                yield
            finally:
                try:
                    fcntl.flock(fd, fcntl.LOCK_UN)
                except OSError:
                    pass
        finally:
            try:
                os.close(fd)
            except OSError:
                pass

    def _sauver(self) -> None:
        if self.chemin is None:
            return
        tmp = self.chemin.with_name(self.chemin.name + f".tmp.{os.getpid()}")
        try:
            try:
                texte = json.dumps(self._serialiser(), ensure_ascii=False, sort_keys=True,
                                   separators=(",", ":"), allow_nan=False) + "\n"
            except (TypeError, ValueError, OverflowError) as exc:
                raise Refus("SESSIONS_ILLISIBLE",
                            "sérialisation des sessions impossible") from exc
            self.chemin.parent.mkdir(parents=True, exist_ok=True)
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(texte)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, 0o600)
            os.replace(tmp, self.chemin)
        except OSError as exc:
            try:
                if tmp.exists():
                    tmp.unlink()
            except OSError:
                pass
            raise Refus("SESSIONS_ILLISIBLE", f"écriture des sessions impossible : {exc}") from exc

    def _lire_snapshot(self) -> tuple[int, dict[str, dict]] | None:
        """Lit et valide le snapshot disque sans modifier l'état du magasin."""
        if self.chemin is None or not self.chemin.exists():
            return None
        try:
            data = json.loads(self.chemin.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            raise Refus("SESSIONS_ILLISIBLE", f"fichier de sessions illisible : {exc}") from exc
        if (not isinstance(data, dict) or data.get("schema") != "drave.sessions"
                or data.get("version") != 1 or not isinstance(data.get("sessions"), list)):
            raise Refus("SESSIONS_ILLISIBLE", "snapshot de sessions invalide")
        sessions: dict[str, dict] = {}
        try:
            seq = data.get("seq", 0)
            if not isinstance(seq, int) or isinstance(seq, bool) or seq < 0:
                raise ValueError("seq invalide")
            max_suffix = 0
            for item in data["sessions"]:
                if not isinstance(item, dict):
                    raise ValueError("session non objet")
                sid = item.get("id")
                if not isinstance(sid, str) or not sid:
                    raise ValueError("id de session invalide")
                genre = item.get("genre")
                if genre not in GENRES:
                    raise ValueError("genre inconnu")
                max_noeuds = item.get("max_noeuds", 50)
                if (not isinstance(max_noeuds, int) or isinstance(max_noeuds, bool)
                        or max_noeuds < 1):
                    raise ValueError("max_noeuds invalide")
                permissions = item.get("permissions", [])
                if permissions is None:
                    permissions = []
                if (not isinstance(permissions, list)
                        or any(not isinstance(x, str) for x in permissions)):
                    raise ValueError("permissions invalides")
                evenements = item.get("evenements", [])
                if evenements is None:
                    evenements = []
                if (not isinstance(evenements, list)
                        or any(not isinstance(x, dict) for x in evenements)):
                    raise ValueError("evenements invalides")
                executions = item.get("executions", 0)
                if (not isinstance(executions, int) or isinstance(executions, bool)
                        or executions < 0):
                    raise ValueError("executions invalides")
                cree = item["cree"]
                dernier = item["dernier"]
                ttl_s = item["ttl_s"]
                for nom, valeur in (("cree", cree), ("dernier", dernier), ("ttl_s", ttl_s)):
                    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
                        raise ValueError(f"{nom} non numérique")
                    try:
                        f = float(valeur)
                    except (OverflowError, ValueError) as exc:
                        raise ValueError(f"{nom} hors bornes") from exc
                    if not math.isfinite(f) or (nom == "ttl_s" and f <= 0):
                        raise ValueError(f"{nom} non fini ou <= 0")
                if genre == "interaction":
                    ed = item.get("etat", {})
                    if ed is None:
                        ed = {}
                    if not isinstance(ed, dict):
                        raise ValueError("etat interaction non objet")
                    etat: Any = I.Session(max_noeuds=max_noeuds)
                    etat.__dict__.update(copy.deepcopy(ed))
                    if (not isinstance(getattr(etat, "_etats", None), dict)
                            or not etat._etats
                            or etat._courant not in etat._etats
                            or not isinstance(getattr(etat, "_pile", None), list)):
                        raise ValueError("etat interaction incohérent")
                else:
                    ex = E.Executeur()
                    ed = item.get("etat", {})
                    if ed is None:
                        ed = {}
                    if not isinstance(ed, dict):
                        raise ValueError("etat executeur non objet")
                    if "journal" in ed:
                        if not isinstance(ed["journal"], dict):
                            raise ValueError("journal executeur non objet")
                        ex._journal = copy.deepcopy(ed["journal"])
                    if "audit" in ed:
                        if not isinstance(ed["audit"], list):
                            raise ValueError("audit executeur non liste")
                        ex._audit = copy.deepcopy(ed["audit"])
                    courant = item.get("etat_courant", {})
                    if courant is None:
                        courant = {}
                    if not isinstance(courant, dict):
                        raise ValueError("etat courant executeur non objet")
                    etat = {"executeur": ex, "etat": copy.deepcopy(courant)}
                sessions[sid] = {
                    "id": sid, "genre": genre, "cree": float(cree),
                    "dernier": float(dernier), "ttl_s": float(ttl_s),
                    "permissions": sorted(set(permissions)),
                    "max_noeuds": max_noeuds, "etat": etat,
                    "evenements": copy.deepcopy(evenements),
                    "executions": executions,
                }
                if sid.startswith("sess-"):
                    try:
                        max_suffix = max(max_suffix, int(sid[5:]))
                    except ValueError:
                        pass
            seq = max(seq, max_suffix)
        except (KeyError, TypeError, ValueError, OverflowError) as exc:
            raise Refus("SESSIONS_ILLISIBLE", f"session invalide : {exc}") from exc
        return seq, sessions

    def _recharger(self) -> None:
        etat = self._lire_snapshot()
        if etat is None:
            self._seq = 0
            self._sessions = {}
            return
        self._seq, self._sessions = etat

    def _charger(self) -> None:
        etat = self._lire_snapshot()
        if etat is None:
            return
        self._seq, self._sessions = etat

    # -- enveloppe ---------------------------------------------------------
    def _env(self, operation: str, ok: bool, **champs: Any) -> dict:
        out = {"schema": "drave.session", "version": 1, "operation": operation,
               "ok": bool(ok), "refus": None, "trace": [], "cout": {}}
        out.update(champs)
        return out

    def _refus(self, operation: str, code: str, message: str) -> dict:
        return enveloppe_refus("drave.session", 1, operation, None,
                               Refus(code, message).vers_dict())

    def _maintenant(self) -> float:
        return float(self.horloge())

    def _purger(self) -> None:
        maintenant = self._maintenant()
        expires = [sid for sid, s in self._sessions.items()
                   if maintenant - s["dernier"] > s["ttl_s"]]
        for sid in expires:
            self._sessions.pop(sid, None)

    def _get(self, session_id: Any) -> dict:
        if not isinstance(session_id, str) or not session_id:
            raise Refus("SESSION_INCONNUE", "session_id manquant ou non textuel")
        s = self._sessions.get(session_id)
        if s is None:
            raise Refus("SESSION_INCONNUE", f"session inconnue : {session_id!r}")
        if self._maintenant() - s["dernier"] > s["ttl_s"]:
            self._sessions.pop(session_id, None)
            self._sauver()
            raise Refus("SESSION_EXPIREE", f"session expirée : {session_id!r}")
        return s

    # -- opérations --------------------------------------------------------
    @_verrouille
    def creer(self, genre: str = "interaction", permissions: list[str] | None = None,
              max_noeuds: int = 50, ttl_s: float | None = None,
              etat_initial: dict | None = None) -> dict:
        try:
            if genre not in GENRES:
                raise Refus("GENRE_INCONNU", f"genre inconnu : {_court(genre)} ({', '.join(GENRES)})")
            self._purger()
            if len(self._sessions) >= self.max_sessions:
                raise Refus("TROP_DE_SESSIONS",
                            f"limite de {self.max_sessions} sessions atteinte")
            if permissions is None:
                permissions = []
            if not isinstance(permissions, list) or any(not isinstance(p, str) for p in permissions):
                raise Refus("PERMISSIONS_INVALIDES", "permissions : liste de chaînes attendue")
            if not isinstance(max_noeuds, int) or isinstance(max_noeuds, bool) or max_noeuds < 1:
                raise Refus("CONFIG_INVALIDE", "max_noeuds doit être un entier >= 1")
            if max_noeuds > 1_000_000:
                raise Refus("CONFIG_INVALIDE", "max_noeuds trop grand")
            if ttl_s is not None:
                if not isinstance(ttl_s, (int, float)) or isinstance(ttl_s, bool):
                    raise Refus("CONFIG_INVALIDE", "ttl_s doit être un nombre > 0")
                try:
                    ttl_val = float(ttl_s)
                except (OverflowError, ValueError) as exc:
                    raise Refus("CONFIG_INVALIDE", "ttl_s hors bornes") from exc
                if not math.isfinite(ttl_val) or ttl_val <= 0:
                    raise Refus("CONFIG_INVALIDE", "ttl_s doit être fini et > 0")
            else:
                ttl_val = self.ttl_s
            self._seq += 1
            sid = f"sess-{self._seq}"
            maintenant = self._maintenant()
            if genre == "interaction":
                etat: Any = I.Session(max_noeuds=max_noeuds)
            else:
                if etat_initial is not None and not isinstance(etat_initial, dict):
                    raise Refus("ETAT_INVALIDE", "etat initial : objet attendu")
                if etat_initial:
                    _json_sur(etat_initial, "ETAT_INVALIDE",
                              "etat initial non sérialisable JSON")
                etat = {"executeur": E.Executeur(),
                        "etat": copy.deepcopy(etat_initial) if etat_initial else {}}
            self._sessions[sid] = {
                "id": sid, "genre": genre, "cree": maintenant, "dernier": maintenant,
                "ttl_s": ttl_val,
                "permissions": sorted(set(permissions)),
                "max_noeuds": int(max_noeuds),
                "etat": etat, "evenements": [], "executions": 0,
            }
            s = self._sessions[sid]
            self._sauver()
            return self._env("creer", True, session_id=sid, genre=genre,
                             permissions=list(s["permissions"]),
                             ttl_s=s["ttl_s"],
                             trace=[{"etape": "creer", "genre": genre}])
        except Refus as exc:
            return self._refus("creer", exc.code, exc.message)

    @_verrouille
    def lister(self) -> dict:
        self._purger()
        maintenant = self._maintenant()
        sessions = []
        for sid in sorted(self._sessions):
            s = self._sessions[sid]
            sessions.append({"session_id": sid, "genre": s["genre"],
                             "permissions": list(s["permissions"]),
                             "age_s": round(maintenant - s["cree"], 3),
                             "dernier_s": round(maintenant - s["dernier"], 3),
                             "ttl_s": s["ttl_s"],
                             "evenements": len(s["evenements"]),
                             "executions": s["executions"]})
        return self._env("lister", True, sessions=sessions, n=len(sessions),
                         trace=[{"etape": "lister", "n": len(sessions)}])

    @_verrouille
    def evenement(self, session_id: str, evenement: dict) -> dict:
        try:
            s = self._get(session_id)
            if s["genre"] != "interaction":
                raise Refus("MAUVAIS_GENRE", "session d'exécution : événement refusé")
            _json_sur(evenement, "EVENEMENT_INVALIDE",
                      "événement non sérialisable JSON")
            res = s["etat"].evenement(evenement)
            s["dernier"] = self._maintenant()
            s["evenements"].append(copy.deepcopy(evenement))
            self._sauver()
            if res.get("ok") is False:
                return self._env("evenement", False, session_id=session_id,
                                 etat=res.get("etat"), refus=res.get("refus"),
                                 resultat=res,
                                 trace=[{"etape": "evenement", "refus": True}])
            return self._env("evenement", True, session_id=session_id,
                             etat=res.get("etat"), resultat=res,
                             trace=[{"etape": "evenement", "ok": True}])
        except Refus as exc:
            return self._refus("evenement", exc.code, exc.message)

    @_verrouille
    def executer(self, session_id: str, action: dict, contexte: dict | None = None) -> dict:
        try:
            s = self._get(session_id)
            if s["genre"] != "executeur":
                raise Refus("MAUVAIS_GENRE", "session d'interaction : exécution refusée")
            if contexte is None:
                contexte = {}
            if not isinstance(contexte, dict):
                raise Refus("CONFIG_INVALIDE", "contexte : objet attendu")
            ctx = dict(contexte)
            # les permissions sont celles de la session ; la requête ne peut pas les élargir
            ctx["permissions"] = list(s["permissions"])
            etat = s["etat"]["etat"]
            res = s["etat"]["executeur"].executer(action, etat, ctx)
            s["dernier"] = self._maintenant()
            if res.get("ok"):
                s["etat"]["etat"] = res.get("etat_apres")
                s["executions"] += 1
            self._sauver()
            return self._env("executer", bool(res.get("ok")), session_id=session_id,
                             etat=s["etat"]["etat"], resultat=res,
                             refus=res.get("refus"),
                             trace=[{"etape": "executer", "ok": bool(res.get("ok"))}])
        except Refus as exc:
            return self._refus("executer", exc.code, exc.message)

    @_verrouille
    def annuler(self, session_id: str, execution_id: str) -> dict:
        try:
            s = self._get(session_id)
            if s["genre"] != "executeur":
                raise Refus("MAUVAIS_GENRE", "session d'interaction : annulation refusée")
            res = s["etat"]["executeur"].annuler(execution_id)
            s["dernier"] = self._maintenant()
            if res.get("ok"):
                s["etat"]["etat"] = res.get("etat_apres")
            self._sauver()
            return self._env("annuler", bool(res.get("ok")), session_id=session_id,
                             etat=s["etat"]["etat"], resultat=res,
                             refus=res.get("refus"))
        except Refus as exc:
            return self._refus("annuler", exc.code, exc.message)

    @_verrouille
    def audit(self, session_id: str) -> dict:
        try:
            s = self._get(session_id)
            if s["genre"] == "interaction":
                contenu = {"evenements": copy.deepcopy(s["evenements"])}
            else:
                contenu = s["etat"]["executeur"].audit()
            return self._env("audit", True, session_id=session_id, resultat=contenu,
                             trace=[{"etape": "audit"}])
        except Refus as exc:
            return self._refus("audit", exc.code, exc.message)

    @_verrouille
    def fermer(self, session_id: str) -> dict:
        try:
            s = self._get(session_id)
            self._sessions.pop(s["id"], None)
            self._sauver()
            return self._env("fermer", True, session_id=session_id,
                             trace=[{"etape": "fermer"}])
        except Refus as exc:
            return self._refus("fermer", exc.code, exc.message)


def porte() -> int:
    erreurs: list[str] = []
    horloge = {"t": 1000.0}
    store = SessionStore(horloge=lambda: horloge["t"], ttl_s=10.0, max_sessions=2)
    s = store.creer("interaction")
    if not s["ok"]:
        erreurs.append(f"création interaction : {s}")
    else:
        sid = s["session_id"]
        r = store.evenement(sid, {"type": "demande", "surface": "jouer case:4",
                                  "format": "commande-console"})
        if not (r["ok"] and r["resultat"]["etat"]["statut"] == "settled"):
            erreurs.append(f"événement interaction : {r.get('refus')}")
        horloge["t"] += 11
        if store.evenement(sid, {"type": "interruption"})["refus"]["code"] != "SESSION_EXPIREE":
            erreurs.append("TTL non appliqué")
    se = store.creer("executeur", permissions=["partie.jouer"], max_noeuds=5)
    if not se["ok"]:
        erreurs.append(f"création executeur : {se}")
    else:
        if not store.creer("interaction")["ok"]:
            erreurs.append("deuxième session refusée")
        if store.creer("interaction")["refus"]["code"] != "TROP_DE_SESSIONS":
            erreurs.append("borne de sessions non appliquée")
    if erreurs:
        for e in erreurs:
            print("  ❌", e)
        return 1
    print("  ✅ porte sessions verte : création, TTL, borne, genres")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--porte", action="store_true")
    a = ap.parse_args(argv)
    if a.porte:
        return porte()
    print("usage : --porte (API : tools.interfaces.console exec / serveur)")
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
