#!/usr/bin/env python3
"""n1_neural_naturel.py — corpus naturel français 10× pour le N1 neural q28.

But : construire, à partir de plusieurs sources françaises naturelles, un corpus
`Q: phrase\\nR: RSN1|role=forme>cible;...\\n` (cible = RSN neutre du N1 classique,
`N1Surface.encoder_texte` + `rendre_compact`), avec :

  - train (~45 000 paires), val (1 000), test (1 000) ;
  - un test externe (~500 paires) issu de sources/documents entièrement tenus à
    l'écart du train (presse, ONU, UDHR, session Drave, et articles wiki dont le
    titre tombe dans un seau de hachage réservé, jamais échantillonné en train) ;
  - les 64 clés normalisées de `_jeu_reel_exclu()` (61 phrases gold-analyseur + 5
    phrases EN, union normalisée) exclues strictement, par `normaliser(texte)` ;
  - une normalisation documentée des rôles (accents retirés, espaces/apostrophes/
    tirets → `_`) et des formes/cibles (NFC, apostrophes typographiques → `'`,
    espaces recollés), qui produit des fichiers `*_norm.jsonl` **à côté** des
    fichiers bruts, sans jamais modifier les cibles du test 61 réel (les golds ne
    sont ouverts qu'en lecture via `_jeu_reel_exclu()`).

Sources lues :
  - data/corpus_litt_propre/{train,val,test}.txt (littérature propre, split par fichier)
  - data/corpus_fr_litterature.txt (littérature ; recoupe litt_propre : seuls les
    paragraphes absents de val/test/train sont conservés, les autres sont des
    doublons et sont sautés par empreinte de paragraphe)
  - data/wiki_fr/articles.txt (format titre / ligne vide / contenu / ligne vide ;
    lecture en flux ; sélection déterministe par hash du titre : 7 % pour le train,
    seau tenu à l'écart 5 % dont 1/10 (0,5 %) pour le test externe)
  - data/presse/presse_2026.json (unités `textes.fra`, document = `ref`)
  - data/onu/onu_2026.json (unités `textes.fra`, document = `ref`)
  - data/udhr/_fra.txt (lignes, document = ligne)
  - data/corpus_fr_val.txt (transcriptions de sessions Drave ; source tenue à
    l'écart, filtre renforcé, quota plafonné dans test_externe uniquement)
  - data/jw/jw_2026.json : inspecté, aucune langue française (12 langues, `vie` =
    vietnamien) → 0 phrase, documenté dans corpus.json.

Le corpus produit vit dans `work/n1-naturel-10x/` :
  train.jsonl, val.jsonl, test.jsonl, test_externe.jsonl,
  train_norm.jsonl, val_norm.jsonl, test_norm.jsonl, test_externe_norm.jsonl,
  corpus.json (stats), empreintes.json (manifest de hachés ids/textes pour le test).

Usage :
  python3 tools/n1_neural_naturel.py corpus --sortie work/n1-naturel-10x
  python3 tools/n1_neural_naturel.py normaliser --dossier work/n1-naturel-10x
"""
from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import random
import re
import sys
import time
import unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from tools.modele_natif_3niveaux import N1Surface, RefusSurface, normaliser  # noqa: E402
from tools.n1_neural_rsn import _jeu_reel_exclu, rendre_compact  # noqa: E402

# --------------------------------------------------------------------------- constantes

SPLITS = ("train", "val", "test", "test_externe")
QUOTAS_DEFAUT = {"train": 45000, "val": 1000, "test": 1000, "test_externe": 500}
MAXLEN_DEFAUT = 288
MAXLEN_SECOURS = 320
BUDGET_DEFAUT = 290.0
SEED_DEFAUT = 7

LONGUEUR_TEXTE_MIN = 25
LONGUEUR_TEXTE_MAX = 180
MOTS_MIN = 5
RATIO_ALPHA_MIN = 0.65
CHIFFRES_MAX = 3
CHARS_INTERDITS = set("\t{}[]<>|_`")

# Répartition du test externe entre sources tenues à l'écart (le reste va au wiki
# tenu à l'écart). Les plafonds sont des maxima : si une source rend moins, le wiki
# complète jusqu'au quota.
REPARTITION_EXTERNE = {
    "data/presse/presse_2026.json": 0.20,
    "data/onu/onu_2026.json": 0.08,
    "data/udhr/_fra.txt": 0.08,
    "data/corpus_fr_val.txt": 0.12,
}

# Seaux de hachage des articles wiki (hash = sha256(titre UTF-8)[:8] big-endian).
WIKI_MOD_TENU = 20          # 5 % des documents sont tenus à l'écart du train
WIKI_MOD_EXTERNE = 200      # 0,5 % (sous-ensemble du précédent) sert au test externe
WIKI_MOD_TRAIN = 100        # 7 % des documents (hors tenus) pour l'échantillon train
WIKI_TRAIN_SEUIL = 8        # h % 100 < 8, et h % 20 != 0 → 1..7 (7 %)

