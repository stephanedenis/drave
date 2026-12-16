#!/usr/bin/env python3
"""test_fuzz_machine_interaction_v2.py — A275 : fuzz déterministe de la machine I03.

Génère 300 séquences pseudo-aléatoires (graine 20261216), de longueur 0 à 25,
sur les cinq types d'événements, avec surfaces valides/invalides/ambiguës/vides/
JSON cassé, identifiants de nœuds aléatoires et budgets max_noeuds 1..8. Rejoue
chaque séquence via l'API réelle de tools.interactions.interaction (I.Session et
I.rejouer) et vérifie : aucune exception, enveloppes et refus nommés, graphe sans
nœud orphelin, empreintes cohérentes, budget respecté, terminaison explicite,
déterminisme de deux rejeux. Contrôles négatif (séquences vides/invalides) et
positif (demande -> confirmation/choix -> settled).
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

from tools.interactions import actions as A  # noqa: E402
from tools.interactions import interaction as I  # noqa: E402

SEED = 20261216
NB_SEQUENCES = 300
MIN_EVENEMENTS = 0
MAX_EVENEMENTS = 25
STATUTS_CONNUS = frozenset(I.STATUTS)
STATUTS_TERMINAUX = frozenset(("interrompu", "epuise"))
# Ces deux refus créent bien un nouvel état (contrat attesté par test_interaction.py).
REFUS_AVEC_TRANSITION = frozenset(("BUDGET_DEPASSE", "CONFIRMATION_REFUSEE"))
REFUS_SUR_ARRET = frozenset(("SESSION_ARRETEE", "BUDGET_DEPASSE"))

FORMATS_VALIDES = ("commande-console", "requete-http", "evenement-ui")
FORMATS_INVALIDES = ("format-inconnu", "", "json", "action-json", "evenement-ui")

SURFACES_INVALIDES = (
    "voler case:0", "surface inconnue", "jouer", "manger case:1",
    "jouer case:abc", "jouer case:9", "traduire bonjour", "calculer formule:",
    "inconnu", "jouer case:-1", "Jouer case:4",
)
SURFACES_CALCUL = ("calculer formule:1/2", "calculer formule:1/2+1/3")
SURFACES_TRADUCTION = (
    "traduire texte de=fr vers=en texte='Le chat dort.'",
    "traduire texte de=fr vers=en texte='Bonjour'",
)
JSON_CASSES = (
    "{", '{"verbe":"jouer",', '{"verbe":}', '{"verbe":"jouer"',
    '{"evenement":', '{"verbe": "jouer", }', "[1, 2,", "verbe jouer",
)

CATEGORIES_DEMANDE = (
    ["valide"] * 4
    + ["invalide"] * 3
    + ["ambigu"] * 2
    + ["vide"] * 2
    + ["json_casse"] * 2
    + ["malformee"] * 2
)


def _candidats_valides():
    """Enveloppes d'action valides pour fabriquer clarifications/confirmations."""
    return (
        A.interpreter("jouer case:4", "commande-console"),
        A.interpreter("calculer formule:1/2", "commande-console"),
        A.interpreter("traduire texte de=fr vers=en texte='Le chat dort.'",
                      "commande-console"),
    )


def _id_noeud_valide(rng) -> int:
    """Identifiant de nœud de grille valide (0..8), tiré au hasard."""
    return rng.randint(0, 8)


def _surface_valide(rng):
    """Tire une surface/format valides, avec un id de nœud aléatoire."""
    mode = rng.randrange(5)
    if mode == 0:
        return (f"jouer case:{_id_noeud_valide(rng)}", "commande-console")
    if mode == 1:
        return (rng.choice(SURFACES_CALCUL), "commande-console")
    if mode == 2:
        return (rng.choice(SURFACES_TRADUCTION), "commande-console")
    if mode == 3:
        return (json.dumps({"verbe": "jouer",
                            "cible": f"case:{_id_noeud_valide(rng)}"},
                           ensure_ascii=False), "requete-http")
    return (json.dumps({"evenement": "action", "verbe": "jouer",
                        "cible": f"case:{_id_noeud_valide(rng)}"},
                       ensure_ascii=False), "evenement-ui")


