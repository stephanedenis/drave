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


## 5. Bilan intermédiaire au 2026-12-16 14 h 10

| vague | items livrés | résultats clés |
|---|---|---|
| 1–2 | A13–A19, A23, A31–A36, A39, A41–A44, A46–A48, A54, A56, A61, A74, A78, A85, A89–A94 | console typée, socle durable, perf, propriétés, fuzz, XML, CSV, audit 13/13, catalogue, allowlist hôtes, sessions persistantes/TTL, promotions D0→D3, 6 formats/9 modules, correctifs HTML/JSON entiers/budget/détection |
| 1–2 chiffres | I01/I05/I07/I09 | 6 formats, 9 modules, I01 **144/144** miroir, sonde 0,1667 ; I05 **9/9** routes, **18/18** substitutions ; I07 **72 surfaces** ; robustesse **360 surfaces** ; I09 φ 12/12, DRVM N1 0,3333 (20 appels), A18 0,3333/0,1667/0,3333 |
| 3 | A39/A40/A42/A54/A56/A61/A65/A74/A78/A85/A89/A91/A92/A94 | audit sécurité 13/13 ; propriétés promotion 60 promotions ; contrats API 44 requêtes ; fuzz HTTP 80 requêtes sans 500 ; chaînes promotion 4 versions ; tests DRVM erreurs ; machine interaction 1160 transitions + bug budget corrigé |
| 4 | en cours A109/A110/A113 | concurrence sessions, améliorations serveur (queue 128 + Origin TLS), intégration CLI 6 formats |

**État** : 13 portes I vertes ; paquet 12/12 ; docs 1098 fiches / 1583 JSON / 155 docs / 112 portes ; en-cours ≤ 2000 mots ; commits fréquents ; aucun fichier de l'autre session touché.


## 6. Bilan au 2026-12-16 14 h 35

- **Vagues 4–10** : A94 (chaînes promotion), A109 (concurrence sessions, 80/32/8), A110 (serveur queue 128, Origin https), A113 (CLI 6 formats, 33 appels), A116 (UI exemples HTTP), A118/A123/A177 (promotion HTTP + sidecar + JSONL réécrit sous D1), A121r (360 surfaces fuzz + 120 roundtrips), A124 (CLI sidecar, 17 sous-processus), A127 (paquet 19 tests), A132/A146 (sidecar corrompu → `DICTIONNAIRE_ACTIF_INVALIDE`), A141 (route diagnostic), A145 (schéma diagnostic), A148 (CLI sessions typées), A149/A150 (fuzz routeur 250 requêtes + 3 bords), A168 (exécuteur HTTP 3 capacités), A171 (fuzz CLI 80 invocations), A172/A173 (fuzz shell + correctif JSON cassé), A175 (promotions concurrentes 4/4).
- **Correctifs réels trouvés par le fuzz/propriétés** : détection HTML par préfixe ; `ValueError` JSON entiers >4300 chiffres ; `budget.noeuds > max_noeuds` ; sidecar actif non persisté/réécrit ; sidecar corrompu silencieux ; shell tué par JSON cassé ; entiers géants/format non textuel/TTL énorme dans le routeur ; CSV vs console.
- **Vagues en cours** : A180 fuzz fichiers Socle, A181 fuzz snapshots Sessions, A183 concurrence inter-processus promotions ; A177/A171/A172 déjà commités ou en passe de l'être.
- **État** : 13 portes I vertes (dernière passe large : 287 tests interactions OK hors natif DRVM), produit/jeux/bloc-maths verts, paquet 12/12, docs 1098 fiches / 1583 JSON / 155 docs / 112 portes, en-cours 1977 mots.


## 7. Bilan au 2026-12-16 15 h 00

