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

    def test_conformite_executable_ok(self):
        ex = C.conformite_executable()
        self.assertTrue(ex["ok"], ex)
        self.assertEqual(ex["mode"], "execute")
        self.assertFalse(ex["declaratif_inclus"])
        self.assertEqual(ex["surfaces"]["n"], 6)
        self.assertEqual(ex["surfaces"]["fideles"], 90)
        self.assertEqual(ex["surfaces"]["validations_refusees"], 18)
        self.assertTrue(ex["surfaces"]["ok"])
        self.assertEqual(ex["actions"]["n"], 12)
        self.assertEqual(ex["actions"]["executees"], 12)
        self.assertEqual(ex["actions"]["conformes"], 12)
        self.assertEqual(ex["actions"]["effets_attendus"], 12)
        self.assertEqual(ex["actions"]["effets_observes"], 12)
        self.assertEqual(ex["actions"]["postconditions_ok"], 12)
        self.assertEqual(ex["actions"]["refus"]["refuses"], ex["actions"]["refus"]["n"])
        self.assertGreaterEqual(ex["actions"]["refus"]["refuses"], 12)
        self.assertTrue(ex["interaction"]["ok"])
        self.assertEqual(ex["interaction"]["n"], 18)
        self.assertEqual(ex["interaction"]["executees"], 18)
        self.assertEqual(ex["interaction"]["rejouees"], 18)
        self.assertTrue(ex["negatifs"]["ok"])
        self.assertEqual(ex["negatifs"]["n"], 3)

    def test_actions_couvertes_effets_et_refus(self):
        ex = C.conformite_executable()
        ids = {a["id"] for a in ex["actions"]["details"]}
        self.assertEqual(len(ids), 12)
        caps = {a["capacite"] for a in ex["actions"]["details"]}
        self.assertEqual(caps, {"morpion.jouer", "maths.calculer", "traduction.traduire"})
        for a in ex["actions"]["details"]:
            self.assertTrue(a["execute"], a)
            self.assertTrue(a["postconditions_ok"], a)
            self.assertEqual(a["effets_observes"], a["effets_declares"])
            self.assertTrue(a["etat_modifie"])
            noms = {r["nom"]: r for r in a["refus"]}
            self.assertEqual(noms["permission_absente"]["obtenu"], "PERMISSION_REFUSEE")
            self.assertIn(noms["params_invalides"]["obtenu"],
                          ("PARAMETRE_INCONNU", "PARAMETRE_MANQUANT", "PARAMETRE_INVALIDE"))
            if a["capacite"] == "morpion.jouer":
                self.assertEqual(noms["case_occupee"]["obtenu"], "PRECONDITION_FAUSSE")
                self.assertEqual(noms["partie_terminee"]["obtenu"], "PRECONDITION_FAUSSE")
            elif a["capacite"] == "maths.calculer":
                self.assertEqual(noms["formule_invalide"]["obtenu"], "PRECONDITION_FAUSSE")
            else:
                self.assertEqual(noms["langue_non_supportee"]["obtenu"], "PRECONDITION_FAUSSE")
                self.assertEqual(noms["confirmation_absente"]["obtenu"], "CONFIRMATION_REQUISE")
                self.assertEqual(noms["client_absent"]["obtenu"], "EFFET_NON_VERIFIABLE")
                self.assertEqual(noms["mode_invalide"]["obtenu"], "PARAMETRE_INVALIDE")

    def test_verifier_contrat_executable_et_negatifs_falsifies(self):
        import dataclasses
        reg = C.registre_modules()
        ma = reg["actions"][0]
        sm = reg["surfaces"][0]
        mi = reg["interaction"]
        self.assertTrue(C.verifier_contrat_executable(ma, "action")["ok"])
        self.assertTrue(C.verifier_contrat_executable(sm, "surface")["ok"])
        self.assertTrue(C.verifier_contrat_executable(mi, "interaction")["ok"])
        # postcondition falsifiée : l'exécution réelle refuse l'effet inventé
        forge_post = dataclasses.replace(
            ma, postconditions=({"code": "effet_invente", "verifiable": True},))
        r = C.verifier_contrat_executable(forge_post, "action")
        self.assertFalse(r["ok"])
        self.assertTrue(any("EFFET_NON_VERIFIABLE" in e for e in r["erreurs"]), r["erreurs"])
        # précondition retirée : le refus observé n'est plus déclaré par le module
        pre_restantes = tuple(p for p in ma.preconditions
                              if p.get("code") != "partie_en_cours")
        forge_pre = dataclasses.replace(ma, preconditions=pre_restantes)
        r2 = C.verifier_contrat_executable(forge_pre, "action")
        self.assertFalse(r2["ok"])
        self.assertTrue(any("precondition_non_declaree:partie_en_cours" in e
                            for e in r2["erreurs"]), r2["erreurs"])
        # postcondition retirée (liste vide) : refusée par la validation déclarative
        forge_vide = dataclasses.replace(ma, postconditions=())
        with self.assertRaises(Refus) as cm:
            C.verifier_contrat_executable(forge_vide, "action")
        self.assertEqual(cm.exception.code, "CONTRAT_INVALIDE")

    def test_executable_determinisme_json_strict_temps(self):
        t0 = time.perf_counter()
        a = C.conformite_executable()
        b = C.conformite_executable()
        self.assertEqual(C.json_strict(a), C.json_strict(b))
        m = C.mesurer()
        elapsed = time.perf_counter() - t0
        self.assertLess(elapsed, 12.0)
        self.assertIn("executable", m)
        self.assertIn("temps_executable_s", m)
        self.assertEqual(m["distinction"]["execute"], "section executable (schema drave.contrats.conformite_executable)")
        self.assertLess(m["temps_executable_s"], 12.0)
        texte = C.json_strict(m)
        self.assertNotIn("NaN", texte)
        self.assertNotIn("Infinity", texte)
        self.assertEqual(json.loads(texte), json.loads(texte))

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
- temps : conformité déclarative {m['temps_s']} s ; exécutable {m.get('temps_executable_s', '?')} s ; tests {m.get('temps_tests_s', '?')} s

