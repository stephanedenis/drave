# Le nœud de ring passe 9/9 en simulation — forwarding, TTL, destination et congestion

> **Le chiffre.** **9 cas sur 9** passent : forwarding P0→P1 et P1→P0, TTL décrémenté,
> destination locale, diffusion, transparence hors protocole, trame courte rejetée, et
> **congestion** (une trame maximale acceptée, la suivante jetée, sans troncature). Compteurs
> finaux : **fwd 6, drop 2, local 1, bad 1**. Simulateur **Icarus Verilog 13.0**, extrait d'un
> paquet Debian sans root (la licence Questa est host-locked).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-forwarding-sim.json`](ring-forwarding-sim.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/ring_node.sv` · **banc** : `FPGA-Stratix-V/tb/tb_ring_node.sv`.

## 1. Le dispositif

- **RTL** `ring_node.sv` : deux canaux (P0→P1, P1→P0), **FIFO de battements** (64), en-tête
  **EtherType `0x88B5`** (version, src, dst, ttl, hop, seq) ; décision sur le premier beat :
  `dst == NODE_ID` → **local**, `ttl == 0` → **jeté**, `0xF` → **diffusion** (forward), sinon
  **forward** avec `ttl−1` et `hop+1` ; compteurs `fwd/drop/local/bad`.
- **FIFO** : une trame n'est acceptée que si le FIFO peut contenir une **trame maximale**
  (48 battements) ; elle est alors poussée **entière**, jamais tronquée ; une trame qui ne tient
  pas est **jetée et comptée**.
- **Banc** `tb_ring_node.sv` : trames côté client MAC (sans FCS), 256 bits par battement,
  9 cas, moniteurs de sortie, comparaison octet par octet.
- **Simulateur** : Icarus Verilog **13.0** (`iverilog_13.0-2_amd64.deb` extrait avec `ar`/`tar`
  dans `~/iverilog`, `-B` sur le dossier `ivl`) — la licence Questa Starter est host-locked sur
  une MAC absente, voir [`rapport-ring-40g-phy.md`](rapport-ring-40g-phy.md) § 15.

## 2. Les cas

| # | attendu | obtenu |
|---|---|---|
| 1 | `dst=2, ttl=5` → forward P0→P1, `ttl=4`, `hop=1` | **PASS** |
| 2 | `dst=1` (soi) → consommé, pas de TX, `local=1` | **PASS** |
| 3 | `ttl=0` → jeté, pas de TX, `drop=1` | **PASS** |
| 4 | diffusion `dst=15`, `ttl=3` → forward, `ttl=2`, `hop=1` | **PASS** |
| 5 | sens inverse P1→P0, 96 octets, `ttl=4`, `hop=1` | **PASS** |
| 6 | EtherType `0x0800` → transparent, pas de réécriture | **PASS** |
| 7 | `ttl=1` → forward avec `ttl=0` (le suivant le jettera) | **PASS** |
| 8 | trame ring de 16 octets → `bad`, pas de TX | **PASS** |
| 9 | **congestion** : trame max 1536 o acceptée, suivante jetée (`drop=2`) | **PASS** |

## 3. Les contrôles négatifs

- **`ttl=0`** : aucun octet sur la sortie, `drop=1`.
- **`dst = soi`** : aucun octet, `local=1`.
- **Trame trop courte** (16 octets) : aucun octet, `bad=1`.
- **Hors protocole** (`0x0800`) : la trame passe **sans réécriture**.
- **Congestion** : une trame max (1536 octets) est acceptée pendant que la sortie est bloquée ;
  la trame suivante est **jetée** (`drop=2`) et la trame max sort **entière** (48 battements,
  vérifiés octet par octet) — **aucune troncature**.
- **Le même octet de TTL/hop** est vérifié dans la trame émise, pas seulement le compteur.

## 4. Ce qui pourrait le rendre faux

- **C'est une simulation, pas le matériel** : le RTL n'a pas encore tourné sur la Stratix V.
- **Une trame max à la fois** (FIFO 64, réservation 48) : deux trames maximales ne tiennent pas ;
  la seconde est jetée. C'est un choix (pas de débordement), pas un débit garanti.
- **Le FCS est absent** du banc (le MAC l'ajoute).
- **Le format est le nôtre** : `0x88B5` et la disposition de l'en-tête sont des choix.
- **Le bug trouvé** : la destination était lue dans le **mauvais nibble** de l'octet 16 ; la
  simulation l'a révélé et le RTL a été corrigé — sans elle, le forwarding aurait été faux.

## 5. La suite

1. **Le lien 40G** (le verrou) : AOC côté NIC, carte des registres MAC/PCS.
2. **Le ring 5 nœuds** : 4 cartes + la NIC, la découverte réelle (chaîne 3 nœuds : 4/4).
3. **Le protocole hôte** (livraison locale) et le test matériel.
