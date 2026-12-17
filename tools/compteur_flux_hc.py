#!/usr/bin/env python3
"""Compteur de **flux HC** (hyper-connexions) dérivé du GGUF et du code mHC.

Contexte (A6.2, rapport `reports/rapport-flux-a6.2.md` §4) : la trace DRVF du
moteur ne compte pas les copies HC (`hc × hidden` par raccord). Ce script donne
le **compteur dérivé** — sans modifier le moteur Rust — en lisant :

  * le vrai GGUF (en-tête seulement, pas les 341 Go) : taille, architecture,
    `hidden`, nombre de couches, `hc_mult`, iters Sinkhorn, et les tenseurs
    `blk.<l>.hc_{attn,ffn}_{fn,base,scale}.weight` qui prouvent les raccords ;
  * la chaîne **mHC retardée** de DeepSeek-V4.1 telle qu'écrite dans
    `drave-core/src/model.rs` (`Hc::sortie`, `Hc::melanger`, `Hc::retro`,
    champs `Vec<f32>`, raccords par couche = attention + FFN, `pre` portée d'un
    raccord au suivant, tête sans poids appris qui replie les copies) ;
  * le témoin synthétique `tools/mhc_v41_synthetique.py` (formes/tailles des
    copies, mélanges et coefficients) pour valider la formule.

Convention du chiffre principal (« borne basse ») :

    flux_HC = jetons × couches × raccords_par_couche × (hc_mult × hidden)

c'est-à-dire **un état HC** (`hc` copies × `hidden` valeurs f32) par raccord.
Sont exclus : sorties d'experts/FFN, poids, cache KV, engram, normes et
intermédiaires de calcul. La « borne haute » compte les accès réels au buffer
d'état dans le forward (sortie lit C, mélanger lit C, retro lit C et écrit C =
4C) plus les coefficients des raccords (`2·hc + hc²` mélanges `pre/post/comb`
et `hc` valeurs de `pre` portée). La borne intermédiaire n'ajoute que ces
coefficients à l'état (C + 2·hc + hc² + hc).

Refus nommés (aucune invention de dimension) :
    MODELE_ABSENT        modèle local introuvable
    FORMAT_NON_GGUF      en-tête illisible / pas un GGUF
    CONFIG_INCOMPLETE    clé requise absente (config injectée)
    CONFIG_INCOHERENTE   dimensions ou déclarations HC contradictoires

Usage :
    python3 tools/compteur_flux_hc.py probe [modele.gguf]
    python3 tools/compteur_flux_hc.py config [modele.gguf]
    python3 tools/compteur_flux_hc.py flux [modele.gguf] [--jetons 128]
    python3 tools/compteur_flux_hc.py flux --config-injectee config.json
    python3 tools/compteur_flux_hc.py temoin

Par défaut le modèle est
`/home/stephane/FastNVMe/modeles-lourds/DeepSeek-V4.1-Flash-Q2.gguf`.
Aucun fichier n'est écrit par ce script.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import struct
import sys
from pathlib import Path

CHEMIN_MODELE_LOCAL = "/home/stephane/FastNVMe/modeles-lourds/DeepSeek-V4.1-Flash-Q2.gguf"
JETONS_DEFAUT = 128
DTYPE_OCTETS = {"f32": 4, "f16": 2, "bf16": 2}
DTYPE_RESIDU_MOTEUR = "f32"   # model.rs : `x: Vec<f32>`, `Hc` en `Vec<f32>`

# GGUF : tailles fixes des types scalaires (cf. gguf.rs / verifier_v41_mhc.py).
_TAILLES_SCALAIRES = {0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1,
                      10: 8, 11: 8, 12: 8}
_FORMATS_SCALAIRES = {0: "<B", 1: "<b", 2: "<H", 3: "<h", 4: "<I", 5: "<i",
                      6: "<f", 7: "<?", 10: "<Q", 11: "<q", 12: "<d"}


class RefusCompteur(Exception):
    """Refus nommé : le code est stable et testable, le message dit pourquoi."""

    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.message = message


# --------------------------------------------------------------------------
# Lecture d'en-tête GGUF (métadonnées + table des tenseurs, sans les poids)
# --------------------------------------------------------------------------

def _fichiers_gguf(chemin: str) -> list[str]:
    """Le fichier, ou ses fragments `...-00001-of-0000N.gguf` s'ils existent."""
    if os.path.exists(chemin):
        return [chemin]
    m = re.match(r"^(.*)-(\d{5})-of-(\d{5})\.gguf$", chemin)
    if m:
        base, _, n = m.group(1), m.group(2), int(m.group(3))
        fragments = [f"{base}-{i:05d}-of-{n:05d}.gguf" for i in range(1, n + 1)]
        if all(os.path.exists(f) for f in fragments):
            return fragments
    raise RefusCompteur("MODELE_ABSENT", f"modèle local introuvable : {chemin}")


