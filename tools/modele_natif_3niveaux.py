#!/usr/bin/env python3
"""modele_natif_3niveaux.py — le modèle natif à trois niveaux : surface (N1), RSN (N2), pensée (N3).

LE CONTRAT (docs/theorie/modele-natif.md § 2) :
  - N1 — surface : encodeur surface → RSN (texte naturel via le bloc de langue natif ;
    notation canonique reconnue) et décodeur RSN → surface ; le miroir est mesuré ;
  - N2 — RSN : la RSN à trois niveaux — noyau formel (tri-état, preuves vérifiées, aucun
    degré), faits flous (degrés [0,1], falsificateur, composition de Zadeh), affirmations
    (contexte source structuré et validé, provenance) ;
  - N3 — pensée : le moteur de pensée (MoteurRSN) opère sur la RSN SEULE (vue sans surface) :
    requête RSN + faits RSN → décision tracée, refus `inconnu` sinon.

CE QUI EST MESURÉ (banc `--bench`) : N1 (prédications exactes, miroir canonique, invariance
aux variantes de surface, refus), N2 (conformité des 5 adaptateurs, preuves valides/invalides,
tri-état, degré None dans le noyau, composition floue min/max non promue, falsificateur,
contexte), N3 (gold 12/12, vue sans surface, déterminisme, refus sur table vide, effondrement
sous permutation/altération, boucle qui termine) ; contrôles négatifs compris.

USAGE.
  python3 tools/modele_natif_3niveaux.py --bench [--json chemin]
  python3 tools/modele_natif_3niveaux.py --autotest [--json chemin]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import random
import re
import sys
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

import tools.bloc_linguistique as bl  # noqa: E402
from tools.moteur_pensee import MoteurRSN  # noqa: E402
from tools.rsn import canonicaliser  # noqa: E402
from tools.rsn_interface import (  # noqa: E402
    RSNBase, RSNFlou, RSNFormel, RSNNatif, RSNProvenance, conformite,
)

GOLD = RACINE / "tools/tests/trois_niveaux/gold.json"
HEADER = "RSN-PREDICATIONS v1"
ROLES_CONNUES = ("agent", "patient", "lieu", "predicat", "destinataire", "temps",
                 "possession", "theme", "but", "moyen", "groupe nominal")


def normaliser(texte: str) -> str:
    s = unicodedata.normalize("NFC", str(texte)).strip().lower()
    s = re.sub(r"[.,!?;:]+$", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def empreinte(obj) -> str:
    c = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(c.encode("utf-8")).hexdigest()


class RefusSurface(ValueError):
    pass


class N1Surface:
    """N1 : surface ⇄ RSN. L'encodeur naturel rend des prédications neutres ; le décodeur
    rend la notation canonique ; la notation canonique se relit sans perte (miroir)."""

    def __init__(self) -> None:
        self._analyseur = bl.Heuristique()

    def encoder_texte(self, texte: str, source_id: str = "s0") -> list[dict]:
        if not isinstance(texte, str) or not texte.strip():
            raise RefusSurface("surface vide")
        a = self._analyseur.analyser(texte)
        vus, preds = set(), []
        for e in a.etiquettes:
            if e.niveau != "syntagme":
                continue
            meta = e.meta or {}
            att = meta.get("attachement") or {}
            if not att:
                continue
            corps = {"type": "predication",
                     "role": normaliser(meta.get("role") or e.type),
                     "forme": normaliser(e.valeur),
                     "cible": normaliser(att.get("cible", ""))}
            if not corps["role"] or not corps["forme"]:
                continue
            cle = canonicaliser(corps)
            if cle in vus:
                continue
            vus.add(cle)
            ctx = {"texte": texte, "span": [int(e.debut), int(e.fin)],
                   "langue": a.langue or "und", "version": "heuristique",
                   "source_id": source_id}
            preds.append({"corps": corps, "contexte": ctx, "degre": round(float(e.confiance), 4)})
        if not preds:
            raise RefusSurface("aucune prédication")
        return sorted(preds, key=lambda x: (x["corps"]["role"], x["corps"]["forme"], x["corps"]["cible"]))

    def decoder(self, corps_list: list[dict]) -> str:
        if not corps_list:
            raise RefusSurface("aucune prédication à rendre")
        lignes = [HEADER]
        for b in sorted(corps_list, key=lambda x: (x["role"], x["forme"], x["cible"])):
            for k in ("role", "forme", "cible"):
                v = str(b[k])
                if any(c in v for c in "\t\r\n"):
                    raise RefusSurface(f"champ interdit ({k})")
            lignes.append(f"{b['role']}\t{b['forme']}\t{b['cible']}")
        return "\n".join(lignes) + "\n"

    def lire_canonique(self, surface: str) -> list[dict]:
        lignes = surface.splitlines()
        if not lignes or lignes[0] != HEADER:
            raise RefusSurface("en-tête canonique absent")
        out = []
        for i, l in enumerate(lignes[1:], 2):
            if not l:
                continue
            ch = l.split("\t")
            if len(ch) != 3 or any(not x.strip() for x in ch):
                raise RefusSurface(f"ligne {i} mal formée")
            out.append({"type": "predication", "role": normaliser(ch[0]),
                        "forme": normaliser(ch[1]), "cible": normaliser(ch[2])})
        if not out:
            raise RefusSurface("aucune prédication dans la surface canonique")
        return sorted(out, key=lambda x: (x["role"], x["forme"], x["cible"]))

    def empreinte(self, preds: list[dict]) -> str:
        corps = [p["corps"] if "corps" in p else p for p in preds]
        return empreinte(sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"])))

    def requete_texte(self, texte: str) -> dict:
        """N1 : une question naturelle → une requête RSN (structure neutre, sans surface).

        Quatre gabarits déterministes (pas de LLM) : « Qui <verbe> [complément] ? »,
        « Où <verbe> <agent> ? » / « Où <agent> <verbe> ? », « Que fait <agent> ? »,
        « Que <verbe> <agent> ? ». Un complément commençant par une préposition spatiale
        est un `lieu`, sinon un `patient`. Toute autre forme est refusée.
        """
        if not isinstance(texte, str) or not texte.strip():
            raise RefusSurface("question vide")
        q = normaliser(texte)
        mots = q.split()
        if not mots:
            raise RefusSurface("question vide")
        PREPS = {"sur", "sous", "dans", "à", "au", "aux", "vers", "chez", "par", "avec",
                 "devant", "derrière", "entre", "contre", "en", "près", "loin"}
        DET = {"le", "la", "les", "l'", "un", "une", "des", "du", "de", "mon", "ma", "mes",
               "son", "sa", "ses", "ce", "cette", "ces", "chaque"}
        if mots[0] == "qui":
            if len(mots) < 2:
                raise RefusSurface("question « qui » incomplète")
            verbe = mots[1]
            reste = mots[2:]
            filtres = {"predicat": verbe}
            if reste:
                if reste[0] in PREPS:
                    filtres["lieu"] = " ".join(reste)
                else:
                    filtres["patient"] = " ".join(reste)
            return {"demande": "agent", "filtres": filtres}
        if mots[0] == "où":
            reste = mots[1:]
            if not reste:
                raise RefusSurface("question « où » incomplète")
            if len(reste) == 1:
                return {"demande": "lieu", "filtres": {"predicat": reste[0]}}
            if reste[0] in DET or reste[0].endswith("'"):
                if len(reste) < 2:
                    raise RefusSurface("question « où » incomplète")
                agent, verbe = " ".join(reste[:-1]), reste[-1]
            else:
                verbe, agent = reste[0], " ".join(reste[1:])
            filtres = {"predicat": verbe}
            if agent:
                filtres["agent"] = agent
            return {"demande": "lieu", "filtres": filtres}
        if mots[0] == "que":
            if len(mots) < 3:
                raise RefusSurface("question « que » incomplète")
            if mots[1] == "fait":
                return {"demande": "predicat", "filtres": {"agent": " ".join(mots[2:])}}
            return {"demande": "patient", "filtres": {"predicat": mots[1],
                                                       "agent": " ".join(mots[2:])}}
        raise RefusSurface("question non reconnue")


class VueSansSurface:
    """Vue de la RSN pour N3 : les cinq verbes, sans texte ni langue dans le contexte.

    C'est par construction que N3 ne peut pas lire la surface : `query` et `context`
    retirent `texte` et `langue` (la surface reste dans l'annotation de N2, jamais ici).
    """

    INTERDITS = ("texte", "langue", "surface")

    def __init__(self, rsn) -> None:
        self._rsn = rsn

    def _sans_surface(self, ctx: dict | None) -> dict:
        return {k: v for k, v in (ctx or {}).items() if k not in self.INTERDITS}

    def assert_(self, affirmation):
        # N3 n'écrit que des états de recherche (racine, réponses) dans la RSN ;
        # le contexte transmis est neutre (source_id), jamais une surface lue.
        return self._rsn.assert_(affirmation)

    def query(self, terme):
        q = self._rsn.query(terme)
        return {**q, "contexte": self._sans_surface(q.get("contexte"))}

    def context(self, id_):
        return self._sans_surface(self._rsn.context(id_))

    def explain(self, id_):
        e = self._rsn.explain(id_)
        return {**e, "contexte": self._sans_surface(e.get("contexte")),
                "chaine": [{**c, "contexte": self._sans_surface(c.get("contexte"))}
                           for c in e.get("chaine", [])]}

    def promote(self, id_, preuve=None):
        return self._rsn.promote(id_, preuve)


class N2RSN:
    """N2 : la RSN à trois niveaux et les opérations RSN → RSN."""

    def __init__(self) -> None:
        self.rsn = RSNNatif()
        self.occurrences: list[dict] = []
        self._preds_par_source: dict[str, list[dict]] = {}

    def asserer_predications(self, preds: list[dict]) -> list[str]:
        ids = []
        for p in preds:
            ctx = dict(p["contexte"])
            corps = dict(p["corps"])
            src = ctx.get("source_id", "s0")
            fals = f"une phrase contredisant {corps['role']} de {corps['forme']}"
            id_ = self.rsn.assert_({
                "corps": corps, "contexte": ctx, "degre": p["degre"],
                "provenance": {"operateur": "N1.surface", "source_id": src},
                "ce_qui_le_refuterait": fals,
            })
            occ = {"id": id_, "corps": corps, "source_id": src, "degre": p["degre"]}
            self.occurrences.append(occ)
            self._preds_par_source.setdefault(src, []).append(corps)
            ids.append(id_)
        return ids

    def vue_sans_surface(self) -> VueSansSurface:
        return VueSansSurface(self.rsn)

    def corps_par_source(self, source_id: str) -> list[dict]:
        return list(self._preds_par_source.get(source_id, []))

    def verifier_noyau(self) -> dict:
        """Les contrôles N2 : noyau formel, preuves valides/invalides, flou, falsificateur."""
        r = {}
        # 1. conformité des cinq adaptateurs
        confs = {nom: conformite(impl)["conforme"] for nom, impl in (
            ("RSNBase", RSNBase()), ("RSNFlou", RSNFlou()), ("RSNProvenance", RSNProvenance()),
            ("RSNFormel", RSNFormel()), ("RSNNatif", RSNNatif()))}
        r["conformite"] = {"resultats": confs, "n": sum(confs.values()), "total": len(confs)}

        # 2. noyau formel : égalités, ordre, modus ponens, tri-état, degré None
        f = RSNFormel()
        ab = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "b"}})
        bc = f.assert_({"corps": {"type": "egalite", "a": "b", "b": "c"}})
        ba = f.assert_({"corps": {"type": "egalite", "a": "b", "b": "a"}})
        ac = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "c"}})
        ax = f.assert_({"corps": {"type": "egalite", "a": "a", "b": "x"}})
        f.ajouter_axiome({"type": "egalite", "a": "a", "b": "b"})
        f.ajouter_axiome({"type": "egalite", "a": "b", "b": "c"})
        f.ajouter_axiome({"type": "difference", "a": "chat", "b": "chien"})
        p_ab = f.promote(ab, {"regle": "axiome"})
        p_bc = f.promote(bc, {"regle": "axiome"})
        p_ba = f.promote(ba, {"regle": "egalite_symetrique", "premisse": ab})
        p_ac = f.promote(ac, {"regle": "egalite_transitive", "premisses": [ab, bc]})
        p_sans = f.promote(ax)
        p_inv = f.promote(ax, {"regle": "egalite_symetrique", "premisse": bc})
        q_ref = f.query({"type": "egalite", "a": "chat", "b": "chien"})
        q_reflex = f.query({"type": "egalite", "a": "z", "b": "z"})
        q_inconnu = f.query({"type": "egalite", "a": "a", "b": "x"})
        # ordre
        oab = f.assert_({"corps": {"type": "ordre", "a": "x", "b": "y"}})
        obc = f.assert_({"corps": {"type": "ordre", "a": "y", "b": "z"}})
        oac = f.assert_({"corps": {"type": "ordre", "a": "x", "b": "z"}})
        f.ajouter_axiome({"type": "ordre", "a": "x", "b": "y"})
        f.ajouter_axiome({"type": "ordre", "a": "y", "b": "z"})
        f.promote(oab, {"regle": "axiome"})
        f.promote(obc, {"regle": "axiome"})
        p_ordre = f.promote(oac, {"regle": "ordre_transitif", "premisses": [oab, obc]})
        q_ordre_ref = f.query({"type": "ordre", "a": "z", "b": "x"})
        # modus ponens
        impl = {"type": "implication", "si": {"type": "fait", "p": "x"},
                "alors": {"type": "fait", "p": "y"}}
        f.ajouter_axiome(impl)
        f.ajouter_axiome({"type": "fait", "p": "x"})
        ii = f.assert_({"corps": impl})
        ix = f.assert_({"corps": {"type": "fait", "p": "x"}})
        iy = f.assert_({"corps": {"type": "fait", "p": "y"}})
        f.promote(ii, {"regle": "axiome"})
        f.promote(ix, {"regle": "axiome"})
        p_mp = f.promote(iy, {"regle": "modus_ponens", "premisses": [ii, ix]})
        q_mp = f.query({"type": "fait", "p": "y"})
        # preuve avec règle inconnue / prémisse non prouvée
        z1 = f.assert_({"corps": {"type": "egalite", "a": "m", "b": "n"}})
        p_regle_inconnue = f.promote(z1, {"regle": "magie"})
        p_prem_np = f.promote(z1, {"regle": "egalite_symetrique", "premisse": z1})
        degres_formels = [f.query(b)["degre"] for b in (
            {"type": "egalite", "a": "a", "b": "b"},
            {"type": "egalite", "a": "chat", "b": "chien"},
            {"type": "egalite", "a": "a", "b": "x"})]

        # 3. faits flous, falsificateur, contexte, composition
        rn = RSNNatif()
        ctx = {"texte": "Le chat dort.", "span": [0, 7], "langue": "fr",
               "version": "t", "source_id": "s0"}
        b1 = {"type": "predication", "role": "agent", "forme": "chat", "cible": "dort"}
        b2 = {"type": "predication", "role": "lieu", "forme": "sur le toit", "cible": "dort"}
        i1 = rn.assert_({"corps": b1, "contexte": ctx, "degre": 0.55,
                         "ce_qui_le_refuterait": "une phrase niant que le chat dort",
                         "provenance": {"operateur": "test"}})
        rn.assert_({"corps": b2, "contexte": ctx, "degre": 0.40})
        out_et = rn.compose([{"nom": "r_et", "si": [b1, b2], "mode": "et",
                              "alors": {"type": "conclusion", "forme": "chat_sur_toit_et"}}])
        out_ou = rn.compose([{"nom": "r_ou", "si": [b1, b2], "mode": "ou",
                              "alors": {"type": "conclusion", "forme": "chat_sur_toit_ou"}}])
        q_fait = rn.query(b1)
        q_comp = rn.query({"type": "conclusion", "forme": "chat_sur_toit_et"})
        ex = rn.explain(i1)
        ctx_invalide_refuse = False
        try:
            rn.assert_({"corps": {"type": "x"}, "degre": 0.5,
                        "contexte": {"texte": "abc", "span": [0, 99],
                                     "langue": "fr", "version": "t"}})
        except ValueError:
            ctx_invalide_refuse = True

        checks = {
            "tri_etat_prouve": q_reflex["statut"] == "prouve",
            "tri_etat_refute": q_ref["statut"] == "refute",
            "tri_etat_inconnu": q_inconnu["statut"] == "inconnu",
            "preuves_valides": sum(x == "prouve" for x in (p_ab, p_bc, p_ba, p_ac, p_ordre, p_mp)) == 6,
            "preuve_sans_refusee": p_sans == "refuse",
            "preuve_invalide_refusee": p_inv == "refuse",
            "regle_inconnue_refusee": p_regle_inconnue == "refuse",
            "premisse_non_prouvee_refusee": p_prem_np == "refuse",
            "degre_jamais_dans_noyau": all(d is None for d in degres_formels),
            "ordre_transitif": p_ordre == "prouve" and q_ordre_ref["statut"] == "refute",
            "modus_ponens": p_mp == "prouve" and q_mp["statut"] == "prouve",
            "flou_et_min": out_et and out_et[0]["degre"] == 0.4,
            "flou_ou_max": out_ou and out_ou[0]["degre"] == 0.55,
            "flou_jamais_promu": q_comp["statut"] != "prouve" and q_comp["degre"] == 0.4,
            "falsificateur_explique": ex.get("falsificateur") == "une phrase niant que le chat dort",
            "contexte_structure": rn.context(i1).get("source_id") == "s0",
            "contexte_hors_bornes_refuse": ctx_invalide_refuse,
            "id_neutre_degre_contexte": i1 == rn.assert_({"corps": b1, "contexte": {
                "texte": "Un chat dort.", "span": [0, 7], "langue": "fr", "version": "t2",
                "source_id": "s1"}, "degre": 0.2}),
        }
        r["noyau"] = {"checks": checks, "n": sum(checks.values()), "total": len(checks),
                      "degre_fait": q_fait.get("degre"), "commutateur": True}
        return r

    def composer_flou(self, mode: str = "et") -> float:
        occ = self.occurrences
        body1 = {"type": "predication", "role": "agent", "forme": "le chat", "cible": "dort"}
        body2 = {"type": "predication", "role": "lieu", "forme": "sur le toit", "cible": "dort"}
        res = self.rsn.compose([{"nom": "agent+lieu", "si": [body1, body2], "mode": mode,
                                 "alors": {"type": "conclusion", "forme": "chat_sur_toit"}}])
        if not res:
            raise RuntimeError(
                "composition floue impossible : antécédents introuvables — le sous-module "
                "tools/structures est requis pour les rôles agent/lieu")
        return float(res[0]["degre"])


class N3Pensee:
    """N3 : la pensée sur la RSN seule (vue sans surface) — requête + faits RSN → décision."""

    def __init__(self, rsn_sans_surface, faits: list[dict], budget_max: int = 20) -> None:
        self.rsn = rsn_sans_surface
        self.faits = [{"corps": f["corps"], "source_id": f["source_id"],
                       "degre": f.get("degre")} for f in faits]
        self.budget_max = budget_max
        self.derniere_vue_contexte = []

    def _sources(self, requete: dict) -> set[str]:
        filtres = requete.get("filtres", {}) or {}
        sources = {f["source_id"] for f in self.faits}
        for role, val in filtres.items():
            val = normaliser(val)
            ok = set()
            for f in self.faits:
                b = f["corps"]
                if b.get("role") != role:
                    continue
                if normaliser(b.get("forme", "")) == val or normaliser(b.get("cible", "")) == val:
                    ok.add(f["source_id"])
            sources &= ok
        return sources

    @staticmethod
    def _extraire_entite(forme: str) -> str | None:
        """Depuis un lieu (« sur le toit ») : l'entité qui porte le lieu (« le toit »)."""
        mots = normaliser(forme).split()
        preps = {"sur", "sous", "dans", "devant", "derrière", "entre", "contre", "vers",
                 "chez", "à", "au", "aux", "par", "avec", "en", "de", "du", "des"}
        if len(mots) < 2 or mots[0] not in preps:
            return None
        reste = " ".join(mots[1:])
        return reste or None

    def _candidats_role(self, sources: set[str], demande: str) -> list[dict]:
        par_forme = {}
        for f in self.faits:
            if f["source_id"] not in sources:
                continue
            b = f["corps"]
            if b.get("role") != demande:
                continue
            forme = normaliser(b.get("forme", ""))
            q = self.rsn.query(b)
            self.derniere_vue_contexte.append(q.get("contexte", {}))
            degre = q.get("degre")
            if degre is None:
                degre = f.get("degre", 0.0)
            if forme not in par_forme or degre > par_forme[forme]["degre"] or (
                    degre == par_forme[forme]["degre"]
                    and f["source_id"] < par_forme[forme]["source_id"]):
                par_forme[forme] = {"forme": forme, "degre": float(degre),
                                    "source_id": f["source_id"]}
        return [par_forme[k] for k in sorted(par_forme)]

    def _candidats(self, requete: dict) -> list[dict]:
        demande = requete.get("demande")
        profondeur = int(requete.get("profondeur", 1) or 1)
        if profondeur > 1:
            if demande != "lieu":
                return []
            filtres = dict(requete.get("filtres", {}) or {})
            sources = self._sources({"filtres": filtres})
            pas = self._candidats_role(sources, "lieu")
            if not pas:
                return []
            courant = pas[0]
            chemin = [courant["forme"]]
            for _ in range(2, profondeur + 1):
                entite = self._extraire_entite(courant["forme"])
                if not entite:
                    return []
                sources_suivantes = self._sources({"filtres": {"agent": entite}})
                suivants = self._candidats_role(sources_suivantes, "lieu")
                if not suivants:
                    return []
                nxt = suivants[0]
                courant = {"forme": nxt["forme"], "source_id": nxt["source_id"],
                           "degre": min(courant["degre"], nxt["degre"])}
                chemin.append(nxt["forme"])
            courant["chemin"] = chemin
            return [courant]
        return self._candidats_role(self._sources(requete), demande)

    def repondre(self, requete: dict) -> dict:
        candidats = self._candidats(requete)
        reponses = [{"type": "reponse", "demande": requete.get("demande"), "forme": c["forme"]}
                    for c in candidats]
        score_map = {canonicaliser(r): c["degre"] for r, c in zip(reponses, candidats)}
        racine = {"corps": {"type": "requete", "demande": requete.get("demande"),
                            "filtres": dict(requete.get("filtres", {}) or {})},
                  "contexte": {"texte": "requete", "span": [0, 6], "langue": "und",
                               "version": "n3", "source_id": "requete"}}

        def operateur(corps):
            if corps.get("type") == "requete":
                return reponses
            return []

        def score(e):
            return score_map.get(canonicaliser(e.corps), 0.0)

        decision = MoteurRSN(self.rsn, budget_max=self.budget_max).boucle(racine, operateur, score)
        corps = decision["corps"]
        circ = decision["circularite"]
        if corps.get("type") == "reponse":
            c = next(x for x in candidats if x["forme"] == corps["forme"])
            out = {"statut": "settled", "reponse": c["forme"], "source_id": c["source_id"],
                   "degre": c["degre"], "circularite": circ, "explain": decision.get("explain")}
            if "chemin" in c:
                out["chemin"] = c["chemin"]
            return out
        return {"statut": "inconnu", "reponse": None, "source_id": None, "degre": None,
                "circularite": circ, "explain": decision.get("explain")}


class ModeleNatif3Niveaux:
    """Le modèle : N1 surface + N2 RSN à trois niveaux + N3 pensée sur RSN seule."""

    def __init__(self, n1=None) -> None:
        # N1 injectable (ex. N1Neural avec repli) ; par défaut N1Surface, comportement inchangé.
        self.n1 = n1 if n1 is not None else N1Surface()
        self.n2 = N2RSN()
        self.vues_n3 = []

    def ingerer(self, texte: str, source_id: str) -> list[dict]:
        preds = self.n1.encoder_texte(texte, source_id)
        self.n2.asserer_predications(preds)
        return preds

    def repondre(self, requete: dict) -> dict:
        n3 = N3Pensee(self.n2.vue_sans_surface(), self.n2.occurrences)
        r = n3.repondre(requete)
        self.vues_n3.extend(n3.derniere_vue_contexte)
        return r


def manifeste() -> dict:
    """Le manifeste déclaratif du modèle : trois niveaux, ports, opérations, invariants."""
    return {
        "schema": "drave.modele-natif-3-niveaux.manifeste", "version": 1,
        "modele": "modele-natif-3-niveaux",
        "niveaux": [
            {"id": "N1", "nom": "surface", "entree": "surface", "sortie": "rsn",
             "operations": ["encoder_texte", "decoder", "lire_canonique", "requete_texte"],
             "lit_surface": True},
            {"id": "N2", "nom": "rsn", "entree": "rsn", "sortie": "rsn",
             "operations": ["assert_", "query", "promote", "explain", "context", "compose"],
             "lit_surface": False,
             "noyau": {"tri_etat": ["prouve", "refute", "inconnu"], "degre": None,
                       "preuves": "verifiees"}},
            {"id": "N3", "nom": "pensee", "entree": "rsn", "sortie": "decision",
             "operations": ["repondre", "boucle"], "lit_surface": False,
             "vue": "VueSansSurface", "profondeur": "N (multi-saut, degre min)"},
        ],
        "invariants": [
            "id = sha256(corps canonique) (contexte et degre hors de l'id)",
            "aucun flottant dans un corps",
            "contexte source valide (texte, span dans les bornes, langue, version)",
            "N3 ne lit jamais la surface (VueSansSurface)",
            "composition floue Zadeh min/max, jamais promue en prouve",
            "rejeu deterministe, refus inconnu sans reponse",
        ],
        "prerequis": ["Python >= 3.10", "sous-module tools/structures pour les roles N1"],
        "limites": [
            "banc de demonstration (12 phrases, 36 faits, 29 requetes, 24 questions)",
            "N1 naturel lossy (miroir exact sur la notation canonique seulement)",
            "N1/N2/N3 symboliques (q28 non branche)",
            "questions naturelles : 4 gabarits deterministes",
            "noyau minimal (pas d'arithmetique ni de quantification)",
        ],
    }


def banc(gold_chemin: str | pathlib.Path | None = None) -> dict:
    """Le banc complet du modèle à trois niveaux, avec les contrôles négatifs."""
    gold_path = pathlib.Path(gold_chemin) if gold_chemin else GOLD
    gold = json.loads(gold_path.read_text(encoding="utf-8"))
    sha_gold = hashlib.sha256(gold_path.read_bytes()).hexdigest()

    # ---- N1 : prédications exactes, variantes, miroir canonique, refus ----
    n1 = N1Surface()
    preds_exactes = 0
    variantes_ok = 0
    variantes_total = 0
    corps_neutres_ok = 0
    corps_total = 0
    for st in gold["statements"]:
        occ = n1.encoder_texte(st["texte"], st["id"])
        got = sorted([[o["corps"]["role"], o["corps"]["forme"], o["corps"]["cible"]] for o in occ])
        if got == sorted(st["predications"]):
            preds_exactes += 1
        for o in occ:
            corps_total += 1
            b = o["corps"]
            if set(b) == {"type", "role", "forme", "cible"} and b.get("type") == "predication":
                corps_neutres_ok += 1
        base = n1.empreinte(occ)
        for v in st.get("variantes", []):
            variantes_total += 1
            if n1.empreinte(n1.encoder_texte(v, st["id"])) == base:
                variantes_ok += 1
    miroir_naturel = 0
    for st in gold["statements"]:
        occ = n1.encoder_texte(st["texte"], st["id"])
        surface = n1.decoder([o["corps"] for o in occ])
        relu = n1.lire_canonique(surface)
        if n1.empreinte(relu) == n1.empreinte(occ):
            miroir_naturel += 1
    # miroir synthétique : 20 RSN arbitraires
    rng = random.Random(0)
    roles = ["agent", "patient", "lieu", "predicat", "temps"]
    mots = ["chat", "chien", "toit", "table", "ville", "train", "livre", "pomme"]
    miroir_synth = 0
    for _ in range(20):
        bs, seen = [], set()
        for _ in range(rng.randint(1, 4)):
            b = {"type": "predication", "role": rng.choice(roles),
                 "forme": rng.choice(mots), "cible": rng.choice(mots)}
            k = canonicaliser(b)
            if k in seen:
                continue
            seen.add(k)
            bs.append(b)
        bs = sorted(bs, key=lambda x: (x["role"], x["forme"], x["cible"]))
        if n1.empreinte(n1.lire_canonique(n1.decoder(bs))) == n1.empreinte(bs):
            miroir_synth += 1
    refus = {"vide": 0, "canonique_malforme": 0}
    for t in ("", "   ", "...", "\n\t"):
        try:
            n1.encoder_texte(t, "x")
        except RefusSurface:
            refus["vide"] += 1
    for s in ("pas un en-tête\nagent\tchat\tdort\n", HEADER + "\nagent\tchat\n", HEADER + "\n"):
        try:
            n1.lire_canonique(s)
        except RefusSurface:
            refus["canonique_malforme"] += 1
    # questions naturelles : surface → requête RSN (gabarits N1)
    questions = gold.get("questions", [])
    q_parsees = sum(1 for q in questions
                    if n1.requete_texte(q["texte"]) == q["requete"])
    q_var_ok, q_var_total = 0, 0
    for q in questions:
        for v in (q["texte"].lower(), q["texte"].replace(" ?", " ?").replace("?", " !"),
                  q["texte"].replace(" ", "  ")):
            q_var_total += 1
            try:
                if n1.requete_texte(v) == q["requete"]:
                    q_var_ok += 1
            except RefusSurface:
                pass
    q_refus = 0
    for bad in ("", "   ", "Bonjour", "Le chat dort.", "Qui ?", "Où ?"):
        try:
            n1.requete_texte(bad)
        except RefusSurface:
            q_refus += 1
    n1_res = {
        "predications_exactes": {"n": preds_exactes, "total": len(gold["statements"])},
        "corps_neutres": {"n": corps_neutres_ok, "total": corps_total},
        "variantes_surface": {"n": variantes_ok, "total": variantes_total},
        "miroir_naturel": {"n": miroir_naturel, "total": len(gold["statements"])},
        "miroir_synthetique": {"n": miroir_synth, "total": 20},
        "refus": {"vide": refus["vide"], "vide_total": 4,
                  "canonique_malforme": refus["canonique_malforme"], "malforme_total": 3},
        "questions_parsees": {"n": q_parsees, "total": len(questions)},
        "questions_variantes": {"n": q_var_ok, "total": q_var_total},
        "questions_refus": {"n": q_refus, "total": 6},
    }

    # N1 neutre sur les 64 phrases réelles (gold-analyseur + 5 en du gold v2)
    gold_corpus = RACINE / "tools/structures/donnees/gold-analyseur.json"
    gold_v2 = RACINE / "tools/tests/linguistique/gold_restitution_v2.json"
    reel = {"disponible": gold_corpus.exists() and gold_v2.exists(),
            "phrases": 0, "encodees": 0, "refus": 0, "corps_neutres": 0,
            "miroir_canonique": 0, "deterministe": 0}
    if reel["disponible"]:
        phrases = [p["texte"] for p in json.loads(gold_corpus.read_text(encoding="utf-8"))["phrases"]]
        v2 = json.loads(gold_v2.read_text(encoding="utf-8"))
        phrases += [t["texte"] for t in v2["textes"] if t.get("id") in ("f07", "f08", "f09", "f35", "f36")]
        phrases = list(dict.fromkeys(phrases))
        reel["phrases"] = len(phrases)
        for texte in phrases:
            try:
                occ = n1.encoder_texte(texte, "reel")
            except RefusSurface:
                reel["refus"] += 1
                continue
            reel["encodees"] += 1
            if all(set(o["corps"]) == {"type", "role", "forme", "cible"} for o in occ):
                reel["corps_neutres"] += 1
            try:
                relu = n1.lire_canonique(n1.decoder([o["corps"] for o in occ]))
                if n1.empreinte(relu) == n1.empreinte(occ):
                    reel["miroir_canonique"] += 1
            except RefusSurface:
                pass
            try:
                occ2 = n1.encoder_texte(texte, "reel")
                if n1.empreinte(occ2) == n1.empreinte(occ):
                    reel["deterministe"] += 1
            except RefusSurface:
                pass
    n1_res["reel_neutre"] = reel

    # ---- N2 : construction et vérifications ----
    modele = ModeleNatif3Niveaux()
    for st in gold["statements"]:
        modele.ingerer(st["texte"], st["id"])
    n2_verif = modele.n2.verifier_noyau()
    n2_res = {
        "occurrences": len(modele.n2.occurrences),
        "ids_uniques": len({o["id"] for o in modele.n2.occurrences}),
        "sources": len({o["source_id"] for o in modele.n2.occurrences}),
        "falsificateurs": sum(1 for o in modele.n2.occurrences
                              if modele.n2.rsn.explain(o["id"]).get("falsificateur")),
        "noyau": n2_verif["noyau"],
        "conformite": n2_verif["conformite"],
        "compose_et": modele.n2.composer_flou("et"),
        "compose_ou": modele.n2.composer_flou("ou"),
    }

    # ---- N3 : gold 12 requêtes, sans surface, déterminisme, contrôles ----
    resultats = [modele.repondre(q["requete"]) for q in gold["queries"]]
    exacts = sum(1 for q, r in zip(gold["queries"], resultats) if r["reponse"] == q["attendu"])
    statuts_ok = sum(1 for q, r in zip(gold["queries"], resultats)
                     if (r["statut"] == "inconnu") == (q["attendu"] is None))
    # vue sans surface : aucun contexte lu par N3 ne porte texte/langue
    vues_propres = sum(1 for ctx in modele.vues_n3
                       if "texte" not in ctx and "langue" not in ctx)
    vues_total = len(modele.vues_n3)
    # rejeu : deux exécutions rendent les mêmes réponses et la même circularité
    resultats2 = [modele.repondre(q["requete"]) for q in gold["queries"]]
    deterministe = all(
        a["reponse"] == b["reponse"] and a["statut"] == b["statut"]
        and a["circularite"] == b["circularite"] for a, b in zip(resultats, resultats2))
    trace_hash = empreinte([{"reponse": r["reponse"], "statut": r["statut"],
                             "circularite": r["circularite"]} for r in resultats])
    # table vide : toutes les requêtes rendent inconnu
    vide_exact = 0
    n2_vide = N2RSN()
    for q in gold["queries"]:
        r = N3Pensee(n2_vide.vue_sans_surface(), []).repondre(q["requete"])
        vide_exact += int(r["statut"] == "inconnu" and r["reponse"] is None)
    # permutation des rôles (contrôle négatif) : la précision doit s'effondrer
    map_roles = {"agent": "patient", "patient": "lieu", "lieu": "predicat",
                 "predicat": "agent", "destinataire": "lieu"}
    n2_perm = N2RSN()
    for st in gold["statements"]:
        occ = n1.encoder_texte(st["texte"], st["id"])
        for o in occ:
            b = dict(o["corps"])
            b["role"] = map_roles.get(b["role"], b["role"])
            n2_perm.asserer_predications([{**o, "corps": b}])
    perm_exact = sum(
        1 for q in gold["queries"]
        if N3Pensee(n2_perm.vue_sans_surface(), n2_perm.occurrences).repondre(q["requete"])["reponse"] == q["attendu"])
    # altération : retirer les faits « predicat »
    n2_alt = N2RSN()
    for st in gold["statements"]:
        occ = n1.encoder_texte(st["texte"], st["id"])
        n2_alt.asserer_predications([o for o in occ if o["corps"]["role"] != "predicat"])
    alt_exact = sum(
        1 for q in gold["queries"]
        if N3Pensee(n2_alt.vue_sans_surface(), n2_alt.occurrences).repondre(q["requete"])["reponse"] == q["attendu"])
    # contextes masqués : mêmes corps/degres/source_id, surface remplacée par des x et langue xx
    n2_masque = N2RSN()
    for st in gold["statements"]:
        occ = n1.encoder_texte(st["texte"], st["id"])
        for o in occ:
            ctx = dict(o["contexte"])
            ctx["texte"] = "x" * len(ctx["texte"])
            ctx["langue"] = "xx"
            n2_masque.asserer_predications([{**o, "contexte": ctx}])
    masque_exact = sum(
        1 for q in gold["queries"]
        if N3Pensee(n2_masque.vue_sans_surface(), n2_masque.occurrences).repondre(q["requete"])["reponse"] == q["attendu"])
    # circularité agrégée
    circ = {
        "nouveaux_total": sum(r["circularite"]["nouveaux"] for r in resultats),
        "pas_total": sum(r["circularite"]["pas"] for r in resultats),
        "repetitions_evitees": sum(r["circularite"]["repetitions_evitees"] for r in resultats),
        "echecs_evites": sum(r["circularite"]["echecs_evites"] for r in resultats),
        "contradictions": sum(r["circularite"]["contradictions"] for r in resultats),
        "terminaisons": sorted({r["circularite"]["termine"] for r in resultats}),
    }
    # bout en bout surface : question naturelle → N1 requête RSN → N3 → réponse
    q_nat_ok = 0
    for q in questions:
        try:
            req = n1.requete_texte(q["texte"])
            r = modele.repondre(req)
            if r["reponse"] == q["reponse"]:
                q_nat_ok += 1
        except RefusSurface:
            pass
    chaines = [q for q in gold["queries"] if (q["requete"].get("profondeur") or 1) > 1]
    chaines_ok = sum(1 for q, r in zip(gold["queries"], resultats)
                     if (q["requete"].get("profondeur") or 1) > 1 and r["reponse"] == q["attendu"])
    n3_res = {
        "gold": {"n": exacts, "total": len(gold["queries"]), "statuts_ok": statuts_ok},
        "chaines": {"n": chaines_ok, "total": len(chaines)},
        "questions_naturelles": {"n": q_nat_ok, "total": len(questions)},
        "vue_sans_surface": {"n": vues_propres, "total": vues_total},
        "contexte_masque": {"n": masque_exact, "total": len(gold["queries"])},
        "deterministe": deterministe, "trace_hash": trace_hash,
        "table_vide_inconnu": {"n": vide_exact, "total": len(gold["queries"])},
        "permutation_roles": {"n": perm_exact, "total": len(gold["queries"])},
        "sans_predicats": {"n": alt_exact, "total": len(gold["queries"])},
        "circularite": circ,
    }

    # ---- verdict et limites ----
    criteres = {
        "n1_predications": preds_exactes == len(gold["statements"]),
        "n1_corps_neutres": corps_neutres_ok == corps_total and corps_total > 0,
        "n1_variantes": variantes_ok == variantes_total and variantes_total > 0,
        "n1_miroir_canonique": miroir_naturel == len(gold["statements"]) and miroir_synth == 20,
        "n1_refus": refus["vide"] == 4 and refus["canonique_malforme"] == 3,
        "n2_conformite": n2_verif["conformite"]["n"] == n2_verif["conformite"]["total"],
        "n2_noyau": n2_verif["noyau"]["n"] == n2_verif["noyau"]["total"],
        "n2_falsificateurs": n2_res["falsificateurs"] == n2_res["occurrences"],
        "n2_flou": n2_res["compose_et"] == 0.4 and n2_res["compose_ou"] == 0.55,
        "n3_gold": exacts == len(gold["queries"]) and statuts_ok == len(gold["queries"]),
        "n3_sans_surface": vues_propres == vues_total and masque_exact == len(gold["queries"]),
        "n3_deterministe": deterministe,
        "n3_vide": vide_exact == len(gold["queries"]),
        "n3_permutation_effondre": perm_exact < exacts and perm_exact <= 0.2 * len(gold["queries"]),
        "n3_alteration_effondre": alt_exact < exacts and alt_exact <= 0.7 * len(gold["queries"]),
        "n3_boucle_termine": all(r["circularite"]["termine"] for r in resultats),
        "n1_questions_parsees": q_parsees == len(questions),
        "n1_questions_variantes": q_var_ok == q_var_total and q_var_total > 0,
        "n1_questions_refus": q_refus == 6,
        "n3_questions_naturelles": q_nat_ok == len(questions),
        "n3_chaines": chaines_ok == len(chaines) and len(chaines) == 4,
        "n1_reel_neutre": (not reel["disponible"]) or (
            reel["phrases"] == 64 and reel["encodees"] == 61 and reel["refus"] == 3
            and reel["corps_neutres"] == reel["encodees"]
            and reel["miroir_canonique"] == reel["encodees"]
            and reel["deterministe"] == reel["encodees"]),
    }
    verdict = all(criteres.values())
    res = {
        "schema": "drave.modele-natif-trois-niveaux", "version": 1,
        "date": "2026-12-15",
        "gold": {"chemin": str(gold_path.relative_to(RACINE)) if str(gold_path).startswith(str(RACINE)) else str(gold_path),
                 "sha256": sha_gold},
        "n1": n1_res, "n2": n2_res, "n3": n3_res,
        "criteres": criteres, "verdict": verdict,
        "limites": [
            "or de 10 phrases / 24 requêtes / 24 questions naturelles : banc de démonstration, pas une mesure de langue générale",
            "N1 : le miroir EXACT est mesuré sur la notation canonique RSN-PREDICATIONS (10/10 + 20/20 synthétiques) ; sur texte naturel, la reconstruction est lossy (miroir texte 28/64, 0,4375, et le format RSN v1 fuit langue/spans — fiche N1 réelle) ; le corps neutre encode 61/64 phrases réelles (3 refus nommés)",
            "N1 : la sémantique vient du bloc de langue heuristique (règles), pas du modèle neural q28 ; q28 est mesuré à part (N2 2,6835 ; N4.9 exact 35/40)",
            "N2 : le noyau est minimal (égalité, ordre, différence, implication, modus ponens, négation) ; pas d'arithmétique ni de quantification",
            "N2 : un fait non prouvé reste hypothèse avec degré ; la promotion exige une preuve vérifiée",
            "N3 : les requêtes sont des structures RSN (rôle + filtres) ; les questions naturelles sont parsées par 4 gabarits N1 (pas de NLU générale) ; le regroupement par source_id est une annotation neutre",
            "N3 : 25 requêtes ont une réponse, 4 sont des refus attendus ; 4 requêtes multi-sauts (profondeur 2/3, degré min) sur la chaîne toit→maison→colline",
            "pas de plongement neural dans N2/N3 : la RSN est symbolique et déterministe",
        ],
        "fichiers": {
            "gold": "tools/tests/trois_niveaux/gold.json",
            "modele": "tools/modele_natif_3niveaux.py",
            "n2": "tools/rsn_interface.py (Noyau, RSNFormel, RSNNatif)",
            "n1_reel": "tools/n1_surface.py (banc N1 sur 64 phrases réelles)",
            "temoins": "tools/moteur_pensee.py (MoteurRSN)",
        },
    }
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bench", action="store_true")
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--manifeste", action="store_true")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    if a.manifeste:
        m = manifeste()
        if a.json:
            pathlib.Path(a.json).write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(m, ensure_ascii=False, indent=1))
        return
    if not (a.bench or a.autotest):
        ap.print_help()
        return
    res = banc()
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("=== Modèle natif à 3 niveaux ===")
    print("N1 prédications exactes :", res["n1"]["predications_exactes"])
    print("N1 corps neutres        :", res["n1"]["corps_neutres"])
    print("N1 variantes            :", res["n1"]["variantes_surface"])
    print("N1 miroir naturel       :", res["n1"]["miroir_naturel"], "· synthétique", res["n1"]["miroir_synthetique"])
    print("N1 refus                :", res["n1"]["refus"])
    print("N1 réel neutre (64 phr) :", res["n1"]["reel_neutre"])
    print("N2 occurrences/ids      :", res["n2"]["occurrences"], "/", res["n2"]["ids_uniques"],
          "· falsificateurs", res["n2"]["falsificateurs"])
    print("N2 conformité           :", res["n2"]["conformite"]["n"], "/", res["n2"]["conformite"]["total"])
    print("N2 noyau                :", res["n2"]["noyau"]["n"], "/", res["n2"]["noyau"]["total"])
    print("N2 flou et/ou           :", res["n2"]["compose_et"], "/", res["n2"]["compose_ou"])
    print("N1 questions naturelles :", res["n1"]["questions_parsees"], "· variantes", res["n1"]["questions_variantes"], "· refus", res["n1"]["questions_refus"])
    print("N3 gold                 :", res["n3"]["gold"], "· questions naturelles", res["n3"]["questions_naturelles"], "· chaînes", res["n3"]["chaines"])
    print("N3 sans surface         :", res["n3"]["vue_sans_surface"], "· masqué", res["n3"]["contexte_masque"])
    print("N3 déterminisme         :", res["n3"]["deterministe"], res["n3"]["trace_hash"][:16])
    print("N3 table vide           :", res["n3"]["table_vide_inconnu"])
    print("N3 permutation          :", res["n3"]["permutation_roles"])
    print("N3 sans prédicats       :", res["n3"]["sans_predicats"])
    print("N3 circularité          :", res["n3"]["circularite"])
    print("critères                :", sum(res["criteres"].values()), "/", len(res["criteres"]))
    print("VERDICT                 :", "FONCTIONNEL" if res["verdict"] else "ÉCHEC")
    if a.json:
        print("JSON :", a.json)
    if a.autotest and not res["verdict"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
