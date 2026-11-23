#!/usr/bin/env python3
"""cout_api.py — les deux usages de DeepSeek, mesurés séparément.

LE PROBLÈME. « L'API » du dépôt ne désigne qu'un usage : le **professeur** (les
scripts de `tools/llm/`). Mais DSH lui-même est un client DeepSeek : chaque tour
de l'agent est facturé, de nuit comme de jour. Un rapport qui dit « zéro appel
API » la nuit peut donc être vrai pour le professeur et faux pour l'agent. Cet
outil sépare les deux :

  DSH (l'agent)      chaque `assistant/message` des traces de session porte son
                     usage (inputTokens, outputTokens, cacheReadTokens) et son
                     horodatage — on le prix à la fenêtre de son heure ;
  professeur         les appels de `tools/llm/` (enseignant*.jsonl) portent leur
                     usage mais pas leur heure : on les prix au tarif **remisé**
                     de leur run, et on le dit.

PRIX `deepseek-flash` du 2026-11-13 ($ par million de tokens, remisé / plein) :
entrée cache hit 0,003 / 0,006 · entrée miss 0,15 / 0,30 · sortie 0,60 / 1,20.
Fenêtre remisée : **11:30 → 19:30** America/Toronto, et **le week-end toute la
journée** (la règle du dépôt, à revérifier sur la page officielle).

Usage :
  python3 tools/cout_api.py                       # le tableau
  python3 tools/cout_api.py --json reports/cout-api.json
  python3 tools/cout_api.py --depuis 2026-11-19 --nuit
  python3 tools/cout_api.py --source ~/.dsh/sessions/--home-stephane-Data13TB-stephane-GitHub-Qtrinet--
  python3 tools/cout_api.py --autotest            # contrôle négatif des prix
"""
from __future__ import annotations

import argparse
import io
import json
import pathlib
import sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

RACINE = pathlib.Path(__file__).resolve().parents[1]
SESSIONS = RACINE / "journal/sessions"
PROFESSEUR = RACINE / "data/deepseek"
TZ = ZoneInfo("America/Toronto")

# $/M tokens, tarif remisé (le plein vaut le double).
PRIX = {"hit": 0.003, "miss": 0.15, "sortie": 0.60}
FACTEUR_PLEIN = 2.0
REMISE_DEBUT = 11.5   # 11:30
REMISE_FIN = 19.5     # 19:30


def est_remise(dt: datetime, weekend_remise: bool = True) -> bool:
    """La fenêtre remisée : 11:30 → 19:30, et le week-end toute la journée."""
    if weekend_remise and dt.weekday() >= 5:
        return True
    h = dt.hour + dt.minute / 60.0
    return REMISE_DEBUT <= h < REMISE_FIN


def cout(miss: int, sortie: int, hit: int, ecriture: int, remise: bool) -> float:
    """Le prix d'un usage. L'écriture de cache est pricée comme un miss (prudent)."""
    facteur = 1.0 if remise else FACTEUR_PLEIN
    return facteur * (hit * PRIX["hit"] + (miss + ecriture) * PRIX["miss"]
                      + sortie * PRIX["sortie"]) / 1e6


def usage_de(u: dict) -> tuple[int, int, int, int]:
    """(miss, sortie, hit, écriture) — les deux conventions de nommage."""
    miss = u.get("inputTokens")
    if miss is None:
        miss = u.get("prompt_cache_miss_tokens")
    if miss is None:
        miss = u.get("prompt_tokens", 0)
    sortie = u.get("outputTokens")
    if sortie is None:
        sortie = u.get("completion_tokens", 0)
    hit = u.get("cacheReadTokens")
    if hit is None:
        hit = u.get("prompt_cache_hit_tokens", 0)
    ecriture = u.get("cacheWriteTokens", 0)
    return int(miss or 0), int(sortie or 0), int(hit or 0), int(ecriture or 0)


def lignes_trace(chemin: pathlib.Path):
    """Les `assistant/message` d'une trace, sans charger les 462 Mo en mémoire."""
    import zstandard
    with open(chemin, "rb") as f:
        dctx = zstandard.ZstdDecompressor()
        with dctx.stream_reader(f) as flux:
            texte = io.TextIOWrapper(flux, encoding="utf-8", errors="replace")
            for ligne in texte:
                if '"assistant/message"' not in ligne:
                    continue
                try:
                    r = json.loads(ligne)
                except json.JSONDecodeError:
                    continue
                if r.get("type") != "assistant/message":
                    continue
                d = r.get("data") or {}
                u = d.get("usage") or {}
                if not u:
                    continue
                source = (d.get("message") or {}).get("source") or {}
                yield {
                    "time": r.get("time", 0) / 1000.0,
                    "usage": u,
                    "modele": source.get("model", ""),
                    "session": chemin.parent.name,
                }


