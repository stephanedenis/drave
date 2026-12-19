# Rapport — ring P1 : bus/ring 4 nœuds + hôte, codec DRVF / liste-h (19/12/2026)
**Date** : 2026-12-19 · **Ligne** : P1 (`plan-blocs-fpga.md`) / étage 3 bus (`plan-4-fpga-40g.md`)
**Outil** : `tools/ring_p1_sim.py` · **JSON** : `reports/ring-p1-sim.json` · **Tests** : `tools/tests/test_ring_p1_sim.py`
**Verdict** : porte `--porte` **code 0** — 10/10 invariants, 12/12 contrôles négatifs, JSON strict `allow_nan=False`.
- **Chiffre** : charge réelle `work/flux-a6.2/test.drvf` (517 513 o, SHA `5824b196…215554`, 192 listes × 896) encodée `liste-h` en **180 711 o** = **×2,86** vs DRVF (−65,1 %) et ×3,81 vs f32 ; **5 hops bit-exact**, **5/5 CRC** vérifiés, 0 refus nominal ; deux générations et rejeu : **SHA `c16b5235…14b325` identique**.
- **Mesure** : `python3 tools/ring_p1_sim.py --porte --json reports/ring-p1-sim.json` → code 0 ; temps CPU encodage 0,0620 s, décodage 0,0283 s, simulation ring 0,3609 s ; débit simulé descriptif 3,44 Mo/s (ring, en-têtes inclus) / 0,50 Mo/s utile ; 8 tests verts en 3,191 s.
- **Dispositif** : anneau logiciel 5 nœuds `hôte(0)→SP-1(1)→SP-2(2)→SP-3(3)→SP-4(4)→hôte(0)` ; trames magie `RNG1` + version/src/dst/type/seq/len/ttl/hop + CRC32 (`zlib.crc32`), TTL 8 ; SP-1 ingress+`liste-h`, SP-2 K1 L2 V14 + identité RSN (SHA-256 + produit de premiers via `rsn_codec`), SP-3 K2 Bellman-Ford 14 + dispersion, SP-4 trace+rejeu+egress ; codecs réels `flux_codec` et `codec_listes` importés.
- **Contrôle négatif** : 12/12 refus nommés et comptés — `LIEN_COUPE` (lien coupé), `CRC_INVALIDE`, `VERSION_INCONNUE`, `TTL_EPUISE` (TTL=0 et expiration en transit), `DESTINATION_INCONNUE`, `DOULON`, `REORDONNANCE`, `CODEC_INCONNU`, `PROFIL_INCONNU`, `TYPE_INCONNU` ; plus charge valide voisine et routage multi-hop transitaire SP-1.
- **Ce qui pourrait le rendre faux** : ring **émulé logiciel** (aucun PHY/G5/G6, latence/énergie/PHY 40G non mesurées) ; **une seule charge** dense à 99,75 % (4 jetons) ; K1/K2 sont des versions hôte symboliques ; le « bit-exact » porte sur les **octets du payload** transporté et le rejeu, pas sur la fidélité f32 du codec int8 (erreur RMS relative descriptive **15,84 %**) ; un codec ou une horloge non déterministe casserait le SHA.
- **Limites** : 4 nœuds + hôte émulés en Python CPU, sans matériel FPGA ni modèle neuronal ; pas de lien 40G ni de fragmentation multi-trames (une trame par étage) ; pas de mesure de latence murale, seulement temps CPU.
- **Prochaine action** : lever **G3** (PHY 40G) puis **G5** (ring 4 cartes réel) et brancher ce banc sur le `ring_node` réel (`../FPGA-Stratix-V/rtl/ring_node.sv`) via un adaptateur de trame, avant G6/G8.

## 1. Résultats mesurés

| élément | valeur mesurée |
|---|---|
| charge | `work/flux-a6.2/test.drvf`, DRVF v2, 517 513 o, SHA-256 `5824b19645cf6cb3186ca665566bd72f793e695358af7bc02715b5542a215554` |
| dimensions | 24 couches, `hidden=896`, 192 listes, 171 603 actifs (densité 99,75 %, 4 jetons) |
| codec `liste-h` | entrée DRVF 517 513 o / f32 688 128 o → sortie **180 711 o** (×2,86 vs DRVF, −65,1 % ; ×3,81 vs f32) |
| SHA sortie `liste-h` | `4b300b6f61b30f8a0d8d72f27c4975f9fef2bfad255109cb762bd6fb66a532e4` |
| quantification | erreur RMS relative descriptive 0,1584 (int8, avec perte — hors porte) |
| ring | 5 hops, 5 trames livrées (1 par nœud + hôte), 0 transit nominal, `octets_transportes=1 240 467`, CRC vérifiés 5/5, refus `{}` |
| bit-exact | payload egress = sortie codec SP-1 = référence locale, SHA identique aux 7 étapes ; décodage egress = référence |
| déterminisme | `sha_gen1 = sha_gen2 = sha_rejeu = c16b52354c8edd9ff001def6422d2e98ee1660ab6d0e1cacf508fa342914b325` |
| rejeu | rejeu ingress et rejeu local SP-4 identiques (`true`) |
| temps CPU | chargement DRVF 0,2331 s ; encodage référence 0,0620 s ; décodage référence 0,0283 s ; simulation ring 0,3609 s ; total processus 1,4603 s |
| débit simulé (descriptif) | ring 3,44 Mo/s ; payload utile 0,50 Mo/s ; équivalent DRVF entrée 1,43 Mo/s (formule octets / temps CPU simulation) |
| routage | chemin nominal 5 hops ; routage multi-hop hôte→SP-2 via SP-1 transitaire validé (TTL décrémenté à 7) |
| K1 / identité | distance L2 V14 à l'uniforme 0,021388 ; identité RSN SHA-256 payload + produit de premiers (via `rsn_codec`) |
| K2 / dispersion | Bellman-Ford cycle 14 nœuds, somme des distances 0,859274 ; 4 shards de 48 lignes |

