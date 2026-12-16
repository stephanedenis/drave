#!/usr/bin/env python3
"""test_fuzz_socle_diff_lire.py — A294 : fuzz déterministe des entrées malformées du socle.

Sur un `Socle()` mémoire contenant 2 objets valides (textes courts), génère ~150 appels
malformés/aléatoires et reproductibles (`random.Random(20261216)`) aux opérations `lire`,
`diff`, `decoder`, `versionner` et `candidats`. `candidats()` n'accepte aucun argument :
on fuzz donc ses listes de sortie (`candidats`, `ecarts`) et on vérifie qu'aucune entrée
malformée ne les altère. Contrôles : aucune exception non rattrapée pour une entrée
JSON-sérialisable, enveloppe à `ok` booléen et refus nommé si faux, déterminisme (rejeu),
socle non altéré, contrôle négatif de 10 entrées invalides nommées, contrôle positif
`lire`/`decoder`/`diff` sur les objets valides.
"""
from __future__ import annotations

import copy
import json
import pathlib
import random
import re
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions.socle import Socle  # noqa: E402

GRAINE = 20261216
INT_GEANT = 10 ** 30
SURROGATE = "\ud800"
CODE_REFUS_RE = re.compile(r"^[A-Z][A-Z0-9_]*$")


def _ascii(texte: str, limite: int = 180) -> str:
    brut = texte.encode("ascii", "backslashreplace").decode("ascii")
    return brut if len(brut) <= limite else brut[:limite] + "…"


def _resume(valeur) -> str:
    return _ascii(repr(valeur))


def _canon(valeur) -> str:
    return json.dumps(valeur, ensure_ascii=True, sort_keys=True, separators=(",", ":"))


def _sans(objet: dict, cle: str) -> dict:
    out = copy.deepcopy(objet)
    out.pop(cle, None)
    return out


def _mute(objet: dict, **champs) -> dict:
    out = copy.deepcopy(objet)
    out.update(champs)
    return out


def _objets_malformes(o1: dict, o2: dict) -> list[dict]:
    """Objets malformés (clés manquantes, fausses valeurs, types faux), hors surrogate."""
    res: list[dict] = []
    for cle in ("schema", "version", "id", "sha256", "corps", "annotation",
                "provenance", "dictionnaire"):
        res.append(_sans(o1, cle))
    res.extend([
        _mute(o1, schema="autre"),
        _mute(o1, version=2),
        _mute(o1, version={}),
        _mute(o1, version=[]),
        _mute(o1, id="sha256:" + "0" * 64),
        _mute(o1, sha256="0" * 64),
        _mute(o1, corps={}),
        _mute(o1, corps=[]),
        _mute(o1, annotation=None),
        _mute(o1, provenance="x"),
        _mute(o1, dictionnaire={}),
        _mute(o1, extra=1),
    ])
    o = copy.deepcopy(o1)
    o["corps"]["unites"] = {}
    res.append(o)
    o = copy.deepcopy(o1)
    o["corps"]["patchs"] = {}
    res.append(o)
    o = copy.deepcopy(o1)
    o["corps"]["codec"] = "autre"
    res.append(o)
    return res