def _lire_chaine(f) -> str:
    brut = f.read(8)
    if len(brut) != 8:
        raise RefusCompteur("FORMAT_NON_GGUF", "en-tête GGUF tronqué (longueur de chaîne)")
    n = struct.unpack("<Q", brut)[0]
    if n > 1 << 28:
        raise RefusCompteur("FORMAT_NON_GGUF", f"chaîne GGUF déraisonnable ({n} octets)")
    donnees = f.read(n)
    if len(donnees) != n:
        raise RefusCompteur("FORMAT_NON_GGUF", "chaîne GGUF tronquée")
    return donnees.decode("utf-8", "replace")


def _lire_valeur(f, t: int):
    if t == 8:
        return _lire_chaine(f)
    if t == 9:
        brut = f.read(12)
        if len(brut) != 12:
            raise RefusCompteur("FORMAT_NON_GGUF", "tableau GGUF tronqué")
        et, n = struct.unpack("<IQ", brut)
        if n > 1 << 28:
            raise RefusCompteur("FORMAT_NON_GGUF", f"tableau GGUF déraisonnable ({n})")
        return [_lire_valeur(f, et) for _ in range(n)]
    if t not in _TAILLES_SCALAIRES:
        raise RefusCompteur("FORMAT_NON_GGUF", f"type GGUF inconnu {t}")
    taille = _TAILLES_SCALAIRES[t]
    brut = f.read(taille)
    if len(brut) != taille:
        raise RefusCompteur("FORMAT_NON_GGUF", "valeur GGUF tronquée")
    return struct.unpack(_FORMATS_SCALAIRES[t], brut)[0]


def _sauter_valeur(f, t: int) -> None:
    """Avance sans matérialiser les grosses métadonnées (tokens, merges…)."""
    if t == 8:
        brut = f.read(8)
        if len(brut) != 8:
            raise RefusCompteur("FORMAT_NON_GGUF", "chaîne GGUF tronquée")
        n = struct.unpack("<Q", brut)[0]
        f.seek(n, os.SEEK_CUR)
        return
    if t == 9:
        brut = f.read(12)
        if len(brut) != 12:
            raise RefusCompteur("FORMAT_NON_GGUF", "tableau GGUF tronqué")
        et, n = struct.unpack("<IQ", brut)
        if et == 8 or et == 9:
            for _ in range(n):
                _sauter_valeur(f, et)
        elif et in _TAILLES_SCALAIRES:
            f.seek(_TAILLES_SCALAIRES[et] * n, os.SEEK_CUR)
        else:
            raise RefusCompteur("FORMAT_NON_GGUF", f"type de tableau GGUF inconnu {et}")
        return
    if t not in _TAILLES_SCALAIRES:
        raise RefusCompteur("FORMAT_NON_GGUF", f"type GGUF inconnu {t}")
    f.seek(_TAILLES_SCALAIRES[t], os.SEEK_CUR)


def _cle_interessante(cle: str) -> bool:
    if cle in ("general.architecture", "general.name", "general.source.url"):
        return True
    return cle.endswith((
        ".hidden_size", ".embedding_length", ".num_hidden_layers", ".block_count",
        ".hc_mult", ".hc_sinkhorn_iters", ".hc_eps", ".context_length",
        ".hyper_connection.count", ".hyper_connection.sinkhorn_iterations",
        ".hyper_connection.epsilon", ".config", ".dtype",
    ))


def lire_gguf_entete(chemin: str) -> dict:
    """Lit seulement l'en-tête : métadonnées utiles + table des tenseurs."""
    fichiers = _fichiers_gguf(chemin)
    metadonnees: dict = {}
    tenseurs: dict[str, dict] = {}
    taille_totale = 0
    for idx, fichier in enumerate(fichiers):
        taille_totale += os.path.getsize(fichier)
        with open(fichier, "rb") as f:
            magie = f.read(4)
            if magie != b"GGUF":
                raise RefusCompteur("FORMAT_NON_GGUF", f"{fichier} : magie {magie!r} ≠ b'GGUF'")
            version = struct.unpack("<I", f.read(4))[0]
            if version not in (2, 3):
                raise RefusCompteur("FORMAT_NON_GGUF", f"{fichier} : version GGUF {version} non gérée")
            n_tenseurs, n_kv = struct.unpack("<QQ", f.read(16))
            for _ in range(n_kv):
                cle = _lire_chaine(f)
                type_v = struct.unpack("<I", f.read(4))[0]
                if _cle_interessante(cle):
                    valeur = _lire_valeur(f, type_v)
                    if cle not in metadonnees:
                        metadonnees[cle] = valeur
                else:
                    _sauter_valeur(f, type_v)
            for _ in range(n_tenseurs):
                nom = _lire_chaine(f)
                nd = struct.unpack("<I", f.read(4))[0]
                dims = [struct.unpack("<Q", f.read(8))[0] for _ in range(nd)]
                ttype = struct.unpack("<I", f.read(4))[0]
                _offset = struct.unpack("<Q", f.read(8))[0]
                if nom not in tenseurs:
                    tenseurs[nom] = {"dims": dims, "type": ttype, "fragment": idx}
    return {
        "fichiers": fichiers,
        "taille_octets": taille_totale,
        "metadonnees": metadonnees,
        "tenseurs": tenseurs,
    }


