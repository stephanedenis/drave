#!/usr/bin/env python3
"""test_chaines_promotion.py — A94 : chaînes de promotions successives et versionnement.

Corpus déterministe de 14 textes : trois tokens inconnus partagés (5 contenus chacun)
et un token unique (1 contenu). La chaîne de référence applique trois promotions valides
en alternant les cibles `nipada` / `noyau`, puis contrôle le versionnement SHA-256, la
chaîne d'extensions conservatrices, la résorption exacte des patchs, la fidélité de toutes
les versions D0..D3, le déterminisme, l'effet de l'ordre et les contrôles négatifs.
"""
from __future__ import annotations

import copy
import pathlib
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import promotion as P  # noqa: E402
from tools.interactions.socle import Socle, version_dictionnaire  # noqa: E402

TEXTES = (
    "Le zorgon dort.",
    "Le zorgon mange.",
    "La plimbluk dort.",
    "La plimbluk mange.",
    "Le vrakthar dort.",
    "Le vrakthar mange.",
    "Le zorgon et la plimbluk.",
    "La plimbluk et le vrakthar.",
    "Le vrakthar et le zorgon, sur le toit.",
    "Le chat et le zorgon dans la maison.",
    "Le chien et la plimbluk sur le toit.",
    "Le chat et le vrakthar dans la maison.",
    "Le soliphon dort.",
    "Le chien dort dans la maison.",
)

TOKENS_PARTAGES = ("zorgon", "plimbluk", "vrakthar")
TOKEN_UNIQUE = "soliphon"
TEXTE_UNIQUE = "Le soliphon dort."

CHAINE_REF = (("zorgon", "nipada"), ("plimbluk", "noyau"), ("vrakthar", "nipada"))
CHAINE_AUTRE_ORDRE = (("vrakthar", "nipada"), ("plimbluk", "noyau"), ("zorgon", "nipada"))

BLOCS = (("noyau", "structures"), ("nipada", "contenus"))
CIBLES = {"noyau": ("noyau", "structures"), "nipada": ("nipada", "contenus")}


def fait_pour(token: str) -> dict:
    """Fait mesuré déterministe (porte + contrôle négatif + dispositif)."""
    return {
        "porte": True,
        "controle_negatif": "temoin",
        "dispositif": f"test-chaines-promotion-{token}",
    }


def _jouer(specs: tuple[tuple[str, str], ...]) -> dict:
    """Enregistre le corpus sous D0 puis applique la chaîne de promotions depuis D0."""
    socle0 = Socle()
    for texte in TEXTES:
        r = socle0.enregistrer(texte, langue="fr")
        if not r["ok"]:
            raise AssertionError(
                f"enregistrement initial impossible | corpus={TEXTES!r} | "
                f"texte={texte!r} | obtenu={r.get('refus')!r}"
            )
    d0 = copy.deepcopy(socle0.dictionnaire)
    chaine = {
        "specs": tuple(specs),
        "dicts": [d0],
        "socles": [socle0],
        "versions": [version_dictionnaire(d0)],
        "etapes": [],
        "faits": [],
    }
    for k, (token, cible) in enumerate(specs):
        fait = fait_pour(token)
        r = P.promouvoir(
            chaine["socles"][-1], token, fait, cible=cible,
            reference_git=f"ref-{k}-{token}",
        )
        chaine["etapes"].append(r)
        chaine["faits"].append(copy.deepcopy(fait))
        if not r["ok"]:
            break
        d = copy.deepcopy(r["dictionnaire"])
        socle = Socle(d)
        for texte in TEXTES:
            rr = socle.enregistrer(texte, langue="fr")
            if not rr["ok"]:
                raise AssertionError(
                    f"ré-enregistrement impossible | corpus={TEXTES!r} | étape={k} | "
                    f"token={token!r} | texte={texte!r} | obtenu={rr.get('refus')!r}"
                )
        chaine["dicts"].append(d)
        chaine["socles"].append(socle)
        chaine["versions"].append(version_dictionnaire(d))
    return chaine


