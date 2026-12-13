# Le client **Avalon-ST du MAC** n'est pas connecté (vide de design)

> **Le chiffre.** Les interfaces exportées du QSys `e40` : `clk_ref`, `rx_serial`, `tx_serial`,
> `clk_status`, `clk_rxmac`, `clk_txmac`, les 5 `arst`, `lanes_deskewed`, `tx_lanes_stable`,
> `local_fault_status`, `remote_fault_status`, `status`, `reconfig_to/from`. **Aucune interface
> Avalon-ST** (`tx_data`/`rx_data` du MAC).
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`mac-client-vide.json`](mac-client-vide.json).

## 1. Ce que cela dit

- Le **client du MAC** (le flux applicatif TX/RX) **n'est pas connecté** ;
- le PCS envoie ses **idles**, ce qui **devrait** suffire à verrouiller la NIC — donc ce n'est
  **probablement pas** la cause du lien ;
- mais c'est un **vide de design** à combler pour le **ring** : `ring_node` doit se connecter au MAC.

## 2. La suite

1. **Connecter le client Avalon-ST** du MAC (étape 4 du plan ring) ;
2. **En attendant**, tester le lien avec un **DAC** ou un **autre module**.
