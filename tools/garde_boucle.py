#!/usr/bin/env python3
"""garde_boucle.py — repérer les pas de raisonnement qui tournent en boucle.

POURQUOI CET OUTIL EXISTE. Le 25-26/11/2026, la session DSH `f0a900f6` a passé
8 h 47 dans un pas de raisonnement, puis 18 h 17 dans le suivant, sans rien
produire : le modèle répétait « **the **the **the … » (90 % puis 98 % des mots)
et le délai inter-token montait de 11 ms à 81 s. Aucun garde-fou ne l'a arrêtée ;
seul l'Échap de l'humain a clos les deux pas, 27 h plus tard. Cet outil relit une
trace DSH et signale ces pas avant qu'ils ne coûtent une nuit.

Par pas (turn/step) : tokens = len(dt) du flux `reasoning-chunks` ; durée =
somme(dt)/1000 s ; débit = tokens/durée ; délais moyen et max ; part de
répétition = (occurrences du 4-gramme de mots le plus fréquent × 4) / mots du
raisonnement, occurrences sans chevauchement (sinon une boucle de 4 mots se
compterait 4 fois par bloc). Sous 50 mots, la part vaut 0 (non interprétable).
Signalement (⚠) si durée > 300 s OU répétition > 0,30 OU délai moyen > 2 000 ms.

Options : --seuil-secondes, --seuil-repetition, --json, --toutes, --help.
Sortie : tableau (tour, pas, heure, durée, tokens, tok/s, rép., verdict), résumé
(pas, signalés, pire pas). Code retour 1 si un pas est signalé, 0 sinon, 2 si
l'entrée est introuvable ou vide. Trace lue par `zstd -dc` (qui voit les
coupures), sinon par `zstandard` ; trace tronquée = avertissement, jamais de
traceback. 100 % hors-ligne.

Usage :
  python3 tools/garde_boucle.py CHEMIN/session.v4.jsonl.zstd
  python3 tools/garde_boucle.py --toutes
  python3 tools/garde_boucle.py TRACE --json
"""
from __future__ import annotations

import argparse, json, os, re, shutil, subprocess, sys
from collections import Counter
from datetime import datetime
from pathlib import Path

S_SEC, S_REP, S_DELAI = 300.0, 0.30, 2000.0
MIN_MOTS, AFFICHAGE = 50, 20
MOT = re.compile(r"\S+")
MARQUE = "⚠"

def lire(chemin: Path) -> tuple[str, list[str]]:
    """Rend le JSONL décompressé ; toute anomalie devient un avertissement."""
    if not chemin.name.endswith(".zstd"):
        try: return chemin.read_text(encoding="utf-8", errors="replace"), []
        except OSError as exc: return "", [f"fichier illisible ({exc})"]
    exe = shutil.which("zstd")
    if exe:
        proc = subprocess.run([exe, "-dc", str(chemin)], capture_output=True)
        detail = proc.stderr.decode("utf-8", "replace").strip()[:160]
        return (proc.stdout.decode("utf-8", "replace"),
                [] if proc.returncode == 0 else [f"archive zstd tronquée ({detail})"])
    try: import zstandard  # type: ignore
    except ImportError: return "", ["module zstandard absent et commande zstd introuvable"]
    try:
        with open(chemin, "rb") as brut, \
                zstandard.ZstdDecompressor().stream_reader(brut) as flux:
            return flux.read().decode("utf-8", "replace"), []
    except zstandard.ZstdError as exc:
        return "", [f"archive zstd tronquée ou corrompue ({exc})"]
    except OSError as exc:
        return "", [f"fichier illisible ({exc})"]

def repetition(texte: str) -> tuple[float, int, int]:
    """Part de répétition, occurrences sans chevauchement, nombre de mots."""
    mots = MOT.findall(texte)
    n = len(mots)
    if n < 4:
        return 0.0, 0, n
    gramme = Counter(tuple(mots[i:i + 4]) for i in range(n - 3)).most_common(1)[0][0]
    occurrences = i = 0
    while i <= n - 4:
        touche = tuple(mots[i:i + 4]) == gramme
        occurrences += touche
        i += 4 if touche else 1
    return (4.0 * occurrences / n if n >= MIN_MOTS else 0.0), occurrences, n