def _dictionnaires_malformes(dico: dict) -> list:
    """Dictionnaires malformés (clés/types/versions/listes), hors `patchs` surrogate."""
    res: list = []
    for cle in ("schema", "version", "nom", "noyau", "nipada", "patchs"):
        res.append(_sans(dico, cle))
    res.append(_mute(dico, extra=1))
    res.append(_mute(dico, schema="autre"))
    res.append(_mute(dico, schema=2))
    res.append(_mute(dico, version=2))
    res.append(_mute(dico, version="1"))
    res.append(_mute(dico, version={}))
    res.append(_mute(dico, version=[]))
    res.append(_mute(dico, version=True))
    res.append(_mute(dico, nom=""))
    res.append(_mute(dico, nom=None))
    res.append(_mute(dico, nom=SURROGATE))
    res.append(_mute(dico, nom=INT_GEANT))
    res.append(_mute(dico, noyau=None))
    res.append(_mute(dico, noyau={}))
    res.append(_mute(dico, noyau=[]))
    res.append(_mute(dico, noyau={"structures": [], "extra": 1}))
    for valeurs in (None, {}, "x", INT_GEANT, [1], [INT_GEANT], [True],
                    [None], [{}], [[]], [SURROGATE], [""]):
        res.append(_mute(dico, noyau={"structures": valeurs}))
    jeton = (dico["noyau"]["structures"][0]
             if dico["noyau"]["structures"] else "chat")
    res.append(_mute(dico, noyau={"structures": [jeton, jeton]}))
    d = copy.deepcopy(dico)
    d["nipada"]["contenus"] = list(d["nipada"]["contenus"]) + [jeton]
    res.append(d)
    res.append(_mute(dico, nipada=None))
    res.append(_mute(dico, nipada={"contenus": None}))
    res.append(_mute(dico, nipada={"contenus": [1]}))
    res.append(_mute(dico, nipada={"contenus": {}}))
    res.append(_mute(dico, patchs=None))
    res.append(_mute(dico, patchs="x"))
    res.append(_mute(dico, patchs=2))
    res.append(_mute(dico, patchs={}))
    res.append(_mute(dico, patchs=[1]))
    res.append(_mute(dico, patchs=[INT_GEANT]))
    res.append(_mute(dico, patchs=[{}]))
    res.append(_mute(dico, patchs=[[]]))
    return res


def _construire_appels(socle: Socle, o1: dict, o2: dict, dico: dict) -> list:
    """Construit exactement 150 appels déterministes à partir de la graine."""
    rng = random.Random(GRAINE)
    appels: list[tuple[str, tuple]] = []

    # -- lire : 30 appels (20 cas fixes + 10 tirés au sort) -----------------
    valeurs_lire = [
        None, {"id": o1["id"]}, [o1["id"]], INT_GEANT, -INT_GEANT,
        "inconnu", "x" * 2000, o1["id"], o2["id"], {}, [], True, False,
        0, 3.5, "", SURROGATE, "sha256:" + "0" * 64, 10 ** 100, [None],
    ]
    pool_lire = list(valeurs_lire) + [o1["id"], o2["id"], "inconnu", INT_GEANT, "y" * 500]
    for _ in range(10):
        valeurs_lire.append(rng.choice(pool_lire))
    for valeur in valeurs_lire[:30]:
        appels.append(("lire", (valeur,)))

    # -- diff : 40 appels (cas fixes + tirages) -----------------------------
    objets_faux = _objets_malformes(o1, o2)
    obj_surrogate = copy.deepcopy(o2)
    obj_surrogate["corps"]["patchs"][0]["ecart"] = SURROGATE
    base_diff = [
        (None, o1), (o1, None), ({}, o1), (o1, []), ([], {}),
        (INT_GEANT, -INT_GEANT), ("inconnu", o1["id"]),
        (o1["id"], "x" * 2000), (o1, o2), (o1, o1),
        (o1["id"], o2["id"]), (o1, "inconnu"),
        (o1["id"], INT_GEANT), (True, None),
        (obj_surrogate, o1),
    ]
    for obj in objets_faux:
        if len(base_diff) < 35:
            base_diff.append((obj, o1))
    pool_diff = [None, {}, [], INT_GEANT, -INT_GEANT, True, 0, 3.5, "",
                 "inconnu", "x" * 500, SURROGATE, o1, o2, o1["id"], o2["id"]] + objets_faux
    while len(base_diff) < 40:
        base_diff.append((rng.choice(pool_diff), rng.choice(pool_diff)))
    for a, b in base_diff[:40]:
        appels.append(("diff", (a, b)))

    # -- decoder : 40 appels ------------------------------------------------
    dicos_faux = _dictionnaires_malformes(dico)
    dico_patch_surrogate = _mute(dico, patchs=[SURROGATE])
    # 20 dictionnaires malformés (version int/dict/liste, listes, etc.)
    for j, d in enumerate(dicos_faux[:20]):
        sujet = o1 if j % 2 == 0 else o1["id"]
        appels.append(("decoder", (sujet, d)))
    # deux appels qui exposent les surrogates non contrôlés
    appels.append(("decoder", (o1, dico_patch_surrogate)))
    appels.append(("decoder", (obj_surrogate,)))
    # 18 sujets malformés (None/dict vide/liste/int géant, objets faux)
    sujets_base = [
        None, {}, [], INT_GEANT, -INT_GEANT, True, 0, "inconnu",
        "x" * 2000, SURROGATE, o1, o2, o1["id"], o2["id"], 3.5, "",
    ] + objets_faux[:2]
    dico_valide = copy.deepcopy(dico)
    for sujet in sujets_base[:18]:
        dictionnaire = rng.choice([None, None, dico_valide])
        appels.append(("decoder", (sujet, dictionnaire)))

    # -- versionner : 25 appels --------------------------------------------
    dico_jeton_surrogate = _mute(dico, noyau={"structures": [SURROGATE]})
    jeton = (dico["noyau"]["structures"][0]
             if dico["noyau"]["structures"] else "chat")
    cas_versionner = [
        None,
        copy.deepcopy(dico),
        {},
        [],
        INT_GEANT,
        True,
        0,
        "",
        SURROGATE,
        _sans(dico, "noyau"),
        _mute(dico, extra=1),
        _mute(dico, schema="autre"),
        _mute(dico, version=2),
        _mute(dico, version={}),
        _mute(dico, version=[]),
        _mute(dico, nom=""),
        _mute(dico, nom=SURROGATE),
        _mute(dico, nom=INT_GEANT),
        _mute(dico, noyau={"structures": [1]}),
        dico_jeton_surrogate,
        _mute(dico, noyau={"structures": [""]}),
        _mute(dico, noyau={"structures": []}),
        _mute(dico, noyau={"structures": [jeton, jeton]}),
        _mute(dico, patchs={"x": 1}),
        dico_patch_surrogate,
    ]
    for d in cas_versionner:
        appels.append(("versionner", (d,)))

    assert len(appels) == 135, len(appels)
    # -- candidats : 15 appels intercalés (tous les 9 appels) --------------
    finaux: list[tuple[str, tuple]] = []
    for i, appel in enumerate(appels):
        finaux.append(appel)
        if (i + 1) % 9 == 0:
            finaux.append(("candidats", ()))
    assert len(finaux) == 150, len(finaux)
    return finaux


