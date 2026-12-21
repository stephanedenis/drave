# 2026-12-20

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-20/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**26 commits** · **5 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 4 | [distribue.md](distribue.md) |
| docs | 3 | [docs.md](docs.md) |
| memoire | 3 | [memoire.md](memoire.md) |
| mesures | 6 | [mesures.md](mesures.md) |
| modele | 3 | [modele.md](modele.md) |
| portes | 7 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `38c7e53b-fd13-4c30-882e-34cc35c01892` | Réponds simplement: OK | 2026-12-20 17:57 | 0.0 h | [rapport](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/rapport.md) · [digest](../sessions/38c7e53b-fd13-4c30-882e-34cc35c01892/digest.md) |
| `40e0ebff-e131-4bc9-8561-8c483e28d8b8` | Vérification état projet vision roadmap | 2026-12-18 09:23 | 62.2 h | [rapport](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/rapport.md) · [digest](../sessions/40e0ebff-e131-4bc9-8561-8c483e28d8b8/digest.md) |
| `a1801d4d-74cf-44ec-a409-c240e11ff56c` | Reprise des chantiers FPGA | 2026-12-19 12:13 | 34.2 h | [rapport](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/rapport.md) · [digest](../sessions/a1801d4d-74cf-44ec-a409-c240e11ff56c/digest.md) |
| `dac51306-af09-4c7d-8502-d93a26a212f0` | Analyse les deux photos haute | 2026-12-20 15:21 | 0.0 h | [rapport](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/rapport.md) · [digest](../sessions/dac51306-af09-4c7d-8502-d93a26a212f0/digest.md) |
| `dcb05e37-4279-4184-8f2d-008460d9323e` | Regarde l'image /tmp/ppics/top_small.jpg | 2026-12-20 16:37 | 0.0 h | [rapport](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/rapport.md) · [digest](../sessions/dcb05e37-4279-4184-8f2d-008460d9323e/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:10 | `2688a1034` | N1 SEED2 / N2 1 ÉPOQUE / R31 ABLATION 2 GRAINES — N1 20× seed2 14/61 F1 0,5165 (réplication) ; N2 1 époque : large 3,03/3,00 bat la référence 3,17/3,17 à époque égale, réf. 10 époques 2,68 devant → large 16k en cours ; R31 neg seule 8/24, 72/72, 0 code confirmé seed2 ; 1 221 fiches / 1 698 JSON |
| 00:28 | `18baa70d2` | R31 NEG 112 — ablation neg seule à max_octets 112 : critère primaire maintenu 2 graines (8/24, 72/72, 0 code), resumer format 6/6 mais contenu 0/6 → travailler contenu/checkpoints ; 1 222 fiches / 1 699 JSON |
| 00:55 | `a2a9c70d0` | R31 EARLY400 — early stop 400 pas neg seul (112 o, 2 graines) : primaire maintenu 8/24, 72/72, 0 code ; resumer contenu toujours 0/6, pas de gain vs 800 → cible/supervision ; 1 223 fiches / 1 700 JSON |
| 01:18 | `ae7a21365` | N2 LARGE 16K — val 2,8532 / test 2,8355, val appariée 2,98/2,66/2,87 : progrès net vs 8k (3,03/3,00), référence 10 époques 2,6835 devant sur dépôt, large meilleur hors dépôt, porte 2,5 non atteinte ; 1 224 fiches / 1 701 JSON |
| 10:23 | `5aa4a6d0d` | HORS-LIGNE W0–W3 — porte hors-ligne verte sous unshare -rn (réseau externe bloqué, sockets produit interdites, CLI/drave inspect/harnais + Qwen3-0.6B local) ; harnais local 9 outils allowlistés/sandbox/trace SHA + retrouver BM25 + inspecter DRVM ; banc 10 tâches : oracle 10/10, sans-outil 0/10, Qwen3-0.6B 4/10, Qwen3-30B-A3B 9/10 ; 1 226 fiches / 1 703 JSON |
| 10:36 | `1dcc3e3d1` | HORS-LIGNE EMBALLAGE — harnais auto-démarre llama-server local (loopback), démo complète porte+banc+0.6B, manifeste modèles Apache-2.0 avec SHA + vérificateur; tests verts |
| 11:04 | `fd303ff44` | R31 EXTRA DOCS — 57 documents synthétiques neufs hors-ligne (codes/maisons disjoints, val/test intacts) : test 9/24+9/24, contrôles 72/72, 0 code/cible ; resumer contenu 0/6 mais citations 3/5 ; gain modeste, lecture reste le plafond ; 1 227 fiches / 1 704 JSON |
| 11:48 | `50081f096` | N2 LARGE 24K — val 2,7709 / test 2,7541, val appariée 2,90/2,66/2,82 : progrès vs 16k (2,8532/2,8355), référence 10 époques 2,6835/2,7368 proche sur test, large meilleur hors dépôt, porte 2,5 non atteinte (~0,25), test≤val ; 1 228 fiches / 1 705 JSON |
| 12:13 | `ffca8a906` | R31 EXTRA120 — 127 documents synthétiques neufs : seed1 10/24 mais contrôles 71/72 + 1 code émis (échec primaire), seed2 9/24 72/72 0 code ; résultat mitigé, plus de volume ne suffit pas → supervision lecture + refus conditionné ; 1 229 fiches / 1 706 JSON |
| 12:34 | `8cf1411eb` | N1 16K + BANC 12 TÂCHES — N1 20× contrôle 16k : reel 19/61 F1 0,5358, externe 51/500 F1 0,4058, nature 48/300, gabarits 99,0/95,0 % (positif pré-enregistré, 50 % exact loin) ; banc étendu à 12 tâches dont 2 réelles : oracle 12/12, vide 0/12, 0,6B 4/12, 30B 11/12 ; 1 230 fiches / 1 707 JSON |
| 12:39 | `41e82b763` | HORS-LIGNE 30B — Qwen3-30B-A3B vérifié sous unshare -rn : santé 5 s, réponse OK, réseau externe Network is unreachable ; preuve ajoutée porte/notice ; N2 32k lancé |
| 13:00 | `8b60b5000` | HORS-LIGNE BOUT EN BOUT — harnais + Qwen3-0.6B auto-démarré sous unshare -rn : lit note.md, réponse correcte, 2 étapes, trace SHA, réseau externe Network is unreachable ; preuve ajoutée rapports/notice/capacités |
| 13:15 | `e8ecff161` | R31 LR1E-4 — extra57 à lr 1e-4 : 9/24+9/24 (aucun gain), contrôles seed2 dégradés 69/72 + 1 code émis -> négatif, garder lr 5e-5 ; 1 231 fiches / 1 708 JSON |
| 13:58 | `457626500` | N2 LARGE 32K — val 2,7280 / test 2,7150, val appariée 2,86/2,68/2,80 : progrès vs 24k, le test bat la référence 10 époques (2,7368), la val reste au-dessus (2,6835), porte 2,5 manque ~0,22, test≤val ; 1 232 fiches / 1 709 JSON |
| 14:44 | `aa2ca4b19` | N1 16K SEED2 — réplication positive 2 graines : reel 18/61 F1 0,560, externe 53/500 F1 0,417, nature 45/300, gabarits 99,5/96,0 % ; moyenne 16k 2 seeds 18,5/61 F1 0,548 vs 8k 15/61 ; 50 % exact loin (30,3 %) ; 1 233 fiches / 1 710 JSON |
| 14:48 | `915f7a71a` | FIX en-cours — puce Maintenant <= 80 mots (N1 16k répliqué, N2 32k, hors-ligne H, passe des 114 portes) |
| 17:01 | `abafb47f4` | PASSE COMPLÈTE 114 PORTES — 109 vertes, 2 tolérées (indice, melange), 3 transitoires corrigées et rejouées vertes : lecteur (golds 2,6998/sous 2,5/51 pages/type blanc restaurés, N5 déplacé), n3-refus (fixture P0 synthétique réparée, invalide en .invalide), sessions (heartbeat 40e0, a1801d4d en pause) ; porte-hors-ligne verte 3 s |
| 17:07 | `30ff93feb` | HORS-LIGNE BOUT EN BOUT 30B — harnais + Qwen3-30B-A3B auto-démarré sous unshare -rn : lit note.md, réponse correcte en 2 étapes, même trace SHA que 0,6B, réseau externe Network unreachable ; --llama-arg ajouté au harnais |
| 17:11 | `9f3862038` | FIX en-cours — puce Hors-ligne (H) <= 80 mots (bout en bout 0,6B/30B sous unshare) |
| 17:59 | `e32bb824d` | BILAN 8H HORS-LIGNE — porte verte + harnais 9 outils + 30B/0.6B bout en bout sous unshare + banc 12 tâches (30B 11/12) + passe 114 portes 112/2 effectif + natif N1 16k répliqué, N2 32k test > réf10, R31 mitigé ; 1 234 fiches / 1 711 JSON |
| 19:38 | `d6479f535` | P0 EXÉCUTABLE — profil matriciel dense Rust : tenseurs bf.<bloc>.<couche> (f32), CLI --drvm-bloc-executer/--drvm-bloc-rejouer, trace/rejeu DRVF v4 de surface (SHA identique), refus couches internes/profil natif ; A/B réel MLP 224→2304→224 écart max 0,0 vs Python f64, 14,5 ms processus compris ; 181 tests Rust (+5), 18 tests Python P0 (+4) ; 1 235 fiches / 1 712 JSON |
| 21:50 | `a019f8480` | P0 NATIF + PORTE 115 — profil natif événementiel creux (listes des non-nuls) : A/B réel MLP 224→2304→224 écart 0,0, SHA de trace identique au matriciel, rejeu identique ; porte-bloc-fonctionnel.sh verte 4,1 s (P1–P6, 7 tests Rust ciblés, 18 Python P0) ; 1 236 fiches / 1 713 JSON ; 115 portes |
| 22:26 | `e219fed83` | P0 MODÈLE COMPLET — Native::open/Native::ffn intègrent un bloc fonctionnel b0 (FFN dense ffn_up/ffn_down, tenseurs bf.b0.*) ; variante DRVM 51,4 Mo, 256 logits vs référence Python dense écart max 9,5e-6 (bruit f32 de base), écart vs base 3,20 (FFN dense ≠ routé k-WTA), GGUF toujours refusé ; 181 tests Rust, 19 Python P0 ; 1 237 fiches / 1 714 JSON |
| 22:31 | `833ba4652` | R31 SUPERVISION + REFUS CONDITIONNÉ — contenu 2x, refus 2x, pénalité p_code 0,1 : seed1 10/24 72/72 0 code cible (corrige le code hors gist), seed2 8/24 71/72 (typo inconnnu, 0 code), resumer contenu 0/6 → mitigé, pas de gain reproductible ; options r31_sft + 3 tests CPU ; 1 238 fiches / 1 715 JSON |
| 22:55 | `172d7c8e3` | P0 MODÈLE COMPLET — A/B corpus 6 prompts (1 à 31 octets, UTF-8) : écart variante Rust vs Python dense max 1,1444e-5 ≤ bruit f32 de base 1,5259e-5 ; ok true ; 1 238 fiches / 1 715 JSON (inchangé) |
| 23:25 | `6ab6382e3` | N2 LARGE 40K — val 2,7087 / test 2,7068 (vs 32k 2,7280/2,7150) : le test bat la référence 10 époques (2,7368) de 0,0300, la val reste au-dessus (2,6835) de 0,0252, appariée litt 2,8461 (mieux) / wiki 2,695 / mix 2,8083 (légèrement dégradés), porte 2,5 manque ~0,2087, test≤val ; 5 919 s ; 1 239 fiches / 1 716 JSON |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