def traces(source: pathlib.Path):
    return sorted(source.glob("*/session*.jsonl.zstd"))


def mesurer_dsh(source: pathlib.Path, depuis: str | None, jusqu: str | None,
                weekend_remise: bool, nuit_seule: bool) -> dict:
    tot = {"messages": 0, "miss": 0, "sortie": 0, "hit": 0, "ecriture": 0,
           "cout": 0.0, "cout_remise": 0.0, "cout_plein": 0.0, "cout_nuit": 0.0,
           "cout_nuit_plein": 0.0, "cout_hit": 0.0, "cout_miss": 0.0,
           "cout_sortie": 0.0, "local_messages": 0, "local_tokens": 0,
           "local_modeles": {}}
    par_jour: dict[str, dict] = {}
    par_nuit: dict[str, dict] = {}
    par_session: dict[str, dict] = {}
    par_heure = {h: {"cout": 0.0, "messages": 0} for h in range(24)}
    modeles: dict[str, int] = {}
    for chemin in traces(source):
        for m in lignes_trace(chemin):
            dt = datetime.fromtimestamp(m["time"], TZ)
            jour = dt.strftime("%Y-%m-%d")
            if depuis and jour < depuis:
                continue
            if jusqu and jour > jusqu:
                continue
            remise = est_remise(dt, weekend_remise)
            heure = dt.hour + dt.minute / 60.0
            nuit = heure >= REMISE_FIN or heure < REMISE_DEBUT
            if nuit_seule and not nuit:
                continue
            miss, sortie, hit, ecriture = usage_de(m["usage"])
            modele = m["modele"]
            if modele and not modele.startswith("deepseek"):
                # L'agent local ne paie pas de tokens : il consomme le GPU.
                tot["local_messages"] += 1
                tot["local_tokens"] += miss + sortie + hit + ecriture
                tot["local_modeles"][modele] = tot["local_modeles"].get(modele, 0) + 1
                continue
            facteur = 1.0 if remise else FACTEUR_PLEIN
            c_hit = facteur * hit * PRIX["hit"] / 1e6
            c_miss = facteur * (miss + ecriture) * PRIX["miss"] / 1e6
            c_sortie = facteur * sortie * PRIX["sortie"] / 1e6
            c = c_hit + c_miss + c_sortie
            modeles[m["modele"] or "?"] = modeles.get(m["modele"] or "?", 0) + 1
            tot["messages"] += 1
            tot["miss"] += miss
            tot["sortie"] += sortie
            tot["hit"] += hit
            tot["ecriture"] += ecriture
            tot["cout"] += c
            tot["cout_hit"] += c_hit
            tot["cout_miss"] += c_miss
            tot["cout_sortie"] += c_sortie
            tot["cout_remise" if remise else "cout_plein"] += c
            if nuit:
                tot["cout_nuit"] += c
                if not remise:
                    tot["cout_nuit_plein"] += c
                # la nuit « du 15 au 16 » est étiquetée par son matin (le 16)
                if heure >= REMISE_FIN:
                    etiquette = (dt + timedelta(days=1)).strftime("%Y-%m-%d")
                else:
                    etiquette = dt.strftime("%Y-%m-%d")
                n = par_nuit.setdefault(etiquette, {"messages": 0, "cout": 0.0,
                                                    "cout_plein": 0.0})
                n["messages"] += 1
                n["cout"] += c
                if not remise:
                    n["cout_plein"] += c
            j = par_jour.setdefault(jour, {"messages": 0, "tokens": 0, "cout": 0.0,
                                           "cout_plein": 0.0, "cout_nuit": 0.0})
            j["messages"] += 1
            j["tokens"] += miss + sortie + hit + ecriture
            j["cout"] += c
            if not remise:
                j["cout_plein"] += c
            if nuit:
                j["cout_nuit"] += c
            s = par_session.setdefault(m["session"], {"messages": 0, "tokens": 0, "cout": 0.0,
                                                      "debut": dt, "fin": dt})
            s["messages"] += 1
            s["tokens"] += miss + sortie + hit + ecriture
            s["cout"] += c
            s["debut"] = min(s["debut"], dt)
            s["fin"] = max(s["fin"], dt)
            par_heure[dt.hour]["cout"] += c
            par_heure[dt.hour]["messages"] += 1
    return {"total": tot, "par_jour": par_jour, "par_nuit": par_nuit,
            "par_session": par_session,
            "par_heure": {str(h): v for h, v in par_heure.items()},
            "modeles": modeles, "traces": len(traces(source))}


