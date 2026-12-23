# État transféré — 2026-12-21 (session fr-RSN archivée)

> **Pourquoi ce fichier.** `docs/pilotage/en-cours.md` ne garde que les **sessions actives**
> et les **bloquants**. Les éléments terminés de la session `3e90c861`
> (modèle fr-RSN), archivée le 2026-12-23, sont transférés ici avec leurs fiches. **Ne pas
> charger par défaut** : c'est de l'histoire. Le plan est [`roadmap.md`](../../docs/pilotage/roadmap.md) ;
> l'état courant [`en-cours.md`](../../docs/pilotage/en-cours.md) ; la clôture de session
> [`cloture.md`](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/cloture.md) ; le rapport
> auto [`rapport.md`](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/rapport.md).

## Terminés, retirés de l'état

| chantier | état | où lire |
|---|---|---|
| **Session `3e90c861` — modèle fr-RSN** | ✅ archivée 23/12 ; 21 commits F0→F9-ter ; 32 tests ; 10 portes ciblées vertes | [`cloture.md`](../sessions/3e90c861-2b12-456d-9251-4f26ed24fa46/cloture.md) · [`roadmap F`](../../docs/pilotage/roadmap-fr-rsn.md) |
| **F0/F1b/F1c — modèle, sémantique, codec** | ✅ 4 docs complets, RSN 4/4, exact 4/4 (chrF 100), sémantique **41,31** (nu 18,59), codec **647 100 o** (1,446× source, ÷16,85), décodage 4/4 | [`rapport-modele-fr-rsn-v1.md`](../../reports/rapport-modele-fr-rsn-v1.md) · [`rapport-rsn-compact.md`](../../reports/rapport-rsn-compact.md) |
| **F1a→F1a-quater + F5 — golds** | ✅ structure **6 golds 100 %** (280/280, gold6 aveugle 34/34, p 0,001) ; style 28 extraits / 7 dimensions : strict 78,57 %, acceptable/top-2 100 %, p 0,001 | [`rapport-fr-rsn-gold-quater.md`](../../reports/rapport-fr-rsn-gold-quater.md) · [`rapport-fr-rsn-gold-style.md`](../../reports/rapport-fr-rsn-gold-style.md) |
| **F2/F4/F4-bis/F6 — pack anglais** | ✅ RSN 3/3, exact 3/3, sémantique **49,82** (morphologie + dérivation POS-gatée, couverture **47,99 %**, hash 3/3) ; ridge faible non retenu | [`rapport-modele-fr-rsn-en.md`](../../reports/rapport-modele-fr-rsn-en.md) · [`rapport-fr-rsn-lex-en-derivation.md`](../../reports/rapport-fr-rsn-lex-en-derivation.md) |
| **F3/F3-T2/F7-ter — porte et T2** | ✅ `porte-fr-rsn` 8 cas / 17 tests (116 portes) ; modules T2 fr/en sur 10 460 par. test T0 : RSN 100 %, exact 100 %, sémantique **FR 44,14 / EN 49,14** vs nu 17,53 / 21,67, couverture FR **69,48 %**, hash 100 %, fuite 0, `de`/`es` refusés ; parité Rust absente | [`rapport-porte-fr-rsn.md`](../../reports/rapport-porte-fr-rsn.md) · [`rapport-traduction-rsn-t2-fr-rsn.md`](../../reports/rapport-traduction-rsn-t2-fr-rsn.md) · [`rapport-fr-rsn-lex-fr-ter.md`](../../reports/rapport-fr-rsn-lex-fr-ter.md) |
| **F9/F9-bis/F9-ter — rendement** | ✅ éval T2 parallèle ×11,6–15,6 sur 40 threads ; cache tables v2 (invalidation SHA-256 code, écriture atomique) ; **4,11 s à chaud** pour 10 460 par. (**×22,3** vs 91,6 s froid), égalité stricte T2 | [`rapport-fr-rsn-rendement-ter.md`](../../reports/rapport-fr-rsn-rendement-ter.md) |

## Ce qui n'est pas transféré

- **Sessions actives** : priorité **T** (`85de8da3`) — prochaine action **T2b** `de`/`es` +
  parité Python/Rust ; les sessions 40e0 et FPGA `a1801d4d` restent en pause.
- **Reste F (hors priorité, roadmap F)** : **F9-quater** (cache d'analyses / port Rust),
  **F7-quater** (faux positifs morphologie FR).
- **Limites nommées** : golds d'agent (pas humains), gold6 34 blocs, `de`/`es` non couverts,
  pas de parité Rust, pas de passe complète des 116 portes dans la session.
