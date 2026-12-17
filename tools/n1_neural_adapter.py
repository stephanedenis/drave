#!/usr/bin/env python3
"""n1_neural_adapter.py — adaptateur N1Neural (q28, sortie RSN1 compacte) avec REPLI.

LE BUT. Brancher le N1 neural (checkpoint q28 appris surface → `RSN1|role=forme>cible;...`)
sur le modèle natif à trois niveaux **sans changer le défaut** : `ModeleNatif3Niveaux(n1=...)`
reste sur `N1Surface()` quand `n1` n'est pas passé. L'adaptateur expose la même API que
`N1Surface` pour ce que le modèle utilise (`encoder_texte`, `requete_texte`, `decoder`,
`lire_canonique`, `empreinte`).

RÈGLE DE REPLI. Si le checkpoint est absent ou illisible, si la génération échoue, si la sortie
neural est vide, mal formée / non parsable (`lire_compact` échoue), ou si elle ne produit aucune
prédication valide (role, forme et cible non vides), `encoder_texte` bascule sur
`N1Surface.encoder_texte`. `derniere_voie` vaut alors `"classique"`, sinon `"neurale"` ;
`compteurs` et `journal` gardent la trace de chaque voie et de chaque repli. Aucun torchement
n'est requis tant que le neural n'est pas appelé ; l'import de torch reste paresseux.

USAGE.
  python3 tools/n1_neural_adapter.py --modele CHEMIN.pt --device cuda --phrase "Le chat dort."
  python3 tools/n1_neural_adapter.py --phrase "Le chat dort."  # mode dégradé explicite
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import (  # noqa: E402
    ModeleNatif3Niveaux, N1Surface, RefusSurface, normaliser,
)

VERSION_NEURALE = "n1-neural"
VERSION_CLASSIQUE = "heuristique"
DEGRE_NEURAL_DEFAUT = 0.5
MAX_OCTETS_DEFAUT = 160
LOT_DEFAUT = 16
JOURNAL_MAX = 500


# --------------------------------------------------------------------------- erreurs de sortie

class SortieNeuraleVide(RefusSurface):
    """La sortie du modèle neural est vide ou ne contient que des espaces."""


class SortieNeuraleMalformee(RefusSurface):
    """La sortie du modèle neural n'est pas un RSN1 parsable par `lire_compact`."""


class AucunePredicationValide(RefusSurface):
    """Le RSN1 est parsable mais ne contient aucune prédication neutre valide."""


def _source_id_valide(source_id: Any) -> str:
    if isinstance(source_id, str) and source_id.strip():
        return source_id
    return "s0"


def _langue_valide(langue: Any) -> str:
    if isinstance(langue, str) and langue.strip():
        return langue.strip()
    return "und"


def _degre_valide(degre: Any) -> float:
    try:
        d = float(degre)
    except (TypeError, ValueError):
        return DEGRE_NEURAL_DEFAUT
    if not (0.0 <= d <= 1.0):
        return DEGRE_NEURAL_DEFAUT
    return round(d, 4)


def contexte_neural(texte: str, source_id: str = "s0", langue: str = "fr",
                    version: str = VERSION_NEURALE) -> dict:
    """Contexte source valide pour une sortie neurale : le span couvre le texte entier.

    Le RSN1 compact n'est pas aligné en tokens : le span honnête est `[0, len(texte)]`.
    Il reste dans les bornes du texte, avec `langue` et `version` non vides et `source_id`.
    """
    if not isinstance(texte, str):
        raise RefusSurface("surface non texte")
    return {
        "texte": texte,
        "span": [0, len(texte)],
        "langue": _langue_valide(langue),
        "version": version if isinstance(version, str) and version.strip() else VERSION_NEURALE,
        "source_id": _source_id_valide(source_id),
    }


