# Le nœud de ring passe 8/8 en simulation — forwarding, TTL et destination validés

> **Le chiffre.** **8 cas sur 8** passent : forwarding P0→P1 et P1→P0, TTL décrémenté,
> destination locale, diffusion, transparence hors protocole, trame courte rejetée. Compteurs
> finaux : **fwd 5, drop 1, local 1, bad 1**. Le simulateur est **Icarus Verilog 13.0**, extrait
> d'un paquet Debian sans root (la licence Questa est host-locked).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-forwarding-sim.json`](ring-forwarding-sim.json) ·
> **RTL** : `FPGA-Stratix-V/rtl/ring_node.sv` · **banc** : `FPGA-Stratix-V/tb/tb_ring_node.sv`.

## 1. Le dispositif

- **RTL** `ring_node.sv` : deux canaux (P0→P1, P1→P0), store-and-forward, en-tête **EtherType
  `0x88B5`** (version, src, dst, ttl, hop, seq) ; décision sur le premier beat :
  `dst == NODE_ID` → **local**, `ttl == 0` → **jeté**, `0xF` → **diffusion** (forward), sinon
  **forward** avec `ttl−1` et `hop+1` ; compteurs `fwd/drop/local/bad`.
- **Banc** `tb_ring_node.sv` : trames côté client MAC (sans FCS), 256 bits par battement,
  8 cas, moniteurs de sortie, comparaison octet par octet.
- **Simulateur** : Icarus Verilog **13.0** (`iverilog_13.0-2_amd64.deb` extrait avec `ar`/`tar`
  dans `~/iverilog`, `-B` sur le dossier `ivl`) — la licence Questa Starter est host-locked sur
  une MAC absente, voir [`rapport-ring-40g-phy.md`](rapport-ring-40g-phy.md) § 15.
- **Commandes** : `iverilog -g2012 -B <ivl> -o sim.vvp rtl/ring_node.sv tb/tb_ring_node.sv` ;
  `vvp sim.vvp`.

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

## 3. Le contrôle négatif

- **`ttl=0`** : aucun octet sur la sortie, `drop=1` — la trame ne circule pas.
- **`dst = soi`** : aucun octet, `local=1` — elle n'est pas transmise.
- **Trame trop courte** (16 octets) : aucun octet, `bad=1` — le protocole ne peut pas être lu.
- **Hors protocole** (`0x0800`) : la trame passe **sans réécriture** — le nœud ne touche pas ce
  qu'il ne comprend pas.
- **Ce que le contrôle positif ajoute** : le même octet de TTL/hop est vérifié dans la trame
  émise, pas seulement le compteur.

## 4. Ce qui pourrait le rendre faux

- **C'est une simulation, pas le matériel** : le RTL n'a pas encore tourné sur la Stratix V.
- **Le buffer unique** : si une trame arrive pendant que la sortie est occupée, elle est
  **perdue** (chemin `TX occupé`, non exercé par le banc) — à corriger par un FIFO avant le ring.
- **Le FCS est absent** du banc (le MAC l'ajoute) : la simulation ne teste pas le contrôle
  d'intégrité de la trame.
- **Le format est le nôtre** : `0x88B5` et la disposition de l'en-tête sont des choix, pas une
  norme ; un désaccord avec la NIC les invaliderait.
- **Le bug trouvé** : la destination était lue dans le **mauvais nibble** de l'octet 16 ; la
  simulation l'a révélé et le RTL a été corrigé — sans elle, le forwarding aurait été faux.

## 5. La suite

1. **Le lien 40G** (le verrou) : AOC côté NIC à vérifier, carte des registres MAC/PCS.
2. **Le FIFO de sortie** et le double buffer, pour ne plus perdre de trame.
3. **La découverte des nœuds** et le routage par destination appris, puis le test matériel.
