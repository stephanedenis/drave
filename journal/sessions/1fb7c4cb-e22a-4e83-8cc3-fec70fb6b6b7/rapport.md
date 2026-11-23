# Session 1fb7c4cb — Optimisation Drave natif par adressage Huffman

> **Journaux :** [le jour](../../2026-11-23/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `1fb7c4cb-e22a-4e83-8cc3-fec70fb6b6b7` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-11-23 13:17 |
| Durée | 0.1 h |
| Tours | 1 |
| Messages | 18 |
| Appels d'outils | 28 |
| Fichiers touchés | 0 |
| Commandes | 17 |
| Sous-agents | 0 |
| Commits | 0 |
| Compactages de contexte | 0 |

## 1. Ce qui a été demandé

**Tour 1** — révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif (tu as le droit d'améliorer le moteur!) pour valider de nouveaux mécanismes d'optimisations des listes (adressage huffman)

## 2. Déroulé, étape par étape

### Tour 1 — révise le roadmap et l'état actuel, puis à la lumière des derniers essais préparons un tout petit modèle en Drave natif  … [122 caractères tronqués]

*28 appels d'outils.* Actions notables :

- bash — List root and check doc sizes
- bash — Show recent commits and status
- read
- bash — Find Huffman references across repo
- bash — List recent journal dirs and reports
- bash — Find address-related reports
- bash — Inspect source tree
- bash — List source files and native tools
- bash — Check native tool sizes and gates
- bash — Read DRVM format head
- bash — Check time, GPU, CPU, disk
- bash — Grep docs for adressage/Huffman
- bash — Read glossary family section, find 2.17 case
- bash — Read gap-coding and unary glossary entries
- … et 4 autres

**Synthèse produite :**

⏵ Reading the roadmap and current state in the Drave repo

I'll start by reading the roadmap and current state documents, then look at the latest experiments.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|

### Commandes exécutées (échantillon)

- **T1** List root and check doc sizes
- **T1** Show recent commits and status
- **T1** Find Huffman references across repo
- **T1** List recent journal dirs and reports
- **T1** Find address-related reports
- **T1** Inspect source tree
- **T1** List source files and native tools
- **T1** Check native tool sizes and gates
- **T1** Read DRVM format head
- **T1** Check time, GPU, CPU, disk
- **T1** Grep docs for adressage/Huffman
- **T1** Read glossary family section, find 2.17 case
- **T1** Read gap-coding and unary glossary entries
- **T1** Read list-mode and unary reports
- **T1** Read 8bits Kraft context
- **T1** Check gates runner and env
- **T1** Inspect a gate script and registry format

## 4. Mesures et résultats marquants

- **T1** `643f479c A6 — LA SEGMENTATION PAR SEUILS POSITIFS ET NÉGATIFS NE TROUVE PAS DE GROUPES (PARTAGE 0,78-0,95, NOYAU NÉGATIF 4 %, PAIRES OU CHAÎNES) : CHAQUE NEURONE A SON JEU DE CONNEXIONS PRIVÉ`
- **T1** `ad9906a0 A5 CLOS — RAPPORT FINAL DU TERNAIRE : L'ENTROPIE EST AU PLANCHER (1,585 B/P, JACCARD = I.I.D. À LA 4ᵉ DÉCIMALE), LA LOCALITÉ EST NULLE ; RESTENT LE SEUIL (−9 À −13 %) ET LE MASQUE À 40 % (−12`
- **T1** `015472d9 ÉTAT — LA PUCE A5 RAMENÉE À 55 MOTS : LE VERDICT SUR L'ORDRE (0-2,5 %) ET SUR LE MASQUE (−12,5 %) CONSERVÉ, LES LIENS AUSSI`
- **T1** `2685cf58 A5 — L'ORDRE SIGNIFIANT DES ADRESSES NE GAGNE QUE 0 À 2,5 % (LES LISTES SONT AU PLANCHER D'ENTROPIE À 0,3 % PRÈS) ; LE LEVIER EST LA REPRÉSENTATION : MASQUE À 40 % + SIGNES + ÉCHELLES = 7 663`
- **T1** `e894ab02 A5 — LA MÉTRIQUE NON BIAISÉE DIVISE LE SIGNAL SÉMANTIQUE PAR CINQ : 12 % DES CONCEPTS ONT UNE TRADUCTION DANS LE TOP-10 (0 % AU HASARD) ET 4,9 % DE RAPPEL MORPHOLOGIQUE (0 %), PAS LES « CINQ `
- **T1** `3db1ee1e A5 — LES COUCHES DU MILIEU NE SONT PAS MOINS DIFFUSES (FENÊTRE IDENTIQUE À B=32 ET B=128 SUR 0/15/23/31/39/47/63) ; SEULE LA DERNIÈRE DIFFÈRE : RANG 77 % CONTRE 86-89 %, LIGNES 3,82× CONTRE 1`
- **T1** `e0870191 A5 — LA LOCALITÉ DES POIDS EST NULLE SUR LE 27B (DROITE 45° AU BF16 COMME AU TERNAIRE) ; LE SEUL GAIN EST LE SEUIL : 1,55 B/P CONTRE 1,71 À ERREUR ÉGALE, −9 À −13 %`
- **T1** `e50c2cfc COÛT — L'AGENT DSH COÛTE 1 005× LE PROFESSEUR (149,03 $ CONTRE 0,148 $ SUR 54 JOURS) ; 60 % AU PLEIN TARIF, 56 % EN LECTURE DE CACHE — LA NUIT N'EST PAS « ZÉRO API »`
- **T1** `7690c5f9 README — LE PALIER 1 DANS LA VITRINE : LE 34 M ÉCRIT 67 % DE MOTS RÉELS, LE 100 M 75 %, LE 100 M SUR 3,4 Go 85 % — LA DONNÉE EST LE LEVIER, PAS LA TAILLE (30× MOINS DE JETONS VUS)`
- **T1** `Quadro RTX 5000, 16384 MiB, 10732 MiB, 0 %`
- **T1** `/dev/mapper/system-root   11T  9,1T  1,8T  84% /home/stephane/Data13TB`
- **T1** `docs/theorie/glossaire/entrees/entropie-huffman-inegalite-de-kraft.md:4:> **TL;DR — Entropie · Huffman · inégalité de Kraft.** L'*entropie* d'une source est le nombre minimal de bits par symbole qu'on`
- **T1** `(l'« échappement »). Mesuré : 99,9997 % des écarts tiennent sur un octet, et la`
- **T1** `qu'un code préfixe doit respecter. Le dépôt a **retiré** un gain annoncé de ×2,17`
- **T1** `reports/bilan-multi-materiel.md:92:| « Encodage hybride ×2,17 » | **Retirée** — le code proposé viole l'inégalité de Kraft (Σ2^−l = 1,992 > 1) |`
- **T1** `reports/rapport-8bits.md:56:   s'exprimer — c'est là que les gains mesurés (×2,17) se trouvent.`
- **T1** `reports/rapport-a83a-coupe.md:30:- **f32** : 113,0068 ; variance **8,9 %** ; coûts 0,52–17,09 → ✅.`
- **T1** `Mesures sur **qwen2 Q8_0** (494.0 M poids, densité 99.2 %).`
- **T1** `| 1 carte FPGA (9,66 Go/s) | 1.4 tok/s | 0.26 tok/s |`
- **T1** `| 4 cartes FPGA | 5.5 tok/s | 1.04 tok/s |`
- **T1** `| CPU (28,7 Go/s) | 4.1 tok/s | 0.77 tok/s |`
- **T1** `taille, on paie 3,13× en opérations — largement abordable sur un FPGA où 95 %`
- **T1** `**Le ×2,17 annoncé ci-dessous est FAUX.** Le modèle de coût omettait :`
- **T1** `**3,731 b/poids** pour ce Q4_0 (gain maximal ×1,07).`
- **T1** `vaut 7.65 b/poids et un vrai code de Huffman atteint 7.67 b/poids, soit **×1.04**.`
- **T1** `s'exprimer — c'est là que les gains mesurés (×2,17) se trouvent.`
- **T1** `| « Encodage hybride ×2,17 » | **Retirée** — le code proposé viole l'inégalité de Kraft (Σ2^−l = 1,992 > 1) |`
- **T1** `| « Fusion divergente au rang 0 » et « 7,53 G évts/s » | **Fausses** — un état partagé à deux contrats de nettoyage ; valeurs réelles 3,66 / 4,99 G |`
- **T1** `| Perplexité 20,29 (harnais Python) | **Invalidée** — `bpe_np.py` s'écarte du vrai pré-tokenizer Qwen2 sur 5 points (5,2 % d'identifiants). Le tokenizer Rust est conforme 737/737 ; la mesure est à rep`
- **T1** `| « 27 PE suffisent, 3 % de la logique » | **Corrigée** — en comptant le lecteur : 51 voies, 41 % de la logique et 41 % de la M20K |`

