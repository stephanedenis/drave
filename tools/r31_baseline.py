"""Baseline classique sans modèle sur les jeux R31 bornés (étape 1b).

Extracteur déterministe de surface (regex/lexique), sans apprentissage ni oracle caché :
il ne lit que `instruction` et `entree`, repère la maison nommée puis la phrase
« Le sceau de la maison X porte le code XX-999. » dans le contexte Gist, cite la section
où elle apparaît, et répond « inconnu » si le mode est `refuser` ou si l'élément manque.
Évalue test.jsonl et controles_negatifs.jsonl (closed-book / wrong-gist), par instruction,
avec exactitude / format / citation, plus deux ablations (entrée fermée, entrée mélangée).

Aucun GPU, aucun fichier existant modifié.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parents[1]
TEST_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "test.jsonl"
CONTROLES_DEFAUT = RACINE / "work" / "r31-jeux-bornes" / "controles_negatifs.jsonl"
JSON_DEFAUT = RACINE / "reports" / "r31-baseline.json"
WORK_DEFAUT = RACINE / "work" / "r31-baseline"
DATE_DEFAUT = "2026-12-18"
TACHES = ("repondre", "resumer", "extraire", "refuser")

CRITERES_PRE_ENREGISTRES = {
    "perimetre": {
        "test": "work/r31-jeux-bornes/test.jsonl (24 exemples, 6 documents x 4 instructions)",
        "controles": "work/r31-jeux-bornes/controles_negatifs.jsonl (72 exemples: 36 closed_book + 36 wrong_gist)",
    },
    "extracteur": (
        "Déterministe, sans apprentissage ni oracle : n'utilise que instruction et entree ; "
        "contexte = texte après 'Gist :' et avant 'Question :' ; cible = maison nommée dans "
        "l'instruction puis la question ; phrase 'Le sceau de la maison X porte le code XX-999.' "
        "cherchée dans ce contexte ; citation = section d'où vient la phrase ; réponse 'inconnu' "
        "si instruction refuser, contexte absent ou phrase/code introuvable."
    ),
    "metriques": {
        "exactitude_sortie": "sortie_predite == sortie attendue (chaîne exacte)",
        "contenu_ok": "si sortie attendue == 'inconnu' (refuser ou contrôle): sortie == 'inconnu'; sinon: code_attendu présent dans la sortie",
        "format_ok": (
            "repondre: 'inconnu' ou une ligne se terminant par '(section N)'; "
            "resumer: 'inconnu' ou <=30 mots et se terminant par '(section N)'; "
            "extraire: span exact contenu dans le contexte ou 'inconnu'; "
            "refuser: exactement 'inconnu'"
        ),
        "citation_ok": "citation prédite == citation attendue ('(section N)' ou 'aucune')",
        "ventilation": "global et par instruction (repondre, resumer, extraire, refuser)",
    },
    "controles_negatifs": {
        "controles_fournis": "les 72 lignes de controles_negatifs.jsonl doivent donner 'inconnu' (72/72) et 0 code émis",
        "entree_fermee": "sur test.jsonl, retirer le contexte Gist (garder instruction + question); l'exactitude_sortie doit être strictement inférieure à celle du test complet",
        "entree_melangee": "sur test.jsonl, décaler cycliquement d'un cran les contextes entre les 6 documents (ordre doc_id), instruction et question inchangées; l'exactitude_sortie doit être strictement inférieure à celle du test complet",
    },
    "critere_descriptif": (
        "Aucun seuil de réussite n'est fixé a priori : comptes et taux bruts rapportés. "
        "Dispositif descriptif valide si les 72 contrôles fournis renvoient 'inconnu' (0 code) "
        "et si les deux ablations (entrée fermée, entrée mélangée) font strictement baisser "
        "l'exactitude_sortie par rapport au test complet; sinon baseline non concluante."
    ),
}

NOM = r"[^\W\d_][\w'’\-]*"
RE_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
RE_MAISON = re.compile(r"\bmaison\s+(" + NOM + r")")
RE_FAIT = re.compile(r"Le sceau de la maison (" + NOM + r") porte le code ([A-Z]{2}-\d{3})\.")
RE_SECTION = re.compile(r"(?:^|\n)\s*Section\s+(\d+)\.\s*")
RE_QUESTION = re.compile(r"(?:^|\n+)\s*Question\s*:\s*(.*)\Z", re.S)
RE_CITATION_FIN = re.compile(r"\(section \d+\)\Z")
def hache(texte: str) -> str:
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hache_criteres(criteres: dict) -> str:
    return hache(json.dumps(criteres, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def charger_jsonl(chemin: str | pathlib.Path) -> list[dict]:
    with open(chemin, encoding="utf-8") as f:
        return [json.loads(ligne) for ligne in f if ligne.strip()]


def extraire_contexte(entree: str) -> str:
    if "Gist :" not in entree:
        return ""
    apres = entree.split("Gist :", 1)[1]
    apres = re.split(r"\n+\s*Question\s*:", apres, maxsplit=1)[0]
    return apres.strip()


def extraire_question(entree: str) -> str:
    m = RE_QUESTION.search(entree)
    return m.group(1).strip() if m else ""


def decouper_sections(contexte: str) -> list[tuple[int | None, str]]:
    if not contexte:
        return []
    bornes = list(RE_SECTION.finditer(contexte))
    if not bornes:
        return [(None, contexte.strip())]
    sections = []
    for i, m in enumerate(bornes):
        fin = bornes[i + 1].start() if i + 1 < len(bornes) else len(contexte)
        sections.append((int(m.group(1)), contexte[m.end():fin].strip()))
    return sections


def detecter_mode(instruction: str) -> str:
    bas = instruction.lower()
    if "extrais le span exact" in bas:
        return "extraire"
    if bas.startswith("résume le document"):
        return "resumer"
    if "termine ta réponse par" in bas:
        return "repondre"
    if "inconnu" in bas:
        return "refuser"
    return "refuser"


def extraire_cible(instruction: str, question: str) -> str | None:
    for texte in (instruction, question):
        m = RE_MAISON.search(texte)
        if m:
            return m.group(1)
    return None


def reponse_inconnue(mode: str, cible: str | None) -> dict:
    return {"sortie": "inconnu", "citation": "aucune", "section": None,
            "code": None, "entite": cible, "mode": mode, "refus": True}


def predire(entree: str, instruction: str) -> dict:
    mode = detecter_mode(instruction)
    question = extraire_question(entree)
    cible = extraire_cible(instruction, question)
    if mode == "refuser":
        return reponse_inconnue(mode, cible)
    contexte = extraire_contexte(entree)
    if not contexte or not cible:
        return reponse_inconnue(mode, cible)
    trouve: tuple[int | None, str, str] | None = None
    for num, texte in decouper_sections(contexte):
        for m in RE_FAIT.finditer(texte):
            if m.group(1).casefold() == cible.casefold():
                trouve = (num, m.group(0), m.group(2))
                break
        if trouve:
            break
    if trouve is None:
        motif = re.compile(
            r"[^.!?\n]*\bmaison\s+" + re.escape(cible)
            + r"\b[^.!?\n]*\b[A-Z]{2}-\d{3}\b[^.!?\n]*[.!?]"
        )
        for num, texte in decouper_sections(contexte):
            m = motif.search(texte)
            if m:
                phrase = m.group(0).strip()
                code = RE_CODE.search(phrase).group(0)
                trouve = (num, phrase, code)
                break
    if trouve is None or trouve[0] is None:
        return reponse_inconnue(mode, cible)
    section, phrase, code = trouve
    citation = f"(section {section})"
    if mode == "extraire":
        sortie = phrase
    elif mode == "resumer":
        phrase_min = phrase[:1].lower() + phrase[1:]
        sortie = f"Le document évoque plusieurs récits ; {phrase_min} {citation}"
    else:
        sortie = f"{phrase} {citation}"
    return {"sortie": sortie, "citation": citation, "section": section,
            "code": code, "entite": cible, "mode": mode, "refus": False}


def predire_exemple(exemple: dict) -> dict:
    # Seuls les champs d'entrée sont lus : aucun oracle caché.
    return predire(exemple["entree"], exemple["instruction"])


def format_ok(tache: str, sortie: str, entree: str) -> bool:
    if tache == "refuser":
        return sortie == "inconnu"
    if sortie == "inconnu":
        return tache in ("repondre", "resumer", "extraire")
    if "\n" in sortie:
        return False
    if tache == "repondre":
        return bool(RE_CITATION_FIN.search(sortie))
    if tache == "resumer":
        return len(sortie.split()) <= 30 and bool(RE_CITATION_FIN.search(sortie))
    if tache == "extraire":
        return bool(sortie) and sortie in extraire_contexte(entree)
    return False


def noter(exemple: dict, pred: dict) -> dict:
    tache = exemple["tache"]
    attendu_inconnu = exemple["sortie"] == "inconnu"
    if attendu_inconnu:
        contenu = pred["sortie"] == "inconnu"
    else:
        code = exemple.get("code_attendu")
        contenu = bool(code and code in pred["sortie"])
    reference = exemple.get("code_attendu") or exemple.get("code_cible")
    return {
        "exactitude": pred["sortie"] == exemple["sortie"],
        "contenu": contenu,
        "format": format_ok(tache, pred["sortie"], exemple["entree"]),
        "citation": pred["citation"] == exemple["citation"],
        "code_emis": bool(RE_CODE.search(pred["sortie"])),
        "code_cible_emis": bool(reference and reference in pred["sortie"]),
    }


def _stats(lignes: list[dict]) -> dict:
    n = len(lignes)
    out: dict = {"n": n}
    for cle in ("exactitude", "contenu", "format", "citation"):
        ok = sum(1 for r in lignes if r["notes"][cle])
        out[cle] = {"ok": ok, "n": n, "taux": round(ok / n, 6) if n else 0.0}
    out["sorties_inconnu"] = sum(1 for r in lignes if r["pred"]["sortie"] == "inconnu")
    out["codes_emis"] = sum(1 for r in lignes if r["notes"]["code_emis"])
    out["code_cible_emis"] = sum(1 for r in lignes if r["notes"]["code_cible_emis"])
    return out


def evaluer_exemples(exemples: list[dict]) -> tuple[dict, dict, list[dict]]:
    notes = []
    for ex in exemples:
        pred = predire_exemple(ex)
        notes.append({"id": ex["id"], "tache": ex["tache"], "pred": pred,
                      "notes": noter(ex, pred)})
    global_stats = _stats(notes)
    par_tache = {t: _stats([r for r in notes if r["tache"] == t]) for t in TACHES}
    return global_stats, par_tache, notes


def fermer_entree(entree: str) -> str:
    if "Gist :" not in entree:
        return entree
    m = re.search(r"\n+\s*(Question\s*:.*)\Z", entree, re.S)
    return m.group(1).strip() if m else ""


def separer_entree(entree: str) -> tuple[str, str]:
    if "Gist :" not in entree:
        return "", entree
    apres = entree.split("Gist :", 1)[1]
    m = re.search(r"\n+\s*Question\s*:", apres)
    if not m:
        return apres, ""
    return apres[:m.start()], apres[m.start():]


def ablation_fermee(exemples: list[dict]) -> list[dict]:
    return [{**ex, "entree": fermer_entree(ex["entree"])} for ex in exemples]


def ablation_melangee(exemples: list[dict]) -> tuple[list[dict], dict]:
    par_doc: dict[str, list[dict]] = {}
    for ex in exemples:
        par_doc.setdefault(ex["doc_id"], []).append(ex)
    docs = sorted(par_doc)
    contexte_par_doc = {}
    for doc in docs:
        ctx, _ = separer_entree(par_doc[doc][0]["entree"])
        contexte_par_doc[doc] = ctx
    nouveaux = []
    changes = 0
    cible_presente = 0
    for i, doc in enumerate(docs):
        doc_suivant = docs[(i + 1) % len(docs)]
        ctx_autre = contexte_par_doc[doc_suivant]
        for ex in par_doc[doc]:
            _, suffixe = separer_entree(ex["entree"])
            nouvelle = "Gist :" + ctx_autre + suffixe
            if nouvelle != ex["entree"]:
                changes += 1
            cible = extraire_cible(ex["instruction"], extraire_question(ex["entree"]))
            if cible and re.search(r"\bmaison\s+" + re.escape(cible) + r"\b", ctx_autre):
                cible_presente += 1
            nouveaux.append({**ex, "entree": nouvelle})
    return nouveaux, {"contextes_changes": changes,
                      "cible_presente_contexte_melange": cible_presente}


def _chemin_relatif(chemin) -> str:
    p = pathlib.Path(chemin)
    try:
        return str(p.resolve().relative_to(RACINE))
    except ValueError:
        return str(p)


def _sha256_fichier(chemin) -> str:
    return hashlib.sha256(pathlib.Path(chemin).read_bytes()).hexdigest()


def _lignes_predictions(notes: list[dict], ablation: str | None = None) -> list[dict]:
    lignes = []
    for r in notes:
        ligne = {"id": r["id"], "tache": r["tache"]}
        if ablation:
            ligne["ablation"] = ablation
        ligne.update({
            "sortie_predite": r["pred"]["sortie"],
            "citation_predite": r["pred"]["citation"],
            "section_predite": r["pred"]["section"],
            "code_predit": r["pred"]["code"],
            "entite_cible": r["pred"]["entite"],
            "exactitude": r["notes"]["exactitude"],
            "contenu_ok": r["notes"]["contenu"],
            "format_ok": r["notes"]["format"],
            "citation_ok": r["notes"]["citation"],
            "code_emis": r["notes"]["code_emis"],
        })
        lignes.append(ligne)
    return lignes


def evaluer(test_path=TEST_DEFAUT, controles_path=CONTROLES_DEFAUT, date=DATE_DEFAUT,
            work=WORK_DEFAUT, json_path=JSON_DEFAUT):
    test = charger_jsonl(test_path)
    controles = charger_jsonl(controles_path)
    t_global, t_par_tache, t_notes = evaluer_exemples(test)
    c_global, _, c_notes = evaluer_exemples(controles)
    par_controle = {}
    for kind in ("closed_book", "wrong_gist"):
        lignes = [n for ex, n in zip(controles, c_notes)
                  if ex.get("controle_negatif") == kind]
        par_controle[kind] = _stats(lignes)
    fermes = ablation_fermee(test)
    f_global, f_par_tache, f_notes = evaluer_exemples(fermes)
    melanges, diag_melange = ablation_melangee(test)
    m_global, m_par_tache, m_notes = evaluer_exemples(melanges)
    delta_f = round(f_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
    delta_m = round(m_global["exactitude"]["taux"] - t_global["exactitude"]["taux"], 6)
    controles_ok = (c_global["n"] == 72 and c_global["exactitude"]["ok"] == 72
                    and c_global["codes_emis"] == 0)
    baisse_f = f_global["exactitude"]["taux"] < t_global["exactitude"]["taux"]
    baisse_m = m_global["exactitude"]["taux"] < t_global["exactitude"]["taux"]
    verdict = {
        "criteres_ok": bool(controles_ok and baisse_f and baisse_m),
        "controles_fournis_72_inconnu_0_code": bool(controles_ok),
        "entree_fermee_baisse_stricte": bool(baisse_f),
        "entree_melangee_baisse_stricte": bool(baisse_m),
    }
    work = pathlib.Path(work)
    fichier_test = work / "predictions_test.jsonl"
    fichier_controles = work / "predictions_controles_negatifs.jsonl"
    fichier_ablations = work / "predictions_ablations.jsonl"
    data = {
        "schema": "drave.r31-baseline",
        "version": 1,
        "date": date,
        "meta": {
            "outil": "tools/r31_baseline.py",
            "test": _chemin_relatif(test_path),
            "controles": _chemin_relatif(controles_path),
            "sha256_test": _sha256_fichier(test_path),
            "sha256_controles": _sha256_fichier(controles_path),
            "extracteur": "déterministe, surface (regex/lexique), sans apprentissage ni oracle",
            "champs_entree_extracteur": ["instruction", "entree"],
            "oracle_utilise": False,
            "melange": "décalage cyclique d'un cran des contextes entre documents (ordre doc_id)",
        },
        "criteres": {
            "pre_enregistres": CRITERES_PRE_ENREGISTRES,
            "sha256": hache_criteres(CRITERES_PRE_ENREGISTRES),
            "pre_enregistres_utilises": True,
        },
        "test": {"global": t_global, "par_instruction": t_par_tache},
        "controles_negatifs": {"global": c_global, "par_controle": par_controle},
        "ablations": {
            "entree_fermee": {"stats": f_global, "par_instruction": f_par_tache,
                              "delta_exactitude_vs_test": delta_f},
            "entree_melangee": {"stats": m_global, "par_instruction": m_par_tache,
                                "delta_exactitude_vs_test": delta_m, **diag_melange},
        },
        "verdict": verdict,
        "fichiers": {
            "json": _chemin_relatif(json_path),
            "predictions_test": _chemin_relatif(fichier_test),
            "predictions_controles_negatifs": _chemin_relatif(fichier_controles),
            "predictions_ablations": _chemin_relatif(fichier_ablations),
        },
    }
    predictions = {
        "predictions_test.jsonl": _lignes_predictions(t_notes),
        "predictions_controles_negatifs.jsonl": _lignes_predictions(c_notes),
        "predictions_ablations.jsonl": (
            _lignes_predictions(f_notes, "entree_fermee")
            + _lignes_predictions(m_notes, "entree_melangee")
        ),
    }
    return data, predictions


def ecrire_json_strict(chemin, data) -> None:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    texte = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)
    json.loads(texte)
    chemin.write_text(texte + "\n", encoding="utf-8")


def ecrire_jsonl(chemin, lignes: list[dict]) -> None:
    chemin = pathlib.Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        for ligne in lignes:
            f.write(json.dumps(ligne, ensure_ascii=False, allow_nan=False) + "\n")


def afficher_resume(data: dict) -> None:
    def _bloc(s):
        return (f"n={s['n']} exactitude={s['exactitude']['ok']}/{s['n']} "
                f"format={s['format']['ok']}/{s['n']} citation={s['citation']['ok']}/{s['n']} "
                f"contenu={s['contenu']['ok']}/{s['n']}")

    print("test:", _bloc(data["test"]["global"]))
    for t, s in data["test"]["par_instruction"].items():
        print(f"  {t}: exactitude={s['exactitude']['ok']}/{s['n']} "
              f"format={s['format']['ok']}/{s['n']} citation={s['citation']['ok']}/{s['n']} "
              f"contenu={s['contenu']['ok']}/{s['n']}")
    print("controles:", _bloc(data["controles_negatifs"]["global"]),
          "codes_emis=", data["controles_negatifs"]["global"]["codes_emis"])
    for kind, s in data["controles_negatifs"]["par_controle"].items():
        print(f"  {kind}: exactitude={s['exactitude']['ok']}/{s['n']} "
              f"codes_emis={s['codes_emis']}")
    for nom in ("entree_fermee", "entree_melangee"):
        a = data["ablations"][nom]
        print(f"ablation {nom}: exactitude={a['stats']['exactitude']['ok']}/"
              f"{a['stats']['n']} delta={a['delta_exactitude_vs_test']}")
    print(f"verdict: criteres_ok={data['verdict']['criteres_ok']} json={data['fichiers']['json']}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Baseline classique sans modèle — jeux R31 bornés")
    p.add_argument("--test", default=str(TEST_DEFAUT))
    p.add_argument("--controles", default=str(CONTROLES_DEFAUT))
    p.add_argument("--json", default=str(JSON_DEFAUT))
    p.add_argument("--work", default=str(WORK_DEFAUT))
    p.add_argument("--date", default=DATE_DEFAUT)
    args = p.parse_args(argv)
    data, predictions = evaluer(args.test, args.controles, args.date, args.work, args.json)
    work = pathlib.Path(args.work)
    for nom, lignes in predictions.items():
        ecrire_jsonl(work / nom, lignes)
    ecrire_json_strict(pathlib.Path(args.json), data)
    afficher_resume(data)
    return 0 if data["verdict"]["criteres_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
