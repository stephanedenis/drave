"""Tests C2 — contrats fermés de modules surface / action / interaction."""
from __future__ import annotations

import json
import pathlib
import tempfile
import time
import unittest

from tools.interactions import contrats_modules as C
from tools.interactions import formats as F
from tools.interactions import interlingua as IL
from tools.interactions.commun import Refus

RACINE = pathlib.Path(__file__).resolve().parents[3]


class TestContratsModules(unittest.TestCase):
    def test_registre_6_12_3_1(self):
        reg = C.registre_modules()
        self.assertEqual(len(reg["surfaces"]), 6)
        self.assertEqual(len(reg["actions"]), 12)
        self.assertEqual(len(reg["capacites"]), 3)
        self.assertEqual(sum(1 for _ in [reg["interaction"]]), 1)
        self.assertEqual({s.id for s in reg["surfaces"]}, set(F.formats_ids()))
        self.assertEqual(set(reg["capacites"]), {a.capacite for a in reg["actions"]})
        val = C.valider_registre(reg)
        self.assertTrue(val["ok"])
        self.assertEqual((val["surfaces"], val["actions"], val["capacites"]), (6, 12, 3))
        for sm in reg["surfaces"]:
            self.assertTrue(C.verifier_contrat(sm, "surface", sm.id)["ok"])

    def test_conformite_complete(self):
        m = C.conformite()
        self.assertTrue(m["ok"])
        self.assertEqual(m["modules"], {"surfaces": 6, "actions": 12,
                                        "capacites": 3, "interaction": 1})
        self.assertEqual(m["surfaces"]["controles"], 90)
        self.assertEqual(m["surfaces"]["fideles"], 90)
        self.assertEqual(m["surfaces"]["fidelite"], 1.0)
        self.assertEqual(m["actions"]["conformes"], 12)
        self.assertEqual(m["actions"]["controles"], 36)
        self.assertTrue(m["interaction"]["actes_fermes"])
        self.assertEqual(m["interaction"]["rejouables"], 5)
        self.assertEqual(m["interlingua"]["conformes"], 6)
        self.assertEqual(m["controles"], 148)

    def test_refus_negatifs(self):
        reg = C.registre_modules()
        negs = C._controles_negatifs(reg)
        self.assertEqual(len(negs), 11)
        attendus = {
            "format_inconnu": "FORMAT_INCONNU",
            "action_inconnue": "ACTION_INCONNUE",
            "params_invalides": "PARAMETRE_INVALIDE",
            "double_module": "MODULE_DUPLIQUE",
            "version_invalide": "VERSION_INVALIDE",
            "surface_non_utf8": "FORMAT_ILLISIBLE",
            "surface_alteree": "FORMAT_ILLISIBLE",
            "acte_dialogue_inconnu": "EVENEMENT_INCONNU",
            "domaine_vide": "DOMAINE_INVALIDE",
            "champ_manquant": "MODULE_INVALIDE",
            "contrat_invalide": "CONTRAT_INVALIDE",
        }
        for n in negs:
            self.assertTrue(n["refuse"], n)
            self.assertEqual(n["obtenu"], attendus[n["nom"]])

    def test_validation_fermee(self):
        reg = C.registre_modules()
        sm = reg["surfaces"][0]
        with self.assertRaises(Refus) as cm:
            C.valider_registre({**reg, "surfaces": reg["surfaces"] + [sm]})
        self.assertEqual(cm.exception.code, "MODULE_DUPLIQUE")
        with self.assertRaises(Refus) as cm:
            C.valider_registre({**reg, "actions": reg["actions"] + [reg["actions"][0]]})
        self.assertEqual(cm.exception.code, "MODULE_DUPLIQUE")
        with self.assertRaises(Refus):
            C.verifier_contrat(sm, "surface", "autre-id")
        with self.assertRaises(Refus) as cm:
            C.valider_module({"genre": "interaction", "id": "i"})
        self.assertEqual(cm.exception.code, "MODULE_INVALIDE")

    def test_interlingua_surfaces(self):
        reg = C.registre_modules()
        docs = C.CI.corpus_semantique(15, seed=0)["documents"]
        d = docs[0]
        for sm in reg["surfaces"]:
            r = C.vers_objet_neutre(sm, d["surfaces"][sm.id],
                                    annotations=[{"role": "titre", "valeur": d["corps"]["titre"],
                                                  "source": "test", "confiance": 1.0}])
            obj = IL.valider_objet(r["objet"])
            self.assertEqual(obj["type_semantique"], "document")
            self.assertTrue(IL.equivalents(obj, IL.deprojet_rsn(r["corps_rsn"])))
            s2 = C.depuis_objet_neutre(sm, r["corps_rsn"])
            self.assertEqual(sm.decoder(s2)["corps"], d["corps"])

    def test_determinisme_json_strict_et_mesure(self):
        t0 = time.perf_counter()
        a = C.conformite()
        b = C.conformite()
        self.assertEqual(C.json_strict(a), C.json_strict(b))
        m = C.mesurer()
        elapsed = time.perf_counter() - t0
        self.assertLess(elapsed, 12.0)
        texte = C.json_strict(m)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertEqual(json.loads(texte), json.loads(texte))
        for cle in ("modules", "controles", "temps_s", "limites", "incertitudes"):
            self.assertIn(cle, m)
        self.assertLess(m["temps_s"], 12.0)
        self.assertTrue(all(x["refuse"] for x in m["negatifs"]["details"]))
        # rapports de test écrits dans un répertoire temporaire (ne jamais toucher reports/)
        measure = dict(m)
        measure["temps_tests_s"] = round(elapsed, 4)
        with tempfile.TemporaryDirectory() as tmp:
            rapports = pathlib.Path(tmp)
            (rapports / "interlingua-contrats.json").write_text(
                C.json_strict(measure) + "\n", encoding="utf-8")
            (rapports / "rapport-interlingua-contrats.md").write_text(
                _rapport_md(measure), encoding="utf-8")
            self.assertTrue((rapports / "interlingua-contrats.json").is_file())
            self.assertTrue((rapports / "rapport-interlingua-contrats.md").is_file())