SOURCES_JSON_FR = (
    ("data/presse/presse_2026.json", "presse"),
    ("data/onu/onu_2026.json", "onu"),
)

SOURCES_IGNOREES = [
    {
        "source": "data/jw/jw_2026.json",
        "raison": "aucune langue française dans les 12 langues du fichier "
                  "(arz, ben, eng, hau, hin, ind, jpn, mar, swh, tel, urd, vie ; "
                  "`vie` = vietnamien) — 0 unité française sur 139",
    },
]


# --------------------------------------------------------------------------- texte / filtres

def longueur_qr(texte: str, compact: str) -> int:
    """Longueur en octets de la ligne SFT complète : `Q: ...\\nR: ...\\n`."""
    return len(("Q: " + texte + "\nR: " + compact + "\n").encode("utf-8"))


def decouper_phrases(texte: str) -> list[str]:
    """Recolle les espaces puis découpe aux frontières . ! ? … suivies d'un espace."""
    p = " ".join(str(texte).split())
    if not p:
        return []
    out = []
    for s in re.split(r"(?<=[.!?…])\s+", p):
        s = s.strip().strip('"').strip("'").strip()
        if s:
            out.append(s)
    return out


def texte_acceptable(s: str) -> bool:
    """Filtre de phrase naturelle : 25–180 caractères, ≥5 mots, caractères raisonnables."""
    if not isinstance(s, str):
        return False
    if not s or not s.isprintable():
        return False
    if len(s) < LONGUEUR_TEXTE_MIN or len(s) > LONGUEUR_TEXTE_MAX:
        return False
    if len(s.split()) < MOTS_MIN:
        return False
    if sum(ch.isalpha() for ch in s) / max(1, len(s)) < RATIO_ALPHA_MIN:
        return False
    if sum(ch.isdigit() for ch in s) > CHIFFRES_MAX:
        return False
    if any(ch in CHARS_INTERDITS for ch in s):
        return False
    return True


def filtre_externe_corpus_fr_val(s: str) -> bool:
    """Filtre renforcé pour `data/corpus_fr_val.txt` (transcriptions de sessions).

    Appliqué après `texte_acceptable` : écarte les marqueurs markdown/journal,
    les lignes tronquées et les en-têtes de tour, pour ne garder que des phrases
    françaises lisiibles. Source tenue à l'écart du train.
    """
    if not isinstance(s, str):
        return False
    if any(ch in s for ch in "\\#`⏵*"):
        return False
    if not re.search(r'[.!?…"»]$', s):
        return False
    if s.count("(") != s.count(")") or s.count("«") != s.count("»"):
        return False
    if re.match(r"^(Tour|Cycle|T\d+)\b", s):
        return False
    if s.startswith(("##", "- ", "• ")):
        return False
    return True


def _h_paragraphe(p: str) -> str:
    return hashlib.sha256(normaliser(p).encode("utf-8")).hexdigest()


def _lire_paragraphes(chemin: pathlib.Path) -> list[tuple[int, str]]:
    """Paragraphes (index d'origine, texte recollé) d'un fichier texte."""
    texte = chemin.read_text(encoding="utf-8", errors="ignore")
    out = []
    for i, p in enumerate(re.split(r"\n\s*\n", texte)):
        p = " ".join(p.split())
        if p:
            out.append((i, p))
    return out


# --------------------------------------------------------------------------- wiki

def _hash_wiki(titre: str) -> int:
    return int.from_bytes(hashlib.sha256(titre.strip().encode("utf-8")).digest()[:8], "big")


def doc_wiki_tenu(titre: str) -> bool:
    """Document wiki tenu à l'écart du train (5 % des titres)."""
    return _hash_wiki(titre) % WIKI_MOD_TENU == 0


def doc_wiki_externe(titre: str) -> bool:
    """Document wiki réservé au test externe (0,5 %, inclus dans les tenus)."""
    return _hash_wiki(titre) % WIKI_MOD_EXTERNE == 0


def doc_wiki_train(titre: str) -> bool:
    """Échantillon déterministe de documents wiki pour le train (7 %, hors tenus)."""
    h = _hash_wiki(titre)
    return (h % WIKI_MOD_TRAIN < WIKI_TRAIN_SEUIL) and (h % WIKI_MOD_TENU != 0)


