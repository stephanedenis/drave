#!/usr/bin/env python3
"""n1_decodage_roles.py — décodage N1 neural contraint par un vocabulaire de rôles.

Teste, sans réentraînement, si restreindre le décodage aux **rôles connus** de N1
(vocabulaire neutre issu du corpus N1 et de `ROLES_CONNUES` de
`tools/modele_natif_3niveaux.py`) améliore l'exact / F1 sur les 61 phrases réelles.

Modes comparés :
  - `standard`     : greedy standard du modèle (référence, sans masque) ;
  - `roles`        : greedy masqué par l'automate RSN1 + vocabulaire de rôles connu ;
  - `roles_octets` : idem + `forme` et `cible` limitées aux octets présents dans
                     l'entrée (texte et minuscules).

La grammaire exige `RSN1|role=forme>cible;...\\n` ; le rôle doit être un rôle connu
(préfixes valides seulement, `=` accepté seulement sur un rôle complet). Les champs
restent non vides et sans séparateurs.

CLI (GPU 1 uniquement) :
  CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_roles.py \\
      --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt \\
      --data work/n1-neural/test_reel_64.jsonl --limite 61 \\
      --json reports/n1-decodage-roles.json --sorties-dir work/n1-roles

JSON strict : `allow_nan=False` et rejet de `NaN`/`Infinity` à la lecture.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.n1_neural_decode import (  # noqa: E402
    CTRL,
    PREFIXE,
    _charger,
    _prompt,
    generer_standard,
)

# Vocabulaire neutre des rôles N1 : union des rôles du corpus d'entraînement brut
# du checkpoint q28_nat_grand_continue_mix_16000 (24, work/n1-neural/corpus_naturel_grand/
# train_mix.jsonl), de sa version normalisée NFD (22, work/n1-naturel-10x/train_norm_mix.jsonl)
# et de ROLES_CONNUES de tools/modele_natif_3niveaux.py (inclus). 25 rôles.
ROLES_N1_CONNUS = (
    "agent", "attribut", "but", "cause", "complement", "complément", "concession",
    "consequence", "contenu", "destinataire", "groupe nominal", "groupe_nominal",
    "hypothese", "instrument", "lieu", "maniere", "moyen", "patient", "possession",
    "predicat", "qualite", "qualité", "source", "temps", "theme",
)


def sha256_fichier(chemin: str | pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def _rejette_constante(constante: str):
    raise ValueError(f"constante JSON non stricte : {constante}")


def charger_json_strict(texte: str):
    """Lecture JSON stricte : refuse NaN, Infinity et -Infinity."""
    return json.loads(texte, parse_constant=_rejette_constante)


def dumps_strict(obj) -> str:
    """Écriture JSON stricte (aucun NaN/Infinity)."""
    return json.dumps(obj, ensure_ascii=False, indent=1, allow_nan=False)


def octets_entree(texte: str) -> frozenset[int]:
    """Octets présents dans l'entrée (texte et minuscules)."""
    return frozenset(texte.encode("utf-8")) | frozenset(texte.lower().encode("utf-8"))


class AutomateRoles:
    """Automate RSN1 avec rôle restreint à un vocabulaire connu.

    États : `("prefixe", i)`, `("role", octets_prefixe)`, `("forme", n)`,
    `("cible", n)`, `("fin", None)`.
    """

    def __init__(self, roles=ROLES_N1_CONNUS, octets_forme=None, octets_cible=None):
        roles = tuple(roles)
        if not roles:
            raise ValueError("vocabulaire de rôles vide")
        self.roles = roles
        self.roles_octets = tuple(r.encode("utf-8") for r in roles)
        self.complets = frozenset(self.roles_octets)
        prefixes = set()
        for rb in self.roles_octets:
            for i in range(1, len(rb) + 1):
                prefixes.add(rb[:i])
        self.prefixes = frozenset(prefixes)
        self.octets_forme = None if octets_forme is None else frozenset(octets_forme)
        self.octets_cible = None if octets_cible is None else frozenset(octets_cible)

    def depart(self) -> tuple:
        return ("prefixe", 0)

    def transition(self, etat: tuple, octet: int):
        if etat is None:
            return None
        phase, n = etat
        if phase == "prefixe":
            if n >= len(PREFIXE):
                return None
            if octet != PREFIXE[n]:
                return None
            if n + 1 == len(PREFIXE):
                return ("role", b"")
            return ("prefixe", n + 1)
        if phase == "fin":
            return None
        if phase == "role":
            if octet == ord("="):
                return ("forme", 0) if n in self.complets else None
            if octet in CTRL:
                return None
            suite = n + bytes([octet])
            if suite in self.prefixes:
                return ("role", suite)
            return None
        if phase == "forme":
            if octet == ord(">"):
                return ("cible", 0) if n > 0 else None
            if octet in CTRL or octet in (ord("="), ord(";"), ord("|")):
                return None
            if self.octets_forme is not None and octet not in self.octets_forme:
                return None
            return ("forme", n + 1)
        if phase == "cible":
            if octet == ord("\n"):
                return ("fin", None) if n > 0 else None
            if octet == ord(";"):
                return ("role", b"") if n > 0 else None
            if octet in CTRL or octet in (ord("="), ord(">"), ord("|")):
                return None
            if self.octets_cible is not None and octet not in self.octets_cible:
                return None
            return ("cible", n + 1)
        return None

    def alimenter(self, etat: tuple, octets: bytes):
        for b in octets:
            etat = self.transition(etat, b)
            if etat is None:
                return None
        return etat

    def masque(self, etat: tuple) -> list[int]:
        return [b for b in range(256) if self.transition(etat, b) is not None]

    def valide(self, octets: bytes) -> bool:
        return self.alimenter(self.depart(), octets) == ("fin", None)