# --------------------------------------------------------------------------
# Configuration HC extraite (GGUF réel ou config injectée)
# --------------------------------------------------------------------------

def _json_config(meta: dict, arch: str | None) -> dict:
    candidats = []
    if arch:
        candidats += [f"{arch}.config", "config"]
    candidats += [k for k in meta if k.endswith(".config")]
    for cle in candidats:
        valeur = meta.get(cle)
        if isinstance(valeur, str) and valeur.lstrip().startswith("{"):
            try:
                obj = json.loads(valeur)
                if isinstance(obj, dict):
                    return obj
            except json.JSONDecodeError:
                continue
    return {}


def _premier(meta: dict, arch: str | None, suffixes: list[str],
             config_json: dict, cles_json: list[str]):
    """Cherche une clé GGUF `<arch>.<suffixe>` puis le JSON de config.

    Rend `(valeur, source)` ; aucune valeur par défaut n'est inventée ici.
    """
    for suffixe in suffixes:
        candidats = []
        if arch:
            candidats.append(f"{arch}.{suffixe}")
        candidats.append(suffixe)
        for cle in candidats:
            if cle in meta:
                return meta[cle], f"gguf:{cle}"
    for cle in cles_json:
        if cle in config_json:
            return config_json[cle], f"json:{cle}"
    return None, None


def _entier(valeur, nom: str) -> int:
    if isinstance(valeur, bool) or not isinstance(valeur, (int, float)):
        raise RefusCompteur("CONFIG_INCOHERENTE", f"{nom} non entier : {valeur!r}")
    if isinstance(valeur, float) and not valeur.is_integer():
        raise RefusCompteur("CONFIG_INCOHERENTE", f"{nom} non entier : {valeur!r}")
    return int(valeur)