def _evenement_demande(rng, candidats):
    """Tire une demande : surface valide, invalide, ambiguë, vide ou JSON cassé."""
    categorie = rng.choice(CATEGORIES_DEMANDE)
    if categorie == "valide":
        surface, fmt = _surface_valide(rng)
        return {"type": "demande", "surface": surface, "format": fmt}
    if categorie == "invalide":
        if rng.randrange(2) == 0:
            surface = rng.choice(SURFACES_INVALIDES)
            fmt = "commande-console"
        else:
            surface, _ = _surface_valide(rng)
            fmt = rng.choice(FORMATS_INVALIDES)
        return {"type": "demande", "surface": surface, "format": fmt}
    if categorie == "ambigu":
        # Deux actions distinctes (ou parfois dupliquées) -> clarification ou dédoublonnage.
        if rng.randrange(4) == 0:
            action = copy.deepcopy(rng.choice(candidats))
            choix = [action, copy.deepcopy(action)]
        else:
            a, b = rng.sample(candidats, 2)
            choix = [copy.deepcopy(a), copy.deepcopy(b)]
            if rng.randrange(2) == 0:
                choix.reverse()
        return {"type": "demande", "candidats": choix}
    if categorie == "vide":
        mode = rng.randrange(4)
        if mode == 0:
            return {"type": "demande", "surface": "", "format": "commande-console"}
        if mode == 1:
            return {"type": "demande", "surface": "", "format": ""}
        if mode == 2:
            return {"type": "demande"}
        return {"type": "demande", "surface": None, "format": "commande-console"}
    if categorie == "json_casse":
        surface = rng.choice(JSON_CASSES)
        fmt = rng.choice(("requete-http", "evenement-ui", "commande-console"))
        return {"type": "demande", "surface": surface, "format": fmt}
    # malformee : candidats invalides / structures inattendues
    mode = rng.randrange(5)
    if mode == 0:
        return {"type": "demande", "candidats": []}
    if mode == 1:
        return {"type": "demande", "candidats": "pas une liste"}
    if mode == 2:
        return {"type": "demande", "candidats": [{"ok": False}]}
    if mode == 3:
        return {"type": "demande",
                "candidats": [copy.deepcopy(candidats[0]), "pas une enveloppe"]}
    return {"type": "demande", "candidats": [{"ok": True}]}


def _id_choix_aleatoire(rng):
    """Identifiant de nœud/candidat aléatoire (valide, inconnu, vide ou non-str)."""
    mode = rng.randrange(6)
    if mode == 0:
        return rng.choice(("c1", "c2", "c3"))
    if mode == 1:
        return f"c{rng.randint(0, 9)}"
    if mode == 2:
        return rng.choice(("", "noeud-aleatoire", "s1", "c1 "))
    if mode == 3:
        return None
    if mode == 4:
        return rng.choice((42, True, 0, 3.14))
    # clé choix absente
    return "__ABSENT__"


