#!/usr/bin/env python3
"""n1_decodage_souschaines.py — décodage N1 neural contraint par les sous-chaînes de l'entrée.

Suite nommée de `reports/rapport-n1-decodage-roles.md` (négatif : 8/61 exact, F1 0,3730,
« forme/cible en octets de l'entrée » n'améliore rien) : restreindre `forme` et `cible` à être
des **sous-chaînes exactes** de la phrase d'entrée, en plus de la grammaire RSN1, sans
réentraînement. Le rôle reste **libre** (variante `souschaines_roles` : vocabulaire connu).

Convention de normalisation nommée (`CONVENTION_NORMALISATION`) :
  - `unicodedata.normalize("NFC", texte).lower()` : minuscules Unicode, NFC ;
  - aucune suppression de ponctuation, aucun écrasement d'espaces ;
  - sous-chaînes exactes, non vides, aux frontières de caractères Unicode (jamais coupées
    au milieu d'un caractère UTF-8) ;
  - variante `souschaines_brut` : texte brut tel quel (sensible à la casse) ;
  - seuls les séparateurs de la grammaire RSN1 (`=`, `;`, `>`, `|`, contrôles) sont exclus.

Automate : trie des suffixes (donc de toutes les sous-chaînes) du texte normalisé, développé
au niveau octet pour le décodage (le modèle émet des octets 0..255). L'état d'un champ suit
le nœud du trie aux frontières de caractères ; au milieu d'un caractère multi-octets il suit
l'ensemble des continuations candidates. `>` (fin de `forme`) et `;`/`\n` (fin de `cible`)
ne sont autorisés qu'aux frontières de caractères et sur un champ non vide.

Modes :
  - `standard`          : greedy standard du modèle (référence, sans masque) ;
  - `souschaines`       : RSN1 + `forme`/`cible` sous-chaînes de l'entrée normalisée, rôle libre ;
  - `souschaines_roles` : idem + rôle restreint à `ROLES_N1_CONNUS` ;
  - `souschaines_brut`  : idem `souschaines` sur le texte brut (sensible à la casse).

CLI (GPU 1 uniquement) :
  CUDA_VISIBLE_DEVICES=1 ~/gpu-env/bin/python tools/n1_decodage_souschaines.py \
      --modele work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt \
      --data work/n1-neural/test_reel_64.jsonl --limite 61 \
      --json reports/n1-decodage-souschaines.json --sorties-dir work/n1-souschaines

JSON strict : `allow_nan=False` et rejet de `NaN`/`Infinity` à la lecture.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.n1_decodage_roles import (  # noqa: E402
    ROLES_N1_CONNUS,
    _evaluer_sortie,
    charger_json_strict,
    dumps_strict,
    greedy_masque,
    sha256_fichier,
)
from tools.n1_neural_decode import (  # noqa: E402
    CTRL,
    PREFIXE,
    _charger,
    _prompt,
    generer_standard,
)

CONVENTION_NORMALISATION = (
    "NFC + minuscules Unicode (str.lower()), ponctuation et espaces conservés, "
    "sous-chaînes exactes non vides aux frontières de caractères Unicode"
)
CONVENTION_BRUT = (
    "texte brut tel quel (sensible à la casse), sous-chaînes exactes non vides aux "
    "frontières de caractères Unicode"
)


def normaliser_entree(texte: str, minuscule: bool = True) -> str:
    """Convention documentée : NFC puis minuscules Unicode si demandé."""
    t = unicodedata.normalize("NFC", texte)
    return t.lower() if minuscule else t


class TrieSousChaines:
    """Trie des suffixes d'un texte normalisé ; chaque chemin racine → nœud est une sous-chaîne."""

    def __init__(self, texte: str):
        self.texte = texte
        self.enfants: list[dict[str, int]] = [{}]
        for debut in range(len(texte)):
            noeud = 0
            for ch in texte[debut:]:
                if ch in "=;>|\n\r" or ord(ch) < 32 or ord(ch) == 127:
                    break
                suite = self.enfants[noeud]
                if ch not in suite:
                    suite[ch] = len(self.enfants)
                    self.enfants.append({})
                noeud = suite[ch]
        # Pour chaque nœud : premier octet -> [(octets UTF-8 du caractère, nœud enfant)]
        self.premiers: list[dict[int, list[tuple[bytes, int]]]] = []
        for enfants in self.enfants:
            m: dict[int, list[tuple[bytes, int]]] = {}
            for ch, cible in enfants.items():
                cb = ch.encode("utf-8")
                m.setdefault(cb[0], []).append((cb, cible))
            self.premiers.append(m)
        self.n_noeuds = len(self.enfants)


