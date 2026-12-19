#!/usr/bin/env python3
"""ring_p1_sim.py — banc hôte déterministe du bus / ring P1 (DRVF + liste-h).

Simule un anneau de 5 nœuds (hôte 0 + 4 workers SP-1..SP-4) et transporte
une trace réelle DRVF à travers les rôles de l'étage 3 du plan FPGA :
SP-1 ingress + codec `liste-h`, SP-2 K1 + identité RSN, SP-3 K2 + dispersion,
SP-4 trace + rejeu + egress. Le codec réel `tools/codec_listes.py` et le
décodeur DRVF réel `tools/flux_codec.py` sont importés, jamais réécrits.

Trame (little-endian) : magie `RNG1`, version u8, src u8, dst u8, type u8,
seq u32, len u32, ttl u8, hop u8, CRC32 u32 ; le CRC couvre l'en-tête immuable
et le payload (TTL et hop sont mutés au forwarding). TTL initial = 8.

Usage :
  python3 tools/ring_p1_sim.py --porte
  python3 tools/ring_p1_sim.py --porte --json reports/ring-p1-sim.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import pathlib
import struct
import sys
import time
import zlib
from dataclasses import dataclass

import numpy as np

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools import rsn_codec  # noqa: E402
from tools.codec_listes import (  # noqa: E402
    MAGIE_LISTE_H,
    MODES_VALEURS,
    VERSION_LISTE_H,
    decoder_matrice,
    encoder_matrice,
)
from tools.flux_codec import MAGIE as MAGIE_DRVF  # noqa: E402
from tools.flux_codec import decoder as decoder_drvf  # noqa: E402
from tools.flux_codec import encoder as encoder_drvf  # noqa: E402

MAGIE_TRAME = b"RNG1"
VERSION_TRAME = 1
TTL_DEFAUT = 8
PROFILS_CONNUS = ("bus-v1",)
PROFIL_DEFAUT = "bus-v1"

ENTETE = struct.Struct("<4sBBBBIIBBI")
assert ENTETE.size == 22

TYPE_DRVF = 1
TYPE_LISTE_H = 2
TYPE_K1 = 3
TYPE_K2 = 4
TYPE_EGRESS = 5
TYPES_CONNUS = {
    TYPE_DRVF: "DRVF_INGRESS",
    TYPE_LISTE_H: "CODEC_LISTE_H",
    TYPE_K1: "K1_IDENTITE",
    TYPE_K2: "K2_DISPERSION",
    TYPE_EGRESS: "TRACE_EGRESS",
}
NOEUDS_ANNEAU = (0, 1, 2, 3, 4)  # 0 = hôte, 1..4 = SP-1..SP-4
CHARGE_DEFAUT = "work/flux-a6.2/test.drvf"


class RefusRing(Exception):
    """Refus nommé du ring (code stable, compté dans les compteurs)."""

    def __init__(self, code: str, message: str = ""):
        self.code = code
        super().__init__(message or code)


@dataclass
class Trame:
    version: int
    src: int
    dst: int
    type: int
    seq: int
    payload: bytes
    ttl: int
    hop: int
    crc: int


def crc_trame(version: int, src: int, dst: int, type_: int, seq: int,
              payload: bytes) -> int:
    entete = struct.pack("<4sBBBBII", MAGIE_TRAME, version, src, dst, type_,
                         seq, len(payload))
    return zlib.crc32(entete + payload) & 0xFFFFFFFF


def encoder_trame(type_: int, src: int, dst: int, seq: int, payload: bytes,
                  ttl: int = TTL_DEFAUT, version: int = VERSION_TRAME,
                  hop: int = 0) -> bytes:
    payload = bytes(payload)
    crc = crc_trame(version, src, dst, type_, seq, payload)
    return ENTETE.pack(MAGIE_TRAME, version, src, dst, type_, seq,
                       len(payload), ttl, hop, crc) + payload


def decoder_trame(octets: bytes) -> Trame:
    if len(octets) < ENTETE.size:
        raise RefusRing("TRAME_TRONQUEE")
    (magie, version, src, dst, type_, seq, length, ttl, hop,
     crc) = ENTETE.unpack_from(octets, 0)
    if magie != MAGIE_TRAME:
        raise RefusRing("MAGIE_INVALIDE")
    if version != VERSION_TRAME:
        raise RefusRing("VERSION_INCONNUE")
    payload = bytes(octets[ENTETE.size:])
    if length != len(payload):
        raise RefusRing("LONGUEUR_INVALIDE")
    if crc != crc_trame(version, src, dst, type_, seq, payload):
        raise RefusRing("CRC_INVALIDE")
    return Trame(version, src, dst, type_, seq, payload, ttl, hop, crc)


def trame_suivante(trame: Trame) -> bytes:
    """Forwarding : TTL−1, hop+1, payload et CRC inchangés."""
    if trame.ttl == 0:
        raise RefusRing("TTL_EPUISE")
    return ENTETE.pack(MAGIE_TRAME, trame.version, trame.src, trame.dst,
                       trame.type, trame.seq, len(trame.payload),
                       trame.ttl - 1, trame.hop + 1, trame.crc) + trame.payload


def sha256_octets(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def sha_canonique(objet) -> str:
    texte = json.dumps(objet, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def matrice_depuis_listes(listes, hidden: int) -> np.ndarray:
    """Matrice (n_listes, hidden) f32 : valeur DRVF × échelle (vraie activation)."""
    w = np.zeros((len(listes), int(hidden)), dtype=np.float32)
    for r, (_couche, _pos, echelle, actifs) in enumerate(listes):
        for i, v in actifs:
            if 0 <= int(i) < hidden:
                w[r, int(i)] = np.float32(float(v) * float(echelle))
    return w


def verifier_codec_liste_h(payload: bytes) -> None:
    if len(payload) < 5 or payload[:4] != MAGIE_LISTE_H:
        raise RefusRing("CODEC_INCONNU", "magie liste-h absente")
    if payload[4] != VERSION_LISTE_H:
        raise RefusRing("PROFIL_INCONNU",
                        f"version liste-h {payload[4]} inconnue")
    if len(payload) < 7 or payload[6] not in (0, 1, 2):
        raise RefusRing("PROFIL_INCONNU", "mode de valeurs liste-h inconnu")


def signature_v14(matrice: np.ndarray) -> np.ndarray:
    """Signature 14 parts (colonnes modulo 14), normalisée en somme 1."""
    a = np.abs(matrice.astype(np.float64))
    sig = np.array([float(a[:, k::14].sum()) for k in range(14)],
                   dtype=np.float64)
    total = float(sig.sum())
    if total > 0.0:
        sig /= total
    else:
        sig[:] = 1.0 / 14.0
    return sig


def k1_l2_v14(sig: np.ndarray) -> dict:
    """K1 hôte symbolique : distance L2 de la signature V14 à l'uniforme."""
    ref = np.full(14, 1.0 / 14.0, dtype=np.float64)
    diff = sig - ref
    dist = float(math.sqrt(float(np.dot(diff, diff))))
    return {
        "distance_l2_uniforme": dist,
        "signature:sha256": sha256_octets(
            np.ascontiguousarray(sig, dtype="<f8").tobytes()),
        "reference": "uniforme_1/14",
    }


