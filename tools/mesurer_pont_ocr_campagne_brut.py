#!/usr/bin/env python3
"""mesurer_pont_ocr_campagne_brut.py — le pont dhātu × V14 sur les 75 textes OCR bruts de la campagne (N6.7).

POURQUOI. Jusqu'ici le pont français était mesuré sur les termes top-600 de la campagne
(0,4770 contre 0,1529) et sur 6 textes OCR bruts CEGEP (0,5481), faute de texte brut de la
campagne. Les 75 `.txt` de `work/n6-7-ocr-brut-campagne/` sont maintenant stockés : ce script
applique le protocole EXACT du pont FR (tokenisation `tokeniser`, mots de contenu `est_contenu`,
lexique V14 30k, listes `FRANCAIS`, plafond 40 000 caractères) en réutilisant par import les
fonctions de `tools/dhatu_v14_fr.py` et `tools/mesurer_pont_ocr_fr.py`, sans les modifier.

DISPOSITIF. Population principale = les 75 `.txt` non vides (liste, exclusions et refus nommés).
Mesure par document (table permutée, 10 000 tirages, graine 20261203) et sur le pool (table
permutée, atomes mélangés, listes mélangées, listes échangées, 10 000 tirages chacun, plus le
contrôle par atome constant de `controle_constante`). Comparaison aux chiffres termes top-600
(0,4770 / 0,1529) et CEGEP (0,5481 / 0,1649) lus dans `reports/n6-7-ocr-fr.json`.

CE QUE LA MESURE NE DIT PAS. L'artefact V14 français est une projection apprise, les listes
FRANCAIS sont petites (128 mots), la mesure est un sac de mots (ordre ignoré), et ces textes
sont une ré-OCRisation de la campagne, pas le texte original. Un taux au-dessus du hasard de
la table ne « valide pas le sens » : il mesure la concordance mot → atome dominant → dhātu.

USAGE.
  python3 tools/mesurer_pont_ocr_campagne_brut.py --json reports/n6-7-pont-campagne-brut.json
  python3 tools/mesurer_pont_ocr_campagne_brut.py --n-perm 200 --n-perm-doc 100 --essai
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.dhatu_v14 import DHATUS, FRANCAIS, MAPPING  # noqa: E402
from tools.dhatu_v14_fr import (  # noqa: E402  (importé, jamais modifié)
    ATOMES, GRAINE, LIMITE, N_PERM, controle_constante, sha256_fichier, sha256_texte,
)
from tools.mesurer_pont_ocr_fr import observables_depuis_texte, mesure  # noqa: E402
from tools.lexique_v14 import charger  # noqa: E402

RACINE_WORK = RACINE / "work"
DOSSIER_TXT = RACINE_WORK / "n6-7-ocr-brut-campagne"
MANIFESTE = DOSSIER_TXT / "manifeste.json"
LEX_META = RACINE / "reports/lexique-v14-30k.meta.json"
TABLE_GELÉE = RACINE / "reports/table-pont-dhatu-v14.json"
TABLE_META = RACINE / "reports/table-pont-dhatu-v14.meta.json"
REF_PONT_OCR = RACINE / "reports/n6-7-ocr-fr.json"
JOUR = "2026-12-18"
CONTROLES_POOL = ("table", "atomes", "listes", "listes_echangees")


def charger_texte_borne(chemin: pathlib.Path, limite: int = LIMITE) -> tuple[str, dict]:
    """Lit un `.txt` UTF-8 et le plafonne à `limite` caractères, avec empreintes et méta."""
    brut = chemin.read_text(encoding="utf-8", errors="replace")
    texte = brut[:limite]
    meta = {
        "chemin": str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin),
        "sha256_fichier": sha256_fichier(chemin),
        "sha256_texte": sha256_texte(texte),
        "caracteres_fichier": len(brut),
        "caracteres_utilises": len(texte),
        "tronque": len(brut) > limite,
        "limite": limite,
    }
    return texte, meta


def inventaire_population(dossier: pathlib.Path = DOSSIER_TXT,
                          manifeste: pathlib.Path = MANIFESTE) -> dict:
    """Compte les `.txt`, nomme les vides exclus et le refus sans `.txt` du manifeste."""
    fichiers = sorted(dossier.glob("*.txt")) if dossier.exists() else []
    vides, retenus, exclus = [], [], []
    for p in fichiers:
        try:
            taille = p.stat().st_size
        except OSError:
            taille = 0
        if taille == 0:
            vides.append(p.name)
            exclus.append({"nom": p.name, "raison": "fichier vide (0 octet)"})
        else:
            retenus.append(p)
    manifeste_d = {}
    refus = []
    if manifeste.exists():
        manifeste_d = json.loads(manifeste.read_text(encoding="utf-8"))
        for r in manifeste_d.get("refus", []):
            refus.append({
                "id": r.get("id"), "code": r.get("code") or r.get("raison") or r.get("statut"),
                "relpath": r.get("relpath"), "pages_declarees": r.get("pages_declarees"),
                "sans_txt": True,
            })
    noms_txt = {p.name for p in fichiers}
    for r in refus:
        rid = r.get("id")
        if rid and f"{rid}.txt" not in noms_txt:
            r["sans_txt"] = True
        else:
            r["sans_txt"] = False
    return {
        "dossier": str(dossier.relative_to(RACINE)) if dossier.is_relative_to(RACINE) else str(dossier),
        "fichiers_txt": len(fichiers),
        "non_vides": len(retenus),
        "vides_exclus": vides,
        "exclusions": exclus,
        "refus_sans_txt": refus,
        "manifeste_present": manifeste.exists(),
        "manifeste_sha256": sha256_fichier(manifeste),
    }


def mesurer_document(chemin: pathlib.Path, lex: dict, n_perm_doc: int,
                     graine: int, limite: int = LIMITE) -> tuple[dict, list[tuple[str, str]]]:
    """Protocole exact du pont FR sur un `.txt`, plus table permutée et atome constant."""
    texte, meta_f = charger_texte_borne(chemin, limite)
    obs, meta_b = observables_depuis_texte(texte, lex)
    r = mesure(obs, n_perm=n_perm_doc, graine=graine, controles=("table",),
               avec_detail=False)
    const = None
    if obs:
        cc = controle_constante({chemin.stem: obs})
        const = {"atome": cc.get("atome"), "dhatu": cc.get("dhatu"),
                 "taux": (cc.get("taux") or {}).get(chemin.stem)}
    doc = {
        "nom": chemin.name, "id": chemin.stem, **meta_f,
        "meta_bridge": meta_b, "mesure": r, "controle_constante": const,
    }
    return doc, obs


def construire_pool(obs_par_doc: dict, docs: dict, noms: list[str], n_perm: int,
                    graine: int, controles=CONTROLES_POOL) -> dict:
    """Réunit les observables de `noms`, mesure les contrôles et le constant."""
    obs = [o for n in noms for o in obs_par_doc.get(n, [])]
    r = mesure(obs, n_perm=n_perm, graine=graine, controles=controles, avec_detail=True)
    r["documents"] = len(noms)
    r["textes"] = list(noms)
    r["caracteres"] = sum(docs[n]["meta_bridge"]["caracteres"] for n in noms)
    r["mots_contenu"] = sum(docs[n]["meta_bridge"]["mots_contenu"] for n in noms)
    r["couverture"] = (round(len(obs) / r["mots_contenu"], 4)
                       if r["mots_contenu"] else None)
    if obs:
        cc = controle_constante({"pool": obs})
        r["controle_constante"] = {
            "atome": cc.get("atome"), "dhatu": cc.get("dhatu"),
            "choix": cc.get("choix"), "taux": (cc.get("taux") or {}).get("pool"),
            "frequence_atome_pool": cc.get("frequence_atome_pool"),
            "meilleur_dhatu_constant": cc.get("meilleur_dhatu_constant"),
        }
    else:
        r["controle_constante"] = None
    return r


def lire_references(chemin: pathlib.Path = REF_PONT_OCR) -> dict:
    """Chiffres de référence du pont OCR FR (termes top-600, 76 uniques, CEGEP brut)."""
    out = {"source": str(chemin.relative_to(RACINE)) if chemin.is_relative_to(RACINE) else str(chemin),
           "disponible": chemin.exists()}
    if not chemin.exists():
        return out
    out["sha256"] = sha256_fichier(chemin)
    d = json.loads(chemin.read_text(encoding="utf-8"))
    c = d.get("campagne_ocr_fr", {})
    t = d.get("textes_ocr_bruts", {})
    for cle, bloc in (("termes_campagne_186", c.get("pool_186")),
                      ("termes_campagne_76_uniques", c.get("pool_76_uniques")),
                      ("cegep_ocr_brut_francais", t.get("pool_ocr_brut_francais"))):
        bloc = bloc or {}
        ctrl = (bloc.get("controles") or {}).get("table_permutee") or {}
        out[cle] = {
            "observables": bloc.get("observables"), "succes": bloc.get("succes"),
            "taux": bloc.get("taux"), "nul_table": ctrl.get("nul"),
            "p_table": ctrl.get("p"), "tirages": ctrl.get("tirages"),
            "documents": bloc.get("documents"),
        }
    return out


def comparer(pool: dict, refs: dict) -> dict:
    """Écarts en points de taux entre le pool 75 textes bruts et les références."""
    ecarts = {}
    taux = pool.get("taux")
    for cle in ("termes_campagne_186", "termes_campagne_76_uniques",
                "cegep_ocr_brut_francais"):
        r = refs.get(cle) or {}
        tr = r.get("taux")
        if taux is not None and tr is not None:
            ecarts[cle] = {
                "taux_reference": tr, "taux_campagne_brut": taux,
                "ecart_points": round(100 * (taux - tr), 2),
                "ecart_relatif": round((taux - tr) / tr, 4) if tr else None,
            }
    return ecarts


def executer_mesure(dossier: pathlib.Path = DOSSIER_TXT,
                    manifeste: pathlib.Path = MANIFESTE,
                    n_perm: int = N_PERM, n_perm_doc: int = N_PERM,
                    graine: int = GRAINE, lex: dict | None = None,
                    limite: int = LIMITE) -> dict:
    """Parcourt les `.txt` non vides, mesure chaque document et le pool, sans écrire."""
    t0 = time.time()
    inv = inventaire_population(dossier, manifeste)
    if manifeste.exists():
        m = json.loads(manifeste.read_text(encoding="utf-8"))
        inv["manifeste_documents"] = len(m.get("documents", []))
        inv["manifeste_ok"] = sum(1 for d in m.get("documents", []) if d.get("ok"))
        inv["manifeste_refus"] = len(m.get("refus", []))
    if lex is None:
        lex = charger(LEX_META)
    fichiers = ([p for p in sorted(dossier.glob("*.txt")) if p.stat().st_size > 0]
                if dossier.exists() else [])
    docs, obs_par_doc = {}, {}
    for p in fichiers:
        doc, obs = mesurer_document(p, lex, n_perm_doc, graine, limite)
        docs[p.name] = doc
        obs_par_doc[p.name] = obs
    noms = sorted(docs)
    pool = construire_pool(obs_par_doc, docs, noms, n_perm, graine)
    refs = lire_references()
    meta_art = json.loads(LEX_META.read_text(encoding="utf-8")) if LEX_META.exists() else {}
    table_gele = (json.loads(TABLE_GELÉE.read_text(encoding="utf-8"))
                  if TABLE_GELÉE.exists() else None)
    sans_obs = [n for n in noms if docs[n]["meta_bridge"]["observables"] == 0]
    tronques = [n for n in noms if docs[n]["tronque"]]
    inv["documents_mesures"] = len(noms)
    inv["documents_avec_observables"] = len(noms) - len(sans_obs)
    inv["documents_sans_observables"] = len(sans_obs)
    inv["sans_observables_noms"] = sans_obs
    inv["textes_tronques"] = len(tronques)
    inv["textes_tronques_noms"] = tronques
    inv["population_principale"] = ("les 75 .txt non vides de work/n6-7-ocr-brut-campagne/ ; "
                                    "aucun .txt vide, aucun exclu ; le refus OCR_VIDE n'a pas de .txt")
    return {
        "outil": "tools/mesurer_pont_ocr_campagne_brut.py",
        "date": JOUR,
        "objet": "le pont dhātu × V14 sur les 75 textes OCR bruts de la campagne (N6.7)",
        "graine": graine, "n_perm": n_perm, "n_perm_doc": n_perm_doc,
        "formule_p": "p = (1 + #{nul >= observe}) / (1 + tirages)",
        "protocole": {
            "source": "import de tools/dhatu_v14_fr.py et tools/mesurer_pont_ocr_fr.py (non modifies)",
            "tokenisation": "tokeniser de dhatu_v14_fr.py : [^\\W\\d_]+, NFC, minuscule, elisions coupees",
            "mots_contenu": "est_contenu de dhatu_v14_fr.py : longueur >= 2 hors 71 stopwords FR",
            "lexique": "reports/lexique-v14-30k.npz (22 999 mots), atome dominant = argmax 14 dims",
            "listes": "FRANCAIS de tools/dhatu_v14.py (128 mots) ; observable si >= 1 dhatu declenche",
            "plafond_caracteres": limite,
            "succes": "MAPPING[atome dominant] appartient aux dhatu declares par le mot",
            "par_document": "table permutee (%d tirages, graine %d) + atome constant" % (n_perm_doc, graine),
            "pool": "table, atomes melanges, listes melangees, listes echangees (%d tirages, graine %d) + constante" % (n_perm, graine),
        },
        "population": inv,
        "entrees": {
            "artefact": {"meta": str(LEX_META.relative_to(RACINE)),
                         "npz": "reports/lexique-v14-30k.npz",
                         "mots": meta_art.get("mots"),
                         "sha256_npz": meta_art.get("sha256"),
                         "sha256_meta": sha256_fichier(LEX_META)},
            "table": {"MAPPING": {a: MAPPING[a] for a in ATOMES},
                      "sha256_gelee": sha256_fichier(TABLE_GELÉE),
                      "egale_a_MAPPING": table_gele == MAPPING,
                      "tailles_groupes": {d: sum(1 for a in ATOMES if MAPPING[a] == d)
                                          for d in DHATUS}},
            "listes_fr": {"dhatus": len(DHATUS), "mots_total": sum(len(FRANCAIS[d]) for d in DHATUS)},
        },
        "pool_75": pool,
        "documents": docs,
        "comparaisons": {"references": refs, "ecarts": comparer(pool, refs)},
        "limites": [
            "l'artefact V14 francais est une projection apprise (ridge, corr. ~0,34) : le pont herite de son bruit",
            "les listes FRANCAIS sont petites (128 mots, 35 absents de l'artefact) et ecrites par l'auteur de la table",
            "sac de mots : ordre, syntaxe et negations ignores ; un taux > hasard ne valide pas le sens",
            "re-OCRisation de la campagne, pas le texte original ; pas de mesure WER/fidelite ici",
            "plafond 40 000 caracteres par document : les textes plus longs sont tronques",
            "couverture faible des observables (mots hors des petites listes FRANCAIS) ; p-values par document non corrigees pour tests multiples",
            "le p de permutation est conditionnel a la table declaree",
        ],
        "blocages": [],
        "duree_s": round(time.time() - t0, 2),
    }


def resume(r: dict) -> str:
    """Résumé court, lisible, du résultat complet."""
    p = r["pool_75"]
    ctrl = p.get("controles") or {}
    const = p.get("controle_constante") or {}
    lignes = [
        f"[population] {r['population'].get('documents_mesures')} textes .txt non vides ; "
        f"{r['population'].get('documents_avec_observables')} avec observables ; "
        f"refus sans .txt : {[x.get('id') for x in r['population'].get('refus_sans_txt', [])]}",
        f"[pool 75] {p.get('observables')} observables, {p.get('succes')} succes, taux {p.get('taux')} "
        f"· caracteres {p.get('caracteres')} · mots contenu {p.get('mots_contenu')} · couverture {p.get('couverture')}",
    ]
    for cle in ("table_permutee", "atomes_melanges", "listes_melangees", "listes_echangees"):
        v = ctrl.get(cle) or {}
        lignes.append(f"[controle {cle}] nul {v.get('nul')} p {v.get('p')} tirages {v.get('tirages')}")
    if const:
        lignes.append(f"[controle constante] atome {const.get('atome')} -> {const.get('dhatu')} "
                      f"taux {const.get('taux')} meilleur dhatu constant "
                      f"{const.get('meilleur_dhatu_constant')}")
    for cle, e in (r.get("comparaisons", {}).get("ecarts") or {}).items():
        lignes.append(f"[ecart {cle}] ref {e.get('taux_reference')} vs brut {e.get('taux_campagne_brut')} "
                      f"({e.get('ecart_points')} pts)")
    lignes.append(f"[duree] {r.get('duree_s')} s")
    return "\n".join(lignes)


def principal() -> int:
    a = argparse.ArgumentParser(description="Pont dhātu × V14 sur les 75 textes OCR bruts de la campagne.")
    a.add_argument("--json", default=None, metavar="CHEMIN", help="écrit le JSON strict")
    a.add_argument("--n-perm", type=int, default=N_PERM, help="tirages des contrôles du pool")
    a.add_argument("--n-perm-doc", type=int, default=N_PERM, help="tirages table par document")
    a.add_argument("--graine", type=int, default=GRAINE)
    a.add_argument("--essai", action="store_true", help="résumé seul, n'écrit pas le JSON")
    args = a.parse_args()
    if not DOSSIER_TXT.exists():
        print(f"dossier absent : {DOSSIER_TXT}", file=sys.stderr)
        return 2
    r = executer_mesure(n_perm=args.n_perm, n_perm_doc=args.n_perm_doc, graine=args.graine)
    print(resume(r), flush=True)
    if args.json and not args.essai:
        chemin = pathlib.Path(args.json)
        if not chemin.is_absolute():
            chemin = RACINE / chemin
        texte = json.dumps(r, ensure_ascii=False, allow_nan=False, indent=2) + "\n"
        json.loads(texte)  # vérifie la stricte validité avant écriture
        chemin.write_text(texte, encoding="utf-8")
        print(f"JSON strict écrit : {chemin} ({len(texte)} octets)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(principal())
