#!/usr/bin/env python3
"""porte_n2.py — le corps de `tools/porte-n2.sh` (mesure, contrôles, verdict, JSON).

Ce fichier ne porte **pas** la documentation d'usage : elle est dans `tools/porte-n2.sh`, qui est
l'entrée de la porte (globée par `tools/toutes-les-portes.sh`). Il exécute le mètre **existant**
`work/n2ac/eval_longueurs.py --rope` — jamais `tools/eval_n2_propre.py`, qui charge l'architecture
à positions absolues et rend 8,02 sur l'ancien checkpoint de la porte (2,7856 au mètre RoPE).

Référence active (re-pin du 2026-12-16) : `work/n2-clean-nuit/142m_rope_8k.pt` (142 M q28,
8 000 pas sur `data/corpus_propre`), val 2,6835 / test 2,7368. L'ancien point 2,7856
(`work/n2ac/propre512-8k.pt`, 34 M) est conservé comme **archive** et rejouable par `--archive`.

Découpage : la porte est en bash (usage, artefacts, codes) et le corps ici (sous-processus du
mètre, permutation, JSON) pour que les comparaisons de flottants et le JSON ne soient pas écrits
en `awk`. Aucun réentraînement, aucune écriture hors du dossier temporaire et du `--json` demandé.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

RACINE = pathlib.Path(__file__).resolve().parent.parent

# — la référence active, re-pinnée le 2026-12-16 : le meilleur point validé de la porte propre —
# 142 M q28 + 8 000 pas sur data/corpus_propre (work/n2-clean-nuit/142m_rope_8k.pt) :
# PPL RoPE 1 024 = 2,6835 en validation, 2,7368 en test (reports/n2-porte-propre-142m.json,
# reproduit par la porte avant re-pin dans work/n2-repin/avant-142m.json).
REF_PT = "work/n2-clean-nuit/142m_rope_8k.pt"
REF_SHA = "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f"
REF_OCTETS = 567785178
REF_PARAMS = 141935400
REF_WINDOW = 512
REF_POSITIONS = "rope"
REF_CORPUS = "data/corpus_propre/train.txt"
REF_VAL_1024 = 2.6835          # repin : reports/n2-porte-propre-142m.json
REF_TEST_1024 = 2.7368         # repin ; informatif
TOL_REF = 0.01                 # dérive tolérée du chiffre publié (mètre ou checkpoint)

# — la référence archivée (porte publiée du 03/11 02:01, conservée pour l'archive et --archive) —
ARCHIVE_PT = "work/n2ac/propre512-8k.pt"
ARCHIVE_SHA = "37c5673b3d51f6f871c4391b97015b401f73c842d04d4a05f78a70c2b264eefc"
ARCHIVE_OCTETS = 137248474
ARCHIVE_PARAMS = 34301224
ARCHIVE_WINDOW = 512
ARCHIVE_POSITIONS = "rope"
ARCHIVE_CORPUS = "data/corpus_propre/train.txt"
ARCHIVE_VAL_1024 = 2.7856      # publié : reports/n2-porte-propre.json
ARCHIVE_TEST_1024 = 2.8566     # publié ; informatif

METER_POSITIONS = "rope"

# — le corpus propre (reports/corpus-propre.json ; fichiers non suivis) —
CORPUS = "data/corpus_propre"
SHA_VAL = "d9ffb0bb49d5fe088062d411e0b1b7b1d373c2d602e2c6f4556c93a101819f57"
SHA_TEST = "566d467e3c7ecdbd280fbc6766627adc6d8d37560c04a69d6b8c554be6983531"
OCTETS_VAL = 180224

# — le mètre et le contrôle négatif —
METER = "work/n2ac/eval_longueurs.py"
PERM_GRAINE = 0
PERM_SEUIL = 100.0             # la PPL permutée doit dépasser ce seuil (publié : ~1 692)
N_LOTS, FENETRES = 8, 16       # ce que fait evalue_canal.ppl

SEUIL_NR = 2.80
SEUIL_CHANTIER = 2.5

LIMITES = [
    "PPL n'est pas lecture : un chiffre sous 2,5 ne prouverait pas la restitution (règle du miroir).",
    "2,6835 est le meilleur point validé (142 M q28, 8 000 pas) ; le test (2,7368) est la mesure honnête, il manque 0,2368 (0,1835 en validation).",
    "Une seule graine, un seul run : la porte n'a pas de barre d'erreur.",
    "La porte dépend de work/ et data/ non suivis : elle est locale à Hauru et ne se rejoue pas sur un clone neuf.",
    "Le mètre est CUDA-only (evalue_canal.fenetres fait .cuda()) : sans GPU, la porte sort 2.",
    "L'architecture est lue dans le sidecar .pt.json (le sha256 épingle les poids, pas la config).",
    "L'archive 2,7856 (34 M, lr 3e-4) reste rejouable via --archive ; elle ne définit plus la référence active.",
]


def reference_epinglee(nom: str = "active") -> dict:
    """La référence active (142 M q28, 2,6835) ou l'archive (34 M, 2,7856)."""
    if nom == "archive":
        return {
            "nom": "archive", "pt": ARCHIVE_PT, "sha256": ARCHIVE_SHA,
            "octets": ARCHIVE_OCTETS, "params": ARCHIVE_PARAMS,
            "window": ARCHIVE_WINDOW, "positions": ARCHIVE_POSITIONS,
            "corpus": ARCHIVE_CORPUS, "val": ARCHIVE_VAL_1024,
            "test": ARCHIVE_TEST_1024,
        }
    return {
        "nom": "active", "pt": REF_PT, "sha256": REF_SHA,
        "octets": REF_OCTETS, "params": REF_PARAMS,
        "window": REF_WINDOW, "positions": REF_POSITIONS,
        "corpus": REF_CORPUS, "val": REF_VAL_1024,
        "test": REF_TEST_1024,
    }