def collecter_articles_wiki(chemin: pathlib.Path, lignes_max: int | None = None,
                            cap_articles: int | None = None
                            ) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """Lit `articles.txt` en flux (titre / vide / contenu / vide).

    Retourne (articles_train, articles_externe) selon les seaux de hachage. Ne
    charge que les articles sélectionnés ; le fichier fait ~237 Mo et 480 000
    lignes (120 000 articles), lu en ~1 s.
    """
    train_arts: list[tuple[str, str]] = []
    ext_arts: list[tuple[str, str]] = []
    with chemin.open(encoding="utf-8", errors="ignore") as f:
        n_lignes = 0
        while True:
            if lignes_max is not None and n_lignes >= lignes_max:
                break
            line = f.readline()
            if not line:
                break
            n_lignes += 1
            titre = line.strip()
            if not titre:
                continue
            f.readline()  # ligne vide
            contenu = f.readline().strip()
            f.readline()  # ligne vide
            n_lignes += 3
            if not contenu:
                continue
            if doc_wiki_externe(titre):
                if cap_articles is None or len(ext_arts) < cap_articles:
                    ext_arts.append((titre, contenu))
            elif doc_wiki_train(titre):
                if cap_articles is None or len(train_arts) < cap_articles:
                    train_arts.append((titre, contenu))
    return train_arts, ext_arts


# --------------------------------------------------------------------------- normalisation

def normaliser_role(role: str) -> str:
    """Rôle normalisé : accents retirés, minuscules, séparateurs → `_`.

    Exemples : `qualité` → `qualite`, `complément` → `complement`,
    `groupe nominal` → `groupe_nominal`, `Agent` → `agent`.
    """
    s = unicodedata.normalize("NFD", str(role))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    if not s:
        s = re.sub(r"\s+", "_", str(role).strip().lower()) or "role"
    return s


def normaliser_champ(valeur: str) -> str:
    """Forme/cible normalisée : NFC, apostrophes/guillemets typographiques unifiés,
    espaces recollés. Ne retire ni accents ni accents de mots (texte préservé)."""
    s = unicodedata.normalize("NFC", str(valeur))
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s).strip()
    return s


def normaliser_corps(corps: list[dict]) -> tuple[list[dict], dict]:
    """Normalise rôles/forme/cible d'une liste de prédications (triée ensuite)."""
    out = []
    role_change = forme_change = cible_change = 0
    for b in corps:
        role = normaliser_role(b["role"])
        forme = normaliser_champ(b["forme"])
        cible = normaliser_champ(b["cible"])
        if role != b["role"]:
            role_change += 1
        if forme != b["forme"]:
            forme_change += 1
        if cible != b["cible"]:
            cible_change += 1
        out.append({"type": b.get("type", "predication"), "role": role,
                    "forme": forme, "cible": cible})
    out.sort(key=lambda x: (x["role"], x["forme"], x["cible"]))
    return out, {"role": role_change, "forme": forme_change, "cible": cible_change}


