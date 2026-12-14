# Session c6ec667f — Compléter sessions régime de nuit

> **Journaux :** [le jour](../../2026-12-13/README.md) · [l'état](../../../docs/pilotage/en-cours.md) · [l'index des sessions](../../README.md#sessions).

| | |
|---|---|
| Identifiant | `c6ec667f-0ebb-46fc-bd50-1cc931237ffc` |
| Dossier | `/home/stephane/Data13TB/stephane/GitHub/Qtrinet` |
| Début | 2026-12-13 21:40 |
| Durée | 17.5 h |
| Tours | 6 |
| Messages | 445 |
| Appels d'outils | 488 |
| Fichiers touchés | 11 |
| Commandes | 382 |
| Sous-agents | 0 |
| Commits | 24 |
| Compactages de contexte | 0 |

## Objectifs déclarés

- **create** — Compléter les sessions compatibles avec le régime de nuit, en local d'abord, jusqu'à 08:00 HNE : (1) clore 1fb7c4cb (Listes) — livrables et portes vérifiés, plan à terminé, état/roadmap/journal, commit ; (2) clore 9a4f27c3 (Mémoire & pont) après la passe complète des portes — mêmes preuves ; (3) ava
… [226 caractères tronqués]
- **complete** — Compléter les sessions compatibles avec le régime de nuit, en local d'abord, jusqu'à 08:00 HNE : (1) clore 1fb7c4cb (Listes) — livrables et portes vérifiés, plan à terminé, état/roadmap/journal, commit ; (2) clore 9a4f27c3 (Mémoire & pont) après la passe complète des portes — mêmes preuves ; (3) ava
… [226 caractères tronqués]

## 1. Ce qui a été demandé

**Tour 1** — complète les sessions compâtible avec le régime de nuit. ne t'arrête pas jusqu'à 8h, travaille localement autant que possible

**Tour 2** — où en est-on?

**Tour 3** — où en est-on?

**Tour 4** — reteste les 4 connexions usb et continue

**Tour 5** — reteste les 4 connexions usb et continue

**Tour 6** — essai encore

## 2. Déroulé, étape par étape

### Tour 1 — complète les sessions compâtible avec le régime de nuit. ne t'arrête pas jusqu'à 8h, travaille localement autant que pos … [5 caractères tronqués]

*388 appels d'outils.* Actions notables :

- bash — Show date, time, and git status
- bash — List root and pilotage directory
- bash — Find docs mentioning night
- bash — List journal sessions and doc sizes
- read
- bash — Grep night mentions in pilotage docs
- bash — Read sessions tool header
- bash — Show session status
- bash — Show recent git history
- bash — Read tariff plan doc
- bash — Read active and paused session plans
- bash — Check night scripts, work dir, GPU status
- bash — Inspect journal and session digest
- bash — Show working tree diff
- … et 268 autres

**Synthèse produite :**

⏵ La quantification Q4_0 : le profil du chrono tient-il à une autre précision ?

### Tour 2 — où en est-on?

### Tour 3 — où en est-on?

*15 appels d'outils.* Actions notables :

- bash — Analyze Q4_0 chrono results
- bash — Add Q4_0 regime to chrono JSON
- bash — Add Q4_0 quantization result to fiche and state
- bash — Trim state to fit word budget
- bash — Commit Q4_0 chrono result
- job_output
- bash — Final checks and night commit count
- get_goal
- bash — Inspect uncommitted placement fiche change
- bash — Read state-line hook rule
- bash — Add non-equivalence clause within state budget
- bash — Commit placement fiche correction
- bash — Final checks and night commit list
- update_goal

**Synthèse produite :**

⏵ Bilan final de la nuit

\## Bilan — nuit du 13 → 14/12

**Les deux sessions compatibles avec le régime de nuit sont closes, et la file locale (A6.2) a été menée à son terme.** Le gros du travail est daté de 21 h 40 à 4 h 46 (passe finale terminée à 4 h 46) ; la mesure Q4_0 lancée à ~4 h 55 a été intégrée à la reprise après votre point à 10 h 30. Tout est committé, l'arbre est propre (hors le sous-module `tools/structures` déjà modifié avant la nuit).

\### 1. Les sessions (la demande)

| session | clôture | preuve |
|---|---|---|
| **Listes** `1fb7c4cb` | 13/12 22 h 10 | Huffman **×2,10**, préfixe **−38/−45 %**, DRVM `liste-h` + décodeur Rust, parité **1,4·10⁻⁴** ; portes `codec-listes` et `drvm-listes` vertes |
| **Mémoire & pont** `9a4f27c3` | 13/12 23 h 56 | **N5-k** (0,891 → 0,593 → 0,125), **pont FR** (0,4671 contre 0,1557, p 0,0012), **sonde 3B** (R² +0,239, p 0,001) — trois fiches, trois JSON ; rapport de clôture écrit et R2.1 corrigé (il **a** été mesuré le 04/12) |
| **Coût & agent local** `a9775987` | en pause, déclarée dans l'état | 1 005×, 149,03 $ DSH contre 0,148 $ professeur ; prochaine : Windows |

\### 2. A6.2 — six résultats mesurés (tous locaux, aucun batch API)

1. **Chronomètre par couche** (`--chrono-couches`) : dense **plat et reproductible** — 0,5B : r 0,97, 23/24 à ±2 % de **1,096 ms/jeton**, L0 +15,5 %, **MLP 84,6 %** ; Qwen3-0.6B : 27/28, MLP **61,4 %** (la FFN décide : 5,4× vs 3×hidden) ; Q4_0 : 23/24, MLP 85,1 %, mais **20 % plus lent que Q8_0**. 30B MoE : le **cache d'abord** (1 117 ms/jeton à froid contre 232 à chaud) ; à **32 jetons** le profil devient reproductible (r 0,84) et le MLP le porte (r 0,96). → `reports/rapport-chrono-couches.md`, `chrono-couches.json`, **porte `porte-chrono-couches`**.
2. **Compteur d'octets des experts** (`--compte-experts`) : **1,097 Go/jeton mesuré** (1 536 lectures × 2,857 Mo) — le dérivé était exact ; 0,895 au lot 2, **0,773 au lot 4** (−29,5 %) ; **indépendant du cache** (4,388 Go à froid comme à chaud, 4,5 s contre 1,0 s). → `rapport-compteur-experts.md`.
3. **La frontière** : 12+12 = 24 à **+0,36 %**, moitiés à 2,4 %, frontière **3 584 o/jeton** (mesurée), 6,75·10⁻⁶ du flux de poids ; Qwen3-0.6B : 14+14 = 28 à **+2,45 %**, frontière **4 096 o**. → `rapport-frontiere-coupe.md`.
4. **Trace v3** : **2,12 %** du fichier au lieu de **3,12 %** (**−32,0 %**), pour **+0,12 %** de PPL au rejeu (22,7586 contre 22,7321 ; v2 rejoue au chiffre près). → `rapport-trace-v3.md`.
5. **Lot 32 sur le 30B** : 
… [1404 caractères tronqués]

### Tour 4 — reteste les 4 connexions usb et continue

*50 appels d'outils.* Actions notables :

- bash — List FT232H USB devices on the rig
- bash — Check FPGA work dir and current A5.4 state
- bash — Check rig read config, NIC carrier, local SVF
- bash — Check local NIC carrier and optics
- bash — Read status of the 3 reachable cards
- bash — Find previous programming command for the cards
- bash — Read reprogramming report and JSON for commands
- bash — Locate programming command in digest
- bash — Extract full programming command from digest
- bash — Find programming config on the rig
- bash — List rig config files and l4 SVF
- bash — Compare local and rig SVF hashes
- bash — Program the 3 reachable FPGA cards
- bash — Find OMA measurement command in digest
- … et 35 autres

**Synthèse produite :**

⏵ Retest USB fait et consigné ; le lien reste bloqué par le matériel

\## Retest des 4 USB et suite A5.4

**Résultat du retest — 3 liaisons sur 4 :**

| carte | état | preuve |
|---|---|---|
| **1-3.1** | ✅ présente | FT232H, lu et reprogrammé |
| **1-3.2** | ❌ **absente** | le port 2 du hub échoue : `usb 1-3-port2: Cannot enable. Maybe the USB cable is bad?` (×4) → `attempt power cycle` → `unable to enumerate USB device` |
| **1-3.3** | ✅ présente | FT232H, lu et reprogrammé |
| **1-3.4** | ✅ présente | FT232H, lu et reprogrammé |

J'ai aussi fait un **cycle `authorized 0 → 1` du hub** pour réessayer : les 3 cartes présentes ré-énumèrent bien (`1-3.1`, `1-3.3`, `1-3.4`), et **1-3.2 échoue au même port**. Le noyau désigne le **câble** (ou le port du hub) : c'est à échanger physiquement — côté carte, rappel de la dernière session : `J3`/`CN1` et l'aiguillage `U75` (et `JP1`).

**Reprogrammation des 3 cartes joignables** (`ring_top.svf`, md5 `3912e270…`, 20 commandes, 0 erreur, ~43 s chacune) :

| carte | avant | après | `tx_stable` |
|---|---|---|---|
| 1-3.1 | `0xA5A501E0` | **`0xA5A501E4`** | **0** (TX arrêté) |
| 1-3.3 | `0xA5A501E0` | **`0xA5A501E6`** | **1** |
| 1-3.4 | `0xA5A501E0` | **`0xA5A501E6`** | **1** |

**Optique et lien — un fait nouveau :**
- **Avant** reprogrammation (cartes sur l'ancien design `0xA5A501E0`) : le NIC voyait **4/4 voies sur les deux ports** (`p6p1` : −24,2/−24,7/−22,3/−16,5 dBm ; `p6p2` : −23,7/−22,8/−22,3/−17,0).
- **Après** (design courant) : **2/4** sur `p6p1` (voies 1 et 2 à −40) et **3/4** sur `p6p2` (voie 1 à −40) — le motif déjà connu du design courant.
- **Le lien reste down** : `carrier 0`, `Link detected: no`, `phys_state: 3 Disabled` sur les deux ports ; le biais laser du NIC est normal (6,4–7,6 mA).

Donc le trajet **FPGA → NIC peut porter 4/4** (mesuré sur l'ancien design) : la voie 1 perdue n'est pas un état fixe de la fibre, elle dépend du **TX du design courant** (ou de la table de voies) ; et le sens **NIC → FPGA** n'a pas été re-mesuré depuis (il lisait 0/4 en I2C).

**Consigné et committé** : `reports/rapport-usb-4-liens.md`, `reports/usb-4-liens.json`, `docs/pilotage/en-cours.md` — commit `f69481f31`. Revue de documentation et état **verts** ; l'arbre est propre (hors le sous-module `tools/structures`).

**Ce qu'il me faut de toi pour débloquer le lien :**
1. **Échanger le câble USB (ou le port) de la carte 1-3.2** — je relance le test des 4 immédiatement après.
2. Pour le lien : le **DAC 40G passif** (ou 
… [409 caractères tronqués]

### Tour 5 — reteste les 4 connexions usb et continue

*13 appels d'outils.* Actions notables :

- bash — Retest the four USB links on the rig
- bash — Check NIC carrier and optical power now
- bash — Read current card statuses before reprogramming
- bash — Reprogram the 3 cards with current design
- job_output
- bash — Recheck USB devices after 1-3.3 dropped
- bash — Reprogram 1-3.3 and read all statuses
- bash — Wait, recheck USB and optical state
- bash — Record second USB retest in report and JSON
- bash — Update A5.4 state with second retest
- bash — Commit second USB retest

**Synthèse produite :**

⏵ Deuxième retest fait et consigné : 3/4 USB, 1-3.3 devenue oscillante, optique mouvante

\## Retest des 4 USB (14 h 44 → 14 h 50) — toujours 3/4, et **1-3.3 est devenue instable**

| carte | état au retest | preuve |
|---|---|---|
| **1-3.1** | ✅ stable, **programmée** | `0xA5A501E4` (TX arrêté) |
| **1-3.2** | ❌ **absente** | port 2 du hub : `Cannot enable. Maybe the USB cable is bad?` → `unable to enumerate USB device` (inchangé) |
| **1-3.3** | ⚠️ **oscillante** | déconnectée/ré-énumérée **2 fois en 10 min** (Device 087 → 092) ; la programmation a échoué sur `LIBUSB_ERROR_NO_DEVICE` → **FPGA non configuré (`0xFFFFFFFF`)** |
| **1-3.4** | ✅ stable, **programmée** | `0xA5A501E6` (TX stable) |

À noter : les cartes étaient **retombées sur l'ancien design** (`0xA5A501E0`) entre mes deux passages — signe qu'elles ont été réalimentées/débranchées (l'image de flash se recharge au power-on). J'ai reprogrammé `1-3.1` et `1-3.4` ; `1-3.3` a lâché pendant sa programmation, son FPGA est resté non configuré.

**L'optique bouge pendant les manipulations** :
- 14 h 44 : `p6p1` 3/4 (voie 2 éteinte), `p6p2` 3/4 (voie 2 éteinte, voie 1 à **−5,12 dBm**) ;
- 14 h 50 : `p6p1` 2/4 (voies 1 et 2 éteintes), `p6p2` **4/4** ;
- **la voie éteinte suit le câblage** (`ch1` puis `ch2`) : c'est le **brin/connecteur**, pas une voie fixe du design ;
- `carrier 0` sur les deux ports NIC.

**Consigné et committé** : `reports/rapport-usb-4-liens.md` (§ 6), `reports/usb-4-liens.json`, `docs/pilotage/en-cours.md` — commit `2e36b2469` ; revue de documentation et état verts (1 987 mots).

**Ce qu'il me faut pour continuer :**
1. **Refixer/échanger le câble de `1-3.2`** (port 2 du hub — toujours le même message noyau) et **celui de `1-3.3`** (il se déconnecte tout seul, c'est pour ça que sa programmation échoue).
2. Une fois les 4 USB stables : je reprogramme `1-3.3` et je relance le test de lien ; le **DAC 40G / module avec CDR** reste ce qui tranche pour le verrouillage, et la voie optique éteinte est à présent sur la voie 2 du câblage.

Là, je ne peux pas programmer `1-3.3` de façon fiable tant que sa liaison USB tombe ; dis-moi quand les câbles sont fixés et je relance immédiatement le test des 4 + reprogrammation + mesure du lien.

### Tour 6 — essai encore

*22 appels d'outils.* Actions notables :

- bash — Retest the four USB links on the rig
- bash — Check NIC link and optics
- bash — Read statuses of the 3 reachable cards
- bash — Reprogram the 3 cards with current design
- job_output
- bash — Read statuses, carrier and optics after programming
- bash — Retrain NIC ports with all cards TX stable
- bash — Record third retest in report, JSON and state
- bash — Commit third USB retest and 1-3.1 fix
- bash — Inspect i2cq project and i2c source
- bash — Compare I2C RX source versions
- bash — Inspect e40 top wrapper for I2C design
- bash — Inspect l4 top VJTAG layout
- bash — Force 40G on NIC ports and check link
- … et 5 autres

**Synthèse produite :**

⏵ Essai refait : les 3 cartes joignables sont saines, 1-3.2 toujours absente, lien down

\## Essai refait (14 h 59 → 15 h 05)

**USB — toujours 3/4 :**
- **1-3.1** ✅ (ré-énumérée, stable) — **débloquée** : elle lit maintenant **`0xA5A501E6`** (`tx_stable = 1`) au lieu de `0xA5A501E4`.
- **1-3.2** ❌ **toujours absente** : le port 2 du hub échoue (`Cannot enable. Maybe the USB cable is bad?` → `unable to enumerate USB device`).
- **1-3.3** ✅ **stable** cette fois (reprogrammée sans coupure).
- **1-3.4** ✅ stable.

**Les 3 cartes joignables sont reprogrammées avec succès** (20 commandes, 0 erreur) et sont **toutes saines** :

| carte | statut |
|---|---|
| 1-3.1 | **`0xA5A501E6`** (TX stable) |
| 1-3.3 | **`0xA5A501E6`** (TX stable) |
| 1-3.4 | **`0xA5A501E6`** (TX stable) |

**Optique et lien :**
- `p6p1` : **2/4** (voies 1 et 2 à −40 dBm ; voies 3 et 4 à −22,6 / −17,0) ;
- `p6p2` : **3/4** (voie 1 à −40 ; voies 2–4 à −22,8 / −22,6 / −18,2) ;
- `carrier 0` sur les deux ports ; `down`/`up` puis **forçage 40G** (`ethtool -s speed 40000 autoneg off`) : aucun changement ; `dmesg` mlx4 propre.
- Un 40GBASE-R a besoin des **4 voies** : avec 2/4 et 3/4, le verrouillage est impossible. À noter : à 14 h 50, `p6p2` avait vu **4/4** (cartes encore sur l'ancien design `0xA5A501E0`) — le câblage peut donc porter 4 voies ; c'est la **voie 1** qui manque avec le design courant (et la voie 2 de `p6p1`).

**Consigné et committé** : `reports/rapport-usb-4-liens.md` (§ 7), `reports/usb-4-liens.json`, `docs/pilotage/en-cours.md` — commits `b44dce54e` et `14749a2a4`. Revue de documentation et état **verts** (1 986 mots).

**Ce qu'il reste à faire côté matériel :**
1. **Le câble/port de `1-3.2`** (port 2 du hub) — seul JTAG encore manquant.
2. **Les voies optiques manquantes** : voie 1 (les deux ports) et voie 2 de `p6p1` — nettoyer/réchanger le MPO ou vérifier le brin ; le **DAC 40G passif** ou un **module SR4 avec CDR** reste le test qui tranche pour le verrouillage.
3. Le sens **NIC → FPGA** (dernier I2C : 0/4) n'a pas été re-mesuré depuis tes changements.

Je peux enchaîner sur le **re-mesure du sens NIC → FPGA** (il faut recompiler le design I2C avec l'offset 0x2A) ou attendre que tu aies stabilisé les câbles — dis-moi.

## 3. Travail accompli

### Fichiers créés ou modifiés

| Fichier | Écritures | Éditions |
|---|---|---|
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/nuit-1213-plan.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/journal/sessions/9a4f27c3-962c-4b60-9791-7e76d8074ba6/rapport.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/drave-core/src/model.rs` | 0 | 1 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/tools/porte-chrono-couches.sh` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-chrono-couches.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-compteur-experts.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-frontiere-coupe.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/work/bilan-nuit-1213.md` | 2 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-trace-v3.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-placement-lot.md` | 1 | 0 |
| `/home/stephane/Data13TB/stephane/GitHub/Qtrinet/reports/rapport-usb-4-liens.md` | 1 | 0 |

### Commandes exécutées (échantillon)

- **T1** Show date, time, and git status
- **T1** List root and pilotage directory
- **T1** Find docs mentioning night
- **T1** List journal sessions and doc sizes
- **T1** Grep night mentions in pilotage docs
- **T1** Read sessions tool header
- **T1** Show session status
- **T1** Show recent git history
- **T1** Read tariff plan doc
- **T1** Read active and paused session plans
- **T1** Check night scripts, work dir, GPU status
- **T1** Inspect journal and session digest
- **T1** Show working tree diff
- **T1** Inspect last session folder and manifest
- **T1** Grep regime mentions
- **T1** Read last session digest
- **T1** Read night list campaign script
- **T1** Search liste-h implementation
- **T1** Check sprints, today's journal, newest reports
- **T1** Audit sessions
- **T1** Check list campaign outputs
- **T1** Inspect memoire session folder
- **T1** Check running processes and resource claims
- **T1** Find roadmap lines for local tasks
- **T1** Read night roster and sessions doctrine
- **T1** Read continuity doctrine
- **T1** Locate porte propre tooling
- **T1** Check last full gate run
- **T1** Show remaining working tree diffs
- **T1** Check reprise notes
- **T1** Inspect Listes reports and gates
- **T1** Inspect list campaign JSON
- **T1** Read full gates script header
- **T1** Check LoRA layer experiment traces and fiches
- **T1** Inspect memory tools for layer experiment
- **T1** Show memory tool options
- **T1** Read memory tool docstring and args
- **T1** Find previous experiment commands in reports
- **T1** Read A6.2 flow report
- **T1** Find A6.2 instrumentation tools
- … et 342 autres

## 4. Mesures et résultats marquants

- **T1** `| **remisée** | **11:30 → 19:30** | 00:30 → 08:30 | **−50 %** (chat) / **−75 %** (raisonneur) | **tout le travail API** : l'agent DSH, le tagger, la distillation, les sorties |`
- **T1** `- **Fait** : Huffman d'adresses **×2,10** le code d'ensemble (invariant par permutation) ;`
- **T1** `**préfixe partagé imposé** **−38 %** (`hubs`) à **−45 %** (`hubs_zipf`), pour`
- **T1** `0, Quadro RTX 5000, 1594 MiB, 16384 MiB, 8 %`
- **T1** `1, Quadro RTX 5000, 2 MiB, 16384 MiB, 0 %`
- **T1** `| `00221850` | 2026-10-27 11:34 | 2.6 Mo | 558 Ko | 6 | 469 | 529 | 7 | 0 |`
- **T1** `| `0057eac2` | 2026-12-01 15:03 | 0.8 Mo | 100 Ko | 1 | 71 | 73 | 0 | 0 |`
- **T1** `| `04ed1834` | 2026-10-08 09:18 | 0.3 Mo | 67 Ko | 1 | 27 | 42 | 0 | 0 |`
- **T1** `| `0733c5bb` | 2026-11-02 16:14 | 3.2 Mo | 567 Ko | 10 | 861 | 794 | 2 | 0 |`
- **T1** `| `082fe8ca` | 2026-11-06 11:17 | 1.0 Mo | 154 Ko | 1 | 118 | 144 | 1 | 0 |`
- **T1** `| `0b0a6a0d` | 2026-10-31 17:17 | 6.4 Mo | 1148 Ko | 20 | 1709 | 1565 | 5 | 4 |`
- **T1** `| `0b2c86eb` | 2026-10-27 10:29 | 0.9 Mo | 148 Ko | 1 | 123 | 128 | 0 | 0 |`
- **T1** `| `0b69f616` | 2026-10-30 21:46 | 0.8 Mo | 197 Ko | 1 | 180 | 200 | 0 | 0 |`
- **T1** `| `0c631fa9` | 2026-10-27 14:55 | 0.2 Mo | 33 Ko | 1 | 16 | 15 | 0 | 0 |`
- **T1** `| `0f3b6070` | 2026-10-31 18:02 | 0.0 Mo | 12 Ko | 1 | 4 | 0 | 0 | 0 |`
- **T1** `| `11b2d312` | 2026-10-01 02:50 | 0.5 Mo | 82 Ko | 1 | 42 | 60 | 0 | 0 |`
- **T1** `| `12a9cd5a` | 2026-11-23 11:35 | 0.0 Mo | 12 Ko | 1 | 5 | 0 | 0 | 0 |`
- **T1** `| `13446299` | 2026-10-01 00:54 | 0.5 Mo | 84 Ko | 1 | 50 | 68 | 0 | 0 |`
- **T1** `| `14114f3d` | 2026-11-06 09:31 | 1.2 Mo | 168 Ko | 1 | 124 | 140 | 0 | 0 |`
- **T1** `| `1555bdd3` | 2026-11-06 09:31 | 1.1 Mo | 197 Ko | 1 | 139 | 164 | 4 | 0 |`
- **T1** `| `15d4e6f4` | 2026-10-22 08:28 | 0.1 Mo | 28 Ko | 1 | 23 | 18 | 0 | 0 |`
- **T1** `| `15fd322f` | 2026-09-30 11:47 | 0.6 Mo | 66 Ko | 1 | 57 | 67 | 0 | 0 |`
- **T1** `| `163d631a` | 2026-10-31 17:39 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `174fd5ef` | 2026-11-18 09:15 | 0.7 Mo | 108 Ko | 1 | 68 | 84 | 0 | 0 |`
- **T1** `| `17ad3e92` | 2026-12-01 15:49 | 0.5 Mo | 106 Ko | 1 | 57 | 90 | 0 | 0 |`
- **T1** `| `1820cf6b` | 2026-10-02 19:29 | 0.3 Mo | 30 Ko | 1 | 23 | 21 | 0 | 0 |`
- **T1** `| `18b8879c` | 2026-10-02 15:03 | 0.4 Mo | 78 Ko | 1 | 33 | 55 | 3 | 0 |`
- **T1** `| `18c3f6d0` | 2026-10-01 05:20 | 0.3 Mo | 51 Ko | 1 | 26 | 38 | 0 | 0 |`
- **T1** `| `18df3d65` | 2026-11-25 15:57 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `1966e052` | 2026-10-08 09:18 | 0.3 Mo | 57 Ko | 1 | 22 | 33 | 0 | 0 |`
- **T1** `| `1b0cf09a` | 2026-11-05 14:22 | 0.8 Mo | 102 Ko | 1 | 99 | 100 | 1 | 0 |`
- **T1** `| `1e7ef596` | 2026-11-04 07:25 | 9.6 Mo | 2304 Ko | 276 | 1525 | 1512 | 12 | 6 |`
- **T1** `| `1f9394fb` | 2026-10-29 14:10 | 0.0 Mo | 0 Ko | 0 | 0 | 0 | 0 | 0 |`
- **T1** `| `1fb7c4cb` | 2026-11-23 13:17 | 2.6 Mo | 418 Ko | 5 | 474 | 483 | 1 | 0 |`
- **T1** `| `206a4022` | 2026-11-04 15:56 | 0.4 Mo | 73 Ko | 1 | 38 | 46 | 0 | 0 |`
- **T1** `| `21961e36` | 2026-11-25 21:43 | 0.3 Mo | 85 Ko | 1 | 33 | 45 | 0 | 0 |`
- **T1** `| `22bcae27` | 2026-09-25 11:56 | 14.8 Mo | 1398 Ko | 54 | 1250 | 1227 | 19 | 4 |`
- **T1** `| `22e518ee` | 2026-10-31 11:13 | 0.6 Mo | 175 Ko | 1 | 129 | 171 | 5 | 0 |`
- **T1** `| `235066f5` | 2026-10-27 11:38 | 0.3 Mo | 60 Ko | 1 | 31 | 39 | 0 | 0 |`
- **T1** `| `24001907` | 2026-11-05 19:25 | 0.9 Mo | 163 Ko | 1 | 106 | 141 | 0 | 0 |`
- **T1** `| `24529ced` | 2026-11-05 19:25 | 1.0 Mo | 131 Ko | 1 | 99 | 97 | 0 | 0 |`
- **T1** `| `24e34ad3` | 2026-11-14 09:53 | 0.9 Mo | 170 Ko | 1 | 142 | 165 | 1 | 0 |`
- **T1** `| `27b4637b` | 2026-12-04 12:36 | 1.7 Mo | 475 Ko | 3 | 637 | 623 | 4 | 0 |`
- **T1** `| `27c99b10` | 2026-09-25 19:40 | 1.0 Mo | 61 Ko | 1 | 57 | 54 | 1 | 0 |`
- **T1** `| `29ad180d` | 2026-11-02 16:14 | 4.0 Mo | 540 Ko | 18 | 449 | 430 | 4 | 2 |`
- **T1** `| `2abacbb9` | 2026-11-24 07:38 | 1.7 Mo | 428 Ko | 6 | 475 | 483 | 1 | 1 |`
- **T1** `| `2c2a6595` | 2026-10-02 15:03 | 0.4 Mo | 66 Ko | 1 | 29 | 44 | 0 | 0 |`
- **T1** `| `2cc1ad4a` | 2026-11-05 19:25 | 0.7 Mo | 135 Ko | 1 | 79 | 96 | 2 | 0 |`
- **T1** `| `2f51f17f` | 2026-10-22 08:14 | 0.1 Mo | 26 Ko | 1 | 18 | 17 | 0 | 0 |`
- **T1** `| `2fd56aa5` | 2026-10-27 18:48 | 0.3 Mo | 57 Ko | 1 | 30 | 37 | 0 | 0 |`
- **T1** `| `3133b0ff` | 2026-11-25 13:01 | 2.3 Mo | 520 Ko | 5 | 390 | 414 | 0 | 0 |`
- **T1** `| `3144cf23` | 2026-11-05 14:47 | 0.9 Mo | 111 Ko | 1 | 82 | 83 | 0 | 0 |`
- **T1** `| `31f26a6e` | 2026-10-02 19:26 | 0.9 Mo | 171 Ko | 1 | 85 | 111 | 0 | 0 |`
- **T1** `| `33313e24` | 2026-12-03 22:33 | 2.6 Mo | 212 Ko | 7 | 151 | 159 | 4 | 2 |`
- **T1** `| `338f8b55` | 2026-11-06 18:33 | 1.0 Mo | 136 Ko | 1 | 98 | 101 | 0 | 0 |`
- **T1** `| `34e1d4be` | 2026-10-02 09:52 | 0.6 Mo | 105 Ko | 1 | 38 | 53 | 0 | 0 |`
- **T1** `| `36134aff` | 2026-12-05 15:07 | 0.4 Mo | 96 Ko | 1 | 46 | 58 | 0 | 0 |`
- **T1** `| `36f6c4ab` | 2026-11-29 09:15 | 0.1 Mo | 38 Ko | 1 | 48 | 43 | 0 | 0 |`
- **T1** `docs/archive/biologie-pour-drave.md:120:| taux de décharge **0,1-1 Hz**, ~1 % actif | densité mesurée **71 %** sur un modèle dense — et le croisement listes/dense est à **22-25 %** | un modèle dense o`
- **T1** `docs/archive/etat-cerveau.md:43:| **C2 (cycle 2 régions)** | la validation du plan | ✅ **FAIT le 14/10 — et le cycle non entraîné DIVERGE** | le validateur accepte un cycle **si et seulement si** un d`
- **T1** `docs/archive/etat-cerveau.md:384:régime sûr, et il est robuste.** À N = 2 048, garder **la moitié** des clés coûte **+0,5 % à`
- **T1** `docs/archive/modele-pour-drave.md:107:> vitesse ne suit qu'à **~10 % de poids gardés** — un régime où un modèle élagué est déjà détruit`
- **T1** `docs/archive/plan-mode4-lot-listes.md:33:| quel encodage dans le lot ? | **listes à échelle par bloc de 32, valeurs i8 — le mode 2, tel quel** | c'est le mode qui gagne en régime creux (mesuré : ÷2,3 `
- **T1** `docs/pilotage/manques.md:33:| **M9** | ~~aucun instrument ne mesure le coût de la SPARSITÉ DES POIDS~~ **LIVRÉ le 11/10, les deux moitiés** | (1) `tools/occupation_poids.py` lit l'occupation d'un GGUF`
- **T1** `docs/pilotage/backlog/A8.0-portes-ppl.md:50:**A8.3a** — épingler le **régime 1 %** (les mêmes portes, budget en vigueur), puis **A8.3b**`
- **T1** `docs/pilotage/backlog/A8.3-defaut.md:19:régimes sont reproductibles (f32, mélange tardif 1 %, int8 partout), et le **mélange** est un`
- **T1** `47:| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-`
- **T1** `| DDR3 | **4 Go**, DIMM 240 broches, **72 bits avec ECC**, 1600 MT/s | **9 662 Mo/s lecture / 7 816 Mo/s écriture** (mesuré, [blog part 6](https://j-marjanovic.io/stratix-v-accelerator-card-from-ebay-`
- **T1** `| PCIe | Connecteur x16, **2 Hard IP PCIe Gen3 x8 distincts** (pièce custom) | **6,5 Go/s par interface**, **11–12 Go/s** avec les deux ([blog part 8](https://j-marjanovic.io/stratix-v-accelerator-car`
- **T1** `| Réseau | **2 × QSFP+ 40GbE** (SFF-8436) | 40GBASE-CR4/SR4 = **4 voies × 10,3125 Gbps** par port, ≈ 5 Go/s brut, ≈ 4,8 Go/s utiles |`
- **T1** `| `CLK_125M` | `PIN_M23` | 125 MHz | horloge générale |`
- **T1** `./reports/rapport-drvm-listes.md:24:| `encoder_matrice` / `decoder_matrice` ([`codec_listes.py`](../tools/codec_listes.py)) | le tenseur `liste-h` v1 : magie, **version**, axe, mode de valeurs ; hubs `
- **T1** `./reports/rapport-drvm-listes.md:41:| **entraîné 10 % (`hubs`) + `liste-h` int8** | **3,62369** | **+0,0054** | **0,618 Mo** |`
- **T1** `./reports/rapport-drvm-listes.md:42:| entraîné 10 % + `liste-h` ternaire | 3,71614 | +0,0978 | 0,580 Mo |`
- **T1** `./reports/rapport-drvm-listes.md:43:| dense int8 (`liste-h` à densité 1) | 3,61830 | +0,0000 | 1,027 Mo |`
- **T1** `./reports/rapport-drvm-listes.md:47:| **après coup 10 % (`libre` élagué) + `liste-h` int8** | **4,29187** | **+0,6735** | 0,627 Mo |`
- **T1** `./reports/rapport-drvm-listes.md:48:| après coup 10 % + `liste-h` ternaire | 4,29085 | +0,6725 | 0,589 Mo |`
- **T1** `./reports/rapport-drvm-listes.md:73:Premier jet : le DRVM `liste-h` du 11,8 M se chargeait en **1 287 ms** contre **147 ms** en f32`
- **T1** `./reports/rapport-drvm-listes.md:79:| 11,8 M `liste-h` 10 % | 1 287 ms | **679 ms** | 11,68 Mo |`
- **T1** `./reports/rapport-natif-listes-12m.md:57:| **`hubs` 10 % + `liste-h` int8** | **2,3186** | **+0,2280** | **9,40 Mo** |`
- **T1** `./reports/rapport-natif-listes-12m.md:58:| `hubs` 10 % + `liste-h` int4 | 2,3421 | +0,2515 | 8,93 Mo |`
- **T1** `./reports/rapport-natif-listes-12m.md:59:| `hubs` 10 % + `liste-h` ternaire | 2,5246 | +0,4341 | 8,58 Mo |`
- **T1** `./reports/rapport-natif-listes-12m.md:132:| `liste-h` (FFN sparse, reste f32) | 2,1304 | 9,40 Mo |`
- **T1** `./reports/rapport-natif-listes-12m.md:133:| **`liste-h` + dense non-FFN 8 bits** | **2,1304** | **3,61 Mo (×12,51)** |`
- **T1** `./reports/rapport-natif-listes-12m.md:143:| **`hubs` 10 % + `liste-h` + non-FFN int8** | **2,1304** | **3,61 Mo** |`
- **T1** `50:| **A — le moteur** | formats, placement, transport, rejeu, matériels | ✅ A1–A8 ; **A3.4 bloqué** (Colab) ; **A5.4** : **ring 5 nœuds 7/7 en simulation** (forwarding, découverte `[1,2,3,4,5]`, TTL,`
- **T1** `53:| **R — le lecteur** | document, politique de [lecture](../theorie/glossaire/entrees/lecture.md), fenêtre, mémoire, restitution | ✅ R0.1–R0.3 mesurés ; **R0.4/R0.5 closes (négatifs)** ; **R1.2-1024`
- **T1** `96:[A8.3b/c] lasts 1 day and is 100% complete and is colored in #2e7d32`
- **T1** `99:[A6.2] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `112:[N4] lasts 2 days and is 50% complete and is colored in #b26a00`
- **T1** `encore** (`kd2-mix512-30k`, les deux GPU à 100 %, fin vers 22 h 40). **S** a repris à 13 h 55 sur`
- **T1** `6. **Les limites nommées de R4.4.** Fax 1 bit (56,7 % de parité), exposant fusionné, tableaux photo`
- **T1** `16 Go** (libres), **2,0 To libres** sur `Data13TB`, **34 Go libres** sur `IA` (97 % plein), et`
- **T1** `| 2 × 16 Go GPU | **1 à 2 chantiers GPU** (un entraînement par GPU ; le modèle 32 B et le professeur ne tiennent pas en 16 Go) | la VRAM, pas les cœurs |`
- **T1** `| `778e50a5` | 2026-12-01 14:50 | 0.5 Mo | 112 Ko | 1 | 69 | 86 | 0 | 0 |`
- **T1** `| `77d26bc7` | 2026-11-07 00:49 | 0.6 Mo | 120 Ko | 1 | 66 | 94 | 0 | 0 |`
- **T1** `| `7a63b441` | 2026-10-27 12:03 | 0.6 Mo | 106 Ko | 1 | 71 | 81 | 0 | 0 |`
- **T1** `-| `7a735ad3` | 2026-12-10 12:35 | 10.9 Mo | 1870 Ko | 212 | 1748 | 1349 | 6 | 8 |`
- **T1** `+| `7a735ad3` | 2026-12-10 12:35 | 10.9 Mo | 1873 Ko | 212 | 1749 | 1349 | 6 | 8 |`
- **T1** `| `7b1200d5` | 2026-11-26 18:13 | 0.4 Mo | 90 Ko | 1 | 50 | 63 | 0 | 0 |`
- **T1** `| `7c876089` | 2026-09-30 13:10 | 0.6 Mo | 93 Ko | 1 | 45 | 62 | 0 | 0 |`
- **T1** `| `7d0c7158` | 2026-11-26 17:47 | 0.3 Mo | 92 Ko | 2 | 43 | 48 | 0 | 0 |`
- **T1** `# Listes — l'adressage Huffman est dominé (×2,10) ; le gain est le préfixe partagé, et il faut l'imposer (−38 %, qualité au moins égale)`
- **T1** `> 1 024 adresses à 10 % de densité), le support coûte **480 bits/liste** au code d'ensemble`
- **T1** `> (1,2 % au-dessus du plancher de 474), **1 008 bits** à un Huffman sur les adresses absolues`
- **T1** `> (**×2,10** : il est aveugle à la structure), et **294 bits** — **−38,4 %** — à un code à deux`
- **T1** `> queue tombe à **250 bits (−45,5 %)**. Le coût qualité de cette structure est **nul** :`
- **T1** `le codage par écarts est au plancher d'entropie à 0,3 % près, et **l'ordre des adresses ne`
- **T1** `gagne que 0 à 2,5 %** ([fiche](rapport-indices-semantiques-27b.md) § 2.8). L'idée qui restait`
- **T1** `* **référence haute** : le **tampon** (`--entree-memoire`, canaux suivants) donne R² 1,000 pour`
- **T1** `"`--entree-memoire`) — la référence haute, R² 1,000 pour 0 paire")`
- **T1** `reports/rapport-memoire-horizon.md:103:Le tampon lit k=8 à **R² +0,841 ± 0,046** et **r +0,945 ± 0,023** (3 graines) : quand le passé est`
- **T1** `# A6.2 — le flux : 16,6 Mo d'activations par passe de 128 jetons, 527 Mo de chargement — et le joint experts, 210 Go par passe, que `/proc/self/io` ne voit pas`
- **T1** `> **écrit 16 592 092 o d'activations** (3,12 % du fichier) pendant qu'elle **lit 502,7 Mio**`
- **T1** `97:| **flux d'activations** | 16,59 Mo / 128 jetons ; 691 337 o par couche ; 99,95 % dense | `TraceFlux::nouveau` `model.rs:2542`, `ecrire` `:2584`, compteur `:2664`, résumé `main.rs:8756` ; deux join`
- **T1** `149:1. **Un chronomètre par couche** dans `forward` (4 postes × 48 couches) : le seul moyen de`
- **T1** `0ea516c VEILLE DES DIAGRAMMES — DÉCOUVERTE TOUTES LES 60 S, SOURCES SUIVIES PAR STAT ; CPU 1,2 % → 0,12 %`
- **T1** `[still running after 60000ms; moved to background job bash-54]`
- **T1** `c09aca423 Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes`
- **T1** `- **Fait** : le **pont FR** (0,4671 contre 0,1557, p 0,0012 ; 319 observables) et la **sonde 3B** (7 dhātu R² +0,239, p 0,001 ; la table bat les regroupements au hasard dès L12) — fiches en cours.`
- … (tronqué)

## 5. Erreurs rencontrées

8 sorties en erreur ou divergentes. Les premières :

- **T1** : `p6p2` reçoit **4 voies sur 4** (ch1 à **−4,7 dBm**), `p6p1` 3/4 (voie 2 éteinte). Côté FPGA (1-3.3) : `tx_stable = 1`, `local_fault = 1`, `deskewed = 0`. Côté NIC : `carrier 0`, `Link detected: no`. 
- **T1** : #!/bin/bash # toutes-les-portes.sh — LA PASSE COMPLÈTE, et l'instrument qui manquait. # # POURQUOI CETTE PORTE EXISTE. Le 12 octobre, `tools/porte-gain.sh` §9 exigeait un REFUS # (`--attn-window` en r
- **T1** : memoire n3-pont pont --- == memoire coûter une seule paire, et elle refuse ce qu'elle ne peut pas faire. C'est la structure dont la mesure de C8 avait montré l'absence (l'état : R² −0,68 ; un tampon :
- **T1** : #!/bin/bash # porte-audit-drapeaux.sh — chaque drapeau du harnais laisse-t-il dans le FICHIER sa trace ? # # POURQUOI CETTE PORTE. Le dépôt a un audit des drapeaux du MOTEUR (« huit drapeaux analysés 
- **T1** : 32:IDS=${IDS:-/tmp/campagne24/ids_0.5B-Q8.txt} 47:"$D" "$M" --tokenize --fichier "$TEXTE" --sortie "$T/jetons.txt" 2>&1 \ 96:AVANT=$("$D" "$M" --ppl "$T/jetons.txt" --depuis "$MESURE_DEPUIS" --limit 1
- **T1** : ---- rsn::tests_document::valide stdout ----  thread 'rsn::tests_document::valide' (3919676) panicked at src/rsn.rs:550:9: assertion failed: valider_document(&doc()).is_ok()   failures:     rsn::tests
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 12, in <module>   File "<stdin>", line 5, in parse AttributeError: 'NoneType' object has no attribute 'group' [exit code: 1]
- **T1** : [stderr] Traceback (most recent call last):   File "<stdin>", line 43, in <module>   File "<stdin>", line 28, in <lambda>   File "/usr/lib64/python3.13/statistics.py", line 634, in median     data = s

## 6. Commits

- Sessions — clôture de Listes (1fb7c4cb) : Huffman ×2,10, préfixe −38/−45 %, parité DRVM 1,4e-4 ; portes codec et drvm vertes" 2>&1 | tail -15
- docs — carte de l'écosystème Panini : source unique, lien depuis AGENTS et le document de confrontation" 2>&1 | tail -8
- état — nuit du 13/12 : Listes close, Mémoire & pont à la passe complète des portes" 2>&1 | tail -8
- Sessions — clôture de Mémoire & pont (9a4f27c3) : passe 95/97 (2 rouges tolérées), N5-k + pont FR + sonde 3B closes" 2>&1 | tail -10
- Sessions — rapport de clôture de Mémoire & pont (session sans trace DSH) : trois fiches, trois JSON, passe 95/97" 2>&1 | tail -8
- A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton)" 2>&1 | tail -8
- A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache" 2>&1 | tail -8
- A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids" 2>&1 | tail -6
- Portes — passe complète 98 portes : 96 vertes, 2 rouges tolérées ; porte-chrono-couches verte (11 s)" 2>&1 | tail -6
- A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %)" 2>&1 | tail -6
- A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu" 2>&1 | tail -6
- A6.2 — le chrono du MoE à 32 jetons : profil reproductible (r 0,84), le MLP le porte (r 0,96) ; le négatif de 4 jetons était un effet d'échantillon" 2>&1 | tail
- Roadmap — A6.2 clos pour le matériel actuel : chrono, compteur, frontières et trace v3 mesurés ; HC nommé" 2>&1 | tail -5
- A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL" 2>&1 | tail -6
- A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4)" 2>&1 | tail -6
- A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4)" 2>&1 | tail -6
- Portes — passe finale 98 portes : 96 vertes, 2 tolérées ; R2.1 corrigé au rapport de session ; corrélations du placement au JSON" 2>&1 | tail -6
- A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton)" 2>&1 | tail -6
- A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 %" 2>&1 | tail -6
- A5.4 — retest des 4 USB : 3/4 (1-3.2 câble/port hub), 1-3.3/1-3.4 saines, 1-3.1 TX arrêté ; NIC 4/4 avant, 2-3/4 après, lien down" 2>&1 | tail -6
- A5.4 — deuxième retest : 3/4 USB, 1-3.3 oscillante (FPGA 0xFFFFFFFF), 1-3.2 port 2 ; la voie optique éteinte suit le câblage" 2>&1 | tail -5
- A5.4 — troisième retest : 1-3.1 débloquée, les 3 cartes joignables saines (0xA5A501E6), lien down (carrier 0)" 2>&1 | tail -5
- A5.4 — troisième essai : 3 cartes saines (0xA5A501E6), 1-3.2 toujours absente, forçage 40G sans lien" 2>&1 | tail -5
- journal — régénération après les essais A5.4" 2>&1 | tail -4; echo ---; git status --short | head; git log --oneline -3