def occurrences_depuis_compact(compact: str, texte: str, source_id: str = "s0",
                               langue: str = "fr", degre: Any = DEGRE_NEURAL_DEFAUT,
                               version: str = VERSION_NEURALE) -> list[dict]:
    """RSN1 compact → occurrences au format de `N1Surface.encoder_texte` (pour N2RSN).

    Chaque occurrence : `{"corps": {type, role, forme, cible}, "contexte": {...}, "degre": ...}`.
    Les corps sont neutres, dédoublonnés et triés ; le contexte est valide (span dans les
    bornes du texte source) ; le degré est une confiance neutre bornée [0, 1].
    Lève `SortieNeuraleVide`, `SortieNeuraleMalformee` ou `AucunePredicationValide`.
    """
    if not isinstance(compact, str) or not compact.strip():
        raise SortieNeuraleVide("sortie neurale vide")
    try:
        from tools.n1_neural_rsn import lire_compact
    except Exception as exc:  # module de lecture indisponible : sortie considérée malformée
        raise SortieNeuraleMalformee(f"lecteur RSN1 indisponible : {exc}") from exc
    try:
        corps_list = lire_compact(compact.strip())
    except RefusSurface as exc:
        raise SortieNeuraleMalformee(str(exc)) from exc
    except Exception as exc:
        raise SortieNeuraleMalformee(f"lecture RSN1 impossible : {exc}") from exc

    vus, corps_valides = set(), []
    for b in corps_list:
        if not isinstance(b, dict) or b.get("type") != "predication":
            continue
        role = normaliser(b.get("role", ""))
        forme = normaliser(b.get("forme", ""))
        cible = normaliser(b.get("cible", ""))
        if not role or not forme or not cible:
            continue
        cle = (role, forme, cible)
        if cle in vus:
            continue
        vus.add(cle)
        corps_valides.append({"type": "predication", "role": role,
                              "forme": forme, "cible": cible})
    if not corps_valides:
        raise AucunePredicationValide("aucune prédication valide")
    corps_valides.sort(key=lambda x: (x["role"], x["forme"], x["cible"]))
    ctx = contexte_neural(texte, source_id=source_id, langue=langue, version=version)
    d = _degre_valide(degre)
    return [{"corps": c, "contexte": dict(ctx), "degre": d} for c in corps_valides]


# --------------------------------------------------------------------------- adaptateur

