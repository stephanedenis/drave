#!/usr/bin/env python3
"""test_n1_decodage_roles.py — masque de rôles connus, automate et JSON strict (sans torch)."""
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.n1_decodage_roles import (  # noqa: E402
    ROLES_N1_CONNUS,
    AutomateRoles,
    charger_json_strict,
    controles_negatifs,
    dumps_strict,
    octets_entree,
)


def main():
    auto = AutomateRoles()
    assert "agent" in ROLES_N1_CONNUS and "groupe nominal" in ROLES_N1_CONNUS
    assert len(ROLES_N1_CONNUS) == 25

    # Chaînes valides acceptées, chaînes malformées ou rôles inconnus refusés.
    bons = [
        b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
        "RSN1|qualité=qui dort sur le toit>réveille\n".encode("utf-8"),
        b"RSN1|groupe nominal=le chat>dort\n",
        b"RSN1|agent=le chat>dort;but=manger>chat\n",
    ]
    assert all(auto.valide(s) for s in bons)
    # Un ';' final ouvre un champ rôle vide : non terminal, donc invalide.
    assert not auto.valide(b"RSN1|agent=le chat>dort;")

    inconnus = [
        b"RSN1|sujet=le chat>dort\n",
        b"RSN1|objet=le chat>dort\n",
        b"RSN1|agentx=le chat>dort\n",
        b"RSN1|role_inconnu=le chat>dort\n",
    ]
    mauvais = [
        b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
        b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
        b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n",
        b"RSN1|agent=chat>dort;=x>y\n", b"RSN1|agent=chat =dort\n",
        b"RSN1|agent=chat>dort\r\n",
    ]
    for s in inconnus:
        assert not auto.valide(s), s
        etat = auto.depart()
        for b in s:
            if b in auto.masque(etat):
                etat = auto.transition(etat, b)
            else:
                etat = None
                break
        assert etat is None, s
    for s in mauvais:
        assert not auto.valide(s), s

    # Masque : préfixe forcé, rôle construit par préfixes connus seulement.
    assert auto.masque(auto.depart()) == [ord("R")]
    etat = auto.alimenter(auto.depart(), b"RSN1|")
    assert etat == ("role", b"")
    m = auto.masque(etat)
    assert ord("a") in m and ord("p") in m and ord("o") not in m
    assert ord("=") not in m and ord(";") not in m and ord("\n") not in m
    # 'age' est préfixe de 'agent' mais pas un rôle complet : '=' interdit.
    e = auto.alimenter(etat, b"age")
    assert e == ("role", b"age")
    assert ord("n") in auto.masque(e) and ord("=") not in auto.masque(e)
    e2 = auto.transition(e, ord("n"))
    assert e2 == ("role", b"agen")
    assert ord("t") in auto.masque(e2)
    e3 = auto.transition(e2, ord("t"))
    assert ord("=") in auto.masque(e3)
    assert auto.transition(e3, ord("=")) == ("forme", 0)
    # 'objet' est hors vocabulaire dès le premier octet.
    assert auto.transition(etat, ord("o")) is None
    # Séparateurs interdits dans les champs.
    f = auto.alimenter(auto.depart(), b"RSN1|agent=chat>dort")
    assert f == ("cible", 4)
    assert ord(";") in auto.masque(f) and ord("\n") in auto.masque(f)
    assert ord("=") not in auto.masque(f) and ord(">") not in auto.masque(f)
    assert auto.transition(auto.alimenter(auto.depart(), b"RSN1|agent=chat"),
                           ord("\n")) is None

    # Variante octets de l'entrée : masque restreint dans forme et cible.
    texte = "Le chat dort."
    okt = octets_entree(texte)
    auto_octets = AutomateRoles(octets_forme=okt, octets_cible=okt)
    assert auto_octets.valide(b"RSN1|agent=le chat>dort\n")
    assert not auto_octets.valide(b"RSN1|agent=le chien>dort\n")
    assert not auto_octets.valide(b"RSN1|agent=le chat>mange\n")
    e = auto_octets.alimenter(auto_octets.depart(), b"RSN1|agent=")
    assert e == ("forme", 0)
    mf = auto_octets.masque(e)
    assert ord("c") in mf and ord(">") not in mf  # '>' interdit tant que forme vide
    assert ord("é") not in mf
    ef = auto_octets.alimenter(e, b"chat")
    assert ord(">") in auto_octets.masque(ef)

    # JSON strict : NaN/Infinity refusés, sortie finie acceptée.
    for bad in ('{"x": NaN}', '{"x": Infinity}', '{"x": -Infinity}'):
        try:
            charger_json_strict(bad)
            raise AssertionError(bad)
        except ValueError:
            pass
    assert charger_json_strict('{"a": 1, "b": 0.25}') == {"a": 1, "b": 0.25}
    assert "NaN" not in dumps_strict({"a": 0.5})
    try:
        dumps_strict({"a": float("nan")})
        raise AssertionError("NaN accepté en écriture")
    except ValueError:
        pass

    c = controles_negatifs()
    assert c["tout_ok"], c
    print("décodage par rôles : 4 valides, 4 rôles inconnus + 12 malformées refusés, "
          "masque/octets/JSON strict OK")


if __name__ == "__main__":
    main()
