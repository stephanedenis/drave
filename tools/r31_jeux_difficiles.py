"""Variante difficile des jeux R31 bornés — transformation déterministe CPU.

Lit en streaming les JSONL de `work/r31-jeux-bornes/` et écrit ceux de
`work/r31-jeux-difficiles/` en cassant l'appariement de surface : questions
paraphrasées sans nommer la maison (section ou pronom « elle » avec antécédent),
distracteur de code dans le contexte borné, formats de code variés dans les
distracteurs ; réponse, citation et partition par document conservées.
Le pré-enregistrement `work/r31-jeux-difficiles/preregistrement.md` doit exister
avant toute génération. Aucun fichier source modifié.
"""
from __future__ import annotations

import argparse
import json
import pathlib

RACINE = pathlib.Path(__file__).resolve().parents[1]
SOURCE_DEFAUT = RACINE / "work" / "r31-jeux-bornes"
SORTIE_DEFAUT = RACINE / "work" / "r31-jeux-difficiles"
PREREG = SORTIE_DEFAUT / "preregistrement.md"
NOMS = ("train", "val", "test", "controles_negatifs")

import re  # noqa: E402

RE_MAISON = re.compile(r"\bmaison\s+([^\W\d_][\w'’\-]*)")
RE_FAIT_MAISON = re.compile(r"Le sceau de la maison ([^\W\d_][\w'’\-]*) porte le code")
RE_SECTION = re.compile(r"(?m)^Section\s+(\d+)\.\s*")

INSTR_REPONDRE = (
    "Réponds brièvement à la question en t'appuyant uniquement sur le document. "
    "Termine ta réponse par « (section N) » où N est le numéro de la section contenant "
    "l'information. Si l'information n'est pas dans le document, écris exactement « inconnu »."
)
INSTR_REFUSER = (
    "Appuie-toi uniquement sur le document pour répondre à la question. Si l'information "
    "ne s'y trouve pas, écris exactement « inconnu »."
)


def doc_num(doc_id: str) -> int:
    return int(doc_id[3:])


def extraire_maison_question(question: str) -> str:
    m = RE_MAISON.search(question)
    if not m:
        raise ValueError(f"maison absente de la question : {question!r}")
    return m.group(1)


def maison_cible(exemple: dict) -> str:
    for texte in (exemple.get("gist") or "", exemple.get("entree") or ""):
        m = RE_FAIT_MAISON.search(texte)
        if m:
            return m.group(1)
    raise ValueError(f"fait cible introuvable pour {exemple.get('id')}")


def phrase_distractrice(n: int) -> str:
    code = f"{100 + 7 * n:03d}"
    r = n % 4
    if r == 0:
        return f"La clé de la maison Ombrel porte le code ZZ-{code}."
    if r == 1:
        return f"Un coffret de la maison Riveline porte le code zz {code}."
    if r == 2:
        return f"Un billet égaré mentionne le code ZZ{code}."
    return f"Le registre de la maison Sylvane indique le code zz-{code}."


def ajouter_contexte(entree: str, addition: str) -> str:
    if "Gist :" not in entree:
        raise ValueError("contexte absent")
    q_idx = entree.index("Question :")
    g_idx = entree.index("Gist :") + len("Gist :")
    contexte = entree[g_idx:q_idx]
    bornes = list(RE_SECTION.finditer(contexte))
    if not bornes:
        raise ValueError("sections absentes")
    fin = bornes[1].start() if len(bornes) > 1 else len(contexte)
    brut = contexte[bornes[0].end():fin]
    pos = g_idx + bornes[0].end() + len(brut.rstrip())
    return entree[:pos] + " " + addition + entree[pos:]


def remplacer_question(entree: str, nouvelle: str) -> str:
    idx = entree.index("Question :")
    return entree[:idx] + "Question : " + nouvelle