def k2_bellman_ford(sig: np.ndarray) -> dict:
    """K2 hôte symbolique : Bellman-Ford sur un cycle orienté à 14 nœuds."""
    aretes = []
    for i in range(14):
        j = (i + 1) % 14
        poids = abs(float(sig[i] - sig[j]))
        aretes.append((i, j, poids))
    inf = float("inf")
    dist = [inf] * 14
    dist[0] = 0.0
    for _ in range(13):
        change = False
        for u, v, poids in aretes:
            if dist[u] != inf and dist[u] + poids < dist[v]:
                dist[v] = dist[u] + poids
                change = True
        if not change:
            break
    vals = [float(x) if math.isfinite(x) else 0.0 for x in dist]
    return {
        "somme_distances": float(sum(vals)),
        "distances:sha256": sha256_octets(
            np.ascontiguousarray(vals, dtype="<f8").tobytes()),
        "graphe": "cycle_14_oriente",
    }


def dispersion(matrice: np.ndarray, n_shards: int = 4) -> dict:
    """Dispersion déterministe des listes (lignes) sur n_shards."""
    par_shard = []
    for s in range(n_shards):
        rows = matrice[s::n_shards]
        normes = np.sqrt(np.sum(rows.astype(np.float64) ** 2, axis=1))
        par_shard.append({
            "shard": s,
            "n_lignes": int(rows.shape[0]),
            "somme_normes_l2": float(normes.sum()),
        })
    return {
        "n_shards": int(n_shards),
        "par_shard": par_shard,
        "total_lignes": int(matrice.shape[0]),
    }


def identite_rsn(payload: bytes, matrice: np.ndarray) -> dict:
    """Identité RSN : SHA-256 du payload + produit de premiers (code RSN réel)."""
    atomes = {}
    for k, (symbole, _premier) in enumerate(rsn_codec.ATOMES):
        n = int(np.count_nonzero(matrice[:, k::14]) % 32)
        atomes[symbole] = n
    produit = rsn_codec.produit(atomes)
    return {
        "sha256_payload": sha256_octets(payload),
        "produit_premiers": str(produit),
        "atomes": atomes,
        "schema": "RSN-identite-hote-v1",
    }


class NoeudBase:
    def __init__(self, ident: int, nom: str, role: str, anneau: "Anneau"):
        self.id = ident
        self.nom = nom
        self.role = role
        self.anneau = anneau
        self.recus = 0
        self.transit = 0
        self.crc_ok = 0
        self.refus: dict[str, int] = {}
        self._seq_vus: dict[tuple[int, int], set[int]] = {}
        self._seq_max: dict[tuple[int, int], int] = {}
        self.dernier_ttl: int | None = None

    def refuser(self, code: str) -> None:
        self.refus[code] = self.refus.get(code, 0) + 1

    def verifier_sequence(self, trame: Trame) -> None:
        cle = (trame.src, trame.type)
        vus = self._seq_vus.setdefault(cle, set())
        if trame.seq in vus:
            self.refuser("DOULON")
            raise RefusRing("DOULON")
        if cle in self._seq_max and trame.seq < self._seq_max[cle]:
            self.refuser("REORDONNANCE")
            raise RefusRing("REORDONNANCE")
        vus.add(trame.seq)
        self._seq_max[cle] = max(self._seq_max.get(cle, trame.seq), trame.seq)

    def transiter(self, octets: bytes) -> bytes:
        self.transit += 1
        try:
            trame = decoder_trame(octets)
        except RefusRing as e:
            self.refuser(e.code)
            raise
        self.crc_ok += 1
        if trame.ttl == 0:
            self.refuser("TTL_EPUISE")
            raise RefusRing("TTL_EPUISE")
        return trame_suivante(trame)

    def recevoir(self, octets: bytes) -> Trame:
        self.recus += 1
        try:
            trame = decoder_trame(octets)
        except RefusRing as e:
            self.refuser(e.code)
            raise
        self.crc_ok += 1
        self.dernier_ttl = trame.ttl
        if trame.ttl == 0:
            self.refuser("TTL_EPUISE")
            raise RefusRing("TTL_EPUISE")
        self.verifier_sequence(trame)
        return self.traiter(trame)

    def traiter(self, trame: Trame) -> Trame:
        raise NotImplementedError