## 2. Contrôles négatifs et garde-fous

Tous les refus sont des exceptions `RefusRing` nommées et incrémentent un compteur
global ou par nœud (vérifié par `executer_controles_negatifs` et les tests) :

| contrôle | code refusé | compté |
|---|---|---:|
| lien coupé (0–1) | `LIEN_COUPE` | 1 |
| CRC payload corrompu | `CRC_INVALIDE` | 1 |
| version de trame inconnue | `VERSION_INCONNUE` | 1 |
| TTL=0 | `TTL_EPUISE` | 1 |
| TTL expiré en transit (ttl=2 vers SP-4) | `TTL_EPUISE` | 1 |
| destination inconnue (dst=9) | `DESTINATION_INCONNUE` | 1 |
| doublon (même seq) | `DOULON` | 1 |
| réordonnancement (seq 0 après seq 1) | `REORDONNANCE` | 1 |
| codec inconnu (magie DRVF absente) | `CODEC_INCONNU` | 1 |
| profil inconnu (version DRVF 9) | `PROFIL_INCONNU` | 1 |
| type de trame inconnu (99) | `TYPE_INCONNU` | 1 |
| petit charge liste-h valide (témoin positif) | aucun refus | — |

Invariants : `data_path_bit_exact_5_hops`, `chemin_payload_liste_h_identique`,
`decode_egress_egal_reference`, `crc_verifie_chaque_hop`, `aucun_refus_nominal`,
`compteurs_coherents`, `routage_multihop_ok`, `deux_generations_meme_sha`,
`rejeu_identique`, `controles_negatifs_ok` — tous `true`. JSON relu et validé strict
sans NaN/Inf (`allow_nan=False`).

## 3. Limites

- **Ring émulé logiciel** en Python/CPU : pas de PHY 40G, pas de G3/G5/G6, pas de
  latence ou d'énergie matérielle ; le débit simulé n'est pas un débit de lien.
- **Pas de matériel FPGA** ni de `ring_node.sv` exécuté ; la trame du banc est
  volontairement simplifiée (sans MAC/EtherType) et devra être alignée sur le RTL.
- **Pas de modèle neuronal** : les rôles K1/K2 sont des calculs hôte symboliques
  (V14 sur 14 classes, Bellman-Ford sur cycle 14 nœuds), pas les noyaux RTL complets.
- **Une seule charge** (`test.drvf`, 4 jetons, dense) : aucun test sur trace creuse,
  autre modèle, ni découpage multi-trames/16,6 Mo.
- **Bit-exact = octets** : la quantification `liste-h` int8 reste avec perte
  (RMS relative 15,84 % mesurée) ; le SHA identique ne prouve pas la fidélité numérique.

## 4. Prochaine action

1. **G3** : PHY 40G (QSFP, PRBS/loopback) — préalable matériel du ring.
2. **G5** : ring 4 cartes réel (énumération, forwarding, compteurs, lien coupé,
   doublon/réordre) ; brancher `tools/ring_p1_sim.py` sur `ring_node` réel via un
   adaptateur d'en-tête (version/src/dst/ttl/hop/seq + CRC32) et rejouer la même
   charge DRVF/`liste-h` pour comparaison bit-exacte avec ce banc hôte.

## 5. Reproductibilité et fichiers

```bash
python3 tools/ring_p1_sim.py --porte --json reports/ring-p1-sim.json
python3 -m unittest tools.tests.test_ring_p1_sim -v
```

- Pré-enregistrement : [`work/ring-p1-sim/preregistrement.md`](../work/ring-p1-sim/preregistrement.md)
- Outil : [`tools/ring_p1_sim.py`](../tools/ring_p1_sim.py)
- Tests : [`tools/tests/test_ring_p1_sim.py`](../tools/tests/test_ring_p1_sim.py) (8 tests verts)
- JSON strict : [`reports/ring-p1-sim.json`](ring-p1-sim.json)
- Aucun fichier existant modifié, aucun commit, aucun `git add`, pas de touche à
  `en-cours`/`roadmap`/`AGENTS`/`journal`/`docs/pilotage/`.
