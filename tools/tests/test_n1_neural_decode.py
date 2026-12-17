#!/usr/bin/env python3
"""test_n1_neural_decode.py — automate de grammaire RSN1 et masque d'octets (sans torch)."""
import pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
from tools.n1_neural_decode import depart, transition, alimenter, valide, masque

def main():
    bons = [b"RSN1|agent=le chat>dort;predicat=dort>chat\n",
            b"RSN1|agent=la fille>mange;patient=une pomme>fille\n",
            b"RSN1|qualite=que la porte soit ouverte>est\n"]
    mauvais = [b"RSN1|", b"agent=chat>dort\n", b"RSN1|agent=>dort\n",
               b"RSN1|agent=chat>\n", b"RSN1|agent=chat>dort", b"RSN1|agent=chat>dort;;\n",
               b"RSN1|agent=chat>dort\nX", b"RSN1|=chat>dort\n", b"RSN1|agent=chat>dort;\n"]
    for s in bons:
        assert valide(s), s
        etat = depart()
        for b in s:
            assert b in masque(etat), (s, b, etat)
            etat = transition(etat, b)
            assert etat is not None
    for s in mauvais:
        assert not valide(s), s
    # masque : le préfixe est forcé
    m = masque(depart())
    assert m == [ord("R")]
    e = alimenter(depart(), b"RSN1|")
    assert e == ("role", 0)
    assert ord("=") not in masque(e)
    assert ord("\n") not in masque(e)
    e = alimenter(e, b"agent")
    assert ord("=") in masque(e) and ord(";") not in masque(e)
    e = transition(e, ord("="))
    assert e == ("forme", 0)
    e = alimenter(e, b"le chat>dort")
    assert e == ("cible", 4)
    assert ord(";") in masque(e) and ord("\n") in masque(e) and ord("=") not in masque(e)
    print("décodeur structuré : grammaire RSN1 valide (3 acceptés, 9 refusés)")

if __name__ == "__main__":
    main()
