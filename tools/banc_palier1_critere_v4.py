#!/usr/bin/env python3
"""banc_palier1_critere_v4.py — la confirmation pré-enregistrée du critère palier 1 v4.

Le critère v4 est figé dans `reports/palier1-critere-v4.json` (sha256
`9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1`) :
  A (génération), top-40 / T = 0,5, 200 octets, 5 prompts, 5 graines neuves
  (2 026, 2 718, 31 415, 1 618, 4 242) = 25 sorties :
    R1 UTF-8 : toutes strictes, 0 octet invalide ;
    R2 mots : V14 >= 0,50 en moyenne globale ET >= 0,50 à chaque graine ;
    R3 boucles : cycle >= 12 o ou segment >= 16 o répété >= 3 fois, taux <= 10 %
       (<= 1/15 en développement, <= 2/25 en confirmation) et trigrammes <= 3 ;
    R4 syntaxe : >= 4/5 sorties avec au moins une GV à chaque graine ; le ciment est
       rapporté en diagnostic mais n'est PAS décisif ;
    décision A : ET joint de R1–R4 sur toutes les sorties (plus de vote par graine).
  B (porte N2) : PPL val 1024 < 2,5 sur le même checkpoint épinglé — mesurée à part
  par `tools/porte-n2.sh` (2,6835 aujourd'hui, seuil non atteint).

Ce banc reprend **exactement** la métrique v3 (`tools/banc_palier1_critere.py` :
`utf8`, longueur des cycles/segments répétés, V14, trigrammes, GV/ciment par
`bl.Heuristique`) et n'ajoute que l'agrégation/le jugement v4 et le chargeur RoPE
(`work/n2ac/rope_model.charge_rope`) pour `142m_rope_8k.pt` et, en diagnostic, pour
la référence 34 M dont le sidecar déclare `positions=rope` (le chargeur absolu de v3
était incohérent avec ce checkpoint).

Les contrôles négatifs (poids au hasard, architecture q28, graine de poids 1234 ;
unigramme d'octets du corpus) sont tirés sur les 5 graines de confirmation et doivent
échouer A (R1 ou R2). `--sortie` écrit les sorties brutes (hexadécimal des 200 octets
+ sha256 + texte décodé) et les verdicts par modèle/graine.

USAGE :
  PYTHONPATH=. CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python \
      tools/banc_palier1_critere_v4.py \
      --graines 2026,2718,31415,1618,4242 \
      --modeles q28_142m,142m_rope_8k,palier1_73m,reference_34m,reference_34m_rope \
      --controles --device cuda \
      --sortie reports/palier1-critere-v4-confirmation.json
"""
from __future__ import annotations

import argparse
import codecs
import collections
import hashlib
import json
import pathlib
import string
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

PROMPTS = ["La France est", "Le chat", "Dans la ville", "Le gouvernement a décidé", "Paris est"]
GRAINES_DEVELOPPEMENT = [1234, 7, 42]
GRAINES_CONFIRMATION = [2026, 2718, 31415, 1618, 4242]
N = 200
N_COURT = 50
REGIME = {"nom": "top40_0.5", "top_k": 40, "temperature": 0.5}

SEUIL_V14 = 0.50
SEUIL_BOUCLE = 0.10
SEUIL_TRIGRAMMES = 3
SEUIL_GV_GRAINE = 4
CYCLE_MIN = 12
SEGMENT_MIN = 16
SEGMENT_OCCURRENCES_MIN = 3

CRITERE_SHA_ATTENDU = "9c23e04404191de5e128d2a9ab6a7a467f9383304007ff441b2642e649c315e1"

MODELES = {
    "q28_142m": {
        "pt": "work/nuit-26-11/q28.pt",
        "chargeur": "absolute",
        "role": "candidat q28 142 M de base (absolu, fenêtre 256, 100 000 pas, PPL sidecar 2,760)",
    },
    "142m_rope_8k": {
        "pt": "work/n2-clean-nuit/142m_rope_8k.pt",
        "chargeur": "rope",
        "sha256_attendu": "c1203b2a133ee354e1901ce12d6012d170299f020b95ff20ea38e4a6fdc4825f",
        "role": "checkpoint exact de la condition B (q28 + 8 000 pas RoPE sur corpus_propre, "
                "fenêtre 512, PPL val 1024 = 2,6835)",
    },
    "palier1_73m": {
        "pt": "work/n2ac/mix1024-100m-palier1.pt",
        "chargeur": "absolute",
        "role": "baseline palier 1 73 M (absolu, fenêtre 256, 30 000 pas)",
    },
    "reference_34m": {
        "pt": "work/n2ac/mix1024-60k.pt",
        "chargeur": "absolute",
        "role": "référence 34 M chargée comme en v3 (absolu) — son sidecar déclare "
                "pourtant positions=rope ; conservée pour la comparabilité v3",
    },
    "reference_34m_rope": {
        "pt": "work/n2ac/mix1024-60k.pt",
        "chargeur": "rope",
        "role": "référence 34 M chargée avec le chargeur RoPE correct (sidecar positions=rope)",
    },
}

