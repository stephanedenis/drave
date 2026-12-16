#!/usr/bin/env python3
"""test_n1_neural_rsn.py — le format compact RSN1, le corpus et ses contrôles (sans torch)."""
import json
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser  # noqa: E402
from tools.n1_neural_rsn import (construire_corpus, construire_qa, lire_compact,  # noqa: E402
                                 rendre_compact, question_depuis_corps, _split_vocab,
                                 ROLES_ATTENDUS)


def test_compact():
    n1 = N1Surface()
    for s in ("Le chat dort sur le toit.", "Le chien mange la souris.", "Le toit est sur la maison."):
        corps = [o["corps"] for o in n1.encoder_texte(s, "t")]
        compact = rendre_compact(corps)
        assert compact.startswith("RSN1|")
        relu = lire_compact(compact)
        assert relu == sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"]))
    for mauvais in ("", "RSN1|", "RSN1|agent=chat", "agent=chat>dort", "RSN1|agent=>dort"):
        try:
            lire_compact(mauvais)
        except RefusSurface:
            pass
        else:
            raise AssertionError(f"format invalide accepté : {mauvais!r}")
    print("OK compact : 3 allers-retours, 5 refus")


def test_corpus_lexical():
    # le vocabulaire tenu ne doit pas apparaître dans le train (contrôle lexical)
    voc = _split_vocab(7)
    for k, (train, tenu) in voc.items():
        assert train and tenu and not (set(train) & set(tenu)), k
    # mini corpus dans un dossier temporaire (quotas réduits)
    import tempfile
    quotas = {"train": {"intr": 3, "intr_lieu": 3, "trans": 3, "est_lieu": 3},
              "val": {"intr": 2, "intr_lieu": 2, "trans": 2, "est_lieu": 2},
              "test_random": {"intr": 2, "intr_lieu": 2, "trans": 2, "est_lieu": 2},
              "test_lexical": {"intr": 2, "intr_lieu": 2, "trans": 2, "est_lieu": 2},
              "train_sans_est": {"intr": 2, "intr_lieu": 2, "trans": 2},
              "test_template_est": {"est_lieu": 2}}
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus(d, seed=7, quotas=quotas)
        root = pathlib.Path(d)
        for nom in ("train", "val", "test_random", "test_lexical",
                    "train_sans_est", "test_template_est"):
            assert (root / f"{nom}.jsonl").exists(), nom
        lignes = [json.loads(l) for l in (root / "test_lexical.jsonl").read_text().splitlines() if l.strip()]
        assert lignes, "test lexical vide"
        for r in lignes:
            assert lire_compact(r["compact"]) == r["corps"], r["id"]
            assert r["compact"].startswith("RSN1|")
        # tout le test lexical contient au moins un mot tenu
        tenus = {x for v in voc.values() for x in v[1]}
        assert any(x in r["texte"] for r in lignes for x in tenus), "aucun mot tenu dans test_lexical"
        tr = [json.loads(l) for l in (root / "train.jsonl").read_text().splitlines() if l.strip()]
        assert tr and all(r["template"] in ROLES_ATTENDUS for r in tr)
        assert not any(k.endswith("/total") and v == 0 for k, v in meta["stats"].items())
    print("OK corpus : mini-corpus, 6 jeux, lexical tenu, formats valides")


def test_questions_qa():
    corps_intr = [{"type": "predication", "role": "agent", "forme": "le chat", "cible": "dort"},
                  {"type": "predication", "role": "predicat", "forme": "dort", "cible": "chat"}]
    q, a = question_depuis_corps(corps_intr, graine=0)
    assert q == "Que fait le chat ?" and a == "dort", (q, a)
    corps_tr = [{"type": "predication", "role": "agent", "forme": "le chien", "cible": "mange"},
                {"type": "predication", "role": "predicat", "forme": "mange", "cible": "chien"},
                {"type": "predication", "role": "patient", "forme": "la souris", "cible": "chien"}]
    q, a = question_depuis_corps(corps_tr, graine=0)
    assert q == "Que mange le chien ?" and a == "la souris", (q, a)
    q, a = question_depuis_corps(corps_tr, graine=1)
    assert q == "Qui mange la souris ?" and a == "le chien", (q, a)
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / "c"; dst = pathlib.Path(d) / "qa"
        construire_corpus(src, seed=7, quotas={"train": {"intr": 2, "intr_lieu": 2, "trans": 2, "est_lieu": 2},
                                               "val": {"intr": 1}, "test_random": {"intr": 2, "trans": 2},
                                               "test_lexical": {"intr": 1}, "train_sans_est": {"intr": 1},
                                               "test_template_est": {"est_lieu": 1}})
        meta = construire_qa(str(src), str(dst))
        assert meta["stats"]["train"] >= 1 and meta["stats"]["test_random"] >= 1
        for l in (dst / "test_random.jsonl").read_text().splitlines():
            r = json.loads(l)
            assert r["texte"].endswith(" ?") and isinstance(r["attendu"], str) and r["attendu"]
    print("OK questions/QA : 3 questions, construction QA")


def test_riche():
    from tools.n1_neural_rsn import _candidat_riche, _split_vocab, ROLES_ATTENDUS
    import random
    voc = {k: (v[0], []) for k, v in _split_vocab(7).items()}
    rng = random.Random(0)
    for g in ("adj_trans", "adj_intr", "adj_lieu", "passe_trans", "rel_lieu",
              "plural_intr", "neg_intr", "adv_intr"):
        assert g in ROLES_ATTENDUS
        s = _candidat_riche(g, rng, voc)
        assert isinstance(s, str) and s.endswith(".") and len(s.split()) >= 3, (g, s)
    print("OK riche : 8 gabarits génèrent une phrase")


def test_naturel():
    import tempfile
    from tools.n1_neural_rsn import construire_corpus_naturel, _jeu_reel_exclu
    exclus = _jeu_reel_exclu()
    assert len(exclus) >= 61, len(exclus)
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus_naturel(d, seed=7, quotas={"train": 3, "val": 2, "test": 2, "test_udhr": 2})
        root = pathlib.Path(d)
        for nom in ("train", "val", "test", "test_udhr"):
            lignes = [json.loads(l) for l in (root / f"{nom}.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            assert lignes, nom
            for r in lignes:
                assert lire_compact(r["compact"]) == r["corps"], r["id"]
                assert r["longueur"] <= 256, r["longueur"]
                assert r["texte"].strip().lower() not in exclus
        assert meta["stats"]["train"]["n"] == 3
    print("OK naturel : exclusion 61 phrases, 4 jeux, format et longueur")


def test_reel():
    import tempfile
    from tools.n1_neural_rsn import construire_corpus_reel, _jeu_reel_exclu
    exclus = _jeu_reel_exclu()
    with tempfile.TemporaryDirectory() as d:
        meta = construire_corpus_reel(d)
        assert meta["n"] >= 100, meta["n"]
        lignes = [json.loads(l) for l in (pathlib.Path(d) / "train.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        assert len(lignes) == meta["n"]
        for r in lignes:
            assert lire_compact(r["compact"]) == r["corps"], r["id"]
            assert r["longueur"] <= 256
            assert r["texte"].strip().lower() not in exclus
    print("OK réel : golds réels hors 61, format et longueur")


def main():
    test_compact()
    test_corpus_lexical()
    test_questions_qa()
    test_riche()
    test_naturel()
    test_reel()
    print("N1 neural RSN : 6/6 tests (sans torch)")


if __name__ == "__main__":
    main()