class NoeudIngress(NoeudBase):
    def __init__(self, anneau: "Anneau"):
        super().__init__(1, "SP-1", "ingress+codec_liste_h", anneau)
        self.metriques: dict = {}

    def traiter(self, trame: Trame) -> Trame:
        if trame.type != TYPE_DRVF:
            self.refuser("TYPE_INCONNU")
            raise RefusRing("TYPE_INCONNU")
        payload = trame.payload
        if len(payload) < 6 or payload[:4] != MAGIE_DRVF:
            self.refuser("CODEC_INCONNU")
            raise RefusRing("CODEC_INCONNU")
        version_drvf = struct.unpack_from("<H", payload, 4)[0]
        if version_drvf not in (1, 2, 3):
            self.refuser("PROFIL_INCONNU")
            raise RefusRing("PROFIL_INCONNU")
        try:
            n_layer, hidden, listes = decoder_drvf(payload)
        except Exception as e:  # noqa: BLE001
            self.refuser("CODEC_INCONNU")
            raise RefusRing("CODEC_INCONNU", str(e)) from e
        matrice = matrice_depuis_listes(listes, hidden)
        t0 = time.process_time()
        bloc = encoder_matrice(matrice, axe=0, densite=0.0,
                               seuil_hub=1.0, valeurs="int8")
        dt = time.process_time() - t0
        self.anneau.temps["encodage_noeud1_cpu_s"] = dt
        self.metriques = {
            "octets_entree_drvf": int(len(payload)),
            "octets_entree_f32": int(matrice.size * 4),
            "octets_sortie_liste_h": int(len(bloc)),
            "compression_vs_drvf": float(len(payload) / max(1, len(bloc))),
            "compression_vs_f32": float((matrice.size * 4) / max(1, len(bloc))),
            "lignes": int(matrice.shape[0]),
            "largeur": int(matrice.shape[1]),
            "n_layer": int(n_layer),
            "n_listes": int(len(listes)),
            "n_actifs": int(sum(len(a) for *_, a in listes)),
            "sortie_sha256": sha256_octets(bloc),
        }
        octets = encoder_trame(TYPE_LISTE_H, self.id, 2, trame.seq, bloc)
        return self.anneau.transmettre(self.id, octets)


class NoeudK1(NoeudBase):
    def __init__(self, anneau: "Anneau"):
        super().__init__(2, "SP-2", "K1+identite_RSN", anneau)
        self.resultat: dict = {}
        self.sha_entree = ""
        self.sha_sortie = ""
        self.dernier_ttl = None

    def traiter(self, trame: Trame) -> Trame:
        if trame.type != TYPE_LISTE_H:
            self.refuser("TYPE_INCONNU")
            raise RefusRing("TYPE_INCONNU")
        try:
            verifier_codec_liste_h(trame.payload)
        except RefusRing as e:
            self.refuser(e.code)
            raise
        try:
            matrice = decoder_matrice(trame.payload)
        except Exception as e:  # noqa: BLE001
            self.refuser("CODEC_INCONNU")
            raise RefusRing("CODEC_INCONNU", str(e)) from e
        sig = signature_v14(matrice)
        self.resultat = {
            "identite_rsn": identite_rsn(trame.payload, matrice),
            "k1_l2_v14": k1_l2_v14(sig),
        }
        self.sha_entree = sha256_octets(trame.payload)
        self.sha_sortie = self.sha_entree
        octets = encoder_trame(TYPE_K1, self.id, 3, trame.seq, trame.payload)
        return self.anneau.transmettre(self.id, octets)


class NoeudK2(NoeudBase):
    def __init__(self, anneau: "Anneau"):
        super().__init__(3, "SP-3", "K2+dispersion", anneau)
        self.resultat: dict = {}
        self.sha_entree = ""
        self.sha_sortie = ""

    def traiter(self, trame: Trame) -> Trame:
        if trame.type != TYPE_K1:
            self.refuser("TYPE_INCONNU")
            raise RefusRing("TYPE_INCONNU")
        try:
            verifier_codec_liste_h(trame.payload)
        except RefusRing as e:
            self.refuser(e.code)
            raise
        try:
            matrice = decoder_matrice(trame.payload)
        except Exception as e:  # noqa: BLE001
            self.refuser("CODEC_INCONNU")
            raise RefusRing("CODEC_INCONNU", str(e)) from e
        sig = signature_v14(matrice)
        self.resultat = {
            "k2_bellman_ford_14": k2_bellman_ford(sig),
            "dispersion": dispersion(matrice, n_shards=4),
        }
        self.sha_entree = sha256_octets(trame.payload)
        self.sha_sortie = self.sha_entree
        octets = encoder_trame(TYPE_K2, self.id, 4, trame.seq, trame.payload)
        return self.anneau.transmettre(self.id, octets)


