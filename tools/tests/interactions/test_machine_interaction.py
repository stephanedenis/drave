#!/usr/bin/env python3
"""test_machine_interaction.py — A89 : machine à états aléatoire déterministe de I03.

Génère 60 séquences pseudo-aléatoires (graine 20261216) de 15 à 25 événements et
vérifie, à chaque transition, le contrat de Session.evenement : enveloppe, refus
nommés, graphe interne (parents, statuts, budget, empreintes, identifiants),
états terminaux, absence d'exception et déterminisme.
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
NB_SEQUENCES = 60
MIN_EVENEMENTS = 15
MAX_EVENEMENTS = 25
STATUTS_CONNUS = frozenset((
    "ouvert", "clarification", "confirmation", "settled", "interrompu", "epuise",
))
STATUTS_TERMINAUX = frozenset(("interrompu", "epuise"))
# Ces deux refus créent bien un nouvel état (contrat attesté par test_interaction.py).
REFUS_AVEC_TRANSITION = frozenset(("BUDGET_DEPASSE", "CONFIRMATION_REFUSEE"))
REFUS_SUR_ARRET = frozenset(("SESSION_ARRETEE", "BUDGET_DEPASSE"))

SURFACES_VALIDES = (
    "jouer case:4", "jouer case:0", "jouer case:1",
    "calculer formule:1/2", "calculer formule:1/2+1/3",
    "traduire texte de=fr vers=en texte='Le chat dort.'",
)
SURFACES_INVALIDES = (
    "voler case:0", "surface inconnue", "", "jouer", "manger case:1",
    "jouer case:abc", "traduire bonjour", "calculer formule:", "inconnu",
)
FORMATS_INVALIDES = ("format-inconnu", "", "requete-http", "evenement-ui")

CATEGORIES = (
    ["demande_valide"] * 3
    + ["demande_invalide"] * 2
    + ["candidats_valides"] * 2
    + ["candidats_invalides"]
    + ["choix_valide"]
    + ["choix_invalide"]
    + ["confirmation_valide"] * 2
    + ["confirmation_invalide"]
    + ["interruption"]
    + ["annulation"] * 2
    + ["type_inconnu"]
    + ["cle_inconnue"]
    + ["sans_type"]
)


def _candidats_valides():
    """Trois enveloppes d'action valides pour fabriquer clarifications/confirmations."""
    return (
        A.interpreter("jouer case:4", "commande-console"),
        A.interpreter("calculer formule:1/2", "commande-console"),
        A.interpreter("traduire texte de=fr vers=en texte='Le chat dort.'", "commande-console"),
    )


