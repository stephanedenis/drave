#!/usr/bin/env python3
"""test_fuzz_socle_promotion.py — A279 : fuzz mémoire de socle.py et promotion.py.

Génère 200 appels d'API publiques avec ``random.Random(20261216)`` sur un ``Socle()`` en
mémoire : entrées JSON-sérialisables aléatoires et malformées (textes, langues, sources,
objets, dictionnaires, écarts, faits, cibles, seuils, références git). Vérifie l'absence
d'exception non rattrapée, l'enveloppe ``dict`` à ``ok`` booléen et refus nommé, le
déterminisme (rejeu identique sur un second socle), l'absence d'altération du socle et des
arguments par promotion, un contrôle négatif de 10 entrées invalides et un contrôle positif
(enregistrer/décoder fidèle + promotion dragon avec dictionnaire_avant/apres).
"""
from __future__ import annotations

import copy
import json
import pathlib
import random
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import promotion as P  # noqa: E402
from tools.interactions import socle as S  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402


API_ENVELOPPE = {
    "socle.enregistrer", "socle.lire", "socle.decoder", "socle.diff",
    "socle.versionner", "socle.candidats", "promotion.detecter_candidats",
    "promotion.promouvoir", "promotion.verifier_version",
}
APIS_200 = [
    "socle.enregistrer", "socle.lire", "socle.decoder", "socle.diff",
    "socle.versionner", "socle.encoder", "socle.tokeniser",
    "socle.valide_dictionnaire", "socle.version_dictionnaire", "socle.candidats",
    "promotion.detecter_candidats", "promotion.promouvoir",
    "promotion.verifier_version",
]


def _court(valeur: object, limite: int = 180) -> str:
    texte = repr(valeur)
    return texte if len(texte) <= limite else texte[:limite] + "…"


def _resume_appel(api: str, args: tuple, kwargs: dict) -> str:
    if api == "socle.decoder" and args and isinstance(args[0], dict):
        objet = args[0]
        return (f"objet clés={sorted(objet)} "
                f"dictionnaire={_court(objet.get('dictionnaire'), 100)}")
    return _court((args, kwargs))


class _Pioche:
    """Pioche déterministe : mélange avec le RNG fourni, retire une valeur par appel."""

    def __init__(self, rng: random.Random, valeurs: list) -> None:
        self.rng = rng
        self.valeurs = copy.deepcopy(valeurs)
        self.pile: list = []
        self._melanger()

    def _melanger(self) -> None:
        self.pile = copy.deepcopy(self.valeurs)
        self.rng.shuffle(self.pile)

    def tire(self):
        if not self.pile:
            self._melanger()
        return copy.deepcopy(self.pile.pop())


FONCTIONS_SOCLE = {"tokeniser", "valide_dictionnaire", "version_dictionnaire"}


def _executer(socle: S.Socle, api: str, args: tuple, kwargs: dict):
    if api.startswith("socle."):
        nom = api.split(".", 1)[1]
        if nom in FONCTIONS_SOCLE:
            return getattr(S, nom)(*args, **kwargs)
        return getattr(socle, nom)(*args, **kwargs)
    nom = api.split(".", 1)[1]
    if nom == "verifier_version":
        return P.verifier_version(*args, **kwargs)
    return getattr(P, nom)(socle, *args, **kwargs)


