# Vague 2 — Programme I : synthèse autonome A13–A298

> **Ligne de roadmap** : Programme I / Interfaces (I01–I12, A13–A279) · **Date** : 2026-12-16 ·
> **Verdict** : ✅ **vague 2 autonome mesurée, corrigée et vérifiée** — 6 formats, 9 modules,
> 3 capacités, 34 commandes, 19 fichiers de schémas (36 clés), 13 portes I vertes, audit
> sécurité 13/13, diagnostic 16/16, aucune erreur 500 sur les charges HTTP/TLS, tests
> d'interaction complets verts ; **21 bugs réels** trouvés par propriétés/fuzz et corrigés.
>
> **Dispositif** : CPU seul, bibliothèque standard (sauf `numpy` déjà requis par les ports
> natifs), hors ligne ; branche `s/v7` ; routeur unique
> [`commandes.py`](../tools/interfaces/commandes.py), console/API/UI
> [`tools/interfaces/`](../tools/interfaces/), noyaux
> [`tools/interactions/`](../tools/interactions/), cas d'usage
> [`tools/cas_usage/`](../tools/cas_usage/), tests
> [`tools/tests/interactions/`](../tools/tests/interactions/), schémas
> [`tools/schemas/`](../tools/schemas/), guide
> [`docs/produit/interactions.md`](../docs/produit/interactions.md), plan
> [`docs/pilotage/plan-interactions.md`](../docs/pilotage/plan-interactions.md), fiches
> [`docs/pilotage/backlog/`](../docs/pilotage/backlog/).

## Ce qui est mesuré (synthèse)

| mesure | résultat | conditions |
|---|---:|---|
| formats | **6** (`console-texte`, `html`, `json-rsn`, `markdown`, `xml`, `csv`) | 144/144 cas de base, 480 propriétés, 360 surfaces fuzz, 360 cas A254, sonde 0,1667 |
| modules | **9** (6 format + 3 action), routes **9/9**, domaines **9/9**, substitutions **18/18** | manifestes fermés, domaine `D`, substitution par contrat |
| actions | **12** (4 morpion, 4 maths, 4 traduction) × 3 surfaces | 12/12 interprétées, exécuteur : 10 ok + 2 refus maths nommés |
| commandes | **34** (routeur unique console/API/UI) | 33/34 `ok`, `traduire` honnête `TRADUCTION_NON_FIDELE` |
| schémas | **19 fichiers / 36 clés** `charger_schemas()` | `drave.info` et `drave.dictionnaire` ajoutés (A251), bool ≠ int (A228) |
| socle / dictionnaire | `socle-v1@9379c6c6…`, patchs résorbés D0→D1 | promotion avec fait, extension conservatrice, sidecar `.dico.json` 0600, verrou `flock` |
| diagnostic / catalogue | **16/16**, **6/9/3/34/36** | contrôle croisé A199, `/api/v1/diagnostic` |
| audit sécurité | **13/13** | jeton, rôles, Host/Origin, quota, TLS ≥1.2, en-têtes |
| performance | p50 0,005–0,490 ms (noyaux), HTTP GET 1,147 / POST 1,392 ms | mesure I10c |
| concurrence HTTP | **200/200** (8×25), 180×200 + 20×404, 0×500 ; p50 6,4 ms / p95 38,8 ms / max 71,9 ms (dernier run ; 9,84/60,25/87,59 au run A259) | A259, file 128 |
| charge TLS multi-rôles | **120/120** (90×200, 20×401 nommés, 10×404), 0×500 ; p50 46,6 ms / p95 57,6 ms | A272 |
| sessions | 80 créations concurrentes, 32 événements, 8 exécutions ; 16 sessions/40 événements après redémarrage | A109, A273 |
| relance / redémarrage | socle D1 + sidecar + sessions 0600 relus, jetons absents | A118/A201/A225/A226 |
| tests interaction | **494** (hors porte native lente, couverte séparément) | `tools/tests/interactions/test_*.py` |
| portes | **13/13** I vertes ; produit, jeux, bloc-maths verts ; paquet vert | `bash tools/porte-*.sh`, `test_empaquetage.py` |