def normaliser_corpus(dossier: str | pathlib.Path) -> dict:
    """Produit les fichiers `*_norm.jsonl` (garde les bruts intacts) et mesure les
    faits affectés par la normalisation rôles/forme/cible.

    Continue sur les erreurs de format pour ne pas masquer un brut ; chaque ligne
    brute produit une ligne normalisée de même id et même texte. Met à jour
    `corpus.json` s'il existe déjà (sinon retourne seulement les stats).
    """
    dossier = pathlib.Path(dossier)
    stats = {
        "schema": "drave.n1-naturel-10x.normalisation",
        "version": 1,
        "mapping_documente": {
            "role": "NFD sans accents, minuscules, [^a-z0-9]+ → '_', bords '_' retirés "
                    "(qualité→qualite, complément→complement, groupe nominal→groupe_nominal)",
            "forme_cible": "NFC, apostrophes/guillemets typographiques → ASCII, espaces recollés",
        },
        "splits": {},
        "global": {},
        "mapping_roles": {},
        "mapping_brut_vers_normalise": {},
    }
    tot = collections.Counter()
    mapping_roles: dict[str, dict] = collections.defaultdict(lambda: {"n": 0, "brut": ""})
    mapping_paires: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)

    for split in SPLITS:
        src = dossier / f"{split}.jsonl"
        dst = dossier / f"{split}_norm.jsonl"
        if not src.exists():
            continue
        st = collections.Counter()
        lignes_aff = 0
        with src.open(encoding="utf-8") as fin, dst.open("w", encoding="utf-8") as fout:
            for ligne in fin:
                if not ligne.strip():
                    continue
                r = json.loads(ligne)
                corps_norm, ch = normaliser_corps(r.get("corps", []))
                compact_norm = rendre_compact(corps_norm)
                st["lignes"] += 1
                for b in r.get("corps", []):
                    rb = normaliser_role(b["role"])
                    m = mapping_roles[rb]
                    m["brut"] = b["role"]
                    m["n"] += 1
                    mapping_paires[b["role"]][rb] += 1
                st["faits"] += len(corps_norm)
                st["faits_role_normalise"] += ch["role"]
                st["faits_forme_normalise"] += ch["forme"]
                st["faits_cible_normalise"] += ch["cible"]
                # faits affectés : comparaison prédication par prédication avant tri
                faits_aff = 0
                for b in r.get("corps", []):
                    if (normaliser_role(b["role"]) != b["role"]
                            or normaliser_champ(b["forme"]) != b["forme"]
                            or normaliser_champ(b["cible"]) != b["cible"]):
                        faits_aff += 1
                st["faits_affectes"] += faits_aff
                if faits_aff:
                    lignes_aff += 1
                r_norm = {
                    "id": r["id"],
                    "texte": r["texte"],
                    "compact": compact_norm,
                    "corps": corps_norm,
                    "roles": sorted({c["role"] for c in corps_norm}),
                    "template": r.get("template", "naturel"),
                    "split": r.get("split", split),
                    "longueur": longueur_qr(r["texte"], compact_norm),
                    "source": r.get("source", ""),
                    "document": r.get("document", ""),
                }
                for k in ("unite",):
                    if k in r:
                        r_norm[k] = r[k]
                fout.write(json.dumps(r_norm, ensure_ascii=False) + "\n")
        st["lignes_affectees"] = lignes_aff
        st["taux_faits_role_normalise"] = (
            round(st["faits_role_normalise"] / st["faits"], 6) if st["faits"] else 0.0)
        st["taux_faits_affectes"] = (
            round(st["faits_affectes"] / st["faits"], 6) if st["faits"] else 0.0)
        stats["splits"][split] = dict(st)
        tot.update(st)

    tot["taux_faits_role_normalise"] = (
        round(tot["faits_role_normalise"] / tot["faits"], 6) if tot["faits"] else 0.0)
    tot["taux_faits_affectes"] = (
        round(tot["faits_affectes"] / tot["faits"], 6) if tot["faits"] else 0.0)
    stats["global"] = dict(tot)
    stats["mapping_roles"] = {
        k: {"n": v["n"], "exemple_brut": v["brut"]} for k, v in sorted(mapping_roles.items())
    }
    stats["mapping_brut_vers_normalise"] = {
        brut: dict(sorted(paires.items()))
        for brut, paires in sorted(mapping_paires.items())
        if list(paires) != [brut]
    }
    stats["roles_bruts_distincts"] = len(mapping_paires)
    stats["roles_normalises_distincts"] = len(mapping_roles)

    cj = dossier / "corpus.json"
    if cj.exists():
        meta = json.loads(cj.read_text(encoding="utf-8"))
        meta["normalisation"] = stats
        cj.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return stats


# --------------------------------------------------------------------------- construction

def _stats_vides() -> dict:
    base = {
        "n": 0, "essais": 0, "rejetes_texte": 0, "exclus_reel": 0,
        "doublons": 0, "refus": 0, "trop_long": 0, "interdits": 0,
        "sources": {},
    }
    return {s: dict(base, sources={}) for s in SPLITS}


def _stat(ctx: dict, split: str, source: str) -> tuple[dict, dict]:
    st = ctx["stats"][split]
    if source not in st["sources"]:
        st["sources"][source] = {
            "n": 0, "essais": 0, "rejetes_texte": 0, "exclus_reel": 0,
            "doublons": 0, "refus": 0, "trop_long": 0, "interdits": 0,
        }
    return st, st["sources"][source]


def _examiner(s: str, split: str, source: str, document: str, ctx: dict,
              extra: dict | None = None, filtre=None) -> bool:
    """Filtre, exclut les 61, encode en RSN neutre, vérifie la longueur, ajoute."""
    st, sst = _stat(ctx, split, source)
    st["essais"] += 1
    sst["essais"] += 1
    if not texte_acceptable(s) or (filtre is not None and not filtre(s)):
        st["rejetes_texte"] += 1
        sst["rejetes_texte"] += 1
        return False
    cle = normaliser(s)
    if cle in ctx["exclus"]:
        st["exclus_reel"] += 1
        sst["exclus_reel"] += 1
        return False
    if cle in ctx["vus"]:
        st["doublons"] += 1
        sst["doublons"] += 1
        return False
    try:
        occ = ctx["n1"].encoder_texte(s, "naturel")
    except RefusSurface:
        st["refus"] += 1
        sst["refus"] += 1
        return False
    corps = [o["corps"] for o in occ]
    try:
        compact = rendre_compact(corps)
    except ValueError:
        st["interdits"] += 1
        sst["interdits"] += 1
        return False
    L = longueur_qr(s, compact)
    if L > ctx["maxlen"]:
        st["trop_long"] += 1
        sst["trop_long"] += 1
        return False
    ctx["vus"].add(cle)
    ctx["longueur_max"] = max(ctx["longueur_max"], L)
    ctx["longueur_min"] = min(ctx["longueur_min"], L)
    ligne = {
        "id": None,
        "texte": s,
        "compact": compact,
        "corps": corps,
        "roles": sorted({c["role"] for c in corps}),
        "template": "naturel",
        "split": split,
        "longueur": L,
        "source": source,
        "document": document,
    }
    if extra:
        ligne.update(extra)
    st["n"] += 1
    sst["n"] += 1
    ctx["lignes"][split].append(ligne)
    return True


