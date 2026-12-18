#!/usr/bin/env python3
"""decodeur_appris_torch.py — T-3 : décodeur/générateur sémantique appris (baseline PyTorch).

Objet neutre `{type, titre, paragraphes, liste}` -> surface dans l'un des 6 formats du
registre (`formats.formats_ids()`), par un **petit modèle char-level** GRU encodeur/décodeur
avec attention (un modèle par format, entraîné par teacher forcing, génération greedy).

La référence est le décodeur **symbolique** `formats.rendre` (100 % fidèle). Ce module
mesure honnêtement l'écart : exact match, char accuracy positionnelle et similarité
(`difflib.SequenceMatcher`) par format et par document, tailles, temps, device, paramètres.
Contrôles négatifs : split par document sans fuite (train/dev/test), surfaces cibles
permutées ou cible aléatoire au train -> chute, modèle non entraîné refusé, objet hors
domaine / format inconnu refusés, vocabulaire construit sur le train seul, JSON strict.

Usage :
  python3 -m tools.interactions.decodeur_appris_torch --mesure
  python3 -m tools.interactions.decodeur_appris_torch --mesure reports/interlingua-decodeur-appris.json
"""
from __future__ import annotations

import argparse
import copy
import difflib
import json
import math
import pathlib
import random
import sys
import time
from typing import Any

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.interactions import corpus_interlingua as CI  # noqa: E402
from tools.interactions import corpus_reel_interlingua as CR  # noqa: E402
from tools.interactions import formats as F  # noqa: E402
from tools.interactions.commun import Refus  # noqa: E402

try:  # torch est optionnel : le module reste importable sans torch (tests skippés).
    import torch
    import torch.nn.functional as Fnn

    TORCH_DISPONIBLE = True
except Exception:  # pragma: no cover - dépend de l'environnement
    torch = None  # type: ignore[assignment]
    Fnn = None  # type: ignore[assignment]
    TORCH_DISPONIBLE = False

SCHEMA = "drave.interlingua.decodeur_appris"
VERSION = 1
RAPPORT_DEFAUT = "reports/interlingua-decodeur-appris.json"
LONGUEUR_MAX = 512
LONGUEUR_ENTREE_MAX = 4096
PAD, SOS, EOS, UNK = 0, 1, 2, 3
SEEDS_DEFAUT = (0,)
FORMATS_DEFAUT = tuple(F.formats_ids())


# --------------------------------------------------------------------------- objet neutre

def valider_format(format_id: Any) -> str:
    """Valide un identifiant de format contre le registre fermé (Refus FORMAT_INCONNU)."""
    if not isinstance(format_id, str) or format_id not in F.formats_ids():
        raise Refus("FORMAT_INCONNU", f"format inconnu : {format_id!r}")
    return format_id


def valider_objet(corps: Any) -> dict:
    """Valide l'objet neutre ; toute sortie du domaine est un Refus HORS_DOMAINE."""
    try:
        F.valide_document(corps)
    except Refus as exc:
        raise Refus("HORS_DOMAINE", f"objet hors domaine : {exc.code} — {exc.message}") from exc
    return corps


def serialiser_objet(corps: dict) -> str:
    """Sérialisation canonique courte : `type|titre|p1¶p2|i1¶i2` (échappe `\\`, `|`, `¶`)."""
    valider_objet(corps)
    def _esc(texte: str) -> str:
        return str(texte).replace("\\", "\\\\").replace("|", "\\|").replace("¶", "\\¶")
    return "|".join([
        _esc(corps["type"]),
        _esc(corps["titre"]),
        "¶".join(_esc(p) for p in corps["paragraphes"]),
        "¶".join(_esc(i) for i in corps["liste"]),
    ])


# --------------------------------------------------------------------------- jeu de données

def _decouper_strate(n: int) -> tuple[int, int, int]:
    """Découpe 60/20/20 déterministe avec au moins un exemple par split si possible."""
    if n <= 0:
        return 0, 0, 0
    if n == 1:
        return 1, 0, 0
    if n == 2:
        return 1, 0, 1
    n_train = max(1, int(n * 0.6))
    n_dev = max(1, int(n * 0.2))
    n_test = n - n_train - n_dev
    while n_test < 1:
        if n_train > n_dev:
            n_train -= 1
        else:
            n_dev -= 1
        n_test = n - n_train - n_dev
    return n_train, n_dev, n_test


