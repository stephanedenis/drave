#!/usr/bin/env python3
"""test_n1_decodage_souschaines.py — trie des sous-chaînes, masque et JSON strict (sans torch)."""
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.n1_decodage_roles import (  # noqa: E402
    ROLES_N1_CONNUS,
    charger_json_strict,
    dumps_strict,
)
from tools.n1_decodage_souschaines import (  # noqa: E402
    AutomateSousChaines,
    TrieSousChaines,
    champs_bruts,
    controles_negatifs,
    normaliser_entree,
    rejetee_par_masque,
)


def main():
    # Convention nommée : NFC + minuscules, ponctuation et espaces conservés.
    assert normaliser_entree("  Le Chat, LÀ ! ") == "  le chat, là ! "
    assert normaliser_entree("Le Chat", minuscule=False) == "Le Chat"

    # Trie des suffixes : toutes les sous-chaînes sont des chemins racine → nœud.
    trie = TrieSousChaines("abé")
    assert trie.n_noeuds == 7  # racine + a, ab, abé, b, bé, é
    assert "é" in trie.enfants[0] and "c" not in trie.enfants[0]

    auto = AutomateSousChaines("Le chat qui dort.")
    assert auto.texte_normalise == "le chat qui dort."
    assert auto.valide(b"RSN1|agent=le chat>dort\n")
    assert auto.valide(b"RSN1|agent=chat>le chat\n")
    assert auto.valide(b"RSN1|role libre=le chat>dort\n")

    # Contrôle négatif central : champ absent, non contigu ou concaténé → refusé.
    mauvais = [
        b"RSN1|agent=le chien>dort\n",
        b"RSN1|agent=le chat>mange\n",
        b"RSN1|agent=le chat dort>dort\n",
        b"RSN1|agent=le chat>le dort\n",
        b"RSN1|agent=chatdort>dort\n",
        b"RSN1|agent=Le chat>dort\n",
    ]
    for s in mauvais:
        assert not auto.valide(s), s
        assert rejetee_par_masque(auto, s), s

    # Masque : préfixe forcé, séparateur interdit sur champ vide ou au milieu d'un caractère.
    assert auto.masque(auto.depart()) == [ord("R")]
    e = auto.alimenter(auto.depart(), b"RSN1|agent=")
    assert e == ("forme", ("bord", 0))
    assert ord(">") not in auto.masque(e)
    e = auto.alimenter(e, b"chat ")
    assert auto.transition(e, ord("d")) is None
    e = auto.alimenter(auto.depart(), b"RSN1|agent=le chat>dort")
    assert ord("\n") in auto.masque(e) and auto.transition(e, ord("x")) is None

    # Casse : la variante brut accepte le texte tel quel, la convention normalisée non.
    auto_brut = AutomateSousChaines("Le chat qui dort.", minuscule=False)
    assert auto_brut.valide(b"RSN1|agent=Le chat>dort\n")
    assert not auto.valide(b"RSN1|agent=Le chat>dort\n")

    # Multi-octets : pas de séparateur au milieu d'un caractère, candidats multiples.
    auto_acc = AutomateSousChaines("Le café dort.")
    assert auto_acc.valide("RSN1|agent=café>dort\n".encode("utf-8"))
    e_oct = auto_acc.alimenter(auto_acc.depart(), b"RSN1|agent=caf\xc3")
    assert e_oct is not None and set(auto_acc.masque(e_oct)) == {0xA9}
    assert auto_acc.transition(e_oct, ord(">")) is None
    assert rejetee_par_masque(auto_acc, b"RSN1|agent=caf\xc3>dort\n")
    assert rejetee_par_masque(auto_acc, b"RSN1|agent=caf\xc3\xa0>dort\n")
    auto_ee = AutomateSousChaines("éè")
    e_c3 = auto_ee.alimenter(auto_ee.depart(), b"RSN1|agent=\xc3")
    assert e_c3 is not None and set(auto_ee.masque(e_c3)) == {0xA8, 0xA9}
    assert auto_ee.valide("RSN1|agent=éè>è\n".encode("utf-8"))

    # Séparateurs de la grammaire interdits même s'ils figurent dans l'entrée.
    assert not AutomateSousChaines("a=b").valide(b"RSN1|agent=a=b>a\n")

    # Rôle libre vs vocabulaire connu (préfixes seulement, '=' sur rôle complet).
    auto_roles = AutomateSousChaines("Le chat qui dort.", roles=ROLES_N1_CONNUS)
    assert auto_roles.valide(b"RSN1|agent=le chat>dort\n")
    assert auto.valide(b"RSN1|sujet=le chat>dort\n")
    assert not auto_roles.valide(b"RSN1|sujet=le chat>dort\n")
    assert not auto_roles.valide(b"RSN1|agentx=le chat>dort\n")
    e_role = auto_roles.alimenter(auto_roles.depart(), b"RSN1|age")
    assert ord("=") not in auto_roles.masque(e_role)
    e_agent = auto_roles.alimenter(e_role, b"nt")
    assert ord("=") in auto_roles.masque(e_agent)

    assert champs_bruts("RSN1|agent=le chat>dort") == [("agent", "le chat", "dort")]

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
    print("décodage sous-chaînes : trie, masque, refus hors entrée, multi-octets, "
          "rôles, JSON strict OK")


if __name__ == "__main__":
    main()
