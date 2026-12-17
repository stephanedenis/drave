#!/usr/bin/env python3
"""test_integrer_traductions_de.py — contrôle des candidats DE et du rapport d'intégration."""
import json, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))
from tools.integrer_traductions_de import TRAVAUX, charger_candidat, sha256

def main():
    for t in TRAVAUX:
        octets, texte, score = charger_candidat(t)
        assert score == t["sha256"] and octets
        assert "\x00" not in texte and "\ufffd" not in texte
    r = json.loads((RACINE / "reports/integration-traductions-de.json").read_text(encoding="utf-8"))
    assert r["appliquer"] is True and r["verifie"] is True
    assert len(r["travaux"]) == 3 and all(x["ecrit"] for x in r["travaux"])
    assert all(x["verifie_sha256"] for x in r["travaux"])
    print("intégration traductions DE : 3/3 candidats et rapport valides")

if __name__ == "__main__":
    main()
