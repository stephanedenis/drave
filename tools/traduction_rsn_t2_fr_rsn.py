#!/usr/bin/env python3
"""traduction_rsn_t2_fr_rsn.py — modules langue T2 `fr` et `en` portés par fr-RSN.

CONTRAT T2 (modules langue, analyse + réalisation RSN→surface) :
  - `analyser(texte, langue)` : `fr` → `analyser_fr`, `en` → `analyser_en` (morphologie
    par défaut pour l'anglais, F4-bis) ; `de`/`es` sont **refusés** nommément
    (`FR_RSN_LANGUE`) : aucune langue hors périmètre n'est prétendue.
  - `realiser(doc, mode="complet", table=None)` : `complet` est réversible par
    construction ; `semantique` lit ponctuation + morphosyntaxe fermée et une table
    de réalisation apprise sur le **train T0** (hors test) ; `sans_style`,
    `sans_structure`, `semantique_nu` disponibles.
  - `table_depuis_textes` : table de réalisation `(atome, POS[, traits]) → forme`.

BANC T2 sur le test T0 (`work/traduction-rsn/bench/*.jsonl`) :
  - paragraphes uniques `fr` (cibles fr) et `en` (sources en) du split **test** ;
  - tables apprises sur le split **train** T0 uniquement (contrôle de fuite par lignes
    longues >= 40 caractères entre train et test) ;
  - mesure : RSN valides, couverture lexicale, taux d'analyse, réalisation complète
    exacte, lignes de structure, chrF complet / sémantique / sémantique_nu, miroir,
    accord d'atomes, déterminisme (échantillon) et refus `de`/`es`.

PARITÉ PYTHON/RUST : non faite pour fr-RSN (aucun port Rust de fr_rsn.py) — limite
nommée, le critère T2 n'est donc que partiellement rempli côté parité.

Usage :
  python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json
  python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --limite 200 --json /tmp/t2.json
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import fr_rsn  # noqa: E402
from tools import rsn_codec  # noqa: E402

LANGUES_COUVERTES = ("fr", "en")
EXTENSION_LEX_FR_T2 = "morphologie"
LANGUES_NON_COUVERTES = ("de", "es")
LANGUE_ANNOTATION = {"fr": "fra", "en": "eng"}
MODES_T2 = fr_rsn.MODES_REALISATION


def refuser_langue(langue: str):
    raise fr_rsn.RefusFrRSN(
        "FR_RSN_LANGUE",
        f"langue {langue!r} non couverte par fr-RSN (couvertes : {', '.join(LANGUES_COUVERTES)})",
    )


def analyser(texte: str, langue: str,
             extension_lexicale_fr: str = EXTENSION_LEX_FR_T2) -> dict:
    """Analyse T2 : analyse un texte de langue `fr` ou `en` vers RSN fr-rsn/1.

    Pour `fr`, la morphologie française est activée par défaut dans T2 (F7-ter, décision
    limitée aux modules T2 : F1b garde `aucune` comme défaut car la morphologie y baisse
    le sémantique et perd le hash UDHR). `en` utilise la morphologie anglaise (F4/F6).
    """
    if langue not in LANGUES_COUVERTES:
        refuser_langue(langue)
    if langue == "fr":
        return fr_rsn.analyser_fr(texte, extension_lexicale_fr=extension_lexicale_fr)
    return fr_rsn.analyser_en(texte)


def realiser(doc: dict, mode: str = "complet", table: dict | None = None) -> str:
    """Réalisation T2 : RSN fr-rsn/1 → surface (fr ou en), modes fr-RSN."""
    if not isinstance(doc, dict) or doc.get("annotation", {}).get("langue") not in LANGUE_ANNOTATION.values():
        raise fr_rsn.RefusFrRSN("FR_RSN_LANGUE", "document RSN fr/en attendu")
    if mode not in MODES_T2:
        raise fr_rsn.RefusFrRSN("FR_RSN_MODE", f"mode T2 inconnu : {mode!r}")
    return fr_rsn.realiser_fr(doc, mode=mode, table=table)


def table_depuis_textes(texte: str, langue: str,
                        extension_lexicale_fr: str = EXTENSION_LEX_FR_T2) -> dict:
    if langue not in LANGUES_COUVERTES:
        refuser_langue(langue)
    if langue == "fr":
        return fr_rsn.construire_table_realisation(
            texte, extension_lexicale_fr=extension_lexicale_fr)
    return fr_rsn.construire_table_realisation_en(texte)


def charger_t0(work: pathlib.Path) -> dict:
    """Charge les paragraphes uniques train/test fr et en du banc T0."""
    bench = work / "bench"
    if not bench.is_dir():
        raise fr_rsn.RefusFrRSN("FR_RSN_CORPUS", f"banc T0 introuvable : {bench}")
    train = {"fr": set(), "en": set()}
    test = {"fr": set(), "en": set()}
    refus = collections.Counter()
    exemples = 0
    for chemin in sorted(bench.glob("*.jsonl")):
        with chemin.open(encoding="utf-8") as f:
            for ligne in f:
                d = json.loads(ligne)
                exemples += 1
                split = d.get("split")
                if split not in ("train", "test", "val"):
                    continue
                if split == "val":
                    continue
                if d.get("src") == "en":
                    train["en"].add(d["source"]) if split == "train" else test["en"].add(d["source"])
                if d.get("tgt") == "fr":
                    train["fr"].add(d["target"]) if split == "train" else test["fr"].add(d["target"])
                elif d.get("tgt") in LANGUES_NON_COUVERTES:
                    refus[d["tgt"]] += 1
    return {
        "exemples_t0": exemples,
        "train": {k: sorted(v) for k, v in train.items()},
        "test": {k: sorted(v) for k, v in test.items()},
        "exemples_langues_non_couvertes": dict(sorted(refus.items())),
    }


def _chrf_moyen(valeurs: list[float]) -> float:
    return round(sum(valeurs) / len(valeurs), 4) if valeurs else 0.0


def evaluer_langue(langue: str, train_textes: list[str], test_textes: list[str],
                   limite: int | None = None, echantillon_det: int = 50,
                   extension_lexicale_fr: str = EXTENSION_LEX_FR_T2) -> dict:
    """Évalue le module T2 fr-RSN sur les paragraphes test d'une langue."""
    t0 = time.perf_counter()
    texte_train = "\n\n".join(train_textes) + "\n"
    table = table_depuis_textes(texte_train, langue, extension_lexicale_fr)
    duree_table = time.perf_counter() - t0
    lignes_train = {l.strip() for l in texte_train.splitlines() if len(l.strip()) >= 40}
    a_evaluer = test_textes if limite is None else test_textes[:limite]
    lignes_test = set()
    for txt in a_evaluer:
        for l in txt.splitlines():
            if len(l.strip()) >= 40:
                lignes_test.add(l.strip())
    fuite = len(lignes_train & lignes_test)

    n = len(a_evaluer)
    octets = sum(len(t.encode("utf-8")) for t in a_evaluer)
    rsn_valides = 0
    couverture = inconnu = confiance = 0.0
    jetons = 0
    exacts = 0
    chrf_complet, chrf_sem, chrf_nu = [], [], []
    lignes_complet = lignes_sem = 0
    hash_sem = 0
    accord_sem = []
    temps_analyse = temps_sem = temps_complet = 0.0
    refus_doc = []

    for i, texte in enumerate(a_evaluer):
        t0 = time.perf_counter()
        try:
            doc = analyser(texte, langue, extension_lexicale_fr=extension_lexicale_fr)
        except fr_rsn.RefusFrRSN as e:
            refus_doc.append(e.code)
            continue
        temps_analyse += time.perf_counter() - t0
        if rsn_codec.verifier(doc) == []:
            rsn_valides += 1
        ann = doc["annotation"]
        couverture += ann["couverture"]
        inconnu += ann["inconnu"]
        confiance += ann["confiance"] if ann["confiance"] is not None else 0.0
        jetons += len(doc["corps"]["ordre"])
        # réalisation complète
        t0 = time.perf_counter()
        out_c = realiser(doc, "complet")
        temps_complet += time.perf_counter() - t0
        exacts += int(out_c == texte)
        chrf_complet.append(fr_rsn.chrf(out_c, texte))
        lignes_complet += int(out_c == texte)
        # réalisation sémantique
        t0 = time.perf_counter()
        out_s = realiser(doc, "semantique", table=table)
        temps_sem += time.perf_counter() - t0
        chrf_sem.append(fr_rsn.chrf(out_s, texte))
        doc_s = analyser(out_s, langue, extension_lexicale_fr=extension_lexicale_fr)
        if doc_s["annotation"]["structure"]["lignes"] == ann["structure"]["lignes"]:
            lignes_sem += 1
        if doc_s.get("sha256") == doc.get("sha256"):
            hash_sem += 1
        accord_sem.append(fr_rsn.mesurer_rejeu(texte, out_s, doc, doc_s)["accord_atomes"])
        # ablation sémantique nue
        out_nu = realiser(doc, "semantique_nu", table=table)
        chrf_nu.append(fr_rsn.chrf(out_nu, texte))

    # déterminisme sur échantillon
    det_ok = det_n = 0
    for texte in a_evaluer[:echantillon_det]:
        try:
            d1 = analyser(texte, langue, extension_lexicale_fr=extension_lexicale_fr)
            d2 = analyser(texte, langue, extension_lexicale_fr=extension_lexicale_fr)
        except fr_rsn.RefusFrRSN:
            continue
        det_n += 1
        det_ok += int(d1 == d2)

    denom = max(1, n - len(refus_doc))
    res = {
        "langue": langue,
        "n_paragraphes_test": n,
        "octets_test": octets,
        "octets_train_table": len(texte_train.encode("utf-8")),
        "table": {"entrees": len(table), "duree_s": round(duree_table, 3),
                  "fuite_lignes_longues_train_test": fuite},
        "analyse": {
            "rsn_valides": rsn_valides, "taux_rsn_valides": round(rsn_valides / denom, 4),
            "jetons_corps_total": jetons,
            "couverture_moyenne": round(couverture / denom, 4),
            "inconnu_moyen": round(inconnu / denom, 4),
            "confiance_moyenne": round(confiance / denom, 4),
            "determinisme_echantillon": {"n": det_n, "identiques": det_ok},
            "duree_analyse_s": round(temps_analyse, 3),
            "refus": refus_doc,
        },
        "realisation_complet": {
            "texte_exact": exacts, "taux_exact": round(exacts / denom, 4),
            "lignes_identiques": lignes_complet,
            "chrf_moyen": _chrf_moyen(chrf_complet),
            "duree_s": round(temps_complet, 3),
        },
        "realisation_semantique": {
            "chrf_moyen": _chrf_moyen(chrf_sem),
            "lines_structure_identiques": lignes_sem,
            "taux_lignes_identiques": round(lignes_sem / denom, 4),
            "miroir_hash_identique": hash_sem, "taux_miroir_hash": round(hash_sem / denom, 4),
            "accord_atomes_moyen": round(sum(accord_sem) / max(1, len(accord_sem)), 4),
            "duree_s": round(temps_sem, 3),
        },
        "ablation_semantique_nu": {
            "chrf_moyen": _chrf_moyen(chrf_nu),
            "delta_semantique_moins_nu": round(_chrf_moyen(chrf_sem) - _chrf_moyen(chrf_nu), 4),
        },
    }
    return res


