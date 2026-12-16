# Plan de travail autonome — vague 2 (13 h → 17 h, session `e860c41f`)

> **Mandat humain (2026-12-16)** : « continue en autonomie totale jusqu'à 17h. utilise les
> subagents pour paralléliser et travailler jusqu'à 17h sans t'arrêter ».
> **Début** : 2026-12-16 13 h 08 HNE · **Fin** : 17 h 00 HNE.
> **Indépendance** : aucune dépendance à la session `5bfd42e1` ; ses fichiers réservés
> (`tools/n1_neural_rsn.py`, `tools/tests/test_n1_neural_rsn.py`, etc.) ne sont ni lus pour
> modification ni touchés. Les seuls fichiers partagés (`roadmap`, `en-cours`, `reports/`),
> sont mis à jour par le **principal** en passes courtes.

## 1. Règles de la vague 2 (sous-agents)

1. **Un sous-agent = un territoire de fichiers disjoint**, brief autoporteur, **sans commit**,
   **sans toucher** `en-cours`, `roadmap`, `AGENTS.md`, `journal/`, ni les fichiers d'un autre
   sous-agent. Il rend un **diff + preuves** (commandes et sorties) au principal.
2. Les sous-agents écrivent uniquement leurs fichiers autorisés ; les fichiers nouveaux de
   rapport (le cas échéant) sont nommés dans leur brief et validés par le principal avant commit.
3. Le **principal** (moi) coordonne, intègre, met à jour fiches/état/roadmap/backlog, lance les
   portes, commite, et poursuit la file pendant que les sous-agents tournent.
4. **Jamais bloquer** : un sous-agent qui échoue rend son diagnostic ; le principal prend
   l'item suivant ou corrige lui-même sans attendre.

## 2. Filewave 2

| # | item | porteur | fichiers autorisés (écriture) | critère de sortie |
|---|---|---|---|---|
| **A13** | **Console typée étendue** (executeur, socle, promotion, session) | sous-agent 1 | `tools/interfaces/console.py`, `tools/tests/interactions/test_console_etendue.py` | sous-commandes typées = routeur `exec` (parité), portes `interfaces` + `i10b` vertes, test dédié vert |
| **A14** | **Persistance du socle durcie** : verrou fichier, fsync, mode `0600`, déduplication | sous-agent 2 | `tools/interactions/socle.py`, `tools/tests/interactions/test_socle_persistance.py` | append atomique/fsync, concurrence 2 processus sans perte, `porte-socle` + `porte-i12` vertes |
| **A19** | **Banc de performance des interfaces** (latence p50/p95, débit, refus) | sous-agent 3 | `tools/interfaces/mesure_perf.py`, `tools/tests/interactions/test_perf.py`, `reports/rapport-i10c-performance.md`, `reports/i10c-performance.json` | mesure reproductible CPU, contrôle négatif, limites ; test rapide vert |
| **A20** | **Propriétés et fuzz déterministe** (formats, actions, socle, interaction) | sous-agent 4 | `tools/tests/interactions/test_proprietes_interactions.py` | 200 documents aléatoires Unicode/échappés × 4 formats : miroir, détection, non-fuite ; signale tout bug sans modifier le produit |
| **A16** | **UI étendue** (exemples Markdown, socle, promotion, sessions ; ergonomie) | principal | `tools/interfaces/vues/index.html`, `tools/interfaces/vues/app.js`, `tools/interfaces/vues/style.css` | boutons/exemples, sécurité statique 15/15, `test_interfaces` vert |
| **A21** | **Intégration & documentation** des résultats A13–A20 | principal | `docs/`, `reports/`, `docs/pilotage/*`, commits | chaque résultat : rapport/JSON, fiche/état/roadmap/backlog, portes vertes, commit |

**Vague suivante (dès que la vague 1 est intégrée, avant 17 h)** :
- **A15** — module de validation des schémas JSON réutilisable (`tools/interactions/validation.py`) + porte dédiée ;
- **A17** — 5ᵉ format pilote `tableau`/CSV ou 8ᵉ module d'action selon les retours ;
- **A18** — comparaison DRVM multi-modèles (n2h/n2k) en A/B réel ;
- **A22** — passe complète des portes I + production/jeux + clôture 17 h.

## 3. Dépendances et ressources

- CPU seul, bibliothèque standard + numpy ; aucun réseau externe, aucune clé ; `torch` absent.
- `openssl` disponible (TLS) ; binaire Rust `drave-core/target/release/drave` + DRVM dans
  `work/n2h/base-propre.drvm` (lecture seule, uniquement si nécessaire).
- Fichiers de `5bfd42e1` interdits : `tools/n1_neural_rsn.py`,
  `tools/tests/test_n1_neural_rsn.py`, `tools/rsn_blocs.py`, `tools/drvm_infere.py`,
  `tools/compose_sens.py`, `tools/porte-rsn.sh`, `docs/implantation/format-rsn.md`,
  `reports/rsn-blocs*`, `reports/README.md`.

## 4. Critère d'arrêt

À **17 h 00 HNE**, ou avant si la file est vide : arbre commité, état ≤ 2 000 mots, 13+ portes I
vertes, résultats A13–A22 fichés, limites et blocages nommés. Aucun sous-agent ne commit ;
seul le principal commite après relecture et portes.
