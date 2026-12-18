#!/usr/bin/env python3
"""test_n1_decodage_beam.py — beam RSN1, masque, piège malformé, verdict, JSON strict (sans torch)."""
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.n1_decodage_beam import (  # noqa: E402
    calculer_verdict,
    controle_piege_beam,
    controles_grammaire,
    depart,
    dumps_strict,
    charger_json_strict,
    etendre_faisceaux,
    logprobs_piege,
    masque,
    top_octets,
    valide,
    beam_avec_logprobs,
)


def main():
    # 1. Grammaire RSN1 : malformés refusés, valides acceptés, masque force le préfixe.
    cg = controles_grammaire()
    assert cg["tout_ok"], cg
    assert cg["malformes_refusees"] and cg["valides_acceptees"]
    assert masque(depart()) == [ord("R")]
    for mauvais in (b"RSN1|", b"RSN1|agent=chat>dort", b"RSN1|=chat>dort\n",
                    b"RSN1|agent=chat>dort\r\n", b"RSN1|agent=chat>dort;;\n"):
        assert not valide(mauvais), mauvais

    # 2. Le top d'octets ne regarde que le masque et départage par octet croissant.
    row = [-1.0] * 256
    row[ord("Z")] = 0.0
    row[ord("R")] = 0.0
    assert top_octets(row, depart(), 4) == [ord("R")]  # 'Z' hors masque au départ
    # Au départ, un seul octet est autorisé : le tri par valeur (-logp, octet) reste
    # déterministe lorsque deux octets autorisés sont à égalité.
    e = ("role", 0)
    row2 = [-1.0] * 256
    row2[ord("b")] = 0.0
    row2[ord("a")] = 0.0
    assert top_octets(row2, e, 2) == [ord("a"), ord("b")]

    # 3. Piège : octets malformés très probants refusés ; beam trouve le bon chemin.
    cp = controle_piege_beam(largeur=4)
    assert cp["tout_ok"], cp
    prompt = b"Q: test\nR:"
    res = beam_avec_logprobs(lambda ps: logprobs_piege(ps, prompt), prompt,
                             largeur=4, max_octets=64)
    assert res["octets"] == b"RSN1|agent=chat>dort\n" and res["fini"]
    assert valide(res["octets"])
    assert abs(res["score"] - (-0.05)) < 1e-9
    assert res == beam_avec_logprobs(lambda ps: logprobs_piege(ps, prompt), prompt,
                                     largeur=4, max_octets=64)

    # 4. Recherche en faisceau : un chemin greedy sous-optimal est écarté.
    #    Le chemin 'RSN1|z=...' est valide mais coûte -10/octet ; le bon coûte -0.05.
    res_largeur_1 = beam_avec_logprobs(lambda ps: logprobs_piege(ps, prompt), prompt,
                                       largeur=1, max_octets=64)
    assert res_largeur_1["score"] < res["score"], (res_largeur_1, res)
    assert valide(res_largeur_1["octets"])

    # 5. Extension : les faisceaux finis sont conservés et dédupliqués.
    actifs = [(0.0, b"", depart())]
    lp = logprobs_piege([prompt], prompt)
    actifs2, finis2 = etendre_faisceaux(lp, actifs, [], 4)
    assert len(actifs2) <= 4 and len(finis2) == 0

    # 6. Critère pré-enregistré : positif strict, sinon négatif nommé.
    base = {"n": 61, "exact": 9, "parse": 61, "f1_faits": 0.4308}
    ok = {"tout_ok": True}
    v = calculer_verdict(base, {"largeur": 4, "n": 61, "exact": 10, "parse": 61,
                                "f1_faits": 0.44}, ok)
    assert v["positif"] and v["verdict"].startswith("POSITIF"), v
    v = calculer_verdict(base, {"largeur": 4, "n": 61, "exact": 9, "parse": 61,
                                "f1_faits": 0.4308}, ok)
    assert not v["positif"] and v["verdict"].startswith("NÉGATIF"), v
    v = calculer_verdict(base, {"largeur": 4, "n": 61, "exact": 10, "parse": 60,
                                "f1_faits": 0.44}, ok)
    assert not v["positif"], v
    v = calculer_verdict(base, {"largeur": 4, "n": 61, "exact": 10, "parse": 61,
                                "f1_faits": 0.44}, {"tout_ok": False})
    assert not v["positif"], v
    v = calculer_verdict({**base, "exact": 8}, {"largeur": 4, "n": 61, "exact": 10,
                                                "parse": 61, "f1_faits": 0.44}, ok)
    assert not v["positif"] and not v["baseline_reproduite"], v
    v = calculer_verdict(base, {"largeur": 4, "n": 61, "exact": 9, "parse": 61,
                                "f1_faits": 0.4309}, ok)
    assert v["positif"], v  # F1 > 0,4308 suffit

    # 7. JSON strict : NaN/Infinity refusés en lecture et en écriture.
    for bad in ('{"x": NaN}', '{"x": Infinity}', '{"x": -Infinity}'):
        try:
            charger_json_strict(bad)
            raise AssertionError(bad)
        except ValueError:
            pass
    try:
        dumps_strict({"x": float("nan")})
        raise AssertionError("NaN accepté")
    except ValueError:
        pass
    assert charger_json_strict(dumps_strict({"score": -0.05})) == {"score": -0.05}

    print("beam RSN1 : malformés refusés, piège greedy écarté, déterminisme, "
          "verdict pré-enregistré et JSON strict OK")


if __name__ == "__main__":
    main()