class NoeudTrace(NoeudBase):
    def __init__(self, anneau: "Anneau"):
        super().__init__(4, "SP-4", "trace+rejeu+egress", anneau)
        self.trace_payload: bytes | None = None
        self.trace_sha256 = ""
        self.rejeu_sha256 = ""
        self.sha_entree = ""
        self.sha_sortie = ""

    def traiter(self, trame: Trame) -> Trame:
        if trame.type != TYPE_K2:
            self.refuser("TYPE_INCONNU")
            raise RefusRing("TYPE_INCONNU")
        try:
            verifier_codec_liste_h(trame.payload)
        except RefusRing as e:
            self.refuser(e.code)
            raise
        self.trace_payload = bytes(trame.payload)
        self.trace_sha256 = sha256_octets(self.trace_payload)
        self.rejeu_sha256 = sha256_octets(self.trace_payload)
        self.sha_entree = self.trace_sha256
        self.sha_sortie = self.trace_sha256
        octets = encoder_trame(TYPE_EGRESS, self.id, 0, trame.seq,
                               trame.payload)
        return self.anneau.transmettre(self.id, octets)


class Anneau:
    def __init__(self, profil: str = PROFIL_DEFAUT):
        if profil not in PROFILS_CONNUS:
            raise RefusRing("PROFIL_INCONNU")
        self.profil = profil
        self.noeuds = {
            1: NoeudIngress(self),
            2: NoeudK1(self),
            3: NoeudK2(self),
            4: NoeudTrace(self),
        }
        self.refus: dict[str, int] = {}
        self.compteurs = {
            "hops": 0,
            "octets_transportes": 0,
            "trames_livrees": 0,
            "trames_transmises": 0,
            "lien_coupe": 0,
        }
        self.liens_coupes: set[frozenset[int]] = set()
        self.hote_recus = 0
        self.hote_crc_ok = 0
        self.hote_ttl_refus = 0
        self.egress: list[Trame] = []
        self._ingress: list[bytes] = []
        self.temps: dict[str, float] = {}
        self._journal = hashlib.sha256()
        self._journal_n = 0
        self._derniere_trame: Trame | None = None

    def refuser_anneau(self, code: str) -> None:
        self.refus[code] = self.refus.get(code, 0) + 1

    def journaliser(self, octets: bytes) -> None:
        self._journal.update(struct.pack("<I", len(octets)))
        self._journal.update(octets)
        self._journal_n += 1

    def journal_sha256(self) -> str:
        return self._journal.hexdigest()

    def couper_lien(self, a: int, b: int) -> None:
        self.liens_coupes.add(frozenset((int(a), int(b))))

    def _recevoir_hote(self, octets: bytes) -> Trame:
        self.hote_recus += 1
        try:
            trame = decoder_trame(octets)
        except RefusRing as e:
            self.refuser_anneau(e.code)
            raise
        self.hote_crc_ok += 1
        if trame.ttl == 0:
            self.hote_ttl_refus += 1
            self.refuser_anneau("TTL_EPUISE")
            raise RefusRing("TTL_EPUISE")
        if trame.type != TYPE_EGRESS:
            self.refuser_anneau("TYPE_INCONNU")
            raise RefusRing("TYPE_INCONNU")
        self._derniere_trame = trame
        self.egress.append(trame)
        return trame

    def transmettre(self, src: int, octets: bytes) -> Trame:
        if len(octets) < ENTETE.size:
            self.refuser_anneau("TRAME_TRONQUEE")
            raise RefusRing("TRAME_TRONQUEE")
        dst = octets[6]  # magie 0..3, version 4, src 5, dst 6, type 7
        if dst not in NOEUDS_ANNEAU or dst == src:
            self.refuser_anneau("DESTINATION_INCONNUE")
            raise RefusRing("DESTINATION_INCONNUE")
        prev = int(src)
        cur = (prev + 1) % 5
        for _ in range(16):
            if frozenset((prev, cur)) in self.liens_coupes:
                self.compteurs["lien_coupe"] += 1
                self.refuser_anneau("LIEN_COUPE")
                raise RefusRing("LIEN_COUPE")
            self.compteurs["hops"] += 1
            self.compteurs["octets_transportes"] += len(octets)
            self.journaliser(octets)
            if cur == dst:
                self.compteurs["trames_livrees"] += 1
                if cur == 0:
                    return self._recevoir_hote(octets)
                return self.noeuds[cur].recevoir(octets)
            if cur == 0:
                try:
                    trame = decoder_trame(octets)
                except RefusRing as e:
                    self.refuser_anneau(e.code)
                    raise
                self.hote_crc_ok += 1
                if trame.ttl == 0:
                    self.refuser_anneau("TTL_EPUISE")
                    raise RefusRing("TTL_EPUISE")
                octets = trame_suivante(trame)
            else:
                octets = self.noeuds[cur].transiter(octets)
            self.compteurs["trames_transmises"] += 1
            prev, cur = cur, (cur + 1) % 5
        raise RefusRing("BOUCLE_RING")

    def envoyer_ingress(self, octets: bytes) -> Trame:
        self._ingress.append(bytes(octets))
        return self.transmettre(0, octets)

    def rejouer(self) -> tuple["Anneau", list[Trame]]:
        neuf = Anneau(self.profil)
        sorties = [neuf.envoyer_ingress(o) for o in self._ingress]
        return neuf, sorties