def _erreurs_enveloppe(index: int, methode: str, args: tuple, res) -> list[str]:
    erreurs: list[str] = []
    if not isinstance(res, dict):
        return [f"appel {index} {methode} entrée={_resume(args)} : résultat non dict "
                f"({type(res).__name__})"]
    if type(res.get("ok")) is not bool:
        erreurs.append(f"appel {index} {methode} entrée={_resume(args)} : "
                       f"ok non booléen ({res.get('ok')!r})")
    if res.get("ok") is False:
        refus = res.get("refus")
        if not isinstance(refus, dict):
            erreurs.append(f"appel {index} {methode} : refus non dict ({_resume(refus)})")
        else:
            code = refus.get("code")
            if not isinstance(code, str) or not CODE_REFUS_RE.match(code):
                erreurs.append(f"appel {index} {methode} : refus sans code nommé "
                               f"({_resume(code)})")
            message = refus.get("message")
            if not isinstance(message, str) or not message:
                erreurs.append(f"appel {index} {methode} : refus sans message "
                               f"({_resume(message)})")
    elif res.get("ok") is True:
        if res.get("refus") is not None:
            erreurs.append(f"appel {index} {methode} : ok=true avec refus non nul")
        if methode == "candidats":
            cands = res.get("candidats")
            if not isinstance(cands, list):
                erreurs.append(f"appel {index} candidats : candidats non liste ({_resume(cands)})")
            else:
                if res.get("n") != len(cands):
                    erreurs.append(f"appel {index} candidats : n={res.get('n')!r} "
                                   f"incohérent avec {len(cands)}")
                for c in cands:
                    if not isinstance(c, dict):
                        erreurs.append(f"appel {index} candidats : élément non dict ({_resume(c)})")
                        continue
                    if not isinstance(c.get("id"), str):
                        erreurs.append(f"appel {index} candidats : id non textuel ({_resume(c.get('id'))})")
                    if not isinstance(c.get("patchs"), int) or isinstance(c.get("patchs"), bool):
                        erreurs.append(f"appel {index} candidats : patchs non entier ({_resume(c.get('patchs'))})")
                    ecarts = c.get("ecarts")
                    if (not isinstance(ecarts, list)
                            or any(not isinstance(e, str) for e in ecarts)):
                        erreurs.append(f"appel {index} candidats : ecarts malformés ({_resume(ecarts)})")
    return erreurs


