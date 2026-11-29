#!/usr/bin/env python3
"""etat_ocr.py — l'état de la campagne OCR, à tout moment.

POURQUOI. La campagne `ocr_scans.py` écrit une ligne par document dans
`work/dossier-vivant/ocr-index.jsonl` mais ne dit pas, à la demande, où elle en est : combien de
documents, lesquels ont échoué et pourquoi, quelles langues, quelle couverture, quel débit. Ce
script lit l'index, le confronte à la file des scans attendus et rend l'état — pour le suivi
humain et pour la fiche finale.

LE DISPOSITIF. `work/dossier-vivant/ocr-index.jsonl` (les lignes) ; `work/dossier-vivant/index.jsonl`
(la file des « texte vide », dédupliquée) ; `ps` (le processus vivant, son démarrage) ;
`reports/ocr-campagne-etat.json` (l'artefact).

USAGE.
  python3 tools/etat_ocr.py            # l'état, en clair
  python3 tools/etat_ocr.py --json     # l'artefact complet
"""

import json
import pathlib
import subprocess
import sys
import time
from collections import Counter

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from tools.ocr_scans import scans  # noqa: E402

VIVANT = RACINE / "work/dossier-vivant"
INDEX = VIVANT / "ocr-index.jsonl"
SORTIE = RACINE / "reports/ocr-campagne-etat.json"
OCR = RACINE / "work/ocr/root/usr/bin/tesseract"


def processus():
    try:
        r = subprocess.run(["ps", "-eo", "pid,lstart,etime,cmd"], capture_output=True, text=True)
        for l in r.stdout.splitlines():
            if "ocr_scans.py" in l and "grep" not in l:
                return l.strip()
    except Exception:
        pass
    return None


def lire():
    lignes, erreurs = [], []
    if not INDEX.exists():
        return lignes, erreurs
    for l in INDEX.read_text(encoding="utf-8").splitlines():
        if not l.strip():
            continue
        try:
            d = json.loads(l)
        except Exception:
            continue
        (erreurs if d.get("erreur") else lignes).append(d)
    return lignes, erreurs


def pages_pdf(chemin):
    """(pages, côté max en points) — pdfinfo ; (0, 0) si illisible."""
    try:
        r = subprocess.run(["pdfinfo", str(chemin)], capture_output=True, text=True, timeout=20)
        n, taille = 0, 0.0
        for l in r.stdout.splitlines():
            if l.startswith("Pages:"):
                n = int(l.split()[1])
            elif l.startswith("Page size:"):
                # « Page size: 10.96 x 13.95 pts »
                try:
                    a, b = l.split(":", 1)[1].split("pts")[0].split("x")
                    taille = max(float(a), float(b))
                except Exception:
                    pass
        return n, taille
    except Exception:
        return 0, 0.0


def classer_erreurs(erreurs, chemins):
    """Sépare les PDF sans pages (corrompus, à re-télécharger) des pages sans texte."""
    classes = {}
    for e in erreurs:
        p = chemins.get(e.get("id"))
        n, taille = pages_pdf(p) if p else (0, 0.0)
        if n <= 0:
            k = "sans pages (pdfinfo)"
        elif 0 < taille < 72:
            k = "page minuscule (< 1 pouce)"
        else:
            k = "pages présentes, texte < 50 car."
        classes[k] = classes.get(k, 0) + 1
    return dict(sorted(classes.items(), key=lambda kv: -kv[1]))


def mediane(xs):
    xs = sorted(xs)
    if not xs:
        return None
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2


def etat():
    attendus = scans()
    lignes, erreurs = lire()
    ids_ok = {x.get("id") for x in lignes}
    ids_err = {x.get("id") for x in erreurs}
    faits = ids_ok | ids_err
    restants = [x for x in attendus if x.get("id") not in faits]

    chemins = {x.get("id"): x.get("path") for x in attendus}
    sources = {}
    for x in lignes:
        d = sources.setdefault(x.get("source") or "?", {"succes": 0, "erreurs": 0})
        d["succes"] += 1
    for x in erreurs:
        d = sources.setdefault(x.get("source") or "?", {"succes": 0, "erreurs": 0})
        d["erreurs"] += 1
    nb_lignes = len(lignes) + len(erreurs)
    par_langue = Counter(x.get("langue") or "?" for x in lignes)
    par_erreur = Counter(x.get("erreur") or "?" for x in erreurs)
    couvs = [float(x["couverture"]) for x in lignes if x.get("couverture") is not None]
    jetons = [int(x["jetons"]) for x in lignes if x.get("jetons")]
    pages = [int(x["pages"]) for x in lignes if x.get("pages")]
    ms = [int(x["ms"]) for x in lignes + erreurs if x.get("ms") is not None]

    # les succès sont triés par ms : la médiane des 20 derniers estime le débit courant
    recent = [int(x["ms"]) for x in lignes[-20:] if x.get("ms") is not None]
    med_recent = mediane(recent)
    reste_s = (med_recent / 1000.0 * len(restants)) if med_recent is not None else None

    return {
        "heure": time.strftime("%Y-%m-%d %H:%M:%S"),
        "attendus": len(attendus),
        "faits": len(faits),
        "succes": len(lignes),
        "erreurs": len(erreurs),
        "restants": len(restants),
        "lignes": nb_lignes,
        "distincts": len(faits),
        "doublons": nb_lignes - len(faits),
        "par_source": sources,
        "langues": dict(par_langue.most_common()),
        "erreurs_par_type": dict(par_erreur.most_common()),
        "erreurs_classees": classer_erreurs(erreurs, chemins),
        "couverture_moyenne": round(sum(couvs) / len(couvs), 4) if couvs else None,
        "couverture_mediane": round(mediane(couvs), 4) if couvs else None,
        "jetons_total": sum(jetons),
        "pages_total": sum(pages),
        "ms_mediane": round(mediane(ms), 1) if ms else None,
        "ms_p90": sorted(ms)[int(0.9 * (len(ms) - 1))] if ms else None,
        "ms_median_recent": round(med_recent, 1) if med_recent else None,
        "reste_estime_h": round(reste_s / 3600.0, 1) if reste_s else None,
        "processus": processus(),
        "tesseract": str(OCR) if OCR.exists() else None,
    }


def principal() -> int:
    e = etat()
    if "--json" in sys.argv:
        SORTIE.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
        print(json.dumps(e, ensure_ascii=False, indent=1))
        return 0
    print(f"{e['faits']}/{e['attendus']} faits · {e['succes']} succès · {e['erreurs']} erreurs · "
          f"{e['restants']} restants")
    print(f"lignes {e['lignes']} · distincts {e['distincts']} · doublons {e['doublons']}")
    print(f"par source : {e['par_source']}")
    print(f"langues : {e['langues']}")
    print(f"erreurs : {e['erreurs_par_type']}")
    print(f"classées : {e['erreurs_classees']}")
    print(f"couverture : moy {e['couverture_moyenne']} · médiane {e['couverture_mediane']} · "
          f"{e['pages_total']} pages · {e['jetons_total']} jetons")
    print(f"temps : médiane {e['ms_mediane']} ms · p90 {e['ms_p90']} ms · "
          f"récent {e['ms_median_recent']} ms · reste estimé {e['reste_estime_h']} h")
    print(f"processus : {e['processus'] or 'AUCUN'}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