def total_refus(anneau: Anneau, code: str) -> int:
    n = anneau.refus.get(code, 0)
    for noeud in anneau.noeuds.values():
        n += noeud.refus.get(code, 0)
    return n


def resume_refus(anneau: Anneau) -> dict[str, int]:
    d = dict(anneau.refus)
    for noeud in anneau.noeuds.values():
        for code, n in noeud.refus.items():
            d[code] = d.get(code, 0) + n
    return dict(sorted(d.items()))


def crc_verifies(anneau: Anneau) -> int:
    return (anneau.hote_crc_ok
            + sum(n.crc_ok for n in anneau.noeuds.values()))


def resume_deterministe(anneau: Anneau,
                        payload_reference: bytes) -> dict:
    n1 = anneau.noeuds[1]
    n2 = anneau.noeuds[2]
    n3 = anneau.noeuds[3]
    n4 = anneau.noeuds[4]
    trame_egress = anneau.egress[-1] if anneau.egress else None
    payload_egress = trame_egress.payload if trame_egress else b""
    return {
        "charge_sortie": {
            "bit_exact_reference": payload_egress == payload_reference,
            "payload_sha256": sha256_octets(payload_egress),
        },
        "journal_ring_sha256": anneau.journal_sha256(),
        "journal_evenements": int(anneau._journal_n),
        "compteurs": {k: int(anneau.compteurs[k])
                      for k in sorted(anneau.compteurs)},
        "crc_verifies": int(crc_verifies(anneau)),
        "refus": resume_refus(anneau),
        "noeud1_ingress": n1.metriques,
        "noeud2_k1": n2.resultat,
        "noeud3_k2": n3.resultat,
        "noeud4_trace": {
            "trace_sha256": n4.trace_sha256,
            "rejeu_sha256": n4.rejeu_sha256,
            "sha_entree": n4.sha_entree,
            "sha_sortie": n4.sha_sortie,
        },
    }


def _petite_charge_codec() -> tuple[bytes, bytes]:
    """Petite charge réelle DRVF + liste-h via les codecs importés (négatifs)."""
    brut = encoder_drvf(1, 4, [(0, 0, 1.0, [(0, 3), (2, -2)])])
    w = np.array([[3.0, 0.0, -2.0, 0.0]], dtype=np.float32)
    bloc = encoder_matrice(w, axe=0, densite=0.0, seuil_hub=1.0,
                           valeurs="int8")
    return brut, bloc


def _capturer_refus(fn, code_attendu: str,
                    anneau: Anneau | None = None) -> dict:
    try:
        fn()
    except RefusRing as e:
        compte = total_refus(anneau, code_attendu) if anneau else 1
        return {
            "ok": e.code == code_attendu and compte >= 1,
            "refus_attendu": code_attendu,
            "refus_observe": e.code,
            "compte": int(compte),
        }
    return {
        "ok": False,
        "refus_attendu": code_attendu,
        "refus_observe": None,
        "compte": 0,
    }


