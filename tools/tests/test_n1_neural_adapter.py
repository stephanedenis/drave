#!/usr/bin/env python3
"""test_n1_neural_adapter.py — tests de N1Neural : repli, parse RSN1, contexte, intégration.

Sans GPU ni torch : le checkpoint réel est simulé par un faux générateur ; les chemins absents
ou factices vérifient le repli classique. Le test réel court vit dans work/n1-adapter/.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile

RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import (  # noqa: E402
    ModeleNatif3Niveaux, N1Surface, N2RSN, RefusSurface, empreinte,
)
from tools.n1_neural_adapter import (  # noqa: E402
    AucunePredicationValide, N1Neural, SortieNeuraleMalformee, SortieNeuraleVide,
    construire_modele, occurrences_depuis_compact,
)


class FauxNeural(N1Neural):
    """N1Neural sans torch : génération fixée ou par texte, chargement considéré réussi."""

    def __init__(self, sortie=None, erreurs=None, par_texte=None, charge=True):
        super().__init__(chemin_modele=None)
        self._sortie = sortie if sortie is not None else "RSN1|agent=le chat>dort"
        self._erreurs = erreurs
        self._par_texte = par_texte or {}
        self._charge = charge
        self.appels_generation = 0
        if charge:
            self._etat_chargement = "charge"
            self.mode_degrade = False
            self.raison_degrade = None
            self._erreur_chargement = None

    def charger(self) -> bool:
        return self._charge

    def _generer_compact(self, texte: str) -> str:
        self.appels_generation += 1
        if self._erreurs is not None:
            raise self._erreurs
        return self._par_texte.get(texte, self._sortie)

    def _generer_compacts(self, textes: list[str]) -> list[str]:
        return [self._generer_compact(t) for t in textes]


def _verifier_contexte(ctx: dict, texte: str, source_id: str,
                       span_plein: bool = False) -> None:
    assert ctx["texte"] == texte
    assert isinstance(ctx["span"], list) and len(ctx["span"]) == 2
    assert all(isinstance(x, int) and not isinstance(x, bool) for x in ctx["span"])
    if span_plein:
        assert ctx["span"] == [0, len(texte)]
    assert 0 <= ctx["span"][0] <= ctx["span"][1] <= len(texte)
    assert isinstance(ctx["langue"], str) and ctx["langue"].strip()
    assert isinstance(ctx["version"], str) and ctx["version"].strip()
    assert ctx["source_id"] == source_id


def test_import_sans_torch():
    script = (
        "import sys\n"
        f"sys.path.insert(0, {str(RACINE)!r})\n"
        "import tools.n1_neural_adapter as a\n"
        "assert 'torch' not in sys.modules, 'torch importé au module'\n"
        "n = a.N1Neural('/chemin/qui/n/existe/pas.pt')\n"
        "assert 'torch' not in sys.modules, 'torch importé au constructeur'\n"
        "assert n.mode_degrade and n.raison_degrade\n"
        "occ = n.encoder_texte('Le chat dort sur le toit.', 's')\n"
        "assert 'torch' not in sys.modules, 'torch importé en repli absent'\n"
        "assert occ and n.derniere_voie == 'classique'\n"
        "assert n.compteurs['classique'] == 1 and n.compteurs['neurale'] == 0\n"
        "print('sans-torch-ok')\n"
    )
    r = subprocess.run([sys.executable, "-c", script], cwd=str(RACINE),
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + r.stdout
    assert "sans-torch-ok" in r.stdout
    print("OK import sans torch : constructeur et repli sur chemin absent n'importent pas torch")


def test_fallback_checkpoint_inexistant():
    texte = "Le chat dort sur le toit."
    n = N1Neural(RACINE / "work/n1-neural/ckpt/inexistant_xyz.pt", device="cuda")
    assert n.mode_degrade is True
    assert n.raison_degrade and "introuvable" in n.raison_degrade
    assert n.est_charge is False
    classique = N1Surface()
    occ = n.encoder_texte(texte, "s1")
    attendu = classique.encoder_texte(texte, "s1")
    assert occ == attendu
    assert n.derniere_voie == "classique"
    assert n.compteurs["appels"] == 1
    assert n.compteurs["classique"] == 1 and n.compteurs["neurale"] == 0
    assert n.compteurs["replis"] == 1
    assert n.journal[-1]["voie"] == "classique"
    for o in occ:
        _verifier_contexte(o["contexte"], texte, "s1")
        assert set(o["corps"]) == {"type", "role", "forme", "cible"}
        assert o["corps"]["type"] == "predication"
    st = n.statistiques()
    assert st["mode_degrade"] and st["derniere_voie"] == "classique"
    assert st["compteurs"]["classique"] == 1
    # source_id vide normalisé en s0, jamais de contexte invalide
    occ2 = n.encoder_texte("Le chien mange la souris.", "")
    assert all(o["contexte"]["source_id"] == "s0" for o in occ2)
    assert n.compteurs["classique"] == 2
    print("OK repli checkpoint inexistant : classique, compteurs et contexte valides")


def test_fallback_checkpoint_factice():
    with tempfile.TemporaryDirectory() as d:
        faux = pathlib.Path(d) / "bidon.pt"
        faux.write_bytes(b"ceci n'est pas un checkpoint torch")
        n = N1Neural(faux, device="cpu")
        assert n.mode_degrade is False  # présent : chargement tenté seulement à l'usage
        assert n.charger() is False
        assert n.mode_degrade is True
        assert n.compteurs["echecs_chargement"] == 1
        assert n.raison_degrade
        # un second appel ne retente pas et ne lève pas
        assert n.charger() is False
        assert n.compteurs["echecs_chargement"] == 1
        texte = "Le chat dort sur le toit."
        occ = n.encoder_texte(texte, "s2")
        assert occ == N1Surface().encoder_texte(texte, "s2")
        assert n.derniere_voie == "classique"
        assert n.compteurs["classique"] == 1 and n.compteurs["neurale"] == 0
        # encoder_texte_neurale rend un refus nommé (pas un crash)
        try:
            n.encoder_texte_neurale(texte)
        except RefusSurface as exc:
            assert "indisponible" in str(exc)
        else:
            raise AssertionError("encoder_texte_neurale aurait dû refuser")
        # texte vide : RefusSurface comme N1Surface
        try:
            n.encoder_texte("   ", "s2")
        except RefusSurface:
            pass
        else:
            raise AssertionError("surface vide non refusée")
        assert n.compteurs["refus_classique"] == 1
    print("OK repli checkpoint factice : erreur capturée, mode dégradé, jamais de crash")


def test_parse_compact_valide():
    texte = "Le chat dort sur le toit."
    compact = ("RSN1|lieu=sur le toit>dort;agent=le chat>dort;"
               "predicat=dort>chat;agent=le chat>dort")
    occ = occurrences_depuis_compact(compact, texte, source_id="s3",
                                     langue="fr", degre=0.5)
    assert len(occ) == 3, occ  # doublon agent retiré
    corps = [o["corps"] for o in occ]
    assert corps == sorted(corps, key=lambda x: (x["role"], x["forme"], x["cible"]))
    for o in occ:
        assert set(o) == {"corps", "contexte", "degre"}
        b = o["corps"]
        assert set(b) == {"type", "role", "forme", "cible"}
        assert b["type"] == "predication"
        assert all(isinstance(b[k], str) and b[k] for k in ("role", "forme", "cible"))
        _verifier_contexte(o["contexte"], texte, "s3", span_plein=True)
        assert o["contexte"]["version"] == "n1-neural"
        assert 0.0 <= o["degre"] <= 1.0
    assert {tuple(c.values()) for c in corps} == {
        ("predication", "agent", "le chat", "dort"),
        ("predication", "lieu", "sur le toit", "dort"),
        ("predication", "predicat", "dort", "chat"),
    }
    # accepté par N2RSN sans erreur de contexte
    n2 = N2RSN()
    ids = n2.asserer_predications(occ)
    assert len(ids) == 3
    ctx = n2.rsn.context(ids[0])
    assert ctx["source_id"] == "s3" and ctx["span"] == [0, len(texte)]
    # voie neural via faux générateur
    faux = FauxNeural(sortie=compact)
    occ_f = faux.encoder_texte(texte, "s3")
    assert occ_f == occ
    assert faux.derniere_voie == "neurale"
    assert faux.compteurs["neurale"] == 1 and faux.compteurs["classique"] == 0
    assert faux.compteurs["replis"] == 0
    assert faux.journal[-1] == {"voie": "neurale", "source_id": "s3"}
    # erreurs typées du parseur
    for mauvais, exc_type in (("", SortieNeuraleVide), ("RSN1|", SortieNeuraleMalformee),
                              ("blabla", SortieNeuraleMalformee),
                              ("RSN1|agent=chat>", AucunePredicationValide)):
        try:
            occurrences_depuis_compact(mauvais, texte)
        except exc_type:
            pass
        else:
            raise AssertionError(f"{mauvais!r} aurait dû lever {exc_type.__name__}")
    print("OK parse RSN1 valide : 3 prédications neutres, doublon retiré, contexte N2 valide")


def test_fallback_sorties_invalides():
    texte = "Le chat dort sur le toit."
    attendu = N1Surface().encoder_texte(texte, "s4")
    cas = [
        ("sortie vide", dict(sortie=""), "echecs_vides"),
        ("sortie blanche", dict(sortie="  \n\t "), "echecs_vides"),
        ("non parsable", dict(sortie="pas un RSN1"), "echecs_parse"),
        ("en-tête seul", dict(sortie="RSN1|"), "echecs_parse"),
        ("champ vide", dict(sortie="RSN1|agent=>dort"), "echecs_parse"),
        ("cible vide", dict(sortie="RSN1|agent=chat>"), "echecs_predications_vides"),
        ("génération en erreur", dict(erreurs=RuntimeError("boom")), "echecs_generation"),
    ]
    for nom, kwargs, compteur in cas:
        faux = FauxNeural(**kwargs)
        occ = faux.encoder_texte(texte, "s4")
        assert occ == attendu, nom
        assert faux.derniere_voie == "classique", nom
        assert faux.derniere_raison, nom
        assert faux.compteurs["neurale"] == 0, nom
        assert faux.compteurs["classique"] == 1, nom
        assert faux.compteurs["replis"] == 1, nom
        assert faux.compteurs[compteur] == 1, (nom, faux.compteurs)
        assert faux.journal[-1]["voie"] == "classique"
        assert "raison" in faux.journal[-1]
    # modèle non chargé : repli immédiat, sans tenter de génération
    faux = FauxNeural(charge=False)
    occ = faux.encoder_texte(texte, "s4")
    assert occ == attendu
    assert faux.appels_generation == 0
    assert faux.derniere_voie == "classique"
    assert faux.compteurs["classique"] == 1 and faux.compteurs["replis"] == 1
    print(f"OK repli sorties invalides : {len(cas)} cas + modèle indisponible, classique rendu")


def test_determinisme_et_api():
    texte = "Le chat dort sur le toit."
    compact = "RSN1|agent=le chat>dort;predicat=dort>chat;lieu=sur le toit>dort"
    faux = FauxNeural(sortie=compact)
    o1 = faux.encoder_texte(texte, "d0")
    o2 = faux.encoder_texte(texte, "d0")
    assert o1 == o2 and empreinte(o1) == empreinte(o2)
    assert faux.compteurs["neurale"] == 2 and faux.derniere_voie == "neurale"
    classique = N1Surface()
    # API déléguée au classique
    for q in ("Qui dort sur le toit ?", "Où dort le chat ?", "Que fait le chat ?",
              "Que mange le chien ?"):
        assert faux.requete_texte(q) == classique.requete_texte(q)
    corps = [o["corps"] for o in o1]
    surf = faux.decoder(corps)
    assert surf == classique.decoder(corps)
    relu = faux.lire_canonique(surf)
    assert empreinte(relu) == empreinte(corps)
    assert faux.empreinte(relu) == faux.empreinte(o1)
    assert faux.empreinte(o1) == classique.empreinte(o1)
    # encoder_texte_neurale : voie seule, compteurs inchangés
    avant = dict(faux.compteurs)
    occ = faux.encoder_texte_neurale(texte, "d0")
    assert occ == o1
    assert faux.compteurs == avant and faux.derniere_voie == "neurale"
    # contexte valide même avec texte à espaces
    t2 = "  Le chat dort.  "
    faux2 = FauxNeural(sortie="RSN1|agent=le chat>dort")
    occ2 = faux2.encoder_texte(t2, "d2")
    _verifier_contexte(occ2[0]["contexte"], t2, "d2", span_plein=True)
    print("OK déterminisme et API : 2 encodages identiques, requête/décodeur/canonique délégués")


def test_integration_modele_natif_faux_n1():
    hold = json.loads((RACINE / "tools/tests/trois_niveaux/holdout.json").read_text(encoding="utf-8"))
    class FauxN1:
        def __init__(self):
            self._n1 = N1Surface()
            self.encodes = []

        def encoder_texte(self, texte, source_id=""):
            self.encodes.append((texte, source_id))
            return self._n1.encoder_texte(texte, source_id)

        def requete_texte(self, texte):
            return self._n1.requete_texte(texte)

    faux = FauxN1()
    m = ModeleNatif3Niveaux(n1=faux)
    assert m.n1 is faux
    assert isinstance(ModeleNatif3Niveaux().n1, N1Surface)
    assert isinstance(construire_modele().n1, N1Surface)
    assert isinstance(construire_modele(None).n1, N1Surface)
    assert construire_modele(n1=faux).n1 is faux

    for i, p in enumerate(hold["phrases"]):
        m.ingerer(p, f"h{i}")
    assert len(faux.encodes) == len(hold["phrases"])
    ok = 0
    for q in hold["questions"]:
        r = m.repondre(m.n1.requete_texte(q["texte"]))
        ok += r["reponse"] == q["attendu"]
    assert ok == len(hold["questions"]), f"{ok}/{len(hold['questions'])}"

    chaine = hold.get("chaines")
    if chaine:
        m2 = ModeleNatif3Niveaux(n1=faux)
        for i, p in enumerate(chaine["phrases"]):
            m2.ingerer(p, f"c{i}")
        okc = 0
        for q in chaine["requetes"]:
            r = m2.repondre(q["requete"])
            okc += r["reponse"] == q["attendu"]
        assert okc == len(chaine["requetes"]), f"{okc}/{len(chaine['requetes'])}"
        nc = len(chaine["requetes"])
    else:
        okc, nc = 0, 0

    # adapter dégradé (checkpoint absent) : holdout reste vert par repli classique
    adapt = N1Neural(RACINE / "work/n1-neural/ckpt/inexistant_integration.pt")
    m3 = construire_modele(RACINE / "work/n1-neural/ckpt/inexistant_integration.pt")
    assert isinstance(m3.n1, N1Neural) and m3.n1.mode_degrade
    for i, p in enumerate(hold["phrases"]):
        m3.ingerer(p, f"d{i}")
    okd = sum(m3.repondre(m3.n1.requete_texte(q["texte"]))["reponse"] == q["attendu"]
              for q in hold["questions"])
    assert okd == len(hold["questions"])
    assert adapt.mode_degrade and m3.n1.derniere_voie == "classique"
    assert m3.n1.compteurs["classique"] == len(hold["phrases"])
    print(f"OK intégration ModeleNatif3Niveaux(n1=...) : faux N1 {ok}/{len(hold['questions'])}"
          f" + chaînes {okc}/{nc} ; adapter dégradé {okd}/{len(hold['questions'])} ; défaut intact")


def test_batch_lot():
    textes = ["Le chat dort.", "Le chien mange la souris.", "Le toit est sur la maison."]
    faux = FauxNeural(par_texte={
        textes[0]: "RSN1|agent=le chat>dort;predicat=dort>chat",
        textes[1]: "RSN1|pas parsable",
        textes[2]: "RSN1|agent=le toit>sur;lieu=sur la maison>est",
    })
    res = faux.encoder_textes_lot(textes, ["l0", "l1", "l2"])
    assert [r["voie"] for r in res] == ["neurale", "classique", "neurale"]
    assert res[0]["parse_ok"] and not res[1]["parse_ok"] and res[2]["parse_ok"]
    assert res[1]["raison"] and "malformée" in res[1]["raison"]
    assert res[1]["preds"] == N1Surface().encoder_texte(textes[1], "l1")
    assert faux.compteurs["neurale"] == 2 and faux.compteurs["classique"] == 1
    assert faux.compteurs["echecs_parse"] == 1 and faux.compteurs["replis"] == 1
    # mode dégradé : lot entièrement classique
    deg = N1Neural(None)
    res_deg = deg.encoder_textes_lot(textes)
    assert all(r["voie"] == "classique" for r in res_deg)
    assert deg.compteurs["classique"] == 3 and deg.compteurs["neurale"] == 0
    for i, r in enumerate(res_deg):
        assert r["preds"] == N1Surface().encoder_texte(textes[i], "s0")
    print("OK lot : voies et replis par phrase, compteurs cohérents")


def main():
    test_import_sans_torch()
    test_fallback_checkpoint_inexistant()
    test_fallback_checkpoint_factice()
    test_parse_compact_valide()
    test_fallback_sorties_invalides()
    test_determinisme_et_api()
    test_integration_modele_natif_faux_n1()
    test_batch_lot()
    print("N1 neural adapter : 8/8 tests OK (sans GPU)")


if __name__ == "__main__":
    main()