def _evenement_aleatoire(rng, candidats):
    """Tire un événement du mélange demandé (valide, invalide, choix, arrêt, etc.)."""
    categorie = rng.choice(CATEGORIES)
    if categorie == "demande_valide":
        return {"type": "demande", "surface": rng.choice(SURFACES_VALIDES),
                "format": "commande-console"}
    if categorie == "demande_invalide":
        mode = rng.randrange(3)
        if mode == 0:
            return {"type": "demande", "surface": rng.choice(SURFACES_INVALIDES),
                    "format": "commande-console"}
        if mode == 1:
            return {"type": "demande", "surface": rng.choice(SURFACES_VALIDES),
                    "format": rng.choice(FORMATS_INVALIDES)}
        return {"type": "demande"}
    if categorie == "candidats_valides":
        a, b, c = candidats
        choix = rng.choice(([a], [b], [c], [a, b], [b, a], [a, c], [c, a], [a, a]))
        return {"type": "demande", "candidats": copy.deepcopy(choix)}
    if categorie == "candidats_invalides":
        mode = rng.randrange(4)
        if mode == 0:
            return {"type": "demande", "candidats": []}
        if mode == 1:
            return {"type": "demande", "candidats": "pas une liste"}
        if mode == 2:
            return {"type": "demande", "candidats": [{"ok": False}]}
        return {"type": "demande",
                "candidats": [copy.deepcopy(candidats[0]), "pas une enveloppe"]}
    if categorie == "choix_valide":
        return {"type": "choix", "choix": rng.choice(("c1", "c2"))}
    if categorie == "choix_invalide":
        mode = rng.randrange(3)
        if mode == 0:
            return {"type": "choix", "choix": rng.choice(("c9", "", "c0"))}
        if mode == 1:
            return {"type": "choix", "choix": rng.choice((None, 42, True))}
        return {"type": "choix"}
    if categorie == "confirmation_valide":
        return {"type": "confirmation", "confirme": rng.choice((True, False))}
    if categorie == "confirmation_invalide":
        if rng.randrange(2) == 0:
            return {"type": "confirmation", "confirme": rng.choice(("oui", 1, None))}
        return {"type": "confirmation"}
    if categorie == "interruption":
        return {"type": "interruption"}
    if categorie == "annulation":
        return {"type": "annulation"}
    if categorie == "type_inconnu":
        return {"type": rng.choice(("manger", "danser", "", "Demande", "inconnu"))}
    if categorie == "cle_inconnue":
        base = rng.choice((
            {"type": "demande", "surface": "jouer case:4", "format": "commande-console"},
            {"type": "choix", "choix": "c1"},
            {"type": "confirmation", "confirme": True},
            {"type": "interruption"},
            {"type": "annulation"},
        ))
        base = copy.deepcopy(base)
        base["extra"] = rng.choice((1, "x", None))
        return base
    # sans_type
    return rng.choice((
        {},
        {"surface": "jouer case:4", "format": "commande-console"},
        {"confirme": True},
        {"choix": "c1"},
    ))


def _generer_sequences():
    """Génère les séquences déterministes avec random.Random(SEED)."""
    rng = random.Random(SEED)
    candidats = _candidats_valides()
    budgets = [3, 7, 20]
    while len(budgets) < NB_SEQUENCES:
        budgets.append(rng.choice((3, 7, 20, 50)))
    sequences = []
    for max_noeuds in budgets:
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
        evenement, ensure_ascii=False, sort_keys=True)


def _canon(reponses):
    return json.dumps(reponses, ensure_ascii=False, sort_keys=True)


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


