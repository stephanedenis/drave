#!/usr/bin/env python3
"""integrer_traductions_de.py — intégrer les 3 traductions DE vérifiées (D, 15/12).

Source : work/livres_paralleles/candidats/{metamorphosis,pride_prejudice,frankenstein}_de.txt
(sha256 épinglés, rapport-livres-traductions-restantes.md).
Cible : ../Panini/data/gutenberg_multilingual_verified/<œuvre>/<œuvre>_de.txt et
../Panini/data/gutenberg_multilingual_verified/multilingual_verified_metadata.json.

Par défaut : --dry-run (aucune écriture). --appliquer : sauvegarde les anciens fichiers faux
dans work/livres_paralleles/backups/2026-12-17/, copie les candidats après contrôle sha256,
met à jour les métadonnées (source, édition, sha256, longueur, download_success, url), puis
vérifie que les octets écrits et les métadonnées sont cohérents. Ne touche jamais Dracula FR
(bloqué : aucune source libre).

Usage : python3 tools/integrer_traductions_de.py [--dry-run | --appliquer] [--panini RACINE]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import shutil
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
PANINI_DEFAUT = RACINE.parent / "Panini"
BACKUP = RACINE / "work/livres_paralleles/backups/2026-12-17"

# œuvre, titre, auteur, édition, URL source, sha256 candidat, mots, octets
TRAVAUX = [
    {"oeuvre": "metamorphosis", "fichier": "metamorphosis_de.txt",
     "titre": "Die Verwandlung", "auteur": "Franz Kafka",
     "edition": "Projekt Gutenberg-DE, Kafka, Die Verwandlung, 1915 (2 pages, 117 paragraphes)",
     "source_url": "https://projekt-gutenberg.org/authors/franz-kafka/books/die-verwandlung/",
     "sha256": "739c057cef351170a0fb8fdefc06c7e15f3c847545608af856c6dacadf389f7b",
     "mots": 19158},
    {"oeuvre": "pride_prejudice", "fichier": "pride_prejudice_de.txt",
     "titre": "Stolz und Vorurtheil", "auteur": "Jane Austen",
     "edition": "Projekt Gutenberg-DE, Louise Marezoll, 1830, 3 vol., 61 chapitres",
     "source_url": "https://projekt-gutenberg.org/authors/jane-austen/books/stolz-und-vorurtheil/",
     "sha256": "91694e206cbe9a654b3ce5c04237fc8b0c86f62633da19f65b231b0729a57251",
     "mots": 98951},
    {"oeuvre": "frankenstein", "fichier": "frankenstein_de.txt",
     "titre": "Frankenstein oder Der moderne Prometheus", "auteur": "Mary Shelley",
     "edition": "Projekt Gutenberg-DE, Heinz Widtmann, 1908 (30 pages)",
     "source_url": "https://projekt-gutenberg.org/authors/mary-shelley/books/frankenstein/",
     "sha256": "b3810026bea7b55acd31a5c780d6a7b5b33380bfca859899283787c0c4cb702d",
     "mots": 66481},
]


def sha256(octets: bytes) -> str:
    return hashlib.sha256(octets).hexdigest()


def charger_candidat(t: dict):
    p = RACINE / "work/livres_paralleles/candidats" / t["fichier"]
    octets = p.read_bytes()
    score = sha256(octets)
    if score != t["sha256"]:
        raise ValueError(f"sha256 candidat inattendu pour {t['oeuvre']} : {score}")
    try:
        texte = octets.decode("utf-8", errors="strict")
    except UnicodeDecodeError as e:
        raise ValueError(f"UTF-8 invalide pour {t['oeuvre']} : {e}") from e
    if "\x00" in texte or "\ufffd" in texte:
        raise ValueError(f"caractère invalide dans {t['oeuvre']}")
    return octets, texte, score


def integrer(panini: pathlib.Path, appliquer: bool = False) -> dict:
    data = panini / "data/gutenberg_multilingual_verified"
    meta_path = data / "multilingual_verified_metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    rapport = {"schema": "drave.integration-traductions-de", "version": 1,
               "date": "2026-12-17", "panini": str(panini), "appliquer": bool(appliquer),
               "travaux": [], "dracula_fr": {"statut": "bloque", "raison": "aucune source libre valide"}}
    plan = []
    for t in TRAVAUX:
        octets, texte, score = charger_candidat(t)
        cible = data / t["oeuvre"] / f"{t['oeuvre']}_de.txt"
        ancien = cible.read_bytes() if cible.exists() else None
        entree = {"oeuvre": t["oeuvre"], "candidat_sha256": score, "octets": len(octets),
                  "caracteres": len(texte), "mots": t["mots"], "cible": str(cible),
                  "cible_existait": ancien is not None,
                  "ancien_sha256": sha256(ancien) if ancien is not None else None,
                  "ancien_octets": len(ancien) if ancien is not None else None,
                  "source_url": t["source_url"], "edition": t["edition"]}
        plan.append((t, octets, texte, cible, ancien, entree))
        rapport["travaux"].append(entree)
    # métadonnées : vérifier les œuvres
    for t, *_ in plan:
        w = meta.get("works", {}).get(t["oeuvre"])
        if w is None:
            raise ValueError(f"œuvre absente des métadonnées : {t['oeuvre']}")
        w["versions"].setdefault("de", {})
    if appliquer:
        BACKUP.mkdir(parents=True, exist_ok=True)
        for t, octets, texte, cible, ancien, entree in plan:
            if ancien is not None:
                bak = BACKUP / f"{t['oeuvre']}_de.txt.faux"
                bak.write_bytes(ancien)
                entree["sauvegarde"] = str(bak)
            cible.parent.mkdir(parents=True, exist_ok=True)
            cible.write_bytes(octets)
            if cible.read_bytes() != octets:
                raise RuntimeError(f"copie non identique pour {t['oeuvre']}")
            version = meta["works"][t["oeuvre"]]["versions"]["de"]
            version.clear()
            version.update({
                "gutenberg_id": None,
                "url": t["source_url"],
                "file_path": f"data/gutenberg_multilingual_verified/{t['oeuvre']}/{t['oeuvre']}_de.txt",
                "content_length": len(texte),
                "download_success": True,
                "source": "Projekt Gutenberg-DE",
                "edition": t["edition"],
                "sha256": t["sha256"],
                "octets": len(octets),
                "mots": t["mots"],
                "date_integration": "2026-12-17",
            })
            entree["ecrit"] = True
            entree["verifie_sha256"] = sha256(cible.read_bytes()) == t["sha256"]
        total = 0
        for w in meta["works"].values():
            for v in w.get("versions", {}).values():
                if isinstance(v.get("content_length"), int):
                    total += v["content_length"]
        meta.setdefault("collection_summary", {})["total_characters"] = total
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        rapport["collection_summary"] = meta["collection_summary"]
    # vérification finale (toujours)
    ok = True
    for t, octets, texte, cible, ancien, entree in plan:
        if appliquer:
            ok = ok and cible.exists() and cible.read_bytes() == octets and sha256(cible.read_bytes()) == t["sha256"]
            v = meta["works"][t["oeuvre"]]["versions"]["de"]
            ok = ok and v.get("download_success") is True and v.get("sha256") == t["sha256"]
            ok = ok and (panini / v.get("file_path", "")).resolve() == cible.resolve()
    rapport["verifie"] = bool(ok) if appliquer else None
    return rapport


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true", default=True)
    g.add_argument("--appliquer", action="store_true")
    ap.add_argument("--panini", default=str(PANINI_DEFAUT))
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    try:
        r = integrer(pathlib.Path(a.panini), appliquer=bool(a.appliquer))
    except Exception as e:
        print(f"❌ {e}", file=sys.stderr)
        return 2
    if a.json:
        p = pathlib.Path(a.json); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for t in r["travaux"]:
        print(f"{t['oeuvre']}: candidat {t['candidat_sha256'][:12]}… {t['octets']} o ; cible "
              f"{'écrite' if t.get('ecrit') else 'non écrite (dry-run)'} ; ancien {t['ancien_octets']} o")
    print("Dracula FR : bloqué (aucune source libre)")
    print("vérifié :", r["verifie"] if r["verifie"] is not None else "dry-run")
    return 0 if (r["verifie"] in (None, True)) else 1


if __name__ == "__main__":
    raise SystemExit(main())