PONCT = string.punctuation + "«»…—–’‘“”"


# --------------------------------------------------------------------------- métrique v3 (pure)
def normaliser(mot: str) -> str:
    """Exactement la normalisation v2/v3."""
    return mot.strip(PONCT).lower()


def utf8_etat(b: bytes) -> dict:
    """Exactement l'état UTF-8 v2/v3 : strict + décodage avec remplacement (queue incomplète tolérée)."""
    try:
        b.decode("utf-8")
        strict = True
    except UnicodeDecodeError:
        strict = False
    dec = codecs.getincrementaldecoder("utf-8")("replace")
    txt = dec.decode(b, final=False)
    return {"strict": strict, "invalides": txt.count("\ufffd"), "texte": txt}


def plus_long_cycle_consecutif(b: bytes) -> dict:
    """Le plus long x tel que xx apparaisse (la boucle immédiate) — copie v2/v3."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - 2 * L + 1):
            if b[i:i + L] == b[i + L:i + 2 * L]:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "position": i}
    return {"longueur": 0, "segment": "", "position": -1}


def plus_long_segment_repete(b: bytes) -> dict:
    """Le plus long segment (octets) qui reparaît au moins deux fois, sans chevauchement."""
    n = len(b)
    for L in range(n // 2, 0, -1):
        for i in range(n - L + 1):
            j = b.find(b[i:i + L], i + L)
            if j != -1:
                return {"longueur": L, "segment": b[i:i + L].decode("utf-8", "replace"),
                        "positions": [i, j]}
    return {"longueur": 0, "segment": "", "positions": []}


def occurrences_non_chevauchantes(b: bytes, seg: bytes) -> int:
    if not seg:
        return 0
    n, i = 0, 0
    while True:
        j = b.find(seg, i)
        if j < 0:
            return n
        n += 1
        i = j + len(seg)


def mots_normalises(texte: str) -> list[str]:
    """Mots normalisés exactement comme v2/v3."""
    mots = [normaliser(m) for m in texte.split() if m.strip()]
    return [m for m in mots if m]


def taux_vocab(mots: list[str], vocab: set[str]) -> float:
    return sum(1 for m in mots if m in vocab) / max(1, len(mots))


def repetition_trigrammes_max(mots: list[str]) -> int:
    tri = collections.Counter(zip(mots, mots[1:], mots[2:]))
    return max(tri.values()) if tri else 0


def boucle_v4(m: dict) -> bool:
    """Définition v4 (identique à la règle R3 v3) : cycle >= 12 o OU segment >= 16 o répété >= 3 fois."""
    cyc = m["plus_long_cycle_consecutif"]["longueur"]
    seg = m["plus_long_segment_repete"]
    return bool(cyc >= CYCLE_MIN or
                (seg["longueur"] >= SEGMENT_MIN and seg["occurrences"] >= SEGMENT_OCCURRENCES_MIN))


def mesurer_gen_v4(gen: bytes, analyseur, vocab_v14: set[str], vocab_50k: set[str]) -> dict:
    """Reproduit `tools.banc_palier1_critere.mesurer_gen` (métrique v3), avec `boucle_v4`."""
    e = utf8_etat(gen)
    texte = e["texte"]
    mots = mots_normalises(texte)
    val14 = taux_vocab(mots, vocab_v14)
    val50 = taux_vocab(mots, vocab_50k)
    rep_tri = repetition_trigrammes_max(mots)
    seg = plus_long_segment_repete(gen)
    seg["occurrences"] = (occurrences_non_chevauchantes(gen, seg["segment"].encode("utf-8"))
                          if seg["segment"] else 0)
    cyc = plus_long_cycle_consecutif(gen)
    # import paresseux : le module reste importable sans torch pour les tests CPU purs
    from tools.banc_grammaticalite import mesurer as mesurer_gram
    gram = mesurer_gram(texte, analyseur)
    res = {
        "octets": len(gen),
        "texte": texte,
        "utf8": {"strict": e["strict"], "invalides": e["invalides"]},
        "mots": len(mots),
        "mots_valides_v14_generation": round(val14, 4),
        "mots_valides_50k_generation": round(val50, 4),
        "repetition_trigrammes_generation": rep_tri,
        "plus_long_segment_repete": seg,
        "plus_long_cycle_consecutif": cyc,
        "grammaticalite": gram,
    }
    res["boucle_v4"] = boucle_v4(res)
    return res


def agreger_v4(lignes: list[dict]) -> dict:
    """Agrégat d'une graine (ou d'un bloc) ; mêmes clés que l'agrégat v3."""
    if not lignes:
        raise ValueError("agreger_v4 : aucune ligne")
    n = len(lignes)
    return {
        "textes": n,
        "utf8_strict": sum(1 for l in lignes if l["utf8"]["strict"]),
        "octets_invalides": sum(l["utf8"]["invalides"] for l in lignes),
        "mots_valides_v14_generation": round(
            sum(l["mots_valides_v14_generation"] for l in lignes) / n, 4),
        "mots_valides_50k_generation": round(
            sum(l["mots_valides_50k_generation"] for l in lignes) / n, 4),
        "repetition_trigrammes_generation_max": max(
            l["repetition_trigrammes_generation"] for l in lignes),
        "boucles": sum(1 for l in lignes if l["boucle_v4"]),
        "gv_moyen": round(sum(l["grammaticalite"]["gv"] for l in lignes) / n, 2),
        "sorties_avec_gv": sum(1 for l in lignes if l["grammaticalite"]["gv"] > 0),
        "ciment": round(sum(l["grammaticalite"]["ciment"] for l in lignes) / n, 4),
        "attaches": round(sum(l["grammaticalite"]["attaches"] for l in lignes) / n, 4),
    }