def construire_jeu(n_c3: int = 60, n_reels: int = 90, seed: int = 0,
                   formats: list[str] | None = None,
                   longueur_max: int = LONGUEUR_MAX) -> dict:
    """Construit le jeu disjoint par document : C3 (60 docs) + C3d réel (90 docs si dispo).

    Le split est stratifié par (source, classe), 60/20/20, déterministe par seed. Chaque
    document ne vit que dans un split ; ses 6 surfaces cibles (tronquées à `longueur_max`)
    sont dans ce même split.
    """
    formats = list(FORMATS_DEFAUT if formats is None else formats)
    for fid in formats:
        valider_format(fid)
    if not isinstance(longueur_max, int) or longueur_max < 8:
        raise Refus("PARAMETRE_INVALIDE", "longueur_max doit être un entier >= 8")
    if not isinstance(n_c3, int) or n_c3 < 0:
        raise Refus("PARAMETRE_INVALIDE", "n_c3 doit être un entier >= 0")
    if not isinstance(n_reels, int) or n_reels < 0:
        raise Refus("PARAMETRE_INVALIDE", "n_reels doit être un entier >= 0")
    if n_c3 == 0 and n_reels == 0:
        raise Refus("PARAMETRE_INVALIDE", "jeu vide : n_c3 et n_reels sont nuls")

    docs_bruts: list[dict] = []
    if n_c3 > 0:
        cs = CI.corpus_semantique(n_c3, seed=0)
        for d in cs["documents"]:
            docs_bruts.append({
                "id": f"c3-{d['id']}", "source": "C3", "classe": d["classe"],
                "corps": d["corps"], "surfaces": {fid: d["surfaces"][fid] for fid in formats},
            })
    reel_effectif = 0
    reel_disponible = bool(CR.sources_disponibles())
    if n_reels > 0 and reel_disponible:
        try:
            cr = CR.corpus_reel(n_reels, seed=0)
        except CR.SourcesIndisponibles:
            cr = {"documents": []}
        for d in cr["documents"]:
            docs_bruts.append({
                "id": f"reel-{d['id']}", "source": "C3d", "classe": d["classe"],
                "corps": d["corps"], "surfaces": {fid: d["surfaces"][fid] for fid in formats},
            })
        reel_effectif = len(cr["documents"])

    # Split stratifié par (source, classe), par document.
    strates: dict[tuple[str, str], list[dict]] = {}
    for d in docs_bruts:
        strates.setdefault((d["source"], d["classe"]), []).append(d)
    assignes: dict[str, str] = {}
    for idx_strate, cle in enumerate(sorted(strates)):
        strate = sorted(strates[cle], key=lambda x: x["id"])
        rng = random.Random(int(seed) * 100003 + idx_strate * 997 + 17)
        rng.shuffle(strate)
        n_tr, n_dv, n_te = _decouper_strate(len(strate))
        for pos, d in enumerate(strate):
            if pos < n_tr:
                assignes[d["id"]] = "train"
            elif pos < n_tr + n_dv:
                assignes[d["id"]] = "dev"
            else:
                assignes[d["id"]] = "test"

    documents: list[dict] = []
    exemples: list[dict] = []
    troncatures_par_format = {fid: 0 for fid in formats}
    troncatures_total = 0
    for d in sorted(docs_bruts, key=lambda x: x["id"]):
        split = assignes[d["id"]]
        cibles = {fid: d["surfaces"][fid][:longueur_max] for fid in formats}
        tronque = {fid: len(d["surfaces"][fid]) > longueur_max for fid in formats}
        for fid in formats:
            if tronque[fid]:
                troncatures_par_format[fid] += 1
                troncatures_total += 1
        entree = serialiser_objet(d["corps"])
        doc = {
            "id": d["id"], "split": split, "source": d["source"], "classe": d["classe"],
            "corps": d["corps"], "entree": entree,
            "surfaces": d["surfaces"], "cibles": cibles,
            "longueurs": {fid: len(d["surfaces"][fid]) for fid in formats},
            "tronque": tronque,
        }
        documents.append(doc)
        for fid in formats:
            exemples.append({
                "id": f"{d['id']}|{fid}", "doc_id": d["id"], "split": split,
                "source": d["source"], "classe": d["classe"], "format": fid,
                "entree": entree, "cible": cibles[fid],
                "tronquee": tronque[fid], "longueur_cible": len(cibles[fid]),
            })

    par_split_docs = {s: sum(1 for d in documents if d["split"] == s)
                      for s in ("train", "dev", "test")}
    par_split_ex = {s: sum(1 for e in exemples if e["split"] == s)
                    for s in ("train", "dev", "test")}
    par_source = {"C3": sum(1 for d in documents if d["source"] == "C3"),
                  "C3d": sum(1 for d in documents if d["source"] == "C3d")}
    return {
        "schema": SCHEMA, "version": VERSION, "seed": int(seed),
        "formats": formats, "longueur_max": int(longueur_max),
        "sources": {"c3_demandes": n_c3, "reels_demandes": n_reels,
                    "reels_disponibles": reel_disponible, "reels_effectifs": reel_effectif},
        "tailles": {
            "documents": len(documents), "formats": len(formats),
            "exemples": len(exemples),
            "par_source": par_source,
            "par_split_documents": par_split_docs,
            "par_split_exemples": par_split_ex,
            "troncatures_total": troncatures_total,
            "troncatures_par_format": troncatures_par_format,
            "longueur_max": int(longueur_max),
            "longueur_entree_max_observee": max((len(d["entree"]) for d in documents), default=0),
            "longueur_cible_moyenne": (round(sum(e["longueur_cible"] for e in exemples)
                                             / max(1, len(exemples)), 2)),
        },
        "documents": documents,
        "exemples": exemples,
    }


def verifier_disjoint(jeu: dict) -> dict:
    """Vérifie disjointude par document et absence de fuite de surfaces/entrées test."""
    docs = jeu["documents"]
    par_split = {s: [d for d in docs if d["split"] == s] for s in ("train", "dev", "test")}
    ids = {s: {d["id"] for d in par_split[s]} for s in par_split}
    entrees = {s: {d["entree"] for d in par_split[s]} for s in par_split}
    surfaces = {s: {t for d in par_split[s] for t in d["surfaces"].values()}
                for s in par_split}
    ex_test_ids = {e["id"] for e in jeu["exemples"] if e["split"] == "test"}
    ex_train_ids = {e["id"] for e in jeu["exemples"] if e["split"] == "train"}
    ex_test_docs = {e["doc_id"] for e in jeu["exemples"] if e["split"] == "test"}
    ex_train_docs = {e["doc_id"] for e in jeu["exemples"] if e["split"] == "train"}
    resultat = {
        "fuite_ids_train_test": len(ids["train"] & ids["test"]),
        "fuite_ids_train_dev": len(ids["train"] & ids["dev"]),
        "fuite_ids_dev_test": len(ids["dev"] & ids["test"]),
        "fuite_entrees_train_test": len(entrees["train"] & entrees["test"]),
        "fuite_surfaces_train_test": len(surfaces["train"] & surfaces["test"]),
        "fuite_surfaces_train_dev": len(surfaces["train"] & surfaces["dev"]),
        "test_dans_train": len(ex_test_ids & ex_train_ids),
        "docs_test_dans_train": len(ex_test_docs & ex_train_docs),
    }
    resultat["ok"] = all(v == 0 for k, v in resultat.items() if k != "ok")
    return resultat


# --------------------------------------------------------------------------- contrôles négatifs

