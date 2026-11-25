# 2026-11-24 — Moteur : chargement, calcul, listes, quantification

> **Généré** par `tools/journal_auto.py` (sources : git + `journal/sessions/`).
> Seul le bloc « notes » en fin de fichier est écrit à la main et préservé.
> Heures en **HAE** (EDT, UTC−4), lues dans git. Index du jour : [README.md](README.md). Convention : `docs/methode/organisation-du-depot.md`.

## Commits du jour (4)

| heure | commit | fait | fichiers |
|---|---|---|---|
| 09:33 | `303eba5f` | JOURNAL — LE 24/11 : LE DÉCODEUR RUST DONNE LA MÊME PERPLEXITÉ, LE 34 M TRANCHE, LE PLAN 2×2 CORRIGE (LE SIGNE SUIT LE PAS, PAS LA TAILLE), ET LES DEUX AXES QUI RESTENT SONT MESURÉS (EXÉCUTION ×1,3 SUR GPU, DISTRIBUTION ×2,67) | `en-cours.md`, `README.md`, `mesures.md` (+5) |
| 12:28 | `3ed968d1` | A2.6 — CLOS : LA RÈGLE VOIT, COMPTE LES CLUSTERS ET DÉCIDE ; LA ROADMAP DÉSIGNE A6.2 (LE MOE 18,56 Go) ET LE NOYAU STRUCTURÉ DES LISTES | `en-cours.md`, `roadmap.md`, `README.md` (+5) |
| 20:49 | `5583fbe0` | JOURNAL — LE 24/11 : LA COALESCENCE TRANCHE (JOINT ÷2 SANS PERTE, ADRESSES ×5,73), ET LA NOTE HUMAINE RESTE DANS MOTEUR | `README.md`, `attention.md`, `distribue.md` (+11) |
| 23:47 | `3cc8238a` | ÉTAT — LA PUCE LISTES SE COMPACTE (3 995 MOTS) | `en-cours.md`, `README.md`, `attention.md` (+12) |

## Chiffres du jour

`÷2` · `×5,73` · `18,56 Go` · `×2` · `×1,3` · `×2,67`

*Extraits des sujets de commit et des étapes — le détail et les conditions sont dans la fiche correspondante de `reports/`.*

## Sessions actives ce jour

- `2abacbb9-10cb-4862-923d-18bf7068bef9` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:38, 0.0 h) → [rapport](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/rapport.md) · [digest](../sessions/2abacbb9-10cb-4862-923d-18bf7068bef9/digest.md)
- `4586c3b7-b963-4483-8177-54150a075c38` — Stratégies DRave natif sur FPGA (début 2026-11-24 19:12, 0.7 h) → [rapport](../sessions/4586c3b7-b963-4483-8177-54150a075c38/rapport.md) · [digest](../sessions/4586c3b7-b963-4483-8177-54150a075c38/digest.md)
- `a9775987-49a7-4c03-82b1-375e8f0c5e03` — Clôturer les sessions du workspace (début 2026-11-22 09:31, 47.5 h) → [rapport](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/rapport.md) · [digest](../sessions/a9775987-49a7-4c03-82b1-375e8f0c5e03/digest.md)
- `b241c85d-2496-429c-b70e-fb63308fca7c` — Tu es le sous-agent « (début 2026-11-24 08:25, 0.3 h) → [rapport](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/rapport.md) · [digest](../sessions/b241c85d-2496-429c-b70e-fb63308fca7c/digest.md)
- `f0a900f6-8039-4d1e-b9c5-c2526111472c` — Optimisation flux événements par coalescence (début 2026-11-24 20:10, 2.3 h) → [rapport](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/rapport.md) · [digest](../sessions/f0a900f6-8039-4d1e-b9c5-c2526111472c/digest.md)
- `f782eaac-c67d-46c8-9e8b-9ba21be63d4f` — Optimisation Drave natif par adressage Huffman (début 2026-11-24 07:39, 16.3 h) → [rapport](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/rapport.md) · [digest](../sessions/f782eaac-c67d-46c8-9e8b-9ba21be63d4f/digest.md)

<!-- notes -->
**Coalescence des flux (20 h 10 → 20 h 45).** La question — « peut-on additionner les événements
avant de les écrire pour réduire le flux ? » — a deux réponses mesurées, et elles n'ont pas le
même signe. **Adresses voisines** : ÷2 d'octets, mais la PPL de rejeu passe de 27,4964 à
**157,5589** (×5,73) ; le contrôle **sans addition** fait **mieux** (72,4847, ×2,64) —
additionner au mauvais canal est pire que jeter. **Mêmes adresses** (le résidu `o + d`) :
2 752 046 → **1 376 069** événements, 8,30 → **4,15 Mo**, PPL **27,5080** contre **27,5087** —
÷2 sans perte. La leçon : la coalescence n'est pas une propriété de la taille, c'est une
propriété de l'**algèbre** du consommateur ; l'axe des adresses n'a pas de métrique
(cos adjacent de `ffn_gate` = 0,031, comme au hasard) — [fiche](../reports/rapport-coalescence-flux.md).

**Map-fold afférent (22 h 20).** Le même exercice avec les listes **afférentes** (une par
destination) : le frame est le **même** — écart 0,0000 % sur `attn_q`, +0,18 % sur `ffn_gate`
(les en-têtes `D` contre `S`) — et le fold donne les **mêmes pré-activations** (30/30).
La consolidation est donc **direction-agnostique** : le choix efférent/afférent n'est pas un
codec, c'est un **mode**. Le critère est le **working set** : le pull (afférent) garde `S×2`
(1,8 Ko) chaud et streame les poids ; le push (efférent) garde `D×4` (3,6–19,5 Ko) chaud.
Sur le 0,5 B les deux tiennent en L1, donc c'est la **densité** (22 %) qui décide ; à 4k/14k,
`ffn_gate` (accumulateur 57 Ko > L1) passe en pull et `ffn_down` en push. FPGA : 4,32 M
événements = **38,4 ms** contre **0,89 ms** de DDR3 — borné par les **événements**, pas par les
octets ; le CSR afférent est plus régulier (pas de scatter). [Fiche](../reports/rapport-map-fold-afferent.md).

*Le commit `e972f793` s'intitule « compteurs 854/1227 » alors que son arbre porte **855/1228** :
la fiche map-fold y a été emportée par le `git add` de l'autre session ; le contenu est juste,
le titre est en retard d'un fichier.*
<!-- /notes -->