class AutomateSousChaines:
    """Automate RSN1 avec `forme`/`cible` contraintes à des sous-chaînes de l'entrée.

    États : `("prefixe", i)`, `("role", octets_prefixe)`, `("forme", état_champ)`,
    `("cible", état_champ)`, `("fin", None)`, où `état_champ` est `("bord", nœud)` ou
    `("oct", ((nœud_cible, reste_octets), ...))`. Avec `roles=None`, le rôle est libre
    (grammaire RSN1 seule) ; sinon il est restreint aux préfixes de `roles`.
    """

    def __init__(self, texte: str, roles=None, minuscule: bool = True):
        self.texte_original = texte
        self.minuscule = minuscule
        self.texte_normalise = normaliser_entree(texte, minuscule=minuscule)
        self.trie = TrieSousChaines(self.texte_normalise)
        self.roles = None if roles is None else tuple(roles)
        self.complets: frozenset[bytes] = frozenset()
        self.prefixes: frozenset[bytes] = frozenset()
        if self.roles is not None:
            if not self.roles:
                raise ValueError("vocabulaire de rôles vide")
            octets_roles = tuple(r.encode("utf-8") for r in self.roles)
            self.complets = frozenset(octets_roles)
            self.prefixes = frozenset(
                rb[:i] for rb in octets_roles for i in range(1, len(rb) + 1)
            )

    def depart(self) -> tuple:
        return ("prefixe", 0)

    @staticmethod
    def _bord(noeud: int) -> tuple:
        return ("bord", noeud)

    @staticmethod
    def _oct(candidats) -> tuple:
        return ("oct", tuple(sorted(candidats)))

    def _transition_champ(self, etat_champ: tuple, octet: int, champ: str):
        if etat_champ[0] == "bord":
            noeud = etat_champ[1]
            if champ == "forme" and octet == ord(">"):
                return ("cible", self._bord(0)) if noeud != 0 else None
            if champ == "cible":
                if octet == ord(";"):
                    return ("role", b"") if noeud != 0 else None
                if octet == ord("\n"):
                    return ("fin", None) if noeud != 0 else None
            if octet in CTRL or octet in (ord("="), ord(";"), ord("|"), ord(">")):
                return None
            candidats = self.trie.premiers[noeud].get(octet)
            if not candidats:
                return None
            if len(candidats) == 1 and len(candidats[0][0]) == 1:
                return (champ, self._bord(candidats[0][1]))
            multi = tuple((cible, cb[1:]) for cb, cible in candidats if len(cb) > 1)
            if not multi:  # un seul caractère ASCII possible par premier octet
                return None
            return (champ, self._oct(multi))
        nouveaux = []
        for cible, reste in etat_champ[1]:
            if reste[0] != octet:
                continue
            if len(reste) == 1:
                return (champ, self._bord(cible))
            nouveaux.append((cible, reste[1:]))
        if not nouveaux:
            return None
        return (champ, self._oct(nouveaux))

    def transition(self, etat: tuple, octet: int):
        if etat is None:
            return None
        phase = etat[0]
        if phase == "prefixe":
            i = etat[1]
            if i >= len(PREFIXE) or octet != PREFIXE[i]:
                return None
            if i + 1 == len(PREFIXE):
                return ("role", b"")
            return ("prefixe", i + 1)
        if phase == "fin":
            return None
        if phase == "role":
            prefixe = etat[1]
            if octet == ord("="):
                if not prefixe:
                    return None
                if self.roles is not None and prefixe not in self.complets:
                    return None
                return ("forme", self._bord(0))
            if octet in CTRL or octet in (ord(";"), ord(">"), ord("|")):
                return None
            suite = prefixe + bytes([octet])
            if self.roles is not None and suite not in self.prefixes:
                return None
            return ("role", suite)
        if phase == "forme":
            return self._transition_champ(etat[1], octet, "forme")
        if phase == "cible":
            return self._transition_champ(etat[1], octet, "cible")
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


def rejetee_par_masque(automate: AutomateSousChaines, octets: bytes) -> bool:
    """Vrai si la chaîne rencontre à un pas un octet hors du masque (ou transition nulle)."""
    etat = automate.depart()
    for b in octets:
        if etat is None or b not in automate.masque(etat):
            return True
        etat = automate.transition(etat, b)
        if etat is None:
            return True
    return False