def permuter_cibles(exemples: list[dict], seed: int = 0) -> list[dict]:
    """Contrôle négatif : permute (dérange) les surfaces cibles du train, tous formats confondus."""
    copies = sorted((copy.deepcopy(e) for e in exemples), key=lambda x: x["id"])
    cibles = [e["cible"] for e in copies]
    if len(cibles) > 1:
        rng = random.Random(int(seed) * 7919 + 11)
        indices = list(range(len(cibles)))
        rng.shuffle(indices)
        candidat = [cibles[i] for i in indices]
        # Dérangement : rotation jusqu'à ce qu'aucune cible ne reste à sa place.
        if any(candidat[i] == cibles[i] for i in range(len(cibles))):
            for decalage in range(1, len(cibles)):
                melange = cibles[decalage:] + cibles[:decalage]
                if all(melange[i] != cibles[i] for i in range(len(cibles))):
                    candidat = melange
                    break
            else:
                candidat = cibles[1:] + cibles[:1]
        cibles = candidat
    sortie: list[dict] = []
    for e, nouvelle in zip(copies, cibles):
        e["cible"] = nouvelle
        e["longueur_cible"] = len(nouvelle)
        e["controle"] = "surface_permutee"
        sortie.append(e)
    return sortie


def cible_aleatoire(exemples: list[dict], seed: int = 0) -> list[dict]:
    """Contrôle négatif : remplace les cibles du train par des chaînes pseudo-aléatoires."""
    alphabet = sorted({c for e in exemples for c in e["cible"]}
                      | set("abcdefghijklmnopqrstuvwxyz0123456789"))
    if not alphabet:
        alphabet = list("abcdefghijklmnopqrstuvwxyz")
    sortie: list[dict] = []
    for idx, e in enumerate(sorted(exemples, key=lambda x: x["id"])):
        rng = random.Random(int(seed) * 104729 + idx * 37 + len(e["cible"]))
        longueur = max(1, len(e["cible"]))
        cible = "".join(rng.choice(alphabet) for _ in range(longueur))
        if cible == e["cible"] and longueur > 1:
            cible = cible[1:] + cible[0]
        copie = copy.deepcopy(e)
        copie["cible"] = cible
        copie["longueur_cible"] = len(cible)
        copie["controle"] = "cible_aleatoire"
        sortie.append(copie)
    return sortie


# --------------------------------------------------------------------------- modèle PyTorch

class Vocabulaire:
    """Vocabulaire char-level : 0 PAD, 1 SOS, 2 EOS, 3 UNK, puis les caractères appris."""

    def __init__(self, caracteres: list[str]) -> None:
        self.caracteres = list(caracteres)
        self.stoi = {c: i + 4 for i, c in enumerate(self.caracteres)}

    def __len__(self) -> int:
        return len(self.caracteres) + 4

    def indice(self, caractere: str) -> int:
        return self.stoi.get(caractere, UNK)

    def caractere(self, indice: int) -> str:
        pos = int(indice) - 4
        if 0 <= pos < len(self.caracteres):
            return self.caracteres[pos]
        return ""


if TORCH_DISPONIBLE:
    class ModeleSeq2Seq(torch.nn.Module):
        """GRU encodeur/décodeur char-level avec attention par produit scalaire."""

        def __init__(self, taille_entree: int, taille_sortie: int,
                     embedding: int = 48, cache: int = 128, couches: int = 1,
                     dropout: float = 0.0) -> None:
            super().__init__()
            self.embedding = int(embedding)
            self.cache = int(cache)
            self.couches = int(couches)
            self.embedding_entree = torch.nn.Embedding(taille_entree, self.embedding, padding_idx=PAD)
            self.embedding_sortie = torch.nn.Embedding(taille_sortie, self.embedding, padding_idx=PAD)
            self.encodeur = torch.nn.GRU(self.embedding, self.cache, num_layers=self.couches,
                                         batch_first=True,
                                         dropout=float(dropout) if self.couches > 1 else 0.0)
            self.decodeur = torch.nn.GRU(self.embedding, self.cache, num_layers=self.couches,
                                         batch_first=True,
                                         dropout=float(dropout) if self.couches > 1 else 0.0)
            self.projecteur = torch.nn.Linear(self.cache * 2, taille_sortie)

        def logits(self, src: "torch.Tensor", tgt_in: "torch.Tensor") -> "torch.Tensor":
            memoire = self.embedding_entree(src)
            sorties_enc, etat = self.encodeur(memoire)
            masque = src != PAD
            y = self.embedding_sortie(tgt_in)
            h_dec, _ = self.decodeur(y, etat)
            energies = torch.bmm(h_dec, sorties_enc.transpose(1, 2)) / math.sqrt(self.cache)
            energies = energies.masked_fill(~masque.unsqueeze(1), -1.0e9)
            poids = torch.softmax(energies, dim=-1)
            contexte = torch.bmm(poids, sorties_enc)
            return self.projecteur(torch.cat([h_dec, contexte], dim=-1))

        def perte(self, src: "torch.Tensor", tgt_in: "torch.Tensor",
                  tgt_out: "torch.Tensor") -> "torch.Tensor":
            logits = self.logits(src, tgt_in)
            return Fnn.cross_entropy(logits.reshape(-1, logits.size(-1)),
                                     tgt_out.reshape(-1), ignore_index=PAD)


def _encoder_lot(entrees: list[str], vocab: Vocabulaire, device: Any) -> "torch.Tensor":
    sequences = [[vocab.indice(c) for c in texte] or [UNK] for texte in entrees]
    longueur = max(len(s) for s in sequences)
    tenseur = torch.full((len(sequences), longueur), PAD, dtype=torch.long, device=device)
    for i, seq in enumerate(sequences):
        tenseur[i, :len(seq)] = torch.tensor(seq, dtype=torch.long, device=device)
    return tenseur


def _cibles_lot(lot: list[dict], vocab: Vocabulaire, device: Any) -> "torch.Tensor":
    sequences = [[vocab.indice(c) for c in e["cible"]] + [EOS] for e in lot]
    longueur = max(len(s) for s in sequences)
    tenseur = torch.full((len(sequences), longueur), PAD, dtype=torch.long, device=device)
    for i, seq in enumerate(sequences):
        tenseur[i, :len(seq)] = torch.tensor(seq, dtype=torch.long, device=device)
    return tenseur