class TestMachineInteraction(unittest.TestCase):
    def _verifier_graphe(self, session, max_noeuds, contexte, violations):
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
            if etat["parent"] is not None and etat["parent"] not in etats:
                violations.ajouter(
                    "parent_existant",
                    f"{contexte} : état={etat['id']!r} parent={etat['parent']!r} "
                    f"absent du graphe {sorted(etats)!r}",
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
            budget = etat.get("budget")
            noeuds = budget.get("noeuds") if isinstance(budget, dict) else None
            if not isinstance(noeuds, int) or noeuds > max_noeuds:
                violations.ajouter(
                    "budget_noeuds",
                    f"{contexte} : état={etat['id']!r} statut={etat['statut']!r} "
                    f"budget.noeuds={noeuds!r} max_noeuds={max_noeuds} "
                    f"(attendu <= {max_noeuds})",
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
        if not isinstance(reponse.get("etat"), dict):
            violations.ajouter(
                "etat_dict",
                f"{contexte} : attendu dict obtenu={reponse.get('etat')!r}",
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

    def _executer_sequence(self, sequence, max_noeuds, seq_index, violations):
        session = I.Session(max_noeuds=max_noeuds)
        self._verifier_graphe(
            session, max_noeuds,
            _contexte(seq_index, max_noeuds, 0, initial=True), violations)
        reponses = []
        for position, evenement in enumerate(sequence, 1):
            avant = session.courant()
            contexte = _contexte(seq_index, max_noeuds, position, evenement)
            try:
                reponse = session.evenement(evenement)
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
            self._verifier_graphe(session, max_noeuds, contexte, violations)
            if isinstance(reponse, dict) and isinstance(reponse.get("etat"), dict):
                courant = session.courant()
                if reponse["etat"] != courant:
                    violations.ajouter(
                        "etat_reponse_courant",
                        f"{contexte} : reponse.etat={reponse['etat']!r} "
                        f"courant={courant!r}",
                    )
        return reponses

    def _rejouer(self, sequence, max_noeuds):
        session = I.Session(max_noeuds=max_noeuds)
        reponses = []
        for evenement in copy.deepcopy(sequence):
            try:
                reponses.append(session.evenement(evenement))
            except Exception as exc:  # noqa: BLE001
                reponses.append({"exception": f"{type(exc).__name__}: {exc}"})
                break
        return reponses

    def test_machine_aleatoire(self):
        sequences = _generer_sequences()
        self.assertEqual(len(sequences), NB_SEQUENCES)
        budgets = {max_noeuds for max_noeuds, _ in sequences}
        for budget in (3, 7, 20):
            self.assertIn(budget, budgets)
        for _, evenements in sequences:
            self.assertGreaterEqual(len(evenements), MIN_EVENEMENTS)
            self.assertLessEqual(len(evenements), MAX_EVENEMENTS)

        violations = _Violations(f"{NB_SEQUENCES} séquences, seed={SEED}")
        for seq_index, (max_noeuds, sequence) in enumerate(sequences):
            reponses = self._executer_sequence(
                sequence, max_noeuds, seq_index, violations)
            rejeu1 = self._rejouer(sequence, max_noeuds)
            rejeu2 = self._rejouer(sequence, max_noeuds)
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

    def test_sequences_vides_et_un_evenement(self):
        violations = _Violations("séquences vides/1 événement")
        reponses_vide = self._executer_sequence([], 50, 0, violations)
        evenement = {"type": "demande", "surface": "jouer case:4",
                     "format": "commande-console"}
        reponses_un = self._executer_sequence([evenement], 50, 1, violations)
        if violations.total:
            self.fail(violations.resume())
        self.assertEqual(reponses_vide, [])
        self.assertEqual(len(reponses_un), 1)
        self.assertTrue(reponses_un[0].get("ok"), reponses_un[0])
        self.assertEqual(reponses_un[0]["etat"]["statut"], "settled")

    def test_controle_negatif_evenement_sans_type(self):
        session = I.Session()
        avant = session.courant()
        reponse = session.evenement(
            {"surface": "jouer case:4", "format": "commande-console"})
        self.assertIsInstance(reponse, dict)
        self.assertEqual(reponse.get("schema"), "drave.interaction")
        self.assertIsInstance(reponse.get("ok"), bool)
        self.assertFalse(reponse["ok"])
        refus = reponse.get("refus")
        self.assertIsInstance(refus, dict)
        self.assertEqual(refus.get("code"), "EVENEMENT_INVALIDE")
        self.assertIsInstance(refus.get("message"), str)
        self.assertTrue(refus["message"])
        self.assertEqual(reponse["etat"]["empreinte"], avant["empreinte"])
        self.assertEqual(reponse["etat"]["id"], avant["id"])
        self.assertEqual(session.courant(), avant)

    def test_determinisme_deux_sessions_fraiches(self):
        sequence = [
            {"type": "demande",
             "surface": "traduire texte de=fr vers=en texte='Le chat dort.'",
             "format": "commande-console"},
            {"type": "confirmation", "confirme": False},
            {"type": "demande", "candidats": [
                A.interpreter("jouer case:4", "commande-console"),
                A.interpreter("calculer formule:1/2", "commande-console"),
            ]},
            {"type": "choix", "choix": "c2"},
            {"type": "annulation"},
            {"type": "interruption"},
            {"type": "demande", "surface": "jouer case:1",
             "format": "commande-console"},
            {"type": "inconnu"},
            {"type": "annulation"},
        ]
        rejeu1 = I.rejouer(sequence)
        rejeu2 = I.rejouer(sequence)
        self.assertEqual(_canon(rejeu1), _canon(rejeu2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