class TestFuzzSoclePromotion(unittest.TestCase):
    @staticmethod
    def _pools():
        dico = copy.deepcopy(S.Socle().dictionnaire)
        dico_alt = copy.deepcopy(dico)
        dico_alt["nom"] = "socle-alt"
        dico_alt["nipada"]["contenus"] = list(dico_alt["nipada"]["contenus"]) + ["dragon"]
        dico_ok = dico
        objet = S.Socle().encoder("Le chat dort.", langue="fr")

        def variante(**champs):
            o = copy.deepcopy(objet)
            o.update(champs)
            return o

        textes = [
            None, 0, 42, 10**40, True, 3.5, ["texte"], {"texte": "x"}, "",
            "Le chat dort.", "Le dragon dort.", "Le dragon mange.",
            "Le chat 😀 dort à Paris.", "é" * 400,
        ]
        langues = [
            None, "fr", "und", 0, 42, 10**40, True, 1.5, ["fr"],
            {"langue": "fr"}, "", "é" * 200, "😀", "\n",
        ]
        dictionnaires = [
            None, dico_ok, dico_alt, {},
            {"schema": "drave.dictionnaire"},
            {**dico_ok, "schema": "autre"},
            {**dico_ok, "version": 2},
            {**dico_ok, "nom": 42},
            {**dico_ok, "noyau": {}},
            {**dico_ok, "noyau": {"structures": ["__dup__", "__dup__"]}},
            {**dico_ok, "noyau": {"structures": ["chat", 5]}},
            {**dico_ok, "patchs": [1.5]},
            {**dico_ok, "patchs": [10**80]},
            {**dico_ok, "nom": "nom-é😀"},
        ]
        objets = [
            None, 42, ["x"], "inconnu", {},
            {"schema": "drave.objet"},
            variante(extra=1),
            variante(schema="autre"),
            variante(version=2),
            {k: v for k, v in objet.items() if k != "corps"},
            variante(sha256="0" * 64),
            variante(annotation=5),
            variante(dictionnaire={"nom": "x", "version": 5}),
        ]
        ids = [
            None, 42, 10**40, ["x"], {"a": 1}, True, "", "inconnu",
            "sha256:inconnu", objet["id"], "é" * 200,
        ]
        ecarts = [
            None, 0, 42, 10**40, True, ["dragon"], {"ecart": "dragon"}, "",
            "inconnu", "dragon", "à", "chat",
        ]
        faits = [
            None, 0, 42, "fait", ["porte"], {}, {"porte": True},
            {"porte": False, "controle_negatif": "temoin"},
            {"porte": 1, "controle_negatif": "temoin"},
            {"porte": True, "controle_negatif": None},
            {"porte": True, "controle_negatif": ""},
            {"porte": True, "controle_negatif": False},
            {"porte": True, "controle_negatif": {"temoin": "hash", "attendu": "refus"},
             "dispositif": "fuzz"},
            {"porte": True, "controle_negatif": {"temoin": "x"}, "extra": 1},
        ]
        cibles = [
            None, 0, 42, True, 3.5, ["noyau"], {"cible": "noyau"}, "", "autre",
            "noyau", "nipada",
        ]
        references = [
            None, "", "ref-test", 0, 42, 10**40, True, 1.5, ["ref"],
            {"ref": "x"}, "é" * 100,
        ]
        seuils = [
            0, -1, -100, 2, 1, 10**40, "2", "texte", 2.0, None, True, False,
            [2], {"m": 2},
        ]
        versions = [
            None, "", 0, 5, 10**40, True, 1.5, ["version"], {"version": "x"},
            "0" * 64, S.Socle().version, "é" * 64,
        ]
        dicos_petits = [None, dico_ok, dico_alt, {}, {**dico_ok, "version": 2},
                        {**dico_ok, "patchs": [1.5]}]
        return {
            "textes": textes, "langues": langues, "dictionnaires": dictionnaires,
            "objets": objets, "ids": ids, "ecarts": ecarts, "faits": faits,
            "cibles": cibles, "references": references, "seuils": seuils,
            "versions": versions, "dicos_petits": dicos_petits,
        }

    def _generer_200_appels(self) -> list[tuple[str, tuple, dict]]:
        rng = random.Random(20261216)
        pools = self._pools()
        pioches = {nom: _Pioche(rng, valeurs) for nom, valeurs in pools.items()}
        apis = APIS_200 * 15 + APIS_200[:5]  # 195 + 5 = 200
        rng.shuffle(apis)
        appels: list[tuple[str, tuple, dict]] = []
        for api in apis:
            if api in ("socle.enregistrer", "socle.encoder"):
                args = (pioches["textes"].tire(),)
                kwargs = {"langue": pioches["langues"].tire(),
                          "source": pioches["langues"].tire()}
            elif api == "socle.tokeniser":
                args, kwargs = (pioches["textes"].tire(),), {}
            elif api == "socle.lire":
                args, kwargs = (pioches["ids"].tire(),), {}
            elif api == "socle.decoder":
                args = (pioches["objets"].tire(),)
                kwargs = {"dictionnaire": pioches["dicos_petits"].tire()}
            elif api == "socle.diff":
                args = (pioches["objets"].tire(), pioches["objets"].tire())
                kwargs = {}
            elif api in ("socle.versionner", "socle.valide_dictionnaire",
                         "socle.version_dictionnaire"):
                args, kwargs = (pioches["dictionnaires"].tire(),), {}
            elif api == "socle.candidats":
                args, kwargs = (), {}
            elif api == "promotion.detecter_candidats":
                args, kwargs = (), {"min_contenus": pioches["seuils"].tire()}
            elif api == "promotion.promouvoir":
                args = (pioches["ecarts"].tire(), pioches["faits"].tire())
                kwargs = {
                    "cible": pioches["cibles"].tire(),
                    "reference_git": pioches["references"].tire(),
                    "min_contenus": pioches["seuils"].tire(),
                }
            elif api == "promotion.verifier_version":
                args = (pioches["dictionnaires"].tire(), pioches["versions"].tire())
                kwargs = {"reference_git": pioches["references"].tire()}
            else:  # pragma: no cover — garde-fou de génération
                raise AssertionError(f"API inconnue : {api}")
            appels.append((api, args, kwargs))
        self.assertEqual(len(appels), 200)
        for api, args, kwargs in appels:
            try:
                json.dumps({"args": list(args), "kwargs": kwargs}, ensure_ascii=True)
            except Exception as exc:  # pragma: no cover
                self.fail(f"entrée générée non JSON-sérialisable ({api}) : {exc}")
        return appels

    def _executer_et_verifier(self, socle: S.Socle, appels):
        anomalies: list[str] = []
        sorties: list = []
        for index, (api, args, kwargs) in enumerate(appels):
            args_exec, kwargs_exec = copy.deepcopy(args), copy.deepcopy(kwargs)
            args_avant, kwargs_avant = copy.deepcopy(args_exec), copy.deepcopy(kwargs_exec)
            dico_avant = copy.deepcopy(socle.dictionnaire)
            version_avant = socle.version
            objets_avant = socle.objets()
            enveloppe = api in API_ENVELOPPE

            try:
                resultat = _executer(socle, api, args_exec, kwargs_exec)
            except Refus as exc:
                sorties.append(("refus", exc.code, str(exc)))
                if enveloppe:
                    anomalies.append(
                        f"appel #{index} {api} args={_resume_appel(api, args, kwargs)} : "
                        f"Refus {exc.code!r} levé au lieu d'une enveloppe")
                elif not (isinstance(exc.code, str) and exc.code
                          and isinstance(getattr(exc, "message", ""), str)
                          and exc.message):
                    anomalies.append(
                        f"appel #{index} {api} : refus nommé incomplet "
                        f"code={exc.code!r} message={getattr(exc, 'message', None)!r}")
                continue
            except Exception as exc:  # noqa: BLE001 — on collecte pour juger
                sorties.append(("exception", type(exc).__name__, str(exc)))
                anomalies.append(
                    f"appel #{index} {api} args={_resume_appel(api, args, kwargs)} : "
                    f"exception non rattrapée {type(exc).__name__}: {exc}")
                continue

            sorties.append(("ok", resultat))
            if enveloppe:
                if not isinstance(resultat, dict):
                    anomalies.append(
                        f"appel #{index} {api} : enveloppe non dict ({type(resultat).__name__})")
                else:
                    if not isinstance(resultat.get("ok"), bool):
                        anomalies.append(
                            f"appel #{index} {api} : ok non booléen ({resultat.get('ok')!r})")
                    elif resultat["ok"] is False:
                        refus = resultat.get("refus")
                        if not (isinstance(refus, dict)
                                and isinstance(refus.get("code"), str) and refus["code"]
                                and isinstance(refus.get("message"), str)
                                and refus["message"]):
                            anomalies.append(
                                f"appel #{index} {api} : refus non nommé ({_court(refus)})")
                    elif resultat.get("refus") is not None:
                        anomalies.append(
                            f"appel #{index} {api} : ok True mais refus={_court(resultat.get('refus'))}")
            else:
                if api == "socle.encoder":
                    if not (isinstance(resultat, dict)
                            and resultat.get("schema") == "drave.objet"
                            and isinstance(resultat.get("id"), str)
                            and resultat["id"].startswith("sha256:")):
                        anomalies.append(f"appel #{index} {api} : objet encodé invalide")
                elif api == "socle.tokeniser":
                    texte = args[0] if args else kwargs.get("texte")
                    if not (isinstance(resultat, list)
                            and all(isinstance(t, str) for t in resultat)
                            and "".join(resultat) == texte):
                        anomalies.append(f"appel #{index} {api} : tokenisation non fidèle")
                elif api == "socle.valide_dictionnaire":
                    if not (isinstance(resultat, dict)
                            and resultat.get("schema") == "drave.dictionnaire"):
                        anomalies.append(f"appel #{index} {api} : dictionnaire validé invalide")
                elif api == "socle.version_dictionnaire":
                    if not (isinstance(resultat, str) and len(resultat) == 64):
                        anomalies.append(f"appel #{index} {api} : version SHA-256 invalide")
            try:
                json.dumps(resultat, ensure_ascii=True)
            except Exception as exc:  # noqa: BLE001
                anomalies.append(
                    f"appel #{index} {api} : sortie non JSON-sérialisable "
                    f"{type(exc).__name__}: {exc}")
            if api.startswith("promotion."):
                if (socle.dictionnaire != dico_avant
                        or socle.version != version_avant
                        or socle.objets() != objets_avant):
                    etat = "en refus" if (isinstance(resultat, dict)
                                          and resultat.get("ok") is False) else "en succès"
                    anomalies.append(
                        f"appel #{index} {api} {etat} : socle (dictionnaire/objets) altéré")
                if args_exec != args_avant or kwargs_exec != kwargs_avant:
                    anomalies.append(
                        f"appel #{index} {api} : arguments d'entrée altérés")
        return sorties, anomalies

    def test_fuzz_200_appels(self):
        appels = self._generer_200_appels()
        socle_a, socle_b = S.Socle(), S.Socle()
        sorties_a, anomalies_a = self._executer_et_verifier(socle_a, appels)
        sorties_b, anomalies_b = self._executer_et_verifier(socle_b, appels)
        # déterminisme : même séquence d'appels -> mêmes sorties, mêmes refus/exceptions
        non_determinismes = [
            f"appel #{i} {appels[i][0]} : A={_court(sorties_a[i])} B={_court(sorties_b[i])}"
            for i in range(len(appels)) if sorties_a[i] != sorties_b[i]
        ]
        self.assertFalse(
            anomalies_a != anomalies_b,
            "les deux rejeux n'ont pas produit les mêmes anomalies")
        self.assertFalse(
            non_determinismes,
            "non-déterminisme :\n" + "\n".join(non_determinismes[:5]))
        self.assertFalse(
            anomalies_a,
            f"{len(anomalies_a)} anomalie(s) sur 200 appels :\n"
            + "\n".join(anomalies_a[:15]))

    def test_controle_negatif_10_entrees_invalides(self):
        socle = S.Socle()
        fait = {"porte": True, "controle_negatif": "temoin"}
        cas = [
            ("enregistrer texte None", lambda: socle.enregistrer(None), "TEXTE_INVALIDE"),
            ("lire id entier", lambda: socle.lire(123), "OBJET_INCONNU"),
            ("decoder dict vide", lambda: socle.decoder({}), "OBJET_INVALIDE"),
            ("versionner liste", lambda: socle.versionner([]), "DICTIONNAIRE_INVALIDE"),
            ("detecter seuil 0", lambda: P.detecter_candidats(socle, min_contenus=0),
             "SEUIL_INVALIDE"),
            ("promouvoir ecart None", lambda: P.promouvoir(socle, None, fait),
             "CANDIDAT_INCONNU"),
            ("promouvoir fait None", lambda: P.promouvoir(socle, "dragon", None),
             "FAIT_ABSENT"),
            ("promouvoir fait incomplet",
             lambda: P.promouvoir(socle, "x", {"porte": True}), "FAIT_INSUFFISANT"),
            ("promouvoir cible entière",
             lambda: P.promouvoir(socle, "x", fait, cible=5), "CIBLE_INVALIDE"),
            ("verifier version absente",
             lambda: P.verifier_version(socle.dictionnaire, None), "VERSION_ABSENTE"),
        ]
        self.assertEqual(len(cas), 10)
        dico_avant = copy.deepcopy(socle.dictionnaire)
        objets_avant = socle.objets()
        for nom, appel, code_attendu in cas:
            with self.subTest(cas=nom):
                r = appel()
                self.assertIsInstance(r, dict)
                self.assertIs(r.get("ok"), False, r)
                refus = r.get("refus")
                self.assertIsInstance(refus, dict, r)
                self.assertEqual(refus.get("code"), code_attendu, r)
                self.assertIsInstance(refus.get("message"), str)
                self.assertTrue(refus["message"])
        self.assertEqual(socle.dictionnaire, dico_avant)
        self.assertEqual(socle.objets(), objets_avant)

    def test_controle_positif_enregistrer_decoder_promotion_dragon(self):
        socle = S.Socle()
        textes = [
            "Le chat dort.", "Le dragon dort.", "Le dragon mange.",
            "Le chat 😀 dort à Paris.", "é" * 300,
        ]
        for texte in textes:
            r = socle.enregistrer(texte, langue="fr", source="fuzz-positif")
            self.assertTrue(r["ok"], r)
            obj = r["objet"]
            self.assertEqual(socle.encoder(texte, langue="fr", source="fuzz-positif"), obj)
            for d in (socle.decoder(obj), socle.decoder(obj["id"])):
                self.assertTrue(d["ok"], d)
                self.assertEqual(d["texte"], texte)
            r2 = socle.enregistrer(texte, langue="fr", source="fuzz-positif")
            self.assertTrue(r2["ok"], r2)
            self.assertEqual(r2["objet"]["id"], obj["id"])
            self.assertFalse(r2["cout"]["nouveau"])

        det = P.detecter_candidats(socle, min_contenus=2)
        self.assertTrue(det["ok"], det)
        self.assertIn("dragon", det["eligibles"])

        avant_dico = copy.deepcopy(socle.dictionnaire)
        avant_version = socle.version
        avant_objets = socle.objets()
        fait = {"porte": True,
                "controle_negatif": {"temoin": "hash_random", "attendu": "refus"},
                "dispositif": "fuzz-positif"}
        r = P.promouvoir(socle, "dragon", fait, cible="nipada", reference_git="ref-fuzz")
        self.assertTrue(r["ok"], r)
        for cle in ("dictionnaire_avant", "dictionnaire_apres"):
            self.assertIn(cle, r)
            self.assertIsInstance(r[cle], dict)
            self.assertEqual(set(r[cle]), {"nom", "version"})
            self.assertIsInstance(r[cle]["nom"], str)
            self.assertIsInstance(r[cle]["version"], str)
        self.assertEqual(r["dictionnaire_avant"]["nom"], avant_dico["nom"])
        self.assertEqual(r["dictionnaire_avant"]["version"], avant_version)
        self.assertNotEqual(r["dictionnaire_apres"]["version"], avant_version)
        self.assertIn("dragon", r["dictionnaire"]["nipada"]["contenus"])
        self.assertEqual(
            r["dictionnaire"]["nipada"]["contenus"][:len(avant_dico["nipada"]["contenus"])],
            avant_dico["nipada"]["contenus"])
        self.assertEqual(r["dictionnaire"]["noyau"]["structures"],
                         avant_dico["noyau"]["structures"])
        v_apres = P.verifier_version(
            r["dictionnaire"], r["dictionnaire_apres"]["version"], reference_git="ref-fuzz")
        self.assertTrue(v_apres["ok"], v_apres)
        self.assertEqual(v_apres["version_dictionnaire"],
                         r["dictionnaire_apres"]["version"])
        self.assertEqual(r["reference_git"], "ref-fuzz")
        self.assertEqual(socle.dictionnaire, avant_dico)
        self.assertEqual(socle.objets(), avant_objets)
        self.assertTrue(r["reencodage"])
        for ligne in r["reencodage"]:
            self.assertTrue(ligne["fidele"])
            self.assertLessEqual(ligne["patchs_apres"], ligne["patchs_avant"])
            self.assertLessEqual(ligne["taille_apres"], ligne["taille_avant"])
        self.assertGreater(r["patchs_resorbes"], 0)

        # le dictionnaire promu résorbe dragon et décode fidèlement les textes
        socle_apres = S.Socle(r["dictionnaire"])
        for texte in textes:
            rr = socle_apres.enregistrer(texte, langue="fr", source="fuzz-positif")
            self.assertTrue(rr["ok"], rr)
            d = socle_apres.decoder(rr["objet"])
            self.assertTrue(d["ok"], d)
            self.assertEqual(d["texte"], texte)
            ecarts = {p["ecart"] for p in rr["objet"]["corps"]["patchs"]}
            if "dragon" in texte:
                self.assertNotIn("dragon", ecarts)


if __name__ == "__main__":
    unittest.main(verbosity=2)
