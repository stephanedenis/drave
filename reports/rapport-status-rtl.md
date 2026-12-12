# Le RTL du bus `status` est introuvable (IP chiffrée)

> **Le chiffre.** `grep status_readdatavalid` / `status_read` dans
> `e40/synthesis/submodules/` : **aucun fichier**. Le RTL du **bus status** de l'IP e40 est **chiffré**
> (ou dans un composant non généré).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`status-rtl.json`](status-rtl.json).

## 1. Ce que cela dit

- On **ne peut pas analyser** le protocole status (`readdatavalid`, latence) dans le RTL local.
- La valeur fixe **`0x00E01400`** vient probablement d'un **protocole incomplet** (`read` sans
  `readdatavalid`, ou adresse non latchée).
- Sans le RTL, il faut la **doc** ou l'**exemple du design de référence**.

## 2. La suite

1. **Chercher un accès status** dans le design de référence (`pp-sp`) ou l'exemple (`com_design_ex`).
2. **Ou conclure** la piste status.
