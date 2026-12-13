# La fibre est branchée : le NIC reçoit de la lumière sur 2–3 voies sur 4

> **Le chiffre.** OMA reçue par voie (dBm) :
>
> | port | ch1 | ch2 | ch3 | ch4 | voies allumées |
> |---|---|---|---|---|---|
> | **p6p1** | −40,00 | −40,00 | **−23,37** | **−27,21** | **2/4** |
> | **p6p2** | **−24,20** | −40,00 | **−22,60** | **−17,57** | **3/4** |
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`lanes-nic.json`](lanes-nic.json).

## 1. Ce que cela dit

- **La fibre est bien branchée** et le far end **émet** : de la lumière arrive ;
- mais **pas sur les 4 voies** (2/4 et 3/4), et la **voie 2 est éteinte sur les deux ports** ;
- le FPGA confirme qu'il ne reçoit rien d'aligné (`lanes_deskewed = 0`) ;
- les deux modules sont de **types différents** (`0x06` pigtail vs `0x0C` MPO).

## 2. Les causes probables

1. **Polarité/offset du MPO** (les 4 voies ne tombent pas en face) ;
2. **voie 2 coupée** (fibre ou module) ;
3. **mapping de voies différent** entre les deux types de modules.

## 3. La suite

1. **Vérifier la polarité/le mapping du MPO** et la voie 2 ;
2. **Ou remplacer le câble** par un MPO droit.
