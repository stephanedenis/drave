#!/usr/bin/env python3
"""corpus_propre_large.py — assembler un corpus propre élargi, sans fuite dans la référence.

POURQUOI. `reports/rapport-n2-porte-propre-142m.md` § 5 nomme le levier suivant : un corpus
propre plus large que `data/corpus_propre/train.txt` (3,24 Mo). Les sources propres locales
existent déjà (`corpus_propre/train.txt`, `corpus_litt_propre/train.txt`,
`wiki_fr/propre/train.txt`) ; ce script les assemble en flux, **borne la mémoire** et
**exclut toute ligne contenant une fenêtre de 128 octets de `data/corpus_propre/{val,test}.txt`**
(la validation et le test de référence restent inchangés, jamais copiés ni modifiés).

MÉTHODE.
- Lecture ligne à ligne (jamais le fichier entier en mémoire), échantillonnage déterministe
  par blocs répartis dans le fichier source quand `--source CHEMIN:OCTETS` borne la lecture.
- Index des fenêtres de 128 octets de val/test : hachages Python (set d'entiers, ~25 Mo pour
  360 000 fenêtres) + vérification exacte des octets dans les deux fichiers de référence
  (aucun faux positif dû à une collision de hachage).
- Filtre en flux avec contexte des `fenetre - 1` derniers octets : une fenêtre coupée par un
  saut de ligne ou par un bloc est vue ; toute ligne touchée par une fenêtre de référence est
  retirée. Sont aussi retirées les lignes exactes (≥ 64 o, `.strip()`) de val/test, l'unité du
  contrôle `doublons_entre_splits` de `verifie_contamination.py` (sinon 13 + 6 lignes courtes
  héritées de `corpus_propre/train.txt` resteraient). Mémoire bornée par `fenetre` + une ligne.
- Vérification finale par l'outil existant `tools/verifie_contamination.py` (CLI, fenêtre 128,
  pas 64, échantillon 0 = toutes les fenêtres de val et test) ; le script échoue si une
  fenêtre est trouvée.
- Canal optionnel (`--canal`) par l'outil existant `tools/canal_structure.py`, sans frontières
  (même réglage que `data/corpus_propre/train.canal`, vérifié à l'octet près).
- Contrôle négatif intégré (`autocontrole`) : une source synthétique contaminée est filtrée et
  la fenêtre disparaît.

Usage :
  python3 tools/corpus_propre_large.py \\
      --source data/corpus_propre/train.txt \\
      --source data/corpus_litt_propre/train.txt \\
      --source data/wiki_fr/propre/train.txt:10485760 \\
      --sortie data/corpus_propre_large/train.txt --canal \\
      --manifeste reports/corpus-propre-large.json
"""
from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import math
import pathlib
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
FENETRE = 128
BLOC_ECHANTILLON = 2 * 1024 * 1024
PAS_VERIF = 64
UNITE_PASSAGE = "ligne non vide (texte hors séparateurs)"


def rel(chemin: pathlib.Path) -> str:
    p = pathlib.Path(chemin).resolve()
    try:
        return p.relative_to(RACINE).as_posix()
    except ValueError:
        return p.as_posix()


def sha256_fichier(chemin: pathlib.Path, bloc: int = 4 * 1024 * 1024) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        while True:
            b = f.read(bloc)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def parse_source(spec: str) -> tuple[pathlib.Path, int | None]:
    """`chemin` ou `chemin:octets` (plafond de lecture, échantillonné)."""
    chemin, sep, cap = spec.rpartition(":")
    if sep and cap.isdigit() and chemin:
        return pathlib.Path(chemin), int(cap)
    return pathlib.Path(spec), None


def index_reference(blobs: list[bytes], fenetre: int = FENETRE):
    """Hachages de toutes les fenêtres de référence + nombre total de fenêtres."""
    vus: set[int] = set()
    total = 0
    for b in blobs:
        n = max(0, len(b) - fenetre + 1)
        total += n
        for i in range(n):
            vus.add(hash(b[i:i + fenetre]))
    return vus, total


