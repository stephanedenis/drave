#!/usr/bin/env python3
"""test_concurrence_promotion.py — A175 : promotions/socle concurrents via le routeur."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import threading
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import socle as S  # noqa: E402
from tools.interfaces import commandes as C  # noqa: E402

FAIT = {"porte": True, "controle_negatif": "temoin"}


def _req(commande: str, params: dict) -> dict:
    return {"schema": "drave.commande", "version": 1, "commande": commande, "params": params}


class TestConcurrencePromotion(unittest.TestCase):
    def test_promotions_concurrentes_sidecar(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = pathlib.Path(d) / "socle.jsonl"
            sidecar = pathlib.Path(str(chemin) + ".dico.json")
            C.configurer(socle_path=str(chemin), reinitialiser_store=True)
            # 4 tokens inconnus partagés par 3 contenus chacun
            tokens = ["zorgon", "plimbluk", "vrakthar", "quasar"]
            textes = []
            for t in tokens:
                textes += [f"Le {t} dort.", f"Le {t} mange.", f"Le {t} chante."]
            rep = C.executer(_req("socle.enregistrer", {"texte": textes[0], "langue": "fr"}))
            self.assertEqual(rep["statut"], "ok")
            # enregistrement concurrent des autres textes
            erreurs: list[str] = []
            def _enr(tx: str) -> None:
                try:
                    r = C.executer(_req("socle.enregistrer", {"texte": tx, "langue": "fr"}))
                    if r["statut"] != "ok":
                        erreurs.append(f"{tx}: {r}")
                except Exception as exc:  # noqa: BLE001
                    erreurs.append(f"{tx}: {exc}")
            fils = [threading.Thread(target=_enr, args=(tx,)) for tx in textes[1:]]
            for f in fils: f.start()
            for f in fils: f.join(timeout=15)
            self.assertEqual(erreurs, [])
            # promotions concurrentes des 4 tokens
            res: list[tuple[str, dict]] = []
            def _prom(tok: str) -> None:
                try:
                    r = C.executer(_req("promotion.promouvoir",
                                        {"textes": textes, "ecart": tok, "fait": FAIT}))
                    res.append((tok, r))
                except Exception as exc:  # noqa: BLE001
                    res.append((tok, {"statut": "exception", "erreur": repr(exc)}))
            fils = [threading.Thread(target=_prom, args=(t,)) for t in tokens]
            for f in fils: f.start()
            for f in fils: f.join(timeout=30)
            self.assertEqual(len(res), 4)
            ok = [t for t, r in res if r.get("statut") == "ok"]
            self.assertEqual(len(ok), 4, res)
            # aucune réponse en erreur interne / exception
            for t, r in res:
                self.assertIn(r.get("statut"), ("ok", "refus"), (t, r))
                if r.get("statut") == "refus":
                    self.assertTrue(r.get("refus", {}).get("code"), (t, r))
            # sidecar valide, 0600, JSONL relisible et tous les objets décodables sous le dico final
            dico = C._lire_dictionnaire_actif()
            self.assertIsNotNone(dico)
            S.valide_dictionnaire(dico)
            self.assertEqual((sidecar.stat().st_mode & 0o777), 0o600)
            socle = S.Socle(dictionnaire=dico, chemin=chemin)
            self.assertTrue(socle.objets())
            for o in socle.objets():
                d = socle.decoder(o["id"])
                self.assertTrue(d["ok"], (o["id"], d))
            # après les promotions, re-promouvoir un token réussi → DEJA_PRESENT
            for t in ok:
                r = C.executer(_req("promotion.promouvoir",
                                    {"textes": textes, "ecart": t, "fait": FAIT}))
                self.assertEqual(r["statut"], "refus", r)
                self.assertEqual(r["refus"]["code"], "DEJA_PRESENT", r)
            C.configurer(socle_path="", reinitialiser_store=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