def analyser_gguf(chemin: str) -> dict:
    """Lit le GGUF et rend la config HC validée (ou refuse nommément)."""
    entete = lire_gguf_entete(chemin)
    meta = entete["metadonnees"]
    tenseurs = entete["tenseurs"]

    arch = meta.get("general.architecture")
    config_json = _json_config(meta, arch if isinstance(arch, str) else None)
    if not isinstance(arch, str) or not arch:
        arch = config_json.get("model_type") or config_json.get("architecture")
    if not isinstance(arch, str) or not arch:
        raise RefusCompteur("CONFIG_INCOHERENTE", "architecture absente du GGUF")

    hidden_v, hidden_src = _premier(
        meta, arch, ["hidden_size", "embedding_length"], config_json,
        ["hidden_size", "hidden_dim", "d_model"])
    couches_v, couches_src = _premier(
        meta, arch, ["num_hidden_layers", "block_count"], config_json,
        ["num_hidden_layers", "n_layer", "num_layers"])
    if hidden_v is None:
        raise RefusCompteur("CONFIG_INCOMPLETE", "hidden absent (ni GGUF ni config JSON)")
    if couches_v is None:
        raise RefusCompteur("CONFIG_INCOMPLETE", "nombre de couches absent (ni GGUF ni config JSON)")
    hidden = _entier(hidden_v, "hidden")
    couches = _entier(couches_v, "couches")
    if hidden <= 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"hidden={hidden} ≤ 0")
    if couches <= 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"couches={couches} ≤ 0")

    hc_mult_v, hc_mult_src = _premier(
        meta, arch, ["hc_mult", "hyper_connection.count"], config_json,
        ["hc_mult", "hyper_connection_count"])
    iters_v, iters_src = _premier(
        meta, arch, ["hc_sinkhorn_iters", "hyper_connection.sinkhorn_iterations"],
        config_json, ["hc_sinkhorn_iters"])
    eps_v, eps_src = _premier(
        meta, arch, ["hc_eps", "hyper_connection.epsilon"], config_json, ["hc_eps"])

    # Contrôle de cohérence des deux sources si elles coexistent (GGUF + JSON).
    for nom, cle_json in (("hc_mult", "hc_mult"), ("hc_sinkhorn_iters", "hc_sinkhorn_iters"),
                          ("hc_eps", "hc_eps")):
        cle_gguf = f"{arch}.{nom}" if f"{arch}.{nom}" in meta else None
        if cle_gguf and cle_json in config_json:
            a, b = meta[cle_gguf], config_json[cle_json]
            if isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) > 1e-6:
                raise RefusCompteur(
                    "CONFIG_INCOHERENTE",
                    f"{nom} diffère entre {cle_gguf}={a!r} et JSON {cle_json}={b!r}")

    # Les tenseurs HC : la preuve structurelle des raccords.
    motif = re.compile(r"^blk\.(\d+)\.hc_(attn|ffn)_(fn|base|scale)\.weight$")
    par_couche: dict[int, dict[str, dict[str, tuple]]] = {}
    total_tenseurs_hc = 0
    for nom, info in tenseurs.items():
        m = motif.match(nom)
        if not m:
            continue
        couche, raccord, genre = int(m.group(1)), m.group(2), m.group(3)
        par_couche.setdefault(couche, {}).setdefault(raccord, {})[genre] = (nom, info["dims"])
        total_tenseurs_hc += 1

    hc_present = bool(par_couche)
    if hc_mult_v is None:
        if hc_present:
            raise RefusCompteur(
                "CONFIG_INCOHERENTE",
                "tenseurs hc_* présents mais hc_mult absent des métadonnées et du JSON")
        hc_mult = 1
        hc_mult_declare = None
    else:
        hc_mult = _entier(hc_mult_v, "hc_mult")
        hc_mult_declare = hc_mult
        if hc_mult < 1:
            raise RefusCompteur("CONFIG_INCOHERENTE", f"hc_mult={hc_mult} < 1")

    if not hc_present and hc_mult_declare is not None and hc_mult_declare > 1:
        raise RefusCompteur(
            "CONFIG_INCOHERENTE",
            f"hc_mult={hc_mult_declare} déclaré mais aucun tenseur hc_* dans le GGUF")

    raccords_noms: list[str] = []
    raccords_par_couche = 0
    couches_avec_hc = 0
    mixes_par_raccord = 2 * hc_mult + hc_mult * hc_mult
    if hc_present:
        if hc_mult == 1:
            # hc=1 : formule réduite (1 copie), tenseurs attendus de tailles hc=1.
            pass
        # Toutes les couches 0..couches-1 doivent porter le même jeu de raccords.
        for l in range(couches):
            if l not in par_couche:
                raise RefusCompteur(
                    "CONFIG_INCOHERENTE",
                    f"couche {l} sans tenseur hc_* alors que d'autres en ont")
        jeux = []
        for l in range(couches):
            jeux.append(tuple(sorted(par_couche[l].keys())))
        if len(set(jeux)) != 1:
            raise RefusCompteur(
                "CONFIG_INCOHERENTE",
                f"raccords HC hétérogènes entre couches : {sorted(set(jeux))}")
        raccords_noms = list(jeux[0])
        raccords_par_couche = len(raccords_noms)
        couches_avec_hc = couches
        for couche, raccords in par_couche.items():
            for raccord, genres in raccords.items():
                attendus = {"fn", "base", "scale"}
                if set(genres) != attendus:
                    raise RefusCompteur(
                        "CONFIG_INCOHERENTE",
                        f"blk.{couche}.hc_{raccord} : tenseurs {sorted(genres)} ≠ {sorted(attendus)}")
                nom_fn, dims_fn = genres["fn"]
                nom_base, dims_base = genres["base"]
                nom_scale, dims_scale = genres["scale"]
                attendu_fn = [hc_mult * hidden, mixes_par_raccord]
                if list(dims_fn[:2]) != attendu_fn:
                    raise RefusCompteur(
                        "CONFIG_INCOHERENTE",
                        f"{nom_fn} : dims {dims_fn} ≠ {attendu_fn} "
                        f"(hc_mult={hc_mult}, hidden={hidden}, mélanges={mixes_par_raccord})")
                if not dims_base or dims_base[0] != mixes_par_raccord:
                    raise RefusCompteur(
                        "CONFIG_INCOHERENTE",
                        f"{nom_base} : dims {dims_base} ≠ [{mixes_par_raccord}]")
                if not dims_scale or dims_scale[0] != 3:
                    raise RefusCompteur(
                        "CONFIG_INCOHERENTE",
                        f"{nom_scale} : dims {dims_scale} ≠ [3] (pre/post/comb)")
    # else : pas de tenseur HC ; `raccords_total` sera 0 et le flux nul.

    statut = ("SANS_HC" if not hc_present
              else ("HC_REDUIT" if hc_mult == 1 else "HC_MESURE"))
    return {
        "statut": statut,
        "source": "gguf",
        "chemin": os.path.abspath(chemin),
        "fichiers": [os.path.abspath(f) for f in entete["fichiers"]],
        "present": True,
        "taille_octets": entete["taille_octets"],
        "taille_go": entete["taille_octets"] / 1e9,
        "nom": meta.get("general.name"),
        "architecture": arch,
        "hidden": hidden,
        "couches": couches,
        "hc_present": hc_present,
        "hc_mult": hc_mult,
        "hc_mult_declare": hc_mult_declare,
        "hc_mult_source": hc_mult_src,
        "hc_sinkhorn_iters": None if iters_v is None else _entier(iters_v, "hc_sinkhorn_iters"),
        "hc_sinkhorn_iters_source": iters_src,
        "hc_eps": None if eps_v is None else float(eps_v),
        "hc_eps_source": eps_src,
        "raccords_noms": raccords_noms,
        "raccords_par_couche": raccords_par_couche,
        "raccords_total": couches * raccords_par_couche,
        "couches_avec_hc": couches_avec_hc,
        "mixes_par_raccord": mixes_par_raccord,
        "tenseurs_hc": total_tenseurs_hc,
        "dtype_residu": DTYPE_RESIDU_MOTEUR,
        "dtype_residu_source": "model.rs : forward `x: Vec<f32>`, `Hc` en Vec<f32>, Hc::melanger/retro en &[f32]",
        "hidden_source": hidden_src,
        "couches_source": couches_src,
        "dtype_declare_gguf": config_json.get("dtype"),
    }