def juger_v4(agregats: list[dict]) -> dict:
    """Décision jointe A (R1–R4) sur les agrégats des graines pré-enregistrées.

    R2 exige la moyenne globale >= 0,50 ET chaque graine >= 0,50 ; R3 exige
    boucles/textes <= 10 % (soit <= 1/15 et <= 2/25 par les entiers) et le maximum
    des trigrammes <= 3 ; R4 exige >= 4 sorties avec GV à chaque graine ; le ciment
    est rapporté en diagnostic mais n'entre pas dans `passe_A`.
    """
    if not agregats:
        raise ValueError("juger_v4 : aucun agrégat")
    textes = sum(int(a["textes"]) for a in agregats)
    strict = sum(int(a["utf8_strict"]) for a in agregats)
    invalides = sum(int(a["octets_invalides"]) for a in agregats)
    v14s = [a["mots_valides_v14_generation"] for a in agregats]
    v14_moyenne = sum(v14s) / len(v14s)
    boucles = sum(int(a["boucles"]) for a in agregats)
    taux = (boucles / textes) if textes else 1.0
    trigrammes = max(int(a["repetition_trigrammes_generation_max"]) for a in agregats)
    gv_min = min(int(a["sorties_avec_gv"]) for a in agregats)
    ciment = sum(a["ciment"] for a in agregats) / len(agregats)

    regles = {
        "r1_utf8": bool(textes > 0 and strict == textes and invalides == 0),
        "r2_mots": bool(v14_moyenne >= SEUIL_V14 and min(v14s) >= SEUIL_V14),
        # entier : boucles <= 10 % <=> boucles * 10 <= textes (<= 1/15, <= 2/25)
        "r3_boucle": bool(textes > 0 and boucles * 10 <= textes and trigrammes <= SEUIL_TRIGRAMMES),
        "r4_syntaxe_gv": bool(textes > 0 and gv_min >= SEUIL_GV_GRAINE),
    }
    passe = all(regles.values())
    motifs = [nom for nom, ok in regles.items() if not ok]
    return {
        "graines": len(agregats),
        "textes": textes,
        "utf8_strict": strict,
        "octets_invalides": invalides,
        "v14_moyen_global": round(v14_moyenne, 4),
        "v14_min_graine": min(v14s),
        "v14_max_graine": max(v14s),
        "boucles": boucles,
        "taux_boucle": round(taux, 4),
        "boucles_max_autorisees": textes // 10 if textes else 0,
        "trigrammes_max": trigrammes,
        "gv_min_graine": gv_min,
        "ciment_moyen": round(ciment, 4),
        "ciment_diag_ge_040": bool(round(ciment, 4) >= 0.40),
        **regles,
        "passe_A": passe,
        "verdict": "PASSE" if passe else "refusé",
        "motifs_refus": motifs,
    }


