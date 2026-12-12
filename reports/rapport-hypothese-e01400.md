# Hypothèse : `0x00E01400` = la valeur du bus status sur 1-3.3/1-3.4

> **Le chiffre.** **1-3.3** et **1-3.4** rendent **`0x00E01400`** sur le VIR 8 et 9 ; **1-3.1** et
> **1-3.2** rendent `0xA5A50004`/`0xA5A50006` (statut) et `0x2840` (DATA). Or **`0x00E01400` est
> exactement la valeur du bus status** lue sur 1-3.3/1-3.4 (et sur 1-3.1 après implémentation du
> FSM status).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`hypothese-e01400.json`](hypothese-e01400.json).

## 1. L'hypothèse

Sur **1-3.3/1-3.4**, le VJTAG renvoie le **registre de statut du bus status** au lieu du `vj_status`
attendu : soit le **design y est différent**, soit la **capture VJTAG** y lit un **autre registre**.

## 2. Les réserves

- Le **SVF est identique** (md5) ;
- l'**IDCODE et le hub sont identiques** ;
- le `0x00E01400` est **aussi** la valeur du bus status.

## 3. La suite

1. **Comparer le bitstream** (`sof`) programmé et le design ;
2. **Tester la capture VJTAG** sur 1-3.3.