def filtre_contamination(lignes, blobs: list[bytes], fenetre: int = FENETRE,
                         vus: set[int] | None = None, stats: dict | None = None,
                         ref_lignes: set[bytes] | None = None):
    """Générateur : rend les lignes sans fenêtre ni ligne exacte de référence.

    Une fenêtre de `fenetre` octets peut traverser un saut de ligne ou une ligne ; toutes les
    lignes qu'elle touche sont marquées exclues. Une ligne dont la version `.strip()` (≥ 64 o)
    est dans la référence est aussi exclue (doublon de ligne du vérificateur existant).
    La mémoire est bornée par `fenetre` + une ligne.
    """
    if stats is None:
        stats = {}
    for cle in ("fenetres_trouvees", "lignes_exclues", "octets_exclus",
                "lignes_doublons", "octets_doublons"):
        stats.setdefault(cle, 0)
    if vus is None:
        vus, _ = index_reference(blobs, fenetre)
    if ref_lignes is None:
        ref_lignes = {l.strip() for b in blobs for l in b.split(b"\n")
                      if len(l.strip()) >= 64}
    W = fenetre
    pending: list[list] = []   # [octets de la ligne, sale?]
    total = 0
    for brut in lignes:
        if not brut:
            continue
        old = total
        doublon = len(brut.strip()) >= 64 and brut.strip() in ref_lignes
        if doublon:
            stats["lignes_doublons"] += 1
            stats["octets_doublons"] += len(brut)
        pending.append([brut, doublon])
        total += len(brut)
        combined = b"".join(p[0] for p in pending)
        start_min = max(0, old - W + 1)
        start_max = len(combined) - W
        if start_max >= start_min:
            ends, acc = [], 0
            for l, _ in pending:
                acc += len(l)
                ends.append(acc)
            for pos in range(start_min, start_max + 1):
                w = combined[pos:pos + W]
                if hash(w) in vus and any(w in b for b in blobs):
                    stats["fenetres_trouvees"] += 1
                    fin = pos + W
                    i = bisect.bisect_right(ends, pos)
                    while i < len(pending):
                        debut = ends[i - 1] if i else 0
                        if debut >= fin:
                            break
                        pending[i][1] = True
                        i += 1
        while pending and (total - len(pending[0][0])) >= W - 1:
            l, sale = pending.pop(0)
            total -= len(l)
            if sale:
                stats["lignes_exclues"] += 1
                stats["octets_exclus"] += len(l)
            else:
                yield l
    for l, sale in pending:
        if sale:
            stats["lignes_exclues"] += 1
            stats["octets_exclus"] += len(l)
        else:
            yield l


