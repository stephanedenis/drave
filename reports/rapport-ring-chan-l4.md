# Le `ring_chan` correspond **exactement** au `l4` du MAC — intégration directe

> **Le chiffre.** Le module `ring_chan` (`rtl/ring_node.sv`, hors dépôt) expose :
> - `rx_data[255:0]`, `rx_empty[4:0]`, `rx_sop`, `rx_eop`, `rx_valid` ;
> - `tx_data[255:0]`, `tx_empty[4:0]`, `tx_sop`, `tx_eop`, `tx_valid`, `tx_ready` ;
> - `cnt_fwd`, `cnt_drop`, `cnt_local`, `cnt_bad`.
>
> Ce sont **exactement** les signaux `l4_rx_*` et `l4_tx_*` du MAC (mêmes largeurs, mêmes contrôles de
> trame). **Aucun adaptateur à écrire.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`ring-chan-l4.json`](ring-chan-l4.json).

## 1. La trame

**EtherType `0x88B5`** ; octet 14 `version[7:4]|flags[3:0]` ; 15 `src_node[3:0]` ; 16 `dst_node[3:0]` ;
17 `ttl` ; 18 `hop` ; 19 réservé ; 20–21 `seq` ; 22+ charge utile.

## 2. Le comportement (déjà écrit, déjà simulé)

**Store-and-forward**, décision sur le **premier beat**, `ttl-1` et `hop+1` à l'émission, `dst == NODE_ID`
**consommé localement**, `ttl == 0` **jeté**. C'est ce que les **7/7 de la simulation** exercent.

## 3. La limite

Avec **un seul port piloté**, un `ring_chan` **boucle** le port sur lui-même (test du data path en
local) mais **ne fait pas un ring** — il en faut **deux par carte** (verrou matériel documenté).

## 4. La suite

1. **Instancier un `ring_chan`** sur le `l4` et **exposer les 4 compteurs** dans le statut.