- **Vagues 11–16** : A180 fuzz JSONL Socle (8 tests, `SOCLE_CORROMPU`), A181 validation stricte snapshots Sessions (6 tests, 9 sous-cas corrigés), A183/A190 concurrence inter-processus promotions (verrou `flock` `.lock`, 2/2, 3 tests), A187 TLS+rôles+allowlist (6 tests), A199 cohérence catalogue/diagnostic (15 tests), A201 parcours complet TLS/6 formats/promotion/sessions/redémarrage (3,9 s), A204 CLI validation, A206 artefacts 0600 (6 tests), A207/A224 shell typé + socle mémoire partagé (5 tests), A209 sécurité XML (8 tests), A215 détection XML DOCTYPE, A221 API sidecar corrompu (3 tests), A222 fuzz validation, A223 serveur CLI bout en bout (5 tests), A225–A227 en cours.
- **Derniers correctifs réels** : A190 verrou inter-processus (25/30 pertes silencieuses → 2/2), A181 refus `SESSIONS_ILLISIBLE` sur snapshots malformés, A215 détection `<!DOCTYPE document>` → xml, A224 socle mémoire partagé par processus (shell/serveur sans `--socle`), A172 shell survit aux JSON cassés, A150 bords routeur (entiers géants/format non textuel/TTL énorme).
- **Tests** : 336 tests interactions verts hors DRVM lent (passe large avant vagues 14–16) ; 65+ fichiers de tests interaction ; 13 portes I vertes (passe après vagues 11–12) ; produit/jeux/bloc-maths verts ; audit 13/13 ; docs 1098 fiches / 1583 JSON / 155 docs / 112 portes ; en-cours 1986 mots.
- **Reste** : intégrer A222/A225–A227, passe finale toutes portes + tests + docs, clôture à 17 h.


## 8. Bilan final au 2026-12-16 16 h 35

- **Vagues 17–23** : A222/A228 fuzz validateur 9 900 appels + 3 bugs (bool/int, entiers géants, schéma non hachable) ; A223 serveur CLI (5 tests) ; A225 CLI TLS+rôles (5 tests) ; A226 TTL/quota (5 tests) ; A227r fuzz HTTP 82 requêtes ; A241 1583 JSON rapports (3 NaN hérités listés) ; A242 métadonnées schémas (8 tests) ; A247/A250 cibles noyau + `reference_git` validée (6 tests) ; A248/A251 enveloppes API + schémas `drave.info`/`drave.dictionnaire` (19 fichiers, 36 clés) ; A252 limites corps HTTP (6 tests) ; A254 propriétés 6 formats 360 cas (6 tests) ; A259 charge mixte 200 requêtes 0×500 (5 tests) ; A263 12 actions exécuteur (9 tests) ; A269 fuzz détection formats 400 chaînes ; A270/A271 fuzz actions 300 surfaces + 2 bugs shlex/surrogates ; A272 charge TLS multi-rôles 120 requêtes (1 test) ; A273 sessions concurrence + redémarrage (1 test) ; A275 fuzz interaction 300 séquences/3587 transitions ; A276/A277 fuzz modules 200 combinaisons + 2 bugs (`substituer`, clés mixtes `route`) ; A278/A280 fuzz exécuteur 200 combinaisons + 33 exceptions corrigées ; A279/A280 fuzz socle/promotion 200 appels + correctifs (décodage, surrogates, seuil) ; A282/A283 fuzz formats.rendre 900 appels + correctifs (surrogates, contrôle XML) ; A285/A286 HTTP brut 21 requêtes + BrokenPipe/ConnectionReset propres ; A291/A297 fuzz sessions 150 appels + 3 bugs corrigés ; A294/A298 fuzz socle 150 appels + 2 bugs surrogates corrigés ; A295 routeur seed 2 300 requêtes.
- **Tests** : **494 tests interaction verts** (passe large finale, hors porte native lente séparément verte) ; **13/13 portes I vertes** ; produit / jeux / bloc-maths verts ; audit 13/13 ; catalogue 6/9/3/34/36 ; diagnostic 16/16 ; empaquetage vert ; 19 fichiers schémas / 36 clés ; 1099 fiches / 1583 JSON / 155 docs / 112 portes (fiche de synthèse ajoutée) ; en-cours 1986 mots.
- **Synthèse** : `reports/rapport-vague2-programme-i.md` (mesures, 21 bugs réels corrigés, limites nommées, vérification, traçabilité).
- **Vérification finale 16 h 35** : **494 tests interaction verts**, **13/13 portes I vertes**, portes produit/jeux/bloc-maths vertes, audit 13/13, catalogue 6/9/3/34/36, diagnostic 16/16, empaquetage vert, revue documentaire/schémas/backlog/tableaux/journal/en-cours verts ; arbre propre hors session `5bfd42e1`. Clôture commitée.