def analyser(chemin: Path) -> tuple[list[dict], list[str], int]:
    """Reconstruit les pas depuis les événements `assistant/message`."""
    texte, avert = lire(chemin)
    pas: dict[tuple[int, int], dict] = {}
    ignores = invalides = 0
    for ligne in texte.splitlines():
        if not ligne.strip():
            continue
        try: evenement = json.loads(ligne)
        except json.JSONDecodeError: invalides += 1; continue
        if not isinstance(evenement, dict) or evenement.get("type") != "assistant/message":
            continue
        donnees = evenement.get("data")
        if not isinstance(donnees, dict):
            continue
        tour, etape = donnees.get("turn"), donnees.get("step")
        if not isinstance(tour, int) or not isinstance(etape, int):
            continue
        message = donnees.get("message")
        contenu = message.get("content") if isinstance(message, dict) else None
        raisonnement = "".join((bloc.get("text") or "") for bloc in (contenu or [])
                               if isinstance(bloc, dict) and bloc.get("type") == "reasoning")
        delais: list[float] = []
        debut = None
        for morceau in donnees.get("stream") or []:
            if not isinstance(morceau, dict) or morceau.get("type") != "reasoning-chunks":
                continue
            time0 = morceau.get("time0")
            if isinstance(time0, (int, float)) and not isinstance(time0, bool):
                debut = time0 if debut is None else min(debut, time0)
            delais.extend(x for x in (morceau.get("dt") or [])
                          if isinstance(x, (int, float)) and not isinstance(x, bool)
                          and x >= 0)
        if not delais and not raisonnement.strip():
            ignores += 1
            continue
        if debut is None and isinstance(evenement.get("time"), (int, float)):
            debut = evenement["time"] - sum(delais)
        total = sum(delais)
        part, occurrences, mots = repetition(raisonnement)
        courant = {"tour": tour, "pas": etape,
                   "debut_ms": int(debut) if debut is not None else None,
                   "tokens": len(delais), "duree": total / 1000.0,
                   "moyen_ms": total / len(delais) if delais else 0.0,
                   "max_ms": int(max(delais)) if delais else 0, "mots": mots,
                   "repetition": part, "occurrences": occurrences, "motifs": []}
        cle = (tour, etape)
        if cle not in pas or courant["tokens"] > pas[cle]["tokens"]:
            pas[cle] = courant
    if invalides:
        avert.append(f"{invalides} ligne(s) JSON incomplète(s) ignorée(s) "
                     "— trace encore en écriture ?")
    return [pas[cle] for cle in sorted(pas)], avert, ignores

def evaluer(p: dict, seuil_secondes: float, seuil_repetition: float) -> None:
    p["motifs"] = [nom for nom, vrai in (("durée", p["duree"] > seuil_secondes),
                                        ("répétition", p["repetition"] > seuil_repetition),
                                        ("délai", p["moyen_ms"] > S_DELAI)) if vrai]

def fr(valeur: float, decimales: int = 1) -> str:
    return f"{valeur:.{decimales}f}".replace(".", ",")

def milliers(entier: int) -> str:
    return f"{int(entier):,}".replace(",", "\u202f")

def pct(part: float) -> str:
    return f"{fr(part * 100)} %"

def duree_lisible(secondes: float) -> str:
    if secondes >= 3600:
        return f"{fr(secondes / 3600, 2)} h"
    if secondes >= 60:
        minutes, reste = divmod(int(round(secondes)), 60)
        return f"{minutes} min {reste:02d} s"
    return f"{fr(secondes, 1)} s"

def heure_lisible(ms: int | None) -> str:
    if ms is None:
        return "—"
    try:
        return datetime.fromtimestamp(ms / 1000).strftime("%d/%m %H:%M")
    except (OSError, OverflowError, ValueError):
        return "—"

def debit(p: dict) -> str:
    return "—" if p["duree"] <= 0 else fr(p["tokens"] / p["duree"])

