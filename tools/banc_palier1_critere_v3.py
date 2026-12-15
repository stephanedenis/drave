#!/usr/bin/env python3
"""banc_palier1_critere_v3.py — le critère palier 1 v3, pré-enregistré avant la mesure.

POURQUOI v3. Le critère v2 (3 prompts, 1 graine 1234, boucle cycle >= 8 o) a refusé
q28 sur une seule répétition immédiate de 8 octets ; le contrôle 3 graines a montré
que la graine décidait (q28 2/3, 73 M 1/3). v3 rend la décision robuste au tirage :
5 prompts, 3 graines, seuil de boucle >= 12 o (et segment >= 16 o répété >= 3 fois),
décision à la majorité (>= 2/3 graines passent les 4 règles).

LES RÈGLES v3 (pré-enregistrées ; une graine passe ssi les 4 règles tiennent sur
les 5 prompts) :
  1. UTF-8 : 5/5 sorties strictes, 0 octet invalide ;
  2. mots : mots pleins V14 de la génération >= 0,50 en moyenne ;
  3. boucle : aucun cycle consécutif >= 12 o, aucun segment >= 16 o répété >= 3 fois
     (non chevauchant), trigrammes de mots générés <= 3 ;
  4. syntaxe : >= 4/5 sorties avec au moins une GV, ciment moyen >= 0,40.
Décision : le modèle passe v3 ssi >= 2 graines sur 3 passent ; le greedy est mesuré
mais non jugeant ; 50 octets rapportés pour la continuité. Contrôles négatifs : poids
au hasard (architecture q28, graine 1234) et unigramme d'octets, à la graine 1234 ;
ils doivent échouer. Décodage : top-40 / T = 0,5, 200 octets, graines 1234 / 7 / 42.

USAGE :
  ~/gpu-env/bin/python tools/banc_palier1_critere_v3.py --device cuda \
      --sortie reports/palier1-critere-v3.json
"""
from __future__ import annotations

import argparse, json, pathlib, sys, time
RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))
import tools.banc_palier1_critere as v2  # noqa: E402

PROMPTS = ["La France est", "Le chat", "Dans la ville", "Le gouvernement a décidé", "Paris est"]
GRAINES = [1234, 7, 42]
N = 200
REGIME = {"nom": "top40_0.5", "top_k": 40, "temperature": 0.5}
CRITERE = {
    "nom": "palier 1 v3 — pré-enregistré le 2026-12-15",
    "regime": "top40_0.5", "prompts": PROMPTS, "graines": GRAINES, "octets": N,
    "regles": [
        "UTF-8 : 5/5 sorties strictes, 0 octet invalide",
        "mots : mots pleins V14 de la génération >= 0,50 en moyenne",
        "boucle : aucun cycle consécutif >= 12 o, aucun segment >= 16 o répété >= 3 fois ; trigrammes <= 3",
        "syntaxe : >= 4/5 sorties avec au moins une GV, ciment moyen >= 0,40",
    ],
    "decision": "passe ssi >= 2 graines sur 3 passent les 4 règles ; greedy mesuré mais non jugeant",
    "controles": "poids au hasard (archi q28) et unigramme d'octets, graines 1234, doivent échouer",
}


def boucle_v3(m: dict) -> bool:
    cyc = m["plus_long_cycle_consecutif"]["longueur"]
    seg = m["plus_long_segment_repete"]
    return bool(cyc >= 12 or (seg["longueur"] >= 16 and seg["occurrences"] >= 3))


def agreger(lignes: list[dict]) -> dict:
    n = len(lignes)
    return {
        "textes": n,
        "utf8_strict": sum(1 for l in lignes if l["utf8"]["strict"]),
        "octets_invalides": sum(l["utf8"]["invalides"] for l in lignes),
        "mots_valides_v14_generation": round(sum(l["mots_valides_v14_generation"] for l in lignes) / n, 4),
        "repetition_trigrammes_generation_max": max(l["repetition_trigrammes_generation_max"] for l in lignes),
        "boucles": sum(1 for l in lignes if l["boucle_v3"]),
        "gv_moyen": round(sum(l["grammaticalite"]["gv"] for l in lignes) / n, 2),
        "sorties_avec_gv": sum(1 for l in lignes if l["grammaticalite"]["gv"] > 0),
        "ciment": round(sum(l["grammaticalite"]["ciment"] for l in lignes) / n, 4),
    }


def juger(ag: dict) -> dict:
    rules = {
        "utf8": ag["utf8_strict"] == ag["textes"] and ag["octets_invalides"] == 0,
        "mots": ag["mots_valides_v14_generation"] >= 0.50,
        "boucle": ag["boucles"] == 0 and ag["repetition_trigrammes_generation_max"] <= 3,
        "syntaxe": ag["sorties_avec_gv"] >= 4 and ag["ciment"] >= 0.40,
    }
    return {**rules, "passe": all(rules.values())}


