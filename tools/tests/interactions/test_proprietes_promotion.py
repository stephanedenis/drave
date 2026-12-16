#!/usr/bin/env python3
"""test_proprietes_promotion.py — I08/A40 : propriétés déterministes de la promotion.

Tests de propriétés avec une graine fixe (20261216) : corpus reproductibles de phrases
françaises mêlant vocabulaire simple, accents et mots inconnus partagés ou uniques ;
détection des candidats ; promotion par le fait avec extension conservatrice, fidélité du
ré-encodage, version SHA et traçabilité git ; contrôles négatifs ; promotion dans le
noyau ; déterminisme et rejeu sur un nouveau `Socle`.

Contrat testé : `tools/interactions/promotion.py` et `tools/interactions/socle.py`.
"""
from __future__ import annotations

import pathlib
import random
import re
import sys
import unittest

RACINE = pathlib.Path(__file__).resolve().parents[3]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import promotion as P  # noqa: E402
from tools.interactions.socle import Socle, version_dictionnaire  # noqa: E402

SEED = 20261216
N_CORPUS = 20
FAIT_VALIDE = {
    "porte": True,
    "controle_negatif": {"temoin": "seed_20261216", "attendu": "refus"},
    "dispositif": "test_proprietes_promotion",
}

PHRASES_SIMPLES = (
    "Le chat dort sur le toit",
    "Le chien dort sur le toit",
    "La souris dort sur le toit",
    "Le chat mange sur le toit",
    "Le chien mange sur le toit",
    "La souris mange sur le toit",
    "Le chat est sur le toit",
    "Le chien est sur le toit",
    "La souris est sur le toit",
    "La maison est sur le toit",
    "Le chat dort avec le chien",
    "Le chien dort avec le chat",
    "Le chat mange avec le chien",
    "Le chien mange avec le chat",
    "La souris est avec le chat",
    "Le chat est sur le toit de la maison",
    "Le chien est sur le toit de la maison",
    "La souris est sur le toit de la maison",
    "Le chat dort sur le toit de la maison",
    "Le chien mange sur le toit de la maison",
)
INCONNUS_CANDIDATS = (
    "zorglub", "mélopée", "chéchia", "brouhaha", "quetzal", "yéti", "sphynx",
    "xylophone", "tsunami", "mammouth", "tornade", "boussole", "galaxie",
    "comète", "citrouille", "libellule", "abricot", "floconneux", "brindille",
    "pétarade", "crépuscule", "funambule", "marmotte", "colibri", "zinzolin",
    "pamplemousse", "clafoutis", "chamallow", "câlinerie", "émeraude",
    "tourbillon", "mascarade", "sarabande", "tarentelle", "mandoline",
    "girouette", "passerelle", "cerisier", "hirondelle", "vrombisse",
    "scintille", "flaberge", "pétrichor", "tralalère", "blorfide",
)


def _tokens_simples(texte: str) -> set[str]:
    return set(re.findall(r"\w+|[^\w\s]", texte))


def _vocabulaire_tokens() -> set[str]:
    mots: set[str] = set()
    for phrase in PHRASES_SIMPLES:
        mots |= _tokens_simples(phrase)
    return mots


def _inconnus_disponibles(connus: set[str]) -> list[str]:
    """Mots candidats absents du dictionnaire et du vocabulaire contrôlé."""
    interdits = connus | _vocabulaire_tokens()
    dispo = [mot for mot in INCONNUS_CANDIDATS if mot not in interdits]
    i = 0
    while len(dispo) < 12:
        mot = f"zorglub{i}é"
        if mot not in interdits and mot not in dispo:
            dispo.append(mot)
        i += 1
    return dispo


