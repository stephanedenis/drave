# 2026-12-13

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-13/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**15 commits** · **2 session(s)** · **6 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 2 | [distribue.md](distribue.md) |
| docs | 1 | [docs.md](docs.md) |
| memoire | 2 | [memoire.md](memoire.md) |
| mesures | 8 | [mesures.md](mesures.md) |
| moteur | 1 | [moteur.md](moteur.md) |
| portes | 1 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `7a735ad3-cc0e-41e1-b91f-478c2ac09952` | Ajout carte 2x 40Gbps boucle FPGA | 2026-12-10 12:35 | 77.2 h | [rapport](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/rapport.md) · [digest](../sessions/7a735ad3-cc0e-41e1-b91f-478c2ac09952/digest.md) |
| `c6ec667f-0ebb-46fc-bd50-1cc931237ffc` | Compléter sessions régime de nuit | 2026-12-13 21:40 | 2.3 h | [rapport](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md) · [digest](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:02 | `c17c9bc0a` | A5.4 — N7 est bonde et utilisable en single-ended (refclk de QSFP0) |
| 00:19 | `9a0820f86` | A5.4 — 2 ports : refclk N7 non-HSSI et canaux QSFP0/QSFP1 dans le meme triplet |
| 08:46 | `da7f5254c` | A5.4 — cablage optique corrige : p6p2 recoit maintenant 4 voies sur 4 |
| 09:11 | `07195d543` | A5.4 — inversion des voies : aucun changement ; le driver NIC est propre |
| 09:15 | `569b13986` | A5.4 — le client Avalon-ST du MAC n'est pas connecte (vide de design) |
| 09:32 | `73626718e` | A5.4 — les ports l4_tx/l4_rx du MAC sont exportes (data path du ring) |
| 09:37 | `5be2aeb8d` | A5.4 — roadmap : optique OK, la NIC ne verrouille pas, ring 2 ports impossible |
| 12:00 | `0c1a8cf99` | A5.4 — cablage v2 : 3/4 voies des deux cotes, meme voie 1 eteinte, 2 JTAG debranches |
| 12:07 | `ade63ab6f` | A5.4 — reprogrammation des 2 cartes joignables : 1-3.4 saine, 1-3.1 TX arrete |
| 12:13 | `ffc30b864` | A5.4 — le ring_chan correspond exactement au l4 du MAC (integration directe) |
| 17:42 | `682f02c58` | A5.4 — connecteurs de la carte : J5=JTAG, J3/CN1=USB interne/externe, U75 aiguille |
| 21:44 | `c09aca423` | Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes |
| 21:47 | `7c911fd30` | docs — carte de l'écosystème Panini : source unique, lien depuis AGENTS et le document de confrontation |
| 21:50 | `c5d027384` | état — nuit du 13/12 : Listes close, Mémoire & pont à la passe complète des portes |
| 23:53 | `5c4fe993f` | Sessions — clôture de Mémoire & pont (9a4f27c3) : passe 95/97 (2 rouges tolérées), N5-k + pont FR + sonde 3B closes |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