# --------------------------------------------------------------------------- banc / GPU (imports paresseux)
def sha256_fichier(chemin: pathlib.Path) -> str:
    h = hashlib.sha256()
    with chemin.open("rb") as f:
        for bloc in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloc)
    return h.hexdigest()


def verifier_parite_v2(mm_v4: dict, mm_v2: dict) -> None:
    """Garde-fou : la métrique v4 doit être identique à la métrique v3 de `v2.mesurer_gen`."""
    cles = ("texte", "utf8", "mots", "mots_valides_v14_generation",
            "mots_valides_50k_generation", "repetition_trigrammes_generation",
            "plus_long_segment_repete", "plus_long_cycle_consecutif", "grammaticalite")
    for k in cles:
        if mm_v4[k] != mm_v2[k]:
            raise AssertionError(f"parité métrique v3 rompue sur {k!r} : {mm_v4[k]!r} != {mm_v2[k]!r}")


def charger_modele_v4(nom: str, device: str, v2) -> tuple[object, dict]:
    import torch
    spec = MODELES[nom]
    chemin = RACINE / spec["pt"]
    if not chemin.is_file():
        raise FileNotFoundError(f"checkpoint absent : {spec['pt']} (work/ non suivi)")
    side_path = chemin.with_name(chemin.name + ".json")
    sidecar = json.loads(side_path.read_text(encoding="utf-8")) if side_path.is_file() else {}
    sha = sha256_fichier(chemin)
    if spec["chargeur"] == "rope":
        from work.n2ac.rope_model import charge_rope
        m = charge_rope(str(chemin), device=device)
        chargeur = "work/n2ac/rope_model.charge_rope (NativeModelRoPE)"
    elif spec["chargeur"] == "absolute":
        m, _cfg, side2 = v2.charger_modele(spec["pt"], device)
        sidecar = sidecar or side2
        chargeur = "tools/banc_palier1_critere.charger_modele (NativeModel absolu)"
    else:
        raise SystemExit(f"chargeur inconnu : {spec['chargeur']}")
    meta = {
        "role": spec["role"],
        "pt": spec["pt"],
        "sha256": sha,
        "octets_fichier": chemin.stat().st_size,
        "chargeur": chargeur,
        "positions_effectives": "rope" if spec["chargeur"] == "rope" else "absolues",
        "window_effective": int(m.cfg.window),
        "max_pos_effectif": int(m.cfg.max_pos),
        "parametres_modele": int(m.nb_parametres()) if hasattr(m, "nb_parametres") else None,
        "sidecar": {k: sidecar.get(k) for k in
                    ("modele", "parametres", "pas", "corpus", "ppl_val", "window",
                     "positions", "init", "seq", "tetes")},
    }
    if "sha256_attendu" in spec:
        meta["sha256_attendu"] = spec["sha256_attendu"]
        meta["sha256_conforme"] = (sha == spec["sha256_attendu"])
    positions_side = sidecar.get("positions")
    if positions_side and positions_side != meta["positions_effectives"]:
        meta["avertissement_chargeur"] = (
            f"sidecar positions={positions_side} != chargeur {meta['positions_effectives']}")
    return m, meta


