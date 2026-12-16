#!/usr/bin/env python3
"""test_fuzz_sessions_fichier.py — A181 : fuzz des fichiers JSON de SessionStore.

Vérifie la robustesse de `SessionStore(chemin=...)` : fichiers invalides refusés par
`Refus` nommé `SESSIONS_ILLISIBLE` sans exception non rattrapée, snapshot minimal et
fichier absent, rechargement d'un snapshot valide, corruption après coup, permissions
0600 et écriture atomique sans `.tmp.*`, contrôles négatifs (session malformée, TTL).
"""
from __future__ import annotations

import json
import pathlib
import stat
import sys
import tempfile
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import sessions as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

SNAPSHOT_VIDE = {"schema": "drave.sessions", "version": 1, "seq": 0, "sessions": []}
ETAT_EXECUTEUR = {
    "jeu": "morpion", "nature": "etat",
    "corps": {"cases": [None] * 9, "taille": 3, "trait": "X"},
    "annotation": {"langue": "notation", "format": "canonique",
                   "confiance": 1.0, "ambiguites": [], "surface": ""},
}


def session_valide(**surcharges):
    session = {
        "id": "sess-1", "genre": "interaction",
        "cree": 100.0, "dernier": 100.0, "ttl_s": 3600.0,
        "permissions": [], "max_noeuds": 50,
        "etat": {}, "etat_courant": None,
        "evenements": [], "executions": 0,
    }
    session.update(surcharges)
    return session


def snapshot(sessions):
    return {**SNAPSHOT_VIDE, "sessions": list(sessions)}


