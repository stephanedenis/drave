#!/usr/bin/env python3
"""Tests rapides de l'orchestrateur N4.12 `tools/n4_robustesse.py`."""
from __future__ import annotations

import json
import pathlib
import sys

import pytest

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools import n4_robustesse as r  # noqa: E402


def _resume_synthetique(par_exact: dict[str, int]) -> dict:
    e80 = r.charger_jsonl(r.E80)
    mapping = {e["q"]: e["regle"] for e in e80}
    details = []
    for regle in r.REGLES_ORDRE:
        items = [e for e in e80 if e["regle"] == regle]
        k = par_exact[regle]
        for i, e in enumerate(items):
            ok = i < k
            details.append({
                "q": e["q"], "attendu": e["r"],
                "obtenu": e["r"] if ok else "faux",
                "prefixe": ok, "exact": ok,
            })
    return r.resumer_eval(details, mapping)


def test_donnees_et_fuite():
    stats = r.statistiques_donnees()
    assert stats["n_train"] == 784
    assert stats["n_e80"] == 80
    assert stats["train_par_regle"] == {regle: 98 for regle in r.REGLES_ORDRE}
    assert stats["e80_par_regle"] == {regle: 10 for regle in r.REGLES_ORDRE}
    assert len(stats["mots_tenus"]) == 10
    assert stats["fuite"]["occurrences_train"] == 0
    assert stats["fuite"]["fuite"] is False
    assert stats["fuite"]["occurrences_par_mot"] == {}


def test_verifier_fuite_detecte_une_fuite():
    train = [{"q": "Répète : forêt", "r": "forêt"}]
    res = r.verifier_fuite(train, ["forêt", "tour"])
    assert res["fuite"] is True
    assert res["occurrences_train"] == 1
    assert res["occurrences_par_mot"] == {"forêt": 1}


def test_resumer_eval_global_et_par_regle():
    attendu = {
        "repete": 9, "maj": 7, "min": 8, "deux": 10,
        "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 10,
    }
    res = _resume_synthetique(attendu)
    assert res["n"] == 80
    assert res["exact_n"] == 73
    assert res["exact"] == "73/80"
    assert res["exact_pct"] == 91.25
    assert res["prefixe_n"] == 73
    assert list(res["par_regle"]) == r.REGLES_ORDRE
    for regle, n in attendu.items():
        bloc = res["par_regle"][regle]
        assert bloc["n"] == 10
        assert bloc["exact_n"] == n
        assert bloc["exact"] == f"{n}/10"


def test_verdict_bras_porte_et_negatif_nomme():
    ok = r.verdict_bras("B", 64)
    assert ok["porte"] is True
    assert ok["negatif_nomme"] is None
    assert r.verdict_bras("A", 80)["porte"] is True

    ko = r.verdict_bras("A", 63)
    assert ko["porte"] is False
    assert "Bras A" in ko["negatif_nomme"]
    assert "63/80" in ko["negatif_nomme"]
    assert "sous la porte" in ko["negatif_nomme"]
    assert r.verdict_bras("A", 0)["porte"] is False


def test_preregistrement_horodate_et_contient_les_deux_bras():
    stats = r.statistiques_donnees()
    hashes = {"corpus": "c", "e80": "e", "sft_natif": "s", "eval_split": "v"}
    texte = r.texte_preregistrement("2026-12-18 17:00:00 UTC", hashes, stats)
    assert "2026-12-18 17:00:00 UTC" in texte
    assert "**A — capacité**" in texte
    assert "**B — stabilité**" in texte
    assert "800" in texte and "1 200" in texte
    assert "≥ 64/80" in texte
    assert "80 %" in texte
    assert "négatif nommé" in texte
    assert "0 occurrence" in texte
    assert "work/n2ac/mix1024-60k.pt" in texte
    assert "work/nuit-26-11/q28.pt" in texte
    initial = r.texte_rapport_initial(texte)
    assert texte in initial
    assert "avant" in initial.splitlines()[2].lower()


def test_ordre_temporel_strict():
    assert r.ordre_temporel_strict(
        "2026-12-18 17:00:00 UTC", "2026-12-18 17:00:01 UTC"
    ) is True
    assert r.ordre_temporel_strict(
        "2026-12-18 17:00:00 UTC", "2026-12-18 17:00:00 UTC"
    ) is False
    assert r.ordre_temporel_strict(
        "2026-12-18 17:00:01 UTC", "2026-12-18 17:00:00 UTC"
    ) is False


def test_ecrire_json_strict(tmp_path):
    bon = tmp_path / "bon.json"
    r.ecrire_json_strict(bon, {"a": 1, "b": [True, None, "é"]})
    assert json.loads(bon.read_text(encoding="utf-8")) == {"a": 1, "b": [True, None, "é"]}
    with pytest.raises(ValueError):
        r.ecrire_json_strict(tmp_path / "mauvais.json", {"x": float("nan")})


