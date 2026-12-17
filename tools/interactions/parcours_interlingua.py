"""parcours_interlingua.py — I-7 : parcours intégral des 6 chantiers Interlingua.

Enchaîne C1 (objets neutres typés + annotations multiples), C2 (contrat des 6 surfaces),
C3 (corpus sémantique/actions/traces), C4 (encodeur/interpréteur/politique + projection),
C5 (socle, index, requête, projection, export-import exact, OntoWave) et C6 (proposition
→ qualification → exécution → audit → rejeu). Contrôles négatifs nommés intégrés ;
`mesurer()` rend un JSON strict (sans NaN) et vérifie le déterminisme sur 2 exécutions.
"""
from __future__ import annotations

import copy
import json
import pathlib
import sys
import tempfile
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import adaptateur_fichiers as AF  # noqa: E402
from tools.interactions import boucle_verification as B  # noqa: E402
from tools.interactions import contrats_modules as CM  # noqa: E402
from tools.interactions import corpus_interlingua as C  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions import interlingua as IL  # noqa: E402
from tools.interactions import modele_interlingua as M  # noqa: E402
from tools.interactions import panini_hub as H  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402
from tools.interactions.socle import Socle  # noqa: E402

LIMITES = [
    "corpus jouet synthétique (vocabulaire fermé, 3 classes, 12 actions)",
    "aucun modèle neuronal réel (pas de torch, pas de B13/T15)",
    "décodeur symbolique de la baseline C4 (formats.rendre), pas de décodeur appris",
    "parcours en mémoire + export-import temporaire local, sans FUSE ni réseau",
]


def _code_refus(r: Any) -> str | None:
    if not isinstance(r, dict):
        return None
    if r.get("ok") is False or r.get("acceptee") is False:
        ref = r.get("refus")
        if isinstance(ref, dict) and isinstance(ref.get("code"), str):
            return ref["code"]
    return None


def _capture(fn) -> str | None:
    """Exécute fn et retourne le code de refus nommé, sans laisser fuir d'exception."""
    try:
        return _code_refus(fn())
    except Refus as exc:
        return exc.code
    except Exception as exc:  # jamais d'exception non gérée dans un contrôle négatif
        return "EXCEPTION:" + type(exc).__name__


def _negatif(nom: str, attendu: str, fn) -> dict:
    obtenu = _capture(fn)
    return {"nom": nom, "attendu": attendu, "obtenu": obtenu,
            "refuse": obtenu == attendu}


def _texte_document(corps: dict) -> str:
    morceaux = [str(corps.get("titre") or "")]
    morceaux += [str(x) for x in (corps.get("paragraphes") or [])]
    morceaux += [str(x) for x in (corps.get("liste") or [])]
    return " ".join(x for x in morceaux if x.strip()) or "document vide"


