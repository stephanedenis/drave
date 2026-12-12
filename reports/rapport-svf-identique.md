# Le SVF programmé sur 1-3.3/1-3.4 est identique au bitstream local

> **Le chiffre.** Le SVF utilisé (`/tmp/p1_st2.svf`, **53 874 157 octets**, md5
> **`cd9e9a13e8a68bfb71b047178d62e6e4`**) est **exactement** le bitstream local
> (`~/fpga-work/e40/ring_top.svf`, même md5).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`svf-identique.json`](svf-identique.json).

## 1. Ce que cela dit

- Le **chargement n'est pas la cause** du `0x00E01400` sur 1-3.3/1-3.4 ;
- les cartes répondent **différemment au VJTAG** malgré le **même design** ;
- soit le **hub VJTAG** y est différent, soit le **design n'y démarre pas**.

## 2. La suite

1. **Tester le VJTAG** des cartes 1-3.3/1-3.4 (hub, irlen) ;
2. **Ou vérifier le sof** par `quartus_pgm`.
