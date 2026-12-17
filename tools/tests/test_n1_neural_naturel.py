#!/usr/bin/env python3
"""test_n1_neural_naturel.py — corpus naturel 10× : format RSN1, exclusions, longueur,
sources multiples, holdout externe et non-fuite (sans torch, <30 s).

Le test construit un mini-corpus (quotas/plafonds réduits) pour vérifier le
comportement du générateur et de la normalisation sans relire 45 000 lignes ; puis,
si `work/n1-naturel-10x/` existe, il contrôle le corpus complet via ses stats et son
manifeste d'empreintes (`empreintes.json`) + les 500 lignes de test_externe.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import tempfile
import time

RACINE = pathlib.Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import normaliser  # noqa: E402
from tools.n1_neural_rsn import _jeu_reel_exclu, lire_compact, rendre_compact  # noqa: E402
from tools.n1_neural_naturel import (MAXLEN_DEFAUT, SPLITS, construire_corpus,  # noqa: E402
                                     decouper_phrases, doc_wiki_externe, doc_wiki_tenu,
                                     doc_wiki_train, longueur_qr, normaliser_champ,
                                     normaliser_corpus, normaliser_corps, normaliser_role,
                                     texte_acceptable)


def _hc(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def test_filtres_et_normalisation():
    assert texte_acceptable("Le chat dort paisiblement sur le toit ce matin.")
    for mauvais in ("Trop court.", "Un deux trois quatre.",
                    "Le chat 12345 dort sur le toit ce matin.",
                    "Le chat | dort sur le toit ce matin.",
                    "a" * 200):
        assert not texte_acceptable(mauvais), mauvais
    assert decouper_phrases("  Bonjour   tout le monde. Comment allez-vous ? ") == [
        "Bonjour tout le monde.", "Comment allez-vous ?"]

    # normalisation rôles/forme/cible documentée
    assert normaliser_role("qualité") == "qualite"
    assert normaliser_role("complément") == "complement"
    assert normaliser_role("groupe nominal") == "groupe_nominal"
    assert normaliser_role("Agent") == "agent"
    assert normaliser_champ("L’été  de  demain") == "L'été de demain"
    corps = [
        {"type": "predication", "role": "qualité", "forme": "l’été", "cible": "chaud"},
        {"type": "predication", "role": "groupe nominal", "forme": "le chat", "cible": "dort"},
        {"type": "predication", "role": "complément", "forme": "sur le toit", "cible": "dort"},
    ]
    nc, ch = normaliser_corps(corps)
    assert ch == {"role": 3, "forme": 1, "cible": 0}, ch
    assert [b["role"] for b in nc] == ["complement", "groupe_nominal", "qualite"]
    assert nc[2]["forme"] == "l'été"
    compact = rendre_compact(nc)
    assert compact.startswith("RSN1|")
    assert lire_compact(compact) == nc
    try:
        rendre_compact([{"type": "predication", "role": "agent", "forme": "a|b", "cible": "c"}])
    except ValueError:
        pass
    else:
        raise AssertionError("caractère interdit accepté par rendre_compact")

    # seaux wiki : déterministes et disjoints train / tenu / externe
    vu_train = vu_tenu = vu_ext = False
    for i in range(5000):
        t = f"Titre de test {i}"
        if doc_wiki_externe(t):
            assert doc_wiki_tenu(t) and not doc_wiki_train(t), t
            vu_ext = True
        elif doc_wiki_tenu(t):
            assert not doc_wiki_train(t), t
            vu_tenu = True
        if doc_wiki_train(t):
            assert not doc_wiki_tenu(t), t
            vu_train = True
        if vu_train and vu_tenu and vu_ext:
            break
    assert vu_train and vu_tenu and vu_ext
    print("OK filtres/normalisation/holdout wiki")


def test_mini_corpus():
    exclus = _jeu_reel_exclu()
    quotas = {"train": 120, "val": 30, "test": 30, "test_externe": 40}
    plafonds = {
        "litt_train_paragraphes": 60,
        "litt_val_paragraphes": 100,
        "litt_test_paragraphes": 100,
        "litt_litterature_paragraphes": 30,
        "wiki_train_articles": 150,
        "wiki_externe_articles": 100,
        "wiki_lignes_max": 40000,
        "corpus_fr_val_lignes": 400,
    }
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        meta = construire_corpus(d, seed=7, quotas=quotas, plafonds=plafonds,
                                 budget_secondes=25)
        par_split = {}
        for s in SPLITS:
            raw_p, norm_p = root / f"{s}.jsonl", root / f"{s}_norm.jsonl"
            assert raw_p.exists() and norm_p.exists(), s
            raw = [json.loads(l) for l in raw_p.read_text(encoding="utf-8").splitlines() if l.strip()]
            norm = [json.loads(l) for l in norm_p.read_text(encoding="utf-8").splitlines() if l.strip()]
            assert len(raw) == len(norm) == meta["stats"][s]["n"], (s, len(raw))
            assert [r["id"] for r in raw] == [r["id"] for r in norm]
            par_split[s] = raw
            for r in raw:
                for k in ("id", "texte", "compact", "corps", "roles", "template",
                          "split", "longueur", "source", "document"):
                    assert k in r, (s, k)
                assert r["split"] == s and r["template"] == "naturel"
                assert r["compact"].startswith("RSN1|")
                assert lire_compact(r["compact"]) == r["corps"], r["id"]
                assert r["roles"] == sorted({c["role"] for c in r["corps"]})
                assert r["longueur"] == longueur_qr(r["texte"], r["compact"])
                assert r["longueur"] <= MAXLEN_DEFAUT, (r["id"], r["longueur"])
                assert 25 <= len(r["texte"]) <= 180 and len(r["texte"].split()) >= 5
                assert r["source"] and r["document"]
                assert normaliser(r["texte"]) not in exclus, r["id"]
            for r in norm:
                assert r["compact"].startswith("RSN1|")
                assert lire_compact(r["compact"]) == r["corps"], r["id"]
                assert r["longueur"] == longueur_qr(r["texte"], r["compact"]) <= MAXLEN_DEFAUT
                assert all(re.fullmatch(r"[a-z0-9_]+", c["role"]) for c in r["corps"]), r["id"]
        # sources multiples
        assert len({r["source"] for r in par_split["train"]}) >= 2, "train mono-source"
        assert len({r["source"] for r in par_split["test_externe"]}) >= 3, "externe mono-source"
        assert len(meta["sources_par_split"]["train"]) >= 2
        # ids et textes normalisés disjoints entre tous les splits
        ids = {s: {r["id"] for r in par_split[s]} for s in SPLITS}
        cles = {s: {normaliser(r["texte"]) for r in par_split[s]} for s in SPLITS}
        for i, s1 in enumerate(SPLITS):
            for s2 in SPLITS[i + 1:]:
                assert not (ids[s1] & ids[s2]), (s1, s2)
                assert not (cles[s1] & cles[s2]), (s1, s2)
        # test externe : documents wiki tenus à l'écart, absents du train ; sources
        # externes hors train
        train_docs = {r["document"] for r in par_split["train"]
                      if r["source"] == "data/wiki_fr/articles.txt"}
        ext_wiki = [r for r in par_split["test_externe"]
                    if r["source"] == "data/wiki_fr/articles.txt"]
        for r in ext_wiki:
            assert doc_wiki_tenu(r["document"]) and not doc_wiki_train(r["document"])
            assert r["document"] not in train_docs
        src_train = set(meta["sources_par_split"]["train"])
        src_ext = set(meta["sources_par_split"]["test_externe"])
        assert not ((src_ext - {"data/wiki_fr/articles.txt"}) & src_train), (src_ext, src_train)

        # normalisation : bruts intacts, stats de faits, mapping mesuré
        av_raw = {s: (root / f"{s}.jsonl").read_bytes() for s in SPLITS}
        av_norm = {s: (root / f"{s}_norm.jsonl").read_bytes() for s in SPLITS}
        st = normaliser_corpus(d)
        assert av_raw == {s: (root / f"{s}.jsonl").read_bytes() for s in SPLITS}, "brut modifié"
        assert av_norm == {s: (root / f"{s}_norm.jsonl").read_bytes() for s in SPLITS}, "norm non idempotent"
        assert st["global"]["faits"] > 0
        assert st["global"]["faits_role_normalise"] > 0
        assert "taux_faits_role_normalise" in st["global"]
        assert st["global"]["faits_affectes"] >= st["global"]["faits_role_normalise"]
        mb = st["mapping_brut_vers_normalise"]
        assert mb.get("qualité", {}).get("qualite", 0) > 0, mb
        meta2 = json.loads((root / "corpus.json").read_text(encoding="utf-8"))
        assert meta2["normalisation"]["global"]["faits"] == st["global"]["faits"]
        assert (root / "empreintes.json").exists()
    print("OK mini-corpus : format, exclusions, longueur, sources, holdout, non-fuite, normalisation")


def test_corpus_complet():
    d = RACINE / "work/n1-naturel-10x"
    cj = d / "corpus.json"
    if not cj.exists():
        print("SKIP corpus complet absent (work/n1-naturel-10x/corpus.json)")
        return
    meta = json.loads(cj.read_text(encoding="utf-8"))
    emp = json.loads((d / "empreintes.json").read_text(encoding="utf-8"))
    exclus = _jeu_reel_exclu()
    n = {s: meta["stats"][s]["n"] for s in SPLITS}
    assert meta["maxlen"] <= 288 and meta["maxlen"] == 288
    assert n["train"] >= 40000, n
    assert n["val"] == 1000 and n["test"] == 1000, n
    assert 450 <= n["test_externe"] <= 550, n
    for s in SPLITS:
        assert 0 < meta["stats"][s]["longueur_max"] <= meta["maxlen"], (s, meta["stats"][s]["longueur_max"])
        for nom in (f"{s}.jsonl", f"{s}_norm.jsonl"):
            p = d / nom
            assert p.exists(), nom
            assert p.read_bytes().count(b"\n") == n[s], (nom, n[s])
        assert emp["splits"][s]["n"] == n[s]
        assert len(emp["splits"][s]["ids"]) == n[s], s
        assert len(emp["splits"][s]["textes"]) == n[s], s

    text_sets = {s: set(emp["splits"][s]["textes"]) for s in SPLITS}
    id_sets = {s: set(emp["splits"][s]["ids"]) for s in SPLITS}
    # exclusion stricte des clés réelles (61 gold + 5 EN, union normalisée) partout
    for cle in exclus:
        h = _hc(cle)
        for s in SPLITS:
            assert h not in text_sets[s], (s, cle)
    # non-fuite : tous les splits disjoints (ids et textes normalisés)
    for i, s1 in enumerate(SPLITS):
        for s2 in SPLITS[i + 1:]:
            assert not (text_sets[s1] & text_sets[s2]), (s1, s2)
            assert not (id_sets[s1] & id_sets[s2]), (s1, s2)

    # sources multiples (stats + lignes externes)
    assert len(meta["sources_par_split"]["train"]) >= 2
    assert len(meta["sources_par_split"]["test_externe"]) >= 3
    ext = [json.loads(l) for l in (d / "test_externe.jsonl").read_text(encoding="utf-8").splitlines()
           if l.strip()]
    assert len(ext) == n["test_externe"]
    for r in ext:
        assert r["compact"].startswith("RSN1|")
        assert lire_compact(r["compact"]) == r["corps"], r["id"]
        assert r["longueur"] == longueur_qr(r["texte"], r["compact"]) <= meta["maxlen"]
        assert 25 <= len(r["texte"]) <= 180 and len(r["texte"].split()) >= 5
        assert normaliser(r["texte"]) not in exclus
        assert r["source"] and r["document"]
        ht = _hc(normaliser(r["texte"]))
        assert ht not in text_sets["train"] and ht not in text_sets["val"]
        assert ht not in text_sets["test"] and ht in text_sets["test_externe"]
        assert _hc(r["id"]) not in id_sets["train"]
    assert len({r["source"] for r in ext}) >= 3

    # normalisation : stats présentes, exemple de ligne normalisée valide
    norm = meta["normalisation"]
    assert norm["global"]["faits"] > 0
    assert norm["global"]["faits_role_normalise"] > 0
    assert "taux_faits_role_normalise" in norm["global"]
    mb = norm["mapping_brut_vers_normalise"]
    assert any(brut != nr for brut, d2 in mb.items() for nr in d2), "aucun rôle normalisé"
    assert norm["mapping_roles"] and all(re.fullmatch(r"[a-z0-9_]+", k)
                                         for k in norm["mapping_roles"])
    for s in SPLITS:
        prem = json.loads((d / f"{s}_norm.jsonl").read_text(encoding="utf-8").splitlines()[0])
        assert lire_compact(prem["compact"]) == prem["corps"], prem["id"]
        assert all(re.fullmatch(r"[a-z0-9_]+", c["role"]) for c in prem["corps"])
    print(f"OK corpus complet : n={n}, maxlen={meta['maxlen']}, "
          f"sources train={meta['sources_par_split']['train']}, "
          f"ext={meta['sources_par_split']['test_externe']}")


def main():
    t0 = time.time()
    test_filtres_et_normalisation()
    test_mini_corpus()
    test_corpus_complet()
    print(f"N1 neural naturel : 3/3 tests (sans torch) en {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