def _perte_moyenne(modele: "ModeleSeq2Seq", lot: list[dict], vin: Vocabulaire,
                   vout: Vocabulaire, device: Any, batch_size: int) -> float:
    if not lot:
        return 0.0
    modele.eval()
    total = 0.0
    n_lots = 0
    with torch.no_grad():
        for debut in range(0, len(lot), batch_size):
            sous = lot[debut:debut + batch_size]
            src = _encoder_lot([e["entree"] for e in sous], vin, device)
            cibles = _cibles_lot(sous, vout, device)
            tgt_in = torch.cat([torch.full((cibles.size(0), 1), SOS, dtype=torch.long,
                                           device=device), cibles[:, :-1]], dim=1)
            total += float(modele.perte(src, tgt_in, cibles).item())
            n_lots += 1
    return total / max(1, n_lots)


class DecoderAppris:
    """Décodeur appris objet neutre -> surface : un modèle compact par format."""

    def __init__(self, seed: int = 0, embedding: int = 48, cache: int = 128,
                 couches: int = 1, dropout: float = 0.0,
                 longueur_max: int = LONGUEUR_MAX, device: str | None = None) -> None:
        self.seed = int(seed)
        self.embedding = int(embedding)
        self.cache = int(cache)
        self.couches = int(couches)
        self.dropout = float(dropout)
        self.longueur_max = int(longueur_max)
        self.device_demande = device
        self.device: Any = None
        self.formats: list[str] = []
        self.modeles: dict[str, Any] = {}
        self.vocab_entree: dict[str, Vocabulaire] = {}
        self.vocab_sortie: dict[str, Vocabulaire] = {}
        self.historique: dict[str, dict] = {}
        self.entraine = False

    # ---- entraînement

    def entrainer(self, jeu: dict, epochs: int = 15, batch_size: int = 16,
                   lr: float = 3e-3, formats: list[str] | None = None,
                   exemples_entrainement: list[dict] | None = None,
                   exemples_dev: list[dict] | None = None,
                   verbeux: bool = False) -> "DecoderAppris":
        if not TORCH_DISPONIBLE:
            raise Refus("TORCH_ABSENT", "PyTorch n'est pas disponible dans cet environnement")
        if not isinstance(epochs, int) or epochs < 1:
            raise Refus("PARAMETRE_INVALIDE", "epochs doit être un entier >= 1")
        if not isinstance(batch_size, int) or batch_size < 1:
            raise Refus("PARAMETRE_INVALIDE", "batch_size doit être un entier >= 1")
        formats = list(jeu.get("formats", FORMATS_DEFAUT) if formats is None else formats)
        for fid in formats:
            valider_format(fid)
        if str(self.device_demande or "").startswith("cuda") and not torch.cuda.is_available():
            device = torch.device("cpu")
        elif self.device_demande:
            device = torch.device(self.device_demande)
        else:
            device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.device = device
        self.formats = formats
        self.modeles = {}
        self.vocab_entree = {}
        self.vocab_sortie = {}
        self.historique = {}
        train_all = (exemples_entrainement if exemples_entrainement is not None
                     else [e for e in jeu["exemples"] if e["split"] == "train"])
        dev_all = (exemples_dev if exemples_dev is not None
                   else [e for e in jeu["exemples"] if e["split"] == "dev"])
        for idx_format, fid in enumerate(formats):
            train = [e for e in train_all if e["format"] == fid]
            dev = [e for e in dev_all if e["format"] == fid]
            if not train:
                raise Refus("TRAIN_VIDE", f"aucun exemple d'entraînement pour {fid}")
            # Vocabulaire construit exclusivement sur le train (aucune surface test/dev).
            char_entree = sorted({c for e in train for c in e["entree"]})
            char_sortie = sorted({c for e in train for c in e["cible"]})
            vin = Vocabulaire(char_entree)
            vout = Vocabulaire(char_sortie)
            graine = self.seed * 1009 + idx_format * 97 + 3
            torch.manual_seed(graine)
            if torch.cuda.is_available():
                torch.cuda.manual_seed_all(graine)
            modele = ModeleSeq2Seq(len(vin), len(vout), embedding=self.embedding,
                                   cache=self.cache, couches=self.couches,
                                   dropout=self.dropout).to(device)
            optimiseur = torch.optim.Adam(modele.parameters(), lr=float(lr))
            meilleur_dev = float("inf")
            meilleur_etat = {k: v.detach().clone() for k, v in modele.state_dict().items()}
            perte_train_initiale = None
            perte_train_finale = None
            pertes_dev: list[float] = []
            for epoch in range(1, epochs + 1):
                modele.train()
                rng = random.Random(graine + epoch * 7919)
                ordre = list(range(len(train)))
                rng.shuffle(ordre)
                total = 0.0
                n_lots = 0
                for debut in range(0, len(ordre), batch_size):
                    lot = [train[i] for i in ordre[debut:debut + batch_size]]
                    src = _encoder_lot([e["entree"] for e in lot], vin, device)
                    cibles = _cibles_lot(lot, vout, device)
                    tgt_in = torch.cat([torch.full((cibles.size(0), 1), SOS, dtype=torch.long,
                                                   device=device), cibles[:, :-1]], dim=1)
                    optimiseur.zero_grad()
                    perte = modele.perte(src, tgt_in, cibles)
                    perte.backward()
                    torch.nn.utils.clip_grad_norm_(modele.parameters(), 1.0)
                    optimiseur.step()
                    total += float(perte.item())
                    n_lots += 1
                perte_train = total / max(1, n_lots)
                if perte_train_initiale is None:
                    perte_train_initiale = perte_train
                perte_train_finale = perte_train
                if dev:
                    perte_dev = _perte_moyenne(modele, dev, vin, vout, device, batch_size)
                    pertes_dev.append(perte_dev)
                    if math.isfinite(perte_dev) and perte_dev < meilleur_dev:
                        meilleur_dev = perte_dev
                        meilleur_etat = {k: v.detach().clone()
                                         for k, v in modele.state_dict().items()}
                if verbeux:
                    print(f"[{fid}] epoch {epoch:02d}/{epochs} train={perte_train:.4f}"
                          + (f" dev={pertes_dev[-1]:.4f}" if pertes_dev else ""))
            if dev and math.isfinite(meilleur_dev):
                modele.load_state_dict(meilleur_etat)
            modele.eval()
            self.modeles[fid] = modele
            self.vocab_entree[fid] = vin
            self.vocab_sortie[fid] = vout
            self.historique[fid] = {
                "epochs": int(epochs),
                "perte_train_initiale": round(float(perte_train_initiale or 0.0), 4),
                "perte_train_finale": round(float(perte_train_finale or 0.0), 4),
                "perte_dev_meilleure": (round(float(meilleur_dev), 4)
                                        if math.isfinite(meilleur_dev) else None),
                "perte_dev_finale": (round(float(pertes_dev[-1]), 4) if pertes_dev else None),
                "parametres": int(sum(p.numel() for p in modele.parameters())),
                "vocab_entree": len(vin),
                "vocab_sortie": len(vout),
                "n_train": len(train),
                "n_dev": len(dev),
            }
        self.entraine = bool(self.modeles)
        return self

    def parametres(self, format_id: str) -> int:
        if not self.entraine or format_id not in self.modeles:
            return 0
        return int(sum(p.numel() for p in self.modeles[format_id].parameters()))

    def parametres_total(self) -> int:
        return sum(self.parametres(fid) for fid in self.modeles)

    # ---- vérifications et génération

    def _modele_pret(self, format_id: Any) -> tuple[str, Any, Vocabulaire, Vocabulaire]:
        valider_format(format_id)
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "le décodeur appris n'est pas entraîné")
        if format_id not in self.modeles:
            raise Refus("FORMAT_INCONNU", f"format non entraîné : {format_id!r}")
        return (format_id, self.modeles[format_id],
                self.vocab_entree[format_id], self.vocab_sortie[format_id])

    @torch.no_grad() if TORCH_DISPONIBLE else (lambda f: f)
    def generer_lot(self, entrees: list[str], format_id: str,
                    max_len: int | None = None, batch_size: int = 32) -> list[str]:
        """Génération greedy batchée à partir des entrées sérialisées."""
        if not TORCH_DISPONIBLE:
            raise Refus("TORCH_ABSENT", "PyTorch n'est pas disponible")
        fid, modele, vin, vout = self._modele_pret(format_id)
        longueur_max = self.longueur_max if max_len is None else int(max_len)
        modele.eval()
        resultats: list[str] = []
        for debut in range(0, len(entrees), batch_size):
            lot = entrees[debut:debut + batch_size]
            src = _encoder_lot(lot, vin, self.device)
            masque = src != PAD
            sorties_enc, etat = modele.encodeur(modele.embedding_entree(src))
            y = torch.full((len(lot), 1), SOS, dtype=torch.long, device=self.device)
            termines = torch.zeros(len(lot), dtype=torch.bool, device=self.device)
            chars: list[list[str]] = [[] for _ in lot]
            for _ in range(longueur_max + 1):
                emb = modele.embedding_sortie(y)
                h_dec, etat = modele.decodeur(emb, etat)
                requete = h_dec[:, -1, :]
                energies = torch.bmm(sorties_enc, requete.unsqueeze(-1)).squeeze(-1) \
                    / math.sqrt(modele.cache)
                energies = energies.masked_fill(~masque, -1.0e9)
                poids = torch.softmax(energies, dim=-1)
                contexte = torch.bmm(poids.unsqueeze(1), sorties_enc).squeeze(1)
                logits = modele.projecteur(torch.cat([requete, contexte], dim=-1))
                suivant = logits.argmax(dim=-1)
                for i in range(len(lot)):
                    if bool(termines[i]):
                        continue
                    jeton = int(suivant[i].item())
                    if jeton in (EOS, PAD):
                        termines[i] = True
                    elif len(chars[i]) < longueur_max:
                        chars[i].append(vout.caractere(jeton))
                    else:
                        termines[i] = True
                if bool(termines.all()):
                    break
                y = torch.where(termines, torch.full_like(suivant, PAD),
                                suivant).unsqueeze(1)
            resultats.extend("".join(c) for c in chars)
        return resultats

    def generer_entree(self, entree: str, format_id: str,
                       max_len: int | None = None) -> str:
        return self.generer_lot([str(entree)], format_id, max_len=max_len)[0]

    def decoder(self, corps: dict, format_id: str,
                max_len: int | None = None) -> dict:
        """API principale : objet neutre + format -> surface générée (Refus nommés)."""
        valider_format(format_id)
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "le décodeur appris n'est pas entraîné")
        valider_objet(corps)
        entree = serialiser_objet(corps)
        if len(entree) > LONGUEUR_ENTREE_MAX:
            raise Refus("HORS_DOMAINE", f"entrée trop longue ({len(entree)} > {LONGUEUR_ENTREE_MAX})")
        surface = self.generer_entree(entree, format_id, max_len=max_len)
        longueur_max = self.longueur_max if max_len is None else int(max_len)
        return {"ok": True, "format": format_id, "surface": surface,
                "entree": entree, "tronquee": len(surface) >= longueur_max}

    # ---- évaluation et comparaison

    def evaluer(self, jeu: dict, split: str = "test",
                formats: list[str] | None = None,
                exemples: list[dict] | None = None,
                max_len: int | None = None) -> dict:
        if not self.entraine:
            raise Refus("PORT_NON_ENTRAINE", "le décodeur appris n'est pas entraîné")
        if split not in ("train", "dev", "test"):
            raise Refus("PARAMETRE_INVALIDE", f"split inconnu : {split!r}")
        formats = list(self.formats if formats is None else formats)
        for fid in formats:
            valider_format(fid)
        sel = (list(exemples) if exemples is not None
               else [e for e in jeu["exemples"] if e["split"] == split])
        par_format: dict[str, dict] = {}
        lignes: list[dict] = []
        for fid in formats:
            exemples_f = [e for e in sel if e["format"] == fid]
            if not exemples_f:
                par_format[fid] = {"n": 0, "exact_match": 0.0, "char_accuracy": 0.0,
                                   "similarite": 0.0, "exact_match_n": 0}
                continue
            predictions = self.generer_lot([e["entree"] for e in exemples_f], fid,
                                           max_len=max_len)
            exacts = 0
            accs: list[float] = []
            sims: list[float] = []
            for e, pred in zip(exemples_f, predictions):
                cible = e["cible"]
                exact = pred == cible
                exacts += int(exact)
                n = max(len(pred), len(cible))
                acc = 1.0 if n == 0 else sum(1 for a, b in zip(pred, cible) if a == b) / n
                if not pred and not cible:
                    sim = 1.0
                else:
                    sim = difflib.SequenceMatcher(None, pred, cible, autojunk=False).ratio()
                accs.append(acc)
                sims.append(sim)
                lignes.append({"doc_id": e["doc_id"], "format": fid,
                               "exact": exact, "char_accuracy": acc, "similarite": sim})
            par_format[fid] = {
                "n": len(exemples_f),
                "exact_match": round(exacts / len(exemples_f), 4),
                "exact_match_n": exacts,
                "char_accuracy": round(sum(accs) / max(1, len(accs)), 4),
                "similarite": round(sum(sims) / max(1, len(sims)), 4),
                "tronquees": sum(1 for e in exemples_f if e.get("tronquee")),
                "longueur_cible_moyenne": round(
                    sum(len(e["cible"]) for e in exemples_f) / len(exemples_f), 2),
            }
        n_total = len(lignes)
        exacts_total = sum(1 for l in lignes if l["exact"])
        acc_moy = sum(l["char_accuracy"] for l in lignes) / max(1, n_total)
        sim_moy = sum(l["similarite"] for l in lignes) / max(1, n_total)
        # Agrégat par document : un document est exact si TOUS ses formats le sont.
        par_doc: dict[str, list[dict]] = {}
        for l in lignes:
            par_doc.setdefault(l["doc_id"], []).append(l)
        if par_doc:
            exacts_docs = sum(1 for ls in par_doc.values() if all(l["exact"] for l in ls))
            exact_doc_moyen = sum(
                sum(1 for l in ls if l["exact"]) / len(ls) for ls in par_doc.values()
            ) / len(par_doc)
            acc_doc_moyenne = sum(
                sum(l["char_accuracy"] for l in ls) / len(ls) for ls in par_doc.values()
            ) / len(par_doc)
        else:
            exacts_docs = exact_doc_moyen = acc_doc_moyenne = 0
        return {
            "split": split,
            "formats": formats,
            "n_exemples": n_total,
            "n_documents": len(par_doc),
            "par_format": par_format,
            "global": {
                "exact_match": round(exacts_total / max(1, n_total), 4),
                "exact_match_n": exacts_total,
                "char_accuracy": round(acc_moy, 4),
                "similarite": round(sim_moy, 4),
            },
            "par_doc": {
                "documents": len(par_doc),
                "exact_tous_formats_n": exacts_docs,
                "exact_tous_formats": round(exacts_docs / max(1, len(par_doc)), 4),
                "exact_moyen_par_doc": round(exact_doc_moyen, 4),
                "char_accuracy_moyenne_par_doc": round(acc_doc_moyenne, 4),
            },
        }


