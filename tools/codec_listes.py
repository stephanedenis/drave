#!/usr/bin/env python3
"""codec_listes.py — le banc des codes d'ADRESSES d'une liste (Drave).

POURQUOI CE MODULE EXISTE. Le chantier A5 a établi que le support d'une matrice
entraînée est quasi i.i.d. : le codage par écarts est « au plancher d'entropie à
0,3 % près » et l'ordre des adresses ne gagne que 0 à 2,5 %. La théorie
([`docs/theorie/deux-entropies.md`](../docs/theorie/deux-entropies.md)) en tire
que la structure alignée doit être **imposée à l'entraînement**, pas cherchée
après coup. Reste à savoir **quel code** lit une liste dont on a imposé la
structure — et c'est la question de l'*adressage Huffman*.

Ce que le module mesure, en BITS, sur une famille de listes (une liste = un
ensemble trié d'adresses non nulles parmi `N`) :

  bitmap              N bits par liste (le code de référence, dense)
  ecarts_gamma        Elias gamma sur les écarts triés (le code « CSR » du dépôt)
  huffman_abs         Huffman canonique STATIQUE sur les adresses absolues
  huffman_blocs(g)    Huffman sur les blocs NON VIDES + masque intra-bloc
  hub_bitmap          préfixe partagé (hubs) + bitmap de la queue
  hub_huffman         préfixe partagé (hubs) + Huffman de la queue
  plancher_binomial   log2 C(N, k) — le plancher d'un support uniforme de taille k
  plancher_marginal   k · H(π) — le plancher du modèle i.i.d. sur la marginale
  plancher_hubs       log2 C(N−h, k−h) — le plancher une fois le préfixe connu

LE POINT THÉORIQUE QUE LE BANC VÉRIFIE (et qui décide de tout) :

  **Le coût de Huffman sur les adresses ne dépend QUE de la marginale π.**
  Il est donc *invariant par toute permutation de l'alphabet* : réordonner les
  adresses — les hubs d'abord, les jetons triés par leur empreinte sémantique —
  ne change pas UN SEUL BIT. C'est la même symétrie de permutation que A5 avait
  mesurée à 0–2,5 % près, et le banc en donne la démonstration exacte.
  Corollaire : à basse densité, Huffman sur adresses absolues est DOMINÉ par le
  code combinatoire (k·log2 N contre ≈ N·H(k/N)) : ×1,9 à 5 %, ×2,4 à 2 %.
  Il ne peut gagner que si la marginale est assez écrasée pour que k·H(π) tombe
  sous log2 C(N, k) — et cette marge-là ne se trouve pas, elle s'impose.

D'où les trois leviers que le banc sépare :
  1. **le préfixe partagé** (hubs présents dans presque toutes les listes) : il
     sort h adresses de l'alphabet et paie le reste sur N−h ;
  2. **le codage par blocs** : il paie la présence des blocs, pas des adresses ;
  3. **le contexte** (Huffman par groupe de listes) : il adapte π au groupe.

Ce que le module ne mesure pas : le coût des VALEURS (signes, échelles). Il est
égal pour toutes les variantes à nnz égal, donc il s'annule dans les
comparaisons ; il est reporté à part par `tools/bench_listes.py`.

Usage :
  python3 tools/codec_listes.py --autotest      # les invariants, avec contrôles négatifs
  python3 tools/codec_listes.py --synthetique   # les trois régimes, chiffrés
"""
from __future__ import annotations

import argparse
import heapq
import math
from dataclasses import dataclass

import numpy as np


# --------------------------------------------------------------------------- #
# 1. Huffman canonique — construit, vérifié (Kraft), encodable, décodable
# --------------------------------------------------------------------------- #


def verifier_kraft(longueurs) -> float:
    """Σ2^−l ≤ 1, ou l'erreur. Un code qui viole Kraft n'est pas décodable.

    C'est le contrôle qui a fait RETIRER le ×2,17 du dépôt (Σ2^−l ≈ 1,99) : un
    gain qui repose sur un code indécodable n'est pas un gain. La fonction est
    publique pour que la porte puisse la tester sur un cas FAUX.
    """
    total = float(sum(2.0 ** (-int(l)) for l in longueurs if int(l) > 0))
    if total > 1.0 + 1e-9:
        raise AssertionError(f"inégalité de Kraft violée : Σ2^−l = {total:.9f} > 1")
    return total


def codes_canoniques(longueurs) -> np.ndarray:
    """Les mots de code canoniques d'un jeu de longueurs — DÉTERMINISTES.

    C'est ce qui rend un codebook transmissible : le décodeur reçoit les longueurs
    (K octets) et reconstruit les codes par la même règle, sans quoi il faudrait
    transmettre les codes eux-mêmes.
    """
    l = np.asarray(longueurs, dtype=np.int64)
    K = l.size
    codes = np.zeros(K, dtype=np.int64)
    ordre = np.lexsort((np.arange(K), l))
    code, prec = 0, 0
    for i in ordre:
        li = int(l[i])
        if li == 0:
            continue
        if prec == 0:
            code = 0
        else:
            code = (code + 1) << max(0, li - prec)
        codes[i] = code
        prec = li
    return codes