def _evenement_aleatoire(rng, candidats):
    """Tire un événement parmi les cinq types, plus quelques formes invalides."""
    tirage = rng.randrange(100)
    if tirage < 38:
        return _evenement_demande(rng, candidats)
    if tirage < 55:
        choix = _id_choix_aleatoire(rng)
        if choix == "__ABSENT__":
            return {"type": "choix"}
        return {"type": "choix", "choix": choix}
    if tirage < 72:
        mode = rng.randrange(5)
        if mode == 0:
            return {"type": "confirmation", "confirme": True}
        if mode == 1:
            return {"type": "confirmation", "confirme": False}
        if mode == 2:
            return {"type": "confirmation",
                    "confirme": rng.choice(("oui", 1, None, 0))}
        if mode == 3:
            return {"type": "confirmation"}
        return {"type": "confirmation", "confirme": rng.choice((True, False))}
    if tirage < 82:
        return {"type": "interruption"}
    if tirage < 95:
        return {"type": "annulation"}
    # événements invalides : type inconnu, clé inconnue ou champ type absent
    mode = rng.randrange(3)
    if mode == 0:
        return {"type": rng.choice(("manger", "danser", "", "Demande", "inconnu"))}
    if mode == 1:
        base = copy.deepcopy(rng.choice((
            {"type": "demande", "surface": "jouer case:4", "format": "commande-console"},
            {"type": "choix", "choix": "c1"},
            {"type": "confirmation", "confirme": True},
            {"type": "interruption"},
            {"type": "annulation"},
        )))
        base[rng.choice(("extra", "inconnu", "surface"))] = rng.choice((1, "x", None))
        return base
    return rng.choice((
        {},
        {"surface": "jouer case:4", "format": "commande-console"},
        {"confirme": True},
        {"choix": "c1"},
        "pas un objet",
        None,
        42,
    ))


def _generer_sequences():
    """Génère les 300 séquences déterministes avec random.Random(SEED)."""
    rng = random.Random(SEED)
    candidats = _candidats_valides()
    sequences = []
    for index in range(NB_SEQUENCES):
        if index < 8:
            max_noeuds = index + 1  # couvre les budgets 1..8
        else:
            max_noeuds = rng.randint(1, 8)
        if index == 0:
            taille = 0
        elif index == 1:
            taille = MAX_EVENEMENTS
        else:
            taille = rng.randint(MIN_EVENEMENTS, MAX_EVENEMENTS)
        evenements = [_evenement_aleatoire(rng, candidats) for _ in range(taille)]
        sequences.append((max_noeuds, evenements))
    return sequences


def _contexte(seq_index, max_noeuds, position, evenement=None, *, initial=False):
    base = (f"seed={SEED} séquence={seq_index} max_noeuds={max_noeuds} "
            f"position={position}")
    if initial:
        return base + " (état initial)"
    if evenement is None:
        return base
    return base + " événement=" + json.dumps(
        evenement, ensure_ascii=False, sort_keys=True, default=str)


def _canon(reponses):
    return json.dumps(reponses, ensure_ascii=False, sort_keys=True, default=str)


def _premiere_difference(a, b):
    for i in range(max(len(a), len(b))):
        if i >= len(a) or i >= len(b) or _canon(a[i]) != _canon(b[i]):
            return i + 1
    return None


class _Violations:
    """Collecte les violations par type, avec le premier exemple détaillé."""

    def __init__(self, libelle=""):
        self.libelle = libelle
        self._par_type = {}
        self.total = 0

    def ajouter(self, genre, message):
        self.total += 1
        if genre not in self._par_type:
            self._par_type[genre] = [0, message]
        self._par_type[genre][0] += 1

    def resume(self):
        entete = f"{self.total} violation(s)"
        if self.libelle:
            entete += f" — {self.libelle}"
        lignes = [entete + " :"]
        for genre, (nombre, premier) in self._par_type.items():
            lignes.append(f"  - {genre} ({nombre} occurrence(s)) : {premier}")
        return "\n".join(lignes)