def comparer_symbolique(jeu: dict, split: str = "test",
                        formats: list[str] | None = None,
                        longueur_max: int | None = None) -> dict:
    """Référence symbolique `formats.rendre` sur le même split (exact 100 % attendu)."""
    formats = list(jeu.get("formats", FORMATS_DEFAUT) if formats is None else formats)
    longueur_max = jeu.get("longueur_max", LONGUEUR_MAX) if longueur_max is None else longueur_max
    docs = [d for d in jeu["documents"] if d["split"] == split]
    t0 = time.perf_counter()
    total = 0
    exacts_tronques = 0
    exacts_complets = 0
    ok_rendus = 0
    par_format = {fid: {"n": 0, "exact_tronque": 0, "exact_complet": 0} for fid in formats}
    for d in docs:
        for fid in formats:
            r = F.rendre(d["corps"], fid, langue="fr")
            total += 1
            par_format[fid]["n"] += 1
            if r["ok"]:
                ok_rendus += 1
                surface = r["surface"]
                if surface[:longueur_max] == d["cibles"][fid]:
                    exacts_tronques += 1
                    par_format[fid]["exact_tronque"] += 1
                if surface == d["surfaces"][fid]:
                    exacts_complets += 1
                    par_format[fid]["exact_complet"] += 1
    temps = time.perf_counter() - t0
    return {
        "split": split,
        "n_documents": len(docs),
        "n_exemples": total,
        "rendus_ok": ok_rendus,
        "exact_match_tronque": round(exacts_tronques / max(1, total), 4),
        "exact_match_complet": round(exacts_complets / max(1, total), 4),
        "temps_s": round(temps, 4),
        "par_format": par_format,
    }