def parcours_integral() -> dict:
    """Exécute le parcours de bout en bout et rend étapes, chiffres, fidélités, refus."""
    t0 = time.perf_counter()
    etapes: list[dict] = []
    controles: list[dict] = []
    fideles: dict[str, float] = {}

    # ---- C3 : corpus (sémantique, actions, traces) -------------------------------
    cs = C.corpus_semantique(15, seed=0)
    docs = cs["documents"]
    ca = C.corpus_actions()
    ti = C.traces_interaction(5)
    etapes.append({"nom": "C3_corpus", "ok": bool(
        len(docs) == 15 and ca["n_actions"] == 12 and ca["n_surfaces"] == 36
        and all(ca["negatifs"].values()) and ti["rejeu_identique"]
        and ti["rejeu_altere_different"])})

    # ---- C1 : 2 objets neutres typés, annotations multiples, RSN réversible ------
    ann1 = [
        {"role": "titre", "valeur": docs[0]["corps"]["titre"],
         "source": "parcours", "confiance": 1.0},
        {"role": "classe", "valeur": docs[0]["classe"],
         "source": "parcours", "confiance": 1.0},
    ]
    o1 = IL.creer_objet("document", docs[0]["corps"], ann1,
                        {"source": "parcours"}, None, 1)
    o1 = IL.ajouter_annotation(o1, {
        "role": "note", "valeur": "annotation multiple C1",
        "source": "parcours.plus", "confiance": 0.9})
    o2 = IL.creer_objet("document", docs[1]["corps"], [
        {"role": "titre", "valeur": docs[1]["corps"]["titre"],
         "source": "parcours", "confiance": 1.0},
        {"role": "note", "valeur": "objet 2", "source": "parcours", "confiance": 0.8},
    ], {"source": "parcours"}, None, 1)
    objets = [IL.valider_objet(o1), IL.valider_objet(o2)]
    rsn_ok = all(
        IL.equivalents(o, IL.deprojet_rsn(IL.projeter_rsn(o))) for o in objets)
    fideles["interlingua_rsn"] = 1.0 if rsn_ok else 0.0
    etapes.append({"nom": "C1_objets_annotations_rsn", "ok": bool(
        rsn_ok and len(objets) == 2
        and sum(len(o["annotations"]) for o in objets) >= 4)})

    # ---- C2 : projection 6 formats via contrats + formats, fidélité/invariance ----
    reg = CM.registre_modules()
    for sm in reg["surfaces"]:
        CM.verifier_contrat(sm, "surface")
    fidelite_c2: dict[str, float] = {}
    objs_c2: list[dict] = []
    invariance = True
    for o in objets:
        shas = set()
        ok_par_fmt = 0
        for sm in reg["surfaces"]:
            rendu = F.rendre(o["corps"], sm.id, langue="fr")
            if not rendu.get("ok"):
                continue
            r = CM.vers_objet_neutre(sm, rendu["surface"],
                                     annotations=o["annotations"],
                                     provenance=o["provenance"])
            obj = IL.valider_objet(r["objet"])
            surface2 = CM.depuis_objet_neutre(sm, r["corps_rsn"])
            relu = sm.decoder(surface2)
            m_proj = M.projeter(obj, sm.id)
            relu_m = F.lire(m_proj["surface"], sm.id, langue="fr")
            bon = bool(
                IL.equivalents(obj, o) and relu.get("ok")
                and relu.get("corps") == o["corps"]
                and relu_m.get("ok") and relu_m.get("corps") == o["corps"])
            ok_par_fmt += int(bon)
            objs_c2.append(obj)
            shas.add(obj["sha256"])
        fidelite_c2[o["id"]] = round(ok_par_fmt / max(1, len(reg["surfaces"])), 4)
        invariance = invariance and len(shas) == 1
    fideles["c2_formats"] = round(
        sum(fidelite_c2.values()) / max(1, len(fidelite_c2)), 4)
    fideles["c2_invariance"] = 1.0 if (
        objs_c2 and all(v == 1.0 for v in fidelite_c2.values()) and invariance) else 0.0
    etapes.append({"nom": "C2_contrats_6_formats", "ok": bool(
        fideles["c2_formats"] == 1.0 and fideles["c2_invariance"] == 1.0)})

    # ---- C3+C4 : encodeur 1 seed, prédiction + refus ; interpréteur/politique ----
    feats, labs = [], []
    for d in docs:
        for fid in cs["formats"]:
            feats.append(M.features_surface(d["surfaces"][fid], fid))
            labs.append(d["classe"])
    enc = M.EncodeurSemantique(seed=0).fit(feats, labs)
    pred = enc.encode(docs[0]["surfaces"]["markdown"], "markdown")
    pred_ok = bool(pred["classe"] == docs[0]["classe"])
    refus_encodeur = _capture(
        lambda: enc.encode("zzz inconnu", "markdown")) == "HORS_DOMAINE"
    ex_train = [e for e in ca["exemples"] if e["split"] == "train"]
    interp = M.InterpreteurAction(seed=0).fit(
        [M.features_action(e["surface"]) for e in ex_train],
        [e["capacite"] for e in ex_train])
    pred_action = interp.interpreter(ex_train[0]["surface"])
    ia_ok = pred_action["capacite"] == ex_train[0]["capacite"]
    tr = ti["traces"]
    pol = M.PolitiqueInteraction(seed=0).fit(
        [M.features_evenement(t["evenements"][0]) for t in tr],
        [t["famille"] for t in tr])
    pa = pol.predire_acte(tr[0]["evenements"][0])
    pol_ok = bool(pa.get("acte") in pol.classes)
    fideles["encodeur_prediction"] = 1.0 if pred_ok else 0.0
    etapes.append({"nom": "C4_encodeur_interpreteur_politique", "ok": bool(
        len(feats) == 90 and pred_ok and refus_encodeur and ia_ok and pol_ok)})
    controles.append(_negatif("encodeur_hors_domaine", "HORS_DOMAINE",
                              lambda: enc.encode("zzz inconnu", "markdown")))

    # ---- C5 : socle, annotations, index, requête, projection, export-import, OntoWave
    socle = Socle()
    ids_socle: list[str] = []
    for o in objets:
        r = socle.enregistrer(_texte_document(o["corps"]), langue="fr")
        if not r.get("ok"):
            raise Refus("SOCLE_ERREUR", "enregistrement socle impossible")
        oid = r["objet"]["id"]
        ids_socle.append(oid)
        for a in o["annotations"]:
            H.annoter(socle, oid, {"role": a["role"], "valeur": a["valeur"],
                                   "source": a["source"]})
    idx = H.construire_index(socle)
    index_ok = bool(H.verifier_index(socle, idx)["ok"])
    requete_ok = H.requeter(socle, {"role": "note"}, index=idx)["n"] == 2
    proj = H.projeter(socle, ids_socle)
    proj_ok = bool(proj["ok"] and proj["n"] == 2 * len(reg["surfaces"])
                   and all(p["fidele"] for p in proj["projections"]))
    with tempfile.TemporaryDirectory() as dossier:
        exp = H.exporter_importer(socle, dossier)
    exp_ok = bool(exp["ok"] and exp["fidele"] and exp["nb_objets"] == len(ids_socle))
    vue = H.vue_neutre(socle)
    vue_ok = bool(vue["ok"] and vue["nb_noeuds"] >= 1)
    fideles["socle_projection"] = 1.0 if proj_ok else 0.0
    fideles["export_import"] = 1.0 if exp_ok else 0.0
    etapes.append({"nom": "C5_socle_index_projection_export_ontowave", "ok": bool(
        index_ok and requete_ok and proj_ok and exp_ok and vue_ok)})

    # ---- C6 : action canonique neutre, 3 surfaces, proposition→exécution→rejeu ----
    action = B.A._actions_mesure()[0]
    etat = B._etat_pour(action)
    ctx = B._contexte_pour(action)
    b = B.BoucleVerification()
    resultats, emps = [], []
    for fid in B.SURFACES.values():
        surface = B.A._surfaces(action)[fid]
        prop = b.proposer(surface, fid)
        verdict = b.qualifier(prop, ["partie.jouer"])
        if not verdict.get("acceptee"):
            resultats.append({"ok": False})
            continue
        emps.append(verdict["proposition"]["action"]["empreinte"])
        resultats.append(b.executer(verdict, etat, ctx))
    exec_ok = bool(len(resultats) == 3 and all(r.get("ok") for r in resultats)
                   and len(set(emps)) == 1)
    parite = bool(exec_ok and all(
        r.get("execution_id") == resultats[0].get("execution_id")
        and r.get("effets") == resultats[0].get("effets") for r in resultats))
    audit = b.auditer()
    rejeu = b.verifier_rejeu()
    rejeu_ok = bool(rejeu["identique"] and rejeu["n_evenements"] == audit["evenements"])
    alt = copy.deepcopy(audit["journal"])
    for evt in alt:
        if evt.get("type") == "proposition":
            evt["rejeu"]["surface"] = str(evt["rejeu"].get("surface")) + " #altere"
            break
    rejeu_altere = not b.verifier_rejeu(alt)["identique"]
    fideles["action_parite_surfaces"] = 1.0 if parite else 0.0
    etapes.append({"nom": "C6_boucle_3_surfaces_audit_rejeu", "ok": bool(
        exec_ok and parite and rejeu_ok and rejeu_altere)})

    # ---- contrôles négatifs intégrés -------------------------------------------
    bad_obj = copy.deepcopy(objets[0])
    bad_obj["corps"]["titre"] = "altéré"
    bad_idx = copy.deepcopy(idx)
    premier = sorted(bad_idx["objets"])[0]
    bad_idx["objets"][premier]["sha256"] = "0" * 64
    b_invalide = B.BoucleVerification()
    prop_ok = b_invalide.proposer(B.A._surfaces(action)["commande-console"],
                                  "commande-console")
    verdict_ok = b_invalide.qualifier(prop_ok, ["partie.jouer"])
    verdict_mod = copy.deepcopy(verdict_ok)
    verdict_mod["proposition"]["action"]["corps"]["cible"] = "case:1"
    p_hd = B.BoucleVerification().proposer_depuis_neutre(
        {"verbe": "jouer", "cible": "case:0", "domaine": "banque",
         "capacite": "morpion.jouer"})
    p_params = B.BoucleVerification().proposer_depuis_neutre(
        {"verbe": "traduire", "cible": "texte", "domaine": "traduction",
         "parametres": {"de": "fr", "vers": "en", "texte": "x", "mode": "magique"}})
    ne = B.ProposeurNeuralFactice(b_invalide)
    p_abs = ne.proposer({"verbe": "jouer", "cible": "case:0", "domaine": "morpion",
                         "confiance": 0.05})

    def _import_altere() -> dict:
        with tempfile.TemporaryDirectory() as d:
            AF.exporter(socle, d)
            corps_files = sorted(pathlib.Path(d).rglob("corps.json"))
            corps_files[0].write_text("{corrompu", encoding="utf-8")
            return AF.importer(d)

    controles += [
        _negatif("format_inconnu", "FORMAT_INCONNU",
                 lambda: F.lire("{}", "format-inexistant")),
        _negatif("annotation_invalide", "ANNOTATION_INVALIDE",
                 lambda: IL.ajouter_annotation(objets[0], {"role": "titre"})),
        _negatif("annotation_conflit", "ANNOTATION_CONFLIT",
                 lambda: IL.ajouter_annotation(objets[0], {
                     "role": "titre", "valeur": "conflit",
                     "source": "parcours", "confiance": 1.0})),
        _negatif("action_hors_domaine", "HORS_DOMAINE",
                 lambda: B.BoucleVerification().qualifier(p_hd, ["partie.jouer"])),
        _negatif("action_params_invalides", "PARAMS_INVALIDE",
                 lambda: B.BoucleVerification().qualifier(
                     p_params, ["traduction.traduire"])),
        _negatif("objet_altere", "HASH_INCOHERENT",
                 lambda: IL.valider_objet(bad_obj)),
        _negatif("index_corrompu", "INDEX_INVALIDE",
                 lambda: H.verifier_index(socle, bad_idx)),
        _negatif("proposition_non_qualifiee", "NON_QUALIFIEE",
                 lambda: b_invalide.executer(prop_ok, etat, ctx)),
        _negatif("proposition_modifiee", "PROPOSITION_MODIFIEE",
                 lambda: b_invalide.executer(verdict_mod, etat, ctx)),
        _negatif("abstention_refusee", "NON_QUALIFIEE",
                 lambda: B.BoucleVerification().qualifier(p_abs, ["partie.jouer"])),
        _negatif("export_import_altere", "ADAPTATEUR_ILLISIBLE", _import_altere),
        _negatif("rejeu_altere", "REJEU_DIVERGENT",
                 lambda: b.verifier_rejeu(alt)),
    ]

    ok_etapes = all(e["ok"] for e in etapes)
    ok_negatifs = all(c["refuse"] for c in controles)
    temps = round(time.perf_counter() - t0, 4)
    return {
        "schema": "drave.parcours.interlingua", "version": 1,
        "ok": bool(ok_etapes and ok_negatifs),
        "etapes": etapes,
        "chiffres": {
            "nb_objets": len(objets),
            "nb_annotations": sum(len(o["annotations"]) for o in objets),
            "nb_formats": len(reg["surfaces"]),
            "nb_projections_c2": len(objs_c2),
            "nb_docs_corpus": len(docs),
            "nb_exemples_encodeur": len(feats),
            "nb_actions_corpus": ca["n_actions"],
            "nb_surfaces_action_corpus": ca["n_surfaces"],
            "nb_traces": len(tr),
            "nb_objets_socle": len(ids_socle),
            "nb_noeuds_ontowave": vue["nb_noeuds"],
            "nb_surfaces_action": len(B.SURFACES),
            "nb_actions_executees": sum(1 for r in resultats if r.get("ok")),
            "nb_evenements_audit": audit["evenements"],
            "nb_refus_attendus": len(controles),
            "nb_refus_obtenus": sum(1 for c in controles if c["refuse"]),
        },
        "fidelites": fideles,
        "controles_negatifs": controles,
        "limites": list(LIMITES),
        "temps_s": temps,
    }


