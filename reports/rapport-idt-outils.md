# Aucun outil local pour l'IDT8NxQ001 (seulement le cache Quartus)

> **Le chiffre.** `grep -rln 'IDT8N|8NxQ|idt8n'` dans `~/fpga-work` et le dépôt FPGA-Stratix-V :
> seuls des fichiers **`db/*.hsd`** (cache IO Quartus) mentionnent le composant — **aucun outil de
> configuration** (script, driver, séquence I2C).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`idt-outils.json`](idt-outils.json).

## 1. Ce que cela dit

- Il **n'existe pas d'outil local** pour configurer le générateur d'horloge **IDT8NxQ001** de la carte.
- La configuration (644,53125 MHz) passe par le **bitstream** ou le **fabricant** ; sans outil, on ne
  peut pas le **reprogrammer**.
- Le **datasheet** reste inaccessible.

## 2. La suite

1. **Chercher la séquence de configuration** dans le bitstream ou la doc de la carte ;
2. **Ou conclure** (blocage matériel).