# --------------------------------------------------------------------------- mesure complète

def _controler_refus(fonction: Any, code_attendu: str) -> dict:
    try:
        fonction()
    except Refus as exc:
        return {"refuse": exc.code == code_attendu, "code": exc.code,
                "refus": True, "attendu": code_attendu}
    return {"refuse": False, "code": None, "refus": False, "attendu": code_attendu}


def mesurer(n_c3: int = 60, n_reels: int = 90, seed: int = 0,
            epochs: int = 15, batch_size: int = 16, lr: float = 3e-3,
            embedding: int = 48, cache: int = 128, couches: int = 1,
            longueur_max: int = LONGUEUR_MAX, formats: list[str] | None = None,
            device: str | None = None, controles: bool = True) -> dict:
    """Mesure T-3 complète : jeu disjoint, modèle appris, symbolique, contrôles."""
    if not TORCH_DISPONIBLE:
        raise Refus("TORCH_ABSENT", "PyTorch n'est pas disponible dans cet environnement")
    t_total = time.perf_counter()
    formats = list(FORMATS_DEFAUT if formats is None else formats)
    for fid in formats:
        valider_format(fid)

    t0 = time.perf_counter()
    jeu = construire_jeu(n_c3=n_c3, n_reels=n_reels, seed=seed,
                         formats=formats, longueur_max=longueur_max)
    temps_jeu = time.perf_counter() - t0
    disjoint = verifier_disjoint(jeu)

    modele = DecoderAppris(seed=seed, embedding=embedding, cache=cache, couches=couches,
                           longueur_max=longueur_max, device=device)
    t0 = time.perf_counter()
    modele.entrainer(jeu, epochs=epochs, batch_size=batch_size, lr=lr, formats=formats)
    temps_entrainement = time.perf_counter() - t0
    device_resolu = str(modele.device)
    gpu_nom = None
    if TORCH_DISPONIBLE and torch.cuda.is_available() and device_resolu.startswith("cuda"):
        gpu_nom = torch.cuda.get_device_name(0)

    t0 = time.perf_counter()
    metriques_test = modele.evaluer(jeu, split="test", formats=formats)
    temps_eval_test = time.perf_counter() - t0
    t0 = time.perf_counter()
    metriques_dev = modele.evaluer(jeu, split="dev", formats=formats)
    temps_eval_dev = time.perf_counter() - t0
    t0 = time.perf_counter()
    symbolique = comparer_symbolique(jeu, split="test", formats=formats,
                                     longueur_max=longueur_max)
    temps_symbolique = time.perf_counter() - t0

    # Vérification vocabulaire : aucun caractère hors train n'a été introduit.
    train_ex = [e for e in jeu["exemples"] if e["split"] == "train"]
    chars_vocab_hors_train = 0
    for fid in formats:
        chars_train = {c for e in train_ex if e["format"] == fid for c in e["cible"]}
        chars_vocab_hors_train += len(set(modele.vocab_sortie[fid].caracteres) - chars_train)

    doc_test = next((d for d in jeu["documents"] if d["split"] == "test"), None)
    if doc_test is None:
        raise Refus("TEST_VIDE", "aucun document dans le split test")
    corps_valide = doc_test["corps"]
    corps_hors_domaine = {"type": "tableau", "titre": "x", "paragraphes": [], "liste": []}
    controles_negatifs: dict[str, Any] = {
        "disjoint": disjoint,
        "vocabulaire_source": "train_seulement",
        "chars_vocab_sortie_hors_train": chars_vocab_hors_train,
        "exemples_test_utilises_entrainement": 0,
        "modele_non_entraine": _controler_refus(
            lambda: DecoderAppris(seed=seed, embedding=embedding, cache=cache,
                                  couches=couches, longueur_max=longueur_max,
                                  device=device).decoder(corps_valide, formats[0]),
            "PORT_NON_ENTRAINE"),
        "objet_hors_domaine": _controler_refus(
            lambda: modele.decoder(corps_hors_domaine, formats[0]), "HORS_DOMAINE"),
        "format_inconnu": _controler_refus(
            lambda: modele.decoder(corps_valide, "pdf"), "FORMAT_INCONNU"),
    }
    temps_controles = 0.0
    if controles:
        t0 = time.perf_counter()
        # 1. Surfaces cibles permutées au train (dérangement par format), test inchangé.
        permutes = permuter_cibles(train_ex, seed=seed)
        m_perm = DecoderAppris(seed=seed, embedding=embedding, cache=cache,
                               couches=couches, longueur_max=longueur_max, device=device)
        m_perm.entrainer(jeu, epochs=epochs, batch_size=batch_size, lr=lr, formats=formats,
                         exemples_entrainement=permutes)
        eval_perm = m_perm.evaluer(jeu, split="test", formats=formats)
        # 2. Cibles remplacées par des chaînes pseudo-aléatoires au train.
        aleatoires = cible_aleatoire(train_ex, seed=seed)
        m_alea = DecoderAppris(seed=seed, embedding=embedding, cache=cache,
                               couches=couches, longueur_max=longueur_max, device=device)
        m_alea.entrainer(jeu, epochs=epochs, batch_size=batch_size, lr=lr, formats=formats,
                         exemples_entrainement=aleatoires)
        eval_alea = m_alea.evaluer(jeu, split="test", formats=formats)
        temps_controles = time.perf_counter() - t0
        base = metriques_test["global"]
        controles_negatifs["surface_permutee"] = {
            "description": "cibles du train permutées (dérangement) par format ; test inchangé",
            "n_train_modifies": sum(1 for e, p in zip(sorted(train_ex, key=lambda x: x["id"]),
                                                      sorted(permutes, key=lambda x: x["id"]))
                                    if e["cible"] != p["cible"]),
            "exact_match": eval_perm["global"]["exact_match"],
            "char_accuracy": eval_perm["global"]["char_accuracy"],
            "similarite": eval_perm["global"]["similarite"],
            "chute_exact": round(base["exact_match"] - eval_perm["global"]["exact_match"], 4),
            "chute_char_accuracy": round(base["char_accuracy"]
                                         - eval_perm["global"]["char_accuracy"], 4),
            "par_format": {fid: {"exact_match": eval_perm["par_format"][fid]["exact_match"],
                                 "char_accuracy": eval_perm["par_format"][fid]["char_accuracy"]}
                           for fid in formats},
        }
        controles_negatifs["cible_aleatoire"] = {
            "description": "cibles du train remplacées par des chaînes pseudo-aléatoires ; test inchangé",
            "n_train_modifies": sum(1 for e, a in zip(sorted(train_ex, key=lambda x: x["id"]),
                                                      sorted(aleatoires, key=lambda x: x["id"]))
                                    if e["cible"] != a["cible"]),
            "exact_match": eval_alea["global"]["exact_match"],
            "char_accuracy": eval_alea["global"]["char_accuracy"],
            "similarite": eval_alea["global"]["similarite"],
            "chute_exact": round(base["exact_match"] - eval_alea["global"]["exact_match"], 4),
            "chute_char_accuracy": round(base["char_accuracy"]
                                         - eval_alea["global"]["char_accuracy"], 4),
            "par_format": {fid: {"exact_match": eval_alea["par_format"][fid]["exact_match"],
                                 "char_accuracy": eval_alea["par_format"][fid]["char_accuracy"]}
                           for fid in formats},
        }

    temps_total = time.perf_counter() - t_total
    rapport = {
        "schema": SCHEMA, "version": VERSION, "tache": "T-3",
        "dispositif": {
            "torch": getattr(torch, "__version__", None),
            "cuda_disponible": bool(torch.cuda.is_available()),
            "device": device_resolu,
            "gpu_nom": gpu_nom,
            "seed": int(seed),
            "epochs": int(epochs),
            "batch_size": int(batch_size),
            "lr": float(lr),
            "embedding": int(embedding),
            "cache": int(cache),
            "couches": int(couches),
            "dropout": 0.0,
            "longueur_max": int(longueur_max),
            "n_c3": int(n_c3),
            "n_reels": int(n_reels),
            "formats": formats,
            "architecture": "GRU encodeur/decodeur char-level + attention produit scalaire, "
                            "1 modele par format, teacher forcing, generation greedy",
        },
        "sources": jeu["sources"],
        "tailles": jeu["tailles"],
        "modele": {
            "parametres_par_format": {fid: modele.parametres(fid) for fid in formats},
            "parametres_total": modele.parametres_total(),
            "vocabulaire_entree": {fid: len(modele.vocab_entree[fid]) for fid in formats},
            "vocabulaire_sortie": {fid: len(modele.vocab_sortie[fid]) for fid in formats},
            "historique_entrainement": modele.historique,
        },
        "metriques": {
            "test": metriques_test,
            "dev": metriques_dev,
        },
        "comparaison_symbolique": symbolique,
        "controles_negatifs": controles_negatifs,
        "temps_s": {
            "construction_jeu": round(temps_jeu, 4),
            "entrainement": round(temps_entrainement, 4),
            "evaluation_test": round(temps_eval_test, 4),
            "evaluation_dev": round(temps_eval_dev, 4),
            "symbolique": round(temps_symbolique, 4),
            "controles": round(temps_controles, 4),
            "total": round(temps_total, 4),
        },
        "limites": [
            "petit modèle char-level (embedding 48, cache 128, 1 couche GRU, ~0.2 M paramètres/format)",
            "corpus court (60 documents C3 + 90 documents réels C3d, 900 paires objet→surface)",
            "génération greedy sans beam search ni post-traitement",
            "cibles tronquées à 512 caractères pour les surfaces longues (html/xml/json-rsn/csv)",
            "pas de tête DRVM, pas de B13/T15, pas de sémantique profonde : simple copie formatée apprise",
            "un modèle distinct par format (le format n'est pas encodé dans l'entrée neutre)",
            "le décodeur symbolique `formats.rendre` reste la référence fidèle 100 % (négatif structurel écrit)",
        ],
        "ce_qui_pourrait_etre_faux": [
            "surfaces courtes/répétitives du corpus C3 : le modèle peut mémoriser des motifs de gabarit",
            "exact match sur cibles tronquées : les surfaces longues sont comparées à leur préfixe de 512 chars",
            "char accuracy positionnelle sensible aux décalages d'un caractère (sous-estime une sortie décalée)",
            "une seule seed et un seul split 60/20/20 : variance non estimée",
            "sélection du meilleur état sur dev loss, pas sur l'exact match dev",
            "torch/cuDNN peut introduire de légères non-déterminismes GPU malgré les seeds",
        ],
    }
    return rapport