**Contrôles négatifs permanents** : promouvoir un token unique (`CANDIDAT_UNIQUE`), sans fait
mesuré (`FAIT_ABSENT`/`FAIT_INSUFFISANT`), décoder un objet d'une autre version
(`VERSION_DICTIONNAIRE`), sidecar corrompu (`DICTIONNAIRE_ACTIF_INVALIDE`), JSONL/session
corrompus (`SOCLE_CORROMPU`/`SESSIONS_ILLISIBLE`), permissions/capacités hors domaine
(`HORS_DOMAINE`, `PERMISSION_REFUSEE`), Host/Origin/jeton hostiles (401/403), corps > limite
(413), chemins/méthodes inconnus (404/501), aucune 500 ni trace d'exception, aucun jeton dans
les réponses/fichiers.

## Bugs réels trouvés et corrigés

1. **A30** — `ValueError` de `json.loads` sur entiers >4300 chiffres (formats/actions/socle/sessions/routeur/console/API) → refus nommés.
2. **A23/A62/A91** — détection HTML par préfixe (A23), ajout du format CSV (A62), ambiguïté CSV/console → détection console limitée à la première ligne `TITRE: ` (A91).
3. **A89** — budget d'interaction dépassé (`budget.noeuds=4` pour max 3) → `min(seq-1, max_noeuds)` (documenté dans [I03](rapport-i03-interaction.md)).
4. **A123/A146** — dictionnaire actif non persisté (A123), sidecar corrompu silencieux (A146) → sidecar `.dico.json` 0600 et refus `DICTIONNAIRE_ACTIF_INVALIDE` (A132 a apporté le test sidecar).
5. **A150** — routeur : entiers géants dans `schema`/`version`, format d'action non textuel, `ttl_s=10**5000` → refus nommés (`REQUETE_INVALIDE`/`FORMAT_ACTION_INCONNU`/`CONFIG_INVALIDE`).
6. **A172** — un JSON invalide dans `shell` tuait le REPL (SystemExit 5 non capturé) → le shell continue.
7. **A177** — promotion persistée non ré-encodée (JSONL D0 + sidecar D1) → JSONL réécrit atomiquement sous D1, promotions successives 2/2.
8. **A181** — snapshots sessions : permissions/états/seq/evenements/TTL infinis non validés → `SESSIONS_ILLISIBLE`.
9. **A190** — promotions inter-processus : 25/30 mises à jour perdues silencieusement → verrou `fcntl.flock` `.lock` 0600, 2 processus = 2/2.
10. **A215** — `<!DOCTYPE document>` était classé HTML et non détecté en auto → `xml`.
11. **A222/A228** — validateur : `true`/`1` confondus dans `const`/`enum`, `repr` d'entier géant, `schema` non hachable → `_egal_json`, `_court`, garde type.
12. **A224** — socle en mémoire non partagé entre commandes du shell/serveur sans `--socle` → partage par processus + promotion en mémoire cohérente.
13. **A247/A250** — `reference_git` non textuelle acceptée → refus `PARAMS_INVALIDE` ; `dictionnaire_apres` résumé `{nom, version}` documenté (complet sous `dictionnaire`).
14. **A251** — schémas `drave.info` et `drave.dictionnaire` manquants → ajoutés (`drave.info` version polymorphe).
15. **A270/A271** — actions : `shlex.split` non protégé (guillemets cassés) et `encode("utf-8")` sur surrogate isolé → `FORMAT_ILLISIBLE` nommé, `_octets` sûr.
16. **A276/A277** — modules : `substituer` sur dict/list et `route` aux clés mixtes levaient `TypeError` → `MODULE_INCONNU`, clés formatées sûres.
17. **A278/A280** — exécuteur : 33 exceptions/200 sur contexte non dict, capacité/cible/empreinte/état entiers géants, permissions/effets/budget mal typés → validation nommée (`CONFIG_INVALIDE`, `ACTION_INVALIDE`, `BUDGET_INVALIDE`, `EFFET_NON_VERIFIABLE`).
18. **A279/A280** — socle/promotion : `decoder` sur `dictionnaire.version` non textuelle levait `TypeError`, surrogates isolés levaient `UnicodeEncodeError`, `promouvoir min_contenus<2` rendait `CANDIDAT_INCONNU` → `OBJET_INVALIDE`/`TEXTE_INVALIDE`/`DICTIONNAIRE_INVALIDE`/`SEUIL_INVALIDE`.
19. **A282/A283/A285/A286** — formats/serveur : `formats.rendre` sur 150 corps malformés (surrogates UTF-8, `\x00` XML) et fermeture client sans lecture (`BrokenPipeError` non capturé) → `CORPS_INVALIDE`/refus nommés, `_send`/`handle_error` propres.
20. **A291/A297** — sessions : `max_noeuds=10**5000` levait à la sauvegarde, contexte non dict d'`executer` levait `TypeError`, événement/état à entier géant levait à `_sauver()` après mutation, message `genre` géant levait → bornes, `_json_sur` avant mutation et `_court` (`CONFIG_INVALIDE`/`EVENEMENT_INVALIDE`/`ETAT_INVALIDE`/`GENRE_INCONNU`).
21. **A294/A298** — socle : `patchs=['\ud800']` (dictionnaire) et `ecart='\ud800'` (objet) levaient `UnicodeEncodeError` dans `version_dictionnaire`/`empreinte` → validation JSON/UTF-8 du dictionnaire (`DICTIONNAIRE_INVALIDE`) et empreinte encadrée (`OBJET_INVALIDE`).

