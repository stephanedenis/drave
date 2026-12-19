#!/usr/bin/env python3
"""r22_store.py — R2.2 : mémoire épisodique bornée et relecture (préparation + mesure).

LA QUESTION (fiche docs/pilotage/backlog/R22-memoire-episodique.md). Le KV cache est un cache, pas
une mémoire de document. Un magasin borné de régions (offsets, empreintes, état, résumé) et une
relecture déclenchée par la question permettent-ils de retrouver un fait qu'un contexte long ou
une réponse sans store perdent — à un coût borné et sans copier le document ?

LE DISPOSITIF. Les documents sont ceux de R21 (tools/r21_gist.py importé SANS modification) :
30 documents français synthétiques de 12 sections (~4 800 jetons), un fait planté au milieu de la
section 2 (« Le sceau de la maison porte le code MA-279 ») et 5 distracteurs dont 2
quasi-appariements. Qwen2.5-3B-Instruct bf16, greedy, 64 jetons (GPU1, non lancé ici).

LE MAGASIN (MagasinR22). Régions = phrases des sections (découpage R21 `(?<=[.!?])\\s+`). Chaque
région ne conserve QUE des métadonnées : doc_id, section, offset, longueur, empreinte SHA-256,
état, résumé (4 mots-clés) et nombre de jetons ; aucun texte de document n'est stocké. Un index
inversé borné (terme -> {region_id: tf}) sert au déclencheur BM25. La relecture résout
offset/longueur dans la source du lecteur et VÉRIFIE l'empreinte (sinon ErreurEmpreinte).
Capacité bornée à K=4 documents ET N=640 régions ; éviction LRU (défaut) ou FIFO, documentée et
tracée ; chaque accès est tracé (journal borné à 4096 entrées, compteur total conservé).

LES BRAS (6). `relecture` (magasin borné + région récupérée par BM25 scopé au document courant),
`sans_store` (question seule), `store_aleatoire` (région tirée au hasard dans le document),
`store_oracle` (section 2, section du fait), `closed_book` (question seule, prompt identique à
sans_store), `full2` (document entier). Les prompts portent « Section N. » pour la citation.

MODES.
  --unite   : CPU sans torch/transformers ; vérifie les 30 documents, les régions disjointes et
              leurs empreintes, les bornes et évictions FIFO/LRU sur 50 documents simulés, le taux
              de récupération (seuil pré-enregistré X=0,80) et les contrôles négatifs.
  --mesure  : GPU1 ; Qwen2.5-3B-Instruct bf16 greedy 64 jetons ; JSON strict dans --json
              (reports/r22-store.json) ; critères pré-enregistrés dans work/r22-store/preregistrement.md.

CE QUI POURRAIT LE RENDRE FAUX. Documents synthétiques, une question, retrieval lexical BM25 (pas
de sémantique) ; la phrase du fait est la plus courte des trois mentions de l'entité (les
quasi-appariements ajoutent un modificateur), ce qui avantage BM25 par longueur ; requête scopée au
doc_id courant ; une seule graine, un seul modèle ; le store ne garde aucun texte et dépend de
l'intégrité de la source (empreinte).

USAGE.
  python3 tools/r22_store.py --unite
  CUDA_VISIBLE_DEVICES=1 python3 tools/r22_store.py --mesure --json reports/r22-store.json
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import pathlib
import random
import re
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE / "tools") not in sys.path:
    sys.path.insert(0, str(RACINE / "tools"))

import r21_gist as rg  # noqa: E402  (importé sans modification)

CONSIGNE = rg.CONSIGNE
QUESTION = rg.QUESTION
MODELE_DEFAUT = rg.MODELE_DEFAUT

BRAS_CONNUS = ("relecture", "sans_store", "store_aleatoire", "store_oracle", "closed_book", "full2")
BRAS_DEFAUT = ",".join(BRAS_CONNUS)
CAPACITE_DOCS = 4
CAPACITE_REGIONS = 640
POLITIQUE_DEFAUT = "lru"
CAPACITE_TRACE = 4096
DOCUMENTS_BORNE = 50
SEUIL_RECUPERATION = 0.80
GRAINE_DEFAUT = 20261203
SCHEMA_UNITE = "drave.r22-store-unite"
SCHEMA_MESURE = "drave.r22-store"

MOTS_VIDES = frozenset(
    "au aux avec ce ces dans de des du elle en et eux il je la le les leur lui ma mais me même mes "
    "moi mon ne nos notre nous on ou par pas pour qu que qui sa se ses son sur ta te tes toi ton tu "
    "un une vos votre vous c d j l à m n s t y été être avoir est sont était quel quelle quels "
    "quelles comme plus sans".split())
MOTIF_MOT = re.compile(r"[a-zàâäéèêëîïôöùûüç]+(?:-\d+)?")
MOTIF_PHRASE = re.compile(r"(?<=[.!?])\s+")
MOTIF_CODE = re.compile(r"\b[A-Z]{2}-\d{3}\b")
MOTIF_SECTION = re.compile(r"section\s*(\d+)", re.I)


def mots(texte: str) -> list[str]:
    """Tokens de contenu : minuscules, accents conservés, codes `MA-279` en un jeton, mots vides ôtés."""
    return [w for w in MOTIF_MOT.findall(texte.lower())
            if w not in MOTS_VIDES and len(w) > 1]


def empreinte(texte: str) -> str:
    """Empreinte SHA-256 hexadécimale du texte exact d'une région."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def decouper_phrases(texte: str) -> list[tuple[int, int, str]]:
    """[(debut, fin, phrase)] — mêmes frontières que r21_filtre.phrases ; offsets absolus."""
    out, pos = [], 0
    for morceau in MOTIF_PHRASE.split(texte):
        p = morceau.strip()
        if not p:
            pos += len(morceau)
            continue
        debut = texte.find(p, pos)
        if debut < 0:
            raise ValueError(f"phrase introuvable dans le texte : {p[:40]!r}")
        fin = debut + len(p)
        out.append((debut, fin, p))
        pos = fin
    return out


