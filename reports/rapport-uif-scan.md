# Trois offsets UIF balayés (0x00, 0x01, 0x08) rendent tous 0

> **Le chiffre.** Pour la séquence LCH=0, PCH=1, les offsets **`0x00`, `0x01`, `0x08`** rendent
> tous **`0`** ; le quatrième (`0x22`) n'est pas exposé au VJTAG (3 VIR seulement). Le build passe,
> le statut reste `0xA5A50004`.
>
> **Ligne de roadmap** : A5.4 · **JSON** : [`uif-scan.json`](uif-scan.json) ·
> **Design** : `FPGA-Stratix-V/work/e40` (hors dépôt).

## 1. La mesure

| offset | valeur |
|---|---|
| `0x00` | `0x00000000` |
| `0x01` | `0x00000000` |
| `0x08` | `0x00000000` |
| `0x22` | non exposé (3 VIR) |

## 2. Ce que cela élimine

- Un **offset isolé** n'est pas le problème : **trois offsets différents** rendent 0.
- L'**interface UIF** ne répond pas à ces adresses.

## 3. Les pistes restantes

- **Le mode** (`READ_CH_ADD`/`READ_PHY_CH`) n'est pas écrit.
- **Le `done`/statut** n'est pas vérifié entre les étapes.
- **L'espace PMA** peut commencer à un offset plus élevé (offset 12 bits).
- **Le PMA** peut ne pas répondre tant que la calibration/le refclk n'est pas prêt.

## 4. La suite

1. **Lire le quatrième offset** (exposer un VIR supplémentaire).
2. **Vérifier le statut** entre les étapes.
3. **Essayer l'accès direct** (slot 4 = `0x20`), ou chercher la table des offsets PMA dans le RTL.