def test_rapport_fiche_10_lignes_et_negatif_nomme():
    par_a = {
        "repete": 9, "maj": 7, "min": 8, "deux": 10,
        "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 0,
    }
    par_b = {
        "repete": 9, "maj": 7, "min": 8, "deux": 10,
        "parentheses": 10, "guillemets": 10, "crochets": 9, "trois_fois": 10,
    }
    zero = _resume_synthetique({regle: 0 for regle in r.REGLES_ORDRE})
    res = {
        "bras": {
            "A": {
                "titre": "Bras A — capacité 34 M, 800 pas",
                "eval": _resume_synthetique(par_a), "porte": False,
            },
            "B": {
                "titre": "Bras B — stabilité 142 M (q28), 1 200 pas",
                "eval": _resume_synthetique(par_b), "porte": True,
            },
        },
        "controles": {
            "base_q28_non_entrainee": {"titre": "Base q28", "eval": zero},
            "base_34m_init": {"titre": "Base 34M", "eval": zero},
            "fuite": {"occurrences_train": 0, "occurrences_par_mot": {}, "fuite": False},
        },
        "reference_n4_11": None,
        "manifeste": {
            "pre_enregistrement": {
                "horodatage_utc": "2026-12-18 17:00:00 UTC",
                "sha256_preregistrement": "abc",
                "sha256_rapport_pre_enregistrement": "def",
            },
            "bras": {
                "A": {
                    "debut_entrainement_utc": "2026-12-18 17:00:10 UTC",
                    "fin_entrainement_utc": "2026-12-18 17:00:20 UTC",
                    "fin_eval_utc": "2026-12-18 17:00:30 UTC",
                },
                "B": {
                    "debut_entrainement_utc": "2026-12-18 17:00:40 UTC",
                    "fin_entrainement_utc": "2026-12-18 17:01:00 UTC",
                    "fin_eval_utc": "2026-12-18 17:01:10 UTC",
                },
            },
        },
    }
    prereg = "## 0. Pré-enregistrement\n\ncontenu gelé\n"
    rapport = r.texte_rapport(res, prereg)
    lignes = rapport.splitlines()
    assert len(lignes) >= 10
    tete = "\n".join(lignes[:10])
    assert "**Chiffre**" in tete
    assert "**Mesure**" in tete
    assert "**Dispositif**" in tete
    assert "**Contrôle négatif**" in tete
    assert "**Ce qui pourrait le rendre faux**" in tete
    assert "63/80" in tete
    assert "73/80" in tete
    assert "négatif nommé" in rapport
    assert "**négatif nommé** — bras A" in rapport
    assert prereg in rapport
    assert "| `repete` |" in rapport
    assert "| `trois_fois` |" in rapport


def test_artefacts_finaux_si_presents():
    if not r.JSON_RESULTATS.exists() or not r.RAPPORT.exists():
        return
    texte_json = r.JSON_RESULTATS.read_text(encoding="utf-8")

    def refuse_constante(x):
        raise ValueError(f"constante non stricte: {x}")

    res = json.loads(texte_json, parse_constant=refuse_constante)
    assert res["ligne_roadmap"] == "N4"
    assert set(res["bras"]) == {"A", "B"}
    for lettre in ("A", "B"):
        bras = res["bras"][lettre]
        ev = bras["eval"]
        assert ev["n"] == 80
        assert ev["exact_n"] == sum(b["exact_n"] for b in ev["par_regle"].values())
        assert ev["prefixe_n"] == sum(b["prefixe_n"] for b in ev["par_regle"].values())
        assert list(ev["par_regle"]) == r.REGLES_ORDRE
        assert all(b["n"] == 10 for b in ev["par_regle"].values())
        assert bras["porte"] == (ev["exact_n"] >= 64)
    for cle in ("base_q28_non_entrainee", "base_34m_init"):
        assert res["controles"][cle]["eval"]["exact_n"] <= 8
    assert res["controles"]["fuite"]["fuite"] is False
    assert res["controles"]["fuite"]["occurrences_train"] == 0

    prereg = (r.WORK / "preregistrement.md").read_text(encoding="utf-8")
    manifest = json.loads((r.WORK / "manifest.json").read_text(encoding="utf-8"))
    p = manifest["pre_enregistrement"]
    assert r.sha256(r.WORK / "preregistrement.md") == p["sha256_preregistrement"]
    assert r.ordre_temporel_strict(
        p["horodatage_utc"], manifest["bras"]["A"]["debut_entrainement_utc"]
    )
    assert r.ordre_temporel_strict(
        p["horodatage_utc"], manifest["bras"]["B"]["debut_entrainement_utc"]
    )
    rapport = r.RAPPORT.read_text(encoding="utf-8")
    assert prereg in rapport
    if res.get("reference_n4_11"):
        assert "Comparaison à la référence N4.11" in rapport
    tete = "\n".join(rapport.splitlines()[:10])
    for marque in ("**Chiffre**", "**Mesure**", "**Dispositif**",
                   "**Contrôle négatif**", "**Ce qui pourrait le rendre faux**"):
        assert marque in tete