class TestFuzzSocleDiffLire(unittest.TestCase):
    def setUp(self):
        self.socle = Socle()
        self.textes = ("Le chat dort.", "Le dragon dort.")
        self.objets: list[dict] = []
        for texte in self.textes:
            r = self.socle.enregistrer(texte, langue="fr")
            self.assertTrue(r["ok"], r)
            self.objets.append(r["objet"])

    def test_fuzz_150_appels_malformes(self):
        o1, o2 = self.objets
        dico = copy.deepcopy(self.socle.dictionnaire)
        appels = _construire_appels(self.socle, o1, o2, dico)
        self.assertEqual(len(appels), 150)

        avant_objets = copy.deepcopy(self.socle.objets())
        avant_candidats = copy.deepcopy(self.socle.candidats())
        avant_dico = copy.deepcopy(self.socle.dictionnaire)
        avant_version = self.socle.version

        erreurs: list[str] = []
        signatures: list[tuple] = []
        for index, (methode, args) in enumerate(appels):
            try:
                _canon(args)
            except (TypeError, ValueError, OverflowError) as exc:
                erreurs.append(f"appel {index} {methode} : entrée non JSON-sérialisable : "
                               f"{type(exc).__name__}: {_ascii(str(exc))}")
                signatures.append(("non_json", index))
                continue
            try:
                res = getattr(self.socle, methode)(*args)
            except Exception as exc:  # noqa: BLE001 — c'est précisément ce qu'on fuzz
                erreurs.append(
                    f"appel {index} {methode} entrée={_resume(args)} : exception non "
                    f"rattrapée {type(exc).__name__}: {_ascii(str(exc))}")
                signatures.append(("exc", type(exc).__name__, _ascii(str(exc), 400)))
                continue
            erreurs.extend(_erreurs_enveloppe(index, methode, args, res))
            try:
                signatures.append(("ok", _canon(res)))
            except (TypeError, ValueError, OverflowError) as exc:
                erreurs.append(f"appel {index} {methode} : résultat non JSON-sérialisable : "
                               f"{type(exc).__name__}: {_ascii(str(exc))}")
                signatures.append(("bad_res", index))

        # Déterminisme : rejeu des 150 appels sur le même socle.
        for index, (methode, args) in enumerate(appels):
            args_rejoue = copy.deepcopy(args)
            try:
                res2 = getattr(self.socle, methode)(*args_rejoue)
            except Exception as exc:  # noqa: BLE001
                sig2 = ("exc", type(exc).__name__, _ascii(str(exc), 400))
                if signatures[index] != sig2:
                    erreurs.append(f"appel {index} {methode} : rejeu non déterministe "
                                   f"(exception {sig2[1]})")
                continue
            try:
                sig2 = ("ok", _canon(res2))
            except (TypeError, ValueError, OverflowError) as exc:
                erreurs.append(f"appel {index} {methode} : rejeu au résultat non sérialisable : "
                               f"{type(exc).__name__}")
                continue
            if signatures[index] != sig2:
                erreurs.append(f"appel {index} {methode} entrée={_resume(args)} : "
                               f"résultat non déterministe au rejeu")

        # Le socle ne doit pas être altéré par le fuzz.
        if self.socle.objets() != avant_objets:
            erreurs.append("socle altéré : objets() diffère après le fuzz")
        if self.socle.candidats() != avant_candidats:
            erreurs.append("socle altéré : candidats() diffère après le fuzz")
        if self.socle.dictionnaire != avant_dico:
            erreurs.append("socle altéré : dictionnaire modifié après le fuzz")
        if self.socle.version != avant_version:
            erreurs.append("socle altéré : version du dictionnaire modifiée après le fuzz")

        if erreurs:
            details = "\n".join(erreurs[:40])
            if len(erreurs) > 40:
                details += f"\n… et {len(erreurs) - 40} autres erreurs"
            self.fail(f"{len(erreurs)} erreur(s) sur {len(appels)} appels :\n{details}")

    def test_controle_negatif_dix_entrees_invalides(self):
        o1 = self.objets[0]
        dico_surrogate = _mute(
            self.socle.dictionnaire, noyau={"structures": [SURROGATE]})
        cas = [
            ("lire_id_none", lambda: self.socle.lire(None), "OBJET_INCONNU"),
            ("lire_id_dict", lambda: self.socle.lire({"id": o1["id"]}), "OBJET_INCONNU"),
            ("lire_id_liste", lambda: self.socle.lire([o1["id"]]), "OBJET_INCONNU"),
            ("lire_id_int_geant", lambda: self.socle.lire(INT_GEANT), "OBJET_INCONNU"),
            ("lire_id_inconnu", lambda: self.socle.lire("inconnu"), "OBJET_INCONNU"),
            ("diff_objet_none", lambda: self.socle.diff(None, o1), "OBJET_INVALIDE"),
            ("diff_objet_cle_manquante",
             lambda: self.socle.diff(_sans(o1, "corps"), o1), "OBJET_INVALIDE"),
            ("decoder_objet_none", lambda: self.socle.decoder(None), "OBJET_INCONNU"),
            ("decoder_dico_vide", lambda: self.socle.decoder(o1, {}), "DICTIONNAIRE_INVALIDE"),
            ("versionner_token_surrogate",
             lambda: self.socle.versionner(dico_surrogate), "DICTIONNAIRE_INVALIDE"),
        ]
        self.assertEqual(len(cas), 10)
        self.assertEqual(len({nom for nom, _, _ in cas}), 10)
        for nom, appel, code_attendu in cas:
            with self.subTest(nom=nom):
                try:
                    res = appel()
                except Exception as exc:  # noqa: BLE001
                    self.fail(f"{nom} : exception non rattrapée "
                              f"{type(exc).__name__}: {_ascii(str(exc))}")
                self.assertIsInstance(res, dict, nom)
                self.assertIs(type(res.get("ok")), bool, nom)
                self.assertFalse(res["ok"], f"{nom} : entrée invalide acceptée")
                refus = res.get("refus")
                self.assertIsInstance(refus, dict, nom)
                self.assertEqual(refus.get("code"), code_attendu,
                                 f"{nom} : code de refus inattendu")
                self.assertIsInstance(refus.get("message"), str, nom)

    def test_controle_positif_lire_decoder_diff(self):
        o1, o2 = self.objets
        for texte, obj in zip(self.textes, self.objets):
            with self.subTest(texte=texte):
                lu = self.socle.lire(obj["id"])
                self.assertIs(lu.get("ok"), True, lu)
                self.assertIsNone(lu.get("refus"))
                self.assertEqual(lu["objet"], obj)
                self.assertEqual(lu["patchs"], len(obj["corps"]["patchs"]))
                self.assertIs(lu["candidat"], bool(obj["corps"]["patchs"]))

                dec = self.socle.decoder(obj)
                self.assertIs(dec.get("ok"), True, dec)
                self.assertEqual(dec["texte"], texte)
                self.assertEqual(dec["objet"], obj)

                dec_id = self.socle.decoder(obj["id"])
                self.assertIs(dec_id.get("ok"), True, dec_id)
                self.assertEqual(dec_id["texte"], texte)

        identique = self.socle.diff(o1, o1)
        self.assertIs(identique.get("ok"), True, identique)
        self.assertIs(identique["identiques"], True)
        self.assertIs(identique["corps_identiques"], True)
        self.assertEqual(identique["diff"], [])

        different = self.socle.diff(o1, o2)
        self.assertIs(different.get("ok"), True, different)
        self.assertIs(different["identiques"], False)
        self.assertIsInstance(different["diff"], list)
        self.assertEqual(different["diff"], self.socle.diff(o1["id"], o2["id"])["diff"])

        cands = self.socle.candidats()
        self.assertIs(cands.get("ok"), True, cands)
        self.assertIsInstance(cands["candidats"], list)
        self.assertEqual(cands["n"], len(cands["candidats"]))
        for c in cands["candidats"]:
            self.assertIsInstance(c["id"], str)
            self.assertIsInstance(c["ecarts"], list)


if __name__ == "__main__":
    unittest.main(verbosity=2)