def valider_config_injectee(config: dict) -> dict:
    """Valide une config factice/injectée : exige les champs, n'invente rien."""
    if not isinstance(config, dict):
        raise RefusCompteur("CONFIG_INCOMPLETE", "config injectée : objet JSON attendu")
    requis = ("hidden", "couches", "hc_mult", "raccords_par_couche")
    for champ in requis:
        if champ not in config:
            raise RefusCompteur("CONFIG_INCOMPLETE", f"champ requis absent : {champ}")
    hidden = _entier(config["hidden"], "hidden")
    couches = _entier(config["couches"], "couches")
    hc_mult = _entier(config["hc_mult"], "hc_mult")
    rpc = _entier(config["raccords_par_couche"], "raccords_par_couche")
    if hidden <= 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"hidden={hidden} ≤ 0")
    if couches <= 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"couches={couches} ≤ 0")
    if rpc < 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"raccords_par_couche={rpc} < 0")
    if hc_mult < 1:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"hc_mult={hc_mult} < 1")
    if rpc == 0 and hc_mult > 1:
        raise RefusCompteur(
            "CONFIG_INCOHERENTE",
            f"hc_mult={hc_mult} > 1 mais raccords_par_couche=0")
    hc_present = bool(config.get("hc_present", rpc > 0))
    if hc_present and rpc == 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", "hc_present=true avec raccords_par_couche=0")
    mixes = 2 * hc_mult + hc_mult * hc_mult
    if "mixes_par_raccord" in config:
        mixes_decl = _entier(config["mixes_par_raccord"], "mixes_par_raccord")
        if mixes_decl != mixes:
            raise RefusCompteur(
                "CONFIG_INCOHERENTE",
                f"mixes_par_raccord={mixes_decl} ≠ 2·hc+hc²={mixes}")
    statut = ("SANS_HC" if not hc_present or rpc == 0
              else ("HC_REDUIT" if hc_mult == 1 else "HC_MESURE"))
    return {
        "statut": statut,
        "source": "config_injectee",
        "architecture": config.get("architecture"),
        "hidden": hidden,
        "couches": couches,
        "hc_present": hc_present,
        "hc_mult": hc_mult,
        "raccords_par_couche": rpc,
        "raccords_total": couches * rpc,
        "mixes_par_raccord": mixes,
        "dtype_residu": config.get("dtype_residu", DTYPE_RESIDU_MOTEUR),
    }


# --------------------------------------------------------------------------
# La formule paramétrée
# --------------------------------------------------------------------------

def _borne_par_raccord(config: dict, mode: str, octets_par_valeur: int,
                        jetons: int) -> dict:
    hc = config["hc_mult"]
    hidden = config["hidden"]
    raccords = config["raccords_total"]
    C = hc * hidden                     # un état HC complet : hc copies × hidden
    mixes = config["mixes_par_raccord"]  # 2·hc + hc² : pre/post/comb
    porte = hc                          # `pre` portée d'un raccord au suivant
    if mode == "borne_basse":
        par_raccord = C
        convention = "1 état HC (hc×hidden) par raccord, compté une fois (formule demandée)"
    elif mode == "etat_plus_coefficients":
        par_raccord = C + mixes + porte
        convention = "état HC + coefficients du raccord (2·hc+hc² mélanges + hc pre porté)"
    elif mode == "borne_haute":
        par_raccord = 4 * C + mixes + porte
        convention = ("accès buffer du forward : sortie lit C + mélanger lit C + "
                      "retro lit C et écrit C (4C), + mélanges et pre porté (majorant)")
    else:
        raise RefusCompteur("MODE_INCONNU", mode)
    par_jeton = par_raccord * raccords
    par_passe = par_jeton * jetons
    return {
        "convention": convention,
        "valeurs_par_raccord": par_raccord,
        "valeurs_par_jeton": par_jeton,
        "octets_par_jeton": par_jeton * octets_par_valeur,
        "valeurs_par_passe": par_passe,
        "octets_par_passe": par_passe * octets_par_valeur,
        "mio_par_passe": par_passe * octets_par_valeur / (1 << 20),
        "mo_par_passe": par_passe * octets_par_valeur / 1e6,
    }