def greedy_masque(m, prompt: bytes, automate: AutomateRoles, max_octets: int = 320) -> bytes:
    """Greedy restreint à chaque pas aux octets autorisés par l'automate."""
    import torch
    dev = next(m.parameters()).device
    ids = list(prompt)
    debut = len(ids)
    etat = automate.depart()
    with torch.no_grad():
        for _ in range(max_octets):
            if etat == ("fin", None):
                break
            x = torch.tensor([ids[-m.cfg.max_pos:]], dtype=torch.long, device=dev)
            logits = m(x)["logits"][0, -1].clone()
            autorises = automate.masque(etat)
            if not autorises:
                break
            masque_t = torch.full((256,), float("-inf"), device=dev)
            masque_t[torch.tensor(autorises, device=dev)] = 0.0
            suivant = int((logits + masque_t).argmax())
            ids.append(suivant)
            etat = automate.transition(etat, suivant)
            if etat is None:
                break
    return bytes(ids[debut:])


def _evaluer_sortie(r: dict, octets: bytes):
    from tools.modele_natif_3niveaux import RefusSurface
    from tools.n1_neural_rsn import lire_compact
    sortie = octets.decode("utf-8", "replace").strip()
    try:
        preds = lire_compact(sortie)
        okp = True
    except RefusSurface:
        preds = []
        okp = False
    sa = {(x["role"], x["forme"], x["cible"]) for x in r["corps"]}
    sp = {(x["role"], x["forme"], x["cible"]) for x in preds}
    oke = okp and sp == sa
    return sortie, okp, oke, sp, sa


def evaluer_mode(m, rows: list[dict], mode: str, max_octets: int = 320,
                 roles=ROLES_N1_CONNUS) -> tuple[dict, list[dict]]:
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    echecs = []
    predictions = []
    for r in rows:
        prompt = _prompt(r)
        if mode == "standard":
            octets = generer_standard(m, prompt, max_octets=max_octets)
        elif mode == "roles":
            octets = greedy_masque(m, prompt, AutomateRoles(roles), max_octets=max_octets)
        elif mode == "roles_octets":
            okt = octets_entree(r["texte"])
            octets = greedy_masque(
                m, prompt, AutomateRoles(roles, octets_forme=okt, octets_cible=okt),
                max_octets=max_octets,
            )
        else:
            raise ValueError(mode)
        sortie, okp, oke, sp, sa = _evaluer_sortie(r, octets)
        parse += okp
        exact += oke
        tp += len(sp & sa)
        fp += len(sp - sa)
        fn += len(sa - sp)
        predictions.append({
            "id": r.get("id"), "mode": mode, "sortie": sortie,
            "parse": okp, "exact": oke,
        })
        if len(echecs) < 8 and not oke:
            echecs.append({
                "id": r.get("id"), "texte": r["texte"][:100],
                "attendu": r["compact"][:180], "obtenu": sortie[:180], "parse": okp,
            })
    n = len(rows)
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    res = {
        "mode": mode, "n": n, "exact": exact,
        "exact_taux": round(exact / max(1, n), 4), "parse": parse,
        "parse_taux": round(parse / max(1, n), 4), "f1_faits": round(f1, 4),
        "tp": tp, "fp": fp, "fn": fn,
        "duree_s": round(time.time() - t0, 1), "echecs": echecs,
    }
    return res, predictions