def controles_negatifs() -> dict:
    """Contrôles négatifs : sortie avec champ absent/non contigu refusée par le masque, etc."""
    auto = AutomateSousChaines("Le chat qui dort.")
    valides = [
        b"RSN1|agent=le chat>dort\n",
        b"RSN1|agent=chat>dort\n",
        b"RSN1|role libre=le chat>dort\n",
        b"RSN1|agent=le chat>le chat\n",
    ]
    accept_valides = all(auto.valide(s) for s in valides)
    hors_entree = [
        b"RSN1|agent=le chien>dort\n",       # forme absente
        b"RSN1|agent=le chat>mange\n",       # cible absente
        b"RSN1|agent=le chat dort>dort\n",   # forme non contiguë
        b"RSN1|agent=le chat>le dort\n",     # cible non contiguë
        b"RSN1|agent=Le chat>dort\n",        # casse hors convention normalisée
        b"RSN1|agent=chatdort>dort\n",       # concaténation absente
    ]
    refuse_hors_entree = all(not auto.valide(s) for s in hors_entree)
    refuse_masque_hors_entree = all(rejetee_par_masque(auto, s) for s in hors_entree)
    malformees = [
        b"RSN1|", b"RSN1|agent=>dort\n", b"RSN1|agent=le chat>\n",
        b"RSN1|agent=le chat>dort", b"RSN1|agent=le chat>dort\nX",
        b"RSN1|=le chat>dort\n", b"RSN1|agent=le chat>dort;;\n",
        b"RSN1|agent=le chat>dort\r\n",
    ]
    refuse_malformees = all(not auto.valide(s) for s in malformees)

    # Masque : préfixe forcé, séparateur interdit sur champ vide, caractère absent exclu.
    prefixe_force = auto.masque(auto.depart()) == [ord("R")]
    etat_fv = auto.alimenter(auto.depart(), b"RSN1|agent=")
    mf = auto.masque(etat_fv)
    masque_forme_vide_ok = (ord(">") not in mf and ord("z") not in mf and ord("l") in mf)
    etat_fc = auto.alimenter(auto.depart(), b"RSN1|agent=chat")
    masque_forme_ok = (ord(">") in auto.masque(etat_fc)
                       and auto.transition(etat_fc, ord("x")) is None)
    etat_fce = auto.alimenter(auto.depart(), b"RSN1|agent=chat ")
    masque_non_contigu_ok = (auto.transition(etat_fce, ord("d")) is None
                             and ord("d") not in auto.masque(etat_fce))
    etat_cv = auto.alimenter(auto.depart(), b"RSN1|agent=le chat>")
    mc = auto.masque(etat_cv)
    masque_cible_vide_ok = (ord("\n") not in mc and ord(";") not in mc
                            and ord("m") not in mc and ord("d") in mc)
    etat_cd = auto.alimenter(auto.depart(), b"RSN1|agent=le chat>dort")
    masque_cible_ok = (ord("\n") in auto.masque(etat_cd)
                       and ord(";") in auto.masque(etat_cd)
                       and auto.transition(etat_cd, ord("x")) is None)

    # Variante brut : la casse du texte source est acceptée telle quelle.
    auto_brut = AutomateSousChaines("Le chat qui dort.", minuscule=False)
    brut_accepte_casse = auto_brut.valide(b"RSN1|agent=Le chat>dort\n")

    # Multi-octets : frontières de caractères et continuations candidates.
    auto_acc = AutomateSousChaines("Le café dort.")
    acc_valide = auto_acc.valide("RSN1|agent=café>dort\n".encode("utf-8"))
    e_caf = auto_acc.alimenter(auto_acc.depart(), b"RSN1|agent=caf")
    m_caf = auto_acc.masque(e_caf)
    oct_debut_ok = (0xC3 in m_caf and ord(">") in m_caf)
    e_oct = auto_acc.transition(e_caf, 0xC3)
    masque_oct_ok = (e_oct is not None and auto_acc.masque(e_oct) == [0xA9]
                     and auto_acc.transition(e_oct, ord(">")) is None)
    rejet_milieu_caractere = rejetee_par_masque(
        auto_acc, b"RSN1|agent=caf\xc3>dort\n"
    ) and rejetee_par_masque(auto_acc, b"RSN1|agent=caf\xc3\xa0>dort\n")
    auto_ee = AutomateSousChaines("éè")
    e_c3 = auto_ee.alimenter(auto_ee.depart(), b"RSN1|agent=\xc3")
    candidats_ok = (e_c3 is not None
                    and set(auto_ee.masque(e_c3)) == {0xA8, 0xA9}
                    and auto_ee.valide("RSN1|agent=éè>è\n".encode("utf-8")))

    # Rôle libre vs vocabulaire connu.
    auto_roles = AutomateSousChaines("Le chat qui dort.", roles=ROLES_N1_CONNUS)
    roles_ok = (
        auto_roles.valide(b"RSN1|agent=le chat>dort\n")
        and auto.valide(b"RSN1|sujet=le chat>dort\n")
        and not auto_roles.valide(b"RSN1|sujet=le chat>dort\n")
        and not auto_roles.valide(b"RSN1|agentx=le chat>dort\n")
    )
    e_role = auto_roles.alimenter(auto_roles.depart(), b"RSN1|")
    e_age = auto_roles.alimenter(e_role, b"age")
    roles_prefixes_ok = (ord("=") not in auto_roles.masque(e_role)
                         and ord("=") not in auto_roles.masque(e_age)
                         and auto_roles.transition(auto_roles.alimenter(e_age, b"nt"),
                                                   ord("=")) is not None)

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
    json_strict_ok = charger_json_strict('{"a": 1, "b": 0.5}') == {"a": 1, "b": 0.5}

    booleens = {
        "valides_acceptees": bool(accept_valides),
        "hors_entree_refusees": bool(refuse_hors_entree),
        "hors_entree_refusees_par_masque": bool(refuse_masque_hors_entree),
        "forme_absente_refusee_masque": bool(rejetee_par_masque(
            auto, b"RSN1|agent=le chien>dort\n")),
        "cible_absente_refusee_masque": bool(rejetee_par_masque(
            auto, b"RSN1|agent=le chat>mange\n")),
        "forme_non_contigue_refusee_masque": bool(rejetee_par_masque(
            auto, b"RSN1|agent=le chat dort>dort\n")),
        "cible_non_contigue_refusee_masque": bool(rejetee_par_masque(
            auto, b"RSN1|agent=le chat>le dort\n")),
        "malformees_refusees": bool(refuse_malformees),
        "prefixe_force": bool(prefixe_force),
        "masque_forme_vide_ok": bool(masque_forme_vide_ok),
        "masque_forme_ok": bool(masque_forme_ok),
        "masque_non_contigu_ok": bool(masque_non_contigu_ok),
        "masque_cible_vide_ok": bool(masque_cible_vide_ok),
        "masque_cible_ok": bool(masque_cible_ok),
        "brut_accepte_casse": bool(brut_accepte_casse),
        "acc_valide": bool(acc_valide),
        "oct_debut_ok": bool(oct_debut_ok),
        "masque_oct_ok": bool(masque_oct_ok),
        "rejet_milieu_caractere": bool(rejet_milieu_caractere),
        "candidats_multi_octets_ok": bool(candidats_ok),
        "roles_libre_et_connus_ok": bool(roles_ok),
        "roles_prefixes_ok": bool(roles_prefixes_ok),
        "json_nan_refuse": json_nan_refuse,
        "json_infinity_refuse": json_inf_refuse,
        "json_strict_ok": json_strict_ok,
    }
    return {
        **booleens,
        "exemples_hors_entree": [s.decode("utf-8", "replace").strip()
                                 for s in hors_entree],
        "tout_ok": bool(all(booleens.values())),
    }