class TestChainesPromotion(unittest.TestCase):
    def _verifier_objet_unique(self, socle: Socle, contexte: str, objets=None) -> None:
        """Le token unique n'est porté que par un objet, avec un patch unique, à chaque version."""
        objets = socle.objets() if objets is None else objets
        porteurs = []
        for obj in objets:
            d = socle.decoder(obj)
            self.assertTrue(
                d["ok"],
                msg=f"{contexte} | attendu=décodage ok | objet={obj['id']} | "
                    f"obtenu={d.get('refus')!r}",
            )
            ecarts = [p["ecart"] for p in obj["corps"]["patchs"]]
            if TOKEN_UNIQUE in ecarts:
                porteurs.append((obj, d, ecarts))
        self.assertEqual(
            len(porteurs), 1,
            msg=f"{contexte} | attendu=1 porteur de {TOKEN_UNIQUE!r} | "
                f"obtenu={len(porteurs)} | corpus={TEXTES!r}",
        )
        _obj, decode, ecarts = porteurs[0]
        self.assertEqual(
            decode["texte"], TEXTE_UNIQUE,
            msg=f"{contexte} | attendu={TEXTE_UNIQUE!r} | obtenu={decode['texte']!r}",
        )
        self.assertEqual(
            ecarts, [TOKEN_UNIQUE],
            msg=f"{contexte} | attendu=patch unique {TOKEN_UNIQUE!r} | obtenu={ecarts!r}",
        )

    def _verifier_chaine(self, chaine: dict, etiquette: str) -> None:
        specs = chaine["specs"]
        self.assertTrue(
            12 <= len(TEXTES) <= 15,
            msg=f"{etiquette} | attendu=12 à 15 textes | obtenu={len(TEXTES)}",
        )
        self.assertEqual(
            len(set(TEXTES)), len(TEXTES),
            msg=f"{etiquette} | attendu=textes distincts | corpus={TEXTES!r}",
        )
        self.assertEqual(
            len(chaine["etapes"]), len(specs),
            msg=f"{etiquette} | attendu={len(specs)} promotions | "
                f"obtenu={len(chaine['etapes'])} | corpus={TEXTES!r}",
        )
        for k, ((token, cible), r) in enumerate(zip(specs, chaine["etapes"])):
            self.assertTrue(
                r["ok"],
                msg=f"{etiquette} | corpus={TEXTES!r} | étape={k} | "
                    f"token={token!r} | cible={cible!r} | attendu=ok | "
                    f"obtenu={r.get('refus')!r}",
            )

        # D0 : socle-v1, candidates attendus, fidélité initiale
        d0, s0, v0 = chaine["dicts"][0], chaine["socles"][0], chaine["versions"][0]
        self.assertEqual(d0["nom"], "socle-v1", msg=f"{etiquette} | attendu=socle-v1")
        self.assertEqual(v0, version_dictionnaire(d0), msg=f"{etiquette} | D0 version")
        self.assertEqual(s0.version, v0, msg=f"{etiquette} | D0 socle.version")
        self.assertEqual(version_dictionnaire(s0.dictionnaire), v0, msg=f"{etiquette} | D0")
        det = P.detecter_candidats(s0)
        self.assertTrue(det["ok"], msg=f"{etiquette} | détection D0 : {det.get('refus')!r}")
        par_ecart = {c["ecart"]: c for c in det["candidats"]}
        self.assertEqual(
            set(par_ecart), set(TOKENS_PARTAGES) | {TOKEN_UNIQUE},
            msg=f"{etiquette} | attendu=candidats partagés+unique | "
                f"obtenu={sorted(par_ecart)} | corpus={TEXTES!r}",
        )
        for token in TOKENS_PARTAGES:
            self.assertGreaterEqual(
                par_ecart[token]["n_contenus"], 2,
                msg=f"{etiquette} | token={token!r} | attendu>=2 contenus | "
                    f"obtenu={par_ecart[token]['n_contenus']}",
            )
            self.assertTrue(
                par_ecart[token]["eligible"],
                msg=f"{etiquette} | token={token!r} | attendu=éligible | "
                    f"obtenu={par_ecart[token]}",
            )
        self.assertEqual(
            par_ecart[TOKEN_UNIQUE]["n_contenus"], 1,
            msg=f"{etiquette} | attendu=1 contenu pour le token unique | "
                f"obtenu={par_ecart[TOKEN_UNIQUE]['n_contenus']}",
        )
        self.assertFalse(
            par_ecart[TOKEN_UNIQUE]["eligible"],
            msg=f"{etiquette} | token unique | attendu=non éligible | "
                f"obtenu={par_ecart[TOKEN_UNIQUE]}",
        )
        self.assertEqual(
            set(det["eligibles"]), set(TOKENS_PARTAGES),
            msg=f"{etiquette} | attendu=éligibles partagés | "
                f"obtenu={det['eligibles']!r} | corpus={TEXTES!r}",
        )
        self._verifier_objet_unique(s0, f"{etiquette} | D0")

        # Chaîne des versions D0→D1→D2→D3
        dicts, socles, versions = chaine["dicts"], chaine["socles"], chaine["versions"]
        self.assertEqual(
            len(dicts), len(specs) + 1,
            msg=f"{etiquette} | attendu={len(specs) + 1} dictionnaires | obtenu={len(dicts)}",
        )
        self.assertEqual(
            len(versions), len(specs) + 1,
            msg=f"{etiquette} | attendu={len(specs) + 1} versions | obtenu={len(versions)}",
        )
        self.assertEqual(
            len(set(versions)), len(versions),
            msg=f"{etiquette} | attendu=versions uniques | obtenu={versions!r}",
        )

        for k, (token, cible) in enumerate(specs):
            r = chaine["etapes"][k]
            contexte = (
                f"{etiquette} | corpus={TEXTES!r} | étape={k} | "
                f"token={token!r} | cible={cible!r}"
            )
            self.assertIn(cible, CIBLES, msg=f"{contexte} | cible inconnue")
            self.assertLess(k + 1, len(dicts), msg=f"{contexte} | dictionnaire manquant")
            d_avant, d_apres = dicts[k], dicts[k + 1]
            v_avant, v_apres = versions[k], versions[k + 1]
            socle_apres = socles[k + 1]

            # Version SHA-256 distincte de la précédente et unique sur la chaîne
            self.assertEqual(
                r["dictionnaire_avant"]["version"], v_avant,
                msg=f"{contexte} | attendu={v_avant!r} | "
                    f"obtenu={r['dictionnaire_avant']['version']!r}",
            )
            self.assertEqual(
                r["dictionnaire_apres"]["version"], v_apres,
                msg=f"{contexte} | attendu={v_apres!r} | "
                    f"obtenu={r['dictionnaire_apres']['version']!r}",
            )
            self.assertEqual(
                v_apres, version_dictionnaire(d_apres),
                msg=f"{contexte} | attendu={version_dictionnaire(d_apres)!r} | obtenu={v_apres!r}",
            )
            self.assertRegex(
                v_apres, r"^[0-9a-f]{64}$",
                msg=f"{contexte} | attendu=SHA-256 hexadécimal | obtenu={v_apres!r}",
            )
            self.assertTrue(
                P.verifier_version(d_apres, v_apres)["ok"],
                msg=f"{contexte} | attendu=verifier_version ok",
            )
            self.assertNotEqual(
                v_apres, v_avant,
                msg=f"{contexte} | attendu=version ≠ précédente | obtenu={v_apres!r}",
            )
            self.assertNotIn(
                v_apres, versions[:k + 1],
                msg=f"{contexte} | attendu=version unique sur la chaîne | obtenu={v_apres!r}",
            )
            self.assertEqual(
                len(set(versions[:k + 2])), k + 2,
                msg=f"{contexte} | attendu=versions distinctes | obtenu={versions[:k + 2]!r}",
            )

            # Chaîne d'extensions conservatrices : toutes les listes anciennes sont préfixes
            for j in range(k + 1):
                for bloc, cle in BLOCS:
                    ancienne = dicts[j][bloc][cle]
                    nouvelle = d_apres[bloc][cle]
                    self.assertEqual(
                        nouvelle[:len(ancienne)], ancienne,
                        msg=f"{contexte} | préfixe D{j}→D{k + 1} {bloc}.{cle} | "
                            f"attendu={ancienne!r} | obtenu={nouvelle!r}",
                    )

            # Extension par suffixe : seule la cible croît, d'un seul token
            cible_bloc = CIBLES[cible]
            for bloc, cle in BLOCS:
                if (bloc, cle) == cible_bloc:
                    attendu = d_avant[bloc][cle] + [token]
                else:
                    attendu = d_avant[bloc][cle]
                self.assertEqual(
                    d_apres[bloc][cle], attendu,
                    msg=f"{contexte} | extension {bloc}.{cle} | "
                        f"attendu={attendu!r} | obtenu={d_apres[bloc][cle]!r}",
                )

            # Ré-encodage fidèle, aucun objet ne grossit, aucun patch n'augmente
            objets_avant = socles[k].objets()
            objets_apres = socle_apres.objets()
            reencodage = r["reencodage"]
            self.assertEqual(
                len(reencodage), len(objets_avant),
                msg=f"{contexte} | attendu={len(objets_avant)} ré-encodages | "
                    f"obtenu={len(reencodage)}",
            )
            self.assertEqual(
                len(objets_avant), len(TEXTES),
                msg=f"{contexte} | attendu={len(TEXTES)} objets avant | obtenu={len(objets_avant)}",
            )
            self.assertEqual(
                len(objets_apres), len(TEXTES),
                msg=f"{contexte} | attendu={len(TEXTES)} objets après | obtenu={len(objets_apres)}",
            )
            self.assertEqual(
                {x["id_apres"] for x in reencodage}, {o["id"] for o in objets_apres},
                msg=f"{contexte} | attendu=ids ré-encodés = objets de la nouvelle version | "
                    f"obtenu={sorted(x['id_apres'] for x in reencodage)!r} vs "
                    f"{sorted(o['id'] for o in objets_apres)!r}",
            )
            par_avant = {o["id"]: o for o in objets_avant}
            par_apres = {o["id"]: o for o in objets_apres}
            for x in reencodage:
                self.assertIn(
                    x["id_avant"], par_avant,
                    msg=f"{contexte} | id_avant inconnu {x['id_avant']!r}",
                )
                old = par_avant[x["id_avant"]]
                self.assertIn(
                    x["id_apres"], par_apres,
                    msg=f"{contexte} | id_apres absent {x['id_apres']!r}",
                )
                self.assertTrue(
                    x["fidele"],
                    msg=f"{contexte} | objet={x['id_avant']} | attendu=fidèle | "
                        f"obtenu={x['fidele']!r}",
                )
                self.assertLessEqual(
                    x["patchs_apres"], x["patchs_avant"],
                    msg=f"{contexte} | objet={x['id_avant']} | attendu=patchs_apres≤avant | "
                        f"obtenu={x['patchs_avant']}→{x['patchs_apres']}",
                )
                self.assertLessEqual(
                    x["taille_apres"], x["taille_avant"],
                    msg=f"{contexte} | objet={x['id_avant']} | attendu=taille_apres≤avant | "
                        f"obtenu={x['taille_avant']}→{x['taille_apres']}",
                )
                self.assertEqual(
                    x["patchs_avant"], len(old["corps"]["patchs"]),
                    msg=f"{contexte} | objet={x['id_avant']} | patchs_avant | "
                        f"attendu={len(old['corps']['patchs'])} | obtenu={x['patchs_avant']}",
                )
                self.assertEqual(
                    len(par_apres[x["id_apres"]]["corps"]["patchs"]), x["patchs_apres"],
                    msg=f"{contexte} | objet={x['id_apres']} | patchs_apres | "
                        f"attendu={x['patchs_apres']} | "
                        f"obtenu={len(par_apres[x['id_apres']]['corps']['patchs'])}",
                )
                n_token = sum(
                    1 for p in old["corps"]["patchs"] if p["ecart"] == token
                )
                self.assertEqual(
                    x["patchs_avant"] - x["patchs_apres"], n_token,
                    msg=f"{contexte} | objet={x['id_avant']} | résorption du patch {token!r} | "
                        f"attendu={n_token} | "
                        f"obtenu={x['patchs_avant'] - x['patchs_apres']}",
                )

            # patchs_resorbes exact
            attendu_resorbes = sum(
                sum(1 for p in o["corps"]["patchs"] if p["ecart"] == token)
                for o in objets_avant
            )
            self.assertEqual(
                attendu_resorbes, 5,
                msg=f"{contexte} | attendu=5 occurrences de {token!r} dans le corpus | "
                    f"obtenu={attendu_resorbes}",
            )
            total_avant = sum(len(o["corps"]["patchs"]) for o in objets_avant)
            total_apres = sum(len(o["corps"]["patchs"]) for o in objets_apres)
            self.assertEqual(
                r["patchs_avant"], total_avant,
                msg=f"{contexte} | attendu=patchs_avant={total_avant} | "
                    f"obtenu={r['patchs_avant']}",
            )
            self.assertEqual(
                r["patchs_apres"], total_apres,
                msg=f"{contexte} | attendu=patchs_apres={total_apres} | "
                    f"obtenu={r['patchs_apres']}",
            )
            self.assertEqual(
                r["patchs_resorbes"], attendu_resorbes,
                msg=f"{contexte} | attendu=patchs_resorbes={attendu_resorbes} | "
                    f"obtenu={r['patchs_resorbes']}",
            )
            self.assertEqual(
                r["patchs_avant"] - r["patchs_apres"], attendu_resorbes,
                msg=f"{contexte} | attendu=diff patchs={attendu_resorbes} | "
                    f"obtenu={r['patchs_avant'] - r['patchs_apres']}",
            )

            # Le token promu disparaît des patchs de tous les objets de la nouvelle version
            for obj in objets_apres:
                ecarts = sorted({p["ecart"] for p in obj["corps"]["patchs"]})
                self.assertNotIn(
                    token, ecarts,
                    msg=f"{contexte} | objet={obj['id']} | attendu=aucun patch {token!r} | "
                        f"obtenu={ecarts!r}",
                )

            # L'objet du token unique conserve son patch
            self._verifier_objet_unique(socle_apres, f"{contexte} | D{k + 1}")

            # CANDIDAT_UNIQUE pour le token unique, sans altération du dictionnaire
            dico_snapshot = copy.deepcopy(socle_apres.dictionnaire)
            v_snapshot = socle_apres.version
            r_unique = P.promouvoir(socle_apres, TOKEN_UNIQUE, fait_pour(TOKEN_UNIQUE))
            self.assertFalse(
                r_unique["ok"],
                msg=f"{contexte} | token unique | attendu=refus | obtenu={r_unique!r}",
            )
            self.assertEqual(
                r_unique.get("refus", {}).get("code"), "CANDIDAT_UNIQUE",
                msg=f"{contexte} | token unique | attendu=CANDIDAT_UNIQUE | "
                    f"obtenu={r_unique.get('refus')!r}",
            )
            self.assertEqual(
                socle_apres.dictionnaire, dico_snapshot,
                msg=f"{contexte} | token unique | dictionnaire altéré par le refus",
            )
            self.assertEqual(
                socle_apres.version, v_snapshot,
                msg=f"{contexte} | token unique | version altérée par le refus",
            )
            self.assertEqual(
                version_dictionnaire(socle_apres.dictionnaire), v_snapshot,
                msg=f"{contexte} | token unique | version recalculée différente",
            )

            # DEJA_PRESENT pour tout token déjà promu, sans altération du dictionnaire
            for deja, _cible_deja in specs[:k + 1]:
                dico_avant_refus = copy.deepcopy(socle_apres.dictionnaire)
                r_deja = P.promouvoir(socle_apres, deja, fait_pour(deja))
                self.assertFalse(
                    r_deja["ok"],
                    msg=f"{contexte} | token déjà promu {deja!r} | attendu=refus | "
                        f"obtenu={r_deja!r}",
                )
                self.assertEqual(
                    r_deja.get("refus", {}).get("code"), "DEJA_PRESENT",
                    msg=f"{contexte} | token déjà promu {deja!r} | attendu=DEJA_PRESENT | "
                        f"obtenu={r_deja.get('refus')!r}",
                )
                self.assertEqual(
                    socle_apres.dictionnaire, dico_avant_refus,
                    msg=f"{contexte} | token déjà promu {deja!r} | dictionnaire altéré",
                )
                self.assertEqual(
                    version_dictionnaire(socle_apres.dictionnaire), v_snapshot,
                    msg=f"{contexte} | token déjà promu {deja!r} | version altérée",
                )

        # Toutes les versions D0..D3 décodent fidèlement les objets de leur dictionnaire
        for i, (dico, socle, version) in enumerate(zip(dicts, socles, versions)):
            recharge = Socle(dico)
            self.assertEqual(
                recharge.version, version,
                msg=f"{etiquette} | D{i} | attendu=version {version!r} | "
                    f"obtenu={recharge.version!r}",
            )
            objets = socle.objets()
            self.assertEqual(
                len(objets), len(TEXTES),
                msg=f"{etiquette} | D{i} | attendu={len(TEXTES)} objets | obtenu={len(objets)}",
            )
            textes_decodes = []
            for obj in objets:
                d = recharge.decoder(obj)
                self.assertTrue(
                    d["ok"],
                    msg=f"{etiquette} | D{i} | corpus={TEXTES!r} | objet={obj['id']} | "
                        f"attendu=décodage fidèle | obtenu={d.get('refus')!r}",
                )
                textes_decodes.append(d["texte"])
            self.assertEqual(
                sorted(textes_decodes), sorted(TEXTES),
                msg=f"{etiquette} | D{i} | corpus={TEXTES!r} | "
                    f"attendu=textes décodés exacts | obtenu={sorted(textes_decodes)!r}",
            )
            self._verifier_objet_unique(recharge, f"{etiquette} | D{i} rechargé", objets)

        # Les objets ré-encodés sous D3 se décodent exactement
        recharge_d3 = Socle(dicts[-1])
        textes_d3 = []
        for obj in socles[-1].objets():
            d = recharge_d3.decoder(obj)
            self.assertTrue(
                d["ok"],
                msg=f"{etiquette} | D3 | corpus={TEXTES!r} | objet={obj['id']} | "
                    f"attendu=décodage exact | obtenu={d.get('refus')!r}",
            )
            textes_d3.append(d["texte"])
        self.assertEqual(
            sorted(textes_d3), sorted(TEXTES),
            msg=f"{etiquette} | D3 | attendu=textes exacts | obtenu={sorted(textes_d3)!r}",
        )
        self.assertEqual(
            dicts[-1], chaine["etapes"][-1]["dictionnaire"],
            msg=f"{etiquette} | D3 | dictionnaire final incohérent",
        )

    def test_chaine_reference(self):
        chaine = _jouer(CHAINE_REF)
        self._verifier_chaine(chaine, "reference")
        self.assertEqual(len(chaine["etapes"]), 3)
        self.assertEqual(len(chaine["dicts"]), 4)
        self.assertEqual(len(chaine["versions"]), 4)
        self.assertEqual(len(set(chaine["versions"])), 4)

    def test_determinisme_et_autre_ordre(self):
        chaine1 = _jouer(CHAINE_REF)
        chaine2 = _jouer(CHAINE_REF)
        self._verifier_chaine(chaine1, "reference-1")
        self._verifier_chaine(chaine2, "reference-2")

        # Deux chaînes identiques (corpus + ordre + faits) : mêmes versions et dictionnaire
        self.assertEqual(
            chaine1["versions"], chaine2["versions"],
            msg=f"attend=versions identiques | obtenu1={chaine1['versions']!r} | "
                f"obtenu2={chaine2['versions']!r}",
        )
        self.assertEqual(
            chaine1["dicts"], chaine2["dicts"],
            msg="attend=dictionnaires identiques pour deux chaînes identiques",
        )
        self.assertEqual(
            chaine1["dicts"][-1], chaine2["dicts"][-1],
            msg=f"attend=dictionnaire final identique | "
                f"obtenu1={chaine1['dicts'][-1]!r} | obtenu2={chaine2['dicts'][-1]!r}",
        )
        self.assertEqual(
            chaine1["faits"], chaine2["faits"],
            msg="attend=faits identiques",
        )

        # Rejeu depuis D0 dans un autre ordre : la version finale diffère
        autre = _jouer(CHAINE_AUTRE_ORDRE)
        self._verifier_chaine(autre, "autre-ordre")
        self.assertEqual(
            len(autre["etapes"]), 3,
            msg=f"autre-ordre | attendu=3 promotions | obtenu={len(autre['etapes'])}",
        )
        self.assertNotEqual(
            chaine1["versions"][-1], autre["versions"][-1],
            msg=f"attendu=version finale différente selon l'ordre | "
                f"obtenu(référence)={chaine1['versions'][-1]!r} | "
                f"obtenu(autre)={autre['versions'][-1]!r}",
        )
        self.assertNotEqual(
            chaine1["dicts"][-1], autre["dicts"][-1],
            msg=f"attendu=dictionnaire final différent selon l'ordre | "
                f"obtenu(référence)={chaine1['dicts'][-1]!r} | "
                f"obtenu(autre)={autre['dicts'][-1]!r}",
        )

    def test_controle_negatif_sans_fait_ni_alteration(self):
        base = Socle()
        for texte in TEXTES:
            r = base.enregistrer(texte, langue="fr")
            self.assertTrue(
                r["ok"],
                msg=f"contrôle négatif | enregistrement {texte!r} | obtenu={r.get('refus')!r}",
            )
        d_avant = copy.deepcopy(base.dictionnaire)
        v_avant = base.version
        n_objets_avant = len(base.objets())
        cas = (
            (None, "FAIT_ABSENT"),
            ({}, "FAIT_INSUFFISANT"),
            ({"porte": True}, "FAIT_INSUFFISANT"),
            ({"porte": False, "controle_negatif": "temoin"}, "FAIT_INSUFFISANT"),
            ({"porte": True, "controle_negatif": ""}, "FAIT_INSUFFISANT"),
            ({"porte": True, "controle_negatif": None}, "FAIT_INSUFFISANT"),
        )
        for fait, code in cas:
            r = P.promouvoir(base, "zorgon", fait, cible="nipada")
            self.assertFalse(
                r["ok"],
                msg=f"contrôle négatif | fait={fait!r} | attendu=refus | obtenu={r!r}",
            )
            self.assertEqual(
                r.get("refus", {}).get("code"), code,
                msg=f"contrôle négatif | fait={fait!r} | attendu={code} | "
                    f"obtenu={r.get('refus')!r}",
            )
            self.assertEqual(
                base.dictionnaire, d_avant,
                msg=f"contrôle négatif | fait={fait!r} | dictionnaire altéré",
            )
            self.assertEqual(
                base.version, v_avant,
                msg=f"contrôle négatif | fait={fait!r} | version altérée",
            )
            self.assertEqual(
                version_dictionnaire(base.dictionnaire), v_avant,
                msg=f"contrôle négatif | fait={fait!r} | version recalculée altérée",
            )
            self.assertEqual(
                len(base.objets()), n_objets_avant,
                msg=f"contrôle négatif | fait={fait!r} | objets altérés",
            )

        # Token déjà promu : refus DEJA_PRESENT sans altération de D3
        chaine = _jouer(CHAINE_REF)
        self._verifier_chaine(chaine, "controle-negatif")
        socle3 = chaine["socles"][-1]
        d3_avant = copy.deepcopy(socle3.dictionnaire)
        v3_avant = socle3.version
        n3_avant = len(socle3.objets())
        r_deja = P.promouvoir(socle3, "zorgon", fait_pour("vrakthar"), cible="noyau")
        self.assertFalse(
            r_deja["ok"],
            msg=f"contrôle négatif | token déjà promu | attendu=refus | obtenu={r_deja!r}",
        )
        self.assertEqual(
            r_deja.get("refus", {}).get("code"), "DEJA_PRESENT",
            msg=f"contrôle négatif | token déjà promu | attendu=DEJA_PRESENT | "
                f"obtenu={r_deja.get('refus')!r}",
        )
        self.assertEqual(
            socle3.dictionnaire, d3_avant,
            msg="contrôle négatif | token déjà promu | dictionnaire altéré",
        )
        self.assertEqual(
            socle3.version, v3_avant,
            msg="contrôle négatif | token déjà promu | version altérée",
        )
        self.assertEqual(
            version_dictionnaire(socle3.dictionnaire), v3_avant,
            msg="contrôle négatif | token déjà promu | version recalculée altérée",
        )
        self.assertEqual(
            len(socle3.objets()), n3_avant,
            msg="contrôle négatif | token déjà promu | objets altérés",
        )

        # Fait invalide sur le même socle (token unique non encore promu) : sans altération
        r_invalide = P.promouvoir(socle3, TOKEN_UNIQUE, None)
        self.assertFalse(
            r_invalide["ok"],
            msg=f"contrôle négatif | fait absent sur D3 | attendu=refus | obtenu={r_invalide!r}",
        )
        self.assertEqual(
            r_invalide.get("refus", {}).get("code"), "FAIT_ABSENT",
            msg=f"contrôle négatif | fait absent sur D3 | attendu=FAIT_ABSENT | "
                f"obtenu={r_invalide.get('refus')!r}",
        )
        self.assertEqual(
            socle3.dictionnaire, d3_avant,
            msg="contrôle négatif | fait absent sur D3 | dictionnaire altéré",
        )
        self.assertEqual(
            socle3.version, v3_avant,
            msg="contrôle négatif | fait absent sur D3 | version altérée",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
