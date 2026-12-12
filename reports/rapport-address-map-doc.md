# Documentation externe : « TX PHY Address Map » (Intel 732147)

> **Le chiffre.** Une recherche web pointe la page **« TX PHY Address Map »** de la documentation Intel
> (`intel.com/.../docs/programmable/732147/.../tx-phy-address-map.html`) — la **carte des adresses du
> PHY TX** (DPRIO).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`address-map-doc.json`](address-map-doc.json) ·
> **Source** : recherche web (page non encore lue).

## 1. Ce que cela dit

- Il existe une **documentation Intel publique** de la carte d'adresses du PHY (TX PHY Address Map).
- C'est la doc qui peut **décoder `0x2840`/`0x00E01400`** et donner les adresses de **PLL locked** /
  **signal detect**.

## 2. Les réserves

- La page n'a **pas été lue** (pas de fetch) ;
- elle concerne peut-être une **autre famille** (Arria 10 ?) ;
- `0x2840` n'est pas dans les masques locaux.

## 3. La suite

1. **Fetcher la page** TX PHY Address Map (732147) et chercher `0x2840` / les bits de statut.