def _vocabulaire_connu(connus: set[str]) -> dict[str, object]:
    """Ne garde du vocabulaire français que les phrases déjà connues du dictionnaire.

    Seuls les mots inconnus tirés pour chaque corpus produisent donc des patchs ;
    le vocabulaire courant reste connu et le corpus garde des accents via au moins
    un mot inconnu partagé accentué.
    """
    def tous_connus(texte: str) -> bool:
        return all(t in connus for t in _tokens_simples(texte))

    vocab = {
        "phrases": [p for p in PHRASES_SIMPLES if tous_connus(p)],
        "ponctuation": "." if "." in connus else "",
    }
    if len(vocab["phrases"]) < 15:  # type: ignore[arg-type]
        raise AssertionError(
            f"vocabulaire connu insuffisant ; seed={SEED} ; vocab={vocab!r}"
        )
    return vocab


def _phrase(rng: random.Random, vocab: dict[str, object], inconnus: list[str]) -> str:
    morceaux = [rng.choice(vocab["phrases"])]  # type: ignore[arg-type]
    morceaux.extend(inconnus)
    return " ".join(morceaux) + str(vocab["ponctuation"])


def _corpus_aleatoire(rng: random.Random, inconnus_dispo: list[str],
                      vocab: dict[str, object]
                      ) -> tuple[list[str], list[str], list[str]]:
    """Fabrique un corpus unique de 8 à 15 phrases.

    Trois mots inconnus partagés (dont un accentué) apparaissent chacun dans au moins
    deux phrases ; deux mots inconnus uniques apparaissent chacun dans une seule phrase.
    """
    n_phrases = rng.randint(8, 15)
    accents = [m for m in inconnus_dispo if any(ord(c) > 127 for c in m)]
    if not accents:
        raise AssertionError(
            f"aucun mot inconnu accentué ; seed={SEED} ; inconnus={inconnus_dispo!r}"
        )
    premier = rng.choice(accents)
    reste = [m for m in inconnus_dispo if m != premier]
    autres_partages = rng.sample(reste, 2)
    partages = [premier, *autres_partages]
    rng.shuffle(partages)
    restants = [m for m in inconnus_dispo if m not in set(partages)]
    uniques = rng.sample(restants, 2)
    affectation: list[set[str]] = [set() for _ in range(n_phrases)]
    for mot in partages:
        for indice in rng.sample(range(n_phrases), 2):
            affectation[indice].add(mot)
    for mot in uniques:
        affectation[rng.randrange(n_phrases)].add(mot)
    for _ in range(rng.randint(0, 4)):
        mot = rng.choice(partages)
        affectation[rng.randrange(n_phrases)].add(mot)
    textes: list[str] = []
    vus: set[str] = set()
    for indice in range(n_phrases):
        mots = sorted(affectation[indice])
        phrase = ""
        for _ in range(1000):
            phrase = _phrase(rng, vocab, mots)
            if phrase not in vus:
                break
        else:
            raise AssertionError(
                f"phrase unique introuvable ; seed={SEED} ; corpus={indice} ; "
                f"inconnus={mots!r} ; derniere={phrase!r}"
            )
        vus.add(phrase)
        textes.append(phrase)
    return textes, partages, uniques


def _construire_corpus() -> list[dict]:
    sonde = Socle()
    connus = (set(sonde.dictionnaire["noyau"]["structures"])
              | set(sonde.dictionnaire["nipada"]["contenus"]))
    vocab = _vocabulaire_connu(connus)
    inconnus_dispo = _inconnus_disponibles(connus)
    if len(inconnus_dispo) < 5:
        raise AssertionError(
            f"pas assez de mots inconnus disponibles ; seed={SEED} ; "
            f"n={len(inconnus_dispo)} ; mot={inconnus_dispo!r}"
        )
    rng = random.Random(SEED)
    corpus: list[dict] = []
    for index in range(N_CORPUS):
        textes, partages, uniques = _corpus_aleatoire(rng, inconnus_dispo, vocab)
        socle = Socle()
        for texte in textes:
            enr = socle.enregistrer(texte, langue="fr")
            if not enr["ok"]:
                raise AssertionError(
                    f"enregistrement impossible ; seed={SEED} ; corpus={index} ; "
                    f"texte={texte!r} ; refus={enr.get('refus')!r}"
                )
        corpus.append({
            "index": index,
            "textes": textes,
            "socle": socle,
            "partages": partages,
            "uniques": uniques,
        })
    return corpus