def calculer_flux(config: dict, jetons: int = JETONS_DEFAUT,
                  dtype: str = DTYPE_RESIDU_MOTEUR) -> dict:
    """Formule paramétrée : aucune constante de flux V4.1 n'est codée en dur."""
    if not isinstance(jetons, int) or isinstance(jetons, bool) or jetons <= 0:
        raise RefusCompteur("CONFIG_INCOHERENTE", f"jetons={jetons!r} invalide")
    if dtype not in DTYPE_OCTETS:
        raise RefusCompteur("DTYPE_INCONNU", f"dtype {dtype!r} (connus : {sorted(DTYPE_OCTETS)})")
    if config.get("source") != "config_injectee":
        config = {
            "statut": config.get("statut"),
            "source": "normalisee",
            "architecture": config.get("architecture"),
            "hidden": config["hidden"],
            "couches": config["couches"],
            "hc_present": config.get("hc_present", config.get("raccords_par_couche", 0) > 0),
            "hc_mult": config["hc_mult"],
            "raccords_par_couche": config["raccords_par_couche"],
            "raccords_total": config.get("raccords_total",
                                         config["couches"] * config["raccords_par_couche"]),
            "mixes_par_raccord": config.get("mixes_par_raccord",
                                            2 * config["hc_mult"] + config["hc_mult"] ** 2),
            "dtype_residu": config.get("dtype_residu", dtype),
        }
    cfg = valider_config_injectee(config)
    # On recalcule raccords_total depuis couches × raccords_par_couche (la
    # config injectée peut avoir fourni un total incohérent).
    if "raccords_total" in config and config["source"] != "config_injectee":
        if config["raccords_total"] != cfg["raccords_total"]:
            raise RefusCompteur(
                "CONFIG_INCOHERENTE",
                f"raccords_total={config['raccords_total']} ≠ couches×raccords_par_couche="
                f"{cfg['raccords_total']}")
    if dtype != DTYPE_RESIDU_MOTEUR and config.get("source") == "gguf":
        pass  # dtype explicite accepté à la demande (scénario de sensibilité)
    octets = DTYPE_OCTETS[dtype]
    C = cfg["hc_mult"] * cfg["hidden"]
    bornes = {
        mode: _borne_par_raccord(cfg, mode, octets, jetons)
        for mode in ("borne_basse", "etat_plus_coefficients", "borne_haute")
    }
    hors_raccords = {
        "amorcage_embarquement_valeurs_par_jeton": C,
        "tete_repliement_valeurs_par_jeton": C,
        "total_valeurs_par_jeton": 2 * C,
        "total_octets_par_jeton": 2 * C * octets,
        "total_octets_par_passe": 2 * C * octets * jetons,
        "note": "hors formule : copie de l'embarquement en hc copies (C écrit) + repliement de tête (C lu)",
    }
    return {
        "schema": "drave.a6.2-hc-flux",
        "version": 1,
        "formule": "flux = jetons × couches × raccords_par_couche × hc_mult × hidden (× facteur d'accès)",
        "parametres": {
            "jetons": jetons,
            "dtype_residu": dtype,
            "octets_par_valeur": octets,
            "hidden": cfg["hidden"],
            "couches": cfg["couches"],
            "hc_mult": cfg["hc_mult"],
            "raccords_par_couche": cfg["raccords_par_couche"],
            "raccords_total": cfg["raccords_total"],
            "unite_etat_valeurs": C,
            "mixes_par_raccord": cfg["mixes_par_raccord"],
            "porte_pre_valeurs_par_raccord": cfg["hc_mult"],
            "statut": cfg["statut"],
            "architecture": cfg["architecture"],
            "source_config": cfg["source"],
        },
        "bornes": bornes,
        "hors_raccords": hors_raccords,
        "exclusions": [
            "sorties d'experts et de FFN",
            "poids et tenseurs (hc_fn, hc_base, hc_scale, experts, attention…)",
            "cache KV, compresseur, indexeur, engram, normes",
        ],
        "contre_verification": {
            "etat_hc_lu_ecrit_par_raccord": True,
            "trace_moteur_des_copies_hc": False,
            "dtype_residu": "f32 (Lu dans model.rs ; non tracé par un compteur moteur)",
        },
    }


# --------------------------------------------------------------------------
# Validation sur le témoin synthétique
# --------------------------------------------------------------------------

