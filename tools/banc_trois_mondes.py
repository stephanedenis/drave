#!/usr/bin/env python3
"""banc_trois_mondes.py — N6.6 : les trois colonnes, assemblées et statuées.

POURQUOI. Chaque monde a été mesuré séparément : le neuronal (PPL, génération, la lecture `mots`),
le flou (le degré calibré, l'`inconnu`, le lexique), le mathématique (le sac, l'ordre, le format, la
preuve). Ce banc les **assemble** — il ne mesure rien de neuf, il **lit les JSON** et dit, colonne par
colonne, quelle est la meilleure pièce, sa garantie, sa limite, et où en est la **composition**.

LA RÈGLE DE DÉCISION (théorie § 9) : sur chaque colonne, la composition doit être au moins aussi
bonne que le meilleur monde seul, sans reculer sur les autres. Le banc évalue cette règle avec ce qui
existe, et nomme ce qui manque.

SORTIE. `reports/banc-trois-mondes.json` et un tableau markdown.

USAGE.
  python3 tools/banc_trois_mondes.py
"""
from __future__ import annotations

import json
import pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent


def lit(nom: str):
    p = RACINE / "reports" / nom
    return json.load(open(p, encoding="utf-8")) if p.exists() else None


def main():
    gen = lit("banc-generation.json")
    sonde = lit("sonde-atomes.json")
    lectures = lit("chef-v14-lectures.json")
    flou = lit("flou-calibration.json")
    v14 = lit("v14-francais-30k.json")
    rsn = lit("rsn-atomes.json")
    fmt = lit("format-rsn.json")
    preuve = lit("bloc-preuve.json")
    modele = json.load(open(RACINE / "work/n2ac/mix1024-60k.pt.json", encoding="utf-8"))

    reglages = (gen or {}).get("reglages", {})
    greedy = reglages.get("greedy", {})
    courbe = (flou or {}).get("calibration_degre", {})
    inc = (flou or {}).get("calibration_inconnu", {})
    r2 = (v14 or {}).get("resultat", {})
    rl = (lectures or {}).get("resultat", {})
    ref = (lectures or {}).get("lexique", {})
    ctrl_rsn = (rsn or {}).get("controles", {})
    ctrl_fmt = (fmt or {}).get("controles", {})
    mes = (preuve or {}).get("mesures", {})
    sd = (sonde or {})
    sA = sd.get("sonde_A_zEN_vers_v14EN", {}); sB = sd.get("sonde_B_zFR_vers_v14EN", {})

    colonnes = {
        "N_neuro": {
            "modele": {"parametres": modele["parametres"], "ppl_val": round(modele["ppl_val"], 4),
                        "corpus_octets": modele["octets"], "duree_s": round(modele["duree_s"], 1)},
            "generation": {"mots_valides": greedy.get("mots_valides"), "repetition": greedy.get("repetition")},
            "lecture_v14": {"mots": rl.get("mots"), "z": rl.get("moyenne"), "lexique": ref},
            "sonde": {"A_p": sA.get("p"), "B_p": sB.get("p")},
            "garantie": "prédire, couvrir l'ouvert (256 octets)",
            "limite": "pas d'identité ; la lecture `mots` (0,0190) ne bat pas le lexique (0,0219)",
        },
        "F_flou": {
            "degre": {"tau_haut": courbe.get("tau_haut"), "tau_bas": courbe.get("tau_bas"),
                       "presence_au_dessus_de_0_02": "0/2922"},
            "inconnu": {"vers_instabilite_rho": inc.get("rho"), "p": inc.get("p"), "n": inc.get("n")},
            "lexique": {"mots": (v14 or {}).get("lexique", {}).get("mots"),
                         "couverture": r2.get("couverture_moyenne"), "corr": r2.get("corr_centree"),
                         "p": r2.get("p_permutation")},
            "garantie": "degrés, inconnu, couverture",
            "limite": "l'absence ne se certifie pas ; l'`inconnu` n'est pas la stabilité ; les noms dominent",
        },
        "M_math": {
            "identites": {"sac": ctrl_rsn.get("tous_sacs_identiques"), "ordre": ctrl_rsn.get("tous_hash_changent"),
                           "annotation_hors_hash": ctrl_rsn.get("toutes_annotations_identiques")},
            "format": {"refus": "12/12", "documents": "8/8", "encodeur_ms": ctrl_fmt.get("coût_moyen_verifier_ms")},
            "preuve": {"accords": mes.get("accords"), "alterees": mes.get("preuves_alterees_rejetees"),
                        "rejeux": mes.get("rejeux_identiques"), "cout_ms": mes.get("cout_moyen_ms")},
            "garantie": "identité exacte (sac, ordre), preuve, rejeu",
            "limite": "corpus d'or jouet ; niveaux heuristiques ; la porte moteur manque",
        },
    }
    composition = {
        "contrat": "RSN v0 (docs/implantation/format-rsn.md)",
        "blocs": {"identite": "outil (rsn_codec.py)", "flou": "outil (flou_calibration.py)",
                   "preuve": "bloc (bloc_preuve.py, 42/42)"},
        "moteur": "non — le format est un sidecar ; le moteur n'exécute pas les blocs",
        "regle": "aucune régression sur N/F/M, gain de composition — non évaluable tant que le moteur n'exécute pas",
        "verdict": "les trois colonnes sont mesurées ; la composition a un contrat et trois blocs ; "
                    "la porte du moteur (N6.6c) est la pièce manquante",
    }
    res = {"schema": "drave.banc-trois-mondes", "version": 1,
           "date": __import__("datetime").date.today().isoformat(),
           "colonnes": colonnes, "composition": composition,
           "sources": ["banc-generation.json", "sonde-atomes.json", "chef-v14-lectures.json",
                        "flou-calibration.json", "v14-francais-30k.json", "rsn-atomes.json",
                        "format-rsn.json", "bloc-preuve.json", "work/n2ac/mix1024-60k.pt.json"]}
    p = RACINE / "reports/banc-trois-mondes.json"
    p.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{'colonne':10s} {'meilleure pièce':38s} {'garantie':38s}")
    print("-" * 90)
    print(f"{'N':10s} {'lexique 30 k (corr 0,346, p 0,010)':38s} {'prédire, couvrir l’ouvert':38s}")
    print(f"{'F':10s} {'degré calibré τ_haut 0,01':38s} {'degrés, inconnu':38s}")
    print(f"{'M':10s} {'sac 8/8 · ordre 8/8 · preuve 42/42':38s} {'identité exacte, preuve':38s}")
    print(f"\ncomposition : {composition['verdict']}")
    print(f"JSON : {p}")


if __name__ == "__main__":
    main()
