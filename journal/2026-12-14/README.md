# 2026-12-14

> **Généré** par `tools/journal_auto.py` — index de la journée, dans le dossier
> [`journal/2026-12-14/`](README.md). Le récit écrit à la main est conservé plus bas, dans
> le bloc « notes » (marqueurs HTML). Retour : [l'index du journal](../README.md) ·
> [l'index des sessions](../README.md#sessions).

**27 commits** · **2 session(s)** · **7 thème(s)**

## Thèmes du jour

| thème | commits | fichier |
|---|---|---|
| distribue | 7 | [distribue.md](distribue.md) |
| docs | 1 | [docs.md](docs.md) |
| memoire | 2 | [memoire.md](memoire.md) |
| mesures | 4 | [mesures.md](mesures.md) |
| modele | 5 | [modele.md](modele.md) |
| moteur | 4 | [moteur.md](moteur.md) |
| portes | 4 | [portes.md](portes.md) |

## Sessions DSH

| session | titre | début | durée | liens |
|---|---|---|---|---|
| `5bfd42e1-b6cf-4c12-bd4c-3945f824f741` | Avancement des travaux sans FPGA | 2026-12-14 17:27 | 4.3 h | [rapport](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/rapport.md) · [digest](../sessions/5bfd42e1-b6cf-4c12-bd4c-3945f824f741/digest.md) |
| `c6ec667f-0ebb-46fc-bd50-1cc931237ffc` | Compléter sessions régime de nuit | 2026-12-13 21:40 | 17.5 h | [rapport](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/rapport.md) · [digest](../sessions/c6ec667f-0ebb-46fc-bd50-1cc931237ffc/digest.md) |

## Tous les commits (heure réelle)

| heure | commit | fait |
|---|---|---|
| 00:10 | `b9897a50e` | A6.2 — chronomètre par couche : 23/24 à ±2 %, MLP 84,6 % ; 30B MoE, le cache avant le routage (1117 → 232 ms/jeton) |
| 00:17 | `3c9f1c845` | A6.2 — compteur d'octets des experts : 1,097 Go/jeton mesuré (dérivé exact), 0,773 au lot 4 (−29,5 %), indépendant du cache |
| 00:22 | `4fddf1822` | A6.2 — la coupe 12+12 = 24 à +0,4 % ; frontière 3 584 o/jeton (hidden × 4), 6,75e-6 du flux de poids |
| 02:21 | `46593b626` | Portes — passe complète 98 portes : 96 vertes, 2 rouges tolérées ; porte-chrono-couches verte (11 s) |
| 02:25 | `d26cfbf56` | A6.2 — le chrono sur un second modèle dense : 27/28 à ±2 % ; la part du MLP suit la FFN (84,6 % → 61,4 %) |
| 02:30 | `27ccfb438` | A6.2 — la trace v3 : 2,12 % du fichier au lieu de 3,12 % (−32,0 %), pour +0,12 % de PPL au rejeu |
| 02:34 | `00c9d131d` | A6.2 — le chrono du MoE à 32 jetons : profil reproductible (r 0,84), le MLP le porte (r 0,96) ; le négatif de 4 jetons était un effet d'échantillon |
| 02:38 | `53e548c25` | Roadmap — A6.2 clos pour le matériel actuel : chrono, compteur, frontières et trace v3 mesurés ; HC nommé |
| 02:43 | `b648a89da` | A6.2 — le lot 32 sur le 30B : ×1,64 de temps, ÷4,4 de flux d'experts (0,247 Go/jeton), −0,03 % de PPL |
| 02:49 | `591b0816e` | A6.2 — la frontière sur un second modèle : Qwen3-0.6B 14+14 = 28 à +2,45 %, frontière 4 096 o (1024 × 4) |
| 04:47 | `6b8ad913a` | Portes — passe finale 98 portes : 96 vertes, 2 tolérées ; R2.1 corrigé au rapport de session ; corrélations du placement au JSON |
| 10:31 | `8ccd0643a` | A6.2 — le chrono à Q4_0 : profil plat (23/24, MLP 85,1 %) mais 20 % plus lent que Q8_0 (31,8 contre 26,5 ms/jeton) |
| 10:34 | `2384166c6` | A6.2 — correction du placement : la non-équivalence de 1,90 % vient de la coupe 0:12 ; le 0,5B plein est à 0,01 % |
| 13:39 | `f69481f31` | A5.4 — retest des 4 USB : 3/4 (1-3.2 câble/port hub), 1-3.3/1-3.4 saines, 1-3.1 TX arrêté ; NIC 4/4 avant, 2-3/4 après, lien down |
| 14:51 | `2e36b2469` | A5.4 — deuxième retest : 3/4 USB, 1-3.3 oscillante (FPGA 0xFFFFFFFF), 1-3.2 port 2 ; la voie optique éteinte suit le câblage |
| 15:04 | `b44dce54e` | A5.4 — troisième retest : 1-3.1 débloquée, les 3 cartes joignables saines (0xA5A501E6), lien down (carrier 0) |
| 15:08 | `14749a2a4` | journal — régénération après les essais A5.4 |
| 17:37 | `4b6242b09` | N6.6f — le moteur exécute les blocs identite et flou : document RSN valide, hash du codec (4cfe5c19), 11/11 contrôles, porte-rsn 8 cas |
| 17:44 | `8667cc6c3` | N — pré-enregistrement du critère palier 1 v2 (banc q28/73M/34M + contrôles) et chaîne porte propre 73M/142M prête |
| 17:48 | `3dd10e161` | N — critère du palier 1 v2 pré-enregistré dans le plan natif (décodage, 200 octets, juge) ; banc corrigé |
| 17:55 | `ae2998116` | N — critère palier 1 v2 mesuré : q28 142 M refusé d'une règle (boucle 8 o, 1/3), 73 M de deux, 34 M de trois ; contrôles refusés |
| 18:00 | `f562e40ca` | N4.9 — consignes courtes sur 142 M q28 : 35/40 sur mots tenus (préfixe ; 34 M 0/40), 40/40 vus, exact 0/40 (arrêt non appris) |
| 18:05 | `faa5df791` | N4.9 — correction du contrôle : 35/40 au 142 M, 27–31/40 au 34 M pré-entraîné ; le 0/40 de N4.8 venait de l'init (absente) ; exact 0/40 |
| 18:08 | `a644bc0ca` | N — critère palier 1 v2 : robustesse 3 graines — q28 passe 2/3 (7, 42), 73 M 1/3 ; la boucle de 8 o de la graine 1234 est un accident de tirage |
| 19:55 | `4fc9a7466` | N2 — porte propre au 142 M q28 : 2,6835 val (test 2,7368), −0,1021 sous 2,7856, reste 0,1835 ; 34 M lr 1e-4 2,7551 ; 73 M aléatoire 2,8533 ; 73 M palier 1 2,9303 |
| 19:58 | `83c6278d5` | journal — plan de session : N6.6f, critère palier 1 v2, N4.9, N2 porte propre (2,6835) livrés |
| 21:43 | `5fc0c91d5` | journal + structures — régénération après la session non-FPGA ; sous-module au modèle deepseek-flash |

## Le récit de la journée (écrit à la main)

<!-- notes -->

<!-- /notes -->