## Conformité exécutable (nouveau)
Section `executable` (schéma `drave.contrats.conformite_executable`, `mode=execute`) distincte des
chiffres déclaratifs ci-dessus (clés de premier niveau) :
- actions exécutées réellement via `Executeur` : {m['executable']['actions']['executees']}/{m['executable']['actions']['n']}
  ({m['executable']['actions']['capacites']} capacités), conformes {m['executable']['actions']['conformes']}/{m['executable']['actions']['n']}
- effets/postconditions observés : {m['executable']['actions']['postconditions_ok']}/{m['executable']['actions']['n']}
  ({m['executable']['actions']['effets_observes']}/{m['executable']['actions']['effets_attendus']} codes)
- refus exécutés/refusés : {m['executable']['actions']['refus']['refuses']}/{m['executable']['actions']['refus']['n']}
  (permission absente, params invalides, état/précondition invalide, confirmation/client)
- surfaces : {m['executable']['surfaces']['fideles']}/{m['executable']['surfaces']['controles']} fidèles
  (encode→decode), {m['executable']['surfaces']['validations_refusees']}/{m['executable']['surfaces']['validations_attendues']} validations refusées
- interaction : {m['executable']['interaction']['executees']}/{m['executable']['interaction']['n']} transitions exécutées,
  {m['executable']['interaction']['rejouees']}/{m['executable']['interaction']['n']} rejouées identiquement
- négatifs falsifiés détectés : {m['executable']['negatifs']['detectes']}/{m['executable']['negatifs']['n']}
  (postcondition falsifiée par exécution, précondition retirée par refus observé non déclaré,
  postcondition vidée par validation déclarative)
- contrôles exécutés : {m['executable']['controles_executes']}
- temps exécutable : {m.get('temps_executable_s', '?')} s

## Contrôles négatifs
| contrôle | attendu | obtenu | refusé |
|---|---|---|---|
{negs}

## Limites restantes
{limites}

## Ce qui pourrait être faux
{incert}

## Fichiers
`tools/interactions/contrats_modules.py`, `tools/tests/interactions/test_contrats_modules.py`,
`reports/rapport-interlingua-contrats.md`, `reports/interlingua-contrats.json`.
"""


if __name__ == "__main__":
    unittest.main()