def charger_temoin(chemin_temoin: str | None = None):
    chemin = Path(chemin_temoin) if chemin_temoin else Path(__file__).with_name("mhc_v41_synthetique.py")
    if not chemin.exists():
        raise RefusCompteur("TEMOIN_ABSENT", f"témoin synthétique introuvable : {chemin}")
    spec = importlib.util.spec_from_file_location("mhc_v41_synthetique_temoin", chemin)
    if spec is None or spec.loader is None:
        raise RefusCompteur("TEMOIN_ABSENT", f"impossible de charger {chemin}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def valider_temoin_synthetique(chemin_temoin: str | None = None) -> dict:
    """Valide la formule sur les formes/tailles réelles du témoin V4.1.

    Le témoin déclare `HC=4`, `H=2` et construit deux raccords (attention puis
    FFN) pour 1 couche et 1 jeton. On relit ses tableaux et ses sorties pour
    confronter chaque terme de la formule aux tailles effectives.
    """
    import numpy as np

    mod = charger_temoin(chemin_temoin)
    HC, H = int(mod.HC), int(mod.H)
    MIX = 2 * HC + HC * HC
    rng = np.random.default_rng(20261002)

    def poids(n):
        return rng.integers(-2, 3, size=n).astype(np.float64)

    mel_a = poids((MIX, HC * H))
    mel_f = poids((MIX, HC * H))
    base_a, base_f = poids(MIX), poids(MIX)
    scale_a, scale_f = np.array([0.5, 1.5, 2.0]), np.array([1.0, 0.5, 2.0])
    v = poids(H)
    w_a, w_f = poids((H, H)), poids((H, H))
    x0 = np.tile(v, (HC, 1))
    pre_a, post_a, comb_a, entree_a = mod.hc_pre_retardee(x0, mel_a, base_a, scale_a, None)
    y_a = w_a @ entree_a
    x1 = mod.hc_post(y_a, x0, post_a, comb_a)
    pre_f, post_f, comb_f, entree_f = mod.hc_pre_retardee(x1, mel_f, base_f, scale_f, pre_a)
    y_f = w_f @ entree_f
    x2 = mod.hc_post(y_f, x1, post_f, comb_f)
    replie = (pre_f.reshape(HC, 1) * x2).sum(axis=0)

    C = HC * H
    raccords = 2  # attention + FFN dans le témoin
    config = valider_config_injectee({
        "architecture": "temoin_v41", "hidden": H, "couches": 1,
        "hc_mult": HC, "raccords_par_couche": raccords,
        "mixes_par_raccord": MIX,
    })
    flux = calculer_flux({
        "source": "config_injectee", "architecture": "temoin_v41",
        "hidden": H, "couches": 1, "hc_mult": HC,
        "raccords_par_couche": raccords, "hc_present": True,
        "mixes_par_raccord": MIX,
    }, jetons=1)

    controles = {
        "etat_x0_valeurs": int(x0.size),
        "etat_x1_valeurs": int(x1.size),
        "etat_x2_valeurs": int(x2.size),
        "unite_etat_attendue": C,
        "pre_valeurs": int(pre_a.size),
        "post_valeurs": int(post_a.size),
        "comb_valeurs": int(comb_a.size),
        "mixes_attendus": MIX,
        "entree_valeurs": int(entree_a.size),
        "replie_valeurs": int(replie.size),
        "formule_basse_par_jeton": flux["bornes"]["borne_basse"]["valeurs_par_jeton"],
        "formule_haute_par_jeton": flux["bornes"]["borne_haute"]["valeurs_par_jeton"],
    }
    attendus = {
        "etat_x0_valeurs": C, "etat_x1_valeurs": C, "etat_x2_valeurs": C,
        "unite_etat_attendue": C,
        "pre_valeurs": HC, "post_valeurs": HC, "comb_valeurs": HC * HC,
        "mixes_attendus": MIX, "entree_valeurs": H, "replie_valeurs": H,
        "formule_basse_par_jeton": raccords * C,
        "formule_haute_par_jeton": raccords * (4 * C + MIX + HC),
    }
    ecarts = {k: (controles[k], attendus[k]) for k in attendus if controles[k] != attendus[k]}
    # Contrôle supplémentaire : la chaîne retardée diffère bien de la directe
    # (le témoin lui-même le revendique ; on le recalcule pour ne pas le croire).
    pre_a2, post_a2, comb_a2, _ = mod.hc_pre_retardee(x0, mel_a, base_a, scale_a, None)
    entree_a2 = (pre_a2.reshape(HC, 1) * x0).sum(axis=0)
    x1b = mod.hc_post(w_a @ entree_a2, x0, post_a2, comb_a2)
    pre_f2, post_f2, comb_f2, _ = mod.hc_pre_retardee(x1b, mel_f, base_f, scale_f, None)
    entree_f2 = (pre_f2.reshape(HC, 1) * x1b).sum(axis=0)
    x2b = mod.hc_post(w_f @ entree_f2, x1b, post_f2, comb_f2)
    tete_b = mod.rms_norm_sans_poids((pre_f2.reshape(HC, 1) * x2b).sum(axis=0)) * np.array([1.0, 2.0])
    tete = mod.rms_norm_sans_poids(replie) * np.array([1.0, 2.0])
    ecart_relatif = float(np.max(np.abs(tete - tete_b)) / max(float(np.max(np.abs(tete_b))), 1e-30))

    return {
        "statut": "OK" if (not ecarts and ecart_relatif > 1e-3) else "ECHEC",
        "temoin": str(Path(__file__).with_name("mhc_v41_synthetique.py")),
        "hc": HC, "hidden": H, "raccords": raccords, "jetons": 1,
        "controles": controles,
        "ecarts": ecarts,
        "ecart_tete_retardee_vs_directe": ecart_relatif,
        "verdict": ("la formule se lit dans les formes du témoin ; la chaîne retardée "
                    "diffère de la directe"),
        "config": config,
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _imprimer_json(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def _config_texte(cfg: dict) -> str:
    lignes = [
        f"modèle        : {cfg.get('chemin')}",
        f"présence      : {'oui' if cfg.get('present') else 'non'} · taille {cfg.get('taille_octets')} o ({cfg.get('taille_go'):.1f} Go)" if cfg.get("taille_octets") else "présence      : non",
        f"architecture  : {cfg.get('architecture')}",
        f"couches       : {cfg.get('couches')} · cachés {cfg.get('hidden')}",
        f"hyper-conn.   : {cfg.get('hc_mult')} copies · {cfg.get('mixes_par_raccord')} mélanges/raccord · Sinkhorn {cfg.get('hc_sinkhorn_iters')} · eps {cfg.get('hc_eps')}",
        f"raccords      : {cfg.get('raccords_par_couche')} par couche ({', '.join(cfg.get('raccords_noms') or [])}) · {cfg.get('raccords_total')} au total",
        f"tenseurs hc_* : {cfg.get('tenseurs_hc')} sur {cfg.get('couches_avec_hc')} couches",
        f"statut HC     : {cfg.get('statut')} · dtype résidu {cfg.get('dtype_residu')} ({cfg.get('dtype_residu_source')})",
    ]
    return "\n".join(lignes)


def cmd_probe(args) -> int:
    chemin = args.modele or CHEMIN_MODELE_LOCAL
    cfg = analyser_gguf(chemin)
    cfg["preuve_presence_locale"] = {
        "os.path.exists": os.path.exists(chemin),
        "os.path.isfile": os.path.isfile(chemin),
        "os.access_lecture": os.access(chemin, os.R_OK),
        "taille_octets": os.path.getsize(chemin) if os.path.exists(chemin) else None,
    }
    _imprimer_json(cfg)
    return 0


def cmd_config(args) -> int:
    chemin = args.modele or CHEMIN_MODELE_LOCAL
    cfg = analyser_gguf(chemin)
    if args.json:
        _imprimer_json(cfg)
    else:
        print(_config_texte(cfg))
    return 0


def cmd_flux(args) -> int:
    if args.config_injectee:
        chemin_cfg = args.config_injectee
        if not os.path.exists(chemin_cfg):
            raise RefusCompteur("CONFIG_ABSENTE", f"config injectée introuvable : {chemin_cfg}")
        with open(chemin_cfg, encoding="utf-8") as f:
            config = json.load(f)
        if not isinstance(config, dict):
            raise RefusCompteur("CONFIG_INCOMPLETE", "config injectée : objet JSON attendu")
        config["source"] = "config_injectee"
        cfg = config
    else:
        chemin = args.modele or CHEMIN_MODELE_LOCAL
        cfg = analyser_gguf(chemin)
    flux = calculer_flux(cfg, jetons=args.jetons, dtype=args.dtype)
    if args.config_injectee:
        flux["parametres"]["source_config"] = "config_injectee"
    if args.texte:
        p = flux["parametres"]
        print(f"# {p['architecture']} · hidden {p['hidden']} · {p['couches']} couches · "
              f"hc_mult {p['hc_mult']} · {p['raccords_total']} raccords · {p['jetons']} jetons · "
              f"dtype {p['dtype_residu']} ({p['octets_par_valeur']} o) · statut {p['statut']}")
        for nom, b in flux["bornes"].items():
            print(f"{nom:24s} : {b['valeurs_par_raccord']:>10d} val/raccord · "
                  f"{b['valeurs_par_jeton']:>10d} val/jeton · {b['octets_par_jeton']:>10d} o/jeton · "
                  f"{b['valeurs_par_passe']:>12d} val/{p['jetons']} · {b['octets_par_passe']:>12d} o/{p['jetons']} "
                  f"({b['mio_par_passe']:.2f} Mio)")
        print(f"# exclusions : {', '.join(flux['exclusions'])}")
    else:
        _imprimer_json(flux)
    return 0


def cmd_temoin(args) -> int:
    res = valider_temoin_synthetique(args.temoin)
    _imprimer_json(res)
    return 0 if res["statut"] == "OK" else 1


def construire_parseur() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Compteur de flux HC dérivé (V4.1 / GGUF)")
    sub = p.add_subparsers(dest="commande", required=True)
    for nom, aide in (("probe", "sonde le GGUF : présence, taille, config, raccords"),
                      ("config", "config HC lue dans le GGUF (texte ou --json)")):
        sp = sub.add_parser(nom, help=aide)
        sp.add_argument("modele", nargs="?", default=None,
                        help=f"chemin du GGUF (défaut : {CHEMIN_MODELE_LOCAL})")
        if nom == "config":
            sp.add_argument("--json", action="store_true")
        sp.set_defaults(func=cmd_probe if nom == "probe" else cmd_config)
    sf = sub.add_parser("flux", help="calcule le flux HC (bornes basse/intermédiaire/haute)")
    sf.add_argument("modele", nargs="?", default=None, help="chemin du GGUF")
    sf.add_argument("--config-injectee", default=None,
                    help="JSON de config factice (sans lire le GGUF)")
    sf.add_argument("--jetons", type=int, default=JETONS_DEFAUT)
    sf.add_argument("--dtype", default=DTYPE_RESIDU_MOTEUR, choices=sorted(DTYPE_OCTETS))
    sf.add_argument("--texte", action="store_true", help="sortie lisible au lieu du JSON")
    sf.set_defaults(func=cmd_flux)
    st = sub.add_parser("temoin", help="valide la formule sur mhc_v41_synthetique.py")
    st.add_argument("--temoin", default=None, help="chemin du témoin synthétique")
    st.set_defaults(func=cmd_temoin)
    return p


def main(argv: list[str] | None = None) -> int:
    parseur = construire_parseur()
    args = parseur.parse_args(argv)
    try:
        return int(args.func(args))
    except RefusCompteur as e:
        print(f"{e.code}: {e.message}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