def textes_tache(tache: str, pronom: bool, n_section: int) -> tuple[str, str]:
    """Retourne (question, instruction) paraphrasées sans nommer la maison."""
    if tache == "repondre":
        q = ("Quel est le code du sceau de l'entité désignée par « elle » ?" if pronom
             else f"Quel est le code du sceau mentionné à la section {n_section} ?")
        return q, INSTR_REPONDRE
    if tache == "resumer":
        if pronom:
            return (
                "Résume le document en une phrase courte en citant le code du sceau de "
                "l'entité désignée par « elle ».",
                "Résume le document en une phrase courte (30 mots maximum) sans rien inventer. "
                "Inclus le code du sceau de l'entité désignée par « elle » et termine par « (section N) ».",
            )
        return (
            f"Résume le document en une phrase courte en citant le code du sceau de la section {n_section}.",
            "Résume le document en une phrase courte (30 mots maximum) sans rien inventer. "
            f"Inclus le code du sceau mentionné à la section {n_section} et termine par « (section N) ».",
        )
    if tache == "extraire":
        if pronom:
            return (
                "Extrais le span exact qui donne le code du sceau de l'entité désignée par « elle ».",
                "Extrais le span exact du document qui donne le code du sceau de l'entité "
                "désignée par « elle ». Recopie-le tel quel, sans le reformuler.",
            )
        return (
            f"Extrais le span exact qui donne le code du sceau mentionné à la section {n_section}.",
            "Extrais le span exact du document qui donne le code du sceau mentionné à la "
            f"section {n_section}. Recopie-le tel quel, sans le reformuler.",
        )
    raise ValueError(f"tâche inconnue : {tache}")


def transformer(exemple: dict) -> dict:
    out = dict(exemple)
    tache = exemple["tache"]
    ctrl = exemple.get("controle_negatif")
    n = doc_num(exemple["doc_id"])
    pronom = n % 2 == 0
    q0 = exemple["question"]
    if ctrl == "closed_book":
        x = extraire_maison_question(q0)
        new_q = (f"Quel code est attribué au sceau de la maison {x} ?" if pronom
                 else f"Quelle est la valeur du code du sceau de la maison {x} ?")
        out.update(instruction=INSTR_REPONDRE, question=new_q,
                   entree="Question : " + new_q, gist="")
        return out
    if ctrl == "wrong_gist":
        x = extraire_maison_question(q0)
        new_q = (f"Quel est le code du sceau que l'on associe à la maison {x} ?" if pronom
                 else f"Quel code de sceau correspond à la maison {x} ?")
        addition = phrase_distractrice(n)
        new_entree = remplacer_question(ajouter_contexte(exemple["entree"], addition), new_q)
        out.update(instruction=INSTR_REPONDRE, question=new_q, entree=new_entree,
                   gist=(exemple.get("gist") or "") + " " + addition)
        return out
    if tache == "refuser":
        x = extraire_maison_question(q0)
        new_q = (f"Quel code porte le sceau de la maison {x} ?" if pronom
                 else f"Quel est le code associé au sceau de la maison {x} ?")
        addition = phrase_distractrice(n)
        if pronom:
            addition += f" Dans ce passage, « elle » désigne la maison {maison_cible(exemple)}."
        new_entree = remplacer_question(ajouter_contexte(exemple["entree"], addition), new_q)
        out.update(instruction=INSTR_REFUSER, question=new_q, entree=new_entree,
                   gist=(exemple.get("gist") or "") + " " + addition)
        return out
    new_q, new_instruction = textes_tache(tache, pronom, exemple["section_fait"])
    addition = phrase_distractrice(n)
    if pronom:
        addition += f" Dans ce passage, « elle » désigne la maison {maison_cible(exemple)}."
    new_entree = remplacer_question(ajouter_contexte(exemple["entree"], addition), new_q)
    out.update(instruction=new_instruction, question=new_q, entree=new_entree,
               gist=(exemple.get("gist") or "") + " " + addition)
    return out


def generer(source=SOURCE_DEFAUT, sortie=SORTIE_DEFAUT) -> dict[str, int]:
    if not PREREG.exists():
        raise SystemExit("pré-enregistrement absent : écrire preregistrement.md avant d'appliquer")
    source, sortie = pathlib.Path(source), pathlib.Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    compte: dict[str, int] = {}
    for nom in NOMS:
        lignes = 0
        with open(source / f"{nom}.jsonl", encoding="utf-8") as f_in, \
                open(sortie / f"{nom}.jsonl", "w", encoding="utf-8") as f_out:
            for ligne in f_in:
                if not ligne.strip():
                    continue
                nouveau = transformer(json.loads(ligne))
                f_out.write(json.dumps(nouveau, ensure_ascii=False, allow_nan=False) + "\n")
                lignes += 1
        compte[nom] = lignes
    return compte


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Variante difficile des jeux R31 bornés (CPU)")
    p.add_argument("--source", default=str(SOURCE_DEFAUT))
    p.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    args = p.parse_args(argv)
    compte = generer(args.source, args.sortie)
    print("généré:", json.dumps(compte, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