def ligne_sortie(gen: bytes, prompt: str, graine: int, analyseur, vocab_v14: set[str],
                 vocab_50k: set[str], v2=None, verifier_parite: bool = False) -> dict:
    mm = mesurer_gen_v4(gen, analyseur, vocab_v14, vocab_50k)
    if verifier_parite and v2 is not None:
        verifier_parite_v2(mm, v2.mesurer_gen(gen, analyseur))
    prefixe = mesurer_gen_v4(gen[:min(N_COURT, len(gen))], analyseur, vocab_v14, vocab_50k)
    return {
        "graine": graine,
        "prompt": prompt,
        "octets": len(gen),
        "octets_sha256": hashlib.sha256(gen).hexdigest(),
        "octets_hex": gen.hex(),
        "texte": mm["texte"],
        "utf8": mm["utf8"],
        "mots": mm["mots"],
        "mots_valides_v14_generation": mm["mots_valides_v14_generation"],
        "mots_valides_50k_generation": mm["mots_valides_50k_generation"],
        "repetition_trigrammes_generation": mm["repetition_trigrammes_generation"],
        "plus_long_cycle_consecutif": mm["plus_long_cycle_consecutif"],
        "plus_long_segment_repete": mm["plus_long_segment_repete"],
        "boucle_v4": mm["boucle_v4"],
        "grammaticalite": mm["grammaticalite"],
        "premiers_50": {
            "mots_valides_v14_generation": prefixe["mots_valides_v14_generation"],
            "repetition_trigrammes_generation": prefixe["repetition_trigrammes_generation"],
            "boucle_v4": prefixe["boucle_v4"],
            "gv": prefixe["grammaticalite"]["gv"],
            "ciment": prefixe["grammaticalite"]["ciment"],
        },
    }


def mesurer_modele_v4(nom: str, m, graines: list[int], analyseur,
                      vocab_v14: set[str], vocab_50k: set[str], v2) -> dict:
    out = {}
    premiere = True
    for g in graines:
        lignes = []
        for prompt in PROMPTS:
            gen = v2.generer(m, prompt, N, REGIME["top_k"], REGIME["temperature"], g)
            ligne = ligne_sortie(gen, prompt, g, analyseur, vocab_v14, vocab_50k,
                                 v2=v2, verifier_parite=premiere)
            premiere = False
            lignes.append(ligne)
            print(f"[{nom}/g{g}] {prompt!r} → {ligne['texte'][:70]!r} "
                  f"boucle={ligne['boucle_v4']} v14={ligne['mots_valides_v14_generation']:.3f}",
                  file=sys.stderr, flush=True)
        ag = agreger_v4(lignes)
        out[str(g)] = {"agregat": ag, "sorties": lignes}
    decision = juger_v4([out[str(g)]["agregat"] for g in graines])
    return {"graines": out, "decision": decision}


def charger_aleatoire_v4(device: str, v2):
    import torch
    from tools.native_model import NativeConfig
    ck = torch.load(str(RACINE / MODELES["q28_142m"]["pt"]), map_location="cpu",
                    weights_only=False)
    cfg = NativeConfig(**{k: v for k, v in ck["config"].items()
                          if k in NativeConfig.__annotations__})
    return v2.charger_aleatoire(cfg, device, graine=1234), cfg


def mesurer_aleatoire_v4(graines: list[int], device: str, analyseur,
                         vocab_v14: set[str], vocab_50k: set[str], v2) -> dict:
    import torch
    m, _cfg = charger_aleatoire_v4(device, v2)
    out = {}
    for g in graines:
        lignes = []
        for prompt in PROMPTS:
            gen = v2.generer(m, prompt, N, REGIME["top_k"], REGIME["temperature"], g)
            ligne = ligne_sortie(gen, prompt, g, analyseur, vocab_v14, vocab_50k)
            lignes.append(ligne)
            print(f"[aleatoire/g{g}] {prompt!r} → {ligne['texte'][:70]!r} "
                  f"boucle={ligne['boucle_v4']} v14={ligne['mots_valides_v14_generation']:.3f}",
                  file=sys.stderr, flush=True)
        out[str(g)] = {"agregat": agreger_v4(lignes), "sorties": lignes}
    del m
    if device.startswith("cuda"):
        torch.cuda.empty_cache()
    decision = juger_v4([out[str(g)]["agregat"] for g in graines])
    return {"role": "contrôle négatif : poids au hasard (architecture q28, graine de poids 1234)",
            "graine_poids": 1234, "graines": out, "decision": decision}


_P_UNIGRAMME = None


def probabilites_unigramme():
    """Distribution d'octets du corpus, exactement comme `v2.generer_unigramme` (4 Mo)."""
    global _P_UNIGRAMME
    if _P_UNIGRAMME is None:
        import numpy as np
        freq = np.zeros(256, dtype=np.float64)
        corpus = RACINE / "data/corpus_wiki_fr_palier1/train.txt"
        with corpus.open("rb") as f:
            bloc = f.read(4 * 1024 * 1024)
        for b in range(256):
            freq[b] = bloc.count(bytes([b]))
        _P_UNIGRAMME = freq / freq.sum()
    return _P_UNIGRAMME