def _attendus(socle: Socle) -> dict[str, dict]:
    """Calcule indépendamment les candidats à partir des patchs des objets."""
    par_ecart: dict[str, dict] = {}
    for obj in socle.objets():
        oid = obj["id"]
        for patch in obj["corps"]["patchs"]:
            ecart = patch.get("ecart")
            if not isinstance(ecart, str):
                continue
            e = par_ecart.setdefault(ecart, {"contenus": set(), "patchs": 0})
            e["contenus"].add(oid)
            e["patchs"] += 1
    return {
        ecart: {
            "n_contenus": len(e["contenus"]),
            "n_patchs": e["patchs"],
            "contenus": sorted(e["contenus"]),
            "eligible": len(e["contenus"]) >= 2,
        }
        for ecart, e in par_ecart.items()
    }


def _contexte(index: int, textes: list[str], ecart: str | None = None, **extra) -> str:
    morceaux = [f"seed={SEED}", f"corpus={index}", f"textes={textes!r}"]
    if ecart is not None:
        morceaux.append(f"ecart={ecart!r}")
    for cle, valeur in extra.items():
        morceaux.append(f"{cle}={valeur!r}")
    return " ; ".join(morceaux)


class TestProprietesPromotion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.corpus = _construire_corpus()
        cls.fait = FAIT_VALIDE

    def test_corpus_et_detection(self):
        """20 corpus de 8–15 phrases : détection déterministe et attendus cohérents."""
        self.assertEqual(len(self.corpus), N_CORPUS, f"seed={SEED} ; n_corpus")
        for entree in self.corpus:
            index, textes, socle = entree["index"], entree["textes"], entree["socle"]
            ctx = _contexte(index, textes)
            self.assertGreaterEqual(len(textes), 8, ctx)
            self.assertLessEqual(len(textes), 15, ctx)
            self.assertEqual(len(textes), len(set(textes)), ctx + " ; textes non uniques")
            self.assertTrue(any(any(ord(c) > 127 for c in t) for t in textes),
                            ctx + " ; accents attendus")
            det1 = P.detecter_candidats(socle)
            det2 = P.detecter_candidats(socle)
            self.assertEqual(det1, det2, ctx + " ; détection non déterministe")
            self.assertTrue(det1["ok"], ctx + f" ; detection={det1!r}")
            self.assertEqual(det1["seuil_contenus"], 2, ctx)
            attendus = _attendus(socle)
            candidats = {c["ecart"]: c for c in det1["candidats"]}
            self.assertEqual(set(candidats), set(attendus), ctx)
            for ecart, attendu in attendus.items():
                c = candidats[ecart]
                ectx = _contexte(index, textes, ecart)
                self.assertEqual(c["n_contenus"], attendu["n_contenus"], ectx)
                self.assertEqual(c["n_patchs"], attendu["n_patchs"], ectx)
                self.assertEqual(c["contenus"], attendu["contenus"], ectx)
                self.assertEqual(c["eligible"], attendu["eligible"], ectx)
                self.assertEqual(c["statut"], "candidat", ectx)
                self.assertEqual(c["eligible"], c["n_contenus"] >= 2, ectx)
            eligibles_attendus = [
                ecart for ecart in sorted(
                    attendus,
                    key=lambda e: (-attendus[e]["n_contenus"], e),
                )
                if attendus[ecart]["eligible"]
            ]
            self.assertEqual(det1["eligibles"], eligibles_attendus, ctx)
            for mot in entree["uniques"]:
                ectx = _contexte(index, textes, mot)
                self.assertIn(mot, candidats, ectx)
                self.assertEqual(candidats[mot]["n_contenus"], 1, ectx)
                self.assertFalse(candidats[mot]["eligible"], ectx)
            for mot in entree["partages"]:
                ectx = _contexte(index, textes, mot)
                self.assertIn(mot, candidats, ectx)
                self.assertGreaterEqual(candidats[mot]["n_contenus"], 2, ectx)
                self.assertTrue(candidats[mot]["eligible"], ectx)
            self.assertTrue(any(not c["eligible"] for c in det1["candidats"]),
                            ctx + " ; au moins un token unique non éligible attendu")
            total_detecte = sum(c["n_patchs"] for c in det1["candidats"])
            total_objets = sum(len(obj["corps"]["patchs"]) for obj in socle.objets())
            self.assertEqual(total_detecte, total_objets, ctx)

    def test_promotions_eligibles(self):
        """Chaque candidat éligible est promu de façon conservatrice et fidèle (>=10)."""
        promotions = 0
        for entree in self.corpus:
            index, textes, socle = entree["index"], entree["textes"], entree["socle"]
            det = P.detecter_candidats(socle)
            self.assertTrue(det["ok"], _contexte(index, textes, detection=det))
            for ecart in det["eligibles"]:
                promotions += 1
                ctx = _contexte(index, textes, ecart)
                ref = f"seed-{SEED}/corpus-{index:02d}/{ecart}"
                r = P.promouvoir(socle, ecart, self.fait, reference_git=ref)
                self.assertTrue(r["ok"], ctx + f" ; promotion={r!r}")
                d_avant = socle.dictionnaire
                d_apres = r["dictionnaire"]
                for bloc, cle in (("noyau", "structures"), ("nipada", "contenus")):
                    ancienne = d_avant[bloc][cle]
                    nouvelle = d_apres[bloc][cle]
                    self.assertEqual(nouvelle[:len(ancienne)], ancienne,
                                     ctx + f" ; {bloc}.{cle} n'est pas un préfixe")
                self.assertIn(ecart, d_apres["nipada"]["contenus"], ctx)
                self.assertEqual(d_apres["noyau"]["structures"],
                                 d_avant["noyau"]["structures"], ctx)
                self.assertNotEqual(r["dictionnaire_avant"]["version"],
                                    r["dictionnaire_apres"]["version"], ctx)
                self.assertEqual(r["dictionnaire_avant"]["version"],
                                 version_dictionnaire(d_avant), ctx)
                self.assertEqual(r["dictionnaire_apres"]["version"],
                                 version_dictionnaire(d_apres), ctx)
                self.assertEqual(r["reference_git"], ref, ctx)
                v = P.verifier_version(d_apres, r["dictionnaire_apres"]["version"],
                                       reference_git=ref)
                self.assertTrue(v["ok"], ctx + f" ; verifier_version={v!r}")
                self.assertEqual(v["reference_git"], ref, ctx)
                objets_avant = socle.objets()
                par_id = {obj["id"]: obj for obj in objets_avant}
                textes_par_id = {}
                for obj in objets_avant:
                    d0 = socle.decoder(obj)
                    self.assertTrue(d0["ok"], ctx + f" ; decoder avant={d0!r}")
                    textes_par_id[obj["id"]] = d0["texte"]
                reenc = r["reencodage"]
                self.assertEqual(len(reenc), len(objets_avant), ctx)
                socle_apres = Socle(d_apres)
                for x in reenc:
                    xctx = ctx + f" ; id_avant={x['id_avant']!r}"
                    self.assertIn(x["id_avant"], par_id, xctx)
                    self.assertTrue(x["fidele"], xctx)
                    self.assertLessEqual(x["taille_apres"], x["taille_avant"], xctx)
                    self.assertLessEqual(x["patchs_apres"], x["patchs_avant"], xctx)
                    obj_avant = par_id[x["id_avant"]]
                    self.assertEqual(P._taille(obj_avant["corps"]), x["taille_avant"], xctx)
                    self.assertEqual(len(obj_avant["corps"]["patchs"]),
                                     x["patchs_avant"], xctx)
                    avait = ecart in {p["ecart"] for p in obj_avant["corps"]["patchs"]}
                    if avait:
                        self.assertLess(x["patchs_apres"], x["patchs_avant"], xctx)
                    texte = textes_par_id[x["id_avant"]]
                    enr = socle_apres.enregistrer(
                        texte, langue=obj_avant["annotation"].get("langue"))
                    self.assertTrue(enr["ok"], xctx + f" ; enregistrer={enr!r}")
                    obj_apres = enr["objet"]
                    self.assertEqual(obj_apres["id"], x["id_apres"], xctx)
                    self.assertEqual(P._taille(obj_apres["corps"]), x["taille_apres"], xctx)
                    self.assertEqual(len(obj_apres["corps"]["patchs"]),
                                     x["patchs_apres"], xctx)
                    d2 = socle_apres.decoder(obj_apres)
                    self.assertTrue(d2["ok"], xctx + f" ; decoder apres={d2!r}")
                    self.assertEqual(d2["texte"], texte, xctx)
                    self.assertNotIn(ecart,
                                     {p["ecart"] for p in obj_apres["corps"]["patchs"]},
                                     xctx)
                for obj_apres in socle_apres.objets():
                    self.assertNotIn(ecart,
                                     {p["ecart"] for p in obj_apres["corps"]["patchs"]},
                                     ctx + f" ; id_apres={obj_apres['id']!r}")
                somme_resorbes = sum(x["patchs_avant"] - x["patchs_apres"] for x in reenc)
                self.assertEqual(r["patchs_resorbes"], somme_resorbes, ctx)
                self.assertEqual(r["patchs_avant"],
                                 sum(x["patchs_avant"] for x in reenc), ctx)
                self.assertEqual(r["patchs_apres"],
                                 sum(x["patchs_apres"] for x in reenc), ctx)
                self.assertEqual(r["patchs_resorbes"],
                                 r["patchs_avant"] - r["patchs_apres"], ctx)
        self.assertGreaterEqual(promotions, 10, f"seed={SEED} ; promotions={promotions}")

    def test_controles_negatifs(self):
        """Refus nommés : fait, candidat unique, cible, version, déjà présent."""
        for entree in self.corpus:
            index, textes, socle = entree["index"], entree["textes"], entree["socle"]
            det = P.detecter_candidats(socle)
            self.assertTrue(det["ok"], _contexte(index, textes, detection=det))
            self.assertTrue(det["eligibles"],
                            _contexte(index, textes) + " ; aucun candidat éligible")
            ecart = det["eligibles"][0]
            ctx = _contexte(index, textes, ecart)
            non_eligible = next(
                (c["ecart"] for c in det["candidats"] if not c["eligible"]), None)
            self.assertIsNotNone(non_eligible,
                                 _contexte(index, textes)
                                 + " ; aucun candidat unique non éligible")
            r = P.promouvoir(socle, non_eligible, self.fait)
            self.assertFalse(r["ok"], ctx + f" ; non_eligible={non_eligible!r} ; r={r!r}")
            self.assertEqual((r.get("refus") or {}).get("code"), "CANDIDAT_UNIQUE",
                             ctx + f" ; non_eligible={non_eligible!r} ; r={r!r}")
            for fait_appel, code in (
                (None, "FAIT_ABSENT"),
                ({}, "FAIT_INSUFFISANT"),
                ({"porte": True}, "FAIT_INSUFFISANT"),
                ({"porte": False, "controle_negatif": "temoin"}, "FAIT_INSUFFISANT"),
                ({"porte": True, "controle_negatif": None}, "FAIT_INSUFFISANT"),
            ):
                r = P.promouvoir(socle, ecart, fait_appel)
                self.assertFalse(r["ok"], ctx + f" ; fait={fait_appel!r} ; r={r!r}")
                self.assertEqual((r.get("refus") or {}).get("code"), code,
                                 ctx + f" ; fait={fait_appel!r} ; r={r!r}")
            r = P.promouvoir(socle, ecart, self.fait, cible="inconnue")
            self.assertFalse(r["ok"], ctx + f" ; cible invalide ; r={r!r}")
            self.assertEqual((r.get("refus") or {}).get("code"), "CIBLE_INVALIDE",
                             ctx + f" ; cible invalide ; r={r!r}")
            for version, code in (
                (None, "VERSION_ABSENTE"),
                ("", "VERSION_ABSENTE"),
                ("0" * 64, "VERSION_INVALIDE"),
            ):
                r = P.verifier_version(socle.dictionnaire, version)
                self.assertFalse(r["ok"], ctx + f" ; version={version!r} ; r={r!r}")
                self.assertEqual((r.get("refus") or {}).get("code"), code,
                                 ctx + f" ; version={version!r} ; r={r!r}")
            ref = f"seed-{SEED}/corpus-{index:02d}/deja-present/{ecart}"
            r_ok = P.promouvoir(socle, ecart, self.fait, reference_git=ref)
            self.assertTrue(r_ok["ok"], ctx + f" ; promotion valide={r_ok!r}")
            socle_apres = Socle(r_ok["dictionnaire"])
            for texte in textes:
                enr = socle_apres.enregistrer(texte, langue="fr")
                self.assertTrue(enr["ok"], ctx + f" ; rejeu={enr!r}")
            r_deja = P.promouvoir(socle_apres, ecart, self.fait)
            self.assertFalse(r_deja["ok"], ctx + f" ; deja={r_deja!r}")
            self.assertEqual((r_deja.get("refus") or {}).get("code"), "DEJA_PRESENT",
                             ctx + f" ; deja={r_deja!r}")

    def test_promotion_noyau(self):
        """Cible noyau : ajout dans noyau.structures, préfixes conservés."""
        for entree in self.corpus:
            index, textes, socle = entree["index"], entree["textes"], entree["socle"]
            det = P.detecter_candidats(socle)
            self.assertTrue(det["ok"], _contexte(index, textes, detection=det))
            self.assertTrue(det["eligibles"],
                            _contexte(index, textes) + " ; aucun candidat éligible")
            ecart = det["eligibles"][0]
            ctx = _contexte(index, textes, ecart, cible="noyau")
            ref = f"seed-{SEED}/corpus-{index:02d}/noyau/{ecart}"
            r = P.promouvoir(socle, ecart, self.fait, cible="noyau", reference_git=ref)
            self.assertTrue(r["ok"], ctx + f" ; promotion={r!r}")
            d_avant = socle.dictionnaire
            d_apres = r["dictionnaire"]
            self.assertEqual(d_apres["noyau"]["structures"],
                             list(d_avant["noyau"]["structures"]) + [ecart], ctx)
            self.assertIn(ecart, d_apres["noyau"]["structures"], ctx)
            self.assertNotIn(ecart, d_avant["noyau"]["structures"], ctx)
            self.assertNotIn(ecart, d_avant["nipada"]["contenus"], ctx)
            self.assertEqual(d_apres["nipada"]["contenus"],
                             d_avant["nipada"]["contenus"], ctx)
            for bloc, cle in (("noyau", "structures"), ("nipada", "contenus")):
                ancienne = d_avant[bloc][cle]
                nouvelle = d_apres[bloc][cle]
                self.assertEqual(nouvelle[:len(ancienne)], ancienne,
                                 ctx + f" ; {bloc}.{cle} n'est pas un préfixe")
            self.assertNotEqual(r["dictionnaire_avant"]["version"],
                                r["dictionnaire_apres"]["version"], ctx)
            self.assertEqual(r["reference_git"], ref, ctx)
            socle_apres = Socle(d_apres)
            for obj in socle.objets():
                d0 = socle.decoder(obj)
                self.assertTrue(d0["ok"], ctx + f" ; decoder avant={d0!r}")
                enr = socle_apres.enregistrer(
                    d0["texte"], langue=obj["annotation"].get("langue"))
                self.assertTrue(enr["ok"], ctx + f" ; enregistrer={enr!r}")
                d2 = socle_apres.decoder(enr["objet"])
                self.assertTrue(d2["ok"], ctx + f" ; decoder apres={d2!r}")
                self.assertEqual(d2["texte"], d0["texte"], ctx)
                self.assertNotIn(ecart,
                                 {p["ecart"] for p in enr["objet"]["corps"]["patchs"]},
                                 ctx + f" ; id_apres={enr['objet']['id']!r}")
            for x in r["reencodage"]:
                xctx = ctx + f" ; id_avant={x['id_avant']!r}"
                self.assertTrue(x["fidele"], xctx)
                self.assertLessEqual(x["taille_apres"], x["taille_avant"], xctx)
                self.assertLessEqual(x["patchs_apres"], x["patchs_avant"], xctx)
            self.assertEqual(
                r["patchs_resorbes"],
                sum(x["patchs_avant"] - x["patchs_apres"] for x in r["reencodage"]),
                ctx,
            )

    def test_determinisme_et_rejeu(self):
        """Deux exécutions identiques, puis rejeu fidèle sur le nouveau Socle."""
        for entree in self.corpus:
            index, textes, socle = entree["index"], entree["textes"], entree["socle"]
            det = P.detecter_candidats(socle)
            self.assertTrue(det["ok"], _contexte(index, textes, detection=det))
            self.assertTrue(det["eligibles"],
                            _contexte(index, textes) + " ; aucun candidat éligible")
            ecart = det["eligibles"][0]
            ctx = _contexte(index, textes, ecart)
            ref = f"seed-{SEED}/corpus-{index:02d}/determinisme/{ecart}"
            r1 = P.promouvoir(socle, ecart, self.fait, reference_git=ref)
            r2 = P.promouvoir(socle, ecart, self.fait, reference_git=ref)
            self.assertTrue(r1["ok"], ctx + f" ; r1={r1!r}")
            self.assertTrue(r2["ok"], ctx + f" ; r2={r2!r}")
            self.assertEqual(r1, r2, ctx + " ; deux promotions non identiques")
            socle_bis = Socle()
            for texte in textes:
                enr = socle_bis.enregistrer(texte, langue="fr")
                self.assertTrue(enr["ok"], ctx + f" ; enregistrer bis={enr!r}")
            det_bis = P.detecter_candidats(socle_bis)
            self.assertEqual(det_bis, det, ctx + " ; détection du corpus rejoué différente")
            r3 = P.promouvoir(socle_bis, ecart, self.fait, reference_git=ref)
            self.assertTrue(r3["ok"], ctx + f" ; r3={r3!r}")
            for cle in ("dictionnaire", "dictionnaire_avant", "dictionnaire_apres",
                        "candidat", "reencodage", "patchs_avant", "patchs_apres",
                        "patchs_resorbes", "reference_git", "trace"):
                self.assertEqual(r1[cle], r3[cle],
                                 ctx + f" ; champ {cle!r} diffère après rejeu")
            original_par_texte = {}
            for obj in socle.objets():
                d0 = socle.decoder(obj)
                self.assertTrue(d0["ok"], ctx + f" ; decoder original={d0!r}")
                original_par_texte[d0["texte"]] = obj
            socle_apres = Socle(r1["dictionnaire"])
            for texte in textes:
                enr = socle_apres.enregistrer(texte, langue="fr")
                self.assertTrue(enr["ok"], ctx + f" ; enregistrer apres={enr!r}")
                obj_apres = enr["objet"]
                d2 = socle_apres.decoder(obj_apres)
                self.assertTrue(d2["ok"], ctx + f" ; decoder apres={d2!r}")
                self.assertEqual(d2["texte"], texte, ctx)
                self.assertIn(texte, original_par_texte, ctx)
                obj_avant = original_par_texte[texte]
                self.assertLessEqual(
                    len(obj_apres["corps"]["patchs"]),
                    len(obj_avant["corps"]["patchs"]),
                    ctx,
                )
                self.assertLessEqual(
                    P._taille(obj_apres["corps"]),
                    P._taille(obj_avant["corps"]),
                    ctx,
                )
                self.assertNotIn(ecart,
                                 {p["ecart"] for p in obj_apres["corps"]["patchs"]},
                                 ctx)
            self.assertEqual(len(socle_apres.objets()), len(textes), ctx)


if __name__ == "__main__":
    unittest.main(verbosity=2)
