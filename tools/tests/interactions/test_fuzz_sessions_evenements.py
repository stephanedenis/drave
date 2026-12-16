#!/usr/bin/env python3
"""test_fuzz_sessions_evenements.py — A291 : fuzz des sessions et événements.

Vérifie qu'un magasin de sessions ne laisse échapper aucune exception pour des
entrées JSON-sérialisables malformées ou aléatoires, que chaque réponse est une
enveloppe nommée, et que le comportement est déterministe.
"""
from __future__ import annotations

import pathlib
import random
import re
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import sessions as S  # noqa: E402

GEANT = 10 ** 5000
CODE_REFUS = re.compile(r"^[A-Z][A-Z0-9_]*$")


def _magasin_et_ids():
    """Magasin mémoire avec trois sessions valides (interaction, exécuteur, fermable)."""
    st = S.SessionStore()
    si = st.creer("interaction", permissions=["lire"], ttl_s=3600.0)
    se = st.creer("executeur", permissions=["partie.jouer"], max_noeuds=50,
                  ttl_s=3600.0, etat_initial={})
    sf = st.creer("interaction", permissions=["lire"], ttl_s=3600.0)
    return st, [si["session_id"], se["session_id"], sf["session_id"]]


def _appels_fuzz() -> list[tuple[str, tuple, dict]]:
    """Génère 150 appels malformés/aléatoires reproductibles (graine 20261216)."""
    rng = random.Random(20261216)
    genres = ["interaction", "executeur", None, {}, [], True, GEANT, GEANT,
              "inconnu", 0, "magie"]
    permissions = [None, [], ["lire"], ["partie.jouer", "lire"], {}, [None],
                   [1], GEANT, [GEANT], True, "lire", {"x": 1}]
    ttls = [None, 60.0, 3600.0, 0, -1, True, [], {}, GEANT, "60", 30.0, 7200.0]
    maxs = [1, 5, 50, None, True, 0, -1, {}, [], "50", GEANT, 1.5]
    etats = [None, {}, {"jeu": "morpion"}, [], "etat", GEANT, True,
             {"x": GEANT}, {"sous": [GEANT]}, 3]
    ids_malformes = [None, {}, [], GEANT, 7, "", "inconnu", "sess-999"]
    evenements = [
        None, {}, [], [], [], "evenement", "evenement", "evenement", 7, True,
        GEANT,
        {"type": None}, {"type": []}, {"type": {}}, {"type": GEANT},
        {"type": "inconnu"}, {"type": "demande"},
        {"type": "demande", "surface": None},
        {"type": "demande", "surface": {}},
        {"type": "demande", "surface": GEANT},
        {"type": "demande", "surface": "jouer case:4",
         "format": "commande-console"},
        {"type": "demande", "surface": "jouer case:4", "format": None},
        {"type": "interruption"}, {"type": "interruption", "x": 1},
        {"type": "interruption", "x": GEANT},
        {"type": "reponse", "x": GEANT},
        {"type": "demande", "candidats": [GEANT]},
    ]
    actions = [
        None, {}, [], "action", 5, True, GEANT,
        {"type": None}, {"x": GEANT}, {"corps": None},
        {"jeu": "morpion", "nature": "action", "corps": {}},
        {"jeu": "morpion", "nature": "action", "corps": {"x": GEANT}},
        {"jeu": "morpion", "nature": "action",
         "corps": {"verbe": None, "cible": {}, "domaine": []}},
        {"jeu": "morpion", "nature": "action",
         "corps": {"verbe": 1, "cible": 2, "domaine": 3}},
        {"jeu": "morpion", "nature": "action",
         "corps": {"verbe": "jouer", "cible": "case:0", "domaine": "morpion"}},
    ]
    contextes = [
        None, {}, {"x": 1}, {"a": GEANT}, [], [1], ["a"], "abc", 7, True,
        [["a", 1]], {GEANT: "cle"}, {"permissions": ["tout"]},
    ]
    exec_ids = [
        None, {}, [], GEANT, True, 7, "exec-1", "inconnu", ["x"], "",
        {"id": "exec-1"},
    ]

    operations = (["creer"] * 30 + ["evenement"] * 35 + ["executer"] * 35
                  + ["annuler"] * 15 + ["audit"] * 15 + ["fermer"] * 20)
    rng.shuffle(operations)
    appels: list[tuple[str, tuple, dict]] = []
    for operation in operations:
        if operation == "creer":
            kwargs = {"genre": "interaction", "permissions": [],
                      "ttl_s": 3600.0, "max_noeuds": 10}
            for cle, pool in (("genre", genres), ("permissions", permissions),
                              ("ttl_s", ttls), ("max_noeuds", maxs)):
                if rng.random() < 0.5:
                    kwargs[cle] = rng.choice(pool)
            if rng.random() < 0.5:
                kwargs["etat_initial"] = rng.choice(etats)
            appels.append(("creer", (), kwargs))
        elif operation == "evenement":
            sid = "sess-1" if rng.random() < 0.5 else rng.choice(
                ids_malformes + ["sess-2", "sess-3"])
            appels.append(("evenement", (sid, rng.choice(evenements)), {}))
        elif operation == "executer":
            sid = "sess-2" if rng.random() < 0.6 else rng.choice(
                ids_malformes + ["sess-1", "sess-3"])
            appels.append(("executer",
                           (sid, rng.choice(actions), rng.choice(contextes)), {}))
        elif operation == "annuler":
            sid = "sess-2" if rng.random() < 0.6 else rng.choice(
                ids_malformes + ["sess-1", "sess-3"])
            appels.append(("annuler", (sid, rng.choice(exec_ids)), {}))
        elif operation == "audit":
            sid = rng.choice(["sess-1", "sess-2", "sess-3"] + ids_malformes)
            appels.append(("audit", (sid,), {}))
        else:
            sid = "sess-3" if rng.random() < 0.5 else rng.choice(ids_malformes)
            appels.append(("fermer", (sid,), {}))
    return appels