def executer_controles_negatifs() -> dict:
    brut, bloc = _petite_charge_codec()
    res: dict[str, dict] = {}

    a = Anneau()
    a.couper_lien(0, 1)
    octets = encoder_trame(TYPE_DRVF, 0, 1, 0, brut)
    res["lien_coupe"] = _capturer_refus(
        lambda: a.envoyer_ingress(octets), "LIEN_COUPE", a)

    a = Anneau()
    octets = bytearray(encoder_trame(TYPE_DRVF, 0, 1, 0, brut))
    octets[-1] ^= 0x01
    res["crc_corrompu"] = _capturer_refus(
        lambda: a.transmettre(0, bytes(octets)), "CRC_INVALIDE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 1, 0, brut, version=9)
    res["version_inconnue"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "VERSION_INCONNUE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 1, 0, brut, ttl=0)
    res["ttl_zero"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "TTL_EPUISE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 4, 0, brut, ttl=2)
    res["ttl_expire_transit"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "TTL_EPUISE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 9, 0, b"x")
    res["destination_inconnue"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "DESTINATION_INCONNUE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 1, 0, brut)
    a.envoyer_ingress(octets)
    res["doublon"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "DOULON", a)

    a = Anneau()
    a.envoyer_ingress(encoder_trame(TYPE_DRVF, 0, 1, 1, brut))
    octets = encoder_trame(TYPE_DRVF, 0, 1, 0, brut)
    res["reordonnance"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "REORDONNANCE", a)

    a = Anneau()
    octets = encoder_trame(TYPE_DRVF, 0, 1, 5, b"ZZZZ....")
    res["codec_inconnu"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "CODEC_INCONNU", a)

    a = Anneau()
    faux_drvf = struct.pack("<4sHII", MAGIE_DRVF, 9, 0, 0)
    octets = encoder_trame(TYPE_DRVF, 0, 1, 6, faux_drvf)
    res["profil_inconnu"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "PROFIL_INCONNU", a)

    a = Anneau()
    octets = encoder_trame(99, 0, 1, 7, b"")
    res["type_inconnu"] = _capturer_refus(
        lambda: a.transmettre(0, octets), "TYPE_INCONNU", a)

    # Contrôle positif voisin : la petite charge liste-h valide passe.
    a = Anneau()
    try:
        t = a.envoyer_ingress(encoder_trame(TYPE_LISTE_H, 0, 2, 0, bloc))
        res["petite_charge_valide"] = {
            "ok": bool(t.type == TYPE_EGRESS and t.payload == bloc),
            "refus_attendu": None,
            "refus_observe": None,
            "compte": 0,
        }
    except RefusRing as e:
        res["petite_charge_valide"] = {
            "ok": False, "refus_attendu": None,
            "refus_observe": e.code, "compte": 0,
        }
    return res


def simuler(chemin_charge: str = CHARGE_DEFAUT,
            profil: str = PROFIL_DEFAUT) -> dict:
    if profil not in PROFILS_CONNUS:
        raise RefusRing("PROFIL_INCONNU")
    t_depart = time.process_time()
    chemin = pathlib.Path(chemin_charge)
    brut = chemin.read_bytes()
    sha_brut = sha256_octets(brut)
    t0 = time.process_time()
    if len(brut) < 6 or brut[:4] != MAGIE_DRVF:
        raise RefusRing("CODEC_INCONNU")
    n_layer, hidden, listes = decoder_drvf(brut)
    matrice_ref = matrice_depuis_listes(listes, hidden)
    t_chargement = time.process_time() - t0

    t0 = time.process_time()
    bloc_ref = encoder_matrice(matrice_ref, axe=0, densite=0.0,
                               seuil_hub=1.0, valeurs="int8")
    t_encodage = time.process_time() - t0
    t0 = time.process_time()
    matrice_decodee = decoder_matrice(bloc_ref)
    t_decodage = time.process_time() - t0
    sha_matrice_decodee = sha256_octets(
        np.ascontiguousarray(matrice_decodee, dtype="<f4").tobytes())

    # Référence de quantification (descriptive, hors porte).
    err = matrice_decodee.astype(np.float64) - matrice_ref.astype(np.float64)
    denom = float(np.sqrt(np.sum(matrice_ref.astype(np.float64) ** 2)))
    err_rms_rel = (float(np.sqrt(np.sum(err ** 2))) / denom) if denom else 0.0

    # Génération 1.
    octets_ingress = encoder_trame(TYPE_DRVF, 0, 1, 0, brut)
    a1 = Anneau(profil=profil)
    t0 = time.process_time()
    trame_egress = a1.envoyer_ingress(octets_ingress)
    t_simulation = time.process_time() - t0
    payload_egress = trame_egress.payload
    decode_egress = decoder_matrice(payload_egress)
    sha_decode_egress = sha256_octets(
        np.ascontiguousarray(decode_egress, dtype="<f4").tobytes())
    resume1 = resume_deterministe(a1, bloc_ref)
    sha_gen1 = sha_canonique(resume1)

    # Génération 2 indépendante.
    a2 = Anneau(profil=profil)
    a2.envoyer_ingress(octets_ingress)
    resume2 = resume_deterministe(a2, bloc_ref)
    sha_gen2 = sha_canonique(resume2)

    # Rejeu de la trace d'ingress enregistrée.
    a_rejeu, sorties_rejeu = a1.rejouer()
    trame_rejeu = sorties_rejeu[-1]
    resume_rejeu = resume_deterministe(a_rejeu, bloc_ref)
    sha_rejeu = sha_canonique(resume_rejeu)
    rejeu_payload_identique = (trame_rejeu.payload == payload_egress
                               and trame_rejeu.payload == bloc_ref)

    # Rejeu local SP-4 (trace enregistrée par le nœud 4).
    n4 = a1.noeuds[4]
    rejeu_local_sha = sha256_octets(n4.trace_payload or b"")
    rejeu_local_identique = (rejeu_local_sha == n4.trace_sha256
                             and n4.rejeu_sha256 == n4.trace_sha256)

    # Routage multi-hop positif (hôte -> SP-2 en passant par SP-1 transitaire).
    a_route = Anneau(profil=profil)
    _, petit_bloc = _petite_charge_codec()
    t_route = a_route.envoyer_ingress(
        encoder_trame(TYPE_LISTE_H, 0, 2, 0, petit_bloc))
    routage_multihop_ok = bool(
        t_route.payload == petit_bloc
        and a_route.noeuds[1].transit == 1
        and a_route.noeuds[1].recus == 0
        and a_route.noeuds[2].recus == 1
        and a_route.noeuds[2].dernier_ttl == TTL_DEFAUT - 1
        and a_route.compteurs["hops"] == 5
    )

    # Contrôles négatifs et invariants.
    negatifs = executer_controles_negatifs()
    negatifs_ok = all(v["ok"] for v in negatifs.values())

    n1 = a1.noeuds[1]
    n2 = a1.noeuds[2]
    n3 = a1.noeuds[3]
    payloads_etapes = {
        "ingress_brut": sha_brut,
        "sp1_sortie_liste_h": n1.metriques.get("sortie_sha256", ""),
        "sp2_entree": n2.sha_entree,
        "sp2_sortie": n2.sha_sortie,
        "sp3_entree": n3.sha_entree,
        "sp3_sortie": n3.sha_sortie,
        "sp4_entree": n4.sha_entree,
        "sp4_sortie": n4.sha_sortie,
        "egress_payload": sha256_octets(payload_egress),
    }
    sha_liste_h = sha256_octets(bloc_ref)
    chemin_liste_h_identique = all(
        payloads_etapes[k] == sha_liste_h
        for k in ("sp1_sortie_liste_h", "sp2_entree", "sp2_sortie",
                  "sp3_entree", "sp3_sortie", "sp4_entree", "sp4_sortie",
                  "egress_payload"))
    bit_exact_5_hops = bool(
        payload_egress == bloc_ref
        and sha_liste_h == sha256_octets(payload_egress)
        and chemin_liste_h_identique
        and sha_decode_egress == sha_matrice_decodee
    )
    aucun_refus_nominal = (not resume_refus(a1))
    crc_ok = (crc_verifies(a1) >= 5 and a1.hote_crc_ok == 1
              and all(a1.noeuds[i].crc_ok >= 1 for i in (1, 2, 3, 4)))
    compteurs_ok = (a1.compteurs["hops"] == 5
                    and a1.compteurs["trames_livrees"] == 5
                    and a1.compteurs["trames_transmises"] == 0
                    and all(a1.noeuds[i].recus == 1 for i in (1, 2, 3, 4))
                    and a1.hote_recus == 1)
    deux_generations = (sha_gen1 == sha_gen2)
    rejeu_identique = bool(rejeu_payload_identique
                           and sha_rejeu == sha_gen1
                           and resume_rejeu == resume1
                           and rejeu_local_identique)

    invariants = {
        "data_path_bit_exact_5_hops": bit_exact_5_hops,
        "chemin_payload_liste_h_identique": bool(chemin_liste_h_identique),
        "decode_egress_egal_reference": bool(
            sha_decode_egress == sha_matrice_decodee),
        "crc_verifie_chaque_hop": bool(crc_ok),
        "aucun_refus_nominal": bool(aucun_refus_nominal),
        "compteurs_coherents": bool(compteurs_ok),
        "routage_multihop_ok": bool(routage_multihop_ok),
        "deux_generations_meme_sha": bool(deux_generations),
        "rejeu_identique": bool(rejeu_identique),
        "controles_negatifs_ok": bool(negatifs_ok),
    }
    echecs = sorted(k for k, v in invariants.items() if not v)
    porte_ok = not echecs
    temps_total = time.process_time() - t_depart

    # Débit simulé descriptif : octets ayant traversé le ring (en-têtes inclus)
    # par seconde CPU de simulation ; et payload utile par seconde CPU.
    octets_transportes = int(a1.compteurs["octets_transportes"])
    debit_ring_mo_s = octets_transportes / 1e6 / max(t_simulation, 1e-9)
    debit_utile_mo_s = len(payload_egress) / 1e6 / max(t_simulation, 1e-9)
    debit_drvf_mo_s = len(brut) / 1e6 / max(t_simulation, 1e-9)

    resultat = {
        "schema": "drave.ring-p1-sim",
        "version": 1,
        "date": "2026-12-19",
        "ligne": "P1 / plan-4-fpga-40g etage 3 (bus)",
        "dispositif": {
            "ring": "anneau 5 noeuds : hote(0) + SP-1..SP-4, 5 hops nominaux",
            "roles": {
                "SP-1": "ingress + codec liste-h",
                "SP-2": "K1 L2 V14 + identite RSN",
                "SP-3": "K2 Bellman-Ford 14 + dispersion",
                "SP-4": "trace + rejeu + egress",
            },
            "trame": ("magie RNG1, version/src/dst/type u8, seq/len u32, "
                      "ttl/hop u8, crc32 u32, payload"),
            "ttl_defaut": TTL_DEFAUT,
            "crc": "zlib.crc32 sur en-tete immuable + payload",
            "codecs_importes": ["tools/flux_codec.py",
                                "tools/codec_listes.py",
                                "tools/rsn_codec.py"],
            "profil": profil,
        },
        "charge": {
            "chemin": str(chemin_charge),
            "sha256": sha_brut,
            "octets": int(len(brut)),
            "format": "DRVF v2",
            "n_layer": int(n_layer),
            "hidden": int(hidden),
            "n_listes": int(len(listes)),
            "n_actifs": int(sum(len(a) for *_, a in listes)),
            "densite": float(sum(len(a) for *_, a in listes)
                             / max(1, len(listes) * hidden)),
        },
        "codec_liste_h": {
            "octets_avant_drvf": int(len(brut)),
            "octets_avant_f32": int(matrice_ref.size * 4),
            "octets_apres_liste_h": int(len(bloc_ref)),
            "compression_vs_drvf": float(len(brut) / max(1, len(bloc_ref))),
            "compression_vs_f32": float((matrice_ref.size * 4)
                                        / max(1, len(bloc_ref))),
            "reduction_pourcent_vs_drvf": float(
                100.0 * (1.0 - len(bloc_ref) / max(1, len(brut)))),
            "sha256_liste_h": sha_liste_h,
            "sha256_matrice_decodee": sha_matrice_decodee,
            "erreur_quantification_rms_rel": err_rms_rel,
            "valeurs": "int8",
            "seuil_hub": 1.0,
        },
        "ring": {
            "hops_total": int(a1.compteurs["hops"]),
            "octets_transportes": octets_transportes,
            "trames_livrees": int(a1.compteurs["trames_livrees"]),
            "trames_transmises": int(a1.compteurs["trames_transmises"]),
            "crc_verifies": int(crc_verifies(a1)),
            "recus_par_noeud": {str(i): int(a1.noeuds[i].recus)
                                for i in (1, 2, 3, 4)},
            "transit_par_noeud": {str(i): int(a1.noeuds[i].transit)
                                  for i in (1, 2, 3, 4)},
            "refus_nominal": resume_refus(a1),
            "journal_sha256": a1.journal_sha256(),
            "payloads_etapes_sha256": payloads_etapes,
            "payload_egress_sha256": sha256_octets(payload_egress),
            "noeud2_k1_identite": n2.resultat,
            "noeud3_k2_dispersion": n3.resultat,
            "noeud4_trace_sha256": n4.trace_sha256,
            "noeud4_rejeu_sha256": n4.rejeu_sha256,
        },
        "determinisme": {
            "sha_gen1": sha_gen1,
            "sha_gen2": sha_gen2,
            "meme_sha": bool(deux_generations),
            "sha_rejeu": sha_rejeu,
            "rejeu_identique": bool(rejeu_identique),
            "rejeu_local_identique": bool(rejeu_local_identique),
        },
        "temps_cpu_s": {
            "chargement_drvf": float(t_chargement),
            "encodage_liste_h_reference": float(t_encodage),
            "decodage_liste_h_reference": float(t_decodage),
            "simulation_ring_5_hops": float(t_simulation),
            "encodage_noeud1": float(a1.temps.get("encodage_noeud1_cpu_s", 0.0)),
            "total_processus": float(temps_total),
        },
        "debit_simule": {
            "formule_ring": "octets_transportes / temps_cpu_simulation",
            "debit_ring_mo_s": float(debit_ring_mo_s),
            "formule_utile": "octets_payload_egress / temps_cpu_simulation",
            "debit_utile_liste_h_mo_s": float(debit_utile_mo_s),
            "debit_drvf_entree_mo_s": float(debit_drvf_mo_s),
            "descriptif": True,
        },
        "controles_negatifs": negatifs,
        "invariants": invariants,
        "porte": {"ok": bool(porte_ok), "code": 0 if porte_ok else 1,
                  "echecs": echecs},
    }
    return resultat


def _verifier_json_strict(objet: dict) -> None:
    texte = json.dumps(objet, ensure_ascii=False, allow_nan=False,
                       sort_keys=True, indent=2)
    json.loads(texte)


def afficher(res: dict) -> None:
    ch = res["charge"]
    co = res["codec_liste_h"]
    ri = res["ring"]
    de = res["determinisme"]
    te = res["temps_cpu_s"]
    db = res["debit_simule"]
    print(f"charge {ch['chemin']} · {ch['octets']} o · sha {ch['sha256'][:16]} "
          f"· {ch['n_listes']} listes × {ch['hidden']} · {ch['n_actifs']} actifs")
    print(f"codec liste-h {co['octets_avant_drvf']} -> "
          f"{co['octets_apres_liste_h']} o · ×{co['compression_vs_drvf']:.2f} "
          f"vs DRVF · ×{co['compression_vs_f32']:.2f} vs f32")
    print(f"ring · {ri['hops_total']} hops · {ri['trames_livrees']} livrees "
          f"· CRC {ri['crc_verifies']} · refus {ri['refus_nominal']}")
    print(f"determinisme · gen1 {de['sha_gen1'][:16]} · gen2 "
          f"{de['sha_gen2'][:16]} · meme={de['meme_sha']} · rejeu="
          f"{de['rejeu_identique']}")
    print(f"temps CPU · enc {te['encodage_liste_h_reference']:.4f}s · dec "
          f"{te['decodage_liste_h_reference']:.4f}s · sim "
          f"{te['simulation_ring_5_hops']:.4f}s")
    print(f"debit simule (descriptif) · ring {db['debit_ring_mo_s']:.1f} Mo/s "
          f"· utile {db['debit_utile_liste_h_mo_s']:.1f} Mo/s")
    neg = res["controles_negatifs"]
    print(f"controles negatifs · {sum(1 for v in neg.values() if v['ok'])}/"
          f"{len(neg)} OK")
    print(f"porte · {'OK' if res['porte']['ok'] else 'ECHEC'} "
          f"code={res['porte']['code']} echecs={res['porte']['echecs']}")


def principal(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--charge", default=CHARGE_DEFAUT)
    p.add_argument("--porte", action="store_true",
                   help="verifie tous les controles/invariants (code 0 si OK)")
    p.add_argument("--json", dest="json_out", default="")
    args = p.parse_args(argv)
    try:
        res = simuler(args.charge)
    except RefusRing as e:
        print(f"REFUS {e.code}: {e}", file=sys.stderr)
        return 1
    _verifier_json_strict(res)
    if args.json_out:
        chemin = pathlib.Path(args.json_out)
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(json.dumps(res, ensure_ascii=False, allow_nan=False,
                                     sort_keys=True, indent=2) + "\n",
                          encoding="utf-8")
    afficher(res)
    if args.porte:
        return 0 if res["porte"]["code"] == 0 else 1
    return 0


if __name__ == "__main__":
    sys.exit(principal())