def construire_automate(texte: str, mode: str) -> AutomateSousChaines:
    if mode == "souschaines":
        return AutomateSousChaines(texte, roles=None, minuscule=True)
    if mode == "souschaines_roles":
        return AutomateSousChaines(texte, roles=ROLES_N1_CONNUS, minuscule=True)
    if mode == "souschaines_brut":
        return AutomateSousChaines(texte, roles=None, minuscule=False)
    raise ValueError(mode)


def champs_bruts(sortie: str) -> list[tuple[str, str, str]]:
    """Extrait les champs RSN1 bruts (avant normalisation du parseur)."""
    t = sortie.strip()
    if not t.startswith("RSN1|") or len(t) == len("RSN1|"):
        return []
    out = []
    for item in t[len("RSN1|"):].split(";"):
        if "=" not in item:
            continue
        role, rv = item.split("=", 1)
        if ">" not in rv:
            continue
        forme, cible = rv.split(">", 1)
        out.append((role, forme, cible))
    return out


def evaluer_mode(m, rows: list[dict], mode: str, max_octets: int = 320):
    """Évalue un mode sur les phrases ; renvoie (résultat, prédictions)."""
    t0 = time.time()
    exact = parse = tp = fp = fn = 0
    violations_masque = 0
    sorties_hors = 0
    champs_hors = 0
    echecs = []
    predictions = []
    for r in rows:
        prompt = _prompt(r)
        auto = None
        if mode == "standard":
            octets = generer_standard(m, prompt, max_octets=max_octets)
        else:
            auto = construire_automate(r["texte"], mode)
            octets = greedy_masque(m, prompt, auto, max_octets=max_octets)
            if auto.alimenter(auto.depart(), octets) is None:
                violations_masque += 1
        sortie, okp, oke, sp, sa = _evaluer_sortie(r, octets)
        ref = normaliser_entree(r["texte"],
                                minuscule=(mode != "souschaines_brut"))
        champs = champs_bruts(sortie)
        mauvais = [(f, c) for _, f, c in champs
                   if not f or not c or f not in ref or c not in ref]
        if mauvais:
            sorties_hors += 1
            champs_hors += 2 * len(mauvais)
        if auto is not None:
            respecte = auto.alimenter(auto.depart(), octets) is not None
        else:
            respecte = bool(champs) and not mauvais
        parse += okp
        exact += oke
        tp += len(sp & sa)
        fp += len(sp - sa)
        fn += len(sa - sp)
        predictions.append({
            "id": r.get("id"), "mode": mode, "sortie": sortie,
            "parse": bool(okp), "exact": bool(oke),
            "respecte_souschaines": bool(respecte),
        })
        if len(echecs) < 8 and not oke:
            echecs.append({
                "id": r.get("id"), "texte": r["texte"][:100],
                "attendu": r["compact"][:180], "obtenu": sortie[:180],
                "parse": bool(okp),
            })
    n = len(rows)
    f1 = (2 * tp / (2 * tp + fp + fn)) if (2 * tp + fp + fn) else 0.0
    res = {
        "mode": mode, "n": n, "exact": exact,
        "exact_taux": round(exact / max(1, n), 4), "parse": parse,
        "parse_taux": round(parse / max(1, n), 4), "f1_faits": round(f1, 4),
        "tp": tp, "fp": fp, "fn": fn,
        "duree_s": round(time.time() - t0, 1),
        "violations_masque": None if mode == "standard" else violations_masque,
        "sorties_champs_hors_entree": sorties_hors,
        "champs_hors_entree": champs_hors,
        "echecs": echecs,
    }
    return res, predictions


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--modele",
                    default="work/n1-neural/ckpt/q28_nat_grand_continue_mix_16000.pt")
    ap.add_argument("--data", default="work/n1-neural/test_reel_64.jsonl")
    ap.add_argument("--modes",
                    default="standard,souschaines,souschaines_roles,souschaines_brut")
    ap.add_argument("--limite", type=int, default=61)
    ap.add_argument("--max-octets", type=int, default=320)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--json", default="")
    ap.add_argument("--sorties-dir", default="")
    a = ap.parse_args()

    controles = controles_negatifs()
    if not controles["tout_ok"]:
        raise SystemExit(f"controle negatif en echec: {controles}")
    rows = [json.loads(l) for l in pathlib.Path(a.data).read_text(
        encoding="utf-8").splitlines() if l.strip()]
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
        print(json.dumps({k: res[k] for k in (
            "mode", "n", "exact", "exact_taux", "parse", "parse_taux",
            "f1_faits", "duree_s", "violations_masque",
            "sorties_champs_hors_entree")}, ensure_ascii=False), flush=True)

    rapport = {
        "schema": "drave.n1-decodage-souschaines",
        "version": 1,
        "ligne": "N — N1 neural, décodage contraint par sous-chaînes exactes de l'entrée",
        "modele": a.modele,
        "modele_sha256": sha,
        "data": a.data,
        "convention_normalisation": CONVENTION_NORMALISATION,
        "convention_brut": CONVENTION_BRUT,
        "roles_libres_par_defaut": True,
        "roles_vocabulaire": list(ROLES_N1_CONNUS),
        "roles_n": len(ROLES_N1_CONNUS),
        "max_octets": a.max_octets,
        "controles_negatifs": controles,
        "resultats": resultats,
    }
    texte = dumps_strict(rapport)
    charger_json_strict(texte)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte + "\n", encoding="utf-8")
    print(json.dumps({"modele_sha256": sha, "controles_tout_ok": controles["tout_ok"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