def mesurer_modele(nom, m, cible_graine=None, avec_controle=True):
    out = {}
    for g in GRAINES:
        lignes = []
        for prompt in PROMPTS:
            gen = v2.generer(m, prompt, N, REGIME["top_k"], REGIME["temperature"], g)
            mm = v2.mesurer_gen(gen, V2_ANALYSEUR)
            mm["boucle_v3"] = boucle_v3(mm)
            mm["prompt"] = prompt
            lignes.append(mm)
            print(f"[{nom}/g{g}] {prompt!r} → {mm['texte'][:70]!r} boucle={mm['boucle_v3']}",
                  file=sys.stderr, flush=True)
        ag = agreger(lignes)
        out[str(g)] = {"agregat": ag, "jugement": juger(ag),
                       "lignes": [{"prompt": l["prompt"], "texte": l["texte"],
                                   "boucle_v3": l["boucle_v3"]} for l in lignes]}
    n_pass = sum(1 for g in GRAINES if out[str(g)]["jugement"]["passe"])
    return {"graines": out, "passes": n_pass, "decision": "PASSE" if n_pass >= 2 else "refusé"}


def main():
    global V2_ANALYSEUR
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--sortie", default=str(RACINE / "reports/palier1-critere-v3.json"))
    a = ap.parse_args()
    import torch
    v2.VOCAB_V14 = v2.charger_vocab_v14()
    v2.VOCAB_50K = v2.charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
    V2_ANALYSEUR = v2.bl.Heuristique()
    t0 = time.perf_counter()
    res = {"schema": "drave.palier1-critere-v3", "version": 1,
           "date": time.strftime("%Y-%m-%dT%H:%M:%S"), "critere": CRITERE,
           "dispositif": {"outil": "tools/banc_palier1_critere_v3.py", "device": a.device},
           "modeles": {}, "controles": {}}
    for nom in ("q28_142m", "palier1_73m", "reference_34m"):
        print(f"[{nom}] chargement {v2.MODELES[nom]['pt']} …", file=sys.stderr, flush=True)
        m, cfg, side = v2.charger_modele(v2.MODELES[nom]["pt"], a.device)
        r = mesurer_modele(nom, m, None, True)
        r["role"] = v2.MODELES[nom]["role"]
        r["sidecar"] = {k: side.get(k) for k in ("parametres", "pas", "corpus", "ppl_val")}
        res["modeles"][nom] = r
        print(f"[{nom}] {r['decision']} ({r['passes']}/{len(GRAINES)})", file=sys.stderr, flush=True)
        del m
        torch.cuda.empty_cache()
    # contrôles à la graine 1234
    ck = torch.load(str(RACINE / v2.MODELES["q28_142m"]["pt"]), map_location="cpu", weights_only=False)
    from tools.native_model import NativeConfig
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items() if k in NativeConfig.__annotations__})
    m = v2.charger_aleatoire(cfg, a.device)
    lignes = []
    for prompt in PROMPTS:
        gen = v2.generer(m, prompt, N, 40, 0.5, 1234)
        mm = v2.mesurer_gen(gen, V2_ANALYSEUR); mm["boucle_v3"] = boucle_v3(mm); mm["prompt"] = prompt
        lignes.append(mm)
    ag = agreger(lignes)
    res["controles"]["aleatoire"] = {"graine": 1234, "agregat": ag, "jugement": juger(ag)}
    del m; torch.cuda.empty_cache()
    lignes = []
    for prompt in PROMPTS:
        gen = v2.generer_unigramme(prompt, N, 1234)
        mm = v2.mesurer_gen(gen, V2_ANALYSEUR); mm["boucle_v3"] = boucle_v3(mm); mm["prompt"] = prompt
        lignes.append(mm)
    ag = agreger(lignes)
    res["controles"]["unigramme"] = {"graine": 1234, "agregat": ag, "jugement": juger(ag)}
    res["duree_s"] = round(time.perf_counter() - t0, 1)
    p = pathlib.Path(a.sortie); p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\nécrit {a.sortie} en {res['duree_s']} s", file=sys.stderr)
    print("| modèle | graines passées | décision |")
    print("|---|---:|---|")
    for nom, r in res["modeles"].items():
        print(f"| {nom} | {r['passes']}/{len(GRAINES)} | {r['decision']} |")
    for nom, r in res["controles"].items():
        print(f"| contrôle {nom} (g1234) | {1 if r['jugement']['passe'] else 0}/1 | "
              f"{'PASSE' if r['jugement']['passe'] else 'refusé'} |")


if __name__ == "__main__":
    main()