def mesurer(work: pathlib.Path, limite: int | None = None,
             extension_lexicale_fr: str = EXTENSION_LEX_FR_T2) -> dict:
    t0 = time.perf_counter()
    data = charger_t0(work)
    resultats = {}
    for langue in LANGUES_COUVERTES:
        resultats[langue] = evaluer_langue(
            langue,
            data["train"][langue],
            data["test"][langue],
            limite=limite,
            extension_lexicale_fr=(extension_lexicale_fr if langue == "fr" else "aucune"),
        )
    # contrôle des langues non couvertes
    refus_declenches = {}
    for langue in LANGUES_NON_COUVERTES:
        try:
            analyser("test", langue)
            refus_declenches[langue] = "accepté!"
        except fr_rsn.RefusFrRSN as e:
            refus_declenches[langue] = e.code
    return {
        "schema": "drave.fr-rsn-t2", "version": 1,
        "date": __import__("datetime").date.today().isoformat(),
        "modele": fr_rsn.VERSION_MODELE,
        "ligne_roadmap": "T2 (modules langue fr/en via fr-RSN) + F3/T2",
        "langues_couvertes": list(LANGUES_COUVERTES),
        "langues_non_couvertes": list(LANGUES_NON_COUVERTES),
        "dispositif": {
            "commande": "python3 tools/traduction_rsn_t2_fr_rsn.py --mesurer --json reports/fr-rsn-t2.json",
            "bench": str(work / "bench"),
            "exemples_t0": data["exemples_t0"],
            "principe": "analyse des paragraphes uniques test T0 fr/en par fr-RSN ; tables de "
                        "réalisation apprises sur le split train T0 uniquement ; réalisation "
                        "complet (réversible), sémantique (ponctuation + morphosyntaxe fermée) "
                        "et sémantique_nu ; contrôle de fuite par lignes longues train/test.",
            "limite": limite,
            "langue_defaut_en": fr_rsn.EXTENSION_LEX_EN_DEFAUT,
            "extension_lexicale_fr_t2": extension_lexicale_fr,
            "parite_python_rust": "non faite (aucun port Rust de fr-RSN)",
        },
        "resultats": resultats,
        "controles": {
            "langues_non_couvertes_refusees": refus_declenches,
            "exemples_t0_langues_non_couvertes": data["exemples_langues_non_couvertes"],
            "ablation_semantique_nu": {
                l: resultats[l]["ablation_semantique_nu"]["delta_semantique_moins_nu"]
                for l in LANGUES_COUVERTES
            },
            "fuite_lignes_longues": {
                l: resultats[l]["table"]["fuite_lignes_longues_train_test"]
                for l in LANGUES_COUVERTES
            },
            "determinisme_analyse": {
                l: resultats[l]["analyse"]["determinisme_echantillon"]
                for l in LANGUES_COUVERTES
            },
        },
        "duree_totale_s": round(time.perf_counter() - t0, 3),
        "limites": [
            "Modules T2 fr/en seulement : de et es sont refusés nommément (`FR_RSN_LANGUE`) et non mesurés ; aucune langue hors corpus n'est prétendue.",
            "Parité Python/Rust non faite : aucun port Rust de fr-RSN ; le critère de parité T2 reste ouvert.",
            "Le mode `complet` est réversible par construction (taux exact 100 % attendu) : il vérifie le contrat d'aller-retour, pas la qualité linguistique.",
            "La réalisation sémantique est une table `(atome, POS, traits) → forme` apprise sur le train T0 (hors test) ; ce n'est pas un décodeur de traduction : la sortie reste dans la même langue.",
            "Métriques sur paragraphes uniques du test T0 ; les textes en double entre paires sont dédupliqués par texte ; la couverture lexicale reste limitée par le lexique Panini + morphologie (anglais) et le lexique V14 français.",
            "L'évaluation T2 ne mesure pas la traduction (T3/T4) : elle mesure analyse, couverture et réalisation en langue source.",
        ],
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Modules langue T2 fr/en portés par fr-RSN")
    ap.add_argument("--mesurer", action="store_true", help="évaluer les modules sur le test T0")
    ap.add_argument("--work", default=str(RACINE / "work/traduction-rsn"))
    ap.add_argument("--json", default=str(RACINE / "reports/fr-rsn-t2.json"))
    ap.add_argument("--limite", type=int, default=None, help="limiter le nombre de paragraphes test par langue")
    ap.add_argument("--extension-lex-fr", choices=("aucune", "morphologie"), default=EXTENSION_LEX_FR_T2,
                    help="extension morphologique française dans T2 (défaut : morphologie)")
    a = ap.parse_args(argv)
    if not a.mesurer:
        ap.print_help()
        return 0
    try:
        res = mesurer(pathlib.Path(a.work), limite=a.limite,
                      extension_lexicale_fr=a.extension_lex_fr)
    except fr_rsn.RefusFrRSN as e:
        print(f"REFUS fr-RSN : {e}", file=sys.stderr)
        return 3
    chemin = pathlib.Path(a.json)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False) + "\n",
                      encoding="utf-8")
    for langue in LANGUES_COUVERTES:
        r = res["resultats"][langue]
        print(f"{langue} n={r['n_paragraphes_test']} RSN {r['analyse']['rsn_valides']} "
              f"cov {r['analyse']['couverture_moyenne']} exact {r['realisation_complet']['taux_exact']} "
              f"chrF compl {r['realisation_complet']['chrf_moyen']} sém {r['realisation_semantique']['chrf_moyen']} "
              f"nu {r['ablation_semantique_nu']['chrf_moyen']}")
    print(f"JSON strict : {chemin}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