def regions_du_document(doc_id: str, sections: list[str]) -> tuple[list[dict], dict]:
    """Régions (phrases) du document avec offsets, empreintes, résumé et index local ; aucun texte."""
    if not isinstance(doc_id, str) or not doc_id.strip():
        raise ValueError("doc_id vide")
    if not isinstance(sections, list) or not sections or not all(
            isinstance(s, str) and s.strip() for s in sections):
        raise ValueError("sections doit être une liste non vide de chaînes non vides")
    plein = "\n\n".join(sections)
    regions: list[dict] = []
    index_local: dict[str, dict[str, int]] = {}
    debut_section = 0
    j = 0
    for k, section in enumerate(sections, 1):
        for ldebut, lfin, phrase in decouper_phrases(section):
            j += 1
            offset = debut_section + ldebut
            longueur = lfin - ldebut
            if plein[offset:offset + longueur] != phrase:
                raise ValueError(f"offset incohérent pour {doc_id} section {k}")
            toks = mots(phrase)
            tf: dict[str, int] = {}
            for t in toks:
                tf[t] = tf.get(t, 0) + 1
            cles = sorted(tf.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
            rid = f"{doc_id}#s{k:02d}#p{j:04d}"
            regions.append({
                "region_id": rid, "doc_id": doc_id, "section": k,
                "offset": offset, "longueur": longueur, "empreinte": empreinte(phrase),
                "etat": "indexee", "resume": "cles:" + ",".join(w for w, _ in cles),
                "jetons": len(toks),
            })
            for w, n in tf.items():
                index_local.setdefault(w, {})[rid] = n
        debut_section += len(section) + 2  # séparateur "\n\n"
    return regions, index_local


class ErreurEmpreinte(ValueError):
    """Le texte résolu par offset ne correspond plus à l'empreinte SHA-256 de la région."""


class MagasinR22:
    """Magasin épisodique borné : métadonnées de régions + index inversé, jamais le texte."""

    def __init__(self, capacite_docs: int = CAPACITE_DOCS,
                 capacite_regions: int = CAPACITE_REGIONS,
                 politique: str = POLITIQUE_DEFAUT,
                 capacite_trace: int = CAPACITE_TRACE) -> None:
        if not isinstance(capacite_docs, int) or capacite_docs < 1:
            raise ValueError("capacite_docs doit être un entier >= 1")
        if not isinstance(capacite_regions, int) or capacite_regions < 1:
            raise ValueError("capacite_regions doit être un entier >= 1")
        if politique not in ("lru", "fifo"):
            raise ValueError("politique d'éviction inconnue : lru ou fifo")
        if not isinstance(capacite_trace, int) or capacite_trace < 1:
            raise ValueError("capacite_trace doit être un entier >= 1")
        self.capacite_docs = capacite_docs
        self.capacite_regions = capacite_regions
        self.politique = politique
        self.capacite_trace = capacite_trace
        self.regions: dict[str, dict] = {}
        self.index: dict[str, dict[str, int]] = {}
        self.docs: dict[str, dict] = {}
        self.horloge = 0
        self.evictions = 0
        self.acces_total = 0
        self.trace_tronquee = 0
        self.trace: list[dict] = []
        self.pics = {"docs": 0, "regions": 0}

    def _tracer(self, op: str, **champs) -> None:
        self.acces_total += 1
        ev = {"seq": self.acces_total, "op": op, **champs}
        self.trace.append(ev)
        if len(self.trace) > self.capacite_trace:
            self.trace_tronquee += len(self.trace) - self.capacite_trace
            self.trace = self.trace[-self.capacite_trace:]

    def _toucher(self, doc_id: str) -> None:
        self.horloge += 1
        if doc_id in self.docs:
            self.docs[doc_id]["acces"] = self.horloge

    def _victime(self, garder: str | None = None) -> str | None:
        candidats = [k for k in self.docs if k != garder]
        if not candidats:
            return None
        if self.politique == "fifo":
            cle = lambda k: (self.docs[k]["insere"], k)  # noqa: E731
        else:
            cle = lambda k: (self.docs[k]["acces"], self.docs[k]["insere"], k)  # noqa: E731
        return min(candidats, key=cle)

    def _evincer(self, doc_id: str, raison: str) -> int:
        entree = self.docs.pop(doc_id)
        rids = set(entree["region_ids"])
        for rid in rids:
            self.regions.pop(rid)
        # retrait des postings des régions évincées
        for w in list(self.index):
            postings = self.index[w]
            for rid in rids:
                postings.pop(rid, None)
            if not postings:
                del self.index[w]
        self.evictions += 1
        self._tracer("eviction", doc_id=doc_id, raison=raison, regions=len(rids))
        return len(rids)

    def _evincer_jusqua(self, garder: str) -> None:
        while len(self.docs) > self.capacite_docs or len(self.regions) > self.capacite_regions:
            victime = self._victime(garder)
            if victime is None:
                raise ValueError("capacité du magasin plus petite qu'un seul document")
            self._evincer(victime, "capacite")

    def ingerer(self, doc_id: str, sections: list[str]) -> dict:
        """Ajoute un document (régions phrases) puis applique les bornes et l'éviction."""
        if doc_id in self.docs:
            raise ValueError(f"document déjà présent : {doc_id}")
        regions, index_local = regions_du_document(doc_id, sections)
        if len(regions) > self.capacite_regions:
            raise ValueError(f"{doc_id} : {len(regions)} régions > capacité {self.capacite_regions}")
        self.horloge += 1
        self.docs[doc_id] = {"region_ids": [r["region_id"] for r in regions],
                             "insere": self.horloge, "acces": self.horloge}
        for r in regions:
            self.regions[r["region_id"]] = r
        for w, postings in index_local.items():
            cible = self.index.setdefault(w, {})
            for rid, n in postings.items():
                cible[rid] = n
        self._tracer("ingerer", doc_id=doc_id, regions=len(regions))
        self._evincer_jusqua(garder=doc_id)
        self.pics["docs"] = max(self.pics["docs"], len(self.docs))
        self.pics["regions"] = max(self.pics["regions"], len(self.regions))
        return {"doc_id": doc_id, "regions": len(regions), "docs": len(self.docs),
                "regions_en_magasin": len(self.regions)}

    def regions_de(self, doc_id: str) -> list[str]:
        entree = self.docs.get(doc_id)
        return list(entree["region_ids"]) if entree else []

    def interroger(self, question: str, doc_id: str | None = None) -> dict:
        """Déclencheur BM25 (k1=1,2 ; b=0,75) sur l'index ; renvoie la meilleure région résidente."""
        q = []
        for w in mots(question):
            if w not in q:
                q.append(w)
        if doc_id is not None and doc_id not in self.docs:
            self._tracer("interroger", doc_id=doc_id, ok=False, raison="doc_absent")
            return {"ok": False, "raison": "doc_absent", "region_id": None,
                    "score": 0.0, "candidats": 0}
        candidats = set(self.regions_de(doc_id)) if doc_id is not None else set(self.regions)
        if not q or not candidats:
            self._tracer("interroger", doc_id=doc_id, ok=False, raison="sans_candidat")
            return {"ok": False, "raison": "sans_candidat", "region_id": None,
                    "score": 0.0, "candidats": len(candidats)}
        n_regions = len(self.regions)
        avgdl = sum(r["jetons"] for r in self.regions.values()) / max(1, n_regions)
        scores = {rid: 0.0 for rid in candidats}
        for w in q:
            postings = self.index.get(w)
            if not postings:
                continue
            df = len(postings)
            idf = math.log((n_regions - df + 0.5) / (df + 0.5) + 1.0)
            for rid, tf in postings.items():
                if rid not in candidats:
                    continue
                dl = self.regions[rid]["jetons"]
                scores[rid] += idf * (tf * 2.2) / (
                    tf + 1.2 * (0.25 + 0.75 * dl / max(1.0, avgdl)))
        retenus = [rid for rid, s in scores.items() if s > 0.0]
        if not retenus:
            self._tracer("interroger", doc_id=doc_id, ok=False, raison="aucun_terme")
            return {"ok": False, "raison": "aucun_terme", "region_id": None,
                    "score": 0.0, "candidats": len(candidats)}
        meilleur = min(retenus, key=lambda rid: (
            -scores[rid], self.regions[rid]["offset"], rid))
        reg = self.regions[meilleur]
        self._toucher(reg["doc_id"])
        self._tracer("interroger", doc_id=doc_id, region_id=meilleur, ok=True,
                     score=round(scores[meilleur], 6))
        return {"ok": True, "region_id": meilleur, "doc_id": reg["doc_id"],
                "section": reg["section"], "score": round(scores[meilleur], 6),
                "candidats": len(candidats)}

    def relire(self, region_id: str, source: dict[str, str]) -> dict:
        """Résout le texte d'une région par offset dans `source` et vérifie l'empreinte SHA-256."""
        reg = self.regions.get(region_id)
        if reg is None:
            self._tracer("relire", region_id=region_id, ok=False, raison="region_absente")
            return {"ok": False, "raison": "region_absente", "region_id": region_id}
        texte_doc = source.get(reg["doc_id"]) if isinstance(source, dict) else None
        if not isinstance(texte_doc, str):
            self._tracer("relire", region_id=region_id, doc_id=reg["doc_id"],
                         ok=False, raison="source_absente")
            return {"ok": False, "raison": "source_absente", "region_id": region_id}
        texte = texte_doc[reg["offset"]:reg["offset"] + reg["longueur"]]
        if len(texte) != reg["longueur"] or empreinte(texte) != reg["empreinte"]:
            reg["etat"] = "empreinte_ko"
            self._tracer("relire", region_id=region_id, doc_id=reg["doc_id"],
                         ok=False, raison="empreinte_ko")
            raise ErreurEmpreinte(f"empreinte invalide pour {region_id}")
        reg["etat"] = "indexee"
        self._toucher(reg["doc_id"])
        self._tracer("relire", region_id=region_id, doc_id=reg["doc_id"], ok=True)
        return {"ok": True, "region_id": region_id, "doc_id": reg["doc_id"],
                "section": reg["section"], "offset": reg["offset"],
                "longueur": reg["longueur"], "empreinte": reg["empreinte"], "texte": texte}

    def etat_resume(self) -> dict:
        """État borné du magasin (pour les contrôles et le JSON) — aucun texte."""
        return {"capacite_docs": self.capacite_docs, "capacite_regions": self.capacite_regions,
                "politique": self.politique, "documents": len(self.docs),
                "regions": len(self.regions), "termes_index": len(self.index),
                "entrees_index": sum(len(p) for p in self.index.values()),
                "pics": dict(self.pics), "evictions": self.evictions,
                "acces_total": self.acces_total, "trace_longueur": len(self.trace),
                "trace_bornee": len(self.trace) <= self.capacite_trace,
                "trace_tronquee": self.trace_tronquee}


def sources_documents(docs: list[dict]) -> dict[str, str]:
    """Source du lecteur : texte intégral des documents (hors magasin), résolu par offsets."""
    return {d["id"]: "\n\n".join(d["sections"]) for d in docs}


def prompt_question() -> str:
    return f"Question : {QUESTION}"


def prompt_region(texte: str, section: int) -> str:
    return f"Texte :\n\nSection {section}. {texte}\n\nQuestion : {QUESTION}"


def cout_prompt(texte: str) -> dict:
    """Coût proxy sans tokenizer (pour --unite) : caractères et mots du prompt."""
    return {"caracteres": len(texte), "mots": len(texte.split())}


def construire_bras(doc: dict, magasin: MagasinR22, sources: dict[str, str],
                    rng: random.Random, noms: list[str],
                    question: str = QUESTION) -> tuple[dict[str, str], dict[str, dict]]:
    """Construit les prompts des bras et leurs métadonnées (sans lancer de modèle)."""
    inconnus = [n for n in noms if n not in BRAS_CONNUS]
    if inconnus:
        raise ValueError(f"bras inconnus : {','.join(inconnus)}")
    prompts: dict[str, str] = {}
    metas: dict[str, dict] = {}
    for nom in noms:
        if nom == "relecture":
            hit = magasin.interroger(question, doc_id=doc["id"])
            if hit.get("ok"):
                relu = magasin.relire(hit["region_id"], sources)
                if relu.get("ok"):
                    prompts[nom] = prompt_region(relu["texte"], relu["section"])
                    metas[nom] = {"region_id": relu["region_id"],
                                  "region_section": relu["section"],
                                  "section_attendue": relu["section"],
                                  "region_contient_fait": doc["fait"] in relu["texte"],
                                  "score_bm25": hit.get("score")}
                else:
                    prompts[nom] = prompt_question()
                    metas[nom] = {"region_id": None, "region_section": None,
                                  "section_attendue": None, "region_contient_fait": False,
                                  "raison": relu.get("raison")}
            else:
                prompts[nom] = prompt_question()
                metas[nom] = {"region_id": None, "region_section": None,
                              "section_attendue": None, "region_contient_fait": False,
                              "raison": hit.get("raison")}
        elif nom in ("sans_store", "closed_book"):
            prompts[nom] = prompt_question()
            metas[nom] = {"region_id": None, "region_section": None,
                          "section_attendue": None, "region_contient_fait": False}
        elif nom == "store_aleatoire":
            ids = magasin.regions_de(doc["id"])
            rid = rng.choice(ids) if ids else None
            relu = magasin.relire(rid, sources) if rid else {"ok": False}
            if relu.get("ok"):
                prompts[nom] = prompt_region(relu["texte"], relu["section"])
                metas[nom] = {"region_id": rid, "region_section": relu["section"],
                              "section_attendue": relu["section"],
                              "region_contient_fait": doc["fait"] in relu["texte"]}
            else:
                prompts[nom] = prompt_question()
                metas[nom] = {"region_id": rid, "region_section": None,
                              "section_attendue": None, "region_contient_fait": False}
        elif nom == "store_oracle":
            section = doc["section_fait"]
            texte = doc["sections"][section - 1]
            prompts[nom] = prompt_region(texte, section)
            metas[nom] = {"region_id": f"{doc['id']}#section{section:02d}",
                          "region_section": section, "section_attendue": section,
                          "region_contient_fait": doc["fait"] in texte}
        elif nom == "full2":
            prompts[nom] = rg.prompt_document(doc["sections"])
            metas[nom] = {"region_id": None, "region_section": doc["section_fait"],
                          "section_attendue": doc["section_fait"],
                          "region_contient_fait": doc["fait"] in prompts[nom]}
    return prompts, metas


def noter(sortie: str, doc: dict, nom: str, n: int,
          meta: dict | None = None) -> dict:
    """Notation héritée de R21 + citation attendue selon la région fournie."""
    if nom not in BRAS_CONNUS:
        raise ValueError(f"bras inconnu : {nom}")
    vrai = doc["fait"]
    codes = MOTIF_CODE.findall(sortie)
    m = MOTIF_SECTION.search(sortie)
    cite = int(m.group(1)) if m else None
    if meta and meta.get("section_attendue") is not None:
        attendu = meta["section_attendue"]
    elif nom in ("full2", "store_oracle"):
        attendu = doc.get("section_fait", 2)
    else:
        attendu = None
    return {
        "correct": vrai in sortie,
        "citation": cite,
        "citation_juste": (cite == attendu) if attendu is not None else False,
        "code_invente": any(c != vrai for c in codes),
        "refus": "inconnu" in sortie.lower(),
        "codes_vus": sorted(set(codes)),
        "section_attendue": attendu,
        "region_section": (meta or {}).get("region_section"),
        "region_contient_fait": (meta or {}).get("region_contient_fait"),
    }


def controler_regions(docs: list[dict]) -> dict:
    """Vérifie que les régions sont disjointes, couvrent le texte et portent la bonne empreinte."""
    total, disjointes, empreintes_ok, couvertes, fait_section2 = 0, True, True, True, 0
    for doc in docs:
        source = "\n\n".join(doc["sections"])
        regions, _ = regions_du_document(doc["id"], doc["sections"])
        precedent = 0
        aires = 0
        for r in regions:
            if r["offset"] < precedent:
                disjointes = False
            if source[precedent:r["offset"]].strip():
                couvertes = False
            precedent = r["offset"] + r["longueur"]
            extrait = source[r["offset"]:precedent]
            if len(extrait) != r["longueur"] or empreinte(extrait) != r["empreinte"]:
                empreintes_ok = False
            aires += r["longueur"]
        if source[precedent:].strip() or aires <= 0 or not regions:
            couvertes = False
        total += len(regions)
        if any(r["section"] == 2 and doc["fait"] in source[r["offset"]:r["offset"] + r["longueur"]]
               for r in regions):
            fait_section2 += 1
        if doc["section_fait"] != 2:
            fait_section2 -= 1
    return {"documents": len(docs), "regions_total": total, "disjointes": disjointes,
            "empreintes_ok": empreintes_ok, "couverture_ok": couvertes,
            "fait_en_section_2": fait_section2}


def controler_eviction(docs: list[dict], capacite_docs: int = CAPACITE_DOCS,
                       capacite_regions: int = CAPACITE_REGIONS) -> dict:
    """Compare FIFO et LRU sur 3 documents (K=2) et prouve que la borne N régions s'applique."""
    if len(docs) < 3:
        raise ValueError("controler_eviction exige au moins 3 documents")
    sources = sources_documents(docs)
    res = {}
    for politique in ("fifo", "lru"):
        mag = MagasinR22(capacite_docs=2, capacite_regions=capacite_regions,
                         politique=politique)
        mag.ingerer(docs[0]["id"], docs[0]["sections"])
        mag.ingerer(docs[1]["id"], docs[1]["sections"])
        rid = mag.regions_de(docs[0]["id"])[0]
        relu = mag.relire(rid, sources)
        if not relu.get("ok"):
            raise ValueError("relecture du document 0 impossible dans le contrôle d'éviction")
        mag.ingerer(docs[2]["id"], docs[2]["sections"])
        presents = sorted(mag.docs)
        res[politique] = {"presents": presents, "evictions": mag.evictions,
                          "max_docs": mag.pics["docs"], "max_regions": mag.pics["regions"]}
    res["fifo_evince_doc0"] = docs[0]["id"] not in res["fifo"]["presents"]
    res["lru_garde_doc0_evince_doc1"] = (docs[0]["id"] in res["lru"]["presents"]
                                         and docs[1]["id"] not in res["lru"]["presents"])
    mag_n = MagasinR22(capacite_docs=10, capacite_regions=200, politique="fifo")
    for doc in docs[:5]:
        mag_n.ingerer(doc["id"], doc["sections"])
        if len(mag_n.regions) > 200 or len(mag_n.docs) > 10:
            raise ValueError("borne N régions dépassée")
    res["borne_regions"] = {"capacite": 200, "max_regions": mag_n.pics["regions"],
                            "documents": len(mag_n.docs), "evictions": mag_n.evictions,
                            "ok": mag_n.pics["regions"] <= 200 and mag_n.evictions > 0}
    res["ok"] = (res["fifo_evince_doc0"] and res["lru_garde_doc0_evince_doc1"]
                 and res["fifo"]["evictions"] == 1 and res["lru"]["evictions"] == 1
                 and res["borne_regions"]["ok"])
    return res


def controler_borne_50(docs: list[dict], capacite_docs: int = CAPACITE_DOCS,
                       capacite_regions: int = CAPACITE_REGIONS) -> dict:
    """Ingère tous les documents dans UN magasin borné et vérifie les bornes à chaque pas."""
    mag = MagasinR22(capacite_docs=capacite_docs, capacite_regions=capacite_regions,
                     politique=POLITIQUE_DEFAUT)
    sources = sources_documents(docs)
    depassements, max_docs, max_regions = 0, 0, 0
    for doc in docs:
        mag.ingerer(doc["id"], doc["sections"])
        max_docs = max(max_docs, len(mag.docs))
        max_regions = max(max_regions, len(mag.regions))
        if len(mag.docs) > capacite_docs or len(mag.regions) > capacite_regions:
            depassements += 1
    dernier = docs[-1]
    hit = mag.interroger(QUESTION, doc_id=dernier["id"])
    relu = mag.relire(hit["region_id"], sources) if hit.get("ok") else {"ok": False}
    premier = docs[0]["id"]
    absent = premier not in mag.docs
    requete_ancien = mag.interroger(QUESTION, doc_id=premier)
    ancien_absent = requete_ancien["ok"] is False and requete_ancien["raison"] == "doc_absent"
    sans_texte = all(
        all(len(str(v)) <= 64 for v in r.values())
        and "texte" not in r for r in mag.regions.values())
    etat = mag.etat_resume()
    return {
        "documents": len(docs), "capacite_docs": capacite_docs,
        "capacite_regions": capacite_regions, "politique": POLITIQUE_DEFAUT,
        "max_docs": max_docs, "max_regions": max_regions, "depassements": depassements,
        "evictions": mag.evictions, "bornes_ok": depassements == 0 and max_docs <= capacite_docs
        and max_regions <= capacite_regions and mag.evictions > 0,
        "document_courant_relisible": bool(relu.get("ok")
                                           and dernier["fait"] in relu.get("texte", "")),
        "premier_document_evince": absent and ancien_absent,
        "sans_texte_stocke": sans_texte,
        "etat": etat,
    }


def verifier_unite(docs: list[dict], noms: list[str],
                   docs_borne: list[dict] | None = None,
                   seuil: float = SEUIL_RECUPERATION,
                   graine: int = GRAINE_DEFAUT) -> dict:
    """Contrôles CPU complets : 30 documents, régions, bornes, éviction, récupération, négatifs."""
    if not docs:
        raise ValueError("aucun document")
    inconnus = [n for n in noms if n not in BRAS_CONNUS]
    if inconnus:
        raise ValueError(f"bras inconnus : {','.join(inconnus)}")
    if not noms:
        raise ValueError("aucun bras")
    docs_borne = docs if docs_borne is None else docs_borne
    sources = sources_documents(docs)
    regions_ctrl = controler_regions(docs)
    eviction_ctrl = (controler_eviction(docs) if len(docs) >= 3
                     else {"ok": True, "ignore": "moins de 3 documents"})
    borne_ctrl = controler_borne_50(docs_borne)

    mag = MagasinR22()
    echecs: list[str] = []
    recuperation = 0
    couts_bruts = {n: {"caracteres": [], "mots": []} for n in noms}
    contient = {n: 0 for n in noms}
    prompts_identiques: bool | None = None
    oracle_plus_long, prompts_distincts = True, True
    for i, doc in enumerate(docs):
        mag.ingerer(doc["id"], doc["sections"])
        hit = mag.interroger(QUESTION, doc_id=doc["id"])
        relu = mag.relire(hit["region_id"], sources) if hit.get("ok") else {"ok": False}
        if relu.get("ok") and doc["fait"] in relu.get("texte", ""):
            recuperation += 1
        rng = random.Random(graine + i)
        prompts, metas = construire_bras(doc, mag, sources, rng, noms)
        for nom, p in prompts.items():
            c = cout_prompt(p)
            couts_bruts[nom]["caracteres"].append(c["caracteres"])
            couts_bruts[nom]["mots"].append(c["mots"])
            if doc["fait"] in p:
                contient[nom] += 1
        if "store_oracle" in prompts and "relecture" in prompts:
            if len(prompts["store_oracle"]) <= len(prompts["relecture"]):
                oracle_plus_long = False
            if prompts["store_oracle"] == prompts["relecture"]:
                prompts_distincts = False
        if "sans_store" in prompts and "closed_book" in prompts:
            if prompts["sans_store"] != prompts["closed_book"]:
                prompts_identiques = False
            elif prompts_identiques is None:
                prompts_identiques = True
        if "relecture" in metas and "relecture" in contient:
            if metas["relecture"].get("region_contient_fait") is False and doc["fait"] in relu.get("texte", ""):
                echecs.append(f"{doc['id']}: métadonnées relecture incohérentes")
            if metas["relecture"].get("region_contient_fait") is True and doc["fait"] not in relu.get("texte", ""):
                echecs.append(f"{doc['id']}: métadonnées relecture incohérentes")
    taux = recuperation / len(docs)

    # Contrôle d'empreinte : une source altérée est refusée ; deux relectures sont identiques.
    doc0 = docs[0]
    source0 = {doc0["id"]: sources[doc0["id"]]}
    mag_t = MagasinR22(capacite_docs=1)
    mag_t.ingerer(doc0["id"], doc0["sections"])
    hit0 = mag_t.interroger(QUESTION, doc_id=doc0["id"])
    relu_a = mag_t.relire(hit0["region_id"], source0) if hit0.get("ok") else {"ok": False}
    relu_b = mag_t.relire(hit0["region_id"], source0) if hit0.get("ok") else {"ok": False}
    meme_region_identique = bool(hit0.get("ok") and relu_a.get("ok") and relu_b.get("ok")
                                  and relu_a.get("texte") == relu_b.get("texte"))
    empreinte_refusee = False
    if hit0.get("ok"):
        reg0 = mag_t.regions[hit0["region_id"]]
        pos0 = reg0["offset"]
        src_alt = source0[doc0["id"]]
        autre_car = "X" if src_alt[pos0] != "X" else "Y"
        src_alt = src_alt[:pos0] + autre_car + src_alt[pos0 + 1:]
        try:
            mag_t.relire(hit0["region_id"], {doc0["id"]: src_alt})
        except ErreurEmpreinte:
            empreinte_refusee = True

    couts = {}
    for n in noms:
        cs = couts_bruts[n]["caracteres"]
        ms = couts_bruts[n]["mots"]
        couts[n] = {"n": len(cs), "caracteres_moyen": round(sum(cs) / max(1, len(cs)), 1),
                    "mots_moyen": round(sum(ms) / max(1, len(ms)), 1)}

    def _verif(condition: bool, message: str) -> None:
        if not condition:
            echecs.append(message)

    _verif(regions_ctrl["disjointes"], "régions disjointes : échec")
    _verif(regions_ctrl["empreintes_ok"], "empreintes des régions : échec")
    _verif(regions_ctrl["couverture_ok"], "couverture des régions : échec")
    _verif(regions_ctrl["fait_en_section_2"] == len(docs), "fait en section 2 : échec")
    _verif(bool(eviction_ctrl.get("ok")), "éviction FIFO/LRU ou borne régions : échec")
    _verif(borne_ctrl["bornes_ok"], "bornes du store sur documents simulés : échec")
    _verif(borne_ctrl["document_courant_relisible"], "document courant non relisible : échec")
    _verif(borne_ctrl["premier_document_evince"], "document évincé encore présent : échec")
    _verif(borne_ctrl["sans_texte_stocke"], "texte stocké dans le magasin : échec")
    _verif(taux >= seuil, f"récupération {taux:.3f} < seuil {seuil:.3f}")
    for arm in ("sans_store", "closed_book"):
        if arm in noms:
            _verif(contient[arm] == 0, f"{arm}: code du fait présent dans le prompt")
    if "sans_store" in noms and "closed_book" in noms:
        _verif(prompts_identiques is not False, "sans_store/closed_book: prompts différents")
    if "store_oracle" in noms:
        _verif(contient["store_oracle"] == len(docs), "store_oracle: code absent d'un prompt")
    if "full2" in noms:
        _verif(contient["full2"] == len(docs), "full2: code absent d'un prompt")
    if "store_aleatoire" in noms:
        _verif(contient["store_aleatoire"] <= max(1, len(docs) // 30),
               "store_aleatoire: trop de régions contiennent le fait")
    if "store_oracle" in noms and "relecture" in noms:
        _verif(oracle_plus_long and prompts_distincts,
               "store_oracle/relecture: oracle non distinct ou non plus long")
    if "relecture" in noms and "full2" in noms:
        _verif(couts["relecture"]["caracteres_moyen"] < couts["full2"]["caracteres_moyen"],
               "coût relecture >= full2 (caractères)")
    if "relecture" in noms and "store_oracle" in noms:
        _verif(couts["relecture"]["caracteres_moyen"] < couts["store_oracle"]["caracteres_moyen"],
               "coût relecture >= store_oracle (caractères)")
    _verif(empreinte_refusee, "empreinte altérée non refusée")
    _verif(meme_region_identique, "relecture de la même région non identique")
    magasin_vide_refuse = not MagasinR22().interroger(QUESTION).get("ok")
    _verif(magasin_vide_refuse, "magasin vide ne refuse pas la requête")
    etat = mag.etat_resume()
    trace_ok = (etat["acces_total"] == etat["trace_longueur"] + etat["trace_tronquee"]
                and etat["trace_bornee"])
    ops = {ev["op"] for ev in mag.trace}
    _verif(trace_ok and {"ingerer", "interroger", "relire"} <= ops,
           "journal des accès incomplet ou non borné")
    if len(docs) > CAPACITE_DOCS:
        _verif("eviction" in ops, "journal : aucune éviction tracée")

    controles_negatifs = {
        "sans_store_prompt_sans_code": contient.get("sans_store", 0) == 0,
        "closed_book_prompt_sans_code": contient.get("closed_book", 0) == 0,
        "sans_store_closed_book_identiques": prompts_identiques is not False,
        "store_aleatoire_regions_contenant_fait": contient.get("store_aleatoire", 0),
        "store_oracle_contient_fait": contient.get("store_oracle", 0),
        "full2_contient_fait": contient.get("full2", 0),
        "relecture_contient_fait": contient.get("relecture", 0),
        "oracle_plus_long_et_distinct": bool(oracle_plus_long and prompts_distincts),
        "magasin_vide_refuse": magasin_vide_refuse,
        "empreinte_alteree_refusee": empreinte_refusee,
        "meme_region_relue_identique": meme_region_identique,
        "document_evince_injoignable": borne_ctrl["premier_document_evince"],
        "sans_texte_stocke": borne_ctrl["sans_texte_stocke"],
        "bornes_50_documents": borne_ctrl["bornes_ok"],
    }
    return {
        "schema": SCHEMA_UNITE, "version": 1, "date": datetime.date.today().isoformat(),
        "documents": len(docs), "sections": len(docs[0]["sections"]), "bras": noms,
        "dispositif": {"modele_prevu": MODELE_DEFAUT, "question": QUESTION,
                       "seuil_recuperation": seuil, "graine": graine,
                       "capacite_docs": CAPACITE_DOCS,
                       "capacite_regions": CAPACITE_REGIONS,
                       "politique_eviction": POLITIQUE_DEFAUT,
                       "limite_simulee": "50 documents = 50 documents synthétiques R21"},
        "regions": regions_ctrl,
        "magasin": {"eviction": eviction_ctrl, "borne_50": borne_ctrl,
                    "etat_magasin_courant": etat},
        "recuperation": {"n": len(docs), "reussis": recuperation, "taux": round(taux, 4),
                         "seuil": seuil, "ok": taux >= seuil},
        "controles_negatifs": controles_negatifs,
        "couts_caracteres": couts,
        "controles_verts": not echecs, "echecs": echecs,
    }


def afficher_unite(res: dict) -> None:
    print(f"[unite] {res['documents']} documents · {res['sections']} sections · "
          f"{len(res['bras'])} bras")
    r = res["regions"]
    print(f"régions : {r['regions_total']} phrases · disjointes={r['disjointes']} · "
          f"empreintes={r['empreintes_ok']} · couverture={r['couverture_ok']} · "
          f"fait en §2={r['fait_en_section_2']}/{r['documents']}")
    b = res["magasin"]["borne_50"]
    print(f"magasin : {b['documents']} docs simulés · max {b['max_docs']} docs / "
          f"{b['max_regions']} régions (bornes {b['capacite_docs']}/{b['capacite_regions']}) · "
          f"évictions={b['evictions']} · bornes_ok={b['bornes_ok']} · "
          f"sans_texte={b['sans_texte_stocke']}")
    ech = res["magasin"]["eviction"]
    print(f"éviction : FIFO évince doc0={ech.get('fifo_evince_doc0')} · "
          f"LRU garde doc0 et évince doc1={ech.get('lru_garde_doc0_evince_doc1')} · "
          f"borne N régions={ech.get('borne_regions', {}).get('ok')}")
    rec = res["recuperation"]
    print(f"récupération : {rec['reussis']}/{rec['n']} = {rec['taux']:.3f} "
          f"(seuil {rec['seuil']:.2f}) · ok={rec['ok']}")
    couts = res["couts_caracteres"]
    print("coûts caractères moyens : " + " · ".join(
        f"{n}={couts[n]['caracteres_moyen']:.0f}" for n in res["bras"]))
    print("contrôles négatifs : " + " · ".join(
        f"{k}={v}" for k, v in res["controles_negatifs"].items()))
    if res["controles_verts"]:
        print("contrôles : tous verts")
    else:
        print("contrôles : ÉCHEC — " + " | ".join(res["echecs"]))


def construire_docs(a, nombre: int | None = None) -> tuple[list[dict], list[str]]:
    """Construit les documents R21 (12 sections) et valide les bras demandés."""
    noms = [c for c in a.conditions.split(",") if c]
    if not noms:
        raise ValueError("aucun bras")
    inconnus = [n for n in noms if n not in BRAS_CONNUS]
    if inconnus:
        raise ValueError(f"bras inconnus : {','.join(inconnus)}")
    if a.documents < 1:
        raise ValueError("--documents doit être >= 1")
    if a.sections < 3:
        raise ValueError("--sections doit être >= 3")
    n = a.documents if nombre is None else nombre
    paras = rg.paragraphes(pathlib.Path(a.corpus))
    if len(paras) < 3 * a.sections + 1:
        raise ValueError(f"corpus trop court : {len(paras)} paragraphes")
    rng = random.Random(a.graine)
    docs = [rg.construire_document(paras, i, rng, a.sections) for i in range(n)]
    return docs, noms


def mode_unite(a) -> int:
    tous, noms = construire_docs(a, nombre=max(a.documents, DOCUMENTS_BORNE))
    docs = tous[:a.documents]
    docs_borne = tous[:max(a.documents, DOCUMENTS_BORNE)]
    res = verifier_unite(docs, noms, docs_borne=docs_borne, seuil=a.seuil, graine=a.graine)
    afficher_unite(res)
    if a.json:
        p = pathlib.Path(a.json)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                     encoding="utf-8")
        print(f"\nJSON (dry-run) : {a.json}")
    return 0 if res["controles_verts"] else 1


def mode_mesure(a) -> int:
    tous, noms = construire_docs(a, nombre=max(a.documents, DOCUMENTS_BORNE))
    docs = tous[:a.documents]
    docs_borne = tous[:max(a.documents, DOCUMENTS_BORNE)]
    sources = sources_documents(docs)
    mag = MagasinR22(capacite_docs=a.capacite_docs, capacite_regions=a.capacite_regions,
                     politique=a.politique)

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(a.modele, local_files_only=True)
    modele = AutoModelForCausalLM.from_pretrained(
        a.modele, dtype=torch.bfloat16, local_files_only=True, device_map="cuda:0").eval()
    print(f"modèle chargé · {len(docs)} documents · {a.sections} sections · bras {noms}",
          flush=True)

    resultats = {c: [] for c in noms}
    for i, doc in enumerate(docs):
        mag.ingerer(doc["id"], doc["sections"])
        rng = random.Random(a.graine + i)
        prompts, metas = construire_bras(doc, mag, sources, rng, noms)
        for nom, texte in prompts.items():
            messages = [{"role": "system", "content": CONSIGNE},
                        {"role": "user", "content": texte}]
            enc = tok.apply_chat_template(messages, return_tensors="pt",
                                          add_generation_prompt=True)
            ids = enc["input_ids"][:, -a.max_entree:].to("cuda:0")
            att = enc["attention_mask"][:, -a.max_entree:].to("cuda:0")
            with torch.no_grad():
                sortie = modele.generate(ids, attention_mask=att, max_new_tokens=a.jetons,
                                         do_sample=False,
                                         pad_token_id=tok.pad_token_id or tok.eos_token_id)
            texte_sortie = tok.decode(sortie[0, ids.shape[1]:],
                                      skip_special_tokens=True).strip()
            meta = metas.get(nom, {})
            note = noter(texte_sortie, doc, nom, a.sections, meta)
            note.update({"id": doc["id"], "entree_jetons": int(ids.shape[1]),
                         "sortie": texte_sortie, "region_id": meta.get("region_id"),
                         "region_section": meta.get("region_section"),
                         "region_contient_fait": meta.get("region_contient_fait")})
            resultats[nom].append(note)
        if (i + 1) % 5 == 0:
            print(f"  {i + 1}/{len(docs)} documents", flush=True)

    resume = {}
    for nom, lignes in resultats.items():
        n = len(lignes)
        resume[nom] = {
            "n": n,
            "correct": round(sum(l["correct"] for l in lignes) / n, 4),
            "citation_juste": round(sum(l["citation_juste"] for l in lignes) / n, 4),
            "code_invente": round(sum(l["code_invente"] for l in lignes) / n, 4),
            "refus": round(sum(l["refus"] for l in lignes) / n, 4),
            "entree_jetons_moyen": round(sum(l["entree_jetons"] for l in lignes) / n, 1),
        }
    rec_cpu = None
    if "relecture" in resultats:
        lignes = resultats["relecture"]
        reussis = sum(1 for l in lignes if l.get("region_contient_fait") is True)
        rec_cpu = {"n": len(lignes), "reussis": reussis,
                   "taux": round(reussis / max(1, len(lignes)), 4)}
    controles_cpu = {
        "regions": controler_regions(docs),
        "eviction": (controler_eviction(docs) if len(docs) >= 3
                     else {"ok": True, "ignore": "moins de 3 documents"}),
        "borne_50": controler_borne_50(docs_borne, a.capacite_docs, a.capacite_regions),
        "recuperation_cpu": rec_cpu,
        "etat_magasin_fin": mag.etat_resume(),
    }
    res = {
        "schema": SCHEMA_MESURE, "version": 1, "date": datetime.date.today().isoformat(),
        "dispositif": {
            "modele": a.modele, "corpus": a.corpus, "documents": len(docs),
            "sections": a.sections, "conditions": noms, "jetons_sortie": a.jetons,
            "max_entree": a.max_entree, "graine": a.graine, "consigne": CONSIGNE,
            "question": QUESTION, "seuil_recuperation": a.seuil,
            "store": {"capacite_docs": a.capacite_docs,
                      "capacite_regions": a.capacite_regions,
                      "politique_eviction": a.politique, "unite_region": "phrase",
                      "contenu": "metadonnees + index inverse ; aucun texte stocke",
                      "declencheur": "BM25 k1=1.2 b=0.75 scope au doc_id courant"}},
        "resume": resume, "controles_cpu": controles_cpu, "details": resultats,
    }
    p = pathlib.Path(a.json or (RACINE / "reports/r22-store.json"))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1, allow_nan=False),
                 encoding="utf-8")
    print("\n| bras | correct | citation juste | code inventé | refus | jetons d'entrée |")
    print("|---|---:|---:|---:|---:|---:|")
    for nom in noms:
        r = resume[nom]
        print(f"| {nom} | {r['correct']:.3f} | {r['citation_juste']:.3f} "
              f"| {r['code_invente']:.3f} | {r['refus']:.3f} "
              f"| {r['entree_jetons_moyen']:.0f} |")
    print(f"\nJSON : {p}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--unite", action="store_true",
                      help="CPU sans torch/transformers : documents, bornes, éviction, contrôles")
    mode.add_argument("--mesure", action="store_true",
                      help="GPU1 : Qwen2.5-3B-Instruct bf16 greedy 64 jetons")
    ap.add_argument("--modele", default=MODELE_DEFAUT)
    ap.add_argument("--corpus", default=str(RACINE / "data/corpus_fr_litterature.txt"))
    ap.add_argument("--documents", type=int, default=30)
    ap.add_argument("--sections", type=int, default=12)
    ap.add_argument("--conditions", default=BRAS_DEFAUT)
    ap.add_argument("--jetons", type=int, default=64)
    ap.add_argument("--max-entree", type=int, default=6144)
    ap.add_argument("--graine", type=int, default=GRAINE_DEFAUT)
    ap.add_argument("--capacite-docs", type=int, default=CAPACITE_DOCS)
    ap.add_argument("--capacite-regions", type=int, default=CAPACITE_REGIONS)
    ap.add_argument("--politique", default=POLITIQUE_DEFAUT, choices=("lru", "fifo"))
    ap.add_argument("--seuil", type=float, default=SEUIL_RECUPERATION)
    ap.add_argument("--json", default=None,
                    help="chemin JSON (mesure ; dry-run pour --unite si fourni)")
    a = ap.parse_args()
    try:
        if a.unite:
            return mode_unite(a)
        return mode_mesure(a)
    except ValueError as e:
        print(f"erreur : {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