class N1Neural:
    """N1 neural q28 (checkpoint optionnel) avec repli explicite sur `N1Surface` classique.

    - chargement **paresseux** : le constructeur ne charge rien et n'importe pas torch ;
      `charger()` (ou le premier appel à `encoder_texte`) charge le checkpoint sur `device`.
    - si le checkpoint est absent ou si le chargement échoue, `mode_degrade` vaut True et
      `raison_degrade` dit pourquoi ; tous les encodages passent par le classique.
    - `encoder_texte` tente le neural (greedy déterministe), parse le RSN1 compact et bascule
      sur le classique à la moindre sortie vide / malformée / sans prédication valide.
    """

    def __init__(self, chemin_modele: str | pathlib.Path | None = None,
                 device: str = "cpu", langue: str = "fr",
                 max_octets: int = MAX_OCTETS_DEFAUT, lot: int = LOT_DEFAUT,
                 degre: Any = DEGRE_NEURAL_DEFAUT,
                 classique: N1Surface | None = None,
                 version: str = VERSION_NEURALE) -> None:
        self.chemin_modele = str(chemin_modele) if chemin_modele is not None else None
        self.device = str(device) if device is not None else "cpu"
        self.langue = _langue_valide(langue)
        self.max_octets = max(1, int(max_octets))
        self.lot = max(1, int(lot))
        self.degre = _degre_valide(degre)
        self.version = version if isinstance(version, str) and version.strip() else VERSION_NEURALE
        self._classique = classique if classique is not None else N1Surface()

        self._modele = None
        self._cfg = None
        self._etat_chargement = "non_charge"
        self.mode_degrade = False
        self.raison_degrade: str | None = None
        self._erreur_chargement: str | None = None

        self.derniere_voie = "classique"
        self.derniere_raison: str | None = None
        self.compteurs = {
            "appels": 0,
            "neurale": 0,
            "classique": 0,
            "replis": 0,
            "echecs_chargement": 0,
            "echecs_generation": 0,
            "echecs_vides": 0,
            "echecs_parse": 0,
            "echecs_predications_vides": 0,
            "refus_classique": 0,
        }
        self.journal: list[dict] = []
        self._verifier_checkpoint()

    # -- état / chargement paresseux -----------------------------------------

    def _verifier_checkpoint(self) -> None:
        """Vérifie la présence du chemin sans importer torch."""
        if self.chemin_modele is None:
            self._degrader("aucun checkpoint fourni")
            self._etat_chargement = "indisponible"
            return
        try:
            present = pathlib.Path(self.chemin_modele).is_file()
        except OSError as exc:
            self._degrader(f"chemin de checkpoint invalide : {exc}")
            self._etat_chargement = "indisponible"
            return
        if not present:
            self._degrader(f"checkpoint introuvable : {self.chemin_modele}")
            self._etat_chargement = "indisponible"
        else:
            self._etat_chargement = "non_charge"

    def _degrader(self, raison: str) -> None:
        self.mode_degrade = True
        self.raison_degrade = raison
        self._erreur_chargement = raison

    @property
    def est_charge(self) -> bool:
        return self._modele is not None

    @property
    def erreur_chargement(self) -> str | None:
        return self._erreur_chargement

    def charger(self) -> bool:
        """Charge le checkpoint si besoin ; retourne True si le neural est disponible.

        N'importe torch qu'ici / pendant la génération ; toute erreur est capturée et
        transformée en mode dégradé explicite (aucune exception propagée).
        """
        if self._modele is not None:
            return True
        if self._etat_chargement in ("indisponible", "echec"):
            return False
        try:
            from tools.n1_neural_rsn import _charger
            modele, cfg = _charger(self.chemin_modele, device=self.device)
        except Exception as exc:  # checkpoint illisible, torch absent, device invalide...
            self.compteurs["echecs_chargement"] += 1
            self._modele = None
            self._cfg = None
            self._etat_chargement = "echec"
            self._degrader(f"chargement impossible : {type(exc).__name__}: {exc}")
            return False
        self._modele = modele
        self._cfg = cfg
        self._etat_chargement = "charge"
        self.mode_degrade = False
        self.raison_degrade = None
        self._erreur_chargement = None
        return True

    # -- génération / neural seul --------------------------------------------

    def _generer_compacts(self, textes: list[str]) -> list[str]:
        if self._modele is None:
            raise RefusSurface("modèle neural non chargé")
        from tools.n1_neural_rsn import generer_greedy_lot
        prompts = ["Q: " + t + "\nR:" for t in textes]
        sorties = generer_greedy_lot(self._modele, prompts, max_octets=self.max_octets,
                                     lot=self.lot)
        out = []
        for i in range(len(textes)):
            if i < len(sorties):
                s = sorties[i]
                out.append(s[0] if isinstance(s, (tuple, list)) else str(s))
            else:
                out.append("")
        return out

    def _generer_compact(self, texte: str) -> str:
        res = self._generer_compacts([texte])
        return res[0] if res else ""

    def _tenter_neurale(self, texte: str, source_id: str = "") -> tuple[list[dict] | None,
                                                                        str | None,
                                                                        str | None]:
        """Tente la voie neurale ; retourne (occurrences, raison, code_compteur).

        Ne lève jamais : toute défaillance rend `(None, raison, code)` pour le repli.
        """
        if not self.charger():
            return None, f"modèle neural indisponible ({self.raison_degrade})", None
        try:
            compact = self._generer_compact(texte)
        except Exception as exc:
            return None, f"génération en échec : {type(exc).__name__}: {exc}", "echecs_generation"
        if not isinstance(compact, str) or not compact.strip():
            return None, "sortie neurale vide", "echecs_vides"
        try:
            preds = occurrences_depuis_compact(
                compact, texte, source_id=source_id, langue=self.langue,
                degre=self.degre, version=self.version)
        except SortieNeuraleVide:
            return None, "sortie neurale vide", "echecs_vides"
        except AucunePredicationValide as exc:
            return None, f"aucune prédication valide : {compact.strip()[:120]}", \
                "echecs_predications_vides"
        except SortieNeuraleMalformee as exc:
            return None, f"sortie neurale malformée : {exc}", "echecs_parse"
        except Exception as exc:
            return None, f"sortie neurale illisible : {type(exc).__name__}: {exc}", "echecs_parse"
        return preds, None, None

    def encoder_texte_neurale(self, texte: str, source_id: str = "") -> list[dict]:
        """Voie neurale seule (sans repli) : occurrences ou `RefusSurface` motivé.

        Pratique pour diagnostiquer/parser une sortie RSN1 ; `encoder_texte` reste l'API
        robuste avec repli classique. Ne modifie pas `derniere_voie` ni les compteurs.
        """
        if not isinstance(texte, str) or not texte.strip():
            raise RefusSurface("surface vide")
        preds, raison, _code = self._tenter_neurale(texte, source_id)
        if preds is None:
            raise RefusSurface(f"voie neurale indisponible : {raison}")
        return preds

    # -- journalisation -------------------------------------------------------

    def _journaliser(self, voie: str, raison: str | None, source_id: str | None) -> None:
        self.derniere_voie = voie
        self.derniere_raison = raison
        entree: dict[str, Any] = {"voie": voie}
        if raison:
            entree["raison"] = raison
        if source_id is not None:
            entree["source_id"] = _source_id_valide(source_id)
        self.journal.append(entree)
        if len(self.journal) > JOURNAL_MAX:
            del self.journal[:-JOURNAL_MAX]

    def _replier_classique(self, texte: str, source_id: str, raison: str,
                           code: str | None = None) -> list[dict]:
        sid = _source_id_valide(source_id)
        self.compteurs["replis"] += 1
        if code:
            self.compteurs[code] += 1
        self._journaliser("classique", raison, sid)
        try:
            preds = self._classique.encoder_texte(texte, sid)
        except Exception:
            self.compteurs["refus_classique"] += 1
            raise
        self.compteurs["classique"] += 1
        return preds

    # -- API compatible N1Surface --------------------------------------------

    def encoder_texte(self, texte: str, source_id: str = "") -> list[dict]:
        sid = _source_id_valide(source_id)
        self.compteurs["appels"] += 1
        if not isinstance(texte, str) or not texte.strip():
            self.compteurs["replis"] += 1
            self._journaliser("classique", "surface vide", sid)
            try:
                preds = self._classique.encoder_texte(texte, sid)
            except Exception:
                self.compteurs["refus_classique"] += 1
                raise
            self.compteurs["classique"] += 1
            return preds
        preds, raison, code = self._tenter_neurale(texte, sid)
        if preds is not None:
            self.compteurs["neurale"] += 1
            self._journaliser("neurale", None, sid)
            return preds
        return self._replier_classique(texte, sid, raison or "repli", code)

    def encoder_textes_lot(self, textes: list[str], source_ids: list[str] | None = None,
                           ) -> list[dict]:
        """Encode un lot en gardant par phrase la même règle de repli que `encoder_texte`.

        Retourne pour chaque phrase un dict `{"preds", "voie", "raison", "compact",
        "parse_ok", "neurale_exacte"}` — pratique pour les mesures ; ne lève pas sur un
        refus classique (alors `preds=[]`, `voie="classique"`, `raison` le précise).
        """
        n = len(textes)
        if source_ids is None:
            source_ids = ["s0"] * n
        if len(source_ids) != n:
            raise ValueError("source_ids et textes n'ont pas la même longueur")
        source_ids = [_source_id_valide(s) for s in source_ids]
        resultats: list[dict | None] = [None] * n
        valides: list[int] = []
        for i, t in enumerate(textes):
            self.compteurs["appels"] += 1
            if isinstance(t, str) and t.strip():
                valides.append(i)
            else:
                self.compteurs["replis"] += 1
                self._journaliser("classique", "surface vide", source_ids[i])
                try:
                    preds = self._classique.encoder_texte(t, source_ids[i])
                    self.compteurs["classique"] += 1
                    resultats[i] = {"preds": preds, "voie": "classique",
                                    "raison": "surface vide", "compact": None,
                                    "parse_ok": False}
                except Exception as exc:
                    self.compteurs["refus_classique"] += 1
                    resultats[i] = {"preds": [], "voie": "classique",
                                    "raison": f"refus classique : {exc}",
                                    "compact": None, "parse_ok": False, "refus": True}

        if valides:
            if self.charger():
                try:
                    compacts = self._generer_compacts([textes[i] for i in valides])
                except Exception as exc:
                    compacts = [None] * len(valides)
                    erreur_generation = f"génération en échec : {type(exc).__name__}: {exc}"
                    code_generation = "echecs_generation"
                else:
                    erreur_generation = None
                    code_generation = None
            else:
                compacts = [None] * len(valides)
                erreur_generation = f"modèle neural indisponible ({self.raison_degrade})"
                code_generation = None

            for j, i in enumerate(valides):
                texte, sid = textes[i], source_ids[i]
                if erreur_generation is not None:
                    compact = None
                    raison, code = erreur_generation, code_generation
                else:
                    compact = compacts[j]
                    if not isinstance(compact, str) or not compact.strip():
                        raison, code = "sortie neurale vide", "echecs_vides"
                    else:
                        try:
                            preds = occurrences_depuis_compact(
                                compact, texte, source_id=sid, langue=self.langue,
                                degre=self.degre, version=self.version)
                        except SortieNeuraleVide:
                            raison, code = "sortie neurale vide", "echecs_vides"
                        except AucunePredicationValide:
                            raison = f"aucune prédication valide : {compact.strip()[:120]}"
                            code = "echecs_predications_vides"
                        except SortieNeuraleMalformee as exc:
                            raison, code = f"sortie neurale malformée : {exc}", "echecs_parse"
                        except Exception as exc:
                            raison = f"sortie neurale illisible : {type(exc).__name__}: {exc}"
                            code = "echecs_parse"
                        else:
                            self.compteurs["neurale"] += 1
                            self._journaliser("neurale", None, sid)
                            resultats[i] = {
                                "preds": preds, "voie": "neurale", "raison": None,
                                "compact": compact if isinstance(compact, str) else "",
                                "parse_ok": True,
                            }
                            continue
                # repli classique pour cette phrase
                self.compteurs["replis"] += 1
                if code:
                    self.compteurs[code] += 1
                self._journaliser("classique", raison, sid)
                try:
                    preds = self._classique.encoder_texte(texte, sid)
                except Exception as exc:
                    self.compteurs["refus_classique"] += 1
                    resultats[i] = {"preds": [], "voie": "classique",
                                    "raison": f"{raison} ; refus classique : {exc}",
                                    "compact": compact if isinstance(compact, str) else "",
                                    "parse_ok": False, "refus": True}
                else:
                    self.compteurs["classique"] += 1
                    resultats[i] = {
                        "preds": preds, "voie": "classique", "raison": raison,
                        "compact": compact if isinstance(compact, str) else "",
                        "parse_ok": False,
                    }
        return [r for r in resultats if r is not None]

    def requete_texte(self, texte: str) -> dict:
        """Les questions naturelles restent au classique (4 gabarits N1Surface)."""
        return self._classique.requete_texte(texte)

    def decoder(self, corps_list: list[dict]) -> str:
        """Le décodeur de surface reste celui de N1Surface (notation canonique)."""
        return self._classique.decoder(corps_list)

    def lire_canonique(self, surface: str) -> list[dict]:
        return self._classique.lire_canonique(surface)

    def empreinte(self, preds: list[dict]) -> str:
        return self._classique.empreinte(preds)

    def statistiques(self) -> dict:
        return {
            "chemin_modele": self.chemin_modele,
            "device": self.device,
            "langue": self.langue,
            "max_octets": self.max_octets,
            "mode_degrade": self.mode_degrade,
            "raison_degrade": self.raison_degrade,
            "est_charge": self.est_charge,
            "derniere_voie": self.derniere_voie,
            "derniere_raison": self.derniere_raison,
            "compteurs": dict(self.compteurs),
            "journal_taille": len(self.journal),
        }


