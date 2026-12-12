# Le guide du contrôleur de reconfiguration reste inaccessible

> **Le chiffre.** Trois tentatives : le PDF Intel `654667` (403 / HTML 421 octets), la même via
> `cdrdv2.intel.com` (HTML 418 octets, anti-bot), et le guide PHY sur manualzz (403 Cloudflare).
> **Aucun guide n'a pu être lu.**
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`reconfig-doc.json`](reconfig-doc.json).

## 1. Ce qui a été tenté

| source | résultat |
|---|---|
| `intel.com/programmable/technical-pdfs/654667.pdf` | 403 / HTML |
| `cdrdv2.intel.com/v1/dl/getContent/654667` | HTML anti-bot |
| `manualzz.com` (PHY IP User Guide) | 403 Cloudflare |

## 2. Ce qui reste disponible localement

- **Le `.sopcinfo`** du Qsys : il contient les paramètres des composants, dont le contrôleur.
- **Le RTL généré** (`sv_reconfig_bundle_*`) : en clair.
- **Les MIF** (`channel`, `atxpll`, `map`) : déjà décodées (rounds 37-40).

## 3. Le contrôle négatif

- **Les trois sources échouent** de façon cohérente (anti-bot, 403) : ce n'est pas une erreur de
  frappe.
- **Les fichiers locaux** restent la seule voie — et ils contiennent déjà beaucoup (la séquence et
  la carte).

## 4. La suite

1. **Inspecter le `.sopcinfo`** du e40 pour les paramètres du contrôleur (le MIF, les groupes).
2. **Chercher un autre miroir** du guide 654667 (une archive, une autre langue).
3. **Si aucun guide**, les fichiers locaux (séquence + carte) suffisent peut-être à rejouer la
   configuration.