def _rapport_md(m: dict) -> str:
    negs = "\n".join(
        f"| {d['nom']} | `{d['attendu']}` | `{d['obtenu']}` | {'oui' if d['refuse'] else 'non'} |"
        for d in m["negatifs"]["details"])
    limites = "\n".join(f"- {x}" for x in m["limites"])
    incert = "\n".join(f"- {x}" for x in m["incertitudes"])
    return f"""# Rapport interlingua — contrats de modules (C2)

## Contrat
Descriptors fermés et versionnés : `ModuleSurface` (id, domaine, schéma document, decoder,
encoder, refus), `ModuleAction` (capacité/action neutre, domaine, schéma de paramètres,
pré/postconditions déclaratives, permissions), `ModuleInteraction` (actes de dialogue fermés,
états, transitions). Validation fermée : doublons, versions inconnues, domaines vides, champs
manquants → refus nommés (`MODULE_INVALIDE`, `MODULE_DUPLIQUE`, `DOMAINE_INVALIDE`,
`CONTRAT_INVALIDE`, `VERSION_INVALIDE`). Lien interlingua : `vers_objet_neutre` /
`depuis_objet_neutre` via `creer_objet`, `projeter_rsn`, `deprojet_rsn`.

## Registre
- surfaces : {m['modules']['surfaces']} (6 formats existants encapsulés)
- actions : {m['modules']['actions']} / capacités : {m['modules']['capacites']}
- module interaction : {m['modules']['interaction']}

## Chiffres mesurés
- contrôles : {m['controles']} ; ok : {m['ok']}
- surfaces : {m['surfaces']['fideles']}/{m['surfaces']['controles']} fidèles
  (fidélité {m['surfaces']['fidelite']:.3f}, {m['surfaces']['documents']} documents × 6 formats)
- actions : {m['actions']['conformes']}/{m['actions']['n']} conformes
  ({m['actions']['controles']} interprétations, 3 surfaces)
- interaction : {m['interaction']['rejouables']}/{m['interaction']['traces']} traces rejouables,
  {m['interaction']['actes']} actes fermés, {m['interaction']['etats']} états,
  {m['interaction']['transitions']} transitions
- interlingua : {m['interlingua']['conformes']}/{m['interlingua']['controles']} formats
  (objet ↔ projection RSN équivalents, surface ré-encodée fidèle)
- négatifs : {m['negatifs']['refuses']}/{m['negatifs']['n']} refus attendus obtenus
- temps : conformité {m['temps_s']} s ; tests {m.get('temps_tests_s', '?')} s

## Contrôles négatifs
| contrôle | attendu | obtenu | refusé |
|---|---|---|---|
{negs}

## Limites
{limites}

## Ce qui pourrait être faux
{incert}

## Fichiers
`tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`,
`reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json`.
"""


if __name__ == "__main__":
    unittest.main()