def _quota_atteint(ctx: dict, split: str) -> bool:
    return len(ctx["lignes"][split]) >= ctx["quotas"][split]


def _deadline_depassee(ctx: dict) -> bool:
    if time.time() > ctx["deadline"]:
        ctx["budget_atteint"] = True
        return True
    return False


def _traiter_flux(flux, split: str, source: str, ctx: dict, cap: int | None = None,
                  filtre=None, plafond: int | None = None) -> int:
    """Traite un flux de (texte, document, extra). Retourne le nb d'unités lues."""
    _, sst = _stat(ctx, split, source)
    unites = 0
    for texte, document, extra in flux:
        if plafond is not None and unites >= plafond:
            break
        if _quota_atteint(ctx, split):
            break
        if cap is not None and sst["n"] >= cap:
            break
        if _deadline_depassee(ctx):
            break
        unites += 1
        for phrase in decouper_phrases(texte):
            if _quota_atteint(ctx, split):
                break
            if cap is not None and sst["n"] >= cap:
                break
            _examiner(phrase, split, source, document, ctx, extra=extra, filtre=filtre)
    return unites


def _traiter_paragraphes_litt(chemin: pathlib.Path, split: str, ctx: dict,
                              rng: random.Random, paras: list[tuple[int, str]] | None = None,
                              ignores: set[str] | None = None,
                              marquer_vus: bool = False,
                              plafond: int | None = None,
                              label_doc: str = "") -> dict:
    """Traite des paragraphes littéraires (mélangés) ; saute les paragraphes ignorés."""
    source = str(chemin.relative_to(RACINE))
    if paras is None:
        paras = _lire_paragraphes(chemin)
    paras = list(paras)
    rng.shuffle(paras)
    bilan = {"paragraphes_fichier": len(paras), "paragraphes_traites": 0,
             "paragraphes_ignores": 0, "plafond_atteint": False}
    for idx, p in paras:
        if plafond is not None and bilan["paragraphes_traites"] >= plafond:
            bilan["plafond_atteint"] = True
            break
        if _quota_atteint(ctx, split):
            break
        if _deadline_depassee(ctx):
            break
        h = _h_paragraphe(p)
        if ignores is not None and h in ignores:
            bilan["paragraphes_ignores"] += 1
            continue
        bilan["paragraphes_traites"] += 1
        ctx["paragraphes_traites"].add(h)
        if marquer_vus:
            ctx["paragraphes_vus"].add(h)
        document = f"{label_doc or source}#p{idx:06d}"
        for phrase in decouper_phrases(p):
            if _quota_atteint(ctx, split):
                break
            if _deadline_depassee(ctx):
                break
            _examiner(phrase, split, source, document, ctx)
    return bilan


def _flux_json_unites(chemin: pathlib.Path, rng: random.Random,
                      plafond: int | None = None):
    d = json.loads(chemin.read_text(encoding="utf-8"))
    unites = list(d.get("unites", []))
    rng.shuffle(unites)
    for i, u in enumerate(unites):
        if plafond is not None and i >= plafond:
            break
        texte = (u.get("textes") or {}).get("fra") or ""
        if not texte.strip():
            continue
        extra = {}
        if u.get("id"):
            extra["unite"] = u["id"]
        if u.get("type"):
            extra["type_unite"] = u["type"]
        if u.get("date"):
            extra["date"] = u["date"]
        yield texte, str(u.get("ref", "")), extra


def _flux_udhr(chemin: pathlib.Path, rng: random.Random, plafond: int | None = None):
    lignes = chemin.read_text(encoding="utf-8", errors="ignore").splitlines()
    idx_lignes = [(i, l) for i, l in enumerate(lignes, 1) if l.strip()]
    rng.shuffle(idx_lignes)
    for n, (i, l) in enumerate(idx_lignes):
        if plafond is not None and n >= plafond:
            break
        yield l, f"udhr_fra#l{i:02d}", {}


def _flux_corpus_fr_val(chemin: pathlib.Path, rng: random.Random,
                        plafond: int | None = None):
    lignes = chemin.read_text(encoding="utf-8", errors="ignore").splitlines()
    idx_lignes = [(i, l) for i, l in enumerate(lignes, 1) if l.strip()]
    rng.shuffle(idx_lignes)
    for n, (i, l) in enumerate(idx_lignes):
        if plafond is not None and n >= plafond:
            break
        yield l, f"corpus_fr_val#l{i:04d}", {}