def afficher(resultats: list[dict], seuils: tuple[float, float], toutes: bool) -> None:
    lignes = [(o, r["session"], p) for o, r in enumerate(resultats) for p in r["pas"]]
    titre = f"{len(resultats)} session(s)" if toutes else resultats[0]["session"]
    print(f"  garde-boucle · {titre} · seuils : durée > {fr(seuils[0], 0)} s · "
          f"rép. > {pct(seuils[1])} · délai moyen > 2 000 ms")
    if lignes:
        if len(lignes) <= AFFICHAGE:
            choix = lignes
        else:
            signales = [l for l in lignes if l[2]["motifs"]]
            normaux = sorted((l for l in lignes if not l[2]["motifs"]),
                             key=lambda l: -l[2]["duree"])
            choix = sorted(signales + normaux[:max(0, AFFICHAGE - len(signales))],
                           key=lambda l: (l[0], l[2]["debut_ms"] or 0))
        print(f"  {'session':<8}  {'tour':>4}  {'pas':>4}  {'heure':<11}  "
              f"{'durée':>11}  {'tokens':>7}  {'tok/s':>6}  {'rép.':>7}  verdict"
              if toutes else
              f"  {'tour':>4}  {'pas':>4}  {'heure':<11}  {'durée':>11}  "
              f"{'tokens':>7}  {'tok/s':>6}  {'rép.':>7}  verdict")
        for _, session, p in choix:
            verdict = f"{MARQUE} {'+'.join(p['motifs'])}" if p["motifs"] else "ok"
            fin = (f"{heure_lisible(p['debut_ms']):<11}  {duree_lisible(p['duree']):>11}  "
                   f"{milliers(p['tokens']):>7}  {debit(p):>6}  "
                   f"{pct(p['repetition']):>7}  {verdict}")
            prefixe = f"  {session:<8}  " if toutes else "  "
            print(f"{prefixe}{p['tour']:>4}  {p['pas']:>4}  {fin}")
        if len(choix) < len(lignes):
            print(f"  affichage : {len(choix)} pas sur {len(lignes)} — tous les "
                  "signalés et les plus longs (--json pour le détail complet)")
    print(f"\n  résumé · {len(lignes)} pas de raisonnement · "
          f"{sum(1 for l in lignes if l[2]['motifs'])} signalé(s) · "
          f"{sum(1 for l in lignes if not l[2]['motifs'])} sans alerte")
    ignores = sum(r["ignores"] for r in resultats)
    if ignores:
        print(f"  {ignores} pas sans raisonnement ignoré(s) (aucun texte, aucun délai)")
    if lignes:
        courtes = sum(1 for l in lignes if l[2]["duree"] < 60)
        print(f"  {courtes} pas sur {len(lignes)} durent moins d'une minute")
        _, session, pire = max(lignes, key=lambda l: (l[2]["duree"], l[2]["repetition"]))
        prefixe = f"{session} · " if toutes else ""
        print(f"  pire pas : {prefixe}tour {pire['tour']} pas {pire['pas']} — "
              f"{duree_lisible(pire['duree'])} · {milliers(pire['tokens'])} tokens · "
              f"rép. {pct(pire['repetition'])}")
    else:
        print("  aucun pas de raisonnement à analyser.")

def pas_json(p: dict) -> dict:
    q = dict(p, tok_s=round(p["tokens"] / p["duree"], 2) if p["duree"] else None,
             signale=bool(p["motifs"]), debut=heure_lisible(p["debut_ms"]))
    q["duree_s"], q["delai_moyen_ms"], q["delai_max_ms"] = q.pop("duree"), q.pop("moyen_ms"), q.pop("max_ms")
    return q