@dataclass
class CodeHuffman:
    """Un code de Huffman canonique sur un alphabet d'entiers `0..K-1`.

    `longueurs[i]` est la longueur du code du symbole i (en bits) ; `codes[i]`
    son mot de code (entier, sur `longueurs[i]` bits, poids fort en tête).
    La construction est canonique : à longueurs égales, les symboles se suivent
    par ordre croissant — deux constructions sur les mêmes fréquences donnent
    donc exactement le même code.
    """

    longueurs: np.ndarray
    codes: np.ndarray
    kraft: float
    frequences: np.ndarray

    # -- construction ----------------------------------------------------- #
    @classmethod
    def depuis_frequences(cls, frequences) -> "CodeHuffman":
        f = np.asarray(frequences, dtype=np.float64)
        if f.ndim != 1 or f.size == 0:
            raise ValueError("fréquences : vecteur 1-D non vide attendu")
        if np.any(f < 0):
            raise ValueError("fréquences négatives")
        K = f.size
        # Les symboles de fréquence nulle n'ont pas de code : longueur 0.
        symboles = np.flatnonzero(f > 0)
        if symboles.size == 0:
            raise ValueError("aucun symbole de fréquence positive")
        if symboles.size == 1:
            longueurs = np.zeros(K, dtype=np.int64)
            longueurs[symboles[0]] = 1
            codes = np.zeros(K, dtype=np.int64)
            return cls(longueurs, codes, 0.5, f)
        tas = [(float(f[i]), int(i), int(i)) for i in symboles]  # (freq, ordre, nœud)
        heapq.heapify(tas)
        enfants: dict[int, tuple[int, int]] = {}
        prochain = K
        while len(tas) > 1:
            f1, _, a = heapq.heappop(tas)
            f2, _, b = heapq.heappop(tas)
            n = prochain
            prochain += 1
            enfants[n] = (a, b)
            heapq.heappush(tas, (f1 + f2, n, n))
        # Descente pour les profondeurs.
        longueurs = np.zeros(K, dtype=np.int64)
        pile = [(tas[0][2], 0)]
        while pile:
            n, d = pile.pop()
            if n < K:
                longueurs[n] = max(1, d)
            else:
                g, dr = enfants[n]
                pile.append((g, d + 1))
                pile.append((dr, d + 1))
        # Codes canoniques : tri par (longueur, symbole).
        codes = codes_canoniques(longueurs)
        # Une somme > 1 signifie un code indécodable : on REFUSE (c'est le défaut
        # qui a fait retirer le ×2,17 du dépôt, Σ2^−l ≈ 1,99).
        kraft = verifier_kraft(longueurs)
        return cls(longueurs, codes, kraft, f)

    # -- usage ------------------------------------------------------------ #
    def bits(self, symboles) -> float:
        return float(np.sum(self.longueurs[np.asarray(symboles, dtype=np.int64)]))

    def entropy(self) -> float:
        """Entropie de la source empirique, en bits (plancher de ce code)."""
        f = self.frequences[self.frequences > 0]
        p = f / f.sum()
        return float(-np.sum(p * np.log2(p)))

    def encoder(self, symboles) -> tuple[bytes, int]:
        bits = []
        for s in np.asarray(symboles, dtype=np.int64):
            l = int(self.longueurs[s])
            c = int(self.codes[s])
            for k in range(l - 1, -1, -1):
                bits.append((c >> k) & 1)
        octets = bytearray((len(bits) + 7) // 8)
        for i, b in enumerate(bits):
            octets[i >> 3] |= b << (7 - (i & 7))
        return bytes(octets), len(bits)

    def decoder(self, octets: bytes, n_symboles: int) -> np.ndarray:
        """Décode `n_symboles` symboles (le nombre est porté par l'appelant).

        DÉCODEUR À TABLE, pas à bit par bit : on préfixe chaque mot de code à la
        longueur maximale λ (≤ 16) et on remplit une table de 2^λ entrées. Décoder
        un symbole coûte alors **un décalage, un masque et une lecture**, au lieu
        de parcourir chaque bit — c'est le goulot mesuré du chargement (1 287 ms
        pour 11,7 Mo, 8,7× le f32, avant cette version).
        """
        if n_symboles == 0:
            return np.empty(0, dtype=np.int64)
        lmax = int(self.longueurs.max())
        if lmax > 16:
            return self._decoder_bit_a_bit(octets, n_symboles)
        k = lmax
        table = np.full(1 << k, -1, dtype=np.int64)
        for sym in np.flatnonzero(self.longueurs > 0):
            l = int(self.longueurs[sym])
            prefix = int(self.codes[sym]) << (k - l)
            table[prefix:prefix + (1 << (k - l))] = (l << 20) | int(sym)
        masque_k = (1 << k) - 1
        out = np.empty(n_symboles, dtype=np.int64)
        acc, nacc, octet = 0, 0, 0
        n = len(octets)
        for i in range(n_symboles):
            while nacc < k:
                if octet >= n:
                    if nacc == 0:
                        raise ValueError(f"flux tronqué : {i} symboles sur {n_symboles}")
                    acc <<= 8
                    nacc += 8
                    continue
                acc = (acc << 8) | octets[octet]
                nacc += 8
                octet += 1
            e = int(table[acc >> (nacc - k) & masque_k])
            if e < 0:
                raise ValueError("flux Huffman invalide (préfixe inconnu)")
            l = e >> 20
            out[i] = e & 0xFFFFF
            nacc -= l
            acc &= (1 << nacc) - 1 if nacc else 0
        return out

    def _decoder_bit_a_bit(self, octets: bytes, n_symboles: int) -> np.ndarray:
        """Repli pour un code à longueur > 16 (jamais observé sur nos alphabets)."""
        table = {}
        for s in range(self.longueurs.size):
            if self.longueurs[s] > 0:
                table[(int(self.longueurs[s]), int(self.codes[s]))] = int(s)
        lmax = int(self.longueurs.max())
        out = np.empty(n_symboles, dtype=np.int64)
        cur = l = n = 0
        for octet in octets:
            for k in range(7, -1, -1):
                cur = (cur << 1) | ((octet >> k) & 1)
                l += 1
                s = table.get((l, cur))
                if s is not None:
                    out[n] = s
                    n += 1
                    cur = l = 0
                    if n == n_symboles:
                        return out
                elif l > lmax:
                    raise ValueError("flux Huffman invalide (préfixe inconnu)")
        if n != n_symboles:
            raise ValueError(f"flux tronqué : {n} symboles sur {n_symboles}")
        return out


# --------------------------------------------------------------------------- #
# 2. Les codes d'une famille de listes — le coût, en bits
# --------------------------------------------------------------------------- #


def gamma_bits(x: int) -> int:
    """Longueur d'Elias gamma (identique à `src/encoding.py`)."""
    if x <= 0:
        return 1
    return 2 * (x.bit_length() - 1) + 1


def _normalise(listes, N: int) -> list[np.ndarray]:
    out = []
    for l in listes:
        a = np.asarray(l, dtype=np.int64)
        if a.size and (a.min() < 0 or a.max() >= N):
            raise ValueError(f"adresse hors [0, {N}) : {a.min()}..{a.max()}")
        out.append(np.sort(np.unique(a)))
    return out


def plancher_binomial(N: int, k: int) -> float:
    """log2 C(N, k) — le plancher d'un support uniforme SANS remise."""
    if k <= 0 or k >= N:
        return 0.0 if k <= 0 else float(N)
    return float(math.lgamma(N + 1) - math.lgamma(k + 1) - math.lgamma(N - k + 1)) / math.log(2.0)


def plancher_marginal(marginale: np.ndarray, k: float) -> float:
    """k · H(π) — le plancher du modèle i.i.d. (celui que Huffman approche)."""
    p = marginale[marginale > 0]
    if p.size == 0:
        return 0.0
    p = p / p.sum()
    return float(-np.sum(p * np.log2(p))) * k


def marginale(listes, N: int) -> np.ndarray:
    m = np.zeros(N, dtype=np.float64)
    for l in listes:
        m[l] += 1.0
    return m


def cout_bitmap(listes, N: int) -> float:
    return float(len(listes) * N)


def cout_ecarts_gamma(listes, N: int) -> float:
    total = 0
    for l in listes:
        if l.size == 0:
            continue
        ecarts = np.diff(np.concatenate(([-1], l)))
        total += int(sum(gamma_bits(int(g)) for g in ecarts))
    return float(total)


def cout_codebook(longueurs, groupe: int) -> float:
    """Le COÛT DU CODE : un décodeur doit recevoir les longueurs, pas seulement le flux.

    C'est le terme que le modèle de coût du ×2,17 avait omis : un code qui suppose
    connu ce qu'il faut transmettre n'est pas un code. Ici : K symboles ×
    ⌈log2(λmax+1)⌉ bits, amortis sur `groupe` listes (le codebook est partagé par
    axe — c'est la conception du moteur, pas une commodité de mesure).
    """
    l = np.asarray(longueurs)
    l = l[l > 0]
    if l.size == 0:
        return 0.0
    return float(l.size * math.ceil(math.log2(int(l.max()) + 1)) / max(1, groupe))


def cout_huffman_abs(listes, N: int, groupe: int | None = None) -> float:
    """Huffman statique sur les adresses absolues (la marginale seule) + le code."""
    m = marginale(listes, N)
    if not m.any():
        return 0.0
    code = CodeHuffman.depuis_frequences(m)
    g = len(listes) if groupe is None else groupe
    return sum(code.bits(l) for l in listes) + cout_codebook(code.longueurs, g)


def cout_ecarts_entropie(listes, N: int, groupe: int | None = None) -> float:
    """Écarts triés, codés par Huffman sur la distribution des écarts (A5).

    C'est la référence honnête du « code par écarts » : A5 mesurait 422 bits pour
    un plancher de 414 — pas le code d'Elias gamma, qui est universel et paie
    40 % de plus à cette densité.
    """
    ecarts = []
    for l in listes:
        if l.size:
            ecarts.append(np.diff(np.concatenate(([-1], l))))
    if not ecarts:
        return 0.0
    plat = np.concatenate(ecarts)
    code = CodeHuffman.depuis_frequences(np.bincount(plat, minlength=N + 1))
    g = len(listes) if groupe is None else groupe
    total = float(sum(int(code.longueurs[int(x)]) for x in plat))
    return total + cout_codebook(code.longueurs, g)


def _huffman_blocs_une(listes, N: int, g: int, intra: str) -> float:
    nb = (N + g - 1) // g
    presence = np.zeros(nb, dtype=np.float64)
    for l in listes:
        presence[np.unique(l // g)] += 1.0
    code = CodeHuffman.depuis_frequences(presence)
    total = 0.0
    for l in listes:
        blocs = np.unique(l // g)
        total += code.bits(blocs)                       # les blocs non vides
        for b in blocs:
            dedans = l[(l // g) == b] % g
            if intra == "bitmap":
                total += g
            elif intra == "combinatoire":
                # le compte (⌈log2(g+1)⌉) puis les positions sans remise
                total += math.ceil(math.log2(g + 1)) + plancher_binomial(g, dedans.size)
            else:
                raise ValueError(intra)
    return total


def cout_huffman_blocs(listes, N: int, g: int = 32, intra: str = "bitmap") -> float:
    return _huffman_blocs_une(listes, N, g, intra)


def cout_bitmap_blocs(listes, N: int, g: int = 32) -> float:
    """Référence : bitmap des blocs + bitmap intra-bloc (sans Huffman)."""
    nb = (N + g - 1) // g
    total = 0.0
    for l in listes:
        blocs = np.unique(l // g)
        total += nb + len(blocs) * g
    return total


def hubs(listes, N: int, seuil: float = 0.95, h_max: int = 4096) -> np.ndarray:
    """Les adresses présentes dans au moins `seuil` des listes."""
    m = marginale(listes, N)
    h = np.flatnonzero(m >= seuil * len(listes))
    if h.size > h_max:
        h = h[np.argsort(-m[h])[:h_max]]
    return np.sort(h)


def cout_hub(listes, N: int, code_queue: str = "bitmap", seuil: float = 0.95) -> float:
    """Préfixe partagé : les hubs sortent de l'alphabet, la queue est codée.

    Le coût des hubs est AMORTI : h · ⌈log2 N⌉ bits une fois pour tout le
    tenseur, divisé par le nombre de listes. Sans cet en-tête, un décodeur ne
    peut pas savoir quelles adresses sont le préfixe — et un code qui suppose
    connu ce qu'il doit transmettre est exactement le défaut du ×2,17 retiré.
    """
    M = len(listes)
    if M == 0:
        return 0.0
    H = hubs(listes, N, seuil)
    setH = np.zeros(N, dtype=bool)
    setH[H] = True
    reste = (~setH).astype(np.int64)
    rang = np.cumsum(reste) - 1            # rang de la colonne dans l'alphabet de queue N−|H|
    tail = []
    for l in listes:
        queue = l[~setH[l]]
        tail.append(rang[queue])
    Nq = int(reste.sum())
    if Nq == 0:
        # Tout est hub (listes DENSES) : il n'y a pas de queue à coder, seulement
        # l'en-tête du préfixe. Sans cette garde, `marginale` rend un vecteur vide
        # et le codec lève — mesuré sur une variante qui ne masque qu'une matrice.
        return float(H.size * math.ceil(math.log2(max(2, N))))
    if code_queue == "bitmap":
        total = float(sum(Nq for _ in tail))
    elif code_queue == "gamma":
        total = cout_ecarts_gamma(tail, Nq)
    elif code_queue == "entropie":
        total = cout_ecarts_entropie(tail, Nq, M)
    elif code_queue == "huffman":
        total = cout_huffman_abs(tail, Nq, M)
        total += cout_codebook(np.bincount(np.concatenate(tail) if tail else [0],
                                           minlength=Nq + 1), M) * 0  # déjà compté
    else:
        raise ValueError(code_queue)
    total += H.size * math.ceil(math.log2(N))       # l'en-tête des hubs, une fois
    return total


def plancher_hubs(listes, N: int, seuil: float = 0.95) -> float:
    """Le plancher du modèle « h hubs connus + queue uniforme » : log2 C(N−h, k−h)."""
    H = hubs(listes, N, seuil)
    total = 0.0
    for l in listes:
        k = int((~np.isin(l, H)).sum())
        total += plancher_binomial(N - H.size, k)
    return total


@dataclass
class Resume:
    n_listes: int
    largeur: int
    nnz: int
    densite: float
    marginale_H: float
    presence_max: float
    hubs: int
    couts: dict[str, float]

    def par_liste(self, nom: str) -> float:
        return self.couts[nom] / max(1, self.n_listes)

    def par_nnz(self, nom: str) -> float:
        return self.couts[nom] / max(1, self.nnz)


def resume(listes, N: int, seuil_hub: float = 0.95, bloc: int = 32,
           groupe: int | None = None) -> Resume:
    """Le coût de chaque code, en bits, sur toute la famille de listes."""
    L = _normalise(listes, N)
    m = marginale(L, N)
    p = m[m > 0] / max(1.0, m.sum())
    H = hubs(L, N, seuil_hub)
    nnz = int(sum(l.size for l in L))
    G = len(L) if groupe is None else groupe
    couts = {
        "bitmap": cout_bitmap(L, N),
        "ecarts_gamma": cout_ecarts_gamma(L, N),
        "ecarts_entropie": cout_ecarts_entropie(L, N, G),
        "huffman_abs": cout_huffman_abs(L, N, G),
        "huffman_blocs": cout_huffman_blocs(L, N, bloc, "bitmap"),
        "huffman_blocs_comb": cout_huffman_blocs(L, N, bloc, "combinatoire"),
        "bitmap_blocs": cout_bitmap_blocs(L, N, bloc),
        "hub_bitmap": cout_hub(L, N, "bitmap", seuil_hub),
        "hub_entropie": cout_hub(L, N, "entropie", seuil_hub),
        "hub_huffman": cout_hub(L, N, "huffman", seuil_hub),
        "plancher_binomial": sum(plancher_binomial(N, l.size) for l in L),
        "plancher_marginal": plancher_marginal(m, nnz / max(1, len(L))) * len(L),
        "plancher_hubs": plancher_hubs(L, N, seuil_hub),
    }
    return Resume(
        n_listes=len(L), largeur=N, nnz=nnz, densite=nnz / max(1, len(L) * N),
        marginale_H=float(-np.sum(p * np.log2(p))),
        presence_max=float(m.max() / max(1, len(L))), hubs=int(H.size), couts=couts,
    )


def resume_multi(groupes, N: int, groupe_code: int | None = None,
                seuil_hub: float = 0.95, bloc: int = 32) -> dict:
    """Somme des coûts sur PLUSIEURS groupes de listes.

    Pourquoi par groupe : un hub est partagé par les listes d'un MÊME tenseur
    (d'un même bloc), pas par tout le modèle. Détecter les hubs sur l'union de
    trois blocs dilue leur présence à 1/3 et les fait disparaître — c'est le
    piège qui a rendu « hubs détectés = 0 » sur une structure imposée à 100 %.
    Le codebook, lui, reste partagé par axe (`groupe_code`) : c'est lui qui est
    global, et c'est ce qui amortit son en-tête.
    """
    G = groupe_code if groupe_code is not None else sum(len(g) for g in groupes)
    total = {}
    hubs_tot = 0
    nnz = 0
    n_listes = 0
    for g in groupes:
        r = resume(g, N, seuil_hub=seuil_hub, bloc=bloc, groupe=G)
        hubs_tot += r.hubs
        nnz += r.nnz
        n_listes += r.n_listes
        for k, v in r.couts.items():
            total[k] = total.get(k, 0.0) + v
    return {"n_listes": n_listes, "largeur": N, "nnz": nnz,
            "densite": nnz / max(1, n_listes * N), "hubs_detectes": hubs_tot,
            "bits_total": total,
            "bits_par_liste": {k: v / max(1, n_listes) for k, v in total.items()}}


# --------------------------------------------------------------------------- #
# 3. Les sources synthétiques — pour séparer les régimes
# --------------------------------------------------------------------------- #


def source_uniforme(M: int, N: int, k: int, graine: int = 0) -> list[np.ndarray]:
    """Le régime « découvert » : support i.i.d. uniforme (ce que A5 a mesuré)."""
    rng = np.random.default_rng(graine)
    return [np.sort(rng.choice(N, size=k, replace=False)) for _ in range(M)]


def source_hubs(M: int, N: int, k: int, h: int, graine: int = 0) -> list[np.ndarray]:
    """Le régime « imposé » : h adresses partagées + une queue uniforme."""
    rng = np.random.default_rng(graine + 1)
    H = rng.choice(N, size=min(h, k), replace=False)
    reste = np.setdiff1d(np.arange(N), H)
    return [np.sort(np.concatenate([H, rng.choice(reste, size=k - H.size, replace=False)]))
            for _ in range(M)]


def source_zipf(M: int, N: int, k: int, alpha: float = 1.0, graine: int = 0) -> list[np.ndarray]:
    """Le régime « adresses à popularité » : marginale de Zipf, sans hub exact."""
    rng = np.random.default_rng(graine + 2)
    p = 1.0 / np.arange(1, N + 1) ** alpha
    p /= p.sum()
    out = []
    for _ in range(M):
        s = set()
        while len(s) < k:
            s.update(rng.choice(N, size=k, replace=False, p=p).tolist())
        out.append(np.sort(np.array(sorted(s)[:k], dtype=np.int64)))
    return out


# --------------------------------------------------------------------------- #
# 4. Autotest — les invariants et les contrôles négatifs
# --------------------------------------------------------------------------- #


def autotest(verbeux: bool = True) -> dict:
    """Les invariants du banc. Lève AssertionError si l'un tombe.

    Chaque assertion est un CONTRÔLE : si la propriété est fausse, ce n'est pas
    le seuil qu'il faut baisser, c'est la conclusion du banc qui tombe.
    """
    res: dict[str, float] = {}
    rng = np.random.default_rng(7)

    # (1) Huffman : Kraft ≤ 1, aller-retour exact, à moins d'un bit de l'entropie.
    f = (rng.pareto(1.5, size=257) + 0.01).round()
    code = CodeHuffman.depuis_frequences(f)
    assert code.kraft <= 1.0 + 1e-9, code.kraft
    sym = rng.choice(257, size=4000, p=f / f.sum())
    octets, nbits = code.encoder(sym)
    assert code.decoder(octets, sym.size).tolist() == sym.tolist()
    assert nbits == int(sum(code.longueurs[s] for s in sym))
    res["kraft"] = code.kraft
    res["bits_moyens"] = nbits / sym.size
    res["entropie"] = code.entropy()
    assert res["bits_moyens"] - res["entropie"] < 1.0

    # (2) INVARIANCE : permuter l'alphabet ne change pas UN SEUL bit de Huffman.
    N = 2048
    L = source_uniforme(64, N, 64, graine=3)
    perm = rng.permutation(N)
    Lp = [np.sort(perm[l]) for l in L]
    h0, h1 = cout_huffman_abs(L, N), cout_huffman_abs(Lp, N)
    assert abs(h0 - h1) < 1e-6, (h0, h1)
    g0, g1 = cout_ecarts_entropie(L, N), cout_ecarts_entropie(Lp, N)
    res["invariance_huffman"] = abs(h0 - h1)
    res["ecart_permutation_ecarts"] = abs(g0 - g1) / max(1.0, g0)
    assert res["ecart_permutation_ecarts"] > 1e-3   # l'écart, lui, la voit

    # (3) DOMINATION à basse densité : Huffman absolu perd contre le code d'ensemble.
    L = source_uniforme(256, N, 41, graine=4)
    r = resume(L, N)
    res["uniforme_huffman_sur_plancher"] = r.couts["huffman_abs"] / r.couts["plancher_binomial"]
    res["uniforme_ecarts_sur_plancher"] = r.couts["ecarts_entropie"] / r.couts["plancher_binomial"]
    res["uniforme_huffman_sur_ecarts"] = r.couts["huffman_abs"] / r.couts["ecarts_entropie"]
    assert res["uniforme_huffman_sur_plancher"] > 1.5
    assert res["uniforme_ecarts_sur_plancher"] < 1.05     # A5 : 0,3 % au plancher
    assert res["uniforme_huffman_sur_ecarts"] > 1.5

    # (4) PRÉFIXE PARTAGÉ : h hubs partagés divisent le plancher, et le code qui
    #     les connaît le suit — Huffman absolu, lui, n'en voit rien.
    Lh = source_hubs(256, N, 205, h=128, graine=5)
    rh = resume(Lh, N)
    res["hubs_detectes"] = float(rh.hubs)
    res["hubs_hub_entropie_sur_ecarts"] = rh.couts["hub_entropie"] / rh.couts["ecarts_entropie"]
    res["hubs_hub_entropie_sur_plancher_hubs"] = rh.couts["hub_entropie"] / rh.couts["plancher_hubs"]
    res["hubs_huffman_sur_ecarts"] = rh.couts["huffman_abs"] / rh.couts["ecarts_entropie"]
    assert rh.hubs == 128
    assert res["hubs_hub_entropie_sur_ecarts"] < 0.55      # mesuré : 0,49
    assert res["hubs_hub_entropie_sur_plancher_hubs"] < 1.05
    assert res["hubs_huffman_sur_ecarts"] > 1.8            # il ne voit PAS les hubs

    # (5) CONTRÔLE NÉGATIF : sans hub, le « préfixe » ne gagne rien (le code ne
    #     doit pas s'inventer un préfixe qui n'existe pas).
    L2 = source_hubs(256, N, 205, h=0, graine=5)
    r2 = resume(L2, N)
    assert r2.hubs == 0
    assert abs(r2.couts["hub_entropie"] - r2.couts["ecarts_entropie"]) < 1e-6
    res["sans_hub_gain"] = 1.0 - r2.couts["hub_entropie"] / r2.couts["ecarts_entropie"]
    assert abs(res["sans_hub_gain"]) < 1e-9

    # (6) KRAFT : le vérificateur REFUSE un code indécodable (contrôle du contrôle).
    try:
        verifier_kraft([1, 1, 1])
        raise AssertionError("un code de Kraft 1,5 a été accepté")
    except AssertionError as e:
        assert "Kraft" in str(e)
    res["kraft_1_1_1"] = 1.5
    assert abs(verifier_kraft([1, 2, 3]) - 0.875) < 1e-12

    # (7) Le plancher binomial est bien log2 C(N,k) (petit cas exact).
    assert abs(plancher_binomial(10, 3) - math.log2(math.comb(10, 3))) < 1e-9
    res["plancher_10_3"] = plancher_binomial(10, 3)

    if verbeux:
        print("  autotest : OK")
        for k, v in res.items():
            print(f"    {k:38s} {v:10.4f}")
    return res


def synthetique(verbeux: bool = True) -> dict:
    """Les trois régimes, chiffrés — le tableau que la fiche reprend. """
    N, M = 2048, 64
    cas = {
        "uniforme_2%": source_uniforme(M, N, 41, graine=11),
        "uniforme_10%": source_uniforme(M, N, 205, graine=12),
        "hubs_2%_h64": source_hubs(M, N, 41, h=16, graine=13),
        "hubs_10%_h256": source_hubs(M, N, 205, h=128, graine=14),
        "zipf_10%": source_zipf(M, N, 205, alpha=1.0, graine=15),
    }
    out = {}
    for nom, L in cas.items():
        r = resume(L, N)
        out[nom] = {k: round(v / r.n_listes, 3) for k, v in r.couts.items()}
        out[nom].update({"densite": round(r.densite, 4), "hubs": r.hubs,
                         "marginale_H": round(r.marginale_H, 3)})
        if verbeux:
            print(f"\n  {nom}  (densité {r.densite:.1%}, hubs {r.hubs}, H(π) {r.marginale_H:.2f} bits)")
            for k, v in out[nom].items():
                if isinstance(v, float) and k not in ("densite", "marginale_H"):
                    print(f"    {k:20s} {v:9.1f} bits/liste")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--synthetique", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        autotest()
    if a.synthetique:
        synthetique()


if __name__ == "__main__":
    main()


# --------------------------------------------------------------------------- #
# 5. Le format de matrice « liste-h » (v0) — le support ENTRE dans le conteneur
# --------------------------------------------------------------------------- #
#
# Ce que ce format range, dans cet ordre :
#   - un PRÉFIXE PARTAGÉ (les hubs, présents dans ≥ 95 % des listes) : transmis une fois ;
#   - la QUEUE de chaque liste en écarts triés, codés par Huffman canonique (un codebook
#     par tenseur, compté dans le payload) ;
#   - les VALEURS en int8 signé, une échelle f32 par liste (quantification symétrique).
#
# Il ne suppose rien de la structure : si le modèle n'a pas de hub, h = 0 et le format
# retombe sur le code d'écarts ; s'il en a, le préfixe est gratuit. C'est la contrepartie
# exacte de la mesure de `reports/rapport-listes-huffman.md`.
#
# Ce que le format NE fait PAS : il ne réentraîne rien, il ne « découvre » pas de support —
# il range celui qu'on lui donne (exact, ou top-k).

MAGIE_LISTE_H = b"LH0\x00"
VERSION_LISTE_H = 1


def _listes_de(w: np.ndarray, axe: int, densite: float) -> list[np.ndarray]:
    """Les listes d'une matrice : par ligne (axe 0) ou par colonne (axe 1)."""
    if axe == 0:
        return [np.flatnonzero(w[i]) for i in range(w.shape[0])]
    return [np.flatnonzero(w[:, j]) for j in range(w.shape[1])]


MODES_VALEURS = {"int8": 0, "ternaire": 1, "int4": 2}


def encoder_matrice(w: np.ndarray, axe: int = 0, densite: float = 0.0,
                    seuil_hub: float = 1.0, valeurs: str = "int8") -> bytes:
    """Encode une matrice 2-D en `liste-h` v0. `densite` 0 = le support exact.

    `seuil_hub` : 1,0 par DÉFAUT, et ce n'est pas un détail. Un hub à 95 % n'est pas
    dans toutes les listes : le décodeur, qui reconstruit `H ∪ queue`, RÉINSÉRERAIT
    alors des adresses absentes (mesuré : 102 valeurs attendues contre 100 transmises).
    Le préfixe n'est gratuit que s'il est TOUJOURS là — c'est sa définition.

    `valeurs` :
      - `int8`     : 1 octet par non-nul, échelle = max|v|/127 (quantification dense) ;
      - `ternaire` : 1 BIT par non-nul (le signe), échelle = max|v| — c'est le régime
        « support + signes » mesuré à 0,571 b/poids à 10 %, celui qu'un modèle
        ENTRAÎNÉ avec le support peut tenir (le banc le dit : +0,0073 bpb à 10 %) ;
      - `int4`     : 4 bits par non-nul (deux valeurs par octet), échelle = max|v|/7 —
        à densité 1 c'est le **dense 4 bits**, l'arbitre du format.
    """
    if valeurs not in MODES_VALEURS:
        raise ValueError(valeurs)
    import struct

    w = np.asarray(w, dtype=np.float32)
    if w.ndim != 2:
        raise ValueError("matrice 2-D attendue")
    if axe not in (0, 1):
        raise ValueError("axe doit valoir 0 (lignes) ou 1 (colonnes)")
    n_listes, largeur = (w.shape[0], w.shape[1]) if axe == 0 else (w.shape[1], w.shape[0])
    if densite > 0:
        k = max(1, int(round(densite * largeur)))
        a = np.abs(w)
        if axe == 0:
            idx = np.argpartition(-a, k - 1, axis=1)[:, :k]
            listes = [np.sort(idx[i]) for i in range(a.shape[0])]
        else:
            idx = np.argpartition(-a, k - 1, axis=0)[:k]
            listes = [np.sort(idx[:, j]) for j in range(a.shape[1])]
    else:
        listes = _listes_de(w, axe, densite)
    M = len(listes)

    # 1. Le préfixe partagé.
    presence = np.zeros(largeur, dtype=np.int64)
    for l in listes:
        presence[l] += 1
    H = np.flatnonzero(presence >= seuil_hub * M) if M else np.empty(0, dtype=np.int64)
    reste = np.setdiff1d(np.arange(largeur), H)
    rang = np.full(largeur, -1, dtype=np.int64)
    rang[reste] = np.arange(reste.size)

    # 2. La queue : écarts sur l'alphabet réduit, un Huffman par tenseur.
    queues, ecarts = [], []
    for l in listes:
        q = l[~np.isin(l, H)] if H.size else l
        r = rang[q]
        queues.append(r)
        if r.size:
            ecarts.append(np.diff(np.concatenate(([-1], r))))
    plat = np.concatenate(ecarts) if ecarts else np.empty(0, dtype=np.int64)
    Nq = int(reste.size)
    if plat.size:
        code = CodeHuffman.depuis_frequences(np.bincount(plat, minlength=Nq + 1))
        flux, nbits = code.encoder(plat)
        longueurs = code.longueurs.astype(np.uint8)
    else:
        flux, nbits, longueurs = b"", 0, np.zeros(0, dtype=np.uint8)

    # 3. Les valeurs : une échelle par liste, trois précisions.
    vals = []
    echelles = np.ones(M, dtype=np.float32)
    for i, l in enumerate(listes):
        if l.size == 0:
            continue
        v = w[i, l] if axe == 0 else w[l, i]
        if valeurs == "int8":
            s = float(np.abs(v).max()) / 127.0
        elif valeurs == "int4":
            s = float(np.abs(v).max()) / 7.0
        else:  # ternaire : alpha = moyenne de |v| (l'optimum L2, pas le max)
            s = float(np.abs(v).mean())
        s = s if s > 0 else 1.0
        echelles[i] = np.float32(s)
        if valeurs == "int8":
            q = np.clip(np.rint(v / s), -127, 127).astype(np.int8)
        elif valeurs == "int4":
            q = np.clip(np.rint(v / s), -7, 7).astype(np.int8)
        else:
            q = np.where(v < 0, -1, 1).astype(np.int8)
        # Une adresse de la liste est NON NULLE par contrat : un arrondi à zéro
        # contredirait le support transmis (et fausserait la densité mesurée).
        q[q == 0] = np.where(v[q == 0] < 0, -1, 1).astype(np.int8)
        vals.append(q)
    vals = np.concatenate(vals) if vals else np.empty(0, dtype=np.int8)
    if valeurs == "ternaire" and vals.size:
        bits = (vals > 0).astype(np.uint8)          # 1 = +, 0 = -
        vals = np.packbits(bits, bitorder="big")
    elif valeurs == "int4" and vals.size:
        nib = (vals.astype(np.int16) + 7).astype(np.uint8)   # 0..14
        if nib.size % 2:
            nib = np.append(nib, np.uint8(7))               # bourrage neutre (0 après −7)
        vals = (nib[0::2] << 4) | nib[1::2]
    nnz = int(sum(l.size for l in listes))

    # 4. Le conteneur.
    out = bytearray()
    out += struct.pack("<4sBBB", MAGIE_LISTE_H, VERSION_LISTE_H, axe, MODES_VALEURS[valeurs])
    out += struct.pack("<II", n_listes, largeur)
    out += struct.pack("<I", H.size) + H.astype("<u4").tobytes()
    out += struct.pack("<I", M) + np.asarray([len(q) for q in queues], dtype="<u4").tobytes()
    out += struct.pack("<I", longueurs.size) + longueurs.tobytes()
    out += struct.pack("<II", nbits, len(flux)) + flux
    out += struct.pack("<I", nnz) + vals.tobytes()
    out += echelles.astype("<f4").tobytes()
    return bytes(out)


def decoder_matrice(bloc: bytes) -> np.ndarray:
    """Décode un tenseur `liste-h` v0 en f32 (la forme du manifeste est vérifiée)."""
    import struct

    if len(bloc) < 19 or bloc[:4] != MAGIE_LISTE_H:
        raise ValueError("liste-h : magie absente")
    p = 4
    version = bloc[p]; p += 1
    if version != VERSION_LISTE_H:
        raise ValueError(f"liste-h : version {version} non supportée (le décodeur lit la {VERSION_LISTE_H})")
    axe = bloc[p]; p += 1
    mode = bloc[p]; p += 1
    if mode not in (0, 1, 2):
        raise ValueError(f"liste-h : mode de valeurs inconnu ({mode})")
    n_listes, largeur = struct.unpack_from("<II", bloc, p); p += 8
    h, = struct.unpack_from("<I", bloc, p); p += 4
    H = np.frombuffer(bloc, dtype="<u4", count=h, offset=p).astype(np.int64); p += 4 * h
    M, = struct.unpack_from("<I", bloc, p); p += 4
    counts = np.frombuffer(bloc, dtype="<u4", count=M, offset=p).astype(np.int64); p += 4 * M
    k, = struct.unpack_from("<I", bloc, p); p += 4
    longueurs = np.frombuffer(bloc, dtype=np.uint8, count=k, offset=p).astype(np.int64); p += k
    nbits, nflux = struct.unpack_from("<II", bloc, p); p += 8
    flux = bloc[p:p + nflux]; p += nflux
    nnz, = struct.unpack_from("<I", bloc, p); p += 4
    if mode == 0:
        vals = np.frombuffer(bloc, dtype=np.int8, count=nnz, offset=p).astype(np.float32)
        p += nnz
    elif mode == 1:
        nb = (nnz + 7) // 8
        bits = np.unpackbits(np.frombuffer(bloc, dtype=np.uint8, count=nb, offset=p),
                             bitorder="big")[:nnz]
        vals = np.where(bits > 0, 1.0, -1.0).astype(np.float32)
        p += nb
    else:
        nb = (nnz + 1) // 2
        paires = np.frombuffer(bloc, dtype=np.uint8, count=nb, offset=p)
        vals = np.empty(nb * 2, dtype=np.float32)
        vals[0::2] = (paires >> 4).astype(np.float32) - 7.0
        vals[1::2] = (paires & 0x0F).astype(np.float32) - 7.0
        vals = vals[:nnz]
        p += nb
    echelles = np.frombuffer(bloc, dtype="<f4", count=M, offset=p).astype(np.float32)

    reste = np.setdiff1d(np.arange(largeur), H)
    if counts.sum():
        if k == 0:
            raise ValueError("liste-h : queue non vide sans codebook")
        code = CodeHuffman(longueurs, codes_canoniques(longueurs),
                           float(np.sum(2.0 ** (-longueurs[longueurs > 0].astype(np.float64)))),
                           np.zeros(k))
        gaps = code.decoder(flux, int(counts.sum()))
    else:
        gaps = np.empty(0, dtype=np.int64)

    # Les listes complètes, dans l'ordre du flux de valeurs.
    listes = []
    pos = 0
    for c in counts:
        g = gaps[pos:pos + c]; pos += c
        r = np.cumsum(g) - 1
        queue = reste[r] if c else np.empty(0, dtype=np.int64)
        if H.size + queue.size == largeur:
            listes.append(None)          # liste DENSE : pas d'index à construire
        else:
            listes.append(np.union1d(H, queue) if H.size else queue)

    out = np.zeros((n_listes, largeur) if axe == 0 else (largeur, n_listes), dtype=np.float32)
    pos = 0
    for i, l in enumerate(listes):
        if l is None:                    # dense : une seule affectation de rangée
            n = out.shape[1] if axe == 0 else out.shape[0]
            v = vals[pos:pos + n] * echelles[i]; pos += n
            if axe == 0:
                out[i] = v
            else:
                out[:, i] = v
        else:
            n = l.size
            v = vals[pos:pos + n] * echelles[i]; pos += n
            if axe == 0:
                out[i, l] = v
            else:
                out[l, i] = v
    return out