def json_compact(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def session_sans(*champs):
    session = session_valide()
    for champ in champs:
        del session[champ]
    return session


def snapshot_avec_valeur_brute(champ, valeur_brute, **surcharges):
    """Construit un JSON où le champ reçoit la valeur brute (ex. 1e400, 10**5000)."""
    session = session_valide(**{champ: "__VALEUR_BRUTE__", **surcharges})
    texte = json_compact(snapshot([session]))
    return texte.replace('"__VALEUR_BRUTE__"', valeur_brute)


class TestFuzzSessionsFichier(unittest.TestCase):
    def _attendre_refus_illisible(self, chemin, contenu=None, octets=None):
        if octets is not None:
            chemin.write_bytes(octets)
        else:
            chemin.write_text(contenu, encoding="utf-8")
        try:
            magasin = S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
        except Refus as exc:
            self.assertEqual(exc.code, "SESSIONS_ILLISIBLE")
        except Exception as exc:  # noqa: BLE001 — on exige zéro exception non rattrapée
            self.fail(f"exception non rattrapée au chargement : "
                      f"{type(exc).__name__} : {exc}")
        else:
            try:
                magasin.lister()
            except Exception as exc:  # noqa: BLE001
                self.fail(f"snapshot invalide accepté puis exception non rattrapée : "
                          f"{type(exc).__name__} : {exc}")
            self.fail("snapshot invalide accepté silencieusement "
                      "(Refus SESSIONS_ILLISIBLE attendu)")

    def _verifier_aucun_tmp(self, dossier, nom):
        temporaires = sorted(p.name for p in dossier.iterdir()
                             if ".tmp." in p.name or p.name.startswith(nom + ".tmp."))
        self.assertEqual(temporaires, [], f"fichiers temporaires laissés : {temporaires}")

    def test_fichiers_invalides_refuses(self):
        entier_5000 = "9" * 5000
        puissance_5000 = "1" + "0" * 5000
        cas = {
            "json_casse": "{pas du json",
            "entier_plus_4300_chiffres_dans_seq": '{"seq":' + entier_5000 + '}',
            "utf8_invalide": b'\xff\xfe{"schema":"drave.sessions"}',
            "racine_non_objet": "[]",
            "schema_errone": json_compact({**SNAPSHOT_VIDE, "schema": "autre"}),
            "version_erronee": json_compact({**SNAPSHOT_VIDE, "version": 2}),
            "sessions_non_liste": json_compact({**SNAPSHOT_VIDE, "sessions": {}}),
            "session_sans_id": json_compact(snapshot([session_sans("id")])),
            "session_sans_genre": json_compact(snapshot([session_sans("genre")])),
            "session_sans_cree": json_compact(snapshot([session_sans("cree")])),
            "session_sans_dernier": json_compact(snapshot([session_sans("dernier")])),
            "session_sans_ttl_s": json_compact(snapshot([session_sans("ttl_s")])),
            "genre_inconnu": json_compact(snapshot([session_valide(genre="inconnu")])),
            "permissions_chaine": json_compact(snapshot([
                session_valide(permissions="p.x")])),
            "permissions_objet": json_compact(snapshot([
                session_valide(permissions={"p.x": True})])),
            "etat_interaction_etats_non_dict": json_compact(snapshot([
                session_valide(etat={"_etats": "corrompu"})])),
            "etat_executeur_journal_non_dict": json_compact(snapshot([
                session_valide(genre="executeur", etat={"journal": "corrompu"},
                               etat_courant={})])),
            "ttl_s_texte": json_compact(snapshot([session_valide(ttl_s="abc")])),
            "ttl_s_null": json_compact(snapshot([session_valide(ttl_s=None)])),
            "dernier_texte": json_compact(snapshot([session_valide(dernier="abc")])),
            "dernier_null": json_compact(snapshot([session_valide(dernier=None)])),
            "ttl_s_10_puissance_5000": snapshot_avec_valeur_brute(
                "ttl_s", puissance_5000),
            "dernier_10_puissance_5000": snapshot_avec_valeur_brute(
                "dernier", puissance_5000),
            "ttl_s_infini_1e400": snapshot_avec_valeur_brute("ttl_s", "1e400"),
            "dernier_infini_1e400": snapshot_avec_valeur_brute("dernier", "1e400"),
            "seq_texte_non_numerique": json_compact({**SNAPSHOT_VIDE, "seq": "abc"}),
            "seq_objet": json_compact({**SNAPSHOT_VIDE, "seq": {"x": 1}}),
            "evenements_non_liste": json_compact(snapshot([
                session_valide(evenements=42)])),
        }
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            for nom, contenu in cas.items():
                with self.subTest(cas=nom):
                    if isinstance(contenu, bytes):
                        self._attendre_refus_illisible(chemin, octets=contenu)
                    else:
                        self._attendre_refus_illisible(chemin, contenu=contenu)

    def test_snapshot_valide_minimal_et_fichier_absent(self):
        with tempfile.TemporaryDirectory() as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "minimal.json"
            chemin.write_text(json_compact(SNAPSHOT_VIDE), encoding="utf-8")
            st = S.SessionStore(chemin=chemin)
            self.assertEqual(st.lister()["n"], 0)
            self.assertEqual(st.lister()["sessions"], [])
            absent = dossier / "absent.json"
            st_absent = S.SessionStore(chemin=absent)
            self.assertEqual(st_absent.lister()["n"], 0)
            self.assertFalse(absent.exists())

    def test_rechargement_snapshot_valide(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            horloge = {"t": 100.0}
            st = S.SessionStore(horloge=lambda: horloge["t"], ttl_s=3600.0,
                                max_sessions=8, chemin=chemin)
            si = st.creer("interaction", permissions=["p.x"])
            se = st.creer("executeur", permissions=["partie.jouer"],
                          etat_initial=ETAT_EXECUTEUR)
            self.assertTrue(si["ok"], si.get("refus"))
            self.assertTrue(se["ok"], se.get("refus"))
            sid_i, sid_e = si["session_id"], se["session_id"]
            evt = {"type": "demande", "surface": "jouer case:4",
                   "format": "commande-console"}
            r_evt = st.evenement(sid_i, evt)
            self.assertTrue(r_evt["ok"], r_evt.get("refus"))
            r_exec = st.executer(
                sid_e, A.interpreter("jouer case:0", "commande-console"))
            self.assertTrue(r_exec["ok"], r_exec.get("refus"))
            self.assertTrue(chemin.exists())

            st2 = S.SessionStore(horloge=lambda: horloge["t"], ttl_s=3600.0,
                                 max_sessions=8, chemin=chemin)
            listing = st2.lister()
            self.assertEqual(listing["n"], 2)
            par_id = {x["session_id"]: x for x in listing["sessions"]}
            self.assertEqual(par_id[sid_i]["genre"], "interaction")
            self.assertEqual(par_id[sid_i]["permissions"], ["p.x"])
            self.assertEqual(par_id[sid_i]["evenements"], 1)
            self.assertEqual(par_id[sid_i]["executions"], 0)
            self.assertEqual(par_id[sid_e]["genre"], "executeur")
            self.assertEqual(par_id[sid_e]["permissions"], ["partie.jouer"])
            self.assertEqual(par_id[sid_e]["executions"], 1)
            audit_i = st2.audit(sid_i)
            self.assertTrue(audit_i["ok"], audit_i.get("refus"))
            self.assertEqual(audit_i["resultat"]["evenements"], [evt])
            audit_e = st2.audit(sid_e)
            self.assertTrue(audit_e["ok"], audit_e.get("refus"))
            self.assertEqual(len(audit_e["resultat"]["journal"]), 1)
            r_exec2 = st2.executer(
                sid_e, A.interpreter("jouer case:1", "commande-console"))
            self.assertTrue(r_exec2["ok"], r_exec2.get("refus"))

    def test_snapshot_corrompu_apres_coup_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "sessions.json"
            st = S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
            self.assertTrue(st.creer("interaction")["ok"])
            valide = chemin.read_text(encoding="utf-8")
            st2 = S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
            self.assertEqual(st2.lister()["n"], 1)

            chemin.write_text('{"schema":"drave.sessions", "tronque"',
                              encoding="utf-8")
            with self.assertRaises(Refus) as ctx:
                S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

            donnees = json.loads(valide)
            donnees["sessions"][0].pop("genre")
            chemin.write_text(json.dumps(donnees), encoding="utf-8")
            with self.assertRaises(Refus) as ctx:
                S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

    def test_mode_0600_et_sauver_atomique(self):
        with tempfile.TemporaryDirectory() as d:
            dossier = pathlib.Path(d)
            chemin = dossier / "sessions.json"
            chemin.write_text(json_compact(SNAPSHOT_VIDE), encoding="utf-8")
            chemin.chmod(0o644)
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o644)
            st = S.SessionStore(horloge=lambda: 100.0, chemin=chemin)
            r1 = st.creer("interaction")
            self.assertTrue(r1["ok"], r1.get("refus"))
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            self._verifier_aucun_tmp(dossier, chemin.name)
            r2 = st.creer("executeur")
            self.assertTrue(r2["ok"], r2.get("refus"))
            self.assertEqual(stat.S_IMODE(chemin.stat().st_mode), 0o600)
            self._verifier_aucun_tmp(dossier, chemin.name)

    def test_controle_negatif_session_malformee_et_ttl(self):
        with tempfile.TemporaryDirectory() as d:
            dossier = pathlib.Path(d)
            chemin_mal = dossier / "malforme.json"
            chemin_mal.write_text(
                json_compact(snapshot([session_sans("id")])), encoding="utf-8")
            with self.assertRaises(Refus) as ctx:
                S.SessionStore(chemin=chemin_mal)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

            chemin_ttl = dossier / "ttl_invalide.json"
            chemin_ttl.write_text(
                json_compact(snapshot([session_valide(ttl_s="pas-un-nombre")])),
                encoding="utf-8")
            with self.assertRaises(Refus) as ctx:
                S.SessionStore(chemin=chemin_ttl)
            self.assertEqual(ctx.exception.code, "SESSIONS_ILLISIBLE")

            chemin_exp = dossier / "expiree.json"
            chemin_exp.write_text(
                json_compact(snapshot([session_valide(
                    id="sess-expiree", cree=100.0, dernier=100.0, ttl_s=10.0)])),
                encoding="utf-8")
            st = S.SessionStore(horloge=lambda: 200.0, chemin=chemin_exp)
            r = st.evenement("sess-expiree", {"type": "interruption"})
            self.assertFalse(r["ok"])
            self.assertEqual(r["refus"]["code"], "SESSION_EXPIREE")
            self.assertEqual(st.lister()["n"], 0)
            st_recharge = S.SessionStore(horloge=lambda: 200.0, chemin=chemin_exp)
            self.assertEqual(st_recharge.lister()["n"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