def fr(x: float, n: int = 4) -> str:
    """2.7856 -> « 2,7856 » (la virgule décimale française, pour la sortie humaine seulement)."""
    return f"{x:.{n}f}".replace(".", ",")


def mille(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def sha256(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def echec(msg: str, code: int = 2) -> None:
    print(f"  ❌ {msg}")
    sys.exit(code)


def mesure(py: str, point: str, val_dir: str, longueur: int, etiquette: str, tmp: pathlib.Path):
    """Un appel au mètre existant ; rend (PPL, durée) ou sort en 2 avec la queue du journal."""
    sortie = tmp / f"{etiquette}.json"
    journal = tmp / f"{etiquette}.log"
    cmd = [py, METER, point, "--longueurs", str(longueur), "--rope",
           "--val", val_dir, "--sortie", str(sortie)]
    t0 = time.time()
    p = subprocess.run(cmd, cwd=RACINE, capture_output=True, text=True,
                       env={**os.environ, "PYTHONPATH": "."})
    dt = time.time() - t0
    journal.write_text(p.stdout + p.stderr, encoding="utf-8")
    if p.returncode != 0 or not sortie.exists():
        print(f"  ❌ le mètre a échoué ({etiquette}, code {p.returncode}) — {METER}")
        print("\n".join(journal.read_text(encoding="utf-8").splitlines()[-15:]))
        sys.exit(2)
    donnees = json.loads(sortie.read_text(encoding="utf-8"))
    return float(donnees[f"L{longueur}"]), dt


def dossier_test(tmp: pathlib.Path) -> pathlib.Path:
    """Le split test, sous les noms que le mètre attend (val.txt / val.canal)."""
    d = tmp / "test"
    d.mkdir()
    for src, dst in (("test.txt", "val.txt"), ("test.canal", "val.canal")):
        (d / dst).symlink_to(RACINE / CORPUS / src)
    return d


def dossier_permute(tmp: pathlib.Path) -> pathlib.Path:
    """Les mêmes octets de validation permutés (graine fixe), le canal inchangé.

    Un mètre qui ne baisse pas sous cette entrée ne mesure pas l'ordre : c'est le contrôle
    négatif. On vérifie que c'est bien une permutation (histogramme identique) avant de mesurer.
    """
    d = tmp / "permute"
    d.mkdir()
    src = (RACINE / CORPUS / "val.txt").read_bytes()
    b = bytearray(src)
    if os.environ.get("N2_PERMUTATION") == "identite":   # auto-test du contrôle, jamais en passe
        pass
    else:
        random.Random(PERM_GRAINE).shuffle(b)
    assert sorted(b) == sorted(src), "la permutation a changé le multiensemble des octets"
    assert len(b) == len(src)
    (d / "val.txt").write_bytes(bytes(b))
    (d / "val.canal").write_bytes((RACINE / CORPUS / "val.canal").read_bytes())
    return d


def main() -> None:
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("point", nargs="?", default=None)
    ap.add_argument("--archive", action="store_true",
                    help="rejouer la référence archivée 2,7856 (propre512-8k) au lieu de "
                         "la référence active 2,6835 (142m_rope_8k)")
    ap.add_argument("--mode", choices=("non-regression", "chantier", "mesure"),
                    default="non-regression")
    ap.add_argument("--json", default=None)
    ap.add_argument("--longueur", type=int, default=1024)
    ap.add_argument("--seuil", type=float, default=SEUIL_CHANTIER)
    ap.add_argument("--non-regression", type=float, default=SEUIL_NR)
    ap.add_argument("--sans-controle", action="store_true")
    a = ap.parse_args()
    t_debut = time.time()
    py = os.environ.get("N2_PYTHON") or f"{os.environ.get('HOME', '')}/gpu-env/bin/python"

    ref = reference_epinglee("archive" if a.archive else "active")
    point_arg = a.point if a.point is not None else ref["pt"]
    point = pathlib.Path(point_arg)
    if not point.is_absolute():
        point = RACINE / point
    if not point.is_file():
        echec(f"checkpoint absent : {point_arg}")
    if a.longueur != 1024 and a.mode != "mesure":
        echec(f"les seuils sont calibrés à 1 024 octets, pas à {a.longueur} : utiliser --mode mesure", 2)

    t_sha = time.time()
    sha_pt = sha256(point)
    octets_pt = point.stat().st_size
    reference = sha_pt == ref["sha256"]
    sidecar = None
    sidecar_pt = point.with_name(point.name + ".json")
    if sidecar_pt.is_file():
        sidecar = json.loads(sidecar_pt.read_text(encoding="utf-8"))

    # — identité du corpus : un corpus changé invalide le chiffre sans le dire —
    val_pt, canal_pt = RACINE / CORPUS / "val.txt", RACINE / CORPUS / "val.canal"
    test_pt, test_canal = RACINE / CORPUS / "test.txt", RACINE / CORPUS / "test.canal"
    for p in (val_pt, canal_pt, test_pt, test_canal):
        if not p.is_file():
            echec(f"corpus absent : {p.relative_to(RACINE)}")
    sha_val, sha_test = sha256(val_pt), sha256(test_pt)
    corpus_ok = sha_val == SHA_VAL and sha_test == SHA_TEST
    if not corpus_ok:
        echec(f"corpus modifié : val.txt {sha_val[:16]}… (attendu {SHA_VAL[:16]}…), "
              f"test.txt {sha_test[:16]}… (attendu {SHA_TEST[:16]}…) — mettre à jour les constantes", 2)

    # — ce que la porte vérifie du checkpoint —
    conformes = []
    if sidecar is None:
        conformes.append("sidecar .pt.json absent")
    else:
        for cle, attendu in (("parametres", ref["params"]), ("window", ref["window"]),
                             ("positions", ref["positions"]), ("corpus", ref["corpus"])):
            if sidecar.get(cle) != attendu:
                conformes.append(f"sidecar {cle}={sidecar.get(cle)!r} (attendu {attendu!r})")
    if reference and octets_pt != ref["octets"]:
        conformes.append(f"taille {mille(octets_pt)} o (attendu {mille(ref['octets'])} o)")
    identite_conforme = reference and not conformes

    # — les mesures (le mètre est appelé 4 fois : une charge de modèle par appel) —
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="porte-n2-"))
    mesures, durees = {}, {}
    try:
        l = a.longueur
        print("=== PORTE N2 — perplexité RoPE à %s octets sur le corpus propre ===" % mille(l))
        print(f"  point        : {point_arg} ({mille(octets_pt)} o)")
        print(f"  sha256       : {sha_pt[:16]}…{sha_pt[-4:]}"
              + (f"  (référence épinglée : {ref['nom']})" if reference else "  (HORS RÉFÉRENCE)"))
        if sidecar is not None:
            champs = [str(sidecar.get("modele", "?")),
                      f"{mille(int(sidecar.get('parametres', 0)))} paramètres"]
            for cle in ("window", "positions", "corpus"):
                if sidecar.get(cle) is not None:
                    champs.append(f"{cle} {sidecar[cle]}")
            print("  sidecar      : " + " · ".join(champs))
        print(f"  corpus       : {CORPUS}/val.txt ({mille(OCTETS_VAL)} o, sha256 {sha_val[:8]}…)")
        print(f"  mètre        : {METER} --rope ({N_LOTS} lots × {FENETRES} fenêtres, canal fourni)")

        t0 = time.time()
        mesures["val"], durees["val"] = mesure(py, str(point), f"{CORPUS}", l, "val", tmp)
        print(f"  {'val':<5} {mille(l):>5} : {fr(mesures['val'])}"
              f"   ({durees['val']:.1f} s)", flush=True)

        if not a.sans_controle:
            mesures["val_bis"], durees["val_bis"] = mesure(
                py, str(point), f"{CORPUS}", l, "val-bis", tmp)
            print(f"  {'val':<5} {mille(l):>5} : {fr(mesures['val_bis'])}"
                  f"   ({durees['val_bis']:.1f} s, exécution 2)", flush=True)
            mesures["test"], durees["test"] = mesure(
                py, str(point), str(dossier_test(tmp)), l, "test", tmp)
            print(f"  {'test':<5} {mille(l):>5} : {fr(mesures['test'])}   ({durees['test']:.1f} s)")
            mesures["permute"], durees["permute"] = mesure(
                py, str(point), str(dossier_permute(tmp)), l, "permute", tmp)
            print(f"  {'perm.':<5} {mille(l):>5} : {fr(mesures['permute'])}"
                  f"   ({durees['permute']:.1f} s, graine {PERM_GRAINE}, même canal)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # — contrôles —
    anomalies: list[tuple[str, str]] = []   # (famille, message) ; tout est rouge (code 1)
    avertissements: list[str] = []
    if not a.sans_controle:
        if mesures["val_bis"] != mesures["val"]:
            anomalies.append(("determinisme",
                              f"deux exécutions identiques donnent {fr(mesures['val'])} et "
                              f"{fr(mesures['val_bis'])}"))
        if not mesures["permute"] > PERM_SEUIL:
            anomalies.append(("permutation",
                              f"la validation permutée donne {fr(mesures['permute'])} "
                              f"(≤ {fr(PERM_SEUIL, 0)}) : le mètre ne mesure plus l'ordre"))
        test_sup = mesures["test"] > mesures["val"]
        if not test_sup:
            avertissements.append(
                f"test ({fr(mesures['test'])}) ≤ val ({fr(mesures['val'])}) : vérifier le split")
    else:
        test_sup = None

    ecart_ref = (abs(mesures["val"] - ref["val"])
                 if reference and a.longueur == 1024 else None)
    if ecart_ref is not None and ecart_ref > TOL_REF:
        anomalies.append(("coherence",
                          f"le chiffre publié est {fr(ref['val'])} ; la mesure donne "
                          f"{fr(mesures['val'])} (écart {fr(ecart_ref)} > {fr(TOL_REF, 2)}) "
                          f"— le mètre ou le checkpoint a bougé"))
    if a.mode in ("non-regression", "chantier"):
        if not reference:
            anomalies.append(("identite",
                              f"checkpoint hors référence ({sha_pt[:16]}… ; référence {ref['nom']} "
                              f"{ref['sha256'][:16]}…) : la non-régression ne porte que sur "
                              f"{ref['pt']} ; utiliser --mode mesure pour un chiffre sans verdict"
                              + (" (ou --archive pour l'ancien point 2,7856)" if ref["nom"] == "active" else "")))
        elif not identite_conforme:
            anomalies.append(("identite", "identité de la référence non conforme : "
                              + " ; ".join(conformes)))

    non_regression = mesures["val"] <= a.non_regression
    chantier = mesures["val"] < a.seuil
    if a.mode == "non-regression" and not non_regression:
        anomalies.append(("seuil",
                          f"régression : PPL {fr(mesures['val'])} > {fr(a.non_regression, 2)}"))
    if a.mode == "chantier" and not chantier:
        anomalies.append(("seuil",
                          f"porte chantier non atteinte : PPL {fr(mesures['val'])} ≥ seuil "
                          f"{fr(a.seuil, 2)} (manque {fr(mesures['val'] - a.seuil)})"))

    # — le verdict, et l'écart au seuil scientifique toujours dit —
    manque = mesures["val"] - a.seuil
    marge = a.non_regression - mesures["val"]
    # Les anomalies mesurées sont rouges (1) ; l'absence d'artefact ou de mètre sort en 2
    # **avant** toute mesure (echec), jamais 0.
    code = 1 if anomalies else 0

    morceaux = []
    if not a.sans_controle:
        morceaux.append("déterminisme " + ("identique" if mesures["val"] == mesures["val_bis"] else "DIFFÉRENT"))
        morceaux.append("permutation " + ("sensible" if mesures["permute"] > PERM_SEUIL else "INSENSIBLE"))
        morceaux.append("test " + ("au-dessus du val" if test_sup else "SOUS le val"))
    if ecart_ref is not None:
        morceaux.append(f"référence {ref['nom']} {fr(ref['val'])} (écart {fr(ecart_ref)})")
    if morceaux:
        print("  contrôles    : " + " · ".join(morceaux))

    if a.mode == "mesure":
        print("  seuils         : non appliqués (--mode mesure) — aucun verdict de seuil")
    else:
        print(f"  non-régression : {fr(mesures['val'])} ≤ {fr(a.non_regression, 2)} — "
              + ("tenue" if non_regression else "ROUGE") + f" (marge {fr(marge)})")
        print(f"  seuil chantier : {fr(mesures['val'])} < {fr(a.seuil, 2)} — "
              + ("atteint" if chantier else f"non atteint, manque {fr(manque)}")
              + (" (appliqué)" if a.mode == "chantier" else " (statut absolu, non appliqué ici)"))

    if sidecar is None:
        avertissements.append("sidecar .pt.json absent : architecture non vérifiée")
    elif sidecar.get("positions") != METER_POSITIONS:
        avertissements.append(
            "le mètre --rope ne mesure pas l'architecture du checkpoint "
            f"(sidecar : positions={sidecar.get('positions')!r}, "
            f"window={sidecar.get('window')!r}) : chiffre non comparable à une mesure de la porte")
    if a.longueur != 1024:
        avertissements.append(
            f"mesure à {mille(a.longueur)} octets : les références publiées et les seuils "
            f"sont calibrés à 1 024 — chiffre d'exploration")

    for m in avertissements:
        print(f"  ⚠️  {m}")
    for _, m in anomalies:
        print(f"  ❌ {m}")

    if code == 0:
        if a.mode == "chantier":
            raison = (f"porte tenue : PPL {fr(mesures['val'])} < {fr(a.seuil, 2)} "
                      f"(marge {fr(a.seuil - mesures['val'])})")
        elif a.mode == "mesure":
            raison = f"mesure établie : PPL {fr(mesures['val'])} ; aucun seuil appliqué"
        else:
            raison = (f"non-régression tenue : {fr(mesures['val'])} ≤ {fr(a.non_regression, 2)} ; "
                      f"le seuil scientifique reste à {fr(manque)}")
        print(f"  ✅ porte-n2 : {raison}")
    else:
        print(f"  ❌ porte-n2 : {anomalies[0][1]}")

    # — le JSON —
    if a.json:
        sortie = pathlib.Path(a.json)
        if not sortie.is_absolute():
            sortie = RACINE / sortie
        sortie.parent.mkdir(parents=True, exist_ok=True)
        json_ck = {
            "chemin": point_arg,
            "octets": octets_pt,
            "sha256": sha_pt,
            "reference": reference,
            "reference_nom": ref["nom"] if reference else None,
            "sha256_attendu": ref["sha256"],
            "sidecar": sidecar,
            "sidecar_conforme": (not conformes) if reference else None,
            "metre_conforme": (sidecar is not None
                               and sidecar.get("positions") == METER_POSITIONS),
        }
        if reference and conformes:
            json_ck["ecarts_identite"] = conformes
        ref_json = {
            "nom": ref["nom"], "pt": ref["pt"], "sha256": ref["sha256"],
            "octets": ref["octets"], "parametres": ref["params"],
            "window": ref["window"], "positions": ref["positions"],
            "corpus": ref["corpus"], "val_1024": ref["val"],
            "test_1024": ref["test"], "tolerance": TOL_REF,
        }
        arch = reference_epinglee("archive")
        arch_json = {
            "nom": arch["nom"], "pt": arch["pt"], "sha256": arch["sha256"],
            "octets": arch["octets"], "parametres": arch["params"],
            "window": arch["window"], "positions": arch["positions"],
            "corpus": arch["corpus"], "val_1024": arch["val"],
            "test_1024": arch["test"],
        }
        donnees = {
            "porte": "porte-n2",
            "version": 2,
            "date_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "duree_s": round(time.time() - t_debut, 1),
            "mode": a.mode,
            "commande": " ".join(["tools/porte-n2.sh"] + sys.argv[1:]),
            "reference_active": ref_json,
            "archive": arch_json,
            "checkpoint": json_ck,
            "corpus": {
                "repertoire": CORPUS,
                "val": {"fichier": f"{CORPUS}/val.txt", "octets": OCTETS_VAL,
                        "sha256": sha_val, "sha256_attendu": SHA_VAL, "conforme": True},
                "test": {"fichier": f"{CORPUS}/test.txt", "octets": test_pt.stat().st_size,
                         "sha256": sha_test, "sha256_attendu": SHA_TEST, "conforme": True},
                "manifeste": "reports/corpus-propre.json",
                "contamination_val": 0.0,
            },
            "metre": {"script": METER, "positions": "rope", "longueur": a.longueur,
                      "n_lots": N_LOTS, "fenetres": FENETRES, "canal": "fourni"},
            "mesures": mesures,
            "durees_s": {k: round(v, 1) for k, v in durees.items()},
            "controles": {
                "determinisme": (mesures["val"] == mesures["val_bis"]
                                 if not a.sans_controle else None),
                "permutation": ({"graine": PERM_GRAINE, "ppl": mesures["permute"],
                                 "seuil": PERM_SEUIL,
                                 "sensible": mesures["permute"] > PERM_SEUIL}
                                if not a.sans_controle else None),
                "test_superieur_val": test_sup,
                "reference": ({"nom": ref["nom"],
                               "attendu_val_1024": ref["val"], "ecart": ecart_ref,
                               "attendu_test_1024": ref["test"],
                               "test": mesures.get("test"),
                               "tolerance": TOL_REF,
                               "coherente": ecart_ref <= TOL_REF}
                              if ecart_ref is not None else None),
            },
            "seuils": {"non_regression": a.non_regression, "chantier": a.seuil},
            "verdict": {
                "code": code,
                "seuils_appliques": a.mode != "mesure",
                "non_regression": non_regression if a.mode != "mesure" else None,
                "marge_non_regression": round(marge, 4) if a.mode != "mesure" else None,
                "porte_chantier_atteinte": chantier if a.mode != "mesure" else None,
                "manque_chantier": round(manque, 4) if a.mode != "mesure" else None,
                "anomalies": [m for _, m in anomalies],
                "avertissements": avertissements,
            },
            "limites": LIMITES,
        }
        sortie.write_text(json.dumps(donnees, ensure_ascii=False, indent=1) + "\n",
                          encoding="utf-8")
        try:
            affichage = sortie.relative_to(RACINE)
        except ValueError:
            affichage = sortie
        print(f"  json         : {affichage}")

    sys.exit(code)


if __name__ == "__main__":
    main()