## Ce qui pourrait rendre ces résultats faux (limites nommées)

- **I09/I12 partiels** : ports natifs N1/N2/N3 sans `torch` (DRVM N1 0,3333/N2 0,5/N3 0,5), FUSE/OntoWave non installés ; pas de comptes persistants, ACME, certificats clients ni révocation ; un seul écrivain par fichier de sessions/socle hors verrou de promotion.
- **Concurrence** : le verrou `flock` couvre les mutations via le routeur ; les appels directs `Socle(chemin)` n'y participent pas (seul le JSONL a son flock par ajout).
- **Numpy implicite** : `natif_multisurface.py` importe `numpy` alors que `dependencies=[]` ; à déclarer ou remplacer si la roue doit être stdlib pure.
- **Purge paresseuse des sessions** : un arrêt avant requête peut laisser une session expirée dans le snapshot ; elle n'est jamais ressuscitée (refusée `SESSION_EXPIREE`/`SESSION_INCONNUE`).
- **JSON hérités** : 3 fichiers hors programme I (`atomes-prediction*.json`, `ecart-natif-nipada.json`) contiennent des `NaN` non standard, listés dans `NAN_CONNUS` (A241).
- **Budgets de contexte** : `taille_documents.py` signale `docs/README.md`, `docs/theorie/carte.md`, `reports/README.md`, T0 au-dessus des budgets ; pré-existants, non modifiés ici.
- **Traduction HTTP** : l'effet `texte_cible` exige un client Python non injectable par HTTP (`EFFET_NON_VERIFIABLE`), refus honnête et nommé.
- **Deux actions maths canoniques** (`x^2+3x`, `sqrt(144)`) exigent des variables/éléments non fournis dans l'état par défaut → `PRECONDITION_FAUSSE` (refus nommé, pas un bug silencieux).

## Vérification

Commandes : `bash tools/porte-{format,action,interaction,modules,interfaces,executeur,socle,corpus-interactions,promotion,natif-multisurface,i07-robustesse,i10b-parite,i12}.sh`,
`bash tools/porte-{produit,jeux,bloc-maths}.sh`, `python3 tools/tests/test_empaquetage.py`,
`python3 -m tools.interfaces.audit_securite --porte`, `python3 -m tools.interfaces.catalogue --porte`,
`python3 -m tools.interactions.diagnostic --porte`, `python3 tools/revue_documentation.py`,
`python3 tools/verifier_schemas.py`, `python3 tools/verifie_backlog.py`,
`python3 tools/verifie_en_cours.py`, `python3 tools/verifie_journal.py`,
`python3 tools/porte-tableaux.sh`, suite `tools/tests/interactions/test_*.py`.

## Traçabilité

Rapports détaillés : [I01](rapport-i01-formats.md), [I02](rapport-i02-actions.md),
[I03](rapport-i03-interaction.md), [I05](rapport-i05-modules.md),
[I06](rapport-i06-socle.md), [I07](rapport-i07-corpus-interactions.md),
[I07 robustesse](rapport-i07-robustesse.md), [I08](rapport-i08-promotion.md),
[I09 natifs](rapport-i09-natifs-multisurfaces.md), [I09b DRVM](rapport-i09b-drvm.md),
[I10](rapport-i10-interfaces.md), [I10b](rapport-i10b-parite-etendue.md),
[I10c](rapport-i10c-performance.md), [I10d](rapport-i10d-concurrence.md),
[I10e](rapport-i10e-securite.md), [I11](rapport-i11-cas-usage.md),
[I12](rapport-i12-adaptateurs.md). Session : `journal/sessions/e860c41f-001c-405e-9c7f-5fa3ae4d492b/`.