def generer_unigramme_graine(graine: int, n: int, prompts: list[str]) -> list[bytes]:
    """Même tirage que v3 par graine : un `default_rng(graine)` puis 5 tirages de n octets."""
    import numpy as np
    p = probabilites_unigramme()
    rng = np.random.default_rng(graine)
    return [rng.choice(256, size=n, p=p).astype(np.uint8).tobytes() for _ in prompts]


def mesurer_unigramme_v4(graines: list[int], analyseur, vocab_v14: set[str],
                         vocab_50k: set[str]) -> dict:
    out = {}
    for g in graines:
        lignes = []
        for prompt, gen in zip(PROMPTS, generer_unigramme_graine(g, N, PROMPTS)):
            ligne = ligne_sortie(gen, prompt, g, analyseur, vocab_v14, vocab_50k)
            lignes.append(ligne)
            print(f"[unigramme/g{g}] {prompt!r} → {ligne['texte'][:70]!r} "
                  f"boucle={ligne['boucle_v4']} v14={ligne['mots_valides_v14_generation']:.3f}",
                  file=sys.stderr, flush=True)
        out[str(g)] = {"agregat": agreger_v4(lignes), "sorties": lignes}
    decision = juger_v4([out[str(g)]["agregat"] for g in graines])
    return {"role": "contrôle négatif : octets tirés à la fréquence du corpus, sans modèle",
            "graines": out, "decision": decision}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--graines", default=",".join(str(g) for g in GRAINES_CONFIRMATION),
                    help="graines séparées par des virgules "
                         "(confirmation pré-enregistrée : 2026,2718,31415,1618,4242)")
    ap.add_argument("--modeles",
                    default="q28_142m,142m_rope_8k,palier1_73m,reference_34m,reference_34m_rope",
                    help="noms de MODELES séparés par des virgules")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--controles", action="store_true",
                    help="ajouter les contrôles négatifs aléatoire + unigramme sur les mêmes graines")
    ap.add_argument("--sortie", default="reports/palier1-critere-v4-confirmation.json")
    a = ap.parse_args()

    graines = [int(x.strip()) for x in a.graines.split(",") if x.strip()]
    noms = [x.strip() for x in a.modeles.split(",") if x.strip()]
    for nom in noms:
        if nom not in MODELES:
            raise SystemExit(f"modèle inconnu : {nom} (connus : {', '.join(MODELES)})")
    if not graines:
        raise SystemExit("--graines vide")
    if len(set(graines)) != len(graines):
        raise SystemExit("--graines contient des doublons")

    import torch
    import tools.banc_palier1_critere as v2
    from tools import bloc_linguistique as bl
    v2.VOCAB_V14 = v2.charger_vocab_v14()
    v2.VOCAB_50K = v2.charger_vocab_50k(RACINE / "work/palier1-banc/vocab50k.json")
    analyseur = bl.Heuristique()
    vocab_v14, vocab_50k = v2.VOCAB_V14, v2.VOCAB_50K

    crit_path = RACINE / "reports/palier1-critere-v4.json"
    crit_sha = sha256_fichier(crit_path)
    t0 = time.perf_counter()
    res = {
        "schema": "drave.palier1-critere-v4-confirmation",
        "version": 1,
        "date": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "critere": {
            "source": "reports/palier1-critere-v4.json",
            "sha256": crit_sha,
            "sha256_attendu": CRITERE_SHA_ATTENDU,
            "conforme": crit_sha == CRITERE_SHA_ATTENDU,
            "regime": REGIME,
            "prompts": PROMPTS,
            "graines": graines,
            "graines_developpement": GRAINES_DEVELOPPEMENT,
            "octets": N,
            "seuils": {"v14": SEUIL_V14, "taux_boucle": SEUIL_BOUCLE,
                       "trigrammes": SEUIL_TRIGRAMMES, "gv_par_graine": SEUIL_GV_GRAINE},
            "decision_A": "ET joint de R1–R4 sur toutes les sorties ; ciment diagnostic non décisif",
        },
        "dispositif": {
            "outil": "tools/banc_palier1_critere_v4.py",
            "device": a.device,
            "torch": torch.__version__,
            "metrique": "celle de tools/banc_palier1_critere.mesurer_gen (v3), parité vérifiée "
                        "sur la première sortie de chaque modèle",
            "juge": "tools.bloc_linguistique.Heuristique",
            "lexiques": {"v14": len(vocab_v14), "corpus_50k": len(vocab_50k)},
            "graines_ordinaires": graines,
            "greedy_mesure": False,
            "note_greedy": "greedy non mesuré (non jugeant ; voir rapport de confirmation)",
        },
        "modeles": {},
        "controles": {},
    }

    for nom in noms:
        print(f"[{nom}] chargement {MODELES[nom]['pt']} ({MODELES[nom]['chargeur']}) …",
              file=sys.stderr, flush=True)
        m, meta = charger_modele_v4(nom, a.device, v2)
        r = mesurer_modele_v4(nom, m, graines, analyseur, vocab_v14, vocab_50k, v2)
        r.update(meta)
        res["modeles"][nom] = r
        d = r["decision"]
        print(f"[{nom}] {d['verdict']} — R1={d['r1_utf8']} R2={d['r2_mots']} "
              f"R3={d['r3_boucle']} R4={d['r4_syntaxe_gv']} "
              f"(V14 {d['v14_moyen_global']:.4f}, boucles {d['boucles']}/{d['textes']}, "
              f"trigr. {d['trigrammes_max']})", file=sys.stderr, flush=True)
        del m
        if a.device.startswith("cuda"):
            torch.cuda.empty_cache()

    if a.controles:
        print("[aleatoire] chargement poids au hasard (archi q28, graine poids 1234) …",
              file=sys.stderr, flush=True)
        c_al = mesurer_aleatoire_v4(graines, a.device, analyseur, vocab_v14, vocab_50k, v2)
        res["controles"]["aleatoire"] = c_al
        d = c_al["decision"]
        print(f"[aleatoire] {d['verdict']} — R1={d['r1_utf8']} R2={d['r2_mots']} "
              f"R3={d['r3_boucle']} R4={d['r4_syntaxe_gv']}", file=sys.stderr, flush=True)
        c_uni = mesurer_unigramme_v4(graines, analyseur, vocab_v14, vocab_50k)
        res["controles"]["unigramme"] = c_uni
        d = c_uni["decision"]
        print(f"[unigramme] {d['verdict']} — R1={d['r1_utf8']} R2={d['r2_mots']} "
              f"R3={d['r3_boucle']} R4={d['r4_syntaxe_gv']}", file=sys.stderr, flush=True)

    res["duree_s"] = round(time.perf_counter() - t0, 1)
    p = pathlib.Path(a.sortie)
    if not p.is_absolute():
        p = RACINE / p
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"\nécrit {p} en {res['duree_s']} s", file=sys.stderr)

    print("| modèle | R1 UTF-8 | R2 V14 | R3 boucles | R4 GV | A v4 |")
    print("|---|:---:|:---:|:---:|:---:|:---:|")
    for nom, r in res["modeles"].items():
        d = r["decision"]
        print(f"| {nom} | {'✅' if d['r1_utf8'] else '❌'} ({d['utf8_strict']}/{d['textes']}) | "
              f"{'✅' if d['r2_mots'] else '❌'} ({d['v14_moyen_global']:.3f}) | "
              f"{'✅' if d['r3_boucle'] else '❌'} ({d['boucles']}/{d['textes']}, "
              f"trigr. {d['trigrammes_max']}) | "
              f"{'✅' if d['r4_syntaxe_gv'] else '❌'} (min {d['gv_min_graine']}/5) | "
              f"**{d['verdict']}** |")
    for nom, r in res["controles"].items():
        d = r["decision"]
        print(f"| contrôle {nom} | {'✅' if d['r1_utf8'] else '❌'} ({d['utf8_strict']}/{d['textes']}) | "
              f"{'✅' if d['r2_mots'] else '❌'} ({d['v14_moyen_global']:.3f}) | "
              f"{'✅' if d['r3_boucle'] else '❌'} ({d['boucles']}/{d['textes']}, "
              f"trigr. {d['trigrammes_max']}) | "
              f"{'✅' if d['r4_syntaxe_gv'] else '❌'} (min {d['gv_min_graine']}/5) | "
              f"**{d['verdict']}** |")


if __name__ == "__main__":
    main()