def _sans_temps(p: dict) -> dict:
    return {k: v for k, v in p.items() if k != "temps_s"}


def mesurer() -> dict:
    """2 parcours identiques (déterminisme), chiffres, refus, temps, JSON strict."""
    t0 = time.perf_counter()
    p1 = parcours_integral()
    p2 = parcours_integral()
    determinisme = json.dumps(_sans_temps(p1), ensure_ascii=False, sort_keys=True,
                              separators=(",", ":"), allow_nan=False) == \
        json.dumps(_sans_temps(p2), ensure_ascii=False, sort_keys=True,
                   separators=(",", ":"), allow_nan=False)
    temps = round(time.perf_counter() - t0, 4)
    return {
        "schema": "drave.mesure.parcours_interlingua", "version": 1,
        "ok": bool(p1["ok"] and determinisme),
        "etapes": p1["etapes"],
        "chiffres": p1["chiffres"],
        "fidelites": p1["fidelites"],
        "controles_negatifs": p1["controles_negatifs"],
        "determinisme": {"runs": 2, "identiques": bool(determinisme)},
        "limites": list(LIMITES),
        "temps_s": temps,
        "temps_run_s": p1["temps_s"],
    }


def json_strict(valeur: Any) -> str:
    """JSON strict trié, sans NaN/Infinity."""
    return json.dumps(valeur, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    m = mesurer()
    if "--mesure" in args:
        print(json_strict(m))
    else:
        print(f"ok={m['ok']} determinisme={m['determinisme']['identiques']} "
              f"etapes={sum(1 for e in m['etapes'] if e['ok'])}/{len(m['etapes'])} "
              f"refus={m['chiffres']['nb_refus_obtenus']}/"
              f"{m['chiffres']['nb_refus_attendus']} temps={m['temps_s']}s")
    return 0 if m["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