def iter_lignes_source(chemin: pathlib.Path, cap: int | None, bloc: int, meta: dict):
    """Lignes d'un fichier entier, ou d'un échantillon déterministe de `cap` octets."""
    taille = chemin.stat().st_size
    meta["octets_source"] = taille
    if cap is None or cap >= taille:
        meta["echantillonnage"] = "fichier entier"
        meta["blocs"] = [{"offset": 0, "octets": taille}]
        with chemin.open("rb") as f:
            for ligne in f:
                yield ligne
        return
    if cap <= 0 or taille <= 0:
        meta["echantillonnage"] = "vide"
        meta["blocs"] = []
        return
    bloc = max(1, min(bloc, cap))
    n = max(1, math.ceil(cap / bloc))
    if n == 1:
        offsets = [max(0, (taille - bloc) // 2)]
    else:
        offsets = [round(i * (taille - bloc) / (n - 1)) for i in range(n)]
    meta["echantillonnage"] = (f"{n} blocs de {bloc} o répartis (offsets linéaires, "
                               "coupés à la fin de ligne)")
    meta["blocs"] = []
    dernier_fin = 0
    with chemin.open("rb") as f:
        for o in offsets:
            o = max(o, dernier_fin)
            if o >= taille:
                break
            f.seek(o)
            if o > 0:
                f.readline()          # ne jamais commencer au milieu d'une ligne
            debut = f.tell()
            b = f.read(bloc)
            if not b:
                break
            coupe = b.rfind(b"\n")
            if coupe >= 0:
                b = b[:coupe + 1]
            else:
                # ligne plus longue que le bloc : terminer la ligne pour rester aligné
                reste = f.readline()
                b += reste
            fin = debut + len(b)
            if fin <= dernier_fin:
                continue
            dernier_fin = fin
            meta["blocs"].append({"offset": debut, "octets": len(b)})
            for ligne in b.splitlines(keepends=True):
                yield ligne


def autocontrole(fenetre: int = FENETRE) -> dict:
    """Contrôle négatif : une référence injectée dans une source est bien exclue."""
    ref = (b"REFERENCE-CONTAMINATION-EXACTE-" + bytes(range(33, 127))) * 8
    extrait = ref[20:240]
    source = b"ligne propre 1\n" + b"debut " + extrait + b" fin\n" + b"ligne propre 2\n"
    fen = ref[20:20 + fenetre]
    stats: dict = {}
    sortie = b"".join(filtre_contamination(source.splitlines(keepends=True), [ref],
                                           fenetre, None, stats))
    avant = fen in source
    apres = fen in sortie
    propre = b"ligne propre 1\n" in sortie and b"ligne propre 2\n" in sortie
    return {
        "description": "source synthétique : 1 ligne contient 220 o de la référence, "
                       "fenêtre de 128 o",
        "lignes_source": 3,
        "lignes_exclues": stats["lignes_exclues"],
        "fenetres_detectees": stats["fenetres_trouvees"],
        "fenetre_presente_avant_exclusion": avant,
        "fenetre_presente_apres_exclusion": apres,
        "lignes_propres_conservees": propre,
        "passe": bool(avant and not apres and propre and stats["lignes_exclues"] == 1),
    }


def ecrit_json_strict(chemin: pathlib.Path, objet: dict) -> None:
    texte = json.dumps(objet, ensure_ascii=False, indent=1, allow_nan=False) + "\n"
    json.loads(texte, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte, encoding="utf-8")


def construire(args) -> dict:
    ref_dir = pathlib.Path(args.reference)
    if not ref_dir.is_absolute():
        ref_dir = RACINE / ref_dir
    val = ref_dir / "val.txt"
    test = ref_dir / "test.txt"
    val_b, test_b = val.read_bytes(), test.read_bytes()
    blobs = [val_b, test_b]
    W = args.fenetre
    vus, n_fenetres_ref = index_reference(blobs, W)
    ref_lignes = {l.strip() for b in blobs for l in b.split(b"\n")
                  if len(l.strip()) >= 64}

    sortie = pathlib.Path(args.sortie)
    if not sortie.is_absolute():
        sortie = RACINE / sortie
    sortie.parent.mkdir(parents=True, exist_ok=True)
    tmp = sortie.with_name(sortie.name + ".tmp")
    h_sortie = hashlib.sha256()
    octets_sortie = 0
    sources = []

    with tmp.open("wb") as f_out:
        for spec in args.source:
            chemin, cap = parse_source(spec)
            if not chemin.is_absolute():
                chemin = RACINE / chemin
            if not chemin.is_file():
                raise FileNotFoundError(f"source introuvable : {chemin}")
            meta: dict = {}
            stats = {"fenetres_trouvees": 0, "lignes_exclues": 0, "octets_exclus": 0,
                     "lignes_doublons": 0, "octets_doublons": 0}
            lignes_lues = lignes_vides = passages_gardes = 0
            h_contrib = hashlib.sha256()
            octets_contrib = 0
            dernier = b""
            lignes = iter_lignes_source(chemin, cap, args.bloc_echantillon, meta)
            for ligne in filtre_contamination(lignes, blobs, W, vus, stats, ref_lignes):
                f_out.write(ligne)
                h_contrib.update(ligne)
                h_sortie.update(ligne)
                octets_contrib += len(ligne)
                octets_sortie += len(ligne)
                lignes_lues += 1
                if ligne.strip():
                    passages_gardes += 1
                else:
                    lignes_vides += 1
                dernier = ligne[-1:]
            separateur = 0
            if octets_contrib and dernier != b"\n":
                f_out.write(b"\n")
                h_contrib.update(b"\n")
                h_sortie.update(b"\n")
                octets_contrib += 1
                octets_sortie += 1
                separateur = 1
            sources.append({
                "chemin": rel(chemin),
                "sha256_source": sha256_fichier(chemin),
                "octets_source": meta.get("octets_source", 0),
                "plafond_octets": cap,
                "echantillonnage": meta.get("echantillonnage"),
                "blocs_echantillonnes": meta.get("blocs", []),
                "sha256_retenu": h_contrib.hexdigest(),
                "octets_retenus": octets_contrib,
                "passages": passages_gardes,
                "lignes_vides": lignes_vides,
                "lignes_exclues": stats["lignes_exclues"],
                "octets_exclus": stats["octets_exclus"],
                "lignes_doublons_exactes": stats["lignes_doublons"],
                "octets_doublons_exactes": stats["octets_doublons"],
                "fenetres_reference_detectees": stats["fenetres_trouvees"],
                "octets_separateur_ajoute": separateur,
            })
    if tmp.stat().st_size != octets_sortie:
        raise RuntimeError("taille écrite incohérente")
    tmp.replace(sortie)
    sha_sortie = h_sortie.hexdigest()
    passages_total = sum(s["passages"] for s in sources)
    lignes_vides_total = sum(s["lignes_vides"] for s in sources)
    exclus_total = sum(s["lignes_exclues"] for s in sources)
    octets_exclus_total = sum(s["octets_exclus"] for s in sources)
    doublons_total = sum(s["lignes_doublons_exactes"] for s in sources)
    octets_doublons_total = sum(s["octets_doublons_exactes"] for s in sources)
    fenetres_detectees = sum(s["fenetres_reference_detectees"] for s in sources)

    canal_info = None
    if args.canal:
        canal = sortie.with_suffix(".canal")
        subprocess.run([sys.executable, str(RACINE / "tools/canal_structure.py"),
                        "--entree", str(sortie), "--sortie", str(canal)],
                       check=True, cwd=RACINE, stdout=subprocess.DEVNULL)
        if canal.stat().st_size != octets_sortie:
            raise RuntimeError("canal de taille différente du texte")
        canal_info = {
            "chemin": rel(canal),
            "outil": "tools/canal_structure.py",
            "frontieres": False,
            "octets": canal.stat().st_size,
            "sha256": sha256_fichier(canal),
        }

    commande = [sys.executable, "tools/verifie_contamination.py",
                "--train", str(sortie),
                "--val", str(val), "--test", str(test),
                "--eval", str(val), "--eval", str(test),
                "--fenetre", str(W), "--pas", str(PAS_VERIF), "--echantillon", "0"]
    if args.verification_json:
        vj = pathlib.Path(args.verification_json)
        if not vj.is_absolute():
            vj = RACINE / vj
        vj.parent.mkdir(parents=True, exist_ok=True)
        commande += ["--sortie", str(vj)]
    proc = subprocess.run(commande, check=True, cwd=RACINE,
                          capture_output=True, text=True)
    verif = json.loads(proc.stdout)
    contam = {}
    for r in verif["recouvrement_eval"]:
        nom = "val" if r["fichier"] == "val.txt" else "test"
        contam[nom] = {"fenetre": r["fenetre"], "fenetres": r["fenetres"],
                       "contaminees": r["trouvees"], "taux": r["taux"]}
        if r["trouvees"] != 0:
            raise RuntimeError(f"contamination résiduelle {nom} : {r['trouvees']}/{r['fenetres']}")
    for nom, d in verif["doublons_entre_splits"]["par_split"].items():
        if d["doublons"] != 0:
            raise RuntimeError(f"doublons de lignes résiduels {nom} : {d['doublons']}/{d['troncons']}")

    controle = autocontrole(W)
    if not controle["passe"]:
        raise RuntimeError("contrôle négatif en échec")
    manifeste = {
        "schema": "corpus-propre-large/v1",
        "sortie": rel(sortie),
        "split": {
            "train": rel(sortie),
            "val": rel(val) + " (référence, non copiée)",
            "test": rel(test) + " (référence, non copiée)",
            "note": "val/test de référence inchangés ; seule la partition train est écrite",
        },
        "octets": octets_sortie,
        "sha256": sha_sortie,
        "passages": passages_total,
        "unite_passage": UNITE_PASSAGE,
        "lignes_vides": lignes_vides_total,
        "sources": sources,
        "reference": {
            "repertoire": rel(ref_dir),
            "val": {"chemin": rel(val), "octets": len(val_b),
                    "sha256": hashlib.sha256(val_b).hexdigest()},
            "test": {"chemin": rel(test), "octets": len(test_b),
                     "sha256": hashlib.sha256(test_b).hexdigest()},
            "fenetre_octets": W,
            "fenetres_analysees": n_fenetres_ref,
        },
        "exclusion_contamination": {
            "methode": "fenêtres exactes de 128 o (toutes positions) de val+test ; toute "
                       "ligne touchée est retirée ; toute ligne exacte ≥ 64 o (.strip()) de "
                       "val+test est aussi retirée (unité de doublons_entre_splits) ; "
                       "contexte fenetre-1 en flux",
            "fenetres_reference": n_fenetres_ref,
            "fenetres_detectees_dans_sources": fenetres_detectees,
            "lignes_doublons_exactes_exclues": doublons_total,
            "octets_doublons_exactes_exclus": octets_doublons_total,
            "lignes_exclues": exclus_total,
            "octets_exclus": octets_exclus_total,
        },
        "contamination": {
            "outil": "tools/verifie_contamination.py",
            "commande": " ".join(commande),
            "fenetre": W,
            "pas": PAS_VERIF,
            "echantillon": 0,
            "val": contam["val"],
            "test": contam["test"],
            "doublons_lignes_entre_splits": verif["doublons_entre_splits"],
            "taux": 0.0,
        },
        "canal": canal_info,
        "controle_negatif": controle,
        "limites": [
            "le contrôle est exact (fenêtres de 128 o) : une paraphrase ou une "
            "contamination plus courte passe",
            "l'échantillon wiki est borné à 10 Mio répartis en 5 blocs de 2 Mio : "
            "il ne couvre pas les 186 Mo de wiki_fr/propre",
            "le corpus littérature laisse le probe brut data/corpus_fr_litterature.txt "
            "partiellement vu ; le probe tenu à l'écart est corpus_litt_propre/val.txt",
            "autres probes OOD (anglais, wikitext2) non revérifiés ici",
        ],
    }
    ecrit_json_strict(pathlib.Path(args.manifeste) if pathlib.Path(args.manifeste).is_absolute()
                      else RACINE / args.manifeste, manifeste)
    return manifeste


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", action="append", required=True,
                    help="fichier source, ou CHEMIN:OCTETS pour un échantillon borné")
    ap.add_argument("--reference", default="data/corpus_propre",
                    help="répertoire de référence (val.txt et test.txt lus seuls)")
    ap.add_argument("--sortie", default="data/corpus_propre_large/train.txt")
    ap.add_argument("--manifeste", default="reports/corpus-propre-large.json")
    ap.add_argument("--verification-json", default=None)
    ap.add_argument("--bloc-echantillon", dest="bloc_echantillon", type=int,
                    default=BLOC_ECHANTILLON)
    ap.add_argument("--fenetre", type=int, default=FENETRE)
    ap.add_argument("--canal", action="store_true",
                    help="générer <sortie>.canal avec tools/canal_structure.py")
    a = ap.parse_args(argv)
    manifeste = construire(a)
    print(json.dumps({k: manifeste[k] for k in
                      ("sortie", "octets", "passages", "sha256", "contamination")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