def _ecrire_jsonl(chemin: pathlib.Path, lignes: list[dict]) -> None:
    with chemin.open("w", encoding="utf-8") as f:
        for r in lignes:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def _hash_court(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]


def construire_corpus(sortie: str | pathlib.Path, seed: int = SEED_DEFAUT,
                      quotas: dict | None = None, maxlen: int = MAXLEN_DEFAUT,
                      budget_secondes: float = BUDGET_DEFAUT,
                      plafonds: dict | None = None,
                      ecrire_norm: bool = True) -> dict:
    """Construit le corpus 10× (bruts + normalisés + corpus.json + empreintes.json)."""
    t0 = time.time()
    sortie = pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    q = dict(QUOTAS_DEFAUT)
    if quotas:
        q.update({k: int(v) for k, v in quotas.items()})
    P = dict(plafonds or {})
    rng = random.Random(seed)
    n1 = N1Surface()
    exclus = _jeu_reel_exclu()

    ctx = {
        "n1": n1, "exclus": exclus, "vus": set(), "maxlen": maxlen,
        "quotas": q, "stats": _stats_vides(),
        "lignes": {s: [] for s in SPLITS},
        "deadline": t0 + float(budget_secondes), "budget_atteint": False,
        "longueur_max": 0, "longueur_min": 0,
        "paragraphes_vus": set(), "paragraphes_traites": set(),
    }
    bilan: dict[str, dict] = {}

    # Paragraphes val/test : calcul des empreintes pour exclure tout mélange documentaire.
    p_val = _lire_paragraphes(RACINE / "data/corpus_litt_propre/val.txt")
    p_test = _lire_paragraphes(RACINE / "data/corpus_litt_propre/test.txt")
    h_val = {_h_paragraphe(p) for _, p in p_val}
    h_test = {_h_paragraphe(p) for _, p in p_test}
    paragraphes_val_test = h_val | h_test
    ctx["paragraphes_vus"] = set(paragraphes_val_test)

    # 1) val et test depuis litt_propre (documents distincts, partagés sautés)
    bilan["litt_val"] = _traiter_paragraphes_litt(
        RACINE / "data/corpus_litt_propre/val.txt", "val", ctx, rng, paras=p_val,
        ignores=None, marquer_vus=True, plafond=P.get("litt_val_paragraphes"))
    bilan["litt_test"] = _traiter_paragraphes_litt(
        RACINE / "data/corpus_litt_propre/test.txt", "test", ctx, rng, paras=p_test,
        ignores=h_val, marquer_vus=True, plafond=P.get("litt_test_paragraphes"))

    # 2) train : littérature propre, puis littérature (unique hors litt), puis wiki
    bilan["litt_train"] = _traiter_paragraphes_litt(
        RACINE / "data/corpus_litt_propre/train.txt", "train", ctx, rng,
        ignores=paragraphes_val_test, marquer_vus=True,
        plafond=P.get("litt_train_paragraphes"))
    if not _quota_atteint(ctx, "train") and not _deadline_depassee(ctx):
        bilan["litterature"] = _traiter_paragraphes_litt(
            RACINE / "data/corpus_fr_litterature.txt", "train", ctx, rng,
            ignores=ctx["paragraphes_vus"], marquer_vus=True,
            plafond=P.get("litt_litterature_paragraphes"))

    wiki_train_arts, wiki_ext_arts = collecter_articles_wiki(
        RACINE / "data/wiki_fr/articles.txt",
        lignes_max=P.get("wiki_lignes_max"),
        cap_articles=P.get("wiki_cap_articles"))
    rng.shuffle(wiki_train_arts)
    rng.shuffle(wiki_ext_arts)
    if not _quota_atteint(ctx, "train") and not _deadline_depassee(ctx):
        flux = ((c, t, {}) for t, c in wiki_train_arts)
        bilan["wiki_train"] = {
            "articles_selectionnes": len(wiki_train_arts),
            "articles_lus": _traiter_flux(
                flux, "train", "data/wiki_fr/articles.txt", ctx,
                plafond=P.get("wiki_train_articles")),
        }

    # 3) test externe : sources tenues à l'écart + documents wiki tenus à l'écart
    q_ext = q["test_externe"]
    if q_ext > 0 and not _deadline_depassee(ctx):
        for source_rel, _nom in SOURCES_JSON_FR:
            if _quota_atteint(ctx, "test_externe"):
                break
            cap = max(1, int(round(q_ext * REPARTITION_EXTERNE[source_rel])))
            chemin = RACINE / source_rel
            flux = _flux_json_unites(chemin, rng, plafond=P.get("unites_" + _nom))
            bilan["externe_" + _nom] = {
                "cap": cap,
                "unites_lues": _traiter_flux(
                    flux, "test_externe", source_rel, ctx, cap=cap),
            }
        if not _quota_atteint(ctx, "test_externe"):
            source_rel = "data/udhr/_fra.txt"
            cap = max(1, int(round(q_ext * REPARTITION_EXTERNE[source_rel])))
            flux = _flux_udhr(RACINE / source_rel, rng, plafond=P.get("udhr_lignes"))
            bilan["externe_udhr"] = {
                "cap": cap,
                "unites_lues": _traiter_flux(
                    flux, "test_externe", source_rel, ctx, cap=cap),
            }
        if not _quota_atteint(ctx, "test_externe"):
            source_rel = "data/corpus_fr_val.txt"
            cap = max(1, int(round(q_ext * REPARTITION_EXTERNE[source_rel])))
            flux = _flux_corpus_fr_val(
                RACINE / source_rel, rng, plafond=P.get("corpus_fr_val_lignes"))
            bilan["externe_corpus_fr_val"] = {
                "cap": cap,
                "unites_lues": _traiter_flux(
                    flux, "test_externe", source_rel, ctx, cap=cap,
                    filtre=filtre_externe_corpus_fr_val),
            }
        if not _quota_atteint(ctx, "test_externe"):
            flux = ((c, t, {}) for t, c in wiki_ext_arts)
            bilan["wiki_externe"] = {
                "articles_selectionnes": len(wiki_ext_arts),
                "articles_lus": _traiter_flux(
                    flux, "test_externe", "data/wiki_fr/articles.txt", ctx,
                    plafond=P.get("wiki_externe_articles")),
            }

    # 4) finalisation : mélange déterministe, ids, statistiques de longueur
    rng_final = random.Random(seed + 1000)
    stats_finales = ctx["stats"]
    for split in SPLITS:
        lignes = ctx["lignes"][split]
        rng_final.shuffle(lignes)
        for i, r in enumerate(lignes):
            r["id"] = f"nat10-{split}-{i:05d}"
        if lignes:
            st = stats_finales[split]
            st["longueur_min"] = min(r["longueur"] for r in lignes)
            st["longueur_max"] = max(r["longueur"] for r in lignes)
            st["longueur_moyenne"] = round(
                sum(r["longueur"] for r in lignes) / len(lignes), 2)
            st["roles_distincts"] = len({role for r in lignes for role in r["roles"]})
        else:
            stats_finales[split].update(
                {"longueur_min": 0, "longueur_max": 0, "longueur_moyenne": 0.0,
                 "roles_distincts": 0})
        _ecrire_jsonl(sortie / f"{split}.jsonl", lignes)

    # Empreintes ids/textes normalisés pour le test de non-fuite sans relire 45k lignes.
    empreintes = {
        "schema": "drave.n1-naturel-10x.empreintes",
        "version": 1,
        "algo": "sha256",
        "troncature_hex": 16,
        "texte_normalise": "tools.modele_natif_3niveaux.normaliser",
        "splits": {},
    }
    for split in SPLITS:
        lignes = ctx["lignes"][split]
        empreintes["splits"][split] = {
            "n": len(lignes),
            "ids": sorted({_hash_court(r["id"]) for r in lignes}),
            "textes": sorted({_hash_court(normaliser(r["texte"])) for r in lignes}),
        }
    (sortie / "empreintes.json").write_text(
        json.dumps(empreintes, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8")

    # 5) normalisation des rôles/forme/cible (fichiers *_norm.jsonl)
    norm_stats = normaliser_corpus(sortie) if ecrire_norm else None

    # 6) corpus.json : stats par split et par source, exclusions, holdout, temps
    par_source: dict[str, dict] = {}
    for split in SPLITS:
        st = stats_finales[split]
        for source, ss in st["sources"].items():
            agg = par_source.setdefault(source, collections.Counter())
            agg.update({k: v for k, v in ss.items() if isinstance(v, int)})
            agg["_splits_" + split] += ss["n"]

    # Les compteurs par source ne doivent pas inclure les clés internes de split.
    par_source_clean = {}
    for source, agg in sorted(par_source.items()):
        d = {k: v for k, v in agg.items() if not k.startswith("_splits_")}
        d["splits"] = {s: agg.get("_splits_" + s, 0) for s in SPLITS
                       if agg.get("_splits_" + s, 0) or s in stats_finales[s]["sources"]}
        par_source_clean[source] = d

    meta = {
        "schema": "drave.n1-neural.corpus-naturel-10x",
        "version": 1,
        "date": datetime.date.today().isoformat(),
        "seed": seed,
        "maxlen": maxlen,
        "maxlen_secours": MAXLEN_SECOURS,
        "maxlen_secours_utilise": False,
        "formule_longueur": "len(('Q: ' + texte + '\\nR: ' + compact + '\\n').encode('utf-8'))",
        "quotas": q,
        "fichiers": {
            "bruts": {s: f"{s}.jsonl" for s in SPLITS},
            "normalises": {s: f"{s}_norm.jsonl" for s in SPLITS},
            "empreintes": "empreintes.json",
        },
        "stats": stats_finales,
        "par_source": par_source_clean,
        "sources_par_split": {s: sorted(stats_finales[s]["sources"]) for s in SPLITS},
        "sources_ignorees": SOURCES_IGNOREES,
        "exclusion_jeu_reel": {
            "fonction": "tools.n1_neural_rsn._jeu_reel_exclu()",
            "correspondance": "normaliser(texte) (NFC, minuscules, espaces recollés, ponctuation finale retirée)",
            "cles_normalisees": len(exclus),
            "detail": "61 phrases gold-analyseur + 5 phrases EN (union normalisée)",
            "fichiers_gold_modifies": False,
        },
        "holdout_externe": {
            "sources_entieres_hors_train": sorted(REPARTITION_EXTERNE),
            "wiki": {
                "source": "data/wiki_fr/articles.txt",
                "hachage": "sha256(titre.encode('utf-8'))[:8] big-endian",
                "document_tenu": f"hash % {WIKI_MOD_TENU} == 0 (5 %)",
                "document_externe": f"hash % {WIKI_MOD_EXTERNE} == 0 (0,5 %, inclus dans tenu)",
                "echantillon_train": f"hash % {WIKI_MOD_TRAIN} < {WIKI_TRAIN_SEUIL} et hash % {WIKI_MOD_TENU} != 0 (7 %)",
                "articles_train_selectionnes": len(wiki_train_arts),
                "articles_externe_selectionnes": len(wiki_ext_arts),
            },
            "repartition": {k: {"part": v, "cap": max(1, int(round(q_ext * v)))}
                            for k, v in REPARTITION_EXTERNE.items()},
            "documents_externe": sorted({r["document"] for r in ctx["lignes"]["test_externe"]
                                         if r["source"] == "data/wiki_fr/articles.txt"}),
        },
        "controles": {
            "paragraphes_val_test_exclus_du_train": len(paragraphes_val_test),
            "paragraphes_val_test_ignores": bilan["litt_train"].get("paragraphes_ignores", 0),
            "paragraphes_litterature_ignores": bilan.get("litterature", {}).get("paragraphes_ignores", 0),
            "textes_normalises_communs_entre_splits": 0,
        },
        "bilan": bilan,
        "normalisation": norm_stats,
        "temps_generation_s": round(time.time() - t0, 2),
        "budget_secondes": float(budget_secondes),
        "budget_atteint": bool(ctx["budget_atteint"]),
    }
    (sortie / "corpus.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return meta


# --------------------------------------------------------------------------- CLI

def main() -> None:
    ap = argparse.ArgumentParser(description="Corpus naturel français 10× pour N1 neural.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("corpus", help="construire les jeux bruts + normalisés + stats")
    c.add_argument("--sortie", default=str(RACINE / "work/n1-naturel-10x"))
    c.add_argument("--seed", type=int, default=SEED_DEFAUT)
    c.add_argument("--maxlen", type=int, default=MAXLEN_DEFAUT)
    c.add_argument("--budget", type=float, default=BUDGET_DEFAUT,
                   help="budget de génération en secondes (défaut 290)")
    c.add_argument("--train", type=int, default=QUOTAS_DEFAUT["train"])
    c.add_argument("--val", type=int, default=QUOTAS_DEFAUT["val"])
    c.add_argument("--test", type=int, default=QUOTAS_DEFAUT["test"])
    c.add_argument("--externe", type=int, default=QUOTAS_DEFAUT["test_externe"])

    n = sub.add_parser("normaliser", help="produire les fichiers *_norm.jsonl")
    n.add_argument("--dossier", default=str(RACINE / "work/n1-naturel-10x"))

    args = ap.parse_args()
    if args.cmd == "corpus":
        quotas = {"train": args.train, "val": args.val, "test": args.test,
                  "test_externe": args.externe}
        meta = construire_corpus(args.sortie, seed=args.seed, quotas=quotas,
                                 maxlen=args.maxlen, budget_secondes=args.budget)
        n_g = meta["normalisation"]["global"] if meta.get("normalisation") else {}
        print(json.dumps({
            "sortie": str(args.sortie),
            "n": {s: meta["stats"][s]["n"] for s in SPLITS},
            "maxlen": meta["maxlen"],
            "temps_generation_s": meta["temps_generation_s"],
            "budget_atteint": meta["budget_atteint"],
            "faits_normalises": {k: n_g.get(k, 0) for k in (
                "faits", "faits_role_normalise", "faits_affectes", "taux_faits_role_normalise")},
        }, ensure_ascii=False, indent=1))
    elif args.cmd == "normaliser":
        st = normaliser_corpus(args.dossier)
        print(json.dumps(st["global"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