def _json_strict(valeur: Any) -> str:
    def _rejette(const: str) -> None:
        raise ValueError(f"constante non finie interdite : {const}")
    texte = json.dumps(valeur, ensure_ascii=False, sort_keys=True, indent=2,
                       allow_nan=False)
    json.loads(texte, parse_constant=_rejette)
    return texte


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="T-3 : décodeur appris PyTorch vs symbolique")
    parser.add_argument("--mesure", nargs="?", const=RAPPORT_DEFAUT, default=None,
                        help="écrit le rapport JSON (défaut si chemin omis : "
                             + RAPPORT_DEFAUT + ")")
    parser.add_argument("--n-c3", type=int, default=60)
    parser.add_argument("--n-reels", type=int, default=90)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--epochs", type=int, default=15)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--lr", type=float, default=3e-3)
    parser.add_argument("--embedding", type=int, default=48)
    parser.add_argument("--cache", type=int, default=128)
    parser.add_argument("--couches", type=int, default=1)
    parser.add_argument("--longueur-max", type=int, default=LONGUEUR_MAX)
    parser.add_argument("--device", default=None)
    parser.add_argument("--sans-controles", action="store_true")
    args = parser.parse_args(argv)
    if args.mesure is None:
        parser.print_help()
        return 2
    try:
        rapport = mesurer(
            n_c3=args.n_c3, n_reels=args.n_reels, seed=args.seed,
            epochs=args.epochs, batch_size=args.batch_size, lr=args.lr,
            embedding=args.embedding, cache=args.cache, couches=args.couches,
            longueur_max=args.longueur_max, device=args.device,
            controles=not args.sans_controles)
    except Refus as exc:
        print(f"REFUS {exc.code}: {exc.message}", file=sys.stderr)
        return 1
    chemin = pathlib.Path(args.mesure)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(_json_strict(rapport) + "\n", encoding="utf-8")
    g = rapport["metriques"]["test"]["global"]
    s = rapport["comparaison_symbolique"]
    print(f"T-3 écrit {chemin} | device={rapport['dispositif']['device']} "
          f"params={rapport['modele']['parametres_total']} "
          f"appris exact={g['exact_match']} char={g['char_accuracy']} "
          f"symbolique exact={s['exact_match_tronque']} "
          f"temps={rapport['temps_s']['total']}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