class TestFuzzMachineInteractionV2(unittest.TestCase):
    def _verifier_graphe(self, session, max_noeuds, contexte, violations):
        """Vérifie le graphe : parents existants, budget, statuts, empreintes."""
        etats = session._etats
        ids = [etat["id"] for etat in etats.values()]
        if len(ids) != len(set(ids)) or any(
                cle != etat["id"] for cle, etat in etats.items()):
            violations.ajouter(
                "id_unique",
                f"{contexte} : ids={ids!r} clés={sorted(etats)!r}",
            )
        racines = [etat for etat in etats.values() if etat["parent"] is None]
        if len(racines) != 1:
            violations.ajouter(
                "parent_racine",
                f"{contexte} : attendu une seule racine sans parent, obtenu "
                f"{[etat['id'] for etat in racines]!r}",
            )
        for etat in etats.values():
            parent = etat["parent"]
            if parent is not None and parent not in etats:
                violations.ajouter(
                    "parent_existant",
                    f"{contexte} : état={etat['id']!r} parent={parent!r} "
                    f"absent du graphe {sorted(etats)!r}",
                )
            elif parent is not None and parent == etat["id"]:
                violations.ajouter(
                    "parent_distinct",
                    f"{contexte} : état={etat['id']!r} est son propre parent",
                )
            if etat["statut"] not in STATUTS_CONNUS:
                violations.ajouter(
                    "statut_connu",
                    f"{contexte} : état={etat['id']!r} statut={etat['statut']!r} "
                    f"attendu dans {sorted(STATUTS_CONNUS)!r}",
                )
            empreinte = etat.get("empreinte")
            if not isinstance(empreinte, str) or not empreinte:
                violations.ajouter(
                    "empreinte_non_vide",
                    f"{contexte} : état={etat['id']!r} empreinte={empreinte!r}",
                )
            elif empreinte != I.empreinte_etat(etat.get("candidats", [])):
                violations.ajouter(
                    "empreinte_coherente",
                    f"{contexte} : état={etat['id']!r} empreinte={empreinte!r} "
                    f"!= empreinte_etat(candidats)="
                    f"{I.empreinte_etat(etat.get('candidats', []))!r}",
                )
            for cand in etat.get("candidats", []):
                if not isinstance(cand, dict) or not isinstance(
                        cand.get("empreinte"), str) or not cand["empreinte"]:
                    violations.ajouter(
                        "empreinte_candidat",
                        f"{contexte} : état={etat['id']!r} candidat={cand!r}",
                    )
            budget = etat.get("budget")
            max_budget = budget.get("max") if isinstance(budget, dict) else None
            noeuds = budget.get("noeuds") if isinstance(budget, dict) else None
            if max_budget != max_noeuds:
                violations.ajouter(
                    "budget_max",
                    f"{contexte} : état={etat['id']!r} budget.max={max_budget!r} "
                    f"max_noeuds={max_noeuds}",
                )
            if (not isinstance(noeuds, int) or noeuds < 0
                    or noeuds > max_noeuds):
                violations.ajouter(
                    "budget_noeuds",
                    f"{contexte} : état={etat['id']!r} statut={etat['statut']!r} "
                    f"budget.noeuds={noeuds!r} max_noeuds={max_noeuds} "
                    f"(attendu 0 <= noeuds <= {max_noeuds})",
                )
        courant = session.courant()
        if courant["id"] not in etats:
            violations.ajouter(
                "courant_existant",
                f"{contexte} : courant={courant['id']!r} absent de {sorted(etats)!r}",
            )

    def _verifier_enveloppe(self, reponse, contexte, violations):
        if not isinstance(reponse, dict):
            violations.ajouter(
                "enveloppe_dict",
                f"{contexte} : attendu dict, obtenu {type(reponse).__name__}",
            )
            return
        if reponse.get("schema") != "drave.interaction":
            violations.ajouter(
                "schema",
                f"{contexte} : attendu='drave.interaction' "
                f"obtenu={reponse.get('schema')!r}",
            )
        if not isinstance(reponse.get("ok"), bool):
            violations.ajouter(
                "ok_booleen",
                f"{contexte} : attendu bool obtenu={reponse.get('ok')!r}",
            )
        etat = reponse.get("etat")
        if not isinstance(etat, dict):
            violations.ajouter(
                "etat_dict",
                f"{contexte} : attendu dict obtenu={etat!r}",
            )
            return
        if etat.get("statut") not in STATUTS_CONNUS:
            violations.ajouter(
                "etat_statut_connu",
                f"{contexte} : statut={etat.get('statut')!r} attendu dans "
                f"{sorted(STATUTS_CONNUS)!r}",
            )
        if reponse.get("ok") is False:
            refus = reponse.get("refus")
            if not isinstance(refus, dict):
                violations.ajouter(
                    "refus_nomme",
                    f"{contexte} : attendu dict avec code et message, obtenu={refus!r}",
                )
            else:
                code = refus.get("code")
                message = refus.get("message")
                if (not isinstance(code, str) or not code
                        or not isinstance(message, str) or not message):
                    violations.ajouter(
                        "refus_nomme",
                        f"{contexte} : attendu code et message non vides, "
                        f"obtenu={refus!r}",
                    )

    def _verifier_transition(self, session, reponse, avant, evenement,
                             contexte, violations):
        etat = reponse["etat"]
        if reponse.get("ok") is False:
            refus = reponse.get("refus")
            code = refus.get("code") if isinstance(refus, dict) else None
            if code not in REFUS_AVEC_TRANSITION:
                if (etat.get("empreinte") != avant["empreinte"]
                        or etat.get("id") != avant["id"]):
                    violations.ajouter(
                        "empreinte_sans_transition",
                        f"{contexte} : refus={code!r} avant=(id={avant['id']!r}, "
                        f"empreinte={avant['empreinte']!r}) obtenu=(id={etat.get('id')!r}, "
                        f"empreinte={etat.get('empreinte')!r}) ; attendu état et "
                        f"empreinte inchangés",
                    )
                courant = session.courant()
                if (courant["empreinte"] != avant["empreinte"]
                        or courant["id"] != avant["id"]):
                    violations.ajouter(
                        "courant_sans_transition",
                        f"{contexte} : refus={code!r} état courant modifié : "
                        f"avant=(id={avant['id']!r}, empreinte={avant['empreinte']!r}) "
                        f"obtenu=(id={courant['id']!r}, "
                        f"empreinte={courant['empreinte']!r})",
                    )
            if code == "BUDGET_DEPASSE":
                if etat.get("statut") != "epuise":
                    violations.ajouter(
                        "terminaison_epuise",
                        f"{contexte} : BUDGET_DEPASSE attendu statut='epuise', "
                        f"obtenu={etat.get('statut')!r}",
                    )
            if code == "SESSION_ARRETEE" and avant["statut"] not in STATUTS_TERMINAUX:
                violations.ajouter(
                    "refus_arret_sans_arret",
                    f"{contexte} : SESSION_ARRETEE sur statut avant="
                    f"{avant['statut']!r}",
                )
        if avant["statut"] in STATUTS_TERMINAUX and not (
                isinstance(evenement, dict)
                and evenement.get("type") == "annulation"):
            if reponse.get("ok") is True:
                violations.ajouter(
                    "terminal_repart",
                    f"{contexte} : état terminal {avant['statut']!r} avant "
                    f"l'événement, obtenu ok=True etat.statut="
                    f"{etat.get('statut')!r}",
                )
            type_connu = (
                isinstance(evenement, dict)
                and evenement.get("type") in I.TYPES_EVENEMENT
                and set(evenement) <= I.CLES_EVENEMENT[evenement["type"]]
            )
            if type_connu:
                refus = reponse.get("refus")
                code = refus.get("code") if isinstance(refus, dict) else None
                if code not in REFUS_SUR_ARRET:
                    violations.ajouter(
                        "terminal_refus",
                        f"{contexte} : état terminal {avant['statut']!r} avant "
                        f"l'événement, attendu refus dans {sorted(REFUS_SUR_ARRET)}, "
                        f"obtenu {code!r}",
                    )
        if (isinstance(evenement, dict) and evenement.get("type") == "interruption"
                and set(evenement) == {"type"} and reponse.get("ok") is True
                and avant["statut"] not in STATUTS_TERMINAUX
                and etat.get("statut") != "interrompu"):
            violations.ajouter(
                "terminaison_interruption",
                f"{contexte} : interruption acceptée attendue statut='interrompu', "
                f"obtenu={etat.get('statut')!r}",
            )

    def _executer_sequence(self, sequence, max_noeuds, seq_index, violations,
                           stats):
        session = I.Session(max_noeuds=max_noeuds)
        self._verifier_graphe(
            session, max_noeuds,
            _contexte(seq_index, max_noeuds, 0, initial=True), violations)
        reponses = []
        for position, evenement in enumerate(sequence, 1):
            avant = session.courant()
            contexte = _contexte(seq_index, max_noeuds, position, evenement)
            stats["transitions"] += 1
            try:
                reponse = session.evenement(copy.deepcopy(evenement))
            except Exception as exc:  # noqa: BLE001
                violations.ajouter(
                    "exception",
                    f"{contexte} : attendu aucune exception, obtenu "
                    f"{type(exc).__name__}: {exc}",
                )
                break
            reponses.append(reponse)
            self._verifier_enveloppe(reponse, contexte, violations)
            if isinstance(reponse, dict) and isinstance(reponse.get("etat"), dict):
                self._verifier_transition(
                    session, reponse, avant, evenement, contexte, violations)
                stats["statuts"][reponse["etat"].get("statut")] = (
                    stats["statuts"].get(reponse["etat"].get("statut"), 0) + 1)
                if reponse.get("ok") is False:
                    refus = reponse.get("refus")
                    code = refus.get("code") if isinstance(refus, dict) else None
                    stats["refus"][code] = stats["refus"].get(code, 0) + 1
            self._verifier_graphe(session, max_noeuds, contexte, violations)
            if isinstance(reponse, dict) and isinstance(reponse.get("etat"), dict):
                courant = session.courant()
                if reponse["etat"] != courant:
                    violations.ajouter(
                        "etat_reponse_courant",
                        f"{contexte} : reponse.etat={reponse['etat']!r} "
                        f"courant={courant!r}",
                    )
        stats["statuts"][session.courant().get("statut")] = (
            stats["statuts"].get(session.courant().get("statut"), 0) + 1)
        return reponses

    def _rejouer(self, sequence, max_noeuds, contexte, violations):
        """Rejoue via l'API réelle I.rejouer, en attestant l'absence d'exception."""
        try:
            return I.rejouer(copy.deepcopy(sequence), max_noeuds=max_noeuds)
        except Exception as exc:  # noqa: BLE001
            violations.ajouter(
                "exception_rejouer",
                f"{contexte} : attendu aucune exception de I.rejouer, obtenu "
                f"{type(exc).__name__}: {exc}",
            )
            return None

    def test_fuzz_aleatoire_300_sequences(self):
        sequences = _generer_sequences()
        self.assertEqual(len(sequences), NB_SEQUENCES)
        budgets = {max_noeuds for max_noeuds, _ in sequences}
        self.assertEqual(budgets, set(range(1, 9)))
        longueurs = [len(evenements) for _, evenements in sequences]
        self.assertIn(0, longueurs)
        self.assertIn(MAX_EVENEMENTS, longueurs)
        for taille in longueurs:
            self.assertGreaterEqual(taille, MIN_EVENEMENTS)
            self.assertLessEqual(taille, MAX_EVENEMENTS)

        stats = {"transitions": 0, "statuts": {}, "refus": {}}
        violations = _Violations(f"{NB_SEQUENCES} séquences, seed={SEED}")
        for seq_index, (max_noeuds, sequence) in enumerate(sequences):
            reponses = self._executer_sequence(
                sequence, max_noeuds, seq_index, violations, stats)
            rejeu1 = self._rejouer(
                sequence, max_noeuds,
                _contexte(seq_index, max_noeuds, 0), violations)
            rejeu2 = self._rejouer(
                sequence, max_noeuds,
                _contexte(seq_index, max_noeuds, 0), violations)
            if rejeu1 is None or rejeu2 is None:
                continue
            canon0, canon1, canon2 = (
                _canon(reponses), _canon(rejeu1), _canon(rejeu2))
            if canon0 != canon1 or canon1 != canon2:
                position = _premiere_difference(reponses, rejeu1)
                if position is None:
                    position = _premiere_difference(rejeu1, rejeu2)
                violations.ajouter(
                    "determinisme",
                    f"{_contexte(seq_index, max_noeuds, position)} : attendu "
                    f"réponses canoniques identiques, obtenu "
                    f"canon(original)!=canon(rejeu1)={canon0 != canon1}, "
                    f"canon(rejeu1)!=canon(rejeu2)={canon1 != canon2}",
                )
        if violations.total:
            self.fail(violations.resume())
        # Couverture : les états terminaux explicites et les refus nommés sont atteints.
        for statut in ("settled", "confirmation", "clarification", "interrompu",
                       "epuise", "ouvert"):
            self.assertGreater(
                stats["statuts"].get(statut, 0), 0,
                f"statut jamais atteint : {statut!r} (stats={stats['statuts']!r})")
        for code in ("EVENEMENT_INCONNU", "EVENEMENT_INVALIDE",
                     "CONFIRMATION_SANS_ATTENTE", "CHOIX_SANS_ATTENTE",
                     "RIEN_A_ANNULER", "BUDGET_DEPASSE", "SESSION_ARRETEE",
                     "CONFIRMATION_REFUSEE"):
            self.assertGreater(
                stats["refus"].get(code, 0), 0,
                f"refus jamais atteint : {code!r} (stats={stats['refus']!r})")

    def test_controle_negatif_sequences_vides_et_invalides(self):
        # Séquence vide : aucun événement, aucune exception, état racine explicite.
        self.assertEqual(I.rejouer([], max_noeuds=3), [])
        self.assertEqual(I.rejouer([], max_noeuds=1), [])
        session = I.Session(max_noeuds=3)
        self.assertEqual(session.courant()["statut"], "ouvert")
        self.assertEqual(session.courant()["parent"], None)
        self.assertEqual(session.courant()["budget"],
                         {"noeuds": 0, "max": 3})

        # Séquence invalide (un événement) : refus nommé, jamais d'exception.
        cas = (
            ({"type": "manger"}, "EVENEMENT_INCONNU"),
            ({"surface": "jouer case:4", "format": "commande-console"},
             "EVENEMENT_INVALIDE"),
            ({}, "EVENEMENT_INVALIDE"),
            ({"type": "confirmation", "confirme": True},
             "CONFIRMATION_SANS_ATTENTE"),
            ({"type": "choix", "choix": "c1"}, "CHOIX_SANS_ATTENTE"),
            ({"type": "annulation"}, "RIEN_A_ANNULER"),
            ({"type": "interruption", "extra": 1}, "EVENEMENT_INVALIDE"),
            ({"type": "demande", "surface": "voler case:0",
              "format": "commande-console"}, "ACTION_INCONNUE"),
            ({"type": "demande", "surface": "", "format": "commande-console"},
             "FORMAT_ILLISIBLE"),
            ({"type": "demande", "surface": '{"verbe":',
              "format": "requete-http"}, "FORMAT_ILLISIBLE"),
            ({"type": "demande", "surface": "jouer case:4",
              "format": "action-json"}, "FORMAT_ACTION_INCONNU"),
            ({"type": "demande", "candidats": []}, "CANDIDAT_INVALIDE"),
            ({"type": "demande"}, "EVENEMENT_INVALIDE"),
            ("pas un objet", "EVENEMENT_INVALIDE"),
            (None, "EVENEMENT_INVALIDE"),
        )
        for evenement, code_attendu in cas:
            with self.subTest(evenement=evenement):
                try:
                    reponses = I.rejouer([evenement], max_noeuds=2)
                except Exception as exc:  # noqa: BLE001
                    self.fail(f"I.rejouer a levé {type(exc).__name__}: {exc} "
                              f"pour {evenement!r}")
                self.assertEqual(len(reponses), 1)
                reponse = reponses[0]
                self.assertEqual(reponse.get("schema"), "drave.interaction")
                self.assertIs(reponse.get("ok"), False, reponse)
                refus = reponse.get("refus")
                self.assertIsInstance(refus, dict, reponse)
                self.assertEqual(refus.get("code"), code_attendu, reponse)
                self.assertIsInstance(refus.get("message"), str)
                self.assertTrue(refus["message"])

        # Séquence invalide (plusieurs événements) : refus nommés sans exception.
        sequence_invalide = [
            {"type": "demande", "surface": "jouer case:4",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": True},  # sans attente
            {"type": "inconnu"},
            None,
        ]
        reponses = I.rejouer(sequence_invalide, max_noeuds=4)
        self.assertEqual(len(reponses), 4)
        self.assertIs(reponses[0]["ok"], True)
        self.assertEqual(reponses[0]["etat"]["statut"], "settled")
        self.assertIs(reponses[1]["ok"], False)
        self.assertEqual(reponses[1]["refus"]["code"],
                         "CONFIRMATION_SANS_ATTENTE")
        self.assertIs(reponses[2]["ok"], False)
        self.assertEqual(reponses[2]["refus"]["code"], "EVENEMENT_INCONNU")
        self.assertIs(reponses[3]["ok"], False)
        self.assertEqual(reponses[3]["refus"]["code"], "EVENEMENT_INVALIDE")

    def test_controle_positif_sequence_nominale(self):
        # demande -> confirmation -> settled
        sequence_confirmation = [
            {"type": "demande",
             "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": True},
        ]
        reponses = I.rejouer(sequence_confirmation, max_noeuds=4)
        self.assertEqual(len(reponses), 2)
        self.assertIs(reponses[0]["ok"], True, reponses[0])
        self.assertEqual(reponses[0]["etat"]["statut"], "confirmation")
        self.assertTrue(reponses[0].get("confirmation"))
        self.assertIs(reponses[1]["ok"], True, reponses[1])
        self.assertEqual(reponses[1]["etat"]["statut"], "settled")
        self.assertTrue(reponses[1].get("action"))

        # demande ambiguë -> choix -> settled
        candidats = _candidats_valides()
        sequence_choix = [
            {"type": "demande",
             "candidats": [copy.deepcopy(candidats[0]),
                           copy.deepcopy(candidats[1])]},
            {"type": "choix", "choix": "c1"},
        ]
        reponses = I.rejouer(sequence_choix, max_noeuds=4)
        self.assertEqual(len(reponses), 2)
        self.assertIs(reponses[0]["ok"], True, reponses[0])
        self.assertEqual(reponses[0]["etat"]["statut"], "clarification")
        self.assertTrue(reponses[0].get("clarification"))
        self.assertIs(reponses[1]["ok"], True, reponses[1])
        self.assertEqual(reponses[1]["etat"]["statut"], "settled")
        self.assertTrue(reponses[1].get("action"))

        # demande simple -> settled direct, et déterminisme du rejeu nominal
        sequence_simple = [
            {"type": "demande", "surface": "jouer case:4",
             "format": "commande-console"},
        ]
        rejeu1 = I.rejouer(sequence_simple, max_noeuds=2)
        rejeu2 = I.rejouer(sequence_simple, max_noeuds=2)
        self.assertEqual(_canon(rejeu1), _canon(rejeu2))
        self.assertIs(rejeu1[0]["ok"], True)
        self.assertEqual(rejeu1[0]["etat"]["statut"], "settled")
        self.assertTrue(rejeu1[0].get("action"))
        self.assertEqual(rejeu1[0]["etat"]["parent"], "s1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