def document_json(resultats: list[dict], seuils: tuple[float, float]) -> dict:
    tous = [(r["session"], p) for r in resultats for p in r["pas"]]
    pire = max(tous, key=lambda x: (x[1]["duree"], x[1]["repetition"]), default=None)
    return {
        "outil": "garde_boucle",
        "genere": datetime.now().isoformat(timespec="seconds"),
        "seuils": {"secondes": seuils[0], "repetition": seuils[1], "delai_moyen_ms": S_DELAI},
        "sessions": [{"trace": str(r["trace"]), "session": r["session"], "ignores": r["ignores"],
                      "pas": [pas_json(p) for p in r["pas"]]} for r in resultats],
        "total": {"sessions": len(resultats), "pas": len(tous),
                  "signales": sum(1 for _, p in tous if p["motifs"]),
                  "pire": dict(pas_json(pire[1]), session=pire[0]) if pire else None}}

def _nombre(txt: str) -> float:
    try: valeur = float(txt.replace(",", "."))
    except ValueError: raise argparse.ArgumentTypeError(f"nombre attendu, reçu {txt!r}")
    if valeur < 0: raise argparse.ArgumentTypeError("valeur positive attendue")
    return valeur

def _part(txt: str) -> float:
    valeur = _nombre(txt)
    if valeur > 1:
        raise argparse.ArgumentTypeError("part attendue entre 0 et 1 (0,30 = 30 pour cent)")
    return valeur

def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Relit une trace DSH et signale les pas de raisonnement en boucle.",
        epilog="Codes retour : 0 aucun pas signalé ; 1 au moins un pas signalé ; 2 entrée introuvable ou vide.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("trace", nargs="?", metavar="TRACE", help="fichier session.v4.jsonl.zstd (ou .jsonl)")
    ap.add_argument("--seuil-secondes", type=_nombre, default=S_SEC, metavar="S", help="seuil de durée en secondes (défaut : 300)")
    ap.add_argument("--seuil-repetition", type=_part, default=S_REP, metavar="PART", help="seuil de part de répétition entre 0 et 1 (défaut : 0,30)")
    ap.add_argument("--json", action="store_true", help="sortie JSON sur stdout, sans tableau")
    ap.add_argument("--toutes", action="store_true", help="scanne $DSH_HOME/sessions/**/session.v4.jsonl.zstd")
    args = ap.parse_args()
    if args.toutes and args.trace:
        ap.error("--toutes et TRACE sont exclusifs")
    if not args.toutes and not args.trace:
        ap.error("indiquez une TRACE ou --toutes (voir --help)")
    return args

def traiter(trace: Path, seuils: tuple[float, float]) -> dict:
    pas, avert, ignores = analyser(trace)
    for p in pas:
        evaluer(p, *seuils)
    for message in avert:
        print(f"  avertissement : {trace} — {message}", file=sys.stderr)
    return {"trace": trace, "session": trace.parent.name[:8],
            "pas": pas, "ignores": ignores}

def main() -> int:
    args = parse_args()
    seuils = (args.seuil_secondes, args.seuil_repetition)
    if args.toutes:
        base = Path(os.environ.get("DSH_HOME", str(Path.home() / ".dsh"))) / "sessions"
        traces = sorted(base.glob("**/session.v4.jsonl.zstd")) if base.is_dir() else []
        if not traces:
            print(f"  aucune trace session.v4.jsonl.zstd sous {base}", file=sys.stderr)
            return 0 if base.is_dir() else 2
        resultats = [traiter(t, seuils) for t in traces if t.is_file() and t.stat().st_size > 0]
        if not resultats:
            print("  ❌ aucune trace lisible — rien à analyser.", file=sys.stderr)
            return 2
    else:
        trace = Path(args.trace).expanduser()
        if not trace.is_file() or trace.stat().st_size == 0:
            print(f"  ❌ {trace} : fichier introuvable, illisible ou vide", file=sys.stderr)
            return 2
        resultats = [traiter(trace, seuils)]
    if args.json:
        print(json.dumps(document_json(resultats, seuils), ensure_ascii=False, indent=2))
    else:
        afficher(resultats, seuils, args.toutes)
    return 1 if any(p["motifs"] for r in resultats for p in r["pas"]) else 0

if __name__ == "__main__":
    try: raise SystemExit(main())
    except BrokenPipeError: raise SystemExit(0)
    except Exception as exc:  # jamais de traceback brut
        print(f"  ❌ garde_boucle : erreur inattendue — {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
