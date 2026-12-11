# Correction : l'horloge 125 MHz est vivante — le « compteur mort » était une erreur de lecture VJTAG

> **Le chiffre.** Sur le design `idtw2`, le compteur libre de 24 bits sur **`CLK_125M`** (M23) donne
> trois lectures successives : **`0x140BC8`**, **`0x1B7E8C`**, **`0x2359FB`**. Il **tourne** : la
> 125 MHz est **vivante**. Le « compteur mort » du round 19 était une **erreur d'adresse VJTAG**
> (`drscan 5 8+r` sur un hub mono-nœud qui attend `drscan 4 8+vir`).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`correction-vjtag.json`](correction-vjtag.json).

## 1. Ce qui a été mesuré

| lecture | valeur |
|---|---|
| 1 | `0x00140BC8` |
| 2 | `0x001B7E8C` |
| 3 | `0x002359FB` |

Les trois valeurs **augmentent** : le compteur sur `CLK_125M` s'incrémente — l'horloge est vivante.

## 2. Pourquoi les rounds 19-24 étaient faux

- Le compteur était lu au **VIR 7** avec `drscan 5 15` (design `e40rg`) ; sur un hub **mono-nœud**
  (VJTAG `sld_ir_width(3)`, sans nœud IP), la VIR fait **4 bits** (3 + 1 d'adresse) : il faut
  `drscan 4 (8+vir)`. Le `drscan 5` décale la sélection et lit un autre registre (le hub), d'où le
  **0** interprété comme une horloge morte.
- Le design `idtw2` (même carte, même pin M23, sans IP) montre le contraire : le compteur tourne.
- **Corroboration côté e40** : le `local_fault` passait de 0 à 1 selon l'état du partenaire — la
  logique de statut (horloge `CLK_125M`) est **vivante**. Une horloge morte aurait figé ces bits.

## 3. Ce que cela invalide

- « l'horloge 125 MHz est morte » (round 19) ;
- « l'IDT8NxQ001 est non configuré, il faut écrire sa config » (rounds 20-24) — l'IDT est
  **configuré** (le NVM ou la SRAM d'usine), c'est lui qui fournit la 125 MHz ;
- la chaîne « IDT vide → 125 MHz morte → PCS/MAC en reset → aucun lien ».

## 4. Ce qui reste vrai

- le **NIC** est `phys_state Disabled`, admin UP, sans carrier (round 17) ;
- les **AOC** sont présents et déclarent le 40GBASE-CR4 (round 16) ;
- la PCS 40G **ne deskewe pas** quand un partenaire P0 émet (rounds 5-9) : la cause est à chercher
  dans la **PCS, le câble ou le NIC**, pas dans une horloge morte ;
- le forwarding 9/9 et la chaîne 4/4 en simulation.

## 5. La leçon et la suite

**Leçon** : vérifier l'adresse du VIR du hub SLD avant de conclure une panne d'horloge (mono-nœud :
`drscan 4 8+vir` ; hub avec nœuds IP : `drscan 5 8+vir`).

**Suite** : reprendre le lien avec un design e40 dont le VJTAG est **adressé correctement**, et
relire `lanes_deskewed`/`local_fault` ; la PCS et le NIC restent les suspects.