def _jouer(st, appels):
    """Exécute les appels et retourne les résultats ou exceptions capturées."""
    retours = []
    for nom, args, kwargs in appels:
        try:
            retours.append(("valeur", getattr(st, nom)(*args, **kwargs)))
        except Exception as exc:  # noqa: BLE001 — on veut tout consigner
            retours.append(("exception", type(exc).__name__, str(exc)[:100]))
    return retours


class TestFuzzSessionsEvenements(unittest.TestCase):
    def test_fuzz_memoire_150_appels(self):
        appels = _appels_fuzz()
        self.assertEqual(len(appels), 150)
        st1, _ = _magasin_et_ids()
        st2, _ = _magasin_et_ids()
        r1 = _jouer(st1, appels)
        r2 = _jouer(st2, appels)
        anomalies: list[str] = []
        vus: set[tuple[str, str]] = set()
        for i, ((nom, _args, _kwargs), retour) in enumerate(zip(appels, r1)):
            if retour[0] == "exception":
                cle = (nom, retour[1])
                if cle not in vus:
                    vus.add(cle)
                    anomalies.append(
                        f"appel #{i} {nom}: exception non rattrapée "
                        f"{retour[1]} : {retour[2]}")
                continue
            valeur = retour[1]
            if not isinstance(valeur, dict):
                anomalies.append(
                    f"appel #{i} {nom}: retour {type(valeur).__name__} non dict")
                continue
            if not isinstance(valeur.get("ok"), bool):
                anomalies.append(
                    f"appel #{i} {nom}: ok non booléen ({type(valeur.get('ok')).__name__})")
            if valeur.get("ok") is False:
                refus = valeur.get("refus")
                code = refus.get("code") if isinstance(refus, dict) else None
                if not isinstance(code, str) or not CODE_REFUS.match(code):
                    anomalies.append(
                        f"appel #{i} {nom}: refus non nommé ({code!r})")
        for i, ((nom, _args, _kwargs), a, b) in enumerate(zip(appels, r1, r2)):
            if a != b:
                anomalies.append(f"déterminisme : appel #{i} {nom} divergent")
        if anomalies:
            self.fail("Anomalies fuzz :\n" + "\n".join(anomalies[:10]))

    def test_controle_negatif_10_cas_invalides(self):
        st = S.SessionStore()
        si = st.creer("interaction")["session_id"]
        se = st.creer("executeur", permissions=["partie.jouer"])["session_id"]
        borne = S.SessionStore(max_sessions=1)
        borne.creer("interaction")
        cas = [
            ("genre_inconnu", lambda: st.creer(genre="magie"), "GENRE_INCONNU"),
            ("ttl_hors_bornes", lambda: st.creer(ttl_s=GEANT), "CONFIG_INVALIDE"),
            ("max_noeuds_booleen", lambda: st.creer(max_noeuds=True),
             "CONFIG_INVALIDE"),
            ("permissions_non_textuelles", lambda: st.creer(permissions=[1]),
             "PERMISSIONS_INVALIDES"),
            ("etat_initial_non_objet",
             lambda: st.creer(genre="executeur", etat_initial=[]),
             "ETAT_INVALIDE"),
            ("borne_sessions", lambda: borne.creer("interaction"),
             "TROP_DE_SESSIONS"),
            ("session_inconnue",
             lambda: st.evenement("absente", {"type": "interruption"}),
             "SESSION_INCONNUE"),
            ("mauvais_genre_evenement",
             lambda: st.evenement(se, {"type": "interruption"}),
             "MAUVAIS_GENRE"),
            ("evenement_invalide", lambda: st.evenement(si, None),
             "EVENEMENT_INVALIDE"),
            ("evenement_type_inconnu",
             lambda: st.evenement(si, {"type": "inconnu"}),
             "EVENEMENT_INCONNU"),
        ]
        self.assertEqual(len(cas), 10)
        for nom, appel, code_attendu in cas:
            with self.subTest(cas=nom):
                r = appel()
                self.assertIsInstance(r, dict, nom)
                self.assertIs(r.get("ok"), False, nom)
                self.assertIsInstance(r.get("refus"), dict, nom)
                self.assertEqual(r["refus"].get("code"), code_attendu, nom)

    def test_controle_positif(self):
        st = S.SessionStore()
        c = st.creer("interaction", permissions=["lire"], ttl_s=3600.0)
        self.assertIs(c.get("ok"), True)
        sid = c["session_id"]
        e = st.evenement(sid, {"type": "demande", "surface": "jouer case:4",
                               "format": "commande-console"})
        self.assertIs(e.get("ok"), True, e.get("refus"))
        self.assertEqual(e["resultat"]["etat"]["statut"], "settled")
        a = st.audit(sid)
        self.assertIs(a.get("ok"), True, a.get("refus"))
        self.assertEqual(len(a["resultat"]["evenements"]), 1)
        f = st.fermer(sid)
        self.assertIs(f.get("ok"), True, f.get("refus"))
        self.assertEqual(st.lister()["n"], 0)

    def test_store_fichier_temporaire_un_cas(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            st = S.SessionStore(chemin=chemin)
            sid = st.creer("interaction")["session_id"]
            r = None
            erreur = None
            try:
                r = st.evenement(sid, {"type": "interruption", "x": GEANT})
            except Exception as exc:  # noqa: BLE001 — doit être une enveloppe
                erreur = exc
            if erreur is not None:
                self.fail("cas fichier (événement à entier géant) : exception "
                          f"non rattrapée {type(erreur).__name__} : "
                          f"{str(erreur)[:100]}")
            self.assertIsInstance(r, dict)
            self.assertIsInstance(r.get("ok"), bool)
            if r["ok"] is False:
                refus = r.get("refus")
                self.assertIsInstance(refus, dict)
                self.assertTrue(CODE_REFUS.match(refus.get("code", "")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