# --------------------------------------------------------------------------- branchement

def construire_modele(chemin_modele: str | pathlib.Path | None = None,
                      device: str = "cpu", n1: N1Surface | None = None,
                      **kwargs) -> ModeleNatif3Niveaux:
    """Construit un `ModeleNatif3Niveaux` sans changer le défaut.

    - `chemin_modele is None` et `n1 is None` : modèle par défaut (`N1Surface()`), inchangé ;
    - `n1` fourni : modèle branché sur ce N1 (ex. faux N1 de test ou `N1Neural`) ;
    - `chemin_modele` fourni : modèle branché sur `N1Neural(chemin_modele, device=device)`
      (mode dégradé classique explicite si le checkpoint est absent/illisible).
    """
    if n1 is not None:
        return ModeleNatif3Niveaux(n1=n1)
    if chemin_modele is None:
        return ModeleNatif3Niveaux()
    adaptateur = N1Neural(chemin_modele, device=device, **kwargs)
    return ModeleNatif3Niveaux(n1=adaptateur)


# --------------------------------------------------------------------------- CLI démo

def _demo(args) -> dict:
    adaptateur = N1Neural(args.modele, device=args.device, langue=args.langue,
                          max_octets=args.max_octets, lot=args.lot)
    modele = ModeleNatif3Niveaux(n1=adaptateur)
    phrases = list(args.phrase or [
        "Le chat dort sur le toit.",
        "Le chien mange la souris.",
        "Le toit est sur la maison.",
    ])
    resultats = []
    for i, texte in enumerate(phrases):
        sid = f"demo{i}"
        occ = modele.ingerer(texte, sid)
        resultats.append({
            "source_id": sid,
            "texte": texte,
            "voie": adaptateur.derniere_voie,
            "raison": adaptateur.derniere_raison,
            "predications": [o["corps"] for o in occ],
            "contexte": occ[0]["contexte"] if occ else None,
        })
    sortie = {"statistiques": adaptateur.statistiques(), "phrases": resultats}
    print(json.dumps(sortie, ensure_ascii=False, indent=1))
    if args.json:
        p = pathlib.Path(args.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(sortie, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return sortie


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--modele", default=None, help="checkpoint q28 (.pt) ; absent = mode dégradé")
    ap.add_argument("--device", default="cpu", help="cpu ou cuda (défaut cpu)")
    ap.add_argument("--langue", default="fr")
    ap.add_argument("--max-octets", type=int, default=MAX_OCTETS_DEFAUT)
    ap.add_argument("--lot", type=int, default=LOT_DEFAUT)
    ap.add_argument("--phrase", action="append", default=None)
    ap.add_argument("--json", default=None)
    _demo(ap.parse_args())


if __name__ == "__main__":
    main()