def mesurer_professeur(dossier: pathlib.Path, plein: bool = False) -> dict:
    fichiers = sorted(dossier.glob("enseignant*.jsonl"))
    tot = {"appels": 0, "miss": 0, "sortie": 0, "hit": 0, "cout": 0.0, "fichiers": []}
    for f in fichiers:
        n = 0
        for ligne in f.read_text(encoding="utf-8", errors="ignore").splitlines():
            try:
                d = json.loads(ligne)
            except json.JSONDecodeError:
                continue
            u = d.get("usage") or {}
            if not u:
                continue
            miss, sortie, hit, ecriture = usage_de(u)
            tot["appels"] += 1
            tot["miss"] += miss
            tot["sortie"] += sortie
            tot["hit"] += hit
            tot["cout"] += cout(miss, sortie, hit, ecriture, not plein)
            n += 1
        tot["fichiers"].append({"fichier": f.name, "appels": n})
    return tot


def tableau_dsh(d: dict) -> None:
    t = d["total"]
    print(f"  DSH (l'agent)   : {t['messages']:6d} messages · "
          f"{t['miss'] + t['sortie'] + t['hit']:12d} tokens · "
          f"{t['cout']:7.3f} $")
    print(f"    fenêtres      : remisé {t['cout_remise']:7.3f} $ · "
          f"plein {t['cout_plein']:7.3f} $ · nuit {t['cout_nuit']:7.3f} $ "
          f"(dont plein {t['cout_nuit_plein']:7.3f} $)")
    if t["local_messages"]:
        print(f"    local (0 $)   : {t['local_messages']:6d} messages · "
              f"{t['local_tokens']:12d} tokens · {t['local_modeles']}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", type=pathlib.Path, default=SESSIONS,
                    help="dossier des sessions (journal/sessions par défaut)")
    ap.add_argument("--depuis", metavar="AAAA-MM-JJ")
    ap.add_argument("--jusqu", metavar="AAAA-MM-JJ")
    ap.add_argument("--nuit", action="store_true", help="ne compter que 19:30 → 11:30")
    ap.add_argument("--sans-weekend-remise", action="store_true",
                    help="ne pas appliquer la remise du week-end (borne haute)")
    ap.add_argument("--professeur-plein", action="store_true",
                    help="prix du professeur au tarif plein (borne haute)")
    ap.add_argument("--json", metavar="CHEMIN")
    ap.add_argument("--seuil", type=float, metavar="DOLLARS",
                    help="code 1 si le coût mesuré dépasse ce seuil")
    ap.add_argument("--seuil-nuit", type=float, metavar="DOLLARS",
                    help="code 1 si la DERNIÈRE nuit dépasse ce seuil")
    ap.add_argument("--autotest", action="store_true")
    args = ap.parse_args()

    if args.autotest:
        return autotest()

    dsh = mesurer_dsh(args.source, args.depuis, args.jusqu,
                      not args.sans_weekend_remise, args.nuit)
    prof = mesurer_professeur(PROFESSEUR, args.professeur_plein)
    total = dsh["total"]["cout"] + prof["cout"]

    print("coût API · les deux usages de DeepSeek (prix deepseek-flash du 2026-11-13)")
    tableau_dsh(dsh)
    print(f"  professeur      : {prof['appels']:6d} appels · "
          f"{prof['miss'] + prof['sortie'] + prof['hit']:12d} tokens · "
          f"{prof['cout']:7.3f} $ (remisé ; les journaux n'ont pas d'heure)")
    print(f"  TOTAL           : {total:7.3f} $ · {len(dsh['par_jour'])} jour(s) · "
          f"{dsh['traces']} trace(s)")
    print()
    jours = sorted(dsh["par_jour"].items(), key=lambda kv: -kv[1]["cout"])[:12]
    print("  par jour (les 12 plus coûteux) :")
    for jour, v in jours:
        print(f"    {jour}  {v['cout']:7.3f} $  · plein {v['cout_plein']:6.3f} $ "
              f"· nuit {v['cout_nuit']:6.3f} $ · {v['messages']:5d} messages")
    print()
    sessions = sorted(dsh["par_session"].items(), key=lambda kv: -kv[1]["cout"])[:10]
    print("  par session (les 10 plus coûteuses) :")
    for sid, v in sessions:
        print(f"    {sid[:18]:18} {v['cout']:7.3f} $ · {v['messages']:5d} messages "
              f"· {v['debut']:%d/%m %H:%M} → {v['fin']:%d/%m %H:%M}")
    print()
    print("  par nuit (19:30 → 11:30, étiquetée par le matin) :")
    for label, v in sorted(dsh["par_nuit"].items(), reverse=True)[:12]:
        print(f"    nuit du {label}  {v['cout']:7.3f} $  · plein {v['cout_plein']:6.3f} $ "
              f"· {v['messages']:5d} messages")
    print()
    print("  par heure locale (coût, messages) :")
    for h in range(24):
        v = dsh["par_heure"][str(h)]
        if v["messages"]:
            barre = "█" * min(40, int(round(v["cout"] * 10)))
            print(f"    {h:02d}h  {v['cout']:7.3f} $ · {v['messages']:5d}  {barre}")

    if args.json:
        chemin = RACINE / args.json if not pathlib.Path(args.json).is_absolute() else pathlib.Path(args.json)
        chemin.write_text(json.dumps({
            "date": datetime.now(TZ).strftime("%Y-%m-%d %H:%M"),
            "prix": PRIX, "facteur_plein": FACTEUR_PLEIN,
            "fenetre_remise": "11:30-19:30 America/Toronto, week-end remisé"
                             if not args.sans_weekend_remise else "11:30-19:30, week-end plein",
            "dsh": {**dsh, "par_session": {
                k: {**v, "debut": v["debut"].isoformat(), "fin": v["fin"].isoformat()}
                for k, v in dsh["par_session"].items()}},
            "professeur": prof,
            "total": total,
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"\n  JSON écrit : {args.json}")

    if args.seuil_nuit is not None and dsh["par_nuit"]:
        label = max(dsh["par_nuit"])
        c = dsh["par_nuit"][label]["cout"]
        if c > args.seuil_nuit:
            print(f"  ❌ seuil de nuit dépassé : {label} {c:.3f} $ > {args.seuil_nuit:.3f} $")
            return 1
        print(f"  ✅ seuil de nuit tenu : {label} {c:.3f} $ ≤ {args.seuil_nuit:.3f} $")
    if args.seuil is not None and total > args.seuil:
        print(f"  ❌ seuil dépassé : {total:.3f} $ > {args.seuil:.3f} $")
        return 1
    if args.seuil is not None:
        print(f"  ✅ seuil tenu : {total:.3f} $ ≤ {args.seuil:.3f} $")
    return 0


def autotest() -> int:
    """Le contrôle des prix : remisé, plein, bornes, week-end, zéro."""
    echecs = []
    mercredi_midi = datetime(2026, 11, 18, 12, 0, tzinfo=TZ)
    mercredi_soir = datetime(2026, 11, 18, 22, 0, tzinfo=TZ)
    samedi_soir = datetime(2026, 11, 21, 22, 0, tzinfo=TZ)
    borne_debut = datetime(2026, 11, 18, 11, 30, tzinfo=TZ)
    borne_fin = datetime(2026, 11, 18, 19, 30, tzinfo=TZ)
    for nom, dt, attendu in (
        ("midi remisé", mercredi_midi, True),
        ("22 h plein", mercredi_soir, False),
        ("samedi 22 h remisé", samedi_soir, True),
        ("borne 11:30 remisée", borne_debut, True),
        ("borne 19:30 pleine", borne_fin, False),
    ):
        if est_remise(dt) is not attendu:
            echecs.append(f"fenêtre : {nom}")
    # 1 M tokens de chaque : hit 0,003 + miss 0,15 + sortie 0,60 = 0,753 $ remisé
    remise = cout(1_000_000, 1_000_000, 1_000_000, 0, True)
    plein = cout(1_000_000, 1_000_000, 1_000_000, 0, False)
    if abs(remise - 0.753) > 1e-9:
        echecs.append(f"prix remisé {remise}")
    if abs(plein - 2 * remise) > 1e-9:
        echecs.append(f"prix plein {plein}")
    if cout(0, 0, 0, 0, False) != 0.0:
        echecs.append("zéro token n'est pas gratuit")
    for e in echecs:
        print(f"  ❌ autotest : {e}")
    if not echecs:
        print("  ✅ autotest : remisé/plein, bornes 11:30 et 19:30, week-end, zéro")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