def controles_negatifs(roles=ROLES_N1_CONNUS) -> dict:
    """Contrôles négatifs : rôles hors vocabulaire, chaînes malformées, JSON strict."""
    auto = AutomateRoles(roles)
    inconnus = [
        b"RSN1|sujet=le chat>dort\n",
        b"RSN1|objet=le chat>dort\n",
        b"RSN1|role_inconnu=le chat>dort\n",
        b"RSN1|agentx=le chat>dort\n",
    ]
    malformees = [
        b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
        b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
        b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n",
        b"RSN1|agent=chat>dort;=x>y\n",
    ]
    valides = [
        b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
        "RSN1|qualité=qui dort>réveille\n".encode("utf-8"),
        b"RSN1|groupe nominal=le chat>dort\n",
    ]
    refus_inconnus = all(not auto.valide(s) for s in inconnus)
    refus_malformees = all(not auto.valide(s) for s in malformees)
    accept_valides = all(auto.valide(s) for s in valides)
    # Le masque force le préfixe et n'autorise un rôle que par préfixes connus.
    masque_depart = auto.masque(auto.depart())
    etat_role = auto.alimenter(auto.depart(), b"RSN1|")
    masque_role_vide = auto.masque(etat_role)
    etat_objet = auto.transition(etat_role, ord("o"))
    etat_age = auto.alimenter(etat_role, b"age")
    eq_sur_age = auto.transition(etat_age, ord("="))
    role_force_prefixe = (masque_depart == [ord("R")])
    hors_role_refuse_pas = etat_objet is None and eq_sur_age is None
    # JSON strict : NaN/Infinity refusés, sortie finie acceptée.
    json_nan_refuse = False
    try:
        charger_json_strict('{"x": NaN}')
    except ValueError:
        json_nan_refuse = True
    json_inf_refuse = False
    try:
        charger_json_strict('{"x": Infinity}')
    except ValueError:
        json_inf_refuse = True
    json_ok = charger_json_strict('{"a": 1, "b": 0.5}') == {"a": 1, "b": 0.5}
    return {
        "roles_inconnus_refuses": refus_inconnus,
        "malformees_refusees": refus_malformees,
        "valides_acceptees": accept_valides,
        "prefixe_force": role_force_prefixe,
        "role_hors_vocab_refuse_au_masque": hors_role_refuse_pas,
        "json_nan_refuse": json_nan_refuse,
        "json_infinity_refuse": json_inf_refuse,
        "json_strict_ok": json_ok,
        "exemples_inconnus": [s.decode("utf-8", "replace").strip() for s in inconnus],
        "masque_role_vide_taille": len(masque_role_vide),
        "tout_ok": bool(refus_inconnus and refus_malformees and accept_valides
                        and role_force_prefixe and hors_role_refuse_pas
                        and json_nan_refuse and json_inf_refuse and json_ok),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--modele",
                    default="work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt")
    ap.add_argument("--data", default="work/n1-neural/test_reel_64.jsonl")
    ap.add_argument("--modes", default="standard,roles,roles_octets")
    ap.add_argument("--limite", type=int, default=61)
    ap.add_argument("--max-octets", type=int, default=320)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--json", default="")
    ap.add_argument("--sorties-dir", default="")
    a = ap.parse_args()

    controles = controles_negatifs()
    if not controles["tout_ok"]:
        raise SystemExit(f"controle negatif en echec: {controles}")

    rows = [json.loads(l) for l in pathlib.Path(a.data).read_text(encoding="utf-8").splitlines()
            if l.strip()]
    if a.limite:
        rows = rows[:a.limite]
    sha = sha256_fichier(a.modele)
    m, cfg = _charger(a.modele, a.device)
    modes = [x.strip() for x in a.modes.split(",") if x.strip()]
    resultats = {}
    sorties_dir = pathlib.Path(a.sorties_dir) if a.sorties_dir else None
    if sorties_dir:
        sorties_dir.mkdir(parents=True, exist_ok=True)
    for mode in modes:
        res, predictions = evaluer_mode(m, rows, mode, max_octets=a.max_octets)
        resultats[mode] = res
        if sorties_dir:
            chemin = sorties_dir / f"predictions_{mode}.jsonl"
            with open(chemin, "w", encoding="utf-8") as f:
                for p in predictions:
                    f.write(dumps_strict(p).replace("\n", " ") + "\n")
        print(json.dumps({k: res[k] for k in ("mode", "n", "exact", "exact_taux",
                                              "parse", "parse_taux", "f1_faits", "duree_s")},
                         ensure_ascii=False), flush=True)

    rapport = {
        "schema": "drave.n1-decodage-roles",
        "version": 1,
        "ligne": "N — N1 neural, décodage contraint par rôles connus",
        "modele": a.modele,
        "modele_sha256": sha,
        "data": a.data,
        "roles_vocabulaire": list(ROLES_N1_CONNUS),
        "roles_n": len(ROLES_N1_CONNUS),
        "max_octets": a.max_octets,
        "controles_negatifs": controles,
        "resultats": resultats,
    }
    texte = dumps_strict(rapport)
    # Vérifie que la sortie JSON elle-même est stricte (pas de NaN/Infinity).
    charger_json_strict(texte)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte + "\n", encoding="utf-8")
    print(json.dumps({"modele_sha256": sha, "controles_tout_ok": controles["tout_ok"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
